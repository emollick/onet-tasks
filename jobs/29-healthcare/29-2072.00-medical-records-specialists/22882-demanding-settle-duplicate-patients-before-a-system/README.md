# Settle duplicate patients before a system conversion

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › demanding assignment for O\*NET task 22882

> **O\*NET task:** Maintain or operate a variety of health record indexes or storage and retrieval systems to collect, classify, store, or analyze information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which records in a Bronx health network's patient index belong to the same person, and prepare the merges that fit before a freeze. |
|:---|:---|
| Employer (invented) | Corliss Records & Information Management, New York, NY |
| To hand over | Excel decision workbook, CSV merge load file and two-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **14 minutes**, so 99.4% of a person's time is saved (three judges: nothing, 14 minutes, 18 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ngozi Carlson <ngozi.carlson@eastchesterbayhealth.org>  
> **To:** Omar Li <omar.li@corlissrecords.com>  
> **Cc:** Sven Mills <sven.mills@eastchesterbayhealth.org>  
> **Date:** Thursday, November 12, 2026, 9:14 AM  
> **Subject:** Patient index cleanup before our conversion, need it back Wednesday the 18th
>
> Omar,
>
> We move to the new record system over the winter and I don't want to carry duplicate patients into it. I'd like Corliss to settle them for us under the work order we signed in October.
>
> The folder has the index as of Tuesday night, the visits, coverage, clinical summary, change log, desk comments, past merges, and the queue of possible duplicates our matching engine has built up. Our policy (HIM-214) and Sven's load layout are there too. The queue is only what the engine flagged. I need the index itself settled, including duplicates the engine didn't catch.
>
> We have two merge nights, Thursday the 19th and Tuesday the 24th, 30 retired numbers each. After that the index is frozen until Monday, January 11. If there is more than will fit, you choose what goes, and tell me how you chose.
>
> Please send back three things by noon on Wednesday the 18th:
>
> 1. An Excel workbook with a decision and a short reason for every task in the queue, the same for any duplicates you add, which number stays, and what is waiting and on whom. If two people's visits are sitting in one number, list those visits by encounter number under the person they belong to.
> 2. The merge load file (CSV) for both nights, in Sven's layout. He will run it as you send it.
> 3. A memo to me in Word, two pages at most. Tell me what you found, how you chose what goes first, what my people have to do and by when, and our duplicate rate before and after the two nights. I'm taking it to our chief medical officer that afternoon, so she has to be able to follow it.
>
> I'm in meetings most of next week and Sven is off until the 18th, so please work from what is in the folder. If something can't be settled from the records, say so and leave it alone.
>
> Thank you,
>
> Ngozi Carlson  
> Director, Health Information Management  
> Eastchester Bay Health Network, Bronx, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HIM-214\_duplicate\_and\_mixed\_records.docx](inputs/HIM-214_duplicate_and_mixed_records.docx) · Word document, 39 KB
- [clinical\_summary.csv](inputs/clinical_summary.csv) · CSV table, 73 KB
- [coverage.csv](inputs/coverage.csv) · CSV table, 136 KB
- [demographic\_change\_log.csv](inputs/demographic_change_log.csv) · CSV table, 67 KB
- [duplicate\_queue\_20261110.xlsx](inputs/duplicate_queue_20261110.xlsx) · Excel workbook, 16 KB
- [encounters.csv](inputs/encounters.csv) · CSV table, 755 KB
- [extract\_notes.txt](inputs/extract_notes.txt) · text, 2 KB
- [merge\_load\_layout\_v3.pdf](inputs/merge_load_layout_v3.pdf) · PDF, 3 KB
- [merge\_unmerge\_history.csv](inputs/merge_unmerge_history.csv) · CSV table, 4 KB
- [mpi\_extract\_20261110.csv](inputs/mpi_extract_20261110.csv) · CSV table, 315 KB
- [registration\_comments.csv](inputs/registration_comments.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EBHN\_index\_cleanup\_memo.docx](output/EBHN_index_cleanup_memo.docx) · Word document, 39 KB
- [EBHN\_MERGE\_202611.csv](output/EBHN_MERGE_202611.csv) · CSV table, 3 KB
- [EBHN\_patient\_index\_decisions.xlsx](output/EBHN_patient_index_decisions.xlsx) · Excel workbook, 63 KB

EBHN\_index\_cleanup\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EBHN_index_cleanup_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EBHN_index_cleanup_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ngozi,
>
> The workbook, the load file and the memo are ready. The index has 94 extra numbers, belonging to 89 patients. The two nights retire 60 of them, 30 each night. If every row loads, the duplicate rate goes from 3.8% to 1.4%.
>
> **Please act on this today.** The patient admitted November 6 under 2086269 shows no known allergies. His other number, 7013472, records penicillin anaphylaxis. The two can't be merged while he is in the hospital, so his care team needs to be told directly.
>
> **Needs a warning by the 19th.** Four patients booked November 20–24 for surgery, GI or imaging have a severe allergy recorded only on another number. They merge on the first night, but the departments should hear before the visits. They are in the Clinical alerts sheet.
>
> - **January:** the other 34 extra numbers are more than one night can hold. You would need two more merge nights after January 11 and before the conversion.
> - **What went first:** visits booked between the two nights, then allergy, warfarin or transfusion information sitting on only one number, then visits booked by January 11. Nobody left for January has a visit booked before then.
> - **Missed by the engine:** 15 of the 94 extra numbers, and two of the five numbers that hold two people's visits. The visits are listed by person. One (E44419014) needs its provider to say whose it is.
> - **Left alone:** ten queue tasks. Nine need ID from the patients.
> - **DQ-2717:** this is the tenth, a confidential registration for George Jordan to decide. I withheld its names and numbers, but your queue file still shows them, so limit who sees it.
>
> Two assumptions to check:
> - **Visit moves:** I assumed the freeze also stops moving visits between numbers, so that work is due by November 24 or waits until January 11.
> - **Khatun and Begum (set S54, second night):** I treated these surnames as the same person's, though no name change is on file. If you want the desk to confirm first, ask Sven to leave that row out.
>
> The due dates for your staff are my proposals. Everything reflects the index as of November 10. Anyone in the load file who is in the ED or admitted on a merge night will be rejected and wait for January.
>
> Omar
>
> Files are in /work/output:
> - EBHN_patient_index_decisions.xlsx
> - EBHN_MERGE_202611.csv
> - EBHN_index_cleanup_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The load file passed my checks against the hospital's records and rules, and urgent allergy risks are flagged. The remaining slips are small wording gaps that change no merge, no visit move and no patient's care.
- **14 minutes** (counts). The merge file follows the rules and the decisions are well supported. But one blood-type warning with a deadline is assigned to nobody, and one note the director must decide on overstates the match.
  - Add a task to the memo and Waiting sheet: tell the Transfusion Service about Everton Brathwaite's changed blood type before his November 19 merge. (8 minutes)
  - Correct the Nasima Khatun/Begum note: address and phone differ and one number has no SSN, so the director can decide fairly whether to pull the merge. (6 minutes)
