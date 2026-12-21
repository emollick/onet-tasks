# Assign DRGs to March hospital discharges

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › everyday assignment for O\*NET task 22894

> **O\*NET task:** Assign the patient to diagnosis-related groups (DRGs), using appropriate computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assign 33 discharged patients to diagnosis-related groups, log what drove each assignment and what changed, and prepare the billing import file. |
|:---|:---|
| Employer (invented) | Unaweep Specialty Hospital (long-term acute care), Grand Junction, CO |
| To hand over | Excel DRG log with month summary, and CSV billing import file |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HIM-2604-0117**  
> **Queue:** HIM / DRG assignment  **Priority:** High  
> **Opened:** Wed 04/08/2026 11:52 by Jeanette Brooks, HIM Director  
> **Due:** Fri 04/10/2026, noon  
> **Subject:** March discharges, DRGs
>
> Need the March discharges grouped and out the door. 33 of them. Coding is done, Curtis and Mei finished yesterday. Two still have queries open with Dr. Grant; handle those the way HIM-214 says.
>
> Your encoder login still isn't live (Ravi says next week), so he exported the V43 grouper tables for you. All of March is V43. Use those. Don't let V43.1 creep in. Weights and GMLOS in there match what's loaded in billing.
>
> Two things back:
>
> 1. **March DRG log, .xlsx.** Use the blank template, every discharge, every column, plus the month summary tab. I read it first, then Timothy Contreras in Case Management wants to see where his working DRGs moved and why, so keep the reasons short and specific. I also pull second-level review from the sole-driver column, so please be careful with it.
> 2. **Billing import file, .csv.** For Terry Medina in PFS. Layout is at the back of HIM-214. Terry loads it Friday afternoon and the bills drop that night. Last time somebody opened it in Excel and lost the leading zeros, so check it before you send.
>
> Codes are what they are. If something looks off, put it in Notes and I'll take it back to the coder. Don't regroup around it.
>
> Don't worry about site neutral or ICU days, Terry's group does that on their side.
>
> In budget meetings most of today and tomorrow. Attach both files to this ticket when done.
>
> JB
>
> **Attached**
> - March2026_discharge_abstracts.xlsx
> - MSDRG_V43_table_export.xlsx
> - HIM-214_DRG_assignment_procedure.docx
> - DRG_log_template.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DRG\_log\_template.xlsx](inputs/DRG_log_template.xlsx) · Excel workbook, 9 KB
- [HIM-214\_DRG\_assignment\_procedure.docx](inputs/HIM-214_DRG_assignment_procedure.docx) · Word document, 38 KB
- [MSDRG\_V43\_table\_export.xlsx](inputs/MSDRG_V43_table_export.xlsx) · Excel workbook, 26 KB
- [March2026\_discharge\_abstracts.xlsx](inputs/March2026_discharge_abstracts.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRGUPL\_202603.csv](output/DRGUPL_202603.csv) · CSV table, 1 KB
- [March2026\_DRG\_log.xlsx](output/March2026_DRG_log.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jeanette,
>
> All 33 March discharges are grouped on V43, and both files are ready. **Before Terry loads Friday, please look at three accounts.** They're FINAL, so they're in the import file and will bill that night unless you pull them.
>
> | Account | What looks off |
> |---|---|
> | 2600343 | Disposition 65 is a psychiatric hospital, which looks wrong for an ALS patient on a ventilator. The principal diagnosis also moved from J96.21 to G12.21 per Dr. Grant's addendum, taking it from 207 to 056 (RW -1.0740, the month's largest drop). Please confirm the addendum supports that. |
> | 2600323 | Endocarditis (I33.0) is principal in a patient with a prosthetic valve. If the record links the two, T82.6XXA would go first. That code isn't in Ravi's export, so I couldn't check the DRG effect. |
> | 2600331 | Sepsis with acute kidney failure, but no R65.20. If the record links them, 872 becomes 871. |
>
> I grouped these as coded. They're marked CODER CHECK in Notes, along with 2600337, which has no DRG effect.
>
> **Month summary**
>
> | Item | Result |
> |---|---|
> | FINAL / HOLD | 31 / 2 |
> | Case mix index, assigned DRGs | 1.0556 |
> | Case mix index, working DRGs | 1.0045 |
> | DRGs changed from working | 17 |
> | Sole-driver cases | 14 |
> | Short-stay outliers | 4 |
>
> **On hold for Dr. Grant, not in the import file**
> - **2600349 (Q-26-0188):** now 683. It moves to 682 if severe malnutrition is documented.
> - **2600370 (Q-26-0193):** now 193. It moves to 177 if Pseudomonas pneumonia is documented.
>
> **Sole-driver cases for second-level review**
> - **MCC:** 2600314, 2600323, 2600320, 2600334, 2600346, 2600343, 2600359, 2600367, 2600370 (on hold), 2600387
> - **CC:** 2600324, 2600363, 2600326, 2600375
>
> **Import file:** it has 31 rows. I checked it as plain text and against the log: leading zeros are intact, there are no quotes, and every row is 43.0. Terry should load it without opening it in Excel, which would strip the zeros again.
>
> "Completed by" and "Date" at the top of the log are blank for you to fill in.
>
> Files are in output/:
> - March2026_DRG_log.xlsx
> - DRGUPL_202603.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I regrouped all 33 cases from the supplied tables and every payment group, weight, sole-driver flag and short-stay flag matched. The billing file keeps its leading zeros and leaves out the two held cases. Doubtful codes are noted.
- **Nothing** (counts). I regrouped all 33 discharges independently and every payment group, weight, flag and driving code matched. The billing file follows the layout, keeps its leading zeros and leaves out the two held cases. Reasons and notes are short and specific.
- **Nothing**. I regrouped all 33 cases from the supplied tables, and every billing group, weight and flag matched. The billing file holds the 31 final cases with leading zeros intact, and the two open-query cases are held out correctly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 33 March discharges are grouped correctly, with accurate weights, sole-driver flags, reasons and month totals. The billing file holds the 31 final cases with leading zeros intact, the two open-query cases are held back, and doubtful codes are flagged. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 33 payment groups, weights, sole-driver flags and fallback groups match an independent regrouping from the supplied tables, including the exclusion and expired-patient traps. | All 33 discharges are grouped correctly, with exclusions, the expired-patient rule, surgical hierarchy and sole-driver flags handled right, and the billing file matches the log exactly. | All 33 discharges are grouped correctly, with exclusions, sole drivers and short-stay flags right, and the billing file matches the log exactly. |
| What holds it back | Completed-by and date are left blank, and a few change reasons, such as "No MCC coded", are terse for a case manager. | There is no short cover note pointing the director to the coder checks and holds before bills drop Friday night. | The "Completed by" and date lines are blank, and no short message points the director to the four coder checks before bills drop. |
| Why this grade | Every case is grouped correctly, both open-query cases are held out of the billing file, and leading zeros survive. Useful coder questions are flagged without changing codes. Most professionals would slip somewhere across 33 cases. | Every payment group, weight and flag I checked against the tables was right, both open-query cases were held out of billing, and the notes raise useful coding doubts. Most professionals would slip somewhere across 33 cases. | Every payment group, weight and flag I checked against the tables held up. Both open-query cases were kept out of billing, leading zeros survived, and doubtful codes were flagged, not changed. Most professionals would slip somewhere across 33 cases. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 33 payment groups, weights, sole-driver flags and stay-length flags matched an independent rework from the supplied tables. The billing file is clean, with both held cases left out. Doubtful codes are flagged for the director, as she asked.
- **Nothing** (counts). I regrouped all 33 discharges independently and every billing group, weight and flag matched. The billing file follows the required layout with zeros intact, open queries are held back, and doubtful codes are flagged for the director.
- **Nothing**. All 33 payment groups, weights, short-stay flags and review flags match the hospital's tables when recomputed. The billing file is correctly formatted, leaves out the two held cases, and doubtful codes are flagged as requested.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 33 discharges are grouped correctly, with accurate weights, sole-driver flags, short-stay flags and month totals. The billing file is ready to load, and doubtful codes are flagged rather than changed. Checking against the source tables turned up no mistakes.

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
| What it does best | Every one of the 33 cases is grouped correctly, including the exclusion, cardiac-arrest and ventilator traps, and the sole-driver column can be trusted. | All 33 discharges are grouped correctly, including the exclusion, ventilator, surgical and expired-patient traps, and the sole-driver column can be relied on. | All 33 cases are grouped correctly, including the exclusion, expired-patient, ventilator and surgical traps, and the sole-driver column can be trusted for second-level review. |
| What holds it back | Accounts with doubtful coding sit in the live import file, so the director must act on the message before Friday's load. | A few change reasons and notes run longer than the one short line the procedure asks for. | Three questionable accounts stay in Friday's billing file, so the director must act quickly, and weights and differences are typed values rather than formulas. |
| Why this grade | All payment groups, weights and stay flags check out against the tables. The billing file is clean and ready to load. Suspicious codes were flagged rather than changed, as asked. Most professionals would miss at least one trap. | Every payment group, weight and stay flag I checked matches the supplied tables, and the billing file is clean. Open queries are held correctly, and doubtful codes are raised before billing. Most professionals would slip somewhere. | Every billing group, weight and flag I checked follows the hospital's tables and procedure. The billing file is clean, held cases are left out, and doubtful codes are flagged without being changed. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built an independent grouper from the V43 export (CC/MCC levels, PDX exclusions, alive-only rule, procedure and surgical hierarchy, pre-MDC) and ran it on all 33 abstracts: every MDC, DRG, title, type and severity level matches the log
- Recomputed driving codes, sole-driver Y/N/NA and DRG IF LOST for every discharge: all match, with 14 sole-driver cases (10 MCC, 4 CC), and the message lists the same accounts
- Recomputed LOS, RW, GMLOS, 5/6 GMLOS and SSO: all match; 4 short-stay outliers (2600350, 2600363, 2600375, 2600379)
- Compared MRN, payer, dates, disposition, PDX, working DRG and status with the abstract export, plus row order: no differences
- Recomputed the changed flag and RW change for every row: 17 changed, all values match; checked procedure dates and excluded codes named in the reasons against the abstracts, all correct
- Traced the Month Summary formulas: 33 / 31 / 2, CMI 1.0556 assigned and 1.0045 working, 17, 14, 4, all confirmed
- Checked the import file as raw text: HIM-214 header, 31 FINAL rows in log order, both HOLD accounts left out, leading zeros kept, no quotes, 43.0 on every row, no decimal points in PDX, 4-decimal weights, correct file name
- Checked the two query cases: 2600349 goes 683 to 682 with E43, and 2600370 goes 193 to 177 with J15.1 as PDX; query numbers are right
- Checked the coder-check notes and message claims (disposition 65, the 2600343 change of -1.0740 as the largest drop, T82.6XXA not in the export, 872 to 871 with R65.20, no DRG effect on 2600337): all hold
- Checked the workbook layout against the template: all 26 columns and the summary tab are present, text-formatted DRG/MDC/DISP keep their leading zeros, and row heights fit the wrapped text

