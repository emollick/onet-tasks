# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## merrow\_tide\_model.zip

[Open the file](output/merrow_tide_model.zip) · ZIP archive, 420 KB

```
merrow_tide_model/run_model.py  (9,450 bytes)
merrow_tide_model/example_output/still_water.csv  (412 bytes)
merrow_tide_model/example_output/check_against_log.csv  (682 bytes)
merrow_tide_model/example_output/still_water_range.csv  (66 bytes)
merrow_tide_model/example_output/options_high.csv  (1,599 bytes)
merrow_tide_model/example_output/closures_by_fixed_deck.csv  (24,691 bytes)
merrow_tide_model/example_output/uncertainty.csv  (1,432 bytes)
merrow_tide_model/example_output/sea_level_tolerance.csv  (494 bytes)
merrow_tide_model/example_output/screen_output.txt  (6,893 bytes)
merrow_tide_model/example_output/options_intermediate.csv  (1,557 bytes)
merrow_tide_model/example_output/closures.csv  (2,847 bytes)
merrow_tide_model/example_output/closures.xlsx  (9,567 bytes)
merrow_tide_model/README.txt  (3,385 bytes)
merrow_tide_model/data/fort_merrow_high_low_1996-2025.csv  (1,180,417 bytes)
merrow_tide_model/data/merrows_wharf_closure_log_2008-2025.xlsx  (28,542 bytes)
merrow_tide_model/data/pilot_station_met_2025-09_2025-12.csv  (76,635 bytes)
merrow_tide_model/data/fort_merrow_constituents.csv  (1,020 bytes)
merrow_tide_model/data/merrows_wharf_level_logger_2025.csv  (362,781 bytes)
merrow_tide_model/tidemodel/stillwater.py  (4,419 bytes)
merrow_tide_model/tidemodel/calibrate.py  (4,890 bytes)
merrow_tide_model/tidemodel/config.py  (4,050 bytes)
merrow_tide_model/tidemodel/__init__.py  (41 bytes)
merrow_tide_model/tidemodel/closures.py  (3,479 bytes)
merrow_tide_model/tidemodel/uncertainty.py  (2,847 bytes)
merrow_tide_model/tidemodel/tides.py  (5,998 bytes)
merrow_tide_model/tidemodel/options.py  (2,197 bytes)
merrow_tide_model/tidemodel/checks.py  (3,353 bytes)
merrow_tide_model/settings.toml  (3,114 bytes)
```

## Merrows\_Wharf\_expected\_closures\_2031-2060.xlsx

[Open the file](output/Merrows_Wharf_expected_closures_2031-2060.xlsx) · Excel workbook, 37 KB

**Sheet: Summary**

| Merrow's Wharf: expected bridge closures, 2031 to 2060 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Fore Reach Ferry District. Criteria from DBM-03 Rev 2. Elevations in ft NAVD88. Companion to the tide model report, April 2026. |   |   |   |   |   |   |   |   |
| No fixed deck elevation on the memo's list stays inside both Board limits for all 30 years. 9.25 ft is over the low-water limit in 2032-2034 and over the high-water limit in 2051-2060. |   |   |   |   |   |   |   |   |
| Recommended: open at 9.00 ft and lift 0.75 ft, effective 1 January 2046. It stays inside both limits every year under the Intermediate curve, the one the District adopted. |   |   |   |   |   |   |   |   |
| Recommended option and limits (yellow cells can be changed; every sheet follows) |   |   |   |   |   |   |   |   |
| Opening deck elevation, ft |   | 9 | Opening elevation plus lift must be 10.50 or less. |   |   |   |   |   |
| Lift, ft (0 = none) |   | 0.75 |   |   |   |   |   |   |
| Lift year, effective 1 January |   | 2046 |   |   |   |   |   |   |
| High-water limit, closures per year |   | 8 |   |   |   |   |   |   |
| Low-water limit, closures per year |   | 16 |   |   |   |   |   |   |
| Intermediate curve (sets the design) |   |   |   |   |   |   |   |   |
| Deck | First cost against 9.25 ft fixed, 2026 \$ | High water: worst year | High water: years over limit | Low water: worst year | Low water: years over limit | Years outside either limit | 30-year total closures | Inside both limits every year? |
| 8.50 fixed | -255000 | 50.99 | 23 | 1.801 | 0 | 23 | 687.294 | No |
| 8.75 fixed | -170000 | 37.802 | 15 | 5.119 | 0 | 15 | 468.062 | No |
| 9.00 fixed | -85000 | 26.588 | 13 | 11.667 | 0 | 13 | 342.713 | No |
| 9.25 fixed | 0 | 17.322 | 10 | 21.962 | 3 | 13 | 312.34 | No |
| 9.50 fixed | 85000 | 10.69 | 3 | 36.049 | 8 | 11 | 379.222 | No |
| 9.75 fixed | 170000 | 6.156 | 0 | 54.223 | 9 | 9 | 551.531 | No |
| 10.00 fixed | 255000 | 3.112 | 0 | 75.634 | 17 | 17 | 837.806 | No |
| 10.25 fixed | 340000 | 1.349 | 0 | 99.483 | 25 | 25 | 1240.4 | No |
| 10.50 fixed | 425000 | 0.577 | 0 | 126.489 | 27 | 27 | 1758.77 | No |
| 9.00 + 0.75 in 2046 | 555000 | 6.156 | 0 | 11.667 | 0 | 0 | 215.863 | Yes |
| High curve (stress case, reported only) |   |   |   |   |   |   |   |   |
| Deck | First cost against 9.25 ft fixed, 2026 \$ | High water: worst year | High water: years over limit | Low water: worst year | Low water: years over limit | Years outside either limit | 30-year total closures | Inside both limits every year? |
| 8.50 fixed | -255000 | 374.152 | 29 | 0.23 | 0 | 29 | 4282.18 | No |
| 8.75 fixed | -170000 | 329.898 | 29 | 0.742 | 0 | 29 | 3503.97 | No |
| 9.00 fixed | -85000 | 282.911 | 27 | 2.096 | 0 | 27 | 2809.56 | No |
| 9.25 fixed | 0 | 235.863 | 22 | 5.831 | 0 | 22 | 2209.39 | No |
| 9.50 fixed | 85000 | 191.782 | 18 | 12.864 | 0 | 18 | 1720.08 | No |
| 9.75 fixed | 170000 | 153.196 | 16 | 24.207 | 4 | 20 | 1355.59 | No |
| 10.00 fixed | 255000 | 119.738 | 15 | 41.205 | 6 | 21 | 1114.3 | No |
| 10.25 fixed | 340000 | 91.365 | 13 | 60.692 | 8 | 21 | 992.969 | No |
| 10.50 fixed | 425000 | 68.404 | 11 | 82.14 | 9 | 20 | 986.56 | No |
| 9.00 + 0.75 in 2046 | 555000 | 153.196 | 27 | 2.096 | 0 | 27 | 1431.74 | No |
| Lift cost of \$1,350,000 (2026 \$), paid around the lift year, is in addition to the first cost shown for the recommended option. |   |   |   |   |   |   |   |   |

**Sheet: High water - Intermediate**

