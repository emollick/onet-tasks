# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CONTRIBUTING.md

[Open the file](inputs/CONTRIBUTING.md) · text, 2 KB

# Contributing to nlq

Maintainer: Vincent Willis. Last revised 2 March 2026.

## Layout

```
nlq/
    __init__.py        public names and version
    _common.py         constants, exceptions, input checks
    returns.py         return construction
    <module>.py        one module per capability
tests/
    test_<module>.py   one test file per module
data/                  reference data used for baseline runs
```

Run the tests from the folder that contains `nlq/`:

```
python -m pytest
```

## Environment

Python 3.10 or later. The library itself may import only the standard library,
numpy and pandas. Tests may also use pytest. scipy, statsmodels and scikit-learn
are not installed on the overnight batch servers, so please do not import them,
even as an option.

## Code

1. Type hints on every public function.
2. numpy-style docstrings: what it does, Parameters, Returns, Raises, and the
   formula or the reference where there is one. Say what units a number is in.
3. Data comes first as a positional argument. Every setting is keyword-only.
4. Functions are pure. Never change the caller's object, never print, never
   read or write files.
5. Use the checks and exceptions in `_common.py`. Messages name the ticker,
   pair or argument at fault, so that the overnight log can be read without
   a debugger.
6. Results keep the caller's ticker order and labels.
7. No loop over dates where an array operation will do.
8. Helpers that are not public start with an underscore.

## Tests

1. Expected values are worked by hand, taken from a published example, or
   computed by a separate and simpler route. Do not paste in what the function
   returned.
2. Cover the error paths as well as the normal ones.
3. Tests build their own small inputs. They do not read `data/`.
4. The full suite should run in under 30 seconds.

## Release

Add new public names to `nlq/__init__.py`. A new module raises the minor
version and sets the patch number to zero.

## QL-2026-14\_covariance\_spec.docx

[Open the file](inputs/QL-2026-14_covariance_spec.docx) · Word document, 42 KB

**nlq.covariance: functional specification**

| **Item**       | **Detail**                                                         |
|----------------|--------------------------------------------------------------------|
| Reference      | QL-2026-14, version 1.1, 9 June 2026                               |
| Author         | Alejandra McDonald, Quantitative Analytics                         |
| Approved       | Elizabeth Robinson, Head of Quantitative Analytics, 10 June 2026   |
| First users    | Market Risk (Priya Barnes); Crush and Oilseeds desk (Pedro Miller) |
| Target release | nlq 1.8.0                                                          |

| **Version** | **Date**    | **Change**                                                                                                                                                                                                                         |
|-------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 22 May 2026 | First issue for comment.                                                                                                                                                                                                           |
| 1.1         | 9 June 2026 | Shrinkage target changed from constant correlation to zero correlation (see 3.3). Eigenvalue floor raised from 1e-6 to 1e-4 at the request of Market Risk, who invert the matrix for hedge ratios. Baseline run added (section 6). |

#### 1. Purpose

Market Risk, the Crush desk and the research group each compute their own covariance matrices in their own spreadsheets, and the three do not agree. This module gives the library one tested way to estimate volatilities, correlations and covariances for the futures and FX universe, with two methods: an exponentially weighted estimate for day-to-day risk, and a shrinkage estimate for hedge ratios and allocation work.

In both methods volatility and correlation are estimated separately and then combined, because volatility moves faster than correlation and needs a shorter memory.

#### 2. Input

A returns panel as produced by nlq.returns: log returns in decimal form, one row per date, one column per ticker, NaN where the venue was closed or the series had not started. Points that matter for this module:

- The first return after a closed day covers more than one day. Use it as it stands. Do not rescale it and do not fill the closed day with zero.

- Histories differ in length. The internal USD canola series (RSU) has been kept only since March 2025.

- Holidays differ by venue, so pairs of series have different sets of common dates. A matrix of pairwise correlations can therefore have a negative eigenvalue, and section 3.4 deals with that.

#### 3. Methods

Let the estimation window hold N rows, the last being the as-of date. The age a_t of a row is the number of panel rows between it and the as-of row, so the as-of row has age 0. Age counts every row of the panel, including rows on which a given series is missing. For half-life h:

> w_t(h) = 0.5 ^ (a_t / h)

##### 3.1 EWMA volatility

Daily returns are taken to have zero mean. For series i, summing over the rows where r_it is present:

> vol_i = sqrt( SUM_t w_t r_it^2 / SUM_t w_t )

##### 3.2 EWMA correlation

Also zero mean. For each pair i, j, all three sums run over the rows where both returns are present:

> corr_ij = SUM_t w_t r_it r_jt / sqrt( SUM_t w_t r_it^2 \* SUM_t w_t r_jt^2 )

The function returns the pairwise matrix as estimated. It does not repair it.

##### 3.3 Shrinkage correlation

