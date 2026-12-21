# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AV12\_test\_workbook.xlsx

[Open the file](output/AV12_test_workbook.xlsx) · Excel workbook, 485 KB

**Sheet: Start here**

| AV12 test workbook |   |   |   |   |
|---|---|---|---|---|
| Tests autoverification ruleset v12 (RS-AV-12) on LIS 8.5 in TEST, then in PROD on go-live morning. Follows SOP-IT-017 rev 5. Prepared by G. Castillo, 12 June 2026. |   |   |   |   |
| The evenings |   |   |   |   |
|   | Tue 16 June | Tue 23 June | What | Takes |
| Who | Jose Duncan | Albert Willis | The 16th is a practice run on the settings as they are today. The 23rd is the acceptance run. |   |
|   | 18:00 | 18:00 | Start-up: load tables, tick the settings, connect the simulator | 35 min |
|   | 18:35 | 18:35 | Cases 1 to 42 | 84 min |
|   | 19:59 | 19:59 | Cases 43 and 44, with three QC changes | 22 min |
|   | 20:21 | 20:21 | Cases 45 to 55 | 22 min |
|   | 20:43 | 20:43 | Replay of the May extract | 26 min |
|   | 21:09 | 21:09 | Close-out | 25 min |
|   | 21:34 | 21:34 | Done. 26 minutes to spare before the 22:00 hard stop |   |
| Thursday 18 June is not ours. Billing has it. The times use the figures in the TEST instance notes: 2 minutes a case, 6 minutes a QC change. |   |   |   |   |
| How to run a case |   |   |   |   |
| 1 | Go to the run tab for your evening and work down it in order. Yellow cells are yours to fill in. Nothing else needs typing. |   |   |   |
| 2 | The blue line gives the patient, the specimen number and the collection date and time. Enter them exactly. If the simulator wants specimen numbers in another form, write the one you used in Notes. |   |   |   |
| 3 | Type the TYPE row into the simulator, with DIL, H, I, L and the tube flag from the right-hand columns. Gray cells are tests you do not send. A blank DIL means not diluted. The value is always the final value, also when DIL is 5. If there is a FLAG row, put that flag on that test. |   |   |   |
| 4 | Send it once. Open the specimen and read the audit line for each test. |   |   |   |
| 5 | In the SEEN row pick what each test shows: RELEASE, or the code that held it. Use the list in the cell. |   |   |   |
| 6 | Look in the queues named on the right. If every held test is in the queue shown, enter Y. If not, enter N and say where it was in Notes. |   |   |   |
| 7 | The Result column fills itself in. If it says NO MATCH, leave it. Do not send the case again and do not change anything in TEST. Carry on with the next case. |   |   |   |
| 8 | Only if you typed something different from the TYPE row: enter V in the Void column, say what you typed in Notes, and send the case again on a spare line at the bottom of the tab. |   |   |   |
| 9 | If the screen shows something that is not in the list, leave that cell blank and write it in Notes. It will count as NO MATCH. |   |   |   |
| Example, case 3 on the run tabs |   |   |   |   |
| NA 120.4 prints as 120, which is critical. EXPECT says CRIT, so NA should be in the Call queue. On 23 June you should see CRIT. On 16 June the TONIGHT row says RELEASE, because the setting is still wrong. If RELEASE is what you see on the 16th, pick RELEASE and the Result says KNOWN FAULT. That is … |   |   |   |   |
| The codes |   |   |   |   |
| Code | Rule | Queue | Means |   |
| RELEASE | none | none | Went out without a technologist |   |
| QC | R10 | Recollect | QC for that test is not in control |   |
| FLAG | R20 | Recollect | The analyzer sent a flag that holds |   |
| HIL | R30 | Recollect | Hemolysis, icterus or lipemia index over the limit for that test |   |
| AMR | R40 | Call | Outside the measuring range |   |
| CRIT | R50 | Call | Critical value |   |
| LIM | R60 | Review | Outside the autoverification limits |   |
| DELTA | R70 | Review | Changed too much from the last verified result |   |
| WBIT | R80 | Recollect | Two or more DELTA holds on the tube, so the rest of it is held too |   |
| AGAP | R85 | Review | Anion gap below 3 or above 20. Holds NA, CL and CO2 |   |
| "Recollect" here is the queue the LIS calls Recollect / rerun. |   |   |   |   |
| Checked against RS-AV-12 and LAB-POL-009 before the first run (SOP 5.11) |   |   |   |   |
| Quality reviewer, signature and date |   |   |   |   |
| What is in this workbook |   |   |   |   |
| Settings | Every engine setting, what it must read each evening and in PROD, and what changes if Dr. Wong decides differently |   |   |   |
| Run 16 Jun | 55 cases, practice run |   |   |   |
| Run 23 Jun | The same 55 cases, acceptance run |   |   |   |
| Replay | What the May replay should give |   |   |   |
| PROD 28 Jun | Go-live morning, step by step, with five check cases |   |   |   |
| Old 48 cases | What happens to each case in the rev 4 pack, and why |   |   |   |
| Coverage, limits | Each limit against the cases that test it |   |   |   |
| Coverage, rules | Each rule and setting against the cases that test it, and what is not covered |   |   |   |
| Incidents | The incident log sorted by real cause |   |   |   |
| Replay lines | All 3,050 May results with the expected answer. Paste the replay output in to compare |   |   |   |

**Sheet: Settings**

| Settings to check |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tick each line against the ENG-SET print at start-up. One line different means stop. These settings belong to each instance and are not in the .rtx file. |   |   |   |   |   |   |   |   |
| Setting | 8.5 default | 16 June | 23 June and PROD | Differs from default | Tick 16 Jun | Tick 23 Jun | Tick 28 Jun | Note |
| AGAP\_ENABLE | N | Y | Y | Yes |   |   |   | Turns on the anion gap rule R85. The upgrade switches it off. |
| AUDIT\_DETAIL | Y | Y | Y |   |   |   |   | Needed to see the rule code. |
| CMP\_BASIS\_R40 | RAW | RAW | RAW |   |   |   |   | RS-AV-12 says "the reading", so the value as received. |
| CMP\_BASIS\_R50 | RAW | RAW | REPORTED | Yes |   |   |   | LAB-POL-009 says a value is critical when the printed value is at or past the limit. RAW is the known fault on 16 June. |
| CMP\_BASIS\_R60 | RAW | RAW | REPORTED | Yes |   |   |   | Recommended. "A result at the limit passes", and the bench sees the printed value. Waits for Dr. Wong. |
| CMP\_BASIS\_R70 | RAW | RAW | REPORTED | Yes |   |   |   | Recommended, for the same reason. Waits for Dr. Wong. |
| DELTA\_PRIOR | LAST\_VERIFIED | LAST\_VERIFIED | LAST\_VERIFIED |   |   |   |   |   |
| DELTA\_WINDOW\_H | 72 | 168 | 168 | Yes |   |   |   | The upgrade puts it back to 72. |
| EVAL\_STOP | FIRST | FIRST | FIRST |   |   |   |   |   |
| HOLD\_MSG\_LANG | not listed | EN | EN |   |   |   |   | The release notes give no default. Does not affect dispositions. |
| MODE | LIVE | LIVE | LIVE in TEST<br>SHADOW in PROD | Yes |   |   |   | LIVE is needed in TEST so that released results file as verified. PROD starts in SHADOW, see the PROD tab. |
| QUEUE\_CALL\_MIN | 60 | 30 | 30 | Yes |   |   |   | 30 minutes is the policy limit for the phone call. The upgrade puts it back to 60. |
| ROUND\_MODE | HALF\_UP | HALF\_UP | HALF\_UP |   |   |   |   |   |
| RULESET\_ACTIVE | not listed | AV12 | AV12 | Yes |   |   |   | The release notes give no default. Has to be set in PROD. |
| WBIT\_MIN\_DELTA | 2 | 2 | 2 |   |   |   |   |   |
| Rule tables (limits, index limits, delta limits, flags) |   |   |   |   |   |   |   |   |
| Compared 12 June |   | The v12 tables file matches RS-AV-12 sections 4 and 5 on every figure, and LAB-POL-009 rev 6 on every critical limit. The two hemolysis limits are the only index changes from v11. The delta limits have not changed. |   |   |   |   |   |   |
| Still to do |   | The table sheet is headed DRAFT BUILD. Aisha reissues it as final, with the .rtx checksum and the settings above, for the second signature. |   |   |   |   |   |   |
| .rtx checksum, TEST, 23 June start-up |   |   |   |   |   |   |   |   |
| .rtx checksum, TEST, 23 June close-out |   |   |   |   |   |   |   |   |
| .rtx checksum, PROD, 28 June |   |   |   |   |   |   |   |   |
| Sentence to add to RS-AV-12 section 2, if Dr. Wong agrees |   |   |   |   |   |   |   |   |
| R50, R60 and R70 compare the result as it prints, rounded half up to the reporting step. R40 and R85 use the value as received from the analyzer. |   |   |   |   |   |   |   |   |
| If Dr. Wong leaves R60 or R70 on the value as received |   |   |   |   |   |   |   |   |
| Only these expected results change. Cases 3 and 12, the critical ones, do not depend on this choice. |   |   |   |   |   |   |   |   |
| R60 stays RAW | Case 6 | K CL CO2 BUN CRE CA ALB become LIM |   |   |   |   |   |   |
| R60 stays RAW | Case 9 | NA CL CRE CA ALB TBIL become LIM |   |   |   |   |   |   |
| R60 stays RAW | Case 20 | BUN becomes LIM |   |   |   |   |   |   |
| R70 stays RAW | Case 51 | NA K CO2 CA ALB become DELTA; CL GLU BUN CRE MG ALT TBIL become WBIT |   |   |   |   |   |   |
| R60 stays RAW | May replay | Six more results held with LIM. They are marked on the Replay tab. |   |   |   |   |   |   |

**Sheet: Run 16 Jun**

