# Formulate and solve a kaolin blend planning model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › everyday assignment for O\*NET task 14629

> **O\*NET task:** Conduct logical analyses of business, scientific, engineering, and other technical problems, formulating mathematical models of problems for solution by computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a kaolin producer's blending, campaign and haulage rules into an optimization model, program it, and solve an eight-week plan with and without a bridge closure. |
|:---|:---|
| Employer (invented) | Fall Line Decision Sciences, LLC, Macon, GA |
| To hand over | Formulation document (Word), Python program and Excel results workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order WO-2026-0418**
>
> | | |
> |---|---|
> | Opened | Monday, October 19, 2026 |
> | Due | Monday, October 26, 2026 |
> | Requested by | Carmen Tucker, Director of Modeling, c.tucker@falllinedecision.com |
> | Assigned to | Research Scientist, Modeling Group |
> | Project | 26-114, Deep Creek Clay Company |
> | Subject | Blend and campaign planning model |
>
> **Request**
>
> Please formulate the eight-week blend, campaign and haulage planning problem of Deep Creek Clay Company as a mixed-integer linear program, implement it, and solve it for the horizon beginning November 2, 2026.
>
> Two cases are required: the base case, and the case in which the Lavender Road bridge is closed (Case 2 in the client workbook). The client wishes to know what the closure would cost and how the plan would change.
>
> **Deliverables**
>
> 1. Formulation document (.docx).
> 2. Python program (.py) that reads the client workbook, solves both cases and writes the results.
> 3. Results workbook (.xlsx) containing the plan for each case: campaigns and blends, leach rates, haulage, pad and silo stocks, late tons, and cost.
>
> All three are to follow MS-03. They will be sent to Marvin Rice, Technical Manager at Deep Creek, ahead of the review meeting on October 28. Zachary Lucas will afterwards install the program at the client's site, where it will be run weekly on new data in the same workbook layout.
>
> **Attachments**
>
> - `SV-26-114-01_site_visit_record_RevB.docx`: the planning rules, as confirmed by the client
> - `DCC_planning_data_2026-11-02.xlsx`: client planning data
> - `DCC_lab_trial_blends.csv`: laboratory trial blends
> - `2026-10-14_Ellis_trial_blends_and_leach.eml`: laboratory's explanation of the trial data
> - `MS-03_optimization_models_Rev4.pdf`: our standard for optimization models
>
> Carmen Tucker  
> Fall Line Decision Sciences, LLC, Macon, GA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-14\_Ellis\_trial\_blends\_and\_leach.eml](inputs/2026-10-14_Ellis_trial_blends_and_leach.eml) · email, 2 KB
- [DCC\_lab\_trial\_blends.csv](inputs/DCC_lab_trial_blends.csv) · CSV table, 2 KB
- [DCC\_planning\_data\_2026-11-02.xlsx](inputs/DCC_planning_data_2026-11-02.xlsx) · Excel workbook, 15 KB
- [MS-03\_optimization\_models\_Rev4.pdf](inputs/MS-03_optimization_models_Rev4.pdf) · PDF, 4 KB
- [SV-26-114-01\_site\_visit\_record\_RevB.docx](inputs/SV-26-114-01_site_visit_record_RevB.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dcc\_blend\_planner.py](output/dcc_blend_planner.py) · Python code, 53 KB
- [DCC\_formulation.docx](output/DCC_formulation.docx) · Word document, 113 KB
- [DCC\_results\_2026-11-02.xlsx](output/DCC_results_2026-11-02.xlsx) · Excel workbook, 44 KB

