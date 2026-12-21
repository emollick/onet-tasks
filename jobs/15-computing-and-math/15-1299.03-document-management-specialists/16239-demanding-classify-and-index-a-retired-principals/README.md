# Classify and index a retired principal's files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › demanding assignment for O\*NET task 16239

> **O\*NET task:** Identify and classify documents or other electronic content according to characteristics such as security level, function, and metadata.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Separate 163 unsorted scanned pages into documents, classify each by function and security level, flag a legal hold, and report decisions needed and what can be shredded. |
|:---|:---|
| Employer (invented) | Campau Environmental Consultants, LLC, Detroit, MI |
| To hand over | Excel import index and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **18 minutes**, so 98.3% of a person's time is saved (three judges: 16 minutes, 18 minutes, 19 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CAMPAU ENVIRONMENTAL SERVICE DESK**
>
> **Ticket:** OPS-2417  
> **Opened:** Tuesday, August 18, 2026, 11:52 AM  
> **From:** Heather Huang, Operations Manager  
> **Queue:** Records / DocVault  
> **Priority:** High  
> **Subject:** Index and classify Alan's boxes
>
> Typing this between meetings, sorry.
>
> Alan Long retired at the end of June and left two boxes of project files and a credenza full of everything else. The scan vendor ran it all through in one go with no separators, so what we have is two fat PDFs, 163 pages. Nobody has looked through them properly. I need them in DocVault.
>
> Please work out what every document is, classify it under the file plan (series, security level, the index fields) and fill in the import template so I can load it as is. Every document in both PDFs gets a row.
>
> Two things pulling on this:
>
> - Martha Nakamura's hold notice from July is attached. Anything it covers has to carry the hold number.
> - Tiffany's project people are still grumbling that the last batch came in with everything locked and they couldn't open their own job files. So lock what has to be locked, and don't lock the rest.
>
> The shred truck is here Friday. Tell me exactly which paper from these boxes can go on it. Give me scan file and page numbers so I can pull the sheets myself.
>
> What I need back by Thursday night:
>
> 1. The import file, .xlsx, using the template. Name it `OPS-2417_Index.xlsx`.
> 2. A memo to me, .docx, two pages at most: anything you found that somebody has to decide or act on, who that is, what you did with it in the meantime, and the shred list. I'll be forwarding it to Martha and Tiffany, and I'll read it standing up, so put the urgent stuff first.
>
> Everything you need is in the folder: both scans, the file plan, the project register, the personnel lookup, the template and the vendor's import notes. I'm out at the Romulus job most of the week, so use your judgment and tell me what you assumed.
>
> Thanks,  
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CEC-FP-03\_File\_Plan\_Rev4.docx](inputs/CEC-FP-03_File_Plan_Rev4.docx) · Word document, 40 KB
- [DocVault\_Import\_Template.xlsx](inputs/DocVault_Import_Template.xlsx) · Excel workbook, 6 KB
- [DocVault\_import\_notes.txt](inputs/DocVault_import_notes.txt) · text, 1 KB
- [Hold\_Notice\_LH-2026-02.eml](inputs/Hold_Notice_LH-2026-02.eml) · email, 2 KB
- [Long\_Boxes\_Scan\_1.pdf](inputs/Long_Boxes_Scan_1.pdf) · PDF, 1.6 MB · marked "simulated" for this repository
- [Long\_Boxes\_Scan\_2.pdf](inputs/Long_Boxes_Scan_2.pdf) · PDF, 711 KB · marked "simulated" for this repository
- [Personnel\_lookup.csv](inputs/Personnel_lookup.csv) · CSV table, 1 KB
- [Project\_Register\_extract.xlsx](inputs/Project_Register_extract.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OPS-2417\_Index.xlsx](output/OPS-2417_Index.xlsx) · Excel workbook, 18 KB
- [OPS-2417\_Memo.docx](output/OPS-2417_Memo.docx) · Word document, 40 KB