| Expected high water closures per year, Intermediate sea level curve |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| High water: still water within 0.50 ft of the deck. Counted 05:45 to 22:30 local clock time. Shaded red where the number is over the Board limit. |   |   |   |   |   |   |   |   |   |   |   |
| Year | Fixed deck elevation, ft NAVD88 |   |   |   |   |   |   |   |   | Recommended |   |
|   | 8.5 | 8.75 | 9 | 9.25 | 9.5 | 9.75 | 10 | 10.25 | 10.5 | Deck that year, ft | Closures |
| 2031 | 2.329 | 1.031 | 0.475 | 0.234 | 0.124 | 0.065 | 0.038 | 0.022 | 0.011 | 9 | 0.475 |
| 2032 | 6.117 | 2.595 | 1.019 | 0.451 | 0.208 | 0.105 | 0.057 | 0.031 | 0.016 | 9 | 1.019 |
| 2033 | 9.823 | 5.125 | 2.336 | 0.953 | 0.405 | 0.192 | 0.105 | 0.058 | 0.033 | 9 | 2.336 |
| 2034 | 9.465 | 5.42 | 2.705 | 1.191 | 0.508 | 0.237 | 0.122 | 0.063 | 0.036 | 9 | 2.705 |
| 2035 | 5.139 | 2.613 | 1.215 | 0.548 | 0.262 | 0.133 | 0.067 | 0.038 | 0.022 | 9 | 1.215 |
| 2036 | 6.33 | 3.09 | 1.446 | 0.631 | 0.291 | 0.142 | 0.071 | 0.038 | 0.019 | 9 | 1.446 |
| 2037 | 11.701 | 5.818 | 2.484 | 1.016 | 0.438 | 0.206 | 0.113 | 0.064 | 0.038 | 9 | 2.484 |
| 2038 | 11.509 | 6.498 | 3.239 | 1.444 | 0.609 | 0.276 | 0.141 | 0.077 | 0.044 | 9 | 3.239 |
| 2039 | 6.799 | 3.736 | 1.843 | 0.824 | 0.364 | 0.187 | 0.096 | 0.048 | 0.028 | 9 | 1.843 |
| 2040 | 4.862 | 2.383 | 1.097 | 0.492 | 0.233 | 0.116 | 0.059 | 0.033 | 0.017 | 9 | 1.097 |
| 2041 | 10.573 | 5.112 | 2.154 | 0.871 | 0.386 | 0.19 | 0.097 | 0.054 | 0.031 | 9 | 2.154 |
| 2042 | 13.012 | 7.444 | 3.72 | 1.622 | 0.672 | 0.292 | 0.143 | 0.076 | 0.044 | 9 | 3.72 |
| 2043 | 10.067 | 6.047 | 3.158 | 1.427 | 0.61 | 0.282 | 0.146 | 0.075 | 0.041 | 9 | 3.158 |
| 2044 | 6.554 | 3.287 | 1.488 | 0.651 | 0.312 | 0.158 | 0.082 | 0.045 | 0.026 | 9 | 1.488 |
| 2045 | 14.48 | 7.437 | 3.306 | 1.358 | 0.586 | 0.276 | 0.136 | 0.071 | 0.039 | 9 | 3.306 |
| 2046 | 20.802 | 13.018 | 7.199 | 3.467 | 1.418 | 0.568 | 0.25 | 0.123 | 0.067 | 9.75 | 0.568 |
| 2047 | 19.857 | 13.507 | 8.465 | 4.689 | 2.233 | 0.941 | 0.402 | 0.195 | 0.099 | 9.75 | 0.941 |
| 2048 | 15.634 | 9.562 | 5.519 | 2.903 | 1.383 | 0.603 | 0.276 | 0.142 | 0.074 | 9.75 | 0.603 |
| 2049 | 27.436 | 15.655 | 8.029 | 3.789 | 1.723 | 0.77 | 0.355 | 0.173 | 0.087 | 9.75 | 0.77 |
| 2050 | 33.996 | 23.106 | 14.589 | 7.915 | 3.618 | 1.42 | 0.572 | 0.256 | 0.133 | 9.75 | 1.42 |
| 2051 | 37.219 | 26.037 | 17.555 | 11.118 | 6.282 | 3.092 | 1.331 | 0.554 | 0.253 | 9.75 | 3.092 |
| 2052 | 30.147 | 19.718 | 12.887 | 8.176 | 4.824 | 2.54 | 1.184 | 0.507 | 0.236 | 9.75 | 2.54 |
| 2053 | 39.728 | 24.928 | 14.927 | 8.552 | 4.581 | 2.216 | 0.985 | 0.444 | 0.214 | 9.75 | 2.216 |
| 2054 | 44.086 | 30.131 | 18.896 | 10.451 | 5.029 | 2.213 | 0.942 | 0.41 | 0.205 | 9.75 | 2.213 |
| 2055 | 50.079 | 36.899 | 25.581 | 16.378 | 9.358 | 4.567 | 1.965 | 0.811 | 0.356 | 9.75 | 4.567 |
| 2056 | 43.508 | 29.749 | 19.768 | 12.811 | 7.98 | 4.484 | 2.234 | 0.997 | 0.424 | 9.75 | 4.484 |
| 2057 | 41.781 | 28.214 | 18.567 | 11.58 | 6.642 | 3.398 | 1.555 | 0.669 | 0.313 | 9.75 | 3.398 |
| 2058 | 43.954 | 28.651 | 16.687 | 8.776 | 4.275 | 2 | 0.893 | 0.411 | 0.2 | 9.75 | 2 |
| 2059 | 50.99 | 37.802 | 26.588 | 17.322 | 9.976 | 4.898 | 2.046 | 0.825 | 0.365 | 9.75 | 4.898 |
| 2060 | 50.169 | 36.121 | 25.307 | 16.903 | 10.69 | 6.156 | 3.112 | 1.349 | 0.577 | 9.75 | 6.156 |
| Worst year | 50.99 | 37.802 | 26.588 | 17.322 | 10.69 | 6.156 | 3.112 | 1.349 | 0.577 |   | 6.156 |
| Years over limit | 23 | 15 | 13 | 10 | 3 | 0 | 0 | 0 | 0 |   | 0 |
| 30-year total | 678.146 | 440.734 | 272.249 | 158.543 | 86.02 | 42.723 | 19.575 | 8.659 | 4.048 |   | 71.551 |

**Sheet: Low water - Intermediate**

