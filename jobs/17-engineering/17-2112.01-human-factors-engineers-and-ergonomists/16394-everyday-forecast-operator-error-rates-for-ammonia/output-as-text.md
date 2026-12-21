# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Echeconnee\_26-014\_human\_error\_forecast.xlsx

[Open the file](output/Echeconnee_26-014_human_error_forecast.xlsx) · Excel workbook, 67 KB

**Sheet: Summary**

| Echeconnee Cold Storage: human error forecast for the LOPA, 02/19/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Job 26-014. SPAR-H per method card HF-03 rev 2. Point values. All numbers are live: change a rating on an event sheet and this page follows. |   |   |   |   |   |   |   |   |   |
| The three scenarios |   |   |   |   |   |   |   |   |   |
| Scenario | Demands a year | TODAY |   |   | AFTER APPROVED CHANGES |   |   | What drives it today | What the changes do, and what is left |
|   |   | Probability per demand | Events per year | About | Probability per demand | Events per year | About |   |   |
| S1. Ammonia release at the oil pot drain<br>(HFE-01 and HFE-02) | 88 | 0.0016 | 0.1408 | 1 in 7.1 years | 0.0001 | 0.0126 | 1 in 79 years | Inlet and vent valves look alike, side by side, with no readable tag on the inlet at any pot. SOP-07 never says what "pumped down" means. Same person, same pot, so the first error carries into the second. | The tags give nearly all of the drop. SOP-07 Rev 5 moves the number little, because same person at the same pot sets a floor. It is still worth having. |
| S2. Ammonia release when an evaporator line is opened<br>(HFE-03, HFE-04 and HFE-05) | 18 | 0.0013 | 0.0231 | 1 in 43 years | 0 | 0.0003 | 1 in 3500 years | Tags missing or unreadable on 9 of 16 valve groups, SOP in AU numbers while everything else is in EV, four valves in order. Permit check signed at the desk on 6 of the last 10. | Tags and EV numbers fix most of HFE-03. How the permit is signed is not approved, so HFE-04 stays weak. Read with point 1 below. |
| S3. LTR-1 fills to the high-high cutout<br>(HFE-06 staffed, HFE-07 on-call) | 14 | 0.4665 | 6.5306 | 6.5 a year | 0.3841 | 5.378 | 5.4 a year | On-call technician is 30 to 45 minutes away, cutout comes in 25, and HV-118 is a hand valve. That is 5 of the 14 alarms, all failed. On shift, HV-118 is the last line of a long SOP entry. | The new SOP-21 page cuts on-shift failures to about a quarter. It does nothing for the on-call alarms, and those are now nearly all that is left. |
| Can the team credit the LTR-1 alarm response? |   |   |   |   |   |   |   |   |   |
| Today | NO |   | Fails 0.47 of the time over all demands. Needs 0.1 or lower. |   |   |   |   | Carry the operator response at 1.0 in the LOPA (no credit). No partial credit for staffed hours either: the rule looks at all demands together. Even a perfect on-shift response leaves the on-call alarms, 5 of 14. Closing HV-118 from off site is what would change this, and the motor operator is not … |   |
| After approved changes | NO |   | Fails 0.38 of the time over all demands. Needs 0.1 or lower. |   |   |   |   |   |   |
| The seven events |   |   |   |   |   |   |   |   |   |
| Event | Demands a year | TODAY |   |   | AFTER APPROVED CHANGES |   |   | Factors above nominal, today (live) | Factors above nominal, after (live) |
|   |   | Stand-alone HEP | Dependence | HEP used | Stand-alone HEP | Dependence | HEP used |   |   |
| HFE-01 oil inlet valve not closed | 88 | 0.01 | None | 0.01 | 0.001 | None | 0.001 | Ergonomics and HMI x10 | None |
| HFE-02 drain opened, pump-down not confirmed | 88 | 0.02 | Moderate | 0.16 | 0.001 | Moderate | 0.1437 | Procedures x20 | None |
| HFE-03 unit not isolated | 18 | 0.091 | None | 0.091 | 0.002 | None | 0.002 | Complexity x2; Procedures x5; Ergonomics and HMI x10 | Complexity x2 |
| HFE-04 permit check does not catch it | 18 | 0.05 | Low | 0.0975 | 0.005 | Low | 0.0548 | Ergonomics and HMI x10; Work processes x5 | Work processes x5 |
| HFE-05 line opened, zero pressure not confirmed | 18 | 0.002 | Moderate | 0.1446 | 0.002 | Moderate | 0.1446 | Stress and stressors x2 | Stress and stressors x2 |
| HFE-06 LTR-1 feed not stopped, staffed | 9 | 0.1701 | None | 0.1701 | 0.042 | None | 0.042 | Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Procedures (diagnosis) x5; Stress and stressors (action) x2 | Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Stress and stressors (action) x2 |
| HFE-07 LTR-1 feed not stopped, on-call | 5 | 1 | None | 1 | 1 | None | 1 | Available time (diagnosis) HEP 1.0; Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Procedures (diagnosis) x5; Available time (action) HEP 1.0; Stress and stressors (action) x2 | Available time (diagnosis) HEP 1.0; Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Available time (action) HEP 1.0; Stress and stressors (action) x2 |
| Read these before using the numbers |   |   |   |   |   |   |   |   |   |
| 1. S2 may be too low. The card rates a skipped permit check as a x5 factor. The door log shows no visit by the lead on 6 of the last 10 permits. If an unmade check catches nothing, S2 is 0.15 a year today and 3.2E-03 after, about 6 and 11 times the figures above. Run S2 both ways. See Checks, … |   |   |   |   |   |   |   |   |   |
| 2. None of the changes will be in place on 02/19. Tags are due 03/13, SOP-07 and SOP-12 on 03/27, SOP-21 on 04/10. The "after" columns are a full year with all of them working, and need a re-rate once seen in use (house rule 3). |   |   |   |   |   |   |   |   |   |
| 3. The rest agrees with 2025: 1 inlet left open against about 1 forecast, 2 bad isolations against 1.6, and 6 failed LTR-1 responses in 14 against 6.5. No release was logged at either job. |   |   |   |   |   |   |   |   |   |
| 4. S3 counts failed responses. In 2025 five of the six went on to the cutout. Once the level fell by itself. The high-high cutout is left out, as asked. |   |   |   |   |   |   |   |   |   |
| The text columns in the scenario table, and points 2 to 4, were written for the ratings as issued and do not change. Everything else does. |   |   |   |   |   |   |   |   |   |

**Sheet: HFE-01**

