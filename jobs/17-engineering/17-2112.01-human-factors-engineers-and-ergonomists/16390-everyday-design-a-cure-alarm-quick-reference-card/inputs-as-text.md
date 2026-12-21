# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTE-2231\_RevG\_Cure\_Alarm\_Limits.xlsx

[Open the file](inputs/CTE-2231_RevG_Cure_Alarm_Limits.xlsx) · Excel workbook, 9 KB

**Sheet: Limits**

| CTE-2231  Cure Alarm Disposition Limits, Nashville Plant |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev G   Effective 2026-06-29   Owner: Svetlana Walker, Tire Cure Engineering   Presses 1-48 |   |   |   |   |   |   |   |   |   |   |   |
| All limits are inclusive. Timed readings are the HMI "OUT OF LIMIT" timer (m:ss). Temperature readings are the HMI "MAX DEV" value (°F, whole degrees, sign ignored). |   |   |   |   |   |   |   |   |   |   |   |
| Alarm | HMI text | Cure step | Class | HMI reading used | No tag: up to | HOLD: up to | SCRAP: above | Extension, no-tag band (m:ss) | Extension, HOLD band (m:ss) | Tires to disposition | Basis / note |
| F-211 | STEAM PRESS LOW | 2 STEAM | P | OUT OF LIMIT | 0:30 | 2:00 | 2:00 | None | 2:00 | Both | Early pressure loss. Risk of blows and ply separation. |
| F-211 | STEAM PRESS LOW | 2 STEAM | LT | OUT OF LIMIT | 0:45 | 3:00 | 3:00 | None | 3:00 | Both | Early pressure loss. Risk of blows and ply separation. |
| F-214 | NITROGEN PRESS LOW | 3 NITROGEN | P | OUT OF LIMIT | 1:00 | 3:00 | 3:00 | None | 2:00 | Both | Blow risk falls once the tread shoulder passes blow point. |
| F-214 | NITROGEN PRESS LOW | 3 NITROGEN | LT | OUT OF LIMIT | 1:00 | 4:00 | 4:00 | None | 3:00 | Both | Blow risk falls once the tread shoulder passes blow point. |
| F-221 | PLATEN TEMP LOW | 2 or 3 | P | MAX DEV | 10 °F | 20 °F | 20 °F | 1:30 | 3:00 | Source cavity | Alarm comes up at 6 °F low. Extension restores cure equivalent at the bead and shoulder. |
| F-221 | PLATEN TEMP LOW | 2 or 3 | LT | MAX DEV | 10 °F | 20 °F | 20 °F | 2:30 | 4:30 | Source cavity | Alarm comes up at 6 °F low. Extension restores cure equivalent at the bead and shoulder. |
| F-222 | PLATEN TEMP HIGH | 2 or 3 | P | MAX DEV | 10 °F | 20 °F | 20 °F | None | None | Source cavity | Alarm comes up at 6 °F high. Never extend. |
| F-222 | PLATEN TEMP HIGH | 2 or 3 | LT | MAX DEV | 10 °F | 20 °F | 20 °F | None | None | Source cavity | Alarm comes up at 6 °F high. Never extend. |
| F-231 | BLADDER LEAK | 2 or 3 | P | (none) | - | - | Always | None | None | Source cavity | Media between bladder and tire. SCRAP at any reading. Never extend. |
| F-231 | BLADDER LEAK | 2 or 3 | LT | (none) | - | - | Always | None | None | Source cavity | Media between bladder and tire. SCRAP at any reading. Never extend. |
| F-240 | CYCLE INTERRUPTED | 1 to 4 | P | OUT OF LIMIT | 1:00 | 5:00 | 5:00 | None | None | Both | Press stays closed. Never extend. Above 5:00 do not RESUME. |
| F-240 | CYCLE INTERRUPTED | 1 to 4 | LT | OUT OF LIMIT | 1:00 | 5:00 | 5:00 | None | None | Both | Press stays closed. Never extend. Above 5:00 do not RESUME. |
| F-251 | EXHAUST NOT COMPLETE | 4 EXHAUST | P | F-260 timer | See F-260 | See F-260 | See F-260 | None | None | Both | No limits of its own. F-260 always comes up with it; use the F-260 reading when the press opens. |
| F-251 | EXHAUST NOT COMPLETE | 4 EXHAUST | LT | F-260 timer | See F-260 | See F-260 | See F-260 | None | None | Both | No limits of its own. F-260 always comes up with it; use the F-260 reading when the press opens. |
| F-260 | PRESS NOT OPEN | 5 OPEN | P | OUT OF LIMIT | 2:00 | 6:00 | 6:00 | None | None | Both | Overcure. Timer runs from the scheduled opening time. |
| F-260 | PRESS NOT OPEN | 5 OPEN | LT | OUT OF LIMIT | 3:00 | 8:00 | 8:00 | None | None | Both | Overcure. Timer runs from the scheduled opening time. |
| F-270 | PCI LATE | After OPEN | P | OUT OF LIMIT | 0:45 | 1:30 | 1:30 | None | None | Source cavity | Cord shrinkage. Timer runs from press open to inflator at pressure. |
| F-270 | PCI LATE | After OPEN | LT | OUT OF LIMIT | 1:00 | 2:00 | 2:00 | None | None | Source cavity | Cord shrinkage. Timer runs from press open to inflator at pressure. |

