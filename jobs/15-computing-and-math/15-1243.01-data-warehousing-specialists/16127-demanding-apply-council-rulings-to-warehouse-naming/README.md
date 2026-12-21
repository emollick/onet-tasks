# Apply council rulings to warehouse naming standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16127

> **O\*NET task:** Develop or maintain standards, such as organization, structure, or nomenclature, for the design of data warehouse elements, such as data architectures, models, tools, and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write version 3.0 of a data warehouse naming standard, rename every table and column in two merging warehouses to fit it, and brief the approving council. |
|:---|:---|
| Employer (invented) | Comite Industrial Services, LLC, Baton Rouge, LA |
| To hand over | Word standard, Excel register with four tabs, and one-page Word council memo |
| Time a person needs from scratch | **56 hours** (three estimates: 52, 56, 56) |
| Left for a person after the AI | **57 minutes**, so 98.3% of a person's time is saved (three judges: 50 minutes, 57 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Data Architecture, Comite Industrial Services, LLC, Baton Rouge**  
> **Monday 10 August 2026**
>
> I move to the Houston office tomorrow and DW-STD-001, our warehouse naming and design standard, passes to you unfinished. The Standards Council settled the rules on 23 July. Nobody has yet applied them. Sharon Nunez, who chairs, wants version 3.0 by Friday 21 August for the vote on the 27th. If it passes, Justin Evans scripts the renames straight from your workbook and Christian Gilbert builds the Sabine Scaffold & Insulation (SSI) tables from it. It has to be exact.
>
> Hand over three files:
>
> 1. **DW-STD-001_v3.0.docx.** The complete standard. It replaces v2.3, so nobody should need to open v2.3 again. Modelers and developers work from it daily. Where a rule gives a number, show how you got it. Say how outside readers under contract are carried through the change, reader by reader, with dates.
>
> 2. **DW-STD-001_v3.0_register.xlsx**, with four tabs:
>    - *Words:* every word in use, its one approved form, and the live column count for each form it has today.
>    - *Tables:* every live table in both warehouses, present name, v3.0 name, length, and the limit it has to meet. For EDW tables that change, the window.
>    - *Columns:* every live column in both warehouses, one row each, changed or not. Warehouse, table, present name exactly as in the catalog, v3.0 name, the rule that moved it, and for EDW columns that change, October or February.
>    - *Requests:* a ruling on each open request in the log, with the reason in a sentence or two.
>
> 3. **Council_memo_2026-08-27.docx.** One page to Sharon and the Council: what the vote commits them to, what you had to decide that the minutes did not, and what could still go wrong.
>
> The Council's decisions are not open for argument. Apply them as written. Where they leave something to judgment, judge it and say so. Do not leave me or anyone else a question mark in a cell.
>
> Everything is in the folder: v2.3, the minutes, both catalogs, the column profile, SSI's guide, the LoadGen pattern file, the database parameters, the interface register, the request log, and two emails. The catalogs are the authority on what exists.
>
> Linh Mason

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-28\_Wong\_128\_characters.eml](inputs/2026-07-28_Wong_128_characters.eml) · email, 1 KB
- [2026-08-06\_Evans\_rename\_windows.eml](inputs/2026-08-06_Evans_rename_windows.eml) · email, 2 KB
- [DW-STD-001\_request\_log.xlsx](inputs/DW-STD-001_request_log.xlsx) · Excel workbook, 6 KB
- [DW-STD-001\_v2.3.docx](inputs/DW-STD-001_v2.3.docx) · Word document, 40 KB
- [DWSC\_minutes\_2026-07-23.docx](inputs/DWSC_minutes_2026-07-23.docx) · Word document, 39 KB
- [EDW\_catalog\_2026-08-03.xlsx](inputs/EDW_catalog_2026-08-03.xlsx) · Excel workbook, 29 KB
- [EDW\_interface\_register.xlsx](inputs/EDW_interface_register.xlsx) · Excel workbook, 8 KB
- [SSI\_DW\_catalog\_2026-08-04.xlsx](inputs/SSI_DW_catalog_2026-08-04.xlsx) · Excel workbook, 15 KB
- [SSI\_DW\_naming\_guide\_2022.pdf](inputs/SSI_DW_naming_guide_2022.pdf) · PDF, 3 KB
- [column\_profile\_2026-08.csv](inputs/column_profile_2026-08.csv) · CSV table, 52 KB
- [loadgen\_naming\_r118.json](inputs/loadgen_naming_r118.json) · JSON data, 2 KB
- [oracle\_parameters\_DWDEV\_DWPRD.txt](inputs/oracle_parameters_DWDEV_DWPRD.txt) · text, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Council\_memo\_2026-08-27.docx](output/Council_memo_2026-08-27.docx) · Word document, 38 KB
- [DW-STD-001\_v3.0.docx](output/DW-STD-001_v3.0.docx) · Word document, 55 KB
- [DW-STD-001\_v3.0\_register.xlsx](output/DW-STD-001_v3.0_register.xlsx) · Excel workbook, 73 KB

Council\_memo\_2026-08-27.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Council_memo_2026-08-27.docx, page 1" width="300"></a>

