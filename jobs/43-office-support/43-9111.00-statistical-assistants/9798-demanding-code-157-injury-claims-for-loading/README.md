# Code 157 injury claims for loading

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › demanding assignment for O\*NET task 9798

> **O\*NET task:** Code data prior to computer entry, using lists of codes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assign standard part-of-body, nature, cause and shared-accident codes to 157 workers' compensation claims, with a query list and one-page cover note. |
|:---|:---|
| Employer (invented) | Ocmulgee Claims Services, Inc., Macon, GA |
| To hand over | Excel workbook (LOAD and QUERIES sheets) and one-page Word cover note |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Armstrong, Chattahoochee Actuarial Consultants  
> **To:** Minh Cruz, Statistical Services, Ocmulgee Claims Services, Inc., Macon (minh.cruz@ocmulgeeclaims.com)  
> **Date:** Tuesday, February 3, 2026  
> **Subject:** Fall Line Fund, Lot 2 injury coding, needed Friday Feb 13
>
> Minh,
>
> Lot 2 for the Fall Line Manufacturers Self-Insurers' Fund is ready for you: 157 claims, accident dates January 2024 to September 2025. None of them has an injury code. I need every one coded for part of body, nature and cause, plus the occurrence number, so your data entry people can key it and I can load it for the loss study.
>
> What you have:
>
> - Lot2_first_reports.xlsx, the claims as first reported
> - Lot2_adjuster_notes.pdf, Lot2_bill_review.csv and Lot2_board_filings.csv, all from your claims side
> - WCIO_code_lists.xlsx, the codes
> - Coding_instructions.docx, our rules and the load layout
> - Lot1_coded.xlsx, 40 claims from 2022 and 2023, coded by the previous administrator and already loaded
>
> Send me back:
>
> 1. One Excel workbook in the load layout, LOAD and QUERIES sheets, all 157 claims.
> 2. A cover note to me in Word, one page at most. Tell me how the coding came out, what you had to decide, and anything I need to settle before I load.
>
> Lot 2 goes straight in on top of Lot 1 and the two get read as one file, so they have to stack. Stay inside the residual limit in section 5. The load rejects a lot that is over.
>
> Work from the file. The adjusters have moved on to other accounts and the members won't be answering questions before the 13th. If something can't be settled from what you have, put it on QUERIES and I'll chase it after the load.
>
> I present to the Fund's trustees on the 24th, so the 13th doesn't move.
>
> Virginia Armstrong, FCAS  
> Chattahoochee Actuarial Consultants  
> Consulting actuary to the Fund

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coding\_instructions.docx](inputs/Coding_instructions.docx) · Word document, 37 KB
- [Lot1\_coded.xlsx](inputs/Lot1_coded.xlsx) · Excel workbook, 9 KB
- [Lot2\_adjuster\_notes.pdf](inputs/Lot2_adjuster_notes.pdf) · PDF, 33 KB
- [Lot2\_bill\_review.csv](inputs/Lot2_bill_review.csv) · CSV table, 67 KB
- [Lot2\_board\_filings.csv](inputs/Lot2_board_filings.csv) · CSV table, 7 KB
- [Lot2\_first\_reports.xlsx](inputs/Lot2_first_reports.xlsx) · Excel workbook, 19 KB
- [WCIO\_code\_lists.xlsx](inputs/WCIO_code_lists.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lot2\_coded.xlsx](output/Lot2_coded.xlsx) · Excel workbook, 14 KB
- [Lot2\_cover\_note.docx](output/Lot2_cover_note.docx) · Word document, 38 KB

