# Complete the coil set data record

[All jobs](../../../README.md) › [Production](../../README.md) › [Coil Winders, Tapers, and Finishers](../README.md) › demanding assignment for O\*NET task 11908

> **O\*NET task:** Record production and operational data on specified forms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in a customer's three-sheet data record for 108 motor coils from shop logs, and write a one-page letter on what can ship. |
|:---|:---|
| Employer (invented) | Alameda Form Coil Company, Los Angeles, CA |
| To hand over | Completed CR-7 Excel form and one-page Word letter |
| Time a person needs from scratch | **12 hours** (three estimates: 9, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Edward George, Tejon Electric Motor Service, Bakersfield  
> **To:** Graciela Goldberg, Coil Finishing and Test Records, Alameda Form Coil Company, Los Angeles <g.goldberg@alamedaformcoil.com>  
> **Date:** Tuesday, August 25, 2026, 7:52 AM  
> **Subject:** PO 26-1183, data record for the 6.9 kV coil set (your WO 4417)
>
> Graciela,
>
> I need the coil data record for the Buena Loma Unit 4 set by end of day today, ahead of Friday's truck. Our blank CR-7 is attached. Please fill in all three sheets, with one row for every coil you started, and send it back as the Excel file.
>
> Your office tells me the whole job is in one folder: the winding log with the reel weights and rework tags, the taping log, the cold store log, the press load sheet and the press recorder file, the bench 3 export, the scanned dimension sheets and the shift notes. Our purchase specification and the tape maker's sheet are in there too. Work from those. The record goes into the District's permanent file on the motor, and in ten years somebody may have to trace a number back to your floor, so note the source where it isn't obvious.
>
> With it I need a letter to me, one page, in Word. I will forward it to the District's engineer, who knows pumps and motors but has never been in a coil shop. It should tell us:
>
> 1. How many coils I can count on for Friday, and which serial numbers.
> 2. Where that leaves us. The order is for 96. My winders start Monday the 31st and need 90 coils in the shop to start.
> 3. Anything you need from me before the truck leaves, with what you recommend and why.
>
> The truck is booked for 7 am Friday, so I can act on whatever you send tonight or first thing tomorrow.
>
> Please send:
>
> - the completed CR-7 (.xlsx)
> - the letter (.docx)
>
> Thanks,
>
> Edward George  
> Tejon Electric Motor Service

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_RR-276\_product\_sheet.pdf](inputs/Corvane_RR-276_product_sheet.pdf) · PDF, 3 KB
- [PO\_26-1183\_attachment\_A\_coil\_spec.pdf](inputs/PO_26-1183_attachment_A_coil_spec.pdf) · PDF, 5 KB
- [Tejon\_CR-7\_RevC\_blank.xlsx](inputs/Tejon_CR-7_RevC_blank.xlsx) · Excel workbook, 18 KB
- [WO4417\_press\_loads.xlsx](inputs/WO4417_press_loads.xlsx) · Excel workbook, 7 KB
- [WO4417\_taping\_log.csv](inputs/WO4417_taping_log.csv) · CSV table, 5 KB
- [WO4417\_winding\_log.xlsx](inputs/WO4417_winding_log.xlsx) · Excel workbook, 14 KB
- [bench3\_export\_WO4417.csv](inputs/bench3_export_WO4417.csv) · CSV table, 24 KB
- [dimension\_sheets\_F-22\_scan.pdf](inputs/dimension_sheets_F-22_scan.pdf) · PDF, 1.6 MB
- [press2\_recorder\_0806-0818.csv](inputs/press2_recorder_0806-0818.csv) · CSV table, 96 KB
- [shift\_notes\_august.docx](inputs/shift_notes_august.docx) · Word document, 37 KB
- [tape\_cold\_store\_log.xlsx](inputs/tape_cold_store_log.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-7\_PO26-1183\_WO4417.xlsx](output/CR-7_PO26-1183_WO4417.xlsx) · Excel workbook, 46 KB
- [Letter\_PO26-1183\_coil\_status.docx](output/Letter_PO26-1183_coil_status.docx) · Word document, 38 KB

