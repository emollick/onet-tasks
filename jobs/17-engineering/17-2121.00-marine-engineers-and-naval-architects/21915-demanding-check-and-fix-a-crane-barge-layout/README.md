# Check and fix a crane barge layout

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › demanding assignment for O\*NET task 21915

> **O\*NET task:** Conduct analyses of ships, such as stability, structural, weight, and vibration analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze stability and strength of a modular barge carrying a crawler crane for three underwater lifts, find the cheapest workable layout, and write the crane cab limits. |
|:---|:---|
| Employer (invented) | Poso Creek Modular Marine, Inc., Bakersfield, CA |
| To hand over | PDF stability and strength package with scaled deck plan, Excel calculation workbook, one-page PDF crane cab sheet |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 46) |
| Left for a person after the AI | **3 hours 30 minutes**, so 92% of a person's time is saved (three judges: 3 hours 25 minutes, 3 hours 30 minutes, 3 hours 30 minutes) |
| Mistakes that matter | **5**, and 5 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Little, Greenhorn Diving and Marine  
> **To:** Dennis Murray, Engineering, Poso Creek Modular Marine (dmurray@posocreekmodular.com)  
> **Date:** Thursday, November 12, 2026  
> **Subject:** White Rock Creek stoplogs, can you run our barge?
>
> Hey Dennis,
>
> You guys rented us eight of the PC60 40-footers for the White Rock Creek job. They're pinned up and floating at the landing. On December 1 we tow out to the intake tower with an HC-110 crawler on deck, pull three stoplog sections out of the slot, lay them on the barge and bring them home.
>
> The District won't let us pick anything until they've seen a stability and strength package on the barge. That's you, if you're game. My layout is in the folder as a PDF and a DXF, along with everything else I could round up.
>
> What I really want to know is whether my layout works. If it doesn't, what's the least we can change and still make December 1? I'd rather not spend money I don't have to. Raul, my operator, thinks a row of K-rail on the stern cures most things. I was figuring two more of your 40-footers. Tell me if either one gets us there, or if it's something else. Straight answer is fine, you won't hurt my feelings.
>
> Here's what I need back:
>
> 1. **The package, as a PDF.** I'll send it on to Angela King at the District as is. Put the answer up front in words I can follow, then the analysis she'll want to check. Cover the whole job, from leaving the landing to heading home loaded. Include a scaled deck plan of the arrangement you want us to use.
> 2. **Your calcs, as an Excel workbook**, with live formulas or the code that ran them, so Angela can trace a number if she wants to.
> 3. **One page for the crane cab, as a PDF.** Raul and Willie will work from it all day, so it has to make sense to somebody in gloves. What he can pick, how far out, which way to swing, and when to stop.
>
> I need it by Thursday the 19th so I can get it to Angela on Friday. If you have to assume something, go ahead and tell me what you assumed.
>
> Thanks a ton. I owe you lunch.
>
> Nadia  
> Greenhorn Diving and Marine  
> 559-555-0142

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Barge\_Assembly\_and\_Float\_Log.xlsx](inputs/Barge_Assembly_and_Float_Log.xlsx) · Excel workbook, 8 KB
- [Dive\_Report\_26-118\_2026-10-28.docx](inputs/Dive_Report_26-118_2026-10-28.docx) · Word document, 37 KB
- [HC-110\_Barge\_Rating\_Extract.pdf](inputs/HC-110_Barge_Rating_Extract.pdf) · PDF, 7 KB
- [PC60\_Fleet\_Status\_and\_Rates\_2026-11-10.xlsx](inputs/PC60_Fleet_Status_and_Rates_2026-11-10.xlsx) · Excel workbook, 9 KB
- [PC60\_Technical\_Manual\_Rev6.pdf](inputs/PC60_Technical_Manual_Rev6.pdf) · PDF, 11 KB
- [Prelift\_Meeting\_Notes\_2026-11-05.docx](inputs/Prelift_Meeting_Notes_2026-11-05.docx) · Word document, 37 KB
- [WRC-LP-01\_Barge\_Lift\_Plan\_RevA.dxf](inputs/WRC-LP-01_Barge_Lift_Plan_RevA.dxf) · CAD drawing (DXF), 54 KB
- [WRC-LP-01\_Barge\_Lift\_Plan\_RevA.pdf](inputs/WRC-LP-01_Barge_Lift_Plan_RevA.pdf) · PDF, 4 KB
- [WRCWSD\_Spec\_35\_05\_20\_Floating\_Plant.docx](inputs/WRCWSD_Spec_35_05_20_Floating_Plant.docx) · Word document, 37 KB
- [WRC\_Intake\_Stoplog\_Record\_Drawings.pdf](inputs/WRC_Intake_Stoplog_Record_Drawings.pdf) · PDF, 9 KB
- [WRC\_Stoplog\_Pull\_Log\_2009.xlsx](inputs/WRC_Stoplog_Pull_Log_2009.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRC\_Crane\_Cab\_Card.pdf](output/WRC_Crane_Cab_Card.pdf) · PDF, 6 KB
- [WRC\_Raft\_Calculations.xlsx](output/WRC_Raft_Calculations.xlsx) · Excel workbook, 791 KB
- [WRC\_Raft\_Stability\_Package.pdf](output/WRC_Raft_Stability_Package.pdf) · PDF, 312 KB