**Sheet: General rules**

| No. | Rule |
|---|---|
| 1 | Class is read from the recipe prefix on the HMI: P = passenger, LT = light truck. |
| 2 | "Both" means the tires from both cavities get the same disposition. "Source cavity" means only the tire from the cavity shown in SOURCE on the HMI. |
| 3 | More than one alarm in the same cure: apply the worst disposition (SCRAP, then HOLD, then no tag) and the longest single extension. Do not add extensions together. |
| 4 | An extension must be entered before the press reaches step 4 EXHAUST. A tire that was due an extension and did not get it is SCRAP. |
| 5 | A new EXTEND entry replaces the earlier one. |
| 6 | A tire past the SCRAP limit still finishes its cycle. Never open a press early on a part-cured tire. No extension is needed. |
| 7 | HOLD tires go to Quality for cut or X-ray. Curing does not release them. |

**Sheet: Revision history**

| Rev | Date | By | Change |
|---|---|---|---|
| D | 2024-03-11 | S. Walker | F-270 added after inflator retrofit |
| E | 2025-01-20 | S. Walker | LT split out as its own class |
| F | 2025-09-08 | S. Walker | F-221 low band: extension added, tag removed |
| G | 2026-06-29 | S. Walker | Re-issued with HMI wording. F-222 note clarified. No limits changed. |

## CUR-SOP-114\_RevF\_Response\_to\_Cure\_Alarms.docx

[Open the file](inputs/CUR-SOP-114_RevF_Response_to_Cure_Alarms.docx) · Word document, 41 KB

| Document   | CUR-SOP-114                                                                                     | Revision  | F                 |
|------------|-------------------------------------------------------------------------------------------------|-----------|-------------------|
| Department | Curing (4 lines, 48 dual-cavity presses)                                                        | Effective | 2026-06-29        |
| Owner      | Thomas Hicks, Curing Department Manager                                                         | Replaces  | Rev E, 2025-09-08 |
| Approved   | Svetlana Walker, Tire Cure Engineering; Shirley Reynolds, Plant Safety; Pamela Ivanova, Quality | Training  | CUR-T-114         |

#### 1 Purpose and scope

This procedure tells the press operator how to respond when a cure alarm (F-2xx) comes up on a press, and how to disposition the tires that were in the press at the time. It applies to presses 1 to 48. Loader and unloader faults (F-3xx) are covered by CUR-SOP-120. Bladder changes are covered by CUR-SOP-131 and are done by the Press Mechanic.

#### 2 Background

Each press cures two tires at once, one in the left cavity and one in the right. The cycle has five steps, and the HMI shows which one is running: 1 SHAPE, 2 STEAM, 3 NITROGEN, 4 EXHAUST, 5 OPEN. After the press opens, each tire moves to the post-cure inflator (PCI). Steam, nitrogen and exhaust are supplied to the press as a whole, so a fault in any of them affects both tires. Platen temperature, bladder condition and the PCI are separate for each cavity.

The HMI shows the alarm code and text, the SOURCE (PRESS or CAVITY L or R), and a reading. For timed alarms the reading is OUT OF LIMIT, a timer in minutes and seconds that adds up the time out of limit during the cure. It stops when the condition clears and keeps its value until the next cure starts. For platen temperature alarms the reading is MAX DEV, the largest deviation from setpoint in °F during the cure.

#### 3 Responsibilities and contacts

| **Who**                  | **Responsible for**                                                      | **Contact** |
|--------------------------|--------------------------------------------------------------------------|-------------|
| Press Operator           | First response, extension, tags, log entry                               | \-          |
| Press Mechanic           | Press, valve, bladder and PCI faults                                     | Radio Ch 3  |
| Area Supervisor          | Release after E-stop; interruptions over 5:00; F-251 that does not clear | Radio Ch 1  |
| Utilities (boiler house) | Steam and nitrogen headers                                               | Ext. 4477   |
| Quality                  | HOLD tires                                                               | Ext. 4432   |

