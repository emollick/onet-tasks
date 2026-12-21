# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cov\_baseline\_20260612.xlsx

[Open the file](output/cov_baseline_20260612.xlsx) · Excel workbook, 29 KB

**Sheet: Summary**

| Item | EWMA | Shrinkage | Meaning |
|---|---|---|---|
| Run |   |   |   |
| library\_version | 1.8.0 | 1.8.0 | nlq release that produced every number in this workbook |
| specification | QL-2026-14 v1.1 | QL-2026-14 v1.1 | Sections 3 to 6 |
| returns\_panel | returns\_panel\_20260612.csv | returns\_panel\_20260612.csv | Daily log returns, decimal |
| n\_tickers | 20 | 20 | in\_baseline = Y in universe.csv, in that order; BFSTL is excluded |
| Settings passed to build\_covariance |   |   |   |
| method | ewma | shrinkage | Correlation estimate |
| asof | 2026-06-12 | 2026-06-12 | As-of date requested |
| lookback | 504 | 504 | Window limit, panel rows (default) |
| vol\_half\_life | 42 | 42 | Panel rows (default) |
| corr\_half\_life | 126 | 126 | Panel rows; no effect under shrinkage (default) |
| min\_vol\_obs | 60 | 60 | Fewest observations per series for volatility (default) |
| min\_corr\_obs | 120 | 120 | Fewest common dates per pair (EWMA) or complete rows (shrinkage) (default) |
| eig\_floor | 0.0001 | 0.0001 | Smallest eigenvalue allowed in the correlation (default) |
| horizon\_days | 1 | 1 | Trading days covered by cov (default) |
| Results: scalar fields of CovarianceResult |   |   |   |
| method | ewma | shrinkage | Method used |
| asof | 2026-06-12 | 2026-06-12 | Last date of the window used |
| window\_start | 2024-07-03 | 2024-07-03 | First date of the window used |
| n\_rows | 504 | 504 | Rows in the window |
| n\_complete\_rows | 291 | 291 | Rows on which every series is present; the shrinkage sample |
| shrinkage | n/a | 0.073 | Intensity lambda, 0 to 1; None (shown as n/a) for EWMA |
| min\_eig\_raw | -0.0035 | 0.0749 | Smallest eigenvalue before repair |
| min\_eig\_final | 0.0001 | 0.0749 | Smallest eigenvalue after repair |
| psd\_adjusted | TRUE | FALSE | TRUE if the repair changed the matrix |
| frobenius\_shift | 0.005 | 0 | Frobenius norm of the change made by the repair |
| Reference book |   |   |   |
| book\_vol\_1d\_usd | 424746 | 439309 | One-day volatility in US dollars, sqrt(x' cov x), x = ref\_exposure\_usd |

**Sheet: Vol**

| ticker | description | group | one\_day\_vol | annualised\_vol |
|---|---|---|---|---|
| ZC | Corn, nearby | Grains | 0.0107 | 0.17 |
| ZW | Wheat (SRW), nearby | Grains | 0.0192 | 0.3052 |
| KE | Wheat (HRW), nearby | Grains | 0.0195 | 0.3088 |
| MWE | Wheat (HRS), nearby | Grains | 0.0159 | 0.2517 |
| ZS | Soybeans, nearby | Oilseeds | 0.0111 | 0.1758 |
| ZM | Soybean meal, nearby | Oilseeds | 0.0144 | 0.2279 |
| ZL | Soybean oil, nearby | Oilseeds | 0.0197 | 0.3127 |
| ZO | Oats, nearby | Grains | 0.0196 | 0.3116 |
| ZR | Rough rice, nearby | Grains | 0.0144 | 0.229 |
| RS | Canola, nearby, CAD | Oilseeds | 0.0137 | 0.2177 |
| RSU | Canola, nearby, USD-equivalent (internal series: RS less USDCAD; kept since Mar 2025) | Oilseeds | 0.0141 | 0.2238 |
| ECO | Rapeseed, nearby, EUR | Oilseeds | 0.0118 | 0.1879 |
| FCPO | Crude palm oil, 3rd month, MYR | Oilseeds | 0.0207 | 0.3287 |
| CL | WTI crude, nearby | Energy | 0.0185 | 0.2936 |
| HO | ULSD, nearby | Energy | 0.0185 | 0.2943 |
| NG | Henry Hub natural gas, nearby | Energy | 0.0504 | 0.7999 |
| LE | Live cattle, nearby | Livestock | 0.0098 | 0.1552 |
| HE | Lean hogs, nearby | Livestock | 0.0186 | 0.2952 |
| USDCAD | US dollar / Canadian dollar | FX | 0.0031 | 0.0496 |
| EURUSD | Euro / US dollar | FX | 0.0038 | 0.0607 |

**Sheet: Corr\_EWMA**

| ticker | ZC | ZW | KE | MWE | ZS | ZM | ZL | ZO | ZR | RS | RSU | ECO | FCPO | CL | HO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZC | 1 | 0.2877 | 0.308 | 0.2808 | 0.4629 | 0.4876 | 0.1784 | 0.3059 | 0.0703 | 0.0962 | 0.1136 | 0.0283 | 0.0245 | 0.0761 | 0.0774 |
| ZW | 0.2877 | 1 | 0.8922 | 0.8641 | 0.1374 | 0.1156 | 0.0628 | 0.4181 | 0.0677 | 0.0194 | 0.027 | 0.0359 | -0.0109 | 0.0255 | 0.0446 |
| KE | 0.308 | 0.8922 | 1 | 0.8569 | 0.1604 | 0.1437 | 0.0501 | 0.4328 | 0.0771 | -0.0165 | -0.0127 | 0.0288 | -0.0184 | 0.0087 | 0.0165 |
| MWE | 0.2808 | 0.8641 | 0.8569 | 1 | 0.1289 | 0.1295 | 0.0523 | 0.4076 | 0.0371 | 0.02 | 0.0261 | 0.0287 | -0.0226 | -0.0136 | -0.0027 |
| ZS | 0.4629 | 0.1374 | 0.1604 | 0.1289 | 1 | 0.7894 | 0.5575 | 0.1656 | 0.1052 | 0.4522 | 0.4546 | 0.3785 | 0.2267 | 0.1371 | 0.1164 |
| ZM | 0.4876 | 0.1156 | 0.1437 | 0.1295 | 0.7894 | 1 | 0.0125 | 0.1923 | 0.1195 | 0.1912 | 0.1837 | 0.0511 | -0.0501 | 0.0183 | 0.0074 |
| ZL | 0.1784 | 0.0628 | 0.0501 | 0.0523 | 0.5575 | 0.0125 | 1 | 0.0058 | 0.0281 | 0.5572 | 0.5765 | 0.6116 | 0.4976 | 0.223 | 0.2143 |
| ZO | 0.3059 | 0.4181 | 0.4328 | 0.4076 | 0.1656 | 0.1923 | 0.0058 | 1 | 0.0945 | 0.0026 | 0.017 | -0.0017 | -0.0467 | -0.0166 | 0.0063 |
| ZR | 0.0703 | 0.0677 | 0.0771 | 0.0371 | 0.1052 | 0.1195 | 0.0281 | 0.0945 | 1 | 0.0689 | 0.0723 | -0.0025 | -0.0573 | -0.0304 | 0.043 |
| RS | 0.0962 | 0.0194 | -0.0165 | 0.02 | 0.4522 | 0.1912 | 0.5572 | 0.0026 | 0.0689 | 1 | 0.9666 | 0.507 | 0.3669 | 0.1325 | 0.0976 |
| RSU | 0.1136 | 0.027 | -0.0127 | 0.0261 | 0.4546 | 0.1837 | 0.5765 | 0.017 | 0.0723 | 0.9666 | 1 | 0.4982 | 0.4111 | 0.2188 | 0.1669 |
| ECO | 0.0283 | 0.0359 | 0.0288 | 0.0287 | 0.3785 | 0.0511 | 0.6116 | -0.0017 | -0.0025 | 0.507 | 0.4982 | 1 | 0.4499 | 0.1374 | 0.1412 |
| FCPO | 0.0245 | -0.0109 | -0.0184 | -0.0226 | 0.2267 | -0.0501 | 0.4976 | -0.0467 | -0.0573 | 0.3669 | 0.4111 | 0.4499 | 1 | 0.1998 | 0.1953 |
| CL | 0.0761 | 0.0255 | 0.0087 | -0.0136 | 0.1371 | 0.0183 | 0.223 | -0.0166 | -0.0304 | 0.1325 | 0.2188 | 0.1374 | 0.1998 | 1 | 0.8465 |
| HO | 0.0774 | 0.0446 | 0.0165 | -0.0027 | 0.1164 | 0.0074 | 0.2143 | 0.0063 | 0.043 | 0.0976 | 0.1669 | 0.1412 | 0.1953 | 0.8465 | 1 |
| NG | 0.0497 | 0.1182 | 0.0611 | 0.0466 | 0.0335 | -0.0177 | 0.1013 | 0.0904 | -0.0324 | 0.0274 | 0.0448 | 0.0228 | 0.048 | 0.1595 | 0.1637 |
| LE | 0.0277 | -0.0633 | -0.0362 | -0.0584 | 0.0792 | 0.0681 | -0.001 | 0.0055 | -0.0043 | 0.0509 | 0.0814 | 0.0663 | 0.1076 | 0.0706 | 0.0373 |
| HE | 0.0068 | -0.0139 | -0.0286 | -0.0144 | 0.0027 | 0.0464 | -0.0737 | 0.0378 | -0.0533 | -0.0304 | -0.031 | -0.0441 | -0.0495 | -0.0548 | -0.0414 |
| USDCAD | -0.0721 | -0.0474 | -0.0189 | -0.0207 | -0.041 | 0.0452 | -0.1368 | -0.0094 | 0.0114 | 0.0486 | -0.2064 | -0.0086 | -0.1868 | -0.4111 | -0.3403 |
| EURUSD | 0.0556 | 0.0826 | 0.0596 | 0.0462 | -0.0243 | -0.0434 | 0.0145 | 0.0606 | 0.0003 | -0.1503 | 0.0305 | -0.108 | 0.027 | 0.0239 | 0.0211 |

… (more columns in the original file)

**Sheet: Corr\_Shrinkage**

| ticker | ZC | ZW | KE | MWE | ZS | ZM | ZL | ZO | ZR | RS | RSU | ECO | FCPO | CL | HO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZC | 1 | 0.2564 | 0.2756 | 0.2639 | 0.453 | 0.4435 | 0.2122 | 0.3236 | 0.106 | 0.151 | 0.1641 | 0.0159 | 0.0566 | 0.081 | 0.091 |
| ZW | 0.2564 | 1 | 0.8511 | 0.8211 | 0.1715 | 0.1478 | 0.0947 | 0.4142 | 0.0385 | 0.0548 | 0.0527 | 0.0681 | 0.0082 | -0.0247 | 0.0016 |
| KE | 0.2756 | 0.8511 | 1 | 0.8183 | 0.1811 | 0.1588 | 0.0943 | 0.427 | 0.0739 | 0.0322 | 0.0318 | 0.0581 | 0.0258 | -0.0129 | 0.0051 |
| MWE | 0.2639 | 0.8211 | 0.8183 | 1 | 0.1603 | 0.1467 | 0.1009 | 0.4147 | 0.0483 | 0.0646 | 0.0611 | 0.0468 | 0.0232 | -0.0361 | -0.0136 |
| ZS | 0.453 | 0.1715 | 0.1811 | 0.1603 | 1 | 0.7764 | 0.4768 | 0.201 | 0.1224 | 0.3945 | 0.3993 | 0.3239 | 0.2209 | 0.1509 | 0.1171 |
| ZM | 0.4435 | 0.1478 | 0.1588 | 0.1467 | 0.7764 | 1 | 0.0328 | 0.2027 | 0.1457 | 0.2111 | 0.1994 | 0.0693 | -0.0052 | 0.0348 | 0.0027 |
| ZL | 0.2122 | 0.0947 | 0.0943 | 0.1009 | 0.4768 | 0.0328 | 1 | 0.0705 | 0.0497 | 0.4604 | 0.4882 | 0.5231 | 0.4714 | 0.245 | 0.2409 |
| ZO | 0.3236 | 0.4142 | 0.427 | 0.4147 | 0.201 | 0.2027 | 0.0705 | 1 | 0.1531 | 0.0694 | 0.0625 | 0.0156 | -0.012 | -0.0272 | 0.0024 |
| ZR | 0.106 | 0.0385 | 0.0739 | 0.0483 | 0.1224 | 0.1457 | 0.0497 | 0.1531 | 1 | 0.1019 | 0.0974 | -0.0406 | -0.0382 | 0.0011 | 0.0393 |
| RS | 0.151 | 0.0548 | 0.0322 | 0.0646 | 0.3945 | 0.2111 | 0.4604 | 0.0694 | 0.1019 | 1 | 0.8906 | 0.4346 | 0.3331 | 0.1217 | 0.1232 |
| RSU | 0.1641 | 0.0527 | 0.0318 | 0.0611 | 0.3993 | 0.1994 | 0.4882 | 0.0625 | 0.0974 | 0.8906 | 1 | 0.4202 | 0.3659 | 0.223 | 0.2086 |
| ECO | 0.0159 | 0.0681 | 0.0581 | 0.0468 | 0.3239 | 0.0693 | 0.5231 | 0.0156 | -0.0406 | 0.4346 | 0.4202 | 1 | 0.4101 | 0.1429 | 0.1352 |
| FCPO | 0.0566 | 0.0082 | 0.0258 | 0.0232 | 0.2209 | -0.0052 | 0.4714 | -0.012 | -0.0382 | 0.3331 | 0.3659 | 0.4101 | 1 | 0.1906 | 0.2008 |
| CL | 0.081 | -0.0247 | -0.0129 | -0.0361 | 0.1509 | 0.0348 | 0.245 | -0.0272 | 0.0011 | 0.1217 | 0.223 | 0.1429 | 0.1906 | 1 | 0.8002 |
| HO | 0.091 | 0.0016 | 0.0051 | -0.0136 | 0.1171 | 0.0027 | 0.2409 | 0.0024 | 0.0393 | 0.1232 | 0.2086 | 0.1352 | 0.2008 | 0.8002 | 1 |
| NG | 0.0497 | 0.0888 | 0.0508 | 0.0379 | 0.0217 | -0.0224 | 0.0977 | 0.0949 | -0.0063 | 0.0169 | 0.039 | 0.0124 | 0.034 | 0.1213 | 0.1342 |
| LE | -0.0179 | -0.1009 | -0.084 | -0.0898 | 0.078 | 0.0449 | 0.0303 | -0.0854 | 0.0095 | 0.036 | 0.0604 | 0.1056 | 0.1115 | 0.0452 | 0.034 |
| HE | -0.0178 | 0.0057 | -0.0137 | -0.0135 | 0.0034 | 0.0369 | -0.059 | -0.0169 | -0.0379 | -0.038 | -0.0386 | -0.0086 | -0.0211 | -0.0421 | -0.0505 |
| USDCAD | -0.0637 | 0.0045 | 0.0109 | 0.0119 | -0.0462 | 0.0202 | -0.1203 | 0.0289 | 0.0095 | 0.0968 | -0.1553 | 0.0262 | -0.1307 | -0.4038 | -0.3289 |
| EURUSD | 0.0983 | 0.0575 | 0.0497 | 0.0292 | -0.0057 | -0.0157 | -0.0052 | 0.0583 | 0.012 | -0.216 | -0.0294 | -0.1493 | -0.0194 | 0.0423 | 0.0157 |

… (more columns in the original file)

**Sheet: Cov\_EWMA**

| ticker | ZC | ZW | KE | MWE | ZS | ZM | ZL | ZO | ZR | RS | RSU | ECO | FCPO | CL | HO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZC | 0.0001 | 0.0001 | 0.0001 | 0 | 0.0001 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZW | 0.0001 | 0.0004 | 0.0003 | 0.0003 | 0 | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 | -0 | 0 | 0 |
| KE | 0.0001 | 0.0003 | 0.0004 | 0.0003 | 0 | 0 | 0 | 0.0002 | 0 | -0 | -0 | 0 | -0 | 0 | 0 |
| MWE | 0 | 0.0003 | 0.0003 | 0.0003 | 0 | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 | -0 | -0 | -0 |
| ZS | 0.0001 | 0 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0.0001 | 0 | 0.0001 | 0 | 0 |
| ZM | 0.0001 | 0 | 0 | 0 | 0.0001 | 0.0002 | 0 | 0.0001 | 0 | 0 | 0 | 0 | -0 | 0 | 0 |
| ZL | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0.0004 | 0 | 0 | 0.0002 | 0.0002 | 0.0001 | 0.0002 | 0.0001 | 0.0001 |
| ZO | 0.0001 | 0.0002 | 0.0002 | 0.0001 | 0 | 0.0001 | 0 | 0.0004 | 0 | 0 | 0 | -0 | -0 | -0 | 0 |
| ZR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0 | 0 | -0 | -0 | -0 | 0 |
| RS | 0 | 0 | -0 | 0 | 0.0001 | 0 | 0.0002 | 0 | 0 | 0.0002 | 0.0002 | 0.0001 | 0.0001 | 0 | 0 |
| RSU | 0 | 0 | -0 | 0 | 0.0001 | 0 | 0.0002 | 0 | 0 | 0.0002 | 0.0002 | 0.0001 | 0.0001 | 0.0001 | 0 |
| ECO | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | -0 | -0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 |
| FCPO | 0 | -0 | -0 | -0 | 0.0001 | -0 | 0.0002 | -0 | -0 | 0.0001 | 0.0001 | 0.0001 | 0.0004 | 0.0001 | 0.0001 |
| CL | 0 | 0 | 0 | -0 | 0 | 0 | 0.0001 | -0 | -0 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 | 0.0003 |
| HO | 0 | 0 | 0 | -0 | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0.0003 | 0.0003 |
| NG | 0 | 0.0001 | 0.0001 | 0 | 0 | -0 | 0.0001 | 0.0001 | -0 | 0 | 0 | 0 | 0.0001 | 0.0001 | 0.0002 |
| LE | 0 | -0 | -0 | -0 | 0 | 0 | -0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HE | 0 | -0 | -0 | -0 | 0 | 0 | -0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 |
| USDCAD | -0 | -0 | -0 | -0 | -0 | 0 | -0 | -0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 |
| EURUSD | 0 | 0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 | -0 | 0 | -0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Cov\_Shrinkage**

| ticker | ZC | ZW | KE | MWE | ZS | ZM | ZL | ZO | ZR | RS | RSU | ECO | FCPO | CL | HO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZC | 0.0001 | 0.0001 | 0.0001 | 0 | 0.0001 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZW | 0.0001 | 0.0004 | 0.0003 | 0.0003 | 0 | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 | 0 | -0 | 0 |
| KE | 0.0001 | 0.0003 | 0.0004 | 0.0003 | 0 | 0 | 0 | 0.0002 | 0 | 0 | 0 | 0 | 0 | -0 | 0 |
| MWE | 0 | 0.0003 | 0.0003 | 0.0003 | 0 | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | -0 | -0 |
| ZS | 0.0001 | 0 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 | 0.0001 | 0.0001 | 0 | 0.0001 | 0 | 0 |
| ZM | 0.0001 | 0 | 0 | 0 | 0.0001 | 0.0002 | 0 | 0.0001 | 0 | 0 | 0 | 0 | -0 | 0 | 0 |
| ZL | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0.0004 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0.0002 | 0.0001 | 0.0001 |
| ZO | 0.0001 | 0.0002 | 0.0002 | 0.0001 | 0 | 0.0001 | 0 | 0.0004 | 0 | 0 | 0 | 0 | -0 | -0 | 0 |
| ZR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0 | 0 | -0 | -0 | 0 | 0 |
| RS | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0.0002 | 0.0002 | 0.0001 | 0.0001 | 0 | 0 |
| RSU | 0 | 0 | 0 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0.0002 | 0.0002 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| ECO | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 | -0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 | 0 |
| FCPO | 0 | 0 | 0 | 0 | 0.0001 | -0 | 0.0002 | -0 | -0 | 0.0001 | 0.0001 | 0.0001 | 0.0004 | 0.0001 | 0.0001 |
| CL | 0 | -0 | -0 | -0 | 0 | 0 | 0.0001 | -0 | 0 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 | 0.0003 |
| HO | 0 | 0 | 0 | -0 | 0 | 0 | 0.0001 | 0 | 0 | 0 | 0.0001 | 0 | 0.0001 | 0.0003 | 0.0003 |
| NG | 0 | 0.0001 | 0 | 0 | 0 | -0 | 0.0001 | 0.0001 | -0 | 0 | 0 | 0 | 0 | 0.0001 | 0.0001 |
| LE | -0 | -0 | -0 | -0 | 0 | 0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HE | -0 | 0 | -0 | -0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 |
| USDCAD | -0 | 0 | 0 | 0 | -0 | 0 | -0 | 0 | 0 | 0 | -0 | 0 | -0 | -0 | -0 |
| EURUSD | 0 | 0 | 0 | 0 | -0 | -0 | -0 | 0 | 0 | -0 | -0 | -0 | -0 | 0 | 0 |

… (more columns in the original file)

## nlq/\_\_init\_\_.py

[Open the file](output/nlq/__init__.py) · Python code, 1 KB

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
from .covariance import (
    CovarianceResult,
    build_covariance,
    ewma_correlation,
    ewma_volatility,
    nearest_correlation,
    shrinkage_correlation,
)
from .returns import log_returns, roll_adjusted_returns

__version__ = "1.8.0"

__all__ = [
    "TRADING_DAYS",
    "ConvergenceError",
    "CovarianceResult",
    "InsufficientDataError",
    "InvalidPanelError",
    "NLQError",
    "build_covariance",
    "ewma_correlation",
    "ewma_volatility",
    "log_returns",
    "nearest_correlation",
    "roll_adjusted_returns",
    "shrinkage_correlation",
]
```

## nlq/covariance.py

[Open the file](output/nlq/covariance.py) · Python code, 21 KB

```
"""Volatility, correlation and covariance for the futures and FX universe.

Implements specification QL-2026-14, version 1.1. Volatility and correlation
are estimated separately and then combined, because volatility moves faster
than correlation and needs a shorter memory. Two correlation estimates are
offered: exponentially weighted ("ewma") for day-to-day risk, and shrinkage
towards zero correlation ("shrinkage") for hedge ratios and allocation.

Every function takes a panel as produced by ``nlq.returns``. The first return
after a closed day is used as it stands, and a closed day is left out of the
sums rather than counted as a zero return.

Settlement times differ across venues and no correction is made for that here,
so correlations of palm oil and rapeseed with the US contracts read low.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from ._common import (
    ConvergenceError,
    InsufficientDataError,
    check_panel,
    check_positive,
)

__all__ = [
    "CovarianceResult",
    "build_covariance",
    "ewma_correlation",
    "ewma_volatility",
    "nearest_correlation",
    "shrinkage_correlation",
]

_METHODS = ("ewma", "shrinkage")

#: How closely the smallest eigenvalue must meet the floor (spec 3.4).
_EIG_TOL = 1e-8

#: Rounding allowed in the symmetry and unit diagonal of a correlation input.
_INPUT_TOL = 1e-8


@dataclass(frozen=True, eq=False)
class CovarianceResult:
    """What ``build_covariance`` returns.

    Attributes
    ----------
    cov : DataFrame
        Ticker x ticker covariance of log returns over ``horizon_days``, in
        decimal squared.
    corr : DataFrame
        Correlation used in ``cov``, after any repair.
    vol : Series
        One-day volatility by ticker, in decimal form (0.01 is 1% a day).
        Neither annualised nor scaled to the horizon.
    method : str
        "ewma" or "shrinkage".
    asof, window_start : Timestamp
        Last and first dates of the window actually used.
    n_rows : int
        Rows in the window.
    n_complete_rows : int
        Rows of the window on which every series is present.
    shrinkage : float or None
        Shrinkage intensity lambda, 0 to 1. None for "ewma".
    min_eig_raw, min_eig_final : float
        Smallest eigenvalue of the correlation before and after the repair.
    psd_adjusted : bool
        True if the repair changed the matrix.
    frobenius_shift : float
        Frobenius norm of the change made by the repair, 0.0 if none.
    """

    cov: pd.DataFrame
    corr: pd.DataFrame
    vol: pd.Series
    method: str
    asof: pd.Timestamp
    window_start: pd.Timestamp
    n_rows: int
    n_complete_rows: int
    shrinkage: float | None
    min_eig_raw: float
    min_eig_final: float
    psd_adjusted: bool
    frobenius_shift: float


def ewma_volatility(
    returns: pd.DataFrame, *, half_life: float = 42, min_obs: int = 60
) -> pd.Series:
    """Exponentially weighted one-day volatility, zero mean.

    ``vol_i = sqrt( SUM_t w_t r_it^2 / SUM_t w_t )``, summed over the rows
    where ``r_it`` is present, with ``w_t = 0.5 ** (age_t / half_life)``. Age
    is the number of panel rows back from the last row, and counts rows on
    which the series is missing.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Every row is used; the last row has age 0.
    half_life : float
        Half-life of the weights, in panel rows.
    min_obs : int
        Fewest observations allowed for any series.

    Returns
    -------
    Series
        Daily volatility by ticker, in decimal form, not annualised.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        A series has fewer than ``min_obs`` observations, or all of them are
        so old that their weight is zero in floating point.
    ValueError
        ``half_life`` is not positive, or ``min_obs`` is not a whole number
        of at least 1.

    Examples
    --------
    >>> idx = pd.to_datetime(["2026-06-10", "2026-06-11", "2026-06-12"])
    >>> r = pd.DataFrame({"RS": [0.02, np.nan, 0.01]}, index=idx)
    >>> float(ewma_volatility(r, half_life=1, min_obs=2)["RS"].round(6))
    0.012649
    """
    half_life = check_positive(half_life, "half_life")
    min_obs = _check_count(min_obs, "min_obs")
    panel = check_panel(returns)
    _check_series_counts(panel, min_obs)

    present = panel.notna().to_numpy(dtype="float64")
    values = panel.fillna(0.0).to_numpy()
    weights = _ewma_weights(len(panel), half_life)
    total = weights @ present
    if (total == 0.0).any():
        names = ", ".join(str(t) for t in panel.columns[total == 0.0])
        raise InsufficientDataError(
            f"half_life={half_life:g} leaves no weight on the observations of: {names}"
        )
    return pd.Series(
        np.sqrt(weights @ values**2 / total), index=panel.columns, name="volatility"
    )


def ewma_correlation(
    returns: pd.DataFrame, *, half_life: float = 126, min_obs: int = 120
) -> pd.DataFrame:
    """Exponentially weighted pairwise correlation, zero mean.

    ``corr_ij = SUM_t w_t r_it r_jt / sqrt( SUM_t w_t r_it^2 * SUM_t w_t r_jt^2 )``
    with all three sums over the rows where both returns are present, and
    ``w_t = 0.5 ** (age_t / half_life)`` as in ``ewma_volatility``.

    Pairs are estimated on different sets of dates, so the matrix can have a
    negative eigenvalue. It is returned as estimated; pass it through
    ``nearest_correlation`` before inverting it or using it for a portfolio.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Every row is used; the last row has age 0.
    half_life : float
        Half-life of the weights, in panel rows.
    min_obs : int
        Fewest observations allowed for any series, and fewest common dates
        allowed for any pair.

    Returns
    -------
    DataFrame
        Ticker x ticker correlations, no units, unit diagonal.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        A series or a pair has fewer than ``min_obs`` observations, or a
        series has zero variance, so that its correlation is undefined.
    ValueError
        ``half_life`` is not positive, or ``min_obs`` is not a whole number
        of at least 1.
    """
    half_life = check_positive(half_life, "half_life")
    min_obs = _check_count(min_obs, "min_obs")
    panel = check_panel(returns)
    _check_series_counts(panel, min_obs)
    tickers = panel.columns

    present = panel.notna().to_numpy(dtype="float64")
    common = present.T @ present
    short = np.argwhere(np.triu(common < min_obs, k=1))
    if len(short):
        listed = ", ".join(
            f"{tickers[i]}/{tickers[j]} ({int(common[i, j])})" for i, j in short
        )
        raise InsufficientDataError(f"fewer than {min_obs} common dates: {listed}")

    values = panel.fillna(0.0).to_numpy()
    _check_variance(tickers, (values == 0.0).all(axis=0), "in the window")

    root = np.sqrt(_ewma_weights(len(panel), half_life))[:, None]
    weighted = root * values
    cross = weighted.T @ weighted
    # square[i, j] is the weighted sum of r_i^2 over the rows shared with j.
    square = (weighted**2).T @ present
    if (square == 0.0).any():
        i, j = np.argwhere(square == 0.0)[0]
        raise InsufficientDataError(
            f"{tickers[i]} has zero weighted variance on the dates it shares with "
            f"{tickers[j]}, so their correlation is undefined"
        )
    corr = np.clip(cross / (np.sqrt(square) * np.sqrt(square.T)), -1.0, 1.0)
    return _as_correlation(corr, tickers)


def shrinkage_correlation(
    returns: pd.DataFrame, *, min_obs: int = 120
) -> tuple[pd.DataFrame, float]:
    """Sample correlation shrunk towards zero correlation.

    Equal weights, on the ``n`` rows where every series is present. With
    ``x_ki`` the return standardised by its sample mean and its sample
    standard deviation (divisor n - 1) and ``w_kij = x_ki * x_kj``::

        wbar_ij = (1/n) SUM_k w_kij
        r_ij    = n/(n-1) * wbar_ij
        var_ij  = n/(n-1)^3 * SUM_k (w_kij - wbar_ij)^2
        lambda  = SUM_{i<>j} var_ij / SUM_{i<>j} r_ij^2, limited to 0 to 1
        corr_ij = (1 - lambda) * r_ij for i <> j, corr_ii = 1

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        One short or often-closed series reduces the rows used for all.
    min_obs : int
        Fewest complete rows allowed, at least 2.

    Returns
    -------
    corr : DataFrame
        Ticker x ticker correlations, no units, unit diagonal.
    shrinkage : float
        The intensity lambda: 0 keeps the sample correlation, 1 sets every
        correlation to zero. It is 1 if all sample correlations are zero, and
        for a single ticker.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        Fewer than ``min_obs`` complete rows, or a series is constant on them,
        so that its correlation is undefined.
    ValueError
        ``min_obs`` is not a whole number of at least 2.

    References
    ----------
    Schäfer, J. and Strimmer, K. (2005), "A shrinkage approach to large-scale
    covariance matrix estimation and implications for functional genomics",
    Statistical Applications in Genetics and Molecular Biology 4(1),
    article 32.
    """
    min_obs = _check_count(min_obs, "min_obs", least=2)
    panel = check_panel(returns)
    tickers = panel.columns
    values = panel.dropna().to_numpy()
    n = len(values)
    if n < min_obs:
        counts = panel.count()
        shortest = int(counts.to_numpy().argmin())
        raise InsufficientDataError(
            f"{n} complete rows, {min_obs} needed for shrinkage; the series with "
            f"fewest observations is {tickers[shortest]} ({counts.iloc[shortest]})"
        )
    constant = values.max(axis=0) == values.min(axis=0)
    _check_variance(tickers, constant, "on the complete rows")

    x = (values - values.mean(axis=0)) / values.std(axis=0, ddof=1)
    wbar = x.T @ x / n
    r = n / (n - 1) * wbar
    # SUM_k (w_kij - wbar_ij)^2 = SUM_k w_kij^2 - n * wbar_ij^2
    squares = x**2
    var = n / (n - 1) ** 3 * (squares.T @ squares - n * wbar**2)

    off = ~np.eye(len(tickers), dtype=bool)
    signal = float((r[off] ** 2).sum())
    noise = float(var[off].sum())
    shrinkage = min(max(noise / signal, 0.0), 1.0) if signal > 0.0 else 1.0
    return _as_correlation((1.0 - shrinkage) * r, tickers), shrinkage


def nearest_correlation(
    corr: pd.DataFrame,
    *,
    eig_floor: float = 1e-4,
    tol: float = 1e-10,
    max_iter: int = 500,
) -> pd.DataFrame:
    """Nearest correlation matrix with no eigenvalue below a floor.

    Minimises the Frobenius norm of the change, subject to a unit diagonal
    and a smallest eigenvalue of at least ``eig_floor``. Projects in turn onto
    the two sets, with Dykstra's correction on the eigenvalue step (Higham's
    algorithm 3.3, with the floor in place of zero).

    Parameters
    ----------
    corr : DataFrame
        Ticker x ticker correlations, symmetric with a unit diagonal.
    eig_floor : float
        Smallest eigenvalue allowed, from 0 up to but not including 1. It is
        met to within 1e-8.
    tol : float
        Stop when both the last change in the matrix and the gap between the
        two projections, relative to the norm of the matrix, are at or below
        this.
    max_iter : int
        Iteration limit.

    Returns
    -------
    DataFrame
        The repaired matrix, or an unchanged copy of ``corr`` if it meets the
        floor already.

    Raises
    ------
    ValueError
        ``corr`` is not a square DataFrame with the same tickers on both
        edges, has missing or infinite values, is not symmetric or lacks a
        unit diagonal; or a setting is out of range.
    ConvergenceError
        No convergence within ``max_iter`` iterations.

    References
    ----------
    Higham, N. J. (2002), "Computing the nearest correlation matrix: a problem
    from finance", IMA Journal of Numerical Analysis 22(3), 329-343.

    Examples
    --------
    >>> bad = pd.DataFrame([[1.0, 1.0, 0.0], [1.0, 1.0, 1.0], [0.0, 1.0, 1.0]])
    >>> nearest_correlation(bad, eig_floor=0.0).iloc[0].round(4).tolist()
    [1.0, 0.7607, 0.1573]
    """
    eig_floor = float(eig_floor)
    if not 0.0 <= eig_floor < 1.0:
        raise ValueError(f"eig_floor must be at least 0 and below 1, got {eig_floor}")
    tol = check_positive(tol, "tol")
    max_iter = _check_count(max_iter, "max_iter")
    given = _check_correlation(corr)
    if _min_eig(given) >= eig_floor - _EIG_TOL:
        return corr.astype("float64").copy()

    current = (given + given.T) / 2.0
    correction = np.zeros_like(current)
    for _ in range(max_iter):
        shifted = current - correction
        floored = _floor_eigenvalues(shifted, eig_floor)
        correction = floored - shifted
        previous, current = current, floored.copy()
        np.fill_diagonal(current, 1.0)
        gap = max(
            np.linalg.norm(current - previous), np.linalg.norm(current - floored)
        ) / np.linalg.norm(current)
        if gap <= tol and _min_eig(current) >= eig_floor - _EIG_TOL:
            return _as_correlation(current, corr.columns)
    raise ConvergenceError(
        f"nearest_correlation stopped at max_iter={max_iter} with a relative "
        f"change of {gap:.1e} (tol={tol:g}) and a smallest eigenvalue of "
        f"{_min_eig(current):.6e} (eig_floor={eig_floor:g})"
    )


def build_covariance(
    returns: pd.DataFrame,
    *,
    method: str = "ewma",
    asof: pd.Timestamp | str | None = None,
    lookback: int = 504,
    vol_half_life: float = 42,
    corr_half_life: float = 126,
    min_vol_obs: int = 60,
    min_corr_obs: int = 120,
    eig_floor: float = 1e-4,
    horizon_days: float = 1,
) -> CovarianceResult:
    """Covariance matrix of log returns as of a date.

    ``cov_ij = horizon_days * vol_i * vol_j * corr_ij``. The volatilities are
    those of ``ewma_volatility`` under both methods. The correlation is that
    of ``ewma_correlation`` or ``shrinkage_correlation``, passed through
    ``nearest_correlation``.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Pass only the tickers wanted in the matrix: under "shrinkage" every
        one of them affects the rows used and lambda.
    method : str
        "ewma" for day-to-day risk, "shrinkage" for hedge ratios and
        allocation.
    asof : Timestamp, str or None
        Last date to use. None means the last date in the panel. If it is not
        a panel date, the last panel date before it applies.
    lookback : int
        Window length in panel rows. All rows are used if there are fewer.
    vol_half_life, corr_half_life : float
        Half-lives in panel rows. ``corr_half_life`` has no effect under
        "shrinkage", which weights its rows equally.
    min_vol_obs : int
        Fewest observations in the window for a volatility.
    min_corr_obs : int
        Fewest observations per series and common dates per pair for "ewma";
        fewest complete rows for "shrinkage".
    eig_floor : float
        Smallest eigenvalue allowed in the correlation.
    horizon_days : float
        Trading days the covariance covers, scaled by the square root of time.

    Returns
    -------
    CovarianceResult
        Covariance, correlation, volatility and diagnostics, in the caller's
        ticker order.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        No panel date on or before ``asof``; too few observations, common
        dates or complete rows in the window; or a series with zero variance.
    ConvergenceError
        The correlation could not be repaired within the iteration limit.
    ValueError
        Unknown method, or a setting out of range.

    Examples
    --------
    Dollar volatility of a book over one day, with ``exposure_usd`` a Series
    of signed US dollar exposures indexed by ticker::

        res = build_covariance(returns[list(exposure_usd.index)])
        usd_vol = np.sqrt(exposure_usd @ res.cov @ exposure_usd)
    """
    if method not in _METHODS:
        raise ValueError(f"method must be one of {_METHODS}, got {method!r}")
    lookback = _check_count(lookback, "lookback")
    vol_half_life = check_positive(vol_half_life, "vol_half_life")
    corr_half_life = check_positive(corr_half_life, "corr_half_life")
    min_vol_obs = _check_count(min_vol_obs, "min_vol_obs")
    min_corr_obs = _check_count(min_corr_obs, "min_corr_obs")
    horizon_days = check_positive(horizon_days, "horizon_days")
    panel = check_panel(returns)
    if asof is not None:
        panel = panel.loc[panel.index <= pd.Timestamp(asof)]
        if panel.empty:
            raise InsufficientDataError(f"returns has no date on or before asof={asof}")
    window = panel.iloc[-lookback:]

    vol = ewma_volatility(window, half_life=vol_half_life, min_obs=min_vol_obs)
    shrinkage = None
    if method == "ewma":
        raw = ewma_correlation(window, half_life=corr_half_life, min_obs=min_corr_obs)
    else:
        raw, shrinkage = shrinkage_correlation(window, min_obs=min_corr_obs)
    corr = nearest_correlation(raw, eig_floor=eig_floor)
    shift = float(np.linalg.norm(corr.to_numpy() - raw.to_numpy()))

    daily = vol.to_numpy()
    cov = horizon_days * np.outer(daily, daily) * corr.to_numpy()
    return CovarianceResult(
        cov=pd.DataFrame(cov, index=corr.index, columns=corr.columns),
        corr=corr,
        vol=vol,
        method=method,
        asof=window.index[-1],
        window_start=window.index[0],
        n_rows=len(window),
        n_complete_rows=int(window.notna().all(axis=1).sum()),
        shrinkage=shrinkage,
        min_eig_raw=_min_eig(raw.to_numpy()),
        min_eig_final=_min_eig(corr.to_numpy()),
        psd_adjusted=shift > 0.0,
        frobenius_shift=shift,
    )


def _ewma_weights(n_rows: int, half_life: float) -> np.ndarray:
    """Weights 0.5 ** (age / half_life), oldest row first, last row 1."""
    age = np.arange(n_rows - 1, -1, -1, dtype="float64")
    return 0.5 ** (age / half_life)


def _as_correlation(values: np.ndarray, tickers: pd.Index) -> pd.DataFrame:
    """Label a correlation array, removing rounding from symmetry and diagonal."""
    out = (values + values.T) / 2.0
    np.fill_diagonal(out, 1.0)
    return pd.DataFrame(out, index=tickers, columns=tickers)


def _min_eig(matrix: np.ndarray) -> float:
    """Smallest eigenvalue of a symmetric matrix."""
    return float(np.linalg.eigvalsh(matrix)[0])


def _floor_eigenvalues(matrix: np.ndarray, eig_floor: float) -> np.ndarray:
    """Nearest symmetric matrix with no eigenvalue below ``eig_floor``."""
    values, vectors = np.linalg.eigh(matrix)
    out = (vectors * np.maximum(values, eig_floor)) @ vectors.T
    return (out + out.T) / 2.0


def _check_count(value: int, name: str, *, least: int = 1) -> int:
    """Return ``value`` as an int, or raise ValueError if below ``least``."""
    number = float(value)
    if not (number.is_integer() and number >= least):
        raise ValueError(
            f"{name} must be a whole number of at least {least}, got {value}"
        )
    return int(number)


def _check_series_counts(panel: pd.DataFrame, min_obs: int) -> None:
    """Raise if any series has fewer than ``min_obs`` observations."""
    counts = panel.count()
    short = counts[counts < min_obs]
    if len(short):
        listed = ", ".join(f"{ticker} ({count})" for ticker, count in short.items())
        raise InsufficientDataError(f"fewer than {min_obs} observations: {listed}")


def _check_variance(tickers: pd.Index, flat: np.ndarray, where: str) -> None:
    """Raise if any series is flagged as having zero variance."""
    if flat.any():
        names = ", ".join(str(t) for t in tickers[flat])
        raise InsufficientDataError(
            f"zero variance {where}, so correlation is undefined: {names}"
        )


def _check_correlation(corr: pd.DataFrame) -> np.ndarray:
    """Check the layout of a correlation matrix and return its values."""
    if not isinstance(corr, pd.DataFrame):
        raise ValueError(f"corr must be a DataFrame, got {type(corr).__name__}")
    rows, cols = corr.shape
    if rows != cols or rows == 0:
        raise ValueError(f"corr is not square: {rows} rows, {cols} columns")
    if not corr.index.equals(corr.columns):
        raise ValueError("corr must have the same tickers, in one order, on both edges")
    values = corr.to_numpy(dtype="float64")

    def first_pair(bad: np.ndarray) -> str:
        i, j = np.argwhere(bad)[0]
        return f"{corr.index[i]}/{corr.columns[j]}"

    if not np.isfinite(values).all():
        pair = first_pair(~np.isfinite(values))
        raise ValueError(f"corr has missing or infinite values, first at {pair}")
    uneven = np.abs(values - values.T) > _INPUT_TOL
    if uneven.any():
        raise ValueError(f"corr is not symmetric, first at {first_pair(uneven)}")
    off_unit = np.abs(np.diag(values) - 1.0) > _INPUT_TOL
    if off_unit.any():
        ticker = corr.index[int(np.argmax(off_unit))]
        raise ValueError(f"corr does not have a unit diagonal, first at {ticker}")
    return values
```

## tests/test\_covariance.py

[Open the file](output/tests/test_covariance.py) · Python code, 18 KB

```
"""Tests for nlq.covariance.