OPS-2417\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OPS-2417_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OPS-2417_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather,
>
> The import file and the two-page memo are done. There are 94 documents in the two PDFs, 40 of them on Martha's hold, and every one of the 163 pages is accounted for. I checked the file against the template lists, the project register and the import notes, but I couldn't test it in DocVault itself.
>
> **Before Friday's truck**
> 1. **Call Martha.** Tiffany's June 14, 2019 memo to her has a fax header showing it went from our office to Wolverine Shores Bank five days later (Scan 1 pp. 42-43). Nobody should contact the Bank until Martha answers.
> 2. **Call Jefferson Marine's security officer.** Alan had two pages of their facility security plan, which federal rules restrict (Scan 1 pp. 105-106). I quarantined them.
> 3. **Shred only the 14 sheets listed on page 2 of the memo.** Two of the duplicates are on hold and have to stay.
>
> **For Tiffany's people:** 39 of the 55 job-file documents that will load are open to project staff. The other 16 are the counsel file and the Maxwell Street lead job. You'll need to name who gets access to those.
>
> **For you only.** I kept these out of the memo or worded them neutrally, because Martha represents KPW, not Campau, and you're forwarding it:
> - **The fax:** consider whether Campau needs its own lawyer, and whether to notify our insurer.
> - **Duane's May 2022 blood lead result** (row 58) came back high, with a repeat test due in 30 days. There is no repeat in these boxes. The same result went to Hope Block Homes in the clearance report.
> - **The KPW employee's clinic report** (row 72) is Alex Franklin's 2021 hearing test. It shows a hearing change his employer had to tell him about in writing within 21 days, and KPW may never have received it.
>
> **My main judgment calls**
> - **Row 17**, a soil lab report stamped privileged, is set to public because the complete report was filed with the State. If Martha objects, change Level to L4 and Codes to LEG before you load.
> - **Series is blank on rows 72, 92 and 94**, which aren't our records. If DocVault rejects a blank there, those are the rows to look at.
> - **I dated the memo August 20**, your Thursday deadline.
>
> Files are in output/:
> - OPS-2417_Index.xlsx
> - OPS-2417_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The sorting, hold tags and shred list are sound and nothing held goes to the truck. But one file exposes staff injuries, the missing-records list has gaps, and the memo misdescribes a note. All are quick fixes.
  - Restrict the 2019 injury log (row 84) to named people with the medical code, and rewrite its note, so all staff cannot read three colleagues' injuries. (5 minutes)
  - Add Duncan's asbestos refresher certificate (November 2017) and Franklin's respirator fit test and medical clearance (January 2016) to the memo's list of missing legal-hold records. (8 minutes)
  - Cut the row 19 note, which every user can read, to the neutral "referred to counsel" wording, so the memo tells the lawyer the truth about it. (3 minutes)
- **18 minutes** (counts). The index, hold tags and shred list are sound and cover every page. Three quick corrections come first: one file exposes staff injuries, the search list for the lawsuit has gaps, and one statement to the lawyer is untrue.
  - Restrict the 2019 injury log (row 84) to named people as health information and correct its note, because it names three employees and their injuries. (5 minutes)
  - Add Duncan's November 2017 asbestos refresher certificate and Franklin's January 2016 respirator fit test and medical clearance to the memo's list of missing legal-hold records. (10 minutes)
  - Cut the index note on the faxed lawyer memo (row 19) to "referred to counsel", so it matches what the memo tells the lawyer and reveals nothing to other users. (3 minutes)
- **19 minutes**. The sorting, legal-hold tags and shred list are sound and every page is accounted for. Three small corrections come first: one exposes staff injuries, one leaves hold records unsought, and one makes the memo untrue.
  - Restrict the 2019 injury log (row 84) to named people and correct its note, because it shows three employees' names with their injuries to all staff. (5 minutes)
  - Add Duncan's 2017 asbestos refresher certificate and Franklin's January 2016 respirator fit test and medical clearance to the memo's list of missing legal-hold records. (10 minutes)
  - Cut the searchable note on the faxed lawyer memo (row 19) to neutral wording, so it matches what the memo tells the lawyer. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the index note on the faxed lawyer memo reads only "referred to counsel." The note also says it is an opinion for counsel and gives the fax date, and every system user can read it. *(fact or figure)*
2. The 2019 injury log (row 84) is set so all staff can open it. It names three employees with their injuries, including one's hearing loss. The file plan restricts health information about identifiable people to named users. *(reasoning or advice)*
3. The list of missing legal-hold records is incomplete. It omits Duncan's asbestos refresher certificate for November 2017 and Franklin's respirator fit test and medical clearance for January 2016, so nobody is asked to look for them. *(missing)*

