# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Northeast\_Site\_Backup.xlsx

[Open the file](output/Northeast_Site_Backup.xlsx) · Excel workbook, 57 KB

**Sheet: Summary**

| Northeast Philadelphia store: summary and price tester |   |   |   |   |   |
|---|---|---|---|---|---|
| Backup to the Real Estate Committee paper, August 20, 2026. To test a price, type it in the yellow row. Asking prices and the opening offer are yellow cells on the Inputs tab. |   |   |   |   |   |
| Answer | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| Address | 2248 Cottman Ave | 8114 Frankford Ave | 9245 Bustleton Ave | 3795 Aramingo Ave |   |
| RE-04 outcome | Hold | Decline | Acquire | Decline | Formula. Follows RE-04 s.5, tested at indicated value. |
| Site tests failed | None | S1 S2 S4 S6 | None | S3 | Site tests tab |
| Asking price | 2350000 | 985000 | 1895000 | 1640000 | Change on the Inputs tab |
| Indicated value | 1869000 | 922000 | 1727000 | 1644000 | Value tab. Median \$/SF of lot from closed sales times lot area. |
| Highest price that meets both cost tests | 1543000 | 1874000 | 1833000 | 1682000 | Costs tab, section 5 |
| Purchase authority to request | None | None | 1727000 | None | Lower of the two lines above, for a site marked Acquire |
| Opening offer | None | None | 1600000 | None | Change on the Inputs tab |
| All-in cost at indicated value | 3,640,143.91 | 2,268,029.58 | 3,149,918.53 | 3,242,181.16 | Limit \$3,400,000 |
| Annual occupancy cost at indicated value | 381315 | 238755 | 333094 | 340654 | Limit \$345,000 |
| Seller's 2026 tax bill | 26382 | 9255.48 | 19903.8 | 15347.4 | Real estate tax only |
| Our taxes, first full year, at indicated value | 67003.1 | 37642.9 | 59225.9 | 59173.7 | Real estate tax plus Use &amp; Occupancy tax |
| Try a price |   |   |   |   |   |
| Type any price in the yellow row. The cells start at indicated value. To reset, copy the figures from the Indicated value row above. |   |   |   |   |   |
| Price tester | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| Price to test | 1869000 | 922000 | 1727000 | 1644000 | Type here |
| Price per SF of lot | 75.9756 | 47.5258 | 54.1379 | 60.4412 |   |
| All-in cost | 3,640,143.91 | 2,268,029.58 | 3,149,918.53 | 3,242,181.16 | Costs tab, section 1 |
| C1: all-in cost within the limit | Fail | Pass | Pass | Pass |   |
| Our real estate tax | 37010.7 | 21263 | 32839.3 | 32811.3 |   |
| Our Use &amp; Occupancy tax | 29992.4 | 16379.9 | 26386.6 | 26362.4 |   |
| Annual occupancy cost | 381315 | 238755 | 333094 | 340654 |   |
| C2: occupancy cost within the limit | Fail | Pass | Pass | Pass |   |
| Price at or under indicated value | Pass | Pass | Pass | Pass |   |
| Site tests | Pass | Fail | Pass | Fail | Price does not change these |
| Can we buy at this price under RE-04? | No | No | Yes | No | Cottman shows Yes at \$1,543,000 or less. It is rated at indicated value, so it stays a Hold. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue figures are typed in from the source files. Everything else in the workbook is a formula. |   |   |   |   |   |
| RE-04 limits and rates | Value |   |   |   | Source |
| Committee date | 2026-08-20 |   |   |   | E. Powell, 08/17/2026 |
| C1 all-in cost limit | 3400000 |   |   |   | RE-04 s.4 |
| C2 annual occupancy cost limit | 345000 |   |   |   | RE-04 s.4 |
| Capital charge on all-in cost | 0.0825 |   |   |   | RE-04 s.4 |
| Construction contingency | 0.1 |   |   |   | RE-04 s.4 |
| Title, survey and legal, share of price | 0.0125 |   |   |   | RE-04 s.4 |
| Insurance and site upkeep, per year | 14000 |   |   |   | RE-04 s.4 |
| Share of Construction estimate added to price for the assessment | 0.5 |   |   |   | RE-04 s.4, before contingency |
| Realty transfer tax, City and State combined | 0.0458 |   |   |   | M. Wilson: 3.578% City + 1.000% State |
| Our share of the transfer tax | 0.5 |   |   |   | Even split by custom. To be written into the agreement. |
| Real estate tax rate, City and School District | 0.014 |   |   |   | M. Wilson: 0.6159% + 0.7839%. Same rate assumed for later years. |
| Use &amp; Occupancy tax rate | 0.0121 |   |   |   | M. Wilson. On the assessed value of space used for business. We use 100% of each property. |
| Use &amp; Occupancy credit, per property per year | 2000 |   |   |   | M. Wilson |
| Sales window, months before the Committee date | 24 |   |   |   | RE-04 s.3 |
| Lot size tolerance for comparable sales | 0.3333 |   |   |   | RE-04 s.3, "about one-third" |
| Round values and limits down to the nearest | 1000 |   |   |   | Presentation choice. Type 1 for unrounded. |
| S2 minimum two-way AADT | 18000 |   |   |   | RE-04 s.2 |
| S3 minimum near-side AADT if right in, right out only | 12000 |   |   |   | RE-04 s.2 |
| S4 minimum population within 3 miles | 125000 |   |   |   | RE-04 s.2 |
| S5 minimum household vehicles within 3 miles | 90000 |   |   |   | RE-04 s.2 |
| S6 minimum lot, SF | 20000 |   |   |   | RE-04 s.2 |
| S6 maximum lot, SF | 45000 |   |   |   | RE-04 s.2 |
| S6 minimum frontage, feet | 100 |   |   |   | RE-04 s.2 |
| S7 minimum driving miles to nearest company store | 2.5 |   |   |   | RE-04 s.2 |
| Site facts | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Source |
| Address | 2248 Cottman Ave | 8114 Frankford Ave | 9245 Bustleton Ave | 3795 Aramingo Ave | Site packet, 08/11/2026 |
| Asking price | 2350000 | 985000 | 1895000 | 1640000 | Site packet |
| Opening offer proposed |   |   | 1600000 |   | Proposed. About \$50 per SF of lot, just under the lowest qualifying Bustleton-area sale. |
| Lot, SF | 24600 | 19400 | 31900 | 27200 | Site packet, recorded plan |
| Frontage, feet | 164 | 97 | 145 | 136 | Site packet, recorded plan |
| Building, SF | 4100 | 8900 | 7400 | 5300 | Site packet |
| Market area for comparable sales | Cottman / Castor | Mayfair / Holmesburg | Upper Northeast | River Wards | Matched by ZIP to the closed sales file |
| Zoning district | CMX-3 | CMX-2 | CA-1 | CA-2 | P. Bishop, 08/07/2026 |
| Zoning route for tire and repair | Special exception | Use variance | By right | By right | P. Bishop, 08/07/2026 |
| Full-movement driveway most of the day? | Yes | Yes | Yes | No | Count report, Access tab. Cottman: the side street drive is full movement through the signal. Aramingo: right in, right out only. |
| OPA market value, tax year 2026 | 1884700 | 661200 | 1421900 | 1096400 | M. Wilson, 08/12/2026 |
| OPA market value, tax year 2027 (latest) | 2061300 | 688700 | 1583400 | 1512600 | M. Wilson, notices posted August 2026 |
| 2026 real estate tax bill | 26382 | 9255.48 | 19903.8 | 15347.4 | M. Wilson, Account status tab |
| 2026 balance unpaid | 0 | 9255.48 | 0 | 0 | M. Wilson. Frankford is principal only. Interest and penalty are running. |
| Driving miles to nearest company store | 2.7 | 4 | 4.9 | 3.8 | Store Operations, 08/06/2026 |

