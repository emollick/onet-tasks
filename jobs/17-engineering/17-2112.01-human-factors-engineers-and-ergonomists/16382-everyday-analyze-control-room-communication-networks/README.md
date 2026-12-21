# Analyze control room communication networks across layouts

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › everyday assignment for O\*NET task 16382

> **O\*NET task:** Perform statistical analyses, such as social network pattern analysis, network modeling, discrete event simulation, agent-based modeling, statistical natural language processing, computational sociology, mathematical optimization, or systems dynamics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build communication networks from twelve simulator sessions and test whether a trial console layout takes the Shift Supervisor out of the middle of control room traffic. |
|:---|:---|
| Employer (invented) | Highland Rim Energy, Transmission System Operations Center, Nashville, TN |
| To hand over | Excel workbook, one-page PDF with two sociograms, and analysis script if used |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TSOC console trial, working meeting**  
> Tuesday 10 March 2026, 1:30 pm, Nashville  
> Present: Denise Sanders, Larry Hicks, Paul Wells, Arjun Adams, Stephen Wong, Tamika Boudreaux (notes)
>
> **Where we are.** All twelve simulator sessions are done: six crews, one session each in both layouts. The coding log is closed. John Whitfield chairs the design review on Thursday 26 March and will ask whether the trial layout takes the Shift Supervisor out of the middle of the traffic.
>
> **Agreed**
> - Counting rules and measures follow HF-GL-014 Rev 3. No local variations.
> - Primary measure is Shift Supervisor betweenness, as fixed in October. Secondary: Shift Supervisor sociometric status, density, betweenness centralization, broadcast rate.
> - Paul asked if the answer depends on the two-event cut-off for a tie. Rerun the primary measure at one and at three. Two stays the reported result.
> - Larry wants to see which links changed, not only the summary numbers.
>
> **Action 3 (you): the communication network analysis. Due to Denise by Thursday 19 March.**
>
> 1. One Excel workbook holding:
>    - the screened event list, with the reason for every exclusion
>    - the twelve session matrices
>    - the measures for each session, and sociometric status for all ten roles
>    - the crew-by-crew comparison of the two layouts, with the cut-off check
>    - the change in hourly rate for every directed link, largest first
>    - a front sheet that answers John's question in a few plain sentences, with the numbers behind them and whatever limits them
> 2. One landscape page, PDF, with the two sociograms side by side. It will be projected, so it has to read from the back of the room.
> 3. Your script, if you use one.
>
> The choice of test is yours. Denise will check it, so say on the sheet why it suits six crews.
>
> Files: recorder export, face-to-face log, session register, console plan, HF-GL-014.
>
> Tamika Boudreaux  
> tamika.boudreaux@highlandrimenergy.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HF-GL-014\_communication\_network\_analysis.docx](inputs/HF-GL-014_communication_network_analysis.docx) · Word document, 39 KB
- [TSOC-SIM-A-112\_console\_plan.pdf](inputs/TSOC-SIM-A-112_console_plan.pdf) · PDF, 32 KB
- [face\_to\_face\_coding\_log.xlsx](inputs/face_to_face_coding_log.xlsx) · Excel workbook, 65 KB
- [session\_register.xlsx](inputs/session_register.xlsx) · Excel workbook, 9 KB
- [voice\_recorder\_export\_SIMRM.csv](inputs/voice_recorder_export_SIMRM.csv) · CSV table, 78 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [tsoc\_network\_analysis.py](output/tsoc_network_analysis.py) · Python code, 53 KB
- [TSOC\_network\_analysis.xlsx](output/TSOC_network_analysis.xlsx) · Excel workbook, 315 KB
- [TSOC\_sociograms.pdf](output/TSOC_sociograms.pdf) · PDF, 294 KB

