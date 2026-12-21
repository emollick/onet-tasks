# Plan the build of a blanking die

[All jobs](../../../README.md) › [Production](../../README.md) › [Tool and Die Makers](../README.md) › everyday assignment for O\*NET task 8489

> **O\*NET task:** Study blueprints, sketches, models, or specifications to plan sequences of operations for fabricating tools, dies, or assemblies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Study an eight-sheet die drawing and write the shop's route sheets, steel cut list and day-by-day build schedule for making, assembling and trying out the die. |
|:---|:---|
| Employer (invented) | Pali Coast Metal Products, Inc., Honolulu, HI |
| To hand over | Excel route book: build schedule, cut list and route sheets |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **23 minutes**, so 96.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 23 minutes, 24 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mark Ward, Toolroom Supervisor <m.ward@palicoastmetal.com>  
> **To:** Elijah West, Tool and Die Maker <e.west@palicoastmetal.com>  
> **Date:** Monday, January 12, 2026, 9:42 AM  
> **Subject:** FW: T-418 pierce and blank die, TP-24 tie plate (Job 2614)
>
> Elijah,
>
> Please see Ms. Carter's request below. You will lead this build, with Jean Li and James Mason.
>
> Please prepare the complete route book for T-418 on Form TR-11 and return it to me as one Excel workbook by the end of the day tomorrow. I will release it to the floor Wednesday morning, January 14. It should contain:
>
> 1. The build schedule, by working day, from January 14 through tryout.
> 2. The steel cut list, taken from what is on our rack.
> 3. A route sheet for each detail we make or rework, and one for assembly and tryout.
>
> James and Jean will work directly from these sheets, so each one must stand on its own at the machine. Please follow TR-07 and work around the jobs already on the machine load sheet. Those bookings are firm. Overtime is not approved.
>
> The die drawing, part print, rack list, machine load, purchase order status, TR-07 and the blank form are attached.
>
> Respectfully,  
> Mark Ward
>
> ---------- Forwarded message ----------  
> **From:** Christine Carter, Director of Manufacturing <c.carter@palicoastmetal.com>  
> **To:** Mark Ward  
> **Cc:** Christopher Moretti, Sean Holmes, Jeanette Valdez  
> **Date:** Friday, January 9, 2026, 3:15 PM  
> **Subject:** T-418 pierce and blank die, TP-24 tie plate (Job 2614)
>
> Mark,
>
> The present TP-24 die, T-231, has no grinding life remaining. Mr. Moretti has released the drawing for its replacement, T-418, and the job is approved as number 2614.
>
> Mr. Holmes will give you Press 7 for tryout on Thursday, February 5. Production of TP-24 resumes on the new die the following Monday, February 9. Kindly have the toolroom plan the build to meet the tryout date.
>
> Thank you,  
> Christine Carter

Files that came with it ([all of them as text](inputs-as-text.md)):

