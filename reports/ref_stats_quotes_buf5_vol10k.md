# ATM call calendar long return

kind=`quotes`, buffer=±5, volume screen ≥ 10,000 contracts (20-day, pre-entry), earnings windows excluded.

Returns are `pnl / (entry_debit * 100)`, repeated at gross, mid and x1.25 because the cost level is the whole question.

Our population excludes any window containing an earnings print; theirs does not. The counts are therefore not comparable and the gap is the subject, not an error.

- **30/60**: 10,839 priced round trips, 57 symbols, 2016-02-02 → 2026-07-07 (10.43 years), 4 dropped for a zero entry debit
- **30/90**: 3,656 priced round trips, 41 symbols, 2016-02-16 → 2026-07-07 (10.39 years), 1 dropped for a zero entry debit
- **60/90**: 2,765 priced round trips, 39 symbols, 2016-02-16 → 2026-06-05 (10.30 years), 2 dropped for a zero entry debit

Universe actually priced here — 57 symbols, as found in the round trips rather than as listed in `data/ff_symbols.txt`:

`AAPL AES AIG AMD AMZN ANF APA AVGO BA BAC CAT CCL CMG COF COIN DIS DLTR EA EBAY F FB FSLR GILD GLW GOOGL INTC IWM JBLU JPM KO LLY LRCX MA MARA META MO MS MSFT MU NVDA PFE PG PLUG QQQ RIVN SOFI SPY SWKS T TDOC TSLA TXN UAA W WDAY WMT XOM`


## Summary — all model

### all model — reference

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 11,145 | 31,023 | 863 |
| **Mean Return** | 0.092322 | 0.039745 | 0.397157 |
| **Std Dev** | 0.900510 | 0.574714 | 1.441696 |
| **Min** | -1.457409 | -1.469386 | -1.487500 |
| **25% Quantile** | -0.667229 | -0.418346 | -0.817490 |
| **50% Quantile (Median)** | -0.078625 | 0.001573 | -0.023413 |
| **75% Quantile** | 0.694959 | 0.452385 | 1.235704 |
| **Max** | 3.350096 | 2.090356 | 5.183771 |
| **Win Rate** | 47.00% | 50.09% | 49.48% |
| **Trades / Year** | 594.40 | 1,654.56 | 46.03 |
| **Trades / Month** | 49.53 | 137.88 | 3.84 |

### all model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 447 | 681 | 3 |
| **Mean Return** | 0.494490 | 0.139477 | 2.725971 |
| **Std Dev** | 2.519549 | 0.484015 | 2.347616 |
| **Min** | -1.145161 | -0.866667 | 0.144578 |
| **25% Quantile** | -0.343321 | -0.258134 | 1.722289 |
| **50% Quantile (Median)** | 0.148760 | 0.102015 | 3.300000 |
| **75% Quantile** | 0.799743 | 0.492414 | 4.016667 |
| **Max** | 45.000000 | 1.684211 | 4.733333 |
| **Win Rate** | 57.94% | 56.39% | 100.00% |
| **Trades / Year** | 42.87 | 65.56 | 0.29 |
| **Trades / Month** | 3.57 | 5.46 | 0.02 |

### all model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 447 | 681 | 3 |
| **Mean Return** | 0.421556 | 0.132523 | 2.516787 |
| **Std Dev** | 2.252316 | 0.482648 | 2.179116 |
| **Min** | -1.161935 | -0.869493 | 0.123695 |
| **25% Quantile** | -0.373991 | -0.262617 | 1.581847 |
| **50% Quantile (Median)** | 0.109524 | 0.095466 | 3.040000 |
| **75% Quantile** | 0.750273 | 0.485241 | 3.713333 |
| **Max** | 39.800000 | 1.674773 | 4.386667 |
| **Win Rate** | 56.60% | 56.24% | 100.00% |
| **Trades / Year** | 42.87 | 65.56 | 0.29 |
| **Trades / Month** | 3.57 | 5.46 | 0.02 |