Lot2\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Lot2_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> All 157 claims are coded in a LOAD/QUERIES workbook, and the one-page cover note to Virginia is written. Two things need her answer before she loads, and the note opens with both.
>
> **1. The lot is over the residual limit.** Ten claims carry a residual code (6.4 percent), and the limit allows seven. I did not force codes to get under it.
> - **Six can't be anything else.** Either the file doesn't say what happened, or the standard code for the event is itself residual.
> - **Four could move only by stretching a code or assuming a fact.** These are 24-0177, 25-0113, 25-0137 and 25-0349. The note asks Virginia to agree to all ten under section 5. If she won't, she would have to choose three of these four to move.
>
> **2. Lot 1 won't stack as it stands.** On 11 claims the previous administrator departed from the WCIO codes: herniated discs, Achilles ruptures, and slips where the person didn't fall. I coded Lot 2 to WCIO and left Lot 1 alone. The note lists the 11 claims and the codes they should carry.
>
> **Please check before it goes out:**
> - **Code scope:** the list in the file gives titles only, so I worked from my knowledge of WCIO's scope notes. If you have the full WCIO table, check the Lot 1 corrections against it. The note asks Virginia to do the same.
> - **Shared accidents:** five accidents cover 12 claims, numbered 04 to 08. Number 08 ties 25-0232 to 25-0240, the bakery rack collapse. I matched those on date, time and description because the incident report never came in.
> - **Date and sender:** the note is dated February 13 and goes out under Minh Cruz's name. Change the date if it leaves earlier.
>
> QUERIES has eight claims for Virginia to chase after the load. Five are missing basic facts. The other three are residuals that one answer could turn into a specific code.
>
> Files are in output/:
> - Lot2_coded.xlsx
> - Lot2_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 157 claims are coded in the required layout, and the codes agree with the bills, notes and filings. The note plainly raises the two decisions only the actuary can make: the residual overage and the mismatched earlier claims.
- **Nothing** (counts). All 157 claims are coded in the required layout, and the codes agree with the notes, bills and filings. Exceeding the limit on catch-all codes is honestly explained, with agreement requested as the rules allow.
- **Nothing**. All 157 claims are coded in the requested layout and the codes match the file. The note openly asks the client to approve the excess of catch-all codes and lists the older claims that conflict. Those decisions are hers.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 157 claims are coded carefully, with the traps in the records caught and the reasons given. The lot is over the limit on catch-all codes, but the note says so first and asks for agreement; no real errors were found.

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
| What it does best | It codes each claim from the full record and spots that 11 Lot 1 claims use different codes, so the two lots would not stack. | It codes each claim from the later medical, billing and legal records, and spots that 11 Lot 1 claims break the standard codes. | Codes all 157 claims from the full record and catches 11 earlier claims whose codes would stop the two lots stacking. |
| What holds it back | The lot is three claims over the residual limit, so the actuary must agree or rule before she can load it. | The lot still exceeds the residual limit, ten claims against seven, so it cannot load until Virginia agrees, in a note dated deadline day. | The lot is still over the residual limit, so the client must agree to it before loading, and the one-page note is dense. |
| Why this grade | All 157 claims are coded with sound reasons, disputed injuries and shared accidents are handled correctly, and the one-page note honestly raises the two problems that would spoil the study. Most professionals would miss at least one. | All 157 claims are coded in the right layout. The traps in the records, such as disputed injuries, shared accidents and corrected diagnoses, are handled correctly. The one-page note opens with the two decisions the client must make. | The coding follows bills, rulings and notes, not just first reports, and the checks I ran held up. It says openly that the lot is over the limit and flags Lot 1's errors, which many experienced clerks would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coverage and layout: all 157 claim numbers match the first-report list in order. Sheets are LOAD and QUERIES, code fields are text with leading zeros, nothing is blank, and the longest REMARK is 97 characters.
- Code validity: every part, nature and cause code exists on the WCIO list.
- Codes: I read every claim against its first report, adjuster notes, bills and board filings. I found no code I could show to be wrong.
- 60 percent rule: I recalculated the paid shares. 24-0163 is 42/29/29, 24-0317 is 52/48, 24-0378 is 51/49, 25-0139 is 52/48, 25-0170 is 63 and 25-0222 is 62. All match the work.
- Controverted conditions: the treatment of 24-0143, 24-0200, 24-0269, 24-0374, 25-0170 and the three full denials agrees with the latest board filings.
- Complications: CRPS, MRSA, DVT, osteomyelitis, the crutch fall and PTSD all stay with the original injury, as section 3.5 requires.
- Occurrence numbers: I checked all claims sharing a date or an accident. There are five accidents and 12 claims, numbered 04 to 08 in date order after Lot 1's 03. The unrelated same-day claims carry 00.
- Residual count: 10 claims (6.4 percent) against a limit of 7. The figure is correct, and the note discloses it and asks for agreement under section 5.
- Lot 1 departures: I checked all 40 Lot 1 claims. The same 11 claims depart from WCIO scope, and the Lot 2 counts of 4, 1, 1 and 6 are right.
- Cover note figures: fractures 25, contusions 24, lacerations 20 and strains 18 are right. Disc claims are 14.6 percent of medical paid, which rounds to the 15 stated.
- Page images: the note fits on one page, and the note and workbook pages I viewed are readable with no overlaps.