| Expected low water closures per year, Intermediate sea level curve |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Low water: bridge grade over 12.0%. Counted 05:45 to 22:30 local clock time. Shaded red where the number is over the Board limit. |   |   |   |   |   |   |   |   |   |   |   |
| Year | Fixed deck elevation, ft NAVD88 |   |   |   |   |   |   |   |   | Recommended |   |
|   | 8.5 | 8.75 | 9 | 9.25 | 9.5 | 9.75 | 10 | 10.25 | 10.5 | Deck that year, ft | Closures |
| 2031 | 0.745 | 2.621 | 7.547 | 15.791 | 26.934 | 42.554 | 63.361 | 89.308 | 120.97 | 9 | 7.547 |
| 2032 | 1.519 | 3.861 | 9.132 | 19.634 | 35.459 | 54.223 | 75.076 | 98.022 | 124.092 | 9 | 9.132 |
| 2033 | 1.801 | 5.119 | 11.667 | 21.962 | 36.049 | 54.154 | 75.634 | 99.483 | 126.489 | 9 | 11.667 |
| 2034 | 1.761 | 5.095 | 11.281 | 20.22 | 32.037 | 47.384 | 66.74 | 91.474 | 122.19 | 9 | 11.281 |
| 2035 | 0.631 | 2.408 | 7 | 14.335 | 23.369 | 34.088 | 49.277 | 72.902 | 104.617 | 9 | 7 |
| 2036 | 0.857 | 2.2 | 5.192 | 11.562 | 21.819 | 36.133 | 54.937 | 77.787 | 104.189 | 9 | 5.192 |
| 2037 | 0.615 | 1.898 | 5.049 | 11.586 | 22.932 | 39.559 | 59.176 | 80.672 | 104.124 | 9 | 5.049 |
| 2038 | 0.422 | 1.586 | 4.772 | 11.009 | 20.488 | 33.021 | 48.674 | 68.484 | 92.617 | 9 | 4.772 |
| 2039 | 0.144 | 0.583 | 2.166 | 6.147 | 12.816 | 21.354 | 32.078 | 45.882 | 64.239 | 9 | 2.166 |
| 2040 | 0.091 | 0.307 | 0.965 | 2.737 | 7.227 | 15.292 | 25.968 | 39.89 | 59.113 | 9 | 0.965 |
| 2041 | 0.102 | 0.324 | 1.034 | 2.856 | 6.925 | 15.291 | 29.461 | 47.996 | 68.942 | 9 | 1.034 |
| 2042 | 0.072 | 0.253 | 0.967 | 3.075 | 7.875 | 15.976 | 27.082 | 41.843 | 60.214 | 9 | 0.967 |
| 2043 | 0.036 | 0.119 | 0.496 | 1.772 | 5.015 | 10.749 | 18.993 | 29.731 | 43.62 | 9 | 0.496 |
| 2044 | 0.014 | 0.035 | 0.111 | 0.433 | 1.727 | 5.671 | 13.251 | 23.074 | 35.261 | 9 | 0.111 |
| 2045 | 0.039 | 0.101 | 0.308 | 0.983 | 2.695 | 6.734 | 15.629 | 30.323 | 48.952 | 9 | 0.308 |
| 2046 | 0.04 | 0.12 | 0.416 | 1.43 | 4.143 | 9.724 | 18.872 | 32.156 | 49.228 | 9.75 | 9.724 |
| 2047 | 0.034 | 0.1 | 0.409 | 1.476 | 4.328 | 9.777 | 17.792 | 28.405 | 41.711 | 9.75 | 9.777 |
| 2048 | 0.011 | 0.035 | 0.125 | 0.528 | 2.131 | 6.442 | 13.733 | 22.82 | 33.77 | 9.75 | 6.442 |
| 2049 | 0.038 | 0.096 | 0.297 | 0.949 | 2.73 | 7.084 | 15.545 | 28.38 | 45.971 | 9.75 | 7.084 |
| 2050 | 0.038 | 0.104 | 0.369 | 1.175 | 3.271 | 7.91 | 17.099 | 31.634 | 49.962 | 9.75 | 7.91 |
| 2051 | 0.035 | 0.101 | 0.362 | 1.327 | 4.036 | 9.659 | 18.749 | 31.041 | 46.324 | 9.75 | 9.659 |
| 2052 | 0.013 | 0.047 | 0.189 | 0.796 | 2.708 | 7.07 | 14.055 | 23.062 | 34.88 | 9.75 | 7.07 |
| 2053 | 0.028 | 0.068 | 0.196 | 0.684 | 2.201 | 6.185 | 13.559 | 23.386 | 35.09 | 9.75 | 6.185 |
| 2054 | 0.021 | 0.054 | 0.169 | 0.536 | 1.466 | 3.487 | 8.175 | 17.647 | 32.122 | 9.75 | 3.487 |
| 2055 | 0.017 | 0.038 | 0.098 | 0.348 | 1.215 | 3.759 | 9.411 | 19.121 | 32.987 | 9.75 | 3.759 |
| 2056 | 0.004 | 0.015 | 0.053 | 0.207 | 0.813 | 2.729 | 7 | 13.961 | 23.496 | 9.75 | 2.729 |
| 2057 | 0.01 | 0.018 | 0.038 | 0.1 | 0.36 | 1.332 | 4.288 | 10.492 | 19.388 | 9.75 | 1.332 |
| 2058 | 0.005 | 0.01 | 0.023 | 0.055 | 0.175 | 0.552 | 1.513 | 3.941 | 9.664 | 9.75 | 0.552 |
| 2059 | 0.004 | 0.009 | 0.022 | 0.051 | 0.153 | 0.51 | 1.641 | 4.51 | 10.609 | 9.75 | 0.51 |
| 2060 | 0.001 | 0.003 | 0.011 | 0.033 | 0.105 | 0.405 | 1.462 | 4.312 | 9.886 | 9.75 | 0.405 |
| Worst year | 1.801 | 5.119 | 11.667 | 21.962 | 36.049 | 54.223 | 75.634 | 99.483 | 126.489 |   | 11.667 |
| Years over limit | 0 | 0 | 0 | 3 | 8 | 9 | 17 | 25 | 27 |   | 0 |
| 30-year total | 9.148 | 27.328 | 70.464 | 153.797 | 293.202 | 508.808 | 818.231 | 1231.74 | 1754.72 |   | 144.312 |

**Sheet: High water - High**