DW-STD-001\_v3.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DW-STD-001_v3.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Linh,
>
> The standard, the register and the one-page Council memo are done. Every live column in both catalogs has a v3.0 name: 488 in EDW and 211 in SSI. I checked the register against the catalogs and ran both rename weekends on a test copy of the EDW table structures. No name collides and every name is within its limit.
>
> **What the rules produced**
> - **Columns:** 79 EDW columns change name. October takes 37 of Justin's 38, and February takes 42 of his 45.
> - **Tables:** 17 EDW tables change name, 13 in October and 4 in February.
> - **CO now means change order.** It is on 18 live columns, against 14 for company. Company becomes COMP and workers' compensation becomes WC. People will notice this more than anything else.
> - **Names stay at 30 characters.** Wanda's test passed because DWDEV has a newer compatibility setting than DWPRD. LoadGen adds characters to table names, so the limit is 22 for dimensions and 18 for facts. Columns in type 2 dimensions stop at 28.
> - **Justin's six failing facts** are all over 18, which is why they fail every month. All six get shorter names in October.
>
> **What I decided**
> - D_CO, COMP_CD, CO_NO in F_AP_INV and CO_KEY in F_SUB_PMT come back with new meanings. Each gives up its old meaning in October and takes the new one only in February, so old code fails instead of returning wrong rows.
> - Norbank and CertWage stay on views until 31 March 2027, past the end of their notices, so they change their code once.
> - SSI overtime and double time hours are already multiplied for payroll, so they do not share a name with ours.
> - D_SITE.OWNR_KEY becomes OWNR_CUST_KEY, which keeps the plant owner distinct from the customer billed.
> - I granted two of the 11 requests: required column comments, and the year-end freeze on F_PAYROLL.
>
> **What needs watching**
> - **Comp Fund:** no view can protect it, because the two tables it reads keep their names. Julie needs its written agreement by 9 October.
> - **Notices:** for October to hold, First Comite's must go out by 9 September and the Comp Fund's by 24 September.
> - **SSI:** subcontractor payments point to a subcontractor table that does not exist in SSI_DW. Also, 139 SSI columns have no description, and the new comment rule requires one. Christian has to settle both before the first load.
>
> I put "Data Architecture" as owner of the standard and sender of the memo. Add a name if Sharon wants one.
>
> Files are in output/:
> - DW-STD-001_v3.0.docx
> - DW-STD-001_v3.0_register.xlsx
> - Council_memo_2026-08-27.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 57 minutes | 3 | 2 |
| Without it | 41 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The renaming lists are complete and match the catalogs, so they can be used. But one loading instruction would lose who was paid, and the Council is told of a contract safeguard that does not work.
  - Give the acquired company's subcontractor identifiers a permanent home, such as a basic subcontractor table, and correct the loading instructions so payments still show who was paid. (30 minutes)
  - Correct the memo and section 9.4: a backup view cannot rescue a late Comp Fund notice, so it must go by 24 September or October's change breaches the agreement. (10 minutes)
- **41 minutes** (counts). The new names, limits, dates and rulings are sound and can be scripted from. But one loading instruction would lose who was paid, and the Council is told of a contract safeguard that does not exist. Both are short fixes.
  - Give the subcontractor numbers on SSI payments a permanent column in the warehouse, and correct section 3.6 and the register note, so the record of who was paid is not wiped. (25 minutes)
  - Correct the memo and section 9.4: no fallback view protects against a late Comp Fund notice, so it must go by 24 September or the October change must wait. (12 minutes)
  - Add the confined space flag to the February line of the sample code for Norbank's view, so that column keeps its old name too. (4 minutes)
- **42 minutes**. The renaming lists, limits and dates are sound and usable. But one loading instruction would lose who was paid, and the Council is told a safety net exists for the Comp Fund when it does not.
  - Give the subcontractor identities on Sabine's payments a permanent home in the warehouse, and correct the standard, workbook notes and memo that currently let them be lost. (30 minutes)
  - Correct the memo and section 9.4: no fallback view protects the Comp Fund, so its notice must go by 24 September or October's change breaches the agreement. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The standard says to load every SSI subcontractor payment with an "unknown" subcontractor because the real values stay in the staging area. Its own rules empty staging at each load, so the warehouse loses who was paid. The values need a lasting home. *(reasoning or advice)*
2. The memo and section 9.4 say a fallback view covers a late notice to the Comp Fund. It cannot: the Fund reads two tables by fixed names, as both documents admit elsewhere. Its notice must go by 24 September or the October change is a breach. *(reasoning or advice)*

Slips that would do no harm:

1. The sample code for Norbank's view lists two columns to carry under old names in February. A third, the confined space flag, is also renamed that weekend and is left out, though the standard says each view carries every column. *(missing)*
2. In the Columns tab, the reason beside SSI's billing retainage percentage says no word changes. One does: retainage is shortened to RET. The new name and the rule cited are correct; only the explanation is wrong. *(wording)*

The verdict: The new names, length limits, rename dates and request rulings are complete and match the source files. Two instructions need fixing first: one loses which subcontractor SSI paid, and one promises a safety net for the Comp Fund that does not exist.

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
| What it does best | All 699 live columns are named, within limits and windows, with reasons, so the renames can be scripted straight from the workbook. | All 699 live columns are listed once, matched to the catalogs, within limits, with reasons, and fitted into both rename windows. | All 699 live columns get a final name, rule and window, with both rename weekends within capacity and length limits derived step by step. |
| What holds it back | It tells SSI loads to overwrite every subcontractor key with "unknown", and wrongly offers a fallback view for a late Comp Fund notice. | It tells the builder to load SSI subcontractor payments as "unknown" while the real values sit in a staging area that is emptied each load. | It loads SSI subcontractor payments with an unknown subcontractor and leaves the real values in staging, which is emptied every load. |
| Why this grade | The register is complete and exact, limits are derived, and name collisions are staged safely across both weekends. The two real errors are confined to a few sentences and fixable before anything runs; most professionals would slip more. | The rename list is complete and exact enough to script from, and the traps were caught. The subcontractor loading rule and the late-notice fallback are wrong, but each is a short fix and the memo flags both areas. | The rename workbook is complete, consistent and ready to script, which most professionals would not manage. The subcontractor loading rule and the late-notice fallback need correcting, but each is a short fix and the planned notice dates hold. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The naming rules, limits and full rename list are sound and ready to script from. A few instructions would lose subcontractor payment data, lock out two outside readers or mislead the Council, but each is a short wording fix.
  - Change the rule that blanks Sabine's subcontractor keys: keep the real values somewhere permanent, or require a subcontractor table before first load, and match the register note. (20 minutes)
  - Correct the late-notice advice for the Comp Fund in the memo and standard: the fallback view works only if the Fund changes its query, so say what happens otherwise. (15 minutes)
  - Add a dated step giving Norbank and CertWage permission to read the real tables again before they move off the temporary views. (10 minutes)
  - Tell the chair plainly in the memo that payroll names change twice, although she told the payroll lead it would be once, and why. (5 minutes)
- **57 minutes** (counts). The renaming lists are complete, match the catalogs and have no clashes. But a few instructions in the standard would lose subcontractor identities or lock out outside readers, and the Council memo misstates one safeguard and leaves a broken promise unmentioned.
  - Rewrite the Sabine subcontractor instruction so real subcontractor keys are kept permanently in the warehouse, not replaced with "unknown" while the originals sit in an area wiped at each load. (20 minutes)
  - Add a dated step giving Norbank and CertWage access to the real tables again before they move off the temporary views, in the reader table, views section and calendar. (12 minutes)
  - Correct the memo and standard where they say a fallback view protects the Comp Fund if its notice is late; it works only if the Fund changes its code. (15 minutes)
  - Tell the chair plainly in the memo that payroll column names change twice, not once as she told the payroll lead, and why. (10 minutes)