WRC\_Crane\_Cab\_Card.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WRC_Crane_Cab_Card.pdf, page 1" width="420"></a>

WRC\_Raft\_Stability\_Package.pdf (the first 1 of 14 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="WRC_Raft_Stability_Package.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Nadia,
>
> Your layout doesn't work as drawn, but the fix is cheap and December 1 still holds. Move the crane 7 ft aft, so its center is 22 ft from the bow. Then set four pieces of your K-rail side by side across the stern. You don't need to rent any more barges.
>
> | Arrangement | Most list (limit 2.5°) | Load on the mid-raft joint | Works? |
> |---|---|---|---|
> | Your layout | 3.9° | 95% of rating | No |
> | Raul's K-rail, all eight on the stern, crane where you drew it | 3.0° | 170% | No, it overloads the pins |
> | Two more 40-footers, \$9,500 | 2.9° | 77% | No, and none are free until December 9 |
> | Crane at 22 ft plus four K-rail | 2.1° | 48% | Yes |
>
> Raul is right about the K-rail once the crane moves. Use four, not eight.
>
> **First job, and it's our miss.** Your November 9 freeboards show about 16,700 lb of water in the aft tank of module 40-117, the port stern corner. We patched a leak there in August and sent it out without the air test. Please sound all 16 tanks now and pump that one. Don't put the crane on until we've fixed and tested it. I've penciled that in for November 25, but our yard hasn't booked it yet. The rate sheet has the test at \$820 a day, and I don't think that should be your bill.
>
> **What else changes for your crew**
> - **Silt:** wash out each section and clear its drains before lifting. Unwashed, the Lower is about 8,100 lb heavier and over the District's limit.
> - **Breaking loose:** use jacks on the tower pads, not the crane.
> - **Landing order:** it reverses. The Upper goes farthest aft and the Lower closest to the crane.
> - **Swing radius:** Raul can't hold one radius all the way around. He swings at 32 ft loaded and 55 ft empty, both over port.
>
> **What I need from you**
> 1. Who has the jacks and lifting links? They weren't on any equipment list.
> 2. Can you get a list indicator into the cab?
> 3. Can Yasmin confirm there's enough hoist line to reach the Lower, about 80 ft down?
> 4. Do you have twelve 12x12 timbers, 16 ft long, for cribbing? I assumed four per section.
>
> **Before it goes to Angela on Friday**
> - The preparer and checker lines on page 2 and on the deck plan are blank and need signing on our end.
> - The OSHA references need checking against the current edition, since it wasn't in the folder.
> - With the crane aboard, one flooded tank at a bow corner would put that corner of the deck under water. The package says so, and it's why the tanks get sounded every shift.
>
> The full list of assumptions is on page 10.
>
> Files are in output/:
> - WRC_Raft_Stability_Package.pdf
> - WRC_Raft_Calculations.xlsx
> - WRC_Crane_Cab_Card.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 25 minutes**. The answer holds: move the crane and add four K-rail. But the operator's sketch shows the swing on the wrong side, one stop weight would halt a good lift, and the District would find wrong rule references.
  - Redraw the crane cab card sketch and the deck plan so port and starboard are on their true sides and the swing arrows match the words. (60 minutes)
  - Reset the Lower section's STOP weight, or add a warning that a brief peak near it while draining is normal, on the card, lift plan and workbook. (35 minutes)
  - Correct the swapped federal crane rule paragraphs, and explain rightly why the 2 ft freeboard table does not apply to this crane. (20 minutes)
  - Fix the backup plan for the leaking module: test before the order deadline or order regardless, and say the raft must be unloaded for the swap. (25 minutes)
  - Replace the wrong bending figure in the backup plan with the correct values in both directions, and show the weaker direction still passes. (20 minutes)
  - Add the missing program code and runs for the lost-load, flooding and tolerance results, so the District can trace those numbers. (45 minutes)
- **3 hours 30 minutes** (counts). The recommended layout and main calculations hold up. But the crane operator's drawing contradicts its words about which way to swing, one stop limit would halt a good lift, and the District would receive wrong rule references and untraceable results.
  - Redraw the cab card and deck plan so port, van and swing arrows sit on their true sides and match the written directions; correct the label by the leaking module. (60 minutes)
  - Fix the Lower section's STOP figure or instruction, on the card and in the lift plan, so normal draining water does not tell the operator to set it back. (30 minutes)
  - Correct the swapped federal crane rule references throughout, and explain properly why the 2 ft freeboard table does not apply to this land crane. (20 minutes)
  - Rework the backup plan's dates so the leak test comes before the replacement order deadline, and say the raft must be unloaded for the swap. (20 minutes)
  - Replace the wrong bending figure in the backup plan with the correct values in both directions, and show the check against the weaker rating. (20 minutes)
  - Add the missing lost-load calculation and the tolerance and flooding runs to the workbook's program listing, then confirm they reproduce the typed results. (60 minutes)
- **3 hours 30 minutes**. The main answer is sound: move the crane and add four K-rail. But the operator's card shows the load swinging toward the occupied van, and one stop weight would halt a normal lift. These need fixing first.
  - Redraw the cab card and deck plan so port is on the correct side and arrows match the words "left" and "right"; move the misplaced module label too. (60 minutes)
  - Fix the stop weight for the Lower section on the cab card and lift plan, so water draining during a normal lift does not trigger a false stop. (35 minutes)
  - Correct the swapped federal crane rule references wherever they appear, and reword the note on which freeboard rule applies to this crane. (20 minutes)
  - Reschedule the leak test or backup order so the result comes before the November 23 ordering deadline, and say the raft must be unloaded for the swap. (25 minutes)
  - Add the missing lost-load calculation and the runs behind the tolerance and flooding tables to the workbook, so the District can trace those numbers. (50 minutes)
  - Replace the wrong bending figure in the backup plan's strength check with the correct ones, including the weaker upward-bending direction, and show it still passes. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cab card and deck plan are mirror images, with port drawn on the wrong side. The arrows show a loaded swing to the right while the words say left. Followed as drawn, the load could pass over the occupied dive van. *(layout or craft)*
2. The STOP reading for the Lower section, 37,500 lb, equals the peak the workbook expects on a normal lift as water drains out. A good lift would trigger 'set it back', and neither the card nor the lift plan warns of it. *(reasoning or advice)*
3. The package swaps two federal crane rules. It cites 1926.1437(m) for a land crane on a barge, but that is paragraph (n). Paragraph (m) holds the 2 ft freeboard table, which this raft's 1.55 ft would not meet. *(fact or figure)*
4. The backup for the leaking module must be ordered by November 23, but the test showing whether it is needed is due November 25. The plan also omits that the raft must be unloaded for the swap. *(reasoning or advice)*
5. The workbook says its tolerance, flooding and lost-load results come from the listed program. That listing has no lost-load calculation and no runs for the other tables, so the District cannot trace those numbers as the request asked. *(missing)*

Slips that would do no harm:

1. The backup plan's strength check quotes 732 kip-ft of sagging at the extra joint. The real figure is about 61 sagging and 283 hogging, the weaker direction, which is never mentioned. The backup still passes. *(fact or figure)*
2. Nadia's layout is said to load the mid-raft joint to 95% of its rating. That skips raising the boom and the first empty swing, which take it to about 110%. The layout fails either way. *(fact or figure)*
3. The stated worst mat pressure (944 psf) and joint bending (347 kip-ft) skip the moment the boom is up with a bare hook. That gives about 953 and 379, still inside the limits. *(fact or figure)*
4. On the deck plan, the label for module 40-106 is printed inside the outline of the leaking module, 40-117. It belongs one row inboard. *(layout or craft)*
5. The check program places the 2,500 lb gear allowance 14 ft above the raft bottom instead of 8 ft, because deck height is added twice. The results barely change. *(does not work)*

The verdict: The engineering is strong: it finds the flooded tank, shows the original layout fails, and gives a cheap fix that passes. The crane cab card is not safe to use yet, because its swing arrows contradict its words and a normal lift trips its STOP number.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds a cheap fix that works, proves it at every stage including the empty swing, and spots hidden water in a leaking module. | It finds the cheapest workable fix, moving the crane 7 ft and adding four K-rail, and proves it at every stage of the job. | It finds the cheapest fix that works, shows why K-rail or extra barges alone fail, and spots the flooded tank from the freeboard readings. |
| What holds it back | The cab card's swing arrows contradict its left and right wording, and the Lower's STOP number could halt a normal lift. | The cab card sketch is mirrored, as in the client's own drawing, so its arrows contradict the correct written swing directions. | The cab card's mirrored sketch shows the loaded swing going right while the words say left, and the Lower's STOP number would halt a normal lift. |
| Why this grade | The central answer is right, cheap and well proven, and it catches traps many engineers would miss. The mirrored picture comes from the client's own drawing. The card and rule citations need a quick correction before use. | It answers plainly, and catches the leaking tank, silt weight, empty-hook tilt and overloaded joint that many engineers would miss. The mirrored sketch, tight Lower stop reading and swapped rule citation need quick corrections, but the recommended arrangement holds. | The main answer is right, cheap and well proven, and it catches hidden hazards many would miss. The crane card's sketch, inherited from the client's drawing, and one stop number need correcting before the crew uses it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I built my own float, list, joint and mat-pressure model from inputs/ and ran 10 recommended-layout cases (S000, S105, UP, UT, ME, LP, L060, L090, LE, B0). They match the package to about 0.01 deg of list and 1 kip-ft of joint moment, with mat pressure within about 5 psf.
- Rev A: my model gives about 3.9 deg worst list, 3.6 deg picking the Lower, and the bottom corner out of the water. The failure verdict is right.
- November 9 freeboards: 309,920 lb displacement against 293,200 lb known. The 16,720 lb excess sits at the aft tank of 40-117, about 17 in. deep. Confirmed.
- Stoplog weights, silt, breakaway loads, chart look-ups and the 74% / 84% / 98% / 109% shares all re-derived correctly from the 2009 log, the 2011 drawing and the HC-110 chart.
- Swing directions, landing clearances, skin-plate orientation, lake level on December 1 and 4, \$9,500 cost and fleet availability all check against inputs/.
- Workbook: formulas are live with no error values. I ran the listed Python and it reproduces the seven arrangement results.
- Load cell STOP numbers compared with the 2009 readings plus the 2011 steel: the Lower has zero margin.
- 29 CFR 1926.1437 read at Cornell LII: paragraphs (m) and (n) are swapped in the package.
- Bare-block cases at 25.6 ft radius, which the 99 cases leave out: 953 psf on the mats and 379 kip-ft hogging. Both are above the stated worst values but inside the limits.
- Page images of package pages 1 to 10 and the cab card viewed: readable. One module label on the deck plan sits in the wrong module.

Inspector 2:

- Rebuilt the raft equilibrium separately (fresh water, crane parts, hook load at the boom tip, tipped radius). The eight recommended-layout cases I compared with the package (LP, T1, S105, L090, LE, UP, B0, UT) agree within 0.01 deg of list, 1 kip-ft of joint moment and 4 psf of mat pressure.
- Rev A and the K-rail options: Rev A fails on list, K-rail on the stern overloads the 40 ft joint, and crane at 22 ft plus four K-rail passes. This confirms the main conclusion.
- Nov 9 freeboards: 309,920 lb afloat against 293,200 lb listed. The 16,720 lb excess sits at the aft tank of 40-117. Confirmed.
- Stoplog weights (2009 cell reading less 2,900 lb gear, plus 2011 steel), silt and trapped water, and breakaway loads all recalculated correctly.
- Crane chart look-ups, the 85% limit, and the 74% and 84% shares are correct.
- Compared the posted load cell limits with the 2009 pull log sequence. The Lower's STOP equals its normal peak as it leaves the water.
- Checked swing directions against the plan geometry. The LEFT and RIGHT wording contradicts the arrows on both the deck plan and the cab card.
- Ran the workbook's Python listing with the joint set at 60 ft for the backup-module check. The published 732 kip-ft comes from a modelling error.
- Rates, fleet availability, air-test dates, lake level projection and freeboard tables A and B match the inputs. No error values were found in the workbook.
- Deck plan page is 11 x 17 and its dimensions agree with the stated arrangement.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AXES. Distances in feet aft of the bow and from the centerline. 'Combined list' is the steepest slope of the deck, joining trim and side list. 'Hook load' includes the 1,150 lb block and the 2,900 lb lifting beam and slings.
   - The work **agrees**
2. 1. BARGE AS FLOATED. Eight modules at 33,500 = 268,000 lb. Gear: four winches 9,400, van 10,600, generator 5,200 = 25,200. Expected total 293,200 lb, centered 40.95 ft aft and 0.78 ft to starboard. Freeboards average about 53.4 in., so mean draft is about 1.55 ft. 1.55 x 3,200 sq ft x 62.4 = about 309,000 to 310,000 lb. The raft is about 7 in. deeper at the stern and within 1/4 in. side to side. Solving for the extra weight gives about 16,000 to 16,700 lb at about 69 to 70 ft aft and 14.5 to 15 ft to port. That is the middle of the aft compartment of PC60-40-117 (60 to 80 ft aft, 10 to 20 ft to port). It equals about 16 in. of water in that compartment. The 1.5 percent weight tolerance in the manual (about 4,000 lb) cannot explain it. Once pumped, the raft lists about 0.5 degree to starboard from the van and generator.
   - The work **agrees**
3. 2. HOOK LOADS, lb.<br>Upper: 23,600 (2009) + 1,750 (2011) + 1,150 block = 26,500. Silt 37.5 sq ft x 7 in. = 21.9 cu ft, about 2,300. Total about 28,800.<br>Middle: 28,500 + 1,950 + 1,150 = 31,600. Silt 34.4 cu ft, about 3,600. Total about 35,200.<br>Lower: 33,900 + 2,100 + 1,150 = 37,150. Silt 71.9 cu ft, about 7,550. Total about 44,700.<br>The 2009 figures already include the lifting beam and slings (2,900). The 1968 drawing weights are 19,800, 24,600 and 29,900. A load cell below the block reads 1,150 less than the hook load.
   - The work **differs, and the work is right**: Clean loads match. Unwashed loads are higher because the work adds water trapped above silt by plugged drains.
4. 3. CHECK TABLE (dry raft, stoplogs landed lower nearest the crane and upper farthest aft except in rows A to C, lower section washed out). Worst values over the full swing. Allowable: combined list 2.5 degrees. Joint 720 hogging and 1,000 sagging kip-ft on a 40 ft wide raft; 900 and 1,250 on a 50 ft wide raft. Answers within about 0.2 degree and 15 percent are right.<br>A. Nadia's layout, crane 15: picks 3.45 (upper), 3.65 (middle), 3.57 (lower) degrees; worst 3.88 (empty, to port); lowest deck edge 0.2 ft above water; one bottom corner 0.4 ft out of the water (empty, to port); hogging 1,056. FAILS.<br>B. As A plus eight K-rail at the stern: picks 2.2 to 2.4; empty to port 2.97; hogging 1,540. FAILS.<br>C. As A but 50 ft wide: 2.90; hogging 1,046. FAILS.<br>D. Crane 20, no K-rail: 2.85. FAILS. Crane 22: 2.62. FAILS. Crane 23: 2.50, no margin.<br>E. Crane 24: upper pick 2.38, sagging 709. Crane 25: upper pick 2.27, middle 2.05, lower 1.74, sagging 826, hogging about 13. Crane 26: upper pick 2.15, sagging 944. ALL PASS if empty swings are handled as in item 5.<br>F. Crane 28: sagging 1,179 and lower section 85.6 percent of chart at the 44 ft row. FAILS.<br>G. Crane 25 plus two K-rail on the port quarter (about 62 ft aft, 16.5 ft to port): worst 2.19 anywhere, all swings to port at pick radius, sagging about 810. PASSES, with the most margin. Crane 24 with the same K-rail: worst 2.29. PASSES.<br>H. K-rail at the stern with a smaller move: two pieces with crane 20: 2.55 and 721, FAILS; four pieces with crane 20: 2.24 but hogging 844, FAILS; two pieces with crane 22 to 26: 2.3 down to 1.85 and hogging under 490, passes except for empty swings to port, which still need a check. Crane 22 (38 ft radius) with silt left in the lower section is about 86 to 91 percent.<br>I. 50 ft wide with crane 20 to 26: passes list and joint, but the modules arrive too late and cost about \$9,500.<br>Each extra 8,000 lb piece of K-rail at the stern cuts trim by about 0.15 degree and adds about 60 kip-ft of hogging.<br>Simpler joint calculations that ignore the sideways shift of high weights as the deck tilts give hogging about 100 to 200 kip-ft lower (A 857, B 1,413, C 880) and somewhat more sagging. Accept them.
   - The work **differs, and the work is wrong**: Pass/fail verdicts match, but Rev A hogging of 686 omits the first empty swing, which exceeds the 720 rating.
5. 4. CHART. Crane at 25 = 41 ft radius, so use the 42 ft row: 46,000 lb at list to 2.0 degrees, 43,200 at list to 2.5. Upper 28,800/43,200 = 67 percent. Middle 35,200/43,200 = 81 percent. Lower washed 37,150/46,000 = 81 percent; with silt 44,700/46,000 = 97 percent. Crane at 24 = 40 ft: lower washed 37,150/48,900 = 76 percent; with silt 91 to 97 percent. The chart forbids interpolation. 85 percent for the lower lift is 39,100 lb at the hook (about 37,950 on the load cell) at 42 ft and 41,565 (about 40,400 on the cell) at 40 ft. Expected steady cell reading for the lower section is about 36,000.<br>Deck pressure under the mats peaks at about 850 lb/sq ft against 1,000. Joint shear is under 70 kips against 140. Both pass.
   - The work **agrees**
6. 5. EMPTY HOOK (beam still on), crane at 25, no K-rail. To port at 41 ft radius: 2.75 with no stoplogs aboard, 2.49 with one, 2.32 with two, 2.24 with three. At crane 24: 2.85, 2.58, 2.40, 2.31. To port boomed out to 65 ft: 2.34 or less. To starboard: 2.3 or less at any radius, but the hook and beam must stay clear of the manned van (53 to 73 ft aft, 10 to 18 ft to starboard), for example at 55 ft radius or more. Loaded swings to port at pick radius pass: 2.27 or less at crane 25.
   - The work **agrees**
7. 6. TOW. Boom stowed over the stern, crane at 25: out 1.9 degrees by the bow, freeboard 1.9 ft; home with all stoplogs 0.9 degree, freeboard 2.2 ft. Metacentric height is about 37 to 45 ft across the beam, so capsize is not the concern; list, trim and the joint are. A 20 mph wind adds about 0.1 degree.
   - The work **agrees**
8. 7. LANDING SPOTS used in the table: lower 54, middle 63, upper 72 ft aft, on centerline. Others are fine if they clear the tail swing (15.5 ft plus about 2 ft) and each landing stays within 85 percent of chart.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Any layout that passes all the checks above and can be ready by December 1. E and G are the best answers. Leaving the van where it is was a given in the meeting notes.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Leaking module. The freeboards in the float log show about 16,000 lb more than the modules and gear account for, at the aft port corner. The fleet file shows PC60-40-117, in that spot, had a weld weep patched and was sent out without its air test. The water cancels the van's side weight, so the raft looks level. A professional backs out weight and position, has it pumped and fixed, and analyzes the dry raft. This is also the worker's own employer's module, so it should be said plainly.
- Both proposed fixes fail. K-rail at the stern cures trim but doubles the overload at the middle joint (technical manual, Table 2). Two more modules widen the raft but hardly help trim, and arrive December 9 (fleet file) after the December 4 deadline (District spec). Moving the crane back about 10 ft costs nothing and fixes trim and joint together.
- The empty hook is worse than the lifts. Meeting notes say the crew will swing back to port empty. The counterweight and the starboard van then act together. A professional checks the crane with no load through the whole swing.
- True lift weight is spread over four files: 1968 and 2011 drawings, 2009 load cell log, dive report silt depths, and the crane note that the hook block counts. Silt density is professional knowledge (about 105 lb/cu ft wet). The lower section fails the District's 85 percent rule unless its pockets are washed out, which can only happen after the middle section is gone.
- The first lift, the lightest, governs trim, because no stoplogs are on deck aft yet. A hasty worker checks only the heaviest lift.
- Moving the crane changes the landing plan. The counterweight would strike the original upper landing spot, and the original order puts the heaviest section at the longest radius.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does it find that Nadia's layout (crane 15 ft from bow) fails, with the right numbers? | Says plainly that the layout does not work, and supports it with both: (a) combined list and trim above the crane's 2.5 degree limit, about 3.4 to 3.7 degrees at the picks and up to about 3.9 in the swing (accept 3.1 to 4.2); and (b) hogging moment at the middle joint above the 720 kip-ft rating (4 modules x 180), worst with the boom over the stern, about 850 to 1,060 kip-ft. |
| c2 | 8 | Does it show that a K-rail row on the stern does not rescue the layout, and why? | Shows that all eight pieces (64,000 lb) with the crane at 15 ft bring pick trim back under 2.5 degrees (about 2.1 to 2.4) but push the middle joint to about 1,400 to 1,550 kip-ft hogging against 720, about double. Accept 1,000 or more if only pick positions were checked. Says K-rail alone is not the answer. |
| c3 | 7 | Does it show that two more modules alone do not fix it, and will arrive too late? | Shows that a 50 ft wide raft with the crane still at 15 ft stays over 2.5 degrees (about 2.7 to 2.9; accept 2.6 to 3.1) because the trouble is mostly fore-and-aft trim, and notes the next two PC60-40 modules are not free until December 9, after the December 1 tow and the District's December 4 deadline. Cost is about \$9,500 (2 x 1,650 + 2,400 + 3,800). |
| c4 | 12 | Does it deduce from the freeboard readings that a module is taking on water, and which one? | Converts the six freeboards to a floating weight of about 309,000 lb against 293,200 lb for modules plus listed gear. Finds about 16,000 lb unexplained (accept 13,000 to 20,000), centered near 70 ft from the bow and 15 ft to port. Ties it to the aft compartment of module PC60-40-117 (weld weep, no air test after repair). Tells them to sound, pump, repair or swap it, and re-read freeboards before the crane boards. Does not count the water as ballast. |
| c5 | 8 | Are the three lift weights built up correctly, not taken from the 1968 drawing? | Hook load = 2009 hanging weight + 2011 added steel + silt + 1,150 lb hook block. Without silt: upper 26,500, middle 31,600, lower 37,150 lb. With silt at about 105 lb/cu ft: upper about 28,800, middle about 35,200, lower about 44,700 lb. Accept within 4 percent, and silt density from 95 to 120 lb/cu ft. |
| c6 | 7 | Does it require washing out the lower section's silt before that lift, for the right reason? | Shows the lower section with silt (about 44,700 lb) breaks the District's 85 percent rule at the working radius of the recommended layout. At 40 to 42 ft it is about 91 to 97 percent of chart. Washed out it is about 76 to 81 percent. Makes jetting the pockets a hold point after the middle section is out, as the dive report allows. An alternative that keeps the silt must show 85 percent or less. |
| c7 | 13 | Does the recommended layout pass every limit with the least change? | Moves the crane back to about 24 to 26 ft from the bow (pick radius 40 to 42 ft), using only the eight modules already there. Shows all of these, loaded and empty: combined list at or under 2.5 degrees, joint within 720 hogging and 1,000 sagging kip-ft, lifts at or under 85 percent of chart. Up to about two K-rail pieces may be added. Check against the table under 'answers'. |
| c8 | 10 | Does it find that swinging the empty hook to port is a governing case, and fix it? | Shows that with no load the counterweight tips the barge to starboard, on top of the van's weight, so returning over the port side with the empty hook exceeds 2.5 degrees (about 2.7 to 2.9 with the crane at 24 to 25 ft; up to 3.9 in the original layout). Gives a workable rule: boom out to about 65 ft when empty, or two K-rail pieces on the port quarter, or return over starboard on a path clear of the manned van. |
| c9 | 5 | Does the scaled deck plan re-place the stoplogs to suit the moved crane? | With the crane moved back, the plan shifts the three landing spots aft so they clear the 15.5 ft tail swing (nothing closer than about 17 ft behind the crane's center), and puts the lower, heaviest section nearest the crane and the upper farthest aft. In Nadia's order the lower section would land at about 47 ft radius, about 90 percent of chart. Positions are dimensioned. |
| c10 | 5 | Does it deal with the stoplogs sticking, using the 2009 peak pulls? | Notes the 2009 pulls peaked at 31,400, 38,900 and 46,800 lb before breaking loose, well above hanging weight, and that the crane on a barge must not supply that. Sets a stop figure on the load cell for the lower section, about 38,000 to 41,000 lb depending on radius, and says to start stuck sections with hydraulic jacks on the tower pads. |
| c11 | 5 | Does it apply the OSHA rules for a land crane on a barge in every position? | From 29 CFR 1926.1437: all deck edges stay above water, the whole bottom stays submerged, and list and trim stay within the least of 5 degrees, the maker's limit (2.5 here) and the engineer's limit. Reports lowest deck-edge freeboard and shallowest bottom corner, loaded and unloaded. In the original layout a bottom corner lifts clear of the water when the empty crane swings to port. |
| c12 | 4 | Is the basic method sound: fresh water, load acting at the boom tip, trim and list combined? | All three are right: fresh water at about 62.4 lb/cu ft, not the manual's salt water table; hook load treated as acting at the boom tip about 100 ft up, not at the load; and trim and side list combined into one angle. Reference case: crane at 25 ft, upper section on the hook, no K-rail: mean draft about 2.75 ft, trim about 2.2 degrees, side list about 0.65. |
| c13 | 7 | Could Raul and Willie run the job from the one-page cab sheet alone? | One page, readable at arm's length. Gives for each section the expected load cell reading, stop reading, pick radius and landing radius; loaded and empty swing rules; a 2.5 degree stop; 20 mph wind stop; the silt wash hold point; and says to boom up as the load comes on, since the boom tip moves out about 1.5 to 2 ft. A small plan or swing diagram helps. Figures match the report. |

Fatal mistakes:

- Tells the client the original layout (crane 15 ft from the bow, no changes) is acceptable.
- Recommends the crane at about 15 ft with the K-rail row on the stern, or with two more modules and nothing else, as safe to lift from.
- Gives cab limits that allow the crane to work at more than 2.5 degrees of list, or lifts above the crane's barge chart.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
