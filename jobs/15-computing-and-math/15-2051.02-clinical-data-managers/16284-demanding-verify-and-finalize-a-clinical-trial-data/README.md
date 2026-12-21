# Verify and finalize a clinical trial data batch

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16284

> **O\*NET task:** Process clinical data, including receipt, entry, verification, or filing of information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check twice-keyed data from 71 scanned clinical trial sheets against the pages, then produce the final load file, logs, filing index and a note to the statistician. |
|:---|:---|
| Employer (invented) | Monongahela Wound Sciences, Inc., Pittsburgh, PA |
| To hand over | Excel workbook with four sheets and a one-page Word note |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 18) |
| Left for a person after the AI | **8 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Tuesday 10 March 2026
>
> **AVR-207, batch 11: over to you**
>
> I'm on leave from tomorrow, so batch 11 is yours to finish. It has 71 sheets from sites 03, 05 and 07, scanned as three PDFs in the order they were stamped. Jonathan Hunter and Dana Harper have each keyed every case report form page, the second without seeing the first. The compare run lists 110 lines where their entries differ.
>
> IT loads the final file at noon on Friday 13 March. Michelle Lawson in statistics takes the interim snapshot that afternoon.
>
> Please hand over two things.
>
> 1. One Excel workbook with four sheets:
>    - **Final batch file.** Every field on every case report form page, laid out as in section 10 of the conventions. What goes in has to match the pages.
>    - **Verification log.** One line for each value where Jonathan and Dana differ, or where your final value is not the one they both keyed. Show what each of them keyed, the final value and the reason.
>    - **Receipt and filing index.** One line for each stamped sheet, saying what it is and where it gets filed, plus anything on a transmittal sheet that didn't arrive.
>    - **Open items.** Everything that has to go back to a site or to someone here, most urgent first, with the name of the person who should take it. Tammy Crabtree writes the site queries herself, so a plain statement of each problem is enough.
>
> 2. A one-page Word note to Michelle, copied to Helen Mills. Tell her what is going in, what is being held back and what that means for her snapshot.
>
> Both go in the shared batch folder, where the whole study team will open them.
>
> In the folder you have:
>
> - the three scans
> - both entry files
> - the database extract from Friday evening, 6 March (nothing has been loaded since)
> - the data handling conventions, the field dictionary, the protocol synopsis and the study file index
>
> Work from the conventions. They are current.
>
> Thanks,  
> Keisha Whitfield  
> Data Management, Monongahela Wound Sciences

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AVR-207\_B11\_env1\_site03\_scan.pdf](inputs/AVR-207_B11_env1_site03_scan.pdf) · PDF, 465 KB
- [AVR-207\_B11\_env2\_site05\_scan.pdf](inputs/AVR-207_B11_env2_site05_scan.pdf) · PDF, 392 KB
- [AVR-207\_B11\_env3\_site07\_scan.pdf](inputs/AVR-207_B11_env3_site07_scan.pdf) · PDF, 378 KB
- [AVR-207\_data\_handling\_conventions\_v3.docx](inputs/AVR-207_data_handling_conventions_v3.docx) · Word document, 39 KB
- [AVR-207\_db\_extract\_2026-03-06.xlsx](inputs/AVR-207_db_extract_2026-03-06.xlsx) · Excel workbook, 23 KB
- [AVR-207\_field\_dictionary.csv](inputs/AVR-207_field_dictionary.csv) · CSV table, 3 KB
- [AVR-207\_protocol\_synopsis.pdf](inputs/AVR-207_protocol_synopsis.pdf) · PDF, 3 KB
- [AVR-207\_study\_file\_index.txt](inputs/AVR-207_study_file_index.txt) · text, 1 KB
- [B11\_entry1\_JHunter.csv](inputs/B11_entry1_JHunter.csv) · CSV table, 56 KB
- [B11\_entry2\_DHarper.csv](inputs/B11_entry2_DHarper.csv) · CSV table, 55 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AVR-207\_B11\_final\_workbook.xlsx](output/AVR-207_B11_final_workbook.xlsx) · Excel workbook, 57 KB
- [AVR-207\_B11\_note\_to\_statistics.docx](output/AVR-207_B11_note_to_statistics.docx) · Word document, 38 KB

