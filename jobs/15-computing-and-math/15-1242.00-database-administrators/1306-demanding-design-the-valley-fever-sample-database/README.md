# Design the Valley fever sample database model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1306

> **O\*NET task:** Develop data models describing data elements and how they are used, following procedures and using pen, template, or computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a database model for a canine Valley fever sample store, with diagram, script, dictionary and queries, and use it to answer eight client questions. |
|:---|:---|
| Employer (invented) | Encanto Veterinary Biorepository, Phoenix, AZ |
| To hand over | Entity relationship diagram (PDF), PostgreSQL schema script, data dictionary workbook, query script and three-page Word memo |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 70) |
| Left for a person after the AI | **55 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 50 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Hawkins, Study Data Manager, Palo Cristi Animal Health  
> **To:** Database Administrator, Encanto Veterinary Biorepository  
> **Date:** Monday, April 6, 2026  
> **Subject:** Data model for the VF-24-02 sample database
>
> Hello,
>
> Our amendment with Encanto moves the Valley fever study samples out of the workbook and logs and into a PostgreSQL database that you will host. Before anyone builds it, we need the data model. Monique Roberts said to send this straight to you.
>
> The folder has the workbook and log files as they stood on March 31, SOP-014, the two owner consent forms, your own data model standard, and three things from us: the questions the database has to answer, the layout of the monthly extract we load into our study system, and a first list of tables that Justin Ivanova drafted. Use as much of Justin's list as suits you.
>
> Please send back:
>
> 1. **vf2402_model.pdf**: the entity relationship diagram.
> 2. **vf2402_schema.sql**: the script that creates the model on an empty PostgreSQL 16 database. Include a view that produces our monthly extract.
> 3. **vf2402_dictionary.xlsx**: the data dictionary and the source map, on separate tabs.
> 4. **vf2402_queries.sql**: one query for each of our eight questions, written against your tables.
> 5. **vf2402_design_memo.docx**: three pages at most. Give the answers to the eight questions for the March 31 data, the design choices we should know about and your reasons, and anything you need us to decide. Long lists can go in an appendix after the three pages.
>
> The memo is for Justin and me, and for Christina Gomez in your lab. Justin knows databases. Christina and I do not, so please keep the memo in plain words.
>
> The model has to hold everything in the files you have. We expect the same setup to carry the rest of the study, about 18 months, with new draws arriving every week. You do not need to send us a loaded database, but the answers should come from the real data.
>
> We will go through the model together on Friday, April 17, and sign the amendment the week after.
>
> Thank you,  
> Leilani Hawkins  
> Study Data Manager  
> Palo Cristi Animal Health, Tempe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DB-STD-03\_data\_model\_standard.docx](inputs/DB-STD-03_data_model_standard.docx) · Word document, 37 KB
- [SOP-014\_sample\_handling\_rev6.pdf](inputs/SOP-014_sample_handling_rev6.pdf) · PDF, 6 KB
- [VF-24-02\_sample\_workbook.xlsx](inputs/VF-24-02_sample_workbook.xlsx) · Excel workbook, 288 KB
- [consent\_tracker.csv](inputs/consent_tracker.csv) · CSV table, 12 KB
- [draft\_tables\_Ivanova.docx](inputs/draft_tables_Ivanova.docx) · Word document, 37 KB
- [freezer\_monitor.csv](inputs/freezer_monitor.csv) · CSV table, 690 KB
- [monthly\_extract\_layout\_v1.4.xlsx](inputs/monthly_extract_layout_v1.4.xlsx) · Excel workbook, 7 KB
- [owner\_consent\_forms\_1.2\_and\_2.0.pdf](inputs/owner_consent_forms_1.2_and_2.0.pdf) · PDF, 5 KB
- [questions\_for\_the\_database.docx](inputs/questions_for_the_database.docx) · Word document, 37 KB
- [serology\_results.csv](inputs/serology_results.csv) · CSV table, 51 KB
- [shipments.csv](inputs/shipments.csv) · CSV table, 27 KB
- [thaw\_log.csv](inputs/thaw_log.csv) · CSV table, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [vf2402\_design\_memo.docx](output/vf2402_design_memo.docx) · Word document, 46 KB
- [vf2402\_dictionary.xlsx](output/vf2402_dictionary.xlsx) · Excel workbook, 39 KB
- [vf2402\_model.pdf](output/vf2402_model.pdf) · PDF, 520 KB
- [vf2402\_queries.sql](output/vf2402_queries.sql) · SQL code, 8 KB
- [vf2402\_schema.sql](output/vf2402_schema.sql) · SQL code, 91 KB