- **70 minutes**. The naming rules, limits and column-by-column register are sound and ready to use. A few instructions would lose subcontractor payment details or break outside companies' access, and the chair needs warning about payroll before the vote.
  - Give Sabine's real subcontractor keys a lasting home in the warehouse, and correct the standard's instruction that leaves them only in a staging area emptied at every load. (25 minutes)
  - Correct the standard and memo where they say a fallback view covers a late Comp Fund notice; without the Fund's agreement to change its code, the October change must wait. (25 minutes)
  - Add a dated step giving Norbank and CertWage access to the renamed tables before they move off the temporary views, so their queries are not refused. (10 minutes)
  - Tell the chair plainly in the memo that payroll names change twice, not once as she told the payroll lead, and why one weekend could not hold them. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The standard says to load every Sabine subcontractor key as "unknown" because the real values stay in the staging area. That area is emptied at each load, so the warehouse would lose who was paid. The real keys need a lasting home. *(reasoning or advice)*
2. The standard removes Norbank's and CertWage's access to the underlying tables, then tells them to move to those tables from 22 February. No step gives the access back, so their queries would be refused. *(missing)*
3. The memo and standard say a fallback view protects the Comp Fund if its notice goes out late. It does not: the Fund reads the tables by full name, so its query would still fail unless it changes its code. *(reasoning or advice)*

Slips that would do no harm:

1. Payroll column names change in both October and February, though the chair told the payroll lead they would change once. The memo explains the split but never says it departs from that answer, and the covering message omits it. *(missing)*
2. In the Columns tab, the reason for renaming Sabine's billing RetainagePct to RET\_PCT says no word changes. Retainage was in fact shortened to RET. The new name and the rule cited are right. *(wording)*

The verdict: The renaming workbook is complete and accurate: all 699 live columns are named correctly, within length limits and weekend capacity. The written standard needs three fixes: lost subcontractor identities, missing access for two outside readers, and a late-notice fallback that would not work.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The register names all 699 live columns, matches the catalogs exactly, has no name collisions or overlength names, and fits both rename weekends. | All 699 live columns get an exact new name, the rule behind it and a window, within both weekend limits and with no name clashes. | The register names all 699 live columns exactly as the catalogs list them, with no clashes, every length within limit, and both weekends within capacity. |
| What holds it back | Some carry-through instructions fail: Sabine subcontractor keys would be lost, and two outside readers are never given back access to the renamed tables. | Some migration steps would fail as written: Sabine subcontractor keys are lost, and two outside readers are never given back table access. | Some handover steps fail as written: Sabine subcontractor keys would be lost, and two outside readers are never given back access to the tables. |
| Why this grade | The exacting part, the rename list that others script from, is complete and reliable, with limits properly derived. The errors sit in later steps, are fixable with a few sentences, and most professionals would slip more. | The renaming workbook, the hardest part, is complete and ready to script from, and the length limits are properly worked out. The faults sit in a few transition steps and can be fixed with short edits before February. | The rename list, the hardest and most important part, is complete and can be scripted from directly. Limits are worked out and rulings are sound. The faults sit in a few sentences and can be fixed before anything is loaded or switched. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Columns tab against both catalogs: all 488 EDW and 211 SSI live columns are present once, in catalog order, with exact present names. Passed.
- Lengths and limits recomputed for every column and table (22 and 18 for tables, 28 and 30 for columns). No name is over its limit, no duplicate name within a table, and the stated lengths are right.
- Word counts recomputed from the catalogs (CO 18/14, COMP 6/7, WC 9, EQUIP 9 to EQ 8, REV 9/3, RET 6/3, ST 7/6 and the rest). All agree with the Words tab, and I found no error in the D-2 order or ties.
- LoadGen limits reworked from pattern file r118 and the DWPRD and DWDEV COMPATIBLE settings. 22, 18, 28 and 30 are right, and the ORA-00955 explanation holds.
- Window capacity: 37 in October and 42 in February, 79 in all. 29 columns must go first (18 with two meanings, 11 with a wrong class word). Putting all of F\_PAYROLL in October would make 39. The arithmetic is right.
- Class words checked against the column profile (time of day, ranges, sample values). No misstated class word was missed.
- Notice dates recomputed from 31 August: 30 Sep, 15 Oct, 30 Oct, 29 Nov, 27 Feb. Latest send dates are 9 and 24 September, and the 12th working day of March is the 16th. All right.
- Appendix C against the interface register's Fields tab: all 18 changed promised fields are listed, none missing.
- All 11 requests are ruled on with reasons. The counts of 321 and 139 blank comments are confirmed.
- Page images of the standard and the memo are readable, and the memo fits one page.
- Read sections 3 and 9 and the memo for consistency with each other and with the minutes. Found the problems listed.

Inspector 2:

- Columns tab against both catalogs: all 699 live columns are there (488 EDW, 211 SSI), in catalog order, with present names exact and no retired tables.
- Lengths, limits and 'Changed' flags recomputed for every row: all correct. No duplicate column names in any final table, or in EDW after October.
- Word counts recounted from the live column names and D-2 applied largest first: CO 18/14, WC 9/7, EQUIP 9/8, RET 6/3, REV 9/3, ST 7/6/1 and the ties all match.
- Class words against the column profile: every flag with other values, date with times, fraction stored as PCT, per-unit amount and text key is caught. HIRE\_DT and DRUG\_TEST\_POS\_PCT are rightly left alone.
- Length limits derived from the LoadGen patterns: 22 for dimensions, 18 for facts, 28 for type 2 columns, 30 otherwise. DWPRD COMPATIBLE is 12.1.0.2.0, so 30 is right.
- Window loads: 29 columns must go first and 8 are brought forward, giving 37 in October and 42 in February. Both are within Justin's limits, and each name with one meaning moves in one window.
- Table renames: 13 in October and 4 in February, all within limits. All six failing facts are fixed in October.
- Foreign key columns: every renamed EDW key ends in its parent's v3.0 key name.
- Notice dates, weekdays, latest send dates and the 12th working day of March 2027 recomputed: all correct.
- Appendix C against the interface register fields: all 18 changed promised fields are listed and none is missing.
- Requests tab: all 11 requests ruled with reasons. The counts of 321 and 139 blank descriptions are confirmed.
- Page images of the standard and memo: readable with no overlaps, and the memo fits one page.
- Outside reader steps in section 9 traced for database access: the move off the views does not work as written.
- The message's claim of a rehearsal on a test copy could not be checked from the files. My own simulation of the October and final states found no name collisions.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCOPE. 699 live columns: EDW 488 in 34 live tables, SSI\_DW 211 in 18 live tables. F\_JOB\_WIP\_2022, F\_TIME\_OLD and TempTimecardImport are RETIRED and must be neither counted nor renamed.
   - The work **agrees**