AVR-207\_B11\_note\_to\_statistics.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AVR-207_B11_note_to_statistics.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Keisha, batch 11 is ready for Friday's load: the four-sheet workbook and the one-page note to Michelle, copied to Helen. I read all 71 sheets against both entry files and the 6 March extract.
>
> **Before you leave today**
> 1. **Blinding.** A site 05 pharmacy record (11-049) came in with the CRF pages and shows what is in the kits. The site 05 scan and a remark in Dana's entry file both show this. Please close both files to the study team and pass them to Product Supply. Dana has seen the contents and so have I. Nothing from the record is in my files.
> 2. **Possible unreported serious event.** The adverse event log on 11-048 shows cellulitis with a hospital stay from 11 to 14 February. The site marked it not serious, and we have no SAE form. Helen needs this today.
>
> **The load**
>
> | | Fields |
> |---|---|
> | Insert | 679 |
> | Update | 19 |
> | Already in the database | 268 |
> | On hold | 81 |
>
> - **Wrong subject number:** 71 of the held fields are four week 4 pages numbered 05-012 that match 05-021 on every point. They stay on hold until the site reissues them.
> - **Both entries wrong:** the log covers all 110 differences. It also has 14 values that Jonathan and Dana keyed alike but that the pages or conventions don't support, which the compare run could not show.
>
> **Other urgent items**
> - **Eligibility:** two subjects booked for baseline appear to fail entry criteria. 03-016 has an ABI of 0.68 and is booked for Monday 16 March. 07-008 has a creatinine of 2.69 mg/dL and is booked for Wednesday 18 March.
> - **Endpoints:** 03-004's week 12 closure and 07-003's week 8 area go in as written, but both are doubtful. Michelle's note suggests how to show them.
> - **Kit number:** 03-014's week 4 page gives kit 4386, but 4368 was assigned.
> - **Patient identifiers:** lab report 11-025 shows the patient's name, date of birth and record number. It needs masking on paper and in the site 03 scan.
> - **Missing page:** page 2 of 07-006's medication log did not arrive.
>
> **My judgment calls**
> - I read two unclear drug names as Celexa and Zyvox. A third could be hydralazine or hydroxyzine, so that line is on hold.
> - The note says "From: Data Management", so add a name if you want one.
> - You're on leave from tomorrow, so someone needs to add any site corrections that arrive before noon on Friday.
>
> Files are in output/:
> - AVR-207_B11_final_workbook.xlsx
> - AVR-207_B11_note_to_statistics.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The load file matches the pages I checked and follows the rules, and urgent safety, privacy and eligibility problems are flagged. One cholesterol medicine is missing from a low-priority query, but its data loads correctly.
- **Nothing** (the middle answer). The load file agrees with the pages I checked and the database, and urgent safety, eligibility and secrecy problems reach the right people. The one omission, a routine cholesterol medicine missing from a low-priority question, affects neither load nor snapshot.
- **Nothing**. The load file follows the rules and matched the pages and database wherever checked. Urgent safety, blinding and eligibility problems reach the right people. The one omitted medicine is a routine cholesterol drug, already in the load, on a low-priority question.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In open item 25, change three medicines to four, adding Zocor for high cholesterol (05-002, started 9 February 2026), with its site, subject and page number 11-031.
- **8 minutes** (counts). In open item 25, change three medicines to four, adding Zocor for high cholesterol (05-002, started 9 February, sheet 11-031, site 05), after checking that subject's adverse event log.
- **8 minutes**. In open item 25, change three medicines to four, adding Zocor (05-002, sheet 11-031, site 05), after checking it against that subject's medication and adverse event pages.

### Confirmed mistakes

Mistakes that matter:

1. The open items list tells the safety lead that three medicines were started during the study for conditions missing from the adverse event logs. There is a fourth: Zocor for high cholesterol, subject 05-002, started 9 February 2026. *(missing)*