Equal weights, using only the rows of the window on which every series is present (n rows). The sample correlation is shrunk towards the identity, with the intensity set analytically as in Schäfer and Strimmer (2005), “A shrinkage approach to large-scale covariance matrix estimation”, Statistical Applications in Genetics and Molecular Biology 4(1), article 32. With x_ki the return standardised by its sample mean and its sample standard deviation (divisor n - 1):

> w_kij = x_ki \* x_kj  
> wbar_ij = (1/n) SUM_k w_kij  
> r_ij = n/(n-1) \* wbar_ij  
> var_ij = n/(n-1)^3 \* SUM_k (w_kij - wbar_ij)^2  
>   
> lambda = SUM\_{i\<\>j} var_ij / SUM\_{i\<\>j} r_ij^2, limited to the range 0 to 1  
> corr_ij = (1 - lambda) \* r_ij for i \<\> j, corr_ii = 1

Version 1.0 used the constant-correlation target of Ledoit and Wolf. That target suits a set of equities. Our universe mixes crops, energy, livestock and currencies, and USDCAD tends to move against much of the rest, so a common positive average is a poor prior.

##### 3.4 Nearest correlation matrix

If the smallest eigenvalue of a correlation matrix is below the floor, replace the matrix with the nearest one, in Frobenius norm, that has a unit diagonal and no eigenvalue below the floor. Use alternating projections with Dykstra’s correction, as in Higham (2002), “Computing the nearest correlation matrix: a problem from finance”, IMA Journal of Numerical Analysis 22(3). Clipping the eigenvalues once and rescaling is not sufficient, since the result is valid but not the nearest. The smallest eigenvalue of the result should meet the floor to within 1e-8. A matrix that already meets the floor is returned unchanged.

##### 3.5 Combination

The volatilities are the EWMA volatilities of 3.1 under both methods. The correlation is that of 3.2 for method “ewma” and that of 3.3 for method “shrinkage”, passed through 3.4 in either case. For a horizon of H trading days, scaling by the square root of time:

> cov_ij = H \* vol_i \* vol_j \* corr_ij

#### 4. Public interface

> ewma_volatility(returns, \*, half_life=42, min_obs=60) -\> Series  
> ewma_correlation(returns, \*, half_life=126, min_obs=120) -\> DataFrame  
> shrinkage_correlation(returns, \*, min_obs=120) -\> tuple\[DataFrame, float\]  
> nearest_correlation(corr, \*, eig_floor=1e-4, tol=1e-10, max_iter=500)  
> -\> DataFrame  
> build_covariance(returns, \*, method="ewma", asof=None, lookback=504,  
> vol_half_life=42, corr_half_life=126, min_vol_obs=60,  
> min_corr_obs=120, eig_floor=1e-4, horizon_days=1)  
> -\> CovarianceResult

The first three functions use every row they are given. build_covariance selects the window: the last lookback rows on or before asof, or all of them if there are fewer. If asof is None it is the last date in the panel. If it is not a panel date, the last panel date before it applies.

CovarianceResult is a frozen dataclass with these fields:

| **Field**                  | **Content**                                                 |
|----------------------------|-------------------------------------------------------------|
| cov                        | Covariance over horizon_days, DataFrame                     |
| corr                       | Correlation used in cov, after any repair, DataFrame        |
| vol                        | One-day volatility in decimal form, not annualised, Series  |
| method                     | "ewma" or "shrinkage"                                       |
| asof, window_start         | Last and first dates of the window actually used            |
| n_rows, n_complete_rows    | Rows in the window; rows on which every series is present   |
| shrinkage                  | lambda for "shrinkage", None for "ewma"                     |
| min_eig_raw, min_eig_final | Smallest eigenvalue of the correlation before and after 3.4 |
| psd_adjusted               | True if 3.4 changed the matrix                              |
| frobenius_shift            | Frobenius norm of the change made by 3.4, 0.0 if none       |

#### 5. Error handling

| **Condition**                                                                                       | **Raise**                                             |
|-----------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| Panel breaks the layout rules                                                                       | InvalidPanelError, through check_panel                |
| A series has fewer than the minimum observations in the window                                      | InsufficientDataError naming the ticker and its count |
| A pair has fewer than the minimum common dates                                                      | InsufficientDataError naming the pair and its count   |
| Too few complete rows for shrinkage                                                                 | InsufficientDataError giving the count                |
| A series has zero variance in the window, so its correlation is undefined                           | InsufficientDataError naming the ticker               |
| No panel date on or before asof                                                                     | InsufficientDataError                                 |
| nearest_correlation input is not square, not symmetric, has missing values or lacks a unit diagonal | ValueError saying which                               |
| 3.4 does not converge within max_iter                                                               | ConvergenceError                                      |
| Unknown method, or a half-life, lookback or horizon that is not positive                            | ValueError                                            |

#### 6. Baseline run