| Tuesday 16 June 2026   Cases to run   Jose Duncan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Practice run on TEST as it is set today. It finds faults while there is still a week to fix them. It cannot be the acceptance run, because a setting changes after it.<br>Some cases have an orange TONIGHT row. The setting is known to be wrong there, and TONIGHT is what should come back. Write what … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run by |   |   |   |   |   |   |   | Start-up checks passed (Y/N) |   |   |   |   |   |   |   |
| Match |   | 0 | Known fault |   | 0 |   | No match |   | 0 |   | Void |   | 0 |   | Still to do |
| Case<br>Start |   | NA | K | CL | CO2 | GLU | BUN | CRE | CA | MG | ALB | ALT | TBIL | DIL | H |
| Start-up, 18:00 to 18:35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:00 | Take the instance. Check that nobody from billing or interfaces is still in TEST. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:05 | Load the AV12 tables. These are the tables built on 3 June. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:20 | Print ENG-SET (landscape). Tick all 15 lines against the Settings tab, column "16 June". If one is different, stop and call Gary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:30 | Connect the simulator. Set QC status to in control for all 12 tests if it is not already. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | ZZAV001     AV12-A-01     Collected 2026-06-01 08:00 |   |   |   |   |   |   |   | Normal panel |   |   |   |   | Proves the simulator is connected. Nothing should be held. Cases 30 to 32 compare against this one, so do not skip it. |   |
| 18:35 | TYPE | 140 | 4.2 | 102 | 26 | 95 | 20 | 1 | 9.4 | 2 | 4 | 25 | 0.6 |   | 0 |
|   | EXPECT | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | ZZAV003     AV12-A-02     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical low, exactly at the limit |   |   |   |   | Each value is the critical value itself. All six go to Call. Look at the timer on the Call queue: it should start at 30 minutes. |   |
| 18:37 | TYPE | 120 | 2.8 |   | 10 | 50 |   |   | 6.5 | 1 |   |   |   |   | 0 |
|   | EXPECT | CRIT | CRIT |   | CRIT | CRIT |   |   | CRIT | CRIT |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | ZZAV004     AV12-A-03     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical low, prints at the limit |   |   |   |   | These print as 120, 2.8, 10, 50, 6.5 and 0.9. The policy goes by what prints, so all are critical. |   |
| 18:39 | TYPE | 120.4 | 2.84 |   | 10.4 | 50.4 |   |   | 6.54 | 0.9 |   |   |   |   | 0 |
|   | EXPECT | CRIT | CRIT |   | CRIT | CRIT |   |   | CRIT | CRIT |   |   |   |   |   |
|   | TONIGHT | RELEASE | LIM |   | LIM | RELEASE |   |   | LIM | CRIT |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | ZZAV005     AV12-A-04     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just above critical low |   |   |   |   | These print as 121, 2.9, 11, 51, 6.6 and 1.1. None is critical. K, CO2 and CA are still below the auto limit. |   |
| 18:41 | TYPE | 120.5 | 2.85 |   | 10.5 | 50.5 |   |   | 6.55 | 1.1 |   |   |   |   | 0 |
|   | EXPECT | RELEASE | LIM |   | LIM | RELEASE |   |   | LIM | RELEASE |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | ZZAV006     AV12-A-05     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Low auto limit, exactly at it |   |   |   |   | A result at the limit passes. |   |
| 18:43 | TYPE |   | 3 | 85 | 15 |   | 5 | 0.3 | 7.5 |   | 2 |   |   |   | 0 |
|   | EXPECT |   | RELEASE | RELEASE | RELEASE |   | RELEASE | RELEASE | RELEASE |   | RELEASE |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | ZZAV007     AV12-A-06     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Low auto limit, prints at it |   |   |   |   | These print as 3.0, 85, 15, 5, 0.30, 7.5 and 2.0, which is at the limit, so they pass. |   |
| 18:45 | TYPE |   | 2.95 | 84.5 | 14.5 |   | 4.5 | 0.295 | 7.45 |   | 1.95 |   |   |   | 0 |
|   | EXPECT |   | RELEASE | RELEASE | RELEASE |   | RELEASE | RELEASE | RELEASE |   | RELEASE |   |   |   |   |
|   | TONIGHT |   | LIM | LIM | LIM |   | LIM | LIM | LIM |   | LIM |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | ZZAV008     AV12-A-07     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just below low auto limit |   |   |   |   | These print one step below the limit (2.9, 84, 14, 4, 0.29, 7.4, 1.9). |   |
| 18:47 | TYPE |   | 2.94 | 84.4 | 14.4 |   | 4.4 | 0.294 | 7.44 |   | 1.94 |   |   |   | 0 |
|   | EXPECT |   | LIM | LIM | LIM |   | LIM | LIM | LIM |   | LIM |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | ZZAV009     AV12-A-08     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | High auto limit, exactly at it |   |   |   |   | A result at the limit passes. |   |
| 18:49 | TYPE | 155 |   | 120 |   |   |   | 5 | 11.5 | 3.5 | 5.5 | 300 | 5 |   | 0 |
|   | EXPECT | RELEASE |   | RELEASE |   |   |   | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | ZZAV010     AV12-A-09     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | High auto limit, prints at it |   |   |   |   | These print as 155, 120, 5.00, 11.5, 5.5 and 5.0, which is at the limit, so they pass. |   |
| 18:51 | TYPE | 155.4 |   | 120.4 |   |   |   | 5.004 | 11.54 |   | 5.54 |   | 5.04 |   | 0 |
|   | EXPECT | RELEASE |   | RELEASE |   |   |   | RELEASE | RELEASE |   | RELEASE |   | RELEASE |   |   |
|   | TONIGHT | LIM |   | LIM |   |   |   | LIM | LIM |   | LIM |   | LIM |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | ZZAV011     AV12-A-10     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just above high auto limit |   |   |   |   | These print one step above the limit (156, 121, 5.01, 11.6, 3.6, 5.6, 301, 5.1). |   |
| 18:53 | TYPE | 155.5 |   | 120.5 |   |   |   | 5.005 | 11.55 | 3.6 | 5.55 | 301 | 5.05 |   | 0 |
|   | EXPECT | LIM |   | LIM |   |   |   | LIM | LIM | LIM | LIM | LIM | LIM |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | ZZAV012     AV12-A-11     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just below critical high |   |   |   |   | These print as 159, 5.9, 39, 9.99, 12.9, 4.8 and 14.9. None is critical. K and CO2 are inside the auto limit. |   |
| 18:55 | TYPE | 159.4 | 5.94 |   | 39.4 |   |   | 9.994 | 12.94 | 4.8 |   |   | 14.94 |   | 0 |
|   | EXPECT | LIM | RELEASE |   | RELEASE |   |   | LIM | LIM | LIM |   |   | LIM |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | ZZAV013     AV12-A-12     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical high, prints at the limit |   |   |   |   | These print as 160, 6.0, 40, 10.00, 13.0, 4.9 and 15.0. The policy goes by what prints, so all are critical. |   |
| 18:57 | TYPE | 159.5 | 5.95 |   | 39.5 |   |   | 9.995 | 12.95 | 4.9 |   |   | 14.95 |   | 0 |

… (252 more rows and more columns in the original file)

**Sheet: Run 23 Jun**

| Tuesday 23 June 2026   Cases to run   Albert Willis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Acceptance run. Same cases as 16 June, on new patients, after the setting is corrected. Every result has to match the EXPECT row, first time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run by |   |   |   |   |   |   |   | Start-up checks passed (Y/N) |   |   |   |   |   |   |   |
| Match |   | 0 | Known fault |   | 0 |   | No match |   | 0 |   | Void |   | 0 |   | Still to do |
| Case<br>Start |   | NA | K | CL | CO2 | GLU | BUN | CRE | CA | MG | ALB | ALT | TBIL | DIL | H |
| Start-up, 18:00 to 18:35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:00 | Take the instance. Check that nobody from billing or interfaces is still in TEST. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:05 | Load the AV12 tables. Export them to an .rtx file and check the checksum against the signed table sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:20 | Print ENG-SET (landscape). Tick all 15 lines against the Settings tab, column "23 June and PROD". If one is different, stop and call Gary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18:30 | Connect the simulator. Set QC status to in control for all 12 tests if it is not already. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | ZZAV019     AV12-B-01     Collected 2026-06-01 08:00 |   |   |   |   |   |   |   | Normal panel |   |   |   |   | Proves the simulator is connected. Nothing should be held. Cases 30 to 32 compare against this one, so do not skip it. |   |
| 18:35 | TYPE | 140 | 4.2 | 102 | 26 | 95 | 20 | 1 | 9.4 | 2 | 4 | 25 | 0.6 |   | 0 |
|   | EXPECT | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | ZZAV021     AV12-B-02     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical low, exactly at the limit |   |   |   |   | Each value is the critical value itself. All six go to Call. Look at the timer on the Call queue: it should start at 30 minutes. |   |
| 18:37 | TYPE | 120 | 2.8 |   | 10 | 50 |   |   | 6.5 | 1 |   |   |   |   | 0 |
|   | EXPECT | CRIT | CRIT |   | CRIT | CRIT |   |   | CRIT | CRIT |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | ZZAV022     AV12-B-03     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical low, prints at the limit |   |   |   |   | These print as 120, 2.8, 10, 50, 6.5 and 0.9. The policy goes by what prints, so all are critical. |   |
| 18:39 | TYPE | 120.4 | 2.84 |   | 10.4 | 50.4 |   |   | 6.54 | 0.9 |   |   |   |   | 0 |
|   | EXPECT | CRIT | CRIT |   | CRIT | CRIT |   |   | CRIT | CRIT |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | ZZAV023     AV12-B-04     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just above critical low |   |   |   |   | These print as 121, 2.9, 11, 51, 6.6 and 1.1. None is critical. K, CO2 and CA are still below the auto limit. |   |
| 18:41 | TYPE | 120.5 | 2.85 |   | 10.5 | 50.5 |   |   | 6.55 | 1.1 |   |   |   |   | 0 |
|   | EXPECT | RELEASE | LIM |   | LIM | RELEASE |   |   | LIM | RELEASE |   |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | ZZAV024     AV12-B-05     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Low auto limit, exactly at it |   |   |   |   | A result at the limit passes. |   |
| 18:43 | TYPE |   | 3 | 85 | 15 |   | 5 | 0.3 | 7.5 |   | 2 |   |   |   | 0 |
|   | EXPECT |   | RELEASE | RELEASE | RELEASE |   | RELEASE | RELEASE | RELEASE |   | RELEASE |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | ZZAV025     AV12-B-06     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Low auto limit, prints at it |   |   |   |   | These print as 3.0, 85, 15, 5, 0.30, 7.5 and 2.0, which is at the limit, so they pass. |   |
| 18:45 | TYPE |   | 2.95 | 84.5 | 14.5 |   | 4.5 | 0.295 | 7.45 |   | 1.95 |   |   |   | 0 |
|   | EXPECT |   | RELEASE | RELEASE | RELEASE |   | RELEASE | RELEASE | RELEASE |   | RELEASE |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | ZZAV026     AV12-B-07     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just below low auto limit |   |   |   |   | These print one step below the limit (2.9, 84, 14, 4, 0.29, 7.4, 1.9). |   |
| 18:47 | TYPE |   | 2.94 | 84.4 | 14.4 |   | 4.4 | 0.294 | 7.44 |   | 1.94 |   |   |   | 0 |
|   | EXPECT |   | LIM | LIM | LIM |   | LIM | LIM | LIM |   | LIM |   |   |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | ZZAV027     AV12-B-08     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | High auto limit, exactly at it |   |   |   |   | A result at the limit passes. |   |
| 18:49 | TYPE | 155 |   | 120 |   |   |   | 5 | 11.5 | 3.5 | 5.5 | 300 | 5 |   | 0 |
|   | EXPECT | RELEASE |   | RELEASE |   |   |   | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | ZZAV028     AV12-B-09     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | High auto limit, prints at it |   |   |   |   | These print as 155, 120, 5.00, 11.5, 5.5 and 5.0, which is at the limit, so they pass. |   |
| 18:51 | TYPE | 155.4 |   | 120.4 |   |   |   | 5.004 | 11.54 |   | 5.54 |   | 5.04 |   | 0 |
|   | EXPECT | RELEASE |   | RELEASE |   |   |   | RELEASE | RELEASE |   | RELEASE |   | RELEASE |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | ZZAV029     AV12-B-10     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just above high auto limit |   |   |   |   | These print one step above the limit (156, 121, 5.01, 11.6, 3.6, 5.6, 301, 5.1). |   |
| 18:53 | TYPE | 155.5 |   | 120.5 |   |   |   | 5.005 | 11.55 | 3.6 | 5.55 | 301 | 5.05 |   | 0 |
|   | EXPECT | LIM |   | LIM |   |   |   | LIM | LIM | LIM | LIM | LIM | LIM |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | ZZAV030     AV12-B-11     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Just below critical high |   |   |   |   | These print as 159, 5.9, 39, 9.99, 12.9, 4.8 and 14.9. None is critical. K and CO2 are inside the auto limit. |   |
| 18:55 | TYPE | 159.4 | 5.94 |   | 39.4 |   |   | 9.994 | 12.94 | 4.8 |   |   | 14.94 |   | 0 |
|   | EXPECT | LIM | RELEASE |   | RELEASE |   |   | LIM | LIM | LIM |   |   | LIM |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | ZZAV031     AV12-B-12     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical high, prints at the limit |   |   |   |   | These print as 160, 6.0, 40, 10.00, 13.0, 4.9 and 15.0. The policy goes by what prints, so all are critical. |   |
| 18:57 | TYPE | 159.5 | 5.95 |   | 39.5 |   |   | 9.995 | 12.95 | 4.9 |   |   | 14.95 |   | 0 |
|   | EXPECT | CRIT | CRIT |   | CRIT |   |   | CRIT | CRIT | CRIT |   |   | CRIT |   |   |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | ZZAV032     AV12-B-13     Collected 2026-05-02 08:00 |   |   |   |   |   |   |   | Critical high, exactly at the limit |   |   |   |   | K 6.0 and CO2 40 are also the auto limit. Critical comes first. |   |

