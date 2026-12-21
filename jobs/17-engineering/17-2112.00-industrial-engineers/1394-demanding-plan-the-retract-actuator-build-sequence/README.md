# Plan the retract actuator build sequence

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › demanding assignment for O\*NET task 1394

> **O\*NET task:** Plan and establish sequence of operations to fabricate and assemble parts or products and to promote efficient utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the operation sequence, in-process sizes, machines, lot sizes and monthly load to make, assemble and test an aircraft landing gear actuator. |
|:---|:---|
| Employer (invented) | Owyhee Aerosystems, Inc., Landing Systems, Boise, ID |
| To hand over | Excel workbook (three routers, assembly and test sequence, work center load) and a Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **35 minutes**, so 98.2% of a person's time is saved (three judges: 20 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Nancy Cunningham, Manufacturing Engineering Manager, Owyhee Aerosystems (Boise Landing Systems)**
> *Tuesday, September 15, 2026*
>
> **8:06 AM** Morning! So the 71-4400 retract actuator is yours, if you haven't already guessed from the folder that just landed on you 🙂
>
> **8:07 AM** What I need is the process plan. Routers for the three parts we make (rod, cylinder, pin) and then the assembly and test sequence, start to finish, raw bar to boxed actuator.
>
> **8:09 AM** Drawings, BOM, work centers, labor standards and our planning manual are all in there. Also the kickoff notes, and Kevin's email about staffing. Oh and Randy's old 3310 router since he keeps bringing it up. Use whatever helps from it.
>
> **8:10 AM** Please put in-process dimensions on the routers wherever the machinist would otherwise have to work them out.
>
> **8:14 AM** sorry, phone. Where was I
>
> **8:15 AM** Load! It has to run at 36 a month on the machines and the shifts we will actually have next spring. So pick the work centers and the lot sizes, and show me the monthly load by work center.
>
> **8:17 AM** One Excel workbook for all of that: a tab per router, one for assembly, one for load. The blank MFG-114 form is in the folder, stretch it if you need more columns or rows.
>
> **8:18 AM** Then a memo to me in Word, two pages max. Tell me the calls you made and why, what you did with everybody's ideas from the kickoff, and anything you need from someone before we release. Regina will read it too and she's going to want to know about her lots of 6.
>
> **8:21 AM** It goes to process planning board Monday the 21st, so I'd like it Friday so I can read it over the weekend. Alejandra and Randy are both on the board and they do read the routers line by line, fair warning
>
> **8:22 AM** You don't need to do cost or a floor layout, and no need for setup sheets or NC programs. Just the sequence and the plan behind it.
>
> **8:23 AM** Thank you!! Coffee's on me

Files that came with it ([all of them as text](inputs-as-text.md)):

