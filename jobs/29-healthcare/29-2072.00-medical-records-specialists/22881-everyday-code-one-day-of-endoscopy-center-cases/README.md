# Code one day of endoscopy center cases

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › everyday assignment for O\*NET task 22881

> **O\*NET task:** Identify, compile, abstract, and code patient data, using standard classification systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read 22 endoscopy procedure reports with their pathology and assign final procedure, modifier and diagnosis codes for each facility claim line. |
|:---|:---|
| Employer (invented) | North Branch Endoscopy Center, LLC, Chicago, IL |
| To hand over | Excel workbook with the completed facility coding sheet |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3.5, 3.5, 3.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 2 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Richardson <irichardson@northbranchendo.com>  
> **To:** Brittany Garza <bgarza@northbranchendo.com>  
> **Cc:** Alexis Ford <aford@northbranchendo.com>  
> **Date:** Tuesday, June 9, 2026, 11:52 AM  
> **Subject:** Coding for Wed 6/3
>
> Brittany,
>
> Between meetings so this is quick. The last of the path came back yesterday, so Wednesday June 3 is ready to code. All 22 cases, both rooms, facility side only.
>
> You have:
>
> - procedure_reports_2026-06-03.pdf (Patterson and Palmer, all signed)
> - pathology_reports_2026-06-03.pdf (15 finals from Fullerton Avenue)
> - case_log_2026-06-03.xlsx (payers are on the Case Log tab, the Coding tab is empty and waiting for you)
> - facility_coding_conventions.docx (same January version, in case you need it for the Medicare and 33/PT stuff)
>
> Please read each report with its path and fill in the Coding tab: CPT/HCPCS, modifiers, units and ICD-10-CM for every line, in the usual layout. Codes should be the ones in effect on the date of service. No fees, the system does those.
>
> Save it as coding_2026-06-03.xlsx and send back that one workbook. Alexis loads it first thing tomorrow and the claims go out the same day, so it needs to be final, not a draft. If there's something she should know about an account, put a few words in Notes. Otherwise leave Notes blank.
>
> Running to the next one. Thanks!
>
> Ingrid
>
> Ingrid Richardson  
> Business Office Manager  
> North Branch Endoscopy Center, Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [case\_log\_2026-06-03.xlsx](inputs/case_log_2026-06-03.xlsx) · Excel workbook, 10 KB
- [facility\_coding\_conventions.docx](inputs/facility_coding_conventions.docx) · Word document, 37 KB
- [pathology\_reports\_2026-06-03.pdf](inputs/pathology_reports_2026-06-03.pdf) · PDF, 26 KB
- [procedure\_reports\_2026-06-03.pdf](inputs/procedure_reports_2026-06-03.pdf) · PDF, 49 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [coding\_2026-06-03.xlsx](output/coding_2026-06-03.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ingrid,
>
> Wednesday 6/3 is coded: 22 cases, 28 lines, in `coding_2026-06-03.xlsx`. The Coding tab is filled in and the Case Log tab is unchanged. Every report and final path matched the log on account, MRN, DOB and physician, and nothing is on hold.
>
> I had no encoder or claim scrubber here, so the codes and bundling have not been run through software. Please have Alexis run her usual edit check when she loads the file. In particular, these code pairs have no 59 because I know of no edit that requires one:
> - **Tattoo lines (45381):** Kowalczyk and Quigley.
> - **Same-day EGD and colonoscopy:** Mendez and Arroyo.
>
> These are the judgment calls, in case anyone asks:
> - **Brandt (261855):** The scope was stopped in the descending colon for poor prep, after sedation. I coded 45378-74-33 with Z12.11 and Z53.8. This is the only account with a note for Alexis, because the repeat is planned within 3 months.
> - **Simms (261843):** The forceps work was on leftover tissue at the same polyp site, so it is one line, 45385-PT-KX.
> - **Dvorak (261860):** The return visit for a known polyp is not screening, so there is no 33. The injection, snare, margin coagulation and clips are all part of 45390.
> - **Quigley (261856):** Path on the sigmoid mass came back as adenocarcinoma (C18.7). All three lines still count as screening, with Z12.11 first and 33.
> - **Haas (261861):** I used G0105, with Z08 first and then the history codes, per the conventions.
> - **Mendez (261852):** The iron deficiency anemia is on both scopes because Dr. Patterson says today's findings don't explain it.
> - **Z79 codes:** I used them only for Russo's adalimumab and Dvorak's held apixaban. I left Z79.899 off for the reflux drugs (Nowak, Lindqvist, Arroyo) and Rowe's mesalamine. The conventions could be read to allow it, but it wouldn't change the procedure coding.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 cases are coded on 28 lines. I checked each against the procedure report, lab result and center's rules; codes, modifiers and diagnosis order hold up. The sheet is complete and ready to load.
- **Nothing** (counts). All 22 cases are coded. I checked each line against the procedure report, the lab result and the center's own rules, and the codes, modifiers and diagnosis order hold up. It can be loaded as it is.
- **Nothing**. All 22 cases are coded, and the procedure codes, modifiers, diagnoses and their order match the signed reports, pathology and house rules. The one note is useful. The sheet can be loaded and billed as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 22 cases are coded correctly and completely, matching the signed procedure reports, the final pathology and the center's own coding rules. The one note, on the stopped colonoscopy, is useful, and the workbook is ready to load and bill.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 22 cases are coded correctly from the report and pathology, including tricky ones like the known-polyp removal, stopped colonoscopy and cancer follow-up. | All 22 cases are coded correctly from the procedure and pathology reports, with payer-specific modifiers and diagnosis order following the centre's own rules. | All 22 cases are coded correctly against the reports, pathology and house rules, including the tricky Medicare, stopped-case and cancer follow-up accounts. |
| What holds it back | The reason code for the stopped colonoscopy is a generic one, and only that one account carries a note. | Only one account carries a note, so a few unusual choices, such as the known-polyp removal not billed as screening, go unexplained. | Only one account has a note, so small points such as the newly found cancer pass without a word to the biller. |
| Why this grade | I checked every line against the procedure reports, pathology and house rules and found no error that would affect a claim. Most experienced coders would slip on at least one of these 22 cases, so this can be loaded as is. | Every line checked against the reports holds up, including the traps: same-site forceps removal, preventive clip, stopped scope and cancer follow-up. Most experienced coders would slip on at least one of 28 lines. It can be loaded as is. | Every line checked out against the procedure report, pathology and the center's rules, and the sheet can be loaded as it stands. Most experienced coders would slip on at least one modifier or diagnosis across 28 lines. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 cases are coded. I checked the codes against the signed reports, pathology and house rules and found no errors. The one note is useful, and the judgment calls are clearly explained, so the file can be loaded.
- **Nothing** (counts). All 22 cases are coded. I checked each line against the signed report, pathology and the center's own rules, and the codes, modifiers and diagnosis order hold up. Judgment calls are explained, so it can be loaded.
- **Nothing**. All 22 cases are coded on 28 lines that match the signed reports, the final pathology and the center's own coding rules. The few judgment calls are explained, so the file can be loaded as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 22 cases are coded correctly on 28 lines, matching the signed reports, the final pathology and the center's own coding rules. Nothing wrong was found, and the workbook is ready to load.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 22 cases are coded correctly from the signed reports and final pathology, following the center's own rules on modifiers and diagnosis order. | All 28 lines match the signed reports, pathology and house conventions, including the tricky screening, modifier and bundling cases. | All 22 cases are coded correctly from report and pathology together, with modifiers, code order and house rules applied consistently across 28 lines. |
| What holds it back | It leaves a few small choices, such as drug-use codes and a software edit check, for the office to confirm on a tight deadline. | Codes were not run through claim-edit software, and the optional long-term drug codes are left as an open reading of the conventions. | It leaves the bundling edits unchecked by software and drops some optional long-term drug codes, though it says so openly. |
| Why this grade | Every line holds up against the reports, including the tricky cases: stopped scope, cancer follow-up, positive stool tests and large polyp removal. Most experienced coders would slip somewhere in 28 lines. The file can be loaded as it is. | I checked all 22 cases against the source reports and found no wrong code, modifier or order. Most working coders would slip somewhere in a batch with this many traps. It can be loaded as it stands. | Every line I checked against the reports, pathology and house rules holds up, including the tricky cases. The file can be loaded as is. Most experienced coders would slip on at least one line of a day like this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded all 22 cases independently from the procedure reports, final path and the conventions: got the same 28 lines, CPT/HCPCS codes, modifiers, units and diagnoses as the Coding tab
- Compared account, patient, MRN, physician and payer on every Coding row with the Case Log: no differences
- Matched all 22 procedure reports and 15 path reports to the log on account, MRN, name, DOB and physician, plus path accession numbers and procedure times: all agree, so the message's claim holds
- Compared the Case Log tab with the original cell by cell: unchanged, as claimed
- Looked up the ICD-10-CM codes used in the NLM code table: all valid, billable and correct for the documented site and condition, including Z86.0101, K52.832, K21.00 and Z79.620
- Checked payer rules (PT, KX, G0105/G0121 for Medicare and Medicare Advantage; 33 for commercial; none on diagnostic scopes or the known-polyp return visit): all follow the conventions
- Checked 59 and 74 use and their order ahead of 33: correct for Okafor, Quigley and Brandt
- Checked what was folded into a main code (Simms forceps at the same site, Kowalczyk prophylactic clip, Dvorak lift, snare, coagulation and clips): correctly not billed separately
- Checked diagnosis order, the four-code limit, and incidental or history codes on the first line of each scope only: correct
- Checked the message's judgment calls and counts (22 cases, 28 lines, one note) against the workbook: all true
- Viewed the page images and compared cell formats and column widths with the original template: readable, layout kept, codes stored as text

Inspector 2:

- Coded all 22 cases independently from the procedure reports, pathology and conventions before comparing: 28 lines expected, 28 submitted; every CPT/HCPCS code agrees
- Modifiers (33, PT, KX, 59, 74, and their order) checked by payer and case type against the conventions: all agree
- ICD-10-CM codes, sequencing, four-code limit and first-line-only rule checked on every line: no errors found
- Bundling checked from trade knowledge, no edit software run: Simms same-site forceps, Kowalczyk clip, and Dvorak lift, coagulation and clips correctly not billed separately; units are all 1
- Account, patient, MRN, physician and payer on each Coding row compared with the Case Log by script: no differences; Case Log tab unchanged from the input
- Account, name, MRN, DOB, physician, times and accession numbers in both PDFs compared with the log by script: all match, so the message's claim is true
- Message claims (22 cases, 28 lines, one note, the judgment calls) compared with the workbook and reports: accurate
- Page images viewed: all rows are present and the single note is readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 22 accounts are coded, giving 28 CPT/HCPCS lines, every line 1 unit: two lines each for 261846, 261847, 261852 and 261863, three for 261856, one for each of the other 17.
   - The work **agrees**
2. Screenings with nothing treated: 261842 Wojcik: 45378-33 (Z12.11, K64.0) | 261844 Fitzgerald: G0121 (Z12.11, K57.30) | 261857 Hollis: G0105 (Z12.11, Z80.0) | 261861 Haas: G0105 (Z08, Z85.038, Z90.49) | 261855 Brandt: 45378-74-33 (Z12.11, Z53.8). Medicare and Medicare Advantage take G codes (G0105 for family or personal history of colon cancer), commercial takes 45378-33. Brandt was stopped in the descending colon after sedation, so 74, not 53; Z53.09 in place of Z53.8 is tolerable. Haas is Z08 first under the conventions.
   - The work **agrees**
3. Screening or surveillance with snare removal, one snare line however many polyps: 261843 Simms: 45385-PT-KX (Z12.11, D12.4, R19.5, K64.8) | 261845 Raman: 45385-33 (Z12.11, D12.3, R19.5) | 261848 Castellanos: 45385-PT (Z12.11, D12.3, D12.5, Z86.0101). Medicare takes PT, plus KX after the positive Cologuard; BCBS takes 33. Simms's residual tissue taken with forceps is the same lesion, so no 45380. Hepatic flexure is D12.3; the sessile serrated lesion is coded as an adenoma.
   - The work **agrees**
4. Screenings with more than one technique: 261846 Okafor: 45385-33 (Z12.11, D12.2); 45380-59-33 (Z12.11, K62.1) | 261847 Kowalczyk: 45385-33 (Z12.11, D12.5, Z86.0101, K57.30); 45381-33 (Z12.11, D12.5) | 261856 Quigley: 45385-33 (Z12.11, D12.3); 45380-59-33 (Z12.11, C18.7); 45381-33 (Z12.11, C18.7). 59 is needed on 45380 because the biopsied lesion is separate from the snared one. Hyperplastic polyp of the rectum is K62.1, not K63.5. The tattoo is 45381 and the preventive clip is not coded; a 59 on 45381 is unnecessary but not a serious fault. The sigmoid mass is C18.7 from final pathology, behind Z12.11.
   - The work **agrees**
5. Diagnostic and therapeutic lower scopes, no 33 or PT: 261849 Delgado: 45380 (K52.832) | 261851 Russo: 45380 (K50.80, Z79.620) | 261854 Strand: 45398 (K64.1, K57.30) | 261859 Rowe: 45331 (K51.211) | 261860 Dvorak: 45390 (D12.0, Z79.01). Random biopsies are one unit. Banding through the colonoscope is 45398, and bleeding is explained by the hemorrhoids. Rowe's scope is a sigmoidoscopy, and proctitis with rectal bleeding has its own combination code. EMR 45390 includes the lift, snare, margin treatment and clips; high-grade dysplasia stays D12.0; apixaban was held, so Z79.01.
   - The work **agrees**
6. Upper endoscopies: 261850 Nowak: 43249 (K22.2, K21.9) | 261853 Tate: 43239 (K25.9) | 261858 Lindqvist: 43239 (K22.70, K44.9) | 261862 Pike: 43239 (K20.0). Balloon dilation under 30 mm is 43249. Dysphagia and epigastric pain are explained by the findings and are not coded.
   - The work **agrees**
7. Same-day upper and lower scopes: 261852 Mendez: 43239 (K29.50, B96.81, D50.9); 45388 (K55.20, D50.9) | 261863 Arroyo: 43239 (K21.00); 45378-33 (Z12.11, K64.8). The two nonbleeding angioectasias were ablated, so 45388 once, not 45382, and K55.20, not K55.21. Anemia is kept because the doctor says its cause is not established. Arroyo's 33 goes on the colonoscopy line only. A 59 on 43239 is not needed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
