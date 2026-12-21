# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Requirements\_control\_CTVP.xlsx

[Open the file](output/1_Requirements_control_CTVP.xlsx) · Excel workbook, 36 KB

**Sheet: Position**

| Cross Timbers Veterinary Partners: position at opening, Monday, July 13, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Work order SA-26-0713-02. Internal: contains medical information. Do not send to the practice or the bank. |   |   |   |   |   |   |   |   |
| Policy | Insured | Insurer and plan | Face amount | Bank loan policy? | In force today? | What stands in the way | Earliest realistic in-force date | Open requirements |
| SM-4471820 | R. Kowalski | Sabine, 15-yr term | 2000000 | Yes | No, and no conditional cover | Wrong examination booked, APS and financials never ordered, wrong owner signer, question 9 wrong | Aug 5 (recorded Aug 10) | 13 |
| SM-4471833 | M. Phillips | Sabine, 15-yr term | 1200000 | Yes | No, and no conditional cover | Cardiac test of July 9 not reported; review cannot finish before closing | After Aug 17, if cleared | 8 |
| SM-4471846 | C. Dominguez | Sabine, 15-yr term | 1000000 | Yes | Conditional cover only, to Aug 17 at latest | Issued without his signed consent; return, reissue and deliver | Jul 20 (recorded Jul 23) | 4 |
| NPL-26-00811 | R. Kowalski | Northern Prairie, business UL | 1500000 | No | No | Owner signed by a former Manager; HIV consent; examination | Week of Aug 10 | 7 |
| NPL-26-00812 | M. Phillips | Northern Prairie, business UL | 1200000 | No | No | Approval given without the July 9 test; do not sign the illustration | After Aug 24, if renewed | 6 |
| SM-4473105 | C. Dominguez | Sabine, business UL | 1000000 | No | No | ECG required but not requested; consent | Aug 6 | 3 |
| NPL-26-00827 | T. Clark | Northern Prairie, business UL | 1000000 | No | No | New application in Texas, new examination, VA's own form | Early September | 7 |
| SM-4472960 | C. Marquez | Sabine, 10-yr term | 500000 | No | No | HIV consent by July 15 or the specimen is lost; employer consent | Jul 30 | 5 |
| SM-4472538 | R. Carr | Sabine, 10-yr term (personal) | 750000 | No | No | Undisclosed replacement; new application and Texas notice | Jul 28 | 5 |
| Bank position |   |   |   |   |   |   |   |   |
| Principal | Minimum | Policy relied on | Amount | Meets minimum? | Expected at bank | Condition | Fallback | Margin to 3:00 pm Aug 11 |
| Dominguez | 1000000 | SM-4471846, reissued | 1000000 | Yes | 2026-07-23 | SA-11 signed before reissue; both Managers sign the assignment | None: his other policy is owned by his spouse (\$400,000) | 13 |
| Phillips | 1200000 | CV-140772 (substitute) | 1500000 | Yes | 2026-07-24 | Overdue premium paid this week; notice to bank by Jul 24 | None: UL-55310 is trust-owned, group cover cannot be assigned | 12 |
| Kowalski | 2000000 | SM-4471820 (new) | 2000000 | Yes | 2026-08-10 | Physician exam Jul 21, 7:00 am, and every other item in by Jul 24 | SM-3902214 + CV-118240, \$2,000,000 | 1 |
| Kowalski, fallback | 2000000 | SM-3902214 + CV-118240 | 2000000 | Yes | 2026-07-29 | First Caprock release; notice to bank by Jul 24 | - | 9 |

**Sheet: Requirements**