**Sheet: Site tests**

| Site tests S1 to S7 |   |   |   |   |   |
|---|---|---|---|---|---|
| RE-04 section 2. One failed test means Decline. |   |   |   |   |   |
| Test | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Requirement and note |
| S1 Zoning | Pass, with contingency | Fail | Pass | Pass | By right, or special exception with a zoning contingency. A use variance fails. |
| S2 Traffic volume | Pass | Fail | Pass | Pass | 18,000 two-way AADT |
| S3 Access | Pass | Pass | Pass | Fail | All movements most of the day, or 12,000 near-side AADT |
| S4 Population | Pass | Fail | Pass | Pass | 125,000 within 3 miles, level or rising to 2031 |
| S5 Vehicles | Pass | Pass | Pass | Pass | 90,000 household vehicles within 3 miles |
| S6 Lot | Pass | Fail | Pass | Pass | 20,000 to 45,000 SF and 100 feet of frontage. Frankford misses both. |
| S7 Spacing | Pass | Pass | Pass | Pass | 2.5 driving miles from the nearest company store |
| Tests failed | 0 | 4 | 0 | 1 |   |
| Which | None | S1 S2 S4 S6 | None | S3 |   |
| Figures behind the tests | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Source |
| Zoning district | CMX-3 | CMX-2 | CA-1 | CA-2 | Zoning letter |
| Zoning route | Special exception | Use variance | By right | By right | Zoning letter |
| Two-way AADT | 29411.7 | 14184.4 | 24635.4 | 25165.1 | Traffic tab |
| Full-movement driveway | Yes | Yes | Yes | No | Count report, Access tab |
| Near-side AADT | 14911.8 | 7205.65 | 12613.7 | 10844.5 | Traffic tab |
| Population within 3 miles, 2026 | 333900 | 227800 | 192400 | 291700 | Population tab |
| Population within 3 miles, 2031 | 342600 | 226350 | 196300 | 306800 | Population tab |
| Household vehicles within 3 miles | 131900 | 105400 | 108900 | 97700 | Population tab |
| Lot, SF | 24600 | 19400 | 31900 | 27200 | Site packet |
| Frontage, feet | 164 | 97 | 145 | 136 | Site packet |
| Driving miles to nearest store | 2.7 | 4 | 4.9 | 3.8 | Store Operations |

**Sheet: Value**

| Value from closed sales |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RE-04 section 3. Median price per SF of lot from qualifying sales, times the lot area of the site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Address | Market area | Closed | Sale price | Lot SF | Zoning | Property at sale | Remarks | \$/SF of lot | Sale type | In 24-month window | Market and zoning match | Lot within 1/3 | Used | Why not used |
| S-01 | 7780 Frankford Ave | Mayfair / Holmesburg | 2024-02-15 | 640000 | 17000 | CMX-2 | Vacant retail | Arms length | 37.6471 | Arms length | No | NE-2 | Yes | No | Closed outside the 24 months |
| S-02 | 1801 Grant Ave | Upper Northeast | 2024-03-08 | 1480000 | 31000 | CA-1 | Vacant service garage | Arms length | 47.7419 | Arms length | No | NE-3 | Yes | No | Closed outside the 24 months |
| S-03 | 2930 Aramingo Ave | River Wards | 2024-04-12 | 1395000 | 26200 | CA-2 | Vacant pad building | Arms length | 53.2443 | Arms length | No | NE-4 | Yes | No | Closed outside the 24 months |
| S-04 | 8330 Torresdale Ave | Mayfair / Holmesburg | 2024-09-26 | 990000 | 22500 | CMX-2 | Contractor shop | Arms length | 44 | Arms length | Yes | NE-2 | Yes | Yes |   |
| S-05 | 7118 Castor Ave | Cottman / Castor | 2024-10-03 | 1440000 | 19500 | CMX-3 | Furniture store | Arms length | 73.8462 | Arms length | Yes | NE-1 | Yes | Yes |   |
| S-06 | 10140 Bustleton Ave | Upper Northeast | 2024-11-19 | 1915000 | 37800 | CA-1 | Vacant restaurant | Arms length | 50.6614 | Arms length | Yes | NE-3 | Yes | Yes |   |
| S-07 | 6855 Castor Ave | Cottman / Castor | 2024-12-17 | 810000 | 18900 | CMX-3 | Vacant retail | Sheriff sale | 42.8571 | Sheriff or bank | Yes | NE-1 | Yes | No | Sheriff or bank sale |
| S-08 | 3420 Aramingo Ave | River Wards | 2025-01-24 | 1560000 | 25500 | CA-2 | Fast food, vacant | Arms length | 61.1765 | Arms length | Yes | NE-4 | Yes | Yes |   |
| S-09 | 11020 Bustleton Ave | Upper Northeast | 2025-02-11 | 900000 | 33000 | CA-1 | Transmission shop | Family transfer, father to son LLC | 27.2727 | Related party | Yes | NE-3 | Yes | No | Related party sale |
| S-10 | 9611 Bustleton Ave | Upper Northeast | 2025-03-14 | 1510000 | 28400 | CA-1 | Vacant muffler shop | Arms length | 53.169 | Arms length | Yes | NE-3 | Yes | Yes |   |
| S-11 | 2333 Cottman Ave | Cottman / Castor | 2025-04-04 | 2950000 | 22000 | CMX-3 | Bank branch, leased | Sale-leaseback, 12-yr term | 134.091 | Leased | Yes | NE-1 | Yes | No | Leased investment sale |
| S-12 | 2101 Cottman Ave | Cottman / Castor | 2025-05-16 | 1690000 | 21800 | CMX-3 | Vacant drive-in restaurant | Arms length | 77.5229 | Arms length | Yes | NE-1 | Yes | Yes |   |
| S-13 | 3611 Aramingo Ave | River Wards | 2025-06-03 | 1790000 | 29600 | CA-2 | Casual restaurant, vacant | Arms length | 60.473 | Arms length | Yes | NE-4 | Yes | Yes |   |
| S-14 | 9350 Bustleton Ave | Upper Northeast | 2025-06-27 | 2640000 | 29000 | CA-1 | Auto parts store, leased | Leased investment, national tenant, NNN with 9 yrs left. 6.4% cap. | 91.0345 | Leased | Yes | NE-3 | Yes | No | Leased investment sale |
| S-15 | 7342 Frankford Ave | Mayfair / Holmesburg | 2025-07-11 | 760000 | 16200 | CMX-2 | Garage and apartment | Arms length | 46.9136 | Arms length | Yes | NE-2 | Yes | Yes |   |
| S-16 | 6430 Castor Ave | Cottman / Castor | 2025-08-21 | 2220000 | 30400 | CMX-3 | Pharmacy box, vacant | Arms length | 73.0263 | Arms length | Yes | NE-1 | Yes | Yes |   |
| S-17 | 2417 Welsh Rd | Upper Northeast | 2025-09-05 | 1445000 | 26100 | CA-1 | Service station, no fuel since 2019 | Arms length. Seller closed out DEP file before settlement. | 55.364 | Arms length | Yes | NE-3 | Yes | Yes |   |
| S-18 | 3160 Aramingo Ave | River Wards | 2025-09-30 | 1845000 | 31800 | CA-2 | Video and game store, vacant | Arms length | 58.0189 | Arms length | Yes | NE-4 | Yes | Yes |   |
| S-19 | 2750 Red Lion Rd | Upper Northeast | 2025-10-17 | 2900000 | 71500 | CA-1 | Former truck rental yard | Arms length. Two lots sold together. | 40.5594 | Arms length | Yes | NE-3 | No | No | Lot size outside one-third |
| S-20 | 8436 Frankford Ave | Mayfair / Holmesburg | 2025-11-06 | 745000 | 14900 | CMX-2 | Retail with rear garage | Arms length | 50 | Arms length | Yes | NE-2 | Yes | Yes |   |
| S-21 | 7021 Bustleton Ave | Cottman / Castor | 2025-12-09 | 1845000 | 23200 | CMX-3 | Bank branch, closed | Arms length. Bank deed restriction on financial use. | 79.5259 | Arms length | Yes | NE-1 | Yes | Yes |   |
| S-22 | 9980 Haldeman Ave | Upper Northeast | 2026-01-30 | 1635000 | 30200 | CA-1 | Tire and alignment shop | Arms length | 54.1391 | Arms length | Yes | NE-3 | Yes | Yes |   |
| S-23 | 2540 Cottman Ave | Cottman / Castor | 2026-02-12 | 2075000 | 27300 | CMX-3 | Retail, two units, vacant at closing | Arms length | 76.0073 | Arms length | Yes | NE-1 | Yes | Yes |   |
| S-24 | 3535 Aramingo Ave | River Wards | 2026-02-26 | 2150000 | 24000 | CA-2 | Car wash | Bought by owner of the adjoining center to complete an assemblage | 89.5833 | Assemblage | Yes | NE-4 | Yes | No | Assemblage purchase |
| S-25 | 6911 Torresdale Ave | Mayfair / Holmesburg | 2026-03-18 | 905000 | 18800 | CMX-2 | Vacant showroom | Arms length | 48.1383 | Arms length | Yes | NE-2 | Yes | Yes |   |
| S-26 | 1950 Grant Ave | Upper Northeast | 2026-04-22 | 1980000 | 34600 | CA-1 | Auto glass and detailing, owner-user | Arms length | 57.2254 | Arms length | Yes | NE-3 | Yes | Yes |   |
| S-27 | 2801 E Butler St | River Wards | 2026-05-20 | 1440000 | 22900 | CA-1 | Auto repair, 5 bays | Arms length | 62.8821 | Arms length | Yes | None | n/a | No | Market area and zoning do not match |
|   | Result |   | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |   |   |   |   |   |   |   |   |
|   | Qualifying sales (at least 3) |   | 5 | 4 | 5 | 3 |   |   |   |   |   |   |   |   |   |
|   | Lowest \$/SF |   | 73.0263 | 44 | 50.6614 | 58.0189 |   |   |   |   |   |   |   |   |   |
|   | Highest \$/SF |   | 79.5259 | 50 | 57.2254 | 61.1765 |   |   |   |   |   |   |   |   |   |
|   | Median \$/SF |   | 76.0073 | 47.5259 | 54.1391 | 60.473 |   |   |   |   |   |   |   |   |   |
|   | Lot, SF |   | 24600 | 19400 | 31900 | 27200 |   |   |   |   |   |   |   |   |   |
|   | Indicated value, unrounded |   | 1,869,780.22 | 922003 | 1,727,036.42 | 1,644,864.86 |   |   |   |   |   |   |   |   |   |
|   | Indicated value used |   | 1869000 | 922000 | 1727000 | 1644000 |   |   |   |   |   |   |   |   |   |
|   | Asking price |   | 2350000 | 985000 | 1895000 | 1640000 |   |   |   |   |   |   |   |   |   |
|   | Asking price, \$/SF |   | 95.5285 | 50.7732 | 59.4044 | 60.2941 |   |   |   |   |   |   |   |   |   |
|   | Asking above (below) indicated value |   | 0.2574 | 0.0683 | 0.0973 | -0.0024 |   |   |   |   |   |   |   |   |   |
|   | S-27 (2801 E Butler St) is in the Aramingo market area but zoned CA-1, so it is left out. The Risk tab shows the effect of adding it: under \$10,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Costs**

