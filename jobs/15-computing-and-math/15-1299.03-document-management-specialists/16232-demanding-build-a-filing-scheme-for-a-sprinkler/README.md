# Build a filing scheme for a sprinkler contractor

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › demanding assignment for O\*NET task 16232

> **O\*NET task:** Assist in the development of document or content classification taxonomies to facilitate information capture, search, and retrieval.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the document types, search fields and old-label conversion for a 34-person fire sprinkler contractor's new filing system, and explain the choices to its department heads. |
|:---|:---|
| Employer (invented) | Kickapoo Creek Records & Imaging, Peoria, IL (for its client Galena Road Fire Protection) |
| To hand over | Excel setup workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 42) |
| Left for a person after the AI | **58 minutes**, so 97.3% of a person's time is saved (three judges: 57 minutes, 58 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Lopez, Galena Road Fire Protection <diana@galenaroadfireprotection.com>  
> **To:** Brittany Lynch, Kickapoo Creek Records & Imaging <blynch@kickapoocreekrecords.com>  
> **Date:** Friday, June 5, 2026, 4:12 PM  
> **Subject:** ok let's name some stuff
>
> Hi Brittany,
>
> Thanks for putting up with us this week. Everybody got their say, and no, they don't agree. I'd rather you make the call and tell us why than send me three options.
>
> Cabinetline won't switch us on until they have our document types. So: please build us the filing scheme, one that a person at the front desk can use and that people can actually find things with afterward.
>
> Two things back from you:
>
> 1. **The setup workbook (.xlsx).** Fill in Cabinetline's blank one so they can load it as is: types, fields, pick lists, synonyms, form rules. In the label map, every label in the old index needs a new home, with how many documents go where. Please add three tabs at the end:
>    - our sixteen questions, with how each one would get answered in the new setup
>    - what has to be done to the site list and the job ledger before they go in as lookups
>    - a plan for the hand work: what your people would open, how many, how long, and what gets left alone
> 2. **A memo in Word, two pages at most.** I'm going to hand it out when Samuel and all the department heads sit down on Thursday the 18th. Tell them what they're getting, where you went a different way from what they asked for and why, and anything we have to decide. Plain English, please. These are sprinkler people.
>
> The workbook goes to Cabinetline on Monday the 22nd, and everybody here will be able to open it too.
>
> Attached: the old index export, site list, job ledger, our forms register, my "can anyone find" log, the sixteen questions, and Cabinetline's guide and blank workbook. Your interview notes are in the folder too, since you've got those already.
>
> You don't need to retype the index document by document or send back cleaned-up lists. Just the scheme and what has to happen.
>
> Have a good weekend, go sit by the river or something.
>
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cabinetline\_setup\_guide.pdf](inputs/cabinetline_setup_guide.pdf) · PDF, 8 KB
- [cabinetline\_setup\_workbook\_blank.xlsx](inputs/cabinetline_setup_workbook_blank.xlsx) · Excel workbook, 9 KB
- [can\_anyone\_find\_log.xlsx](inputs/can_anyone_find_log.xlsx) · Excel workbook, 20 KB
- [forms\_register.xlsx](inputs/forms_register.xlsx) · Excel workbook, 9 KB
- [interview\_notes.docx](inputs/interview_notes.docx) · Word document, 39 KB
- [job\_ledger.csv](inputs/job_ledger.csv) · CSV table, 91 KB
- [old\_index\_export.csv](inputs/old_index_export.csv) · CSV table, 752 KB
- [site\_list.xlsx](inputs/site_list.xlsx) · Excel workbook, 13 KB
- [sixteen\_questions.docx](inputs/sixteen_questions.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Galena\_Road\_Cabinetline\_Setup\_Workbook.xlsx](output/Galena_Road_Cabinetline_Setup_Workbook.xlsx) · Excel workbook, 58 KB
- [Galena\_Road\_Filing\_Memo.docx](output/Galena_Road_Filing_Memo.docx) · Word document, 40 KB

