# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECR-26-047\_LPH-220\_optical\_budget\_and\_cost.xlsx

[Open the file](output/ECR-26-047_LPH-220_optical_budget_and_cost.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| LPH-220 optics cost-down, ECR-26-047 |   |   |   |   |
|---|---|---|---|---|
| Optical budget, cost and time. All results are live formulas. Blue text is a typed input from the source files; black is calculated. |   |   |   |   |
| Result | Now | With change | Saving | Note |
| Material, \$ per head | 2301.15 | 2004.59 | 296.56 |   |
| Labor, \$ per head | 207.14 | 199.7 | 7.44 |   |
| Total, \$ per head | 2508.29 | 2204.29 | 304 |   |
| Annual, \$ (240 heads, 2027) | 601990 | 529030 | 72960 |   |
| Cure waiting, h per head | 63.6062 | 2 | 61.6062 | August travelers, weekends included |
| Bench start to finish, h per head | 70.0479 | 8.3217 | 61.7262 | Average. See Time |
| Check | Target | Result | Meets? | Note |
| Saving, \$ per head, at least | 250 | 304 | Yes |   |
| Cure waiting, h per head, less than | 4 | 2 | Yes |   |
| Optical efficiency, worst case, at least | 0.75 | 0.8305 | Yes | 653 to 670 nm, 0 to 6 deg |
| Laser at target, 30.0 mW module, at least, mW | 26 | 28.723 | Yes |   |
| Spec rows met, of 13 | 13 | 13 | Yes | Partly calculated. No combined head has been tested yet |
| Cheapest combination that passes | M1 W1 F1 | M1 W1 F1 | Yes | Of 64 combinations on Options |
| One time | Value |   |   |   |
| One-time cost, \$ | 3530 |   |   |   |
| Payback, weeks at the 2027 rate | 2.5159 |   |   |   |
| First-year net, \$ (2027) | 69430 |   |   |   |
| Committed before first articles pass, \$ | 13192 |   |   |   |
| Old mirrors run out | 2026-11-17 |   |   |   |
| Old windows and filters run out | 2026-12-11 |   |   |   |
| Assumptions |   |   |   |   |
| Prices are for one quarter of 60 heads at a time: 120 mirrors, 120 windows, 60 filters. |   |   |   |   |
| "Now" material is the FY2026 standard cost on BOM Rev F. "Now" times are the average of all 24 August heads, including those that cured over a weekend. |   |   |   |   |
| Mirror and window values at 660 nm stand for the whole 653 to 670 nm range. Both coatings are broadband. |   |   |   |   |
| Combined results add or multiply one-at-a-time measurements. The three first-article heads will measure them directly. |   |   |   |   |
| First-article test labor is not priced because no hours are on file. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change the yellow cells to try another mirror, window or filter. Every sheet follows. |   |   |   |   |   |   |
| Parts chosen |   |   |   |   |   |   |
| Mirror | M1 |   |   |   |   |   |
| Window | W1 |   |   |   |   |   |
| Filter | F1 |   |   |   |   |   |
| Bonding: oven-cured epoxy on mirrors, UV adhesive on windows and filter. Fixed in this workbook. |   |   |   |   |   |   |
| Volume and rates |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |
| Heads, 2027 forecast | 240 | BOM file, Stock and forecast |   |   |   |   |
| Heads per release (one quarter) | 60 | B. Salazar, 09/15: one quarter at a time |   |   |   |   |
| Mirrors per head | 2 | 220-0000 Rev F |   |   |   |   |
| Windows per head | 2 | 220-0000 Rev F |   |   |   |   |
| Filters per head | 1 | 220-0000 Rev F |   |   |   |   |
| Mirrors per release | 120 |   |   |   |   |   |
| Windows per release | 120 |   |   |   |   |   |
| Filters per release | 60 |   |   |   |   |   |
| Burdened labor, \$ per hour | 62 | BOM file, optics cell FY2026 |   |   |   |   |
| Epoxy on mirrors, g per head | 1.6 | Trials, Bonding |   |   |   |   |
| Epoxy on windows and filter, g per head | 2.4 | Trials, Bonding |   |   |   |   |
| UV adhesive on windows and filter, mL per head | 0.6 | Trials, Bonding |   |   |   |   |
| Mirror prices, \$ each. Stateline SPO-26-3317 |   |   |   |   |   |   |
| Option | 25 | 50 | 100 | 250 | At release qty | Note |
| M0 | 104 | 99.5 | 96 | 91 | 96 | Zerodur, protected silver. Ref. line |
| M1 | 52 | 46.75 | 41.5 | 37.6 | 41.5 | N-BK7, protected silver |
| M2 | 35.9 | 31.4 | 27.8 | 25.1 | 27.8 | N-BK7, protected aluminum |
| M3 | 86 | 75.5 | 68 | 61.2 | 68 | N-BK7, dielectric 660 nm |
| Window prices, \$ each. Stateline SPO-26-3317 |   |   |   |   |   |   |
| Option | 25 | 50 | 100 | 250 | At release qty | Note |
| W0 | 95.5 | 91 | 88 | 84 | 88 | UV fused silica, BBAR. Ref. line |
| W1 | 44.8 | 39.9 | 36.2 | 32.75 | 36.2 | N-BK7, BBAR. \$350 setup, first order |
| W2 | 14.6 | 12.9 | 11.25 | 9.8 | 11.25 | Borosilicate float, uncoated |
| W3 | 61 | 54.4 | 49.5 | 45 | 49.5 | N-BK7, V-coat 660. \$350 setup, first order |
| Filter prices, \$ each. Harmony Q10482 |   |   |   |   |   |   |
| Option | 1 | 10 | 50 | 100 | At release qty | Note |
| F1 | 92 | 84 | 78 | 74 | 78 | HTF-660-30-25, stock, 30 nm wide |
| F2 | 86 | 78.5 | 71 | 67 | 71 | HTF-660-10-25, stock, 10 nm wide |
| F3 |   | 182 | 146 | 131 | 146 | 118-0467 requote, custom, 25 nm wide |
| F0 |   |   |   |   | 164 | 118-0467 at PO 26-0871 price and FY2026 standard |
| Bonding supplies and equipment. Midway MA-77120 |   |   |   |   |   |   |
| Item | \$ | Note |   |   |   |   |
| UV adhesive A1, 10 mL syringe | 62 | Price has no quantity break |   |   |   |   |
| UV lamp kit A2, with power meter and eyewear | 3180 | 3 weeks |   |   |   |   |
| Epoxy 905-0021, 50 g kit | 35 | \$0.70 per g, same as standard cost |   |   |   |   |
| Coating setup, W1 or W3 | 350 | Stateline note 1, first order only |   |   |   |   |
| UV adhesive, \$ per mL | 6.2 | 20 heads a month use a 10 mL syringe in under 4 weeks; open life is 60 days |   |   |   |   |
| Operating range and limits. SP-220-OPT Rev C |   |   |   |   |   |   |
| Item | Value | Clause |   |   |   |   |
| Laser wavelength at 25 C, nm | 660 | 3.3 |   |   |   |   |
| Part to part, +/- nm | 5 | 3.3 |   |   |   |   |
| Drift, nm per C | 0.2 | 3.4 |   |   |   |   |
| Module temperature, low, C | 15 | 3.2 |   |   |   |   |
| Module temperature, high, C | 50 | 3.2 |   |   |   |   |
| Shortest laser wavelength, nm | 653 | Calculated |   |   |   |   |
| Longest laser wavelength, nm | 670 | Calculated |   |   |   |   |
| Module output, minimum, mW | 30 | 3.5 |   |   |   |   |
| Module output, maximum, mW | 32 | 3.5 |   |   |   |   |
| Laser at target, minimum, mW | 26 | 4.1 |   |   |   |   |
| Laser at target, maximum, mW | 32 | 4.1 |   |   |   |   |
| Efficiency, minimum | 0.75 | 4.2 |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Optical data**

| Bench measurements, 08/17 to 09/11/2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from LPH-220\_bench\_trials\_Aug-Sep2026.xlsx |   |   |   |   |   |   |   |   |   |   |
| Mirrors, 45 deg |   |   |   |   |   |   |   |   |   |   |
| Option | Sample | Build | R at 660 nm | Flatness, waves |   |   |   |   |   |   |
| M0 | M0-1 | Zerodur / protected silver | 0.975 | 0.11 |   |   |   |   |   |   |
| M0 | M0-2 | Zerodur / protected silver | 0.974 | 0.09 |   |   |   |   |   |   |
| M0 | M0-3 | Zerodur / protected silver | 0.976 | 0.11 |   |   |   |   |   |   |
| M1 | M1-1 | N-BK7 / protected silver | 0.975 | 0.19 |   |   |   |   |   |   |
| M1 | M1-2 | N-BK7 / protected silver | 0.974 | 0.21 |   |   |   |   |   |   |
| M1 | M1-3 | N-BK7 / protected silver | 0.973 | 0.24 |   |   |   |   |   |   |
| M2 | M2-1 | N-BK7 / protected aluminum | 0.861 | 0.21 |   |   |   |   |   |   |
| M2 | M2-2 | N-BK7 / protected aluminum | 0.863 | 0.23 |   |   |   |   |   |   |
| M2 | M2-3 | N-BK7 / protected aluminum | 0.862 | 0.2 |   |   |   |   |   |   |
| M3 | M3-1 | N-BK7 / 660 nm dielectric, 45 deg | 0.993 | 0.22 |   |   |   |   |   |   |
| M3 | M3-2 | N-BK7 / 660 nm dielectric, 45 deg | 0.994 | 0.22 |   |   |   |   |   |   |
| M3 | M3-3 | N-BK7 / 660 nm dielectric, 45 deg | 0.992 | 0.21 |   |   |   |   |   |   |
| Windows, both surfaces |   |   |   |   |   |   |   |   |   |   |
| Option | Sample | Build | T at 660 nm | Wavefront, waves |   |   |   |   |   |   |
| W0 | W0-1 | UV fused silica / BBAR 400-700 | 0.991 | 0.1 |   |   |   |   |   |   |
| W0 | W0-2 | UV fused silica / BBAR 400-700 | 0.989 | 0.04 |   |   |   |   |   |   |
| W0 | W0-3 | UV fused silica / BBAR 400-700 | 0.99 | 0.08 |   |   |   |   |   |   |
| W1 | W1-1 | N-BK7 / BBAR 400-700 | 0.984 | 0.23 |   |   |   |   |   |   |
| W1 | W1-2 | N-BK7 / BBAR 400-700 | 0.986 | 0.2 |   |   |   |   |   |   |
| W1 | W1-3 | N-BK7 / BBAR 400-700 | 0.985 | 0.23 |   |   |   |   |   |   |
| W2 | W2-1 | Borosilicate float / uncoated | 0.92 | 0.43 |   |   |   |   |   |   |
| W2 | W2-2 | Borosilicate float / uncoated | 0.921 | 0.45 |   |   |   |   |   |   |
| W2 | W2-3 | Borosilicate float / uncoated | 0.919 | 0.44 |   |   |   |   |   |   |
| W3 | W3-1 | N-BK7 / 660 nm V-coat | 0.995 | 0.23 |   |   |   |   |   |   |
| W3 | W3-2 | N-BK7 / 660 nm V-coat | 0.994 | 0.2 |   |   |   |   |   |   |
| W3 | W3-3 | N-BK7 / 660 nm V-coat | 0.996 | 0.21 |   |   |   |   |   |   |
| By option |   |   |   |   |   |   |   |   |   |   |
| Option |   |   | Average | Lowest | Highest | Worst flatness or wavefront |   |   |   |   |
| M0 |   | Zerodur / protected silver | 0.975 | 0.974 | 0.976 | 0.11 |   |   |   |   |
| M1 |   | N-BK7 / protected silver | 0.974 | 0.973 | 0.975 | 0.24 |   |   |   |   |
| M2 |   | N-BK7 / protected aluminum | 0.862 | 0.861 | 0.863 | 0.23 |   |   |   |   |
| M3 |   | N-BK7 / 660 nm dielectric, 45 deg | 0.993 | 0.992 | 0.994 | 0.22 |   |   |   |   |
| W0 |   | UV fused silica / BBAR 400-700 | 0.99 | 0.989 | 0.991 | 0.1 |   |   |   |   |
| W1 |   | N-BK7 / BBAR 400-700 | 0.985 | 0.984 | 0.986 | 0.23 |   |   |   |   |
| W2 |   | Borosilicate float / uncoated | 0.92 | 0.919 | 0.921 | 0.45 |   |   |   |   |
| W3 |   | N-BK7 / 660 nm V-coat | 0.995 | 0.994 | 0.996 | 0.23 |   |   |   |   |
| One-at-a-time swap test, head T-07 (module 30.4 mW, 661.0 nm at 25 C) |   |   |   |   |   |   |   |   |   |   |
| Option | Run | Part changed | Laser at target, mW | Line width, um | Counts 15 C | Counts 25 C | Counts 50 C | Ghost, counts | Room light, counts | Height repeatability, um 3 sigma |
| Rev F | 1 | none, rev F | 29.4 | 104 | 182 | 183 | 182 | 2 | 7 | 1.2 |
| M1 | 2 | Mirrors M1 | 29.3 | 105 | 181 | 181 | 182 | 2 | 7 | 1.2 |
| M2 | 3 | Mirrors M2 | 25.9 | 104 | 142 | 143 | 141 | 2 | 7 | 1.5 |
| M3 | 4 | Mirrors M3 | 29.8 | 102 | 189 | 190 | 188 | 2 | 7 | 1.2 |
| W1 | 5 | Windows W1 | 29.1 | 102 | 180 | 180 | 180 | 3 | 7 | 1.2 |
| W2 | 6 | Windows W2 | 27.3 | 106 | 156 | 157 | 158 | 11 | 7 | 1.4 |
| W3 | 7 | Windows W3 | 29.5 | 102 | 184 | 184 | 184 | 1 | 7 | 1.2 |
| F1 | 8 | Filter F1 | 29.3 | 103 | 177 | 177 | 177 | 2 | 8 | 1.2 |
| F2 | 9 | Filter F2 | 29.3 | 102 | 174 | 173 | 8 | 2 | 3 | 1.3 |
| Rev F | 10 | none, rev F (repeat) | 29.4 | 102 | 182 | 181 | 182 | 2 | 7 | 1.2 |
| Rev F avg |   | Average of runs 1 and 10 | 29.4 | 103 | 182 | 182 | 182 | 2 | 7 | 1.2 |
| Rev F high |   | Higher of runs 1 and 10 | 29.4 | 104 | 182 | 183 | 182 | 2 | 7 | 1.2 |
| Bonding trials |   |   |   |   |   |   |   |   |   |   |
| Sample | Group | Optic | Pointing shift, urad | Leak, kPa in 10 min | Cure and remarks |   |   |   |   |   |
| B01 | M1 E24 | Mirror M1 on 210-0135 | 34 |   | Epoxy, 24 h at 23 C. Current process |   |   |   |   |   |
| B02 | M1 E24 | Mirror M1 on 210-0135 | 39 |   | Epoxy, 24 h at 23 C |   |   |   |   |   |
| B03 | M1 E24 | Mirror M1 on 210-0135 | 34 |   | Epoxy, 24 h at 23 C |   |   |   |   |   |
| B04 | M1 E24 | Mirror M1 on 210-0135 | 33 |   | Epoxy, 24 h at 23 C |   |   |   |   |   |

… (32 more rows in the original file)

**Sheet: Filter scan**

| Filter transmission over the laser range |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Only rows inside the laser range set by SP-220-OPT 3.2 to 3.4 count toward the minimum. Incidence 0 to 6 deg from 3.6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wavelength, nm | In laser range | F0 0 deg | F0 6 deg | F1 0 deg | F1 6 deg | F2 0 deg | F2 6 deg | F0 in range, lower | F1 in range, lower | F2 in range, lower | F3 in range, lower | Efficiency, rev F | Efficiency, chosen parts |   |   |
| Lowest in range |   |   |   |   |   |   |   | 0.925 | 0.906 | 0 | 0.925 | 0.8583 | 0.8305 |   |   |
| F3 is the present filter requoted, so it uses the F0 scan. Efficiency columns multiply the lowest measured mirror and window samples by the filter at that wavelength. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mirror and window values were measured at 660 nm only. Both are broadband coatings (silver; BBAR 400 to 700 nm), so one value is used across the range. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| nm |   | F0 | F0 | F1 | F1 | F2 | F2 | F0 | F1 | F2 | F3 |   |   |   |   |
| 636 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 637 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 638 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 639 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 640 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 641 | 0 | 0 | 0 | 0.001 | 0.003 | 0 | 0 |   |   |   |   |   |   |   |   |
| 642 | 0 | 0 | 0 | 0.003 | 0.016 | 0 | 0 |   |   |   |   |   |   |   |   |
| 643 | 0 | 0 | 0 | 0.02 | 0.091 | 0 | 0 |   |   |   |   |   |   |   |   |
| 644 | 0 | 0 | 0.001 | 0.111 | 0.375 | 0 | 0 |   |   |   |   |   |   |   |   |
| 645 | 0 | 0.001 | 0.004 | 0.417 | 0.738 | 0 | 0 |   |   |   |   |   |   |   |   |
| 646 | 0 | 0.005 | 0.024 | 0.762 | 0.873 | 0 | 0 |   |   |   |   |   |   |   |   |
| 647 | 0 | 0.028 | 0.13 | 0.878 | 0.903 | 0 | 0 |   |   |   |   |   |   |   |   |
| 648 | 0 | 0.149 | 0.465 | 0.904 | 0.905 | 0 | 0 |   |   |   |   |   |   |   |   |
| 649 | 0 | 0.511 | 0.799 | 0.913 | 0.913 | 0 | 0 |   |   |   |   |   |   |   |   |
| 650 | 0 | 0.821 | 0.908 | 0.908 | 0.909 | 0 | 0.001 |   |   |   |   |   |   |   |   |
| 651 | 0 | 0.909 | 0.923 | 0.911 | 0.908 | 0.001 | 0.003 |   |   |   |   |   |   |   |   |
| 652 | 0 | 0.925 | 0.926 | 0.911 | 0.91 | 0.004 | 0.019 |   |   |   |   |   |   |   |   |
| 653 | 1 | 0.93 | 0.928 | 0.914 | 0.911 | 0.023 | 0.106 | 0.928 | 0.911 | 0.023 | 0.928 | 0.8611 | 0.8351 |   |   |
| 654 | 1 | 0.934 | 0.93 | 0.911 | 0.912 | 0.125 | 0.404 | 0.93 | 0.911 | 0.125 | 0.93 | 0.863 | 0.8351 |   |   |
| 655 | 1 | 0.929 | 0.93 | 0.912 | 0.908 | 0.443 | 0.743 | 0.929 | 0.908 | 0.443 | 0.929 | 0.862 | 0.8323 |   |   |
| 656 | 1 | 0.928 | 0.929 | 0.907 | 0.913 | 0.769 | 0.866 | 0.928 | 0.907 | 0.769 | 0.928 | 0.8611 | 0.8314 |   |   |
| 657 | 1 | 0.93 | 0.929 | 0.908 | 0.907 | 0.868 | 0.884 | 0.929 | 0.907 | 0.868 | 0.929 | 0.862 | 0.8314 |   |   |
| 658 | 1 | 0.933 | 0.929 | 0.914 | 0.909 | 0.888 | 0.886 | 0.929 | 0.909 | 0.886 | 0.929 | 0.862 | 0.8333 | Laser range for the chart |   |
| 659 | 1 | 0.93 | 0.927 | 0.91 | 0.91 | 0.891 | 0.89 | 0.927 | 0.91 | 0.89 | 0.927 | 0.8602 | 0.8342 | 653 | 0 |
| 660 | 1 | 0.926 | 0.928 | 0.914 | 0.909 | 0.888 | 0.891 | 0.926 | 0.909 | 0.888 | 0.926 | 0.8593 | 0.8333 | 653 | 1 |
| 661 | 1 | 0.929 | 0.931 | 0.91 | 0.911 | 0.889 | 0.887 | 0.929 | 0.91 | 0.887 | 0.929 | 0.862 | 0.8342 | 670 | 1 |
| 662 | 1 | 0.931 | 0.934 | 0.91 | 0.914 | 0.889 | 0.876 | 0.931 | 0.91 | 0.876 | 0.931 | 0.8639 | 0.8342 | 670 | 0 |
| 663 | 1 | 0.928 | 0.934 | 0.909 | 0.908 | 0.873 | 0.816 | 0.928 | 0.908 | 0.816 | 0.928 | 0.8611 | 0.8323 |   |   |
| 664 | 1 | 0.929 | 0.93 | 0.912 | 0.913 | 0.8 | 0.565 | 0.929 | 0.912 | 0.565 | 0.929 | 0.862 | 0.836 |   |   |
| 665 | 1 | 0.932 | 0.929 | 0.912 | 0.909 | 0.527 | 0.197 | 0.929 | 0.909 | 0.197 | 0.929 | 0.862 | 0.8333 |   |   |
| 666 | 1 | 0.933 | 0.933 | 0.911 | 0.91 | 0.17 | 0.039 | 0.933 | 0.91 | 0.039 | 0.933 | 0.8657 | 0.8342 |   |   |
| 667 | 1 | 0.933 | 0.932 | 0.909 | 0.909 | 0.033 | 0.006 | 0.932 | 0.909 | 0.006 | 0.932 | 0.8648 | 0.8333 |   |   |
| 668 | 1 | 0.931 | 0.933 | 0.913 | 0.912 | 0.005 | 0.001 | 0.931 | 0.912 | 0.001 | 0.931 | 0.8639 | 0.836 |   |   |
| 669 | 1 | 0.928 | 0.928 | 0.908 | 0.906 | 0.001 | 0 | 0.928 | 0.906 | 0 | 0.928 | 0.8611 | 0.8305 |   |   |
| 670 | 1 | 0.926 | 0.925 | 0.913 | 0.908 | 0 | 0 | 0.925 | 0.908 | 0 | 0.925 | 0.8583 | 0.8323 |   |   |
| 671 | 0 | 0.928 | 0.916 | 0.908 | 0.905 | 0 | 0 |   |   |   |   |   |   |   |   |
| 672 | 0 | 0.911 | 0.833 | 0.907 | 0.906 | 0 | 0 |   |   |   |   |   |   |   |   |
| 673 | 0 | 0.816 | 0.543 | 0.903 | 0.873 | 0 | 0 |   |   |   |   |   |   |   |   |
| 674 | 0 | 0.506 | 0.177 | 0.872 | 0.738 | 0 | 0 |   |   |   |   |   |   |   |   |
| 675 | 0 | 0.149 | 0.034 | 0.708 | 0.372 | 0 | 0 |   |   |   |   |   |   |   |   |
| 676 | 0 | 0.028 | 0.006 | 0.334 | 0.093 | 0 | 0 |   |   |   |   |   |   |   |   |
| 677 | 0 | 0.005 | 0.001 | 0.078 | 0.016 | 0 | 0 |   |   |   |   |   |   |   |   |
| 678 | 0 | 0.001 | 0 | 0.014 | 0.003 | 0 | 0 |   |   |   |   |   |   |   |   |
| 679 | 0 | 0 | 0 | 0.002 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 680 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 681 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 682 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 683 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 684 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 685 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| 686 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Optical budget**

| Optical budget |   |   |   |   |   |
|---|---|---|---|---|---|
| Worst case uses the lowest measured sample of each part and the lowest filter transmission in the laser range |   |   |   |   |   |
| Worst case | Rev F now | With change | Limit | Note |   |
| Parts | M0, W0, F0 | M1, W1, F1 |   |   |   |
| Mirror reflectance, each, lowest sample | 0.974 | 0.973 |   | FM1 and FM2 are the same part |   |
| Window transmission, each, lowest sample | 0.989 | 0.984 |   | W1 and W2 are the same part |   |
| Two mirrors and two windows together | 0.9279 | 0.9167 |   |   |   |
| Filter, lowest from shortest to longest wavelength, 0 and 6 deg | 0.925 | 0.906 |   | From Filter scan |   |
| End-to-end efficiency, 4.2 | 0.8583 | 0.8305 | 0.75 | Must hold at every wavelength and angle |   |
| Laser at target, 30.0 mW module, 4.1 | 28.8986 | 28.723 | 26 | One mirror and one window in the outgoing path |   |
| Laser at target, 32.0 mW module, 4.1 | 30.9509 | 30.7632 | 32 | Highest samples used here. Limit is a maximum |   |
| Light at the camera against rev F | 1 | 0.9676 |   | Efficiency ratio, worst case |   |
| Efficiency from average samples | 0.8618 | 0.8339 |   | For comparison. Same conclusion |   |
| Efficiency if a delivered part is only as good as the proposed drawing limit |   |   |   |   |   |
| Item | Limit | Note |   |   |   |
| Mirror reflectance, each, minimum | 0.97 | Proposed. Lowest M1 sample was 0.973 |   |   |   |
| Window transmission, each, minimum | 0.98 | Proposed. Lowest W1 sample was 0.984 |   |   |   |
| Filter, 653 to 670 nm at 0 to 6 deg, minimum | 0.88 | Proposed. The quote only promises peak 0.90. The F1 scan low was 0.906 |   |   |   |
| Efficiency at those limits | 0.7952 | Above 0.75, so the limits protect 4.2 |   |   |   |
| Laser at target at those limits, mW | 28.518 | Above 26.0 |   |   |   |
| F1 filter: does a unit at the edge of its tolerance still cover the laser? |   |   |   |   |   |
| Item | nm | Note |   |   |   |
| Lowest center wavelength | 658.5 | 660 -1.5, Harmony quote |   |   |   |
| Narrowest width, FWHM | 30 | Harmony quote, minimum |   |   |   |
| Effective index for tilt | 2 | Harmony quote |   |   |   |
| Long-wave half-power edge at 6 deg | 672.58 | Tilt moves the band shorter |   |   |   |
| Longest laser wavelength | 670 |   |   |   |   |
| Laser sits inside the edge by | 2.5795 |   |   |   |   |
| Same point on the measured F1 scan | 672.194 | Half-power edge of the sample at 6 deg (between 674 and 675 nm) less that distance |   |   |   |
| F1 transmission there | 0.8996 | Interpolated from the scan. Still on the flat top |   |   |   |
| End-to-end efficiency with such a filter | 0.8246 | Against 0.75. Short-wave side has more room: edge near 646.5 nm, laser from 653 nm |   |   |   |
| Does the model match the bench? Predicted from part values, measured in head T-07 |   |   |   |   |   |
| Part changed | Laser at target, predicted, mW | Measured, mW | Counts at 25 C, predicted | Measured | Note |
| M1 | 29.3135 | 29.3 | 181.627 | 181 |   |
| M2 | 25.9428 | 25.9 | 142.258 | 143 |   |
| M3 | 29.8853 | 29.8 | 188.782 | 190 |   |
| W1 | 29.1954 | 29.1 | 180.166 | 180 |   |
| W2 | 27.2688 | 27.3 | 157.173 | 157 |   |
| W3 | 29.4918 | 29.5 | 183.843 | 184 |   |
| F1 | 29.3436 | 29.3 | 178.09 | 177 |   |
| F2 | 29.3436 | 29.3 | 173.399 | 173 |   |
| Largest difference |   | 0.0954 |   | 1.218 | mW, and counts. Multiplying part values is a fair way to predict the combined head |

**Sheet: Options**

| Options screened |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each option against the spec, then every combination |   |   |   |   |   |   |   |   |   |   |   |
| One option at a time, other parts as chosen on Inputs |   |   |   |   |   |   |   |   |   |   |   |
| Option | Per head | \$ each | Saves, \$ per head | Optic R or T, lowest | Efficiency, worst | Laser at target, mW | Flatness or wavefront | Ghost, counts | Room light, counts | Meets spec? | Clause failed |
| M0 | 2 | 96 | 0 | 0.974 | 0.8322 | 28.7525 | 0.11 | 2 | 7 | Yes |   |
| M1 | 2 | 41.5 | 109 | 0.973 | 0.8305 | 28.723 | 0.24 | 2 | 7 | Yes |   |
| M2 | 2 | 27.8 | 136.4 | 0.861 | 0.6503 | 25.4167 | 0.23 | 2 | 7 | No | 4.1 4.2 |
| M3 | 2 | 68 | 56 | 0.992 | 0.8633 | 29.2838 | 0.22 | 2 | 7 | Yes |   |
| W0 | 2 | 88 | 0 | 0.989 | 0.839 | 28.8689 | 0.1 | 2 | 7 | Yes |   |
| W1 | 2 | 36.2 | 103.6 | 0.984 | 0.8305 | 28.723 | 0.23 | 3 | 7 | Yes |   |
| W2 | 2 | 11.25 | 153.5 | 0.919 | 0.7244 | 26.8256 | 0.45 | 11 | 7 | No | 4.2 4.6 |
| W3 | 2 | 49.5 | 77 | 0.994 | 0.8475 | 29.0149 | 0.23 | 1 | 7 | Yes |   |
| F0 | 1 | 164 | 0 | 0.925 | 0.8479 | 28.723 | n/a | 2 | 7 | Yes |   |
| F1 | 1 | 78 | 86 | 0.906 | 0.8305 | 28.723 | n/a | 2 | 8 | Yes |   |
| F2 | 1 | 71 | 93 | 0 | 0 | 28.723 | n/a | 2 | 3 | No | 4.2 |
| F3 | 1 | 146 | 18 | 0.925 | 0.8479 | 28.723 | n/a | 2 | 7 | Yes |   |
| Ghost and room light are the one-at-a-time swap results. F3 uses the present filter results. UV adhesive on mirrors is screened on Spec check row 4.9 and failed (175 urad worst). |   |   |   |   |   |   |   |   |   |   |   |
| Every combination. Ghost adds each part's change to the rev F result |   |   |   |   |   |   |   |   |   |   |   |
| Most saved by a combination that meets 4.1, 4.2 and 4.6, \$ per head |   |   |   |   |   |   | 298.6 |   |   |   |   |
| Combination |   |   |   |   |   |   | M1 W1 F1 |   |   |   |   |
| Mirror | Window | Filter | Mirror R | Window T | Filter, in range | Optics saving, \$ per head | Efficiency | Laser at target, mW | Ghost, counts | Meets 4.1, 4.2, 4.6? | Parts |
| M0 | W0 | F0 | 0.974 | 0.989 | 0.925 | 0 | 0.8583 | 28.8986 | 2 | Yes | M0 W0 F0 |
| M0 | W0 | F1 | 0.974 | 0.989 | 0.906 | 86 | 0.8407 | 28.8986 | 2 | Yes | M0 W0 F1 |
| M0 | W0 | F2 | 0.974 | 0.989 | 0 | 93 | 0 | 28.8986 | 2 | No | M0 W0 F2 |
| M0 | W0 | F3 | 0.974 | 0.989 | 0.925 | 18 | 0.8583 | 28.8986 | 2 | Yes | M0 W0 F3 |
| M0 | W1 | F0 | 0.974 | 0.984 | 0.925 | 103.6 | 0.8497 | 28.7525 | 3 | Yes | M0 W1 F0 |
| M0 | W1 | F1 | 0.974 | 0.984 | 0.906 | 189.6 | 0.8322 | 28.7525 | 3 | Yes | M0 W1 F1 |
| M0 | W1 | F2 | 0.974 | 0.984 | 0 | 196.6 | 0 | 28.7525 | 3 | No | M0 W1 F2 |
| M0 | W1 | F3 | 0.974 | 0.984 | 0.925 | 121.6 | 0.8497 | 28.7525 | 3 | Yes | M0 W1 F3 |
| M0 | W2 | F0 | 0.974 | 0.919 | 0.925 | 153.5 | 0.7411 | 26.8532 | 11 | No | M0 W2 F0 |
| M0 | W2 | F1 | 0.974 | 0.919 | 0.906 | 239.5 | 0.7259 | 26.8532 | 11 | No | M0 W2 F1 |
| M0 | W2 | F2 | 0.974 | 0.919 | 0 | 246.5 | 0 | 26.8532 | 11 | No | M0 W2 F2 |
| M0 | W2 | F3 | 0.974 | 0.919 | 0.925 | 171.5 | 0.7411 | 26.8532 | 11 | No | M0 W2 F3 |
| M0 | W3 | F0 | 0.974 | 0.994 | 0.925 | 77 | 0.867 | 29.0447 | 1 | Yes | M0 W3 F0 |
| M0 | W3 | F1 | 0.974 | 0.994 | 0.906 | 163 | 0.8492 | 29.0447 | 1 | Yes | M0 W3 F1 |
| M0 | W3 | F2 | 0.974 | 0.994 | 0 | 170 | 0 | 29.0447 | 1 | No | M0 W3 F2 |
| M0 | W3 | F3 | 0.974 | 0.994 | 0.925 | 95 | 0.867 | 29.0447 | 1 | Yes | M0 W3 F3 |
| M1 | W0 | F0 | 0.973 | 0.989 | 0.925 | 109 | 0.8566 | 28.8689 | 2 | Yes | M1 W0 F0 |
| M1 | W0 | F1 | 0.973 | 0.989 | 0.906 | 195 | 0.839 | 28.8689 | 2 | Yes | M1 W0 F1 |
| M1 | W0 | F2 | 0.973 | 0.989 | 0 | 202 | 0 | 28.8689 | 2 | No | M1 W0 F2 |
| M1 | W0 | F3 | 0.973 | 0.989 | 0.925 | 127 | 0.8566 | 28.8689 | 2 | Yes | M1 W0 F3 |
| M1 | W1 | F0 | 0.973 | 0.984 | 0.925 | 212.6 | 0.8479 | 28.723 | 3 | Yes | M1 W1 F0 |
| M1 | W1 | F1 | 0.973 | 0.984 | 0.906 | 298.6 | 0.8305 | 28.723 | 3 | Yes | M1 W1 F1 |
| M1 | W1 | F2 | 0.973 | 0.984 | 0 | 305.6 | 0 | 28.723 | 3 | No | M1 W1 F2 |
| M1 | W1 | F3 | 0.973 | 0.984 | 0.925 | 230.6 | 0.8479 | 28.723 | 3 | Yes | M1 W1 F3 |
| M1 | W2 | F0 | 0.973 | 0.919 | 0.925 | 262.5 | 0.7396 | 26.8256 | 11 | No | M1 W2 F0 |
| M1 | W2 | F1 | 0.973 | 0.919 | 0.906 | 348.5 | 0.7244 | 26.8256 | 11 | No | M1 W2 F1 |
| M1 | W2 | F2 | 0.973 | 0.919 | 0 | 355.5 | 0 | 26.8256 | 11 | No | M1 W2 F2 |
| M1 | W2 | F3 | 0.973 | 0.919 | 0.925 | 280.5 | 0.7396 | 26.8256 | 11 | No | M1 W2 F3 |
| M1 | W3 | F0 | 0.973 | 0.994 | 0.925 | 186 | 0.8652 | 29.0149 | 1 | Yes | M1 W3 F0 |
| M1 | W3 | F1 | 0.973 | 0.994 | 0.906 | 272 | 0.8475 | 29.0149 | 1 | Yes | M1 W3 F1 |
| M1 | W3 | F2 | 0.973 | 0.994 | 0 | 279 | 0 | 29.0149 | 1 | No | M1 W3 F2 |
| M1 | W3 | F3 | 0.973 | 0.994 | 0.925 | 204 | 0.8652 | 29.0149 | 1 | Yes | M1 W3 F3 |
| M2 | W0 | F0 | 0.861 | 0.989 | 0.925 | 136.4 | 0.6707 | 25.5459 | 2 | No | M2 W0 F0 |
| M2 | W0 | F1 | 0.861 | 0.989 | 0.906 | 222.4 | 0.6569 | 25.5459 | 2 | No | M2 W0 F1 |
| M2 | W0 | F2 | 0.861 | 0.989 | 0 | 229.4 | 0 | 25.5459 | 2 | No | M2 W0 F2 |
| M2 | W0 | F3 | 0.861 | 0.989 | 0.925 | 154.4 | 0.6707 | 25.5459 | 2 | No | M2 W0 F3 |
| M2 | W1 | F0 | 0.861 | 0.984 | 0.925 | 240 | 0.664 | 25.4167 | 3 | No | M2 W1 F0 |
| M2 | W1 | F1 | 0.861 | 0.984 | 0.906 | 326 | 0.6503 | 25.4167 | 3 | No | M2 W1 F1 |
| M2 | W1 | F2 | 0.861 | 0.984 | 0 | 333 | 0 | 25.4167 | 3 | No | M2 W1 F2 |

… (25 more rows in the original file)

**Sheet: Spec check**

| Expected result with all changes together |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SP-220-OPT Rev C section 4. No head with all the changes has been built yet |   |   |   |   |   |   |   |
| Clause | Requirement | Limit | Rev F now | With change | Measured or calculated | Meets? | How the number was reached |
| 4.1 | Laser at target, weakest module, mW | 26.0 min | 28.8986 | 28.723 | Calculated | Yes | 30.0 mW x lowest mirror R x lowest window T. Swap test: 29.3 mW with M1 alone and 29.1 mW with W1 alone, from a 30.4 mW module |
| 4.1 | Laser at target, strongest module, mW | 32.0 max | 30.9509 | 30.7632 | Calculated | Yes | 32.0 mW x highest samples |
| 4.2 | Optical efficiency, worst wavelength and angle | 0.75 min | 0.8583 | 0.8305 | Calculated | Yes | Measured parts multiplied. 653 to 670 nm, 0 and 6 deg |
| 4.3 | Line width, um | 115 max | 104 | 106 | Calculated | Yes | Highest rev F run plus any increase each part showed alone over the rev F average. Decreases ignored |
| 4.4 | Mirror flatness on its mount, waves PV | 0.33 max | 0.11 | 0.24 | Measured | Yes | Worst of 3. The trials file does not say these mirrors were oven cured, so an oven-cured mirror still needs this check |
| 4.5 | Window wavefront, waves PV | 0.50 max | 0.1 | 0.23 | Measured | Yes | Worst of 3 |
| 4.6 | Ghost line, counts | 5 max | 2 | 3 | Calculated | Yes | Rev F plus each part's increase |
| 4.7 | Room light leakage, counts | 12 max | 7 | 8 | Calculated | Yes | Rev F plus each part's increase. The stock filter passes a slightly wider band |
| 4.8 | Height repeatability, um 3 sigma | 2.0 max | 1.2 | 1.2 | Calculated | Yes | No chosen part changed it alone |
| 4.9 | Mirror pointing shift, urad | 100 max | 39 | 41 | Measured | Yes | Worst of 4, M1 with oven cure. The now figure is M1 with the present 24 h cure; a Zerodur mirror was not tested. UV on mirrors reached 175 |
| 4.10 | Window leak, kPa in 10 min, per window | 1.0 max | 0.3 | 0.4 | Measured | Yes | Worst of 5, W1 with UV adhesive |
| 4.10 | Same, if two windows leak at the worst rate | 1.0 max | 0.6 | 0.8 | Calculated | Yes | Cautious reading. The present window with UV adhesive gave 0.5, which doubles to 1.0. Op 50 checks every head |
| 4.11 | Outside window surface | Moderate abrasion | Coated | Coated | Supplier data | Yes | Stateline note 2, MIL-C-48497. W1 also took 50 wipes with IPA and oil film, no marks |
| Bonding rows 4.9 and 4.10 are for M1 and W1. They do not follow the part selection on Inputs. |   |   |   |   |   |   |   |

**Sheet: Cost**

| Cost per head, one-time cost and payback |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Part no. | Description | Qty now | \$ now | Ext. now | Qty change | \$ change | Ext. change | Difference | Price source for the change |
| 210-0110 | Housing, sensor head, machined 6061-T6, black anodize | 1 | 286 | 286 | 1 | 286 | 286 | 0 |   |
| 210-0111 | Cover, sensor head | 1 | 54.5 | 54.5 | 1 | 54.5 | 54.5 | 0 |   |
| 210-0135 | Mirror mount, 45 deg, kinematic 3-screw | 2 | 31.25 | 62.5 | 2 | 31.25 | 62.5 | 0 |   |
| 210-0142 | Filter cell, threaded, dia 25.4 | 1 | 16.8 | 16.8 | 1 | 16.8 | 16.8 | 0 |   |
| 210-0150 | Bezel ring, window, dia 50 | 2 | 11.4 | 22.8 | 2 | 11.4 | 22.8 | 0 |   |
| 118-0310 | Laser module, 660 nm, 30 mW, 10 deg line optic, M12 | 1 | 342 | 342 | 1 | 342 | 342 | 0 |   |
| 118-0422 | Mirror, dia 25.4 x 6.35, Zerodur, protected silver, lambda/10, 20-10 | 2 | 96 | 192 | 2 | 41.5 | 83 | 109 | Stateline SPO-26-3317, 100 to 249 price |
| 118-0450 | Window, dia 50.0 x 5.0, UV fused silica, BBAR 400-700 both sides, lambda/10, 20-10 | 2 | 88 | 176 | 2 | 36.2 | 72.4 | 103.6 | Stateline SPO-26-3317, 100 to 249 price |
| 118-0467 | Bandpass filter, dia 25.4 x 3.5, custom, CWL 661.5 / FWHM 25 | 1 | 164 | 164 | 1 | 78 | 78 | 86 | Harmony Q10482, 50 to 99 price |
| 118-0501 | Imaging lens, C-mount, 25 mm f/4, locking | 1 | 148 | 148 | 1 | 148 | 148 | 0 |   |
| 330-0208 | Camera module, CMOS global shutter, mono, 2.3 MP | 1 | 612 | 612 | 1 | 612 | 612 | 0 |   |
| 330-0215 | Laser driver board, constant power | 1 | 78.4 | 78.4 | 1 | 78.4 | 78.4 | 0 |   |
| 330-0220 | Interface board, trigger / I/O | 1 | 64.1 | 64.1 | 1 | 64.1 | 64.1 | 0 |   |
| 330-0231 | Harness, internal, 14-way | 1 | 27.35 | 27.35 | 1 | 27.35 | 27.35 | 0 |   |
| 330-0240 | Connector, bulkhead, M12 X-code | 1 | 18.9 | 18.9 | 1 | 18.9 | 18.9 | 0 |   |
| 330-0241 | Connector, bulkhead, M12 A-code 8-pin | 1 | 12.6 | 12.6 | 1 | 12.6 | 12.6 | 0 |   |
| 440-0017 | O-ring, 2-157, Viton | 1 | 2.15 | 2.15 | 1 | 2.15 | 2.15 | 0 |   |
| 440-0022 | Desiccant cartridge, vented | 1 | 9.4 | 9.4 | 1 | 9.4 | 9.4 | 0 |   |
| 500-1108 | SHCS M3 x 8 A2 | 14 | 0.06 | 0.84 | 14 | 0.06 | 0.84 | 0 |   |
| 500-1112 | SHCS M4 x 12 A2 | 8 | 0.07 | 0.56 | 8 | 0.07 | 0.56 | 0 |   |
| 500-1240 | Set screw M3 x 6, brass tip | 6 | 0.22 | 1.32 | 6 | 0.22 | 1.32 | 0 |   |
| 905-0021 | Epoxy, two-part optical structural (mirrors 1.6 g, windows and filter 2.4 g) | 4 | 0.7 | 2.8 | 1.6 | 0.7 | 1.12 | 1.68 | Mirrors only. Same price |
| 905-0034 | Threadlocker, low strength | 0.02 | 14 | 0.28 | 0.02 | 14 | 0.28 | 0 |   |
| 905-0050 | Lens tissue, swabs and IPA, per head | 1 | 3.25 | 3.25 | 1 | 3.25 | 3.25 | 0 |   |
| 610-0088 | Label set, laser warning / serial | 1 | 2.6 | 2.6 | 1 | 2.6 | 2.6 | 0 |   |
| New | UV adhesive MA-UV365-LS, mL | 0 | 6.2 | 0 | 0.6 | 6.2 | 3.72 | -3.72 | Midway MA-77120, \$62.00 per 10 mL |
| Total |   |   |   | 2301.15 |   |   | 2004.59 | 296.56 |   |
| Per head and per year. Copied to ECR section 5 |   |   |   |   |   |   |   |   |   |
|   | Item |   |   | Now |   |   | With change | Saving |   |
|   | Material, \$ per head |   |   | 2301.15 |   |   | 2004.59 | 296.56 |   |
|   | Labor, \$ per head |   |   | 207.14 |   |   | 199.7 | 7.44 |   |
|   | Total, \$ per head |   |   | 2508.29 |   |   | 2204.29 | 304 |   |
|   | Annual, \$ (2027 forecast) |   |   | 601990 |   |   | 529030 | 72960 |   |
|   | Cure waiting, h per head |   |   | 63.6062 |   |   | 2 | 61.6062 |   |
|   | Bench start to finish, h per head |   |   | 70.0479 |   |   | 8.3217 | 61.7262 |   |
| Where the saving comes from, \$ per head |   |   |   |   |   |   |   |   |   |
|   | Two mirrors |   |   | 109 |   |   |   |   |   |
|   | Two windows |   |   | 103.6 |   |   |   |   |   |
|   | Filter |   |   | 86 |   |   |   |   |   |
|   | Adhesives (cost more) |   |   | -2.04 |   |   |   |   |   |
|   | Labor |   |   | 7.44 |   |   |   |   |   |
|   | Total |   |   | 304 |   |   |   |   |   |
| One-time cost and payback |   |   |   |   |   |   |   |   |   |
|   | UV lamp kit |   |   | 3180 |   |   |   |   |   |
|   | Window coating setup |   |   | 350 |   |   |   |   |   |
|   | One-time cost |   |   | 3530 | First-article test labor is not included: no hours are on file. Each 10 hours adds \$620. |   |   |   |   |
|   | Heads per week, 2027 |   |   | 4.6154 |   |   |   |   |   |
|   | Payback, weeks |   |   | 2.5159 | At the 2027 rate with all parts changed. See Stock and timing for the phase-in. |   |   |   |   |
|   | Payback, heads |   |   | 12 |   |   |   |   |   |
|   | First-year net, \$ (2027) |   |   | 69430 | Old stock runs out in December 2026, so 2027 is a full year. |   |   |   |   |
| How firm is it? |   |   |   |   |   |   |   |   |   |
|   | Margin over the target, \$ per head |   |   | 54 |   |   |   |   |   |
|   | New optics price rise that would use up the margin |   |   | 0.2314 | Stateline prices are firm only to 11/13/2026. Releases after that need a price hold. |   |   |   |   |
|   | Saving if the present filter were rebought at the 60-piece price |   |   | 286 | Harmony requoted 118-0467 at \$146. Measured against that, the filter saves less. |   |   |   |   |
|   | Saving on material alone |   |   | 296.56 | Labor is freed time, not cash, unless the cell uses it. |   |   |   |   |
|   | 3 filters for first articles at the 1-piece price, extra |   |   | 42 | Left out of the one-time cost. |   |   |   |   |

**Sheet: Time**

| Hands-on time and waiting per head |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Now: 24 heads from the August 2026 travelers. With change: five timed trials per process by M. Reyes |   |   |   |   |   |   |   |   |
| Op | Operation | Hands-on now, min | Hands-on with change, min | Cure wait now, h | Cure wait with change, h |   |   |   |
| 10 | Kit and clean optics | 21.6667 | 21.6667 |   |   |   |   |   |
| 20 | Bond mirrors to mounts | 17.7917 | 19.8 |   |   |   |   |   |
| 25 | Cure hold, mirrors | 0 | 0 | 28.3444 | 2 |   |   |   |
| 30 | Install laser and mirrors, align | 46.75 | 46.75 |   |   |   |   |   |
| 40 | Bond filter and windows | 25.2083 | 16 |   |   |   |   |   |
| 45 | Cure hold, filter and windows | 0 | 0 | 35.2618 | 0 |   |   |   |
| 50 | Leak check | 11.7917 | 11.7917 |   |   |   |   |   |
| 60 | Focus and line check | 27.5417 | 27.5417 |   |   |   |   |   |
| 70 | Calibrate on step gauge | 39.8333 | 39.8333 |   |   |   |   |   |
| 80 | Final test, label, log | 9.875 | 9.875 |   |   |   |   |   |
| Total |   | 200.458 | 193.258 | 63.6062 | 2 |   |   |   |
| Refocus for the N-BK7 window (about 0.1 mm) is a new setting inside Op 60, which every head already goes through, so no time is added. |   |   |   |   |   |   |   |   |
| Trial times, min |   |   |   |   |   |   |   |   |
| Op | Process | 1 | 2 | 3 | 4 | 5 | Average |   |
| Source: trials file, Bond times. Oven loading and lamp time (3 x 60 s) are included. |   |   |   |   |   |   |   |   |
| 20 | Epoxy, oven cure | 20.5 | 19 | 20 | 19.5 | 20 | 19.8 |   |
| 40 | UV A1, three bond lines | 17 | 15.5 | 16 | 15.5 | 16 | 16 |   |
| Start to finish, h per head |   |   |   |   |   |   |   |   |
|   | Item | Now | With change |   |   |   |   |   |
|   | Average, first op to final test | 70.0479 | 8.3217 | With change keeps the August gaps between operations and swaps only the cure and bonding times. It is an elapsed-time estimate. |   |   |   |   |
|   | Middle head (median) | 54.5 | 7.53 | It fits one long shift. A head started late in the morning will finish the next day. |   |   |   |   |
|   | of which cure waiting, average | 63.6062 | 2 |   |   |   |   |   |
|   | of which hands-on | 3.341 | 3.221 |   |   |   |   |   |
|   | of which waiting between operations | 3.1007 | 3.1007 |   |   |   |   |   |
|   | Heads whose cure ran over a weekend, of 24 | 8 |   |   |   |   |   |   |
| By head |   |   |   |   |   |   |   |   |
| Head S/N | Job | Cure Op 25, h | Cure Op 45, h | Cure, total h | Hands-on, min | Start to finish now, h | Start to finish with change, h | Weekend cure? |
| 220-2611 | W26-1840 | 24.5667 | 24.0667 | 48.6333 | 193 | 53.95 | 7.2633 |   |
| 220-2612 | W26-1840 | 25.0667 | 24.3 | 49.3667 | 198 | 54.4833 | 6.9633 |   |
| 220-2613 | W26-1843 | 24.4667 | 24.35 | 48.8167 | 198 | 54.1333 | 7.2133 |   |
| 220-2614 | W26-1843 | 24.05 | 24.05 | 48.1 | 205 | 53.7 | 7.48 |   |
| 220-2615 | W26-1846 | 25.0167 | 68.0833 | 93.1 | 202 | 99.15 | 7.9467 | Yes |
| 220-2616 | W26-1846 | 24.4667 | 68.3167 | 92.7833 | 216 | 99.3833 | 8.5133 | Yes |
| 220-2617 | W26-1849 | 71.35 | 24.2833 | 95.6333 | 203 | 101.783 | 7.9633 | Yes |
| 220-2618 | W26-1849 | 70.9167 | 24.05 | 94.9667 | 204 | 101.3 | 8.23 | Yes |
| 220-2619 | W26-1852 | 24.0833 | 24.0667 | 48.15 | 188 | 54.5167 | 8.33 |   |
| 220-2620 | W26-1852 | 24.5667 | 24.3 | 48.8667 | 197 | 70.9 | 23.93 |   |
| 220-2621 | W26-1855 | 25.1 | 24.4333 | 49.5333 | 202 | 54.85 | 7.18 |   |
| 220-2622 | W26-1855 | 24.35 | 24.1 | 48.45 | 215 | 54.35 | 7.8133 |   |
| 220-2623 | W26-1858 | 24.45 | 68.7667 | 93.2167 | 202 | 99.0333 | 7.7467 | Yes |
| 220-2624 | W26-1858 | 24 | 68.9667 | 92.9667 | 194 | 99.2 | 8.03 | Yes |
| 220-2625 | W26-1861 | 24.3833 | 24 | 48.3833 | 188 | 53.85 | 7.3467 |   |
| 220-2626 | W26-1861 | 24.75 | 24.2333 | 48.9833 | 194 | 54.2333 | 7.1133 |   |
| 220-2627 | W26-1864 | 24.5 | 24.3333 | 48.8333 | 193 | 53.9833 | 7.0467 |   |
| 220-2628 | W26-1864 | 24.0333 | 24 | 48.0333 | 194 | 53.4 | 7.23 |   |
| 220-2629 | W26-1867 | 24.55 | 68.3 | 92.85 | 214 | 99.0333 | 8.0467 | Yes |
| 220-2630 | W26-1867 | 24 | 68.5833 | 92.5833 | 203 | 99.2833 | 8.5633 | Yes |
| 220-2631 | W26-1870 | 24.35 | 24.05 | 48.4 | 198 | 54.0833 | 7.5467 |   |
| 220-2632 | W26-1870 | 24.8333 | 24.2167 | 49.05 | 206 | 54.55 | 7.3467 |   |
| 220-2633 | W26-1873 | 24 | 24.0833 | 48.0833 | 197 | 53.7333 | 7.5133 |   |
| 220-2634 | W26-1873 | 24.4167 | 24.35 | 48.7667 | 207 | 54.2667 | 7.3633 |   |
| Average |   | 28.3444 | 35.2618 | 63.6062 | 200.458 | 70.0479 | 8.3217 |   |

**Sheet: Stock and timing**

| Old stock, run-out and order dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Old part | On hand | On order | Per head | Heads covered | Note |
| 118-0422 mirror | 64 | 0 | 2 | 32 |   |
| 118-0450 window | 96 | 0 | 2 | 48 |   |
| 118-0467 filter | 18 | 30 | 1 | 48 | PO 26-0871, 30 pcs due 10/02/2026, cannot be canceled |
| 905-0021 epoxy, g | 850 | 0 | 1.6 |   | Stays in use here on mirrors and on LPH-110 and BLK-40 |
| Build forecast |   |   |   |   |   |
| Period | Start of month | Heads | Running total | Working days |   |
| Oct 2026 | 2026-10-01 | 20 | 20 | 22 |   |
| Nov 2026 | 2026-11-01 | 20 | 40 | 19 |   |
| Dec 2026 | 2026-12-01 | 20 | 60 | 22 |   |
| 2027 by quarter | Q1 to Q4 | 60 |   |   |   |
| 2027 total |   | 240 |   |   |   |
| Days off assumed | 2026-11-26 | Assumption. Build is spread evenly over the working days of each month. September heads are already kitted. |   |   |   |
|   | 2026-11-27 |   |   |   |   |
|   | 2026-12-25 |   |   |   |   |
| When the old parts run out |   |   |   |   |   |
| Part | Last head built with it | Run-out date | New part lead, weeks | Latest order date | Note |
| Mirror | 32 | 2026-11-17 | 4 | 2026-10-20 | Counted from October 1 |
| Window | 48 | 2026-12-11 | 6 | 2026-10-30 |   |
| Filter | 48 | 2026-12-11 | 1 | 2026-12-04 | First articles need the parts sooner. See the plan below |
| Plan |   |   |   |   |   |
| Step | Date | Note |   |   |   |
| Board meets | 2026-09-17 |   |   |   |   |
| Order mirrors, windows, lamp kit, UV adhesive | 2026-09-18 | One release: 120 M1 and 120 W1. Stateline quote ends 11/13/2026, Midway 11/12/2026 |   |   |   |
| Lamp kit in | 2026-10-09 | 3 weeks |   |   |   |
| Mirrors in | 2026-10-16 | 4 weeks |   |   |   |
| Windows in | 2026-10-30 | 6 weeks. This sets the date |   |   |   |
| Order 3 filters for first articles by | 2026-10-23 | 1 week, with a few days in hand |   |   |   |
| Build three first-article heads, start | 2026-11-02 | All changes together, SP-220-OPT 5.2 |   |   |   |
| Tests done, release | 2026-11-16 | Two weeks for build, two full tests and 10 temperature cycles is an estimate |   |   |   |
| Order 60 filters after release | 2026-11-16 | Harmony quote ends 12/31/2026 |   |   |   |
| Old mirrors run out | 2026-11-17 |   |   |   |   |
| Working days between release and run-out | 1 | Tight. Counts every Oct. and Nov. head on old mirrors |   |   |   |
| Old mirrors run out if the first articles are 3 of the Nov. heads | 2026-11-20 | They use new mirrors, so old ones last 3 heads longer |   |   |   |
| Working days between release and that date | 4 |   |   |   |   |
| Money committed before the first articles pass, \$ |   |   |   |   |   |
| Item | Qty | \$ each | \$ |   |   |
| Mirrors, one release | 120 | 41.5 | 4980 |   |   |
| Windows, one release | 120 | 36.2 | 4344 |   |   |
| Window coating setup | 1 | 350 | 350 |   |   |
| UV lamp kit | 1 | 3180 | 3180 |   |   |
| Filters for first articles, 1-piece price | 3 | 92 | 276 |   |   |
| UV adhesive, one 10 mL syringe | 1 | 62 | 62 |   |   |
| Total |   |   | 13192 |   |   |
| Savings in 2026 while old stock is used up. Not in the ECR totals |   |   |   |   |   |
| Change | First head | Heads to 12/31 | \$ per head | \$ |   |
| Mirrors | 33 | 28 | 109 | 3052 |   |
| Oven cure and UV bonding | 33 | 28 | 5.4 | 151.2 |   |
| Windows | 49 | 12 | 103.6 | 1243.2 |   |
| Filter | 49 | 12 | 86 | 1032 |   |
| Total |   |   |   | 5478.4 |   |

**Sheet: Traveler data**

| August 2026 traveler log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from LPH-220\_traveler\_times\_Aug2026.csv. Last numeric column is calculated |   |   |   |   |   |   |   |   |
| Job | Head S/N | Op | Operation | Start | Finish | Hands-on, min | Elapsed, h | Remark |
| W26-1840 | 220-2611 | 10 | Kit and clean optics | 2026-08-03 06:14 | 2026-08-03 06:33 | 19 | 0.3167 |   |
| W26-1840 | 220-2611 | 20 | Bond mirrors to mounts | 2026-08-03 07:00 | 2026-08-03 07:15 | 15 | 0.25 |   |
| W26-1840 | 220-2611 | 25 | Cure hold, mirrors | 2026-08-03 07:15 | 2026-08-04 07:49 | 0 | 24.5667 |   |
| W26-1840 | 220-2611 | 30 | Install laser and mirrors, align | 2026-08-04 07:49 | 2026-08-04 08:40 | 51 | 0.85 |   |
| W26-1840 | 220-2611 | 40 | Bond filter and windows | 2026-08-04 09:26 | 2026-08-04 09:50 | 24 | 0.4 |   |
| W26-1840 | 220-2611 | 45 | Cure hold, filter and windows | 2026-08-04 09:50 | 2026-08-05 09:54 | 0 | 24.0667 |   |
| W26-1840 | 220-2611 | 50 | Leak check | 2026-08-05 09:54 | 2026-08-05 10:05 | 11 | 0.1833 |   |
| W26-1840 | 220-2611 | 60 | Focus and line check | 2026-08-05 10:10 | 2026-08-05 10:34 | 24 | 0.4 |   |
| W26-1840 | 220-2611 | 70 | Calibrate on step gauge | 2026-08-05 10:49 | 2026-08-05 11:28 | 39 | 0.65 |   |
| W26-1840 | 220-2611 | 80 | Final test, label, log | 2026-08-05 12:01 | 2026-08-05 12:11 | 10 | 0.1667 |   |
| W26-1840 | 220-2612 | 10 | Kit and clean optics | 2026-08-03 06:37 | 2026-08-03 06:59 | 22 | 0.3667 |   |
| W26-1840 | 220-2612 | 20 | Bond mirrors to mounts | 2026-08-03 07:18 | 2026-08-03 07:37 | 19 | 0.3167 |   |
| W26-1840 | 220-2612 | 25 | Cure hold, mirrors | 2026-08-03 07:37 | 2026-08-04 08:41 | 0 | 25.0667 |   |
| W26-1840 | 220-2612 | 30 | Install laser and mirrors, align | 2026-08-04 08:41 | 2026-08-04 09:25 | 44 | 0.7333 |   |
| W26-1840 | 220-2612 | 40 | Bond filter and windows | 2026-08-04 09:52 | 2026-08-04 10:18 | 26 | 0.4333 |   |
| W26-1840 | 220-2612 | 45 | Cure hold, filter and windows | 2026-08-04 10:18 | 2026-08-05 10:36 | 0 | 24.3 |   |
| W26-1840 | 220-2612 | 50 | Leak check | 2026-08-05 10:36 | 2026-08-05 10:48 | 12 | 0.2 |   |
| W26-1840 | 220-2612 | 60 | Focus and line check | 2026-08-05 11:32 | 2026-08-05 11:59 | 27 | 0.45 |   |
| W26-1840 | 220-2612 | 70 | Calibrate on step gauge | 2026-08-05 12:15 | 2026-08-05 12:53 | 38 | 0.6333 |   |
| W26-1840 | 220-2612 | 80 | Final test, label, log | 2026-08-05 12:56 | 2026-08-05 13:06 | 10 | 0.1667 |   |
| W26-1843 | 220-2613 | 10 | Kit and clean optics | 2026-08-04 06:37 | 2026-08-04 07:02 | 25 | 0.4167 |   |
| W26-1843 | 220-2613 | 20 | Bond mirrors to mounts | 2026-08-04 07:29 | 2026-08-04 07:48 | 19 | 0.3167 |   |
| W26-1843 | 220-2613 | 25 | Cure hold, mirrors | 2026-08-04 07:48 | 2026-08-05 08:16 | 0 | 24.4667 |   |
| W26-1843 | 220-2613 | 30 | Install laser and mirrors, align | 2026-08-05 08:16 | 2026-08-05 08:57 | 41 | 0.6833 |   |
| W26-1843 | 220-2613 | 40 | Bond filter and windows | 2026-08-05 09:26 | 2026-08-05 09:49 | 23 | 0.3833 |   |
| W26-1843 | 220-2613 | 45 | Cure hold, filter and windows | 2026-08-05 09:49 | 2026-08-06 10:10 | 0 | 24.35 |   |
| W26-1843 | 220-2613 | 50 | Leak check | 2026-08-06 10:10 | 2026-08-06 10:21 | 11 | 0.1833 |   |
| W26-1843 | 220-2613 | 60 | Focus and line check | 2026-08-06 11:10 | 2026-08-06 11:43 | 33 | 0.55 |   |
| W26-1843 | 220-2613 | 70 | Calibrate on step gauge | 2026-08-06 11:55 | 2026-08-06 12:31 | 36 | 0.6 |   |
| W26-1843 | 220-2613 | 80 | Final test, label, log | 2026-08-06 12:35 | 2026-08-06 12:45 | 10 | 0.1667 |   |
| W26-1843 | 220-2614 | 10 | Kit and clean optics | 2026-08-04 06:11 | 2026-08-04 06:35 | 24 | 0.4 |   |
| W26-1843 | 220-2614 | 20 | Bond mirrors to mounts | 2026-08-04 07:04 | 2026-08-04 07:24 | 20 | 0.3333 |   |
| W26-1843 | 220-2614 | 25 | Cure hold, mirrors | 2026-08-04 07:24 | 2026-08-05 07:27 | 0 | 24.05 |   |
| W26-1843 | 220-2614 | 30 | Install laser and mirrors, align | 2026-08-05 07:27 | 2026-08-05 08:15 | 48 | 0.8 |   |
| W26-1843 | 220-2614 | 40 | Bond filter and windows | 2026-08-05 08:59 | 2026-08-05 09:22 | 23 | 0.3833 |   |
| W26-1843 | 220-2614 | 45 | Cure hold, filter and windows | 2026-08-05 09:22 | 2026-08-06 09:25 | 0 | 24.05 |   |
| W26-1843 | 220-2614 | 50 | Leak check | 2026-08-06 09:25 | 2026-08-06 09:36 | 11 | 0.1833 |   |
| W26-1843 | 220-2614 | 60 | Focus and line check | 2026-08-06 09:37 | 2026-08-06 10:06 | 29 | 0.4833 |   |
| W26-1843 | 220-2614 | 70 | Calibrate on step gauge | 2026-08-06 10:25 | 2026-08-06 11:07 | 42 | 0.7 |   |
| W26-1843 | 220-2614 | 80 | Final test, label, log | 2026-08-06 11:45 | 2026-08-06 11:53 | 8 | 0.1333 |   |
| W26-1846 | 220-2615 | 10 | Kit and clean optics | 2026-08-06 06:35 | 2026-08-06 06:58 | 23 | 0.3833 |   |
| W26-1846 | 220-2615 | 20 | Bond mirrors to mounts | 2026-08-06 07:22 | 2026-08-06 07:40 | 18 | 0.3 |   |
| W26-1846 | 220-2615 | 25 | Cure hold, mirrors | 2026-08-06 07:40 | 2026-08-07 08:41 | 0 | 25.0167 |   |
| W26-1846 | 220-2615 | 30 | Install laser and mirrors, align | 2026-08-07 08:41 | 2026-08-07 09:26 | 45 | 0.75 |   |
| W26-1846 | 220-2615 | 40 | Bond filter and windows | 2026-08-07 09:57 | 2026-08-07 10:21 | 24 | 0.4 |   |
| W26-1846 | 220-2615 | 45 | Cure hold, filter and windows | 2026-08-07 10:21 | 2026-08-10 06:26 | 0 | 68.0833 |   |
| W26-1846 | 220-2615 | 50 | Leak check | 2026-08-10 06:26 | 2026-08-10 06:39 | 13 | 0.2167 |   |
| W26-1846 | 220-2615 | 60 | Focus and line check | 2026-08-10 07:24 | 2026-08-10 07:58 | 34 | 0.5667 |   |
| W26-1846 | 220-2615 | 70 | Calibrate on step gauge | 2026-08-10 08:44 | 2026-08-10 09:19 | 35 | 0.5833 |   |
| W26-1846 | 220-2615 | 80 | Final test, label, log | 2026-08-10 09:34 | 2026-08-10 09:44 | 10 | 0.1667 |   |
| W26-1846 | 220-2616 | 10 | Kit and clean optics | 2026-08-06 06:10 | 2026-08-06 06:33 | 23 | 0.3833 |   |
| W26-1846 | 220-2616 | 20 | Bond mirrors to mounts | 2026-08-06 07:03 | 2026-08-06 07:21 | 18 | 0.3 |   |
| W26-1846 | 220-2616 | 25 | Cure hold, mirrors | 2026-08-06 07:21 | 2026-08-07 07:49 | 0 | 24.4667 |   |
| W26-1846 | 220-2616 | 30 | Install laser and mirrors, align | 2026-08-07 07:49 | 2026-08-07 08:39 | 50 | 0.8333 |   |
| W26-1846 | 220-2616 | 40 | Bond filter and windows | 2026-08-07 09:29 | 2026-08-07 09:52 | 23 | 0.3833 |   |
| W26-1846 | 220-2616 | 45 | Cure hold, filter and windows | 2026-08-07 09:52 | 2026-08-10 06:11 | 0 | 68.3167 |   |
| W26-1846 | 220-2616 | 50 | Leak check | 2026-08-10 06:11 | 2026-08-10 06:21 | 10 | 0.1667 |   |

… (183 more rows in the original file)

## ECR-26-047\_LPH-220\_optics\_cost-down.docx

[Open the file](output/ECR-26-047_LPH-220_optics_cost-down.docx) · Word document, 43 KB

| **ECR no.**     | ECR-26-047                                 | **Date**       | 09/16/2026         |
|-----------------|--------------------------------------------|----------------|--------------------|
| **Originator**  | Emeka                                      | **Department** |                    |
| **Product**     | LPH-220 Laser Profile Head, 220-0000 Rev F | **Board date** | 09/17/2026         |
| **Change type** | ☒ Cost ☒ Process ☐ Quality ☐ Safety        | **Priority**   | ☒ Routine ☐ Urgent |

#### 1. Request in brief

What changes, why, and what it saves. Five lines or fewer.

| Change both mirrors, both windows and the filter to lower-cost parts. Cure the mirror epoxy in the oven, and bond the windows and filter with UV adhesive. Saves \$304.00 a head, \$72,960 a year, for \$3,530 one time. Cure waiting drops from 63.6 h to 2.0 h a head. All optical limits are expected to be met, but the changes have not been tested together, so release waits for three first-article heads. The board is also asked to approve \$13,192 of orders on 09/18/2026. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 2. Proposed changes

One row per part or process step. New part numbers are assigned by document control.

[TABLE]

#### 3. Options considered and not chosen

| **Option**                                 | **Reason not chosen**                                                                                                                                  |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| M2 aluminum mirror, \$27.80                | Too little light. 25.4 mW at target with a minimum module, limit 26.0, and 0.65 efficiency, limit 0.75. Measured 25.9 mW in T-07 with a 30.4 mW module |
| M3 dielectric mirror, \$68.00              | Meets the spec, but costs \$53.00 more a head than M1 for light the head does not need                                                                 |
| W2 uncoated window, \$11.25                | Ghost line 11 counts, limit 5. Efficiency 0.72, limit 0.75                                                                                             |
| W3 V-coat window, \$49.50                  | Meets the spec with the lowest ghost line, 1 count, but costs \$26.60 more a head than W1. Use it if the first articles show a high ghost line         |
| F2 stock filter, 10 nm wide, \$71.00       | Works at 25 °C but not warm. Signal fell from 173 counts to 8 at 50 °C because the laser drifts out of its band                                        |
| F3 present filter, requoted, \$146.00      | Meets the spec, but costs \$68.00 more a head than F1                                                                                                  |
| UV adhesive on the mirrors                 | Pointing shift 154 to 175 µrad, limit 100. The coating blocks the light and the middle stays wet                                                       |
| Oven-cured epoxy on the windows and filter | Not tried. The laser is already in the head at Op 40, and its limit is 50 °C. The oven runs at 65 °C                                                   |

#### 4. Check against requirements

List each requirement the change could affect. Give the expected result with all changes together, and say whether it is measured or calculated.

| **Spec item**                                      | **Limit**         | **Now**                      | **With change**       | **Measured or calculated**        | **Meets?** |
|----------------------------------------------------|-------------------|------------------------------|-----------------------|-----------------------------------|------------|
| 4.1 Laser at target                                | 26.0 to 32.0 mW   | 28.9 to 31.0                 | 28.7 to 30.8          | Calculated                        | Yes        |
| 4.2 Optical efficiency, worst wavelength and angle | 0.75 min          | 0.86                         | 0.83                  | Calculated from measured parts    | Yes        |
| 4.3 Laser line width                               | 115 µm max        | 104                          | 106                   | Calculated                        | Yes        |
| 4.4 Mirror flatness on mount                       | λ/3 (0.33) max    | 0.11                         | 0.24                  | Measured. Recheck after oven cure | Yes        |
| 4.5 Window wavefront                               | λ/2 (0.50) max    | 0.10                         | 0.23                  | Measured                          | Yes        |
| 4.6 Ghost line                                     | 5 counts max      | 2                            | 3                     | Calculated                        | Yes        |
| 4.7 Room light leakage                             | 12 counts max     | 7                            | 8                     | Calculated                        | Yes        |
| 4.8 Height repeatability, 3 sigma                  | 2.0 µm max        | 1.2                          | 1.2                   | Calculated                        | Yes        |
| 4.9 Mirror pointing shift                          | 100 µrad max      | 39 (N-BK7 mirror, 24 h cure) | 41                    | Measured                          | Yes        |
| 4.10 Window seal, pressure loss                    | 1.0 kPa max       | 0.3 each, 0.6 for two        | 0.4 each, 0.8 for two | Measured each, then added         | Yes        |
| 4.11 Outside window surface                        | Moderate abrasion | Coated                       | Coated                | Supplier data, plus 50-wipe test  | Yes        |

#### 5. Cost and time

|                                       | **Now**        | **With change** | **Difference** |
|---------------------------------------|----------------|-----------------|----------------|
| Material, \$ per head                 | \$2,301.15     | \$2,004.59      | −\$296.56      |
| Labor, \$ per head                    | \$207.14       | \$199.70        | −\$7.44        |
| Total, \$ per head                    | **\$2,508.29** | **\$2,204.29**  | **−\$304.00**  |
| Annual, \$ (2027 forecast)            | \$601,990      | \$529,030       | −\$72,960      |
| Cure waiting, hours per head          | 63.6           | 2.0             | −61.6          |
| Bench start to finish, hours per head | 70.0           | 8.3             | −61.7          |

| **One-time cost, \$**  | \$3,530 (lamp kit \$3,180, coating setup \$350) | **Payback, weeks** | 2.5 at the 2027 build rate                                 |
|------------------------|-------------------------------------------------|--------------------|------------------------------------------------------------|
| **First-year net, \$** | \$69,430 (2027)                                 | **Price basis**    | 60 heads per release: 120 mirrors, 120 windows, 60 filters |

#### 6. Existing stock and timing

| **Part no.**    | **On hand plus on order** | **Use up, rework or scrap**                       | **Runs out**                     | **Order new by**                                             | **Change effective**                 |
|-----------------|---------------------------|---------------------------------------------------|----------------------------------|--------------------------------------------------------------|--------------------------------------|
| 118-0422 mirror | 64 + 0                    | Use up, with the present 24 h cure                | After 32 heads, about 11/17/2026 | 120 pcs on 09/18/2026                                        | About 11/18/2026                     |
| 118-0450 window | 96 + 0                    | Use up. Keep both windows in a head the same type | After 48 heads, about 12/11/2026 | 120 pcs on 09/18/2026. First articles need them              | About 12/14/2026                     |
| 118-0467 filter | 18 + 30                   | Use up, including the 30 due 10/02/2026           | After 48 heads, about 12/11/2026 | 3 pcs by 10/23/2026 for first articles. 60 pcs on 11/16/2026 | About 12/14/2026                     |
| 905-0021 epoxy  | 850 g + 0                 | Keep. Still used on mirrors, LPH-110 and BLK-40   | Does not run out                 | UV adhesive and lamp kit on 09/18/2026                       | Oven and UV bonding about 11/18/2026 |

#### 7. Documents to update

| **Document**                      | **Change needed**                                                                                                                                                                                                               |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 220-0000 Rev F                    | New mirror, window and filter numbers. Add UV adhesive, 0.6 mL. Epoxy from 4.0 g to 1.6 g                                                                                                                                       |
| 118-0422, 118-0450, 118-0467      | New drawings under new numbers. Proposed limits: mirror reflectance 0.97 min, window transmission 0.98 min, filter transmission 0.88 min from 653 to 670 nm at 0 to 6°. Suppliers to agree. Old drawings go inactive at run-out |
| WI-220-20 Rev D                   | Oven cure and cool-down for N-BK7 mirrors, 12 mounts per load. Zerodur mirrors stay on the 24 h cure                                                                                                                            |
| WI-220-40 Rev D                   | UV bonding: 60 s per bond line, lamp aimed at the open rim of the filter cell, lamp power check, UV eyewear                                                                                                                     |
| WI-220-60 Rev E                   | Focus setting for N-BK7 windows                                                                                                                                                                                                 |
| RT-220 Rev G                      | Op 20 to 19.8 min, Op 25 to 2.0 h, Op 40 to 16.0 min. Remove Op 45                                                                                                                                                              |
| SL-220 Rev B                      | New spare numbers. A head in the field that gets a new window must be refocused and calibrated                                                                                                                                  |
| SP-220-OPT Rev C, TP-220-01 Rev E | No change. The limits and the final test stay as they are                                                                                                                                                                       |

#### 8. Verification before release

Builds, tests and pass limits, and who does them.

[TABLE]

#### 9. Risks and open points

[TABLE]

#### 10. Board decision

| **Role**                  | **Name**           | **Decision** | **Signature** | **Date** |
|---------------------------|--------------------|--------------|---------------|----------|
| Design engineering        | Christian Matthews |              |               |          |
| Manufacturing engineering | Keisha Lawrence    |              |               |          |
| Quality                   | Charlotte Phillips |              |               |          |
| Finance                   | Beverly Jenkins    |              |               |          |
