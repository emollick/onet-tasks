# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Parcel7\_Traffic\_Calculations.xlsx

[Open the file](output/Parcel7_Traffic_Calculations.xlsx) · Excel workbook, 566 KB

**Sheet: Summary**

| Parcel 7, Harborline Cold Storage: traffic calculations |   |   |   |
|---|---|---|---|
| Supports the review memo of August 21, 2026. Every figure here is a live link to the sheet that calculates it. |   |   |   |
| Figure used in the memo | Value | Compare with | Where it comes from |
| Dock Road, vehicles a day today | 1632.33 |   | Trips; tube, April 21 to 23 |
| Vehicles a day added by Harborline | 629.257 | 0.3855 | Trips; file 04 and Cheektowaga gate rates. Second figure: increase |
| Eastbound cars in the first 15 minutes after 3:00 PM, May 13 | 41 | 71 | Second figure: normal week |
| Share of a shift that drives out in the first 15 minutes | 0.7091 |   | Gate profile |
| Room between the stop line and the track, ft | 206 |   | Plan check |
| Eastbound line today at 3:00 PM, ft | 186.667 | 206 | No project |
| Eastbound line, 7:00 / 3:00 / 11:00, ft | 316.609 | 206 | 0700 |
| Eastbound line, 7:30 / 3:30 / 11:30, ft | 299.389 | 206 | 0730 |
| Eastbound line, 8:00 / 4:00 / 12:00, ft | 243.258 | 206 | 0800 |
| Eastbound line, 6:00 / 2:00 / 10:00, ft | 191.657 | 206 | 0600 |
| Eastbound line, recommended with conditions, ft | 186.219 | 206 | 0630 + conditions |
| Left-turn line from NY 5, 7:00 option, ft | 272.893 | 225 | 0700 |
| Left-turn line, 7:30 option, ft | 243.582 | 225 | 0730 |
| Left-turn line, 8:00 option, ft | 320.012 | 225 | 0800 |
| Left-turn line, recommended, ft | 176.423 | 225 | 0630 + conditions |
| Days of 63 with gates down in the last 15 min before 6:00 AM | 56 | 61 | Crossing. Second figure: before 2:00 PM |
| Same, before 6:30 AM | 0 | 1 | Crossing. Second figure: before 2:30 PM |
| Average truck check-in at Cheektowaga, minutes | 3.9721 | 2 | Truck gate. Second figure: study |
| Trucks at the gate, 95th percentile, one lane | 13 | 2 | Truck gate. Second figure: trucks that fit |
| Trucks at the gate, 95th percentile, two lanes | 3 | 4 | Truck gate. Second figure: trucks that fit |
| Cars parked at shift change | 184.403 | 209 | Parking. Second figure: spaces |
| Study rows we reproduced | 30 | 30 | Study check |
| How to follow a number |   |   |   |
| Start at Compare, then open the sheet named for the shift option and the row for the time of day. Each cell shows its formula. |   |   |   |
| Option sheets read Base volumes (traffic without Harborline), Gate profile (when staff drive in and out) and Inputs (timing, staffing, trucks, rules). |   |   |   |
| Those read the four Raw sheets, which are the files in the folder copied without change. |   |   |   |
| File numbers: 01 study, 02 plan PDF, 03 plan DXF, 04 operations letter, 05 turning count, 06 tube, 07 crossing recorder, 08 gate record, 09 signal timing, 10 rules, 11 tenant register, 12 railway email. |   |   |   |
| Study review lists each point where we differ from the study or the plan. |   |   |   |
| Assumptions |   |   |   |
| 1. Dock Road staff will drive as Cheektowaga staff do: about 0.86 cars per person, arriving and leaving on the same pattern around the shift times. |   |   |   |
| 2. Dock Road traffic in the week of April 20 is a normal week. Both press lines were running and the Port terminal was at navigation season strength. |   |   |   |
| 3. The lane split counted on May 13 holds in a normal week. |   |   |   |
| 4. Harborline trucks are spread evenly within each hour. Truck hours do not change with the shift times, because customers and dock doors set them (file 04). |   |   |   |
| 5. Employees split 50/50 north and south; trucks 30/70 (file 01). |   |   |   |
| 6. Office staff work 8:00 AM to 4:30 PM under every option as proposed, and 8:30 AM to 5:00 PM with our conditions. The letter does not say whether office hours can move. |   |   |   |
| 7. Winter weather, construction traffic and weekends are not covered. Weekend staffing is one-third on one shift and Basin Stamping is closed. |   |   |   |

**Sheet: Study review**

| What the study and plan say, and what we found |   |   |   |   |   |
|---|---|---|---|---|---|
| For Bexley Creek and Kessler Point: each item, where it is, our figure and the sheet that shows it. |   |   |   |   |   |
| No. | Study or plan | Where | Our finding | Our source | Sheet |
| 1 | Traffic count on May 13, 2026 is "considered typical" | Study 3.2 | It was not. Press line 2 at Basin Stamping was down May 11 to 22, with about 52 day, 43 afternoon and 16 night staff on layoff. Eastbound at 3:00 to 3:15 PM was 41 vehicles; a normal week is 71. | File 11 Notices, May 6; file 06 | Base volumes, Trips |
| 2 | Commuter peak hours are "the critical condition" | Study 4.1 | True for NY 5. Not for Dock Road, whose busiest 15 minutes are the 3:00 PM release. The study did not analyze any shift change. | File 05, file 06 | Base volumes |
| 3 | 42 morning and 46 evening trips | Study 4.1, Table 3 | Reasonable for the commuter hours. The hour around a shift change has about 165, nearly four times as many. | File 04, file 08 | Trips |
| 4 | Queue of 100 ft or less, short of the 212 ft to the crossing | Study 1, 6 | True for the hours studied. With a 3:00 PM shift the line is over 300 ft. | Option sheets | Compare |
| 5 | All lane groups at level of service D or better | Study 1, Table 5 | In the highest 15 minutes the left turn from NY 5 passes the 55 s limit at 7:45 AM with office staff at 8:00 AM, under every shift option. With a 7:00 AM shift it is 79 s at 6:45 AM. | Option sheets | Compare |
| 6 | Flow divided by the intersection peak hour factor | Study App. B | Rule 4.1 asks for the highest 15 minutes of each lane group. The intersection factor (0.96, 0.98) hides the Dock Road surge. | File 10, rule 4.1 | Option sheets |
| 7 | Queues at 25 ft per vehicle | Study 6 | Rule 4.2 asks for 75 ft for a tractor-trailer. | File 10, rule 4.2 | Option sheets |
| 8 | Crossing is more than 200 ft away, so "interconnection is not required" | Study 7.1 | 200 ft is where the MUTCD says preemption should be provided. Beyond it, the MUTCD says to consider queue lengths, traffic mix and train frequency. The study did not check the queue at the hour when it is longest. (We worked from knowledge of the manual; the text was not in the folder.) | MUTCD, chapter on grade crossing signals | Compare |
| 9 | "No objection" to 7:30, 3:30 and 11:30 | Study 8 | Not tested. At 3:30 PM the State signal is on the PM plan, with 18 s of green in 120 s for Dock Road instead of 24 s in 100 s, and the Port terminal day crew is leaving. | File 09, file 11 | 0730, Compare |
| 10 | Check-in takes two minutes; three trucks at the gate | Study 7.3; letter 3 | Cheektowaga check-ins average 4.0 minutes. On the study's method the 95th percentile is then 13 trucks. | File 08 | Truck gate |
| 11 | Four stacking spaces | Plan C-101 note 4, C-102; Study 7.3 | The plan draws 39.5 ft single-unit trucks. Two 75 ft tractor-trailers fit. | File 03, file 10 rule 4.2 | Plan check, Truck gate |
| 12 | 120 people need parking | Study 7.4 | Both shifts are on site at the change. About 185 cars against 209 spaces. Adequate. | File 08 | Parking |
| 13 | Opening year 2027 | Study 5 | Rule 3.4 asks for the first full year of operation, 2028. One more year of 0.5 percent growth changes nothing material. | File 10, rule 3.4 | Base volumes |
| 14 | Truck trips 30 percent north, 70 percent south | Study 4.2 | Stated, but Figure 2 splits all trips evenly. Small effect in the commuter hours. | Study Figure 2, Table 3 | Inputs |
| 15 | Crash record: "no pattern" | Study 3.3 | The one crossing crash was at 3:06 PM, when Basin Stamping lets out, with an eastbound car stopped in line and hit by the gate arm. Three rear-end crashes were in the left-turn bay taper. | Study Table 2 | Compare |
| 16 | Signed by a New York P.E. (rule 3.2) | Study cover | The copy in the folder names the principal in charge but carries no signature or seal. | File 01 | None |
| 17 | Drive spacing, sight distance | Study 7.2, plan | We agree. Drive A is 188 ft from the rail; the rule is 150 ft. | File 03 | Plan check |
| 18 | Capacity arithmetic | Study App. B | We reproduced every row. | File 01 | Study check |
| 19 | Two to four train movements a day | Study 3.1 | Agrees with the recorder: three regular jobs and 14 extras in 63 weekdays. The study does not give the times. | File 07, file 12 | Crossing |

**Sheet: Compare**

