# ATM call calendar long return — our data only

kind=`quotes`, buffer=±5, volume screen ≥ 10,000 contracts (20-day, pre-entry), earnings windows **kept**.

Returns are `pnl / (entry_debit * 100)`, repeated at gross, mid and x1.25 because the cost level is the whole question.

Windows here **may span an earnings print** — this is the population with spec §2's avoidance rule switched off, so it is the reference's population in that one respect. It is not otherwise theirs: the FF below is computed from raw IV, not xearn IV, so a high reading here still carries the earnings premium the reference strips out.

The FF thresholds below are still the reference's two sets (0.141/0.0323/0.4146 and 0.23/0.23/0.20). They are kept as fixed comparison points across runs, not as a claim that they are the right thresholds for this population.

- **30/60**: 9,819 priced round trips, 27 symbols, 2016-04-13 → 2026-06-26 (10.20 years), 2 dropped for a zero entry debit
- **30/90**: 10,153 priced round trips, 27 symbols, 2016-04-11 → 2026-06-25 (10.20 years)
- **60/90**: 10,000 priced round trips, 27 symbols, 2016-04-13 → 2026-05-22 (10.11 years), 2 dropped for a zero entry debit

Universe actually priced here — 27 symbols, as found in the round trips rather than as listed in `data/ff_symbols.txt`:

`AAPL AES AMD AMZN BA BAC CCL COIN DIS F GOOGL INTC JBLU JPM MARA META MSFT MU NVDA PFE PLUG RIVN SOFI T TSLA WMT XOM`


## Summary — all model


### all model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 490 | 2,631 | 91 |
| **Mean Return** | 0.241921 | 0.102237 | 0.133913 |
| **Std Dev** | 0.901644 | 0.551730 | 1.013937 |
| **Min** | -5.000000 | -1.188679 | -1.328125 |
| **25% Quantile** | -0.428996 | -0.342105 | -0.557178 |
| **50% Quantile (Median)** | 0.108847 | 0.067039 | -0.026549 |
| **75% Quantile** | 0.722321 | 0.507463 | 0.579709 |
| **Max** | 5.500000 | 2.828571 | 4.950000 |
| **Win Rate** | 53.88% | 53.93% | 49.45% |
| **Trades / Year** | 48.03 | 257.84 | 9.01 |
| **Trades / Month** | 4.00 | 21.49 | 0.75 |

### all model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 490 | 2,631 | 91 |
| **Mean Return** | 0.164002 | 0.079783 | 0.092069 |
| **Std Dev** | 0.965282 | 0.550953 | 1.003953 |
| **Min** | -10.200000 | -1.221384 | -1.344375 |
| **25% Quantile** | -0.484846 | -0.359881 | -0.604818 |
| **50% Quantile (Median)** | 0.047900 | 0.046549 | -0.072566 |
| **75% Quantile** | 0.668328 | 0.487987 | 0.557290 |
| **Max** | 3.550000 | 2.680000 | 4.820000 |
| **Win Rate** | 52.24% | 52.68% | 47.25% |
| **Trades / Year** | 48.03 | 257.84 | 9.01 |
| **Trades / Month** | 4.00 | 21.49 | 0.75 |

### all model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.141000 | 0.032300 | 0.414600 |
| **Count** | 490 | 2,631 | 91 |
| **Mean Return** | -0.644692 | -0.088422 | -0.618195 |
| **Std Dev** | 8.289400 | 0.602257 | 1.074463 |
| **Min** | -181.450000 | -3.382394 | -3.121719 |
| **25% Quantile** | -0.892362 | -0.514266 | -1.135758 |
| **50% Quantile (Median)** | -0.417150 | -0.103205 | -0.788614 |
| **75% Quantile** | 0.370546 | 0.363658 | 0.103674 |
| **Max** | 2.877536 | 2.215714 | 2.820000 |
| **Win Rate** | 38.37% | 44.43% | 26.37% |
| **Trades / Year** | 48.03 | 257.84 | 9.01 |
| **Trades / Month** | 4.00 | 21.49 | 0.75 |

## Summary — filtered model