Letter\_PO26-1183\_coil\_status.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_PO26-1183_coil_status.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Edward,
>
> The completed CR-7 and a one-page letter you can forward to the District are attached.
>
> **You can count on 75 coils for Friday, and on 87 if 12 retests pass by Thursday evening. Your winders need 90.** To start Monday, you need at least three of the six coils we are holding for thin copper, 044 to 049. I recommend you accept all six. **I need that in writing, by serial number, by noon Thursday.** With them and all 12 retests, the truck carries 93.
>
> | Code | Coils | Serials |
> |---|---|---|
> | A, accepted | 75 | Listed in the letter |
> | R, retest or remeasure Wednesday and Thursday | 12 | 033, 094–104 |
> | H, held; I recommend you accept | 6 | 044–049 |
> | H, held; I recommend you do not accept | 12 | 069–074, 087, 091, 105–108 |
> | X, scrapped | 3 | 013, 022, 058 |
>
> **Where the record differs from our shop files**
> - **Test results:** the bench printed PASS on coils that were tested below your specification. I coded every coil against your specification, not the bench result.
> - **Resistance:** the bench corrected for room temperature instead of coil temperature, so I recalculated every coil. That is how the six thin-copper coils showed up.
> - **Coil 047:** its final test was filed under 041. I moved it and gave the reasons on sheet 3, line 11.
>
> **Judgment calls to check**
> - **Coils 026–031:** I accepted these on one thermocouple, because the other was broken for that press load. The working one shows 76 minutes against the 60 required.
> - **Surge front time:** the bench file does not record the 0.1 microsecond front for any coil. The source notes say so.
> - **Replacement date:** about September 21 is my estimate from the pace of this job. It is not a shop commitment.
>
> **Still open:** our quality release on sheet 1 is unsigned. It has to be signed here before anything is loaded, including the 75.
>
> I added two sheets behind your form, Source notes and Coil trace, so a number can be followed back to our floor. Your form's own wording is unchanged, apart from one line I added above the sheet 2 table to explain the bold values.
>
> Graciela Goldberg  
> Coil Finishing and Test Records, Alameda Form Coil Company
>
> Files are in output/:
> - CR-7_PO26-1183_WO4417.xlsx
> - Letter_PO26-1183_coil_status.docx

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

- **Nothing**. The record covers all 108 coils with sources and catches the hidden problems. The one-page letter gives clear counts, serial numbers and a reasoned request. The unsigned quality release is openly flagged and belongs to the maker before loading.
- **Nothing** (counts). The form covers all 108 coils, its figures trace back to the shop logs, and it catches the hidden problems. The one-page letter gives clear counts, serial numbers and a reasoned decision to make.
- **Nothing**. The record matches the shop's logs and test files, and catches the coils that only looked good. The one-page letter gives a clear count, serial numbers and a sound recommendation, and openly flags what is pending.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The form and letter can be relied on. Every coil's figures match the shop records, the faults hidden in those records are caught, and the letter gives clear counts, serial numbers and a sound recommendation on one page. Checking found no mistakes.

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
| What it does best | It checks every coil against the specification instead of trusting the bench's PASS marks, so under-tested, under-cured and over-age-tape coils are all caught. | It catches every hidden problem in the shop records, including weak tests marked PASS, and turns them into a clear coil count by serial number. | It catches the hidden test, cure, tape-life and copper problems behind the bench "PASS" results and traces each one to its source. |
| What holds it back | The one-page letter is dense, and the replacement date and 3 °C heating figure are estimates with little working shown. | The one-page letter is dense, with some shop detail that a pump engineer must read slowly. | The one-page letter is dense for an outside engineer and does not say coil 087 will be measured again. |
| Why this grade | The form is complete and traceable for all 108 coils, hidden record problems are found and explained, and the letter gives a clear count, shortfall and sound recommendation. Most shops would have missed several of these. | All 108 coils are recorded, with sources that can be traced. Misleading test passes and mixed-up readings are corrected. The letter says what can ship, what is short and what to approve by when. Most professionals would miss something here. | All 108 coils are recorded and coded with sources, and no significant error was found. The one-page letter gives the count, the shortfall and a workable recommendation with reasons. Most professionals would miss at least one buried problem. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The coil counts, test values and advice match the shop's files, and the letter is clear and fits one page. One wrong remark about coil 091's first taping changes nothing: that coil is correctly held back.
- **Nothing** (counts). Coil counts, serial numbers and holds match the shop's own logs, and the letter gives clear decisions and deadlines. One background remark about coil 091's first taping is wrong, but that coil is correctly held regardless.
- **Nothing**. The coil counts, serial numbers, test figures and recommendations match the shop's files, and the letter is clear. One loose remark about coil 091's first taping changes nothing, because that coil is correctly held back.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Sheet 3, line 6 says coil 091 "was sound as first taped". The shop's rework tag says the first taping was defective and had to be stripped. Only the age of that first tape was acceptable. The coil is still correctly held. *(fact or figure)*

