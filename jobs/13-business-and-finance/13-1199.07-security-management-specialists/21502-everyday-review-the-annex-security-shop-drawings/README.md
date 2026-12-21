# Review the Annex security shop drawings

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Security Management Specialists](../README.md) › everyday assignment for O\*NET task 21502

> **O\*NET task:** Review design drawings or technical documents for completeness, correctness, or appropriateness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a contractor's access control, camera and intrusion drawings against the project requirements, then return a marked-up set and a completed comment log. |
|:---|:---|
| Employer (invented) | Intervale Reference Laboratory, Burlington, VT |
| To hand over | Marked-up PDF drawing set and completed Excel comment log |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order FAC-26-0412**  
> **Opened:** Monday, April 13, 2026  
> **From:** Margaret Bailey, Facilities Project Manager  
> **Assigned to:** Nathan Tanaka, Security Management  
> **Site:** Pine Street Annex, Burlington  
> **Due:** Monday, April 20, end of day  
> **Subject:** Security shop drawings for the Annex are in, need your review
>
> Hi Nathan,
>
> The security shop drawings for the Annex finally landed. Malletts Bay sent them Friday through Kettle Brook (submittal 28 13 00-02). Could you do the owner's security review, same as you did for the product data in March?
>
> Please check the set against our spec, the door hardware schedule and ASI-04 (that's the 113B change Nicholas in the tox lab asked for). I'd like two things back:
>
> 1. The drawing set marked up, as a PDF. Number your comments on the sheets so they match the log.
> 2. The comment log (.xlsx) with your comments added and the open items from the first round updated. Please put your review action for -02 in the register tab too.
>
> Both go to Teresa Cooper at Hargrove Lyle, and she sends them on to Christopher Olson at Malletts Bay. So please write each comment so Christopher can fix it without calling us.
>
> Oh, and they say the rack elevation sheet is waiting on our IT group. Joseph tells me he sent them the rack units and wall space last week, so that shouldn't be holding anything up now.
>
> They want to start rough-in the week of May 4, and the readers and panels have a long lead time. If something can't be ordered yet, I'd rather hear it from you now. I'm in and out this week (the freezers for the archive are arriving, wish me luck) but everything you need should be attached.
>
> Thanks so much!  
> Margaret  
> margaret.bailey@intervalereflab.com
>
> **Attachments**
> - 281300-02_Shop_Drawings_2026-04-10.pdf
> - 281300-02_Transmittal.pdf
> - Spec_28_13_00_Electronic_Security_Conformed.pdf
> - A-601_Door_Hardware_Schedule_ASI-04.xlsx
> - ASI-04_Door_113B.pdf
> - 281300_Submittal_Comment_Log.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [281300-02\_Shop\_Drawings\_2026-04-10.pdf](inputs/281300-02_Shop_Drawings_2026-04-10.pdf) · PDF, 72 KB
- [281300-02\_Transmittal.pdf](inputs/281300-02_Transmittal.pdf) · PDF, 41 KB
- [281300\_Submittal\_Comment\_Log.xlsx](inputs/281300_Submittal_Comment_Log.xlsx) · Excel workbook, 9 KB
- [A-601\_Door\_Hardware\_Schedule\_ASI-04.xlsx](inputs/A-601_Door_Hardware_Schedule_ASI-04.xlsx) · Excel workbook, 10 KB
- [ASI-04\_Door\_113B.pdf](inputs/ASI-04_Door_113B.pdf) · PDF, 59 KB
- [Spec\_28\_13\_00\_Electronic\_Security\_Conformed.pdf](inputs/Spec_28_13_00_Electronic_Security_Conformed.pdf) · PDF, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [281300-02\_Shop\_Drawings\_Owner\_Review.pdf](output/281300-02_Shop_Drawings_Owner_Review.pdf) · PDF, 1.4 MB
- [281300\_Submittal\_Comment\_Log.xlsx](output/281300_Submittal_Comment_Log.xlsx) · Excel workbook, 15 KB

281300-02\_Shop\_Drawings\_Owner\_Review.pdf (the first 2 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="281300-02_Shop_Drawings_Owner_Review.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="281300-02_Shop_Drawings_Owner_Review.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Hi Margaret,
>
> The security review is done. The action is **Revise and Resubmit**: 24 comments, 17 of which must be corrected. The marked-up set and the updated log are ready for Teresa.
>
> **Readers and access panels can't be ordered yet.** Their 5 weeks starts when a corrected set is approved, not this week. If that happened by May 1, they would arrive around June 5. Approval by their April 24 date would have meant May 29.
>
> | Hold | Can go ahead, subject to Teresa's review |
> |---|---|
> | Readers and access panels | All cameras |
> | Lock power supplies and batteries | Security network switch and video intercom |
> | Recorder, UPS and intrusion panel | Intrusion field devices (motion detectors, contacts, keypads, duress buttons) |
> | Rough-in at every card reader door and in the MDF (room 104) | Cabling for those items, except the new 113B camera and the vault motion detector |
>
> So rough-in can start the week of May 4 for cameras and intrusion devices. The card reader doors can only join if the corrected set is approved first. The electric strike shown at 115A should not be ordered at all.
>
> **The main problems**
> - **ASI-04:** the 113B reader and its camera are missing entirely.
> - **109A:** the magnetic lock has no push-to-exit release, which is a life safety item.
> - **115A:** it's a fire-rated door, but they show a fail-safe strike instead of the scheduled fail-secure lock.
> - **Readers:** they're drawn at 54 inches instead of 42, with wiring the spec doesn't accept. The server room reader has no keypad, and the 115B reader is on the wrong side of the door.
> - **Capacity:** there are no spare reader ports. The recorder holds 32 TB and needs 42.8. The lock wiring to 100A and 116B is too light.
>
> From the first round, two items are closed and three stay open.
>
> **If they ask for extra money for ASI-04:** the panels and recorder were already short of the spec without 113B, so that shortfall isn't all down to the ASI.
>
> **Two things to check**
> 1. Can Joseph confirm what he sent Malletts Bay, and when? I told them the rack information went out the week of April 6 and the rack sheet is now due with the resubmittal.
> 2. Are you comfortable with two settings I chose? The courier door (116B) alarms after being held open 30 seconds. The vault re-arms after 10 minutes without motion if someone leaves without badging out.
>
> I dated everything April 20. Please change that if it goes out sooner. Good luck with the freezers!
>
> Files are in output/:
> - 281300-02_Shop_Drawings_Owner_Review.pdf
> - 281300_Submittal_Comment_Log.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The review catches the faults that matter, gives correct fixes and says clearly what cannot be ordered yet. The 30-second door alarm is an adjustable setting, and the misplaced button sketch is covered by correct written instructions.
- **Nothing** (the middle answer). It catches the serious errors, gives clear fixes and says what can be ordered. The door alarm time is the standard, easily changed setting. The misplaced button sketch is overruled by correct written instructions.
- **Nothing**. It catches the serious errors and gives clear fixes and a hold list. The 30-second door alarm is a setting the Owner's reviewer can choose and change later. Written instructions place the exit button correctly despite the rough sketch.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword comment 02-15 in the log, on sheet SY-501 and in its pop-up note to say 116B's 30 seconds is only proposed, and ask Margaret for the Owner's decision.
- **12 minutes** (counts). Reword comment 02-15 in the log, on sheet SY-501 and in its pop-up note to say the 116B time awaits the Owner's decision, and ask Margaret to confirm it.
- **12 minutes**. Reword comment 02-15 in the log and on drawing sheet SY-501 to say the 116B time awaits the Owner's decision, with 30 seconds only suggested, and ask Margaret to confirm.

**Confirmed mistakes**

Mistakes that matter:

1. The contractor asked the Owner to confirm how long courier door 116B may stay open before alarming. Comment 02-15 answers 30 seconds as settled, but no file gives that decision. It should have been flagged for the Owner to confirm. *(reasoning or advice)*

Slips that would do no harm:

1. The exit button to be added at door 109A is sketched on the hinge side on SY-401 but the latch side on SY-101. The SY-401 sketch also scales to about 39 inches high, below the required 40 to 48. The written instructions are correct. *(layout or craft)*

The verdict: A thorough, accurate review: it catches the missing door and camera, the life-safety, lock, power and storage errors, and says clearly what can be ordered. Its main flaw is presenting an unconfirmed door-alarm time as the Owner's decision; one button sketch is also inconsistent.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches nearly every conflict with the spec, hardware schedule and ASI-04, and gives the contractor worked corrections he can act on without calling. | It catches the serious design faults, recalculates storage, battery and voltage figures correctly, and tells the contractor exactly what to change on each sheet. | It finds the serious faults across all sheets and gives the contractor exact, recalculated fixes, numbered the same on the drawings and in the log. |
| What holds it back | It tells the contractor 30 seconds for the courier door alarm as settled, when the Owner had been asked to decide and nobody had. | It settles the courier door's 30-second held-open time as if the Owner had decided it, instead of asking Margaret to confirm. | It settles the courier door's 30-second alarm delay on the Owner's behalf, when the contractor had asked the Owner to decide. |
| Why this grade | The review finds the serious faults, recalculates storage, batteries and wiring correctly, numbers comments to match the drawings, and says what can and cannot be ordered. One unconfirmed door timing is easily changed later. | The review finds the missing door and camera, wrong lock, unsafe exit arrangement and undersized equipment, with correct fixes and a clear order/hold list. One unconfirmed alarm time and a rough sketch barely reduce its usefulness. | It catches life-safety, lock, power, storage and missing-door errors, and says what can and cannot be ordered. Most reviewers would miss several or skip the recalculations. The unconfirmed door delay is easily corrected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The marked drawings and log match, the faults are real against the specification, the sums hold, and each comment tells the contractor what to fix. What can and cannot be ordered is clear. It can go to the architect.
- **Nothing** (counts). The review catches the missing door, safety, wiring and capacity problems. Its figures hold up, the numbered comments match between drawings and log, and it says clearly what can and cannot be ordered. It can go to the architect.
- **Nothing**. The review catches the serious faults, its figures check out against the specification, and drawings and log carry matching numbers. Each comment tells the contractor what to fix, and the message says clearly what can be ordered.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The review catches the serious faults in the contractor's drawings, gets the figures right, and tells the contractor how to fix each one. It also says clearly what can and cannot be ordered yet. No mistakes were found when it was checked against the project files.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the real conflicts across every sheet and gives the contractor exact, recalculated fixes, numbered identically on the drawings and in the log. | It catches every significant conflict with the spec, hardware schedule and ASI-04, and gives the contractor exact, calculated fixes keyed to clouds on the sheets. | It catches every significant conflict with the spec, hardware schedule and ASI-04, and gives the contractor exact, calculated fixes keyed to clouded sheets. |
| What holds it back | Some log comments are long and dense, and a few settings, such as the vault re-arm delay, are the reviewer's own choice awaiting the owner's agreement. | Some log comments are long and dense, bundling many corrections across several sheets into one entry. | Some log comments are long and dense, and two owner settings were written in before Margaret had confirmed them. |
| Why this grade | It finds the missing door and camera, the unsafe lock release, and the undersized storage, batteries and wiring. It says how to fix each one and tells the owner plainly what cannot be ordered yet. | The review finds the safety, fire-door, capacity and wiring faults, and its corrected figures agree with the spec. It says plainly what can and cannot be ordered. Most reviewers would miss several items or explain fixes less fully. | It finds the missing door and camera, the life safety gap, and the undersized storage, batteries and wiring, with correct figures. It also tells Margaret plainly what can and cannot be ordered, which many reviewers would skip. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reviewed the 8 original sheets myself against the spec, A-601 and ASI-04, then compared: every discrepancy I found is covered by a comment (113B, C-15, 115B reader side, M-3, 54 in. readers, Wiegand, 115A strike, 109A release, 111B DPS, 104A keypad, spare ports, IN-07 used twice, C-06, storage, batteries, voltage drop, riser count, SY-402).
- Storage by Table C retention: 42.77 TB with C-15 and 38.88 TB without. Matches 42.8 and 38.9. Both suggested RAID 6 arrays give 48 TB.
- Voltage drop, round trip: 100A 3.66 V/15.2%, 116B 2.54 V/10.6%, 109B 7.3%, 115A 0.60 V/2.5%. The 16 and 14 AWG figures also match.
- Batteries with the 1.25 factor: LPS-1 14.75 Ah (16.75 with 113B), LPS-2 14.25/15.0/17.0 Ah, ACP 11.5 Ah, ICP 15.0 Ah. All match.
- Reader ports: 17 needed, 6 usable per 8-port panel, 9 per 12-port enclosure. Reader totals of 14 RD-40 and 3 RDK-40 are correct.
- Camera pixel density: C-06 gives 63 ppf at 100 deg, 80.1 at 86 deg and 107 at 70 deg. At 23 ft and 70 deg it gives 83 ppf. The far end of the bench measures about 22.6 ft from the camera on the plan.
- PoE with C-15 is 270.35 W, 73%. Switch port count of 22, or 23 with a third panel, is correct.
- Plan markups: 113B, its reader and C-15 match SKS-04. The 115B reader is moved to the dock side, and the 109A release is on the corridor side within 60 in. of the door.
- Numbering: all 24 comments appear on the sheets and in the log under the same numbers. The 17 A, 4 B and 3 C counts are correct, and the stamp lists match each sheet.
- Log: original entries are unchanged except the five first-round statuses. The two closures and three still-open items are supported by the drawings. The register shows R&R.
- Message: the 5-week dates (May 1 to June 5, April 24 to May 29) are correct, and the hold and release lists agree with SY-001 and the register.
- Viewed all 8 marked sheets and three of the five log page images: markups are legible and do not hide needed content.

Inspector 2:

- Own review of the drawings against the spec tables, A-601 and ASI-04: every discrepancy I found (113B, C-15, 115B, M-3, 54 in. readers, Wiegand, 115A strike, 109A release, 111B DPS, 104A keypad, spare ports, IN-07 duplicate, vault arming, C-06, storage, port list, battery, voltage drop, riser C-14, SY-402) is in the log
- Storage recalculated by camera retention: 10.37 + 5.18 + 27.22 = 42.8 TB, and 38.9 TB without C-15. Matches
- Round-trip voltage drop recalculated: 100A 3.66 V (15.2%), 116B 2.54 V (10.6%), 109B 7.3%, 115A 0.60 V, plus the 14 and 16 AWG alternatives. All match
- Battery Ah with the 1.25 factor: LPS-1 14.8/16.8, LPS-2 14.3/15.0/17.0, ACP 11.5, ICP 15.0. All match
- Reader port count and 20% spare rule: 17 needed, 6 usable per 8-port panel, 9 per 12-port. Correct
- Reader totals after the changes, 14 RD-40 and 3 RDK-40. Correct
- Pixel density: C-06 63 ppf at 100 deg, 86 deg limit, 107 ppf at 70 deg; far end of bench scaled from the plan at about 23 ft gives 83 ppf. Correct
- PoE with C-15 is 270.4 W, 73%; switch ports 22 used, or 23 with a third panel. Correct
- Dates: ASI issued 14 days before the submittal; May 1 plus 5 weeks is June 5, April 24 plus 5 weeks is May 29. Correct
- Priority counts 17 A, 4 B, 3 C agree across the log, register, cover sheet and message
- All 24 comment numbers appear on the marked sheets and match the log; the per-sheet lists in the stamps agree
- Compared text of the marked PDF with the original: no contractor text lost on any of the 8 sheets
- Compared the log with the original: only the five open first-round statuses changed, and each new status is supported by the drawings
- Viewed all 8 marked sheets: 113B reader and C-15 positions match SKS-04, the 115B and 109A markups are on the correct side, and comments are readable
- Viewed log and register pages 1 to 4: comment text is not cut off, and the R&R action and return date are filled in
- Hold and proceed lists in the message, cover sheet and register agree with each other and with spec 1.5 A.3

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Review action for 28 13 00-02 is Revise and Resubmit. Life-safety, scope, capacity and locking errors mean panels, recorder and lock wiring cannot be released. SY-402 (rack and wall elevations, spec 1.4 B.9) is also missing.
   - The work **agrees**
2. ASI-04 (March 27, 14 days before submittal) is not in the set: door 113B has no reader, lock, DPS, points or lock power, and camera C-15 is absent from SY-102, SY-301, SY-502 and the calculations. Adding them gives 15 controlled doors, 17 readers and 15 cameras.
   - The work **agrees**
3. Panels: 16 readers use all 16 ports (8 of 8 in each ACP), so 0 spare. Spec 2.1 B needs 2 spare per 8-port panel, 6 usable. 17 readers therefore need a third 8-port panel or equivalent. Also 116A and 115B share ACP-2 IN-07 on SY-501; 116A should use the unassigned IN-09.
   - The work **agrees**
4. Openings: 104A shown card only, Table A needs card + PIN. 115A shown with a fail-safe electric strike, but it is a 45-minute door with HW set 05, fail-secure electrified mortise lock. 111B (pair) has 1 DPS, needs 1 per leaf. 115B reader is drawn on the 115 side on SY-101; it belongs on the 116 Dock side, as SY-501 and Table A state.
   - The work **agrees**
5. 109A maglock (SY-401 type C) has motion sensor and fire alarm release but no manual PUSH TO EXIT device that directly interrupts lock power for 30 s, 40 to 48 in AFF and within 60 in of the door (spec 2.4 D.3, NFPA 101).
   - The work **agrees**
6. SY-401 general errors: readers at 54 in AFF, must be 42 in centerline with 48 in maximum; reader wiring shown as Wiegand 22/6, must be OSDP v2 over RS-485 (repeats open item 01-01 and conflicts with SY-501 and SY-503). Motion detector M-3 in vault 112 is in the zone list but not on SY-101. Riser shows 9 interior cameras (C-05 to C-13); schedule has 10, so C-14 is missed.
   - The work **agrees**
7. Power: battery calculations omit the 1.25 factor. LPS-2: 2.85 A x 4 x 1.25 = 14.25 Ah against 12 Ah, fails (15.0 Ah with the correct 115A lock, 17.0 Ah if 113B is also added there). LPS-1 at 14.75 Ah passes on 18 Ah; ACPs at 11.5 pass on 12; ICP-1 at 15 passes on 18. Voltage drop used one-way length. Round trip: 100A = 3.66 V, 15.2%, and 116B = 2.54 V, 10.6%, both over 10%; all others pass (109B 7.3%). 14 AWG at 100A gives 6.0%; 16 AWG at 116B gives 6.7%.
   - The work **agrees**
8. Video: C-06 gives 62.7 ppf (2688 px over 42.9 ft), listed as Recognition/40, but Table C needs Identification/80, so HFOV must be about 86 degrees or less at 18 ft, or use an 8 MP camera. Storage was sized at 30 days for all (23.3 TB). Table C retention needs 38.9 TB for 14 cameras and 42.8 TB with C-15, over the 32 TB usable. First-round status: 01-04 and 01-05 can close; 01-01, 01-03 and 01-06 stay open.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
