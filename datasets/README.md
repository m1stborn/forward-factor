# datasets/ — frozen snapshots of the stage outputs

Built by [`scripts/build_snapshot.py`](../scripts/build_snapshot.py). Every
model, every notebook, every result reads from a file here with a date in its
name — never from `data/stage0` or `data/stage1` directly.

## Why this exists

The stage filenames encode the DTE pair, the buffer, the volume screen, the
earnings rule and the IV basis, but **not the universe**. Misty's next
`run_ff_stages.sh` writes to the same paths with a different set of symbols in
them, so an analysis holding the old numbers becomes irreproducible silently.
This repository's own history contains three reports built from three different
states of the same pull, and nothing in them recorded it.

## What is in a snapshot

| File | Contents |
|---|---|
| `ff_candidates_<date>.parquet` | Stage 0. One row per (symbol, day, run) **candidate**, priced or rejected |
| `ff_roundtrips_<date>.parquet` | Stage 1. One row per **priced round trip**, with P&L at gross / mid / x1.00 / x1.25 |
| `ff_<date>.json` | Provenance: misty's commit, build time, and per source file its rows, bytes and sha256 |

Both tables carry the same run-describing columns, added at build time:

`run`, `source` (`ff` or `index`), `kind` (`quotes` / `chains`), `pair`,
`buffer`, `min_volume`, `earnings_kept`, `iv_basis`, `xearn_degree`.

`earnings_kept` is the one to read carefully: misty's filename tag is `_noearn`,
short for `--no-earnings-filter`, and it means those windows **keep** earnings.
The boolean says it the way round that cannot be misread.

## Which table, and the trap in joining them

**Start from `candidates`.** In the 2026-08-17 snapshot, **90.4% of its rows are
rejections** — no expiry inside the buffer, volume below the screen, an earnings
print in the window. That is the only record of what the rules discarded, and
`roundtrips` does not contain it.

Joining the two is an analysis decision, deliberately not made here:

- an **inner** join gives you outcomes, and a population conditioned on having
  been priceable — which is a selection on something only observable after the
  fact;
- a **left** join from `candidates` keeps the discards with null outcomes, which
  is what any honest statement about the *rule* needs.

`docs/forward-factor-spec.md` §3 is the standing reason to prefer the second:
ex-post filtering of observations that "could not be priced" is the documented
mechanism by which this class of research inflates its own Sharpe ratio.

## Keeping them

The parquets are gitignored; the JSON is committed. So git records *that* a
snapshot existed and what was in it, while the bytes live only on disk — and
once misty regenerates its stage outputs, **nothing can rebuild them**. Treat a
snapshot like `data/store`: irreplaceable, worth backing up. The sha256 in the
JSON is what proves a file found later is the one a result came from.

## Snapshots so far

| Snapshot | Universe | Note |
|---|---|---|
| `2026-08-17` | 57 symbols, 1,429,024 candidates / 133,167 round trips | The last state before expansion batch 5. The 30/90 and 60/90 earnings-avoided populations are ~85% SPY/QQQ/IWM here |