| Expected high water closures per year, High sea level curve |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| High water: still water within 0.50 ft of the deck. Counted 05:45 to 22:30 local clock time. Shaded red where the number is over the Board limit (the limits apply to the Intermediate curve; High is a stress case). |   |   |   |   |   |   |   |   |   |   |   |
| Year | Fixed deck elevation, ft NAVD88 |   |   |   |   |   |   |   |   | Recommended |   |
|   | 8.5 | 8.75 | 9 | 9.25 | 9.5 | 9.75 | 10 | 10.25 | 10.5 | Deck that year, ft | Closures |
| 2031 | 7.235 | 3.45 | 1.557 | 0.689 | 0.33 | 0.168 | 0.087 | 0.047 | 0.027 | 9 | 1.557 |
| 2032 | 17.925 | 9.982 | 4.736 | 1.924 | 0.767 | 0.35 | 0.166 | 0.086 | 0.047 | 9 | 4.736 |
| 2033 | 23.975 | 15.525 | 9.042 | 4.632 | 2.067 | 0.846 | 0.363 | 0.177 | 0.097 | 9 | 9.042 |
| 2034 | 23.337 | 15.494 | 9.669 | 5.558 | 2.789 | 1.23 | 0.525 | 0.243 | 0.126 | 9 | 9.669 |
| 2035 | 17.469 | 10.336 | 5.883 | 3.063 | 1.445 | 0.65 | 0.304 | 0.154 | 0.078 | 9 | 5.883 |
| 2036 | 26.503 | 15.609 | 8.321 | 4.144 | 1.97 | 0.884 | 0.387 | 0.186 | 0.094 | 9 | 8.321 |
| 2037 | 36.926 | 25.826 | 16.285 | 8.894 | 4.131 | 1.696 | 0.7 | 0.318 | 0.159 | 9 | 16.285 |
| 2038 | 36.888 | 25.362 | 16.565 | 10.146 | 5.557 | 2.693 | 1.182 | 0.497 | 0.234 | 9 | 16.565 |
| 2039 | 26.779 | 17.461 | 11.053 | 6.577 | 3.595 | 1.764 | 0.785 | 0.347 | 0.18 | 9 | 11.053 |
| 2040 | 31.289 | 18.718 | 10.221 | 5.26 | 2.602 | 1.208 | 0.544 | 0.255 | 0.124 | 9 | 10.221 |
| 2041 | 47.492 | 33.752 | 22.46 | 13.559 | 7.017 | 3.108 | 1.25 | 0.535 | 0.25 | 9 | 22.46 |
| 2042 | 51.848 | 38.432 | 27.136 | 18.068 | 11.14 | 6.129 | 2.936 | 1.247 | 0.514 | 9 | 27.136 |
| 2043 | 48.514 | 33.602 | 22.997 | 15.409 | 9.993 | 5.992 | 3.119 | 1.407 | 0.602 | 9 | 22.997 |
| 2044 | 59.885 | 40.224 | 24.972 | 14.224 | 7.797 | 3.999 | 1.863 | 0.811 | 0.382 | 9 | 24.972 |
| 2045 | 84.089 | 62.909 | 45.493 | 31.389 | 19.821 | 10.995 | 5.296 | 2.236 | 0.924 | 9 | 45.493 |
| 2046 | 94.581 | 71.992 | 54.291 | 40.077 | 28.765 | 19.494 | 11.996 | 6.506 | 3.063 | 9.75 | 19.494 |
| 2047 | 108.008 | 78.771 | 57.271 | 41.469 | 29.47 | 20.866 | 14.277 | 9.065 | 5.114 | 9.75 | 20.866 |
| 2048 | 142.113 | 103.573 | 70.896 | 46.361 | 29.697 | 18.986 | 11.873 | 7.028 | 3.866 | 9.75 | 18.986 |
| 2049 | 169.43 | 132.167 | 101.274 | 76.085 | 55.383 | 38.05 | 23.652 | 13.058 | 6.511 | 9.75 | 38.05 |
| 2050 | 182.637 | 145.798 | 113.774 | 86.433 | 64.692 | 47.752 | 33.996 | 23.106 | 14.589 | 9.75 | 47.752 |
| 2051 | 207.965 | 164.813 | 128.423 | 98.376 | 74.177 | 55.709 | 41.099 | 29.1 | 19.8 | 9.75 | 55.709 |
| 2052 | 249.935 | 206.599 | 165.727 | 125.194 | 87.624 | 58.548 | 38.733 | 25.497 | 16.624 | 9.75 | 58.548 |
| 2053 | 279.217 | 237.615 | 193.924 | 151.707 | 114.194 | 82.637 | 57.514 | 38.005 | 23.718 | 9.75 | 82.637 |
| 2054 | 288.189 | 243.08 | 197.799 | 154.777 | 118.092 | 88.795 | 65.579 | 47.278 | 32.698 | 9.75 | 88.795 |
| 2055 | 297.681 | 246.327 | 199.636 | 159.403 | 125.709 | 97.608 | 74.948 | 57.37 | 43.296 | 9.75 | 97.608 |
| 2056 | 323.443 | 274.718 | 227.52 | 183.573 | 143.266 | 108.133 | 79.31 | 57.178 | 40.443 | 9.75 | 108.133 |
| 2057 | 337.843 | 297.605 | 254.953 | 211.942 | 170.992 | 131.164 | 94.288 | 64.574 | 43.477 | 9.75 | 131.164 |
| 2058 | 339.356 | 301.25 | 261.168 | 217.308 | 171.499 | 129.818 | 96.445 | 70.904 | 50.941 | 9.75 | 129.818 |
| 2059 | 346.657 | 300.356 | 254.722 | 211.478 | 170.905 | 135.576 | 105.644 | 81.025 | 61.828 | 9.75 | 135.576 |
| 2060 | 374.152 | 329.898 | 282.911 | 235.863 | 191.782 | 153.196 | 119.738 | 91.365 | 68.404 | 9.75 | 153.196 |
| Worst year | 374.152 | 329.898 | 282.911 | 235.863 | 191.782 | 153.196 | 119.738 | 91.365 | 68.404 |   | 153.196 |
| Years over limit | 29 | 29 | 27 | 22 | 18 | 16 | 15 | 13 | 11 |   | 27 |
| 30-year total | 4281.36 | 3501.24 | 2800.68 | 2183.58 | 1657.27 | 1228.04 | 888.599 | 629.605 | 438.21 |   | 1422.72 |

**Sheet: Low water - High**

| Expected low water closures per year, High sea level curve |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Low water: bridge grade over 12.0%. Counted 05:45 to 22:30 local clock time. Shaded red where the number is over the Board limit (the limits apply to the Intermediate curve; High is a stress case). |   |   |   |   |   |   |   |   |   |   |   |
| Year | Fixed deck elevation, ft NAVD88 |   |   |   |   |   |   |   |   | Recommended |   |
|   | 8.5 | 8.75 | 9 | 9.25 | 9.5 | 9.75 | 10 | 10.25 | 10.5 | Deck that year, ft | Closures |
| 2031 | 0.107 | 0.382 | 1.402 | 4.617 | 11.328 | 20.928 | 34.135 | 52.343 | 75.658 | 9 | 1.402 |
| 2032 | 0.23 | 0.742 | 2.076 | 5.113 | 11.86 | 24.207 | 41.205 | 60.692 | 82.14 | 9 | 2.076 |
| 2033 | 0.181 | 0.643 | 2.096 | 5.831 | 12.864 | 23.708 | 38.355 | 56.967 | 78.872 | 9 | 2.096 |
| 2034 | 0.124 | 0.469 | 1.681 | 4.908 | 10.977 | 19.825 | 31.49 | 46.7 | 65.884 | 9 | 1.681 |
| 2035 | 0.039 | 0.118 | 0.458 | 1.812 | 5.727 | 12.517 | 21.269 | 31.48 | 45.312 | 9 | 0.458 |
| 2036 | 0.057 | 0.179 | 0.572 | 1.54 | 3.687 | 8.527 | 17.249 | 29.838 | 46.853 | 9 | 0.572 |
| 2037 | 0.037 | 0.094 | 0.307 | 1.006 | 2.915 | 7.278 | 15.652 | 29.334 | 47.582 | 9 | 0.307 |
| 2038 | 0.018 | 0.048 | 0.149 | 0.592 | 2.108 | 5.972 | 12.981 | 23.225 | 36.45 | 9 | 0.149 |
| 2039 | 0.008 | 0.017 | 0.044 | 0.154 | 0.637 | 2.331 | 6.487 | 13.294 | 21.939 | 9 | 0.044 |
| 2040 | 0.007 | 0.013 | 0.029 | 0.079 | 0.268 | 0.845 | 2.417 | 6.487 | 14.168 | 9 | 0.029 |
| 2041 | 0.006 | 0.013 | 0.027 | 0.069 | 0.199 | 0.659 | 1.923 | 4.881 | 11.191 | 9 | 0.027 |
| 2042 | 0.001 | 0.004 | 0.014 | 0.036 | 0.103 | 0.388 | 1.386 | 4.197 | 9.963 | 9 | 0.014 |
| 2043 | 0.001 | 0.002 | 0.005 | 0.012 | 0.037 | 0.122 | 0.508 | 1.807 | 5.087 | 9 | 0.005 |
| 2044 | 0 | 0.001 | 0.003 | 0.006 | 0.011 | 0.028 | 0.077 | 0.302 | 1.2 | 9 | 0.003 |
| 2045 | 0.001 | 0.003 | 0.007 | 0.012 | 0.027 | 0.059 | 0.16 | 0.514 | 1.541 | 9 | 0.007 |
| 2046 | 0 | 0 | 0.002 | 0.007 | 0.018 | 0.047 | 0.142 | 0.502 | 1.7 | 9.75 | 0.047 |
| 2047 | 0 | 0.001 | 0.002 | 0.003 | 0.011 | 0.029 | 0.086 | 0.339 | 1.255 | 9.75 | 0.029 |
| 2048 | 0 | 0 | 0 | 0.001 | 0.003 | 0.007 | 0.021 | 0.067 | 0.285 | 9.75 | 0.007 |
| 2049 | 0 | 0.001 | 0.003 | 0.006 | 0.013 | 0.022 | 0.051 | 0.13 | 0.417 | 9.75 | 0.022 |
| 2050 | 0 | 0 | 0.001 | 0.002 | 0.006 | 0.017 | 0.038 | 0.104 | 0.369 | 9.75 | 0.017 |
| 2051 | 0 | 0 | 0.001 | 0.001 | 0.003 | 0.009 | 0.027 | 0.071 | 0.241 | 9.75 | 0.009 |
| 2052 | 0 | 0 | 0 | 0 | 0 | 0.002 | 0.007 | 0.023 | 0.08 | 9.75 | 0.002 |
| 2053 | 0 | 0 | 0.001 | 0.002 | 0.005 | 0.009 | 0.016 | 0.03 | 0.074 | 9.75 | 0.009 |
| 2054 | 0 | 0 | 0 | 0.001 | 0.002 | 0.003 | 0.008 | 0.017 | 0.044 | 9.75 | 0.003 |
| 2055 | 0 | 0 | 0 | 0 | 0 | 0.001 | 0.004 | 0.011 | 0.024 | 9.75 | 0.001 |
| 2056 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.001 | 0.005 | 9.75 | 0 |
| 2057 | 0 | 0 | 0 | 0 | 0 | 0.001 | 0.002 | 0.005 | 0.01 | 9.75 | 0.001 |
| 2058 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.002 | 0.004 | 9.75 | 0 |
| 2059 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.001 | 0.002 | 9.75 | 0 |
| 2060 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9.75 | 0 |
| Worst year | 0.23 | 0.742 | 2.096 | 5.831 | 12.864 | 24.207 | 41.205 | 60.692 | 82.14 |   | 2.096 |
| Years over limit | 0 | 0 | 0 | 0 | 0 | 4 | 6 | 8 | 9 |   | 0 |
| 30-year total | 0.817 | 2.73 | 8.88 | 25.81 | 62.809 | 127.541 | 225.696 | 363.364 | 548.35 |   | 9.017 |

