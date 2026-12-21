# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dry\_Ice\_Misuse\_Calculations.xlsx

[Open the file](output/Dry_Ice_Misuse_Calculations.xlsx) · Excel workbook, 2.2 MB

**Sheet: Guide**

| Dry ice misuse evaluation - calculation workbook |   |
|---|---|
| Supports the report to Glenda Webb, Pecan Row Markets, 28 August 2026. Oak Cliff Ice &amp; Carbonic Co. |   |
| How to use it | Go to Inputs. Type over any blue cell. Results, and every sheet behind it, recalculate. The report quotes the workbook as delivered. |
| Colours | Yellow = measured or reported in a file. Orange = assumption or outside knowledge. Green = result. Blue text = typed value. Black text = formula or copied record. |
| The model | A cabin is treated as one well-mixed space. Gas comes in from the ice and the people, and leaves with the air changes. CO2 = g/(k+g) x (1 - e^-(k+g)t), where g = gas volume per hour / cabin volume and k = air changes per hour. |
| What it leaves out | Pockets of gas near the ice and at floor level; rides at other speeds; vehicles other than the three tested; sedan trunks; open windows; pile shrinkage on long rides. |
| Results | The main numbers in the report. The report also cites Cabin, TripCount, OtherMisuse and Visits directly. |
| Inputs | Every input and assumption, with source. Low and High columns drive the trip count range. |
| AirChange | 15 tracer runs reduced to air changes per hour. The lab reduced 3. |
| IceLoss | 10 weight-loss trials, the loss law, and cooler against bag. |
| ModelCheck | Model against all 133 lab oxygen readings. |
| Cabin | CO2, minutes to each line, the 10 lb limit, and contacts rebuilt. |
| Survey | Survey as received. |
| Visits | 6,127 pilot sale lines joined into visits by formula. Change Input E4 to change the join. |
| Trips\_Surveyed, \_Low, \_High | Peak CO2 for each respondent at eight loads and four air/parking branches. |
| TripCount | Chance by pounds, limits compared, drivers, contact check. |
| OtherMisuse | Bedroom, bathroom, containers, cooler lid, stated intentions. |
| Contacts | 107 contacts re-read. |
| File codes |   |
| BTL-23 | BTL-23-0188\_cabin\_air\_exchange.xlsx |
| BTL-26 | BTL-26-0093\_vehicle\_oxygen\_test.pdf and BTL-26-0093\_run\_data.csv |
| Trials | OCIC\_weight\_loss\_trials\_June2026.xlsx |
| POS | PecanRow\_pilot\_POS\_Aug2025-Jul2026.csv |
| Survey | TS-2619\_customer\_intercept\_survey.xlsx |
| Log | OCIC\_customer\_contact\_log.xlsx |
| PDS-110 | OCIC\_PDS-110\_retail\_pellet.pdf |
| CG-45 | Caprock\_CG-45-PR\_cooler\_spec.pdf |
| Terms | PT-26-031\_v3\_Program\_Terms.docx |
| Outside sources | Marked "Own knowledge" on Inputs. Quoted from memory of the published documents, not from files supplied. Please check them against the originals: NIOSH Pocket Guide and IDLH documentation for carbon dioxide; ACGIH TLVs; US EPA 430-R-00-002 (2000); ASHRAE 62.1. |

**Sheet: Results**

| Results - the main numbers in the report |   |   |   |   |   |
|---|---|---|---|---|---|
| All cells are formulas. Change a yellow or orange cell on Inputs and these move. |   |   |   |   |   |
| 1. Evidence |   |   |   |   |   |
| Item | Value |   |   |   | Where |
| CO2 when oxygen reads 19.5 %, the lab pass mark | 0.0683 |   |   |   | ModelCheck |
| Lab Run 3 (50 lb, SUV, MAX A/C): CO2 at 30 min; minute it passed 4 % | 0.0554 | 16 |   |   | ModelCheck |
| Lab Run 5 (50 lb, SUV, engine off): CO2 at 12 min; minute it passed 4 % | 0.0449 | 11 |   |   | ModelCheck |
| Largest typical miss of the model over five runs | 0.0009 |   |   |   | ModelCheck |
| Pilot visits; visits over the 30 lb limit | 5314 | 680 | 0.128 |   | Visits |
| Share of customers at the limit who got round it | 0.4069 |   |   |   | Visits. Feeds Input E10 |
| First-hour loss, 50 lb in bags: 75 F; 100 F; times the 0.4 lb/h in Terms 4.2 | 3.48 | 4.02 | 8.7 | 10.05 | IceLoss |
| 2. The ride home |   |   |   |   |   |
| Compact sedan, MAX A/C, 35 mph | 10 lb | 20 lb | 30 lb | 50 lb | Where |
| CO2 at end of ride (Input D4) | 0.028 | 0.0447 | 0.0591 | 0.084 | Cabin |
| Minutes to 4 % | never | 22.7083 | 13.5863 | 8.0939 | Cabin |
| Minutes to 7 % | never | never | never | 19.3115 | Cabin |
| Parked, engine off: CO2 at end of ride | 0.0528 | 0.084 | 0.1105 | 0.156 | Cabin |
| Parked, engine off: minutes to 4 % | 21.8979 | 13.1035 | 9.6771 | 6.5919 | Cabin |
| SUV, MAX A/C, 35 mph: CO2 at end of ride | 0.02 | 0.032 | 0.0425 | 0.0608 | Cabin |
| SUV, MAX A/C, 35 mph: minutes to 4 % | never | 84.9372 | 26.1478 | 13.8871 | Cabin |
| CABIN LIMIT: largest whole-bag load that stays under 4 % in the worst car tested, MAX A/C, 35 mph, any ride length | 10 |   |   |   | Cabin section 6 |
| 3. Trips a year past 4 % |   |   |   |   |   |
| Limit | Low | As surveyed | High |   | Where |
| Terms v3 as written, 50 lb | 499.957 | 2509.21 | 10628.5 |   | TripCount |
| 30 lb, nobody over | 356.863 | 1410.92 | 7604.82 |   | TripCount |
| 20 lb, nobody over | 149.014 | 701.691 | 5131.42 |   | TripCount |
| 10 lb, nobody over | 0 | 66.0987 | 660.987 |   | TripCount |
| 10 lb, avoided as often as the pilot limit | 203.453 | 823.415 | 3853.9 |   | TripCount |
| Pilot year, 4 stores | 54.0242 | 208.237 | 919.258 |   | TripCount |
| Terms v3, trips past 7 % | 107.793 | 621.206 | 4175.79 |   | TripCount |
| Contacts a year at the pilot rate (value, 95 % low, 95 % high) | 46.2716 | 15.0243 | 107.982 |   | TripCount section 5 |
| 4. Rooms and containers |   |   |   |   |   |
| Item | Value |   |   |   | Where |
| Bedroom, 30 lb in latched Outfitter 45, 8 h: CO2; sealed-room bound | 0.0115 | 0.0347 |   |   | OtherMisuse |
| Same bedroom, 30 lb and 60 lb in paper bags, 8 h | 0.0422 | 0.0721 |   |   | OtherMisuse |
| Bathroom, 10 lb in warm water: CO2 at 1 min and 5 min | 0.0449 | 0.1483 |   |   | OtherMisuse |
| Two pellets in a 20 oz tumbler, psi | 235.833 |   |   |   | OtherMisuse |
| 30 lb in a latched Outfitter 45, compact, MAX A/C: CO2 at ride end, cool cooler; hot cooler; in bags | 0.0237 | 0.0389 | 0.0622 |   | Cabin section 10 |
| 5. The cabin limit under test (Input D5), compact sedan |   |   |   |   |   |
| Condition | At ride end | Steady level | Min to 3 % | Min to 4 % | Where |
| MAX A/C, 35 mph | 0.028 | 0.0335 | 37.3876 | never | Cabin section 7 |
| MAX A/C, idling | 0.0383 | 0.0604 | 20.5008 | 32.407 | Cabin section 7 |
| Parked, engine off | 0.0528 | 0.2138 | 15.9838 | 21.8979 | Cabin section 7 |
| Outside air, 35 mph | 0.0043 | 0.0043 | never | never | Cabin section 7 |
| Share of the ride that can be spent stopped and still never reach 4 % | 0.3643 |   |   |   | Cabin section 7 |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue text = type over it. Yellow = measured or reported in a file you sent. Orange = assumption or outside knowledge. "Low" and "High" columns are used only by the trip count. |   |   |   |   |   |   |   |
| ID | Input | Value (as surveyed) | Low case | High case | Unit | Kind | Source, or why this value |
| A. Gas and air |   |   |   |   |   |   |   |
| A1 | Air pressure | 29.42 |   |   | in. Hg | From file | BTL-26-0093 p.1, barometer at Waco |
| A2 | Cabin air temperature, for gas volume | 78 |   |   | F | From file | BTL-26-0093\_run\_data.csv cabin\_temp\_F: 77 to 80 F once the A/C has settled (R1-R4). 10 F changes gas volume by about 2 % |
| A3 | Molar mass of carbon dioxide | 44.01 |   |   | lb/lbmol | Own knowledge | Standard chemistry value |
| A4 | Gas constant | 10.7316 |   |   | psi ft3/(lbmol R) | Own knowledge | Standard value |
| A5 | Gas from 1 lb of dry ice | 9.0734 |   |   | ft3 per lb | Calculated | Ideal gas law, from A1-A4 |
| A6 | Oxygen in outside air | 20.93 |   |   | % vol | From file | BTL-26-0093 p.1, analyzer span value |
| A7 | Tracer background | 0.02 |   |   | ppm | From file | BTL-23-0188 Summary row 19. The lab did not subtract it; this workbook does |
| A8 | People in the vehicle | 2 |   |   | people | Assumption | Driver and one passenger. They add a little carbon dioxide of their own. Set to 0 to see the ice alone |
| A9 | Carbon dioxide breathed out per person | 0.64 |   |   | ft3/h | Own knowledge | 0.3 L/min for a seated adult, in line with ASHRAE Standard 62.1 (about 0.31 L/min at 1.2 met) |
| B. Vehicles (interior volume including open cargo area) |   |   |   |   |   |   |   |
| B1 | A - compact sedan | 94 |   |   | ft3 | From file | BTL-23-0188 Summary row 8 |
| B2 | B - midsize SUV, third row folded | 145.6 |   |   | ft3 | From file | BTL-23-0188 Summary row 9 |
| B3 | C - crew cab pickup | 132.3 |   |   | ft3 | From file | BTL-23-0188 Summary row 10 |
| C. Danger lines for carbon dioxide |   |   |   |   |   |   |   |
| C1 | Short-term exposure limit | 0.03 |   |   | fraction | Own knowledge | NIOSH short-term limit and ACGIH TLV-STEL, 30,000 ppm, 15 minutes, for healthy workers |
| C2 | Immediately dangerous to life or health (IDLH) | 0.04 |   |   | fraction | Own knowledge | NIOSH IDLH, 40,000 ppm. This is the danger line used in the report |
| C3 | Passing out possible within minutes | 0.07 |   |   | fraction | Own knowledge | US EPA, Carbon Dioxide as a Fire Suppressant: Examining the Risks, EPA430-R-00-002 (2000), App. B: 7 to 10 % for a few minutes, unconscious or near it |
| C4 | Line used in the trip count | 0.04 |   |   | fraction | Assumption | Set equal to C2. Type over to count trips past another level |
| D. The ride |   |   |   |   |   |   |   |
| D1 | Air temperature around the ice | 90 | 75 | 100 | F | Assumption | Between the two trial temperatures, 75 F and 100 F. BTL-26-0093 R5 cabin was 88 F with the engine off |
| D2 | Ice in a cooler: loss as a share of the same ice in bags | 0.5943 | 0.3905 | 0.8814 | ratio | Measured | Value: T-07 hot cooler, 30 lb. Low: T-06 cool cooler, 30 lb. High: T-08 hot cooler, 10 lb. Own coolers in the survey are of unknown make |
| D3 | Share of the drive spent stopped in traffic | 0 | 0 | 0.5 | share | Assumption | No data. 0 = always moving at 35 mph. High case is half the trip at idle |
| D4 | Ride length shown in the Cabin tables | 30 |   |   | min | Assumption | Same length as BTL-26-0093 R3 and R4. 19 % of surveyed drives are this long or longer (TS-2619 Q6) |
| D5 | Cabin limit under test | 10 |   |   | lb | Assumption | The figure recommended in the report. Type 20 or 30 to see what it would do |
| E. The trip count |   |   |   |   |   |   |   |
| E1 | Program transactions, first year | 52000 |   |   | per year | From file | PT-26-031 v3 section 5 |
| E2 | Average per transaction, forecast | 26 |   |   | lb | From file | PT-26-031 v3 section 5 |
| E3 | Register limit, program | 50 |   |   | lb | From file | PT-26-031 v3 section 3.1 |
| E4 | Receipts closer together than this are one visit | 30 |   |   | min | Assumption | Same store, and same card token or loyalty ID. Answer is the same from 10 to 60 minutes. The look-back holds to about 60 minutes |
| E5 | "Not sure" drivers who are really on recirculate | 0.3401 | 0 | 1 | share | Assumption | Value: same share as drivers who did know. Low: none. High: all |
| E6 | "Fan and A/C off" drives that behave like recirculate | 1 | 0 | 1 | share | Assumption | Not tested on the road. Fan-off runs were all at 0 mph. Low: they behave like outside air |
| E7 | "Outside air" drivers who would use MAX A/C in hot weather | 0 | 0 | 0.5 | share | Assumption | Survey was 21 Feb to 15 Mar at 41 to 74 F (TS-2619 Questionnaire row 18). No summer data. High case: half of them |
| E8 | Parked waits with the engine off | 0.5 | 0 | 1 | share | Assumption | The survey did not ask. Value is an even split because there is no evidence either way. Low: engine always on. High: always off |
| E9 | Sedan trunk counts as cabin | 0 | 0 | 1 | share | Assumption | Never tested. 0 = trunk loads left out of the count (a gap, not a finding that they are safe). High case counts them |
| E10 | Customers wanting more than the limit who get round it | 0.4069 |   |   | share | Measured | Pilot: visits over 30 lb as a share of visits that reached 30 lb. From the Visits sheet |
| F. Other misuse |   |   |   |   |   |   |   |
| F1 | Bedroom volume | 1100 |   |   | ft3 | From file | PT-26-031 v3 section 4.7 |
| F2 | Bedroom air changes, door shut | 0.3 |   |   | per hour | Assumption | No measurement in the files. 0.2 to 0.5 is usual for a closed house (EPA Exposure Factors Handbook gives a median near 0.45 for whole houses) |
| F3 | Bathroom volume | 320 |   |   | ft3 | Assumption | 5 x 8 x 8 ft. The size in contact CC-2451 is not known |
| F4 | Weight of one pellet | 8.5 |   |   | g | From file | PDS-110 p.1: 6 to 11 g typical. Middle of the range |
| F5 | Small screw-lid tumbler | 0.59 |   |   | L | Assumption | 20 fl oz |
| F6 | Soda bottle | 2 |   |   | L | From file | Contact log row 8 (CC-2432) |
| F7 | Outfitter 45 lid opening | 276 |   |   | in2 | From file | CG-45-PR p.1, 23 x 12 in. |
| F8 | Latch pull, both latches | 90 |   |   | lb | From file | CG-45-PR p.1 |
| F9 | Cooler inside volume | 1.5 |   |   | ft3 | From file | CG-45-PR p.1, 45 qt |
| F10 | Density of solid dry ice | 97.5 |   |   | lb/ft3 | Own knowledge | Solid carbon dioxide, about 1.56 g/cm3 |

