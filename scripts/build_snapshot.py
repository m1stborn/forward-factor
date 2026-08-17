"""Freeze the stage outputs into a dated, self-describing dataset.

`data/stage0` and `data/stage1` are symlinks into misty, and misty overwrites
them: the filename stems encode the DTE pair, the buffer, the volume screen, the
earnings rule and the IV basis — but *not the universe*. So the next
`run_ff_stages.sh` writes to exactly the same paths with a different set of
symbols in them, and any analysis still holding the old numbers is now
irreproducible with no error anywhere. That has already happened once: three
reports in this repository's history were built from three different states of
the same pull, and nothing in them said so.

A snapshot is the fix. Everything downstream of this — models especially —
trains on a file with a date in its name and a provenance record beside it,
never on the live symlink.

**Every row is kept, including the rejected ones.** Stage 0 writes a row for
each candidate day whether or not it could be priced, with the reason in
`reject_reason`, and that is the half a model most needs: it is the only record
of what the rules threw away. Cleaning belongs at analysis time, expressed as a
filter you can change, never baked into the artifact (`docs/forward-factor-spec.md`
§3, and the same rule misty's own `build_dataset.py` follows).

**The two tables are not joined.** Candidates and round trips are emitted as
they are, sharing the same `run` key. How to join them — inner for outcomes,
left to keep the rejects — is an analysis decision with a real bias attached, so
it is left to the analysis.

    python scripts/build_snapshot.py
    python scripts/build_snapshot.py --label after-batch5
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MISTY = ROOT.parent / "misty"

# `candidates_ff_quotes_30_60_buf5_vol10k_noearn_xearn2.csv` and its Stage 1
# counterpart `roundtrips_..._quotes.csv`. Everything after the DTE pair is
# optional, which is what makes the run key the right thing to carry into the
# table: two files differing only in `_noearn` are two different populations.
STEM = re.compile(
    r"^(?P<prefix>candidates|roundtrips)_(?P<source>ff|index)"
    r"(?:_(?P<kind>quotes|chains))?"
    r"_(?P<front>\d+)_(?P<back>\d+)_buf(?P<buffer>\d+)"
    r"(?:_vol(?P<volume>[\d.]+)k)?"
    r"(?P<noearn>_noearn)?"
    r"(?:_xearn(?P<xearn>\d))?"
    r"(?:_(?:quotes|chains))?\.csv$")


def parse_run(path: Path) -> dict | None:
    """The population a file describes, read off its name."""
    m = STEM.match(path.name)
    if not m:
        return None
    g = m.groupdict()
    return {
        "run": path.name.removeprefix(f"{g['prefix']}_").removesuffix(".csv"),
        "source": g["source"],
        "kind": g["kind"] or "chains",
        "pair": f"{g['front']}/{g['back']}",
        "buffer": int(g["buffer"]),
        "min_volume": float(g["volume"] or 0) * 1000,
        # The tag is `--no-earnings-filter`, so `_noearn` means the windows
        # KEEP earnings. Spelled out as a boolean here so nobody has to
        # remember that again.
        "earnings_kept": bool(g["noearn"]),
        "iv_basis": "xearn" if g["xearn"] else "raw",
        "xearn_degree": int(g["xearn"]) if g["xearn"] else 0,
    }


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def collect(src: Path, prefix: str) -> tuple[pd.DataFrame, list[dict]]:
    """Every file in one stage directory, stacked, with its run key attached."""
    frames, provenance = [], []
    for path in sorted(src.glob(f"{prefix}_*.csv")):
        run = parse_run(path)
        if run is None:
            provenance.append({"file": path.name, "skipped": "unrecognised name"})
            continue
        frame = pd.read_csv(path)
        for key, value in run.items():
            frame[key] = value
        frames.append(frame)
        provenance.append({
            "file": path.name, "run": run["run"], "rows": len(frame),
            "bytes": path.stat().st_size, "sha256": digest(path),
            "mtime": datetime.fromtimestamp(path.stat().st_mtime,
                                            timezone.utc).isoformat()})
    if not frames:
        return pd.DataFrame(), provenance
    return pd.concat(frames, ignore_index=True), provenance


def misty_sha() -> str:
    """The commit misty stood at. The stage outputs were produced by that code."""
    try:
        out = subprocess.run(["git", "-C", str(MISTY), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        sha = out.stdout.strip()
        dirty = subprocess.run(["git", "-C", str(MISTY), "status", "--porcelain"],
                               capture_output=True, text=True, timeout=10)
        return f"{sha}{'-dirty' if dirty.stdout.strip() else ''}" if sha else "unknown"
    except Exception:
        return "unknown"


def describe(frame: pd.DataFrame) -> dict:
    if frame.empty:
        return {"rows": 0}
    return {
        "rows": len(frame),
        "runs": sorted(frame.run.unique().tolist()),
        "symbols": sorted(frame.symbol.unique().tolist()),
        "n_symbols": int(frame.symbol.nunique()),
        "date_min": str(frame.date.min())[:10],
        "date_max": str(frame.date.max())[:10],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--stage0", type=Path, default=ROOT / "data" / "stage0")
    ap.add_argument("--stage1", type=Path, default=ROOT / "data" / "stage1")
    ap.add_argument("--out", type=Path, default=ROOT / "datasets")
    ap.add_argument("--label", default="",
                    help="appended to the date, for a snapshot worth naming "
                         "(e.g. 'after-batch5')")
    args = ap.parse_args()

    stamp = date.today().isoformat() + (f"_{args.label}" if args.label else "")
    candidates, prov0 = collect(args.stage0, "candidates")
    roundtrips, prov1 = collect(args.stage1, "roundtrips")
    if candidates.empty and roundtrips.empty:
        raise SystemExit(f"nothing to snapshot under {args.stage0} / {args.stage1}")

    args.out.mkdir(parents=True, exist_ok=True)
    written = {}
    for name, frame in (("candidates", candidates), ("roundtrips", roundtrips)):
        if frame.empty:
            continue
        path = args.out / f"ff_{name}_{stamp}.parquet"
        frame.to_parquet(path, index=False, compression="snappy")
        written[name] = {"path": path.name, "bytes": path.stat().st_size,
                         **describe(frame)}
        print(f"{path.name}: {len(frame):,} rows, "
              f"{path.stat().st_size / 1e6:.1f} MB, "
              f"{frame.symbol.nunique()} symbols")

    record = {
        "snapshot": stamp,
        "built_at": datetime.now(timezone.utc).isoformat(),
        "misty_commit": misty_sha(),
        "tables": written,
        "sources": {"stage0": [p for p in prov0], "stage1": [p for p in prov1]},
    }
    meta = args.out / f"ff_{stamp}.json"
    meta.write_text(json.dumps(record, indent=2) + "\n")
    print(f"\nprovenance -> {meta.relative_to(ROOT)}")
    print("the parquet files are gitignored and become irreplaceable the "
          "moment misty regenerates its stage outputs")


if __name__ == "__main__":
    main()