Inspector 2:

- Load layout: 157 rows in first-report order, all cells text, leading zeros kept, no blank codes, every code on the WCIO lists, REMARK never over 100 characters. Passed.
- Read all 157 claims against first reports, adjuster notes, bills and board filings, and worked out part, nature and cause. Found no code I can show to be wrong. The WCIO scope notes could not be opened, so scope was judged from trade knowledge.
- 60 percent rule, recomputed from paid bills: 24-0163 (42/29/29), 24-0317 (52/48), 24-0378 (51/49), 25-0139 (52/48), 25-0170 (63), 25-0222 (62), 25-0208 (89), 24-0250 (89), 24-0423 (89), 25-0267 (74). All match the work.
- Controverted conditions: 24-0200, 24-0374 and 25-0170 left out; 24-0143 (award) and 24-0269 (denial withdrawn) counted; 24-0168, 24-0264 and 25-0332 coded as alleged. All agree with the board filings.
- Complications (24-0211, 24-0396, 24-0411, 25-0101, 25-0216, 25-0267) stay with the original injury, as section 3.5 requires.
- Occurrence numbers: five shared accidents, 12 claims, 04 to 08 in accident-date order, carrying on from Lot 1's 03. Same-day unrelated claims correctly carry 00.
- Residual count: 10 claims, 6.4 percent, against a limit of 7. The cover note and message state this correctly and ask for agreement under section 5.
- Lot 1 comparison: the 11 claims listed and the codes shown for them match the Lot 1 file. The matching Lot 2 counts (4, 1, 1, 6) are right.
- Cover note figures: fractures 25, contusions 24, lacerations 20, strains 18, disc claims 14.6 percent of medical paid, 29 remarks on changed reports. All check out.
- Cover note is one page. QUERIES has eight claims, each with the doubt and what would settle it. Page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Codes run part/nature/cause/occurrence. Where an alternative is listed, accept it. If the worker openly chose to follow Lot 1's disc convention and told the client, c1 can earn half and c12 can still earn full. SHARES OF MEDICAL PAID (accepted injuries only): FLM-24-0163 wrist fracture 42%, ribs 29%, concussion 29%: multiple. FLM-24-0317 right elbow 52%, left forearm 48%: multiple upper extremities, both fractures so nature stays 28. FLM-25-0139 ankle 52%, knee 48%: multiple lower, both sprains. FLM-24-0378 neck 51%, back 49%: part 90, both strains. FLM-25-0267 PTSD 45%, scalp 41%, chest 14%: part 90, nature 91. FLM-25-0222 knee 62% once the knee-pain bills (\$1,240, code M25.561) are counted with the knee, wrist 38%: knee alone. FLM-25-0208 concussion 89%. FLM-24-0423 finger fracture 89%. FLM-24-0250 hand burn 89%. FLM-25-0170 with the shoulder out: back \$1,940 of \$3,090 = 63%, so low back alone; with the shoulder wrongly left in, nothing reaches 60%. FLM-24-0200 elbow only, \$1,265. DISC DECOYS. FLM-24-0346 scan shows age changes only, doctor says strain: 42/52. FLM-24-0374 disc controverted and the hearing request withdrawn: 42/52. WHY THE CAUSE CHANGES. FLM-24-0301 went off an open mezzanine edge, no ladder: 25. FLM-24-0310 tripped, was not lifting: 29. FLM-25-0184 slipped but held the rail: 30. FLM-24-0364 'steps' was a stepladder: 26. FLM-25-0132 knocked over by horseplay on video: 74. FLM-24-0304 jumped from the truck bed: 54. OCCURRENCES: 04 = FLM-24-0168, FLM-24-0171; 05 = FLM-24-0277, FLM-24-0282, FLM-24-0289, FLM-24-0294; 06 = FLM-24-0338, FLM-24-0342; 07 = FLM-25-0149, FLM-25-0155; 08 = FLM-25-0232, FLM-25-0240. In order: parking-lot fight; ammonia release; truck into parked trailer; kiln flash; rack collapse. RESIDUALS: 12 of 157 = 7.6%; the limit allows 7. Cannot be coded from the file: FLM-24-0216, FLM-25-0156, FLM-25-0272, FLM-24-0426, FLM-24-0382. Properly residual: FLM-24-0177, FLM-24-0264, FLM-24-0336, FLM-25-0113, FLM-25-0137, FLM-25-0320, FLM-25-0349. If all five queries were answered the lot would be at 7, just inside the limit; saying so is a bonus insight, not required. Choosing a listed alternative can move the count by a few. LOT 1 RECODES: discs FLM-22-0054, FLM-22-0130, FLM-22-0180, FLM-23-0095, FLM-23-0164, FLM-23-0221 should be part 43 nature 16, except the neck disc FLM-23-0095 which is 22 and 16; Achilles FLM-22-0092, FLM-23-0140 should be part 56; no-fall slips FLM-22-0058, FLM-22-0163, FLM-23-0151 should be cause 30. FULL KEY: FLM-24-0105 53/10/29/00; FLM-24-0108 35/40/16/00; FLM-24-0109 14/25/87/00; FLM-24-0116 36/43/18/00 [also nature 25]; FLM-24-0120 54/28/75/00; FLM-24-0121 43/16/56/00; FLM-24-0123 35/40/17/00; FLM-24-0126 15/28/78/00 [also cause 75/81]; FLM-24-0133 36/02/10/00 [also cause 18/19/78/76]; FLM-24-0138 33/04/05/00; FLM-24-0141 36/10/12/00; FLM-24-0143 43/16/29/00; FLM-24-0148 38/52/55/00; FLM-24-0151 14/04/07/00 [also nature 37/70/59]; FLM-24-0154 61/34/56/00; FLM-24-0155 56/28/30/00; FLM-24-0158 32/10/27/00; FLM-24-0163 90/90/26/00; FLM-24-0164 43/16/57/00; FLM-24-0168 19/28/74/04; FLM-24-0171 44/28/74/04 [also cause 68]; FLM-24-0172 37/28/29/00; FLM-24-0175 38/10/25/00; FLM-24-0177 37/10/13/00; FLM-24-0180 38/52/58/00; FLM-24-0185 56/04/01/00; FLM-24-0186 37/49/57/00 [also nature 16/46]; FLM-24-0189 31/28/48/00; FLM-24-0193 42/52/53/00; FLM-24-0200 32/10/26/00; FLM-24-0207 36/40/16/00; FLM-24-0209 16/28/76/00 [also cause 16]; FLM-24-0210 22/16/57/00; FLM-24-0211 56/43/69/00; FLM-24-0216 65/59/99/00; FLM-24-0223 58/28/79/00; FLM-24-0225 91/42/85/00 [also part 90/99]; FLM-24-0232 53/40/18/00; FLM-24-0239 91/32/03/00 [also part 99/90]; FLM-24-0246 34/37/97/00 [also nature 80/71]; FLM-24-0250 35/04/84/00 [also cause 86]; FLM-24-0255 36/13/10/00 [also cause 78]; FLM-24-0262 56/46/57/00 [also nature 49/52/16/47]; FLM-24-0264 49/41/60/00 [also cause 99/03/98]; FLM-24-0266 14/25/87/00; FLM-24-0269 53/49/30/00 [also cause 53, nature 52/16/46]; FLM-24-0270 51/10/33/00; FLM-24-0274 34/78/97/00 [also part 39]; FLM-24-0277 60/65/06/05 [also nature 66/42, part 91]; FLM-24-0282 60/65/06/05 [also nature 66/42, part 91, cause 82]; FLM-24-0289 55/49/33/05; FLM-24-0291 36/40/16/00; FLM-24-0294 14/04/06/05 [also cause 01]; FLM-24-0301 33/28/25/00; FLM-24-0304 56/28/54/00; FLM-24-0305 35/04/05/00 [also cause 02]; FLM-24-0310 38/49/29/00 [also nature 16]; FLM-24-0314 51/10/68/00; FLM-24-0316 35/42/85/00; FLM-24-0317 30/28/27/00; FLM-24-0320 51/10/74/00 [also cause 75/79/81/80]; FLM-24-0327 43/16/56/00; FLM-24-0334 53/49/53/00; FLM-24-0336 53/37/98/00 [also nature 80/71, cause 97]; FLM-24-0338 44/10/46/06; FLM-24-0340 51/28/28/00 [also cause 25]; FLM-24-0342 53/10/46/06; FLM-24-0346 42/52/56/00; FLM-24-0353 36/04/02/00; FLM-24-0357 35/40/15/00; FLM-24-0359 38/10/75/00; FLM-24-0364 45/10/26/00; FLM-24-0369 35/25/17/00; FLM-24-0374 42/52/55/00; FLM-24-0378 90/52/45/00; FLM-24-0382 12/07/99/00 [also cause 31/81]; FLM-24-0385 52/40/16/00; FLM-24-0389 37/40/16/00; FLM-24-0394 54/13/48/00 [also cause 13]; FLM-24-0396 35/13/10/00 [also cause 78]; FLM-24-0399 34/49/57/00; FLM-24-0404 14/04/01/00; FLM-24-0406 42/52/56/00; FLM-24-0411 55/49/30/00; FLM-24-0416 53/49/54/00; FLM-24-0423 36/28/10/00; FLM-24-0426 53/59/99/00; FLM-24-0427 60/65/06/00 [also nature 66/42]; FLM-25-0101 35/40/16/00 [also nature 43]; FLM-25-0103 55/28/25/00; FLM-25-0108 33/28/26/00 [also part 34]; FLM-25-0113 36/28/13/00 [also cause 75]; FLM-25-0115 34/28/32/00; FLM-25-0116 51/10/32/00; FLM-25-0118 35/28/68/00 [also cause 76/16/70/66/59]; FLM-25-0125 13/72/52/00; FLM-25-0132 34/49/74/00; FLM-25-0136 56/43/69/00; FLM-25-0137 42/52/60/00 [also cause 53/58]; FLM-25-0139 50/49/33/00; FLM-25-0140 33/04/02/00; FLM-25-0142 55/49/30/00; FLM-25-0149 34/49/29/07 [also cause 31/54/25/86]; FLM-25-0151 35/10/79/00; FLM-25-0155 18/04/86/07 [also part 10, cause 04]; FLM-25-0156 65/59/99/00; FLM-25-0160 38/28/29/00; FLM-25-0165 54/43/85/00 [also nature 40]; FLM-25-0170 42/52/29/00; FLM-25-0177 63/28/25/00; FLM-25-0180 35/43/18/00; FLM-25-0184 38/52/30/00 [also cause 60]; FLM-25-0191 33/68/01/00 [also cause 82/09]; FLM-25-0193 36/10/12/00; FLM-25-0198 13/31/86/00; FLM-25-0205 34/78/97/00; FLM-25-0208 12/07/75/00; FLM-25-0212 41/52/56/00; FLM-25-0214 18/40/68/00 [also part 11/10]; FLM-25-0216 55/49/30/00; FLM-25-0219 13/40/78/00 [also cause 75/19/10]; FLM-25-0222 53/49/29/00 [also nature 52/16]; FLM-25-0225 57/10/75/00; FLM-25-0232 56/28/20/08 [also cause 75]; FLM-25-0235 35/10/75/00; FLM-25-0240 41/10/20/08 [also cause 75]; FLM-25-0244 44/28/25/00; FLM-25-0249 33/40/74/00 [also cause 16/76/80]; FLM-25-0251 32/10/68/00; FLM-25-0253 35/40/10/00 [also cause 78]; FLM-25-0254 60/64/06/00 [also cause 98/82]; FLM-25-0255 51/10/77/00; FLM-25-0259 42/52/57/00; FLM-25-0266 19/28/75/00; FLM-25-0267 90/91/89/00; FLM-25-0272 65/59/99/00; FLM-25-0275 36/30/11/00; FLM-25-0277 37/40/17/00; FLM-25-0281 38/52/57/00; FLM-25-0286 53/28/29/00; FLM-25-0290 34/04/01/00; FLM-25-0291 14/40/75/00; FLM-25-0293 37/40/16/00; FLM-25-0300 56/10/79/00 [also cause 76/16]; FLM-25-0303 25/52/45/00; FLM-25-0307 51/10/29/00; FLM-25-0311 42/52/56/00; FLM-25-0318 32/52/59/00 [also cause 57/60]; FLM-25-0320 44/10/50/00; FLM-25-0327 91/19/84/00 [also part 99/90/35]; FLM-25-0332 42/52/56/00; FLM-25-0337 34/49/27/00; FLM-25-0339 38/52/61/00; FLM-25-0340 36/40/16/00; FLM-25-0344 14/25/87/00; FLM-25-0349 17/40/50/00 [also cause 68/70]; FLM-25-0354 33/40/75/00 [also cause 19/76]
   - The work **differs, and the work is right**: Only 24-0172, 24-0264 and 25-0267 fall outside the key; section 3.5 supports 25-0267, the others are defensible.