Each new module is released with a baseline that Market Risk loads into its own checks. Run build_covariance with default settings, once for each method, on returns_panel_20260612.csv as of 12 June 2026, for the tickers marked Y under in_baseline in universe.csv, in that file’s order. Barge freight (BFSTL) is marked N until it has enough history.

Deliver the results as cov_baseline_20260612.xlsx with these sheets:

| **Sheet**                 | **Content**                                                                                                                                                                                             |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Summary                   | Settings used, library version, and every scalar field of both results side by side. Also the one-day dollar volatility of the reference book under each method, from ref_exposure_usd in universe.csv. |
| Vol                       | Ticker, description, group, one-day volatility, annualised volatility                                                                                                                                   |
| Corr_EWMA, Corr_Shrinkage | Correlation matrices as used                                                                                                                                                                            |
| Cov_EWMA, Cov_Shrinkage   | One-day covariance matrices at full precision                                                                                                                                                           |

ref_exposure_usd is a signed US dollar exposure to each listed series. Futures quoted in other currencies are entered at their dollar value, and the currency exposure is carried on the FX lines. With x the vector of exposures, the reference book volatility is sqrt(x’ cov x).

#### 7. Outside version 1

Settlement times differ across venues (palm oil and rapeseed settle before the Chicago close), which lowers measured correlation with the US contracts. A correction for this is planned for version 2. Seasonal volatility, GARCH forecasts and stressed correlations are also left for later modules.

## data/returns\_panel\_20260612.csv

[Open the file](inputs/data/returns_panel_20260612.csv) · CSV table, 145 KB

