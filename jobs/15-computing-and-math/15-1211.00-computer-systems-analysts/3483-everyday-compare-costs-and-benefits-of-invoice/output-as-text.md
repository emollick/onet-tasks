# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## invoice\_reader\_cost\_benefit.xlsx

[Open the file](output/invoice_reader_cost_benefit.xlsx) · Excel workbook, 691 KB

**Sheet: Summary**

| Invoice reader: Keelson InvoiceReader, Merrow Docksight, or stay as we are |   |   |   |   |
|---|---|---|---|---|
| Five years, 2027 to 2031, compared with staying as we are. Pre-tax. Every figure on this sheet is a live formula. |   |   |   |   |
| What Kevin's rule picks | Keelson: both pass, and it has the higher hard-dollar net present value (by \$9,753) |   |   |   |
| Hard dollars | Stay as we are | Keelson | Merrow |   |
| Paid or spent by us in 2026 (Year 0) | 0 | 10545.2 | 31774.4 |   |
| Five-year total cost, our own time included | 0 | 95583.5 | 251826 |   |
| Five-year hard benefit | 0 | 234226 | 386252 |   |
| Temps, overtime and corrections over five years | 422895 | 188669 | 36642.6 |   |
| Net present value | 0 | 103497 | 93744.8 |   |
| Payback from January 1, 2027, in months | n/a | 6.041 | 17.3548 |   |
| Return on investment | n/a | 1.4505 | 0.5338 |   |
| Net present value above zero? | n/a | Yes | Yes |   |
| Payback inside 24 months? | n/a | Yes | Yes |   |
| Passes? | n/a | Yes | Yes |   |
| Soft dollars: time we get back but still pay for | Stay as we are | Keelson | Merrow |   |
| Left-over keying hours over five years | 0 | 0 | 1349.42 |   |
| Five-year soft benefit | 0 | 6896.71 | 67648 |   |
| Present value of soft dollars | 0 | 5288.48 | 50749 |   |
| Net present value with soft dollars added to hard | 0 | 108786 | 144494 |   |
| What if: net present value on hard dollars | Ahead | Keelson | Merrow | Red means it fails a test in that case (usually payback) |
| As planned | Keelson | 103497 | 93744.8 |   |
| Keying hours saved come in 25% lower | Keelson | 60860.8 | 55503.4 |   |
| No volume growth | Keelson | 95475 | 67574.7 |   |
| Go-live slips 3 months | Keelson | 93768.8 | 75850.8 |   |
| Extra: keying hours saved 10% lower | Merrow | 86158.7 | 88544.3 |   |
| Extra: no saving on corrections at all | Keelson | 92934.4 | 67362.9 |   |
| Extra: saved hours matched month by month (By month sheet) | Keelson | 81624.4 | 39290.9 |   |
| Volume growth needed before Merrow beats Keelson |   |   |   |   |
| Growth a year, hard dollars | 0.0306 | planned: | 0.02 |   |
| Net by year, hard dollars |   | Keelson | Merrow |   |
| 2026 (Year 0) |   | -10545.2 | -31774.4 |   |
| 2027 |   | 20947.3 | 17565.2 |   |
| 2028 |   | 29920 | 31842.7 |   |
| 2029 |   | 31314.4 | 36167.6 |   |
| 2030 |   | 32690.4 | 38877.8 |   |
| 2031 |   | 34315.5 | 41747.3 |   |
| Workbook checks | All OK |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Change the blue cells. Everything else in the workbook recalculates. |   |   |   |   |
| Method | Value |   | Unit | Where it comes from |
| Discount rate | 0.09 |   | a year | how\_we\_do\_the\_numbers.docx. Year 0 is not discounted, yearly amounts count at year end |
| Volume growth | 0.02 |   | a year | how\_we\_do\_the\_numbers.docx. Entries, lines, pages and corrections, from the base year |
| Pay and agency rate increase | 0.03 |   | each January | how\_we\_do\_the\_numbers.docx. First increase January 2027 |
| Payback limit | 24 |   | months | how\_we\_do\_the\_numbers.docx |
| What-if settings | Value |   | Unit | Where it comes from |
| Keying hours saved come in lower by | 0.25 |   |   | how\_we\_do\_the\_numbers.docx |
| Growth in the no-growth case | 0 |   | a year | how\_we\_do\_the\_numbers.docx |
| Go-live slips by | 3 |   | months | how\_we\_do\_the\_numbers.docx |
| Extra case: hours saved lower by | 0.1 |   |   | Added. Shows what a smaller miss than Kevin's does to the ranking |
| Base-year labor | Value |   | Unit | Where it comes from |
| Overtime hours | 635 |   | hours | Labor sheet. Held level every year |
| Temp hours | 912 |   | hours | Labor sheet. Growth in keying hours is added to this |
| Entry writer, straight time, loaded | 33.66 |   | an hour | Labor sheet, 2026 rate |
| Entry writer, overtime | 41.25 |   | an hour | Labor sheet, 2026 rate |
| Agency temp | 36.5 |   | an hour | Labor sheet, 2026 rate |
| Licensed broker, loaded | 47.8 |   | an hour | Labor sheet, 2026 rate |
| Systems administrator, loaded | 52.4 |   | an hour | Labor sheet, 2026 rate |
| Entry writers | 8 |   | people | Labor file and Wei's email |
| Products | Keelson | Merrow | Unit | Where it comes from |
| First month live in 2027 | 3 | 5 | month number | Quotes: March 1 and May 1, 2027 |
| Months live in 2027 | 10 | 8 | months | Calculated |
| Setup, or connector build and setup | 6500 | 21500 | one time | Keelson quote Part 1; Merrow quote. Billed on signing |
| Vendor training | 1800 | 3200 | one time | Keelson quote Part 1; Merrow quote. Billed on signing |
| Keelson interface setup | 0 | 750 | one time | Keelson quote Part 2. Only needed for Merrow |
| Subscription or platform fee | 14400 | 24600 | a year | Quotes. From January 1, 2027, live or not |
| Connector support | 0 | 4200 | a year | Merrow quote. From January 1, 2027 |
| Keelson interface access | 0 | 225 | a month | Keelson quote Part 2. From January 1, 2027 |
| Usage price | 0.6 | 0.18 | entry / page | Keelson charges per entry over the allowance, Merrow per page read |
| Included in the yearly fee | 10000 | 0 | entries / pages | Keelson: 10,000 entries read per calendar year. Merrow: none |
| Increase on the vendor's own fees | 0.04 | 0.05 | each January | Keelson 4% stated. Merrow 5% is the maximum, so it is used |
| First year of that increase | 2028 | 2030 |   | Merrow fees, page rate included, are fixed for the first 36 months |
| Increase on Keelson interface access | 0.04 | 0.04 | each January | Keelson quote, terms for both parts |
| First year of that increase | 2028 | 2028 |   | Keelson quote, terms for both parts |
| Our setup and testing time | 30 | 95 | hours | Wei's email, November 10, 2026. Wei's time |
| Training and practice for each entry writer | 2.5 | 5 | hours | Wei's email. 8 entry writers |
| Upkeep once live | 2 | 5 | hours a month | Wei's email. Wei's time |
| Keying hours saved in a full base year | 1068.95 | 1962.01 | hours | Volumes and hours sheet. Trial times on our real volume |
| Entries or pages read in a full base year | 9399 | 44270 | entries / pages | Volumes and hours sheet. EDI and XLS are not read by either product |
| Cut in keying mistakes | 0.2381 | 0.619 |   | Corrections sheet, from the trial: 21 fields wrong by hand, 16 Keelson, 8 Merrow |
| Base-year corrections and keying | Value |   | Unit | Where it comes from |
| Paid out on keying mistakes | 11205 |   | a year | Corrections sheet, cause KEY only |
| Broker hours on keying mistakes | 107.5 |   | hours | Corrections sheet, cause KEY only |
| Keying hours by hand | 3040.05 |   | hours | Volumes and hours sheet |