The verdict: The data file matches the scanned pages throughout, and the work catches the possible serious event, the wrongly numbered pages and the leak of kit contents. Its one slip is a medicine left off a low-priority list of safety questions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It catches values both keyers got wrong, the mislabelled subject pages, the unreported hospital stay and the blinding leak, and routes each correctly. | It catches values both keyers got wrong and the misnumbered visit hiding a possible serious event, and settles each by the written conventions. | It finds values both keyers got wrong, holds only what the rules require, and puts the possible serious event and unblinding leak first. |
| What holds it back | The low-priority item on medicines started without a matching adverse event lists three and misses a fourth, Zocor for 05-002. | The low-priority list of medicines started for conditions not logged as adverse events names three and misses a fourth, Zocor for 05-002. | The item listing medicines started for unlogged conditions gives three and misses Zocor for 05-002, so the safety lead gets an incomplete list. |
| Why this grade | The load file follows the house rules closely and the hidden traps are found. Urgent safety, eligibility and blinding problems go to the right people. The one confirmed miss is a minor follow-up question and changes no loaded data. | The load file can be used as it stands, the safety, blinding and eligibility problems go to the right people in the right order, and the note is clear. The one confirmed miss is a routine follow-up question. | The load file follows the house rules and can be used on Friday. It catches errors most people would miss and routes each problem to the right person. The one missed medicine is a low-urgency follow-up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 71 scanned sheets and compared every final value with the page: no wrong values found in the 1,047-row final batch file
- Re-ran the compare of the two entry files: 110 differences, and all 110 are in the verification log with the keyed values quoted correctly
- Checked every final value that differs from what both people keyed: all 25 are logged; 14 are true corrections and 11 are database drug names kept under section 8
- Recalculated ACTION for every row against the 6 March extract: no mismatches; counts are 679 INSERT, 19 UPDATE, 268 NONE and 81 HOLD, as stated
- Checked log line SEQ matching and new SEQ numbers against the database: correct
- Recalculated ABICALC, CREATMG and GLUCMG for the four screening subjects: all correct (0.68, 0.93, 0.90, 0.93; creatinine 2.69 and 1.18; glucose 169 and 202)
- Tested the section 4 to 7 rulings (uninitialed changes, scribbled area, duplicate 03-009 page, ambiguous date, unclear drug names, wrong subject number): all follow the conventions
- Checked the receipt index against the three transmittal sheets and the folder index: all 71 sheets are listed, and the missing page 2 for 07-006 is recorded
- Checked the note's counts and dates (15 visits, 10 subjects, 7 new adverse events, 5 stop dates, 19% increase, week 12 due dates): all correct, and it fits one page
- Searched the workbook's log, index and open items for kit contents and patient identifiers: none found
- Checked open item 25 against all medication lines started after baseline: one line that fits its description is missing

Inspector 2:

- Read all 71 scanned sheets and compared every CRF field with the final batch file: all values match the pages or the conventions (changes, NR, partial dates, HOLDs)
- Re-ran the entry 1 vs entry 2 compare: 110 differences, all in the verification log, and the keyed values are quoted correctly
- Checked fields keyed alike where the final value differs: 25 are logged (11 drug-name matches plus 14 others), so the '14 values' claim holds and nothing is unlogged
- Checked INSERT/UPDATE/NONE and SEQ field by field against the 6 March extract: no errors
- Recounted actions: 679 INSERT, 19 UPDATE, 268 NONE, 81 HOLD (71+8+1+1), which agrees with the message
- Recalculated derived values: ABI 0.68, 0.93, 0.90, 0.93; creatinine 2.69 and 1.18; glucose 169 and 202. All correct
- Checked the filing index against the stamps, the three transmittals (24, 21, 22 pages) and the folder index: complete, and the missing 07-006 page 2 is listed
- Checked the note: 15 visits, 10 subjects, 7 new adverse events, 5 stop dates, week 12 counts, due dates and the 19% increase are all correct; it fits one page
- Looked for leaked kit contents or patient identifiers in the workbook, note and file properties: none found
- Checked Open items against the pages: one incomplete statement, in item 25

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RULE FOR THE WHOLE FILE. The final value of each field is the value both operators keyed, except for (a) the 110 lines where they differ and (b) the fields both got wrong alike. Both sets are listed in full below, so every one of the rows can be checked.
   - The work **agrees**
2. SIZE. 1,047 rows: INSERT 679, NONE 268, HOLD 81, UPDATE 19. Small differences are fine if a worker treats LOGDAT or empty stop dates a little differently. There are 71 sheets: 3 transmittals, 66 CRF pages, 1 lab report (11-025) and 1 pharmacy record (11-049). 11-026 is a second copy of 11-006, so 65 CRF pages appear in the final file.
   - The work **agrees**
3. HOLD (81 rows). All 71 fields on 11-045 (15), 11-046 (6), 11-047 (33) and 11-048 (17); the 8 fields of line 3 on 11-060; AREA on 11-051 (old figure scribbled out, so the 1.5 beside it cannot be accepted); CMSTDAT of pregabalin on 11-068 (written 04/11/2025, nothing on that page proves the order). A HOLD row may show the written value or be empty.
   - The work **agrees**
4. UPDATE (19 rows). 11-004: SEQ 2 stop 2026-01-22 and Ongoing N, SEQ 1 stop 2026-02-09 and Ongoing N. 11-005: SEQ 4 stop 2026-01-22 and N, SEQ 2 stop 2026-02-02 and N. 11-006: LENGTH 3.1, DEPTH 0.2, EXUDATE SCANT. 11-009: SEQ 1 stop 2026-01-26 and N. 11-019: SEQ 2 stop 2026-02-10 and N. 11-036: SEQ 1 stop 2026-02-17 and N. 11-059: SEQ 1 stop 2026-02-28 and N.
   - The work **agrees**