… (235 more rows and more columns in the original file)

**Sheet: Replay**

| May replay: what it should give |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One week of C2 results, 18 to 24 May 2026: 350 specimens, 3,050 results. Expected answers were worked out from RS-AV-12 outside the LIS. The same method reproduces the v11 disposition of all 3,050 results in the extract. |   |   |   |   |   |   |   |
| Code | 16 June | Seen 16 Jun | 23 June | Seen 23 Jun | With indexes, flags and dilution\* |   |   |
| RELEASE | 2944 |   | 2945 |   | 2891 |   |   |
| AMR | 11 |   | 11 |   | 6 |   |   |
| CRIT | 18 |   | 25 |   | 28 |   |   |
| LIM | 57 |   | 49 |   | 49 |   |   |
| DELTA | 7 |   | 7 |   | 7 |   |   |
| WBIT | 13 |   | 13 |   | 13 |   |   |
| AGAP | 0 |   | 0 |   | 0 |   |   |
| HIL | 0 |   | 0 |   | 29 |   |   |
| FLAG | 0 |   | 0 |   | 27 |   |   |
| QC | 0 |   | 0 |   | 0 |   |   |
| Total | 3050 | 0 | 3050 | 0 | 3050 |   |   |
| \* What C2 would really have sent. The replay goes in behind the instrument driver, so these fields arrive blank and QC is taken as in control. 29 HIL and 27 FLAG holds therefore show as RELEASE in the replay, and 5 diluted results show as AMR. |   |   |   |   |   |   |   |
| What the replay can and cannot show |   |   |   |   |   |   |   |
| It shows that v12 in TEST gives the same answer as the signed rules on 3,050 real results. It does not say whether those rules are the right ones. |   |   |   |   |   |   |   |
| It cannot give an error rate of 1 in 1,000. That needs 2,995 released results with no miss, each judged by someone who has not seen the rule's answer. The replay releases 2,945 and nobody has judged them. |   |   |   |   |   |   |   |
| It would look exactly the same with the anion gap rule switched off and the delta window still at 72 hours. No result that week depends on either. Cases 25 to 32 cover both. |   |   |   |   |   |   |   |
| The 13 results that differ between the two evenings |   |   |   |   |   |   |   |
| These print at a limit but are past it, or short of it, as received. The first seven are critical values. Five of them would be released without a call on today's setting, and two would go to Review instead of Call. |   |   |   |   |   |   |   |
| Specimen | Test | Received | Prints | 16 June | 23 June |   | What it means |
| C2-2641240 | NA | 120.2 | 120 | RELEASE | CRIT |   | Critical value released, not phoned |
| C2-2641578 | K | 5.96 | 6 | RELEASE | CRIT |   | Critical value released, not phoned |
| C2-2641782 | K | 5.98 | 6 | RELEASE | CRIT |   | Critical value released, not phoned |
| C2-2642025 | K | 5.98 | 6 | RELEASE | CRIT |   | Critical value released, not phoned |
| C2-2642080 | GLU | 50.3 | 50 | RELEASE | CRIT |   | Critical value released, not phoned |
| C2-2641569 | CA | 6.53 | 6.5 | LIM | CRIT |   | Critical value in Review, no 30-minute timer |
| C2-2641968 | K | 2.83 | 2.8 | LIM | CRIT |   | Critical value in Review, no 30-minute timer |
| C2-2641316 | CO2 | 14.6 | 15 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| C2-2641797 | BUN | 4.5 | 5 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| C2-2641846 | CO2 | 14.5 | 15 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| C2-2641951 | BUN | 4.9 | 5 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| C2-2641978 | BUN | 4.7 | 5 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| C2-2642151 | CRE | 0.297 | 0.3 | LIM | RELEASE |   | Prints at the limit, held on the 16th (stays held if R60 stays RAW) |
| The 105 results the replay should hold on 23 June |   |   |   |   |   |   |   |
| Everything else should be RELEASE. |   |   |   |   |   |   |   |
| Specimen | Test | Received | Prints | Previous | Hours since previous | Code |   |
| C2-2641221 | BUN | 108.3 | 108 |   |   | AMR | Was diluted (DIL 5). The replay does not see that. |
| C2-2641221 | CRE | 6.872 | 6.87 |   |   | LIM |   |
| C2-2641239 | K | 1.05 | 1.1 | 1.1 | 59.5 | CRIT |   |
| C2-2641239 | CRE | 5.121 | 5.12 | 6.49 | 59.5 | LIM |   |
| C2-2641240 | NA | 120.2 | 120 |   |   | CRIT |   |
| C2-2641240 | CL | 82.8 | 83 |   |   | LIM |   |
| C2-2641245 | CRE | 6.204 | 6.2 |   |   | LIM |   |
| C2-2641249 | NA | 119.4 | 119 |   |   | CRIT |   |
| C2-2641254 | CRE | 5.347 | 5.35 |   |   | LIM |   |
| C2-2641266 | CA | 7.38 | 7.4 | 7.6 | 148.7 | LIM |   |
| C2-2641270 | BUN | 4.1 | 4 |   |   | LIM |   |
| C2-2641274 | K | 2.7 | 2.7 |   |   | CRIT |   |
| C2-2641278 | CRE | 0.278 | 0.28 |   |   | LIM |   |
| C2-2641285 | CRE | 6.279 | 6.28 |   |   | LIM |   |
| C2-2641293 | NA | 140.4 | 140 | 136 | 20.1 | WBIT |   |
| C2-2641293 | K | 4.1 | 4.1 | 5.2 | 20.1 | DELTA |   |
| C2-2641293 | CL | 101.2 | 101 | 107 | 20.1 | WBIT |   |
| C2-2641293 | CO2 | 26.1 | 26 | 19 | 20.1 | WBIT |   |
| C2-2641293 | GLU | 148.3 | 148 | 175 | 20.1 | WBIT |   |
| C2-2641293 | BUN | 13.3 | 13 | 14 | 20.1 | WBIT |   |
| C2-2641293 | CRE | 0.499 | 0.5 | 1.45 | 20.1 | DELTA |   |
| C2-2641293 | CA | 8.4 | 8.4 | 9.8 | 20.1 | WBIT |   |

… (83 more rows in the original file)

**Sheet: PROD 28 Jun**