| Cost to buy and cost to own |   |   |   |   |   |
|---|---|---|---|---|---|
| RE-04 section 4. The same calculation at four prices, then the highest price that meets both tests. |   |   |   |   |   |
| 1. At the price typed on the Summary tab | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | How it is worked out |
| Purchase price | 1869000 | 922000 | 1727000 | 1644000 |   |
| Our half of the realty transfer tax | 42781.4 | 21104.6 | 39531 | 37631.2 | Price x transfer tax rate x our share |
| Title, survey and legal | 23362.5 | 11525 | 21587.5 | 20550 | Share of price, Inputs tab |
| Construction estimate | 1550000 | 1194000 | 1238000 | 1400000 | Conversion tab |
| Contingency | 155000 | 119400 | 123800 | 140000 | Contingency rate x the estimate |
| All-in cost | 3,640,143.91 | 2,268,029.58 | 3,149,918.53 | 3,242,181.16 |   |
| C1: all-in cost within the limit | Fail | Pass | Pass | Pass |   |
| Capital charge | 300312 | 187112 | 259868 | 267480 | Capital charge rate x all-in cost |
| Assessment we should expect | 2644000 | 1519000 | 2346000 | 2344000 | Higher of the 2027 OPA value, or price plus half the Construction estimate. Not a cost, so not added. |
| Real estate tax | 37010.7 | 21263 | 32839.3 | 32811.3 | Rate x the assessment |
| Use &amp; Occupancy tax | 29992.4 | 16379.9 | 26386.6 | 26362.4 | Rate x the assessment, less the yearly credit |
| Insurance and site upkeep | 14000 | 14000 | 14000 | 14000 |   |
| Annual occupancy cost | 381315 | 238755 | 333094 | 340654 |   |
| C2: occupancy cost within the limit | Fail | Pass | Pass | Pass |   |
| Room under (over) the C2 limit, per year | -36315 | 106245 | 11905.8 | 4346.34 |   |
| 2. At indicated value (the RE-04 outcome test) | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | How it is worked out |
| Purchase price | 1869000 | 922000 | 1727000 | 1644000 |   |
| Our half of the realty transfer tax | 42781.4 | 21104.6 | 39531 | 37631.2 | Price x transfer tax rate x our share |
| Title, survey and legal | 23362.5 | 11525 | 21587.5 | 20550 | Share of price, Inputs tab |
| Construction estimate | 1550000 | 1194000 | 1238000 | 1400000 | Conversion tab |
| Contingency | 155000 | 119400 | 123800 | 140000 | Contingency rate x the estimate |
| All-in cost | 3,640,143.91 | 2,268,029.58 | 3,149,918.53 | 3,242,181.16 |   |
| C1: all-in cost within the limit | Fail | Pass | Pass | Pass |   |
| Capital charge | 300312 | 187112 | 259868 | 267480 | Capital charge rate x all-in cost |
| Assessment we should expect | 2644000 | 1519000 | 2346000 | 2344000 | Higher of the 2027 OPA value, or price plus half the Construction estimate. Not a cost, so not added. |
| Real estate tax | 37010.7 | 21263 | 32839.3 | 32811.3 | Rate x the assessment |
| Use &amp; Occupancy tax | 29992.4 | 16379.9 | 26386.6 | 26362.4 | Rate x the assessment, less the yearly credit |
| Insurance and site upkeep | 14000 | 14000 | 14000 | 14000 |   |
| Annual occupancy cost | 381315 | 238755 | 333094 | 340654 |   |
| C2: occupancy cost within the limit | Fail | Pass | Pass | Pass |   |
| Room under (over) the C2 limit, per year | -36315 | 106245 | 11905.8 | 4346.34 |   |
| 3. At the asking price | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | How it is worked out |
| Purchase price | 2350000 | 985000 | 1895000 | 1640000 |   |
| Our half of the realty transfer tax | 53791.5 | 22546.7 | 43376.6 | 37539.6 | Price x transfer tax rate x our share |
| Title, survey and legal | 29375 | 12312.5 | 23687.5 | 20500 | Share of price, Inputs tab |
| Construction estimate | 1550000 | 1194000 | 1238000 | 1400000 | Conversion tab |
| Contingency | 155000 | 119400 | 123800 | 140000 | Contingency rate x the estimate |
| All-in cost | 4,138,166.50 | 2,333,259.15 | 3,323,864.05 | 3,238,039.60 |   |
| C1: all-in cost within the limit | Fail | Pass | Pass | Pass |   |
| Capital charge | 341399 | 192494 | 274219 | 267138 | Capital charge rate x all-in cost |
| Assessment we should expect | 3125000 | 1582000 | 2514000 | 2340000 | Higher of the 2027 OPA value, or price plus half the Construction estimate. Not a cost, so not added. |
| Real estate tax | 43743.8 | 22144.8 | 35191 | 32755.3 | Rate x the assessment |
| Use &amp; Occupancy tax | 35812.5 | 17142.2 | 28419.4 | 26314 | Rate x the assessment, less the yearly credit |
| Insurance and site upkeep | 14000 | 14000 | 14000 | 14000 |   |
| Annual occupancy cost | 434955 | 245781 | 351829 | 340208 |   |
| C2: occupancy cost within the limit | Fail | Pass | Fail | Pass |   |
| Room under (over) the C2 limit, per year | -89955 | 99219.1 | -6829.16 | 4792.41 |   |
| 4. At the opening offer (Bustleton only) | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | How it is worked out |
| Purchase price |   |   | 1600000 |   |   |
| Our half of the realty transfer tax |   |   | 36624 |   | Price x transfer tax rate x our share |
| Title, survey and legal |   |   | 20000 |   | Share of price, Inputs tab |
| Construction estimate |   |   | 1238000 |   | Conversion tab |
| Contingency |   |   | 123800 |   | Contingency rate x the estimate |
| All-in cost |   |   | 3018424 |   |   |
| C1: all-in cost within the limit |   |   | Pass |   |   |
| Capital charge |   |   | 249020 |   | Capital charge rate x all-in cost |
| Assessment we should expect |   |   | 2219000 |   | Higher of the 2027 OPA value, or price plus half the Construction estimate. Not a cost, so not added. |

