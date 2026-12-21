# Formulate a school bell-time and bus model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7377

> **O\*NET task:** Formulate mathematical or simulation models of problems, relating constants and variables, restrictions, alternatives, conflicting objectives, and their numerical parameters.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the optimization model that links school start times to bus counts for one district, build a working version, and show the trade-off between its goals. |
|:---|:---|
| Employer (invented) | Cobbs Hill Pupil Transportation Advisors, Rochester, NY |
| To hand over | Word model formulation with results table, and a Python script that runs it |
| Time a person needs from scratch | **24 hours** (three estimates: 23, 24, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 65 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Ngozi Mills  
> **From:** Alexis Snyder  
> **Date:** Tuesday, June 9, 2026  
> **Re:** Salmon Creek bell-time model (26-017)
>
> Ngozi, quick, I'm due back in with the Wheatland people.
>
> Salmon Creek is signed and I need the bell-time model written down properly. Two things by Friday noon:
>
> 1. **The formulation, in Word.** Sets, constants, decisions, restrictions, objectives, all in real math, with Salmon Creek's numbers and where each one came from. Put a plain sentence next to every restriction. Pedro Nunez builds it into our tool from this, and Marisol Ruiz at the district reads the plain sentences to check we have her rules right. It has to stand up without you in the room.
>
> 2. **The same model, running.** One Python script that reads Marisol's workbook and solves on a free solver. Pedro has no license for anything else.
>
> The board wants three things that pull against each other: fewer vehicles, bells that barely move, high school at 8:00 or later. Don't mash them into one weighted score. I want to see the trade. Cap the total vehicles, large and lift together, and find the least student-minutes of bell movement at each cap, from today's 42 down to the fewest that works. Do that twice: once with the high school free inside its window, once with it held to 8:00 or later. If two answers tie, take the one with the cheaper fleet.
>
> Put those results in a table at the back of the Word document: student-minutes, start bells, large and lift vehicles needed, yearly cost at the contract rates.
>
> No recommendation. That's the fall, and it's the board's call.
>
> Evelyn's kickoff notes, the board resolution, the Shoreline rates and the run workbook are in the folder. Marisol has already been over the notes, so take them as settled.
>
> Back at my desk after 4.
>
> Alexis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Board\_Resolution\_2026-058.pdf](inputs/Board_Resolution_2026-058.pdf) · PDF, 3 KB
- [Kickoff\_notes\_2026-06-04.docx](inputs/Kickoff_notes_2026-06-04.docx) · Word document, 38 KB
- [SalmonCreek\_runs\_2025-26.xlsx](inputs/SalmonCreek_runs_2025-26.xlsx) · Excel workbook, 20 KB
- [Shoreline\_rate\_schedule\_2026-27.pdf](inputs/Shoreline_rate_schedule_2026-27.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bell\_time\_model.py](output/bell_time_model.py) · Python code, 21 KB
- [SalmonCreek\_bell\_model.docx](output/SalmonCreek_bell_model.docx) · Word document, 155 KB
- [SalmonCreek\_bell\_model\_copy.pdf](output/SalmonCreek_bell_model_copy.pdf) · PDF, 647 KB

