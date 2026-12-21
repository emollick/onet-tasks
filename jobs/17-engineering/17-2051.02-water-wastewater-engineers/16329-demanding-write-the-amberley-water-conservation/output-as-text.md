# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Amberley\_Program\_Workbook.xlsx

[Open the file](output/Amberley_Program_Workbook.xlsx) · Excel workbook, 589 KB

**Sheet: Summary**

| Amberley Water Conservation Program 2027-2031: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything on this sheet is calculated. Change yellow cells on Inputs, Prices and Budget; results here move. |   |   |   |   |   |
| Maximum-day withdrawal, gal | 2027 | 2028 | 2029 | 2030 | 2031 |
| Without the program | 1,280,887.37 | 1,330,044.03 | 1,366,957.52 | 1,369,003.51 | 1,371,049.49 |
| With the program | 1,164,310.53 | 1,159,748.83 | 1,165,174.52 | 1,163,893.88 | 1,163,137.72 |
| Must not exceed | 1250000 | 1250000 | 1187500 | 1187500 | 1187500 |
| Room left | 85689.5 | 90251.2 | 22325.5 | 23606.1 | 24362.3 |
| Below the limit by | 0.0686 | 0.0722 | 0.0679 | 0.0689 | 0.0695 |
| Test met? | Yes | Yes | Yes | Yes | Yes |
| Program cost | 181456 | 201650 | 147559 | 150111 | 111886 |
| Key figures |   |   |   |   |   |
| Water for all 168 Quarry Hollow units? | Yes, with program | Tests all five summers on the Projection sheet |   |   |   |
| Program total, against \$900,000 | 792662 | Reserve is the difference |   |   |   |
| Highest corrected day in the record | 1,276,795.40 | June 30, 2025. 1,237,900 as registered |   |   |   |
| Days over the limit after correction | 9 | Eight in 2025, plus the July 14, 2026 break |   |   |   |
| Non-revenue water 2025, corrected | 0.2332 | 19.6% on uncorrected records |   |   |   |
| Non-revenue water 2031, with the program | 0.1577 | 10% is below the physical floor |   |   |   |
| Overnight irrigation through fire services, MG in 2025 | 8.8276 |   |   |   |   |
| AMI pay-back, years | 16.0269 | Claimed: about 4 |   |   |   |
| Both spending caps met? | Yes | Each year and in total |   |   |   |
| Overlook Terrace keeps 35 psi at the chosen PRV setting? | Yes | A lower setting saves more leakage but fails here |   |   |   |
| Sheets |   |   |   |   |   |
| Inputs, Prices, Budget | Change these. Yellow cells only. |   |   |   |   |
| Projection, Stress | The demonstration DEC asked for, year by year, and what breaks it. |   |   |   |   |
| Balance, MeterTest, NightFlow, MaxDay | 2025 water balance and the evidence under it. |   |   |   |   |
| Savings, PRV, QuarryHollow | How each saving and the new demand are figured. |   |   |   |   |
| Finance, Ideas | AMI, revenue, water loss in 2031, and what became of each idea. |   |   |   |   |
| Daily, Accounts | Source records. Reads and SCADA are summarized as values; everything after that is formula. |   |   |   |   |
| Internal file. The Accounts sheet lists customers by account number; do not send it with the Program. |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are the ones to change. Prices are on the Prices sheet; quantities by year are on the Budget sheet. |   |   |   |
| Item | Value | Unit | Source or basis |
| Permit |   |   |   |
| Limit, any calendar day | 1250000 | gal | Permit 3-3729-00118/00004, Special Condition 4 |
| Margin required once Quarry Hollow is fully occupied | 0.05 |   | DEC Notice of Incomplete Application, October 20, 2026, item 4 |
| Test value at full occupancy | 1187500 | gal | Limit less the margin |
| Well 2 meter correction |   |   |   |
| Factor stamped on the Well 2 flow tube | 1.1759 |   | Tri-County report TCF-26-0917 |
| Factor found in the converter | 1.1042 |   | Tri-County report TCF-26-0917 |
| Multiplier on registered Well 2 volume | 1.0649 |   | Agrees with the bench result: 1/(1-0.061) = 1.0650, and with pump rate 455/427 gpm = 1.066 |
| First day of error | 2024-03-19 |   | Daily record: lightning at Well 2, meter panel reset. Registered flow per motor hour falls from 455 to 427 gpm that day and stays there |
| System |   |   |   |
| Mains, whole system | 41.6 | mi | Data sheet |
| Mains, Mill Flats | 12.4 | mi | Data sheet |
| Metered services | 2372 |   | Data sheet; agrees with the customer export |
| Metered services, Mill Flats | 640 |   | Drawing AL-02; agrees with the customer export |
| Service line, curb stop to meter | 48 | ft | Data sheet, average |
| Average pressure, High Zone | 70 | psi | Data sheet |
| Average pressure, Mill Flats | 122 | psi | Data sheet |
| Population | 6600 |   | Data sheet |
| Unbilled use and default allowances, 2025 |   |   |   |
| Flushing, Mill Flats | 0.644 | MG | Field log, 2025 flushing entries |
| Flushing, High Zone | 0.936 | MG | Field log, 2025 flushing entries |
| Analyzer and sample taps | 500 | gal/day | Data sheet, counted in production |
| Firefighting, training and dead-end flushing | 0.1 | MG | Allowance. No records are kept |
| Other unauthorized use, share of billed volume | 0.0025 |   | AWWA default allowance |
| Data handling error, share of billed volume | 0.0025 |   | AWWA default allowance |
| Overnight draw through three private fire services |   |   |   |
| Hours per night | 4 | hr | SCADA and the July 2025 pressure logger: 1:00 to 5:00 a.m. |
| Lawn served | 14 | acres | Field log WO 26-1284, approximate |
| Share moved to odd dates | 0.6667 |   | Two of the three services. Detector-check bypass readings rose by similar amounts on all three (12,361, 14,185 and 13,782 units to Sept. 2025), so each is taken as one third |
| Irrigation measures |   |   |   |
| Sprinklers running on their correct day | 0.75 |   | Data sheet spot checks. SCADA supports it: the even/odd gap left after the overnight draw is about half what billing would give at full compliance |
| Audit and schedule: cut in average-season use | 0.1 | of site use | Engineering judgment, low end of published field results (roughly 6 to 15%). No Amberley data yet; checked in first-year reads |
| Audit and schedule: cut on the maximum day | 0.05 | of site use | Half the average figure: on the hottest days most of the water applied is needed by the lawn |
| Large site threshold | 500 | 1,000 gal/season | About 1 acre at 1 in. per week; nine metered sites qualify |
| Leak survey |   |   |   |
| Leaks found in the 2019 Mill Flats survey | 7 |   | Ideas list (Tuan) |
| Leakage removed in 2019, step test | 21 | gpm | Ideas list (Tuan) |
| Mains surveyed in 2019 | 12.4 | mi | Ideas list |
| Share of 2019 yield credited | 0.5 |   | Judgment. Allows for leaks not found, repairs that fail, and the Flats having been surveyed once already |
| Share in place for the first summer (2027) | 0.5 |   | Survey in April, repairs through July |
| Mill Flats pressure reducing valve |   |   |   |
| Downstream setting | 80 | psi | Lowest round setting that keeps the highest Overlook Terrace service at 35 psi at peak hour. See PRV sheet |
| Minimum pressure at highest service, peak hour | 35 | psi | Normal working pressure minimum, Ten States Standards |
| Static hydraulic grade | 838 | ft | Drawing AL-02 |
| Vault elevation | 575 | ft | Data sheet |
| Average Mill Flats service elevation | 555 | ft | Data sheet |
| Highest Overlook Terrace service | 668 | ft | Customer export, 12 Overlook Terrace |
| Head loss, vault to Overlook, peak hour | 9 | ft | 2023 model, data sheet |
| Leakage exponent N1 | 1 |   | M36 default for a mixed-material zone. 1.0 means leakage falls in proportion to pressure |
| Toilet rebates |   |   |   |
| Old / new flush volume | 3.5 | gal | Pre-1994 fixture |
| New fixture | 1.28 | gal | WaterSense |
| Flushes per person per day | 5 |   | Ideas list |
| People per service | 2.7825 |   | Population over services |
| Toilets per home | 2 |   | Assumed |
| Would have replaced anyway | 0.25 |   | Assumed |
| Quarry Hollow |   |   |   |

… (23 more rows in the original file)

**Sheet: Prices**

| Unit prices |   |   |   |
|---|---|---|---|
| 2026 quotes and blanket contracts from the pricing list. No escalation: Finance carries it separately. |   |   |   |
| Item | Price | Unit | Note |
| Acoustic leak survey | 285 | mile | Hudson Leak Locators, 10 mi minimum |
| Planned repair, main leak | 7800 | each | incl. restoration |
| Planned repair, service leak | 4100 | each | incl. restoration |
| PRV vault, Mill St and Depot St | 138000 | lump sum | from the 2025 Lake Secor Heights job |
| PRV design and DOH submittal | 16500 | lump sum |   |
| PRV contingency | 0.1 | of vault | Added here. Not in the pricing list |
| Well or zone meter verification and re-ranging | 2400 | each | Tri-County price for recalibration; used as a ceiling for the yearly check |
| 5/8 in. meter with radio, installed | 315 | each | 100 per year minimum |
| Meter 1-1/2 to 3 in., installed | 2900 | each | average |
| Large meter field test | 450 | each |   |
| Full AMI change-out | 1022000 | lump sum | Meridian, 2,372 endpoints |
| Irrigation audit, residential | 175 | each | schedule programmed |
| Irrigation audit, large site | 1450 | each | catch-can test and written schedule |
| Toilet rebate | 150 | each | incl. processing |
| Seasonal water-use inspector | 21500 | season | May to September, truck included |
| Mailing, all accounts | 3100 | each |   |
| Fire-line meter retrofit, 4 in. | 11500 | per line | paid by the customer, Leaf 17.B |
| Separate 2 in. irrigation service with meter and RPZ | 9800 | each | paid by the customer, Leaf 17.B |