| HFE-01: oil inlet valve not closed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Does not close the oil inlet valve on the pot being drained (left open, or the wrong valve closed). |   |   |   |   |   |
| Who and where | Technician. SOP-07 step 4. First event in S1. |   |   |   |   |   |
| Task type | Action only. He knows the step and what it is for. All of them described step 4 the same way. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.01 |   | Ergonomics and HMI x10 | 0.001 |   | None |
| Dependence | None |   |   | None |   |   |
| HEP used in the scenario | 0.01 |   |   | 0.001 |   |   |
| S1 releases per year | 0.1408 |   |   | 0.0126 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | Self-paced, no clock, so nominal by house rule 1. Job watched took 68 minutes, "never hurried". \[Notes, Oil drain\] | Nominal time | 1 | No approved change touches this. |
| Stress and stressors | Nominal | 1 | Warm, lit, hearing protection on, normal for them. \[Notes, Oil drain\] | Nominal | 1 | No approved change touches this. |
| Complexity | Nominal | 1 | One valve to close, one step. The look-alike vent valve is counted under ergonomics, not twice. \[SOP-07 step 4\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | All four technicians are trained, SOPs current, 26 months to 11 years at the plant. Any of the four may do the job, so not rated high on the strength of the longest serving. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Procedures | Nominal | 1 | Step 4 says which valve and where it sits. No problem to any of them. \[SOP-07 step 4; Notes, Oil drain\] | Nominal | 1 | SOP-07 Rev 5 changes step 6, not step 4. |
| Ergonomics and HMI | Poor | 10 | Inlet and vent are side by side, same size, handwheel and paint. OP-1 both tags gone, OP-2 inlet tag painted over, OP-3 corroded past reading. Not "missing", because the pipe can be traced to the vessel, as the technician did. \[Notes, Oil drain\] | Nominal | 1 | Engraved tags on inlet, vent and drain at all three pots, by 03/13. The valves still look alike and sit side by side, so check on the re-rate. \[Contreras email, item 1\] |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | Both had the SOP open and ticked steps. Second person in place. Log always shows two. \[Notes, Oil drain\] | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 10 |   |   | 1 |   |   |
| Multipliers above 1 | 1 |   | Three or more: the adjusted formula is used (card section 4) | 0 |   |   |
| Action HEP | 0.01 |   |   | 0.001 |   |   |
| Dependence |   |   |   |   |   |   |
| None. First event in the scenario. |   |   |   |   |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| 1 known case in 88 drains: WO 25-184, May 20, inlet found open and vent closed. Forecast is about 1 a year. They agree. |   |   |   |   |   |   |

**Sheet: HFE-02**

| HFE-02: drain opened without confirming pump-down |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Opens the drain without confirming the pot is pumped down. |   |   |   |   |   |
| Who and where | Same technician. SOP-07 step 6. At least 30 minutes after step 4, at the same pot. |   |   |   |   |   |
| Task type | Action only. Confirming pump-down is a known step in a known sequence. What is missing is the acceptance value, and that is rated under procedures. The Checks sheet shows the answer if the room calls it a diagnosis. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.02 |   | Procedures x20 | 0.001 |   | None |
| Dependence | Moderate |   |   | Moderate |   |   |
| HEP used in the scenario | 0.16 |   |   | 0.1437 |   |   |
| S1 releases per year | 0.1408 |   |   | 0.0126 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | Self-paced, no clock, so nominal by house rule 1. A drain gets skipped rather than squeezed in. \[Notes, Oil drain\] | Nominal time | 1 | No approved change touches this. |
| Stress and stressors | Nominal | 1 | Warm, lit, PPE and hearing protection normal for them. \[Notes, Oil drain\] | Nominal | 1 | No approved change touches this. |
| Complexity | Nominal | 1 | One pot, one gauge, one condition to confirm. Not knowing the value is counted under procedures. \[SOP-07 step 6\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | All four technicians are trained, SOPs current, 26 months to 11 years at the plant. Any of the four may do the job, so not rated high on the strength of the longest serving. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Procedures | Incomplete | 20 | Step 6 says "when it is pumped down" and gives no pressure, frost check or hold. Four people gave four tests: frost gone, half an hour, gauge "down near suction", "when T1 says". On May 20 the pump-down was started over at 30 minutes and the job was logged at 56, which leaves 26 at most for the … | Nominal | 1 | SOP-07 Rev 5 gives the values: frost free, 30 minutes since the inlet closed, vent closed and no more than 5 psi rise in 10 minutes, with a sign-off line. By 03/27. \[Contreras email, item 2\] |
| Ergonomics and HMI | Nominal | 1 | Pot gauges new in 2024, 4 inch dial, readable from the valve, all three right against the test gauge. \[Notes, Oil drain\] | Nominal | 1 | Already nominal. New tags do not act on this step. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | No sign that the wait is skipped. The differing tests come from the SOP, rated above. \[Notes, Oil drain\] | Nominal | 1 | Sign-off line is new. No credit until it has been seen working (house rule 3). |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 20 |   |   | 1 |   |   |
| Multipliers above 1 | 1 |   | Three or more: the adjusted formula is used (card section 4) | 0 |   |   |
| Action HEP | 0.02 |   |   | 0.001 |   |   |
| Dependence |   |   |   |   |   |   |
| Item | Today |   | Evidence | After |   | Basis |
| Crew | Same |   | Same technician. \[Event list\] | Same |   | No approved change alters this. |
| Time | Not close |   | At least 30 minutes after step 4. \[Event list; SOP-07 step 5\] | Not close |   | No approved change alters this. |
| Location | Same |   | Same pot. \[Event list\] | Same |   | No approved change alters this. |
| Cues | Additional |   | Pot gauge and frost are there to be seen. \[Event list\] | Additional |   | No approved change alters this. |
| Place in sequence | 2 |   | Second event in S1 | 2 |   | No approved change alters this. |
| Level from the table | Moderate |   | Card section 5 | Moderate |   |   |
| Minimum for its place | Zero |   | Third: at least moderate. Fourth or later: at least high. | Zero |   |   |
| Set by hand (optional) |   |   | Leave blank to use the table. Pick a level here to overrule it. |   |   |   |
| Level used | Moderate |   |   | Moderate |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| No confirmed case, and no release in 88 drains. Forecast for the pair is about 0.14 a year, so none in one year is what you would expect. It proves little. |   |   |   |   |   |   |

**Sheet: HFE-03**

| HFE-03: unit not isolated |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Does not isolate the unit being worked on (wrong unit, or a valve in the group left open). |   |   |   |   |   |
| Who and where | Technician. SOP-12 steps 4 to 8, in the penthouse. First event in S2. |   |   |   |   |   |
| Task type | Action only. Known steps, done in a set order. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.091 |   | Complexity x2; Procedures x5; Ergonomics and HMI x10 | 0.002 |   | Complexity x2 |
| Dependence | None |   |   | None |   |   |
| HEP used in the scenario | 0.091 |   |   | 0.002 |   |   |
| S2 releases per year | 0.0231 |   |   | 0.0003 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | Self-paced, no clock, so nominal by house rule 1. Warehouse gives them the aisle for the day. \[Notes, Pump-out\] | Nominal time | 1 | No approved change touches this. |
| Stress and stressors | Nominal | 1 | Penthouse is heated, dry, enough light. \[Notes, Pump-out\] | Nominal | 1 | No approved change touches this. |
| Complexity | Moderately complex | 2 | Four valves in a set order with an hour of fan time after the first, then a lock on each. Two levels: panel downstairs, valves upstairs. \[SOP-12 steps 3 to 9; Notes, Pump-out\] | Moderately complex | 2 | Steps stay the same in Rev 4, so this stays. \[Contreras email, item 3\] |
| Experience and training | Nominal | 1 | All four technicians are trained, SOPs current, 26 months to 11 years at the plant. Any of the four may do the job, so not rated high on the strength of the longest serving. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Procedures | Available, but poor | 5 | SOP uses AU numbers. Panel, tags and permit use EV numbers, and 12 of the 16 differ. The table is on the last page, so they flip back and forth every time. All the information is there, so "poor", not "incomplete". \[SOP-12 and Attachment A; Notes, Pump-out\] | Nominal | 1 | SOP-12 Rev 4 uses EV numbers throughout and Attachment A goes. By 03/27. \[Contreras email, item 3\] |
| Ergonomics and HMI | Poor | 10 | Four look-alike bays. 9 of 16 valve groups have tags missing or unreadable, and 11 of the 18 line openings in 2025 were on those nine. They trace the line to the roof penetration instead. \[Notes, tag survey; Log S1 S2\] | Nominal | 1 | Engraved tags on all 16 groups, matching SOP and panel, by 03/13. \[Contreras email, item 1\] |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | The skipped permit check is rated on HFE-04, the event it affects. \[Card section 3\] | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 100 |   |   | 2 |   |   |
| Multipliers above 1 | 3 |   | Three or more: the adjusted formula is used (card section 4) | 1 |   |   |
| Action HEP | 0.091 |   |   | 0.002 |   |   |
| Dependence |   |   |   |   |   |   |
| None. First event in the scenario. |   |   |   |   |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| At least 2 in 18: WO 25-188 (hot gas valve closed on EV-3 instead of EV-2) and WO 25-263 (suction stop not fully closed). Forecast is 1.6 a year. They agree, but these are only the ones the permit check caught. |   |   |   |   |   |   |

**Sheet: HFE-04**

| HFE-04: permit check does not catch it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Line opening permit check does not catch the bad isolation. |   |   |   |   |   |
| Who and where | Shift lead. SOP-12 step 10. 20 to 60 minutes after isolation. |   |   |   |   |   |
| Task type | Action only. Known check against a form that names each valve. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.05 |   | Ergonomics and HMI x10; Work processes x5 | 0.005 |   | Work processes x5 |
| Dependence | Low |   |   | Low |   |   |
| HEP used in the scenario | 0.0975 |   |   | 0.0548 |   |   |
| S2 releases per year | 0.0231 |   |   | 0.0003 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | Self-paced, no clock, so nominal by house rule 1. Busy days are the reason checks are missed, and that is rated under work processes. \[Notes, Pump-out\] | Nominal time | 1 | No approved change touches this. |
| Stress and stressors | Nominal | 1 | Heated, dry, lit penthouse. \[Notes, Pump-out\] | Nominal | 1 | No approved change touches this. |
| Complexity | Nominal | 1 | The check is simple when it is done. \[Notes, Pump-out\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | Shift lead has 9 years, 5 as lead, RETA CIRO. No evidence of proven better performance on this check. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Procedures | Nominal | 1 | Permit form is clear, uses EV numbers and asks for each valve by name. \[Attachment B; Notes, Pump-out\] | Nominal | 1 | No approved change touches this. |
| Ergonomics and HMI | Poor | 10 | Same tag problem as everyone else: 9 of 16 groups missing or unreadable, so he traces lines. \[Notes, Pump-out and tag survey\] | Nominal | 1 | Engraved tags on all 16 groups by 03/13. \[Contreras email, item 1\] |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Poor | 5 | On 6 of the last 10 permits the penthouse door log shows no visit by the lead. Block 3 was signed at the desk from what the technician reported. \[Notes, Pump-out\] | Poor | 5 | Not approved this round. How the permit is signed goes to next quarter, so this stays poor. \[Contreras email\] |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 50 |   |   | 5 |   |   |
| Multipliers above 1 | 2 |   | Three or more: the adjusted formula is used (card section 4) | 1 |   |   |
| Action HEP | 0.05 |   |   | 0.005 |   |   |
| Dependence |   |   |   |   |   |   |
| Item | Today |   | Evidence | After |   | Basis |
| Crew | Different |   | Shift lead, not the technician. \[Event list\] | Different |   | No approved change alters this. |
| Time | Not close |   | 20 to 60 minutes after isolation, usually about half an hour after the locks go on. \[Event list; Notes\] | Not close |   | No approved change alters this. |
| Location | Same |   | Same valves, when he goes up. Does not change the level for a different person. | Same |   | No approved change alters this. |
| Cues | None added |   | Nothing new to see at the valves. Does not change the level for a different person. | None added |   | No approved change alters this. |
| Place in sequence | 2 |   | Second event in S2 | 2 |   | No approved change alters this. |
| Level from the table | Low |   | Card section 5 | Low |   |   |
| Minimum for its place | Zero |   | Third: at least moderate. Fourth or later: at least high. | Zero |   |   |
| Set by hand (optional) |   |   | Leave blank to use the table. Pick a level here to overrule it. |   |   |   |
| Level used | Low |   |   | Low |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| FAR APART. The method gives about 1 miss in 10. The door log says the check was not made at all on 6 permits in 10. The two bad isolations we know about were caught, but an uncaught one would not be in the log. See Checks, section 2. |   |   |   |   |   |   |

**Sheet: HFE-05**

| HFE-05: line opened without confirming zero pressure |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Opens the line without confirming zero pressure at the unit. |   |   |   |   |   |
| Who and where | Technician from HFE-03. SOP-12 step 12, at the unit in the freezer, one to two hours after isolation. |   |   |   |   |   |
| Task type | Action only. Known step with a stated value and hold time. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.002 |   | Stress and stressors x2 | 0.002 |   | Stress and stressors x2 |
| Dependence | Moderate |   |   | Moderate |   |   |
| HEP used in the scenario | 0.1446 |   |   | 0.1446 |   |   |
| S2 releases per year | 0.0231 |   |   | 0.0003 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | Self-paced, no clock, so nominal by house rule 1. The wish to get out of the cold is rated under stress. \[Notes, Pump-out\] | Nominal time | 1 | No approved change touches this. |
| Stress and stressors | High | 2 | Freezer at -5 F, on a lift, freezer suit and heavy gloves, fan noise. "You want to be out of there." Cold hands came up first with every one of them. \[Notes, Pump-out\] | High | 2 | No approved change touches this. The freezer is still -5 F. |
| Complexity | Nominal | 1 | One gauge, one port, one value. \[SOP-12 step 12\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | All four technicians are trained, SOPs current, 26 months to 11 years at the plant. Any of the four may do the job, so not rated high on the strength of the longest serving. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Procedures | Nominal | 1 | Step is plain and gives 0 psig, the 15 minute hold and what to do if it rises. \[SOP-12 step 12; Notes\] | Nominal | 1 | Already nominal. |
| Ergonomics and HMI | Nominal | 1 | One marked port per unit. Gauge and port both fine. \[Notes, Pump-out\] | Nominal | 1 | Already nominal. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | They say nobody skips the gauge, and block 4 was filled in on every permit pulled. \[Notes, Pump-out\] | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 2 |   |   | 2 |   |   |
| Multipliers above 1 | 1 |   | Three or more: the adjusted formula is used (card section 4) | 1 |   |   |
| Action HEP | 0.002 |   |   | 0.002 |   |   |
| Dependence |   |   |   |   |   |   |
| Item | Today |   | Evidence | After |   | Basis |
| Crew | Different |   | Rated against HFE-04, the failure before it, made by the shift lead. Against HFE-03 (same technician, different place, new cue) the table also gives low. | Different |   | No approved change alters this. |
| Time | Not close |   | One to two hours after isolation. \[Event list\] | Not close |   | No approved change alters this. |
| Location | Different |   | At the unit, not in the penthouse. \[Event list\] | Different |   | No approved change alters this. |
| Cues | Additional |   | Pressure gauge is a new cue. \[Event list\] | Additional |   | No approved change alters this. |
| Place in sequence | 3 |   | Third in the sequence, so at least moderate. This is what sets the level. | 3 |   | No approved change alters this. |
| Level from the table | Low |   | Card section 5 | Low |   |   |
| Minimum for its place | Moderate |   | Third: at least moderate. Fourth or later: at least high. | Moderate |   |   |
| Set by hand (optional) |   |   | Leave blank to use the table. Pick a level here to overrule it. |   |   |   |
| Level used | Moderate |   |   | Moderate |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| No known case. Cannot be tested from the logs: both bad isolations were corrected before this step. |   |   |   |   |   |   |

**Sheet: HFE-06**

| HFE-06: LTR-1 feed not stopped in time, engine room staffed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Does not work out what is needed and close the LTR-1 liquid feed (HV-118) before the level reaches the high-high cutout. |   |   |   |   |   |
| Who and where | Technician on shift. SOP-21 LTR-1 entry. Single event, so no dependence. |   |   |   |   |   |
| Task type | Diagnosis plus action. He has to work out what the alarm needs before he closes the valve. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 0.1701 |   | Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Procedures (diagnosis) x5; Stress and stressors (action) x2 | 0.042 |   | Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Stress and stressors (action) x2 |
| Dependence | None |   |   | None |   |   |
| HEP used in the scenario | 0.1701 |   |   | 0.042 |   |   |
| S3 failures per year | 6.5306 |   |   | 5.378 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Timing, minutes |   |   |   |   |   |   |
| Item | Today |   | Evidence | After |   | Basis |
| Window, alarm to cutout | 25 |   | Alarm at 55% to cutout at 75%, worst case feed. 2025 cutouts came 27 to 34 minutes after the alarm. \[Event list; Log S3\] | 25 |   | Same as today |
| Nominal diagnosis time | 8 |   | Average of four timed talk-throughs, alarm to decision. Range 7 to 9. \[Notes, LTR-1 table\] | 8 |   | Same as today |
| Time to close HV-118 | 5 |   | Average, decision to HV-118 closed. Range 4 to 6. \[Notes, LTR-1 table\] | 5 |   | Same as today |
| Travel to site | 0 |   | On site, none. | 0 |   | Same as today |
| Available for diagnosis | 20 |   | Window less the action time, travel included (house rule 2) | 20 |   |   |
| Available for action | 17 |   | Window less the nominal diagnosis time (house rule 2) | 17 |   |   |
| Diagnosis |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | See the timing block. 20 minutes available against 8 needed is 2.5 times nominal, but it is under 30 minutes, so the extra time credits do not apply. Slowest times (9 and 6) give the same rating. \[Notes, LTR-1 table; Card section 2\] | Nominal time | 1 | Window and times unchanged. No credit for a faster decision until it is timed again. |
| Stress and stressors | High | 2 | Horn and strobe until acknowledged. They all know liquid can get to the compressors. "The one alarm that makes his stomach drop." \[Notes, LTR-1\] | High | 2 | No approved change touches this. |
| Complexity | Moderately complex | 2 | Four usual causes look the same on the trend for the first several minutes, and they look in three places to tell which. \[Notes, LTR-1\] | Moderately complex | 2 | Held. The causes still look alike, and the change is to the page, not the plant. If he closes first as written, the cause matters less. The Checks sheet shows that case. |
| Experience and training | Nominal | 1 | All trained, SOPs current, and each handled at least one real one last year. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Procedures | Available, but poor | 5 | What he needs is there, but closing HV-118 is the last action in a long entry on an alphabetical list, after all the troubleshooting. Two of them worked down the list and reached it at the end. \[SOP-21; Notes, LTR-1\] | Nominal | 1 | SOP-21 Rev 3: own page, posted at the HMI, first step is close HV-118. By 04/10. \[Contreras email, item 4\] |
| Ergonomics and HMI | Nominal | 1 | Banner is clear, trend on the same screen, reading agrees with the sight column. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | Nothing in the evidence moves it. | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.01 |   | Card section 1 | 0.01 |   |   |
| Product of multipliers | 20 |   |   | 4 |   |   |
| Multipliers above 1 | 3 |   | Three or more: the adjusted formula is used (card section 4) | 2 |   |   |
| Diagnosis HEP | 0.1681 |   |   | 0.04 |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Nominal time | 1 | See the timing block. 17 minutes available against 5 needed is 3.4 times, short of the 5 times credit. \[Notes, LTR-1 table\] | Nominal time | 1 | Window and times unchanged. |
| Stress and stressors | High | 2 | Same alarm, same worry about the compressors. \[Notes, LTR-1\] | High | 2 | No approved change touches this. |
| Complexity | Nominal | 1 | One valve. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | As above. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Procedures | Nominal | 1 | Nobody needed the book to close it. The SOP layout problem is in the diagnosis. \[Notes, LTR-1\] | Nominal | 1 | Already nominal. |
| Ergonomics and HMI | Nominal | 1 | Good tag, chain wheel at floor level. \[Notes, LTR-1\] | Nominal | 1 | Already nominal. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | Nothing in the evidence moves it. | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 2 |   |   | 2 |   |   |
| Multipliers above 1 | 1 |   | Three or more: the adjusted formula is used (card section 4) | 1 |   |   |
| Action HEP | 0.002 |   |   | 0.002 |   |   |
| Dependence |   |   |   |   |   |   |
| None. Single event. HFE-06 and HFE-07 cover different alarms and never follow one another. |   |   |   |   |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| 1 failure in 9 staffed alarms (Jun 28, chasing the float switch). Forecast is 1.5 a year. They agree. |   |   |   |   |   |   |

**Sheet: HFE-07**

| HFE-07: LTR-1 feed not stopped in time, on-call |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Failure | Same failure as HFE-06, alarm received off site through the dialer. |   |   |   |   |   |
| Who and where | On-call technician. SOP-21 LTR-1 entry. Single event, so no dependence. |   |   |   |   |   |
| Task type | Diagnosis plus action. With inadequate time the HEP is 1.0 whatever the other factors say. They are rated so the sheet still works if the time problem is solved. |   |   |   |   |   |
| RESULT | Today |   | Factors above nominal, today | After changes |   | Factors above nominal, after |
| Stand-alone HEP | 1 |   | Available time (diagnosis) HEP 1.0; Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Procedures (diagnosis) x5; Available time (action) HEP 1.0; Stress and stressors (action) x2 | 1 |   | Available time (diagnosis) HEP 1.0; Stress and stressors (diagnosis) x2; Complexity (diagnosis) x2; Available time (action) HEP 1.0; Stress and stressors (action) x2 |
| Dependence | None |   |   | None |   |   |
| HEP used in the scenario | 1 |   |   | 1 |   |   |
| S3 failures per year | 6.5306 |   |   | 5.378 |   |   |
|   |   |   | Yellow: change the rating from the list. Green: moved by an approved change. Grey: follows today, or is worked out from the timing block. |   |   |   |
| Timing, minutes |   |   |   |   |   |   |
| Item | Today |   | Evidence | After |   | Basis |
| Window, alarm to cutout | 25 |   | Same window as HFE-06. \[Event list\] | 25 |   | Same as today |
| Nominal diagnosis time | 8 |   | Taken as the on-shift average. He can see the trend on his phone. \[Notes, LTR-1 table\] | 8 |   | Same as today |
| Time to close HV-118 | 5 |   | Taken as the on-shift average. \[Notes, LTR-1 table\] | 5 |   | Same as today |
| Travel to site | 30 |   | Best case: the nearest technician, 30 minutes. \[Notes, LTR-1\]. Set to 0 to see what remote closing would do. | 30 |   | Same as today |
| Available for diagnosis | -10 |   | Window less the action time, travel included (house rule 2) | -10 |   |   |
| Available for action | 17 |   | Window less the nominal diagnosis time (house rule 2) | 17 |   |   |
| Diagnosis |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Inadequate | HEP = 1.0 | See the timing block. The drive and the valve use up more than the whole window, so nothing is left to decide in. \[Notes, LTR-1\] | Inadequate | HEP = 1.0 | A posted page does not shorten the drive. Motor operator on HV-118 is not approved. \[Contreras email\] |
| Stress and stressors | High | 2 | As HFE-06, and a call at night or on a weekend. \[Notes, LTR-1\] | High | 2 | No approved change touches this. |
| Complexity | Moderately complex | 2 | Four usual causes look the same on the trend for the first several minutes, and they look in three places to tell which. \[Notes, LTR-1\] | Moderately complex | 2 | Held. The causes still look alike, and the change is to the page, not the plant. If he closes first as written, the cause matters less. The Checks sheet shows that case. |
| Experience and training | Nominal | 1 | All trained, SOPs current, and each handled at least one real one last year. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Procedures | Available, but poor | 5 | Same SOP-21 entry as HFE-06. \[SOP-21\] | Nominal | 1 | Same SOP-21 Rev 3, but posted at the HMI, not where he takes the call. Makes no difference while time is inadequate. \[Contreras email, item 4\] |
| Ergonomics and HMI | Nominal | 1 | He can see the HMI on his phone. Having no control from it is counted under time. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | Nothing in the evidence moves it. | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.01 |   | Card section 1 | 0.01 |   |   |
| Product of multipliers | 20 |   |   | 4 |   |   |
| Multipliers above 1 | 3 |   | Three or more: the adjusted formula is used (card section 4) | 2 |   |   |
| Diagnosis HEP | 1 |   |   | 1 |   |   |
| Action |   |   |   |   |   |   |
| Factor | Rating today | Multiplier | Evidence | Rating after changes | Multiplier | Basis for the after rating |
| Available time | Inadequate | HEP = 1.0 | INADEQUATE. He lives 30 to 45 minutes away, HV-118 is a hand valve, and nobody else on site at night may touch the system. Quickest arrival in 2025 was 36 minutes. Cutout comes in 25. \[Notes, LTR-1; Log S3\] | Inadequate | HEP = 1.0 | Still inadequate. Motor operator on HV-118 is in the 2027 capital request, not approved. \[Contreras email\] |
| Stress and stressors | High | 2 | Same alarm, same worry about the compressors. \[Notes, LTR-1\] | High | 2 | No approved change touches this. |
| Complexity | Nominal | 1 | One valve. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Experience and training | Nominal | 1 | As above. \[Notes, LTR-1\] | Nominal | 1 | No approved change touches this. |
| Procedures | Nominal | 1 | Nobody needed the book to close it. The SOP layout problem is in the diagnosis. \[Notes, LTR-1\] | Nominal | 1 | Already nominal. |
| Ergonomics and HMI | Nominal | 1 | Good tag, chain wheel at floor level. \[Notes, LTR-1\] | Nominal | 1 | Already nominal. |
| Fitness for duty | Nominal | 1 | Nobody over 50 hours in the last two months, no fatigue complaints. \[Notes, People\] | Nominal | 1 | No approved change touches this. |
| Work processes | Nominal | 1 | Nothing in the evidence moves it. | Nominal | 1 | No approved change touches this. |
| Nominal HEP | 0.001 |   | Card section 1 | 0.001 |   |   |
| Product of multipliers | 2 |   |   | 2 |   |   |
| Multipliers above 1 | 1 |   | Three or more: the adjusted formula is used (card section 4) | 1 |   |   |
| Action HEP | 1 |   |   | 1 |   |   |
| Dependence |   |   |   |   |   |   |
| None. Single event. HFE-06 and HFE-07 cover different alarms and never follow one another. |   |   |   |   |   |   |
| Against 2025 (house rule 8) |   |   |   |   |   |   |
| 5 of 5 not on site in time. 4 went to cutout. On Aug 3 the level fell by itself before he arrived. Forecast is 5 a year. They agree. |   |   |   |   |   |   |

**Sheet: Demands**

| Demand counts, 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Used as the annual rate for both conditions. Bruce Contreras expects 2026 to look like 2025 (email 02/09/2026). |   |   |   |   |   |   |
| Counts carried to the summary |   |   |   |   |   |   |
| Scenario | Log entries | Taken out | Demands a year | Override | Used | How it was counted |
| S1: completed oil drains | 92 | 4 | 88 |   | 88 | SOP-07 entries on any pot with status Completed. Four cancelled drains are out. Two unscheduled OP-1 drains in June are in. The May 20 drain where the inlet was found open was finished and counts once. |
| S2: pump-outs with a line opened | 24 | 6 | 18 |   | 18 | SOP-12 entries with status Completed and line opened = Y. Two cancelled jobs and four pump-outs with no line opened are out. The 18 permit numbers run LO-25-01 to LO-25-18 with no gaps, which agrees. |
| S3: LTR-1 high level, room staffed |   |   | 9 |   | 9 | HFE-06 demands. Alarm time falls in staffed hours. |
| S3: LTR-1 high level, on-call |   |   | 5 |   | 5 | HFE-07 demands. All other hours, dialer calls the on-call technician. |
| S3: all demands | 17 | 3 | 14 |   | 14 | LAH-LTR1 entries. Two re-alarms inside 60 minutes (Mar 19, Jul 16) and the Sep 4 function test are out. |
| Type a number under Override to test a different demand rate. |   |   |   |   |   |   |
| Oil drains by pot, against the PM schedule |   |   |   |   |   |   |
| Pot | Scheduled in log | Cancelled | Unscheduled, done | Completed | SOP-07 interval | Note |
| OP-1 | 52 | 3 | 2 | 51 | Weekly | 52 weekly drains, 3 cancelled, 2 extra on Jun 12 and Jun 19 when C-2 was carrying oil. |
| OP-2 | 26 | 1 | 0 | 25 | Every 2 weeks | 26 drains, 1 cancelled. |
| IC-1 / OP-3 | 12 | 0 | 0 | 12 | Monthly | Logged under the intercooler, IC-1 / OP-3. All 12 belong in the count. |
| Total | 90 | 4 | 2 | 88 |   | Agrees with the S1 count. |
| What was read |   |   |   |   |   |   |
| All 206 work log entries and all 151 alarm log entries for 01/01/2025 to 12/31/2025 were read. No duplicate work order numbers. No entry in either log records an ammonia release at an oil drain or a line opening. The one engine room ammonia alarm (25 ppm, May 14, 19:02) gives no cause, and no … |   |   |   |   |   |   |

**Sheet: Log S1 S2**

| Work log 2025: every SOP-07 and SOP-12 entry |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the plant export of 02/05/2026. Change a status or a Y/N here and the counts follow. |   |   |   |   |   |   |   |   |   |   |   |   |
| WO no. | Date | Start | End | Equipment | Job | SOP | Line opened | Permit no. | Status | Remarks | S1 demand | S2 demand |
| 25-102 | 2025-01-07 | 08:15 | 09:23 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-104 | 2025-01-09 | 10:45 | 11:36 | OP-2 | Oil drain | SOP-07 |   |   | Completed | trace only | 1 | 0 |
| 25-107 | 2025-01-14 | 07:20 | 10:52 | EV-7 | Pump-out | SOP-12 | N |   | Completed | Replace fan motor 2, pumped down to clear frost, no line opening | 0 | 0 |
| 25-108 | 2025-01-14 | 08:00 | 09:18 | OP-1 | Oil drain | SOP-07 |   |   | Completed | less than 1 qt | 1 | 0 |
| 25-109 | 2025-01-15 | 13:40 | 14:45 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-111 | 2025-01-21 | 08:15 | 09:33 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-113 | 2025-01-23 | 10:45 | 11:50 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-115 | 2025-01-28 | 07:30 | 12:20 | EV-3 | Pump-out | SOP-12 | Y | LO-25-01 | Completed | Liquid feed strainer | 0 | 1 |
| 25-116 | 2025-01-28 | 08:00 | 09:16 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-120 | 2025-02-04 | 08:15 | 09:29 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-121 | 2025-02-06 | 10:45 | 11:58 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-123 | 2025-02-11 | 07:50 | 11:10 | EV-12 | Pump-out | SOP-12 | Y | LO-25-02 | Completed | Suction stop valve repack | 0 | 1 |
| 25-124 | 2025-02-11 | 08:15 | 09:36 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1.5 qt | 1 | 0 |
| 25-126 | 2025-02-17 | 13:30 | 14:33 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | trace only | 1 | 0 |
| 25-127 | 2025-02-18 | 08:50 | 10:02 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-129 | 2025-02-20 | 10:10 | 11:02 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-132 | 2025-02-25 | 08:00 | 09:09 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-134 | 2025-02-27 | 07:50 | 12:17 | EV-9 | Pump-out | SOP-12 | Y | LO-25-03 | Completed | Feed solenoid coil and pilot | 0 | 1 |
| 25-137 | 2025-03-04 | 08:40 | 10:02 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-138 | 2025-03-06 | 10:15 | 11:23 | OP-2 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-140 | 2025-03-11 | 08:20 |   | OP-1 | Oil drain | SOP-07 |   |   | Cancelled | Defrost fault on EV-9, crew tied up. Pick up next week. | 0 | 0 |
| 25-142 | 2025-03-13 | 07:45 | 12:37 | EV-1 | Pump-out | SOP-12 | Y | LO-25-04 | Completed | Liquid feed strainer | 0 | 1 |
| 25-143 | 2025-03-17 | 13:50 | 14:48 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | trace only | 1 | 0 |
| 25-144 | 2025-03-18 | 08:40 | 09:54 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-146 | 2025-03-20 | 07:00 |   | EV-6 | Pump-out | SOP-12 |   |   | Cancelled | Parts not in. Rescheduled. | 0 | 0 |
| 25-148 | 2025-03-20 | 10:20 | 11:34 | OP-2 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-150 | 2025-03-25 | 08:05 | 09:04 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-151 | 2025-03-27 | 07:20 | 12:33 | EV-15 | Pump-out | SOP-12 | Y | LO-25-05 | Completed | Hot gas solenoid rebuild | 0 | 1 |
| 25-154 | 2025-04-01 | 08:15 | 09:21 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-156 | 2025-04-03 | 10:10 | 11:25 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-158 | 2025-04-08 | 08:05 | 09:13 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1.5 qt | 1 | 0 |
| 25-160 | 2025-04-10 | 07:20 | 11:20 | EV-4 | Pump-out | SOP-12 | N |   | Completed | Coil clean, no line opening | 0 | 0 |
| 25-163 | 2025-04-15 | 08:05 | 09:01 | OP-1 | Oil drain | SOP-07 |   |   | Completed | less than 1 qt | 1 | 0 |
| 25-164 | 2025-04-15 | 13:45 | 14:46 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-165 | 2025-04-17 | 10:40 | 11:46 | OP-2 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-168 | 2025-04-22 | 07:45 | 11:07 | EV-6 | Pump-out | SOP-12 | Y | LO-25-06 | Completed | Liquid feed strainer | 0 | 1 |
| 25-169 | 2025-04-22 | 08:05 | 09:30 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-171 | 2025-04-29 | 08:30 | 09:53 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-173 | 2025-05-01 | 10:05 | 11:17 | OP-2 | Oil drain | SOP-07 |   |   | Completed | trace only | 1 | 0 |
| 25-175 | 2025-05-06 | 08:45 | 09:59 | OP-1 | Oil drain | SOP-07 |   |   | Completed | about 2 qt, dark | 1 | 0 |
| 25-177 | 2025-05-08 | 07:05 | 11:59 | EV-11 | Pump-out | SOP-12 | Y | LO-25-07 | Completed | Defrost relief regulator | 0 | 1 |
| 25-178 | 2025-05-13 | 08:00 | 08:59 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-180 | 2025-05-15 | 10:40 | 11:39 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-181 | 2025-05-15 | 13:40 | 14:48 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-184 | 2025-05-20 | 08:45 | 09:41 | OP-1 | Oil drain | SOP-07 |   |   | Completed | Pot still frosted at 30 min. Found inlet open, vent closed. Closed inlet, started pumpdown over. 1 qt. | 1 | 0 |
| 25-186 | 2025-05-27 | 08:00 | 09:20 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-188 | 2025-05-29 | 07:00 | 11:57 | EV-2 | Pump-out | SOP-12 | Y | LO-25-08 | Completed | Suction regulator rebuild. Permit check: HG valve on this unit was still open, EV-3 HG closed instead. Corrected before pressure check. | 0 | 1 |
| 25-189 | 2025-05-29 | 10:50 | 11:56 | OP-2 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-190 | 2025-06-03 | 08:40 | 09:40 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1 qt | 1 | 0 |
| 25-193 | 2025-06-10 | 08:05 | 09:02 | OP-1 | Oil drain | SOP-07 |   |   | Completed |   | 1 | 0 |
| 25-194 | 2025-06-12 | 10:30 | 11:40 | OP-2 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-195 | 2025-06-12 | 13:20 | 14:30 | OP-1 | Oil drain | SOP-07 |   |   | Completed | Unscheduled, C-2 carrying oil. 3 qt | 1 | 0 |
| 25-197 | 2025-06-16 | 13:15 | 14:24 | IC-1 / OP-3 | Oil drain | SOP-07 |   |   | Completed | 1 pt | 1 | 0 |
| 25-198 | 2025-06-17 | 07:00 | 12:06 | EV-14 | Pump-out | SOP-12 | Y | LO-25-09 | Completed | Liquid feed strainer | 0 | 1 |
| 25-199 | 2025-06-17 | 08:50 | 09:45 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 2 qt | 1 | 0 |
| 25-201 | 2025-06-19 | 10:15 | 11:20 | OP-1 | Oil drain | SOP-07 |   |   | Completed | Unscheduled, C-2 follow up. 2 qt | 1 | 0 |
| 25-203 | 2025-06-24 | 08:50 | 10:08 | OP-1 | Oil drain | SOP-07 |   |   | Completed | 1.5 qt | 1 | 0 |

… (59 more rows in the original file)

**Sheet: Log S3**

| Alarm log 2025: every LTR-1 high level alarm (LAH-LTR1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Staffed hours: Mon to Fri 05:00 to 21:00, Sat 06:00 to 14:00. Cutout times are the matching LSHH-LTR1 entries. Arrival times are from the technician notes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alarm time | Day | Technician note | Function test? | First alarm of this demand | Re-alarm? | Counts as a demand | Engine room staffed? | Staffed demand | On-call demand | High-high cutout | Minutes, alarm to cutout | On-call tech on site | Minutes, alarm to arrival | Response failed (1 = yes) | Basis |
| 2025-01-22 10:14 | Wed | Feed solenoid sticking. HV-118 closed, coil replaced. | No | 2025-01-22 10:14 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-02-15 23:41 | Sat | On-call in 00:22. Compressors down on cutout. Feed solenoid. | No | 2025-02-15 23:41 | No | 1 | No | 0 | 1 | 2025-02-16 00:10 | 29.1833 | 2025-02-16 00:22 | 40.3167 | 1 | Cutout before arrival. |
| 2025-03-19 14:37 | Wed | Two units in defrost together. HV-118 closed until level fell. | No | 2025-03-19 14:37 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-03-19 15:06 | Wed | Re-alarm, level hunting | No | 2025-03-19 14:37 | Yes | 0 | Yes | 0 | 0 |   |   |   |   | 0 | Part of the demand above. |
| 2025-04-24 08:52 | Thu | Float switch. HV-118 closed. | No | 2025-04-24 08:52 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-05-18 04:09 | Sun | On-call in 04:52. Tripped before arrival. | No | 2025-05-18 04:09 | No | 1 | No | 0 | 1 | 2025-05-18 04:41 | 31.1833 | 2025-05-18 04:52 | 42.1333 | 1 | Cutout before arrival. |
| 2025-06-11 16:20 | Wed | HV-118 closed, level fell. | No | 2025-06-11 16:20 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-06-28 10:33 | Sat | Chasing float switch, feed not closed in time. | No | 2025-06-28 10:33 | No | 1 | Yes | 1 | 0 | 2025-06-28 11:01 | 27.1833 |   |   | 1 | Log note: feed not closed in time. |
| 2025-07-16 12:48 | Wed | Defrost return. HV-118 closed. | No | 2025-07-16 12:48 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-07-16 13:17 | Wed | Re-alarm, level hunting | No | 2025-07-16 12:48 | Yes | 0 | Yes | 0 | 0 |   |   |   |   | 0 | Part of the demand above. |
| 2025-08-03 15:26 | Sun | On-call in 16:02. Level had come down before arrival. | No | 2025-08-03 15:26 | No | 1 | No | 0 | 1 |   |   | 2025-08-03 16:02 | 35.8 | 1 | Not on site in the 25 minute window. Level fell without him, no cutout. |
| 2025-08-21 18:05 | Thu | HV-118 closed, solenoid cleaned. | No | 2025-08-21 18:05 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-09-04 10:02 | Thu | MI FUNCTION TEST, level transmitter simulated | Yes | 2025-09-04 10:02 | No | 0 | Yes | 0 | 0 | 2025-09-04 10:09 | 7.25 |   |   | 0 | Test, not a demand. Cutout was tested too. |
| 2025-09-30 09:11 | Tue | HV-118 closed. | No | 2025-09-30 09:11 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-10-19 02:17 | Sun | On-call in 03:07. Tripped before arrival. | No | 2025-10-19 02:17 | No | 1 | No | 0 | 1 | 2025-10-19 02:51 | 34.1833 | 2025-10-19 03:07 | 49.9167 | 1 | Cutout before arrival. |
| 2025-11-12 13:29 | Wed | Feed solenoid, HV-118 closed, replaced. | No | 2025-11-12 13:29 | No | 1 | Yes | 1 | 0 |   |   |   |   | 0 | HV-118 closed, no cutout. |
| 2025-12-10 23:55 | Wed | On-call in 00:33. Tripped before arrival. | No | 2025-12-10 23:55 | No | 1 | No | 0 | 1 | 2025-12-11 00:23 | 28.1833 | 2025-12-11 00:33 | 37.6833 | 1 | Cutout before arrival. |
| Total |   |   |   |   |   | 14 |   | 9 | 5 | 5 |   |   | 35.8 | 6 | Cutout column counts real demands only. Arrival column shows the quickest. |

**Sheet: Checks**

| Checks: forecast against 2025, and how far the answer moves |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The numbers are live and follow the event sheets. The readings beside them were written for the ratings as issued. |   |   |   |   |   |   |   |
| 1. Forecast against what the plant saw in 2025 |   |   |   |   |   |   |   |
| Event | Forecast per demand, today | Demands | Forecast per year | Seen in 2025 |   | Reading | What was seen |
| HFE-01 inlet not closed | 0.01 | 88 | 0.88 | 1 |   | Agrees | WO 25-184, found at 30 minutes because the pot stayed frosted. |
| S1 release at the oil drain | 0.0016 | 88 | 0.1408 | 0 |   | Consistent | None logged. One quiet year cannot confirm 0.14 a year. |
| HFE-03 unit not isolated | 0.091 | 18 | 1.6379 | 2 |   | Agrees | WO 25-188 and 25-263. A floor, since only caught ones are logged. |
| HFE-04 permit check misses it | 0.0975 | n/a | n/a | 6 of 10 not done |   | FAR APART | Door log against last 10 permits. See section 2. |
| HFE-06 LTR-1 feed not stopped, staffed | 0.1701 | 9 | 1.5306 | 1 |   | Agrees | Jun 28, chasing the float switch. |
| HFE-07 LTR-1 feed not stopped, on-call | 1 | 5 | 5 | 5 |   | Agrees | Nobody on site in time. Four cutouts, and once the level fell by itself. |
| S3 all demands | 0.4665 | 14 | 6.5306 | 6 |   | Agrees | 6 failed responses, 5 of them reached the cutout. |
| HFE-02 and HFE-05 have no 2025 evidence either way. |   |   |   |   |   |   |   |
| 2. Permit check: what if a check that is not made catches nothing? |   |   |   |   |   |   |   |
| The card can only multiply a skipped check by 5. That turns a 1 in 1000 slip into 1 in 200, but it cannot say "six times in ten nobody went". Here the share of checks not made counts as a certain miss, and the rest are rated as a check properly done. |   |   |   |   |   |   |   |
| Item | Today |   | After changes |   |   |   | Note |
| Share of permit checks not made | 0.6 |   | 0.6 |   |   |   | 6 of the last 10 permits, door log. Small sample. Change it here. After: permit signing is not in the approved list, so no change. |
| HFE-04 stand-alone, check properly done | 0.01 |   | 0.001 |   |   |   | Work processes set to nominal. |
| Same, with low dependence | 0.0595 |   | 0.051 |   |   |   | Card section 5 |
| Chance the bad isolation gets past the permit check | 0.6238 |   | 0.6204 |   |   |   | Not made, or made and missed |
| S2 releases per year, read this way | 0.1477 |   | 0.0032 |   |   |   | Run S2 at this value as well as the method value |
| S2 releases per year, method card | 0.0231 |   | 0.0003 |   |   |   | Carried on the summary |
| Times higher | 6.3979 |   | 11.3311 |   |   |   |   |
| 3. What each approved change buys, per year |   |   |   |   |   |   |   |
| Case | First event | Second event | Third event | Demands | Per year | Share of today | Reading |
| S1 today | 0.01 | 0.16 |   | 88 | 0.1408 | 1 |   |
| S1 with tags only | 0.001 | 0.16 |   | 88 | 0.0141 | 0.1 | Nearly all of the S1 gain comes from the tags. |
| S1 with SOP-07 Rev 5 only | 0.01 | 0.1437 |   | 88 | 0.1265 | 0.8982 | Small on paper, because same person at the same pot sets a floor of 1 in 7. The 10 minute vent-closed hold should show up an open inlet, so it is worth more than this. The card has no way to count that. |
| S1 with both | 0.001 | 0.1437 |   | 88 | 0.0126 | 0.0898 |   |
| S2 today | 0.091 | 0.0975 | 0.1446 | 18 | 0.0231 | 1 |   |
| S2 with tags only | 0.01 | 0.0548 | 0.1446 | 18 | 0.0014 | 0.0617 | Tags help both the technician and the lead. |
| S2 with SOP-12 Rev 4 only | 0.02 | 0.0975 | 0.1446 | 18 | 0.0051 | 0.2198 |   |
| S2 with both | 0.002 | 0.0548 | 0.1446 | 18 | 0.0003 | 0.0123 |   |
| S2 with both, and the permit check always made (not approved) | 0.002 | 0.051 | 0.1446 | 18 | 0.0003 | 0.0115 | By the card this adds almost nothing. Against the section 2 "after" value it is about 12 times better. That is the case for settling the permit question. |
| 4. Judgment calls someone may challenge |   |   |   |   |   |   |   |
| If instead... | Result, today | Result, after | As issued, today | As issued, after |   | Unit | What it means |
| HFE-02 is diagnosis plus action | 0.2917 | 0.0134 | 0.1408 | 0.0126 |   | S1 releases per year | Doubles S1 today, hardly moves it after. Holds for moderate dependence and fewer than three factors above nominal. |
| HFE-06 complexity also drops to nominal with the new page | 0.4665 | 0.3713 | 0.4665 | 0.3841 |   | S3 probability of failure | Same factor the new page could arguably ease. No credit either way. |
| The on-shift technician never fails | 0.3571 | 0.3571 | 0.4665 | 0.3841 |   | S3 probability of failure | Still well over 0.1. The on-call alarms alone rule the credit out. |
| On-call could close the feed from home, and did as well as on shift | 0.1701 | 0.042 | 0.4665 | 0.3841 |   | S3 probability of failure | With the SOP-21 change as well, this would come under 0.1. It is the only route to credit seen here, and it is not approved. |
| 5. What was counted as approved (Contreras email, 02/09/2026) |   |   |   |   |   |   |   |
| Item | Status | Done by | Events moved |   |   |   | Factor moved |
| Engraved tags, 3 oil pots and 16 evaporator groups | Approved | 03/13/2026 | 01, 03, 04 |   |   |   | Ergonomics, poor to nominal |
| SOP-07 Rev 5, step 6 acceptance values | Approved | 03/27/2026 | 02 |   |   |   | Procedures, incomplete to nominal |
| SOP-12 Rev 4, EV numbers throughout | Approved | 03/27/2026 | 03 |   |   |   | Procedures, poor to nominal. Complexity stays, steps are the same. |
| SOP-21 Rev 3, LTR-1 page with HV-118 first | Approved | 04/10/2026 | 06, 07 |   |   |   | Diagnosis procedures, poor to nominal. HFE-07 stays at 1.0 on time. |
| How the line opening permit is signed | Not approved | Next quarter | None |   |   |   | HFE-04 work processes stays poor |
| Motor operator on HV-118 | Not approved | 2027 request | None |   |   |   | HFE-07 time stays inadequate |

… (1 more sheets in the original file: Method)