**Sheet: Volumes and hours**

| Volumes and keying hours, base year November 2025 to October 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Volumes are counted from the Entry data sheet. Minutes come from the Trial sheet. The real document mix is used, not the trial mix. |   |   |   |   |   |
| Volume by document source |   |   |   |   |   |
| Source | Entries | Lines | Pages | Keyed by hand? |   |
| PDF, emailed invoice | 8016 | 49518 | 37606 | Yes |   |
| SCN, paper scanned here | 1206 | 7609 | 5732 | Yes |   |
| FAX, old code for SCN (to January) | 177 | 1297 | 932 | Yes |   |
| EDI, client file | 7011 | 60579 | 0 | No |   |
| XLS, client file | 1301 | 7969 | 0 | No |   |
| All entries | 17711 | 126972 | 44270 |   |   |
| Paper (SCN and FAX) | 1383 | 8906 | 6664 |   |   |
| Keyed by hand, so read by the products | 9399 | 58424 | 44270 |   |   |
| Minutes from the trial |   |   |   |   |   |
|   | By hand | Keelson | Merrow |   |   |
| Header, per entry: emailed PDF | 5.8796 | 3.3722 | 2.1667 |   |   |
| Header, per entry: paper | 7.8278 | 6.5556 | 3.5222 |   |   |
| Lines, per line: emailed PDF | 2.071 | 1.262 | 0.6416 |   |   |
| Lines, per line: paper | 2.4586 | 2.2095 | 1.1983 |   |   |
| Base-year hours = entries x header minutes + lines x line minutes |   |   |   |   |   |
|   | By hand |   | Keelson | Merrow |   |
| Hours to key, or to check and fix | 3040.05 |   | 1971.1 | 1078.04 |   |
| Hours saved in a full year |   |   | 1068.95 | 1962.01 |   |
| Share of keying time saved |   |   | 0.3516 | 0.6454 |   |
| Header time is per entry and line time is per line because an entry takes about the same header time whatever its length (trial notes). |   |   |   |   |   |
| The trial had 25% paper so there would be enough to look at. Real paper share of keyed entries: |   |   |   |   | 0.1471 |

**Sheet: Stay as we are**

| Stay as we are |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What overtime, temps and keying corrections cost if we keep keying by hand. This is the baseline for both products. |   |   |   |   |   |   |   |   |
|   | How it is worked out | Year 0 (2026) | 2027 | 2028 | 2029 | 2030 | 2031 | Five-year total |
| Drivers |   |   |   |   |   |   |   |   |
| Years from the base | 2027 is year 1 |   | 1 | 2 | 3 | 4 | 5 |   |
| Volume factor | (1 + growth) ^ years |   | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |   |
| Pay and agency rate factor | (1 + increase) ^ years |   | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 |   |
| Hours |   |   |   |   |   |   |   |   |
| Keying by hand | Base hours x volume factor |   | 3100.85 | 3162.87 | 3226.13 | 3290.65 | 3356.46 | 16137 |
| Temp hours | Base temp hours + all the growth in keying hours |   | 972.801 | 1034.82 | 1098.08 | 1162.6 | 1228.41 | 5496.7 |
| Overtime hours | Held level |   | 635 | 635 | 635 | 635 | 635 | 3175 |
| Hard dollars |   |   |   |   |   |   |   |   |
| Temps | Hours x 2026 agency rate x rate factor |   | 36572.5 | 40071.1 | 43796.2 | 47760.8 | 51978.4 | 220179 |
| Overtime | Hours x 2026 overtime rate x rate factor |   | 26979.6 | 27788.9 | 28622.6 | 29481.3 | 30365.7 | 143238 |
| Paid out on keying mistakes | Base x volume factor, no price increase |   | 11429.1 | 11657.7 | 11890.8 | 12128.7 | 12371.2 | 59477.5 |
| Total | Spend a reader could reduce |   | 74981.1 | 79517.7 | 84309.7 | 89370.7 | 94715.3 | 422895 |
| Discount factor | 1 / (1 + rate) ^ years |   | 0.9174 | 0.8417 | 0.7722 | 0.7084 | 0.6499 |   |
| Present value of the spend |   |   | 68790 | 66928.5 | 65102.5 | 63312.5 | 61558.5 | 325692 |
| Soft dollars, for information |   |   |   |   |   |   |   |   |
| Broker time on keying mistakes | Hours x volume x 2026 broker rate x rate factor |   | 5398.51 | 5671.67 | 5958.66 | 6260.17 | 6576.93 | 29865.9 |
| Regular pay for the eight entry writers is the same under all three choices, so it is left out. |   |   |   |   |   |   |   |   |

**Sheet: Keelson**

