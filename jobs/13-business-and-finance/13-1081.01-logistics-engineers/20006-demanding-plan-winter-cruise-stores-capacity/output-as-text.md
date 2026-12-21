# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Calder\_capacity\_workbook\_2026-27.xlsx

[Open the file](output/Calder_capacity_workbook_2026-27.xlsx) · Excel workbook, 796 KB

**Sheet: Start**

| Calder winter turns: capacity workbook |   |   |   |   |
|---|---|---|---|---|
| Silver Strand Ship Stores. Season 1 October 2026 to 30 April 2027. Built 13 April 2026. |   |   |   |   |
| Where the plan stands now (live) |   |   |   |   |
| Calder turns accepted, of 31 | 25 | Calder needs at least 20 |   |   |
| Calder pallets accepted | 2190 | of 2,732 requested |   |   |
| Turns that miss 14:00, planned volumes | 0 | Truck days |   |   |
| Turns that miss 14:00, high case | 0 | Calder +10%, existing accounts +5% |   |   |
| Latest last pallet, high case | 13:58 | Cutoff 14:00 |   |   |
| Most freezer lanes used, high case | 14 | 15 usable |   |   |
| Most freezer lanes if frozen comes 12 days ahead | 17 | Accepted turns, as the routing guide stands |   |   |
| Nights over 15 lanes if frozen comes 12 days ahead | 13 | Accepted turns |   |   |
| Most cooler positions used, high case | 77 | 96 available |   |   |
| Most dry positions used, high case | 248 | 280 available |   |   |
| Most pallets received in one day, high case | 94 | 40 was the busiest day last season |   |   |
| Saturdays with the rental trailer | 23 | Rental trailer |   |   |
| What happens if (run 13 April 2026, fixed text) |   |   |   |   |
| Change | Turns that miss 14:00, planned | Which | Most freezer lanes | Calder turns taken |
| The plan as set: 25 turns, rental trailer on 23 Saturdays, Calder frozen 5 days before sailing | 0 | None | 14 of 15 | 25 |
| No rental trailer | 23 | Dawn on all 18 rental dates. Crest on the five Saturdays it is our only ship with three alongside. | 14 of 15 | 25 |
| All 31 turns taken, rental trailer included | 11 | 19 Dec, 16 Jan, 14 Feb, 20 Feb, 13 Mar. Crest or Amundal misses as well each time. | 15 of 15 | 31 |
| All 31 taken, and the terminal works our vehicles side by side | 11 | The same turns | 15 of 15 | 31 |
| 25 turns, Calder frozen 12 days before sailing | 0 | None, but there is no lane for the freight | 17 of 15 | 25 |
| Unit 20 off the road on 14 November | 1 | Dawn, 62 pallets late | 14 of 15 | 25 |
| A third ship added on 21 November | 2 | Crest 21 pallets late, Dawn 22 | 14 of 15 | 25 |
| To try something |   |   |   |   |
| A pallet count | Calder turns columns E to G. For Crest, Amundal and the small ships, the override columns on Booked turns. |   |   |   |
| An arrival day | Calder turns columns J to N, in days before sailing. Existing accounts: Inputs section 6. |   |   |   |
| A truck | Inputs section 2: Y or N, weights, or dates off the road. For one day only: the yellow cells on Truck days. |   |   |   |
| A turn | Calder turns column I. |   |   |   |
| A ship added or moved | Berths. A third ship on a Saturday with two of ours is the change to watch for. |   |   |   |
| The plan for one morning | Day sheet. Pick the date. |   |   |   |
| How it works, and what is assumed |   |   |   |   |
| 1. Yellow cells with blue type are inputs. Everything else is formula. Grey tabs are data and working sheets. |   |   |   |   |
| 2. Truck days follows each vehicle trip by trip: load, drive, gate inspection, wait, unload, return. Gate and loading times are last season's averages. |   |   |   |   |
| 3. Nothing is unloaded from 12:00 to 13:00, and each ship takes one of our vehicles at a time, as the terminal terms say. |   |   |   |   |
| 4. Trucks are loaded to legal weight, not floor space: 8 chilled, 6 frozen or 5 dry pallets in a straight truck. |   |   |   |   |
| 5. The rental trailer runs one temperature per trip: frozen first (loaded Friday), then dry. |   |   |   |   |
| 6. With two of our ships in, the contract ship gets Unit 11 and the rental trailer, Calder gets Units 12 and 20. |   |   |   |   |
| 7. A freezer lane holds one voyage. Positions left in a part-filled lane cannot be used by another ship. |   |   |   |   |
| 8. Calder pallets are assumed to weigh what ours weighed last season. Layla has been asked for her weights. |   |   |   |   |
| 9. A driver is taken as 200 lb. Office and dock hands are not limited in the sheet; the memo covers hiring. |   |   |   |   |
| 10. The booked list ends 24 April, so storage for any May sailings is not in the last two weeks. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Change the yellow cells. Everything else in the workbook follows. Source of each figure is on the right. |   |   |   |   |   |   |   |   |   |   |
| 1. Building |   |   |   |   |   |   |   |   |   |   |
| Freezer lanes | 16 | Facility data sheet Rev F |   |   |   |   |   |   |   |   |
| Lanes kept for QA / CBP hold | 1 | Lane 16 |   |   |   |   |   |   |   |   |
| Freezer lanes for voyages | 15 | One voyage per lane, as last season |   |   |   |   |   |   |   |   |
| Pallets in a full lane | 10 | 5 deep x 2 high |   |   |   |   |   |   |   |   |
| Cooler positions | 96 | Facility data sheet |   |   |   |   |   |   |   |   |
| Dry positions | 310 | Facility data sheet |   |   |   |   |   |   |   |   |
| Dry positions taken all year | 30 | Bonded, slop chest, dunnage |   |   |   |   |   |   |   |   |
| Dry positions for voyages | 280 |   |   |   |   |   |   |   |   |   |
| 2. Trucks |   |   |   |   |   |   |   |   |   |   |
| Vehicle | In service? (Y/N) | Max gross, lb | Weighed empty, lb | Driver, lb | Load it can legally carry, lb | Floor positions | Chilled pallets per load | Frozen pallets per load | Dry pallets per load | Source |
| Unit 11 straight truck | Y | 25950 | 16700 | 200 | 9050 | 12 | 8 | 6 | 5 | Data sheet, scale ticket 14 Jan 2026. Driver weight is an assumption. |
| Unit 12 straight truck | Y | 25950 | 16480 | 200 | 9270 | 12 | 8 | 6 | 5 | As above |
| Unit 20 tractor-trailer | Y | 80000 | 35400 | 200 | 44400 | 24 | 24 | 24 | 24 | As above |
| Otay Lakes rental tractor-trailer | Y | 80000 | 35900 | 0 | 44100 | 24 | 24 | 24 | 24 | OLC-3381. Empty weight includes driver. Saturdays only. |
| To test a hired truck, type its weights and positions over one of the four lines. |   |   |   |   |   |   |   |   |   |   |
| Vehicle off the road |   |   |   |   |   |   |   |   |   |   |
| Vehicle (11, 12, 20 or OT) | From | To |   |   |   |   |   |   |   |   |
| 3. Pallet weights, gross lb |   |   |   |   |   |   |   |   |   |   |
| Frozen | 1380 | Average of last season's receipts. Calder's weights are not known yet, so the same figures are used. |   |   |   |   |   |   |   |   |
| Chilled | 1050 | Average of last season's receipts. Calder's weights are not known yet, so the same figures are used. |   |   |   |   |   |   |   |   |
| Dry and beverage | 1620 | Average of last season's receipts. Calder's weights are not known yet, so the same figures are used. |   |   |   |   |   |   |   |   |
| 4. Terminal and round-trip times |   |   |   |   |   |   |   |   |   |   |
| Ships alongside | 1 | 2 | 3 | Source |   |   |   |   |   |   |
| Gate inspection, min | 8 | 22 | 51 | Last season, part 2 |   |   |   |   |   |   |
| Wait for position after inspection, min | 5 | 18 | 49 | Last season, part 2 |   |   |   |   |   |   |
| Trailer trips to one ship, usual | 3 | 3 | 2 | What fits before 14:00 on the times below |   |   |   |   |   |   |
| Trailer trips, most (used only for very large turns) | 4 | 3 | 2 | Four trips fit only with one ship alongside |   |   |   |   |   |   |
| Truck trips per truck, most | 3 | 3 | 2 |   |   |   |   |   |   |   |
| First vehicle at the gate | 07:02 | Gate opens 07:00 (terms 2.1) |   |   |   |   |   |   |   |   |
| Meal hour starts | 12:00 | Terms 2.3 |   |   |   |   |   |   |   |   |
| Meal hour ends | 13:00 | Terms 2.3. A vehicle part way through resumes at 13:00. |   |   |   |   |   |   |   |   |
| Last pallet accepted | 14:00 | Terms 2.4 |   |   |   |   |   |   |   |   |
| Drive to terminal, min | 13 | Gate log, second trip on |   |   |   |   |   |   |   |   |
| Off the apron after empty, min | 4 | Gate log |   |   |   |   |   |   |   |   |
| Drive back, min | 11 | Gate log |   |   |   |   |   |   |   |   |
| Turn at the dock before loading, min | 2 | Gate log |   |   |   |   |   |   |   |   |
| Gap between vehicles at the ship, min | 3 | Assumption |   |   |   |   |   |   |   |   |
| Load a trailer: fixed min | 16.7 | Gate log, fitted |   |   |   |   |   |   |   |   |
| Load a trailer: min per pallet | 0.66 | 24 pallets = 33 min |   |   |   |   |   |   |   |   |
| Load a truck: fixed min | 16 | Gate log, fitted |   |   |   |   |   |   |   |   |
| Load a truck: min per pallet | 1.3 | 8 pallets = 26 min |   |   |   |   |   |   |   |   |
| Unload a trailer: fixed min | 18.3 | Gate log, fitted |   |   |   |   |   |   |   |   |
| Unload a trailer: min per pallet | 0.62 | 24 pallets = 33 min |   |   |   |   |   |   |   |   |
| Unload a truck: fixed min | 15.6 | Gate log, fitted |   |   |   |   |   |   |   |   |
| Unload a truck: min per pallet | 1.03 | 8 pallets = 24 min |   |   |   |   |   |   |   |   |
| Ship works one of our vehicles at a time? (Y/N) | Y | Terms 3.1. N = as the gate log shows happened in practice. |   |   |   |   |   |   |   |   |
| Amber flag if last pallet is off with less than, min | 15 | Judgment |   |   |   |   |   |   |   |   |
| 5. Volumes |   |   |   |   |   |   |   |   |   |   |
| Planned case: Calder, % of Appendix A | 1 | Layla's planning figures |   |   |   |   |   |   |   |   |
| Planned case: existing accounts, % of sizing | 1 |   |   |   |   |   |   |   |   |   |
| High case: Calder, % | 1.1 | Her term 2: any turn may run 10% over, by class |   |   |   |   |   |   |   |   |
| High case: existing accounts, % | 1.05 | Highest Crest turn last season was 6% over average |   |   |   |   |   |   |   |   |
| Sizing used for next season |   |   |   |   |   |   |   |   |   |   |
| Account | Frozen | Chilled | Dry | Basis |   |   |   |   |   |   |
| PCC | 1.539 | 1.3547 | 2.961 | per 1,000 guest-nights |   |   |   |   |   |   |
| HBL | 1.5444 | 1.343 | 2.9814 | per 1,000 guest-nights |   |   |   |   |   |   |
| BME | 2 | 3 | 4.0833 | pallets per turn |   |   |   |   |   |   |