**Sheet: Budget**

| Quantities and budget |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change yellow quantities or the Prices sheet. Both caps are checked at the bottom. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity by year | 2027 | 2028 | 2029 | 2030 | 2031 | Total | \$2027 | \$2028 | \$2029 | \$2030 | \$2031 | Total cost |
| Leak survey, miles | 41.6 | 0 | 12.4 | 14.6 | 14.6 | 83.2 | 11856 | 0 | 3534 | 4161 | 4161 | 23712 |
| Main leak repairs | 4 | 0 | 1 | 1 | 1 | 7 | 31200 | 0 | 7800 | 7800 | 7800 | 54600 |
| Service leak repairs | 9 | 0 | 2 | 2 | 2 | 15 | 36900 | 0 | 8200 | 8200 | 8200 | 61500 |
| PRV design and DOH submittal | 1 | 0 | 0 | 0 | 0 | 1 | 16500 | 0 | 0 | 0 | 0 | 16500 |
| PRV vault | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 151800 | 0 | 0 | 0 | 151800 |
| Large-site irrigation audits | 12 | 0 | 0 | 0 | 0 | 12 | 17400 | 0 | 0 | 0 | 0 | 17400 |
| Residential irrigation audits | 100 | 50 | 75 | 75 | 0 | 300 | 17500 | 8750 | 13125 | 13125 | 0 | 52500 |
| Toilet rebates | 90 | 30 | 90 | 90 | 0 | 300 | 13500 | 4500 | 13500 | 13500 | 0 | 45000 |
| Seasonal water-use inspector | 1 | 1 | 1 | 1 | 1 | 5 | 21500 | 21500 | 21500 | 21500 | 21500 | 107500 |
| Mailing to all accounts | 1 | 1 | 1 | 1 | 1 | 5 | 3100 | 3100 | 3100 | 3100 | 3100 | 15500 |
| Well and zone meter verification | 5 | 5 | 5 | 5 | 5 | 25 | 12000 | 12000 | 12000 | 12000 | 12000 | 60000 |
| Large customer meter tests | 0 | 0 | 39 | 0 | 0 | 39 | 0 | 0 | 17550 | 0 | 0 | 17550 |
| Large meters replaced after test | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 11600 | 0 | 11600 |
| 5/8 in. meters replaced, oldest first | 0 | 0 | 150 | 175 | 175 | 500 | 0 | 0 | 47250 | 55125 | 55125 | 157500 |
| Total |   |   |   |   |   |   | 181456 | 201650 | 147559 | 150111 | 111886 | 792662 |
| Annual cap and program cap |   |   |   |   |   |   | 210000 | 210000 | 210000 | 210000 | 210000 | 900000 |
| Left under the cap |   |   |   |   |   |   | 28544 | 8350 | 62441 | 59889 | 98114 | 107338 |
| Within cap? |   |   |   |   |   |   | Yes | Yes | Yes | Yes | Yes | Yes |
| Money left unspent is reserve for extra leak repairs or PRV bids above the estimate. It is not spent unless the VP Operations releases it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside the cap: meters, backflow preventers and irrigation services paid for by customers (Leaf 17.B) and everything at Quarry Hollow (Leaf 23). |   |   |   |   |   |   |   |   |   |   |   |   |
| Well 2 is to be reset in 2026, before the program starts. \$2,400 at the Tri-County price; not in this budget. |   |   |   |   |   |   |   |   |   |   |   |   |
| Audits and rebates are credited the summer after they are done. Repeat surveys after 2027 hold the gain and are given no added credit. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Projection**

| Maximum-day withdrawal, 2027-2031 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Design day is the worst in the record (2025 weather). Even and odd dates are carried separately; the higher one counts. Gallons. |   |   |   |   |   |   |
|   | 2027 | 2028 | 2029 | 2030 | 2031 | Note |
| Without the program |   |   |   |   |   |   |
| Leakage growth since 2025 | 4091.97 | 6137.96 | 8183.94 | 10229.9 | 12275.9 | Trend in winter flow, customers flat |
| Phase 1 share occupied in summer | 0 | 1 | 1 | 1 | 1 | First occupancy June 2028; counted as full that summer |
| Phase 2 share occupied in summer | 0 | 0 | 1 | 1 | 1 | Full occupancy June 2029 |
| Quarry Hollow as proposed, even dates | 0 | 47110.7 | 81978.2 | 81978.2 | 81978.2 |   |
| Quarry Hollow as proposed, odd dates | 0 | 19180.8 | 33566.5 | 33566.5 | 33566.5 |   |
| Existing customers only, no program | 1,280,887.37 | 1,282,933.36 | 1,284,979.34 | 1,287,025.33 | 1,289,071.31 |   |
| Maximum day without the program | 1,280,887.37 | 1,330,044.03 | 1,366,957.52 | 1,369,003.51 | 1,371,049.49 |   |
| Over (+) or under (-) the limit | 30887.4 | 80044 | 116958 | 119004 | 121049 |   |
| Progress credited each summer |   |   |   |   |   |   |
| Watering-day reassignment | 1 | 1 | 1 | 1 | 1 | In force May 1, 2027 |
| Leak survey and repair | 0.5 | 1 | 1 | 1 | 1 |   |
| Mill Flats PRV | 0 | 0 | 1 | 1 | 1 | Built March to October 2028 |
| Fire-service irrigation metered and scheduled | 0 | 1 | 1 | 1 | 1 | Metered by May 2027; efficiency credited from 2028 |
| Large-site audits | 0 | 1 | 1 | 1 | 1 |   |
| Residential audits done before the season | 0 | 100 | 150 | 225 | 300 |   |
| Toilets replaced before the season | 0 | 90 | 120 | 210 | 300 |   |
| With the program: even dates |   |   |   |   |   |   |
| Start: design day plus leakage growth | 1,280,887.37 | 1,282,933.36 | 1,284,979.34 | 1,287,025.33 | 1,289,071.31 |   |
| after 1. watering days | 1,178,684.07 | 1,180,730.05 | 1,182,776.04 | 1,184,822.02 | 1,186,868.01 |   |
| after 2. leak repair | 1,164,310.53 | 1,151,982.97 | 1,154,028.96 | 1,156,074.94 | 1,158,120.93 |   |
| after 3. PRV | 1,164,310.53 | 1,151,982.97 | 1,141,172.00 | 1,143,217.98 | 1,145,263.97 |   |
| after 4. fire-service irrigation | 1,164,310.53 | 1,149,850.71 | 1,139,039.73 | 1,141,085.71 | 1,143,131.70 |   |
| after 5. large-site audits | 1,164,310.53 | 1,144,145.03 | 1,133,334.06 | 1,135,380.04 | 1,137,426.03 |   |
| after 6. residential audits | 1,164,310.53 | 1,135,791.65 | 1,122,912.11 | 1,122,673.85 | 1,122,960.07 |   |
| after 7. toilets | 1,164,310.53 | 1,134,749.27 | 1,121,522.27 | 1,120,241.63 | 1,119,485.47 |   |
| plus Quarry Hollow, with conditions | 1,164,310.53 | 1,159,748.83 | 1,165,174.52 | 1,163,893.88 | 1,163,137.72 |   |
| With the program: odd dates |   |   |   |   |   |   |
| Start: highest odd date plus leakage growth | 1,073,187.38 | 1,075,233.36 | 1,077,279.35 | 1,079,325.34 | 1,081,371.32 |   |
| after 1. watering days | 1,175,390.68 | 1,177,436.67 | 1,179,482.65 | 1,181,528.64 | 1,183,574.62 |   |
| after 2. leak repair | 1,161,017.14 | 1,148,689.59 | 1,150,735.57 | 1,152,781.56 | 1,154,827.54 |   |
| after 3. PRV | 1,161,017.14 | 1,148,689.59 | 1,137,878.61 | 1,139,924.59 | 1,141,970.58 |   |
| after 4. fire-service irrigation | 1,161,017.14 | 1,144,425.05 | 1,133,614.08 | 1,135,660.06 | 1,137,706.05 |   |
| after 5. large-site audits | 1,161,017.14 | 1,139,766.50 | 1,128,955.53 | 1,131,001.51 | 1,133,047.50 |   |
| after 6. residential audits | 1,161,017.14 | 1,131,413.12 | 1,118,533.58 | 1,118,295.32 | 1,118,581.54 |   |
| after 7. toilets | 1,161,017.14 | 1,130,370.74 | 1,117,143.74 | 1,115,863.10 | 1,115,106.94 |   |
| plus Quarry Hollow, with conditions | 1,161,017.14 | 1,155,370.30 | 1,160,795.99 | 1,159,515.35 | 1,158,759.19 |   |
| Result |   |   |   |   |   |   |
| Maximum day with the program | 1,164,310.53 | 1,159,748.83 | 1,165,174.52 | 1,163,893.88 | 1,163,137.72 |   |
| Must not exceed | 1250000 | 1250000 | 1187500 | 1187500 | 1187500 | Limit until Quarry Hollow is full, then 5 percent below it |
| Room left | 85689.5 | 90251.2 | 22325.5 | 23606.1 | 24362.3 |   |
| Below the limit by | 0.0686 | 0.0722 | 0.0679 | 0.0689 | 0.0695 |   |
| Test met? | Yes | Yes | Yes | Yes | Yes |   |
| Maximum-day saving by measure, net of those above it |   |   |   |   |   |   |
| 1. Watering-day reassignment | 102203 | 102203 | 102203 | 102203 | 102203 |   |
| 2. Leak survey and repair | 14373.5 | 28747.1 | 28747.1 | 28747.1 | 28747.1 |   |
| 3. Mill Flats PRV | 0 | 0 | 12857 | 12857 | 12857 |   |
| 4. Fire-service irrigation metered and scheduled | 0 | 2132.27 | 2132.27 | 2132.27 | 2132.27 |   |
| 5. Large-site irrigation audits | 0 | 5705.67 | 5705.67 | 5705.67 | 5705.67 |   |
| 6. Residential irrigation audits | 0 | 8353.38 | 10421.9 | 12706.2 | 14466 |   |
| 7. Toilet rebates | 0 | 1042.38 | 1389.84 | 2432.22 | 3474.6 |   |
| 8. Quarry Hollow conditions | 0 | 22111.1 | 38325.9 | 38325.9 | 38325.9 | Even-date demand as proposed less demand with conditions |
| Total | 116577 | 170295 | 201783 | 205110 | 207912 |   |
| Check: without less with, less total | 0 | 0 | 0 | 0 | 0 | Should be zero |
| Average-day saving by measure |   |   |   |   |   |   |
| 1. Watering-day reassignment | 0 | 0 | 0 | 0 | 0 | Moves water between days; saves none |
| 2. Leak survey and repair | 14373.5 | 28747.1 | 28747.1 | 28747.1 | 28747.1 |   |