| Requirements control: all nine policies, with the substitute policies for the bank |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter by policy, status, person or due date. "Last safe date" is the latest date that does not break the next deadline. Packet item numbers match the signature packet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Policy | Insured | Requirement | What the insurer's report shows | True position, opening July 13 | Status | Action needed | Responsible | Due | Last safe date | Packet item or letter | Rule |
| 1 | SM-4471820 | R. Kowalski | Application: owner signature | Received, not yet reviewed | Dr. Kowalski signed for the owner on his own life. The insurer needs a Manager who is not the insured; the Company Agreement says the same. | Defective | Send corrected signature page signed by Dr. Phillips as Manager. | M. Phillips; N. Stewart | 2026-07-15 | 2026-07-24 | B3 | SML 2.2; Co. Agmt 5.4 |
| 2 | SM-4471820 | R. Kowalski | Application: question 9, other insurance | Received, not yet reviewed | Answered "None". He has SM-3902214 (\$1,000,000), CV-118240 (\$1,000,000) and NPL-26-00811 pending (\$1,500,000). | Defective | Send signed amendment listing all three. | R. Kowalski; M. Phillips; N. Stewart | 2026-07-15 | 2026-07-24 | C4 | SML 2.3 |
| 3 | SM-4471820 | R. Kowalski | Total line and age check | Not shown. Requirements generated from \$2,000,000 only | Total line is \$3,000,000 (SM-3902214 \$1,000,000 + \$2,000,000). Insurance age 59. Grid needs MD exam, blood/urine, ECG and APS. | Open | Tell Sabine the total line and the added requirements. | N. Stewart | 2026-07-13 | 2026-07-14 | Letter 3 | SML 3.1, 3.2 |
| 4 | SM-4471820 | R. Kowalski | Physician (MD) examination | Paramedical exam ordered, 7/30 | A paramedical exam does not satisfy an MD requirement, and 7/30 is too late for the bank by any route. | Defective | Move the 7/21 7:00 am Dallas physician hold from Dominguez to Kowalski. Cancel 7/30. | N. Stewart; R. Kowalski attends | 2026-07-21 | 2026-07-21 | A2 | SML 3.1, 3.3 |
| 5 | SM-4471820 | R. Kowalski | Blood profile / urinalysis | Ordered with exam | Not yet collected. | Open | Collect at the 7/21 appointment. | R. Kowalski | 2026-07-21 | 2026-07-21 | A2 | SML 3.1 |
| 6 | SM-4471820 | R. Kowalski | Resting ECG | Ordered with exam | Not yet done. | Open | Record at the 7/21 appointment. | R. Kowalski | 2026-07-21 | 2026-07-21 | A2 | SML 3.1 |
| 7 | SM-4471820 | R. Kowalski | HIV testing consent (TX) | Outstanding | Not signed. Without it the 7/21 specimen is held untested (code H7). | Missing | E-sign before the examination. | R. Kowalski | 2026-07-15 | 2026-07-20 | C1 | SML 4.2 |
| 8 | SM-4471820 | R. Kowalski | Attending physician's statement (APS) | Not shown | Never ordered. Signed authorization of 6/18 is valid. Lakewood usually takes 8 business days: 7/23 if ordered by 3:00 pm today. | Missing | Order from Lakewood Internal Medicine, last five years. | N. Stewart | 2026-07-13 | 2026-07-14 | A1 | SML 3.1, 5.1 |
| 9 | SM-4471820 | R. Kowalski | Business Insurance Supplement | Received | In order. | Complete | None | - |   |   | - | SML 6.1 |
| 10 | SM-4471820 | R. Kowalski | Financials: two latest business tax returns | Not shown | Needed because total line is over \$2,500,000. 2024 return is held here per R. Kowalski 7/8, but Sabine does not show it. 2025 is on extension: extension copy plus year-end income statement and balance sheet stand in. | Missing | Obtain 2025 extension and year-end statements from the CPA. Send with the 2024 return. | R. Kowalski / CPA; N. Stewart | 2026-07-17 | 2026-07-24 | Letter 5 | SML 6.2 |
| 11 | SM-4471820 | R. Kowalski | Employer-owned life notice and consent | Owner acknowledgment received | Form of 6/18 states \$2,000,000 and Dr. Kowalski signed both sides. Correct maximum is \$4,500,000 (2019 policy + two new). | Defective | Sign new SA-11 before issue. Dr. Phillips signs for the practice. | R. Kowalski; M. Phillips | 2026-07-15 | 2026-08-03 | C3 | Forms master SA-11; Co. Agmt 5.4 |
| 12 | SM-4471820 | R. Kowalski | Initial premium and Conditional Receipt CR-20911 | Received, \$11,860.00 in suspense | Taken contrary to Guide 7.1 (total line over \$1,000,000). Receipt gives no coverage. | Defective | Tell the client in writing. Recommend leaving the money to be applied on delivery; refundable on request. | N. Stewart (decision 5) | 2026-07-13 | 2026-07-17 | Letters 3, 5; Notice | SML 7.1, 7.4 |
| 13 | SM-4471820 | R. Kowalski | Delivery: receipt and Statement of Good Health | Not shown | Due the day the policy arrives (8/5). Insured signs the health statement; Dr. Phillips, not Dr. Kowalski, signs the receipt. She is in Santa Fe and must e-sign. | At delivery | Deliver by e-signature 8/5. Practice pays any premium difference by ACH the same day. | R. Kowalski; M. Phillips; N. Stewart | 2026-08-05 | 2026-08-06 | Insurer form | SML 9.1, 9.2; 2.4 |
| 14 | SM-4471820 | R. Kowalski | Collateral assignment to Trinity Forks Bank | Not shown | Not prepared. Both Managers must sign in ink. May be lodged before the policy is in force. | Missing | Sign and lodge early; recording runs 3 business days from in-force date. | M. Phillips 7/14; R. Kowalski 7/20 | 2026-07-20 | 2026-08-04 | B8 | SML 10.1-10.3; Co. Agmt 5.3; Bank 4.2 |
| 15 | NPL-26-00811 | R. Kowalski | Application: owner signature | Received, good order review pending | Signed by Dr. Dominguez as Manager. He resigned as Manager on 12/31/2024. | Defective | Send corrected signature page NP-77 signed by Dr. Phillips. | M. Phillips; N. Stewart | 2026-07-15 | 2026-07-24 | B4 | NPL 2.A; First Amendment 1 |
| 16 | NPL-26-00811 | R. Kowalski | Application: other answers | Received | Question 9 is complete. Contract state TX; producer licensed and appointed there. | Complete | None | - |   |   | - | NPL 2.B |
| 17 | NPL-26-00811 | R. Kowalski | Examination, blood/urine, ECG | Outstanding | Age last birthday 58, \$1,500,000: paramedical, blood/urine and ECG. Sabine's 7/21 physician exam will serve (under 90 days old). | Open | Have the 7/21 results released to Northern Prairie. | N. Stewart | 2026-07-24 | 2026-07-31 | A2, Letter 4 | NPL 3, 3.C |
| 18 | NPL-26-00811 | R. Kowalski | HIV testing consent (TX) | Outstanding | Northern Prairie's own form is needed before results can be released to it. | Missing | E-sign. | R. Kowalski | 2026-07-15 | 2026-07-20 | C2 | NPL 3.C |
| 19 | NPL-26-00811 | R. Kowalski | Business questionnaire | Received | Received 6/23. The producer copy is not in our file, so the owner signer cannot be checked. | Open | Ask Northern Prairie who signed for the owner; re-sign by Dr. Phillips if Dr. Dominguez did. | N. Stewart | 2026-07-17 | 2026-07-24 | Letter 4 | NPL 2.A |
| 20 | NPL-26-00811 | R. Kowalski | Signed illustration | Received | Received 6/23. Same check on the owner signer. Must match the policy as issued. | Open | Same question to Northern Prairie. Re-sign if rated differently. | N. Stewart | 2026-07-17 | 2026-08-04 | Letter 4 | NPL 5.B |
| 21 | NPL-26-00811 | R. Kowalski | Employer-owned life notice and consent | Not shown | Covered by the new \$4,500,000 form. | Defective | Sign C3 before issue. | R. Kowalski; M. Phillips | 2026-07-15 | 2026-08-07 | C3 | Forms master SA-11 |
| 22 | NPL-26-00811 | R. Kowalski | Delivery: amendment, first premium | Not shown | Decision about 8/4, issue about 8/7. | At delivery | Dr. Phillips signs for the owner. Practice pays first premium. | R. Kowalski; M. Phillips | 2026-08-12 | 2026-09-21 | Insurer form | NPL 5.A, 5.C |
| 23 | SM-4471833 | M. Phillips | Application: question 12, medical | In good order | Answered "None. No referral or test pending". Practice calendar shows a stress echo at Trinity Heart 7/9 and a follow-up on results 7/28. Sabine does not know. | Defective | Dr. Phillips confirms and signs the notice of change. Do this before anything else on this policy. | M. Phillips; N. Stewart | 2026-07-14 | 2026-07-16 | B1 | SML 5.2, 9.2 |
| 24 | SM-4471833 | M. Phillips | Application: question 9, other insurance | In good order | Omits her own NPL-26-00812 (\$1,200,000 pending). | Defective | Send signed amendment. | M. Phillips; R. Kowalski; N. Stewart | 2026-07-20 | 2026-07-24 | B5 | SML 2.3 |
| 25 | SM-4471833 | M. Phillips | Application: question 10, replacement | In good order | "No" is correct only if she keeps CV-140772. Her 7/6 email says she will let it go. | Open | She pays and keeps it. Obtain her written confirmation. If she will not, a new application and SA-40 are needed. | M. Phillips | 2026-07-13 | 2026-07-17 | Letter 6 | SML 11.1 |
| 26 | SM-4471833 | M. Phillips | Examination, blood/urine, ECG | Received, exam of 6/25 | Meets the grid: age 52, total line \$1,200,000. | Complete | None | - |   |   | - | SML 3.1 |
| 27 | SM-4471833 | M. Phillips | HIV testing consent (TX) | Received | Signed 6/18. | Complete | None | - |   |   | - | SML 4.2 |
| 28 | SM-4471833 | M. Phillips | Business Insurance Supplement | Received | In order. | Complete | None | - |   |   | - | SML 6.1 |
| 29 | SM-4471833 | M. Phillips | Employer-owned life notice and consent | Owner acknowledgment received | Signed 6/18 before issue, \$2,400,000, both sides correct. | Complete | None | - |   |   | - | Forms master SA-11 |
| 30 | SM-4471833 | M. Phillips | Records of the cardiac work-up | Not shown | Review starts only when records of the completed work-up are in hand. Follow-up ends after the 7/28 order cutoff. | On hold | Order from Trinity Heart on 7/29, before 3:00 pm. Expected 8/10. | N. Stewart | 2026-07-29 | 2026-07-29 | A9 | SML 5.2 |
| 31 | SM-4471833 | M. Phillips | Delivery period | Ends 8/7 | Review cannot finish before about 8/17. One extension is available. | Open | Request hold and extension. | N. Stewart | 2026-07-14 | 2026-08-07 | A7 | SML 9.3 |
| 32 | SM-4471833 | M. Phillips | Statement of Good Health and delivery receipt | At delivery | Cannot truthfully be signed while the work-up is open. The policy stays in this office. | On hold | Do not deliver until Sabine releases in writing. | N. Stewart | 2026-08-18 |   | Do not send | SML 5.2, 9.2 |
| 33 | SM-4471833 | M. Phillips | Initial premium and Conditional Receipt CR-20912 | Received, \$3,412.00 in suspense | Taken contrary to Guide 7.1 (\$1,200,000). Receipt gives no coverage. | Defective | Tell the client in writing. Recommend offering a refund, as issue is now uncertain. | N. Stewart (decision 5) | 2026-07-13 | 2026-07-17 | Letters 3, 6 | SML 7.1, 7.4 |
| 34 | SM-4471833 | M. Phillips | Collateral assignment to Trinity Forks Bank | Not received | Not needed for closing if the substitute is used. Needed within 120 days after closing (12/12). | Missing | Sign in ink now with the others; hold until the policy is cleared. | M. Phillips 7/14; R. Kowalski 7/20 | 2026-07-20 |   | B10 | SML 10.3; Bank 4.4 |
| 35 | NPL-26-00812 | M. Phillips | Medical change after approval | Approved Preferred 7/9 | Approval was given without knowledge of the 7/9 test. The change must be reported before delivery. | Defective | Dr. Phillips confirms and signs the notice of change. | M. Phillips; N. Stewart | 2026-07-14 | 2026-07-16 | B2 | NPL 2.D |
| 36 | NPL-26-00812 | M. Phillips | Signed illustration | Outstanding, sent 7/9 | Signing it triggers issue on an approval that may no longer stand. It is in E. Thompson's outbox. | On hold | Hold until Northern Prairie replies to B2. Then Dr. Phillips as insured and Dr. Kowalski as Manager sign. | N. Stewart | 2026-08-19 |   | Do not send | NPL 5.B |
| 37 | NPL-26-00812 | M. Phillips | Application: question 9, other insurance | In good order | Refers to the Sabine application, which does not list SM-4471833 itself. | Defective | Send signed amendment with the full list. | M. Phillips; R. Kowalski; N. Stewart | 2026-07-20 | 2026-07-24 | B6 | Application Q9 |
| 38 | NPL-26-00812 | M. Phillips | Application: question 10, replacement | In good order | As for SM-4471833: correct only if CV-140772 is kept. | Open | Covered by her written confirmation. | M. Phillips | 2026-07-13 | 2026-07-17 | Letter 6 | NPL 2.D |
| 39 | NPL-26-00812 | M. Phillips | Examination, blood/urine, ECG | Received | Sabine exam of 6/25 accepted. Age last birthday 52. | Complete | None | - |   |   | - | NPL 3.C |
| 40 | NPL-26-00812 | M. Phillips | HIV testing consent (TX) | Received | Signed 6/18. | Complete | None | - |   |   | - | NPL 3.C |
| 41 | NPL-26-00812 | M. Phillips | Business questionnaire | Received | In order. | Complete | None | - |   |   | - | NPL checklist |
| 42 | NPL-26-00812 | M. Phillips | Employer-owned life notice and consent | Not shown | Covered by the \$2,400,000 form of 6/18. | Complete | None | - |   |   | - | Forms master SA-11 |
| 43 | NPL-26-00812 | M. Phillips | Cardiac records | Not shown | Northern Prairie may ask for them for cause. | On hold | Send the records ordered for Sabine on 7/29. | N. Stewart | 2026-08-10 |   | A9 | NPL 3.A |
| 44 | NPL-26-00812 | M. Phillips | Delivery: amendment, first premium | Not shown | Not before about 8/24, if the approval is renewed. | At delivery | Deliver after issue. | M. Phillips; R. Kowalski | 2026-08-25 |   | Insurer form | NPL 5.A |
| 45 | SM-4471846 | C. Dominguez | Application, exam, blood/urine | Received, in good order | Age 47, total line at that date \$1,000,000. Nothing further. The later application does not reopen it. | Complete | None | - |   |   | - | SML 3.1, 3.4 |
| 46 | SM-4471846 | C. Dominguez | HIV testing consent (TX) | Received | Signed 6/18. | Complete | None | - |   |   | - | SML 4.2 |
| 47 | SM-4471846 | C. Dominguez | Employer-owned life notice and consent | Owner acknowledgment received | Form on file was never signed by Dr. Dominguez and shows \$1,000,000. Correct maximum is \$2,000,000. The policy was issued 7/1 without a valid consent. | Defective | Sign new SA-11 before the reissue is requested. | C. Dominguez; M. Phillips | 2026-07-14 | 2026-07-30 | D1 | Forms master SA-11; SML 6.3 |
| 48 | SM-4471846 | C. Dominguez | Return and reissue | Issued 7/1, delivery period ends 7/31 | Not delivered, so it can be returned and reissued with a date after the consent. | Open | Return the policy to Sabine with SA-30 after D1 is signed. In hand by 7/20. | N. Stewart | 2026-07-14 | 2026-07-29 | A6 | SML 9.4 |
| 49 | SM-4471846 | C. Dominguez | Statement of Good Health and delivery receipt | At delivery | Deliver before the 7/21 ECG. Dr. Kowalski may sign the receipt as Manager. | At delivery | Deliver at the practice 7/20, 3:30 pm. | C. Dominguez; R. Kowalski; N. Stewart | 2026-07-20 | 2026-08-05 | Insurer form | SML 9.1, 9.2 |
| 50 | SM-4471846 | C. Dominguez | Initial premium and Conditional Receipt CR-20913 | Received, \$2,180.00 in suspense | Valid receipt (total line \$1,000,000 on 6/18). Covers \$1,000,000 from the 6/24 exam until delivery, and no later than 8/17. | Complete | Keep in place through the reissue. | N. Stewart | 2026-07-14 | 2026-08-17 | A6 | SML 7.1-7.3 |
| 51 | SM-4471846 | C. Dominguez | Collateral assignment to Trinity Forks Bank | Not received | Not prepared. Both Managers must sign in ink; Dr. Kowalski alone is not enough. | Missing | Sign and lodge on delivery. Recorded about 7/23. | M. Phillips 7/14; R. Kowalski 7/20 | 2026-07-20 | 2026-08-05 | B7 | Co. Agmt 5.3; SML 10 |
| 52 | SM-4473105 | C. Dominguez | Application | Received, in good order | Signed by Dr. Phillips as Manager 7/2. Question 9 complete. | Complete | None | - |   |   | - | SML 2.2, 2.3 |
| 53 | SM-4473105 | C. Dominguez | Examination, blood/urine | Received, exam of 6/24 used | In order. | Complete | None | - |   |   | - | SML 4.1 |
| 54 | SM-4473105 | C. Dominguez | Resting ECG | Not shown | Total line is \$2,000,000 with the undelivered policy. Age 47. ECG is required and Sabine has not asked for it. | Missing | Book Denton, 7/21, 10:00 am, ECG only. | N. Stewart; C. Dominguez attends | 2026-07-21 | 2026-08-07 | A3 | SML 3.1, 3.2 |
| 55 | SM-4473105 | C. Dominguez | HIV testing consent (TX) | Received, 6/18 form used | Accepted by Sabine. No new specimen. | Complete | None | - |   |   | - | SML 4.2 |
| 56 | SM-4473105 | C. Dominguez | Business Insurance Supplement | Received | Required over \$1,000,000. In order. | Complete | None | - |   |   | - | SML 6.1 |
| 57 | SM-4473105 | C. Dominguez | Signed illustration | Received | In order. | Complete | None | - |   |   | - | SML report |