- [T-418\_die\_drawing.pdf](inputs/T-418_die_drawing.pdf) · PDF, 58 KB
- [TP-24\_part\_print.pdf](inputs/TP-24_part_print.pdf) · PDF, 5 KB
- [TR-07\_toolroom\_planning\_standard.docx](inputs/TR-07_toolroom_planning_standard.docx) · Word document, 40 KB
- [form\_TR-11\_route\_book\_blank.xlsx](inputs/form_TR-11_route_book_blank.xlsx) · Excel workbook, 9 KB
- [machine\_load\_jan-feb\_2026.xlsx](inputs/machine_load_jan-feb_2026.xlsx) · Excel workbook, 7 KB
- [open\_po\_lines\_job\_2614.csv](inputs/open_po_lines_job_2614.csv) · CSV table, 1 KB
- [steel\_rack\_list\_2026-01-09.xlsx](inputs/steel_rack_list_2026-01-09.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T-418\_route\_book\_Job\_2614.xlsx](output/T-418_route_book_Job_2614.xlsx) · Excel workbook, 48 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mark,
>
> The T-418 route book is finished on Form TR-11 as one workbook. It has the build schedule, the steel cut list, and nine route sheets: Det 1 through 8, and Det 0 for assembly and tryout.
>
> **The build makes the February 5 tryout.** It comes to 106.4 hours. No firm booking is touched, and no one is planned over 6.5 hours in a day. "Released by" is left blank for you.
>
> **Dates that cannot slip**
> - **Tuesday, January 20, 2:00 pm:** the D2 load (Det 3 and 4) must be at the furnace. If it misses, the A2 load moves to January 29, and Det 8 comes back after we lose the wire EDM.
> - **Thursday, January 22, 2:00 pm:** the A2 load (Det 6 and 8) must be at the furnace.
> - **January 26 to 30:** this is our only time on W-1. We need 25.5 of its 40 hours. From February 2 it belongs to Job 2620.
> - **Purchased items:** the pilots (January 28) and the coil (February 3) are still open. The pilots are needed by February 2.
>
> **Two questions for Mr. Moretti**
> 1. Can he confirm the counterbore depth in Det 4 and Det 5? The drawing allows .127 to .130, but a .125 punch head must sit no more than .002 below the face. Only .127 meets both. I have the grinding held to .1270 to .1275, so work can start while we wait.
> 2. May we etch Det 4 and Det 8 instead of stamping them? Every surface on them is ground or cut away after hardening, so a stamp would be lost. The sheets call for etching.
>
> **Choices to know about**
> - **Steel:** D2-104 and A2-061 match the nominal thickness for Det 3 and Det 6, but they are too thin to clean up. I used D2-117 and A2-064.
> - **Bench trial:** this is on card only. The 18 gauge needs about 21 tons, and the bench press is 20.
> - **Hours:** setup and run times are my estimates, except W-1 and heat treat, which follow TR-07. I counted all W-1 cutting as Jean's time, so there is room to recover if it falls behind.
> - **After tryout:** M-3, G-1 and W-1 are booked through February 6. Any correction before production on February 9 has to be done on the other machines or the bench.
>
> I widened some columns and set the sheets to print on 11 x 17, one page each.
>
> Respectfully,  
> Elijah
>
> Files are in /work/output:
> - T-418_route_book_Job_2614.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 4 | 1 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Steel, sizes, machine bookings, furnace days and hours agree with the shop's files, and tryout is met. The slips are tiny: the man doing assembly will simply fetch his screws a day earlier.
- **Nothing** (the middle answer). The schedule respects every machine booking, delivery and furnace day, and the steel and sizes match the drawing. The remaining slips are small; the toolmaker would handle them at the bench without changing the result.
- **Nothing**. The schedule respects every booking and meets the tryout date, and the steel choices and machining sizes hold up. The remaining slips are small; the toolmaker would simply fetch his screws a day earlier.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On the assembly sheet, move the crib pickup of screws and dowels to a step dated 1/28 or earlier, leave only the pilots on 1/29, and adjust the schedule and daily hours.
- **10 minutes** (counts). On the assembly sheet, move the crib pickup into a step dated 1/28 or earlier, leave only the pilots on 1/29, and adjust the planned hours and schedule to match.
- **10 minutes**. On the assembly sheet, move collecting the crib screws and dowels to 1/28 or earlier, before step 30; leave only the pilots on 1/29, and adjust the schedule's steps and hours.

**Confirmed mistakes**

Mistakes that matter:

1. The assembly plan collects the setup screws and lower dowels from the crib on Thursday 1/29, but the two steps that use them are set for Wednesday 1/28. They should be collected by 1/28; only the pilots must wait until 1/29. *(reasoning or advice)*

Slips that would do no harm:

1. The blank punch and punch plate sheets allow head recesses up to .1275 deep, yet say a .125 head may sit no more than .002 below the surface. That limits depth to .127. The drawing has the same conflict, and it was not flagged. *(fact or figure)*
2. Assembly step 70 says the punches stand 1.8 inches above the punch plate, as a guide for choosing long drills. The two pilots, already fitted by then, stand 2.0 inches. *(fact or figure)*