#### 4 General response

When the horn sounds, go to the press and read the alarm code, the recipe and the SOURCE on the HMI. The recipe prefix gives the tire class: P for passenger or LT for light truck. If F-211 or F-214 is showing, look along the line before doing anything else. When three or more presses show F-211 or F-214 within two minutes the cause is the supply header and not the press. In that case call Utilities and press LOAD INHIBIT on each affected press so that no green tires are loaded. The tires already in the presses are then handled one press at a time as described below.

Press ACK. This silences the horn. It does not reset the reading or clear the alarm. If two alarms are up, the HMI shows "1 of 2" and the arrow key brings up the second. Deal with both.

Compare the reading with the limits for that alarm and tire class in CTE-2231. If an extension is due, press EXTEND, key in the time from CTE-2231 and press ENTER. Enter the extension as soon as the reading passes into the band that calls for it, even if the alarm is still active. Extensions are only accepted before step 4 EXHAUST. If the reading later moves into a higher band, enter the larger extension; the new entry replaces the earlier one. If the reading passes the SCRAP limit no further extension is needed.

Let the cycle finish. A press is never opened early on a part-cured tire, even when the tire is already known to be scrap. When the press opens, take the final reading and tag the tires. If the alarm is still active when the press opens, press LOAD INHIBIT before the next green tires are loaded and call the Press Mechanic.

#### 5 Response by alarm

##### 5.1 F-211 STEAM PRESS LOW

Comes up in step 2 when internal steam pressure is below limit. Disposition both tires from the OUT OF LIMIT reading. When only one or two presses are affected and the reading passes the no-tag limit, call the Press Mechanic.

##### 5.2 F-214 NITROGEN PRESS LOW

Comes up in step 3 when internal nitrogen pressure is below limit. Respond as for F-211, using the F-214 limits.

##### 5.3 F-221 PLATEN TEMP LOW

Comes up when a platen is 6 °F or more below setpoint. Disposition only the tire in the source cavity, from the MAX DEV reading. Note that an extension is due in the no-tag band as well as in the HOLD band. The extension runs on both cavities because the press opens as one. This does not affect the disposition of the other tire.

##### 5.4 F-222 PLATEN TEMP HIGH

Comes up when a platen is 6 °F or more above setpoint. Disposition only the tire in the source cavity, from the MAX DEV reading. Do not extend.

##### 5.5 F-231 BLADDER LEAK

The tire in the source cavity is always SCRAP. Do not extend. Let the cycle finish, press LOAD INHIBIT and call the Press Mechanic for a bladder change. The tire from the other cavity is not affected.

##### 5.6 F-240 CYCLE INTERRUPTED

Comes up after a power dip, a controller fault or an E-stop. The press stays closed and the timer runs until the cycle is resumed. If an E-stop was pressed, do not resume until the Area Supervisor has released the press. Otherwise, when the cause has cleared and the reading is 5:00 or less, press RESUME. Disposition both tires from the OUT OF LIMIT reading. Do not extend. If the reading is above 5:00, do not press RESUME. Call the Area Supervisor, who will exhaust and open the press. Both tires are SCRAP.

##### 5.7 F-251 EXHAUST NOT COMPLETE

WARNING: The bladders still hold pressure at the end of the cycle. Opening the press can throw the tire, bladder or hot condensate and cause death or serious injury. Stand back behind the yellow floor line and keep others back. Do not press OPEN, do not use MANUAL or JOG, and do not reach past the guard.

Watch INTERNAL PSI on the HMI from behind the line. The press will open by itself when the pressure reaches 0. If it has not reached 0 when the OUT OF LIMIT timer shows 2:00, call the Press Mechanic and the Area Supervisor and stay at the line to keep people clear until they arrive. F-260 always comes up together with F-251. When the press has opened, disposition both tires using the F-260 reading and limits.

##### 5.8 F-260 PRESS NOT OPEN

The cycle has ended and the press has not opened, so the tires are overcuring. First make sure F-251 is not also showing; if it is, follow 5.7. If INTERNAL PSI reads 0, press OPEN once. If the press does not open, call the Press Mechanic. Do not press OPEN again. Disposition both tires from the OUT OF LIMIT reading when the press opens.

##### 5.9 F-270 PCI LATE

The tire has left the press and the PCI has not reached pressure in time. Press PCI START for the source cavity. If the PCI does not inflate, call the Press Mechanic. Disposition only the tire in the source cavity, from the OUT OF LIMIT reading.

#### 6 Tags and records