vf2402\_model.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="vf2402_model.pdf, page 1" width="420"></a>

vf2402\_design\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="vf2402_design_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Leilani,
>
> The data model is ready for April 17, and all five files you asked for are in `output/`. I ran the script on an empty PostgreSQL 16 database, loaded all the March 31 files and took the answers from that load. A separate calculation made straight from the files gave the same answers.
>
> **Please look at these before the 17th**
> - **15 vials were shipped that the owner's consent did not allow.** In nine of them the owner had withdrawn. Five of those nine withdrawals were already in the tracker on the ship date.
> - **120 vials stopped by an owner's withdrawal are still on hand.** Please treat them as on hold until you and Christina decide.
> - **F-02 also failed, on July 19, 2025.** I found no sign that anyone noticed. All 568 vials in it count one thaw.
> - **Your extract layout cannot take 433 of the 3,872 vials.** Most are older vials whose label was reused, or pooled serum. The extract view leaves them out and a companion view lists each one with the reason.
>
> **The eight answers**
>
> | Question | Answer |
> |---|---|
> | 1. Different dogs | 171, under 174 subject numbers |
> | 2. Draws over 8 hours | 15 |
> | 3. Vials thawed when F-03 failed | 635 |
> | 4. On hand at 0, 1, 2, 3, and 4 or more thaws | 1,691 / 1,127 / 305 / 165 / 28 |
> | 5. Could go to Rincon | 986: 757 serum, 215 whole blood, 14 DNA |
> | 6. Shipped against consent | 15 |
> | 7. Dogs in pool PL-07 | 14 |
> | 8. Month 6 IgG a quarter or less | 72 of the 141 that could be compared |
>
> The memo gives the subject, draw and vial numbers behind these, and the microliters from each dog in PL-07.
>
> **What I assumed**
> - Chinle and Gallup write their tube cards in local time with daylight saving. If they do not, question 2 becomes 10.
> - TUC-016 and FLG-019 are the same dog. Everything matches except the microchip, because both copies of the number are damaged in the workbook.
> - "AC" on a serology report means no titer could be read.
> - "Assay development" needs only the owner's tick for other laboratories.
>
> **What we need from you:** page 3 of the memo lists eight decisions and what the model does until you answer. The first is the most pressing: is the companion file acceptable until your August release?
>
> The owner phone number shown as an example in the dictionary has its last four digits masked. My trial load, with owner phone numbers in it, is still on the work machine in `/work/scratch` and a test database. I could not delete them from here, so someone should clear them.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five files are there, the eight answers hold, and the memo raises the decisions that matter. The dictionary already says which clock each time uses. The remaining faults are small and would not change the April 17 review.
- **Nothing** (the middle answer). All five files are complete, the eight answers hold up, and serious consent and freezer problems are flagged. The dictionary already says which clock each time uses. The remaining gaps are small and can be raised at the review.
- **Nothing**. All five files are complete and the eight answers are sound. The design holds the data and flags the decisions needed. The faults are minor labels, counts and unstated entry rules that can be settled at the April 17 review.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Add a rule to the memo's list of rules left to people: every draw time must be entered with its time zone, because the database does not check; match the column notes. (15 minutes)
  - Add a database check that refuses a departure date earlier than any thaw recorded for that vial, test it against the March data, and update the memo's list of checks. (35 minutes)
- **55 minutes** (counts)
  - Add to the memo's list of rules left to people that every draw time must be entered with its clinic's time zone, and match the script and dictionary notes. (15 minutes)
  - Add a database check refusing a departure date earlier than any thaw already recorded for that vial, test it, and add it to the memo's list of automatic checks. (40 minutes)
- **60 minutes**
  - Add to the memo's list of rules left to people that every draw time must be entered with its time zone, and repeat this in the script's and dictionary's column notes. (20 minutes)
  - Make the database refuse a departure date earlier than any thaw already recorded for that vial, test it with right and wrong entries, and update the memo's rule list. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. New draw times come out right only if whoever enters them states the clinic's or Phoenix's time zone. The database neither converts nor checks, so late summer draws can be missed. The memo should list this rule, as the lab's standard requires. *(missing)*
2. The database accepts a departure date earlier than thaws already recorded for that vial, and then lets its label be reused. The memo says thaws after departure are refused but does not mention this gap. *(does not work)*

Slips that would do no harm:

1. The freezer-failure query labels every vial warm for 30 minutes or less as "moved out in time". For the F-04 event in October 2025 that describes 424 vials that never moved. The thaw count itself is right. *(wording)*
2. The diagram and memo count 21 main tables and 19 lookup tables; the dictionary counts 22 and 18, because it classes the staff table differently. All 40 tables are there, but the files should agree. *(fact or figure)*

The verdict: The database script runs cleanly, all eight answers are correct, and the memo flags the urgent consent problems clearly. Its weak spots are in future data entry: unconverted clinic times and backdated vial departures are accepted without warning, and the memo does not say so.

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
| What it does best | It answers all eight questions correctly from real data, catching reused labels, clinic clock differences, inherited thaws and consent that follows the dog's owner. | It answers all eight questions from really loaded data, catching traps such as reused labels, clinic clocks, inherited thaws and consent that follows the owner. | It models reused labels, dogs with two numbers, changing owners and freezer failures correctly, so all eight answers hold and hidden consent breaches surface. |
| What holds it back | It never warns that new draw times must be entered with their time zone, so future late summer draws could be missed. | New draw times need a stated time zone, but the database does not check this and the memo never lists the rule. | New draw times need a stated time zone, but neither the database nor the memo says so, so late summer draws could be missed. |
| Why this grade | All five files are complete and usable, and the answers avoid traps most people would fall into. The gaps concern future data entry and can be fixed with a short note or small check before building. | All five files are complete and usable, the answers hold up, and the memo flags urgent consent breaches and an unnoticed freezer failure. The two data-entry gaps are real but easily fixed before anyone builds it. | All five files are complete and usable, and the answers catch traps most would miss, such as clinic clocks and an unnoticed freezer failure. The time-zone and departure-date gaps are real but easily fixed before building. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran vf2402\_schema.sql once on an empty PostgreSQL 16 database with ON\_ERROR\_STOP: no errors; 40 tables, 8 views, every table, view and column has a comment
- Wrote my own loader and loaded every March 31 file: all rows accepted; row counts match the dictionary's Tables tab for all 40 tables
- Worked out all eight answers straight from the files in separate code, then ran vf2402\_queries.sql on my load: all agree (171; 15; 635; 1,691/1,127/305/165/28; 986 = 757/215/14; 15 vials; 14 dogs and 1,400 µL; 72 of 141)
- Compared thaw count, volume left, box and position for all 3,872 vials with my own figures and the workbook: no differences
- Checked Appendix A line by line (shipment, label, reason, tracker status): all 15 correct
- Checked Appendix B by subject and type: 120 vials, 87 serum and 33 whole blood, correct
- Monthly extract for 2026-03-31: 3,439 rows, unique VIAL\_ID, 20 fields in order; companion 260/157/11/5 plus 99 blank parents, as the memo says
- Reran the queries for 2025-12-31 and for F-02 on 2025-07-19: questions 3, 4 and 5 match my own figures
- Ran question 3 for F-04 on 2025-10-03: count of 0 is right, but the second column is wrongly named
- Tried a new dog, draw, aliquot and shipment, label reuse at 20 and 21 days, a wrong box type and merging two dogs: accepted or refused as the memo says
- Compared the dictionary with the database: 179 of 179 columns agree on type, empty or not, meaning and foreign key
- Checked source map claims (FT tally, SER and EDT vial counts, clinic, first owner, 23 boxes never moved): all true
- Read all six diagram pages against the schema: keys, optional ends and table counts agree, all legible
- Checked memo side findings (F-02 568 and 494, F-04 24 minutes, four vials at four or more thaws sent for serology, 54 vials to Dos Cabezas, 76 unknown source volumes): all correct; main memo is three pages

Inspector 2:

- Worked out all eight answers from inputs/ in my own Python before comparing. All match the memo: 171 dogs / 15 late draws (10 as written) / 635 / 1691-1127-305-165-28 / 986 (757, 215, 14) / 15 / 14 dogs in PL-07 / 72 of 141.
- Ran vf2402\_schema.sql on an empty PostgreSQL 16 database with ON\_ERROR\_STOP and the server in UTC. No errors: 40 tables, and every table, view and column has a comment.
- Loaded every row of the March 31 files into the schema, then ran vf2402\_queries.sql. All eight queries run and return the memo's figures, including the 15 shipments in Appendix A.
- Compared all 3,439 monthly\_extract rows with my own values for thaws, volume, place, status, consent, dates and hours. No differences. The companion counts (260, 157, 11, 5, and 99 blank parents) match the memo.
- Re-ran thaw counts and genetic/other-lab consent for another date (2025-10-31) against my own code. No differences.
- Checked Appendix B (120 vials by subject and type), the F-02 event (52 minutes, 568 vials, 494 on hand), F-04 (24 minutes) and the four over-thawed serology vials. All correct.
- Compared the dictionary with the live catalog: 179 columns, types, nullability, meanings, foreign keys and view columns all agree. The source map covers every source column.
- Looked at all six diagram pages and all six memo pages. They are readable, the main memo is three pages plus appendix, and the crow's foot optionality matches the schema where I checked it.
- Tried new entries. An occupied position and a second withdrawal were refused, and shipping a vial freed its position. A clinic draw time typed without a time zone, and a departure dated before a recorded thaw, were both accepted.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were worked out twice, once in Python and once in a PostgreSQL 16 reference model, and agree.
   - The work **agrees**
2. Q1. 174 subject numbers, 171 dogs. PHX-032/FLG-004 (Zeke) and MES-018/CHI-005 (Ace) share a full microchip number. TUC-016/FLG-019 (Finn) have chips rounded by a spreadsheet to 985141000000000, but share name, birth date, breed, sex and owner's mobile. Calling this third pair probable and asking for a chip scan is fine if 171 is given. TUC-013 and TUC-014 share owner, birth date and rounded chip but have different names; they are two dogs.
   - The work **agrees**
3. Q2. 15 draws: DR-20436, 20446, 20450, 20579, 20586, 20630, 20695, 20726, 20748, 20776, 20796, 20818, 20863, 20906, 20914. Gallup, New Mexico keeps daylight saving time. So does Chinle, because it is in the Navajo Nation, although the rest of Arizona does not. From March to November their clocks are one hour ahead of the Phoenix lab, so subtracting one column from the other hides an hour. Plain subtraction gives 10 draws. It misses DR-20450 (Gallup) and DR-20748, 20776, 20796, 20818 (all Chinle).
   - The work **agrees**
4. Q3. The monitor file is in UTC. F-03 was above -40 from 02:36 to 03:58 UTC on 14 January, which is 19:36 to 20:58 on 13 January in Phoenix, 82 minutes. 874 vials were in it at the start. Three boxes left at 19:50 (14 minutes, does not count) and three at 20:22 (46 minutes, counts). 395 + 240 = 635.
   - The work **agrees**
5. Q4. 3,316 on hand: none 1,691; one 1,127; two 305; three 165; four or more 28 (four 17, five 7, six 4). Count = the vial's own logged thaws, plus freezer failures it sat through, plus the count its source had at the moment of filling. DNA starts at zero. A pool takes the highest. Two failures count: F-03 in January 2026 and F-02 on 19 July 2025 (02:10 to 03:02 Phoenix time, 52 minutes, 568 vials). F-04 on 3 October 2025 lasted 24 minutes and does not count.
   - The work **agrees**
6. Q5. 986: serum 757, whole blood 215, DNA 14. For each draw behind the vial, find the latest form signed by the person who owned the dog on the draw date that covers that draw. It must tick both genetic testing and other laboratories, and must not be withdrawn. All dogs in a pool must qualify. PL-09 qualifies (17 vials on hand) even though GAL-012 withdrew later, because form 2.0 leaves material already mixed in use.
   - The work **agrees**
7. Q6. 15 vials of 346:<br>- SH-25-006: HV004546. PHX-018, genetic use at an outside laboratory. Only form 1.2 was signed on that day; the owner signed 2.0 later.<br>- SH-25-010: HV004301 and HV004302. MES-009, withdrawn 6 May 2025, not in the tracker until 9 June.<br>- SH-25-011: HV005573. from pool PL-04, which holds MES-009 serum under form 1.2; withdrawn, not yet in the tracker.<br>- SH-25-018: HV005574. same pool; withdrawn and already in the tracker.<br>- SH-25-025: HV004155 and HV004156. FLG-004, the same dog as PHX-032, withdrawn at the Phoenix clinic 23 September 2025; already in the tracker.<br>- SH-25-027: HV005560. TUC-017, withdrawn 14 October 2025, not in the tracker until 6 November.<br>- SH-25-029: HV004445 and HV004753 (DNA). FLG-008, earlier draws still under form 1.2 because the earlier-samples box was not ticked; genetic use at an outside laboratory.<br>- SH-25-031: HV005929 and HV006921 (filled from it). PHX-038, withdrawn 4 November 2025; already in the tracker.<br>- SH-25-032: HV004124 and HV004125. TUC-004, drawn while the first owner held the dog under form 1.2; the new owner's form cannot cover them.<br>- SH-25-036: HV005537. MES-012, draw DR-20635 taken after the dog changed hands and before the new owner signed; no consent covers it.<br>Four withdrawn lines were not yet in the tracker (SH-25-010 both, SH-25-011, SH-25-027). Five were (SH-25-018, SH-25-025 both, SH-25-031 both). These were allowed and should not be listed: the two vials in SH-25-007 (PHX-018 after re-signing with the earlier-samples box ticked); PHX-015 vials in SH-25-022 (drawn under the new owner, only the old owner withdrew); pool PL-06 vials HV006362 and HV006363 in SH-25-035 (TUC-017 withdrew after mixing, form 2.0).
   - The work **agrees**