| date | ZC | ZW | KE | MWE | ZS | ZM | ZL | ZO | ZR | RS | RSU | ECO | FCPO | CL | HO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-06-15 | 0.004788 | 0.018983 | 0.016955 | 0.030203 | 0.016809 | 0.005353 | 0.021499 | 0.023857 | 0.002749 | 0.002061 |   | -0.002481 | 0.01137 | 0.030399 | 0.016744 |
| 2023-06-16 | -0.002388 | -0.014019 | -0.021738 | -0.022229 | -0.02471 | -0.022229 | -0.026588 | -0.005431 | -0.010147 | -0.023194 |   | -0.014464 | -0.036224 | 0.023173 | 0.015383 |
| 2023-06-19 |   |   |   |   |   |   |   |   |   | 0.008651 |   | -0.000481 | -0.009752 |   |   |
| 2023-06-20 | -0.004684 | 0.012416 | 0.000379 | 0.004251 | -0.016887 | -0.009347 | -0.026037 | -0.033448 | 0.018324 | -0.005593 |   | 0.001223 | -0.00905 | -0.024258 | -0.039123 |
| 2023-06-21 | 0.04259 | 0.017666 | 0.025148 | 0.005404 | 0.046898 | 0.041086 | 0.054417 | 0.027645 | 0.005591 | 0.026635 |   | 0.015075 | 0.012492 | 0.013672 | 0.002089 |
| 2023-06-22 | -0.001934 | -0.007663 | 0.0116 | 0.002108 | -0.004947 | 0.014721 | -0.039323 | -0.003999 | -0.012846 | -0.02548 |   | -0.039268 | 0.006697 | -0.017025 | -0.004675 |
| 2023-06-23 | 0.013371 | -0.010732 | -0.012118 | 0.000602 | 0.000301 | 0.00432 | -0.006364 | 0.002388 | 0.007749 | -0.00195 |   | -0.010777 | 0.003771 | 0.013455 | 0.016404 |
| 2023-06-26 | -0.01007 | 0.001301 | -0.010277 | -0.003407 | 0.016862 | 0.002687 | 0.043393 | -0.043273 | 0.018842 | 0.017427 |   | 0.007994 | 0.014604 | 0.029929 | 0.01394 |
| 2023-06-27 | 0.004039 | -0.011581 | -0.007994 | -0.01097 | -0.0075 | 0.008357 | -0.037292 | -0.023311 | -0.007091 | -0.013883 |   | -0.016446 | -0.012715 | -0.048794 | -0.042284 |
| 2023-06-28 | -0.002533 | 0.008565 | 0.000536 | 0.016074 | 0.007265 | -0.001103 | 0.026852 | 0.013561 | -0.01031 | 0.028459 |   | 0.019753 | 0.044424 | 0.014394 | 0.006877 |
| 2023-06-29 | 0.00589 | 0.006025 | 0.001696 | -0.004388 | 0.002075 | 0.005285 | -0.006071 | -0.02141 | 0.010768 | -0.017963 |   | -0.002853 |   | 0.009433 | 0.010412 |
| 2023-06-30 | 0.003973 | -0.030101 | -0.001775 | -0.013088 | 0.012038 | 0.010094 | 0.02185 | 0.004237 | 0.014475 | 0.029891 |   | 0.011706 | -0.00269 | 1.4e-05 | -0.005752 |
| 2023-07-03 | -0.014046 | 0.002063 | -0.002729 | -0.004363 | -0.018376 | -0.021321 | -0.007241 | -0.006386 | 0.003893 |   |   | 8.9e-05 | -0.002997 | 0.004551 | 0.01201 |
| 2023-07-04 |   |   |   |   |   |   |   |   |   | 0.029594 |   | 0.028768 | 0.037712 |   |   |
| 2023-07-05 | -0.021108 | -0.051133 | -0.003002 | -0.010097 | 0.028251 | -0.013947 | 0.105024 | -0.000515 | 0.060511 | 0.012481 |   | -0.003454 | 0.013184 | -0.0248 | -0.025105 |
| 2023-07-06 | 0.009053 | 0.002022 | 0.007627 | -0.000163 | 0.006838 | 0.001006 | 0.018733 | -0.004968 | -0.001736 | 0.020993 |   | 0.014979 | 0.009179 | 0.02903 | 0.02778 |
| 2023-07-07 | 0.010663 | -0.012139 | -0.007373 | -0.010712 | 3.9e-05 | -0.000888 | 0.005876 | -0.002271 | -0.003386 | 0.009577 |   | -0.003163 | -0.002257 | 0.012194 | 0.001655 |
| 2023-07-10 | 0.008264 | -0.006135 | 0.003509 | -0.002502 | 0.002179 | 0.02674 | -0.036 | 0.014622 | -0.021235 | -0.014371 |   | -0.006307 | 0.028444 | -0.036852 | -0.016866 |
| 2023-07-11 | 0.003786 | -0.010543 | -0.018333 | -0.001466 | 0.010088 | 0.012729 | 0.003853 | -0.009678 | 0.007568 | 0.014641 |   | 0.003725 | 0.00612 | 0.004207 | -0.010118 |
| 2023-07-12 | 0.008534 | 0.020343 | 0.029434 | 0.011196 | 0.000525 | -0.004605 | 0.013835 | 0.033748 | 0.004253 | -0.006791 |   | 0.018251 | 0.022074 | -0.019964 | -0.016667 |
| 2023-07-13 | -0.003265 | 0.013257 | 0.02057 | -0.006981 | -0.003062 | -0.001607 | 0.001038 | -0.003684 | -0.007895 | 0.007853 |   | 9.7e-05 | -0.004118 | -0.004361 | 0.000412 |
| 2023-07-14 | 0.001556 | -0.000634 | 0.015957 | 0.011136 | 0.005933 | 0.009062 | -0.000317 | -0.053404 | 0.02667 | -0.005954 |   | 0.011429 | 0.00721 | -0.00021 | -0.006812 |
| 2023-07-17 | 0.011636 | -0.004599 | -0.004311 | -0.003116 | 0.014678 | 0.009995 | 0.018518 | -0.00275 | 0.002496 | 0.020486 |   | 0.014158 | 0.017562 | 0.006339 | 0.011757 |
| 2023-07-18 | -0.011994 | -0.000381 | -0.000183 | 0.003061 | -0.004946 | 0.0011 | -0.014907 | 0.000829 | 0.017641 | 0.001045 |   | -0.000871 | -0.00262 | -0.004574 | -0.02391 |
| 2023-07-19 | -0.007467 | -0.008627 | -0.00931 | -0.011649 | -0.012136 | -0.010151 | -0.017027 | -0.028614 | -0.012728 | 6.6e-05 |   | 0.018739 |   | -0.00346 | 0.006413 |
| 2023-07-20 | -0.018309 | 0.007964 | 0.025298 | 0.009624 | -0.008283 | -0.009818 | -0.012041 | -0.023523 | 0.013098 | -0.003347 |   | 0.006495 | 0.015334 | 0.000775 | 0.000566 |
| 2023-07-21 | 0.000573 | -0.013683 | -0.006778 | -0.008628 | -0.00862 | 0.013781 | -0.037689 | -0.07867 | 0.013883 | -0.023525 |   | -0.015719 | -0.035517 | -0.038804 | -0.043759 |
| 2023-07-24 | 0.013388 | 0.006884 | 0.011801 | 0.015751 | -0.016784 | -0.016793 | 0.002333 | 0.028507 | 7.9e-05 | -0.001313 |   | -0.006513 | -0.004306 | -0.005936 | 0.014156 |
| 2023-07-25 | -0.004887 | -0.007498 | -0.002696 | -0.004159 | 0.014481 | 0.024323 | 0.025836 | -0.003018 | -0.003014 | 0.024956 |   | 0.017474 | 0.01517 | 0.008777 | 0.004772 |
| 2023-07-26 | -0.020166 | -0.007525 | -0.019988 | 0.005792 | -0.030584 | -0.018765 | -0.046382 | -0.040823 | 0.007319 | -0.027331 |   | -0.021556 | -0.022666 | -0.003378 | -0.022559 |
| 2023-07-27 | 0.007393 | 0.000305 | 0.004679 | -0.00108 | 0.001428 | 0.01391 | -0.015902 | 0.003046 | 0.008135 | -0.019419 |   | -0.011957 | -0.020737 | 0.000507 | 0.006262 |
| 2023-07-28 | 0.018385 | 0.002614 | 0.009172 | -0.009146 | 0.019584 | 0.033488 | 0.001513 | 0.032465 | 0.000713 | -0.014182 |   | -0.011483 | -0.046233 | -0.014453 | -0.015276 |
| 2023-07-31 | 0.00509 | 0.008582 | -0.009066 | -0.003935 | 0.017441 | 0.009523 | 0.015289 | -0.003658 | -0.001786 | 0.009564 |   | 0.002194 | 0.020106 | 0.010221 | 0.010384 |
| 2023-08-01 | 0.005502 | -0.016688 | 0.000893 | -9.7e-05 | -0.006373 | 0.016959 | -0.033824 | -0.02336 | -0.022167 | 0.001824 |   | -0.00904 | 0.01804 | -0.012518 | -0.035625 |
| 2023-08-02 | -0.004137 | -0.01116 | -0.009262 | -0.014964 | -0.019479 | -0.027678 | -0.012857 | -0.009975 | 0.00297 | -0.007256 |   | -0.008878 | -0.016897 | -0.005049 | -0.00288 |
| 2023-08-03 | 0.024278 | 0.040444 | 0.042159 | 0.037826 | -1.3e-05 | 0.001242 | -0.005971 | 0.018019 | -0.022866 | -0.008841 |   | -0.003764 | -0.009153 | 0.000912 | -0.008732 |
| 2023-08-04 | -0.019899 | -0.025981 | -0.01688 | -0.017039 | -0.027833 | -0.032452 | -0.006086 | -0.03453 | -0.011872 | -0.015366 |   | -0.003887 | 0.018633 | -0.006036 | -0.005864 |
| 2023-08-07 | -0.006619 | -0.008473 | -0.020782 | -0.003507 | -0.002149 | -0.014935 | 0.025458 | 0.007472 | -0.013682 |   |   | 0.025913 | 0.022933 | -0.012983 | -0.010826 |
| 2023-08-08 | -0.003597 | 0.005084 | 0.009976 | 0.0047 | 0.002697 | 6.5e-05 | -0.005272 | -0.008329 | 0.028651 | 0.019258 |   | 0.001347 | 0.023664 | 0.009956 | 0.003805 |
| 2023-08-09 | 0.013952 | 0.004575 | -0.001004 | 0.000425 | 0.002894 | -0.010214 | 0.012431 | 0.029152 | -0.005379 | 0.00825 |   | 0.006752 | 0.035084 | -0.008084 | -0.003335 |
| 2023-08-10 | -0.011677 | -0.013683 | -0.012207 | -0.013578 | -0.012908 | -0.005622 | -0.021159 | -0.02391 | -0.016236 | -0.018972 |   | -0.018111 | -0.01859 | 0.004338 | -0.013278 |
| 2023-08-11 | -0.015174 | -0.026704 | -0.017076 | -0.021892 | -0.016574 | -0.022993 | -0.006962 | -0.039513 | 0.012166 | 0.001739 |   | 0.008481 | -0.003048 | 0.029766 | 0.031657 |
| 2023-08-14 | 0.01825 | 0.010845 | 0.009943 | 0.01568 | -0.006996 | 0.008858 | -0.039893 | 0.000679 | -0.000621 | -0.026557 |   | -0.023357 | -0.021527 | 0.004066 | 0.002106 |
| 2023-08-15 | -0.002169 | -0.008592 | 0.000769 | 0.006537 | -0.003929 | 0.009052 | -0.023815 | 0.010442 | -0.013725 | -0.00892 |   | -0.003106 | -0.024815 | 0.001469 | -0.000316 |
| 2023-08-16 | 0.009205 | -0.00285 | -0.002304 | -0.007381 | 0.000505 | 0.011385 | -0.024533 | -0.006769 | 0.01162 | -0.019532 |   | -0.022219 | -0.036676 | -0.02133 | -0.034354 |
| 2023-08-17 | -0.012211 | 0.00301 | -0.003592 | 0.00199 | -0.008746 | -0.011717 | -0.011169 | 0.002022 | -0.004883 | -0.015527 |   | -0.011078 | -0.018734 | -0.009901 | -0.012613 |
| 2023-08-18 | 0.009091 | 0.013593 | 0.00711 | 0.018683 | 0.005913 | 0.006628 | -0.005719 | 0.022674 | -9.1e-05 | -0.004522 |   | -0.003927 | -0.004754 | -0.024132 | -0.026231 |
| 2023-08-21 | -0.011339 | -0.017281 | -0.02094 | -0.008292 | 0.012146 | 0.01945 | 0.012897 | -0.000332 | 0.001387 | 0.028029 |   | 0.013699 | 0.012505 | 0.013847 | 0.018142 |
| 2023-08-22 | -0.001841 | -0.006343 | -0.005029 | -0.004586 | -0.014814 | -0.008156 | -0.020535 | -0.038216 | -0.020833 | -0.021596 |   | -0.014882 | -0.025242 | 0.08386 | 0.074839 |
| 2023-08-23 | -0.002521 | -0.010711 | -0.013791 | -0.010743 | -0.000614 | 0.006171 | -0.010309 | 0.0517 | -0.004571 | 0.006077 |   | -0.001184 | 0.001971 | -0.000625 | 0.008537 |
| 2023-08-24 | -0.010405 | -0.008379 | -0.014295 | -0.002975 | -0.003376 | 0.015148 | -0.035337 | 0.003918 | -0.000177 | -0.008586 |   | 0.007159 | -0.022228 | 0.000713 | -0.015761 |
| 2023-08-25 | 0.003923 | 0.002369 | 0.001101 | 0.000956 | 0.021389 | 0.010425 | 0.02391 | 0.034929 | -0.000282 | -0.005067 |   | 0.007668 | 0.008442 | 0.001917 | -0.005869 |
| 2023-08-28 | 0.001478 | 0.006283 | 0.005099 | -0.005137 | 0.002627 | -0.005251 | 0.009796 | 0.002811 | 0.002734 | 0.007114 |   | 0.00288 | -0.002305 | 0.00157 | 0.015372 |
| 2023-08-29 | 0.000542 | 0.006187 | -0.008716 | -0.006632 | -0.005302 | -0.013218 | 0.014043 | 0.003347 | -0.043393 | 0.010295 |   | 0.010243 | 0.004661 | 0.006042 | -0.00505 |
| 2023-08-30 | -0.006549 | -0.00423 | -0.00877 | -0.00469 | -0.005491 | -0.021882 | 0.032813 | -0.002899 | -0.016478 | 0.016889 |   | 0.008316 | 0.031907 | 0.033132 | 0.026039 |
| 2023-08-31 | 0.019626 | 0.003944 | 0.002493 | -0.000398 | -0.010424 | -0.003525 | -0.023185 | -0.025997 | -0.01857 | -0.03275 |   | -0.012602 |   | -0.030942 | -0.001189 |
| 2023-09-01 | -0.015027 | -6e-05 | -5.8e-05 | -0.012642 | -0.009401 | -0.027397 | 0.003276 | 0.006602 | -0.003443 | -0.006599 |   | -0.008472 | -0.013526 | -0.00811 | -0.000803 |
| 2023-09-04 |   |   |   |   |   |   |   |   |   |   |   | 0.021075 | 0.000662 |   |   |
| 2023-09-05 | -0.025684 | -0.00975 | 0.000861 | -0.006844 | -0.016892 | -0.019304 | -0.016078 | 0.01737 | 0.032159 | -0.003 |   | 0.006461 | -0.000375 | 0.028344 | 0.000896 |

