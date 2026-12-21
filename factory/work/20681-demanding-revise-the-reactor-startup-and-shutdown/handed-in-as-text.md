# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OP-02\_Rev12\_Change\_Package.docx

[Open the file](output/OP-02_Rev12_Change_Package.docx) · Word document, 60 KB

**OP-02 Rev. 12, Reactor Startup, Operation and Shutdown**

Change package, WO-26-0217. For Denise Goldberg and Debra Lane.

**Before anything else: do not start up until FT-1 is reset.** The fuel temperature scram is set at 480 °C. The January shuffle put the instrumented element in C-7, where TS 2.2 allows no more than 440 °C. The log shows 480 °C at every prestart from January 27 to February 13, so runs 3181 to 3194 were made outside TS 2.2. The highest fuel temperature logged was 356 °C. If the reactor is running when you read this, shut it down. The 1 MW runs planned for February 18 to 20 have to wait until the actions marked "Before next startup" are done.

**This cannot go as a minor change.** It follows a license amendment, changes limits and adds and removes steps. TS 6.4 and AP-01 2.0 make that substantive, so the ROC reviews it at a meeting before use. March 26 is too late: TC-26-01 and TC-26-02 expire March 4 and cannot be renewed, and Amendment 22 has to be implemented by March 18. A special meeting on Monday, March 2 works, by video if needed.

**What we need from you**

| **Who**           | **Action**                                                                                                                   | **By**                         |
|-------------------|------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| Denise, Brandon   | Reset FT-1 to 440 °C or less (420 °C suggested) and test it.                                                                 | Before next startup            |
| Brandon           | Confirm HV-2 is operable after the February 6 trip (g) 5), and that turning the key OFF removes rod magnet power (g) 7).     | Before next startup            |
| Denise            | Issue a new temporary change to the interim instructions. Text is in g) 4.                                                   | Before next startup            |
| Denise, Brandon   | Pull the laminated card and console page HP-12. Both give wrong limits (f).                                                  | Before next startup            |
| Debra             | Authorize operation to resume, in writing (TS 6.6.2).                                                                        | Before next startup            |
| Debra             | Telephone the NRC about FT-1, then report in writing within 14 days (g) 2).                                                  | Next working day (Wed. Feb 18) |
| Debra             | Ask David in writing for special ROC meetings on March 2 and 16 (g) 3).                                                      | Now                            |
| Brandon, operator | Walk Rev. 12 through at the console with the reactor shut down (g) 7).                                                       | Tue. Feb 24                    |
| Denise            | Have a second person check the calculations and the 50.59 answers (d, e).                                                    | Tue. Feb 24                    |
| Denise            | Send both documents, with any changes, to all ROC members for March 2.                                                       | Wed. Feb 25                    |
| Brandon           | Set the HI SUR alarm to 3.7 DPM (now 5.0) and confirm it (step 6.6).                                                         | Before March 3                 |
| Denise, Debra     | After the ROC: approve, brief operators, make Rev. 12 effective.                                                             | Tue. March 3                   |
| Denise            | Send revised OP-03 and OP-07 to all ROC members for March 16. Both need ROC review and must be in effect by March 18 (g) 6). | Wed. March 11                  |

**What changed**

• Steps, positions and limits match the new console. The range switch and recorders are gone.

• Core XXIV numbers. Shim 2 is now the strongest rod. With the experiment allowance, excess is limited to \$4.57 in practice, not the \$4.80 in Amendment 22. The margin today is \$0.75; the limit is \$0.50.

• Drives stay at NORMAL, servo stays REG + SH1. Brandon's figures use average rod worth. At the steep part of the curve, Shim 2 at FAST gives \$0.19 per second and the three-rod group \$0.27. The limit is \$0.16.

• Every startup has a written critical position and limits, corrected for xenon and experiments (Attachment B, Part 1). Rod steps drop from 10% to 2% near critical.

• The cadmium carrier, void can and beryllium insert move only with all rods in. A quick move at 1 MW can scram the reactor. This affects irradiation and class schedules (g) 8).

• A restart after a scram needs the cause found and corrected, the SRO's agreement and an SRO on site.

• University reactor students may take the controls under a licensed operator (5.6c). The ROC decides this.

• All 24 comments are answered: 6 accepted, 9 accepted with changes, 9 not accepted.

**Also worth knowing**

• **February 6 restart.** Tamika agreed by phone but was off site. TS 6.1.3.2 requires an SRO at the facility for that. No cause was found for the trip. The wording in CAR-25-07 has the same gap. See g) 5.

• **Hiroshi's 60-hour run.** Rev. 12 allows it on one checklist, but pool temperature could reach our 45 °C limit in about a day, and xenon may use up most of the excess. See g) 9.

#### a) Procedure, revision, preparer, class of change

[TABLE]

#### b) Summary of changes

Main step numbers are kept where other documents point to them (5.6, 8.1 to 8.7, 9.6, 11.4, 12.1, 12.2, 12.4, Attachments A, B, D).