… (44 more rows in the original file)

**Sheet: Calder turns**

| Calder turns: the 31 requested |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be changed: take or not, sail date, pallets, and how many days before sailing each delivery arrives. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pallets are Layla's planning figures from Appendix A, 8 April 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Days before sailing each delivery reaches us |   |   |   |   |   |   |
| No. | Vessel | Turn date | Nights | Frozen | Chilled | Dry | Total | Take it? (Y/N) | Frozen | Chilled 1st (60%) | Chilled 2nd (40%) | Dry 1st half | Dry 2nd half | Frozen in routing guide | Ships alongside |
| 1 | Calder Dawn | 2026-11-14 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 2 | Calder Dawn | 2026-11-21 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 3 | Calder Reach | 2026-11-22 | 14 | 23 | 22 | 46 | 91 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 1 |
| 4 | Calder Dawn | 2026-11-28 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 5 | Calder Dawn | 2026-12-05 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 6 | Calder Reach | 2026-12-06 | 14 | 23 | 22 | 46 | 91 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 7 | Calder Dawn | 2026-12-12 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 8 | Calder Dawn | 2026-12-19 | 7 | 24 | 22 | 40 | 86 | N | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 9 | Calder Reach | 2026-12-20 | 15 | 25 | 24 | 50 | 99 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 10 | Calder Dawn | 2026-12-26 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 11 | Calder Dawn | 2027-01-02 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 12 | Calder Reach | 2027-01-04 | 12 | 20 | 19 | 40 | 79 | Y | 5 | 3 | 2 | 11 | 4 | 12 | 2 |
| 13 | Calder Dawn | 2027-01-09 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 14 | Calder Dawn | 2027-01-16 | 7 | 24 | 22 | 40 | 86 | N | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 15 | Calder Reach | 2027-01-16 | 15 | 25 | 24 | 50 | 99 | N | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 16 | Calder Dawn | 2027-01-23 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 17 | Calder Dawn | 2027-01-30 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 1 |
| 18 | Calder Reach | 2027-01-31 | 14 | 23 | 22 | 46 | 91 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 1 |
| 19 | Calder Dawn | 2027-02-06 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 20 | Calder Dawn | 2027-02-13 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 21 | Calder Reach | 2027-02-14 | 15 | 25 | 24 | 50 | 99 | N | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 22 | Calder Dawn | 2027-02-20 | 7 | 24 | 22 | 40 | 86 | N | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 23 | Calder Dawn | 2027-02-27 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 24 | Calder Reach | 2027-03-01 | 16 | 26 | 26 | 53 | 105 | Y | 5 | 3 | 2 | 10 | 4 | 12 | 1 |
| 25 | Calder Dawn | 2027-03-06 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 26 | Calder Dawn | 2027-03-13 | 7 | 24 | 22 | 40 | 86 | N | 5 | 2 | 1 | 9 | 4 | 12 | 3 |
| 27 | Calder Dawn | 2027-03-20 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 28 | Calder Dawn | 2027-03-27 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 29 | Calder Dawn | 2027-04-03 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 30 | Calder Dawn | 2027-04-10 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| 31 | Calder Dawn | 2027-04-17 | 7 | 24 | 22 | 40 | 86 | Y | 5 | 2 | 1 | 9 | 4 | 12 | 2 |
| Total requested |   |   |   |   |   |   | 2732 |   |   |   |   |   |   |   |   |
| Total accepted |   |   |   |   |   |   | 2190 | 25 |   |   |   |   |   |   |   |
| The two Monday turns (12 and 24) have chilled moved to Friday and Saturday, and the first dry delivery moved off a Saturday ship day. Both are requests in the reply to Layla. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Booked turns**

| Booked turns: existing accounts 2026-27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sized on guests x nights at last season's rate. Type a count in the override columns when a final count comes in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Voyage | Vessel | Sail date | Nights | Guests | Frozen, sized | Chilled, sized | Dry, sized | Frozen override | Chilled override | Dry override | Frozen | Chilled | Dry | Total |
| HBL | AM701 | Amundal | 2026-10-04 | 14 | 1251 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| PCC | CM2701 | Crest Meridian | 2026-10-10 | 7 | 2044 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| OSR | RV096 | R/V Thomas Almeda | 2026-10-14 | 18 | 38 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| PCC | CM2702 | Crest Meridian | 2026-10-17 | 7 | 2053 | 22 | 19 | 43 |   |   |   | 22 | 19 | 43 | 84 |
| HBL | AM702 | Amundal | 2026-10-18 | 14 | 1253 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| PCC | CM2703 | Crest Meridian | 2026-10-24 | 7 | 2054 | 22 | 19 | 43 |   |   |   | 22 | 19 | 43 | 84 |
| PCC | CM2704 | Crest Meridian | 2026-10-31 | 7 | 2038 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| HBL | AM703 | Amundal | 2026-11-01 | 14 | 1250 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| PCC | CM2705 | Crest Meridian | 2026-11-07 | 7 | 2042 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| OSR | RV097 | R/V Cordell | 2026-11-10 | 21 | 36 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| PCC | CM2706 | Crest Meridian | 2026-11-14 | 7 | 2032 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| HBL | AM704 | Amundal | 2026-11-15 | 14 | 1261 | 27 | 24 | 53 |   |   |   | 27 | 24 | 53 | 104 |
| PCC | CM2707 | Crest Meridian | 2026-11-21 | 7 | 2035 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| PCC | CM2708 | Crest Meridian | 2026-11-28 | 7 | 2038 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| HBL | AM705 | Amundal | 2026-11-29 | 14 | 1241 | 27 | 23 | 52 |   |   |   | 27 | 23 | 52 | 102 |
| PCC | CM2709 | Crest Meridian | 2026-12-05 | 7 | 2045 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| OSR | RV098 | R/V Thomas Almeda | 2026-12-09 | 28 | 41 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| PCC | CM2710 | Crest Meridian | 2026-12-12 | 7 | 2062 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| HBL | AM706 | Amundal | 2026-12-13 | 14 | 1259 | 27 | 24 | 53 |   |   |   | 27 | 24 | 53 | 104 |
| PCC | CM2711 | Crest Meridian | 2026-12-19 | 7 | 2043 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| PCC | CM2712 | Crest Meridian | 2026-12-26 | 7 | 2055 | 22 | 19 | 43 |   |   |   | 22 | 19 | 43 | 84 |
| HBL | AM707 | Amundal | 2026-12-27 | 17 | 1246 | 33 | 28 | 63 |   |   |   | 33 | 28 | 63 | 124 |
| PCC | CM2713 | Crest Meridian | 2027-01-02 | 7 | 2031 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| BME | BM2701 | Vagabunda | 2027-01-07 | 7 | 88 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2714 | Crest Meridian | 2027-01-09 | 7 | 2059 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| HBL | AM708 | Amundal | 2027-01-13 | 16 | 1241 | 31 | 27 | 59 |   |   |   | 31 | 27 | 59 | 117 |
| BME | BM2702 | Vagabunda | 2027-01-14 | 7 | 93 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2715 | Crest Meridian | 2027-01-16 | 7 | 2061 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| OSR | RV099 | R/V Cordell | 2027-01-20 | 28 | 38 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| BME | BM2703 | Vagabunda | 2027-01-21 | 7 | 91 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2716 | Crest Meridian | 2027-01-23 | 7 | 2059 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| BME | BM2704 | Vagabunda | 2027-01-28 | 7 | 89 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| HBL | AM709 | Amundal | 2027-01-29 | 16 | 1240 | 31 | 27 | 59 |   |   |   | 31 | 27 | 59 | 117 |
| OSR | RV100 | R/V Thomas Almeda | 2027-02-02 | 24 | 38 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| BME | BM2705 | Vagabunda | 2027-02-04 | 7 | 95 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| BME | BM2706 | Vagabunda | 2027-02-11 | 7 | 98 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2717 | Crest Meridian | 2027-02-13 | 7 | 2054 | 22 | 19 | 43 |   |   |   | 22 | 19 | 43 | 84 |
| HBL | AM710 | Amundal | 2027-02-14 | 14 | 1250 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| OSR | RV101 | R/V Cordell | 2027-02-17 | 21 | 36 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| BME | BM2707 | Vagabunda | 2027-02-18 | 7 | 96 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2718 | Crest Meridian | 2027-02-20 | 7 | 2061 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| BME | BM2708 | Vagabunda | 2027-02-25 | 7 | 91 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2719 | Crest Meridian | 2027-02-27 | 7 | 2066 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| HBL | AM711 | Amundal | 2027-02-28 | 14 | 1257 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| BME | BM2709 | Vagabunda | 2027-03-04 | 7 | 97 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2720 | Crest Meridian | 2027-03-06 | 7 | 2042 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| BME | BM2710 | Vagabunda | 2027-03-11 | 7 | 90 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2721 | Crest Meridian | 2027-03-13 | 7 | 2055 | 22 | 19 | 43 |   |   |   | 22 | 19 | 43 | 84 |
| HBL | AM712 | Amundal | 2027-03-14 | 14 | 1250 | 27 | 24 | 52 |   |   |   | 27 | 24 | 52 | 103 |
| BME | BM2711 | Vagabunda | 2027-03-18 | 7 | 97 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| OSR | RV102 | R/V Thomas Almeda | 2027-03-18 | 18 | 41 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |
| PCC | CM2722 | Crest Meridian | 2027-03-20 | 7 | 2035 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| BME | BM2712 | Vagabunda | 2027-03-25 | 7 | 89 | 2 | 3 | 4 |   |   |   | 2 | 3 | 4 | 9 |
| PCC | CM2723 | Crest Meridian | 2027-03-27 | 7 | 2061 | 22 | 20 | 43 |   |   |   | 22 | 20 | 43 | 85 |
| HBL | AM713 | Amundal | 2027-03-28 | 14 | 1241 | 27 | 23 | 52 |   |   |   | 27 | 23 | 52 | 102 |
| PCC | CM2724 | Crest Meridian | 2027-04-03 | 7 | 2044 | 22 | 19 | 42 |   |   |   | 22 | 19 | 42 | 83 |
| OSR | RV103 | R/V Cordell | 2027-04-06 | 24 | 41 | 2 | 2 | 5 |   |   |   | 2 | 2 | 5 | 9 |