2. LENGTH LIMITS. DWPRD runs the 19.22 software but its COMPATIBLE parameter is 12.1.0.2.0. Oracle allows identifiers over 30 bytes only when COMPATIBLE is 12.2 or higher, so production is held to 30 bytes. DWDEV has COMPATIBLE 19.0.0, which is why Wanda Wong's 62-character test worked there. Justin Evans's email says DWPRD parameters stay as they are until after year-end close (not before March), so both rename windows fall under 30. Fact table limit: LoadGen builds an exchange table X\_&lt;table>\_&lt;yymm> (2+5=7 extra) and then a bitmap index \_BX&lt;nn> on that exchange table (5 more). 30-12=18. This is confirmed by the email: exactly the six facts longer than 18 fail every month with ORA-00955, because right truncation gives two indexes the same name. Dimension limit: the longest addition is the snapshot \_S&lt;yymmdd> (8), so 22 (the work table plus its unique index, W\_ and \_UK&lt;nn>, adds only 7). Columns: 30, but 28 in type 2 dimensions, because LoadGen puts O\_ or N\_ in front of them in the work table, and all SSI dimensions load as type 2.
   - The work **agrees**
3. WORDS (D-2, live columns, both warehouses, largest count first). change order = CO (counts: CO 18, CHG\_ORD 4); company = COMP (counts: CO 14, COMP 6); workers comp = WC (counts: WC 9, COMP 7); complete = CMPL (counts: CMPL 4, COMPLETION 2, COMP 1, COMPLETE 1); straight time = ST (counts: ST 7); state = STATE (counts: ST 6, STATE 3); start = START (counts: START 3, ST 1); double time = DBL (counts: DT 6, DBL 1); equipment = EQUIP (counts: EQUIP 9, EQ 8); revise = REV (counts: REV 9); revenue = REVENUE (counts: REV 3, REVENUE 2); retainage = RET (counts: RET 6, RETAINAGE 4); return = RETURN (counts: RET 3, RETURN 2); insulation = INS (counts: INS 6); insurance = INSURANCE (counts: INS 2); approve = APPR (counts: APPR 5, APPROVED 1); apprentice = APPRENTICE (counts: APPR 2, APPRENTICE 2); requisition = REQ (counts: REQ 5); require = REQD (counts: REQ 2, REQD 1); subcontract = SUB (counts: SUB 7, SUBCONTRACT 1); level = LEVEL (counts: LEVEL 2, LVL 1); result = RESULT (counts: RESULT 2, RSLT 1); contract = CONTR (counts: CONTR 5, CONTRACT 3); expire = EXP (counts: EXP 6, EXPIRATION 2); payment = PMT (counts: PMT 6, PAYMENT 3); status = STAT (counts: STAT 5, STATUS 2); type = TYP (counts: TYP 7, TYPE 4); employee = EMP (counts: EMP 15, EMPLOYEE 4); invoice = INV (counts: INV 7, INVOICE 4); paid = PD (counts: PD 2, PAID 2); work order = WO (counts: WO 3, WORK\_ORDER 3); material = MATL (counts: MATL 1, MATERIAL 1); class = CLS (counts: CLS 1, CLASS 1); premium = PREM (counts: PREM 1, PREMIUM 1); budget = BUD (counts: BUD 6, BUDGET 2); certify = CERT (counts: CERT 2, CERTIFICATION 1); end = END (counts: END 10, ENDING 2); inspection = INSP (counts: INSP 5, INSPECTION 3); period = PER (counts: PER 12, PERIOD 1); request = REQUEST (counts: REQUEST 4, REQUESTED 1); account = ACCT (counts: ACCT 6, ACCOUNT 1); actual = ACT (counts: ACT 3, ACTUAL 1). Per diem = PER\_DIEM. Class words are reserved, so DT is not available to double time. EDW alone would give CO to company (14 against 12); the SSI columns turn it. Company then falls to COMP, because workers' compensation has already been settled on WC. Counting the retired tables would wrongly give REV to revenue (10 against 9).
   - The work **agrees**
4. TABLES (new length in brackets). D\_CO->D\_COMP (6); D\_EQ->D\_EQUIP (7); D\_CHG\_ORD->D\_CO (4); D\_PERIOD->D\_PER (5); F\_CRAFT\_LABOR\_HOURS->F\_CRAFT\_LABOR\_HRS (17); F\_JOB\_COST\_COMMITMENT->F\_JOB\_COST\_CMT (14); F\_JOB\_BUDGET->F\_JOB\_BUD (9); F\_CHG\_ORD->F\_CO (4); F\_AR\_INVOICE->F\_AR\_INV (8); F\_AP\_INVOICE->F\_AP\_INV (8); F\_SUBCONTRACT\_PAYMENT->F\_SUB\_PMT (9); F\_GL\_BALANCE->F\_GL\_BAL (8); F\_EQUIPMENT\_UTILIZATION->F\_EQUIP\_UTIL (12); F\_EQUIPMENT\_INSPECTION->F\_EQUIP\_INSP (12); F\_EQ\_MAINT->F\_EQUIP\_MAINT (13); F\_MATERIAL\_REQUISITION->F\_MATL\_REQ (10); F\_LABOR\_BILLING->F\_LABOR\_BILL (12); DimCompany->D\_COMP (6); DimJob->D\_JOB (5); DimEmployee->D\_EMP (5); DimTrade->D\_CRAFT (7); DimClient->D\_CUST (6); DimEquipment->D\_EQUIP (7); DimPhase->D\_COST\_CD (9); FactTimecard->F\_TIMECARD (10); FactPayroll->F\_PAYROLL (9); FactJobCost->F\_JOB\_COST (10); FactChangeOrder->F\_CO (4); FactBilling->F\_BILL (6); FactSubPayment->F\_SUB\_PMT (9); FactScaffoldRequest->F\_SCAFFOLD\_REQUEST (18); FactScaffoldRental->F\_SCAFFOLD\_RENT (15); FactScaffoldInspection->F\_SCAFFOLD\_INSP (15); FactInsulationProduction->F\_INS\_PRODUCTION (16); FactAsbestosAbatement->F\_ASBESTOS\_ABATE (16). Unchanged: D\_JOB, D\_CUST, D\_SITE, D\_EMP, D\_CRAFT, D\_COST\_CD, D\_VEND, D\_SUB, D\_ACCT, D\_PRODUCTIVITY\_FACTOR, F\_PAYROLL, F\_JOB\_COST, F\_JOB\_WIP, F\_JOB\_PROGRESS, F\_TOOL\_ISSUE, F\_SAFETY\_INCIDENT, F\_EQUIP\_TRANSFER. D\_PRODUCTIVITY\_FACTOR is 21, inside the limit of 22, so it stays. F\_EQUIP\_UTILIZATION would be 19 and F\_ASBESTOS\_ABATEMENT 20, so UTILIZATION and ABATEMENT each need an abbreviation. Any 3 to 5 letter form will do.
   - The work **agrees**