| **Rev. 11**           | **Rev. 12**                          | **What changed**                                                                                                                                                                                                      | **Basis**                            |
|-----------------------|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Cover, 2.1, 3.1       | Cover, 2.1, 3.1, 3.3, 3.8, 3.9, 13.2 | Digital console, Amendment 22, control room telephone. References and list of attachments updated.                                                                                                                    | MOD-25-03; comment 24                |
| none                  | 2.3                                  | Values are tied to Core XXIV and to the IFE in C-7.                                                                                                                                                                   | TS 2.2, 4.1, 4.2.3                   |
| 4.1                   | 4.1, 11.3, 11.6                      | "Secured" now has all four TS conditions. Rev. 11 left out work on drives and experiment movement.                                                                                                                    | TS 1                                 |
| 4.2                   | 4.2, 4.3, 4.4                        | Excess is defined in the reference core condition. 64-hour rule for xenon. Shutdown margin defined.                                                                                                                   | TS 1, 3.1.2; calc. d) 7              |
| 4.3, 6.9              | 4.5, 6.9, 8.3, Att. B Part 1         | ECP 391 units becomes 40%. Band of 60 units becomes 6%. For every startup outside the reference condition, or with experiments installed, the SRO records a corrected ECP on a new worksheet. The band moves with it. | SP-26-01; log; calc. d) 5, 8         |
| 8.5                   | 8.5                                  | Steps of 100 units become 10%, only up to 10% below the ECP. From there, 2% or less until critical. No rod goes above the upper limit.                                                                                | Calc. d) 8                           |
| 4.4                   | 4.6                                  | TS definition of unscheduled shutdown.                                                                                                                                                                                | TS 1                                 |
| 4.5 and all positions | 4.7 and all positions                | Units 0 to 960 become percent withdrawn.                                                                                                                                                                              | MOD-25-03; calc. d) 5                |
| none                  | 4.8, 4.9, 4.11                       | Definitions of startup rate and continuous run, and abbreviations.                                                                                                                                                    | MOD-25-03; comments 1, 10            |
| 5.1, 5.2              | 5.1, 5.2                             | Second person is "designated" and "able to carry out written instructions".                                                                                                                                           | TS 6.1.3.1                           |
| 5.3                   | 5.3, 4.10, 9.11                      | SRO at the facility also for recovery from an unscheduled shutdown or significant power reduction.                                                                                                                    | TS 6.1.3.2; 10 CFR 50.54(m)(1)       |
| 5.5                   | 5.5                                  | Covers other apparatus too, not only experiments, and at all times. "Approve" becomes "knowledge and consent".                                                                                                        | TS 6.1.3.3; 10 CFR 50.54(j)          |
| 5.6                   | 5.6                                  | Students in University reactor courses may take the controls, with a licensed operator directing and present.                                                                                                         | Comment 20; 10 CFR 55.13             |
| 5.7                   | 5.7, 5.8, 5.9, 7.11                  | Shift list and fatigue rule for long runs. Attachment C is reviewed at turnover with the log.                                                                                                                         | ROC minutes 2025-Q4, item 6          |
| 6.2, A7               | 6.2, A14                             | Fuel temperature scram limit 500 °C becomes 440 °C.                                                                                                                                                                   | TS 2.2; calc. d) 1                   |
| 6.3, Att. C           | 6.3, Att. C                          | Normal band 400 to 430 °C becomes 340 to 370 °C, or to 375 °C with the pool above 40 °C.                                                                                                                              | Log; calc. d) 6                      |
| 6.5, B3 to B5         | 6.5, Att. B                          | TS excess limit \$4.80; procedure limit \$4.57. Constant \$5.45 becomes \$5.19, less \$0.12 for experiments. Correction for installed experiments. Larger of the day's value and \$4.32 is used.                      | TS 3.1.2, 3.1.3; calc. d) 2, 3       |
| 6.6, 8.8              | 6.6, 8.8, 8.11                       | Period 10 s becomes 2.6 DPM; 7 s becomes 3.7 DPM.                                                                                                                                                                     | Calc. d) 5                           |
| 6.7, 8.11, 9.3        | 6.7, 7.9, 8.12, 9.3                  | NORMAL speed only; servo group REG + SH1; band 30 to 75%. Step to check the group before AUTO. Trim sequence, since any rod button drops AUTO.                                                                        | TS 3.2.2; TC-26-02; calc. d) 4, 5    |
| 6.11                  | 6.11                                 | "Should not" leave the control room becomes "shall not".                                                                                                                                                              | TS 6.1.3.1; AP-01 5.3                |
| 6.12                  | 6.12, 6.13                           | One Attachment A covers a continuous run. Midnight shutdown removed. No extension of TS intervals.                                                                                                                    | TS 1 "Daily"; comments 10, 22        |
| none                  | 6.14, 9.8 to 9.10                    | Actions for high pool temperature, loss of a required channel, and loss of exhaust.                                                                                                                                   | TS 3.2, 3.3, 3.5, 3.6                |
| 7.8                   | 7.8                                  | Wording tightened: the second person is "not the RO". Commitment C-1 is kept.                                                                                                                                         | C-1; AP-01 3.3; comment 19           |
| Note after 7.8        | Note and 7.10                        | Source interlock at 2 cps becomes the NLW-1 low signal block. Raising detector high voltage by the operator is removed, since that supply feeds a scram.                                                              | TS 3.2.5; MOD-25-03                  |
| 8.1                   | 8.1                                  | The SRO's name is logged.                                                                                                                                                                                             | TS 6.1.3.2                           |
| 8.3, 8.5, 8.6, 8.8    | 8.3, 8.5, 8.6, 8.8                   | Range switch removed. 10 W is given as 1 × 10⁻³ % on NLW-1.                                                                                                                                                           | MOD-25-03; comment 3                 |
| 8.9                   | 8.9, 8.11b                           | Channel comparison split. NPP-1 and NPP-2 read 0 to 120% and cannot be compared at 0.1% (1 kW), so they are compared at 25%. The reference to step 7.6.3, which does not exist, is gone.                              | MOD-25-03                            |
| 8.10                  | 8.10                                 | Pumps before 10% (100 kW), not 200 kW. Flow 330 to 360 gpm. Diffuser start and bridge check are steps.                                                                                                                | TC-26-03; comments 14, 18            |
| Cautions after 8.11   | Before 8.4 and 8.10                  | Moved ahead of the steps they protect. Actions taken out of them.                                                                                                                                                     | AP-01 5.4; comment 18                |
| 9.1, Att. C           | 9.1, Att. C                          | Readings every 2 hours, on a form with spaces. Room pressure and continuous air monitor added.                                                                                                                        | TS 4.3; comment 21                   |
| 9.2                   | 9.2                                  | Action added: if either channel goes above 100%, lower the demand or insert a rod.                                                                                                                                    | TS 3.1.1                             |
| 9.6                   | 9.6                                  | Consent rule kept. Call, consent and log are separate lines. Experiments worth more than \$0.08 (E-09, E-12, E-15) are moved only with all rods in, and the C-1 check is repeated before restart.                     | TS 6.1.3.3; C-1; calc. d) 9          |
| 9.7                   | 9.7                                  | Also covers the console dropping to manual. Return to AUTO is by step 8.12.                                                                                                                                           | MOD-25-03                            |
| 10.4                  | 10.4                                 | Period of -80 s becomes about -0.3 DPM. Shutdown time logged. If a rod is not in, go to 12.1.                                                                                                                         | Calc. d) 5                           |
| 11.3                  | 11.7                                 | RO stays until "Reactor secured" is logged and any RSR unloading is finished.                                                                                                                                         | Comment 17                           |
| 11.4                  | 11.4, 11.5                           | 30-minute wait, survey and 100 mR/h stop for the RSR.                                                                                                                                                                 | Comment 17                           |
| 12.1                  | 12.1                                 | "Remove magnet power at the key switch" becomes "turn the key switch OFF". Whether the key removes rod magnet power on the new console is not confirmed. See g) 7.                                                    | MOD-25-03 does not say               |
| 12.3                  | 12.3                                 | First-out alarm and historian in place of annunciators and charts. Shutdown time logged.                                                                                                                              | MOD-25-03                            |
| 12.4, 12.5            | 12.4, 12.5                           | Restart only with cause known and corrected, SRO agreement by telephone and SRO at the facility. "Or the scram was spurious" deleted. If no cause is found, the reactor is secured and stays shut down.               | CAR-25-07; TS 6.1.3.2, 6.6.2         |
| none                  | 12.6                                 | SRO checks the event against the TS list of NRC reports.                                                                                                                                                              | TS 6.7.2; comment 13                 |
| 12.6                  | 12.7                                 | Renumbered. No other change.                                                                                                                                                                                          | New step 12.6                        |
| 6.4; Att. A, A3       | 6.4, A3                              | Pool temperature acceptance is 45 °C, our administrative limit, with the 48 °C TS limit shown. COOLING screen is compared with the bridge gauge, within 0.2 ft and 2 °C.                                              | TS 3.3; AP-01 5.8; TC-26-01, item T3 |
| Att. A, A4 to A8      | A9 to A16                            | PAT-1, with printed trip values compared with the TS.                                                                                                                                                                 | TS 4.2.4; MOD-25-03                  |
| Att. A, A9, A10       | A7, A8                               | Manual scram and pool level tests kept. PAT-1 does not cover them.                                                                                                                                                    | TS 4.2.4                             |
| none                  | A6                                   | CSC watchdog test. Done before PAT-1 because it clears the PAT-1 page.                                                                                                                                                | TS 3.2.4 item 5                      |
| Att. A, A11           | **Removed**                          | Period alarm test. The HI SUR alarm is not a TS channel, and the closeout describes no operator test for it. See g) 7.                                                                                                | MOD-25-03                            |
| Att. A, A12, A13      | A5, A4                               | Recorders become a historian check. Intercom becomes desk telephone.                                                                                                                                                  | Comments 3, 24                       |
| Att. D                | Att. D                               | Core XXIV worths. Added a table in tenths of a percent so the operator does not interpolate.                                                                                                                          | SP-26-01; calc. d) 2                 |
| Throughout            | Throughout                           | TS and commitment numbers after steps; one action per step; hold points marked. C-1 and C-2 kept (7.8, 7.1, 11.2).                                                                                                    | AP-01 3.3, 5.0; comment 23           |

#### c) Comments and dispositions

24 comments: 6 accepted, 9 accepted with changes, 9 not accepted. Comments are shortened here. Step numbers in the last column are Rev. 12.