… (717 more rows and more columns in the original file)

## data/universe.csv

[Open the file](inputs/data/universe.csv) · CSV table, 2 KB

| ticker | description | venue | ccy | unit | group | first\_date | in\_baseline | ref\_exposure\_usd |
|---|---|---|---|---|---|---|---|---|
| ZC | Corn, nearby | CBOT | USD | c/bu | Grains | 2023-06-15 | Y | 18400000 |
| ZW | Wheat (SRW), nearby | CBOT | USD | c/bu | Grains | 2023-06-15 | Y | -4200000 |
| KE | Wheat (HRW), nearby | CBOT | USD | c/bu | Grains | 2023-06-15 | Y | 6750000 |
| MWE | Wheat (HRS), nearby | MGEX | USD | c/bu | Grains | 2023-06-15 | Y | 11900000 |
| ZS | Soybeans, nearby | CBOT | USD | c/bu | Oilseeds | 2023-06-15 | Y | -22300000 |
| ZM | Soybean meal, nearby | CBOT | USD | \$/st | Oilseeds | 2023-06-15 | Y | 12800000 |
| ZL | Soybean oil, nearby | CBOT | USD | c/lb | Oilseeds | 2023-06-15 | Y | 9100000 |
| ZO | Oats, nearby | CBOT | USD | c/bu | Grains | 2023-06-15 | Y | 1350000 |
| ZR | Rough rice, nearby | CBOT | USD | \$/cwt | Grains | 2023-06-15 | Y | 0 |
| RS | Canola, nearby, CAD | ICE Canada | CAD | C\$/t | Oilseeds | 2023-06-15 | Y | -5600000 |
| RSU | Canola, nearby, USD-equivalent (internal series: RS less USDCAD; kept since Mar 2025) | internal | USD | \$/t | Oilseeds | 2025-03-03 | Y | 7900000 |
| ECO | Rapeseed, nearby, EUR | Euronext | EUR | EUR/t | Oilseeds | 2023-06-15 | Y | 2400000 |
| FCPO | Crude palm oil, 3rd month, MYR | Bursa Malaysia | MYR | MYR/t | Oilseeds | 2023-06-15 | Y | -1800000 |
| CL | WTI crude, nearby | NYMEX | USD | \$/bbl | Energy | 2023-06-15 | Y | 0 |
| HO | ULSD, nearby | NYMEX | USD | \$/gal | Energy | 2023-06-15 | Y | 3650000 |
| NG | Henry Hub natural gas, nearby | NYMEX | USD | \$/mmBtu | Energy | 2023-06-15 | Y | 2100000 |
| LE | Live cattle, nearby | CME | USD | c/lb | Livestock | 2023-06-15 | Y | -950000 |
| HE | Lean hogs, nearby | CME | USD | c/lb | Livestock | 2023-06-15 | Y | 1200000 |
| USDCAD | US dollar / Canadian dollar | OTC | CAD | CAD per USD | FX | 2023-06-15 | Y | -8500000 |
| EURUSD | Euro / US dollar | OTC | USD | USD per EUR | FX | 2023-06-15 | Y | -3100000 |
| BFSTL | Barge freight, St. Louis, nearby (listed Feb 2026) | CME | USD | \$/st | Freight | 2026-02-09 | N | 0 |