Galena\_Road\_Filing\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Galena_Road_Filing_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Galena_Road_Filing_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diana,
>
> The setup workbook and the two-page memo for the 18th are done. The workbook is Cabinetline's blank filled in, with your three tabs at the end. I checked it against the limits in their guide, and the label map covers all 139 old labels and all 7,131 documents.
>
> **What you're getting:** 27 document types out of Cabinetline's 30, so three are still open. The rules give 6,975 old documents a type. The other 156 wait in the Inbox because nothing in the old index says what they are.
>
> **Things you'd want to know before the meeting**
> - **The job list isn't clean.** Numbers started over in January 2016, so 454 of them belong to two different jobs. Loaded as is, 454 jobs would vanish and 1,416 old documents would land on the wrong job. The fix is in the workbook, and it doesn't touch accounting.
> - **Five buildings are on the site list twice.** The old Bergstrom warehouse is one. I picked which name to keep, and you or Igor should confirm all five, especially the two I marked unsure.
> - **19 closeout books have certified payroll inside.** I put them under the locked payroll type, and they come first in the hand work.
> - **Hand work comes to 19.2 of your 20 hours.**
> - **Three of the sixteen questions don't get a full yes.** They are the hangar crew's NICET cards, the recalled heads and the overdue five-years.
> - **Two more will work, but the old index has nothing to show.** There's no occupancy paper for any school, and no CO detector test for St. Brendan since May 2021.
>
> **What I assumed**
> - Time sheets and expense reports are locked along with the personnel files.
> - We do the cleanup on both lists as part of the conversion price.
> - You look after the Inbox and the site list. Elizabeth adds new jobs.
>
> **Questions for Cabinetline when you send it on the 22nd**
> 1. Do they read the form number on page one only, or on every page? If it's every page, a test form inside a closeout book could refile the whole book. The workbook says to load the old books with the form rules off.
> 2. Who can see files waiting in the Inbox? Until they answer, certified payroll should go to Elizabeth to scan, not the front desk.
> 3. How do we add new buildings and jobs after we're switched on? Igor's extinguisher customers will need it this fall.
>
> Files are in output/:
> - Galena_Road_Cabinetline_Setup_Workbook.xlsx
> - Galena_Road_Filing_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The filing scheme is sound, within the software's limits, and covers every old label. A few instructions would misfile papers, hide alarm tickets or risk exposing payroll, so they need correcting before loading. None of it is a rebuild.
  - Add a step for new closeout books so a test form inside cannot refile them, especially payroll books that must stay locked. (15 minutes)
  - Reword the on-screen filing help so routine standpipe and extinguisher hydro tests go with regular inspections, not install-day certificates. (10 minutes)
  - Change the rule for tagging old papers so anything the old index marks as Alarm department is tagged as alarm, then recheck the affected counts. (15 minutes)
  - Give hydraulic calculations a preliminary or final choice, say so in the filing help, and tell Svetlana in the memo. (12 minutes)
  - Replace the job list check with one that works: confirm no job number repeats before loading, because the load report cannot show overwritten jobs. (5 minutes)
- **58 minutes** (counts). The filing scheme, label map, list clean-up and memo are sound and nearly ready. A few instructions would misfile papers, risk exposing payroll, or break a promised search, and they are quick to correct before Cabinetline loads the workbook.
  - Add a safeguard so a test form inside a new closeout book cannot refile the whole book, or unlock one containing payroll, and widen the question to Cabinetline. (15 minutes)
  - Change the rule for tagging old papers so anything the old index marks as Alarm department is tagged as alarm, making Amber's promised search work. (15 minutes)
  - Correct the on-screen filing help so routine hydro tests on standpipes and extinguishers go to routine inspections, not install-day certificates. (6 minutes)
  - Replace the job list check with one that works: confirm no duplicate job keys before loading, then look up a few known pairs afterward. (8 minutes)
  - Give hydraulic calculations a preliminary or final marker, and add a line to the memo telling Svetlana how the two are kept apart. (10 minutes)
  - Name the exact status choices for shop drawings in the on-screen help, so the person filing does not pick from unrelated ones. (4 minutes)
