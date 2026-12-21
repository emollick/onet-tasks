# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HM\_FI-12\_market\_condition\_awards.pdf

[Open the file](inputs/HM_FI-12_market_condition_awards.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Haldane Merritt Valuation Services  |  Internal use
FI-12 v4.2  |  1
FI-12 Market-condition equity awards
Financial Instruments practice standard. Version 4.2, effective January 5, 2026. Owner: Jerry Valdez
Scope
Grant-date fair value under ASC 718 of awards that vest or pay out on stock price or relative TSR. Depart from these
settings only where the award terms require it, and say so in the exhibits.
Standard inputs
Input
Setting
Stock prices
Closing price on the grant date for the subject company and every peer. Performance from the start
of the period to the grant date is actual, not simulated.
Remaining term
Grant date to the last day of the performance period, actual days / 365.
Risk-free rate
Treasury par yield curve on the grant date, straight-line interpolation to the remaining term,
converted from semiannual bond-equivalent to continuous compounding.
Volatility
Historical, each company separately. Daily log returns on adjusted closes over a lookback equal to
the remaining term, ending on the grant date. Sample standard deviation × √252. A company with a
shorter trading history uses all of it (one-year minimum) and is footnoted.
Correlation
Pearson, same returns and lookback, each pair over its common dates. Confirm the matrix is
positive definite.
Dividends
TSR is simulated on a total-return basis. Any dividend yield in the payoff follows the award’s
dividend-equivalent terms.
Simulation
Correlated geometric Brownian motion under the risk-neutral measure. At least 250,000 paths. Simulate each daily
close in any ending averaging window (dt = 1/252). Earned shares are valued at the closing price on the last day of
the performance period and discounted at the risk-free rate. Service conditions, forfeitures and change-in-control
terms are not modeled.
Checks, shown in the exhibits
Check
Tolerance
Standard error of the fair value
0.50% of fair value or less
Discounted mean of each company’s simulated final price against its grant-date close
Within 1.00%
Fair value rerun on a second seed
Within 1.00%
Sensitivities, shown in the exhibits
One at a time, same seed as the base run: all volatilities × 1.10 and × 0.90; all pairwise correlations +0.10 and –0.10;
risk-free rate +50 bp and –50 bp.

--- page 2 of 2 ---
Haldane Merritt Valuation Services  |  Internal use
FI-12 v4.2  |  2
Exhibit set
Exhibit
Contents
1 Conclusion
Fair value per target unit, to the cent; percentage of grant-date close; aggregate fair value
2 Award terms
Terms as modeled, with agreement section references
3 Assumptions
Dates, term, rate, dividend treatment, method, sources
4 Company and peer inputs
Grant-date close, beginning average, TSR to date, volatility, correlation with the subject
company
5 Correlation matrix
Full matrix
6 Simulation results
Payout distribution, average payout, run settings, checks
7 Sensitivities
As above
Term, rate, beginning averages, TSR to date, volatilities and correlations calculate by formula in the workbook from
source data held on support tabs. Simulation outputs are pasted as values and labeled with the seed and path count.
Scripts must reproduce the pasted figures when rerun.
```

## QLLN\_peer\_price\_history.xlsx

[Open the file](inputs/QLLN_peer_price_history.xlsx) · Excel workbook, 204 KB

**Sheet: Securities**

| Quillon Photonics, Inc. (QLLN) and FY27 PSU peer group - price history |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pulled 10/08/2026. Daily closes 09/01/2023 to 09/14/2026, USD. Close = as traded. Adj Close = adjusted for splits and for dividends on ex-date. |   |   |   |   |   |   |
| Ticker | Company | Exchange | Role | First price | Last price | Note |
| QLLN | Quillon Photonics, Inc. | NASDAQ | Company | 2023-09-01 | 2026-09-14 |   |
| ATMR | Altimar Semiconductor Corp. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| BXLN | Bexley Networks, Inc. | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| BWOP | Brightwater Optical Holdings | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| CDTS | Cadmus Test Systems, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| CIRV | Cirravel Corporation | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| DNMT | Dunmore Technologies plc | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| EKPN | Elkhorn Precision Industries | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| FNWL | Fenwright Laser, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| GWKM | Graywacke Materials Corp. | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| HVIN | Halvorsen Instruments, Inc. | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| ISOT | Isotera Sensors, Inc. | NASDAQ | Peer | 2024-03-21 | 2026-09-14 | IPO priced 03/20/2024; began trading 03/21/2024 |
| KSMR | Kestridge Microelectronics | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| LMCR | Lumacore, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 | 2-for-1 split, ex-date 08/11/2025 |
| MWFS | Meridian Wafer Systems, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| NVPX | Novaplex Corporation | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| PLSC | Pallister Components, Inc. | NYSE | Peer | 2023-09-01 | 2026-09-14 |   |
| RSMC | Rushmere Circuits, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-09-14 |   |
| VLDC | Velden Communications, Inc. | NASDAQ | Peer | 2023-09-01 | 2026-08-20 | Acquired for \$41.50 cash; merger announced 05/12/2026, closed 08/21/2026; delisted |

**Sheet: Close**

| Date | QLLN | ATMR | BXLN | BWOP | CDTS | CIRV | DNMT | EKPN | FNWL | GWKM | HVIN | ISOT | KSMR | LMCR | MWFS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-09-01 | 63.79 | 105.01 | 37.59 | 42.03 | 67.9 | 47.17 | 138.26 | 73.68 | 127.3 | 56.02 | 151.85 |   | 72.26 | 76.01 | 164.5 |
| 2023-09-05 | 66.14 | 105.71 | 38.16 | 41.13 | 67.69 | 46.93 | 138.31 | 72.7 | 125.66 | 55.31 | 151.47 |   | 70.42 | 75.47 | 162.18 |
| 2023-09-06 | 63.15 | 103.29 | 38.35 | 39.63 | 67.7 | 45.41 | 135.46 | 71.61 | 122.85 | 52.84 | 148.52 |   | 68.42 | 75.52 | 156.84 |
| 2023-09-07 | 65.04 | 107.42 | 38.61 | 40.26 | 69.55 | 45.6 | 137.76 | 72.39 | 126.54 | 53.85 | 150.15 |   | 69.81 | 77.22 | 162.35 |
| 2023-09-08 | 66 | 106.56 | 38.91 | 39.38 | 68.5 | 46.76 | 136.47 | 71.69 | 126.25 | 53.47 | 150.22 |   | 68.92 | 75.67 | 160.72 |
| 2023-09-11 | 66.29 | 108.34 | 39.99 | 39.93 | 69.38 | 48.81 | 139.2 | 72.09 | 129.3 | 54.32 | 153.81 |   | 70.1 | 79.96 | 163.47 |
| 2023-09-12 | 66.8 | 106.34 | 39.44 | 39.8 | 68.68 | 49 | 139.47 | 71.75 | 128.42 | 53.91 | 153.72 |   | 70.28 | 81.37 | 164.97 |
| 2023-09-13 | 67.21 | 106.95 | 40.32 | 39.74 | 68.69 | 50.56 | 139.31 | 72.04 | 125.51 | 53.12 | 152.51 |   | 70.19 | 84.04 | 164.31 |
| 2023-09-14 | 67.01 | 106.68 | 40.04 | 40.8 | 68.08 | 50.83 | 138.81 | 72.63 | 126.53 | 52.16 | 151.88 |   | 68.74 | 86.61 | 167.41 |
| 2023-09-15 | 67.84 | 108.32 | 41.32 | 40.61 | 68.72 | 52.42 | 139.4 | 71.38 | 125.6 | 51.5 | 150.21 |   | 69.29 | 85.86 | 168.48 |
| 2023-09-18 | 67.25 | 111.79 | 41.58 | 42.8 | 68.71 | 52.29 | 140.81 | 73.35 | 127.65 | 52.64 | 153.15 |   | 69.37 | 87.95 | 171.09 |
| 2023-09-19 | 66.15 | 111.43 | 41.52 | 41.98 | 70.46 | 51.61 | 141.16 | 72.73 | 127.87 | 51.63 | 153.18 |   | 69.89 | 88.75 | 171.43 |
| 2023-09-20 | 67.89 | 114.14 | 41.7 | 41.64 | 71.31 | 51.44 | 142.5 | 72.49 | 126.95 | 52.48 | 153.13 |   | 72.82 | 90.3 | 171.94 |
| 2023-09-21 | 66.89 | 114.28 | 42.03 | 40.48 | 71.67 | 51.28 | 141.13 | 71.04 | 129.59 | 51.67 | 152.99 |   | 71.82 | 90.37 | 172.32 |
| 2023-09-22 | 66.15 | 113.94 | 41.89 | 39.79 | 69.11 | 48.53 | 140.05 | 72.27 | 126.91 | 51.27 | 151.72 |   | 69.27 | 88.29 | 168.93 |
| 2023-09-25 | 66.36 | 114.99 | 41.18 | 39.25 | 70.06 | 47.3 | 139.48 | 72.45 | 126.92 | 51.44 | 151.47 |   | 69.92 | 90.9 | 168.55 |
| 2023-09-26 | 65.31 | 115.29 | 41.42 | 39.42 | 70.68 | 46.19 | 138.22 | 72.31 | 124.75 | 50.77 | 150.44 |   | 68.44 | 89.11 | 168.25 |
| 2023-09-27 | 64.88 | 115.02 | 41.05 | 39.6 | 71.64 | 44.92 | 137.92 | 72.6 | 124.72 | 51.01 | 150.39 |   | 68.94 | 89.77 | 167.79 |
| 2023-09-28 | 64.59 | 117.34 | 41.18 | 40.64 | 73.39 | 45.41 | 138.22 | 72.77 | 125.53 | 50.87 | 151.16 |   | 69.35 | 91.34 | 170.98 |
| 2023-09-29 | 65.08 | 117.99 | 41.35 | 40.87 | 73.12 | 44.87 | 139.67 | 73.41 | 127.77 | 51.51 | 152.48 |   | 69.62 | 93.46 | 167.16 |
| 2023-10-02 | 65.93 | 119.08 | 41.58 | 41.76 | 74.83 | 45.58 | 141.79 | 73.79 | 129.28 | 52.31 | 154.22 |   | 70.29 | 94.73 | 164.5 |
| 2023-10-03 | 67.11 | 119.66 | 42.03 | 42 | 75.09 | 45.86 | 141.83 | 73.62 | 128.16 | 52.82 | 155.83 |   | 69.93 | 96.57 | 163.91 |
| 2023-10-04 | 66.42 | 118.92 | 42.11 | 41.87 | 75.29 | 45.51 | 140.32 | 73.21 | 127.98 | 53.19 | 156.23 |   | 68.4 | 96.57 | 160.14 |
| 2023-10-05 | 68.46 | 120.85 | 42.31 | 41.18 | 75.38 | 45.98 | 140.79 | 73.91 | 128.57 | 53.06 | 157.18 |   | 69.72 | 97.31 | 160.32 |
| 2023-10-06 | 69.04 | 122.03 | 42.93 | 41.36 | 76.33 | 46.52 | 144.09 | 74.3 | 131.48 | 52.81 | 157.77 |   | 70.41 | 97.96 | 160.84 |
| 2023-10-09 | 69.88 | 119.27 | 42.5 | 41.96 | 76.87 | 46.01 | 142.95 | 74.43 | 129.73 | 52.79 | 158.78 |   | 70.35 | 98.57 | 160.39 |
| 2023-10-10 | 68.46 | 119.01 | 42.86 | 42 | 75.99 | 44.86 | 141.36 | 73.84 | 125.96 | 52.77 | 157.13 |   | 69.41 | 96.52 | 161.27 |
| 2023-10-11 | 69.47 | 122.09 | 42.27 | 41.66 | 76.51 | 46.37 | 141.05 | 74.24 | 126.67 | 53.21 | 157.01 |   | 68.64 | 94.46 | 161.99 |
| 2023-10-12 | 69.66 | 122.28 | 42.61 | 41.63 | 77.04 | 45.02 | 145.13 | 74.74 | 127 | 52.89 | 154.5 |   | 67.45 | 92.81 | 161.22 |
| 2023-10-13 | 70.2 | 120.99 | 42.78 | 41.49 | 76.39 | 45.84 | 145.44 | 75.87 | 129.78 | 53.34 | 158.12 |   | 66.72 | 93.42 | 161.65 |
| 2023-10-16 | 70.17 | 121.26 | 43.47 | 41.31 | 75.99 | 46.38 | 143.68 | 75.1 | 127.32 | 53.09 | 158.79 |   | 65.99 | 92.48 | 160.86 |
| 2023-10-17 | 68.11 | 121.09 | 43.86 | 39.75 | 75.27 | 47.25 | 143.38 | 75.28 | 125.98 | 53.31 | 158.83 |   | 64.95 | 92.2 | 162.61 |
| 2023-10-18 | 68.07 | 121.67 | 43.54 | 39.85 | 74.7 | 47.33 | 143.52 | 73.84 | 123.57 | 54.24 | 157.78 |   | 64.78 | 92.51 | 161.98 |
| 2023-10-19 | 68.13 | 120.84 | 43.2 | 40.01 | 74.28 | 46.48 | 142.39 | 72.65 | 120.78 | 53.74 | 156.51 |   | 64.51 | 92.56 | 162.05 |
| 2023-10-20 | 68.84 | 120.38 | 42.19 | 41.3 | 74.6 | 46.74 | 142.01 | 71.88 | 122.99 | 53.25 | 156.64 |   | 65.07 | 92.21 | 160.74 |
| 2023-10-23 | 69.78 | 121.16 | 41.44 | 41.85 | 75.48 | 45.05 | 143.25 | 72.34 | 124.8 | 53.61 | 158 |   | 66.25 | 95.14 | 163.81 |
| 2023-10-24 | 71.53 | 121.02 | 41.11 | 42.24 | 78.96 | 46.22 | 144.85 | 72.92 | 126.85 | 54.39 | 160.77 |   | 68.47 | 97.07 | 170.02 |
| 2023-10-25 | 72.57 | 118.56 | 40.75 | 42.12 | 80.16 | 47.69 | 142.22 | 71.59 | 125.35 | 52.63 | 159.04 |   | 67.63 | 94.69 | 168.33 |
| 2023-10-26 | 73.58 | 122.27 | 40.92 | 41.99 | 78.96 | 46.07 | 142.42 | 71.51 | 124.92 | 53.56 | 159.51 |   | 68.56 | 95.6 | 170.73 |
| 2023-10-27 | 72.72 | 124.42 | 40.33 | 41.7 | 81.01 | 45.68 | 142.98 | 71.86 | 125.55 | 52.8 | 158.65 |   | 68.34 | 94.93 | 172.55 |
| 2023-10-30 | 72.69 | 122.84 | 40.89 | 40.93 | 79.95 | 45.03 | 136.76 | 71.3 | 125.44 | 51.69 | 158.9 |   | 67.81 | 93.05 | 168.28 |
| 2023-10-31 | 72.13 | 119.89 | 40.17 | 39.02 | 78.98 | 42.7 | 135.67 | 71.26 | 124.96 | 51.19 | 157.62 |   | 65.75 | 93.98 | 164.24 |
| 2023-11-01 | 73.52 | 122.88 | 39.99 | 36.68 | 79.85 | 43.21 | 136.4 | 71.6 | 124.98 | 52.92 | 156.44 |   | 66.08 | 95.39 | 167.73 |
| 2023-11-02 | 73.06 | 121.1 | 39.99 | 36.05 | 77.35 | 42.74 | 135.61 | 70.38 | 124.48 | 53.1 | 153.91 |   | 66.58 | 98.83 | 169.64 |
| 2023-11-03 | 75.19 | 122.74 | 40.09 | 36.54 | 78.64 | 42.6 | 136.32 | 70.17 | 126.68 | 53.39 | 154.47 |   | 68.33 | 99.58 | 170.43 |
| 2023-11-06 | 73.77 | 123.08 | 39.63 | 36.19 | 79.8 | 43.16 | 136.54 | 70.06 | 123.26 | 52.49 | 152.91 |   | 68.13 | 97.11 | 169.15 |
| 2023-11-07 | 71.41 | 123.32 | 40.75 | 35.64 | 80.17 | 43.29 | 136.5 | 69.21 | 122.17 | 52.39 | 153.08 |   | 67.15 | 94.25 | 165.45 |
| 2023-11-08 | 73.17 | 126.58 | 41.51 | 36.06 | 81.72 | 44.52 | 138.68 | 69.89 | 126.63 | 54.7 | 154.5 |   | 67.55 | 91.85 | 161.68 |
| 2023-11-09 | 75.15 | 130.51 | 42.23 | 36.31 | 82.68 | 42.67 | 141.14 | 70.97 | 129.53 | 55.57 | 155.81 |   | 68.33 | 91.76 | 163.2 |
| 2023-11-10 | 74.51 | 132.14 | 41.93 | 35.74 | 82.32 | 43.37 | 143.69 | 71.48 | 132.34 | 55.74 | 154.43 |   | 70 | 93.61 | 168.27 |
| 2023-11-13 | 72.3 | 134.91 | 42.36 | 35.48 | 85.41 | 44.61 | 143.04 | 72.52 | 125.21 | 56.28 | 158.14 |   | 72.77 | 93.78 | 172.82 |
| 2023-11-14 | 73.3 | 137.27 | 41.85 | 33.79 | 78.18 | 44.05 | 143.28 | 73.22 | 123.35 | 61.29 | 157.57 |   | 72.84 | 92.87 | 170.36 |
| 2023-11-15 | 72.98 | 138.98 | 42.09 | 34.47 | 79.26 | 45.03 | 144.44 | 74.6 | 120.54 | 61.32 | 160.92 |   | 73.66 | 95.72 | 173.68 |
| 2023-11-16 | 71.69 | 139.67 | 42.18 | 34.66 | 78.14 | 44.64 | 144.74 | 74.75 | 120.44 | 60.66 | 159.9 |   | 72.69 | 97.45 | 172.1 |
| 2023-11-17 | 71.72 | 141.6 | 40.39 | 34.56 | 80.96 | 41.78 | 145.94 | 74.9 | 120.37 | 59.63 | 161.33 |   | 71.67 | 96.01 | 172.64 |
| 2023-11-20 | 70.92 | 142.34 | 39.1 | 32.23 | 79.47 | 42.9 | 142.96 | 72.99 | 120.34 | 60.18 | 158.84 |   | 69.9 | 93.51 | 172.56 |
| 2023-11-21 | 68.43 | 139.57 | 38.75 | 30.8 | 76.46 | 48.33 | 140.19 | 71.94 | 117.7 | 58.54 | 156.58 |   | 68.12 | 91.22 | 168.86 |
| 2023-11-22 | 69.84 | 142.62 | 39.12 | 31.3 | 75.2 | 47.74 | 141.89 | 74.29 | 117.26 | 59.67 | 160.28 |   | 69.05 | 90.32 | 180.46 |
| 2023-11-24 | 67.81 | 139.39 | 38.78 | 29.82 | 73.83 | 47.4 | 139.31 | 74.16 | 117.28 | 60.5 | 159.76 |   | 68.31 | 90.51 | 179.46 |

… (701 more rows and more columns in the original file)

**Sheet: Adj Close**

| Date | QLLN | ATMR | BXLN | BWOP | CDTS | CIRV | DNMT | EKPN | FNWL | GWKM | HVIN | ISOT | KSMR | LMCR | MWFS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-09-01 | 62.9156 | 100.844 | 37.59 | 42.03 | 66.2166 | 47.17 | 129.309 | 70.4786 | 127.3 | 54.1765 | 147.273 |   | 69.1292 | 38.005 | 157.706 |
| 2023-09-05 | 65.2334 | 101.517 | 38.16 | 41.13 | 66.0118 | 46.93 | 129.356 | 69.5412 | 125.66 | 53.4899 | 146.905 |   | 67.369 | 37.735 | 155.482 |
| 2023-09-06 | 62.2844 | 99.1928 | 38.35 | 39.63 | 66.0216 | 45.41 | 126.69 | 68.4986 | 122.85 | 51.1012 | 144.043 |   | 65.4556 | 37.76 | 150.363 |
| 2023-09-07 | 64.1485 | 103.159 | 38.61 | 40.26 | 67.8257 | 45.6 | 128.841 | 69.2447 | 126.54 | 52.0779 | 145.624 |   | 66.7854 | 38.61 | 155.645 |
| 2023-09-08 | 65.0953 | 102.333 | 38.91 | 39.38 | 66.8017 | 46.76 | 127.635 | 68.5751 | 126.25 | 51.7104 | 145.692 |   | 65.9339 | 37.835 | 154.082 |
| 2023-09-11 | 65.3813 | 104.376 | 39.99 | 39.93 | 67.6599 | 48.81 | 130.188 | 68.9577 | 129.3 | 52.5325 | 149.174 |   | 67.0628 | 39.98 | 156.719 |
| 2023-09-12 | 65.8843 | 102.449 | 39.44 | 39.8 | 66.9773 | 49 | 130.44 | 68.6325 | 128.42 | 52.1359 | 149.087 |   | 67.235 | 40.685 | 158.157 |
| 2023-09-13 | 66.2887 | 103.036 | 40.32 | 39.74 | 66.987 | 50.56 | 130.291 | 68.9099 | 125.51 | 51.3719 | 147.913 |   | 67.1489 | 42.02 | 157.524 |
| 2023-09-14 | 66.0915 | 102.776 | 40.04 | 40.8 | 66.3922 | 50.83 | 129.823 | 69.4743 | 126.53 | 50.4435 | 147.302 |   | 65.7617 | 43.305 | 160.496 |
| 2023-09-15 | 66.9101 | 104.356 | 41.32 | 40.61 | 67.0163 | 52.42 | 130.375 | 68.2786 | 125.6 | 49.8053 | 145.683 |   | 66.2879 | 42.93 | 161.522 |
| 2023-09-18 | 66.3282 | 107.699 | 41.58 | 42.8 | 67.0065 | 52.29 | 131.694 | 70.163 | 127.65 | 50.9077 | 148.534 |   | 66.3644 | 43.975 | 164.024 |
| 2023-09-19 | 65.2433 | 107.352 | 41.52 | 41.98 | 68.7132 | 51.61 | 132.021 | 69.5699 | 127.87 | 49.931 | 148.563 |   | 66.8619 | 44.375 | 164.35 |
| 2023-09-20 | 66.9594 | 109.963 | 41.7 | 41.64 | 69.5421 | 51.44 | 133.274 | 69.3403 | 126.95 | 50.8811 | 148.514 |   | 69.665 | 45.15 | 164.839 |
| 2023-09-21 | 65.9731 | 110.098 | 42.03 | 40.48 | 69.8932 | 51.28 | 131.993 | 68.1885 | 129.59 | 50.0958 | 148.379 |   | 68.7083 | 45.185 | 165.203 |
| 2023-09-22 | 65.2433 | 109.77 | 41.89 | 39.79 | 67.3966 | 48.53 | 130.983 | 69.3691 | 126.91 | 49.708 | 147.147 |   | 66.2688 | 44.145 | 161.953 |
| 2023-09-25 | 65.4504 | 110.782 | 41.18 | 39.25 | 68.3231 | 47.3 | 130.45 | 69.5419 | 126.92 | 49.8728 | 146.905 |   | 66.8906 | 45.45 | 161.589 |
| 2023-09-26 | 64.4148 | 111.071 | 41.42 | 39.42 | 68.9277 | 46.19 | 129.271 | 69.4075 | 124.75 | 49.2232 | 145.906 |   | 65.4747 | 44.555 | 161.301 |
| 2023-09-27 | 63.9907 | 110.811 | 41.05 | 39.6 | 69.8639 | 44.92 | 128.991 | 69.6859 | 124.72 | 49.4559 | 145.857 |   | 65.9531 | 44.885 | 160.86 |
| 2023-09-28 | 63.7046 | 113.046 | 41.18 | 40.64 | 71.5705 | 45.41 | 129.271 | 69.8491 | 125.53 | 49.3202 | 146.604 |   | 66.3453 | 45.67 | 163.919 |
| 2023-09-29 | 64.1879 | 113.672 | 41.35 | 40.87 | 71.3072 | 44.87 | 130.627 | 70.4634 | 127.77 | 49.9407 | 147.884 |   | 66.6036 | 46.73 | 160.256 |
| 2023-10-02 | 65.0263 | 114.722 | 41.58 | 41.76 | 72.9748 | 45.58 | 132.61 | 70.8281 | 129.28 | 50.7163 | 149.572 |   | 67.2446 | 47.365 | 157.706 |
| 2023-10-03 | 66.1901 | 115.281 | 42.03 | 42 | 73.2284 | 45.86 | 132.648 | 70.665 | 128.16 | 51.2108 | 151.133 |   | 66.9002 | 48.285 | 157.141 |
| 2023-10-04 | 65.5096 | 114.568 | 42.11 | 41.87 | 73.4234 | 45.51 | 131.235 | 70.2714 | 127.98 | 51.5695 | 151.521 |   | 65.4365 | 48.285 | 153.526 |
| 2023-10-05 | 67.5216 | 116.428 | 42.31 | 41.18 | 73.5112 | 45.98 | 131.675 | 70.9433 | 128.57 | 51.4435 | 152.442 |   | 66.6993 | 48.655 | 153.699 |
| 2023-10-06 | 68.0936 | 117.564 | 42.93 | 41.36 | 74.4376 | 46.52 | 134.761 | 71.3177 | 131.48 | 51.2011 | 153.015 |   | 67.3594 | 48.98 | 154.197 |
| 2023-10-09 | 68.9221 | 114.906 | 42.5 | 41.96 | 74.9642 | 46.01 | 133.695 | 71.4424 | 129.73 | 51.1817 | 153.994 |   | 67.302 | 49.285 | 153.766 |
| 2023-10-10 | 67.5216 | 114.655 | 42.86 | 42 | 74.1061 | 44.86 | 132.208 | 70.8761 | 125.96 | 51.1623 | 152.394 |   | 66.4027 | 48.26 | 154.61 |
| 2023-10-11 | 68.5177 | 117.622 | 42.27 | 41.66 | 74.6132 | 46.37 | 131.918 | 71.2601 | 126.67 | 51.5889 | 152.278 |   | 65.6661 | 47.23 | 155.3 |
| 2023-10-12 | 68.7051 | 117.805 | 42.61 | 41.63 | 75.13 | 45.02 | 135.734 | 71.74 | 127 | 51.2786 | 149.843 |   | 64.5276 | 46.405 | 154.562 |
| 2023-10-13 | 69.2377 | 116.563 | 42.78 | 41.49 | 74.4961 | 45.84 | 136.024 | 72.8246 | 129.78 | 51.7149 | 153.354 |   | 63.8293 | 46.71 | 154.974 |
| 2023-10-16 | 69.2082 | 116.823 | 43.47 | 41.31 | 74.1061 | 46.38 | 134.378 | 72.0855 | 127.32 | 51.4725 | 154.004 |   | 63.1309 | 46.24 | 154.216 |
| 2023-10-17 | 67.1764 | 116.659 | 43.86 | 39.75 | 73.4039 | 47.25 | 134.097 | 72.2583 | 125.98 | 51.6858 | 154.043 |   | 62.1359 | 46.1 | 155.894 |
| 2023-10-18 | 67.1369 | 117.218 | 43.54 | 39.85 | 72.848 | 47.33 | 134.228 | 70.8761 | 123.57 | 52.5875 | 153.024 |   | 61.9733 | 46.255 | 155.29 |
| 2023-10-19 | 67.1961 | 116.418 | 43.2 | 40.01 | 72.4384 | 46.48 | 133.171 | 69.7339 | 120.78 | 52.1027 | 151.793 |   | 61.715 | 46.28 | 155.357 |
| 2023-10-20 | 67.8964 | 115.975 | 42.19 | 41.3 | 72.7505 | 46.74 | 132.816 | 68.9948 | 122.99 | 51.6277 | 151.919 |   | 62.2507 | 46.105 | 154.101 |
| 2023-10-23 | 68.8235 | 116.726 | 41.44 | 41.85 | 73.6087 | 45.05 | 133.976 | 69.4363 | 124.8 | 51.9767 | 153.238 |   | 63.3796 | 47.57 | 157.045 |
| 2023-10-24 | 70.5495 | 116.591 | 41.11 | 42.24 | 77.0024 | 46.22 | 135.472 | 69.9931 | 126.85 | 52.7329 | 155.924 |   | 65.5034 | 48.535 | 162.998 |
| 2023-10-25 | 71.5753 | 114.222 | 40.75 | 42.12 | 78.1727 | 47.69 | 133.012 | 68.7164 | 125.35 | 51.0266 | 154.246 |   | 64.6998 | 47.345 | 161.378 |
| 2023-10-26 | 72.5714 | 117.796 | 40.92 | 41.99 | 77.0024 | 46.07 | 133.199 | 68.6396 | 124.92 | 51.9282 | 154.702 |   | 65.5895 | 47.8 | 163.679 |
| 2023-10-27 | 71.7232 | 119.867 | 40.33 | 41.7 | 79.0016 | 45.68 | 133.723 | 68.9756 | 125.55 | 51.1914 | 153.868 |   | 65.3791 | 47.465 | 165.424 |
| 2023-10-30 | 71.6936 | 118.345 | 40.89 | 40.93 | 77.9679 | 45.03 | 127.906 | 68.4381 | 125.44 | 50.1152 | 154.111 |   | 64.872 | 46.525 | 161.33 |
| 2023-10-31 | 71.1413 | 115.503 | 40.17 | 39.02 | 77.0219 | 42.7 | 126.886 | 68.3997 | 124.96 | 49.6304 | 152.869 |   | 62.9013 | 46.99 | 157.457 |
| 2023-11-01 | 72.5122 | 118.383 | 39.99 | 36.68 | 77.8704 | 43.21 | 127.569 | 68.726 | 124.98 | 51.3077 | 151.725 |   | 63.217 | 47.695 | 160.803 |
| 2023-11-02 | 72.0585 | 116.668 | 39.99 | 36.05 | 75.4323 | 42.74 | 126.83 | 67.555 | 124.48 | 51.4822 | 149.271 |   | 63.6953 | 49.415 | 162.634 |
| 2023-11-03 | 74.1593 | 118.249 | 40.09 | 36.54 | 76.6904 | 42.6 | 127.494 | 67.3534 | 126.68 | 51.7634 | 149.814 |   | 65.3695 | 49.79 | 163.391 |
| 2023-11-06 | 72.7588 | 118.576 | 39.63 | 36.19 | 77.8216 | 43.16 | 127.7 | 67.2478 | 123.26 | 50.8908 | 148.301 |   | 65.1782 | 48.555 | 162.164 |
| 2023-11-07 | 70.4312 | 118.807 | 40.75 | 35.64 | 78.1824 | 43.29 | 127.663 | 66.432 | 122.17 | 50.7939 | 148.466 |   | 64.2406 | 47.125 | 158.617 |
| 2023-11-08 | 72.167 | 121.948 | 41.51 | 36.06 | 79.694 | 44.52 | 129.702 | 67.0847 | 126.63 | 53.0335 | 149.843 |   | 64.6233 | 45.925 | 155.003 |
| 2023-11-09 | 74.1199 | 125.734 | 42.23 | 36.31 | 80.6302 | 42.67 | 132.002 | 68.1213 | 129.53 | 53.877 | 151.114 |   | 65.3695 | 45.88 | 156.46 |
| 2023-11-10 | 73.4887 | 127.305 | 41.93 | 35.74 | 80.2791 | 43.37 | 134.387 | 68.6109 | 132.34 | 54.0418 | 150.151 |   | 66.9671 | 46.805 | 161.321 |
| 2023-11-13 | 71.309 | 129.973 | 42.36 | 35.48 | 83.2925 | 44.61 | 133.779 | 69.6091 | 125.21 | 54.5653 | 153.758 |   | 69.6171 | 46.89 | 165.683 |
| 2023-11-14 | 72.2952 | 132.247 | 41.85 | 33.79 | 76.2418 | 44.05 | 134.004 | 70.281 | 123.35 | 59.4227 | 153.204 |   | 69.6841 | 46.435 | 163.324 |
| 2023-11-15 | 71.9796 | 133.894 | 42.09 | 34.47 | 77.295 | 45.03 | 135.089 | 71.6056 | 120.54 | 59.4518 | 156.461 |   | 70.4686 | 47.86 | 166.507 |
| 2023-11-16 | 70.7073 | 134.559 | 42.18 | 34.66 | 76.2027 | 44.64 | 135.369 | 71.7496 | 120.44 | 58.8119 | 155.47 |   | 69.5406 | 48.725 | 165.45 |
| 2023-11-17 | 70.7369 | 136.418 | 40.39 | 34.56 | 78.9528 | 41.78 | 136.492 | 71.8936 | 120.37 | 57.8133 | 156.86 |   | 68.5648 | 48.005 | 165.969 |
| 2023-11-20 | 69.9479 | 137.131 | 39.1 | 32.23 | 77.6532 | 42.9 | 134.404 | 70.0602 | 120.34 | 58.3465 | 154.439 |   | 67.0868 | 46.755 | 165.892 |
| 2023-11-21 | 67.492 | 134.463 | 38.75 | 30.8 | 74.7121 | 48.33 | 131.8 | 69.0524 | 117.7 | 56.7565 | 152.242 |   | 65.3784 | 45.61 | 162.335 |
| 2023-11-22 | 68.8827 | 137.401 | 39.12 | 31.3 | 73.4809 | 47.74 | 133.398 | 71.3081 | 117.26 | 57.8521 | 155.839 |   | 66.271 | 45.16 | 173.487 |
| 2023-11-24 | 66.9572 | 134.289 | 38.78 | 29.82 | 72.1422 | 47.4 | 130.973 | 71.1833 | 117.28 | 58.6568 | 155.333 |   | 65.5608 | 45.255 | 172.525 |

… (701 more rows and more columns in the original file)

**Sheet: Corp Actions**

| Ex-date | Ticker | Type | Amount / ratio |
|---|---|---|---|
| 2023-09-11 | ATMR | Cash dividend | 0.34 |
| 2023-09-18 | RSMC | Cash dividend | 0.04 |
| 2023-09-20 | GWKM | Cash dividend | 0.13 |
| 2023-09-21 | EKPN | Cash dividend | 0.25 |
| 2023-11-10 | HVIN | Cash dividend | 0.39 |
| 2023-11-16 | MWFS | Cash dividend | 0.48 |
| 2023-11-20 | CDTS | Cash dividend | 0.16 |
| 2023-11-20 | DNMT | Cash dividend | 0.76 |
| 2023-11-20 | KSMR | Cash dividend | 0.23 |
| 2023-11-24 | QLLN | Cash dividend | 0.08 |
| 2023-11-27 | PLSC | Cash dividend | 0.18 |
| 2023-12-11 | ATMR | Cash dividend | 0.34 |
| 2023-12-18 | RSMC | Cash dividend | 0.04 |
| 2023-12-20 | GWKM | Cash dividend | 0.13 |
| 2023-12-21 | EKPN | Cash dividend | 0.25 |
| 2024-02-12 | HVIN | Cash dividend | 0.42 |
| 2024-02-16 | MWFS | Cash dividend | 0.52 |
| 2024-02-20 | CDTS | Cash dividend | 0.17 |
| 2024-02-20 | DNMT | Cash dividend | 0.82 |
| 2024-02-20 | KSMR | Cash dividend | 0.24 |
| 2024-02-26 | PLSC | Cash dividend | 0.19 |
| 2024-02-26 | QLLN | Cash dividend | 0.09 |
| 2024-03-11 | ATMR | Cash dividend | 0.36 |
| 2024-03-18 | RSMC | Cash dividend | 0.04 |
| 2024-03-20 | GWKM | Cash dividend | 0.14 |
| 2024-03-21 | EKPN | Cash dividend | 0.27 |
| 2024-05-10 | HVIN | Cash dividend | 0.42 |
| 2024-05-16 | MWFS | Cash dividend | 0.52 |
| 2024-05-20 | CDTS | Cash dividend | 0.17 |
| 2024-05-20 | DNMT | Cash dividend | 0.82 |
| 2024-05-20 | KSMR | Cash dividend | 0.24 |
| 2024-05-24 | QLLN | Cash dividend | 0.09 |
| 2024-05-28 | PLSC | Cash dividend | 0.19 |
| 2024-06-10 | ATMR | Cash dividend | 0.36 |
| 2024-06-17 | RSMC | Cash dividend | 0.04 |
| 2024-06-20 | GWKM | Cash dividend | 0.14 |
| 2024-06-21 | EKPN | Cash dividend | 0.27 |
| 2024-08-12 | HVIN | Cash dividend | 0.42 |
| 2024-08-16 | MWFS | Cash dividend | 0.52 |
| 2024-08-19 | CDTS | Cash dividend | 0.17 |
| 2024-08-19 | DNMT | Cash dividend | 0.82 |
| 2024-08-19 | KSMR | Cash dividend | 0.24 |
| 2024-08-26 | PLSC | Cash dividend | 0.19 |
| 2024-08-26 | QLLN | Cash dividend | 0.09 |
| 2024-09-10 | ATMR | Cash dividend | 0.36 |
| 2024-09-16 | RSMC | Cash dividend | 0.04 |
| 2024-09-20 | GWKM | Cash dividend | 0.14 |
| 2024-09-23 | EKPN | Cash dividend | 0.27 |
| 2024-11-11 | HVIN | Cash dividend | 0.42 |
| 2024-11-18 | MWFS | Cash dividend | 0.52 |
| 2024-11-19 | CDTS | Cash dividend | 0.17 |
| 2024-11-19 | DNMT | Cash dividend | 0.82 |
| 2024-11-19 | KSMR | Cash dividend | 0.24 |
| 2024-11-25 | PLSC | Cash dividend | 0.19 |
| 2024-11-25 | QLLN | Cash dividend | 0.09 |
| 2024-12-10 | ATMR | Cash dividend | 0.36 |
| 2024-12-16 | RSMC | Cash dividend | 0.04 |
| 2024-12-20 | GWKM | Cash dividend | 0.14 |
| 2024-12-23 | EKPN | Cash dividend | 0.27 |

… (75 more rows in the original file)

## Quillon\_FY27\_PSU\_Award\_Agreement.docx

[Open the file](inputs/Quillon_FY27_PSU_Award_Agreement.docx) · Word document, 41 KB

**QUILLON PHOTONICS, INC.  
2021 EQUITY INCENTIVE PLAN**

**PERFORMANCE STOCK UNIT AWARD AGREEMENT  
(Relative Total Shareholder Return)**

Quillon Photonics, Inc., a Delaware corporation (the “**Company**”), grants to the Participant the number of Performance Stock Units (“**PSUs**”) stated in the Participant’s Notice of Grant, subject to the Company’s 2021 Equity Incentive Plan (the “**Plan**”), this Agreement and Exhibits A and B. Capitalized terms not defined here have the meanings given in the Plan.

| **Grant Date**          | September 14, 2026                                         |
|-------------------------|------------------------------------------------------------|
| **Target PSUs**         | As stated in the Notice of Grant                           |
| **Maximum PSUs**        | 200% of Target PSUs                                        |
| **Performance Period**  | July 1, 2026 through June 30, 2029                         |
| **Vesting Date**        | June 30, 2029                                              |
| **Performance measure** | Relative TSR Percentile against the Peer Group (Exhibit A) |

**1. Nature of the PSUs.** Each PSU that is earned and vests represents the right to receive one share of the Company’s common stock, par value \$0.001 (a “**Share**”). Until Shares are issued the Participant has no rights as a stockholder in respect of the PSUs, except as provided in Section 4.

**2. Earning of PSUs.** The number of PSUs earned is the number of Target PSUs multiplied by the Payout Percentage determined under Exhibit A. The Compensation Committee of the Board (the “**Committee**”) will certify the Payout Percentage within 45 days after the Performance Period ends. PSUs not earned are forfeited on the last day of the Performance Period without consideration.

**3. Vesting and settlement.** Earned PSUs vest on the Vesting Date if the Participant has remained in continuous Service through that date. Vested PSUs are settled in Shares, less Shares withheld for taxes, no later than September 15, 2029. The PSUs may not be settled in cash. Shares delivered on settlement are not subject to any further holding requirement under this Agreement.

**4. Dividend equivalents.** If the Company pays a cash dividend on the Shares while the PSUs are outstanding, the Participant is credited with additional PSUs equal to the dividend per Share multiplied by the number of PSUs then held, divided by the Fair Market Value of a Share on the dividend payment date. Additional PSUs are subject to the same Payout Percentage, vesting and settlement terms as the PSUs to which they relate.

**5. Termination of Service.** (a) If Service ends before the Vesting Date for any reason other than those in (b), all PSUs are forfeited. (b) If Service ends because of death or Disability, or by Retirement at least twelve months after the Grant Date, a pro rata portion of the Target PSUs, based on days of Service during the Performance Period, remains outstanding and is earned and settled at the same time and on the same Payout Percentage as if Service had continued.

**6. Change in Control.** If a Change in Control occurs before the Performance Period ends, the Performance Period ends on the last trading day before the closing, the Company’s Ending Price is the price per Share payable in the transaction, and the resulting number of earned PSUs continues to vest on service alone through the Vesting Date, or vests in full if the award is not assumed or if the Participant’s Service is terminated without Cause within 24 months after the closing.

**7. Adjustments.** The Committee will adjust the PSUs and the prices used in Exhibit A for any stock split, reverse split, stock dividend, spin-off or similar event in accordance with Section 12 of the Plan.

**8. Taxes.** The Company will satisfy required withholding by retaining Shares with a Fair Market Value equal to the amount to be withheld, not exceeding the maximum statutory rate in the Participant’s jurisdiction.

**9. Recoupment.** The PSUs and any Shares or proceeds are subject to the Company’s Compensation Recovery Policy as in effect from time to time and to any recovery required by law or listing standards.

**10. Non-transferability.** The PSUs may not be sold, pledged or transferred other than by will or the laws of descent and distribution.

**11. General.** This Agreement is governed by the laws of the State of Delaware. It does not confer any right to continued Service. This Agreement, the Notice of Grant and the Plan are the entire agreement on this subject. If they conflict, the Plan controls.

**QUILLON PHOTONICS, INC.**

By: /s/ Rosemary Morrison  
Rosemary Morrison  
Senior Vice President, Chief People Officer

Form approved by the Compensation Committee September 14, 2026

**EXHIBIT A  
PERFORMANCE TERMS**

**A-1. Total Shareholder Return.** “**TSR**” for the Company and for each member of the Peer Group is (Ending Price ÷ Beginning Price) – 1, where each price is calculated as if every cash dividend with an ex-dividend date on or after the first day of the beginning averaging period had been reinvested in the issuer’s stock on the ex-dividend date.

**A-2. Beginning Price.** The average of the closing prices for the 20 consecutive trading days ending on and including the last trading day before the first day of the Performance Period.

**A-3. Ending Price.** The average of the closing prices for the 20 consecutive trading days ending on and including the last trading day of the Performance Period.

**A-4. Relative TSR Percentile.** The Company and the members of the Peer Group at the end of the Performance Period are ranked together by TSR, highest first. The Relative TSR Percentile is

(N – R) ÷ (N – 1) × 100

where N is the number of companies ranked, including the Company, and R is the Company’s rank (1 being the highest TSR). The result is not rounded.

**A-5. Payout Percentage.** The Payout Percentage is determined from the table below, with straight-line interpolation between the stated levels.

| **Level**       | **Relative TSR Percentile** | **Payout Percentage** |
|-----------------|-----------------------------|-----------------------|
| Below threshold | Below 25th                  | 0%                    |
| Threshold       | 25th                        | 50%                   |
| Target          | 55th                        | 100%                  |
| Maximum         | 80th or above               | 200%                  |

**A-6. Negative TSR limit.** If the Company’s TSR for the Performance Period is less than zero, the Payout Percentage will not exceed 100%, whatever the Relative TSR Percentile.

**A-7. Changes in the Peer Group.** (a) A member that is acquired, taken private or otherwise ceases to be publicly traded because of a transaction during the Performance Period is removed from the Peer Group for the whole of the Performance Period and is not replaced. (b) A member that becomes bankrupt, is liquidated or is delisted for failing to meet listing standards stays in the Peer Group with a TSR of –100%. (c) A member that spins off a business stays in the Peer Group, with the distribution treated as a reinvested dividend.

**EXHIBIT B  
PEER GROUP**

The Peer Group on the first day of the Performance Period consists of the following 18 companies:

| **No.** | **Company**                  | **Ticker** | **Exchange** |
|---------|------------------------------|------------|--------------|
| 1       | Altimar Semiconductor Corp.  | ATMR       | NASDAQ       |
| 2       | Bexley Networks, Inc.        | BXLN       | NYSE         |
| 3       | Brightwater Optical Holdings | BWOP       | NASDAQ       |
| 4       | Cadmus Test Systems, Inc.    | CDTS       | NASDAQ       |
| 5       | Cirravel Corporation         | CIRV       | NASDAQ       |
| 6       | Dunmore Technologies plc     | DNMT       | NYSE         |
| 7       | Elkhorn Precision Industries | EKPN       | NYSE         |
| 8       | Fenwright Laser, Inc.        | FNWL       | NASDAQ       |
| 9       | Graywacke Materials Corp.    | GWKM       | NYSE         |
| 10      | Halvorsen Instruments, Inc.  | HVIN       | NYSE         |
| 11      | Isotera Sensors, Inc.        | ISOT       | NASDAQ       |
| 12      | Kestridge Microelectronics   | KSMR       | NASDAQ       |
| 13      | Lumacore, Inc.               | LMCR       | NASDAQ       |
| 14      | Meridian Wafer Systems, Inc. | MWFS       | NASDAQ       |
| 15      | Novaplex Corporation         | NVPX       | NASDAQ       |
| 16      | Pallister Components, Inc.   | PLSC       | NYSE         |
| 17      | Rushmere Circuits, Inc.      | RSMC       | NASDAQ       |
| 18      | Velden Communications, Inc.  | VLDC       | NASDAQ       |

## Quillon\_FY27\_PSU\_grant\_schedule.xlsx

[Open the file](inputs/Quillon_FY27_PSU_grant_schedule.xlsx) · Excel workbook, 9 KB

**Sheet: FY27 PSU grants**

| Quillon Photonics, Inc. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FY2027 Performance Stock Unit grants - Schedule A to Compensation Committee resolutions |   |   |   |   |   |   |   |
| Grant Date: September 14, 2026    Plan: 2021 Equity Incentive Plan    Award type: PSU-TSR |   |   |   |   |   |   |   |
| Grant no. | Employee ID | Title | Grade | Section 16 officer | Target PSUs | Maximum PSUs | Status |
| PSU27-001 | Q05835 | Chief Executive Officer | E1 | Y | 54200 | 108400 | Granted |
| PSU27-002 | Q05688 | EVP, Chief Financial Officer | E2 | Y | 19800 | 39600 | Granted |
| PSU27-003 | Q01551 | EVP, Chief Operating Officer | E2 | Y | 18600 | 37200 | Granted |
| PSU27-004 | Q04648 | EVP, Chief Technology Officer | E2 | Y | 16900 | 33800 | Granted |
| PSU27-005 | Q06666 | SVP, General Counsel and Secretary | E3 | Y | 11600 | 23200 | Granted |
| PSU27-006 | Q03324 | SVP, Chief People Officer | E3 | Y | 9300 | 18600 | Granted |
| PSU27-007 | Q04712 | SVP, Worldwide Sales | E3 | Y | 10500 | 21000 | Granted |
| PSU27-008 | Q07565 | VP, Corporate Controller (PAO) | V1 | Y | 4650 | 9300 | Granted |
| PSU27-009 | Q05952 | SVP, Datacom Products | E4 | N | 6950 | 13900 | Granted |
| PSU27-010 | Q06874 | SVP, Industrial Lasers | E4 | N | 6700 | 13400 | Granted |
| PSU27-011 | Q07251 | SVP, Corporate Development | E4 | N | 5800 | 11600 | Granted |
| PSU27-012 | Q03103 | VP, Wafer Fab Operations | V1 | N | 3850 | 7700 | Granted |
| PSU27-013 | Q01625 | VP, Epitaxy Engineering | V1 | N | 3850 | 7700 | Granted |
| PSU27-014 | Q01627 | VP, Transceiver Engineering | V1 | N | 3150 | 6300 | Granted |
| PSU27-015 | Q01139 | VP, Supply Chain | V1 | N | 3500 | 7000 | Granted |
| PSU27-016 | Q05068 | VP, Quality and Reliability | V1 | N | 3850 | 7700 | Granted |
| PSU27-017 | Q07901 | VP, Product Marketing | V1 | N | 3150 | 6300 | Granted |
| PSU27-018 | Q04122 | VP, Sales, Americas | V2 | N | 2350 | 4700 | Granted |
| PSU27-019 | Q04033 | VP, Sales, EMEA | V1 | N | 3500 | 7000 | Granted |
| PSU27-020 | Q06150 | VP, Sales, Asia Pacific | V1 | N | 3500 | 7000 | Granted |
| PSU27-021 | Q03654 | VP, Information Technology | V2 | N | 2600 | 5200 | Granted |
| PSU27-022 | Q02122 | VP, Treasurer | V1 | N | 3150 | 6300 | Granted |
| PSU27-023 | Q05093 | VP, FP&amp;A | V2 | N | 2900 | 5800 | Granted |
| PSU27-024 | Q07937 | VP, Tax | V2 | N | 2350 | 4700 | Granted |
| PSU27-025 | Q06566 | VP, Investor Relations | V1 | N | 3150 | 6300 | Granted |
| PSU27-026 | Q03459 | VP, Total Rewards | V2 | N | 2900 | 5800 | Granted |
| PSU27-027 | Q02494 | VP, Assistant General Counsel | V2 | N | 2350 | 4700 | Granted |
| PSU27-028 | Q04099 | VP, Intellectual Property | V2 | N | 2900 | 5800 | Granted |
| PSU27-029 | Q05196 | VP, Packaging and Test | V1 | N | 3500 | 7000 | Granted |
| PSU27-030 | Q05082 | VP, Coherent Systems | V2 | N | 2350 | 4700 | Granted |
| PSU27-031 | Q03911 | VP, Sensing Products | V2 | N | 2600 | 5200 | Granted |
| PSU27-032 | Q06568 | VP, Customer Engineering | V2 | N | 2600 | 5200 | Withdrawn - terminated 09/11/2026, not granted |
| PSU27-033 | Q05868 | VP, Facilities and EHS | V2 | N | 2600 | 5200 | Granted |
| PSU27-034 | Q02705 | VP, Internal Audit | V1 | N | 4200 | 8400 | Granted |
| PSU27-035 | Q04641 | VP, Program Management | V1 | N | 4200 | 8400 | Granted |
| PSU27-036 | Q07421 | VP, Silicon Photonics | V2 | N | 2900 | 5800 | Granted |
|   |   | Total granted |   |   | 240350 | 480700 |   |

## Richardson\_Quillon\_client\_answers.eml

[Open the file](inputs/Richardson_Quillon_client_answers.eml) · email, 2 KB

```
From: Brandon Richardson <brichardson@haldanemerritt.com>
To: Melissa Vega <mvega@haldanemerritt.com>
Cc: Jesse Nichols <jnichols@haldanemerritt.com>
Date: Mon, 12 Oct 2026 16:42:18 -0700
Subject: Quillon Photonics HM-26-41873 - client answers and files

Melissa,

Off the phone with Nicole Rice (stock plan manager) and Roy Cook (assistant controller) at Quillon. Their answers:

1. Grant date. Committee approved the awards on Monday, September 14, and grantees had the key terms the same day. Roy has concluded September 14 is the grant date for ASC 718.

2. Agreement. The form in the folder is final. Every grantee is on the same form. No side letters, no post-vesting hold.

3. Dividends. Quillon pays $0.10 a quarter. Dividend equivalents are credited as extra PSUs, as Section 4 says.

4. Velden. The buyout closed August 21, so it comes out of the peer group under A-7(a). That leaves 17 peers. No other peer has a deal pending that Nicole knows of.

5. Grant schedule. 36 lines were approved by title. The VP, Customer Engineering left on September 11 and that award was not granted. The line stays on the schedule marked Withdrawn. The other 35 went out.

6. Aggregate. Nicole needs the Section 16 officers in total and one by one for the proxy tables, and everyone else as one number. Use target units.

7. Retirement and forfeitures. Roy handles attribution and forfeitures on his side. He only needs our fair value.

I pulled prices on October 8 for Quillon and all 18 original peers, with adjusted closes and the corporate actions. Isotera only started trading in March 2024. Treasury curve is the September file from the Treasury site.

Files in the engagement folder:
  Quillon_FY27_PSU_Award_Agreement.docx
  Quillon_FY27_PSU_grant_schedule.xlsx
  QLLN_peer_price_history.xlsx
  treasury_par_yield_curve_2026-09.csv

Their fiscal Q1 closed September 30. Roy wants the number by October 20, and Penhallow & Reyes (auditors) will ask for the exhibits right after.

Brandon

Brandon Richardson
Senior Manager, Equity Compensation Valuation
Haldane Merritt Valuation Services
San Francisco
```

## treasury\_par\_yield\_curve\_2026-09.csv

[Open the file](inputs/treasury_par_yield_curve_2026-09.csv) · CSV table, 2 KB

| Date | 1 Mo | 1.5 Mo | 2 Mo | 3 Mo | 4 Mo | 6 Mo | 1 Yr | 2 Yr | 3 Yr | 5 Yr | 7 Yr | 10 Yr | 20 Yr | 30 Yr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 09/30/2026 | 3.71 | 3.71 | 3.68 | 3.65 | 3.62 | 3.55 | 3.45 | 3.38 | 3.41 | 3.55 | 3.73 | 3.97 | 4.57 | 4.62 |
| 09/29/2026 | 3.70 | 3.70 | 3.69 | 3.66 | 3.62 | 3.58 | 3.47 | 3.41 | 3.44 | 3.57 | 3.76 | 4.00 | 4.58 | 4.62 |
| 09/28/2026 | 3.70 | 3.71 | 3.69 | 3.67 | 3.63 | 3.56 | 3.49 | 3.42 | 3.45 | 3.58 | 3.76 | 4.01 | 4.57 | 4.62 |
| 09/25/2026 | 3.72 | 3.70 | 3.68 | 3.68 | 3.64 | 3.58 | 3.49 | 3.45 | 3.48 | 3.61 | 3.80 | 4.03 | 4.60 | 4.65 |
| 09/24/2026 | 3.71 | 3.70 | 3.69 | 3.68 | 3.64 | 3.60 | 3.52 | 3.48 | 3.52 | 3.64 | 3.83 | 4.07 | 4.63 | 4.68 |
| 09/23/2026 | 3.71 | 3.70 | 3.69 | 3.68 | 3.64 | 3.60 | 3.52 | 3.47 | 3.52 | 3.66 | 3.85 | 4.08 | 4.64 | 4.70 |
| 09/22/2026 | 3.72 | 3.72 | 3.69 | 3.68 | 3.66 | 3.59 | 3.54 | 3.54 | 3.58 | 3.71 | 3.91 | 4.14 | 4.71 | 4.75 |
| 09/21/2026 | 3.73 | 3.72 | 3.70 | 3.68 | 3.66 | 3.60 | 3.55 | 3.52 | 3.58 | 3.71 | 3.92 | 4.14 | 4.71 | 4.76 |
| 09/18/2026 | 3.71 | 3.69 | 3.68 | 3.68 | 3.64 | 3.58 | 3.51 | 3.48 | 3.53 | 3.66 | 3.86 | 4.10 | 4.66 | 4.72 |
| 09/17/2026 | 3.73 | 3.70 | 3.69 | 3.69 | 3.64 | 3.59 | 3.53 | 3.51 | 3.56 | 3.70 | 3.89 | 4.13 | 4.70 | 4.76 |
| 09/16/2026 | 3.71 | 3.72 | 3.70 | 3.67 | 3.66 | 3.62 | 3.54 | 3.55 | 3.60 | 3.74 | 3.93 | 4.17 | 4.73 | 4.79 |
| 09/15/2026 | 3.73 | 3.70 | 3.70 | 3.68 | 3.65 | 3.60 | 3.55 | 3.55 | 3.59 | 3.72 | 3.92 | 4.16 | 4.72 | 4.77 |
| 09/14/2026 | 3.71 | 3.70 | 3.69 | 3.67 | 3.64 | 3.59 | 3.52 | 3.49 | 3.54 | 3.68 | 3.88 | 4.12 | 4.69 | 4.74 |
| 09/11/2026 | 3.71 | 3.70 | 3.69 | 3.68 | 3.63 | 3.57 | 3.52 | 3.47 | 3.51 | 3.66 | 3.86 | 4.09 | 4.67 | 4.72 |
| 09/10/2026 | 3.71 | 3.70 | 3.69 | 3.67 | 3.64 | 3.59 | 3.53 | 3.49 | 3.55 | 3.70 | 3.89 | 4.13 | 4.71 | 4.75 |
| 09/09/2026 | 3.71 | 3.70 | 3.69 | 3.67 | 3.64 | 3.60 | 3.53 | 3.51 | 3.57 | 3.70 | 3.91 | 4.15 | 4.71 | 4.76 |
| 09/08/2026 | 3.71 | 3.70 | 3.68 | 3.67 | 3.64 | 3.59 | 3.53 | 3.52 | 3.57 | 3.70 | 3.93 | 4.16 | 4.72 | 4.79 |
| 09/04/2026 | 3.70 | 3.70 | 3.68 | 3.66 | 3.63 | 3.58 | 3.51 | 3.48 | 3.52 | 3.66 | 3.86 | 4.12 | 4.69 | 4.75 |
| 09/03/2026 | 3.70 | 3.70 | 3.68 | 3.66 | 3.64 | 3.57 | 3.49 | 3.45 | 3.52 | 3.65 | 3.85 | 4.09 | 4.68 | 4.72 |
| 09/02/2026 | 3.71 | 3.70 | 3.70 | 3.67 | 3.64 | 3.58 | 3.50 | 3.47 | 3.53 | 3.66 | 3.87 | 4.11 | 4.69 | 4.74 |
| 09/01/2026 | 3.70 | 3.70 | 3.68 | 3.67 | 3.64 | 3.58 | 3.53 | 3.51 | 3.57 | 3.70 | 3.92 | 4.15 | 4.72 | 4.77 |