DCC\_formulation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DCC_formulation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DCC_formulation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The formulation document, program and results workbook for Deep Creek are finished. Closing the bridge would cost **\$8,803** over the eight weeks: \$1,692,085 against \$1,683,282 in the base case. Both cases solve to a 0.0000% gap in about 5 seconds each, and every check passes. A second version of the model, written separately and run on HiGHS, gave the same two costs.
>
> **How the plan changes if the bridge closes**
> - **Hauling before the closure:** Lavender West is hauled at its 1,800-ton limit in weeks 1 and 2, where the base plan hauls none. Lavender East stays at its limit, and the pad is full (14,500 wet tons) at the end of week 2.
> - **Blends:** there is less Lavender East, and more Brannen and Lavender West. Leach cost rises by \$25,600, while haulage cost falls by \$17,900.
> - **Late tons:** the cheapest closure plan ships 540 tons of DC-82 a week late from week 5, and 100 more from week 7. A plan with no more late tons than the base case costs only \$34 more, which Marvin may prefer.
>
> **For the October 28 meeting:** the county may decide after week 1 has started, so I ran some extra cases. These are not in the files.
>
> | Plan followed at first | What happens | Extra cost |
> |---|---|---|
> | Base plan, week 1 | Bridge closes | \$14,200 over the prepared closure plan |
> | Base plan, weeks 1–2 | Bridge closes | \$34,000 over the prepared closure plan |
> | Closure plan, week 1 | Bridge stays open | about \$900 over the base plan |
> | Closure plan, weeks 1–2 | Bridge stays open | about \$1,900 over the base plan |
>
> I would recommend starting on the closure plan.
>
> **Points Marvin may raise**
> - **Viscosity:** I used a logarithmic blending rule. It fits the 21 valid trial blends within 1.3% on average; the spreadsheet's weighted average is 33% too high. Keeping the old rule would cost \$18,231 more in the base case.
> - **Late orders in the base case:** three orders ship partly late (220 tons in all) because that is cheaper than another wash-down. The first is 160 tons for Ohio Valley Tile in week 1. Shipping everything on time would cost about \$5,600 more.
>
> **Questions for Marvin**
> - Does silo capacity apply only at week end? The site visit record doesn't say. I assumed it does, so stock may go over capacity for a time within a week.
> - Is it right to treat an overdue order as due in week 1? This matters only for later weekly runs; none was overdue on November 1.
>
> **For Zachary:** when the planning dates move forward, the Week column on the Case 2 sheet must be updated too. The program stops with a message if it doesn't match the dates. I ran it only on Linux, so it should be tried once on the client's machine.
>
> The equations in the Word document are typed as ordinary text, not as Word equation objects.
>
> Files are in output/:
> - DCC_formulation.docx
> - dcc_blend_planner.py
> - DCC_results_2026-11-02.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the program on the client's data and it reproduced the handed-in plans and costs within seconds. The rules match the client's confirmed record, every limit checks out, and the closure cost of \$8,803 is clearly stated.
- **Nothing** (counts). The program runs on the client's file in seconds and reproduces the reported costs. Both plans pass its built-in rule checks, the bridge closure cost is clearly answered, and faulty or impossible data is refused with clear messages.
- **Nothing**. The program ran on the client's data and gave the same costs as the report. The plans follow the client's rules, the \$8,803 closure cost is clearly shown, and all three pieces meet the firm's standard.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan, program and document hold up. Rerunning the program gives the same lowest costs, \$1,683,282 normally and \$1,692,085 with the bridge closed, so the closure costs about \$8,800. Every plant rule checked is met, and no real mistake was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The model follows every plant rule, solves both cases to proven optimality in seconds, and checks each plan with separate code. | A correct model solved to proven optimum in seconds, with a lab-tested viscosity rule and separate checks of every plan limit. | The program runs as delivered, proves both plans are the cheapest possible in seconds, and rechecks every client rule in separate code. |
| What holds it back | How the plan changes under the bridge closure is left to tables of numbers, with no plain-language summary for the client. | How the closure changes the plan is left in comparison tables; no short written summary tells the client what to do differently. | How the plan changes under the bridge closure is left in tables of differences, with no short plain-language explanation for the client. |
| Why this grade | I reran the program and it gave the same costs, including \$8,803 for the closure. The viscosity rule is well supported by the lab trials, the firm's standard is met, and the program handles bad data sensibly. | I ran the program and it reproduced both costs in ten seconds. It follows the client's rules and house standard, handles bad data sensibly, and gives plans the plant can act on. Only a plain-language summary is missing. | I reran the program and got the same costs, including \$8,803 for the closure. The viscosity rule fits the lab trials, the rules are modelled correctly, and bad data is caught. Only a plain-words summary is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the program and got the same two costs in seconds, with every check passed. The documents follow the house standard. The slightly high late-shipping figure and the doubled letter change no decision.
- **Nothing** (counts). I ran the program on the client's data and it gave the same costs for both cases, with every check passing. The slightly high on-time figure and the doubled symbol change no decision.
- **Nothing**. I ran the program on the client's data and got the same costs for both cases, with every check passed. The slightly high side figure in the message and the doubled letter change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says shipping every order on time in the base case would cost about \$5,600 more. Re-solving the model with no late tons gives about \$5,400 (\$5,435). Shipping a little late is still cheaper. *(fact or figure)*
2. The formulation document uses the letter u both as a week counter and as the line hours available, and both appear in one formula in section 4.5. Each should have its own letter, though the subscripts show which is meant. *(wording)*