### all model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 447 | 681 | 3 |
| **Mean Return** | -1.151621 | 0.018866 | -1.652390 |
| **Std Dev** | 15.496558 | 0.511885 | 1.054034 |
| **Min** | -325.975000 | -1.389530 | -2.585000 |
| **25% Quantile** | -0.877644 | -0.368451 | -2.224167 |
| **50% Quantile (Median)** | -0.366240 | -0.008834 | -1.863333 |
| **75% Quantile** | 0.317947 | 0.395632 | -1.186084 |
| **Max** | 5.057143 | 1.565880 | -0.508835 |
| **Win Rate** | 38.93% | 49.05% | 0.00% |
| **Trades / Year** | 42.87 | 65.56 | 0.29 |
| **Trades / Month** | 3.57 | 5.46 | 0.02 |

## Summary — filtered model

### filtered model — reference

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 4,594 | 4,298 | 4,815 |
| **Mean Return** | 0.139654 | 0.093266 | 0.246917 |
| **Std Dev** | 0.985761 | 0.699702 | 1.295114 |
| **Min** | -1.457409 | -1.394036 | -1.499905 |
| **25% Quantile** | -0.700301 | -0.488253 | -0.797877 |
| **50% Quantile (Median)** | -0.073823 | 0.004639 | -0.165607 |
| **75% Quantile** | 0.800928 | 0.611150 | 1.008840 |
| **Max** | 3.350096 | 2.090356 | 5.274158 |
| **Win Rate** | 47.82% | 50.28% | 45.40% |
| **Trades / Year** | 245.01 | 229.23 | 256.80 |
| **Trades / Month** | 20.42 | 19.10 | 21.40 |

### filtered model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 128 | 61 | 24 |
| **Mean Return** | 1.077463 | 0.205581 | 0.160168 |
| **Std Dev** | 4.491623 | 0.582878 | 1.285869 |
| **Min** | -1.145161 | -0.706885 | -0.966292 |
| **25% Quantile** | -0.383825 | -0.253125 | -0.483212 |
| **50% Quantile (Median)** | 0.254305 | 0.080000 | -0.147548 |
| **75% Quantile** | 1.129143 | 0.614767 | 0.218388 |
| **Max** | 45.000000 | 1.684211 | 4.733333 |
| **Win Rate** | 61.72% | 54.10% | 41.67% |
| **Trades / Year** | 12.28 | 5.87 | 2.33 |
| **Trades / Month** | 1.02 | 0.49 | 0.19 |

### filtered model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 128 | 61 | 24 |
| **Mean Return** | 0.934458 | 0.195166 | 0.112061 |
| **Std Dev** | 3.989105 | 0.578824 | 1.210526 |
| **Min** | -1.161935 | -0.710295 | -0.988202 |
| **25% Quantile** | -0.449995 | -0.261880 | -0.542056 |
| **50% Quantile (Median)** | 0.169108 | 0.072571 | -0.161838 |
| **75% Quantile** | 1.073639 | 0.597086 | 0.196779 |
| **Max** | 39.800000 | 1.674773 | 4.386667 |
| **Win Rate** | 60.16% | 54.10% | 41.67% |
| **Trades / Year** | 12.28 | 5.87 | 2.33 |
| **Trades / Month** | 1.02 | 0.49 | 0.19 |

### filtered model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 128 | 61 | 24 |
| **Mean Return** | -3.551227 | -0.049098 | -0.808069 |
| **Std Dev** | 28.867759 | 0.646119 | 0.662937 |
| **Min** | -325.975000 | -1.389530 | -2.585000 |
| **25% Quantile** | -1.412719 | -0.519120 | -1.103614 |
| **50% Quantile (Median)** | -0.679301 | -0.229190 | -0.617623 |
| **75% Quantile** | 0.282232 | 0.393862 | -0.410259 |
| **Max** | 5.057143 | 1.565880 | 0.154286 |
| **Win Rate** | 32.03% | 39.34% | 12.50% |
| **Trades / Year** | 12.28 | 5.87 | 2.33 |
| **Trades / Month** | 1.02 | 0.49 | 0.19 |