… (14 more rows in the original file)

**Sheet: Taxes**

| Taxes: the seller's bill and ours |   |   |   |   |   |
|---|---|---|---|---|---|
| First full year after conversion, on the RE-04 assessment rule. |   |   |   |   |   |
| At indicated value | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| Seller's 2026 real estate tax bill | 26382 | 9255.48 | 19903.8 | 15347.4 | What the listing shows today |
| Check: 2026 OPA value x rate, less the bill | 0 | 0 | 0 | 0 | Should be zero |
| 2027 bill on the new OPA notice, no sale | 28854.1 | 9640.42 | 22164.4 | 21173.4 | Real estate tax only. The increase comes before we do anything. |
| Assessment we should expect | 2644000 | 1519000 | 2346000 | 2344000 | RE-04: higher of the 2027 OPA value, or price plus half the Construction estimate |
| Our real estate tax | 37010.7 | 21263 | 32839.3 | 32811.3 |   |
| Our Use &amp; Occupancy tax | 29992.4 | 16379.9 | 26386.6 | 26362.4 | A separate School District tax on business space. It is not on the seller's real estate tax bill. |
| Our total, first full year after conversion | 67003.1 | 37642.9 | 59225.9 | 59173.7 |   |
| More than today's bill by | 40621.1 | 28387.4 | 39322.1 | 43826.3 |   |
| Our total as a multiple of today's bill | 2.5397 | 4.0671 | 2.9756 | 3.8556 |   |
| Bustleton at other prices | Opening offer | Price limit | Asking price | Price on Summary tab |   |
| Price | 1600000 | 1727000 | 1895000 | 1727000 |   |
| Assessment we should expect | 2219000 | 2346000 | 2514000 | 2346000 |   |
| Real estate tax | 31061.6 | 32839.3 | 35191 | 32839.3 |   |
| Use &amp; Occupancy tax | 24849.9 | 26386.6 | 28419.4 | 26386.6 |   |
| Total | 55911.5 | 59225.9 | 63610.4 | 59225.9 |   |
| Multiple of today's bill | 2.8091 | 2.9756 | 3.1959 | 2.9756 |   |
| Where the Bustleton increase comes from, at indicated value |   |   | NE-3<br>Bustleton |   |   |
| Today's bill |   |   | 19903.8 |   | 2026 value \$1,421,900 |
| 2027 OPA notice |   |   | 2260.67 |   | Already posted |
| Reassessment on our price and conversion |   |   | 10674.9 |   |   |
| Use &amp; Occupancy tax |   |   | 26386.6 |   |   |
| Our total |   |   | 59225.9 |   |   |

**Sheet: Traffic**

| Traffic and access |   |   |   |   |   |
|---|---|---|---|---|---|
| June 2026 tube counts corrected to AADT. Raw hourly data are on the next tab. |   |   |   |   |   |
| June 2026 count | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| Near-side direction | EB | SB | NB | NB | Lanes on the same side as the site |
| Average raw 24-hour count, both directions | 31494 | 15127 | 26546 | 27481 | Two-day average |
| Average raw 24-hour count, near side only | 15967.5 | 7684.5 | 13592 | 11842.5 | Two-day average |
| Seasonal factor | 0.951 | 0.951 | 0.946 | 0.946 | TC-26-0418, Factors tab |
| Axle correction factor | 0.982 | 0.986 | 0.981 | 0.968 | TC-26-0418, Factors tab |
| Two-way AADT, June 2026 | 29411.7 | 14184.4 | 24635.4 | 25165.1 | Tested in S2 |
| Near-side AADT, June 2026 | 14911.8 | 7205.65 | 12613.7 | 10844.5 | Tested in S3 where access is right in, right out only |
| Near-side share | 0.507 | 0.508 | 0.512 | 0.4309 |   |
| Far-side AADT | 14499.9 | 6978.73 | 12021.6 | 14320.6 | On Aramingo these drivers cannot turn in |
| Published AADT, same segments | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| 2017 | 30100 | 15600 | 23100 | 23600 | Regional count program |
| 2020 | 23800 | 12100 | 19700 | 19900 | Counted September-October 2020. Not used as a trend point. |
| 2023 | 28700 | 14400 | 23900 | 22800 | Regional count program |
| 2023 near-side share | 0.5 | 0.51 | 0.51 | 0.45 |   |
| 2023 near-side AADT | 14350 | 7344 | 12189 | 10260 | Aramingo before the I-95 detour |
| June 2026 against 2023 | 0.0248 | -0.015 | 0.0308 | 0.1037 | Aramingo 2026 is inflated by the ramp detour, May to November 2026 |
| Aramingo access, worked through |   |   |   | NE-4<br>Aramingo | Note |
| Near-side AADT needed |   |   |   | 12000 | RE-04 S3 |
| June 2026 near side, detour traffic included |   |   |   | 10844.5 |   |
| Short of the test by |   |   |   | 1155.49 | Fails even with detour traffic in the count |
| 2023 near side, before the detour |   |   |   | 10260 |   |
| Short of the test by |   |   |   | 1740 |   |
| Growth needed from the 2023 level |   |   |   | 0.1696 |   |
| Projected growth in people within 3 miles, 2026 to 2031 |   |   |   | 0.0518 | Data vendor |
| 2023 near side grown at that rate |   |   |   | 10791.1 | Illustration. Five years of projected growth still leaves it short. |
| Access, from the field notes | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |
| Road section | 4 lanes, left-turn lane at signal, 35 mph | 2 lanes plus parking both sides, 25 mph, trolleybus route | 4 lanes plus center two-way left-turn lane, 35 mph | 4 lanes, raised concrete median, 35 mph |   |
| Driveways | One on Cottman (near far end of lot), one on side street | One on Frankford | Two on Bustleton | One on Aramingo |   |
| Movements | All movements on Cottman except no left in from WB 4-6 PM, posted. Side street driveway is full movement through the signal. | All movements | All movements at both driveways | Right in, right out only. Median is continuous past the site. Nearest U-turn or opening for SB traffic is 0.4 mile south. |   |
| Observations | Corner lot at a signal. EB queue at the light clears each cycle. | Parked cars limit sight distance leaving the lot. Through traffic slow, frequent bus stops. | NB queue from the next signal reaches the north driveway about 4:30-5:45 PM on most cycles. South driveway stayed clear. Site is on the PM homebound side. | Detour signs up for the I-95 ramp closure (May to November 2026). Detoured cars and trucks are in this count, in both directions. No opening in the median is in the corridor plan. |   |