… (12 more rows in the original file)

(1 chart on this sheet)

**Sheet: Stress**

| What if: summer 2029 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each line changes one thing and leaves the rest of the program in place. First summer with all 168 units. |   |   |   |   |   |   |
| Change | Added to even | Added to odd | Maximum day | Room to 1,187,500 | 5% test met? | Limit met? |
| Program as planned | 0 | 0 | 1,165,174.52 | 22325.5 | Yes | Yes |
| No watering days are reassigned | 102203 | -102203 | 1,267,377.82 | -79877.8 | No | No |
| Only the second association fails to move | 16912.6 | -16912.6 | 1,182,087.15 | 5412.85 | Yes | Yes |
| Leak survey finds half of what is credited | 14373.5 | 14373.5 | 1,179,548.06 | 7951.94 | Yes | Yes |
| PRV is not finished by June 2029 | 12857 | 12857 | 1,178,031.48 | 9468.52 | Yes | Yes |
| All irrigation audits save nothing on the peak day | 18259.9 | 19345 | 1,183,434.40 | 4065.6 | Yes | Yes |
| Quarry Hollow irrigates as proposed (5.2 acres, even dates) | 38325.9 | -10085.8 | 1,203,500.45 | -16000.4 | No | Yes |
| Quarry Hollow uses the engineer's 88,660 gal on its maximum day | 45007.8 | 45007.8 | 1,210,182.27 | -22682.3 | No | Yes |
| Quarry Hollow with no irrigation from the Company main | -10085.8 | -10085.8 | 1,155,088.75 | 32411.3 | Yes | Yes |
| Irrigation runs 5% above the 2025 peak | 32315.4 | 32150.8 | 1,197,489.94 | -9989.94 | No | Yes |
| All well meters read 1% low | 11651.7 | 11608 | 1,176,826.26 | 10673.7 | Yes | Yes |
| Leak credit halved, PRV late and audits save nothing, together | 45490.4 | 46575.5 | 1,210,664.91 | -23164.9 | No | Yes |

**Sheet: Savings**

| Savings at full size, by measure |   |   |   |
|---|---|---|---|
| Before overlap. The Projection sheet phases these in and nets them against each other. |   |   |   |
| Item | Value | Unit | How it is figured |
| Share of the season falling on one peak day |   |   |   |
| Season use through meters, 2025 | 57.0921 | MG | All metered accounts above their own winter rate |
| Metered irrigation on the peak day, average of even and odd | 580694 | gal | Peak even and odd days of 2025, less winter base, less the overnight draw |
| Peak-day share of season use | 0.0102 |   | A site watering on alternate days uses twice this share on its own day |
| 1. Watering-day reassignment |   |   |   |
| Two of three fire-service irrigation systems, even to odd | 85290.7 | gal/day | Measured by SCADA. Ran on every even night and no odd night |
| Second large association, even to odd | 16912.6 | gal/day | Account 10199-40 (Fox Hollow Rd). Season use x peak share x 2, cut by half for imperfect compliance |
| Moved from even to odd dates | 102203 | gal/day | Total use does not change |
| 2. Leak survey and repair |   |   |   |
| Mill Flats yield credited | 10.5 | gpm | 2019 result x share credited |
| High Zone yield credited | 9.4632 | gpm | 2019 result per mile x 29.2 miles, scaled down by the High Zone's lower leakage per mile, x share credited |
| Leakage removed | 28747.1 | gal/day | Same every day of the year |
| Real losses left, over unavoidable losses | 1.4177 |   | Stays above 1.0, so the credit is physically possible |
| 3. Mill Flats pressure |   |   |   |
| Leakage removed at the chosen setting | 12857 | gal/day | Remaining Flats leakage x pressure reduction |
| 4. Fire-service irrigation metered, billed and scheduled |   |   |   |
| Maximum day, on each date | 6396.8 | gal/day | Only the efficiency gain. Billing alone moves the water from lost to sold |
| Average day | 2418.52 | gal/day | It now runs in wet weather as well as dry |
| 5. Large-site irrigation audits |   |   |   |
| Large metered sites | 9 | sites |   |
| Their use on a peak even date | 114113 | gal/day | After reassignment |
| Their use on a peak odd date | 93171 | gal/day | After reassignment |
| Average day saving | 2791.73 | gal/day |   |
| 6. Residential irrigation audits |   |   |   |
| Season use of the 100 largest | 16.4256 | MG | From metered reads |
| Season use of the 150 largest | 20.4931 | MG | From metered reads |
| Season use of the 200 largest | 23.6347 | MG | From metered reads |
| Season use of the 300 largest | 28.445 | MG | From metered reads |
| 7. Toilet rebates |   |   |   |
| Winter use, single-family built before 1994 | 146.854 | gal/day |   |
| Winter use, single-family built 1994 on | 139.794 | gal/day |   |
| Share of older homes still with 3.5 gal toilets | 0.2671 |   | If all had them, older homes would use about 26 gal/day more than newer ones. They use far less than that |
| Homes that leaves | 408.392 | homes |   |
| Saving per toilet replaced | 11.582 | gal/day | Same on average and maximum days |

**Sheet: QuarryHollow**

| Quarry Hollow demand |   |   |   |   |
|---|---|---|---|---|
| Indoor use is taken from Alder Court: 112 townhouses with individual meters in the same system. |   |   |   |   |
| Item | Phase 1 | Phase 2 | Total | Basis |
| Units | 96 | 72 | 168 |   |
| Alder Court, registered gal/day per unit |   |   | 125.187 | 112 units, 2025 |
| Planning use, gal/day per unit |   |   | 142.154 | Corrected for meter error, plus the allowance |
| Indoor, average day | 13646.8 | 10235.1 | 23881.9 |   |
| Indoor, maximum day | 17740.8 | 13305.6 | 31046.5 |   |
| New-pipe leakage | 1440 | 1080 | 2520 |   |
| Irrigation as proposed, per watering day | 27929.8 | 20481.9 | 48411.7 | Whole lawn, 1.2 in./week, all at 2 Quarry Hollow Road, so all on even dates |
| Irrigation under conditions, per watering day | 11637.4 | 8534.11 | 20171.5 | Half the lawn, 1.0 in./week; split between even and odd dates |
| As proposed: added to an even date | 47110.7 | 34867.5 | 81978.2 | Close to the engineer's 88,660 gal, which was built up differently |
| As proposed: added to an odd date | 19180.8 | 14385.6 | 33566.5 |   |
| With conditions: added to an even date | 24999.6 | 18652.7 | 43652.2 |   |
| With conditions: added to an odd date | 24999.6 | 18652.7 | 43652.2 |   |
| With conditions: average day over a year | 17318.6 | 12951.8 | 30270.4 |   |
| Engineer's estimate, average and maximum day |   | 44330 | 88660 | 110 gal per bedroom and a factor of 2.0; irrigation not separated |
| Unit use at which the 2029 test would fail, gal/day average |   |   | 244.377 | Against the planning use above and the engineer's 264 |
| Engineer's average per unit, gal/day |   |   | 263.869 |   |

**Sheet: PRV**

| Mill Flats pressure reducing valve |   |   |   |   |   |
|---|---|---|---|---|---|
| Pressure at the highest Overlook Terrace service decides the setting. psi = feet / 2.31. |   |   |   |   |   |
| Downstream setting, psi | No valve | 60 | 70 | Chosen | 90 |
| Setting |   | 60 | 70 | 80 | 90 |
| Hydraulic grade below the valve, ft | 838 | 713.6 | 736.7 | 759.8 | 782.9 |
| Overlook high service, no flow, psi | 73.5931 | 19.7403 | 29.7403 | 39.7403 | 49.7403 |
| Overlook high service, peak hour, psi | 69.697 | 15.8442 | 25.8442 | 35.8442 | 45.8442 |
| Meets 35 psi at peak hour? | Yes | No | No | Yes | Yes |
| Meets 20 psi at peak hour? | Yes | No | Yes | Yes | Yes |
| Average Mill Flats pressure, psi | 122.511 | 68.658 | 78.658 | 88.658 | 98.658 |
| Leakage relative to today | 1 | 0.5604 | 0.642 | 0.7237 | 0.8053 |
| Mill Flats leakage saved, gpm | 0 | 14.2033 | 11.5659 | 8.9284 | 6.291 |
| Lowest setting that holds the minimum at Overlook, psi |   |   |   | 79.1558 |   |
| Leakage saved is figured on what is left after the survey and repairs. |   |   |   |   |   |
| Fire flow at Overlook Terrace must be run in the hydraulic model at the chosen setting before design is final. |   |   |   |   |   |