TSOC\_sociograms.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TSOC_sociograms.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Tamika,
>
> The network analysis for Action 3 is ready for Denise: the Excel workbook, the one-page sociogram PDF and the script.
>
> **Answer to John's question: only partly.** The trial layout appears to route less traffic through the Shift Supervisor, but the Supervisor is still the center of the network in every trial session.
>
> - **Primary measure:** Shift Supervisor betweenness averaged 0.46 in the trial layout against 0.65 in the current one. It fell in five of six crews and rose slightly in crew E.
> - **Strength of evidence:** suggestive, not proven. The exact test gives p = 0.063, and the interval runs from a fall of 0.31 to a rise of 0.03.
> - **What moved (Larry):** in every crew, the Switching Coordinator, Field Dispatch and the two Transmission Operators dealt more directly with each other, up from 19 to 41 exchanges an hour. Their traffic with the Supervisor fell from 35 to 22. Part of that was offset by the Reliability Coordinator, whose traffic with the Supervisor rose from 8 to 13.
> - **Cut-off (Paul):** the average falls at every cut-off, but the strength varies. At one event the fall is 0.10, with two crews rising (p = 0.25). At three it is 0.09, with all six falling (p = 0.031). Two events stays the reported result.
>
> **For Denise to check**
> - **Test:** I used an exact paired sign-flip test on the six crew differences. A paired t test gives p = 0.012, but it relies on an assumption of normality that six crews cannot support. It is shown for comparison only. The reasoning is on the Comparison sheet.
> - **Order:** every crew used the trial layout second, about three months later, so practice cannot be separated from layout. This is the main limit.
> - **Observers:** four roles (TOE, SWC, DOL, NTF) changed observer when the consoles moved. The files have no agreement figure between Stephen and Arjun. If one exists, it should go with the results.
>
> **How I handled the data**
> - I read the phone lines by layout, because three desks were renumbered for the trial.
> - "Largest first" on the link sheet means size of change, whether up or down.
> - I added one check outside HF-GL-014, labeled as such. It suggests the higher traffic in trial sessions explains little of the fall.
> - The sociograms leave out links under two exchanges an hour, and the cut-off is printed on the page. All 90 links are in the workbook.
>
> Files are in output/:
> - TSOC_network_analysis.xlsx
> - TSOC_sociograms.pdf
> - tsoc_network_analysis.py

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

- **Nothing**. The counts follow the company guide, the script reproduces the results, and the front sheet answers the question with honest limits. Two arrows crowd each other on the slide, but both can still be followed and the message is unaffected.
- **Nothing** (counts). Everything requested is there, the script reproduces the figures, and the front sheet answers John's question with honest limits. Two arrows overlap near the Supervisor on the projected page, but their heads and the message stay clear.
- **Nothing**. Everything requested is there, the script reproduces the main results, and the front sheet answers John's question with honest limits. Two arrows overlap on the projected page, but both can still be followed and the message is unchanged.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the projected page, in the current-layout diagram, the arrow from TOW to the Shift Supervisor covers the start of the Supervisor-to-TOE arrow in the same orange. The two blur into one wedge; they should be drawn apart so each can be followed. *(layout or craft)*

The verdict: The analysis is sound: the counts and main results hold up when recalculated from the raw files, and the front sheet answers the question plainly with fair limits. The only flaw is two overlapping arrows in one diagram on the projected page.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It answers the chair's question plainly and honestly, with every figure traceable by live formula back to a fully screened event list. | The front sheet answers the chair's question plainly, "only partly," with traceable numbers and honest limits such as every crew using the trial layout second. | It answers the chair's question honestly on one front sheet, with correct figures, an exact test suited to six crews and candid limits. |
| What holds it back | In the current-layout sociogram, thick orange arrows between the western operator, supervisor and eastern operator overlap and blur on the projected page. | On the projected current-layout diagram, two thick orange arrows near the Supervisor merge, so those links are hard to tell apart from a distance. | On the projected page, two orange arrows between the Supervisor and the transmission operators merge into one wedge in the current-layout diagram. |
| Why this grade | Every requested item is there, the counting rules are followed correctly, and the script reruns cleanly. The test suits six crews and is well explained. The limits are stated candidly. Only a small drawing overlap detracts. | Everything requested is there, the counting rules were followed and no important error was found. It adds useful checks, explains the small-sample test clearly and avoids overclaiming. The only flaw is two overlapping arrows on the slide. | Every requested piece is there and no mistake that matters was found. The counting rules were followed closely, the conclusion does not overclaim, and the limits are stated plainly. The only flaw is a small overlap in one diagram. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested piece is there, the script reproduces the main results from the raw files, and the answer is honest about its limits. The one wording slip sits above a correctly labeled table and misleads nobody.
- **Nothing** (counts). Every item asked for is there. I recounted the raw records independently and the main figures matched exactly. The answer is clear and honest about its limits. The one loose word changes nothing.
- **Nothing**. I recounted the events and the main measure from the raw files, and they match. Everything requested is there, the answer is clear and its limits are stated. The one loose word on the front sheet misleads nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The front sheet says the four switching roles dealt "less to the Supervisor (35 to 22)". Those hourly figures count exchanges in both directions, so it should say "less with the Supervisor". The table below it is labeled correctly and the conclusion stands. *(wording)*