| **Disposition** | **Tag**                                                | **Where the tire goes**           |
|-----------------|--------------------------------------------------------|-----------------------------------|
| No tag          | None                                                   | Normal flow to inspection         |
| HOLD            | Yellow HOLD tag, form Q-118                            | Hold rack HR-2, then call Quality |
| SCRAP           | Red SCRAP tag, form Q-119. Crayon X on both sidewalls. | Scrap cart at the end of the line |

Write on every tag: press number and cavity, tire barcode, alarm code, final reading, extension entered, and clock number. If more than one alarm came up in the same cure, apply the worst disposition and the longest single extension. Extensions are not added together. A tire that was due an extension and did not get it is SCRAP.

#### 7 References

CTE-2231 Cure Alarm Disposition Limits. CUR-SOP-120 Loader and Unloader Faults. CUR-SOP-131 Bladder Change. EHS-PRO-008 Lockout/Tagout.

#### 8 Revision history

| **Rev** | **Date**   | **Change**                                                                                |
|---------|------------|-------------------------------------------------------------------------------------------|
| D       | 2024-03-11 | Added 5.9 for new inflators                                                               |
| E       | 2025-09-08 | Limits moved out of the SOP into CTE-2231                                                 |
| F       | 2026-06-29 | HMI wording updated after panel software change. Header-loss response added to section 4. |

## Curing\_alarm\_log\_2026Q2.xlsx

[Open the file](inputs/Curing_alarm_log_2026Q2.xlsx) · Excel workbook, 53 KB

**Sheet: Q2 2026 alarms**