| Keelson InvoiceReader against staying as we are |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quote Q-26-1183 Part 1. Hard and soft dollars are kept apart. |   |   |   |   |   |   |   |   |
|   | How it is worked out | Year 0 (2026) | 2027 | 2028 | 2029 | 2030 | 2031 | Five-year total |
| Drivers |   |   |   |   |   |   |   |   |
| Share of the year live | Months live in 2027 / 12, then full years |   | 0.8333 | 1 | 1 | 1 | 1 |   |
| Volume factor | Stay as we are sheet |   | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |   |
| Pay and agency rate factor | Stay as we are sheet |   | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 |   |
| Keying hours saved |   |   |   |   |   |   |   |   |
| Hours saved | Full base-year saving x volume x share live |   | 908.606 | 1112.13 | 1134.38 | 1157.06 | 1180.2 | 5492.38 |
| Taken off temps (hard) | First, up to the temp hours if we stay |   | 908.606 | 1034.82 | 1098.08 | 1157.06 | 1180.2 | 5378.77 |
| Taken off overtime (hard) | Next, up to the overtime hours if we stay |   | 0 | 77.315 | 36.3003 | 0 | 0 | 113.615 |
| Left over (soft) | Time we get back but still pay for |   | 0 | 0 | 0 | 0 | 0 | 0 |
| Hard benefits |   |   |   |   |   |   |   |   |
| Temps not used | Hours x agency rate that year |   | 34159 | 40071.1 | 43796.2 | 47533.4 | 49938.6 | 215498 |
| Overtime not worked | Hours x overtime rate that year |   | 0 | 3383.47 | 1636.23 | 0 | 0 | 5019.7 |
| Not paid out on keying mistakes | Paid out if we stay x cut in mistakes x share live |   | 2267.68 | 2775.64 | 2831.15 | 2887.77 | 2945.53 | 13707.8 |
| Total hard benefit |   |   | 36426.7 | 46230.2 | 48263.6 | 50421.2 | 52884.1 | 234226 |
| Costs |   |   |   |   |   |   |   |   |
| Setup | Billed on signing | 6500 |   |   |   |   |   | 6500 |
| Vendor training | Billed on signing | 1800 |   |   |   |   |   | 1800 |
| Keelson interface setup | Not needed for this product | 0 |   |   |   |   |   | 0 |
| Subscription | Yearly fee with quoted increases, full year from January 1, 2027 |   | 14400 | 14976 | 15575 | 16198 | 16846 | 77995 |
| Connector support | Not needed for this product |   | 0 | 0 | 0 | 0 | 0 | 0 |
| Entries read (count) | Base count x volume x share live |   | 7989.15 | 9778.72 | 9974.29 | 10173.8 | 10377.3 | 48293.2 |
| Entries charged for (count) | Above what the yearly fee includes |   | 0 | 0 | 0 | 173.78 | 377.255 | 551.035 |
| Usage fees | Entries charged for x price, with quoted increases |   | 0 | 0 | 0 | 117.287 | 264.801 | 382.089 |
| Keelson interface access | Not needed for this product |   | 0 | 0 | 0 | 0 | 0 | 0 |
| Our time: setup and testing | Wei, hours x 2026 loaded rate | 1572 |   |   |   |   |   | 1572 |
| Our time: entry writer training | Writers x hours x 2026 loaded rate | 673.2 |   |   |   |   |   | 673.2 |
| Our time: upkeep | Wei, hours a month x months live x loaded rate that year |   | 1079.44 | 1334.19 | 1374.21 | 1415.44 | 1457.9 | 6661.18 |
| Total cost | Vendor fees plus our own time | 10545.2 | 15479.4 | 16310.2 | 16949.3 | 17730.8 | 18568.7 | 95583.5 |
| Result on hard dollars |   |   |   |   |   |   |   |   |
| Net, hard dollars | Hard benefit less total cost | -10545.2 | 20947.3 | 29920 | 31314.4 | 32690.4 | 34315.5 | 138642 |
| Discount factor | Year 0 is not discounted | 1 | 0.9174 | 0.8417 | 0.7722 | 0.7084 | 0.6499 |   |
| Present value | Total is the net present value | -10545.2 | 19217.7 | 25183.1 | 24180.4 | 23158.7 | 22302.7 | 103497 |
| Running total, not discounted | For payback | -10545.2 | 10402.1 | 40322.1 | 71636.4 | 104327 | 138642 |   |
| Payback month | Filled in the year the running total passes zero |   | 6.041 |   |   |   |   |   |
| Soft dollars (kept apart) |   |   |   |   |   |   |   |   |
| Left-over keying hours | Hours x straight-time rate that year |   | 0 | 0 | 0 | 0 | 0 | 0 |
| Broker time not spent on keying mistakes | Cost if we stay x cut in mistakes x share live |   | 1071.13 | 1350.4 | 1418.73 | 1490.52 | 1565.94 | 6896.71 |
| Total soft benefit |   |   | 1071.13 | 1350.4 | 1418.73 | 1490.52 | 1565.94 | 6896.71 |
| Present value |   |   | 982.69 | 1136.6 | 1095.52 | 1055.92 | 1017.75 | 5288.48 |
| Results |   |   |   |   |   |   |   |   |
| Five-year total cost |   | 95583.5 |   |   |   |   |   |   |
| Five-year hard benefit |   | 234226 |   |   |   |   |   |   |
| Net present value, hard dollars |   | 103497 |   |   |   |   |   |   |
| Payback from January 1, 2027, hard dollars (months) |   | 6.041 |   |   |   |   |   |   |
| Return on investment, hard dollars, not discounted |   | 1.4505 |   |   |   |   |   |   |
| Present value of soft dollars |   | 5288.48 |   |   |   |   |   |   |
| Net present value, hard plus soft dollars |   | 108786 |   |   |   |   |   |   |
| Passes both tests on hard dollars? |   | Yes |   |   |   |   |   |   |

**Sheet: Merrow**

| Merrow Docksight against staying as we are |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quote MD-4471 plus Keelson quote Part 2 (interface access). Hard and soft dollars are kept apart. |   |   |   |   |   |   |   |   |
|   | How it is worked out | Year 0 (2026) | 2027 | 2028 | 2029 | 2030 | 2031 | Five-year total |
| Drivers |   |   |   |   |   |   |   |   |
| Share of the year live | Months live in 2027 / 12, then full years |   | 0.6667 | 1 | 1 | 1 | 1 |   |
| Volume factor | Stay as we are sheet |   | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |   |
| Pay and agency rate factor | Stay as we are sheet |   | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 |   |
| Keying hours saved |   |   |   |   |   |   |   |   |
| Hours saved | Full base-year saving x volume x share live |   | 1334.17 | 2041.27 | 2082.1 | 2123.74 | 2166.21 | 9747.49 |
| Taken off temps (hard) | First, up to the temp hours if we stay |   | 972.801 | 1034.82 | 1098.08 | 1162.6 | 1228.41 | 5496.7 |
| Taken off overtime (hard) | Next, up to the overtime hours if we stay |   | 361.364 | 635 | 635 | 635 | 635 | 2901.36 |
| Left over (soft) | Time we get back but still pay for |   | 0 | 371.454 | 349.022 | 326.142 | 302.804 | 1349.42 |
| Hard benefits |   |   |   |   |   |   |   |   |
| Temps not used | Hours x agency rate that year |   | 36572.5 | 40071.1 | 43796.2 | 47760.8 | 51978.4 | 220179 |
| Overtime not worked | Hours x overtime rate that year |   | 15353.5 | 27788.9 | 28622.6 | 29481.3 | 30365.7 | 131612 |
| Not paid out on keying mistakes | Paid out if we stay x cut in mistakes x share live |   | 4716.77 | 7216.66 | 7360.99 | 7508.21 | 7658.38 | 34461 |
| Total hard benefit |   |   | 56642.7 | 75076.7 | 79779.8 | 84750.3 | 90002.5 | 386252 |
| Costs |   |   |   |   |   |   |   |   |
| Connector build and setup | Billed on signing | 21500 |   |   |   |   |   | 21500 |
| Vendor training | Billed on signing | 3200 |   |   |   |   |   | 3200 |
| Keelson interface setup | Billed on signing | 750 |   |   |   |   |   | 750 |
| Platform fee | Yearly fee with quoted increases, full year from January 1, 2027 |   | 24600 | 24600 | 24600 | 25830 | 27121.5 | 126752 |
| Connector support | Yearly fee with quoted increases |   | 4200 | 4200 | 4200 | 4410 | 4630.5 | 21640.5 |
| Pages read (count) | Base count x volume x share live |   | 30103.6 | 46058.5 | 46979.7 | 47919.3 | 48877.7 | 219939 |
| Pages charged for (count) | Above what the yearly fee includes |   | 30103.6 | 46058.5 | 46979.7 | 47919.3 | 48877.7 | 219939 |
| Usage fees | Pages charged for x price, with quoted increases |   | 5418.65 | 8290.53 | 8456.34 | 9056.74 | 9699.77 | 40922 |
| Keelson interface access | 12 monthly fees, with quoted increases |   | 2700 | 2808 | 2920.32 | 3037.13 | 3158.62 | 14624.1 |
| Our time: setup and testing | Wei, hours x 2026 loaded rate | 4978 |   |   |   |   |   | 4978 |
| Our time: entry writer training | Writers x hours x 2026 loaded rate | 1346.4 |   |   |   |   |   | 1346.4 |
| Our time: upkeep | Wei, hours a month x months live x loaded rate that year |   | 2158.88 | 3335.47 | 3435.53 | 3538.6 | 3644.76 | 16113.2 |
| Total cost | Vendor fees plus our own time | 31774.4 | 39077.5 | 43234 | 43612.2 | 45872.5 | 48255.1 | 251826 |
| Result on hard dollars |   |   |   |   |   |   |   |   |
| Net, hard dollars | Hard benefit less total cost | -31774.4 | 17565.2 | 31842.7 | 36167.6 | 38877.8 | 41747.3 | 134426 |
| Discount factor | Year 0 is not discounted | 1 | 0.9174 | 0.8417 | 0.7722 | 0.7084 | 0.6499 |   |
| Present value | Total is the net present value | -31774.4 | 16114.8 | 26801.4 | 27928.1 | 27542 | 27132.9 | 93744.8 |
| Running total, not discounted | For payback | -31774.4 | -14209.2 | 17633.5 | 53801.1 | 92678.9 | 134426 |   |
| Payback month | Filled in the year the running total passes zero |   |   | 17.3548 |   |   |   |   |
| Soft dollars (kept apart) |   |   |   |   |   |   |   |   |
| Left-over keying hours | Hours x straight-time rate that year |   | 0 | 13264.6 | 12837.5 | 12355.8 | 11815.8 | 50273.6 |
| Broker time not spent on keying mistakes | Cost if we stay x cut in mistakes x share live |   | 2227.96 | 3511.04 | 3688.69 | 3875.34 | 4071.43 | 17374.5 |
| Total soft benefit |   |   | 2227.96 | 16775.6 | 16526.2 | 16231.1 | 15887.2 | 67648 |
| Present value |   |   | 2044 | 14119.7 | 12761.2 | 11498.5 | 10325.6 | 50749 |
| Results |   |   |   |   |   |   |   |   |
| Five-year total cost |   | 251826 |   |   |   |   |   |   |
| Five-year hard benefit |   | 386252 |   |   |   |   |   |   |
| Net present value, hard dollars |   | 93744.8 |   |   |   |   |   |   |
| Payback from January 1, 2027, hard dollars (months) |   | 17.3548 |   |   |   |   |   |   |
| Return on investment, hard dollars, not discounted |   | 0.5338 |   |   |   |   |   |   |
| Present value of soft dollars |   | 50749 |   |   |   |   |   |   |
| Net present value, hard plus soft dollars |   | 144494 |   |   |   |   |   |   |
| Passes both tests on hard dollars? |   | Yes |   |   |   |   |   |   |