| **No.** | **From**     | **Rev. 11 step**          | **Comment**                                         | **Disposition**           | **Rev. 12 step and reason**                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|--------------|---------------------------|-----------------------------------------------------|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | J. Bailey    | 6.6, 8.8, A11             | Say SUR, keep the numbers.                          | **Accepted with changes** | 6.6, 8.8, 8.11, 10.4. SUR is used everywhere, but the numbers have to change. 10 s is 2.6 DPM and 7 s is 3.7 DPM. "10 DPM" would be a 2.6-second period.                                                                                                                                                                                                                                                    |
| 2       | J. Bailey    | 4.5, 8.5, 8.11, 9.3, Att. | Convert units to percent.                           | **Accepted with changes** | All converted and rounded to the safe side. The REG band is 30 to 75% for REG and SH1, from TC-26-02, not a straight conversion. See calc. d) 5.                                                                                                                                                                                                                                                            |
| 3       | W. Lopez     | 8.3, 8.5, 8.8, A12        | Delete range switch and recorders.                  | **Accepted with changes** | Both removed. A5 checks that the historian is recording, since it replaces the charts.                                                                                                                                                                                                                                                                                                                      |
| 4       | D. Goldberg  | 6.5, B3                   | Excess limit is \$4.80.                             | **Accepted with changes** | 6.5, B8. \$4.80 is shown as the TS limit. Core XXIV reaches the \$0.50 shutdown margin limit first, at \$4.57, so \$4.57 is the procedure limit.                                                                                                                                                                                                                                                            |
| 5       | J. Bailey    | 6.9, 8.5                  | New ECP.                                            | **Accepted**              | 4.5, 6.9, 8.5, Attachment B Part 1. 40% banked, from the January 29 critical. Midweek xenon moves it to about 45%, so there is a worksheet for the corrected value.                                                                                                                                                                                                                                         |
| 6       | B. Hernandez | 8.11, 9.3                 | FAST for shimming; three-rod servo group at NORMAL. | **Not accepted**          | 6.7. Full worth over full stroke gives the average rate. TS 3.2.2 limits the maximum. Near mid-stroke, Shim 2 at FAST is \$0.19 per second, and REG + SH1 + SH2 at NORMAL is \$0.27. The three-rod group exceeds \$0.16 even at SLOW. See calc. d) 4. One speed setting applies to every rod, so FAST cannot be offered for the weaker rods only.                                                           |
| 7       | J. Bailey    | 6.3, Att. C               | Change the fuel temperature band to what we see.    | **Accepted with changes** | 6.3, Att. C. Now 340 to 370 °C, or to 375 °C with the pool above 40 °C. The element moved from B-4 to C-7, which also lowers the allowed scram setting from 500 to 440 °C. See page 1.                                                                                                                                                                                                                      |
| 8       | W. Lopez     | Att. B, 8.7               | Use the latest daily excess for the TS.             | **Not accepted**          | B7. The limits apply cold and xenon free. The drop from \$4.32 to about \$3.65 through the week is xenon, which decays away over a weekend and takes the extra margin with it. The daily value is still recorded as a check on the core.                                                                                                                                                                    |
| 9       | W. Lopez     | Att. A                    | Replace A4 to A11 with PAT-1 alone.                 | **Not accepted**          | A6 to A16. PAT-1 does replace five of the old tests. It does not exercise the manual scram, the CSC watchdog or the pool level scram, and TS 4.2.4 requires those daily. The order is set so the CSC restart comes first and PAT-1 is run once.                                                                                                                                                             |
| 10      | H. Cooper    | 6.12                      | One checklist for a continuous run.                 | **Accepted with changes** | 6.12. The TS definition of "Daily" allows it: the checks are done before an operation extending more than one day. A shutdown on a later day means a new Attachment A before restart. The shift list is required first (5.8).                                                                                                                                                                               |
| 11      | H. Cooper    | 9.6                       | PTS transfers below \$0.10 without a call.          | **Not accepted**          | 9.6. 10 CFR 50.54(j), through TS 6.1.3.3, requires the knowledge and consent of the operator at the controls for anything that may affect reactivity. It has no lower worth limit. Removing the cadmium carrier adds \$0.31, so it is now moved only with all rods in (9.6a). The call can be short: sample and direction. The log for February 9, 11 and 13 says "console notified"; it has to be consent. |
| 12      | T. Warren    | 12.4                      | Fold in CAR-25-07 action 2.                         | **Accepted with changes** | 12.4. The CAR sentence is in word for word, and "spurious" is gone. SRO presence at the facility is added, because a telephone call alone does not meet TS 6.1.3.2 and 10 CFR 50.54(m)(1).                                                                                                                                                                                                                  |
| 13      | T. Warren    | 12.6                      | 4-hour NRC call under 50.72 for any scram.          | **Not accepted**          | 12.6. 10 CFR 50.72 applies to power reactors. Our reports are in TS 6.7.2: by telephone no later than the next working day and in writing within 14 days, for the events listed there. A scram alone is not one of them. You were right that the procedure was silent, so the list is now in.                                                                                                               |
| 14      | W. Lopez     | 8.10                      | Pumps before 100 kW.                                | **Accepted**              | 8.10. As TC-26-03, given as 10%, which is what the console shows.                                                                                                                                                                                                                                                                                                                                           |
| 15      | B. Hernandez | 11.3                      | Drive maintenance with no operator once secured.    | **Not accepted**          | 4.1, 11.3, 11.6. Under the TS, work on a drive that is still coupled to its rod means the reactor is not secured, so a licensed operator and a second person are needed. If the drive is first physically decoupled, it can be secured and the work can go on without them.                                                                                                                                 |
| 16      | H. Cooper    | 6.1                       | Up to 105% for irradiation runs.                    | **Not accepted**          | 6.1. TS 3.1.1 limits steady power to 1.0 MW. The 110% setting is a scram, not operating room. Going higher needs a license amendment.                                                                                                                                                                                                                                                                       |
| 17      | B. Berry     | 11.4                      | Wait, survey and stop point for the RSR.            | **Accepted**              | 11.4. Your wording, one action per line. Time counts from the logged shutdown time.                                                                                                                                                                                                                                                                                                                         |
| 18      | B. Berry     | 8.10 area                 | Move the bridge and diffuser caution ahead.         | **Accepted**              | Warning before 8.10. The transient rod caution had the same problem and now sits before 8.4.                                                                                                                                                                                                                                                                                                                |
| 19      | J. Bailey    | 7.8                       | Delete the second person check.                     | **Not accepted**          | 7.8. This is commitment C-1, made to the NRC in September 2008 in reply to Notice of Violation 50-618/2008-201. The step now adds "not the RO". It cannot be removed without ROC agreement and a letter to the NRC. The \[C-1\] tag stays so the reason is not lost again.                                                                                                                                  |
| 20      | D. Kelley    | 5.6                       | NE 435 students at the controls.                    | **Accepted with changes** | 5.6c. 10 CFR 55.13 allows it for students as part of their training, under the direction and in the presence of a licensed operator. Those words are added. It is a change of intent for the ROC to decide.                                                                                                                                                                                                 |
| 21      | J. Bailey    | 9.1, Att. C               | Readings every 2 hours.                             | **Accepted with changes** | 9.1, Att. C. TS 4.3 allows up to 4 hours for pool temperature and level. A first reading at power is added.                                                                                                                                                                                                                                                                                                 |
| 22      | T. Warren    | 6.12                      | State a 25% extension on surveillance.              | **Not accepted**          | 6.13. TS Section 1 sets its own maximum intervals, such as 15 months for annual and 10 days for weekly. They already include the flexibility. Another 25% would exceed them.                                                                                                                                                                                                                                |
| 23      | D. Kelley    | General                   | TS number after each TS step.                       | **Accepted**              | Throughout.                                                                                                                                                                                                                                                                                                                                                                                                 |
| 24      | D. Goldberg  | Cover                     | Telephone 4417; intercom gone.                      | **Accepted**              | Cover, A4. Please confirm the number: 4417 is also the extension in your signature line.                                                                                                                                                                                                                                                                                                                    |

#### d) Calculations

Rod data are from SP-26-01, "Rod calibration". No calculation here has been independently checked. A second person should initial each one by Tuesday, February 24, before the package goes to the ROC.

##### 1. Fuel temperature scram

| **Item**                        | **Value**                             | **Source**                                           |
|---------------------------------|---------------------------------------|------------------------------------------------------|
| IFE in service                  | 8014TC                                | MOD-25-03                                            |
| Position                        | C-7 (the old IFE, 7203TC, was in B-4) | SP-26-01 Grid loading; Move list 18, 19              |
| Maximum setting, C ring         | 440 °C                                | TS Table 2-1                                         |
| Setting as left and as tested   | 480 °C, which is 40 °C too high       | MOD-25-03; log, 14 prestarts                         |
| Highest fuel temperature logged | 356 °C                                | Log, January 27 to February 13                       |
| Suggested setting               | 440 - 20 = 420 °C                     | Keeps the 20 °C margin used before (480 against 500) |

420 °C leaves 64 °C above the highest reading. SC-19-02, the set point basis, was not in the ticket and has to be revised to confirm the 20 °C allowance.

##### 2. Rod totals and shutdown margin constant

| **Rod** | **Steps added (\$)**                                                                          | **Total (\$)** | **Core XXIII (\$)** |
|---------|-----------------------------------------------------------------------------------------------|----------------|---------------------|
| TR      | 0.077 + 0.212 + 0.312 + 0.304 + 0.295 + 0.287 + 0.175 + 0.048                                 | 1.71           | 1.80                |
| SH1     | 0.077 + 0.197 + 0.262 + 0.294 + 0.278 + 0.280 + 0.313 + 0.295 + 0.241 + 0.123                 | 2.36           | 2.94                |
| SH2     | 0.069 + 0.190 + 0.249 + 0.285 + 0.270 + 0.298 + 0.304 + 0.299 + 0.323 + 0.309 + 0.290 + 0.134 | 3.02           | 2.41                |
| REG     | 0.086 + 0.209 + 0.235 + 0.218 + 0.214 + 0.158                                                 | 1.12           | 1.24                |

All rods: 1.71 + 2.36 + 3.02 + 1.12 = \$8.21. The most reactive rod was SH1 and is now SH2. Constant: 8.21 - 3.02 = **\$5.19**. (Rev. 11: 8.39 - 2.94 = \$5.45.)

Attachment D uses a smooth curve (monotonic cubic) through the cumulative step worths. It gives \$4.32 at the January 29 critical (40.2, 40.0, 40.1%) and matches all ten logged daily values from February 2 to 13 to the cent.

##### 3. Excess limit and shutdown margin

Experiment allowance: TS 3.1.2(c) uses the highest worth non-secured experiment in its most positive state. The void can (E-12) is largest at -\$0.48, and its most positive state is out of the core, which is how the \$4.32 was measured: \$0.00. The beryllium insert (E-15) adds \$0.12 when in. The larger, \$0.12, is used.