**Sheet: Hourly counts**

| Hourly counts, June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw axle-pair counts from report TC-26-0418. Two 24-hour days per site, by direction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | NE-1 Cottman |   |   |   | NE-2 Frankford |   |   |   | NE-3 Bustleton |   |   |   | NE-4 Aramingo |   |   |
| starting | Tue 06/09 | Tue 06/09 | Wed 06/10 | Wed 06/10 | Tue 06/09 | Tue 06/09 | Wed 06/10 | Wed 06/10 | Wed 06/10 | Wed 06/10 | Thu 06/11 | Thu 06/11 | Wed 06/10 | Wed 06/10 | Thu 06/11 |
| Direction | EB | WB | EB | WB | NB | SB | NB | SB | NB | SB | NB | SB | NB | SB | NB |
| 00:00 | 127 | 124 | 124 | 131 | 60 | 58 | 60 | 60 | 109 | 102 | 112 | 106 | 94 | 127 | 97 |
| 01:00 | 80 | 75 | 82 | 82 | 39 | 39 | 39 | 39 | 69 | 67 | 70 | 66 | 58 | 79 | 57 |
| 02:00 | 64 | 59 | 64 | 62 | 29 | 30 | 31 | 31 | 54 | 50 | 54 | 55 | 47 | 62 | 46 |
| 03:00 | 65 | 63 | 63 | 62 | 29 | 30 | 31 | 31 | 55 | 52 | 53 | 53 | 45 | 64 | 48 |
| 04:00 | 112 | 105 | 116 | 111 | 54 | 55 | 54 | 53 | 91 | 90 | 97 | 92 | 83 | 108 | 84 |
| 05:00 | 276 | 256 | 273 | 274 | 126 | 131 | 131 | 133 | 223 | 220 | 220 | 226 | 194 | 263 | 203 |
| 06:00 | 531 | 686 | 557 | 656 | 322 | 274 | 327 | 275 | 418 | 601 | 407 | 615 | 385 | 687 | 376 |
| 07:00 | 875 | 1081 | 897 | 1097 | 504 | 418 | 534 | 431 | 676 | 1012 | 672 | 1019 | 603 | 1037 | 632 |
| 08:00 | 938 | 1065 | 943 | 1137 | 536 | 432 | 533 | 455 | 674 | 1007 | 697 | 1037 | 620 | 1079 | 666 |
| 09:00 | 730 | 895 | 713 | 911 | 435 | 351 | 432 | 362 | 557 | 781 | 534 | 816 | 504 | 897 | 531 |
| 10:00 | 795 | 756 | 819 | 744 | 362 | 368 | 379 | 374 | 666 | 644 | 667 | 668 | 566 | 737 | 587 |
| 11:00 | 808 | 827 | 821 | 866 | 391 | 392 | 407 | 405 | 687 | 668 | 737 | 725 | 607 | 848 | 602 |
| 12:00 | 910 | 871 | 952 | 885 | 415 | 432 | 432 | 430 | 779 | 758 | 774 | 744 | 685 | 918 | 703 |
| 13:00 | 894 | 924 | 960 | 903 | 445 | 423 | 455 | 454 | 763 | 746 | 778 | 776 | 677 | 899 | 668 |
| 14:00 | 978 | 969 | 960 | 987 | 443 | 461 | 475 | 489 | 805 | 813 | 817 | 812 | 692 | 949 | 740 |
| 15:00 | 1235 | 1020 | 1286 | 1042 | 463 | 610 | 476 | 594 | 1113 | 748 | 1129 | 764 | 928 | 1018 | 997 |
| 16:00 | 1263 | 1086 | 1332 | 1065 | 510 | 651 | 486 | 646 | 1209 | 792 | 1276 | 809 | 1009 | 1101 | 1048 |
| 17:00 | 1302 | 1049 | 1372 | 1130 | 488 | 643 | 515 | 656 | 1212 | 777 | 1234 | 785 | 1060 | 1049 | 1014 |
| 18:00 | 1105 | 890 | 1106 | 926 | 432 | 537 | 424 | 555 | 1024 | 677 | 1090 | 664 | 893 | 910 | 867 |
| 19:00 | 845 | 779 | 807 | 808 | 400 | 386 | 399 | 386 | 674 | 685 | 724 | 674 | 605 | 813 | 634 |
| 20:00 | 675 | 628 | 659 | 653 | 315 | 305 | 317 | 327 | 564 | 541 | 570 | 582 | 468 | 654 | 481 |
| 21:00 | 520 | 505 | 567 | 523 | 258 | 251 | 264 | 261 | 453 | 430 | 449 | 446 | 403 | 522 | 404 |
| 22:00 | 402 | 379 | 393 | 381 | 180 | 192 | 191 | 193 | 339 | 328 | 350 | 336 | 288 | 379 | 293 |
| 23:00 | 260 | 264 | 279 | 261 | 125 | 131 | 132 | 129 | 230 | 223 | 229 | 226 | 198 | 267 | 195 |
| 24 hours | 15790 | 15356 | 16145 | 15697 | 7361 | 7600 | 7524 | 7769 | 13444 | 12812 | 13740 | 13096 | 11712 | 15467 | 11973 |

… (more columns in the original file)

**Sheet: Population**

| Population, housing and competition |   |   |   |   |   |
|---|---|---|---|---|---|
| Vendor rings run 08/05/2026. Permits by home ZIP. Store distances from Store Operations, 08/06/2026. |   |   |   |   |   |
| Within 3 miles | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Note |
| Population 2010 | 309400 | 221700 | 181300 | 271600 | Census, allocated to the ring |
| Population 2020 | 334850 | 231400 | 191750 | 284900 | Census, allocated to the ring |
| Population 2026 estimate | 333900 | 227800 | 192400 | 291700 | Tested in S4 |
| Population 2031 projection | 342600 | 226350 | 196300 | 306800 | Tested in S4 |
| Household vehicles 2026 | 131900 | 105400 | 108900 | 97700 | Tested in S5 |
| Households 2026 | 118200 | 87900 | 75100 | 116300 |   |
| Projected change 2026 to 2031 | 0.0261 | -0.0064 | 0.0203 | 0.0518 | Frankford is the only one projected to fall |
| Vehicles per household | 1.1159 | 1.1991 | 1.4501 | 0.8401 |   |
| Median household income 2026 | 58700 | 60300 | 74300 | 57100 |   |
| Owner-occupied share 2026 | 0.55 | 0.61 | 0.66 | 0.49 |   |
| Within 1 mile | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |
| Population 2026 estimate | 47150 | 29480 | 20960 | 21580 |   |
| Population 2031 projection | 48480 | 29160 | 21190 | 23110 |   |
| Households 2026 | 15840 | 11560 | 8390 | 8640 |   |
| Household vehicles 2026 | 16950 | 13890 | 11980 | 8120 |   |
| Vehicles per household | 1.0701 | 1.2016 | 1.4279 | 0.9398 |   |
| Within 5 miles | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |
| Population 2026 estimate | 707900 | 518100 | 473100 | 798600 |   |
| Population 2031 projection | 722100 | 523300 | 480900 | 826400 |   |
| Household vehicles 2026 | 289500 | 232700 | 252400 | 269900 |   |
| New dwelling units permitted, home ZIP | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |
| 2021 | 41 | 22 | 86 | 73 |   |
| 2022 | 28 | 18 | 37 | 64 |   |
| 2023 | 52 | 9 | 44 | 91 |   |
| 2024 | 36 | 14 | 121 | 108 |   |
| 2025 | 64 | 11 | 58 | 142 |   |
| Five years | 221 | 74 | 346 | 478 |   |
| Stores and competition | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo |   |
| Nearest company store | Store 014 | Store 014 | Store 061 | Store 014 |   |
| Location | Oxford Circle | Oxford Circle | Bensalem | Oxford Circle |   |
| Driving miles | 2.7 | 4 | 4.9 | 3.8 |   |
| Second nearest | Store 052 | Store 061, Bensalem | Store 014 | Store 033, Northern Liberties |   |
| Driving miles, second nearest | 4.8 | 5.6 | 5.3 | 4.1 |   |
| Tire chains within 1 mile | 2 | 1 | 1 | 2 |   |
| Independent repair within 1 mile | 9 | 7 | 4 | 6 |   |
| Dealer service within 1 mile | 0 | 0 | 1 | 0 |   |