The verdict: A thorough, usable build plan: steel choices, machining allowances, furnace loads, machine bookings and the tryout date all hold up. The one fault to fix before release is that some assembly hardware is collected a day after it is needed; two small dimension slips remain.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | It picks the right bars and fits both furnace loads and all wire cutting into the few open machine days, with exact sizes at every step. | It fits every furnace load, wire-cutting job and grinding step around the booked machines and still meets the February 5 tryout. | It picks the right steel for every part and fits heat treat, wire cutting and grinding around every firm booking to meet the tryout date. |
| What holds it back | The assembly sheet draws the setup screws and lower dowels from the crib a day after the steps that use them. | Setup screws and lower dowels are pulled from the crib a day after the assembly steps that need them. | The assembly sheet pulls setup screws and lower dowels from the crib a day after the steps that need them. |
| Why this grade | The schedule, steel choices and machine instructions hold up against the drawing, shop standard and machine bookings. The one real slip, crib parts listed a day late, is fixed by an earlier walk to the crib. | Steel choices, grinding allowances, furnace loads and machine dates all hold up, and each sheet can be worked from directly. The one real slip, a late crib pull, is fixed by walking to the crib a day earlier. | The schedule works, the steel choices are right, and each sheet gives the machinist positions, sizes and grinding stock. The one real mistake, a late crib pickup, costs a short walk, not a part or the date. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The plan meets the tryout date, respects booked machines and gives workable instructions for every part. The slips, two steps out of order and a half-thousandth on one depth, would be caught at the bench without harm.
- **Nothing** (the middle answer). The plan fits the booked machines, steel, drawing and tryout date. Its slips fall mostly in steps the planner does himself and would correct at the bench; the depth overrun is half a thousandth and already raised with engineering.
- **Nothing**. The schedule, steel choices and machining instructions are complete and meet the tryout date. The remaining slips are small: the toolmaker who wrote the assembly steps also does them, and would correct order and dates as he worked.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Rewrite assembly step 90 so the four temporary setup screws come out first, then the guides and stripper go on over the dowels, then the permanent screws go in. (4 minutes)
  - Split the crib pull from the January 29 pilot receipt, date it January 27 or early January 28, and update the assembly sheet, schedule and West's daily hours. (10 minutes)
  - Change the recess depth top limit from .1275 to .1270 on the blank punch and punch plate grinding steps, and correct the same range quoted in the message. (5 minutes)
  - Add the pierce punches to the message's open purchased items: due January 21, to be measured January 22, needed before the punch plate is ground January 23. (3 minutes)
- **23 minutes** (counts)
  - Rewrite assembly step 90 so the temporary setup screws come out first, then the stock guides and stripper go on, then the four permanent screws go in. (4 minutes)
  - Split the crib pull from receiving the pilots, date it January 28 or earlier, ahead of steps 30 and 40, and update the schedule and Elijah's daily hours. (10 minutes)
  - Change the top limit for the ground recess depth to .1270 on the blank punch and punch plate sheets, and correct the same range quoted in the message. (6 minutes)
  - Add the pierce punches to the message's open purchases: due January 21, and needed for measuring before the punch plate is ground on January 23. (3 minutes)
- **24 minutes**
  - Rewrite assembly step 90 so the temporary setup screws come out first, then the guides and stripper go on over the dowels, then the permanent screws go in. (4 minutes)
  - Move the crib pull to January 28 or earlier, ahead of steps 30 and 40, leaving the pilot check separate, and update the schedule's step entries and daily hours. (10 minutes)
  - Change the recess depth's top limit to .1270 in the grinding step on both the blank punch and punch plate sheets, and correct the same range in the message. (7 minutes)
  - Add the pierce punches to the message's open purchases: due January 21, and needed for measuring before the punch plate is ground on January 23. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Assembly step 90 puts the stock guides and stripper on before removing the temporary setup screws. The screw heads stand where the guides must sit and cannot pass their holes. The screws must come out first. *(does not work)*
2. The dowels and setup screws are drawn from the crib on January 29, but the two steps that use them are dated January 28. The crib pull must come on or before January 28. *(reasoning or advice)*
3. The sheets for the blank punch and punch plate let the head recess be ground .1270 to .1275 deep. At .1275 a .125 head sits .0025 low, over the drawing's .002 limit. The top limit should be .1270. *(fact or figure)*
4. The message lists only the pilots and the coil as purchased items still open. The pierce punches are also undelivered, due January 21, and are to be measured before the January 23 grinding. The supervisor should have been told. *(missing)*

Slips that would do no harm:

1. The message says the pilots are needed by February 2, but the route sheets measure and try them on January 29. The dates should match, though the trial fit could move to assembly without losing the tryout. *(fact or figure)*