| Event | Date | Time | Shift | Line | Press | Recipe | Alarm | HMI text | Source | OUT OF LIMIT (m:ss) | MAX DEV (°F) | Extension entered (m:ss) | Tag L | Tag R | Clock no. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26Q2-0001 | 2026-04-01 | 02:47 | Night | B | 20 | P-2171 | F-270 | PCI LATE | L | 0:21 |   |   | None | None | 22896 |
| 26Q2-0002 | 2026-04-01 | 05:42 | Night | A | 8 | P-2188 | F-214 | NITROGEN PRESS LOW | PRESS | 1:32 |   | 2:00 | None | HOLD | 22509 |
| 26Q2-0003 | 2026-04-01 | 09:38 | Day | B | 18 | P-2217 | F-260 | PRESS NOT OPEN | PRESS | 3:03 |   |   | HOLD | HOLD | 24130 |
| 26Q2-0004 | 2026-04-01 | 13:20 | Day | A | 5 | P-2240 | F-231 | BLADDER LEAK | R |   |   |   | None | SCRAP | 22329 |
| 26Q2-0005 | 2026-04-01 | 17:32 | Day | B | 17 | P-2188 | F-260 | PRESS NOT OPEN | PRESS | 3:12 |   |   | HOLD | None | 22134 |
| 26Q2-0006 | 2026-04-01 | 21:38 | Night | B | 17 | P-2188 | F-211 | STEAM PRESS LOW | PRESS | 1:48 |   | 2:00 | HOLD | HOLD | 24697 |
| 26Q2-0007 | 2026-04-01 | 22:06 | Night | A | 12 | P-2164 | F-214 | NITROGEN PRESS LOW | PRESS | 0:06 |   |   | None | None | 22374 |
| 26Q2-0008 | 2026-04-01 | 23:51 | Night | C | 31 | P-2240 | F-214 | NITROGEN PRESS LOW | PRESS | 1:26 |   | 2:00 | HOLD | HOLD | 25343 |
| 26Q2-0009 | 2026-04-02 | 00:45 | Night | A | 1 | P-2164 | F-251 | EXHAUST NOT COMPLETE | PRESS | 5:53 |   |   | HOLD | HOLD | 24326 |
| 26Q2-0010 | 2026-04-02 | 15:55 | Day | B | 14 | P-2217 | F-221 | PLATEN TEMP LOW | L |   | -11 | 3:00 | HOLD | None | 24815 |
| 26Q2-0011 | 2026-04-02 | 18:42 | Night | B | 20 | P-2171 | F-312 | NO GREEN TIRE | L |   |   |   | None | None | 20379 |
| 26Q2-0012 | 2026-04-02 | 21:41 | Night | B | 13 | P-2171 | F-214 | NITROGEN PRESS LOW | PRESS | 2:11 |   | 2:00 | HOLD | None | 20379 |
| 26Q2-0013 | 2026-04-02 | 22:56 | Night | B | 24 | P-2188 | F-260 | PRESS NOT OPEN | PRESS | 5:35 |   |   | HOLD | None | 22806 |
| 26Q2-0014 | 2026-04-02 | 23:54 | Night | C | 34 | P-2240 | F-318 | UNLOADER ARM FAULT | R |   |   |   | None | None | 27003 |
| 26Q2-0015 | 2026-04-03 | 01:04 | Night | C | 25 | P-2164 | F-270 | PCI LATE | R | 2:47 |   |   | None | SCRAP | 20379 |
| 26Q2-0016 | 2026-04-03 | 02:55 | Night | D | 39 | LT-3342 | F-231 | BLADDER LEAK | L |   |   |   | SCRAP | None | 23491 |
| 26Q2-0017 | 2026-04-03 | 05:31 | Night | D | 42 | LT-3325 | F-211 | STEAM PRESS LOW | PRESS | 2:56 |   | 3:00 | SCRAP | SCRAP | 27473 |
| 26Q2-0018 | 2026-04-03 | 06:58 | Day | C | 36 | LT-3342 | F-211 | STEAM PRESS LOW | PRESS | 0:07 |   |   | None | None | 22806 |
| 26Q2-0019 | 2026-04-03 | 08:28 | Day | D | 46 | LT-3342 | F-221 | PLATEN TEMP LOW | L |   | -7 | 2:30 | None | None | 24428 |
| 26Q2-0020 | 2026-04-03 | 18:07 | Night | B | 13 | P-2171 | F-221 | PLATEN TEMP LOW | L |   | -7 | 1:30 | None | None | 21801 |
| 26Q2-0021 | 2026-04-04 | 01:58 | Night | B | 22 | P-2217 | F-221 | PLATEN TEMP LOW | R |   | -10 | 1:30 | None | None | 27003 |
| 26Q2-0022 | 2026-04-04 | 02:54 | Night | D | 40 | LT-3325 | F-221 | PLATEN TEMP LOW | L |   | -10 | 2:30 | None | None | 23491 |
| 26Q2-0023 | 2026-04-04 | 06:28 | Day | B | 23 | P-2164 | F-231 | BLADDER LEAK | L |   |   |   | SCRAP | None | 22374 |
| 26Q2-0024 | 2026-04-04 | 08:08 | Day | C | 27 | P-2164 | F-260 | PRESS NOT OPEN | PRESS | 0:50 |   |   | None | None | 23491 |
| 26Q2-0025 | 2026-04-04 | 09:20 | Day | C | 25 | P-2240 | F-214 | NITROGEN PRESS LOW | PRESS | 1:02 |   | 2:00 | HOLD | HOLD | 27929 |
| 26Q2-0026 | 2026-04-04 | 10:02 | Day | D | 45 | LT-3342 | F-260 | PRESS NOT OPEN | PRESS | 7:37 |   |   | SCRAP | SCRAP | 22806 |
| 26Q2-0027 | 2026-04-04 | 10:14 | Day | D | 43 | LT-3325 | F-270 | PCI LATE | L | 0:57 |   |   | None | None | 24326 |
| 26Q2-0028 | 2026-04-04 | 12:47 | Day | A | 4 | P-2240 | F-312 | NO GREEN TIRE | L |   |   |   | None | None | 21190 |
| 26Q2-0029 | 2026-04-04 | 15:59 | Day | C | 29 | P-2164 | F-222 | PLATEN TEMP HIGH | L |   | 18 |   | HOLD | None | 26881 |
| 26Q2-0030 | 2026-04-04 | 17:16 | Day | C | 34 | P-2240 | F-214 | NITROGEN PRESS LOW | PRESS | 1:41 |   | 2:00 | HOLD | HOLD | 22896 |
| 26Q2-0031 | 2026-04-04 | 18:48 | Night | D | 40 | LT-3325 | F-214 | NITROGEN PRESS LOW | PRESS | 1:05 |   | 3:00 | HOLD | HOLD | 22509 |
| 26Q2-0032 | 2026-04-04 | 21:38 | Night | C | 30 | P-2164 | F-214 | NITROGEN PRESS LOW | PRESS | 0:23 |   |   | None | None | 24697 |
| 26Q2-0033 | 2026-04-04 | 21:45 | Night | D | 39 | LT-3342 | F-312 | NO GREEN TIRE | L |   |   |   | None | None | 22806 |
| 26Q2-0034 | 2026-04-05 | 10:47 | Day | D | 41 | LT-3310 | F-260 | PRESS NOT OPEN | PRESS | 0:35 |   |   | None | None | 28541 |
| 26Q2-0035 | 2026-04-05 | 11:22 | Day | B | 15 | P-2205 | F-221 | PLATEN TEMP LOW | L |   | -7 | 1:30 | None | None | 22509 |
| 26Q2-0036 | 2026-04-05 | 11:22 | Day | C | 29 | P-2164 | F-221 | PLATEN TEMP LOW | R |   | -6 | 1:30 | None | None | 25467 |
| 26Q2-0037 | 2026-04-05 | 16:50 | Day | A | 10 | P-2205 | F-240 | CYCLE INTERRUPTED | PRESS | 0:17 |   |   | None | None | 24697 |
| 26Q2-0038 | 2026-04-05 | 19:26 | Night | C | 28 | P-2164 | F-221 | PLATEN TEMP LOW | R |   | -7 | 1:30 | None | None | 28541 |
| 26Q2-0039 | 2026-04-05 | 20:17 | Night | B | 22 | P-2217 | F-240 | CYCLE INTERRUPTED | PRESS | 2:46 |   |   | HOLD | HOLD | 20379 |
| 26Q2-0040 | 2026-04-06 | 01:47 | Night | B | 20 | P-2171 | F-214 | NITROGEN PRESS LOW | PRESS | 1:00 |   |   | None | None | 24130 |
| 26Q2-0041 | 2026-04-06 | 02:13 | Night | C | 35 | LT-3342 | F-211 | STEAM PRESS LOW | PRESS | 1:07 |   | 3:00 | HOLD | HOLD | 23491 |
| 26Q2-0042 | 2026-04-06 | 07:20 | Day | A | 4 | P-2240 | F-318 | UNLOADER ARM FAULT | L |   |   |   | None | None | 24326 |
| 26Q2-0043 | 2026-04-06 | 12:28 | Day | A | 2 | P-2171 | F-211 | STEAM PRESS LOW | PRESS | 1:00 |   | 2:00 | HOLD | HOLD | 22374 |
| 26Q2-0044 | 2026-04-06 | 12:33 | Day | B | 16 | P-2171 | F-251 | EXHAUST NOT COMPLETE | PRESS | 4:09 |   |   | HOLD | HOLD | 27003 |
| 26Q2-0045 | 2026-04-06 | 14:58 | Day | D | 38 | LT-3325 | F-240 | CYCLE INTERRUPTED | PRESS | 0:36 |   |   | None | None | 21801 |
| 26Q2-0046 | 2026-04-06 | 22:07 | Night | C | 31 | P-2240 | F-211 | STEAM PRESS LOW | PRESS | 2:10 |   |   | SCRAP | SCRAP | 23491 |
| 26Q2-0047 | 2026-04-06 | 22:48 | Night | B | 16 | P-2171 | F-240 | CYCLE INTERRUPTED | PRESS | 1:28 |   |   | HOLD | HOLD | 22329 |
| 26Q2-0048 | 2026-04-07 | 00:47 | Night | B | 20 | P-2171 | F-214 | NITROGEN PRESS LOW | PRESS | 1:06 |   | 2:00 | HOLD | HOLD | 26259 |
| 26Q2-0049 | 2026-04-07 | 01:08 | Night | A | 4 | P-2164 | F-211 | STEAM PRESS LOW | PRESS | 0:18 |   |   | None | None | 25985 |
| 26Q2-0050 | 2026-04-07 | 02:41 | Night | C | 30 | P-2188 | F-211 | STEAM PRESS LOW | PRESS | 1:42 |   |   | HOLD | HOLD | 22134 |
| 26Q2-0051 | 2026-04-07 | 06:29 | Day | B | 14 | P-2217 | F-211 | STEAM PRESS LOW | PRESS | 1:51 |   | 2:00 | HOLD | HOLD | 24130 |
| 26Q2-0052 | 2026-04-07 | 14:28 | Day | A | 4 | P-2240 | F-240 | CYCLE INTERRUPTED | PRESS | 6:22 |   |   | SCRAP | SCRAP | 25985 |
| 26Q2-0053 | 2026-04-07 | 15:07 | Day | C | 29 | P-2164 | F-214 | NITROGEN PRESS LOW | PRESS | 0:46 |   |   | None | None | 25467 |
| 26Q2-0054 | 2026-04-07 | 15:40 | Day | B | 15 | P-2205 | F-222 | PLATEN TEMP HIGH | L |   | 7 |   | None | None | 20379 |
| 26Q2-0055 | 2026-04-08 | 03:55 | Night | D | 41 | LT-3310 | F-221 | PLATEN TEMP LOW | L |   | -18 | 4:30 | HOLD | None | 24600 |
| 26Q2-0056 | 2026-04-08 | 04:05 | Night | B | 14 | P-2217 | F-260 | PRESS NOT OPEN | PRESS | 0:26 |   |   | None | None | 22329 |
| 26Q2-0057 | 2026-04-08 | 04:11 | Night | A | 2 | P-2171 | F-260 | PRESS NOT OPEN | PRESS | 10:58 |   |   | SCRAP | SCRAP | 22134 |
| 26Q2-0058 | 2026-04-08 | 11:21 | Day | D | 47 | LT-3342 | F-211 | STEAM PRESS LOW | PRESS | 0:41 |   |   | None | None | 27473 |
| 26Q2-0059 | 2026-04-08 | 14:10 | Day | A | 11 | P-2240 | F-211 | STEAM PRESS LOW | PRESS | 0:07 |   |   | None | None | 24697 |

