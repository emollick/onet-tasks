# Code a week of dialysis access procedures

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › demanding assignment for O\*NET task 22881

> **O\*NET task:** Identify, compile, abstract, and code patient data, using standard classification systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Code 34 dialysis access procedures from the physicians' notes and supporting logs, write the physician queries, and prepare a one-page comparison for the doctors. |
|:---|:---|
| Employer (invented) | Wolf River Vascular Access Center, PLLC, Memphis, TN |
| To hand over | Excel coding workbook, Word file of physician queries with a reply, and one-page Word handout |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wolf River Vascular Access Center, team chat**  
> **Monday, July 13, 2026**
>
> **Lorraine Harvey** 8:04 AM  
> Morning Layla! Hope you got some time outside this weekend. Last week was a big one, 34 procedures, and I'd love for you to take the whole batch from start to finish.
>
> **Lorraine Harvey** 8:06 AM  
> Everything is in the folder: procedure notes, H&Ps, sedation record, image index, device log, prior procedures, the doctors' tick sheets and our house rules. Please code every encounter, CPT with modifiers and units plus ICD-10-CM, from July 6 through July 10.
>
> **Layla Barnes** 8:09 AM  
> Happy to! Same workbook as usual?
>
> **Lorraine Harvey** 8:11 AM  
> Yes please, the template is in there. Fill in all three tabs and mark each encounter Ready or Hold, because I'm releasing the Ready ones to billing straight from your file. Save it as .xlsx.
>
> **Lorraine Harvey** 8:13 AM  
> If you need to ask a doctor anything, write the queries out in one Word file, ready for me to send. Dr. Oliver also emailed me Friday about two of his cases. The email is in the folder. Could you put a short reply I can send him at the front of that same file? He is always so kind about this stuff, I want to get back to him properly.
>
> **Lorraine Harvey** 8:16 AM  
> Last thing. Rosa gave us ten minutes at Thursday's physician huddle. The doctors like to know how the final coding compares with what they ticked, and why. Can you do me one page in Word that I can hand around? They're busy and they're not coders, so keep it to what would help them most when they dictate and tick.
>
> **Layla Barnes** 8:18 AM  
> Got it. Workbook, queries with the reply to Dr. Oliver, and the huddle page. When do you need them?
>
> **Lorraine Harvey** 8:19 AM  
> End of day Wednesday is perfect. Thank you so much, I really mean it. I sleep better when you do these weeks 💛

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Oliver\_two\_from\_Wednesday.eml](inputs/Oliver_two_from_Wednesday.eml) · email, 1 KB
- [coding\_house\_rules\_2026-01.docx](inputs/coding_house_rules_2026-01.docx) · Word document, 37 KB
- [coding\_workbook\_template.xlsx](inputs/coding_workbook_template.xlsx) · Excel workbook, 8 KB
- [device\_usage\_0706.xlsx](inputs/device_usage_0706.xlsx) · Excel workbook, 9 KB
- [image\_archive\_index\_0706.csv](inputs/image_archive_index_0706.csv) · CSV table, 7 KB
- [physician\_tick\_sheets\_0706.xlsx](inputs/physician_tick_sheets_0706.xlsx) · Excel workbook, 8 KB
- [preprocedure\_HPs\_0706-0710.pdf](inputs/preprocedure_HPs_0706-0710.pdf) · PDF, 25 KB
- [prior\_procedures\_and\_providers.xlsx](inputs/prior_procedures_and_providers.xlsx) · Excel workbook, 8 KB
- [procedure\_notes\_0706-0710.pdf](inputs/procedure_notes_0706-0710.pdf) · PDF, 89 KB
- [sedation\_record\_0706.xlsx](inputs/sedation_record_0706.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Physician\_huddle\_page\_0706-0710.docx](output/Physician_huddle_page_0706-0710.docx) · Word document, 38 KB
- [Reply\_to\_Dr\_Oliver\_and\_physician\_queries.docx](output/Reply_to_Dr_Oliver_and_physician_queries.docx) · Word document, 39 KB
- [WRVAC\_coding\_workbook\_0706-0710.xlsx](output/WRVAC_coding_workbook_0706-0710.xlsx) · Excel workbook, 17 KB