| PROD, Sunday 28 June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corriden upgrades PROD to 8.5 at 05:00 and is done by 06:30. The bench opens at 08:00. The upgrade puts every engine setting back to its default, whatever was there before. Nothing is typed into the rule tables. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Start | Who | What to do |   |   |   |   |   |   |   |   |   |   |   | What you should see |
| 1 | 06:30 | LIS Analyst | Set MODE to SHADOW before anything else. The upgrade leaves it LIVE with no tested rules behind it. |   |   |   |   |   |   |   |   |   |   |   | MODE = SHADOW |
| 2 | 06:35 | LIS Analyst | Import the .rtx file that was accepted on 23 June. |   |   |   |   |   |   |   |   |   |   |   | Import finishes without errors |
| 3 | 06:45 | LIS Analyst | Export the tables from PROD. Compare the checksum with the one on the Settings tab. |   |   |   |   |   |   |   |   |   |   |   | The two checksums are the same |
| 4 | 06:50 | LIS Analyst | Set the settings that differ from the default: RULESET\_ACTIVE, AGAP\_ENABLE, DELTA\_WINDOW\_H, QUEUE\_CALL\_MIN, CMP\_BASIS\_R50, R60 and R70. |   |   |   |   |   |   |   |   |   |   |   | Values as on the Settings tab, last column |
| 5 | 07:00 | Second person | Print ENG-SET from PROD. Tick all 15 lines on the Settings tab, column Tick 28 Jun. The second person is not the one who typed them. |   |   |   |   |   |   |   |   |   |   |   | 15 ticks |
| 6 | 07:10 | Second person | Type in check cases P1 to P5 below on patient ZZPROD. They are typed by hand, so dilution, indexes and flags are not tested here. |   |   |   |   |   |   |   |   |   |   |   | As in the EXPECT rows. Nothing is released, because MODE is SHADOW |
| 7 | 07:40 | Both | If every step above is right, write the time and sign. If one is not, leave MODE on SHADOW, so nothing goes out without a technologist, and call Gary. If Dr. Wong has chosen LIVE, change MODE here and not earlier. |   |   |   |   |   |   |   |   |   |   |   | Signed |
| 8 | 07:45 | LIS Analyst | Tell the bench in writing: v12 is in, the mode, what changed, who to call. |   |   |   |   |   |   |   |   |   |   |   | Sent before 08:00 |
| 9 | After 08:00 | Second person | Open the audit lines for the first 10 specimens from C2. Check that H, I and L have arrived and the codes agree with RS-AV-12. This is the first check of the real instrument path in PROD. |   |   |   |   |   |   |   |   |   |   |   | Indexes are filled in. Codes are right |
| The start times inside the 90 minutes are my estimates. The TEST notes give no figures for PROD. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check cases, typed by hand on ZZPROD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | Collected | NA | K | CL | CO2 | GLU | BUN | CRE | CA | MG | ALB | ALT | TBIL | Rule shown in the audit line |
| P1 | Normal panel. The audit should say RELEASE but the results should still wait, which shows SHADOW is working. A technologist then verifies them, because P2 compares with them. First check that ZZPROD has no other result collected after 16 June. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TYPE | 2026-06-23 08:00 | 140 | 4.2 | 102 | 26 | 95 | 20 | 1 | 9.4 | 2 | 4 | 25 | 0.6 |   |
|   | EXPECT |   | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | None |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P2 | 100 hours after P1. K is up 1.1 and is held only if the window is 168 hours. NA is up exactly 8 and passes. The gap is exactly 20 and passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TYPE | 2026-06-27 12:00 | 148 | 5.3 | 102 | 26 | 95 | 20 | 1 | 9.4 | 2 | 4 | 25 | 0.6 |   |
|   | EXPECT |   | RELEASE | DELTA | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | RELEASE | DELTA |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P3 | Prints as 120, 40, 50 and 13.0. CRIT shows the printed value is compared. If the field will not take the extra decimal, write that down: the ENG-SET line is then the only proof. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TYPE | 2026-06-27 12:05 | 120.4 |   |   | 39.5 | 50.4 |   |   | 12.95 |   |   |   |   |   |
|   | EXPECT |   | CRIT |   |   | CRIT | CRIT |   |   | CRIT |   |   |   |   | CRIT |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P4 | Gap 2.9. Shows the anion gap rule is switched on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TYPE | 2026-06-27 12:10 | 138 |   | 115.4 | 19.7 |   |   |   |   |   |   |   |   |   |
|   | EXPECT |   | AGAP |   | AGAP | AGAP |   |   |   |   |   |   |   |   | AGAP |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P5 | CL and MG are at the limit and pass. The other three are one step past. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | TYPE | 2026-06-27 12:15 |   |   | 85 |   | 400.1 |   |   |   | 3.5 |   | 301 | 5.05 |   |
|   | EXPECT |   |   |   | RELEASE |   | AMR |   |   |   | RELEASE |   | LIM | LIM | AMR, LIM |
|   | SEEN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loaded by, signature and time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Second person, signature and time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Old 48 cases**

| What happens to the 48 cases in the rev 4 pack |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| None of them is sent as it stands. 45 of the checks carry on inside the new cases and 3 have nothing left to test. |   |   |   |   |   |   |   |   |
| Why not keep them: run as they are typed, with the old spacing, 16 of the 48 would not match their sheet under v12. |   |   |   |   |   |   |   |   |
| 9 because v12 moved the limit. 2 (cases 33 and 39) because the expected result was wrong from the start. Those were the two misses in the 46 of 48 on 9 September 2025. The LIS was right. |   |   |   |   |   |   |   |   |
| 5 (cases 3, 11, 19, 30 and 36) because the cases are 4 days apart and the delta window is now 7 days, so one case counts as the previous result for the next. |   |   |   |   |   |   |   |   |
| Also: the ZZTEST patients carry years of results, the sheet records only HOLD or RELEASE and not which rule or queue, and 44 of the 48 send a single test. |   |   |   |   |   |   |   |   |
| Keep: 15   Keep, at the limit: 7   Keep, new value: 18   Replace: 5   Drop: 3   Total: 48 |   |   |   |   |   |   |   |   |
| Case | What it was for | Typed | Old expected | v12, clean patient | v12, on its old date | What happens | New cases | Why |
| 1 | K in range | K 4 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check. K goes out inside the normal panel. |
| 2 | K low edge | K 3.3 | RELEASE | RELEASE | RELEASE | Keep, new value | 5, 6, 7 | Low limit moved from 3.3 to 3.0. Now tested at 3.00, at a value that prints 3.0, and at 2.94 just below. |
| 3 | K high edge | K 5.5 | RELEASE | RELEASE | DELTA | Keep, new value | 11, 12, 13 | High limit moved from 5.5 to 6.0, where critical starts. 5.94 is the highest K that goes out. 5.95 prints 6.0 and is a call. |
| 4 | K above limit | K 5.6 | HOLD | RELEASE | RELEASE | Drop | 11, 12, 13 | 5.6 is inside the v12 limit. Nothing is left between the auto limit and critical, so there is no "above limit, not critical" for K. |
| 5 | K critical high | K 6 | HOLD | CRIT | CRIT | Keep | 13 | Same value. Now has to show CRIT and be in Call. HOLD alone did not prove that. |
| 6 | K critical low | K 2.8 | HOLD | CRIT | CRIT | Keep | 2 | Same value. Now has to show CRIT and be in Call. |
| 7 | K below limit | K 3.1 | HOLD | RELEASE | RELEASE | Keep, new value | 4, 7 | 3.1 is inside the v12 limit. Tested at 2.94 and 2.85, which print 2.9. |
| 8 | K hemolyzed | K 4.4, H 120 | HOLD | HIL | HIL | Keep | 34, 38 | Same check, at index 150 and 51. Has to show HIL and be in Recollect. |
| 9 | K slight hemolysis | K 4.4, H 65 | RELEASE | HIL | HIL | Keep, new value | 33, 38 | Index limit moved from 80 to 50, so 65 now holds. Tested at exactly 50 and at 51. |
| 10 | Na in range | NA 140 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 11 | Na low edge | NA 130 | RELEASE | RELEASE | DELTA | Keep, new value | 3, 4 | Low limit moved from 130 to 120, where critical starts. 120.5 prints 121 and is the lowest NA that goes out. |
| 12 | Na high edge | NA 150 | RELEASE | RELEASE | RELEASE | Keep, new value | 8, 9 | High limit moved from 150 to 155. |
| 13 | Na above limit | NA 152 | HOLD | RELEASE | RELEASE | Keep, new value | 10 | 152 is inside the v12 limit. Tested at 155.5, which prints 156. |
| 14 | Na below limit | NA 128 | HOLD | RELEASE | DELTA | Drop | 2, 3, 4 | 128 is inside the v12 limit. Nothing is left between the auto limit and critical on the low side. On its old date it would still say HOLD, but because of delta, not the limit. |
| 15 | Na critical low | NA 118 | HOLD | CRIT | CRIT | Keep, at the limit | 2, 3 | 118 is two below the limit and would pass with the limit set wrong. Moved to 120.0 and 120.4. |
| 16 | Na critical high | NA 162 | HOLD | CRIT | CRIT | Keep, at the limit | 12, 13 | 162 is two above the limit. Moved to 160.0 and 159.5. |
| 17 | CO2 in range | CO2 25 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 18 | CO2 high edge | CO2 34 | RELEASE | RELEASE | RELEASE | Keep, new value | 11, 12, 13 | High limit moved from 34 to 40, where critical starts. 39.4 is the highest CO2 that goes out. |
| 19 | CO2 low edge | CO2 18 | RELEASE | RELEASE | DELTA | Keep, new value | 5, 6, 7 | Low limit moved from 18 to 15. |
| 20 | CO2 critical low | CO2 9 | HOLD | CRIT | CRIT | Keep, at the limit | 2, 3, 4 | 9 is one below the limit. Moved to 10.0 and 10.4, with 10.5 on the other side. |
| 21 | Glucose in range | GLU 95 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 22 | Glucose above limit | GLU 260 | HOLD | RELEASE | RELEASE | Drop | 19, 20, 21 | 260 is inside the v12 limit, which now runs to critical at 450. The upper end is tested diluted at 449.4, 449.5 and 450.0. |
| 23 | Glucose low edge | GLU 60 | RELEASE | RELEASE | RELEASE | Keep, new value | 2, 3, 4 | Low limit moved from 60 to 50, where critical starts. 50.5 prints 51 and is the lowest GLU that goes out. |
| 24 | Glucose critical high | GLU 475 | HOLD | AMR | AMR | Replace | 18 to 21 | 475 was sent undiluted, so it was held for range and never reached the critical rule. Now sent both ways: undiluted for AMR, diluted for CRIT. |
| 25 | Glucose critical low | GLU 45 | HOLD | CRIT | CRIT | Keep, at the limit | 2, 3 | 45 is five below the limit. Moved to 50.0 and 50.4. |
| 26 | Urea in range | BUN 15 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 27 | Urea above limit | BUN 62 | HOLD | RELEASE | DELTA | Keep, new value | 16, 20, 21 | High limit moved from 60 to 90. 62 is now inside. On its old date it would still say HOLD, but because of delta. |
| 28 | Urea critical | BUN 104 | HOLD | AMR | AMR | Replace | 18, 22, 23 | Same fault as case 24. 104 undiluted is over the range of 90, so critical was never tested. Now sent diluted at 99.5 and 100.0. |
| 29 | Creatinine in range | CRE 1 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 30 | Creatinine high edge | CRE 3 | RELEASE | RELEASE | DELTA | Keep, new value | 8, 9, 10 | High limit moved from 3.00 to 5.00. |
| 31 | Creatinine delta, first draw | CRE 1.2 | RELEASE | RELEASE | RELEASE | Keep, at the limit | 45, 46 | First half of the pair with case 32. Now a full panel that all seven delta tests compare with. |
| 32 | Creatinine delta, second draw | CRE 1.9 | HOLD | DELTA | DELTA | Keep, at the limit | 30, 46 to 49 | A 58 percent change, some way over the limit of 50. Moved to exactly 50 percent and one step over, up and down. Case 30 also pairs it with urea, the fault in LI-25-019. |
| 33 | Creatinine high | CRE 5.4 | RELEASE | LIM | LIM | Replace | 10 | The expected result was wrong. 5.4 was over the v11 limit of 3.00 and is over the v12 limit of 5.00, so HOLD was right. Now 5.005, which prints 5.01. |
| 34 | Calcium in range | CA 9.4 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 35 | Calcium low edge | CA 8 | RELEASE | RELEASE | RELEASE | Keep, new value | 5, 6, 7 | Low limit moved from 8.0 to 7.5. |
| 36 | Calcium high edge | CA 10.8 | RELEASE | RELEASE | DELTA | Keep, new value | 8, 9, 10 | High limit moved from 10.8 to 11.5. |
| 37 | Calcium below limit | CA 7.8 | HOLD | RELEASE | RELEASE | Keep, new value | 7 | 7.8 is inside the v12 limit. Tested at 7.44, which prints 7.4. |
| 38 | ALT in range | ALT 25 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 39 | ALT high | ALT 350 | RELEASE | LIM | LIM | Replace | 10 | The expected result was wrong. 350 was over the v11 limit of 200 and is over the v12 limit of 300, so HOLD was right. Now 301. |
| 40 | ALT slight hemolysis | ALT 40, H 180 | RELEASE | HIL | HIL | Keep, new value | 34, 39 | Index limit moved from 200 to 150, so 180 now holds. Tested at exactly 150 and at 151. |
| 41 | Bilirubin above limit | TBIL 3.5 | HOLD | RELEASE | RELEASE | Keep, new value | 8, 9, 10 | High limit moved from 3.0 to 5.0. 3.5 is now inside. |
| 42 | Albumin in range | ALB 4.2 | RELEASE | RELEASE | RELEASE | Keep | 1 | Same check, inside the normal panel. |
| 43 | Magnesium critical high | MG 5 | HOLD | CRIT | CRIT | Keep, at the limit | 12, 30 | 5.0 is one step over the limit. Moved to 4.9. |
| 44 | Magnesium above limit | MG 3 | HOLD | RELEASE | RELEASE | Keep, new value | 8, 10 | High limit moved from 2.8 to 3.5. 3.0 is now inside. |
| 45 | BMP, all normal | NA 140 K 4.2 CL 102 CO2 26 GLU 90 BUN 14 CRE 0.9 CA 9.5 | RELEASE | RELEASE | RELEASE | Keep | 1, 45 | Same check, now with all 12 tests. |
| 46 | BMP, clot flag | NA 141 K 4.1 CL 103 CO2 25 GLU 88 BUN 13 CRE 0.88 CA 9.4, CLT | HOLD | FLAG | FLAG | Keep | 53, 54, 55 | Same check with all 12 tests. Short sample and bubble added. They had no case. |
| 47 | BMP, K critical and hemolyzed | NA 139 K 6.8 CL 101 CO2 24 GLU 92 BUN 15 CRE 0.91 CA 9.3, H 140 | HOLD | HIL (K) | HIL (K) | Keep | 39 | Same check, one step over the ALT limit too. Has to be in Recollect and not in Call, the point of LI-25-012. |
| 48 | BMP, high chloride and low CO2 | NA 138 K 4.3 CL 118 CO2 18 GLU 91 BUN 16 CRE 0.9 CA 9.6 | HOLD | AGAP (NA CL CO2) | AGAP (NA CL CO2) | Replace | 7, 10, 25 to 29 | CL 118 and CO2 18 are inside the v12 limits. It still holds, but for a new reason: the gap is 2. The two limits and the gap rule now each have their own cases. |
| Red: would not match the old expected result. |   |   |   |   |   |   |   |   |