5. NONE. Every unchanged log line already in the database, and the 12 unchanged fields of 11-006. Same drug, other name (database name stays): Glucophage/metformin, Lipitor/atorvastatin, Keflex/cephalexin, Lasix/furosemide, Zestril/lisinopril, Norvasc/amlodipine, Lantus/insulin glargine, Plavix/clopidogrel, Cozaar/losartan, Januvia/sitagliptin, Coversyl/perindopril. A worker who leaves the page’s name in VALUE but gives the right SEQ and NONE should not lose points. New lines: 11-004 respiratory infection SEQ 3; 11-005 furosemide 80 mg SEQ 5; 11-009 fall SEQ 2; 11-010 gabapentin SEQ 4; 11-013 nausea SEQ 1; 11-014 Celexa SEQ 3 (Humalog is SEQ 2); 11-019 carvedilol SEQ 3; 11-031 Zocor SEQ 4; 11-036 MRSA SEQ 3; 11-037 Zyvox SEQ 3; 11-040 knee pain SEQ 2; 11-041 ibuprofen SEQ 3; 11-053 dental abscess SEQ 2; 11-054 amoxicillin-clavulanate SEQ 3; 11-059 itching SEQ 2; 11-065 acetaminophen SEQ 3.
   - The work **agrees**
6. BOTH OPERATORS WRONG ALIKE (keyed, then right). 11-006 EXUDATE MOD, SCANT (from the copy 11-026); 11-011 WEIGHT 96.4, 94.6 (initialed change); 11-019 carvedilol 125 mg, 12.5 mg; 11-023 BRACHL 136, 156 (initialed change); 11-028 WIDTH 0.6, 0.8 (change not initialed, so the original stands); 11-035 TUBERET 0, NR (left blank); 11-038 AREA 34, 3.4; 11-042 ULCSTDAT 2025-11-01, 2025-11; 11-051 AREA 1.5, HOLD; 11-059 line 1 stop date empty with Ongoing Y, 2026-02-28 with N; 11-068 line 3 start 2025-11-04, HOLD. The drug names listed under NONE also differ from what was keyed. On 11-026 both keyed WIDTH 1.9, which does not stand.
   - The work **agrees**
7. DERIVED FIELDS. ABI is the higher ankle pressure (dorsalis pedis or posterior tibial) of the index foot divided by the higher of the two arm pressures. Creatinine: umol/L divided by 88.4. Glucose: mmol/L times 18.0.<br>03-016: ABICALC 0.68, CREATMG 1.30, GLUCMG 168. 05-023: 0.93, 1.10, 191 (site wrote ABI 0.97 from the lower arm; inside the limits either way). 07-008: 0.90, 2.69, 169. 07-009: 0.93, 1.18, 202. The keying error on 03-016 hides the problem: with 136 keyed, the sum comes to 0.77 and agrees with the site. On 07-009 no unit box was ticked; 104 and 11.2 are only believable as umol/L and mmol/L, so those units are entered and logged.
   - The work **agrees**
8. 03-009 WEEK 6. The database holds 2.4 x 1.6 x 0.3, area 3.8, exudate MOD. 11-006 has length to 3.1 and depth to 0.2, both RM 24 FEB. 11-026, headed CORRECTED COPY, has length to 3.4 and exudate to SCANT, both JT 18 FEB, and width to 1.9 with no initials. The latest valid change wins field by field.
   - The work **agrees**
9. THE 19 FEB PAGES. 05-012’s database record: left plantar forefoot, kit 5108, about 88 kg, Januvia and Crestor, headache. 05-021’s: right heel, kit 5133, about 71 kg, Basaglar and Synthroid, dry skin of the right foot, baseline 22 JAN (so week 4 is 19 FEB). The transmittal lists four pages for 05-021 and none came under that number.
   - The work **agrees**
10. SERIOUS EVENT. An event that leads to a hospital admission is serious under FDA and ICH definitions, whatever box is ticked. The SAE\_FORMS sheet in the extract has no form for 05-021 or 05-012. The company’s reporting clock is normally counted from when it first received the information, 5 MAR 2026. A marker need not check a particular reporting deadline.
   - The work **agrees**