Inspector 2:

- Wrote an independent V43 grouper from the exported tables (hierarchy, procedures, CC/MCC, exclusions, alive-only rule) and ran all 33 discharges: every MDC, DRG, title, type and severity level matched the log
- Recomputed driving codes, sole-driver flag and DRG IF LOST for every case: all matched, 14 sole-driver cases, same accounts as listed in the message
- Recomputed LOS, 5/6 GMLOS and short-stay flags: all matched, 4 outliers
- Checked MRN, payer, dates, disposition, PDX, weights, GMLOS, working DRG, changed flag, RW change and status against inputs: no differences
- Checked row order (discharge date, then account): correct
- Month summary formulas traced and recomputed: 33 / 31 / 2, CMI 1.0556 assigned and 1.0045 working, 17 changed, 14 sole-driver, 4 SSO: all correct
- Billing CSV rebuilt from scratch and compared line by line: 31 FINAL rows identical, leading zeros kept, 4-decimal weights, no quotes, 43.0 throughout, HOLD cases excluded, file name per HIM-214
- Open queries 2600349 (to 682) and 2600370 (to 177): query numbers and target DRGs verified by regrouping
- Reasons for change and CODER CHECK notes read against codes, exclusions and procedure dates: accurate (disposition 65 is psychiatric hospital, R65.20 would give 871, T82.6XXA is not in the export)
- Rendered the log: the Reason and Notes text is readable and not cut off, and the template columns and summary tab are all present
- Message figures and claims compared with the files: consistent

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Final DRGs by account, in log order: 2600317=207, 2600331=872, 2600314=539, 2600324=178, 2600312=870, 2600350=208, 2600323=288, 2600363=191, 2600320=573, 2600326=857, 2600341=292, 2600315=004, 2600334=371, 2600346=177, 2600325=623, 2600356=178, 2600337=853, 2600343=056, 2600349=683 (HOLD), 2600327=593, 2600359=314, 2600367=862, 2600375=560, 2600360=189, 2600345=463, 2600379=095, 2600370=193 (HOLD), 2600384=603, 2600358=207, 2600383=949, 2600374=920, 2600387=871, 2600353=571. Each follows from PDX\_ASSIGN, the MDC hierarchy, the procedures and the CC/MCCs that survive exclusion.
   - The work **agrees**
