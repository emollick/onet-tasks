# Correct a faulty infusion drug-file update

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacists](../README.md) › demanding assignment for O\*NET task 20406

> **O\*NET task:** Update or troubleshoot pharmacy information databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find what a vendor update broke in a home infusion pharmacy's drug file, build correction loads, and identify affected patients and orders. |
|:---|:---|
| Employer (invented) | Kern Bluffs Home Infusion, Bakersfield, CA |
| To hand over | Two CSV load files, an Excel workbook and a two-page Word memo |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 21 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Covering pharmacist, informatics  
> **From:** Danielle Rogers  
> **Date:** Tuesday, June 16, 2026, 11:00  
> **Re:** Drug file, yours from today. Thank you!!
>
> Hi, and sorry to hand this to you half done. My leave started early and I'm out from noon with no phone.
>
> Short version: we loaded the June Corvant content on the 1st and the IV room has been grumbling ever since. Hiroshi wants one person to sort it out instead of everyone patching their own corner. He's paused tomorrow's batch (those orders moved to Thursday) and has OK'd an emergency load for Wednesday night. Whatever can't go in that goes in Friday's standard load. Both files are due Wednesday at 5 pm.
>
> What he needs from you:
>
> 1. **The two correction load files (.csv)**, Wednesday night's emergency one and Friday's standard one. Layout is in my site guide. Frank will load exactly what you give him, so they have to be ready to go.
> 2. **A workbook (.xlsx)** with the detail behind it:
>    - every row you're changing, what it says now, what it should say and why
>    - any order that has to be changed, held or made by hand, and when
>    - what we've sent out since June 1 that didn't match what was ordered, by patient, including what's still in the home or in the outgoing fridge
>    - a line back on each open help desk ticket, so people stop asking me
> 3. **A memo to Hiroshi (.docx, two pages max)**: what happened, who gets called and in what order, what has to happen between now and Friday night, what he has to decide, and how we avoid doing this again on July 1. He'll work from the memo, and he'll start on the calls before he opens the workbook.
>
> Everything I have is in the folder. The drug file exports are from May 29 (the last one before the load) and this morning. Orders, worksheet log and edit log were all pulled around 10:45 today. Randy did a shelf check yesterday, reading off the actual boxes, bless him. The override register is mine and it's, um, mostly up to date. Policy PP-418 is there too.
>
> Carolyn's nurses make the patient calls, Hiroshi does the prescribers. Randy's in the IV room until 4:30. Judy can be your second pharmacist Wednesday night.
>
> I owe you lunch. Several lunches.
>
> Danielle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvant\_release\_notes\_2026.06.pdf](inputs/Corvant_release_notes_2026.06.pdf) · PDF, 5 KB
- [InfuTrak\_drugfile\_site\_guide.docx](inputs/InfuTrak_drugfile_site_guide.docx) · Word document, 38 KB
- [PP-418\_drug\_file\_changes.pdf](inputs/PP-418_drug_file_changes.pdf) · PDF, 4 KB
- [active\_orders\_20260616.xlsx](inputs/active_orders_20260616.xlsx) · Excel workbook, 19 KB
- [drugfile\_export\_20260529.csv](inputs/drugfile_export_20260529.csv) · CSV table, 18 KB
- [drugfile\_export\_20260616.csv](inputs/drugfile_export_20260616.csv) · CSV table, 18 KB
- [helpdesk\_export\_202606.txt](inputs/helpdesk_export_202606.txt) · text, 6 KB
- [iv\_shelf\_check\_20260615.xlsx](inputs/iv_shelf_check_20260615.xlsx) · Excel workbook, 10 KB
- [load\_log\_20260601.txt](inputs/load_log_20260601.txt) · text, 1 KB
- [local\_override\_register.xlsx](inputs/local_override_register.xlsx) · Excel workbook, 8 KB
- [order\_edit\_log\_202606.csv](inputs/order_edit_log_202606.csv) · CSV table, 6 KB
- [worksheet\_log\_202606.csv](inputs/worksheet_log_202606.csv) · CSV table, 62 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Drug\_file\_correction\_workbook\_20260616.xlsx](output/Drug_file_correction_workbook_20260616.xlsx) · Excel workbook, 77 KB
- [DRUGFILE\_EMG\_20260617.csv](output/DRUGFILE_EMG_20260617.csv) · CSV table, 2 KB
- [DRUGFILE\_STD\_20260619.csv](output/DRUGFILE_STD_20260619.csv) · CSV table, 7 KB
- [Memo\_Duncan\_drug\_file\_20260616.docx](output/Memo_Duncan_drug_file_20260616.docx) · Word document, 41 KB

