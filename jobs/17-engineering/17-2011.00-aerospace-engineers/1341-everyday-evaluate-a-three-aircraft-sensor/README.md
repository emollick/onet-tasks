# Evaluate a three-aircraft sensor installation request

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineers](../README.md) › everyday assignment for O\*NET task 1341

> **O\*NET task:** Analyze project requests, proposals, or engineering data to determine feasibility, productibility, cost, or production time of aerospace or aeronautical products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out whether three Cessna Caravans can be fitted with a lidar and camera system, what it would cost, and when each would be finished. |
|:---|:---|
| Employer (invented) | Nokomis Aeromod, Inc. (aircraft modification shop, about 180 people), Minneapolis, MN |
| To hand over | Completed evaluation form (Word) and backup workbook (Excel) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Kyle White, Project Engineering  
> **From:** Bryan Vasquez, Engineering Manager  
> **Date:** Wednesday, August 19, 2026  
> **Re:** PR-2026-047, Prairie Meridian's three Caravans
>
> Kyle,
>
> Theresa came back from Fargo with a nice one. Prairie Meridian wants a lidar and camera setup in all three of their 208Bs, flying by the end of March. Their letter has the details. It goes to bid review on Tuesday the 25th, and I'd like you to work it up before then.
>
> Same drill as always: can we do it, can we build it with what we have, what does it cost, and when does each airplane go home? Please send me two things:
>
> 1. **Form E-102, filled in (.docx).** This is what the four of us will have in front of us on Tuesday. Theresa will write her answer to Anna Howell from it, so put any changes we need from them in plain words.
> 2. **The backup workbook (.xlsx).** Hatch fit, weight and balance for each airplane, electrical loads, hours and price, and the week-by-week schedule. Leave the formulas live so Judith can check the estimate and Mark can move the dates around.
>
> They mention a 24 x 30 belly opening. Whichever way you go on the hatch, put the other way in the workbook too, just price and date. Anna's bound to ask, and I'd rather have the number handy.
>
> Everything you need should be in the folder. ED-112 has the house rules, the weighing records are the latest ones, and Mark updated the shop load on Monday. Run the airplanes in the order they come free.
>
> No need to polish it. Right numbers and a clear call are plenty.
>
> Thanks,  
> Bryan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [208-53-100\_belly\_hatch\_revC.pdf](inputs/208-53-100_belly_hatch_revC.pdf) · PDF, 44 KB
- [208B\_electrical\_loads.xlsx](inputs/208B_electrical_loads.xlsx) · Excel workbook, 12 KB
- [208B\_weighing\_records\_and\_limits.pdf](inputs/208B_weighing_records_and_limits.pdf) · PDF, 8 KB
- [E-102\_project\_request\_evaluation\_form.docx](inputs/E-102_project_request_evaluation_form.docx) · Word document, 38 KB
- [ED-112\_evaluation\_rules\_revD.docx](inputs/ED-112_evaluation_rules_revD.docx) · Word document, 39 KB
- [Estimating\_data\_2026.xlsx](inputs/Estimating_data_2026.xlsx) · Excel workbook, 12 KB
- [PMG\_mod\_request\_2026-08-12.pdf](inputs/PMG_mod_request_2026-08-12.pdf) · PDF, 69 KB
- [PR-2026-047\_equipment\_list.xlsx](inputs/PR-2026-047_equipment_list.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [E-102\_PR-2026-047.docx](output/E-102_PR-2026-047.docx) · Word document, 41 KB
- [PR-2026-047\_backup\_workbook.xlsx](output/PR-2026-047_backup_workbook.xlsx) · Excel workbook, 77 KB

E-102\_PR-2026-047.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="E-102_PR-2026-047.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="E-102_PR-2026-047.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Bryan,
>
> Form E-102 and the backup workbook for PR-2026-047 are ready for Tuesday. **My call is to bid, with changes.** We can do all three with the hatch we already have approved. The estimate is \$456,000, and the last airplane goes home March 19, one week ahead of their need date.
>
> | Airplane | Into bay | Goes home | Margin |
> |---|---|---|---|
> | N417PM | Dec 14 | Jan 22 | 9 weeks |
> | N528PM | Jan 25 | Feb 19 | 5 weeks |
> | N663PM | Feb 22 | Mar 19 | 1 week |
>
> **What we need from Prairie Meridian**
> 1. **Rack and operator aft (Layout 2) in all three.** Their preferred forward layout is too nose-heavy at takeoff. N663PM is past the forward limit with either crew, and N528PM is past it with an observer.
> 2. **N663PM sheds the mission equipment in icing,** except the GNSS/IMU receiver. With everything on it draws 189 A against our 160 A limit.
> 3. **N663PM with an observer fuels for the mission, not to full tanks.** Even in Layout 2 it clears our 0.50 in. CG margin by only 0.20 in., and full tanks put it out of limits.
>
> **What to watch**
> - **Budget:** The estimate is \$19,000 under their \$475,000, but the quoted range is \$410,000 to \$547,000. Theresa shouldn't treat \$475,000 as a ceiling.
> - **Schedule:** A late purchase order (they said September 11), job 26-015 running past December 11, or no third mechanic on January 4 would each use up the spare week.
>
> **If Anna asks about the 24 x 30 opening:** about \$619,000, and no airplane home before July 16, 2027, because it waits on an STC amendment.
>
> **My assumptions**
> - **Inspection hours:** I left the 8 percent inspection out of the Bay 3 hours, since the rules don't place it. Counting it there moves no dates.
> - **24 x 30 price:** I dropped the hatch review line (E20). Keeping it adds about \$5,000 and one week.
> - **Form date:** I used your memo date, August 19. Initials are blank.
>
> Judith can check the estimate on the Estimate tab. Mark can move dates with the blue cells on the Schedule and Inputs tabs.
>
> Files are in output/:
> - E-102_PR-2026-047.docx
> - PR-2026-047_backup_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The fit, balance, electrical, price and dates follow the house rules, and the call is clear. The one fault slightly overstates the schedule risk; it errs on the safe side and changes no decision or promised date.
- **Nothing** (counts). The fit, balance, electrical, price and date figures follow the house rules and the source files, and the recommendation is clear. The one wrong sentence overstates the schedule risk slightly, and the workbook shows the correct dates.
- **Nothing**. The recommendation, price, dates and customer changes are right and follow house rules. The delay warning is slightly too cautious, but the workbook shows the true slack, and nobody would decide differently because of it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The form says any slip beyond the spare week makes the last airplane late. The workbook shows the purchase order or the Bay 3 opening can slip two weeks and the airplane still gets home on March 26, because one of those weeks is the holiday shutdown. *(reasoning or advice)*

The verdict: The form makes a clear, well-supported call to bid with changes, and its fit, balance, electrical, price and schedule figures all check out against a working workbook. Its one flaw is a slightly overcautious sentence about how much delay the schedule can absorb.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the nose-heavy layout and icing overload, then turns both into plain changes the customer can accept, backed by live, correct calculations. | It gets every controlling number right and turns them into three plain changes Sales can pass straight to the customer. | It gets hatch, balance, electrical, price and dates right, then turns them into three plain changes the customer must accept. |
| What holds it back | The form overstates schedule risk: its own workbook shows a purchase order or bay opening two weeks late still meets the need date. | It overstates how fragile the schedule is, since some slips could run two weeks and still meet the need date. | The form slightly overstates schedule fragility; its own workbook shows the order or bay can slip two weeks without missing the date. |
| Why this grade | Every key answer holds up: hatch fit, balance, electrical load, price and dates. It also warns about full fuel tanks and tests schedule slips, which many engineers would skip. The only slip found is harmless and errs on the cautious side. | The balance, electrical, price and date answers are sound and follow house rules. It also catches fuel and field-kit limits many engineers would miss. The only slip is a slightly overcautious schedule warning. | The call is clear and the numbers follow the house rules. It also catches fuel and crew limits on the tightest airplane that many would miss. The live workbook tests late starts, and the one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The fit, balance, electrical, price and date figures agree with the source files and house rules, and the call is clear. The one loose workbook note concerns an option nobody is proposing, and the sheet's own check would catch it.
- **Nothing** (counts). The balance, power, price and date figures match the source files, the call is clear, and the alternative hatch is priced. The one flawed workbook note concerns optional extra equipment and changes nothing in the bid.
- **Nothing**. Price, dates, balance and electrical results match the source files and house rules, and the call is clear. The loose note on spare power is labelled for cruise, and the sheet's own climb check would catch any misuse.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A workbook note says up to 31.7 amps of extra equipment can stay on in icing aboard N663PM. That holds only in cruise; climbing in icing leaves 18.4 amps. The sheet's own climb check would show NO, and the recommended setup is unaffected. *(fact or figure)*

The verdict: The work makes a clear, correct call to bid with changes, and its fit, balance, electrical, price and schedule figures all hold up. The only fault is a side note in the workbook that overstates spare electrical power in icing.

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
| What it does best | Every controlling number is right, and it spots that the tightest airplane needs fuel, baggage and crew-weight limits even in the recommended layout. | It gets every controlling number right and turns them into a clear bid-with-changes call the customer can understand. | Gets every controlling number right and turns it into a clear bid-with-changes call, including the tight fuel and loading limits on N663PM. |
| What holds it back | A workbook note overstates how much equipment could stay on in icing, because it ignores the heavier climb load. | A workbook note overstates spare electrical capacity in icing, because it holds only in cruise and not in climb. | A side note in the workbook overstates how much equipment can stay on when climbing in icing. |
| Why this grade | The cost and bay hours matched my own recalculation, and the dates follow the house rules. The bid call is clear, customer changes are in plain words, and the alternative hatch is priced and dated. The one slip is harmless. | Hatch fit, balance, power, price and dates all follow the house rules correctly. It also catches the full-tanks limit, tests what would use up the spare week, and prices the other hatch. The one slip is harmless. | The hatch, balance, electrical, price and schedule answers hold up against the source files. It also tests what would use up the one spare week and prices the alternative opening. The only slip is harmless. |

<details>
<summary>1 report that did not hold when checked</summary>

- The form says any one of a late purchase order, Bay 3 opening late or no third mechanic uses up the spare week, and 'Anything beyond that and the last airplane is late.' This is overstated. A purchase order two weeks late, or Bay 3 held two weeks, still gets the last airplane home on the need date.
  - Dropped: A two-week-late order gives March 26, zero margin: the spare week is used up, as stated. Going beyond that, at three weeks, is late.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Hatch fit recalculated from both drawings (8.00 in. window height, half angle plus 3 deg): least clearance is 1.053 in. at the camera's aft edge, 1.95 in. across. Matches; the 153.5 lb on the 190 lb adapter also checks.
- Weight and balance, all 24 cases checked against the weighing records, fuel table and forward limit line: Layout 1 N663PM -3.16 and -0.21 in., N528PM -0.73 in.; Layout 2 worst case +0.70 in. All match.
- Full-tanks, no-field-kit and ballast side cases for N663PM: -0.71 in., +0.27 in., and ballast does not work. All hold.
- Electrical loads re-added for each airplane and phase, inverter at 10.08 A: mission total 61.1 A, worst normal case 155.2 A, icing 189.4 A and 129.7 A. Match.
- Realization factors reworked from closed Sensor/hatch jobs only: 1.14, 1.10, 1.08, 1.06, 1.13, 1.05. Match.
- Estimate rebuilt (task selection, 11 LRUs, 2 antennas, 85 percent curve, inspection, markup, contingency): \$456,000, 2,664 h, range \$410,000 to \$547,000. Matches.
- Schedule laid week by week by hand: release Nov 20, kit Dec 11, airplanes home Jan 22, Feb 19 and Mar 19. Matches.
- 24 x 30 alternative: 1,107.5 engineering hours, release Jan 15, FAA issue July 16, 2027, \$619,000. Matches; keeping E20 adds about \$5,000 and one week, as stated.
- Copied input tables in the workbook compared cell by cell with inputs/: no differences except the inverter current, which had to be worked out.
- Workbook recalculated in LibreOffice with 14 changes (late PO, holds, closed weeks, no third mechanic, late bay, late sensor set and others): dates moved correctly, checks fired, no formula errors.
- Form E-102 page images: all sections filled in, readable, and consistent with the workbook and message apart from the Section 7 wording listed below.

Inspector 2:

- Hatch fit: recomputed from both drawings. Tightest edge is the camera, aft, at 1.05 in. clear against 0.50 in. needed; mount load is 153.5 lb against 190 lb. Matches.
- Weight and balance: rebuilt independently for 3 airplanes, 2 layouts, 2 crews, takeoff and landing. Pod and seats removed from N528PM, fuel table interpolated. All margins match, including -3.16, -0.73, -0.21 and +0.70 in.
- N663PM side limits: full tanks with an observer gives -0.71 in.; takeoff fuel that just holds 0.50 in. is about 2,018 lb (306.5 gal on the ramp); ballast cannot rescue Layout 1. All match.
- Electrical: every base-load column re-summed and inverter input worked as 10.08 A. Mission 61.1 A, N528PM takeoff 155.2 A, N663PM icing 189.4 A, or 129.7 A after load shed. Matches.
- Realization factors: closed Sensor/hatch jobs only give 1.14, 1.10, 1.08, 1.06, 1.13 and 1.05. Matches, and open job 26-015 is correctly left out.
- Price: recomputed as \$455,966, range \$410,000 to \$547,000. Hours, labor, material and ROM for each airplane all match the form.
- Schedule: independent week-by-week model gives release Nov 20, kit Dec 11, and airplanes home Jan 22, Feb 19 and Mar 19. Matches.
- 24 x 30 alternative: recomputed as \$619,344 with FAA issue July 16, 2027. Keeping E20 gives \$624,169 and July 23. Matches the disclosed difference.
- Slip cases: late PO, Bay 3 late, no third mechanic, and inspection counted in the bay all match the What-if tab and the message.
- Live formulas: changed PO date, capacity, holds, kit weeks, crew weight and contingency, then recalculated in LibreOffice. Dates and totals moved correctly with no error cells.
- Form E-102: all sections are filled, names and dates match the letter and memo, initials are left blank, and the recommendation box is ticked. Page images are readable.
- Message: every figure checked against the form and workbook. All are consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hatch fit: the existing 208-53-100 STC hatch (19.00 x 26.00 clear) works, so the 24 x 30 opening is not needed. Windows sit 5.25 + 2.75 = 8.00 in. above the outer skin. With half angle + 3 deg, lidar needs 7.55 in. each side of center across (9.50 available, 1.95 clear); the worst edge is the camera aft at 11.95 in. (13.00 available, 1.05 clear). Lidar forward edge is 11.06 in. All beat the 0.50 in. rule.
   - The work **agrees**
2. Fuel: takeoff 1,990 lb (climb 105, transit 490, line 1,163, reserve 233); ramp 2,025 lb, within 2,224 usable. Kit is 449 lb in either layout. Takeoff weights: N417PM 7,773 / 7,973 lb (without / with observer), N528PM 7,777 / 7,977, N663PM 8,146 / 8,346, all under 8,750. N528PM empty weight must have pod and four seats removed: 4,878 lb at 187.75 in.
   - The work **agrees**
3. CG at takeoff, Layout 1 (preferred, forward), margin to forward limit without / with observer: N417PM +3.4 / +0.8 in.; N528PM +1.8 / -0.7; N663PM -0.2 / -3.2. Layout 1 fails on two of three aircraft. Layout 2 (aft): N417PM +7.6 / +4.8; N528PM +6.0 / +3.3; N663PM +3.7 / +0.7. Layout 2 passes everywhere (aft margin at least 4.7 in., landing cases fine), so use Layout 2 in all three.
   - The work **agrees**
4. Electrical: mission load 61.1 A continuous (51.0 A DC items plus inverter 240/0.85/28 = 10.1 A). Limit 160 A (80% of 200). Worst usable phase totals: N417PM 145.8 A, N528PM 155.2 A (takeoff and climb, night), N663PM 148.2 A (taxi). N663PM in icing is 189.4 A, over the limit, so mission equipment must be switched off in icing; customer does not survey in icing.
   - The work **agrees**
5. Cost: realization factors ENG 1.14, CERT 1.10, SHEET 1.08, FAB 1.06, AVI 1.13, MECH 1.05 (closed Sensor/hatch jobs only). ROM with 10% contingency: one-time \$116k, N417PM \$124k, N528PM \$112k, N663PM \$104k, total about \$456k. About 2,664 hours. Range about \$410k to \$547k. Point estimate is \$19k under the \$475k budget, but the top of the range is over it.
   - The work **agrees**
6. Schedule with the STC hatch: engineering 647 h, released Nov 20, 2026; first kit Dec 11. N417PM in Dec 14, bay work done Jan 15, home Jan 22, 2027; N528PM in Jan 25, done Feb 12, home Feb 19; N663PM in Feb 22, done Mar 12, home Mar 19. One week of margin to March 26. Sensor set dates and aircraft availability do not drive it.
   - The work **agrees**
7. The other way (24 x 30 opening): about \$619k total (one-time about \$230k), engineering about 1,107 h to Jan 15, 2027, plus 26 weeks for the STC amendment, so no aircraft returns to service before about July 16, 2027. Misses both the budget and the March 26 date.
   - The work **agrees**
8. Recommendation: bid with changes. Conditions: existing hatch, Layout 2 in all three, pod off, mission master off in icing on N663PM, purchase order by Sept 11, sensor sets on the dates given. Everything outside the hatch goes by DER data (8110-3) and Form 337.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