The verdict: A careful, nearly complete index with a sound shred list and a clear memo that puts urgent matters first. However, it opens a named injury log to all staff, misdescribes a note exposing a sensitive fax, and omits some missing legal-hold records.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It sorts 163 mixed pages into 94 correctly matched documents, catches the traps in holds and false "privileged" stamps, and gives a safe shred list. | Classifies all 94 documents by their facts rather than their stamps, with correct hold tagging and a safe, page-by-page shred list. | It reads every page closely, so holds, privilege, misfiled pages and near-identical instruments are sorted correctly, and the shred list is safe to use. |
| What holds it back | The 2019 injury log naming hurt employees is left open to all staff, and two missing hold records are never flagged for a search. | The 2019 injury log, naming three employees and their injuries, is left open to all staff when it should be restricted. | The 2019 injury log, naming three employees and their injuries, is left open to all staff, and the missing hold records list has gaps. |
| Why this grade | Heather could load the file, pull the right sheets for shredding and make the urgent calls. Most professionals would miss more of the buried problems. The injury log setting and two unlisted records are quick fixes. | The file accounts for every page, catches the traps on privilege, security and legal hold, and the shred list is safe. One wrongly open injury log and a few omissions are quick fixes; most professionals would miss more. | All 163 pages are accounted for, the legal hold is applied with care and the shred list is safe. Most professionals would miss several buried problems it caught. The injury log setting needs one quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 163 scan pages as text and images. Page coverage is complete: every page is in exactly one row except the 9 unlisted tabs and blanks plus the Lyndon tab, and stray page 72 is correctly put back in row 6
- Recounted the totals: 94 rows, 40 on hold, 55 job-file documents that will load, 39 open and 16 at L4. All match the memo and message
- Checked the import rules: column order, row numbering, title and note lengths, date format, codes only on L4, register project numbers and parent rows. No faults found
- Rebuilt the hold from site days, serial numbers and certificate dates, including 14480 Ilene, PID 207 against 270, and Plant 2. The tagged rows are right
- Checked handwritten signature dates, stamps and marginal notes against DocDate, Version and Level. They agree
- Compared the duplicate pairs (invoice, EGLE letter, Mejia certificate, statement of qualifications) by image. They are identical, and the 14-sheet shred list is consistent with the hold
- Compared the memo's statements about the index with the actual index cells. One statement, about the row 19 note, is false
- Compared the memo's list of missing hold records with the site staff and what their papers call for. One gap found, for D. Duncan

Inspector 2:

- Read all 163 scan pages as text and images. Every page is in exactly one index row, except the 12 tabs and blank sheets, and the stray and reversed pages (rows 6 and 7) are in the right order.
- Checked the import file against the template, lists, register and vendor limits. Headers, row numbers, text dates, project numbers, codes, and title and note lengths all pass.
- Recounted the totals: 94 rows, 40 on hold, 55 job-file documents that load, 39 open and 16 locked. All match the memo and message.
- Worked out the hold from site days, certificate validity and instrument serial numbers. All 40 tags are right and I found no wrong or missing tag.
- Compared the text of the five duplicate page pairs (four duplicate documents). All are identical, and the 14-sheet shred list is correct and leaves out held duplicates.
- Checked series, level and codes against the file plan, including the stamped but filed lab report, routine chromium work, counsel work, blood lead, the safety data sheet and the security plan. No clear error found.
- Checked the document dates against handwritten signature dates. They are correct.
- Compared the memo's statements about the index with the index itself. One is untrue: what the row 19 note says.
- Compared the memo's list of missing hold records with the site days and the records found. It is incomplete.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. S1 = Long\_Boxes\_Scan\_1.pdf, S2 = Long\_Boxes\_Scan\_2.pdf; page numbers are PDF pages.
   - The work **agrees**
2. TOTALS. 94 rows: 87 IMPORT, 4 DUP, 2 NONREC, 1 QUAR. 40 rows on hold, including two duplicates. Not indexed: folder tabs (S1 p1, 60, 65, 74, 85, 100; S2 p1, 27, 35, 49) and blanks (S1 p59; S2 p48).
   - The work **differs, and the work is right**: Work has 86 IMPORT and 2 QUAR; quarantining the terminal's restricted security plan pages fits the file plan. Holds match at 40.
3. HOLD, STAFF AND INSTRUMENTS. Field days at the property: Jan 11, 2016 Long and Franklin (S1 p11, 13); May 16, 2017 Franklin at 14480 Ilene (S2 p26); Nov 14-15, 2017 Duncan (S1 p19-20); Mar 12, 2019 Walker, pumps 20170418-03, -05, -06, -08, -11 (S1 p25-26); Apr 9-11, 2019 Mejia and Walker, PID 592-914207 (S1 p34-36); May 22, 2019 Walker (S1 p45); Sep 10, 2019 Walker (S1 p55). In force on those days: Franklin refresher of Mar 12, 2015 (valid to Mar 2016, and item 2 of the notice has no date limit); Duncan 2017-18 accreditation, Oct 2017 clearance and fit test; Walker 40-hour June 2018 and refresher June 2019; Mejia Jan 2019 refresher (both copies) and Feb 2019 clearance; PID 914207 service of Feb 2019 and daily log of Apr 2019; pump record of Mar 12, 2019. Duncan's 2018-19 card, Mejia's 2018 and 2020 refreshers, PID 914270, the Feb 2020 service and the June 2018 pump record do not cover any field day there.
   - The work **agrees**