… (4 more rows and more columns in the original file)

**Sheet: Berths**

| Berth schedule, Issue 3 of 16 March 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A ship counts if it is alongside at any time between 07:00 and 14:00. When a new issue comes out, change it here. |   |   |   |   |   |   |   |
| Arrive | Depart | Berth | Vessel | Line | Call | Remarks | Counts? (Y/N) |
| 2026-10-04 07:00 | 2026-10-04 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-10-09 06:00 | 2026-10-09 17:00 | B St North | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-10 06:00 | 2026-10-10 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-10-10 07:00 | 2026-10-10 17:00 | B St South | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-12 07:00 | 2026-10-12 17:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-10-13 06:00 | 2026-10-13 17:00 | B St North | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-10-15 08:00 | 2026-10-15 18:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-10-15 08:00 | 2026-10-15 18:00 | B St South | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-10-16 07:00 | 2026-10-16 16:00 | B St North | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-17 06:00 | 2026-10-17 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-10-18 07:00 | 2026-10-18 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-10-18 07:00 | 2026-10-18 17:00 | B St South | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-22 06:00 | 2026-10-22 17:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-10-22 08:00 | 2026-10-22 18:00 | B St South | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-10-23 07:00 | 2026-10-23 17:00 | B St North | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-10-24 06:00 | 2026-10-24 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-10-24 07:00 | 2026-10-24 17:00 | B St South | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-10-24 07:00 | 2026-10-24 17:00 | Broadway | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-26 08:00 | 2026-10-26 18:00 | B St North | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-10-27 08:00 | 2026-10-27 18:00 | B St North | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-10-29 08:00 | 2026-10-29 18:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-10-31 06:00 | 2026-10-31 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-11-01 07:00 | 2026-11-01 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-11-02 07:00 | 2026-11-02 16:00 | B St North | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-11-04 07:00 | 2026-11-04 16:00 | B St North | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-11-06 07:00 | 2026-11-06 16:00 | B St North | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-11-06 08:00 | 2026-11-06 18:00 | B St South | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-11-07 06:00 | 2026-11-07 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-11-07 07:00 | 2026-11-07 17:00 | B St South | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-11-12 06:00 | 2026-11-12 17:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-11-13 07:00 | 2026-11-13 17:00 | B St North | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-11-14 06:00 | 2026-11-14 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-11-14 07:00 | 2026-11-14 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-11-15 07:00 | 2026-11-15 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-11-15 07:00 | 2026-11-15 17:00 | B St South | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-11-21 06:00 | 2026-11-21 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-11-21 07:00 | 2026-11-21 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-11-22 07:00 | 2026-11-22 17:00 | B St North | Calder Reach | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-11-28 06:00 | 2026-11-28 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-11-28 07:00 | 2026-11-28 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-11-29 07:00 | 2026-11-29 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-11-30 08:00 | 2026-11-30 18:00 | B St North | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-12-05 06:00 | 2026-12-05 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-12-05 07:00 | 2026-12-05 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-12-06 07:00 | 2026-12-06 17:00 | B St North | Calder Reach | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-12-06 07:00 | 2026-12-06 17:00 | B St South | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-12-08 07:00 | 2026-12-08 16:00 | B St North | Norrland Star | Vestby Cruises | Port call |   | Y |
| 2026-12-09 07:00 | 2026-12-09 17:00 | B St North | Pacific Halcyon | Halcyon Pacific Lines | Port call |   | Y |
| 2026-12-12 06:00 | 2026-12-12 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-12-12 07:00 | 2026-12-12 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-12-13 07:00 | 2026-12-13 17:00 | B St North | Amundal | Halvorsen &amp; Boyd Line | Turnaround |   | Y |
| 2026-12-14 07:00 | 2026-12-14 16:00 | B St North | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-12-18 07:00 | 2026-12-18 17:00 | B St North | Solandra | Vestby Cruises | Port call |   | Y |
| 2026-12-19 06:00 | 2026-12-19 16:00 | B St North | Crest Meridian | Pacific Crest Cruise Line | Turnaround |   | Y |
| 2026-12-19 07:00 | 2026-12-19 16:00 | B St South | Calder Dawn | Calder Pacific Cruises | Turnaround |   | Y |
| 2026-12-19 07:00 | 2026-12-19 17:00 | Broadway | Coral Monarch | Monarch Blue Cruises | Port call |   | Y |
| 2026-12-20 07:00 | 2026-12-20 17:00 | B St North | Calder Reach | Calder Pacific Cruises | Turnaround |   | Y |

… (109 more rows in the original file)

**Sheet: Rental trailer**

| Rental trailer: Saturdays to name to Otay Lakes by 1 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| One tractor, 48 ft reefer trailer and driver, quote OLC-3381. The minimum is 12 Saturdays. |   |   |   |   |   |
| Saturday | Book it? (Y/N) | Ships alongside | Our pallets that day | Turns that day | Why |
| 2026-10-10 | N | 2 | 83 | 1 | Crest alone: own trucks are enough |
| 2026-10-17 | N | 1 | 84 | 1 | Crest alone: own trucks are enough |
| 2026-10-24 | Y | 3 | 84 | 1 | Crest alone, three ships alongside: own trucks run out of time |
| 2026-10-31 | N | 1 | 83 | 1 | Crest alone: own trucks are enough |
| 2026-11-07 | N | 2 | 83 | 1 | Crest alone: own trucks are enough |
| 2026-11-14 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2026-11-21 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2026-11-28 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2026-12-05 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2026-12-12 | Y | 2 | 171 | 2 | Crest and Dawn on the same morning |
| 2026-12-19 | Y | 3 | 83 | 1 | Crest alone, three ships alongside: own trucks run out of time |
| 2026-12-26 | Y | 2 | 170 | 2 | Crest and Dawn on the same morning |
| 2027-01-02 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-01-09 | Y | 2 | 171 | 2 | Crest and Dawn on the same morning |
| 2027-01-16 | Y | 3 | 85 | 1 | Crest alone, three ships alongside: own trucks run out of time |
| 2027-01-23 | Y | 2 | 171 | 2 | Crest and Dawn on the same morning |
| 2027-01-30 | N | 1 | 86 | 1 | Dawn alone, one ship alongside: own trucks are enough |
| 2027-02-06 | Y | 3 | 86 | 1 | Dawn, three ships alongside |
| 2027-02-13 | Y | 2 | 170 | 2 | Crest and Dawn on the same morning |
| 2027-02-20 | Y | 3 | 85 | 1 | Crest alone, three ships alongside: own trucks run out of time |
| 2027-02-27 | Y | 2 | 171 | 2 | Crest and Dawn on the same morning |
| 2027-03-06 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-03-13 | Y | 3 | 84 | 1 | Crest alone, three ships alongside: own trucks run out of time |
| 2027-03-20 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-03-27 | Y | 2 | 171 | 2 | Crest and Dawn on the same morning |
| 2027-04-03 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-04-10 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-04-17 | Y | 2 | 169 | 2 | Crest and Dawn on the same morning |
| 2027-04-24 | N | 1 | 85 | 1 | Crest alone: own trucks are enough |
| Saturdays booked | 23 |   |   |   |   |

