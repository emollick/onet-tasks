# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2514\_Deliverable\_2-2\_Backup\_Workbook.xlsx

[Open the file](output/2514_Deliverable_2-2_Backup_Workbook.xlsx) · Excel workbook, 280 KB

**Sheet: README**

| Community Profile (Deliverable 2.2, Chapter 2): backup workbook |   |   |
|---|---|---|
| Loma Serena Parks, Recreation &amp; Open Space Master Plan. Islais project no. 2514. January 2026. |   |   |
| How to check a number |   |   |
| Start at the sheet with the table or figure number (gold tabs). Its cells are formulas that point to a calculation sheet (teal tabs), which points to the source data (gray tabs). Source sheets are copied unchanged from the files the project team received. |   |   |
| Blue text = typed input. Green text = link to a calculation sheet. Shaded cells = results used in the chapter. The Checks sheet (red tab) ties the totals together. |   |   |
| All margins of error (MOE) are at the 90 percent confidence level. Change is called a change only if it is larger than its own MOE. Otherwise the chapter says it held about steady. |   |   |
| Sheet | What it holds | Feeds |
| T2-1 | Table 2-1. City and county population by decennial census, 1980 to 2020 | Printed in the chapter |
| F2-1 | Figure 2-1. Population growth by decade, city and county | Printed in the chapter |
| F2-2 | Figure 2-2. Annual population estimates, 2010 to 2025 | Printed in the chapter |
| T2-2 | Table 2-2. Housing stock and household size, 2010 to 2025 | Printed in the chapter |
| F2-3 | Figure 2-3. Age of City residents, 2010-2014 and 2019-2023 | Printed in the chapter |
| T2-3 | Table 2-3. Age of residents by planning area, 2019-2023, and change since 2010-2014 | Printed in the chapter |
| F2-4 | Figure 2-4. Race and ethnicity, 2010-2014 and 2019-2023 | Printed in the chapter |
| T2-4 | Table 2-4. Race and ethnicity by planning area, 2019-2023, and change since 2010-2014 | Printed in the chapter |
| T2-5 | Table 2-5. Language spoken at home and limited English speaking households, 2019-2023 | Printed in the chapter |
| T2-6 | Table 2-6. Household characteristics by planning area, 2019-2023, and change since 2010-2014 | Printed in the chapter |
| F2-5 | Figure 2-5. Median household income in 2023 dollars, with margins of error | Printed in the chapter |
| T2-7 | Table 2-7. Median household income in 2023 dollars | Printed in the chapter |
| T2-8 | Table 2-8. Planning areas side by side | Printed in the chapter |
| T2-9 | Table 2-9. Projected population, 2025 to 2040 | Printed in the chapter |
| F2-6 | Figure 2-6. Projected population by planning area | Printed in the chapter |
| T2-10 | Table 2-10. Parkland that counts toward the standard, in acres | Printed in the chapter |
| T2-11 | Table 2-11. Developed park acres per 1,000 residents, and acres needed to meet the standard | Printed in the chapter |
| F2-7 | Figure 2-7. Developed park acres per 1,000 residents against the 3.0 standard | Printed in the chapter |
| Text\_Figures | Figures quoted in the text only | Text |
| Calc\_Population | ACS population change, 2025 split by planning area, persons per acre | T2-8, T2-9 |
| Calc\_Shares | Age, race and ethnicity, household shares: MOEs and tests | T2-3, T2-4, T2-6, T2-8, F2-3, F2-4 |
| Calc\_Language | Household language, limited English | T2-5, T2-8 |
| Calc\_Income | Median income in 2023 dollars, test, cross-check | T2-7, T2-8, F2-5 |
| Calc\_Income\_2014 | Planning area medians from brackets, with test against published medians | Calc\_Income |
| Calc\_Income\_2023 | Same, 2019-2023 | Calc\_Income |
| Calc\_Compare | Planning area against planning area tests | Text |
| Calc\_Growth | Projection | T2-9, F2-6, T2-11 |
| Calc\_Parks | Acres counted, rates, acres needed | T2-10, T2-11, F2-7 |
| Area\_2014 | ACS tables added up to planning areas | Calc\_Shares, Calc\_Population |
| Area\_2023 | Same, 2019-2023 | Calc\_Shares, Calc\_Language, Calc\_Population |
| Checks | Tie-outs |   |
| In\_Memo | Growth and parkland inputs from the City memo | Calc\_Growth, Calc\_Parks |
| In\_Decennial, In\_DOF\_E4, In\_DOF\_E5 | Census and Department of Finance files | T2-1, T2-2, F2-1, F2-2 |
| In\_Parks, In\_Crosswalk | Park inventory (12/2025), tract to planning area crosswalk | Calc\_Parks, Calc\_Population |
| ACS\_Notes and B/C tables | ACS extracts pulled 1/8/2026 | Area\_2014, Area\_2023 |
| Judgment calls and limits |   |   |
| Planning area incomes are derived. The method reproduces the 21 published City and tract medians to within 2 percent, but its MOEs run wider than the published ones. Wider MOEs make "real change" harder to claim. Waterfront income is a close call (Calc\_Income, cross-check). |   |   |
| When several zero estimates are added, the Census Bureau suggests using only the largest of their MOEs. This workbook uses them all, which makes the MOEs slightly wider. |   |   |
| Some published MOEs for total population at the tract level differ slightly between tables (B01001 and B03002). Each share uses the MOEs from its own table. |   |   |
| A few share tests are close to the line. Calc\_Shares column AA shows where the answer depends on which Census Bureau MOE formula is used. The formula for shares is the one the chapter follows. |   |   |
| With this many tests at 90 percent confidence, a few small changes will pass by chance. The chapter leads only with changes that are large or that show up in several places. |   |   |
| Race: the Census Bureau changed how it asks and codes race starting in 2020. Part of the rise in Two or More Races and Some Other Race, and part of the fall in White, comes from that change. |   |   |

**Sheet: T2-1**

| Table 2-1. City and county population by decennial census, 1980 to 2020 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: U.S. Census Bureau, decennial census, 1980 to 2020. |   |   |   |   |   |
| Census year | Loma Serena | Change from prior census | Contra Costa County | Change from prior census | City as share of county |
| 1980 | 14206 | n/a | 656380 | n/a | 0.0216 |
| 1990 | 22391 | 0.5762 | 803732 | 0.2245 | 0.0279 |
| 2000 | 30948 | 0.3822 | 948816 | 0.1805 | 0.0326 |
| 2010 | 35612 | 0.1507 | 1049025 | 0.1056 | 0.0339 |
| 2020 | 38412 | 0.0786 | 1165927 | 0.1114 | 0.0329 |

**Sheet: F2-1**

| Figure 2-1. Population growth by decade, city and county |   |   |
|---|---|---|
| Source: U.S. Census Bureau, decennial census, 1980 to 2020. |   |   |
| Decade | Loma Serena | Contra Costa County |
| 1980s | 0.5762 | 0.2245 |
| 1990s | 0.3822 | 0.1805 |
| 2000s | 0.1507 | 0.1056 |
| 2010s | 0.0786 | 0.1114 |

