# CLAUDE.md — forward-factor

Research on whether the forward factor (the ratio between two tenors' implied
volatility) predicts what a long calendar spread pays after costs. Reports and
protocol live here; the code that produces them still lives in `~/Codebase/misty`.
Global behavioural/dispatch rules load from `~/.claude/CLAUDE.md` — this file
holds only project facts.

## Environment & commands

- Env: `conda activate misty` (Python 3.11) — deliberately shared with misty for
  now; a separate env is a later step, not an oversight
- Regenerate a report: see README.md § Regenerating a report. In short,
  `python ~/Codebase/misty/scripts/research/ff_ref_stats.py --stage1 data/stage1 --out reports [flags]`
- Test: none here yet — the tests live with the code, in misty
  (`tests/test_ff_*.py`, `test_forward_factor.py`, `test_xearn_iv.py`)

## Architecture map

- `reports/` — the tracked artifact of this repo: reference-format statistics
  and return histograms, one file per population. Unlike misty's `outputs/`,
  these are **in git** — the point is to see how the numbers move between runs
- `docs/forward-factor-spec.md` — the pre-registered protocol
- `data/` — symlinks into misty. Never copy anything in here; read
  `data/README.md` before using any of it

## Doc routing

| Read | When you need |
|---|---|
| `README.md` | what the three reports differ by, how to regenerate one |
| `data/README.md` | which stage output to use, and what is derived vs irreplaceable |
| `docs/forward-factor-spec.md` | the population rule, Gate 0, cost treatment, what is out of scope |
| `~/Codebase/misty/CLAUDE.md` | anything about the code: where the stages, puller and store live |

## Project rules

- **`_noearn` means "no earnings *filter*"** — those windows *keep* earnings.
  It has already been misread once. The third line of every report says which
  population it is, in words.
- **Nothing in `data/` is a copy.** A second copy of a stage output goes stale
  the next time misty regenerates it, silently and with no error.
- **Never apply an ex-post filter to make a population look cleaner.** Rejected
  candidates carry a `reject_reason` and stay in the table (spec §3). An
  entry-debit floor was tried on 2026-08-17 and removed for exactly this reason;
  the report's composition tables report bands, they do not filter.
- **Cost is the result, not a footnote.** Every table is read at x1.25, not at
  gross. Every population measured so far is negative there.
- Commit style: Conventional Commits, Capitalized type (`Feat:`, `Fix:`).

## Amendments

- 2026-08-17 — repo created. Increment 1 is reports + spec only; code and data
  stay in misty. The reasoning and the planned increments are in README.md
  § Where things live.
