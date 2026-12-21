# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Collections\_Center\_Control\_Schedule\_and\_Analysis.xlsx

[Open the file](output/Collections_Center_Control_Schedule_and_Analysis.xlsx) · Excel workbook, 150 KB

**Sheet: Start here**

| Collections Center: control schedule and supporting calculations |   |   |
|---|---|---|
| Companion to the memorandum of March 27, 2026. Rooms 101, 110, 112 and 115. |   |   |
| Sheet | What it holds | Who needs it |
| Setpoints | Zone temperature by unit, room and dates | Otis Martin: enter |
| Unit schedule | Outside air, free cooling, cooling coil, hot water and night stop, by unit and dates | Otis Martin: enter |
| Overrides and alarms | Restart limits during a night stop; alarm limits, delays and recipients | Otis Martin: enter |
| Commissioning | What to load on which date, tests, and points to confirm before loading | Otis Martin, Henry Cook |
| Room results | Each room month by month: recorded, corrected, and expected under the new program | Everyone |
| Dry winds and summer | The ten dry-wind spells, the paint losses, and the August comparison | Everyone |
| Logger L03 | Why 8 points are added to the Room 112 logger after July 14, 2025 | Everyone |
| Shutdown trials | The two trials re-read by hour | Henry Cook, Otis Martin |
| Night log | Outdoor dew point for each of 365 nights and the hours a unit may stop (live) | Henry Cook, Otis Martin |
| Energy | Savings in an ordinary year and in the loan year (live) | Henry Cook, Raymond Spencer |
| North wall | Surface humidity behind cabinets N-1 to N-6 | Roy Jackson |
| Film freezer | Which film is frozen, its volume and packaging (live) | Roy Jackson |
| Dry boxes | Shale fossils and iron: one kit per box | Benjamin Griffin |
| Loan cases | Leakage, silica gel, and humidity in the cases day by day (live) | Ashley Silva, Christina Riley |
| Purchases | Account 7140: what to buy, what waits, what is refused (live) | Victoria Robinson |
| Actions | Dates and owners | Everyone |
| Method and assumptions | How the figures were made; what is not settled | Anyone checking |
| Daily data | Daily figures behind the charts | Anyone checking |
| Colors: yellow cells are inputs you may change; green cells are results. Cells marked "live" recalculate. |   |   |
| Times: "standard time" is PST all year, as in the trials. The controller runs on local clock time, so the clock times in Unit schedule already allow for daylight saving (March 8 to November 1 in 2026; March 14 to November 7 in 2027). |   |   |
| Dew point is the temperature at which the moisture in air begins to condense. It measures how much water is in the air and does not change when air is only warmed or cooled. That is why it is used here to decide when outside air may come in. |   |   |

**Sheet: Setpoints**

| Zone temperature setpoints |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Enter as dated periods. Where a ramp is shown, enter the new setpoint on the start date and limit the rate of change. |   |   |   |   |   |   |   |   |
| Line | Unit | Room | Start | End | Setpoint, F | Ramp limit | Reached by | Condition or reason |
| T1 | AHU-1 | 101 Gallery | 2026-04-13 | 2027-10-31 | 70 | none | at once | Same as now. Holds through the loan (Lender limits: 66 to 74 F inside the case). |
| T2 | AHU-1 | 101 Gallery | 2027-11-01 | 2028-03-14 | 68 | 1 F per week | 2027-11-14 | Ordinary winter only. Do NOT use in any winter with a loan on display. |
| T3 | AHU-1 | 101 Gallery | 2028-03-15 | 2028-10-31 | 70 | 1 F per week | 2028-03-28 | Then repeat the two ordinary-year lines. |
| T4 | AHU-2 | 110 Mixed Storage | 2026-04-13 | 2026-10-31 | 70 | none | at once | Same as now. |
| T5 | AHU-2 | 110 Mixed Storage | 2026-11-01 | 2027-03-14 | 66 | 1 F per week | 2026-11-29 | A cooler room holds a higher RH with the same moisture: about 5 points at this step. |
| T6 | AHU-2 | 110 Mixed Storage | 2027-03-15 | 2027-10-31 | 70 | 1 F per week | 2027-04-12 | Then repeat from November 1 every year. |
| T7 | AHU-2 | 112 Archives and Photographs | 2026-04-13 | 2026-10-31 | 70 | none | at once | Must equal Room 110 whenever there is no hot water (May 1 to June 30 and October): without reheat the two rooms cannot be held apart. |
| T8 | AHU-2 | 112 Archives and Photographs | 2026-11-01 | 2027-03-14 | 64 | 1 F per week | 2026-12-13 | INTERLOCK: only after Conservation confirms in writing that cabinets N-1 to N-6 are off the north wall. If not confirmed by October 30, leave at 70 F. |
| T9 | AHU-2 | 112 Archives and Photographs | 2027-03-15 | 2027-10-31 | 70 | 1 F per week | 2027-04-26 | Back at 70 F before the boiler goes off on April 30. Then repeat from November 1 every year. |
| T10 | AHU-3 | 115 Paleontology and Archaeology | 2026-04-13 | No end date | 67 | none | at once | Same as now. The cork-lined room drifts between 65 and 70 F over the year. Accept this. |
| Rooms 110 and 112 are never more than 2 F apart in this schedule. The limit with separate reheat is 8 F. |   |   |   |   |   |   |   |   |
| Last year the loggers read 71.2 F in Room 101, 70.4 F in 110 and 69.9 F in 112 at a 70 F setpoint. The expected humidity figures allow for these offsets. |   |   |   |   |   |   |   |   |

**Sheet: Unit schedule**