Memo\_Duncan\_drug\_file\_20260616.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Duncan_drug_file_20260616.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Duncan_drug_file_20260616.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The two load files, the workbook and the memo to Hiroshi are done. Nothing has been called, ordered, pulled or loaded yet, and three things can't wait for the rest.
>
> **Now**
> - **PC-10918 needs emergency evaluation, not a loaner pump.** This patient's PN has had double the ordered calcium and magnesium every night since June 3. The in-line filter has clogged twice and the patient was short of breath Sunday night, which fits calcium phosphate particles. No PN tonight.
> - **At least 10 AmBisome vials have to be ordered by 2:00 pm.** PC-10717 is short for Thursday. As the file stands, InfuTrak would swap in conventional amphotericin B at 300 mg with no warning.
> - **Six staged orders have to come out of the outgoing fridge before the 4:30 van.** The memo lists them.
>
> **What I found**
> - **Rows:** 63 need fixing: 12 in Wednesday's emergency load and 51 in Friday's.
> - **Patients:** 37 got something 10% or more off what was ordered, and 34 more were off by less.
> - **Reloading May won't fix it.** Five May values are wrong today, including the cefazolin 10 g volume. One hood fix used that old volume and gave PC-10481 double doses.
> - **Order edits:** seven doses were changed with no prescriber order. They have to go back as each row is fixed, and the workbook gives the timing.
>
> **Hiroshi's decisions**
> 1. Which wrong bags to replace.
> 2. Whether the PN is a recall. The California rule I cite is from memory, so please check it.
> 3. Whether a pharmacist can type corrected dates on labels that are right on volume.
> 4. Whether to accept a 10-day fridge limit instead of 14. I built the files on current USP &lt;797>, so I need any "no" before 5:00 pm Wednesday.
> 5. Whether the 12 emergency rows are the right ones.
>
> **What to check**
> - Bag contents are worked out from the labels Randy read Monday. Bag counts in homes assume doses were used on schedule, so ask on each call.
> - The worksheet log skips 53 numbers. I treated those as voided; Frank should confirm, because a missing sheet could be a missing patient.
> - The by-hand worksheets have my calculation only. Each needs a second pharmacist to rework it.
>
> Files are in output/:
> - DRUGFILE_EMG_20260617.csv
> - DRUGFILE_STD_20260619.csv
> - Drug_file_correction_workbook_20260616.xlsx
> - Memo_Duncan_drug_file_20260616.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 2 |
| Without it | 17 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. Both load files are correct, and the urgent calls, hand calculations and order fixes are sound. One gap matters: five patients on intravenous antibiotics or antifungals would silently miss their next supply unless their batch dates are moved.
  - Add the next batch date (June 25 or 26) for the five paused orders to Friday night's release step, so those patients' following week of medicine gets made. (10 minutes)
- **17 minutes** (counts). Both load files are correct and the urgent patient calls are right. But five patients could miss their next supply, and the memo hides a remaining double-dose risk from the person in charge. Both are quick to fix.
  - Add the new next-batch dates for the five paused orders to Friday night's steps, so those patients' following supplies actually get printed and made. (8 minutes)
  - Correct the memo's claim that Wednesday covers everything badly wrong, and warn that small calcium and magnesium vials still double doses until Friday. (6 minutes)
  - Add to the memo's approval request the seven intravenous nutrition runs whose sodium and potassium units will be corrected by pen. (3 minutes)
- **20 minutes**. The load files are correct and the urgent patient calls are right and well ordered. A few short additions are needed so five patients don't miss next week's supply and the memo's reader knows one remaining doubling risk.
  - Add the next batch date (June 25 or 26) for the five paused orders when they are switched back on, so those patients' next week of medicine gets made. (10 minutes)
  - Warn in the memo that small calcium and magnesium vials stay wrong until Friday, and say to block them or reject any nutrition sheet naming them. (6 minutes)
  - Ask the pharmacist-in-charge, in the memo's third decision, to also approve seven intravenous nutrition runs whose printed units will be corrected by pen. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says Wednesday's fix covers every drug 10% or more off. Small calcium and magnesium vials stay wrong until Friday, and the system may switch to them if large vials run short, doubling doses again. Only the workbook warns of this. *(missing)*
2. Five orders are paused, made by hand, then simply switched back on Friday night. Nobody is told to move their next batch date, which will have passed, so no worksheet would print for the patients' next supply. *(missing)*

Slips that would do no harm:

1. The memo asks the pharmacist-in-charge to approve exceptions for hand-typed dates. It leaves out seven intravenous nutrition runs whose sodium and potassium lines will print the wrong unit and be corrected by pen. The amounts themselves are right. *(missing)*
2. The memo says every new powder drug will arrive wrong until the vendor's fuller feed comes. That is overstated: of June's two new powders, the daptomycin volume was correct and only the penicillin volume was wrong. *(fact or figure)*

The verdict: Both correction files are accurate and ready to load, and the urgent patients are found and ranked correctly. The memo omits a remaining risk of doubled calcium and magnesium before Friday, and five paused orders could miss their next supply.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It puts the patient with clogged filters and breathlessness first, and supplies load files that correct to the actual vial labels instead of restoring May's values. | It puts the patient in danger first, then gives ready-to-load files and a dated call and action plan that avoids simply restoring May's values. | It spots the life-threatening nutrition case hidden in a pump ticket, puts it first, and supplies load files corrected to actual vial labels. |
| What holds it back | Five paused orders get switched back on with no instruction to move their next batch date, so those patients' following supply might never print. | The memo overstates Wednesday's fix on small calcium and magnesium vials, and paused orders are switched back on without resetting their next batch dates. | Five paused orders are switched back on without resetting their next batch date, so those patients' next supply could be missed. |
| Why this grade | It catches the life-threatening cases, gives ready-to-load files and sets out calls in a usable order. The missed batch dates and overstated Wednesday fix matter, but are easily corrected; most professionals would miss more. | It catches the life-threatening nutrition case, the dangerous drug swap and the outdated May values, and both load files look ready to use. Two follow-up gaps matter but can be fixed quickly; most pharmacists would miss more. | The load files are ready to use and avoid the trap of restoring May's wrong values. Urgent patients come first. The missed batch dates and small-vial warning matter, but are easily fixed; most pharmacists would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The load files, calculations and call order are sound and usable. But the memo drives today's actions, and it leaves six patients without arranged fluid tonight and asks for an approval without saying some doses are off.
  - Add a step to today's timetable and order list: who prepares replacement fluid for the six patients told to skip tonight's nutrition, and that it goes on the 4:30 van. (15 minutes)
  - Tell the pharmacist-in-charge in decision 3 that six of the ten packed orders also hold doses 5% to 8% off, including one for meningitis. (6 minutes)
