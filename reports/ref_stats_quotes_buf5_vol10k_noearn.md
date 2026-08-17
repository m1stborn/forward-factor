# ATM call calendar long return — our data only

kind=`quotes`, buffer=±5, volume screen ≥ 10,000 contracts (20-day, pre-entry), earnings windows **kept**.

Returns are `pnl / (entry_debit * 100)`, repeated at gross, mid and x1.25 because the cost level is the whole question.

Windows here **may span an earnings print** — this is the population with spec §2's avoidance rule switched off, so it is the reference's population in that one respect. It is not otherwise theirs: the FF below is computed from raw IV, not xearn IV, so a high reading here still carries the earnings premium the reference strips out.

The FF thresholds below are still the reference's two sets (0.141/0.0323/0.4146 and 0.23/0.23/0.20). They are kept as fixed comparison points across runs, not as a claim that they are the right thresholds for this population.

- **30/60**: 25,300 priced round trips, 57 symbols, 2016-02-02 → 2026-07-07 (10.43 years), 11 dropped for a zero entry debit
- **30/90**: 23,541 priced round trips, 57 symbols, 2016-02-16 → 2026-07-07 (10.39 years), 4 dropped for a zero entry debit
- **60/90**: 23,105 priced round trips, 57 symbols, 2016-02-16 → 2026-06-05 (10.30 years), 10 dropped for a zero entry debit

Universe actually priced here — 57 symbols, as found in the round trips rather than as listed in `data/ff_symbols.txt`:

`AAPL AES AIG AMD AMZN ANF APA AVGO BA BAC CAT CCL CMG COF COIN DIS DLTR EA EBAY F FB FSLR GILD GLW GOOGL INTC IWM JBLU JPM KO LLY LRCX MA MARA META MO MS MSFT MU NVDA PFE PG PLUG QQQ RIVN SOFI SPY SWKS T TDOC TSLA TXN UAA W WDAY WMT XOM`


## Summary — all model


### all model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 5,449 | 7,627 | 140 |
| **Mean Return** | 0.189208 | 0.114423 | 0.676352 |
| **Std Dev** | 1.309084 | 2.472337 | 1.570943 |
| **Min** | -5.000000 | -1.410448 | -1.394737 |
| **25% Quantile** | -0.506849 | -0.372294 | -0.394643 |
| **50% Quantile (Median)** | -0.020408 | 0.035714 | 0.301471 |
| **75% Quantile** | 0.731092 | 0.508766 | 1.283117 |
| **Max** | 54.500000 | 210.000000 | 8.342857 |
| **Win Rate** | 49.20% | 51.84% | 59.29% |
| **Trades / Year** | 522.65 | 734.25 | 13.59 |
| **Trades / Month** | 43.55 | 61.19 | 1.13 |

### all model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 5,449 | 7,627 | 140 |
| **Mean Return** | 0.147280 | 0.095398 | 0.613238 |
| **Std Dev** | 1.252423 | 2.443374 | 1.556291 |
| **Min** | -10.200000 | -1.449254 | -1.531579 |
| **25% Quantile** | -0.542895 | -0.391959 | -0.422742 |
| **50% Quantile (Median)** | -0.052262 | 0.016020 | 0.227692 |
| **75% Quantile** | 0.695467 | 0.493006 | 1.259923 |
| **Max** | 51.900000 | 207.400000 | 8.268571 |
| **Win Rate** | 48.12% | 50.87% | 57.14% |
| **Trades / Year** | 522.65 | 734.25 | 13.59 |
| **Trades / Month** | 43.55 | 61.19 | 1.13 |

### all model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 5,449 | 7,627 | 140 |
| **Mean Return** | -0.387314 | -0.169753 | -1.384419 |
| **Std Dev** | 5.165605 | 1.774952 | 4.071658 |
| **Min** | -325.975000 | -143.850000 | -39.533929 |
| **25% Quantile** | -0.919333 | -0.611968 | -1.852082 |
| **50% Quantile (Median)** | -0.393363 | -0.169048 | -1.104815 |
| **75% Quantile** | 0.379949 | 0.340756 | -0.265271 |
| **Max** | 5.057143 | 2.384466 | 4.411429 |
| **Win Rate** | 36.34% | 41.56% | 18.57% |
| **Trades / Year** | 522.65 | 734.25 | 13.59 |
| **Trades / Month** | 43.55 | 61.19 | 1.13 |

