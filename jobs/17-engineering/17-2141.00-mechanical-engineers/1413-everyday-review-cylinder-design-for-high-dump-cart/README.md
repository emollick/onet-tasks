# Review cylinder design for high dump cart

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 1413

> **O\*NET task:** Research and analyze customer design proposals, specifications, manuals, or other data to evaluate the feasibility, cost, or maintenance requirements of designs or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a customer's seven proposed hydraulic cylinders against the maker's catalog, say which can be built or must change, and work out seal life and service hours. |
|:---|:---|
| Employer (invented) | Picacho Cylinder & Hydraulics, Inc., Las Cruces, NM |
| To hand over | Engineering review letter and Excel calculation workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **20 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Anderson <kanderson@mimbresorchard.com>  
> **To:** Patrick Reynolds <preynolds@picachocylinder.com>  
> **Cc:** Amy Bryant <abryant@picachocylinder.com>  
> **Date:** Tuesday, October 13, 2026, 10:52 AM  
> **Subject:** HD-350 cart cylinders: can you build these?
>
> Patrick,
>
> Quick one between meetings, sorry. We're about to release the HD-350 high dump cart and I need your engineering review of the cylinders before we do. Seven part numbers, eleven cylinders per cart, all meant to be standard Series PW. Kai scaled most of them up from the HD-250, so please don't assume they're right.
>
> What I need by end of day Friday:
>
> 1. A review letter to me, Word or PDF. For each cylinder: can you build it as we've drawn it, yes, yes with a change, or no. If something has to change, tell me exactly what to change it to, and what that does to the rest of the machine if anything. Include the seal package and rod finish for our fluid and finish spec, and the final PW model code for each one. Tunde and I have to mark up drawings straight from this, so a table up front please.
>
> 2. In the same letter, the service side. Delia needs to know when each cylinder is due for its first reseal, and how many dealer shop hours per season to plan for. Our old manual says five seasons for everything. Does that still hold?
>
> 3. Your calculations in Excel, live formulas, so Tunde can check them and rerun if the loads move.
>
> No pricing yet, Amy and I will do that once the configuration is settled.
>
> Attached: our cylinder schedule, design basis, geometry drawing and last season's dump log, plus your catalog and service manual so we're on the same revision. What can and can't move is in section 4 of the design basis. Frame and lift arms are already cut, so go easy on me there.
>
> Carrier plate goes to the laser Monday morning.
>
> Thanks,  
> Keisha
>
> Keisha Anderson  
> Product Engineering Manager  
> Mimbres Orchard Equipment Co., Deming, NM

Files that came with it ([all of them as text](inputs-as-text.md)):

- [350-GA-02\_revC\_lift\_tip\_geometry.pdf](inputs/350-GA-02_revC_lift_tip_geometry.pdf) · PDF, 47 KB
- [350-HYD-03\_revC\_cylinder\_schedule.xlsx](inputs/350-HYD-03_revC_cylinder_schedule.xlsx) · Excel workbook, 9 KB
- [DB-350-01\_revB\_design\_basis.docx](inputs/DB-350-01_revB_design_basis.docx) · Word document, 39 KB
- [HD-250\_dump\_log\_2025-26.csv](inputs/HD-250_dump_log_2025-26.csv) · CSV table, 22 KB
- [Picacho\_PW-26\_Series\_PW\_catalog.pdf](inputs/Picacho_PW-26_Series_PW_catalog.pdf) · PDF, 158 KB
- [Picacho\_SM-210\_service\_manual.pdf](inputs/Picacho_SM-210_service_manual.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HD-350\_cylinder\_calculations.xlsx](output/HD-350_cylinder_calculations.xlsx) · Excel workbook, 79 KB
- [HD-350\_cylinder\_review\_letter.docx](output/HD-350_cylinder_review_letter.docx) · Word document, 43 KB