| **Case**                         | **Arithmetic**     | **Result**                        |
|----------------------------------|--------------------|-----------------------------------|
| Margin now                       | 5.19 - 0.12 - 4.32 | **\$0.75** (limit \$0.50 or more) |
| Margin if excess were \$4.80     | 5.19 - 0.12 - 4.80 | \$0.27, not allowed               |
| Largest excess that keeps \$0.50 | 5.19 - 0.12 - 0.50 | **\$4.57**                        |
| With the beryllium insert in     | 4.57 + 0.12        | \$4.69, below the \$4.80 TS limit |
| February 2, as logged            | 5.45 - 4.32        | \$1.13; correct value \$0.75      |
| February 12, as logged           | 5.45 - 3.64        | \$1.81; correct value \$0.75      |


… (the rest is in the original file)

## OP-02\_Rev12\_Startup\_Operation\_Shutdown.docx

[Open the file](output/OP-02_Rev12_Startup_Operation_Shutdown.docx) · Word document, 59 KB

**SONORAN STATE UNIVERSITY  
CATALINA RESEARCH REACTOR FACILITY**

**OPERATING PROCEDURE OP-02  
REACTOR STARTUP, OPERATION AND SHUTDOWN  
Revision 12**

| **Level of use**           | **Continuous use at the console (Sections 7, 8, 10, 11, 12 and Attachments A, B). Reference use (all others).**  |
|----------------------------|------------------------------------------------------------------------------------------------------------------|
| **Applies to**             | Digital control console (MOD-25-03), Core XXIV, Technical Specifications Amendment 22                            |
| **Prepared**               | Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_ |
| **Reviewed**               | Reactor Supervisor (Level 3) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_              |
| **ROC review**             | Meeting \_\_\_\_\_\_\_\_\_\_\_\_\_ Chair \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_    |
| **Approved**               | Director (Level 2) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_      |
| **Effective**              |                                                                                                                  |
| **Biennial review**        |                                                                                                                  |
| **Control room telephone** | 4417                                                                                                             |

#### 1.0 PURPOSE

1.1 This procedure gives the steps to check out, start up, operate and shut down the reactor in steady-state mode, and to respond to an unscheduled shutdown.

#### 2.0 SCOPE

2.1 Applies to steady-state operation up to 1 MW with the digital control console. Pulse mode is in OP-03.

2.2 Fuel movement (OP-06) and rod calibration (OP-07) are not covered.

2.3 The rod worths, critical position, shutdown margin constant, experiment worths and fuel temperature scram limit in this procedure are for Core XXIV, with instrumented fuel element (IFE) 8014TC in grid position C-7. After any change in core configuration, control rods or IFE position, the reactor shall not be operated under this procedure until these values have been revised. \[TS 2.2, 4.1, 4.2.3\]

#### 3.0 REFERENCES

3.1 Facility Operating License R-141 and Technical Specifications (TS), Amendment 22

3.2 Safety Analysis Report (SAR), Chapters 4, 7 and 13

3.3 OP-03 Pulse Operation; OP-06 Fuel Handling; OP-07 Control Rod Calibration; OP-10 Surveillance Schedule

3.4 EP-01 Emergency Plan Implementing Procedure

3.5 RP-06 Pneumatic Transfer System; RP-04 Sample Handling

3.6 AP-01 Procedure Control and Writer's Guide

3.7 10 CFR 50.54, 10 CFR 50.59, 10 CFR Part 55

3.8 SP-26-01 Core XXIV Startup Physics Record; MOD-25-03 Control Console Replacement Closeout

3.9 ROC commitment register: C-1 (second person verifies experiments), C-2 (console key control)

#### 4.0 DEFINITIONS

4.1 Reactor secured: all four of the following are true. \[TS 1\]

> a\. All control rods are fully inserted.
>
> b\. The console key switch is OFF and the key is removed.
>
> c\. No work is in progress on core fuel, core structure, installed control rods or control rod drives, unless the drives are physically decoupled from the rods.
>
> d\. No experiment with a worth above \$1.00 is being moved or serviced.

4.2 Reference core condition: core cold, with xenon worth less than \$0.10. \[TS 1\] In this procedure: pool temperature 25 °C or less and no operation above 0.1% power (1 kW) in the last 64 hours.

4.3 Core excess: reactivity available with all rods fully withdrawn, in the reference core condition, with no experiments installed. The excess of record for Core XXIV is \$4.32, measured January 29, 2026.

4.4 Shutdown margin: reactivity by which the rods hold the reactor subcritical in the reference core condition, with Shim 2 (the most reactive rod) fully withdrawn and the non-secured experiment allowance included. \[TS 3.1.2\]

4.5 Estimated critical position (ECP): the banked position of SH1, SH2 and REG, with TR fully withdrawn, at which the reactor is expected to be critical at 10 W. Cold, xenon free and with no experiments installed, the ECP is 40% withdrawn.

4.6 Unscheduled shutdown: any unplanned shutdown caused by actuation of the safety system, operator error, equipment malfunction, or a manual shutdown in response to conditions that could adversely affect safe operation. Shutdowns during testing or checkout are not included. \[TS 1\]

4.7 Rod position: percent withdrawn, 0.0 (fully inserted) to 100.0 (fully withdrawn).

4.8 Startup rate (SUR): rate of change of power in decades per minute (DPM), from NLW-1.

4.9 Continuous run: one operation, without a shutdown, that goes past midnight.

4.10 Significant reduction in power: an unplanned reduction of more than 10% of full power.

4.11 Transient rod (TR), Shim 1 (SH1), Shim 2 (SH2), Regulating rod (REG); control system computer (CSC); data acquisition computer (DAC); Prestart Auto-Test (PAT-1); pneumatic transfer system (PTS); rotary specimen rack (RSR); reactor operator (RO); senior reactor operator (SRO).

#### 5.0 STAFFING AND RESPONSIBILITIES

5.1 Whenever the reactor is not secured there shall be: \[TS 6.1.3.1\]

> a\. a licensed operator (RO) in the control room; and
>
> b\. a second designated person at the facility, able to carry out written instructions.

5.2 An SRO shall be on call, reachable by telephone and within 30 minutes of the facility, whenever the reactor is not secured. \[TS 6.1.3.1\]

5.3 An SRO shall be present at the facility for each of the following. Being on call does not meet this step. \[TS 6.1.3.2, 10 CFR 50.54(m)(1)\]

> a\. The first startup of the day and the approach to power.
>
> b\. Recovery from an unplanned or unscheduled shutdown.
>
> c\. Recovery from a significant reduction in power.

5.4 The RO at the console has authority to shut the reactor down at any time.

5.5 Experiments and other apparatus that can affect reactivity or power shall be moved only with the knowledge and consent of the RO at the console. \[TS 6.1.3.3, 10 CFR 50.54(j)\]

5.6 Only the following may manipulate the controls. Persons in b and c shall do so only under the direction and in the presence of a licensed operator. \[TS 6.1.3.3, 10 CFR 50.54(i), 10 CFR 55.13\]

> a\. Licensed operators.
>
> b\. Trainees enrolled in the CRRF license training program.
>
> c\. Students enrolled in a University reactor course, as part of their training as students.

5.7 Shift turnover shall be made face to face. Both operators shall review the console log and Attachment C.

5.8 For a continuous run, the Reactor Supervisor shall issue a shift list before startup. It names the RO, the second person and the on-call SRO for each shift.

5.9 An RO who is too tired to carry on shall ask for relief. IF no licensed relief is available, THEN shut down per Section 10.0.

#### 6.0 PRECAUTIONS AND LIMITATIONS

6.1 Reactor power shall not exceed 100% (1.0 MW) on NPP-1 or NPP-2. \[TS 3.1.1\]

6.2 The FT-1 fuel temperature scram shall be set at 440 °C or less. This is the TS limit for an IFE in the C ring. \[TS 2.2, 3.2.4\]

6.3 Fuel temperature (FT-1) at 1 MW is normally 340 to 370 °C with the pool at 40 °C or below, and 340 to 375 °C with the pool above 40 °C. IF it is outside this range at 1 MW, THEN reduce power by 10% and tell the SRO.

6.4 Pool level shall be at least 17.0 ft over the core. Pool temperature shall not exceed 45 °C (administrative limit); the TS limit is 48 °C. \[TS 3.3\]

6.5 Core excess shall not exceed \$4.57 (procedure limit). The TS limit is \$4.80. The procedure limit is tighter because an excess above \$4.57 would leave a shutdown margin below \$0.50 in Core XXIV. Shutdown margin shall be at least \$0.50. \[TS 3.1.2, 3.1.3\]

6.6 Steady SUR shall not exceed 2.6 DPM. IF SUR exceeds 3.7 DPM, THEN insert rods. The HI SUR alarm is set at 3.7 DPM. It does not scram the reactor.

6.7 Reactivity insertion by rod withdrawal shall not exceed \$0.16 per second, in manual or servo. To stay within this limit: \[TS 3.2.2\]

> a\. Only one rod shall be withdrawn at a time in manual. \[TS 3.2.5\]
>
> b\. Rod drive speed shall be NORMAL. FAST and SLOW shall stay locked out.
>
> c\. The servo group shall be REG + SH1. SH2 shall not be in the servo group.

