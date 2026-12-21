# Issue the next warehouse naming standard

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16127 of [Data Warehousing Specialists](../../../jobs/15-computing-and-math/15-1243.01-data-warehousing-specialists/README.md)

> **O\*NET task:** Develop or maintain standards, such as organization, structure, or nomenclature, for the design of data warehouse elements, such as data architectures, models, tools, and databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1243.01-data-warehousing-specialists/16127-everyday-issue-the-next-warehouse-naming-standard/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Update a freight audit firm's data warehouse naming standard, abbreviation list and change request log so a new parcel build can start from them. |
|:---|:---|
| Employer (invented) | Tower Drive Freight Audit, Inc., Green Bay, WI |
| To hand over | Word naming standard, Excel abbreviation workbook and completed Excel request log |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

Covering note. The graders did not see it.

> Denise,
>
> The standard, the abbreviation workbook and the closed request log are ready for your Monday signature. Your approval date is blank.
>
> **Version:** it's 3.0, effective November 2. Section 2 calls for a whole number when something built correctly under the old release no longer meets the new one. The datetime and monthly table rules both do that.
>
> **The 20 requests:** 13 approved, 3 approved with a change, 2 declined, 1 deferred (plain English view names, back in January) and 1 already covered (subject codes in view names).
>
> **Zachary's 40 terms:** 23 are in as he asked, 4 are in with a different abbreviation, 7 were already on the list, and 6 are declined.
> - **Changed:** commercial is `cmrcl`, dimensional is `dmnsl`, express is `exprs` and surcharge is `srchg`. The first three were taken, and `srchg` is the more common form in our columns. He may push back on `dim`, but it is already the dimension table prefix.
> - **Declined:** label, peak, width and zone are short enough to spell out. Address correction is built from its two words. Incentive means discount here, so it goes on the Do not use tab.
>
> **For Lars:** the examples and checklist match the new rules. Appendix C gives him all 29 parcel names with data types.
>
> **Appendix B:** it now has 48 lines. I added 41 from Joseph's export and took off the two for `fact_frt_bill_old`, which was dropped in August. Nothing is renamed.
>
> **Judgment calls to check before you sign**
> - **Vowels:** 9.5 says to drop them, but I accepted a few of Zachary's that keep one, such as `consl`, `decl` and `publ`. The list already has many like that, such as `alloc` and `calc`.
> - **Name order:** 6.1 now says where `utc`, `local`, `txn` and `last4` sit in a column name. The review's decisions needed that, but the notes don't spell it out.
> - **Dates:** I used October 16 as the prepared date and as the decision date for the abbreviation requests. Change it if you want another.
>
> **One question for Zachary before November 2:** is the parcel shipper account number the same thing as `acct_nbr` in `brdg_clnt_carr`? If so, 6.3 says it should have the same name. I used `shpr_acct_nbr`, following his description.
>
> Files are in output/:
> - DW_Naming_Standard_v3.0.docx
> - DW_Abbreviations_v3.0.xlsx
> - Standards_Change_Requests_2026Q3.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 20 requests and 40 parcel terms are answered, the three files agree with each other, and the list of old names matches the warehouse export. The director can sign it and the builder can work from it.
- **Nothing** (counts). All 20 requests and 40 parcel terms are answered, the three files agree with each other, and the list of old names matches the warehouse export. The director can sign it and the builder can start.
- **Nothing**. All 20 requests and 40 parcel terms are answered, the new rules match the review notes, and the list of old names agrees with the column export. It is ready to sign and hand to Lars.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new naming standard, abbreviation list and request log are complete, agree with each other and match the review decisions. The list of old names matches the column export exactly, and the parcel names are ready to build from. No mistakes were found.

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
| What it does best | Every rule, example, checklist line, exception and parcel name agrees across all three files and with the actual warehouse column export. | Every request is carried correctly through the rules, examples, checklist, exception list, workbook and log, and the column counts match the export. | Every decision is carried consistently through the rules, examples, checklist, exceptions list, abbreviation list and log, and the counts match the column export. |
| What holds it back | Layout is plain, with some tables splitting across pages and small print in the log; nothing affects use. | Small finish points only: some tables split across pages, and the version 3.0 history entry is one dense block. | Layout is plain, with several tables splitting across pages and one dense revision history entry that is hard to scan. |
| Why this grade | All 20 requests and 40 parcel terms are answered briefly and correctly, and the exception list matches the real database. The new builder can work from it alone. Most professionals would miss a few clashes or exceptions. | All three files are complete, agree with each other and could be signed Monday. It caught the clashing abbreviations and listed every old name that breaks the new rules, where most people would miss a few. | All 20 requests and 40 parcel terms are answered correctly and plainly. The exceptions list matches the real warehouse columns, and the new contractor gets ready-made names. Most professionals would miss a clash, a column or an example somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Version number by section 2.5: new datetime, txn and snapshot rules break names built correctly under 2.3, so 3.0 is right. File names, header, effective date and workbook all agree, and the approval date is blank.
- Rebuilt Appendix B from the October 9 column export with code: 48 lines expected, 48 present, none missing, extra or duplicated. 41 are new and 7 carried over, and the dropped fact\_frt\_bill\_old is gone.
- Counted the competing spellings in the export: cnsgn 12 to consg 3, detn 4 to det 2, tndr 9 to tend 2, srchg 5 to schg 3. All match the log, and the majority form was listed each time.
- Abbreviation list: all 167 old rows unchanged and 35 added, as claimed. No duplicate abbreviations, no clash with class words, and prefix or subject code matches only for the same word. New entries meet the length and first-letter rules, and the list is in alphabetical order.
- Class words: the document table and the workbook tab are identical, with msr added and amt, dtm and wt updated.
- Design review decisions CR-058 to CR-077: each was traced to its rule, example, checklist line and revision history entry, and all agree with Yuki's notes.
- Request log: all 20 requests and all 40 parcel terms are answered. The 23/4/7/6 split is correct, 'on the list since' claims are correct, the original cells are unchanged, and the 'where it went' references I checked are correct.
- Appendix C: all 29 parcel names and data types were derived independently from the rules and match. All are under 40 characters.
- Word file has no tracked changes or comments. Page images of the document and the workbook pages I viewed show nothing cut off, overlapping or unreadable.