**Sheet: F2-2**

| Figure 2-2. Annual population estimates, 2010 to 2025 |   |   |   |
|---|---|---|---|
| Source: California Department of Finance, Demographic Research Unit, Reports E-4/E-8 (2010 to 2020) and E-5 (2020 to 2025, May 2025). |   |   |   |
| The two series are not continuous. The January 1, 2020 figure (old benchmark) and the April 1, 2020 count (new benchmark) differ because the census reset the base, not because residents left. |   |   |   |
| Date | Series | Population | Change from prior line, same series |
| 4/1/2010 | 2010 census benchmark (E-4/E-8) | 35612 |   |
| 1/1/2011 | 2010 census benchmark (E-4/E-8) | 35760 | 148 |
| 1/1/2012 | 2010 census benchmark (E-4/E-8) | 35988 | 228 |
| 1/1/2013 | 2010 census benchmark (E-4/E-8) | 36275 | 287 |
| 1/1/2014 | 2010 census benchmark (E-4/E-8) | 36590 | 315 |
| 1/1/2015 | 2010 census benchmark (E-4/E-8) | 36981 | 391 |
| 1/1/2016 | 2010 census benchmark (E-4/E-8) | 37402 | 421 |
| 1/1/2017 | 2010 census benchmark (E-4/E-8) | 37816 | 414 |
| 1/1/2018 | 2010 census benchmark (E-4/E-8) | 38144 | 328 |
| 1/1/2019 | 2010 census benchmark (E-4/E-8) | 38402 | 258 |
| 1/1/2020 | 2010 census benchmark (E-4/E-8) | 38655 | 253 |
| 4/1/2020 | 2020 census benchmark (E-5) | 38412 |   |
| 1/1/2021 | 2020 census benchmark (E-5) | 38251 | -161 |
| 1/1/2022 | 2020 census benchmark (E-5) | 37986 | -265 |
| 1/1/2023 | 2020 census benchmark (E-5) | 38079 | 93 |
| 1/1/2024 | 2020 census benchmark (E-5) | 38420 | 341 |
| 1/1/2025 | 2020 census benchmark (E-5) | 38826 | 406 |

**Sheet: T2-2**

| Table 2-2. Housing stock and household size, 2010 to 2025 |   |   |   |   |
|---|---|---|---|---|
| Source: California Department of Finance, Demographic Research Unit, Reports E-4/E-8 (2010 to 2020) and E-5 (2020 to 2025, May 2025). |   |   |   |   |
| Vacancy change is in percentage points. |   |   |   |   |
| Measure | April 1, 2010 (census) | April 1, 2020 (census) | January 1, 2025 (estimate) | Change, 2010 to 2025 |
| Total population | 35612 | 38412 | 38826 | 3214 |
| Total housing units | 13402 | 14331 | 14721 | 1319 |
| Single detached | 8259 | 8928 | 9122 | 863 |
| Single attached | 1240 | 1346 | 1388 | 148 |
| Two to four units | 1105 | 1120 | 1142 | 37 |
| Five or more units | 2610 | 2751 | 2883 | 273 |
| Mobile homes | 188 | 186 | 186 | -2 |
| Vacancy rate | 0.052 | 0.043 | 0.043 | -0.9 |
| Persons per household | 2.77 | 2.77 | 2.73 | -0.04 |

**Sheet: F2-3**

| Figure 2-3. Age of City residents, 2010-2014 and 2019-2023 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, table B01001. |   |   |   |   |   |   |
| Age group | 2010-14 share | 2010-14 MOE | 2019-23 share | 2019-23 MOE | Change | Real? |
| Under 5 | 0.0658 | 0.0067 | 0.051 | 0.0061 | -1.5 | Yes |
| 5 to 9 | 0.0637 | 0.0071 | 0.0587 | 0.0068 | Steady | No |
| 10 to 17 | 0.1127 | 0.0092 | 0.1104 | 0.0092 | Steady | No |
| 18 to 34 | 0.2201 | 0.0132 | 0.2064 | 0.0133 | Steady | No |
| 35 to 54 | 0.2955 | 0.0164 | 0.2789 | 0.015 | Steady | No |
| 55 to 64 | 0.1197 | 0.01 | 0.1215 | 0.01 | Steady | No |
| 65 to 74 | 0.0718 | 0.0076 | 0.1014 | 0.0088 | +3.0 | Yes |
| 75 and over | 0.0507 | 0.0065 | 0.0717 | 0.0079 | +2.1 | Yes |

**Sheet: T2-3**

| Table 2-3. Age of residents by planning area, 2019-2023, and change since 2010-2014 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, table B01001. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Steady" = change is inside the margin of error at 90 percent confidence. The chapter prints the 2019-23 share, its MOE and the change. The 2010-14 shares are here for reference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | City: 2010-14 share | City: 2019-23 share | City: MOE | City: change as printed (points) | Old Town: 2010-14 share | Old Town: 2019-23 share | Old Town: MOE | Old Town: change as printed (points) | Creekside: 2010-14 share | Creekside: 2019-23 share | Creekside: MOE | Creekside: change as printed (points) | Ridgeview: 2010-14 share | Ridgeview: 2019-23 share | Ridgeview: MOE |
| Under 5 | 0.0658 | 0.051 | 0.0061 | -1.5 | 0.0548 | 0.0483 | 0.0161 | Steady | 0.0776 | 0.0662 | 0.015 | Steady | 0.072 | 0.0413 | 0.0124 |
| 5 to 9 | 0.0637 | 0.0587 | 0.0068 | Steady | 0.0616 | 0.0579 | 0.0165 | Steady | 0.0628 | 0.0675 | 0.014 | Steady | 0.0826 | 0.0626 | 0.0152 |
| 10 to 17 | 0.1127 | 0.1104 | 0.0092 | Steady | 0.0927 | 0.0934 | 0.022 | Steady | 0.1194 | 0.1175 | 0.0184 | Steady | 0.1473 | 0.1393 | 0.0222 |
| 18 to 34 | 0.2201 | 0.2064 | 0.0133 | Steady | 0.2828 | 0.2618 | 0.0339 | Steady | 0.241 | 0.2306 | 0.025 | Steady | 0.1622 | 0.149 | 0.0236 |
| 35 to 54 | 0.2955 | 0.2789 | 0.015 | Steady | 0.3009 | 0.2811 | 0.035 | Steady | 0.295 | 0.2687 | 0.0261 | Steady | 0.3102 | 0.3129 | 0.0308 |
| 55 to 64 | 0.1197 | 0.1215 | 0.01 | Steady | 0.1124 | 0.1048 | 0.0232 | Steady | 0.1066 | 0.1083 | 0.018 | Steady | 0.1205 | 0.1251 | 0.0218 |
| 65 to 74 | 0.0718 | 0.1014 | 0.0088 | +3.0 | 0.054 | 0.0816 | 0.02 | +2.8 | 0.0591 | 0.0824 | 0.0161 | +2.3 | 0.0662 | 0.11 | 0.0204 |
| 75 and over | 0.0507 | 0.0717 | 0.0079 | +2.1 | 0.0408 | 0.0711 | 0.0201 | +3.0 | 0.0385 | 0.0589 | 0.0142 | +2.0 | 0.039 | 0.0597 | 0.015 |
| All under 18 | 0.2422 | 0.22 | 0.013 | -2.2 | 0.2091 | 0.1996 | 0.0305 | Steady | 0.2598 | 0.2511 | 0.0256 | Steady | 0.302 | 0.2432 | 0.0282 |
| All 65 and over | 0.1226 | 0.1732 | 0.0119 | +5.1 | 0.0948 | 0.1528 | 0.0277 | +5.8 | 0.0976 | 0.1412 | 0.0208 | +4.4 | 0.1052 | 0.1697 | 0.0247 |