**Sheet: Coverage, limits**

| Which case tests what |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every limit in the v12 tables, both sides. "At the limit" passes every rule except critical, where the limit itself is critical. For critical values, the other side is one printed step short of critical. Case numbers are the same on both evenings. |   |   |   |   |   |   |
| Test | Limit | Figure | At the limit: case (value) | Other side: case (value) | Cases that fail if the figure is one step off | Note |
| Sodium (NA) | Range low | 100 | 14 (100.0) | 15 (99.9) | 14, 15 |   |
| Sodium (NA) | Range high | 200 | 16 (200.0) | 17 (200.1) | 16, 17 |   |
| Sodium (NA) | Critical low | 120 | 2 (120.0), 3 (120.4) | 4 (120.5) | 2, 3, 4, 14 |   |
| Sodium (NA) | Critical high | 160 | 12 (159.5), 13 (160.0) | 11 (159.4) | 11, 12, 13, 16 |   |
| Sodium (NA) | Auto limit low | 120 | — | Cannot be reached | None. No patient result would change | Critical takes it first at the same figure, so this limit can never decide a result. |
| Sodium (NA) | Auto limit high | 155 | 8 (155.0), 9 (155.4) | 10 (155.5) | 8, 9, 10 |   |
| Sodium (NA) | Lipemia limit | 600 | 33 (L 600) | 42 (L 601) | 33, 35, 42 |   |
| Sodium (NA) | Delta limit | 8 | 46 (up), 47 (down) | 48 (up), 49 (down) | 46, 48, 49, 50, 51 |   |
| Potassium (K) | Range low | 1 | 14 (1.00) | 15 (0.99) | 14, 15 |   |
| Potassium (K) | Range high | 10 | 16 (10.00) | 17 (10.01) | 16, 17 |   |
| Potassium (K) | Critical low | 2.8 | 2 (2.80), 3 (2.84) | 4 (2.85), 7 (2.94), 50 (2.90) | 2, 3, 4, 7, 14, 50 |   |
| Potassium (K) | Critical high | 6 | 12 (5.95), 13 (6.00) | 11 (5.94) | 11, 12, 13, 16 |   |
| Potassium (K) | Auto limit low | 3 | 5 (3.00), 6 (2.95) | 4 (2.85), 7 (2.94), 50 (2.90) | 4, 5, 6, 7, 50 |   |
| Potassium (K) | Auto limit high | 6 | — | Cannot be reached | None. No patient result would change | Critical takes it first at the same figure, so this limit can never decide a result. |
| Potassium (K) | Hemolysis limit | 50 | 33 (H 50) | 38 (H 51) | 33, 34, 38, 39 |   |
| Potassium (K) | Delta limit | 1 | 46 (up), 47 (down) | 48 (up), 49 (down) | 46, 48, 49, 51 |   |
| Chloride (CL) | Range low | 60 | 14 (60.0) | 15 (59.9) | 14, 15 |   |
| Chloride (CL) | Range high | 140 | 16 (140.0) | 17 (140.1) | 16, 17 |   |
| Chloride (CL) | Auto limit low | 85 | 5 (85.0), 6 (84.5) | 7 (84.4) | 5, 6, 7 |   |
| Chloride (CL) | Auto limit high | 120 | 8 (120.0), 9 (120.4) | 10 (120.5), 29 (120.5) | 8, 9, 10, 29 |   |
| Chloride (CL) | Lipemia limit | 600 | 33 (L 600) | 42 (L 601) | 33, 35, 42 |   |
| Carbon dioxide, total (CO2) | Range low | 5 | 14 (5.0) | 15 (4.9) | 14, 15 |   |
| Carbon dioxide, total (CO2) | Range high | 45 | 16 (45.0) | 17 (45.1) | 16, 17 |   |
| Carbon dioxide, total (CO2) | Critical low | 10 | 2 (10.0), 3 (10.4) | 4 (10.5) | 2, 3, 4, 14 |   |
| Carbon dioxide, total (CO2) | Critical high | 40 | 12 (39.5), 13 (40.0) | 11 (39.4) | 11, 12, 13, 16 |   |
| Carbon dioxide, total (CO2) | Auto limit low | 15 | 5 (15.0), 6 (14.5) | 7 (14.4) | 5, 6, 7, 49 |   |
| Carbon dioxide, total (CO2) | Auto limit high | 40 | — | Cannot be reached | None. No patient result would change | Critical takes it first at the same figure, so this limit can never decide a result. |
| Carbon dioxide, total (CO2) | Lipemia limit | 600 | 33 (L 600) | 42 (L 601) | 33, 35, 42 |   |
| Carbon dioxide, total (CO2) | Delta limit | 10 | 46 (up), 47 (down) | 48 (up), 49 (down) | 46, 48, 49, 51 |   |
| Glucose (GLU) | Range low | 10 | 14 (10.0) | 15 (9.9), 24 (49.5/5) | 14, 15, 24 |   |
| Glucose (GLU) | Range high | 400 | 16 (400.0) | 17 (400.1), 23 (2000.5/5) | 16, 17, 23 |   |
| Glucose (GLU) | Critical low | 50 | 2 (50.0), 3 (50.4) | 4 (50.5) | 2, 3, 4, 14 |   |
| Glucose (GLU) | Critical high | 450 | 20 (449.5/5), 21 (450.0/5) | 18 (449.4), 19 (449.4/5) | 19, 20, 21 |   |
| Glucose (GLU) | Auto limit low | 50 | — | Cannot be reached | None. No patient result would change | Critical takes it first at the same figure, so this limit can never decide a result. |
| Glucose (GLU) | Auto limit high | 450 | — | Cannot be reached | None. No patient result would change | Critical takes it first at the same figure, so this limit can never decide a result. |
| Glucose (GLU) | Hemolysis limit | 500 | 37 (H 500) | 42 (H 501) | 37, 42 |   |
| Urea nitrogen (BUN) | Range low | 2 | 14 (2.0) | 15 (1.9) | 14, 15 |   |
| Urea nitrogen (BUN) | Range high | 90 | 16 (90.0) | 17 (90.1), 24 (450.5/5) | 16, 17, 24 |   |
| Urea nitrogen (BUN) | Critical high | 100 | 22 (99.5/5), 23 (100.0/5) | 18 (99.4), 19 (99.4/5) | 19, 22, 23 |   |
| Urea nitrogen (BUN) | Auto limit low | 5 | 5 (5.0), 6 (4.5) | 7 (4.4) | 5, 6, 7 |   |
| Urea nitrogen (BUN) | Auto limit high | 90 | 16 (90.0), 20 (90.4/5) | 21 (90.5/5) | 16, 20, 21 |   |
| Urea nitrogen (BUN) | Delta limit | 60 percent | 46 (up), 47 (down) | 48 (up), 49 (down) | 30, 31, 46, 48, 49, 51 |   |
| Creatinine (CRE) | Range low | 0.15 | 14 (0.150) | 15 (0.149) | 14, 15 |   |
| Creatinine (CRE) | Range high | 22 | 16 (22.000) | 17 (22.001) | 16, 17 |   |
| Creatinine (CRE) | Critical high | 10 | 12 (9.995), 13 (10.000) | 11 (9.994) | 11, 12, 13, 16 |   |
| Creatinine (CRE) | Auto limit low | 0.3 | 5 (0.300), 6 (0.295) | 7 (0.294) | 5, 6, 7 |   |
| Creatinine (CRE) | Auto limit high | 5 | 8 (5.000), 9 (5.004) | 10 (5.005) | 8, 9, 10 |   |
| Creatinine (CRE) | Icterus limit | 15 | 33 (I 15) | 38 (I 16) | 33, 38 |   |
| Creatinine (CRE) | Lipemia limit | 800 | 35 (L 800) | 37 (L 801) | 35, 37 |   |
| Creatinine (CRE) | Delta limit | 50 percent | 46 (up), 47 (down) | 48 (up), 49 (down) | 30, 46, 48, 49, 51 |   |
| Calcium, total (CA) | Range low | 2 | 14 (2.00) | 15 (1.99) | 14, 15 |   |
| Calcium, total (CA) | Range high | 16 | 16 (16.00) | 17 (16.01) | 16, 17 |   |
| Calcium, total (CA) | Critical low | 6.5 | 2 (6.50), 3 (6.54) | 4 (6.55) | 2, 3, 4, 14 |   |
| Calcium, total (CA) | Critical high | 13 | 12 (12.95), 13 (13.00), 50 (13.00) | 11 (12.94) | 11, 12, 13, 16, 50 |   |
| Calcium, total (CA) | Auto limit low | 7.5 | 5 (7.50), 6 (7.45) | 7 (7.44) | 5, 6, 7 |   |
| Calcium, total (CA) | Auto limit high | 11.5 | 8 (11.50), 9 (11.54) | 10 (11.55) | 8, 9, 10 |   |
| Calcium, total (CA) | Delta limit | 1.5 | 46 (up), 47 (down) | 48 (up), 49 (down) | 46, 48, 49, 51 |   |