The verdict: The model, program and results are sound: rerunning the program reproduces both plans and the \$8,803 cost of closing the bridge. The only flaws are a slightly overstated side figure in the message and one letter used for two things in the document.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It solves both cases to proven lowest cost, with a well-evidenced viscosity rule and separate checks that confirm every plan. | The model is correct, solves both cases to proven optimality in seconds, and reproduces its reported costs when the program is rerun. | A correct model solved to proven optimum, with a well-supported viscosity rule, independent checks and a program that reruns cleanly on the client's workbook. |
| What holds it back | The message overstates the cost of shipping everything on time by about \$165, and one symbol is used for two things. | The cover message slightly misstates the cost of shipping everything on time, and one symbol in the formulation is used for two things. | Equations are typed as plain text with one letter used twice, and the message's on-time shipping cost is slightly off. |
| Why this grade | The program ran first time and reproduced both costs in seconds. The document follows the firm's standard closely, the plans are usable, and the advice on starting with the closure plan goes beyond the request. Only trivial slips remain. | The program runs on the client's file and gives the stated costs. The document follows the firm's standard, the blending rule is backed by lab data, and the advice on when to prepare is useful. Only trivial slips. | I reran the program and got the same two costs in seconds. It follows the house standard closely, explains what the bridge closure changes, and adds useful advice for the meeting. The only slips found are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote a separate MILP from the workbook and solved it with HiGHS: base \$1,683,282 and closure \$1,692,086. This matches the submitted \$1,683,281.88 and \$1,692,085.03 within solver gap.
- Ran dcc\_blend\_planner.py on the client workbook. It reproduced both costs, node counts, 784 variables, 1,023 constraints, 4-5 s run times and all checks passed.
- Read equations (1)-(27) and the big-M formulas against the site visit record and the code. They agree: moisture, recovery, washed-clay weights, 10% of dry feed, one-week draining, late charge and end-stock rules.
- Recalculated all 21 valid trial blends under the four viscosity rules. Tables 5 and 6 are correct, as are the 0.2-point brightness and 0.7% fines differences.
- Solved the base case with the weighted-average viscosity rule: \$1,701,513, so the claimed \$18,231 extra is right.
- Re-solved the message's bridge-timing cases with weeks fixed: \$14,213, \$33,996, \$863 and \$1,890. All four match the table.
- Re-solved the closure case with no more late tons than the base case: \$34 more and 17 campaigns, as claimed.
- Re-solved the base case with no late tons allowed: \$5,435 more, not the \$5,600 stated.
- Ran the program on changed workbooks: horizon moved a week, Case 2 weeks not updated, overdue order, added crude, shorter horizon, empty Case 2, blank cell, tighter hours and infeasible data. It solved or stopped with a clear message each time and wrote no plan when infeasible.
- Looked at all the formulation document pages and the main results sheets. Nothing was cut off, overlapping or inconsistent with the text.

Inspector 2:

- Ran the submitted program on the client workbook: base \$1,683,281.88, closure \$1,692,085.03, zero gap, 114 and 360 nodes, 4 s and 5 s. These match the document, workbook and message.
- Wrote a separate HiGHS model from the site visit record and the data: base \$1,683,281.88, closure \$1,692,086.64 (within solver tolerance). The \$8,803 closure cost is confirmed.
- Read the plans in the results workbook against the rules (line hours, hoppers, 10% share, 450 t minimum, quality, leach, pad, silo, fleet, closure weeks, late tons): no violation found.
- Recomputed Tables 5 and 6 from the lab trial file: all four rules' viscosities and errors match, and the logarithmic rule is the right choice.
- Re-solved with the weighted-average viscosity rule: \$1,701,513, so the \$18,231 difference is right.
- Re-solved the closure case with late tons held to the base case: about \$34 more and 17 campaigns, as stated.
- Re-solved the four late-decision cases in the message: \$14,211, \$33,994, \$876 and \$1,931, matching the table.
- Re-solved the base case with no late tons allowed, in both models: \$1,688,716.81, which is \$5,435 more. The message says about \$5,600.
- Ran the program on changed workbooks: shifted horizon, overdue orders, empty Case 2 sheet, blank cell, text in a number cell, wrong week number, extra crude, extra case, 4 hoppers, zero-hour week, infeasible data. It solved or stopped with a clear message each time, and wrote no plan for an infeasible case.
- Checked the formulation against MS-03 and the code: equations, big-M formulas, and variable and constraint counts (784, 256 binary, 1,023) agree.
- Looked at the page images I opened of the document and workbook: nothing overlapping or cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base case minimum total cost is \$1,683,300 (best found about \$1,683,296; anything up to about \$1,683,465 is within the 0.01% gap). Confirmed by two separately written models, one reading the issued workbook.
   - The work **agrees**
2. Lavender Road closure case minimum total cost is about \$1,692,100 (up to about \$1,692,265 within the gap), so the closure costs about \$8,800 over the eight weeks, or roughly 0.5%.
   - The work **agrees**
3. Viscosity blends on a logarithmic scale: ln(blend) = sum of washed-clay share times ln(crude viscosity). It fits the 25 valid trial blends with an RMS error of about 1.6%, against about 37% for the weighted average and 11% for a cube-root rule. The limit becomes linear: sum over crudes of ln(visc\_i / limit\_g) times product tons &lt;= 0. Keeping the weighted average instead would raise the base cost to about \$1,701,500.
   - The work **agrees**
4. Total production is fixed by orders and silo stocks (firm orders + closing minimum - opening stock, at least cost): DC-88 6,440 t, DC-86 9,300 t, DC-84C 4,040 t, DC-82 8,170 t, 27,950 t in all. Processing cost is therefore \$1,159,235 in both cases. The three cancelled orders are left out.
   - The work **agrees**
5. Base case cost split (approximate): mining and haulage \$422,200 to \$422,800, processing \$1,159,235, leach chemical \$21,000 to \$21,700, wash-downs \$65,450 (17 campaigns), pad holding \$5,000, silo holding \$7,500 to \$8,100, late charges \$1,800 to \$2,100. Several campaign calendars lie within about \$100 of each other, so the weeks in which grades run may differ between correct answers.
   - The work **agrees**
6. In the closure case the plan hauls Lavender clay ahead in weeks 1 and 2, hauls about 14,600 wet t from the two Lavender pits instead of about 18,200, replaces it mainly with Brannen clay (about 7,500 wet t instead of 4,700), and roughly doubles leach chemical from about 19,000 lb to about 42,000 lb (about \$47,000). Mining and haulage cost falls by about \$18,000.
   - The work **agrees**
7. Late tons are small: the best plans leave 160 t of DC-84C late in week 1 and 40 t in week 4, sometimes with a few others, and all orders are shipped by the end of week 8.
   - The work **agrees**
8. Key linear forms: leach as total pounds in two steps per campaign (the gain falls with rate, so no binary is needed); minimum 10% share of dry feed by a big-M constraint tied to the crude-use binary; about 256 binaries for 7 crudes, 4 grades and 8 weeks.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
