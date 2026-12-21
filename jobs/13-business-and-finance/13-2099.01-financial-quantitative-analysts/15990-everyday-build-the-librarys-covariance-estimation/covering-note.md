The covariance module, its tests, the 1.8.0 `__init__.py` and the baseline workbook are ready. All 69 tests pass, including the existing `returns.py` ones. I also recomputed every workbook figure by a separate route; the two agree to within 1e-9.

**Baseline as of 12 June 2026** (20 tickers, 504 rows from 3 July 2024)

| | EWMA | Shrinkage |
|---|---|---|
| Reference book, one-day volatility | $424,746 | $439,309 |
| Smallest eigenvalue, before → after repair | -0.0035 → 0.0001 | 0.0749, no repair needed |
| Shrinkage intensity (lambda) | n/a | 0.073 |
| Complete rows | 291 (not used by this method) | 291 |

**Elizabeth and Alejandra: two points on the inputs.** I followed the specification and data as given; neither point holds up the merge.

1. **RSU duplicates RS and USDCAD.** It is RS less USDCAD by construction, so the matrix is close to singular.
   - **EWMA:** RSU is the reason the matrix needs repair. Without it, the smallest eigenvalue is 0.036. With it, the repaired matrix has a condition number of about 41,000, so treat hedge ratios from its inverse with care.
   - **Shrinkage:** RSU's short history cuts the sample from 446 complete rows to 291. Shrinking also breaks the link between the three series. RS less USDCAD less RSU shows 0.55% daily volatility, against about 0.06% measured directly.
   - **Suggestion:** for hedge ratios, leave RSU out and carry its exposure on RS and USDCAD. On that basis the book comes to $423,842 (EWMA) and $440,713 (shrinkage).

2. **The wheat returns around 3 July 2025 look wrong.** ZW, KE and MWE rose 14%, 14% and 11% that day, then fell 10%, 10% and 8% on 7 July. Please have someone check those settlements. Leaving out both days changes the book by -0.6% (EWMA) and -1.1% (shrinkage).

**Vincent:**
- The module imports only the standard library, numpy and pandas. `_common.py` and `returns.py` are unchanged.
- I made three choices where the specification is silent:
  - A matrix within 1e-8 of the eigenvalue floor counts as meeting it.
  - Lambda is 1 when every sample correlation is zero.
  - `nearest_correlation` also rejects a matrix whose row and column tickers differ.

**Priya:**
- The workbook holds values only, at full precision, with tickers along both edges.
- To reproduce it, call `build_covariance(panel[tickers], method=..., asof="2026-06-12")`, with the tickers marked Y in `universe.csv`, in file order. Drop BFSTL before the call, because its short history raises an error.
- Volatilities are the same under both methods, as specified, so there is one Vol sheet.

Files are in `output/`:
- nlq/covariance.py
- nlq/__init__.py
- tests/test_covariance.py
- cov_baseline_20260612.xlsx