… (30 more rows in the original file)

**Sheet: Appointments**

| Appointments to book and sessions to hold |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Examinations are with Trinity Valley Paramedical. Availability is from its list of July 10, 4:00 pm: confirm on ordering. |   |   |   |   |   |   |   |
| Date | Time | Person | Site | Service or purpose | Policies | Booking instruction | Calendar check |
| 2026-07-20 | 7:00 am | T. Clark | Denton | Paramedical exam, blood/urine | New application replacing NPL-26-00827 | Book open slot (A4). Alternative: Fri 7/24, 7:30 am | First appointment 9:00 am in Denton |
| 2026-07-21 | 7:00 am | R. Kowalski | Dallas | Physician exam, blood/urine, ECG | SM-4471820; NPL-26-00811 | Move the Dominguez hold to Kowalski before noon Wed 7/15 (A2) | Clashes with bank appraiser, Gainesville 8:30 am: Dr. Phillips attends instead |
| 2026-07-21 | 10:00 am | C. Dominguez | Denton | Resting ECG only | SM-4473105 | Book open slot (A3). Alternative: Thu 7/23, 7:00 am | Nothing in the calendar that day |
| 2026-07-30 | 8:00 am | R. Kowalski | Denton | Paramedical exam, blood/urine, ECG | SM-4471820 | CANCEL (A2). Wrong type and too late | Remove "Ins. exam" from the practice calendar |
| 2026-07-27 | 7:00 am | C. Marquez | Denton | Redraw, blood/urine | SM-4472960 | Do not book now. Use only if the consent is missed and the specimen is destroyed 7/22 | First day back |
| Signing sessions and related dates |   |   |   |   |   |   |   |
| Date | Time | Person | Place | Purpose | Policies | Detail | Calendar check |
| 2026-07-14 | 12:15 pm | M. Phillips, C. Dominguez, R. Carr, C. Marquez | Practice, Denton | Signing with N. Stewart | All | Packet sections B, D, E, F. See Phillips and Carr separately, in private | Phillips surgery ends noon; Marquez payroll review ends 11:00; Dominguez and Carr need the lunch period |
| 2026-07-15 | 12:15 pm | T. Clark; M. Phillips for the owner | Practice, Denton | New application, HIV consent, VA form | NPL-26-00827 | Packet section G. VA order must reach the vendor by 3:00 pm | Clark dentals start 1:00 pm |
| 2026-07-15 | 4:00 pm | C. Marquez | Practice, Denton | Last chance to sign E1 and E2 | SM-4472960 | Only if missed on 7/14 | Hand-off with B. Ramos until 5:00 pm; leaves 7/16 |
| 2026-07-20 | 3:30 pm | R. Kowalski, C. Dominguez | Practice, Denton | Deliver SM-4471846. Ink signatures | SM-4471846, SM-4471820, SM-3902214, SM-4471833, CV-118240 | Packet C5, B5 to B10. Health statement and receipt for SM-4471846 | Kowalski catch-up day; Dominguez surgery ends 1:00 pm |
| 2026-07-21 | 8:30 am | M. Phillips | Gainesville | Bank appraisal walk-through, in place of Dr. Kowalski | Loan condition 5.1 | One Manager must attend | Her surgery block 8:30 to noon must move |
| 2026-07-28 | by appointment | R. Carr | Practice, Denton | Deliver new policy | SM-4472538 | Health statement, receipt, first premium | Appointments 9:00 to 5:00 |
| 2026-07-30 | by appointment | C. Marquez, R. Kowalski | Practice, Denton | Deliver policy | SM-4472960 | Health statement, receipt, first premium | Marquez back 7/27 |
| 2026-08-05 | on arrival of the policy | R. Kowalski; M. Phillips by e-signature | Practice, Denton, and Santa Fe | Deliver SM-4471820 | SM-4471820 | He signs the health statement, she signs the receipt. Same day | Kowalski in Denton all day; Phillips away 8/1 to 8/9 |
| 2026-08-06 | before noon | C. Dominguez, R. Kowalski | Practice, Denton | Deliver policy | SM-4473105 | Health statement, receipt, first premium | Kowalski in Denton to noon |
| Why July 21 is the only workable examination date for Dr. Kowalski |   |   |   |   |   |   |   |
| Exam date | Time | Results (3 days) | Decision (5 days) | Issue (2 days) | In hand and delivered | Assignment recorded (3 days) | Result against 3:00 pm, Tue Aug 11 |
| 2026-07-17 | 9:00 am | 2026-07-22 | 2026-07-30 | 2026-08-03 | 2026-08-04 | 2026-08-07 | In time. But not possible: Dr. Kowalski is in Canada |
| 2026-07-21 | 7:00 am | 2026-07-24 | 2026-07-31 | 2026-08-04 | 2026-08-05 | 2026-08-10 | In time |
| 2026-07-23 | 2:30 pm | 2026-07-28 | 2026-08-04 | 2026-08-06 | 2026-08-07 | 2026-08-12 | Too late |
| 2026-07-31 | 7:30 am | 2026-08-05 | 2026-08-12 | 2026-08-14 | 2026-08-17 | 2026-08-20 | Too late |
| 2026-07-30 | 8:00 am | 2026-08-04 | 2026-08-11 | 2026-08-13 | 2026-08-14 | 2026-08-19 | Too late. Paramedical only: does not qualify |

**Sheet: Path to bank**