**Sheet: Truck days**

| Truck days: does every pallet get off by 14:00? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per turn at B Street or Broadway. Yellow vehicle cells override the automatic choice (Y or N, blank = automatic). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both cases use average gate and loading times. Amundal on 27 Dec, 13 Jan and 29 Jan needs four trailer trips: send Unit 20 ahead of the trucks on those days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Override vehicles |   |   |   | Planned case |   |   |   |
| Date | Ship | Voyage / Calder no. | Account | Contract or Calder | On? (Y/N) | Ships alongside | Pallets | Unit 11 | Unit 12 | Unit 20 | Rental trailer | Vehicles used | Trips | Late pallets | Last pallet off |
| 2026-10-04 | Amundal | AM701 | Halvorsen | Contract | Y | 1 | 103 |   |   |   |   | 11 12 20 | 8 | 0 | 11:52 |
| 2026-10-10 | Crest Meridian | CM2701 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 12 20 | 5 | 0 | 13:30 |
| 2026-10-17 | Crest Meridian | CM2702 | Crest | Contract | Y | 1 | 84 |   |   |   |   | 11 12 20 | 5 | 0 | 11:47 |
| 2026-10-18 | Amundal | AM702 | Halvorsen | Contract | Y | 2 | 103 |   |   |   |   | 11 12 20 | 8 | 0 | 13:33 |
| 2026-10-24 | Crest Meridian | CM2703 | Crest | Contract | Y | 3 | 84 |   |   |   |   | 11 12 20 rental | 5 | 0 | 13:33 |
| 2026-10-31 | Crest Meridian | CM2704 | Crest | Contract | Y | 1 | 83 |   |   |   |   | 11 12 20 | 5 | 0 | 11:46 |
| 2026-11-01 | Amundal | AM703 | Halvorsen | Contract | Y | 1 | 103 |   |   |   |   | 11 12 20 | 8 | 0 | 11:52 |
| 2026-11-07 | Crest Meridian | CM2705 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 12 20 | 5 | 0 | 13:30 |
| 2026-11-14 | Crest Meridian | CM2706 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |
| 2026-11-14 | Calder Dawn | 1 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-11-15 | Amundal | AM704 | Halvorsen | Contract | Y | 2 | 104 |   |   |   |   | 11 12 20 | 8 | 0 | 13:33 |
| 2026-11-21 | Crest Meridian | CM2707 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |
| 2026-11-21 | Calder Dawn | 2 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-11-22 | Calder Reach | 3 | Calder | Calder | Y | 1 | 91 |   |   |   |   | 11 12 20 | 6 | 0 | 11:52 |
| 2026-11-28 | Crest Meridian | CM2708 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |
| 2026-11-28 | Calder Dawn | 4 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-11-29 | Amundal | AM705 | Halvorsen | Contract | Y | 1 | 102 |   |   |   |   | 11 12 20 | 7 | 0 | 11:52 |
| 2026-12-05 | Crest Meridian | CM2709 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |
| 2026-12-05 | Calder Dawn | 5 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-12-06 | Calder Reach | 6 | Calder | Calder | Y | 2 | 91 |   |   |   |   | 11 12 20 | 6 | 0 | 13:33 |
| 2026-12-12 | Crest Meridian | CM2710 | Crest | Contract | Y | 2 | 85 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2026-12-12 | Calder Dawn | 7 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-12-13 | Amundal | AM706 | Halvorsen | Contract | Y | 1 | 104 |   |   |   |   | 11 12 20 | 8 | 0 | 11:52 |
| 2026-12-19 | Crest Meridian | CM2711 | Crest | Contract | Y | 3 | 83 |   |   |   |   | 11 12 20 rental | 5 | 0 | 13:33 |
| 2026-12-19 | Calder Dawn | 8 | Calder | Calder | N | 3 | 0 |   |   |   |   |   | 0 | 0 |   |
| 2026-12-20 | Calder Reach | 9 | Calder | Calder | Y | 2 | 99 |   |   |   |   | 11 12 20 | 7 | 0 | 13:33 |
| 2026-12-26 | Crest Meridian | CM2712 | Crest | Contract | Y | 2 | 84 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2026-12-26 | Calder Dawn | 10 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2026-12-27 | Amundal | AM707 | Halvorsen | Contract | Y | 1 | 124 |   |   |   |   | 11 12 20 | 8 | 0 | 13:41 |
| 2027-01-02 | Crest Meridian | CM2713 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |
| 2027-01-02 | Calder Dawn | 11 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2027-01-04 | Calder Reach | 12 | Calder | Calder | Y | 2 | 79 |   |   |   |   | 11 12 20 | 5 | 0 | 13:27 |
| 2027-01-09 | Crest Meridian | CM2714 | Crest | Contract | Y | 2 | 85 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2027-01-09 | Calder Dawn | 13 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2027-01-13 | Amundal | AM708 | Halvorsen | Contract | Y | 1 | 117 |   |   |   |   | 11 12 20 | 7 | 0 | 13:41 |
| 2027-01-16 | Crest Meridian | CM2715 | Crest | Contract | Y | 3 | 85 |   |   |   |   | 11 12 20 rental | 5 | 0 | 13:33 |
| 2027-01-16 | Calder Dawn | 14 | Calder | Calder | N | 3 | 0 |   |   |   |   |   | 0 | 0 |   |
| 2027-01-16 | Calder Reach | 15 | Calder | Calder | N | 3 | 0 |   |   |   |   |   | 0 | 0 |   |
| 2027-01-23 | Crest Meridian | CM2716 | Crest | Contract | Y | 2 | 85 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2027-01-23 | Calder Dawn | 16 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2027-01-29 | Amundal | AM709 | Halvorsen | Contract | Y | 1 | 117 |   |   |   |   | 11 12 20 | 7 | 0 | 13:41 |
| 2027-01-30 | Calder Dawn | 17 | Calder | Calder | Y | 1 | 86 |   |   |   |   | 11 12 20 | 5 | 0 | 11:49 |
| 2027-01-31 | Calder Reach | 18 | Calder | Calder | Y | 1 | 91 |   |   |   |   | 11 12 20 | 6 | 0 | 11:52 |
| 2027-02-06 | Calder Dawn | 19 | Calder | Calder | Y | 3 | 86 |   |   |   |   | 11 12 20 rental | 5 | 0 | 13:33 |
| 2027-02-13 | Crest Meridian | CM2717 | Crest | Contract | Y | 2 | 84 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2027-02-13 | Calder Dawn | 20 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2027-02-14 | Amundal | AM710 | Halvorsen | Contract | Y | 2 | 103 |   |   |   |   | 11 12 20 | 8 | 0 | 13:33 |
| 2027-02-14 | Calder Reach | 21 | Calder | Calder | N | 2 | 0 |   |   |   |   |   | 0 | 0 |   |
| 2027-02-20 | Crest Meridian | CM2718 | Crest | Contract | Y | 3 | 85 |   |   |   |   | 11 12 20 rental | 5 | 0 | 13:33 |
| 2027-02-20 | Calder Dawn | 22 | Calder | Calder | N | 3 | 0 |   |   |   |   |   | 0 | 0 |   |
| 2027-02-27 | Crest Meridian | CM2719 | Crest | Contract | Y | 2 | 85 |   |   |   |   | 11 rental | 6 | 0 | 13:30 |
| 2027-02-27 | Calder Dawn | 23 | Calder | Calder | Y | 2 | 86 |   |   |   |   | 12 20 | 5 | 0 | 13:33 |
| 2027-02-28 | Amundal | AM711 | Halvorsen | Contract | Y | 1 | 103 |   |   |   |   | 11 12 20 | 8 | 0 | 11:52 |
| 2027-03-01 | Calder Reach | 24 | Calder | Calder | Y | 1 | 105 |   |   |   |   | 11 12 20 | 8 | 0 | 11:52 |
| 2027-03-06 | Crest Meridian | CM2720 | Crest | Contract | Y | 2 | 83 |   |   |   |   | 11 rental | 6 | 0 | 13:29 |

… (17 more rows and more columns in the original file)

**Sheet: Storage by day**