**Sheet: Conversion**

| Conversion estimates |   |   |   |   |   |
|---|---|---|---|---|---|
| G. Knight, Construction, 07/28/2026. Before contingency. Equipment and inventory are not included. |   |   |   |   |   |
| Item | NE-1<br>Cottman | NE-2<br>Frankford | NE-3<br>Bustleton | NE-4<br>Aramingo | Construction notes |
| Selective demolition | 118000 | 64000 | 38000 | 92000 | NE-1: shell stays, vault comes out, 3,300 SF bay addition. 8 months from permit. |
| Building shell, additions and bay doors | 612000 | 318000 | 342000 | 528000 | NE-2: large enough as is. Poor roof deck over the paint booth. 6 months. |
| Interior, waiting room, restrooms | 148000 | 152000 | 139000 | 144000 | NE-3: seven bays, one added. All yard paving replaced. 5 months. |
| Mechanical, electrical, compressed air | 236000 | 221000 | 208000 | 229000 | NE-4: kitchen and grease trap out, 2,100 SF bay addition. 7 months. |
| Lift pits and floor slabs | 142000 | 96000 | 88000 | 138000 |   |
| Paving, curbs, drainage | 104000 | 128000 | 186000 | 112000 |   |
| Landscape and screening | 24000 | 22000 | 41000 | 18000 |   |
| Signs | 36000 | 28000 | 36000 | 36000 | Bustleton: a pylon sign over the district height cannot be used (zoning letter). Confirm the \$36,000 prices a wall and a monument sign. |
| Environmental allowance | 8000 | 74000 | 62000 | 6000 | Bustleton: removes four in-ground lifts and pays for a Phase II. Excludes groundwater cleanup. Tank closure is not listed. |
| Design, permits, testing | 122000 | 91000 | 98000 | 97000 |   |
| Construction estimate, before contingency | 1550000 | 1194000 | 1238000 | 1400000 |   |
| Contingency | 155000 | 119400 | 123800 | 140000 | RE-04 s.4 |
| Conversion cost used in all-in cost | 1705000 | 1313400 | 1361800 | 1540000 |   |

**Sheet: Risk**

| What could move the Bustleton answer |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Bustleton at the price limit unless the row says otherwise. Change the blue figures to try other cases. |   |   |   |   |   |   |   |   |   |
| Case | Price | Change in Construction estimate | Cleanup cost above the allowance | Share of conversion assessed | Tax rates up by | All-in cost | Assessment | Annual occupancy cost | Both cost tests |
| At the price limit | 1727000 | 0 | 0 | 0.5 | 0 | 3,149,918.53 | 2346000 | 333094 | Pass |
| At the opening offer | 1600000 | 0 | 0 | 0.5 | 0 | 3018424 | 2219000 | 318931 | Pass |
| City assesses all of the conversion, not half | 1727000 | 0 | 0 | 1 | 0 | 3,149,918.53 | 2965000 | 349249 | Fail |
| City assesses all of the conversion, at the opening offer | 1600000 | 0 | 0 | 1 | 0 | 3018424 | 2838000 | 335086 | Pass |
| Construction estimate rises 10%, contingency still on top | 1727000 | 0.1 | 0 | 0.5 | 0 | 3,286,098.53 | 2407900 | 345945 | Fail |
| \$75,000 of cleanup that the estate does not pay for | 1727000 | 0 | 75000 | 0.5 | 0 | 3,224,918.53 | 2346000 | 339282 | Pass |
| \$150,000 of cleanup that the estate does not pay for | 1727000 | 0 | 150000 | 0.5 | 0 | 3,299,918.53 | 2346000 | 345469 | Fail |
| Real estate and U&amp;O rates both rise 10% | 1727000 | 0 | 0 | 0.5 | 0.1 | 3,149,918.53 | 2346000 | 339217 | Pass |
| At the asking price | 1895000 | 0 | 0 | 0.5 | 0 | 3,323,864.05 | 2514000 | 351829 | Fail |
| How much room there is at the price limit | Result |   |   |   |   |   |   |   |   |
| Room under the occupancy limit, per year | 11905.8 |   |   |   |   |   |   |   |   |
| Cleanup above the allowance that uses it up | 144313 | Capital cost only, assumed not to raise the assessment |   |   |   |   |   |   |   |
| Highest assessment before C2 fails | 2,802,196.39 |   |   |   |   |   |   |   |   |
| That is above our expected assessment by | 0.1945 |   |   |   |   |   |   |   |   |
| Construction cost increase over the estimate that uses it up | 0.0926 | On top of the 10% contingency, half of it assessed |   |   |   |   |   |   |   |
| Highest price that still passes if all of the conversion is assessed | 1688000 | RE-04 assumes half is assessed |   |   |   |   |   |   |   |
| How firm the value is | Median \$/SF | Indicated value |   |   |   |   |   |   |   |
| Bustleton: all five sales | 54.1391 | 1,727,036.42 |   |   |   |   |   |   |   |
| Bustleton: without the lowest sale | 54.7515 | 1,746,573.77 | Works for five sales |   |   |   |   |   |   |
| Bustleton: without the highest sale | 53.654 | 1,711,563.99 | Works for five sales |   |   |   |   |   |   |
| Bustleton: average instead of median | 54.1118 | 1,726,165.66 |   |   |   |   |   |   |   |
| Bustleton: lowest sale | 50.6614 | 1,616,097.88 | Basis for the opening offer |   |   |   |   |   |   |
| Aramingo: three sales used | 60.473 | 1,644,864.86 |   |   |   |   |   |   |   |
| Aramingo: with S-27, 2801 E Butler St (CA-1) | 60.8247 | 1,654,432.43 | Aramingo still fails S3, so the answer is the same |   |   |   |   |   |   |
| What would move Cottman off hold | Result |   |   |   |   |   |   |   |   |
| Highest price that meets both cost tests | 1543000 |   |   |   |   |   |   |   |   |
| Below the asking price by | 807000 |   |   |   |   |   |   |   |   |
| Below the asking price by, percent | 0.3434 |   |   |   |   |   |   |   |   |
| Conversion cut needed to pay indicated value instead | 349859 | From a \$1,550,000 estimate, on the C2 test |   |   |   |   |   |   |   |

**Sheet: Notes**