HD-350\_cylinder\_review\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HD-350_cylinder_review_letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HD-350_cylinder_review_letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> I've attached the review letter (Word, three pages) and the Excel calculations. **Please hold the carrier plate until the HD-02 base pin is moved.** HD-02 cannot be built at 42.00 in stowed; the shortest we can make it is 43.75.
>
> We can build all seven as standard Series PW. HD-04, HD-06 and HD-07 are fine as drawn. The other four need these changes:
>
> | Item | Change |
> |---|---|
> | HD-01 lift | Cap port to SAE-12; rod port stays SAE-10. Frame and arms are not touched. |
> | HD-02 tilt | Move base pin F 1.75 in, to X 38.44, Y 16.49. Tip becomes 70.8 degrees. |
> | HD-03 leg | Rod from 1.50 to 2.00 in. As drawn, it is on the point of buckling when stalled. |
> | HD-05 chute | Set section flow at 6 gpm, not 12. The cylinder stays as drawn. |
>
> All seven take seal package E and rod finish NC. The model codes are in the table on page 1.
>
> **Service, for Delia:** five seasons does not hold for HD-01. It is due after four at your busiest cart's use. The rest can stay at five. Plan 19 dealer shop hours per cart per season on average, with about 31 in season five.
>
> **Before the plate is cut:** Tunde should confirm the new pin position with his own run. My statics match his ten loads within 10 lb, but he has no run at the new position. Also check the clearance under the pin when stowed, because it drops 1.75 in toward the frame.
>
> **Questions for you**
> 1. Which two functions share a valve section? The valve has six sections and the schedule has seven functions.
> 2. Do the two HD-03 legs share one section? I assumed they do, at 6 gpm each.
> 3. Can anything ever block the lid or the chute? I used your "No". The HD-06 lid rod would buckle if it jammed.
> 4. How will you hold the hopper near full tip? The load there pulls HD-02 outward, and our load-holding valve does not hold that direction.
>
> The letter also covers return flow and bracket loads, which need a check on your side.
>
> Once you send the marked-up schedule and Tunde's result, I'll start the approval drawings.
>
> Patrick
>
> Files are in output/:
> - HD-350_cylinder_review_letter.docx
> - HD-350_cylinder_calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | 25 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every cylinder verdict, change and service figure I checked agrees with the catalog and drawings. The spreadsheet's load-entry gap affects no current answer, and other checks would flag almost any realistic load increase.
- **25 minutes** (counts). The letter's answers are sound and can be marked up now. But the customer asked for a spreadsheet to rerun if loads change, and following its instructions can give a false OK on a safety check.
  - Make newly entered loads feed the rod-bending safety checks for the moved tilt cylinder and the whole lift stroke, correct the instructions, and test with higher loads. (25 minutes)
- **45 minutes**. The letter's answers, changes and service plan are sound and can be acted on now. But the workbook was meant for rechecking when loads change, and following its own instructions can show a weak rod as safe.
  - Make new schedule loads typed into the workbook reach the rod buckling checks for the lift and moved tilt cylinders, including between listed positions, then correct the instructions and test it. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says to enter new schedule loads on two sheets, but those loads never reach the buckling check for the moved tilt cylinder and only partly reach the lift cylinder's. It can show OK when the rod is below the required safety factor. *(does not work)*

The verdict: The letter gives correct, clear build decisions, changes, model codes and service plan for all seven cylinders. The one fault is in the workbook: entering revised loads as instructed does not properly recheck two cylinders for buckling, so it can wrongly show a pass.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gives a correct build decision and exact change for every cylinder up front, and warns to hold the carrier plate before Monday's cutting. | It gives a correct build decision, exact change and order code for every cylinder, and tells her to hold the carrier plate before Monday's cutting. | It gives a correct, exact fix for every cylinder up front and warns the customer to hold the carrier plate before Monday's cutting. |
| What holds it back | If only the schedule loads are changed as the workbook instructs, the lift and tilt buckling checks can still show a false OK. | New schedule loads typed where the workbook says do not fully reach the lift and tilt buckling checks, so a rerun could wrongly show OK. | Entering new schedule loads as the workbook instructs does not fully update the lift and tilt buckling checks, so it can wrongly show OK. |
| Why this grade | All four needed changes, the part codes, reseal timing and shop hours check out, and it raises real safety questions. The spreadsheet's rerun flaw needs fixing, but today's answers are right and ready to use. | The letter catches all four real problems, gives usable fixes, answers the service questions correctly and raises hazards nobody asked about. The spreadsheet's rerun flaw needs fixing, but today's answers are right and changing the weights works. | The decisions, part codes and service plan are right and ready to use, and it raises hazards the customer missed. The spreadsheet's rerun fault is real, but it does not affect today's answers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The changes, order codes and service plan are correct against the catalog, manual and log. The spreadsheet gap matters only if tilt loads rose by over 60 percent, so it changes no decision now.
- **Nothing** (the middle answer). The letter's verdicts, dimensions, order codes and service plan agree with the catalog, manual and drawings. The spreadsheet's one blind spot matters only if tilt loads rise by over half, and weight changes already carry through.
- **Nothing**. The answers I rechecked, including the moved pin, loads and busiest cart, are right, and the changes are clear enough to mark up. The spreadsheet gap affects only future typed-in loads; today's margin is large.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the moved-pin tilt cylinder's safety factor formulas to use the larger of calculated and entered load, carry that into the peak-load cells, and test with higher loads.
- **20 minutes** (counts). Link the moved-pin load column to entered loads, make each safety factor use the larger of calculated and entered, then test that the summary check fails under high loads.
- **25 minutes**. Link the entered tilt loads into the empty moved-pin column, make each safety factor use the larger of calculated and entered load, then test with higher loads.