**Sheet: What if**

| What if |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One change at a time, hard dollars only. Pass means net present value above zero and payback inside the limit on Inputs. |   |   |   |   |   |   |   |
|   | Keelson |   |   | Merrow |   |   |   |
| Case | Net present value | Payback, months | Passes? | Net present value | Payback, months | Passes? | Ahead on hard dollars |
| As planned | 103497 | 6.041 | Yes | 93744.8 | 17.3548 | Yes | Keelson by \$9,753 |
| Kevin's three |   |   |   |   |   |   |   |
| Keying hours saved come in 25% lower | 60860.8 | 10.1989 | Yes | 55503.4 | 25.1034 | No | Keelson by \$5,357 |
| No volume growth | 95475 | 6.2543 | Yes | 67574.7 | 18.6393 | Yes | Keelson by \$27,900 |
| Go-live slips 3 months | 93768.8 | 12.0811 | Yes | 75850.8 | 24.6208 | No | Keelson by \$17,918 |
| Extra cases |   |   |   |   |   |   |   |
| Extra: keying hours saved 10% lower | 86158.7 | 7.2181 | Yes | 88544.3 | 19.491 | Yes | Merrow by \$2,386 |
| Extra: no saving on corrections at all | 92934.4 | 6.7744 | Yes | 67362.9 | 21.2224 | Yes | Keelson by \$25,572 |
| Extra: saved hours matched month by month (By month sheet) | 81624.4 | 7.5467 | Yes | 39290.9 | 29.7602 | No | Keelson by \$42,334 |
| Why 10% fewer hours puts Merrow ahead but 25% fewer does not: as planned, Merrow saves more hours than we have temps and overtime to cut. |   |   |   |   |   |   |   |
| The first hours it loses are soft ones, so its hard dollars hold up. Keelson loses hard dollars from the first hour. By 25%, Merrow has used up that cushion. |   |   |   |   |   |   |   |
| A slip moves the months live and the pages read. Yearly fees still run from January 1, 2027. |   |   |   |   |   |   |   |

**Sheet: Growth break-even**

| How fast volume has to grow before Merrow beats Keelson on hard dollars |   |   |   |   |
|---|---|---|---|---|
| The growth rate is applied every year from the base year, to entries, lines, pages and corrections, under all three choices. |   |   |   |   |
| Answer | 0.0306 | a year. Plan is 2.0%. |   |   |
| At that rate both come to \$108,238. Keyed entries in 2031 would be 10,929 instead of 10,377 at the planned rate. |   |   |   |   |
| Net present value on hard dollars at each growth rate |   |   |   |   |
| Growth a year | Keelson | Merrow | Merrow less Keelson | Merrow moves ahead after |
| 0 | 95475 | 67574.7 | -27900.3 |   |
| 0.01 | 99465.5 | 80483.4 | -18982.2 |   |
| 0.02 | 103497 | 93744.8 | -9752.6 |   |
| 0.03 | 107945 | 107367 | -578.126 |   |
| 0.04 | 112574 | 121357 | 8783.43 | 0.03 |
| 0.05 | 117467 | 135724 | 18257.2 |   |
| 0.06 | 122485 | 150476 | 27990.3 |   |
| 0.07 | 127632 | 165031 | 37398.9 |   |
| 0.08 | 132909 | 178339 | 45430 |   |
| 0.09 | 138320 | 191029 | 52709 |   |
| 0.1 | 143867 | 203132 | 59265.1 |   |
| 0.11 | 149554 | 215522 | 65968.5 |   |
| 0.12 | 155383 | 227455 | 72072.7 |   |
| 0.13 | 161356 | 239010 | 77653.9 |   |
| 0.14 | 167478 | 250843 | 83364.9 |   |
| 0.15 | 173751 | 263104 | 89352.5 |   |
| 0.16 | 180179 | 275853 | 95674.1 |   |
| 0.17 | 186763 | 288909 | 102145 |   |
| 0.18 | 193508 | 301982 | 108473 |   |
| 0.19 | 200417 | 314856 | 114439 |   |
| 0.2 | 207493 | 328199 | 120706 |   |
| Closing in on the exact rate (halves the gap each step) |   |   |   |   |
| Low | High | Middle | Merrow less Keelson at the middle | Step |
| 0.03 | 0.04 | 0.035 | 4071.81 | 1 |
| 0.03 | 0.035 | 0.0325 | 1731.48 | 2 |
| 0.03 | 0.0325 | 0.0312 | 569.508 | 3 |
| 0.03 | 0.0312 | 0.0306 | -4.7962 | 4 |
| 0.0306 | 0.0312 | 0.0309 | 282.234 | 5 |
| 0.0306 | 0.0309 | 0.0308 | 138.689 | 6 |
| 0.0306 | 0.0308 | 0.0307 | 66.9385 | 7 |
| 0.0306 | 0.0307 | 0.0307 | 31.0693 | 8 |
| 0.0306 | 0.0307 | 0.0306 | 13.1361 | 9 |
| 0.0306 | 0.0306 | 0.0306 | 4.1698 | 10 |
| 0.0306 | 0.0306 | 0.0306 | -0.3132 | 11 |
| 0.0306 | 0.0306 | 0.0306 | 1.9283 | 12 |
| 0.0306 | 0.0306 | 0.0306 | 0.8075 | 13 |
| 0.0306 | 0.0306 | 0.0306 | 0.2472 | 14 |
| Growth helps Merrow more because each added keying hour would have gone to a temp. That gives Merrow's spare saved hours something real to replace. The same growth pushes Keelson over 10,000 entries a year. |   |   |   |   |