6.8 Criticality shall be anticipated any time rods are being withdrawn.

6.9 Every startup shall have an ECP, with limits 6.0% below and 6.0% above it, recorded on Attachment B, Part 1 before rods are withdrawn.

> a\. In the reference core condition with no experiments installed, the ECP is 40.0% and the limits are 34.0% and 46.0%.
>
> b\. In any other condition, the SRO shall record a corrected ECP that allows for xenon and for installed experiments.
>
> c\. IF the reactor is critical with the bank below the lower limit, or is not critical with the bank at the upper limit, THEN insert all rods and notify the SRO.

6.10 The N-16 diffuser should be on above 10% power (100 kW).

6.11 The RO shall not leave the control room unless relieved by a licensed operator or the reactor is secured. \[TS 6.1.3.1\]

6.12 Attachment A shall be completed before the first startup of the day, or before a continuous run. One Attachment A covers a continuous run until the reactor is shut down. IF the reactor shuts down on a later calendar day than the date on Attachment A, THEN complete a new Attachment A before restart. \[TS 1, 4.2.4, 4.5, 4.6\]

6.13 Surveillance that is due is tracked in the OP-10 schedule. The maximum intervals in TS Section 1 already include the allowed flexibility. They shall not be extended. \[TS 1, 4.0\]

6.14 The reactor shall not be operated unless EF-1 is running and room pressure is at least 0.05 in. water below ambient. The exhaust may be out of service for up to 2 hours for repair during operation, if the stack monitor is operable. \[TS 3.5\]

#### 7.0 PRESTART CHECKS

7.1 Obtain the console key from the lockbox and sign it out in the console log. \[C-2\]

7.2 Verify EF-1 is running and room pressure is at least 0.05 in. water below ambient. \[TS 3.5, 4.5\]

7.3 Verify the stack gas monitor, continuous air monitor and pool-top area monitor are in service and reading normally. \[TS 3.6, 4.6\]

7.4 At the pool:

> a\. Check pool level, pool temperature and the water for anything unusual. \[TS 3.3\]
>
> b\. Look at the core.
>
> c\. Record the results in the console log.

7.5 Turn the console key switch to ON. IF the console has been off, THEN allow 30 minutes warmup.

7.6 Complete Attachment A, Prestart Checklist, in the order given. IF any item is not satisfactory, THEN do not start the reactor, and report it to the SRO. \[TS 4.2.4\]

7.7 Record the planned operation, the experiments to be loaded and the expected power in the console log.

7.8 A second person, not the RO, shall verify that the experiments installed agree with the approved experiment authorization, and initial the log. \[C-1\]

7.9 On the ROD CONTROL screen, verify drive speed is NORMAL and servo group is REG + SH1. \[TS 3.2.2\]

[TABLE]

7.10 IF the rod block is in, THEN verify that the neutron source is in the core. IF the block stays in, THEN do not start the reactor, and notify the SRO.

7.11 For a continuous run, verify the shift list (step 5.8) is in the control room.

#### 8.0 STARTUP AND APPROACH TO POWER

[TABLE]

8.1 Verify an SRO is at the facility. Log the SRO's name. \[TS 6.1.3.2\]

8.2 Announce the startup:

> a\. Announce "Reactor startup" on the building page.
>
> b\. Turn on the REACTOR ON sign.

8.3 Before withdrawing rods:

> a\. Verify the MAIN screen shows steady-state mode and manual control.
>
> b\. Complete Attachment B, Part 1, Estimated Critical Position. The SRO signs it.

[TABLE]

8.4 Withdraw the transient rod: \[TS 3.2.5\]

> a\. Verify the TR drive is fully down, 0.0%.
>
> b\. Apply air to TR.
>
> c\. Withdraw TR to 100.0%.

8.5 Approach critical with SH1, SH2 and REG. Withdraw one rod at a time, and wait for NLW-1 to level off after each step: \[TS 3.2.5\]

> a\. Withdraw in steps of 10% or less until SH1, SH2 and REG are each at line E9 of Attachment B, 10.0% below the ECP (30.0% for an ECP of 40.0%). Keep the three banked.
>
> b\. Above line E9, withdraw in steps of 2% or less until the reactor is critical. Keep the three rods within 2% of each other.
>
> c\. Keep every rod at or below the upper limit (line E8).
>
> d\. IF the reactor is critical with the bank below the lower limit (line E7), or is not critical with the bank at the upper limit (line E8), THEN insert all rods and notify the SRO.

8.6 Level power at 1 × 10⁻³ % on NLW-1 (10 W).

[TABLE]

8.7 Complete Attachment B, Part 2, Core Excess and Shutdown Margin, on the first startup of each day. \[TS 3.1.2, 3.1.3\]

8.8 Raise power with SUR steady at 2.6 DPM or less.

8.9 At 0.1% (1 kW):

> a\. Hold power for 2 minutes.
>
> b\. Compare NLW-1 and Multirange linear. They should agree within 10% of reading.
>
> c\. IF they do not agree, THEN hold power and notify the SRO. Do not raise power until the SRO agrees.

[TABLE]

8.10 Before exceeding 10% (100 kW):

> a\. Start the N-16 diffuser.
>
> b\. Verify no one is on the bridge.
>
> c\. Start primary pump P-1.
>
> d\. Start secondary pump P-2.
>
> e\. On the COOLING screen, verify primary flow is 330 to 360 gpm.

8.11 Raise power to the level requested:

> a\. Raise power with SUR at 2.6 DPM or less.
>
> b\. At 25%, or at the level requested if lower, hold and compare NPP-1, NPP-2, NLW-1 and Multirange linear. They should agree within 10% of reading.
>
> c\. IF they do not agree, THEN hold power and notify the SRO. Do not raise power until the SRO agrees.
>
> d\. Level at the power requested. Keep NPP-1 and NPP-2 at 100% or less. \[TS 3.1.1\]

[TABLE]

8.12 To go to servo control:

> a\. Verify drive speed is NORMAL.
>
> b\. Set the servo group to REG + SH1.
>
> c\. Enter the demand, 100% or less.
>
> d\. Verify REG and SH1 are each between 30% and 75%. IF not, THEN trim per step 9.3.
>
> e\. Verify the group still reads REG + SH1, then press AUTO.
>
> f\. Verify power is steady at the demand.

#### 9.0 STEADY-STATE OPERATION

9.1 Record Attachment C readings when power is first level, and then every 2 hours. The TS maximum interval for pool temperature and level is 4 hours above 100 kW. \[TS 4.3\]

9.2 Verify NPP-1 and NPP-2 stay at or below 100%. IF either goes above 100%, THEN lower the demand or insert a rod. \[TS 3.1.1\]

[TABLE]

9.3 WHEN REG or SH1 nears 30% or 75% in AUTO, THEN trim:

> a\. Verify drive speed is NORMAL.
>
> b\. Move SH2 in small steps. Move REG or SH1 the other way to hold power. Move one rod at a time.
>
> c\. Bring REG and SH1 to about the same position, well inside 30% to 75%.
>
> d\. Return to AUTO per step 8.12.
>
> e\. IF REG and SH1 cannot be kept between 30% and 75%, THEN stay in manual and notify the SRO.

9.4 For a change in power of more than 10%, tell people on the experiment floor first.

9.5 IF there is a fuel temperature, pool temperature or area monitor alarm, THEN:

> a\. Find the cause.
>
> b\. Tell the SRO.
>
> c\. Reduce power if the cause is not found in 5 minutes.

[TABLE]

9.6 PTS and other in-core samples shall not be inserted or removed without the consent of the RO at the console for each transfer. \[TS 6.1.3.3, 10 CFR 50.54(j)\]

> a\. Experiments worth more than \$0.08 either way (E-09, E-12 and E-15 in Core XXIV) shall be moved only with all control rods fully inserted. Repeat steps 7.7 and 7.8 before starting up again. \[C-1\]
>
> b\. The person making the transfer calls the console and states the sample and direction.
>
> c\. The RO verifies power is steady or all rods are in, then gives or refuses consent.
>
> d\. The RO logs each transfer.

9.7 IF the console drops to manual or servo control is lost, THEN hold power in manual. Use step 8.12 to return to AUTO.

9.8 IF pool temperature reaches 45 °C, THEN reduce power and tell the SRO. IF it cannot be held below 48 °C, THEN shut down. \[TS 3.3\]

9.9 IF a safety channel, measuring channel, interlock, control rod or radiation monitor required by the TS is not operable, THEN shut down and notify the SRO. A portable instrument may replace the pool-top area monitor for up to 30 days. \[TS 3.2, 3.6\]

9.10 IF EF-1 stops or room pressure is lost, THEN log the time and tell the SRO. IF the stack monitor is not operable, or the exhaust is not restored within 2 hours, THEN shut down. \[TS 3.5\]

[TABLE]

9.11 To recover from a significant reduction in power, log the cause and the name of the SRO at the facility. Then raise power per step 8.11.

