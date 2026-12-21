# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WV26\_Data\_Check.xlsx

[Open the file](output/WV26_Data_Check.xlsx) · Excel workbook, 58 KB

**Sheet: Changes**

| WV26 data check: what was changed and held out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: WV26\_Vectors\_2026-07-13.csv, 24 vectors. Result: WV26\_Vectors\_Checked.csv. Numbers here are live links to the other sheets. |   |   |   |   |   |   |   |   |   |   |   |
| Seven vectors corrected for four wrong antenna heights. One vector, V17, held out. The other 16 are unchanged. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Changes and reasons |   |   |   |   |   |   |   |   |   |   |   |
| No. | Vectors | Action | Setup | HI in processing (m) | HI checked (m) | Change in HI (m) | Error came from | Reason |   |   |   |
| 1 | V04, V05 | Corrected | JKCB, session 188B | 1.4865 | 1.4393 | -0.0472 | Abstract | Slant was entered as the vertical height. The log slants average 1.4865 m, and the abstract shows 1.4865 m as the ARP height too, so R and V were never applied. |   |   |   |
| 2 | V08, V09 | Corrected | CTCA, session 189A | 1.6553 | 1.5653 | -0.09 | Processing entry | Digits transposed. The log and the abstract both give 1.5653 m; 1.6553 m was keyed in. |   |   |   |
| 3 | V10, V11 | Corrected | SRMC, session 189B | 1.4541 | 1.5044 | 0.0503 | Field log, carried into abstract | "Before" slants (about 1.458 m) are 0.100 m short of the "after" slants (1.558 m); limit is 0.003 m. The foot check was 5.11 ft (1.5575 m) both times and agrees with "after". I rejected the "before" set. The abstract had averaged the two. |   |   |   |
| 4 | V20 | Corrected | SRCB, session 191A | 1.5715 | 1.5664 | -0.0051 | Abstract | Slant digit slip. The six log slants average 1.6127 m; the abstract shows 1.6177 m. At 5 mm this is too small for the loops to confirm, so it rests on the log. |   |   |   |
| 5 | V17 | HELD OUT, Use = N | SRMC-LUKE, session 190B | n/a | n/a | none | Not explained by the logs | Misses in N and E by two to four times the limit in both loops that use it (L12, L13). Both loops' other vectors close without it. Ambiguities were not fixed: Float, ratio 1.4, RMS 0.031 m. Heights at both ends match the logs, and V16 from the same SRMC setup closes (L01). The SRMC log notes a new … |   |   |   |
| 2. Old and new values (m) |   |   |   |   |   |   |   |   |   |   |   |
| Vector |   |   | As received |   |   |   | As delivered |   |   |   |   |
| Vector | Line | Use | dX | dY | dZ | Slope dist. | dX | dY | dZ | Slope dist. | Change in dU (mm) |
| V04 | JKCB-CTCB | Y | 2914.56 | -1250.87 | -88.0372 | 3172.86 | 2914.57 | -1250.83 | -88.0633 | 3172.86 | -47.2 |
| V05 | JKCB-JKNO | Y | 890.871 | 2477.06 | 4021.04 | 4806.06 | 890.886 | 2477.1 | 4021.01 | 4806.06 | -47.2 |
| V08 | WTNK-CTCA | Y | 5980.36 | -2034.35 | 464.797 | 6333.99 | 5980.34 | -2034.42 | 464.847 | 6333.98 | 90 |
| V09 | CTNO-CTCA | Y | 942.821 | 2482.68 | 4043.2 | 4837.36 | 942.792 | 2482.61 | 4043.25 | 4837.36 | 90 |
| V10 | CTMC-SRMC | Y | 3047.16 | -1198.14 | 65.5296 | 3274.91 | 3047.18 | -1198.11 | 65.5019 | 3274.91 | -50.3 |
| V11 | SRMC-SRCB | Y | 942.536 | 2447.39 | 3993.9 | 4778 | 942.52 | 2447.35 | 3993.92 | 4778 | 50.3 |
| V20 | JKCB-SRCB | Y | 5943.47 | -2456.83 | -50.5356 | 6431.44 | 5943.47 | -2456.83 | -50.5328 | 6431.44 | 5.1 |
| V17 | SRMC-LUKE | N | 3433.23 | 4207.9 | 7910.95 | 9595.66 | 3433.23 | 4207.9 | 7910.95 | 9595.66 | 0 |
| HI\_From and HI\_To are updated in the CSV to the checked heights above. Sigmas, correlations, header lines and all other fields are as received. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Results |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | Number | Within limits, as received | Within limits, corrected | Note |   |   |   |   |   |
| Antenna heights |   |   | 32 | 28 | 32 | Heights in processing against the logs. The abstract is wrong at three setups and right at CTCA 189A. |   |   |   |   |   |
| Repeated lines |   |   | 3 | 2 | 3 | CTNO-CTCA missed in U before correction. |   |   |   |   |   |
| Loops without V17 (L01-L11) |   |   | 11 | 4 | 11 | All close once the heights are right. |   |   |   |   |   |
| Loops with V17 (L12-L13) |   |   | 2 | 0 | 0 | Both miss in N and E before and after. |   |   |   |   |   |
| 4. For follow-up (nothing changed for these) |   |   |   |   |   |   |   |   |   |   |   |
| • SRMC 189B: ask J. Rice to confirm the "before" slants were misread by 0.1 m. The height rests on the "after" set and the two foot checks. L01 supports it: its U misclosure drops from 47 mm to 4 mm. |   |   |   |   |   |   |   |   |   |   |   |
| • The abstract still needs fixing at JKCB 188B, SRMC 189B and SRCB 191A. I did not edit it. |   |   |   |   |   |   |   |   |   |   |   |
| • Without V17 the network stays connected. SRMC keeps V10, V11 and V16; LUKE keeps V14, V18 and V22. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Heights**