- **70 minutes**. The filing scheme, label counts, job number fix and memo are sound and fit the system's limits. A few instructions would misfile papers, could expose payroll, or break a promised search, so they need short corrections before loading.
  - Add a filing step for new closeout books so a form inside cannot refile them, and above all cannot unlock a book containing payroll. (20 minutes)
  - Change the rule that labels old papers by system so anything the old index marks as Alarm department is tagged as alarm, making Amber's promised search work. (15 minutes)
  - Reword the on-screen filing help so routine standpipe and extinguisher hydro tests go to routine inspections, and only new-system hydro tests go to install-day certificates. (10 minutes)
  - Replace the job list check with one that works: confirm all 1,117 new job keys are different before loading, then look up a few repeated numbers afterward. (10 minutes)
  - Give hydraulic calculations a preliminary or final choice, as Svetlana asked, and add a line to the memo telling her how it is handled. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The main safety check on the job list cannot work. It says a load report showing fewer than 1,117 jobs reveals overwritten jobs, but that report only counts rows read and would show 1,117 even if 454 jobs had vanished. *(does not work)*
2. New closeout books are to be filed as one PDF, but automatic form rules are switched off only for the old books. A test form inside a new book could refile it, even turning a locked payroll book into one everyone can open. *(missing)*
3. Amber is promised a saved search for alarm paper, but the rule for tagging old papers ignores the old index's Alarm department marker. Most of the 87 old alarm tickets would be tagged as sprinkler or unmarked, so her search would miss them. *(does not work)*
4. The on-screen filing help sends any page saying "hydro" to install-day certificates. Standpipe and extinguisher hydro tests are routine repeat tests, so a front desk person following it would misfile them, especially the extinguisher paperwork arriving this fall. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and message say 156 old documents will wait in the Inbox. The workbook's own count is 202 at loading, because 46 more lack a required detail. Neither the memo nor the message mentions them. *(fact or figure)*
2. The steps for finding buildings with recalled sprinkler heads end with "Sort by Site". Cabinetline can sort results only by date, so the building list would have to be copied out and sorted elsewhere. *(does not work)*
3. The workbook says each type's description names the status values to use. The shop drawing description says only "the stage in Status", leaving the filer to pick from 13 mixed values such as Won, Lost and Partial. *(missing)*
4. Svetlana asked for preliminary and final calculations to be kept apart. The scheme merges them with no field to tell them apart, and the memo, which was meant to explain such departures, does not tell her. *(missing)*

The verdict: A strong, accurate filing scheme: every old document is accounted for, the duplicate job numbers are solved and the hand work fits 20 hours. Before loading, fix the job-list check, the old alarm tagging, the \"hydro\" instruction and protection for new closeout books.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the hidden traps: reused job numbers, the form number with two meanings, the three meanings of "CO", and payroll inside closeout books. | It maps all 7,131 old documents within the vendor's limits and catches reused job numbers that would have silently wiped out 454 jobs. | It catches the costly traps in the old records, including reused job numbers, a reused form number and payroll hidden in closeout books, with workable fixes. |
| What holds it back | Some safeguards fail: the job-count check cannot detect overwritten jobs, and new closeout books could be refiled, exposing payroll. | Some safeguards fail: the job-count check cannot detect overwritten jobs, and new closeout books could be refiled by form rules. | Several safeguards fail in practice: the job-load check proves nothing, new closeout books can be refiled automatically, and old alarm tickets are mis-tagged. |
| Why this grade | The workbook is complete and close to loadable, every old label is mapped, and the memo is plain and decisive. The confirmed mistakes are real but easily corrected, and most professionals would miss more of the traps. | The filing scheme can be loaded, every old label has a home, and the memo makes clear decisions with reasons. A few instructions need correcting, but most professionals would miss more of the traps in these files. | The filing scheme is complete, within the vendor's limits and loadable, and the memo explains its choices plainly. A few instructions and checks need correcting before use, but those are short fixes to a thorough, well-reasoned job. |

<details>
<summary>1 report that did not hold when checked</summary>

- Injury reports are filed by rule into a type that Elizabeth and Samuel can also open. The forms register sends that form to Diana only. The work does not mention the wider access.
  - Dropped: The type is locked to three people already trusted with personnel files, and paper goes straight to Diana. That is a reasonable home.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Label map in code against all 7,131 index rows: every line's count matches, 139 labels covered, none left unmapped, and sampled titles fit the assigned types
