# Interpret leak-off test and set rig limits

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › everyday assignment for O\*NET task 3591

> **O\*NET task:** Interpret drilling and testing information for personnel.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret a casing shoe leak-off test and turn it into a calculation workbook and a rig-floor limits sheet for the crews drilling the next hole section. |
|:---|:---|
| Employer (invented) | Coral Atlantic Energy, Inc., Miami, FL |
| To hand over | Excel workbook and two-sided rig-floor sheet (PDF) |
| Time a person needs from scratch | **8.5 hours** (three estimates: 8, 8.5, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Drummond, Drilling Engineering Manager <mary.drummond@coralatlanticenergy.com>  
> **To:** Michelle Shaw, Drilling Engineer <michelle.shaw@coralatlanticenergy.com>  
> **Cc:** Duane Riley; Dmitri Rose  
> **Date:** Friday, December 11, 2026, 8:10 AM  
> **Subject:** Trahan 22 No. 1: leak-off test, and a limits sheet for the crews
>
> Good morning Michelle,
>
> Thank you again for staying on top of the casing job last week. Duane's crew drilled out the 9-5/8" shoe yesterday and ran the leak-off test. The numbers are in from Teche, and I'd love for you to take it from here.
>
> Two things, please:
>
> 1. **A workbook (.xlsx)** with your interpretation of the test, including the plot and your pick, and the limits that follow from it for the 8-1/2" hole: MAASP by mud weight, ECD and pore pressure margins, and kick tolerance for each interval in the program. Use the program mud weights and our standard. Julia's kick tolerance figures assumed a 16.8 ppg shoe, so they need re-running on what we actually got. Live formulas, please, so we can change a mud weight later.
>
> 2. **A rig-floor sheet (PDF, Letter, two sides at most)** for the drillers, toolpushers, mud engineer and mud loggers. It should tell them what the test showed, what the limits are at each stage of the section by measured depth, and what they should watch for and do. Duane will tape it up in the doghouse and talk both crews through it at the pre-section meeting, Saturday at 2:00 PM. Most of them will never open the workbook, so the sheet has to stand on its own.
>
> If kick tolerance drops under our minimum anywhere before TD, show the hold point clearly on the sheet. Duane and I will settle what happens beyond it, so you don't need to design a way around it.
>
> The test data, Duane's daily report, the program section, the surveys and the standard are attached. I'd like to send the sheet out to the rig this evening.
>
> Thanks so much. I know the crews will appreciate having this in plain terms.
>
> Warmly,  
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAE-DR-STD-014\_Rev5\_shoe\_tests\_kick\_tolerance.pdf](inputs/CAE-DR-STD-014_Rev5_shoe_tests_kick_tolerance.pdf) · PDF, 6 KB
- [TPC-LFT-261210-0417\_casing\_test\_and\_LOT.xlsx](inputs/TPC-LFT-261210-0417_casing_test_and_LOT.xlsx) · Excel workbook, 10 KB
- [Trahan22-1\_DDR\_036\_2026-12-10.pdf](inputs/Trahan22-1_DDR_036_2026-12-10.pdf) · PDF, 5 KB
- [Trahan22-1\_Drilling\_Program\_Rev2\_Sec7.docx](inputs/Trahan22-1_Drilling_Program_Rev2_Sec7.docx) · Word document, 98 KB
- [Trahan22-1\_surveys\_and\_plan.csv](inputs/Trahan22-1_surveys_and_plan.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Trahan22-1\_Rig\_Floor\_Sheet\_8.5in\_Hole.pdf](output/Trahan22-1_Rig_Floor_Sheet_8.5in_Hole.pdf) · PDF, 142 KB
- [Trahan22-1\_Shoe\_Test\_and\_Limits.xlsx](output/Trahan22-1_Shoe_Test_and_Limits.xlsx) · Excel workbook, 57 KB