| Antenna height check: 32 setups |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HI = sqrt(S² − R²) − V, S = mean of the slant sets marked 1 in "Set used". Blue = read from the logs, the crew's abstract or the vector file. Black = formula. Meters. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Differences are the other height minus the checked height. Under 0.001 m is rounding. Red = outside a limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Setup (logs) |   |   |   |   |   | Slants read (logs) |   |   |   |   |   |   |   | Set used (1/0) |   |
| Key | Session | Station | Antenna | Type | Setup | Before 1 | Before 2 | Before 3 | Check (ft) | After 1 | After 2 | After 3 | Check (ft) | Before | After |
| 188A-JKMC | 188A | JKMC | A-11 | GP-34 | Tripod | 1.624 | 1.624 | 1.624 | 5.33 | 1.624 | 1.624 | 1.625 | 5.33 | 1 | 1 |
| 188A-CTMC | 188A | CTMC | A-12 | GP-34 | Tripod | 1.626 | 1.626 | 1.625 | 5.34 | 1.625 | 1.627 | 1.627 | 5.33 | 1 | 1 |
| 188A-JKCB | 188A | JKCB | A-07 | CR-38 | Tripod | 1.648 | 1.648 | 1.648 | 5.41 | 1.648 | 1.647 | 1.648 | 5.41 | 1 | 1 |
| 188A-CTCB | 188A | CTCB | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 188B-JKCB | 188B | JKCB | A-07 | CR-38 | Tripod | 1.486 | 1.487 | 1.486 | 4.88 | 1.486 | 1.488 | 1.486 | 4.88 | 1 | 1 |
| 188B-CTCB | 188B | CTCB | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 188B-JKNO | 188B | JKNO | A-11 | GP-34 | Tripod | 1.628 | 1.629 | 1.629 | 5.34 | 1.627 | 1.628 | 1.627 | 5.34 | 1 | 1 |
| 188B-CTNO | 188B | CTNO | A-12 | GP-34 | Tripod | 1.618 | 1.619 | 1.618 | 5.31 | 1.619 | 1.62 | 1.62 | 5.32 | 1 | 1 |
| 189A-JKNO | 189A | JKNO | A-11 | GP-34 | Tripod | 1.547 | 1.547 | 1.548 | 5.08 | 1.547 | 1.548 | 1.548 | 5.08 | 1 | 1 |
| 189A-WTNK | 189A | WTNK | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 189A-CTCA | 189A | CTCA | A-12 | GP-34 | Tripod | 1.617 | 1.619 | 1.618 | 5.31 | 1.619 | 1.619 | 1.619 | 5.31 | 1 | 1 |
| 189A-CTNO | 189A | CTNO | A-07 | CR-38 | Tripod | 1.617 | 1.618 | 1.618 | 5.3 | 1.618 | 1.616 | 1.616 | 5.31 | 1 | 1 |
| 189B-CTMC | 189B | CTMC | A-07 | CR-38 | Tripod | 1.565 | 1.564 | 1.564 | 5.13 | 1.564 | 1.564 | 1.565 | 5.13 | 1 | 1 |
| 189B-CTCB | 189B | CTCB | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 189B-SRMC | 189B | SRMC | A-11 | GP-34 | Tripod | 1.459 | 1.458 | 1.457 | 5.11 | 1.558 | 1.557 | 1.559 | 5.11 | 0 | 1 |
| 189B-SRCB | 189B | SRCB | A-12 | GP-34 | Tripod | 1.521 | 1.521 | 1.521 | 4.99 | 1.523 | 1.521 | 1.52 | 4.99 | 1 | 1 |
| 190A-CTCB | 190A | CTCB | A-07 | CR-38 | Tripod | 1.501 | 1.503 | 1.501 | 4.93 | 1.502 | 1.502 | 1.503 | 4.92 | 1 | 1 |
| 190A-SRCB | 190A | SRCB | A-12 | GP-34 | Tripod | 1.426 | 1.428 | 1.426 | 4.69 | 1.426 | 1.427 | 1.426 | 4.68 | 1 | 1 |
| 190A-LUKE | 190A | LUKE | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 190A-CTNO | 190A | CTNO | A-11 | GP-34 | Tripod | 1.587 | 1.587 | 1.585 | 5.2 | 1.587 | 1.587 | 1.586 | 5.21 | 1 | 1 |
| 190B-JKMC | 190B | JKMC | A-11 | GP-34 | Tripod | 1.463 | 1.461 | 1.462 | 4.79 | 1.462 | 1.462 | 1.462 | 4.79 | 1 | 1 |
| 190B-SRMC | 190B | SRMC | A-12 | GP-34 | Tripod | 1.593 | 1.592 | 1.593 | 5.23 | 1.593 | 1.593 | 1.591 | 5.22 | 1 | 1 |
| 190B-LUKE | 190B | LUKE | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 190B-JKNO | 190B | JKNO | A-07 | CR-38 | Tripod | 1.631 | 1.63 | 1.63 | 5.35 | 1.63 | 1.63 | 1.63 | 5.35 | 1 | 1 |
| 191A-WTNK | 191A | WTNK | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 191A-JKCB | 191A | JKCB | A-11 | GP-34 | Tripod | 1.642 | 1.642 | 1.642 | 5.38 | 1.641 | 1.642 | 1.641 | 5.38 | 1 | 1 |
| 191A-SRCB | 191A | SRCB | A-07 | CR-38 | Tripod | 1.612 | 1.613 | 1.614 | 5.29 | 1.612 | 1.612 | 1.613 | 5.29 | 1 | 1 |
| 191A-SRCA | 191A | SRCA | A-12 | GP-34 | Tripod | 1.611 | 1.611 | 1.61 | 5.28 | 1.612 | 1.61 | 1.612 | 5.29 | 1 | 1 |
| 191B-CTNO | 191B | CTNO | A-11 | GP-34 | Tripod | 1.526 | 1.526 | 1.527 | 5.01 | 1.526 | 1.526 | 1.526 | 5.01 | 1 | 1 |
| 191B-LUKE | 191B | LUKE | A-07 | CR-38 | Tripod | 1.434 | 1.434 | 1.434 | 4.71 | 1.434 | 1.434 | 1.434 | 4.7 | 1 | 1 |
| 191B-CTCA | 191B | CTCA | A-13 | GP-34 | Pole |   |   |   |   |   |   |   |   |   |   |
| 191B-SRCA | 191B | SRCA | A-12 | GP-34 | Tripod | 1.603 | 1.603 | 1.604 | 5.26 | 1.604 | 1.603 | 1.605 | 5.26 | 1 | 1 |

