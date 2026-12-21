# Build the new project document type list

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › everyday assignment for O\*NET task 16232

> **O\*NET task:** Assist in the development of document or content classification taxonomies to facilitate information capture, search, and retrieval.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn seven years of free-typed document labels into one clean list of document types with definitions and synonyms, and map every old label to it. |
|:---|:---|
| Employer (invented) | Caliche Ridge Roof & Envelope Consultants, Austin, TX |
| To hand over | Excel workbook (Terms and Crosswalk sheets) and a term set import CSV |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Robert Ortega  
> **To:** Anna Dominguez  
> **Cc:** Jack Harris  
> **Date:** Tuesday, November 10, 2026, 11:52 AM  
> **Subject:** Doc Type list, need the new one by Friday noon
>
> Anna,
>
> Between meetings so this is quick. The Doc Type column in Project Docs is a mess. People have been typing in whatever they want since 2019 and we're at about 200 different values. Nobody can find anything. I need you to build the new list and map the old one to it.
>
> What I need back:
>
> 1. **DocType_Taxonomy.xlsx** with two sheets. Terms: the new groups and types, each with a definition and its synonyms. Crosswalk: every old value and where it goes.
> 2. **DocType_TermSet_Import.csv**, the same list in the format Jack loads.
>
> Jack's email has the columns and the rules for his script. Follow it to the letter, he's loading Monday the 16th and won't have time to fix things.
>
> I sat down with all the leads last week and my notes are attached. What they asked for is settled, so build from that. Group names and anything they didn't bring up are your call.
>
> Couple of things:
>
> - Some old values are junk drawers (Report, Misc, Warranty, a few more). Split those by file name. Only send a file to REVIEW if you really can't tell from the name what it is. Somebody has to open every one of those and it'll probably be me.
> - Look at the search report. Any time someone searched for a kind of document and got zero, I want that word to land on the right type from now on. Skip the stuff that isn't a document type.
>
> Attached: the library export from yesterday, the search report, my notes, Jack's email, his CSV template, and the old 2019 code list.
>
> Friday noon please. The leads get it Friday afternoon, so the definitions need to make sense to field people and not just to you and me.
>
> Thanks,  
> Robert
>
> Robert Ortega  
> Director of Operations  
> Caliche Ridge Roof & Envelope Consultants, Inc.  
> Austin, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-11-09\_JHarris\_DocType\_load\_requirements.eml](inputs/2026-11-09_JHarris_DocType_load_requirements.eml) · email, 3 KB
- [Dept\_notes\_DocType\_Nov2026.docx](inputs/Dept_notes_DocType_Nov2026.docx) · Word document, 38 KB
- [Doc\_Type\_Codes\_Rev2\_2019.pdf](inputs/Doc_Type_Codes_Rev2_2019.pdf) · PDF, 5 KB
- [ImportTermSet\_template.csv](inputs/ImportTermSet_template.csv) · CSV table, 1 KB
- [ProjectDocs\_library\_export\_2026-11-09.xlsx](inputs/ProjectDocs_library_export_2026-11-09.xlsx) · Excel workbook, 164 KB
- [site\_search\_queries\_2026-08-10\_to\_2026-11-06.csv](inputs/site_search_queries_2026-08-10_to_2026-11-06.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DocType\_Taxonomy.xlsx](output/DocType_Taxonomy.xlsx) · Excel workbook, 23 KB
- [DocType\_TermSet\_Import.csv](output/DocType_TermSet_Import.csv) · CSV table, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Robert,
>
> The new Doc Type list and the import file for Jack are done. I ran the crosswalk against yesterday's export the way Jack describes his script. All 2,665 files matched a row: 2,634 get a type and 31 go to REVIEW.
>
> **The list:** 8 groups and 48 types, built from what the leads decided. The definitions are in plain words and point to the near neighbor where people are likely to mix two up.
>
> **The crosswalk:** 206 old values, once upper/lower case and stray spaces are ignored. 27 of them split by file name. Two of those splits fix problems the leads raised:
> - **Change Order:** 11 of the 34 files were really our own added-services amendments, and they now go to Client Agreement Amendment.
> - **Submittal and Submittals:** of 130 files, 56 are our reviewed copies and 74 are unreviewed.
>
> **REVIEW:** these 31 files have names like scan0012.pdf, Doc1.docx, Final Report.pdf and Warranty.pdf. They are named in the Notes column, except the single scan filed under "2021".
>
> **Search:** 54 searches came back with zero. 39 were for a kind of document, and each now lands on one type. I skipped 12 office items (W-9, timesheet, PTO form and so on) and 3 misspelled client or project names.
>
> **My calls. Tell me if any are wrong:**
> - "Bulletin" goes to ASI, and "subcontract" goes to Subconsultant Agreement.
> - "Inspection report" and "site inspection" bring up Field Observation Report, but the word "inspection" isn't in any name or definition.
> - "Invoice," "submittal" and "warranty" alone aren't synonyms, because Jack allows a synonym on only one type. Searching those words still finds both types by name.
>
> **For Jack:**
> - Don't sort the Crosswalk sheet. The row order matters.
> - Group rows on the Terms sheet have an empty Type cell, matching the CSV.
> - Two synonyms, "O&M" and "O&M manual", contain an &. Your rule bars it only in group and type names, and people do search "o&m manual". If the loader objects, delete those two.
> - The crosswalk covers the library as of November 9. Fill-ins are still on until you load, so please check Monday morning for any new old values. A value that isn't on the sheet has no row.
>
> Files are in output/:
> - DocType_Taxonomy.xlsx
> - DocType_TermSet_Import.csv
>
> Anna

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 2,665 files land on a sensible type, only 31 need opening by hand, and both files follow the loading rules. The two wording slips would not misfile anything or stop Monday's load.
- **Nothing** (counts). I ran the old-to-new mapping against all 2,665 files: every one lands correctly or goes to a justified review list of 31. The load file follows Jack's rules. The two wording slips wouldn't misfile anything.
- **Nothing**. I ran the mapping against all 2,665 files: every one lands where it should and only 31 unreadable names need opening. The loading rules are met. The two known wording slips would not misfile anything.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Calculations definition, which staff will see as hover text, says results of any roof test go under Uplift and Pull Test. Only uplift and fastener pull tests do; flood or spray tests belong under Water Penetration Test, as the list itself says elsewhere. *(fact or figure)*
2. The crosswalk note for the old value Correspondence describes its 66 files as letters and transmittals. Ten of them are saved emails. All 66 still go to the right type, and the loading script ignores notes. *(fact or figure)*

