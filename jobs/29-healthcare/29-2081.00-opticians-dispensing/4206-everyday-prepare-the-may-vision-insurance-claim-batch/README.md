# Prepare the May vision insurance claim batch

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Opticians, Dispensing](../README.md) › everyday assignment for O\*NET task 4206

> **O\*NET task:** Perform administrative duties, such as tracking inventory and sales, submitting patient insurance information, and performing simple bookkeeping.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | An optical manager turns a month of eyewear and contact lens orders into a coded, priced claim batch for a union welfare fund. |
|:---|:---|
| Employer (invented) | Aramingo Community Eye Center, Philadelphia, PA |
| To hand over | Completed four-sheet claim batch workbook (Excel), saved as 2217-2605.xlsx |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Wood, Claims Manager, Vision Benefit Unit, Delaware Valley Grocery & Warehouse Employees Welfare Fund  
> **To:** Carmen Brown, Optical Manager, Aramingo Community Eye Center, Philadelphia <cbrown@aramingoeye.org>  
> **Date:** Monday, June 8, 2026, 9:12 AM  
> **Subject:** Provider 2217: May 2026 vision claim batch  
> **Attachments:** DVGW_Vision_Provider_Guide_2026.pdf; DVGW_Eligibility_Roster_Provider2217_2026-06-05.csv; DVGW_Form_VB-7_Claim_Batch.xlsx
>
> Dear Ms. Brown:
>
> The Fund is ready to receive your vision claim batch for eyewear and contact lenses dispensed to our members and their dependents during May 2026.
>
> Please prepare the batch from your own May dispensing register (Aramingo_Dispensing_Register_May2026.xlsx) and complete all four sheets of the attached Form VB-7: Transmittal, Claims, Lines and Not Submitted. The coding rules, fees and member prices are in the 2026 Provider Guide. The attached roster shows eligibility and prior service dates for your patients as of June 5. Earlier rosters should be discarded.
>
> Kindly return the completed form as one Excel workbook, saved under your batch number as the Guide describes, by the close of business on Friday, June 12. Claims received by then will be included in the June 18 payment run. You may leave the signature line on the Transmittal blank; we will obtain your signature on the printed copy.
>
> We pay from the Transmittal totals, so they must agree with the Claims and Lines sheets. Our Member Services staff will use the Not Submitted sheet to answer members who call about their orders, and a short remark on each entry would be appreciated.
>
> Thank you for your continued care of our members.
>
> Respectfully,
>
> Virginia Wood  
> Claims Manager, Vision Benefit Unit  
> Delaware Valley Grocery & Warehouse Employees Welfare Fund  
> (215) 555-0148

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Aramingo\_Dispensing\_Register\_May2026.xlsx](inputs/Aramingo_Dispensing_Register_May2026.xlsx) · Excel workbook, 16 KB
- [DVGW\_Eligibility\_Roster\_Provider2217\_2026-06-05.csv](inputs/DVGW_Eligibility_Roster_Provider2217_2026-06-05.csv) · CSV table, 5 KB
- [DVGW\_Form\_VB-7\_Claim\_Batch.xlsx](inputs/DVGW_Form_VB-7_Claim_Batch.xlsx) · Excel workbook, 15 KB
- [DVGW\_Vision\_Provider\_Guide\_2026.pdf](inputs/DVGW_Vision_Provider_Guide_2026.pdf) · PDF, 52 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2217-2605.xlsx](output/2217-2605.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Subject:** Provider 2217: May 2026 vision claim batch 2217-2605
>
> Dear Ms. Wood:
>
> Our May 2026 batch is in the attached workbook, **2217-2605.xlsx**, with all four sheets of Form VB-7 completed. Two items on the Transmittal need a person: the signature line, blank as you asked, and "Prepared by," which I left blank for our office to fill in when the printed copy is signed.
>
> | Transmittal | |
> |---|---|
> | Claims / claim lines | 29 / 110 |
> | Total charges | \$11,844.00 |
> | Fund amount before copayments | \$5,571.00 |
> | Less copayments (21 at \$15.00) | \$315.00 |
> | **Net payable by Fund** | **\$5,256.00** |
> | Member responsibility, including copayments | \$3,181.00 |
> | Provider adjustment | \$3,407.00 |
>
> The Transmittal and Claims totals are formulas that add up the Lines sheet, so the three sheets agree.
>
> **Not submitted (8 orders, each with a remark for Member Services)**
> - **Not dispensed in May (3):** A26-1281, A26-1284 and A26-1288. A26-1281 was dispensed June 2 and will be in the June batch.
> - **Coverage ended (1):** A26-1221. The order was placed April 30, the last day of coverage, and dispensed May 12.
> - **Not yet due (1):** A26-1231. Lenses are next due 10/16/2026.
> - **Other coverage primary (1):** A26-1251. We are holding this claim for the primary plan's explanation of benefits.
> - **No-charge remake (1):** A26-1236.
> - **Cancelled (1):** A26-1244. It was re-entered as A26-1245, which is claim 019.
>
> **Claims your reviewers may ask about**
> - **Claim 012:** Lenses were due, but the frame is not due until 03/14/2027. The frame is reported with a Fund amount of zero, and the member pays our charge less 20% (\$119.20).
> - **Claim 013:** These are medically necessary scleral lenses under authorization A-2604-118, at \$425.00 per lens.
> - **Claim 010:** Polycarbonate is billed to the Fund for both lenses because the patient has a balance lens.
> - **Claim 014:** Trivex is reported as V2784, as a material equal to polycarbonate. The member pays for it.
>
> **Assumptions**
> - The dates of service on the Transmittal show the full month, 05/01 to 05/31/2026. The last claim is dated 05/30.
> - "Date prepared" is entered as 06/08/2026, the date of your request. Please correct it if you need the signing date.
> - Contact lenses dispensed for both eyes under one code are on one RTLT line, with units equal to the total boxes.
>
> Three older member IDs on our register were converted to the full DV- format and matched to your June 5 roster by dependent number and date of birth.
>
> Respectfully,
>
> For Carmen Brown, Optical Manager  
> Aramingo Community Eye Center (Provider 2217)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Claims, codes, fees, eligibility and totals agree with the Guide, roster and register, so the Fund can pay from it. The blank "Prepared by" box affects no payment, and the Fund will collect a signature anyway.
- **Nothing** (counts). Every claim, code, price and total I checked against the register, roster and guide is right, and unsubmitted orders are clearly explained. The blank "Prepared by" box changes no payment, and the Fund is collecting a signature anyway.
- **Nothing**. The claims, codes, amounts and totals match the register, roster and guide, and all eight excluded orders are explained correctly. The blank "Prepared by" box changes no payment, and the manager will sign the printed copy anyway.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" box on the Transmittal cover sheet is blank, with no note saying so. The request was to complete every sheet and excused only the signature line, so it should name the preparer, such as Carmen Brown. *(missing)*

The verdict: The claim batch is accurate: the right orders are billed, lens codes and fees follow the Fund's guide, totals agree across sheets, and the held-back orders are clearly explained. The only fault is a blank \"Prepared by\" box on the cover sheet.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 29 claims are coded and priced correctly, including the transposed prescriptions, the frame not yet due and the balance lens, and the totals agree. | All 29 claims are coded and priced correctly, including the plus-cylinder conversions, frame limits and balance lens, and the totals agree across sheets. | All 29 claims are coded, priced and totalled correctly, including the tricky plus-cylinder prescriptions, age limits and frame-not-due case. |
| What holds it back | The "Prepared by" box on the cover sheet is left blank with no note, though the request excused only the signature. | The "Prepared by" box on the cover sheet is blank, and nothing points this out. | The "Prepared by" box on the cover sheet is left blank, with no note pointing it out. |
| Why this grade | The Fund can pay from this form as it stands. The traps in eligibility, lens codes and fees were handled correctly, where most busy opticians would miss one or two. Only a name box is empty. | The Fund could pay from this form as it stands. Every order is sorted, coded and priced correctly, where most offices would slip on at least one claim. The only gap is a blank preparer name. | The Fund could pay from this as it stands. Many experienced opticians would miscode a lens or miss an eligibility rule across 110 lines; this did not. The only gap is a blank preparer's name. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Lens codes, fees, copayments, eligibility and held-back orders agree with the Guide, roster and shop register, and the totals tie across sheets. The blank "Prepared by" box can be filled in when the printed copy is signed.
- **Nothing** (counts). I checked all 29 claims against the register, roster and guide. Codes, fees, eligibility and totals all hold up, and the eight excluded orders have correct reasons. Only the office's name and signature remain, for the printed copy.
- **Nothing**. All 29 claims match the shop's records, the lens codes and amounts follow the Guide, and the totals agree. The eight orders left out carry correct reasons. The blank signature and preparer's name get filled in at signing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The claim batch is complete and correct. All 29 claims and 110 lines follow the Fund's coding and payment rules, the totals agree across the sheets, and the eight held-back orders are clearly explained. Nothing needs correcting.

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
| What it does best | Every lens code, fee, copay and eligibility decision I checked against the register, roster and guide is right, and the totals tie by formula. | Every lens code, fee, eligibility decision and total I checked follows the Guide, including the plus-cylinder prescriptions that had to be converted first. | Every lens code, fee, member price and eligibility decision I checked follows the Guide, including the plus-cylinder prescriptions that had to be transposed. |
| What holds it back | "Prepared by" is left blank and the preparation date is assumed, so the office has a small item to finish. | "Prepared by" is left blank and the preparation date is assumed, so the office must finish those small items. | "Prepared by" is left blank and the preparation date is assumed, so the office must finish two small Transmittal items. |
| Why this grade | The Fund could pay from this form as it stands. It handles the hard cases correctly, including plus-cylinder prescriptions, a frame not yet due and a patient just turned 19, where most busy offices would slip somewhere. | The Fund could pay from this form as it stands. The 29 claims are coded and priced correctly, the totals agree, and the eight held orders have clear reasons. Most offices would slip on at least one code or rule. | The batch can be paid as sent: 29 claims coded and priced correctly, totals that agree, and eight excluded orders clearly explained. Most experienced opticians would slip on at least one code, date or price here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole batch in code from the register, roster and Guide (eligibility, frequency, age, plus-cylinder transposition, lens codes, fees, copays). All 110 lines matched on code, modifier, units, charge, Fund amount, member amount and adjustment, with no differences.
- Compared all 29 claims on order number, full DV- member ID, dependent, DOB, date of service, prescriber, Dx, line count, totals and copay. No differences.
- Checked the Transmittal: 29 claims, 110 lines, \$11,844 charges, \$5,571 Fund, \$315 copays, \$5,256 net, \$3,181 member, \$3,407 adjustment. All agree with my own totals.
- Checked the category split: 2,510 / 1,611 / 210 / 1,240 = 5,571. Correct, and the formulas cover the full Lines range.
- Checked code boundaries by hand: A26-1194, 1202, 1205, 1226, 1234, 1265 and 1270 after transposition, plus the 1273 high cylinder and 1213 balance lens. All coded correctly.
- Checked frequency and age edge cases: 1219 frame not due until 03/14/2027, 1262 is 19 with the frame due 05/09/2026, 1259 is 17, 1276 lenses due 05/12/2026. All handled correctly.
- Checked the contact lens claims: the \$130 cap is applied in line order, scleral lenses are within \$450 per lens, the authorization is valid on 05/12/2026, and no copay is charged. All correct.
- Checked the 8 Not Submitted orders: IDs, dates, reason codes, remarks and next-due dates all match the register and roster.
- Checked claim numbering, line order (ascending code, RT before LT), the file name, and that no patient names or initials appear. All follow the Guide.
- Compared the workbook with the blank form: labels, number formats and the reason-code dropdown are unchanged. The page images I viewed (1, 2, 7 and 9) were readable.
- Checked the message's figures and claim notes against the workbook and inputs. They are accurate, and it discloses the blank 'Prepared by' and the assumed preparation date.

Inspector 2:

- Rebuilt all 25 spectacle claims from the register, roster and Provider Guide in code, including plus-cylinder transposition, per-lens codes, modifiers, units, fees, member prices, adjustments and line order. Every line matched.
- Checked the 4 contact lens claims by hand: the \$130 elective cap was applied in line order, and the scleral claim is \$425 per lens under authorization A-2604-118, which was valid on the date of service. All correct.
- Checked eligibility, age on the date of service, and lens and frame frequency for every claim. Only the frame on claim 012 (A26-1219) is not yet due, and it is correctly reported at a Fund amount of zero with the member paying \$119.20.
- Checked copays: 21 at \$15.00, none for patients under 19 or on contact lenses. Correct, including claim 024, where the patient is 19.
- Compared claim headers with the register and roster: member IDs (including the three old-format IDs), dependent number, date of birth, date of service, prescriber and diagnosis. All matched.
- Checked claim numbering by date of service and then order number, 001 to 029, and the batch number and file name. Correct.
- Recalculated the claim totals and traced the Transmittal formulas to Claims and Lines. 29 claims, 110 lines, charges \$11,844, Fund \$5,571, net \$5,256, member \$3,181 and adjustment \$3,407 all tie, and the category split adds to \$5,571.
- Checked that all 37 register orders are accounted for: 29 claimed and 8 on Not Submitted, with correct reason codes, dates and remarks. The next-due dates on A26-1231 are right.
- Compared the form with the blank template. No labels were changed, the reason-code dropdown is intact, and no patient names or initials appear.
- Checked the figures and statements in the cover message against the workbook and inputs. All are accurate, and the blank 'Prepared by' field is disclosed.
- Looked at page images of all four sheets (pages 1, 2, 3, 7 and 9). Nothing was cut off or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 29 claims, numbered 2217-2605-001 (order A26-1188) to 2217-2605-029 (A26-1276), and 110 claim lines. These are the 37 register orders less 8 not submitted, with lines split RT/LT where the two lenses take different codes.
   - The work **agrees**
2. Not submitted, 8 orders: A26-1221 NE (coverage ended 04/30/2026); A26-1231 FQ (lenses next due 10/16/2026); A26-1236 NC (remake); A26-1244 CX (re-entered as A26-1245); A26-1251 OC (other coverage primary); A26-1281 ND (dispensed 06/02); A26-1284 ND (ready, not picked up); A26-1288 ND (at lab).
   - The work **agrees**
3. Batch totals: charges \$11,844.00; Fund amount before copays \$5,571.00; copays \$315.00 (21 adult spectacle claims x \$15); NET PAYABLE BY FUND \$5,256.00; member responsibility including copays \$3,181.00; provider adjustment \$3,407.00. Net + member + adjustment = charges.
   - The work **agrees**
4. Fund amount by category: frames \$2,510.00; spectacle lenses \$1,611.00; lens options \$210.00; contact lenses \$1,240.00; total \$5,571.00.
   - The work **agrees**
5. Dr. Barnes writes in plus cylinder, so his prescriptions are transposed before coding. A26-1194: V2207 RT, V2203 LT. A26-1202: V2103 RT, V2107 LT. A26-1226: V2207 both. A26-1234: V2204 both plus V2219. A26-1265: V2214 RT, V2211 LT. A26-1270: V2203 both. A26-1205: V2303 RT, V2300 LT.
   - The work **agrees**
6. A26-1219: lenses due (last 03/14/2025) but frame not due until 03/14/2027, so V2020 has Fund amount \$0.00 and member amount \$119.20 (80% of \$149); lenses V2100 RT and V2103 LT; net Fund payable \$31.00.
   - The work **agrees**
7. Polycarbonate V2784 is Fund-paid (\$28.00 a pair) only for the four under-19 patients (A26-1191, 1210, 1242, 1259) and the balance-lens patient (A26-1213, V2700 RT). Trivex on A26-1226 is also V2784, at the member price of \$35.00 a pair.
   - The work **agrees**
8. Contact lens claims: A26-1199 Fund \$130, member \$142; A26-1224 scleral V2531 x 2, authorization A-2604-118, Fund \$850, member \$0; A26-1248 V2520 RT \$84 and V2521 LT \$46 from the Fund, member \$70; A26-1276 V2522 x 4, Fund \$130, member \$94. No copays.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