#### 10.0 NORMAL SHUTDOWN

10.1 Announce "Reactor shutdown" on the building page.

10.2 Take manual control.

10.3 Insert the rods:

> a\. Insert SH1, SH2 and REG to 0.0%.
>
> b\. Remove air from TR.
>
> c\. Drive the TR drive down to 0.0%.

10.4 Verify shutdown:

> a\. Verify all four rods are fully inserted. IF any rod is not in, THEN go to step 12.1.
>
> b\. Verify power is falling on NLW-1, settling at an SUR of about -0.3 DPM.
>
> c\. Log the shutdown time.

10.5 Run P-1 and P-2 until pool temperature is below 30 °C. The diffuser may be turned off 10 minutes after shutdown.

10.6 Turn off the REACTOR ON sign and log the time.

#### 11.0 SECURING THE REACTOR

11.1 Verify all rods are fully inserted. \[TS 1\]

11.2 Turn the key switch OFF, remove the key and place it in the lockbox. \[C-2\]

11.3 Verify the rest of the definition of secured: \[TS 1\]

> a\. No work is in progress on core fuel, core structure, control rods or rod drives, unless the drives are physically decoupled from the rods.
>
> b\. No experiment with a worth above \$1.00 is being moved or serviced.
>
> c\. Log "Reactor secured" and the time. IF a or b is not met, THEN log "Reactor NOT secured" and keep the staffing of steps 5.1 and 5.2.

11.4 To unload samples from the RSR:

> a\. Wait at least 30 minutes after the shutdown time logged in step 10.4 or 12.3.
>
> b\. Survey at the tube opening per RP-04.
>
> c\. IF the reading is above 100 mR/h at 1 ft, THEN stop and call the Radiation Safety Officer.
>
> d\. Unload per RP-04.

11.5 Samples in the central thimble may be unloaded per RP-04.

11.6 Work on a rod drive that is not physically decoupled from its rod means the reactor is not secured. Before that work starts, the staffing of steps 5.1 and 5.2 shall be in place. \[TS 1, 6.1.3.1\]

11.7 The RO may leave when "Reactor secured" is logged and any RSR unloading is finished.

#### 12.0 UNSCHEDULED SHUTDOWN

12.1 Verify all rods are fully inserted and power is falling.

> a\. IF any rod is not in, THEN press MANUAL SCRAM.
>
> b\. IF it is still not in, THEN turn the key switch OFF and evacuate the bridge.

12.2 IF there is a radiation alarm or falling pool level, THEN enter EP-01.

12.3 Find the cause:

> a\. Record the first-out scram from the ALARMS screen before pressing RESET.
>
> b\. Review the historian trends.
>
> c\. Log the shutdown time, the first-out scram and the cause.

[TABLE]

12.4 Before restarting per Section 8.0, beginning at step 8.1, verify and log:

> a\. The cause is known and corrected. A trip that cleared by itself with no cause found does not meet this line.
>
> b\. The RO shall notify the on-call SRO by telephone and obtain the SRO's agreement before restarting. \[CAR-25-07\]
>
> c\. An SRO shall be present at the facility. \[TS 6.1.3.2, 10 CFR 50.54(m)(1)\]
>
> d\. The SRO has completed step 12.6. IF the event is of a type listed there, THEN the Director (Level 2) has authorized restart. \[TS 6.6.2\]
>
> e\. IF any safety channel was worked on, THEN its Attachment A test is repeated and satisfactory. \[TS 3.2.4\]
>
> f\. Attachment A is still valid (step 6.12).

12.5 IF the cause is not known after 1 hour, THEN:

> a\. Secure the reactor per Section 11.0.
>
> b\. Wait for SRO direction. The SRO shall log what was checked and whether the affected channel is operable. \[TS 3.2.4\]
>
> c\. The reactor shall not be restarted until step 12.4 is complete, with the cause known and corrected.

12.6 The SRO shall review the event against the list below. IF it is any of these, THEN the SRO shall tell the Director (Level 2) at once. The NRC Operations Center shall be told by telephone not later than the following working day, with a written report within 14 days. \[TS 6.6, 6.7.2\]

> a\. Fuel temperature safety limit exceeded. The reactor shall then not be restarted until authorized by the NRC. \[TS 6.6.1\]
>
> b\. Release of radioactivity from the site above allowed limits.
>
> c\. Operation with a safety system setting less conservative than TS 2.2 (fuel temperature scram above 440 °C).
>
> d\. Operation in violation of a TS Section 3 limit, unless prompt action was taken as Section 3 permits.
>
> e\. A malfunction of a safety system component that made, or could make, the system unable to do its job, unless found during maintenance tests or while shut down.
>
> f\. An unanticipated or uncontrolled change in reactivity above \$1.00, or a weakness in procedures or controls that caused or could have caused an unsafe condition.

12.7 Complete an Unscheduled Shutdown Report (Form OP-02-2) the same day.

#### 13.0 RECORDS

13.1 Console log, Attachments A, B and C, and Form OP-02-2 are kept for five years. \[TS 6.8\]

13.2 Attachments: A Prestart Checklist; B Estimated Critical Position, Core Excess and Shutdown Margin; C Operating Readings; D Control Rod Worths, Core XXIV; E Revision History.

#### ATTACHMENT A PRESTART CHECKLIST

Date \_\_\_\_\_\_\_\_\_\_\_ Run no. \_\_\_\_\_\_\_\_\_\_\_ RO \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ SRO \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

[TABLE]

[TABLE]

**Any item not SAT: do not start the reactor; report to the SRO (step 7.6).**

Complete, all items SAT: RO \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_ SRO \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_

#### ATTACHMENT B ECP, CORE EXCESS AND SHUTDOWN MARGIN

**Part 1. Estimated critical position (ECP). Every startup, before rods are withdrawn (step 8.3)**

Date \_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_\_ Run no. \_\_\_\_\_\_\_\_\_ RO \_\_\_\_\_\_\_\_\_\_\_\_ Pool temp. \_\_\_\_\_\_\_ °C

[TABLE]

**IF E3 is not known or E5 is outside Table B-3, THEN do not start the reactor. Notify the SRO.**

ECP and limits agreed: SRO \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_ RO \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_

**Table B-2. Xenon guide for E3: excess logged about 17 hours after day runs, February 2026**

| **Operation before the startup**             | **Excess logged** |
|----------------------------------------------|-------------------|
| None for 64 hours (reference core condition) | \$4.32            |
| One day at 50%, first of the week            | \$4.07            |
| One day at 1 MW                              | \$3.72 to 3.75    |
| Two days at 1 MW                             | \$3.65 to 3.67    |
| Three days at 1 MW                           | \$3.62 to 3.64    |
| One day at 50%, after days at 1 MW           | \$3.89            |

Not covered: a restart later the same day, when xenon is still building up, and runs longer than a day. For these the SRO works out E3 and logs the basis.

**Table B-3. Bank position (SH1, SH2 and REG together, TR at 100.0%) for an expected excess**

| **Excess \$** | **Bank %** | **Excess \$** | **Bank %** | **Excess \$** | **Bank %** | **Excess \$** | **Bank %** | **Excess \$** | **Bank %** |
|---------------|------------|---------------|------------|---------------|------------|---------------|------------|---------------|------------|
| 5.01          | **34.0**   | 4.39          | **39.5**   | 3.70          | **45.0**   | 2.99          | **50.5**   | 2.28          | **56.0**   |
| 4.96          | **34.5**   | 4.33          | **40.0**   | 3.63          | **45.5**   | 2.92          | **51.0**   | 2.22          | **56.5**   |
| 4.91          | **35.0**   | 4.27          | **40.5**   | 3.57          | **46.0**   | 2.86          | **51.5**   | 2.16          | **57.0**   |
| 4.85          | **35.5**   | 4.21          | **41.0**   | 3.51          | **46.5**   | 2.79          | **52.0**   | 2.10          | **57.5**   |
| 4.80          | **36.0**   | 4.15          | **41.5**   | 3.44          | **47.0**   | 2.73          | **52.5**   | 2.04          | **58.0**   |
| 4.74          | **36.5**   | 4.09          | **42.0**   | 3.38          | **47.5**   | 2.66          | **53.0**   | 1.98          | **58.5**   |
| 4.69          | **37.0**   | 4.02          | **42.5**   | 3.31          | **48.0**   | 2.60          | **53.5**   | 1.92          | **59.0**   |
| 4.63          | **37.5**   | 3.96          | **43.0**   | 3.25          | **48.5**   | 2.53          | **54.0**   | 1.86          | **59.5**   |
| 4.57          | **38.0**   | 3.89          | **43.5**   | 3.18          | **49.0**   | 2.47          | **54.5**   | 1.80          | **60.0**   |
| 4.51          | **38.5**   | 3.83          | **44.0**   | 3.12          | **49.5**   | 2.41          | **55.0**   |               |            |
| 4.45          | **39.0**   | 3.76          | **44.5**   | 3.05          | **50.0**   | 2.34          | **55.5**   |               |            |

