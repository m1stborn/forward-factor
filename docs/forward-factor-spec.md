# Trading forward volatility — a pre-registered spec

The reference is a YouTube strategy ("forward factor") plus the paper it names.
It claims a 27% annual return at a 2.4 Sharpe from one indicator, traded as a
calendar spread held to front expiry. Transcript and the author's calculator are
in [`reference/ForwardFactorStrategy/`](../reference/ForwardFactorStrategy/).

The indicator is the gap between the front expiry's IV and the forward IV the
curve implies for the window after it:

    fwd_var = (σ₂²·T₂ − σ₁²·T₁) / (T₂ − T₁)
    FF      = (σ₁ − √fwd_var) / √fwd_var

implemented in [`backtest/forward_factor.py`](../backtest/forward_factor.py) and
pinned to the author's own worked example in
[`tests/test_forward_factor.py`](../tests/test_forward_factor.py).

This document is written **before** the study runs. Its thresholds, metrics and
stop-lines are fixed here so that a result cannot be rescued by redefining what
was being asked.

## 1. The hypothesis, narrowed

The general claim — "a high forward factor predicts long-calendar returns" — is
already partly falsifiable against data we own, and the answer is no.

**Measured 2026-08-11** on `data/events_front1-30.csv` (n = 15,291
quote-screened earnings calendars with a defined FF; 0.2% more lie beyond the
ratio ceiling of §7.2 and have none): FF has a median of **1.097** — five times
the level the reference calls tradable — and shows no gradient against return.
Spearman(FF, fair_return) = 0.050, Spearman(FF, fair_pnl) = 0.035; decile means
oscillate around zero with no monotone trend. This is at *fair* pricing, before
a cent of slippage.

That population differs from the reference's in two ways at once (earnings-
driven, and held one day rather than to front expiry), so it does not refute
the reference. What it does is remove the general form of the claim from
contention. The hypothesis under test is therefore the specific one:

> Among **non-earnings** term-structure dislocations, held **to front expiry**,
> a high forward factor predicts a positive calendar-spread P&L **in dollars,
> net of realistic spreads and commissions**.

Every clause in that sentence is load-bearing, and §5 gates on the last one.

## 2. What cannot be replicated, and why

| Reference setting | Ours | Why |
|---|---|---|
| Tested since 2007 (19 y) | **2016-01-04 onwards** (10.6 y) | Measured 2026-08-11: the ThetaData Standard tier returns 403 for every date through 2015-12-01 and 200 from 2016-01-04. Not a choice |
| Daily scan of every liquid name | Daily for the 2024 slice; weekly + expiry-Friday grid for the full pull | Measured 2.29 s/window at concurrency 2. A daily 150-symbol × 10.6-y pull is ~245 h and does not fit before the subscription lapses |
| Capacity caps from open interest **and** volume | Volume only | The EOD chain endpoint carries no OI column; OI is a separate endpoint and would double every request |
| ex-earnings ("xearn") IV throughout | Stage 1-2 use the no-earnings-in-window subset, where xearn IV **is** plain IV by construction | This is the reference's own stated simplification, not our departure. An xearn model is a second model with its own error, and it is not needed to test the hypothesis in §1 |

The first row matters for interpretation: our sample contains 2018Q4, 2020 and
2022, but **not 2008**. The single most extreme backwardation episode available
to the reference is absent from ours, and it is exactly the regime where a
forward-factor signal should look best. Any comparison of our effect size
against theirs must say so.

## 3. How a row is created

One row per **(symbol, entry_date, dte_pair, structure)** candidate:

- **DTE pairs**: 30/60, 30/90, 60/90, each leg within ±5 DTE of target.
- **Structures**: ATM call calendar (primary); 35-delta double calendar
  (secondary, ±5 delta tolerance to reach a listed strike).
- **Entry**: sell front, buy back, same strike, at the close.
- **Exit**: close the whole spread at the front expiry's close.
- **Earnings**: **both legs expire before the next earnings announcement**, and
  expiring *on* the announcement date does not count as before. So a candidate
  is rejected when any earnings date falls in `[entry, back_expiry]`, both ends
  included. This is the reference's own rule, restated 2026-08-12 because the
  earlier "between entry and the back expiry" wording left the two endpoints
  ambiguous. Implemented in
  [`backtest/ff_earnings.py`](../backtest/ff_earnings.py) against
  `data/ff_earnings.csv`.