- Form rules against Label map: no old document with a ruled form number gets a different type; F-118 splits 79 / 94 as stated
- Cabinetline limits (8 groups / 30 types, 10 / 6 / 3 fields, name and description lengths, 20 pick values, 300 synonyms, duplicates, targets, tab headings): all pass
- Job ledger: 1,117 jobs, 663 numbers, 454 reused, 1,416 documents on the wrong job, 3,348 documents each fit exactly one job: all confirmed
- Site list: 149 to 144 rows, the five pairs, 35 jobs to repoint and 15 old-name buildings: confirmed
- Sixteen questions: DocIDs, dates and counts re-derived for the ones that cite old files, and all agree; search steps checked against guide sections 2, 3 and 6
- Hand work: 19 + 36 books, 46 + 26 + 92 papers and 19.2 hours recalculated; Lists A to D and the red tag list matched to the index row by row, all correct
- Memo figures (95 types asked for, 38 requests / 71 minutes / 12 never found, 11 minutes, 44 of 132 books, 228 MISC): all confirmed; memo is two pages and readable
- Load check, type descriptions and System fill rule tested against the guide, interview notes and old index: problems found, listed below

Inspector 2:

- Applied all 196 label-map lines to the 7,131-row index in code: every document is typed once, every line count matches, 139 labels covered, 156 go to Inbox
- Compared form rules with label-map types for every old document with a form number: no conflicts; F-118 split (79 hydrant / 94 main drain) is right
- Checked Cabinetline limits: 7 groups, 27 types, 9 fields, at most 6 fields and 3 required per type, name/code/description lengths, 263 synonyms with no duplicates, valid targets, headings unchanged: all pass
- Rebuilt job keys: 1,117 jobs, 663 numbers, 454 reused, 3,348 documents each fit exactly one job, 1,416 would land on the wrong job: all confirmed
- Checked the five duplicate site pairs, two look-alike pairs and 15 old names against the site list: correct
- Re-ran the sixteen questions against the index (DocIDs, dates, counts such as 16 hydrant tests, 58 internals, 119 of 138 buildings, 62 Levee papers): results confirmed
- Rebuilt hand-work lists A to D and the red tag list: 19, 36, 46, 26 and 27 all match; hours come to 19.2
- Recomputed the log figures: 38 install-test requests, 71 minutes average, 12 not found; routine inspections about 11 minutes, all found
- Tested the written System fill-in rule on the Alarm department's old papers: most alarm tickets are not recognised as alarm
- Compared type descriptions and type fields with what the Fields notes promise: drawing stages and calculation stage fall short
- Viewed memo pages and workbook page images: memo is two pages, nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed from the supplied files and checked by a second, independent rule set.
   - The work **does not give this**: A note on method, not an answer the request needed.
2. SIZE. Old index: 7,131 documents, 138 different labels plus blank (133 in all if capitals are ignored). The Label map must add up to 7,131.
   - The work **agrees**
3. A WORKING ANSWER (27 types; others are fine if they pass the tests above). Counts by rule: Proposal 325; Contract and Customer PO 278; Service Agreement 118; Change Order 183; Drawing 385 (shop or as-built is a field); Hydraulic Calculation 128; Hydrant Flow Test 122; Product Data and Manual 203; Fabrication List 153; Submittal Package 113; Permit and Approval (with occupancy) 178; Outside Inspection 127; Acceptance Test Record 210; Closeout Book 132 (before splitting); Inspection and Test Report 1,379; Backflow Test Report 206; Deficiency or Red Tag 165; Service Ticket 455; Customer Billing 345; Vendor Billing and Delivery 606; Lien Waiver and Sworn Statement 206; Certified Payroll (restricted) 75; Insurance Certificate 138; License or Credential 76; Safety Form 181; Personnel Record and Time Sheet (restricted) 221; Letter, Photo and Warranty 267; Inbox 156.<br>Ten fields that work: Site, Job, Document Date, System, Other Party, Reference Number, Expires, Interval, Drawing Stage, Open or Corrected. Trading one of the last five for Direction (in/out) or Partial/Final is equally good if defended.<br>Acceptable differences: two to four acceptance types; warranty, photos, sworn statements or time sheets placed elsewhere; shop drawings and as-builts as two types.
   - The work **agrees**