(1 chart on this sheet)

**Sheet: By month**

| Extra check: matching saved hours to overtime and temps month by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not part of Kevin's method, which works on yearly totals. Temps only worked in six months of the base year, so this shows how much of the saving depends on moving hours between months. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Base year by calendar month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Temp hours | OT hours | PDF entries | PDF lines | Paper entries | Paper lines | Keying by hand, hours | Keelson saves, hours | Merrow saves, hours | Keelson: usable | Merrow: usable |   |   |   |   |
| 2026-01-01 | 0 | 41 | 602 | 3533 | 121 | 877 | 232.66 | 79.0004 | 148.523 | 41 | 41 |   |   |   |   |
| 2026-02-01 | 0 | 39.5 | 610 | 3542 | 106 | 715 | 225.159 | 78.4654 | 144.753 | 39.5 | 39.5 |   |   |   |   |
| 2026-03-01 | 152 | 66 | 762 | 4802 | 114 | 819 | 288.85 | 102.408 | 186.934 | 102.408 | 186.934 |   |   |   |   |
| 2026-04-01 | 160 | 61.5 | 739 | 4436 | 120 | 792 | 273.64 | 96.5267 | 176.655 | 96.5267 | 176.655 |   |   |   |   |
| 2026-05-01 | 144 | 58 | 682 | 4101 | 112 | 690 | 251.268 | 89.0347 | 162.43 | 89.0347 | 162.43 |   |   |   |   |
| 2026-06-01 | 128 | 63 | 720 | 4505 | 113 | 685 | 268.862 | 96.0703 | 174.373 | 96.0703 | 174.373 |   |   |   |   |
| 2026-07-01 | 0 | 36 | 577 | 3766 | 118 | 714 | 231.182 | 80.3568 | 148.887 | 36 | 36 |   |   |   |   |
| 2026-08-01 | 0 | 52.5 | 715 | 4624 | 103 | 559 | 266.011 | 96.7306 | 173.534 | 52.5 | 52.5 |   |   |   |   |
| 2026-09-01 | 168 | 64 | 678 | 4352 | 129 | 805 | 266.469 | 93.0897 | 171.798 | 93.0897 | 171.798 |   |   |   |   |
| 2026-10-01 | 160 | 71 | 747 | 4344 | 143 | 881 | 277.896 | 96.4778 | 178.478 | 96.4778 | 178.478 |   |   |   |   |
| 2025-11-01 | 0 | 44.5 | 612 | 4020 | 90 | 616 | 235.71 | 84.2435 | 153.036 | 44.5 | 44.5 |   |   |   |   |
| 2025-12-01 | 0 | 38 | 572 | 3493 | 114 | 753 | 222.345 | 76.5441 | 142.606 | 38 | 38 |   |   |   |   |
| Year | 912 | 635 | 8016 | 49518 | 1383 | 8906 | 3040.05 | 1068.95 | 1962.01 | 825.107 | 1302.17 |   |   |   |   |
| Usable means no more than the temp and overtime hours booked that same month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result by year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | 2027 | 2028 | 2029 | 2030 | 2031 | Net present value | Payback, months |   |   |   |   |   |   |
| Keelson: temps and overtime cut, yearly totals |   |   | 34159 | 43454.6 | 45432.5 | 47533.4 | 49938.6 |   |   |   |   |   |   |   |   |
| Keelson: temps and overtime cut, month by month |   |   | 29979.7 | 36325.8 | 39064.4 | 41968.5 | 45047.4 |   |   |   |   |   |   |   |   |
| Keelson: net, hard dollars, month by month |   |   | 16767.9 | 22791.3 | 24946.3 | 27125.5 | 29424.3 | 81624.4 | 7.5467 |   |   |   |   |   |   |
| Merrow: temps and overtime cut, yearly totals |   |   | 51925.9 | 67860.1 | 72418.8 | 77242.1 | 82344.1 |   |   |   |   |   |   |   |   |
| Merrow: temps and overtime cut, month by month |   |   | 34720.1 | 56126.9 | 59803.4 | 63691 | 67801.2 |   |   |   |   |   |   |   |   |
| Merrow: net, hard dollars, month by month |   |   | 359.344 | 20109.6 | 23552.2 | 25326.8 | 27204.4 | 39290.9 | 29.7602 |   |   |   |   |   |   |
| Corrections, costs and everything else are as on the product sheets. Growth in temp hours is spread across months in line with keying hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month by month, 2027 to 2031 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Keelson |   |   |   |   | Merrow |   |   |   |   |
| Year | Month | Volume factor | Temp hours if we stay | OT hours if we stay | Rate factor | Live? | Hours saved | Off temps | Off overtime | \$ cut | Live? | Hours saved | Off temps | Off overtime | \$ cut |
| 2027 | 1 | 1.02 | 4.6532 | 41 | 1.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 2 | 1.02 | 4.5032 | 39.5 | 1.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 3 | 1.02 | 157.777 | 66 | 1.03 | 1 | 104.456 | 104.456 | 0 | 3927.01 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 4 | 1.02 | 165.473 | 61.5 | 1.03 | 1 | 98.4572 | 98.4572 | 0 | 3701.5 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 5 | 1.02 | 149.025 | 58 | 1.03 | 1 | 90.8154 | 90.8154 | 0 | 3414.2 | 1 | 165.679 | 149.025 | 16.6537 | 6310.18 |
| 2027 | 6 | 1.02 | 133.377 | 63 | 1.03 | 1 | 97.9917 | 97.9917 | 0 | 3684 | 1 | 177.861 | 133.377 | 44.4832 | 6904.3 |
| 2027 | 7 | 1.02 | 4.6236 | 36 | 1.03 | 1 | 81.9639 | 4.6236 | 36 | 1703.38 | 1 | 151.865 | 4.6236 | 36 | 1703.38 |
| 2027 | 8 | 1.02 | 5.3202 | 52.5 | 1.03 | 1 | 98.6652 | 5.3202 | 52.5 | 2430.61 | 1 | 177.005 | 5.3202 | 52.5 | 2430.61 |
| 2027 | 9 | 1.02 | 173.329 | 64 | 1.03 | 1 | 94.9515 | 94.9515 | 0 | 3569.7 | 1 | 175.234 | 173.329 | 1.9045 | 6597.24 |
| 2027 | 10 | 1.02 | 165.558 | 71 | 1.03 | 1 | 98.4074 | 98.4074 | 0 | 3699.63 | 1 | 182.048 | 165.558 | 16.49 | 6924.77 |
| 2027 | 11 | 1.02 | 4.7142 | 44.5 | 1.03 | 1 | 85.9284 | 4.7142 | 44.5 | 2067.92 | 1 | 156.097 | 4.7142 | 44.5 | 2067.92 |
| 2027 | 12 | 1.02 | 4.4469 | 38 | 1.03 | 1 | 78.075 | 4.4469 | 38 | 1781.71 | 1 | 145.458 | 4.4469 | 38 | 1781.71 |
| 2028 | 1 | 1.0404 | 9.3995 | 41 | 1.0609 | 1 | 82.192 | 9.3995 | 41 | 2158.22 | 1 | 154.523 | 9.3995 | 41 | 2158.22 |
| 2028 | 2 | 1.0404 | 9.0964 | 39.5 | 1.0609 | 1 | 81.6354 | 9.0964 | 39.5 | 2080.84 | 1 | 150.601 | 9.0964 | 39.5 | 2080.84 |
| 2028 | 3 | 1.0404 | 163.669 | 66 | 1.0609 | 1 | 106.545 | 106.545 | 0 | 4125.72 | 1 | 194.486 | 163.669 | 30.8164 | 7686.34 |
| 2028 | 4 | 1.0404 | 171.055 | 61.5 | 1.0609 | 1 | 100.426 | 100.426 | 0 | 3888.8 | 1 | 183.792 | 171.055 | 12.7368 | 7181.13 |
| 2028 | 5 | 1.0404 | 154.151 | 58 | 1.0609 | 1 | 92.6317 | 92.6317 | 0 | 3586.96 | 1 | 168.993 | 154.151 | 14.8415 | 6618.67 |
| 2028 | 6 | 1.0404 | 138.862 | 63 | 1.0609 | 1 | 99.9515 | 99.9515 | 0 | 3870.41 | 1 | 181.418 | 138.862 | 42.5557 | 7239.46 |
| 2028 | 7 | 1.0404 | 9.3397 | 36 | 1.0609 | 1 | 83.6032 | 9.3397 | 36 | 1937.1 | 1 | 154.902 | 9.3397 | 36 | 1937.1 |
| 2028 | 8 | 1.0404 | 10.7469 | 52.5 | 1.0609 | 1 | 100.638 | 10.7469 | 52.5 | 2713.66 | 1 | 180.545 | 10.7469 | 52.5 | 2713.66 |
| 2028 | 9 | 1.0404 | 178.765 | 64 | 1.0609 | 1 | 96.8506 | 96.8506 | 0 | 3750.33 | 1 | 178.739 | 178.739 | 0 | 6921.27 |
| 2028 | 10 | 1.0404 | 171.227 | 71 | 1.0609 | 1 | 100.376 | 100.376 | 0 | 3886.83 | 1 | 185.689 | 171.227 | 14.4619 | 7263.28 |
| 2028 | 11 | 1.0404 | 9.5227 | 44.5 | 1.0609 | 1 | 87.6469 | 9.5227 | 44.5 | 2316.16 | 1 | 159.219 | 9.5227 | 44.5 | 2316.16 |
| 2028 | 12 | 1.0404 | 8.9827 | 38 | 1.0609 | 1 | 79.6365 | 8.9827 | 38 | 2010.8 | 1 | 148.368 | 8.9827 | 38 | 2010.8 |
| 2029 | 1 | 1.0612 | 14.2407 | 41 | 1.0927 | 1 | 83.8359 | 14.2407 | 41 | 2416.06 | 1 | 157.613 | 14.2407 | 41 | 2416.06 |
| 2029 | 2 | 1.0612 | 13.7816 | 39.5 | 1.0927 | 1 | 83.2681 | 13.7816 | 39.5 | 2330.13 | 1 | 153.613 | 13.7816 | 39.5 | 2330.13 |
| 2029 | 3 | 1.0612 | 169.68 | 66 | 1.0927 | 1 | 108.676 | 108.676 | 0 | 4334.48 | 1 | 198.376 | 169.68 | 28.6958 | 8061.07 |
| 2029 | 4 | 1.0612 | 176.749 | 61.5 | 1.0927 | 1 | 102.435 | 102.435 | 0 | 4085.57 | 1 | 187.468 | 176.749 | 10.7187 | 7532.7 |
| 2029 | 5 | 1.0612 | 159.38 | 58 | 1.0927 | 1 | 94.4843 | 94.4843 | 0 | 3768.46 | 1 | 172.373 | 159.38 | 12.9929 | 6942.44 |
| 2029 | 6 | 1.0612 | 144.457 | 63 | 1.0927 | 1 | 101.951 | 101.951 | 0 | 4066.25 | 1 | 185.046 | 144.457 | 40.5895 | 7591.15 |