Example: Thursday after two 1 MW days, E-09 installed. E2 = \$3.72 (Wednesday); E3 = -\$0.07 (3.65 less 3.72); E4 = -\$0.31; E5 = \$3.34; E6 = 48.0% (\$3.31 is nearest); E7 = 42.0%; E8 = 54.0%; E9 = 38.0%.

**Part 2. Core excess and shutdown margin. First startup of each day, at 10 W (step 8.7)**

Date \_\_\_\_\_\_\_\_\_\_ Time \_\_\_\_\_\_\_ Run no. \_\_\_\_\_\_\_\_\_ RO \_\_\_\_\_\_\_\_\_\_\_\_ Pool temp. \_\_\_\_\_\_\_ °C

[TABLE]

[TABLE]

B11 IF B8 or B10 is UNSAT, THEN insert all rods and notify the SRO.

[TABLE]

**Table B-1. Correction for installed experiments, Core XXIV (measured January 30, 2026)**

| **Experiment**                  | **Worth when installed** | **Enter in B5**             |
|---------------------------------|--------------------------|-----------------------------|
| E-03 RSR, full load             | -\$0.06                  | +0.06                       |
| E-07 PTS, bare carrier          | +\$0.04                  | 0.00 (conservative)         |
| E-09 PTS, cadmium-lined carrier | -\$0.31                  | +0.31                       |
| E-12 Central thimble void can   | -\$0.48                  | +0.48                       |
| E-15 Beryllium insert, F ring   | +\$0.12                  | 0.00 (conservative)         |
| E-16 Gold/sulfur foil tree      | -\$0.02                  | +0.02                       |
| Any other experiment            |                          | Ask the SRO before going on |

#### ATTACHMENT C OPERATING READINGS

Date \_\_\_\_\_\_\_\_\_\_ Run no. \_\_\_\_\_\_\_\_\_ Sheet \_\_\_ of \_\_\_ Readings every 2 hours (TS maximum 4 hours)

| **Parameter**     | **Normal at 1 MW**                          | **Limit**                        |     |     |     |     |     |     |
|-------------------|---------------------------------------------|----------------------------------|-----|-----|-----|-----|-----|-----|
| Time              |                                             |                                  |     |     |     |     |     |     |
| NPP-1             | 98 to 100%                                  | 100% \[TS 3.1.1\]                |     |     |     |     |     |     |
| NPP-2             | 98 to 100%                                  | 100% \[TS 3.1.1\]                |     |     |     |     |     |     |
| NLW-1             | 90 to 100%                                  | none                             |     |     |     |     |     |     |
| Fuel temp. FT-1   | 340 to 370 °C (to 375 °C, pool above 40 °C) | 440 °C scram maximum \[TS 2.2\]  |     |     |     |     |     |     |
| Pool temperature  | 22 to 40 °C                                 | 45 °C admin; 48 °C TS \[TS 3.3\] |     |     |     |     |     |     |
| Pool level        | 18.0 to 18.4 ft                             | 17.0 ft minimum \[TS 3.3\]       |     |     |     |     |     |     |
| Primary flow      | 330 to 360 gpm                              | 300 gpm low alarm                |     |     |     |     |     |     |
| Room pressure     | 0.05 in. or more below ambient              | 0.05 in. water \[TS 3.5\]        |     |     |     |     |     |     |
| Stack monitor     | Less than 2000 cpm                          | Alarm 5000 cpm                   |     |     |     |     |     |     |
| Cont. air monitor | Reading normally                            | No alarm                         |     |     |     |     |     |     |
| Pool-top monitor  | 10 to 40 mR/h                               | Alarm 100 mR/h                   |     |     |     |     |     |     |
| SH1 position      | Record                                      | 30 to 75% in AUTO                |     |     |     |     |     |     |
| REG position      | Record                                      | 30 to 75% in AUTO                |     |     |     |     |     |     |
| SH2 position      | Record                                      | none                             |     |     |     |     |     |     |
| TR position       | 100.0%                                      | none                             |     |     |     |     |     |     |
| Initials          |                                             |                                  |     |     |     |     |     |     |

Compare pool temperature and level with the previous reading each time. This is the TS 4.3 channel check.

IF a reading is outside its limit, THEN act per Section 6.0 or 9.0 and log it.

#### ATTACHMENT D CONTROL ROD WORTHS, CORE XXIV

Source: SP-26-01 rod calibration, January 28 to 30, 2026. Worths in dollars. Positions in percent withdrawn.

**Table D-1. Integral worth, from fully inserted to the position shown**

| **Position %** | **TR** | **SH1** | **SH2** | **REG** |
|----------------|--------|---------|---------|---------|
| 0              | 0.00   | 0.00    | 0.00    | 0.00    |
| 5              | 0.01   | 0.01    | 0.01    | 0.01    |
| 10             | 0.03   | 0.03    | 0.04    | 0.02    |
| 15             | 0.06   | 0.07    | 0.08    | 0.04    |
| 20             | 0.10   | 0.13    | 0.18    | 0.07    |
| 25             | 0.18   | 0.25    | 0.32    | 0.11    |
| 30             | 0.29   | 0.39    | 0.51    | 0.19    |
| 35             | 0.42   | 0.57    | 0.74    | 0.28    |
| 40             | 0.57   | 0.79    | 1.01    | 0.37    |
| 45             | 0.73   | 1.01    | 1.30    | 0.49    |
| 50             | 0.91   | 1.25    | 1.60    | 0.60    |
| 55             | 1.07   | 1.48    | 1.91    | 0.71    |
| 60             | 1.23   | 1.70    | 2.19    | 0.81    |
| 65             | 1.37   | 1.90    | 2.43    | 0.91    |
| 70             | 1.49   | 2.06    | 2.63    | 0.97    |
| 75             | 1.58   | 2.19    | 2.80    | 1.01    |
| 80             | 1.65   | 2.26    | 2.90    | 1.05    |
| 85             | 1.68   | 2.30    | 2.95    | 1.08    |
| 90             | 1.69   | 2.33    | 2.99    | 1.10    |
| 95             | 1.71   | 2.35    | 3.01    | 1.11    |
| 100            | 1.71   | 2.36    | 3.02    | 1.12    |

Total, all rods: \$8.21. Total less SH2: \$5.19.

How to read Table D-2: find the whole percent at the left and the tenth across the top. Example: SH1 at 40.2% is \$1.565, SH2 at 40.0% is \$2.013, REG at 40.1% is \$0.744; total \$4.32.

**Table D-2, Shim 1 (SH1). Worth remaining above the position shown (\$)**

| **%**  | **.0** | **.1** | **.2** | **.3** | **.4** | **.5** | **.6** | **.7** | **.8** | **.9** |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| **34** | 1.824  | 1.820  | 1.817  | 1.813  | 1.809  | 1.805  | 1.801  | 1.798  | 1.794  | 1.790  |
| **35** | 1.786  | 1.782  | 1.778  | 1.774  | 1.770  | 1.766  | 1.762  | 1.758  | 1.754  | 1.750  |
| **36** | 1.746  | 1.742  | 1.738  | 1.734  | 1.730  | 1.725  | 1.721  | 1.717  | 1.713  | 1.709  |
| **37** | 1.705  | 1.700  | 1.696  | 1.692  | 1.688  | 1.683  | 1.679  | 1.675  | 1.670  | 1.666  |
| **38** | 1.662  | 1.657  | 1.653  | 1.649  | 1.644  | 1.640  | 1.636  | 1.631  | 1.627  | 1.623  |
| **39** | 1.618  | 1.614  | 1.609  | 1.605  | 1.601  | 1.596  | 1.592  | 1.587  | 1.583  | 1.579  |
| **40** | 1.574  | 1.570  | 1.565  | 1.561  | 1.557  | 1.552  | 1.548  | 1.543  | 1.539  | 1.534  |
| **41** | 1.530  | 1.526  | 1.521  | 1.517  | 1.512  | 1.508  | 1.503  | 1.499  | 1.494  | 1.490  |
| **42** | 1.485  | 1.481  | 1.476  | 1.472  | 1.467  | 1.462  | 1.458  | 1.453  | 1.449  | 1.444  |
| **43** | 1.439  | 1.435  | 1.430  | 1.425  | 1.421  | 1.416  | 1.411  | 1.407  | 1.402  | 1.397  |
| **44** | 1.393  | 1.388  | 1.383  | 1.379  | 1.374  | 1.369  | 1.365  | 1.360  | 1.355  | 1.351  |
| **45** | 1.346  | 1.341  | 1.336  | 1.332  | 1.327  | 1.322  | 1.318  | 1.313  | 1.308  | 1.303  |
| **46** | 1.299  | 1.294  | 1.289  | 1.285  | 1.280  | 1.275  | 1.271  | 1.266  | 1.261  | 1.257  |
| **47** | 1.252  | 1.247  | 1.243  | 1.238  | 1.233  | 1.229  | 1.224  | 1.219  | 1.215  | 1.210  |
| **48** | 1.205  | 1.201  | 1.196  | 1.191  | 1.187  | 1.182  | 1.177  | 1.172  | 1.168  | 1.163  |
| **49** | 1.158  | 1.154  | 1.149  | 1.144  | 1.140  | 1.135  | 1.130  | 1.125  | 1.121  | 1.116  |
| **50** | 1.111  | 1.107  | 1.102  | 1.097  | 1.093  | 1.088  | 1.083  | 1.079  | 1.074  | 1.069  |
| **51** | 1.065  | 1.060  | 1.055  | 1.051  | 1.046  | 1.041  | 1.037  | 1.032  | 1.027  | 1.023  |
| **52** | 1.018  | 1.013  | 1.009  | 1.004  | 1.000  | 0.995  | 0.990  | 0.986  | 0.981  | 0.977  |
| **53** | 0.972  | 0.967  | 0.963  | 0.958  | 0.954  | 0.949  | 0.944  | 0.940  | 0.935  | 0.931  |
| **54** | 0.926  | 0.921  | 0.917  | 0.912  | 0.908  | 0.903  | 0.898  | 0.894  | 0.889  | 0.884  |

