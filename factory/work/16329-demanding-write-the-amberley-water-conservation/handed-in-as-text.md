# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Amberley\_Program\_Workbook.xlsx

[Open the file](output/Amberley_Program_Workbook.xlsx) · Excel workbook, 617 KB

**Sheet: Summary**

| Amberley Water Conservation Program 2027-2031: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Everything on this sheet is calculated. Change yellow cells on Inputs, Prices and Budget; results here move. |   |   |   |   |   |
| Maximum-day withdrawal, gal | 2027 | 2028 | 2029 | 2030 | 2031 |
| Without the program | 1,280,887.37 | 1,330,044.03 | 1,366,957.52 | 1,369,003.51 | 1,371,049.49 |
| With the program | 1,164,310.53 | 1,160,791.21 | 1,168,632.92 | 1,165,275.35 | 1,163,137.72 |
| Must not exceed | 1250000 | 1250000 | 1187500 | 1187500 | 1187500 |
| Room left | 85689.5 | 89208.8 | 18867.1 | 22224.6 | 24362.3 |
| Below the limit by | 0.0686 | 0.0714 | 0.0651 | 0.0678 | 0.0695 |
| Test met? | Yes | Yes | Yes | Yes | Yes |
| Program cost | 191956 | 188400 | 160934 | 163486 | 111886 |
| Key figures |   |   |   |   |   |
| Water for all 168 Quarry Hollow units? | Yes, with program | Tests all five summers on the Projection sheet |   |   |   |
| Program total, against \$900,000 | 816662 | Reserve is the difference |   |   |   |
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
| Balance, MeterTest, NightFlow, MaxDay, Checks, Step2 | 2025 water balance and the evidence under it, the fire-service split, the 6 p.m. triggers, and how long Quarry Hollow irrigation would be shut off. |   |   |   |   |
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
| Share moved to odd dates | 0.6667 |   | Two of the three services, 200 and 210 Stonecrop Ridge Dr. Their bypass meters took 66% of the total advance in the year to Sept. 2025 and 68% in the year to Sept. 2026 (Checks sheet). Any other pair could be as low as 57% |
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

… (27 more rows in the original file)

**Sheet: Prices**

