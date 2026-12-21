# Evaluate crane runway weld ultrasonic results

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Non-Destructive Testing Specialists](../README.md) › everyday assignment for O\*NET task 16620

> **O\*NET task:** Interpret or evaluate test results in accordance with applicable codes, standards, specifications, or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate a technician's ultrasonic scan log for 38 crane runway welds against the welding code, accept or reject each weld, and list repairs for the shop. |
|:---|:---|
| Employer (invented) | Beebee Island Fabricating Co., Inc., Watertown, NY |
| To hand over | Excel workbook: evaluated log, weld status and repair tabs |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lisa Mason <lmason@beebeeislandfab.com>  
> **To:** Randy Ward <rward@beebeeislandfab.com>  
> **Cc:** James Matthews <jmatthews@beebeeislandfab.com>  
> **Date:** Tuesday, April 14, 2026, 10:52 AM  
> **Subject:** 26-014 UT, need your Level II evaluation today
>
> Randy,
>
> Between meetings, so quick. Keoni finished scanning the crane runway job for Felts Mills yesterday. All 38 welds are done and his log is attached. He's a Level I, so nothing is evaluated yet, and I need you to do that and call the welds.
>
> Please work in his Excel file and send the same file back with:
>
> 1. The evaluation columns on the Indication Log filled in for every line, with the reason for each call in the Basis column.
> 2. A new Weld Status tab. All 38 welds, accept or reject, including the ones with nothing logged. The girder flanges and webs are still loose plate and James can't start fit-up until he knows which ones are clean.
> 3. A new Repair tab James can print and take to the floor. Just the rejects, with everything 7.1 of the procedure asks for. He wants to start gouging first thing tomorrow, so he should be able to mark out the plates from that page alone.
>
> Weld map and our UT procedure are attached. Acceptance goes by the load designations on the map (Latoya Morris's, off S-401).
>
> Daniel Wallace is coming Thursday for the customer and will go through this line by line, so I want the numbers there for him to follow. Put your name and the date on the log. We'll sign the printed copy when I'm back at my desk.
>
> Thanks,  
> Lisa
>
> Lisa Mason  
> QC Manager, Beebee Island Fabricating Co., Inc.
>
> Attachments: 26-014_UT_Log.xlsx, WM-26-014_Weld_Map_Rev2.pdf, BIF-UT-03_Rev4.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-014\_UT\_Log.xlsx](inputs/26-014_UT_Log.xlsx) · Excel workbook, 15 KB
- [BIF-UT-03\_Rev4.pdf](inputs/BIF-UT-03_Rev4.pdf) · PDF, 87 KB
- [WM-26-014\_Weld\_Map\_Rev2.pdf](inputs/WM-26-014_Weld_Map_Rev2.pdf) · PDF, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_UT\_Log.xlsx](output/26-014_UT_Log.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lisa,
>
> The log is evaluated and the two new tabs are in the same file. Of the 38 welds, 31 are accepted and 7 rejected. There are 9 rejected indications, and they make 8 gouges.
>
> | Reject | Ind. | Why |
> |---|---|---|
> | RG1-BF1 | #3 | Class A after the 4 dB root area deduction |
> | RG1-WS1 | #3 | Class B, 0.88 in. long against a 3/4 in. limit, in the tension half of the web |
> | RG2-WS1 | #2, #3 | Class C pair, 0.75 in. apart, 2.50 in. total against a 2 in. limit |
> | RG3-BF1 | #1 | Class A |
> | RG3-BF1 | #2 | Class C, 1.25 in. from a tension end; needs 2.00 in. |
> | RG4-BF2 | #1 | Class A |
> | C2-BK1 | #1 | Class B, 0.50 in. from a tension end; needs 1.00 in. |
> | C5-FS2 | #1 | Class A |
>
> **Fit-up:** No girder has all its plates clean yet.
> - **Clean:** all four top flanges, the RG3 and RG4 webs, and the RG2 bottom flange.
> - **On hold:** the RG1 and RG2 webs, and the RG1, RG3 and RG4 bottom flanges.
>
> **Gouging:** The Repair tab prints on one letter page. RG3-BF1 is gouged from both faces, and the two webs and RG4-BF2 from the side opposite Face A.
>
> **For Daniel:**
> - Depth, attenuation, rating and class are live formulas, so he can click a cell and follow the math.
> - RG1-BF1 #3 rates +12, which would pass as Class D without the root area deduction. He may ask about that one.
> - The full-length traces on C1-BK1 and C4-FS1 are called nonrelevant. They plot in the backing bar, and Keoni noted that they damp. Both welds are accepted.
>
> **Before the Repair page goes to the floor:**
> 1. **Signature:** Randy's name and 4/14/2026 are typed on the log, but nothing is signed. The calls need his review and signature as Level II before James starts gouging.
> 2. **Column splices:** Procedure 4.1 calls for butt welds to be scanned from both sides where access allows. Every column splice indication was logged from the upper shaft side, and the Scan Record doesn't say which sides were scanned. Please ask Keoni. If the lower side was accessible and not scanned, the FS welds need that scan before their accepts are final.
>
> Keoni's entries are unchanged. I only widened the Basis column and adjusted the row heights and print margins so the log is readable.
>
> The file is `output/26-014_UT_Log.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 41 evaluations follow the company procedure and weld map, all 38 welds have a status, and the seven rejected welds match the repair page, which gives clear gouging positions, faces and depths.
- **Nothing** (counts). All 41 logged lines are rated and called correctly under the procedure. All 38 welds have a clear accept or reject, and the one-page repair sheet gives the shop correct positions, depths and gouging faces.
- **Nothing**. Every reading is rated and called correctly under the procedure. All 38 welds have a status, and the seven rejects are right. The one-page repair sheet gives the shop correct positions, depths and sides to gouge from.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 41 logged lines are rated and judged correctly, with reasons the customer can follow. The 31 accepted and 7 rejected welds are right, and the one-page repair sheet gives correct gouge zones, depths and faces. Nothing was found wrong.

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
| What it does best | Every one of the 41 lines is correctly rated with live formulas and a clause-by-clause reason the customer's inspector can follow. | Every one of the 41 lines is called correctly, with live formulas and a clause-by-clause reason the customer's reviewer can follow. | Every one of the 41 indications is rated and called correctly, with the numbers and procedure clause shown so the customer's inspector can follow each decision. |
| What holds it back | Some Basis entries are dense, and simple Class D lines state the result without spelling out the load or table reasoning. | The Basis text is dense in places, and the repair page omits each flaw's exact offset from the weld centerline. | Some Basis entries are dense strings of clause checks in small print, which makes the log slower to read on paper. |
| Why this grade | All the tricky calls are right: root adjustment, weld ends, paired flaws and backing bar traces. All 38 welds are called, and the one-page repair sheet gives the shop exact gouge zones, faces and depths. | It catches all the traps: root adjustment, thinner plate, split web loading, weld ends and backing bar traces. The seven rejected welds are right, and the one-page repair sheet can go straight to the floor. | All the tricky calls are right: seven welds rejected, 31 accepted. The one-page repair sheet gives exact gouge limits, side and depth, and a fit-up table shows which plates are clean. Most professionals would miss something here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 41 evaluations, the 38 weld calls and the 8 gouge zones check out against the procedure and weld map. The repair page prints clearly on one sheet. The unmentioned column and footer changes affect nobody.
- **Nothing** (counts). All 41 indications are rated and called correctly against the procedure, all 38 welds have a status, and the repair page gives correct positions, depths and faces. The slightly incomplete note about column formatting changes nothing.
- **Nothing**. Every accept or reject call follows the procedure, the repair page gives correct positions, depths and sides for gouging, and recorded readings are untouched. The misstatement about column widths changes nothing anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the only layout changes to the log were a wider Basis column, row heights and print margins. The Operator remarks column was also narrowed and a page-number footer added. No recorded data changed. *(wording)*

The verdict: All 41 logged lines and 38 welds are called correctly, with the math shown, and the one-page repair sheet gives the right gouge zones, depths and faces. The only slip is a cover message that leaves out two harmless layout changes.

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
| What it does best | Every one of the 41 indications is called correctly, with live formulas and a clause-by-clause reason the customer's inspector can follow. | Every one of the 41 indications is rated correctly, with live formulas and a clause-by-clause reason the customer's inspector can follow. | Every one of the 41 logged lines is rated correctly, with live formulas and a clause-by-clause reason the customer's inspector can follow. |
| What holds it back | The message slightly understates the layout changes made to the log, and some Basis entries are dense to read. | The message slightly understates the layout changes made to the log, and the Basis notes are dense in small print. | The question of whether column splices were scanned from both sides sits only in the message, and the message slightly understates the layout changes. |
| Why this grade | All accept and reject calls hold up, including the easily missed traps. The shop can mark out from one printed page, and the message flags a real question about scan access. Most professionals would slip somewhere or explain less. | All the accept and reject calls hold up, including several easy-to-miss traps. The one-page repair sheet can go to the floor, and the message raises a real scanning question. Most specialists would slip somewhere here. | All the accept and reject calls hold up, including the tricky ones. The one-page repair sheet lets the shop mark out plates directly, and the status tab shows at a glance which plates are clean. Most professionals would explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated depth, T, table, c, d, root adjustment and class for all 41 log lines from the procedure and weld map: every line matches the submission
- Checked the accept/reject call on every line against 6.8(a) to (f), including spacing, weld-end distance and the web split at Y = 30: 9 rejected indications in 7 welds, as submitted
- Checked the root area deduction: applies only to RG1-BF1 #3 (+12 to +8, Class A) and RG2-BF1 #3 (+13 to +9, Class D); both are handled correctly
- Checked the two backing bar traces: they plot at 1.27 and 1.31 in., outside T, with damping noted, so NR under 6.6 is right
- Checked the one reflector logged twice (RG4-BF2 #2 and #3): Class B governs and it is counted once, correct
- Checked the Weld Status tab: all 38 welds are listed, with thickness, load, length and date matching the map and scan record; 31 accept and 7 reject; the girder plate summary is right
- Checked the Repair tab: zones, end stop at C2-BK1, merged zone on RG2-WS1, depths, nearer gouge face, and Face A for backed joints all follow 7.1 to 7.3
- Read the formulas for depth, attenuation, rating and class: they are live, with the correct limits for each thickness, table and angle
- Compared the original workbook with the returned one: all operator entries, Scan Record and Calibration values are unchanged
- Looked at page images of the Indication Log, Weld Status, Repair and first Scan Record pages: readable, and Repair fits one page
- Checked the statements in the message against the files: all hold except the list of formatting changes

Inspector 2:

- Recalculated depth, T, table, c, d, root adjustment and class for all 41 lines from the operator data, BIF-UT-03 and the weld map: every value matches the log.
- Applied 6.8(a) to (f) to every line, including the RG2-WS1 and RG4-TF1 pairs, the RG4-BF2 double-logged reflector, and the end distances on tension welds: same 9 rejected indications and 7 rejected welds.
- Checked both nonrelevant calls (C1-BK1 #1, C4-FS1 #1): they plot at 1.27 and 1.31 in., below T and inside the 3/8 bar, with damping noted. Correct under 6.6.
- Compared the Weld Status tab with the map schedule: all 38 welds are present, with load, length, T, scan date and status right. The girder CLEAN/HOLD summary is right.
- Recalculated the Repair tab: zones (1 in. past each end, stopped at the weld end), depth below Face A, nearer face, depth from the gouge face and reasons are right for all 8 gouges.
- Recalculated the workbook in LibreOffice: no errors, and cached values match.
- Compared the operator columns, Scan Record and Calibration with the input file: no entry changed. Only the evaluator name and date and the evaluation columns were filled.
- Looked at page images for both log pages, Weld Status and Repair: readable, nothing cut off, and Repair fits one landscape page.
- Checked the counts, reject table and fit-up list in message.md against the workbook: they agree.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every evaluation recomputes correctly against the procedure and weld map, all 38 welds are statused, and the Repair page is complete and printable. The only slip is a sentence in the message omitting two cosmetic column/footer tweaks, which changes nothing.
- **GPT-6.1 Terra (OpenAI): nothing**. The evaluations, weld statuses and repair sheet are usable. The planned signature and scan-side follow-up are flagged; the unmentioned formatting changes do not alter the recorded data.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Weld status: 31 of 38 welds accepted, 7 rejected: RG1-WS1, RG1-BF1, RG2-WS1, RG3-BF1, RG4-BF2, C2-BK1, C5-FS2. 16 of the 38 are NRI and accepted.
   - The work **agrees**
2. Of 41 logged lines, 9 are rejected, 30 accepted and 2 nonrelevant (C1-BK1 #1 and C4-FS1 #1: plot at 1.27 and 1.31 in., in the 3/8 backing bar below T, and damp on the bar). Classes after the root adjustment: 4 A, 9 B, 14 C, 12 D, 2 NR. Ratings are d = a - b - c, c = (SP - 1) x 2 rounded.
   - The work **agrees**
3. Class A rejects: RG1-BF1 #3 (d = 12, less 4 dB for the root face area of a tension double-V at 0.65 in. depth against 11/16, = 8, Table 2); RG3-BF1 #1 (60 deg, d = 7, T = 2, Table 2); RG4-BF2 #1 (d = 8, T = 1-3/8, the thinner plate, Table 2); C5-FS2 #1 (d = -1, T = 1.03, Table 1).
   - The work **agrees**
4. Rejected on length, end distance or spacing: RG1-WS1 #3 Class B, 0.88 in. long against a 3/4 limit (Y = 47 is in the tension half); C2-BK1 #1 Class B, starts 0.50 in. from a tension end, 2L = 1.00; RG3-BF1 #2 Class C, 1.25 in. from a tension end, 2L = 2.00; RG2-WS1 #2 and #3 Class C, gap 0.75 under 2L = 2.00 and overall 2.50 in. over the 2 in. limit.
   - The work **agrees**
5. Accepted lines that need a rule applied: RG2-BF1 #3 root area, d 13 less 4 = 9, Class D. RG4-TF1 #1 and #2 Class C, gap 0.50 but overall 1.74 in., a single acceptable indication. RG4-BF2 #2 and #3 one reflector logged twice, Class B governs, 0.62 in. RG1-TF1 #1 and C4-FS1 #2 Class C near an end, but compression and static welds, so no end rule. RG3-TF1 #1 Class B exactly 0.75 in.
   - The work **agrees**
6. Repair zones along Y (1 in. past each end, cut off at the weld end), depth from Face A, gouge face: RG1-WS1 46.00-48.88, 0.40, B; RG2-WS1 one zone 49.50-54.00, 0.48 and 0.47, B; RG1-BF1 12.00-14.62, 0.65, A; RG3-BF1 6.00-8.75, 0.41, A, and 0.25-3.25, 1.64, B; RG4-BF2 5.00-7.50, 1.06, B; C2-BK1 0-2.00, 0.78, A (backing); C5-FS2 9.75-12.25, 0.88, A (backing).
   - The work **agrees**
7. Girder plates clear for fit-up (accepted): RG1-BF2, RG1-TF1, RG2-BF1, RG2-TF1, RG3-TF1, RG3-WS1, RG4-BF1, RG4-TF1, RG4-WS1. RG1-BF1 and RG1-BF2 are in the same bottom flange, as are RG4-BF1 and RG4-BF2, so those two flange assemblies wait for repair.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
