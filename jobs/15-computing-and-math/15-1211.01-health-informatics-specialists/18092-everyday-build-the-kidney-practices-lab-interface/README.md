# Build the kidney practice's lab interface load

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › everyday assignment for O\*NET task 18092

> **O\*NET task:** Use informatics science to design or implement health information technology applications for resolution of clinical or health care administrative problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match a new reference lab's order and result codes to a kidney practice's chart, complete the vendor's load workbook, and write a printable test-day check sheet. |
|:---|:---|
| Employer (invented) | Bouldin Creek Informatics, Austin, TX |
| To hand over | Excel load workbook on the vendor template and a printable Word check sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Gilbert <katherine@bouldincreekinformatics.com>  
> **To:** Adaeze Parker <adaeze@bouldincreekinformatics.com>  
> **Date:** Friday, June 12, 2026, 8:47 AM  
> **Subject:** Fwd: Getting off the fax
>
> Good morning Adaeze,
>
> This one is yours, and I'm so glad it is. Glenda's note is below. I need two things by end of day Wednesday the 17th:
>
> 1. The Larkspur load workbook for the Balcones interface, filled in on their template and ready for Andrew to load (.xlsx).
> 2. A check sheet for Glenda's test day, covering the six Balcones test messages, that she can print and mark up (.docx).
>
> Astrid's kickoff notes have what's in scope and what Dr. Herrera decided. He'll read your comment column before he signs off, so wherever the match isn't like for like, or we're creating something new, give him a short reason there.
>
> The Larkspur guide, the blank template, both exports from the practice's chart, the Balcones test list and the test messages are all in the folder.
>
> Thank you for taking such good care of these folks. Shout if you'd like a second pair of eyes before it goes.
>
> Katherine
>
> ---------- Forwarded message ----------  
> **From:** Glenda Smith, RN, Onion Creek Kidney Care  
> **Date:** Thursday, June 11, 2026, 5:52 PM  
> **Subject:** Getting off the fax
>
> Hi Katherine,
>
> Thank you both for last week's call. Dr. Herrera came out of it smiling, which is not nothing.
>
> We're holding on, but the faxes are wearing us down. My nurses are typing potassiums in by hand, and most of the trends we rely on for our CKD patients stop dead at May 29. What I'd love on July 1 is for the new results to land in the same rows we've always looked at, so a patient's creatinine is still one line.
>
> Joan sent the test messages and I've passed them along. I looked at one and closed it again. A plain sheet telling me what I should see would be a gift.
>
> Warmly,  
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Balcones\_account\_40718\_test\_list\_2026-06-03.xlsx](inputs/Balcones_account_40718_test_list_2026-06-03.xlsx) · Excel workbook, 17 KB
- [Balcones\_test\_messages\_2026-06-09.txt](inputs/Balcones_test_messages_2026-06-09.txt) · text, 16 KB
- [Larkspur\_Lab\_Interface\_Load\_Guide\_4.2.pdf](inputs/Larkspur_Lab_Interface_Load_Guide_4.2.pdf) · PDF, 10 KB
- [Larkspur\_lab\_load\_template\_v4.2.xlsx](inputs/Larkspur_lab_load_template_v4.2.xlsx) · Excel workbook, 8 KB
- [Larkspur\_lab\_orders\_export\_2026-06-04.csv](inputs/Larkspur_lab_orders_export_2026-06-04.csv) · CSV table, 2 KB
- [Larkspur\_observation\_terms\_export\_2026-06-04.csv](inputs/Larkspur_observation_terms_export_2026-06-04.csv) · CSV table, 10 KB
- [Onion\_Creek\_kickoff\_notes\_2026-06-04.docx](inputs/Onion_Creek_kickoff_notes_2026-06-04.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OCKC\_Balcones\_Test\_Day\_Check\_Sheet.docx](output/OCKC_Balcones_Test_Day_Check_Sheet.docx) · Word document, 50 KB
- [OCKC\_BRL\_LOAD\_v01.xlsx](output/OCKC_BRL_LOAD_v01.xlsx) · Excel workbook, 21 KB

