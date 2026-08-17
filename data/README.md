# data/ — every entry is a symlink into `../../misty`

Nothing here is a copy. The forward-factor study's code still lives in
`~/Codebase/misty`, and so does everything it reads and writes; this directory
is the read path into it. Making copies would create a second truth that the
next `run_ff_stages.sh` would silently leave stale.

Links are relative, so moving both repositories together keeps them valid.
Moving only one breaks them, and `ls -l data/` says so immediately.

| Link | Size | What it is | Who writes it |
|---|---:|---|---|
| `store` | 9.3G | ThetaData chains + 15:45 quotes, the raw pull | `scripts/research/run_pull_queue.sh` in misty |
| `store_index` | 1.6G | SPY/QQQ/IWM EOD chains, `max_dte 90` — Stage 0's original dry-run material, superseded by the ETFs now inside `store` | same |
| `stage0` | 150M | One row per (symbol, day, pair) **candidate**, including the ones that were rejected and why | `ff_stage0.py` |
| `stage1` | 32M | One row per **priced round trip**: entry debit, exit pricing, P&L at gross / mid / x1.00 / x1.25, and the impossible-pricing flags | `ff_stage1.py` |
| `ff_symbols.txt` | — | The study universe. One file, in misty, because misty's code resolves it relative to its own root | edited by hand |
| `ff_earnings.csv` | — | The earnings-exclusion calendar | `build_ff_earnings.py` |

## Which one you want

`stage1` is the direct and only input to everything in `reports/`.

`stage0` is the richer table and the one to start from for anything
model-shaped: it keeps the rejected candidates, so it can answer "what did the
rule throw away", which `stage1` cannot. Selecting on an outcome that only
exists in `stage1` is how look-ahead bias gets in (`docs/forward-factor-spec.md`
§3).

Both are derived — `store` → Stage 0 → Stage 1 — and rebuilding them from
`store` costs a couple of hours. `store` is the only thing here that cannot be
recomputed.