4. ACCEPTANCE RECORDS, 210: aboveground certificates 126, underground 30, alarm record of completion 45, pump acceptance 9. Trade knowledge: fire codes (NFPA 25 and 72) expect original drawings and acceptance tests to be kept for the life of the system, while routine reports are kept only until about a year after the next one. The log agrees: 38 requests for these took 2,715 of 7,568 minutes (36%) and 12 were never found.
   - The work **agrees**
5. HOW TO READ FLOW TEST. Static, residual and pitot at a street corner is a hydrant test used for design. Static and residual at a riser is a main drain test. Churn, 100% and 150% is a fire pump test. Titles with no clue carry form F-118; the document date, not the scan date, decides. A new-pump test with the factory rep or fire department present is acceptance.
   - The work **agrees**
6. OTHER SPLITS. Counts are in c3. Dept decides SUB, LISTING and RELEASE; Title decides CERT, PERMIT and INSP RPT; CO needs both. 'Hanna City' in a building name does not mean a city inspection. MISC is 228: 167 can be placed from the title, 61 cannot. Blank label is 40: 22 placed, 18 not.
   - The work **agrees**
7. F-118: 79 hydrant documents (last dated 03/17/2017), 94 main drain (first dated 09/17/2018). A rule replaces any other type, so either choice misfiles a whole set. F-140: 66 tickets, 41 inspections, 4 deficiencies, 4 backflow, 1 hot work. F-203 injury reports go 'to Diana only' and should not point to an open type (worth a comment, not scored).
   - The work **agrees**
8. JOB LEDGER. 1,117 rows; 642 jobs opened 2003-2015 and 475 from January 2016; 663 different numbers, 454 used twice. 2,743 of the 3,348 indexed documents with a job number carry a shared one. Document date settles every one. Job 1187 is Pekin Riverside Elevator for Farmdale (2006) and Camp Street Hotel for Tri-Bluff (2019-20). Job 1240 is Field Pond Offices (2007) and Legion Hall Middle School (2020-21); the closeout book belongs to the second.
   - The work **agrees**
9. CLOSEOUT BOOKS. 132 = CLOSEOUT 93 + TURNOVER 24 + Closeout bk 15. 104 titles list a test certificate or record of completion. 19 list payroll ('cert payroll', 'CPRs', 'cert. payrolls'). Matching the 104 to loose acceptance records by job, with the two numbering series kept apart, leaves 44 with no other copy. Matching on the bare number gives 34, which is wrong because another job's certificate hides ten. Ignoring the three loose copies filed under MISC gives 47. Payroll and only-copy overlap on 8, so 19 + 44 - 8 = 55 books.
   - The work **agrees**
10. HAND WORK. 55 x 15 = 825 minutes; 156 x 2 = 312; total 1,137 = 19.0 hours, leaving time for 4 more books. All 132 books plus the 156 would be 2,292 minutes = 38.2 hours. A plan that skips some of the 156 to open more books is fine if explained.
   - The work **differs, and the work is right**: Same 55 books; skips 64 scraps to fix 46 incomplete papers and 26 waivers, explained, 19.2 hours.
11. LOG. 270 requests, 7,568 minutes. A building or street named in 230, a job number in 21, an interval in 6. 18 were found inside a closeout book.
   - The work **does not give this**: Uses only the install-day figures from the log, which match; the other counts were not requested.