### filtered model — ours at gross

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 162 | 343 | 366 |
| **Mean Return** | 0.227870 | 0.209418 | 0.102091 |
| **Std Dev** | 1.009804 | 0.708771 | 1.275518 |
| **Min** | -5.000000 | -0.918147 | -1.328125 |
| **25% Quantile** | -0.423445 | -0.370236 | -0.633504 |
| **50% Quantile (Median)** | 0.111732 | 0.107692 | -0.128205 |
| **75% Quantile** | 0.601006 | 0.733003 | 0.486852 |
| **Max** | 5.500000 | 2.828571 | 16.551724 |
| **Win Rate** | 54.94% | 54.52% | 43.99% |
| **Trades / Year** | 15.88 | 33.61 | 36.22 |
| **Trades / Month** | 1.32 | 2.80 | 3.02 |

### filtered model — ours at mid

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 162 | 343 | 366 |
| **Mean Return** | 0.098423 | 0.182517 | 0.029797 |
| **Std Dev** | 1.178235 | 0.709338 | 1.302778 |
| **Min** | -10.200000 | -1.122222 | -5.200000 |
| **25% Quantile** | -0.511111 | -0.389572 | -0.695671 |
| **50% Quantile (Median)** | 0.056200 | 0.086853 | -0.265965 |
| **75% Quantile** | 0.548648 | 0.717473 | 0.444044 |
| **Max** | 3.550000 | 2.680000 | 16.417241 |
| **Win Rate** | 53.09% | 53.94% | 41.53% |
| **Trades / Year** | 15.88 | 33.61 | 36.22 |
| **Trades / Month** | 1.32 | 2.80 | 3.02 |

### filtered model — ours at x1.25

| Metric | 30/60 | 30/90 | 60/90 |
| :--- | :---: | :---: | :---: |
| **FF** | 0.230000 | 0.230000 | 0.200000 |
| **Count** | 162 | 343 | 366 |
| **Mean Return** | -1.713470 | -0.119742 | -0.640121 |
| **Std Dev** | 14.328167 | 0.830867 | 2.748315 |
| **Min** | -181.450000 | -3.382394 | -47.700000 |
| **25% Quantile** | -1.000323 | -0.671502 | -1.121950 |
| **50% Quantile (Median)** | -0.577735 | -0.226892 | -0.713054 |
| **75% Quantile** | 0.192757 | 0.534893 | 0.000911 |
| **Max** | 2.127000 | 2.215714 | 7.451724 |
| **Win Rate** | 31.48% | 45.19% | 25.14% |
| **Trades / Year** | 15.88 | 33.61 | 36.22 |
| **Trades / Month** | 1.32 | 2.80 | 3.02 |

## Composition — what a matched frequency is made of

Trades per year and per month are the yardstick, and they are in the summary tables above. Where those agree and the return distributions do not, the answer is what the two populations are built from. Every return divides by the entry debit, and the entry debit tracks the price of the underlying, so the price band is where the two part company.

Nothing here is excluded from anything above. An entry-debit floor was tried and dropped: it did move four of our statistics onto theirs, but only by discarding 60% of our rows, which destroys the frequency match — and their own worked example is a $0.10 debit, so a floor is not what they did either.

The reference row appears in the floor tables below even though the summary tables above omit it. The reason for omitting it stands — their thresholds were fitted on an FF computed from xearn IV, so the two populations are not selected alike — but this is the one table whose subject is the comparison itself.

### Impossible-pricing flags

**all model**