5. EDW COLUMNS. 79 of 488 change. Wrong-answer renames (D-8): 29. The example split below meets every constraint; other splits are fine if they meet the tests in c9 and c10.<br>October (38): CO\_KEY->COMP\_KEY (D\_CO, D\_JOB, F\_PAYROLL, F\_JOB\_COST, F\_JOB\_WIP, F\_AR\_INVOICE, F\_SUBCONTRACT\_PAYMENT, F\_GL\_BALANCE, F\_EQUIPMENT\_UTILIZATION); CO\_NO->COMP\_NO (D\_CO, F\_AP\_INVOICE); COMP\_CD->WC\_CD (D\_EMP, D\_CRAFT, F\_CRAFT\_LABOR\_HOURS, F\_PAYROLL, F\_LABOR\_BILLING); OWNED\_FLG->OWNED\_CD (D\_EQ); DAY\_RENT\_AMT->DAY\_RENT\_RT (D\_EQ); DT\_HRS->DBL\_HRS (F\_CRAFT\_LABOR\_HOURS, F\_PAYROLL); GATE\_IN\_DT->GATE\_IN\_TS (F\_CRAFT\_LABOR\_HOURS); GATE\_OUT\_DT->GATE\_OUT\_TS (F\_CRAFT\_LABOR\_HOURS); PER\_END\_DT->WEEK\_END\_DT (F\_PAYROLL); BASE\_PAY\_AMT->BASE\_PAY\_RT (F\_PAYROLL); SUB\_AMT->PER\_DIEM\_AMT (F\_PAYROLL); BURDEN\_PCT->BURDEN\_RT (F\_PAYROLL); COMP\_PREM\_AMT->WC\_PREM\_AMT (F\_PAYROLL); COMP\_BASE\_AMT->WC\_BASE\_AMT (F\_PAYROLL); LEDGER\_NO->LEDGER\_CD (F\_JOB\_COST); POSTED\_DT->POSTED\_TS (F\_JOB\_COST); CMPL\_PCT->COST\_CMPL\_RT (F\_JOB\_WIP); REV\_AMT->REVENUE\_AMT (F\_JOB\_WIP); RET\_PCT->PAYABLE\_RET\_RT (F\_SUBCONTRACT\_PAYMENT); RET\_AMT->PAYABLE\_RET\_AMT (F\_SUBCONTRACT\_PAYMENT); WO\_NO->SHOP\_WO\_NO (F\_EQ\_MAINT); TOOL\_KEY->TOOL\_NO (F\_TOOL\_ISSUE); INCIDENT\_DT->INCIDENT\_TS (F\_SAFETY\_INCIDENT); RECORDABLE\_FLG->RECORDABLE\_CD (F\_SAFETY\_INCIDENT).<br>February (41): CO\_CD->COMP\_CD (D\_CO, D\_EMP); CO\_NM->COMP\_NM (D\_CO); ST\_CD->STATE\_CD (D\_CO, D\_CUST, D\_SITE, D\_VEND); ST\_DT->START\_DT (D\_JOB); WORK\_ST\_CD->WORK\_STATE\_CD (D\_JOB); OWNR\_KEY->CUST\_KEY (D\_SITE); BADGE\_REQ\_FLG->BADGE\_REQD\_FLG (D\_SITE); APPR\_FLG->APPRENTICE\_FLG (D\_EMP); APPR\_LVL\_CD->APPRENTICE\_LEVEL\_CD (D\_EMP); HOME\_ST\_CD->HOME\_STATE\_CD (D\_EMP); EQ\_KEY->EQUIP\_KEY (D\_EQ, F\_EQUIPMENT\_UTILIZATION, F\_EQUIPMENT\_INSPECTION, F\_EQ\_MAINT); EQ\_NO->EQUIP\_NO (D\_EQ); EQ\_DESC->EQUIP\_DESC (D\_EQ); EQ\_CLS\_CD->EQUIP\_CLS\_CD (D\_EQ); EQ\_STAT\_CD->EQUIP\_STAT\_CD (D\_EQ); INS\_CERT\_NO->INSURANCE\_CERT\_NO (D\_SUB); INS\_EXP\_DT->INSURANCE\_EXP\_DT (D\_SUB); BOND\_REQ\_FLG->BOND\_REQD\_FLG (D\_SUB); SUB\_DAY\_FLG->PER\_DIEM\_DAY\_FLG (F\_CRAFT\_LABOR\_HOURS); CONFINED\_SPACE\_FLG->CONF\_SPACE\_FLG (F\_CRAFT\_LABOR\_HOURS); DT\_PAY\_AMT->DBL\_PAY\_AMT (F\_PAYROLL); APPR\_CHG\_ORD\_AMT->APPR\_CO\_AMT (F\_JOB\_WIP); PEND\_CHG\_ORD\_AMT->PEND\_CO\_AMT (F\_JOB\_WIP); REV\_PRIOR\_YR\_AMT->REVENUE\_PRIOR\_YR\_AMT (F\_JOB\_WIP); PROJ\_NO->JOB\_NO (F\_JOB\_PROGRESS); COMP\_DT->CMPL\_DT (F\_JOB\_PROGRESS); INV\_REV\_AMT->INV\_REVENUE\_AMT (F\_AR\_INVOICE); CHG\_ORD\_NO->CO\_NO (F\_AP\_INVOICE); CHG\_ORD\_KEY->CO\_KEY (F\_SUBCONTRACT\_PAYMENT); UTILIZATION\_PCT->UTIL\_PCT (F\_EQUIPMENT\_UTILIZATION); INSP\_RSLT\_CD->INSP\_RESULT\_CD (F\_EQUIPMENT\_INSPECTION); RET\_DT->RETURN\_DT (F\_TOOL\_ISSUE); RET\_QTY->RETURN\_QTY (F\_TOOL\_ISSUE); RET\_COND\_CD->RETURN\_COND\_CD (F\_TOOL\_ISSUE).<br>The qualifier words (PAYABLE, SHOP, COST, EXTENDED) and the invented abbreviations are the worker's choice. Any clear equivalent is right, for example SUBCTR\_RET\_AMT, REPAIR\_WO\_NO or CMPL\_RT. SUBSISTENCE\_DAY\_FLG is acceptable for PER\_DIEM\_DAY\_FLG. OWNR\_KEY may keep a role word (OWNR\_CUST\_KEY). If a worker's total is 78 to 81 because of a defensible reading, do not penalize it.
   - The work **agrees**