… (more columns in the original file)

**Sheet: F2-4**

| Figure 2-4. Race and ethnicity, 2010-2014 and 2019-2023 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, table B03002. |   |   |   |   |   |   |   |
| Area | Period | Hispanic or Latino (of any race) | White | Asian | Black or African American | All other groups combined | Sum |
| City | 2010-14 | 0.2744 | 0.4301 | 0.17 | 0.0763 | 0.0492 | 1 |
| City | 2019-23 | 0.2989 | 0.3494 | 0.2115 | 0.0698 | 0.0705 | 1 |
| Old Town | 2010-14 | 0.3793 | 0.3751 | 0.1124 | 0.0891 | 0.044 | 1 |
| Old Town | 2019-23 | 0.4028 | 0.314 | 0.136 | 0.078 | 0.0692 | 1 |
| Creekside | 2010-14 | 0.3506 | 0.3286 | 0.1695 | 0.0974 | 0.0539 | 1 |
| Creekside | 2019-23 | 0.3935 | 0.2532 | 0.1978 | 0.0849 | 0.0707 | 1 |
| Ridgeview | 2010-14 | 0.1467 | 0.5113 | 0.2425 | 0.0461 | 0.0534 | 1 |
| Ridgeview | 2019-23 | 0.1708 | 0.3875 | 0.3163 | 0.0484 | 0.077 | 1 |
| Waterfront | 2010-14 | 0.1619 | 0.6095 | 0.1303 | 0.0597 | 0.0386 | 1 |
| Waterfront | 2019-23 | 0.1846 | 0.5478 | 0.1436 | 0.0652 | 0.0589 | 1 |

**Sheet: T2-4**

| Table 2-4. Race and ethnicity by planning area, 2019-2023, and change since 2010-2014 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, table B03002. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Steady" = change is inside the margin of error at 90 percent confidence. The chapter prints the 2019-23 share, its MOE and the change. The 2010-14 shares are here for reference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All groups other than Hispanic or Latino are people who are not Hispanic or Latino. The last row adds up the four smallest groups for Figure 2-4 and is not printed in the table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | City: 2010-14 share | City: 2019-23 share | City: MOE | City: change as printed (points) | Old Town: 2010-14 share | Old Town: 2019-23 share | Old Town: MOE | Old Town: change as printed (points) | Creekside: 2010-14 share | Creekside: 2019-23 share | Creekside: MOE | Creekside: change as printed (points) | Ridgeview: 2010-14 share | Ridgeview: 2019-23 share | Ridgeview: MOE |
| Hispanic or Latino (of any race) | 0.2744 | 0.2989 | 0.0135 | +2.4 | 0.3793 | 0.4028 | 0.018 | Steady | 0.3506 | 0.3935 | 0.0202 | +4.3 | 0.1467 | 0.1708 | 0.0216 |
| White | 0.4301 | 0.3494 | 0.0147 | -8.1 | 0.3751 | 0.314 | 0.0286 | -6.1 | 0.3286 | 0.2532 | 0.0208 | -7.5 | 0.5113 | 0.3875 | 0.0218 |
| Asian | 0.17 | 0.2115 | 0.0126 | +4.1 | 0.1124 | 0.136 | 0.0217 | Steady | 0.1695 | 0.1978 | 0.0219 | Steady | 0.2425 | 0.3163 | 0.0264 |
| Black or African American | 0.0763 | 0.0698 | 0.0068 | Steady | 0.0891 | 0.078 | 0.019 | Steady | 0.0974 | 0.0849 | 0.0163 | Steady | 0.0461 | 0.0484 | 0.014 |
| Two or More Races | 0.0381 | 0.0585 | 0.0066 | +2.0 | 0.0315 | 0.0548 | 0.0168 | +2.3 | 0.039 | 0.0567 | 0.0134 | +1.8 | 0.0463 | 0.0663 | 0.0162 |
| Native Hawaiian and Other Pacific Islander | 0.0053 | 0.005 | 0.0022 | Steady | 0.0043 | 0.0044 | 0.0049 | Steady | 0.0086 | 0.0067 | 0.0048 | Steady | 0.0024 | 0.0049 | 0.0047 |
| Some Other Race | 0.0027 | 0.0053 | 0.0018 | +0.3 | 0.0051 | 0.0068 | 0.0059 | Steady | 0.0023 | 0.0061 | 0.0046 | Steady | 0.0023 | 0.0047 | 0.0045 |
| American Indian and Alaska Native | 0.0031 | 0.0017 | 0.001 | Steady | 0.0031 | 0.0031 | 0.0044 | Steady | 0.004 | 0.0013 | 0.0025 | Steady | 0.0023 | 0.0012 | 0.0026 |
| All other groups combined | 0.0492 | 0.0705 | 0.0073 | +2.1 | 0.044 | 0.0692 | 0.0187 | +2.5 | 0.0539 | 0.0707 | 0.0151 | Steady | 0.0534 | 0.077 | 0.0176 |

… (more columns in the original file)

**Sheet: T2-5**

| Table 2-5. Language spoken at home and limited English speaking households, 2019-2023 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2019-2023, table C16002. |   |   |   |   |   |   |   |   |   |   |
| Share of households | City: share | City: MOE | Old Town: share | Old Town: MOE | Creekside: share | Creekside: MOE | Ridgeview: share | Ridgeview: MOE | Waterfront: share | Waterfront: MOE |
| English only | 0.5893 | 0.0226 | 0.5586 | 0.0346 | 0.5146 | 0.0312 | 0.6 | 0.0367 | 0.7531 | 0.0216 |
| Spanish | 0.1795 | 0.0179 | 0.2522 | 0.0351 | 0.2465 | 0.0265 | 0.0918 | 0.024 | 0.0949 | 0.029 |
| Asian and Pacific Island languages | 0.146 | 0.0159 | 0.1255 | 0.026 | 0.1529 | 0.0233 | 0.1905 | 0.0314 | 0.0907 | 0.0281 |
| Other Indo-European languages | 0.0762 | 0.0132 | 0.0535 | 0.0182 | 0.0758 | 0.0188 | 0.1087 | 0.0239 | 0.0563 | 0.0215 |
| Other languages | 0.009 | 0.0049 | 0.0102 | 0.0096 | 0.0102 | 0.008 | 0.0089 | 0.0082 | 0.005 | 0.0088 |
| All limited English speaking households | 0.1115 | 0.016 | 0.1536 | 0.0305 | 0.1531 | 0.0267 | 0.0689 | 0.0211 | 0.0443 | 0.0233 |
| Limited English, Spanish | 0.0584 | 0.0118 | 0.0958 | 0.0227 | 0.0907 | 0.0196 | 0.0145 | 0.0104 | 0.0174 | 0.0134 |
| Limited English, Asian and Pacific Island languages | 0.0415 | 0.0097 | 0.0482 | 0.0189 | 0.0493 | 0.0161 | 0.0411 | 0.0147 | 0.0186 | 0.0141 |