… (30 more rows in the original file)

**Sheet: Notes and checks**

| Assumptions, open points and checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assumptions made where the files left room |   |   |   |   |   |   |   |
| 1 | Keying hours in the base year are trial minutes times our real volume. The files have no timesheet of keying hours. The extra temp hours from growth are 2% a year of those hours. |   |   |   |   |   |   |
| 2 | FAX is counted as paper, the same as SCN, as the trial notes say. EDI and XLS entries are left out of hours saved and of both vendors' usage. |   |   |   |   |   |   |
| 3 | Keelson's 10,000 included entries are counted on keyed entries only and are not cut down for the part year in 2027. The count first passes 10,000 in 2030. |   |   |   |   |   |   |
| 4 | Merrow's fees go up 5% in January 2030 and again in January 2031, the maximum after the 36-month term. Platform, connector support and page rate all go up. |   |   |   |   |   |   |
| 5 | Keelson interface access for Merrow is \$225 a month for all 12 months of 2027, because the quote starts it on January 1. |   |   |   |   |   |   |
| 6 | Corrections are cut by the overall share in the trial. Trial counts are small (21, 16 and 8 fields wrong), so treat the correction savings as a rough guide. The Corrections sheet shows that splitting by document type changes little. |   |   |   |   |   |   |
| 7 | No learning dip after go-live, and no page charges during Merrow's testing in April. |   |   |   |   |   |   |
| 8 | A slip in go-live moves the months live only. Yearly fees still run from January 1, 2027. |   |   |   |   |   |   |
| 9 | Merrow's 15 users is taken as enough: 8 entry writers plus temps and Wei. If brokers need their own log-ins, check the count. |   |   |   |   |   |   |
| Open points |   |   |   |   |   |   |   |
| 1 | The export covers one year, so the files do not show how fast we have really been growing. A count of keyed entries for November 2024 to October 2025 would show which side of the break-even we are on. |   |   |   |   |   |   |
| 2 | Temp and overtime savings are only hard dollars if Lori books fewer hours. Temps were only here March to June, September and October. See the By month sheet. |   |   |   |   |   |   |
| 3 | Temps were billed for 912 hours. The entries under the TMP code come to the hours shown at right at trial speed. If temps do more than key, check that the rest of their work can stop or be covered too. | 91.3722 |   |   |   |   |   |
| 4 | Keelson's setup maps invoice layouts for our 20 largest clients. All 53 of our clients send some invoices we key, and the 20 largest by keyed entries are 69% of them. Ask Mason whether the trial account was already mapped, and what happens with the other 33. |   |   |   |   |   |   |
| 5 | If we leave Merrow before 36 months, the rest of the platform fee is due: \$49,200 at the end of 2027, \$24,600 at the end of 2028. Keelson is month to month after 2027 with 60 days notice. |   |   |   |   |   |   |
| 6 | Both quotes run out on December 31, 2026. The Year 0 costs assume signing before then. |   |   |   |   |   |   |
| Checks |   |   |   |   |   |   |   |
|   | Check | This workbook | Should be | Result |   |   |   |
|   | Entries in the export | 17711 | 17711 | OK |   |   |   |
|   | Every entry has a known document source | 17711 | 17711 | OK |   |   |   |
|   | Trial entries: emailed PDF (trial notes say 54) | 54 | 54 | OK |   |   |   |
|   | Trial entries: paper (trial notes say 18) | 18 | 18 | OK |   |   |   |
|   | Overtime dollars in the GL = hours x 2026 rate | 26193.8 | 26193.8 | OK |   |   |   |
|   | Temp dollars in the GL = hours x 2026 rate | 33288 | 33288 | OK |   |   |   |
|   | Correction log lines with a known cause | 98 | 98 | OK |   |   |   |
|   | Keelson: temps + overtime + left over = hours saved | 5492.38 | 5492.38 | OK |   |   |   |
|   | Merrow: temps + overtime + left over = hours saved | 9747.49 | 9747.49 | OK |   |   |   |
|   | Keelson net present value = spend if we stay less spend with Keelson | 103497 | 103497 | OK |   |   |   |
|   | Merrow net present value = spend if we stay less spend with Merrow | 93744.8 | 93744.8 | OK |   |   |   |
|   | Keelson: Calc row agrees with the Keelson sheet | 103497 | 103497 | OK |   |   |   |
|   | Merrow: Calc row agrees with the Merrow sheet | 93744.8 | 93744.8 | OK |   |   |   |
|   | Payback agrees, both products | 23.3958 | 23.3958 | OK |   |   |   |
|   | At the break-even growth rate the two are equal (difference) | 0.2472 | 0 | OK |   |   |   |
|   | Monthly keying hours add up to the year | 3040.05 | 3040.05 | OK |   |   |   |
|   | Monthly hours saved, Merrow, add up to the year | 1962.01 | 1962.01 | OK |   |   |   |
|   | All checks | All OK |   |   |   |   |   |
|   | Yearly spend with each product (remaining temps, overtime and corrections, plus product costs), used in the two spend checks above |   | 2027 | 2028 | 2029 | 2030 | 2031 |
|   | Keelson |   | 54033.9 | 49597.7 | 52995.3 | 56680.3 | 60399.9 |
|   | Merrow |   | 57416 | 47675 | 48142 | 50492.9 | 52968 |