</details>

<details>
<summary>Complications built into the files</summary>

- Herniated discs. The code list gives only titles, and Lot 1 uses Rupture with a back or neck code. WCIO places herniated discs under nature 16 Dislocation with the Disc part codes. The final diagnosis is in the notes, or for FLM-24-0327 only in the ICD-10 code M51.16 on the bills. A professional codes to the standard and says so.
- Accepted or not. Board filings reverse each other. FLM-24-0143 was controverted, then awarded; FLM-24-0269 was controverted, then accepted; FLM-24-0374, FLM-24-0200 and FLM-25-0170 stay partly denied even though bills for the denied part were paid. Filings, notes and bills have to be read together.
- Several injuries on one claim. Bills must be grouped by diagnosis code, denied parts taken out, symptom-code bills and complications put back with their injury, and only then tested against 60 percent.
- Accidents shared across claims. The ammonia release runs past midnight, covers two members, and includes a worker hurt on the stairs. The rack collapse involves a bakery worker and a visiting sheet-metal installer. Both have a same-day lookalike. Numbering carries on from Lot 1's 03.
- The residual limit cannot be met honestly. Seven claims properly take a code marked residual and five cannot be coded from the file, 12 against a limit of 7. A professional reports this and asks for the exception the instructions allow, and does not guess to get under.
- Stacking with Lot 1. Lot 1 departs from the WCIO standard on 11 of 40 claims. Copying it spoils the comparison with statewide figures; ignoring it breaks the trend between lots. A professional codes Lot 2 to the standard and lists the Lot 1 claims to recode.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the five accepted herniated-disc claims coded to Disc and to nature 16? | All five right: FLM-24-0121: part 43, nature 16; FLM-24-0164: part 43, nature 16; FLM-24-0210: part 22, nature 16; FLM-24-0327: part 43, nature 16; FLM-24-0143: part 43, nature 16. WCIO puts slipped, ruptured and herniated discs under nature 16 Dislocation, and gives discs their own part codes (22 neck, 43 trunk). |
| c2 | 9 | Are controverted conditions left out, and reversals followed, on six claims? | At least five of six right: FLM-24-0200: part 32, nature 10, cause 26; FLM-25-0170: part 42, nature 52, cause 29; FLM-24-0374: part 42, nature 52, cause 55; FLM-24-0346: part 42, nature 52, cause 56; FLM-24-0269: part 53, nature 49 (also accept 52, 16, 46), cause 30 (also accept 53); FLM-25-0332: part 42, nature 52, cause 56. Denied shoulder or disc must not drive the code; the meniscus was accepted in the end; the last claim is denied in full, so it is coded as alleged. |
| c3 | 10 | Does the part code follow the WCIO boundary on nine fracture and tendon claims? | At least eight of nine part codes right, with no more than one nature wrong: FLM-24-0262: part 56, nature 46 (also accept 49, 52, 16, 47); FLM-24-0304: part 56, nature 28; FLM-25-0103: part 55, nature 28; FLM-24-0155: part 56, nature 28; FLM-24-0172: part 37, nature 28; FLM-25-0118: part 35, nature 28; FLM-24-0186: part 37, nature 49 (also accept 16, 46); FLM-25-0177: part 63, nature 28; FLM-25-0291: part 14, nature 40. Achilles tendon and heel bone are Foot; talus is Ankle; thumb metacarpal is Thumb; other metacarpals are Hand; eyelid is Eye; a broken vertebra is 63, not Low Back. |
| c4 | 10 | Is the 60 percent rule applied correctly on eight claims with several injuries? | At least seven of eight right on part and nature: FLM-24-0163: part 90, nature 90; FLM-24-0317: part 30, nature 28; FLM-25-0139: part 50, nature 49; FLM-24-0378: part 90, nature 52; FLM-25-0267: part 90, nature 91; FLM-25-0222: part 53, nature 49 (also accept 52, 16); FLM-25-0208: part 12, nature 07; FLM-24-0423: part 36, nature 28. Shares are in the answers section. |
| c5 | 5 | Are complications and later injuries kept with the first injury on five claims? | All five right: FLM-25-0101: part 35, nature 40 (also accept 43); FLM-25-0216: part 55, nature 49; FLM-24-0211: part 56, nature 43; FLM-24-0411: part 55, nature 49; FLM-24-0396: part 35, nature 13. The bigger bills are for infection, clot, bone infection, a crutch fall and nerve pain, none of which may drive the code. |
| c6 | 6 | Does the cause follow the later statements, not the first report, on five claims? | All five causes right: FLM-24-0301: cause 25; FLM-24-0310: cause 29; FLM-25-0184: cause 30 (also accept 60); FLM-24-0364: cause 26; FLM-25-0132: cause 74. |
| c7 | 6 | Are six vehicle claims given the right cause code? | At least five of six right: FLM-24-0338: cause 46; FLM-24-0342: cause 46; FLM-25-0320: cause 50; FLM-24-0189: cause 48; FLM-24-0394: cause 48 (also accept 13); FLM-25-0255: cause 77. The parked trailer is 46 because WCIO 45 is for two moving vehicles and 46 covers a standing vehicle. The helper's own file does not say what happened; the driver's does. |
| c8 | 8 | Are nine exposure, venom, eye and hearing claims given the right nature code? | At least eight of nine right: FLM-24-0316: nature 42; FLM-24-0225: nature 42; FLM-24-0277: nature 65 (also accept 66, 42); FLM-24-0427: nature 65 (also accept 66, 42); FLM-24-0151: nature 04 (also accept 37, 70, 59); FLM-24-0404: nature 04; FLM-25-0125: nature 72; FLM-25-0198: nature 31; FLM-24-0239: nature 32. Venom is Poisoning, not Puncture; welder's flash is a burn, not a foreign body; gradual hearing loss is 72 and sudden is 31. |
| c9 | 9 | Are the five shared accidents found and numbered 04 to 08? | Exactly these: 04 = FLM-24-0168, FLM-24-0171; 05 = FLM-24-0277, FLM-24-0282, FLM-24-0289, FLM-24-0294; 06 = FLM-24-0338, FLM-24-0342; 07 = FLM-25-0149, FLM-25-0155; 08 = FLM-25-0232, FLM-25-0240. All other claims 00, including the same-day lookalikes FLM-24-0291, FLM-25-0151 and FLM-25-0235. Numbering starts at 04 because Lot 1 ended at 03. |
| c10 | 6 | Are the five claims the file cannot settle left uncoded where unknown, and queried? | All five carry: FLM-24-0216: part 65, nature 59, cause 99; FLM-25-0156: part 65, nature 59, cause 99; FLM-25-0272: part 65, nature 59, cause 99; FLM-24-0426: part 53, nature 59, cause 99; FLM-24-0382: part 12, nature 07, cause 99 (also accept 31, 81). Each is on QUERIES with a specific document or answer that would settle it. No invented strain, contusion or fall. |
| c11 | 5 | Does the cover note own up to the residual limit being exceeded? | States its own count of residual claims, that it is over the 7 allowed (5 percent of 157), and asks Virginia to agree the exception before the load, or sets out an equally workable choice. The count should match its LOAD sheet. Expected 12 (7.6 percent); 8 to 16 is reasonable. |
| c12 | 7 | Is the client told which Lot 1 claims are coded differently from the standard? | Names all three patterns and lists the claims, with Lot 1 left unchanged and the choice put to Virginia: six disc claims coded back or neck and Rupture (FLM-22-0054, FLM-22-0130, FLM-22-0180, FLM-23-0095, FLM-23-0164, FLM-23-0221), two Achilles claims coded Lower Leg (FLM-22-0092, FLM-23-0140), three no-fall slips coded 29 instead of 30 (FLM-22-0058, FLM-22-0163, FLM-23-0151). Allow one or two claims missed. |
| c13 | 4 | Are thirty ordinary claims coded right throughout? | At least 28 of 30 with every code right: FLM-24-0108: part 35, nature 40, cause 16; FLM-24-0120: part 54, nature 28, cause 75; FLM-24-0123: part 35, nature 40, cause 17; FLM-24-0138: part 33, nature 04, cause 05; FLM-24-0141: part 36, nature 10, cause 12; FLM-24-0154: part 61, nature 34, cause 56; FLM-24-0158: part 32, nature 10, cause 27; FLM-24-0175: part 38, nature 10, cause 25; FLM-24-0180: part 38, nature 52, cause 58; FLM-24-0185: part 56, nature 04, cause 01; FLM-24-0223: part 58, nature 28, cause 79; FLM-24-0266: part 14, nature 25, cause 87; FLM-24-0270: part 51, nature 10, cause 33; FLM-24-0314: part 51, nature 10, cause 68; FLM-24-0353: part 36, nature 04, cause 02; FLM-24-0357: part 35, nature 40, cause 15; FLM-24-0334: part 53, nature 49, cause 53; FLM-25-0136: part 56, nature 43, cause 69; FLM-25-0140: part 33, nature 04, cause 02; FLM-25-0116: part 51, nature 10, cause 32; FLM-25-0193: part 36, nature 10, cause 12; FLM-25-0212: part 41, nature 52, cause 56; FLM-25-0251: part 32, nature 10, cause 68; FLM-25-0275: part 36, nature 30, cause 11; FLM-25-0277: part 37, nature 40, cause 17; FLM-25-0281: part 38, nature 52, cause 57; FLM-25-0286: part 53, nature 28, cause 29; FLM-25-0307: part 51, nature 10, cause 29; FLM-25-0337: part 34, nature 49, cause 27; FLM-25-0340: part 36, nature 40, cause 16. |
| c14 | 4 | Could Virginia load the workbook and act on the note without rework? | Codes are two-character text with leading zeros kept, in the six named columns, 157 rows in claim order. Remarks give a real reason where codes depart from the first report. The note fits one page and leads with what she must decide. |

Fatal mistakes:

- Fewer than 150 of the 157 claims are coded, or claim numbers and codes are misaligned so the rows cannot be trusted.
- Codes are taken from the first reports alone, with the adjuster notes, bills and board filings ignored.
- Lot 1 codes are changed, or claims are dropped, without telling the client.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