**Sheet: T2-6**

| Table 2-6. Household characteristics by planning area, 2019-2023, and change since 2010-2014 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, tables B11005, B25003 and B08201. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Steady" = change is inside the margin of error at 90 percent confidence. The chapter prints the 2019-23 share, its MOE and the change. The 2010-14 shares are here for reference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | City: 2010-14 share | City: 2019-23 share | City: MOE | City: change as printed (points) | Old Town: 2010-14 share | Old Town: 2019-23 share | Old Town: MOE | Old Town: change as printed (points) | Creekside: 2010-14 share | Creekside: 2019-23 share | Creekside: MOE | Creekside: change as printed (points) | Ridgeview: 2010-14 share | Ridgeview: 2019-23 share | Ridgeview: MOE |
| Households with children under 18 | 0.3691 | 0.34 | 0.021 | Steady | 0.3163 | 0.2773 | 0.0341 | Steady | 0.429 | 0.3845 | 0.0354 | Steady | 0.4534 | 0.4376 | 0.0379 |
| Renter households | 0.3971 | 0.4184 | 0.021 | Steady | 0.6063 | 0.6399 | 0.0267 | Steady | 0.4445 | 0.4817 | 0.0318 | Steady | 0.1569 | 0.185 | 0.0315 |
| Owner households | 0.6029 | 0.5816 | 0.0219 | Steady | 0.3937 | 0.3601 | 0.0406 | Steady | 0.5555 | 0.5183 | 0.0294 | Steady | 0.8431 | 0.815 | 0.043 |
| Households without a vehicle | 0.0699 | 0.0671 | 0.0119 | Steady | 0.1284 | 0.1206 | 0.0283 | Steady | 0.0637 | 0.0613 | 0.0174 | Steady | 0.0168 | 0.0187 | 0.0109 |

… (more columns in the original file)

**Sheet: F2-5**

| Figure 2-5. Median household income in 2023 dollars, with margins of error |   |   |   |   |
|---|---|---|---|---|
| Source: U.S. Census Bureau, American Community Survey 5-year estimates, 2010-2014 and 2019-2023, tables B19013 and B19001. |   |   |   |   |
| Area | 2010-14 | MOE | 2019-23 | MOE |
| City | 92973 | 3631 | 113330 | 4527 |
| Old Town | 65000 | 9300 | 82600 | 10700 |
| Creekside | 87100 | 7900 | 109800 | 10600 |
| Ridgeview | 150700 | 17300 | 168100 | 21500 |
| Waterfront | 91000 | 13900 | 106600 | 14200 |

… (42 more sheets in the original file: T2-7, T2-8, T2-9, F2-6, T2-10, T2-11, F2-7, Text\_Figures, Calc\_Population, Calc\_Shares, Calc\_Language, Calc\_Income, Calc\_Income\_2014, Calc\_Income\_2023, Calc\_Compare, Calc\_Growth, Calc\_Parks, Area\_2014, Area\_2023, Checks, In\_Memo, In\_Decennial, In\_DOF\_E4, In\_DOF\_E5, In\_Parks, In\_Crosswalk, ACS\_Notes, B01001\_2014, B01001\_2023, B03002\_2014, B03002\_2023, B11005\_2014, B11005\_2023, B25003\_2014, B25003\_2023, B08201\_2014, B08201\_2023, B19001\_2014, B19001\_2023, B19013\_2014, B19013\_2023, C16002\_2023)

## 2514\_Deliverable\_2-2\_Community\_Profile\_Ch2.docx

[Open the file](output/2514_Deliverable_2-2_Community_Profile_Ch2.docx) · Word document, 675 KB

#### Key findings

##### Who lives here now, compared with ten years ago?

**Loma Serena is older.** Residents 65 and over went from 12 percent of the city to 17 percent, about 2,200 more people. The share of residents under 18 slipped from 24 to 22 percent, although the number of children held about steady.

**It is more diverse.** Hispanic or Latino residents went from 27 to 30 percent and Asian residents from 17 to 21 percent. White residents went from 43 to 35 percent. No group is a majority.

**Incomes rose faster than prices.** The median household income is \$113,330, up 22 percent after inflation.

**Some things did not change.** The shares of households that have children (34 percent), that rent (42 percent) and that have no vehicle (7 percent) all held about steady.

##### Which part of town is shortest on parks, today and in 2040?

**Old Town, both today and in 2040.** It has 1.40 acres of developed parkland per 1,000 residents, less than half the City standard of 3.0. By 2040 that falls to 1.24. Meeting the standard there would take 13.1 more acres today and 16.3 in 2040.

**Creekside is next.** It has 2.12 acres per 1,000 today and would have 1.97 in 2040.

**The Waterfront catches up, then falls behind again.** Waterfront Commons opens in 2028 and lifts the area from 2.42 to 3.24 in 2030. Growth then brings it down to 2.37 by 2040.

**Ridgeview meets the standard throughout.** It is the only area that does (3.57 today, 3.31 in 2040).

**Citywide, the figure is 2.44 today and 2.26 in 2040.** The population is projected to grow 15 percent, to 44,480, and nearly half of that growth is in the Waterfront.

“Now” is the 2019-2023 Census Bureau survey average and “ten years ago” is the 2010-2014 average. A change is reported only where it is larger than the survey’s margin of error. Parkland is counted under the City’s rules, described in “Parkland per resident.”

#### About this chapter

This chapter describes who lives in Loma Serena, how that has changed, how the city is expected to grow through 2040, and how much parkland there is for each resident. It reports conditions and projections only. Needs, priorities and recommendations come later in the plan.

Figures are given for the city and for the four General Plan planning areas: **Old Town**, which takes in downtown and the rail station blocks, **Creekside**, **Ridgeview** and the **Waterfront**. The base maps (Deliverable 2.1) show their boundaries.

##### How to read the changes

Most of the figures on age, race, households and income come from the American Community Survey (ACS), a Census Bureau sample survey. “Now” means the 2019-2023 average. “Ten years ago” means the 2010-2014 average. Because it is a sample, every figure has a margin of error, and margins are wide for a single planning area.

This chapter calls something a change only when it is larger than its margin of error at the 90 percent confidence level. Everything else is described as having held about steady, even where the two estimates are not identical. The tables print “Steady” in those cases.

