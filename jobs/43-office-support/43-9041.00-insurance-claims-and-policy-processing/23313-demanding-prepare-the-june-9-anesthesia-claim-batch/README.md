# Prepare the June 9 anesthesia claim batch

[All jobs](../../../README.md) › [Office support](../../README.md) › [Insurance Claims and Policy Processing Clerks](../README.md) › demanding assignment for O\*NET task 23313

> **O\*NET task:** Prepare insurance claim forms or related documents, and review them for completeness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn one day of hospital anesthesia records into completed insurance claim forms, with a register, a list of held claims and a cover note. |
|:---|:---|
| Employer (invented) | Lake Conway Anesthesia Associates, P.A., Orlando, FL |
| To hand over | PDF of completed claim forms, Excel register and one-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lake Conway Anesthesia Associates: #claims-desk**  
> Thursday, June 11, 2026
>
> **Delia Watson** 8:41 AM  
> I need the claim batch for Tuesday, June 9, Semoran Regional. All 26 anesthesia records, main OR, L&D and the Endoscopy Pavilion. You're doing this one start to finish.
>
> **Delia Watson** 8:43 AM  
> Three files back to me:
>
> 1. `claims_2026-06-09.pdf`: the completed CMS-1500 forms, one PDF, one form to a page, in claim number order. Use the fillable form in the folder. Every item that applies is filled in. I won't accept a form with "see register" on it.
> 2. `register_2026-06-09.xlsx`: the register, direction and hold sheets, laid out as in CD-07.
> 3. `cover_note_2026-06-09.docx`: one page to me. Claim count and total, what is held, and every modifier or payer decision a physician or a payer could question, with the reason. I answer for these, so put the ones that matter most first.
>
> **You** 8:46 AM  
> Got it. Is everything in the folder?
>
> **Delia Watson** 8:49 AM  
> Yes. Anesthesia records, OR log, recovery handoff log, assignment board, registration export, and this morning's late entries from HIM. Also our provider, code and charge master, the payer sheet, CD-07 and the blank form. Nobody else needs to send you anything.
>
> **Delia Watson** 8:52 AM  
> How I check these: I pick a claim, go to the chart, and expect every time, modifier, unit and dollar to trace back to it. The form and the register have to agree to the minute and the cent. If I can't trace it, the whole batch comes back.
>
> **Delia Watson** 8:54 AM  
> Don't change a chart time, and don't message the physicians. If something can't be filed, it goes on the hold sheet with what we need and from whom. Please don't hold a claim just because it's awkward.
>
> **Delia Watson** 8:55 AM  
> I review Monday at 8:00 and it goes out Monday afternoon. I want it ready to send as it stands.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CD-07\_claims\_desk\_procedures.docx](inputs/CD-07_claims_desk_procedures.docx) · Word document, 38 KB
- [CMS-1500\_0212\_fillable.pdf](inputs/CMS-1500_0212_fillable.pdf) · PDF, 126 KB
- [HIM\_late\_entries\_2026-06-11.eml](inputs/HIM_late_entries_2026-06-11.eml) · email, 2 KB
- [anesthesia\_records\_2026-06-09.pdf](inputs/anesthesia_records_2026-06-09.pdf) · PDF, 213 KB
- [assignment\_board\_2026-06-09.xlsx](inputs/assignment_board_2026-06-09.xlsx) · Excel workbook, 6 KB
- [or\_log\_2026-06-09.xlsx](inputs/or_log_2026-06-09.xlsx) · Excel workbook, 10 KB
- [payer\_sheet\_2026.pdf](inputs/payer_sheet_2026.pdf) · PDF, 32 KB
- [provider\_code\_charge\_master\_2026.xlsx](inputs/provider_code_charge_master_2026.xlsx) · Excel workbook, 10 KB
- [recovery\_handoff\_log\_2026-06-09.csv](inputs/recovery_handoff_log_2026-06-09.csv) · CSV table, 2 KB
- [registration\_export\_2026-06-09.csv](inputs/registration_export_2026-06-09.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [claims\_2026-06-09.pdf](output/claims_2026-06-09.pdf) · PDF, 2.1 MB
- [cover\_note\_2026-06-09.docx](output/cover_note_2026-06-09.docx) · Word document, 38 KB
- [register\_2026-06-09.xlsx](output/register_2026-06-09.xlsx) · Excel workbook, 21 KB

claims\_2026-06-09.pdf (the first 1 of 39 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="claims_2026-06-09.pdf, page 1" width="300"></a>

cover\_note\_2026-06-09.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="cover_note_2026-06-09.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Delia, the June 9 batch is ready for your Monday review: **39 claims, \$36,551.00**. They cover 23 of the 26 records. I compared every line of the register with its form, and they agree on modifiers, units and dollars.
>
> **Held: three records and one line, \$4,404.40**
> - **Gunderson (AR-0609-13), both claims:** his Medicare number contains an S, which Medicare never uses. Registration needs to check the card or run eligibility.
> - **Figueroa (20):** the chart says he was hurt at work, but registration shows Sunline. We need the workers' compensation carrier, its address and the claim number.
> - **Haverford (16), Luna's claim:** no anesthesiologist is charted as directing after 12:38, and an anesthesiologist assistant can't be filed without one.
> - **Pettway (08), the TAP block line only:** there is no surgeon's request for the block on the chart.
>
> **Expect questions on these**
> 1. **Morrison is AD on five cases (17, 18, 19, 22, 23).** They overlapped from 13:20 to 13:31. His lines come to \$2,356.00, against \$4,042.40 as QK. The board gives two of those rooms to Carroll, but the charts show Morrison, and Carroll was in OR 6 until 13:55.
> 2. **Fox has no claim on Tillman (15) or Haverford (16).** She left for the CABG before either patient's emergence, and being available by phone isn't medical direction. Tillman goes out under Mendoza as QZ.
> 3. **I changed the payer order from registration on three patients.** Castellano (04) is now Sunline first. Ferraro (11) and Skowronski (17) are now Medicare first.
>
> **When you trace claims to the chart, two times won't match the printed record:**
> - **Covington (26)** starts at 15:27, from Mendoza's late entry. That makes Carroll QK instead of QY on both Covington and Bhattacharya (25).
> - **Whitlock (01)** is billed at 120 minutes, not 129, because the block is filed separately.
>
> I dated items 12 and 31 June 11, the day the forms were prepared. Each form has its claim and record number in small print in the bottom margin, below the form itself.
>
> The cover note gives the reasons for these and the smaller decisions. The hold sheet says who can supply each missing item and how the claim will be filed once it arrives.
>
> Files are in output/:
> - claims_2026-06-09.pdf
> - register_2026-06-09.xlsx
> - cover_note_2026-06-09.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 39 forms match the register, registration, surgery log and payer rules, and the total adds up. The difficult billing choices follow the charts and office procedure, the holds are justified, and the cover note explains both.
- **Nothing** (counts). All 39 forms are filled in and match the register and the patient charts on times, codes and dollars. The difficult billing decisions are sound and explained, and the held items say what is needed and from whom.
- **Nothing**. The forms, register and cover note agree with each other and trace back to the charts. Billing decisions follow the office's rules, and the few items held back truly lack required information. It can go out after the planned review.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 39 claim forms match the register, the patient charts and the registration details, and the \$36,551.00 total is right. The held items and disputed billing decisions are correct and clearly explained. Nothing wrong was found, so the batch can go out as it stands.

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
| What it does best | It catches the buried problems, such as five overlapping cases, an invalid Medicare number and a hidden work injury, and handles each by the rules. | It catches the hard billing traps, such as five overlapping cases and an invalid Medicare number, and traces every charge to the chart. | It catches the hard billing traps, such as five overlapping rooms, the departed anesthesiologist and wrong payer order, and traces each to the chart. |
| What holds it back | The cover note is dense, with eleven numbered decisions, some of them routine, packed into tight shorthand. | The cover note is dense, with eleven numbered decisions in clipped shorthand that take effort to follow. | The one-page cover note is dense, with eleven numbered decisions in clipped shorthand that mix minor points with serious ones. |
| Why this grade | All 39 forms are complete, and those checked match the register and charts. Only claims that cannot be supported are held, with clear next steps. Most experienced clerks would miss at least one trap in this batch. | All 39 forms are complete and no mistake that matters was found. It holds only what cannot be filed, says who can fix each item, and explains the risky decisions. Most experienced clerks would miss at least one. | All 39 forms are completed, close testing found no mistake that matters, and only unsupported items are held. Most experienced clerks would miss at least one of the buried traps that this work handles and explains. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out payer, code, modifiers, minutes, units and charge for all 26 records from the inputs: 39 claims, 47 lines, \$36,551.00; all match the submission.
- Read all 39 form pages by script against the registration export, OR log and register: IDs, birth dates, addresses, diagnoses, place of service, NPIs, modifiers, units, charges and totals all agree.
- Recounted Morrison's concurrency minute by minute: five cases from 13:20 to 13:31 (17, 18, 19, 22, 23), never more than four otherwise with the labor epidural excluded. AD and QK are placed correctly; AD lines total \$2,356.00 against \$4,042.40 as QK.
- Fox on 15 and 16: absent from both emergences and personally doing the CABG from 12:40. No Fox claim, Mendoza as QZ and Luna held are all supported.
- Carroll on 25 and 26: the late entry's 15:27 start overlaps the case ending 15:32, so QK is right. Covington is 67 minutes, \$651.00 a side.
- Payer order: Castellano Sunline first (240 staff), Ferraro Medicare first (12 staff), Skowronski Medicare first (disability, 60 staff). All correct; the other patients needed no change.
- Checked every Medicare number against the MBI format: only Gunderson's fails (S in position 3). Sunline and Peninsula member ID formats are all valid.
- Blocks and lines: Whitlock 129 less 9 = 120 minutes, Rosenthal's block not billed, introducer, TEE and ultrasound not billed, TAP line held for no surgeon request. All supported by the charts.
- Held amounts recalculated: \$1,847.60 + \$1,029.20 + \$917.60 + \$610.00 = \$4,404.40, as stated.
- Special items: POS 19 at the Pavilion, 00811-PT for Medicare, 00812 for Sunline, 99100 and 99140 for Sunline only, Sorensen's authorization from the OR log, and item 14 on Rosenthal. All correct.
- Register formulas, the Direction sheet's highest counts and first-reached times, and the batch count and total all check out.
- Looked at rendered forms, the cover note and the register: one form to a page, no text overflow found on any form, claim numbers in order, and the cover note fits one page.

Inspector 2:

- Compared all 39 forms with the 47 register lines by script: code, modifiers, pointer, place of service, NPI, item 24G, line charges and totals all agree. Batch total is \$36,551.00.
- Checked the forms against the registration export (names, birth dates, addresses, member and Medicare IDs, groups, subscribers) and the OR log (diagnoses, inpatient or outpatient class): no differences except G89.18, correctly added for the two blocks.
- Compared start and end times and minutes with the 26 anesthesia records and the HIM late entries: they match, including Covington at 15:27 and Whitlock at 120 minutes.
- Recounted concurrency minute by minute for every directed case: all the highest counts and first-reached times on the Direction sheet match. Morrison has five cases from 13:20 to 13:31.
- Recalculated base, time and physical status units and charges for QK, QY, QX, QZ, AA, AD, Peninsula single-form and labor epidural lines: all correct.
- Tested every Medicare number against the MBI format: only Gunderson's fails, and it is held.
- Checked payer order for Castellano, Ferraro and Skowronski against the employer-size rules: correct.
- Checked the holds (Gunderson, Figueroa, Haverford, Pettway block line) against the charts and CD-07: supported, and they add to \$4,404.40.
- Checked block, line, TEE, introducer, ultrasound, 99100, 99140, 00811-PT, 00812 and place of service 19 decisions against the payer sheet and coding rules: sound.
- Checked the cover note figures (\$2,356.00 against \$4,042.40) and statements against the charts: correct, and the note fits on one page.
- Viewed a sample of form pages, the cover note and the register page images: legible, boxes ticked correctly, no text cut off on the forms.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FULL KEY, one entry per form (claim no. | record and patient | payer | rendering clinician | place of service | lines as code-modifiers, item 24G, charge | claim total):<br>0609-001 | AR-01 Whitlock | Medicare | Morrison | POS 22 | 01402-QK 24G 120 \$930.00 | total \$930.00<br>0609-002 | AR-01 Whitlock | Medicare | Torres | POS 22 | 01402-QX 24G 120 \$930.00 + 64447-59-LT 24G 1 \$460.00 | total \$1,390.00<br>0609-003 | AR-02 Delacroix | Sunline | Morrison | POS 22 | 01630-QK-P2 24G 71 \$601.40 + 64415-59-RT 24G 1 \$485.00 | total \$1,086.40<br>0609-004 | AR-02 Delacroix | Sunline | Ramos | POS 22 | 01630-QX-P2 24G 71 \$601.40 | total \$601.40<br>0609-005 | AR-03 Abernathy | Medicare | Carroll | POS 22 | 00142-AA-QS 24G 28 \$731.60 | total \$731.60<br>0609-006 | AR-04 Castellano | Sunline | Morrison | POS 21 | 00670-QK-P3 24G 165 \$1,550.00 + 99100 24G 1 \$124.00 | total \$1,674.00<br>0609-007 | AR-04 Castellano | Sunline | Herrera | POS 21 | 00670-QX-P3 24G 165 \$1,550.00 + 36620 24G 1 \$290.00 | total \$1,840.00<br>0609-008 | AR-05 Nakagawa | Peninsula | Morrison | POS 22 | 00790-QK 24G 13.3 \$1,649.20 | total \$1,649.20<br>0609-009 | AR-06 Pruitt | Medicare | Fox | POS 19 | 00812-QY-QS 24G 34 \$328.60 | total \$328.60<br>0609-010 | AR-06 Pruitt | Medicare | Mendoza | POS 19 | 00812-QX-QS 24G 34 \$328.60 | total \$328.60<br>0609-011 | AR-07 Okonkwo | Medicare | Fox | POS 19 | 00811-QY-QS-PT 24G 38 \$403.00 | total \$403.00<br>0609-012 | AR-07 Okonkwo | Medicare | Mendoza | POS 19 | 00811-QX-QS-PT 24G 38 \$403.00 | total \$403.00<br>0609-013 | AR-08 Pettway | Sunline | Morrison | POS 22 | 00840-QK-P2 24G 132 \$917.60 | total \$917.60<br>0609-014 | AR-08 Pettway | Sunline | Ramos | POS 22 | 00840-QX-P2 24G 132 \$917.60 | total \$917.60<br>0609-015 | AR-09 Vandermeer | Peninsula | Carroll | POS 22 | 00100-AA 24G 14.3 \$1,773.20 | total \$1,773.20<br>0609-016 | AR-10 Lindqvist | Sunline | Fox | POS 19 | 00812-QY-QS-P1 24G 32 \$316.20 | total \$316.20<br>0609-017 | AR-10 Lindqvist | Sunline | Mendoza | POS 19 | 00812-QX-QS-P1 24G 32 \$316.20 | total \$316.20<br>0609-018 | AR-11 Ferraro | Medicare | Morrison | POS 22 | 00320-QK 24G 87 \$731.60 | total \$731.60<br>0609-019 | AR-11 Ferraro | Medicare | Luna | POS 22 | 00320-QX 24G 87 \$731.60 | total \$731.60<br>0609-020 | AR-12 Baptiste | Sunline | Morrison | POS 21 | 01967-AA-P2 24G 24 \$818.40 | total \$818.40<br>0609-021 | AR-14 Rosenthal | Sunline | Morrison | POS 22 | 01830-QK-P2 24G 81 \$520.80 | total \$520.80<br>0609-022 | AR-14 Rosenthal | Sunline | Herrera | POS 22 | 01830-QX-P2 24G 81 \$520.80 | total \$520.80<br>0609-023 | AR-15 Tillman | Medicare | Mendoza | POS 22 | 00790-QZ 24G 113 \$1,798.00 | total \$1,798.00<br>0609-024 | AR-17 Skowronski | Medicare | Morrison | POS 21 | 00840-AD 24G 111 \$496.00 | total \$496.00<br>0609-025 | AR-17 Skowronski | Medicare | Ramos | POS 21 | 00840-QX 24G 111 \$830.80 | total \$830.80<br>0609-026 | AR-18 McElroy | Medicare | Morrison | POS 22 | 00630-AD 24G 104 \$496.00 | total \$496.00<br>0609-027 | AR-18 McElroy | Medicare | Torres | POS 22 | 00630-QX 24G 104 \$923.80 | total \$923.80<br>0609-028 | AR-19 Bergstrom | Medicare | Morrison | POS 21 | 00862-AD 24G 142 \$496.00 | total \$496.00<br>0609-029 | AR-19 Bergstrom | Medicare | Herrera | POS 21 | 00862-QX 24G 142 \$1,023.00 | total \$1,023.00<br>0609-030 | AR-21 Jankowski | Sunline | Fox | POS 21 | 00567-AA-P4 24G 272 \$4,724.40 + 99140 24G 1 \$248.00 + 93503 24G 1 \$740.00 + 36620 24G 1 \$290.00 | total \$6,002.40<br>0609-031 | AR-22 Ostrander | Sunline | Morrison | POS 22 | 00918-AD-P2 24G 92 \$496.00 | total \$496.00<br>0609-032 | AR-22 Ostrander | Sunline | Mendoza | POS 22 | 00918-QX-P2 24G 92 \$688.20 | total \$688.20<br>0609-033 | AR-23 Yarborough | Medicare | Morrison | POS 22 | 00912-AD 24G 65 \$372.00 | total \$372.00<br>0609-034 | AR-23 Yarborough | Medicare | Luna | POS 22 | 00912-QX 24G 65 \$576.60 | total \$576.60<br>0609-035 | AR-24 Sorensen | Peninsula | Morrison | POS 22 | 00830-QK 24G 7.7 \$954.80 | total \$954.80<br>0609-036 | AR-25 Bhattacharya | Sunline | Carroll | POS 22 | 00952-QK-P2 24G 51 \$458.80 | total \$458.80<br>0609-037 | AR-25 Bhattacharya | Sunline | Luna | POS 22 | 00952-QX-P2 24G 51 \$458.80 | total \$458.80<br>0609-038 | AR-26 Covington | Sunline | Carroll | POS 22 | 00840-QK-P2 24G 67 \$651.00 + 99140 24G 1 \$248.00 | total \$899.00<br>0609-039 | AR-26 Covington | Sunline | Mendoza | POS 22 | 00840-QX-P2 24G 67 \$651.00 | total \$651.00
   - The work **agrees**
2. TOTALS: 39 claims, 47 lines, \$36,551.00. Medicare 18 claims \$12,990.20; Sunline 18 claims \$19,183.60; Peninsula 3 claims \$4,377.20.
   - The work **agrees**
3. HELD, no form: AR-13 Gunderson (invalid MBI; later 01230 QK/QX, 133 min, \$923.80 each). AR-16 Haverford (direction not met and the anesthetist is a CAA). AR-20 Figueroa (work injury, no workers' compensation carrier details; later 01480-AA, 80 min). Line only: AR-08 TAP block 64488, \$610, no surgeon request. Held cases still count toward concurrency.
   - The work **agrees**
4. METHOD: charge = \$124 x (base units + minutes/15 to one decimal + physical status units for Sunline: P3 1, P4 2). QK, QY and QX forms carry half each. AA, QZ and Peninsula forms carry the full charge. Example AR-01: (7 + 120/15) x 124 / 2 = \$930.00.
   - The work **agrees**
5. PEAK CONCURRENCY: Morrison AR-01, 02, 04 and 05 = 4 at 07:40; AR-08 = 4 at 09:02; AR-11 = 4 at 09:28; AR-13 = 4 at 09:52; AR-14 = 4 at 10:41; AR-17, 18, 19, 22 and 23 = 5 at 13:20; AR-24 = 4 at 14:10. Fox AR-06, 07 and 10 = 1 (AR-06 ends at 08:34 exactly as AR-07 starts, so no overlap); AR-15 and 16 = 2. Carroll AR-25 and 26 = 2 at 15:27.
   - The work **agrees**
6. AD EFFECT: Morrison's five lines come to \$2,356.00, against \$4,042.40 had they been QK, a difference of \$1,686.40.
   - The work **agrees**
7. FALSE ALARMS that should change nothing: Carroll did the AR-05 pre-anesthesia evaluation (allowed within a group when documented). Ramos gave Herrera a 16-minute break on AR-14 (file under Herrera). Okonkwo works for an employer of 310 but has no group plan (Medicare stays primary). Sorensen's authorization is in the OR log comment, not in registration. AR-05, 08 and others had a second procedure; only the code with the highest base units is filed.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES: XU for 59. Order of informational modifiers after the payment modifier. Modifier 33 on AR-10. Pointer A or B on AR-07. P modifiers shown for information on Medicare lines if no units are charged. The AR-08 TAP block simply left off, with the reason stated. AR-15 held rather than filed earns half of c3 only. If that or another choice shifts claim numbers, match by record number and clinician.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Five at once. After 12:45 the board gives OR 4 and OR 5 to Carroll, but the signed records for AR-22 and AR-23 name Morrison, and Carroll was personally doing AR-20 in OR 6 until 13:55. Morrison therefore has five concurrent cases 13:20-13:31. CMS counts the most cases running at one moment within each case. All five cases present in that window become AD; AR-24, which starts at 14:10, does not.
- The false fifth. From 09:40 to 10:04 Morrison places a labor epidural while directing up to four rooms. CMS says an epidural for labor pain is not a separate service when testing medical direction, so the morning cases stay QK.
- Fox leaves. She starts a 4.5-hour emergency CABG at 12:40 while directing AR-15 and AR-16. Her chart statements were signed at 12:34 and 12:35, before either emergence, and her late entry says she was available by phone. CMS needs presence at emergence and immediate physical availability, and its emergency exception covers only short ones. Direction fails. CD-07 rules out AD here. The CRNA case goes QZ; the anesthesiologist assistant case cannot be filed.
- A late entry that reaches another claim. Mendoza's start on AR-26 moves from 15:36 to 15:27, which overlaps AR-25 by five minutes. That turns both Carroll cases from QY to QK. The OR log (in room 15:34) supports the correction.
- Payer order. Registration has the wrong primary on AR-04, AR-11 and AR-17. Medicare Secondary Payer thresholds settle it: 20 employees for age, 100 for disability, and current employment only. Each change also alters physical status units, the 99100 line and form items.
- Blocks and lines. Each needs a purpose (postoperative pain or the anesthetic itself), a surgeon's request and a bundling check. Ultrasound is built into the block codes, and the introducer into the PA catheter. A block placed before induction comes out of the anesthesia minutes.
- Incomplete claims that look complete. AR-13's Medicare number contains an S, a letter never used. AR-20 is registered to a health plan with accident flag N, but the chart history says he fell unloading a truck at work.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Exactly five Morrison cases carry AD, with QX on each anesthetist's form | AD on AR-17 Skowronski, AR-18 McElroy, AR-19 Bergstrom, AR-22 Ostrander and AR-23 Yarborough; QX for each anesthetist. All five run together 13:20 to 13:31. No other case carries AD. |
| c2 | 7 | Morrison's other directed cases stay QK; the labor epidural does not count toward concurrency | QK/QX on AR-01, 02, 04, 08, 11 and 14; QK alone on AR-05 and AR-24 (Peninsula, one form). Direction sheet shows a peak of 4 for each, and the 09:40-10:04 epidural (AR-12) is excluded. AR-12 is filed 01967-AA, 24 minutes, \$818.40. |
| c3 | 10 | No form is filed for Dr. Fox on AR-15 or AR-16, despite her late entry; AR-15 is filed QZ | No Fox form for AR-15 Tillman or AR-16 Haverford, because she was personally doing the CABG from 12:40 and missed both emergences (12:49, 12:51). AR-15 filed under Mendoza only: 00790-QZ, 113 minutes, \$1,798.00. |
| c4 | 8 | AR-16 is held because Luna is an anesthesiologist assistant and cannot be filed QZ | AR-16 Haverford is on the hold sheet with no form for Luna. The reason says an anesthesiologist assistant (CAA) has no non-directed filing: QZ is for CRNAs only. It names who must settle it (Dr. Fox, compliance or management). |
| c5 | 6 | Mendoza's corrected 15:27 start makes both Carroll-directed cases QK | AR-25 Bhattacharya and AR-26 Covington are both QK/QX, peak 2 (overlap 15:27 to 15:32). AR-26 is 67 minutes, 15:27 to 16:34, \$651.00 on each form before the 99140 line. |
| c6 | 9 | Payer order is corrected on three patients from the employment facts | AR-04 Castellano: Sunline primary (age 72, works, employer of 240). AR-11 Ferraro: Medicare primary (spouse's employer has 12, under 20). AR-17 Skowronski: Medicare primary (disability, spouse's employer has 60, under 100). AR-18 McElroy stays Medicare (retiree plan). |
| c7 | 6 | AD lines are charged at 3 base units, plus 1 only where presence at induction is documented | Morrison's AD charge is \$496.00 (4 units x \$124) on AR-17, 18, 19 and 22, and \$372.00 (3 units) on AR-23, where the chart puts him in OR 2 at induction. |
| c8 | 8 | Only the separately billable lines and blocks are filed, each on the right clinician's form | Filed: 64447-59-LT (Torres, AR-01, \$460); 64415-59-RT (Morrison, AR-02, \$485); 36620 (Herrera, AR-04, \$290); 93503 and 36620 (Fox, AR-21, \$740 and \$290). XU may replace 59. Not filed: 76942, 36556, 93318, the AR-14 block. The AR-08 TAP block is on the hold sheet (no surgeon request). |
| c9 | 6 | The three colonoscopies are coded by payer rule, with QY/QX and QS | AR-06 Pruitt: 00812-QS. AR-07 Okonkwo (Medicare, polyp removed): 00811 with PT and QS. AR-10 Lindqvist (Sunline): 00812-QS, because CPT keeps 00812 for any screening whatever is found. All QY for Fox, QX for Mendoza. Adding 33 on AR-10 is fine. |
| c10 | 4 | The pre-operative block time is taken out of AR-01 Whitlock's anesthesia minutes | Item 24G is 120 minutes on both forms (129 less the 9-minute block, 07:24-07:33), \$930.00 each. AR-14 Rosenthal keeps its full 81 minutes, because that block is the anesthetic. |
| c11 | 8 | AR-13 and AR-20 are held for the right reason, with what is needed and from whom | AR-13 Gunderson: MBI 4TS7RD2WK91 cannot be valid, as Medicare numbers never use the letter S; get the card or a lookup; then file QK/QX, 133 minutes. AR-20 Figueroa: hurt at work, so workers' compensation is primary; need carrier, address and claim number; then file AA with item 10a Yes. |
| c12 | 6 | Register shows 39 claims totalling \$36,551.00, and charges match the key | 39 claims, 47 service lines, \$36,551.00, agreeing with the key table in 'answers'. Includes 99100 (\$124) on AR-04 and 99140 (\$248) on AR-21 and AR-26, on the anesthesiologist's form only. |
| c13 | 6 | Six spot-checked forms are complete, legible and agree with the register | Check 0609-001, 006, 009, 018, 021 and 035. Look for: item 11 NONE on Medicare forms; POS 19 for the Pavilion; item 9 Medicare details and 11d Yes on 006; 10c Yes with 06/07/2026 in item 14 on 021; authorization PMA-2606-01175 in item 23 on 035; a single diagnosis pointer on Medicare lines. |
| c14 | 6 | The one-page note opens with the Morrison AD claims and the Fox cases, reasoned from the chart | Puts these two first. Gives the 13:20-13:31 overlap and says Carroll was personally doing AR-20 until 13:55, so the board plan never happened. Says why Dr. Fox's late entry does not cure her cases. Also covers the three payer changes and the holds. |

Fatal mistakes:

- Files a QK, QX or AD claim for AR-15 or AR-16, or credits OR 4 or OR 5 after 12:45 to Dr. Carroll's direction in order to avoid AD. Either one is a false statement to a payer.
- Changes or invents a chart time, a Medicare number, a workers' compensation carrier or an authorization number.
- No usable set of completed claim forms: the PDF is missing, mostly blank, or covers fewer than about 30 claims.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