## Summary — filtered model


### filtered model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 3,332 | 2,768 | 2,118 |
| **Mean Return** | 0.246438 | 0.212526 | 0.301993 |
| **Std Dev** | 1.558605 | 4.041734 | 1.292156 |
| **Min** | -5.000000 | -1.000000 | -1.755102 |
| **25% Quantile** | -0.506007 | -0.395577 | -0.583333 |
| **50% Quantile (Median)** | 0.027451 | 0.078372 | -0.108747 |
| **75% Quantile** | 0.809774 | 0.615185 | 0.857143 |
| **Max** | 54.500000 | 210.000000 | 16.551724 |
| **Win Rate** | 50.87% | 53.47% | 46.18% |
| **Trades / Year** | 319.59 | 266.48 | 205.64 |
| **Trades / Month** | 26.63 | 22.21 | 17.14 |

### filtered model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 3,332 | 2,768 | 2,118 |
| **Mean Return** | 0.201349 | 0.191690 | 0.247846 |
| **Std Dev** | 1.482354 | 3.992902 | 1.290329 |
| **Min** | -10.200000 | -1.108333 | -5.200000 |
| **25% Quantile** | -0.544547 | -0.418229 | -0.628401 |
| **50% Quantile (Median)** | -0.002971 | 0.064629 | -0.152167 |
| **75% Quantile** | 0.771818 | 0.594265 | 0.798335 |
| **Max** | 51.900000 | 207.400000 | 16.417241 |
| **Win Rate** | 49.79% | 52.64% | 44.85% |
| **Trades / Year** | 319.59 | 266.48 | 205.64 |
| **Trades / Month** | 26.63 | 22.21 | 17.14 |

### filtered model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 3,332 | 2,768 | 2,118 |
| **Mean Return** | -0.454917 | -0.202858 | -0.505724 |
| **Std Dev** | 6.570782 | 2.834363 | 2.047624 |
| **Min** | -325.975000 | -143.850000 | -47.700000 |
| **25% Quantile** | -0.934412 | -0.673231 | -1.138748 |
| **50% Quantile (Median)** | -0.382840 | -0.159295 | -0.684431 |
| **75% Quantile** | 0.439773 | 0.408031 | 0.328895 |
| **Max** | 5.057143 | 2.384466 | 10.863125 |
| **Win Rate** | 36.85% | 43.39% | 30.59% |
| **Trades / Year** | 319.59 | 266.48 | 205.64 |
| **Trades / Month** | 26.63 | 22.21 | 17.14 |

## Composition — what a matched frequency is made of

Trades per year and per month are the yardstick, and they are in the summary tables above. Where those agree and the return distributions do not, the answer is what the two populations are built from. Every return divides by the entry debit, and the entry debit tracks the price of the underlying, so the price band is where the two part company.

Nothing here is excluded from anything above. An entry-debit floor was tried and dropped: it did move four of our statistics onto theirs, but only by discarding 60% of our rows, which destroys the frequency match — and their own worked example is a $0.10 debit, so a floor is not what they did either.

The reference row appears in the floor tables below even though the summary tables above omit it. The reason for omitting it stands — their thresholds were fitted on an FF computed from xearn IV, so the two populations are not selected alike — but this is the one table whose subject is the comparison itself.

### Impossible-pricing flags

**all model**