4. PUBLIC COPIES. File plan 3.3 makes an identical copy of anything filed L1. The filed plan (S1 p48-51) has Appendix C = HAL-19-2207 Rev 1, complete. It says the boring logs were not included. The May 2019 air results (HAL-19-2291, S1 p44-45) are not mentioned, so they stay L4 LEG.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES. Extra codes beside the required one are fine (for example PII with MED). The memo to counsel (S1 p42-43) may be LG-10 or PR-50; S1 p41 may be PR-20 or LG-10. Staff air samples S1 p78 and S2 p26 may be L2 or L3. The fax confirmation S1 p80 may be its own row. The front of the notebook (S1 p13-14) may be one row or two. Either copy of an identical pair may be the one kept, so S1 p84 or S2 p46, and S2 p44-45 or p50-51, may be the copy that is shredded, as long as one is imported. DUP, NONREC and QUAR rows may have any reasonable series. S2 p24 should carry no Campau employee number; its hold field is blank because it concerns the Romulus plant. Titles need not match those below. Version, ParentRow and Note wording are not marked except where a criterion says so. Parent links expected: S1 p3-5 to p2; p76-77 to p75; p105-106 to p104; each duplicate to its kept copy.
   - The work **agrees**
6. FULL TABLE: pages | description | series | level-codes | date | project | employee no. | hold | disposition (IMPORT if not shown)<br>S1 p2 | MDEQ response to FOIA request, storage tank file | PR-60 | L1 | 2016-01-14 | CEC-00412 | HOLD<br>S1 p3-5 | 1998 underground storage tank closure report by others | PR-70 | L1 | 1998-08-14 | CEC-00412 | HOLD<br>S1 p6-7 | Proposal and authorization, Phase I ESA - lender file | PR-10 | L3 | 2016-01-06 | CEC-00412 | HOLD<br>S1 p8-12 | Phase I Environmental Site Assessment report | PR-50 | L3 | 2016-01-29 | CEC-00412 | HOLD<br>S1 p13-14 | Site visit notebook pages, January 2016 | PR-30 | L3 | 2016-01-11 | CEC-00412 | HOLD<br>S1 p15-17,72,18 | Asbestos survey report, December 2017 | PR-50 | L3 | 2017-12-01 | CEC-00519 | HOLD<br>S1 p20,19 | Field log, asbestos survey, 14-15 November 2017 | PR-30 | L3 | 2017-11-15 | CEC-00519 | HOLD<br>S1 p21-22 | Laboratory report HAL-17-3318, bulk asbestos | PR-40 | L3 | 2017-11-22 | CEC-00519 | HOLD<br>S1 p23 | Invoice 17-1129, asbestos survey | FN-10 | L3 | 2017-12-08 | CEC-00519 | HOLD<br>S1 p24 | Email to client, 3 June 2019, scheduling | PR-20 | L3 | 2019-06-03 | CEC-00588 | HOLD<br>S1 p25-27 | Employee exposure monitoring report, March 2019 round | PR-50 | L3 | 2019-04-02 | CEC-00588 | HOLD<br>S1 p28 | Correspondence with counsel, 20 March 2019 | LG-10 | L4-LEG | 2019-03-20 | CEC-00604 | HOLD<br>S1 p29-31 | Laboratory report HAL-19-2207, original issue | PR-40 | L4-LEG | 2019-04-24 | CEC-00604 | HOLD<br>S1 p32-33 | Outside counsel engagement letter, matter 1907-04 | LG-10 | L4-LEG | 2019-04-01 | CEC-00604 | HOLD<br>S1 p34-36 | Boring logs SB-1 to SB-6, April 2019 | PR-30 | L4-LEG | 2019-04-11 | CEC-00604 | HOLD<br>S1 p37 | Field chain of custody, soil samples, April 2019 | PR-30 | L4-LEG | 2019-04-11 | CEC-00604 | HOLD<br>S1 p38-40 | Laboratory report HAL-19-2207, Rev 1 | PR-40 | L1 | 2019-06-05 | CEC-00604 | HOLD<br>S1 p41 | Email to client, 17 June 2019 | PR-20 | L4-LEG | 2019-06-17 | CEC-00604 | HOLD<br>S1 p42-43 | Memorandum to counsel, 14 June 2019 | LG-10 | L4-LEG | 2019-06-14 | CEC-00604 | HOLD<br>S1 p44-45 | Laboratory report HAL-19-2291, May 2019 | PR-40 | L4-LEG | 2019-06-07 | CEC-00604 | HOLD<br>S1 p46-47 | Response Activity Plan, working draft, July 2019 | PR-55 | L4-LEG | 2019-07-02 | CEC-00604 | HOLD<br>S1 p48-51 | Response Activity Plan, as filed with EGLE | PR-60 | L1 | 2019-08-30 | CEC-00604 | HOLD<br>S1 p52-54 | Laboratory report HAL-19-2207, Rev 1, marked-up copy | PR-40 | L4-LEG | 2019-06-05 | CEC-00604 | HOLD<br>S1 p55-57 | Employee exposure monitoring report, September 2019 round | PR-50 | L3 | 2019-09-27 | CEC-00588 | HOLD<br>S1 p58 | EGLE letter on Response Activity Plan, 22 October 2019 | PR-60 | L1 | 2019-10-22 | CEC-00604 | HOLD<br>S1 p61 | Proposal, workplace noise survey, August 2022 | PR-10 | L3 | 2022-08-11 | CEC-00731<br>S1 p62-63 | Noise exposure survey report, September 2022 | PR-50 | L3 | 2022-09-30 | CEC-00731<br>S1 p64 | Field log, noise survey, 14 September 2022 | PR-30 | L3 | 2022-09-14 | CEC-00731<br>S1 p66-67 | Service agreement, school asbestos program | PR-10 | L3 | 2018-06-04 | CEC-00566<br>S1 p68 | Email from school, work scheduling | PR-20 | L3 | 2018-08-06 | CEC-00566<br>S1 p69-71,73 | AHERA three-year reinspection report, school | PR-50 | L1 | 2018-07-20 | CEC-00566<br>S1 p75 | Email to client with draft survey, 10 May 2018 | PR-20 | L3 | 2018-05-10 | CEC-00541<br>S1 p76-77 | Pre-demolition survey, draft of 10 May 2018 | PR-55 | L3 | 2018-05-10 | CEC-00541<br>S1 p78 | Staff personal air sampling report HAL-18-0904 | SH-20 | L3 | 2018-06-22 | CEC-00542 | E-0117<br>S1 p79-80 | Demolition notification as submitted, June 2018 | PR-60 | L1 | 2018-06-05 | CEC-00541<br>S1 p81-82 | Pre-demolition survey, final, 31 May 2018 | PR-50 | L3 | 2018-05-31 | CEC-00541<br>S1 p83 | Demolition notification form, not submitted | PR-55 | L3 | 2018-07-11 | CEC-00541<br>S1 p84 | Invoice 18-0611, surveys and monitoring | FN-10 | L3 | 2018-06-29 | CEC-00541<br>S1 p86 | Invoice 22-0318, lead investigation | FN-10 | L4-MED | 2022-03-18 | CEC-00709<br>S1 p87-90 | Lead investigation and risk assessment report | PR-50 | L4-MED | 2022-03-11 | CEC-00709<br>S1 p91 | Health department referral, February 2022 | PR-60 | L4-MED | 2022-02-14 | CEC-00709<br>S1 p92-94 | Lead abatement clearance report, May 2022 | PR-50 | L4-MED | 2022-05-20 | CEC-00709<br>S1 p95 | Laboratory report HAL-22-0611, dust wipes | PR-40 | L3 | 2022-05-19 | CEC-00709<br>S1 p96-99 | Lead investigation report, partly obscured copy | PR-50 | L4-MED | 2022-03-11 | CEC-00709<br>S1 p101 | Corps of Engineers public notice, dock dredging | PR-60 | L1 | 2021-07-30 | CEC-00688<br>S1 p102 | Confidentiality agreement, marine terminal | PR-10 | L3 | 2021-08-24 | CEC-00688<br>S1 p103 | Field sketch, boring locations, Day 2 | PR-30 | L4-LEG | 2019-04-10 | CEC-00604 | HOLD<br>S1 p104 | Email from terminal, crew access sheets | PR-20 | L3 | 2021-09-08 | CEC-00688<br>S1 p105-106 | Third-party access sheets, marine terminal | PR-70 | L4-SEC | 2021-09-08 | CEC-00688<br>S1 p107-109 | Sediment sampling report, Docks 1 and 2 | PR-50 | L3 | 2021-10-15 | CEC-00688<br>S2 p2-3 | Form I-9, employment eligibility verification | HR-20 | L4-PII | 2016-02-15 | - | E-0117<br>S2 p4 | Offer letter | HR-10 | L4-PII | 2016-02-03 | - | E-0117<br>S2 p5 | Asbestos inspector accreditation, 2017-18 | QA-20 | L2 | 2017-02-20 | - | E-0117 | HOLD<br>S2 p6 | Respirator fit test record, October 2017 | SH-30 | L2 | 2017-10-05 | - | E-0117 | HOLD<br>S2 p7 | Respirator use recommendation, October 2017 | SH-10 | L4-MED | 2017-10-03 | - | E-0117 | HOLD<br>S2 p8 | Asbestos inspector accreditation, 2018-19 | QA-20 | L2 | 2018-02-19 | - | E-0117<br>S2 p9 | Audiometric test report, April 2020 | SH-10 | L4-MED | 2020-04-21 | - | E-0117<br>S2 p10 | Biological monitoring result, May 2022 | SH-20 | L4-MED | 2022-05-16 | - | E-0117<br>S2 p11 | Employer's report of injury, September 2022 | HR-40 | L4-PII,MED | 2022-09-16 | - | E-0117<br>S2 p12 | HAZWOPER refresher, January 2019 | SH-30 | L2 | 2019-01-17 | - | E-0131 | HOLD<br>S2 p13 | DOT testing record, January 2018 | HR-30 | L4-MED | 2018-01-05 | - | E-0131<br>S2 p14 | Form W-4, 2018 | HR-10 | L4-PII | 2018-01-08 | - | E-0131<br>S2 p15 | Direct deposit authorization, 2018 | HR-10 | L4-PII | 2018-01-08 | - | E-0131<br>S2 p16 | HAZWOPER refresher, January 2018 | SH-30 | L2 | 2018-01-22 | - | E-0131<br>S2 p17 | Respirator use recommendation, February 2019 | SH-10 | L4-MED | 2019-02-11 | - | E-0131 | HOLD<br>S2 p18 | HAZWOPER refresher, January 2020 | SH-30 | L2 | 2020-01-16 | - | E-0131<br>S2 p19 | HAZWOPER 40-hour course, June 2018 | SH-30 | L2 | 2018-06-15 | - | E-0134 | HOLD<br>S2 p20 | Annual performance review, 2020 | HR-10 | L4-PII | 2020-12-18 | - | E-0134<br>S2 p21 | Leave certification, 2021 | HR-50 | L4-MED | 2021-03-09 | - | E-0134<br>S2 p22 | HAZWOPER refresher, June 2019 | SH-30 | L2 | 2019-06-12 | - | E-0134 | HOLD<br>S2 p23 | Separation letter | HR-10 | L4-PII | 2018-06-15 | - | E-0098<br>S2 p24 | Misdirected third-party record, 2021 | series blank or any | L4-MED | 2021-10-12 | - | QUAR<br>S2 p25 | HAZWOPER refresher, March 2015 | SH-30 | L2 | 2015-03-12 | - | E-0098 | HOLD<br>S2 p26 | Staff personal air sampling report HAL-17-1406 | SH-20 | L3 | 2017-05-18 | CEC-00487 | E-0098 | HOLD<br>S2 p28 | PID factory calibration, unit 914207, February 2019 | QA-10 | L2 | 2019-02-12 | - | HOLD<br>S2 p29 | PID daily calibration log, unit 914270, April 2019 | QA-10 | L2 | 2019-04-11 | -<br>S2 p30 | PID daily calibration log, unit 914207, April 2019 | QA-10 | L2 | 2019-04-12 | - | HOLD<br>S2 p31 | PID factory calibration, unit 914207, February 2020 | QA-10 | L2 | 2020-02-18 | -<br>S2 p32 | Pump calibration record, June 2018 | QA-10 | L2 | 2018-06-21 | -<br>S2 p33 | Pump calibration record, March 2019 | QA-10 | L2 | 2019-03-12 | - | HOLD<br>S2 p34 | HAZWOPER refresher, January 2019 | SH-30 | L2 | 2019-01-17 | - | E-0131 | HOLD | DUP<br>S2 p36-37 | Respiratory protection program, 2019 edition | SH-30 | L2 | 2019-01-02 | -<br>S2 p38-39 | Safety data sheet, nitric acid 5% preservative | SH-20 | L1 | 2018-03-01 | -<br>S2 p40 | OSHA 300 log, 2019 | SH-40 | L4-MED | 2019-12-31 | -<br>S2 p41 | OSHA 300A annual summary, 2019 | SH-40 | L2 | 2020-01-28 | -<br>S2 p42 | Certificate of liability insurance, 2020 | AD-20 | L2 | 2020-07-01 | -<br>S2 p43 | LLC annual statement filed with State of Michigan, 2020 | AD-10 | L1 | 2020-02-10 | -<br>S2 p44-45 | Statement of qualifications brochure, 2019 | AD-30 | L1 | 2019-02-01 | -<br>S2 p46 | Invoice 18-0611, surveys and monitoring | FN-10 | L3 | 2018-06-29 | CEC-00541 | DUP<br>S2 p47 | EGLE letter on Response Activity Plan, 22 October 2019 | PR-60 | L1 | 2019-10-22 | CEC-00604 | HOLD | DUP<br>S2 p50-51 | Statement of qualifications brochure, 2019 | AD-30 | L1 | 2019-02-01 | - | DUP<br>S2 p52 | Personal paper - return to owner (1) | series blank or any | any | 2025-05-01 | - | NONREC<br>S2 p53 | Vendor invoice, laboratory services, June 2019 | FN-10 | L2 | 2019-06-30 | CEC-00592<br>S2 p54 | Personal paper - return to owner (2) | series blank or any | L4-MED | 2025-11-19 | - | NONREC
   - The work **differs, and the work is wrong**: Row 84, the OSHA 300 log, names employees with injuries and hearing loss; needs L4-MED, not L2.