**Sheet: Calc**

| Calculation rows behind What if and Growth break-even |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row reruns one product with its own growth, hours, go-live and corrections settings. Nothing to change here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Product | Growth | Hours factor | Slip, months | Corrections factor | Share live 2027 | Share live 2028 | Share live 2029 | Share live 2030 | Share live 2031 | Volume factor 2027 | Volume factor 2028 | Volume factor 2029 | Volume factor 2030 | Volume factor 2031 |
| As planned | Keelson | 0.02 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| As planned | Merrow | 0.02 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Hours lower | Keelson | 0.02 | 0.75 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Hours lower | Merrow | 0.02 | 0.75 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| No growth | Keelson | 0 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| No growth | Merrow | 0 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Go-live slips | Keelson | 0.02 | 1 | 3 | 1 | 0.5833 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Go-live slips | Merrow | 0.02 | 1 | 3 | 1 | 0.4167 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Extra hours lower | Keelson | 0.02 | 0.9 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Extra hours lower | Merrow | 0.02 | 0.9 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Extra no corrections saving | Keelson | 0.02 | 1 | 0 | 0 | 0.8333 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Extra no corrections saving | Merrow | 0.02 | 1 | 0 | 0 | 0.6667 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Growth grid | Keelson | 0 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Growth grid | Merrow | 0 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Growth grid | Keelson | 0.01 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.01 | 1.0201 | 1.0303 | 1.0406 | 1.051 |
| Growth grid | Merrow | 0.01 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.01 | 1.0201 | 1.0303 | 1.0406 | 1.051 |
| Growth grid | Keelson | 0.02 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Growth grid | Merrow | 0.02 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 |
| Growth grid | Keelson | 0.03 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 |
| Growth grid | Merrow | 0.03 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.03 | 1.0609 | 1.0927 | 1.1255 | 1.1593 |
| Growth grid | Keelson | 0.04 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.04 | 1.0816 | 1.1249 | 1.1699 | 1.2167 |
| Growth grid | Merrow | 0.04 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.04 | 1.0816 | 1.1249 | 1.1699 | 1.2167 |
| Growth grid | Keelson | 0.05 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 |
| Growth grid | Merrow | 0.05 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 |
| Growth grid | Keelson | 0.06 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.06 | 1.1236 | 1.191 | 1.2625 | 1.3382 |
| Growth grid | Merrow | 0.06 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.06 | 1.1236 | 1.191 | 1.2625 | 1.3382 |
| Growth grid | Keelson | 0.07 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.07 | 1.1449 | 1.225 | 1.3108 | 1.4026 |
| Growth grid | Merrow | 0.07 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.07 | 1.1449 | 1.225 | 1.3108 | 1.4026 |
| Growth grid | Keelson | 0.08 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.08 | 1.1664 | 1.2597 | 1.3605 | 1.4693 |
| Growth grid | Merrow | 0.08 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.08 | 1.1664 | 1.2597 | 1.3605 | 1.4693 |
| Growth grid | Keelson | 0.09 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.09 | 1.1881 | 1.295 | 1.4116 | 1.5386 |
| Growth grid | Merrow | 0.09 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.09 | 1.1881 | 1.295 | 1.4116 | 1.5386 |
| Growth grid | Keelson | 0.1 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.1 | 1.21 | 1.331 | 1.4641 | 1.6105 |
| Growth grid | Merrow | 0.1 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.1 | 1.21 | 1.331 | 1.4641 | 1.6105 |
| Growth grid | Keelson | 0.11 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.11 | 1.2321 | 1.3676 | 1.5181 | 1.6851 |
| Growth grid | Merrow | 0.11 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.11 | 1.2321 | 1.3676 | 1.5181 | 1.6851 |
| Growth grid | Keelson | 0.12 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.12 | 1.2544 | 1.4049 | 1.5735 | 1.7623 |
| Growth grid | Merrow | 0.12 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.12 | 1.2544 | 1.4049 | 1.5735 | 1.7623 |
| Growth grid | Keelson | 0.13 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.13 | 1.2769 | 1.4429 | 1.6305 | 1.8424 |
| Growth grid | Merrow | 0.13 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.13 | 1.2769 | 1.4429 | 1.6305 | 1.8424 |
| Growth grid | Keelson | 0.14 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.14 | 1.2996 | 1.4815 | 1.689 | 1.9254 |
| Growth grid | Merrow | 0.14 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.14 | 1.2996 | 1.4815 | 1.689 | 1.9254 |
| Growth grid | Keelson | 0.15 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.15 | 1.3225 | 1.5209 | 1.749 | 2.0114 |
| Growth grid | Merrow | 0.15 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.15 | 1.3225 | 1.5209 | 1.749 | 2.0114 |
| Growth grid | Keelson | 0.16 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.16 | 1.3456 | 1.5609 | 1.8106 | 2.1003 |
| Growth grid | Merrow | 0.16 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.16 | 1.3456 | 1.5609 | 1.8106 | 2.1003 |
| Growth grid | Keelson | 0.17 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.17 | 1.3689 | 1.6016 | 1.8739 | 2.1924 |
| Growth grid | Merrow | 0.17 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.17 | 1.3689 | 1.6016 | 1.8739 | 2.1924 |
| Growth grid | Keelson | 0.18 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.18 | 1.3924 | 1.643 | 1.9388 | 2.2878 |
| Growth grid | Merrow | 0.18 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.18 | 1.3924 | 1.643 | 1.9388 | 2.2878 |
| Growth grid | Keelson | 0.19 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.19 | 1.4161 | 1.6852 | 2.0053 | 2.3864 |
| Growth grid | Merrow | 0.19 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.19 | 1.4161 | 1.6852 | 2.0053 | 2.3864 |
| Growth grid | Keelson | 0.2 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.2 | 1.44 | 1.728 | 2.0736 | 2.4883 |
| Growth grid | Merrow | 0.2 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.2 | 1.44 | 1.728 | 2.0736 | 2.4883 |
| Break-even step | Keelson | 0.035 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.035 | 1.0712 | 1.1087 | 1.1475 | 1.1877 |
| Break-even step | Merrow | 0.035 | 1 | 0 | 1 | 0.6667 | 1 | 1 | 1 | 1 | 1.035 | 1.0712 | 1.1087 | 1.1475 | 1.1877 |
| Break-even step | Keelson | 0.0325 | 1 | 0 | 1 | 0.8333 | 1 | 1 | 1 | 1 | 1.0325 | 1.0661 | 1.1007 | 1.1365 | 1.1734 |