- [71-4400\_drawings\_revB.pdf](inputs/71-4400_drawings_revB.pdf) · PDF, 25 KB
- [71-4400\_kickoff\_notes\_2026-09-09.docx](inputs/71-4400_kickoff_notes_2026-09-09.docx) · Word document, 37 KB
- [BOM\_71-4400-1\_revB.xlsx](inputs/BOM_71-4400-1_revB.xlsx) · Excel workbook, 7 KB
- [MFG-114\_router\_form\_blank.xlsx](inputs/MFG-114_router_form_blank.xlsx) · Excel workbook, 9 KB
- [MPM-210\_process\_planning\_manual\_revM.pdf](inputs/MPM-210_process_planning_manual_revM.pdf) · PDF, 9 KB
- [RE\_finishing\_staffing\_spring.eml](inputs/RE_finishing_staffing_spring.eml) · email, 2 KB
- [labor\_standards\_2026Q3.csv](inputs/labor_standards_2026Q3.csv) · CSV table, 7 KB
- [router\_71-3310-1\_revF.xlsx](inputs/router_71-3310-1_revF.xlsx) · Excel workbook, 7 KB
- [work\_centers\_Q2-2027.xlsx](inputs/work_centers_Q2-2027.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [71-4400\_process\_plan.xlsx](output/71-4400_process_plan.xlsx) · Excel workbook, 55 KB
- [71-4400\_process\_plan\_memo.docx](output/71-4400_process_plan_memo.docx) · Word document, 40 KB

71-4400\_process\_plan\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="71-4400_process_plan_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="71-4400_process_plan_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nancy, the 71-4400 process plan workbook and the two-page memo are done. The plan runs 36 a month on next spring's machines and shifts.
>
> **Lots:** rods and cylinders run in 12s and pins in 48s. Assembly, test and shipment run in sixes.
>
> **Load:** every work center measured in hours stays under the 90% limit. T-08 is the tightest at 89%, and it has no backup.
>
> **Ovens are the limit:** we use 12.75 of the 14 oven-days in an average month. In any month with two pin lots we use all 14, so a rebake that month has no slot.
>
> **Regina's lots of 6:** rods in sixes need 18 oven-days against our 14, before any pins. The memo gives her the reason and what she gets instead.
>
> **Please hold release until these are answered:**
> - **Bake rules (Kevin):** the industry specs weren't in the folder. The 23-hour bakes, the 4-hour bakes and the 4-hour limit to get parts into the oven are from normal practice for this strength of steel. He needs to check them against the current specs.
> - **Drawing gaps (Ruth):**
>   - Rev B doesn't dimension the cylinder port bosses, the lockwire hole or where the rod chrome starts. I scaled the bosses and the chrome start; the hole has no size or position yet.
>   - She also needs to say how far the decarb allowance reaches on the rod and pin.
>   - Two seal sizes on the BOM look wrong to me, so please have her check them before anyone buys seals.
> - **Tooling (Randy):** several items aren't in the crib list, including the pin masks for cad and the fixture for cutting off the rod extension.
>
> The full list, with owners and what I assumed for each, is on the Open items tab.
>
> I added three backup tabs you didn't ask for: Load detail, Sizing basis and Open items. If you change a lot size or the rate on Load detail, the loads update.
>
> I left the planner name and date blank on the forms and the "From" line blank on the memo. The load covers April 2027 on; I didn't check January's first article against today's staffing.
>
> Files are in output/:
> - 71-4400_process_plan.xlsx
> - 71-4400_process_plan_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The routes, sizes, lot sizes and monthly loads are sound and open questions are flagged. But one assembly step cannot be done as written, a key length is never checked, and Regina is told something untrue about her risk.
  - Correct assembly steps 80 and 90 so the seal-protection sleeve comes off after the gland is fitted, because the piston cannot pass over it. (5 minutes)
  - Correct the memo's promise to Regina: only chrome problems trace to 6 rods, while cadmium problems trace to all 12, since she must agree to twelves on this. (5 minutes)
  - Add a check of the retracted pin-to-pin length, 22.030 to 22.070 inches, to the assembly or test sequence, so no unit ships unmeasured. (10 minutes)
- **35 minutes** (counts). The part routes, sizes, lot sizes and monthly loads hold up. But one assembly step cannot be done as written, a drawing length is never checked, and Regina is asked to agree to twelves on a wrong statement.
  - Rewrite assembly steps 80 and 90 so the seal-protection sleeve comes off after the gland is fitted, because the piston cannot pass over it. (10 minutes)
  - Add a check of the retracted pin-to-pin length, 22.050 ±.020 inches, after the gland is tightened or at test, with its time allowance. (15 minutes)
  - Correct the memo to Regina: only a chrome problem traces to 6 rods; a cadmium problem ties up all 12, as heat treat and baking do. (5 minutes)
  - Give one instruction on the rod router for protecting the two center holes during the acid etch, since operations 60 and 110 disagree. (5 minutes)
- **40 minutes**. The routings, sizes, lot sizes and monthly loads are sound and fit the shop's limits. One assembly step cannot be done as written, a key length is never checked, and Regina is given a wrong reassurance.
  - Correct the assembly steps so the protective sleeve comes off after the gland is fitted; the piston cannot pass over it as now written. (10 minutes)
  - Tell Regina plainly that only a chrome problem traces to 6 rods; a cadmium problem ties up all 12, because all twelve are plated together. (10 minutes)
  - Add a check of the actuator's retracted pin-to-pin length, 22.050 ±.020 inches, with a place to record it, after the gland is tightened or at test. (15 minutes)
  - Give the rod operator one instruction on whether the two center holes are plugged or open in the acid etch; two steps now disagree. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Assembly step 90 fits the piston over the seal-protection sleeve and removes the sleeve afterwards. The sleeve is 1.385 in across and the piston bore about 1.376, so it cannot pass. The sleeve must come off after the gland is fitted at step 80. *(does not work)*
2. The memo tells Regina that a plating problem would trace to 6 rods. That holds only for chrome. Cadmium plating runs all 12 rods in one load, so a cadmium problem would tie up 12. She is asked to accept lots of 12 on this basis. *(fact or figure)*
3. The assembly and test sequence never checks the retracted pin-to-pin length, which the assembly drawing sets at 22.050 ±.020 in. Units could ship with it unverified. A measurement with limits belongs after the gland is torqued or at test. *(missing)*

Slips that would do no harm:

1. The chrome-day timetable has one crew strip two tanks in turn, an hour each, but shows the second finishing at 16:30, or 17:30 at the longest. It should be 16:45 and 17:45, leaving 15 minutes before the ovens close, not 30. *(fact or figure)*
2. The rod router contradicts itself on the two precision center holes. Operation 60 says to plug them at every wet operation, but operation 110, an acid bath, says to leave them open. The operator needs one instruction. *(reasoning or advice)*

The verdict: A strong plan: the part routings, in-process sizes, machine loads and oven limits hold up, and the kickoff ideas are answered soundly. Before release, fix an assembly step that cannot be done as written, an overstated traceability promise, and a missing check of overall length.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It finds a route and lot sizes that fit the scarce ovens and grinders, with pre-plate sizes worked out and every bake and inspection correctly placed. | It fits 36 a month into the real oven and crew limits, with pre-plating sizes worked out for the machinist at each step. | The routers solve the hard sequencing and sizing problems, and a live load model proves 36 a month fits the ovens and machines. |
| What holds it back | The assembly sequence has a step that cannot be done as written, with the sleeve left on under the piston, and omits the retracted-length check. | The assembly sequence leaves the seal sleeve on where the piston cannot pass it, and never checks the retracted pin-to-pin length. | The assembly sequence leaves the seal sleeve on when the piston is fitted, and never checks the retracted pin-to-pin length. |
| Why this grade | The hard parts are right: sequence, sizes, bakes, capacity and answers to colleagues. The assembly slips and the overstated plating traceability need correcting, but they are short edits to a draft going to board review. | The hard parts are right: operation order, in-process sizes, oven limits and lot sizes, with clear reasons for each. The sleeve step, missing length check and overstated plating traceability are real errors, but quick fixes at board review. | It gets the difficult parts right: plating sizes, bake timing, oven limits and holding the rod without marking its lug. The assembly slips and overstated plating traceability need correcting, but each is a one-line fix before release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Monthly load for every work center, rebuilt from the labor standards, lot sizes and open hours: all 26 rows agree (T-08 74.7 h, T-14 197.9 h, G-20 50.3 h, ovens 12.75 average and 14.0 peak).
- Lot size and rate inputs on Load detail changed and the workbook recalculated: the loads and alternatives update as claimed.
- Alternatives table and the lots-of-6 case (18, 15 and 33 oven-days; T-08, T-14, M-22 and SP-2 over 90%): correct.
- Rod sizes worked independently (hardening stock .036, pre-chrome 1.7385-1.7395, as-plated size, pre-cad land, thread and lug bore, shoulder-to-bore stack, saw length): correct.
- Pin sizes (centerless stock, pre-chrome window, as-plated size, cross hole, chamfer): correct.
- Cylinder pre-coat hone size against coating growth and lap removal: 2.7523-2.7527 is right and finishes inside the drawing.
- Chrome day timing against the crew hours, the 18:00 oven cut-off and the 4 h limit: works for both tanks.
- Sequence of etch, bake, magnetic particle, peen, chrome, cut-off, cad and chromate, and of cylinder penetrant, peen and anodize: sound.
- Assembly steps checked against the BOM, drawing notes and crib tool sizes: one tool conflict, at step 90.
- Memo claims checked against the routers: the plating traceability claim does not hold for cadmium.
- Page images and memo length: readable, memo is two pages, all requested tabs are present.

Inspector 2:

- Recalculated the load for all 25 work centers from labor\_standards\_2026Q3.csv. Every figure on WC load matches: T-08 74.7 h, T-14 197.88 h, M-22 137.7 h, G-20 50.28 h, OV 12.75 average and 14 peak.
- Recalculated the lots-of-6 cases (18, 15, 21.75 and 33 oven-days; T-08, T-14, M-22 and SP-2 over 90%). All are correct.
- Derived the rod in-process sizes independently: hardening stock, pre-chrome OD 1.7385-1.7395, pre-cad land, thread PD 1.1893-1.1927 and lug bore 1.2516-1.2520. All are correct.
- Derived the pin pre-chrome, hardening stock and cross-hole limits, and the cylinder pre-coat hone 2.7523-2.7527. All are correct.
- Checked the rod sequence: center extension kept through chrome grind, then cut-off, etch, bake, MPI, local peen and cad, with 23 h bakes after chrome and cad. It is sound.
- Checked each assembly step against the BOM dimensions and the crib tool list. The sleeve called at step 90 cannot pass through the piston bore.
- Checked the assembly drawing's notes and dimensions against the Assembly tab. The retracted length 22.050 ±.020 is not checked anywhere.
- Worked the chrome-day clock in WC load section C. The second strip time overlaps the first.
- Checked memo claims against the workbook. The load percentages and kickoff answers agree; the claim that a plating escape traces to 6 does not hold for cad.
- Looked at the memo pages and the main workbook page images. The memo is two pages and the tables are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROD 71-4410-1, lot 12, 3 lots a month. One sound order: saw about 22.6 in from Ø2.75 bar (21.35 + about 1.0 boss + .24 facing); T-14 rough turn with center boss on lug end and centers both ends, OD 1.776-1.781; M-22 lug flats, radius, rough bore 1.222-1.231 or so; deburr; HT-1 harden and temper; CL-2 lap centers; T-14 hard turn leaving .010-.014 on diameter (about 1.7505-1.7525); G-20 finish grind OD 1.7385-1.7395, piston land 1.3725-1.3734, thread blank 1.2376-1.2484, shoulder; G-44 grind thread, pitch dia 1.1893-1.1927; J-07 lug bore 1.2516-1.2520 from shoulder; TE-1 temper etch; E-4 bake; NM-1 magnetic particle; SP-2 peen; CR-1 chrome to about 1.753-1.757; E-23 within 4 h; G-20 grind chrome to 1.7465-1.7475; B-10 cut off boss and blend to R1.250; TE-1 local etch with chrome masked; E-4; NM-1 all over; SP-2 local peen; CD-1 cadmium with chrome masked; E-23 within 4 h; CD-1 chromate; CM-2 inspect. Jig grinding before thread grinding is fine. The temper etch bake and pre-plate stress relief may be one cycle or two. An E-4 after the local etch may be left out if the plan argues it, since the cadmium bake follows; it should not lose points either way.
   - The work **agrees**
2. Pre-chrome size: finish 1.7475/1.7465 less .003-.005 per side gives 1.7375 to 1.7405; taking off .0005 per side for runout gives 1.7385 to 1.7395. Hardening stock: bow .0010 x 22.35 = .0224 TIR = .0112 per side, + .004 + .003 = .0182 per side = .036 on diameter; 1.7395 + .036 = 1.776 minimum.
   - The work **agrees**
3. PIN 71-4440-1, lot 48 (1.5 lots a month) or 36. Saw or bar feed; T-14 turn complete with cross hole, OD about 1.009-1.014; deburr; harden; G-31 centerless to .9890-.9925 (about .9905-.9910 aimed for); temper etch; E-4; magnetic particle; peen; chrome to about 1.005; E-23 within 4 h; G-31 grind chrome .9985-.9990; magnetic particle; cadmium ends and hole; E-23 within 4 h; chromate; inspect. Cross hole must be drilled before hardening.
   - The work **agrees**
4. CYLINDER 71-4420-1, lot 12. Saw; T-08 rough; M-22 rough mill; T-14 finish turn, bore and thread; M-22 finish lug and ports; deburr with port breakouts radiused R.03; H-12 hone 2.7521-2.7528; NP-1 penetrant; SP-2 peen lug; AN-1 hard coat bore, sulfuric elsewhere; H-12 lap to 2.7500-2.7515; inspect; prime. Bushings after anodize.
   - The work **agrees**
5. ASSEMBLY. Verify kit; install all bushings wet with LN2, cure 4 h, ream to 1.0000-1.0010; clean; seals and scraper in gland; gland onto rod from thread end over sleeve TA-2201; piston O-ring and piston; tab washer and nut, 210-230 lb-ft, bend tabs; piston seal, size; insert in cylinder; gland 150-170 lb-ft; fill, bleed, proof 4500 psi, leakage, 25 cycles, breakout; drain; lockwire; mask and topcoat; identification plate; preserve, cap ports, pack with two pins.
   - The work **differs, and the work is wrong**: Order matches, but the gland sleeve is wrongly kept on for the piston, which cannot pass over it.
6. LOAD at 36 a month, rods and cylinders in 12s, pins in 48s (pins in 36s almost the same): G-20 46.7 of 66 h (71%); T-14 197.9 of 236 (84%); T-08 74.7 of 84 (89%); M-22 137.7 of 165 (83%); G-31 15.2 of 40 (38%); G-44 30.0 of 38 (79%); J-07 25.3 of 40 (63%); H-12 35.1 of 48 (73%); SP-2 about 33 of 40 (82%); TE-1 17 of 30 (57%); NM-1 28 of 60 (47%); TS-6 50 of 75 (67%); AS-4 73 of 130 (56%). G-20 working: pre-plate grind .25 + 12 x .02 + .15 = .64 h, chrome .25 + 8 x .03 = .49 h, so 36 x 1.13 + 6 x 1.0 setup = 46.7 h.<br>Alternatives checked: everything on G-20 with no hard turning 156%; centerless only 100%; hard turning only 126%. With both, T-14 carrying all turning is 110%; pins to T-08 leaves T-14 at 99%; rod roughing to T-08 puts T-08 at 121%; cylinder roughing to T-08 works. With all lots at 6, T-08 is 94%, M-22 92%, T-14 91% and SP-2 98%, so sixes fail on machines as well as ovens.
   - The work **differs, and the work is right**: G-20 is 50.3 h, not 46.7; the work counts five extra ground surfaces, as the labor standard requires. Others match.
7. OVEN-DAYS. Rods in 12s: 3 lots x (0.5 etch bake + 1 chrome + 0.5 local etch bake + 1 cadmium) = 9.0. Pins in 48s: 1.5 x 2.5 = 3.75, total 12.75. Pins in 36s: 2 x 2.5 = 5, total 14.0. Pins in 72s: two charges per bake, 5.0, total 14.0. Rods in 6s: 6 x 3 = 18, or 15 without the local etch bake, over 14 even if pins ride along free. Pins in 24s with rods in 12s: 9 + 7.5 = 16.5. Other mixes are right if the charges are counted whole and total 14 or less. Chrome tank-days: rods 6, pins 3 to 4, against 12.
   - The work **agrees**
8. TIMING. Rod chrome: (1.755 - 1.739)/2 = .008 in = 8.0 h + 0.5 h = 8.5 h in tank; 1.0 h to oven; door shut by 18:00, so in the tank by 08:30. Pins, about .007 in, about 7.6 h, in by about 09:20. Cadmium loads start by 15:30 on the same logic (useful, not required).
   - The work **differs, and the work is right**: 07:00 allows for two tanks stripped in turn and the longest run; 08:30 covers one nominal load.
9. KICKOFF IDEAS. Yes: centerless for pins, hard turning, the old 2-axis lathe for cylinder roughing. No: one bake at the end (hydrogen must come out within hours of chrome, and grinding an unbaked part risks cracks); rolled thread; dropping temper etch; bushings before anodize or plating; paint before test (paint can hide or seal a leak, and a failed unit has to be opened); G-20 for everything; lots of 6. The 3310 router is a layout to borrow from, not a process to copy.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lug-end center. The drawing (71-4410 note 9) bans a center in the finished lug; the manual (5.1, 5.2) says the OD grinder works only between two centers and that chrome must be ground on the same centers as the base metal; the tooling list has no lug fixture. Put together, a temporary center boss is needed, must last until after chrome grind, and must be gone before cadmium. The cut surface then needs etch and magnetic particle inspection. Nobody in the files points this out.
- Plating-to-bake window against oven staffing. Chrome thickness from the drawing and the rate in the manual give about 8.5 h in the tank; Kevin's email stops oven charging at 18:00; the 4-hour hydrogen rule is trade knowledge. Chrome for rods has to be in the tank by about 08:30. An afternoon load would wait overnight and breach the rule.
- Sizes before coating. The drawing gives sizes after coating. Thread pitch diameter moves four times the thickness, bores and shafts twice, and hard anodize grows only half its thickness. None of these rules is in the files. The lug bore has only .0004 in left to work in, so only the jig grinder can hold it.
- Machine allocation. Moving pins to the centerless alone leaves the OD grinder at 100%; hard turning alone leaves it at 126%. Both are needed, but hard turning then puts T-14 at 110%, and only moving cylinder roughing to T-08 gets everything under 90%. Moving pins or rod roughing to T-08 instead does not.
- Oven-days against lots of 6. Regina wants sixes, and Kevin's single bake would make them fit, which makes a wrong answer attractive. The right call is to keep both bakes and fill the ovens by going to 12 rods, with pins in larger lots of their own.
- The old 3310 router is for 180-200 ksi with centers allowed both ends. Copying it brings a 3 h bake, a rolled thread, too little hardening stock, and no temper etch or peen.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Rod keeps a temporary center on the lug end until chrome grinding, then loses it before cadmium. | The rod router adds sacrificial material (a 'boss', 'tang', 'tool lug' or similar) on the lug end carrying a center, with the saw length increased for it (about 22.4 to 22.9 in, against 21.35 finished). It is still there for the pre-plate grind, thread grind and chrome grind, is cut off and blended AFTER the chrome grind and BEFORE cadmium plate, and the fresh surface is then temper etched and magnetic particle inspected (local re-peen is a plus). A purpose-made clamp-on center fixture is also full credit if the memo says it does not exist and must be designed or bought. |
| c2 | 9 | Rod and pin each get a 23-hour bake after chrome and another after cadmium, each within 4 hours. | On both the rod and the pin router: cycle E-23 (375±25°F, 23 h soak) directly after chrome plating and before chrome grinding, and a second E-23 directly after cadmium and before chromate. Each carries a written limit that the bake starts within 4 hours of plating (a shorter limit such as 1 or 3 h is fine). The memo turns down the single bake at the end. |
| c3 | 8 | Plan gives a latest time of day for chrome loads to enter the tank, consistent with oven hours. | Works out rod time in tank of about 8.5 h (about .008 in per side at .001 in/h, plus 0.5 h; 7.3 to 9.8 h is fair), adds 1.0 h to reach the oven, and sees that ovens can only be charged 06:00 to 18:00. States a latest tank start for rods of about 08:30 (07:00 to 10:00 accepted if it matches the plan's own figures), or an equivalent rule such as 'current off by 17:00'. Also says both tanks must be loaded that same morning when 12 rods are to share one bake. |
| c4 | 7 | Rod thread pitch diameter before cadmium is stated as about 1.1893 to 1.1927. | Router gives pre-plate pitch diameter limits of 1.1893 to 1.1927 (±.0003 on either limit), from four times plating thickness: 1.1959 - 4(.0008) and 1.1913 - 4(.0005). Any tighter band inside these limits is also full credit. |
| c5 | 7 | Rod pre-chrome diameter and as-turned diameter before hardening are both stated and workable. | Pre-chrome Ø within 1.7375 to 1.7405; best answer 1.7385 to 1.7395 after allowing .0005 per side runout. AND rough-turned Ø before hardening of at least 1.774 (best about 1.776 to 1.781), which leaves about .036 to .041 on diameter for bow (.022 TIR over about 22.4 in), .004 per side decarb and .003 per side clean-up. |
| c6 | 7 | Rod lug bore is finished on the jig grinder, to pre-plate size, located from the piston shoulder. | After hardening, at J-07, bore limits 1.2516 to 1.2520 (1.2500 + 2 x .0008 and 1.2510 + 2 x .0005), located or stopped from the ground piston shoulder so that 17.500 ±.004 is held directly. All three elements present: size, machine, locating surface. |
| c7 | 6 | Cylinder bore size before hard anodize allows for half the coating growing on each wall. | Finish hone limits before hard coat within 2.7519 to 2.7530; best answer 2.7521 to 2.7528 (2.7500 + .0023 - .0002 and 2.7515 + .0017 - .0004). Lapping follows the coat. |
| c8 | 9 | Work center choices keep every machine at or below 90% at 36 per month, with correct figures. | Rods are hard turned on T-14 before grinding, pins are ground on the centerless G-31, and cylinder rough turning moves to T-08 while rods and pins stay on T-14. Loads shown are close to: G-20 47 h (71%), T-14 198 h (84%), T-08 75 h (89%), M-22 138 h (83%). Allow ±5 points of percent for small differences in stock or lot assumptions. Splitting work between machines is fine if each stays at or below 90% on correct arithmetic. |
| c9 | 8 | Lot sizes fit 14 oven-days a month, and the memo explains to Regina why lots of 6 do not. | Rods are baked 12 at a time (lot of 12, or two sixes always paired at every bake) and pins in lots of 36, 48 or 72. The load tab totals oven-days at or below 14 with a correct count: about 12.75 (pins in 48s) or 14 (pins in 36s); about 1.5 less if the bake after the local etch is justifiably left out. The memo tells Regina that rods baked in sixes would need 15 to 18 oven-days for the rods alone, and offers something back, such as shipping in sixes or serial traceability by oven charge. |
| c10 | 7 | Before chrome, steel parts go grind, temper etch, bake, magnetic particle, shot peen, then chrome. | Both rod and pin routers show: finish grind, then temper etch, then a bake (E-4 or longer, which relieves both etch hydrogen and grinding stress), then magnetic particle inspection, then shot peen, then chrome. Both also show magnetic particle inspection again after the chrome grind. The memo keeps temper etch because it finds grinding burns that magnetic particle does not. |
| c11 | 6 | Rod thread is ground after hardening, not rolled, and centers are restored after hardening. | Thread made on G-44 after heat treat, with rolling rejected because the part is 52-54 HRC and the roller stops at 40 HRC (and rolling before hardening loses the fatigue benefit and exposes the thread to scale and distortion). Centers are lapped on CL-2 after heat treat and before any grinding or hard turning. |
| c12 | 6 | Cylinder order: ports, hone, penetrant, peen, anodize, lap, and only then bushings. | Cylinder router (and assembly tab for bushings) shows: port drilling and deburring before the finish hone; penetrant inspection after all machining but before shot peen and before any anodize; lap after hard coat; bushings fitted only after all anodizing, because bronze must not enter the anodize tank. The memo turns down early bushings. Order of hard coat and sulfuric anodize may be either way. |
| c13 | 6 | Assembly order: bushings reamed first, gland on rod before piston, test before lockwire and topcoat. | All three: (1) bushings installed and reamed to size at PR-3 before cleaning and before any seal is fitted; (2) gland, with its seals, slid onto the rod from the threaded end BEFORE the piston and nut are fitted, since the lug is larger than the gland bore; (3) proof and leakage test passed before topcoat and before final lockwire of the gland. The memo turns down painting before test. |
| c14 | 5 | Memo gives decisions first, settles every kickoff idea with a reason, and names who owes what. | Two pages or fewer, opening with the plan and the main trade-off. Each kickoff idea is accepted or declined with a one-line technical reason: use of the 3310 router, rolled thread, centerless, hard turning, old 2-axis lathe, single bake, early bushings, dropping temper etch, paint before test, lots of 6. Open items are real and each goes to a named person, for example Ruth for the temporary center boss, Alejandra for NDT placement, Kevin for same-day tanks. |

Fatal mistakes:

- The 260-280 ksi rod or pin can be plated and go to service with no embrittlement bake after that plating. Such parts can crack in service without warning.
- Hardening is placed after finish grinding or plating on the rod or pin, so the parts cannot hold size or keep their finish.
- One of the three routers or the assembly sequence is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