**Sheet: Balance**

| Water balance, calendar year 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| AWWA M36 format. Million gallons. |   |   |   |   |   |
| Component | System | Mill Flats | High Zone | % of supply | Basis |
| Own sources, as registered | 249.126 | 70.2243 | 178.902 | 0.9533 | Four well meters. Mill Flats is the Depot St zone meter (0.3% low, no correction) |
| Source meter error, Well 2 | 12.2054 | 0 | 12.2054 | 0.0467 | Well 2 registered volume x (1.1759/1.1042 - 1). Wells 1, 3 and 4 tested within 1%, the uncertainty of the test, and are not adjusted |
| Water supplied | 261.332 | 70.2243 | 191.107 | 1 | No water is imported or exported |
| Billed metered: residential | 159.015 | 36.4565 | 122.559 | 0.6085 | Customer reads, 2025, spread by day and cut at the calendar year |
| Billed metered: commercial and public | 29.8626 | 8.8509 | 21.0116 | 0.1143 | Same |
| Billed metered: separate irrigation meters | 11.5065 | 0 | 11.5065 | 0.044 | Same |
| Billed unmetered | 0 | 0 | 0 | 0 | None |
| Unbilled authorized: flushing | 1.58 | 0.644 | 0.936 | 0.006 | Field log |
| Unbilled authorized: sample taps, fire, dead ends | 0.2825 | 0.05 | 0.2325 | 0.0011 | 500 gal/day at the plant, plus an allowance |
| Authorized consumption | 202.247 | 46.0014 | 156.245 | 0.7739 |   |
| Water losses | 59.0849 | 24.2229 | 34.862 | 0.2261 | Supplied less authorized |
| Apparent: irrigation through private fire services | 8.8276 | 0 | 8.8276 | 0.0338 | SCADA: steady overnight draw on every even date, May 12 to Sept. 28. NightFlow sheet |
| Apparent: other unauthorized use | 0.501 | 0.1133 | 0.3877 | 0.0019 | Default allowance, 0.25% of billed |
| Apparent: customer meters reading low | 6.4739 | 1.4947 | 4.9792 | 0.0248 | 48-meter bench test applied by meter age. MeterTest sheet |
| Apparent: data handling | 0.501 | 0.1133 | 0.3877 | 0.0019 | Default allowance, 0.25% of billed |
| Apparent losses | 16.3034 | 1.7212 | 14.5821 | 0.0624 |   |
| Real losses (leakage) | 42.7816 | 22.5017 | 20.2799 | 0.1637 | Remainder. Includes 0.11 MG from four logged main breaks |
| Non-revenue water | 60.9474 | 24.9169 | 36.0305 | 0.2332 | Supplied less billed |
| Non-revenue water as a share of supply | 0.2332 | 0.3548 | 0.1885 |   |   |
| Same, as the uncorrected records show it | 0.1957 |   |   |   | What the Company would have reported before the Well 2 correction |
| Performance indicators |   |   |   |   |   |
| Real losses, gpm | 81.3957 | 42.8114 | 38.5843 |   |   |
| Real losses, gal per service per day | 49.4139 | 96.3256 | 32.0793 |   |   |
| Average pressure, psi | 84.0304 | 122 | 70 |   | Weighted by services |
| Unavoidable annual real losses, MG | 22.7758 | 9.2053 | 13.6913 |   | M36 formula: (5.41 x miles of main + 0.15 x services + 7.5 x miles of service line) x pressure |
| Infrastructure leakage index | 1.8784 | 2.4444 | 1.4812 |   | Real losses over unavoidable losses |
| Cross-check against winter night flow (2 to 4 a.m., January, February, November, December) |   |   |   |   |   |
| Night flow, gpm | 131.6 | 56 | 75.6 |   | SCADA, values |
| Real losses from the balance, gpm | 81.3957 | 42.8114 | 38.5843 |   |   |
| Left for customers' night use, gal/hour per service | 1.2699 | 1.2364 | 1.2823 |   | Two zones measured by different meters give the same plausible figure, so the balance holds together |

**Sheet: Finance**

| Meters, revenue and water loss |   |   |   |   |
|---|---|---|---|---|
| For Finance and the board. |   |   |   |   |
| Full AMI change-out against the bench test |   |   |   |   |
|   | Meridian claim | Bench test |   | Note |
| Water newly registered, MG/yr | 27 | 6.4739 |   | Even if every new meter read perfectly, this is all there is to recover |
| Added revenue per year | 265950 | 63767.7 |   |   |
| Cost | 1022000 | 1022000 |   | Over the \$900,000 cap. 85% of it is \$868,700, which leaves \$31,300 for everything else over five years |
| Years to pay back | 3.8428 | 16.0269 |   |   |
| Reduction in withdrawal, gal/day | 0 | 0 |   | Better meters count water; they do not save it |
| Targeted replacement in this program |   |   |   |   |
| Meters replaced, 2029-2031 |   | 500 |   | Of the 5/8 in. meters installed to 2004, oldest first |
| Cost |   | 157500 |   |   |
| Water newly registered, MG/yr |   | 2.0889 |   | Their average use x the gain from old to new |
| Added revenue per year |   | 20576.1 |   |   |
| Years to pay back |   | 7.6545 |   |   |
| Yearly effect on revenue once the program is complete |   |   |   |   |
| Fire-service irrigation billed at the metered rate |   | 78256.5 |   | If the association keeps watering as it does now, less 10% |
| Old meters replaced |   | 20576.1 |   |   |
| Sales lost to audits and toilets |   | -50547.3 |   |   |
| Power and chemicals saved, existing system |   | 13144 |   |   |
| Net per year |   | 61429.3 |   |   |
| Water loss: where it goes by 2031 (2025 weather) |   |   |   |   |
| MG per year | 2025 corrected | 2031, no program | 2031, program | Note |
| Water supplied | 261.332 | 278.838 | 255.661 |   |
| Billed | 200.384 | 212.393 | 215.334 |   |
| Non-revenue water | 60.9474 | 66.4452 | 40.3273 |   |
| Non-revenue water, share of supply | 0.2332 | 0.2383 | 0.1577 |   |
| Same, on uncorrected 2025 records | 0.1957 |   |   | The figure people will remember |
| Non-revenue water allowed at 10% |   |   | 25.5661 |   |
| Unbilled use and apparent losses that remain |   |   | 7.2494 | Flushing, sampling, meter error, default allowances |
| Leakage allowed at 10% |   |   | 18.3168 |   |
| Unavoidable leakage for pipes this long at the new pressures |   |   | 20.3375 | M36 formula. 10% would need leakage below this |
| Is 10% physically within reach? |   |   | No |   |

**Sheet: Ideas**

| What happened to each idea |   |   |   |   |
|---|---|---|---|---|
| Idea | Claimed | This plan finds | Decision | Why |
| Full AMI change-out | 27 MG/yr | No withdrawal saved; 6.5 MG/yr more billed | Not used | Costs more than the cap and registers water already being pumped. Replaced by 500 of the oldest meters. |
| Leak survey and repair | About 49 MG/yr | 10.5 MG/yr | Used, all 41.6 miles | Most non-revenue water is not findable leakage: part is the overnight irrigation, part is slow meters, part is seepage no survey hears. |
| PRV at Mill and Depot, 60 psi | About 15 MG/yr | 4.7 MG/yr | Used, at 80 psi | At 60 psi the top of Overlook Terrace would have about 16 psi at peak hour. 80 psi holds 35. |
| Toilet rebates, 900 homes | 10.2 MG/yr | 1.3 MG/yr | Used, 300 toilets | Winter use in older homes is only slightly above newer ones, so most old toilets are already gone. |
| Weather-based controllers, 300 homes | 35% of irrigation | Audits instead: 10% average, 5% maximum day | Not used | 35% is a brochure figure. On the hottest days a weather controller runs. Required at Quarry Hollow at the developer's cost. |
| Twice-a-week watering | 43% of outdoor use | No credit | Not used now | Leaf 24.C needs a tariff amendment. Cutting days does not cut use in proportion, and two fixed days could raise the peak. |
| Showerhead kits | 6 MG/yr | No credit | Not used | Supplier figure. Homes already average about 52 gal per person per day in winter. |
| Summer rate tier | Not estimated | No credit | 2029 rate filing | No new rates before 2030. |
| Move large sites to odd dates | (added) | 102,203 gal off the maximum day | Used, first | Costs a letter. Allowed by Leaf 24.B on 30 days' notice. |
| Meter the irrigation on three fire services | (added) | 8.8 MG/yr found | Used, by May 2027 | Leaf 17.B. Customer pays for the meters. |

… (5 more sheets in the original file: NightFlow, MeterTest, MaxDay, Daily, Accounts)

## Amberley\_Water\_Conservation\_Program\_2027-2031.docx

[Open the file](output/Amberley_Water_Conservation_Program_2027-2031.docx) · Word document, 336 KB

**HIGHLANDS CONSOLIDATED WATER CORP.**

Amberley Lake System  
Water Conservation Program, 2027–2031

Town of Amberley, Putnam County. PWSID NY3930417. Water Withdrawal Permit 3-3729-00118/00004.  
Response to the Notice of Incomplete Application dated October 20, 2026. Due December 18, 2026.

#### Summary

**Amberley has the water for all 168 Quarry Hollow units within its existing limit of 1,250,000 gallons a day, if this program is carried out.** Without the program it does not. In weather like the summer of 2025, existing customers alone would go over the limit.

Table 1. Result for the hottest, driest conditions in the record