## nlq/\_\_init\_\_.py

[Open the file](inputs/nlq/__init__.py) · Python code, 1 KB

```
"""nlq - Norquist-Lowry quantitative library.

Public names are re-exported here. Anything not listed in ``__all__`` is
internal and may change without notice.
"""

from ._common import (
    TRADING_DAYS,
    ConvergenceError,
    InsufficientDataError,
    InvalidPanelError,
    NLQError,
)
from .returns import log_returns, roll_adjusted_returns

__version__ = "1.7.2"

__all__ = [
    "TRADING_DAYS",
    "ConvergenceError",
    "InsufficientDataError",
    "InvalidPanelError",
    "NLQError",
    "log_returns",
    "roll_adjusted_returns",
]
```

## nlq/\_common.py

[Open the file](inputs/nlq/_common.py) · Python code, 2 KB

```
"""Shared constants, exceptions and input checks."""

from __future__ import annotations

import numpy as np
import pandas as pd

#: Trading days per year used for every annualisation in the library.
TRADING_DAYS: int = 252


class NLQError(Exception):
    """Base class for all errors raised on purpose by nlq."""


class InvalidPanelError(NLQError, ValueError):
    """The input panel breaks one of the library's layout rules."""


class InsufficientDataError(NLQError, ValueError):
    """There are too few observations to compute the requested estimate."""


class ConvergenceError(NLQError, RuntimeError):
    """An iterative routine stopped at its iteration limit."""


def check_panel(panel: pd.DataFrame, name: str = "returns") -> pd.DataFrame:
    """Check a date x ticker panel and return it as a float copy.

    Parameters
    ----------
    panel : DataFrame
        Dates in the index, one column per ticker. NaN marks a day on which
        the series did not settle.
    name : str
        How to refer to the panel in error messages.

    Returns
    -------
    DataFrame
        A float64 copy. The caller's object is never modified.

    Raises
    ------
    InvalidPanelError
        Not a DataFrame, empty, index not a strictly increasing
        DatetimeIndex, duplicate tickers, or infinite values.
    """
    if not isinstance(panel, pd.DataFrame):
        raise InvalidPanelError(f"{name} must be a DataFrame, got {type(panel).__name__}")
    if panel.empty:
        raise InvalidPanelError(f"{name} is empty")
    if not isinstance(panel.index, pd.DatetimeIndex):
        raise InvalidPanelError(f"{name} must have a DatetimeIndex")
    if not (panel.index.is_monotonic_increasing and panel.index.is_unique):
        raise InvalidPanelError(f"{name} dates must be sorted and unique")
    if not panel.columns.is_unique:
        dupes = sorted(set(panel.columns[panel.columns.duplicated()]))
        raise InvalidPanelError(f"{name} has duplicate tickers: {dupes}")
    out = panel.astype("float64")
    if np.isinf(out.to_numpy()).any():
        raise InvalidPanelError(f"{name} contains infinite values")
    return out.copy()


def check_positive(value: float, name: str) -> float:
    """Return ``value`` as a float, or raise ValueError if it is not > 0."""
    value = float(value)
    if not (np.isfinite(value) and value > 0.0):
        raise ValueError(f"{name} must be a positive number, got {value}")
    return value
```