… (25 more rows and more columns in the original file)

**Sheet: Labor**

| Overtime, temps and 2026 rates |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from entry\_dept\_labor\_nov25-oct26.xlsx. Blue cells are inputs. |   |   |   |   |   |   |
| Month | OT hours | OT \$ | Temp hours | Temp \$ | OT \$/hr | Temp \$/hr |
| 2025-11-01 | 44.5 | 1835.62 | 0 | 0 | 41.2499 |   |
| 2025-12-01 | 38 | 1567.5 | 0 | 0 | 41.25 |   |
| 2026-01-01 | 41 | 1691.25 | 0 | 0 | 41.25 |   |
| 2026-02-01 | 39.5 | 1629.38 | 0 | 0 | 41.2501 |   |
| 2026-03-01 | 66 | 2722.5 | 152 | 5548 | 41.25 | 36.5 |
| 2026-04-01 | 61.5 | 2536.88 | 160 | 5840 | 41.2501 | 36.5 |
| 2026-05-01 | 58 | 2392.5 | 144 | 5256 | 41.25 | 36.5 |
| 2026-06-01 | 63 | 2598.75 | 128 | 4672 | 41.25 | 36.5 |
| 2026-07-01 | 36 | 1485 | 0 | 0 | 41.25 |   |
| 2026-08-01 | 52.5 | 2165.62 | 0 | 0 | 41.2499 |   |
| 2026-09-01 | 64 | 2640 | 168 | 6132 | 41.25 | 36.5 |
| 2026-10-01 | 71 | 2928.75 | 160 | 5840 | 41.25 | 36.5 |
| 12 months | 635 | 26193.8 | 912 | 33288 |   |   |
| 2026 rate | \$ per hour | How built |   |   |   |   |
| Entry writer, straight time, loaded | 33.66 | \$25.50 average base x 1.32 (taxes, health, 401k, PTO) |   |   |   |   |
| Entry writer, overtime | 41.25 | Time and a half plus payroll tax |   |   |   |   |
| Agency temp | 36.5 | Corktown bill rate |   |   |   |   |
| Licensed broker, loaded | 47.8 | \$36.21 average base x 1.32 |   |   |   |   |
| Systems administrator, loaded | 52.4 | \$39.70 base x 1.32 |   |   |   |   |
| 8 entry writers, all full time. No open positions in the 2027 budget. Overtime and temps are there for keying backlog (labor file). |   |   |   |   |   |   |

… (3 more sheets in the original file: Trial, Corrections, Entry data)

## invoice\_reader\_one\_page.docx

[Open the file](output/invoice_reader_one_page.docx) · Word document, 38 KB

#### Invoice reader: Keelson, Merrow, or keep keying

For Debra. Decision Monday, November 23, 2026. Detail is in invoice_reader_cost_benefit.xlsx.

**Recommendation: go with Keelson InvoiceReader.** Both products beat staying as we are, and both pass our two tests: net present value above zero, and payback inside 24 months. Keelson is about \$9,800 ahead on hard dollars, costs a third as much to start, and pays back in 6 months instead of 17. It passes in every what-if, and Merrow does not. The lead is small, and faster growth would reverse it.

| **2027 to 2031, compared with staying**     | **Stay as we are** | **Keelson**   | **Merrow**   |
|---------------------------------------------|--------------------|---------------|--------------|
| Up-front cost, 2026                         | \$0                | \$10,545      | \$31,774     |
| Five-year total cost, our own time included | \$0                | \$95,584      | \$251,826    |
| Five-year hard benefit                      | \$0                | \$234,226     | \$386,252    |
| **Net present value, hard dollars**         | **\$0**            | **\$103,497** | **\$93,745** |
| Payback from January 1, 2027                | n/a                | 6.0 months    | 17.4 months  |
| Return on investment                        | n/a                | 145%          | 53%          |
| Soft dollars, kept separate (present value) | \$0                | \$5,288       | \$50,749     |
| Net present value if soft dollars are added | \$0                | \$108,786     | \$144,494    |

Hard dollars are temps, overtime and correction payouts we would stop paying. If we stay as we are, those three cost about \$422,900 over the five years. Soft dollars are time we get back but still pay for.

##### How fast volume has to grow before Merrow wins

**About 3.1% a year, every year through 2031.** We plan on 2%. At 3.1% we would key about 10,900 entries in 2031 instead of 10,400. Below that rate Keelson is ahead on hard dollars. Above it, Merrow is.

##### What could change the answer

| **Hard-dollar net present value (payback)** | **Keelson**            | **Merrow**                        |
|---------------------------------------------|------------------------|-----------------------------------|
| Keying hours saved come in 25% lower        | \$60,861 (10.2 months) | \$55,503 (25.1 months), misses 24 |
| No volume growth                            | \$95,475 (6.3 months)  | \$67,575 (18.6 months)            |
| Go-live slips three months                  | \$93,769 (12.1 months) | \$75,851 (24.6 months), misses 24 |

- **Our real growth.** Our files cover one year, so they do not show whether we are nearer 2% or 3%. The prior year's count of keyed entries would help settle it.

- **A small miss on hours.** If both readers save 10% fewer hours than in our trial, Merrow edges ahead by about \$2,400. It saves more hours than we have temps and overtime to cut, so it has some to lose.

- **Soft dollars.** Adding them puts Merrow ahead by about \$35,700. Most of that is 300 to 370 writer hours a year from 2028 that we would still be paying for, so I would not choose on it.

- **Whether the temps really go.** The savings are only real if we book fewer temp and overtime hours. Temps were here only six months of the past year. If saved hours can only offset temps and overtime in the same month, Keelson drops to \$81,624 and still passes. Merrow drops to \$39,291 and misses the payback limit.

- **Being locked in.** Merrow is a 36-month term, and leaving early means paying the rest of the platform fee. Keelson is month to month after 2027, so we can look at Merrow again if volume takes off.

##### If you agree

Sign Part 1 of the Keelson quote by December 31, 2026. Part 2 is only needed for Merrow. Keelson would be live March 1, 2027.