**Sheet: AirChange**

| Air changes per hour, worked out from the 2023 tracer runs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: BTL-23-0188\_cabin\_air\_exchange.xlsx, Decay sheet. Slope of ln(ppm - background) against time. The lab reduced only the 35 mph outside-air runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Vehicle | Setting | mph | Elapsed min | SF6 ppm | ln(ppm - bg) | Run | Vehicle | Setting | mph | Air changes per hour | Lab figure (Summary) | Source rows, Decay sheet |
| A01 | A | OSA | 35 | 0 | 10.37 | 2.337 | A01 | A | OSA | 35 | 27.902 | 28 | 2-10 |
| A01 | A | OSA | 35 | 1 | 6.5 | 1.8687 | A02 | A | OSA | 0 | 15.0576 |   | 11-23 |
| A01 | A | OSA | 35 | 2 | 4.05 | 1.3938 | A03 | A | REC | 35 | 3.4997 |   | 24-34 |
| A01 | A | OSA | 35 | 3 | 2.56 | 0.9322 | A04 | A | REC | 0 | 1.8867 |   | 35-47 |
| A01 | A | OSA | 35 | 4 | 1.65 | 0.4886 | A05 | A | OFF | 0 | 0.4461 |   | 48-60 |
| A01 | A | OSA | 35 | 5 | 1.01 | -0.0101 | B06 | B | OSA | 35 | 22.1119 | 22 | 61-69 |
| A01 | A | OSA | 35 | 6 | 0.65 | -0.462 | B07 | B | OSA | 0 | 11.4816 |   | 70-82 |
| A01 | A | OSA | 35 | 7 | 0.42 | -0.9163 | B08 | B | REC | 35 | 3.004 |   | 83-93 |
| A01 | A | OSA | 35 | 8 | 0.27 | -1.3863 | B09 | B | REC | 0 | 1.5944 |   | 94-106 |
| A02 | A | OSA | 0 | 0 | 9.24 | 2.2214 | B10 | B | OFF | 0 | 0.3508 |   | 107-119 |
| A02 | A | OSA | 0 | 1 | 7.18 | 1.9685 | C11 | C | OSA | 35 | 24.3871 | 24.5 | 120-128 |
| A02 | A | OSA | 0 | 2 | 5.56 | 1.712 | C12 | C | OSA | 0 | 13.0124 |   | 129-141 |
| A02 | A | OSA | 0 | 3 | 4.41 | 1.4793 | C13 | C | REC | 35 | 3.2091 |   | 142-152 |
| A02 | A | OSA | 0 | 4 | 3.41 | 1.2208 | C14 | C | REC | 0 | 1.7028 |   | 153-165 |
| A02 | A | OSA | 0 | 5 | 2.67 | 0.9746 | C15 | C | OFF | 0 | 0.3999 |   | 166-178 |
| A02 | A | OSA | 0 | 6 | 2.05 | 0.708 |   |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 7 | 1.6 | 0.4574 | OSA = outside air, A/C on, fan 3.  REC = recirculate, A/C on, fan 3.  OFF = engine and fan off. |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 8 | 1.28 | 0.2311 | MAX A/C (BTL-26-0093) is treated as REC. ModelCheck shows R3 and R4 fit on that basis. |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 9 | 0.97 | -0.0513 |   |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 10 | 0.78 | -0.2744 |   |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 11 | 0.59 | -0.5621 |   |   |   |   |   |   |   |
| A02 | A | OSA | 0 | 12 | 0.48 | -0.7765 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 0 | 9.93 | 2.2935 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 4 | 7.95 | 2.0707 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 8 | 6.38 | 1.85 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 12 | 4.96 | 1.5974 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 16 | 3.96 | 1.3712 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 20 | 3.08 | 1.1184 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 24 | 2.45 | 0.8879 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 28 | 1.99 | 0.678 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 32 | 1.57 | 0.4383 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 36 | 1.24 | 0.1989 |   |   |   |   |   |   |   |
| A03 | A | REC | 35 | 40 | 0.99 | -0.0305 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 0 | 10.94 | 2.3906 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 5 | 9.26 | 2.2235 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 10 | 7.87 | 2.0605 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 15 | 6.88 | 1.9257 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 20 | 5.8 | 1.7544 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 25 | 4.96 | 1.5974 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 30 | 4.3 | 1.454 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 35 | 3.61 | 1.2782 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 40 | 3.11 | 1.1282 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 45 | 2.66 | 0.9708 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 50 | 2.27 | 0.8109 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 55 | 1.96 | 0.6627 |   |   |   |   |   |   |   |
| A04 | A | REC | 0 | 60 | 1.66 | 0.4947 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 0 | 10.56 | 2.3552 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 10 | 9.63 | 2.2628 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 20 | 9.24 | 2.2214 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 30 | 8.5 | 2.1377 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 40 | 7.74 | 2.0438 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 50 | 7.1 | 1.9573 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 60 | 6.66 | 1.8931 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 70 | 6.25 | 1.8294 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 80 | 5.85 | 1.763 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 90 | 5.47 | 1.6956 |   |   |   |   |   |   |   |
| A05 | A | OFF | 0 | 100 | 5 | 1.6054 |   |   |   |   |   |   |   |

… (120 more rows in the original file)

**Sheet: IceLoss**

| How fast the ice turns to gas |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: OCIC\_weight\_loss\_trials\_June2026.xlsx. Weights are gross; losses are differences, so the tare drops out. |   |   |   |   |   |   |   |
| Trial | What | Load lb | Ambient F | Lost in 1st hour lb | Lost in 24 h lb | Times the 0.4 lb/h in Terms 4.2 |   |
| T-01 | 1 bag | 10 | 75 | 1.02 |   | 2.55 |   |
| T-02 | 1 bag | 10 | 100 | 1.18 |   | 2.95 |   |
| T-03 | 3 bags stacked | 30 | 75 | 2.36 |   | 5.9 |   |
| T-04 | 5 bags, 3 down 2 on top | 50 | 75 | 3.48 |   | 8.7 |   |
| T-05 | 5 bags, 3 down 2 on top | 50 | 100 | 4.02 |   | 10.05 |   |
| T-06 | Outfitter 45, latched, cooler at 75 F | 30 | 75 | 0.92 | 9.32 | 2.3 |   |
| T-07 | Outfitter 45, latched, liner 131 F at loading | 30 | 100 | 1.62 | 11.96 | 4.05 |   |
| T-08 | Outfitter 45, latched, liner 128 F at loading | 10 | 100 | 1.04 |   | 2.6 |   |
| T-09 | 50 lb block in Outfitter 45 | 50 | 75 | 0.72 | 7.7 | 1.8 |   |
| T-10 | Poured into 5 gal of 105 F water (20 min) | 10 | 75 |   |   |   |   |
| Loss law for ice in paper bags:  lb/h = a x (load / 10)^n |   |   |   |   |   |   |   |
|   |   | 75 F | 100 F | Used |   |   |   |
|   | n, slope of ln(loss) on ln(load) | 0.7625 | 0.7616 | 0.7621 |   |   |   |
|   | a, lb/h for one 10 lb bag | 1.02 | 1.18 |   |   |   |   |
|   | Check: 30 lb at 75 F, law against T-03 | 2.3561 | 2.36 |   |   |   |   |
| Cooler against bags, first hour |   |   |   |   |   |   |   |
| Trial | Cooler | Load lb | Ambient F | Cooler lb/h |   | Bags lb/h (law) | Ratio |
| T-06 | Cool cooler, 30 lb (Low) | 30 | 75 | 0.92 |   | 2.3561 | 0.3905 |
| T-07 | Hot cooler, 30 lb (Value) | 30 | 100 | 1.62 |   | 2.7257 | 0.5943 |
| T-08 | Hot cooler, 10 lb (High) | 10 | 100 | 1.04 |   | 1.18 | 0.8814 |
| The 5 to 10 lb in 24 h on PDS-110 came from 50 lb blocks in a foam chest, 2011. T-09 shows it is about right for a block in a cooler. It is not right for pellets in paper bags. |   |   |   |   |   |   |   |
| The law uses first-hour loss and is held constant over a ride. On rides over an hour it overstates slightly, because the pile shrinks. Above 50 lb it is extrapolated. |   |   |   |   |   |   |   |
| Trial readings as recorded |   |   |   |   |   |   |   |
| Trial |   | Elapsed min | Gross lb | Source row | Room F |   |   |
| T-01 | bag seam folded, not taped | 0 | 10.16 | 5 | 75 |   |   |
| T-01 |   | 10 | 10 | 6 | 75 |   |   |
| T-01 |   | 20 | 9.8 | 7 | 74 |   |   |
| T-01 |   | 30 | 9.62 | 8 | 75 |   |   |
| T-01 |   | 40 | 9.48 | 9 | 75 |   |   |
| T-01 |   | 50 | 9.3 | 10 | 75 |   |   |
| T-01 |   | 60 | 9.14 | 11 | 75 |   |   |
| T-01 |   | 75 | 8.9 | 12 | 75 |   |   |
| T-01 |   | 90 | 8.7 | 13 | 74 |   |   |
| T-01 |   | 105 | 8.48 | 14 | 75 |   |   |
| T-01 |   | 120 | 8.26 | 15 | 75 |   |   |
| T-01 |   | 135 | 8.06 | 16 | 75 |   |   |
| T-01 |   | 150 | 7.88 | 17 | 75 |   |   |
| T-01 |   | 165 | 7.7 | 18 | 75 |   |   |
| T-01 |   | 180 | 7.52 | 19 | 77 |   |   |
| T-02 |   | 0 | 10.06 | 5 | 101 |   |   |
| T-02 |   | 10 | 9.84 | 6 | 99 |   |   |
| T-02 |   | 20 | 9.64 | 7 | 100 |   |   |
| T-02 |   | 30 | 9.46 | 8 | 99 |   |   |
| T-02 |   | 40 | 9.24 | 9 | 101 |   |   |
| T-02 |   | 50 | 9.08 | 10 | 99 |   |   |
| T-02 |   | 60 | 8.88 | 11 | 99 |   |   |
| T-02 |   | 75 | 8.64 | 12 | 101 |   |   |
| T-02 |   | 90 | 8.38 | 13 | 100 |   |   |
| T-02 |   | 105 | 8.14 | 14 | 101 |   |   |
| T-02 |   | 120 | 7.92 | 15 | 99 |   |   |
| T-02 |   | 135 | 7.68 | 16 | 99 |   |   |
| T-02 |   | 150 | 7.5 | 17 | 101 |   |   |
| T-02 |   | 165 | 7.28 | 18 | 101 |   |   |
| T-02 |   | 180 | 7.08 | 19 | 96 |   |   |
| T-03 |   | 0 | 30.4 | 5 | 74 |   |   |
| T-03 |   | 10 | 30 | 6 | 76 |   |   |
| T-03 |   | 20 | 29.58 | 7 | 75 |   |   |

