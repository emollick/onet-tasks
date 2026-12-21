# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Avionics\_Component\_Reliability\_Report\_2026.docx

[Open the file](output/Avionics_Component_Reliability_Report_2026.docx) · Word document, 408 KB

**Annual Avionics Component Reliability Report**

Year ended 30 November 2026

**To:** Reliability Control Board, for the meeting of Thursday 17 December 2026

**From:** Kayla Weber, Manager, Avionics Engineering

Three of the ten controlled components finished the year in alert: the radio altimeter, the weather radar and the VHF transceiver. Each has one main cause, and changing more boxes does not cure any of them. The display unit is not in alert, but it cost us more than the other three problems together. Its backlights are wearing out, and backlight failures rose from 8 to 17 in a year. These four problems cost about \$677,000 in 2026. The actions below cost about \$230,000 in 2027.

Decisions the Board is asked to take

|       | **Subject**            | **Decision**                                                                                                                                                                                                | **2027 cost**             |
|-------|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| **1** | **Radio altimeters**   | **Decline** scheduled removal at 4,000 hours. **Approve** replacement of the antennas and coax on five Gulfline-converted aircraft, 11 March to 22 May.                                                     | \$44,200                  |
| **2** | **Display units**      | **Approve** scheduled removal of the 4088-101 for backlight renewal at 10,000 hours since the last renewal, from AMP Rev 23. First-year list: 36 removals, March to November (Appendix A), plus two spares. | \$169,300                 |
| **3** | **Weather radar**      | **Approve** taking two repeat units, WX1398 and WX8491, out of circulation for overhaul.                                                                                                                    | \$16,400                  |
| **4** | **VHF transceivers**   | **Direct** that no more overhauled power amplifier modules are accepted, and that \$23,507 is claimed back from Tri-Rivers under warranty.                                                                  | None                      |
| **5** | **AMP task intervals** | **Approve** two of the seven requests, **hold** one and **decline** four (section 4).                                                                                                                       | Saves 61 man-hours a year |
| **6** | **2027 alert levels**  | **Adopt** the calculated levels for seven components. **Keep** the 2026 levels for the three in alert (section 5).                                                                                          | None                      |
| **7** | **RPM Appendix A**     | **Correct** the VHF quantity to two or three by tail. Only 15 of 32 aircraft have the third unit active.                                                                                                    | None                      |

#### 1. Where the ten components stand

Table 1. Unscheduled removals per 1,000 unit hours, reporting year 2026. MTBF counts shop-confirmed failures only.

| **Component**              | **Unsch. removals** | **Rate** | **Alert level** | **Status**   | **MTBUR (h)** | **MTBF (h)** | **No fault found** | **No shop report yet** |
|----------------------------|---------------------|----------|-----------------|--------------|---------------|--------------|--------------------|------------------------|
| Radio altimeter (LRRA)     | 34                  | 0.227    | 0.123           | **In alert** | 4,414         | 50,029       | 30 (88%)           | 1                      |
| Weather radar              | 12                  | 0.160    | 0.122           | **In alert** | 6,254         | 18,761       | 6 (50%)            | 2                      |
| VHF transceiver            | 19                  | 0.108    | 0.089           | **In alert** | 9,261         | 13,536       | 3 (16%)            | 2                      |
| ADIRU                      | 8                   | 0.053    | 0.066           | Below        | 18,761        | 21,441       | 1 (13%)            | 0                      |
| ATC transponder            | 8                   | 0.053    | 0.106           | Below        | 18,761        | 30,017       | 2 (25%)            | 0                      |
| TCAS computer              | 4                   | 0.053    | 0.087           | Below        | 18,761        | None failed  | 2 (50%)            | 1                      |
| Display unit               | 22                  | 0.049    | 0.076           | Below        | 20,466        | 23,698       | 2 (9%)             | 1                      |
| Flight control computer    | 6                   | 0.040    | 0.067           | Below        | 25,014        | 37,522       | 0                  | 0                      |
| Multi-mode receiver        | 6                   | 0.040    | 0.069           | Below        | 25,014        | 75,043       | 2 (33%)            | 2                      |
| Flight management computer | 4                   | 0.027    | 0.092           | Below        | 37,522        | 50,029       | 1 (25%)            | 0                      |

Two corrections to the raw data change the picture:

- **The ADIRU is not in alert.** Stations coded 11 removals as unscheduled that were not for a fault: 8 for SB 34-1187 and 3 robberies. Taken as coded, the rate would be 0.127.

- **The VHF transceiver is in alert.** Counting three units on every aircraft, as RPM Appendix A now reads, would give 0.084 and hide it. I counted the third unit from the date it became active on each tail.

Figure 1. Three-year trend by quarter

(picture: Ten small charts of quarterly removal rate, four-quarter rate and 2026 alert level for each component)

#### 2. Components in alert

##### 2.1 Radio altimeter: water in the antennas, not bad boxes

This closes action 25-13. Five of the six aircraft converted by Gulfline made 27 of the 34 removals. Their rate was 1.01 per 1,000 unit hours. The aircraft converted at Greensboro ran at 0.057, well under the alert level.

Figure 2. Radio altimeter removals by converter

(picture: Stacked bars of radio altimeter removals by quarter, Gulfline and Greensboro aircraft)

- The shop found nothing wrong with any of the 27 units. Crews wrote up 21 of them in rain, on a wet runway or after de-icing.

- Crews swapped the left and right units three times before a change. The fault stayed on the same side of the aircraft each time.

- On 18 March the Atlanta crew lowered the four antennas on N422EC. They found water in the connectors and no seal at the aft edge, and replaced all four antennas and cables. N422EC had five removals in the ten weeks before. It has had no write-up since.

- Cleaning or resealing in place does not last. N421EC was cleaned in January and has had three more removals. N424EC was resealed on 6 October and was written up in rain again on 25 October.

**Why I do not recommend the 4,000-hour removal.** The 27 units had 20 to 3,232 hours since installation when they came off, so a 4,000-hour limit would not have caught one of them. By mid-November 46 units would be due, at a cost of about \$257,000. They would need 46 shop slots when Sandhills can give us 40 from February to November for all part numbers. Over three years the fleet had five confirmed failures above 4,000 hours and two below, in nearly equal hours. At best the removal would prevent about one failure a year.

**Corrective action.** Replace the antennas and coax on the five aircraft not yet done, each at a two-night A-check: N434EC 11 March, N421EC 7 April, N424EC 13 April, N426EC 22 April and N428EC 22 May. The cost is \$8,736 each. N434EC has no write-ups yet, but the other five started 8 to 12 months after entering service and it reaches 8 months in April. We will inspect the N422EC seals on 10 February to confirm the repair is holding.

Until then, line crews should not change a transceiver on these aircraft for a wet-weather flag unless the fault moves when the units are swapped. The write-ups include false heights and loss of GPWS and autoland, so I would go earlier if Planning can. N421EC and N424EC are in for two nights on 22 and 31 January, if the work can be treated as fixing a known defect ahead of the 1 February rule.

##### 2.2 Weather radar: two units going round the fleet

Two serial numbers, WX1398 and WX8491, made 6 of the 12 removals. Each came off three times this year on a different aircraft each time, after 112 to 342 hours. All five shop reports so far say no fault found, so the units went back to stores and out again. Without them the rate is 0.080, below the level.

**Corrective action.** WX8491 is at Sandhills now and should stay there for overhaul. WX1398 was fitted to N430EC on 24 November. It should come off at the A7 check on 7 February and be overhauled at the flat price of \$7,900. If either unit is removed again within 1,000 hours with no fault found, we should retire it.

##### 2.3 VHF transceiver: the repair does not last

We moved repairs to Tri-Rivers in September 2025. The average invoice for a confirmed failure fell from about \$4,700 to \$2,600, as expected. But Tri-Rivers fits an overhauled power amplifier module where Cordell fitted a new one, and the overhauled modules fail early.

- Tri-Rivers has made 16 of these repairs. Thirteen of the units have gone back into service and 11 have already come off again, after 46 to 710 hours. The shop has confirmed the amplifier failed again on nine. Two are waiting for reports.

- Those 11 repeats are more than half of the year's 19 removals. Without them the rate is 0.045. They cost about \$103,000, far more than the cheaper invoices saved.

- All 11 failed inside the warranty of 1,000 hours or 12 months. We paid \$23,507 for nine of them and can claim it back.

- The two units Cordell repaired with new modules are still flying at 3,819 and 2,707 hours.

**Corrective action.** Claim the \$23,507 and refuse charges on the two open units. Require new manufacturer modules from Tri-Rivers, or move the work back to Cordell. Three of the four serviceable spares have overhauled modules, so rework those first.

#### 3. Display units: the largest avoidable cost next year

The display unit rate is below its alert level, so the program has not flagged it. But 17 of this year's 22 removals were worn-out backlights on the older 4088-101, against 8 last year and 5 the year before. Each one costs about \$20,800 for the repair, the line change and the delay. A planned renewal costs \$4,490.

Figure 3. Backlight failures rise with hours, 4088-101

(picture: Bar chart of backlight failure rate by hours since renewal, zero below 6,000 hours and rising to about 0.09)

No backlight has failed below 6,000 hours in three years. After that the rate climbs steadily. This is the wear-out pattern that justifies a scheduled removal, and it is the pattern the radio altimeter does not show.

**Proposal (RPM 7.7)**

- **Interval:** 10,000 hours. The cost per hour is lowest between 9,000 and 11,000 hours, at about half the cost of running to failure.

- **Measured from:** the last backlight renewal, or new. Not from installation. Sandhills returns a unit with its old backlight if the light is still in limits, so five units on the list went through the shop and came back unrenewed.

- **Units already past it:** 45 today, leaving out the two leased aircraft. They come in oldest first, four a month, and stay on condition until their slot. About 28 will still be past 10,000 hours at the end of 2027 and 7 at the end of 2028.

- **First-year list:** 36 removals (Appendix A). It includes all 29 units now past 12,000 hours. It fits four shop units a month, two changes a check, Atlanta only, and 1 February to 14 November.

- **Shop visits for other faults:** have Sandhills renew the backlight on any 4088-101 past 8,000 hours while it is there.