**Sheet: Lift options**

| Every liftable option in the memo, Intermediate curve |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lift years that keep all 30 years inside both limits. Where none do, the figures are for the lift year with the fewest years outside. |   |   |   |   |   |   |   |
| Opening deck, ft | Lift, ft | Deck after lift, ft | Lift years that work | Lift year shown | High water: worst year | Low water: worst year | Years outside limits |
| 8.5 | 0.25 | 8.75 | none | 2032 | 37.802 | 5.119 | 15 |
| 8.5 | 0.5 | 9 | none | 2032 | 26.588 | 11.667 | 13 |
| 8.5 | 0.75 | 9.25 | none | 2033 | 17.322 | 21.962 | 12 |
| 8.5 | 1 | 9.5 | none | 2037 | 10.69 | 22.932 | 7 |
| 8.75 | 0.25 | 9 | none | 2032 | 26.588 | 11.667 | 13 |
| 8.75 | 0.5 | 9.25 | none | 2035 | 17.322 | 14.335 | 10 |
| 8.75 | 0.75 | 9.5 | none | 2039 | 10.69 | 12.816 | 3 |
| 8.75 | 1 | 9.75 | 2040-2046 | 2043 | 7.444 | 10.749 | 0 |
| 9 | 0.25 | 9.25 | none | 2035 | 17.322 | 14.335 | 10 |
| 9 | 0.5 | 9.5 | none | 2039 | 10.69 | 12.816 | 3 |
| 9 | 0.75 | 9.75 | 2040-2047 | 2046 | 6.156 | 11.667 | 0 |
| 9 | 1 | 10 | none | 2047 | 7.199 | 18.749 | 3 |
| 9.25 | 0.25 | 9.5 | none | 2039 | 10.69 | 21.962 | 6 |
| 9.25 | 0.5 | 9.75 | none | 2040 | 6.156 | 21.962 | 3 |
| 9.25 | 0.75 | 10 | none | 2051 | 7.915 | 21.962 | 4 |
| 9.25 | 1 | 10.25 | none | 2054 | 11.118 | 21.962 | 8 |
| 9.5 | 0.25 | 9.75 | none | 2040 | 6.156 | 36.049 | 8 |
| 9.5 | 0.5 | 10 | none | 2052 | 6.282 | 36.049 | 8 |
| 9.5 | 0.75 | 10.25 | none | 2055 | 6.282 | 36.049 | 9 |
| 9.5 | 1 | 10.5 | none | 2058 | 9.358 | 36.049 | 9 |
| 9.75 | 0.25 | 10 | none | 2052 | 3.112 | 54.223 | 9 |
| 9.75 | 0.5 | 10.25 | none | 2056 | 4.567 | 54.223 | 9 |
| 9.75 | 0.75 | 10.5 | none | 2058 | 4.567 | 54.223 | 9 |
| 9.75 | 1 | 10.75 | none | 2060 | 4.898 | 54.223 | 10 |
| 10 | 0.25 | 10.25 | none | 2056 | 1.965 | 75.634 | 17 |
| 10 | 0.5 | 10.5 | none | 2058 | 2.234 | 75.634 | 17 |
| 10 | 0.75 | 10.75 | none | 2060 | 2.234 | 75.634 | 18 |
| 10 | 1 | 11 | none | 2060 | 2.234 | 75.634 | 18 |
| 10.25 | 0.25 | 10.5 | none | 2058 | 0.997 | 99.483 | 25 |
| 10.25 | 0.5 | 10.75 | none | 2060 | 0.997 | 99.483 | 26 |
| 10.25 | 0.75 | 11 | none | 2060 | 0.997 | 99.483 | 26 |
| 10.25 | 1 | 11.25 | none | 2060 | 0.997 | 99.483 | 26 |
| 10.5 | 0.25 | 10.75 | none | 2060 | 0.424 | 126.489 | 28 |
| 10.5 | 0.5 | 11 | none | 2060 | 0.424 | 126.489 | 28 |
| 10.5 | 0.75 | 11.25 | none | 2060 | 0.424 | 126.489 | 28 |
| 10.5 | 1 | 11.5 | none | 2060 | 0.424 | 126.489 | 28 |
| The 2040 lift year rests on one figure of 15.97 against a limit of 16 (9.75 ft, low water, 2042). Treat 2043 as the practical start. |   |   |   |   |   |   |   |

**Sheet: Check against log**

| Model against the closure log, existing wharf (deck 7.90 ft, 95 ft bridge) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Log: TIDE-H and TIDE-L entries. Observed water: Fort Merrow highs and lows carried to the wharf and tested against the closure rules. Expected: tides of that year with average weather. |   |   |   |   |   |   |
| Year | High water: log | High water: observed water | High water: expected | Low water: log | Low water: observed water | Low water: expected |
| 2008 | 4 | 5 | 3.06 | 2 | 2 | 4.77 |
| 2009 | 0 | 0 | 2.04 | 5 | 4 | 3.82 |
| 2010 | 5 | 5 | 5.7 | 3 | 2 | 7.06 |
| 2011 | 6 | 6 | 8.88 | 13 | 14 | 10.17 |
| 2012 | 6 | 6 | 7.65 | 16 | 17 | 9.32 |
| 2013 | 4 | 4 | 4.46 | 8 | 9 | 7.76 |
| 2014 | 7 | 8 | 8.12 | 7 | 8 | 9.21 |
| 2015 | 12 | 14 | 12.26 | 8 | 8 | 11.02 |
| 2016 | 15 | 16 | 11.22 | 6 | 5 | 11.13 |
| 2017 | 4 | 4 | 6.62 | 3 | 3 | 8.05 |
| 2018 | 13 | 12 | 7.32 | 7 | 6 | 7.05 |
| 2019 | 18 | 18 | 9.75 | 3 | 3 | 5.14 |
| 2020 | 13 | 15 | 11.27 | 10 | 9 | 5.57 |
| 2021 | 4 | 4 | 7.1 | 6 | 5 | 3.31 |
| 2022 | 7 | 6 | 6.05 | 7 | 6 | 1.76 |
| 2023 | 2 | 2 | 6.68 | 3 | 4 | 1.3 |
| 2024 | 13 | 12 | 11.6 | 1 | 1 | 1.75 |
| 2025 | 8 | 10 | 9.74 | 0 | 1 | 1.45 |
| Total | 141 | 147 | 139.52 | 108 | 107 | 109.64 |
| 2015-2020 average | 12.5 | 13.1667 | 9.74 | 6.1667 | 5.6667 | 7.9933 |
| 2021-2025 average | 6.8 | 6.8 | 8.234 | 3.4 | 3.4 | 1.914 |