| Unit prices |   |   |   |
|---|---|---|---|
| 2026 quotes and blanket contracts from the pricing list. No escalation: Finance carries it separately. |   |   |   |
| Item | Price | Unit | Note |
| Acoustic leak survey | 285 | mile | Hudson Leak Locators, 10 mi minimum |
| Planned repair, main leak | 7800 | each | incl. restoration |
| Planned repair, service leak | 4100 | each | incl. restoration |
| PRV vault, Mill St and Depot St | 138000 | lump sum | from the 2025 Lake Secor Heights job. No temporary supply for Mill Flats shown in the price |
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
| Depot Street isolating valve, replaced | 12000 | each | Allowance, no quote yet: 10 in. valve, excavation and restoration. Not in the pricing list. Temporary supply for Mill Flats not included |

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
| Depot Street isolating valves replaced | 2 | 0 | 0 | 0 | 0 | 2 | 24000 | 0 | 0 | 0 | 0 | 24000 |
| Large-site irrigation audits | 12 | 0 | 0 | 0 | 0 | 12 | 17400 | 0 | 0 | 0 | 0 | 17400 |
| Residential irrigation audits | 100 | 0 | 100 | 100 | 0 | 300 | 17500 | 0 | 17500 | 17500 | 0 | 52500 |
| Toilet rebates | 0 | 0 | 150 | 150 | 0 | 300 | 0 | 0 | 22500 | 22500 | 0 | 45000 |
| Seasonal water-use inspector | 1 | 1 | 1 | 1 | 1 | 5 | 21500 | 21500 | 21500 | 21500 | 21500 | 107500 |
| Mailing to all accounts | 1 | 1 | 1 | 1 | 1 | 5 | 3100 | 3100 | 3100 | 3100 | 3100 | 15500 |
| Well and zone meter verification | 5 | 5 | 5 | 5 | 5 | 25 | 12000 | 12000 | 12000 | 12000 | 12000 | 60000 |
| Large customer meter tests | 0 | 0 | 39 | 0 | 0 | 39 | 0 | 0 | 17550 | 0 | 0 | 17550 |
| Large meters replaced after test | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 0 | 11600 | 0 | 11600 |
| 5/8 in. meters replaced, oldest first | 0 | 0 | 150 | 175 | 175 | 500 | 0 | 0 | 47250 | 55125 | 55125 | 157500 |
| Total |   |   |   |   |   |   | 191956 | 188400 | 160934 | 163486 | 111886 | 816662 |
| Annual cap and program cap |   |   |   |   |   |   | 210000 | 210000 | 210000 | 210000 | 210000 | 900000 |
| Left under the cap |   |   |   |   |   |   | 18044 | 21600 | 49066 | 46514 | 98114 | 83338 |
| Within cap? |   |   |   |   |   |   | Yes | Yes | Yes | Yes | Yes | Yes |
| Money left unspent is reserve. It stays in the \$900,000, but no more than the amount left in row 22 can be spent in any one year. The VP Operations releases it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside the cap: meters, backflow preventers and irrigation services paid for by customers (Leaf 17.B) and everything at Quarry Hollow (Leaf 23). |   |   |   |   |   |   |   |   |   |   |   |   |
| Well 2 is to be reset in 2026, before the program starts. \$2,400 at the Tri-County price; not in this budget. |   |   |   |   |   |   |   |   |   |   |   |   |
| Audits and rebates are credited the summer after they are done. Repeat surveys after 2027 hold the gain and are given no added credit. Cutting or delaying a quantity here also cuts or delays its saving on Projection. |   |   |   |   |   |   |   |   |   |   |   |   |
| Extra leak repairs the 2027 cap can carry, at the average budgeted price | 3 |   |   |   |   |   |   |   |   |   |   |   |
| Highest vault price the 2028 cap can carry, if nothing else is added | 173400 |   |   |   |   |   |   |   |   |   |   |   |
| Same, above the estimate without contingency | 0.2565 |   |   |   |   |   |   |   |   |   |   |   |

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
| Leak survey and repair | 0.5 | 1 | 1 | 1 | 1 | From Budget: survey miles and repairs done. Part share in the first summer |
| Mill Flats PRV | 0 | 0 | 1 | 1 | 1 | From Budget: credited the summer after the vault is built |
| Fire-service irrigation metered and scheduled | 0 | 1 | 1 | 1 | 1 | Metered by May 2027. Schedule credited the summer after the audits on Budget |
| Large-site audits | 0 | 1 | 1 | 1 | 1 | From Budget: credited the summer after the audits |
| Residential audits done before the season | 0 | 100 | 100 | 200 | 300 |   |
| Toilets replaced before the season | 0 | 0 | 0 | 150 | 300 |   |
| With the program: even dates |   |   |   |   |   |   |
| Start: design day plus leakage growth | 1,280,887.37 | 1,282,933.36 | 1,284,979.34 | 1,287,025.33 | 1,289,071.31 |   |
| after 1. watering days | 1,178,684.07 | 1,180,730.05 | 1,182,776.04 | 1,184,822.02 | 1,186,868.01 |   |
| after 2. leak repair | 1,164,310.53 | 1,151,982.97 | 1,154,028.96 | 1,156,074.94 | 1,158,120.93 |   |
| after 3. PRV | 1,164,310.53 | 1,151,982.97 | 1,141,172.00 | 1,143,217.98 | 1,145,263.97 |   |
| after 4. fire-service irrigation | 1,164,310.53 | 1,149,850.71 | 1,139,039.73 | 1,141,085.71 | 1,143,131.70 |   |
| after 5. large-site audits | 1,164,310.53 | 1,144,145.03 | 1,133,334.06 | 1,135,380.04 | 1,137,426.03 |   |
| after 6. residential audits | 1,164,310.53 | 1,135,791.65 | 1,124,980.67 | 1,123,360.41 | 1,122,960.07 |   |
| after 7. toilets | 1,164,310.53 | 1,135,791.65 | 1,124,980.67 | 1,121,623.11 | 1,119,485.47 |   |
| plus Quarry Hollow, with conditions | 1,164,310.53 | 1,160,791.21 | 1,168,632.92 | 1,165,275.35 | 1,163,137.72 |   |
| With the program: odd dates |   |   |   |   |   |   |
| Start: highest odd date plus leakage growth | 1,073,187.38 | 1,075,233.36 | 1,077,279.35 | 1,079,325.34 | 1,081,371.32 |   |
| after 1. watering days | 1,175,390.68 | 1,177,436.67 | 1,179,482.65 | 1,181,528.64 | 1,183,574.62 |   |
| after 2. leak repair | 1,161,017.14 | 1,148,689.59 | 1,150,735.57 | 1,152,781.56 | 1,154,827.54 |   |
| after 3. PRV | 1,161,017.14 | 1,148,689.59 | 1,137,878.61 | 1,139,924.59 | 1,141,970.58 |   |
| after 4. fire-service irrigation | 1,161,017.14 | 1,144,425.05 | 1,133,614.08 | 1,135,660.06 | 1,137,706.05 |   |
| after 5. large-site audits | 1,161,017.14 | 1,139,766.50 | 1,128,955.53 | 1,131,001.51 | 1,133,047.50 |   |
| after 6. residential audits | 1,161,017.14 | 1,131,413.12 | 1,120,602.14 | 1,118,981.88 | 1,118,581.54 |   |
| after 7. toilets | 1,161,017.14 | 1,131,413.12 | 1,120,602.14 | 1,117,244.58 | 1,115,106.94 |   |
| plus Quarry Hollow, with conditions | 1,161,017.14 | 1,156,412.68 | 1,164,254.39 | 1,160,896.82 | 1,158,759.19 |   |
| Result |   |   |   |   |   |   |
| Maximum day with the program | 1,164,310.53 | 1,160,791.21 | 1,168,632.92 | 1,165,275.35 | 1,163,137.72 |   |
| Must not exceed | 1250000 | 1250000 | 1187500 | 1187500 | 1187500 | Limit until Quarry Hollow is full, then 5 percent below it |
| Room left | 85689.5 | 89208.8 | 18867.1 | 22224.6 | 24362.3 |   |
| Below the limit by | 0.0686 | 0.0714 | 0.0651 | 0.0678 | 0.0695 |   |
| Test met? | Yes | Yes | Yes | Yes | Yes |   |
| Maximum-day saving by measure, net of those above it |   |   |   |   |   |   |
| 1. Watering-day reassignment | 102203 | 102203 | 102203 | 102203 | 102203 |   |
| 2. Leak survey and repair | 14373.5 | 28747.1 | 28747.1 | 28747.1 | 28747.1 |   |
| 3. Mill Flats PRV | 0 | 0 | 12857 | 12857 | 12857 |   |
| 4. Fire-service irrigation metered and scheduled | 0 | 2132.27 | 2132.27 | 2132.27 | 2132.27 |   |
| 5. Large-site irrigation audits | 0 | 5705.67 | 5705.67 | 5705.67 | 5705.67 |   |
| 6. Residential irrigation audits | 0 | 8353.38 | 8353.38 | 12019.6 | 14466 |   |
| 7. Toilet rebates | 0 | 0 | 0 | 1737.3 | 3474.6 |   |
| 8. Quarry Hollow conditions | 0 | 22111.1 | 38325.9 | 38325.9 | 38325.9 | What Quarry Hollow adds to the maximum day as proposed, less what it adds with conditions |
| Total | 116577 | 169253 | 198325 | 203728 | 207912 |   |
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
| Program as planned | 0 | 0 | 1,168,632.92 | 18867.1 | Yes | Yes |
| No watering days are reassigned | 102203 | -102203 | 1,270,836.22 | -83336.2 | No | No |
| Only the second association fails to move | 16912.6 | -16912.6 | 1,185,545.55 | 1954.45 | Yes | Yes |
| The two fire-service systems moved carry 57% of the draw, not 67% | 11697.4 | -11697.4 | 1,180,330.33 | 7169.67 | Yes | Yes |
| Leak survey finds half of what is credited | 14373.5 | 14373.5 | 1,183,006.46 | 4493.54 | Yes | Yes |
| PRV is not finished by June 2029 | 12857 | 12857 | 1,181,489.88 | 6010.12 | Yes | Yes |
| All irrigation audits save nothing on the peak day | 16191.3 | 17276.5 | 1,184,824.24 | 2675.76 | Yes | Yes |
| Quarry Hollow irrigates as proposed (5.2 acres, even dates) | 38325.9 | -10085.8 | 1,206,958.85 | -19458.9 | No | Yes |
| Quarry Hollow uses the engineer's 88,660 gal on its maximum day | 45007.8 | 45007.8 | 1,213,640.67 | -26140.7 | No | Yes |
| Quarry Hollow with no irrigation from the Company main | -10085.8 | -10085.8 | 1,158,547.15 | 28952.9 | Yes | Yes |
| Irrigation runs 5% above the 2025 peak | 32315.4 | 32150.8 | 1,200,948.34 | -13448.3 | No | Yes |
| All well meters read 1% low | 11686.3 | 11642.5 | 1,180,319.25 | 7180.75 | Yes | Yes |
| Leak credit halved, PRV late and audits save nothing, together | 43421.8 | 44507 | 1,212,054.75 | -24554.7 | No | Yes |
| Fire-service irrigation is neither metered nor shut off (no move, no schedule) | 87422.9 | -81026.1 | 1,256,055.86 | -68555.9 | No | No |
| Same, with Phase 2 held by its release test | 68770.2 | -99678.8 | 1,237,403.17 | -49903.2 | No | Yes |
| Fire-service irrigation is shut off instead of metered | -40513.1 | -81026.1 | 1,128,119.85 | 59380.1 | Yes | Yes |
| Quarry Hollow irrigates all 5.2 acres at 1.0 inch, split even and odd | 10085.8 | 10085.8 | 1,178,718.69 | 8781.31 | Yes | Yes |
| Quarry Hollow irrigates all 5.2 acres at 1.0 inch, all on even dates | 30257.3 | -10085.8 | 1,198,890.23 | -11390.2 | No | Yes |
| Fire-service irrigation neither metered nor shut off, each summer |   |   |   |   |   |   |
| Summer | Added to even | Added to odd | Maximum day | Must not exceed | Room left | Test met? |
| 2027 | 85290.7 | -85290.7 | 1,249,601.20 | 1250000 | 398.8 | Yes |
| 2028 | 87422.9 | -81026.1 | 1,248,214.15 | 1250000 | 1785.85 | Yes |
| 2029 | 87422.9 | -81026.1 | 1,256,055.86 | 1187500 | -68555.9 | No |
| 2030 | 87422.9 | -81026.1 | 1,252,698.29 | 1187500 | -65198.3 | No |
| 2031 | 87422.9 | -81026.1 | 1,250,560.66 | 1187500 | -63060.7 | No |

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
| Drop expected on the meter, per toilet | 15.4427 | gal/day | Before the share who would have replaced anyway comes off. This is the target for the before-and-after meter check |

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
| Unit use at which the 2029 test would fail, gal/day average |   |   | 228.542 | Against the planning use above and the engineer's 264 |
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
| Twice-a-week watering | 43% of outdoor use | No credit | Not used | Leaf 24.C needs a tariff amendment, which can be suspended for 150 days. Cutting days does not cut use in proportion, and two fixed days could raise the peak. |
| Showerhead kits | 6 MG/yr | No credit | Not used | Supplier figure. Homes already average about 52 gal per person per day in winter. |
| Summer rate tier | Not estimated | No credit | 2029 rate filing | No new rates before 2030. |
| Move large sites to odd dates | (added) | 102,203 gal off the maximum day | Used, first | Costs a letter. Allowed by Leaf 24.B on 30 days' notice. 200 and 210 Stonecrop Ridge Dr, and Fox Hollow. |
| Meter the irrigation on three fire services | (added) | 8.8 MG/yr found | Used, by May 2027 | Leaf 17.B. Customer pays for the meters. Any take-off not metered by April 30, 2027 is locked or disconnected. |