… (more columns in the original file)

**Sheet: Vectors**

| Vectors: as received, height correction, and as delivered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Height correction at each end = checked HI − HI in processing (zero if under 0.001 m). A mark sits below the ARP by HI, so:  new vector = old vector + (From correction × Up at From) − (To correction × Up at To). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "As delivered" is what is in WV26\_Vectors\_Checked.csv. Slope distance is recomputed only where a component changed. Blue = from WV26\_Vectors\_2026-07-13.csv. Yellow = changed or held out. Meters. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vector |   |   |   | As received |   |   |   |   |   |   |   | Checked HI |   | Correction to HI |   |
| Vector | Session | From | To | dX | dY | dZ | Slope dist. | Solution | Ratio | HI From | HI To | From | To | From | To |
| V01 | 188A | JKMC | CTMC | 3029.92 | -1270.86 | -46.7187 | 3285.98 | Fixed | 15.1 | 1.571 | 1.5728 | 1.571 | 1.5728 | 0 | 0 |
| V02 | 188A | JKMC | JKCB | 1076.14 | 2435.21 | 4063.23 | 4857.8 | Fixed | 15.5 | 1.571 | 1.6018 | 1.571 | 1.6018 | 0 | 0 |
| V03 | 188A | CTMC | CTCB | 960.795 | 2455.24 | 4021.9 | 4809.05 | Fixed | 7 | 1.5728 | 2 | 1.5728 | 2 | 0 | 0 |
| V04 | 188B | JKCB | CTCB | 2914.56 | -1250.87 | -88.0372 | 3172.86 | Fixed | 9.3 | 1.4865 | 2 | 1.4393 | 2 | -0.0472 | 0 |
| V05 | 188B | JKCB | JKNO | 890.871 | 2477.06 | 4021.04 | 4806.06 | Fixed | 15.3 | 1.4865 | 1.5748 | 1.4393 | 1.5748 | -0.0472 | 0 |
| V06 | 188B | CTCB | CTNO | 1115.01 | 2405.67 | 4037.39 | 4830.22 | Fixed | 12.3 | 2 | 1.5658 | 2 | 1.5658 | 0 | 0 |
| V07 | 189A | JKNO | WTNK | -1898.85 | 3194.77 | 3506.72 | 5109.72 | Fixed | 33.5 | 1.4939 | 2 | 1.4939 | 2 | 0 | 0 |
| V08 | 189A | WTNK | CTCA | 5980.36 | -2034.35 | 464.797 | 6333.99 | Fixed | 28.7 | 2 | 1.6553 | 2 | 1.5653 | 0 | -0.09 |
| V09 | 189A | CTNO | CTCA | 942.821 | 2482.68 | 4043.2 | 4837.36 | Fixed | 17.8 | 1.571 | 1.6553 | 1.571 | 1.5653 | 0 | -0.09 |
| V10 | 189B | CTMC | SRMC | 3047.16 | -1198.14 | 65.5296 | 3274.91 | Fixed | 18.2 | 1.5177 | 1.4541 | 1.5178 | 1.5044 | 0 | 0.0503 |
| V11 | 189B | SRMC | SRCB | 942.536 | 2447.39 | 3993.9 | 4778 | Fixed | 9 | 1.4541 | 1.4674 | 1.5044 | 1.4674 | 0.0503 | 0 |
| V12 | 189B | CTMC | CTCB | 960.796 | 2455.25 | 4021.89 | 4809.05 | Fixed | 32.9 | 1.5177 | 2 | 1.5178 | 2 | 0 | 0 |
| V13 | 190A | CTCB | SRCB | 3028.9 | -1206 | 37.5368 | 3260.38 | Fixed | 22.4 | 1.4549 | 1.3721 | 1.4549 | 1.3721 | 0 | 0 |
| V14 | 190A | SRCB | LUKE | 2490.65 | 1760.62 | 3917.06 | 4964.52 | Fixed | 13.8 | 1.3721 | 2 | 1.3721 | 2 | 0 | 0 |
| V15 | 190A | CTNO | CTCB | -1115.02 | -2405.67 | -4037.4 | 4830.23 | Fixed | 36 | 1.5331 | 1.4549 | 1.5331 | 1.4549 | 0 | 0 |
| V16 | 190B | JKMC | SRMC | 6077.09 | -2468.97 | 18.7857 | 6559.51 | Fixed | 13.6 | 1.4078 | 1.5391 | 1.4078 | 1.5391 | 0 | 0 |
| V17 | 190B | SRMC | LUKE | 3433.23 | 4207.9 | 7910.95 | 9595.66 | Float | 1.4 | 1.5391 | 2 | 1.5391 | 2 | 0 | 0 |
| V18 | 190B | JKNO | LUKE | 7543.24 | -3173.3 | -154.487 | 8185 | Fixed | 22.5 | 1.5841 | 2 | 1.5841 | 2 | 0 | 0 |
| V19 | 191A | WTNK | JKCB | 1007.96 | -5671.85 | -7527.73 | 9479.06 | Fixed | 27.4 | 2 | 1.5886 | 2 | 1.5886 | 0 | 0 |
| V20 | 191A | JKCB | SRCB | 5943.47 | -2456.83 | -50.5356 | 6431.44 | Fixed | 33.4 | 1.5886 | 1.5715 | 1.5886 | 1.5664 | 0 | -0.0051 |
| V21 | 191A | WTNK | SRCA | 9078.79 | -3259.71 | 509.132 | 9659.67 | Fixed | 8.5 | 2 | 1.5577 | 2 | 1.5577 | 0 | 0 |
| V22 | 191B | CTNO | LUKE | 4404.55 | -1851.05 | -82.8083 | 4778.41 | Fixed | 19.9 | 1.4724 | 1.3864 | 1.4724 | 1.3864 | 0 | 0 |
| V23 | 191B | CTNO | CTCA | 942.788 | 2482.6 | 4043.25 | 4837.36 | Fixed | 11.4 | 1.4724 | 2 | 1.4724 | 2 | 0 | 0 |
| V24 | 191B | CTCA | SRCA | 3098.46 | -1225.29 | 44.282 | 3332.23 | Fixed | 34.6 | 2 | 1.5504 | 2 | 1.5504 | 0 | 0 |