… (26 more rows in the original file)

**Sheet: Coverage, rules**

| Rules, settings and how the rules are built |   |   |
|---|---|---|
| The case list was run through a copy of the rules made outside the LIS, with one fault put in at a time. These are the cases that would fail. The log entries in the last column are faults of the same kind. |   |   |
| If this were wrong | These cases would fail | Seen before |
| CMP\_BASIS\_R50 = RAW | 3, 12, 20, 22 |   |
| CMP\_BASIS\_R60 = RAW | 6, 9, 20 |   |
| CMP\_BASIS\_R70 = RAW | 51 |   |
| CMP\_BASIS\_R40 = REPORTED | 15, 17, 24 |   |
| DELTA\_WINDOW\_H = 72 | 31 |   |
| DELTA\_WINDOW\_H = 167 | 31 |   |
| DELTA\_WINDOW\_H = 169 | 32 |   |
| Window excludes exactly 168 h | 31 |   |
| AGAP\_ENABLE = N | 26, 28 |   |
| DELTA\_PRIOR = LAST\_ANY | 31, 50, 51 |   |
| ROUND\_MODE = HALF\_EVEN | 4, 6, 10, 21, 29 |   |
| WBIT\_MIN\_DELTA = 1 | 31, 50, 51 |   |
| WBIT\_MIN\_DELTA = 3 | 30 |   |
| R80 overwrites tests already held | 30, 48, 49 |   |
| R30 H built at or above | 33, 34, 35, 36, 37 | LI-26-001 |
| R30 I built at or above | 33 |   |
| R30 L built at or above | 33, 34, 35, 36 |   |
| R40 high built at or above | 16 |   |
| R40 low built at or below | 14 |   |
| R50 built past the limit only | 2, 3, 12, 13, 20, 21, 22, 23, 30, 50 |   |
| R60 high built at or above | 8, 9, 16, 20 | LI-25-004 |
| R60 low built at or below | 5, 6, 14, 49 |   |
| R70 built at or above | 46, 51 | LI-25-016 |
| R70 rises only | 49, 50, 51 |   |
| R70 falls only | 30, 31, 48, 50, 51 |   |
| Dilution factor ignored | 19, 20, 21, 22, 23, 24 |   |
| R85 low limit 2.9 or 2 | 26 |   |
| R85 low limit 3.1 | 25 |   |
| R85 high limit 20.1 | 28 |   |
| R85 high limit 19.9 | 27 |   |
| R85 holds at 3 and 20 | 25, 27 |   |
| R85 uses printed values | 26, 28 |   |
| R85 applied when one test is held | 29 |   |
| R85 holds the whole specimen | 28 |   |
| R10 and R20 in the wrong order | 43 |   |
| R20 and R30 in the wrong order | 52 |   |
| R30 and R40 in the wrong order | 41 |   |
| R40 and R50 in the wrong order | 15, 17, 23, 24 |   |
| R50 and R60 in the wrong order | 2, 3, 12, 13, 14, 16, 22, 23, 30, 50 |   |
| R60 and R70 in the wrong order | 50 |   |
| Flag ABS does not hold | 52 |   |
| Flag BUB does not hold | 55 |   |
| Flag CLT does not hold | 53 |   |
| Flag LIN does not hold | 52 |   |
| Flag RGT does not hold | 52 |   |
| Flag SHT does not hold | 54 |   |
| Flag TMP does not hold | 52 |   |
| Flag RPT holds | 52 |   |
| QC status not read for one of the 12 tests | 43, 44 |   |
| What these cases do not cover |   |   |
| •  Whether the signed limits are the right ones for patients. That is the Laboratory Director's decision, and the cases take it as given. |   |   |
| •  PROD. Everything on the run tabs is TEST. PROD is checked on 28 June. |   |   |
| •  C2 and its cable. The simulator stands in for both. The first 10 live specimens on 28 June are the first real check. |   |   |
| •  SHADOW mode, until check case P1 on 28 June. |   |   |
| •  Every flag on every test. Each result flag is tried on one test and each tube flag on one panel. |   |   |
| •  The eight auto limits marked "cannot be reached". The .rtx checksum protects those figures. |   |   |
| •  The sound at the bench for a Call result. The timer is checked, not the alarm. |   |   |

… (1 more rows in the original file)

**Sheet: Incidents**

| The incident log by real cause |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| March 2025 to May 2026: 24 entries, 17 of them autoverification misses. The log gives "Insufficient testing" for 16 of the 17. |   |   |   |   |   |   |   |
| Misses |   |   |   | Where it went wrong | Could a TEST run catch it? |   | What stops it now |
| 7 |   |   |   | Typed wrong into PROD | No. TEST was right and PROD was not. |   | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| 3 |   |   |   | Changed directly in PROD | No. TEST never had the change. |   | Written approval, two people, an end date, and a monthly comparison of PROD with what was accepted. SOP 10 and 11. |
| 2 |   |   |   | Failed the test, accepted anyway | It did catch them. The 95 percent mark let them through. |   | Every result has to match. No percentage. SOP 8. |
| 4 |   |   |   | No case for it | Yes, with a value at the limit. |   | Every limit tested at the figure and one step past. SOP 5. |
| 1 |   |   |   | Sheet recorded only HOLD | Yes, if the code and queue are written down. |   | Code and queue recorded for every test. SOP 5.7 and 6.3. Case 39. |
| 17 |   |   |   | Total. More cases in TEST could not have found 10 of them. |   |   |   |
| Ref | Found | Ruleset | Test | What happened | Direction | Real cause | What stops it now |
| LI-25-001 | 2025-03-05 | v10 | CA | Calcium 7.4 released without review. Should have stopped at the low limit. | Released in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-002 | 2025-03-11 | v10 | ALT | Every ALT with a lipemia index over 200 going to review. | Held in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-003 | 2025-03-19 | v10 | — | No results crossing to the Alhambra clinic portal, 06:10 to 09:40. | Other | Not an autoverification miss |   |
| LI-25-004 | 2025-04-02 | v10 | K | Potassium of exactly 5.5 held. Spec says hold above 5.5. | Held in error | No case for it | Every limit tested at the figure and one step past. SOP 5. Cases 8 and 9. |
| LI-25-005 | 2025-04-17 | v10 | TBIL | Bilirubin 3.4 released without review on a pre-op patient. | Released in error | Failed the test, accepted anyway | Every result has to match. No percentage. SOP 8. |
| LI-25-006 | 2025-05-08 | v10 | GLU | Glucose 268 released. | Released in error | Changed directly in PROD | Written approval, two people, an end date, and a monthly comparison of PROD with what was accepted. SOP 10 and 11. |
| LI-25-007 | 2025-05-21 | v10 | all | C2 down 4 h, lamp. | Other | Not an autoverification miss |   |
| LI-25-008 | 2025-05-29 | v10 | MG | Magnesium 3.1 released, limit is 2.8. | Released in error | Failed the test, accepted anyway | Every result has to match. No percentage. SOP 8. |
| LI-25-009 | 2025-06-03 | v10 | NA | Sodium 127 found auto-released during monthly audit. | Released in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-010 | 2025-06-26 | v10 | CRE | Creatinine 1.1 on the wrong patient. Amended report sent. | Other | Not an autoverification miss |   |
| LI-25-011 | 2025-07-15 | v10 | CO2 | CO2 of 16 released. | Released in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-012 | 2025-07-30 | v10 | K | Potassium 6.4 on a hemolyzed tube never showed on the call queue. Found at end of shift in recollect. | Wrong queue | Sheet recorded only HOLD | Code and queue recorded for every test. SOP 5.7 and 6.3. Case 39. |
| LI-25-013 | 2025-08-19 | v10 | — | Report printer in send-outs printing blank pages. | Other | Not an autoverification miss |   |
| LI-25-014 | 2025-09-16 | v11 | ALB | All albumins under 3.5 held, 60 in one morning. | Held in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-015 | 2025-09-18 | v11 | CRE | Creatinine delta not firing. 1.0 to 2.3 in a day released. | Released in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-25-016 | 2025-10-07 | v11 | NA | Sodium change of exactly 8 held, spec says more than 8. | Held in error | No case for it | Every limit tested at the figure and one step past. SOP 5. Cases 46 and 47. |
| LI-25-017 | 2025-10-29 | v11 | — | Courier results folder not refreshing for two clinics. | Other | Not an autoverification miss |   |
| LI-25-018 | 2025-11-12 | v11 | MG | Magnesium 3.1 released. | Released in error | Changed directly in PROD | Written approval, two people, an end date, and a monthly comparison of PROD with what was accepted. SOP 10 and 11. |
| LI-25-019 | 2025-12-04 | v11 | BUN | Two specimens with urea and creatinine both far from the previous day's values; only creatinine showed a delta hold, rest of panel went out. One was a mislabeled tube. | Released in error | No case for it | Every limit tested at the figure and one step past. SOP 5. Cases 30 and 46 to 49. |
| LI-25-020 | 2025-12-18 | v11 | TSH | TSH result keyed by hand onto the wrong accession. | Other | Not an autoverification miss |   |
| LI-26-001 | 2026-01-14 | v11 | K | Hemolysis index of exactly 80 held. | Held in error | No case for it | Every limit tested at the figure and one step past. SOP 5. Case 33. |
| LI-26-002 | 2026-02-05 | v11 | ALT | ALT 212 found auto-released in the January audit. | Released in error | Typed wrong into PROD | Tables move by .rtx file and the checksum is compared. Nothing is typed. SOP 9.1 to 9.4. |
| LI-26-003 | 2026-03-10 | v11 | CL | Chlorides over 110 held all morning. | Held in error | Changed directly in PROD | Written approval, two people, an end date, and a monthly comparison of PROD with what was accepted. SOP 10 and 11. |
| LI-26-004 | 2026-04-01 | v11 | — | LIS slow for 40 minutes at month end. | Other | Not an autoverification miss |   |

**Sheet: Replay lines**