Expected values are worked by hand, taken from Higham (2002), or recomputed
with plain loops that follow the formulas of QL-2026-14 term by term.
"""

import dataclasses
import math

import numpy as np
import pandas as pd
import pytest

from nlq import (
    ConvergenceError,
    CovarianceResult,
    InsufficientDataError,
    InvalidPanelError,
    build_covariance,
    ewma_correlation,
    ewma_volatility,
    nearest_correlation,
    shrinkage_correlation,
)

NAN = np.nan


def frame(**columns):
    """Small panel on consecutive business days."""
    n = len(next(iter(columns.values())))
    return pd.DataFrame(columns, index=pd.bdate_range("2026-01-05", periods=n))


def matrix(values, tickers=None):
    return pd.DataFrame(values, index=tickers, columns=tickers, dtype="float64")


def patchy_panel(rows=150, seed=7):
    """Correlated series with different holidays and one late start."""
    rng = np.random.default_rng(seed)
    common = rng.standard_normal((rows, 1))
    data = 0.01 * (common + rng.standard_normal((rows, 4)))
    data[rng.random((rows, 4)) < 0.05] = NAN
    data[:40, 2] = NAN
    index = pd.bdate_range("2025-09-01", periods=rows)
    return pd.DataFrame(data, index=index, columns=["ZS", "ZM", "RSU", "FCPO"])


def near_copy_panel(rows=150, seed=3):
    """X, a noisy copy of X and their spread, with gaps on different dates.

    The spread is an exact combination of the other two, so the pairwise
    correlation matrix has an eigenvalue near or below zero.
    """
    rng = np.random.default_rng(seed)
    x = 0.01 * rng.standard_normal(rows)
    fx = 0.004 * rng.standard_normal(rows)
    panel = pd.DataFrame(
        {"RS": x, "USDCAD": fx, "RSU": x - fx},
        index=pd.bdate_range("2025-09-01", periods=rows),
    )
    panel.iloc[5:rows:11, 0] = NAN
    panel.iloc[8:rows:13, 1] = NAN
    return panel


# EWMA volatility


def test_volatility_by_hand_with_age_counted_over_missing_rows():
    # Half-life 1, ages 2, 1, 0: the middle row is missing but still ages the
    # first. (0.25 * 0.02^2 + 1 * 0.01^2) / (0.25 + 1) = 1.6e-4.
    got = ewma_volatility(frame(RS=[0.02, NAN, 0.01]), half_life=1, min_obs=2)
    assert got["RS"] == pytest.approx(math.sqrt(1.6e-4), rel=1e-14)


def test_volatility_age_runs_from_the_last_panel_row():
    # ZC misses the last row, so its ages are 2 and 1, against 1 and 0 for a
    # count from its own last return. The ratio of weights is unchanged, so the
    # figure is too: (0.5 * 4 + 1 * 1) / 1.5 = 2 (in units of 1e-4).
    panel = frame(ZC=[0.02, 0.01, NAN], ZS=[0.01, 0.01, 0.01])
    got = ewma_volatility(panel, half_life=1, min_obs=2)
    assert got["ZC"] == pytest.approx(math.sqrt(2e-4), rel=1e-14)
    assert got["ZS"] == pytest.approx(0.01, rel=1e-14)


def test_volatility_does_not_subtract_the_mean():
    got = ewma_volatility(frame(ZC=[0.01] * 5), min_obs=5)
    assert got["ZC"] == pytest.approx(0.01, rel=1e-14)


def test_volatility_names_every_short_series_with_its_count():
    panel = frame(ZC=[0.01] * 5, BFSTL=[NAN] * 3 + [0.01] * 2, ZO=[NAN] * 5)
    with pytest.raises(InsufficientDataError, match=r"BFSTL \(2\), ZO \(0\)"):
        ewma_volatility(panel, min_obs=3)


def test_volatility_reports_weights_that_underflow():
    panel = frame(ZC=[0.01] + [NAN] * 1999, ZS=[0.01] * 2000)
    with pytest.raises(InsufficientDataError, match="no weight.*ZC"):
        ewma_volatility(panel, half_life=1, min_obs=1)


# EWMA correlation


def test_correlation_by_hand_uses_common_rows_only():
    # Rows 0, 2 and 3 are common, with weights 1/8, 1/2, 1 at half-life 1.
    # cross = 2/8 + 1/2 - 1 = -1/4, ZC = 4/8 + 1/2 + 1 = 2,
    # ZS = 1/8 + 1/2 + 1 = 13/8. The 9 in row 1 must not enter the ZC sum.
    panel = frame(ZC=[0.02, 0.09, 0.01, 0.01], ZS=[0.01, NAN, 0.01, -0.01])
    got = ewma_correlation(panel, half_life=1, min_obs=3)
    assert got.loc["ZC", "ZS"] == pytest.approx(-0.25 / math.sqrt(13 / 4), rel=1e-13)
    assert got.loc["ZC", "ZC"] == 1.0


def test_correlation_agrees_with_plain_loops():
    panel = patchy_panel()
    got = ewma_correlation(panel, half_life=30, min_obs=50)
    last = len(panel) - 1
    for a in panel:
        for b in panel:
            ab = aa = bb = 0.0
            for t, (x, y) in enumerate(zip(panel[a], panel[b])):
                if not (math.isnan(x) or math.isnan(y)):
                    w = 0.5 ** ((last - t) / 30)
                    ab, aa, bb = ab + w * x * y, aa + w * x * x, bb + w * y * y
            assert got.loc[a, b] == pytest.approx(ab / math.sqrt(aa * bb), rel=1e-12)


def test_correlation_is_returned_without_repair():
    # Each pair shares two dates, on which the pairs read +1, +1 and -1.
    # That matrix has eigenvalues 2, 2 and -1.
    panel = frame(
        ZW=[0.01, 0.02, 0.01, 0.02, NAN, NAN],
        KE=[0.01, 0.02, NAN, NAN, 0.01, 0.02],
        MWE=[NAN, NAN, 0.01, 0.02, -0.01, -0.02],
    )
    got = ewma_correlation(panel, min_obs=2)
    np.testing.assert_allclose(got, [[1, 1, 1], [1, 1, -1], [1, -1, 1]], atol=1e-14)
    assert np.linalg.eigvalsh(got)[0] == pytest.approx(-1.0)


def test_correlation_names_the_short_pair_with_its_count():
    panel = frame(ZC=[0.01, 0.02, 0.01, NAN], FCPO=[NAN, 0.01, 0.02, 0.01])
    with pytest.raises(InsufficientDataError, match=r"ZC/FCPO \(2\)"):
        ewma_correlation(panel, min_obs=3)


def test_correlation_names_the_short_series_before_its_pairs():
    panel = frame(ZC=[0.01, 0.02, 0.01], BFSTL=[NAN, NAN, 0.01])
    with pytest.raises(InsufficientDataError, match=r"observations: BFSTL \(1\)"):
        ewma_correlation(panel, min_obs=2)


def test_correlation_names_a_series_with_zero_variance():
    panel = frame(ZC=[0.01, 0.02, 0.01], PEG=[0.0, 0.0, 0.0])
    with pytest.raises(InsufficientDataError, match="zero variance.*PEG"):
        ewma_correlation(panel, min_obs=2)


def test_correlation_names_a_pair_with_zero_variance_on_common_dates():
    panel = frame(ZC=[0.0, 0.0, 0.01], ZS=[0.01, 0.02, NAN])
    with pytest.raises(InsufficientDataError, match="ZC has zero weighted.*ZS"):
        ewma_correlation(panel, min_obs=2)


# Shrinkage correlation


def test_shrinkage_by_hand():
    # n = 4, sd 1.1547 and 1.6330. w = (c, 0, 0, c) with c = 3 / (2 sqrt 2), so
    # wbar = c/2, r = 4/3 * c/2 = 1/sqrt 2, var = 4/27 * 4 * (c/2)^2 = 1/6,
    # lambda = (1/6) / (1/2) = 1/3.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], ZS=[0.02, 0.0, 0.0, -0.02])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == pytest.approx(1 / 3, rel=1e-13)
    assert corr.loc["ZC", "ZS"] == pytest.approx(2 / 3 / math.sqrt(2), rel=1e-13)
    assert corr.loc["ZC", "ZC"] == 1.0


def test_shrinkage_subtracts_the_mean_and_drops_incomplete_rows():
    # The hand example again, with ZC moved by a constant and a row added on
    # which only ZC is present.
    panel = frame(ZC=[0.06, 0.06, 0.90, 0.04, 0.04], ZS=[0.02, 0.0, NAN, 0.0, -0.02])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == pytest.approx(1 / 3, rel=1e-12)
    assert corr.loc["ZC", "ZS"] == pytest.approx(2 / 3 / math.sqrt(2), rel=1e-12)


def test_shrinkage_agrees_with_plain_loops():
    panel = patchy_panel()
    corr, lam = shrinkage_correlation(panel, min_obs=50)
    rows = [row for row in panel.to_numpy().tolist() if not any(map(math.isnan, row))]
    n, p = len(rows), panel.shape[1]
    assert n < len(panel) - 40

    mean = [sum(row[i] for row in rows) / n for i in range(p)]
    sd = [
        math.sqrt(sum((row[i] - mean[i]) ** 2 for row in rows) / (n - 1))
        for i in range(p)
    ]
    x = [[(row[i] - mean[i]) / sd[i] for i in range(p)] for row in rows]
    r, noise, signal = {}, 0.0, 0.0
    for i in range(p):
        for j in range(p):
            if i != j:
                w = [xk[i] * xk[j] for xk in x]
                wbar = sum(w) / n
                r[i, j] = n / (n - 1) * wbar
                noise += n / (n - 1) ** 3 * sum((wk - wbar) ** 2 for wk in w)
                signal += r[i, j] ** 2
    assert 0.0 < noise / signal < 1.0
    assert lam == pytest.approx(noise / signal, rel=1e-11)
    for (i, j), rij in r.items():
        assert corr.iloc[i, j] == pytest.approx((1 - lam) * rij, rel=1e-11)


def test_shrinkage_is_capped_at_one():
    # Orthogonal series: every sample correlation is zero.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], HE=[0.01, -0.01, 0.01, -0.01])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == 1.0
    np.testing.assert_array_equal(corr, np.eye(2))


def test_shrinkage_gives_the_complete_row_count():
    panel = frame(ZC=[0.01, NAN, 0.02, 0.01], BFSTL=[NAN, 0.02, 0.01, NAN])
    with pytest.raises(InsufficientDataError, match=r"1 complete rows.*BFSTL \(2\)"):
        shrinkage_correlation(panel, min_obs=2)


def test_shrinkage_names_a_constant_series():
    # PEG moves only on a row that is not complete.
    panel = frame(ZC=[0.01, NAN, 0.02, -0.01], PEG=[0.001, 0.5, 0.001, 0.001])
    with pytest.raises(InsufficientDataError, match="zero variance.*PEG"):
        shrinkage_correlation(panel, min_obs=3)


# Nearest correlation matrix


def test_nearest_matches_higham_2002():
    # The worked example in Higham (2002), published to four decimals.
    bad = matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
    got = nearest_correlation(bad, eig_floor=0.0)
    want = [[1, 0.7607, 0.1573], [0.7607, 1, 0.7607], [0.1573, 0.7607, 1]]
    np.testing.assert_allclose(got, want, atol=5e-5)


def test_nearest_meets_the_floor_by_hand():
    # With all pairs equal to rho the smallest eigenvalue is 1 + 2 rho. By
    # symmetry the nearest matrix is of the same form, so rho = (0.01 - 1) / 2.
    bad = matrix(np.full((3, 3), -0.9) + 1.9 * np.eye(3))
    got = nearest_correlation(bad, eig_floor=0.01)
    want = np.full((3, 3), -0.495) + 1.495 * np.eye(3)
    np.testing.assert_allclose(got, want, atol=1e-9)
    assert np.linalg.eigvalsh(got)[0] == pytest.approx(0.01, abs=1e-8)


def test_nearest_is_nearer_than_any_other_valid_matrix():
    # The nearest point X of a convex set to A is the only one for which
    # <A - X, Z - X> <= 0 at every Z in the set. Clip-and-rescale fails this.
    rng = np.random.default_rng(11)
    noise = np.triu(rng.uniform(-1, 1, (8, 8)), k=1)
    bad = noise + noise.T + np.eye(8)
    floor = 0.05
    got = nearest_correlation(matrix(bad), eig_floor=floor).to_numpy()
    assert np.linalg.eigvalsh(got)[0] >= floor - 1e-8

    values, vectors = np.linalg.eigh(bad)
    clipped = (vectors * np.maximum(values, floor)) @ vectors.T
    scale = np.sqrt(np.diag(clipped))
    clipped = clipped / np.outer(scale, scale)
    blend = 0.9 * clipped + 0.1 * np.eye(8)
    assert np.linalg.eigvalsh(blend)[0] >= floor
    assert np.linalg.norm(got - bad) < np.linalg.norm(blend - bad)

    others = [blend]
    for _ in range(200):
        factor = rng.standard_normal((8, rng.integers(1, 9)))
        factor /= np.linalg.norm(factor, axis=1, keepdims=True)
        others.append((1 - floor) * factor @ factor.T + floor * np.eye(8))
    assert max(np.sum((bad - got) * (z - got)) for z in others) <= 1e-8


def test_nearest_returns_a_good_matrix_unchanged_as_a_copy():
    good = matrix([[1, 0.3], [0.3, 1]], ["ZC", "ZS"])
    got = nearest_correlation(good)
    pd.testing.assert_frame_equal(got, good)
    got.iloc[0, 1] = 0.0
    assert good.iloc[0, 1] == 0.3


def test_nearest_leaves_its_own_output_unchanged():
    once = nearest_correlation(matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]]))
    pd.testing.assert_frame_equal(nearest_correlation(once), once)


@pytest.mark.parametrize(
    ("bad", "message"),
    [
        (pd.DataFrame(np.ones((2, 3))), "not square"),
        (matrix([[1, 0.2], [0.3, 1]], ["ZC", "ZS"]), "not symmetric.*ZC/ZS"),
        (matrix([[1, NAN], [NAN, 1]], ["ZC", "ZS"]), "missing.*ZC/ZS"),
        (matrix([[1, 0.2], [0.2, 1.1]], ["ZC", "ZS"]), "unit diagonal.*ZS"),
        (
            pd.DataFrame(np.eye(2), index=["ZC", "ZS"], columns=["ZS", "ZC"]),
            "same tickers",
        ),
        (np.eye(2), "DataFrame"),
    ],
)
def test_nearest_says_what_is_wrong_with_its_input(bad, message):
    with pytest.raises(ValueError, match=message):
        nearest_correlation(bad)


def test_nearest_raises_when_out_of_iterations():
    bad = matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
    with pytest.raises(ConvergenceError, match="max_iter=3"):
        nearest_correlation(bad, max_iter=3)


@pytest.mark.parametrize(
    "setting", [{"eig_floor": -0.1}, {"eig_floor": 1.0}, {"tol": 0}, {"max_iter": 0}]
)
def test_nearest_rejects_settings_out_of_range(setting):
    with pytest.raises(ValueError, match=next(iter(setting))):
        nearest_correlation(matrix(np.eye(2)), **setting)


# build_covariance


SHORT = {"min_vol_obs": 30, "min_corr_obs": 30}


def test_build_by_hand():
    # The shrinkage example: correlation 2/3 / sqrt 2. The long half-life makes
    # the volatility weights equal, so the variances are 1e-4 and 2e-4.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], ZS=[0.02, 0.0, 0.0, -0.02])
    got = build_covariance(
        panel,
        method="shrinkage",
        vol_half_life=1e12,
        min_vol_obs=4,
        min_corr_obs=4,
        horizon_days=10,
    )
    want = 10 * np.array([[1e-4, 2e-4 / 3], [2e-4 / 3, 2e-4]])
    np.testing.assert_allclose(got.cov, want, rtol=1e-10)
    np.testing.assert_allclose(got.vol, np.sqrt([1e-4, 2e-4]), rtol=1e-10)
    assert got.shrinkage == pytest.approx(1 / 3)


@pytest.mark.parametrize("method", ["ewma", "shrinkage"])
def test_build_combines_the_public_pieces(method):
    panel = patchy_panel()
    got = build_covariance(
        panel, method=method, lookback=100, vol_half_life=10, corr_half_life=20, **SHORT
    )
    window = panel.iloc[50:]
    vol = ewma_volatility(window, half_life=10, min_obs=30)
    if method == "ewma":
        corr, lam = ewma_correlation(window, half_life=20, min_obs=30), None
    else:
        corr, lam = shrinkage_correlation(window, min_obs=30)
    pd.testing.assert_series_equal(got.vol, vol)
    pd.testing.assert_frame_equal(got.corr, corr)
    assert got.shrinkage == lam
    for a in panel:
        for b in panel:
            assert got.cov.loc[a, b] == pytest.approx(vol[a] * vol[b] * corr.loc[a, b])


def test_build_fills_in_the_diagnostics():
    panel = patchy_panel()
    got = build_covariance(panel, lookback=100, **SHORT)
    assert isinstance(got, CovarianceResult)
    assert got.method == "ewma"
    assert (got.asof, got.window_start) == (panel.index[-1], panel.index[-100])
    assert got.n_rows == 100
    assert got.n_complete_rows == len(panel.iloc[-100:].dropna())
    assert got.min_eig_raw == got.min_eig_final
    assert got.min_eig_raw == pytest.approx(np.linalg.eigvalsh(got.corr)[0])
    assert (got.psd_adjusted, got.frobenius_shift) == (False, 0.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        got.method = "shrinkage"


def test_build_repairs_the_correlation_and_reports_it():
    panel = near_copy_panel()
    raw = ewma_correlation(panel)
    got = build_covariance(panel, eig_floor=0.01)
    assert got.psd_adjusted is True
    assert got.min_eig_raw == pytest.approx(np.linalg.eigvalsh(raw)[0])
    assert got.min_eig_raw < 0.01
    assert got.min_eig_final == pytest.approx(0.01, abs=1e-8)
    assert got.frobenius_shift == pytest.approx(
        np.sqrt(((got.corr - raw) ** 2).sum().sum())
    )
    np.testing.assert_allclose(np.diag(got.cov), got.vol**2, rtol=1e-12)


def test_build_window_stops_at_asof():
    panel = patchy_panel()
    got = build_covariance(panel, asof=panel.index[119], lookback=80, **SHORT)
    want = build_covariance(panel.iloc[40:120], **SHORT)
    assert (got.asof, got.window_start) == (panel.index[119], panel.index[40])
    pd.testing.assert_frame_equal(got.cov, want.cov)


def test_build_falls_back_to_the_panel_date_before_asof():
    panel = patchy_panel()
    friday = panel.index[panel.index.dayofweek == 4][-1]
    sunday = (friday + pd.Timedelta(days=2)).strftime("%Y-%m-%d")
    assert build_covariance(panel, asof=sunday, **SHORT).asof == friday


def test_build_uses_every_row_when_there_are_fewer_than_lookback():
    panel = patchy_panel()
    got = build_covariance(panel, lookback=10_000, **SHORT)
    assert (got.n_rows, got.window_start) == (len(panel), panel.index[0])


def test_build_counts_only_the_window():
    # RSU has 110 possible rows in the panel but none in the first 40.
    panel = patchy_panel()
    with pytest.raises(InsufficientDataError, match=r"RSU \(\d+\)"):
        build_covariance(panel, asof=panel.index[60], **SHORT)


def test_build_rejects_an_asof_before_the_panel():
    with pytest.raises(InsufficientDataError, match="2020-01-01"):
        build_covariance(patchy_panel(), asof="2020-01-01")


@pytest.mark.parametrize(
    "setting",
    [
        {"method": "garch"},
        {"vol_half_life": 0},
        {"corr_half_life": -1},
        {"lookback": 0},
        {"lookback": 10.5},
        {"horizon_days": 0},
        {"min_vol_obs": 0},
        {"min_corr_obs": 0},
    ],
)
def test_build_names_the_setting_out_of_range(setting):
    with pytest.raises(ValueError, match=next(iter(setting))):
        build_covariance(patchy_panel(), **{**SHORT, **setting})


# Rules that hold for every function that takes a panel


PANEL_FUNCTIONS = [
    lambda p: ewma_volatility(p, min_obs=30),
    lambda p: ewma_correlation(p, min_obs=30),
    lambda p: shrinkage_correlation(p, min_obs=30)[0],
    lambda p: build_covariance(p, **SHORT).cov,
    lambda p: build_covariance(p, method="shrinkage", **SHORT).cov,
]


@pytest.mark.parametrize("function", PANEL_FUNCTIONS)
def test_panel_layout_is_checked(function):
    with pytest.raises(InvalidPanelError, match="sorted"):
        function(patchy_panel().iloc[::-1])


@pytest.mark.parametrize("function", PANEL_FUNCTIONS)
def test_input_is_left_alone_and_ticker_order_is_kept(function):
    panel = patchy_panel()
    before = panel.copy(deep=True)
    got = function(panel)
    pd.testing.assert_frame_equal(panel, before)
    assert list(got.index) == ["ZS", "ZM", "RSU", "FCPO"]
    if isinstance(got, pd.DataFrame):
        assert list(got.columns) == list(got.index)
        np.testing.assert_array_equal(got, got.T)


@pytest.mark.parametrize("function", [ewma_volatility, ewma_correlation])
def test_half_life_must_be_positive(function):
    with pytest.raises(ValueError, match="half_life"):
        function(patchy_panel(), half_life=0)
```