The verdict: A thorough, well-figured plan: steel, sizes, furnace loads and machine bookings all hold, and it meets the February 5 tryout. Before release, fix an assembly step that cannot be done as written, a late hardware pull, a loose depth limit and an unmentioned open order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the right steel, fits every firm machine and furnace booking, and gives exact sizes to leave at each operation on every sheet. | It picks the right steel, books only open machines and furnace days, and gives machinists exact in-process sizes and coordinates at every step. | It fits furnace days, wire cutting, steel choice and grinding allowances into a workable plan that reaches the February 5 tryout without touching firm bookings. |
| What holds it back | The assembly sheet fits the guides and stripper before removing setup screws that block them, and hardware is drawn a day after it is needed. | The assembly sheet has a step out of order and draws dowels and setup screws a day after they are needed. | The assembly sheet has two sequence slips: setup screws come out too late, and dowels are pulled a day after they are needed. |
| Why this grade | The plan meets the tryout date, avoids the traps in the steel list and machine bookings, and gives workers usable sheets. Its sequence and date slips are real but quickly corrected at the bench, without scrapping parts. | The plan meets the tryout date without touching booked machines and avoids the steel and heat-treat traps. Its few mistakes, mostly in assembly order and dates, are quick to correct; most experienced planners would leave more. | The schedule, steel picks and machine sheets are complete, detailed and follow shop rules. The errors are real but few, would be caught at the bench, and take minutes to correct. Most experienced planners would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wire EDM hours recalculated from TR-07 sec. 5 for Det 3, 4, 5, 7 and 8: 8.4, 6.8, 4.4, 4.5 and 1.4 h, total 25.5 h. All agree.
- Hours by person and day re-added from the route sheets: Mason 33.2, Li 41.4, West 28.8, QA 3.0, total 106.4. All agree, and no day is over 6.5 h.
- Every scheduled operation checked against the machine load, the 1/19 holiday and Li's day off on 1/16: no booked machine is used.
- Furnace loads, grades, tempers, return dates and the 1.5 h per load charge checked against TR-07 sec. 4: correct.
- Cut list checked against the rack list for tag, actual size, reserved bars, cleanup and grinding allowance, saw length and drop: correct.
- Hole coordinates, shoe offsets, pilot hand, start holes and finish sizes checked against drawing sheets 3 to 8: correct.
- Shut height stack, punch entry, screw engagement, dowel stand-out, strip gap and the .855 gap worked out: correct.
- Order of the Det 0 operations checked against their planned dates: the crib pull comes a day after the parts are used.
- Counterbore depth limits checked against the .125 head and the flush to .002 below rule: the upper limit fails.
- All 11 sheets viewed as printed: readable, one page each on 11 x 17.

Inspector 2:

- Recalculated all W-1 times from TR-07 sec. 5 (perimeter x thickness, relief factor, thread-ups, setup): Det 3 8.4, Det 4 6.8, Det 5 4.4, Det 7 4.5, Det 8 1.4, total 25.5 h. All agree.
- Summed every op by person and by day: Mason 33.2, Li 41.4, West 28.8, QA 3.0, total 106.4 h. No one is over 6.5 h in a day. Agrees.
- Checked every machine and date against the load sheet, the 1/19 holiday, Li's day off and the F-1 Tue/Thu loads. No conflicts.
- Checked rack tags, actual sizes, grades, reservations, saw lengths, drops and cleanup stock for Det 3 to 8. All correct.
- Checked hole coordinates, sizes, tolerances, shoe offsets and pilot hand against drawing sheets 3 to 8. All match.
- Checked grind and mill allowances, zero offsets, counterbore depths before grinding and the .375 wire blank margin. They work, except the top of the final counterbore range.
- Checked heat treat grades, temperatures, return dates and the 1.5 h labor per load. Correct.
- Checked the assembly stack: 6.700 shut, 3.950 blocks, punch entry .100 and .050, .845 dowel stand-up, .855 gap, screw engagement. Correct.
- Walked through the Det 0 assembly sequence op by op. Op 90 cannot be done in the order written.
- Compared the message with the PO status file and the route sheets. The open-items statement leaves out the Det 9 punches, and the pilot need date does not match the sheets.
- Looked at the page images for the schedule, cut list, Det 3, Det 4 and Det 0. All readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nine route sheets: details 1 (lower shoe), 2 (upper shoe), 3 (die block), 4 (blank punch), 5 (punch plate), 6 (backing plate), 7 (stripper), 8 (stock guides, 2 pieces on one sheet), plus detail 0 for assembly and tryout. Details 9 to 15 are purchased or crib items and get none (drawing sheet 2, TR-07 section 1).
   - The work **agrees**