… (7 more sheets in the original file: NightFlow, MeterTest, MaxDay, Checks, Step2, Daily, Accounts)

## Amberley\_Water\_Conservation\_Program\_2027-2031.docx

[Open the file](output/Amberley_Water_Conservation_Program_2027-2031.docx) · Word document, 340 KB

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
| **With the program**                | **1,164,300** | **1,160,800** | **1,168,600** | **1,165,300** | **1,163,100** |
| Must not exceed                     | 1,250,000     | 1,250,000     | 1,187,500     | 1,187,500     | 1,187,500     |
| Below the limit by                  | 6.9%          | 7.1%          | 6.5%          | 6.8%          | 6.9%          |

Quarry Hollow is counted at 96 units in summer 2028 and 168 units from summer 2029. The 2029 to 2031 test is 5 percent below the limit. Projections in this document are rounded to the nearest 100 gallons, so sums may differ slightly.

**The withdrawal record has been corrected, and it shows exceedances.** The Well 2 meter has read 6.1 percent low since March 19, 2024. With the correction, withdrawal was above the limit on eight days in June and July 2025, and the July 14, 2026 main break day was 1,302,056 gallons, not 1,265,700. Every figure in this document uses the corrected record. Written notice under Special Condition 9 is being given separately.

**Most of the reduction comes from moving water between days.** Under the odd/even rule, the largest lawns in the system happen to fall on even dates. Moving three irrigation systems to odd dates takes about 102,200 gallons off the maximum day. It can be in force by May 1, 2027, two summers before Quarry Hollow is full. Leak repair, lower pressure in Mill Flats, irrigation audits and conditions on Quarry Hollow supply the rest.