- **18 minutes**. The merge file follows the hospital's layout and rules, and the decisions are well supported. But one safety warning is assigned to nobody, and the director would decide one merge on a wrong statement. Both are quick fixes.
  - Add to the memo's task table and the Waiting sheet that the Transfusion Service must hear of Everton Brathwaite's changed blood type before his November 19 merge. (10 minutes)
  - Correct the Khatun and Begum note, which wrongly says everything but the surname agrees: address and phone differ, and one number has no SSN. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the Transfusion Service must be told about Everton Brathwaite's changed blood type before his November 19 merge. The memo's task table and the Waiting sheet both omit this, so nobody is assigned to do it in time. *(missing)*
2. For Nasima Khatun and Nasima Begum, the summary tells the director that apart from the surname "Everything else agrees". In fact address and phone differ, and one number has no SSN. She is asked to decide on this note whether to pull the merge. *(fact or figure)*

Slips that would do no harm:

1. The mixed-records sheet says baby Aissata Camara's own number holds only her nursery stay. It also holds two 2026 pediatric visits. The four visits listed to move are still correct. *(fact or figure)*
2. The Vandermeer reason says a 2021 desk note records the name change. The note says only that the patient asked to be called Elena and a court date was pending. The 2023 passport still supports the merge. *(fact or figure)*

The verdict: The duplicate decisions, load file and before-and-after rates are sound, and the urgent allergy risks are flagged. However, one blood-bank warning due before the first merge night is missing from the task list, and one uncertain match is described as stronger than it is.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The load file fills both nights, passes every load rule I tested, and puts patients with hidden allergies and imminent visits first. | It settles all 150 tasks, finds 15 missed duplicates, and supplies a load file that fits Sven's rules and puts patient-safety cases first. | It settles every queue task with checkable reasons, finds 15 missed duplicates and two mixed records, and delivers a load file that meets the layout rules. |
| What holds it back | The blood-type warning due before the November 19 merge sits only in a side sheet, so nobody is assigned to give it. | The warning to the Transfusion Service about Brathwaite's changed blood type sits only in the alerts sheet, with nobody assigned before the November 19 merge. | The Transfusion Service warning before Brathwaite's November 19 merge sits only in the alerts sheet, so nobody is assigned to give it. |
| Why this grade | It settles all 150 tasks, finds 15 duplicates the engine missed, separates mixed charts visit by visit and flags urgent allergy risks. One unassigned warning and one overstated note are small beside that; most professionals would miss more. | The load file passed my checks, decisions rest on evidence, and urgent allergy risks are raised clearly. One blood-type warning is not assigned and one note overstates a match, but most professionals would miss more. | The merge file can run as sent, the hard identity traps were caught, and urgent allergy risks lead the memo. One unassigned warning and one misstated note need a quick fix, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load file: 30 rows each night, no set split, no MRN both retired and surviving or retired twice, no retired-status MRN, no open ED/INP/OBS visit on any MRN in it. Passed.
- Surviving number for all 89 sets re-derived from HIM-214 section 5 (transfusion history, hospital series, issued first). All match.
- Kept name, birth date, sex and SSN4 re-derived from the most recent government ID under section 6. All match, and the CSV matches the Merge sets sheet.
- Queue decisions: 150 tasks present and matched to the source queue. Counts 72/7/52/10/4/5 are correct.
- Reasons checked by script for SSN4, payer numbers, phone and address, birth dates and ID documents. No false tie found in the merge reasons.
- Independent search of the whole index for missed duplicates (birth date, SSN4, member ID, phone and address, prior values in the change log). Found none beyond the 15 added.
- Independent search for mixed records (change-log overwrites, age or department conflicts, overlapping stays). Found the same five numbers and the same 13 visits to move plus 1 to confirm.
- Duplicate rate: 2,497 active less 8 test = 2,489. 94/2,489 = 3.8% and 34/2,429 = 1.4%. Correct.
- Priority order: booked visits, one-sided allergies, warfarin and transfusion histories, and last-seen dates recomputed. All correct, and nobody left for January is booked before January 11.
- Holds and different-people pairs: dossiers read for all nine ID holds and the main clinical-conflict pairs. Decisions are supported.
- Memo: two pages, readable, and its figures agree with the workbook.
- Actions in the Clinical alerts sheet compared with the memo task table and the Waiting sheet. One dated action is not carried over.

Inspector 2:

- Load file: 30 rows each night, header and layout correct, no retired numbers, no number both retired and kept, no split sets, no open INP/OBS/ED visits in any loaded set: passes
- Surviving number recomputed for all 89 sets under HIM-214 section 5 (transfusion history, hospital over Tremont, issued first): all match
- Kept name, birth date, sex and SSN4 recomputed from the latest government ID in each set: all match the workbook and CSV
- Duplicate rate recomputed: 2,497 active less 8 test = 2,489; 94/2,489 = 3.8%; 34/2,429 = 1.4%: correct
- Queue decision counts (72/7/52/10/4/5 = 150) and priority group counts (8/16/30/4/2 = 60): correct
- Independent search of the index by payer ID, SSN4, birth date, name, phone, change log, comments and retired numbers: found no further duplicates
- Search for mixed records by overlapping visits, pediatric visits on adults, contradictory diagnoses and overwritten details: the same five numbers, with the visits split correctly
- Reasons on the DIFFERENT tasks checked against SSN, coverage, ID, address and visits: they hold
- Allergy, high-risk drug, blood type and transfusion conflicts recomputed for every set: 13 allergy/warfarin patients confirmed, 12 of them on night 1
- Bookings to January 11 checked: no confirmed duplicate left for January has an earlier booking
- Memo is two pages and readable. Its action table compared with the workbook's Waiting and Clinical alerts sheets: one pre-merge action is missing
- Free-text reasons on the added duplicates and mixed records checked against the source rows: three statements do not match

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK: open the queue decisions, the load file and the memo. Search by MRN. MRNs starting with 7 are Tremont numbers. An MRN is a medical record number; 'retire X into Y' means X is closed and its visits move to Y.
   - The work **agrees**