2. 17 DRGs differ from working: 2600324 177>178 (J15.1 excluded by PDX J69.0); 2600312 871>870 and 2600358 177>207 (ventilation over 96 hours); 2600350 207>208 (ventilation 71 hours); 2600320 592>573 (skin graft); 2600326 862>857, 2600325 638>623, 2600345 539>463 and 2600353 592>571 (excisional debridement, with 2600353 at CC level only); 2600341 291>292 (I50.33 excluded by PDX I13.0); 2600315 207>004 (tracheostomy done in house); 2600356 177>178 (I46.9 not counted because the patient expired); 2600337 870>853 (O.R. procedure outranks ventilation); 2600343 207>056 (PDX changed to G12.21); 2600349 682>683 (E46 is only a CC); 2600327 592>593 (stage 3 ulcers excluded by PDX L89.154); 2600367 863>862 (E43).
   - The work **agrees**
3. 14 sole-driver cases (code, then DRG if lost): 2600314 L89.154>540; 2600324 E44.0>179; 2600323 N17.0>289; 2600363 J96.11>192; 2600320 E43>574; 2600326 E44.0>858; 2600334 E43>372; 2600346 G93.41>178; 2600343 J96.21>057; 2600359 N18.6>315; 2600367 E43>863; 2600375 E44.0>561; 2600370 J96.21>194; 2600387 R65.20>872.
   - The work **agrees**
4. Case mix index for all 33 discharges: assigned DRGs 1.0556 (weights sum to 34.8340, divided by 33); working DRGs 1.0045 (weights sum to 33.1478, divided by 33).
   - The work **agrees**
5. 4 short-stay outliers (LOS at or below 5/6 of GMLOS): 2600350 (12 against 17.3), 2600363 (9 against 13.3), 2600375 (16 against 18.2), 2600379 (18 against 19.7).
   - The work **agrees**
6. 2 HOLD cases: 2600349, query Q-26-0188, would move from 683 to 682 if severe malnutrition (E43) is documented; 2600370, query Q-26-0193, would move from 193 to 177 if Pseudomonas pneumonia (J15.1) is documented.
   - The work **agrees**
7. Import file DRGUPL\_202603.csv has 31 FINAL rows plus a header, leading zeros kept (MDC 00 and DRG 004 for 2600315; DRGs 056 and 095), GRPR\_VER 43.0 and PDX without the decimal. The 2 HOLD accounts are left out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