**The program costs \$816,662 over five years**, within a limit of \$900,000 in total and \$210,000 in any one year.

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

The correction multiplies Well 2 volumes from March 19, 2024 by 1.1759/1.1042, or 1.0649. The other meters are not adjusted, because their errors are inside the 1 percent uncertainty of the test. This raises 2025 withdrawal from 249.1 to 261.3 million gallons (MG). Appendix A lists the corrected annual totals and every day over the limit. The meter will be reset and verified by December 31, 2026, as Special Condition 6 requires, and corrected annual reports for 2024 and 2025 will be filed under Special Condition 8.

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

**Irrigation through private fire services.** SCADA shows a steady draw of 533 gpm in the High Zone from 1 to 5 a.m. on every even date from May 12 to September 28, in both 2025 and 2026. It did not miss one of the 69 even nights in either year, wet or dry, and never ran on an odd night. It matches no metered account. Three unmetered private fire services at one residential association serve about 14 acres of common lawn. The bypass meters on their detector checks (services A, B and C) advanced 12,361, 14,185 and 13,782 units in the year to September 2025, and 9,111, 15,436 and 11,386 in the year to September 2026. None of the other eleven fire services advanced more than 42 in either year. A pressure logger nearby recorded dips to 30 to 35 psi in the same hours on the same dates. The draw is 128,000 gallons a night, about 1.2 inches a week over 14 acres, and 8.8 MG a year.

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

**Committed development.** Quarry Hollow is the only one. Indoor use is taken from Alder Court, 112 individually metered townhouses in the same system, which registered 125 gallons a day per unit in 2025. Corrected for meter error and raised 10 percent because Alder Court’s bedroom mix is not on file, the planning figure is 142. A factor of 1.3 gives the indoor maximum day. As proposed, 5.2 acres of lawn would be irrigated at 1.2 inches a week from 2 Quarry Hollow Road, an even address, adding 48,400 gallons to every even date.

Table 4. Maximum-day withdrawal, with and without the program

| **Gallons per day**          | **2027**      | **2028**      | **2029**      | **2030**      | **2031**      |
|------------------------------|---------------|---------------|---------------|---------------|---------------|
| Design day, June 30, 2025    | 1,276,800     | 1,276,800     | 1,276,800     | 1,276,800     | 1,276,800     |
| Leakage growth since 2025    | 4,100         | 6,100         | 8,200         | 10,200        | 12,300        |
| Quarry Hollow as proposed    | 0             | 47,100        | 82,000        | 82,000        | 82,000        |
| **Without the program**      | **1,280,900** | **1,330,000** | **1,367,000** | **1,369,000** | **1,371,000** |
| Program measures (Section 3) | −116,600      | −169,300      | −198,300      | −203,700      | −207,900      |
| **With the program**         | **1,164,300** | **1,160,800** | **1,168,600** | **1,165,300** | **1,163,100** |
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
| 6\. Audit the 300 largest home irrigators      | 4,500                | 7,800                | –                | 8,400            | 8,400            | 12,000           | 14,500           |
| 7\. Replace 300 old toilets                    | –                    | 3,500                | –                | –                | –                | 1,700            | 3,500            |
| 8\. Conditions on Quarry Hollow                | 5,400                | 5,400                | –                | 22,100           | 38,300           | 38,300           | 38,300           |
| **Total**                                      | **56,700**           | **63,500**           | **116,600**      | **169,300**      | **198,300**      | **203,700**      | **207,900**      |

Audits and toilets are credited the summer after the work is done. Average day is over the full year.

**1. Reassign watering days.** The fire-service irrigation in Section 1 runs entirely on even dates. Once it is on metered service (measure 4), two of its three systems, those on services A and B, will be assigned odd dates, which moves 85,300 gallons. Their bypass meters took 66 percent of the total advance in the year to September 2025 and 68 percent in the year to September 2026, so two thirds is used. Meter readings in the first two weeks of watering in May 2027 will show the true split. If it differs, the assignment will be adjusted on 30 days’ notice, in force by July 1. A second large association with a metered 2-inch irrigation service will also move. Its 2025 reads imply about 33,800 gallons on a peak watering day. Half of that is credited, because spot checks find only about three quarters of sprinklers on their correct day. Leaf 24.B allows the change on 30 days’ notice to the customers and the Secretary of the Commission, and each site keeps at least three watering days in seven. Total use does not change, so there is no average-day saving.

**2. Leak survey and repair.** All 41.6 miles will be surveyed in April 2027. The 2019 survey of Mill Flats found seven leaks totaling about 21 gpm in 12.4 miles. Half that yield is credited for Mill Flats, 10.5 gpm. The High Zone has no survey on file. Its credit is the same yield per mile, scaled down for its lower leakage rate and then halved, 9.5 gpm. Repairs are budgeted for 13 leaks, largest first. Repeat surveys from 2029 hold the gain and get no further credit. Leakage after repair would still be 1.4 times the unavoidable level.

**3. Mill Flats pressure reduction.** A pressure reducing valve at Mill and Depot Streets, the zone’s only feed, will be set at 80 psi. Average zone pressure falls from 122 to 89 psi and leakage in proportion (M36 exponent 1.0), which saves 8.9 gpm of what is left after repairs. A 60 psi setting would save more but leave the highest homes on Overlook Terrace about 16 psi at peak hour (Appendix B). Six of the eight main breaks since January 2025 were in this zone, including the one on July 14, 2026. Lower pressure should reduce them. No credit is taken for that. Four private fire services in Mill Flats may feed sprinkler systems that were designed for today’s pressure. Each will be checked at the new setting before design is final, and the owners and the fire official told. If one would fall short, the setting will be raised or the system adapted first. This job and the new Depot Street valves both mean shutting the zone’s only feed. Before either shutdown, Mill Flats will be supplied another way, through a High Zone valve that is now closed or a temporary bypass, with enough flow for its 640 services and four fire services.