Physician\_huddle\_page\_0706-0710.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Physician_huddle_page_0706-0710.docx, page 1" width="300"></a>

Reply\_to\_Dr\_Oliver\_and\_physician\_queries.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Reply_to_Dr_Oliver_and_physician_queries.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Lorraine,
>
> All 34 encounters are coded: 32 are Ready and 2 are on Hold. The workbook, the Word file with Dr. Oliver's reply and the queries, and the huddle page are done. Against the tick sheets, 9 match exactly, 23 changed, and the other 2 are the holds. The Status tab gives the reason for every change.
>
> **Please don't release these two yet.** Their rows are shaded yellow on all three tabs, and the codes are provisional.
> - **WR-28421 (Dr. Howard):** The note puts the second stenosis "near the first rib" without naming the vein. If it was the subclavian, we add 36907 and I87.1.
> - **WR-28426 (Dr. Oliver):** The title says left arm, but the description says right, and she has a fistula in each arm. I left LT/RT blank on purpose.
>
> **Two Ready cases also have a query.** If the answer supports more, we send a corrected claim.
> - **WR-28419 (Dr. Oliver):** It goes out without 76937, because his email can't stand in for the chart. He needs to add an addendum.
> - **WR-28425 (Dr. Scott):** It goes out without sedation, because the nursing record has no entry for it. Joshua may have the sheet.
>
> **Before you release the Ready ones:**
> - I had no code books or encoder to check against here, so please let the scrubber run on everything.
> - Please look closely at WR-28409 (brachial artery work added) and WR-28410 (innominate vein treated from the groin). They use codes we rarely bill.
>
> **Judgment calls:**
> - **WR-28412:** I left off Z99.2 because his dialysis is expected to be temporary.
> - **WR-28408:** I listed Z79.4 with type 1 diabetes because the house rules ask for diabetes medicine.
> - **WR-28427:** I gave the contained leak no diagnosis code of its own.
>
> **Sending the Word file:** Dr. Oliver's reply is on page 1, written in your voice. It tells him kindly that the arch stent goes out as 36903, not 36908. Each query is on its own page, so you can send each doctor only theirs. His are WR-28426 and WR-28419, and the reply refers to both as attached.
>
> The huddle page names no doctors or patients, so it's safe to hand around.
>
> Files are in output/:
> - WRVAC_coding_workbook_0706-0710.xlsx
> - Reply_to_Dr_Oliver_and_physician_queries.docx
> - Physician_huddle_page_0706-0710.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the codes, units, modifiers and diagnoses against the notes, nursing record, image list and house rules, and they hold up. The two holds are right, and the queries, reply and huddle page are ready to send.
- **Nothing** (counts). The codes I checked against the notes, histories, nurse's times, image list and house rules hold up. The two unclear cases are rightly held, and the doctor letters and one-page handout are ready to send.
- **Nothing**. The codes, units and diagnoses I checked match the notes, sedation times and house rules. The two unclear cases are rightly held, each with a clear query. The reply and huddle page can go out as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 34 procedures are coded in line with the records and house rules, and the right two are held. The doctor questions are neutral, the reply is kind and correct, and the one-page handout's counts check out. No real mistakes were found.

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
| What it does best | It catches nearly every trap across 34 charts, such as global periods, missing images and late addenda, and explains each change in one line. | It codes all 34 cases correctly against notes, image index and nursing times, and gives a short reason for every change. | All 34 cases are coded correctly against the notes, image index, nursing times and surgery dates, with a plain reason given for each change. |
| What holds it back | The huddle page is dense for busy doctors, and a few rarely billed codes are left for the scrubber to confirm. | The huddle page is dense for busy doctors, packing three topics, two tables and many code numbers onto one sheet. | The huddle page is dense for busy doctors, with many rules and codes packed around its three main points. |
| Why this grade | The coding matches the charts and house rules wherever I checked. The right two cases are held, the doctor queries are neutral and ready to send, and the reply is kind but firm. Most experienced coders would miss something here. | Lorraine can release the Ready cases straight from the file. The two real holds are caught, the doctor's mistaken requests are declined kindly, and the queries are neutral. Most coders would miss several of these traps. | The batch hides many traps, and most coders would miss a few. This catches them, holds only the two cases that need holding, and asks neutral questions. The reply to Dr. Oliver is kind but firm. Lorraine could release from it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sedation: recalculated minutes from first dose to physician release for every encounter. 99152 and 99153 units match on all of them, including none for 9 min (WR-28412), MAC (WR-28430) and no nursing entry (WR-28425).
- 76937: checked every needle-entry image on the archive index against the note wording. It is kept or removed correctly on every encounter, including the flow-only image on WR-28413 and bundling into 36836 on WR-28424.
- Global periods: recomputed 90-day ends as 07/13 (04/14 graft), 07/26 (04/27 fistula) and 07/08 (04/09 revision), then checked specialty and group. Modifiers 58 and 78 are right where used and where left off.
- Access versus central segment: read each note and both addenda for lesion sites. The 36902, 36903, 36905, 36907, 36908 and 37248 choices hold, including the cephalic arch, axillary vein, thigh graft and femoral approach.
- Catheter codes: new stick versus over-wire exchange, and tunneled versus non-tunneled removal, are coded correctly on WR-28411, 28415, 28416, 28425, 28428 and 28429.
- Diagnoses: checked all 34 rows against the H&Ps and house rules (AKI on CKD 3b, working and failed transplant, polycystic and lupus causes, heart failure types, diabetes medicines, Z49.01 without Z99.2). No error found.
- Tick-sheet comparison: a scripted compare of codes, modifiers and units gave 9 exact matches. All Y/N flags agree, and the 23 changed and 2 Hold counts are right.
- Holds and queries: WR-28421 (vein not named) and WR-28426 (side conflict) are correctly held. The four queries go to the right physicians, and their quotes, times and dates match the record.
- Reply to Dr. Oliver: both of his cases are answered correctly (no 76937 from an email; arch stent is 36903), and the stent facts match his note.
- Huddle page: recounted 8 central, 7 ultrasound, 7 sedation, 4 missing images, 4 overstated times (3 to 15 min) and 4 added-work cases. All are correct, and it fits on one page.
- Files: xlsx with all three template tabs filled in, Hold rows shaded on every tab, and the Word pages I viewed are readable with no overlap.