… (127 more rows in the original file)

**Sheet: ModelCheck**

| Does the cabin model match the 2026 lab runs? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nothing is tuned: air changes come from 2023 (AirChange), ice loss from June 2026 (IceLoss), and oxygen from April 2026 (BTL-26-0093\_run\_data.csv). No people aboard. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Vehicle | Elapsed min | O2 % vol | Cabin F | CO2 measured | CO2 model | Difference | By run | R1 | R2 | R3 | R4 | R5 |
| R1 | B | 0 | 20.94 | 89 | -0.0005 | 0 | 0.0005 | Vehicle | B | B | B | C | B |
| R1 | B | 1 | 20.86 | 86 | 0.0033 | 0.0031 | -0.0003 | Air changes per hour (2023 tracer) | 22.1119 | 11.4816 | 3.004 | 3.2091 | 0.3508 |
| R1 | B | 2 | 20.81 | 84 | 0.0057 | 0.0052 | -0.0005 | Load lb | 50 | 50 | 50 | 30 | 50 |
| R1 | B | 3 | 20.79 | 83 | 0.0067 | 0.0066 | -0 | Air around ice F | 78 | 78 | 78 | 78 | 88 |
| R1 | B | 4 | 20.77 | 82 | 0.0076 | 0.0077 | 0 | Interior ft3 | 145.6 | 145.6 | 145.6 | 132.3 | 145.6 |
| R1 | B | 5 | 20.74 | 81 | 0.0091 | 0.0083 | -0.0007 | Gas rate / volume, per hour | 0.2208 | 0.2208 | 0.2208 | 0.1646 | 0.2344 |
| R1 | B | 6 | 20.74 | 81 | 0.0091 | 0.0088 | -0.0003 | Last reading, minute | 30 | 20 | 30 | 30 | 12 |
| R1 | B | 7 | 20.73 | 80 | 0.0096 | 0.0092 | -0.0004 | CO2 at last reading, measured | 0.01 | 0.0191 | 0.0554 | 0.0411 | 0.0449 |
| R1 | B | 8 | 20.72 | 79 | 0.01 | 0.0094 | -0.0007 | CO2 at last reading, model | 0.0099 | 0.0185 | 0.0548 | 0.0398 | 0.0442 |
| R1 | B | 9 | 20.74 | 80 | 0.0091 | 0.0095 | 0.0005 | Typical miss (root mean square) | 0.0004 | 0.0008 | 0.0008 | 0.0009 | 0.0009 |
| R1 | B | 10 | 20.72 | 79 | 0.01 | 0.0096 | -0.0004 | First minute at or over 3 % | not reached | not reached | 11 | 16 | 8 |
| R1 | B | 11 | 20.72 | 80 | 0.01 | 0.0097 | -0.0003 | First minute at or over 4 % | not reached | not reached | 16 | 29 | 11 |
| R1 | B | 12 | 20.72 | 78 | 0.01 | 0.0098 | -0.0003 | CO2 that gives 19.5 % oxygen | 0.0683 | 0.0683 | 0.0683 | 0.0683 | 0.0683 |
| R1 | B | 13 | 20.72 | 79 | 0.01 | 0.0098 | -0.0002 | Loss in run, lab scale lb | 1.9 | 1.2 | 1.9 | 1.3 | 0.8 |
| R1 | B | 14 | 20.72 | 78 | 0.01 | 0.0098 | -0.0002 | Loss in run, loss law lb | 1.7715 | 1.181 | 1.7715 | 1.2002 | 0.7522 |
| R1 | B | 15 | 20.72 | 77 | 0.01 | 0.0098 | -0.0002 | Uncertainty in measured CO2 from 0.1 % O2 | 0.0048 | 0.0048 | 0.0048 | 0.0048 | 0.0048 |
| R1 | B | 16 | 20.72 | 78 | 0.01 | 0.0099 | -0.0002 |   |   |   |   |   |   |
| R1 | B | 17 | 20.74 | 79 | 0.0091 | 0.0099 | 0.0008 | CO2 added = 1 - O2/20.93. The gas pushes out air, so each 1 % of CO2 lowers oxygen by only about 0.2 %. |   |   |   |   |   |
| R1 | B | 18 | 20.74 | 78 | 0.0091 | 0.0099 | 0.0008 | R1 and R2 are the fresh-air cases. R3, R4 and R5 all "passed" at 19.5 % oxygen while over the 4 % line. |   |   |   |   |   |
| R1 | B | 19 | 20.72 | 78 | 0.01 | 0.0099 | -0.0002 |   |   |   |   |   |   |
| R1 | B | 20 | 20.71 | 77 | 0.0105 | 0.0099 | -0.0006 |   |   |   |   |   |   |
| R1 | B | 21 | 20.71 | 78 | 0.0105 | 0.0099 | -0.0006 |   |   |   |   |   |   |
| R1 | B | 22 | 20.72 | 77 | 0.01 | 0.0099 | -0.0002 |   |   |   |   |   |   |
| R1 | B | 23 | 20.73 | 78 | 0.0096 | 0.0099 | 0.0003 |   |   |   |   |   |   |
| R1 | B | 24 | 20.72 | 80 | 0.01 | 0.0099 | -0.0001 |   |   |   |   |   |   |
| R1 | B | 25 | 20.73 | 78 | 0.0096 | 0.0099 | 0.0003 |   |   |   |   |   |   |
| R1 | B | 26 | 20.72 | 78 | 0.01 | 0.0099 | -0.0001 |   |   |   |   |   |   |
| R1 | B | 27 | 20.71 | 77 | 0.0105 | 0.0099 | -0.0006 |   |   |   |   |   |   |
| R1 | B | 28 | 20.73 | 77 | 0.0096 | 0.0099 | 0.0003 |   |   |   |   |   |   |
| R1 | B | 29 | 20.73 | 78 | 0.0096 | 0.0099 | 0.0003 |   |   |   |   |   |   |
| R1 | B | 30 | 20.72 | 78 | 0.01 | 0.0099 | -0.0001 |   |   |   |   |   |   |
| R2 | B | 0 | 20.94 | 88 | -0.0005 | 0 | 0.0005 |   |   |   |   |   |   |
| R2 | B | 1 | 20.87 | 86 | 0.0029 | 0.0033 | 0.0005 |   |   |   |   |   |   |
| R2 | B | 2 | 20.78 | 85 | 0.0072 | 0.0061 | -0.0011 |   |   |   |   |   |   |
| R2 | B | 3 | 20.75 | 82 | 0.0086 | 0.0084 | -0.0002 |   |   |   |   |   |   |
| R2 | B | 4 | 20.7 | 82 | 0.011 | 0.0102 | -0.0008 |   |   |   |   |   |   |
| R2 | B | 5 | 20.7 | 81 | 0.011 | 0.0118 | 0.0008 |   |   |   |   |   |   |
| R2 | B | 6 | 20.68 | 81 | 0.0119 | 0.013 | 0.0011 |   |   |   |   |   |   |
| R2 | B | 7 | 20.62 | 80 | 0.0148 | 0.014 | -0.0008 |   |   |   |   |   |   |
| R2 | B | 8 | 20.61 | 79 | 0.0153 | 0.0149 | -0.0004 |   |   |   |   |   |   |
| R2 | B | 9 | 20.62 | 79 | 0.0148 | 0.0156 | 0.0008 |   |   |   |   |   |   |
| R2 | B | 10 | 20.59 | 79 | 0.0162 | 0.0162 | -0.0001 |   |   |   |   |   |   |
| R2 | B | 11 | 20.55 | 79 | 0.0182 | 0.0167 | -0.0015 |   |   |   |   |   |   |
| R2 | B | 12 | 20.58 | 79 | 0.0167 | 0.0171 | 0.0003 |   |   |   |   |   |   |
| R2 | B | 13 | 20.53 | 79 | 0.0191 | 0.0174 | -0.0017 |   |   |   |   |   |   |
| R2 | B | 14 | 20.56 | 77 | 0.0177 | 0.0176 | -0 |   |   |   |   |   |   |
| R2 | B | 15 | 20.55 | 79 | 0.0182 | 0.0179 | -0.0003 |   |   |   |   |   |   |
| R2 | B | 16 | 20.54 | 77 | 0.0186 | 0.018 | -0.0006 |   |   |   |   |   |   |
| R2 | B | 17 | 20.54 | 79 | 0.0186 | 0.0182 | -0.0005 |   |   |   |   |   |   |
| R2 | B | 18 | 20.52 | 80 | 0.0196 | 0.0183 | -0.0013 |   |   |   |   |   |   |
| R2 | B | 19 | 20.52 | 78 | 0.0196 | 0.0184 | -0.0012 |   |   |   |   |   |   |
| R2 | B | 20 | 20.53 | 78 | 0.0191 | 0.0185 | -0.0006 |   |   |   |   |   |   |
| R3 | B | 0 | 20.92 | 85 | 0.0005 | 0 | -0.0005 |   |   |   |   |   |   |
| R3 | B | 1 | 20.85 | 86 | 0.0038 | 0.0036 | -0.0002 |   |   |   |   |   |   |
| R3 | B | 2 | 20.78 | 84 | 0.0072 | 0.007 | -0.0002 |   |   |   |   |   |   |
| R3 | B | 3 | 20.7 | 82 | 0.011 | 0.0102 | -0.0008 |   |   |   |   |   |   |
| R3 | B | 4 | 20.64 | 83 | 0.0139 | 0.0132 | -0.0006 |   |   |   |   |   |   |

… (70 more rows in the original file)

(1 chart on this sheet)

**Sheet: Cabin**