**Table D-2, Shim 2 (SH2). Worth remaining above the position shown (\$)**

| **%**  | **.0** | **.1** | **.2** | **.3** | **.4** | **.5** | **.6** | **.7** | **.8** | **.9** |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| **34** | 2.328  | 2.323  | 2.318  | 2.313  | 2.308  | 2.303  | 2.298  | 2.293  | 2.288  | 2.283  |
| **35** | 2.278  | 2.273  | 2.268  | 2.262  | 2.257  | 2.252  | 2.247  | 2.242  | 2.237  | 2.232  |
| **36** | 2.227  | 2.222  | 2.217  | 2.212  | 2.207  | 2.201  | 2.196  | 2.191  | 2.186  | 2.181  |
| **37** | 2.176  | 2.170  | 2.165  | 2.160  | 2.155  | 2.149  | 2.144  | 2.139  | 2.133  | 2.128  |
| **38** | 2.123  | 2.117  | 2.112  | 2.107  | 2.101  | 2.096  | 2.090  | 2.085  | 2.079  | 2.074  |
| **39** | 2.069  | 2.063  | 2.058  | 2.052  | 2.047  | 2.041  | 2.035  | 2.030  | 2.024  | 2.019  |
| **40** | 2.013  | 2.008  | 2.002  | 1.996  | 1.991  | 1.985  | 1.980  | 1.974  | 1.968  | 1.963  |
| **41** | 1.957  | 1.951  | 1.946  | 1.940  | 1.934  | 1.928  | 1.923  | 1.917  | 1.911  | 1.905  |
| **42** | 1.899  | 1.894  | 1.888  | 1.882  | 1.876  | 1.870  | 1.864  | 1.858  | 1.852  | 1.846  |
| **43** | 1.840  | 1.834  | 1.828  | 1.822  | 1.816  | 1.810  | 1.804  | 1.798  | 1.792  | 1.786  |
| **44** | 1.780  | 1.774  | 1.768  | 1.762  | 1.756  | 1.750  | 1.744  | 1.738  | 1.732  | 1.726  |
| **45** | 1.719  | 1.713  | 1.707  | 1.701  | 1.695  | 1.689  | 1.683  | 1.677  | 1.671  | 1.665  |
| **46** | 1.659  | 1.653  | 1.647  | 1.641  | 1.635  | 1.629  | 1.623  | 1.617  | 1.611  | 1.605  |
| **47** | 1.599  | 1.592  | 1.586  | 1.580  | 1.574  | 1.568  | 1.562  | 1.556  | 1.550  | 1.544  |
| **48** | 1.538  | 1.531  | 1.525  | 1.519  | 1.513  | 1.507  | 1.501  | 1.495  | 1.489  | 1.483  |
| **49** | 1.477  | 1.470  | 1.464  | 1.458  | 1.452  | 1.446  | 1.440  | 1.434  | 1.428  | 1.422  |
| **50** | 1.416  | 1.409  | 1.403  | 1.397  | 1.391  | 1.385  | 1.379  | 1.373  | 1.367  | 1.361  |
| **51** | 1.355  | 1.349  | 1.343  | 1.337  | 1.331  | 1.325  | 1.319  | 1.313  | 1.307  | 1.300  |
| **52** | 1.294  | 1.288  | 1.282  | 1.276  | 1.270  | 1.264  | 1.258  | 1.252  | 1.246  | 1.240  |
| **53** | 1.234  | 1.228  | 1.221  | 1.215  | 1.209  | 1.203  | 1.197  | 1.191  | 1.185  | 1.179  |
| **54** | 1.173  | 1.167  | 1.161  | 1.155  | 1.149  | 1.143  | 1.137  | 1.131  | 1.126  | 1.120  |

**Table D-2, Regulating (REG). Worth remaining above the position shown (\$)**

| **%**  | **.0** | **.1** | **.2** | **.3** | **.4** | **.5** | **.6** | **.7** | **.8** | **.9** |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| **34** | 0.861  | 0.859  | 0.857  | 0.856  | 0.854  | 0.852  | 0.850  | 0.848  | 0.846  | 0.845  |
| **35** | 0.843  | 0.841  | 0.839  | 0.837  | 0.836  | 0.834  | 0.832  | 0.830  | 0.829  | 0.827  |
| **36** | 0.825  | 0.823  | 0.821  | 0.820  | 0.818  | 0.816  | 0.814  | 0.812  | 0.810  | 0.809  |
| **37** | 0.807  | 0.805  | 0.803  | 0.801  | 0.799  | 0.797  | 0.795  | 0.793  | 0.791  | 0.789  |
| **38** | 0.787  | 0.785  | 0.783  | 0.781  | 0.779  | 0.777  | 0.775  | 0.773  | 0.771  | 0.769  |
| **39** | 0.767  | 0.765  | 0.763  | 0.761  | 0.758  | 0.756  | 0.754  | 0.752  | 0.750  | 0.748  |
| **40** | 0.746  | 0.744  | 0.741  | 0.739  | 0.737  | 0.735  | 0.733  | 0.730  | 0.728  | 0.726  |
| **41** | 0.724  | 0.722  | 0.719  | 0.717  | 0.715  | 0.713  | 0.711  | 0.708  | 0.706  | 0.704  |
| **42** | 0.702  | 0.699  | 0.697  | 0.695  | 0.693  | 0.690  | 0.688  | 0.686  | 0.684  | 0.681  |
| **43** | 0.679  | 0.677  | 0.675  | 0.672  | 0.670  | 0.668  | 0.666  | 0.663  | 0.661  | 0.659  |
| **44** | 0.657  | 0.654  | 0.652  | 0.650  | 0.648  | 0.645  | 0.643  | 0.641  | 0.639  | 0.636  |
| **45** | 0.634  | 0.632  | 0.630  | 0.627  | 0.625  | 0.623  | 0.621  | 0.618  | 0.616  | 0.614  |
| **46** | 0.612  | 0.610  | 0.607  | 0.605  | 0.603  | 0.601  | 0.599  | 0.597  | 0.594  | 0.592  |
| **47** | 0.590  | 0.588  | 0.586  | 0.584  | 0.581  | 0.579  | 0.577  | 0.575  | 0.573  | 0.570  |
| **48** | 0.568  | 0.566  | 0.564  | 0.562  | 0.559  | 0.557  | 0.555  | 0.553  | 0.550  | 0.548  |
| **49** | 0.546  | 0.544  | 0.542  | 0.539  | 0.537  | 0.535  | 0.533  | 0.530  | 0.528  | 0.526  |
| **50** | 0.524  | 0.521  | 0.519  | 0.517  | 0.515  | 0.512  | 0.510  | 0.508  | 0.506  | 0.503  |
| **51** | 0.501  | 0.499  | 0.497  | 0.494  | 0.492  | 0.490  | 0.488  | 0.485  | 0.483  | 0.481  |
| **52** | 0.479  | 0.476  | 0.474  | 0.472  | 0.470  | 0.467  | 0.465  | 0.463  | 0.461  | 0.459  |
| **53** | 0.456  | 0.454  | 0.452  | 0.450  | 0.448  | 0.445  | 0.443  | 0.441  | 0.439  | 0.437  |
| **54** | 0.434  | 0.432  | 0.430  | 0.428  | 0.426  | 0.424  | 0.421  | 0.419  | 0.417  | 0.415  |

IF a position is outside Table D-2, THEN use Table D-1: total worth of the rod less the value at the next lower position listed. This gives a high, conservative excess.

#### ATTACHMENT E REVISION HISTORY

| **Rev.** | **Date**   | **Summary**                                                                                                                                                                                                                                                                                                                                                                                                                                                |

… (the rest is in the original file)