… (578 more rows and more columns in the original file)

**Sheet: About**

| Source | Curing MES alarm history, Nashville plant, presses 1-48 |
|---|---|
| Period | April 1 to June 30, 2026 |
| Extracted | 2026-07-27, P. Ivanova, Quality Assurance |
| One row | One alarm event on one press. An event is logged under the first alarm to come up. |
| Source column | PRESS or the cavity (L, R), as shown on the HMI |
| F-251 rows | OUT OF LIMIT is the F-260 timer when the press opened |
| Tag L / Tag R | Tag recorded on the tire from each cavity. "None" means the tire went on to inspection. |
| F-3xx rows | Loader and unloader faults. Not cure alarms; handled under CUR-SOP-120. |

## HF-2026-058\_Field\_notes\_curing\_alarms.docx

[Open the file](inputs/HF-2026-058_Field_notes_curing_alarms.docx) · Word document, 39 KB

Nashville Plant, presses 1 to 48. Visits July 14 to 23, 2026, two day shifts and two night shifts. 11 operators (7 day, 4 night), 2 supervisors, 1 press mechanic. I watched 26 live alarms and ran 18 talk-throughs at idle presses. Operators tend 12 presses each.

#### What operators do now

- Horn sounds. Walk to the press (10 to 70 seconds). Read the code off the HMI. Press ACK.