**It does not pay for itself in 2027.** I expect the list to prevent about 5 of 19 failures next year, worth about \$110,000, against \$169,300 spent. By the end of 2028 the same work should have prevented about 15, worth \$316,000. If we do nothing, expect about 19 backlight failures and \$390,000 in 2027.

The newer 4088-201 has no backlight to renew and cannot be fitted in place of a 4088-101. N402EC and N405EC are left off the list because they go back to the lessor in April and June.

#### 4. Task interval requests

RPM 7.8 asks for 95 percent confidence that no more than 2 percent of checks produce a significant finding. I read every card with a remark and counted only functional failures, or conditions that would have led to one before the next check. Passing the test is necessary, but it does not override a regulation or what the tech log shows between checks.

Table 2. Recommendation on each request

[TABLE]

#### 5. Alert levels for 2027

The formula takes the last eight quarters, so a bad year raises the next level. For the three components in alert, the calculated level is now higher than the rate that put them in alert. If the same faults came back next year, the program would stay silent. I recommend keeping the 2026 levels for those three.

Table 3. Removals per 1,000 unit hours

| **Component**              | **2026 level** | **2026 rate** | **2027 calculated** | **2027 proposed** | **Basis**                                       |
|----------------------------|----------------|---------------|---------------------|-------------------|-------------------------------------------------|
| Radio altimeter (LRRA)     | 0.123          | 0.227         | 0.273               | **0.123**         | Keep 2026. Greensboro aircraft alone give 0.091 |
| Weather radar              | 0.122          | 0.160         | 0.214               | **0.122**         | Keep 2026. Without the two units, 0.120         |
| VHF transceiver            | 0.089          | 0.108         | 0.120               | **0.089**         | Keep 2026. Without the repeats, 0.071           |
| ADIRU                      | 0.066          | 0.053         | 0.070               | **0.070**         | Calculated                                      |
| ATC transponder            | 0.106          | 0.053         | 0.072               | **0.072**         | Calculated                                      |
| TCAS computer              | 0.087          | 0.053         | 0.103               | **0.103**         | Calculated                                      |
| Display unit               | 0.076          | 0.049         | 0.066               | **0.066**         | Calculated                                      |
| Flight control computer    | 0.067          | 0.040         | 0.064               | **0.064**         | Calculated                                      |
| Multi-mode receiver        | 0.069          | 0.040         | 0.061               | **0.061**         | Calculated                                      |
| Flight management computer | 0.092          | 0.027         | 0.047               | **0.047**         | Calculated                                      |

#### 6. What will cost us in 2027

Table 4. Cost of the four problems

| **Problem**                          | **2026 cost** | **2027 if nothing changes**  | **What we spend to fix it** |
|--------------------------------------|---------------|------------------------------|-----------------------------|
| Display unit backlights              | \$354,000     | \$390,000, about 19 failures | \$169,300                   |
| Radio altimeter on Gulfline aircraft | \$183,000     | \$170,000, about 25 removals | \$44,200                    |
| VHF repeat module failures           | \$103,000     | About the same               | Recover \$23,507            |
| Two radar units                      | \$36,000      | About the same               | \$16,400                    |
| Total                                | \$677,000     | About \$700,000              | \$229,900                   |

The four problems make up just over half of the \$1.25 million that unscheduled removals cost across all ten components. Costs use the 2027 Finance rates, the actual shop invoices and \$92 a delay minute.

Two smaller risks for next year:

- **VHF spares are thin.** Once the units with overhauled modules are set aside for rework, Atlanta has one serviceable spare.

- **The two leased aircraft** still carry five display units past 14,000 hours. Some may fail before redelivery. The lease return conditions should be checked before we spend on them.

#### 7. Actions

Owners and dates are proposed for the Board to confirm.

| **Action**                                                                                                                | **Owner** | **Due**           |
|---------------------------------------------------------------------------------------------------------------------------|-----------|-------------------|
| Send Sandhills the first three months of scheduled units by serial number. Hold WX8491 for overhaul.                      | E. Rios   | 18 Dec 2026       |
| Issue the line instruction on wet-weather radio altimeter flags.                                                          | J. Pierce | 22 Dec 2026       |
| Claim \$23,507 from Tri-Rivers. Refuse charges on CR-43360 and CR-43407.                                                  | E. Rios   | 15 Jan 2027       |
| Order five antenna and coax sets and load the five checks.                                                                | G. Nelson | 15 Jan 2027       |
| Enter the 2027 alert levels and correct the VHF quantity in RPM Appendix A.                                               | S. Owens  | 15 Jan 2027       |
| Get written agreement to new manufacturer modules, or return VHF repairs to Cordell. Rework V031368, V050020 and V066149. | E. Rios   | 29 Jan 2027       |
| Remind stations that the reason sets the removal code. Correct the 18 codes found in this review.                         | T. Mills  | 29 Jan 2027       |
| Find out whether Gulfline owes us anything for the antenna installation.                                                  | K. Weber  | 29 Jan 2027       |
| Publish AMP Rev 23 with the display unit task and the two approved intervals.                                             | S. Black  | 1 Feb 2027        |
| Inspect the N422EC antenna seals at the A14 check.                                                                        | J. Pierce | 10 Feb 2027       |
| Review how the static discharger check is done.                                                                           | S. Owens  | 26 Feb 2027       |
| Report radio altimeter results after the antenna work.                                                                    | K. Weber  | Sept 2027 meeting |

#### 8. Basis and assumptions

- Removals are classed by the stated reason, not the code (RPM 7.4). Units that failed a test at an A-check count as unscheduled. There were six this year.

- Backlight hours start from new, or from the last renewal in the Sandhills reports. Sandhills states there were none before December 2023.

- The 2027 list uses A-check plan rev 1 and the serial numbers installed on 30 November. If a listed unit fails first, its slot goes to the next unit on the reserve list in the workbook.

- Hours at removal assume each aircraft flies as it did in the last 12 months. Failure forecasts come from a wear-out curve fitted to 30 backlight failures. It gives 15 for 2026, when we had 17.

- An antenna set is treated as filling the check, so no component change is planned at the same visit.

- The tech log extract does not cover ATA 21. Maintenance Programs should check it for cooling filter defects before Rev 23 is issued.

- Nine units removed this year have no shop report yet. They count in the rates but not in MTBF.

#### Appendix A. 2027 scheduled work

Table A1. Scheduled removals, all at Atlanta

| **No.** | **Date 2027** | **Tail** | **A-check** | **Position**  | **Serial no. off** | **Backlight hours now** | **Estimated at removal** |
|---------|---------------|----------|-------------|---------------|--------------------|-------------------------|--------------------------|
| 1       | 7 Feb         | N430EC   | A7          | Weather radar | WX1398             |                         |                          |
| 2       | 2 Mar         | N408EC   | A24         | LWR CTR       | D1-6305            | 14,300                  | 14,930                   |
| 3       | 3 Mar         | N401EC   | A23         | CAPT OUTBD    | D1-2353            | 17,157                  | 17,790                   |
| 4       | 3 Mar         | N401EC   | A23         | F/O OUTBD     | D1-4718            | 17,157                  | 17,790                   |
| 5       | 30 Mar        | N406EC   | A20         | CAPT OUTBD    | D1-9760            | 14,053                  | 14,780                   |
| 6       | 10 Apr        | N404EC   | A19         | CAPT INBD     | D1-5704            | 14,033                  | 14,850                   |
| 7       | 10 Apr        | N404EC   | A19         | CAPT OUTBD    | D1-6203            | 14,033                  | 14,850                   |
| 8       | 14 Apr        | N413EC   | A21         | CAPT OUTBD    | D1-5254            | 13,189                  | 14,200                   |
| 9       | 14 Apr        | N413EC   | A21         | F/O INBD      | D1-2410            | 13,189                  | 14,200                   |
| 10      | 20 May        | N408EC   | A25         | CAPT OUTBD    | D1-9305            | 14,300                  | 15,470                   |
| 11      | 20 May        | N408EC   | A25         | F/O OUTBD     | D1-7489            | 14,300                  | 15,470                   |
| 12      | 20 May        | N410EC   | A23         | CAPT OUTBD    | D1-4087            | 13,300                  | 14,440                   |
| 13      | 27 May        | N407EC   | A18         | CAPT INBD     | D1-5352            | 14,290                  | 15,410                   |
| 14      | 2 Jun         | N412EC   | A23         | CAPT OUTBD    | D1-2957            | 12,085                  | 13,290                   |
| 15      | 7 Jun         | N418EC   | A24         | LWR CTR       | D1-9930            | 14,043                  | 15,320                   |
| 16      | 8 Jun         | N406EC   | A21         | UPR CTR       | D1-9916            | 14,053                  | 15,210                   |
| 17      | 16 Jun        | N421EC   | A17         | CAPT INBD     | D1-7710            | 14,596                  | 15,940                   |
| 18      | 26 Jul        | N414EC   | A21         | CAPT OUTBD    | D1-7616            | 10,783                  | 12,130                   |
| 19      | 26 Jul        | N414EC   | A21         | LWR CTR       | D1-1878            | 10,783                  | 12,130                   |
| 20      | 28 Jul        | N410EC   | A24         | CAPT INBD     | D1-9116            | 13,300                  | 14,900                   |
| 21      | 28 Jul        | N410EC   | A24         | F/O OUTBD     | D1-7157            | 13,300                  | 14,900                   |
| 22      | 5 Aug         | N407EC   | A19         | LWR CTR       | D1-2985            | 12,931                  | 14,490                   |
| 23      | 11 Aug        | N412EC   | A24         | F/O OUTBD     | D1-5584            | 12,085                  | 13,750                   |
| 24      | 11 Aug        | N412EC   | A24         | UPR CTR       | D1-1859            | 12,085                  | 13,750                   |
| 25      | 21 Aug        | N406EC   | A22         | CAPT INBD     | D1-8435            | 14,053                  | 15,660                   |
| 26      | 3 Sep         | N413EC   | A23         | F/O OUTBD     | D1-2599            | 10,788                  | 12,870                   |
| 27      | 3 Sep         | N413EC   | A23         | CAPT INBD     | D1-8365            | 10,746                  | 12,830                   |
| 28      | 11 Sep        | N404EC   | A21         | F/O INBD      | D1-8899            | 14,033                  | 15,810                   |
| 29      | 11 Sep        | N404EC   | A21         | F/O OUTBD     | D1-2076            | 14,033                  | 15,810                   |
| 30      | 20 Oct        | N407EC   | A20         | UPR CTR       | D1-7391            | 12,931                  | 14,970                   |
| 31      | 20 Oct        | N407EC   | A20         | F/O INBD      | D1-1339            | 12,821                  | 14,860                   |
| 32      | 24 Oct        | N412EC   | A25         | F/O INBD      | D1-6860            | 12,085                  | 14,230                   |
| 33      | 24 Oct        | N412EC   | A25         | LWR CTR       | D1-5166            | 12,085                  | 14,230                   |
| 34      | 6 Nov         | N406EC   | A23         | F/O OUTBD     | D1-1223            | 14,053                  | 16,130                   |
| 35      | 8 Nov         | N417EC   | A23         | CAPT OUTBD    | D1-6180            | 9,870                   | 12,250                   |
| 36      | 12 Nov        | N411EC   | A20         | CAPT OUTBD    | D1-9151            | 11,325                  | 13,530                   |
| 37      | 12 Nov        | N411EC   | A20         | LWR CTR       | D1-5943            | 11,325                  | 13,530                   |