**4. Meter and schedule fire-service irrigation.** Under Leaf 17.B the association will be required to move this irrigation to metered service, at its own cost, before the 2027 season. The January 2027 inspection will locate every irrigation take-off on the three services. Any take-off not on metered service by April 30, 2027 will be locked shut or disconnected, and sealed, with the fire official told first. The fire services themselves stay open. The plan assumes each take-off can be shut on its own; one that has no valve will be cut and capped. From May 1 to October 15 the seals, the bypass meters and the overnight flow will be checked every week. If access is refused or a seal is broken, the Company will bill the water under Leaf 17.C and take legal action. It will close a fire service only as a last resort, after the notice to the fire official that Leaf 17.C requires and with interim fire protection in place. Billing alone turns the 8.8 MG from lost water into sold water and is not a saving. The saving claimed is from an audit and a weather-based schedule: 10 percent over the season and 5 percent on the maximum day. If the association stops irrigating, the saving is larger.

**5 and 6. Irrigation audits.** A certified auditor will test and reprogram the nine largest metered sites (over 500,000 gallons a season) and the 300 largest home irrigators, who used 28.4 MG, about two thirds of all single-family irrigation in 2025. The same 10 and 5 percent are credited. The home figure assumes 300 owners accept, largest users first. Audits are voluntary, so a refusal is filled from the next-largest user, who saves less. The 5 percent test is met even if no audit saves anything on the peak day (Table 6). The 10 and 5 percent are engineering judgment at the low end of published field results, because there is no Amberley data yet. The maximum-day figure is half the average because on the hottest days lawns need most of what is applied. A site’s peak-day use is taken as 1.02 percent of its season use, the ratio found for all metered irrigation in 2025.

**7. Toilet rebates.** Replacing a 3.5-gallon toilet lowers a home’s metered use by about 15.4 gallons a day: 2.22 gallons a flush, 5 flushes and 2.8 people per home, 2 toilets per home. The saving credited is 11.6, after 25 percent comes off for owners who would have replaced it anyway. Homes built before 1994 use only 7 gallons a day more in winter than newer ones, so about 400 still have old toilets. Rebates are limited to verified 3.5-gallon fixtures in those homes, and start in 2029, after the valve is paid for.

**8. Conditions on Quarry Hollow.** Leaf 23 lets the Company set conditions before the first meter. Irrigation from the Company’s main will be limited to 2.6 of the 5.2 acres at 1.0 inch a week, half on even dates and half on odd. This cuts the development’s maximum day from 82,000 to 43,700 gallons. Appendix C has the full conditions.

#### 4. Demonstration

**Before full occupancy.** Summer 2027 has no new units. Watering-day reassignment and the first repairs bring the maximum day to 1,164,300 gallons. In summer 2028 all 96 Phase 1 units are counted, although the last are not due until September, and the maximum day is 1,160,800. The limit is met in both years.

**At full occupancy.** Phase 2 is to be fully occupied in June 2029. The projected maximum day that summer is 1,168,600 gallons, 6.5% below the limit. The Department’s 5 percent test is 1,187,500, which leaves 18,900 gallons of room.

Table 6 tests that room by changing one assumption at a time.

Table 6. What the 2029 result depends on

| **Change from the plan, summer 2029**                             | **Maximum day, gal** | **5% test met** | **Limit met** |
|-------------------------------------------------------------------|----------------------|-----------------|---------------|
| **As planned**                                                    | **1,168,600**        | **Yes**         | **Yes**       |
| No watering days are reassigned                                   | 1,270,800            | No              | No            |
| The second association does not move                              | 1,185,500            | Yes             | Yes           |
| The two fire-service systems moved carry 57% of the draw, not 67% | 1,180,300            | Yes             | Yes           |
| The fire-service irrigation is neither metered nor shut off       | 1,256,100            | No              | No            |
| The same in summer 2027, before the 5% test applies               | 1,249,600            | –               | Yes           |
| The fire-service irrigation is shut off instead of metered        | 1,128,100            | Yes             | Yes           |
| Leak survey yields half the credit                                | 1,183,000            | Yes             | Yes           |
| Mill Flats valve not in service                                   | 1,181,500            | Yes             | Yes           |
| Irrigation audits save nothing on the peak day                    | 1,184,800            | Yes             | Yes           |
| Quarry Hollow irrigates as first proposed                         | 1,207,000            | No              | Yes           |
| Quarry Hollow uses its engineer’s 88,660 gal                      | 1,213,600            | No              | Yes           |
| Quarry Hollow has no Company-supplied irrigation                  | 1,158,500            | Yes             | Yes           |
| Irrigation peaks 5% above 2025                                    | 1,200,900            | No              | Yes           |
| All well meters read 1% low                                       | 1,180,300            | Yes             | Yes           |
| Half leak credit, no valve and no audit saving together           | 1,212,100            | No              | Yes           |

The 57 percent line is the lowest share any two of the three fire services showed in either year. Reassigning watering days is the one measure the limit itself depends on. It is first in the schedule for that reason, rests on existing tariff authority, and will have two summers of results before Quarry Hollow is full.

**If the fire-service irrigation is not metered.** Most of the water to be moved is on the three fire services. If they kept drawing on even dates, the limit would be met by only about 400 gallons in summer 2027 and broken in 2029. That is why any take-off not metered by April 30, 2027 will be locked or disconnected (measure 4). The Phase 2 release test in Appendix C is a second safeguard. It would not be passed in that case, and with Phase 1 alone the 2029 maximum day would be about 1,237,400 gallons, within the limit.