The verdict: The list is ready to load: all 2,665 files get a sensible type, only 31 need opening by hand, and every loading rule is met. The only faults are one loosely worded definition about roof tests and one incomplete note.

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
| What it does best | Every one of 2,665 files lands on a sensible type, with only 31 unreadable names left for someone to open. | Every one of the 2,665 files lands on a sensible type or REVIEW, with only 31 unreadable names left for someone to open. | Every one of the 2,665 library files lands on a sensible type, with only 31 truly unreadable names left for someone to open. |
| What holds it back | The Calculations hover text wrongly sends all roof test results to Uplift and Pull Test, which could briefly mislead someone filing a flood test. | The Calculations hover text sends all roof test results to Uplift and Pull Test, which could briefly misdirect someone filing a flood test. | The Calculations hover text wrongly sends all roof test results to Uplift and Pull Test, which could mislead someone filing a flood test. |
| Why this grade | I ran the mapping against the full library: nothing was missed or misrouted, the loading rules I checked are met, and every failed document search now finds a type. Most professionals would leave several errors here. | I ran the mapping against the full library and it works. It follows the loader's rules, honours the leads' decisions and catches every failed document search. Only two harmless wording slips remain, where most professionals would leave real mapping errors. | I ran the mapping against the full library: no file was missed or visibly misfiled. The loader's rules are met, the leads' decisions followed and failed document searches now land. Most professionals would leave several mapping errors; here only two wording slips remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Running the mapping against the real file list placed all 2,665 files sensibly, only 31 needing a look. The import file follows the loading rules. The two wording slips would not misfile anything or stop Monday's load.
- **Nothing** (counts). Every file in the library lands on a sensible type, the loading rules are met, and the leads' decisions are followed. The two wording slips would not misfile anything in the load or realistically mislead staff.
- **Nothing**. Replaying the loading rules sent every file to a sensible type, with only 31 unclear names left for review. The import file matches the list, and the two wording slips would not misfile anything in the load.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Calculations definition says results of a test on the roof go under Uplift and Pull Test. That is too broad: flood and spray tests on a roof belong under Water Penetration Test. It should say uplift or pull test results. *(wording)*
2. The crosswalk note for the old value Correspondence describes its 66 files as letters and transmittals. Ten of them are saved emails. The files still go to the right type, and the loading script ignores notes. *(fact or figure)*