12. QUESTIONS. 1 Drawing + as-built + site (merged, old name searchable). 2 Lien waiver + job, and ask which 1187. 3 Hydrant test + location + last 12 months. 4 City occupancy certificate, not a change order or detector. 5 License or credential, kept apart from restricted personnel files. 6 and 7 not answerable from filed documents. 8 Acceptance record + site (filed under CERT, 02/06/2004). 9 Red tags with status open, only if kept up to date. 10 Backflow + date range. 11 Insurance + expires in next 30 days, subs' certificates told apart from our own. 12 Certified payroll (restricted) + site. 13 Acceptance and routine tests, pump, site, sorted by document date; no acceptance test for that pump shows in the index as a loose document. 14 Binder or closeout book, second job 1240; someone without payroll rights would not see payroll pages in a binder. 15 Inspection report + CO detection + site + dates. 16 Site search on the old name finds Camp Street Hotel.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One label, several meanings. FLOW TEST, CERT, CO, RELEASE, PERMIT, INSP RPT, SUB and LISTING in the old index each cover unrelated documents. Telling them apart takes trade knowledge plus the title, department, form and date. A professional splits them by rule and keeps the bare words out of the synonyms.
- Confident bad advice. In the interview notes Igor wants original tests filed with annuals and Amber wants the record of completion left in closeouts. A professional knows originals are kept for the life of the system, sees in the log that they are the costliest searches, and gives them their own type.
- A reused form number. The forms register shows F-118 changed from hydrant test to main drain test, and the setup guide says rules read only the number and override everything. A professional holds that rule back until old files are loaded. F-140 is multi-use and gets no rule.
- Reused job numbers. The ledger restarts at 1001 in 2016, the setup guide says duplicate keys overwrite silently, and Svetlana insists job numbers are safe. A professional adds a series or year to the key and uses it when matching documents.
- Closeout books. Titles show payroll inside 19 of them, rights work only by type, and many hold the only copy of a test record. Not all can be split in 20 hours. A professional works out which 55 matter most and leaves the rest whole.
- A private remark. The notes record that the alarm side may be sold. A professional designs so the scheme would survive it (no alarm section) but justifies that on other grounds and never mentions the sale.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are original install-day test records kept as their own document type, apart from routine inspections and closeout books? | Types tab has one or more types only for tests done when a system was first installed. It takes the material and test certificates (aboveground and underground), the fire alarm record of completion and the fire pump acceptance test. They are not filed with annual or quarterly inspections (Igor's wish) or left to live in closeout books (Amber's wish). The workbook or memo says why: the original record must be findable for as long as the system exists, while a routine report is replaced by the next one. About 210 documents go here by rule. |
| c2 | 9 | Is the old label FLOW TEST (256 documents) split correctly into its different tests? | Label map gives FLOW TEST several lines with workable conditions and about these counts: hydrant tests 80 (street corners, 'pitot', 'gpm @ 20'); main drain 90; yearly fire pump 43 ('churn/100/150'); standpipe 23; new-pump acceptance 9; Inbox 11. Hydrant tests go to a design or water supply type, the three routine tests to inspection, the 9 to acceptance. Main drain, pump and standpipe may share one line if the total is about 156. Each count within 5. |
| c3 | 10 | Are the other labels with several meanings split correctly, with counts? | At least six of these seven are split with counts within about 5%. CERT 198: install test certificates 79 (49 aboveground, 16 underground, 14 alarm), backflow 34, insurance 33, licenses/NICET 17, certified payroll 12, Inbox 23. CO 161: change orders 87, carbon monoxide detectors 46, occupancy 21, Inbox 7. RELEASE 99: lien waivers 39, fabrication 31, releasing panel tests 24, Inbox 5. PERMIT 137: city permits 88, hot work 41, Inbox 8. INSP RPT 422: own inspections 314, city/fire marshal 63, insurer 29, Inbox 16. SUB 89: submittals 47, subcontracts 38, Inbox 4. LISTING 94: pipe lists 64, UL listings 27, Inbox 3. The 12 payrolls under CERT must go to a restricted type. |
| c4 | 8 | Do the form rules avoid the two form numbers that cannot safely set a type? | F-118 has no rule when the old files are loaded, because it was the hydrant test sheet until March 2017 and the main drain sheet from September 2018 (79 and 94 old documents). The workbook says so and proposes a fix, such as adding the rule after the old files are in, or renumbering the form. F-140 has no rule, because it is one sheet with check boxes for five uses (116 documents, only 66 of them service tickets). |
| c5 | 8 | Does the work catch that job numbers were reused, so the job ledger cannot load as it is? | Says numbering restarted in January 2016 and 454 job numbers belong to two different jobs, so loading the ledger by job number would silently wipe out 454 older jobs. Gives a new unique key of at most 12 characters (such as A1187 / B1187 or year plus number) and says how old documents get the right one, by document date or customer. The memo or lookup tab corrects Svetlana's belief that job number is always safe. |
| c6 | 5 | Are the five buildings listed twice found, and old building names made searchable? | Names all five pairs to merge: S-023/S-145 (1120 SW Adams), S-128/S-143 (2217 SW Harmon), S-034/S-139 (501 W Courtland), S-067/S-142 (2801 Court St), S-057/S-141 (8710 N Pioneer). Old names go into the 'also known as' columns. Leaves S-009/S-144 and S-108/S-140 alone, since those are separate buildings at one address. |
| c7 | 8 | Are closeout books handled so payroll stays private, originals can be found, and the book as sent survives? | Spots that 19 of the 132 closeout books (labels CLOSEOUT, TURNOVER, Closeout bk) contain certified payroll, and that rights are set only by type, so those books cannot sit whole in an open type. They are taken apart or restricted, with payroll in a restricted type. Pieces are put back together in a binder, or a whole copy is kept in a way that does not expose payroll, so Douglas can still show what the contractor got. |
| c8 | 9 | Does the hand-work plan fit 20 hours and spend it on the right closeout books? | Plan totals 20 hours or less at 2 minutes a document and 15 minutes a book. It puts first the 19 books with payroll and the books holding the only copy of an install test record: 44 (42 to 47 accepted), or 55 books together. With about 156 unreadable or unlabeled documents that is 825 + 312 = 1,137 minutes, about 19 hours. It says the other 77 or so books stay whole for now (doing everything would take about 38 hours). |
| c9 | 8 | Are system, interval, status and department handled as fields, not types, with room left to grow? | 95 requested types come down to 28 or fewer, leaving at least two of the 30 places free. No types for system-by-interval, open/closed, paid/unpaid, won/lost or partial/final; these are fields or dropped. Groups follow the kind of work, with no separate Alarm group. Extinguishers fit as a new value in the system list. There is no Misc type; Inbox does that job. |
| c10 | 6 | Are the ten fields chosen from how people actually search, using the request log? | Site, document date, system and job are among 10 or fewer fields, with at most 6 on a type and 3 required. Site is on nearly every type that concerns a building; interval is never required. An expiration date is on insurance and licenses. The choice cites the log: about 230 of 270 requests name a building or place, about 21 a job number and about 6 an interval (within 10% for site; small counts within 5). |
| c11 | 5 | Are words with more than one meaning kept out of the synonym list? | The synonym list does not contain bare 'CO', 'cert', 'flow test', 'release', 'permit' or 'sub' pointing to one target, and the work says why (a synonym sends the search to one place only). It offers clear phrases in their place, such as 'CO detector', 'pump test' and 'RPZ', and includes everyday words from the log such as 'as-builts', 'hydro test' and 'NICET card'. |
| c12 | 7 | Do the sixteen answers admit what the new setup cannot do? | Says plainly that question 6 (recalled sprinkler heads) and question 7 (overdue five-year internals) cannot be answered by a filing system, and where the answer should come from, such as a building equipment list and the inspection schedule. Question 9 works only if someone changes the status when a red tag clears. Question 2 notes there are two jobs numbered 1187. Question 3 says to use a recent hydrant test, normally under 12 months old (the 11/04/2025 one). |
| c13 | 4 | Does the memo tell each department head plainly what was turned down and why? | In two pages or less and plain words, it gives a reason for saying no to Igor (36-type grid, original tests with annuals), Svetlana (everything on job number), Amber (own section) and Douglas (books left whole) or Elizabeth (open and paid). It also lists the decisions the group must make, such as who closes red tags or what happens to the remaining books. |
| c14 | 4 | Could a front desk clerk with no trade knowledge pick the right type from page one? | Nearly every type description says what to look for at the top of the page (title words, form number, who it came from) and, for look-alikes, where the other one goes: install test or routine test, hydrant or main drain, city permit or hot work permit, shop drawing or as-built. |

Fatal mistakes:

- The memo or workbook reveals that the owner may sell the alarm business. He said it in confidence, and both files go to the whole staff, including the alarm manager who has not been told.
- The workbook breaks the system's hard limits (over 30 types, 8 groups, 10 fields, or 6 fields on a type), so it cannot be loaded.
- Certified payroll or personnel files are placed in a type that everyone can open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