| Unit operation by period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per unit and period. Enter every column. "E4 date" is the day the outdoor dew-point sensor is commissioned (planned April 20 to 24, 2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Unit | Start | End | Outside-air minimum, % | Free cooling (outside-air changeover) | Dry-bulb high limit, F | Dew-point low limit, F | Dew-point high limit, F | Cooling coil leaving air | Hot water to reheat | Night stop: clock start | Night stop: clock restart | Stop only if outdoor dew point is at or above, F | and at or below, F | Notes |
| U1 | AHU-1 | 2026-04-13 | day before E4 date | 15 | OFF (minimum air only) | - | - | - | Low limit 51 F; valve modulates for zone temperature | On to Apr 30 | none | - | - | - | Interim. No dew-point sensor yet, so no free cooling and no night stop. |
| U2 | AHU-1 | E4 date | 2026-09-13 | 15 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature | Off from May 1 | 20:00 | 06:00 | 38 | 65 | Gallery may stop on most nights: the August trial did not make it damper. |
| U3 | AHU-1 | 2026-09-14 | 2027-03-07 | 15 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature. From Nov 1 existing hot-water sequence 2.3 applies | On from Nov 1 | none | - | - | - | LOAN. Run 24 hours. No night stop for any reason while the loan objects are in the building. |
| U4 | AHU-1 | 2027-03-08 | 2027-03-13 | 15 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 | On | 19:00 | 05:00 | 38 | 65 | Only after Registrar confirms the loan objects have left. |
| U5 | AHU-1 | 2027-03-14 | 2027-11-06 | 15 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 to Apr 30 | On to Apr 30 | 20:00 | 06:00 | 38 | 65 | Ordinary year, daylight time. |
| U6 | AHU-1 | 2027-11-07 | 2028-03-11 | 15 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 | On | 19:00 | 05:00 | 38 | 65 | Ordinary year, standard time. Then repeat. |
| U7 | AHU-2 | 2026-04-13 | day before E4 date | 5 | OFF (minimum air only) | - | - | - | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 to Apr 30 | On to Apr 30 | none | - | - | - | Interim, as for AHU-1. This is how the unit ran December 9 to 19, when the damper was stuck. |
| U8 | AHU-2 | E4 date | 2026-05-31 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 to Apr 30 | Off from May 1 | 20:00 | 06:00 | 38 | 50 |   |
| U9 | AHU-2 | 2026-06-01 | 2026-06-30 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature | Off | none | - | - | - | Run 24 hours. Nights are too damp to stop. |
| U10 | AHU-2 | 2026-07-01 | 2026-09-30 | 5 | ON | 70 | 38 | 50 | FIXED at 51 F, day and night | ON (needs E5 and the Policy 6-12 exemption) | none | - | - | - | Run 24 hours. Zone temperature held by the two reheat coils. If the exemption is refused use line U17 instead. |
| U11 | AHU-2 | 2026-10-01 | 2026-10-31 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature | Off | 20:00 | 06:00 | 38 | 50 |   |
| U12 | AHU-2 | 2026-11-01 | 2027-03-13 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature. Hold at 51 F whenever return-air dew point is above 51 F (sequence 2.3) | On | 19:00 | 05:00 | 38 | 50 |   |
| U13 | AHU-2 | 2027-03-14 | 2027-05-31 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature; sequence 2.3 to Apr 30 | On to Apr 30 | 20:00 | 06:00 | 38 | 50 | Then repeat from June 1 (line U9). October 31 to November 6, 2027: keep 20:00 to 06:00. |
| U14 | AHU-3 | 2026-04-13 | 2026-10-31 | none fitted | not applicable | - | - | - | Direct expansion, for zone temperature | Electric, for zone temperature | 20:00 | 06:00 | no limit | no limit | Can start on April 13: recirculating unit, needs no sensor. |
| U15 | AHU-3 | 2026-11-01 | 2027-03-13 | none fitted | not applicable | - | - | - | Direct expansion, for zone temperature | Electric, for zone temperature | 19:00 | 05:00 | no limit | no limit |   |
| U16 | AHU-3 | 2027-03-14 | 2027-11-06 | none fitted | not applicable | - | - | - | Direct expansion, for zone temperature | Electric, for zone temperature | 20:00 | 06:00 | no limit | no limit | Then repeat. |
| U17 | AHU-2 | Jul 1, 2026 IF the exemption is refused | Sep 30, 2026 | 5 | ON | 70 | 38 | 50 | Low limit 51 F; valve modulates for zone temperature | Off | none | - | - | - | FALLBACK for line U10. Rooms 110 and 112 will then average about 56 to 62% RH, with peaks near 66%. |
| Logic to program |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Free cooling. The outside-air damper may open past minimum (to hold 56 F mixed air, as now) only when the outdoor air is below 70 F AND its dew point is between 38 and 50 F. Outside that window close to minimum at once. Reopen only after the dew point has been back between 39 and 49 F for 30 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • Night stop, AHU-1 and AHU-2. At the start time, stop only if the outdoor dew point is inside the limits for that unit. If it leaves the limits during the night, restart and stay on until morning. The fan-off dampers leak: a stopped unit lets in more outside air than a running one at minimum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • While stopped: fan off, outside-air damper closed, both valves closed (sequence 2.5). On restart hold the outside-air damper at minimum until the zone is within 1 F of setpoint. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| • The outside-air minimum can be set only once per unit, not by period. 15% and 5% are today's values. They supply the fresh air for visitors and staff and have not been changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Overrides and alarms**

| Restart limits and alarms |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A. Restart limits during a night stop (unoccupied override) |   |   |   |   |   |   |   |   |   |
| Unit and sensing room | Low temp, F | High temp, F | Low RH, % | High RH, % |   |   |   |   |   |
| AHU-1, Room 101 | 62 | 79 | none | 70 |   |   |   |   |   |
| AHU-2, Room 110 | 62 | 74 | 30 | 62 |   |   |   |   |   |
| AHU-2, Room 112 | 60 | 74 | 30 | 62 |   |   |   |   |   |
| AHU-3, Room 115 | 62 | 73 | 43 | 58 |   |   |   |   |   |
| AHU-2 restarts if either room reaches a limit. In the trials Room 101 ran between 63.2 and 77.3 F, so its limits are just outside that range. |   |   |   |   |   |   |   |   |   |
| B. Room alarms |   |   |   |   |   |   |   |   |   |
| Room | Low temp, F | High temp, F | Low RH, % | High RH, % | Low dew point, F | High dew point, F | Delay | Recipients (three at most) | First response |
| 101 Gallery, ordinary | 62 | 79 | none | 70 | none | none | 4 hours | Otis Martin; Jesse Peters | Check the unit is running as scheduled. Dry-wind lows are expected here and do not alarm. |
| 101 Gallery, LOAN, Sep 14 to Mar 7 | 67 | 73 | none | 70 | none | none | 1 hour | Otis Martin; Jesse Peters; Ashley Silva | Restore temperature the same day. Read the case loggers. Registrar tells the Lender within one working day if a case leaves its limits. |
| 110 Mixed Storage | 62 | 74 | 30 | 62 | 35 | 56 | 4 hours; low RH 2 hours | Otis Martin; Jesse Peters; Christina Riley | LOW: confirm AHU-2 outside-air damper is at minimum. HIGH: confirm coil at 51 F and hot water on (July to September). |
| 112 Archives and Photographs | 60 | 74 | 30 | 62 | 35 | 56 | 4 hours; low RH 2 hours | Otis Martin; Jesse Peters; Roy Jackson | As Room 110. The two rooms share one air supply: if one alarms, look at both. |
| 115 Paleontology and Archaeology | 63 | 72 | 43 | 58 | none | none | 4 hours | Otis Martin; Jesse Peters; Benjamin Griffin | Cancel the night stop on AHU-3 until the cause is found. |
| C. Plant alarms |   |   |   |   |   |   |   |   |   |
| Point | Condition |   |   |   |   |   | Delay | Recipients | First response |
| AHU-2 outside-air damper | Position above 10% while outdoor dew point is below 38 F |   |   |   |   |   | 30 minutes | Otis Martin; Henry Cook; Jesse Peters | Close by hand. In a dry wind this is the fault that takes paint off objects. |
| AHU-1 outside-air damper | Position above 20% while outdoor dew point is below 38 F |   |   |   |   |   | 30 minutes | Otis Martin; Henry Cook; Jesse Peters | Close to 15% by hand. |
| AHU-2 return-air dew point | Above 53 F, July 1 to September 30 |   |   |   |   |   | 4 hours | Otis Martin; Henry Cook; Jesse Peters | Check boiler, E5 pump and chilled water. |
| Outdoor dew-point sensor | Failed or out of range |   |   |   |   |   | 15 minutes | Otis Martin; Henry Cook; Jesse Peters | Program must fail safe: dampers to minimum, AHU-1 and AHU-2 run all night. |
| Expect about seven low-RH alarms a year in Room 110 on last year's weather, all in dry winds. They are a prompt to check the damper and, next morning, the wagon and the niche. |   |   |   |   |   |   |   |   |   |

**Sheet: Commissioning**

| Loading, testing and points to confirm |   |   |   |   |
|---|---|---|---|---|
| Step | When | What to do | Who | Pass when |
| C1 | By April 10, 2026 | Confirm points Q1 to Q4 below. | Otis Martin | Answers sent to Jesse Peters |
| C2 | April 13, 2026 | Load every dated line. Put the interim lines U1 and U7 in force. Start the AHU-3 night stop (U14). | Otis Martin, contractor | Trend shows dampers at 15% and 5% all day |
| C3 | April 20 to 24, 2026 (E4 date) | Commission the outdoor dew-point sensor. Switch to lines U2 and U8. | Otis Martin | Sensor within 2 F of a psychrometer reading; forced values of 37, 44 and 51 F close, open and close the damper |
| C4 | Same week | Test the night stop on AHU-1 and AHU-2 with forced dew points of 37, 44 and 66 F. Test each restart limit. | Otis Martin | AHU-2 stops only at 44 F; AHU-1 stops only at 44 F |
| C5 | By June 24, 2026 | Commission E5 hot water. Run AHU-2 at 51 F coil with both reheat coils for 48 hours. | Henry Cook, Otis Martin | Return dew point 50 to 53 F; both rooms within 1 F of 70 F |
| C6 | September 14, 2026 | Put line U3 in force. Read back to Registrar that AHU-1 has no night stop. | Otis Martin | Trend shows fan on all night |
| C7 | October 30, 2026 | Confirm in writing that the cabinets are off the north wall, or tell Otis to hold Room 112 at 70 F. | Jesse Peters | Message on file |
| C8 | First dry wind after October 1 | Read dampers and Room 110 RH the same day. | Otis Martin, Jesse Peters | AHU-2 damper at 5%; RH falls no faster than about 15 points in 24 hours and stays above about 23% |
| Points the papers do not settle: please confirm before loading |   |   |   |   |
| No. | Subject | Question | Who | If the answer is no |
| Q1 | Room sensors | Is there a live temperature and RH sensor in each of the four rooms on the new controller? Last year's trend shows only AHU-2 return air. Alarms and restart limits need them. | Otis Martin | 110 and 112: use AHU-2 return dew point. 101 and 115: weekly logger reading until sensors are fitted. No price is on file. |
| Q2 | Dew point and free cooling | Can the controller use the 70 F dry-bulb limit and both dew-point limits together? | Otis Martin, contractor | Use the two dew-point limits and keep 70 F as the outdoor-temperature limit on damper opening |
| Q3 | Night stop by dew point | Can a running night stop be ended when the dew point leaves the limits? | Otis Martin, contractor | Decide once, at the start time, and narrow AHU-2 to 40 to 48 F |
| Q4 | Coil sensor | The trended AHU-2 supply temperature (54.5 to 58 F while cooling) is warmer than the coil. Is there a sensor right after the coil to hold 51 F? | Otis Martin | Hold return-air dew point at 51 F instead |

**Sheet: Room results**

| What each room did and what to expect |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly RH from hourly data. Recorded: March 2025 to February 2026. Expected: the same weather with the new program, calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room 101 Gallery, RH % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Recorded average | Recorded lowest | Recorded highest | Expected, loan year average | Expected, loan year lowest | Expected, loan year highest | Expected, ordinary year average | Expected, ordinary year lowest | Expected, ordinary year highest |   |   |   |   |   |   |
| Mar | 36.2 | 14.6 | 50.4 | 38.1 | 18.4 | 49.3 | 38.6 | 18.4 | 49.3 |   |   |   |   |   |   |
| Apr | 41.9 | 31.4 | 49.9 | 42.5 | 34.1 | 48.4 | 42.5 | 34.1 | 48.4 |   |   |   |   |   |   |
| May | 48.1 | 34 | 62.9 | 48.2 | 35.6 | 61 | 48.2 | 35.6 | 61 |   |   |   |   |   |   |
| Jun | 55 | 46.1 | 62.8 | 55.3 | 49 | 62.1 | 55.3 | 49 | 62.1 |   |   |   |   |   |   |
| Jul | 61.9 | 50.3 | 68.7 | 61.9 | 53 | 69.1 | 61.9 | 53 | 69.1 |   |   |   |   |   |   |
| Aug | 61.3 | 50.6 | 68.9 | 62.7 | 53 | 71.4 | 62.7 | 53 | 71.4 |   |   |   |   |   |   |
| Sep | 56.8 | 40.2 | 68.1 | 56.7 | 41.2 | 71.8 | 57 | 44.2 | 71.8 |   |   |   |   |   |   |
| Oct | 42.8 | 13.2 | 59.4 | 43.1 | 14.6 | 57.7 | 43.5 | 14.6 | 57.7 |   |   |   |   |   |   |
| Nov | 35.7 | 11.7 | 49.3 | 35.9 | 13.2 | 47.3 | 38.3 | 13.7 | 51 |   |   |   |   |   |   |
| Dec | 32.6 | 11.7 | 46.9 | 33.2 | 13.4 | 46.4 | 35.7 | 14.3 | 49.7 |   |   |   |   |   |   |
| Jan | 33.4 | 11.3 | 49.1 | 33.8 | 13.1 | 47.4 | 36.5 | 14 | 50.9 |   |   |   |   |   |   |
| Feb | 36.7 | 13.5 | 47.9 | 36.1 | 15.1 | 46.9 | 38.8 | 16.2 | 50.2 |   |   |   |   |   |   |
| Year | 45.3 | 11.3 | 68.9 | 45.7 | 13.1 | 71.8 | 46.6 | 13.7 | 71.8 |   |   |   |   |   |   |
| Room 110 Mixed Storage, RH % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Recorded average | Recorded lowest | Recorded highest | Expected average | Expected lowest | Expected highest | Expected if summer hot water is refused average | Expected if summer hot water is refused lowest | Expected if summer hot water is refused highest |   |   |   |   |   |   |
| Mar | 37.2 | 16.7 | 51.1 | 42.9 | 34.6 | 52.4 | 42.9 | 34.6 | 52.4 |   |   |   |   |   |   |
| Apr | 43 | 33.6 | 50.8 | 43.4 | 37.3 | 47.7 | 43.4 | 37.3 | 47.7 |   |   |   |   |   |   |
| May | 48.2 | 35.7 | 62.2 | 47.5 | 36.6 | 56.2 | 47.5 | 36.6 | 56.2 |   |   |   |   |   |   |
| Jun | 55.9 | 48.3 | 63 | 55.1 | 49 | 59.5 | 55.1 | 49 | 59.5 |   |   |   |   |   |   |
| Jul | 60.3 | 53.7 | 66.5 | 50.3 | 50.3 | 55.8 | 60.2 | 56.8 | 64 |   |   |   |   |   |   |
| Aug | 57.6 | 48.5 | 73.5 | 50.3 | 50.3 | 50.3 | 60.7 | 56.9 | 65.1 |   |   |   |   |   |   |
| Sep | 56.4 | 44.3 | 64.3 | 49.9 | 44.1 | 50.3 | 56.3 | 44.6 | 63.3 |   |   |   |   |   |   |
| Oct | 43.7 | 14.7 | 59.9 | 44.7 | 31 | 53 | 44.8 | 31 | 54.1 |   |   |   |   |   |   |
| Nov | 36.8 | 14 | 49.7 | 40.9 | 23.1 | 52.1 | 40.9 | 23.1 | 52.1 |   |   |   |   |   |   |
| Dec | 33.8 | 13.2 | 48.4 | 41 | 25.4 | 54.2 | 41 | 25.4 | 54.2 |   |   |   |   |   |   |
| Jan | 34.2 | 12.4 | 50.4 | 41.3 | 27.2 | 55 | 41.3 | 27.2 | 55 |   |   |   |   |   |   |
| Feb | 37 | 14.1 | 48.9 | 43.2 | 29.9 | 53.6 | 43.2 | 29.9 | 53.6 |   |   |   |   |   |   |
| Year | 45.3 | 12.4 | 73.5 | 45.9 | 23.1 | 59.5 | 48.1 | 23.1 | 65.1 |   |   |   |   |   |   |
| Room 112 Archives and Photographs, RH % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Logger L03 as read average | Logger L03 as read lowest | Logger L03 as read highest | L03 corrected average | L03 corrected lowest | L03 corrected highest | Expected average | Expected lowest | Expected highest | Expected if summer hot water is refused average | Expected if summer hot water is refused lowest | Expected if summer hot water is refused highest |   |   |   |
| Mar | 38.1 | 16.9 | 51.8 | 38.1 | 16.9 | 51.8 | 46.8 | 37.7 | 57.2 | 46.8 | 37.7 | 57.2 |   |   |   |
| Apr | 43.9 | 34.6 | 51.7 | 43.9 | 34.6 | 51.7 | 46.1 | 38.1 | 52 | 46.1 | 38.1 | 52 |   |   |   |
| May | 50.2 | 36.5 | 63.2 | 50.2 | 36.5 | 63.2 | 48.4 | 37.3 | 57.2 | 48.4 | 37.3 | 57.2 |   |   |   |
| Jun | 57 | 49.7 | 64 | 57 | 49.7 | 64 | 56 | 49.8 | 60.5 | 56 | 49.8 | 60.5 |   |   |   |
| Jul | 57 | 49.7 | 66.6 | 61.5 | 54.6 | 66.6 | 51.2 | 51.1 | 56.8 | 61.3 | 57.8 | 65.1 |   |   |   |
| Aug | 50.9 | 42.1 | 66 | 58.9 | 50.1 | 74 | 51.1 | 51.1 | 51.1 | 61.8 | 57.9 | 66.2 |   |   |   |
| Sep | 49.2 | 37.2 | 57.2 | 57.2 | 45.2 | 65.2 | 50.7 | 44.9 | 51.1 | 57.2 | 45.3 | 64.4 |   |   |   |
| Oct | 36.4 | 6.6 | 52 | 44.4 | 14.6 | 60 | 45.4 | 31.5 | 53.9 | 45.5 | 31.5 | 55 |   |   |   |
| Nov | 29.4 | 6.7 | 42.3 | 37.4 | 14.7 | 50.3 | 41.6 | 23.5 | 53 | 41.6 | 23.5 | 53 |   |   |   |
| Dec | 26.2 | 5.5 | 40.7 | 34.2 | 13.5 | 48.7 | 44.2 | 27.7 | 59.2 | 44.2 | 27.7 | 59.2 |   |   |   |
| Jan | 26.9 | 4.8 | 42.2 | 34.9 | 12.8 | 50.2 | 45 | 29.6 | 60 | 45 | 29.6 | 60 |   |   |   |
| Feb | 29.6 | 6.8 | 41.1 | 37.6 | 14.8 | 49.1 | 47.2 | 32.6 | 58.4 | 47.2 | 32.6 | 58.4 |   |   |   |
| Year | 41.3 | 4.8 | 66.6 | 46.3 | 12.8 | 74 | 47.8 | 23.5 | 60.5 | 50.1 | 23.5 | 66.2 |   |   |   |
| Room 112 behind cabinet N-3 (logger L04), and Room 115, RH % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Behind N-3 recorded average | Behind N-3 recorded lowest | Behind N-3 recorded highest | Room 115 recorded average | Room 115 recorded lowest | Room 115 recorded highest |   |   |   |   |   |   |   |   |   |
| Mar | 47.6 | 17.6 | 69.3 | 48.4 | 46.4 | 50.1 |   |   |   |   |   |   |   |   |   |
| Apr | 51.1 | 38.3 | 63.3 | 48.6 | 47.2 | 50.1 |   |   |   |   |   |   |   |   |   |
| May | 53.1 | 35.6 | 73.1 | 48.6 | 46.7 | 50.6 |   |   |   |   |   |   |   |   |   |
| Jun | 58.3 | 47.3 | 73.6 | 49.4 | 47.8 | 50.9 |   |   |   |   |   |   |   |   |   |
| Jul | 58.7 | 52.1 | 66.9 | 51.3 | 48.5 | 54.4 |   |   |   |   |   |   |   |   |   |
| Aug | 56 | 46.4 | 71.9 | 53.5 | 50.7 | 56.4 |   |   |   |   |   |   |   |   |   |
| Sep | 54.4 | 44.5 | 64.8 | 52.3 | 49.8 | 54.4 |   |   |   |   |   |   |   |   |   |
| Oct | 46.7 | 15.1 | 68.8 | 48.7 | 46.3 | 51.7 |   |   |   |   |   |   |   |   |   |
| Nov | 45 | 13.8 | 69.8 | 46.6 | 44.4 | 48.7 |   |   |   |   |   |   |   |   |   |
| Dec | 46.5 | 15.3 | 70.6 | 47 | 44.8 | 49.5 |   |   |   |   |   |   |   |   |   |
| Jan | 48.9 | 14 | 72.1 | 47.7 | 45.1 | 50.2 |   |   |   |   |   |   |   |   |   |

… (27 more rows in the original file)

**Sheet: Dry winds and summer**

| What drives the rooms: dry winds in winter, missing reheat in summer |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A. Spells with outdoor dew point below 32 F |   |   |   |   |   |   |   |   |
| Start | Hours | Lowest outdoor dew point, F | AHU-2 damper, average % | Room 110 lowest RH | Room 112 lowest RH (corrected) | Room 101 lowest RH | Room 110 expected lowest, new program | What the care log says |
| Mar 13, 2025, 00:00 | 31 | 18 | 72 | 16.7 | 16.9 | 14.6 | 37.2 | March 13: dusty, dry, static |
| Oct 9, 2025, 22:00 | 42 | 15.3 | 40 | 14.7 | 14.6 | 13.2 | 31 | October 10: gallery very dry |
| Oct 25, 2025, 00:00 | 35 | 20.1 | 39 | 17.7 | 18.4 | 15.6 | 34.5 | October 27: portrait drawing at corners |
| Nov 6, 2025, 20:00 | 54 | 12.7 | 36 | 14 | 14.7 | 11.7 | 23.1 | November 10: wagon, new losses; wardrobe joints open |
| Nov 21, 2025, 23:00 | 32 | 19.3 | 79 | 15 | 15.7 | 13.6 | 36.3 | November 24: flume model cracked (Gallery) |
| Dec 11, 2025, 21:00 | 50 | 14.4 | 5 | 25.2 | 25.2 | 11.7 | 27.4 | AHU-2 damper stuck at minimum. December 15: NO new losses in Room 110. Flume model crack longer in the Gallery, where the damper was working |
| Dec 28, 2025, 20:00 | 49 | 15.8 | 80 | 13.2 | 13.5 | 13.1 | 25.4 | No entry |
| Jan 6, 2026, 21:00 | 50 | 14 | 73 | 12.4 | 12.8 | 11.3 | 28.5 | January 9: niche, fresh losses |
| Jan 26, 2026, 21:00 | 49 | 17.1 | 79 | 14.9 | 14.8 | 13.6 | 27.2 | No entry |
| Feb 20, 2026, 22:00 | 39 | 17.8 | 86 | 14.1 | 14.8 | 13.5 | 29.9 | February 23: no new losses; niche already faced with tissue |
| Reading. With the damper working Room 110 fell to 12 to 18%. With the damper stuck nearly shut it fell only to 25%, in a wind just as dry, and nothing was lost. The Gallery, with its damper working in the same wind, fell to 12%. |   |   |   |   |   |   |   |   |
| B. Summer: same outdoor dew point, three ways of running (July 15 to September 9, 2025) |   |   |   |   |   |   |   |   |
| Outdoor dew point (24 h average) | Hours | How AHU-2 ran | Room 101 RH | Room 110 RH | Room 112 RH (corrected) |   |   |   |
| 60 to 62 F | 46 | Boiler lit | 63.1457 | 51.0804 | 51.9 |   |   |   |
| 60 to 62 F | 139 | Normal | 62.9423 | 60.7439 | 61.4518 |   |   |   |
| 62 to 64 F | 107 | Boiler lit | 64.4215 | 50.943 | 52.0364 |   |   |   |
| 62 to 64 F | 147 | Night shutdown | 61.1224 | 64.0571 | 65.4748 |   |   |   |
| 62 to 64 F | 89 | Normal | 63.718 | 60.7989 | 62.5124 |   |   |   |
| 64 to 66 F | 28 | Boiler lit | 65.8821 | 50.7714 | 51.3607 |   |   |   |
| 64 to 66 F | 130 | Night shutdown | 61.33 | 64.6054 | 65.9877 |   |   |   |
| 64 to 66 F | 131 | Normal | 63.5374 | 61.1359 | 62.2344 |   |   |   |
| Reading. The chilled coil can only dry the air if something warms it again afterwards. With the boiler lit (August 18 to 29) Rooms 110 and 112 settled at about 51%, even with outdoor dew points of 62 to 66 F. The night shutdown made them damper. It did not make the Gallery damper. |   |   |   |   |   |   |   |   |

**Sheet: Logger L03**

| Room 112 reference logger: correction after July 14, 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| On July 14, 2025 at 10:00 the sensor head was changed for an untested spare. From that hour L03 reads about 8 points of RH too low. All Room 112 figures from that hour on are corrected by +8.0. |   |   |   |   |   |
| Check | Before July 14 | After July 14 | Change | Points | Source |
| RH expected from L04 moisture minus L03 reading | -0.3 | 8.02 | 8.32 | 3239 / 5506 | Same shared air, so moisture should match |
| RH expected from L02 moisture minus L03 reading | -0.26 | 8.03 | 8.29 | 3047 / 5507 | Same shared air, so moisture should match |
| Contractor's chilled mirror, Jan 14, 6:10 to 6:50 am: 48% | 48 | 38.8 | 9.2 | 1 | Thermal survey. Certified instrument. B = mirror, C = L03 |
| Step in the hour of the change (09:00 to 10:00) | 61.8 | 52.9 | -8.9 | 1 | Logger export |
| The gap is the same at every RH from 15 to 75% and in every month since July, so one correction serves. It is good to about 1 to 2 points. The mirror suggests 9; 8.0 is used because it rests on 5,500 hourly readings. E13 replaces the head. |   |   |   |   |   |
| L04 is NOT faulty. Its moisture (dew point) agrees with L02 to within 0.01 F on average over the year. It runs away from L03 because it sits against a cold wall, and because L03 is wrong. Keep it. |   |   |   |   |   |

**Sheet: Shutdown trials**

| The two night-shutdown trials, read by hour |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 days each, 288 hours, all three units off 7 pm to 5 am standard time. Facilities reported averages over day and night. |   |   |   |   |   |   |   |   |   |   |
| Room | Average RH reported | Average RH, corrected | Highest RH | Average, 4 to 6 am | Average, 3 to 5 pm | Hours above 60% | Hours above 65% | Lowest temp, F | Highest temp, F | Average daily RH swing |
| August 4 to 15, 2025 |   |   |   |   |   |   |   |   |   |   |
| 101 Gallery | 61 | 61.0083 | 68.2 | 63.9361 | 58.8889 | 166 | 39 | 70.6 | 77.3 | 9.65 |
| 110 Mixed Storage | 64 | 64.0337 | 73.5 | 69.0722 | 58.6972 | 221 | 128 | 69.7 | 73 | 11.7 |
| 112 Archives | 57.4 | 65.4472 | 74 | 70.6694 | 60.0278 | 254 | 154 | 69.3 | 73.1 | 12.075 |
| 112 behind N-3 | left out | 61.3206 | 71.9 | 68.1667 | 54.9556 | 164 | 80 | 70.2 | 74.4 | 14.65 |
| 115 Paleontology | 53.5 | 53.5108 | 56.4 | 53.8583 | 53.7694 | 0 | 0 | 68.3 | 70.4 | 2.9 |
| February 2 to 13, 2026 |   |   |   |   |   |   |   |   |   |   |
| 101 Gallery | 37.4 | 37.4021 | 47.9 | 40.4389 | 34.6722 | 0 | 0 | 63.2 | 72.6 | 9.6417 |
| 110 Mixed Storage | 36.9 | 36.8552 | 40.3 | 37.6861 | 35.9333 | 0 | 0 | 68.6 | 71.1 | 3.3333 |
| 112 Archives | 29.3 | 37.2962 | 42.7 | 38.1472 | 36.675 | 0 | 0 | 67.6 | 70.6 | 3.375 |
| 112 behind N-3 | left out | 46.1639 | 55.3 | 49.0889 | 43.7472 | 0 | 0 | 59.1 | 68 | 6.9583 |
| 115 Paleontology | 48.5 | 48.534 | 50.3 | 48.4861 | 48.2111 | 0 | 0 | 64.6 | 66.2 | 2.5333 |
| • August. The reported averages are copied correctly from the export, but they hide the nights, and Room 112 was read on a faulty logger. Rooms 110 and 112 climbed about 9 points every night, to peaks of 74%. Staff smelled must on August 8 and 13, and the wardrobe drawers stuck until the boiler was … |   |   |   |   |   |   |   |   |   |   |
| • The Gallery did not get damper in August: 61.0% against about 63% on ordinary days with the same outdoor moisture (see Dry winds and summer, part B). It did get warm, up to 77.3 F. |   |   |   |   |   |   |   |   |   |   |
| • February. The trial nights had outdoor dew points of 40 to 45 F. No dry wind and no wet spell occurred, so the trial says nothing about either. That is why the night stop is tied to outdoor dew point. |   |   |   |   |   |   |   |   |   |   |
| • Gallery temperature in February fell to 63.2 F, with up to 8.7 F change in 24 hours. The loan allows 66 to 74 F and 4 F in 24 hours. No night stop is possible there during the loan. |   |   |   |   |   |   |   |   |   |   |
| • Room 115 showed no effect in either trial. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Night log**

| Outdoor dew point each night and the hours each unit may stop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns D to M: hourly outdoor dew point, F, 7 pm to 4 am standard time. Columns N to Q recalculate from the limits on sheet Energy. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Evening of | Month | Loan nights | 7 pm | 8 pm | 9 pm | 10 pm | 11 pm | 12 am | 1 am | 2 am | 3 am | 4 am | AHU-1 ordinary, h | AHU-1 loan year, h | AHU-2, h |
| weight |   |   | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |   |   |   |
| 2025-03-01 | 3 | 1 | 41.1 | 40.4 | 40.2 | 40.2 | 40 | 39.9 | 40.1 | 40.5 | 40.7 | 40.3 | 10 | 0 | 10 |
| 2025-03-02 | 3 | 1 | 38.3 | 37.5 | 37.5 | 37.1 | 37.5 | 36.5 | 37.3 | 37.6 | 38.3 | 38.6 | 1 | 0 | 1 |
| 2025-03-03 | 3 | 1 | 39.6 | 39.9 | 39.1 | 39.1 | 39.7 | 40.1 | 40 | 40.2 | 39.8 | 40.3 | 10 | 0 | 10 |
| 2025-03-04 | 3 | 1 | 38.4 | 37.7 | 37.3 | 37.7 | 37.4 | 37.4 | 37.5 | 37.6 | 37.9 | 37.7 | 1 | 0 | 1 |
| 2025-03-05 | 3 | 1 | 38.8 | 38.3 | 38.4 | 38.1 | 37.8 | 38.7 | 38.3 | 38.9 | 39.3 | 39.2 | 4 | 0 | 4 |
| 2025-03-06 | 3 | 1 | 39.1 | 37.8 | 38 | 37.9 | 38.2 | 37.7 | 38.3 | 38.3 | 38.6 | 39 | 1 | 0 | 1 |
| 2025-03-07 | 3 | 1 | 41.2 | 40.3 | 40.7 | 39.8 | 40.6 | 40.2 | 40.9 | 40.9 | 41.3 | 41.6 | 10 | 0 | 10 |
| 2025-03-08 | 3 | 0 | 42.5 | 42.3 | 42.1 | 42.7 | 42.3 | 42.5 | 42.2 | 42.7 | 42.6 | 42.7 | 10 | 10 | 10 |
| 2025-03-09 | 3 | 0 | 40.5 | 39.8 | 40 | 39.7 | 39.7 | 39.5 | 39.4 | 40.1 | 40.4 | 40.7 | 10 | 10 | 10 |
| 2025-03-10 | 3 | 0 | 41.4 | 41.3 | 41.6 | 41.3 | 41.6 | 41.4 | 40.9 | 39.1 | 38.9 | 39.2 | 10 | 10 | 10 |
| 2025-03-11 | 3 | 0 | 47.1 | 47.7 | 47.3 | 47.2 | 45 | 43.2 | 41.4 | 40.1 | 40.2 | 40.8 | 10 | 10 | 10 |
| 2025-03-12 | 3 | 0 | 48.1 | 47.7 | 42.8 | 36.6 | 32.6 | 26.9 | 24 | 21 | 20.8 | 21.3 | 3 | 3 | 3 |
| 2025-03-13 | 3 | 0 | 21.7 | 24.1 | 21.6 | 21.7 | 20.8 | 21.4 | 22.1 | 22.1 | 22.8 | 26.8 | 0 | 0 | 0 |
| 2025-03-14 | 3 | 0 | 47.3 | 48.2 | 48.1 | 48.6 | 48.5 | 48.6 | 47.2 | 46.2 | 45.4 | 46.1 | 10 | 10 | 10 |
| 2025-03-15 | 3 | 0 | 46.2 | 44.8 | 44.4 | 44.1 | 43.8 | 44 | 44.4 | 44.5 | 44.6 | 45 | 10 | 10 | 10 |
| 2025-03-16 | 3 | 0 | 45.6 | 45.4 | 45.7 | 45.7 | 45.6 | 45.3 | 45.6 | 46.1 | 45.7 | 45.9 | 10 | 10 | 10 |
| 2025-03-17 | 3 | 0 | 43 | 42.5 | 41.5 | 42 | 41.7 | 41.3 | 41.4 | 42 | 41.9 | 42.5 | 10 | 10 | 10 |
| 2025-03-18 | 3 | 0 | 44.2 | 43.7 | 43.8 | 43.9 | 43.5 | 43.6 | 43.8 | 44.5 | 44.3 | 45 | 10 | 10 | 10 |
| 2025-03-19 | 3 | 0 | 44.4 | 43.8 | 43.4 | 43.5 | 43.2 | 43 | 43.4 | 43.8 | 43.9 | 44.3 | 10 | 10 | 10 |
| 2025-03-20 | 3 | 0 | 44.5 | 44.4 | 44.7 | 45 | 44.7 | 45 | 45.2 | 44.9 | 45.3 | 45.5 | 10 | 10 | 10 |
| 2025-03-21 | 3 | 0 | 44.8 | 44.8 | 45.2 | 44.7 | 44.5 | 45 | 44.8 | 44.8 | 45.1 | 44.7 | 10 | 10 | 10 |
| 2025-03-22 | 3 | 0 | 41 | 41.1 | 40.6 | 39.9 | 40.1 | 39.7 | 39.8 | 39.8 | 39.3 | 40 | 10 | 10 | 10 |
| 2025-03-23 | 3 | 0 | 36.8 | 36.4 | 36.8 | 36.9 | 36.2 | 35.8 | 35.7 | 36.3 | 36.3 | 36.7 | 0 | 0 | 0 |
| 2025-03-24 | 3 | 0 | 36.4 | 36.1 | 37.4 | 35.6 | 35.8 | 36.5 | 36 | 36.7 | 36.7 | 37.6 | 0 | 0 | 0 |
| 2025-03-25 | 3 | 0 | 40.5 | 41.2 | 40.7 | 41.1 | 40.8 | 41.6 | 40.9 | 41.7 | 42.1 | 42.5 | 10 | 10 | 10 |
| 2025-03-26 | 3 | 0 | 43 | 43.7 | 43.2 | 43.3 | 42.9 | 43.3 | 43.6 | 44.2 | 45.3 | 46.4 | 10 | 10 | 10 |
| 2025-03-27 | 3 | 0 | 48.5 | 48.8 | 48 | 48.4 | 48.6 | 47.9 | 48.4 | 48.5 | 48.5 | 48.2 | 10 | 10 | 10 |
| 2025-03-28 | 3 | 0 | 49.3 | 49.4 | 48.7 | 48.1 | 48.6 | 47.9 | 48.1 | 48.1 | 48.3 | 48.1 | 10 | 10 | 10 |
| 2025-03-29 | 3 | 0 | 50.6 | 50.4 | 50.8 | 51.5 | 52 | 52.6 | 52.3 | 52.5 | 52.6 | 52.6 | 10 | 10 | 0 |
| 2025-03-30 | 3 | 0 | 49.3 | 48.1 | 47.6 | 47.2 | 46.8 | 46.1 | 46.4 | 46.8 | 46.3 | 47 | 10 | 10 | 10 |
| 2025-03-31 | 3 | 0 | 44 | 43.1 | 42.5 | 42.7 | 42.1 | 42.3 | 42.4 | 42.3 | 42.3 | 43 | 10 | 10 | 10 |
| 2025-04-01 | 4 | 0 | 40.7 | 40.9 | 39.3 | 39.9 | 39.2 | 39.3 | 40 | 40.3 | 41 | 41.3 | 10 | 10 | 10 |
| 2025-04-02 | 4 | 0 | 44.1 | 44.3 | 43.8 | 44.5 | 44.5 | 44.9 | 45.3 | 45.3 | 45.4 | 45.5 | 10 | 10 | 10 |
| 2025-04-03 | 4 | 0 | 44.9 | 43.7 | 44.3 | 43.5 | 43.5 | 43.6 | 43.5 | 44.1 | 44.2 | 44.8 | 10 | 10 | 10 |
| 2025-04-04 | 4 | 0 | 44.8 | 44.7 | 44.8 | 45.1 | 44.7 | 45 | 45.5 | 45.4 | 46.1 | 46.3 | 10 | 10 | 10 |
| 2025-04-05 | 4 | 0 | 49.3 | 49.6 | 49.3 | 50.2 | 50.3 | 50.6 | 50.3 | 50.4 | 50.5 | 50.7 | 10 | 10 | 3 |
| 2025-04-06 | 4 | 0 | 48.9 | 47.7 | 47.9 | 47.3 | 47.4 | 47 | 47.3 | 47.3 | 47.5 | 47.3 | 10 | 10 | 10 |
| 2025-04-07 | 4 | 0 | 44.9 | 44.6 | 44.3 | 44.6 | 44.3 | 44.6 | 44.3 | 44.3 | 44.4 | 44.7 | 10 | 10 | 10 |
| 2025-04-08 | 4 | 0 | 42.4 | 42.4 | 41.9 | 42.1 | 41.5 | 41.6 | 42 | 42.2 | 42.5 | 43.4 | 10 | 10 | 10 |
| 2025-04-09 | 4 | 0 | 45.2 | 45.2 | 44.9 | 45.4 | 45.3 | 45.4 | 44.8 | 43.9 | 42.9 | 43.7 | 10 | 10 | 10 |
| 2025-04-10 | 4 | 0 | 48.4 | 47.5 | 48.1 | 48.3 | 48.2 | 48.3 | 46.8 | 45.7 | 45.8 | 46.4 | 10 | 10 | 10 |
| 2025-04-11 | 4 | 0 | 47.4 | 47.5 | 47.5 | 47.7 | 47.3 | 47.2 | 47.6 | 47.5 | 47.7 | 48.1 | 10 | 10 | 10 |
| 2025-04-12 | 4 | 0 | 46.3 | 46.4 | 45.9 | 45.1 | 45.2 | 45.4 | 45.3 | 45.1 | 46.5 | 46.4 | 10 | 10 | 10 |
| 2025-04-13 | 4 | 0 | 45.6 | 44.9 | 44.5 | 44.9 | 45 | 45 | 45.3 | 44.6 | 45.5 | 46.2 | 10 | 10 | 10 |
| 2025-04-14 | 4 | 0 | 46.2 | 46.2 | 46.1 | 45.7 | 45.6 | 46.3 | 46 | 46.7 | 47.1 | 47.3 | 10 | 10 | 10 |
| 2025-04-15 | 4 | 0 | 49.3 | 49.1 | 48.9 | 49.1 | 48.8 | 49.1 | 48.6 | 48.9 | 49 | 49.4 | 10 | 10 | 10 |
| 2025-04-16 | 4 | 0 | 46.6 | 45.6 | 45.2 | 45 | 44.7 | 45.1 | 44.9 | 45 | 44.6 | 45.3 | 10 | 10 | 10 |
| 2025-04-17 | 4 | 0 | 43.6 | 43.4 | 43.3 | 42.9 | 42.7 | 42.9 | 43.4 | 43.8 | 43.7 | 43.9 | 10 | 10 | 10 |
| 2025-04-18 | 4 | 0 | 46 | 45.9 | 46.4 | 46 | 46 | 46.5 | 46.9 | 46.7 | 47 | 47.8 | 10 | 10 | 10 |
| 2025-04-19 | 4 | 0 | 49 | 48 | 48.4 | 48.3 | 48.4 | 48.5 | 48.5 | 48.9 | 49 | 49.7 | 10 | 10 | 10 |
| 2025-04-20 | 4 | 0 | 48.7 | 48.1 | 48 | 47.7 | 47.6 | 48.1 | 48 | 48.1 | 48.2 | 48.5 | 10 | 10 | 10 |
| 2025-04-21 | 4 | 0 | 47.9 | 47.1 | 47.2 | 46.5 | 47.1 | 46.5 | 47.7 | 47.4 | 47.3 | 48.3 | 10 | 10 | 10 |
| 2025-04-22 | 4 | 0 | 49.1 | 49.6 | 49 | 49.2 | 49.2 | 49.5 | 49.3 | 48 | 47.6 | 47.8 | 10 | 10 | 10 |
| 2025-04-23 | 4 | 0 | 49.3 | 48.9 | 49 | 48.3 | 48.6 | 48.8 | 48.8 | 48.7 | 48.5 | 48.9 | 10 | 10 | 10 |
| 2025-04-24 | 4 | 0 | 45.1 | 44 | 44.1 | 43.7 | 42.9 | 43.2 | 43.3 | 43.2 | 43.6 | 43.9 | 10 | 10 | 10 |
| 2025-04-25 | 4 | 0 | 42.4 | 42.3 | 41.7 | 41.2 | 41.9 | 41.2 | 41.9 | 42.3 | 42.3 | 42.9 | 10 | 10 | 10 |

… (309 more rows and more columns in the original file)

**Sheet: Energy**

| Electricity: what the night stop saves, and what the other measures use |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live. kW figures are from Facilities' submeter readings. Nights are last year's weather. |   |   |   |   |   |   |   |
| Limits for a night stop |   |   |   |   |   |   |   |
| Unit | Outdoor dew point from, F | to, F | kW avoided, Nov to May | kW avoided, Jun to Oct | Months allowed |   |   |
| AHU-1 | 38 | 65 | 9.5 | 14.5 | All (none during loan) |   |   |
| AHU-2 | 38 | 50 | 14 | 21 | October to May |   |   |
| AHU-3 | none | none | 4.2 | 6 | All |   |   |
| Hours stopped | Nov to May | Jun to Oct | kWh saved | Facilities proposal, kWh | Not granted, kWh | Share granted |   |
| AHU-1, ordinary year | 1702 | 1339 | 35584.5 | 42325 | 6740.5 | 0.8407 |   |
| AHU-1, loan year (Jul 2026 to Jun 2027) | 813 | 893 | 20672 | 42325 | 21653 | 0.4884 |   |
| AHU-2, every year | 1450 | 157 | 23597 | 61810 | 38213 | 0.3818 |   |
| AHU-3, every year | 2120 | 1530 | 18084 | 18084 | 0 | 1 |   |
| kWh a year | Ordinary year | Loan year | Facilities proposal |   |   |   | Note |
| Night stop, AHU-1 | 35584.5 | 20672 | 42325 |   |   |   |   |
| Night stop, AHU-2 | 23597 | 23597 | 61810 |   |   |   |   |
| Night stop, AHU-3 | 18084 | 18084 | 18084 |   |   |   |   |
| Saved by night stops | 77265.5 | 62353 | 122219 |   |   |   | Facilities stated 122,219 |
| Less: E4 dew-point changeover | -4100 | -4100 | 0 |   |   |   | Less free cooling. Price list figure |
| Less: E5 summer reheat | -7900 | -7900 | 0 |   |   |   | Electric part only. Also uses 1,100 therms of gas a year |
| Less: two freezers | -1800 | -1800 | 0 |   |   |   | 900 kWh each |
| NET SAVING | 63465.5 | 48553 | 122219 |   |   |   |   |
| District target | 85000 | 85000 | 85000 |   |   |   | From July 2026, against 2025 use |
| Share of target met | 0.7467 | 0.5712 | 1.4379 |   |   |   |   |
| Short of target | 21534.5 | 36447 |   |   |   |   |   |
| Sensitivity (kWh a year) |   |   |   |   |   |   |   |
| Case | Ordinary year | Loan year |   |   |   |   | Meaning |
| Every night in the allowed months is a stop night | 82799 | 63774 |   |   |   |   | Upper bound: a year with no dry winds and no damp nights |
| Gallery stops November to May only | 44050 | 35604.5 |   |   |   |   | If visitors or staff find the Gallery too warm after summer nights |
| Each extra hour a night on AHU-3, all year | 1808.4 | 1808.4 |   |   |   |   | Not claimed. Worth a trial: the room hardly responds to the unit |
| • Facilities' arithmetic is right: 58,724 + 63,495 = 122,219 kWh. What changes is the number of hours in which the rooms can take it. |   |   |   |   |   |   |   |
| • The loan year is July 1, 2026 to June 30, 2027, the first year of the target. AHU-1 runs all night from September 14 to March 7: two weeks to settle before opening and one week to pack. |   |   |   |   |   |   |   |
| • Cooler winter setpoints (66 F and 64 F) save heating gas. No figure is on file, so none is claimed. |   |   |   |   |   |   |   |

**Sheet: North wall**

| Why mold grew in cabinets N-2 to N-4 |   |   |   |   |
|---|---|---|---|---|
| A. RH of room air where it touches the wall (live) |   |   |   |   |
| Room air at the survey, F / RH % | 69.8 | 48 | 49.2172 | F dew point |
| Room air if humidified to 50% at 70 F | 70 | 50 | 50.499 | F dew point |
| Spot (survey January 14, 2026, outdoor 50 F) | Surface, F | Surface RH at the survey, % | Surface RH if humidified to 50%, % |   |
| Behind N-1 | 57.4 | 74.1109 | 77.7271 |   |
| Behind N-2 | 56.8 | 75.7297 | 79.425 |   |
| Behind N-3 | 56.1 | 77.6686 | 81.4585 |   |
| Behind N-4 | 55.9 | 78.2328 | 82.0501 |   |
| Behind N-5 | 57 | 75.1857 | 78.8544 |   |
| Behind N-6 | 58.1 | 72.271 | 75.7975 |   |
| Behind N-4, at the floor | 54.6 | 82.0134 | 86.0153 |   |
| Open wall between N-3 and N-4 | 62.3 | 62.2506 | 65.2881 |   |
| East wall to Room 120 | 68.9 | 49.4995 | 51.9149 |   |
| South partition to Room 110 | 69.5 | 48.4941 | 50.8604 |   |
| B. November to April, hours with surface RH above the mold line (4,344 hours; estimated) |   |   |   |   |
| Case | Hours above 75% | Hours above 80% | Worst 7-day average, % |   |
| Behind N-4, as last winter | 333 | 3 | 78 |   |
| Behind N-4, room cooled to 64 F, cabinets NOT moved | 444 | 193 | 81 |   |
| Behind N-4, humidified to 50% at 70 F | 1085 | 532 | 81 |   |
| Open wall (cabinets moved), room cooled to 64 F | 0 | 0 | 70 |   |
| • The wall behind a cabinet is cut off from the room's warmth, so it runs about 6 F colder than the open wall beside it. Air at 48% in the aisle is at 76 to 82% against that surface. |   |   |   |   |
| • In two spells, December 21 to 25 and January 12 to 20, the surface behind N-4 stayed near 75 to 79% for days on end. The mold was found on January 23. |   |   |   |   |
| • The drain overflow of March 28, 2025 is not the cause. The survey found no water entry and dry concrete, ten months had passed, and the growth is at the cabinet backs where the wall is coldest. |   |   |   |   |
| • Order matters. Cooling the room before moving the cabinets would raise the damp hours. Move first, cool second. |   |   |   |   |
| • Part B uses a wall-temperature estimate (14-hour lag on outdoor air, fitted to logger L04 and scaled to the survey). It is good to about 1 F, or 3 points of RH. |   |   |   |   |

… (7 more sheets in the original file: Film freezer, Dry boxes, Loan cases, Purchases, Actions, Method and assumptions, Daily data)

## Collections\_Center\_Environmental\_Memorandum.docx

[Open the file](output/Collections_Center_Environmental_Memorandum.docx) · Word document, 382 KB

**MEMORANDUM**

Santa Ana River Parks and Heritage District, Conservation

**To** Christina Riley, Curator of History; Roy Jackson, Archivist; Benjamin Griffin, Curator of Natural History and Archaeology; Henry Cook, Facilities Operations Manager; Otis Martin, Building Controls

**Copy** Raymond Spencer, General Services Director

**From** Victoria Robinson, Head of Conservation

**Date** March 27, 2026

**Subject** How Rooms 101, 110, 112 and 115 are to be kept

#### 1. What we recommend

Last winter's paint losses in Room 110 followed dry, windy days, when our own equipment drew desert-dry air into the building. A \$3,650 change to the controls will prevent the worst of it. We do not need a humidifier. In summer the two AHU-2 rooms are damp because the boiler is off; a small hot-water supply will dry them.

- **Outside air.** AHU-1 and AHU-2 will take in extra outside air only when its dew point is between 38 and 50 F. *Dew point* measures the water in the air. It does not change when air is only warmed or cooled.

- **Rooms 110 and 112.** Cooler in winter (66 F and 64 F), 70 F the rest of the year, with summer reheat from July to September.

- **Gallery 101 and Room 115.** Temperatures stay as they are. Room 115 is our best room and should be left alone.

- **Night shutdown.** Yes for Room 115, every night. Yes for the Gallery, except during the loan. Yes for Rooms 110 and 112 from October to May, on nights when the outdoor air is suitable. No for Rooms 110 and 112 from June to September.

- **Energy.** The net saving is about 63,500 kWh in an ordinary year and 48,600 kWh in the loan year. The District's target is 85,000. We cannot reach it safely with these measures.

- **Objects.** Decaying film goes into freezers. Shale fossils and iron go into dry boxes. Six cabinets come off the north wall. The loan figures go into sealed cases with silica gel.

- **Cost.** \$29,563 of the \$30,000 in Account 7140.

| **Needed from**    | **What**                                                                                                                            | **By**                                |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Raymond Spencer    | An exemption from Energy Policy 6-12 to run hot water to AHU-2 from July 1 to September 30. This memorandum is the written request. | April 10. After May 6 we miss July 1. |
| Otis Martin        | Load the program from the workbook. Four points need checking first (workbook, sheet Commissioning).                                | April 10 to check; April 13 to load   |
| Henry Cook         | Agree the shutdown hours in section 5. Place the orders in section 8 with Conservation.                                             | March 30                              |
| The three curators | Prepare the objects in section 6. Roy Jackson: empty cabinets N-1 to N-6.                                                           | April 17                              |

#### 2. What the past year shows, and why

**One logger was wrong.** On July 14, 2025 the sensor in the Room 112 logger (L03) was replaced with an untested spare. Since then it has read 8 points of relative humidity (RH) too low. Two other loggers on the same air show this, and so does the thermal contractor's certified instrument: 48% on January 14, when L03 read 39%. All Room 112 figures here are corrected. The logger behind cabinet N-3 (L04) is not faulty. It reads differently because the wall is cold. It stays.

| **RH, %**                | **Winter average (Dec to Feb)** | **Summer average (Jul to Sep)** | **Lowest** | **Highest** | **Main cause**                                 |
|--------------------------|---------------------------------|---------------------------------|------------|-------------|------------------------------------------------|
| 101 Gallery              | 34                              | 60                              | 11         | 69          | Outside air in dry winds; no reheat in summer  |
| 110 Mixed Storage        | 35                              | 58                              | 12         | 74          | The same. The peak came in the August shutdown |
| 112 Archives (corrected) | 36                              | 59                              | 13         | 74          | Same air supply as Room 110                    |
| 112, behind cabinet N-3  | 48                              | 56                              | 14         | 74          | Cold, uninsulated north wall                   |
| 115 Paleontology         | 48                              | 52                              | 44         | 56          | Steady: cork lining, no outside air            |

**Dry winds.** When it is below 70 F outdoors, AHU-1 and AHU-2 open their dampers for free cooling without checking how dry the air is. In nine of the year's ten dry-wind spells Room 110 fell to between 12 and 18% RH. The wagon lost paint after the November spell and the niche after the January one. In the tenth, December 11 to 13, the AHU-2 damper happened to be broken and nearly shut. The wind was just as dry, but Room 110 fell only to 25%, and the walk-through on December 15 found no new losses. In the Gallery, where the damper was working, RH fell to 12% and the crack in the flume model grew.

(picture: Line chart of Room 110 relative humidity for the year, recorded and calculated under the new program)

**Figure 1. Room 110, relative humidity.** The green band is 35 to 60%. The green line is a calculation, checked against last year's record (typical error about 1 point).

**Damp summers.** A cooling coil dries air only if the air can be warmed again afterwards. From May to October the boiler is locked out, so it cannot. When the boiler was lit for inspection from August 18 to 29, Rooms 110 and 112 settled at 51 to 52% within a day, in humid weather, and the wardrobe drawers came free.

**Mold in Room 112.** The wall behind the cabinets was 55 to 58 F in January. Room air at 48% becomes 72 to 82% RH against a surface that cold, and from January 12 to 20 it stayed near the top of that range. The mold was found on January 23. The drain overflow of March 2025 is not the likely cause: the survey found no water entry and dry concrete.

#### 3. Recommended conditions

[TABLE]

Setpoints change by 1 F a week. Our working limits for Rooms 110 and 112 are **35 to 60% RH**; the alarms sound at 30 and 62%, to leave room for brief swings. Last year Room 110 was inside them for 70% of the time. We expect 94%. The rest is dry wind, when it may still fall to the mid-20s for a day or two instead of the low teens. These forecasts assume weather like last year's.

#### 4. Answers to the curators

**Christina Riley: 70 F and 50% RH, plus or minus 5, every hour in Rooms 110 and 101; a humidifier on AHU-2; no overnight shutdown.** Not granted as asked, but the cause of the losses is dealt with. Room 110 should be between 45 and 55% for about 55% of the year, against 27% now. The humidifier costs \$38,500, more than the whole account. It would not reach the Gallery, which is on AHU-1. It would also add moisture to Room 112, where the north wall is already too damp. At 30 lb an hour it is too small: last winter, 50% would have needed about 73 lb an hour on average, and over 330 in a dry wind. The Lender's 50% applies inside the cases, not to the room (section 7). The Gallery will not be shut down at night during the loan, nor Room 110 from June to September. At other times we do recommend it on suitable nights: in the February trial Room 110 moved only about 3 points a day and nothing was harmed. The wagon, wardrobe and niche stay where they are. If they lose paint again next winter, we will look at this again in April 2027.

**Roy Jackson: 60 F and 35% RH all year, with a desiccant unit.** Not granted for the room. The film gets something better: a freezer at -4 F. Colder is not always better. The coil cannot dry air below a dew point of about 51 F, and air that moist is at 72% RH in a 60 F room. The desiccant unit costs \$41,200. At its rated best it would give 39%, not 35%. It would also leave Room 112 10 F cooler than Room 110, and they can be held only 8 F apart. Humidity *is* a trouble in Room 112: the true winter average was 36%, not the twenties, and the summer was slightly damper than Room 110. Same-day scanning of frozen film has to end (section 6).

**Benjamin Griffin: 30% RH in Room 115, with a portable dehumidifier.** Not granted for the room; granted inside sealed boxes. The shale and iron do need to be dry. The mammoth tusk is ivory, not stone, and 30% could split it. The molars, bird skins, plant sheets and insect drawers are also at risk. Nothing else has given trouble *because* the room stays near 49%. The portable unit reaches only 45% in any case. Sixteen dry boxes cost \$928.

#### 5. Answers to the Facilities proposal

| **Proposal**                                  | **Answer**                                                                | **Reason**                                                                                                                                                                        |
|-----------------------------------------------|---------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. All units off, 7 pm to 5 am, every night  | **In part.** See table below                                              | AHU-1 and AHU-2 have leaky dampers, so a stopped unit lets outside air in. They may stop only when the outdoor dew point is suitable: 38 to 50 F for AHU-2, 38 to 65 F for AHU-1. |
| 2\. One band, 66 to 76 F                      | **No,** except 66 F as the winter setting in Room 110                     | A swing from 66 to 76 F takes the same air from 50% RH to 36%. Film and paper age about 1.5 times as fast at 76 F as at 70 F.                                                     |
| 3\. Leave the outside-air changeover as it is | **No**                                                                    | It is what dried the rooms. It keeps its 70 F limit and gains the dew-point limits. About 60% of the free-cooling hours remain.                                                   |
| 4\. Boiler off, May to October                | **Yes for May, June and October. Exemption needed for July to September** | The August boiler run shows that reheat works. It uses 7,900 kWh and 1,100 therms of gas a year.                                                                                  |

**The trials.** The reported averages are copied correctly, but they hide the nights. In August Rooms 110 and 112 rose about 9 points each night, to peaks of 74%. The 57% reported for Room 112 was really 65%. Staff smelled must, and the wardrobe drawers stuck. In February the rooms were unharmed, but no dry wind or wet spell came in those 12 days, so the trial does not cover them. The Gallery did not get damper in August, so we accept summer shutdown there. In February it fell to 63 F, below the Lender's 66 F.

(picture: Two charts: average summer day in Room 110 under three ways of running, and calculated humidity in Case 5 during the loan)

**Figure 2.** Left: shutdown made Room 110 damper at night; the boiler kept it dry. Right: gel alone will not hold a loan case above 45%; gel with new seals will.

| **kWh a year**             | **Facilities proposal** | **Ordinary year**          | **Loan year (Jul 2026 to Jun 2027)** |
|----------------------------|-------------------------|----------------------------|--------------------------------------|
| AHU-1, Gallery             | 42,325                  | 35,600                     | 20,700 (no shutdown Sep 14 to Mar 7) |
| AHU-2, Rooms 110 and 112   | 61,810                  | 23,600 (October to May)    | 23,600                               |
| AHU-3, Room 115            | 18,084                  | 18,100 (every night)       | 18,100                               |
| Saved by shutdown          | 122,219                 | 77,300                     | 62,400                               |
| Used by the other measures | not counted             | 13,800                     | 13,800                               |
| **Net saving**             |                         | **63,500 (75% of target)** | **48,600 (57% of target)**           |

Facilities' arithmetic is correct. The difference is the hours the rooms can stand. The 13,800 kWh is for the new changeover (4,100), summer reheat (7,900) and two freezers (1,800). The shortfall is 21,500 kWh in an ordinary year and 36,400 in the loan year. A longer nightly stop for AHU-3 is the best place to look for more: each extra hour is worth about 1,800 kWh a year, and Room 115 hardly notices. We suggest a trial.

#### 6. Objects the rooms will not protect

| **Objects**                                                                                                                   | **What is done**                                                                                                                                                                                                                                                                                | **Who, by when**                       |
|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| **Decaying film,** Room 112: C-01, C-02, C-03, C-07, D-01, D-02 and the untested Hollis cartons D-04. 93 housings, 18.5 cu ft | Double-bag and freeze at -4 F in two freezers in Room 120. Worst first: C-07, D-01, D-04. Check edge markings; if any film is nitrate, stop. Do not freeze the glass plates. **To use a frozen item: ask the day before. It warms in its sealed bag for 24 hours (cartons 48) before opening.** | Roy Jackson, May 15                    |
| **Cabinets N-1 to N-6,** Room 112                                                                                             | Empty, inspect, clean. A rigger moves them to the east or south side of the room. Moldy items stay bagged until dried and vacuumed. This must come before Room 112 is cooled: cooling first would make the wall damper.                                                                         | Roy Jackson and Jesse Peters, April 24 |
| **Shale fossils** S-01 to S-06 and **iron** T-01 to T-04, Room 115. 16 boxes                                                  | Brush off powder, copy labels, replace burned boxes. Seal in boxes with dry gel: below 30% RH for shale (the rib, S-06, at about 30%), below 15% for iron. Check strips monthly.                                                                                                                | Benjamin Griffin, April 17             |
| **Wagon, niche, wardrobe,** Room 110                                                                                          | Stay in place. Keep the tissue facing on the niche. Inspect and photograph on the morning after every dry wind.                                                                                                                                                                                 | Christina Riley, ongoing               |
| **Flume model,** Gallery G-06                                                                                                 | Move to Room 110, which will be steadier. It cracked in November and again in December.                                                                                                                                                                                                         | Christina Riley, October 1             |

#### 7. The Fields and Saints loan

The Lender's limits (45 to 55% RH, 66 to 74 F, no more than 5% RH and 4 F of change in 24 hours) apply **to the air inside the case**. So the Gallery does not have to be at 50%, and it will not be.

- **Humidity.** Cases 4 and 5 now leak 0.95 and 1.35 air changes a day. Filled with gel but not resealed, they would end the loan at about 45% and 42%. With new seals (0.3 a day) and full trays (8 kg and 10 kg of gel, conditioned to 52%), they should end at about 49%, changing by less than 0.1% a day.

- **Temperature.** AHU-1 runs all night from September 14 to March 7. Run that way last winter, the Gallery stayed between 69.8 and 72.6 F and moved no more than 2.5 F in 24 hours.

- **Proof.** Seals fitted and gas test repeated by May 15. Gel ordered May 18. Four-week trial without objects, June 8 to July 5. Statement to the Lender by August 14; the limit is August 28. The agreement should not be countersigned until the retest has passed.

- **Still to arrange.** An hourly logger inside each case, which the Lender requires and for which we hold no price. An air gap between gel tray and case: the test sheet describes a closed plinth, and without a gap the gel cannot work. A light check (150 lux). A list of case materials. New places for whatever is now in Cases 4 and 5.

#### 8. Account 7140: what to buy and what must wait

| **Buy now (all committed by June 30)**                                       | **Cost**     |
|------------------------------------------------------------------------------|--------------|
| E4 Dew-point changeover and outdoor sensor                                   | \$3,650      |
| E5 Summer hot water to AHU-2 (only once the exemption is granted)            | \$6,900      |
| E6 Two freezers, and E7 packaging for 93 housings (\$6,960 + \$837)          | \$7,797      |
| E8 New seals for Cases 4 and 5, and E9 18 kg of silica gel (\$3,800 + \$648) | \$4,448      |
| E10 Sixteen dry boxes                                                        | \$928        |
| E11 Move six cabinets                                                        | \$5,200      |
| E13 Logger check and new sensor heads                                        | \$640        |
| **Total. Left from \$30,000: \$437, held for the case loggers**              | **\$29,563** |

**Must wait:** a third freezer with packaging (about \$3,800), which has first call on the \$12,000 request if the Board approves it in June; summer hot water for the Gallery, not yet priced; and wall insulation (E12, \$27,400), which we should not need once the cabinets move. **Not recommended:** the humidifier (E1), the desiccant unit (E2) and the portable dehumidifier (E3). **If the exemption is refused,** use the \$6,900 for the third freezer and the case loggers. Rooms 110 and 112 would then average 56 to 62% from July to September, and AHU-2 would still run all night.

#### 9. What is not settled

- **Wagon and niche.** One dry spell at 25% without loss is good evidence, but it is only one.

- **Summer shutdown of the Gallery** rests on 12 nights in August. If it causes trouble, we lose about 19,400 kWh.

- **Room sensors.** The papers do not show a live humidity sensor in each room. Otis Martin is asked to confirm. The alarms need one.

- **April 13.** The outdoor sensor takes three weeks to arrive. Until about April 24 the dampers stay at minimum and only AHU-3 stops at night.

- **Assumed:** price-list energy figures hold; film marked "safety base" is not nitrate; mold risk starts at 75% RH on a surface. The workbook gives the full list.

#### 10. Key dates

| **2026**     | **What happens**                                                                                                    | **Who**                    |
|--------------|---------------------------------------------------------------------------------------------------------------------|----------------------------|
| March 30     | Orders placed, except E5 (waits for the exemption) and gel (waits for the seal retest)                              | Jesse Peters, Henry Cook   |
| April 13     | New program loaded; night stop starts on AHU-3                                                                      | Otis Martin                |
| April 24     | Dew-point sensor working: free cooling limits and night stops start on AHU-1 and AHU-2. Cabinets off the north wall | Otis Martin, Roy Jackson   |
| May 15       | Film frozen. Case seals fitted and retested                                                                         | Roy Jackson, Jesse Peters  |
| July 1       | Summer hot water on; off again September 30                                                                         | Henry Cook, Otis Martin    |
| August 14    | Climate statement sent to the Lender                                                                                | Ashley Silva, Jesse Peters |
| September 14 | Gallery night stop ends until March 8, 2027                                                                         | Otis Martin                |
| October 1    | Fields and Saints opens. Flume model already in Room 110                                                            | Christina Riley            |
| November 1   | Rooms 110 and 112 begin to cool, 1 F a week                                                                         | Otis Martin                |
| April 2027   | Winter reviewed: objects, humidity and energy against this plan                                                     | Victoria Robinson          |

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Victoria Robinson, Head of Conservation

**OPERATING SHEET: Collections Center**

Post in the plant room and in Rooms 110, 112 and 115. In force from April 13, 2026. Until the outdoor dew-point sensor is working (about April 24), only AHU-3 stops at night and both outside-air dampers stay at minimum. Full settings are in the workbook.

[TABLE]

\* Only after Jesse Peters confirms that the cabinets are off the north wall. Otherwise 70 F. Extra outside air: **only below 70 F and only with outdoor dew point 38 to 50 F.** Coil at 51 F and hot water on, July 1 to September 30.

| **If this happens**                                         | **Who acts**    | **What to do**                                                                                                                               |
|-------------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **Dry wind** (outdoor dew point below 38 F)                 | Otis Martin     | Same day: check both outside-air dampers are at minimum (AHU-1 15%, AHU-2 5%). Close by hand if not. Keep AHU-1 and AHU-2 running all night. |
|                                                             | Christina Riley | Keep Room 110 doors shut. Next morning: inspect wagon, niche and wardrobe. Photograph any loss and call Jesse Peters.                        |
| **Room 110 or 112 below 30%** for 2 hours                   | Otis Martin     | Check the AHU-2 damper. Do not bring in a humidifier.                                                                                        |
| **Room 110 or 112 above 62%** for 4 hours                   | Otis Martin     | Cancel the night stop. July to September: check coil at 51 F, boiler and pump. Tell Jesse Peters the same day.                               |
| **Room 115 outside 43 to 58%** for 4 hours                  | Otis Martin     | Cancel the AHU-3 night stop. Tell Benjamin Griffin.                                                                                          |
| **Gallery above 70% RH** for 4 hours                        | Otis Martin     | Check that AHU-1 is running to schedule and its damper is at 15%.                                                                            |
| **Gallery outside 67 to 73 F** during the loan              | Otis Martin     | Restore the same day. Tell Ashley Silva within the hour.                                                                                     |
| **Loan case below 46% or above 54%,** or outside 66 to 74 F | Ashley Silva    | Call Jesse Peters. Do not open the case. If a Lender limit is passed (45 to 55%, 66 to 74 F), report to the Lender within one working day.   |
| **Freezer alarm**                                           | Roy Jackson     | Keep the door shut and the film inside. Call Facilities, then Jesse Peters.                                                                  |
| **Musty smell, damp box, or powder**                        | Anyone          | Do not wipe. Close the box. Call Jesse Peters.                                                                                               |

**Storage staff:** put nothing against the north wall of Room 112. Keep doors closed. No portable humidifiers or dehumidifiers. **Monthly:** Ashley Silva downloads all loggers; Benjamin Griffin reads the dry-box strips.

**Telephone** (please fill in): Otis Martin \_\_\_\_\_\_\_\_\_\_ Jesse Peters \_\_\_\_\_\_\_\_\_\_ Ashley Silva \_\_\_\_\_\_\_\_\_\_ Night \_\_\_\_\_\_\_\_\_\_