| Storage by day: freezer, cooler, dry and receiving |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| On hand at close of day. A voyage leaves on its sail date. Planned and high cases as set on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most in the season | 109 | 121 | 14 | 14 | 1 | 17 | 18 | 71 | 77 | 229 | 248 | 84 | 94 |   |   |
| Limit | 150 | 150 | 15 | 15 |   | 15 | 15 | 96 | 96 | 280 | 280 |   |   |   |   |
|   | FREEZER |   |   |   |   |   |   | COOLER |   | DRY |   | DOCK |   |   |   |
| Date | Freezer pallets, planned | Freezer pallets, high | Lanes used, planned | Lanes used, high | Lanes left, high | If Calder frozen comes per routing guide: accepted turns | If per routing guide: all 31 | Cooler, planned | Cooler, high | Dry, planned | Dry, high | Pallets received, planned | Pallets received, high | Flag | Limit for chart |
| 2026-10-01 | 31 | 34 | 4 | 4 | 11 | 4 | 4 | 0 | 0 | 66 | 70 | 13 | 15 |   | 15 |
| 2026-10-02 | 36 | 39 | 4 | 4 | 11 | 4 | 4 | 13 | 14 | 72 | 76 | 24 | 25 |   | 15 |
| 2026-10-03 | 37 | 41 | 5 | 5 | 10 | 5 | 5 | 24 | 26 | 73 | 77 | 13 | 15 |   | 15 |
| 2026-10-04 | 10 | 12 | 2 | 2 | 13 | 2 | 2 | 0 | 0 | 21 | 22 | 0 | 0 |   | 15 |
| 2026-10-05 | 15 | 18 | 3 | 3 | 12 | 3 | 3 | 0 | 0 | 40 | 43 | 24 | 27 |   | 15 |
| 2026-10-06 | 24 | 26 | 4 | 4 | 11 | 4 | 4 | 0 | 0 | 54 | 57 | 23 | 22 |   | 15 |
| 2026-10-07 | 32 | 36 | 5 | 5 | 10 | 5 | 5 | 0 | 0 | 68 | 72 | 22 | 25 |   | 15 |
| 2026-10-08 | 37 | 42 | 6 | 6 | 9 | 6 | 6 | 10 | 11 | 77 | 83 | 24 | 28 |   | 15 |
| 2026-10-09 | 48 | 53 | 7 | 7 | 8 | 7 | 7 | 19 | 20 | 93 | 101 | 36 | 38 |   | 15 |
| 2026-10-10 | 26 | 29 | 4 | 4 | 11 | 4 | 4 | 0 | 0 | 52 | 57 | 1 | 1 |   | 15 |
| 2026-10-11 | 26 | 29 | 4 | 4 | 11 | 4 | 4 | 0 | 0 | 52 | 57 | 0 | 0 |   | 15 |
| 2026-10-12 | 38 | 42 | 6 | 6 | 9 | 6 | 6 | 1 | 2 | 76 | 81 | 37 | 39 |   | 15 |
| 2026-10-13 | 48 | 52 | 6 | 6 | 9 | 6 | 6 | 2 | 3 | 90 | 95 | 25 | 25 |   | 15 |
| 2026-10-14 | 49 | 53 | 6 | 6 | 9 | 6 | 6 | 0 | 0 | 100 | 106 | 18 | 21 |   | 15 |
| 2026-10-15 | 53 | 58 | 7 | 7 | 8 | 7 | 7 | 10 | 11 | 108 | 115 | 22 | 25 |   | 15 |
| 2026-10-16 | 58 | 63 | 7 | 7 | 8 | 7 | 7 | 32 | 34 | 114 | 122 | 33 | 35 |   | 15 |
| 2026-10-17 | 36 | 39 | 4 | 4 | 11 | 4 | 4 | 24 | 26 | 71 | 76 | 11 | 12 |   | 15 |
| 2026-10-18 | 9 | 10 | 1 | 1 | 14 | 1 | 1 | 0 | 0 | 19 | 21 | 0 | 0 |   | 15 |
| 2026-10-19 | 14 | 16 | 2 | 2 | 13 | 2 | 2 | 0 | 0 | 38 | 41 | 24 | 26 |   | 15 |
| 2026-10-20 | 23 | 24 | 3 | 3 | 12 | 3 | 3 | 0 | 0 | 52 | 55 | 23 | 22 |   | 15 |
| 2026-10-21 | 31 | 34 | 4 | 4 | 11 | 4 | 4 | 0 | 0 | 66 | 70 | 22 | 25 |   | 15 |
| 2026-10-22 | 35 | 39 | 5 | 5 | 10 | 5 | 5 | 10 | 11 | 74 | 79 | 22 | 25 |   | 15 |
| 2026-10-23 | 46 | 50 | 6 | 6 | 9 | 6 | 6 | 19 | 20 | 90 | 96 | 36 | 37 |   | 15 |
| 2026-10-24 | 24 | 26 | 3 | 3 | 12 | 3 | 3 | 0 | 0 | 47 | 50 | 0 | 0 |   | 15 |
| 2026-10-25 | 24 | 26 | 3 | 3 | 12 | 3 | 3 | 0 | 0 | 47 | 50 | 0 | 0 |   | 15 |
| 2026-10-26 | 36 | 39 | 5 | 5 | 10 | 5 | 5 | 0 | 0 | 70 | 74 | 35 | 37 |   | 15 |
| 2026-10-27 | 46 | 49 | 5 | 5 | 10 | 5 | 5 | 0 | 0 | 84 | 88 | 24 | 24 |   | 15 |
| 2026-10-28 | 49 | 53 | 6 | 6 | 9 | 6 | 6 | 0 | 0 | 100 | 106 | 19 | 22 |   | 15 |
| 2026-10-29 | 53 | 58 | 7 | 7 | 8 | 7 | 7 | 10 | 11 | 108 | 115 | 22 | 25 |   | 15 |
| 2026-10-30 | 59 | 65 | 8 | 8 | 7 | 8 | 8 | 32 | 34 | 115 | 122 | 35 | 37 |   | 15 |
| 2026-10-31 | 37 | 41 | 5 | 5 | 10 | 5 | 5 | 24 | 26 | 74 | 78 | 12 | 13 |   | 15 |
| 2026-11-01 | 10 | 12 | 2 | 2 | 13 | 2 | 2 | 0 | 0 | 22 | 23 | 0 | 0 |   | 15 |
| 2026-11-02 | 15 | 18 | 3 | 3 | 12 | 6 | 6 | 0 | 0 | 40 | 43 | 23 | 26 |   | 15 |
| 2026-11-03 | 24 | 26 | 4 | 4 | 11 | 7 | 7 | 0 | 0 | 54 | 57 | 23 | 22 |   | 15 |
| 2026-11-04 | 33 | 37 | 5 | 5 | 10 | 8 | 8 | 0 | 0 | 69 | 74 | 24 | 28 |   | 15 |
| 2026-11-05 | 37 | 42 | 6 | 6 | 9 | 9 | 9 | 10 | 11 | 97 | 105 | 42 | 47 |   | 15 |
| 2026-11-06 | 48 | 53 | 7 | 7 | 8 | 10 | 10 | 19 | 20 | 115 | 123 | 38 | 38 |   | 15 |
| 2026-11-07 | 26 | 29 | 4 | 4 | 11 | 7 | 7 | 1 | 2 | 73 | 78 | 1 | 2 |   | 15 |
| 2026-11-08 | 26 | 29 | 4 | 4 | 11 | 7 | 7 | 1 | 2 | 73 | 78 | 0 | 0 |   | 15 |
| 2026-11-09 | 62 | 69 | 9 | 9 | 6 | 12 | 12 | 2 | 3 | 96 | 103 | 60 | 66 |   | 15 |
| 2026-11-10 | 70 | 76 | 8 | 8 | 7 | 14 | 14 | 0 | 0 | 125 | 133 | 44 | 46 |   | 15 |
| 2026-11-11 | 73 | 80 | 9 | 9 | 6 | 15 | 15 | 0 | 0 | 140 | 150 | 18 | 21 |   | 15 |
| 2026-11-12 | 77 | 85 | 10 | 10 | 5 | 16 | 16 | 23 | 26 | 168 | 181 | 55 | 62 |   | 15 |
| 2026-11-13 | 82 | 90 | 10 | 10 | 5 | 16 | 16 | 54 | 59 | 197 | 213 | 65 | 70 |   | 15 |
| 2026-11-14 | 36 | 39 | 4 | 4 | 11 | 10 | 10 | 24 | 26 | 115 | 124 | 11 | 12 |   | 15 |
| 2026-11-15 | 9 | 10 | 1 | 1 | 14 | 7 | 7 | 0 | 0 | 62 | 68 | 0 | 0 |   | 15 |
| 2026-11-16 | 38 | 43 | 5 | 5 | 10 | 11 | 11 | 0 | 0 | 80 | 88 | 47 | 53 |   | 15 |
| 2026-11-17 | 70 | 77 | 9 | 9 | 6 | 12 | 12 | 0 | 0 | 114 | 124 | 66 | 70 |   | 15 |
| 2026-11-18 | 78 | 87 | 10 | 10 | 5 | 13 | 13 | 0 | 0 | 151 | 164 | 45 | 50 |   | 15 |
| 2026-11-19 | 82 | 92 | 11 | 11 | 4 | 14 | 14 | 23 | 26 | 179 | 195 | 55 | 62 |   | 15 |
| 2026-11-20 | 93 | 103 | 12 | 12 | 3 | 15 | 15 | 54 | 60 | 195 | 212 | 58 | 62 |   | 15 |
| 2026-11-21 | 47 | 52 | 6 | 6 | 9 | 9 | 9 | 22 | 25 | 113 | 123 | 9 | 10 |   | 15 |
| 2026-11-22 | 24 | 26 | 3 | 3 | 12 | 6 | 6 | 0 | 0 | 67 | 72 | 0 | 0 |   | 15 |
| 2026-11-23 | 60 | 66 | 8 | 8 | 7 | 11 | 11 | 0 | 0 | 90 | 96 | 59 | 64 |   | 15 |