## nlq/returns.py

[Open the file](inputs/nlq/returns.py) · Python code, 3 KB

```
"""Return construction for futures and FX series.

The panels these functions produce are the standard input to the rest of the
library: log returns in decimal form, dates in rows, tickers in columns, NaN on
days when a series did not settle. The first return after a closed day runs
from the last settlement before it, so it covers more than one calendar day.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._common import InvalidPanelError, check_panel

__all__ = ["log_returns", "roll_adjusted_returns"]


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Settlement-to-settlement log returns, skipping closed days.

    Parameters
    ----------
    prices : DataFrame
        Date x ticker settlements. NaN marks a closed day.

    Returns
    -------
    DataFrame
        Same shape as ``prices``. The first settlement of each series and
        every closed day are NaN.

    Raises
    ------
    InvalidPanelError
        Bad panel layout, or a settlement at or below zero.

    Examples
    --------
    >>> idx = pd.to_datetime(["2026-06-10", "2026-06-11", "2026-06-12"])
    >>> px = pd.DataFrame({"ZC": [400.0, np.nan, 404.0]}, index=idx)
    >>> round(log_returns(px)["ZC"].iloc[-1], 6)
    0.00995
    """
    px = check_panel(prices, "prices")
    if (px <= 0.0).to_numpy().any():
        raise InvalidPanelError("prices must be above zero to take logs")
    previous = px.ffill().shift(1)
    return np.log(px / previous)


def roll_adjusted_returns(settlements: pd.DataFrame, held: pd.Series) -> pd.Series:
    """Log returns of a rolled futures position, free of roll jumps.

    The return on day t is taken on the contract held at the previous
    settlement, so the price gap between the old and new contract never
    enters the series.

    Parameters
    ----------
    settlements : DataFrame
        Date x contract settlements for one commodity, e.g. columns
        ``ZCN26``, ``ZCU26``. NaN marks no settlement.
    held : Series
        Contract code held at the close of each date, after any roll done
        that day. Same index as ``settlements``.

    Returns
    -------
    Series
        Log returns indexed by date. NaN on the first date and on days when
        the held contract did not settle.

    Raises
    ------
    InvalidPanelError
        Bad panel layout, mismatched index, or an unknown contract code.
    """
    px = check_panel(settlements, "settlements")
    if not held.index.equals(px.index):
        raise InvalidPanelError("held must share the settlements index")
    unknown = sorted(set(held) - set(px.columns))
    if unknown:
        raise InvalidPanelError(f"held names contracts with no settlements: {unknown}")

    column = px.columns.get_indexer(held)
    row = np.arange(len(px))
    by_contract = log_returns(px).to_numpy()
    out = np.full(len(px), np.nan)
    out[1:] = by_contract[row[1:], column[:-1]]
    return pd.Series(out, index=px.index, name="return")
```