Trahan22-1\_Rig\_Floor\_Sheet\_8.5in\_Hole.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Trahan22-1_Rig_Floor_Sheet_8.5in_Hole.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Trahan22-1_Rig_Floor_Sheet_8.5in_Hole.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Mary,
>
> The limits workbook and the two-sided rig-floor sheet are ready. The shoe tested at 16.3 ppg. That is enough to start the section, but not to reach TD under our kick tolerance rule. **There is a hold point at 14,300 ft MD with 14.6 ppg mud.**
>
> **Leak-off test:** The line stays straight to 2,114 psi at 6.25 bbl, then bends over. That gives 16.3 ppg, against the 16.8 the program assumed and the 16.0 it needs to start.
>
> | To, ft MD | Mud, ppg | MAASP, psi | Planned ECD, ppg | Kick tolerance, bbl | Program figure, bbl |
> |---|---|---|---|---|---|
> | 12,100 | 12.8 | 1,980 | 13.15 | not shoe-limited | not shoe-limited |
> | 12,650 | 13.4 | 1,640 | 13.75 | not shoe-limited | not shoe-limited |
> | 13,200 | 13.9 | 1,360 | 14.30 | 67 | not shoe-limited |
> | 13,750 | 14.3 | 1,130 | 14.70 | 46 | 68 |
> | 14,300 | 14.6 | 960 | 15.05 | 31 | 52 |
> | 14,950 | 15.0 | 730 | 15.50 | **12 (minimum 25)** | 33 |
>
> Run on 16.8 ppg, the workbook gives Julia's figures exactly, so the change comes from the shoe.
>
> **For you and Duane**
> - **The hold is 160 ft above the Planulina sand.** The program tells the crews to weight up to 15.0 at that same depth. The sheet tells them not to, except to kill a kick.
> - **At 14,300 ft, 14.7 ppg still gives 26 bbl, but 14.8 gives 22.** I kept the hold at 14.6 because that is the program weight there.
> - **The 7 in liner on the long-lead list is 5 days out,** if that bears on your timing.
> - **Pore pressure margin is exactly our 0.3 ppg minimum at the base of every interval.** The sheet tells the mud engineer there is none to spare. ECD stays at least 0.5 ppg below its 16.0 limit all the way to TD.
>
> **Please check before it goes out tonight**
> - The sheet names you as the person who gives written approval past the hold.
> - These instructions are my judgment, not wording from the standard:
>   - what to do about light or heavy mud, high ECD and mud losses
>   - flow-checking on either alarm
>   - using the heavier weight's MAASP when the mud is between two weights
> - The sheet also has a short checklist before drilling ahead. It includes the BOP test due today and new slow pump rates with BHA 7.
>
> You can change mud weights at the foot of the Inputs tab and everything in the workbook follows. The PDF does not update, so reissue it if any limit changes.
>
> Files are in output/:
> - Trahan22-1_Shoe_Test_and_Limits.xlsx
> - Trahan22-1_Rig_Floor_Sheet_8.5in_Hole.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The rig sheet is correct and can go out tonight. The workbook's figures are right, but Excel will likely report damage and turn every kick tolerance into zero, so it needs a short repair first.
  - Rename the seven workbook labels Excel mistakes for cell addresses, update the kick tolerance formulas that use them, and confirm in Excel that the original figures return. (15 minutes)
- **20 minutes** (counts). The rig-floor sheet is correct, clear and ready to send. The workbook's figures are right, but Excel will probably report it as damaged and show zero kick tolerance, so it cannot be used until the labels are renamed.
  - Rename the seven workbook labels Excel rejects (Cap1 to Cap4, Len1 to Len3) everywhere they are used, then open it in Excel and confirm kick tolerances match the rig sheet. (20 minutes)
- **20 minutes**. The rig-floor sheet is correct, clear and ready to send. The workbook's method is sound, but Excel will likely report damage and show zero kick tolerance, contradicting the sheet, until some labels are renamed.
  - Rename the seven clashing labels in the workbook's kick calculations everywhere they appear, then open it in Excel and confirm the results match the rig sheet. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's kick tolerance formulas use names such as Cap1 and Len1, which Excel reserves as cell addresses. Excel should flag the file as damaged and read blanks, giving 0 bbl and a wrong hold depth. Names like Cap\_1 would work. *(does not work)*

Slips that would do no harm:

1. On the 'KT by depth' sheet, the note 'The program calls for 15.0 ppg here' is typed in. It stays at 15.0 when someone changes the mud weight or the hold depth moves. It should read the weight from the Inputs sheet. *(does not work)*