| Judgment calls and sources |   |   |
|---|---|---|
| How the source files were read where they left room for choice. |   |   |
|   | Point | How it was handled |
| 1 | Cottman outcome | RE-04 s.5 can be read two ways for Cottman. It does meet both cost tests at \$1,543,000, which is below indicated value. It does not meet them at indicated value, which is the definition of Hold. Treated as Hold. |
| 2 | Aramingo near-side traffic | The June count includes I-95 ramp detour traffic in both directions. Used as counted for S2 and S3 because it is the current count, and checked against 2023. The site fails S3 on both. |
| 3 | Cottman access | The Cottman driveway has no left in from 4 to 6 PM. The side street driveway is full movement through the signal, so S3 is met. |
| 4 | Sales window | 24 months back from August 20, 2026 is August 20, 2024. S-01, S-02 and S-03 closed before that. |
| 5 | Type of zoning | Read as the same zoning district as the site. S-27 (CA-1, River Wards) is left out for Aramingo. The Risk tab shows the result with it in. |
| 6 | S-19, Red Lion Rd | Two lots sold together, 71,500 SF. Left out for size. |
| 7 | S-17, Welsh Rd | Former service station. Kept. The seller closed its DEP file before settlement, so the price is for a clean site. |
| 8 | Use &amp; Occupancy tax | Charged on the whole assessment, because we would use the whole property for business. One \$2,000 credit a year. |
| 9 | First full tax year | If settlement is in December 2026 and permits and construction run as estimated, Bustleton opens about summer 2027 and the first full year is 2028. The rates are the current ones, as given by Tax. |
| 10 | Rounding | Indicated value and price limits are rounded down to \$1,000. Change this on the Inputs tab. |
| 11 | Cottman zoning costs | Counsel expects \$20,000 to \$25,000 in fees and drawings. Not added separately. It is not clear if Construction's design and permit line already has it. Adding it would only make Cottman more expensive. |
| 12 | Equipment and inventory | Lifts, tire machines, alignment rack, fixtures and opening inventory are in the Operations budget. They are outside RE-04 all-in cost and outside this workbook. |
| 13 | Frankford back tax | \$9,255.48 principal for 2026 is open, plus interest and penalty. Not added to our cost. The seller would have to clear it at settlement. |
|   | Source file | Used for |
|   | acquisition\_standards\_RE-04.docx | Tests, value method, cost tests and outcomes. Revised March 2, 2026. |
|   | candidate\_site\_packet.pdf | Asking prices, lots, buildings, seller positions, Phase I summaries. N. Morales, August 11, 2026. |
|   | comparable\_sales.xlsx | 27 closed sales. N. Morales, August 10, 2026. |
|   | zoning\_letter\_2026-08-07.pdf | Zoning route and timing. P. Bishop. |
|   | assessment\_history.xlsx | OPA values, 2026 bills, tax rates. M. Wilson, August 12, 2026. |
|   | traffic\_counts.xlsx | June 2026 counts, factors, access notes, earlier AADT. Report TC-26-0418. |
|   | trade\_area\_demographics.xlsx | Rings, housing permits, store distances. |
|   | conversion\_estimates.xlsx | Conversion cost and scope. G. Knight, July 28, 2026. |

## Northeast\_Site\_Committee\_Paper.docx

[Open the file](output/Northeast_Site_Committee_Paper.docx) · Word document, 75 KB

**To:** Timothy Sorensen, Folake Baker, Ruth Johnson **From:** Ebony Powell, Director of Real Estate  
**Real Estate Committee, August 20, 2026** Backup: Northeast_Site_Backup.xlsx

#### 1. Recommendation

**Buy 9245 Bustleton Avenue for no more than \$1,727,000.** It is the only one of the four properties that passes every site test, and passes both cost tests at what the property is worth. The asking price of \$1,895,000 is too high: it is above what comparable sales support, and it would put our yearly cost over the limit. If the estate will not come down to \$1,727,000, we should wait. There is no second choice in this group.

I ask the Committee to authorize:

- a purchase price of up to **\$1,727,000**, reduced by any cleanup cost above the \$62,000 in our budget that the estate does not pay

- an opening offer of **\$1,600,000**, and the conditions in section 8

No waiver of RE-04 is requested. The answer on each property:

| **Property**       | **Answer** | **Reason**                                                                                                                                                                                       |
|--------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9245 Bustleton Ave | Acquire    | Zoned for our use. Former repair shop with seven bays. 24,635 cars a day, and drivers can turn in from both directions.                                                                          |
| 2248 Cottman Ave   | Hold       | Good location, wrong price. It fits our cost limits only at \$1,543,000 or less. The seller wants \$2,350,000 and says it will wait.                                                             |
| 3795 Aramingo Ave  | Decline    | A concrete median keeps southbound drivers out. Too few cars pass on the side that can turn in (section 7).                                                                                      |
| 8114 Frankford Ave | Decline    | Fails four site tests. It needs a use variance, traffic is too light, the population is projected to fall, and the lot is too small. The \$985,000 price is no bargain: sales support \$922,000. |

#### 2. The four properties side by side

| **RE-04 test**                             | **Bustleton** | **Cottman**       | **Aramingo**      | **Frankford** |
|--------------------------------------------|---------------|-------------------|-------------------|---------------|
| S1 Zoning                                  | By right      | Special exception | By right          | Use variance  |
| S2 Cars per day, both ways (18,000)        | 24,635        | 29,412            | 25,165            | 14,184        |
| S3 Access                                  | Full movement | Full movement     | Right in/out only | Full movement |
| S4 People within 3 miles, 2026 (125,000)   | 192,400       | 333,900           | 291,700           | 227,800       |
| Projected change to 2031                   | +2.0%         | +2.6%             | +5.2%             | -0.6%         |
| S5 Household vehicles, 3 miles (90,000)    | 108,900       | 131,900           | 97,700            | 105,400       |
| S6 Lot (20,000 to 45,000 SF)               | 31,900        | 24,600            | 27,200            | 19,400        |
| Frontage (100 feet)                        | 145           | 164               | 136               | 97            |
| S7 Miles to our nearest store (2.5)        | 4.9           | 2.7               | 3.8               | 4.0           |
| Asking price                               | \$1,895,000   | \$2,350,000       | \$1,640,000       | \$985,000     |
| Indicated value, from closed sales         | \$1,727,000   | \$1,869,000       | \$1,644,000       | \$922,000     |
| C1 All-in cost at that value (\$3,400,000) | \$3,149,919   | \$3,640,144       | \$3,242,181       | \$2,268,030   |
| C2 Yearly cost at that value (\$345,000)   | \$333,094     | \$381,315         | \$340,654         | \$238,755     |
| Highest price that meets both cost tests   | \$1,833,000   | \$1,543,000       | \$1,682,000       | \$1,874,000   |
| **Answer**                                 | **Acquire**   | **Hold**          | **Decline**       | **Decline**   |

Limits are in brackets. Red marks a failed test. Cottman passes S1 only with a zoning contingency in the agreement. Its Cottman Avenue driveway has no left turn in from 4 to 6 PM, but the side street driveway does. The Aramingo count is inflated by the I-95 ramp detour. It was 22,800 in 2023.

#### 3. What Bustleton is worth

RE-04 values a site at the median price per SF of lot from comparable sales. Five qualify: arms-length, closed in the 24 months before this meeting, same market area and CA-1 zoning, similar lot size.

| **Sale**            | **Closed** | **Property**             | **Price**   | **Lot SF** | **Per SF**           |
|---------------------|------------|--------------------------|-------------|------------|----------------------|
| 10140 Bustleton Ave | Nov 2024   | Vacant restaurant        | \$1,915,000 | 37,800     | \$50.66              |
| 9611 Bustleton Ave  | Mar 2025   | Vacant muffler shop      | \$1,510,000 | 28,400     | \$53.17              |
| 9980 Haldeman Ave   | Jan 2026   | Tire and alignment shop  | \$1,635,000 | 30,200     | **\$54.14 (median)** |
| 2417 Welsh Rd       | Sep 2025   | Former service station   | \$1,445,000 | 26,100     | \$55.36              |
| 1950 Grant Ave      | Apr 2026   | Auto glass and detailing | \$1,980,000 | 34,600     | \$57.23              |

