# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RP-700\_edit\_log.xlsx

[Open the file](output/RP-700_edit_log.xlsx) · Excel workbook, 29 KB

**Sheet: Queries**

| RP-700 Rev. 0: queries for Vincent Lynch |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Priority A (Q-1 to Q-6): the procedure cannot be issued until you answer. Priority B (Q-7 to Q-14): all others. In order of importance. Each number is marked in RP-700 where it applies. |   |   |   |   |   |   |   |   |
| Please answer in the last column. "Yes" accepts the proposed wording as written. All 14 must be closed before RP-700 goes to the plant on Monday, April 27, 2026. |   |   |   |   |   |   |   |   |
| No. | Priority | Procedure and step | Question | Problem and evidence | Answer wanted | Proposed wording | In RP-700 now | Answer (V. Lynch) |
| Q-1 | A | RP-702<br>6.2, 6.7b, 6.8, 6.9, 7.1b | Is liquid ammonia still trapped in strainer S-1401 when the mechanic takes the cover off? | Step 6.8 uses PI-1402 to clear the strainer and solenoid valve for opening. PI-1402 cannot see them. It is on the evaporator coil side of SV-1401 and HV-1402 (PFD-2042 sheet 1; equipment list).<br>Step 6.1 closes HV-1401. Step 6.2 closes SV-1401. Liquid between those two valves has nowhere to go. … | Pick one:<br>(a) Pump the strainer out through SV-1401 with the lift stem up. Use the wording at right.<br>(b) Hold RP-702 until HV-1408 is installed and its MOC is closed.<br>(c) Another method. Please write it in. | 6.2 a. Turn the manual lift stem on SV-1401 all the way up. This holds SV-1401 open so that S-1401 pumps out.<br>b. Make sure HV-1402 is open 2 turns.<br>c. On the EU-14 screen, press PUMPDOWN. CV-1403 stays open and the fans run.<br>6.7 b. Delete here. HV-1402 stays open until 6.8 is done.<br>6.8 … | Steps as drafted, marked \[Q-1\]. The draft statement that 0 psig means "strainer &amp; solenoid are clear" is left out because the flow diagram contradicts it. |   |
| Q-2 | A | RP-701<br>6.8 | May the operator wire HV-215 open and leave the drain? | Draft 6.7 says: "If it's running slow you can wire the handle back and go get your engine room readings."<br>HV-215 is the spring-return valve. It closes when the lever is released (valve list). Wiring it open defeats that. It also contradicts the rest of the draft: hold the valve open (6.7), let … | Confirm that it is not allowed, and that you want the ban written into the step. | 6.8 Pull the lever on HV-215 open slowly and hold it open by hand. Do not wire, tie or block the lever. Do not leave the drain. Oil starts to run in a few seconds. The drain takes 10 to 20 minutes. | The sentence is left out. Step 6.8 says to hold the lever open. No ban is written in until you say so. |   |
| Q-3 | A | RP-703<br>6.1, 7.9 | Must C-203 be taken out of automatic sequence before it is stopped? | Draft Section 3 says C-203 is under automatic sequence control and can start without warning. Draft 6.1 only lowers the slide valve and presses the stop key. The motor is not locked out until 6.4. Until then C-203 could restart while someone checks the coupling (6.2) or after HV-231 and HV-232 are … | (a) Does LOCAL stop the sequencer from starting C-203?<br>(b) If so, is the wording at right correct?<br>(c) When does C-203 go back to SEQUENCE AUTO? | 6.1 a. On the C-203 screen, press LOCAL.<br>b. Press SLIDE − until SLIDE VALVE is at its minimum.<br>c. Press NORMAL STOP.<br>7.10 (new, last step) On the C-203 screen, press SEQUENCE AUTO. | Step 6.1 as drafted, with the key names from the screen. No LOCAL or SEQUENCE AUTO step. |   |
| Q-4 | A | RP-701<br>6.3, 5.5 | The 2-hour warm-up and the 20 °F per hour limit do not fit together. Which one governs? | OP-201 normally sits at about -35 °F (equipment list). Draining needs at least 60 °F. That is 95 °F of warming. At the 20 °F per hour limit it takes 4¾ hours. Reaching 60 °F in 2 hours means about 48 °F per hour.<br>J. Matthews (comment 3) has never made it in 2 hours by the book. B. Hudson … | (a) Confirm that 20 °F per hour stays and the 2 hours comes out. If not, give the correct rate.<br>(b) Should PPE go on at 5.5, or only before the plug comes out? | 6.3 Warm OP-201 until both conditions in step 6.4 are met. From −35 °F (−37 °C) this takes about 4¾ hours at the fastest allowed rate. (Sub-steps a, b and c stay as they are.)<br>5.5 No change unless you want PPE later. The Maintrak sign-off is at 5.5, so tell Deborah Parker if it moves. | "At least 2 hours" and the 20 °F per hour limit, both as drafted. |   |
| Q-5 | A | RP-701, 5.1<br>RP-703, 5.1 | Do RP-701 and RP-703 need an EHS-22 line opening permit? | RP-702 gets and posts an EHS-22, Ammonia Line Opening Permit. RP-701 removes the plug from the OP-201 drain. RP-703 drains and opens the FLT-203 housing. Both open ammonia equipment, and neither draft mentions a permit. EHS-22 was not in the file, so I could not check its scope. | Yes or no for each:<br>RP-701<br>RP-703 | If yes, add to 5.1 in each: "Get an EHS-22, Ammonia Line Opening Permit, from the supervisor. Post it at the job."<br>Add to Section 8: "Return the closed permit to the supervisor." | No permit in RP-701 or RP-703. |   |
| Q-6 | A | RP-701, Section 2<br>RP-703, Section 2 | Four limits have no consequence, and three of those have no action. What are they? | B. Scott (comment 15) wants no blanks for OSHA. The drafts give nothing for these, and I cannot invent them:<br>1. RP-701: OP-201 warming rate, 20 °F (11 °C) per hour. Consequence missing.<br>2. RP-703: suction pressure PI-231, 0.7 bar absolute. Consequence and action blank in the draft … | Approve or correct each line at right. The wording is my suggestion, not from a source. A. Ellis has the Halvorsen HSK-250 manual for line 2. | 1. Consequence: Liquid boils off too fast and pressure rises in OP-201.<br>2. Consequence: Air and moisture can leak in, and discharge temperature rises. Action: Reduce load. If suction pressure does not recover, stop C-203.<br>3. Consequence: Oil and ammonia come out at the cover. Action: Do not … | Limits are in the tables. Missing cells read "To be confirmed. \[Q-6\]". |   |
| Q-7 | B | RP-702<br>6.6, Section 2 | Stand test: issue at 15 minutes, or wait for the 30-minute MOC? | You asked for 30 minutes (comment 9). MOC 26-017 was submitted 04/07/26 and is in review. It is not approved, so the draft value of 15 minutes is still the requirement. | (a) Issue Rev. 0 at 15 minutes and revise when MOC 26-017 closes; or<br>(b) Hold RP-702 until it closes. | After MOC 26-017 closes, 6.6 a: Wait 30 minutes with HV-1403 closed. Change 15 to 30 in Section 2. | 15 minutes. |   |
| Q-8 | B | RP-701<br>6.5b, Section 2 | What brings OP-201 up to 15 to 25 psig once the liquid has boiled off? | HV-213 feeds the warming coil only, with no connection to the pot contents (valve list). By 6.4 the liquid is gone and OP-201 is near 5.4 in. Hg vacuum. Heating the remaining vapor from 60 to 120 °F adds only about 1.4 psi. If PI-211 does reach 15 psig, ammonia is still coming out of the oil or … | (a) Is ammonia coming out of the oil the expected source of the pressure?<br>(b) What does the operator do if PI-211 does not reach 15 psig?<br>(c) Is the 40 psig limit right, with splashing as its only consequence? | Add to 6.5: "If PI-211 does not reach 15 psig (100 kPa) within \_\_\_ minutes, open HV-212 and call the supervisor." | Step and 40 psig limit as drafted. The relief valve consequence is left out. |   |
| Q-9 | B | RP-701<br>7.5 | Should the leak check come before OP-201 goes back to vacuum? | The litmus check is the last step. By then HV-212 and HV-211 are open and OP-201 is at V-201 pressure, normally 5.4 in. Hg vacuum. A bad plug would pull air in and the paper would not change. The pot is still under pressure just before 7.3. | OK to move the check ahead of opening HV-212? | 7.3 a. Wet a piece of litmus paper. Hold it at the plug and around HV-214 and HV-215.<br>b. If the paper changes color, leave HV-211 closed and call the supervisor.<br>c. Open HV-212 slowly. Wait until PI-211 comes down to match PI-201.<br>7.5 Delete. PPE stays on until 7.4 is complete. (Sign-offs … | Order as drafted. |   |
| Q-10 | B | RP-703<br>Section 3, 5.4, 6.7b | RP-703 is silent on three ammonia points. Are these right? | The FLT-203 housing holds oil and ammonia, but the draft has (a) no ammonia hazard statement, (b) no point where PPE can come off, and (c) no way to tell when venting through HV-235 is finished. RP-701 and RP-702 cover (a) and (b). | Approve or correct each. | (a) Section 3: "WARNING. Ammonia can kill you. It comes out of the filter housing with the oil. Leave at once if you smell strong ammonia and cannot stop it from where you are standing." Use the RP-701 exit instructions (same room).<br>(b) Section 3: Keep PPE on until step 7.2 is complete.<br>(c) … | Marked \[Q-10\] in all three places. |   |
| Q-11 | B | RP-702<br>6.14b | Mechanics are tightening SV-1401 bonnet bolts to 35 lb-ft. Does that need follow-up? | J. Russell (comment 11) asks for 35 lb-ft because "guys pull these to 35". The draft and the storeroom parts sheet both say 25 to 28 lb-ft. I kept 25 to 28. Valves already rebuilt may be over-tightened by 25% or more. | (a) Confirm 25 to 28 lb-ft.<br>(b) Do you want existing valves checked? | No change to 6.14. | 25 to 28 lb-ft (34 to 38 N·m). |   |
| Q-12 | B | RP-702<br>6.13d, 6.14 | Does the pilot assembly go on before or after the bonnet? | Draft 6.11 takes the pilot assembly off first, then the bonnet. Draft 6.13 and 6.14 also put the pilot on first, then the bonnet. Assembly is normally the reverse of removal. I have no valve drawing to settle it. | Before or after? | If after: delete 6.13 d. Add 6.14 c: "Reinstall the pilot assembly. Tighten the screws to 120 lb-in (14 N·m)." | Pilot assembly before bonnet, as drafted. |   |
| Q-13 | B | RP-702, 6.12b<br>RP-703, 6.14b | Two parts sheet requirements are not in the drafts. OK to include both? | RP-702: the parts sheet says "Scored piston = new valve" and the piston is not stocked. The draft does not say what to do with a scored piston.<br>RP-703: the drain plug copper washer, HK-4481, is "One-time use. Order separately". The draft does not mention it. | Yes or no for each. | RP-702 6.12 b, add: "If the piston is scored, stop and call the supervisor. SV-1401 needs a new valve."<br>RP-703: confirm the washer, already included. | RP-702: not included. RP-703: washer included in Section 4 and step 6.14. |   |
| Q-14 | B | RP-702, Section 8<br>RP-703, Section 8 | By when must the RP-702 and RP-703 records be finished? | ED-100 Section 3.1 wants a deadline for each record. RP-701 says before you go home. The other two drafts give none. | Same deadline for all three? | By when: Before you go home. | "To be confirmed. \[Q-14\]". |   |

**Sheet: Comments**

| RP-700 Rev. 0: comment dispositions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 18 comments: 7 accepted, 1 accepted in part, 7 not accepted, 3 held. Comments are against draft step numbers. The reasons give Rev. 0 step numbers unless they say "draft". |   |   |   |   |   |   |   |   |
| No. | RP | Step or section | Reviewer | Role | Date | Comment | Disposition | Reason / what was done |
| 1 | 701 | All | B. Hudson | Lead operator | 2026-04-07 | Leave "crack" the valve. Everybody out here knows what it means. | Not accepted | ED-100 Section 6.1: use "open slightly" and say how far. RP-701 step 6.2 says "open slightly, 1/4 turn", which keeps the amount you gave. |
| 2 | 701 | 3 | A. Price | EHS specialist | 2026-04-07 | PPE is wrong here and in 702 and 703. EHS-14 Table 2, any job that opens ammonia piping or equipment: full-face respirator with ammonia cartridges, butyl or neoprene gauntlet gloves, chemical splash suit, rubber boots. Use the same wording in all three. Then add whatever else the job needs. | Accepted | Same EHS-14 Table 2 wording in Section 3 of all three. Added for the job: freezer clothing (RP-702); hearing protection and oil-resistant gloves (RP-703). Goggles, safety glasses, rubber gloves, leather gloves and the half mask are out because the Table 2 items take their place. EHS-14 was not in … |
| 3 | 701 | 6.3 | J. Matthews | Operator, nights | 2026-04-08 | 2 hours is nowhere near. I have never got it to 60 in two hours doing it by the book. | Held | You are right on the numbers. From -35 °F to 60 °F at the 20 °F per hour limit takes 4¾ hours. The time is a technical requirement, so it goes to V. Lynch as Q-4. |
| 4 | 701 | 6.3 | B. Hudson | Lead operator | 2026-04-09 | Re Jonathan. 2 hours is fine if you open the hot gas up more. Leave it. | Not accepted | Opening the hot gas up more to make 2 hours means about 48 °F per hour. The limit in your draft is 20 °F per hour. See Q-4. |
| 5 | 701 | 5.1 | A. Price | EHS specialist | 2026-04-07 | "Second man", "two men". Reword. | Accepted | "Second person" and "two-person job" throughout RP-701. Also "he" and "him" are gone. |
| 6 | 701 | 8 | B. Scott | PSM coordinator | 2026-04-10 | The drum has to be marked "Used Oil". Those words exactly. Put it in here and in 703. | Accepted | Section 8 of RP-701 and RP-703 says to put the oil in the drum marked Used Oil, in bold as a quoted label. |
| 7 | 702 | 7.4 | V. Lynch | Corporate Refrigeration Engineer | 2026-04-09 | HV-230 is HV-261 now, MOC 26-011. Fix this step. | Accepted | RP-702 step 7.4d now says HV-261. MOC 26-011 closed 04/02/26. RP-701 step 5.4c had the same old tag and is corrected too. |
| 8 | 702 | 6.9 | V. Lynch | Corporate Refrigeration Engineer | 2026-04-09 | Add a step before the cover comes off: open HV-1408 and bleed the strainer down. MOC 26-014, approved. | Held | HV-1408 does not exist yet. MOC 26-014 is approved but not closed, and the valve goes in at the 05/11/26 outage, after the April 27 effective date. A step cannot call for it now. Add it in a revision when the MOC closes. How to clear the strainer until then is Q-1. |
| 9 | 702 | 6.6 | V. Lynch | Corporate Refrigeration Engineer | 2026-04-09 | Make the stand test 30 minutes. I put the MOC in Tuesday. | Held | MOC 26-017 is in review, not approved. The stand test stays at 15 minutes until it closes. See Q-7. |
| 10 | 702 | 6.8 | B. Hudson | Lead operator | 2026-04-09 | Same check as 6.6. Take it out. | Not accepted | Not the same check. 6.6 is the stand test. 6.8 is the last check after EU-14 is isolated, and a Maintrak hold point with two initials. Removing it would remove a technical requirement. What 6.8 can prove about the strainer is Q-1. |
| 11 | 702 | 6.14 | J. Russell | Maintenance planner | 2026-04-10 | Guys pull these to 35. Change it to 35 so it matches what we do. | Not accepted | The storeroom parts sheet and your draft both say 25 to 28 lb-ft. Current practice does not change the requirement. The 35 lb-ft practice is reported to V. Lynch as Q-11. |
| 12 | 702 | 6.2 | J. Matthews | Operator, nights | 2026-04-08 | There is no Pump Out button on that screen. | Accepted | The key is PUMPDOWN. Step 6.2 says so. Two other EU-14 key names were also wrong and are corrected: DEFROST INHIBIT and UNIT OFF. |
| 13 | 702 | All | J. Russell | Maintenance planner | 2026-04-10 | Heard you are taking out "replace". Mechanics know what it means, leave mine alone. | Not accepted | ED-100 Section 6.2: do not use "replace" at all. It has two meanings in this draft: draft 6.10 uses it for a screen that goes back in and for a gasket that must be new. Each one now says "install a new" or "reinstall", checked against the parts sheet. |
| 14 | 703 | All | A. Ellis | Project Engineering | 2026-04-10 | Please retain bar and N·m as the sole units. They are what the manufacturer states. | Not accepted | ED-100 Section 8.1: US units first, SI in parentheses, pressure in kPa. The C-203 screen also reads in US units. N·m stays as the second unit. The metric value is still the requirement, and RP-703 Section 2 says the US values are conversions. |
| 15 | All | 2 | B. Scott | PSM coordinator | 2026-04-10 | OSHA will look for consequence of deviation and corrective action against every limit, all three procedures. No blanks. | Accepted in part | Every limit is in a Section 2 table with consequence and action where the drafts give them. Four limits that were only in steps or text have been added (E-17, E-58). Four limits have missing entries. An editor cannot supply those, so they are marked and go to V. Lynch as Q-6. |
| 16 | All | 3 | A. Price | EHS specialist | 2026-04-07 | Every ammonia hazard, every slip, every moving part: mark them all DANGER. People ignore the rest. | Not accepted | ED-100 Section 5.1: signal words follow ANSI Z535.6. DANGER means death or serious injury will result, so it cannot be used for a slip. Each statement was checked. Several did go up: see E-19, E-20, E-36, E-38 and E-59. |
| 17 | 703 | Title | V. Lynch | Corporate Refrigeration Engineer | 2026-04-09 | Nobody will find this under "Cessation". Shorter. | Accepted | Now "Install a New Oil Filter Element on C-203". |
| 18 | All | - | D. Parker | Maintrak administrator | 2026-04-13 | Check sheets are loaded against the draft step numbers as of 4/3. Next scheduled load is June 1. A single item can go in off cycle: I need the old and new number in writing and Betty's OK, and it takes 5 working days. | Accepted | All 34 items checked. 33 keep their step number. One moves: CS-702-03, from step 5.4 to step 6.7. The details and the off-cycle request are on the Maintrak sheet. |

**Sheet: Edits**

| RP-700 Rev. 0: edit log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every edit that moves, corrects or changes the meaning of something (ED-100 Section 10.3). Rewording that leaves the meaning alone is not listed. Signal words that were checked and kept are listed so that the check is complete. |   |   |   |   |   |   |   |   |
| Source documents to update: the valve and equipment list Rev. C and PFD-2042 Rev. C (both 02/18/26) still show HV-230. MOC 26-011 made it HV-261. They are not part of this work order. |   |   |   |   |   |   |   |   |
| No. | Procedure | Draft step | Rev. 0 step | Type | Draft | Rev. 0 | Basis | Query |
| E-1 | All | 3 | 3 | Changed | Three different PPE lists. Respirator "on your hip" (701), half mask (702), "recommended" (703). | EHS-14 Table 2 list, same words in all three, plus job extras. | Comment 2; ED-100 Section 3.1 |   |
| E-2 | All | 4 | 4 | Added | No part numbers except K-S4A-14 and HK-4471. | Part numbers for every stocked part. Forms, permit and check sheet listed. | Storeroom parts sheets; ED-100 Section 3.1 |   |
| E-3 | All | Various | Various | Changed | "Supervisor", "supv", "shift supervisor". | "Supervisor" in all three. RP-703 no longer says "shift". | ED-100 Section 6.1, one word for one thing |   |
| E-4 | All | - | - | Not changed | Torque values, durations and the 4,000-hour interval. | In the steps or Section 1 only. Not treated as operating limits, so not in the Section 2 tables. | Judgment under ED-100 Section 3.1 |   |
| E-5 | RP-701 | 5.4 | 5.4c | Corrected | HV-230 | HV-261 | MOC 26-011, closed 04/02/26 |   |
| E-6 | RP-701 | 6.4 | 6.4a | Corrected | "go back to 5.3" | Go back to step 6.3 | 5.3 is the frost line check. 6.3 is warming |   |
| E-7 | RP-701 | 6.5 | 6.5a | Corrected | HV-221 | HV-212, oil pot vent valve | No HV-221 in the valve list. Draft Section 2 and 6.2 and PFD-2042 sheet 2 show HV-212 is the vent |   |
| E-8 | RP-701 | 6.8 | 6.5e | Moved | Check that HV-214 and HV-215 are closed, given after the plug is out. | Done before the plug comes out in 6.6. | Draft 6.8 says "Before you pull the plug in 6.6"; ED-100 Sections 2.2 and 4.3. Step 6.6 is a Maintrak hold point and keeps its number |   |
| E-9 | RP-701 | 6.8 CAUTION | Before 6.6 | Moved | Hazard statement after the plug step. | Immediately before 6.6. | ED-100 Section 5.2 |   |
| E-10 | RP-701 | 6.7 | 6.7, 6.8 | Moved | HV-214 and HV-215 opened in one step. | 6.7 opens HV-214. 6.8 opens HV-215. | ED-100 Section 4.2. Uses the number freed by the move above |   |
| E-11 | RP-701 | 6.7 | 6.8 | Changed | "you can wire the handle back and go get your engine room readings" | Left out. Marked \[Q-2\]. | Contradicts draft 6.7, 6.9 and Section 3 | Q-2 |
| E-12 | RP-701 | 2 | 6.3b, 6.3c, 6.5c, 6.5d | Moved | Limits on warming rate, 120 °F, 25 and 40 psig only in Section 2. | Also given in the step where the operator needs them. | ED-100 Sections 4.3 and 8.3 |   |
| E-13 | RP-701 | 7.1 | 7.1b, 7.1c | Changed | "put new dope on the plug and replace it" | New sealant on the plug, reinstall the plug. New plug PL-0750 only if threads are damaged. | Parts sheet: "Reuse. Issue new if threads damaged"; ED-100 Section 6.2 |   |
| E-14 | RP-701 | 2 | 2 | Changed | Over 40 psig: "lifting the relief or blowing oil all over yourself". | Oil comes out hard and splashes. Relief valve consequence left out. | RV-211 is set at 250 psig (valve list) | Q-8 |
| E-15 | RP-701 | 3 | 3 | Changed | Escape route inside the NOTE. | Separate line, "To leave". | ED-100 Section 5.3 |   |
| E-16 | RP-701 | 8 | 8 | Changed | "let Vincent know" | Tell the Corporate Refrigeration Engineer. | Title, not a name, so it stays right |   |
| E-17 | RP-701 | 6.4, 8 | 2 | Added to table | Steady PI-211 for 15 minutes, and 5 gal in a week, only in text. | Both are rows in the limits table. | ED-100 Section 3.1; comment 15 |   |
| E-18 | RP-701 | 6.2 WARNING | Before 6.2 | Changed | WARNING: cheater bar on HV-213. After the step. | NOTICE, before the step. | Valve damage only; ED-100 Sections 5.1 and 5.2 |   |
| E-19 | RP-701 | 3 NOTE | 3 | Changed | NOTE: ammonia "can kill you". | WARNING. | Could result in death; ANSI Z535.6 |   |
| E-20 | RP-701 | 6.8 CAUTION | Before 6.6 | Changed | CAUTION: liquid in the face, "It will blind you". | DANGER. | Will result in serious injury if the plug comes out with a valve open; ANSI Z535.6 |   |
| E-21 | RP-702 | 5.4 | 6.7d | Moved | DS-14 locked out before the pump-out. | Locked out after the pump-out and stand test. 5.4 reads "Not used". | Draft 6.2 and 6.3 need the fans running the whole pump-out; ED-100 Sections 2.2 and 4.6. See the Maintrak sheet |   |
| E-22 | RP-702 | 2 | 2 | Added | No instrument named for Freezer 3 room temperature. | EU-14 screen. | ED-100 Section 3.1. The screen shows ROOM TEMP |   |
| E-23 | RP-702 | 3 | 5.7 | Moved | PPE "on before 6.1", in Section 3 only. | New step 5.7, put PPE on. | ED-100 Section 4.3. RP-701 and RP-703 already have this step |   |
| E-24 | RP-702 | 6.2 | 6.2b | Corrected | "Pump Out" | PUMPDOWN | EU-14 screen; comment 12 |   |
| E-25 | RP-702 | 5.5, 7.6 | 5.5b, 7.6a | Corrected | "Defrost Lockout" | DEFROST INHIBIT | EU-14 screen |   |
| E-26 | RP-702 | 6.7 | 6.7c | Corrected | "OFF" | UNIT OFF | EU-14 screen |   |
| E-27 | RP-702 | 6.2 | 6.2a | Moved | HV-1402 at 2 turns, mentioned after the key is pressed. | Checked before the key is pressed. | ED-100 Section 4.3 |   |
| E-28 | RP-702 | 6.6 | 6.6c | Corrected | Stand test fails: "go back to 6.5" | Go back to step 6.3 | 6.5 closes HV-1403. Draft Section 2 says "go back &amp; pump down more", which is 6.3 |   |
| E-29 | RP-702 | 6.7 | 6.7a | Corrected | HV-1404 (defrost return), HV-1405 (hot gas) | HV-1404 hot-gas stop valve, HV-1405 defrost return stop valve | Valve list; PFD-2042 sheet 1. Names were swapped |   |
| E-30 | RP-702 | 6.8 | 6.8 | Changed | 0 psig "= strainer &amp; solenoid are clear, OK to open" | The check and both initials stay. The statement is left out. | PI-1402 is downstream of both (PFD-2042 sheet 1) | Q-1 |
| E-31 | RP-702 | 6.10 | 6.10b to 6.10d | Changed | Screen: "clean, check for tears and replace". "Replace" gasket. "Replace" cover. | Reinstall the screen; new ST1-60 only if torn or plugged. New gasket ST1-21. Reinstall cover and bolts. | Parts sheet items 10 to 13; ED-100 Section 6.2 |   |
| E-32 | RP-702 | 4 | 4 | Added | Strainer cover gasket not in the tools and parts list. | ST1-21 listed, "Not in the kit. Order it separately". | Draft 6.10 uses it. Parts sheet: not in K-S4A-14 |   |
| E-33 | RP-702 | 6.12, 6.13, 6.14, 6.16 | 6.12 to 6.14, 6.16 | Changed | "Replace" used for every part. | New: seal ring S4A-1033, seat disc S4A-1040, stem packing S4A-1055, bonnet gasket S4A-1021.<br>Reinstall: piston, pilot assembly, bonnet, bolts, solenoid coil. | Kit contents and "Reuse" remarks on the parts sheet. Pilot assembly is not in the kit and has no "Reuse" remark; read as reinstall because draft 6.11 only takes it off |   |
| E-34 | RP-702 | 6.16 | 6.13a | Moved | Oil the piston "before it goes back in", given after the valve is closed. | Before the piston is reinstalled. | Draft 6.16 shows the order; ED-100 Sections 2.2 and 4.3 |   |
| E-35 | RP-702 | 7.4 | 7.4d | Corrected | HV-230 | HV-261 | MOC 26-011, closed 04/02/26; comment 7 |   |
| E-36 | RP-702 | 3 NOTE | 3 | Changed | NOTE: fan blades. | WARNING. | Could result in serious injury (amputation); ANSI Z535.6. Guards are normally on |   |
| E-37 | RP-702 | 3 CAUTION | 3 | Not changed | CAUTION: ice. | CAUTION. | Minor or moderate injury. Already right |   |
| E-38 | RP-702 | 6.9 CAUTION | Before 6.9 | Changed | CAUTION: liquid ammonia at the cover. After the step. | DANGER, before the step. "Stand to the side" moved into it as how to avoid the hazard. | Draft: "will kill you"; ANSI Z535.6; ED-100 Section 5.2 |   |
| E-39 | RP-702 | 6.12 WARNING | Before 6.12 | Changed | WARNING: nick in the seat bore. After the step. | NOTICE, before the step. | Valve damage only; ED-100 Sections 5.1 and 5.2 |   |
| E-40 | RP-702 | 8 | 7.4, note | Moved | Air in the valve body goes to the purger. In Records. | Note after step 7.4. | It is not a record |   |
| E-41 | RP-702 | 8 | 8 | Added | No place given for the readings. | Maintrak check sheet. | Items CS-702-02, -06, -10 and -13 are readings on that sheet | Q-14 |
| E-42 | RP-703 | Title | Title | Changed | "Procedure for the Cessation of Operation, Oil Filter Element Exchange and Recommencement..." | "Install a New Oil Filter Element on C-203" | Comment 17; ED-100 Section 3.3 |   |
| E-43 | RP-703 | 6.1 | 6.1 | Corrected | "decrease key", "stop pushbutton" | SLIDE − and NORMAL STOP | C-203 screen |   |
| E-44 | RP-703 | 6.4 | 6.4 | Corrected | RM-12 | LP-30, Control of Hazardous Energy (Lockout/Tagout) | RM-12 withdrawn June 2024; ED-100 Section 9.1 |   |
| E-45 | RP-703 | 6.9 | 6.7b to 6.7e | Moved | Close vent, remove plug, drain housing: written as a note after the PI-203 check. | Done before the PI-203 check in 6.8. | Draft 6.9 says "Prior to the reading in step 6.8"; ED-100 Sections 2.2 and 4.3. Step 6.8 is a Maintrak hold point and keeps its number |   |
| E-46 | RP-703 | 6.10 | 6.9, 6.10 | Moved | Cover and element removed in one step. | 6.9 removes the cover. 6.10 removes the element. | ED-100 Section 4.2. Uses the number freed by the move above |   |
| E-47 | RP-703 | 6.11 | 6.10a, 6.11b, 6.11c | Changed | "cover O-ring shall be lubricated ... and replaced" | Remove the used O-ring. Lubricate and install a new one, HK-4472. | Parts sheet: one-time use, in box with HK-4471. Maintrak CS-703-07: "New element and O-ring in" |   |
| E-48 | RP-703 | 6.12 | 6.12 | Changed | Cover "shall be replaced" | Reinstall the cover and bolts. | Parts sheet: cover not stocked, bolts reuse |   |
| E-49 | RP-703 | 6.14 | 6.14b, 4 | Changed, added | Drain plug "shall be replaced" | Reinstall the plug with a new copper washer, HK-4481. Washer added to Section 4. | Parts sheet: plug reuse; washer one-time use, order separately | Q-13 |
| E-50 | RP-703 | 7.2 | 7.2b | Corrected | Leak found: isolate and vent "as described in step 6.10" | Repeat steps 6.6, 6.7 and 6.8 | 6.6 isolates, 6.7 vents and drains, 6.8 checks for 0. 6.10 does none of these |   |
| E-51 | RP-703 | 7.7 | 7.7b | Corrected | "time recorded in step 6.1" | Step 6.2 | 6.2 records the stop time |   |
| E-52 | RP-703 | 7.7, 7.8 | 7.7a, 7.8b | Changed | "the limit stated in Section 2" | The values, in both units. | ED-100 Section 8.3 |   |
| E-53 | RP-703 | - | 7.8, note | Added | - | Note: with PI-231 in vacuum, 30 psig at PI-204 meets the limit. | Arithmetic from the limit. PI-231 normally shows about 5 in. Hg vacuum |   |
| E-54 | RP-703 | 2 | 2 and steps | Changed | Metric units only, bar. | US first, kPa and SI in parentheses. See the Conversions sheet. | ED-100 Section 8; comment 14 not accepted |   |
| E-55 | RP-703 | 2 | 2 | Changed | Suction pressure 0.7 bar absolute. | 9 in. Hg vacuum (70 kPa absolute). | ED-100 Section 8.1. The C-203 screen reads PI-231 in in. Hg vacuum |   |
| E-56 | RP-703 | 2 | 2 | Changed | Oil temperature 17 °C above saturated discharge. | 31 °F (17 °C) above. A difference, so no 32 is added. | Temperature difference, not a temperature |   |

… (6 more rows in the original file)

**Sheet: Maintrak**

| RP-700 Rev. 0: Maintrak change for Deborah Parker |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One item changes. The next scheduled load is June 1, 2026, after the April 27 effective date, so it has to go in off cycle. |   |   |   |   |   |   |
| Timing: an off-cycle change takes 5 working days. Counting April 20 to 24, the request and Betty's OK have to reach Deborah by Friday, April 17. If it goes in on Monday, April 20, it may not be loaded before April 27. |   |   |   |   |   |   |
| Until it is loaded, the check sheet asks for the DS-14 lockout at step 5.4. That stops the fans before the pump-out, and nothing prompts the lockout at 6.7. Do not use RP-702 Rev. 0 with the old check sheet. |   |   |   |   |   |   |
| "Betty" in comment 18 is taken to be B. Scott, PSM coordinator. |   |   |   |   |   |   |
| Item ID | Procedure | Old step | New step | Type | Item text | Change to make |
| CS-702-03 | RP-702 | 5.4 | 6.7 | SIGNOFF | Fan disconnect DS-14 locked out | Change the step number from 5.4 to 6.7. Keep the item text. The action is sub-step 6.7d. In sheet order it now falls after CS-702-07 (6.6) and before CS-702-08 (6.8). Step 5.4 stays in RP-702 as "Not used". |
| Approval to change off cycle |   |   |   |   |   |   |
| Role |   | Name |   | Date | Signature or email reference |   |
| PSM coordinator OK |   |   |   |   |   |   |
| Loaded in Maintrak |   |   |   |   |   |   |
| All 34 items checked against Rev. 0 |   |   |   |   |   |   |
| Item ID | Procedure | Old step | New step | Type | Item text | Result |
| CS-701-01 | RP-701 | 5.2 | 5.2 | READING | OP-201 pressure and temperature before start | No change. |
| CS-701-02 | RP-701 | 5.5 | 5.5 | SIGNOFF | PPE on | No change now. Moves only if V. Lynch moves the PPE step (Q-4). |
| CS-701-03 | RP-701 | 6.1 | 6.1 | SIGNOFF | HV-211 closed and locked | No change. |
| CS-701-04 | RP-701 | 6.4 | 6.4 | READING | OP-201 temperature and steady pressure, warm-up complete | No change. |
| CS-701-05 | RP-701 | 6.6 | 6.6 | HOLD | Plug out, hose on, second person in place | No change. The check that HV-214 and HV-215 are closed now comes before it, at 6.5e. |
| CS-701-06 | RP-701 | 6.9 | 6.9 | SIGNOFF | HV-215 and HV-214 closed, drain complete | No change. |
| CS-701-07 | RP-701 | 6.10 | 6.10 | READING | Oil drained, gal | No change. |
| CS-701-08 | RP-701 | 7.2 | 7.2 | SIGNOFF | Plug in, drain and hot-gas valves closed | No change. |
| CS-701-09 | RP-701 | 7.4 | 7.4 | SIGNOFF | Lock off, HV-211 open | No change. |
| CS-702-01 | RP-702 | 5.2 | 5.2 | SIGNOFF | Permit EHS-22 posted | No change. |
| CS-702-02 | RP-702 | 5.3 | 5.3 | READING | Freezer 3 temperature and PI-1402 before start | No change. |
| CS-702-03 | RP-702 | 5.4 | 6.7 | SIGNOFF | Fan disconnect DS-14 locked out | CHANGE. See above. |
| CS-702-04 | RP-702 | 5.6 | 5.6 | SIGNOFF | Portable eyewash staged | No change. |
| CS-702-05 | RP-702 | 6.1 | 6.1 | SIGNOFF | HV-1401 closed and locked | No change. |
| CS-702-06 | RP-702 | 6.4 | 6.4 | READING | PI-1402 and time at end of pump-out | No change. |
| CS-702-07 | RP-702 | 6.6 | 6.6 | HOLD | Stand test | No change. |
| CS-702-08 | RP-702 | 6.8 | 6.8 | HOLD | Clear to open, two initials | No change. Sub-steps around it may change (Q-1). The number stays. |
| CS-702-09 | RP-702 | 6.11 | 6.11 | SIGNOFF | SV-1401 bonnet removed | No change. |
| CS-702-10 | RP-702 | 6.15 | 6.15 | READING | Final bolt values, cover and bonnet | No change. |
| CS-702-11 | RP-702 | 7.2 | 7.2 | SIGNOFF | Leak check at pump pressure | No change. |
| CS-702-12 | RP-702 | 7.5 | 7.5 | SIGNOFF | CP-14 breaker 6 and DS-14 locks removed, closed | No change. |
| CS-702-13 | RP-702 | 7.7 | 7.7 | READING | Freezer 3 temperature and PI-1402 after 1 h | No change. |
| CS-703-01 | RP-703 | 5.2 | 5.2 | SIGNOFF | C-204 on line and holding suction | No change. |
| CS-703-02 | RP-703 | 5.3 | 5.3 | READING | PDI-203 before change | No change. |
| CS-703-03 | RP-703 | 6.2 | 6.2 | READING | C-203 stopped, time | No change. |
| CS-703-04 | RP-703 | 6.4 | 6.4 | SIGNOFF | MCC-2 buckets 7 and 8 open and locked | No change. |
| CS-703-05 | RP-703 | 6.6 | 6.6 | SIGNOFF | HV-233 and HV-234 closed and locked | No change. |
| CS-703-06 | RP-703 | 6.8 | 6.8 | HOLD | PI-203 at zero | No change. The housing is now vented and drained before it, at 6.7. |
| CS-703-07 | RP-703 | 6.11 | 6.11 | SIGNOFF | New element and O-ring in | No change. |
| CS-703-08 | RP-703 | 6.13 | 6.13 | READING | Cover bolt value | No change. |
| CS-703-09 | RP-703 | 7.2 | 7.2 | SIGNOFF | Leak check, cover and plug | No change. |
| CS-703-10 | RP-703 | 7.5 | 7.5 | SIGNOFF | MCC-2 locks removed, closed | No change. |
| CS-703-11 | RP-703 | 7.7 | 7.7 | READING | Oil temperature and time before start | No change. |
| CS-703-12 | RP-703 | 7.9 | 7.9 | READING | Running readings at 15 min | No change. |

**Sheet: Conversions**

| RP-700 Rev. 0: unit conversions |   |   |   |   |
|---|---|---|---|---|
| The source value is the requirement (ED-100 Section 8.2). Conversions are rounded to the nearest value the source precision supports. In three places rounding puts the US value slightly on the wrong side of the metric limit: 25 psi is 1.72 bar, 30 psi is 2.07 bar, 100 °F is 37.8 °C. The metric … |   |   |   |   |
| Procedure | Value | Source (requirement) | Calculated | Shown in Rev. 0 |
| RP-701 | Pressure limit, HV-212 closed | 40 psig | 275.8 kPa | 40 psig (280 kPa) |
| RP-701 | Draining pressure | 15 to 25 psig | 103.4 to 172.4 kPa | 15 to 25 psig (100 to 170 kPa) |
| RP-701 | Minimum temperature to drain | 60 °F | 15.6 °C | 60 °F (16 °C) |
| RP-701 | Maximum temperature | 120 °F | 48.9 °C | 120 °F (49 °C) |
| RP-701 | Warming rate (a difference) | 20 °F per hour | 11.1 °C per hour | 20 °F (11 °C) per hour |
| RP-701 | Oil can; weekly oil total | 5 gal | 18.9 L | 5 gal (19 L) |
| RP-702 | PI-1402 | 0 psig | 0 kPa | 0 psig (0 kPa) |
| RP-702 | Room temperature | 0 °F | -17.8 °C | 0 °F (−18 °C) |
| RP-702 | Strainer cover bolts | 18 to 20 lb-ft | 24.4 to 27.1 N·m | 18 to 20 lb-ft (24 to 27 N·m) |
| RP-702 | Pilot assembly screws | 120 lb-in | 13.6 N·m | 120 lb-in (14 N·m) |
| RP-702 | Bonnet bolts | 25 to 28 lb-ft | 33.9 to 38.0 N·m | 25 to 28 lb-ft (34 to 38 N·m) |
| RP-703 | Filter differential pressure, maximum | 1.7 bar | 24.7 psi | 25 psi (170 kPa) |
| RP-703 | Discharge temperature, maximum | 100 °C | 212 °F | 212 °F (100 °C) |
| RP-703 | Oil above saturated discharge (a difference), minimum | 17 °C | 30.6 °F | 31 °F (17 °C) |
| RP-703 | Oil supply temperature, minimum | 38 °C | 100.4 °F | 100 °F (38 °C) |
| RP-703 | Suction pressure, minimum | 0.7 bar absolute | 9.25 in. Hg vacuum | 9 in. Hg vacuum (70 kPa absolute) |
| RP-703 | Oil pressure above suction, minimum | 2.1 bar | 30.5 psi | 30 psi (210 kPa) |
| RP-703 | Housing pressure in leak check, maximum | 3 bar | 43.5 psig | 44 psig (300 kPa) |
| RP-703 | Cover bolts | 65 to 70 N·m | 47.9 to 51.6 lb-ft | 48 to 52 lb-ft (65 to 70 N·m) |
| RP-703 | Hot oil and housing | 80 °C | 176 °F | 176 °F (80 °C) |
| RP-703 | Torque wrench | 40 to 100 N·m | 29.5 to 73.8 lb-ft | 30 to 74 lb-ft (40 to 100 N·m) |
| RP-703 | Drain pan; oil | 10 L; 1 L | 2.64 gal; 0.26 gal | 2.6 gal (10 L); 0.3 gal (1 L) |

## RP-700\_Rev0\_for\_approval.docx

[Open the file](output/RP-700_Rev0_for_approval.docx) · Word document, 57 KB

Cross Lake Foods, Inc.

Plant 04, Shreveport, LA

RP-700

Refrigeration Procedures

| **Revision**       | 0                                                                                                                                                                             |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effective date** | April 27, 2026                                                                                                                                                                |
| **Process owner**  | Corporate Refrigeration Engineer                                                                                                                                              |
| **Status**         | For approval                                                                                                                                                                  |
| **Open queries**   | **\[Q-1\]** to **\[Q-14\]**, marked where they apply. The questions are in RP-700_edit_log.xlsx, Queries sheet. Do not issue this document to the plant until all are closed. |

| **Procedure** | **Title**                                         |
|---------------|---------------------------------------------------|
| RP-701        | Drain Oil Pot OP-201                              |
| RP-702        | Pump Out EU-14 and Rebuild Solenoid Valve SV-1401 |
| RP-703        | Install a New Oil Filter Element on C-203         |

| **Approved by: Vincent Lynch, Corporate Refrigeration Engineer** | **Signature** | **Date** |
|------------------------------------------------------------------|---------------|----------|
|                                                                  |               |          |

Contents

[RP-701 Drain Oil Pot OP-201 [3](#rp-701-drain-oil-pot-op-201)](#rp-701-drain-oil-pot-op-201)

[1 Purpose and scope [3](#purpose-and-scope)](#purpose-and-scope)

[2 Operating limits [3](#operating-limits)](#operating-limits)

[3 Hazards and PPE [4](#hazards-and-ppe)](#hazards-and-ppe)

[4 Tools, parts and materials [4](#tools-parts-and-materials)](#tools-parts-and-materials)

[5 Preparation [4](#preparation)](#preparation)

[6 Procedure [5](#procedure)](#procedure)

[7 Return to service [6](#return-to-service)](#return-to-service)

[8 Records [6](#records)](#records)

[RP-702 Pump Out EU-14 and Rebuild Solenoid Valve SV-1401 [7](#rp-702-pump-out-eu-14-and-rebuild-solenoid-valve-sv-1401)](#rp-702-pump-out-eu-14-and-rebuild-solenoid-valve-sv-1401)

[1 Purpose and scope [7](#purpose-and-scope-1)](#purpose-and-scope-1)

[2 Operating limits [7](#operating-limits-1)](#operating-limits-1)

[3 Hazards and PPE [7](#hazards-and-ppe-1)](#hazards-and-ppe-1)

[4 Tools, parts and materials [8](#tools-parts-and-materials-1)](#tools-parts-and-materials-1)

[5 Preparation [8](#preparation-1)](#preparation-1)

[6 Procedure [9](#procedure-1)](#procedure-1)

[7 Return to service [10](#return-to-service-1)](#return-to-service-1)

[8 Records [11](#records-1)](#records-1)

[RP-703 Install a New Oil Filter Element on C-203 [12](#rp-703-install-a-new-oil-filter-element-on-c-203)](#rp-703-install-a-new-oil-filter-element-on-c-203)

[1 Purpose and scope [12](#purpose-and-scope-2)](#purpose-and-scope-2)

[2 Operating limits [12](#operating-limits-2)](#operating-limits-2)

[3 Hazards and PPE [13](#hazards-and-ppe-2)](#hazards-and-ppe-2)

[4 Tools, parts and materials [13](#tools-parts-and-materials-2)](#tools-parts-and-materials-2)

[5 Preparation [13](#preparation-2)](#preparation-2)

[6 Procedure [14](#procedure-2)](#procedure-2)

[7 Return to service [15](#return-to-service-2)](#return-to-service-2)

[8 Records [16](#records-2)](#records-2)

#### RP-701 Drain Oil Pot OP-201

| **Number**        | RP-701                           | **Revision**       | 0              |
|-------------------|----------------------------------|--------------------|----------------|
| **Title**         | Drain Oil Pot OP-201             | **Effective date** | April 27, 2026 |
| **Process owner** | Corporate Refrigeration Engineer | **Status**         | For approval   |

##### 1 Purpose and scope

This procedure drains the oil from oil pot OP-201, under low-temperature recirculator V-201 in Engine Room 2.

The compressors always carry over a little oil. Oil is heavier than liquid ammonia, so it sinks to the bottom of V-201 and runs down into OP-201. Oil that is not drained goes out to the freezers with the liquid and coats the inside of the evaporator coils.

Do this job once a week on day shift. Do it sooner if the bare part on the outside of OP-201 reaches about halfway up. Frost shows where there is cold liquid ammonia. The bare part shows where there is oil.

This procedure does not cover OP-202, the intercooler oil pot. OP-202 has different valves and a separate procedure.

##### 2 Operating limits

[TABLE]

##### 3 Hazards and PPE

| **WARNING**                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ammonia can kill you. The level immediately dangerous to life is 300 ppm. A drain that gets out of control in a closed engine room passes that level very quickly. Leave at once if you smell strong ammonia and cannot stop it from where you are standing. |

**To leave:** Go out the east door, activate the break-glass alarm, and go to the muster point.

**Two-person job:** One person drains. The second person stands by the east door with a radio, in sight of the person draining, and has no other duties.

Wear the PPE that EHS-14, Personal Protective Equipment, Ammonia Systems, Table 2, requires for any job that opens ammonia piping or equipment:

• full-face respirator with ammonia cartridges

• butyl or neoprene gauntlet gloves

• chemical splash suit

• rubber boots

**Also for this job:** nothing more.

**When:** Put PPE on at step 5.5. Keep it on until step 7.5 is complete.

##### 4 Tools, parts and materials

| **Item**                                                                                | **Part no.** | **Quantity** |
|-----------------------------------------------------------------------------------------|--------------|--------------|
| Metal oil can with lid, 5 gal (19 L)                                                    | –            | 1            |
| Drain hose, 3/4 in. x 6 ft, with 3/4 in. fitting                                        | HS-0756      | 1            |
| Thread sealant, ammonia service                                                         | TS-400       | 1            |
| Plug, 3/4 in. NPT, forged steel. Needed only if the threads on the old plug are damaged | PL-0750      | 1            |
| Plug wrench                                                                             | –            | 1            |
| Radio                                                                                   | –            | 2            |
| Litmus paper                                                                            | –            | As needed    |
| Cloths                                                                                  | –            | As needed    |
| Lock and tag                                                                            | –            | 1            |
| Form F-701, Oil drain log                                                               | –            | 1            |

##### 5 Preparation

**5.1** Set up the job.

a\. Tell the supervisor that you are draining OP-201. **\[Q-5\]**

b\. Get your second person. The second person stays until the drain is finished and the plug is back in.

**5.2** Read PI-211 and TI-211. Record both on F-701.

**5.3** Look at the frost line on OP-201. If the bare part is less than a quarter of the way up, there is not enough oil to drain:

a\. Record that on F-701.

b\. Stop the job here.

**5.4** Check the engine room.

a\. Make sure emergency exhaust fan EF-2 is running.

b\. Run the eyewash and the safety shower. Make sure both run clear.

c\. Make sure hot-gas header stop valve HV-261 is open. Without it there is no hot gas to warm OP-201.

**5.5** Put on the PPE listed in Section 3.

##### 6 Procedure

**6.1** Close oil pot inlet stop valve HV-211. Lock it out and tag it. This stops more liquid from running down from V-201.

| ***NOTICE***                                                                                                         |
|----------------------------------------------------------------------------------------------------------------------|
| A cheater bar or pipe wrench bends the stem of HV-213, and the valve will not seat. Do not use either one on HV-213. |

**6.2** Start warming OP-201.

a\. Make sure oil pot vent valve HV-212 is open. It stays open the whole time you are warming. If it is closed, pressure builds in OP-201.

b\. Open oil pot hot-gas supply valve HV-213 slightly, 1/4 turn. Hot gas flows through the warming coil.

**6.3** Warm OP-201 for at least 2 hours. **\[Q-4\]** The frost comes off as it warms.

a\. Read TI-211 every 30 minutes and record it on F-701.

b\. If TI-211 rises faster than 20 °F (11 °C) per hour, close HV-213 partway.

c\. If TI-211 goes above 120 °F (49 °C), close HV-213 and let OP-201 stand.

**6.4** Make sure TI-211 reads 60 °F (16 °C) or higher and PI-211 has been steady for 15 minutes. The liquid has then boiled off and oil is left.

a\. If either condition is not met, go back to step 6.3.

b\. When both are met, record TI-211 and PI-211 on F-701.

**6.5** Bring OP-201 to draining pressure.

a\. Close HV-212.

b\. When PI-211 reads between 15 and 25 psig (100 and 170 kPa), close HV-213. **\[Q-8\]**

c\. If PI-211 goes above 25 psig (170 kPa), let some pressure off through HV-212. Close HV-212 again.

d\. If PI-211 goes above 40 psig (280 kPa), open HV-212.

e\. Make sure oil drain stop valve HV-214 and oil drain spring-return valve HV-215 are both closed.

| **DANGER**                                                                                                                                                                                                                           |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| OP-201 is under pressure. If HV-214 or HV-215 is open or leaking when the plug comes out, cold oil and liquid ammonia will hit you in the face and blind you. Do not touch the plug until you have made sure both valves are closed. |

**6.6** Connect the drain hose.

a\. Remove the plug from the outlet of HV-215.

b\. Connect the drain hose.

c\. Put the free end of the hose down in the oil can.

d\. Make sure the second person is at the east door and watching you.

**6.7** Open HV-214 all the way.

**6.8** Pull the lever on HV-215 open slowly and hold it open. **\[Q-2\]** Oil starts to run in a few seconds. The drain takes 10 to 20 minutes.

**6.9** When the oil starts to spit and foam, ammonia is coming and the drain is complete:

a\. Release the lever on HV-215 and let it snap closed.

b\. Close HV-214.

**6.10** Record on F-701 how many gallons of oil you drained.

##### 7 Return to service

**7.1** Plug the drain.

a\. Remove the drain hose.

b\. Clean the threads. If the plug threads are damaged, use a new plug, PL-0750.

c\. Put new thread sealant on the plug and reinstall it.

**7.2** Make sure the plug is tight and HV-214, HV-215 and HV-213 are closed.

**7.3** Open HV-212 slowly. You will hear the pressure equalize. Wait until PI-211 comes down to match PI-201 on V-201.

**7.4** Remove your lock and tag from HV-211. Open HV-211 slowly, all the way.

**7.5** Check for leaks. **\[Q-9\]**

a\. Wet a piece of litmus paper. Hold it at the plug and around HV-214 and HV-215.

b\. If the paper changes color, close HV-211 and call the supervisor.

##### 8 Records

| **Record**                                                | **Where**                                 | **By when**              |
|-----------------------------------------------------------|-------------------------------------------|--------------------------|
| Readings from steps 5.2, 6.3 and 6.4                      | F-701, Oil drain log                      | Before you go home       |
| Gallons drained, step 6.10. Add them to the running total | F-701, Oil drain log                      | Before you go home       |
| Running total over 5 gal (19 L) in one week               | Tell the Corporate Refrigeration Engineer | When the total goes over |

**Used oil:** Put it in the drum marked **Used Oil** in the oil room on the same shift. Never put oil down a floor drain.

#### RP-702 Pump Out EU-14 and Rebuild Solenoid Valve SV-1401

| **Number**        | RP-702                                            | **Revision**       | 0              |
|-------------------|---------------------------------------------------|--------------------|----------------|
| **Title**         | Pump Out EU-14 and Rebuild Solenoid Valve SV-1401 | **Effective date** | April 27, 2026 |
| **Process owner** | Corporate Refrigeration Engineer                  | **Status**         | For approval   |

##### 1 Purpose and scope

This procedure pumps out evaporator EU-14 in Freezer 3 and rebuilds its liquid solenoid valve, SV-1401. Liquid strainer S-1401 is cleaned on the same job because it is open anyway.

Do this job when the yearly Maintrak PM comes due, or when SV-1401 leaks by. It takes two mechanics about 6 hours.

This procedure covers EU-14 only. Other evaporators have their own procedures.

##### 2 Operating limits

[TABLE]

##### 3 Hazards and PPE

| **WARNING**                                                                                                                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The EU-14 fans are on automatic control and can start without warning. The blades can cut off your fingers. Keep both fan guards on unless fan disconnect DS-14 is locked out and tagged. |

| **CAUTION**                                                                             |
|-----------------------------------------------------------------------------------------|
| There is ice on the floor under EU-14. A slip can bruise or sprain. Watch your footing. |

Wear the PPE that EHS-14, Personal Protective Equipment, Ammonia Systems, Table 2, requires for any job that opens ammonia piping or equipment:

• full-face respirator with ammonia cartridges

• butyl or neoprene gauntlet gloves

• chemical splash suit

• rubber boots

**Also for this job:** freezer clothing.

**When:** Put PPE on at step 5.7. Keep it on until step 7.3 is complete.

##### 4 Tools, parts and materials

| **Item**                                                                                                                                 | **Part no.** | **Quantity** |
|------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------|
| Rebuild kit for SV-1401. Contains bonnet gasket S4A-1021, piston seal ring S4A-1033, seat disc S4A-1040 and manual stem packing S4A-1055 | K-S4A-14     | 1            |
| Strainer cover gasket for S-1401. **Not in the kit. Order it separately**                                                                | ST1-21       | 1            |
| Strainer screen, 60 mesh. Needed only if the old screen is torn or plugged                                                               | ST1-60       | 1            |
| Torque wrench, lb-ft (N·m)                                                                                                               | –            | 1            |
| Torque wrench, lb-in (N·m)                                                                                                               | –            | 1            |
| Brass drift                                                                                                                              | –            | 1            |
| Abrasive pad (Scotch-Brite)                                                                                                              | –            | As needed    |
| Clean refrigeration oil                                                                                                                  | –            | As needed    |
| Portable ammonia detector, bump-tested                                                                                                   | –            | 1            |
| Lockout set                                                                                                                              | –            | 2            |
| Spray bottle                                                                                                                             | –            | 1            |
| Lint-free cloths                                                                                                                         | –            | As needed    |
| Portable eyewash                                                                                                                         | –            | 1            |
| Maintrak work order and check sheet                                                                                                      | –            | 1            |
| EHS-22, Ammonia Line Opening Permit                                                                                                      | –            | 1            |

##### 5 Preparation

**5.1** Arrange the job.

a\. Get an EHS-22, Ammonia Line Opening Permit, from the supervisor.

b\. Tell the Freezer 3 dock lead that EU-14 will be down for about 6 hours.

**5.2** Post the permit at EU-14.

**5.3** Read the Freezer 3 room temperature and PI-1402. Record both on the check sheet.

**5.4** Not used.

**5.5** Stop EU-14 from going into defrost.

a\. Look at the EU-14 screen. If EU-14 is in defrost, let the defrost finish and wait 30 more minutes.

b\. Press **DEFROST INHIBIT**.

**5.6** Put the portable eyewash at EU-14. Check it and make sure the seal is intact.

**5.7** Put on the PPE listed in Section 3.

##### 6 Procedure

**6.1** Close liquid stop valve HV-1401. Lock it out and tag it.

**6.2** Start the pump-out. **\[Q-1\]**

a\. Make sure hand expansion valve HV-1402 is open 2 turns.

b\. On the EU-14 screen, press **PUMPDOWN**. SV-1401 closes, suction control valve CV-1403 stays open, and the fans run.

**6.3** Let EU-14 pump out for 45 minutes to 1½ hours. Keep the fans running the whole time.

**Note:** Air across the evaporator coil boils the liquid out. With the fans off, the pump-out takes far longer.

**6.4** When PI-1402 reads 0 psig (0 kPa) or less, record PI-1402 and the time on the check sheet.

**6.5** Close suction stop valve HV-1403. Lock it out and tag it.

**6.6** Do the stand test. **\[Q-7\]**

a\. Wait 15 minutes with HV-1403 closed.

b\. Make sure PI-1402 still reads 0 psig (0 kPa) or less.

c\. If PI-1402 is above 0 psig (0 kPa), remove the lock and tag from HV-1403, open HV-1403, and go back to step 6.3.

**6.7** Isolate EU-14.

a\. Close hot-gas stop valve HV-1404 and defrost return stop valve HV-1405. Lock out and tag both.

b\. Close HV-1402. Lock it out and tag it. **\[Q-1\]**

c\. On the EU-14 screen, press **UNIT OFF**.

d\. Open fan disconnect DS-14. Lock it out and tag it.

e\. Open breaker 6 in control panel CP-14. Lock it out and tag it.

**6.8** Make sure PI-1402 still reads 0 psig (0 kPa) or less. Both mechanics initial the check sheet. **\[Q-1\]**

| **DANGER**                                                                                                                                                                                                                                                        |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Any ammonia left in strainer S-1401 comes out at the cover as liquid. It will burn your skin and eyes, and enough of it in the room will kill you. Stand to the side of the cover, not in front. Keep the bolts in until you are sure that nothing is coming out. |

**6.9** Open S-1401. **\[Q-1\]**

a\. Loosen each strainer cover bolt 1/2 turn, all the way around.

b\. When you are sure that nothing is coming out, remove the bolts and the cover.

**6.10** Clean S-1401 and close it.

a\. Remove the strainer screen and clean it.

b\. Check the screen for tears. If it is torn or plugged, install a new screen, ST1-60. If it is good, reinstall it.

c\. Install a new strainer cover gasket, ST1-21.

d\. Reinstall the cover and the 4 bolts. Tighten to 18 to 20 lb-ft (24 to 27 N·m) in a crisscross pattern.

**6.11** Take SV-1401 apart.

a\. Remove the solenoid coil and hang it clear.

b\. Remove the pilot assembly.

c\. Remove the bonnet bolts and the bonnet.

| ***NOTICE***                                                                                |
|---------------------------------------------------------------------------------------------|
| A nick in the seat bore makes the new seat disc leak by. Keep the brass drift off the bore. |

**6.12** Clean SV-1401 and install the new seat parts.

a\. Remove the piston and the seat disc.

b\. Clean the piston and the bore with the abrasive pad. Wipe them out with a lint-free cloth. **\[Q-13\]**

c\. Install a new piston seal ring, S4A-1033.

d\. Install a new seat disc, S4A-1040.

**6.13** Put the piston and the pilot assembly back.

a\. Coat the piston lightly with clean refrigeration oil.

b\. Reinstall the piston.

c\. Install new manual stem packing, S4A-1055.

d\. Reinstall the pilot assembly. Tighten the screws to 120 lb-in (14 N·m). **\[Q-12\]**

**6.14** Close SV-1401.

a\. Install a new bonnet gasket, S4A-1021.

b\. Reinstall the bonnet and the 6 bolts. Tighten to 25 to 28 lb-ft (34 to 38 N·m) in a crisscross pattern, in 2 passes. **\[Q-11\]**

**6.15** Record the final torque values for the strainer cover bolts and the bonnet bolts on the check sheet.

**6.16** Reinstall the solenoid coil on SV-1401 and reconnect its leads.

##### 7 Return to service

**7.1** Get EU-14 ready for pressure.

a\. Remove all tools and cloths.

b\. Turn the manual lift stem on SV-1401 all the way down. Down is automatic operation. **\[Q-1\]**

**7.2** Check for leaks at pump pressure.

a\. Remove the lock and tag from HV-1401. Open HV-1401 slightly, 1/4 turn. This puts pump pressure on S-1401 and the body of SV-1401.

b\. Check the strainer cover, bonnet, pilot assembly and manual lift stem with the portable ammonia detector.

c\. If you find a leak, close HV-1401, lock it out and tag it, and call the supervisor.

**7.3** If there are no leaks, open HV-1401 all the way.

**7.4** Open the other valves.

a\. Remove the lock and tag from HV-1402. Open HV-1402 2 turns.

b\. Remove the lock and tag from HV-1403. Open HV-1403 slowly.

c\. Remove the locks and tags from HV-1404 and HV-1405. Open both.

d\. Make sure hot-gas header stop valve HV-261 is open. If it is closed, EU-14 will not defrost.

**Note:** Air left in the body of SV-1401 goes to the purger. You do not need to do anything.

**7.5** Restore power. Each person removes only their own locks and tags.

a\. Remove the lock and tag from CP-14 breaker 6. Close breaker 6.

b\. Remove the lock and tag from DS-14. Close DS-14.

**7.6** On the EU-14 screen, put EU-14 back in service.

a\. Turn off **DEFROST INHIBIT**.

b\. Press **AUTO**. SV-1401 opens and the fans start.

**7.7** After 1 hour, read the Freezer 3 room temperature and PI-1402. Record both on the check sheet and compare them with the readings from step 5.3.

##### 8 Records

| **Record**                                                                                                        | **Where**                     | **By when**                   |
|-------------------------------------------------------------------------------------------------------------------|-------------------------------|-------------------------------|
| Readings from steps 5.3, 6.4, 6.15 and 7.7                                                                        | Maintrak check sheet          | To be confirmed. **\[Q-14\]** |
| Kit number, final torque values and condition of the old parts. Say so if the seat was cut or the screen was torn | Maintrak work order. Close it | To be confirmed. **\[Q-14\]** |
| Closed permit, EHS-22, Ammonia Line Opening Permit                                                                | Return it to the supervisor   | To be confirmed. **\[Q-14\]** |

**Old parts:** Put them in scrap metal when they no longer smell of ammonia.

#### RP-703 Install a New Oil Filter Element on C-203

| **Number**        | RP-703                                    | **Revision**       | 0              |
|-------------------|-------------------------------------------|--------------------|----------------|
| **Title**         | Install a New Oil Filter Element on C-203 | **Effective date** | April 27, 2026 |
| **Process owner** | Corporate Refrigeration Engineer          | **Status**         | For approval   |

##### 1 Purpose and scope

This procedure takes low-stage screw compressor C-203 off line, installs a new element in oil filter FLT-203, and puts C-203 back on line.

Do this job when PDI-203 reaches the limit in Section 2, or 4,000 running hours after the last new element, whichever comes first.

This procedure does not cover C-204, which has duplex oil filters.

##### 2 Operating limits

The compressor manufacturer states these limits in metric units. The US values are rounded conversions.

[TABLE]

##### 3 Hazards and PPE

| **DANGER**                                                                                                                                                                                                                                   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C-203 is under automatic sequence control and the motor can start without warning. The motor terminals carry 480 volts. Contact with the coupling or a live terminal will kill you. Keep clear of both until steps 6.4 and 6.5 are complete. |

| **CAUTION**                                                                                                                      |
|----------------------------------------------------------------------------------------------------------------------------------|
| The oil and the filter housing can be as hot as 176 °F (80 °C) after C-203 has run. Contact burns the skin. Keep your gloves on. |

**Ammonia:** Hazard statement to be confirmed. **\[Q-10\]**

Wear the PPE that EHS-14, Personal Protective Equipment, Ammonia Systems, Table 2, requires for any job that opens ammonia piping or equipment:

• full-face respirator with ammonia cartridges

• butyl or neoprene gauntlet gloves

• chemical splash suit

• rubber boots

**Also for this job:** hearing protection. Gloves must also be oil-resistant.

**When:** Put PPE on at step 5.4. **\[Q-10\]**

##### 4 Tools, parts and materials

| **Item**                                                               | **Part no.** | **Quantity**           |
|------------------------------------------------------------------------|--------------|------------------------|
| Oil filter element. Comes with a new cover O-ring, HK-4472, in the box | HK-4471      | 1                      |
| Copper washer for the drain plug. **Order it separately** **\[Q-13\]** | HK-4481      | 1                      |
| Oil, Halvorsen H-68, clean, 0.3 gal (1 L)                              | OIL-H68-5G   | From 5 gal (19 L) pail |
| Torque wrench, 30 to 74 lb-ft (40 to 100 N·m)                          | –            | 1                      |
| Drain pan, 2.6 gal (10 L)                                              | –            | 1                      |
| Lint-free cloths                                                       | –            | As needed              |
| Portable ammonia detector                                              | –            | 1                      |
| Lockout set                                                            | –            | 2                      |
| Form F-703, Compressor service record                                  | –            | 1                      |

##### 5 Preparation

**5.1** Arrange the job. **\[Q-5\]**

a\. Tell the supervisor that you are taking C-203 off line.

b\. Confirm with the supervisor that low-stage screw compressor C-204 is available.

**5.2** Put C-204 on line.

a\. Start C-204 and load it.

b\. Read PI-201 on V-201. Make sure C-204 is holding suction pressure.

**5.3** Read PDI-203, the differential pressure across FLT-203. Record it on F-703.

**5.4** Put on the PPE listed in Section 3.

##### 6 Procedure

**6.1** Stop C-203. **\[Q-3\]**

a\. On the C-203 screen, press **SLIDE −** until **SLIDE VALVE** is at its minimum.

b\. Press **NORMAL STOP**.

**6.2** Look at the coupling guard. When the coupling has stopped turning, record the time on F-703.

**6.3** Close compressor suction stop valve HV-231 and compressor discharge stop valve HV-232. Lock out and tag both.

**6.4** Isolate the motors under LP-30, Control of Hazardous Energy (Lockout/Tagout).

a\. Open the main motor disconnect, MCC-2 bucket 7. Lock it out and tag it.

b\. Open the oil pump disconnect, MCC-2 bucket 8. Lock it out and tag it.

**6.5** Try to start C-203 to prove that it is isolated.

a\. On the C-203 screen, press **START**. Make sure C-203 does not start.

b\. Press **NORMAL STOP**.

**6.6** Close oil filter inlet valve HV-233 and oil filter outlet valve HV-234. Lock out and tag both.

**6.7** Vent and drain the housing of FLT-203.

a\. Open oil filter vent valve HV-235 slowly. Ammonia vapor goes to the low-temperature suction header.

b\. When the vapor is released, close HV-235. **\[Q-10\]**

c\. Put the drain pan under oil filter drain valve HV-236.

d\. Remove the drain plug from below HV-236.

e\. Open HV-236. Leave it open until the oil stops flowing.

**Note:** The vent alone cannot bring the housing to 0 psig (0 kPa), because the suction header is normally under vacuum.

**6.8** Make sure PI-203 reads 0 psig (0 kPa).

**6.9** Remove the filter cover.

a\. Loosen the cover bolts evenly, then remove them.

b\. Remove the cover.

**6.10** Remove the used element.

a\. Remove the used element and put it in the drain pan. Remove the used cover O-ring.

b\. Wipe the housing clean.

| ***NOTICE***                                                                                          |
|-------------------------------------------------------------------------------------------------------|
| Any oil other than Halvorsen H-68 forms sludge and wears the bearings early. Use only Halvorsen H-68. |

**6.11** Install the new element and O-ring.

a\. Install a new element, HK-4471.

b\. Lubricate a new cover O-ring, HK-4472, with clean H-68 oil.

c\. Install the new O-ring.

| ***NOTICE***                                                                                               |
|------------------------------------------------------------------------------------------------------------|
| Overtightening distorts the filter cover and damages the O-ring groove. Do not go above 52 lb-ft (70 N·m). |

**6.12** Reinstall the cover and the 8 bolts. Tighten to 48 to 52 lb-ft (65 to 70 N·m) in a crisscross pattern.

**6.13** Record the final torque value on F-703.

**6.14** Close the drain.

a\. Close HV-236.

b\. Reinstall the drain plug with a new copper washer, HK-4481. **\[Q-13\]**

##### 7 Return to service

**7.1** Put pressure on the housing of FLT-203.

a\. Remove the lock and tag from HV-233.

b\. Open HV-233 slightly, 1/4 turn. Do not let PI-203 go above 44 psig (300 kPa).

**7.2** Check for leaks.

a\. Check the cover and the drain plug with the portable ammonia detector.

b\. If you find a leak, go back and repeat steps 6.6, 6.7 and 6.8.

**7.3** Put FLT-203 back on line.

a\. Open HV-233 all the way.

b\. Remove the lock and tag from HV-234. Open HV-234 all the way.

**7.4** Open the compressor stop valves in this order.

a\. Remove the lock and tag from HV-232. Open HV-232 all the way.

b\. Remove the lock and tag from HV-231. Open HV-231 all the way.

**7.5** Restore power. Each person removes only their own locks and tags.

a\. Remove the lock and tag from MCC-2 bucket 7. Close the disconnect.

b\. Remove the lock and tag from MCC-2 bucket 8. Close the disconnect.

**7.6** Make sure the oil heater is energized.

**7.7** Wait until C-203 is ready to start.

a\. Wait until TI-204 is at least 31 °F (17 °C) above **SAT DISCH TEMP** on the C-203 screen.

b\. Make sure at least 20 minutes have passed since the time recorded in step 6.2.

c\. Record TI-204 and the time on F-703.

**7.8** Start C-203.

a\. On the C-203 screen, press **START**.

b\. Within 30 seconds, make sure PI-204 is at least 30 psi (210 kPa) above PI-231.

c\. If it is not, press **NORMAL STOP** immediately. Do not restart C-203 until the cause is known.

**Note:** When PI-231 shows a vacuum, a PI-204 reading of 30 psig (210 kPa) or more meets the limit.

**7.9** After C-203 has run for 15 minutes, read PDI-203, TI-203 and TI-205. Record all three on F-703. **\[Q-3\]**

##### 8 Records

| **Record**                                       | **Where**                        | **By when**                   |
|--------------------------------------------------|----------------------------------|-------------------------------|
| Readings from steps 5.3, 6.2, 6.13, 7.7 and 7.9  | F-703, Compressor service record | To be confirmed. **\[Q-14\]** |
| C-203 running hours when the new element went in | F-703, Compressor service record | To be confirmed. **\[Q-14\]** |
| Work order                                       | Close it in Maintrak             | To be confirmed. **\[Q-14\]** |

**Used oil and element:** Take both to the oil room. Put the used oil in the drum marked **Used Oil**.