- Most then go from memory. 8 of 11 could not give the scrap limit for F-260 or F-270. Nobody opened the SOP during a live alarm. It is in a binder at the supervisor desk, about 200 ft from Line D.

- They look for the alarm code first, then for P or LT, then for the number. All 11 did it in that order in the talk-throughs.

- If they are unsure they radio the supervisor. Luz Henry counts 15 to 20 such calls a shift.

- The tag is written 5 to 15 minutes after the alarm, once the press opens. Several go back to the HMI at that point for the reading, so the card is used twice for one alarm.

#### Where it goes wrong

Pamela Ivanova audited the second-quarter log against CTE-2231. Of 599 cure alarms, 62 had a wrong tag or extension:

| **Error**                                          | **Events** |
|----------------------------------------------------|------------|
| Only one tire tagged on an alarm that affects both | 36         |
| LT tire judged on the P limits                     | 14         |
| Extension due but not entered                      | 12         |
| Total                                              | 62         |

- One-tire tags: the HMI says SOURCE: PRESS and operators are not sure what that means. "Press means me, right? So I tag the one I can see." (Operator 4, nights)

- Missed extensions: people wait for the alarm to clear, and by then the press is in EXHAUST and EXTEND is locked out. On F-221 some do not know an extension is due when there is no tag.

- F-251: 3 of 11 said they would try OPEN or JOG "to help it along". Shirley Reynolds asked that this be the first thing anyone sees.

- Header dips: two operators worked through six presses one by one before anybody called the boiler house.

- Adding up extensions when two alarms came in the same cure (2 of 11 in talk-through).

#### Place and conditions

| **Item**           | **Measured / observed**                                                                                                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mounting           | Hinged 11 x 17 in. frame on the guard post beside each HMI, one frame per press. Portrait. It takes one sheet. The front faces the operator; the back is seen by swinging the frame over. |
| Reading distance   | 24 to 29 in., eye to card, standing. 29 in. is the farthest (tallest operator, not leaning in). Use 29 in.                                                                                |
| Light at the frame | 21 to 34 fc, LED high-bay. Some glare on gloss laminate, so we will use matte.                                                                                                            |
| Heat and noise     | 96 to 104 °F, 88 to 92 dBA. Hearing protection worn. No time for reading long text.                                                                                                       |
| Hands              | Heat-resistant gloves. Operators can swing the frame but will not turn pages.                                                                                                             |
| Vision             | One operator is red-green color-blind. Several wear smudged safety glasses.                                                                                                               |
| Print              | Plant print shop prints 11 x 17 in. in color, 0.5 in. margin.                                                                                                                             |