SalmonCreek\_bell\_model\_copy.pdf (the first 1 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SalmonCreek_bell_model_copy.pdf, page 1" width="300"></a>

SalmonCreek\_bell\_model.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SalmonCreek_bell_model.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Alexis, the formulation is done in Word and the script runs on Marisol's workbook. I also tried every allowed bell schedule one by one, without the solver, and it matched every row of the results.
>
> **High school free in its window** (it stays at 7:35 in every row)
>
> | Vehicles needed | Student-minutes | Large / lift | Yearly cost |
> |---|---|---|---|
> | 40 | 0 | 33 / 7 | \$2,954,850 |
> | 39 | 3,710 | 32 / 7 | \$2,883,000 |
> | 35 | 7,675 | 29 / 6 | \$2,584,050 |
> | 33 | 11,640 | 27 / 6 | \$2,440,350 |
> | 32 | 15,660 | 27 / 5 | \$2,356,950 |
> | 30 (fewest) | 62,040 | 25 / 5 | \$2,213,250 |
>
> **High school at 8:00 or later**
>
> | Vehicles needed | Student-minutes | Large / lift | Yearly cost |
> |---|---|---|---|
> | 42 | 52,430 | 35 / 7 | \$3,098,550 |
> | 38 | 60,360 | 31 / 7 | \$2,811,150 |
> | 36 (fewest) | 70,010 | 29 / 7 | \$2,667,450 |
>
> Today's 34 large and 8 lift cost \$3,110,100 at the same rates. The Word tables show every cap with its start bells. I added a chart and a table of what each vehicle costs in moved bells, since Leticia asked for that.
>
> **Before this goes to the district:**
>
> 1. **Today's bells need only 40 vehicles under our rules, not 42.** Two come off just by pairing afternoon runs differently, with no bell moved. Ask Michael whether anything stops him pairing H04P with R05P, or H81P with W81P. If something does, we are missing a rule and every count could be too low.
> 2. **Every 8:00-or-later answer has the high school at 8:10 and the middle school first, at 7:45.** The notes allow either order, but the board may be surprised. Keeping the high school first takes at least 57,155 student-minutes at 42 vehicles and 79,715 at 36.
> 3. **The high school can never use its 8:15 limit.** The 3:00 dismissal stops it at 8:10. This and a few similar points are listed for Marisol to check.
>
> **For Pedro:** the script needs only Python and free packages, and a full run took about 8 minutes.
>
> I couldn't open the document in Word itself. I checked the equations and layout another way, so give it a quick look in Word before you send it. The PDF copy is for anyone whose software doesn't show Word equations.
>
> Files are in output/:
> - SalmonCreek_bell_model.docx
> - SalmonCreek_bell_model_copy.pdf
> - bell_time_model.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rules match the notes and resolution, and trying every allowed schedule reproduced the results tables. The two known faults mislead nobody. My own full solver run hit a 10-minute limit unfinished, so I rely on the earlier testing there.
- **Nothing** (counts). The rules match the district's notes and board resolution, and a full run of the script reproduced both results tables. The software version note and the bold-type wording are small slips that change nothing anyone does.
- **Nothing**. The rules match the source papers, and trying every allowed schedule gave the same results tables. The equations are in the Word file. The version-number slip and the note about bold type would not mislead anyone.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The document and script say the solver library scipy 1.9 or later is enough. On version 1.9.0 the script crashes before giving any result; the stated minimum should be 1.9.1. A normal fresh install is unaffected. *(does not work)*
2. The results note says bells in bold differ from today's, but the grey repeat rows show changed bells in plain type. The note should say bold is used only in the black rows. The times themselves are correct. *(layout or craft)*

The verdict: The model follows the district's rules, the script runs, and a check of every allowed bell schedule confirms every row of both results tables. The only faults are small: a slightly wrong minimum software version and inconsistent bolding in repeated rows.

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
| What it does best | Every rule appears as math beside a sourced plain sentence, and the script reproduces the results and confirms them by trying every allowed schedule. | Every rule appears as exact math beside a plain sentence and its source, so both the tool builder and the district can check it. | Every rule appears as real math beside a plain sentence and its source, and the script reproduces every row of the results tables. |
| What holds it back | The stated minimum solver library version is slightly too low, and a full solve takes many minutes. | Small slips only: the stated minimum solver version is slightly too low, and the note on bold bells does not fit the grey rows. | The solver is slow on the tightest caps, and the stated minimum scipy version is slightly too low. |
| Why this grade | It delivers both items asked for, with correct results, clear rules the district can check, and useful warnings such as today's bells needing only 40 vehicles. The known slips are trivial. Few professionals would verify this thoroughly. | It delivers both items with no mistake that matters: a complete model two different readers can use, and a free script. It also flags that today's bells need only 40 vehicles, and makes no recommendation, as asked. | Both deliverables are complete, and a full run of the script matched every result in the document. It flags surprises, such as today's bells needing only 40 vehicles, and makes no recommendation, as asked. Only trivial slips were found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rules match the source papers, and trying every allowed schedule independently reproduced every results row. The equations are in the file and readable in the PDF. Missing bold in grey repeat rows changes nobody's reading.
- **Nothing** (counts). The rules match the notes and board resolution, and the script ran cleanly and reproduced every row of both results tables. The missing bold sits only in grey rows repeating the row above, so nobody would be misled.
- **Nothing**. The rules match the district's notes and the board resolution. Trying every allowed bell schedule reproduced every result. The missing bold on grey repeat rows misleads nobody, because the row above shows the same times in bold.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The results page says start times in bold differ from today's, but the grey repeat rows in both results tables show changed times in plain type. They should be bold too, or the note should exempt grey rows. The times themselves are correct. *(layout or craft)*

The verdict: The model is complete, follows the district's rules, and runs on free software. A full rerun, including a test of every allowed schedule, reproduced every result. The only flaw is cosmetic: bold marking of changed start times is missing from repeated rows.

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
| What it does best | The math, plain-language rules and working script all agree, and every result was confirmed by separately trying every allowed bell schedule. | Every rule appears as math beside a sourced plain sentence, and an exhaustive check of all schedules backs the results. | A complete, sourced formulation matches a working free-solver script, and an independent try-every-schedule check confirms the results. |
| What holds it back | Finish is slightly rough: repeat rows do not bold changed bells as the note promises, and the document was never opened in Word. | The script is slow at the tightest caps, and repeat rows in the results tables do not bold changed bells as the note promises. | The bold-means-changed note does not hold for the grey repeat rows, and the author never checked the equations in Word itself. |
| Why this grade | It delivers both requested items with correct, double-checked results. It also flags that today's bells need only 40 vehicles, which may reveal a missing rule. Most professionals would check less and explain less clearly. | It delivers the full written model, a working free script and both trade-off tables with correct numbers. It also flags that today's bells need only 40 vehicles, and why that needs checking. Most professionals would verify less. | Everything asked for is there, and rerunning the script reproduced every result. Every rule has math, a plain sentence and a source. It also warns that today's bells need only 40 vehicles, which many professionals might not explain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own enumeration of every allowed bell schedule (70,299 in the first pass, 15,408 in the second) with bipartite matching. Every row of Tables 10 and 11 agrees on student-minutes, bells, large and lift counts and cost. No ties; 29 and 35 vehicles are infeasible.
- Ran the submitted script with --check and --out on the workbook. It finished in 7 min 57 s on one core, gave the same tables as the document, and its self-check passed. Variable, row and hand-over counts match Section 7.
- Checked every rule constant and source against the notes, resolution, rate schedule and workbook: windows, 45 min, 25 min, two elementary start times, 6:30, 4:30, 3:00, unloading, cushion and rates. All correct.
- Checked R1 to R17, equations 1 to 6, the 110-minute switch constant and both worked hand-over examples (24 and 92 minutes). All correct, and the plain sentences match the math.
- Compared run Tables 7 and 8 (61 AM and 57 PM runs) and empty-drive Table 9 with the workbook cell by cell. All match.
- Recomputed Table 6 bell ranges, the Table 12 differences and the last column of Table 11. All correct.
- Checked the claim that today's bells need 40 vehicles: the PM count falls to 33 large and 7 lift. H04P then R05P, and H81P then W81P, are feasible, and those vehicles do no other PM run today.
- Checked the high-school-first figures: 57,155 at a cap of 42 and 79,715 at 36, with the high school at 8:00. Confirmed.
- Looked at the page images. The PDF copy shows the equations clearly. The Word file holds 137 native Word equations; they are blank only in the non-Word rendering, which the message warns about. The chart matches the tables.
- Checked the brief's requirements: Word formulation, plain sentence for each rule, one script on a free solver, two passes, results table at the back, no recommendation. All present.

Inspector 2:

- Built my own model from the inputs: tried all 70,299 allowed bell schedules with minimum vehicle chaining. Every row of Tables 10 and 11 matched on student-minutes, bells, large, lift and cost. The fewest vehicles are 30 with the high school free and 36 with it held to 8:00 or later. No schedules tie.
- Ran bell\_time\_model.py with --out and --check on the district workbook. It finished cleanly in 7 min 57 s and printed the same tables. The model sizes and the counts of 70,299 and 15,408 schedules match the document.
- Checked R1 to R17, equations (1) to (6) and the plain sentences against the kickoff notes, the resolution and Schedule B. All agree, including the 110-minute switch constant.
- Compared Tables 7 to 9 with the workbook by code. All 118 runs and every empty-drive value match.
- Recalculated today's cost (\$3,110,100), the 'Added by 8:00 rule' column and every line of Table 12. All are correct.
- Checked the claim that today's bells need 40 vehicles. The vehicle numbers give 31 large and 6 lift in the morning, 34 large and 8 lift in the afternoon. Both suggested pairings (H04P then R05P, H81P then W81P) fit the clock and bring the count to 33 and 7.
- Reran the results with the high school kept first: 57,155 at a cap of 42 and 79,715 at 36, as stated.
- Checked Table 6, the points for Marisol and both worked hand-overs (G = 24 and G = 92). All are correct.
- Looked at the page images and the document XML. The equations are native Word equations and the PDF copy shows them all. They come out blank in the docx page images supplied, and the message says the file was not opened in Word. The chart matches the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Structure: choose one start bell per public school on a 5-minute grid, and 0/1 links joining run r to a later run q of the same vehicle type and period, with at most one link in and one out per run. Vehicles of a type in a period = runs minus links, and fleet of a type >= both its AM and PM count. Instance: AM 52 large + 9 lift runs, PM 48 large + 9 lift.
   - The work **agrees**
2. Link rules, as bell differences. AM: B\_q - B\_r >= lead\_q + T\_q + deadhead(school r, first zone q) + unload (4 large, 9 lift) + 5 - lead\_r. PM: B\_q - B\_r >= (day\_r + lag\_r + T\_r) + deadhead(school q, last zone r) + 5 - day\_q. St. Casimir, Lakeside Christian and BOCES bells are constants.
   - The work **agrees**
3. Start bells left after all single-school limits: SCHS 7:30-8:10 (3:00 dismissal bites before 8:15), SCMS 7:45-8:55, NFE 8:10-9:15 (4:30 last drop-off on run N03P, 34 min, rules out 9:20), RRE 8:10-9:20, WHE and TLE 8:25-9:20. Joint limits: HS and MS start and dismissal each at least 25 min apart in either order (either-or), and at most two distinct elementary starts.
   - The work **agrees**
4. At today's bells the model needs 40 vehicles (33 large + 7 lift, set by the PM), not the 42 (34 + 8) on the road. So caps 42, 41 and 40 all give 0 student-minutes, \$2,954,850 a year. Today's 42 cost \$3,110,100.
   - The work **agrees**
5. High school free, least student-minutes by vehicle cap: 40: 0; 39: 3,710; 38 to 35: 7,675 (29+6 vehicles, \$2,584,050); 34 and 33: 11,640 (27+6, \$2,440,350); 32: 15,660 (27+5, \$2,356,950); 31 and 30: 62,040 (25+5, \$2,213,250). Fewest possible is 30; 29 is infeasible.
   - The work **agrees**
6. Bells (SCHS/SCMS/NFE/RRE/WHE/TLE), high school free: cap 39: 7:35/8:05/8:55/8:55/9:10/9:10 (32+7, \$2,883,000); 35: 7:35/8:05/8:55/8:55/9:15/9:15; 33: 7:35/8:05/8:55/8:55/9:20/9:20; 32: 7:35/8:05/9:00/9:00/9:20/9:20; 30: 7:35/8:45/8:20/8:20/9:20/9:20.
   - The work **agrees**
7. High school held at 8:00 or later: cap 42: 52,430 (35+7, \$3,098,550; 8:10/7:45/8:55/8:55/9:10/9:10); 41 to 38: 60,360 (31+7, \$2,811,150; 8:10/7:45/8:55/8:55/9:20/9:20); 37 and 36: 70,010 (29+7, \$2,667,450; 8:10/7:45/8:55/9:20/9:20/9:20). Fewest possible is 36; 35 is infeasible.
   - The work **agrees**
8. The frontier was checked by enumerating all 70,299 allowed bell combinations with maximum matching for vehicle counts, and by a separate MILP in HiGHS at selected caps. Each listed optimum has one set of bells. A solver may report spare vehicles up to the cap; vehicles needed and cost should be the minimum for those bells.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