| The ride home: carbon dioxide in a closed vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Well-mixed cabin. Ride length, air temperature and people aboard are Inputs D4, D1 and A8. Ice in paper bags. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. CO2 at the end of the ride (Input D4 minutes) |   |   |   |   |   |   |   | 6. Where the cabin limit comes from |   |   |   |   |   |   |   |
| Vehicle | Air setting | Air ch/h | 10 | 20 | 30 | 40 | 50 | Largest load that stays under 4 % however long the ride |   | Compact | SUV | Pickup |   |   |   |
| Compact sedan | Outside air, 35 mph | 27.902 | 0.0043 | 0.007 | 0.0093 | 0.0115 | 0.0135 | MAX A/C, 35 mph, lb |   | 13.083 | 19.6514 | 18.8431 |   |   |   |
| Compact sedan | Outside air, idling | 15.0576 | 0.008 | 0.0129 | 0.0171 | 0.021 | 0.0247 | MAX A/C, idling, lb |   | 5.153 | 7.8167 | 7.4688 |   |   |   |
| Compact sedan | MAX A/C or recirculate, 35 mph | 3.4997 | 0.028 | 0.0447 | 0.0591 | 0.0721 | 0.084 | Parked, engine off, lb |   | 0.1765 | 0.3864 | 0.4325 |   |   |   |
| Compact sedan | MAX A/C or recirculate, idling | 1.8867 | 0.0383 | 0.061 | 0.0804 | 0.0979 | 0.1139 | Outside air, 35 mph, lb |   | 223.34 | 293.114 | 293.949 |   |   |   |
| Compact sedan | Parked, engine off | 0.4461 | 0.0528 | 0.084 | 0.1105 | 0.1342 | 0.156 | Outside air, idling, lb |   | 98.0978 | 122.586 | 127.493 |   |   |   |
| Midsize SUV | Outside air, 35 mph | 22.1119 | 0.0035 | 0.0057 | 0.0076 | 0.0094 | 0.011 | MAX A/C, 35 mph, but holding the stricter 3 % line, lb |   | 8.4353 | 12.8349 | 12.2928 |   |   |   |
| Midsize SUV | Outside air, idling | 11.4816 | 0.0068 | 0.0109 | 0.0145 | 0.0178 | 0.0209 | Smallest of the three, MAX A/C at 35 mph, rounded down to whole 10 lb bags |   |   |   | 10 |   |   |   |
| Midsize SUV | MAX A/C or recirculate, 35 mph | 3.004 | 0.02 | 0.032 | 0.0425 | 0.052 | 0.0608 |   |   |   |   |   |   |   |   |
| Midsize SUV | MAX A/C or recirculate, idling | 1.5944 | 0.0265 | 0.0425 | 0.0563 | 0.0688 | 0.0804 | 7. The limit under test (Input D5), compact sedan |   |   |   |   |   |   |   |
| Midsize SUV | Parked, engine off | 0.3508 | 0.0353 | 0.0564 | 0.0746 | 0.0911 | 0.1063 | Condition |   | At ride end | Steady level | Min to 3 % | Min to 4 % |   |   |
| Crew cab pickup | Outside air, 35 mph | 24.3871 | 0.0035 | 0.0057 | 0.0076 | 0.0093 | 0.011 | MAX A/C, 35 mph |   | 0.028 | 0.0335 | 37.3876 | never |   |   |
| Crew cab pickup | Outside air, idling | 13.0124 | 0.0066 | 0.0106 | 0.0141 | 0.0173 | 0.0203 | MAX A/C, idling |   | 0.0383 | 0.0604 | 20.5008 | 32.407 |   |   |
| Crew cab pickup | MAX A/C or recirculate, 35 mph | 3.2091 | 0.0211 | 0.0338 | 0.0449 | 0.0549 | 0.0641 | Parked, engine off |   | 0.0528 | 0.2138 | 15.9838 | 21.8979 |   |   |
| Crew cab pickup | MAX A/C or recirculate, idling | 1.7028 | 0.0285 | 0.0456 | 0.0603 | 0.0737 | 0.086 | Outside air, 35 mph |   | 0.0043 | 0.0043 | never | never |   |   |
| Crew cab pickup | Parked, engine off | 0.3999 | 0.0383 | 0.0611 | 0.0808 | 0.0986 | 0.115 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Share of the ride that can be spent stopped and still never reach 4 % |   |   |   | 0.3643 |   |   |   |
|   |   |   |   |   |   |   |   | Same limit at 100 F: steady level, MAX A/C, 35 mph |   |   |   | 0.0352 |   |   |   |
| 2. Minutes to the 4 % danger line (Input C2) |   |   |   |   |   |   |   | Same limit at 100 F: minutes to 4 %, idling on MAX A/C |   |   |   | 29.7642 |   |   |   |
| Vehicle | Air setting | Air ch/h | 10 | 20 | 30 | 40 | 50 |   |   |   |   |   |   |   |   |
| Compact sedan | Outside air, 35 mph | 27.902 | never | never | never | never | never |   |   |   |   |   |   |   |   |
| Compact sedan | Outside air, idling | 15.0576 | never | never | never | never | never | 8. Contacts rebuilt with the model |   |   |   |   |   |   |   |
| Compact sedan | MAX A/C or recirculate, 35 mph | 3.4997 | never | 22.7083 | 13.5863 | 10.0471 | 8.0939 | Contact | Log row | Load lb | Air | Minutes | Compact | SUV | Pickup |
| Compact sedan | MAX A/C or recirculate, idling | 1.8867 | 32.407 | 15.912 | 11.0788 | 8.6677 | 7.1971 | CC-2645 collapse, 60 lb on two receipts | 91 | 60 | REC 35 mph | 20 | 0.0809 | 0.057 | 0.0607 |
| Compact sedan | Parked, engine off | 0.4461 | 21.8979 | 13.1035 | 9.6771 | 7.7974 | 6.5919 | CC-2645 same, traffic stopped | 91 | 60 | REC 0 mph | 20 | 0.1011 | 0.0697 | 0.0752 |
| Midsize SUV | Outside air, 35 mph | 22.1119 | never | never | never | never | never | CC-2645 if only 30 lb, as caller said | 91 | 30 | REC 35 mph | 20 | 0.0499 | 0.0349 | 0.0372 |
| Midsize SUV | Outside air, idling | 11.4816 | never | never | never | never | never | CC-2645 30 lb, traffic stopped | 91 | 30 | REC 0 mph | 20 | 0.0625 | 0.0427 | 0.0461 |
| Midsize SUV | MAX A/C or recirculate, 35 mph | 3.004 | never | 84.9372 | 26.1478 | 17.8469 | 13.8871 | CC-2672 two bags, A/C on max | 100 | 20 | REC 35 mph | 40 | 0.0486 | 0.0355 | 0.0372 |
| Midsize SUV | MAX A/C or recirculate, idling | 1.5944 | 69.0504 | 27.3156 | 18.3194 | 14.1002 | 11.5994 | CC-2688 one bag, parked, engine off | 107 | 10 | OFF 0 mph | 30 | 0.0528 | 0.0353 | 0.0383 |
| Midsize SUV | Parked, engine off | 0.3508 | 34.5822 | 20.5262 | 15.1129 | 12.1574 | 10.2672 | CC-2570 two bags, if on recirculate | 59 | 20 | REC 35 mph | 35 | 0.047 | 0.034 | 0.0357 |
| Crew cab pickup | Outside air, 35 mph | 24.3871 | never | never | never | never | never |   |   |   |   |   |   |   |   |
| Crew cab pickup | Outside air, idling | 13.0124 | never | never | never | never | never | CC-2645 was a compact. The other vehicles are not recorded, so read across the row. 60 lb is POS rows 4498 and 4501, same card, 2 min apart. |   |   |   |   |   |   |   |
| Crew cab pickup | MAX A/C or recirculate, 35 mph | 3.2091 | never | 57.8276 | 23.031 | 15.9249 | 12.4539 | 60 lb is beyond the largest trial (50 lb). The loss law is extrapolated there. |   |   |   |   |   |   |   |
| Crew cab pickup | MAX A/C or recirculate, idling | 1.7028 | 59.4378 | 24.4752 | 16.5031 | 12.7307 | 10.4859 |   |   |   |   |   |   |   |   |
| Crew cab pickup | Parked, engine off | 0.3999 | 31.5474 | 18.6936 | 13.7552 | 11.0615 | 9.3397 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | 9. Curves used in report Figure 2 (compact sedan, MAX A/C, 35 mph) |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Minutes | 10 | 20 | 30 | 50 | 10 |   |   |
| 3. Minutes to the 3 % short-term limit (Input C1) |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| Vehicle | Air setting | Air ch/h | 10 | 20 | 30 | 40 | 50 | 2 | 0.0038 | 0.0062 | 0.0082 | 0.0119 | 0.004 |   |   |
| Compact sedan | Outside air, 35 mph | 27.902 | never | never | never | never | never | 4 | 0.0072 | 0.0116 | 0.0155 | 0.0224 | 0.0079 |   |   |
| Compact sedan | Outside air, idling | 15.0576 | never | never | never | never | never | 6 | 0.0102 | 0.0164 | 0.0219 | 0.0316 | 0.0118 |   |   |
| Compact sedan | MAX A/C or recirculate, 35 mph | 3.4997 | 37.3876 | 13.507 | 8.9662 | 6.8723 | 5.6403 | 8 | 0.0128 | 0.0207 | 0.0275 | 0.0396 | 0.0156 |   |   |
| Compact sedan | MAX A/C or recirculate, idling | 1.8867 | 20.5008 | 11.0382 | 7.8706 | 6.2279 | 5.2062 | 10 | 0.0152 | 0.0244 | 0.0325 | 0.0467 | 0.0193 |   |   |
| Compact sedan | Parked, engine off | 0.4461 | 15.9838 | 9.6513 | 7.1522 | 5.7738 | 4.887 | 12 | 0.0173 | 0.0278 | 0.0369 | 0.053 | 0.0229 |   |   |
| Midsize SUV | Outside air, 35 mph | 22.1119 | never | never | never | never | never | 14 | 0.0191 | 0.0307 | 0.0408 | 0.0585 | 0.0265 |   |   |
| Midsize SUV | Outside air, idling | 11.4816 | never | never | never | never | never | 16 | 0.0208 | 0.0333 | 0.0442 | 0.0633 | 0.03 |   |   |
| Midsize SUV | MAX A/C or recirculate, 35 mph | 3.004 | never | 25.8965 | 15.6031 | 11.562 | 9.3236 | 18 | 0.0222 | 0.0356 | 0.0472 | 0.0675 | 0.0335 |   |   |
| Midsize SUV | MAX A/C or recirculate, idling | 1.5944 | 36.7054 | 18.2414 | 12.736 | 9.9769 | 8.2904 | 20 | 0.0235 | 0.0376 | 0.0499 | 0.0712 | 0.0369 |   |   |
| Midsize SUV | Parked, engine off | 0.3508 | 25.1022 | 15.0718 | 11.145 | 8.9864 | 7.6004 | 22 | 0.0246 | 0.0394 | 0.0522 | 0.0745 | 0.0402 |   |   |
| Crew cab pickup | Outside air, 35 mph | 24.3871 | never | never | never | never | never | 24 | 0.0256 | 0.041 | 0.0543 | 0.0774 | 0.0434 |   |   |
| Crew cab pickup | Outside air, idling | 13.0124 | never | never | never | never | never | 26 | 0.0265 | 0.0424 | 0.0561 | 0.0799 | 0.0466 |   |   |
| Crew cab pickup | MAX A/C or recirculate, 35 mph | 3.2091 | never | 22.8251 | 13.9647 | 10.3968 | 8.4037 | 28 | 0.0273 | 0.0436 | 0.0577 | 0.0821 | 0.0497 |   |   |
| Crew cab pickup | MAX A/C or recirculate, idling | 1.7028 | 32.6756 | 16.4342 | 11.5072 | 9.0264 | 7.5065 | 30 | 0.028 | 0.0447 | 0.0591 | 0.084 | 0.0528 |   |   |
| Crew cab pickup | Parked, engine off | 0.3999 | 22.8731 | 13.7176 | 10.1392 | 8.1734 | 6.9118 | 32 | 0.0287 | 0.0457 | 0.0604 | 0.0858 | 0.0558 |   |   |
|   |   |   |   |   |   |   |   | 34 | 0.0292 | 0.0466 | 0.0615 | 0.0873 | 0.0588 |   |   |
|   |   |   |   |   |   |   |   | 36 | 0.0297 | 0.0473 | 0.0625 | 0.0886 | 0.0617 |   |   |
| 4. Minutes to 7 %, where passing out within minutes is possible (Input C3) |   |   |   |   |   |   |   | 38 | 0.0301 | 0.048 | 0.0633 | 0.0897 | 0.0646 |   |   |

… (36 more rows in the original file)

**Sheet: Survey**