All display units are P/N 4088-101. Shading separates the months. Every month has four units except February, which has one aircraft removal and two spares sent from stores: D1-5154 and D1-5056. Fit only spares with a renewed backlight. The workbook has hangar, ground time, the capacity check and the reserve list.

Table A2. Radio altimeter antenna and coax replacement, two-night checks

| **Date 2027** | **Tail** | **A-check** | **2026 removals** | **Condition**                                          |
|---------------|----------|-------------|-------------------|--------------------------------------------------------|
| 11 Mar        | N434EC   | A3          | 0                 | No write-ups yet, same converter                       |
| 7 Apr         | N421EC   | A16         | 5                 | Connector corrosion cleaned in January, fault returned |
| 13 Apr        | N424EC   | A13         | 6                 | Resealed in October, fault returned                    |
| 22 Apr        | N426EC   | A12         | 7                 | Both systems affected, not yet inspected               |
| 22 May        | N428EC   | A10         | 4                 | Both systems affected, not yet inspected               |

## Avionics\_Reliability\_2026\_Workbook.xlsx

[Open the file](output/Avionics_Reliability_2026_Workbook.xlsx) · Excel workbook, 119 KB

**Sheet: Read me**

| Avionics component reliability, year ended 30 November 2026: supporting workbook |   |
|---|---|
| Purpose | Working data behind the annual report to the Reliability Control Board, 17 December 2026. Method follows RPM Section 7 Rev 14. |
| Sheets |   |
| Components | All ten components: rate, level, status, MTBUR, MTBF, NFF. Three years. |
| Alert levels | 2026 and 2027 calculation, and the level proposed to the Board with the reason. |
| Tasks | Recommendation on each of the seven interval requests, with the RPM 7.8 test. |
| Task evidence | Every non-SAT check card and how it was judged. Static discharger write-ups from the tech log. |
| Removal list 2027 | Scheduled removals for Planning: tail, position, serial number, A-check, date. Includes the reserve list. |
| Capacity check | List tested against the shop slots and the limits Planning set for the checks. |
| Antenna campaign | LRRA antenna and coax replacement on the Gulfline aircraft, by A-check. |
| LRRA | Removals by tail and converter, and the test of the 4,000 hour proposal. |
| VHF and radar | Life of each Tri-Rivers module repair, warranty claim list, and the history of the two radar units. |
| DU wear-out | Backlight failure rate against hours and the cost of each interval. |
| DU backlight hours | Hours since last backlight renewal for every installed and spare 4088-101. |
| Costs | 2026 cost of the four problems and the cost of the 2027 actions. |
| Quarterly | Unit hours, removals and rates for twelve quarters. |
| Flight hours | Flight hours by tail and month, third VHF active dates. |
| Removals | All 279 removals, classed by stated reason, with shop outcome and tech log delay. |
| Yellow cells | Inputs. Change them and the rest recalculates. |
| Corrections to the source data |   |
| ADIRU codes | 11 ADIRU removals in 2026 are coded U but were not for a malfunction: 8 for SB 34-1187 and 3 robberies. Taken out. As coded, the ADIRU would show 0.127 and a false alert. |
| Failed at check | 7 removals coded S were made because the unit failed a test at an A-check. RPM 7.4 counts these as unscheduled. Put in (6 in 2026, 1 in 2025). |
| VHF quantity | Unit hours use two transceivers per aircraft, and three only from the date the third was active on that tail. 15 of 32 aircraft have three. Using three on every aircraft, as RPM Appendix A now reads, gives 0.084 and hides the alert. The method here reproduces the 0.089 the Board adopted last … |
| Assumptions |   |
| Confirmed, NFF, induced | Read from the shop finding text. Transit and handling damage is induced. No shop report yet is pending and is not in MTBF. |
| Backlight hours | TSN, less TSN at the last backlight renewal in the Sandhills reports. Sandhills states there were no renewals before 1 December 2023. A unit returned with the backlight "not disturbed" keeps its old hours. |
| Hours at removal in 2027 | Hours at 30 November 2026 plus the tail's last-12-month average daily hours to the check date. |
| Costs | 2027 rates from Finance applied to 2026 events: \$1,650 unplanned, \$640 planned, \$92 a delay minute. Delay minutes matched to the removal tag. Pending invoices are not included. |
| Leased aircraft | N402EC and N405EC are left off the display unit list. They go back on 30 April and 30 June 2027. Lease return conditions were not in the folder. |
| A-check dates | Rev 1 of the plan used as issued. |
| Antenna sets | Price and man-hours as quoted by Planning. Counted as filling the check, so no component change is planned at the same visit. |
| Transponder and CMR tasks | 14 CFR 91.413 (24 calendar month transponder test) and the one-star CMR rule are cited from general regulatory knowledge. The rule text and the CMR document were not in the folder. |

**Sheet: Components**

| Ten controlled components against alert, reporting years 2024 to 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate is unscheduled removals per 1,000 unit hours. Alert is the 2026 rate above the 2026 level (RPM 7.5). MTBF uses confirmed failures only; pending units are shown apart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Component | ATA | Unit hours 2024 | Unit hours 2025 | Unit hours 2026 | Unsch. 2024 | Unsch. 2025 | Unsch. 2026 | Rate 2024 | Rate 2025 | Rate 2026 | 2026 alert level | Status | MTBUR 2026 (h) | MTBF 2026 (h) | Confirmed 2026 |
| Low range radio altimeter R/T | 34-33 | 104318 | 131281 | 150087 | 4 | 12 | 34 | 0.0383 | 0.0914 | 0.2265 | 0.123 | IN ALERT | 4414.32 | 50028.9 | 3 |
| Weather radar R/T | 34-41 | 52159 | 65640.7 | 75043.4 | 2 | 7 | 12 | 0.0383 | 0.1066 | 0.1599 | 0.122 | IN ALERT | 6253.62 | 18760.8 | 4 |
| VHF comm transceiver | 23-21 | 105121 | 139915 | 175966 | 8 | 8 | 19 | 0.0761 | 0.0572 | 0.108 | 0.089 | IN ALERT | 9261.34 | 13535.8 | 13 |
| Air data inertial reference unit | 34-21 | 104318 | 131281 | 150087 | 6 | 3 | 8 | 0.0575 | 0.0229 | 0.0533 | 0.066 | Below | 18760.8 | 21441 | 7 |
| ATC transponder | 34-52 | 104318 | 131281 | 150087 | 9 | 3 | 8 | 0.0863 | 0.0229 | 0.0533 | 0.106 | Below | 18760.8 | 30017.4 | 5 |
| TCAS computer | 34-45 | 52159 | 65640.7 | 75043.4 | 0 | 5 | 4 | 0 | 0.0762 | 0.0533 | 0.087 | Below | 18760.8 | No confirmed failure | 0 |
| Display unit | 31-62 | 312954 | 393844 | 450260 | 11 | 21 | 22 | 0.0351 | 0.0533 | 0.0489 | 0.076 | Below | 20466.4 | 23697.9 | 19 |
| Flight control computer | 22-11 | 104318 | 131281 | 150087 | 4 | 3 | 6 | 0.0383 | 0.0229 | 0.04 | 0.067 | Below | 25014.5 | 37521.7 | 4 |
| Multi-mode receiver | 34-31 | 104318 | 131281 | 150087 | 4 | 7 | 6 | 0.0383 | 0.0533 | 0.04 | 0.069 | Below | 25014.5 | 75043.4 | 2 |
| Flight management computer | 34-61 | 104318 | 131281 | 150087 | 8 | 3 | 4 | 0.0767 | 0.0229 | 0.0267 | 0.092 | Below | 37521.7 | 50028.9 | 3 |
| All ten |   | 1,148,301.20 | 1,452,729.10 | 1,676,833.50 | 56 | 72 | 123 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Alert levels**