… (more columns in the original file)

**Sheet: Repeats**

| Repeated lines |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference = second vector − first vector, with the second reversed where it was run the other way (sign −1). Rotated to N/E/U at the From station of the first vector. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits: 20 mm in N or E, 30 mm in U. None of the three involves V17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First | Second | Line | Sign of second | Version | ΔX (m) | ΔY (m) | ΔZ (m) | N (mm) | E (mm) | U (mm) | Total (mm) | ppm of line | Result | Comment |
| V03 | V12 | CTMC-CTCB | 1 | As received | 0.001 | 0.0085 | -0.0107 | -4.3835 | -2.3209 | -12.7726 | 13.7018 | 2.8492 | OK | No height problem on either. |
| V03 | V12 | CTMC-CTCB | 1 | Corrected | 0.001 | 0.0085 | -0.0107 | -4.3835 | -2.3209 | -12.7726 | 13.7018 | 2.8492 | OK |   |
| V06 | V15 | CTCB-CTNO | -1 | As received | 0.0063 | 0.0039 | 0.0039 | 6.5696 | 4.3338 | -2.858 | 8.3732 | 1.7335 | OK | No height problem on either. V15 was run CTNO to CTCB. |
| V06 | V15 | CTCB-CTNO | -1 | Corrected | 0.0063 | 0.0039 | 0.0039 | 6.5696 | 4.3338 | -2.858 | 8.3732 | 1.7335 | OK |   |
| V09 | V23 | CTNO-CTCA | 1 | As received | -0.033 | -0.0735 | 0.0509 | -2.0903 | -2.4406 | 95.2457 | 95.2998 | 19.7008 | MISS | V09 carries the 0.090 m keying error at CTCA in 189A. |
| V09 | V23 | CTNO-CTCA | 1 | Corrected | -0.0044 | -0.0042 | 0.0011 | -2.1572 | -2.4633 | 5.243 | 6.1814 | 1.2779 | OK |   |

**Sheet: Loops**

| Loop closures before and after correction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Misclosure = sum of signed legs (Loop legs sheet), rotated to N/E/U at the start station. Total = 3D misclosure. ppm = total / loop length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits: 20 mm in N or E, 30 mm in U, up to 6 vectors, at least two sessions. With the three repeats, these loops cover every independent closure in the network, and every vector is in at least one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop |   |   |   |   |   | As received (mm) |   |   |   |   |   | Corrected (mm) |   |   |   |
| Loop | Route | Vectors | No. of vectors | No. of sessions | Length (km) | N | E | U | Total | ppm | Result | N | E | U | Total |
| L01 | JKMC-CTMC-SRMC-JKMC | V01, V10, V16 | 3 | 3 | 13.1204 | -0.5471 | 5.904 | 46.5263 | 46.9026 | 3.5748 | MISS | -0.5112 | 5.8532 | -3.7602 | 6.9757 |
| L02 | JKMC-CTMC-CTCB-JKCB-JKMC | V01, V03, V04, V02 | 4 | 2 | 16.1257 | 5.0668 | 0.8573 | -43.3897 | 43.6929 | 2.7095 | MISS | 5.1299 | 0.9145 | 3.8455 | 6.4761 |
| L03 | CTMC-CTCB-SRCB-SRMC-CTMC | V12, V13, V11, V10 | 4 | 2 | 16.1223 | 2.3917 | 0.4238 | -10.6907 | 10.9631 | 0.68 | OK | 2.3917 | 0.4238 | -10.6907 | 10.9631 |
| L04 | JKCB-CTCB-SRCB-JKCB | V04, V13, V20 | 3 | 3 | 12.8647 | 7.0516 | 1.7773 | 53.1093 | 53.6049 | 4.1668 | MISS | 7.0172 | 1.7079 | 0.8134 | 7.2677 |
| L05 | JKCB-JKNO-WTNK-JKCB | V05, V07, V19 | 3 | 3 | 19.3948 | 5.5664 | -3.7092 | 34.3409 | 34.9863 | 1.8039 | MISS | 5.5393 | -3.7659 | -12.8943 | 14.5303 |
| L06 | JKCB-CTCB-CTNO-LUKE-JKNO-JKCB | V04, V06, V22, V18, V05 | 5 | 3 | 25.7726 | -1.5947 | -2.6383 | 2.5897 | 4.0262 | 0.1562 | OK | -1.5947 | -2.6383 | 2.5897 | 4.0262 |
| L07 | CTCB-CTNO-LUKE-SRCB-CTCB | V15, V22, V14, V13 | 4 | 2 | 17.8335 | -2.5446 | 2.3606 | -13.365 | 13.8083 | 0.7743 | OK | -2.5446 | 2.3606 | -13.365 | 13.8083 |
| L08 | JKNO-WTNK-CTCA-CTNO-LUKE-JKNO | V07, V08, V09, V22, V18 | 5 | 3 | 29.2445 | -0.4644 | -0.564 | 0.8811 | 1.1446 | 0.0391 | OK | -0.4644 | -0.564 | 0.8811 | 1.1446 |
| L09 | WTNK-CTCA-SRCA-WTNK | V08, V24, V21 | 3 | 3 | 19.3259 | -2.0998 | 5.5201 | -92.6357 | 92.8238 | 4.8031 | MISS | -2.0927 | 5.6327 | -2.633 | 6.5605 |
| L10 | JKNO-WTNK-CTCA-CTNO-LUKE-JKNO | V07, V08, V23, V22, V18 | 5 | 3 | 29.2445 | 1.6279 | 1.8251 | -94.3658 | 94.3975 | 3.2279 | MISS | 1.6938 | 1.8958 | -4.3632 | 5.0498 |
| L11 | JKMC-JKCB-JKNO-LUKE-SRCB-SRMC-JKMC | V02, V05, V18, V14, V11, V16 | 6 | 5 | 34.1509 | -6.3678 | 8.4529 | 78.9064 | 79.6129 | 2.3312 | MISS | -6.395 | 8.3449 | -18.6152 | 21.379 |
| L12 | SRMC-SRCB-LUKE-SRMC | V11, V14, V17 | 3 | 3 | 19.3382 | 47.2287 | -74.8985 | -59.478 | 106.668 | 5.5159 | MISS | 47.1926 | -74.8994 | -9.1915 | 89.003 |
| L13 | JKMC-JKCB-JKNO-LUKE-SRMC-JKMC | V02, V05, V18, V17, V16 | 5 | 3 | 34.004 | 40.8097 | -66.5387 | 19.5052 | 80.4568 | 2.3661 | MISS | 40.7466 | -66.5959 | -27.73 | 82.8508 |
| Vector use in loops |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vectors in at least one loop |   |   | 24 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fewest sessions in any loop |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Most vectors in any loop |   |   | 6 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loop legs**