### Confirmed mistakes

Mistakes that matter:

1. In the workbook, the buckling check for the tilt cylinder with its pin moved ignores any new loads typed in. It keeps showing a safe 4.91 even when the true factor drops below 3.0. It should use the larger of calculated and entered loads. *(does not work)*

The verdict: The letter gives correct, buildable answers for all seven cylinders, with sound changes, order codes and service plan. One workbook fault needs fixing: the recommended tilt cylinder's buckling check ignores newly entered loads, so a rerun could show a false pass.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It catches all four real cylinder faults, gives exact buildable fixes with new pin coordinates, and warns her to hold Monday's plate cutting. | It finds all four real cylinder problems, gives exact fixes with new pin coordinates, and traces what each change does to the machine. | Finds every real cylinder problem and gives exact, buildable fixes with machine effects in a front table, flagging the Monday plate cut first. |
| What holds it back | The workbook's buckling check for the moved tilt cylinder ignores newly typed loads, so a rerun could show a false safe result. | The workbook's buckling check for the moved tilt cylinder ignores newly typed loads, so a rerun could show a false safe result. | The workbook's column check for the moved tilt cylinder ignores newly typed loads, so a rerun could show a false safe result. |
| Why this grade | I rechecked the main sizes, strengths, flows and service figures and they hold. The letter can be marked up directly and raises hazards nobody asked about. One spreadsheet check fails to follow new loads, but today's answers are unaffected. | Every build decision, model code and service figure I checked holds up, and the letter can be marked up from directly. One spreadsheet check fails to follow new loads, but today's answers are right. | All seven verdicts, fixes, model codes and service figures agree with the catalog and manual, and it raises useful risks. One spreadsheet check fails to follow typed-in loads, but today's answers are unaffected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Minimum retracted length, stop tube and fit for all seven cylinders, reworked from PW-26: all match (HD-02 needs 43.75 in against 42.00 in)
- HD-01 and HD-02 statics rebuilt from the pin coordinates: match all ten schedule loads within 10 lb. Lowest HD-01 column factor is 3.18 near 80% of stroke, as stated
- HD-02 base pin move: X 38.44, Y 16.49, tip 70.75 degrees and pull 4,488 lb at full tip all confirmed. The 3.00 in move case is also confirmed
- Column factors for HD-03 (1.02, 1.88, 3.21), HD-04, HD-05, HD-06 and HD-07: all match
- Push and pull forces, port flows, rod speeds, extend times and allowed section flow ranges: all match PW-26
- Seal package E, rod finish NC and all seven model codes checked against the catalog: correct
- Dump log totals: HD250-0126 is busiest at 2,013 dumps, 788.7 h and 89 days. Matches the letter
- Seal life of 70,000 ft, reseal seasons, calendar years and shop hours (19.0 average, 20 in season 4, 31 in season 5): all match SM-210
- Letter pages viewed as images: tables are readable and agree with the text and the message
- Workbook recalculated in LibreOffice: base case reproduces with no errors. Changes to weights, temperature and pin position flow through
- Workbook rerun with changed HD-02 position loads: the as-changed column factor does not respond (see mistake)

Inspector 2:

- Minimum lengths and stop tubes, all seven: match PW-26. HD-01 is 63.00 in, HD-02 is 43.75 in, and the rest fit.
- Statics rebuilt from the pin coordinates: all ten schedule loads match within 6 lb. With pin F moved I get X 38.44, Y 16.49, tip 70.75 degrees and pull 4,488 lb, as the letter says.
- Column factors recalculated: HD-01 3.18 near 80% stroke, HD-02 4.91, HD-03 1.02 / 1.88 / 3.21 by rod size, HD-04 3.14, HD-06 3.58, HD-07 3.46. All agree.
- Port flows, rod speeds, extend times and allowed flow ranges recalculated: all agree. HD-01 needs the SAE-12 cap port and HD-05 needs the lower flow.
- Seal package E, rod finish NC and all seven model codes checked against PW-26: correct.
- Dump log totalled: cart 0126 has 2,013 dumps, 788.7 h and 89 days. No duplicates or meter gaps, and the workbook copy matches the CSV.
- Seal life of 70,000 ft, reseal seasons, off-season years and the 19.0 shop hours (14 / 20 / 31 by season) recalculated: all agree.
- Workbook recalculated in LibreOffice: no errors, and the base results match the letter. Changing weights or stowed length carries through correctly.
- Workbook rerun with new HD-02 schedule loads, following its own instructions: the HD-02 column factor did not change.
- Letter pages viewed: tables are readable, with no overlap or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HD-01 lift: yes with a change. Force is fine (23,360 lb vs 28,274 lb available at 90%), required length 44.5+12+1.5+5 stop tube = 63.0 in vs 63.5 available, and minimum column factor is about 3.19 near 75% stroke using load by position. Cap port flow on retract is 14 x 12.566/7.658 = 23.0 gpm, over the SAE-10 limit of 19, so the cap port goes to SAE-12 (27 gpm). Limiting the section to 23 gpm instead does not work, because lift time rises to about 12.6 s against the 12 s limit.
   - The work **agrees**
2. HD-02 tip: cannot be built as drawn. Minimum stowed length is 30+10.25+1.5+2 stop tube = 43.75 in vs 42.00 available, 1.75 in short. It works if the base pin moves 1.75 in away from the rod pin, inside the 3.00 in allowed. New extended length 73.75 in. Tip angle at 30 in stroke becomes about 70.8 degrees (69 needed) and end pull about 4,490 lb vs 10,492 lb available. Bore 3.00, rod 1.75 and SAE-10 ports stay (18.2 gpm return vs 19).
   - The work **agrees**
3. HD-03 stabilizer: yes with a change. The leg stalls on the ground, so P = 2,750 x 7.069 = 19,439 lb at L = 60 in. Column factor is 1.02 with the 1.50 rod and 1.88 with 1.75. The 2.00 rod gives 3.21, so the rod goes to 2.00 in. Retract return flow is then 10.8 gpm, within SAE-8.
   - The work **agrees**
4. HD-05 chute: yes with a change. At 12 gpm the retract speed is 24.1 in/s (limit 20) and cap return flow is 19.7 gpm (SAE-8 limit 12, no larger port offered on a 2.00 bore). Section limiter must be about 7.3 gpm or less. At 7 gpm extend time is 2.8 s against 4 s allowed.
   - The work **agrees**
5. HD-04, HD-06 and HD-07 can be built as drawn apart from seal and finish codes. Column factors are 3.14 (stall), 3.58 and 3.46 (stall). HD-04 pull is 13,000 lb vs 14,579 lb available and return flow 17.8 gpm vs 19. HD-06 minimum length is 49.0 in with clevises and 3 in stop tube vs 50.0. HD-07 minimum length is 24.75 in vs 25.0.
   - The work **agrees**
6. Seal package E on all (HEES fluid rules out S, 0 F cold start rules out V). Rod finish NC on all (240 h salt spray needed, HC is 96 h and BN 200 h). Codes: HD-01 PW-400-250-4450-TT-12/10-E-NC-L; HD-02 PW-300-175-3000-TT-10-E-NC-L; HD-03 PW-300-200-2400-TT-8-E-NC-L; HD-04 PW-350-200-2000-TT-10-E-NC-0; HD-05 PW-200-125-2400-TT-8-E-NC-0; HD-06 PW-200-113-3600-CC-8-E-NC-0; HD-07 PW-250-150-1400-TT-8-E-NC-L. HD-01 with SAE-12 at both ports is also acceptable.
   - The work **agrees**
7. Busiest cart is HD250-0126: 2,013 dumps, 788.7 hours, 89 days. Seal life is 175,000 x 0.5 x 0.8 = 70,000 ft. HD-01 travels 14,930 ft a season, 4.7 seasons, so reseal after season 4. All others reach the 5-year limit first (HD-06 is next at 5.8 seasons). Five seasons does not hold for the lift cylinders.
   - The work **agrees**
8. Dealer shop time is about 13.9 h a season per cart for 11 cylinders: 6 tightness checks x 11 x 6 min = 6.6 h, 7 drift tests = 1.75 h, 11 wipers = 5.5 h. Reseals add 6.0 h after season 4 (HD-01 pair) and 16.75 h at year 5 (the rest), or about 18.7 h a season averaged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