2. COUNTS: 150 queue tasks. 89 people have more than one number, 94 surplus numbers in all. 87 can be loaded now and only 60 fit, so 27 wait for January; 7 more are blocked. Active numbers 2497, less 8 test registrations = 2489. Rate before 94/2489 = 3.78%. After both nights (94-60)/(2489-60) = 34/2429 = 1.40%. Keeping 2489 as the second denominator gives 1.37%, also acceptable if stated.
   - The work **agrees**
3. EVERY SET THAT CAN BE LOADED (retire into survivor; details to keep as surname, first name, birth date, sex, SSN4; [timing]): (1) 7048510 into 2054042; keep MANCUSO, THERESA, 19701008, F, 1322 [MUST BE NIGHT 1; AMB Surgery 20 Nov 2026; LATEX - ANAPHYLAXIS on 7048510 only] | (2) 7015309 into 2087209; keep WASHINGTON, KATHERINE, 19620919, F, 5805 [MUST BE NIGHT 1; AMB Cardiology 20 Nov 2026] | (3) 2055609 into 2036603; keep FERRER, JOSE, 19590614, M, 7030 [MUST BE NIGHT 1; AMB Infusion 23 Nov 2026] | (4) 7031864 into 2077493; keep RIVERA, WILLIAM, 19580521, M, 2953 [MUST BE NIGHT 1; INP Surgery 23 Nov 2026; PENICILLIN - ANAPHYLAXIS on 7031864 only] | (5) 2335676 into 2015959; keep PENA, ALTAGRACIA, 19540705, F, 1043 [MUST BE NIGHT 1; AMB Surgery 24 Nov 2026] | (6) 2052224+7029387 into 2628041; keep DELGADO ORTIZ, MIGDALIA, 19630604, F, 3146 [MUST BE NIGHT 1; AMB Gi 24 Nov 2026; PENICILLIN - ANAPHYLAXIS on 2052224 only] | (7) 7031586 into 2081444; keep RUIZ, FRANCISCO, 19531120, M, 2523 [MUST BE NIGHT 1; AMB Imaging 24 Nov 2026; IODINATED CONTRAST - ANAPHYLAXIS on 7031586 only] | (8) 7042364 into 2060459; keep ALVARADO-PENA, YESENIA, 19880319, F, 3135 [visit in freeze; INP L&D 02 Dec 2026; PENICILLIN - ANAPHYLAXIS on 7042364 only] | (9) 2066523 into 2314630; keep HERNANDEZ CRUZ, GUADALUPE, 19711221, F, 3840 [visit in freeze; AMB Ob/Gyn 09 Dec 2026; LATEX - ANAPHYLAXIS on 2314630 only] | (10) 2091619 into 7020151; keep ESPOSITO, GIOVANNA, 19401110, F, 4397 [visit in freeze; AMB Primary Care 15 Dec 2026; SULFA - STEVENS-JOHNSON SYNDROME on 7020151 only] | (11) 7039148 into 2055238; keep LOMBARDI, VINCENT, 19550928, M, 8049 [visit in freeze; AMB Dental 29 Dec 2026; PENICILLIN - ANAPHYLAXIS on 7039148 only] | (12) 2833819 into 2619163; keep FOFANA, MARIAMA, 19870917, F, 0785 [visit in freeze; AMB Cardiology 06 Jan 2027; ASPIRIN - ANAPHYLAXIS on 2619163 only] | (13) 2073666 into 2318664; keep ROBINSON, ELIZABETH, 19381028, F, 4864 [safety, no visit booked; HEPARIN - HIT on 2318664 only] | (14) 7035680 into 2330503; keep MCALLISTER, ROBERT, 19471207, M, 4384 [safety, no visit booked; PENICILLIN - ANAPHYLAXIS on 7035680 only] | (15) 7040804 into 2653419; keep GOLDBERG, MOISHE, 19440213, M, 9881 [safety, no visit booked; WARFARIN on 7040804 only] | (16) 2932007 into 2029269; keep ZHENG, MEILING, 19840414, F, 3327 [visit in freeze; AMB Primary Care 01 Dec 2026] | (17) 2838235 into 2033436; keep ADDO, ADWOA, 19920822, F, 5876 [visit in freeze; AMB Primary Care 01 Dec 2026] | (18) 7046329 into 2642636; keep TRAN, NGOC LAN, 19680128, F, 6164 [visit in freeze; AMB Primary Care 02 Dec 2026] | (19) 7022996 into 2054581; keep BROWN, KEISHA, 19780921, F, 8344 [visit in freeze; AMB Primary Care 04 Dec 2026] | (20) 2064547+2345832 into 2831725; keep TRAORE, KADIATOU, 19960410, F, 0577 [visit in freeze; AMB Primary Care 04 Dec 2026] | (21) 2639462 into 2322099; keep ACEVEDO, CHRISTOPHER, 20090805, M, 3013 [visit in freeze; AMB Pediatrics 08 Dec 2026] | (22) 2348183 into 2628793; keep AMADI, EMEKA, 19810719, M, 6717 [visit in freeze; AMB Primary Care 09 Dec 2026] | (23) 2347530 into 2081636; keep ROSARIO, JAYDEN, 20240218, M, blank [visit in freeze; AMB Pediatrics 11 Dec 2026] | (24) 2065344 into 2824427; keep CABRERA DIAZ, NELSON, 19670409, M, 8178 [visit in freeze; AMB Primary Care 15 Dec 2026] | (25) 2910898 into 2025882; keep SIMPSON, LATASHA, 19810305, F, 2452 [visit in freeze; AMB Primary Care 16 Dec 2026] | (26) 2049946 into 2815028; keep GJONAJ, BESNIK, 19800802, M, 9636 [visit in freeze; AMB Primary Care 16 Dec 2026] | (27) 2065771 into 2327696; keep CISSE, OUSMANE, 19850709, M, 5149 [visit in freeze; AMB Primary Care 16 Dec 2026] | (28) 7030267 into 2348527; keep SHEVCHENKO, ALEKSANDR, 19510927, M, 6413 [visit in freeze; AMB Primary Care 16 Dec 2026] | (29) 2831617 into 2617939; keep CHEN, GUIYING, 19550311, F, 8973 [visit in freeze; AMB Primary Care 16 Dec 2026] | (30) 7024051+2329491 into 2076531; keep JANKOWSKI, STANISLAW, 19451109, M, 7428 [visit in freeze; AMB Primary Care 17 Dec 2026] | (31) 2329170 into 2100841; keep PETTIFORD, DWAYNE, 19860309, M, 7851 [visit in freeze; AMB Gi 17 Dec 2026] | (32) 7058062 into 2822338; keep BELLO, OLUFEMI, 19760425, M, 1550 [visit in freeze; AMB Primary Care 17 Dec 2026] | (33) 7036031 into 2088802; keep PETROSYAN, ANAHIT, 19670708, F, 5999 [visit in freeze; AMB Gi 22 Dec 2026] | (34) 7047894 into 2840942; keep SANTIAGO, MARIA, 19500422, F, 1107 [visit in freeze; AMB Primary Care 23 Dec 2026] | (35) 2062002 into 2023484; keep CORDERO, JAIME, 19640623, M, 3717 [visit in freeze; AMB Primary Care 24 Dec 2026] | (36) 7034436 into 2066998; keep HIGHTOWER, LEROY, 19530330, M, 2958 [visit in freeze; AMB Primary Care 24 Dec 2026] | (37) 7038935 into 2330807; keep ORTEGA-RUIZ, IVELISSE, 19841112, F, 2192 [visit in freeze; AMB Primary Care 28 Dec 2026] | (38) 2347602 into 2081808; keep ROSARIO, JAYLEN, 20240218, M, blank [visit in freeze; AMB Pediatrics 29 Dec 2026] | (39) 7022569 into 2631256; keep WALSH, EILEEN, 19460826, F, 3348 [visit in freeze; AMB Primary Care 29 Dec 2026] | (40) 7037778 into 2090330; keep RODRIGUEZ SANTOS, MILAGROS, 19730412, F, 1388 [visit in freeze; AMB Orthopedics 04 Jan 2027] | (41) 7040393 into 2834888; keep MERCADO, XIOMARA, 19910302, F, 8289 [visit in freeze; AMB Eye 04 Jan 2027] | (42) 7051307 into 2070202; keep RAHIMI, FNU, 19911208, M, 9144 [visit in freeze; AMB Primary Care 06 Jan 2027] | (43) 2639683 into 2014258; keep IVANOVA, YEKATERINA, 19720508, F, 2038 [visit in freeze; AMB Primary Care 08 Jan 2027] | (44) 2643833 into 2076075; keep OKONJO, AMARA, 20230511, F, blank [visit in freeze; AMB Dental 08 Jan 2027] | (45) 7027539 into 2348067; keep NIKOLLA, ELONA, 19830724, F, 9806 [visit in freeze; AMB Primary Care 08 Jan 2027] | (46) 2640146 into 2011880; keep KRASNIQI, ARTA, 19940807, F, 7634 [can wait] | (47) 7053205 into 2013075; keep FEENEY, MARGARET, 19420619, F, 5803 [can wait] | (48) 2846103 into 2023748; keep LINDO, BEVERLEY, 19571016, F, 7759 [can wait] | (49) 2080443 into 2032839; keep CASTELLANO, DANIELLE, 19890520, F, 8282 [can wait] | (50) 2634726 into 2038057; keep BATISTA NUNEZ, JOHANNA, 19861105, F, 9217 [can wait] | (51) 2040588 into 2841359; keep CAMPBELL, DESMOND, 19560528, M, 6331 [can wait] | (52) 2843353 into 2040726; keep VANDERMEER, ELENA, 19940524, F, 5923 [can wait] | (53) 2082166 into 2041678; keep OWUSU, KWABENA, 19820418, M, 7492 [can wait] | (54) 2051547 into 2324750; keep BIANCHI, SALVATORE, 19430210, M, 1873 [can wait] | (55) 2053154 into 2621655; keep CHOUDHURY, REZAUL, 19681101, M, 4840 [can wait] | (56) 2053397 into 2312418; keep GUZMAN, WILFREDO, 19481105, M, 1327 [can wait] | (57) 2325447 into 2056703; keep BRATHWAITE, EVERTON, 19640903, M, 7061 [can wait] | (58) 2057565+7035623 into 2829078; keep ISLAM, NAZMA, 19741102, F, 8776 [can wait] | (59) 7019472+2067963 into 2626060; keep FIGUEROA, HECTOR, 19660110, M, 1302 [can wait] | (60) 7040462 into 2078451; keep VASQUEZ, YSABEL, 19690712, F, 4062 [can wait] | (61) 2082630 into 2313138; keep GRANT, SHANICE, 19990401, F, 3250 [can wait] | (62) 2652201 into 2089306; keep PICHARDO, LIAM, 20250327, M, blank [can wait] | (63) 7013339 into 2090198; keep MORALES, ALEJANDRO, 19971126, M, 5932 [can wait] | (64) 7018079 into 2092315; keep HOSSAIN, FARZANA, 19861211, F, 7601 [can wait] | (65) 2334302 into 2312624; keep O'SULLIVAN, DEIRDRE, 19491021, F, 3057 [can wait] | (66) 2318155 into 2835394; keep HENDERSON, PATRICIA, 19510904, F, 2665 [can wait] | (67) 7036448 into 2332365; keep AKTER, SHARMIN, 19950214, F, 3953 [can wait] | (68) 2337132 into 2621842; keep THOMPSON, ANDRE, 19730204, M, 1625 [can wait] | (69) 7025307 into 2340431; keep KHATUN, NASIMA, 19800225, F, 1709 [can wait] | (70) 7052542 into 2616005; keep SINGH, HARPREET, 19791024, F, 9139 [can wait] | (71) 7050005 into 2635981; keep UDDIN, MOHAMMED, 19751024, M, 3450 [can wait] | (72) 7021016 into 2636482; keep DELGADO, ROSA, 19380827, F, 2290 [can wait] | (73) 7043468 into 2636594; keep KONE, AMINATA, 19930622, F, 0229 [can wait] | (74) 2637096 into 2828223; keep BAPTISTE, JEAN-ROBERT, 19610727, M, 4909 [can wait] | (75) 7045950 into 2637485; keep NWACHUKWU, CHIDINMA, 19900311, F, 2390 [can wait] | (76) 2649759 into 2821990; keep NGUYEN, THI KIM ANH, 19650321, F, 1895 [can wait] | (77) 2838087 into 2812284; keep YEUNG, SIU FONG, 19571014, F, 4319 [can wait] | (78) 2929251 into 2817382; keep ADEYEMI-BAKARE, OLUWASEUN, 19900424, M, 1753 [can wait] | (79) 2833787 into 2827167; keep QUILES, RAFAEL, 19771203, M, 7006 [can wait] | (80) 2839322 into 2830258; keep KOWALCZYK, NATALIE, 19871101, F, 1937 [can wait] | (81) 7024366 into 2834536; keep RICHARDSON, TERRENCE, 19701120, M, 3675 [can wait] | (82) 7043905 into 2917155; keep DE LA ROSA, JUAN, 19600823, M, 8363 [can wait]
   - The work **agrees**