| **Maximum-day withdrawal, gallons** | **2027**      | **2028**      | **2029**      | **2030**      | **2031**      |
|-------------------------------------|---------------|---------------|---------------|---------------|---------------|
| Without the program                 | 1,280,900     | 1,330,000     | 1,367,000     | 1,369,000     | 1,371,000     |
| **With the program**                | **1,164,300** | **1,159,700** | **1,165,200** | **1,163,900** | **1,163,100** |
| Must not exceed                     | 1,250,000     | 1,250,000     | 1,187,500     | 1,187,500     | 1,187,500     |
| Below the limit by                  | 6.9%          | 7.2%          | 6.8%          | 6.9%          | 6.9%          |

Quarry Hollow is counted at 96 units in summer 2028 and 168 units from summer 2029. The 2029 to 2031 test is 5 percent below the limit. Projections in this document are rounded to the nearest 100 gallons, so sums may differ slightly.

**The withdrawal record has been corrected, and it shows exceedances.** The Well 2 meter has read 6.1 percent low since March 19, 2024. With the correction, withdrawal was above the limit on eight days in June and July 2025, and the July 14, 2026 main break day was 1,302,056 gallons, not 1,265,700. Every figure in this document uses the corrected record. Written notice under Special Condition 9 is being given separately.

**Most of the reduction comes from moving water between days.** Under the odd/even rule, the largest lawns in the system happen to fall on even dates. Moving three irrigation systems to odd dates takes about 102,200 gallons off the maximum day. It can be in force by May 1, 2027, two summers before Quarry Hollow is full. Leak repair, lower pressure in Mill Flats, irrigation audits and conditions on Quarry Hollow supply the rest.

**The program costs \$792,662 over five years**, within a limit of \$900,000 in total and \$210,000 in any one year.

Table 2. Where each item is answered

| **Item in the Department’s letter**                              | **Answered in**       |
|------------------------------------------------------------------|-----------------------|
| 1\. Water balance for 2025, AWWA M36 format                      | Section 1             |
| 2\. Maximum-day projection, with and without the program         | Section 2             |
| 3\. Saving for each measure, average day and maximum day         | Section 3             |
| 4\. Demonstration of 5 percent margin and compliance before then | Section 4; Appendix C |
| 5\. Schedule, annual budget, responsible position                | Section 5             |
| 6\. Yearly verification and numeric operating triggers           | Section 6             |

#### Correction to the withdrawal record

Tri-County Flow Services tested all four well meters and the Mill Flats zone meter on September 16 and 17, 2026 (report TCF-26-0917). Wells 1, 3 and 4 and the zone meter were within 1 percent. Well 2, the lead well, read 6.1 percent low at every flow rate. Its converter held a calibration factor of 1.1042. The factor stamped on the flow tube is 1.1759.

The daily record shows when this began. Registered flow per motor hour at Well 2 was steady at 455 gpm from January 2021 until March 19, 2024, when lightning took down the meter panel. It has been 427 gpm since. Tri-County measured the true flow at 455 gpm, as it did in 2021, so the pump has not changed.

Figure 1. Well 2, registered gallons per motor hour, shown as gpm (weekly average)

(picture: Line chart. Registered flow at Well 2 drops from 455 to 427 gpm on March 19, 2024)

The correction multiplies Well 2 volumes from March 19, 2024 by 1.1759/1.1042, or 1.0649. The other meters are not adjusted, because their errors are inside the 1 percent uncertainty of the test. This raises 2025 withdrawal from 249.1 to 261.3 million gallons (MG). Appendix A lists the corrected annual totals and every day over the limit. The meter will be reset and verified by December 31, 2026, and corrected annual reports for 2024 and 2025 will be filed under Special Condition 8.

#### 1. Water balance, calendar year 2025

Table 3. Water balance in AWWA Manual M36 format

| **Component, MG**                   | **System** | **Mill Flats** | **High Zone** | **% of supply** | **Basis**                              |
|-------------------------------------|------------|----------------|---------------|-----------------|----------------------------------------|
| **Water supplied**                  | **261.33** | **70.22**      | **191.11**    | **100.0%**      | **Well meters, plus 12.20 for Well 2** |
| Billed: residential                 | 159.02     | 36.46          | 122.56        | 60.8%           | Meter reads, cut at calendar year      |
| Billed: commercial and public       | 29.86      | 8.85           | 21.01         | 11.4%           | Same                                   |
| Billed: irrigation services         | 11.51      | 0.00           | 11.51         | 4.4%            | Same, 14 accounts                      |
| Unbilled: flushing                  | 1.58       | 0.64           | 0.94          | 0.6%            | Field log                              |
| Unbilled: sampling, fire, dead ends | 0.28       | 0.05           | 0.23          | 0.1%            | 500 gal/day, plus 0.10 allowance       |
| **Authorized consumption**          | **202.25** | **46.00**      | **156.25**    | **77.4%**       | ** **                                  |
| Irrigation through fire services    | 8.83       | 0.00           | 8.83          | 3.4%            | SCADA, see below                       |
| Other unauthorized use              | 0.50       | 0.11           | 0.39          | 0.2%            | AWWA default, 0.25% of billed          |
| Customer meters reading low         | 6.47       | 1.49           | 4.98          | 2.5%            | Bench test of 48 meters, by age        |
| Data handling                       | 0.50       | 0.11           | 0.39          | 0.2%            | AWWA default, 0.25% of billed          |
| **Apparent losses**                 | **16.30**  | **1.72**       | **14.58**     | **6.2%**        | ** **                                  |
| **Real losses (leakage)**           | **42.78**  | **22.50**      | **20.28**     | **16.4%**       | **Remainder**                          |
| **Non-revenue water**               | **60.95**  | **24.92**      | **36.03**     | **23.3%**       | **Supplied less billed**               |

There is no imported or exported water and no billed unmetered use. The Mill Flats column uses the Depot Street zone meter as its supply.

**Leakage.** Real losses are 42.8 MG, or 81 gpm: 49 gallons per service per day. The M36 formula puts unavoidable losses for this length of pipe, number of services and pressure at 22.8 MG, which gives an infrastructure leakage index of 1.9. Mill Flats has 30 percent of the mains and 53 percent of the leakage. It runs at 122 psi.

**Cross-check.** Winter flow between 2 and 4 a.m. is 56 gpm in Mill Flats and 76 gpm in the High Zone. Taking off the leakage in Table 3 leaves 1.2 and 1.3 gallons an hour per service for customers’ own night use. The two zones are measured by different meters and agree.

**Irrigation through private fire services.** SCADA shows a steady draw of 532 gpm in the High Zone from 1 to 5 a.m. on every even date from May 12 to September 28, in both 2025 and 2026. It did not miss one of the 69 even nights in either year, wet or dry, and never ran on an odd night. It matches no metered account. Three unmetered private fire services at one residential association serve about 14 acres of common lawn. The bypass meters on their detector checks advanced 12,361, 14,185 and 13,782 units in the year to September 2025. The other eleven fire services advanced 11 to 42. A pressure logger nearby recorded dips to 30 to 35 psi in the same hours on the same dates. The draw is 128,000 gallons a night, about 1.2 inches a week over 14 acres, and 8.8 MG a year.

The Company has reasonable cause to act under Leaf 17.B of its tariff. It has not yet inspected the connections, so the finding rests on the flow records and will be confirmed on site before the 2027 season.

Figure 2. High Zone demand by hour, July 2025 and winter

(picture: Line chart. On even dates demand between 1 and 5 a.m. is 600 to 740 gpm higher than on odd dates)

**Non-revenue water is 23.3% of supply.** The uncorrected record would have shown 19.6%. With the program it falls to about 16% in 2031. This program does not forecast 10 percent: that would need leakage of 18 MG a year, less than the 20 MG the M36 formula treats as unavoidable here after the Mill Flats pressure reduction.

#### 2. Maximum-day projection, 2027–2031

**Design conditions.** The projection starts from the highest corrected demand since January 2021: 1,276,795 gallons on June 30, 2025. That summer had the lowest May to September rainfall in the record (9.2 inches), the most days at or above 90°F (38), and 0.26 inch of rain in the 30 days before the peak. The July 14, 2026 main break day is left out, as the Department accepted.

**Even and odd dates.** Leaf 24.A lets even street numbers water on even dates and odd numbers on odd dates. In summer 2025 the highest even date was 1,276,795 gallons and the highest odd date 1,069,095. The gap of about 208,000 gallons is close to the sum of the overnight draw in Section 1 and the large metered lawns, most of which have even street numbers. The projection carries the two kinds of day separately and reports the higher one.

Figure 3. Corrected daily withdrawal, summer 2025

(picture: Bar chart of daily withdrawal June to August 2025. Even dates are about 200,000 gallons higher than odd dates and cross the limit on eight days)

**Existing customers.** The number of services has been flat since 2019. Winter flow rose by 2,046 gallons a day each year from 2021 to 2025. The projection treats that as leakage growth and continues it, with and without the program.

**Committed development.** Quarry Hollow is the only one. Indoor use is taken from Alder Court, 112 individually metered townhouses in the same system, which registered 125 gallons a day per unit in 2025. Corrected for meter error and raised 10 percent because its bedroom mix is not on file, the planning figure is 142. A factor of 1.3 gives the indoor maximum day. As proposed, 5.2 acres of lawn would be irrigated at 1.2 inches a week from 2 Quarry Hollow Road, an even address, adding 48,400 gallons to every even date.

Table 4. Maximum-day withdrawal, with and without the program

| **Gallons per day**          | **2027**      | **2028**      | **2029**      | **2030**      | **2031**      |
|------------------------------|---------------|---------------|---------------|---------------|---------------|
| Design day, June 30, 2025    | 1,276,800     | 1,276,800     | 1,276,800     | 1,276,800     | 1,276,800     |
| Leakage growth since 2025    | 4,100         | 6,100         | 8,200         | 10,200        | 12,300        |
| Quarry Hollow as proposed    | 0             | 47,100        | 82,000        | 82,000        | 82,000        |
| **Without the program**      | **1,280,900** | **1,330,000** | **1,367,000** | **1,369,000** | **1,371,000** |
| Program measures (Section 3) | −116,600      | −170,300      | −201,800      | −205,100      | −207,900      |
| **With the program**         | **1,164,300** | **1,159,700** | **1,165,200** | **1,163,900** | **1,163,100** |
| Must not exceed              | 1,250,000     | 1,250,000     | 1,187,500     | 1,187,500     | 1,187,500     |