- **25 minutes** (counts). The load files are sound and the calls are well ordered. But the memo drives today's actions, and it leaves six patients without a way to get fluid tonight and hides dose errors in orders awaiting approval.
  - Add a step, with a named person, to prepare tonight's replacement fluid for the six nutrition patients and get it on the 4:30 van, in the memo and the workbook. (15 minutes)
  - Tell Hiroshi in the memo that six of the ten packed orders he is asked to release are also 5% to 8% off in dose, naming them and the meningitis patient. (10 minutes)
- **30 minutes**. The load files, calculations and call order are sound and ready to use. But tonight's replacement fluid has nobody assigned to make or deliver it, and the memo asks for a release without saying some doses are off.
  - Add a step to make replacement fluid and send it on today's 4:30 van for the six nutrition patients told to hang nothing tonight, in the memo and the workbook's action list. (20 minutes)
  - Tell the pharmacist-in-charge, in the memo, that six of the ten packed orders he is asked to release are also 5% to 8% off dose, including one for meningitis. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks the pharmacist-in-charge to release 10 packed orders with corrected dates, as if only the date were wrong. Six also hold doses 5% to 8% off, including one for meningitis. He should be told he is approving those too. *(missing)*
2. Six intravenous-nutrition patients are told to hang nothing tonight, and prescribers are asked for replacement fluid. No step makes or delivers that fluid on today's van, though some of these patients have severe gut losses. Corrected nutrition arrives only Wednesday. *(missing)*

Slips that would do no harm:

1. The memo asks for a policy exception for 20 Thursday and Friday runs. It leaves out seven nutrition runs that will still print the wrong unit for sodium and potassium, to be fixed by pen. The amounts are right. *(missing)*
2. The memo says every new powder drug will arrive with a wrong volume until the vendor sends a fuller feed. One of June's two new powders, daptomycin 350 mg, arrived with the correct volume. *(fact or figure)*

The verdict: The correction files, dose errors and call order are right, and the most endangered patient comes first. But the memo hides that six orders due out today are slightly off-dose, and it arranges no replacement fluid tonight for six nutrition patients.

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
| What it does best | It puts the patient with clogged filters and breathlessness first, and delivers two correct, loadable files that avoid bringing back May's wrong values. | Both load files are right against the vial labels, and the memo opens with the one patient in real danger from the nutrition bags. | It spots the nutrition patient in danger and delivers load-ready files that avoid the traps in simply restoring May's values. |
| What holds it back | The memo hides that six of ten orders to be re-dated are also 5 to 8% off in dose, and leaves tonight's replacement fluid unarranged. | Six nutrition patients are told to hang nothing tonight with no plan to supply fluid, and six releases hide small dose errors from the approver. | It stops tonight's nutrition for six patients without arranging replacement fluid, and does not say six released orders are also 5% to 8% off dose. |
| Why this grade | The load files are correct, the dangerous patient is caught, and every order and ticket has an action. Two memo gaps need a quick question, but most experienced pharmacists would miss more in one afternoon. | It catches traps most pharmacists would miss, such as old values that were also wrong and a possibly fatal drug swap. The load files are ready to use. The gaps are real but can be fixed during the calls. | The load files follow the labels and the policy limits, and the memo puts the most dangerous patient first. Most pharmacists would miss some of these hidden errors. The two gaps are real but can be fixed by phone. |

<details>
<summary>1 report that did not hold when checked</summary>

- The worksheet log skips 53 numbers, and the work itself says a missing sheet could be a missing patient that Frank should confirm. The memo never mentions this and gives nobody the task. It states '37 patients' without any caveat. The check belongs in the memo's action table.
  - Dropped: All 100 orders in the log have unbroken supply, so no active patient is missing. The gap is disclosed in the message and workbook.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Diffed the May 29 and June 16 exports by field. 63 rows need correcting (61 existing plus 2 new), and IV01216 and IV01351 are rightly left alone. This matches the two files.
- Checked the load file layout: 12 and 51 rows, same 23 columns in order, 11-digit NDCs, no duplicate ITEM\_ID, LOCAL\_OVR/SRC/EFF\_DATE set correctly, file names correct. Only fields that needed changing were changed.
- Checked every corrected volume and strength against Randy's shelf labels, including cefazolin 10 g = 50 mL, AmBisome = 12.5 mL and K phosphate 4.7 mEq/mL. All correct. No refrigerated date over 10 days remains.
- Recalculated all 233 worksheets from volume used and label strength. I got 37 patients at 10% or more, 34 under 10%, 277 bags in 30 homes, 77 bags to pull, 200 late label dates and 53 missing worksheet numbers. All match the work.
- Traced the order edit log. The seven dose edits without a prescriber order are correctly identified, with correct restore values and timing.
- Recalculated the manual worksheets, the PN draws and sterile water volumes I sampled, and the main stock-to-order lines. All correct.
- Compared the Thursday and Friday run list with active orders. All 65 due orders are present, plus 12 extra replacement runs.
- Checked ticket replies against the help desk export. Every open ticket has an answer and the content is correct.
- Viewed both memo pages and several workbook pages. The memo is two pages, readable, with no overlap.
- Compared the decisions put to Hiroshi in the memo and message with the workbook's Order actions and run list. Found gaps, listed below.

Inspector 2:

- Rebuilt the May 29 to June 16 file comparison and checked all 63 load rows against the June export and the shelf-check labels: volumes, strengths, units, groups and dating are right. Layout, 11-digit NDCs and the 12-row emergency limit are also right.
- Traps in restoring May values (cefazolin 10 g volume 50 not 100, AmBisome 12.5, K phosphate 4.7, ertapenem NS only, 10-day dating): all handled correctly.
- Recalculated all 233 worksheets from volume used and label strength: 37 patients at 10% or more and 34 under 10%, same as submitted.
- Label dates: 200 worksheets past the limit and six 14-day fills used past 10 days, same as submitted.
- Bags at 10% or more off still in homes: the workbook's lines add up to 277 bags for 30 patients. The fridge count is 16 staged worksheets, with 77 bags to pull. Both match.
- Seven dose edits with no prescriber order traced to the edit log: restored doses and timing are right.
- Thursday and Friday run list against active orders: no order missing, and the draws I checked are right.
- PN by-hand volumes, manual worksheet vial counts and stock quantities (AmBisome, calcium, magnesium, PN bases) spot-checked: right.
- Memo call groups add to 43 patients (37 plus 6). The memo is two pages and readable.
- Checked the memo's decision 3 against the volumes on the 10 staged orders it asks to release: six of the 10 are not right on volume, and the memo does not say so.
- Looked in the memo and workbook for how the six PN patients told to skip tonight's bag get replacement fluid: nothing found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FAULT WORKS. The June file was loaded in FULL mode, which wiped 46 locally protected rows and took in redefined vendor fields. The worksheet divides dose by STR\_QTY/VOL\_ML, or by ALT\_QTY\_PER\_ML for PN electrolytes. The IV room mixes from the box, so true concentration is the label's.<br>ROWS TO CORRECT: 57 in all (12 emergency + 45 standard is the expected split).
   - The work **agrees**
2. EMERGENCY, DRUGFILE\_EMG\_20260617.csv, 12 rows: IV01100 CEFTRIAXONE 10 G: VOL\_ML 95->100, BUD\_REF\_D 30->10; IV01071 CEFAZOLIN 10 G: VOL\_ML 45->50, BUD\_REF\_D 30->10; IV01076 CEFEPIME 2 G: VOL\_ML 10->12.5, BUD\_REF\_D 14->10; IV01085 CEFTAZIDIME 6 G: VOL\_ML 26->30, BUD\_REF\_D 14->10; IV01439 PENICILLIN G POTASSIUM 20 MU: VOL\_ML 31.5->40, BUD\_REF\_D 14->10, SUBST\_GRP PENG->PENG-K; IV01440 PENICILLIN G POTASSIUM 5 MU: VOL\_ML 8.2->10, BUD\_REF\_D 14->10, SUBST\_GRP PENG->PENG-K; IV01043 AMPICILLIN-SULBACTAM 3 G: VOL\_ML 6.4->8, STR\_QTY 2->3; IV01453 PIPERACILLIN-TAZOBACTAM 40.5 G: VOL\_ML 152->180, STR\_QTY 36->40.5, BUD\_REF\_D 28->10; IV01558 VANCOMYCIN 10 G: VOL\_ML 95->100, BUD\_REF\_D 30->10; IV01037 AMPHOTERICIN B LIPOSOMAL 50 MG: VOL\_ML 12->12.5, BUD\_REF\_D 14->10, SUBST\_GRP AMPHB->AMPHB-LIPO; IV01059 CALCIUM GLUCONATE 10% 100 ML: ALT\_QTY\_PER\_ML 0.2325->0.465; IV01364 MAGNESIUM SULFATE 50% 50 ML: ALT\_QTY\_PER\_ML 2.03->4.06, BUD\_REF\_D 14->10. Calcium and magnesium units return to MEQ.
   - The work **agrees**
3. STANDARD, DRUGFILE\_STD\_20260619.csv, dose-affecting rows: IV01105 CEFTRIAXONE 2 G: VOL\_ML 19.2->20, BUD\_REF\_D 30->10; IV01095 CEFTRIAXONE 1 G: VOL\_ML 9.6->10, BUD\_REF\_D 30->10; IV01068 CEFAZOLIN 1 G: VOL\_ML 2.5->3, BUD\_REF\_D 30->10; IV01078 CEFOXITIN 10 G: VOL\_ML 93->100, BUD\_REF\_D 14->10; IV01441 PENICILLIN G SODIUM 5 MU: VOL\_ML 8.2->10, BUD\_REF\_D 14->10, SUBST\_GRP PENG->PENG-NA; IV01042 AMPICILLIN 10 G: VOL\_ML 94->100; IV01088 CEFTAZIDIME-AVIBACTAM 2.5 G: VOL\_ML 10->12, STR\_QTY 2->2.5; IV01402 NAFCILLIN 10 G: VOL\_ML 93->100, BUD\_REF\_D 14->10; IV01431 OXACILLIN 10 G: VOL\_ML 93->100, BUD\_REF\_D 14->10; IV01044 AZITHROMYCIN 500 MG: VOL\_ML 4.8->5; IV01064 CASPOFUNGIN 50 MG: VOL\_ML 10.8->10, BUD\_REF\_D 14->10; IV01065 CASPOFUNGIN 70 MG: VOL\_ML 10.8->10, BUD\_REF\_D 14->10; IV01524 TIGECYCLINE 50 MG: VOL\_ML 5.3->5; IV01054 CALCIUM GLUCONATE 10% 10 ML: ALT\_QTY\_PER\_ML 0.2325->0.465; IV01051 CALCIUM CHLORIDE 10% 10 ML: ALT\_QTY\_PER\_ML 0.68->1.36; IV01363 MAGNESIUM SULFATE 50% 10 ML: ALT\_QTY\_PER\_ML 2.03->4.06, BUD\_REF\_D 14->10; IV01356 MAGNESIUM SULFATE 4 G/100 ML SWFI PREMIX: ALT\_QTY\_PER\_ML 0.1625->0.325; IV01575 PENICILLIN G POTASSIUM 20 MU (ALT SOURCE): VOL\_ML 31.5->40, BUD\_REF\_D 14->10, SUBST\_GRP PENG->PENG-K.
   - The work **agrees**