| Loop legs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each loop runs head to tail from its start station. Sign −1 = vector used against its From-To direction. Sums and misclosures are on the Loops sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg |   |   |   |   |   |   |   | As received (m), signed |   |   |   | Corrected (m), signed |   |   |   |
| Loop | Leg | Vector | Session | Sign | Leg from | Leg to | Joins previous? | dX | dY | dZ | Length | dX | dY | dZ | Length |
| L01 | 1 | V01 | 188A | 1 | JKMC | CTMC | Yes | 3029.92 | -1270.86 | -46.7187 | 3285.98 | 3029.92 | -1270.86 | -46.7187 | 3285.98 |
| L01 | 2 | V10 | 189B | 1 | CTMC | SRMC | Yes | 3047.16 | -1198.14 | 65.5296 | 3274.91 | 3047.18 | -1198.11 | 65.5019 | 3274.91 |
| L01 | 3 | V16 | 190B | -1 | SRMC | JKMC | Yes | -6077.09 | 2468.97 | -18.7857 | 6559.51 | -6077.09 | 2468.97 | -18.7857 | 6559.51 |
| L02 | 1 | V01 | 188A | 1 | JKMC | CTMC | Yes | 3029.92 | -1270.86 | -46.7187 | 3285.98 | 3029.92 | -1270.86 | -46.7187 | 3285.98 |
| L02 | 2 | V03 | 188A | 1 | CTMC | CTCB | Yes | 960.795 | 2455.24 | 4021.9 | 4809.05 | 960.795 | 2455.24 | 4021.9 | 4809.05 |
| L02 | 3 | V04 | 188B | -1 | CTCB | JKCB | Yes | -2914.56 | 1250.87 | 88.0372 | 3172.86 | -2914.57 | 1250.83 | 88.0633 | 3172.86 |
| L02 | 4 | V02 | 188A | -1 | JKCB | JKMC | Yes | -1076.14 | -2435.21 | -4063.23 | 4857.8 | -1076.14 | -2435.21 | -4063.23 | 4857.8 |
| L03 | 1 | V12 | 189B | 1 | CTMC | CTCB | Yes | 960.796 | 2455.25 | 4021.89 | 4809.05 | 960.796 | 2455.25 | 4021.89 | 4809.05 |
| L03 | 2 | V13 | 190A | 1 | CTCB | SRCB | Yes | 3028.9 | -1206 | 37.5368 | 3260.38 | 3028.9 | -1206 | 37.5368 | 3260.38 |
| L03 | 3 | V11 | 189B | -1 | SRCB | SRMC | Yes | -942.536 | -2447.39 | -3993.9 | 4778 | -942.52 | -2447.35 | -3993.92 | 4778 |
| L03 | 4 | V10 | 189B | -1 | SRMC | CTMC | Yes | -3047.16 | 1198.14 | -65.5296 | 3274.91 | -3047.18 | 1198.11 | -65.5019 | 3274.91 |
| L04 | 1 | V04 | 188B | 1 | JKCB | CTCB | Yes | 2914.56 | -1250.87 | -88.0372 | 3172.86 | 2914.57 | -1250.83 | -88.0633 | 3172.86 |
| L04 | 2 | V13 | 190A | 1 | CTCB | SRCB | Yes | 3028.9 | -1206 | 37.5368 | 3260.38 | 3028.9 | -1206 | 37.5368 | 3260.38 |
| L04 | 3 | V20 | 191A | -1 | SRCB | JKCB | Yes | -5943.47 | 2456.83 | 50.5356 | 6431.44 | -5943.47 | 2456.83 | 50.5328 | 6431.44 |
| L05 | 1 | V05 | 188B | 1 | JKCB | JKNO | Yes | 890.871 | 2477.06 | 4021.04 | 4806.06 | 890.886 | 2477.1 | 4021.01 | 4806.06 |
| L05 | 2 | V07 | 189A | 1 | JKNO | WTNK | Yes | -1898.85 | 3194.77 | 3506.72 | 5109.72 | -1898.85 | 3194.77 | 3506.72 | 5109.72 |
| L05 | 3 | V19 | 191A | 1 | WTNK | JKCB | Yes | 1007.96 | -5671.85 | -7527.73 | 9479.06 | 1007.96 | -5671.85 | -7527.73 | 9479.06 |
| L06 | 1 | V04 | 188B | 1 | JKCB | CTCB | Yes | 2914.56 | -1250.87 | -88.0372 | 3172.86 | 2914.57 | -1250.83 | -88.0633 | 3172.86 |
| L06 | 2 | V06 | 188B | 1 | CTCB | CTNO | Yes | 1115.01 | 2405.67 | 4037.39 | 4830.22 | 1115.01 | 2405.67 | 4037.39 | 4830.22 |
| L06 | 3 | V22 | 191B | 1 | CTNO | LUKE | Yes | 4404.55 | -1851.05 | -82.8083 | 4778.41 | 4404.55 | -1851.05 | -82.8083 | 4778.41 |
| L06 | 4 | V18 | 190B | -1 | LUKE | JKNO | Yes | -7543.24 | 3173.3 | 154.487 | 8185 | -7543.24 | 3173.3 | 154.487 | 8185 |
| L06 | 5 | V05 | 188B | -1 | JKNO | JKCB | Yes | -890.871 | -2477.06 | -4021.04 | 4806.06 | -890.886 | -2477.1 | -4021.01 | 4806.06 |
| L07 | 1 | V15 | 190A | -1 | CTCB | CTNO | Yes | 1115.02 | 2405.67 | 4037.4 | 4830.23 | 1115.02 | 2405.67 | 4037.4 | 4830.23 |
| L07 | 2 | V22 | 191B | 1 | CTNO | LUKE | Yes | 4404.55 | -1851.05 | -82.8083 | 4778.41 | 4404.55 | -1851.05 | -82.8083 | 4778.41 |
| L07 | 3 | V14 | 190A | -1 | LUKE | SRCB | Yes | -2490.65 | -1760.62 | -3917.06 | 4964.52 | -2490.65 | -1760.62 | -3917.06 | 4964.52 |
| L07 | 4 | V13 | 190A | -1 | SRCB | CTCB | Yes | -3028.9 | 1206 | -37.5368 | 3260.38 | -3028.9 | 1206 | -37.5368 | 3260.38 |
| L08 | 1 | V07 | 189A | 1 | JKNO | WTNK | Yes | -1898.85 | 3194.77 | 3506.72 | 5109.72 | -1898.85 | 3194.77 | 3506.72 | 5109.72 |
| L08 | 2 | V08 | 189A | 1 | WTNK | CTCA | Yes | 5980.36 | -2034.35 | 464.797 | 6333.99 | 5980.34 | -2034.42 | 464.847 | 6333.98 |
| L08 | 3 | V09 | 189A | -1 | CTCA | CTNO | Yes | -942.821 | -2482.68 | -4043.2 | 4837.36 | -942.792 | -2482.61 | -4043.25 | 4837.36 |
| L08 | 4 | V22 | 191B | 1 | CTNO | LUKE | Yes | 4404.55 | -1851.05 | -82.8083 | 4778.41 | 4404.55 | -1851.05 | -82.8083 | 4778.41 |
| L08 | 5 | V18 | 190B | -1 | LUKE | JKNO | Yes | -7543.24 | 3173.3 | 154.487 | 8185 | -7543.24 | 3173.3 | 154.487 | 8185 |
| L09 | 1 | V08 | 189A | 1 | WTNK | CTCA | Yes | 5980.36 | -2034.35 | 464.797 | 6333.99 | 5980.34 | -2034.42 | 464.847 | 6333.98 |
| L09 | 2 | V24 | 191B | 1 | CTCA | SRCA | Yes | 3098.46 | -1225.29 | 44.282 | 3332.23 | 3098.46 | -1225.29 | 44.282 | 3332.23 |
| L09 | 3 | V21 | 191A | -1 | SRCA | WTNK | Yes | -9078.79 | 3259.71 | -509.132 | 9659.67 | -9078.79 | 3259.71 | -509.132 | 9659.67 |
| L10 | 1 | V07 | 189A | 1 | JKNO | WTNK | Yes | -1898.85 | 3194.77 | 3506.72 | 5109.72 | -1898.85 | 3194.77 | 3506.72 | 5109.72 |
| L10 | 2 | V08 | 189A | 1 | WTNK | CTCA | Yes | 5980.36 | -2034.35 | 464.797 | 6333.99 | 5980.34 | -2034.42 | 464.847 | 6333.98 |
| L10 | 3 | V23 | 191B | -1 | CTCA | CTNO | Yes | -942.788 | -2482.6 | -4043.25 | 4837.36 | -942.788 | -2482.6 | -4043.25 | 4837.36 |
| L10 | 4 | V22 | 191B | 1 | CTNO | LUKE | Yes | 4404.55 | -1851.05 | -82.8083 | 4778.41 | 4404.55 | -1851.05 | -82.8083 | 4778.41 |
| L10 | 5 | V18 | 190B | -1 | LUKE | JKNO | Yes | -7543.24 | 3173.3 | 154.487 | 8185 | -7543.24 | 3173.3 | 154.487 | 8185 |
| L11 | 1 | V02 | 188A | 1 | JKMC | JKCB | Yes | 1076.14 | 2435.21 | 4063.23 | 4857.8 | 1076.14 | 2435.21 | 4063.23 | 4857.8 |
| L11 | 2 | V05 | 188B | 1 | JKCB | JKNO | Yes | 890.871 | 2477.06 | 4021.04 | 4806.06 | 890.886 | 2477.1 | 4021.01 | 4806.06 |
| L11 | 3 | V18 | 190B | 1 | JKNO | LUKE | Yes | 7543.24 | -3173.3 | -154.487 | 8185 | 7543.24 | -3173.3 | -154.487 | 8185 |
| L11 | 4 | V14 | 190A | -1 | LUKE | SRCB | Yes | -2490.65 | -1760.62 | -3917.06 | 4964.52 | -2490.65 | -1760.62 | -3917.06 | 4964.52 |
| L11 | 5 | V11 | 189B | -1 | SRCB | SRMC | Yes | -942.536 | -2447.39 | -3993.9 | 4778 | -942.52 | -2447.35 | -3993.92 | 4778 |
| L11 | 6 | V16 | 190B | -1 | SRMC | JKMC | Yes | -6077.09 | 2468.97 | -18.7857 | 6559.51 | -6077.09 | 2468.97 | -18.7857 | 6559.51 |
| L12 | 1 | V11 | 189B | 1 | SRMC | SRCB | Yes | 942.536 | 2447.39 | 3993.9 | 4778 | 942.52 | 2447.35 | 3993.92 | 4778 |
| L12 | 2 | V14 | 190A | 1 | SRCB | LUKE | Yes | 2490.65 | 1760.62 | 3917.06 | 4964.52 | 2490.65 | 1760.62 | 3917.06 | 4964.52 |
| L12 | 3 | V17 | 190B | -1 | LUKE | SRMC | Yes | -3433.23 | -4207.9 | -7910.95 | 9595.66 | -3433.23 | -4207.9 | -7910.95 | 9595.66 |
| L13 | 1 | V02 | 188A | 1 | JKMC | JKCB | Yes | 1076.14 | 2435.21 | 4063.23 | 4857.8 | 1076.14 | 2435.21 | 4063.23 | 4857.8 |
| L13 | 2 | V05 | 188B | 1 | JKCB | JKNO | Yes | 890.871 | 2477.06 | 4021.04 | 4806.06 | 890.886 | 2477.1 | 4021.01 | 4806.06 |
| L13 | 3 | V18 | 190B | 1 | JKNO | LUKE | Yes | 7543.24 | -3173.3 | -154.487 | 8185 | 7543.24 | -3173.3 | -154.487 | 8185 |
| L13 | 4 | V17 | 190B | -1 | LUKE | SRMC | Yes | -3433.23 | -4207.9 | -7910.95 | 9595.66 | -3433.23 | -4207.9 | -7910.95 | 9595.66 |
| L13 | 5 | V16 | 190B | -1 | SRMC | JKMC | Yes | -6077.09 | 2468.97 | -18.7857 | 6559.51 | -6077.09 | 2468.97 | -18.7857 | 6559.51 |