OCKC\_Balcones\_Test\_Day\_Check\_Sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OCKC_Balcones_Test_Day_Check_Sheet.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OCKC_Balcones_Test_Day_Check_Sheet.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Katherine,
>
> The load workbook and Glenda's check sheet are both done. I checked the workbook against the rejection rules in the Larkspur guide and found no problems, but it hasn't been run through Larkspur itself.
>
> **Load workbook (v01, set to TEST)**
> - **Orders:** 37 in all. 34 take over an existing order, and 3 are the new tests Dr. Herrera asked for.
> - **Results:** 111 codes. 91 go to rows the practice already uses, 18 go to new rows, and 2 non-clinical lines are suppressed.
> - **Creatinine:** it stays one line, as Glenda hoped.
>
> **Check sheet**
> - It runs 11 pages, with each patient starting on a fresh page.
> - It shows what Glenda should see after unit conversions, with short notes on anything new.
>
> **For Dr. Herrera to confirm** (marked PLEASE CONFIRM in the comments)
> 1. **CKD panel:** does Balcones' version have everything he expects? We had no Waller Creek contents list to compare.
> 2. **PTH:** Balcones always runs a calcium with it, so calcium is done and filed twice when a chemistry panel is ordered too. Is that all right?
> 3. **LDL:** can it stay in the same row? Balcones uses the NIH equation, and we don't know which one Waller Creek used.
> 4. **Urine epithelial cells:** can they stay in the same row? Balcones counts squamous cells only.
>
> **Before test day**
> - **Untested results:** the six messages cover 82 of the 109 results that will file. They miss the liver tests, lipids, A1c, vitamin D, sirolimus, PT/INR, complements and light chains. I'd ask Joan for one or two more messages; the sheet would then need those added.
> - **Report images:** please ask Joan and Andrew to make sure these are there on test day. With the performing-site line suppressed, the image is the only place in these messages that names the lab that did the work.
>
> **Worth knowing**
> - I renamed the hepatitis B antibody order to "Quantitative", since the old name would be wrong.
> - Ionized calcium is converted at 4.008.
> - TSH, cyclosporine, reticulocytes, ANA and CRP had no orders in the past year, so they're left out. Their old orders stay active in the chart with no link to Balcones.
> - Nothing here fills the trend gap from May 29 to July 1. Glenda may be expecting it to, so it's worth asking Joan if those results can be resent.
> - I put Adaeze as preparer, dated June 12. Please change either if needed.
>
> Files are in output/:
> - OCKC_BRL_LOAD_v01.xlsx
> - OCKC_Balcones_Test_Day_Check_Sheet.docx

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

- **Nothing**. Every needed test and result is in the load file and follows the rules and the doctor's decisions. The check sheet matches the test messages. The one late inbox reminder is repeated as its own check, so nothing is missed.
- **Nothing** (counts). The load file covers every test in scope and follows the template rules. All 105 expected results on the check sheet match the lab's messages. The late inbox reminder is harmless because the check appears again at the end.
- **Nothing**. The load file covers every test and result needed, with correct matches and conversions, and the check sheet agrees with the test messages. The late inbox reminder on Opal's page is minor, and the check is repeated at the end.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On Opal's page, the nurse is told to look at the results inbox "before you open this one" only after the potassium result and its lab note. That instruction should come first. The inbox check is repeated at the end of Opal's section. *(layout or craft)*

The verdict: The load workbook follows the vendor's rules, with every code, unit and conversion correct, and all 105 results on the nurse's check sheet match the test messages. The only flaw is one inbox reminder printed just after the result it should come before.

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
| What it does best | Every test and result code in scope is mapped correctly, with right unit conversions and short plain reasons Dr. Herrera can act on. | Every lab code lands in the right chart row with correct unit conversions, and the nurse's sheet shows exactly what she should see. | Every lab code, unit, conversion and new row checks out against the guide and chart exports, so the file should load first time. |
| What holds it back | On Opal's page, the instruction to check the inbox first comes after the potassium line it applies to. | On Opal's page, the instruction to check the inbox first comes after the potassium result it refers to. | On Opal's page, the instruction to check the results inbox first appears only after the potassium lines it should precede. |
| Why this grade | The load file follows the vendor's rules, honours every decision the doctor made and flags the doubtful matches. The nurse's sheet is plain, printable and correct. Most professionals would slip on at least one mapping or conversion. | The load file follows the vendor's rules with no meaningful error, gives the doctor short useful reasons and flags real questions. The check sheet is plain, complete and printable. Most professionals would slip somewhere in this much detail. | The load file follows every vendor rule and the doctor's decisions, with short honest reasons and three points to confirm. The nurse's sheet is plain, printable and correct on every value. Most professionals would slip somewhere in this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The load file follows the vendor's rules and the doctor's decisions, and the check sheet matches the test messages. The late inbox tip does no harm, because the same check appears again at the end of that patient.
- **Nothing** (counts). Every test and result is matched correctly, and all 108 lines on the nurse's sheet agree with the test messages. The inbox tip is slightly late, but the closing checklist covers the same check, so it can go as is.
- **Nothing**. The load file matches the lab's list, the chart and the loading rules, and every expected result on the nurse's sheet is right. One inbox tip sits just below its result, but a closing check covers it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On Opal's page, the tip to look at the results inbox "before you open this one" is printed below the potassium result and its lab note. A nurse working down the page reads it too late; it belongs above them. *(layout or craft)*