**The engineer’s estimate.** The application carries an average demand of 44,330 gallons a day for Quarry Hollow, or 264 per unit, from a design standard of 110 gallons a bedroom. Alder Court’s metered use is less than half that. Average use at Quarry Hollow would have to reach 228 gallons a day per unit before the 5 percent test failed. Because the two figures differ, the program does not rely on the lower one alone: Phase 2 meters will not be set until Phase 1 use has been measured. The release test is in Appendix C.

**What has to be true for all 168 units:**

- The Department approves the service area extension. No water is supplied before then (Special Condition 5).

- The fire-service irrigation is metered, or its take-offs are locked or disconnected, and the watering-day changes are in force, by May 1, 2027.

- Leak repairs are done by July 31, 2027 and the Mill Flats valve is in service by November 1, 2028.

- The Appendix C conditions are in the recorded service agreement before the first meter is set.

- The Phase 2 release test is passed by January 31, 2029.

#### 5. Schedule, budget and responsibility

Table 7. Schedule and responsible positions

| **Measure**                 | **Milestones**                                                                                                                                                                                                                                                                                                                                                                                                                                          | **Responsible position**                                 |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| Well 2 meter and records    | Reset and verify by Dec. 31, 2026. File corrected 2024 and 2025 reports by Jan. 31, 2027. Verify all five meters each September                                                                                                                                                                                                                                                                                                                         | Chief Operator; Vice President, Operations signs reports |
| 1\. Watering days           | Notices mailed by Mar. 26, 2027. In force May 1, 2027. Split between the three fire services read in May; any adjustment in force by July 1, 2027                                                                                                                                                                                                                                                                                                       | Vice President, Operations; Customer Service             |
| 2\. Leak survey and repair  | Full survey April 2027; repairs by July 31, 2027. Mill Flats again in 2029; High Zone by halves in 2030 and 2031                                                                                                                                                                                                                                                                                                                                        | Chief Operator                                           |
| 3\. Mill Flats valve        | Fire-flow model run, sprinkler design pressure of the four Mill Flats fire services checked at 80 psi, and design done by June 30, 2027. Owners and fire official told, and temporary supply for Mill Flats chosen, by the same date. Temporary supply proved before each shutdown. Health Department submittal by Sept. 30, 2027. Two Depot Street isolating valves replaced by Oct. 31, 2027. Build March to October 2028; in service by Nov. 1, 2028 | Water Resources engineer; Chief Operator                 |
| 4\. Fire-service irrigation | Site inspection, and notice to the fire official, by Jan. 15, 2027. Leaf 17.B notice by Jan. 31, 2027. Any take-off not metered by Apr. 30, 2027 locked or disconnected that day, fire official told first. Seals and overnight flow checked weekly, May 1 to Oct. 15                                                                                                                                                                                   | Vice President, Operations; Chief Operator               |
| 5\. Large-site audits       | Nine metered sites and the three systems in measure 4, May to July 2027                                                                                                                                                                                                                                                                                                                                                                                 | Water Resources engineer                                 |
| 6\. Home audits             | 100 each in 2027, 2029 and 2030; largest users first                                                                                                                                                                                                                                                                                                                                                                                                    | Customer Service; seasonal inspector                     |
| 7\. Toilet rebates          | 150 each in 2029 and 2030                                                                                                                                                                                                                                                                                                                                                                                                                               | Customer Service                                         |
| 8\. Quarry Hollow           | Conditions in the service agreement before the first meter. Phase 2 release review by Jan. 31, 2029                                                                                                                                                                                                                                                                                                                                                     | Vice President, Operations                               |
| Customer meters             | Test 39 meters of 1 inch and larger in 2029. Replace 500 of the 561 small meters installed to 2004, 2029 to 2031                                                                                                                                                                                                                                                                                                                                        | Chief Operator; Director of Finance and Rates            |
| Inspector and mailings      | May to September each year. One mailing each April                                                                                                                                                                                                                                                                                                                                                                                                      | Customer Service                                         |

The \$83,338 not assigned in Table 8 is a reserve. The \$210,000 annual limit decides how much of it can be used in any one year: \$18,044 in 2027, \$21,600 in 2028, and more from 2029. In 2027 that pays for about three leak repairs beyond the 13 budgeted, or for a higher price on the Depot Street valves, which are carried at an allowance of \$12,000 each because there is no quote yet. Other leaks found in 2027 will be ranked by size and repaired from 2029. In 2028 it covers a price of up to \$173,400 for the Mill Flats valve, 26 percent above the \$138,000 estimate. Neither price shows a temporary supply for Mill Flats. Opening a closed High Zone valve would take staff time only. A bypass main would have to fit in the same year’s room. Home audits and toilet rebates pause in 2028 to leave that room. Costs that the tariff places on customers (measure 4) or on the developer (measure 8) are outside this budget, as are staff time and emergency repairs. The Well 2 reset is paid in 2026. A summer rate tier will be considered in the rate case planned for 2029. No saving is credited to it.

Table 8. Annual budget