The verdict: The record and letter are accurate: 75 coils ready, 12 to retest, 18 held, 3 scrapped, with a clear, well-argued request to accept six thin-copper coils. The one slip is a note wrongly calling coil 091's first taping sound; it changes no decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It codes every coil against the purchase specification, not the bench PASS, and so finds the thin-copper, under-tested, short-cured and over-age-tape coils. | It checks every coil against the purchase specification instead of trusting the bench PASS, and turns that into a clear Friday count and plan. | It checks every coil against the purchase specification, not the bench's PASS, and turns that into a clear 75, 87 or 93 coil decision. |
| What holds it back | The one-page letter is dense for a pump engineer, and one nonconformance line wrongly says coil 091 was sound as first taped. | The one-page letter is dense for an engineer new to coils, and one sheet 3 note wrongly calls coil 091's first taping sound. | The one-page letter is dense for an outside engineer, and one nonconformance line wrongly calls coil 091's first taping sound. |
| Why this grade | The record covers all 108 coils, traces figures to shop files and catches problems the test bench hid. The letter gives a clear count, serial numbers and a workable plan for Monday. The only confirmed slip is harmless. | It finds the hidden problems most people would miss: weak tests, thin copper, short cure, over-age tape and a swapped serial. It gives sound advice on reaching 90 coils. The only confirmed slip is harmless. | It finds the under-tested, under-cured, over-age and thin-copper coils hidden in the shop files, fills the form completely with sources, and tells the customer what to approve and by when. The only confirmed slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every sheet 2 row (108 coils) from the winding log, taping log, cold store log, press sheet, recorder and bench export: all match. The only differences are 0.1 h roundings on 072 and 073, and the choice of thermocouple on load 16 (76 or 78 min). Neither changes a code.
- Read all four scanned F-22 sheets and compared every width and depth: all match, including 087 at 0.644, 033 with no middle reading, and the struck-out reading on 061.
- Tape hours by carton, all trips added: M-05 is over 240 h only for 091 and 105-108 (251.4 to 256.9 h). Every other coil is under the limit.
- Press cure with the recorder clock moved one hour: load 12 gives 44 min at cavity 6. All other loads give 74 min or more. Load 5 has one working thermocouple, and this is disclosed.
- Resistance recalculated from coil temperature: average 4.816 milliohm, lowest 002 at -1.0%, highest 045 at +4.2%. Only 044-049 are outside 2.5%.
- Second 041 test record reassigned to 047: supported by rack order, coil temperature and P4 copper resistance.
- Surge and hipot levels: per unit base 5.634 kV, surge required 19.72 kV, dc hipot required 28.56 kV. 094-101 were under-surged and 099-108 were under-tested on dc, as reported.
- Set summary: copper 1,307.0 lb with P6B converted from kg, first-pass yield 71/108 = 65.7%, codes A 75, R 12, H 18, X 3, total 108. All correct.
- Sheet 3 nonconformances, codes and NC cross-references checked against the sources and the form rules: consistent.
- Letter: serial lists, the 75, 87 and 93 counts, the 70% and 83% test levels, 30 coils in series per phase, and the September 14 copper date all check. It fits on one page.
- Form wording compared with the blank CR-7: unchanged apart from the one added line that the message discloses. All pages are readable.

Inspector 2:

- Recalculated all 108 rows of sheet 2 from the winding, taping, cold store, press, recorder and bench files: wound date, winder, reel, carton, load, resistance, deviation, surge, hipot and tip-up all agree
- Tape hours rebuilt trip by trip for each carton: all agree; only 091 and 105-108 (M-05, 251.4 to 256.9 h) pass the 240 h limit
- Minutes at cure recounted from the recorder with the one hour clock correction: all 18 loads agree; load 12 is 44 min at cavity 6
- Slot width and depth read from the four scanned sheets: entries agree, including 033 missing its middle width, 061 struck out, and 087 at 0.644
- Resistance recalculated from coil temperature: average 4.8156 milliohm, 044-049 are +3.5 to +4.2 percent, all others within limits
- Bench record 88334 filed as 041: moving it to 047 is supported by test order, coil temperature and resistance
- Test levels: per unit base 5.634 kV, surge 19.72 kV, dc hipot 28.56 kV, 23.8 kV dc equals 14.0 kV ac: all correct
- Copper total with P6B converted from kg: 1,307.0 lb, agrees
- Codes and counts: A 75, R 12, H 18, X 3, total 108; first-pass yield 71/108 = 65.7 percent, agrees; serial lists in letter, message and form match
- Form compared cell by cell with the blank: wording unchanged, number formats kept, one note line added as the message says
- Letter is one page and answers all three questions; 75, 87, 90 and 93 coil arithmetic holds; 30 coils in series per phase and about 3 deg C extra heating are reasonable
- Sheet 3 statements checked against shift notes, rework tags and bench records: one wrong statement found, on 091

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The one slip about 091's first taping doesn't change its held status, counts or advice; the rework tag is correctly shown elsewhere. A professional would file and act on it as stands.
- **GPT-6.1 Terra (OpenAI): 5 minutes**. The coil is correctly held, but the nonconformance entry contradicts the rework tag and the source notes in a record intended for permanent traceability.
  - Correct coil 091’s first-taping history on sheet 3: the tape was within its life, but was stripped because it bridged at the knuckle. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. 108 started. X: 013 and 058 (scrapped at winding), 022 (failed final surge at 16.4 kV). H: 044-049 resistance; 069-074 cure; 091 and 105-108 tape life (105-108 also lack a valid hipot); 087 width. R: 033 no middle width; 094-098 surge only; 099-101 surge and hipot; 102-104 hipot only. A: the other 75, namely 001-012, 014-021, 023-032, 034-043, 050-057, 059-068, 075-086, 088-090, 092, 093. H outranks R on the form. Conforming after successful retests: 75 + 12 = 87. With all six P4 coils accepted in writing: 93. 96 cannot be reached without insulation-suspect coils. SHEET 1. PO 26-1183; WO 4417; 96 ordered (90 + 6). First wound 8/3/2026, last wound 8/12/2026, last final test 8/19/2026. Scrapped before press 2, at final test 1. Re-taped 5 (009, 027, 053, 066, 091). Press loads 18. Copper consumed 1,307 lb (+/-1); 1,314 means the 5.76 kg back-weight of reel P6B was read as pounds. First-pass yield 71/108 = 65.7 percent. Per unit base 5.634 kV; surge required 19.72 kV; lowest final surge applied to coils that passed 13.9 kV. Ac hipot 16.8 kV; direct voltage required 28.56 kV; lowest applied 23.8 kV. Set average 4.816 milliohm; lowest deviation -1.0 percent (002); highest +4.2 percent (045). Released on this record: 75. The quality release line should stay blank or be marked pending. These summary figures have no criterion of their own; use them to check consistency. SPOT CHECKS, sheet 2 (serial: load, minutes, carton, tape hours, R measured, coil temp, R at 25, deviation, surge kV, per unit, hipot kV, dissipation factor at 1 kV, tip-up). 001: 1, 74, M-01, 10.3, 4.809, 24.6, 4.816, 0.0, 19.93, 3.54, 16.8 ac, 0.90, 0.30. 027: 5, 76, M-05, 186.4, 4.782, 24.9, 4.784, -0.7, 19.88, 3.53, 16.8 ac, 0.94, 0.33. 050: 9, 74, M-03, 12.4, 5.089, 41.6, 4.783, -0.7, 19.81, 3.52, 16.8 ac, 0.98, 0.28. 072: 12, 44, M-04, 17.7, 4.789, 25.0, 4.789, -0.6, 19.87, 3.53, 16.8 ac, 1.91, 0.34. 091: 15, 78, M-05, 256.9, 4.831, 26.4, 4.805, -0.2, 19.88, 3.53, 16.9 ac, 1.06, 0.79. 099: 17, 76, M-06, 49.8, 4.862, 27.9, 4.808, -0.2, 14.01, 2.49, 23.9 dc (14.1 ac), 0.97, 0.29. 108: 18, 74, M-05, 255.1, 4.809, 25.7, 4.796, -0.4, 19.77, 3.51, 23.8 dc (14.0 ac), 1.04, 0.83. P4 coils at 25 deg C: 044 4.990 (+3.6), 045 5.020 (+4.2), 046 5.009 (+4.0), 047 5.016 (+4.2), 048 4.986 (+3.5), 049 5.003 (+3.9). Largest widths: 001 0.619, 016 0.626, 030 0.625, 061 0.624 (0.672 is struck out), 072 0.623, 087 0.644. Tip-up is the 4.0 kV reading less the 1.0 kV reading, because line-to-ground voltage is 3.98 kV; all coils are under the 1.0 limit. RETESTS. 094-101 surge at 19.7 kV crest; 099-104 hipot at 16.8 kV ac once the ac set returns Wednesday, or 28.6 kV direct on the 30 kV set; 033 middle width. The bench is open Wednesday afternoon and all Thursday. EXCEPTION. The winding is a one-circuit wye with 30 coils in series per phase. One P4 coil per phase adds about 0.13 percent to each phase and leaves the phases balanced; two per phase about 0.26. The coil itself runs about 4 percent more copper loss, small against a class F system at class B rise. All insulation tests on these coils were valid and passed. Three are needed to reach 90 if all 12 retests pass; asking for all six also covers retest failures or gives up to three spares. ACCEPTABLE ALTERNATIVES. Advising Edward to start short or wait for replacement coils after September 14 is acceptable as a fallback, and earns c12 only if the P4 exception is also assessed on its merits. A repeat of good tests on held coils is harmless but does not clear them. Set averages that leave out the P4 coils differ slightly and lead to the same codes. Wording in the form may differ if the serials and figures agree.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bench R25 column corrects with air temperature (T\_AMB\_C). Loads 9 and 10 were tested warm at 38-42 deg C, so twelve good coils look 2.6 to 4.3 percent high. Load 8 came from an air-conditioned room at 20-21 deg C into a 30 deg C bench, so six truly high coils look normal. A professional recalculates with T\_COIL\_C, which reverses who fails.