## tests/test\_returns.py

[Open the file](inputs/tests/test_returns.py) · Python code, 2 KB

```
"""Tests for nlq.returns. Expected values are worked by hand."""

import numpy as np
import pandas as pd
import pytest

from nlq import InvalidPanelError, log_returns, roll_adjusted_returns

IDX = pd.to_datetime(["2026-06-08", "2026-06-09", "2026-06-10", "2026-06-11"])


def test_log_returns_bridge_a_closed_day():
    px = pd.DataFrame({"RS": [700.0, np.nan, 707.0, 700.0]}, index=IDX)
    got = log_returns(px)["RS"]
    assert got.isna().tolist() == [True, True, False, False]
    assert got.iloc[2] == pytest.approx(np.log(1.01))
    assert got.iloc[3] == pytest.approx(-np.log(1.01))


def test_log_returns_leave_the_input_alone():
    px = pd.DataFrame({"RS": [700.0, np.nan, 707.0, 700.0]}, index=IDX)
    before = px.copy(deep=True)
    log_returns(px)
    pd.testing.assert_frame_equal(px, before)


def test_log_returns_reject_non_positive_prices():
    px = pd.DataFrame({"CL": [10.0, 5.0, -37.63, 10.0]}, index=IDX)
    with pytest.raises(InvalidPanelError, match="above zero"):
        log_returns(px)


def test_roll_gap_does_not_enter_the_return():
    # Roll from N26 to U26 at the close of 9 June. U26 trades 10c over N26.
    px = pd.DataFrame(
        {"ZCN26": [400.0, 404.0, 404.0, 404.0], "ZCU26": [410.0, 414.0, 418.14, 418.14]},
        index=IDX,
    )
    held = pd.Series(["ZCN26", "ZCU26", "ZCU26", "ZCU26"], index=IDX)
    got = roll_adjusted_returns(px, held)
    assert np.isnan(got.iloc[0])
    assert got.iloc[1] == pytest.approx(np.log(1.01))
    assert got.iloc[2] == pytest.approx(np.log(1.01))
    assert got.iloc[3] == pytest.approx(0.0)


def test_unknown_contract_is_reported():
    px = pd.DataFrame({"ZCN26": [400.0, 404.0, 404.0, 404.0]}, index=IDX)
    held = pd.Series(["ZCN26", "ZCZ26", "ZCZ26", "ZCZ26"], index=IDX)
    with pytest.raises(InvalidPanelError, match="ZCZ26"):
        roll_adjusted_returns(px, held)
```