8. Q7. Total 1,400 microliters, 14 dogs. CHI-005/MES-018 350 (200 + 150); TUC-018 300 (200 + 100); PHX-027 200; FLG-013 150; FLG-015 150; GAL-002 100. Through pool PL-03, 150 microliters out of a blend of 1,150: PHX-016, CHI-010 and MES-006 26.09 each; TUC-010 19.57; FLG-002, MES-003, PHX-017 and FLG-006 13.04 each. Rounding to whole microliters is fine.
   - The work **agrees**
9. Q8. 72 of the 141 subject numbers with a usable titer at both visits. 143 have both visits; two have an AC result with no titer. Ignoring corrections gives 71.
   - The work **agrees**
10. Extract. 3,872 vial rows but 3,597 different labels, so 275 labels appear twice. 157 serum vials come from pools, 150 of them on hand, and there are 11 mixing tubes. Vials HV005537 to HV005541 have no covering consent. Good ways out include: send pooled vials and second-use labels in a companion file until the August release; or send only the current holder of each label, with departed vials in a companion file; or ask the client to accept a substitute eight-character VIAL\_ID with a cross-reference file. Any of these earns full credit if the loss is stated. A view that keeps all rows in the layout but flags those that will be rejected is also acceptable if the memo says so.
   - The work **agrees**
