# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BIL-07A\_resubmission\_workbook\_blank.xlsx

[Open the file](inputs/BIL-07A_resubmission_workbook_blank.xlsx) · Excel workbook, 11 KB

**Sheet: WORKLIST**

| Claim Ref | Resident No. | Rx No. | Date of Service | Reject Code | Disposition | What Was Wrong | What Was Done / Fields Changed | Next Step | Owner | Follow-up Date |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: RESUB\_BATCH**

| Claim Ref | Resident No. | BIN (101-A1) | PCN (104-A4) | Group ID (301-C1) | Cardholder ID (302-C2) | Date of Birth (304-C4) | Sex | Patient Residence (384-4X) | Pharmacy Service Type (147-U7) | Date of Service (401-D1) | Rx No. (402-D2) | Fill No. (403-D3) | Product ID / NDC (407-D7) | Drug | Qty Dispensed (442-E7) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: BATCH\_CONTROL**

| BIL-07A  Batch Control |   |   |
|---|---|---|
| Pharmacy | Hudson Terrace Institutional Pharmacy |   |
| Pharmacy NPI (201-B1) | 1718402955 |   |
| Batch No. |   |   |
| Load Date |   |   |
| Prepared By |   |   |
| Claims on Queue |   |   |
| Claims in Batch |   |   |
| Claims in batch by BIN |   |   |
| BIN | Claims |   |
| Total |   |   |
| Claims by disposition |   |   |
| Code | Claims | As-Sent Gross Amt Due |
| RS |   |   |
| FB |   |   |
| OP |   |   |
| PA |   |   |
| RP |   |   |
| HD |   |   |
| CL |   |   |
| WO |   |   |
| Total |   |   |

## BIL-07\_reject\_resolution.docx

[Open the file](inputs/BIL-07_reject_resolution.docx) · Word document, 38 KB

#### BIL-07 Third-Party Reject Resolution

Hudson Terrace Institutional Pharmacy. Version 6, effective January 5, 2026. Owner: Janet Reynolds, Third-Party Billing Supervisor. Approved: Dwight Scott, RPh, Pharmacist in Charge.

##### 1. Scope

Every rejected claim on the weekly queue is worked to one disposition. Corrected claims go back as one batch on form BIL-07A, which the gateway loads Tuesday morning.

##### 2. Order of work

1.  Check pay status and level of care on the date of service. This decides who pays.

2.  Check coverage on the date of service against the eligibility run.

3.  Then work the reject itself from the fill record, claim history and payer reference.

4.  Correct the whole claim, not only the field the payer named. The batch has to stand up on its own.

##### 3. Dispositions

| **Code** | **Use when**                                                                            | **Owner of next step**               | **Follow-up date**         |
|----------|-----------------------------------------------------------------------------------------|--------------------------------------|----------------------------|
| RS       | Claim is corrected and goes in the batch                                                | Billing technician                   | Wed after load             |
| FB       | Facility pays: Part A stay, item in the rate, or supply the plan leaves to the facility | Vincent Hernandez, Facility Accounts | 5 business days after load |
| OP       | Payer outside the gateway: Medicare Part B, hospice, dialysis facility                  | Judith Weaver, Non-Gateway Billing   | 5 business days after load |
| PA       | Prior authorization or formulary change needed before anyone can pay                    | Prescriber on the order              | 1 business day after load  |
| RP       | Needs a pharmacist's clinical review                                                    | Dwight Scott, RPh                    | 1 business day after load  |
| HD       | Not payable yet and not delivered. Deliver and bill on the payable date                 | Billing technician                   | Payable date               |
| CL       | No claim is owed: already paid, or drug came back to stock                              | None                                 | None                       |
| WO       | Past the filing limit with no exception                                                 | Janet Reynolds, for write-off        | 5 business days after load |

##### 4. What technicians may enter

Technicians may correct demographic, coverage, NDC, quantity, days supply, DAW, prescriber ID, residence, SCC, packaging, PA and coordination of benefits fields when the record supports the change. The date of service is always the date dispensed and is never changed to get a claim paid.

DUR codes are entered only from a pharmacist's entry in the Clinical Intervention Log. With no entry, the claim goes to RP. Codes in use:

| **Professional service (440-E5)**    | **Result of service (441-E6)**     |
|--------------------------------------|------------------------------------|
| M0 Prescriber consulted              | 1A Filled as is, false positive    |
| MR Medication review                 | 1B Filled prescription as is       |
| R0 Pharmacist consulted other source | 1C Filled with different dose      |
| P0 Patient consulted                 | 1G Filled with prescriber approval |
|                                      | 2A Prescription not filled         |

##### 5. Filling in BIL-07A

- WORKLIST: one line for every claim on the queue, in claim ref order. Say what was wrong and what was changed, old value to new value. The line is our audit record, so another technician should be able to follow it without opening the claim.

- RESUB_BATCH: one line for each RS claim, complete, in the column order shown. Carry over fields that did not change as they were sent. Dates are CCYYMMDD, NDC is 11 digits with no dashes, character fields are stored as text. Leave a field empty when it does not apply.

- Dollar fields are not in the layout. The gateway reprices every claim when it loads.

- BATCH_CONTROL: counts and as-sent dollars have to tie to the other two tabs and to the queue. Batch number is HTIP-, the load date as MMDD, then -01.

## LTC\_payer\_reference\_2026-04.pdf