| Dated path to the bank's deadline |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dates in column C calculate from the blue start dates and the business days in column D. Change a blue date to see the effect. Day received is day 0. |   |   |   |   |   |   |
| Step | Event | Date | Business days | Rule or source | Responsible | Note |
|   | Closing date | 2026-08-14 |   | Commitment 1.1 |   | The commitment is not extended |
|   | Bank must hold the policy and recorded assignment, 3:00 pm | 2026-08-11 | -3 | Commitment 4.2 | N. Stewart |   |
|   | Last day for the bank to receive a substitution notice | 2026-07-24 | -15 | Commitment 4.4 | N. Stewart | Planned for July 14 |
| A. Dominguez, \$1,000,000: SM-4471846 reissued |   |   |   |   |   |   |
| A1 | New SA-11 signed by Dr. Dominguez and Dr. Phillips; policy and SA-30 sent the same day | 2026-07-14 |   | D1, A6 | C. Dominguez | Allows one day for the returned policy to arrive |
| A2 | Returned policy received by Sabine | 2026-07-15 | 1 | Assumption | N. Stewart |   |
| A3 | Reissued | 2026-07-17 | 2 | SML 8, 9.4 | Sabine |   |
| A4 | In our hands | 2026-07-20 | 1 | SML 8 | Sabine |   |
| A5 | Delivered 3:30 pm: in force. Assignment signed by both Managers is lodged | 2026-07-20 | 0 | SML 9.1, 10.3 | C. Dominguez; R. Kowalski | Premium already held |
| A6 | Assignment recorded and acknowledged; send to bank | 2026-07-23 | 3 | SML 8 | Sabine |   |
| B. Phillips, \$1,200,000: substitute CV-140772, \$1,500,000 |   |   |   |   |   |   |
| B1 | Overdue premium paid; written confirmation requested | 2026-07-13 |   | Concho service notes | M. Phillips | Treat Friday, July 17 as the last day |
| B2 | Notice of substitution received by bank | 2026-07-14 |   | Commitment 4.4 | N. Stewart |   |
| B3 | Concho form CV-30 signed in ink and uploaded | 2026-07-14 |   | B11 | M. Phillips | Last upload date for Aug 10: July 30 |
| B4 | In-force confirmation and certified summary requested | 2026-07-14 | 0 | Commitment 4.2(a) | N. Stewart |   |
| B5 | Assignment recorded and acknowledged | 2026-07-23 | 7 | Concho service notes | Concho |   |
| B6 | Check the premium shows as posted on the acknowledgment | 2026-07-23 | 0 |   | N. Stewart |   |
| B7 | Summary and acknowledgment sent to bank | 2026-07-24 | 1 | Commitment 4.2 | N. Stewart |   |
| B2. Phillips: new policy SM-4471833 (for information, cannot meet the deadline) |   |   |   |   |   |   |
|   | Follow-up visit July 28 ends after the 3:00 pm cutoff; records ordered, then received in 8 days | 2026-08-10 | 8 | Vendor sheet; SML 5.2 | N. Stewart |   |
|   | Earliest underwriting decision | 2026-08-17 | 5 | SML 8 | Sabine | After closing. Substitution then runs to Dec 12, 2026 |
| C. Kowalski, \$2,000,000: SM-4471820 |   |   |   |   |   |   |
| C1 | APS ordered from Lakewood before 3:00 pm | 2026-07-13 |   | A1 | N. Stewart | If July 14: APS July 24, path unchanged |
| C2 | APS received | 2026-07-23 | 8 | Vendor sheet | Lakewood |   |
| C3 | Corrected signature page, question 9 amendment, HIV consents received | 2026-07-15 |   | B3, C4, C1 | R. Kowalski; M. Phillips | Last safe date: July 20 for the consents, July 24 for the rest |
| C4 | 2024 return, 2025 extension and year-end statements received | 2026-07-17 |   | SML 6.2 | R. Kowalski; CPA | Last safe date: July 24 |
| C5 | Physician exam, blood/urine, ECG, Dallas, 7:00 am | 2026-07-21 |   | A2 | R. Kowalski | No later slot works |
| C6 | Results reported | 2026-07-24 | 3 | SML 8 | Laboratory |   |
| C7 | Last requirement in | 2026-07-24 |   | SML 8 |   |   |
| C8 | Underwriting decision | 2026-07-31 | 5 | SML 8 | Sabine | Assumes approval as applied for and nothing further asked |
| C9 | Issued | 2026-08-04 | 2 | SML 8 | Sabine |   |
| C10 | In our hands | 2026-08-05 | 1 | SML 8 | Sabine |   |
| C11 | Delivered the same day: in force. Assignment already lodged | 2026-08-05 | 0 | SML 9.1, 10.3 | R. Kowalski; M. Phillips | Dr. Phillips e-signs the receipt from Santa Fe |
| C12 | Assignment recorded; send to bank at once | 2026-08-10 | 3 | SML 8 | Sabine; N. Stewart | One business day to spare. No expedites (SML 8) |
| D. Kowalski fallback: SM-3902214 \$1,000,000 + CV-118240 \$1,000,000 |   |   |   |   |   |   |
| D1 | Notice of substitution received by bank | 2026-07-14 |   | Commitment 4.4 | N. Stewart | Withdraw if SM-4471820 is recorded in time |
| D2 | First Caprock release returned, signed in ink | 2026-07-24 |   | H1, Letter 2 | First Caprock Bank | Not in our control. Last safe date: Aug 5 |
| D3 | Both Managers have signed the SM-3902214 assignment | 2026-07-20 |   | B9 | M. Phillips; R. Kowalski |   |
| D4 | Release and assignment lodged together | 2026-07-24 | 0 | SML 10.4 | N. Stewart |   |
| D5 | Both recorded | 2026-07-29 | 3 | SML 8 | Sabine |   |
| D6 | Concho form CV-30 for CV-118240 signed in ink and uploaded | 2026-07-20 |   | C5 | R. Kowalski | Must be uploaded by July 30, before the decision on the new policy is known |
| D7 | Recorded | 2026-07-29 | 7 | Concho service notes | Concho | Next premium Nov 1 falls inside the 120 days: keep it paid |
| D8 | Summaries and acknowledgments sent to bank | 2026-07-30 | 1 | Commitment 4.2 | N. Stewart |   |
| Deadline test |   |   |   |   |   |   |
|   | Route | Recorded by | Days to spare | Result |   |   |
|   | Dominguez, new policy | 2026-07-23 | 13 | In time |   |   |
|   | Phillips, substitute | 2026-07-23 | 13 | In time |   |   |
|   | Phillips, new policy (decision date only) | 2026-08-17 | -4 | Misses the deadline |   |   |
|   | Kowalski, new policy | 2026-08-10 | 1 | In time |   |   |
|   | Kowalski, fallback | 2026-07-29 | 9 | In time |   |   |

**Sheet: Line and age check**

| Total line, age and requirement check |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sabine: age nearest birthday, all Sabine cover on the life. Northern Prairie: age last birthday, its own cover only. |   |   |   |   |   |   |   |   |
| Policy | Insured | Date of birth | Signed | Age | Total line | Requirements by the insurer's grid | Held or requested today | Gap |
| SM-4471820 | R. Kowalski | 1967-11-11 | 2026-06-18 | 59 | 3000000 | MD, blood/urine, ECG, APS; two years' tax returns; supplement | PM, blood/urine and ECG booked 7/30; supplement | MD exam, APS, financials |
| SM-4471833 | M. Phillips | 1974-03-02 | 2026-06-18 | 52 | 1200000 | PM, blood/urine, ECG; supplement | All received | None in the grid. Open medical matter |
| SM-4471846 | C. Dominguez | 1979-04-12 | 2026-06-18 | 47 | 1000000 | PM, blood/urine | All received | None |
| SM-4473105 | C. Dominguez | 1979-04-12 | 2026-07-02 | 47 | 2000000 | PM, blood/urine, ECG; supplement | PM, blood/urine, supplement | ECG |
| SM-4472960 | C. Marquez | 1986-12-05 | 2026-06-30 | 40 | 500000 | PM, blood/urine | Exam received; specimen untested | HIV consent releases the specimen |
| SM-4472538 | R. Carr | 1991-05-20 | 2026-07-14 | 35 | 750000 | PM, blood/urine | All received | None in the grid. Replacement |
| NPL-26-00811 | R. Kowalski | 1967-11-11 | 2026-06-18 | 58 | 1500000 | Paramed, blood/urine, ECG | None | All three; met by the 7/21 exam |
| NPL-26-00812 | M. Phillips | 1974-03-02 | 2026-06-18 | 52 | 1200000 | Paramed, blood/urine, ECG | Sabine exam accepted | None in the grid. Open medical matter |
| NPL-26-00827 | T. Clark | 1982-09-30 | 2026-07-15 | 43 | 1000000 | Paramed, blood/urine; VA records for cause | Exam of 2/10; records returned | New exam; VA records |
| Conditional receipts and cover today |   |   |   |   |   |   |   |   |
| Receipt | Insured | Amount | Date |   | Total line then | Coverage? | Reason | Ends |
| CR-20911 | R. Kowalski | 11860 | 2026-06-18 |   | 3000000 | No | Total line over \$1,000,000 (Guide 7.1) | Money refundable or applied on delivery (7.4) |
| CR-20912 | M. Phillips | 3412 | 2026-06-18 |   | 1200000 | No | Total line over \$1,000,000 (Guide 7.1) | Money refundable or applied on delivery (7.4) |
| CR-20913 | C. Dominguez | 2180 | 2026-06-18 |   | 1000000 | Yes, conditional | Within the limit. Cover for \$1,000,000 from the 6/24 exam (7.2) | Delivery, decline or 8/17/2026 (60 days), whichever is first (7.3) |
| Employer notice and consent: correct maximum for each person |   |   |   |   |   |   |   |   |
| Person |   | Existing owned | New, Sabine |   | New, N. Prairie | Correct maximum | On file | Action |
| R. Kowalski |   | 1000000 | 2000000 |   | 1500000 | 4500000 | \$2,000,000, he signed both sides | New form C3 |
| M. Phillips |   | 0 | 1200000 |   | 1200000 | 2400000 | \$2,400,000, correct | None |
| C. Dominguez |   | 0 | 2000000 |   | 0 | 2000000 | \$1,000,000, unsigned by him | New form D1 |
| T. Clark |   | 0 | 0 |   | 1000000 | 1000000 | \$1,000,000, correct | None |
| C. Marquez |   | 0 | 500000 |   | 0 | 500000 | None | New form E2 |
| R. Carr |   | 0 | 0 |   | 0 | 0 | Not needed: she owns her policy | None |

**Sheet: Calendar**

| Holidays used in the calculations, and assumptions |   |
|---|---|
| Business days are Monday to Friday, excluding these dates. |   |
| Holiday | Name |
| 2026-05-25 | Memorial Day |
| 2026-06-19 | Juneteenth (bank and Northern Prairie only) |
| 2026-07-03 | Independence Day, observed |
| 2026-09-07 | Labor Day |
| Assumptions |   |
| • | Insurer and vendor times are the published standards and usual turnarounds, not promises. Approval as applied for is assumed wherever a later date is shown. |
| • | CV-140772: the file gives no grace period. One month from June 20 is the Texas statutory minimum. Confirm with Concho when paying. |
| • | The stress echo and follow-up of Dr. Phillips are known only from the practice calendar. She is to confirm them before either notice is sent. |
| • | VA Form 10-5345 is the VA's standard release to a third party. The vendor sheet says only "see facility": confirm with the Bonham office on July 14. |
| • | The 2024 tax return is held here according to Dr. Kowalski. It is not in the papers transferred: locate it today. |
| • | The employer-owned life consent bears on income tax (Internal Revenue Code section 101(j)). The practice's tax adviser should confirm the position, including for the 2019 policy SM-3902214, for which no consent is in the file. |
| • | No 2026 holiday other than those listed falls between July 13 and September 7. |

## 2\_Signature\_packet\_CTVP.docx

[Open the file](output/2_Signature_packet_CTVP.docx) · Word document, 56 KB

#### Signature packet: Cross Timbers Veterinary Partners, PLLC

Work order SA-26-0713-02. Prepared July 13, 2026. Cover list for Nicholas Stewart; keep it in the office.