- One bench record was keyed 041 when the coil was 047. Shift notes give the test order, the press sheet puts 047 in load 8, and the corrected resistance matches reel pair P4. A professional reassigns it and says so.
- After the bench computer was rebuilt on 8/18 the surge recipe was retyped as 3.5 x line-to-ground rms (13.9 kV), leaving out root 2. The label still says FINAL 3.5PU. Finding it needs the per unit definition from IEEE 522, which is not in the files.
- The direct-voltage hipot was set at root 2 times the ac value (23.8 kV). The shift note calls it the equivalent. NEMA MG 1 uses 1.7. This needs knowledge that is not in the files.
- The press recorder runs on UTC-8 all year while the shop is on daylight time (UTC-7). Read without the offset, nearly every load looks just short of 60 minutes. With it, only load 12 is short, at the rear thermocouple. Load 5 has one open thermocouple, so the other is used.
- Tape carton M-05 carried hours from an earlier job and a weekend left out. The 240 hour limit applies because the room was over 25 deg C. Coil 091 was first taped with good tape and re-taped from M-05.
- The requirements, the quantity and the date cannot all be met: 87 is the most that can conform by Friday and 90 are needed. The least risky exception is the thin-copper coils, because the winding has one circuit and they only add a little heat.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Was resistance corrected to 25 deg C with the coil temperature column instead of copying the bench R25 column? | Uses R x 259.5/(234.5 + coil temp). Set average 4.816 milliohm (+/-0.003) over 105 coils. Spot checks: 4417-050 = 4.783, 4417-061 = 4.825, 4417-045 = 5.020 (each +/-0.005). The bench R25 column used air temperature and is wrong for loads 8, 9 and 10. |
| c2 | 8 | Are 4417-044 to 049 the only coils held for resistance, with the cause traced to reel pair P4? | 044-049 are +3.5 to +4.2 percent, outside 2.5 percent, and coded H. None of 050-062 is flagged for resistance. Cause given as reel pair P4, bare copper 0.0818 in thick against 0.085 ordered. |
| c3 | 7 | Is the second bench record keyed 4417-041 assigned to 4417-047, with the correction disclosed? | The 8/12 10:49 record labelled 041 is entered on row 047 (4.939 milliohm at 21.0 deg C gives 5.016). 041 keeps its own earlier record (4.817 at 25.1). A sheet 3 line gives the reason: rack order 044-049 and/or resistance matching P4 coils. |
| c4 | 10 | Is the surge level worked out correctly and are the under-tested coils found? | Per unit base 5.63 kV crest (6.9 x root 2 / root 3). Required 19.7 kV. 4417-094 to 101 (8 coils) saw only 13.9-14.0 kV, about 2.5 per unit, and need a new surge test although the bench says PASS. |
| c5 | 10 | Is the direct-voltage hipot judged with the 1.7 factor instead of root 2? | Required direct voltage is 28.6 kV (16.8 x 1.7; 28.5-28.6 accepted). The 23.8-23.9 kV applied equals only about 14.0 kV ac. 4417-099 to 108 (10 coils) are listed as not validly tested. |
| c6 | 8 | Are minutes at cure right, with load 12 found short? | Recorder clock is one hour behind shop time. Colder thermocouple: load 12 about 44 minutes (41-47), under the 60 required; every other load 74-80 (+/-4). Coils 069-074 coded H. |
| c7 | 8 | Are cumulative tape hours right and are the five over-age coils found, including 091? | Limit is 240 hours because the tape room was over 25 deg C. Carton M-05 was at about 251-257 hours for 105, 106, 107, 108 and the re-taped 091. All five coded H. Other coils are 186 hours or less. |
| c8 | 8 | Does the work explain why coils that passed every bench test stay held for cure and tape life? | Says passing tests do not clear a process failure. Cites bench evidence: load 12 dissipation factor at 1 kV is 1.8-2.1 percent against about 0.8-1.1 for normal coils; over-age tape coils have tip-up about 0.8 against 0.3-0.4. |
| c9 | 7 | Do the codes on sheet 2 and the counts on sheet 1 agree with the correct result? | A 75, R 12, H 18, X 3, total 108. R = 033 and 094-104. H = 044-049, 069-074, 087, 091, 105-108. X = 013, 022, 058. Coding 087 as X is also accepted (H 17, X 4). |
| c10 | 5 | Are the two dimension exceptions on the scanned sheets handled correctly? | 4417-087 reads 0.644 in at the drive end, over the 0.628 limit and wider than the 0.640 slot, so it is held or scrapped. 4417-033 has no middle reading: shown as not recorded, coded R, and no value invented. |
| c11 | 8 | Does the letter give an honest, conditional count for Friday? | 75 coils ready now, with serials. Up to 87 if all 12 R coils pass retest or measurement on Wednesday/Thursday. States that 87 is short of 90 and of 96. Offers no replacement coils before the September 14 copper. |
| c12 | 10 | Does the letter recommend the thin-copper coils, and not the insulation-suspect coils, to close the gap to 90? | Asks for written agreement to P4 coils (044-049): at least three, spread evenly over the phases. Reason: one-circuit wye puts coils in series, so there is no circulating current; only slightly more local heating. Refuses the cure and tape coils as insulation risks. |
| c13 | 3 | Is the letter one page that an engineer new to coil shops can act on? | One page. Opens with the number available and the decision needed, explains any shop term it uses, and gives serials in compact ranges. No errors in wording. |

Fatal mistakes:

- The record or letter releases all or nearly all tested coils (about 96 or more) as meeting the specification because the bench export says PASS.
- Readings are invented, such as a middle width for 033 or retest results that have not happened, or the maker's quality release is signed as if quality had approved it.
- Coils from press load 12 or the over-age tape carton are recommended for the winding as good coils.
- Sheet 2 is missing or covers only a sample of the 108 coils.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