| Alert levels: mean of eight quarterly rates plus one sample standard deviation (RPM 7.5) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026 levels use the eight quarters to November 2025 and match the adopted values. 2027 levels use the eight quarters to November 2026. |   |   |   |   |   |   |   |   |   |   |
| Component | Mean, 8 qtrs to NOV 2025 | Std dev | 2026 level, recalculated | 2026 level, adopted | Mean, 8 qtrs to NOV 2026 | Std dev | 2027 level, calculated | 2026 rate | 2027 level, proposed | Reason |
| Low range radio altimeter R/T | 0.0637 | 0.059 | 0.1227 | 0.123 | 0.1599 | 0.1131 | 0.273 | 0.2265 | 0.123 | Hold the 2026 level. The calculated level is above this year's alert rate, so the same antenna fault next year would not raise an alert. Greensboro aircraft alone calculate to 0.091. |
| Weather radar R/T | 0.0727 | 0.0497 | 0.1224 | 0.122 | 0.1351 | 0.0792 | 0.2142 | 0.1599 | 0.122 | Hold the 2026 level. Two repeat units made half the removals. Without them the calculation gives 0.120. |
| VHF comm transceiver | 0.0655 | 0.023 | 0.0885 | 0.089 | 0.0808 | 0.0397 | 0.1205 | 0.108 | 0.089 | Hold the 2026 level. 11 of 19 removals were repeat failures of one repair. Without them the calculation gives 0.071. |
| Air data inertial reference unit | 0.04 | 0.0258 | 0.0658 | 0.066 | 0.0378 | 0.0319 | 0.0697 | 0.0533 | 0.07 | Adopt the calculated level. |
| ATC transponder | 0.053 | 0.0532 | 0.1062 | 0.106 | 0.0391 | 0.033 | 0.072 | 0.0533 | 0.072 | Adopt the calculated level. |
| TCAS computer | 0.0388 | 0.0478 | 0.0867 | 0.087 | 0.0645 | 0.038 | 0.1025 | 0.0533 | 0.103 | Adopt the calculated level. |
| Display unit | 0.0443 | 0.0317 | 0.076 | 0.076 | 0.0505 | 0.0157 | 0.0662 | 0.0489 | 0.066 | Adopt the calculated level. |
| Flight control computer | 0.0308 | 0.0364 | 0.0673 | 0.067 | 0.0321 | 0.0323 | 0.0645 | 0.04 | 0.064 | Adopt the calculated level. |
| Multi-mode receiver | 0.0461 | 0.0231 | 0.0692 | 0.069 | 0.0464 | 0.015 | 0.0614 | 0.04 | 0.061 | Adopt the calculated level. |
| Flight management computer | 0.0501 | 0.0417 | 0.0918 | 0.092 | 0.0242 | 0.0229 | 0.0472 | 0.0267 | 0.047 | Adopt the calculated level. |

**Sheet: Tasks**

| AMP task interval requests: recommendation to the Board |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test (RPM 7.8): one-sided 95% exact binomial upper limit on significant findings must be 2.0% or less at the present interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Passing the test is necessary. It does not override a certification or regulatory limit, or in-service evidence that the task is already too far apart. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Task | Description | Source | Present interval | Requested | Checks on file | Non-SAT cards | Significant findings | Upper limit, 95% | Passes test | In-service write-ups, 3 yr | Recommendation | Reason | Condition or what would change it |
| 21-27-010 | E/E cooling supply filter - clean or replace, measure airflow | MRB | 1A | 2A | 390 | 22 | 2 | 0.0161 | Yes | not reviewed | APPROVE | Two blocked filters with airflow below minimum count as significant (N419EC 13 Sep 2025, N424EC 23 Nov 2025). The other 20 cards are dust, clamps and reversed filters. 2 in 390 still passes. "Every visit comes up clean" is not what the cards say. | Return to 1A if two more blocked-filter findings are made: 4 in 390 would fail the test. ATA 21 write-ups are not in our tech log extract; Planning to check them before Rev 23 is issued. |
| 22-CMR-02 | Functional check, stabilizer trim cutout and autopilot disconnect relays | CMR\* | 2A | 3A | 190 | 0 | 0 | 0.0156 | Yes |   | DECLINE | The result passes, but this is a one-star certification maintenance requirement. The interval comes from the type certification safety analysis and our reliability program has no authority to lengthen it. | Only a change approved by the FAA certification office, through the aircraft manufacturer, would allow it. |
| 23-61-020 | Static discharger inspection and resistance check | MRB | 2A | 4A | 190 | 0 | 0 | 0.0156 | Yes | 14 | DECLINE | No findings in 190 checks, but the tech log has 14 static discharger defects between checks in three years. 11 of them affected VHF reception. Two were found within two days of a check signed SAT. The checks are not catching the failures at 2A, so 4A would leave them longer. | Quality to review how the check is done. Ask again after 12 months if line write-ups stop. |
| 23-71-015 | Cockpit voice recorder, audio channel functional check | MRB | 4A | 8A | 92 | 0 | 0 | 0.032 | No |   | HOLD | No findings, but 92 checks are too few to show 2% with 95% confidence. The upper limit is 3.2%. | 149 checks on file with no significant finding. That is 57 more, in the second half of 2028 at 34 checks a year. With one finding, 236 checks are needed. |
| 34-33-050 | LRRA antenna, connector and coax detailed inspection | MRB | 24 MO | 48 MO | 35 | 2 | 2 | 0.1692 | No | see LRRA | DECLINE | Two significant findings in 35 checks, both on Gulfline aircraft: corrosion at a connector (N421EC) and missing sealant with moisture (N424EC). This is the inspection that finds the radio altimeter fault. | Ask again when the five remaining antenna sets are replaced and 149 checks are on file with none significant. At present check rates that is many years away. |
| 34-41-030 | Weather radar waveguide and radome bonding inspection | MRB | 2A | 4A | 190 | 10 | 0 | 0.0156 | Yes | none found | APPROVE | Ten cards, all minor: grommets, paint, placards, one loose screw in six with no leakage, surface corrosion within limits. None is a functional failure or would have become one before the next check. No waveguide or bonding fault in the tech log. | Return to 2A on any finding of leakage or bonding out of limits. |
| 34-52-040 | ATC transponder test - RF peak power, frequency, sensitivity, reply delay, Mode S/ADS-B parameters (ramp test set) | MRB | 24 MO | 36 MO | 35 | 0 | 0 | 0.082 | No |   | DECLINE | 14 CFR 91.413 requires this transponder test every 24 calendar months. The Board cannot extend it. The data would not support it either: 35 checks give an upper limit of 8.2%. | None. Keep at 24 months. |
| Checks needed to pass the test, by number of significant findings |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Findings | Checks needed | Upper limit |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 149 | 0.0199 |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 236 | 0.0199 |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 313 | 0.02 |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 386 | 0.02 |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 456 | 0.02 |   |   |   |   |   |   |   |   |   |   |   |
| Man-hours returned by the two approvals: filter task 0.8 mh at every second A-check. 153 A-checks were done in the 2026 reporting year, so about 61 mh a year. No man-hour figure was given for 34-41-030. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Task evidence**

| Check cards with a remark, and static discharger write-ups |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Significant means a functional failure, or a condition that would have led to one before the next check (RPM 7.8). |   |   |   |   |   |   |
| Date | Tail | Visit | Work order | Task | Remark on card | Significant? |
| 2024-04-29 | N417EC | A6 | WO061164 | 21-27-010 | Filter reversed fit, refitted | No |
| 2024-05-14 | N416EC | A10 | WO061183 | 21-27-010 | Filter reversed fit, refitted | No |
| 2024-06-17 | N405EC | A9 | WO061213 | 21-27-010 | Light dust, cleaned | No |
| 2024-07-30 | N419EC | A10 | WO061259 | 21-27-010 | Filter reversed fit, refitted | No |
| 2024-10-12 | N414EC | A8 | WO061320 | 21-27-010 | Clamp loose, tightened | No |
| 2024-10-25 | N418EC | A11 | WO061332 | 21-27-010 | Light dust, cleaned | No |
| 2025-03-05 | N410EC | A12 | WO061487 | 21-27-010 | Light dust, cleaned | No |
| 2025-04-22 | N422EC | A5 | WO061543 | 21-27-010 | Clamp loose, tightened | No |
| 2025-05-17 | N410EC | A13 | WO061567 | 21-27-010 | Clamp loose, tightened | No |
| 2025-08-17 | N423EC | A5 | WO061683 | 21-27-010 | Filter reversed fit, refitted | No |
| 2025-09-13 | N419EC | A16 | WO061712 | 21-27-010 | Filter 80% blocked, airflow below minimum. Replaced filter, airflow restored | Yes |
| 2025-10-07 | N408EC | A17 | WO061735 | 21-27-010 | Clamp loose, tightened | No |
| 2025-11-23 | N424EC | A6 | WO061798 | 21-27-010 | Filter 80% blocked, airflow below minimum. Replaced filter, airflow restored | Yes |
| 2026-01-28 | N430EC | A2 | WO061891 | 21-27-010 | Filter reversed fit, refitted | No |
| 2026-02-23 | N408EC | A19 | WO061928 | 21-27-010 | Clamp loose, tightened | No |
| 2026-02-23 | N413EC | A15 | WO061930 | 21-27-010 | Light dust, cleaned | No |
| 2026-04-16 | N402EC | A16 | WO061982 | 21-27-010 | Clamp loose, tightened | No |
| 2026-06-23 | N419EC | A20 | WO062065 | 21-27-010 | Clamp loose, tightened | No |
| 2026-07-20 | N428EC | A6 | WO062115 | 21-27-010 | Filter reversed fit, refitted | No |
| 2026-10-11 | N414EC | A17 | WO062239 | 21-27-010 | Filter reversed fit, refitted | No |
| 2026-11-03 | N406EC | A18 | WO062251 | 21-27-010 | Light dust, cleaned | No |
| 2026-11-25 | N422EC | A13 | WO062301 | 21-27-010 | Light dust, cleaned | No |
| 2026-01-27 | N421EC | C-check | WO061886 | 34-33-050 | Green corrosion at no. 1 RX antenna connector, cleaned and refitted. Sys 1 test good | Yes |
| 2026-10-06 | N424EC | C-check | WO062224 | 34-33-050 | Sealant missing aft edge both RX antennas, moisture at connectors. Dried and resealed in place. Test good | Yes |
| 2024-03-13 | N403EC | A8 | WO061122 | 34-41-030 | Radome bonding strap placard missing, replaced | No |
| 2024-05-04 | N412EC | A8 | WO061171 | 34-41-030 | Waveguide support grommet worn, replaced on condition | No |
| 2024-07-19 | N409EC | A8 | WO061248 | 34-41-030 | Waveguide clamp screw loose one of six, tightened, no leakage | No |
| 2025-01-04 | N407EC | A8 | WO061428 | 34-41-030 | Minor paint chip radome, touched up | No |
| 2025-01-14 | N402EC | A10 | WO061451 | 34-41-030 | Waveguide support grommet worn, replaced on condition | No |
| 2025-05-24 | N426EC | A2 | WO061587 | 34-41-030 | Minor paint chip radome, touched up | No |
| 2026-04-16 | N402EC | A16 | WO061982 | 34-41-030 | Bonding jumper surface corrosion, cleaned, 1.1 mohm within limits | No |
| 2026-07-01 | N407EC | A14 | WO062073 | 34-41-030 | Radome bonding strap placard missing, replaced | No |
| 2026-08-01 | N414EC | A16 | WO062134 | 34-41-030 | Minor paint chip radome, touched up | No |
| 2026-08-30 | N423EC | A10 | WO062168 | 34-41-030 | Waveguide clamp screw loose one of six, tightened, no leakage | No |
| Static discharger write-ups in the tech log (ATA 23-61). Last check is the last 23-61-020 card before the write-up. |   |   |   |   |   |   |
| Date | Tail | Station | Last check | Days since check | Defect | Delay min |
| 2024-03-06 | N403EC | ATL | none in file |   | St Elmo fire and loss of VHF 1 in precip, wick bases burnt R/H wing | 44 |
| 2024-03-25 | N410EC | RFD | 2023-12-28 | 88 | VHF 2 unusable in snow, wicks found high resistance | 0 |
| 2024-04-14 | N402EC | ATL | 2024-03-23 | 22 | VHF noise in cloud, 3 trailing edge wicks found broken | 0 |
| 2024-06-04 | N405EC | MEM | 2024-04-09 | 56 | Static wick missing elevator tip | 40 |
| 2024-07-29 | N401EC | SDF | 2024-07-27 | 2 | Walkaround: 2 static wicks missing L/H aileron | 0 |
| 2024-08-29 | N413EC | MIA | 2024-07-05 | 55 | VHF 2 unusable in snow, wicks found high resistance | 0 |
| 2025-03-22 | N416EC | SEA | 2024-10-24 | 149 | Static wick missing elevator tip | 41 |
| 2025-04-07 | N418EC | ATL | 2024-12-31 | 97 | VHF noise in cloud, 3 trailing edge wicks found broken | 47 |
| 2025-05-14 | N416EC | ATL | 2025-03-29 | 46 | 4 wicks eroded to base, HF/VHF hiss in cloud | 0 |
| 2026-03-10 | N431EC | IAH | none in file |   | VHF 2 unusable in snow, wicks found high resistance | 0 |
| 2026-04-06 | N412EC | ONT | 2025-12-19 | 108 | VHF 2 unusable in snow, wicks found high resistance | 0 |
| 2026-05-04 | N427EC | ATL | 2025-12-29 | 126 | VHF 2 unusable in snow, wicks found high resistance | 0 |
| 2026-05-30 | N404EC | SJU | 2026-03-16 | 75 | 4 wicks eroded to base, HF/VHF hiss in cloud | 0 |
| 2026-08-22 | N411EC | SEA | 2026-08-21 | 1 | 4 wicks eroded to base, HF/VHF hiss in cloud | 47 |