#### Population growth

##### Growth since 1980

Loma Serena had 14,206 residents in 1980 and 38,412 in 2020, nearly three times as many. Growth has slowed every decade since the 1980s. From 2010 to 2020 the city grew 8 percent and Contra Costa County grew 11 percent, the first decade of the four in which the city grew more slowly than the county.

Table 2-1. City and county population by decennial census, 1980 to 2020

| Census year | Loma Serena | Change from prior census | Contra Costa County | Change from prior census |
|-------------|-------------|--------------------------|---------------------|--------------------------|
| 1980        | 14,206      |                          | 656,380             |                          |
| 1990        | 22,391      | 57.6%                    | 803,732             | 22.4%                    |
| 2000        | 30,948      | 38.2%                    | 948,816             | 18.1%                    |
| 2010        | 35,612      | 15.1%                    | 1,049,025           | 10.6%                    |
| 2020        | 38,412      | 7.9%                     | 1,165,927           | 11.1%                    |

Table 2-1. City and county population by decennial census, 1980 to 2020

Source: U.S. Census Bureau, decennial census, 1980 to 2020.

Figure 2-1. Population growth by decade, city and county

(picture: Column chart of percent population growth in each decade. 1980 to 1990: Loma Serena 58 percent, Contra Costa County 22 percent. 1990 to 2000: Loma Serena 38 percent, Contra Costa County 18 percent. 2000 to 2010: Loma Serena 15 percent, Contra Costa County 11 percent. 2010 to 2020: Loma Serena 8 percent, Contra Costa County 11 percent.)

Source: U.S. Census Bureau, decennial census, 1980 to 2020.

##### Growth since 2010

The California Department of Finance (DOF) estimates the population every January. Its figure for January 1, 2025 is 38,826, which is 9 percent above the 2010 census count. The city grew every year through 2019, lost a few hundred residents after the 2020 census, and has grown every year since January 2022. By January 2024 it was back to its 2020 census level.

Figure 2-2. Annual population estimates, 2010 to 2025

(picture: Line chart of City population in two separate series. The earlier series, built on the 2010 census, rises each year from 35,612 in April 2010 to 38,655 in January 2020. The current series, built on the 2020 census, starts at 38,412 in April 2020, dips to 37,986 in January 2022 and rises to 38,826 in January 2025.)

Source: California Department of Finance (DOF), Demographic Research Unit, Reports E-4/E-8 (2010 to 2020) and E-5 (2020 to 2025, May 2025). The vertical axis starts at 34,500. All figures are for January 1 except the two census counts (April 1).

The two lines in Figure 2-2 are separate on purpose. When the 2020 census came in about 240 below the earlier estimate, DOF started a new series from the new count. The step down between the lines is a correction, not people leaving.

Within the city, Ridgeview is where growth shows up. The ACS puts its population about 1,700 higher than ten years ago, a rise of 18 percent. The populations of Old Town, Creekside and the Waterfront held about steady.

##### Housing and household size

The city has 14,721 homes, 1,319 more than in 2010. About two-thirds of the added homes are single detached houses, which make up 62 percent of all homes. The average household has 2.73 people, slightly fewer than the 2.77 counted in 2010. Fewer homes are vacant.

Table 2-2. Housing stock and household size, 2010 to 2025

| Measure               | April 1, 2010 (census) | April 1, 2020 (census) | January 1, 2025 (estimate) | Change, 2010 to 2025 |
|-----------------------|------------------------|------------------------|----------------------------|----------------------|
| Total population      | 35,612                 | 38,412                 | 38,826                     | +3,214               |
| Total housing units   | 13,402                 | 14,331                 | 14,721                     | +1,319               |
| Single detached       | 8,259                  | 8,928                  | 9,122                      | +863                 |
| Single attached       | 1,240                  | 1,346                  | 1,388                      | +148                 |
| Two to four units     | 1,105                  | 1,120                  | 1,142                      | +37                  |
| Five or more units    | 2,610                  | 2,751                  | 2,883                      | +273                 |
| Mobile homes          | 188                    | 186                    | 186                        | −2                   |
| Vacancy rate          | 5.2%                   | 4.3%                   | 4.3%                       | −0.9 points          |
| Persons per household | 2.77                   | 2.77                   | 2.73                       | −0.04                |

Table 2-2. Housing stock and household size, 2010 to 2025

Source: California Department of Finance (DOF), Demographic Research Unit, Reports E-4/E-8 (2010 to 2020) and E-5 (2020 to 2025, May 2025).

#### Age

The age groups here follow the way recreation programs are usually set up: preschool, elementary school, middle and high school, young adults, mid-life, and three bands of older adults.

Figure 2-3. Age of City residents, 2010-2014 and 2019-2023

(picture: Column chart of the share of City residents in eight age groups, 2010-2014 and 2019-2023. Under 5: 7 percent, then 5 percent (fell). 5 to 9: 6 percent, then 6 percent (held about steady). 10 to 17: 11 percent, then 11 percent (held about steady). 18 to 34: 22 percent, then 21 percent (held about steady). 35 to 54: 30 percent, then 28 percent (held about steady). 55 to 64: 12 percent, then 12 percent (held about steady). 65 to 74: 7 percent, then 10 percent (rose). 75 and over: 5 percent, then 7 percent (rose).)

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, table B01001. The word under each age group is the result of the margin of error test.

**The city has aged.** The number of residents 65 and over rose from about 4,400 to about 6,600, up 49 percent. Both the 65 to 74 group and the 75 and over group grew.

**There are fewer very young children.** Residents under 5 went from about 2,400 to about 2,000. The number of residents under 18 as a whole held about steady, at roughly 8,400 now. Their share of the city slipped because the adult population grew around them.

**Aging shows up in three of the four areas.** The share of residents 65 and over rose from 9 to 15 percent in Old Town, from 10 to 14 percent in Creekside, and from 11 to 17 percent in Ridgeview. It held about steady in the Waterfront, which is still the oldest area by a clear margin at 28 percent. Bayview Care Center is in the Waterfront and is part of that figure.

**Ridgeview’s mix shifted toward adults.** Its under-18 share went from 30 to 24 percent, while the number of children there held about steady. The share is now about the same in Ridgeview and Creekside (25 percent), lower in Old Town (20 percent) and lowest in the Waterfront (13 percent).

Table 2-3. Age of residents by planning area, 2019-2023, and change since 2010-2014

[TABLE]

Table 2-3. Age of residents by planning area, 2019-2023, and change since 2010-2014

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, table B01001. ± is the margin of error. The second line is the change since 2010-2014 in percentage points. “Steady” means the change is inside the margin of error.

#### Race, ethnicity and language

##### Race and ethnicity

No racial or ethnic group is a majority in Loma Serena. White residents are 35 percent of the city, Hispanic or Latino residents 30 percent, Asian residents 21 percent, and Black or African American residents 7 percent. Another 6 percent are Two or More Races. Hispanic or Latino residents can be of any race. All other groups in this section count only people who are not Hispanic or Latino.