Figure 4. Projected maximum day against the limit

(picture: Line chart of maximum day with and without the program, 2027 to 2031, against the permit limit)

#### 3. Measures and savings

Savings are netted in the order listed. Each measure is applied to what the ones above it leave, so the totals do not count the same water twice. Where a measure acts on only one kind of date, its maximum-day saving is the change in the higher of the two. Voluntary curtailment gets no credit, and neither do the inspector, mailings or meter replacements.

Table 5. Expected savings, net of overlap

| **Saving, gallons per day**                    | **Average day 2029** | **Average day 2031** | **Max day 2027** | **Max day 2028** | **Max day 2029** | **Max day 2030** | **Max day 2031** |
|------------------------------------------------|----------------------|----------------------|------------------|------------------|------------------|------------------|------------------|
| 1\. Reassign watering days                     | –                    | –                    | 102,200          | 102,200          | 102,200          | 102,200          | 102,200          |
| 2\. Leak survey and repair                     | 28,700               | 28,700               | 14,400           | 28,700           | 28,700           | 28,700           | 28,700           |
| 3\. Mill Flats pressure reduction              | 12,900               | 12,900               | –                | –                | 12,900           | 12,900           | 12,900           |
| 4\. Meter and schedule fire-service irrigation | 2,400                | 2,400                | –                | 2,100            | 2,100            | 2,100            | 2,100            |
| 5\. Audit large irrigated sites                | 2,800                | 2,800                | –                | 5,700            | 5,700            | 5,700            | 5,700            |
| 6\. Audit the 300 largest home irrigators      | 5,600                | 7,800                | –                | 8,400            | 10,400           | 12,700           | 14,500           |
| 7\. Replace 300 old toilets                    | 1,400                | 3,500                | –                | 1,000            | 1,400            | 2,400            | 3,500            |
| 8\. Conditions on Quarry Hollow                | 5,400                | 5,400                | –                | 22,100           | 38,300           | 38,300           | 38,300           |
| **Total**                                      | **59,200**           | **63,500**           | **116,600**      | **170,300**      | **201,800**      | **205,100**      | **207,900**      |

Audits and toilets are credited the summer after the work is done. Average day is over the full year.

**1. Reassign watering days.** The fire-service irrigation in Section 1 runs entirely on even dates. Once it is on metered service (measure 4), two of its three systems will be assigned odd dates, which moves 85,300 gallons. A second large association with a metered 2-inch irrigation service will also move. Its 2025 reads imply about 33,800 gallons on a peak watering day. Half of that is credited, because spot checks find only about three quarters of sprinklers on their correct day. Leaf 24.B allows the change on 30 days’ notice to the customers and the Secretary of the Commission, and each site keeps at least three watering days in seven. Total use does not change, so there is no average-day saving.

**2. Leak survey and repair.** All 41.6 miles will be surveyed in April 2027. The 2019 survey of Mill Flats found seven leaks totaling about 21 gpm in 12.4 miles. Half that yield is credited for Mill Flats, 10.5 gpm. The High Zone has no survey on file. Its credit is the same yield per mile, scaled down for its lower leakage rate and then halved, 9.5 gpm. Repairs are budgeted for 13 leaks. Repeat surveys from 2029 hold the gain and get no further credit. Leakage after repair would still be 1.4 times the unavoidable level.

**3. Mill Flats pressure reduction.** A pressure reducing valve at Mill and Depot Streets, the zone’s only feed, will be set at 80 psi. Average zone pressure falls from 122 to 89 psi and leakage in proportion (M36 exponent 1.0), which saves 8.9 gpm of what is left after repairs. A 60 psi setting would save more but leave the highest homes on Overlook Terrace about 16 psi at peak hour (Appendix B). Six of the eight main breaks since January 2025 were in this zone, including the one on July 14, 2026. Lower pressure should reduce them. No credit is taken for that.

**4. Meter and schedule fire-service irrigation.** Under Leaf 17.B the association will be required to move this irrigation to metered service, at its own cost, before the 2027 season. Billing alone turns the 8.8 MG from lost water into sold water and is not a saving. The saving claimed is from an audit and a weather-based schedule: 10 percent over the season and 5 percent on the maximum day. If the association stops irrigating, the saving is larger.

**5 and 6. Irrigation audits.** A certified auditor will test and reprogram the nine largest metered sites (over 500,000 gallons a season) and the 300 largest home irrigators, who used 28.4 MG, about two thirds of all single-family irrigation in 2025. The same 10 and 5 percent are credited. This is engineering judgment at the low end of published field results, because there is no Amberley data yet. The maximum-day figure is half the average because on the hottest days lawns need most of what is applied. A site’s peak-day use is taken as 1.02 percent of its season use, the ratio found for all metered irrigation in 2025.

**7. Toilet rebates.** Replacing a 3.5-gallon toilet saves about 11.6 gallons a day: 2.22 gallons a flush, 5 flushes and 2.8 people per home, 2 toilets per home, less 25 percent for owners who would have replaced it anyway. Homes built before 1994 use only 7 gallons a day more in winter than newer ones, so about 400 still have old toilets. Rebates are limited to verified 3.5-gallon fixtures in those homes.

**8. Conditions on Quarry Hollow.** Leaf 23 lets the Company set conditions before the first meter. Irrigation from the Company’s main will be limited to 2.6 of the 5.2 acres at 1.0 inch a week, half on even dates and half on odd. This cuts the development’s maximum day from 82,000 to 43,700 gallons. Appendix C has the full conditions.

#### 4. Demonstration

**Before full occupancy.** Summer 2027 has no new units. Watering-day reassignment and the first repairs bring the maximum day to 1,164,300 gallons. In summer 2028 all 96 Phase 1 units are counted, although the last are not due until September, and the maximum day is 1,159,700. The limit is met in both years.

**At full occupancy.** Phase 2 is to be fully occupied in June 2029. The projected maximum day that summer is 1,165,200 gallons, 6.8% below the limit. The Department’s 5 percent test is 1,187,500, which leaves 22,300 gallons of room.

Table 6 tests that room by changing one assumption at a time.

Table 6. What the 2029 result depends on

| **Change from the plan, summer 2029**                   | **Maximum day, gal** | **5% test met** | **Limit met** |
|---------------------------------------------------------|----------------------|-----------------|---------------|
| **As planned**                                          | **1,165,200**        | **Yes**         | **Yes**       |
| No watering days are reassigned                         | 1,267,400            | No              | No            |
| The second association does not move                    | 1,182,100            | Yes             | Yes           |
| Leak survey yields half the credit                      | 1,179,500            | Yes             | Yes           |
| Mill Flats valve not in service                         | 1,178,000            | Yes             | Yes           |
| Irrigation audits save nothing on the peak day          | 1,183,400            | Yes             | Yes           |
| Quarry Hollow irrigates as first proposed               | 1,203,500            | No              | Yes           |
| Quarry Hollow uses its engineer’s 88,660 gal            | 1,210,200            | No              | Yes           |
| Quarry Hollow has no Company-supplied irrigation        | 1,155,100            | Yes             | Yes           |
| Irrigation peaks 5% above 2025                          | 1,197,500            | No              | Yes           |
| All well meters read 1% low                             | 1,176,800            | Yes             | Yes           |
| Half leak credit, no valve and no audit saving together | 1,210,700            | No              | Yes           |

Reassigning watering days is the one measure the limit itself depends on. It is first in the schedule for that reason, rests on existing tariff authority, and will have two summers of results before Quarry Hollow is full.

**The engineer’s estimate.** The application carries an average demand of 44,330 gallons a day for Quarry Hollow, or 264 per unit, from a design standard of 110 gallons a bedroom. Alder Court’s metered use is less than half that. Average use at Quarry Hollow would have to reach 244 gallons a day per unit before the 5 percent test failed. Because the two figures differ, the program does not rely on the lower one alone: Phase 2 meters will not be set until Phase 1 use has been measured. The release test is in Appendix C.

**What has to be true for all 168 units:**

- The Department approves the service area extension. No water is supplied before then (Special Condition 5).

- The fire-service irrigation is metered, and the watering-day changes are in force, by May 1, 2027.

- Leak repairs are done by July 31, 2027 and the Mill Flats valve is in service by November 1, 2028.

- The Appendix C conditions are in the recorded service agreement before the first meter is set.

- The Phase 2 release test is passed by January 31, 2029.

#### 5. Schedule, budget and responsibility

Table 7. Schedule and responsible positions