## Composition — what a matched frequency is made of

Trades per year and per month are the yardstick, and they are in the summary tables above. Where those agree and the return distributions do not, the answer is what the two populations are built from. Every return divides by the entry debit, and the entry debit tracks the price of the underlying, so the price band is where the two part company.

Nothing here is excluded from anything above. An entry-debit floor was tried and dropped: it did move four of our statistics onto theirs, but only by discarding 60% of our rows, which destroys the frequency match — and their own worked example is a $0.10 debit, so a floor is not what they did either.

### Impossible-pricing flags

**all model**

- **30/60**: 3 of 447 rows (0.67%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.4945 → +0.5055 and the gross minimum -1.15 → -0.96.
- **30/90**: no row carries an impossible-pricing flag.
- **60/90**: no row carries an impossible-pricing flag.

**filtered model**

- **30/60**: 3 of 128 rows (2.34%) carry an impossible-pricing flag. Setting them aside moves the gross mean +1.0775 → +1.1306 and the gross minimum -1.15 → -0.96.
- **30/90**: no row carries an impossible-pricing flag.
- **60/90**: no row carries an impossible-pricing flag.

### Price of the underlying


#### 30/60 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 11,145 | 594.4 | — | — | +0.0923 | -0.0786 | +3.35 | — | 47.0% |
| < $10 | 31 | 3.0 | 6 | $0.07 | +1.7373 | +1.1538 | +18.50 | -11.9333 | 71.0% |
| $10–25 | 27 | 2.6 | 13 | $0.30 | +0.7981 | +0.4286 | +8.50 | -0.5354 | 59.3% |
| $25–50 | 80 | 7.7 | 16 | $0.44 | +1.1270 | +0.4625 | +45.00 | -0.3607 | 66.2% |
| $50–100 | 77 | 7.4 | 20 | $0.70 | +0.3902 | +0.1832 | +6.08 | -0.6423 | 54.5% |
| $100–250 | 151 | 14.5 | 25 | $2.08 | +0.0264 | -0.0955 | +1.96 | -0.3477 | 45.0% |
| ≥ $250 | 81 | 7.8 | 15 | $5.12 | +0.2647 | +0.2153 | +1.45 | +0.0052 | 64.2% |

#### 30/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 31,023 | 1,654.6 | — | — | +0.0397 | +0.0016 | +2.09 | — | 50.1% |
| < $10 | 1 | 0.1 | 1 | $0.21 | +0.8837 | +0.8837 | +0.88 | +0.2977 | 100.0% |
| $10–25 | 15 | 1.4 | 4 | $0.40 | +0.5668 | +0.6452 | +1.26 | -0.1762 | 93.3% |
| $25–50 | 18 | 1.7 | 7 | $2.16 | +0.2338 | +0.3993 | +1.34 | +0.0387 | 61.1% |
| $50–100 | 10 | 1.0 | 5 | $3.81 | -0.2974 | -0.4344 | +0.78 | -0.4638 | 20.0% |
| $100–250 | 382 | 36.8 | 15 | $3.82 | +0.1431 | +0.1014 | +1.68 | +0.0303 | 56.0% |
| ≥ $250 | 255 | 24.5 | 12 | $7.69 | +0.1164 | +0.0879 | +1.60 | +0.0297 | 55.3% |

#### 60/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 863 | 46.0 | — | — | +0.3972 | -0.0234 | +5.18 | — | 49.5% |
| < $10 | 0 | — | 0 | — | — | — | — | — | — |
| $10–25 | 2 | 0.2 | 1 | $0.09 | +4.0167 | +4.0167 | +4.73 | -2.2242 | 100.0% |
| $25–50 | 0 | — | 0 | — | — | — | — | — | — |
| $50–100 | 0 | — | 0 | — | — | — | — | — | — |
| $100–250 | 1 | 0.1 | 1 | $1.25 | +0.1446 | +0.1446 | +0.14 | -0.5088 | 100.0% |
| ≥ $250 | 0 | — | 0 | — | — | — | — | — | — |

#### 30/60 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,594 | 245.0 | — | — | +0.1397 | -0.0738 | +3.35 | — | 47.8% |
| < $10 | 13 | 1.2 | 5 | $0.07 | +2.8651 | +1.5000 | +18.50 | -27.4697 | 76.9% |
| $10–25 | 10 | 1.0 | 8 | $0.21 | +1.2112 | +0.6503 | +8.50 | -1.0932 | 60.0% |
| $25–50 | 19 | 1.8 | 7 | $0.24 | +3.7383 | +0.6296 | +45.00 | -0.9370 | 84.2% |
| $50–100 | 32 | 3.1 | 9 | $0.56 | +0.4948 | +0.2843 | +5.56 | -1.2956 | 59.4% |
| $100–250 | 44 | 4.2 | 12 | $1.89 | +0.0564 | -0.0102 | +1.92 | -0.5399 | 50.0% |
| ≥ $250 | 10 | 1.0 | 5 | $5.28 | -0.0784 | -0.2409 | +1.13 | -0.3499 | 40.0% |

#### 30/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,298 | 229.2 | — | — | +0.0933 | +0.0046 | +2.09 | — | 50.3% |
| < $10 | 0 | — | 0 | — | — | — | — | — | — |
| $10–25 | 4 | 0.4 | 2 | $0.41 | +0.5585 | +0.4788 | +1.10 | -0.6825 | 100.0% |
| $25–50 | 1 | 0.1 | 1 | $1.55 | +1.3355 | +1.3355 | +1.34 | +1.1413 | 100.0% |
| $50–100 | 2 | 0.2 | 1 | $3.53 | -0.4344 | -0.4344 | -0.41 | -0.7247 | 0.0% |
| $100–250 | 45 | 4.3 | 4 | $3.63 | +0.2381 | +0.0800 | +1.68 | +0.0419 | 55.6% |
| ≥ $250 | 9 | 0.9 | 2 | $8.54 | -0.0971 | -0.2251 | +0.44 | -0.2047 | 33.3% |

#### 60/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,815 | 256.8 | — | — | +0.2469 | -0.1656 | +5.27 | — | 45.4% |
| < $10 | 0 | — | 0 | — | — | — | — | — | — |
| $10–25 | 4 | 0.4 | 3 | $0.16 | +2.0615 | +1.9786 | +4.73 | -1.5885 | 75.0% |
| $25–50 | 0 | — | 0 | — | — | — | — | — | — |
| $50–100 | 1 | 0.1 | 1 | $1.58 | -0.5728 | -0.5728 | -0.57 | -1.1549 | 0.0% |
| $100–250 | 17 | 1.7 | 3 | $1.28 | -0.2027 | -0.1362 | +0.56 | -0.6471 | 41.2% |
| ≥ $250 | 2 | 0.2 | 1 | $3.94 | -0.1918 | -0.1918 | -0.16 | -0.4419 | 0.0% |

## Detailed statistics


### 30/60 — all model (FF >= 0.141)

![30/60 all model return distribution](plots/quotes_buf5_vol10k/all_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 45 bins. Outside it, and so not drawn: gross 11, mid 10, x1.25 46.

```text
30-60 — REFERENCE (all model)
--------------------------------------------------
FF     : 0.141000
count: 11145.000000
mean : 0.092322
std  : 0.900510
min  : -1.457409
25%  : -0.667229
50%  : -0.078625
75%  : 0.694959
max  : 3.350096
win rate:: 0.469987

Averages (18.75 years total):
per year : 594.40
per month: 49.53

Tail Quantiles:
5.00% -> quantile = -1.0024, count = 558/11145
1.00% -> quantile = -1.1136, count = 112/11145
0.10% -> quantile = -1.3363, count = 12/11145
0.01% -> quantile = -1.4499, count = 2/11145
```

```text
30-60 — gross (all model)
--------------------------------------------------
FF     : 0.141000
count: 447.000000
mean : 0.494490
std  : 2.519549
min  : -1.145161
25%  : -0.343321
50%  : 0.148760
75%  : 0.799743
max  : 45.000000
win rate:: 0.579418

Averages (10.43 years total):
per year : 42.87
per month: 3.57

Tail Quantiles:
5.00% -> quantile = -0.7929, count = 23/447
1.00% -> quantile = -0.9255, count = 5/447
0.10% -> quantile = -1.1412, count = 1/447
0.01% -> quantile = -1.1448, count = 1/447
```

```text
30-60 — mid (all model)
--------------------------------------------------
FF     : 0.141000
count: 447.000000
mean : 0.421556
std  : 2.252316
min  : -1.161935
25%  : -0.373991
50%  : 0.109524
75%  : 0.750273
max  : 39.800000
win rate:: 0.565996

Averages (10.43 years total):
per year : 42.87
per month: 3.57

Tail Quantiles:
5.00% -> quantile = -0.8141, count = 23/447
1.00% -> quantile = -0.9671, count = 5/447
0.10% -> quantile = -1.1576, count = 1/447
0.01% -> quantile = -1.1615, count = 1/447
```

```text
30-60 — x1.25 (all model)
--------------------------------------------------
FF     : 0.141000
count: 447.000000
mean : -1.151621
std  : 15.496558
min  : -325.975000
25%  : -0.877644
50%  : -0.366240
75%  : 0.317947
max  : 5.057143
win rate:: 0.389262

Averages (10.43 years total):
per year : 42.87
per month: 3.57

Tail Quantiles:
5.00% -> quantile = -2.1889, count = 23/447
1.00% -> quantile = -8.0322, count = 5/447
0.10% -> quantile = -189.0418, count = 1/447
0.01% -> quantile = -312.2817, count = 1/447
```


### 30/90 — all model (FF >= 0.0323)

![30/90 all model return distribution](plots/quotes_buf5_vol10k/all_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 68 bins. Nothing falls outside it.

```text
30-90 — REFERENCE (all model)
--------------------------------------------------
FF     : 0.032300
count: 31023.000000
mean : 0.039745
std  : 0.574714
min  : -1.469386
25%  : -0.418346
50%  : 0.001573
75%  : 0.452385
max  : 2.090356
win rate:: 0.500886

Averages (18.75 years total):
per year : 1654.56
per month: 137.88

Tail Quantiles:
5.00% -> quantile = -0.8095, count = 1552/31023
1.00% -> quantile = -0.9681, count = 311/31023
0.10% -> quantile = -1.1014, count = 32/31023
0.01% -> quantile = -1.2450, count = 4/31023
```

```text
30-90 — gross (all model)
--------------------------------------------------
FF     : 0.032300
count: 681.000000
mean : 0.139477
std  : 0.484015
min  : -0.866667
25%  : -0.258134
50%  : 0.102015
75%  : 0.492414
max  : 1.684211
win rate:: 0.563877

Averages (10.39 years total):
per year : 65.56
per month: 5.46

Tail Quantiles:
5.00% -> quantile = -0.5678, count = 35/681
1.00% -> quantile = -0.7585, count = 7/681
0.10% -> quantile = -0.8628, count = 1/681
0.01% -> quantile = -0.8663, count = 1/681
```

```text
30-90 — mid (all model)
--------------------------------------------------
FF     : 0.032300
count: 681.000000
mean : 0.132523
std  : 0.482648
min  : -0.869493
25%  : -0.262617
50%  : 0.095466
75%  : 0.485241
max  : 1.674773
win rate:: 0.562408

Averages (10.39 years total):
per year : 65.56
per month: 5.46

Tail Quantiles:
5.00% -> quantile = -0.5744, count = 35/681
1.00% -> quantile = -0.7611, count = 7/681
0.10% -> quantile = -0.8662, count = 1/681
0.01% -> quantile = -0.8692, count = 1/681
```

```text
30-90 — x1.25 (all model)
--------------------------------------------------
FF     : 0.032300
count: 681.000000
mean : 0.018866
std  : 0.511885
min  : -1.389530
25%  : -0.368451
50%  : -0.008834
75%  : 0.395632
max  : 1.565880
win rate:: 0.490455

Averages (10.39 years total):
per year : 65.56
per month: 5.46

Tail Quantiles:
5.00% -> quantile = -0.7483, count = 35/681
1.00% -> quantile = -0.9743, count = 7/681
0.10% -> quantile = -1.3162, count = 1/681
0.01% -> quantile = -1.3822, count = 1/681
```


### 60/90 — all model (FF >= 0.4146)

![60/90 all model return distribution](plots/quotes_buf5_vol10k/all_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 10 bins. Outside it, and so not drawn: gross 1, mid 1, x1.25 2.

```text
60-90 — REFERENCE (all model)
--------------------------------------------------
FF     : 0.414600
count: 863.000000
mean : 0.397157
std  : 1.441696
min  : -1.487500
25%  : -0.817490
50%  : -0.023413
75%  : 1.235704
max  : 5.183771
win rate:: 0.494786

Averages (18.75 years total):
per year : 46.03
per month: 3.84

Tail Quantiles:
5.00% -> quantile = -1.1175, count = 44/863
1.00% -> quantile = -1.2938, count = 9/863
0.10% -> quantile = -1.4859, count = 1/863
0.01% -> quantile = -1.4873, count = 1/863
```

```text
60-90 — gross (all model)
--------------------------------------------------
FF     : 0.414600
count: 3.000000
mean : 2.725971
std  : 2.347616
min  : 0.144578
25%  : 1.722289
50%  : 3.300000
75%  : 4.016667
max  : 4.733333
win rate:: 1.000000

Averages (10.30 years total):
per year : 0.29
per month: 0.02

Tail Quantiles:
5.00% -> quantile = 0.4601, count = 1/3
1.00% -> quantile = 0.2077, count = 1/3
0.10% -> quantile = 0.1509, count = 1/3
0.01% -> quantile = 0.1452, count = 1/3
```

```text
60-90 — mid (all model)
--------------------------------------------------
FF     : 0.414600
count: 3.000000
mean : 2.516787
std  : 2.179116
min  : 0.123695
25%  : 1.581847
50%  : 3.040000
75%  : 3.713333
max  : 4.386667
win rate:: 1.000000

Averages (10.30 years total):
per year : 0.29
per month: 0.02

Tail Quantiles:
5.00% -> quantile = 0.4153, count = 1/3
1.00% -> quantile = 0.1820, count = 1/3
0.10% -> quantile = 0.1295, count = 1/3
0.01% -> quantile = 0.1243, count = 1/3
```

```text
60-90 — x1.25 (all model)
--------------------------------------------------
FF     : 0.414600
count: 3.000000
mean : -1.652390
std  : 1.054034
min  : -2.585000
25%  : -2.224167
50%  : -1.863333
75%  : -1.186084
max  : -0.508835
win rate:: 0.000000

Averages (10.30 years total):
per year : 0.29
per month: 0.02

Tail Quantiles:
5.00% -> quantile = -2.5128, count = 1/3
1.00% -> quantile = -2.5706, count = 1/3
0.10% -> quantile = -2.5836, count = 1/3
0.01% -> quantile = -2.5849, count = 1/3
```


### 30/60 — filtered model (FF >= 0.23)

![30/60 filtered model return distribution](plots/quotes_buf5_vol10k/filtered_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 13 bins. Outside it, and so not drawn: gross 9, mid 9, x1.25 33.

```text
30-60 — REFERENCE (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 4594.000000
mean : 0.139654
std  : 0.985761
min  : -1.457409
25%  : -0.700301
50%  : -0.073823
75%  : 0.800928
max  : 3.350096
win rate:: 0.478232

Averages (18.75 years total):
per year : 245.01
per month: 20.42

Tail Quantiles:
5.00% -> quantile = -1.0129, count = 230/4594
1.00% -> quantile = -1.1367, count = 46/4594
0.10% -> quantile = -1.3667, count = 5/4594
0.01% -> quantile = -1.4541, count = 1/4594
```

```text
30-60 — gross (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 128.000000
mean : 1.077463
std  : 4.491623
min  : -1.145161
25%  : -0.383825
50%  : 0.254305
75%  : 1.129143
max  : 45.000000
win rate:: 0.617188

Averages (10.43 years total):
per year : 12.28
per month: 1.02

Tail Quantiles:
5.00% -> quantile = -0.8371, count = 7/128
1.00% -> quantile = -1.1353, count = 2/128
0.10% -> quantile = -1.1440, count = 1/128
0.01% -> quantile = -1.1450, count = 1/128
```

```text
30-60 — mid (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 128.000000
mean : 0.934458
std  : 3.989105
min  : -1.161935
25%  : -0.449995
50%  : 0.169108
75%  : 1.073639
max  : 39.800000
win rate:: 0.601562

Averages (10.43 years total):
per year : 12.28
per month: 1.02

Tail Quantiles:
5.00% -> quantile = -0.8681, count = 7/128
1.00% -> quantile = -1.1509, count = 2/128
0.10% -> quantile = -1.1607, count = 1/128
0.01% -> quantile = -1.1618, count = 1/128
```

```text
30-60 — x1.25 (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 128.000000
mean : -3.551227
std  : 28.867759
min  : -325.975000
25%  : -1.412719
50%  : -0.679301
75%  : 0.282232
max  : 5.057143
win rate:: 0.320312

Averages (10.43 years total):
per year : 12.28
per month: 1.02

Tail Quantiles:
5.00% -> quantile = -5.6564, count = 7/128
1.00% -> quantile = -18.1063, count = 2/128
0.10% -> quantile = -286.9828, count = 1/128
0.01% -> quantile = -322.0758, count = 1/128
```


### 30/90 — filtered model (FF >= 0.23)

![30/90 filtered model return distribution](plots/quotes_buf5_vol10k/filtered_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 10 bins. Nothing falls outside it.

```text
30-90 — REFERENCE (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 4298.000000
mean : 0.093266
std  : 0.699702
min  : -1.394036
25%  : -0.488253
50%  : 0.004639
75%  : 0.611150
max  : 2.090356
win rate:: 0.502792

Averages (18.75 years total):
per year : 229.23
per month: 19.10

Tail Quantiles:
5.00% -> quantile = -0.8819, count = 215/4298
1.00% -> quantile = -0.9929, count = 43/4298
0.10% -> quantile = -1.1581, count = 5/4298
0.01% -> quantile = -1.3225, count = 1/4298
```

```text
30-90 — gross (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 61.000000
mean : 0.205581
std  : 0.582878
min  : -0.706885
25%  : -0.253125
50%  : 0.080000
75%  : 0.614767
max  : 1.684211
win rate:: 0.540984

Averages (10.39 years total):
per year : 5.87
per month: 0.49

Tail Quantiles:
5.00% -> quantile = -0.4846, count = 4/61
1.00% -> quantile = -0.6604, count = 1/61
0.10% -> quantile = -0.7022, count = 1/61
0.01% -> quantile = -0.7064, count = 1/61
```

```text
30-90 — mid (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 61.000000
mean : 0.195166
std  : 0.578824
min  : -0.710295
25%  : -0.261880
50%  : 0.072571
75%  : 0.597086
max  : 1.674773
win rate:: 0.540984

Averages (10.39 years total):
per year : 5.87
per month: 0.49

Tail Quantiles:
5.00% -> quantile = -0.4891, count = 4/61
1.00% -> quantile = -0.6631, count = 1/61
0.10% -> quantile = -0.7056, count = 1/61
0.01% -> quantile = -0.7098, count = 1/61
```

```text
30-90 — x1.25 (filtered model)
--------------------------------------------------
FF     : 0.230000
count: 61.000000
mean : -0.049098
std  : 0.646119
min  : -1.389530
25%  : -0.519120
50%  : -0.229190
75%  : 0.393862
max  : 1.565880
win rate:: 0.393443

Averages (10.39 years total):
per year : 5.87
per month: 0.49

Tail Quantiles:
5.00% -> quantile = -0.8759, count = 4/61
1.00% -> quantile = -1.3249, count = 1/61
0.10% -> quantile = -1.3831, count = 1/61
0.01% -> quantile = -1.3889, count = 1/61
```


### 60/90 — filtered model (FF >= 0.2)

![60/90 filtered model return distribution](plots/quotes_buf5_vol10k/filtered_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 10 bins. Outside it, and so not drawn: gross 1, mid 1, x1.25 3.

```text
60-90 — REFERENCE (filtered model)
--------------------------------------------------
FF     : 0.200000
count: 4815.000000
mean : 0.246917
std  : 1.295114
min  : -1.499905
25%  : -0.797877
50%  : -0.165607
75%  : 1.008840
max  : 5.274158
win rate:: 0.453998

Averages (18.75 years total):
per year : 256.80
per month: 21.40

Tail Quantiles:
5.00% -> quantile = -1.0709, count = 241/4815
1.00% -> quantile = -1.2616, count = 49/4815
0.10% -> quantile = -1.4429, count = 5/4815
0.01% -> quantile = -1.4939, count = 1/4815
```

```text
60-90 — gross (filtered model)
--------------------------------------------------
FF     : 0.200000
count: 24.000000
mean : 0.160168
std  : 1.285869
min  : -0.966292
25%  : -0.483212
50%  : -0.147548
75%  : 0.218388
max  : 4.733333
win rate:: 0.416667

Averages (10.30 years total):
per year : 2.33
per month: 0.19

Tail Quantiles:
5.00% -> quantile = -0.9024, count = 2/24
1.00% -> quantile = -0.9569, count = 1/24
0.10% -> quantile = -0.9653, count = 1/24
0.01% -> quantile = -0.9662, count = 1/24
```

```text
60-90 — mid (filtered model)
--------------------------------------------------
FF     : 0.200000
count: 24.000000
mean : 0.112061
std  : 1.210526
min  : -0.988202
25%  : -0.542056
50%  : -0.161838
75%  : 0.196779
max  : 4.386667
win rate:: 0.416667

Averages (10.30 years total):
per year : 2.33
per month: 0.19

Tail Quantiles:
5.00% -> quantile = -0.9223, count = 2/24
1.00% -> quantile = -0.9789, count = 1/24
0.10% -> quantile = -0.9873, count = 1/24
0.01% -> quantile = -0.9881, count = 1/24
```

```text
60-90 — x1.25 (filtered model)
--------------------------------------------------
FF     : 0.200000
count: 24.000000
mean : -0.808069
std  : 0.662937
min  : -2.585000
25%  : -1.103614
50%  : -0.617623
75%  : -0.410259
max  : 0.154286
win rate:: 0.125000

Averages (10.30 years total):
per year : 2.33
per month: 0.19

Tail Quantiles:
5.00% -> quantile = -2.0305, count = 2/24
1.00% -> quantile = -2.4643, count = 1/24
0.10% -> quantile = -2.5729, count = 1/24
0.01% -> quantile = -2.5838, count = 1/24
```