Every form is complete except for signatures and signing dates. Send each section only to the person named on it. Section B and items A7 and A9 contain Dr. Phillips's private medical information, and sections F and G are personal: none of these goes through the practice office or to the bank. "Ink" means a pen signature; "E" means an e-signature is accepted. MP is Dr. Phillips and RK is Dr. Kowalski.

**A. Nicholas Stewart**

| **Item** | **Form and purpose**                             | **Signers, in order**       | **How** | **Sign by**                | **Then send to**        |
|----------|--------------------------------------------------|-----------------------------|---------|----------------------------|-------------------------|
| A1       | SA-21 records, Lakewood (Kowalski, SM-4471820)   | Stewart                     | E       | Mon 7/13, 3:00 pm          | Records vendor          |
| A2       | SA-20 physician exam, Dallas 7/21 (Kowalski)     | Stewart                     | E       | Mon 7/13                   | Trinity Valley          |
| A3       | SA-20 ECG only, Denton 7/21 (Dominguez)          | Stewart                     | E       | Mon 7/13                   | Trinity Valley          |
| A4       | SA-20 paramedical exam, Denton 7/20 (Clark)      | Stewart                     | E       | Mon 7/13                   | Trinity Valley          |
| A5       | SA-27 replacement answer (Carr, SM-4472538)      | Stewart                     | E       | Mon 7/13                   | Sabine, today           |
| A6       | SA-30 return and reissue (Dominguez, SM-4471846) | Stewart, after D1 is signed | E       | Tue 7/14                   | Sabine, with policy     |
| A7       | SA-30 hold and extend (Phillips, SM-4471833)     | Stewart, with B1            | E       | Tue 7/14                   | Sabine, with B1         |
| A8       | SA-21 records, VA Bonham (Clark)                 | Stewart, after G1 and G3    | E       | Wed 7/15, 3:00 pm          | Records vendor, with G3 |
| A9       | SA-21 records, Trinity Heart (Phillips)          | Stewart                     | E       | Order Wed 7/29, not before | Records vendor          |

**B. Maxine Phillips (private)**

| **Item** | **Form and purpose**                                | **Signers, in order**       | **How** | **Sign by**       | **Then send to**                       |
|----------|-----------------------------------------------------|-----------------------------|---------|-------------------|----------------------------------------|
| B1       | SA-27 change in medical answer, SM-4471833          | Phillips, Stewart           | E       | Tue 7/14          | Sabine, with A7                        |
| B2       | SA-27 change in medical answer, NPL-26-00812        | Phillips, Stewart           | E       | Tue 7/14          | Northern Prairie                       |
| B3       | SA-14 corrected owner signature, SM-4471820         | Phillips, Kowalski, Stewart | E       | Tue 7/14; RK 7/15 | Sabine                                 |
| B4       | SA-14 corrected owner signature, NPL-26-00811       | Phillips, Kowalski, Stewart | E       | Tue 7/14; RK 7/15 | Northern Prairie                       |
| B5       | SA-14 question 9, SM-4471833                        | Phillips, Kowalski, Stewart | E       | Tue 7/14; RK 7/20 | Sabine                                 |
| B6       | SA-14 question 9, NPL-26-00812                      | Phillips, Kowalski, Stewart | E       | Tue 7/14; RK 7/20 | Northern Prairie                       |
| B7       | SA-33 assignment, SM-4471846 (Dominguez)            | Phillips, Kowalski          | Ink     | MP 7/14; RK 7/20  | Sabine, 7/20                           |
| B8       | SA-33 assignment, SM-4471820 (Kowalski, new)        | Phillips, Kowalski          | Ink     | MP 7/14; RK 7/20  | Sabine, 7/20                           |
| B9       | SA-33 assignment, SM-3902214 (Kowalski, 2019)       | Phillips, Kowalski          | Ink     | MP 7/14; RK 7/20  | Sabine, with H1                        |
| B10      | SA-33 assignment, SM-4471833 (Phillips, new)        | Phillips, Kowalski          | Ink     | MP 7/14; RK 7/20  | Hold in office until policy is cleared |
| B11      | Concho form CV-30, policy CV-140772 (not in master) | Phillips                    | Ink     | Tue 7/14          | Concho upload                          |

**C. Raul Kowalski**

| **Item** | **Form and purpose**                                | **Signers, in order**       | **How** | **Sign by**         | **Then send to**         |
|----------|-----------------------------------------------------|-----------------------------|---------|---------------------|--------------------------|
| C1       | SA-24 HIV testing consent, Sabine                   | Kowalski                    | E       | Wed 7/15; last 7/20 | Sabine                   |
| C2       | SA-24 HIV testing consent, Northern Prairie         | Kowalski                    | E       | Wed 7/15; last 7/20 | Northern Prairie         |
| C3       | SA-11 employer notice and consent, \$4,500,000      | Kowalski, Phillips          | E       | RK 7/15; MP 7/14    | Practice file; copy here |
| C4       | SA-14 question 9, SM-4471820                        | Kowalski, Phillips, Stewart | E       | RK 7/15; MP 7/14    | Sabine                   |
| C5       | Concho form CV-30, policy CV-118240 (not in master) | Kowalski                    | Ink     | Mon 7/20            | Concho upload            |

**D to H. Other signers**

| **Item** | **Form and purpose**                                      | **Signers, in order**                  | **How**   | **Sign by**             | **Then send to**           |
|----------|-----------------------------------------------------------|----------------------------------------|-----------|-------------------------|----------------------------|
| D1       | SA-11 employer notice and consent, \$2,000,000            | Dominguez, Phillips                    | E         | Tue 7/14                | Practice file; releases A6 |
| E1       | SA-24 HIV testing consent (releases the laboratory hold)  | Marquez                                | E         | Tue 7/14; last Wed 7/15 | Sabine, same day           |
| E2       | SA-11 employer notice and consent, \$500,000              | Marquez, Phillips                      | E         | Tue 7/14; last Wed 7/15 | Practice file; copy here   |
| F1       | SA-40 replacement notice                                  | Carr, Stewart                          | E         | Tue 7/14, before F2     | Sabine, with F2            |
| F2       | New Sabine application (instruction sheet)                | Carr, Stewart                          | E, portal | Tue 7/14                | Sabine                     |
| G1       | New Northern Prairie application (instruction sheet)      | Clark, Phillips, Stewart, all in Texas | E, portal | Wed 7/15                | Northern Prairie           |
| G2       | SA-24 HIV testing consent, new application                | Clark                                  | E         | Wed 7/15                | Northern Prairie           |
| G3       | VA Form 10-5345, release to a third party (not in master) | Clark                                  | Ink       | Wed 7/15                | Records vendor, with A8    |
| H1       | SA-34 release of assignment, SM-3902214                   | First Caprock Bank officer             | Ink       | Fri 7/24                | Sabine, with B9            |

**Do not send or sign yet**

- Northern Prairie illustration, NPL-26-00812 (Phillips). The insurer issues as soon as it is signed. Hold it until Northern Prairie has replied in writing to B2.

- Delivery of SM-4471833 (Phillips). Hold the policy in the office. No Statement of Good Health or delivery receipt until Sabine releases it in writing.

- Delivery of the July 1 policy SM-4471846 (Dominguez). Return it under A6. The reissued policy is delivered July 20 with Sabine's own Statement of Good Health (Dr. Dominguez) and delivery receipt (Dr. Kowalski, Manager).

- Old forms to withdraw: the \$2,000,000 Kowalski consent of June 18 and the \$1,000,000 Dominguez consent in his tray. C3 and D1 replace them.

- Consents already correct, no new form: Phillips (\$2,400,000) and Clark (\$1,000,000).

- The bank's street address is not in the file. The assignments show "Denton, Texas"; the bank is asked to confirm in the letter whether it wants more.

#### Section A. Nicholas Stewart, producer

Sign A1 to A5 this afternoon. A1 must reach the records vendor by 3:00 p.m. to count as ordered today. A6 to A9 wait for the event shown.

| **Item** | **What you sign**                                  | **How** | **When**                      |
|----------|----------------------------------------------------|---------|-------------------------------|
| A1       | Records request, Lakewood Internal Medicine        | E       | Mon 7/13, by 3:00 pm          |
| A2       | Examination order, Dr. Kowalski                    | E       | Mon 7/13                      |
| A3       | Examination order, Dr. Dominguez                   | E       | Mon 7/13                      |
| A4       | Examination order, Dr. Clark                       | E       | Mon 7/13                      |
| A5       | Notice to Sabine, Dr. Carr                         | E       | Mon 7/13                      |
| A6       | Reissue request, Dr. Dominguez                     | E       | Tue 7/14, after D1            |
| A7       | Hold and extension request, Dr. Phillips (private) | E       | Tue 7/14, with B1             |
| A8       | Records request, VA Bonham                         | E       | Wed 7/15, by 3:00 pm, with G3 |
| A9       | Records request, Trinity Heart (private)           | E       | Order Wed 7/29                |

- You also sign as producer on B1 to B6, C4, F1, and in the portals for F2 and G1.

**Packet item A1**

#### Medical Records Request

Form SA-21. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

| Patient and date of birth                   | Raul Kowalski, DVM, born 11/11/1967                                                                                                                                      |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Facility or physician                       | Lakewood Internal Medicine, Dallas                                                                                                                                       |
| Insurer and application no.                 | Sabine Mutual Life, SM-4471820                                                                                                                                           |
| Records wanted and period                   | Attending physician's statement: complete office records, test results and medication history for the last five years, July 2021 to date, including the March 2026 visit |
| Authorization relied on (form, date signed) | Authorization to Obtain Information in application SM-4471820, signed June 18, 2026 (valid 24 months)                                                                    |
| Date to be ordered                          | July 13, 2026, before 3:00 p.m. Usual turnaround 8 business days: July 23                                                                                                |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Ordered by (producer) Nicholas Stewart, TX lic. 1102964

**Packet item A2**

#### Examination Order

Form SA-20. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