#### Words

- Operators use the HMI codes and words, since those are what they see. "F-214" was understood by all. "Low internal media pressure" was not.

- "Disposition" was read as "position" twice. They say "tag it" or "what tag".

- PCI, ACK and LT are known to everyone. CTE, TOL and QA hold codes are not.

#### Other cards on the floor

A home-made card is taped up at 9 presses. It is from 2024 and has no separate LT limits. Luz Henry is taking these down the week of August 10, before our draft goes up.

#### Tryout

Michelle Moore and five other operators will try the draft at presses 27 and 41 from August 18. I will run six scenarios with each of them. I have the scenario sheets; nothing more is needed for that.

## HFE-STD-012\_Rev3\_Job\_Aids.pdf

[Open the file](inputs/HFE-STD-012_Rev3_Job_Aids.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Harpeth Tire & Rubber Company   |   Corporate Standard
HFE-STD-012 Rev 3
Page 1
HFE-STD-012
Job Aids and Quick Reference Cards
Revision 3. Effective January 12, 2026. Owner: Doris Williamson, Manager, Human Factors &
Ergonomics. Applies to all plants.
1 Scope
This standard covers printed aids that are used while the work is being done: quick reference cards,
decision aids and procedural storyboards. It does not cover safety signs, training handouts or work
instructions kept in binders.
2 Content
2.1 An aid holds only what the user needs at the point of use. Leave out background, reasons and
responsibilities.
2.2 Every value, action and contact must match the current released source document. Do not round or
simplify a limit.
2.3 The user must be able to finish the task from the aid alone. Do not send the user to another
document for a limit or a step.
2.4 Use the words and codes that the user sees on the equipment, spelled the same way. Avoid any
abbreviation that is not on the equipment or in daily use on the floor.
2.5 Start each step with a verb. Put one action in each step. Where an action depends on a condition,
give the condition first.
2.6 Write limits as ranges that meet without a gap or an overlap (for example, "0:31 to 2:00"). Do not
make the user work out a range from a single number.
3 Order and layout
3.1 An item with a risk of death or serious injury comes first, on the front, set apart from everything else.
3.2 Steps that are common to all cases come next, in the order they are done.
3.3 Where the user looks up one case out of several, order the cases by how often they occur, most
frequent first, based on at least three months of records. Keep the parts of each case in the same place
every time.
3.4 Do not split a case across two sides. If both sides are used, each side must say what is on the
other.
3.5 Margins are at least 0.5 in. Leave white space between cases.
4 Legibility
4.1 Character size is set by the height of a capital letter and the farthest normal reading distance.
Text
Visual angle, minimum
Codes, limits, decisions and tags, warnings, headings
22 minutes of arc
All other text read during the task
16 minutes of arc

--- page 2 of 2 ---
Harpeth Tire & Rubber Company   |   Corporate Standard
HFE-STD-012 Rev 3
Page 2
Text
Visual angle, minimum
Identification block (section 6)
No minimum angle; 8 pt or larger
4.2 Use a plain sans-serif typeface, such as Arial or Helvetica. Do not use italics or narrow versions.
Use capitals only for labels, tags and words shown in capitals on the equipment.
4.3 Contrast between text and its background must be at least 7:1.
5 Color
5.1 Color never carries meaning by itself. Pair it with a word, a shape or a position, so that the aid still
works in a black-and-white copy.
Color
Use
Orange, with the safety alert symbol and the word WARNING
Hazard that could cause death or serious injury
Yellow
HOLD
Red
SCRAP
White or light gray
No tag; normal flow
Dark blue or black
Headings and codes
6 Identification block
Place this at the foot of each side: aid number, title, revision and date, side (1 of 2, 2 of 2), source
documents with their revisions, owner, and the word DRAFT until the aid is released.
7 Files and release
7.1 Keep a print-ready PDF at full size with fonts embedded, and an editable file that matches it.
7.2 A new aid is tried out with at least five users before release. Drafts carry a letter revision (A, B). The
first release is revision 1.
8 Revision history
Rev
Date
Change
1
May 14, 2021
First issue
2
March 6, 2024
Color table aligned with plant tags
3
January 12, 2026
Visual angle replaces fixed point sizes in section 4
```

## HMI\_press27\_F-214.png

[Open the file](inputs/HMI_press27_F-214.png) · picture, 66 KB

Picture, 1280 x 800 pixels (66 KB).

## HMI\_press41\_F-221\_extend.png

[Open the file](inputs/HMI_press41_F-221_extend.png) · picture, 78 KB

Picture, 1280 x 800 pixels (78 KB).