**Sheet: Notes**

- Notes
- "Expected" is the average number of closures for that year's tides over the weather seen in 1996-2025. An actual year can be well above or below it. The report gives the spread.
- Closure rules, service hours, bridge, ferry and sea level curves are those of DBM-03 Rev 2. The bridge is 100.0 ft along its deck, so it can rise 11.91 ft at 12.0% grade. It closes to vehicles when still water is below deck minus 15.76 ft.
- The numbers in the yearly tables are output of the Python model supplied with this workbook (closures\_by\_fixed\_deck.csv) to three decimals. They show to one decimal; shading and counts use the full value, so 8.0 can be over a limit of 8.
- The Recommended column picks from the fixed-deck columns by year, using the yellow cells on the Summary sheet. A different bridge, ferry, trigger or sea level curve needs a rerun of the Python model.
- Costs are from DBM-03 section 6, in 2026 dollars: \$85,000 per 0.25 ft of deck at first construction, \$640,000 for lift seats, \$1,350,000 at the lift.

## Merrows\_Wharf\_tide\_model\_report.docx

[Open the file](output/Merrows_Wharf_tide_model_report.docx) · Word document, 358 KB

Prepared for the Fore Reach Ferry District by Strandberg Marine Assurance, Portland. April 2026. Project 25-118.

**A deck fixed at 9.25 ft does not hold up. We recommend opening at 9.00 ft, with seats that allow a lift, and raising the deck 0.75 ft effective 1 January 2046.**

The Board set two limits for every year through 2060: no more than 8 closures expected from high tides, and no more than 16 from low tides, when the bridge is too steep for trucks. At 9.25 ft fixed, 13 of the 30 years go over one limit or the other. Low tides do it in 2032 to 2034, with up to 22 closures a year. High tides do it every year from 2051 to 2060, with up to 17.

No other fixed height on the list works either. The sea is expected to rise about 1.4 ft between opening and 2060, so a deck low enough for trucks in 2033 is too low for the high tides of the 2050s.

(picture)

Closures expected each year. Dashed lines are the Board limits. The step in 2046 is the lift.

**Why have closures at the old wharf fallen?** The drop is real: from about 19 a year in 2015-2020 to about 10 in 2021-2025. It comes from the moon, not from the sea settling down. Tides grow and shrink over a cycle of 18.6 years. They were near their largest in 2015 and their smallest in 2024, and that alone explains a drop of nearly half. The cycle has now turned, and tides will be largest again around 2034, three years after the wharf opens. The 9.25 ft figure was worked out from the small-tide years.

**Is the lift worth paying for?** Yes, if the Board keeps its limits. Only decks that can be lifted meet them.

|                                 | **9.25 ft fixed** | **9.00 ft, lifted 0.75 ft in 2046**                |
|---------------------------------|-------------------|----------------------------------------------------|
| Worst year, high tide (limit 8) | 17                | 6                                                  |
| Worst year, low tide (limit 16) | 22                | 12                                                 |
| Years over a limit, out of 30   | 13                | 0                                                  |
| Added cost, 2026 dollars        | \-                | \$555,000 at construction, \$1,350,000 at the lift |

The \$1.35 million is not committed now. If the Board would rather not pay for a lift, the alternative is to raise its limits to about 18 high-tide and 22 low-tide closures a year and build 9.25 ft fixed. A bridge about 6 ft longer might also avoid the lift. It is not among the designers' options and has no price yet, so William should look at it before 15 May (section 5).

**How sure are we?** Very sure that 9.25 ft fixed fails. The recommended deck meets the limits if the sea follows the curve the District adopted, or stays within 0.1 ft of it. If the sea rises faster, up to 0.3 ft above the curve, the same deck can be lifted 1.00 ft instead of 0.75. On the High curve, no option meets the limits.

**What we need from the Board**

1.  Approve 9.00 ft with lift seats before the bridge seat drawings go out on 15 May.

2.  Plan to order the lift by 1 January 2044. It takes 24 months.

3.  Check measured sea level at the end of 2034. If it is following the High curve, the lift is needed about 2037, not 2046.

#### 1. What the model tests

The rest of this report is for the designers. Criteria are those of DBM-03 Rev 2. For a deck at elevation D, ft NAVD88:

- **High water** closes the bridge when still water reaches D - 0.50.

- **Low water** closes it to vehicles when still water is below D - 15.76. The memo measures the bridge along its deck, so a 100.0 ft bridge at 12.0% rises 100 x sin(atan 0.12) = 11.91 ft, not 12.0 ft. The ferry deck adds 3.85 ft. For the existing wharf the level is -7.27 ft.

- Each high or low water counts once if it falls between 05:45 and 22:30 local clock time. Fort Merrow times are standard time all year, so summer times are moved forward one hour.

"Expected" means the average for that year's tides over the range of weather in the 30-year record. It is the quantity the Board limits.

#### 2. Why the quick pass came out low

We reran the March spreadsheet as William described it and got the same answer: 7.6 low-water closures in 2031 and 6.0 high-water closures in 2060. Two things move it.

| **9.25 ft fixed, Intermediate curve**                                  | **Worst low-water year** | **Worst high-water year** |
|------------------------------------------------------------------------|--------------------------|---------------------------|
| Quick pass: 2021-2025 waters moved up the curve                        | 7.6 (2031)               | 6.0 (2060)                |
| With the full tide cycle and 30 years of weather, still at Fort Merrow | 10.8 (2033)              | 8.5 (2060)                |
| **With levels carried to the wharf**                                   | **22.0 (2033)**          | **17.3 (2059)**           |

**The tide cycle.** Average tide range at Fort Merrow was 9.67 ft in 2015 and 8.94 ft in 2024. It is predicted to reach 9.71 ft in 2034 and again in 2053. The years 2021-2025 are the bottom of the cycle.

**The wharf is not Fort Merrow.** Tides at the berth are 4.6% larger. In the logger record high waters average 0.25 ft higher than at Fort Merrow and low waters 0.15 ft lower. Closures are rare events at the edge of the tide, so a few tenths of a foot roughly doubles the count.

(picture)

Figure 1. Tide range and closures. Holding sea level still, the tide cycle alone lowers expected closures at the existing wharf by 47% between 2015-2020 and 2021-2025. The log fell 45%.

#### 3. How the model is built

Each step uses only the files supplied. All fitted values are recomputed on every run.

1.  **Tide.** The 24 Fort Merrow constituents give every high and low water from 1996 to 2060, with the standard corrections for the 18.6-year cycle. Predicted times match the 42,348 in the record to 4.4 minutes (standard deviation).