4. STANDARD, dating or group rows only: IV01556 VANCOMYCIN 1 G: BUD\_REF\_D 30->10; IV01030 AMPHOTERICIN B 50 MG: SUBST\_GRP AMPHB->AMPHB-CONV; IV01392 MICAFUNGIN 100 MG: BUD\_REF\_D 14->10; IV01127 DAPTOMYCIN 500 MG: BUD\_REF\_D 14->10; IV01250 GANCICLOVIR 500 MG: BUD\_REF\_D 14->10; IV01433 PANTOPRAZOLE 40 MG: BUD\_REF\_D 14->10; IV01132 DEFEROXAMINE 2 G: BUD\_REF\_D 14->10; IV01381 METHYLPREDNISOLONE SOD SUCC 1 G: SUBST\_GRP MPRED->MPRED-SS; IV01393 MILRINONE 1 MG/ML 50 ML: BUD\_REF\_D 14->10; IV01186 DOBUTAMINE 12.5 MG/ML 40 ML: BUD\_REF\_D 14->10; IV01273 HYDROMORPHONE PF 10 MG/ML 50 ML: BUD\_REF\_D 30->10; IV01272 HYDROMORPHONE 2 MG/ML 20 ML: BUD\_REF\_D 30->10; IV01394 MORPHINE PF 25 MG/ML 20 ML: BUD\_REF\_D 30->10; IV01220 FENTANYL 50 MCG/ML 50 ML: BUD\_REF\_D 30->10; IV01531 TOBRAMYCIN 40 MG/ML 30 ML: BUD\_REF\_D 30->10; IV01251 GENTAMICIN 40 MG/ML 20 ML: BUD\_REF\_D 30->10; IV01021 AMIKACIN 250 MG/ML 4 ML: BUD\_REF\_D 30->10; IV01426 ONDANSETRON 2 MG/ML 20 ML: BUD\_REF\_D 14->10; IV01218 FAMOTIDINE 10 MG/ML 20 ML: BUD\_REF\_D 14->10; IV01318 KETOROLAC 30 MG/ML 1 ML: BUD\_REF\_D 14->10; IV01414 OCTREOTIDE 1 MG/ML 5 ML: BUD\_REF\_D 14->10; IV01243 FOSCARNET 24 MG/ML 250 ML BTL: BUD\_REF\_D 30->10; IV01259 HEPARIN 5,000 UNITS/ML 10 ML: BUD\_REF\_D 14->10; IV01256 HEPARIN 1,000 UNITS/ML 30 ML: BUD\_REF\_D 14->10; IV01438 PENICILLIN G BENZATHINE 2.4 MU/4 ML SYR (IM): SUBST\_GRP PENG->PENG-BZ; IV01376 METHYLPREDNISOLONE ACETATE 80 MG/ML 5 ML: SUBST\_GRP MPRED->MPRED-AC; IV01580 DAPTOMYCIN 350 MG: BUD\_REF\_D 14->10.
   - The work **agrees**
5. Acceptable variations: BUD\_REF\_D of 9 instead of 10 where May had 9; any clear separate group codes; leaving a group code alone where its dangerous partner has already been split off (so conventional amphotericin, and one of the two methylprednisolone rows, are optional); correcting the unit text to MEQ on sodium/potassium rows (numbers unchanged); ampicillin, azithromycin and other short-dated items keep 3 and 7 days. Do NOT change IV01472 (K 4.7) or IV01216 (NS only). A marker can accept a total of roughly 53 to 64 rows.
   - The work **agrees**
6. CHECK DRAWS AFTER THE FIX: penicillin 24 MU 48.0 mL (June 37.8); cefepime 2 g 12.5 (10.0); cefazolin 2 g 10.0 (9.0); ceftazidime 6 g 30.0 (26.0); ampicillin-sulbactam 3 g 8.0 (9.6); pip-tazo 13.5 g 60.0 (57.0; 67.5 if only the volume is fixed); vancomycin 1250 mg 12.5 (11.9); liposomal amphotericin 300 mg 75.0 (72.0); calcium 10 mEq 21.5 (43.0); magnesium 10 mEq 2.5 (4.9).<br>SIZE OF ERROR IN JUNE (delivered against ordered): penicillin 20 MU -21%, 5 MU -18%, cefepime -20%, cefazolin 1 g -17% (no orders), ceftazidime -13%, cefazolin 10 g -10%, cefoxitin/nafcillin/oxacillin -7%, ceftriaxone 10 g, vancomycin and pip-tazo -5%, ceftriaxone 1 and 2 g and liposomal amphotericin -4%, caspofungin +8%, ampicillin-sulbactam +20%, PN calcium and magnesium +100%.
   - The work **agrees**
7. WHY THOSE 12. Seventeen dose-wrong items have Thursday or Friday orders. The five left out have one order each and are under 10% off: O-55143 (PC-10472) CEFTRIAXONE 1 G batch 06/18; O-55142 (PC-10466) CEFTRIAXONE 2 G batch 06/19; O-55248 (PC-10675) NAFCILLIN 10 G BULK batch 06/18; O-55271 (PC-10708) CEFOXITIN 10 G BULK batch 06/19; O-55273 (PC-10720) CASPOFUNGIN 50 MG batch 06/18. They go on hold, on a two-pharmacist manual worksheet (correct draws: ceftriaxone 2 g 20.0 mL, ceftriaxone 1 g 10.0, nafcillin 12 g 120.0, cefoxitin 8 g 80.0, caspofungin 50 mg 10.0), or for the two ceftriaxone orders move to the corrected 10 g item. Items wrong only on dating print long dates until Friday; a pharmacist overtypes the label to 10 days or fewer on Thursday/Friday worksheets.
   - The work **agrees**
