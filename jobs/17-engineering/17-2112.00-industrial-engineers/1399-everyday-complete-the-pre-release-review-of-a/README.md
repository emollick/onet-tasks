# Complete the pre-release review of a production schedule

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1399

> **O\*NET task:** Review production schedules, engineering specifications, orders, and related information to obtain knowledge of manufacturing methods, procedures, and activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 28 scheduled work orders for steel doors and frames against customer orders, engineering standards and routings, and say which can be released to the floor. |
|:---|:---|
| Employer (invented) | Etowah Hollow Metal Products, Inc., Atlanta, GA |
| To hand over | Completed pre-release review form (Excel workbook) |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 8) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, 10 minutes; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Rodriguez, Manufacturing Engineering Manager <nrodriguez@etowahhollowmetal.com>  
> **To:** Patrick Weaver, Industrial Engineer <pweaver@etowahhollowmetal.com>  
> **Cc:** Luz Nunez, Production Control  
> **Date:** Tuesday, February 10, 2026, 8:14 AM  
> **Subject:** Pre-release review, Cell 2 schedule C2-26-08/09
>
> Dear Mr. Weaver,
>
> Please complete the pre-release review of the Cell 2 schedule for the weeks of February 16 and February 23. Ms. Nunez issued the preliminary schedule last Wednesday, and the release meeting with her and Ms. Porter is on Thursday, February 12, at 1:00 PM. Travelers will be printed from your review that afternoon.
>
> I have attached the schedule, the order acknowledgments and change orders for the nine sales orders on it, ES-100 Revision H, the routing master extract, the open ECN packet, and a blank Form ME-014.
>
> Please check every work order against its order line, ES-100, the effective ECNs and the routing master, and record the following on the form:
>
> 1. **Review:** one row for each work order, with the required routing, corrected standard hours, date check and disposition. Where an entry must be corrected, please state the correct entry, so that Ms. Nunez can make the change without returning to the source documents.
> 2. **Open Items:** each matter that someone must act on before release, with the owner and the date by which it is needed. Please also confirm that every line on the nine orders has a work order.
> 3. **Load:** corrected hours by work center for each week against available hours.
>
> Please do not re-sequence the schedule. If a date does not work, state which date must change and to what, and Ms. Nunez will make the adjustment.
>
> Kindly return the completed form to me as an Excel workbook by noon on Wednesday, February 11. I will forward it to the meeting attendees as received, so it should be ready for them to use.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Nancy Rodriguez  
> Manufacturing Engineering Manager  
> Etowah Hollow Metal Products, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C2-26-08-09\_Production\_Schedule.xlsx](inputs/C2-26-08-09_Production_Schedule.xlsx) · Excel workbook, 11 KB
- [Cell2\_Routing\_Master\_2026-02-02.xlsx](inputs/Cell2_Routing_Master_2026-02-02.xlsx) · Excel workbook, 10 KB
- [ECN\_Packet\_Open\_2026-02.pdf](inputs/ECN_Packet_Open_2026-02.pdf) · PDF, 7 KB
- [ES-100\_RevH\_Construction\_and\_Routing.pdf](inputs/ES-100_RevH_Construction_and_Routing.pdf) · PDF, 7 KB
- [ME-014\_PreRelease\_Review\_Form.xlsx](inputs/ME-014_PreRelease_Review_Form.xlsx) · Excel workbook, 12 KB
- [Order\_Acknowledgments\_C2-26-08-09.pdf](inputs/Order_Acknowledgments_C2-26-08-09.pdf) · PDF, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ME-014\_C2-26-08-09\_PreRelease\_Review.xlsx](output/ME-014_C2-26-08-09_PreRelease_Review.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Rodriguez,
>
> The completed Form ME-014 is attached and ready to forward. Of the 28 work orders, 15 can be released as written, 11 need a correction first, and 2 are on hold. One order line has no work order.
>
> **On hold, customer decision needed (Ms. Greene)**
> - **71854, Midtown:** The 6 x 27 lite is 162 sq in. Our listing allows 100 sq in on a 90 minute door. An answer by February 18 keeps the scheduled start.
> - **71856, Coastal Empire:** A 9-0 polystyrene door will not fit the core press. Building it steel-stiffened needs the customer's written approval. An answer by February 20 keeps the scheduled start.
>
> **No work order**
> - **Order 26-0142, line 4:** Nine KD frames were never scheduled, and the order must ship complete. The other 28 of the 29 order lines are covered.
>
> **Dates to change (Ms. Nunez)**
> - **71871:** Start February 18 and ship February 27. The customer moved the required ship date up on February 6. This leaves no spare days.
> - **71873, 71874 and 71875:** Ship March 4 instead of March 3. 71873 is one day short of the minimum, and the order ships together.
>
> **Load**
> - **Week 8:** The core press is slightly over, at 34.5 hours against 34.0. If 71854 is released into that week, the press goes to 36.4 hours, and seam weld goes to 41.7 against 40.0. Ms. Porter needs to confirm the extra time, or Ms. Nunez will have to move work. I did not re-sequence anything.
> - **Week 9:** No work center is over.
>
> **Please note**
> - **Material stock:** I had no stock information. Open Item 13 asks Mr. Evans to confirm material, most urgently the galvannealed sheet for 71844, which starts February 17.
> - **Routing master:** ECN-26-02 and ECN-26-04 are not loaded yet. Thursday's travelers should use the corrected hours on the Review sheet, not the hours in the system.
> - **71844 top caps:** The order calls for flush welded top caps. We have no operation or standard for this, so its hours do not include them.
> - **Form:** I added an Hours Detail sheet showing how each figure was calculated, and set the Review sheet to print on 11 x 17. The form is dated February 11.
>
> Sincerely,
>
> Patrick Weaver
>
> Attachment: `output/ME-014_C2-26-08-09_PreRelease_Review.xlsx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every job was checked correctly, with exact corrections, owners and dates. The welded top caps are missing from the action list, but the job's remarks flag them and say to copy them to the shop paperwork.
- **Nothing** (the middle answer). The corrections, dates, hours and loads I checked agree with the source documents, and each correction is spelled out. The welded top caps appear only in a remark, but it tells the scheduler to put them on the shop paperwork.
- **10 minutes**. The corrections, dates, holds and hours agree with the source documents and can be used. One customer requirement, welded top caps, sits only in a remark, so nobody is assigned to settle it before production starts February 17.
  - Add the welded top caps on work order 71844 to the Open Items list, naming who decides how they are made and timed, and by when. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Add an Open Items entry asking Manufacturing Engineering to set the top-cap welding step and labor time for 71844 by the February 12 meeting, and reference it in the review remark.
- **15 minutes** (counts). Add an Open Items entry asking Manufacturing Engineering to set the top-cap welding step and labor time by February 12, and point the order's remark and workload notes to it.
- **15 minutes**. Add an Open Items entry giving Manufacturing Engineering until February 12 to set the top-cap welding step and labor time for 71844, then point the review remark and load note to it.

**Confirmed mistakes**

Mistakes that matter:

1. Work order 71844 needs welded top caps, but no shop operation or labor time exists for them. The review says so only in a remark. It should be on the Open Items list with an owner and a due date, as the request asked. *(missing)*

The verdict: A dependable review: all 28 work orders are checked, and the hours, dates, holds and weekly load match the source documents. Its one gap is the welded top caps on one door order, noted in a remark but assigned to nobody.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches every planted conflict across orders, standards, engineering changes and dates, and states the exact corrected entry for each work order. | It catches every planted conflict across orders, standards and change notices, and states the exact correct entry, hours and dates for each work order. | It catches the schedule errors, both holds and the missing work order, and states each correct entry so Production Control can make the change directly. |
| What holds it back | The welded top caps on 71844 have no operation or hours, yet this sits in a remark instead of an owned, dated open item. | The welded top caps on 71844 have no shop operation or labor time, yet this sits in a remark with no owner or due date. | The welded top caps on 71844 have no shop operation or hours, yet this sits in a remark with no owner or due date. |
| Why this grade | Both holds, the missing work order, the date changes and the corrected hours are right, and the overloaded press is flagged with workable fixes. The one real gap is noted in a remark but not assigned to anyone. | All 28 work orders are checked correctly, the missing one is found, both holds are right, and the overloaded press is flagged with workable options. One minor matter lacks an owner; most professionals would miss more. | Hours, dates, holds and weekly loads check out against the source files, and the corrections are ready to enter. One real gap, the unassigned top-cap welding, is at least flagged. Most professionals would miss more than this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Corrections, hours, dates, holds and the missing work order agree with the source documents. The welded top caps lack an assigned owner, but the review row and cover message both flag them, so the meeting can settle that.
- **Nothing** (the middle answer). Corrections, holds, dates, hours and the missing work order agree with the source documents. The welded top caps lack an assigned owner, but the review row and message both flag them, so the meeting can settle it.
- **10 minutes**. The corrections, dates, holds and hours agree with the source documents and are ready to act on. One known gap, a welding step with no shop instructions on a job starting February 17, is missing from the action list.
  - Add the welded top caps on work order 71844 to Open Items, naming who decides how they are made and the hours, due by Thursday's meeting. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add an Open Items entry asking Product Engineering to set the top-cap weld operation and hours by February 12, and point to it from 71844's review row, load note and cover message.
- **15 minutes** (counts). Add an Open Items entry for 71844's welded top caps, naming who must set the operation and hours by February 12, and point the Review remark, Load note and message to it.
- **20 minutes**. Add an Open Items entry for 71844's welded top caps, naming who sets the operation and hours and a date before February 17, then reference it in the Review, Load and message.

### Confirmed mistakes

Mistakes that matter:

1. The review notices that work order 71844 needs welded top caps, with no shop operation or labor hours set up for them. It never lists this on Open Items, so nobody is assigned to settle it before the February 17 start. *(missing)*

The verdict: The review is accurate and ready to use: holds, corrections, hours, dates, the missing work order and the press overload all check out. One gap: the welded top caps on 71844 are noted, but nobody is assigned to resolve them before release.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It catches the planted conflicts across orders, standards and change notices, and states the exact corrected entry, owner and date for each. | It catches every planted conflict across orders, standards and change notices, and states exact corrected entries with traceable hours by work center. | It catches every planted conflict across 28 work orders and states the exact corrected entry, with hours and loads that recalculate correctly. |
| What holds it back | The welded top caps on 71844 have no operation or hours, yet no open item assigns anyone to settle it before February 17. | Welded top caps on 71844 are noted as having no operation or hours, yet no open item assigns anyone to settle it before February 17. | Work order 71844's welded top caps have no operation or hours, yet no open item assigns anyone to settle it before the February 17 start. |
| Why this grade | Every order, date, hour figure and load I checked against the sources held up, including the missing work order and both holds. The top-cap gap is disclosed in the message and remarks, but nobody is assigned to it. | Holds, missing work order, date changes, corrected hours and the press overload all check out against the source files. The top-cap question lacks an owner, but the cover message and review row both disclose it. | Every hour, date and load figure I recalculated was right, both holds and the missing work order were caught, and fixes are ready to enter. The unassigned top-cap question is a real gap, but it is openly disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed hours for all 28 work orders from the routing master, add-on ops and ECN-26-02/04: every corrected figure on the Review sheet agrees to 0.1 hr
- Counted working days and minimum days for all 28, including the ECN cure day and the HS day: all match. Only 71871 and 71873 fail, as reported
- Compared all 29 order lines and both change orders with the schedule: quantity, material, routing and add-on corrections are right. 26-0142 line 4 is the only line with no work order
- Checked ES-100 limits for lites, labels, door size and prime line opening: the holds on 71854 and 71856 and the HS op on 71869 are right. 71852, 71857, 71861 and 71870 correctly pass
- Rebuilt the Load sheet: all work centers, held columns and totals agree (Week 8 324.57, Week 9 165.61, WC 50 at 34.5 against 34.0)
- Checked the Open Items arithmetic (latest starts, 13.5 hr for 16S-S, 5.0 hr for the missing line, adhesive door counts, overload with 71854): all correct
- Checked the message's counts and figures (15 / 11 / 2, 36.4 and 41.7 hr): they agree with the workbook
- Compared the form with the blank template: no template text was changed. Formulas trace correctly and the page images are readable
- Checked that each matter needing action has an Open Items entry: the welded top caps on 71844 do not

Inspector 2:

- Recomputed required hours for all 28 work orders from the routing master, add-on ops, ECN-26-02 and ECN-26-04: every corrected figure matches to 0.1 hour.
- Counted working days against minimum days, including the ECN-26-02 and HS extra days: all match. 71873 is short at 7 against 8, and 71871 needs a 02/18 start to ship 02/27.
- Checked quantity, material, label, lite and code against the latest order revisions: all the planted differences I found were caught (71844 A60/GV, 71846 and 71847 at qty 60, 71871 and 71872 ship date).
- Checked ES-100 limits: 71854 lite (162 against 100 sq in), 71856 height over the core press limit, 71869 over the prime line opening, 71862 on withdrawn R-D15 and 71860 missing LT are all correctly handled.
- Checked order lines against work orders: 29 lines, 28 covered, 26-0142 line 4 missing. The suggested new work order (5.0 hrs, start by 02/27) is right.
- Rebuilt the load by work center and week: all cells and totals match, including WC 50 at 34.5 against 34.0 in Week 8 and the what-if with 71854 (36.4 and 41.7).
- Checked the conditional figures: 16S-S at 13.5 hrs, latest starts of 02/25 and 02/26, and adhesive door counts of 49, 24 and 8 are all correct.
- Compared the message with the workbook: the 15 / 11 / 2 disposition counts, dates, load and 11 x 17 page setup all agree.
- Viewed the rendered Review, Open Items, Load and Hours Detail pages: no cut-off or overlapping content that loses meaning.
- Looked for an Open Items entry for every unresolved matter raised in the remarks and message: the 71844 top caps have none.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions of the 28 work orders: 17 Release, 9 Release with correction (71844, 71846, 71847, 71858, 71860, 71862, 71869, 71871, 71873), 2 Hold (71854, 71856).
   - The work **differs, and the work is right**: 71874 and 71875 need ship dates changed to 03/04; the form makes a date change a correction. So 15/11/2.
2. Hold 71854 (26-0127 line 3): 90-minute doors ordered with a 6 x 27 lite = 162 sq in, over the 100 sq in limit in ES-100 section 4. Hold 71856 (26-0130 line 1): 4-0 x 9-0 polystyrene doors exceed the 8-0 core press limit; ES-100 2.1 needs steel-stiffened construction with the customer's written approval. As-ordered hours are 16.9 and 11.9.
   - The work **agrees**
3. Order and routing corrections: 71846 and 71847 quantity 48 to 60 per change order 1 (hours 52.8 and 28.1, the latter 28.05 before rounding); 71844 material CRS to A60, add GV (25.0 hr, 24.95 before rounding); 71860 add LT for the 12 x 12 lite (32.1 hr); 71862 R-D15 withdrawn, use R-D20 (33.0 hr); 71869 100 x 100 in. welded frames exceed the 84 in. prime line opening, add HS in place of WC 80 (13.8 hr).
   - The work **agrees**
4. ECN effects on hours: ECN-26-02 (WC 50 run 0.15 to 0.20, plus one day) applies to all polystyrene doors: 71844, 71854, 71856, 71858 (17.6 hr, 17.55 before rounding), 71862, 71871 (23.8 hr), 71873 (22.9 hr). ECN-26-04 (WC 40 run 0.12 to 0.16) applies to the 4-0 wide doors starting 02/23: 71856 and 71860. ECN-26-03 changes no standard.
   - The work **agrees**
5. Dates: 71871 ships 03/03 but change order 1 to 26-0139 requires 02/27; it needs 8 working days, so start no later than 02/18 (now 02/19) and ship 02/27. 71873 has 7 working days (02/23 to 03/03) but needs 8, so ship 03/04, or start 02/20; 03/04 still meets the required 03/06, and the rest of the ship-complete order moves with it.
   - The work **agrees**
6. 26-0142 line 4 (9 KD frames, 3070, 16 ga) has no work order. It needs one on R-F10, about 5.0 hr and 4 working days, to ship complete with 71873-71875.
   - The work **agrees**
7. Corrected load excluding held work: week 8 = 324.6 hr of 414 available, week 9 = 165.6 of 414. Held hours are 16.9 in week 8 and 11.9 in week 9. WC 50 in week 8 is the only work center over capacity, 34.5 of 34.0 hr (101%).
   - The work **agrees**
8. If 71854 is cleared as a week 8 order at its as-ordered hours, week 8 WC 50 rises to 36.4 of 34 hr (107%) and WC 65 to 41.7 of 40 hr (104%).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