| **Measure**                 | **Milestones**                                                                                                                                          | **Responsible position**                                 |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Well 2 meter and records    | Reset and verify by Dec. 31, 2026. File corrected 2024 and 2025 reports by Jan. 31, 2027. Verify all five meters each September                         | Chief Operator; Vice President, Operations signs reports |
| 1\. Watering days           | Notices mailed by Mar. 26, 2027. In force May 1, 2027                                                                                                   | Vice President, Operations; Customer Service             |
| 2\. Leak survey and repair  | Full survey April 2027; repairs by July 31, 2027. Mill Flats again in 2029; High Zone by halves in 2030 and 2031                                        | Chief Operator                                           |
| 3\. Mill Flats valve        | Fire-flow model run and design by June 30, 2027. Health Department submittal by Sept. 30, 2027. Build March to October 2028; in service by Nov. 1, 2028 | Water Resources engineer; Chief Operator                 |
| 4\. Fire-service irrigation | Site inspection, and notice to the fire official, by Jan. 15, 2027. Leaf 17.B notice by Jan. 31, 2027. Metered by May 1, 2027, or irrigation stays off  | Vice President, Operations; Chief Operator               |
| 5\. Large-site audits       | Nine metered sites and the three systems in measure 4, May to July 2027                                                                                 | Water Resources engineer                                 |
| 6\. Home audits             | 100 in 2027, 50 in 2028, 75 each in 2029 and 2030; largest users first                                                                                  | Customer Service; seasonal inspector                     |
| 7\. Toilet rebates          | 90 in 2027, 30 in 2028, 90 each in 2029 and 2030                                                                                                        | Customer Service                                         |
| 8\. Quarry Hollow           | Conditions in the service agreement before the first meter. Phase 2 release review by Jan. 31, 2029                                                     | Vice President, Operations                               |
| Customer meters             | Test 39 meters of 1 inch and larger in 2029. Replace 500 of the 561 small meters installed to 2004, 2029 to 2031                                        | Chief Operator; Director of Finance and Rates            |
| Inspector and mailings      | May to September each year. One mailing each April                                                                                                      | Customer Service                                         |

The \$107,338 not assigned in Table 8 is a reserve, used first for more leak repairs than the 13 budgeted or for a higher bid on the valve. Costs that the tariff places on customers (measure 4) or on the developer (measure 8) are outside this budget, as are staff time and emergency repairs. The Well 2 reset is paid in 2026. A summer rate tier will be considered in the rate case planned for 2029. No saving is credited to it.

Table 8. Annual budget

| **2026 prices**                                                  | **2027**      | **2028**      | **2029**      | **2030**      | **2031**      | **Total**     |
|------------------------------------------------------------------|---------------|---------------|---------------|---------------|---------------|---------------|
| Leak surveys and repairs                                         | \$79,956      | –             | \$19,534      | \$20,161      | \$20,161      | \$139,812     |
| Mill Flats valve: design, then construction with 10% contingency | \$16,500      | \$151,800     | –             | –             | –             | \$168,300     |
| Irrigation audits, large sites and homes                         | \$34,900      | \$8,750       | \$13,125      | \$13,125      | –             | \$69,900      |
| Toilet rebates                                                   | \$13,500      | \$4,500       | \$13,500      | \$13,500      | –             | \$45,000      |
| Seasonal inspector                                               | \$21,500      | \$21,500      | \$21,500      | \$21,500      | \$21,500      | \$107,500     |
| Mailings                                                         | \$3,100       | \$3,100       | \$3,100       | \$3,100       | \$3,100       | \$15,500      |
| Well and zone meter verification                                 | \$12,000      | \$12,000      | \$12,000      | \$12,000      | \$12,000      | \$60,000      |
| Large customer meters: tests and replacements                    | –             | –             | \$17,550      | \$11,600      | –             | \$29,150      |
| Small customer meters replaced                                   | –             | –             | \$47,250      | \$55,125      | \$55,125      | \$157,500     |
| **Total**                                                        | **\$181,456** | **\$201,650** | **\$147,559** | **\$150,111** | **\$111,886** | **\$792,662** |
| Left under the \$210,000 annual and \$900,000 total limits       | \$28,544      | \$8,350       | \$62,441      | \$59,889      | \$98,114      | \$107,338     |

#### 6. Verification and operating triggers

##### Yearly verification

The Company will report results to the Department by March 31 each year with the annual withdrawal report. The report will give the highest even and odd dates from verified meters, the weather leading up to each, an updated M36 balance, each check in Table 9, and money spent.

A mild summer proves little about a hot one. The maximum day will therefore be judged directly only when the 30 days before it had under 0.5 inch of rain and the summer had at least 25 days at 90°F or above. In every year, the measured values in Table 9 will replace the assumptions in the projection and the design-condition maximum day will be recalculated.

Table 9. What will be measured

| **Check**                                                         | **Now**             | **Target**                                         | **Tests measure** |
|-------------------------------------------------------------------|---------------------|----------------------------------------------------|-------------------|
| Steady 1 to 5 a.m. draw outside metered accounts                  | 532 gpm             | None from May 2027                                 | 1, 4              |
| July average, even dates less odd dates                           | 216,000 gal         | Under 40,000 gal                                   | 1                 |
| Mill Flats winter flow, 2 to 4 a.m.                               | 56 gpm              | 47 gpm in winter 2027–28; 38 gpm in winter 2028–29 | 2, 3              |
| High Zone winter flow, 2 to 4 a.m.                                | 76 gpm              | 68 gpm in winter 2027–28                           | 2                 |
| Season use at audited sites against similar sites not yet audited | Not measured        | 10% lower                                          | 5, 6              |
| Winter use at homes with rebates, before and after                | Not measured        | 12 gal/day lower per toilet                        | 7                 |
| Quarry Hollow indoor use, average per unit                        | 142 gal/day planned | 200 gal/day or less                                | 8                 |
| Well and zone meters, yearly test                                 | Well 2 6.1% low     | Each within 2%                                     | All               |
| Well 2, gallons per motor hour, weekly                            | 427 gpm             | 455 gpm, within 2%                                 | All               |

If the recalculated maximum day is above the applicable limit in Table 1, the Company will, before the next May 1: release the reserve for a second leak survey and repairs; suspend Company-supplied irrigation at Quarry Hollow; and file a tariff amendment under Leaf 24.C to allow two watering days a week. It will tell the Department which steps it has taken in the same March report.

##### Operating triggers

From May 1 to October 15 the operator will record the running total of all four wells at 10 a.m. and 6 p.m. On the 28 days above 1,200,000 gallons in 2025, 77 percent of the day’s withdrawal had been pumped by 6 p.m. (range 77 to 79 percent), so the 6 p.m. reading gives early warning. That share will be rechecked each year.

Table 10. Triggers and actions, based on verified meters

| **Step**           | **Trigger**                                                                                          | **Action**                                                                                                                                                                            |
|--------------------|------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Watch          | Any day over 1,100,000 gal, or 14 days with under 0.25 in. of rain and 90°F forecast                 | Stop flushing and tank work. Inspector patrols daily. Check both zones’ night flow for new leaks                                                                                      |
| 2\. Restrain       | Any day over 1,150,000 gal, or a 6 p.m. total over 890,000                                           | Shut off Company-supplied irrigation at Quarry Hollow as its agreement requires. Call the large sites. Prepare the Leaf 31 notice                                                     |
| 3\. Prohibit       | Any day over 1,187,500 gal, or a 6 p.m. total over 919,000                                           | Vice President, Operations prohibits all sprinkler irrigation under Leaf 31.A for up to 14 days on 24 hours’ notice. Tell the fire official                                           |
| 4\. Hold the wells | Running total reaches 1,220,000 gal before midnight                                                  | Stop wells in turn and serve from storage until midnight. All wells off at 1,240,000. Tank not to go below 33 ft (about 524,000 gal); if it does, pumping resumes for fire protection |
| Break alarm        | Mill Flats zone meter over 350 gpm for 30 minutes outside flushing (normal summer peak is about 250) | Dispatch crew at once; isolate at Depot Street                                                                                                                                        |
| Exceedance         | Over 1,250,000 gal                                                                                   | Telephone the Department the next business day. Written notice within 10 days under Special Condition 9, with date, amount, cause and corrective action                               |

Step 4 only defers pumping to the next day, so it is used with Step 3 in effect. The Depot Street valves that would not hold on July 14, 2026 will be repaired or replaced with the Mill Flats valve work at the latest, and tested each spring.

##### Submittal

Submitted for Highlands Consolidated Water Corp.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Lori Hudson, Vice President, Operations

#### Appendix A. Corrected withdrawal record

Table A-1. Annual totals and maximum days

| **Year** | **Registered, MG** | **Corrected, MG** | **Maximum day registered** | **Maximum day corrected** | **Days over limit** |
|----------|--------------------|-------------------|----------------------------|---------------------------|---------------------|
| 2021     | 247.65             | 247.65            | 1,186,500                  | 1,186,500                 | 0                   |
| 2022     | 258.42             | 258.42            | 1,240,300                  | 1,240,300                 | 0                   |
| 2023     | 249.30             | 249.30            | 1,165,500                  | 1,165,500                 | 0                   |
| 2024     | 242.00             | 251.78            | 1,183,900                  | 1,222,140                 | 0                   |
| 2025     | 249.13             | 261.33            | 1,237,900                  | 1,276,795                 | 8                   |
| 2026\*   | 202.12             | 212.37            | 1,083,300                  | 1,120,520                 | 1                   |

\* January 1 to October 31, 2026. Maximum-day columns for 2026 leave out July 14; its exceedance is counted in the last column.

Table A-2. Days over 1,250,000 gallons after correction

| **Date**      | **Registered, gal** | **Corrected, gal** | **Over the limit by** | **Cause**                        |
|---------------|---------------------|--------------------|-----------------------|----------------------------------|
| June 22, 2025 | 1,228,400           | 1,266,763          | 16,763                | Irrigation, even date, dry spell |
| June 28, 2025 | 1,233,400           | 1,271,679          | 21,679                | Irrigation, even date, dry spell |
| June 30, 2025 | 1,237,900           | 1,276,795          | 26,795                | Irrigation, even date, dry spell |
| July 6, 2025  | 1,213,100           | 1,251,450          | 1,450                 | Irrigation, even date, dry spell |
| July 12, 2025 | 1,215,400           | 1,253,769          | 3,769                 | Irrigation, even date, dry spell |
| July 22, 2025 | 1,217,800           | 1,255,501          | 5,501                 | Irrigation, even date, dry spell |
| July 24, 2025 | 1,216,800           | 1,254,066          | 4,066                 | Irrigation, even date, dry spell |
| July 26, 2025 | 1,233,100           | 1,271,768          | 21,768                | Irrigation, even date, dry spell |
| July 14, 2026 | 1,265,700           | 1,302,056          | 52,056                | Main break, about 212,000 gal    |