| The five shift options side by side |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Worst 15 minutes of the day for each measure. All values are read from the option sheets. |   |   |   |   |   |   |   |   |   |   |
| Measure | Without Harborline | 6:00 / 2:00 / 10:00 | 6:30 / 2:30 / 10:30 | 6:30 / 2:30 / 10:30 with conditions | 7:00 / 3:00 / 11:00 (study) | 7:30 / 3:30 / 11:30 (Harborline) | 8:00 / 4:00 / 12:00 |   |   |   |
| Dock Road eastbound: longest 95th percentile line, ft | 186.667 | 191.657 | 191.027 | 186.219 | 316.609 | 299.389 | 243.258 |   |   |   |
| at | 15:00 | 15:00 | 15:00 | 15:00 | 15:00 | 15:30 | 16:00 |   |   |   |
| room clear of the track, ft | 206 | 206 | 206 | 206 | 206 | 206 | 206 |   |   |   |
| vehicles in that line, longer lane | 7 | 7 | 7 | 7 | 12 | 11 | 9 |   |   |   |
| highest v/c, either lane | 0.3886 | 0.413 | 0.4144 | 0.4034 | 0.6713 | 0.866 | 0.6449 |   |   |   |
| highest delay, s | 49.5634 | 51.7827 | 51.7827 | 51.0345 | 55.7931 | 82.4487 | 60.9961 |   |   |   |
| Left turn from NY 5: longest 95th percentile line, ft | 157.627 | 195.124 | 195.124 | 176.423 | 272.893 | 243.582 | 320.012 |   |   |   |
| at | 06:45 | 07:45 | 07:45 | 06:45 | 06:45 | 07:15 | 07:45 |   |   |   |
| bay length, ft | 225 | 225 | 225 | 225 | 225 | 225 | 225 |   |   |   |
| highest v/c | 0.4001 | 0.5587 | 0.5587 | 0.5215 | 0.8285 | 0.6808 | 0.9348 |   |   |   |
| highest delay, s | 52.7453 | 58.3991 | 58.3991 | 54.6444 | 78.7005 | 67.1136 | 95.9554 |   |   |   |
| Southbound NY 5: highest v/c | 0.6212 | 0.6218 | 0.6218 | 0.6218 | 0.6584 | 0.6262 | 0.6218 |   |   |   |
| Southbound NY 5: highest delay, s | 23.1379 | 23.1863 | 23.1863 | 23.1863 | 24.347 | 23.6252 | 23.1863 |   |   |   |
| Days of 63 with gates down, last 15 min before AM start | n/a | 56 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Days of 63 with gates down, last 15 min before PM start | n/a | 61 | 1 | 1 | 0 | 0 | 0 |   |   |   |
| Eastbound line clear of the track? | Yes | Yes | Yes | Yes | No | No | No |   |   |   |
| Left-turn line fits the bay? | Yes | Yes | Yes | Yes | No | No | No |   |   |   |
| Delay and v/c within rule 4.1? | Yes | No | No | Yes | No | No | No |   |   |   |
| Arrivals clear of the regular trains? | n/a | No | Yes | Yes | Yes | Yes | Yes |   |   |   |
| Result | Passes | Fails | Fails | Passes | Fails | Fails | Fails |   |   |   |
| At the shift change itself |   |   |   |   |   |   |   |   |   |   |
| Eastbound, first 15 minutes after the day shift ends | Without Harborline (3:00 PM) | 6:00 / 2:00 / 10:00 | 6:30 / 2:30 / 10:30 | 6:30 / 2:30 / 10:30 with conditions | 7:00 / 3:00 / 11:00 (study) | 7:30 / 3:30 / 11:30 (Harborline) | 8:00 / 4:00 / 12:00 |   |   |   |
| Vehicles leaving Dock Road, both lanes | 71.5 | 72.5143 | 70.8476 | 69.0976 | 132.014 | 99.3476 | 75.2643 |   |   |   |
| 95th line, left lane, ft | 186.667 | 182.107 | 156.052 | 151.645 | 316.609 | 288.922 | 208.381 |   |   |   |
| 95th line, right lane, ft | 162.676 | 189.187 | 162.141 | 151.794 | 299.166 | 299.389 | 243.258 |   |   |   |
| Delay, left lane, s | 34.5957 | 33.6064 | 33.5433 | 33.3444 | 42.693 | 66.7151 | 56.1211 |   |   |   |
| Delay, right lane, s | 33.9461 | 34.9974 | 34.7008 | 34.1056 | 43.774 | 82.4487 | 60.9961 |   |   |   |
| v/c, left lane | 0.3886 | 0.3392 | 0.3357 | 0.326 | 0.6698 | 0.7512 | 0.5719 |   |   |   |
| v/c, right lane | 0.3405 | 0.3936 | 0.3795 | 0.3542 | 0.6713 | 0.866 | 0.6449 |   |   |   |
| Left turn from NY 5, last 15 minutes before the day shift starts | Without Harborline (6:45 AM) | 6:00 / 2:00 / 10:00 | 6:30 / 2:30 / 10:30 | 6:30 / 2:30 / 10:30 with conditions | 7:00 / 3:00 / 11:00 (study) | 7:30 / 3:30 / 11:30 (Harborline) | 8:00 / 4:00 / 12:00 |   |   |   |
| Vehicles turning left | 22.9247 | 25.7702 | 29.5369 | 29.5369 | 47.1283 | 38.98 | 53.8907 |   |   |   |
| 95th line, ft | 157.627 | 134.048 | 167.374 | 167.374 | 272.893 | 243.582 | 320.012 |   |   |   |
| Delay, s | 52.7453 | 42.0034 | 44.6637 | 44.6637 | 78.7005 | 64.728 | 95.9554 |   |   |   |
| LOS | D | D | D | D | E | E | F |   |   |   |
| v/c | 0.4001 | 0.4447 | 0.5215 | 0.5215 | 0.8285 | 0.6808 | 0.9348 |   |   |   |
| Recommended option, second peak: 3:00 PM Basin release | Without Harborline |   | 6:30 / 2:30, no hold | 6:30 / 2:30, conditions |   |   |   |   |   |   |
| 95th line, left lane, ft | 186.667 |   | 191.027 | 186.219 |   |   |   |   |   |   |
| 95th line, right lane, ft | 162.676 |   | 173.773 | 162.062 |   |   |   |   |   |   |
| Trains test: an option passes if the gates were down in the last 15 minutes before a shift start on 5 or fewer of the 63 weekdays. The 5-day line is our judgment; the results are over 45 days for one option and 1 or none for the rest. With a 6:30 or 2:30 start the gates were sometimes still down … |   |   |   |   |   |   |   |   |   |   |
| With office staff at 8:00 AM the left turn passes 55 s at 7:45 AM under every option, because office staff, Niagara Marine Supply and commuters arrive together (58 s at the 6:30 option). An 8:30 AM office start, used in the conditions column, brings it to 54 s. |   |   |   |   |   |   |   |   |   |   |
| Recommended option with conditions, by time of day (memo Table 1). Each pair: without Harborline, then with |   |   |   |   |   |   |   |   |   |   |
| 15 minutes starting | Dock Road out, vehicles: without | with | Dock Road line, ft: without | with | Dock Road delay, s: without | with | Left turn line, ft: without | with | Left turn delay, s: without | with |
| 6:15 AM, day shift arrives | 4.6667 | 6.6667 | 27.9412 | 45.5882 | 27.5362 | 28.0188 | 52.5424 | 167.374 | 35.0291 | 44.6637 |
| 6:30 AM, night shift leaves | 5 | 32.2 | 27.9412 | 89.1801 | 27.5497 | 29.8046 | 105.085 | 120.875 | 37.985 | 39.9909 |
| 7:45 AM, commuter peak | 8.9167 | 10.1667 | 55.8824 | 70.045 | 46.5868 | 47.324 | 157.627 | 172.712 | 52.5509 | 53.9789 |
| 2:15 PM, afternoon shift arrives | 10.25 | 12 | 54.2254 | 72.7016 | 29.5566 | 29.9542 | 55.3333 | 176.144 | 38.1303 | 46.222 |
| 2:30 PM, day shift leaves | 10.5833 | 69.0976 | 54.2254 | 151.794 | 29.5304 | 34.1056 | 110.667 | 131.489 | 40.7916 | 42.9311 |
| 3:00 PM, Basin Stamping day shift leaves | 71.5 | 74.7 | 186.667 | 186.219 | 34.5957 | 34.8879 | 55.3333 | 79.4303 | 38.1215 | 39.2218 |
| 4:30 PM, commuter peak | 32 | 33.75 | 108.451 | 152.591 | 48.2001 | 49.342 | 27.6667 | 82.1378 | 49.5918 | 50.7253 |
| 10:30 PM, afternoon shift leaves | 1.3333 | 52.4566 | 26.6667 | 126.906 | 27.3069 | 31.2205 | 55.3333 | 57.836 | 34.8777 | 35.1091 |
| 11:00 PM, Basin Stamping afternoon shift leaves | 48.3333 | 51.6594 | 133.333 | 133.518 | 30.9127 | 31.1851 | 27.6667 | 34.7163 | 34.0183 | 34.1174 |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue = entered from a source or assumed. Black = formula. Change a blue cell and every sheet recalculates. Minutes are minutes past midnight. |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Counter for Poisson sums |
| A. Shift options (start of day shift; other shifts follow at 8 and 16 hours) |   |   |   |   |   |   |   |   |   | n |
| Option | Code | Day start, min | Day | Afternoon | Night | Source or reason |   |   |   | 0 |
| One hour earlier | 0600 | 360 | 06:00 | 14:00 | 22:00 | File 04, section 2: all three together, half-hour steps, up to one hour from 7:00, 3:00, 11:00 |   |   |   | 1 |
| Half hour earlier (recommended) | 0630 | 390 | 06:30 | 14:30 | 22:30 | File 04, section 2: all three together, half-hour steps, up to one hour from 7:00, 3:00, 11:00 |   |   |   | 2 |
| As proposed in the study | 0700 | 420 | 07:00 | 15:00 | 23:00 | File 04, section 2: all three together, half-hour steps, up to one hour from 7:00, 3:00, 11:00 |   |   |   | 3 |
| Half hour later (Harborline suggestion) | 0730 | 450 | 07:30 | 15:30 | 23:30 | File 04, section 2: all three together, half-hour steps, up to one hour from 7:00, 3:00, 11:00 |   |   |   | 4 |
| One hour later | 0800 | 480 | 08:00 | 16:00 | 00:00 | File 04, section 2: all three together, half-hour steps, up to one hour from 7:00, 3:00, 11:00 |   |   |   | 5 |
|   |   |   |   |   |   |   |   |   |   | 6 |
| B. Staff on the roster, normal weekday |   |   |   |   |   |   |   |   |   | 7 |
| Group |   | Dock Road | Cheektowaga | Cheek. start, min | Cheek. end, min | Source |   |   |   | 8 |
| Day shift |   | 96 | 84 | 360 | 840 | File 04, section 1 |   |   |   | 9 |
| Afternoon shift |   | 84 | 71 | 840 | 1320 | File 04, section 1 |   |   |   | 10 |
| Night shift |   | 42 | 38 | 1320 | 360 | File 04, section 1 |   |   |   | 11 |
| Office |   | 24 | 15 | 450 | 960 | File 04, section 1 |   |   |   | 12 |
| Office start and end at Dock Road, min |   | 480 | 990 |   |   | File 04, section 1. Used for every option as proposed. |   |   |   | 13 |
| Office start and end under condition 1, min |   | 510 | 1020 |   |   | 8:30 AM to 5:00 PM. Used only on sheet 0630 + conditions. Takes the left turn at 7:45 AM back under 55 s. |   |   |   | 14 |
| C. Direction of travel at NY 5 |   |   |   |   |   |   |   |   |   | 15 |
| Employees to and from the north |   | 0.5 |   |   |   | File 01, Table 4: 105 of 209 home ZIP codes north |   |   |   | 16 |
| Harborline trucks to and from the north |   | 0.3 |   |   |   | File 01, section 4.2. The study states this but its figures use 50/50 for all trips. |   |   |   | 17 |
| Niagara Marine Supply, north |   | 0.5 |   |   |   | Assumed, same as the study |   |   |   | 18 |
|   |   |   |   |   |   |   |   |   |   | 19 |
| D. Saturation flow and length |   |   |   |   |   |   |   |   |   | 20 |
| Base saturation flow, pc/h/lane |   | 1900 |   |   |   | File 01, Appendix B |   |   |   | 21 |
| Left-turn factor |   | 0.95 |   |   |   | File 01, Appendix B |   |   |   | 22 |
| Right-turn factor |   | 0.85 |   |   |   | File 01, Appendix B |   |   |   | 23 |
| Heavy vehicle share, existing traffic |   | 0.05 |   |   |   | File 01, Appendix B |   |   |   | 24 |
| Passenger car equivalent, heavy vehicle |   | 2 |   |   |   | File 01, Appendix B |   |   |   | 25 |
| Lane use factor, SB through |   | 0.95 |   |   |   | Inferred: the value that reproduces the study's capacities (see Study check) |   |   |   | 26 |
| Length per passenger vehicle, ft |   | 25 |   |   |   | File 10, rule 4.2 |   |   |   | 27 |
| Length per tractor-trailer, ft |   | 75 |   |   |   | File 10, rule 4.2 |   |   |   | 28 |
| Queue percentile |   | 0.95 |   |   |   | File 10, rule 4.2 |   |   |   | 29 |
| Analysis period T, h |   | 0.25 |   |   |   | File 01, Appendix B |   |   |   | 30 |
| k (pretimed) |   | 0.5 |   |   |   | File 01, Appendix B; file 09 shows max recall on all phases |   |   |   | 31 |
| NY 5 growth per year |   | 0.005 |   |   |   | File 10, rule 3.4 |   |   |   | 32 |
| Years of growth, 2026 to 2028 |   | 2 |   |   |   | File 10, rule 3.4: first full year of operation. Opening is spring 2027, so 2028 is the first full calendar year. The study used 2027. |   |   |   | 33 |
| Right-turn factor, shared SB lane |   | 0.9942 |   |   |   | Inferred: the value that reproduces the study's SB capacities |   |   |   | 34 |
| E. Standards and room available |   |   |   |   |   |   |   |   |   | 35 |
| Highest delay for level of service D, s |   | 55 |   |   |   | File 01, section 6; rule 4.1 |   |   |   | 36 |
| Highest volume-to-capacity ratio |   | 0.9 |   |   |   | File 10, rule 4.1 |   |   |   | 37 |
| Nearest rail to eastbound stop line, ft |   | 212 |   |   |   | File 02, C-101 and C-102; checked in file 03 (Plan check) |   |   |   | 38 |
| Clearance east of rail, ft |   | 6 |   |   |   | Assumed, usual MUTCD clear storage measure: 6 ft beyond the nearest rail |   |   |   | 39 |
| Room for a waiting line clear of the track, ft |   | 206 |   |   |   | Formula. Eight cars per lane. |   |   |   | 40 |
| Northbound left-turn bay, ft |   | 225 |   |   |   | File 09 |   |   |   | 41 |
| Westbound room, crossing stop line to NY 5 crosswalk, ft |   | 205 |   |   |   | File 03: x = 1751 to x = 1956 |   |   |   | 42 |
| Gate arm stop line to Dock Road travel lane, ft |   | 165 |   |   |   | File 03: y = 177 to y = 12. The plan dimensions 168 ft to the arm itself. |   |   |   | 43 |
|   |   |   |   |   |   |   |   |   |   | 44 |
| F. Signal timing plans (file 09). Green = split less yellow and all-red (6 s each phase) |   |   |   |   |   |   |   |   |   | 45 |
| Plan | No. | Cycle, s | Split NBL | Split SB | Split EB | Source: file 09. Green times are in columns I, J and K | Green NBL | Green SB | Green EB | 46 |
| AM | 1 | 120 | 22 | 76 | 22 |   | 16 | 70 | 16 | 47 |
| Midday | 2 | 100 | 20 | 50 | 30 |   | 14 | 44 | 24 | 48 |
| PM | 3 | 120 | 18 | 78 | 24 |   | 12 | 72 | 18 | 49 |
| Off-peak | 4 | 90 | 18 | 46 | 26 |   | 12 | 40 | 20 | 50 |
|   |   |   |   |   |   |   |   |   |   | 51 |
| Weekday schedule | From, min | Plan | From |   |   |   |   |   |   | 52 |
|   | 0 | 4 | 00:00 |   |   |   |   |   |   | 53 |
|   | 405 | 1 | 06:45 |   |   |   |   |   |   | 54 |
|   | 555 | 2 | 09:15 |   |   |   |   |   |   | 55 |