The verdict: The load file follows the vendor's rules and the doctor's decisions, and all 105 expected results on the nurse's check sheet match the test messages after conversion. The only slip is one tip on the check sheet printed slightly too late.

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
| What it does best | Every lab code is matched, converted or given a new row correctly, with short plain reasons the doctor can sign off from. | Every lab code is matched, converted and explained correctly, and the nurse's sheet shows exactly what she should see in plain words. | Every lab code is matched, converted and explained correctly, so the file looks ready to load and the doctor can see why each choice was made. |
| What holds it back | On Opal's page, the tip to check the results inbox first is printed below the critical potassium it refers to. | On Opal's page, the tip to check the inbox before opening the critical potassium comes after the result, so it is read too late. | On Opal's page, the tip to check the inbox before opening the potassium result sits below that result, so the nurse reads it too late. |
| Why this grade | The load file follows the vendor's rules and the doctor's decisions without a material error. The nurse's sheet is plain and printable, and the message raises real gaps, such as results the test messages never cover. | The load file follows the vendor's rules with no mapping or conversion errors found. The check sheet is easy to print and use. The message raises real gaps, such as untested results, that many professionals would miss. | Over a hundred lab codes are mapped without a significant error, unit conversions are right, and the nurse's sheet is plain and printable. It also flags untested results and open questions many professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order scope: the 34 LINK rows match the 34 Waller Creek orders placed June 2025 to May 2026, leaving out urine culture and the stone profile as the kickoff notes say. The 3 NEW orders are the ones Dr. Herrera asked for.
- ORDERS fields: names, specimen codes (including SER+PLAS and UR24+SER), fasting (Y only for the lipid panel) and order-entry questions all agree with the Balcones list and the guide.
- RESULTS completeness: the 111 codes are exactly the set that can arrive under the 37 orders, including reflex and information lines. None are missing, extra or duplicated.
- RESULTS fields, checked by script: lab names, lab units, value types, term names, term units and Active status all match the source files with no mismatches.
- Conversion factors: ionized calcium 4.008, absolute counts 1000, urine albumin 10, and urine protein ratio, 24h protein and 24h creatinine 0.001 are all correct.
- NEW\_OBS: IDs 7407 to 7424 run on from 7406. Short labels are unique and within 12 characters, and LOINC, decimals and sections are right.
- File rules: file name, SITE tab, tab and column order, sort order and the 250-character comment limit all pass.
- Dr. Herrera's decisions on eGFR, tacrolimus, sirolimus, PTH, vitamin D, hepatitis B and C antibodies and hemolysis index are all carried out and explained in the comments.
- Check sheet: every result in the six messages was compared for row, value, units, range, flag and lab note. Conversions and rounding are correct (4.37, 2.20, 2.32, 1.43, &lt;3) and nothing is missing.
- Check sheet patient details, collection times, lab report numbers and performing labs match the messages.
- Page images: all 11 check sheet pages are readable, with each patient on a fresh page and room for pass, fail and comment.
- Message claims: 37, 34 and 3 orders; 111, 91, 18 and 2 results; 82 of 109 results tested; and the list of untested tests were all recounted and are correct.

Inspector 2:

- Orders: worked out scope from the orders export (WCL orders placed at least once, June 2025 to May 2026, less urine culture and stone profile). All 34 are linked once each, plus the 3 new tests; none missing or extra.
- Order details: names, specimen, fasting and order-entry codes all match the Balcones list and the guide's code lists.
- Results: every result code reported under the 37 orders, plus 9010 and 9020, has exactly one row (111), sorted, with none missing or extra. Counts of 91 MAP, 18 NEW and 2 SUPPRESS are right.
- Result rows: names, value types, lab units, chart units and term names match the sources exactly. No Inactive or In-house term is used, and numeric and text types agree.
- Conversion factors recalculated: 4.008, 1000, 10 and 0.001 are right, and all the others are correctly 1.
- New terms: IDs run 7407 to 7424 from the next free number. Labels are 12 characters or fewer and unique, names are unique, and units, decimals, LOINC codes and sections are right.
- File rules: file name, SITE tab, tab order, data-tab column headers and the 250-character comment limit all pass.
- Dr. Herrera's June 4 decisions (eGFR, tacrolimus, sirolimus, PTH, vitamin D, hepatitis B and C, hemolysis index) are all carried out.
- Check sheet: rebuilt all expected lines from the six messages with conversion and half-up rounding. All 127 lines match in order, value, units, range, flag and lab note.
- Check sheet pages: viewed all 11 page images. Each patient starts on a new page, headers repeat, pass, fail and comment space is there, and nothing is cut off or overlapping.
- Covering message: the counts (37, 34, 3, 111, 91, 18, 2, 82 of 109, 11 pages) and the list of untested results are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ORDERS tab has 37 rows: 34 LINK (every WCL order with a count above zero except L-196 stone risk and L-197 urine culture) and 3 NEW (11060 cystatin C with eGFR, 16040 hepatitis C antibody with reflex, 17100 free light chains). Left out: 12120, 13040, 14020, 15100, 17200, 17300, 20020, 21010 and the reflex-only 16045. Only 10310 Lipid Panel has FASTING = Y.
   - The work **agrees**
2. RESULTS tab has 111 rows, one per distinct result code under the 37 orders plus 9010 and 9020: 91 MAP, 18 NEW, 2 SUPPRESS (9010 Performing Site, 9020 Report Image Link). 9001 Fasting Status maps to existing term 1065.
   - The work **agrees**
3. NEW\_OBS tab has 18 terms, numbered 7407 to 7424 because 7406 is the highest in the export: 3005 anion gap, 3009 eGFR 2021, 3025 cystatin C, 3026 cystatin C eGFR, 3035 chol/HDL ratio, 3041 eAG, 3052 UIBC, 3070 tacrolimus LC/MS/MS, 3116 immature granulocytes %, 3202 hepatitis B surface antibody quant, 3205 and 3206 HCV RNA and log, 3220 kappa, 3221 lambda, 3222 ratio, 3318 UA mucus, 3344 collection duration, 9005 hemolysis index (ELEC section). Labels and number order within the range may vary.
   - The work **agrees**
4. Factors other than 1 fall on 10 rows: 3027 ionized calcium mmol/L to mg/dL 4.008 (about 4.0 to 4.01); 3330 urine albumin mg/dL to mg/L 10; 3334 protein/creatinine mg/g to g/g 0.001; 3340 and 3341 24-hour protein and creatinine mg to g 0.001; 3121 to 3125 absolute differential 10\*3/uL to cells/uL 1000. All other numeric rows, including mmol/L to mEq/L and ug/L to ng/mL, are 1.
   - The work **agrees**
5. Method and term decisions from the notes: eGFR 2021 and tacrolimus LC/MS/MS go to new terms, not 1015 or 1091. 25-OH vitamin D stays in 1025, PTH in 1024, sirolimus in 1093, hepatitis C antibody in 1104. Order L-172 is linked to 16020, but its numeric result needs a new term because 1102 is TEXT.
   - The work **agrees**
6. The check sheet covers 6 patients and 105 visible results (143 OBX lines less 38 suppressed performing-site and image-link lines), with 3 lab notes: Leon's ferritin, Opal's potassium, Curtis's hepatitis C antibody.
   - The work **agrees**
7. Converted values on the check sheet: Leon absolute neutrophils 4630, lymphocytes 1590, monocytes 600, eosinophils 300, basophils 50 cells/uL, and UPCR 2.20 g/g (range &lt;0.15, H); Priscilla urine albumin &lt;3 mg/L; Raymond 24-hour protein 2.32 g/24h (&lt;0.15, H) and creatinine 1.43 g/24h (0.80-2.00, N); Opal ionized calcium 4.37 mg/dL (4.65-5.29, L).
   - The work **agrees**
8. Opal's potassium 6.4 mEq/L shows with the critical flag HH (range 3.5-5.2), in red, with the lab's note that it was repeated, confirmed and phoned.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