Inspector 2:

- Version number: section 2.5 calls for a whole number, because old-style dtm and mth names no longer comply. 3.0 is right, and the file names, header, document control and workbook all agree.
- Appendix B rebuilt from the October 9 column export with code: 48 lines expected and 48 present (7 from 2.0, 41 new), none missing or extra. fact\_frt\_bill\_old is correctly removed.
- Usage counts recomputed from the export: cnsgn 12 and consg 3, detn 4 and det 2, tndr 9 and tend 2, srchg 5 and schg 3. All match the log, and the more-used form is the one listed.
- Abbreviation list checked against section 9: no duplicates, no clashes with class words or prefixes, all new entries 2 to 5 letters with the right first letter, and sorted. 35 were added, as stated.
- Each design review decision (CR-058 to CR-077) traced into the standard, the checklist, the class words and the log. All are carried through correctly.
- Parcel terms tab: all 40 lines answered. The tally of 23, 4, 7 and 6 is right, and each reason agrees with the list and the rules.
- Appendix C: all 29 parcel names are present, follow the rules, are under 40 characters, and have data types that match section 7.
- Class words tab compared with section 7 of the standard: identical, including msr and the new amt, dtm and wt wording.
- Request log: all 20 requests have an answer, reason, decider, date and location. The original request text is unchanged and the section references are correct.
- Word file: no tracked changes or comments, approval date blank, no leftover 30-character, Oracle or mth-pattern text. Page images show nothing cut off or overlapping.

</details>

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
   - The work **differs, and the work is right**: Incentive pointed to discount under 9.8; correction spelled out under section 4. Both follow the rules.
6. Rule requests follow the September 30 notes: CR-058, 060, 062, 064, 065, 068, 070, 072, 074, 075, 076 approved and written into the standard; CR-077 answered as a clarification (view names do not carry the subject code); CR-059 declined; CR-069 deferred to January. New content: utc/local before dtm, plain amt is USD with txn\_crncy\_cd and exch\_rate required beside any txn amount, cci\_&lt;table>, eff\_start\_dt/eff\_end\_dt/curr\_flag with 9999-12-31, job frequency ending, \_snap\_dly/\_snap\_wkly/\_snap\_mthly, last four digits only, pcl subject area, 40-character limit, msr class word in inches decimal(7,2), wt in pounds. Class word msr is in both the standard and the workbook.
   - The work **agrees**
7. Old text that must change with the rules: the 30-character limit in section 4, 5.3 and Appendix A; the Oracle remark; the mth summary pattern and fact\_gla\_accrl\_mth example in section 5 and Appendix A; the job pattern and example; the actl\_dlvry\_dtm example in section 6; 8.4 to 8.6; the header, document control and revision history.
   - The work **agrees**
8. Appendix C names with data types (Parcel names tab): Parcel invoice fact = fact\_pcl\_inv; Parcel package fact = fact\_pcl\_pkg; Parcel charge fact = fact\_pcl\_chrg; Parcel service dimension = dim\_pcl\_svc; Monthly snapshot of package volume = fact\_pcl\_vol\_snap\_mthly; Invoice date key = inv\_date\_key; Shipper account number = shpr\_acct\_nbr; Invoice received date and time = inv\_rcvd\_utc\_dtm; Surrogate key of the package row = pcl\_pkg\_key; Tracking number = trkg\_nbr; Zone code = zone\_cd; Actual weight = actl\_wt; Dimensional weight = dmnsl\_wt; Billed weight = bld\_wt; Package length = pkg\_len\_msr; Package width = pkg\_width\_msr; Package height = pkg\_hgt\_msr; Declared value amount = decl\_value\_amt; Residential delivery flag = resi\_dlvry\_flag; Address correction flag = addr\_corr\_flag; Guaranteed service refund eligible flag = gsr\_elig\_flag; Actual pickup date and time = actl\_pkup\_local\_dtm; Actual delivery date and time = actl\_dlvry\_local\_dtm; Charge type code = chrg\_type\_cd; Published charge amount = publ\_chrg\_amt; Net charge amount = net\_chrg\_amt; Net charge amount in the invoice currency = net\_chrg\_txn\_amt; Currency code of the invoice = txn\_crncy\_cd; Exchange rate = exch\_rate. The word for dimensional follows whatever abbreviation was chosen. Surrogate key of a fact is bigint, date key int, weights decimal(10,2), measures decimal(7,2), currency code char(3) or varchar(10).
   - The work **differs, and the work is right**: Uses fact\_pcl\_pkg\_vol\_snap\_mthly and addr\_correction\_flag; both follow the rules and fit 40 characters.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