[TABLE]

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Ordered by (producer) Nicholas Stewart, TX lic. 1102964

**Packet item A3**

#### Examination Order

Form SA-20. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

| Examinee and date of birth                 | Chidi Dominguez, DVM, born 04/12/1979                                                |
|--------------------------------------------|--------------------------------------------------------------------------------------|
| Insurer(s), application no(s).             | Sabine Mutual Life, SM-4473105                                                       |
| Services ordered                           | Resting ECG only. Examination, blood and urine of June 24, 2026 are already accepted |
| Date, time and site                        | Tuesday, July 21, 2026, 10:00 a.m., Trinity Valley Paramedical, Denton               |
| Existing hold or booking to move or cancel | The July 21, 7:00 a.m. Dallas hold in this name is moved to Raul Kowalski (item A2)  |
| Instructions to examinee                   | Bring photo ID. About this appointment: one ECG, no blood sample                     |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Ordered by (producer) Nicholas Stewart, TX lic. 1102964

**Packet item A4**

#### Examination Order

Form SA-20. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

| Examinee and date of birth                 | Tyrone Clark, DVM, born 09/30/1982                                                                                                                              |
|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Insurer(s), application no(s).             | Northern Prairie Life, new application replacing NPL-26-00827 (number to follow from the portal on July 15)                                                     |
| Services ordered                           | Paramedical examination, blood and urine                                                                                                                        |
| Date, time and site                        | Monday, July 20, 2026, 7:00 a.m., Trinity Valley Paramedical, Denton                                                                                            |
| Existing hold or booking to move or cancel | None                                                                                                                                                            |
| Instructions to examinee                   | Bring photo ID. Follow the preparation instructions sent by Trinity Valley. Sign the new application and HIV testing consent on July 15, before the appointment |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Ordered by (producer) Nicholas Stewart, TX lic. 1102964

**Packet item A5**

#### Notice to Insurer: Change in Application Answers or Insurability

Form SA-27. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

| Insurer and policy or application no.                          | Sabine Mutual Life, SM-4472538                                                                                                                                                                                    |
|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Proposed insured                                               | Rosa Carr, DVM                                                                                                                                                                                                    |
| Status of policy (pending, approved, issued and not delivered) | Pending, in underwriting. Decision due July 14, 2026                                                                                                                                                              |
| Question(s) affected                                           | Question 10 (replacement). Answered "No" on June 25, 2026                                                                                                                                                         |
| Information now known, its source and date                     | Dr. Carr intends to end Concho Valley Life policy CV-166031 (\$500,000, issued 2021) once the new policy is in place. Source: her email to Edward Thompson, June 30, 2026                                         |
| Action asked of the insurer                                    | Do not decide or issue on this application. A new application with question 10 answered "Yes" and a signed Texas replacement notice (SA-40) will follow. Please use the examination of June 29, 2026 (Guide 11.1) |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Proposed insured (where the insured is giving the information) Not needed: the producer is giving the information

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Producer Nicholas Stewart, TX lic. 1102964

**Packet item A6**

#### Policy Service Request: Undelivered Policy

Form SA-30. Swiss Avenue Practice Insurance, LLC, Dallas, Texas

| Insurer and policy no.                          | Sabine Mutual Life, SM-4471846                                                                                                                                                                                                                                                           |
|-------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Insured                                         | Chidi Dominguez, DVM                                                                                                                                                                                                                                                                     |
| Owner                                           | Cross Timbers Veterinary Partners, PLLC                                                                                                                                                                                                                                                  |
| Issue date and end of delivery period           | Issued July 1, 2026. Delivery period ends July 31, 2026                                                                                                                                                                                                                                  |
| Request (hold, extend, reissue, return, refund) | Return and reissue with a current issue date (Guide 9.4). The undelivered policy is returned with this request                                                                                                                                                                           |

… (the rest is in the original file)

## 3\_Memorandum\_to\_N\_Stewart.docx

[Open the file](output/3_Memorandum_to_N_Stewart.docx) · Word document, 41 KB

**MEMORANDUM**

**To:** Nicholas Stewart, Principal **Date:** Monday, July 13, 2026 **Work order:** SA-26-0713-02  
**Re:** Cross Timbers Veterinary Partners: nine pending life cases and the bank's August 11 deadline. Confidential: contains medical information.

##### 1. The answer

**The bank can have cover for the full \$4,200,000 by its cut-off, 3:00 p.m. on Tuesday, August 11, but not by the plan handed over.** Dr. Phillips's new policy cannot be ready in time. Dr. Kowalski's can be, with one business day to spare. I recommend using existing policies for her and, as a precaution, for him. The bank must receive notice of that by **Friday, July 24**. Nothing meets the bank's terms today.

[TABLE]

##### 2. Why the plan handed over does not work

- **Phillips.** The practice calendar shows a stress echo on July 9 and a visit on July 28 to go over the results. Neither insurer knows. Sabine will not release a policy while a test or follow-up is open, so she cannot sign its health statement and the policy stays here. Northern Prairie approved her the same day without knowing; signing its illustration would trigger issue, so it must not go out.

- **Phillips, existing policy.** CV-140772 is paid only to June 20 and she means to let it lapse. The file gives no grace period; one month, July 20, is the Texas minimum. It is her only cover the bank can use: her trust owns the other policy, and group cover cannot be assigned.

- **Kowalski.** Sabine counts the \$1,000,000 it already insures, which the application left out. The total is \$3,000,000 at age 59. That requires a physician's exam (not the paramedical booked July 30), his doctor's records and two years of financials. He also signed for the practice on his own life. July 21 is the only date that works: July 23 gives August 12. He is due at the bank's appraisal in Gainesville at 8:30 that morning, so Dr. Phillips must attend it and move her surgery.

- **Dominguez.** The policy was issued without his signed employer-owned insurance consent, which can make the proceeds taxable to the practice. It has not been delivered, so it can be returned and reissued after he signs. The consent must also show \$2,000,000, not \$1,000,000.

- **Assignments.** The Company Agreement requires both Managers' signatures above \$250,000. Dr. Kowalski's alone is not enough. First Caprock's 2019 assignment of SM-3902214 was never released, although the note was paid in January 2025.

**What could still go wrong.** If the Concho premium is missed, there is no cover on Dr. Phillips that the bank will accept, and the loan condition fails. If Dr. Kowalski misses July 21, or First Caprock has not released SM-3902214 by August 5, one of his two routes closes. His Concho assignment must be lodged by July 30, a day before Sabine is expected to decide, so it has to go in as a precaution. Dr. Dominguez has no fallback, but he has 13 business days to spare.

##### 3. The other policies

[TABLE]

**Cover today.** Only Dr. Dominguez has any: \$1,000,000 under his receipt since June 24, until delivery or August 17 at the latest. The Kowalski and Phillips receipts give none, because each total exceeds \$1,000,000. The notice answers Ms. Ramos accordingly.

##### 4. Decisions I need from you

|     | **Decision**                                                   | **Recommendation**                                                                                                                                                                   |
|-----|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Substitution notice to the bank for both principals (Letter 1) | **Approve.** It can be withdrawn. It names two personal policies, so hold it until each owner agrees: ask Dr. Phillips today, Dr. Kowalski by email. Send tomorrow; July 24 is final |
| 2   | Report Dr. Phillips's test to both insurers (B1, B2)           | **Approve.** Speak to her first; she confirms the facts and signs tomorrow. If she has not signed by July 16, report it yourself                                                     |
| 3   | Return the Dominguez policy rather than deliver it now (A6)    | **Approve.** It costs about a week, and his temporary cover continues                                                                                                                |
| 4   | Dr. Clark's Oklahoma application                               | **Tell Northern Prairie plainly** (Letter 4) and act as producer on the new one. Notify our errors and omissions insurer of this and the two invalid receipts, and consider counsel  |
| 5   | Premiums held on invalid receipts                              | **Leave** Dr. Kowalski's \$11,860, to be applied on delivery August 5. **Offer a refund** of the \$3,412 for Dr. Phillips                                                            |
| 6   | Your attendance in Denton                                      | **July 14, 12:15 p.m. and July 20, 3:30 p.m.** in person; July 15, 12:15 p.m. can be by portal                                                                                       |

##### 5. Order of work this week

[TABLE]

##### 6. Assumptions and points to check

- Insurer times are published standards, not promises. Sabine does not expedite business cases. I have assumed approval as applied for; a rated or declined case for Dr. Kowalski means using the fallback.

- Dr. Phillips must e-sign Dr. Kowalski's delivery receipt from Santa Fe on August 5. No other Manager may, and a day's delay uses up the spare day.

- Dr. Dominguez and Dr. Carr have appointments all day Tuesday and will need a short break at 12:15.

- Not in the file: the bank's and First Caprock's street addresses, the 2024 tax return Dr. Kowalski says we hold, and a consent for the 2019 policy on his life.

- The consent and tax points are for the practice's own adviser to confirm.

- Dr. Phillips's medical information must stay out of anything sent to the practice or the bank. The notice and Letter 1 omit it.

## 4\_Notice\_to\_practice.docx

[Open the file](output/4_Notice_to_practice.docx) · Word document, 38 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

**To:** Brittany Ramos, Office Manager, for all six people named below **Date:** July 13, 2026  
**From:** Nicholas Stewart, Principal (nicholas.stewart@swissavenuepractice.com)

**Life insurance: who has to be where, when, and what to sign**

**Is everyone covered now? No.** None of the new policies is in force yet. One, the loan policy on Dr. Dominguez (\$1,000,000), gives temporary cover until it is delivered, and no later than August 17. The checks for the policies on Dr. Kowalski and Dr. Phillips cleared, but they do not give cover yet. The insurer is holding that money and it can be refunded. **Please keep every policy you already have, and keep paying for it, until I confirm otherwise in writing.**

