# forward-factor

Research on the forward-factor calendar-spread strategy: does the ratio between
two tenors' implied volatility predict what a long calendar spread pays, after
the spread is actually crossed?

This repository holds the **reports** and the **protocol they were produced
under**. The code that produces them still lives in `~/Codebase/misty`, and the
data it reads is reached through symlinks in [`data/`](data/README.md). That
split is deliberate and temporary — see *Where things live* below.

## What is here

| Path | What |
|---|---|
| `reports/` | The reference-format return statistics, one file per population, with the return histograms |
| `docs/forward-factor-spec.md` | The pre-registered protocol: population, gates, cost treatment, what is out of scope |
| `data/` | Symlinks into misty's stores and stage outputs — nothing is copied |

### The three reports

All three price the same structure — a long ATM call calendar, sell front, buy
back — on 15:45 quotes with a ≥10,000-contract volume screen. They differ in
how they treat earnings, which is the single biggest gap between this study and
the reference it is measured against.

| File | Earnings | FF computed from | What it is for |
|---|---|---|---|
| `ref_stats_quotes_buf5_vol10k.md` | **avoided** — no window may span a print | raw IV | The population this study would actually trade |
| `ref_stats_quotes_buf5_vol10k_noearn.md` | **kept** | raw IV | The reference's population in that one respect, so trade frequency is comparable |
| `..._noearn_xearn2.md` | **kept** | xearn IV (earnings premium stripped) | The closest reconstruction of what the reference measures |

`_noearn` means "no earnings *filter*", not "no earnings". The third line of
each file says which it is in words.

## Regenerating a report

From this directory, with misty's environment active:

```bash
conda activate misty
S=~/Codebase/misty/scripts/research/ff_ref_stats.py

python $S --stage1 data/stage1 --out reports                                  # earnings avoided
python $S --stage1 data/stage1 --out reports --no-earnings-filter             # earnings kept
python $S --stage1 data/stage1 --out reports --no-earnings-filter \
         --iv-basis xearn --xearn-degree 2                                    # xearn IV
```

Plot paths inside the markdown are relative to `--out`, so the image links stay
correct. Rebuilding `data/stage1` itself is a misty-side job
(`scripts/research/run_ff_stages.sh`) and takes a couple of hours.

## Where things live, and why

The study grew inside misty — an earnings IV-crush trading bot — and outgrew it.
Splitting it out is being done in increments rather than in one move, so that
nothing is broken while a multi-day data pull is running.

**Today**: reports and spec here; code, data and stage outputs in misty.

**Next**: the study's own modules (`forward_factor.py`, `xearn_iv.py`,
`ff_earnings.py`, the stage scripts) move here. They are already free of
reverse dependencies — nothing in misty imports them — and the whole surface
they use from misty is three symbols (`RISK_FREE_RATE`, `bs_implied_vol`,
`SIM_COMMISSION_PER_LEG`), which will be reached through a single `adapters.py`
and pinned by one test, the same institution misty uses internally.

**Not moving**: the ThetaData store and puller (`store.py`, `symbols.py`,
`thetadata_source.py`). Misty's own backtest uses them too, so they stay shared;
this repository will install misty with `pip install -e` when it needs them.

## History

There is no git history before the first commit here. The work up to that point
is in misty's history, on the `research/vrp-2026-08` branch — the forward-factor
study begins around `f24482b` (2026-08).