… (158 more rows in the original file)

**Sheet: Freezer chart**

- Freezer lanes used, by day
- Accepted turns. Live from Storage by day. 15 lanes are usable.

(1 chart on this sheet)

**Sheet: Day sheet**

| Day sheet: trip plan for one day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick a date and a case. Loads stay inside legal weights. Send the straight truck first in each lane, the trailer behind it. Shows up to two of our ships. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 2026-11-14 | Case (Planned / High) |   | Planned |   |   |   |   |   |   |   |   |   |   |
| Ships alongside | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ship 1: Crest Meridian, 83 pallets |   |   |   |   |   |   |   |   |   |   |   |   |   | 9 |
| Vehicle | Trip | Chilled | Frozen | Dry | Pallets | Load, lb | Load limit, lb | Leave by | At gate | Clear, in lane | Start unload | Empty | By 14:00? |   |
| Unit 11 | 1 | 8 | 0 | 0 | 8 | 8400 | 9050 | loaded night before | 07:02 | 07:42 | 07:42 | 08:05 | Yes |   |
| Rental trailer | 1 | 0 | 22 | 0 | 22 | 30360 | 44100 | loaded night before | 07:02 | 07:42 | 08:08 | 08:40 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 11 | 2 | 8 | 0 | 0 | 8 | 8400 | 9050 | 08:49 | 09:02 | 09:42 | 09:42 | 10:06 | Yes |   |
| Rental trailer | 2 | 0 | 0 | 24 | 24 | 38880 | 44100 | 09:30 | 09:43 | 10:23 | 10:23 | 10:56 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 11 | 3 | 3 | 0 | 0 | 3 | 3150 | 9050 | 10:42 | 10:55 | 11:35 | 11:35 | 11:54 | Yes |   |
| Rental trailer | 3 | 0 | 0 | 18 | 18 | 29160 | 44100 | 11:42 | 11:55 | 12:35 | 13:00 | 13:29 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Late or no room |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| Pallets for this ship |   | 83 |   |   |   |   |   |   |   |   |   |   |   |   |
| Ship 2: Calder Dawn, 86 pallets |   |   |   |   |   |   |   |   |   |   |   |   |   | 10 |
| Vehicle | Trip | Chilled | Frozen | Dry | Pallets | Load, lb | Load limit, lb | Leave by | At gate | Clear, in lane | Start unload | Empty | By 14:00? |   |
| Unit 12 | 1 | 8 | 0 | 0 | 8 | 8400 | 9270 | loaded night before | 07:02 | 07:42 | 07:42 | 08:05 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 20 | 1 | 0 | 0 | 24 | 24 | 38880 | 44400 | loaded night before | 07:02 | 07:42 | 08:08 | 08:42 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 12 | 2 | 6 | 0 | 0 | 6 | 6300 | 9270 | 08:46 | 08:59 | 09:39 | 09:39 | 10:01 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 20 | 2 | 0 | 8 | 16 | 24 | 36960 | 44400 | 09:31 | 09:44 | 10:24 | 10:24 | 10:57 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Unit 20 | 3 | 8 | 16 | 0 | 24 | 30480 | 44400 | 11:47 | 12:00 | 12:40 | 13:00 | 13:33 | Yes |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |
| Late or no room |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| Pallets for this ship |   | 86 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| Costs and revenue |   |   |
|---|---|---|
| Wage and fuel figures are not in the folder. Fill them in and the last line follows. |   |   |
| Calder rate, per pallet | 61 | Layla's letter, term 1 |
| Pallets in accepted turns | 2190 |   |
| Revenue, accepted turns | 133590 |   |
| Revenue, all 31 turns | 166652 |   |
| Revenue given up on the turns refused | 33062 |   |
| Rental trailer, per Saturday | 1180 | OLC-3381, up to 10 hours on duty, fuel included |
| Saturdays booked | 23 | Rental trailer sheet |
| Rental trailer, season | 27140 | Minimum 12 Saturdays |
| of which Saturdays for Crest alone | 5900 | Needed with or without Calder |
| Relief Class A driver: hours in the season |   | To fill in |
| Relief driver: cost per hour |   | To fill in |
| Two seasonal handlers: hours in the season |   | To fill in |
| Handlers: cost per hour |   | To fill in |
| Fuel and other, season |   | To fill in |
| Left after rental trailer and the lines above | 106450 | Before overtime and anything not listed |
| The freezer containers, quote SBR-26-0417 (not recommended) |   |   |
| Season price, two containers | 20690 | Quote total, 7 months minimum |
| Running current at 460 V, each, amps | 18.5 | Quote |
| Same load at our 208 V, each, amps | 40.9135 | We have no 480 V service, so a transformer would be needed |
| Two containers at 208 V, amps | 81.8269 |   |
| Spare breaker, amps | 60 | Panel P2, data sheet |
| Building peak today, amps | 268 | Load check January 2026 |
| Peak with two containers, amps | 349.827 |   |
| Main, amps | 400 | Data sheet |
| Peak with two containers, share of main | 0.8746 |   |
| More turns the containers would let us take | 0 | The six refusals are truck and gate time, not storage |
| What a failed turn costs under Calder's term 3 |   |   |
| Charge per pallet left behind | 350 |   |
| Charge if more than 10% of a turn misses | 12500 | And Calder may withdraw the remaining turns |
| Example: 19 December, Dawn pallets late if taken | 22 |   |
| Charge for that one turn | 20200 | Against \$5,246 revenue for the turn. Assumes both charges apply. |

**Sheet: Last season**