… (33 more rows in the original file)

**Sheet: Base volumes**

| Traffic on a normal weekday without Harborline, by 15 minutes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dock Road totals: tube average of Tue-Thu April 21 to 23, when Basin Stamping ran both press lines. Lane split: May 13 turning count. NY 5 through: May 13 count grown to 2028. Niagara Marine Supply added. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Start | Minute | EB tube normal | WB tube normal | EB tube May 13 | WB tube May 13 | EB count May 13 | WB count May 13 | EB missed May 13 | EB left share | WB share by NBL | Niagara in | Niagara out | EBL | EBR | NBL |
| 05:30 | 330 | 3 | 4.3333 | 2 | 5 | 2 | 6 | 1 | 0.5 | 0.5 | 0 | 0 | 1.5 | 1.5 | 2.1667 |
| 05:45 | 345 | 3.6667 | 5.6667 | 4 | 5 | 4 | 5 | -0.3333 | 0.5 | 0.4 | 0 | 0 | 1.8333 | 1.8333 | 2.2667 |
| 06:00 | 360 | 4 | 6 | 4 | 7 | 3 | 7 | 0 | 0.6667 | 0.5714 | 0 | 0 | 2.6667 | 1.3333 | 3.4286 |
| 06:15 | 375 | 4.6667 | 10.6667 | 4 | 9 | 4 | 10 | 0.6667 | 0.5 | 0.5 | 0 | 0 | 2.3333 | 2.3333 | 5.3333 |
| 06:30 | 390 | 5 | 34.6667 | 6 | 20 | 7 | 20 | -1 | 0.5714 | 0.45 | 0 | 0 | 2.8571 | 2.1429 | 15.6 |
| 06:45 | 405 | 5 | 54.6667 | 5 | 31 | 5 | 31 | 0 | 0.4 | 0.4194 | 0 | 0 | 2 | 3 | 22.9247 |
| 07:00 | 420 | 22.6667 | 17.6667 | 13 | 16 | 13 | 16 | 9.6667 | 0.5385 | 0.5 | 0 | 0.25 | 12.3301 | 10.5865 | 8.8333 |
| 07:15 | 435 | 12.6667 | 31.3333 | 9 | 29 | 10 | 29 | 3.6667 | 0.5 | 0.4828 | 0 | 0.25 | 6.4583 | 6.4583 | 15.1264 |
| 07:30 | 450 | 9.6667 | 31.3333 | 8 | 32 | 8 | 32 | 1.6667 | 0.5 | 0.5 | 2.28 | 0.25 | 4.9583 | 4.9583 | 16.8067 |
| 07:45 | 465 | 8.6667 | 34.3333 | 9 | 35 | 9 | 35 | -0.3333 | 0.4444 | 0.5143 | 9.72 | 0.25 | 3.9769 | 4.9398 | 22.5171 |
| 08:00 | 480 | 10 | 16.3333 | 8 | 18 | 8 | 19 | 2 | 0.5 | 0.5263 | 0.75 | 0.25 | 5.125 | 5.125 | 8.9715 |
| 08:15 | 495 | 8.6667 | 11.6667 | 9 | 13 | 9 | 12 | -0.3333 | 0.4444 | 0.5 | 0.75 | 0.25 | 3.9769 | 4.9398 | 6.2083 |
| 08:30 | 510 | 8.3333 | 9 | 10 | 11 | 10 | 11 | -1.6667 | 0.5 | 0.5455 | 0.75 | 0.25 | 4.2917 | 4.2917 | 5.2841 |
| 08:45 | 525 | 9.6667 | 9.3333 | 9 | 9 | 9 | 8 | 0.6667 | 0.4444 | 0.5 | 0.75 | 0.25 | 4.4213 | 5.4954 | 5.0417 |
| 13:30 | 810 | 11 | 9.3333 | 9 | 9 | 9 | 9 | 2 | 0.4444 | 0.4444 | 0.25 | 0.25 | 5.0139 | 6.2361 | 4.2731 |
| 13:45 | 825 | 11 | 8 | 12 | 10 | 12 | 10 | -1 | 0.5 | 0.5 | 0.25 | 0.25 | 5.625 | 5.625 | 4.125 |
| 14:00 | 840 | 12 | 8.3333 | 13 | 8 | 14 | 9 | -1 | 0.5 | 0.4444 | 0.25 | 0.25 | 6.125 | 6.125 | 3.8287 |
| 14:15 | 855 | 10 | 11.3333 | 10 | 9 | 10 | 9 | 0 | 0.5 | 0.4444 | 0.25 | 0.25 | 5.125 | 5.125 | 5.162 |
| 14:30 | 870 | 10.3333 | 31.6667 | 10 | 17 | 11 | 17 | 0.3333 | 0.5455 | 0.4706 | 0.25 | 0.25 | 5.7614 | 4.822 | 15.027 |
| 14:45 | 885 | 11 | 44.6667 | 11 | 28 | 11 | 28 | 0 | 0.5455 | 0.4286 | 0.25 | 0.25 | 6.125 | 5.125 | 19.2679 |
| 15:00 | 900 | 71 | 10 | 41 | 8 | 41 | 8 | 30 | 0.561 | 0.5 | 0.25 | 0.5 | 40.0793 | 31.4207 | 5.125 |
| 15:15 | 915 | 30.6667 | 7.3333 | 20 | 8 | 20 | 8 | 10.6667 | 0.55 | 0.5 | 0.25 | 0.5 | 17.1167 | 14.05 | 3.7917 |
| 15:30 | 930 | 38.3333 | 7.6667 | 30 | 9 | 30 | 10 | 8.3333 | 0.5 | 0.5 | 0.25 | 0.5 | 19.4167 | 19.4167 | 3.9583 |
| 15:45 | 945 | 17.3333 | 7.3333 | 16 | 7 | 16 | 7 | 1.3333 | 0.5 | 0.5714 | 0.25 | 0.5 | 8.9167 | 8.9167 | 4.3155 |
| 16:00 | 960 | 15 | 7.6667 | 15 | 7 | 15 | 7 | 0 | 0.5333 | 0.5714 | 0.25 | 0 | 8 | 7 | 4.506 |
| 16:15 | 975 | 11.3333 | 6.6667 | 14 | 7 | 15 | 6 | -2.6667 | 0.5333 | 0.5 | 0.25 | 3.6 | 7.8444 | 7.0889 | 3.4583 |
| 16:30 | 990 | 26 | 6.3333 | 26 | 5 | 26 | 5 | 0 | 0.5 | 0.4 | 0.25 | 6 | 16 | 16 | 2.6583 |
| 16:45 | 1005 | 17.3333 | 6.3333 | 18 | 4 | 18 | 4 | -0.6667 | 0.5 | 0.5 | 0.25 | 2.4 | 9.8667 | 9.8667 | 3.2917 |
| 17:00 | 1020 | 21 | 6.3333 | 18 | 6 | 17 | 6 | 3 | 0.4706 | 0.5 | 0 | 0.5 | 10.1324 | 11.3676 | 3.1667 |
| 17:15 | 1035 | 12.3333 | 5.6667 | 12 | 5 | 13 | 5 | 0.3333 | 0.4615 | 0.4 | 0 | 0.5 | 5.9423 | 6.891 | 2.2667 |
| 17:30 | 1050 | 8.6667 | 5.3333 | 8 | 6 | 8 | 6 | 0.6667 | 0.5 | 0.5 | 0 | 0.5 | 4.5833 | 4.5833 | 2.6667 |
| 17:45 | 1065 | 6.3333 | 5.3333 | 7 | 4 | 6 | 4 | -0.6667 | 0.5 | 0.5 | 0 | 0.5 | 3.4167 | 3.4167 | 2.6667 |
| 21:45 | 1305 | 2.6667 | 2 | 2 | 2 |   |   | 0.6667 | 0.561 | 0.4286 | 0 | 0 | 1.4959 | 1.1707 | 0.8571 |
| 22:00 | 1320 | 2.3333 | 2.3333 | 1 | 2 |   |   | 1.3333 | 0.561 | 0.4286 | 0 | 0 | 1.3089 | 1.0244 | 1 |
| 22:15 | 1335 | 2 | 3 | 2 | 2 |   |   | 0 | 0.561 | 0.4286 | 0 | 0 | 1.122 | 0.878 | 1.2857 |
| 22:30 | 1350 | 1.3333 | 11 | 1 | 6 |   |   | 0.3333 | 0.561 | 0.4286 | 0 | 0 | 0.748 | 0.5854 | 4.7143 |
| 22:45 | 1365 | 1.6667 | 16.3333 | 2 | 8 |   |   | -0.3333 | 0.561 | 0.4286 | 0 | 0 | 0.935 | 0.7317 | 7 |
| 23:00 | 1380 | 48.3333 | 2.3333 | 20 | 2 |   |   | 28.3333 | 0.561 | 0.4286 | 0 | 0 | 27.1138 | 21.2195 | 1 |
| 23:15 | 1395 | 15.6667 | 1.6667 | 9 | 1 |   |   | 6.6667 | 0.561 | 0.4286 | 0 | 0 | 8.7886 | 6.878 | 0.7143 |
| 23:30 | 1410 | 4.6667 | 1 | 2 | 1 |   |   | 2.6667 | 0.561 | 0.4286 | 0 | 0 | 2.6179 | 2.0488 | 0.4286 |
| 23:45 | 1425 | 1.3333 | 1 | 1 | 1 |   |   | 0.3333 | 0.561 | 0.4286 | 0 | 0 | 0.748 | 0.5854 | 0.4286 |
| 00:00 | 0 | 1 | 0.6667 | 1 | 1 |   |   | 0 | 0.561 | 0.4286 | 0 | 0 | 0.561 | 0.439 | 0.2857 |
| 00:15 | 15 | 1 | 1 | 0 | 1 |   |   | 1 | 0.561 | 0.4286 | 0 | 0 | 0.561 | 0.439 | 0.4286 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tube against video, May 13: columns E and G, F and H agree within one vehicle in every interval, so the tube and the video can be used together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "EB missed May 13" is the traffic the study did not see because Press line 2 was down and about 111 staff were on layoff (file 11, Notices, posted May 6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Niagara staff trips in the 7:00 AM and 4:00 PM hours are placed in the quarter hours around an 8:00 AM start and 4:30 PM finish (19 and 81 percent at 7:30 and 7:45; 30, 50 and 20 percent at 4:15, 4:30 and 4:45), in about the proportions of office staff at the Cheektowaga gate. Other hours are … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NY 5 was not counted after 6:00 PM. Dock Road and the left-turn lane do not depend on NY 5 volume because each has its own signal phase. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gate profile**

| When employee vehicles arrive and leave, from the Cheektowaga gate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average of five weekdays, gate E, badge passes. Offset is minutes from the start of the shift (arrivals) or its end (departures). Rate = vehicles per person on the roster. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Offset, min | Day in, vehicles | Afternoon in, vehicles | Night in, vehicles | Office in, vehicles | Day out, vehicles | Afternoon out, vehicles | Night out, vehicles | Office out, vehicles | Day in, rate | Afternoon in, rate | Night in, rate | Office in, rate | Day out, rate | Afternoon out, rate | Night out, rate |
| -60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| -45 | 5 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0.0595 | 0.0563 | 0.0526 | 0 | 0 | 0 | 0 |
| -30 | 24.6 | 21 | 11.4 | 2.2 | 0 | 0 | 0 | 0 | 0.2929 | 0.2958 | 0.3 | 0.1467 | 0 | 0 | 0 |
| -15 | 39.6 | 33.8 | 18 | 9.4 | 0 | 0 | 0 | 4.4 | 0.4714 | 0.4761 | 0.4737 | 0.6267 | 0 | 0 | 0 |
| 0 | 3 | 2.2 | 1 | 2.6 | 51.2 | 43 | 22.8 | 7.2 | 0.0357 | 0.031 | 0.0263 | 0.1733 | 0.6095 | 0.6056 | 0.6 |
| 15 | 0 | 0 | 0 | 0 | 17 | 13.6 | 7.4 | 2.2 | 0 | 0 | 0 | 0 | 0.2024 | 0.1915 | 0.1947 |
| 30 | 0 | 0 | 0 | 0 | 2.8 | 2.6 | 1.6 | 0 | 0 | 0 | 0 | 0 | 0.0333 | 0.0366 | 0.0421 |
| 45 | 0 | 0 | 0 | 0 | 1.2 | 1.2 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0.0143 | 0.0169 | 0.0105 |
| Total | 72.2 | 61 | 32.4 | 14.2 | 72.2 | 60.4 | 32.2 | 13.8 | 0.8595 | 0.8592 | 0.8526 | 0.9467 | 0.8595 | 0.8507 | 0.8474 |
| Share of departures in the first 15 minutes |   |   |   | Day | 0.7091 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Afternoon | 0.7119 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Night | 0.7081 |   |   |   |   |   |   |   |   |   |   |
| The office can be separated from the shifts because the times do not overlap: office staff arrive 7:00 to 7:45 AM and leave 3:45 to 4:30 PM at Cheektowaga. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: No project**

| Without Harborline, 2028, Basin Stamping at full staff |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | n/a |   | Project on (1) or off (0) |   |   |   | 0 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 1.5 | 0.03 | 1719.05 | 382.011 | 0.0157 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 1.8333 | 0.0367 | 1719.05 | 382.011 | 0.0192 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 2.6667 | 0.0533 | 1719.05 | 382.011 | 0.0279 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 2.3333 | 0.0467 | 1719.05 | 382.011 | 0.0244 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 2.8571 | 0.0571 | 1719.05 | 382.011 | 0.0299 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 2 | 0.04 | 1719.05 | 229.206 | 0.0349 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 12.3301 | 0.2466 | 1719.05 | 229.206 | 0.2152 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 6.4583 | 0.1292 | 1719.05 | 229.206 | 0.1127 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 4.9583 | 0.0992 | 1719.05 | 229.206 | 0.0865 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 3.9769 | 0.0795 | 1719.05 | 229.206 | 0.0694 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 5.125 | 0.1025 | 1719.05 | 229.206 | 0.0894 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 3.9769 | 0.0795 | 1719.05 | 229.206 | 0.0694 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 4.2917 | 0.0858 | 1719.05 | 229.206 | 0.0749 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 0 | 0 | 4.4213 | 0.0884 | 1719.05 | 229.206 | 0.0772 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 5.0139 | 0.1671 | 1719.05 | 412.571 | 0.0486 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 5.625 | 0.1875 | 1719.05 | 412.571 | 0.0545 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 6.125 | 0.2042 | 1719.05 | 412.571 | 0.0594 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 5.125 | 0.1708 | 1719.05 | 412.571 | 0.0497 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 5.7614 | 0.192 | 1719.05 | 412.571 | 0.0559 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 6.125 | 0.2042 | 1719.05 | 412.571 | 0.0594 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 0 | 0 | 40.0793 | 1.336 | 1719.05 | 412.571 | 0.3886 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 17.1167 | 0.5706 | 1719.05 | 257.857 | 0.2655 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 19.4167 | 0.6472 | 1719.05 | 257.857 | 0.3012 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 8.9167 | 0.2972 | 1719.05 | 257.857 | 0.1383 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 8 | 0.2667 | 1719.05 | 257.857 | 0.1241 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 7.8444 | 0.2615 | 1719.05 | 257.857 | 0.1217 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 16 | 0.5333 | 1719.05 | 257.857 | 0.2482 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 9.8667 | 0.3289 | 1719.05 | 257.857 | 0.1531 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 10.1324 | 0.3377 | 1719.05 | 257.857 | 0.1572 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 5.9423 | 0.1981 | 1719.05 | 257.857 | 0.0922 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 4.5833 | 0.1528 | 1719.05 | 257.857 | 0.0711 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 0 | 0 | 3.4167 | 0.1139 | 1719.05 | 257.857 | 0.053 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 1.4959 | 0.0499 | 1719.05 | 382.011 | 0.0157 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 1.3089 | 0.0436 | 1719.05 | 382.011 | 0.0137 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 1.122 | 0.0374 | 1719.05 | 382.011 | 0.0117 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 0.748 | 0.0249 | 1719.05 | 382.011 | 0.0078 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 0.935 | 0.0312 | 1719.05 | 382.011 | 0.0098 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 27.1138 | 0.9038 | 1719.05 | 382.011 | 0.2839 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 8.7886 | 0.293 | 1719.05 | 382.011 | 0.092 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 2.6179 | 0.0873 | 1719.05 | 382.011 | 0.0274 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 0.748 | 0.0249 | 1719.05 | 382.011 | 0.0078 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 0.561 | 0.0187 | 1719.05 | 382.011 | 0.0059 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0 | 0 | 0.561 | 0.0187 | 1719.05 | 382.011 | 0.0059 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 0600**

| With Harborline: 6:00 AM, 2:00 PM, 10:00 PM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | 360 |   | Project on (1) or off (0) |   |   |   | 1 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 28.1143 | 0 | 1.25 | 2 | 2.1 | 0.63 | 1365.95 | 303.543 | 0.0277 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 45.2571 | 0 | 1.25 | 2 | 2.4333 | 0.6367 | 1405.49 | 312.332 | 0.0312 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 3.4286 | 25.2 | 2.25 | 2 | 15.8667 | 0.6533 | 1725.26 | 383.391 | 0.1655 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 0 | 8.1789 | 2.25 | 2 | 7.0228 | 0.6467 | 1637.86 | 363.969 | 0.0772 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 0 | 1.7684 | 2.25 | 2 | 4.3414 | 0.6571 | 1541.27 | 342.505 | 0.0507 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 0 | 0.4421 | 2.25 | 2 | 2.8211 | 0.64 | 1446.16 | 192.821 | 0.0585 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.75 | 1.25 | 12.7051 | 0.6216 | 1674.34 | 223.245 | 0.2276 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.75 | 1.25 | 6.8333 | 0.5042 | 1637.73 | 218.364 | 0.1252 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 3.52 | 0 | 1.75 | 1.25 | 5.3333 | 0.4742 | 1616.23 | 215.497 | 0.099 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 15.04 | 0 | 1.75 | 1.25 | 4.3519 | 0.4545 | 1594.72 | 212.629 | 0.0819 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 4.16 | 0 | 1.25 | 1 | 5.425 | 0.4025 | 1637.14 | 218.285 | 0.0994 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.2769 | 0.3795 | 1616.46 | 215.528 | 0.0794 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.5917 | 0.3858 | 1623.1 | 216.413 | 0.0849 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.7213 | 0.3884 | 1625.59 | 216.746 | 0.0871 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 24.8451 | 0 | 2 | 1 | 5.3139 | 0.4671 | 1635.51 | 392.522 | 0.0542 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 39.9887 | 0 | 2 | 1 | 5.925 | 0.4875 | 1643.75 | 394.499 | 0.0601 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 2.6028 | 58.5143 | 3 | 1.75 | 35.9071 | 0.7292 | 1764.16 | 423.398 | 0.3392 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 0 | 19.4286 | 3 | 1.75 | 15.3643 | 0.6958 | 1717.66 | 412.238 | 0.1491 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 0 | 3.2 | 3 | 1.75 | 7.8864 | 0.717 | 1636.3 | 392.712 | 0.0803 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 0 | 1.3714 | 3 | 1.75 | 7.3357 | 0.7292 | 1621.28 | 389.108 | 0.0754 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2.5 | 2 | 40.6793 | 1.936 | 1696.41 | 407.138 | 0.3997 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 17.7167 | 1.1706 | 1667.94 | 250.191 | 0.2833 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 20.0167 | 1.2472 | 1673.66 | 251.049 | 0.3189 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 9.5167 | 0.8972 | 1626.28 | 243.942 | 0.156 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 8.525 | 0.7917 | 1628.32 | 244.248 | 0.1396 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 7.04 | 1.5 | 1.75 | 11.8894 | 0.7865 | 1675.72 | 251.359 | 0.1892 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 11.52 | 1.5 | 1.75 | 22.285 | 1.0583 | 1703.7 | 255.555 | 0.3488 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 3.52 | 1.5 | 1.75 | 12.1517 | 0.8539 | 1665.43 | 249.815 | 0.1946 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 10.5824 | 0.7877 | 1655.36 | 248.304 | 0.1705 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 6.3923 | 0.6481 | 1616.11 | 242.417 | 0.1055 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 5.0333 | 0.6028 | 1590.4 | 238.56 | 0.0844 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 3.8667 | 0.5639 | 1555.28 | 233.292 | 0.0663 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 19.8947 | 0 | 0.25 | 0.25 | 1.5709 | 0.1249 | 1647.87 | 366.193 | 0.0172 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 1.1053 | 50.8732 | 0.25 | 0.25 | 26.8206 | 0.1186 | 1795.6 | 399.022 | 0.2689 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 0 | 16.0901 | 0.25 | 0.25 | 9.242 | 0.1124 | 1779.75 | 395.501 | 0.0935 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 0 | 3.0761 | 0.25 | 0.25 | 2.361 | 0.0999 | 1722.98 | 382.883 | 0.0247 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 0 | 1.4197 | 0.25 | 0.25 | 1.7198 | 0.1062 | 1685.67 | 374.593 | 0.0184 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 27.1888 | 0.9788 | 1714.77 | 381.06 | 0.2854 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 8.8636 | 0.368 | 1705.99 | 379.108 | 0.0935 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 2.6929 | 0.1623 | 1676.79 | 372.621 | 0.0289 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 0.823 | 0.0999 | 1588.1 | 352.911 | 0.0093 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 0630**

| With Harborline: 6:30 AM, 2:30 PM, 10:30 PM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | 390 |   | Project on (1) or off (0) |   |   |   | 1 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.1 | 0.63 | 1365.95 | 303.543 | 0.0277 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 5.7143 | 0 | 1.25 | 2 | 2.4333 | 0.6367 | 1405.49 | 312.332 | 0.0312 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 28.1143 | 0 | 2.25 | 2 | 3.2667 | 0.6533 | 1474.08 | 327.574 | 0.0399 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 45.2571 | 0 | 2.25 | 2 | 2.9333 | 0.6467 | 1450.59 | 322.354 | 0.0364 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 3.4286 | 25.2 | 2.25 | 2 | 16.0571 | 0.6571 | 1725.19 | 383.375 | 0.1675 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 0 | 8.1789 | 2.25 | 2 | 6.6895 | 0.64 | 1634.01 | 217.869 | 0.1228 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 0 | 1.7684 | 1.75 | 1.25 | 13.5893 | 0.6216 | 1682.26 | 224.301 | 0.2423 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 0 | 0.4421 | 1.75 | 1.25 | 7.0544 | 0.5042 | 1642.5 | 219 | 0.1288 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 3.52 | 0 | 1.75 | 1.25 | 5.3333 | 0.4742 | 1616.23 | 215.497 | 0.099 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 15.04 | 0 | 1.75 | 1.25 | 4.3519 | 0.4545 | 1594.72 | 212.629 | 0.0819 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 4.16 | 0 | 1.25 | 1 | 5.425 | 0.4025 | 1637.14 | 218.285 | 0.0994 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.2769 | 0.3795 | 1616.46 | 215.528 | 0.0794 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.5917 | 0.3858 | 1623.1 | 216.413 | 0.0849 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.7213 | 0.3884 | 1625.59 | 216.746 | 0.0871 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.3139 | 0.4671 | 1635.51 | 392.522 | 0.0542 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 4.7324 | 0 | 2 | 1 | 5.925 | 0.4875 | 1643.75 | 394.499 | 0.0601 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 24.8451 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 39.9887 | 0 | 3 | 1.75 | 5.65 | 0.6958 | 1585.73 | 380.576 | 0.0594 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 2.6028 | 58.5143 | 3 | 1.75 | 35.5435 | 0.717 | 1764.63 | 423.512 | 0.3357 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 0 | 19.4286 | 3 | 1.75 | 16.3643 | 0.7292 | 1717.74 | 412.259 | 0.1588 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 0 | 3.2 | 2.5 | 2 | 42.2793 | 1.936 | 1700.28 | 408.067 | 0.4144 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 0 | 1.3714 | 2.5 | 2 | 18.4024 | 1.1706 | 1672.67 | 250.901 | 0.2934 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 20.0167 | 1.2472 | 1673.66 | 251.049 | 0.3189 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 9.5167 | 0.8972 | 1626.28 | 243.942 | 0.156 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 8.525 | 0.7917 | 1628.32 | 244.248 | 0.1396 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 7.04 | 1.5 | 1.75 | 11.8894 | 0.7865 | 1675.72 | 251.359 | 0.1892 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 11.52 | 1.5 | 1.75 | 22.285 | 1.0583 | 1703.7 | 255.555 | 0.3488 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 3.52 | 1.5 | 1.75 | 12.1517 | 0.8539 | 1665.43 | 249.815 | 0.1946 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 10.5824 | 0.7877 | 1655.36 | 248.304 | 0.1705 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 6.3923 | 0.6481 | 1616.11 | 242.417 | 0.1055 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 5.0333 | 0.6028 | 1590.4 | 238.56 | 0.0844 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 3.8667 | 0.5639 | 1555.28 | 233.292 | 0.0663 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 2.2105 | 0 | 0.25 | 0.25 | 1.5709 | 0.1249 | 1647.87 | 366.193 | 0.0172 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 12.6 | 0 | 0.25 | 0.25 | 1.3839 | 0.1186 | 1638.7 | 364.155 | 0.0152 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 19.8947 | 0 | 0.25 | 0.25 | 1.197 | 0.1124 | 1626.82 | 361.516 | 0.0132 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 1.1053 | 50.8732 | 0.25 | 0.25 | 26.2596 | 0.0999 | 1797.31 | 399.402 | 0.263 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 0 | 16.0901 | 0.25 | 0.25 | 9.055 | 0.1062 | 1781.05 | 395.79 | 0.0915 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 0 | 3.0761 | 0.25 | 0.25 | 28.7268 | 0.9788 | 1719.37 | 382.082 | 0.3007 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 0 | 1.4197 | 0.25 | 0.25 | 9.5735 | 0.368 | 1712.95 | 380.656 | 0.1006 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 2.6929 | 0.1623 | 1676.79 | 372.621 | 0.0289 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 0.823 | 0.0999 | 1588.1 | 352.911 | 0.0093 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 0630 + conditions**

| With Harborline: 6:30 AM, 2:30 PM, 10:30 PM outbound trucks held at shift release, office start 8:30 AM (recommended) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | 390 |   | Project on (1) or off (0) |   |   |   | 1 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.1 | 0.63 | 1365.95 | 303.543 | 0.0277 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 5.7143 | 0 | 1.25 | 2 | 2.4333 | 0.6367 | 1405.49 | 312.332 | 0.0312 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 28.1143 | 0 | 2.25 | 2 | 3.2667 | 0.6533 | 1474.08 | 327.574 | 0.0399 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 45.2571 | 0 | 2.25 | 2 | 2.9333 | 0.6467 | 1450.59 | 322.354 | 0.0364 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 3.4286 | 25.2 | 2.25 | 2 | 16.0571 | 0.6571 | 1725.19 | 383.375 | 0.1675 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 0 | 8.1789 | 2.25 | 2 | 6.6895 | 0.64 | 1634.01 | 217.869 | 0.1228 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 0 | 1.7684 | 1.75 | 1.25 | 13.5893 | 0.6216 | 1682.26 | 224.301 | 0.2423 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 0 | 0.4421 | 1.75 | 1.25 | 7.0544 | 0.5042 | 1642.5 | 219 | 0.1288 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.75 | 1.25 | 5.3333 | 0.4742 | 1616.23 | 215.497 | 0.099 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.75 | 1.25 | 4.3519 | 0.4545 | 1594.72 | 212.629 | 0.0819 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 3.52 | 0 | 1.25 | 1 | 5.425 | 0.4025 | 1637.14 | 218.285 | 0.0994 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 15.04 | 0 | 1.25 | 1 | 4.2769 | 0.3795 | 1616.46 | 215.528 | 0.0794 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 4.16 | 0 | 1.25 | 1 | 4.5917 | 0.3858 | 1623.1 | 216.413 | 0.0849 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.7213 | 0.3884 | 1625.59 | 216.746 | 0.0871 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.3139 | 0.4671 | 1635.51 | 392.522 | 0.0542 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 4.7324 | 0 | 2 | 1 | 5.925 | 0.4875 | 1643.75 | 394.499 | 0.0601 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 24.8451 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 39.9887 | 0 | 3 | 1.75 | 5.65 | 0.6958 | 1585.73 | 380.576 | 0.0594 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 2.6028 | 58.5143 | 3 | 0 | 35.0185 | 0.192 | 1790.27 | 429.666 | 0.326 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 0 | 19.4286 | 3 | 3.5 | 16.8893 | 1.2542 | 1670.83 | 400.999 | 0.1685 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 0 | 3.2 | 2.5 | 0 | 41.6793 | 1.336 | 1722.2 | 413.327 | 0.4034 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 0 | 1.3714 | 2.5 | 4 | 19.0024 | 1.7706 | 1628.78 | 244.318 | 0.3111 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 20.0167 | 1.2472 | 1673.66 | 251.049 | 0.3189 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 2.5 | 2 | 9.5167 | 0.8972 | 1626.28 | 243.942 | 0.156 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 8.525 | 0.7917 | 1628.32 | 244.248 | 0.1396 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 8.3694 | 0.7865 | 1626.72 | 244.009 | 0.1372 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 16.525 | 1.0583 | 1671.02 | 250.652 | 0.2637 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 7.04 | 1.5 | 1.75 | 13.9117 | 0.8539 | 1681.89 | 252.283 | 0.2206 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 11.52 | 1 | 1.5 | 16.3424 | 0.7877 | 1705.19 | 255.778 | 0.2556 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 3.52 | 1 | 1.5 | 8.1523 | 0.6481 | 1653.47 | 248.02 | 0.1315 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 5.0333 | 0.6028 | 1590.4 | 238.56 | 0.0844 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 3.8667 | 0.5639 | 1555.28 | 233.292 | 0.0663 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 2.2105 | 0 | 0.25 | 0.25 | 1.5709 | 0.1249 | 1647.87 | 366.193 | 0.0172 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 12.6 | 0 | 0.25 | 0.25 | 1.3839 | 0.1186 | 1638.7 | 364.155 | 0.0152 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 19.8947 | 0 | 0.25 | 0.25 | 1.197 | 0.1124 | 1626.82 | 361.516 | 0.0132 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 1.1053 | 50.8732 | 0.25 | 0.25 | 26.2596 | 0.0999 | 1797.31 | 399.402 | 0.263 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 0 | 16.0901 | 0.25 | 0.25 | 9.055 | 0.1062 | 1781.05 | 395.79 | 0.0915 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 0 | 3.0761 | 0.25 | 0.25 | 28.7268 | 0.9788 | 1719.37 | 382.082 | 0.3007 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 0 | 1.4197 | 0.25 | 0.25 | 9.5735 | 0.368 | 1712.95 | 380.656 | 0.1006 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 2.6929 | 0.1623 | 1676.79 | 372.621 | 0.0289 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 0.823 | 0.0999 | 1588.1 | 352.911 | 0.0093 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow = truck departures held from 2:30 and 3:00 PM and released in the next interval (condition 3). Office staff start at 8:30 AM (condition 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 0700**

| With Harborline: 7:00 AM, 3:00 PM, 11:00 PM (as proposed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | 420 |   | Project on (1) or off (0) |   |   |   | 1 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.1 | 0.63 | 1365.95 | 303.543 | 0.0277 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.4333 | 0.6367 | 1405.49 | 312.332 | 0.0312 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 2.25 | 2 | 3.2667 | 0.6533 | 1474.08 | 327.574 | 0.0399 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 5.7143 | 0 | 2.25 | 2 | 2.9333 | 0.6467 | 1450.59 | 322.354 | 0.0364 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 28.1143 | 0 | 2.25 | 2 | 3.4571 | 0.6571 | 1485.75 | 330.166 | 0.0419 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 45.2571 | 0 | 2.25 | 2 | 2.6 | 0.64 | 1422.12 | 189.616 | 0.0548 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 3.4286 | 25.2 | 1.75 | 1.25 | 25.3051 | 0.6216 | 1736.94 | 231.592 | 0.4371 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 0 | 8.1789 | 1.75 | 1.25 | 10.9228 | 0.5042 | 1696.6 | 226.213 | 0.1931 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 3.52 | 1.7684 | 1.75 | 1.25 | 6.2175 | 0.4742 | 1640.63 | 218.751 | 0.1137 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 15.04 | 0.4421 | 1.75 | 1.25 | 4.5729 | 0.4545 | 1603.75 | 213.833 | 0.0855 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 4.16 | 0 | 1.25 | 1 | 5.425 | 0.4025 | 1637.14 | 218.285 | 0.0994 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.2769 | 0.3795 | 1616.46 | 215.528 | 0.0794 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.5917 | 0.3858 | 1623.1 | 216.413 | 0.0849 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.7213 | 0.3884 | 1625.59 | 216.746 | 0.0871 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.3139 | 0.4671 | 1635.51 | 392.522 | 0.0542 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.925 | 0.4875 | 1643.75 | 394.499 | 0.0601 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 4.7324 | 0 | 3 | 1.75 | 5.65 | 0.6958 | 1585.73 | 380.576 | 0.0594 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 24.8451 | 0 | 3 | 1.75 | 6.2864 | 0.717 | 1598.28 | 383.587 | 0.0656 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 39.9887 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 2.6028 | 58.5143 | 2.5 | 2 | 69.9364 | 1.936 | 1740.21 | 417.649 | 0.6698 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 0 | 19.4286 | 2.5 | 2 | 27.431 | 1.1706 | 1714.03 | 257.105 | 0.4268 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 0 | 3.2 | 2.5 | 2 | 21.6167 | 1.2472 | 1682.72 | 252.408 | 0.3426 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 1.3714 | 2.5 | 2 | 10.2024 | 0.8972 | 1637.18 | 245.576 | 0.1662 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1.5 | 1.75 | 8.525 | 0.7917 | 1628.32 | 244.248 | 0.1396 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 7.04 | 1.5 | 1.75 | 11.8894 | 0.7865 | 1675.72 | 251.359 | 0.1892 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 11.52 | 1.5 | 1.75 | 22.285 | 1.0583 | 1703.7 | 255.555 | 0.3488 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 3.52 | 1.5 | 1.75 | 12.1517 | 0.8539 | 1665.43 | 249.815 | 0.1946 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 10.5824 | 0.7877 | 1655.36 | 248.304 | 0.1705 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 6.3923 | 0.6481 | 1616.11 | 242.417 | 0.1055 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 5.0333 | 0.6028 | 1590.4 | 238.56 | 0.0844 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 3.8667 | 0.5639 | 1555.28 | 233.292 | 0.0663 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 1.5709 | 0.1249 | 1647.87 | 366.193 | 0.0172 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 1.3839 | 0.1186 | 1638.7 | 364.155 | 0.0152 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 2.2105 | 0 | 0.25 | 0.25 | 1.197 | 0.1124 | 1626.82 | 361.516 | 0.0132 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 12.6 | 0 | 0.25 | 0.25 | 0.823 | 0.0999 | 1588.1 | 352.911 | 0.0093 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 19.8947 | 0 | 0.25 | 0.25 | 1.01 | 0.1062 | 1610.82 | 357.96 | 0.0113 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 1.1053 | 50.8732 | 0.25 | 0.25 | 52.6254 | 0.9788 | 1757.23 | 390.495 | 0.5391 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 0 | 16.0901 | 0.25 | 0.25 | 16.9087 | 0.368 | 1751.71 | 389.268 | 0.1737 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 0 | 3.0761 | 0.25 | 0.25 | 4.2309 | 0.1623 | 1721.24 | 382.497 | 0.0442 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 1.4197 | 0.25 | 0.25 | 1.5328 | 0.0999 | 1681.69 | 373.708 | 0.0164 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.5 | 0.711 | 0.1687 | 1443.5 | 320.779 | 0.0089 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 0730**

| With Harborline: 7:30 AM, 3:30 PM, 11:30 PM (Harborline suggestion) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is a 15-minute interval. Rates are four times the 15-minute volume (rule 4.1). Method: the study's own (Appendix B), checked on sheet Study check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day shift starts at minute |   |   |   | 450 |   | Project on (1) or off (0) |   |   |   | 1 |   |   |   |   |   |
| Start | Minute | Plan | Cycle | Green EB | Green NBL | Green SB | Employee cars in | Employee cars out | Trucks in | Trucks out | EBL veh/15 min | EBL tractor-trailers | EBL sat flow | EBL capacity | EBL v/c |
| 05:30 | 330 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.1 | 0.63 | 1365.95 | 303.543 | 0.0277 |
| 05:45 | 345 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 1.25 | 2 | 2.4333 | 0.6367 | 1405.49 | 312.332 | 0.0312 |
| 06:00 | 360 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 2.25 | 2 | 3.2667 | 0.6533 | 1474.08 | 327.574 | 0.0399 |
| 06:15 | 375 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 2.25 | 2 | 2.9333 | 0.6467 | 1450.59 | 322.354 | 0.0364 |
| 06:30 | 390 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 2.25 | 2 | 3.4571 | 0.6571 | 1485.75 | 330.166 | 0.0419 |
| 06:45 | 405 | 1 | 120 | 16 | 16 | 70 | 5.7143 | 0 | 2.25 | 2 | 2.6 | 0.64 | 1422.12 | 189.616 | 0.0548 |
| 07:00 | 420 | 1 | 120 | 16 | 16 | 70 | 28.1143 | 0 | 1.75 | 1.25 | 12.7051 | 0.6216 | 1674.34 | 223.245 | 0.2276 |
| 07:15 | 435 | 1 | 120 | 16 | 16 | 70 | 45.2571 | 0 | 1.75 | 1.25 | 6.8333 | 0.5042 | 1637.73 | 218.364 | 0.1252 |
| 07:30 | 450 | 1 | 120 | 16 | 16 | 70 | 6.9486 | 25.2 | 1.75 | 1.25 | 17.9333 | 0.4742 | 1744.41 | 232.588 | 0.3084 |
| 07:45 | 465 | 1 | 120 | 16 | 16 | 70 | 15.04 | 8.1789 | 1.75 | 1.25 | 8.4413 | 0.4545 | 1690.11 | 225.347 | 0.1498 |
| 08:00 | 480 | 1 | 120 | 16 | 16 | 70 | 4.16 | 1.7684 | 1.25 | 1 | 6.3092 | 0.4025 | 1658.76 | 221.167 | 0.1141 |
| 08:15 | 495 | 1 | 120 | 16 | 16 | 70 | 0 | 0.4421 | 1.25 | 1 | 4.4979 | 0.3795 | 1624.8 | 216.64 | 0.083 |
| 08:30 | 510 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.5917 | 0.3858 | 1623.1 | 216.413 | 0.0849 |
| 08:45 | 525 | 1 | 120 | 16 | 16 | 70 | 0 | 0 | 1.25 | 1 | 4.7213 | 0.3884 | 1625.59 | 216.746 | 0.0871 |
| 13:30 | 810 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.3139 | 0.4671 | 1635.51 | 392.522 | 0.0542 |
| 13:45 | 825 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 2 | 1 | 5.925 | 0.4875 | 1643.75 | 394.499 | 0.0601 |
| 14:00 | 840 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 14:15 | 855 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 3 | 1.75 | 5.65 | 0.6958 | 1585.73 | 380.576 | 0.0594 |
| 14:30 | 870 | 2 | 100 | 24 | 14 | 44 | 0 | 0 | 3 | 1.75 | 6.2864 | 0.717 | 1598.28 | 383.587 | 0.0656 |
| 14:45 | 885 | 2 | 100 | 24 | 14 | 44 | 4.7324 | 0 | 3 | 1.75 | 6.65 | 0.7292 | 1604.44 | 385.067 | 0.0691 |
| 15:00 | 900 | 2 | 100 | 24 | 14 | 44 | 24.8451 | 0 | 2.5 | 2 | 40.6793 | 1.936 | 1696.41 | 407.138 | 0.3997 |
| 15:15 | 915 | 3 | 120 | 18 | 12 | 72 | 39.9887 | 0 | 2.5 | 2 | 17.7167 | 1.1706 | 1667.94 | 250.191 | 0.2833 |
| 15:30 | 930 | 3 | 120 | 18 | 12 | 72 | 2.6028 | 58.5143 | 2.5 | 2 | 49.2738 | 1.2472 | 1749.23 | 262.385 | 0.7512 |
| 15:45 | 945 | 3 | 120 | 18 | 12 | 72 | 0 | 19.4286 | 2.5 | 2 | 19.231 | 0.8972 | 1711.9 | 256.785 | 0.2996 |
| 16:00 | 960 | 3 | 120 | 18 | 12 | 72 | 0 | 3.2 | 1.5 | 1.75 | 10.125 | 0.7917 | 1653.9 | 248.085 | 0.1633 |
| 16:15 | 975 | 3 | 120 | 18 | 12 | 72 | 0 | 8.4114 | 1.5 | 1.75 | 12.5752 | 0.7865 | 1682.29 | 252.344 | 0.1993 |
| 16:30 | 990 | 3 | 120 | 18 | 12 | 72 | 0 | 11.52 | 1.5 | 1.75 | 22.285 | 1.0583 | 1703.7 | 255.555 | 0.3488 |
| 16:45 | 1005 | 3 | 120 | 18 | 12 | 72 | 0 | 3.52 | 1.5 | 1.75 | 12.1517 | 0.8539 | 1665.43 | 249.815 | 0.1946 |
| 17:00 | 1020 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 10.5824 | 0.7877 | 1655.36 | 248.304 | 0.1705 |
| 17:15 | 1035 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 6.3923 | 0.6481 | 1616.11 | 242.417 | 0.1055 |
| 17:30 | 1050 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 5.0333 | 0.6028 | 1590.4 | 238.56 | 0.0844 |
| 17:45 | 1065 | 3 | 120 | 18 | 12 | 72 | 0 | 0 | 1 | 1.5 | 3.8667 | 0.5639 | 1555.28 | 233.292 | 0.0663 |
| 21:45 | 1305 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 1.5709 | 0.1249 | 1647.87 | 366.193 | 0.0172 |
| 22:00 | 1320 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 1.3839 | 0.1186 | 1638.7 | 364.155 | 0.0152 |
| 22:15 | 1335 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 1.197 | 0.1124 | 1626.82 | 361.516 | 0.0132 |
| 22:30 | 1350 | 4 | 90 | 20 | 12 | 40 | 0 | 0 | 0.25 | 0.25 | 0.823 | 0.0999 | 1588.1 | 352.911 | 0.0093 |
| 22:45 | 1365 | 4 | 90 | 20 | 12 | 40 | 2.2105 | 0 | 0.25 | 0.25 | 1.01 | 0.1062 | 1610.82 | 357.96 | 0.0113 |
| 23:00 | 1380 | 4 | 90 | 20 | 12 | 40 | 12.6 | 0 | 0.25 | 0.25 | 27.1888 | 0.9788 | 1714.77 | 381.06 | 0.2854 |
| 23:15 | 1395 | 4 | 90 | 20 | 12 | 40 | 19.8947 | 0 | 0.25 | 0.25 | 8.8636 | 0.368 | 1705.99 | 379.108 | 0.0935 |
| 23:30 | 1410 | 4 | 90 | 20 | 12 | 40 | 1.1053 | 50.8732 | 0.25 | 0.25 | 28.1295 | 0.1623 | 1791.88 | 398.197 | 0.2826 |
| 23:45 | 1425 | 4 | 90 | 20 | 12 | 40 | 0 | 16.0901 | 0.25 | 0.25 | 8.868 | 0.0999 | 1782.41 | 396.091 | 0.0896 |
| 00:00 | 0 | 4 | 90 | 20 | 12 | 40 | 0 | 3.0761 | 0.25 | 0.5 | 2.249 | 0.1687 | 1672.59 | 371.686 | 0.0242 |
| 00:15 | 15 | 4 | 90 | 20 | 12 | 40 | 0 | 1.4197 | 0.25 | 0.5 | 1.4208 | 0.1687 | 1604 | 356.444 | 0.0159 |
| Red = over the room available or over a standard. Delay: HCM uniform plus incremental delay. Mean queue = arrivals during red, adjusted for discharge, per cycle. 95th queue = smallest whole number with a Poisson probability of at least 0.95. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SBT/R includes the shared southbound right turn. NY 5 was not counted after 6:00 PM, so it is blank there. Northbound through traffic is not changed by the project. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (13 more sheets in the original file: 0800, Crossing, Truck gate, Parking, Trips, Sensitivity, Plan check, Study check, Simulation, Raw TMC, Raw tube, Raw crossing, Raw gate)

## Parcel7\_Traffic\_Review\_Memo.docx

[Open the file](output/Parcel7_Traffic_Review_Memo.docx) · Word document, 111 KB

**MEMO**

**To:** Elizabeth Kim, Director of Planning and Development

**From:** Transportation Engineer, Engineering Division

**Date:** August 21, 2026

**Re:** Parcel 7, Harborline Cold Storage: traffic review and recommendation

#### 1. Recommendation

**Give consent, with the seven conditions in section 5. Fix the weekday shifts in the lease at 6:30 AM, 2:30 PM and 10:30 PM.** Without those conditions, we advise against consent.

The danger is the railroad crossing. Only 206 feet of road, about eight cars in each lane, lie between the Route 5 stop line and the track. Harborline proposes to change shifts at 3:00 PM, when Basin Stamping already does. The two crowds together would make a line of about 315 feet, over the track. A 2:30 PM change keeps the crowds apart, and the longest line of the day stays at about 185 feet, as it is now. Harborline’s own suggestion, 7:30 AM and 3:30 PM, does not solve the problem.

The truck gate as drawn also fails. It holds two tractor-trailers, not four, and trucks would back up onto Dock Road. A second check-in lane fixes it, and there is room for one.

#### 2. What the project does to traffic

Harborline would add about 630 vehicles a day to the 1,630 that use Dock Road now, an increase of 39 percent. About 60 cars would leave in the first 15 minutes after the day shift ends. Figure 1 shows the result at the crossing for each set of shift times. “Line” in this memo means the 95th percentile line that our Rules call for: longer lines form in about one signal cycle in 20.

**Figure 1. Longest line of vehicles on Dock Road waiting for the Route 5 signal**

(picture: Bar chart of the longest line for each shift option against the 206 feet available before the railroad track)

**Table 1. Effect of the recommended times, by time of day (without Harborline → with)**

| **15 minutes starting**          | **Dock Road line, ft (room: 206)** | **Dock Road delay, sec (limit: 55)** | **Left turn from Route 5, line, ft (room: 225)** | **Left turn delay, sec (limit: 55)** |
|----------------------------------|------------------------------------|--------------------------------------|--------------------------------------------------|--------------------------------------|
| 6:15 AM, day shift arrives       | 30 → 45                            | 28 → 28                              | 55 → 165                                         | 35 → 45                              |
| 6:30 AM, night shift leaves      | 30 → 90                            | 28 → 30                              | 105 → 120                                        | 38 → 40                              |
| 7:45 AM, commuter peak           | 55 → 70                            | 47 → 47                              | 160 → 175                                        | 53 → 54                              |
| 2:15 PM, afternoon shift arrives | 55 → 75                            | 30 → 30                              | 55 → 175                                         | 38 → 46                              |
| 2:30 PM, day shift leaves        | 55 → 150                           | 30 → 34                              | 110 → 130                                        | 41 → 43                              |
| 3:00 PM, Basin Stamping leaves   | 185 → 185                          | 35 → 35                              | 55 → 80                                          | 38 → 39                              |
| 4:30 PM, commuter peak           | 110 → 155                          | 48 → 49                              | 30 → 80                                          | 50 → 51                              |
| 10:30 PM, afternoon shift leaves | 25 → 125                           | 27 → 31                              | 55 → 60                                          | 35 → 35                              |

- **Crossing.** The margin at 3:00 PM is less than one car length, with or without Harborline. Our simulation puts a vehicle on the track at least once on about 1 afternoon in 11 today, 1 in 7 with the recommended times, and 7 in 8 with a 3:00 PM shift change. The only crossing crash in the five-year record was at 3:06 PM, when the gate arm struck a car stopped in line.

- **Route 5.** Through traffic hardly changes: the longest southbound delay stays at 23 seconds. The weak point is the left turn into Dock Road. With a 7:00 AM shift, the line overflows the 225-foot bay into a 45 mph lane.

- **Truck gate.** Harborline expects 12 trucks in the 2:00 PM hour. Check-in at its Cheektowaga building averages 4.0 minutes, not two. By the study’s own method, 13 trucks would be at the gate at the 95th percentile; our simulation of a real afternoon gives six. Two fit. Two more could stand on Dock Road, blocking it, and a fifth would be on the track.

#### 3. Which shift times, and why not the others

We tested all five sets Harborline can offer. All three shifts move together (first time shown is the day shift start).

**Table 2. The five sets of shift times at their worst 15 minutes**

| **Shift starts**        | **Dock Road line, ft (room: 206)** | **Left-turn line, ft (room: 225)** | **Delay, sec, Dock Road / left turn (limit: 55)** | **Days of 63 with train as staff arrive, AM / PM** | **Result**                                                                                                                                                                                                           |
|-------------------------|------------------------------------|------------------------------------|---------------------------------------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6:00 / 2:00 / 10:00     | 190                                | 195                                | 52 / 58                                           | 56 / 61                                            | **Reject.** The regular morning and early afternoon trains block the crossing just as staff arrive. About 21 cars would be held with room for eight; the rest wait on Route 5. The railway cannot move these trains. |
| **6:30 / 2:30 / 10:30** | **185**                            | **175**                            | **51 / 55**                                       | **0 / 1**                                          | **Require. Passes every test with our conditions. Clear of the regular trains and of Basin Stamping.**                                                                                                               |
| 7:00 / 3:00 / 11:00     | 315                                | 275                                | 56 / 79                                           | 0 / 0                                              | **Reject.** Same times as Basin Stamping. The line crosses the track and the left turn overflows.                                                                                                                    |
| 7:30 / 3:30 / 11:30     | 300                                | 245                                | 82 / 67                                           | 0 / 0                                              | **Reject.** At 3:15 PM the State signal cuts Dock Road from 24 seconds of green in every 100 to 18 in every 120. The Port terminal day crew also leaves at 3:30 PM.                                                  |
| 8:00 / 4:00 / 12:00     | 245                                | 320                                | 61 / 96                                           | 0 / 0                                              | **Reject.** Same shorter green at 4:00 PM. In the morning, staff arrive in the commuter peak and overflow the left turn.                                                                                             |

“Days with train” counts the 15 minutes before the shift starts. With the recommended times, the gates were sometimes still down just after 6:00 AM (9 days) or 2:00 PM (13 days), when the first cars arrive. That lasted about two minutes on average and over six on the worst day. Our conditions would not rescue any of the four rejected sets.

#### 4. How far the Committee can rely on the study and plan

The arithmetic is sound: we reproduced all 30 lines of the study’s worksheets. The study answers the wrong question for Dock Road. It should not be the basis for consent, and this memo does not depend on its conclusions. We do not advise sending the application back: our figures fill the gaps, and the conditions correct the faults.

| **What the study or plan says**                                                        | **What we found**                                                                                                                                                                                                     | **Rely on it?**     |
|----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Commuter peaks on Route 5 work in 2027                                                 | Agreed for the hours studied. The Rules call for 2028, which makes no real difference.                                                                                                                                | Yes                 |
| The May 13 count is typical                                                            | It is not. One of Basin Stamping’s two press lines was shut down, with about 111 staff on layoff. From 3:00 to 3:15 PM, 41 vehicles left Dock Road; in a normal week 71 do.                                           | Not for Dock Road   |
| Commuter hours are the critical hours; the project adds 42 to 46 trips                 | Dock Road is busiest at 3:00 PM. The hour around Harborline’s shift change has about 165 trips. The study did not test it.                                                                                            | No                  |
| No objection to 7:30 and 3:30                                                          | Not tested. It fails (Table 2).                                                                                                                                                                                       | No                  |
| The crossing is 212 feet from the signal, over 200, so no link to the signal is needed | The 200-foot figure in the national manual on signs and signals (the MUTCD) is not a cut-off. Beyond it, the line length and the trains are to be considered. The study did not check the hour with the longest line. | No                  |
| The truck gate holds four; check-in takes two minutes                                  | The plan draws 39.5-foot trucks. Harborline will use tractor-trailers, which our Rules count at 75 feet. Two fit.                                                                                                     | No                  |
| Parking, sight lines and driveway spacing are adequate                                 | Agreed. Both shifts overlap, which the study missed, but about 185 cars still fit in 209 spaces.                                                                                                                      | Yes                 |
| Signed by a New York engineer (Rule 3.2)                                               | Our copy names the engineer but has no signature or seal.                                                                                                                                                             | Needs a signed copy |

#### 5. Conditions for the lease

These bind Harborline only. “Weekday” means Monday to Friday. Rule 6.1 would apply to any later change.

|     | **Tenant shall**                                                                                                                                                                                                                                                                                                                                    | **By when**                                                                                                                  | **How checked**                                                                                               |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| 1   | **Shift times.** Start its weekday shifts at 6:30 AM, 2:30 PM and 10:30 PM, and at no other times. Office staff shall work 8:30 AM to 5:00 PM.                                                                                                                                                                                                      | First day of operation, then for the lease term                                                                              | Posted work schedule sent to the Authority 60 days before opening; gate records (condition 6)                 |
| 2   | **Truck gate.** Provide two inbound check-in lanes at Drive A, each with at least 150 feet clear between the check-in stop line and the Dock Road travel lane. Staff both lanes on weekdays from 6:00 to 8:00 AM and 1:00 to 5:00 PM. Let no truck wait on Dock Road; if both lanes are full, admit trucks to the truck court and check them there. | Shown on revised sheets C-101 and C-102 before the building permit referral is signed. Built before the first truck delivery | Engineering Division reviews the sheets and measures the lanes on site; gate records                          |
| 3   | **Outbound trucks.** Release no truck from Drive A on weekdays from 2:30 to 2:50 PM or from 3:00 to 3:20 PM.                                                                                                                                                                                                                                        | First day of operation                                                                                                       | Outbound gate times                                                                                           |
| 4   | **Inbound trucks.** Book no more than 12 inbound trucks in any one hour.                                                                                                                                                                                                                                                                            | First day of operation                                                                                                       | Appointment list and gate records                                                                             |
| 5   | **Corrected study.** Submit a study addendum, signed and sealed by a New York professional engineer, that covers the shift-change hours with Basin Stamping at full staff and uses 75 feet per tractor-trailer.                                                                                                                                     | Before the building permit referral is signed                                                                                | Engineering Division accepts it in writing                                                                    |
| 6   | **Records and opening count.** Send the Authority employee and truck gate records each month, with arrival and release times. Pay for a video count of the Dock Road line, the left-turn line and the truck gate on three days (Tuesday to Thursday), 6:00 to 8:30 AM and 2:00 to 4:00 PM.                                                          | Records: first 12 months. Count: 60 to 90 days after opening, with Basin Stamping on normal hours                            | Records checked monthly. Count report signed by a New York professional engineer, due 30 days after the count |
| 7   | **Correction.** Send a correction plan if (a) from 2:30 to 3:00 PM the line in either lane passes eight vehicles or 200 feet in more than 5 percent of signal cycles, or (b) the count or Authority staff find a truck waiting on Dock Road. Carry out the plan once the Authority approves it.                                                     | Plan within 30 days of the report or notice. Work within 60 days of approval                                                 | Repeat count at the Tenant’s cost                                                                             |

Condition 3 is inside Harborline’s own offer: its letter says a loaded truck can wait 30 minutes without trouble. One tractor-trailer in the 3:00 PM line would push it to about 225 feet. The letter does not say whether office hours can move. If they cannot, left-turn delay at 7:45 AM would be about 58 seconds against the limit of 55, and the Committee could choose to accept that.

#### 6. Requests to the State and the railway

These are for the Authority to make. Consent does not bind either party (Rule 5.4), and our recommendation does not assume they agree. It does assume that the signal keeps its present timing.

- **NYSDOT, signal timing.** Ask the Regional Traffic Engineer to keep the midday plan running until at least 3:15 PM, and to tell us before any change, including the 2028 retiming. If the afternoon plan started at 3:00 PM, Basin Stamping’s line alone would reach about 240 feet, with or without Harborline.

- **Railway, extra trains.** Send a letter asking it to keep extras off the crossing on weekdays from 2:00 to 3:30 PM. Two of the 14 extras this spring fell in that window. Mr. Pierce says he can do this, other than in emergencies, with ten days’ notice.

- **NYSDOT and the railway together.** Ask both to study linking the crossing to the signal, so that a train clears the line off the track. There is no link now. Mr. Pierce’s last one took two years and needs an agreement on who pays, so it cannot be ready for opening.

On its own road, the Authority should post “Do Not Stop on Tracks” signs before the crossing. That is worth doing now, whatever the Committee decides. The 2:30 PM time works only while Basin Stamping stays at 3:00 PM, so the Authority should weigh any later request from Basin Stamping (Rule 6.1) against this lease.

#### 7. Assumptions and limits

We assumed that Dock Road staff will drive as Cheektowaga staff do (about 0.86 cars per person, 71 percent leaving in the first 15 minutes); that the week of April 20, with both Basin Stamping press lines running, is normal; that staff split evenly north and south on Route 5; and that trucks spread evenly through each hour. The recommended times still fit with 10 percent more staff and every worker driving alone. We did not have the text of the MUTCD and worked from knowledge of it; counsel should have the passage checked before anyone quotes it. Winter weather and construction traffic are not covered. The workbook shows every calculation and source.

**Timing.** Harborline wants to start site work in October. Conditions 2 and 5 must be met before the permit referral, so it should start on the revised plan and study now.