- **30/60**: 2 of 490 rows (0.41%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.2419 → +0.2558 and the gross minimum -5.00 → -0.96.
- **30/90**: 1 of 2,631 rows (0.04%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.1022 → +0.1027 and the gross minimum -1.19 → -0.97.
- **60/90**: 2 of 91 rows (2.20%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.1339 → +0.1648 and the gross minimum -1.33 → -0.97.

**filtered model**

- **30/60**: 2 of 162 rows (1.23%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.2279 → +0.2699 and the gross minimum -5.00 → -0.93.
- **30/90**: no row carries an impossible-pricing flag.
- **60/90**: 4 of 366 rows (1.09%) carry an impossible-pricing flag. Setting them aside moves the gross mean +0.1021 → +0.1172 and the gross minimum -1.33 → -1.00.

### Price of the underlying


#### 30/60 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 11,145 | 594.4 | — | — | +0.0923 | -0.0786 | +3.35 | — | 47.0% |
| < $10 | 67 | 6.6 | 6 | $0.11 | +0.3894 | +0.2000 | +5.50 | -0.8952 | 49.3% |
| $10–25 | 69 | 6.8 | 11 | $0.46 | +0.2688 | +0.3537 | +2.33 | -3.0686 | 56.5% |
| $25–50 | 116 | 11.4 | 10 | $0.52 | +0.2021 | -0.0526 | +3.26 | -0.1693 | 48.3% |
| $50–100 | 55 | 5.4 | 14 | $0.94 | +0.1001 | -0.0000 | +2.54 | -0.2562 | 49.1% |
| $100–250 | 129 | 12.6 | 14 | $2.60 | +0.2284 | +0.0312 | +2.42 | -0.1101 | 51.9% |
| ≥ $250 | 54 | 5.3 | 10 | $10.05 | +0.2868 | +0.3202 | +1.69 | +0.0693 | 63.0% |

#### 30/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 31,023 | 1,654.6 | — | — | +0.0397 | +0.0016 | +2.09 | — | 50.1% |
| < $10 | 210 | 20.6 | 7 | $0.28 | +0.1463 | +0.1244 | +2.83 | -0.3552 | 53.3% |
| $10–25 | 330 | 32.3 | 13 | $0.71 | +0.0747 | +0.0071 | +2.30 | -0.1714 | 45.5% |
| $25–50 | 509 | 49.9 | 12 | $0.86 | +0.1301 | +0.1061 | +1.84 | -0.0834 | 54.2% |
| $50–100 | 290 | 28.4 | 16 | $2.14 | +0.1126 | +0.0827 | +1.76 | -0.0657 | 52.4% |
| $100–250 | 927 | 90.8 | 17 | $5.23 | +0.0747 | +0.0505 | +1.48 | -0.0465 | 52.0% |
| ≥ $250 | 365 | 35.8 | 12 | $13.20 | +0.1247 | +0.1093 | +1.50 | +0.0086 | 58.6% |

#### 60/90 — all model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 863 | 46.0 | — | — | +0.3972 | -0.0234 | +5.18 | — | 49.5% |
| < $10 | 3 | 0.3 | 2 | $0.10 | -0.1542 | -0.3000 | +0.19 | -1.3928 | 0.0% |
| $10–25 | 16 | 1.6 | 6 | $0.39 | +0.9398 | +0.6808 | +4.95 | -0.0367 | 68.8% |
| $25–50 | 22 | 2.2 | 6 | $0.63 | +0.0464 | +0.0970 | +1.84 | -0.7623 | 54.5% |
| $50–100 | 9 | 0.9 | 5 | $1.40 | -0.1043 | +0.0484 | +0.45 | -0.6882 | 55.6% |
| $100–250 | 28 | 2.8 | 11 | $3.36 | -0.0682 | -0.3305 | +2.27 | -0.7728 | 32.1% |
| ≥ $250 | 13 | 1.3 | 7 | $7.68 | -0.0430 | -0.1053 | +1.64 | -0.5298 | 46.2% |

#### 30/60 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,594 | 245.0 | — | — | +0.1397 | -0.0738 | +3.35 | — | 47.8% |
| < $10 | 33 | 3.2 | 5 | $0.09 | +0.5034 | +0.2857 | +5.50 | -1.3414 | 54.5% |
| $10–25 | 30 | 2.9 | 9 | $0.41 | +0.2522 | +0.3550 | +2.33 | -6.7251 | 56.7% |
| $25–50 | 36 | 3.5 | 8 | $0.69 | -0.1289 | -0.2516 | +1.31 | -0.6249 | 38.9% |
| $50–100 | 17 | 1.7 | 7 | $0.62 | +0.0375 | +0.1928 | +0.71 | -0.3632 | 58.8% |
| $100–250 | 34 | 3.3 | 10 | $2.11 | +0.2883 | +0.0134 | +2.42 | -0.2195 | 50.0% |
| ≥ $250 | 12 | 1.2 | 6 | $21.35 | +0.5780 | +0.3944 | +1.69 | +0.3810 | 83.3% |

#### 30/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,298 | 229.2 | — | — | +0.0933 | +0.0046 | +2.09 | — | 50.3% |
| < $10 | 36 | 3.5 | 5 | $0.23 | +0.1032 | -0.1793 | +2.83 | -0.6595 | 36.1% |
| $10–25 | 53 | 5.2 | 10 | $0.83 | +0.4326 | +0.3780 | +2.30 | +0.0488 | 64.2% |
| $25–50 | 72 | 7.1 | 10 | $1.07 | +0.2935 | +0.1491 | +1.84 | -0.0730 | 59.7% |
| $50–100 | 35 | 3.4 | 11 | $3.12 | +0.1419 | +0.0424 | +1.49 | -0.1535 | 51.4% |
| $100–250 | 100 | 9.8 | 13 | $5.65 | +0.0782 | -0.0755 | +1.48 | -0.1288 | 48.0% |
| ≥ $250 | 47 | 4.6 | 10 | $20.07 | +0.2398 | +0.1727 | +1.30 | +0.0763 | 61.7% |

#### 60/90 — filtered model, by price of the underlying

| Strike | Count | / year | Symbols | Median debit | Gross mean | Gross median | Gross max | x1.25 mean | Mid win |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **reference** | 4,815 | 256.8 | — | — | +0.2469 | -0.1656 | +5.27 | — | 45.4% |
| < $10 | 25 | 2.5 | 3 | $0.08 | -0.0520 | -0.0588 | +0.85 | -3.5730 | 24.0% |
| $10–25 | 52 | 5.1 | 12 | $0.38 | +0.2464 | -0.3878 | +4.95 | -0.4499 | 46.2% |
| $25–50 | 86 | 8.5 | 9 | $0.54 | +0.2371 | -0.1310 | +4.15 | -0.3402 | 44.2% |
| $50–100 | 41 | 4.1 | 11 | $0.67 | -0.0888 | -0.1364 | +2.19 | -0.6167 | 41.5% |
| $100–250 | 128 | 12.7 | 14 | $2.40 | +0.0493 | -0.3039 | +16.55 | -0.4504 | 37.5% |
| ≥ $250 | 34 | 3.4 | 9 | $8.88 | +0.0819 | +0.0401 | +1.64 | -0.2754 | 55.9% |

## Detailed statistics


### 30/60 — all model (FF >= 0.141)

![30/60 all model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/all_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 49 bins. Outside it, and so not drawn: gross 2, mid 3, x1.25 29.

```text
30-60 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 490.000000
mean : 0.241921
std  : 0.901644
min  : -5.000000
25%  : -0.428996
50%  : 0.108847
75%  : 0.722321
max  : 5.500000
win rate:: 0.538776

Averages (10.20 years total):
per year : 48.03
per month: 4.00

Tail Quantiles:
5.00% -> quantile = -0.8082, count = 25/490
1.00% -> quantile = -0.9319, count = 5/490
0.10% -> quantile = -3.1744, count = 1/490
0.01% -> quantile = -4.8174, count = 1/490
```

```text
30-60 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 490.000000
mean : 0.164002
std  : 0.965282
min  : -10.200000
25%  : -0.484846
50%  : 0.047900
75%  : 0.668328
max  : 3.550000
win rate:: 0.522449

Averages (10.20 years total):
per year : 48.03
per month: 4.00

Tail Quantiles:
5.00% -> quantile = -0.8789, count = 25/490
1.00% -> quantile = -0.9571, count = 5/490
0.10% -> quantile = -6.0011, count = 1/490
0.01% -> quantile = -9.7801, count = 1/490
```

```text
30-60 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.141000
count: 490.000000
mean : -0.644692
std  : 8.289400
min  : -181.450000
25%  : -0.892362
50%  : -0.417150
75%  : 0.370546
max  : 2.877536
win rate:: 0.383673

Averages (10.20 years total):
per year : 48.03
per month: 4.00

Tail Quantiles:
5.00% -> quantile = -1.5623, count = 25/490
1.00% -> quantile = -3.1583, count = 5/490
0.10% -> quantile = -100.4594, count = 1/490
0.01% -> quantile = -173.3509, count = 1/490
```


### 30/90 — all model (FF >= 0.0323)

![30/90 all model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/all_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 100 bins. Outside it, and so not drawn: x1.25 24.

```text
30-90 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 2631.000000
mean : 0.102237
std  : 0.551730
min  : -1.188679
25%  : -0.342105
50%  : 0.067039
75%  : 0.507463
max  : 2.828571
win rate:: 0.539339

Averages (10.20 years total):
per year : 257.84
per month: 21.49

Tail Quantiles:
5.00% -> quantile = -0.7010, count = 132/2631
1.00% -> quantile = -0.8470, count = 27/2631
0.10% -> quantile = -0.9499, count = 3/2631
0.01% -> quantile = -1.1301, count = 1/2631
```

```text
30-90 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 2631.000000
mean : 0.079783
std  : 0.550953
min  : -1.221384
25%  : -0.359881
50%  : 0.046549
75%  : 0.487987
max  : 2.680000
win rate:: 0.526796

Averages (10.20 years total):
per year : 257.84
per month: 21.49

Tail Quantiles:
5.00% -> quantile = -0.7324, count = 132/2631
1.00% -> quantile = -0.8918, count = 27/2631
0.10% -> quantile = -1.0454, count = 3/2631
0.01% -> quantile = -1.1953, count = 1/2631
```

```text
30-90 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.032300
count: 2631.000000
mean : -0.088422
std  : 0.602257
min  : -3.382394
25%  : -0.514266
50%  : -0.103205
75%  : 0.363658
max  : 2.215714
win rate:: 0.444318

Averages (10.20 years total):
per year : 257.84
per month: 21.49

Tail Quantiles:
5.00% -> quantile = -0.9917, count = 132/2631
1.00% -> quantile = -1.4874, count = 27/2631
0.10% -> quantile = -2.5794, count = 3/2631
0.01% -> quantile = -3.1977, count = 1/2631
```


### 60/90 — all model (FF >= 0.4146)

![60/90 all model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/all_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 10 bins. Outside it, and so not drawn: gross 1, mid 1, x1.25 18.

```text
60-90 — gross (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 91.000000
mean : 0.133913
std  : 1.013937
min  : -1.328125
25%  : -0.557178
50%  : -0.026549
75%  : 0.579709
max  : 4.950000
win rate:: 0.494505

Averages (10.11 years total):
per year : 9.01
per month: 0.75

Tail Quantiles:
5.00% -> quantile = -0.9217, count = 5/91
1.00% -> quantile = -1.1672, count = 1/91
0.10% -> quantile = -1.3120, count = 1/91
0.01% -> quantile = -1.3265, count = 1/91
```

```text
60-90 — mid (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 91.000000
mean : 0.092069
std  : 1.003953
min  : -1.344375
25%  : -0.604818
50%  : -0.072566
75%  : 0.557290
max  : 4.820000
win rate:: 0.472527

Averages (10.11 years total):
per year : 9.01
per month: 0.75

Tail Quantiles:
5.00% -> quantile = -0.9492, count = 5/91
1.00% -> quantile = -1.1749, count = 1/91
0.10% -> quantile = -1.3274, count = 1/91
0.01% -> quantile = -1.3427, count = 1/91
```

```text
60-90 — x1.25 (all model), earnings kept
--------------------------------------------------
FF     : 0.414600
count: 91.000000
mean : -0.618195
std  : 1.074463
min  : -3.121719
25%  : -1.135758
50%  : -0.788614
75%  : 0.103674
max  : 2.820000
win rate:: 0.263736

Averages (10.11 years total):
per year : 9.01
per month: 0.75

Tail Quantiles:
5.00% -> quantile = -2.1225, count = 5/91
1.00% -> quantile = -2.7034, count = 1/91
0.10% -> quantile = -3.0799, count = 1/91
0.01% -> quantile = -3.1175, count = 1/91
```


### 30/60 — filtered model (FF >= 0.23)

![30/60 filtered model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/filtered_30_60.png)

Drawn on the reference's own axis, -1.5 to +3.5, 16 bins. Outside it, and so not drawn: gross 2, mid 3, x1.25 21.

```text
30-60 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 162.000000
mean : 0.227870
std  : 1.009804
min  : -5.000000
25%  : -0.423445
50%  : 0.111732
75%  : 0.601006
max  : 5.500000
win rate:: 0.549383

Averages (10.20 years total):
per year : 15.88
per month: 1.32

Tail Quantiles:
5.00% -> quantile = -0.7993, count = 9/162
1.00% -> quantile = -1.0619, count = 2/162
0.10% -> quantile = -4.3989, count = 1/162
0.01% -> quantile = -4.9399, count = 1/162
```

```text
30-60 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 162.000000
mean : 0.098423
std  : 1.178235
min  : -10.200000
25%  : -0.511111
50%  : 0.056200
75%  : 0.548648
max  : 3.550000
win rate:: 0.530864

Averages (10.20 years total):
per year : 15.88
per month: 1.32

Tail Quantiles:
5.00% -> quantile = -0.8543, count = 9/162
1.00% -> quantile = -1.2849, count = 2/162
0.10% -> quantile = -8.8175, count = 1/162
0.01% -> quantile = -10.0618, count = 1/162
```

```text
30-60 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 162.000000
mean : -1.713470
std  : 14.328167
min  : -181.450000
25%  : -1.000323
50%  : -0.577735
75%  : 0.192757
max  : 2.127000
win rate:: 0.314815

Averages (10.20 years total):
per year : 15.88
per month: 1.32

Tail Quantiles:
5.00% -> quantile = -2.2119, count = 9/162
1.00% -> quantile = -13.7134, count = 2/162
0.10% -> quantile = -154.7844, count = 1/162
0.01% -> quantile = -178.7834, count = 1/162
```


### 30/90 — filtered model (FF >= 0.23)

![30/90 filtered model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/filtered_30_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 34 bins. Outside it, and so not drawn: x1.25 13.

```text
30-90 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 343.000000
mean : 0.209418
std  : 0.708771
min  : -0.918147
25%  : -0.370236
50%  : 0.107692
75%  : 0.733003
max  : 2.828571
win rate:: 0.545190

Averages (10.20 years total):
per year : 33.61
per month: 2.80

Tail Quantiles:
5.00% -> quantile = -0.7177, count = 18/343
1.00% -> quantile = -0.8917, count = 4/343
0.10% -> quantile = -0.9172, count = 1/343
0.01% -> quantile = -0.9181, count = 1/343
```

```text
30-90 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 343.000000
mean : 0.182517
std  : 0.709338
min  : -1.122222
25%  : -0.389572
50%  : 0.086853
75%  : 0.717473
max  : 2.680000
win rate:: 0.539359

Averages (10.20 years total):
per year : 33.61
per month: 2.80

Tail Quantiles:
5.00% -> quantile = -0.7419, count = 18/343
1.00% -> quantile = -0.9292, count = 4/343
0.10% -> quantile = -1.0844, count = 1/343
0.01% -> quantile = -1.1184, count = 1/343
```

```text
30-90 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.230000
count: 343.000000
mean : -0.119742
std  : 0.830867
min  : -3.382394
25%  : -0.671502
50%  : -0.226892
75%  : 0.534893
max  : 2.215714
win rate:: 0.451895

Averages (10.20 years total):
per year : 33.61
per month: 2.80

Tail Quantiles:
5.00% -> quantile = -1.3917, count = 18/343
1.00% -> quantile = -2.3893, count = 4/343
0.10% -> quantile = -3.1249, count = 1/343
0.01% -> quantile = -3.3566, count = 1/343
```


### 60/90 — filtered model (FF >= 0.2)

![60/90 filtered model return distribution](plots/quotes_buf5_vol10k_noearn_xearn2/filtered_60_90.png)

Drawn on the reference's own axis, -1.5 to +3.5, 37 bins. Outside it, and so not drawn: gross 6, mid 8, x1.25 51.

```text
60-90 — gross (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 366.000000
mean : 0.102091
std  : 1.275518
min  : -1.328125
25%  : -0.633504
50%  : -0.128205
75%  : 0.486852
max  : 16.551724
win rate:: 0.439891

Averages (10.11 years total):
per year : 36.22
per month: 3.02

Tail Quantiles:
5.00% -> quantile = -0.9206, count = 19/366
1.00% -> quantile = -1.0523, count = 4/366
0.10% -> quantile = -1.3148, count = 1/366
0.01% -> quantile = -1.3268, count = 1/366
```

```text
60-90 — mid (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 366.000000
mean : 0.029797
std  : 1.302778
min  : -5.200000
25%  : -0.695671
50%  : -0.265965
75%  : 0.444044
max  : 16.417241
win rate:: 0.415301

Averages (10.11 years total):
per year : 36.22
per month: 3.02

Tail Quantiles:
5.00% -> quantile = -0.9638, count = 19/366
1.00% -> quantile = -1.3034, count = 4/366
0.10% -> quantile = -4.0503, count = 1/366
0.01% -> quantile = -5.0850, count = 1/366
```

```text
60-90 — x1.25 (filtered model), earnings kept
--------------------------------------------------
FF     : 0.200000
count: 366.000000
mean : -0.640121
std  : 2.748315
min  : -47.700000
25%  : -1.121950
50%  : -0.713054
75%  : 0.000911
max  : 7.451724
win rate:: 0.251366

Averages (10.11 years total):
per year : 36.22
per month: 3.02

Tail Quantiles:
5.00% -> quantile = -2.0288, count = 19/366
1.00% -> quantile = -2.8556, count = 4/366
0.10% -> quantile = -33.6612, count = 1/366
0.01% -> quantile = -46.2961, count = 1/366
```