2. Cut list from the rack: det 3 from D2-117 (1.390 thick; D2-104 at 1.265 leaves only .0075 per side, and D2-109 is reserved); det 4 from D2-121 (2.765 thick; D2-112 at 2.515 is thinner than the 2.550 finish); det 6 from A2-064 (.327); det 8 from A2-071 (.250 ground flat stock, .015 per side); det 5 from PH-085 (.890); det 7 from PH-084 (.765). Saw lengths 6.75 for the plates and for each guide, about 3.0 for the punch blank (1.99 + 2 x .375 + .25). PH-084 is 9.00 long and yields only one plate. Dets 5 and 7 could exchange bars, or both come from PH-085.
   - The work **differs, and the work is right**: Punch height runs along the bar, so 2.80 saw length is correct and keeps .375 wire margin; Det 5/7 bar swap is allowed.
3. Sizes as milled before heat treat, at .012 to .015 per side: det 3 thickness 1.274 to 1.280, det 4 length 2.574 to 2.580, det 6 thickness .274 to .280, det 8 thickness .244 to .250. Prehardened plates before grinding, at .005 to .010 per side: det 5 .760 to .770, det 7 .635 to .645.
   - The work **agrees**
4. Order for hardened details 3, 4, 6 and 8: saw, mill square with allowance, drill, tap, counterbore and drill wire start holes while soft, harden and double temper, check hardness, grind, then wire EDM where required, CMM for 3 and 4, stone. Counterbore and tap depths in det 4 must be deepened by the top-face grinding allowance, so the .127 counterbore goes about .139 to .142 deep before heat treat. Det 6 has clearance holes only and does not go on the wire. Dets 5 and 7 are prehardened: no furnace, grind before finishing counterbore depths and before wire.
   - The work **agrees**
5. Two furnace loads, because one load holds one grade: D2 (dets 3 and 4) at 1850F with 950F double temper for 58-60 HRC, and A2 (dets 6 and 8) at 1750F with 1000F double temper for 54-56 HRC. The only usable open dates are Tue Jan 20 and Thu Jan 22 (Jan 15 and 27 are booked; Jan 29 returns Mon Feb 2, after the wire EDM window). Best plan is D2 on Jan 20, back Thu Jan 22, and A2 on Jan 22, back Mon Jan 26. The reverse order is possible but leaves little slack.
   - The work **agrees**
6. All wire EDM must run Mon Jan 26 to Fri Jan 30, since W-1 is booked to Job 2588 through Jan 23 and to Job 2620 from Feb 2. Hours by TR-07 section 5 (cut face / 6, half again for relief, 0.1 per thread-up, 1.0 setup): det 3 about 8.4, det 4 about 6.8, det 5 about 4.4, det 7 about 4.5, det 8 stacked about 1.4; total about 25.5 hours, inside the 40 available.
   - The work **agrees**
7. CNC work on M-3 is possible only Jan 15, 16, 20 to 23, 29, 30 and Feb 2. Dets 3 and 4 must be drilled and tapped on M-3 on Jan 15, 16 or the morning of Jan 20 to make the 2:00 pm load. Jan 19 is closed, J. Li is out Jan 16, and G-1 is booked through Jan 16. Pilots arrive Jan 28 and the tryout coil Feb 3, so final assembly falls about Jan 30 to Feb 4 and tryout on Press 7 is Thu Feb 5.
   - The work **agrees**
8. Assembly order: screw and dowel the lower die first, transferring and reaming the shoe dowel holes through det 3; fit pierce punches, pilots and blank punch in the punch plate; mount the upper with screws snug, align punches to die for even .0042 per side clearance, tighten and recheck, and only then transfer, ream and dowel the upper shoe. Check .100 blank and .050 pierce entry at 6.700 shut height, paper-cut test, then press tryout of 25 pieces with QA checking the first five and last five.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