| Customer intercept survey, as received |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: TS-2619\_customer\_intercept\_survey.xlsx, Responses. Column B is the row in that file. 372 completes, 21 Feb to 15 Mar 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Resp | File row | Date | Store | Q1 bags | Q2 container | Q3 vehicle | Q4 position | Q5 air | Q6 drive min | Q7 wait parked | Q7 min | Q8 children | Q9 use | Q10 kept | Q11 lidded |
| 1001 | 2 | 2026-02-21 | 007 | 1 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 30 | No |   | 0 | School or home science | Kitchen | No |
| 1002 | 3 | 2026-02-21 | 007 | 1 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | No |   | 0 | Fog, party or drinks effect | Kitchen | No |
| 1003 | 4 | 2026-02-21 | 007 | 3 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 14 | No |   | 2 | Fog, party or drinks effect | Kitchen | No |
| 1004 | 5 | 2026-02-21 | 007 | 1 | Left in store bag | Car | Back seat or floor | Not sure | 15 | No |   | 0 | Keep food or drinks cold | Stays in vehicle | No |
| 1005 | 6 | 2026-02-21 | 007 | 2 | Left in store bag | Pickup | Truck bed | Not sure | 20 | No |   | 3 | Keep food or drinks cold | Kitchen | No |
| 1006 | 7 | 2026-02-21 | 007 | 5 | Left in store bag | Pickup | Truck bed | Recirculate or MAX A/C | 25 | No |   | 3 | Shipping or hauling meat / fish | Stays in vehicle | No |
| 1007 | 8 | 2026-02-21 | 007 | 1 | Own cooler | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 14 | Yes | 10 | 0 | Keep food or drinks cold | Kitchen | Yes |
| 1008 | 9 | 2026-02-21 | 007 | 1 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 20 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | No |
| 1009 | 10 | 2026-02-21 | 007 | 1 | Own cooler | Car | Back seat or floor | Outside air / vents open | 15 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | No |
| 1010 | 11 | 2026-02-21 | 007 | 3 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | Yes | 15 | 0 | Keep food or drinks cold | Use at once | No |
| 1011 | 12 | 2026-02-21 | 007 | 1 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | No |   | 3 | Shipping or hauling meat / fish | Garage, porch or outside | No |
| 1012 | 13 | 2026-02-21 | 007 | 2 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 20 | No |   | 0 | Shipping or hauling meat / fish | Garage, porch or outside | No |
| 1013 | 14 | 2026-02-21 | 007 | 2 | Left in store bag | Car | Trunk | Fan and A/C off | 13 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | No |
| 1014 | 15 | 2026-02-21 | 007 | 3 | Own cooler | Car | Back seat or floor | Fan and A/C off | 12 | Yes | 15 | 0 | Fog, party or drinks effect | Kitchen | No |
| 1015 | 16 | 2026-02-21 | 007 | 2 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 35 | No |   | 0 | Keep food or drinks cold | Stays in vehicle | No |
| 1016 | 17 | 2026-02-21 | 014 | 1 | Own cooler | Car | Back seat or floor | Window(s) open | 20 | No |   | 0 | Keep food or drinks cold | Use at once | No |
| 1017 | 18 | 2026-02-21 | 014 | 2 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 30 | No |   | 1 | Freezer, power out or broken | Bedroom or closet | No |
| 1018 | 19 | 2026-02-21 | 014 | 1 | New cooler bought today | SUV / van / hatchback | Cargo area behind seats | Fan and A/C off | 45 | Yes | 5 | 0 | Shipping or hauling meat / fish | Kitchen | No |
| 1019 | 20 | 2026-02-21 | 014 | 1 | Own cooler | SUV / van / hatchback | Front seat or floor | Outside air / vents open | 20 | No |   | 0 | Keep food or drinks cold | Use at once | No |
| 1020 | 21 | 2026-02-21 | 014 | 1 | Left in store bag | Car | Trunk | Window(s) open | 13 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | No |
| 1021 | 22 | 2026-02-21 | 022 | 2 | Own cooler | Car | Back seat or floor | Not sure | 3 | No |   | 0 | Keep food or drinks cold | Kitchen | No |
| 1022 | 23 | 2026-02-21 | 022 | 3 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 15 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | Yes |
| 1023 | 24 | 2026-02-21 | 022 | 4 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | Yes | 10 | 0 | Keep food or drinks cold | Bedroom or closet | No |
| 1024 | 25 | 2026-02-21 | 022 | 6 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | No |   | 0 | Freezer, power out or broken | Kitchen | Yes |
| 1025 | 26 | 2026-02-21 | 022 | 1 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 25 | No |   | 2 | Keep food or drinks cold | Garage, porch or outside | No |
| 1026 | 27 | 2026-02-21 | 022 | 1 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | No |   | 0 | Shipping or hauling meat / fish | Basement or utility room | Yes |
| 1027 | 28 | 2026-02-21 | 022 | 2 | Own cooler | Pickup | Truck bed | Outside air / vents open | 13 | No |   | 2 | Keep food or drinks cold | Use at once | No |
| 1028 | 29 | 2026-02-21 | 022 | 5 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 13 | No |   | 0 | Freezer, power out or broken | Use at once | No |
| 1029 | 30 | 2026-02-21 | 031 | 1 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 14 | No |   | 0 | Keep food or drinks cold | Kitchen | No |
| 1030 | 31 | 2026-02-21 | 031 | 1 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 9 | No |   | 0 | Keep food or drinks cold | Use at once | No |
| 1031 | 32 | 2026-02-22 | 007 | 1 | Own cooler | Pickup | Truck bed | Window(s) open | 11 | No |   | 2 | Other | Garage, porch or outside | No |
| 1032 | 33 | 2026-02-22 | 007 | 2 | Left in store bag | Car | Back seat or floor | Window(s) open | 15 | Yes | 10 | 3 | Keep food or drinks cold | Garage, porch or outside | No |
| 1033 | 34 | 2026-02-22 | 007 | 1 | Own cooler | Car | Trunk | Outside air / vents open | 20 | No |   | 0 | Other | Garage, porch or outside | No |
| 1034 | 35 | 2026-02-22 | 007 | 3 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | No |   | 0 | Fog, party or drinks effect | Kitchen | No |
| 1035 | 36 | 2026-02-22 | 007 | 2 | Own cooler | Pickup | Back seat or floor | Outside air / vents open | 9 | No |   | 0 | Shipping or hauling meat / fish | Kitchen | No |
| 1036 | 37 | 2026-02-22 | 007 | 1 | Left in store bag | Car | Front seat or floor | Not sure | 20 | Yes | 5 | 0 | Fog, party or drinks effect | Kitchen | No |
| 1037 | 38 | 2026-02-22 | 007 | 2 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 40 | No |   | 1 | Fog, party or drinks effect | Garage, porch or outside | Yes |
| 1038 | 39 | 2026-02-22 | 007 | 2 | Left in store bag | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 40 | No |   | 1 | Keep food or drinks cold | Use at once | No |
| 1039 | 40 | 2026-02-22 | 014 | 2 | Left in store bag | SUV / van / hatchback | Back seat or floor | Fan and A/C off | 12 | No |   | 0 | Shipping or hauling meat / fish | Kitchen | No |
| 1040 | 41 | 2026-02-22 | 014 | 2 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | Yes |
| 1041 | 42 | 2026-02-22 | 014 | 2 | Left in store bag | Pickup | Back seat or floor | Recirculate or MAX A/C | 10 | No |   | 0 | Keep food or drinks cold | Kitchen | No |
| 1042 | 43 | 2026-02-22 | 014 | 1 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 8 | No |   | 0 | Keep food or drinks cold | Use at once | No |
| 1043 | 44 | 2026-02-22 | 014 | 3 | Left in store bag | Car | Front seat or floor | Not sure | 6 | Yes | 5 | 1 | Shipping or hauling meat / fish | Garage, porch or outside | No |
| 1044 | 45 | 2026-02-22 | 014 | 1 | Left in store bag | SUV / van / hatchback | Front seat or floor | Window(s) open | 20 | No |   | 0 | Keep food or drinks cold | Garage, porch or outside | No |
| 1045 | 46 | 2026-02-22 | 014 | 1 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 20 | No |   | 0 | School or home science | Stays in vehicle | No |
| 1046 | 47 | 2026-02-22 | 014 | 3 | Left in store bag | Pickup | Back seat or floor | Not sure | 10 | No |   | 1 | Shipping or hauling meat / fish | Kitchen | Yes |
| 1047 | 48 | 2026-02-22 | 014 | 1 | Own cooler | Pickup | Truck bed | Window(s) open | 25 | No |   | 0 | Shipping or hauling meat / fish | Kitchen | No |
| 1048 | 49 | 2026-02-22 | 014 | 1 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 15 | No |   | 1 | Keep food or drinks cold | Kitchen | Yes |
| 1049 | 50 | 2026-02-22 | 014 | 1 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 45 | No |   | 0 | Fog, party or drinks effect | Bedroom or closet | No |
| 1050 | 51 | 2026-02-22 | 022 | 2 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 15 | No |   | 0 | Keep food or drinks cold | Kitchen | Yes |
| 1051 | 52 | 2026-02-22 | 022 | 1 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 20 | No |   | 0 | Shipping or hauling meat / fish | Bedroom or closet | No |
| 1052 | 53 | 2026-02-22 | 022 | 1 | New cooler bought today | Car | Front seat or floor | Not sure | 30 | No |   | 0 | Fog, party or drinks effect | Garage, porch or outside | Yes |
| 1053 | 54 | 2026-02-22 | 022 | 1 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 15 | No |   | 1 | Freezer, power out or broken | Use at once | No |
| 1054 | 55 | 2026-02-22 | 022 | 2 | Left in store bag | Car | Trunk | Not sure | 25 | No |   | 1 | Shipping or hauling meat / fish | Kitchen | No |
| 1055 | 56 | 2026-02-22 | 022 | 1 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 20 | No |   | 0 | School or home science | Basement or utility room | No |
| 1056 | 57 | 2026-02-22 | 022 | 1 | Left in store bag | Pickup | Back seat or floor | Outside air / vents open | 20 | No |   | 2 | Keep food or drinks cold | Bathroom or laundry | No |
| 1057 | 58 | 2026-02-22 | 022 | 2 | Left in store bag | Pickup | Truck bed | Window(s) open | 20 | No |   | 0 | Keep food or drinks cold | Stays in vehicle | Yes |

… (315 more rows and more columns in the original file)

**Sheet: Visits**