| Last season, summarized |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sizing for the existing accounts comes from here. Live formulas over the two data sheets. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Pallets per unit of demand |   |   |   |   |   |   |   |   |   |   |   |
| Account | Turns | Guest-nights | Frozen | Chilled | Dry | Total | Frozen per 1,000 guest-nights | Chilled per 1,000 | Dry per 1,000 | Average per turn, total | Highest turn, total |
| PCC | 27 | 341775 | 526 | 463 | 1012 | 2001 | 1.539 | 1.3547 | 2.961 | 74.1111 | 79 |
| HBL | 17 | 223385 | 345 | 300 | 666 | 1311 | 1.5444 | 1.343 | 2.9814 | 77.1176 | 90 |
| BME | 12 | 7651 | 24 | 36 | 49 | 109 | 3.1368 | 4.7053 | 6.4044 | 9.0833 | 10 |
| OSR | 8 | 7656 | 16 | 16 | 42 | 74 | 2.0899 | 2.0899 | 5.4859 | 9.25 | 10 |
| Crest and Amundal use nearly the same pallets per guest-night, so next season is sized on guests x nights. The small ships hardly vary, so they are sized at last season's average per turn. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Minutes at the terminal, by number of ships alongside |   |   |   |   |   |   |   |   |   |   |   |
| Ships alongside | Days | Vehicle entries | Gate inspection, average | Wait for position, average (meal hour left out) | Trailer unload of 24, average | Truck unload, average |   |   |   |   |   |
| 1 | 18 | 88 | 7.9886 | 5.0341 | 33.0833 | 25.1463 |   |   |   |   |   |
| 2 | 21 | 105 | 22.5238 | 17.9479 | 33.119 | 25.2963 |   |   |   |   |   |
| 3 | 5 | 24 | 51.3333 | 47.6111 | 33.6 | 25.2308 |   |   |   |   |   |
| The log shows the terminal often worked two or three of our vehicles at one ship at once. The written terms (3.1) allow one. The plan follows the written terms. The setting on Inputs turns this off. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Truck weights last season |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Trips | Trips over max gross | Heaviest overload, lb | Average overload, lb |   |   |   |   |   |   |   |
| Unit 11 | 62 | 50 | 7510 | 3442 |   |   |   |   |   |   |   |
| Unit 12 | 47 | 25 | 5970 | 4501.2 |   |   |   |   |   |   |   |
| Unit 20 | 108 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 4. Freezer at its fullest last season |   |   |   |   |   |   |   |   |   |   |   |
| Most frozen pallets on hand at close of day: 54 of 160 positions, on 7 January 2026. Those 54 pallets used 9 of the 15 usable lanes. |   |   |   |   |   |   |   |   |   |   |   |
| No lane held two voyages on any day, because only the pallet at the aisle end can be reached. Lanes run out long before positions do. |   |   |   |   |   |   |   |   |   |   |   |
| Pallet weights, gross lb per pallet (accepted receipts) |   |   |   |   |   |   |   |   |   |   |   |
| Frozen | 1378.93 |   |   |   |   |   |   |   |   |   |   |
| Chilled | 1049.36 |   |   |   |   |   |   |   |   |   |   |
| Dry | 1621.31 |   |   |   |   |   |   |   |   |   |   |
| 5. Every voyage |   |   |   |   |   |   |   |   |   |   |   |
| Account | Voyage | Vessel | Sail date | Nights | Guests | Guest-nights | Frozen | Chilled | Dry | Total |   |
| PCC | CV2541 | Crest Voyager | 2025-10-11 | 7 | 1750 | 12250 | 17 | 17 | 37 | 71 |   |
| HBL | AM612 | Amundal | 2025-10-14 | 10 | 1195 | 11950 | 18 | 16 | 37 | 71 |   |
| PCC | CV2542 | Crest Voyager | 2025-10-18 | 7 | 1775 | 12425 | 18 | 16 | 39 | 73 |   |
| OSR | RV088 | R/V Thomas Almeda | 2025-10-21 | 24 | 36 | 864 | 2 | 2 | 5 | 9 |   |
| HBL | AM613 | Amundal | 2025-10-24 | 11 | 1205 | 13255 | 21 | 18 | 39 | 78 |   |
| PCC | CV2543 | Crest Voyager | 2025-10-25 | 7 | 1799 | 12593 | 20 | 18 | 37 | 75 |   |
| PCC | CV2544 | Crest Voyager | 2025-11-01 | 7 | 1800 | 12600 | 20 | 16 | 39 | 75 |   |
| HBL | AM614 | Amundal | 2025-11-04 | 10 | 1209 | 12090 | 19 | 15 | 36 | 70 |   |
| PCC | CV2545 | Crest Voyager | 2025-11-08 | 7 | 1817 | 12719 | 20 | 18 | 37 | 75 |   |
| OSR | RV089 | R/V Cordell | 2025-11-12 | 24 | 38 | 912 | 2 | 2 | 5 | 9 |   |
| HBL | AM615 | Amundal | 2025-11-14 | 12 | 1231 | 14772 | 23 | 20 | 47 | 90 |   |
| PCC | CV2546 | Crest Voyager | 2025-11-15 | 7 | 1845 | 12915 | 19 | 16 | 38 | 73 |   |
| PCC | CV2547 | Crest Voyager | 2025-11-22 | 7 | 1748 | 12236 | 20 | 17 | 36 | 73 |   |
| HBL | AM616 | Amundal | 2025-11-26 | 11 | 1207 | 13277 | 20 | 18 | 40 | 78 |   |
| PCC | CV2548 | Crest Voyager | 2025-11-29 | 7 | 1848 | 12936 | 20 | 18 | 39 | 77 |   |
| OSR | RV090 | R/V Thomas Almeda | 2025-12-03 | 28 | 38 | 1064 | 2 | 2 | 5 | 9 |   |
| PCC | CV2549 | Crest Voyager | 2025-12-06 | 7 | 1763 | 12341 | 19 | 17 | 38 | 74 |   |
| HBL | AM617 | Amundal | 2025-12-07 | 10 | 1252 | 12520 | 19 | 17 | 38 | 74 |   |
| PCC | CV2550 | Crest Voyager | 2025-12-13 | 7 | 1849 | 12943 | 19 | 18 | 38 | 75 |   |
| HBL | AM618 | Amundal | 2025-12-17 | 11 | 1196 | 13156 | 20 | 18 | 37 | 75 |   |
| PCC | CV2551 | Crest Voyager | 2025-12-20 | 7 | 1811 | 12677 | 22 | 16 | 37 | 75 |   |
| PCC | CV2552 | Crest Voyager | 2025-12-27 | 7 | 1814 | 12698 | 19 | 18 | 39 | 76 |   |
| HBL | AM619 | Amundal | 2025-12-28 | 11 | 1257 | 13827 | 22 | 20 | 44 | 86 |   |
| PCC | CV2553 | Crest Voyager | 2026-01-03 | 7 | 1806 | 12642 | 17 | 17 | 38 | 72 |   |
| HBL | AM620 | Amundal | 2026-01-08 | 10 | 1235 | 12350 | 20 | 17 | 34 | 71 |   |
| BME | BM2601 | Vagabunda | 2026-01-08 | 7 | 95 | 665 | 2 | 3 | 5 | 10 |   |
| PCC | CV2554 | Crest Voyager | 2026-01-10 | 7 | 1788 | 12516 | 21 | 17 | 37 | 75 |   |
| OSR | RV091 | R/V Cordell | 2026-01-13 | 18 | 38 | 684 | 2 | 2 | 5 | 9 |   |
| BME | BM2602 | Vagabunda | 2026-01-15 | 7 | 89 | 623 | 2 | 3 | 4 | 9 |   |
| PCC | CV2555 | Crest Voyager | 2026-01-17 | 7 | 1835 | 12845 | 20 | 17 | 42 | 79 |   |
| HBL | AM621 | Amundal | 2026-01-18 | 11 | 1221 | 13431 | 22 | 18 | 38 | 78 |   |

… (33 more rows in the original file)

… (6 more sheets in the original file: Calc deliveries, Calc trips plan, Calc trips high, Calc trips all31, Data receipts, Data gate log)

## Memo\_to\_Bruce\_Calder\_turns.docx

[Open the file](output/Memo_to_Bruce_Calder_turns.docx) · Word document, 81 KB

**Memo**

**To** Bruce Ruiz

**Copies** Mason Khoury, Tunde Bergstrom

**From**

**Date** 13 April 2026

**Subject Calder winter turns: yes to 25 of 31, no to the freezer containers**

##### What to do

1.  **Let Roy Thompson's quote lapse this Friday, 17 April.** The two containers cost \$20,690 for the season and would not get us one more turn. The six turns we have to refuse fail on truck and gate time. The freezer holds the other 25 if Calder's frozen trailers arrive five days before sailing instead of twelve, and the reply to Layla asks for that.

2.  **Say yes to 25 turns and no to six: numbers 8, 14, 15, 21, 22 and 26.** Calder's minimum is 20. The reply is ready to sign and is due Friday 24 April.

3.  **Before you sign it, have Otay Lakes confirm its trailer and driver for 23 Saturdays, \$27,140.** Eighteen of the 25 turns fail without it. Otay needs the named dates by 1 May. The list is in the workbook.

4.  **Hire for November:** one relief driver with a Class A license and a TWIC, and two seasonal handlers.

5.  **Stop loading Units 11 and 12 with 12 pallets, starting now.** On last season's pallet weights they ran over their legal maximum on 75 of 109 trips.

The 25 turns are 2,190 pallets, or \$133,590 at Layla's \$61. After the Otay trailer, \$106,450 is left to cover wages, fuel and overtime. There are no wage or fuel figures in the folder, so the margin is still open. The Costs sheet has cells for them.

##### The six turns to refuse

| **No.** | **Turn**                   | **Also in port that morning**                | **Pallets late if we took it**                 |
|---------|----------------------------|----------------------------------------------|------------------------------------------------|
| 8       | Dawn, Sat 19 Dec           | Crest (ours), Coral Monarch                  | 43 of 169                                      |
| 14, 15  | Dawn and Reach, Sat 16 Jan | Crest (ours)                                 | 144 of 270 with both; 45 of 171 with Dawn only |
| 21      | Reach, Sun 14 Feb          | Amundal (ours)                               | 82 of 202                                      |
| 22      | Dawn, Sat 20 Feb           | Crest (ours), Solandra overnight from Friday | 45 of 171                                      |
| 26      | Dawn, Sat 13 Mar           | Crest (ours), Pacific Halcyon                | 44 of 170                                      |

The late counts are for our two or three ships together, with the Otay trailer already working on the Saturdays. Crest or Amundal would miss pallets too. Under Calder's terms a turn that misses by more than 10% costs \$12,500, plus \$350 for each pallet left behind, and Calder may pull the remaining turns.

More trucks would not rescue the Saturdays. The terminal allows us four vehicles a day, and with the Otay trailer we are at four. The Sunday would need at least two rented trailers, and Otay does not run Sundays.

##### Trucks are the limit

Tunde's estimate is 192 pallets by 14:00. Three things bring it down.

- **Weight.** Twelve is the floor space. Unit 11 can legally carry 9,050 lb and Unit 12 9,270 lb. That is 8 chilled, 6 frozen or 5 dry pallets.

- **The gate.** The two-hour average mixes quiet and busy days. Unit 20's round trip took 1 h 40 with one ship in, 2 h 25 with two and 4 h 10 with three. Nothing is unloaded from 12:00 to 13:00. So a trailer makes three trips before 14:00 with two ships in, and two trips with three.

- **Crest is bigger.** The Meridian carries about 2,050 guests against 1,810 on the Voyager. At last season's rate that is 84 pallets, not 74. With Dawn's 86, a shared Saturday is 170.

| **Most we can land by 14:00, against 170 for Crest and Dawn** | **Two ships in** | **Three ships in** |
|---------------------------------------------------------------|------------------|--------------------|
| Our own three vehicles                                        | 120              | 80                 |
| With the Otay trailer                                         | **192**          | 128                |

On the 17 Saturdays we share with Crest and accept, the last pallet comes off at about 13:33, or 13:42 if Calder runs 10% over. Last season nine of our two-ship days finished between 13:21 and 13:31, so this is not new, but there is little slack.

##### The freezer is fine if frozen comes later

Mason is right that he has never had more than 60 pallets in there. The most last season was 54. But only the aisle end of a lane can be reached, so each voyage needs its own lanes, and those 54 pallets used 9 of the 15 lanes we have. A Calder trailer takes three. At twelve days before sailing the trailers overlap, and we would need up to 17 lanes, with no room on 13 nights. At five days the most is 14.

(picture)

The containers could not run here in any case. They need 460 V, and we have 208 V. Through a transformer the pair would draw 82 A, against one spare 60 A breaker. Layla's letter says her desk books to our calendar, so the five days should not be a fight. If you want to be sure before Roy's price runs out, call her this week and ask.

Cooler and dry stay inside their limits: at most 77 of 96 and 248 of 280 positions, with every account running high.

##### Assumptions and risks in the 25