Since 2010-2014 the Hispanic or Latino and Asian shares have both risen and the White share has fallen. The Black or African American share held about steady. The White share fell in all four areas. Beyond that, the areas differ:

- Hispanic or Latino residents are the largest group in Old Town (40 percent) and Creekside (39 percent). The share rose in Creekside and held about steady in Old Town.

- Ridgeview changed the most. Its Asian share rose from 24 to 32 percent and its White share fell from 51 to 39 percent.

- The Waterfront is the one area with a majority group. White residents are 55 percent.

Part of the rise in Two or More Races, and part of the fall in White, comes from a change in method. In 2020 the Census Bureau changed how it asks about race and how it codes the answers.

Figure 2-4. Race and ethnicity, 2010-2014 and 2019-2023 (percent of residents)

(picture: Stacked bar chart with two bars, 2010-2014 and 2019-2023, for the City and each planning area. City 2010-14: Hispanic or Latino 27, White 43, Asian 17, Black or African American 8, all other groups 5. City 2019-23: Hispanic or Latino 30, White 35, Asian 21, Black or African American 7, all other groups 7. Old Town 2010-14: Hispanic or Latino 38, White 38, Asian 11, Black or African American 9, all other groups 4. Old Town 2019-23: Hispanic or Latino 40, White 31, Asian 14, Black or African American 8, all other groups 7. Creekside 2010-14: Hispanic or Latino 35, White 33, Asian 17, Black or African American 10, all other groups 5. Creekside 2019-23: Hispanic or Latino 39, White 25, Asian 20, Black or African American 8, all other groups 7. Ridgeview 2010-14: Hispanic or Latino 15, White 51, Asian 24, Black or African American 5, all other groups 5. Ridgeview 2019-23: Hispanic or Latino 17, White 39, Asian 32, Black or African American 5, all other groups 8. Waterfront 2010-14: Hispanic or Latino 16, White 61, Asian 13, Black or African American 6, all other groups 4. Waterfront 2019-23: Hispanic or Latino 18, White 55, Asian 14, Black or African American 7, all other groups 6.)")

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, table B03002. Not every difference between bars is a real change. See Table 2-4. Labels are rounded and may not add to 100.

Table 2-4. Race and ethnicity by planning area, 2019-2023, and change since 2010-2014

[TABLE]

Table 2-4. Race and ethnicity by planning area, 2019-2023, and change since 2010-2014

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, table B03002. ± is the margin of error. The second line is the change since 2010-2014 in percentage points. “Steady” means the change is inside the margin of error.

##### Language

In about 41 percent of households, residents speak a language other than English at home: Spanish in 18 percent, Asian and Pacific Island languages in 15 percent, and other Indo-European languages in 8 percent.

The Census Bureau counts a household as limited English speaking when no one aged 14 or over speaks English “very well.” About 1,560 households, 11 percent, are in that group. Roughly three-quarters of them live in Old Town and Creekside, where the share is 15 percent in each. About 820 of these households speak Spanish and about 580 speak an Asian or Pacific Island language.

Table 2-5. Language spoken at home and limited English speaking households, 2019-2023

| Share of households                     | City           | Old Town       | Creekside      | Ridgeview     | Waterfront    |
|-----------------------------------------|----------------|----------------|----------------|---------------|---------------|
| English only                            | 58.9% ±2.3     | 55.9% ±3.5     | 51.5% ±3.1     | 60.0% ±3.7    | 75.3% ±2.2    |
| Spanish                                 | 17.9% ±1.8     | 25.2% ±3.5     | 24.6% ±2.6     | 9.2% ±2.4     | 9.5% ±2.9     |
| Asian and Pacific Island languages      | 14.6% ±1.6     | 12.6% ±2.6     | 15.3% ±2.3     | 19.1% ±3.1    | 9.1% ±2.8     |
| Other Indo-European languages           | 7.6% ±1.3      | 5.3% ±1.8      | 7.6% ±1.9      | 10.9% ±2.4    | 5.6% ±2.2     |
| Other languages                         | 0.9% ±0.5      | 1.0% ±1.0      | 1.0% ±0.8      | 0.9% ±0.8     | 0.5% ±0.9     |
| **Limited English speaking households** | **11.1% ±1.6** | **15.4% ±3.0** | **15.3% ±2.7** | **6.9% ±2.1** | **4.4% ±2.3** |
| Speak Spanish                           | 5.8% ±1.2      | 9.6% ±2.3      | 9.1% ±2.0      | 1.4% ±1.0     | 1.7% ±1.3     |
| Speak Asian or Pacific Island languages | 4.2% ±1.0      | 4.8% ±1.9      | 4.9% ±1.6      | 4.1% ±1.5     | 1.9% ±1.4     |

Table 2-5. Language spoken at home and limited English speaking households, 2019-2023

Source: U.S. Census Bureau, ACS 5-year estimates, 2019-2023, table C16002. Current figures only, because the table was not published in this form for 2010-2014. ± is the margin of error.

#### Households

##### Children, tenure and vehicles

The makeup of households has held about steady over ten years, citywide and in every planning area. About 34 percent have children under 18, 42 percent rent, and 7 percent have no vehicle. The city has about 1,000 more households than it did, so about 700 more rent, even though the share is steady.

The planning areas differ from one another:

- Households with children are most common in Ridgeview (44 percent) and least common in the Waterfront (19 percent).

- Most Old Town households rent (64 percent). Creekside is close to even. In Ridgeview 82 percent own.

- About 940 households citywide have no vehicle. The Old Town share (12 percent) is higher than in Creekside or Ridgeview. Old Town and the Waterfront are too close to rank.

Table 2-6. Household characteristics by planning area, 2019-2023, and change since 2010-2014

[TABLE]

Table 2-6. Household characteristics by planning area, 2019-2023, and change since 2010-2014

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, tables B11005, B25003 and B08201. ± is the margin of error. The second line is the change since 2010-2014 in percentage points. “Steady” means the change is inside the margin of error.

##### Household income

The median household income is \$113,330, compared with \$92,973 ten years ago (both in 2023 dollars). That is 22 percent growth after inflation.

Income rose in Old Town and Creekside. Old Town’s median is still the lowest of the four, at about \$82,600. Ridgeview’s is the highest, at about \$168,100. In Ridgeview and the Waterfront, income held about steady after inflation: the current estimates are higher, but by less than the margin of error.

Table 2-7. Median household income in 2023 dollars

| Planning area | 2010-2014    | Margin of error | 2019-2023     | Margin of error | Change     |
|---------------|--------------|-----------------|---------------|-----------------|------------|
| Old Town      | \$65,000     | ±\$9,300        | \$82,600      | ±\$10,700       | +27.1%     |
| Creekside     | \$87,100     | ±\$7,900        | \$109,800     | ±\$10,600       | +26.0%     |
| Ridgeview     | \$150,700    | ±\$17,300       | \$168,100     | ±\$21,500       | Steady     |
| Waterfront    | \$91,000     | ±\$13,900       | \$106,600     | ±\$14,200       | Steady     |
| **City**      | **\$92,973** | **±\$3,631**    | **\$113,330** | **±\$4,527**    | **+21.9%** |