- **Universe**: 20-day average option volume above 10,000 contracts, computed
  from days strictly before entry.

### The earnings calendar behind that filter

`data/ff_earnings.csv`, built 2026-08-12: 1,094 dates over the 27 symbols,
2016-2026, from the Nasdaq calendar crawled for every weekday
(`backtest_cache/universe.csv`). Verified against SEC EDGAR 8-K Item 2.02 —
22 of 27 symbols match exactly, the other five differ only where EDGAR is
missing filings, and three genuine Nasdaq omissions (CCL 2016-06-28,
MU 2016-06-30, T 2016-10-24) were recovered and patched in.

Two limits, both load-bearing:

1. **The calendar runs out before the sample does.** Nasdaq publishes a date
   only once the company schedules it: measured 2026-08-12, 17 of 27 symbols had
   no date beyond 2026-08-08. Each symbol is therefore trusted only to
   `last known date + its own shortest observed gap - 1`, and a candidate whose
   back expiry reaches past that is rejected `earnings_unknown` rather than
   passed. Reading "not on the calendar" as "no earnings" would manufacture
   clean-looking trades exactly where the data ends. Re-running the free crawl
   later moves the horizon forward and recovers them.
2. **Only scheduled earnings count, for now.** EDGAR carries 98 further Item
   2.02 filings that are results releases but not scheduled earnings — 46 of
   them TSLA quarterly delivery numbers, 14 PLUG business updates, the rest
   pre-announcements such as NVDA 2019-01-28. Excluding those too is arguably
   the more honest test, since they crush IV just as hard and their dates are
   known in advance; it is also a wider definition than the reference uses.
   Decided 2026-08-12 to run on scheduled earnings alone and revisit the union
   as a robustness check, not to leave the choice implicit.

**Every candidate is written, including the ones that fail.** A row that could
not form a pair, could not be priced, or produced a negative forward variance
carries a `reject_reason` and empty outcome columns — it is never dropped
upstream. This is the rule `data/README.md` already imposes, and the 2026 RFS
result on look-ahead bias in options research (Duarte, Jones, Khorram, Mo &
Wang) is the reason to treat it as non-negotiable rather than tidy: ex-post
filtering of "noisy" observations is precisely the mechanism shown to inflate
reported Sharpe ratios by up to an order of magnitude.

## 4. Stage 0 — is there anything to study? (BLOCKING)

Runs on data already owned or already pulled: the index complex
(`thetadata_cache_index/`, SPY/QQQ/IWM daily 2016-2026, zero new requests) and
the 27-symbol 2024 slice (`thetadata_cache_ff/`, pulled at `max_dte 110`).

⚠️ The index complex was pulled at **`max_dte 90`**, measured 2026-08-11: the
deepest expiry on any sampled day is exactly 90, never more. Its 85-95 band is
therefore only half observable, and it can answer 30/60 cleanly but cannot
answer 30/90 or 60/90 at all — any formation rate it reports for those two is a
lower bound, not a measurement. Re-pulling the three ETFs at `max_dte 110` costs
7,992 requests (~4.9 h) and is deferred until the single-name slice says whether
it is worth it.

Four measurements, no modelling:

1. **Pair formation rate** — of all (symbol, day) candidates, what fraction
   admits each DTE pair within ±5 days, split large-cap / mid-cap / ETF.
2. **FF distribution** — where the reference's thresholds (0.11-0.23, and the
   general 0.2) fall as percentiles of our non-earnings population.
3. **Quote width** — median per-leg (ask−bid)/mid at each tenor, and the
   implied round-trip cost in dollars and as a fraction of entry debit.
4. **Boundary incidence** — the share of formed pairs with negative forward
   variance, per pair.

### Gate 0 (BLOCKING)

A (pair, structure) cell proceeds only if it yields **≥ 500 formable,
priceable observations per year** across the whole universe. Below that it is
dropped for lack of power and said to be dropped, rather than carried and
quietly under-powered.

This is a gate on the *population*, and it does not transfer to a subset. Three
ETFs cannot produce 500 a year from 756 possible symbol-days no matter how well
the strategy works, so the Stage 0 index run reports the count and does not
claim a verdict from it.

