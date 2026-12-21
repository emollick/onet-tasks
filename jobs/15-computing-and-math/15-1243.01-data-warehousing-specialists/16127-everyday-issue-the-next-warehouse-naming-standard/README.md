# Issue the next warehouse naming standard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16127

> **O\*NET task:** Develop or maintain standards, such as organization, structure, or nomenclature, for the design of data warehouse elements, such as data architectures, models, tools, and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a freight audit firm's data warehouse naming standard, abbreviation list and change request log so a new parcel build can start from them. |
|:---|:---|
| Employer (invented) | Tower Drive Freight Audit, Inc., Green Bay, WI |
| To hand over | Word naming standard, Excel abbreviation workbook and completed Excel request log |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 10 minutes; GPT-6.1 Terra: 40 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**  
> Tower Drive Freight Audit, Inc., Green Bay
>
> **To:** Wei Hill  
> **From:** Denise Rodriguez, Director of Data Services  
> **Date:** Tuesday, October 13, 2026  
> **Re:** Next release of the naming standard
>
> Wei,
>
> Quick one between meetings. Lars George starts the parcel build Monday, November 2, and the naming standard he'd be handed today doesn't have the word parcel in it. Please get the next release out, effective November 2.
>
> It needs to take in all 20 requests open in the log, CR-058 to CR-077. The design review settled the rule ones on September 30 and Yuki's notes have what we decided. The abbreviation ones are yours to decide, Zachary's parcel list included. If somebody's abbreviation won't work under section 9, pick one that does.
>
> Joseph's column export from Friday is in the folder. Use it for Appendix B and for anything we've been spelling two ways. We are not renaming anything that already exists.
>
> I need three files back:
>
> 1. The standard, Word, complete and clean. No tracked changes. Lars will be working from it on his own, so please make sure the examples and the checklist match the new rules too.
> 2. The abbreviation workbook, Excel, same version number as the standard.
> 3. The request log, Excel, with every request and every line on the Parcel terms tab answered. People will read their own answers, so keep the reasons short and plain.
>
> Work out the version number from section 2. Leave my approval date blank.
>
> Friday the 16th, please. I'm signing it Monday morning and then I'm out until Thursday.
>
> Denise
>
> **In the folder**
>
> - DW_Naming_Standard_v2.3.docx
> - DW_Abbreviations_v2.3.xlsx
> - Standards_Change_Requests_2026Q3.xlsx
> - Design_Review_Notes_2026-09-30.docx
> - tddw_columns_2026-10-09.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DW\_Abbreviations\_v2.3.xlsx](inputs/DW_Abbreviations_v2.3.xlsx) · Excel workbook, 13 KB
- [DW\_Naming\_Standard\_v2.3.docx](inputs/DW_Naming_Standard_v2.3.docx) · Word document, 44 KB
- [Design\_Review\_Notes\_2026-09-30.docx](inputs/Design_Review_Notes_2026-09-30.docx) · Word document, 38 KB
- [Standards\_Change\_Requests\_2026Q3.xlsx](inputs/Standards_Change_Requests_2026Q3.xlsx) · Excel workbook, 12 KB
- [tddw\_columns\_2026-10-09.csv](inputs/tddw_columns_2026-10-09.csv) · CSV table, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DW\_Abbreviations\_v3.0.xlsx](output/DW_Abbreviations_v3.0.xlsx) · Excel workbook, 14 KB
- [DW\_Naming\_Standard\_v3.0.docx](output/DW_Naming_Standard_v3.0.docx) · Word document, 48 KB
- [Standards\_Change\_Requests\_2026Q3.xlsx](output/Standards_Change_Requests_2026Q3.xlsx) · Excel workbook, 14 KB