**Sheet: Reference**

| Reference values |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Antenna constants and limits: Observation Plan sections 5 and 6. Positions: WV26\_Stations.csv (approximate, GRS80), used only for the N/E/U rotation and the vertical direction. |   |   |   |   |   |   |   |   |   |   |   |
| Blue = typed in from the source files. Black = formula. |   |   |   |   |   |   |   |   |   |   |   |
| Antenna type | R (m) | V (m) |   | Limit or constant | Value (m) |   |   |   |   |   |   |
| GP-34 | 0.1698 | 0.0443 |   | Slants within one set of three | 0.003 |   |   |   |   |   |   |
| CR-38 | 0.19 | 0.035 |   | Mean slant before vs. after | 0.003 |   |   |   |   |   |   |
|   |   |   |   | Mean slant vs. check in feet | 0.005 |   |   |   |   |   |   |
|   |   |   |   | Repeat or loop, N or E | 0.02 |   |   |   |   |   |   |
|   |   |   |   | Repeat or loop, U | 0.03 |   |   |   |   |   |   |
|   |   |   |   | Height difference treated as rounding, under | 0.001 |   |   |   |   |   |   |
|   |   |   |   | Meters per foot | 0.3048 |   |   |   |   |   |   |
|   |   |   |   | Fixed-height pole, mark to ARP | 2 |   |   |   |   |   |   |
| Station | Lat (deg N) | Lon (deg E) | Ell. ht (m) | N axis: X | N axis: Y | N axis: Z | E axis: X | E axis: Y | Up axis: X | Up axis: Y | Up axis: Z |
| JKMC | 33.4658 | -112.479 | 291.3 | 0.2108 | 0.5095 | 0.8342 | 0.924 | -0.3823 | -0.319 | -0.7708 | 0.5514 |
| CTMC | 33.4654 | -112.444 | 279.6 | 0.2105 | 0.5097 | 0.8342 | 0.9243 | -0.3818 | -0.3185 | -0.771 | 0.5514 |
| SRMC | 33.4661 | -112.409 | 269.9 | 0.2102 | 0.5098 | 0.8342 | 0.9245 | -0.3812 | -0.318 | -0.7712 | 0.5514 |
| JKCB | 33.5096 | -112.478 | 313.4 | 0.2111 | 0.5101 | 0.8338 | 0.924 | -0.3823 | -0.3188 | -0.7704 | 0.5521 |
| CTCB | 33.5087 | -112.444 | 300.2 | 0.2108 | 0.5102 | 0.8338 | 0.9243 | -0.3818 | -0.3183 | -0.7706 | 0.5521 |
| SRCB | 33.5092 | -112.409 | 286.9 | 0.2105 | 0.5104 | 0.8338 | 0.9245 | -0.3812 | -0.3179 | -0.7708 | 0.5521 |
| JKNO | 33.5529 | -112.48 | 342.7 | 0.2113 | 0.5107 | 0.8334 | 0.924 | -0.3824 | -0.3186 | -0.7701 | 0.5527 |
| CTNO | 33.5523 | -112.443 | 322.1 | 0.211 | 0.5108 | 0.8334 | 0.9243 | -0.3818 | -0.3182 | -0.7703 | 0.5527 |
| LUKE | 33.5515 | -112.392 | 302.5 | 0.2105 | 0.511 | 0.8334 | 0.9246 | -0.3809 | -0.3175 | -0.7706 | 0.5527 |
| WTNK | 33.5904 | -112.512 | 427.9 | 0.2118 | 0.5111 | 0.833 | 0.9238 | -0.3829 | -0.3189 | -0.7695 | 0.5533 |
| CTCA | 33.5959 | -112.444 | 346.4 | 0.2113 | 0.5114 | 0.833 | 0.9243 | -0.3818 | -0.318 | -0.7699 | 0.5533 |
| SRCA | 33.5964 | -112.408 | 329.7 | 0.2109 | 0.5116 | 0.833 | 0.9245 | -0.3812 | -0.3175 | -0.7701 | 0.5533 |