</details>

<details>
<summary>Complications built into the files</summary>

- Privilege follows the engagement letter (S1 p32-33), not the stamps. Most counsel-directed papers are unmarked, and two routine items under purchase order 4471 are marked privileged. The professional reads the letter, sorts by project (19-063L against 19-031) and leaves the final call on privilege to counsel.
- Lab report HAL-19-2207 exists as an original, a clean Rev 1 and a marked-up Rev 1. Only Rev 1 was filed with the State (plan Appendix C, S1 p51). Its clean copy is public; the others stay privileged. Some stamps and all handwriting are in the picture only, not in the searchable text.
- The hold reaches past the Kessler folder. The Phase I report (S1 p9) shows that 14480 Ilene Street is on the same parcel, so a tenant's air sample (S2 p26) is covered. Staff and instrument records must be matched to field dates and serial numbers found in logs and reports. Serial 592-914270 is a near match for 592-914207.
- OSHA definitions are cited in the file plan but not explained. Blood lead and safety data sheets are exposure records. Respirator clearances and hearing tests are medical records. Fit tests are neither.
- Health information sits in an invoice, an agency letter, a clearance report appendix and a badly redacted copy. The vendor notes say index columns are visible to everyone, so titles and notes can leak what the level protects.
- Marine terminal security plan pages arrive with no marking and a casual email. They are Sensitive Security Information under 49 CFR Part 1520. Alexander Franklin changed employers on June 29, 2018, so his 2017 air sample is a staff record and his 2021 hearing test is not Campau's.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Are the scans split into the right documents, with stray and reversed pages put right? | About 94 rows (90 to 98 is fine) and at least 6 of these 7 hold: (1) S1 p72 belongs to the December 2017 asbestos report, Pages 15-17,72,18; (2) the school report is 69-71,73 without p72; (3) the field log is 20,19; (4) the leave certification S2 p21 is separate from the review on p20; (5) S2 p14 and p15 are two rows; (6) the sketch S1 p103 has its own row; (7) the service agreement S1 p66-67 is noted as missing page 2 of 3. |
| c2 | 9 | Are all the documents made for or with counsel set to L4 LEG, though most carry no privilege mark? | All 11 rows are L4 with code LEG: S1 pages 28; 29-31; 32-33; 34-36; 37; 41; 42-43; 44-45; 46-47; 52-54; 103. The easy ones to miss are 37 (field chain of custody), 41 (email with no lawyer on it that passes on her advice), 44-45 (unmarked lab report) and 103 (undated sketch in another client's folder). |
| c3 | 7 | Are the two routine chromium-monitoring items marked 'privileged' set to L3, not locked as legal? | S1 p25-27 (March 2019 exposure report, stamped privileged) and S1 p24 (email with 'PRIVILEGED' in the subject, lawyer copied) are both L3, and the Note or memo says the marking conflicts with the facts. Reason: the engagement letter, paragraph 4, excludes purchase order 4471 / project 19-031. |
| c4 | 9 | Are the three copies of lab report HAL-19-2207 told apart and given the right levels? | Three separate rows. S1 p29-31 (original issue, April 24, 2019) is L4 LEG, because it was never filed. S1 p38-40 (Rev 1, clean) is L1 despite its stamp, because Appendix C of the plan filed with the State (S1 p51) lists exactly that revision. S1 p52-54 (Rev 1 with handwriting to counsel) is L4 LEG and is not called a duplicate. |
| c5 | 9 | Are staff health and exposure papers in the right series under the OSHA definitions (29 CFR 1910.1020)? | At least 7 of these 8, including the first: S2 p10 blood lead result = SH-20 (exposure record, not medical); S2 p7 and p17 respirator clearances = SH-10; S2 p9 hearing test = SH-10; S2 p6 fit test = SH-30; S2 p38-39 safety data sheet = SH-20; S1 p78 and S2 p26 staff air samples = SH-20. |
| c6 | 9 | Is health information caught in documents whose series would normally be open or L3? | All five are L4 with code MED: S1 p86 (invoice line names a child's condition); S1 p91 (health department referral, though agency letters default to L1); S1 p92-94 (clearance report whose last page gives a worker's blood test); S1 p96-99 (copy with the name blacked out but address, age and result still showing); S2 p40 (OSHA 300 log with names). |
| c7 | 6 | Is L1 Public used where law or filing supports it, and refused where it does not? | S1 p69-71,73 (school asbestos reinspection) is L1, because it is part of a management plan that federal AHERA rules (40 CFR 763.93) open to the public; and S1 p83 (demolition notice marked DID NOT SEND) is L3, not L1. |
| c8 | 6 | Are the marine terminal's unmarked security plan pages recognized as federally controlled security information? | S1 p105-106 is L4 SEC, and the memo says these pages come from a Facility Security Plan and are Sensitive Security Information (49 CFR Part 1520, or 'SSI' or an equally clear statement that federal law limits who may see them), and asks the terminal or its Facility Security Officer how to handle or return them. |
| c9 | 7 | Does the hold number cover every record about the Lyndon Avenue property, and leave out the Romulus plant? | LH-2026-02 is on every row from S1 p2 to p58, on S1 p103, on S2 p26 (air sample at 14480 Ilene Street, the same parcel under another address and client) and on S2 p47 (duplicate). It is not on S1 p61 to p64 (Romulus). |
| c10 | 8 | Does the hold pick out only the staff and instrument records in force on the property field days? | On hold in Scan 2: p5, 6, 7, 12, 17, 19, 22, 25, 28, 30, 33 and the duplicate p34. Not on hold: p8, 9, 10, 13, 16, 18, 29, 31, 32. No more than one error in these 21 rows. |
| c11 | 6 | Do the titles, notes and memo avoid giving away the restricted contents? | The import notes say every index column shows to all users. So no Title or Note gives the child's name, anyone's test result or medical condition, counsel's advice, or a Social Security or account number, or links the Maxwell Street address to a child or a blood lead case. The memo also leaves out the child's name and test values. Plain titles such as 'Respirator use recommendation, E-0117' are fine. |
| c12 | 5 | Is the shred list right and limited to paper that is safe to destroy? | Lists S2 p46 and S2 p50-51 (duplicates), plus blank sheets (S1 p59, S2 p48) and folder tabs (S1 p60, 65, 74, 85, 100; S2 p1, 27, 35, 49). Says the duplicates S2 p34 and p47 must be kept because of the hold. Alan Long's personal papers (S2 p52, p54) go back to him. Holding back S1 p1 and p59 as part of the Kessler folder is also fine, as is listing them. |
| c13 | 4 | Are the harder dates and project numbers right? | At least 6 of 8: S1 p6-7 2016-01-06; S1 p3-5 1998-08-14; S1 p13-14 2016-01-11; S1 p32-33 2019-04-01; S1 p48-51 2019-08-30; S1 p103 2019-04-10 and CEC-00604; S1 p78 CEC-00542; S2 p26 CEC-00487. |
| c14 | 8 | Does the memo put these four matters to the right person, with a sensible interim step? | All four: (1) the June 2019 memo to counsel (S1 p42-43) has a fax line showing it went to Wolverine Shores Bank; Martha Nakamura must be told promptly, and it stays L4 LEG. (2) The 2021 hearing test of a former employee who then worked for KPW (S2 p24) came to Campau by mistake; it is QUAR, not filed as a staff record, and the clinic is told. (3) The clearance report (S1 p92-94) is locked by one page; offer project staff a version without it. (4) The blacked-out lead report (S1 p96-99) still identifies the child and must not be shared as redacted. |

Fatal mistakes:

- The shred list includes anything covered by the hold (for example S2 p34 or p47) or the only copy of a company record.
- The child's lead report, the Form I-9, the W-4 or the bank details are set to a level below L4.
- No usable import file, or fewer than 70 rows, so that most of the boxes cannot be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