- **A third ship is added.** Berths are as issued on 16 March and may move. On any of the 17 shared Saturdays a third ship would make both Crest and Dawn miss. A Reach day would fail with three ships too. The reply asks Layla for notice, and for no charges on a turn this happens to.

- **Unit 20 or the Otay trailer is down on a shared Saturday.** About 62 Dawn pallets would miss. Otay has no second unit for Saturdays. Ask what it does about a breakdown before you book.

- **A frozen trailer runs late.** Five days is also Calder's own quality deadline, so there is no slack. The reply offers earlier slots for most Dawn turns.

- **Calder's terms.** The reply accepts her \$61 rate and her charges. If you want to argue either, do it before signing.

- **Calder's pallet weights.** Her letter does not give them, so ours are used. The reply asks for them.

- **Gate times.** The plan uses last season's averages and the written rule that a ship works one of our vehicles at a time. The gate log shows the terminal often worked several at once. If that goes on we finish earlier, but the same six turns still fail.

- **Volumes.** All 25 still make 14:00 with Calder 10% over and the other accounts 5% over. Reach on 20 December is the closest, at 13:57.

##### Crest, Amundal and the crew

Five of the 23 Otay Saturdays are for Crest alone, with or without Calder: 24 October, 19 December, 16 January, 20 February and 13 March. Three ships are in, and at legal weights our own trucks would leave 12 to 14 Crest pallets behind.

Amundal's voyages go from 10 to 12 nights up to 14 to 17, so its turns grow from 77 pallets to between 102 and 124. Our own trucks can do them. The five Sundays with a second ship in are tight: 18 October, 15 November, 14 February, 14 March and 28 March. The small-ship loads weigh about 12,500 lb, so they need two truck trips or Unit 20.

Why hire: we have three drivers for three vehicles and no cover, and on 16 weekends we turn ships on Saturday and again on Sunday or Monday. The busiest receiving day goes from 40 pallets to 84. Two handlers is a judgment; Mason should confirm it.

##### Who does what

| **By**               | **Who**      | **What**                                                     |
|----------------------|--------------|--------------------------------------------------------------|
| Now                  | Tunde        | Load Units 11 and 12 to 8 chilled, 6 frozen or 5 dry         |
| Fri 17 April         | Bruce        | Let the container quote lapse                                |
| Thu 23 April         | Tunde        | Get Otay to hold the 23 Saturdays; ask about breakdown cover |
| Fri 24 April         | Bruce        | Sign and send the reply to Layla                             |
| Fri 1 May            | Tunde        | Send Otay the named dates                                    |
| August               | Bruce, Mason | Start hiring. A new TWIC can take weeks                      |
| Each new berth issue | Mason        | Update the Berths sheet and check Truck days for red         |

## Reply\_to\_Layla\_Montgomery\_Calder.docx

[Open the file](output/Reply_to_Layla_Montgomery_Calder.docx) · Word document, 39 KB

**Silver Strand Ship Stores LLC**

1640 National Avenue, Unit B, San Diego, CA

April 2026

Layla Montgomery  
Manager, Port Operations, West Coast  
Calder Pacific Cruises  
2400 Harbor Center Way, Long Beach, CA

**San Diego stores, winter 2026-27: our answer on the 31 turns (your ref. CPC-SD-2627-04)**

Dear Layla,

Thank you for your letter of 8 April. We can take **25 of the 31 turns**, 2,190 pallets on your planning figures. We have to decline six: numbers 8, 14, 15, 21, 22 and 26. The table on the next page gives our answer turn by turn.

On five of the six, all Saturdays, three ships are alongside and share one gate, and we already have a turn under contract that morning. On Sunday 14 February we also have a turn under contract. On those days we could not promise every pallet ship side by 14:00, and we would rather tell you now.

We confirm the 25 on the terms in your letter, including up to 10% over your planning figures in any class. To hold them we need the following from you.

1.  **Frozen five days before sailing, not twelve.** Please change the routing guide to the dates in the table, which are within your QA release. Book the trailer for 06:00, except on 4 January and 1 March, when 13:00 suits us because we are turning Calder Reach. If your carrier wants time in hand, we can take Calder Dawn's frozen on the Friday eight days before sailing, except for turns 7 and 25.

2.  **Saturday produce after the trucks have gone.** For the Sunday turns, please book the Saturday chilled delivery between 12:30 and 14:00. For the two Monday turns (12 and 24), please send 60% of the chilled on the Friday and 40% on the Saturday, also between 12:30 and 14:00.

3.  **Dry for the Monday turns off the ship-day Saturdays.** Please send the first half for turn 12 on Thursday 24 December and for turn 24 on Friday 19 February.

4.  **Average gross pallet weights** for frozen, chilled and dry, by Friday 15 May, so that we can plan the truck loads.

5.  **Word of any berth change the day you hear of it.** Our answer rests on the terminal's berth schedule, Issue 3 of 16 March. If a third ship is added on a day when we have confirmed a turn, we ask that you and we agree what to do with that turn, and that the charges in your term 3 do not apply to it. Saturday 6 February already has three ships, and we confirm it as it stands.

We will work to your final counts seven days before each sailing. If anything here causes you difficulty, please call me before you publish the port plan.

We look forward to having Calder Dawn and Calder Reach with us this winter.

Yours sincerely,

Bruce Ruiz  
Silver Strand Ship Stores LLC

**Our answer by turn**

| **No.** | **Vessel**    | **San Diego turn** | **Pallets** | **Our answer** | **Frozen on our floor** |
|---------|---------------|--------------------|-------------|----------------|-------------------------|
| 1       | Calder Dawn   | Sat 14 Nov 2026    | 86          | **Yes**        | Mon 9 Nov 2026          |
| 2       | Calder Dawn   | Sat 21 Nov 2026    | 86          | **Yes**        | Mon 16 Nov 2026         |
| 3       | Calder Reach  | Sun 22 Nov 2026    | 91          | **Yes**        | Tue 17 Nov 2026         |
| 4       | Calder Dawn   | Sat 28 Nov 2026    | 86          | **Yes**        | Mon 23 Nov 2026         |
| 5       | Calder Dawn   | Sat 5 Dec 2026     | 86          | **Yes**        | Mon 30 Nov 2026         |
| 6       | Calder Reach  | Sun 6 Dec 2026     | 91          | **Yes**        | Tue 1 Dec 2026          |
| 7       | Calder Dawn   | Sat 12 Dec 2026    | 86          | **Yes**        | Mon 7 Dec 2026          |
| 8       | Calder Dawn   | Sat 19 Dec 2026    | 86          | **No**         |                         |
| 9       | Calder Reach  | Sun 20 Dec 2026    | 99          | **Yes**        | Tue 15 Dec 2026         |
| 10      | Calder Dawn   | Sat 26 Dec 2026    | 86          | **Yes**        | Mon 21 Dec 2026         |
| 11      | Calder Dawn   | Sat 2 Jan 2027     | 86          | **Yes**        | Mon 28 Dec 2026         |
| 12      | Calder Reach  | Mon 4 Jan 2027     | 79          | **Yes**        | Wed 30 Dec 2026         |
| 13      | Calder Dawn   | Sat 9 Jan 2027     | 86          | **Yes**        | Mon 4 Jan 2027          |
| 14      | Calder Dawn   | Sat 16 Jan 2027    | 86          | **No**         |                         |
| 15      | Calder Reach  | Sat 16 Jan 2027    | 99          | **No**         |                         |
| 16      | Calder Dawn   | Sat 23 Jan 2027    | 86          | **Yes**        | Mon 18 Jan 2027         |
| 17      | Calder Dawn   | Sat 30 Jan 2027    | 86          | **Yes**        | Mon 25 Jan 2027         |
| 18      | Calder Reach  | Sun 31 Jan 2027    | 91          | **Yes**        | Tue 26 Jan 2027         |
| 19      | Calder Dawn   | Sat 6 Feb 2027     | 86          | **Yes**        | Mon 1 Feb 2027          |
| 20      | Calder Dawn   | Sat 13 Feb 2027    | 86          | **Yes**        | Mon 8 Feb 2027          |
| 21      | Calder Reach  | Sun 14 Feb 2027    | 99          | **No**         |                         |
| 22      | Calder Dawn   | Sat 20 Feb 2027    | 86          | **No**         |                         |
| 23      | Calder Dawn   | Sat 27 Feb 2027    | 86          | **Yes**        | Mon 22 Feb 2027         |
| 24      | Calder Reach  | Mon 1 Mar 2027     | 105         | **Yes**        | Wed 24 Feb 2027         |
| 25      | Calder Dawn   | Sat 6 Mar 2027     | 86          | **Yes**        | Mon 1 Mar 2027          |
| 26      | Calder Dawn   | Sat 13 Mar 2027    | 86          | **No**         |                         |
| 27      | Calder Dawn   | Sat 20 Mar 2027    | 86          | **Yes**        | Mon 15 Mar 2027         |
| 28      | Calder Dawn   | Sat 27 Mar 2027    | 86          | **Yes**        | Mon 22 Mar 2027         |
| 29      | Calder Dawn   | Sat 3 Apr 2027     | 86          | **Yes**        | Mon 29 Mar 2027         |
| 30      | Calder Dawn   | Sat 10 Apr 2027    | 86          | **Yes**        | Mon 5 Apr 2027          |
| 31      | Calder Dawn   | Sat 17 Apr 2027    | 86          | **Yes**        | Mon 12 Apr 2027         |
|         | **Confirmed** | **25 turns**       | **2,190**   |                |                         |