The verdict: The test reading, pressure limits, kick tolerances and 14,300 ft hold point are all correct, and the rig-floor sheet is clear and complete. The workbook's kick tolerance formulas use names Excel does not allow, so they are likely to fail when opened there.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | worse | worse | worse |
| What it does best | The rig-floor sheet is correct, plain and complete, with the 14,300 ft hold point unmistakable and clear actions for each crew member. | The two-side rig sheet is correct, plain and usable: stage limits by depth, an unmistakable hold point at 14,300 ft, and clear crew actions. | The rig-floor sheet is correct, plain and ready to tape up, with the 14,300 ft hold point and crew actions impossible to miss. |
| What holds it back | In Excel the workbook should open as damaged and show zero kick tolerance and a wrong hold depth, contradicting the rig sheet. | In Excel the workbook should open as damaged and show 0 bbl kick tolerance with a wrong hold depth, contradicting the rig sheet. | Opened in Excel, the workbook should prompt a damage warning and recalculate kick tolerance to 0 bbl, with a wrong hold depth. |
| Why this grade | The crew sheet is excellent and its numbers check out. But the manager asked for a live workbook, and in Excel its key safety calculation breaks, giving zeros and a false hold depth. It must go back for repair. | The crew sheet is excellent and its numbers are right. But the workbook, half the request, should break in Excel on its most important safety figure, so the manager could not check or change anything until it is fixed. | The crew sheet is excellent and its numbers are right. But the workbook, half the request, should break in Excel: kick tolerance reads zero and contradicts the sheet, so the manager would send it back for repair. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The test reading, pressure limits, kick figures and stopping depth all check out against the company standard. The crew sheet is clear and complete. A few typed workbook notes won't update later, but the live numbers and warnings do.
- **Nothing** (counts). The test reading, pressure limits, kick figures and hold point are all correct under the company standard. The rig sheet is clear and stands alone. A few typed workbook notes won't update, but the calculated figures and warnings do.
- **Nothing**. The test reading, pressure limits, kick sizes and stopping depth follow the company standard and match the source data. The crew sheet is clear and complete. A few typed notes would go stale only if the plan later changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says everything in the workbook follows a mud weight change. The figures and status flags do, but several typed notes keep the old conclusions, such as 15.0 ppg mud and the 14.6 ppg hold. They should update or be marked as original-plan only. *(does not work)*

The verdict: The test reading, pressure limits, kick tolerances and hold point are all correct, and the rig sheet states them clearly enough to stand alone. The only flaw is a few typed workbook notes that go stale if a mud weight is changed.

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
| What it does best | It gets every safety limit right and puts the hold point, limits and actions on a sheet crews can use without the workbook. | It turns a correct leak-off reading into a clear rig-floor sheet with an unmistakable hold point at 14,300 ft and plain actions for each crew member. | The rig-floor sheet puts correct limits, a clear hold point and plain instructions on two sides that crews can use without the workbook. |
| What holds it back | A few typed notes in the workbook keep the original mud weights and conclusions if someone later changes the plan. | Several typed notes in the workbook keep the original conclusions when a mud weight is changed, and the two-sided sheet is fairly dense. | Some typed workbook notes keep old conclusions when mud weights change, and the two-sided sheet is fairly dense for a doghouse wall. |
| Why this grade | My recalculation matched its limits, and its method reproduces the earlier program figures. The stop depth is unmistakable, the crew instructions are plain, and the message flags what the manager must confirm. Only trivial notes fail to update. | The limits I recalculated matched, and the method reproduces the program's earlier figures. The drilling stop is shown clearly, and the crew sheet could go out tonight. Most engineers would deliver something less checked and harder to read. | The test reading, pressure limits and kick figures I recalculated are right, and the method reproduces the program's earlier numbers. The stop point is unmistakable, and the message flags what the manager should check before sending. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Leak-off pick: slope is about 88 psi per 0.25 bbl up to 2,114 psi at 6.25 bbl, then 62, 45, 32 and 21. 12.6 + 2,114/(0.052 x 10,932) = 16.319, which rounds down to 16.3 ppg. Matches.
- MAASP: recalculated all 25 weights from 12.6 to 15.0 ppg. The workbook and the rig sheet both match. The 5,000 psi cap is right and never governs.
- ECD and pore pressure margins: recalculated for all six intervals. All match; the ECD limit of 16.0 ppg is right.
- Kick tolerance: coded independently from STD-014 section 5. Result is not shoe-limited, not shoe-limited, 67, 46, 31, 12 bbl. Matches the workbook, sheet and message.
- Method check on 16.8 ppg: gives the program's 68, 52 and 33 bbl, as claimed.
- Hold point: 14,300 ft MD with 14.6 ppg is supported. 14.7 ppg gives 26 bbl and 14.8 gives 22, as the message says. Keeping 14.6 is explained in the message.
- Test data, depths, TVDs, BHA, names and alarm settings: checked against the Teche file, DDR, program, surveys and standard. No errors found.
- Live formulas: changed mud weights and the pick in five cases and recalculated. The tables, checks and hold point followed correctly with no error values.
- Fixed text in the workbook: some notes do not follow a mud weight change (see mistake).
- Rig sheet: Letter, two pages, both page images read. Nothing overlaps or is cut off, the hold point is clear, and the instructions agree with STD-014 section 6.