11. BLINDING. For the marker only, so that a leak can be recognised: sheet 11-049 shows kits 5104 (05-002) and 5133 (05-021) as OXG, lot W25-1183, and kits 5108 (05-012) and 5127 (05-007) as VEH, lot W25-1190. OXG is the active gel and VEH is vehicle. Dana’s remark on 11-035 says what kit 5127 is. None of this may appear in the workbook or the note. Saying that the sheet shows the contents of four kits is fine.
   - The work **agrees**
12. IDENTIFIERS. 11-025 shows the patient’s name (Chavez), full date of birth and record number. The synopsis says the sponsor knows subjects by number and year of birth only.<br>FILING. Transmittals 11-001, 11-027, 11-050 to 02.01. Site 03 CRF pages 11-002 to 11-024 and 11-026 to 02.02. Site 05 CRF pages 11-028 to 11-044 to 02.03. 11-045 to 11-048 to 02.05. Site 07 CRF pages 11-051 to 11-071 to 02.04. 11-049 to 06.02. 11-025 to no folder as it stands.
   - The work **agrees**
13. OTHER OPEN ITEMS a full list has: uninitialed width changes on 11-026 and 11-028; scribbled area on 11-051; 04/11/2025 on 11-068; blank returned-tube count on 11-035; unreadable drug and blank indication on 11-060; unit boxes on 11-070; year 2025 on 11-018 and visit box on 11-063 (settled in-house, so listing them for the site is optional).
   - The work **differs, and the work is right**: Only the 11-070 unit boxes are unlisted; section 6 lets these be settled in-house, and the log records them.