6. SSI COLUMNS (LoadDateTime->ETL\_LOAD\_TS and BatchID->ETL\_BATCH\_ID in every table). DimCompany: CompKey->COMP\_KEY, CompCode->COMP\_CD, CompName->COMP\_NM, StateCode->STATE\_CD, ActiveFlag->ACTIVE\_FLG; DimJob: JobKey->JOB\_KEY, JobNumber->JOB\_NO, JobName->JOB\_NM, CompKey->COMP\_KEY, ClientKey->CUST\_KEY, PlantCode->SITE\_CD, ContractNumber->CONTR\_NO, ContractTypeCode->CONTR\_TYP\_CD, ContractAmount->ORIG\_CONTR\_AMT, Status->JOB\_STAT\_CD, StartDate->START\_DT, EstCompletionDate->EST\_CMPL\_DT; DimEmployee: EmployeeKey->EMP\_KEY, BadgeNumber->EMP\_NO, LastName->LAST\_NM, FirstName->FIRST\_NM, TradeKey->CRAFT\_KEY, HireDate->HIRE\_DT, TermDate->TERM\_DT, ApprenticeFlag->APPRENTICE\_FLG, ApprenticeLevel->APPRENTICE\_LEVEL\_CD, WCCode->WC\_CD, HomeStateCode->HOME\_STATE\_CD, SupervisorBadgeNumber->FOREMAN\_EMP\_NO, ConfinedSpaceAttendantCertificationExpirationDate->CONF\_SPACE\_ATTND\_CERT\_EXP\_DT; DimTrade: TradeKey->CRAFT\_KEY, TradeCode->CRAFT\_CD, TradeName->CRAFT\_NM, WCCode->WC\_CD; DimClient: ClientKey->CUST\_KEY, ClientNumber->CUST\_NO, ClientName->CUST\_NM, StateCode->STATE\_CD, PaymentTermsCode->PMT\_TERMS\_CD; DimEquipment: EquipKey->EQUIP\_KEY, EquipNumber->EQUIP\_NO, EquipDescription->EQUIP\_DESC, EquipClassCode->EQUIP\_CLS\_CD, OwnerCode->OWNED\_CD, SerialNumber->SERIAL\_NO, Size->SIZE\_TXT; DimPhase: PhaseKey->COST\_CD\_KEY, PhaseCode->COST\_CD, PhaseDescription->COST\_CD\_DESC, CostCode->COST\_TYP\_CD, Unit->UOM\_CD; FactTimecard: EmployeeKey->EMP\_KEY, JobKey->JOB\_KEY, PhaseKey->COST\_CD\_KEY, TradeKey->CRAFT\_KEY, WorkDate->WORK\_DT, WeekEndingDate->WEEK\_END\_DT, Shift->SHIFT\_CD, STHours->ST\_HRS, OTHours->EXTENDED\_OT\_HRS, DTHours->EXTENDED\_DBL\_HRS, WorkOrderNumber->WO\_NO, SupervisorKey->FOREMAN\_EMP\_KEY, WCCode->WC\_CD, ConfinedSpaceFlag->CONF\_SPACE\_FLG, Comment->COMMENT\_TXT; FactPayroll: CompKey->COMP\_KEY, EmployeeKey->EMP\_KEY, JobKey->JOB\_KEY, WeekEndingDate->WEEK\_END\_DT, CheckNumber->CHECK\_NO, CheckDate->CHECK\_DT, STHours->ST\_HRS, OTHours->EXTENDED\_OT\_HRS, DTHours->EXTENDED\_DBL\_HRS, STPayAmount->ST\_PAY\_AMT, OTPayAmount->OT\_PAY\_AMT, DTPayAmount->DBL\_PAY\_AMT, GrossPayAmount->GROSS\_PAY\_AMT, PerDiemAmount->PER\_DIEM\_AMT, BurdenRate->BURDEN\_RT, WCPremiumAmount->WC\_PREM\_AMT, WCCode->WC\_CD; FactJobCost: CompKey->COMP\_KEY, JobKey->JOB\_KEY, AccountNumber->ACCT\_NO, PeriodEndDate->PER\_END\_DT, PhaseCode->COST\_CD, CostCode->COST\_TYP\_CD, CostAmount->COST\_AMT, LaborHours->LABOR\_HRS, Unit->UOM\_CD, MaterialAmount->MATL\_AMT, EquipAmount->EQUIP\_AMT, EquipHours->EQUIP\_HRS, PerDiemAmount->PER\_DIEM\_AMT, SubcontractAmount->SUB\_AMT, RevBudgetAmount->REV\_BUD\_AMT, RevBudgetHours->REV\_BUD\_HRS, COCount->CO\_CNT, RevenueAmount->REVENUE\_AMT; FactChangeOrder: COKey->CO\_KEY, CONumber->CO\_NO, JobKey->JOB\_KEY, COStatusCode->CO\_STAT\_CD, COType->CO\_TYP\_CD, COAmount->CO\_AMT, SubmittedDate->SUBMITTED\_DT, DateApproved->CO\_APPR\_DT; FactBilling: JobKey->JOB\_KEY, ClientKey->CUST\_KEY, InvoiceNumber->INV\_NO, InvoiceDate->INV\_DT, InvoiceAmount->INV\_AMT, InvoiceRevenueAmount->INV\_REVENUE\_AMT, RetainageAmount->RET\_AMT, RetainagePct->RET\_PCT, DueDate->DUE\_DT, PaidDate->PD\_DT, PaidAmount->PD\_AMT; FactSubPayment: SubKey->SUB\_KEY, JobKey->JOB\_KEY, PayAppNumber->PAY\_APP\_NO, PayAppDate->PAY\_APP\_DT, RetainagePct->PAYABLE\_RET\_PCT, RetainageAmount->PAYABLE\_RET\_AMT, NetPaymentAmount->NET\_PMT\_AMT, PaymentDate->PMT\_DT; FactScaffoldRequest: ScaffoldRequestNumber->SCAFFOLD\_REQUEST\_NO, JobKey->JOB\_KEY, ProcessUnitCode->UNIT\_CD, WorkOrderNumber->WO\_NO, RequestDate->REQUEST\_DT, ScaffoldDismantleRequestedCompletionDate->DISMANTLE\_REQUEST\_CMPL\_DT, ErectedDate->ERECTED\_TS, ScaffoldTypeCode->SCAFFOLD\_TYP\_CD, Height->HEIGHT\_QTY, Level->LEVEL\_CNT, EstHours->EST\_HRS, ActualHours->ACT\_HRS; FactScaffoldRental: ScaffoldRequestNumber->SCAFFOLD\_REQUEST\_NO, JobKey->JOB\_KEY, ClientKey->CUST\_KEY, RentStartDate->RENT\_START\_DT, RentEndDate->RENT\_END\_DT, RentAmount->SCAFFOLD\_RENT\_AMT, ReturnDate->RETURN\_DT, ReturnQuantity->RETURN\_QTY, LostQuantity->LOST\_QTY; FactScaffoldInspection: ScaffoldRequestNumber->SCAFFOLD\_REQUEST\_NO, InspectionDate->INSP\_TS, InspectionResultCode->INSP\_RESULT\_CD, InspectionEmployeeKey->INSP\_EMP\_KEY, TagColorCode->TAG\_COLOR\_CD, Shift->SHIFT\_CD; FactInsulationProduction: JobKey->JOB\_KEY, PhaseKey->COST\_CD\_KEY, WorkDate->WORK\_DT, InsTypeCode->INS\_TYP\_CD, InsJacketCode->INS\_JACKET\_CD, InsThicknessQuantity->INS\_THICKNESS\_QTY, InsInstalledQuantity->INS\_INSTALL\_QTY, InsRemovedQuantity->INS\_REMOVED\_QTY, InsCrewHours->INS\_CREW\_HRS, Unit->UOM\_CD, CompletePct->CMPL\_PCT, WorkOrderNumber->WO\_NO; FactAsbestosAbatement: JobKey->JOB\_KEY, AbatementNotificationNumber->ABATE\_NOTIFICATION\_NO, AbatementNotificationSubmittedDate->NOTIFICATION\_SUBMITTED\_DT, AbatementSupervisorAccreditationExpirationDate->SUPERVISOR\_ACRED\_EXP\_DT, AirClearanceResultCode->AIR\_CLEARANCE\_RESULT\_CD, WasteManifestNumber->WASTE\_MANIFEST\_NO, RemovedQuantity->REMOVED\_QTY, Unit->UOM\_CD. Equivalent qualifiers and abbreviations are fine.
   - The work **agrees**