| **Who**           | **Where and when**                                   | **What to do or sign**                                                                                        |
|-------------------|------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| **Dr. Kowalski**  | By **Wed, July 15**: by email                        | E-sign the forms I send.                                                                                      |
|                   | **Mon, July 20**, 3:30 p.m., practice                | Sign the bank assignments in ink. Sign for the practice when the Dominguez policy is delivered.               |
|                   | **Tue, July 21**, 7:00 a.m., Trinity Valley, Dallas  | Insurance exam. Bring photo ID. This replaces July 30, which is cancelled. The date cannot move.              |
| **Dr. Phillips**  | **Tue, July 14**, 12:15 p.m., practice               | Sign as Manager, some in ink.                                                                                 |
|                   | **Wed, July 15**, in Denton: by email                | E-sign Dr. Clark's application for the practice.                                                              |
|                   | **Tue, July 21**, 8:30 a.m., Gainesville             | Meet the bank's appraiser in place of Dr. Kowalski.                                                           |
|                   | **Wed, August 5**: by email                          | One e-signature for the practice.                                                                             |
| **Dr. Dominguez** | **Tue, July 14**, 12:15 p.m., practice               | Sign a new practice form. Bring the one in your tray, unsigned.                                               |
|                   | **Mon, July 20**, 3:30 p.m., practice                | Receive your loan policy and sign the insurer's statement.                                                    |
|                   | **Tue, July 21**, 10:00 a.m., Trinity Valley, Denton | Short insurance appointment. Bring photo ID.                                                                  |
| **Dr. Clark**     | **Wed, July 15**, 12:15 p.m., practice               | Sign a new application and other forms. This must be done in Texas.                                           |
|                   | **Mon, July 20**, 7:00 a.m., Trinity Valley, Denton  | Insurance exam. Bring photo ID.                                                                               |
| **Mr. Marquez**   | **Tue, July 14**, 12:15 p.m., practice               | Sign two short forms. Last chance: **Wed, July 15, before 5:00 p.m.** They cannot wait until after your trip. |
| **Dr. Carr**      | **Tue, July 14**, 12:15 p.m., practice               | Sign personal papers with me. I will write to you separately.                                                 |

**Later dates to keep free:** Dr. Carr, July 28. Mr. Marquez and Dr. Kowalski, July 30. Dr. Kowalski, August 5. Dr. Dominguez and Dr. Kowalski, August 6. These are for delivering policies. First premiums are due then, so please have the checkbook ready; I will confirm times and amounts.

**Brittany, please:**

- Move or cover Dr. Phillips's July 21 surgery block. Take the July 30 insurance exam off Dr. Kowalski's calendar.

- Ask the CPA for the 2025 tax extension and the year-end income statement and balance sheet, to reach me by Friday, July 17.

- **The bank's papers:** we send them, straight to Trinity Forks Bank, with a copy to you. You need send nothing.

Please bring private questions to me directly, not to the office.

## 5\_Letters/Letter\_01\_Trinity\_Forks\_Bank.docx