2.  **Sea level.** The adopted curve counts from mean sea level in 2000. The station datum is the 1983-2001 mean. Comparing the 30-year record with the curve puts the 2000 level 0.094 ft above that datum. The record follows the Intermediate curve closely: the difference between them shows no trend from 1996 to 2025.

3.  **Weather.** What is left after tide and sea level are removed is storm surge, set-down and similar. Its standard deviation is 0.36 ft, about twice as large in winter as in summer, with no dependence on the size of the tide.

4.  **Fort Merrow to the wharf.** Fitted to 277 high and low waters in the 2025 logger record, with a scatter of 0.05 ft:

*wharf level = -0.173 + sea level + 1.046 x tide + 1.037 x weather (ft NAVD88)*

5.  **Counting.** For each future high or low water, the model finds the weather needed to reach the trigger and how often that has happened within 30 days of that date. The chances are added over the year. There is no random simulation in the yearly numbers, so a rerun gives the same answer.

**One correction to note.** The logger is unvented, so it weighs the air as well as the water. Its downloaded level column assumes a constant 1013.25 hPa. Pressure at the Pilots Station ran from 988 to 1036 hPa while the logger was in, which is up to 0.8 ft of error. We took the measured air pressure out, after moving the weather file from UTC to EST. This cut the scatter of the fit from 0.21 to 0.05 ft. There is no sign that the pipe moved or the clock slipped.

#### 4. How it does against the closure log

(picture)

Figure 2. Closures at the existing wharf, 2008-2025. The band is the range that 8 years in 10 should fall in, given that year's tides. 30 of the 36 logged counts are inside it.

| **Existing wharf, 2008-2025**                                              | **High water** | **Low water** |
|----------------------------------------------------------------------------|----------------|---------------|
| Closures logged                                                            | 141            | 108           |
| Observed Fort Merrow waters carried to the wharf, tested against the rules | 147            | 107           |
| Model, expected                                                            | 140            | 110           |
| Model, using only 1996-2007 weather and sea level                          | 140            | 111           |

The last row is the fairest test of the forecast, because those years end before the log begins. The wharf transfer is the one part that still comes from 2025.

- **Staff board.** The 130 levels agents wrote in the log average 0.02 ft below the model, with a scatter of 0.07 ft. They span 2008 to 2025 and all seasons. This is the best evidence that ten weeks of autumn logger record can be used all year.

- **Event by event.** 236 of the 249 logged closures are reproduced. One of the other 13 is 13 January 2024, when the gauge was down. The remaining 12 were within 0.1 ft of the trigger.

- **Missing entries.** The model has 18 closures the log does not. Most are marginal, but on 7 November and 5 December 2025 the water was at 8.5 and 9.0 ft, a foot or more over the 7.40 ft trigger. Terminal Operations should look into those two days.

#### 5. Results for the options

| **Deck, ft NAVD88**           | **Worst high-water year** | **Years over 8** | **Worst low-water year** | **Years over 16** | **First cost against 9.25 fixed** |
|-------------------------------|---------------------------|------------------|--------------------------|-------------------|-----------------------------------|
| 8.75 fixed                    | 37.8                      | 15               | 5.1                      | 0                 | -\$170,000                        |
| 9.00 fixed                    | 26.6                      | 13               | 11.7                     | 0                 | -\$85,000                         |
| 9.25 fixed                    | 17.3                      | 10               | 22.0                     | 3                 | 0                                 |
| 9.50 fixed                    | 10.7                      | 3                | 36.0                     | 8                 | +\$85,000                         |
| 9.75 fixed                    | 6.2                       | 0                | 54.2                     | 9                 | +\$170,000                        |
| 10.00 fixed                   | 3.1                       | 0                | 75.6                     | 17                | +\$255,000                        |
| 8.75, lifted 1.00 in 2046     | 7.4                       | 0                | 9.8                      | 0                 | +\$470,000                        |
| **9.00, lifted 0.75 in 2046** | **6.2**                   | **0**            | **11.7**                 | **0**             | **+\$555,000**                    |

Intermediate curve. The lift itself is a further \$1,350,000. Costs are 2026 dollars from DBM-03. The workbook has every year, every elevation from 8.50 to 10.50, all 36 lift combinations and the High curve.

**Only two options in the memo stay inside both limits: 9.00 ft lifted 0.75, and 8.75 ft lifted 1.00.** Both end at 9.75 ft. The second saves \$85,000 but runs at 7.4 high-water closures against a limit of 8 before the lift, and it uses all the lift there is. The first leaves 0.25 ft in hand if the sea rises faster.

**When to lift.** After the lift, 9.75 ft is too high for trucks until about 2043. Before it, 9.00 ft is too low for high tides from 2047 (8.5 closures). So the lift must take effect between 2043 and 2047. We chose 2046. It delays the spending and the extra low-water closures, it allows one more year of measurements before ordering than 2045 would, and it can slip a year and still meet the limits. The order is due by 1 January 2044.

**A longer bridge may do the same job.** This is outside the memo's options, but the model shows it. With a bridge of 106 ft or more, a 9.75 ft fixed deck stays inside both limits with no lift (worst years 6.2 high, 12.9 low). At 105 ft it fails. It would be cheaper than the recommended option if the added length costs less than about \$1.7 million. We have no price or design check for it, so we do not recommend it yet. It is worth asking before the bridge seat drawings go out on 15 May.

#### 6. How sure we are

**That 9.25 ft fixed fails: very sure.** In 400 reruns with the weather years and logger weeks redrawn at random, its worst years stayed between 16 and 18 high-water and between 20 and 24 low-water closures. If sea level ran anywhere from 0.6 ft below the curve to 0.6 ft above it, still no fixed deck on the list would pass.

**That 9.00 ft lifted 0.75 in 2046 passes on the Intermediate curve: sure.** It passed in all 400 reruns. Worst years were 5.7 to 6.7 high-water and 10.5 to 12.8 low-water (90% range).

**The real uncertainty is sea level.** The model puts no odds on the curves. This is how far the sea could sit from the Intermediate curve, for the whole 30 years, before the plan has to change:

| **Sea level against the Intermediate curve** | **Opening at 9.00 ft**                              | **Lift years that work** |
|----------------------------------------------|-----------------------------------------------------|--------------------------|
| 0.2 ft below                                 | Over the low-water limit in five years (worst 19.6) | \-                       |
| 0.1 ft below                                 | Lift 0.75 ft                                        | 2043 to 2050             |
| On the curve                                 | Lift 0.75 ft                                        | 2043 to 2047             |
| 0.1 ft above                                 | Lift 0.75 or 1.00 ft                                | 2043 to 2046             |
| 0.2 ft above                                 | Lift 1.00 ft                                        | 2043 to 2046             |
| 0.3 ft above                                 | Lift 1.00 ft                                        | 2040 to 2042             |

So the height of the lift should be settled when it is ordered, not now. The seats should keep the full 1.00 ft of travel.

**Any one year will differ from its expected number.** In 2033, with 11.7 low-water closures expected, 8 years in 10 would fall between 5 and 21, and about one in four would pass 16. In 2060, with 6.2 high-water closures expected, the range is 3 to 9. A single bad year does not mean the model or the deck is wrong.

#### 7. If the sea follows the High curve

No option in the memo meets the limits on the High curve. The recommended deck would be over the high-water limit in 27 of 30 years, starting at 9.0 closures in 2033 and reaching about 46 in 2045 and 153 in 2060. Lifting the full 1.00 ft in 2037 would bring it back inside from 2037 through 2045, but not after. That lift would have to be ordered by 1 January 2035, which is why we ask for a sea level check at the end of 2034.