Table 2-7. Median household income in 2023 dollars

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, tables B19013 (City) and B19001 (planning areas). Adjusted with the Consumer Price Index (CPI-U). Planning area medians are calculated from income brackets and rounded to \$100.

Figure 2-5. Median household income in 2023 dollars, with margins of error

(picture: Column chart of median household income in 2023 dollars with margin of error bars. City: \$92,973 in 2010-2014 and \$113,330 in 2019-2023 (up 21.9%). Old Town: \$65,000 in 2010-2014 and \$82,600 in 2019-2023 (up 27.1%). Creekside: \$87,100 in 2010-2014 and \$109,800 in 2019-2023 (up 26.0%). Ridgeview: \$150,700 in 2010-2014 and \$168,100 in 2019-2023 (held about steady). Waterfront: \$91,000 in 2010-2014 and \$106,600 in 2019-2023 (held about steady).)

Source: U.S. Census Bureau, American Community Survey (ACS) 5-year estimates, 2010-2014 and 2019-2023, tables B19013 (City) and B19001 (planning areas). Thin bars show margins of error.

#### Planning area snapshots

Table 2-8. Planning areas side by side

| Measure                             | Old Town | Creekside | Ridgeview | Waterfront | City      |
|-------------------------------------|----------|-----------|-----------|------------|-----------|
| Population, January 1, 2025         | 8,210    | 13,410    | 11,410    | 5,790      | 38,826    |
| Persons per acre                    | 8.4      | 7.0       | 3.2       | 3.8        | 4.9       |
| Residents under 18                  | 20.0%    | 25.1%     | 24.3%     | 13.1%      | 22.0%     |
| Residents 65 and over               | 15.3%    | 14.1%     | 17.0%     | 28.3%      | 17.3%     |
| Hispanic or Latino                  | 40.3%    | 39.3%     | 17.1%     | 18.5%      | 29.9%     |
| White                               | 31.4%    | 25.3%     | 38.7%     | 54.8%      | 34.9%     |
| Asian                               | 13.6%    | 19.8%     | 31.6%     | 14.4%      | 21.1%     |
| Black or African American           | 7.8%     | 8.5%      | 4.8%      | 6.5%       | 7.0%      |
| Limited English speaking households | 15.4%    | 15.3%     | 6.9%      | 4.4%       | 11.1%     |
| Households with children            | 27.7%    | 38.5%     | 43.8%     | 18.8%      | 34.0%     |
| Renter households                   | 64.0%    | 48.2%     | 18.5%     | 37.1%      | 41.8%     |
| Households without a vehicle        | 12.1%    | 6.1%      | 1.9%      | 8.2%       | 6.7%      |
| Median household income             | \$82,600 | \$109,800 | \$168,100 | \$106,600  | \$113,330 |

Table 2-8. Planning areas side by side

Source: DOF, Report E-5, May 2025, divided among planning areas by share of 2019-2023 ACS population; General Plan planning area crosswalk (acres); U.S. Census Bureau, ACS 5-year estimates, 2019-2023. Acres are whole census tracts, including streets and open space. Planning area populations are rounded to the nearest 10. Margins of error are in Tables 2-3 to 2-7.

###### Old Town

The most densely settled area, with 8.4 people per acre. Most households rent, and the median income is the lowest of the four, though it has risen since 2010-2014. Hispanic or Latino residents are the largest group. The share of residents 65 and over has grown.

###### Creekside

The largest area by population. Renters and owners are close to evenly split, and more than a third of households have children. The Hispanic or Latino share and median income have both risen. The share of households with limited English is about the same as in Old Town.

###### Ridgeview

The area that grew over the past ten years, and the one whose racial and ethnic makeup changed most. It has the highest income, the highest share of owners and the highest share of households with children. The share of residents 65 and over has grown.

###### Waterfront

The smallest area by population today and the oldest. Fewer than one household in five has children. Apart from a lower White share, the age, race and household measures in this chapter held about steady here, and so did income. It is also where most change is expected next.

#### Growth to 2040

The City expects 2,550 new homes between 2025 and 2040. Loma Serena’s population would reach about 44,480, which is 5,650 more residents than today, or 15 percent. These are the City’s growth assumptions, consistent with the adopted Housing Element and the Waterfront Specific Plan.

**Nearly half of the growth is in the Waterfront.** Its population would rise 46 percent, from 5,790 to 8,440. Old Town would grow 13 percent, and Creekside and Ridgeview 8 percent each.

**The timing differs.** Half of Ridgeview’s new homes are expected by 2030. In the other three areas at least three-quarters come after 2030.

**New homes will look different from existing ones.** About 64 percent of the new homes are multifamily. Today most homes in the city are single detached houses.

Figure 2-6. Projected population by planning area, 2025 to 2040

(picture: Stacked column chart of population by planning area. 2025: City 38,826; Old Town 8,210, Creekside 13,410, Ridgeview 11,410, Waterfront 5,790. 2030: City 40,140; Old Town 8,430, Creekside 13,670, Ridgeview 11,870, Waterfront 6,170. 2035: City 42,400; Old Town 8,850, Creekside 14,020, Ridgeview 12,240, Waterfront 7,290. 2040: City 44,480; Old Town 9,270, Creekside 14,430, Ridgeview 12,330, Waterfront 8,440.)

Source: City of Loma Serena Planning Division, memorandum of December 18, 2025; DOF, Report E-5, May 2025; U.S. Census Bureau, ACS 5-year estimates, 2019-2023.

Table 2-9. Projected population, 2025 to 2040

| Planning area | 2025       | 2030       | 2035       | 2040       | Change, 2025 to 2040 | Percent change |
|---------------|------------|------------|------------|------------|----------------------|----------------|
| Old Town      | 8,210      | 8,430      | 8,850      | 9,270      | +1,060               | 12.9%          |
| Creekside     | 13,410     | 13,670     | 14,020     | 14,430     | +1,020               | 7.6%           |
| Ridgeview     | 11,410     | 11,870     | 12,240     | 12,330     | +920                 | 8.0%           |
| Waterfront    | 5,790      | 6,170      | 7,290      | 8,440      | +2,660               | 45.9%          |
| **City**      | **38,826** | **40,140** | **42,400** | **44,480** | **+5,650**           | **14.6%**      |

Table 2-9. Projected population, 2025 to 2040

Source: Same as Figure 2-6. Figures are rounded to the nearest 10, except the City total for 2025, so columns may not add.

The projection holds today’s population constant and adds the residents of new homes. It assumes 4 percent of new homes are vacant, and 3.10 people in each occupied single detached home, 2.75 in each townhome, 2.15 in each multifamily home and 1.50 in each accessory dwelling unit (ADU). It also adds 90 residents from 2035 for the approved Tidewater assisted living building in the Waterfront.

#### Parkland per resident