The verdict: The list and crosswalk are ready to load: all 2,665 files match a row, only 31 unreadable names need opening, and the loading rules are met. The only faults are one overly broad definition and one incomplete note.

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
| What it does best | Every one of the 2,665 files lands on a sensible type under the loader's exact rules, with only 31 truly unreadable names left for review. | Every one of the 2,665 library files lands on a sensible type under the script's rules, with only 31 unreadable names left for a person. | All 2,665 files land on a correct type or a justified REVIEW, and both files follow the loader's rules exactly. |
| What holds it back | A few definitions and notes are loosely worded, such as the Calculations definition sending all roof test results to Uplift and Pull Test. | The Calculations definition sends any roof test result to Uplift and Pull Test, which could mislead someone filing a flood or spray test. | A few notes and one definition are loosely worded, such as sending any roof test result to Uplift and Pull Test. |
| Why this grade | I replayed the load and every file matched correctly. The leads' decisions are followed, failed document searches now reach a type, and definitions are plain. Most professionals would leave some misrouted files or broken loader rules; this has only wording slips. | The list follows every department decision, and replaying the loading rules tagged all files correctly. Failed searches now find the right type. Most professionals would leave some mapping, synonym or rule errors; here only two harmless wording slips remain. | I ran the mapping against the real library and every file sorted properly, with only 31 unreadable names left for a person. It honours every department's decision and loads as is. Most professionals would leave some mis-sorted files. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the crosswalk over the 2,665-row export using Jack's rules (trimmed, case-insensitive, first hit wins): every file matched a row, 2,634 got a type and 31 went to REVIEW, as the message says.
- Classified files independently by the code or words in the file name and compared them with the assigned type: no wrong assignments found. Reviewed and unreviewed submittals, subconsultant invoices, and NDL and contractor warranties all separate correctly.
- Compared the file count in every crosswalk note with my simulated hits: all agree.
- Checked the 206 old values and 27 splits: confirmed. Every New Type matches a type name or REVIEW, and Set Status is filled only for Draft, Final and Superseded.
- Looked at the 31 REVIEW files: the names (scan0012.pdf, Doc1.docx, Final.pdf, Warranty.pdf and similar) do not show the type.
- Compared the CSV with the template and the Terms sheet: header, 12 columns, LCID, TRUE/FALSE flags and group rows are right. All 56 rows match Terms. The longest description is 231 characters and there are no barred characters or long names.
- Checked the synonyms: none sits on two types and none equals a type name.
- Checked the search report: 54 searches returned zero. 39 are document types and each lands on exactly one type. The 15 skipped are office items or misspelled names.
- Checked the leads' decisions against the list: 8 groups, 48 types, no Misc, Other or General, no 'inspection' in names or definitions, and every requested separation and merge is present.
- Checked the workbook for hidden rows, merged cells, stray spaces and layout (two page images viewed): no problems.

Inspector 2:

- Replayed Jack's script logic (case/space-insensitive Old Value, first hit top to bottom) on all 2,665 files: every file hits a row, 2,634 typed and 31 REVIEW, as claimed
- Read the file-name patterns under every assigned type: no file landed on the wrong type; the 31 REVIEW names really are uninformative
- Checked the file counts in the Notes column against the replay: all agree; REVIEW files are named as claimed, apart from the one under 2021
- Compared old values: 206 in the library and 206 on the sheet, none missing or extra; 27 split; every split ends in a catch-all row
- Checked Change Order (11 of 34 to amendment) and Submittal/Submittals (56 reviewed, 74 unreviewed): correct
- CSV: header matches template, 8 groups and 48 types, group FALSE / type TRUE, LCID 1033, names 40 characters or less with no barred characters, longest description 231 characters
- Terms sheet and CSV match row for row on group, type and definition
- Synonyms: no duplicates across types, none equal to a type name
- Zero-result searches: 54 in total; all 39 document-type queries land on one type, 15 skipped (12 office items, 3 misspellings)
- Checked the leads' decisions (submittals, warranties, invoices, amendments, SVN, AGR, DSR, no 'inspection' in names or definitions): all followed
- Set Status used only for Draft, Final and Superseded old values, with allowed words
- Viewed two of the 14 page images, one from each sheet: readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Crosswalk coverage: 2,665 files carry 205 distinct non-blank old values once case and outer spaces are ignored (292 as typed, counting blank), plus (blank) on 22 files = 206 values to cover. Every file should get a type or REVIEW when Jack's top-to-bottom rule is run.
   - The work **agrees**