So far the record favors the Intermediate curve. Fort Merrow averaged 0.20 ft below the High curve over 2021-2025, and 0.05 ft below the Intermediate. By 2034 the curves are about 0.5 ft apart, so five-year averages from the gauge will tell them apart easily.

#### 8. Switchgear floor: 1% still-water levels

| **Still water at the wharf, ft NAVD88**                        | **2031**     | **2060**     |
|----------------------------------------------------------------|--------------|--------------|
| **1% chance of being reached in the year, Intermediate curve** | **10.8**     | **12.2**     |
| 90% range                                                      | 10.1 to 11.7 | 11.5 to 13.1 |
| High curve, for information                                    | 11.2         | 14.5         |

These are the average of two methods. One combines each year's tides with the storm record (10.5 and 12.0 ft). The other fits the 30 yearly maximum levels, brought to a common sea level (11.0 and 12.4 ft). High waters at any hour count, not only those in service hours.

**The biggest storm is missing from the Fort Merrow file.** The gauge flooded on 13 January 2024. We put that peak back using Roy Welch's surveyed stain line in the ticket office, 10.0 ft NAVD88. That equals about 14.8 ft MLLW at Fort Merrow, higher than anything the gauge recorded. Leaving it out would give 10.5 and 11.9 ft.

**For the designers.** Thirty years is a short record for a 1-in-100 level, hence the wide range, and some choices of storm threshold give values up to 0.7 ft higher. The figures include no waves, wave setup or freeboard. They are 1.8 ft above the opening deck in 2031 and 2.5 ft above the lifted deck in 2060, so the switchgear floor cannot sit at deck level. With sea level held at its 2031 value, the first method gives a level about 0.3 ft higher at the peak of the tide cycle in 2034.

#### 9. What we assumed, and what would change the answer

- Weather in 2031-2060 is like 1996-2025. No change in storms is assumed.

- A rise in sea level lifts high and low waters equally, and does not change the tide itself. Dredging or shoreline work at the berth would call for a new logger record.

- Clock changes continue as now. If daylight saving ended and clocks stayed on standard time, the recommended deck would still pass (6.3 high, 10.2 low).

- The ferry deck is 3.85 ft above the water, the loaded MV Cheverus. A new ferry with a lower deck makes low-water closures more frequent. One 0.1 ft lower has the same effect at low water as raising the deck 0.1 ft. Rerun the model when the ferry is chosen.

- The 123 high and low waters missing from the Fort Merrow file are left out. The 13 January 2024 peak is used only in section 8.

- The period ends in 2060. On the Intermediate curve the lifted deck would go over 8 high-water closures from 2064, and the memo allows no second lift.

**The model.** The zip file runs with one command. Deck, lift, bridge, ferry, trigger, hours and sea level table are in settings.toml, and the readme is one page.

#### Appendix. The recommended deck year by year

| **Year** | **Deck, ft** | **High water, Intermediate** | **Low water, Intermediate** | **High water, High curve** | **Low water, High curve** | **9.25 fixed: high water** | **9.25 fixed: low water** |
|----------|--------------|------------------------------|-----------------------------|----------------------------|---------------------------|----------------------------|---------------------------|
| 2031     | 9.00         | 0.5                          | 7.5                         | 1.6                        | 1.4                       | 0.2                        | 15.8                      |
| 2032     | 9.00         | 1.0                          | 9.1                         | 4.7                        | 2.1                       | 0.5                        | 19.6                      |
| 2033     | 9.00         | 2.3                          | 11.7                        | 9.0                        | 2.1                       | 1.0                        | 22.0                      |
| 2034     | 9.00         | 2.7                          | 11.3                        | 9.7                        | 1.7                       | 1.2                        | 20.2                      |
| 2035     | 9.00         | 1.2                          | 7.0                         | 5.9                        | 0.5                       | 0.5                        | 14.3                      |
| 2036     | 9.00         | 1.4                          | 5.2                         | 8.3                        | 0.6                       | 0.6                        | 11.6                      |
| 2037     | 9.00         | 2.5                          | 5.0                         | 16.3                       | 0.3                       | 1.0                        | 11.6                      |
| 2038     | 9.00         | 3.2                          | 4.8                         | 16.6                       | 0.1                       | 1.4                        | 11.0                      |
| 2039     | 9.00         | 1.8                          | 2.2                         | 11.1                       | 0.0                       | 0.8                        | 6.1                       |
| 2040     | 9.00         | 1.1                          | 1.0                         | 10.2                       | 0.0                       | 0.5                        | 2.7                       |
| 2041     | 9.00         | 2.2                          | 1.0                         | 22.5                       | 0.0                       | 0.9                        | 2.9                       |
| 2042     | 9.00         | 3.7                          | 1.0                         | 27.1                       | 0.0                       | 1.6                        | 3.1                       |
| 2043     | 9.00         | 3.2                          | 0.5                         | 23.0                       | 0.0                       | 1.4                        | 1.8                       |
| 2044     | 9.00         | 1.5                          | 0.1                         | 25.0                       | 0.0                       | 0.7                        | 0.4                       |
| 2045     | 9.00         | 3.3                          | 0.3                         | 45.5                       | 0.0                       | 1.4                        | 1.0                       |
| 2046     | 9.75         | 0.6                          | 9.7                         | 19.5                       | 0.0                       | 3.5                        | 1.4                       |
| 2047     | 9.75         | 0.9                          | 9.8                         | 20.9                       | 0.0                       | 4.7                        | 1.5                       |
| 2048     | 9.75         | 0.6                          | 6.4                         | 19.0                       | 0.0                       | 2.9                        | 0.5                       |
| 2049     | 9.75         | 0.8                          | 7.1                         | 38.0                       | 0.0                       | 3.8                        | 0.9                       |
| 2050     | 9.75         | 1.4                          | 7.9                         | 47.8                       | 0.0                       | 7.9                        | 1.2                       |
| 2051     | 9.75         | 3.1                          | 9.7                         | 55.7                       | 0.0                       | 11.1                       | 1.3                       |
| 2052     | 9.75         | 2.5                          | 7.1                         | 58.5                       | 0.0                       | 8.2                        | 0.8                       |
| 2053     | 9.75         | 2.2                          | 6.2                         | 82.6                       | 0.0                       | 8.6                        | 0.7                       |
| 2054     | 9.75         | 2.2                          | 3.5                         | 88.8                       | 0.0                       | 10.5                       | 0.5                       |
| 2055     | 9.75         | 4.6                          | 3.8                         | 97.6                       | 0.0                       | 16.4                       | 0.3                       |
| 2056     | 9.75         | 4.5                          | 2.7                         | 108.1                      | 0.0                       | 12.8                       | 0.2                       |
| 2057     | 9.75         | 3.4                          | 1.3                         | 131.2                      | 0.0                       | 11.6                       | 0.1                       |
| 2058     | 9.75         | 2.0                          | 0.6                         | 129.8                      | 0.0                       | 8.8                        | 0.1                       |
| 2059     | 9.75         | 4.9                          | 0.5                         | 135.6                      | 0.0                       | 17.3                       | 0.1                       |
| 2060     | 9.75         | 6.2                          | 0.4                         | 153.2                      | 0.0                       | 16.9                       | 0.0                       |

Expected closures. The 9.25 ft columns are for the Intermediate curve. Limits are 8 high-water and 16 low-water. They apply to the Intermediate curve.