## 5. Stage 1 — does FF predict dollars? (BLOCKING)

FF deciles against outcome, per (pair, structure), reporting **all** of:

| Metric | Role |
|---|---|
| **$ P&L per spread** | the gate |
| **$ P&L per contract** | capacity-neutral comparison across structures |
| % of entry debit | reported **only** for comparability with the reference |
| implied contracts at 4% of a $100k book, against that contract's day volume | whether the sizing is fillable at all |
| win rate | descriptive |

The percentage-of-debit metric is reported and **not** gated on, deliberately.
The reference's own worked example is a $0.10 debit, where one tick of slippage
is a 100% "return"; this repo has already been burned once by a pooled mean
that turned out to be carried by cheap-debit outliers
([`docs/backtest-report.md`](backtest-report.md#L37), 2026-08-07). No paper in
the adjacent literature reports returns this way either — it appears to be the
vendor's metric, not a convention.

**Cost is measured inside each FF decile, never pooled.** Measured 2026-08-11 on
SPY/QQQ/IWM 30/60, 2016-2026 (`outputs/ff_stage0/`), the round-trip spread as a
share of entry debit climbs monotonically with the signal: 5.7% across all 3,342
formed days, 7.2% at FF ≥ 0, 9.6% at FF ≥ 0.10 and **13.9% at FF ≥ 0.20**
(Spearman(FF, spread/debit) = +0.244). A pooled average therefore understates
the cost of the only trades the strategy takes by more than a factor of two, on
the three most liquid option books in existence. Every cost figure in this study
is conditional on the decile it belongs to.

**Cost sensitivity is a main result, not an appendix.** Every table is produced
three times: at 1.0×, 1.25× and 1.5× the quoted spread, plus commissions at
`SIM_COMMISSION_PER_LEG` (`misty/config.py:185`). The reason is specific: the closest
published cousin of this signal — Vasquez, "Equity Volatility Term Structures
and the Cross-Section of Option Returns", JFQA 52(6), 2017 — loses roughly 70%
of its gross edge to quoted spreads and, at 1.25× spreads, stops being
statistically significant. Those two figures come from an earlier (2015 EFMA)
working-paper draft read at abstract/snippet level, not from the JFQA text,
and the drafts disagree on the exact numbers; treat them as the order of
magnitude, not as quotes. The point survives the imprecision, because a
calendar carries twice the legs of the straddles that paper trades.

### Gate 1 (BLOCKING)

For a cell to proceed to Stage 2, at **1.25× the quoted spread observed inside
that decile** plus commissions:

- the top FF decile's mean **$ P&L per spread** is positive, **and**
- it is positive in at least **6 of the 10 calendar years**, **and**
- the top decile beats the bottom decile.

If no cell passes, the study stops and the finding is written up as a negative
result. This is the expected outcome under the house prior that a published
edge is presumed decayed, and stopping here is a success, not a failure.

## 6. Stage 2 — portfolio construction

Only for cells that passed Gate 1.

- Sizing: 2-8% of equity per position, 4% default, quarter Kelly or less.
- Fill from the highest FF down, subject to a per-symbol concurrent cap derived
  from that contract's traded volume.
- Benchmark: SPY over the identical window, risk-adjusted — not cash.
- Thresholds derived on **2016-2021**, validated untouched on **2022-2026**.

The reference's own Kelly table is the thing to disprove here: its CAGR barely
moves from full Kelly (21.5%) to quarter Kelly (20.0%). Under fixed-fraction
compounding that should not happen, and the likeliest explanation is that a
position or capacity cap bound long before the sizing did — which would mean
the reported CAGR is a property of the cap, not of the edge. Our equity curve
must therefore report, per period, how often a position was cap-limited.

## 7. Guardrails

1. **Exit strike drift biases the edge upward.** A calendar's strike is fixed at
   entry, but `strike_range` is measured from each day's spot, so a name that
   moves far enough leaves its own strike outside the pulled window and becomes
   unpriceable — and big movers are a calendar's worst trades. This cost seven
   of thirty events in a one-day-hold study
   ([`backtest/thetadata_source.py:66-80`](../backtest/thetadata_source.py#L66-L80));
   we hold 30-60 days. Exit-day chains are pulled wide, and any row lost this
   way is counted in the reject table, not dropped.
2. **The FF ranking is unstable near its own singularity.** Forward variance is
   real only where σ₁/σ₂ < √(T₂/T₁) — a ratio ceiling of 1.414 for 30/60, 1.732
   for 30/90 and just **1.225** for 60/90 — and FF → ∞ as that boundary is
   approached. "Allocate from the highest FF down" therefore concentrates
   capital exactly where the denominator is vanishing and a single stale quote
   dominates the ranking. Allocation ranks on σ₁/σ₂ expressed as a fraction of
   its own ceiling, which is monotone in FF but bounded; FF itself is still
   reported.
3. **IV is inverted against each expiry's own parity forward, never spot.**
   S* = (C − P) + K·exp(−rT) at the strike where |C − P| is smallest. Inverting
   against spot with dividends ignored — what `misty/fetchers/ibkr_fetcher.py:144`
   does today, and what ThetaData's IV endpoint does per its own documentation —
   pushes the parity gap into IV, and the size of that gap depends on how many
   ex-dividend dates fall before each expiry. It is therefore a *tenor-dependent*
   error, which is the one class FF cannot cancel.

   Measured live 2026-08-11 (`outputs/probe_ib_iv.csv`, `scripts/research/probe_ib_iv.py`):
   on XOM the same strike inverted to 0.2535 from the call and 0.3596 from the
   put at 31 DTE — a 10.6pp split, against 0.25pp for AAPL. Carried into FF at
   30/60 that is **+0.170 our way against +0.043 from IB's model**, a gap larger
   than half the reference's entire 0.2 threshold, on one dividend payer. Under
   three conventions (call-only, call/put average, IB model) XOM's 30/60 FF does
   not agree on its *sign*.

   Parity costs nothing, needs no subscription, works outside market hours, and
   forces call and put IV to agree by construction. Its one requirement is a
   two-sided quote on both a call and a put at the same strike; where that is
   missing the row is rejected with a reason rather than priced wrong.

4. **Every filter is point-in-time.** The universe screen, the earnings
   exclusion and the liquidity cap all read only data dated before entry. Each
   is listed in the output with the last date it consumed.
5. **No threshold tuning after seeing outcomes.** Deciles are formed on FF
   alone; any cut-off is read off Stage 1's tables and then validated
   out-of-sample per §6.

6. **The reference's thresholds are convention-dependent and are not a
   calibration target.** Its calculator
   (`reference/ForwardFactorStrategy/calculator.py`) computes no IV at all — the
   two volatilities are typed in by hand, read off whatever a broker screen
   displays. So 0.11 / 0.14 / 0.23 and the general 0.2 were struck under an IV
   convention that is nowhere specified, and guardrail 3 shows a convention
   change alone moves FF by more than half that threshold. Our thresholds come
   from our own tables; every comparison against theirs is labelled as
   convention-dependent.

## 8. Out of scope

- The 35-delta double calendar beyond Stage 1 tables — the reference itself
  concludes the difference is marginal and the ATM calendar executes cheaper.
- An xearn IV model, and therefore trades held through earnings (§2).
- Diagonals, ratio calendars, any strike other than ATM/35-delta.
- Live capital. Stage 2 passing earns a simulated-broker run, nothing more.

## 9. Deliverables

| Artifact | Contents |
|---|---|
| `outputs/ff_stage0/` | the four Stage 0 measurements + Gate 0 verdict |
| `data/ff_candidates_<years>.csv` | the row-per-candidate population, rejects included, built by one script |
| `outputs/ff_stage1/` | decile tables at three cost levels + Gate 1 verdict |
| `outputs/ff_stage2/` | equity curve, SPY comparison, cap-binding frequency |
| `docs/forward-factor-report.md` | what was found, including if the answer is no |

## 10. Data Collection

Three pulls, in order, into `thetadata_cache_ff/`. The order matters: each one
narrows the next, and the subscription is the clock.

| # | What | Endpoint / kind | Scope | Requests |
|---|---|---|---|---|
| 1 | Listing structure + volume | `history/eod` → `chains` | every session, 27 symbols, 2016-01-04 → 2026-08-08 | 74,655 |
| 2 | The 15:45 book | `at_time/quote` → `quotes` | **every session, unfiltered** | ~53,000 |
| 3 | Exit-day top-ups | `at_time/quote` → `quotes` | only the sessions pull 2 missed | measured, not guessed |

Run with `python -m backtest pull-range --entry-mode {eod,at-time}`. Never two
pulls at once: the concurrency ceiling is self-imposed per process, so a second
one silently doubles it.

**Why pull 2 is unfiltered.** Restricting it to sessions where a DTE pair is
listed sounded thrifty and is not. Measured 2026-08-12 over 53,279 stored
sessions: a ±5 filter keeps 44.8%, ±10 keeps 78.8%, ±15 keeps 98.2%. So the only
real choice is ±5 (31 h) against everything (67 h), and ±5 buys its 36 hours by
freezing the buffer question — which Stage 0 shows is the single parameter that
most changes what is studiable. AAPL on 2024-06-12 lists DTEs
`2, 9, 16, 23, 30, 37, 44, 65, 100`: at ±5 only 30/60 forms, at ±10 all three
pairs do. Pulling everything keeps every buffer ≤ the listed ladder available
for ever, and removes the dependency on pull 1 finishing.

**Why exits are a top-up rather than a parameter.** A calendar's strike is fixed
at entry, but `strike_range` centres on each day's own spot, so a big move can
leave the position's own strike outside the pulled window — and big movers are a
calendar's worst trades, so losing them silently inflates the measured edge
(§7.1). Guessing a `strike_range` wide enough for every symbol is not possible
in advance: measured 2026-08-11, AAPL saturates at 60 (84 strikes, $5-$380) while
a $1,200 NVDA at $5 spacing would not. So pull 2 runs at 60, entry signals are
computed, and only then — knowing each position's actual strike and exit date —
is the set of sessions that need a wider pull *derived* rather than estimated.

**Endpoint quirks, measured 2026-08-11/12, all worth knowing before a re-pull
becomes impossible:**

- `at_time/quote` **ignores `max_dte`** (returns the ladder out to 919 DTE) but
  **honours `strike_range`**. `history/eod` honours both. Filter DTE locally.
- `at_time/quote` carries **no volume**, so the liquidity screen reads pull 1.
  The two pulls are complements, not duplicates.
- Quote staleness at 15:45 is negligible: median 0.4 s, p90 1.3 s, 0.3% older
  than a minute. The 15:45 book is the real book, not a backfilled echo.

**Pull 2 captures one instant per session, and a second instant cannot be added
by re-running it.** `pull-range` builds one-session windows, so
`_session_times` hands back only `ENTRY_TIME` — 15:45:00, a hardcoded constant
with no CLI flag. Worse, `ChainStore` keys a window by
`(kind, symbol, event_date)` with no time in it, so a later run at, say, 15:30
finds every session already settled, **skips the lot, and reports success
having sent no requests**. A second clock time needs a different kind or a
different store root, deliberately.

That is a constraint on the study, not just on the tooling: the 15:30-vs-15:45
entry-timing question cannot be answered from pull 2 at all. It is answered
instead from `history/greeks/implied_volatility`, which returns **every
15-minute bar of a contract-day in a single request** — so a 300-500 contract
sample covers the whole timing question for ~500 requests rather than a second
67-hour pass. Only if that sample shows the two instants materially disagree
does a second full pull become worth pricing.

**The close is not a free substitute for 15:45.** Measured on AAPL 2024-06-12,
30/60: the EOD chain gives a $3.20 debit against a $0.90 round-trip spread
(28.1%), while the 15:45 book gives $3.10 against $0.30 (9.7%). Spreads gape at
the bell, so **every cost figure computed from pull 1 is biased high** —
including all of Stage 0's. Stage 0's cost section is to be re-run against
`quotes` once pull 2 lands, and the two reported side by side.

## Related

- [`docs/threshold-study-spec.md`](threshold-study-spec.md) — the pre-registration pattern this follows
- [`docs/backtest-report.md`](backtest-report.md) — the IV-crush result this strategy is a candidate replacement for
- [`docs/design-decisions.md`](design-decisions.md) — the cheap-debit artifact, and why no tier upgrade is justified
- [`reference/ForwardFactorStrategy/`](../reference/ForwardFactorStrategy/) — transcript and the author's calculator