| Pilot sales joined into visits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: PecanRow\_pilot\_POS\_Aug2025-Jul2026.csv, dry ice sale lines, sorted by store and time. Card tokens and loyalty IDs are replaced by short codes; file row gives the original. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| File row | Receipt | Store | Date and time | lb | Card | Loyalty | Visit ID | First line | Visit lb | Summary |   |   |   |
| 5 | 007-03-079641 | 007 | 2025-08-01 11:24 | 30 | C0001 | L0001 | 5 | 1 | 30 |   | All days | 5 outage days | Other days |
| 15 | 007-05-079691 | 007 | 2025-08-01 14:56 | 20 | C0002 |   | 6 | 1 | 20 | Dry ice transactions | 6127 |   |   |
| 16 | 007-03-079708 | 007 | 2025-08-01 15:49 | 10 | C0003 | L0002 | 7 | 1 | 10 | Largest single transaction, lb | 30 |   |   |
| 17 | 007-04-079763 | 007 | 2025-08-01 16:13 | 10 | C0004 | L0003 | 8 | 1 | 10 | Transactions over 30 lb | 0 |   |   |
| 20 | 007-05-079766 | 007 | 2025-08-01 17:35 | 10 | C0005 | L0004 | 9 | 1 | 10 | Visits | 5314 | 951 | 4363 |
| 23 | 007-03-079812 | 007 | 2025-08-01 18:16 | 30 | C0006 |   | 10 | 1 | 50 | Visits over 30 lb | 680 | 409 | 271 |
| 24 | 007-03-079827 | 007 | 2025-08-01 18:19 | 20 | C0006 |   | 10 | 0 | 0 | Visits of 30 lb or more | 1671 | 695 | 976 |
| 26 | 007-01-079871 | 007 | 2025-08-01 19:19 | 30 | C0007 |   | 12 | 1 | 30 | Visits of 50 lb or more | 471 | 292 | 179 |
| 30 | 007-02-079878 | 007 | 2025-08-02 09:50 | 10 | C0008 |   | 13 | 1 | 10 | Share of visits over 30 lb | 0.128 | 0.4301 | 0.0621 |
| 36 | 007-06-079910 | 007 | 2025-08-02 12:06 | 20 | C0009 | L0005 | 14 | 1 | 20 | Limit avoided (over 30 / 30 or more) | 0.4069 | 0.5885 | 0.2777 |
| 38 | 007-01-079939 | 007 | 2025-08-02 13:42 | 30 | C0010 |   | 15 | 1 | 60 | Average lb per visit | 22.0211 |   |   |
| 39 | 007-01-079981 | 007 | 2025-08-02 13:47 | 30 | C0010 |   | 15 | 0 | 0 | Largest visit, lb | 100 |   |   |
| 44 | 007-04-080031 | 007 | 2025-08-02 15:48 | 30 | C0011 | L0006 | 17 | 1 | 30 | Lines with no card or loyalty ID | 307 |   |   |
| 45 | 007-03-080049 | 007 | 2025-08-02 15:55 | 20 | C0012 | L0007 | 18 | 1 | 20 |   |   |   |   |
| 46 | 007-06-080060 | 007 | 2025-08-02 16:06 | 20 | C0013 | L0008 | 19 | 1 | 80 | A floor: cash with no loyalty ID, split cards and family members |   |   |   |
| 47 | 007-06-080109 | 007 | 2025-08-02 16:09 | 30 | C0013 |   | 19 | 0 | 0 | paying apart cannot be joined. Outage days (24-25 Jan, 28-30 May 2026) are inferred from sales and the log. |   |   |   |
| 48 | 007-06-080132 | 007 | 2025-08-02 16:10 | 30 | C0013 |   | 19 | 0 | 0 |   |   |   |   |
| 58 | 007-04-080188 | 007 | 2025-08-03 10:10 | 10 | C0014 | L0009 | 22 | 1 | 10 | Pounds leaving per visit |   |   |   |
| 59 | 007-02-080221 | 007 | 2025-08-03 10:27 | 10 | C0015 |   | 23 | 1 | 10 | lb per visit | Visits | Share |   |
| 61 | 007-05-080275 | 007 | 2025-08-03 12:03 | 10 | C0016 | L0010 | 24 | 1 | 10 | 10 | 2319 | 0.4364 |   |
| 62 | 007-01-080307 | 007 | 2025-08-03 12:05 | 10 |   |   | 25 | 1 | 10 | 20 | 1324 | 0.2492 |   |
| 65 | 007-06-080340 | 007 | 2025-08-03 12:42 | 20 | C0017 |   | 26 | 1 | 20 | 30 | 991 | 0.1865 |   |
| 66 | 007-04-080396 | 007 | 2025-08-03 13:19 | 30 | C0018 |   | 27 | 1 | 60 | 40 | 209 | 0.0393 |   |
| 67 | 007-04-080439 | 007 | 2025-08-03 13:24 | 30 | C0018 |   | 27 | 0 | 0 | 50 | 166 | 0.0312 |   |
| 71 | 007-06-080468 | 007 | 2025-08-03 14:36 | 20 |   | L0011 | 29 | 1 | 20 | 60 | 204 | 0.0384 |   |
| 72 | 007-02-080498 | 007 | 2025-08-03 14:36 | 30 | C0019 | L0012 | 30 | 1 | 30 | 80 | 69 | 0.013 |   |
| 76 | 007-03-080530 | 007 | 2025-08-03 16:19 | 10 | C0020 |   | 31 | 1 | 10 | 100 | 32 | 0.006 |   |
| 83 | 007-05-080569 | 007 | 2025-08-03 19:17 | 30 | C0021 |   | 32 | 1 | 40 | Check: adds to all visits | OK |   |   |
| 84 | 007-05-080598 | 007 | 2025-08-03 19:22 | 10 | C0021 |   | 32 | 0 | 0 |   |   |   |   |
| 86 | 007-02-080654 | 007 | 2025-08-04 09:09 | 10 | C0022 |   | 34 | 1 | 10 |   |   |   |   |
| 95 | 007-03-080697 | 007 | 2025-08-04 17:58 | 20 | C0023 |   | 35 | 1 | 20 |   |   |   |   |
| 100 | 007-04-080719 | 007 | 2025-08-05 09:36 | 30 | C0024 | L0013 | 36 | 1 | 30 |   |   |   |   |
| 104 | 007-02-080738 | 007 | 2025-08-05 14:50 | 10 | C0025 |   | 37 | 1 | 10 |   |   |   |   |
| 105 | 007-01-080780 | 007 | 2025-08-05 16:06 | 10 | C0026 | L0014 | 38 | 1 | 10 |   |   |   |   |
| 106 | 007-02-080811 | 007 | 2025-08-05 16:25 | 30 | C0027 |   | 39 | 1 | 30 |   |   |   |   |
| 118 | 007-04-080827 | 007 | 2025-08-06 16:46 | 30 | C0028 | L0015 | 40 | 1 | 60 |   |   |   |   |
| 119 | 007-04-080886 | 007 | 2025-08-06 16:51 | 30 | C0028 | L0015 | 40 | 0 | 0 |   |   |   |   |
| 122 | 007-02-080919 | 007 | 2025-08-06 19:27 | 20 | C0029 |   | 42 | 1 | 20 |   |   |   |   |
| 125 | 007-05-080974 | 007 | 2025-08-07 10:21 | 30 | C0030 | L0016 | 43 | 1 | 30 |   |   |   |   |
| 137 | 007-02-081000 | 007 | 2025-08-08 09:42 | 10 | C0031 | L0017 | 44 | 1 | 10 |   |   |   |   |
| 144 | 007-03-081027 | 007 | 2025-08-08 12:14 | 20 | C0032 |   | 45 | 1 | 20 |   |   |   |   |
| 153 | 007-04-081064 | 007 | 2025-08-08 15:47 | 20 | C0033 |   | 46 | 1 | 50 |   |   |   |   |
| 154 | 007-02-081067 | 007 | 2025-08-08 15:53 | 30 | C0033 |   | 46 | 0 | 0 |   |   |   |   |
| 161 | 007-05-081078 | 007 | 2025-08-09 09:29 | 10 | C0034 |   | 48 | 1 | 10 |   |   |   |   |
| 163 | 007-04-081114 | 007 | 2025-08-09 09:39 | 10 | C0035 | L0018 | 49 | 1 | 10 |   |   |   |   |
| 164 | 007-05-081124 | 007 | 2025-08-09 09:50 | 20 |   |   | 50 | 1 | 20 |   |   |   |   |
| 168 | 007-03-081154 | 007 | 2025-08-09 11:46 | 30 | C0036 | L0019 | 51 | 1 | 40 |   |   |   |   |
| 169 | 007-02-081208 | 007 | 2025-08-09 11:48 | 10 | C0036 |   | 51 | 0 | 0 |   |   |   |   |
| 170 | 007-02-081262 | 007 | 2025-08-09 15:03 | 10 | C0037 | L0020 | 53 | 1 | 10 |   |   |   |   |
| 171 | 007-06-081315 | 007 | 2025-08-09 15:05 | 10 | C0038 |   | 54 | 1 | 10 |   |   |   |   |
| 173 | 007-03-081332 | 007 | 2025-08-09 15:33 | 30 |   | L0021 | 55 | 1 | 40 |   |   |   |   |
| 174 | 007-03-081335 | 007 | 2025-08-09 15:35 | 10 |   | L0021 | 55 | 0 | 0 |   |   |   |   |
| 177 | 007-03-081347 | 007 | 2025-08-09 17:23 | 10 | C0039 | L0022 | 57 | 1 | 10 |   |   |   |   |
| 178 | 007-02-081369 | 007 | 2025-08-09 17:49 | 10 |   | L0023 | 58 | 1 | 10 |   |   |   |   |
| 183 | 007-05-081392 | 007 | 2025-08-10 11:04 | 10 | C0040 |   | 59 | 1 | 10 |   |   |   |   |
| 184 | 007-02-081397 | 007 | 2025-08-10 12:38 | 20 | C0041 | L0024 | 60 | 1 | 20 |   |   |   |   |
| 187 | 007-03-081435 | 007 | 2025-08-10 14:31 | 30 | C0042 |   | 61 | 1 | 50 |   |   |   |   |

… (6,070 more rows in the original file)

**Sheet: Trips\_Surveyed**

| Peak CO2 on each surveyed trip - as surveyed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one survey respondent: their vehicle, container, drive and wait. Each block asks what the peak would be if they carried that many pounds. Wait first, then drive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ice air F |   | 90 | Cooler ratio | 0.5943 | Stopped in traffic | 0 |   |   |   |   |   |   |   |   |   |
| Resp | File row | Container | Vehicle | Position | Air | Drive min | Wait min | Interior ft3 | k off | k recirc idle | k outside idle | k recirc drive | k outside drive | Where | Cooler ratio |
| 1001 | 2 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1002 | 3 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1003 | 4 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 14 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1004 | 5 | Left in store bag | Car | Back seat or floor | Not sure | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1005 | 6 | Left in store bag | Pickup | Truck bed | Not sure | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1006 | 7 | Left in store bag | Pickup | Truck bed | Recirculate or MAX A/C | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1007 | 8 | Own cooler | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 14 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1008 | 9 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1009 | 10 | Own cooler | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.5943 |
| 1010 | 11 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 15 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1011 | 12 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1012 | 13 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1013 | 14 | Left in store bag | Car | Trunk | Fan and A/C off | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1014 | 15 | Own cooler | Car | Back seat or floor | Fan and A/C off | 12 | 15 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.5943 |
| 1015 | 16 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 35 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1016 | 17 | Own cooler | Car | Back seat or floor | Window(s) open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.5943 |
| 1017 | 18 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1018 | 19 | New cooler bought today | SUV / van / hatchback | Cargo area behind seats | Fan and A/C off | 45 | 5 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1019 | 20 | Own cooler | SUV / van / hatchback | Front seat or floor | Outside air / vents open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1020 | 21 | Left in store bag | Car | Trunk | Window(s) open | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1021 | 22 | Own cooler | Car | Back seat or floor | Not sure | 3 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.5943 |
| 1022 | 23 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1023 | 24 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1024 | 25 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1025 | 26 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1026 | 27 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1027 | 28 | Own cooler | Pickup | Truck bed | Outside air / vents open | 13 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.5943 |
| 1028 | 29 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 13 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1029 | 30 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 14 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1030 | 31 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 9 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1031 | 32 | Own cooler | Pickup | Truck bed | Window(s) open | 11 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.5943 |
| 1032 | 33 | Left in store bag | Car | Back seat or floor | Window(s) open | 15 | 10 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1033 | 34 | Own cooler | Car | Trunk | Outside air / vents open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 0.5943 |
| 1034 | 35 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1035 | 36 | Own cooler | Pickup | Back seat or floor | Outside air / vents open | 9 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 0.5943 |
| 1036 | 37 | Left in store bag | Car | Front seat or floor | Not sure | 20 | 5 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1037 | 38 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 40 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1038 | 39 | Left in store bag | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 40 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1039 | 40 | Left in store bag | SUV / van / hatchback | Back seat or floor | Fan and A/C off | 12 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1040 | 41 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1041 | 42 | Left in store bag | Pickup | Back seat or floor | Recirculate or MAX A/C | 10 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1042 | 43 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 8 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1043 | 44 | Left in store bag | Car | Front seat or floor | Not sure | 6 | 5 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1044 | 45 | Left in store bag | SUV / van / hatchback | Front seat or floor | Window(s) open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1045 | 46 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1046 | 47 | Left in store bag | Pickup | Back seat or floor | Not sure | 10 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1047 | 48 | Own cooler | Pickup | Truck bed | Window(s) open | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.5943 |
| 1048 | 49 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 15 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1049 | 50 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 45 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1050 | 51 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 15 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.5943 |
| 1051 | 52 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1052 | 53 | New cooler bought today | Car | Front seat or floor | Not sure | 30 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.5943 |
| 1053 | 54 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 15 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1054 | 55 | Left in store bag | Car | Trunk | Not sure | 25 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1055 | 56 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1056 | 57 | Left in store bag | Pickup | Back seat or floor | Outside air / vents open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |

… (317 more rows and more columns in the original file)

**Sheet: Trips\_Low**

| Peak CO2 on each surveyed trip - low case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one survey respondent: their vehicle, container, drive and wait. Each block asks what the peak would be if they carried that many pounds. Wait first, then drive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ice air F |   | 75 | Cooler ratio | 0.3905 | Stopped in traffic | 0 |   |   |   |   |   |   |   |   |   |
| Resp | File row | Container | Vehicle | Position | Air | Drive min | Wait min | Interior ft3 | k off | k recirc idle | k outside idle | k recirc drive | k outside drive | Where | Cooler ratio |
| 1001 | 2 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1002 | 3 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1003 | 4 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 14 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1004 | 5 | Left in store bag | Car | Back seat or floor | Not sure | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1005 | 6 | Left in store bag | Pickup | Truck bed | Not sure | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1006 | 7 | Left in store bag | Pickup | Truck bed | Recirculate or MAX A/C | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1007 | 8 | Own cooler | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 14 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1008 | 9 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1009 | 10 | Own cooler | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.3905 |
| 1010 | 11 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 15 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1011 | 12 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1012 | 13 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1013 | 14 | Left in store bag | Car | Trunk | Fan and A/C off | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1014 | 15 | Own cooler | Car | Back seat or floor | Fan and A/C off | 12 | 15 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.3905 |
| 1015 | 16 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 35 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1016 | 17 | Own cooler | Car | Back seat or floor | Window(s) open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.3905 |
| 1017 | 18 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1018 | 19 | New cooler bought today | SUV / van / hatchback | Cargo area behind seats | Fan and A/C off | 45 | 5 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1019 | 20 | Own cooler | SUV / van / hatchback | Front seat or floor | Outside air / vents open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1020 | 21 | Left in store bag | Car | Trunk | Window(s) open | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1021 | 22 | Own cooler | Car | Back seat or floor | Not sure | 3 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.3905 |
| 1022 | 23 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1023 | 24 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1024 | 25 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1025 | 26 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1026 | 27 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1027 | 28 | Own cooler | Pickup | Truck bed | Outside air / vents open | 13 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.3905 |
| 1028 | 29 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 13 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1029 | 30 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 14 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1030 | 31 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 9 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1031 | 32 | Own cooler | Pickup | Truck bed | Window(s) open | 11 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.3905 |
| 1032 | 33 | Left in store bag | Car | Back seat or floor | Window(s) open | 15 | 10 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1033 | 34 | Own cooler | Car | Trunk | Outside air / vents open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 0.3905 |
| 1034 | 35 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1035 | 36 | Own cooler | Pickup | Back seat or floor | Outside air / vents open | 9 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 0.3905 |
| 1036 | 37 | Left in store bag | Car | Front seat or floor | Not sure | 20 | 5 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1037 | 38 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 40 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1038 | 39 | Left in store bag | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 40 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1039 | 40 | Left in store bag | SUV / van / hatchback | Back seat or floor | Fan and A/C off | 12 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1040 | 41 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1041 | 42 | Left in store bag | Pickup | Back seat or floor | Recirculate or MAX A/C | 10 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1042 | 43 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 8 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1043 | 44 | Left in store bag | Car | Front seat or floor | Not sure | 6 | 5 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1044 | 45 | Left in store bag | SUV / van / hatchback | Front seat or floor | Window(s) open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 1 |
| 1045 | 46 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1046 | 47 | Left in store bag | Pickup | Back seat or floor | Not sure | 10 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1047 | 48 | Own cooler | Pickup | Truck bed | Window(s) open | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 0.3905 |
| 1048 | 49 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 15 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1049 | 50 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 45 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1050 | 51 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 15 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 3.004 | 22.1119 | Cabin | 0.3905 |
| 1051 | 52 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Outside | 1 |
| 1052 | 53 | New cooler bought today | Car | Front seat or floor | Not sure | 30 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 0.3905 |
| 1053 | 54 | Left in store bag | Pickup | Back seat or floor | Window(s) open | 15 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |
| 1054 | 55 | Left in store bag | Car | Trunk | Not sure | 25 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Trunk | 1 |
| 1055 | 56 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 3.4997 | 27.902 | Cabin | 1 |
| 1056 | 57 | Left in store bag | Pickup | Back seat or floor | Outside air / vents open | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 3.2091 | 24.3871 | Cabin | 1 |