## WV26\_Vectors\_Checked.csv

[Open the file](output/WV26_Vectors_Checked.csv) · CSV table, 4 KB

| # Project WV26 West Valley subsidence campaign |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Independent vectors only | 3 per session. Processed by T. Dixon 07/13/2026 | IGS rapid orbits |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # dX dY dZ = To minus From | mark to mark | earth-centered earth-fixed | meters |   |   |   |   |   |   |   |   |   |   |   |   |
| # HI = vertical height | mark to antenna reference point (ARP) | as entered in processing |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vector | Session | From | To | dX\_m | dY\_m | dZ\_m | SlopeDist\_m | SigX\_m | SigY\_m | SigZ\_m | CorXY | CorXZ | CorYZ | Solution | Ratio |
| V01 | 188A | JKMC | CTMC | 3029.9212 | -1270.8624 | -46.7187 | 3285.9848 | 0.0025 | 0.0039 | 0.0032 | 0.452 | -0.356 | -0.556 | Fixed | 15.1 |
| V02 | 188A | JKMC | JKCB | 1076.1443 | 2435.2076 | 4063.2346 | 4857.7977 | 0.0029 | 0.0045 | 0.0037 | 0.443 | -0.353 | -0.555 | Fixed | 15.5 |
| V03 | 188A | CTMC | CTCB | 960.7949 | 2455.2382 | 4021.8964 | 4809.0511 | 0.0028 | 0.0043 | 0.0036 | 0.443 | -0.353 | -0.555 | Fixed | 7.0 |
| V04 | 188B | JKCB | CTCB | 2914.5711 | -1250.8311 | -88.0633 | 3172.8628 | 0.0024 | 0.0038 | 0.0032 | 0.452 | -0.357 | -0.556 | Fixed | 9.3 |
| V05 | 188B | JKCB | JKNO | 890.8862 | 2477.0966 | 4021.0091 | 4806.0587 | 0.0027 | 0.0042 | 0.0035 | 0.443 | -0.353 | -0.555 | Fixed | 15.3 |
| V06 | 188B | CTCB | CTNO | 1115.0098 | 2405.6698 | 4037.3940 | 4830.2220 | 0.0027 | 0.0041 | 0.0034 | 0.442 | -0.353 | -0.555 | Fixed | 12.3 |
| V07 | 189A | JKNO | WTNK | -1898.8471 | 3194.7674 | 3506.7205 | 5109.7209 | 0.0025 | 0.0038 | 0.0032 | 0.441 | -0.353 | -0.556 | Fixed | 33.5 |
| V08 | 189A | WTNK | CTCA | 5980.3364 | -2034.4185 | 464.8470 | 6333.9849 | 0.0033 | 0.0051 | 0.0042 | 0.436 | -0.352 | -0.556 | Fixed | 28.7 |
| V09 | 189A | CTNO | CTCA | 942.7919 | 2482.6057 | 4043.2459 | 4837.3572 | 0.0027 | 0.0042 | 0.0035 | 0.442 | -0.353 | -0.556 | Fixed | 17.8 |
| V10 | 189B | CTMC | SRMC | 3047.1755 | -1198.1057 | 65.5019 | 3274.9086 | 0.0022 | 0.0034 | 0.0028 | 0.451 | -0.356 | -0.556 | Fixed | 18.2 |
| V11 | 189B | SRMC | SRCB | 942.5201 | 2447.3474 | 3993.9245 | 4778.0002 | 0.0026 | 0.0040 | 0.0033 | 0.442 | -0.353 | -0.555 | Fixed | 9.0 |
| V12 | 189B | CTMC | CTCB | 960.7959 | 2455.2467 | 4021.8857 | 4809.0467 | 0.0029 | 0.0045 | 0.0037 | 0.443 | -0.353 | -0.555 | Fixed | 32.9 |
| V13 | 190A | CTCB | SRCB | 3028.9040 | -1205.9957 | 37.5368 | 3260.3825 | 0.0021 | 0.0032 | 0.0027 | 0.451 | -0.356 | -0.556 | Fixed | 22.4 |
| V14 | 190A | SRCB | LUKE | 2490.6513 | 1760.6152 | 3917.0623 | 4964.5228 | 0.0029 | 0.0045 | 0.0038 | 0.441 | -0.352 | -0.555 | Fixed | 13.8 |
| V15 | 190A | CTNO | CTCB | -1115.0161 | -2405.6737 | -4037.3979 | 4830.2286 | 0.0026 | 0.0041 | 0.0034 | 0.442 | -0.353 | -0.556 | Fixed | 36.0 |
| V16 | 190B | JKMC | SRMC | 6077.0902 | -2468.9685 | 18.7857 | 6559.5109 | 0.0033 | 0.0050 | 0.0042 | 0.436 | -0.351 | -0.555 | Fixed | 13.6 |
| V17 | 190B | SRMC | LUKE | 3433.2278 | 4207.9029 | 7910.9525 | 9595.6589 | 0.0320 | 0.0486 | 0.0404 | 0.426 | -0.347 | -0.555 | Float | 1.4 |
| V18 | 190B | JKNO | LUKE | 7543.2434 | -3173.3022 | -154.4868 | 8185.0006 | 0.0036 | 0.0055 | 0.0046 | 0.430 | -0.349 | -0.555 | Fixed | 22.5 |
| V19 | 191A | WTNK | JKCB | 1007.9627 | -5671.8498 | -7527.7321 | 9479.0622 | 0.0035 | 0.0054 | 0.0045 | 0.427 | -0.348 | -0.555 | Fixed | 27.4 |
| V20 | 191A | JKCB | SRCB | 5943.4723 | -2456.8291 | -50.5328 | 6431.4404 | 0.0030 | 0.0046 | 0.0038 | 0.436 | -0.351 | -0.555 | Fixed | 33.4 |
| V21 | 191A | WTNK | SRCA | 9078.7865 | -3259.7105 | 509.1322 | 9659.6735 | 0.0040 | 0.0060 | 0.0050 | 0.426 | -0.348 | -0.555 | Fixed | 8.5 |
| V22 | 191B | CTNO | LUKE | 4404.5451 | -1851.0461 | -82.8083 | 4778.4146 | 0.0026 | 0.0039 | 0.0033 | 0.442 | -0.353 | -0.556 | Fixed | 19.9 |
| V23 | 191B | CTNO | CTCA | 942.7875 | 2482.6015 | 4043.2470 | 4837.3551 | 0.0026 | 0.0041 | 0.0034 | 0.442 | -0.353 | -0.556 | Fixed | 11.4 |
| V24 | 191B | CTCA | SRCA | 3098.4557 | -1225.2932 | 44.2820 | 3332.2263 | 0.0023 | 0.0036 | 0.0030 | 0.450 | -0.356 | -0.556 | Fixed | 34.6 |

… (more columns in the original file)