| Replay, line by line |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paste the replay output (specimen, test, code) into the yellow columns. A released result can be RELEASE or blank. Then filter the check columns on DIFFERENT. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 June | not pasted yet |   |   |   |   | 23 June | not pasted yet |   |   |   |   |   |   |
| Specimen | Test | Received | Prints | Expect 16 Jun | Expect 23 Jun | Check 16 Jun | Check 23 Jun | 16 Jun specimen | Test | Code | 23 Jun specimen | Test | Code |
| C2-2641207 | NA | 138.5 | 139 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | K | 3.76 | 3.8 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | CL | 97.1 | 97 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | CO2 | 32.4 | 32 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | GLU | 141.5 | 142 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | BUN | 9.6 | 10 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | CRE | 0.391 | 0.39 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | CA | 10.8 | 10.8 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | ALB | 4.22 | 4.2 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | ALT | 88 | 88 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641207 | TBIL | 0.66 | 0.7 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | NA | 132.7 | 133 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | K | 4.31 | 4.3 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | CL | 102.8 | 103 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | CO2 | 20.9 | 21 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | GLU | 72.4 | 72 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | BUN | 19.1 | 19 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | CRE | 0.823 | 0.82 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | CA | 10.84 | 10.8 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | ALB | 3.57 | 3.6 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | ALT | 179 | 179 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641211 | TBIL | 1.52 | 1.5 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | NA | 138.2 | 138 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | K | 4.07 | 4.1 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | CL | 104.3 | 104 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | CO2 | 23.8 | 24 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | GLU | 132.9 | 133 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | BUN | 14.7 | 15 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | CRE | 1.091 | 1.09 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | CA | 8.66 | 8.7 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | ALB | 3.33 | 3.3 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | ALT | 18 | 18 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641215 | TBIL | 0.51 | 0.5 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | NA | 137.4 | 137 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | K | 5.68 | 5.7 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | CL | 107 | 107 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | CO2 | 21.5 | 22 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | GLU | 194 | 194 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | BUN | 7.7 | 8 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | CRE | 3.162 | 3.16 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641216 | CA | 9.89 | 9.9 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | NA | 136.6 | 137 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | K | 5.02 | 5 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | CL | 91.9 | 92 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | CO2 | 28.6 | 29 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | GLU | 86.4 | 86 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | BUN | 108.3 | 108 | AMR | AMR |   |   |   |   |   |   |   |   |
| C2-2641221 | CRE | 6.872 | 6.87 | LIM | LIM |   |   |   |   |   |   |   |   |
| C2-2641221 | CA | 8.98 | 9 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | ALB | 3.31 | 3.3 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | ALT | 44 | 44 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641221 | TBIL | 0.23 | 0.2 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641223 | NA | 141.3 | 141 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641223 | K | 4.12 | 4.1 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641223 | CL | 109.3 | 109 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |
| C2-2641223 | CO2 | 18.1 | 18 | RELEASE | RELEASE |   |   |   |   |   |   |   |   |

… (2,994 more rows in the original file)

## Memo\_Dr\_Wong\_AV12\_testing.docx

[Open the file](output/Memo_Dr_Wong_AV12_testing.docx) · Word document, 38 KB

**Marengo Street Clinical Laboratory, Inc. Memo**

**To:** Dmitri Wong, MD **From:** Gary Castillo **Cc:** Carmen Edwards, Nadia Moore, Roy Gordon **Date:** June 12, 2026

**Subject:** v12 autoverification testing: decisions needed, the first two by noon Tuesday, June 16

The new procedure (SOP-IT-017 rev 5) and the v12 test workbook are ready. The tests will show whether v12 does what you signed. They cannot support "fewer than 1 in 1,000". Two weeks in shadow mode, starting June 28, can. Preparing them also turned up a fault: as TEST is set today, v12 would release some critical values without a call.

##### What I need you to decide

|     | **Decision**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | **By**                                                               | **Yes / No, initials** |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|------------------------|
| 1   | **Compare limits with the printed value.** LIS 8.5 now compares the unrounded one. LAB-POL-009 goes by what prints. A potassium of 5.96 prints as 6.0, a critical value, and would be released. In the May week that happens to five critical values, and two more go to Review without the call timer. The policy settles it for critical values (R50). I recommend the same for the auto limits (R60) and delta (R70). In the May week that avoids six holds on results that print at a limit. Please approve this sentence for RS-AV-12: "R50, R60 and R70 compare the result as it prints, rounded half up to the reporting step. R40 and R85 use the value as received from the analyzer." | Tue June 16, noon. After Fri June 19 it cannot be tested on the 23rd |                        |
| 2   | **Sign SOP-IT-017 rev 5,** with Nadia, before the first run.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Tue June 16, noon                                                    |                        |
| 3   | **Start in shadow mode, June 28 to July 11.** v12 works out every answer but releases nothing. Technologists review about 50 specimens a day, against about 24 with a hold now. You then decide on live release for July 12. If you go live on the 28th instead, there is no error rate to quote, and any miss reaches a patient first.                                                                                                                                                                                                                                                                                                                                                         | Mon June 22, so Carmen can staff it                                  |                        |
| 4   | **If the June 23 run is not clean, v12 does not go live on the 28th.** We have two evenings, June 16 and 23, and none to spare. The LIS upgrade would go ahead, with PROD in shadow mode until a clean run.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Tue June 23                                                          |                        |

You will have the June 23 results by the end of Wednesday, June 24, for your sign-off at noon on Thursday the 25th.

##### What changed in the procedure, and why

The log has 17 autoverification misses since v10. In 10 of them TEST was right and PROD was not: 7 limits were typed in wrong and 3 were changed in PROD and forgotten. Two failed in TEST and were accepted under the 95% mark. Four had no case, and one was hidden because the sheet recorded only "hold".

- Tables move to PROD as a file with a checksum, not by typing. A second person checks the engine settings, which the upgrade resets.

- Every case must match, first time. Any fix means running the whole set again. Whoever built the tables does not test or accept them.

- Urgent changes in PROD need your written approval and an end date. LIS upgrades are now tested too.

##### What you can and cannot tell the inspectors

- **After a clean June 23 run and PROD check:** every v12 rule, and every limit that can decide a result, was tested on both sides and matched the signed specification, and PROD holds the same tables and settings.

- **Not from the tests or the May replay:** an error rate. That takes 2,995 released results with no miss, each judged by a technologist. The replay releases 2,945, nobody has judged them, and it does not see hemolysis, flags, dilution or QC.

- **After two weeks in shadow:** about 5,800 judged results. With no more than one miss, you can say fewer than 1 in 1,000 at 95% confidence.

##### Where I went a different way from Roy

I took his "every limit, both sides" and his call for a harder pass mark. The rest differs. **Pass mark:** 100%, not 98%, which would still let one failed case in 55 through. **Number of cases:** 55, not 96, because more cases would not have found the 10 PROD misses. **One test per specimen:** no. That is 11 hours of work and an evening has three. Each test still shows its own rule code, so we know what failed. **The old 48:** 16 would no longer match their sheet. I carried 45 of the checks into the new cases and dropped 3.

## SOP-IT-017\_rev5\_Autoverification\_Test\_Procedure.docx

[Open the file](output/SOP-IT-017_rev5_Autoverification_Test_Procedure.docx) · Word document, 45 KB

**Testing Autoverification Rules**

| Document  | SOP-IT-017                         | Revision    | 5                                       |
|-----------|------------------------------------|-------------|-----------------------------------------|
| Effective | Date of the last signature below   | Replaces    | Rev 4, 10 February 2025                 |
| Owner     | LIS                                | Next review | June 2028                               |
| Copies    | LIS office, Chemistry bench binder | Related     | LAB-POL-009 Critical Value Notification |

|          | **Name**                             | **Signature** | **Date** |
|----------|--------------------------------------|---------------|----------|
| Prepared | Gary Castillo, Systems Analyst       |               |          |
| Reviewed | Nadia Moore                          |               |          |
| Approved | Dmitri Wong, MD, Laboratory Director |               |          |

#### 1. Purpose

To show two things before a change to autoverification reaches a patient result: that the rules do what the signed specification says, and that PROD runs exactly what was tested. Autoverification releases chemistry results to the report without a technologist looking at them when every rule is met.

#### 2. Scope

2.1 All chemistry results from analyzer C2 that pass through the LIS rules engine.

2.2 Use this procedure when any of these changes:

> a a limit, index limit, delta limit or flag in the rule tables, or a rule
>
> b an engine setting (any line on the ENG-SET report)
>
> c the LIS software, including vendor upgrades and patches
>
> d the C2 driver
>
> e a policy the rules depend on, such as LAB-POL-009

2.3 Run the full case list at least once a year, even if nothing has changed.

2.4 This procedure does not decide whether a limit is medically right. The Laboratory Director decides that by signing the specification.

#### 3. Who does what

| **Role**             | **Does**                                                                                                                                      |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Laboratory Director  | Signs the specification. Accepts or rejects the test run. Approves every change to PROD, including urgent ones.                               |
| Quality reviewer     | Checks the cases and expected results against the specification before the run. Reviews the results after it. Does the monthly check of PROD. |
| Systems Analyst      | Prepares the cases and the expected results. Finds the cause of every mismatch. Compares the replay output.                                   |
| LIS Analyst          | Builds the tables and settings in TEST. Exports the rule file. Loads PROD.                                                                    |
| Chemistry Supervisor | Signs the table and settings sheet. Tells the bench.                                                                                          |
| Tester               | A technologist who runs the cases and writes down what comes back.                                                                            |

3.1 The person who built the tables does not write the expected results, does not act as tester and does not accept the run.

3.2 The person who checks PROD is not the person who loaded it.

#### 4. Before the cases are written

4.1 **Signed specification.** For each rule with a number in it, the specification says whether the rule compares the value as received from the analyzer or the value as it prints. If it does not say, ask the Laboratory Director before going on.

4.2 **Signed table and settings sheet.** It lists every limit and every line of ENG-SET. Someone other than the builder checks each figure against the specification and the policies behind it.

4.3 **Release notes.** For an LIS upgrade, list every engine change and every default in the vendor's release notes. Each one that can change a disposition gets a case.

#### 5. Preparing the cases

5.1 Work out every expected result from the signed specification and the policies, before the run. Never take an expected result from the screen.

5.2 Test every limit in the tables every time, whether or not it changed. For each limit have:

> a a value exactly at the limit
>
> b a value one step past it
>
> c where the analyzer sends more decimals than the report prints, a value that prints at the limit but is not at it as received

5.3 If an earlier rule always fires first, so that a limit can never decide a result, say so in the coverage list. No case is needed for it.

5.4 For every rule have a case where it fires, a case where it does not, and a case that shows it comes before the next rule.

5.5 For delta checks, test both directions, the last minute inside the time window, the first minute outside it, one delta hold alone, two together, and a held result that must not count as the previous one.

5.6 One specimen may carry up to 12 tests. Judge each test separately. Do not put two tests together if one can change the expected result of the other, unless that is what the case is for.

5.7 For every test on every case give the disposition, the rule code and the queue. "HOLD" is not enough.

5.8 Use test patients with no result inside the delta window. A released result in TEST becomes history and cannot be deleted. For each new run use new patients, or collection times later than the patient's last result by more than the window. Do not use ZZTEST01 to ZZTEST06.

5.9 Keep a coverage list that shows which case tests each limit, rule and setting, and what is not covered.

5.10 Cases from earlier versions are reviewed each time. Keep one only if its expected result can be worked out again from the current specification.