| **2026 prices**                                                  | **2027**      | **2028**      | **2029**      | **2030**      | **2031**      | **Total**     |
|------------------------------------------------------------------|---------------|---------------|---------------|---------------|---------------|---------------|
| Leak surveys and repairs                                         | \$79,956      | –             | \$19,534      | \$20,161      | \$20,161      | \$139,812     |
| Mill Flats valve: design, then construction with 10% contingency | \$16,500      | \$151,800     | –             | –             | –             | \$168,300     |
| Depot Street isolating valves, two (allowance)                   | \$24,000      | –             | –             | –             | –             | \$24,000      |
| Irrigation audits, large sites and homes                         | \$34,900      | –             | \$17,500      | \$17,500      | –             | \$69,900      |
| Toilet rebates                                                   | –             | –             | \$22,500      | \$22,500      | –             | \$45,000      |
| Seasonal inspector                                               | \$21,500      | \$21,500      | \$21,500      | \$21,500      | \$21,500      | \$107,500     |
| Mailings                                                         | \$3,100       | \$3,100       | \$3,100       | \$3,100       | \$3,100       | \$15,500      |
| Well and zone meter verification                                 | \$12,000      | \$12,000      | \$12,000      | \$12,000      | \$12,000      | \$60,000      |
| Large customer meters: tests and replacements                    | –             | –             | \$17,550      | \$11,600      | –             | \$29,150      |
| Small customer meters replaced                                   | –             | –             | \$47,250      | \$55,125      | \$55,125      | \$157,500     |
| **Total**                                                        | **\$191,956** | **\$188,400** | **\$160,934** | **\$163,486** | **\$111,886** | **\$816,662** |
| Left under the \$210,000 annual and \$900,000 total limits       | \$18,044      | \$21,600      | \$49,066      | \$46,514      | \$98,114      | \$83,338      |

#### 6. Verification and operating triggers

##### Yearly verification

The Company will report results to the Department by March 31 each year with the annual withdrawal report. The report will give the highest even and odd dates from verified meters, the weather leading up to each, an updated M36 balance, each check in Table 9, and money spent.

A mild summer proves little about a hot one. The maximum day will therefore be judged directly only when the 30 days before it had under 0.5 inch of rain and the summer had at least 25 days at 90°F or above. In every year, the measured values in Table 9 will replace the assumptions in the projection and the design-condition maximum day will be recalculated.

Table 9. What will be measured

| **Check**                                                         | **Now**             | **Target**                                                                            | **Tests measure** |
|-------------------------------------------------------------------|---------------------|---------------------------------------------------------------------------------------|-------------------|
| Steady 1 to 5 a.m. draw outside metered accounts                  | 533 gpm             | None from May 2027                                                                    | 1, 4              |
| July average withdrawal, even dates less odd dates                | 218,400 gal         | Under 40,000 gal                                                                      | 1                 |
| Mill Flats winter flow, 2 to 4 a.m.                               | 56 gpm              | 47 gpm in winter 2027–28; 38 gpm in winter 2028–29                                    | 2, 3              |
| High Zone winter flow, 2 to 4 a.m.                                | 76 gpm              | 68 gpm in winter 2027–28                                                              | 2                 |
| Season use at audited sites against similar sites not yet audited | Not measured        | 10% lower                                                                             | 5, 6              |
| Winter use at homes with rebates, before and after                | Not measured        | About 15 gal/day lower per toilet on the meter. Credited at 11.6, after 25% comes off | 7                 |
| Quarry Hollow indoor use, average per unit                        | 142 gal/day planned | 200 gal/day or less                                                                   | 8                 |
| Well and zone meters, yearly test                                 | Well 2 6.1% low     | Each within 2%                                                                        | All               |
| Well 2, gallons per motor hour, weekly                            | 427 gpm             | 455 gpm, within 2%                                                                    | All               |

If the recalculated maximum day is above the applicable limit in Table 1, the Company will act before the next May 1. If even and odd dates are out of balance, it will reassign or split the watering days of more large sites under Leaf 24.B, with the 30 days’ notice mailed by March 31. It will suspend Company-supplied irrigation at Quarry Hollow for the season, and set no more Phase 2 meters until the projection is back within the limit. From 2029 it will also carry out a further leak survey, with repairs, within the annual spending limit. In 2027 and 2028 that limit leaves no dependable room for one. The same March report will tell the Department which steps have been taken.

##### Operating triggers


… (the rest is in the original file)

## DRAFT\_DEC\_Special\_Condition\_9\_notice.docx

[Open the file](output/DRAFT_DEC_Special_Condition_9_notice.docx) · Word document, 38 KB

**DRAFT for review by Lori Hudson and counsel. Counsel to check the Cause and Corrective action paragraphs and the bracketed items. Delete this line before sending.**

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
| June 22, 2025 | 1,228,400              | 1,266,763          | 16,763                | Irrigation (see Cause)   |
| June 28, 2025 | 1,233,400              | 1,271,679          | 21,679                | Irrigation (see Cause)   |
| June 30, 2025 | 1,237,900              | 1,276,795          | 26,795                | Irrigation (see Cause)   |
| July 6, 2025  | 1,213,100              | 1,251,450          | 1,450                 | Irrigation (see Cause)   |
| July 12, 2025 | 1,215,400              | 1,253,769          | 3,769                 | Irrigation (see Cause)   |
| July 22, 2025 | 1,217,800              | 1,255,501          | 5,501                 | Irrigation (see Cause)   |
| July 24, 2025 | 1,216,800              | 1,254,066          | 4,066                 | Irrigation (see Cause)   |
| July 26, 2025 | 1,233,100              | 1,271,768          | 21,768                | Irrigation (see Cause)   |
| July 14, 2026 | 1,265,700              | 1,302,056          | 52,056                | Main break, Depot Street |

**Cause.** The eight 2025 days were even dates in a dry spell, when most of the large lawns water. Our flow records indicate that on each of them about 128,000 gallons was also drawn for irrigation through private fire services, which have no meters. Without that draw, none of the eight days would have been over the limit. The connections have not yet been inspected. On July 14, 2026 a 10-inch main split on Depot Street, with a loss of about 212,000 gallons.

**How we learned of it.** Tri-County Flow Services tested the well meters on September 16 and 17, 2026 and issued its report on October 2, 2026. The Well 2 meter was reading 6.1 percent low because its converter held the wrong calibration factor. Our daily records show the error began on March 19, 2024, when lightning took down the meter panel. The exceedances were identified on \[date to be confirmed\], when the correction was applied to the daily record. \[If that was more than ten days before this letter, counsel to add the reason.\]