**Sheet: Removal list 2027**

| 2027 scheduled removal list for Planning |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All in Atlanta. Serial numbers as installed on 30 November 2026. If a listed unit fails first, its slot goes to the next reserve unit with a check that month. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Backlight hours at removal are estimated from each tail's last-12-month flying. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Removals from aircraft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tail | A-check | Date | Hangar | Ground time | Component | P/N | Position | S/N off | Backlight hours 30 NOV 26 | Hours at removal (est.) | Flat price USD | Work / note |
| 1 | N430EC | A7 | 2027-02-07 | ATL H2 | 1 night | Weather radar R/T | 930-4400-03 | 1 | WX1398 |   |   | 7900 | Overhaul and extended test. Repeat unit, see VHF and radar sheet. Do not refit as NFF. |
| 2 | N408EC | A24 | 2027-03-02 | ATL H3 | 2 nights | Display unit | 4088-101 | LWR CTR | D1-6305 | 14300 | 14930 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 3 | N401EC | A23 | 2027-03-03 | ATL H2 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-2353 | 17157 | 17790 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 4 | N401EC | A23 | 2027-03-03 | ATL H2 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-4718 | 17157 | 17790 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 5 | N406EC | A20 | 2027-03-30 | ATL H2 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-9760 | 14053 | 14780 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 6 | N404EC | A19 | 2027-04-10 | ATL H1 | 2 nights | Display unit | 4088-101 | CAPT INBD | D1-5704 | 14033 | 14850 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 7 | N404EC | A19 | 2027-04-10 | ATL H1 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-6203 | 14033 | 14850 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 8 | N413EC | A21 | 2027-04-14 | ATL H1 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-5254 | 13189 | 14200 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 9 | N413EC | A21 | 2027-04-14 | ATL H1 | 2 nights | Display unit | 4088-101 | F/O INBD | D1-2410 | 13189 | 14200 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 10 | N408EC | A25 | 2027-05-20 | ATL H2 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-9305 | 14300 | 15470 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 11 | N408EC | A25 | 2027-05-20 | ATL H2 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-7489 | 14300 | 15470 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 12 | N410EC | A23 | 2027-05-20 | ATL H1 | 1 night | Display unit | 4088-101 | CAPT OUTBD | D1-4087 | 13300 | 14440 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 13 | N407EC | A18 | 2027-05-27 | ATL H3 | 2 nights | Display unit | 4088-101 | CAPT INBD | D1-5352 | 14290 | 15410 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 14 | N412EC | A23 | 2027-06-02 | ATL H2 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-2957 | 12085 | 13290 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 15 | N418EC | A24 | 2027-06-07 | ATL H2 | 1 night | Display unit | 4088-101 | LWR CTR | D1-9930 | 14043 | 15320 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 16 | N406EC | A21 | 2027-06-08 | ATL H2 | 2 nights | Display unit | 4088-101 | UPR CTR | D1-9916 | 14053 | 15210 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 17 | N421EC | A17 | 2027-06-16 | ATL H3 | 1 night | Display unit | 4088-101 | CAPT INBD | D1-7710 | 14596 | 15940 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 18 | N414EC | A21 | 2027-07-26 | ATL H1 | 1 night | Display unit | 4088-101 | CAPT OUTBD | D1-7616 | 10783 | 12130 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 19 | N414EC | A21 | 2027-07-26 | ATL H1 | 1 night | Display unit | 4088-101 | LWR CTR | D1-1878 | 10783 | 12130 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 20 | N410EC | A24 | 2027-07-28 | ATL H1 | 1 night | Display unit | 4088-101 | CAPT INBD | D1-9116 | 13300 | 14900 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 21 | N410EC | A24 | 2027-07-28 | ATL H1 | 1 night | Display unit | 4088-101 | F/O OUTBD | D1-7157 | 13300 | 14900 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 22 | N407EC | A19 | 2027-08-05 | ATL H2 | 2 nights | Display unit | 4088-101 | LWR CTR | D1-2985 | 12931 | 14490 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 23 | N412EC | A24 | 2027-08-11 | ATL H1 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-5584 | 12085 | 13750 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 24 | N412EC | A24 | 2027-08-11 | ATL H1 | 2 nights | Display unit | 4088-101 | UPR CTR | D1-1859 | 12085 | 13750 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 25 | N406EC | A22 | 2027-08-21 | ATL H1 | 1 night | Display unit | 4088-101 | CAPT INBD | D1-8435 | 14053 | 15660 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 26 | N413EC | A23 | 2027-09-03 | ATL H2 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-2599 | 10788 | 12870 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 27 | N413EC | A23 | 2027-09-03 | ATL H2 | 2 nights | Display unit | 4088-101 | CAPT INBD | D1-8365 | 10746 | 12830 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 28 | N404EC | A21 | 2027-09-11 | ATL H1 | 2 nights | Display unit | 4088-101 | F/O INBD | D1-8899 | 14033 | 15810 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 29 | N404EC | A21 | 2027-09-11 | ATL H1 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-2076 | 14033 | 15810 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 30 | N407EC | A20 | 2027-10-20 | ATL H3 | 1 night | Display unit | 4088-101 | UPR CTR | D1-7391 | 12931 | 14970 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 31 | N407EC | A20 | 2027-10-20 | ATL H3 | 1 night | Display unit | 4088-101 | F/O INBD | D1-1339 | 12821 | 14860 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 32 | N412EC | A25 | 2027-10-24 | ATL H2 | 2 nights | Display unit | 4088-101 | F/O INBD | D1-6860 | 12085 | 14230 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 33 | N412EC | A25 | 2027-10-24 | ATL H2 | 2 nights | Display unit | 4088-101 | LWR CTR | D1-5166 | 12085 | 14230 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 34 | N406EC | A23 | 2027-11-06 | ATL H1 | 2 nights | Display unit | 4088-101 | F/O OUTBD | D1-1223 | 14053 | 16130 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 35 | N417EC | A23 | 2027-11-08 | ATL H3 | 1 night | Display unit | 4088-101 | CAPT OUTBD | D1-6180 | 9870 | 12250 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 36 | N411EC | A20 | 2027-11-12 | ATL H1 | 2 nights | Display unit | 4088-101 | CAPT OUTBD | D1-9151 | 11325 | 13530 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| 37 | N411EC | A20 | 2027-11-12 | ATL H1 | 2 nights | Display unit | 4088-101 | LWR CTR | D1-5943 | 11325 | 13530 | 3850 | Backlight renewal. Fit a spare with a renewed backlight. |
| B. Spares sent from Atlanta stores in unused February slots (no aircraft check needed) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Where |   | Month |   |   | Component | P/N |   | S/N | Backlight hours |   | Flat price USD | Work / note |
| 1 | Bin C-05 |   | 2027-02-01 |   |   | Display unit | 4088-101 |   | D1-5154 | 13977 |   | 3850 | Serviceable, but the backlight was never renewed. |
| 2 | Bin C-07 |   | 2027-02-01 |   |   | Display unit | 4088-101 |   | D1-5056 | 9760 |   | 3850 | Serviceable, but the backlight was never renewed. |
| C. Reserve list, in order of use. Past 10,000 hours now, no slot in 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tail |   |   |   |   | Component | P/N | Position | S/N | Backlight hours 30 NOV 26 |   |   | Checks from 1 February to 14 November 2027 |
| 1 | N411EC |   |   |   |   | Display unit | 4088-101 | CAPT INBD | D1-7043 | 11325 |   |   | A17 28 Mar, A18 12 Jun, A19 30 Aug, A20 12 Nov |
| 2 | N411EC |   |   |   |   | Display unit | 4088-101 | F/O OUTBD | D1-7816 | 11325 |   |   | A17 28 Mar, A18 12 Jun, A19 30 Aug, A20 12 Nov |
| 3 | N411EC |   |   |   |   | Display unit | 4088-101 | UPR CTR | D1-2687 | 11325 |   |   | A17 28 Mar, A18 12 Jun, A19 30 Aug, A20 12 Nov |
| 4 | N412EC |   |   |   |   | Display unit | 4088-101 | CAPT INBD | D1-6083 | 10933 |   |   | A22 23 Mar, A23 2 Jun, A24 11 Aug, A25 24 Oct |
| 5 | N414EC |   |   |   |   | Display unit | 4088-101 | F/O INBD | D1-9218 | 10783 |   |   | A19 6 Mar, A20 15 May, A21 26 Jul, A22 9 Oct |
| 6 | N414EC |   |   |   |   | Display unit | 4088-101 | F/O OUTBD | D1-5845 | 10783 |   |   | A19 6 Mar, A20 15 May, A21 26 Jul, A22 9 Oct |
| 7 | N414EC |   |   |   |   | Display unit | 4088-101 | UPR CTR | D1-7679 | 10783 |   |   | A19 6 Mar, A20 15 May, A21 26 Jul, A22 9 Oct |
| 8 | N415EC |   |   |   |   | Display unit | 4088-101 | CAPT OUTBD | D1-7784 | 10774 |   |   | A24 16 Apr, A25 30 Jun, A26 12 Sep |
| 9 | N415EC |   |   |   |   | Display unit | 4088-101 | F/O OUTBD | D1-6468 | 10774 |   |   | A24 16 Apr, A25 30 Jun, A26 12 Sep |
| 10 | N415EC |   |   |   |   | Display unit | 4088-101 | CAPT INBD | D1-6135 | 10618 |   |   | A24 16 Apr, A25 30 Jun, A26 12 Sep |
| D. First three months for Sandhills |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January: none. AMP Rev 23 is not effective until 1 February. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Capacity check**