[Open the file](inputs/LTC_payer_reference_2026-04.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
LTC Payer Reference, rev. 04/06/2026. Internal use.
Page 1
LTC Payer Reference
Hudson Terrace Institutional Pharmacy, Third-Party Billing. Rev. April 6, 2026. Replaces the January 2026 sheet.
1. Routing and filing limits
Payer
BIN
PCN
Group
Member ID looks like
Filing limit from
DOS
Tri-Borough Medicare Rx (PDP)
028114
TBMRXD
TBPD26
TB + 9 digits
90 days
Palisade Advantage Institutional (HMO
I-SNP)
027563
PALMAPD
HTSNP
PAL + 8 digits
90 days
Garnet Medicare Rx Basic (PDP)
026871
GMRX
GARNETB
G + 10 digits
90 days
Metropolitan Trades Retiree Fund (EGWP)
DOS through 03/31/2026
025590
MTRF
MTRET
MT + 7 digits
90 days; old
processor takes
run-out claims to
06/30/2026
Metropolitan Trades Retiree Fund (EGWP)
DOS 04/01/2026 and later
029340
MEDDMTF
MTR0426
MT + 7 digits
(unchanged)
90 days
NYRx (NYS Medicaid pharmacy program)
004740
YHT6180K2D
leave blank
CIN: 2 letters, 5 digits, 1
letter
90 days; see section
5
EPIC (NYS Elderly Pharmaceutical
Insurance Coverage)
012345
P024012345
leave blank
EP + 8 digits
90 days
Amsterdam Heights Health PPO
023366
AHHCOM
LG40771
AHH + 9 digits
90 days
Bronxwater Health Plan (Medicaid managed
care)
024718
BWHP
MMC
BW + 8 digits
No pharmacy benefit
(medical only)
Count the filing limit from date of service to the date the batch loads. BIN, PCN and member ID are character fields; keep leading
zeros.
2. Medicare Part D plans: fields on every LTC claim
• Patient Residence (384-4X): 3 for our nursing facilities, 4 for Marble Hill House. Pharmacy Service Type (147-U7): 5 for all.
• Quantity Dispensed in NCPDP billing units (EA, ML, GM). Maximum 31 days supply.
• Residence 3, brand oral solids: 14-day supply or less. Generics and other dosage forms are exempt and need no short-cycle
code. Our 14-day cycle cards go as SCC 34 with Special Packaging Indicator 3 (pharmacy unit dose).
• Residence 3, brand oral solids that have to stay in the manufacturer's original container: SCC 21 with Special Packaging
Indicator 1 (not unit dose).
• Residence 4: no short-cycle codes and no 14-day limit. Leave SCC and packaging blank unless another SCC applies.
• Use the next open SCC position if one is already filled. Do not overwrite a short-cycle code that is right.
3. Submission Clarification Codes the Part D plans accept
SCC
Meaning
Tri-Borough
Palisade
Garnet
Metro Trades
14
LTC leave of absence
Yes
Yes
Yes
Yes
15
LTC replacement medication
Yes
No, facility cost
Yes
Yes
16
LTC emergency box / automated dispensing machine
Yes
Yes
Yes
Yes
17
LTC emergency supply remainder
Yes
Yes
Yes
Yes
18
LTC patient admit / readmit
Yes
Yes
Yes
Yes
21
LTC dispensing, 14 days or less not applicable
Yes
Yes
Yes
Yes
34
LTC dispensing, 14-day
Yes
Yes
Yes
Yes
A replacement supply a plan will not take is charged to the facility.
4. Plan notes
• Tri-Borough. Written PA decisions come back as an 11-digit authorization. Send PA Type Code 1 with the number.

--- page 2 of 2 ---
LTC Payer Reference, rev. 04/06/2026. Internal use.
Page 2
• Palisade. Nursing facility residents only. Members in their first 90 days get one transition fill, up to 31 days, of a non-formulary
or PA drug: PA Type Code 8, PA Number 99026000031. Start the PA or a formulary change with the prescriber at the same
time.
• Garnet. PA approvals are 10 digits. Send PA Type Code 1 with the number.
• Metropolitan Trades. Moved to a new claims processor 04/01/2026. Send by date of service, not by the date you bill.
• EPIC. Always secondary to Part D. Primary has to adjudicate first; then send EPIC the balance as a separate claim.
• DUR rejects (88), all plans. One set of reason, professional service and result codes clears the edit. The reason code goes
back exactly as the plan returned it.
5. NYRx (Medicaid)
• All Medicaid members, including managed care members, have their pharmacy benefit through NYRx. Send the CIN.
• OTC products for nursing facility residents are in the facility Medicaid rate and are not payable to the pharmacy.
• Claims over 90 days from date of service need a Delay Reason Code (357-NV) and must be in within 30 days of the date the
delay ended. NCPDP values we use: 1 proof of eligibility unknown or unavailable; 3 authorization delays; 7 third-party
processing delay; 8 delay in eligibility determination. Leave it blank inside 90 days.
• Other insurance: bill it first. Other Coverage Code (308-C8) 2, 3 or 4 is accepted; 8 is not. For all three send Other Payer
Coverage Type 01, ID Qualifier 03, the primary's BIN, and the date the primary adjudicated. With 2 or 4 add Amount Paid and
Patient Responsibility (send 0.00 if that is what was paid). With 3 add the primary's reject code and leave both amounts blank.
6. Medicare Part A, Part B and hospice
• Medicare Part A stay: drugs are in the facility's rate for every day of the stay through the last covered day.
• Part B, hospice and dialysis-facility charges do not go through the pharmacy gateway. Non-gateway billing (J. Weaver)
invoices them.
```

## census\_pay\_status\_2026-04-13.xlsx

[Open the file](inputs/census_pay_status_2026-04-13.xlsx) · Excel workbook, 12 KB

**Sheet: Residents**

| Resident No. | Init. | Facility | Code | Level | Room | Admitted | Status 04/13 |
|---|---|---|---|---|---|---|---|
| 11068 | C.R. | Hudson Terrace at Inwood | INW | Nursing facility | 4E-422A | 2025-01-27 | In house |
| 11114 | D.E. | Hudson Terrace at Inwood | INW | Nursing facility | 4E-431B | 2022-11-28 | In house |
| 11203 | H.P. | Hudson Terrace at Inwood | INW | Nursing facility | 2E-233A | 2024-09-16 | In house |
| 11290 | E.C. | Hudson Terrace at Inwood | INW | Nursing facility | 2E-221B | 2025-03-17 | In house |
| 11377 | J.A. | Hudson Terrace at Inwood | INW | Nursing facility | 4E-409A | 2023-10-03 | In house |
| 11420 | S.W. | Hudson Terrace at Inwood | INW | Nursing facility | 3E-327A | 2024-12-09 | In house |
| 11508 | G.L. | Hudson Terrace at Inwood | INW | Nursing facility | 4E-417B | 2025-08-25 | In house |
| 11655 | P.D. | Hudson Terrace at Inwood | INW | Nursing facility | 3E-305A | 2022-06-27 | In house |
| 11731 | F.B. | Hudson Terrace at Inwood | INW | Nursing facility | 1E-112A | 2026-03-19 | In house |
| 11842 | M.K. | Hudson Terrace at Inwood | INW | Nursing facility | 3E-312B | 2026-03-30 | In house |
| 11913 | R.H. | Hudson Terrace at Inwood | INW | Nursing facility | 2E-210A | 2026-04-08 | In house |
| 20159 | R.N. | Hudson Terrace at Riverdale | RIV | Nursing facility | 2W-217B | 2024-02-26 | In house |
| 20211 | A.S. | Hudson Terrace at Riverdale | RIV | Nursing facility | 2W-201B | 2024-03-12 | In house |
| 20355 | I.M. | Hudson Terrace at Riverdale | RIV | Nursing facility | 3W-311A | 2023-01-30 | In house |
| 20402 | J.K. | Hudson Terrace at Riverdale | RIV | Nursing facility | 3W-333B | 2025-05-19 | In house |
| 20490 | Y.C. | Hudson Terrace at Riverdale | RIV | Nursing facility | 2W-226A | 2024-10-21 | In house |
| 20517 | D.F. | Hudson Terrace at Riverdale | RIV | Nursing facility | 2W-214A | 2026-04-06 | In house |
| 20577 | L.J. | Hudson Terrace at Riverdale | RIV | Nursing facility | 3W-304A | 2023-07-10 | In house |
| 20688 | B.O. | Hudson Terrace at Riverdale | RIV | Nursing facility | 1W-104B | 2025-11-10 | In house |
| 20764 | C.V. | Hudson Terrace at Riverdale | RIV | Nursing facility | 1W-118A | 2025-12-01 | In house |
| 20846 | E.D. | Hudson Terrace at Riverdale | RIV | Nursing facility | 1W-125B | 2026-04-02 | In house |
| 20933 | H.W. | Hudson Terrace at Riverdale | RIV | Nursing facility | 3W-320B | 2025-02-11 | In house |
| 20948 | N.G. | Hudson Terrace at Riverdale | RIV | Nursing facility | 1W-109A | 2026-03-02 | Discharged 04/07/2026 |
| 30277 | M.S. | Hudson Terrace at Coney Island | CON | Nursing facility | 5N-515A | 2023-04-17 | In house |
| 30418 | S.P. | Hudson Terrace at Coney Island | CON | Nursing facility | 4S-411B | 2025-07-22 | In house |
| 30655 | K.Z. | Hudson Terrace at Coney Island | CON | Nursing facility | 4S-402A | 2025-04-14 | Out on pass, due back 04/14 |
| 30922 | N.R. | Hudson Terrace at Coney Island | CON | Nursing facility | 3S-316A | 2024-05-06 | In house |
| 31047 | O.P. | Hudson Terrace at Coney Island | CON | Nursing facility | 3S-308B | 2023-11-20 | In house |
| 31133 | A.T. | Hudson Terrace at Coney Island | CON | Nursing facility | 4S-419A | 2025-06-02 | In house |
| 31206 | L.B. | Hudson Terrace at Coney Island | CON | Nursing facility | 5N-507A | 2024-08-19 | In house |
| 31344 | V.N. | Hudson Terrace at Coney Island | CON | Nursing facility | 2N-209B | 2026-01-14 | In house |
| 31492 | B.V. | Hudson Terrace at Coney Island | CON | Nursing facility | 3S-324B | 2025-10-13 | In house |
| 31590 | T.G. | Hudson Terrace at Coney Island | CON | Nursing facility | 2N-203A | 2026-04-06 | In house |
| 31780 | W.T. | Hudson Terrace at Coney Island | CON | Nursing facility | 5N-522B | 2025-09-08 | In house |
| 40127 | F.J. | Marble Hill House | MHH | Assisted living | Apt 2F | 2024-04-01 | In house |
| 40263 | W.R. | Marble Hill House | MHH | Assisted living | Apt 4C | 2025-03-03 | In house |
| 40318 | T.M. | Marble Hill House | MHH | Assisted living | Apt 3A | 2026-04-01 | In house |
| 40350 | A.B. | Marble Hill House | MHH | Assisted living | Apt 5D | 2025-01-06 | In house |
| 40409 | E.L. | Marble Hill House | MHH | Assisted living | Apt 1B | 2026-04-02 | In house |

**Sheet: Pay Status**

| Resident No. | Init. | Code | Pay Status | Description | From | Through (last day) | Note |
|---|---|---|---|---|---|---|---|
| 11068 | C.R. | INW | MCD | Medicaid | 2025-06-01 |   |   |
| 11114 | D.E. | INW | MCD | Medicaid | 2023-03-01 |   |   |
| 11203 | H.P. | INW | MCD | Medicaid | 2025-01-01 |   |   |
| 11290 | E.C. | INW | MCD | Medicaid | 2025-03-17 |   |   |
| 11377 | J.A. | INW | MCD | Medicaid | 2024-02-01 |   |   |
| 11420 | S.W. | INW | MCD | Medicaid | 2025-04-01 |   |   |
| 11508 | G.L. | INW | MCD | Medicaid | 2025-11-01 |   |   |
| 11655 | P.D. | INW | MCD | Medicaid | 2022-10-01 |   |   |
| 11731 | F.B. | INW | MCA | Medicare Part A stay | 2026-03-19 | 2026-04-08 | Last covered day 04/08. Skilled services ended, stays long term. |
| 11731 | F.B. | INW | MCD | Medicaid | 2026-04-09 |   |   |
| 11842 | M.K. | INW | PVT | Private pay | 2026-03-30 |   |   |
| 11913 | R.H. | INW | PVT | Private pay | 2026-04-08 |   | Admitted from daughter's home, long term. |
| 20159 | R.N. | RIV | MCD | Medicaid | 2024-06-01 |   |   |
| 20211 | A.S. | RIV | MCD | Medicaid | 2024-07-01 |   |   |
| 20355 | I.M. | RIV | MCD | Medicaid | 2023-05-01 |   |   |
| 20402 | J.K. | RIV | MCD | Medicaid | 2025-09-01 |   |   |
| 20490 | Y.C. | RIV | MCD | Medicaid | 2025-01-01 |   |   |
| 20517 | D.F. | RIV | PVT | Private pay | 2026-04-06 |   |   |
| 20577 | L.J. | RIV | MCD | Medicaid | 2023-11-01 |   |   |
| 20688 | B.O. | RIV | MCD | Medicaid | 2025-11-10 |   |   |
| 20764 | C.V. | RIV | MCD | Medicaid | 2025-12-01 |   | Application was pending since admission. Approved retroactive to 12/01/2025. County notice dated and received 04/03/2026. |
| 20846 | E.D. | RIV | MCA | Medicare Part A stay | 2026-04-02 |   | L hip fracture repair, rehab stay. |
| 20933 | H.W. | RIV | PVT | Private pay | 2025-02-11 |   |   |
| 20948 | N.G. | RIV | PVT | Private pay | 2026-03-02 | 2026-04-07 |   |
| 30277 | M.S. | CON | MCD | Medicaid | 2023-08-01 |   |   |
| 30418 | S.P. | CON | PVT | Private pay | 2025-07-22 |   |   |
| 30655 | K.Z. | CON | MCD | Medicaid | 2025-07-01 |   |   |
| 30922 | N.R. | CON | MCD | Medicaid | 2024-09-01 |   |   |
| 31047 | O.P. | CON | MCD | Medicaid | 2024-03-01 |   |   |
| 31133 | A.T. | CON | MCD | Medicaid | 2025-10-01 |   |   |
| 31206 | L.B. | CON | MCD | Medicaid | 2024-11-01 |   |   |
| 31344 | V.N. | CON | MCD | Medicaid | 2026-01-14 |   |   |
| 31492 | B.V. | CON | MCD | Medicaid | 2026-01-01 |   |   |
| 31590 | T.G. | CON | MCD | Medicaid | 2026-04-06 |   |   |
| 31780 | W.T. | CON | MCD | Medicaid | 2025-12-01 |   |   |
| 40127 | F.J. | MHH | PVT | Private pay | 2024-04-01 |   |   |
| 40263 | W.R. | MHH | PVT | Private pay | 2025-03-03 |   |   |
| 40318 | T.M. | MHH | PVT | Private pay | 2026-04-01 |   |   |
| 40350 | A.B. | MHH | PVT | Private pay | 2025-01-06 |   |   |
| 40409 | E.L. | MHH | PVT | Private pay | 2026-04-02 |   |   |

**Sheet: Events**

| Resident No. | Start | End | Event | Detail |
|---|---|---|---|---|
| 11068 | 2025-01-27 |   | DIALYSIS | ESRD. Hemodialysis Tue/Thu/Sat at Sherman Creek Dialysis Center. |
| 11731 | 2026-03-19 |   | ADMISSION | From hospital. |
| 30277 | 2026-03-25 |   | HOSPICE | Elected Medicare hospice benefit, Palisades Crest Hospice. Terminal dx: COPD, end stage. |
| 11842 | 2026-03-30 |   | ADMISSION | From home. |
| 40318 | 2026-04-01 |   | TRANSFER | Inwood 4E nursing unit to Marble Hill House Apt 3A. |
| 40409 | 2026-04-02 |   | ADMISSION | Move-in from own apartment. |
| 20846 | 2026-04-02 |   | ADMISSION | From hospital. |
| 31590 | 2026-04-06 |   | ADMISSION | From home. |
| 20517 | 2026-04-06 |   | ADMISSION | From home. |
| 20948 | 2026-04-07 |   | DISCHARGE | Home to Yonkers with son. Own pharmacy going forward. |
| 11913 | 2026-04-08 |   | ADMISSION | From home. |
| 31047 | 2026-04-09 |   | ROOM CHANGE | 3S-302A to 3S-308B. |
| 30655 | 2026-04-10 | 2026-04-14 | LOA | Out on pass to family. |

## eligibility\_check\_2026-04-13.csv

[Open the file](inputs/eligibility_check_2026-04-13.csv) · CSV table, 6 KB

| resident\_no | init | source | payer | bin | pcn | group\_id | member\_id | dob\_on\_file | sex | eff\_date | term\_date | medicare\_a | medicare\_b | status\_04132026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11068 | C.R. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB629640317 | 1950-06-23 | M | 2024-01-01 |   | Y | Y | ACTIVE |
| 11114 | D.E. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB602296751 | 1941-01-17 | M | 2020-01-01 |   | Y | Y | ACTIVE |
| 11203 | H.P. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4466802701 | 1946-04-04 | F | 2023-01-01 |   | Y | Y | ACTIVE |
| 11290 | E.C. | MEVS | NYRx (NYS Medicaid pharmacy program) | 004740 | YHT6180K2D |   | LX26014V | 1944-10-08 | F | 2025-03-01 |   | N | N | ACTIVE |
| 11377 | J.A. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 025590 | MTRF | MTRET | MT5561907 | 1943-02-14 | F | 2016-04-01 | 2026-03-31 | Y | Y | TERMED |
| 11377 | J.A. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 029340 | MEDDMTF | MTR0426 | MT5561907 | 1943-02-14 | F | 2026-04-01 |   | Y | Y | ACTIVE |
| 11420 | S.W. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB619027745 | 1943-07-07 | F | 2023-01-01 |   | Y | Y | ACTIVE |
| 11508 | G.L. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB630175268 | 1946-11-09 | M | 2025-01-01 |   | Y | Y | ACTIVE |
| 11655 | P.D. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB600482719 | 1935-08-03 | F | 2021-01-01 |   | Y | Y | ACTIVE |
| 11731 | F.B. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB627864130 | 1945-10-31 | M | 2024-01-01 |   | Y | Y | ACTIVE |
| 11842 | M.K. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB604718352 | 1939-07-22 | F | 2024-01-01 |   | Y | Y | ACTIVE |
| 11913 | R.H. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB608831426 | 1940-02-02 | F | 2020-01-01 |   | Y | Y | ACTIVE |
| 20159 | R.N. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB613372856 | 1940-10-20 | F | 2022-01-01 | 2026-03-31 | Y | Y | TERMED |
| 20159 | R.N. | E1 | Palisade Advantage Institutional (HMO I-SNP) | 027563 | PALMAPD | HTSNP | PAL40721985 | 1940-10-20 | F | 2026-04-01 |   | Y | Y | ACTIVE |
| 20211 | A.S. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4460137501 | 1945-05-30 | M | 2023-01-01 |   | Y | Y | ACTIVE |
| 20355 | I.M. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB611940573 | 1942-03-24 | F | 2022-01-01 |   | Y | Y | ACTIVE |
| 20402 | J.K. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB616258094 | 1942-08-11 | M | 2023-01-01 |   | Y | Y | ACTIVE |
| 20490 | Y.C. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4472290801 | 1941-09-06 | F | 2024-01-01 |   | Y | Y | ACTIVE |
| 20517 | D.F. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB617305884 | 1938-03-11 | M | 2023-06-01 |   | Y | Y | ACTIVE |
| 20577 | L.J. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB605129463 | 1937-06-12 | M | 2021-01-01 |   | Y | Y | ACTIVE |
| 20688 | B.O. | PLAN PORTAL | Amsterdam Heights Health PPO | 023366 | AHHCOM | LG40771 | AHH830417702 | 1974-05-12 | M | 2021-01-01 |   | N | N | ACTIVE |
| 20688 | B.O. | MEVS | NYRx (NYS Medicaid pharmacy program) | 004740 | YHT6180K2D |   | PN83350K | 1974-05-12 | M | 2025-11-01 |   | N | N | ACTIVE |
| 20764 | C.V. | MEVS | NYRx (NYS Medicaid pharmacy program) | 004740 | YHT6180K2D |   | QD70935T | 1963-04-19 | F | 2025-12-01 |   | N | N | ACTIVE |
| 20846 | E.D. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4490713201 | 1939-05-16 | F | 2025-01-01 |   | Y | Y | ACTIVE |
| 20933 | H.W. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 025590 | MTRF | MTRET | MT5508213 | 1936-09-28 | M | 2019-04-01 | 2026-03-31 | Y | Y | TERMED |
| 20933 | H.W. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 029340 | MEDDMTF | MTR0426 | MT5508213 | 1936-09-28 | M | 2026-04-01 |   | Y | Y | ACTIVE |
| 20948 | N.G. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4478835001 | 1947-02-25 | M | 2024-01-01 |   | Y | Y | ACTIVE |
| 30277 | M.S. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB601753908 | 1934-03-09 | F | 2020-01-01 |   | Y | Y | ACTIVE |
| 30418 | S.P. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 025590 | MTRF | MTRET | MT5530476 | 1940-06-17 | F | 2014-04-01 | 2026-03-31 | Y | Y | TERMED |
| 30418 | S.P. | E1 | Metropolitan Trades Retiree Fund (EGWP) | 029340 | MEDDMTF | MTR0426 | MT5530476 | 1940-06-17 | F | 2026-04-01 |   | Y | Y | ACTIVE |
| 30655 | K.Z. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB625507391 | 1944-04-27 | M | 2024-01-01 |   | Y | Y | ACTIVE |
| 30922 | N.R. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4471820601 | 1937-01-26 | F | 2024-01-01 |   | Y | Y | ACTIVE |
| 31047 | O.P. | E1 | Palisade Advantage Institutional (HMO I-SNP) | 027563 | PALMAPD | HTSNP | PAL40366914 | 1938-12-18 | F | 2025-01-01 |   | Y | Y | ACTIVE |
| 31133 | A.T. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB633416080 | 1948-01-13 | M | 2025-01-01 |   | Y | Y | ACTIVE |
| 31206 | L.B. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB622890147 | 1941-12-05 | F | 2022-01-01 | 2026-03-31 | Y | Y | TERMED |
| 31206 | L.B. | E1 | Palisade Advantage Institutional (HMO I-SNP) | 027563 | PALMAPD | HTSNP | PAL40718263 | 1941-12-05 | F | 2026-04-01 |   | Y | Y | ACTIVE |
| 31344 | V.N. | PLAN PORTAL | Amsterdam Heights Health PPO | 023366 | AHHCOM | LG40771 | AHH841960315 | 1978-11-21 | F | 2026-01-01 |   | N | N | ACTIVE |
| 31344 | V.N. | MEVS | NYRx (NYS Medicaid pharmacy program) | 004740 | YHT6180K2D |   | TJ19628R | 1978-11-21 | F | 2026-01-01 |   | N | N | ACTIVE |
| 31492 | B.V. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4487046301 | 1944-01-29 | F | 2025-01-01 |   | Y | Y | ACTIVE |
| 31590 | T.G. | MEVS | Bronxwater Health Plan (Medicaid managed care) | 024718 | BWHP | MMC | BW00719642 | 1971-08-30 | M | 2025-05-01 |   | N | N | ACTIVE - MEDICAL ONLY |
| 31590 | T.G. | MEVS | NYRx (NYS Medicaid pharmacy program) | 004740 | YHT6180K2D |   | KR48217M | 1971-08-30 | M | 2025-05-01 |   | N | N | ACTIVE |
| 31780 | W.T. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4485561901 | 1947-07-15 | M | 2025-01-01 |   | Y | Y | ACTIVE |
| 40127 | F.J. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB612084497 | 1945-09-19 | F | 2022-01-01 |   | Y | Y | ACTIVE |
| 40263 | W.R. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB624417836 | 1943-11-27 | M | 2024-01-01 |   | Y | Y | ACTIVE |
| 40318 | T.M. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4483390201 | 1944-08-08 | F | 2025-01-01 |   | Y | Y | ACTIVE |
| 40350 | A.B. | E1 | Tri-Borough Medicare Rx (PDP) | 028114 | TBMRXD | TBPD26 | TB618770325 | 1941-04-15 | F | 2023-01-01 |   | Y | Y | ACTIVE |
| 40409 | E.L. | E1 | Garnet Medicare Rx Basic (PDP) | 026871 | GMRX | GARNETB | G4492250701 | 1948-12-30 | F | 2025-01-01 |   | Y | Y | ACTIVE |
| 40409 | E.L. | EPIC FILE | EPIC (NYS Elderly Pharmaceutical Insurance Coverage) | 012345 | P024012345 |   | EP20871446 | 1948-12-30 | F | 2025-03-01 |   | Y | Y | ACTIVE |

## fill\_records\_and\_claim\_history.xlsx

[Open the file](inputs/fill_records_and_claim_history.xlsx) · Excel workbook, 24 KB

**Sheet: Fill Records**

| Rx No. | Fill No. | Date Dispensed | Resident No. | Facility | Order / Sig | Prescriber on Order | Prescriber NPI | Prescriber Wrote DAW | NDC Scanned at Fill | Item | Dispensed | Pack | Delivery | Fill Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7402394 | 0 | 2026-04-08 | 11068 | INW | 1 tab PO TID with meals | Isabella Taylor, MD | 1487302618 | No | 65862-0921-27 | SEVELAMER CARBONATE 800 MG TAB | 90 tabs | 30-day card | Delivered |   |
| 7402695 | 0 | 2026-04-09 | 11114 | INW | 1 tab PO BID x 10 days | Isabella Taylor, MD | 1487302618 | No | 65862-0420-01 | SMX-TMP DS 800-160 MG TAB | 20 tabs | Full course card | Delivered |   |
| 7402738 | 0 | 2026-04-09 | 11203 | INW | 1 tab PO daily 6 AM | Isabella Taylor, MD | 1487302618 | Yes | 00074-4552-90 | SYNTHROID 50 MCG TAB | 14 tabs | 14-day cycle card | Delivered |   |
| 7351623 | 6 | 2026-04-08 | 11290 | INW | 1 cap PO BID | Isabella Taylor, MD | 1487302618 | No | 00904-7183-60 | DOCUSATE SODIUM 100 MG CAP (OTC) | 60 caps | 30-day card | Delivered |   |
| 7334017 | 2 | 2026-04-09 | 11377 | INW | 1 tab PO daily | Isabella Taylor, MD | 1487302618 | No | 00378-4595-77 | METOPROLOL SUCCINATE ER 25 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7402436 | 0 | 2026-04-08 | 11420 | INW | 1 cap PO daily before breakfast | Isabella Taylor, MD | 1487302618 | No | 00456-1201-30 | LINZESS 145 MCG CAP | 30 caps (sealed bottle w/ desiccant) | Original container | Delivered |   |
| 7358316 | 0 | 2025-12-22 | 11508 | INW | 1 tab PO BID | Isabella Taylor, MD | 1487302618 | No | 65862-0859-01 | FAMOTIDINE 20 MG TAB | 60 tabs | 30-day card | Delivered | Never transmitted in Dec. Found on March unbilled report, first sent 4/8. |
| 7402775 | 0 | 2026-04-09 | 11508 | INW | 1 vial via nebulizer QID | Isabella Taylor, MD | 1487302618 | No | 00487-9501-60 | ALBUTEROL 0.083% INH SOLN 3 ML | 120 vials (3 mL each) | Original container | Delivered |   |
| 7402830 | 0 | 2026-04-09 | 11655 | INW | 40 mg SUBQ daily x 14 days | Isabella Taylor, MD | 1487302618 | No | 00703-8540-23 | ENOXAPARIN 40 MG/0.4 ML SYR | 14 syringes (0.4 mL each) | Unit of use | Delivered |   |
| 7403311 | 0 | 2026-04-11 | 11655 | INW | 1 tab PO at bedtime | Isabella Taylor, MD | 1487302618 | No | 43547-0276-03 | DONEPEZIL 10 MG TAB | 12 tabs | Partial card | Delivered | Unit 3E: water spill on med cart, card destroyed 4/11. Rest of cycle replaced. |
| 7402177 | 0 | 2026-04-06 | 11731 | INW | 1 tab PO BID | Isabella Taylor, MD | 1487302618 | No | 13668-0429-90 | PANTOPRAZOLE DR 40 MG TAB | 60 tabs | 30-day card | Delivered |   |
| 7403077 | 0 | 2026-04-10 | 11731 | INW | 1 tab PO BID | Isabella Taylor, MD | 1487302618 | No | 29300-0172-05 | MEMANTINE 10 MG TAB | 60 tabs | 30-day card | Delivered |   |
| 7402232 | 0 | 2026-04-06 | 11842 | INW | 1 tab PO daily | Isabella Taylor, MD | 1487302618 | No | 00378-0216-01 | FUROSEMIDE 40 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7402279 | 0 | 2026-04-06 | 11842 | INW | 1 tab PO daily with food | Isabella Taylor, MD | 1487302618 | No | 00245-5319-01 | POTASSIUM CHLORIDE ER 20 MEQ TAB | 30 tabs | 30-day card | Delivered |   |
| 7402452 | 0 | 2026-04-08 | 11913 | INW | 1 tab PO BID | Isabella Taylor, MD | 1487302618 | No | 00003-0894-21 | ELIQUIS 5 MG TAB | 28 tabs | 14-day cycle card | Delivered | Home supply not accepted by unit at admission. |
| 7338358 | 5 | 2026-04-08 | 20159 | RIV | 1 tab PO daily | Tyrone Hicks, MD | 1359804170 | No | 00469-2602-30 | MYRBETRIQ 50 MG TAB | 14 tabs | 14-day cycle card | Delivered |   |
| 7345437 | 2 | 2026-04-07 | 20211 | RIV | 1 tab PO BID | Tyrone Hicks, MD | 1359804170 | No | 65862-0008-01 | METFORMIN 500 MG TAB | 60 tabs | 30-day card | Delivered |   |
| 7402509 | 0 | 2026-04-08 | 20211 | RIV | 50 units SUBQ at bedtime | Tyrone Hicks, MD | 1359804170 | No | 00088-2219-05 | LANTUS SOLOSTAR 100 UNIT/ML PEN | 5 pens (3 mL each) | Original container | Delivered |   |
| 7402297 | 0 | 2026-04-07 | 20355 | RIV | 1 tab PO once weekly on Tuesday AM | Tyrone Hicks, MD | 1359804170 | No | 16714-0633-01 | ALENDRONATE 70 MG TAB | 4 tabs | Original container | Delivered |   |
| 7403137 | 0 | 2026-04-10 | 20402 | RIV | 1 cap PO daily | Tyrone Hicks, MD | 1359804170 | No | 63090-0340-30 | NUPLAZID 34 MG CAP | 14 caps | 14-day cycle card | Delivered | New start 4/10, Parkinson's disease psychosis. No PA on file. |
| 7403164 | 0 | 2026-04-10 | 20490 | RIV | 1 tab PO BID x 7 days | Tyrone Hicks, MD | 1359804170 | No | 68180-0302-60 | CEFUROXIME AXETIL 250 MG TAB | 12 tabs | Balance of order | Delivered | First 2 tabs pulled from 2W emergency kit 4/9 and billed. This is the remainder. |
| 7402309 | 0 | 2026-04-07 | 20517 | RIV | 1 cap PO at bedtime | Tyrone Hicks, MD | 1359804170 | No | 00228-2996-11 | TAMSULOSIN 0.4 MG CAP | 30 caps | 30-day card | Delivered |   |
| 7402544 | 0 | 2026-04-08 | 20577 | RIV | 1 tab PO daily | Tyrone Hicks, MD | 1359804170 | No | 68180-0980-01 | LISINOPRIL 10 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7354799 | 2 | 2026-04-09 | 20688 | RIV | 1 tab PO daily | Tyrone Hicks, MD | 1359804170 | No | 00597-0152-30 | JARDIANCE 10 MG TAB | 30 tabs | 30-day card | Delivered | Primary billed 4/10, see history. |
| 7402849 | 0 | 2026-04-09 | 20688 | RIV | Apply 1 patch to low back 12 h on/12 h off | Tyrone Hicks, MD | 1359804170 | No | 00591-3525-30 | LIDOCAINE 5% PATCH | 30 patches (1 box) | Original container | Delivered | Primary billed 4/10, see history. |
| 7361904 | 0 | 2026-01-05 | 20764 | RIV | 1 tab PO BID | Tyrone Hicks, MD | 1359804170 | No | 68180-0113-07 | LEVETIRACETAM 500 MG TAB | 60 tabs | 30-day card | Delivered | Medicaid pending at dispensing. |
| 7365577 | 0 | 2026-01-19 | 20764 | RIV | 1 tab PO daily | Tyrone Hicks, MD | 1359804170 | No | 68180-0751-09 | AMLODIPINE 5 MG TAB | 30 tabs | 30-day card | Delivered | Medicaid pending at dispensing. |
| 7402873 | 0 | 2026-04-09 | 20846 | RIV | Apply 1 patch to L hip 12 h on/12 h off | Tyrone Hicks, MD | 1359804170 | No | 00591-3525-30 | LIDOCAINE 5% PATCH | 30 patches (1 box) | Original container | Delivered |   |
| 7339204 | 4 | 2026-04-08 | 20933 | RIV | 1 tab PO at bedtime | Tyrone Hicks, MD | 1359804170 | No | 00378-3952-77 | ATORVASTATIN 40 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7333560 | 1 | 2026-04-08 | 20948 | RIV | 1 tab PO at bedtime | Tyrone Hicks, MD | 1359804170 | No | 16252-0617-30 | ROSUVASTATIN 10 MG TAB | 30 tabs | 30-day card | Returned sealed 4/9, restocked |   |
| 7402585 | 0 | 2026-04-08 | 30277 | CON | 0.25 mL (5 mg) PO/SL Q4H PRN pain or dyspnea | Elizabeth Soto, NP | 1904628736 | No | 00054-0404-44 | MORPHINE SULF 20 MG/ML ORAL CONC | 1 bottle (30 mL) | Original container | Delivered | Hospice comfort order. |
| 7402924 | 0 | 2026-04-09 | 30277 | CON | 1 tab PO BID for anxiety | Elizabeth Soto, NP | 1904628736 | No | 69315-0904-01 | LORAZEPAM 0.5 MG TAB | 60 tabs | 30-day card | Delivered | GAD since 2019. Hospice form (unrelated) faxed to Tri-Borough 4/8. Plan issued auth 26098041177, eff 4/1/26 to 9/30/26. |
| 7396642 | 0 | 2026-03-27 | 30418 | CON | 1 drop both eyes at bedtime | Elizabeth Soto, NP | 1904628736 | No | 61314-0547-01 | LATANOPROST 0.005% OPHTH SOLN | 1 bottle (2.5 mL) | Original container | Delivered |   |
| 7403176 | 0 | 2026-04-10 | 30655 | CON | 1 tab PO BID | Elizabeth Soto, NP | 1904628736 | No | 00378-0018-01 | METOPROLOL TARTRATE 25 MG TAB | 8 tabs | Out-on-pass vial | Delivered | Out on pass 4/10 to 4/14, family holiday. |
| 7402351 | 0 | 2026-04-07 | 30922 | CON | 1 tab PO daily | Elizabeth Soto, NP | 1904628736 | No | 68180-0981-01 | LISINOPRIL 20 MG TAB | 30 tabs | 30-day card | Delivered | Dose change. |
| 7345347 | 6 | 2026-04-08 | 30922 | CON | 1 tab PO daily | Elizabeth Soto, NP | 1904628736 | No | 00904-5824-60 | CHOLECALCIFEROL 1,000 UNIT TAB (OTC) | 30 tabs | 30-day card | Delivered |   |
| 7403212 | 0 | 2026-04-10 | 31047 | CON | 1 tab PO at bedtime | Elizabeth Soto, NP | 1904628736 | No | 13107-0031-34 | MIRTAZAPINE 15 MG TAB | 9 tabs | Partial card | Delivered | Unit 3S: card lost in room change. Rest of cycle replaced. |
| 7402608 | 0 | 2026-04-08 | 31133 | CON | 1 tab PO daily | Elizabeth Soto, NP | 1904628736 | No | 00597-0152-30 | JARDIANCE 10 MG TAB | 14 tabs | 14-day cycle card | Delivered |   |
| 7353267 | 5 | 2026-04-07 | 31206 | CON | 1 tab PO BID | Elizabeth Soto, NP | 1904628736 | No | 00003-0893-21 | ELIQUIS 2.5 MG TAB | 28 tabs | 14-day cycle card | Delivered |   |
| 7354364 | 3 | 2026-04-07 | 31206 | CON | 1 tab PO daily | Elizabeth Soto, NP | 1904628736 | No | 68180-0352-09 | SERTRALINE 50 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7339852 | 1 | 2026-04-08 | 31344 | CON | 1 tab PO BID | Elizabeth Soto, NP | 1904628736 | No | 68382-0139-14 | TOPIRAMATE 50 MG TAB | 60 tabs | 30-day card | Delivered | Primary billed 4/9, see history. |
| 7402666 | 0 | 2026-04-08 | 31492 | CON | 1 tab PO daily | Elizabeth Soto, NP | 1904628736 | No | 59148-0037-13 | REXULTI 1 MG TAB | 14 tabs | 14-day cycle card | Delivered | Garnet approved PA by fax 4/10: auth 7714026093, eff 4/8/26 to 4/7/27. |
| 7402376 | 0 | 2026-04-07 | 31590 | CON | 1 cap PO TID | Elizabeth Soto, NP | 1904628736 | No | 67877-0223-05 | GABAPENTIN 300 MG CAP | 90 caps | 30-day card | Delivered | Admissions sent front of Bronxwater card only. |
| 7402950 | 0 | 2026-04-09 | 31780 | CON | 0.75 mg SUBQ once weekly | Elizabeth Soto, NP | 1904628736 | No | 00002-1433-80 | TRULICITY 0.75 MG/0.5 ML PEN | 4 pens (0.5 mL each) | Original container | Delivered |   |
| 7403240 | 0 | 2026-04-10 | 40127 | MHH | 2 puffs Q6H PRN wheeze | Isabella Taylor, MD | 1487302618 | No | 00173-0682-20 | VENTOLIN HFA 90 MCG INHALER | 1 inhaler (18 g, 200 puffs) | Original container | Delivered |   |
| 7402977 | 0 | 2026-04-09 | 40263 | MHH | 1 vial via nebulizer BID | Isabella Taylor, MD | 1487302618 | No | 00487-9501-60 | ALBUTEROL 0.083% INH SOLN 3 ML | 60 vials (3 mL each) | Original container | Delivered | Resident has own nebulizer. |
| 7346463 | 3 | 2026-04-11 | 40263 | MHH | 1 tab PO daily | Isabella Taylor, MD | 1487302618 | No | 68180-0377-09 | LOSARTAN 50 MG TAB | 30 tabs | 30-day card | Staged, not delivered | Sunday run pulled early. |
| 7402993 | 0 | 2026-04-09 | 40318 | MHH | 1 tab PO BID | Isabella Taylor, MD | 1487302618 | No | 00003-0894-21 | ELIQUIS 5 MG TAB | 60 tabs | 30-day card | Delivered | Moved from Inwood 4E to Marble Hill 4/1. |
| 7403284 | 0 | 2026-04-10 | 40350 | MHH | 1 tab PO at bedtime PRN sleep | Isabella Taylor, MD | 1487302618 | No | 13668-0008-01 | ZOLPIDEM 10 MG TAB | 30 tabs | 30-day card | Delivered |   |
| 7403050 | 0 | 2026-04-09 | 40409 | MHH | 1 tab PO daily | Isabella Taylor, MD | 1487302618 | No | 00006-0277-31 | JANUVIA 100 MG TAB | 30 tabs | 30-day card | Delivered | Family brought EPIC card only at move-in. |

**Sheet: Claim History**

| Adjudicated | Date of Service | Rx No. | Fill No. | Resident No. | Drug | NDC | Qty | UOM | Days | BIN | Payer | Status | Payer Paid | Patient Resp. | SCC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-12-16 | 2025-12-16 | 7333192 | 0 | 11068 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.4 | 0 |   |
| 2026-01-15 | 2026-01-15 | 7333192 | 1 | 11068 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.4 | 0 |   |
| 2026-02-14 | 2026-02-14 | 7333192 | 2 | 11068 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.4 | 0 |   |
| 2026-03-16 | 2026-03-16 | 7333192 | 3 | 11068 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.4 | 0 |   |
| 2025-12-26 | 2025-12-26 | 7334014 | 0 | 11114 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-01-25 | 2026-01-25 | 7334014 | 1 | 11114 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-02-24 | 2026-02-24 | 7334014 | 2 | 11114 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-03-26 | 2026-03-26 | 7334014 | 3 | 11114 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-01-14 | 2026-01-14 | 7336120 | 0 | 11114 | WARFARIN 4 MG TAB | 00093-1714-01 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.3 | 0 |   |
| 2026-02-13 | 2026-02-13 | 7336120 | 1 | 11114 | WARFARIN 4 MG TAB | 00093-1714-01 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.3 | 0 |   |
| 2026-03-15 | 2026-03-15 | 7336120 | 2 | 11114 | WARFARIN 4 MG TAB | 00093-1714-01 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.3 | 0 |   |
| 2026-01-02 | 2026-01-02 | 7333740 | 0 | 11203 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 10.9 | 0 |   |
| 2026-02-01 | 2026-02-01 | 7333740 | 1 | 11203 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 10.9 | 0 |   |
| 2026-03-03 | 2026-03-03 | 7333740 | 2 | 11203 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 10.9 | 0 |   |
| 2026-04-02 | 2026-04-02 | 7333740 | 3 | 11203 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 10.9 | 0 |   |
| 2026-01-11 | 2026-01-11 | 7334562 | 1 | 11290 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 004740 | NYRx (NYS Medicaid pharmacy program) | PAID | 7.8 | 0 |   |
| 2026-02-10 | 2026-02-10 | 7334562 | 2 | 11290 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 004740 | NYRx (NYS Medicaid pharmacy program) | PAID | 7.8 | 0 |   |
| 2026-03-12 | 2026-03-12 | 7334562 | 3 | 11290 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 004740 | NYRx (NYS Medicaid pharmacy program) | PAID | 7.8 | 0 |   |
| 2025-12-14 | 2025-12-14 | 7331274 | 0 | 11377 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 7.8 | 0 |   |
| 2026-01-13 | 2026-01-13 | 7331274 | 1 | 11377 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 7.8 | 0 |   |
| 2026-02-12 | 2026-02-12 | 7331274 | 2 | 11377 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 7.8 | 0 |   |
| 2026-03-14 | 2026-03-14 | 7331274 | 3 | 11377 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 7.8 | 0 |   |
| 2026-02-08 | 2026-02-08 | 7334017 | 0 | 11377 | METOPROLOL SUCCINATE ER 25 MG TAB | 00378-4595-77 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 14.91 | 0 |   |
| 2026-03-10 | 2026-03-10 | 7334017 | 1 | 11377 | METOPROLOL SUCCINATE ER 25 MG TAB | 00378-4595-77 | 30 | EA | 30 | 025590 | Metropolitan Trades Retiree Fund (EGWP) | PAID | 14.91 | 0 |   |
| 2025-12-22 | 2025-12-22 | 7332918 | 0 | 11420 | LEVOTHYROXINE 75 MCG TAB | 00378-1805-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 13.3 | 0 |   |
| 2026-01-21 | 2026-01-21 | 7332918 | 1 | 11420 | LEVOTHYROXINE 75 MCG TAB | 00378-1805-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 13.3 | 0 |   |
| 2026-02-20 | 2026-02-20 | 7332918 | 2 | 11420 | LEVOTHYROXINE 75 MCG TAB | 00378-1805-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 13.3 | 0 |   |
| 2026-03-22 | 2026-03-22 | 7332918 | 3 | 11420 | LEVOTHYROXINE 75 MCG TAB | 00378-1805-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 13.3 | 0 |   |
| 2025-12-27 | 2025-12-27 | 7332233 | 0 | 11508 | FINASTERIDE 5 MG TAB | 16729-0090-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 11.2 | 0 |   |
| 2026-01-26 | 2026-01-26 | 7332233 | 1 | 11508 | FINASTERIDE 5 MG TAB | 16729-0090-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 11.2 | 0 |   |
| 2026-02-25 | 2026-02-25 | 7332233 | 2 | 11508 | FINASTERIDE 5 MG TAB | 16729-0090-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 11.2 | 0 |   |
| 2026-03-27 | 2026-03-27 | 7332233 | 3 | 11508 | FINASTERIDE 5 MG TAB | 16729-0090-10 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 11.2 | 0 |   |
| 2025-12-17 | 2025-12-17 | 7331685 | 0 | 11655 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.9 | 0 |   |
| 2026-01-16 | 2026-01-16 | 7331685 | 1 | 11655 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.9 | 0 |   |
| 2026-02-15 | 2026-02-15 | 7331685 | 2 | 11655 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.9 | 0 |   |
| 2026-03-17 | 2026-03-17 | 7331685 | 3 | 11655 | PRAVASTATIN 20 MG TAB | 68180-0486-09 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.9 | 0 |   |
| 2026-01-22 | 2026-01-22 | 7338052 | 0 | 11655 | DONEPEZIL 10 MG TAB | 43547-0276-03 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.9 | 0 |   |
| 2026-02-21 | 2026-02-21 | 7338052 | 1 | 11655 | DONEPEZIL 10 MG TAB | 43547-0276-03 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.9 | 0 |   |
| 2026-03-24 | 2026-03-24 | 7338052 | 2 | 11655 | DONEPEZIL 10 MG TAB | 43547-0276-03 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 9.9 | 0 |   |
| 2025-12-21 | 2025-12-21 | 7333603 | 0 | 20159 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-01-20 | 2026-01-20 | 7333603 | 1 | 20159 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-02-19 | 2026-02-19 | 7333603 | 2 | 20159 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-03-21 | 2026-03-21 | 7333603 | 3 | 20159 | OMEPRAZOLE DR 20 MG CAP | 62175-0118-37 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 10.2 | 0 |   |
| 2026-01-28 | 2026-01-28 | 7338358 | 0 | 20159 | MYRBETRIQ 50 MG TAB | 00469-2602-30 | 14 | EA | 14 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 226.4 | 0 | 34 |
| 2026-02-11 | 2026-02-11 | 7338358 | 1 | 20159 | MYRBETRIQ 50 MG TAB | 00469-2602-30 | 14 | EA | 14 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 226.4 | 0 | 34 |
| 2026-02-25 | 2026-02-25 | 7338358 | 2 | 20159 | MYRBETRIQ 50 MG TAB | 00469-2602-30 | 14 | EA | 14 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 226.4 | 0 | 34 |
| 2026-03-11 | 2026-03-11 | 7338358 | 3 | 20159 | MYRBETRIQ 50 MG TAB | 00469-2602-30 | 14 | EA | 14 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 226.4 | 0 | 34 |
| 2026-03-25 | 2026-03-25 | 7338358 | 4 | 20159 | MYRBETRIQ 50 MG TAB | 00469-2602-30 | 14 | EA | 14 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 226.4 | 0 | 34 |
| 2026-01-05 | 2026-01-05 | 7331822 | 0 | 20211 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.4 | 0 |   |
| 2026-02-04 | 2026-02-04 | 7331822 | 1 | 20211 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.4 | 0 |   |
| 2026-03-06 | 2026-03-06 | 7331822 | 2 | 20211 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.4 | 0 |   |
| 2026-04-05 | 2026-04-05 | 7331822 | 3 | 20211 | ALLOPURINOL 100 MG TAB | 00591-5543-10 | 30 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.4 | 0 |   |
| 2026-02-06 | 2026-02-06 | 7345437 | 0 | 20211 | METFORMIN 500 MG TAB | 65862-0008-01 | 60 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.6 | 0 |   |
| 2026-03-08 | 2026-03-08 | 7345437 | 1 | 20211 | METFORMIN 500 MG TAB | 65862-0008-01 | 60 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.6 | 0 |   |
| 2026-04-07 | 2026-04-07 | 7345437 | 2 | 20211 | METFORMIN 500 MG TAB | 65862-0008-01 | 60 | EA | 30 | 026871 | Garnet Medicare Rx Basic (PDP) | PAID | 9.6 | 0 |   |
| 2026-01-11 | 2026-01-11 | 7332096 | 1 | 20355 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 7.8 | 0 |   |
| 2026-02-10 | 2026-02-10 | 7332096 | 2 | 20355 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 7.8 | 0 |   |
| 2026-03-12 | 2026-03-12 | 7332096 | 3 | 20355 | HYDROCHLOROTHIAZIDE 25 MG TAB | 00172-2083-60 | 30 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 7.8 | 0 |   |
| 2025-12-16 | 2025-12-16 | 7333329 | 0 | 20402 | CARBIDOPA-LEVODOPA 25-100 MG TAB | 00228-2539-10 | 90 | EA | 30 | 028114 | Tri-Borough Medicare Rx (PDP) | PAID | 17.6 | 0 |   |

… (95 more rows and more columns in the original file)

## pharmacist\_intervention\_log\_0406-0412.pdf

[Open the file](inputs/pharmacist_intervention_log_0406-0412.pdf) · PDF, 4 KB

```
Contains resident health information. Internal use.
Page 1
Pharmacist Clinical Intervention Log
Hudson Terrace Institutional Pharmacy. Dates of service 04/06/2026 to 04/12/2026. Printed 04/13/2026 07:12. All DUR alerts with a pharmacist entry, all facilities.
Date / time
Resident
Rx No.
Drug
Alert
What the pharmacist did and outcome
RPh
04/06 09:40
10934
7402141
Tramadol 50 mg
DD, sertraline
Reviewed profile. On both since January, no serotonergic signs charted. Fill
as is.
D. Scott
04/06 13:15
21190
7402203
Glipizide 10 mg
HD
Called Dr. Hicks. Dose lowered to 5 mg BID. New order entered, Rx 7402219.
Y. Butler
04/06 16:05
30922
7402351
Lisinopril 20 mg
TD, lisinopril 10 mg
Reviewed medication profile. 10 mg order was discontinued 4/6 when the
dose went up, so this is not a true duplication. False positive, fill as is. No call
needed.
D. Scott
04/07 10:22
31508
7402330
Ciprofloxacin 500 mg
DD, tizanidine
Called E. Soto NP. Tizanidine held for the course. Fill with her approval.
Y. Butler
04/07 15:48
11026
7402362
Meloxicam 15 mg
DA, aspirin
Chart shows GI upset only, not allergy. Profile updated. Fill as is.
D. Scott
04/08 11:30
20671
7402571
Amiodarone 200 mg
DD, simvastatin 40 mg
Called Dr. Hicks. Simvastatin changed to pravastatin. Fill amiodarone as
written.
D. Scott
04/09 14:20
11114
7402695
SMX-TMP DS
DD, warfarin 4 mg
Called Dr. Taylor. She knows about the warfarin and wants the SMX-TMP
given. INR ordered for 4/11 and 4/14. Fill with prescriber approval.
Y. Butler
04/10 09:05
30187
7403068
Potassium chloride ER
20 mEq
DD, spironolactone
K 3.2 on 4/9 labs. Reviewed, fill as is. BMP due 4/13.
D. Scott
04/10 16:37
21345
7403199
Oxycodone 5 mg
TD,
hydrocodone-APAP
Called Dr. Hicks. Hydrocodone-APAP discontinued today. Fill with prescriber
approval.
Y. Butler
04/11 12:10
11402
7403290
Digoxin 0.25 mg
HD, age
Called Dr. Taylor. Changed to 0.125 mg. Original not filled.
D. Scott
10 entries. End of report.
```

## reject\_queue\_2026-04-13.xlsx

[Open the file](inputs/reject_queue_2026-04-13.xlsx) · Excel workbook, 17 KB

**Sheet: Reject Queue**

| Claim Ref | Last Sent | Facility | Resident No. | Init. | BIN (101-A1) | PCN (104-A4) | Group ID (301-C1) | Cardholder ID (302-C2) | Date of Birth (304-C4) | Sex | Patient Residence (384-4X) | Pharmacy Service Type (147-U7) | Date of Service (401-D1) | Rx No. (402-D2) | Fill No. (403-D3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RJ0413-01 | 2026-04-08 | INW | 11508 | G.L. | 028114 | TBMRXD | TBPD26 | TB630175268 | 19461109 | M | 3 | 5 | 20251222 | 7358316 | 0 |
| RJ0413-02 | 2026-01-05 | RIV | 20764 | C.V. | 004740 | YHT6180K2D |   | PENDING | 19630419 | F | 3 | 5 | 20260105 | 7361904 | 0 |
| RJ0413-03 | 2026-01-19 | RIV | 20764 | C.V. | 004740 | YHT6180K2D |   | PENDING | 19630419 | F | 3 | 5 | 20260119 | 7365577 | 0 |
| RJ0413-04 | 2026-03-27 | CON | 30418 | S.P. | 025590 | MTRF | MTRET | MT5530476 | 19400617 | F | 3 | 5 | 20260327 | 7396642 | 0 |
| RJ0413-05 | 2026-04-06 | INW | 11731 | F.B. | 028114 | TBMRXD | TBPD26 | TB627864130 | 19451031 | M | 3 | 5 | 20260406 | 7402177 | 0 |
| RJ0413-06 | 2026-04-06 | INW | 11842 | M.K. | 028114 | TBMRXD | TBPD26 | TB604781352 | 19390722 | F | 3 | 5 | 20260406 | 7402232 | 0 |
| RJ0413-07 | 2026-04-06 | INW | 11842 | M.K. | 028114 | TBMRXD | TBPD26 | TB604781352 | 19390722 | F | 3 | 5 | 20260406 | 7402279 | 0 |
| RJ0413-08 | 2026-04-07 | RIV | 20211 | A.S. | 026871 | GMRX | GARNETB | G4460137501 | 19450530 | M | 3 | 5 | 20260407 | 7345437 | 2 |
| RJ0413-09 | 2026-04-07 | RIV | 20355 | I.M. | 028114 | TBMRXD | TBPD26 | TB611940573 | 19420324 | F | 3 | 5 | 20260407 | 7402297 | 0 |
| RJ0413-10 | 2026-04-07 | RIV | 20517 | D.F. | 028114 | TBMRXD | TBPD26 | TB617305884 | 19381103 | M | 3 | 5 | 20260407 | 7402309 | 0 |
| RJ0413-11 | 2026-04-07 | CON | 30922 | N.R. | 026871 | GMRX | GARNETB | G4471820601 | 19370126 | F | 3 | 5 | 20260407 | 7402351 | 0 |
| RJ0413-12 | 2026-04-07 | CON | 31206 | L.B. | 028114 | TBMRXD | TBPD26 | TB622890147 | 19411205 | F | 3 | 5 | 20260407 | 7353267 | 5 |
| RJ0413-13 | 2026-04-07 | CON | 31206 | L.B. | 028114 | TBMRXD | TBPD26 | TB622890147 | 19411205 | F | 3 | 5 | 20260407 | 7354364 | 3 |
| RJ0413-14 | 2026-04-07 | CON | 31590 | T.G. | 024718 | BWHP | MMC | BW00719642 | 19710830 | M | 3 | 5 | 20260407 | 7402376 | 0 |
| RJ0413-15 | 2026-04-08 | INW | 11068 | C.R. | 028114 | TBMRXD | TBPD26 | TB629640317 | 19500623 | M | 3 | 5 | 20260408 | 7402394 | 0 |
| RJ0413-16 | 2026-04-08 | INW | 11290 | E.C. | 004740 | YHT6180K2D |   | LX26014V | 19441008 | F | 3 | 5 | 20260408 | 7351623 | 6 |
| RJ0413-17 | 2026-04-08 | INW | 11420 | S.W. | 028114 | TBMRXD | TBPD26 | TB619027745 | 19430707 | F | 3 | 5 | 20260408 | 7402436 | 0 |
| RJ0413-18 | 2026-04-08 | INW | 11913 | R.H. | 028114 | TBMRXD | TBPD26 | TB608831426 | 19400202 | F | 3 | 5 | 20260408 | 7402452 | 0 |
| RJ0413-19 | 2026-04-08 | RIV | 20159 | R.N. | 027563 | PALMAPD | HTSNP | PAL40721985 | 19401020 | F | 3 | 5 | 20260408 | 7338358 | 5 |
| RJ0413-20 | 2026-04-08 | RIV | 20211 | A.S. | 026871 | GMRX | GARNETB | G4460137501 | 19450530 | M | 3 | 5 | 20260408 | 7402509 | 0 |
| RJ0413-21 | 2026-04-08 | RIV | 20577 | L.J. | 028114 | TBMRXD | TBPD26 | TB605129463 | 19370612 | M | 3 | 5 | 20260408 | 7402544 | 0 |
| RJ0413-22 | 2026-04-08 | RIV | 20933 | H.W. | 025590 | MTRF | MTRET | MT5508213 | 19360928 | M | 3 | 5 | 20260408 | 7339204 | 4 |
| RJ0413-23 | 2026-04-08 | RIV | 20948 | N.G. | 026871 | GMRX | GARNETB | G4478835001 | 19470225 | M | 3 | 5 | 20260408 | 7333560 | 1 |
| RJ0413-24 | 2026-04-08 | CON | 30277 | M.S. | 028114 | TBMRXD | TBPD26 | TB601753908 | 19340309 | F | 3 | 5 | 20260408 | 7402585 | 0 |
| RJ0413-25 | 2026-04-08 | CON | 30922 | N.R. | 026871 | GMRX | GARNETB | G4471820601 | 19370126 | F | 3 | 5 | 20260408 | 7345347 | 6 |
| RJ0413-26 | 2026-04-08 | CON | 31133 | A.T. | 028114 | TBMRXD | TBPD26 | TB633416080 | 19480113 | M | 3 | 5 | 20260408 | 7402608 | 0 |
| RJ0413-27 | 2026-04-08 | CON | 31344 | V.N. | 004740 | YHT6180K2D |   | TJ19628R | 19781121 | F | 3 | 5 | 20260408 | 7339852 | 1 |
| RJ0413-28 | 2026-04-08 | CON | 31492 | B.V. | 026871 | GMRX | GARNETB | G4487046301 | 19440129 | F | 3 | 5 | 20260408 | 7402666 | 0 |
| RJ0413-29 | 2026-04-09 | INW | 11114 | D.E. | 028114 | TBMRXD | TBPD26 | TB602296751 | 19410117 | M | 3 | 5 | 20260409 | 7402695 | 0 |
| RJ0413-30 | 2026-04-09 | INW | 11203 | H.P. | 026871 | GMRX | GARNETB | G4466802701 | 19460404 | F | 3 | 5 | 20260409 | 7402738 | 0 |
| RJ0413-31 | 2026-04-09 | INW | 11377 | J.A. | 025590 | MTRF | MTRET | MT5561907 | 19430214 | F | 3 | 5 | 20260409 | 7334017 | 2 |
| RJ0413-32 | 2026-04-09 | INW | 11508 | G.L. | 028114 | TBMRXD | TBPD26 | TB630175268 | 19461109 | M | 1 | 5 | 20260409 | 7402775 | 0 |
| RJ0413-33 | 2026-04-09 | INW | 11655 | P.D. | 028114 | TBMRXD | TBPD26 | TB600482719 | 19350803 | F | 3 | 5 | 20260409 | 7402830 | 0 |
| RJ0413-34 | 2026-04-09 | RIV | 20688 | B.O. | 004740 | YHT6180K2D |   | PN83350K | 19740512 | M | 3 | 5 | 20260409 | 7354799 | 2 |
| RJ0413-35 | 2026-04-09 | RIV | 20688 | B.O. | 004740 | YHT6180K2D |   | PN83350K | 19740512 | M | 3 | 5 | 20260409 | 7402849 | 0 |
| RJ0413-36 | 2026-04-09 | RIV | 20846 | E.D. | 026871 | GMRX | GARNETB | G4490713201 | 19390516 | F | 3 | 5 | 20260409 | 7402873 | 0 |
| RJ0413-37 | 2026-04-09 | CON | 30277 | M.S. | 028114 | TBMRXD | TBPD26 | TB601753908 | 19340309 | F | 3 | 5 | 20260409 | 7402924 | 0 |
| RJ0413-38 | 2026-04-09 | CON | 31780 | W.T. | 026871 | GMRX | GARNETB | G4485561901 | 19470715 | M | 3 | 5 | 20260409 | 7402950 | 0 |
| RJ0413-39 | 2026-04-09 | MHH | 40263 | W.R. | 028114 | TBMRXD | TBPD26 | TB624417836 | 19431127 | M | 4 | 5 | 20260409 | 7402977 | 0 |
| RJ0413-40 | 2026-04-09 | MHH | 40318 | T.M. | 026871 | GMRX | GARNETB | G4483390201 | 19440808 | F | 3 | 5 | 20260409 | 7402993 | 0 |
| RJ0413-41 | 2026-04-09 | MHH | 40409 | E.L. | 012345 | P024012345 |   | EP20871446 | 19481230 | F | 4 | 5 | 20260409 | 7403050 | 0 |
| RJ0413-42 | 2026-04-10 | INW | 11731 | F.B. | 028114 | TBMRXD | TBPD26 | TB627864130 | 19451031 | M | 3 | 5 | 20260410 | 7403077 | 0 |
| RJ0413-43 | 2026-04-10 | RIV | 20402 | J.K. | 028114 | TBMRXD | TBPD26 | TB616258094 | 19420811 | M | 3 | 5 | 20260410 | 7403137 | 0 |
| RJ0413-44 | 2026-04-10 | RIV | 20490 | Y.C. | 026871 | GMRX | GARNETB | G4472290801 | 19410906 | F | 3 | 5 | 20260410 | 7403164 | 0 |
| RJ0413-45 | 2026-04-10 | CON | 30655 | K.Z. | 028114 | TBMRXD | TBPD26 | TB625507391 | 19440427 | M | 3 | 5 | 20260410 | 7403176 | 0 |
| RJ0413-46 | 2026-04-10 | CON | 31047 | O.P. | 027563 | PALMAPD | HTSNP | PAL40366914 | 19381218 | F | 3 | 5 | 20260410 | 7403212 | 0 |
| RJ0413-47 | 2026-04-10 | MHH | 40127 | F.J. | 028114 | TBMRXD | TBPD26 | TB612084497 | 19450919 | F | 4 | 5 | 20260410 | 7403240 | 0 |
| RJ0413-48 | 2026-04-10 | MHH | 40350 | A.B. | 028114 | TBMRXD | TBPD26 | TB618770325 | 19410415 | F | 4 | 5 | 20260410 | 7403284 | 0 |
| RJ0413-49 | 2026-04-11 | INW | 11655 | P.D. | 028114 | TBMRXD | TBPD26 | TB600482719 | 19350803 | F | 3 | 5 | 20260411 | 7403311 | 0 |
| RJ0413-50 | 2026-04-11 | MHH | 40263 | W.R. | 028114 | TBMRXD | TBPD26 | TB624417836 | 19431127 | M | 4 | 5 | 20260411 | 7346463 | 3 |

… (more columns in the original file)