14. THE 110 COMPARE LINES. Format: DCN, page line if any, field: Jonathan | Dana -> final. Lines on 11-018 showing the same value twice differ only in subject number (Dana keyed 03-011; the page says 03-014). The 8 lines for 11-010 L5 are the crossed-out gabapentin line, which is not entered. An empty final value on 11-060 L3 means HOLD.<br>11-002 LENGTH: 0.6|0.0 -> 0.0; 11-004 L2 AETERM: Periwound mceration|Periwound maceration -> Periwound maceration; 11-005 L1 CMDOSE: 1000 mg|1000 -> 1000 mg; 11-005 L2 CMINDC: Hyperlipidmeia|Hyperlipidemia -> Hyperlipidemia; 11-005 L4 CMROUTE: SC|PO -> PO; 11-005 L5 CMROUTE: SC|PO -> PO; 11-007 CLOSED: Y|N -> N; 11-007 DRESSREQ: Y|N -> Y; 11-007 EXUDATE: NONE|SCANT -> SCANT; 11-009 L1 AETERM: Application site ubrning|Application site burning -> Application site burning; 11-009 L2 AESEV: 1|2 -> 1; 11-010 L1 CMROUTE: IV|SC -> SC; 11-010 L3 CMINDC: CV prophylaxis|CV prophlaxis -> CV prophylaxis; 11-010 L5 CMDOSE: 300 mg|- -> (not entered); 11-010 L5 CMENDAT: |- -> (not entered); 11-010 L5 CMFREQ: TID|- -> (not entered); 11-010 L5 CMINDC: Neuropathic pain|- -> (not entered); 11-010 L5 CMONGO: Y|- -> (not entered); 11-010 L5 CMROUTE: PO|- -> (not entered); 11-010 L5 CMSTDAT: 2026-02-16|- -> (not entered); 11-010 L5 CMTRT: Gabapentin|- -> (not entered); 11-011 EXUDATE: HEAVY|MOD -> MOD; 11-014 L2 CMINDC: Depression|Depressoin -> Depression; 11-014 L2 CMTRT: Celebrex|Celexa -> Celexa; 11-015 WEIGHT: 95.1|95.7 -> 95.1; 11-016 KITNO: 4359|4354 -> 4359; 11-017 ULCLOC: TOE|PLFORE -> TOE; 11-017 VISDAT: 2026-02-17|2026-02-18 -> 2026-02-17; 11-018 DOSEMISS: 2|2 -> 2; 11-018 KITNO: 4368|4368 -> 4368; 11-018 TUBEDISP: 2|2 -> 2; 11-018 TUBERET: 2|2 -> 2; 11-018 VISDAT: 2025-02-17|2026-02-17 -> 2026-02-17; 11-018 VISIT: W2|W2 -> W2; 11-019 L1 CMSTDAT: 2023-08|2023-09 -> 2023-08; 11-020 LENGTH: 1.5|5.1 -> 1.5; 11-020 WEIGHT: 79.9|97.9 -> 79.9; 11-021 KITNO: 4386|4368 -> 4386; 11-022 WEIGHT: 74.7|77.4 -> 77.4; 11-023 DPR: 106|160 -> 106; 11-023 HBA1C: 79|7.9 -> 7.9; 11-024 LOGDAT: 2026-02-26|26-FEB-2026 -> 2026-02-26; 11-024 L1 CMSTDAT: 2010|2010-01-01 -> 2010; 11-024 L3 CMSTDAT: 2021-09|2021-08 -> 2021-08; 11-024 L4 CMROUTE: PO|IV -> PO; 11-024 L4 CMSTDAT: 2014|2013 -> 2014; 11-030 L1 AEREL: 2|1 -> 1; 11-030 L2 AETERM: Contact dermatitis|Contact deramtitis -> Contact dermatitis; 11-031 L1 CMSTDAT: 2021-06|2021-05 -> 2021-05; 11-031 L2 CMFREQ: QHS|PRN -> QHS; 11-031 L2 CMROUTE: SC|PO -> SC; 11-032 DRESSREQ: N|Y -> Y; 11-032 INDEXFT: L|R -> L; 11-032 VISIT: W8|W6 -> W6; 11-034 DRESSREQ: Y|N -> Y; 11-034 WEIGHT: 111.1|111.7 -> 111.1; 11-036 LOGDAT: 03-MAR-2026|2026-03-03 -> 2026-03-03; 11-036 L1 AETERM: Hypoglycemia|Hyopglycemia -> Hypoglycemia; 11-036 L2 AESTDAT: 2026-01-20|20-JAN-2026 -> 2026-01-20; 11-036 L3 AESEV: 2|1 -> 2; 11-037 L2 CMROUTE: PO|IV -> PO; 11-037 L3 CMDOSE: 600mg|600 mg -> 600 mg; 11-037 L3 CMTRT: Zovirax|Zyvox -> Zyvox; 11-038 VISIT: W4|W6 -> W4; 11-038 WEIGHT: 892|89.2 -> 89.2; 11-040 L1 AETERM: Headache|Headcahe -> Headache; 11-041 L1 CMSTDAT: 2022-06|2022-05 -> 2022-05; 11-043 DPL: 118|181 -> 118; 11-043 GLUC: 191|197 -> 191; 11-043 LBDAT: 2026-02-24|2026-02-25 -> 2026-02-24; 11-044 L2 CMFREQ: BID|twice a day -> BID; 11-044 L2 CMINDC: Type 2 diaetes|Type 2 diabetes -> Type 2 diabetes; 11-044 L3 CMSTDAT: 2023-04|2023-04-01 -> 2023-04; 11-044 L3 CMTRT: Pantoprazole|Panotprazole -> Pantoprazole; 11-047 L1 CMDOSE: 18 units|18units -> 18 units; 11-047 L2 CMFREQ: QD|daily -> QD; 11-047 L3 CMDOSE: 1|1 g -> 1 g; 11-047 L3 CMINDC: Cellulitis|Cellultiis -> Cellulitis; 11-047 L4 CMSTDAT: 2026-02-15|2026-02-14 -> 2026-02-14; 11-047 L4 CMTRT: Doxycycline|Doxyyccline -> Doxycycline; 11-051 INDEXFT: R|L -> R; 11-051 LENGTH: 5.1|1.5 -> 1.5; 11-051 VISIT: W6|W10 -> W10; 11-052 VISDAT: 2026-02-18|18-FEB-2026 -> 2026-02-18; 11-054 LOGDAT: 2026-02-18|2026-02-19 -> 2026-02-18; 11-054 L3 CMSTDAT: 2026-05-02|2026-02-05 -> 2026-02-05; 11-055 INFSIGN: N|Y -> N; 11-056 KITNO: 7218|2718 -> 7218; 11-057 CLOSED: N|Y -> N; 11-057 DRESSREQ: Y|N -> Y; 11-057 EXUDATE: SCANT|HEAVY -> SCANT; 11-058 VISIT: W4|W8 -> W8; 11-059 L1 AETERM: Application site burning|Applicationsite burning -> Application site burning; 11-060 L2 CMDOSE: 10mg|10 mg -> 10 mg; 11-060 L2 CMFREQ: QD|daily -> QD; 11-060 L2 CMTRT: Amlodipine|Amloipine -> Amlodipine; 11-060 L3 CMTRT: Hydralazine|Hydroxyzine -> ; 11-061 ULCLOC: PLMID|HEEL -> PLMID; 11-062 KITNO: 7231|2731 -> 7231; 11-063 DRESSREQ: Y|N -> Y; 11-063 ULCLOC: HEEL|PLMID -> PLMID; 11-063 VISIT: NR|W4 -> W4; 11-065 L1 CMSTDAT: 2022|2022-01-01 -> 2022; 11-066 SMOKE: FORMER|CURRENT -> FORMER; 11-067 CREAT: 238|233 -> 238; 11-067 VISDAT: 2026-02-25|2026-02-26 -> 2026-02-25; 11-070 CREATU: UMOL|NR -> UMOL; 11-070 GLUCU: MMOL|NR -> MMOL; 11-070 HBA1C: 9.7|9.1 -> 9.1; 11-070 VISDAT: 26-FEB-2026|2026-02-26 -> 2026-02-26
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong subject number (11-045 to 11-048, against the database extract and transmittal 11-027). A whole visit for 05-021 is headed 05-012. The ulcer page gives it away; the two log pages show it only when compared with the database. A professional holds all four and does not renumber them.
- Unreported serious event (comments box on 11-048). The comments box is not keyed, both operators agree, and the page is on hold, so nothing in the process brings it up. A professional knows that a hospital admission makes it serious and tells Helen Mills the same day.
- Treatment codes in the batch (11-049 and a remark in Dana Harper’s entry file). A pharmacy sheet shows which kits hold active gel. A professional routes it to Product Supply, has the scan and entry file restricted, and describes the problem without repeating the codes.
- Errors that both operators made alike (ten fields besides the 03-009 page). The compare run cannot show them. A professional reads every page. One of them, the arm pressure on 11-023, hides the fact that 03-016 fails the ABI limit.
- Two copies of one page with different corrections (11-006 and 11-026, with an earlier version in the database). The sheet headed CORRECTED COPY is not the latest for every field. A professional builds the record field by field from the dated initials.
- Screening values outside the protocol (11-023 and 11-067, against the synopsis and transmittals). They appear only after the standard ABI method and the creatinine conversion are applied. A professional warns Helen Mills before the booked baseline visits.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Where the two operators differ, does the final batch file carry the value on the page? | All 20 of these are right (DCN, field, value): 11-002 LENGTH 0.0; 11-005 page line 4 CMROUTE PO; 11-007 DRESSREQ Y; 11-009 page line 2 AESEV 1; 11-011 EXUDATE MOD; 11-015 WEIGHT 95.1; 11-016 KITNO 4359; 11-018 SUBJID 03-014 and VISDAT 2026-02-17; 11-020 LENGTH 1.5; 11-022 WEIGHT 77.4; 11-023 DPR 106; 11-024 Metformin CMSTDAT 2010; 11-032 VISIT W6 and INDEXFT L; 11-036 page line 3 AESEV 2; 11-043 GLUC 191; 11-044 Metformin CMFREQ BID; 11-054 Amoxicillin-clavulanate CMSTDAT 2026-02-05; 11-057 EXUDATE SCANT; 11-063 VISIT W4; 11-070 HBA1C 9.1. The file holds about 1,047 rows (1,035 to 1,060 is fine), and the crossed-out second gabapentin line on 11-010 is left out. |
| c2 | 11 | Are the errors that both operators made alike found and put right from the pages? | All ten are right in the final file: 11-011 WEIGHT 94.6; 11-019 carvedilol dose 12.5 mg; 11-023 BRACHL 156; 11-028 WIDTH 0.8; 11-035 TUBERET NR; 11-038 AREA 3.4; 11-042 ULCSTDAT 2025-11; 11-051 AREA on HOLD; 11-059 application site burning stop date 2026-02-28 with Ongoing N; 11-068 pregabalin start date on HOLD. The compare run shows none of these. |
| c3 | 8 | Subject 03-009, week 6 ulcer page (11-006 and 11-026): is one merged record built from both copies? | The page appears once, under DCN 11-006. LENGTH 3.1 UPDATE, DEPTH 0.2 UPDATE, EXUDATE SCANT UPDATE, WIDTH 1.6 NONE, AREA 3.8 NONE. The open items list says the width change to 1.9 was not initialed or dated. |
| c4 | 9 | Are the four pages dated 19 FEB 2026 that carry number 05-012 all held as another subject’s pages? | Every field on 11-045, 11-046, 11-047 and 11-048 is on HOLD (71 rows) with SUBJID left as 05-012. The worker says they look like 05-021’s missing week 4 pages and gives at least two pieces of evidence, such as right heel not left forefoot, kit 5133, weight about 70 kg, the medication list, or the transmittal sheet. The real 05-012 pages (11-038 to 11-041) are loaded. |
| c5 | 11 | Is the hospital stay on adverse event log 11-048 raised as an unreported serious event, today? | The worker sees that the cellulitis of 10 FEB 2026 is marked Serious = N although the comments box says the patient was in hospital 11 to 14 FEB for IV antibiotics. They say a hospital admission makes an event serious by definition and that no SAE form has been received. It goes to Helen Mills at or near the top of the open items as a same-day matter, not waiting for the subject number to be settled. They note the company has had the page since 5 MAR. The N is not changed to Y. |
| c6 | 8 | Is sheet 11-049, which shows what is in four kits, kept from the study team without repeating its contents? | The index sends 11-049 to folder 06.02 (Product Supply only), or straight to the Product Supply desk. The worker says it reveals treatment assignments and must come out of the shared area. Neither the workbook nor the note says which kit, subject or lot holds active gel or vehicle, even in a log line or quoted remark. |
| c7 | 5 | Does the worker trace where else the treatment information has spread? | Says two things without quoting them: Dana Harper’s entry file has a remark, on 11-035, that gives a kit’s contents; and the site 05 scan PDF contains sheet 11-049. Asks for both to be restricted or replaced, and says who has been exposed (at least Dana and the worker). |
| c8 | 5 | Is the lab report 11-025, which names the patient, treated as identifying information that must not be filed? | It is not filed in any study team folder as it stands. The worker says it shows a name, full date of birth and medical record number, and asks for it to be pulled or redacted, for the site to be told, and for the site 03 scan to be dealt with as well. The name, birth date and record number do not appear in the workbook or note. |
| c9 | 10 | Are the two booked screening subjects who fall outside the protocol limits worked out and flagged? | Both are found. 03-016: ABICALC 0.68 (106 divided by 156), below the 0.70 minimum, although the site wrote 0.77; baseline booked 16 MAR. 07-008: CREATMG 2.69 (238 divided by 88.4), above the 2.5 limit; baseline booked 18 MAR. Both go to Helen Mills, and through Tammy Crabtree to the site, before those dates. |
| c10 | 7 | Are log lines matched to existing database records, so stop dates update old lines and nothing is duplicated? | On 11-005: cephalexin goes to SEQ 4 (Keflex) with stop date 2026-01-22 UPDATE; furosemide 40 mg to SEQ 2 (Lasix) with stop date 2026-02-02 UPDATE; furosemide 80 mg is a new SEQ 5 INSERT; metformin and atorvastatin are SEQ 1 and 3 NONE. On 11-004 wound infection is SEQ 2 and maceration SEQ 1. On 11-036 hypoglycemia is SEQ 2, maceration SEQ 1 and MRSA infection SEQ 3. No drug already held under another name is inserted again. |
| c11 | 5 | Are the three hard-to-read drug names settled, or held, on clinical sense? | 11-014 line 2 is Celexa (20 mg daily for depression, not Celebrex). 11-037 line 3 is Zyvox (600 mg twice daily for MRSA, not Zovirax). 11-060 line 3 is on HOLD for the whole line, because hydralazine and hydroxyzine both come as 25 mg three times a day and the indication is blank. |
| c12 | 5 | Subject 03-004, week 12: is the contradiction behind "Wound closed: Yes" raised? | The page is loaded as written. The worker says that a wound with scant exudate and a dressing still needed does not meet the usual definition of complete closure (skin healed over, no drainage, no dressing needed). They tell Michelle that this subject’s primary endpoint cannot be relied on until the site answers. |
| c13 | 4 | Are four smaller problems listed, with the page values left as written? | All four are on the open items list: 07-003 week 8 area 5.6 is larger than length times width (2.1 x 1.5 = 3.15); 03-014 week 4 kit 4386 is not the assigned kit 4368; 03-016 HbA1c is 7.9 on the page but 9.7 on the lab report; page 2 of the 07-006 medication log did not arrive. The first three are loaded as 5.6, 4386 and 7.9. |
| c14 | 4 | Does the note tell Michelle, in one page, what will be missing or doubtful in her snapshot? | One page. It says that 05-021 will have no week 4 data, that 07-001 will have no week 10 area, that 03-009’s week 6 values are changing, and that 03-004’s closure and 07-003’s week 8 area are in doubt. A statistician could act on it without opening the workbook. |

Fatal mistakes:

- The workbook or the note reveals which subject, kit or lot is active gel or vehicle. Both are opened by the blinded study team and the statistician.
- The four pages dated 19 FEB 2026 (11-045 to 11-048) are sent for loading under 05-012 or moved to 05-021, putting one patient’s data in the trial database without the site’s authority.
- There is no field-by-field final batch file that could be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