DW\_Naming\_Standard\_v3.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DW_Naming_Standard_v3.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DW_Naming_Standard_v3.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The standard, the abbreviation workbook and the request log are done. The first two are version 3.0, effective November 2. Your approval date is blank.
>
> **Why 3.0:** section 2.5 calls for a whole number when something built correctly under the old release would no longer meet the new one. A plain `_dtm` column or a `_mth` table now falls in that group.
>
> **Request log:** all 20 requests are answered.
>
> | Answer | Requests |
> |---|---|
> | Approved | 13 |
> | Approved with change | 3 (CR-061, CR-071, CR-073) |
> | Declined | 2 (CR-059 `is_` flags, CR-063 `cust`) |
> | Deferred | 1 (CR-069 plain English names, back in January) |
> | Already covered | 1 (CR-077 view names) |
>
> On Zachary's 40 parcel words, 23 are approved as asked and 5 got a different form. Another 7 were already on the list, and 5 are declined.
>
> **Parcel names for Lars:** the new Appendix C has all 29 names from the log, with data types for the columns.
>
> **Appendix B:** it now has 48 lines.
> - 41 are new, and 24 of those are datetime columns that don't say which clock they are on.
> - The two `fact_frt_bill_old` lines came off because the table was dropped in August.
> - For the words we spelled two ways, the more common form won: `cnsgn`, `detn`, `tndr` and `srchg`. Nothing is renamed.
>
> **Please look at these before you sign:**
> 1. **Incentive:** Zachary's note calls it the carriers' word for a discount tier, so I declined it and pointed it to discount. If parcel needs to tell the two apart, that should change.
> 2. **Package volume snapshot:** it is `fact_pcl_pkg_vol_snap_mthly`. Without `vol`, its key would have the same name as the package table's key. I reworded 8.1 to say how snapshot keys are named, which the design review didn't cover.
> 3. **Address correction:** Zachary's `adcor` was made up, so it is built from its two words. That meant adding correction (`crctn`), which nobody had asked for by itself.
> 4. **Vowels:** section 9.5 says to drop them, but about 30 forms already on the list keep one (`alloc`, `dest`). I let Zachary's similar ones stand, such as `consl` and `decl`.
> 5. **Dates:** I used October 16 as the prepared date and as the decision date on the abbreviation requests. Change them if you want another day.
>
> Files are in /work/output:
> - DW_Naming_Standard_v3.0.docx
> - DW_Abbreviations_v3.0.xlsx
> - Standards_Change_Requests_2026Q3.xlsx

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

- **Nothing**. All requests are answered, the rules match the meeting decisions, and the old-names list agrees with the column export. One log entry omits a section number, which changes nothing for the builder or the requester.
- **Nothing** (counts). All 20 requests and 40 parcel terms are answered, and the rules, examples, checklist and old-name list agree with the meeting decisions and the column export. One log entry omits a section reference, which changes nothing anyone does.
- **Nothing**. All three files are complete, agree with each other and follow the meeting decisions. The old-names list matches the column export. One log entry omits a section reference, which changes nothing anyone would build or decide.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The request log's entry for the datetime clock rule (CR-058) leaves out section 7 of the standard, where the date-and-time definition was also changed. The entry should list section 7 with the other places. *(missing)*

The verdict: All three files are complete, consistent and ready to use: the rules, examples, checklist, old-name list and parcel names match the review decisions and the column export. The only fault found is a minor one, a missing section reference in the request log.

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
| What it does best | Every rule change is carried consistently through the examples, checklist, old-names list and parcel names, and matches the column export exactly. | Every decision is carried consistently through rules, examples, checklist, old-names list, parcel names, workbook and log, so a newcomer could build from it alone. | Every decision is carried consistently through rules, examples, checklist, old-name list and parcel names, so the new builder can work alone. |
| What holds it back | The log entry for the datetime clock rule leaves out section 7, one of the places where the standard changed. | The log entry for the datetime clock rule omits section 7 from the places changed, a harmless record-keeping slip. | The log entry for the datetime clock rule leaves out section 7, where the definition also changed. |
| Why this grade | All three files are ready to sign. The version number is right, all 20 requests and 40 parcel terms have plain answers, and the old-names list matches the export. Most professionals would miss several of these details. | All three files are complete, agree with each other and can be signed as they stand. It catches the abbreviation clashes and old-name exceptions many professionals would partly miss, with only one trivial log omission. | All 20 requests and 40 parcel terms are answered plainly, the version number is right, and the list of old names matches the column export. Most professionals would miss several of these; the only slip is trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All requests and parcel terms are answered, the rules match the meeting decisions, and the old-names list agrees with the column export. A few loosely worded reasons in the log change no name or decision.
- **Nothing** (counts). All requests are answered, the new rules run through examples and checklist, and the old-names list matches the column export. The loosely worded reason on a few short forms changes no approved name, and Denise was told.
- **Nothing**. All requests are answered, the rules match the meeting's decisions, and the list of old names agrees with the column export. A loosely worded reason on eight short forms changes no name anyone will use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The log tells Zachary that eight short forms, such as consl, decl and publ, "fit the rules". They keep vowels the standard says to drop. The true reason, given only in the message to Denise, is that similar forms are already on the list. *(reasoning or advice)*