… (317 more rows and more columns in the original file)

**Sheet: Trips\_High**

| Peak CO2 on each surveyed trip - high case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one survey respondent: their vehicle, container, drive and wait. Each block asks what the peak would be if they carried that many pounds. Wait first, then drive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ice air F |   | 100 | Cooler ratio | 0.8814 | Stopped in traffic | 0.5 |   |   |   |   |   |   |   |   |   |
| Resp | File row | Container | Vehicle | Position | Air | Drive min | Wait min | Interior ft3 | k off | k recirc idle | k outside idle | k recirc drive | k outside drive | Where | Cooler ratio |
| 1001 | 2 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Outside air / vents open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1002 | 3 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1003 | 4 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 14 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1004 | 5 | Left in store bag | Car | Back seat or floor | Not sure | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 1 |
| 1005 | 6 | Left in store bag | Pickup | Truck bed | Not sure | 20 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 2.456 | 18.6998 | Outside | 1 |
| 1006 | 7 | Left in store bag | Pickup | Truck bed | Recirculate or MAX A/C | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 2.456 | 18.6998 | Outside | 1 |
| 1007 | 8 | Own cooler | SUV / van / hatchback | Front seat or floor | Recirculate or MAX A/C | 14 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1008 | 9 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1009 | 10 | Own cooler | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 0.8814 |
| 1010 | 11 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Not sure | 11 | 15 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1011 | 12 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1012 | 13 | Left in store bag | Car | Back seat or floor | Fan and A/C off | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 1 |
| 1013 | 14 | Left in store bag | Car | Trunk | Fan and A/C off | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Trunk | 1 |
| 1014 | 15 | Own cooler | Car | Back seat or floor | Fan and A/C off | 12 | 15 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 0.8814 |
| 1015 | 16 | Own cooler | SUV / van / hatchback | Cargo area behind seats | Recirculate or MAX A/C | 35 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1016 | 17 | Own cooler | Car | Back seat or floor | Window(s) open | 20 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 0.8814 |
| 1017 | 18 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Window(s) open | 30 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1018 | 19 | New cooler bought today | SUV / van / hatchback | Cargo area behind seats | Fan and A/C off | 45 | 5 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1019 | 20 | Own cooler | SUV / van / hatchback | Front seat or floor | Outside air / vents open | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1020 | 21 | Left in store bag | Car | Trunk | Window(s) open | 13 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Trunk | 1 |
| 1021 | 22 | Own cooler | Car | Back seat or floor | Not sure | 3 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 0.8814 |
| 1022 | 23 | Left in store bag | Car | Back seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 1 |
| 1023 | 24 | Own cooler | SUV / van / hatchback | Back seat or floor | Outside air / vents open | 25 | 10 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 0.8814 |
| 1024 | 25 | Left in store bag | SUV / van / hatchback | Cargo area behind seats | Not sure | 20 | 0 | 145.6 | 0.3508 | 1.5944 | 11.4816 | 2.2992 | 16.7967 | Cabin | 1 |
| 1025 | 26 | Left in store bag | Pickup | Truck bed | Outside air / vents open | 25 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 2.456 | 18.6998 | Outside | 1 |
| 1026 | 27 | Left in store bag | Car | Front seat or floor | Outside air / vents open | 15 | 0 | 94 | 0.4461 | 1.8867 | 15.0576 | 2.6932 | 21.4798 | Cabin | 1 |
| 1027 | 28 | Own cooler | Pickup | Truck bed | Outside air / vents open | 13 | 0 | 132.3 | 0.3999 | 1.7028 | 13.0124 | 2.456 | 18.6998 | Outside | 0.8814 |

… (the rest is in the original file)

## Dry\_Ice\_Misuse\_Evaluation.docx

[Open the file](output/Dry_Ice_Misuse_Evaluation.docx) · Word document, 381 KB

To: Glenda Webb, Director of Product Safety, Pecan Row Markets From: Astrid Bergstrom, Product Safety Engineer, Oak Cliff Ice & Carbonic Co. 28 August 2026

| **Answer: sign with a changed limit.** Replace “50 lb per transaction” with **10 lb (one bag) in any one vehicle’s cabin**. Section 4 of the Terms has to be rewritten at the same time, because five of its seven safety statements are wrong. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Pecan Row plans to sell dry ice from self-serve chests in all 38 stores from 1 October 2026. Draft Program Terms v3 would raise the limit from 30 lb to 50 lb a sale.

**Why 50 lb is not safe.** Dry ice turns into carbon dioxide gas. In a closed vehicle the gas builds up. People get a headache and breathe hard, then become confused, then pass out. The vehicle test behind the Terms measured only oxygen, and oxygen still looks acceptable when carbon dioxide is already dangerous.

With the A/C on MAX, which reuses the cabin air, 50 lb in a compact car passes the danger line in about **8 minutes**. The danger line is 4 %, the level the US government’s worker-safety institute lists as immediately dangerous to life or health. With the vents on outside air the gas is swept out, but many customers do not drive that way.

(picture: Bar chart. 10 lb 2.8 percent, 20 lb 4.5 percent, 30 lb 5.9 percent, 50 lb 8.4 percent, against a danger line at 4 percent.)

Figure 1. Carbon dioxide in a compact car after a 30-minute ride, A/C on MAX. Calculated; the same calculation matched five lab runs in larger vehicles.

- **It has already happened.** In two years, eight callers to Oak Cliff described people falling ill in a vehicle with our ice. None was recorded as caused by the ice. In May one driver pulled onto the shoulder of I-635 and passed out. Pecan Row’s till records show 60 lb sold on his card in two receipts.

- **How often.** At 50 lb, about 2,500 trips a year across 38 stores would pass the danger line. The evidence allows anything from 500 to 10,600. If every customer kept to 10 lb, the figure would be about 70, and at most about 660. These are trips in dangerous air, not a forecast of injuries.

- **A register limit is not enough.** In the pilot, 680 of 5,314 store visits (13 %) took home 40 to 100 lb by splitting receipts. The 10 lb must be counted per vehicle, not per receipt. If your stores cannot do that, my answer becomes “don’t sign”.

- **What 10 lb does not prevent.** One bag in a parked compact with the engine off passes the danger line in about 22 minutes. Nor does it stop burns, bottles that burst, or gas collecting in a small room.

- **How sure I am.** Very sure that 50 lb is dangerous in a closed vehicle on MAX A/C or with the engine off. Fairly sure of the 10 lb figure, which is calculated because the compact was never tested with ice in it. Not sure how many trips, which is why I give a range.

#### 1. How to read this report

I used the ten files you sent and rebuilt the calculations in the workbook that comes with this report (Dry_Ice_Misuse_Calculations.xlsx). Sources are cited by the short names below, with the page, sheet or file row. “WB” is a workbook sheet. “Own knowledge” marks published sources that were not in the files. I quote those from memory, and your consultant should check them against the originals.

**BTL-26**: Blackland vehicle test, April 2026 (PDF page or run-data row). **BTL-23**: Blackland cabin air exchange, 2023. **Trials**: Oak Cliff weight-loss trials, June 2026. **Log**: Oak Cliff contact log. **POS**: pilot sales file. **Survey**: TS-2619 customer survey. **PDS-110**: Oak Cliff data sheet. **CG-45**: Caprock cooler specification. **Terms**: PT-26-031 v3.

Oak Cliff makes this product and stands to gain from the program. Some of what follows goes against our own data sheet and our own contact log.

| **Carbon dioxide in air**          | **What it means**                                           | **Source (own knowledge)**         |
|------------------------------------|-------------------------------------------------------------|------------------------------------|
| 0.5 %                              | Workplace limit for an 8-hour day                           | OSHA, 29 CFR 1910.1000, Table Z-1  |
| 3 %                                | Workplace limit for 15 minutes. Headache and hard breathing | NIOSH and ACGIH short-term limits  |
| **4 %: the danger line used here** | Immediately dangerous to life or health                     | NIOSH IDLH, 40,000 ppm             |
| 7 to 10 %                          | Unconscious or near it within a few minutes                 | US EPA 430-R-00-002 (2000), App. B |

These levels were set for healthy working adults. Children, older people and anyone with heart or lung disease may be affected sooner. I have no figure for how much sooner.

#### 2. The misuses to expect, ranked

Ranked by worst believable outcome first, then by how often the evidence says it happens. Survey shares are what 372 pilot customers said they would do.

| **Misuse**                                                                   | **What it does, and to whom**                                                                                                                                                                                                                                                                 | **How much ice**                                                     | **How fast**                                                                                                              | **How sure**                                                              |
|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| **1. Carried in a closed cabin, or people wait in a parked vehicle with it** | Carbon dioxide poisoning of everyone aboard. The driver can pass out, which puts other road users at risk. 8 contacts, 1 loss of consciousness (Log rows 5, 17, 50, 59, 79, 91, 100, 107). 75 % ride with it in the cabin or open cargo area; 14 % have someone wait with it (Survey Q4, Q7). | 20 lb on MAX A/C. 10 lb if parked with the engine off.               | 50 lb, compact, MAX: 8 min to 4 %. 10 lb, parked: 22 min (WB Cabin).                                                      | **High.** Calculation matches five lab runs. Compact not tested with ice. |
| **2. Used or stored in a small closed room, tent or walk-in**                | Same poisoning. Child of 7 collapsed in a bathroom fog party (Log row 16). Tent, walk-in and bedroom closet cases (rows 45, 76, 94). 6 % will keep it in a bedroom or closet, 5 % in a bathroom or laundry (Survey Q10).                                                                      | 10 lb in warm water. 30 lb in paper bags overnight in a bedroom.     | Bathroom: about 4 % after 1 min, 15 % after 5 (Trials T-10; WB OtherMisuse). Bedroom, 30 lb in bags: 4 % in 4 to 5 hours. | **Medium to high.** Gas rate measured. Room sizes and air change assumed. |
| **3. Sealed in a bottle, jug or tumbler, or a cooler taped shut**            | Bursts. Eye and face injury, cuts, hearing. 7 contacts; one ER visit for an eye injury, one hand needing 4 stitches (Log rows 8, 19, 36, 49, 65, 84, 97). 16 % say they will put some in a screw-on or clamp-down container (Survey Q11).                                                     | Two pellets, about 17 g, in a 20 oz tumbler can reach about 240 psi. | Not measured. The taped cooler let go after about an hour (Log row 97).                                                   | **High** that it bursts. **Low** on timing and on how many are hurt.      |
| **4. Swallowed or put in the mouth**                                         | Burns to mouth, throat or stomach; gas in the stomach; broken tooth. 3 contacts, 1 taken to hospital, 1 child (Log rows 20, 67, 86).                                                                                                                                                          | One pellet, 6 to 11 g (PDS-110 p.1).                                 | Seconds.                                                                                                                  | **Medium.** Real cases, few of them.                                      |
| **5. Touched with bare skin**                                                | Cold burn, mostly fingers. The most common injury: 26 contacts, 1 urgent care visit (Log code “Cold burn”, less row 67; row 41). Several were small children.                                                                                                                                 | One pellet, at −109 F.                                               | Seconds.                                                                                                                  | **High** that it happens often. Usually minor.                            |
| **6. Set on or tipped into household surfaces**                              | Property only: cracked counter, toilet, glass shelf and tub; split drain; curled floor; freezer faults. 8 contacts (Log rows 10, 25, 39, 58, 70, 82, 95, 104).                                                                                                                                | One bag or less.                                                     | Minutes to overnight.                                                                                                     | **Medium.** Callers’ accounts only.                                       |

“Contacts” are calls and messages from all Oak Cliff customers over 24 months. They show that a thing happens. They cannot give a rate for most customers, who never call. Three illness contacts were probably not caused by the ice: one man had not yet been served, one carried it in an open truck bed, and one was outdoors all afternoon (Log rows 54, 57, 102).

Our own data sheet steers people toward two of these. PDS-110 p.1 suggests 5 to 10 lb in warm water for fog, and 30 to 50 lb for a “drive home”. Oak Cliff needs to correct it.

#### 3. The ride home

##### What the vehicle test shows when read for carbon dioxide

The scope letter asked for oxygen only (BTL-26 p.1, section 2). Carbon dioxide takes the place of all the air, not just the oxygen. Each 1 % of it lowers the oxygen reading by only about 0.2 %. By the time oxygen falls to the 19.5 % pass mark, carbon dioxide is at **6.8 %**. A vehicle can therefore pass the test at a level that is immediately dangerous.