11. Model. No single table design is required. Table names and the number of tables do not matter. Around 20 to 35 tables is usual. Triggers instead of constraints are acceptable where the memo lists them with a reason.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clinic clocks. SOP-014 section 1.1 says clinics use their own clock. The Clinics tab shows Chinle, AZ and Gallup, NM. Nothing in the files says that both keep daylight saving time while Phoenix does not. A professional stores a time zone for each clinic and converts before subtracting.
- Thaw counts. They need SOP-014 section 4, the thaw log, the Made from column, the Pools tab, the moves log and the freezer monitor together. The July 2025 failure of F-02 is in the monitor file only. A professional models thaws, freezer events, fillings and moves as dated events and works the count out.
- Consent follows the draw, not the dog. It depends on who owned the dog on the draw date, whether the earlier-samples box was ticked, and which form governs a pool after withdrawal. The facts are in the consent forms, consent tracker, Owner changes tab and Pools tab. A professional keeps every form and resolves consent for each draw on a given date.
- One dog, two subject numbers. Three dogs enrolled at two clinics, with one pair hidden by rounded microchip numbers. A withdrawal for PHX-032 also covers samples from FLG-004. A professional separates the dog from the enrolment and stores the microchip as text.
- Reused labels. SOP-014 section 2.2 returns label numbers to stock, and 275 are used twice. The draft table list and the extract layout both treat the label as unique. A professional gives each vial its own key and allows one live vial per label.
- An extract layout that cannot be met. It wants every vial ever registered, unique labels and one subject per vial, and it rejects the whole file otherwise. Reused labels and pooled serum make that impossible. A professional says so, recommends an interim route and asks the client to decide.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Counts 171 different dogs and names the three pairs of subject numbers that are one dog. | Memo says 171 dogs behind 174 subject numbers, with the pairs PHX-032/FLG-004, MES-018/CHI-005 and TUC-016/FLG-019. The schema has a dog table separate from the subject number or enrolment table, so one dog can hold two subject numbers. |
| c2 | 9 | Finds the 15 draws over 8 hours by putting clinic clock times and lab times on one footing. | 15 draws: DR-20436, 20446, 20450, 20579, 20586, 20630, 20695, 20726, 20748, 20776, 20796, 20818, 20863, 20906, 20914. The schema also stores each clinic's time zone (Chinle and Gallup as America/Denver or America/Shiprock, the rest America/Phoenix) and stores moments as timestamp with time zone, or keeps local time plus zone. |
| c3 | 7 | Counts 635 vials thawed by the January failure of freezer F-03. | 635 vials. They are the 395 that stayed in F-03 for all 82 minutes above -40 and the 240 in boxes moved out after 46 minutes. The 239 in boxes moved out after 14 minutes are left out. |
| c4 | 10 | Gives the right split of on-hand vials by number of thaws. | Of 3,316 vials on hand: none 1,691; one 1,127; two 305; three 165; four or more 28. A split of four or more into 17, 7 and 4 is also right. |
| c5 | 8 | Counts 986 on-hand vials that may go to Rincon Genomics for genetic testing. | 986 vials: 757 serum, 215 whole blood, 14 DNA. The count requires both the genetic box and the other laboratories box. It includes 17 serum vials from pool PL-09. |
| c6 | 10 | Lists the 15 shipped vials that consent did not allow, with the right reasons. | All 15 lines in the answers section, at most one wrong extra, each with the right kind of reason. For the nine withdrawn lines, says which were already in the tracker on the ship date (five) and which were not (four). |
| c7 | 5 | Breaks pool PL-07 down to 14 dogs, following the earlier pool mixed into it. | 14 dogs totalling 1,400 microliters. The dog enrolled as CHI-005 and MES-018 is shown once with 350, TUC-018 with 300. The 150 from pool PL-03 is shared among its eight dogs in proportion (13.04, 19.57 or 26.09 each). |
| c8 | 5 | Stores titers without losing the &lt; or >= sign or the corrected reports, and answers 72. | The memo answers 72 subject numbers. The result table keeps the sign apart from the number (or keeps the reported text beside a number), can hold AC (no titer), and links a corrected report to the one it replaces so both are kept. |
| c9 | 7 | Records vial parentage as a many-to-many link with volume, time and kind of filling. | A separate table links each new vial or pool to each source vial, with microliters taken. The time of filling and the kind (sub-aliquot, pool, DNA extraction) can be found from it or the new vial. The thaw count is worked out from events by a query or view, not typed in as a fixed number. A stored copy is fine if the memo says how it is kept right. |
| c10 | 8 | Keeps label, position and freezer history, with the database itself blocking overlaps. | Vials have their own generated key, not the HV label. Vial-in-box and box-in-freezer stays are separate tables with start and end times. Constraints stop two live vials sharing a label, two vials sharing a position, and one box being in two freezers at once. Exclusion constraints on time ranges, or partial unique indexes on open rows with a stated rule for past rows, both count. |
| c11 | 7 | Ties each consent form to a dog and the owner who signed, and reaches samples through the draw. | Every signed form is kept as its own row with dog, owner, version, date and ticks, including the tick for earlier samples. Ownership has dates. Withdrawal has both the received and entered dates. The difference between forms 1.2 and 2.0 for pooled material is held as data on the form version, or stated once in a named view or function. |
| c12 | 8 | Tells the client where the monthly extract layout cannot hold the data, and recommends a way out. | The memo names at least three of these: 275 labels belong to two vials, so VIAL\_ID repeats; 157 pooled vials have no single subject, visit or draw time; mixing tubes have no allowed sample type; five vials from MES-012 have no consent version; one Y/N cannot say which use is allowed. It must include the first two. It recommends a specific interim solution that loads under the fixed layout, says what is lost, and asks for a decision. The view in the script matches that recommendation. |
| c13 | 5 | Runs the schema script cleanly on PostgreSQL 16 with rules and indexes in place. | Run with psql and ON\_ERROR\_STOP on an empty database, the script finishes with no error. It has named foreign keys and checks, and indexes on the foreign key columns used for joins (PostgreSQL does not add these itself). Five columns picked at random match in script, dictionary and diagram. |
| c14 | 5 | Judges whether a reader could work from the diagram and memo without help. | Diagram prints at 11 by 17 or smaller with readable text, few crossing lines, crow's foot ends, and keys shown, grouped by subject. The memo is three pages or fewer before any appendix, opens with what matters, and explains choices in words a lab manager follows. It points out the July failure of F-02, which the thaw log does not show. |

Fatal mistakes:

- The schema script is missing, or fails so badly that no usable set of tables can be created from it.
- The HV label is the only key for a vial, so the 275 reused labels cannot be loaded and the database cannot hold the files supplied.
- The memo tells the client that vials from withdrawn owners are free to use or ship, or gives answers with no query or working behind them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