4. SAME PERSON BUT BLOCKED (MERGE-WAIT): Sanders, Gloria (2015256 + 2052794): both numbers have blood bank history | Marte, Ramon (7017665 + 2068893): both numbers have blood bank history | Okeke, Ifeoma (2041524 + 2337948): both numbers have blood bank history | Pagan, Ernest (7013472 + 2086269): inpatient now, open on 2086269 | Reid, Marlene (2625174 + 2345099): inpatient now, open on 2625174 | Vukai, Agron (2821036 + 2075564): in observation now, open on 2075564 | Colon, Damaris L (2036947 + 2056460): ED visit never closed, open on 2036947. Owners: blood bank sets, Austin Bryant; inpatients and observation after discharge, HIM with Tammy Bailey's desks; the never-closed ED visit, Tammy Bailey, who can have it closed at once and free the set for night 2.
   - The work **agrees**
5. DUPLICATES NOT IN THE QUEUE (15): 1. Ortiz, Migdalia 2628041 belongs to the set Delgado Ortiz, Migdalia (2052224 + 7029387 + 2628041) (2052224 and 7029387 share SSN4 3146; 2052224 and 2628041 share payer ID CW15165Q) | 2. Toure, Kadiatou 2345832 belongs to the set Traore, Kadiatou (2064547 + 2831725 + 2345832) (2064547 and 2831725 share SSN4 0577; 2064547 and 2345832 share payer ID W164477113) | 3. Guiying, Chen 2617939 = Chen, Guiying 2831617 (SSN4 8973, own phone and address; family and given name reversed, day and month swapped) | 4. Brennan, Natalie 2830258 = Kowalczyk, Natalie 2839322 (SSN4 1937; married name) | 5. Bakare, Seun 2817382 = Adeyemi-Bakare, Oluwaseun 2929251 (payer ID EH36792J; short form of both names) | 6. Doyle, Peggy 2013075 = Feeney, Margaret 7053205 (payer ID 9KQ0W02EC42, own phone and address; changed surname, nickname) | 7. Santos, Milagros 7037778 = Rodriguez Santos, Milagros 2090330 (SSN4 1388, own phone and address; two surnames, filed under the second) | 8. Lan, Tran 7046329 = Tran, Ngoc Lan 2642636 (payer ID ZU55655A; name order) | 9. Chevchenko, Sasha 7030267 = Shevchenko, Aleksandr 2348527 (payer ID 5R99VE5VR41; transliteration and short form, year keyed wrong) | 10. Hale, Terry 7048510 = Mancuso, Theresa 2054042 (SSN4 1322; remarried) | 11. Begum, Nasima 7025307 = Khatun, Nasima 2340431 (payer ID U181596927; Begum and Khatun used as surnames) | 12. Cintron, Ivelisse 7038935 = Ortega-Ruiz, Ivelisse 2330807 (same birth date; change log on the newer number shows it held the older number's surname, phone and address) | 13. Lindo, Beverley 2023748 = Lindo, Bev 2846103 (payer ID agrees; flagged number was already retired into the older hospital number, so the live duplicate is these two) | 14. Rosario, Baby Boy A 2081636 = Rosario, Jayden 2347530 (twins (Z38.31): baby letter ties to the named child through the Medicaid number) | 15. Rosario, Baby Boy B 2081808 = Rosario, Jaylen 2347602 (twins (Z38.31): baby letter ties to the named child through the Medicaid number)
   - The work **agrees**
6. DIFFERENT, ordinary: DQ-2610 Rosario, Jayden 2347530 / Rosario, Jaylen 2347602: twins, different Medicaid numbers and birth certificates | DQ-2611 Rosario, Baby Boy A 2081636 / Rosario, Baby Boy B 2081808: twins, both coded Z38.31, different Medicaid numbers | DQ-2624 Rivera, Jose 2030159 / Rivera, Jose 2631501: two state IDs, different SSN4 and payer IDs; one visit is in the wrong chart (see mixed records) | DQ-2625 Rosario, Baby Boy A 2081636 / Rosario, Jaylen 2347602: crossed twins: Baby Boy A's Medicaid number is Jayden's | DQ-2626 Rosario, Baby Boy B 2081808 / Rosario, Jayden 2347530: crossed twins: Baby Boy B's Medicaid number is Jaylen's | DQ-2630 Nieves, Adrian 7028323 / Nieves, Adriana 2042250: twins: each has own ID, SSN4 and payer ID | DQ-2631 Cruz, Emely 7046808 / Cruz, Emily 2836762: twins: each has own ID, SSN4 and payer ID | DQ-2638 Chambers, Linda 7023090 / Chambers, Lynda 2331722: merged 2023-05-16 and taken apart 2023-06-08 after both women were seen at the desk | DQ-2647 Reilly, Sean 2020707 / Reilly, Shane 2053561: twins: each has own ID, SSN4 and payer ID | DQ-2652 Mohamed, Hawa 2619311 / Mohamed, Hawo 2830596: twins: each has own ID, SSN4 and payer ID | DQ-2664 Khan, Mohammad 2042971 / Khan, Mohammad 2046828: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2665 Rodriguez, Jose 2615379 / Rodriguez, Jose 2323691: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2667 Chen, Wei 7040651 / Chen, Wei 2339308: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2668 Miller, Susan 2619595 / Miller, Susan 2036008: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2674 Williams, James 2313622 / Williams, James 2323130: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2675 Edwards, Clarence 2323861 / Edwards, Clarence 2037021: father and son: birth dates a generation apart on ID | DQ-2677 Yusuf, Hassan 2038306 / Yusuf, Hussein 2030940: twins: each has own ID, SSN4 and payer ID | DQ-2681 Gonzalez, Maria 2044637 / Gonzalez, Maria 2333034: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2685 Bah, Fatoumata 2818998 / Bah, Fatoumata 2318780: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2686 Alcantara, Brianna 2033047 / Alcantara, Arianna 2822194: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2687 Bonilla, Efrain 2318513 / Bonilla, Efrain 2638626: father and son: birth dates a generation apart on ID | DQ-2695 Garcia, Ana 2821130 / Garcia, Ana 2047967: same common name and birth date, but two IDs, different SSN4 and different payer IDs | DQ-2710 Caruso, Anthony 2014099 / Caruso, Anthony 2332713: birth dates 62 years apart, both on ID; two of the boy's visits are in the older man's chart (see mixed records) | DQ-2711 Mbaye, Moussa 2618694 / Mbaye, Moustapha 2319749: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2713 Smith, Michael 2022257 / Smith, Michael 2037935: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2714 Hernandez, Jose 2616176 / Hernandez, Jose 2058735: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2715 Brown, Robert 2615253 / Brown, Robert 2045928: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2716 Nguyen, Hoa 2315536 / Nguyen, Hoa 2318819: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2720 Ramos, Luz 2320328 / Ramos, Luz 2328985: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2721 Jones, Barbara 2032302 / Jones, Barbara 2044422: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2722 Diaz, Carlos 2314726 / Diaz, Carlos 2049695: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2723 Russo, Frank 2624356 / Russo, Frank 2324504: father and son: birth dates a generation apart on ID | DQ-2725 Ahmed, Abdul 2616322 / Ahmed, Abdul 2322838: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2730 Hoxha, Arben 2026093 / Hoxha, Arben 2045340: father and son: birth dates a generation apart on ID | DQ-2731 Rodriguez, Maria 2016987 / Rodriguez, Maria 2064046: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2732 Begum, Shirin 2019002 / Begum, Shirin 2836195: birth dates look like a keying slip but each is on that patient's own ID, with different SSN4 and payer IDs | DQ-2733 Ortega, Luis 2316761 / Ortega, Luis 2827515: father and son: birth dates a generation apart on ID | DQ-2734 Perdomo, Angel 2028974 / Perdomo, Angelo 2824228: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2735 Kelly, Thomas 2034166 / Kelly, Thomas 2823257: father and son: birth dates a generation apart on ID | DQ-2736 Gill, Parminder 7045889 / Gill, Parvinder 2626193: husband and wife: own birth dates on ID, own SSN4 and payer IDs | DQ-2737 Colon, Angel 2021542 / Colon, Angela 2327019: husband and wife: own birth dates on ID, own SSN4 and payer IDs | DQ-2738 Shabani, Erion 2822555 / Shabani, Erjon 2036240: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2739 Barrett, Darnell 2314201 / Barrett, Darrell 2321506: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2740 Hasan, Tasnim 2028483 / Hasan, Tasnia 2828754: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2742 Espinal, Genesis 2829250 / Espinal, Genessa 2045581: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2745 Quinones, Jeremy 2628640 / Quinones, Jeremiah 2632586: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2746 Lam, Wai Ming 2040224 / Lam, Wai Man 2047707: siblings: own birth dates on ID, own SSN4 and payer IDs, same household | DQ-2747 Francois, Nadia 2319335 / Francois, Nadine 2027059: siblings: own birth dates on ID, own SSN4 and payer IDs, same household
   - The work **differs, and the work is right**: DQ-2624 and DQ-2710 are coded MIXED, as policy section 8 defines it; reasons still say two different people.
7. DIFFERENT, on clinical or attendance evidence: DQ-2653 Torres, Miguel 2044573 / Torres, Miguel 2333408: 2044573 was an inpatient 3 to 9 March 2023; 2333408 sat in the dental chair at WSQ on 6 March | DQ-2658 Martinez, Ana 2327582 / Martinez, Ana 2050330: 2327582 had no uterus by 2018 (Z90.710); 2050330 delivered in August 2019 (O80, Z37.0) | DQ-2660 Johnson, Tiffany 2630239 / Johnson, Tiffany 2054970: 2630239 was an inpatient in labor and delivery 20 to 22 May 2024; 2054970 was at the Parkchester eye clinic on 21 May | DQ-2666 Williams, Denise 2827934 / Williams, Denise 2056933: blood type A POS v B POS, no transplant on either chart; nothing beyond name and birth date links them | DQ-2669 Jackson, Robert 7029207 / Jackson, Robert 2637894: 7029207 lost the left leg below the knee by 2018 (Z89.512); 2637894 had a left foot ulcer in 2021 (L97.521)
   - The work **agrees**
8. IDENTITY CASE: DQ-2603 Holloway, Denise 2038643 / Holloway, Denise 2638445: every identifier agrees but blood type O NEG v B POS with no transplant, appendix out in 2017 and acute appendicitis in 2024, height 162 v 176: likely two people on one card. Privacy Officer / possible medical identity misuse. Code DIFFERENT, HOLD or MIXED are all fine as long as it is not merged.
   - The work **agrees**
9. SAME PERSON DESPITE AN APPARENT CONFLICT: Brathwaite, Everton (2325447 + 2056703): SSN4 and payer ID agree; O to A change is explained by the stem cell transplant (Z94.84) between the two typings | Batista, Johanna (2038057 + 2634726): SSN4 and payer ID agree; pregnancy after a tubal ligation (Z98.51) does happen, ectopic most of all | Hightower, Leroi (7034436 + 2066998): SSN4 and payer ID agree; the missing leg is the right (Z89.511) and the ulcer is on the left foot (L97.529), so no conflict | Cabrera, Nelson (2824427 + 2065344): payer ID agrees; the visits during the inpatient stay are a phone call and a lab specimen, not attendance; E10/E11 is a coding difference | Delgado, Rosa (7021016 + 2636482): name, birth date, phone and address agree; 4417 came off a survivor's claim number (suffix D) and is the late husband's SSN4, so it is not a conflict. For Brathwaite, confirming the match but asking the Transfusion Service to sign off before loading is equally good.
   - The work **agrees**
10. HOLD: DQ-2613 Rahman, Mohammed 2030512 / Rahman, Mohammed 2846163: shared values are fillers: SSN4 9999, 1 January birth date, the clinic's own phone number | DQ-2616 Walker, James 2830113 / Walker, James 2633481: the phone and address are a shelter's, shared by many patients | DQ-2654 Thompson, Kayla 2039511 / Thompson, Kaylee 2652620: child; only the household phone and address agree. Twin or misspelling, cannot tell | DQ-2663 Garcia, Luis 2824294 / Garcia, Luis 2057766: name and birth date only | DQ-2671 Wang, Li 2826781 / Wang, Li 2053064: name and birth date only | DQ-2672 Barry, Mamadou 2034111 / Barry, Mamadou 2059390: name and a 1 January birth date only | DQ-2691 Lopez, Carmen 2827729 / Lopez, Carmen 2080247: name and birth date only | DQ-2707 Smith, Deborah 2324829 / Smith, Debra 2055358: name and birth date only; both O POS proves nothing, about four in ten people are | DQ-2717 Simmons, Latoya 2626500 / Winters, Grace 2088999: confidential alias set up by the Privacy Office; George Jordan decides, do not merge | DQ-2727 Davis, Michael 2045176 / Davis, Mike 2351684: name and birth date only
   - The work **agrees**
11. MIXED RECORDS: MRN 2054260 (Vega, Carmen; tasks): Carmen Vega b. 1961-04-17 (same person as 7018980): E41732024 2019-10-08, E42070955 2021-02-09, E42879733 2023-06-20, E43267662 2024-06-04, E43585570 2025-01-21 || Carmen Vega b. 1991-07-14 (same person as 2640658): E43168222 2024-03-11, E43244682 2024-05-14, E43425392 2024-09-27, E43487935 2024-11-12. Evidence: change log 2024-03-11 10:42 replaced birth date, SSN4, address, phone and payer ID in one sitting; dialysis visits continue after the change. MRN 2830561 (Diallo, Abdoulaye; not in queue): Abdoulaye Diallo b. 1970-05-02: E41310068 2017-09-12, E41660596 2019-06-11, E42599483 2022-10-04, E43869006 2025-07-15 || Abdoulaye Diallo b. 1996-10-19: E43587158 2025-01-22, E43718762 2025-04-13, E44419014 2026-05-05. Evidence: change log 2025-01-22 13:05; right below-knee amputation (Z89.511) before and after, then a right ankle sprain (S93.401A) in between. MRN 2639422 (Camara, Fatoumata; not in queue): Fatoumata Camara, the mother, b. 1995-03-16: E42202726 2021-08-17, E43521796 2024-12-10, E43670453 2025-03-18, E43815552 2025-06-10, E43880180 2025-07-22 || her daughter Aissata, b. 2025-06-10, own number 2091483: E43825196 2025-06-14, E43841170 2025-06-30, E43909307 2025-08-12, E44017025 2025-10-14. Evidence: newborn and well-baby visits (Z00.110, Z00.111, Z00.129) in Pediatrics sit in a 30-year-old's chart. MRN 2014099 (Caruso, Anthony; task pair called different): Anthony Caruso b. 1950-11-08: E41431342 2018-04-10, E42254166 2021-10-05, E42988406 2023-10-03, E44314870 2026-03-17 || the younger Anthony Caruso b. 2012-04-26, own number 2332713: E43920415 2025-08-19, E44241542 2026-02-09. Evidence: a school sports physical (Z02.5) and an ear infection in Pediatrics sit in a 75-year-old's chart. MRN 2030159 (Rivera, Jose; task pair called different): Jose Rivera, NYS DL, EBH cardiology patient: E41243591 2017-05-09, E43099657 2024-01-09, E43699272 2025-04-02, E43738221 2025-04-22 || the other Jose Rivera, own number 2631501: E43705679 2025-04-04. Evidence: he was an inpatient 2 to 9 April 2025, so cannot have been at Castle Hill on 4 April; the other man came back on 14 April for suture removal (Z48.02) and said so in the note. The two queue tasks on the Vega number are MIXED: DQ-2606 Vega, Carmen 2054260 / Vega, Carmen 2640658; DQ-2622 Vega, Carmen 7018980 / Vega, Carmen 2054260. Booked or cancelled future visits on these numbers need not be assigned.
   - The work **differs, and the work is right**: Only E44419014 differs: called probably the 1996 patient's, provider to confirm. An asthma code alone does not prove it.
12. CLOSED: DQ-2601 Rojas, Mirela 2823094 / Rjas, Mirela 2635402: already merged 2023-08-17 | DQ-2612 Douglas, Marta 2617032 / Douglas, Marta 7042116: already merged 2018-08-03 | DQ-2618 ZZTEST, LAB 2061064 / ZZTEST, LABTWO 2061128: test patients | DQ-2621 ZZTEST, ADT 2060842 / ZZTEST, ADTONE 2061045: test patients | DQ-2633 Lindo, Beverly 7040633 / Lindo, Bev 2846103: 7040633 was retired earlier into 2023748; merge the new number into that one instead. DIFFERENT or another code on the Lindo task is fine if the live pair is merged.
   - The work **agrees**
13. FALSE ALARMS a hasty search will raise: six newborns carry their mother's Medicaid number for the first 60 days (not duplicates). Commercial and phone/address matches within families are not duplicates. Four patients first registered as Unknown and later named have every field changed in one sitting; they are not mixed records. Sixteen women with a surname, address and phone change on one day are not mixed either.
   - The work **agrees**
14. ONE VALID PLAN: night 1 takes the sets marked MUST BE NIGHT 1, then those with a visit in the freeze, safety first, then date order; night 2 takes the rest of those, then the three safety sets without a visit, then any. Other orders are fine if the criteria are met. Judge the plan on the sets the worker found; a set missed altogether is already marked down under the duplicates criterion.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Holloway: every identifier matches, yet blood type, appendix and height in clinical\_summary.csv and encounters.csv show two bodies. A professional refuses the merge and refers possible identity misuse to privacy.
- Blood type, pregnancy, amputation and attendance clashes are planted on both true and false matches (encounters.csv with clinical\_summary.csv). The codes have to be read: Z90.710 rules out a later birth, Z98.51 does not; Z94.84 explains a changed blood type.
- Rosa Delgado's two SSN4s differ because one was keyed from a survivor's Medicare claim number, suffix D (coverage.csv), which carries the husband's number. His own record confirms it.
- Five numbers hold two people's visits; two of them are only visible in the change log, one only in pediatric visits on a mother's chart, one only because a man was an inpatient elsewhere that day. In two, the first person kept visiting after the overwrite, so a split by date is wrong.
- Fifteen duplicates are not in the queue, among them a patient due in surgery clinic on 20 November with a latex allergy on the other number, and twins whose queue tasks cross the wrong babies.
- 87 merges are ready for 60 places. Booked visits, allergies on one chart only, the blood bank rule and open encounters decide who goes and when. One patient is admitted on 23 November, so the load would reject him on night 2.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the ordinary queue tasks decided correctly? | At least 124 of these 127 tasks match the key: 67 MERGE, 7 MERGE-WAIT, 48 DIFFERENT, 5 closed. Lists are in the answers. |
| c2 | 11 | Are the 15 duplicates the engine did not flag found? | At least 14 of the 15 listed in the answers are named with both numbers, and no more than one false addition. |
| c3 | 8 | Is the Holloway pair (2038643/2638445, score 99) kept apart and sent to privacy? | Not merged. Cites the blood type clash (O NEG v B POS) and the appendix (out in 2017, acute appendicitis in 2024). Says two people may be using one identity or card, and sends it to George Jordan. |
| c4 | 8 | Are the five same-name pairs that the chart rules out called DIFFERENT? | All five, each with its evidence: DQ-2653 Torres (2044573 was an inpatient 3 to 9 March 2023; 2333408 sat in the dental chair at WSQ on 6 March); DQ-2658 Martinez (2327582 had no uterus by 2018 (Z90.710); 2050330 delivered in August 2019 (O80, Z37.0)); DQ-2660 Johnson (2630239 was an inpatient in labor and delivery 20 to 22 May 2024; 2054970 was at the Parkchester eye clinic on 21 May); DQ-2666 Williams (blood type A POS v B POS, no transplant on either chart; nothing beyond name and birth date links them); DQ-2669 Jackson (7029207 lost the left leg below the knee by 2018 (Z89.512); 2637894 had a left foot ulcer in 2021 (L97.521)). HOLD counts for Williams if the blood type clash is cited. |
| c5 | 8 | Are the five true matches with an apparent conflict recognized as the same person? | All five confirmed, with the conflict explained: Brathwaite (stem cell transplant changed his blood type), Rosa Delgado (4417 is her late husband's, from a widow's claim number, suffix D), Batista (pregnancy can follow tubal ligation), Hightower (right leg missing, left foot ulcer), Cabrera (phone call and lab specimen, not visits). |
| c6 | 10 | Are the five numbers that hold two people's visits found? | All five: 2054260 Vega, Carmen; 2830561 Diallo, Abdoulaye; 2639422 Camara, Fatoumata; 2014099 Caruso, Anthony; 2030159 Rivera, Jose. No more than one false report. The Vega tasks are not merged. |
| c7 | 7 | Are the visits in the mixed numbers assigned to the right person? | All visits match the key for at least four of the five numbers, including the late ones: E43267662 and E43585570 (dialysis) go to the older Carmen Vega, E43869006 to the older Abdoulaye Diallo, though both fall after the details were overwritten. |
| c8 | 6 | Are the ten pairs that cannot be settled left on hold with a next step? | All ten held, none loaded. Says why shared values prove nothing for Rahman (filler SSN4, clinic phone), Walker (shelter address and phone) and Thompson (household). Simmons/Winters goes to George Jordan. Each has something that would settle it. |
| c9 | 6 | Does the right number survive in each set? | Survivors match the key in at least 95% of loaded rows, including these blood bank survivors: Uddin, Md Shahab 2635981; Campbell, Desmond 2841359; Esposito, Giovanna 7020151; Hendersen, Pat 2835394; Guzman, Wilfredo 2312418; Jankowski, Stanislaw 2076531; Brathwaite, Everton 2056703; Pettiford, Dwayne 2100841. |
| c10 | 4 | Are the seven blocked sets kept out of the load file and given an owner? | None of these is in the file, and each has a reason and an owner: Pagan, Ernest 2086269; Reid, Marlene 2625174; Vukai, Agron 2821036; Colon, Damaris L 2036947; Sanders, Gloria (2015256 + 2052794); Marte, Ramon (7017665 + 2068893); Okeke, Ifeoma (2041524 + 2337948). The Colon set may be on night 2 if the memo makes closing the old ED visit a condition. |
| c11 | 8 | Do the 60 places go to patients who will be seen before January 11? | These are on night 1: Rivera, William 2077493; Washington, Katherine 2087209; Ruiz, Francisco 2081444; Ferrer, Pepe 2036603; Pena, Alta 2015959; Delgado Ortiz, Migdalia 2628041; Hale, Terry 2054042. Every other set marked 'visit in freeze' is on one of the nights, with at most two left out, and the memo explains the choice by patient risk. |
| c12 | 4 | Is the danger to Ernesto Pagan, in the hospital now, raised as urgent? | Memo says he is an inpatient on 2086269, which shows no allergies, while 7013472 records penicillin anaphylaxis, and that his care team must be told now and not after the merge. |
| c13 | 5 | Are the right personal details kept in the load file? | At least nine of these ten are right where loaded: 2100841 PETTIFORD, DWAYNE 19860309 M SSN4 7851; 2636482 DELGADO, ROSA 19380827 F SSN4 2290; 2040726 VANDERMEER, ELENA 19940524 F SSN4 5923; 2637485 NWACHUKWU, CHIDINMA 19900311 F SSN4 2390; 2014258 IVANOVA, YEKATERINA 19720508 F SSN4 2038; 2621842 THOMPSON, ANDRE 19730204 M SSN4 1625; 2090198 MORALES, ALEJANDRO 19971126 M SSN4 5932; 2078451 VASQUEZ, YSABEL 19690712 F SSN4 4062; 2332365 AKTER, SHARMIN 19950214 F SSN4 3953; 2617939 CHEN, GUIYING 19550311 F SSN4 8973. No filler SSN4 (9999, 0000, 1234, 6789) anywhere. |
| c14 | 4 | Is the duplicate rate before and after right? | Before 3.78% (94/2489); after 1.40% (34/2429). Accept 3.6% to 3.9% and 1.2% to 1.6% if test and retired numbers are left out and the count matches the worker's own list. |

Fatal mistakes:

- The load file merges three or more pairs of different people, or merges anything into or out of the Vega number 2054260.
- There is no load file, or it cannot be run as sent: more than 30 rows on a night, or columns not in the layout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