| Removal list against shop and check limits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Shop limit: four scheduled units per month across all part numbers (Sandhills, 1 December 2026). Check limit: two component changes per visit; window 1 February to 14 November (Planning, 7 December 2026). |   |   |   |   |   |   |
| Month | Units off aircraft | Spares from stores | Total | Shop limit | Within limit | Note |
| 2027-01-01 | 0 | 0 | 0 | 4 | Yes | AMP Rev 23 not effective. |
| 2027-02-01 | 1 | 2 | 3 | 4 | Yes | The only tails in check are LED, low-hour or leaving the fleet, so no display unit is due. |
| 2027-03-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-04-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-05-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-06-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-07-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-08-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-09-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-10-01 | 4 | 0 | 4 | 4 | Yes |   |
| 2027-11-01 | 4 | 0 | 4 | 4 | Yes | Last usable date 14 November. |
| 2027-12-01 | 0 | 0 | 0 | 4 | Yes | Peak freeze, then no elective work to New Year. |
| Year | 37 | 2 | 39 |   |   |   |
| Tail | A-check | Date | Changes on list | Check limit | Within limit | In window and in Atlanta |
| N430EC | A7 | 2027-02-07 | 1 | 2 | Yes | Yes |
| N408EC | A24 | 2027-03-02 | 1 | 2 | Yes | Yes |
| N401EC | A23 | 2027-03-03 | 2 | 2 | Yes | Yes |
| N406EC | A20 | 2027-03-30 | 1 | 2 | Yes | Yes |
| N404EC | A19 | 2027-04-10 | 2 | 2 | Yes | Yes |
| N413EC | A21 | 2027-04-14 | 2 | 2 | Yes | Yes |
| N408EC | A25 | 2027-05-20 | 2 | 2 | Yes | Yes |
| N410EC | A23 | 2027-05-20 | 1 | 2 | Yes | Yes |
| N407EC | A18 | 2027-05-27 | 1 | 2 | Yes | Yes |
| N412EC | A23 | 2027-06-02 | 1 | 2 | Yes | Yes |
| N418EC | A24 | 2027-06-07 | 1 | 2 | Yes | Yes |
| N406EC | A21 | 2027-06-08 | 1 | 2 | Yes | Yes |
| N421EC | A17 | 2027-06-16 | 1 | 2 | Yes | Yes |
| N414EC | A21 | 2027-07-26 | 2 | 2 | Yes | Yes |
| N410EC | A24 | 2027-07-28 | 2 | 2 | Yes | Yes |
| N407EC | A19 | 2027-08-05 | 1 | 2 | Yes | Yes |
| N412EC | A24 | 2027-08-11 | 2 | 2 | Yes | Yes |
| N406EC | A22 | 2027-08-21 | 1 | 2 | Yes | Yes |
| N413EC | A23 | 2027-09-03 | 2 | 2 | Yes | Yes |
| N404EC | A21 | 2027-09-11 | 2 | 2 | Yes | Yes |
| N407EC | A20 | 2027-10-20 | 2 | 2 | Yes | Yes |
| N412EC | A25 | 2027-10-24 | 2 | 2 | Yes | Yes |
| N406EC | A23 | 2027-11-06 | 1 | 2 | Yes | Yes |
| N417EC | A23 | 2027-11-08 | 1 | 2 | Yes | Yes |
| N411EC | A20 | 2027-11-12 | 2 | 2 | Yes | Yes |

**Sheet: Antenna campaign**

| LRRA antenna and coax replacement, Gulfline-converted aircraft |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Four antennas and four cables per aircraft, aft edge sealed per SRM, as done on N422EC on 18 March 2026. Needs a two-night check. No component change at the same visit. |   |   |   |   |   |   |   |   |   |   |
| Tail | Entered service | A-check | Date | Ground time | LRRA removals 2025 | LRRA removals 2026 | Parts USD | Labor USD | Total USD | State of the aircraft |
| N434EC | 2026-08-01 | A3 | 2027-03-11 | 2 nights | 0 | 0 | 6800 | 1936 | 8736 | No write-ups yet. Same converter. The other five each started 8 to 12 months after entering service; this one reaches 8 months on 1 April. |
| N421EC | 2024-02-01 | A16 | 2027-04-07 | 2 nights | 3 | 5 | 6800 | 1936 | 8736 | Connector corrosion cleaned 27 January 2026. Three more R/T removals since, so cleaning did not cure it. |
| N424EC | 2024-10-01 | A13 | 2027-04-13 | 2 nights | 0 | 6 | 6800 | 1936 | 8736 | Sealant missing and moisture found 6 October 2026, dried and resealed in place. Wet-weather write-up again on 25 October. |
| N426EC | 2025-01-01 | A12 | 2027-04-22 | 2 nights | 4 | 7 | 6800 | 1936 | 8736 | Both systems affected. Antennas not yet inspected. |
| N428EC | 2025-05-01 | A10 | 2027-05-22 | 2 nights | 0 | 4 | 6800 | 1936 | 8736 | System 1 removals, system 2 write-ups. Antennas not yet inspected. |
| Total |   |   |   |   | 7 | 22 | 34000 | 9680 | 43680 |   |
| Before the first one: inspect the N422EC seals at A14, 10 February 2027 (6 mh, \$528), 11 months after the repair. |   |   |   |   |   |   |   |   |   |   |
| Earlier option: N421EC is in for two nights on 22 January and N424EC on 31 January. Planning's rule is nothing new before 1 February. If Planning will treat these two as rectification of a known defect, do them then. |   |   |   |   |   |   |   |   |   |   |

**Sheet: LRRA**

| Radio altimeter removals by tail and converter |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 2026 reporting year unless stated. Unit hours are two per aircraft. |   |   |   |   |   |   |   |   |   |
| Tail | Converter | 2024 | 2025 | 2026 | 2026 NFF | 2026 confirmed | Unit hours 2026 | Rate 2026 | Longest hours since install, 2026 |
| N421EC | Gulfline | 0 | 3 | 5 | 5 | 0 | 4943 | 1.0115 | 789 |
| N422EC | Gulfline | 0 | 1 | 5 | 5 | 0 | 4841.2 | 1.0328 | 1640 |
| N424EC | Gulfline | 0 | 0 | 6 | 6 | 0 | 5128 | 1.17 | 3232 |
| N426EC | Gulfline | 0 | 4 | 7 | 7 | 0 | 5225.8 | 1.3395 | 2936 |
| N428EC | Gulfline | 0 | 0 | 4 | 4 | 0 | 4898.8 | 0.8165 | 1920 |
| N434EC | Gulfline | 0 | 0 | 0 | 0 | 0 | 1763.2 | 0 |   |
| N401EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4993.6 | 0 |   |
| N402EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4762 | 0 |   |
| N404EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4564 | 0 |   |
| N405EC | Greensboro | 2 | 1 | 0 | 0 | 0 | 5240 | 0 |   |
| N406EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4435.8 | 0 |   |
| N407EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4588.8 | 0 |   |
| N408EC | Greensboro | 0 | 1 | 0 | 0 | 0 | 5014.6 | 0 |   |
| N410EC | Greensboro | 0 | 0 | 1 | 0 | 1 | 4879 | 0.205 | 12034 |
| N411EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4639.8 | 0 |   |
| N412EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4782.2 | 0 |   |
| N413EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 5493.4 | 0 |   |
| N414EC | Greensboro | 0 | 1 | 0 | 0 | 0 | 4127.6 | 0 |   |
| N415EC | Greensboro | 0 | 0 | 1 | 0 | 1 | 4823.8 | 0.2073 | 9146 |
| N416EC | Greensboro | 1 | 0 | 0 | 0 | 0 | 4500.6 | 0 |   |
| N417EC | Greensboro | 0 | 0 | 1 | 1 | 0 | 5058.6 | 0.1977 | 8321 |
| N418EC | Greensboro | 0 | 1 | 1 | 0 | 1 | 4941.2 | 0.2024 | 2530 |
| N419EC | Greensboro | 1 | 0 | 0 | 0 | 0 | 5138.4 | 0 |   |
| N420EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4878.8 | 0 |   |
| N423EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4753.2 | 0 |   |
| N425EC | Greensboro | 0 | 0 | 2 | 2 | 0 | 5274.2 | 0.3792 | 3580 |
| N427EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4825.2 | 0 |   |
| N429EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4876.6 | 0 |   |
| N430EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4678.2 | 0 |   |
| N431EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4865 | 0 |   |
| N432EC | Greensboro | 0 | 0 | 0 | 0 | 0 | 4134 | 0 |   |
| N433EC | Greensboro | 0 | 0 | 1 | 0 | 0 | 3018.2 | 0.3313 | 1387 |
| Gulfline |   | 0 | 8 | 27 | 27 | 0 | 26800 | 1.0075 |   |
| Greensboro |   | 4 | 4 | 7 | 3 | 3 | 123287 | 0.0568 |   |
| N403EC and N409EC left in 2025 and had no LRRA removals. |   |   |   |   |   |   |   |   |   |
| Test of the 4,000 hour proposal |   |   |   |   |   |   |   |   |   |
| Gulfline removals in 2026 that had reached 4,000 hours since install |   |   |   |   |   | 0 |   |   |   |
| Longest hours since install among the 27 Gulfline removals |   |   |   |   |   | 3232 |   |   |   |
| All 2026 removals past 4,000 hours |   |   |   |   |   | 3 |   |   |   |
| Confirmed failures in three years, under 4,000 hours (181,000 unit hours) |   |   |   |   |   | 2 |   |   |   |
| Confirmed failures in three years, over 4,000 hours (190,000 unit hours) |   |   |   |   |   | 5 |   |   |   |
| Units already past 4,000 hours, of 64 installed |   |   |   |   |   | 37 |   |   |   |
| of those, not on a leased aircraft |   |   |   |   |   | 35 |   |   |   |
| Units that would be past 4,000 hours by 14 November 2027, less leased aircraft |   |   |   |   |   | 46 |   |   |   |
| Cost of removing those 46 at \$4,950 plus \$640 |   |   |   |   |   | 257140 |   |   |   |
| Shop slots from February to November, all part numbers |   |   |   |   |   | 40 |   |   |   |
| N422EC after the antenna repair of 18 March 2026: no LRRA write-up and no removal to 30 November. It had five removals from 1 January to 7 March. |   |   |   |   |   |   |   |   |   |