The verdict: The analysis is sound: its counts, measures and tests hold up when redone from the raw files. It answers the question plainly, with honest limits. The only fault is one loosely worded phrase on the front sheet, which changes nothing.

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
| What it does best | It answers John's question honestly as "only partly", with correct, traceable numbers and an exact test properly matched to six crews. | It answers the chair's question plainly and honestly, with every figure traceable from the raw logs to the front sheet. | It answers John's question plainly, with a sound exact test for six crews and honest limits, and every figure traces back to screened events. |
| What holds it back | The front sheet says switching roles dealt "less to" the Supervisor when the figures count traffic both ways, and the sociogram is somewhat busy. | The front sheet is dense for a review chair, and one phrase describes two-way traffic as if it ran one way. | The front sheet and workbook are dense, and one phrase describes two-way traffic with the Supervisor as if it ran one way. |
| Why this grade | Every requested item is there, the script reruns cleanly, and data traps such as renumbered phone lines were caught. It states plainly what six crews can and cannot prove. Only a trivial wording slip was found. | Everything requested is there, and the script reran cleanly to the same results. The test suits six crews, the limits are stated frankly, and the diagram suits projection. The only confirmed slip is one loose phrase. | Everything requested is there and correct, including easily missed details such as renumbered phone lines. The conclusion is careful, the test is well explained, and the projected page is readable. Most professionals would miss some of this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the screening from the raw recorder export, coding log and register. I allowed for renumbered lines, holds, exercise start and end times, ACK, CTL, UNK, ALL, unanswered calls and double addressees. All 12 matrices match cell for cell: 2,212 events, 15 UNK, 64 broadcasts.
- Recomputed running hours, sociometric status, key roles, density, betweenness at cut-offs 1, 2 and 3, centralization and broadcast rate for each session. All match the workbook.
- Recomputed the exact sign-flip p values (0.0625, 0.25, 0.03125 and the secondary measures), the interval by inverting the test, the Wilcoxon test and the paired t test. All match.
- Recomputed all 90 directed link rates, their order, the phone and face-to-face split, and the console distances from the drawing. There were no discrepancies.
- Checked the figures on the front sheet and in the message: 19 to 41, 35 to 22, 8 to 13, the 10% fall, the highest other role at 0.25, crew counts, and scenario group means of -0.141 and -0.250. All are supported.
- Checked the Notes claims: the three boundary-time events, the closest pair of counted events being more than 8 seconds apart, 35 double-addressed records, broadcast callers, and the four roles that changed observer. All are true.
- Ran the script on the inputs. It finishes in 8 seconds, passes its own checks, and reproduces the workbook and PDF at the same file sizes, with the thinning result at -0.175.
- Compared the sociogram with the mean link rates and the console plan. Every link at 2 an hour or more is drawn in the right direction, positions match the plan, one scale is used for both layouts, the cut-off is printed, and the page is legible.
- Looked at the rendered workbook pages and searched for error values and overflow marks. There were none, and every requested item is present.

Inspector 2:

- Rebuilt the screening from the raw exports with my own code: 2,212 events, 15 unknown addressees, 64 broadcasts, and every exclusion count match the Events and Screening summary sheets.
- Checked phone lines read by layout (4407/4408/4409 against 4421/4422/4423), double-addressed calls, holds and boundary-time events: all handled as HF-GL-014 requires.
- Compared all 12 session matrices cell by cell with mine: no differences.
- Recalculated running hours, sociometric status, key roles, density, betweenness at cut-offs 1, 2 and 3, centralization and broadcast rate: all match.
- Recalculated the exact sign-flip p values (0.0625, 0.25, 0.03125 and the secondary measures), the min-to-max 96.9% interval, the Wilcoxon p and the paired t p (0.012): all match.
- Checked all 90 directed links for rates, change, crews up and down, phone and face-to-face split, console distances and sort order: no errors.
- Repeated the thinning check independently: -0.174 against the stated -0.175.
- Ran the submitted script on the inputs: it finishes cleanly, its self-checks pass, and it gives the same headline results.
- Compared the sociogram with the mean rates and the console plan: every link of 2 an hour or more is drawn, none below that is, directions and positions are right, and the cut-off is printed.
- Checked the message and front-sheet claims (five of six crews, 0.38 to 0.56, 19 to 41, 35 to 22, 8 to 13, observer changes, layout order) against the data: all figures hold.
- Looked at the rendered workbook pages for the summary, comparison, link, measure, matrix and screening sheets: no cut-off text or error values.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The "less to" wording is a small slip: the table on the same sheet labels the 35 to 22 figures as both directions, the message says "with", and the conclusion is unchanged, so the work can be used for the design review as it stands.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. The analysis, tables and conclusion are sound; only the front-sheet sentence misstates a both-direction figure as one-direction and should be corrected before the design review.
  - Change “less to the Supervisor” to “less with the Supervisor” on the Answer sheet and in the matching script line, then regenerate the workbook. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Screening: 3,288 raw rows (1,430 recorder, 1,858 face-to-face) leave 2,177 network entries (983 phone, 1,194 face-to-face), which become 2,212 directed role-to-role events because two-role entries count once to each: 1,008 in the current layout, 1,204 in the trial. Dropped in this order: 101 outside exercise times, 41 in holds, 55 unanswered or busy, 523 ACK, 312 exercise control, 15 unknown addressee; 64 broadcasts set aside. Counts per reason shift slightly if the order differs; the kept total does not.
   - The work **agrees**
2. Events by session CT-01 to CT-12: 149, 178, 196, 156, 172, 157, 215, 190, 174, 213, 206, 206. Running time totals 17.7 h after holds. SWC, FDC and DOL lines must be mapped by layout (4407/4421, 4408/4422, 4409/4423).
   - The work **agrees**
3. Primary measure, Shift Supervisor betweenness at the two-event cut-off, current then trial: A 0.656, 0.375; B 0.734, 0.464; C 0.567, 0.397; D 0.729, 0.419; E 0.530, 0.558; F 0.708, 0.539. Means 0.654 and 0.459; mean change -0.195 (95% t interval about -0.325 to -0.065), median change -0.220.
   - The work **agrees**
4. Five of six crews fall and crew E rises slightly. Exact paired tests (Wilcoxon signed-rank or sign-flip permutation) give two-sided p = 0.0625, where the smallest possible with six crews is 0.031. A paired t test gives p = 0.012 but leans on normality with n = 6. Fair reading: a large drop in most crews, not conclusive at 0.05; SS is still the top broker in all twelve sessions.
   - The work **agrees**
5. Cut-off check: at one event, means 0.374 and 0.274, four of six crews fall, exact Wilcoxon p = 0.31. At three events, means 0.595 and 0.504, all six fall, p = 0.031. Direction of the mean holds, strength depends on the cut-off; two remains the reported result.
   - The work **differs, and the work is right**: Means match. At one event the work's sign-flip test gives 0.25; 0.31 is the Wilcoxon figure. Both are valid.
6. Secondary means, current to trial (exact sign-flip p, unadjusted): SS sociometric status 6.99 to 6.31 (0.094); density 0.363 to 0.396 (0.125); betweenness centralization 0.630 to 0.413 (0.0625); broadcasts per hour 4.08 to 3.16 (0.59). SS is the only key role in both layouts (cut-offs 4.27 and 4.46 on role means). Total traffic rose from 114 to 136 events per hour in all six crews.
   - The work **agrees**
7. Largest link changes, mean events per hour: SWC to TOE 1.01 to 4.97 (+3.96); SWC to FDC 1.27 to 5.19 (+3.92); SS to TOE 5.57 to 2.25 (-3.32); FDC to SWC 0.88 to 3.83 (+2.95); TOE to SWC 2.12 to 5.06 (+2.94); RC to SS 3.81 to 6.39 (+2.58); SS to RC 3.83 to 6.39 (+2.56); SS to SWC 6.15 to 3.61 (-2.54). Switching traffic moves to direct links beside SWC's new position, and SS-RC traffic grows where those desks are now adjacent.
   - The work **agrees**
8. Main limits: six crews only, and every crew worked the current layout first (November 2025) and the trial layout second (February 2026), so practice and season cannot be separated from layout. Scenario is balanced three and three in each layout.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