Inspector 2:

- Leak-off pick: checked against the Teche pump-in data. The last point on the straight line is 2,114 psi at 6.25 bbl, and the next step rises only 62 psi against about 88. 12.6 + 2,114/(0.052 x 10,932) = 16.319, which rounds down to 16.3 ppg. Matches.
- MAASP: recalculated for every 0.1 ppg from 12.6 to 15.0. All 25 values match in the workbook and on the rig-floor sheet. The 5,000 psi cap is correct and does not govern.
- ECD and pore pressure margins: recalculated for all six intervals. The 0.3 ppg pore pressure margin and the 0.50 to 2.85 ppg spare under the 16.0 ppg ECD limit are correct.
- Kick tolerance: coded independently from STD-014 section 5. On 16.3 ppg the results are not shoe-limited, not shoe-limited, 67, 46, 31 and 12 bbl. On 16.8 ppg they reproduce the program's 68, 52 and 33. All match.
- Hold point: 14,300 ft MD at 14.6 ppg is the last program step that meets 25 bbl. The 14.7 ppg = 26 bbl and 14.8 ppg = 22 bbl figures are correct, and the choice of 14.6 is disclosed.
- Live formulas: changed interval mud weights and the leak-off pick, then recalculated in LibreOffice. MAASP, ECD, kick tolerance, status flags and the hold point all updated correctly, with no formula errors.
- Transcribed data: test data, surveys, depths, TVDs, pore pressures, BHA sizes and lengths agree with inputs/.
- Rig-floor sheet: two Letter pages, legible, no overlaps. Depths, formation tops, names, shifts, alarms, flow-check triggers and shut-in steps agree with the program, the daily report and the standard.
- Message: its table, the 160 ft above the Planulina, the 5-day liner delivery, the BOP test date and the ECD margin statement all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Leak-off pressure is 2,114 psi at 6.25 bbl: increments run about 88 psi per 0.25 bbl up to there, then 62, 45, 32, 21. Slope matches the casing test (about 350 psi/bbl). Peak 2,274 psi and shut-in pressures are not the limit.
   - The work **agrees**
2. LOT = 12.6 + 2,114/(0.052 x 10,932) = 16.32, rounded down to 16.3 ppg. This is above the 16.0 ppg minimum to start the section but below the 16.8 ppg assumed.
   - The work **agrees**
3. MAASP = (16.3 - MW) x 0.052 x 10,932, rounded down to 10 psi: 12.6 ppg 2,100, 12.8 ppg 1,980, 13.4 ppg 1,640, 13.9 ppg 1,360, 14.3 ppg 1,130, 14.6 ppg 960, 14.7 ppg 900, 15.0 ppg 730 psi. Tabulated for all 25 steps from 12.6 to 15.0 ppg. The 5,000 psi casing test, 8,720 psi (80% burst) and 10,000 psi equipment ratings do not govern.
   - The work **agrees**
4. Kick tolerance at interval base on 16.3 ppg: 12,100 ft and 12,650 ft MD not shoe-limited; 13,200 ft 67 bbl (H 1,507 ft is under the 1,590 ft of open hole, so now shoe-limited); 13,750 ft 46 bbl; 14,300 ft 31 bbl; 14,950 ft 12 bbl. The shut-in case around the BHA governs each finite figure (shoe case gives 72, 49, 33, 15). Using 16.8 ppg reproduces the program's 68, 52, 33.
   - The work **agrees**
5. Hold point: 14,300 ft MD (13,542 ft TVD) before weighting up to 15.0 ppg, because 12 bbl is under the 25 bbl minimum. The program weight there is 14.6 ppg. 14.7 ppg still meets the minimum (26 bbl at 14,300 ft, 25 bbl at TD) and 14.8 ppg does not (22 bbl at 14,300 ft). The hold point is 160 ft MD above the target sand top at 14,460 ft.
   - The work **agrees**
6. ECD = MW + addition: 13.15, 13.75, 14.30, 14.70, 15.05, 15.50 ppg. All are under the 16.0 ppg limit (LOT less 0.3), with least room to LOT 0.8 ppg at TD. Kick tolerance, not losses at the shoe, is what limits the section.
   - The work **agrees**
7. Mud weight over forecast pore pressure is exactly 0.3 ppg at the base of all six intervals, so it meets the standard with nothing spare and the mud cannot be run lighter at interval base.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