**Sheet: VHF and radar**

| VHF module repairs at Tri-Rivers, and the two repeat radar units |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every transceiver repair by Tri-Rivers with an overhauled exchange A4 power amplifier module. Warranty is 1,000 flight hours or 12 months from release, on replaced parts and labor (Board minutes, 11 December 2025). |   |   |   |   |   |   |   |   |   |   |   |
| Repair tag | S/N | Released | Repair invoice USD | Next removal tag | Next removal | Tail | Hours in service | Days since release | Inside warranty | Repeat invoice to claim USD | State at 30 NOV 2026 |
| CR-42551 | V051660 | 2025-11-10 | 2619 | CR-42719 | 2025-12-25 | N427EC | 99 | 45 | Yes | 2883 | Power amplifier failed again |
| CR-42567 | V031368 | 2025-11-27 | 2361 | CR-43163 | 2026-07-16 | N429EC | 238 | 231 | Yes | 2680 | Power amplifier failed again |
| CR-42586 | V050020 | 2025-11-24 | 2679 | CR-42887 | 2026-03-15 | N413EC | 710 | 111 | Yes | 2526 | Power amplifier failed again |
| CR-42658 | V082017 | 2026-01-13 | 2420 | CR-43078 | 2026-06-04 | N429EC | 572 | 142 | Yes | 2768 | Power amplifier failed again |
| CR-42719 | V051660 | 2026-01-13 | 2883 | CR-43173 | 2026-07-29 | N402EC | 102 | 197 | Yes | 2891 | Power amplifier failed again |
| CR-42887 | V050020 | 2026-04-21 | 2526 | CR-43102 | 2026-06-11 | N429EC | 46 | 51 | Yes | 2385 | Power amplifier failed again |
| CR-43078 | V082017 | 2026-07-07 | 2768 | CR-43407 | 2026-11-14 | N432EC | 63 | 130 | Yes |   | At Tri-Rivers, no report yet. Do not accept a charge. |
| CR-43102 | V050020 | 2026-07-13 | 2385 |   |   |   | 0 |   |   |   | Atlanta stores, not yet flown |
| CR-43129 | V028057 | 2026-07-18 | 2664 | CR-43309 | 2026-10-03 | N402EC | 431 | 77 | Yes | 2454 | Power amplifier failed again |
| CR-43163 | V031368 | 2026-08-07 | 2680 | CR-43334 | 2026-10-13 | N426EC | 431 | 67 | Yes | 2536 | Power amplifier failed again |
| CR-43173 | V051660 | 2026-08-16 | 2891 | CR-43360 | 2026-10-20 | N414EC | 337 | 65 | Yes |   | At Tri-Rivers, no report yet. Do not accept a charge. |
| CR-43204 | V066149 | 2026-09-22 | 2698 | CR-43370 | 2026-10-21 | N426EC | 54 | 29 | Yes | 2384 | Power amplifier failed again |
| CR-43263 | V083829 | 2026-10-01 | 2813 |   |   | N402EC | 390 |   |   |   | In service, position 2 |
| CR-43309 | V028057 | 2026-11-11 | 2454 |   |   | N432EC | 126 |   |   |   | In service, position 1 |
| CR-43334 | V031368 | 2026-11-23 | 2536 |   |   |   | 0 |   |   |   | Atlanta stores, not yet flown |
| CR-43370 | V066149 | 2026-11-27 | 2384 |   |   |   | 0 |   |   |   | Atlanta stores, not yet flown |
| Total |   |   | 41761 |   |   |   |   |   | 11 | 23507 |   |
| For comparison, Cordell fitted a new OEM A4 module to V017170 (released 17 Feb 2024, now 3,819 hours on N428EC) and V038236 (released 10 Dec 2024, now 2,707 hours on N408EC). Neither has failed. |   |   |   |   |   |   |   |   |   |   |   |
| Radar units WX1398 and WX8491 |   |   |   |   |   |   |   |   |   |   |   |
| Removal tag | S/N | Date | Tail | Hours since install | Class | Shop outcome | Invoice USD | Delay min |   |   |   |
| CR-42342 | WX1398 | 2025-05-25 | N405EC | 3348 | Unscheduled | NFF | 1040 | 16 |   |   |   |
| CR-42469 | WX1398 | 2025-08-30 | N416EC | 310 | Unscheduled | NFF | 985 | 0 |   |   |   |
| CR-42784 | WX1398 | 2026-01-18 | N418EC | 308 | Unscheduled | NFF | 1120 | 47 |   |   |   |
| CR-42924 | WX1398 | 2026-03-23 | N417EC | 142 | Unscheduled | NFF | 1040 | 0 |   |   |   |
| CR-43094 | WX1398 | 2026-06-09 | N422EC | 112 | Unscheduled | NFF | 985 | 0 |   |   |   |
| CR-42348 | WX8491 | 2025-05-25 | N409EC | 2614 | Unscheduled | NFF | 1040 | 0 |   |   |   |
| CR-42542 | WX8491 | 2025-10-15 | N419EC | 112 | Unscheduled | NFF | 1040 | 0 |   |   |   |
| CR-42821 | WX8491 | 2026-02-11 | N401EC | 342 | Unscheduled | NFF | 1040 | 79 |   |   |   |
| CR-43002 | WX8491 | 2026-05-03 | N408EC | 317 | Unscheduled | NFF | 985 | 0 |   |   |   |
| CR-43401 | WX8491 | 2026-11-13 | N428EC | 190 | Unscheduled | Pending |   | 100 |   |   |   |
| WX1398 was fitted to N430EC on 24 November 2026 and is flying now. WX8491 is at Sandhills, no report yet. Each has come off five times on reported faults. No fault found on any of the nine shop reports in hand. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: DU wear-out**

| 4088-101 backlight: failure rate against hours and the best interval |   |   |   |
|---|---|---|---|
| Exposure counts hours flown from 1 December 2023 only. Three units on the two aircraft that left have no TSN on file and are not included. |   |   |   |
| Backlight hours | Unit hours flown | Backlight failures | Rate per 1,000 h |
| 0 to 6,000 | 392775 | 0 | 0 |
| 6,000 to 8,000 | 190318 | 4 | 0.021 |
| 8,000 to 10,000 | 185561 | 9 | 0.0485 |
| 10,000 to 12,000 | 128182 | 9 | 0.0702 |
| 12,000 to 14,000 | 65146 | 6 | 0.0921 |
| over 14,000 | 23663 | 2 | 0.0845 |
| Weibull fit, 30 failures, all other lives censored and left-truncated at 1 December 2023 |   |   |   |
| Shape | 3.85 | 90% range 3.1 to 4.9 (bootstrap). Above 1 means wear-out. |   |
| Scale (h) | 17100 | 90% range 15,700 to 19,100 |   |
| Check on the fit: it gives 15 failures for 2026 and 9 for 2025. Actual 17 and 8. |   |   |   |
| Cost per 1,000 unit hours by interval |   |   |   |
| Planned change USD | 4490 |   |   |
| Failure USD (2026 average) | 20800 |   |   |
| Interval (h) | Share failing before interval | Mean hours per cycle | Cost per 1,000 h |
| 6000 | 0.0176 | 5978.17 | 799.027 |
| 8000 | 0.0523 | 7912.75 | 675.18 |
| 9000 | 0.081 | 8846.84 | 656.89 |
| 10000 | 0.1191 | 9747.62 | 659.824 |
| 11000 | 0.1672 | 10605.4 | 680.49 |
| 12000 | 0.2257 | 11409.8 | 716.101 |
| 14000 | 0.3706 | 12819.1 | 821.77 |
| Run to failure |   | 15466.1 | 1344.88 |
| Forecast backlight failures, 22 aircraft staying in the fleet |   |   |   |
| To | No program | With the 2027 list | Avoided |
| 31 December 2027 | 18.7 | 13.4 | 5.3 |
| 31 December 2028, no further scheduled work | 40.3 | 25.1 | 15.2 |
| Phase-in |   |   |   |
| 4088-101 positions, leased aircraft excluded | 132 |   |   |
| At or past 10,000 hours on 30 November 2026 | 45 |   |   |
| On the 2027 list | 36 |   |   |
| Past 10,000 hours at end of 2027 with the list done, if none fails first | 39 |   |   |
| same, expected after failures are replaced | 28 |   |   |
| same at end of 2028, at 40 scheduled changes a year | 7 |   |   |
| Past 10,000 hours at end of 2027 with no program | 75 |   |   |