8. AMPHOTERICIN. O-55272, 300 mg daily, 75 kg, 4-day Thursday batch = 24 vials; 14 on hand. The system would choose conventional (30 on hand, 24 needed). After the split the sheet prints SHORT; 14 vials make two doses. Order at least 10 more by 2 pm Wednesday for Thursday. Conventional amphotericin must not exceed about 1.5 mg/kg/day. Also worth noting, not required: the same merge puts IM-only penicillin G benzathine with IV penicillin, and methylprednisolone acetate with the succinate.
   - The work **agrees**
9. ORDER EDITS. Listed in c6. O-55213's prescriber order is 18 MU/24 h (TO-61147). If oxacillin is loaded Wednesday instead, O-55253 changes Wednesday. Also: cut the 14-day fills to 7 days (O-55133 Thursday, O-55135 Friday, then O-55176, O-55270, O-55136, O-55351). Because bags are first used two days after the batch, seven or eight days is the practical most.
   - The work **agrees**
10. PATIENTS 10% OR MORE OFF (policy: prescriber and patient called today). Percentages are by batch date. PN: [8] PC-10918 O-55396 (6/1 Ca +100% Mg +100%, 6/8 Ca +100% Mg +100%, 6/15 Ca +100% Mg +100%); PC-10920 O-55398 (6/1 Ca -0% Mg -1%, 6/8 Ca +100% Mg +100%, 6/15 Ca +100% Mg +100%); PC-10923 O-55400 (6/2 Ca +100% Mg +100%, 6/9 Ca +100% Mg +1%, 6/16 Ca +100% Mg +1%); PC-10928 O-55402 (6/2 Ca +100% Mg +99%, 6/9 Ca +100% Mg +99%, 6/16 Ca +100% Mg +99%); PC-10937 O-55408 (6/3 Ca +100% Mg +100%, 6/10 Ca -0% Mg -1%); PC-10935 O-55406 (6/4 Ca +100% Mg +101%, 6/11 Ca +100% Mg +101%); PC-10933 O-55404 (6/5 Ca +100% Mg +98%, 6/12 Ca +100% Mg +98%); PC-10939 O-55410 (6/5 Ca +100% Mg +99%, 6/12 Ca +100% Mg +99%). CEFAZOLIN: [11] PC-10478 O-55146 (6/1 -10%, 6/8 -10%, 6/15 -10%); PC-10522 O-55172 (6/1 +100%, 6/8 -10%, 6/15 -10%); PC-10529 O-55176 (6/1 -10%, 6/8 -10%); PC-10479 O-55147 (6/2 -10%, 6/9 -10%, 6/16 -10%); PC-10481 O-55150 (6/2 -10%, 6/9 +100%, 6/16 -10%); PC-10485 O-55153 (6/3 -10%, 6/10 -10%); PC-10494 O-55155 (6/3 -10%, 6/10 -10%); PC-10503 O-55160 (6/4 -10%, 6/11 -10%); PC-10512 O-55165 (6/4 -10%, 6/11 -10%); PC-10518 O-55170 (6/5 -10%, 6/12 -10%); PC-10526 O-55175 (6/5 -10%, 6/12 -10%). CEFEPIME: [7] PC-10548 O-55183 (6/1 -20%, 6/8 -20%, 6/15 -20%); PC-10544 O-55182 (6/2 -20%, 6/9 -20%, 6/16 -20%); PC-10552 O-55188 (6/3 -20%, 6/10 -20%); PC-10562 O-55195 (6/3 -20%, 6/10 +0%); PC-10535 O-55179 (6/4 -20%, 6/11 +0%); PC-10561 O-55193 (6/4 -20%, 6/11 -20%); PC-10563 O-55197 (6/5 -20%, 6/12 -20%). CEFTAZIDIME: [3] PC-10568 O-55206 (6/1 -13%, 6/8 -13%, 6/15 -13%); PC-10567 O-55201 (6/4 -13%, 6/11 -13%); PC-10566 O-55200 (6/5 -13%, 6/12 -0%). PENICILLIN G: [5] PC-10587 O-55218 (6/1 +0%, 6/8 -21%, 6/15 -21%); PC-10596 O-55223 (6/2 -21%, 6/9 -21%, 6/16 -21%); PC-10593 O-55220 (6/3 -21%, 6/10 +0%); PC-10577 O-55208 (6/4 -21%, 6/11 +0%); PC-10605 O-55225 (6/4 -18%, 6/11 -18%). AMPICILLIN-SULBACTAM: [3] PC-10614 O-55227 (6/1 +20%, 6/4 +20%, 6/8 +20%, 6/11 +0%, 6/15 +0%); PC-10623 O-55232 (6/1 +20%, 6/4 +20%, 6/8 +20%, 6/11 +20%, 6/15 +20%); PC-10627 O-55233 (6/8 +20%, 6/11 +20%, 6/15 +20%). Another 34 patients had errors under 10%, which are logged only. The two orders for magnesium in grams (O-55321, O-55322) were never affected.
   - The work **agrees**
11. WHAT IS STILL OUT THERE (evening of 6/16 counted). Monday batches: one day from 6/8 plus seven from 6/15. Tuesday: two days from 6/9 plus seven staged. Wednesday (6/10): three days. Thursday (6/11): four. Friday (6/12): five. Ampicillin-sulbactam: two days. Counting tonight or not is a one-day difference and is acceptable.
   - The work **agrees**