##### What counts

General Plan Policy PR-1.2 sets the standard: 3.0 acres of developed parkland per 1,000 residents, citywide and as a goal for each planning area. Under the City’s rules:

- The developed acres of City mini, neighborhood and community parks count in full if they are open to the public.

- School fields count at half their acreage, and only where a joint use agreement is in force. Lincoln Elementary, Arroyo Elementary and Ridge High fields count. The Delmar Middle School fields in Creekside no longer count because that agreement lapsed in June 2024.

- Waterfront Commons, a funded 6.0-acre park, opens in 2028. It counts from 2030 and not today. No other park acres are funded.

Open space, trail corridors and regional parkland are outside the standard. People value them, and there is a good deal: 293.8 acres of City open space and trail corridor (Serena Ridge, Alder Creek and Marsh Edge) and the 380-acre Carver Hills Regional Preserve, part of which is inside the city limits. None of these places is in Old Town.

Table 2-10. Parkland that counts toward the standard, in acres

| Planning area | City parks, developed acres | School fields at half credit | Counted today | Waterfront Commons | Counted from 2030 |
|---------------|-----------------------------|------------------------------|---------------|--------------------|-------------------|
| Old Town      | 10.0                        | 1.5                          | 11.5          | 0.0                | 11.5              |
| Creekside     | 26.2                        | 2.2                          | 28.4          | 0.0                | 28.4              |
| Ridgeview     | 35.3                        | 5.5                          | 40.8          | 0.0                | 40.8              |
| Waterfront    | 14.0                        | 0.0                          | 14.0          | 6.0                | 20.0              |
| **City**      | **85.5**                    | **9.2**                      | **94.7**      | **6.0**            | **100.7**         |

Table 2-10. Parkland that counts toward the standard, in acres

Source: City of Loma Serena Parks & Recreation, Park and Open Space Inventory, December 2025; Planning Division memorandum of December 18, 2025.

##### How each area measures up

**Old Town has the least parkland for its population now and in every projection year.** It falls from 1.40 acres per 1,000 residents to 1.24 by 2040. It is also furthest from the standard in acres: 13.1 short today and 16.3 short in 2040.

**Creekside is second.** Because it has the most residents, its shortfall in acres is nearly as large as Old Town’s: 11.8 today and 14.9 in 2040.

**The Waterfront meets the standard in 2030 but not in 2035 or 2040.** Waterfront Commons lifts it above 3.0. The homes that follow bring it to 2.74 in 2035 and 2.37 in 2040, slightly below where it is today.

**Ridgeview stays above the standard,** though its margin narrows as it grows.

**The city as a whole is below the standard in every year.** It is 21.8 acres short today and 32.7 short in 2040.

Figure 2-7. Developed park acres per 1,000 residents, against the 3.0 standard

(picture: Five small column charts, one for each planning area and one for the City, showing acres per 1,000 residents in 2025, 2030, 2035 and 2040 against a dashed line at the standard of 3.0. Old Town: 1.40, 1.36, 1.30, 1.24. Creekside: 2.12, 2.08, 2.03, 1.97. Ridgeview: 3.57, 3.44, 3.33, 3.31. Waterfront: 2.42, 3.24, 2.74, 2.37. City: 2.44, 2.51, 2.37, 2.26.)

Source: City of Loma Serena Parks & Recreation, Park and Open Space Inventory, December 2025; Planning Division memorandum of December 18, 2025; population from Table 2-9.

Table 2-11. Developed park acres per 1,000 residents, and acres needed to meet the standard

| Planning area | Rate 2025 | Rate 2030 | Rate 2035 | Rate 2040 | Acres needed 2025 | Acres needed 2030 | Acres needed 2035 | Acres needed 2040 |
|---------------|-----------|-----------|-----------|-----------|-------------------|-------------------|-------------------|-------------------|
| Old Town      | 1.40      | 1.36      | 1.30      | 1.24      | 13.1              | 13.8              | 15.0              | 16.3              |
| Creekside     | 2.12      | 2.08      | 2.03      | 1.97      | 11.8              | 12.6              | 13.7              | 14.9              |
| Ridgeview     | 3.57      | 3.44      | 3.33      | 3.31      | Meets             | Meets             | Meets             | Meets             |
| Waterfront    | 2.42      | 3.24      | 2.74      | 2.37      | 3.4               | Meets             | 1.9               | 5.3               |
| **City**      | **2.44**  | **2.51**  | **2.37**  | **2.26**  | **21.8**          | **19.7**          | **26.5**          | **32.7**          |

Table 2-11. Developed park acres per 1,000 residents, and acres needed to meet the standard

Source: Same as Figure 2-7. Rate is developed park acres per 1,000 residents. Rates are calculated from unrounded populations.

The city row is smaller than the sum of the shortfalls above it because Ridgeview’s extra acres offset part of the gap elsewhere. Counting only the areas that fall short, the total is 28.3 acres today and 36.5 acres in 2040.

These figures compare acres with people. They do not measure how far residents live from a park or what condition the parks are in.

#### Data and methods note

**Sources.** City and county population for 1980 to 2020 is from the decennial census. Annual population and housing estimates are from DOF Reports E-4/E-8 and E-5. Age, race and ethnicity, language, household and income figures are from ACS 5-year estimates for 2010-2014 and 2019-2023, two periods that do not overlap. Park acres are from the City’s December 2025 inventory. Growth assumptions and parkland rules are from the Planning Division memorandum of December 18, 2025.

**Planning areas.** Each planning area is a group of whole census tracts, and tract figures are added together. Tract 3956 in Ridgeview was split in two for the 2020 census. The whole tract is used for 2010-2014 and both halves for 2019-2023, so the area is the same in both periods.

**2025 population.** The City total is the DOF estimate for January 1, 2025. It is divided among planning areas by each area’s share of the 2019-2023 ACS population. The 2025 planning area figures are therefore estimates and are rounded to the nearest 10.

**Margins of error.** All margins of error are at the 90 percent confidence level. City margins are as published. Planning area margins combine the tract margins with the Census Bureau’s standard formulas. A change is called a change only if it is larger than its own margin of error. The same test is used when one planning area is compared with another. With this many comparisons, a few small differences will pass the test by chance, so the larger and more widespread changes deserve the most weight.

**Income.** Medians cannot be averaged. Each planning area median is worked out from the number of households in 16 income brackets. The same method comes within 2 percent of every published City and tract median. The Waterfront result is a close call: another way of calculating the margin of error, shown in the workbook, would just count its gain as real. Dollars for 2014 are converted to 2023 dollars with the CPI-U.

**Limits.** ACS figures are five-year averages, not a picture of one year, and the current set includes the pandemic years. The 2020-2024 ACS had not been released when this chapter was prepared. The change to the race question in 2020 affects comparisons over time. The projections depend on homes being built as assumed, and keep the number of people in existing homes the same, although household size has slipped slightly in recent years.

**Backup.** The accompanying Excel workbook holds the data, margins of error and calculations behind every table and figure, numbered to match.