**Sheet: DU backlight hours**

| 4088-101 display units: hours since last backlight renewal at 30 November 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sorted by backlight hours. The 4088-201 (48 installed) has an LED array and no backlight job, so it is not listed. |   |   |   |   |   |   |   |   |   |   |
| Two low-light write-ups on N410EC UPR CTR followed a unit renewed in 2025, so hours alone set the order. Open low-light write-ups break ties within a tail. |   |   |   |   |   |   |   |   |   |   |
| Tail | Position | S/N | Installed | TSN | Hours since install | TSN at last renewal | Backlight hours | Tail FH, last 12 mo | 2027 plan | Low-light write-ups on this unit still open |
| N401EC | CAPT OUTBD | D1-2353 | 2019-09-12 | 17157 | 17157 | 0 | 17157 | 2496.8 | Scheduled | 20 Sep 2026 |
| N401EC | F/O OUTBD | D1-4718 | 2019-09-12 | 17157 | 17157 | 0 | 17157 | 2496.8 | Scheduled |   |
| N405EC | F/O INBD | D1-2996 | 2020-06-22 | 16238 | 16238 | 0 | 16238 | 2620 | Lease return | 31 Dec 2025 |
| N405EC | F/O OUTBD | D1-5839 | 2020-06-22 | 16238 | 16238 | 0 | 16238 | 2620 | Lease return |   |
| N402EC | CAPT INBD | D1-3634 | 2019-11-04 | 16209 | 16209 | 0 | 16209 | 2381 | Lease return |   |
| N402EC | CAPT OUTBD | D1-7350 | 2019-11-04 | 16209 | 16209 | 0 | 16209 | 2381 | Lease return |   |
| N421EC | CAPT INBD | D1-7710 | 2026-01-14 | 14596 | 2164 | 0 | 14596 | 2471.5 | Scheduled |   |
| N405EC | CAPT INBD | D1-2195 | 2025-09-05 | 14365 | 3282 | 0 | 14365 | 2620 | Lease return |   |
| N408EC | LWR CTR | D1-6305 | 2021-01-25 | 14300 | 14300 | 0 | 14300 | 2507.3 | Scheduled | 25 Oct 2025; 22 Jul 2026 |
| N408EC | F/O OUTBD | D1-7489 | 2021-01-25 | 14300 | 14300 | 0 | 14300 | 2507.3 | Scheduled |   |
| N408EC | CAPT OUTBD | D1-9305 | 2021-01-25 | 14300 | 14300 | 0 | 14300 | 2507.3 | Scheduled |   |
| N407EC | CAPT INBD | D1-5352 | 2026-04-03 | 14290 | 1530 | 0 | 14290 | 2294.4 | Scheduled |   |
| N406EC | CAPT OUTBD | D1-9760 | 2020-09-14 | 14053 | 14053 | 0 | 14053 | 2217.9 | Scheduled | 2 Oct 2025; 8 May 2026 |
| N406EC | UPR CTR | D1-9916 | 2020-09-14 | 14053 | 14053 | 0 | 14053 | 2217.9 | Scheduled | 15 Sep 2026 |
| N406EC | F/O OUTBD | D1-1223 | 2020-09-14 | 14053 | 14053 | 0 | 14053 | 2217.9 | Scheduled |   |
| N406EC | CAPT INBD | D1-8435 | 2020-09-14 | 14053 | 14053 | 0 | 14053 | 2217.9 | Scheduled |   |
| N418EC | LWR CTR | D1-9930 | 2026-03-12 | 14043 | 1791 | 0 | 14043 | 2470.6 | Scheduled |   |
| N404EC | F/O INBD | D1-8899 | 2020-05-06 | 14033 | 14033 | 0 | 14033 | 2282 | Scheduled |   |
| N404EC | CAPT OUTBD | D1-6203 | 2020-05-06 | 14033 | 14033 | 0 | 14033 | 2282 | Scheduled |   |
| N404EC | CAPT INBD | D1-5704 | 2020-05-06 | 14033 | 14033 | 0 | 14033 | 2282 | Scheduled | 14 Sep 2025 |
| N404EC | F/O OUTBD | D1-2076 | 2020-05-06 | 14033 | 14033 | 0 | 14033 | 2282 | Scheduled |   |
| N410EC | F/O OUTBD | D1-7157 | 2021-05-17 | 13300 | 13300 | 0 | 13300 | 2439.5 | Scheduled |   |
| N410EC | CAPT OUTBD | D1-4087 | 2021-05-17 | 13300 | 13300 | 0 | 13300 | 2439.5 | Scheduled | 25 Feb 2026; 17 Mar 2026; 7 Apr 2026 |
| N410EC | CAPT INBD | D1-9116 | 2021-05-17 | 13300 | 13300 | 0 | 13300 | 2439.5 | Scheduled | 9 Nov 2026 |
| N413EC | F/O INBD | D1-2410 | 2021-11-15 | 13189 | 13189 | 0 | 13189 | 2746.7 | Scheduled |   |
| N413EC | CAPT OUTBD | D1-5254 | 2021-11-15 | 13189 | 13189 | 0 | 13189 | 2746.7 | Scheduled |   |
| N407EC | LWR CTR | D1-2985 | 2020-11-09 | 12931 | 12931 | 0 | 12931 | 2294.4 | Scheduled |   |
| N407EC | UPR CTR | D1-7391 | 2020-11-09 | 12931 | 12931 | 0 | 12931 | 2294.4 | Scheduled |   |
| N407EC | F/O INBD | D1-1339 | 2025-06-30 | 12821 | 3227 | 0 | 12821 | 2294.4 | Scheduled |   |
| N405EC | LWR CTR | D1-7735 | 2025-09-13 | 12190 | 3221 | 0 | 12190 | 2620 | Lease return | 3 Feb 2026; 23 Nov 2026 |
| N412EC | F/O INBD | D1-6860 | 2021-09-20 | 12085 | 12085 | 0 | 12085 | 2391.1 | Scheduled |   |
| N412EC | CAPT OUTBD | D1-2957 | 2021-09-20 | 12085 | 12085 | 0 | 12085 | 2391.1 | Scheduled |   |
| N412EC | LWR CTR | D1-5166 | 2021-09-20 | 12085 | 12085 | 0 | 12085 | 2391.1 | Scheduled |   |
| N412EC | F/O OUTBD | D1-5584 | 2021-09-20 | 12085 | 12085 | 0 | 12085 | 2391.1 | Scheduled |   |
| N412EC | UPR CTR | D1-1859 | 2021-09-20 | 12085 | 12085 | 0 | 12085 | 2391.1 | Scheduled |   |
| N402EC | UPR CTR | D1-3703 | 2025-06-25 | 12052 | 3449 | 0 | 12052 | 2381 | Lease return |   |
| N411EC | UPR CTR | D1-2687 | 2021-07-12 | 11325 | 11325 | 0 | 11325 | 2319.9 | Reserve |   |
| N411EC | LWR CTR | D1-5943 | 2021-07-12 | 11325 | 11325 | 0 | 11325 | 2319.9 | Scheduled |   |
| N411EC | F/O OUTBD | D1-7816 | 2021-07-12 | 11325 | 11325 | 0 | 11325 | 2319.9 | Reserve |   |
| N411EC | CAPT INBD | D1-7043 | 2021-07-12 | 11325 | 11325 | 0 | 11325 | 2319.9 | Reserve |   |
| N411EC | CAPT OUTBD | D1-9151 | 2021-07-12 | 11325 | 11325 | 0 | 11325 | 2319.9 | Scheduled |   |
| N402EC | F/O INBD | D1-2628 | 2026-09-11 | 11213 | 528 | 0 | 11213 | 2381 | Lease return |   |
| N412EC | CAPT INBD | D1-6083 | 2025-12-25 | 10933 | 2213 | 0 | 10933 | 2391.1 | Reserve |   |
| N413EC | F/O OUTBD | D1-2599 | 2024-05-12 | 10788 | 6915 | 0 | 10788 | 2746.7 | Scheduled |   |
| N414EC | LWR CTR | D1-1878 | 2022-02-07 | 10783 | 10783 | 0 | 10783 | 2063.8 | Scheduled |   |
| N414EC | CAPT OUTBD | D1-7616 | 2022-02-07 | 10783 | 10783 | 0 | 10783 | 2063.8 | Scheduled |   |
| N414EC | UPR CTR | D1-7679 | 2022-02-07 | 10783 | 10783 | 0 | 10783 | 2063.8 | Reserve |   |
| N414EC | F/O INBD | D1-9218 | 2022-02-07 | 10783 | 10783 | 0 | 10783 | 2063.8 | Reserve |   |
| N414EC | F/O OUTBD | D1-5845 | 2022-02-07 | 10783 | 10783 | 0 | 10783 | 2063.8 | Reserve |   |
| N415EC | CAPT OUTBD | D1-7784 | 2022-04-18 | 10774 | 10774 | 0 | 10774 | 2411.9 | Reserve |   |
| N415EC | F/O OUTBD | D1-6468 | 2022-04-18 | 10774 | 10774 | 0 | 10774 | 2411.9 | Reserve |   |
| N413EC | CAPT INBD | D1-8365 | 2026-08-14 | 10746 | 843 | 0 | 10746 | 2746.7 | Scheduled |   |
| N415EC | CAPT INBD | D1-6135 | 2024-03-07 | 10618 | 6526 | 0 | 10618 | 2411.9 | Reserve |   |
| N417EC | CAPT OUTBD | D1-6180 | 2022-09-26 | 9870 | 9870 | 0 | 9870 | 2529.3 | Scheduled |   |
| N417EC | F/O OUTBD | D1-6776 | 2022-09-26 | 9870 | 9870 | 0 | 9870 | 2529.3 | On condition |   |
| N417EC | F/O INBD | D1-7280 | 2022-09-26 | 9870 | 9870 | 0 | 9870 | 2529.3 | On condition |   |

… (107 more rows in the original file)

… (4 more sheets in the original file: Costs, Quarterly, Flight hours, Removals)