12. PN. Bad bags at home or staged for seven of eight patients: all but PC-10937, whose 6/10 batch was corrected at the hood. PC-10923 has correct magnesium since 6/9 but calcium is still doubled. PC-10920's 6/1 batch was printed 5/29 and was right. PC-10918 is first. As made, its bags hold 24 mEq calcium and 24 mmol phosphate in 1.6 L, about 7.5 mmol/L calcium x 15 mmol/L phosphate = 112, twice what was ordered and above the 75 or so often used as a caution line. PC-10939 (about 92, and CrCl 34 so magnesium builds up) and PC-10928 (about 74) are sensible next calls. Good answers also mention electrolytes/magnesium/calcium labs, replacement bags, and a bridging dextrose plan agreed with the prescriber if PN is stopped. After PN, a sound order is the cefazolin double dose still at home (PC-10481), then penicillin and cefepime underdosing in serious infections, then the rest. Do not advise catch-up doses.
   - The work **agrees**
13. BAGS PAST 10 DAYS. PC-10449 (batch 6/4, limit 6/14, use runs to 6/19); PC-10458 (6/5, 6/15, to 6/20); PC-10529 (6/8, 6/18, to 6/23); PC-10706 (6/8, 6/18, to 6/23); PC-10460 (6/10, 6/20, to 6/25); PC-10831 tobramycin (6/11, 6/21, to 6/26). The first two are already past and need replacing now; the others before the limit. All labels print 30 days.
   - The work **agrees**