Converted this way, three of the five “passing” runs went over 4 %. Run 3 (50 lb, SUV, MAX A/C) passed it at 16 minutes and stood at 5.5 % at 30, still rising (run data rows 54–84). Run 5 (50 lb, engine off) passed it at 11 minutes and was then stopped (rows 116–128). Run 4 (30 lb, pickup) passed it at 29 minutes (rows 85–115). Analyzer accuracy of 0.1 % oxygen is worth about 0.5 % carbon dioxide, so the minute is uncertain, but the 5.5 % in Run 3 is not close. The technician’s “sharp, sour smell” at the rear door (BTL-26 p.2) suggests more gas near the ice than at the driver’s headrest, the only place measured.

(picture: Two line charts of carbon dioxide against time.)

Figure 2. Left: lab runs converted to carbon dioxide, with the calculation laid over them. Right: the same calculation for a compact. WB ModelCheck and Cabin.

The lines in Figure 2 were not fitted to the dots. They use air-change rates I worked out from the 2023 tracer runs (BTL-23, Decay rows 2–178; the lab reduced only three of the 15) and ice loss from the June trials. The typical miss is under 0.1 percentage point.

##### At 50 lb

Each cell gives carbon dioxide at 30 minutes / minutes to 4 % / minutes to 7 %.

| **50 lb in bags**             | **Compact sedan (94 ft³)** | **Midsize SUV (146 ft³)** | **Crew cab pickup (132 ft³)** |
|-------------------------------|----------------------------|---------------------------|-------------------------------|
| MAX A/C, moving at 35 mph     | 8.4 % / 8 / 19             | 6.1 % / 14 / 48           | 6.4 % / 12 / 40               |
| MAX A/C, stopped in traffic   | 11.4 % / 7 / 14            | 8.0 % / 12 / 24           | 8.6 % / 10 / 22               |
| Parked, engine off            | 15.6 % / 7 / 12            | 10.6 % / 10 / 19          | 11.5 % / 9 / 17               |
| Outside air, moving at 35 mph | 1.3 % / never / never      | 1.1 % / never / never     | 1.1 % / never / never         |
| Outside air, stopped          | 2.5 % / never / never      | 2.1 % / never / never     | 2.0 % / never / never         |

The air setting decides the outcome. On outside air the gas is swept out. On MAX, on recirculate or with the engine off, 50 lb passes the danger line in every vehicle in 7 to 14 minutes. Assumes 90 F around the ice and two people aboard (WB Cabin tables 1, 2 and 4).

##### The figure: 10 lb

**No more than 10 lb of dry ice in any one vehicle’s cabin.** It is the largest whole-bag load that stays under 4 % in the worst vehicle tested, on MAX A/C at 35 mph, for a ride of any length. The exact result is 13 lb for the compact, 20 lb for the SUV and 19 lb for the pickup; bags come in tens. At 20 lb the compact reaches 4 % in 23 minutes (WB Cabin section 6).

I chose 4 % as the line because crossing it is an emergency. The stricter 3 % line, held for a ride of any length, would allow 8 lb in the compact, which is less than a bag. One bag keeps the compact under 3 % for about 37 minutes; 19 % of surveyed drives last 30 minutes or more, and 6 % last 45 or more (Survey Q6).

[TABLE]

Count the trunk as cabin. No one has tested whether a sedan trunk leaks into the seats, and 12 % of customers use it (Survey Q4). An open pickup bed can be left out of the limit. Do not allow more for ice in a cooler: 10 lb in a hot Outfitter 45 lost 1.04 lb in the first hour, against 1.18 lb in a bag at the same temperature (Trials T-08, T-02).

##### Does this fit what people reported?

[TABLE]

The symptoms fit the calculated levels, and people recovered within minutes of fresh air (Log rows 5, 50, 91). That pattern fits carbon dioxide better than heat. It is not proof: no one measured the air, and I assume all 60 lb was in the car.

#### 4. How many trips a year

I ran each of the 372 survey trips through the same calculation, with each customer’s own vehicle, container, air setting, drive and wait. I then scaled the result to the 49,200 store visits that 52,000 transactions imply (Terms section 5; WB TripCount).

**As surveyed** takes the answers as given, with 30 lb buyers moving up to 50 lb. **Low** assumes a mild day, outside air for everyone who was unsure or had the fan off, engines left running while parked, and pilot-size purchases. **High** assumes 100 F, half the drive spent stopped, MAX A/C for the unsure and for half of those on outside air, engines off while parked, trunks counted as cabin, and forecast pounds met in full.

| **Trips a year past 4 %, 38 stores**            | **Low** | **As surveyed** | **High**   |
|-------------------------------------------------|---------|-----------------|------------|
| **Terms v3 as written, 50 lb**                  | **500** | **2,500**       | **10,600** |
| Limit 30 lb, nobody over                        | 360     | 1,400           | 7,600      |
| Limit 20 lb, nobody over                        | 150     | 700             | 5,100      |
| **Limit 10 lb, nobody over**                    | **0**   | **70**          | **660**    |
| Limit 10 lb, but split as often as in the pilot | 200     | 820             | 3,900      |

At 50 lb, about 620 of those trips (110 to 4,200) would pass 7 %, where people can pass out within minutes. These are trips where the air becomes dangerous. They are not deaths or injuries, and I have no evidence that would turn one into the other.

(picture: Bar chart of drivers. Pounds carried has the widest range, 70 to 2,820 trips.)

Figure 3. What moves the number, changing one thing at a time from the as-surveyed 50 lb case. WB TripCount section 4.

**Pounds carried matters most**, and it is the only driver the Terms control. The next group is all about air: heat and traffic, what the 21 % of “not sure” drivers do, and whether drivers use MAX in summer. The survey ran in February and March at 41 to 74 F (Survey, Questionnaire row 18), so I expect the as-surveyed figure to be low for a Texas summer. I cannot say by how much.

**Check against real calls.** In the pilot year, five Pecan Row customers reported illness in a vehicle, from 5,314 visits (Log rows 59, 79, 91, 100, 107). At the same rate the program would bring about 46 such calls a year (95 % range 15 to 108). That is a floor. The calculation gives about 210 trips past 4 % in the pilot year, so if it is right, about 1 in 40 led to a call.

**Limits of the count.** One survey respondent stands for about 130 trips a year, so the 10 lb figure of 70 rests on a single person and should be read as “few, not zero”. Open-window trips were left out. Trunk trips count only in the High case.

#### 5. Section 4 of the Terms, paragraph by paragraph

| **Paragraph**                                                                           | **Stands?**        | **Why**                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------------------------------------------------------------------------------------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.1** Vehicle test: 50 lb can be carried home without harm                            | **No**             | The oxygen figures are reported correctly; the lowest was 19.77 % (run data row 84). The conclusion does not follow. The test measured the wrong gas, and three of five runs passed 4 % carbon dioxide. The compact was “not available and is not covered”, and run lengths were set “not by when the readings settled” (BTL-26 p.1). The pickup never carried 50 lb.                                                                                      |
| **4.2** Rate of gas: no more than 0.4 lb an hour                                        | **No**             | 50 lb in our bags lost 3.48 lb in the first hour at 75 F and 4.02 lb at 100 F (Trials T-04, T-05, rows 5–11), about 9 to 10 times the figure. The 5 to 10 lb a day is from 50 lb blocks in a foam chest, 2011 (PDS-110 p.1). The error starts in our data sheet.                                                                                                                                                                                           |
| **4.3** An airtight cooler keeps gas out of the cabin                                   | **No**             | It cannot be airtight with dry ice in it. The vendor’s own check lifts the lid at 0.3 to 0.4 psi (CG-45 p.1). Gas hissed from the gasket as soon as it was latched (Trials T-06 rows 5 and 11; T-07 row 7). A cool cooler slows the gas; a hot one much less. With 30 lb on MAX, a compact reaches 2.4 % and 3.9 % at 30 min (WB Cabin section 10). Tape or strap it shut and it can burst (Log row 97).                                                   |
| **4.4** No transaction over 30 lb, so the register limit controls what a customer takes | **No**             | The first half is true: the largest of 6,127 sales was 30 lb. The second half is not. Joined by card or loyalty ID within 30 minutes, 680 of 5,314 visits took 40 to 100 lb, and 43 % did on the five power-failure days (WB Visits; I infer the days, 24–25 January and 28–30 May, from sales and the log). Customers say so (Log rows 62, 96). 26 of 372 survey buyers had four bags or more. These are minimums; cash and shared purchases do not show. |
| **4.5** Contact history: no serious injury, no vehicle illness put down to the product  | **No**             | Cold burn is the most common injury; that part is right. But seven contacts needed medical care, including a driver who passed out, a collapsed child, an eye injury and a swallowed piece (Log rows 91, 16, 49, 20). “Not put down to the product” describes how our staff coded the calls, not what happened. All eight vehicle illnesses are filed as heat, other, general question or product quality.                                                 |
| **4.6** Outside air, fan on, moving: 50 lb does not reach a harmful level               | **Yes**            | Run 1 levelled off at about 1.0 % (run data rows 2–32). The compact works out at 1.3 %. Both are far below 3 %. It stands only for those three conditions, and you cannot count on them: 15 % of customers said recirculate or MAX, 12 % fan off and 21 % were not sure (Survey Q5).                                                                                                                                                                       |
| **4.7** 30 lb in a latched cooler overnight in a 1,100 ft³ bedroom                      | **Yes, as worded** | About 1.2 % after 8 hours, using measured loss (Trials T-06) and an assumed 0.3 air changes an hour. A fully sealed room, the worst case, would reach 3.5 %: over the 3 % line, under 4 %. It does not carry over to ice in bags: the same 30 lb gives 4.2 % and 60 lb gives 7.2 % (WB OtherMisuse section 1). No bedroom has been measured.                                                                                                               |

One related point: section 3.2 calls the 30 lb limit the most common pilot complaint. Our log holds three such contacts in all (rows 62, 81, 96). If Pecan Row has its own record, I have not seen it.

#### 6. My answer

**Sign with a changed limit: 10 lb.** Three changes go together.

1.  **Section 3.1.** Suggested wording: “No more than 10 lb of dry ice (one bag) may ride in the cabin of any one vehicle, and no more than that will be sold per vehicle per visit, counted across all receipts and all members of the party. The cabin includes any open cargo area and the trunk. Ice that rides in an open truck bed is not counted.”

2.  **Section 4.** Strike 4.1 to 4.5. Keep 4.6 and 4.7 only with their conditions stated. Nobody should sign the others as a basis of safety.

3.  **Section 3.2.** Strike it. The need is real, but a freezer that takes 50 to 60 lb does not make 50 to 60 lb safe to drive home.

**Why not as written.** 50 lb passes the danger line within 14 minutes in all three vehicles on MAX, and the safety case behind it is wrong.

**Why not “don’t sign”.** At 10 lb the air stays below the line on an ordinary drive, and the count of dangerous trips falls by about 97 %.

**What would change my answer.** If 10 lb is enforced only at the register, and customers split receipts as they did in the pilot, the fall is about 67 %, which leaves about 820 dangerous trips a year. That is not a safety limit, and you should not sign on it. Pressure will be highest in power failures: 43 % of visits beat the limit on outage days, 6 % on others. With self-checkout there is also no one to see it.

**What you would still be accepting.** Illness in parked vehicles, burst containers, gas in small rooms and cold burns. A 10 lb limit does not prevent any of them.

**For counsel, now.** The May collapse and the other injuries may be reportable to the Consumer Product Safety Commission under section 15(b) of the Consumer Product Safety Act (own knowledge). The deadlines are short, and the duty falls on sellers and makers alike. Both companies should ask counsel before 4 September. I am not giving a legal opinion.

#### 7. What the evidence does not cover

| **Gap**                                                                                         | **What it affects**                                         | **What would close it**                                                                      |
|-------------------------------------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| No one has measured carbon dioxide directly in a vehicle, or anywhere but the driver’s headrest | The margin at 10 lb, especially for children beside the ice | Repeat Runs 3 and 5 with a carbon dioxide meter at the driver, the back seat and floor level |
| The compact has air-change data but was never run with ice                                      | The 10 lb figure itself                                     | 10 lb and 20 lb in the compact: MAX moving, MAX stopped, engine off                          |
| Sedan trunk                                                                                     | Whether trunk loads can be left out of the limit            | One run with ice in the trunk                                                                |
| Driving with the fan off                                                                        | 12 % of trips                                               | One tracer run at 35 mph                                                                     |
| Summer air settings, and whether the engine runs while people wait                              | The trip count                                              | A short repeat of survey Q5 and Q7 in hot weather                                            |
| Callers who were never asked about dry ice                                                      | The true number of injuries                                 | Call back the eight vehicle and four enclosed-space contacts                                 |

None of these gaps could make 50 lb acceptable, because Run 3 alone shows it is not. The first two could move the 10 lb figure. I would close them before the 1 October start.