July 6, 2025 was over by about 0.1 percent, less than the 1 percent uncertainty of the meter test. It is listed all the same. Without the main break, July 14, 2026 would have been about 1,090,000 gallons.

#### Appendix B. Setting for the Mill Flats valve

Mill Flats is fed only through Mill and Depot Streets (elevation 575 ft). Overlook Terrace, 11 homes at 634 to 668 ft, is at the far end of the zone. The 2023 model shows 9 ft of head loss to it at peak hour. The State Sanitary Code requires at least 20 psi at ground level under all flow conditions. The normal working minimum is 35 psi (Ten States Standards).

Table B-1. Pressure and leakage by setting

| **Setting at the valve**                  | **None** | **60 psi** | **70 psi** | **80 psi** | **90 psi** |
|-------------------------------------------|----------|------------|------------|------------|------------|
| Highest Overlook home, no flow, psi       | 73.6     | 19.7       | 29.7       | 39.7       | 49.7       |
| **Highest Overlook home, peak hour, psi** | **69.7** | **15.8**   | **25.8**   | **35.8**   | **45.8**   |
| Holds 35 psi at peak hour                 | Yes      | No         | No         | Yes        | Yes        |
| Average Mill Flats pressure, psi          | 123      | 69         | 79         | 89         | 99         |
| Leakage saved, gpm                        | 0.0      | 14.2       | 11.6       | 8.9        | 6.3        |

The lowest setting that holds 35 psi is 79 psi, so 80 psi is used. Before design is final, the hydraulic model will be run for fire flow at Overlook Terrace at this setting. Moving the 11 homes to the High Zone would allow a lower setting but needs about 1,900 ft of main and a brook crossing, which the program cannot fund.

#### Appendix C. Conditions of service for Quarry Hollow

To be stated in writing and recorded with the service agreement under P.S.C. No. 3, Leaf 23, before the first meter is set.

1.  **Irrigated area.** No more than 2.6 acres of common lawn may be irrigated from the Company’s main: 1.5 acres in Phase 1 and 1.1 acres in Phase 2. Any other lawn is left unirrigated or supplied from a source other than the Company’s system.

2.  **Application.** No more than 1.0 inch a week, between midnight and 6 a.m., using weather-based controllers with rain sensors.

3.  **Separate metering.** Irrigation has its own metered service with backflow preventer. None is taken from fire or domestic services.

4.  **Watering days.** Two controllers, one per half of the irrigated area. One runs on even dates and the other on odd dates, whatever the street address.

5.  **Establishing turf.** Seed or sod is established from September 1 to May 15. No establishment watering from the Company’s system from May 16 to August 31.

6.  **Soil.** At least 6 inches of topsoil under all irrigated lawn.

… (the rest is in the original file)

## DRAFT\_DEC\_Special\_Condition\_9\_notice.docx

[Open the file](output/DRAFT_DEC_Special_Condition_9_notice.docx) · Word document, 38 KB

**DRAFT for review by Lori Hudson and counsel. Delete this line before sending.**

**HIGHLANDS CONSOLIDATED WATER CORP.**  
36 West 37th Street, 9th Floor, New York, NY 10018

\[Date sent\]

New York State Department of Environmental Conservation  
Division of Environmental Permits, Region 3  
New Paltz, New York  
Attn: Peter Nunez, Environmental Analyst

**Re: Notice of exceedance, Special Condition 9. Water Withdrawal Permit 3-3729-00118/00004, Amberley Lake System, PWSID NY3930417**

Dear Mr. Nunez:

This is written notice that withdrawal at Amberley exceeded the 1,250,000 gallon limit in Special Condition 4 on the nine days below. Eight have not been reported before. The ninth, July 14, 2026, was reported as 1,265,700 gallons, and that figure is corrected here.

| **Date**      | **As registered, gal** | **Corrected, gal** | **Over the limit by** | **Cause**                |
|---------------|------------------------|--------------------|-----------------------|--------------------------|
| June 22, 2025 | 1,228,400              | 1,266,763          | 16,763                | Irrigation, dry weather  |
| June 28, 2025 | 1,233,400              | 1,271,679          | 21,679                | Irrigation, dry weather  |
| June 30, 2025 | 1,237,900              | 1,276,795          | 26,795                | Irrigation, dry weather  |
| July 6, 2025  | 1,213,100              | 1,251,450          | 1,450                 | Irrigation, dry weather  |
| July 12, 2025 | 1,215,400              | 1,253,769          | 3,769                 | Irrigation, dry weather  |
| July 22, 2025 | 1,217,800              | 1,255,501          | 5,501                 | Irrigation, dry weather  |
| July 24, 2025 | 1,216,800              | 1,254,066          | 4,066                 | Irrigation, dry weather  |
| July 26, 2025 | 1,233,100              | 1,271,768          | 21,768                | Irrigation, dry weather  |
| July 14, 2026 | 1,265,700              | 1,302,056          | 52,056                | Main break, Depot Street |

**How we learned of it.** Tri-County Flow Services tested the well meters on September 16 and 17, 2026 and issued its report on October 2, 2026. The Well 2 meter was reading 6.1 percent low because its converter held the wrong calibration factor. Our daily records show the error began on March 19, 2024, when lightning took down the meter panel. The exceedances appeared when the correction was applied to the daily record.

**Corrective action.** The Well 2 meter will be reset to its stamped factor and verified by December 31, 2026. Corrected annual withdrawal reports for 2024 and 2025 will follow by January 31, 2027. The Water Conservation Program due to the Department on December 18, 2026 moves large irrigation systems off the peak dates by May 1, 2027 and sets numeric triggers for prohibiting irrigation before the limit is reached.

Please call me with any questions.

Sincerely,

Lori Hudson  
Vice President, Operations

## Note\_to\_Lori.docx

[Open the file](output/Note_to_Lori.docx) · Word document, 38 KB

#### Lori: Amberley program, what needs you

**Yes, Amberley has the water for all 168 units, if the program is carried out.** Projected maximum day in summer 2029 is 1,165,200 gallons, 6.8% under the limit. DEC asks for 5%.

**For Steven Kennedy:** yes, if DEC approves the extension, our program work is done on time, and he accepts conditions. Only half his lawn is irrigated from our main, separately metered. The 72 Phase 2 meters wait for a test in January 2029. Foundations poured before DEC acts are at his own risk. Our will-serve letter also lapses March 12, 2028, before his first June 2028 move-ins.

##### To decide or sign

| **What**                                                                                                                                                                                                                                                                                                                                                                                                                                                      | **When**                              |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| **Written notice to DEC of nine days over the limit.** The Well 2 meter has read 6.1% low since a lightning hit in March 2024. Corrected, we were over on eight days in summer 2025, and July 14, 2026 was 1,302,056, not the 1,265,700 DEC accepted. The permit gives ten days from when we learn of it, and Tri-County’s report is dated October 2. A draft letter is in the folder. Have counsel read it.                                                  | Now. Do not hold it for Dec. 18       |
| **Tell Tri-County to reset Well 2** to 1.1759. They left it as found, waiting for us. About \$2,400 from 2026 money.                                                                                                                                                                                                                                                                                                                                          | By Dec. 31                            |
| **Corrected annual withdrawal reports** for 2024 and 2025.                                                                                                                                                                                                                                                                                                                                                                                                    | By Jan. 31                            |
| **Stonecrop Ridge HOA.** The records point to its 14 acres being watered through three unmetered fire services: 8.8 million gallons a year. Nobody has inspected yet. I would call the manager, J. Valdez, before any letter; in May he asked Andrea if the bills we sent were all of them. Then Leaf 17.B notice, with the fire official told first. Your call with counsel: whether to bill for the past. At the metered rate 2025 comes to about \$87,000. | Inspect by Jan. 15; notice by Jan. 31 |
| **Watering-day notices** to Stonecrop and Fox Hollow HOA, with a copy to the PSC Secretary.                                                                                                                                                                                                                                                                                                                                                                   | Mail by Mar. 26                       |
| **The Program itself.** Once DEC approves it, every date and number in it is enforceable under the permit. Check the dates with Tuan before you sign.                                                                                                                                                                                                                                                                                                         | After Dec. 1 board; due Dec. 18       |

##### To know before it goes out

- **The board will see the exceedances in this document.** Better they hear it from you first.

- **Doris’s 10% is not in the plan.** Water loss is 23.3% on corrected records (19.6% on the old ones) and reaches about 16% by 2031. Ten percent would need less leakage than the industry formula treats as unavoidable for our pipes.

- **The room is thin: 22,300 gallons in 2029.** If the watering days do not move, we break the limit itself. If Quarry Hollow uses what its engineer estimated, we stay under the limit but miss DEC’s 5%. Peter may ask, because that estimate is in our application. Section 4 answers it.

- **Soo-ah’s meters.** Her 27 million gallons is the vendor’s rule of thumb. Our bench test says 6.5, or \$64,000 a year and a 16-year payback, with no drop in pumping. Doing 85% would leave \$31,300 for everything else. The plan replaces the 500 oldest meters for \$157,500, with about an 8-year payback.

- **Tuan’s valve is in, at 80 psi, not 60.** At 60 the top of Overlook Terrace would get about 16 psi. The fire-flow model still has to be run.

- **Money:** \$792,662 of the \$900,000. The tightest year is 2028, \$8,350 under the cap.

- **My judgment calls:** half of the 2019 leak yield; audits save 10% on average and 5% on the peak; Quarry Hollow homes use what Alder Court’s do plus 10%; Stonecrop’s three lines carry equal shares. All can be changed on the workbook’s Inputs sheet. The Program does not name either HOA.