The verdict: The three files are complete, consistent and ready to use: all 20 requests are answered, the list of old names matches the column export, and the parcel names follow the new rules. The only flaw is an inaccurate reason given for eight approved abbreviations.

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
| What it does best | The rules, examples, checklist, old-name list and ready-made parcel names all agree, so a new builder can work from the standard alone. | The list of old names that stay matches the column export completely, and rules, examples, checklist and parcel names all agree with each other. | Every rule, example, checklist line, abbreviation and old-name exception agrees across all three files and matches the review notes and the column export. |
| What holds it back | Several log answers tell Zachary his short forms "fit the rules" when they keep vowels the standard says to drop. | Several answers to Zachary say his short forms "fit the rules" when they keep vowels the rule says to drop. | Several log answers tell Zachary his short forms "fit the rules" when they keep vowels the standard says to drop. |
| Why this grade | All 20 requests and 40 parcel words are answered, the old-name list matches the column export, and clashing abbreviations were caught. Most professionals would miss some of these. The one slip is a loosely worded reason. | All 20 requests and 40 parcel words are answered correctly, the version number is right, and the new builder gets ready-made names. Most professionals would miss some old columns or naming clashes; this has only a loosely worded reason. | All 20 requests and 40 parcel words are answered correctly, the old-name list is complete, and the new builder gets ready-made names. Most professionals would miss some clashes or exceptions. The only slip is a loosely worded reason. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Version number under section 2.5: 3.0 is right, because a plain \_dtm column or \_mth table would no longer comply. The effective date is November 2 and the approval date is blank in the standard.
- Compared v2.3 with v3.0 line by line against the September 30 design review notes: every rule decision is carried into the text, examples, class words and checklist. No leftover 30-character, Oracle or \_mth rule text.
- Rebuilt Appendix B from the column export: 48 lines. All 24 datetime columns without a clock are listed, views included, along with both cad\_amt columns, the three dim\_rate\_agrmt columns and the two \_mth tables. The dropped fact\_frt\_bill\_old lines are off. Every listed column exists in the export.
- Counted the double spellings in the export: cnsgn 12 to consg 3, detn 4 to det 2, tndr 9 to tend 2, srchg 5 to schg 3. The log has the same counts and the right winners.
- Checked all 203 abbreviations for length, first letter, duplicates and clashes with class words, codes and prefixes: no new term fails. The 36 added terms match the revision note.
- Request log: all 20 requests and all 40 parcel terms are answered. The tallies (13/3/2/1/1 and 23/5/7/5) match the message. The original request text is unchanged.
- Appendix C: all 29 names are present, built from approved words, under 40 characters, with data types that match section 7.
- Word file has no tracked changes or comments, and its header and version details are updated. Checked all 10 page images of the standard: nothing cut off or overlapping.
- Tested the new Rule abbreviations against 9.5: several keep vowels although the log says they fit the rules.

Inspector 2:

- Version number: section 2.5 calls for a whole number because \_dtm and \_mth names no longer conform. 3.0, effective 11/02/2026, agrees in the document control, header, workbook and message. The approval date is blank.
- Request log: all 20 answers, deciders and reasons were compared with the design review notes and they agree. The 13/3/2/1/1 split adds up, and no original text in the log was changed.
- Parcel terms tab: all 40 lines are answered. I recounted 23 approved, 5 changed, 7 already covered and 5 declined, which matches the message and CR-073.
- Workbook: all 203 abbreviations were tested by code for length, first letter, duplicates and clashes with class words, prefixes and subject codes. There are no new breaches, 36 terms were added as stated, and the list is sorted.
- Two-spelling counts from the column export: cnsgn 12 to consg 3, detn 4 to det 2, tndr 9 to tend 2, srchg 5 to schg 3. All match, and the right form won each time.
- Appendix B was rebuilt from the export: 48 lines (7 old, 41 new). All 24 non-audit datetime columns are listed, none is missing or extra, every object exists in the catalog, and the dropped table is off.
- Appendix C: all 29 names are present. Each was checked against the abbreviation list, class words, data types, key rule, clock rule, txn rule and 40-character limit, and all conform.
- Standard text: each design review decision was traced to its section, the examples and the checklist. No leftover 30-character, Oracle or mth rule was found, and there are no tracked changes or comments.
- Class words table in the standard matches the Class words tab in the workbook, including msr, wt, dist, amt and dtm.
- Page images of the standard, plus the first pages of the workbook and the log, show no overlapping or cut-off content that matters. Log rows wrap with automatic heights.
- Message claims (about 30 listed forms keep a vowel, 36 terms added, 24 datetime lines, 29 names) were recounted and hold. I counted 32 rule-made forms with a vowel.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The standard and workbooks are complete, consistent and usable; only the request log's explanation for eight approved forms is wrong. The forms themselves stand.
  - Correct the 'Fits the rules' reasons in Parcel terms for the eight vowel-keeping forms (consl, decl, publ and others) to say similar forms already on the list keep a vowel. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 40 minutes**. The approved forms conflict with the vowel-dropping rule, despite the log saying they fit it. Lars and the requesters need a consistent standard and answers.
  - Choose section 9-compliant forms for the eight parcel abbreviations, then update the workbook, request answers, parcel examples and decision counts consistently. (40 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Version number is 3.0, not 2.4. Section 2.5 gives a whole number when something built correctly under the old release no longer meets the new one; the datetime, snapshot, type 2 and currency rules all do that. Standard and abbreviation workbook both say 3.0, effective November 2, 2026, replaces 2.3, Denise's approval date blank.
   - The work **agrees**
2. Appendix B has 48 entries: 7 carried from v2.3 (the two fact\_frt\_bill\_old lines come off, table dropped August 21 and absent from the export), plus 41 new: 24 datetime columns without utc or local (19 in dw, 5 in mart views; etl\_load\_dtm and etl\_upd\_dtm excluded), 10 columns with a losing spelling (dw.fact\_aud\_carr\_scrcd\_mth.fuel\_schg\_var\_amt; mart\_frt.vw\_fuel\_var.bld\_fuel\_schg\_amt; mart\_frt.vw\_fuel\_var.calc\_fuel\_schg\_amt; dw.fact\_shp\_stop.consg\_name; dw.fact\_shp\_stop.consg\_city\_name; dw.fact\_shp\_stop.consg\_state\_cd; dw.fact\_shp\_stop.det\_hours\_qty; dw.fact\_shp\_stop.det\_amt; mart\_shp.vw\_tndr\_perf.tend\_cnt; mart\_shp.vw\_tndr\_perf.tend\_accepted\_cnt), 2 cad\_amt columns (dw.fact\_frt\_inv.inv\_cad\_amt, dw.fact\_pay\_pmt.pmt\_cad\_amt), 3 dim\_rate\_agrmt columns (eff\_dt, end\_dt, active\_flag) and 2 tables (dw.fact\_aud\_carr\_scrcd\_mth, dw.fact\_gla\_accrl\_mth). Datetime columns: dw.fact\_aud\_exc.exc\_open\_dtm; dw.fact\_aud\_exc.exc\_close\_dtm; dw.fact\_frt\_accsl.aprvl\_rqst\_dtm; dw.fact\_frt\_accsl.aprvl\_dtm; dw.fact\_frt\_inv.edi\_rcvd\_dtm; dw.fact\_frt\_inv.audit\_start\_dtm; dw.fact\_frt\_inv.audit\_end\_dtm; dw.fact\_frt\_inv.aprvd\_dtm; dw.fact\_gla\_alloc.posted\_dtm; dw.fact\_pay\_pmt.posted\_dtm; dw.fact\_shp\_event.event\_dtm; dw.fact\_shp\_event.edi\_rcvd\_dtm; dw.fact\_shp\_load.tndr\_sent\_dtm; dw.fact\_shp\_load.tndr\_accepted\_dtm; dw.fact\_shp\_load.actl\_pkup\_dtm; dw.fact\_shp\_load.actl\_dlvry\_dtm; dw.fact\_shp\_stop.appointment\_dtm; dw.fact\_shp\_stop.arvl\_dtm; dw.fact\_shp\_stop.departure\_dtm; mart\_aud.vw\_exc\_aging.exc\_open\_dtm; mart\_frt.vw\_inv\_dtl.edi\_rcvd\_dtm; mart\_frt.vw\_inv\_dtl.aprvd\_dtm; mart\_pay.vw\_pmt\_register.posted\_dtm; mart\_shp.vw\_on\_time.actl\_dlvry\_dtm.
   - The work **agrees**
3. Two-spelling terms are settled by column count in the export (9.7): surcharge = srchg (5 columns against 3 for schg); consignee = cnsgn (12 against 3 for consg); detention = detn (4 against 2 for det); tender = tndr (9 against 2 for tend).
   - The work **agrees**
4. Other abbreviation requests: CR-061 overcharge ovchg approved, undercharge undchg is six letters so a five-letter form such as udchg is used (Approved with change). CR-063 customer = cust declined, client/clnt is the approved word on the Do not use tab. CR-071 exchange exch approved, currency cannot be curr (already current) and is crncy, as the review's txn\_crncy\_cd shows. utc also goes on the list from CR-058.
   - The work **agrees**
5. Parcel terms, 40 lines. Approved as asked (24): ahs, consl, decl, das, dom, elig, grnd, gsr, hgt, incnt, intl, lps, len, mnfst, ovsz, pkg, pcl, publ, rfnd, resi, rtn, sat, sig, trkg. Already on the list (7): delivery dlvry, discount dscnt, hundredweight cwt, minimum min, pickup pkup, shipper shpr, volume vol (the listed form stands where Zachary's differs). Spelled out, five letters or fewer: label, peak, width, zone. Changed: dimensional not dim (table prefix), express not exp (expense), commercial not comm (commission), surcharge srchg not schg, address correction built as addr plus a new abbreviation for correction such as corr, not adcor. Any replacement that meets 9.3 to 9.5 and is unique is acceptable (for example dmnsl, exprs, cmrcl).
   - The work **differs, and the work is right**: Only incentive differs: declined under 9.8 as the carriers' word for discount, and flagged to Denise.
6. Rule requests follow the September 30 notes: CR-058, 060, 062, 064, 065, 068, 070, 072, 074, 075, 076 approved and written into the standard; CR-077 answered as a clarification (view names do not carry the subject code); CR-059 declined; CR-069 deferred to January. New content: utc/local before dtm, plain amt is USD with txn\_crncy\_cd and exch\_rate required beside any txn amount, cci\_&lt;table>, eff\_start\_dt/eff\_end\_dt/curr\_flag with 9999-12-31, job frequency ending, \_snap\_dly/\_snap\_wkly/\_snap\_mthly, last four digits only, pcl subject area, 40-character limit, msr class word in inches decimal(7,2), wt in pounds. Class word msr is in both the standard and the workbook.
   - The work **agrees**
7. Old text that must change with the rules: the 30-character limit in section 4, 5.3 and Appendix A; the Oracle remark; the mth summary pattern and fact\_gla\_accrl\_mth example in section 5 and Appendix A; the job pattern and example; the actl\_dlvry\_dtm example in section 6; 8.4 to 8.6; the header, document control and revision history.
   - The work **agrees**
8. Appendix C names with data types (Parcel names tab): Parcel invoice fact = fact\_pcl\_inv; Parcel package fact = fact\_pcl\_pkg; Parcel charge fact = fact\_pcl\_chrg; Parcel service dimension = dim\_pcl\_svc; Monthly snapshot of package volume = fact\_pcl\_vol\_snap\_mthly; Invoice date key = inv\_date\_key; Shipper account number = shpr\_acct\_nbr; Invoice received date and time = inv\_rcvd\_utc\_dtm; Surrogate key of the package row = pcl\_pkg\_key; Tracking number = trkg\_nbr; Zone code = zone\_cd; Actual weight = actl\_wt; Dimensional weight = dmnsl\_wt; Billed weight = bld\_wt; Package length = pkg\_len\_msr; Package width = pkg\_width\_msr; Package height = pkg\_hgt\_msr; Declared value amount = decl\_value\_amt; Residential delivery flag = resi\_dlvry\_flag; Address correction flag = addr\_corr\_flag; Guaranteed service refund eligible flag = gsr\_elig\_flag; Actual pickup date and time = actl\_pkup\_local\_dtm; Actual delivery date and time = actl\_dlvry\_local\_dtm; Charge type code = chrg\_type\_cd; Published charge amount = publ\_chrg\_amt; Net charge amount = net\_chrg\_amt; Net charge amount in the invoice currency = net\_chrg\_txn\_amt; Currency code of the invoice = txn\_crncy\_cd; Exchange rate = exch\_rate. The word for dimensional follows whatever abbreviation was chosen. Surrogate key of a fact is bigint, date key int, weights decimal(10,2), measures decimal(7,2), currency code char(3) or varchar(10).
   - The work **differs, and the work is right**: Only the snapshot differs: fact\_pcl\_pkg\_vol\_snap\_mthly follows the pattern, fits 40 characters and is explained.

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16127-issue-the-next-warehouse-naming-standard/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16127-write-the-data-warehouse-naming-and-design/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