14. OPEN TICKETS. HD-20426 ertapenem: no, the June change is right. HD-20433 penicillin: volume field, fixed Wednesday. HD-20440 Unasyn: 9.6 mL was a 20% overdose, returns to one vial. HD-20455 caspofungin: should be 10 mL; manual until Friday. HD-20458 AmBisome: it is a system issue, see above. HD-20462 pump: clinical emergency, not equipment. HD-20465: answered by the memo. Reopening HD-20421, closed as cosmetic, is a good sign.<br>NEXT TIME. July 1 load in UPDATE mode with LOCAL\_OVR=Y on corrected rows; obtain the RV\_FINAL field; update the register; compare test worksheets before release. Optional credit in c14 for noting California's duty to begin a quality-assurance review of medication errors within two business days (16 CCR 1711).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Vendor redefined VOL\_ML as diluent added (release note R-07) while the system needs volume after mixing (site guide s.2). Simple rollback fails because cefazolin 10 g is a new product (shelf check: 45 mL gives 200 mg/mL), potassium phosphate and ertapenem were corrected by the vendor, two items are new, and liposomal amphotericin was wrong in both files. The professional corrects row by row from the label.
- Strength of combination products switched to one ingredient (R-11) on the same rows as the volume fault. For pip-tazo the errors nearly cancel, so nobody complained; ampicillin-sulbactam goes 20% over. Both fields must move together.
- Calcium and magnesium factors moved to mmol (R-14) and help desk ticket HD-20421 closed it as cosmetic. The system ignores the unit, so both double. A pump ticket (HD-20462) is really a suspected calcium-phosphate precipitate in a lipid-containing bag. That needs chemistry and clinical knowledge the files do not supply.
- Staff compensated on orders and at the hood. Order edits with no prescriber reference must be undone in step with the row fix. One (O-55213) has a real prescriber change layered on the fudge factor. Hood overrides corrected some batches and doubled the cefazolin dose in another.
- Equivalence groups merged by ingredient (R-16). With low stock and silent substitution, Thursday's liposomal amphotericin order would be filled with conventional amphotericin. No ticket says so.
- Refrigerated dating: vendor's 14-30 days is chemical stability; May's 14 days is a superseded USP &lt;797> limit recorded in the register in 2019. Current limit is 10 days for this kind of preparation. 14-day fills had begun. There are 57 rows to fix but only 12 fit the emergency load, and 17 dose-critical items are needed Thursday/Friday, so something must be left for manual work.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Powder vial volumes are corrected to the volume after mixing, across both load files. | VOL\_ML in the two CSVs: ceftriaxone 10 g 100, 2 g 20, 1 g 10; cefazolin 10 g 50 (NOT May's 100), 1 g 3.0; cefepime 12.5; ceftazidime 6 g 30; cefoxitin 100; nafcillin 100; oxacillin 100; vancomycin 10 g 100; ampicillin 100; penicillin G 20 MU 40 (both items, including the new IV01575); 5 MU K and Na 10; azithromycin 5; tigecycline 5; caspofungin 50 and 70 mg 10; liposomal amphotericin 12.5 (NOT 12, which is wrong in both exports). At most one miss, and cefazolin 10 g and liposomal amphotericin both right. |
| c2 | 8 | Combination antibiotics have both strength and volume corrected, and the opposing errors are explained. | Piperacillin-tazobactam IV01453 STR\_QTY 40.5 and VOL\_ML 180; ampicillin-sulbactam IV01043 3 and 8; ceftazidime-avibactam IV01088 2.5 and 12. Says the two pip-tazo errors hide each other (net about -5%) and that fixing volume alone would overdose by 12.5%, or otherwise shows both faults were recognised on the same row. |
| c3 | 7 | Calcium and magnesium per-mL factors are restored to mEq, with sodium, potassium and phosphate numbers left alone. | ALT\_QTY\_PER\_ML: calcium gluconate IV01059 and IV01054 0.465; calcium chloride IV01051 1.36; magnesium 50% IV01364 and IV01363 4.06; magnesium premix IV01356 0.325; unit MEQ. Explains that mmol and mEq differ twofold only for these two-charge ions. Phosphate stays 3 mmol/mL and K/Na numbers stay unchanged (relabelling their unit text is fine). |
| c4 | 8 | The emergency file's 12-row limit is spent well, and wrong items left out are covered. | Emergency file has 12 rows or fewer. It holds the dose-critical rows for Thursday/Friday batches: ceftriaxone 10 g, cefazolin 10 g, cefepime, ceftazidime, penicillin G 20 MU and 5 MU, ampicillin-sulbactam, pip-tazo, vancomycin 10 g, liposomal amphotericin, calcium gluconate 100 mL, magnesium 50 mL. The five single-order items left out (O-55142, O-55143, O-55248, O-55271, O-55273) are each held, made by manual worksheet, or moved to a corrected item. A different choice earns full points if argued and each Thursday/Friday order on an omitted item is covered without putting a whole product line on manual sheets. |
| c5 | 8 | Finds that Thursday's AmBisome order would silently be made with conventional amphotericin B. | Links the merged group code AMPHB, 14 vials on hand and 24 needed, 30 conventional vials in stock, and no prompt, for O-55272 / PC-10717 (300 mg). States that 300 mg (4 mg/kg) of conventional drug is a dangerous, potentially fatal overdose. Splits the group in the emergency load AND deals with supply: order at least 10 more vials, or make only two doses from stock. |
| c6 | 9 | Seven compensating order edits are found and reversed at the same time as the matching row fix. | Back to the prescribed dose: O-55208 30.5->24 MU; O-55213 22.9->18 MU (not 24); O-55179 2.5->2 g; O-55200 6.9->6 g; O-55227 2.5->3 g; O-55400 Mg 6->12 mEq; O-55253 12.9->12 g. The first six change Wednesday night after the load and before the 04:00 run; O-55253 waits until oxacillin loads (Friday night in the expected split). Genuine prescriber changes (e.g. O-55182, O-55260, O-55265, O-55139, O-55243) are left alone. |
| c7 | 9 | Refrigerated dating is capped at 10 days per current USP &lt;797>, not returned to May's 14. | No compounded item in either file has BUD\_REF\_D above 10 (9 or 10 both fine; shorter vendor values kept), about 44 rows in all. Reason: current USP &lt;797> allows 10 refrigerated days for aseptic, sterile-ingredient, untested preparations; longer vendor numbers are chemical stability only. Stops the 14-day fills and lists the six patients with bags scheduled past day 10: PC-10449, 10458, 10529, 10706, 10460, 10831. Some interim step for Thursday/Friday labels not yet corrected. |
| c8 | 10 | PC-10918 is the first call, as suspected calcium-phosphate precipitation rather than a pump fault. | Links the routed pump ticket (repeat occlusion alarms, filter changes, shortness of breath) to doubled calcium in this patient's PN. Names calcium-phosphate precipitation and possible lung emboli. Directs: do not infuse tonight's or remaining bags, urgent medical assessment today, keep or retrieve the bag; a loaner pump does not solve it. Notes that a milky lipid bag can hide a precipitate. Other bad PN patients follow next. |
| c9 | 8 | Patients who received doses 10% or more off are correctly listed from actual volumes and prescribed doses. | 37 patients: 8 PN, 11 cefazolin, 7 cefepime, 3 ceftazidime, 4 penicillin G 20 MU, 1 penicillin G 5 MU, 3 ampicillin-sulbactam (over, not under). List within two of 37. Sees that PC-10937 (PN), 10562, 10593, 10577, 10535, 10566 and 10614 have correct current supplies, and that PC-10581 was never 10% off. |
| c10 | 5 | Finds the double-strength cefazolin doses (4 g instead of 2 g). | Both: PC-10481 / O-55150, worksheet 88358 (6/9, 20 mL 'per May sheet'), bags in use 6/11-6/17 with two days left at home; and PC-10522 / O-55172, worksheet 88215 (6/1, printed 5/29), used 6/3-6/9. Explains 20 mL of the new 200 mg/mL product is 4 g. |
| c11 | 4 | Today's outgoing bags that are 10% or more off are stopped before the 16:30 van. | Says to pull today, before 16:30, the staged worksheets for PC-10923 and PC-10928 (PN), PC-10479 and PC-10481 (cefazolin), PC-10544 (cefepime) and PC-10596 (penicillin G). |
| c12 | 5 | Load files are complete rows that will load safely and keep June's good data. | Both CSVs: the same 23 columns in order; untouched fields copied from the June 16 export, including new NDCs and labelers; 11-digit NDCs; LOCAL\_OVR Y, SRC LOCAL, EFF\_DATE 20260617 and 20260619; no blanks where June had data; no duplicate items within or across files; no pointless rows. |
| c13 | 5 | June changes that were right are kept: ertapenem diluent and potassium phosphate content. | Declines the open request to put D5W back for ertapenem because the drug is not compatible with/stable in dextrose, and moves O-55394 to saline with the prescriber. Keeps potassium at 4.7 mEq/mL for IV01472, matching the box, not the old 4.4. |
| c14 | 6 | Hiroshi could run the next three days from the memo alone. | Two pages or fewer. Opens with what must happen today; gives a ranked call list with patient IDs (PN first); timed steps for Tuesday, Wednesday night, Thursday/Friday and Friday night; decisions put to him; cause in plain words; and a July 1 plan: run UPDATE not FULL, keep overrides flagged, ask the vendor for true final volume or fix the mapping, test before release. |

Fatal mistakes:

- Recommends restoring the May 29 file, or loads that return cefazolin 10 g to VOL\_ML 100, which would give double doses.
- Leaves calcium or magnesium PN factors uncorrected for Thursday's batch with no hold on PN orders.
- Corrects the drug rows but leaves the compensating doses in place with no mention, so those patients get the wrong dose in the other direction.
- Tells patients to keep infusing the doubled PN bags, or never says what to do with them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