5.11 The Quality reviewer signs the case list before the first run. After that only section 7 changes it.

#### 6. Running the cases

6.1 At start-up load the tables and compare the checksum of the .rtx file with the signed sheet. Print ENG-SET and compare every line with the sheet. If anything differs, stop.

6.2 Run the whole list, in order, in one session on one set of tables and settings. Nothing in TEST changes during a run.

6.3 Send each case once. Write down the code shown for every test. Check that each held test is in the right queue.

6.4 **The first result counts.** Do not send a case again to get a match.

6.5 A case is void only when the values sent differ from the values on the sheet. Keep the line, mark it void, note what was typed, and send the case again on a spare patient. Anything else that does not match is a mismatch.

6.6 After a mismatch write down what the screen shows and carry on with the next case.

6.7 Replay at least one week of real results and compare every line with the expected answer. The replay does not see dilution, sample indexes, flags or QC. It adds to the cases and does not replace any of them.

6.8 At close-out export the .rtx file again and write down its checksum. Put the shared settings back.

#### 7. When a case does not match

| **Cause**                                       | **What to do**                                                                                | **Run again**                                                                |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| The expected result was wrong                   | Correct it and quote the line of the specification. The Quality reviewer initials the change. | That case, if nothing in TEST changed                                        |
| The tables, a setting or a rule was built wrong | Correct the sheet and get it signed again. Then correct TEST. Allow one working day.          | Every case and the replay                                                    |
| The specification is wrong or unclear           | The Laboratory Director signs a new version. Update the cases.                                | Every case and the replay                                                    |
| TEST or the simulator failed                    | Keep the evidence. The Quality reviewer agrees the cause.                                     | Every case that could have been affected. If that is not certain, every case |

7.1 Every mismatch gets a line on the mismatch record (Appendix B). "It worked the second time" is not a cause.

7.2 A run may go ahead with a fault that is already known, to find others early. The fault is written on the sheet beforehand. That run cannot be accepted.

#### 8. Acceptance standard

8.1 A ruleset is accepted only when all of these are true:

> a Every case on the signed list was run, in one run, on exactly the tables and settings that will go to PROD.
>
> b Every test on every case matched on disposition, rule code and queue, the first time.
>
> c Every line of the replay matched.
>
> d Every mismatch from this and earlier runs of the version is closed under section 7.
>
> e The tester did not build the tables.
>
> f The checksum and the ENG-SET print are attached, and the Quality reviewer has signed.

8.2 The standard is 100 percent. There is no pass mark below that and nobody may judge that a mismatch does not matter. In February 2025 two cases that did not match were accepted under the 95 percent mark. Both were real faults, and both let patient results out that should have been held.

8.3 If 8.1 is not met the ruleset does not go live. The Laboratory Director may sign a changed specification, and then the cases are run again.

8.4 Any change to the tables, a setting or the software after the run cancels the acceptance.

8.5 The Laboratory Director accepts or rejects the run in writing (Appendix A).

#### 9. Moving to PROD

9.1 Set MODE to SHADOW first. In SHADOW the engine works out a disposition for every result but releases none of them.

9.2 Import the accepted .rtx file. Do not type anything into the rule tables.

9.3 Export the tables from PROD and compare the checksum with the accepted one. They must be the same.

9.4 Set the engine settings from the signed sheet. They are not in the .rtx file, and an installation or upgrade puts them back to the vendor's defaults. Print ENG-SET. A second person compares every line.

9.5 On patient ZZPROD type in check cases for each setting that differs from the default, each new rule, and limits on both sides. Entry by hand skips the instrument driver, so dilution, indexes and flags are not tested this way.

9.6 Check the audit lines of the first 10 specimens from C2. The sample indexes must be there.

9.7 If any step fails, leave MODE on SHADOW. Change MODE to LIVE only when the Laboratory Director has agreed in writing and steps 9.2 to 9.5 are signed (Appendix C).

9.8 Tell the bench in writing that the new version is in, what changed, whether it is in SHADOW or LIVE, and whom to call.

#### 10. After go-live

10.1 Once a month, and after any work on the LIS, the Quality reviewer compares the PROD checksum and ENG-SET print with the accepted ones. Any difference without an open urgent change form is an incident.

10.2 If a result is released that should have been held, set MODE to SHADOW until the cause is known. The Laboratory Director decides when to go back to LIVE.

10.3 In the incident log give the step that failed: specification, case, build, move to PROD, change outside this procedure, or a failure that was accepted. "Insufficient testing" is not a cause.

#### 11. Urgent changes

11.1 First choice: do not change a limit. Set the QC status of the test to not in control, or set MODE to SHADOW. Either way results wait for a technologist.

11.2 If a limit has to change the same day, it may only be changed to hold more results. A change that releases more goes through the whole procedure.

11.3 The Laboratory Director approves it in writing before it is made. E-mail is enough. A phone call is not.

11.4 One person makes the change. A second checks it on ZZPROD at the new limit and one step past it.

11.5 The form (Appendix D) gives an end date no more than 7 days away. On that date import the accepted .rtx file again and compare the checksums. That is how the change is taken out.

11.6 If the change is to stay, start this procedure before the end date.

#### 12. What the results can be used to say

12.1 A passing run shows that the rules do what the specification says at every point tested. The cases are chosen to sit on the limits. They are not a sample of patient results, so no error rate can be worked out from them.

12.2 The replay shows the same thing on real results. It compares the rules with the specification, not with a technologist's judgment.

12.3 An error rate needs results from ordinary work that the rules would release, with none left out. A technologist judges each one against written criteria without seeing the rule's answer. SHADOW mode makes this possible before anything is released.

12.4 To say with 95 percent confidence that fewer than 1 in 1,000 released results should have been held, at least this many must be judged:

| **Results found that should have been held** | **Released results that must be judged** |
|----------------------------------------------|------------------------------------------|
| 0                                            | 2,995                                    |
| 1                                            | 4,742                                    |
| 2                                            | 6,294                                    |
| 3                                            | 7,752                                    |

12.5 Set the number before starting. Results on the same tube are not independent, so collect well over the minimum and cover at least two full weeks.

#### 13. Records

13.1 Keep for each version: the signed specification, the table and settings sheet, both ENG-SET prints, the .rtx file and its checksum, the workbook as filled in, the mismatch record, the replay output, and Appendices A, C and D.

13.2 Keep them while the version is in use and for at least 2 years after it is replaced.

13.3 Keep every old revision of this procedure, with the dates it was in use, for at least 2 years after it is replaced. Nothing kept under rev 4 is discarded under its 12-month rule.

#### 14. Revision history

| **Rev** | **Date**    | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                             | **By**      |
|---------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1       | 12 Jun 2018 | First issue                                                                                                                                                                                                                                                                                                                                                                                                                            | A. Yang     |
| 2       | 9 Sep 2020  | Regression pack added                                                                                                                                                                                                                                                                                                                                                                                                                  | A. Yang     |
| 3       | 4 Mar 2022  | Simulator replaces manual entry                                                                                                                                                                                                                                                                                                                                                                                                        | A. Yang     |
| 4       | 10 Feb 2025 | Urgent changes section added. New lab address.                                                                                                                                                                                                                                                                                                                                                                                         | A. Yang     |
| 5       | 12 Jun 2026 | Rewritten. LIS upgrades and engine settings in scope. Builder, tester and reviewer separated. Expected results come from the specification. Code and queue recorded for each test. All cases must match. Tables move by file and are not typed. Monthly check of PROD. Urgent changes need written approval and an end date. Records kept at least 2 years. Appendix B (regression pack) withdrawn; each version has its own workbook. | G. Castillo |

#### Appendix A. Test summary and acceptance

| **Ruleset and specification**                          |     |
|--------------------------------------------------------|-----|
| **LIS version**                                        |     |
| **Reason for the test**                                |     |
| **Date of the acceptance run**                         |     |
| **Tester**                                             |     |
| **Tables built by**                                    |     |
| **Cases on the signed list**                           |     |
| **Cases that matched, first time**                     |     |
| **Cases void, and why**                                |     |
| **Replay: results compared / different**               |     |
| **Mismatches on record / closed**                      |     |
| **.rtx checksum at start-up**                          |     |
| **.rtx checksum at close-out**                         |     |
| **ENG-SET print attached, every line matches (Y / N)** |     |

All of section 8.1 is met: Yes / No

|                  | **Name** | **Signature** | **Date** |
|------------------|----------|---------------|----------|
| Systems Analyst  |          |               |          |
| Quality reviewer |          |               |          |

Laboratory Director: Accepted / Rejected Start in: SHADOW / LIVE SHADOW until: \_\_\_\_\_\_\_\_\_\_

|                     | **Name** | **Signature** | **Date** |
|---------------------|----------|---------------|----------|
| Laboratory Director |          |               |          |

#### Appendix B. Mismatch record

| **Case, date** | **Test** | **Expected** | **Seen** | **Cause (section 7)** | **What was done** | **Run again, result** | **Reviewer** |
|----------------|----------|--------------|----------|-----------------------|-------------------|-----------------------|--------------|
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |
|                |          |              |          |                       |                   |                       |              |

#### Appendix C. Move to PROD

| **Step** | **Check**                                                                       | **Done by** | **Time** |
|----------|---------------------------------------------------------------------------------|-------------|----------|
| 1        | MODE set to SHADOW                                                              |             |          |
| 2        | Accepted .rtx file imported                                                     |             |          |
| 3        | PROD checksum: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Same as accepted: Y / N |             |          |
| 4        | Engine settings entered from the signed sheet                                   |             |          |
| 5        | ENG-SET printed. Every line compared by a second person                         |             |          |
| 6        | Check cases on ZZPROD all as expected                                           |             |          |
| 7        | Laboratory Director's written decision attached: SHADOW / LIVE                  |             |          |
| 8        | MODE now set to: \_\_\_\_\_\_\_\_\_\_\_\_                                       |             |          |
| 9        | Bench told in writing                                                           |             |          |
| 10       | First 10 specimens from C2 checked, indexes present                             |             |          |

|               | **Name** | **Signature** | **Date** |
|---------------|----------|---------------|----------|
| Loaded by     |          |               |          |
| Second person |          |               |          |

#### Appendix D. Urgent change

| **Incident or ticket number**                               |     |
|-------------------------------------------------------------|-----|
| **Test and limit**                                          |     |
| **Figure now / figure wanted**                              |     |
| **Holds more results than before (must be Y)**              |     |
| **Why QC status or SHADOW mode will not do**                |     |
| **Laboratory Director's written approval attached (Y / N)** |     |
| **Changed by, date and time**                               |     |
| **Checked on ZZPROD by: at the limit / one step past**      |     |
| **End date (7 days or less)**                               |     |
| **Accepted .rtx file imported again by, date and time**     |     |
| **PROD checksum same as accepted (Y / N)**                  |     |
| **Closed by Quality reviewer, date**                        |     |