**Corrective action.** Well 2 was outside the 5 percent tolerance in Special Condition 6. The meter will be reset to its stamped factor and verified by December 31, 2026, and the affected records corrected. Corrected annual withdrawal reports for 2024 and 2025 will follow by January 31, 2027. We will inspect the fire services by January 15, 2027 and give notice under Leaf 17.B of our tariff by January 31, 2027. Any irrigation take-off not on metered service by April 30, 2027 will be locked shut or disconnected, with the fire official told first. The fire services themselves will stay open. The Water Conservation Program due to the Department on December 18, 2026 moves large irrigation systems off the peak dates by May 1, 2027 and sets numeric triggers for prohibiting irrigation before the limit is reached.

Please call me with any questions.

Sincerely,

Lori Hudson  
Vice President, Operations

## Note\_to\_Lori.docx

[Open the file](output/Note_to_Lori.docx) · Word document, 39 KB

#### Lori: Amberley program, what needs you

**Yes, Amberley has the water for all 168 units, if the program is carried out.** Projected maximum day in summer 2029 is 1,168,600 gallons, 6.5% under the limit. DEC asks for 5%.

**To tell Steven Kennedy:** “Yes, Amberley has the water for all 168 units, once DEC approves the extension and our program work is done on time. We can irrigate half your lawn from our main, on its own meter. In a hot, dry spell we will shut that off on 24 hours’ notice. In a summer like 2025, expect it off for about six weeks from late June. The 72 Phase 2 meters wait until January 2029. They need your Phase 1 homes at 200 gallons a day or less, our Mill Flats valve in service, and our projection still passing. Foundations poured before DEC acts are at your own risk.”

##### To decide or sign

| **What**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | **When**                                                 |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| **Written notice to DEC of nine days over the limit.** The Well 2 meter has read 6.1% low since a lightning hit in March 2024. Corrected, we were over on eight days in summer 2025, and July 14, 2026 was 1,302,056, not the 1,265,700 DEC accepted. The permit gives ten days from when we learn of it. Tri-County’s report is dated October 2, so DEC may call this late. A draft letter is in the folder. Counsel should settle the date we found out and the wording on fire services.                                                                                                                                                                                                  | Now. Do not hold it for Dec. 18                          |
| **Tell Tri-County to reset Well 2** to 1.1759. They are waiting for us. About \$2,400, 2026 money.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | By Dec. 31                                               |
| **Corrected annual withdrawal reports** for 2024 and 2025.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | By Jan. 31                                               |
| **Stonecrop Ridge HOA.** Records point to its 14 acres being watered through three unmetered fire services, 8.8 million gallons a year. Nobody has inspected yet. I would call the manager, J. Valdez, before any letter; in May he asked Andrea if the bills we sent were all of them. Then Leaf 17.B notice, with the fire official told first. If it is not metered by April 30, we lock or disconnect the take-offs and leave the fire lines open. If it kept running, we would clear the 2027 limit by only 400 gallons and Phase 2 could not go ahead. For counsel: may we lock pipe on their property, and do we bill for the past? At the metered rate 2025 comes to about \$87,000. | Inspect by Jan. 15; notice by Jan. 31; locked by Apr. 30 |
| **Watering-day notices** to Stonecrop (200 and 210 Stonecrop Ridge Dr move, 240 stays) and Fox Hollow HOA, with a copy to the PSC Secretary.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Mail by Mar. 26                                          |
| **Quarry Hollow conditions** (Appendix C). If you agree, tell Steven before we file. Watering his lawn as first proposed fails DEC’s 5%. If he pushes on acreage: all 5.2 acres at 1.0 inch passes, but only if split between even and odd dates. It cuts our room from 18,900 gallons to 8,800, and then one slip, such as a late valve, fails the 5%. Our will-serve letter lapses before his June 2028 move-ins, so renew it.                                                                                                                                                                                                                                                             | Before Dec. 18; renew by Mar. 12, 2028                   |
| **The Program itself.** Once DEC approves it, every date and number in it is enforceable under the permit. Check the dates with Tuan before you sign.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | After Dec. 1 board; due Dec. 18                          |

##### To know before it goes out

- **The board will see the exceedances in this document.** Better they hear it from you first.

- **Doris’s 10% is not in the plan.** Water loss is 23.3% on corrected records (19.6% on the old ones) and reaches about 16% by 2031. Ten percent needs less leakage than the industry formula calls unavoidable here.

- **The room is thin: 18,900 gallons in 2029.** If the watering days do not move, we break the limit itself. If Quarry Hollow uses what its engineer estimated, we keep the limit but miss DEC’s 5%. Peter has that estimate; Section 4 answers it.

- **Soo-ah’s meters.** Her 27 million gallons is the vendor’s rule of thumb. Our bench test says 6.5, or \$64,000 a year and a 16-year payback, with no drop in pumping. Doing 85% leaves \$31,300 for all the rest. The plan replaces the 500 oldest meters for \$157,500, with about an 8-year payback.

- **Tuan’s valve is in, at 80 psi, not 60.** At 60 the top of Overlook Terrace gets 16 psi. First check the fire-flow model and any sprinklers at Foundry Lofts, Putnam Cold Storage, St. Brendan and the Fire District. They lose 33 psi.

- **Money:** \$816,662 of the \$900,000. The yearly cap leaves only \$18,044 spare in 2027 and \$21,600 in 2028, so home audits and rebates pause in 2028. The \$24,000 for two new Depot Street valves is my allowance. Tuan should get a price, and plan how Mill Flats is supplied while its only feed is shut, there and at the vault. Neither price shows that.

- **My judgment calls:** half of the 2019 leak yield; audits save 10%, 5% on the peak; Quarry Hollow homes use what Alder Court’s do plus 10%; two of Stonecrop’s three lines carry two thirds of the draw (readings say 66% and 68%; we still pass at 57%); 300 homeowners accept an audit. All are yellow cells in the workbook. The Program does not name either HOA.