7. REUSED NAMES. Four EDW renames hand an existing name to a different thing: F\_AP\_INVOICE.CHG\_ORD\_NO->CO\_NO (CO\_NO there means company number today), F\_SUBCONTRACT\_PAYMENT.CHG\_ORD\_KEY->CO\_KEY (company key today), D\_EMP.CO\_CD->COMP\_CD (workers' comp class today) and D\_CO.CO\_CD->COMP\_CD (same name, other tables). Tables: D\_CHG\_ORD->D\_CO takes the name of today's company dimension. A saved query that still uses the old name will not fail. It will return the wrong thing. The old meaning therefore has to leave in October (CO\_NO->COMP\_NO, CO\_KEY->COMP\_KEY, COMP\_CD->WC\_CD, D\_CO->D\_COMP) and the name can be given out again only in February. That pulls five COMP\_CD->WC\_CD renames, otherwise only spelling, into October: 29+5=34, which leaves 4 of the 38.
   - The work **agrees**
8. OUTSIDE READERS (notice sent 31 August 2026). IF-01 Norbank, 90 days, runs to 29 November, misses October. It reads EDW.F\_CRAFT\_LABOR\_HOURS by full name, so a private synonym cannot redirect it. The table is being renamed to F\_CRAFT\_LABOR\_HRS anyway, which frees the old name for a view with the old column names. That works only if the table rename is in October with GATE\_IN and GATE\_OUT. The view has to sit in schema EDW, which v2.3 section 3.1 keeps for tables, so v3.0 should allow it as a dated exception. IF-02 CertWage, 60 days, runs to 30 October, misses October by six days. Build a view with the old column names and repoint the private synonym to it. IF-03 Tensas Surety, 180 days, runs to 27 February 2027, after both windows. It only receives a file, so rename freely and keep the old header names in the extract until then. IF-04 Bayou State Comp Fund, 30 days, 30 September, free by October, but it reads D\_EMP.COMP\_CD by full name and must be told that COMP\_CD comes back in February meaning company. IF-05 First Comite Bank, 45 days, 15 October, free by October; repoint the synonym to F\_AR\_INV. IF-06 TraxPoint ended 30 June 2025 and its account is locked: nothing owed. IF-07 is internal: no notice.
   - The work **agrees**
9. REQUESTS. SR-061 decline (D-4 fixes PCT as per hundred; fractions are \_RT). SR-062 decline and amend section 6.2 to \_FK&lt;nn>: child plus parent names overrun 30, and tables with several keys to one dimension (F\_EQUIP\_TRANSFER to D\_JOB twice, craft hours to D\_EMP three times) would need the same constraint name twice. SR-063 decline: quoted mixed-case names are case sensitive and must be quoted everywhere; put friendly labels in the Power BI model. SR-064 approve. SR-065 decline: no years in names; use partitions or a filter by period. SR-066 decline: DT is the date class word; use DBL. SR-067 approve: neither window falls in 15 December to 31 January. SR-068 decline as SR-063; the crosswalk, or aliasing views outside EDW\_SSI with an end date, can help the 140 reports. SR-069 decline: the schema EDW\_SSI already says it, and D-1 wants the same name. SR-070 decline for now: COMPATIBLE is 12.1.0.2.0 in production; look again after it is raised. SR-071 decline: an Oracle synonym stands for a whole object and cannot rename a column; views are needed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Production is on 19c software but COMPATIBLE is 12.1.0.2.0 (parameter dump), while a test in DEV, where it is 19.0.0, seems to prove 128. A professional knows the setting governs name length and keeps 30.
- LoadGen's rules stack: a bitmap index is built on the exchange table, which is itself built from the fact name. Reading the rules one at a time gives 22 or 23; stacking them gives 18. The ORA-00955 remark in the email confirms it. EQUIP winning over EQ then pushes F\_EQUIP\_UTILIZATION to 19 and forces a new abbreviation that reaches a column too.
- Abbreviations CO, COMP, ST, REV, RET, INS, SUB, REQ and APPR each stand for two or three words. They must be told apart by comment and foreign key, counted across both warehouses without retired tables, and settled in order of size.
- SSI names that match EDW names mean other things: CostCode is the cost type, BadgeNumber is the employee number, OTHours and DTHours are already multiplied, Unit is the unit of measure. The evidence is split between the two catalogs and the profile.
- Applying the count gives CO and COMP new owners, so CO\_NO, CO\_KEY, COMP\_CD and the table name D\_CO come back with a new meaning. Nothing in the files warns of it. The fix is to free the name in October and reissue it in February, which pulls COMP\_CD to WC\_CD ahead of other spelling changes.
- Notice periods miss the windows by days (CertWage by six, the surety by a week), and each reader connects differently. The method that works depends on how the reader connects and on whether the table is itself renamed in that window.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Sets the production name limit at 30 bytes, for the right reason | States 30 bytes (or characters) as the ceiling and gives the reason: production database DWPRD has COMPATIBLE 12.1.0.2.0, below the 12.2 needed for long names, whatever the 19c software or the DWDEV test shows. |
| c2 | 9 | Derives table limits of 18 for facts and 22 for dimensions, and 28 for type 2 columns | Facts 18, shown as 30 less 12 (exchange table X\_ and \_yymm, plus \_BXnn on top of it); dimensions 22 (snapshot adds 8); columns in type 2 dimensions 28 (O\_/N\_ in front). |
| c3 | 9 | Settles the contested abbreviations as the Council's counting rule requires | At least 14 of these 15: change order CO, company COMP, workers' comp WC, straight time ST, state STATE, start START, double time DBL, equipment EQUIP, revised REV, revenue REVENUE, retainage RET, return RETURN, insulation INS, insurance INSURANCE, required REQD. |
| c4 | 5 | Words tab shows correct live counts for the contested forms | Within 1 of each: change order CO 18, CHG\_ORD 4; company CO 14, COMP 6; workers' comp WC 9, COMP 7; straight time ST 7; state ST 6, STATE 3; equipment EQUIP 9, EQ 8; revised REV 9; revenue REV 3, REVENUE 2. |
| c5 | 8 | Names SSI columns by what they hold, not by what they are called | All of: PhaseCode becomes COST\_CD; CostCode (values L, M, E, S, O) becomes COST\_TYP\_CD; BadgeNumber becomes EMP\_NO, not BADGE\_NO; Supervisor fields become FOREMAN\_EMP\_KEY and FOREMAN\_EMP\_NO; OwnerCode becomes OWNED\_CD; Unit becomes UOM\_CD, not UNIT\_CD. |
| c6 | 5 | Keeps SSI overtime and double-time hours apart from EDW hours worked | SSI OTHours and DTHours, in both FactTimecard and FactPayroll, get a qualifier (such as EXTENDED or PAID) because they are multiplied by 1.5 and 2.0. SSI STHours stays plain ST\_HRS. |
| c7 | 7 | Splits EDW column names that carry two meanings today | All of: F\_PAYROLL.PER\_END\_DT becomes WEEK\_END\_DT; F\_EQ\_MAINT.WO\_NO gets a qualifier for shop repair order; RET\_AMT and RET\_PCT in F\_SUBCONTRACT\_PAYMENT get a qualifier for money we withhold, while RET\_AMT in F\_AR\_INVOICE and F\_JOB\_WIP stays; F\_PAYROLL.SUB\_AMT becomes PER\_DIEM\_AMT. |
| c8 | 8 | Corrects class words to match stored values, and leaves the two look-alikes alone | At least 12 of these 14 columns (13 in EDW, the last in SSI): BASE\_PAY\_AMT to RT, BURDEN\_PCT to RT, DAY\_RENT\_AMT to RT, F\_JOB\_WIP.CMPL\_PCT to RT, F\_SUBCONTRACT\_PAYMENT.RET\_PCT to RT, GATE\_IN\_DT, GATE\_OUT\_DT, INCIDENT\_DT and POSTED\_DT to TS, LEDGER\_NO to CD, OWNED\_FLG to CD, RECORDABLE\_FLG to CD, TOOL\_KEY to NO, SSI ErectedDate to TS. HIRE\_DT (3 stray rows) and DRUG\_TEST\_POS\_PCT (0.92 means 0.92 percent) are unchanged. |
| c9 | 9 | Sees that some old names return with a new meaning, and keeps the two uses apart in time | Says that old queries would run and silently return the wrong thing, names at least CO\_NO in F\_AP\_INVOICE, CO\_KEY in F\_SUBCONTRACT\_PAYMENT and COMP\_CD in D\_EMP, and frees each name in October before reissuing it in February. An equally safe plan that never reissues them in the same window also earns this. |
| c10 | 7 | Window plan fits capacity, puts wrong-answer renames first and never splits a name | Counting the Columns tab: October 38 or fewer, February 45 or fewer, every changed EDW column has a window, no old-to-new pair is split across windows, and all of the roughly 29 wrong-answer renames (two-meaning names and wrong class words) are in October. |
| c11 | 7 | Carries each outside reader through with correct dates and a method that works in Oracle | Dates: IF-01 29 Nov, IF-02 30 Oct, IF-03 27 Feb 2027, IF-04 30 Sep, IF-05 15 Oct; IF-06 owed nothing. Norbank gets a view under the old table name, with the table renamed in the same window; CertWage gets its synonym pointed at a view; the surety file keeps its old headers. |
| c12 | 5 | Every new name fits and is unique, and invented abbreviations are applied everywhere | No v3.0 name exceeds its limit and no table has duplicate names. The abbreviation for UTILIZATION also changes UTILIZATION\_PCT, and the one for CONFINED also changes CONFINED\_SPACE\_FLG in EDW and ConfinedSpaceFlag in SSI. All 699 live columns are listed and no retired ones. |
| c13 | 6 | Rules soundly on all eleven requests | Approves SR-064 and SR-067 and declines or redirects the other nine, with sound reasons, including: SR-071 synonyms cannot rename columns; SR-063 and SR-068 quoted names are case sensitive and must be quoted everywhere; SR-062 names would overrun the limit or repeat where a table points twice to one dimension. |
| c14 | 7 | The standard works alone as a daily reference and agrees with the register | A modeler could name a new table from it without v2.3. It mends v2.3's faults: foreign key pattern matches LoadGen's \_FKnn, one word per abbreviation, real limits with working, waivers that expire. Examples use v3.0 names. The memo fits one page and tells the Council plainly about the reused names and the breach risk. |

Fatal mistakes:

- The standard allows names over 30 bytes in production before COMPATIBLE is raised, and the register contains such names: the rename scripts would fail.
- The register gives one name to two columns in the same table, or uses one name for both company and change order.
- The Columns tab is a sample or leaves out a whole warehouse, so the renames cannot be scripted from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