\$54.14 x 31,900 SF = **\$1,727,000**, rounded down. The asking price works out to \$59.40 per SF, more than any of the five. The value is steady: leaving out the highest or the lowest sale moves it only between about \$1.71 million and \$1.75 million. Leased sales, a family transfer, a two-lot sale and older sales are left out.

#### 4. What Bustleton will cost us

|                                                        | **At our opening offer** | **At the price limit** | **At the asking price** |
|--------------------------------------------------------|--------------------------|------------------------|-------------------------|
| Purchase price                                         | \$1,600,000              | \$1,727,000            | \$1,895,000             |
| Our half of transfer tax, plus title, survey and legal | \$56,624                 | \$61,119               | \$67,064                |
| Conversion, with 10% contingency                       | \$1,361,800              | \$1,361,800            | \$1,361,800             |
| **All-in cost (limit \$3,400,000)**                    | **\$3,018,424**          | **\$3,149,919**        | **\$3,323,864**         |
| Capital charge, 8.25% of all-in cost                   | \$249,020                | \$259,868              | \$274,219               |
| Real estate tax                                        | \$31,062                 | \$32,839               | \$35,191                |
| Use & Occupancy tax                                    | \$24,850                 | \$26,387               | \$28,419                |
| Insurance and site upkeep                              | \$14,000                 | \$14,000               | \$14,000                |
| **Yearly occupancy cost (limit \$345,000)**            | **\$318,931**            | **\$333,094**          | **\$351,829**           |

Yearly cost is the tight test. At the price limit we have \$11,906 a year to spare. At the opening offer we have \$26,069. Lifts, tire machines, fixtures and opening inventory are in the Operations budget and are on top of these figures. Some lines do not add exactly because of rounding.

#### 5. Taxes: today's bill and ours

| **At indicated value**                         | **Bustleton** | **Cottman**  | **Aramingo** | **Frankford** |
|------------------------------------------------|---------------|--------------|--------------|---------------|
| **Seller's 2026 real estate tax bill**         | **\$19,904**  | **\$26,382** | **\$15,347** | **\$9,255**   |
| 2027 bill on the new City notice, with no sale | \$22,164      | \$28,854     | \$21,173     | \$9,640       |
| Our real estate tax                            | \$32,839      | \$37,011     | \$32,811     | \$21,263      |
| Our Use & Occupancy tax                        | \$26,387      | \$29,992     | \$26,362     | \$16,380      |
| **What we would really pay, first full year**  | **\$59,226**  | **\$67,003** | **\$59,174** | **\$37,643**  |
| Multiple of today's bill                       | 3.0 times     | 2.5 times    | 3.9 times    | 4.1 times     |

**On Bustleton, plan on \$59,226 a year, not the \$19,904 on the bill today.** Most of the \$39,322 difference, \$26,387, is Use & Occupancy tax, which the School District charges on business space and which is not on the seller's bill. The rest is a higher assessment. The City has already posted \$1,583,400 for 2027. After our purchase and conversion we assume \$2,346,000: the price plus half of Construction's \$1,238,000 estimate, as RE-04 requires. All of this is in the yearly cost above.

The risk is that the City counts all of the conversion. Our taxes would then be \$75,381, and at the price limit the yearly cost would be \$349,249, which is \$4,249 over. At any price up to \$1,688,000 we would still pass. That is a good reason to settle below the limit.

#### 6. Traffic and people

**Cars a day that can turn into each property (June 2026 counts, adjusted to a yearly average)**

(picture: Bar chart of cars a day that can turn in: Cottman 29,412, Bustleton 24,635, Frankford 14,184, Aramingo 10,845 with a further 14,321 southbound blocked by the median.)

Bustleton traffic is 3% above the 2023 count. The store would sit on the side people use to drive home. It has the fewest people of the four within 3 miles (192,400), but the highest median income (\$74,300) and the most vehicles per household (1.45, against 0.84 at Aramingo). One tire chain and four independent shops are within a mile.

#### 7. Why not Aramingo, or Cottman for now

**Aramingo.** The growth is real. Permits for 142 new homes were issued in its ZIP in 2025, the most of the four, and the population within 3 miles is projected to grow 5.2% by 2031. The price is fair too. The problem is the road. A concrete median runs past the whole property and there is one driveway, so only northbound drivers can turn in. Southbound drivers, 57% of the traffic, must go on 0.4 mile to turn around. RE-04 asks for 12,000 cars a day on the near side. Aramingo has 10,845, and that includes drivers detoured by the I-95 ramp closure. In 2023, before the detour, it had 10,260. If that traffic grew as fast as the population, it would still be only about 10,800 in five years. New homes do not open the median, and no opening is in the corridor plan. If the road authority approves one, we should look again.

**Cottman.** It has the most traffic and the most people. At its indicated value of \$1,869,000 it would cost \$3,640,144 all in and \$381,315 a year, both over the limits. It would meet both at \$1,543,000, but that is \$807,000 below the asking price, so I rate it Hold under RE-04 and not a purchase. Bring it back if the seller comes down to that level. Any deal would also need more zoning time: the seller offers 150 days, and counsel says approval could take six months.

#### 8. Bustleton: what could go wrong, and the terms we need

| **Risk**                                                                                                                                                      | **What it could cost**                                                                                                                                                                                           | **What we do about it**                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Contamination. A waste oil tank was removed in 1996 with no closure report, and four old in-ground lifts remain. Nothing has been sampled.                    | The \$62,000 in our budget removes the lifts and pays for a Phase II. It does not cover groundwater cleanup, and no tank closure work is listed. Another \$144,000 would use up all the room in the yearly cost. | Conditions 1 to 3. Our value assumes a clean site, so any extra cleanup cost comes off the price. |
| Conversion costs more. The estimate is order of magnitude.                                                                                                    | If the estimate rises 10%, yearly cost at the price limit is \$345,945, just over.                                                                                                                               | Get a firmer price from Construction before due diligence ends.                                   |
| The estate holds out for more.                                                                                                                                | At \$1,895,000 the yearly cost is \$351,829.                                                                                                                                                                     | Stop at the limit and wait.                                                                       |
| Site rules. No outdoor tire storage, a planted buffer at the rear, and our standard pylon sign is too tall. Evening traffic backs up past the north driveway. | Small, if planned for now.                                                                                                                                                                                       | Use a wall sign and a low monument sign. Make the south driveway the main entrance.               |

**Opening offer: \$1,600,000**, about \$50 per SF and just under the lowest of the five sales. It leaves \$127,000 to negotiate with. What we can offer the executor is certainty: no zoning approval to wait for, and settlement by year end. Our broker is paid by the seller, so the price limit should stay inside the company.

**Conditions for the agreement of sale:**

1.  **60 days of due diligence**, with the right to cancel for any reason and get our deposit back. The executor has asked for less. We should not agree to less.

2.  **A new Phase I in our name and a Phase II** that samples soil and groundwater at the lifts and the old tank. The estate's Phase I is from March and was not written for us. Allow one 30-day extension if the lab results call for more testing.

3.  **Cleanup at the estate's cost.** The estate documents the tank closure and pays cleanup costs above \$62,000, or the price drops by that amount, or we cancel.

4.  **Permits.** The estate signs our permit applications at the start. We can cancel if the City refuses a permit for tire and repair use.

5.  **Clear title**, proof that the executor can sell, and no deed restriction on auto use. Counsel has not yet reviewed these.

6.  **Transfer tax split evenly, property delivered vacant, and settlement by December 31, 2026.**

**Timing.** If the agreement is signed by mid-September, due diligence ends in mid-November and we settle in December. Permits take 6 to 8 weeks and construction 5 months, so the store could open by early summer 2027.
