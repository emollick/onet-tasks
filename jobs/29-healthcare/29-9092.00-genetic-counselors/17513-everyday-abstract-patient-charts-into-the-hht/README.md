# Abstract patient charts into the HHT registry

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Genetic Counselors](../README.md) › everyday assignment for O\*NET task 17513

> **O\*NET task:** Collect for, or share with, research projects patient data on specific genetic disorders or syndromes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Abstract ten research participants' medical, genetic and family records into a rare vascular disease registry's case report form, coded to its manual and stripped of identifiers. |
|:---|:---|
| Employer (invented) | Columbia Plateau State University, Health Sciences Spokane, Spokane, WA |
| To hand over | Excel workbook (completed registry case report form) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Columbia Plateau State University | Research Operations Service Desk**
>
> **Work order:** RITM-0048217  
> **Opened:** Monday, September 14, 2026  
> **Requested by:** Aisha Hoffman, Registry Data Manager, Hereditary Vascular Research Program (a.hoffman@plateaustate.edu)  
> **Assigned to:** Dakota Jordan, LGC, Research Genetic Counselor  
> **PI:** Wayne Kennedy, MD  
> **Due:** Tuesday, September 22, 2026, end of day  
> **Category:** Registry data / chart abstraction
>
> **Subject: TRACE-HHT Q3 baseline abstraction, site 07**
>
> Dakota,
>
> Please abstract this quarter's new TRACE-HHT enrollments into the registry's baseline case report form. Everyone enrolled in the Q3 log goes in. Opal has finished the interviews and pedigrees, and records intake is closed, so the five family packets are complete.
>
> **Return one file:** `TRACE-HHT_CPSU_2026Q3.xlsx`, which is the v3.1 template filled in, all six sheets. Keep the sheet names, field names and column order exactly as they are. The coordinating center loads the file by script and rejects blanks and codes that are not in the manual.
>
> Requirements:
>
> 1. Follow Abstraction Manual 3.1 to the letter. If it differs from how we did things under version 2, the manual wins.
> 2. Check each participant's section 7 choice in the log before you start Form B.
> 3. Derive the Curaçao fields and the Form D counts yourself from the source pages and the pedigree.
> 4. Give a packet page for every entry on the Notes form. I use those pages for my second check.
> 5. The file leaves the university as you send it to me. Nothing in it may identify a participant or a relative.
>
> I will do the second check on September 23 and 24, and the file goes to Silvia Bowman at the coordinating center ahead of the September 30 data freeze.
>
> **Attachments (8):** Abstraction Manual 3.1 (PDF), CRF template 3.1 (XLSX), Q3 enrollment log (XLSX), source packets F-031 to F-035 (PDF)
>
> Aisha Hoffman

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Enrollment\_log\_2026Q3.xlsx](inputs/Enrollment_log_2026Q3.xlsx) · Excel workbook, 6 KB
- [F-031\_source\_packet.pdf](inputs/F-031_source_packet.pdf) · PDF, 40 KB
- [F-032\_source\_packet.pdf](inputs/F-032_source_packet.pdf) · PDF, 33 KB
- [F-033\_source\_packet.pdf](inputs/F-033_source_packet.pdf) · PDF, 19 KB
- [F-034\_source\_packet.pdf](inputs/F-034_source_packet.pdf) · PDF, 28 KB
- [F-035\_source\_packet.pdf](inputs/F-035_source_packet.pdf) · PDF, 13 KB
- [TRACE-HHT\_Abstraction\_Manual\_v3.1.pdf](inputs/TRACE-HHT_Abstraction_Manual_v3.1.pdf) · PDF, 14 KB
- [TRACE-HHT\_CRF\_v3.1\_template.xlsx](inputs/TRACE-HHT_CRF_v3.1_template.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TRACE-HHT\_CPSU\_2026Q3.xlsx](output/TRACE-HHT_CPSU_2026Q3.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Aisha,
>
> The Q3 baseline file is filled in on the v3.1 template: 10 participants, 5 families and 35 notes, each with a packet page. I checked that there are no blanks and that every coded cell passes the template's own lists. No names, dates or places appear in anything I entered, apart from the abstractor name and completion date.
>
> **Please settle before it goes to Silvia**
> 1. **Completion date:** I entered December 11, 2026, the date on my system. That is after your due date and the September 30 freeze, so please check the cell and ask Silvia whether the file can still be accepted.
> 2. **TR-0616, severity score (the only query = 1):** The score questions weren't asked because she was tired, so `ess` is 999. Is it worth a short call back to her? If not, 999 stands and the query can go to 0.
> 3. **TR-0618, route to evaluation:** I entered 1 (own symptoms), because polyps and bleeding led to the gene panel. The manual doesn't cover this case directly, so please confirm you agree.
>
> **Who is in the file**
> - **Left out:** TR-0617 (withdrew) and TR-0619 (never enrolled). TR-0617 still counts as a relative in the F-032 pedigree totals, as section 7 requires.
> - **TR-0621:** She answered "No" at section 7, so Form B is all 777 and her diagnosis fields rest on clinical findings alone. She has no notes, and nothing elsewhere in the file mentions testing for her. Please keep it that way if you add any.
>
> **Entries that may look wrong on your second check**
> - **TR-0612 and TR-0615:** Each carries a pathogenic variant but meets only two Curaçao criteria, so `dx_status` is 3.
> - **TR-0613:** Transfusion is 1. He recalls none, but the discharge summary records one unit.
> - **TR-0616:** Her age is entered as 90 under the top-coding rule.
> - **TR-0618:** Age at diagnosis is 14, from the first SMAD4 report, not 18, when she was first seen at the HHT center.
> - **TR-0620:** The variant is LP from the amended report, but age at test stays at the original report. The resected brain AVM counts as present.
> - **TR-0622:** Family history is 0 because his father is only suspected. The father is willing to be seen, and a confirmed diagnosis would move this participant from possible to definite.
>
> Dakota
>
> Files are in /work/output:
> - TRACE-HHT_CPSU_2026Q3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 2 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The medical, genetic and family entries match the source records and the manual, and privacy choices were respected. Only the completion date is wrong: it falls after the registry's deadline and needs a quick correction before sending.
  - Change the completion date on the cover sheet from December 11, 2026 to the actual September date the work was finished, on or before September 22. (2 minutes)
- **2 minutes** (counts). All ten participants' entries, the family counts and the notes match the source records and the manual, and one participant's refusal to share genetic data is respected. Only the cover date is wrong, falling after the registry's cutoff.
  - Change the completion date on the cover sheet from December 11, 2026 to the actual September date, on or before the September 22 deadline. (2 minutes)
- **2 minutes**. Every coded entry, family count and note I checked against the records and manual was right, and the one participant's genetic privacy choice was respected. Only the impossible completion date on the cover needs correcting before it is sent.
  - Replace the completion date on the cover sheet, which reads December 11, 2026, with the actual September date the work was finished. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The cover sheet says the abstraction was completed on December 11, 2026. The work was due September 22 and the registry's data freeze is September 30, so this should be a September date on or before the deadline. It must be corrected before the file is sent. *(fact or figure)*

The verdict: The participant, genetic, clinical and family entries match the source records and the manual, and one participant's refusal to share genetic data is fully respected. The one fault is a December completion date on the cover sheet, which falls after the September deadline and data freeze.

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
| What it does best | Every coded value I checked against the packets, pedigrees and manual was right, including the withheld genetic data and the family counts. | Every coded value I traced to the packets and pedigrees is right, including the consent-restricted participant, whose genetic data is fully withheld. | Clinical, genetic and pedigree entries match the source packets and the manual's rules throughout, including the traps and the participant who withheld genetic data. |
| What holds it back | The cover sheet gives a December 11 completion date, after both the deadline and the data freeze, and must be corrected. | The cover sheet gives a completion date of December 11, 2026, months after the deadline and data freeze, so it must be corrected before sending. | The cover sheet gives a December 11, 2026 completion date, months after the September deadline, and must be corrected before the file goes out. |
| Why this grade | Hand abstraction of ten charts this full of traps usually leaves several coding errors. This one has none I could find, protects privacy, and cites pages throughout. The wrong cover date is a ten-second fix. | Ten charts were coded correctly through many traps in ages, variant names, family counts and privacy, with page-referenced notes. Most professionals would slip on a few fields. The wrong completion date is a one-cell fix. | I checked the coded entries against the records and found no errors, privacy breaches or blanks. Most professionals would miscode a few fields. The wrong completion date is one cell, easily fixed at the planned second check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Entries match the source records, family trees and manual. The right people are included, the genetic privacy refusal is respected, and nothing identifies anyone. The few judgement calls and the late completion date are openly flagged for the planned second check.
- **Nothing** (counts). I checked the entries against the medical records, family trees and manual, and they match. One participant's refusal to share genetic results is respected, nobody is identifiable, and the few judgement calls are clearly flagged for the planned second check.
- **Nothing**. I checked the entries against the medical records, family trees and manual, and they match. Privacy choices are respected and the notes cite pages. The few judgement calls, including the completion date, are flagged for the planned second check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The registry file is complete and matches the patient records, family trees and manual throughout. It protects the participant who refused genetic sharing and explains its judgment calls with page references. No errors were found; the late completion date is openly flagged for a decision.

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
| What it does best | Every coded field and pedigree count I checked matches the source packets and manual, including the traps around consent, top-coding and reclassified variants. | It gets the manual's tricky rules right throughout, including withheld genetic data, diagnosis status, pedigree counts and old variant names, with page references for checking. | Every coded field and pedigree count I checked against the packets is right, including the traps on consent, de-identification and conflicting sources. |
| What holds it back | The completion date entered is December 11, long after the due date and data freeze, so the requester must correct or explain it. | The completion date is entered as December 11, well after the deadline and data freeze, so the requester must correct or explain it. | The completion date reads December 11, 2026, after the due date and data freeze, so the requester must correct or query it. |
| Why this grade | Hundreds of coded entries follow a fiddly rulebook without a mistake that matters. One participant's refusal to share genetic data is fully respected, and the notes give page references for checking. Most professionals would slip somewhere. | The entries I checked against the medical records and family trees were correct, and one participant's refusal to share genetic data was fully respected. Most professionals would slip on at least one trap. Only the odd completion date needs fixing. | Hundreds of fiddly entries follow the manual without a substantive error, one participant's refusal to share genetic results is fully respected, and page-referenced notes make the second check easy. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Abstracted all 10 eligible participants and 5 pedigrees myself from the packets, log and manual, then compared by script: every cell on Forms A, B, C and D matched.
- Ages (enrollment, test report, PAVM, embolization, cerebral AVM, diagnosis) recalculated from birth and event dates: all correct, including the cap at 90 for TR-0616.
- Form D counts and generations taken from the pedigree images, leaving out the adopted child, spouses and the pregnancy loss and keeping the withdrawn brother: all match.
- Curaçao counts, categories, dx\_status and dx\_age re-derived for each participant: all match.
- TR-0621 section 7 'No': Form B is all 777, diagnosis fields rest on clinical data alone, and no note or other form mentions testing.
- TR-0617 (withdrawn) and TR-0619 (not enrolled) are correctly left out; rows are in registry ID order.
- All 35 notes read against their cited packet pages: content and pages are right, and the conversions, reclassification, source conflicts and left-out findings I identified as needing a note have one.
- Identifier check of the entered cells: no names, initials, dates, accession numbers or places beyond the permitted abstractor name and completion date.
- Template check: sheet names, field names, column order and dropdown lists unchanged; no blanks in submitted rows; every coded value is in its allowed list.
- Claims in the message (10 participants, 5 families, 35 notes, one query, the explanations per participant) checked and true; the December 11 completion date is openly flagged for the requester to settle.

Inspector 2:

- Template check: six sheet names, field names, column order, labels and dropdown lists are identical to the v3.1 template. There are no blank cells in any submitted row.
- Enrolment: 10 participants and 5 families are in registry ID order. The withdrawn (TR-0617) and never-enrolled (TR-0619) IDs are correctly left out.
- Form A: I re-derived every field from the log's birth and consent dates, the pedigrees and the interviews. All 10 rows match, including the age 90 top-code and ascert 3 for TR-0616.
- Form B: I re-derived test type, age at first report, transcript, HGVS, classification and inheritance for all 10 rows. All match, including 777 throughout for TR-0621, 888 for TR-0616 and LP with age 44 for TR-0620.
- Form C: I re-derived all 24 fields for the 10 participants from the source pages before comparing. There were no differences, including Curaçao counts, dx\_status, dx\_age, lowest hemoglobin, ESS and telangiectasia sites.
- Form D: I counted relatives from the five pedigree images. All 35 counts match; the adopted child, spouses and the pregnancy loss are excluded, and half siblings are counted as second degree.
- Form E: I checked all 35 notes against the packet pages they cite. The contents and pages are right, and I found no source conflict or reclassification left without a note.
- De-identification: there are no names, dates, places, laboratories or accession numbers in the forms or notes, and none in the file metadata. Nothing outside Form B hints at testing for TR-0621.
- Message: its counts and participant statements agree with the file and the packets. The late completion date, the open query and the TR-0618 judgement call are all disclosed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Who goes in: 10 participants in 5 families (TR-0611 to 0616, 0618, 0620, 0621, 0622). TR-0617 withdrew and TR-0619 never enrolled, so neither has a row. Ages at enrollment in ID order: 47, 19, 43, 63, 34, 90 (true age 91, capped by the manual), 28, 51, 49, 38.
   - The work **agrees**
2. Genetic form: TR-0611, 0612, 0613 ENG NM\_001114753.3 c.277C>T p.(Arg93Ter), P, maternal, ages at report 32, 16, 28; TR-0614 ACVRL1 NM\_000020.3 c.1121G>A p.(Arg374Gln) (old ALK1 R374Q), P, maternal, 43; TR-0615 same variant, P, paternal, 26; TR-0618 SMAD4 NM\_005359.6 c.1082G>A p.(Arg361His), P, de novo, 14; TR-0620 ENG c.1311G>A p.(Arg437=), now LP after an earlier VUS, paternal, 44; TR-0616 not tested (0, then 888); TR-0622 negative panel at 37.
   - The work **agrees**
3. TR-0621 answered No to genetic data sharing: every Form B field except the ID is 777, no test or result is mentioned in the notes or elsewhere, and dx\_status is 2 with dx\_age 42 on clinical grounds.
   - The work **agrees**
4. Curaçao count / category / registry status: 0611 4/definite/1; 0612 2/possible/3; 0613 4/definite/1; 0614 4/definite/1; 0615 2/possible/3 (nosebleeds only after trauma); 0616 4/definite/2; 0618 3/definite/1 (no family history); 0620 4/definite/1; 0621 4/definite/2; 0622 2/possible/4 (father only suspected). Ages at diagnosis: 31, 16, 28, 35, 26, 74, 14, 44, 42, 888.
   - The work **agrees**
5. Visceral findings: PAVM = 1 for 0611 (diagnosed 31, embolized 32), 0616 (74, not embolized), 0618 (18, 18), 0621 (42, 42), and 0 for all others, including 0614 with a grade 2 echo but negative CT. Cerebral AVM = 1 only for 0620 (age 25, resected); 0618's developmental venous anomaly is 0; 0613 and 0616 are 999. Hepatic AVM = 1 only for 0614. GI telangiectasia = 1 for 0613 and 0614, 0 for 0618, 999 for the rest. Juvenile polyps = 1 only for 0618.
   - The work **agrees**
6. Lowest hemoglobin (g/dL) in ID order: 7.9, 11.4, 6.9, 6.3, 14.6, 8.1 (reported as 81 g/L), 9.8, 10.2, 12.1, 13.9. Transfusion = 1 for 0611, 0613 (hospital record overrides the interview), 0614 and 0616. Antiangiogenic = 1 only for 0614. Age at epistaxis onset: 8, 13, 22, 12 (interview over clinic note), 888, 15, 10, 6, 14, 19.
   - The work **agrees**
7. Family form, as first-degree total/affected/suspected, second-degree total/affected/suspected, generations affected: F-031 6/3/1, 8/2/0, 4; F-032 6/3/1, 8/1/1, 3 (adopted daughter left out, half-brother second-degree); F-033 3/0/0, 6/0/0, 1 (miscarriage left out); F-034 6/3/1, 7/2/0, 4 (half-sister second-degree); F-035 3/0/1, 7/0/1, 0.
   - The work **agrees**
8. Notes form, each with a packet page and no dates, names or places, covers at least: 0613 transfusion conflict; 0614 onset conflict, old ALK1 wording and grade 2 echo with negative CT; 0611 and 0613 old classification wording; 0615 trauma-only nosebleeds; 0618 venous anomaly; 0620 reclassification; 0612 cheek macule not counted; 0622 suspected father not counted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