2. About 48 types are supported by the notes and contents, in at most 8 groups and never over 50. Required separations: contractor submittal vs our review; our PSA amendment vs change order; client vs subconsultant invoice; manufacturer vs contractor warranty; drawing vs record drawing; expert report vs condition assessment; forensic site visit notes vs field observation report; PSA vs subconsultant agreement vs owner-contractor agreement. Required merges: infrared and nuclear into one moisture survey; letters, emails and transmittals into one; engagement letters into PSA; shop drawings, product data and samples into contractor submittal.
   - The work **agrees**
3. 27 old values hold more than one kind of file and must split by file name (the value 2021 is a single unreadable scan). Key splits: Change Order 34 = 23 change orders + 11 of our amendments (AMD, AddSvc, Amendment); Submittal 100 = 57 contractor + 43 Reviewed; Submittals 30 = 17 + 13; Invoice 70 = 61 client + 9 Subconsultant; Warranty 25 = 10 NDL + 12 contractor + 3 unclear; WTY 12 = 5 + 7; Contract 22 = 11 PSA + 5 owner-contractor + 4 subconsultant + 2 amendment; Site Visit 15 = 8 field observation + 7 forensic notes; Report 67 = 21 condition assessment, 14 field observation, 10 moisture, 6 expert, 5 lab, 4 uplift, 3 water, 1 core, 3 unclear.
   - The work **agrees**
4. Files that cannot be typed from old value plus file name: 31 (names such as scan0012.pdf, Doc1.docx, 20201102101544.pdf, Warranty.pdf, Final Report.pdf). A few either way is fine, since names like 'Report - send to Aaron.docx' or 'Files from counsel.zip' carry a hint. A much larger REVIEW pile means the file name rules were not worked through.
   - The work **agrees**
5. Status values: Draft (19 files), Final (12) and Superseded (7) are not document types. Their rows split by file name and set Status to the same word. Colvin Creek ISD, Harwell ISD, 2021, PDF, Scan, Forensics, CA Docs, Closeout and Bid Docs are also not types and split by file name.
   - The work **agrees**
6. Resulting file counts by type under that mapping include Field Observation Report 233, Client Invoice 166, Meeting Minutes 159, Correspondence 150, contractor Submittal 138, Submittal Review 120, Change Order 46, Contract Amendment 25, Contractor Warranty 29, Manufacturer Warranty 21, Moisture Survey 51, Expert Report 21, REVIEW 31; all sum to 2,665.
   - The work **agrees**
7. 39 zero-result searches are document words and each should be a synonym (or the name itself) on one type: Moisture Survey: thermal scan, thermography, moisture map; Core Sample Log: test cut, test cuts; Cost Estimate: opc, opinion of probable cost; Pay Application: g702, draw request; Submittal - Contractor: shops, cut sheet; Submittal Review: returned submittal; Meeting Minutes: meeting summary; Certificate of Insurance: acord; Certificate of Substantial Completion: g704; Change Order: g701; Specification: project manual; Record Drawing: as builts, asbuilts; Subconsultant Agreement: subcontract; Evidence Log: chain of custody; Roof Asset Plan: capital plan; Drone Roof Map: aerial; Punch List: walkthrough list; Water Test: hose test, spray test; Uplift and Pull Test: pullout test; Lien Waiver or Closeout Affidavit: lien release; Contractor Warranty: workmanship warranty; Manufacturer Warranty: manufacturer warranty; ASI: bulletin; Contract Amendment: additional services; RFI: request for information; Field Observation Report: inspection report, site inspection; Bid Tabulation: bid results; O and M Manual: maintenance manual; Construction Schedule: gantt; Expert Report: expert opinion. The other 15 zero-result searches are misspelled job names or office items (timesheet, w-9, wifi password) and are left out.
   - The work **agrees**
8. Load rules: CSV keeps the template's 12 columns, first row names the set Project Document Type, group rows FALSE, type rows TRUE, LCID 1033, names 40 characters or less with no ; " &lt; > | & or comma (so O&M Manual must be reworded), descriptions under 250 characters. No synonym appears on two types or equals any type name. Names and definitions match between the Terms sheet and the CSV.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16232-everyday](../../../../grader-tests/16232-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