[Open the file](output/5_Letters/Letter_01_Trinity_Forks_Bank.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 14, 2026

Trinity Forks Bank  
Loan Closing Department  
Denton, Texas

Dear Sir or Madam:

**Re: SBA 7(a) loan no. TFB-7A-26-0418, Cross Timbers Veterinary Partners, PLLC. Notice of substitution under section 4.4 and status of item 4**

This is written notice of substitution under section 4.4 of your commitment letter of June 12, 2026, given for the Borrower. Please substitute these existing individual policies for up to 120 days after Closing:

[TABLE]

The notice for Dr. Kowalski is a precaution. We expect his new Sabine Mutual policy, SM-4471820 for \$2,000,000, to be approved, in force and recorded by August 10. If it is, we will withdraw that part of the notice. SM-3902214 carries an assignment to an earlier lender, which is being released.

For Dr. Dominguez we will send the new Sabine Mutual policy, SM-4471846 for \$1,000,000. We expect its recorded assignment about July 23.

None of these assignments is recorded today. We will send you directly, with a copy to the Borrower, the policy or certified summary and the insurer's written acknowledgment for each policy, before 3:00 p.m. on Tuesday, August 11, 2026. This also answers your message of July 10.

Please confirm in writing by Friday, July 17 that:

- you received this notice on time and will accept these policies if assigned and acknowledged;

- the assignee should read "Trinity Forks Bank, its successors and assigns", and the street address to be shown;

- Dr. Phillips may attend the July 21 appraisal walk-through as the Borrower's Manager in place of Dr. Kowalski.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Copy: Raul Kowalski, DVM, and Maxine Phillips, DVM, Managers

## 5\_Letters/Letter\_02\_First\_Caprock\_Bank.docx

[Open the file](output/5_Letters/Letter_02_First_Caprock_Bank.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 14, 2026

First Caprock Bank  
Loan Servicing

Dear Sir or Madam:

**Re: Release of collateral assignment, Sabine Mutual Life policy SM-3902214**

Cross Timbers Veterinary Partners, PLLC owns this \$1,000,000 policy on the life of Raul Kowalski, DVM. It was assigned to your bank in May 2019 as security for an equipment note. The practice tells us the note was paid in full in January 2025. The insurer still shows your assignment.

Please have an authorized officer sign the enclosed release **in ink**, with name and title, and return it to us. A scan by email is enough to begin, with the original to follow. The insurer does not accept an electronic signature.

**We need the signed release by Friday, July 24, 2026.** The policy must be assigned to another lender for a loan closing on August 14, and the insurer cannot record that until yours is released.

If your records show anything still owing, or you need a copy of the paid note, please tell us at once. The practice's authority for this request is below.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

**Authorized for Cross Timbers Veterinary Partners, PLLC:** please deal with Swiss Avenue Practice Insurance, LLC on this release.  
  
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_  
Maxine Phillips, DVM, Manager

Enclosures: Release of Collateral Assignment, form SA-34 (packet item H1)

Copy: Raul Kowalski, DVM, and Maxine Phillips, DVM, Managers

## 5\_Letters/Letter\_03\_Sabine\_Mutual.docx

[Open the file](output/5_Letters/Letter_03_Sabine_Mutual.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

New Business  
Sabine Mutual Life Insurance Company

Dear Sir or Madam:

**Re: Cross Timbers Veterinary Partners cases: new producer contact and corrections**

Edward Thompson is on leave. I am the producer on these cases from today (Texas license 1102964). Please send all notices to me.

**SM-4472538, Carr. Please do not decide this case tomorrow.** The replacement answer was incorrect. Form SA-27 is enclosed. A new application and the Texas replacement notice will follow on July 14.

**SM-4471820, Kowalski.** The application left out SM-3902214. The total line is \$3,000,000 at insurance age 59, so we are supplying what Guide sections 3.1 and 6.2 require:

- physician examination, blood, urine and ECG on July 21 in Dallas; the July 30 paramedical examination is cancelled;

- attending physician's statement from Lakewood Internal Medicine, ordered today;

- corrected owner signature page, question 9 amendment and HIV testing consent, by July 20;

- 2024 business return, and the 2025 extension with year-end income statement and balance sheet, by July 24.

Please add these to your report and tell me by July 15 if you will need anything else. The policy secures a loan, and the bank needs its recorded assignment by August 11.

**SM-4471846, Dominguez.** I will return this undelivered policy on July 14 with a request to reissue it at a current date. Please keep the premium and receipt CR-20913 in place.

**SM-4473105, Dominguez.** The total line is \$2,000,000, so an ECG is required. It is booked for July 21.

**SM-4472960, Marquez.** The specimen of July 8 is on hold H7. We expect to upload the signed consent on July 14. Please release the specimen the same day and confirm to me by July 16. It must not be destroyed on July 22.

**Receipts CR-20911 and CR-20912.** Money was taken although each total line exceeded \$1,000,000. We understand that neither receipt gives coverage. Please hold both sums until you have our instructions.

**SM-3902214, Kowalski.** A release by First Caprock Bank and a new assignment to Trinity Forks Bank will be lodged together. Please confirm the recording date of the 2019 assignment and prepare certified policy summaries for this policy and SM-4471846.

I will write separately about SM-4471833.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: form SA-27, SM-4472538 (packet item A5)

## 5\_Letters/Letter\_04\_Northern\_Prairie.docx

[Open the file](output/5_Letters/Letter_04_Northern_Prairie.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

Case Management  
Northern Prairie Life Assurance Company

Dear Sir or Madam:

**Re: NPL-26-00827 (Clark) and NPL-26-00811 (Kowalski)**

Edward Thompson is on leave. I am the producer on the Cross Timbers Veterinary Partners cases from today (Texas license 1102964). Please send all notices to me.

**NPL-26-00827, Clark.** This application cannot stand under PG-118, sections 2.A and 2.B. The owner's signature was given in Durant, Oklahoma, where Mr. Thompson is neither licensed nor appointed. It was also given by the practice administrator, who has no authority to sign.

- A new application will be signed in Denton, Texas on July 15 by Dr. Clark and by Dr. Maxine Phillips, Manager. Please close the present file when it arrives.

- A new examination with blood and urine is booked for July 20, because the examination of February 10 will be over six months old before issue.

- The Bonham VA facility needs its own authorization form. Dr. Clark will sign it on July 15 and we will then order the records. Please do not send the insurer authorization again.

**NPL-26-00811, Kowalski.** The owner's signature was given by Dr. Chidi Dominguez, who ceased to be a Manager on December 31, 2024. A corrected signature page (NP-77) signed by Dr. Phillips will follow this week, with your HIV testing consent signed by Dr. Kowalski.

- He will have a physician examination, blood, urine and ECG for Sabine Mutual on July 21. Please accept these in place of your own under section 3.C.

- Please tell me by July 17 who signed for the owner on the business questionnaire and the illustration you received on June 23. If it was Dr. Dominguez, Dr. Phillips will sign again.

I will write separately about NPL-26-00812. Please do not issue that policy before you hear from me.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

## 5\_Letters/Letter\_05\_Kowalski.docx

[Open the file](output/5_Letters/Letter_05_Kowalski.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Personal**

Raul Kowalski, DVM  
By email

Dear Dr. Kowalski:

**Re: Your policies: you are not yet covered by the new ones, and what I need from you**

I have taken over from Edward Thompson. You asked whether you are covered. **The new policies do not cover you yet.** The practice's \$11,860 check cleared, but the receipt gives no cover, because your total with Sabine Mutual is above its \$1,000,000 limit for a receipt. Your existing policies are unaffected. The practice can have the \$11,860 back on request, and also the \$3,412 paid on Dr. Phillips's loan policy. I suggest leaving yours to be applied when the policy is delivered.

**By Wednesday, July 15, by e-signature:** two HIV testing consents, a new employer consent, and three corrected application pages. Dr. Phillips signs for the practice, because you may not do so on insurance on your own life.

**Monday, July 20, 3:30 p.m., at the practice:** ink signatures on the bank assignments, and delivery of Dr. Dominguez's policy.

**Tuesday, July 21, 7:00 a.m., Trinity Valley, Dallas:** a physician's examination, with photo ID. The July 30 appointment was the wrong type and is cancelled. No later date meets the bank's deadline, so Dr. Phillips is asked to meet the appraiser in Gainesville.

**Wednesday, August 5:** please stay in Denton. We expect to deliver your policy that day, and it must be signed for the same day.

**A backup I recommend.** If your new policy runs even two days late, the bank will not accept it. Its commitment letter allows two existing policies instead: the practice's SM-3902214 and your own Concho Valley CV-118240, \$1,000,000 each. This means assigning your own policy to the bank. While it is assigned, the bank would be paid first and your wife would receive only what is left, so please discuss it with her. If the new policy is ready in time, I will ask the bank to release yours. If not, it stays assigned for up to 120 days after closing, and its November 1 premium must be paid.

**Please reply tomorrow morning** to say whether I may name CV-118240 to the bank. The final date for that notice is July 24. Please also:

- ask your CPA to send me the 2025 extension and year-end income statement and balance sheet by Friday, July 17;

- bring Concho form CV-30, from its policyholder service, on July 20, and ask Concho for a certified policy summary;

- bring the paid First Caprock note on July 20. That bank's claim on SM-3902214 was never released.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section C, with items B3 and B4

## 5\_Letters/Letter\_06\_Phillips.docx

[Open the file](output/5_Letters/Letter_06_Phillips.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Private and confidential: addressee only**

Maxine Phillips, DVM  
By personal email only

Dear Dr. Phillips:

**Re: Please pay your Concho Valley premium today, and a private matter about your applications**

I have taken over from Edward Thompson, who did not answer your message of July 6. I will also telephone you today.

**1. Please do not let your Concho Valley policy go.** CV-140772 (\$1,500,000) is paid only to June 20. Please pay by phone or online **today**, and ask for written confirmation that it is in force. I cannot tell from our file when the grace period ends, and it may be as early as July 20. The new policies do not cover you yet and may not for some time. Giving up the old policy because of the new ones would also mean starting your applications again. Please confirm to me in writing that you will keep it.

**2. Your recent medical appointments.** The practice calendar we were sent shows a test at Trinity Heart on July 9 and a follow-up on July 28. Your applications said that nothing was pending, and both insurers must be told of any change before a policy is delivered. I have prepared a short notice to each. Please correct anything that is wrong, and tell me if you were referred before June 18. I will send your records to the insurers after the July 28 visit. I will not discuss this with the practice or the bank.

**3. What this means.** Your new policies will not be ready before your holiday, or before the closing. I hold one here and cannot deliver it yet. Please do not sign any illustration, health statement or delivery receipt for them until I tell you the insurer agrees. The practice's \$3,412 check gave you no cover, and I am offering the practice a refund.

**4. The loan can still close.** The bank's commitment letter allows CV-140772 to be used instead, for up to 120 days after closing. You would assign it to the bank. While it is assigned, the bank would be paid first and your spouse would receive only what is left, so you may wish to discuss it at home. **May I give the bank the policy number, amount and owner?** It will receive no medical information.

**5. Dates.**

- **Tuesday, July 14, 12:15 p.m., at the practice:** we will sign your papers in private. Some need ink. Please bring Concho form CV-30, from its policyholder service, and ask Concho for a certified policy summary.

- **Wednesday, July 15:** e-sign Dr. Clark's application for the practice, while in Texas.

- **Tuesday, July 21, 8:30 a.m., Gainesville:** please meet the bank's appraiser in place of Dr. Kowalski, who must be examined in Dallas.

- **Wednesday, August 5:** one e-signature from Santa Fe, for Dr. Kowalski's policy. I am sorry to ask. You are the only person who can give it.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section B

## 5\_Letters/Letter\_07\_Carr.docx

[Open the file](output/5_Letters/Letter_07_Carr.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Personal**

Rosa Carr, DVM  
By personal email

Dear Dr. Carr:

**Re: Your new policy and your Concho Valley policy**

I have taken over from Edward Thompson. You told him on June 30 that you will end your Concho Valley policy, CV-166031 (\$500,000), once the new one is in place. Your application says that no policy will be replaced, so it must be corrected before Sabine Mutual decides.

**Please do not cancel Concho Valley or miss a payment yet.** You have no cover from the new policy. Keep the old one until I confirm in writing that the new one is in force. Its next premium is due September 14, so there is time.

**On Tuesday, July 14, at 12:15 p.m. at the practice**, please sign with me, in this order: the Texas replacement notice, then a new application. Your June 29 exam can be used again. I expect a decision about July 21 and delivery on July 28, when the first premium is due.

Before you sign, please consider whether the exchange is right for you:

- The old policy has a level premium to September 2041. The new one is level for 10 years.

- A new policy normally starts new periods in which the insurer can contest a claim or limit a suicide claim.

- The new policy pays Dr. Kowalski, as holder of your note, first. Your spouse receives the balance. The old policy pays your spouse.

If you decide to keep both, tell me on Tuesday. Your first application can then stand as signed.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section F

## 5\_Letters/Letter\_08\_Clark.docx

[Open the file](output/5_Letters/Letter_08_Clark.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Personal**

Tyrone Clark, DVM  
By personal email

Dear Dr. Clark:

**Re: Your application has to be signed again in Texas, and a new exam is needed**

I have taken over from Edward Thompson. I am sorry, but the application you signed at home on June 22 cannot be used. It has to be signed in Texas, and Mr. Marquez was not able to sign for the practice.

You asked whether you must repeat the physical and bloodwork. **Yes.** The insurer accepts results up to six months old on the day the policy is issued. Yours were taken on February 10, and the VA records alone will take us past August 10.

**Wednesday, July 15, 12:15 p.m., at the practice in Denton.** Before your 1:00 p.m. dentals, please sign:

- the new application and a laboratory consent;

- VA Form 10-5345, in ink, which I will have there for you. The Bonham VA returned our first request because it needs its own form. It usually takes 25 business days, so I want to send the order by 3:00 p.m. that day.

**Monday, July 20, 7:00 a.m., Trinity Valley Paramedical, Denton.** New exam, blood and urine. Please bring photo ID. You should be finished before your 9:00 a.m. appointments.

Please tell me on Wednesday about any medical visit since June 22. I expect the policy in early September. You are not covered by it until it is delivered, so please keep your VGLI. The bank loan does not depend on this policy.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section G

## 5\_Letters/Letter\_09\_Marquez.docx

[Open the file](output/5_Letters/Letter_09_Marquez.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Personal**

Charles Marquez  
Practice Administrator, Cross Timbers Veterinary Partners, PLLC  
By email

Dear Mr. Marquez:

**Re: Two forms to sign before you leave on July 16**

I have taken over from Edward Thompson. You asked whether there was anything else. **Yes: two forms were missed, and both must be signed before your trip.**

- **Laboratory consent.** The laboratory has your July 8 sample but may not test it without this form. It destroys the sample on July 22, while you are on the river, and you would have to give another.

- **Employer notice and consent, \$500,000.** The practice will own the policy, so you need to have been told of it and to have agreed before it is issued.

Please sign at the practice on **Tuesday, July 14, at 12:15 p.m.** You can also e-sign the same day from the email I send you. The last possible time is **5:00 p.m. on Wednesday, July 15**.

Nothing else is needed while you are away. I expect to deliver the policy on July 30. You are not covered by it until then.

One point for the future: the practice's Company Agreement allows only a Manager to sign for it on insurance. If you are asked to sign an insurance paper for the practice, please send it to Dr. Kowalski or Dr. Phillips.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section E

## 5\_Letters/Letter\_10\_Dominguez.docx

[Open the file](output/5_Letters/Letter_10_Dominguez.docx) · Word document, 37 KB

**Swiss Avenue Practice Insurance, LLC**

Dallas, Texas

July 13, 2026

**Personal**

Chidi Dominguez, DVM  
By email

Dear Dr. Dominguez:

**Re: The form in your tray, and your two policies**

I have taken over from Edward Thompson. You asked whether the form in your tray is important. **It is.** It is your own consent to the practice insuring you, not an owners' form. Please leave that copy unsigned and bring it to me, because the amount on it is now wrong.

The loan policy was issued before you had signed, and without that consent the practice could owe tax on the proceeds. I will therefore have the policy reissued. You have temporary cover of \$1,000,000 in the meantime, and no later than August 17.

- **Tuesday, July 14, 12:15 p.m., at the practice:** sign the new consent. It covers both policies, \$2,000,000 in all.

- **Monday, July 20, 3:30 p.m., at the practice:** I will deliver the loan policy. You sign a statement that your health has not changed and that you have had no consultation, test or treatment since your June 24 exam. If that is not so, please tell me before then.

- **Tuesday, July 21, 10:00 a.m., Trinity Valley Paramedical, Denton:** a short ECG for the second policy. Bring photo ID. Blood is not needed.

- **Thursday, August 6, before noon:** I expect to deliver the second policy. It gives no cover until then.

You were right that you are no longer a Manager. Nothing I ask you to sign is signed for the practice.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Nicholas Stewart, Principal  
Swiss Avenue Practice Insurance, LLC  
nicholas.stewart@swissavenuepractice.com

Enclosures: packet section D