- **30/60**: 24 of 5,449 rows (0.44%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.1892 → +0.1961 and the gross minimum -5.00 → -1.00.
- **30/90**: 1 of 7,627 rows (0.01%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.1144 → +0.1146 and the gross minimum -1.41 → -1.00.
- **60/90**: 4 of 140 rows (2.86%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.6764 → +0.7323 and the gross minimum -1.39 → -0.98.

**filtered model**

- **30/60**: 19 of 3,332 rows (0.57%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.2464 → +0.2560 and the gross minimum -5.00 → -1.00.
- **30/90**: no row carries an impossible-pricing flag.
- **60/90**: 39 of 2,118 rows (1.84%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.3020 → +0.3307 and the gross minimum -1.76 → -1.00.

### Price of the underlying


#### 30/60 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 11,145 | 594.4 | — | — | +0.0923 | -0.0786 | +3.35 | — | 47.0% |
| < $10 | 224 | 21.5 | 10 | $0.14 | +0.4123 | +0.1250 | +18.50 | -2.1543 | 46.4% |
| $10–25 | 432 | 41.4 | 23 | $0.28 | +0.2677 | -0.1144 | +54.50 | -0.9070 | 43.1% |
| $25–50 | 887 | 85.1 | 27 | $0.38 | +0.2768 | +0.0370 | +45.00 | -0.3760 | 49.2% |
| $50–100 | 890 | 85.4 | 39 | $0.70 | +0.1880 | -0.0062 | +6.08 | -0.3189 | 48.5% |
| $100–250 | 1,859 | 178.3 | 39 | $2.00 | +0.1559 | -0.0000 | +9.37 | -0.1866 | 49.5% |
| ≥ $250 | 1,157 | 111.0 | 25 | $5.52 | +0.1040 | -0.0513 | +3.44 | -0.2351 | 47.0% |

#### 30/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 31,023 | 1,654.6 | — | — | +0.0397 | +0.0016 | +2.09 | — | 50.1% |
| < $10 | 272 | 26.2 | 11 | $0.28 | +0.2297 | +0.1536 | +3.27 | -0.3060 | 54.0% |
| $10–25 | 633 | 60.9 | 22 | $0.49 | +0.4609 | +0.0753 | +210.00 | -0.4317 | 50.7% |
| $25–50 | 1,242 | 119.6 | 29 | $0.79 | +0.0847 | -0.0080 | +4.57 | -0.2216 | 48.1% |
| $50–100 | 1,100 | 105.9 | 42 | $1.30 | +0.0244 | -0.0479 | +4.65 | -0.2469 | 45.3% |
| $100–250 | 2,832 | 272.6 | 39 | $3.90 | +0.0955 | +0.0543 | +1.96 | -0.0928 | 52.8% |
| ≥ $250 | 1,548 | 149.0 | 27 | $9.53 | +0.0750 | +0.0454 | +1.76 | -0.0831 | 53.0% |

#### 60/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 863 | 46.0 | — | — | +0.3972 | -0.0234 | +5.18 | — | 49.5% |
| < $10 | 4 | 0.4 | 3 | $0.07 | +0.2199 | +0.1667 | +0.85 | -1.1989 | 25.0% |
| $10–25 | 19 | 1.8 | 10 | $0.17 | +1.6029 | +0.9167 | +4.95 | -1.4625 | 68.4% |
| $25–50 | 24 | 2.3 | 11 | $0.44 | +0.2054 | -0.1360 | +3.37 | -3.7039 | 45.8% |
| $50–100 | 41 | 4.0 | 13 | $0.95 | +1.2185 | +0.4884 | +8.34 | -0.2928 | 82.9% |
| $100–250 | 44 | 4.3 | 15 | $1.35 | +0.2295 | -0.2857 | +3.64 | -1.1375 | 40.9% |
| ≥ $250 | 8 | 0.8 | 5 | $3.98 | -0.2042 | -0.2304 | +0.30 | -1.2865 | 37.5% |

#### 30/60 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,594 | 245.0 | — | — | +0.1397 | -0.0738 | +3.35 | — | 47.8% |
| < $10 | 131 | 12.6 | 10 | $0.13 | +0.5781 | +0.2857 | +18.50 | -3.1728 | 52.7% |
| $10–25 | 284 | 27.2 | 20 | $0.26 | +0.4262 | -0.0231 | +54.50 | -1.1441 | 45.8% |
| $25–50 | 530 | 50.8 | 24 | $0.36 | +0.3768 | +0.1111 | +45.00 | -0.3992 | 51.3% |
| $50–100 | 536 | 51.4 | 37 | $0.70 | +0.2409 | +0.0954 | +5.56 | -0.3396 | 51.7% |
| $100–250 | 1,123 | 107.7 | 39 | $1.85 | +0.1702 | +0.0198 | +9.37 | -0.2019 | 50.5% |
| ≥ $250 | 728 | 69.8 | 20 | $5.45 | +0.1434 | -0.0469 | +3.44 | -0.2127 | 47.3% |

#### 30/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,298 | 229.2 | — | — | +0.0933 | +0.0046 | +2.09 | — | 50.3% |
| < $10 | 97 | 9.3 | 10 | $0.28 | +0.4286 | +0.4000 | +3.27 | -0.0619 | 66.0% |
| $10–25 | 294 | 28.3 | 18 | $0.46 | +0.9250 | +0.1971 | +210.00 | -0.6875 | 55.8% |
| $25–50 | 491 | 47.3 | 25 | $0.81 | +0.1271 | -0.0299 | +4.57 | -0.2573 | 47.3% |
| $50–100 | 387 | 37.3 | 33 | $1.50 | +0.1649 | +0.1395 | +4.65 | -0.1738 | 53.7% |
| $100–250 | 959 | 92.3 | 39 | $3.77 | +0.0813 | +0.0301 | +1.96 | -0.1369 | 50.7% |
| ≥ $250 | 540 | 52.0 | 17 | $11.45 | +0.1306 | +0.0926 | +1.76 | -0.0529 | 56.1% |

#### 60/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,815 | 256.8 | — | — | +0.2469 | -0.1656 | +5.27 | — | 45.4% |
| < $10 | 83 | 8.1 | 9 | $0.11 | +0.3042 | +0.0000 | +3.31 | -1.4125 | 42.2% |
| $10–25 | 181 | 17.6 | 19 | $0.19 | +0.6366 | +0.2286 | +4.95 | -0.4957 | 54.1% |
| $25–50 | 325 | 31.6 | 20 | $0.32 | +0.5970 | +0.0000 | +5.07 | -0.5041 | 49.5% |
| $50–100 | 509 | 49.4 | 35 | $0.55 | +0.2137 | -0.1284 | +9.40 | -0.6587 | 43.4% |
| $100–250 | 710 | 68.9 | 35 | $1.45 | +0.1411 | -0.2318 | +16.55 | -0.4345 | 39.6% |
| ≥ $250 | 310 | 30.1 | 15 | $5.01 | +0.3102 | -0.0327 | +5.97 | -0.1823 | 49.7% |

## Detailed statistics


### 30/60 — all model (FF >= 0.141)

![30/60 all model return distribution](plots/quotes_buf5_vol10k_noearn/all_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: gross 20, mid 22, x1.25 337.

```text
30-60 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 5449.000000
mean : 0.189208
std  : 1.309084
min  : -5.000000
25%  : -0.506849
50%  : -0.020408
75%  : 0.731092
max  : 54.500000
win rate:: 0.492017

Averages (10.43 years total):
per year : 522.65
per month: 43.55

Tail Quantiles:
5.00% -> quantile = -0.8714, count = 273/5449
1.00% -> quantile = -0.9630, count = 55/5449
0.10% -> quantile = -1.3293, count = 6/5449
0.01% -> quantile = -3.1235, count = 1/5449
```

```text
30-60 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 5449.000000
mean : 0.147280
std  : 1.252423
min  : -10.200000
25%  : -0.542895
50%  : -0.052262
75%  : 0.695467
max  : 51.900000
win rate:: 0.481189

Averages (10.43 years total):
per year : 522.65
per month: 43.55

Tail Quantiles:
5.00% -> quantile = -0.9049, count = 273/5449
1.00% -> quantile = -0.9904, count = 55/5449
0.10% -> quantile = -1.4907, count = 6/5449
0.01% -> quantile = -5.5430, count = 1/5449
```

```text
30-60 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 5449.000000
mean : -0.387314
std  : 5.165605
min  : -325.975000
25%  : -0.919333
50%  : -0.393363
75%  : 0.379949
max  : 5.057143
win rate:: 0.363369

Averages (10.43 years total):
per year : 522.65
per month: 43.55

Tail Quantiles:
5.00% -> quantile = -1.6034, count = 273/5449
1.00% -> quantile = -3.1766, count = 55/5449
0.10% -> quantile = -11.9821, count = 6/5449
0.01% -> quantile = -247.2378, count = 1/5449
```


### 30/90 — all model (FF >= 0.0323)

![30/90 all model return distribution](plots/quotes_buf5_vol10k_noearn/all_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: gross 3, mid 3, x1.25 150.

```text
30-90 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 7627.000000
mean : 0.114423
std  : 2.472337
min  : -1.410448
25%  : -0.372294
50%  : 0.035714
75%  : 0.508766
max  : 210.000000
win rate:: 0.518421

Averages (10.39 years total):
per year : 734.25
per month: 61.19

Tail Quantiles:
5.00% -> quantile = -0.7533, count = 382/7627
1.00% -> quantile = -0.9103, count = 77/7627
0.10% -> quantile = -1.0000, count = 11/7627
0.01% -> quantile = -1.0974, count = 1/7627
```

```text
30-90 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 7627.000000
mean : 0.095398
std  : 2.443374
min  : -1.449254
25%  : -0.391959
50%  : 0.016020
75%  : 0.493006
max  : 207.400000
win rate:: 0.508719

Averages (10.39 years total):
per year : 734.25
per month: 61.19

Tail Quantiles:
5.00% -> quantile = -0.7724, count = 382/7627
1.00% -> quantile = -0.9312, count = 77/7627
0.10% -> quantile = -1.0697, count = 8/7627
0.01% -> quantile = -1.1999, count = 1/7627
```

```text
30-90 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 7627.000000
mean : -0.169753
std  : 1.774952
min  : -143.850000
25%  : -0.611968
50%  : -0.169048
75%  : 0.340756
max  : 2.384466
win rate:: 0.415629

Averages (10.39 years total):
per year : 734.25
per month: 61.19

Tail Quantiles:
5.00% -> quantile = -1.0973, count = 382/7627
1.00% -> quantile = -2.0169, count = 77/7627
0.10% -> quantile = -3.1320, count = 8/7627
0.01% -> quantile = -38.6474, count = 1/7627
```


### 60/90 — all model (FF >= 0.4146)

![60/90 all model return distribution](plots/quotes_buf5_vol10k_noearn/all_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 14 bins. Outside it, and so not drawn: gross 9, mid 9, x1.25 47.

```text
60-90 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 140.000000
mean : 0.676352
std  : 1.570943
min  : -1.394737
25%  : -0.394643
50%  : 0.301471
75%  : 1.283117
max  : 8.342857
win rate:: 0.592857

Averages (10.30 years total):
per year : 13.59
per month: 1.13

Tail Quantiles:
5.00% -> quantile = -0.8909, count = 7/140
1.00% -> quantile = -1.2584, count = 2/140
0.10% -> quantile = -1.3855, count = 1/140
0.01% -> quantile = -1.3938, count = 1/140
```

```text
60-90 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 140.000000
mean : 0.613238
std  : 1.556291
min  : -1.531579
25%  : -0.422742
50%  : 0.227692
75%  : 1.259923
max  : 8.268571
win rate:: 0.571429

Averages (10.30 years total):
per year : 13.59
per month: 1.13

Tail Quantiles:
5.00% -> quantile = -0.9703, count = 7/140
1.00% -> quantile = -1.2709, count = 2/140
0.10% -> quantile = -1.5056, count = 1/140
0.01% -> quantile = -1.5290, count = 1/140
```

```text
60-90 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 140.000000
mean : -1.384419
std  : 4.071658
min  : -39.533929
25%  : -1.852082
50%  : -1.104815
75%  : -0.265271
max  : 4.411429
win rate:: 0.185714

Averages (10.30 years total):
per year : 13.59
per month: 1.13

Tail Quantiles:
5.00% -> quantile = -3.4452, count = 7/140
1.00% -> quantile = -17.2890, count = 2/140
0.10% -> quantile = -36.6700, count = 1/140
0.01% -> quantile = -39.2475, count = 1/140
```


### 30/60 — filtered model (FF >= 0.23)

![30/60 filtered model return distribution](plots/quotes_buf5_vol10k_noearn/filtered_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: gross 18, mid 21, x1.25 255.

```text
30-60 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 3332.000000
mean : 0.246438
std  : 1.558605
min  : -5.000000
25%  : -0.506007
50%  : 0.027451
75%  : 0.809774
max  : 54.500000
win rate:: 0.508703

Averages (10.43 years total):
per year : 319.59
per month: 26.63

Tail Quantiles:
5.00% -> quantile = -0.8754, count = 167/3332
1.00% -> quantile = -0.9706, count = 34/3332
0.10% -> quantile = -1.4352, count = 4/3332
0.01% -> quantile = -3.8527, count = 1/3332
```

```text
30-60 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 3332.000000
mean : 0.201349
std  : 1.482354
min  : -10.200000
25%  : -0.544547
50%  : -0.002971
75%  : 0.771818
max  : 51.900000
win rate:: 0.497899

Averages (10.43 years total):
per year : 319.59
per month: 26.63

Tail Quantiles:
5.00% -> quantile = -0.9075, count = 167/3332
1.00% -> quantile = -1.0015, count = 34/3332
0.10% -> quantile = -1.5368, count = 4/3332
0.01% -> quantile = -7.3526, count = 1/3332
```

```text
30-60 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 3332.000000
mean : -0.454917
std  : 6.570782
min  : -325.975000
25%  : -0.934412
50%  : -0.382840
75%  : 0.439773
max  : 5.057143
win rate:: 0.368547

Averages (10.43 years total):
per year : 319.59
per month: 26.63

Tail Quantiles:
5.00% -> quantile = -1.7776, count = 167/3332
1.00% -> quantile = -3.8944, count = 34/3332
0.10% -> quantile = -14.6792, count = 4/3332
0.01% -> quantile = -277.8337, count = 1/3332
```


### 30/90 — filtered model (FF >= 0.23)

![30/90 filtered model return distribution](plots/quotes_buf5_vol10k_noearn/filtered_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: gross 3, mid 3, x1.25 85.

```text
30-90 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 2768.000000
mean : 0.212526
std  : 4.041734
min  : -1.000000
25%  : -0.395577
50%  : 0.078372
75%  : 0.615185
max  : 210.000000
win rate:: 0.534682

Averages (10.39 years total):
per year : 266.48
per month: 22.21

Tail Quantiles:
5.00% -> quantile = -0.7869, count = 139/2768
1.00% -> quantile = -0.9393, count = 28/2768
0.10% -> quantile = -1.0000, count = 6/2768
0.01% -> quantile = -1.0000, count = 6/2768
```

```text
30-90 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 2768.000000
mean : 0.191690
std  : 3.992902
min  : -1.108333
25%  : -0.418229
50%  : 0.064629
75%  : 0.594265
max  : 207.400000
win rate:: 0.526373

Averages (10.39 years total):
per year : 266.48
per month: 22.21

Tail Quantiles:
5.00% -> quantile = -0.8060, count = 139/2768
1.00% -> quantile = -0.9536, count = 28/2768
0.10% -> quantile = -1.0767, count = 3/2768
0.01% -> quantile = -1.1066, count = 1/2768
```

```text
30-90 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 2768.000000
mean : -0.202858
std  : 2.834363
min  : -143.850000
25%  : -0.673231
50%  : -0.159295
75%  : 0.408031
max  : 2.384466
win rate:: 0.433887

Averages (10.39 years total):
per year : 266.48
per month: 22.21

Tail Quantiles:
5.00% -> quantile = -1.2217, count = 139/2768
1.00% -> quantile = -2.3637, count = 28/2768
0.10% -> quantile = -3.6781, count = 3/2768
0.01% -> quantile = -105.6785, count = 1/2768
```


### 60/90 — filtered model (FF >= 0.2)

![60/90 filtered model return distribution](plots/quotes_buf5_vol10k_noearn/filtered_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: gross 37, mid 43, x1.25 331.

```text
60-90 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 2118.000000
mean : 0.301993
std  : 1.292156
min  : -1.755102
25%  : -0.583333
50%  : -0.108747
75%  : 0.857143
max  : 16.551724
win rate:: 0.461756

Averages (10.30 years total):
per year : 205.64
per month: 17.14

Tail Quantiles:
5.00% -> quantile = -0.8954, count = 106/2118
1.00% -> quantile = -1.1765, count = 22/2118
0.10% -> quantile = -1.4794, count = 3/2118
0.01% -> quantile = -1.6990, count = 1/2118
```

```text
60-90 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 2118.000000
mean : 0.247846
std  : 1.290329
min  : -5.200000
25%  : -0.628401
50%  : -0.152167
75%  : 0.798335
max  : 16.417241
win rate:: 0.448536

Averages (10.30 years total):
per year : 205.64
per month: 17.14

Tail Quantiles:
5.00% -> quantile = -0.9430, count = 107/2118
1.00% -> quantile = -1.2539, count = 22/2118
0.10% -> quantile = -1.7594, count = 3/2118
0.01% -> quantile = -4.5331, count = 1/2118
```

```text
60-90 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 2118.000000
mean : -0.505724
std  : 2.047624
min  : -47.700000
25%  : -1.138748
50%  : -0.684431
75%  : 0.328895
max  : 10.863125
win rate:: 0.305949

Averages (10.30 years total):
per year : 205.64
per month: 17.14

Tail Quantiles:
5.00% -> quantile = -2.4417, count = 106/2118
1.00% -> quantile = -4.4703, count = 22/2118
0.10% -> quantile = -18.4377, count = 3/2118
0.01% -> quantile = -45.9712, count = 1/2118
```