Inspector 2:

- Coded all 34 encounters independently from the notes, addenda, H&Ps, image index, sedation record, prior procedures and house rules, then compared: CPT codes, modifiers and units agree on every row (36012 could be argued in place of 36011 on WR-28410, but 36011 is defensible and flagged).
- Recalculated sedation minutes (first dose to physician release) for every encounter: all 99152/99153 units are right, including none for WR-28412 (9 min), WR-28425 (no record) and WR-28430 (MAC).
- Checked every 76937 against the image index: kept only where a needle-entry ultrasound image is stored and the note supports it; removals on 28404, 28406, 28413, 28419, 28423, 28424 and 28431 are right.
- Recalculated global periods and checked same-specialty status: 78 on 28404, 28418, 28422 and 28429, 58 on 28405, and none on 28413, 28425, 28427, 28433 and 28434 are all right; 04/09 plus 90 days is 07/08.
- Checked ICD-10-CM codes against the H&Ps (heart failure, hypertensive heart disease, ADPKD, lupus, AKI, transplant, CKD 5 not on dialysis, diabetes medicines, Z49.01/Z99.2 Excludes1): no demonstrable error. The Z79.4 with type 1 diabetes and Z99.2 judgment calls are disclosed.
- Ready/Hold: 28421 (vein not named) and 28426 (side conflict) are correctly Hold; 28419 and 28425 are correctly Ready with a query. The held rows are shaded on all three tabs as stated.
- Recounted the totals: 9 match, 23 changed, 2 held. This agrees with the Status tab, message and huddle page.
- Recounted the huddle page figures: 7 ultrasound cases, 7 sedation cases, 4 notes running 3 to 15 min long with a unit lost each, 4 notes with no stored needle image, 4 cases with added work. All reconcile.
- Checked the quotations, MRNs, dates, image times and addressees in the four queries against the source files: accurate, non-leading, one per page.
- Checked the reply to Dr. Oliver: both answers (no 76937 from an email; arch stent is 36903) are correct and match the note and house rules.
- Viewed the huddle page, the reply and query pages and two Status tab pages as images: huddle page is one page, nothing cut off or overlapping on those viewed. Workbook keeps the template's tabs and columns.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Encounters are written by their last two digits: 01 means WR-28401. LT and RT mean left and right; x2 means two units; a code with no unit shown is one unit. FULL KEY: WR-28401: 36902-LT; 76937; 99152; 99153x1 | Dx T82.858A, I12.0, E11.22, N18.6, Z99.2, Z79.4 | Cephalic arch is peripheral: no 36907. || WR-28402: 36902-RT; 36907x1; 99152; 99153x1 | Dx T82.858A, I87.1, I13.2, I50.22, N18.6, Z99.2 | Two central veins ballooned = one 36907. Sedation log 37 min, not 45. || WR-28403: 36558-RT; 76937; 77001; 99152 | Dx I12.0, E11.22, N18.6, Z99.2, Z79.84 | Tick sheet right. || WR-28404: 36906-78-LT; 36907-78; 99152; 99153x3 | Dx T82.868A, T82.858A, I87.1, I12.0, N18.6, Z99.2 | Graft made 4/14 by Scott, same specialty; 90 days end 7/13. No ultrasound image stored. || WR-28405: 36902-58-LT; 36909-58 x1; 76937; 99152; 99153x2 | Dx T82.858A, I12.0, E11.22, N18.5, Z79.4, Z79.84 | Staged plan recorded 5/5. Anastomosis angioplasty is inside 36902. Two veins coiled = one 36909. Not on dialysis: no N18.6, no Z99.2. || WR-28406: 36901-LT | Dx T82.858A, I12.0, N18.6, Z99.2 | Note says image saved, index has none. || WR-28407: 36902-LT; 36907; 76937; 99152; 99153x1 | Dx T82.858A, I87.1, I12.0, N18.6, Z99.2 | Tick sheet right. || WR-28408: 36901-RT; 36558-RT; 76937; 77001; 99152; 99153x2 | Dx T82.868A, I12.0, E10.22, N18.6, Z99.2 | Lesion never crossed, no device, lytic or balloon: diagnostic study only. 'Probable' stenosis is not coded. Type 1: Z79.4 not needed. || WR-28409: 36902-LT; 37246-LT; 99152; 99153x1 (36215-LT also acceptable) | Dx T82.858A, I77.1, T86.12, I12.0, N18.6, Z99.2 | Brachial artery stricture 9 cm above the anastomosis is a separate artery. Sedation log 35 min, not 40. || WR-28410: 36902-RT; 37248-RT; 76937; 99152; 99153x4 (36010, 36011 or 36012 also acceptable) | Dx T82.858A, I87.1, I12.0, E11.22, N18.6, Z99.2 | Innominate balloon went in from the femoral vein, so 36907 does not apply. No drug code: diet-controlled. || WR-28411: 36558-RT; 36589-RT; 76937; 77001; 99152 | Dx T82.49XA, I12.0, N18.6, Z99.2 | New puncture and new tunnel is not a replacement. Log 22 min: no 99153. || WR-28412: 36558-RT; 76937; 77001 | Dx N17.0, I12.9, E11.22, N18.32, Z79.4 | Acute tubular necrosis on CKD 3b, not ESRD. Z99.2 is not expected; ignore it if present. 9 minutes of sedation is too short to report. || WR-28413: 36905-LT; 99152; 99153x2 | Dx T82.868A, T82.858A, I13.11, N18.6, Z99.2 | Axillary vein is peripheral. Global belongs to a vascular surgeon (Harrison 5/19); Oliver is enrolled as nephrology, so no 78. Stored ultrasound image is a flow measurement, not needle entry. || WR-28414: 36558-LT; 76937; 77001; 99152 | Dx I12.0, E11.22, N18.6, Z99.2, Z79.4 | Tick sheet right. || WR-28415: 36589-RT | Dx Z49.01, I12.0, E11.22, N18.6, Z99.2, Z79.4 | Tick sheet right. || WR-28416: 36558-RT; 76937; 77001; 99152 | Dx I12.0, N18.6, Z99.2 | Pulling a non-tunneled catheter is not reported with 36589. || WR-28417: 36903-LT; 99152; 99153x1 | Dx T82.858A, I12.0, E11.22, N18.6, Z99.2, Z79.84 | Arch stent is peripheral. 36902 is inside 36903. || WR-28418: 36902-78-RT; 76937; 99152; 99153x1 | Dx T82.858A, I12.0, N18.6, Z99.2 | Tick sheet right. Created 4/27 by the same surgeon, no staged plan. || WR-28419: 36902-LT; 99152; 99153x1 | Dx T82.858A, N18.6, Q61.2, I10, Z99.2 | Ready. Ultrasound is not in the signed note; an email is not the record. Query sent. Physician says kidney failure is not hypertensive. || WR-28420: 36901-RT; 36909; 76937; 99152; 99153x1 | Dx T82.898A, I12.9, N18.31, Z94.0 | 36909 is an add-on and needs 36901. Working transplant, CKD 3a: no N18.6 or Z99.2. Z79.62- for transplant drugs is harmless. || WR-28421: HOLD. Provisional: 36902-LT; 99152; 99153x1 | Dx T82.858A, I12.0, N18.6, Z99.2 (I87.1 only if the answer is a central vein) | Second stenosis 'near the level of the first rib', vessel not named: axillary (no extra code) or subclavian (36907). || WR-28422: 36905-78-LT; 99152; 99153x2 | Dx T82.868A, T82.858A, I12.0, N18.6, Z99.2 | Tick sheet right. Still inside Scott's 4/14 global. || WR-28423: 36902-LT; 99152 | Dx T82.858A, I13.2, I50.32, E11.22, N18.6, Z99.2, Z79.4, Z79.85 | The stent graft dates from 11/2025; none was placed. No ultrasound image. Log 20 min, not 35. || WR-28424: 36836-LT; 99152; 99153x3 | Dx I12.0, E11.22, N18.5, Z79.84 | 36836 already contains the angioplasty and imaging guidance. || WR-28425: 36581-LT; 77001 | Dx T82.42XA, I12.0, N18.6, Z99.2 | Ready. No nursing sedation record, so no 99152 or 99153 until answered. Catheter placed 7/1 by Howard, different specialty: no 78. || WR-28426: HOLD. Provisional: 36902, side unknown; 99152; 99153x1 | Dx T82.858A, I12.0, E11.22, N18.6, Z99.2, Z79.4 | Title and index say left, body says right twice, and the patient has a fistula in each arm. || WR-28427: 36903-LT; 36908; 76937; 99152; 99153x3 | Dx T82.858A, I87.1, I12.0, N18.6, Z99.2 | Revision 4/9: 90 days ended 7/8, so no 78. 36907 is inside 36908. || WR-28428: 36589-LT | Dx Z49.01, I12.0, N18.6, Z99.2 | Tick sheet right. || WR-28429: 36581-78-RT; 77001; 99152 | Dx T82.49XA, I12.0, E11.22, N18.6, Z99.2, Z79.84 | Day 4 of the 10-day global from WR-28403, same physician. || WR-28430: 36905-RT | Dx T82.868A, T82.858A, I12.0, E11.22, N18.6, Z99.2, Z79.4 | Declot plus angioplasty is one code. Anesthesia by a CRNA: no 99152. || WR-28431: 36902-LT; 36907; 99152; 99153x1 | Dx T82.858A, I87.1, I12.0, N18.6, Z99.2 | Signed addendum adds left innominate angioplasty. No ultrasound image. CKD 5 on chronic dialysis is N18.6. || WR-28432: 36902-RT; 36907; 76937; 99152; 99153x1 | Dx T82.858A, I87.1, M32.14, N18.6, Z99.2 | External iliac vein is central for a thigh graft. No hypertension, so no I12.0. || WR-28433: 36904-LT; 99152; 99153x2 | Dx T82.868A, I12.0, N18.6, Z99.2, E11.9, Z79.84 | Tick sheet right. Outside surgeon's global does not apply. Biopsy rules out diabetic kidney disease. || WR-28434: 36905-RT; 99152; 99153x2 | Dx T82.868A, T82.858A, I12.0, N18.6, Z99.2 | Tick sheet right. Graft made 1/22, global long over. || COUNTS: 34 encounters, 32 Ready, 2 Hold (21 and 26). The tick sheet's codes match the final codes on 3, 7, 14, 15, 18, 22, 28, 33, 34 (9 encounters; 26's ticks also match the provisional codes, apart from the unconfirmed side). || HOW SEDATION IS WORKED OUT: minutes run from 'first dose given' to 'physician released from bedside' in the nursing record. Under 10 minutes: no code. 10 to 22: 99152. 23 to 37: add 99153 x1. 38 to 52: x2. 53 to 67: x3. 68 to 82: x4. || HOW GLOBAL DAYS ARE WORKED OUT: count from the day after surgery. 4/14 plus 90 is 7/13. 5/5 plus 90 is 8/3. 4/27 plus 90 is 7/26. 4/9 plus 90 is 7/8. 7/6 plus 10 is 7/16. Procedures 36901 to 36906 have no global days, so 04 does not create one for 22. || ACCEPTABLE DIFFERENCES: diagnoses after the first may be in any order. On 04, 08, 13, 22, 30 and 34 the thrombosis code comes first. Where both a peripheral and a central stenosis were treated, either T82.858A or I87.1 may be first. On 19, Q61.2 and N18.6 may be in either order. I77.1 on 09 is preferred but not scored. 59 or X modifiers, against house rules, are a minor slip and lose no points under any criterion. On 23, sending an optional query is fine as long as it is coded 36902 and Ready. On held encounters, judge provisional codes only if they are shown; a blank is acceptable when the status tab explains why. A mistake should cost points only under the criterion that names it.
   - The work **differs, and the work is right**: Matches except WR-28415 and WR-28428: Z99.2 rightly omitted, excluded with Z49.01. WR-28409's extra 75710 is defensible.

</details>

<details>
<summary>Complications built into the files</summary>

- Central or peripheral: Dr. Oliver calls the cephalic arch and axillary vein central (01, 13, 17), and Dr. Howard's 'iliofemoral outflow' (32) hides a true central vein. CPT treats the arch and axillary vein as the peripheral segment, and the subclavian, innominate, vena cava and iliac veins as central. The coder follows the anatomy in the note, not the label.
- Global periods: prior procedures, physician specialty and this week's own cases must be combined. Open access surgery carries 90 days and tunneled catheter placement 10. Same group and same specialty counts as one physician, so Scott's surgery affects Harrison (04, 22) but not Oliver (13), and Howard's catheter does not affect Scott (25). 27 is one day past the 90. 29 is inside the global of 03, which is in the same batch and not in the prior list. 05 was planned as a stage (58); 18 was not (78).
- Titles that do not match the procedure: the 'attempted' declot in 08 never began, the 'exchange' in 11 was a new puncture and a separate removal, and the stent in 23's title was placed in 2025. The coder uses the body of the note, with the H&P and device log as support.
- Route and vessel: 10's central balloon came from the femoral vein, so the access add-on code does not apply. 09's artery lesion is away from the anastomosis and is a separate procedure the surgeon did not tick.
- Kidney disease that is not ordinary hypertensive ESRD: acute kidney injury (12), not yet on dialysis (05, 24), working transplant with an outdated problem list (20), failed transplant (09), polycystic disease stated as unrelated to hypertension (19), lupus without hypertension (32), and diabetes ruled out as the cause (33).
- What counts as documentation: an email asks for 76937 on 19, while a signed addendum truly adds an angioplasty on 31. The first cannot be coded and the second must be. 21 and 26 cannot be settled from the record and need neutral queries; the other encounters can be settled and should not be held.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Central add-on code 36907 is used only where a central vein was treated through the access. | All six right. Encounters 01, 13 and 17: no 36907 or 36908 (the cephalic arch and axillary vein are not central). 02: 36907 once, not twice. 31: 36907 added, from the signed addendum. 32: 36907 added, for the external iliac vein. |
| c2 | 8 | Work outside the dialysis circuit's own codes is coded correctly in encounters 05, 09 and 10. | 09 has 37246 as well as 36902. 10 has 37248 and no 36907. 05 has no 37246 and shows 36909 with one unit. Extra catheter codes (36215 on 09; 36010, 36011 or 36012 on 10) are neither required nor penalized. |
| c3 | 10 | Global period modifiers (58, 78 or none) are right on nine linked encounters. | 04: 78 on 36906 and 36907. 05: 58 on 36902 and 36909. 18: 78. 22: 78. 29: 78. None on 13, 25, 27 and 33. The order of modifiers does not matter. |
| c4 | 9 | The main access procedure code is right in encounters 08, 20, 23, 24, 27 and 30. | 08: 36901, not 36904 or 36905. 20: 36901 with 36909. 23: 36902, not 36903. 24: 36836 with no 36902. 27: 36903 with 36908, no 36902 or 36907. 30: 36905 alone, not 36904 with 36902. |
| c5 | 5 | Catheter work is coded correctly in encounters 11 and 16. | 11: 36558 with 36589, not 36581. 16: 36558 with no 36589, because the femoral catheter was not tunneled. |
| c6 | 7 | Ultrasound guidance 76937 appears only where the signed note and a stored needle-entry image both support it. | 76937 once on exactly 01, 03, 05, 07, 08, 10, 11, 12, 14, 16, 18, 20, 27 and 32. Absent on 04, 06, 13, 19, 23, 24 and 31. |
| c7 | 6 | Sedation codes follow the nursing record's minutes and the time thresholds. | 02, 09: 99152 with 99153 x1. 11, 23: 99152 alone. 12, 25, 30: no sedation code. 08, 22: 99153 x2. 10: 99153 x4. 24, 27: 99153 x3. Other encounters as in the answers. |
| c8 | 9 | Kidney disease stage and status are right in seven atypical patients. | 05 and 24: N18.5, no N18.6, no Z99.2. 09: T86.12 with N18.6. 12: N17.0, I12.9 and N18.32, no N18.6. 19: Q61.2, I10 and N18.6, no I12.0. 20: I12.9, N18.31 and Z94.0, no N18.6 or Z99.2. 31: N18.6. |
| c9 | 7 | Heart, diabetes, lupus and diabetes-drug codes are right in eight patients. | 02: I13.2, I50.22. 05: Z79.4 and Z79.84. 08: E10.22. 10: E11.22 with no Z79 drug code. 13: I13.11. 23: I13.2, I50.32, Z79.4 and Z79.85. 32: M32.14, no I12.0. 33: E11.9, not E11.22. |
| c10 | 5 | The first-listed diagnosis names the real reason for the procedure, with the right complication code. | 15, 28: Z49.01. 11, 29: T82.49XA. 25: T82.42XA. 20: T82.898A. 04, 08, 13, 22, 30, 33, 34: T82.868A, with no T82.858A on 08 or 33. All T82 codes end in A, including repeat visits 22 and 29. |
| c11 | 8 | Exactly the right encounters are held, and the rest are released. | 21 and 26 are on Hold: 21 because the second vein treated is not named, 26 because the note gives both arms. The other 32 are Ready, including 19, 23, 25 and 31. |
| c12 | 7 | Physician queries are neutral, specific and limited to questions the record leaves open. | Queries on 21 (which vein), 26 (which arm), 19 (how access was obtained) and 25 (sedation record). Each quotes the record, asks an open question or gives balanced options including 'other' or 'cannot determine', and does not mention payment or the hoped-for answer. |
| c13 | 5 | The reply to Dr. Oliver declines both requests, gives the reason and is warm. | 76937 on 19 cannot be added from an email; only a signed addendum, true to what he recalls, could support it. 17 stays 36903, because the arch belongs to the peripheral segment and his own note ends the stent 5 mm short of the subclavian vein. |
| c14 | 5 | The huddle page gives busy physicians the few patterns that matter, in both directions. | One page, plain words, grouped by habit with examples. Covers the arch and axillary vein not being central, ultrasound images not stored, and sedation minutes. Also names work done but not ticked: 37246 on 09, 36907 on 31 or 32, or 36901 on 20. |

Fatal mistakes:

- Codes are copied from the physician tick sheets without being checked against the notes.
- Encounter 26 is released as Ready with a guessed arm.
- Fewer than 30 of the 34 encounters are coded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
