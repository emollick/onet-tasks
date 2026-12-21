# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Redan\_credit\_analysis.xlsx

[Open the file](output/Redan_credit_analysis.xlsx) · Excel workbook, 119 KB

**Sheet: Summary**

| Redan Mechanical Contractors, LLC: credit review summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Account 118-40627. Review date March 16, 2026. Every figure on this sheet is linked to the sheet named beside it. |   |   |   |   |   |   |   |   |
| Conclusion |   |   |   |   |   |   |   |   |
| Risk grade proposed (now 3) | 6 | High risk. CR-200, section 5: protected terms only, no extended terms, monthly review. |   |   |   |   |   |   |
| Request: \$6,000,000 and net 60 | Decline |   |   |   |   |   |   |   |
| Recommended: total cap, of which open account / named factory orders | 4500000 | Open account 2,500,000 to April 30, then 2,000,000. Named factory-order limits 2,640,000. Net 30. |   |   |   |   |   |   |
| Where we stand today | Amount | Sheet |   |   |   |   |   |   |
| Owed to us at March 13 | 2,325,035.79 | Open\_invoices |   |   |   |   |   |   |
| Past due at the review date | 1,604,532.42 | Open\_invoices |   |   |   |   |   |   |
| Protected today | 1,576,107.41 | Jobs |   |   |   |   |   |   |
| Not protected today | 748928 | Jobs |   |   |   |   |   |   |
| if the Etowah affidavit is missed, add | 318450 | Open\_invoices |   |   |   |   |   |   |
| once the Fairburn notice is sent, deduct | 96340 | Jobs |   |   |   |   |   |   |
| More than 90 days from invoice | 466675 | Open\_invoices |   |   |   |   |   |   |
| Ceiling on unprotected exposure | 186187 | Net\_worth |   |   |   |   |   |   |
| Adjusted tangible net worth | 1,861,873.88 | Net\_worth |   |   |   |   |   |   |
| kind to Redan / severe | 6,199,794 / 653,874 | Net\_worth |   |   |   |   |   |   |
| Etowah, likely profit or (loss) | -2,686,839.07 | Etowah |   |   |   |   |   |   |
| Bank line: available or (overdrawn), February 28 | -15505 | Bank |   |   |   |   |   |   |
| Not on credit hold: ships by March 31 | 670090 | Orders |   |   |   |   |   |   |
| Not on credit hold: factory releases by March 31 | 910000 | Orders |   |   |   |   |   |   |
| Exposure at month end | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 |
| As requested: total | 3,389,638.36 | 5,577,477.37 | 6743240 | 7188720 | 6151560 | 5148630 | 4124300 | 1223000 |
| As requested: not protected | 1,955,937.44 | 4,591,032.69 | 5514810 | 4987610 | 4577300 | 4473400 | 4078400 | 1223000 |
| not protected if the Fairburn notice goes out | 1,571,197.44 | 4,090,027.57 | 4862010 | 4108310 | 1834700 | 1180400 | 1048700 | 1048700 |
| As requested: total if Etowah and Northlake stay unpaid | 3,537,414.50 | 6,467,888.98 | 7,633,651.61 | 8,079,131.61 | 6151560 | 5148630 | 4124300 | 1223000 |
| As recommended: total | 2,845,198.36 | 4,256,457.37 | 4300470 | 3695440 | 2909960 | 2157080 | 174300 | 61900 |
| As recommended: not protected | 576157 | 9377.57 | 0 | 0 | 0 | 0 | 0 | 0 |
| not protected if Northlake stays unpaid | 576157 | 157603 | 148225 | 148225 | 0 | 0 | 0 | 0 |
| Ceiling on unprotected exposure | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 |
| Workbook checks | All OK |   |   |   |   |   |   |   |
| How to use this workbook |   |   |   |   |   |   |   |   |
| Assumptions: payment speed, dates, deposit, whether the affidavit and notice are done. Start here. |   |   |   |   |   |   |   |   |
| Jobs: which balances count as protected, and how each job is treated. Rights\_and\_deadlines gives the reasons and the diary. |   |   |   |   |   |   |   |   |
| Exposure\_request and Exposure\_plan: the two projections, month by month and job by job. Open\_invoices and Orders feed them. |   |   |   |   |   |   |   |   |
| Net\_worth, Etowah, Margin\_fade: how the net worth and the ceiling are reached, in three cases. |   |   |   |   |   |   |   |   |
| Bank, Financials, Payment\_record, Guarantor: the evidence for the grade. |   |   |   |   |   |   |   |   |
| Ledger is source data. Checks ties everything back to the files and lists what is still unknown. |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |
|---|---|---|
| Blue figures on a cream ground are inputs. Change them here and every other sheet follows. |   |   |
| Assumption | Value | Basis |
| Dates |   |   |
| Review date | 2026-03-16 | Set by Chidi Adams, March 16. |
| Ledger posted through | 2026-03-13 | Ledger run 03/16/2026 06:02. |
| Payment timing |   |   |
| Present terms, days | 30 | Customer master. |
| Terms requested, days | 60 | Ms. Ward, March 9. Applied to invoices dated on or after the effective date. |
| Effective date of requested terms | 2026-04-01 | Ms. Ward, March 9. |
| Days-late window starts | 2025-12-14 | The last 90 days of payments in our ledger. |
| Days late, measured | 24 | Dollar-weighted days past due on invoices paid in the window (CR-200, 2.3). It leaves out invoices still unpaid, so it flatters Redan. |
| Days late, override (blank = use measured) |   | Try 36 (Meridian, all suppliers, February) or higher. |
| Days late used | 24 | Feeds both projections. |
| Arrears assumed paid on | 2026-04-30 | Invoices already later than the normal pattern on the review date. A kind assumption: April collections would have to exceed any month in the ledger. |
| Stuck case: Etowah and Northlake paid on | 2026-07-31 | Redan has paid nothing on Etowah since January 15 or Northlake since January 8. July 31 is Redan's own Etowah completion date. |
| Protection |   |   |
| Etowah affidavit filed by March 19? (Y/N) | Y | N moves the \$318,450 covered by the December 19 waiver to unprotected. |
| Fairburn notice: count it as sent in the request case? (Y/N) | N | N because CR-200, 3.1 tests rights held on the review date. The notice can still be given until March 26. |
| Payer undertakings cover goods from factory release? (Y/N) | Y | Plan case. The joint check agreement must say so. If it does not, unshipped goods are unprotected. |
| Recommended terms |   |   |
| Deposit on factory orders | 0.3 | CR-200, 6.3: usual range 25% to 30%. Top of the range for a grade 6. |
| Fairburn factory orders: 1 = Redan buys, 2 = Corvane buys direct | 1 | 1: joint check agreement plus deposit (the larger exposure, so the limits are sized on it). 2: not on Redan's account. |
| Ceiling on unprotected exposure, share of adjusted net worth | 0.1 | CR-200, 4.1. |
| Exposure share by treatment |   |   |
| OPEN: net 30 on our own lien or bond right | 1 | Full price on account. |
| JCA: net 30 under a signed joint check agreement | 1 | Full price on account. |
| JCA-DEP: joint check agreement and deposit | 0.7 | Deposit received before release. |
| OFF: direct purchase order, cash, or not supplied | 0 | Nothing on Redan's account. |
| Color code throughout: blue on cream = input or a figure copied from a source file; black = formula. Job-by-job assumptions (protected or not, treatment, earliest date) are on the Jobs sheet. Etowah, net worth and bank assumptions are on their own sheets. |   |   |

**Sheet: Jobs**

| Job by job: what protects us, and how each job is handled |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Inputs in columns F to K drive the exposure sheets. Reasons are on the Rights and deadlines sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Job account | Job | Owed to us 03/13/2026 | Orders still to come | Highest month end, plan | Delivered goods protected today? (Y/N) | Plan: present invoices protected? (Y/N) | Plan: new deliveries protected? (Y/N) | Plan: stock treatment | Plan: factory treatment | Plan: nothing before | Handling |
| RED-0338 | Northlake Commons | 148225 | 0 | 148225 | N | N | N | OFF | OFF | 2026-03-16 | No orders open. Collect the \$148,225 from Halvorsen's final payment by joint check. Our lien date passed on March 2. |
| RED-0340 | Etowah Patient Tower | 742186 | 978310 | 679150 | Y | Y | Y | JCA | JCA | 2026-04-07 | File the affidavit by March 19. No new shipment until Brightwell-Kane signs a joint check agreement and the \$318,450 is paid. Lien date May 25. |
| RED-0343 | Decatur Square | 63780.1 | 21850 | 73662.5 | Y | Y | Y | OPEN | OPEN | 2026-03-16 | Ship on net 30. Search the index again first. Lien date May 20. |
| RED-0349 | Sweetwater Creek Plant 3 | 386411 | 123850 | 327084 | N | N | Y | JCA | JCA | 2026-04-07 | Hold stock until Tri-Basin signs a joint check agreement that also covers the present balance. Counsel to test the bond position. |
| RED-0352 | VA Chiller Plant | 294870 | 411800 | 354018 | Y | Y | Y | OPEN | JCA-DEP | 2026-03-16 | Stock on net 30. Pumps: no release on March 20 without Sandhill's agreement and the deposit. Miller Act notice by May 18. |
| RED-0355 | Edgewood Yards | 210365 | 330150 | 179950 | Y | Y | Y | OPEN | OPEN | 2026-03-16 | Ship on net 30. If the February 20 waiver is unpaid, affidavit by May 21. Lien date June 2. |
| RED-0358 | Allatoona Schools | 264906 | 944400 | 709290 | Y | Y | Y | OPEN | JCA-DEP | 2026-03-16 | Stock on net 30. Rooftop units: no release on March 27 without the deposit and either the District's joint check agreement or Cumberland's written word that its bond covers the units from release. Get a copy of the bond. |
| RED-0364 | Fairburn DC-2 | 96340 | 4296100 | 2651580 | N | Y | Y | OPEN | JCA-DEP | 2026-03-16 | Notice to Contractor by March 26, before anything more ships. Factory orders only on Corvane's own purchase order, or its joint check agreement plus the deposit. |
| RED-0367 | Federal Records Annex | 0 | 1244000 | 0 | N | N | N | OFF | OFF | 2026-03-16 | Not on Redan's account. Sell direct to Lanier or Ridgeline, or for cash in advance. |
| RED-0001 | Shop stock | 117952 | 240300 | 100848 | N | N | N | OFF | OFF | 2026-03-16 | Cash on delivery from today. Collect the present balance as it falls due. |
| Total |   | 2,325,035.79 | 8590760 |   |   |   |   |   |   |   |   |
| Column K delays every order on the job until that date and moves the ship date by the same number of days. The VA pumps (Orders, column K) carry their own date. Treatments are defined at the foot of the Assumptions sheet. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rights\_and\_deadlines**

| What right we hold on each job, and when it runs out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Georgia lien and bond law and the federal Miller Act, as I understand them. Statutes are cited from knowledge, not checked against current text. Counsel must confirm before we file or rely on any of them. |   |   |   |   |   |   |   |   |   |   |   |
| Job | Owed to us | Source of protection | Notice of Commence-ment filed | Our first delivery | Notice due | Notice sent | In time? | Last delivery | Right | Claim date (last delivery + 90 days) | Why |
| Northlake Commons | 148225 | Lien on private property (OCGA 44-14-361.1) | 2024-10-14 | 2024-11-21 | 2024-12-21 | 2024-12-09 | Yes | 2025-12-02 | Lost | 2026-03-02 | Notice was good, but the 90 days to file a lien ended on March 2 and the job sheet shows no filing. The desk status "awaiting payment" hides this. We are an ordinary creditor for the whole balance. |
| Etowah Patient Tower | 742186 | Lien on private property | 2024-08-19 | 2024-11-06 | 2024-12-06 | 2024-11-25 | Yes | 2026-02-24 | Held | 2026-05-25 | Notice was given 19 days after first delivery. One gap: the December 19 interim waiver for \$318,450 is unpaid. Under OCGA 44-14-366 the sum is treated as paid 90 days after the waiver, on March 19, unless an affidavit of nonpayment is filed in Bartow County first. Ask counsel to confirm that the … |
| Decatur Square | 63780.1 | Lien on private property | none | 2024-12-11 | not required | - | - | 2026-02-19 | Held | 2026-05-20 | No Notice of Commencement is on record (searched February 9), so no Notice to Contractor was needed. "No notice" on the job sheet does not mean no right. Search again before we rely on it. |
| Sweetwater Creek Plant 3 | 386411 | Payment bond of Tri-Basin (OCGA 36-91-92) | 2025-04-14 | 2025-05-20 | 2025-06-19 | 2025-07-11 | No, 22 days late | 2026-02-26 | In doubt | 2026-05-27 | We sell to a subcontractor, so notice to Tri-Basin was due within 30 days of first delivery, by June 19, 2025. It went on July 11, 22 days late. "Bonded, notice on file" is not enough. No lien on public property. If the Notice of Commencement was itself defective, notice within 90 days of last … |
| VA Chiller Plant | 294870 | Payment bond of Sandhill (Miller Act, 40 USC 3133) | none | 2025-07-15 | not required | - | - | 2026-02-17 | Held | 2026-05-18 | We supply a first-tier subcontractor, so we are within the Act. No early notice is required. Written notice must reach Sandhill within 90 days of last delivery, and suit within one year. |
| Edgewood Yards | 210365 | Lien on private property | 2025-07-21 | 2025-08-05 | not required | - | - | 2026-03-04 | Held | 2026-06-02 | Redan holds its contract from the owner, so it is the contractor and we deal with it directly. Notice to Contractor is not required. February 20 waiver for \$85,148 is unpaid: its 90 days end May 21. |
| Allatoona Schools | 264906 | Payment bond of Cumberland, Redan as principal (OCGA 36-91) | 2025-09-22 | 2025-10-09 | not required | - | - | 2026-03-10 | Held | 2026-06-08 | We contract directly with the bonded contractor, so no notice is required. Cumberland is a source other than Redan and its owners. Any claim would also be a default under Redan's bank agreement (9.1(d)). Obtain the bond. |
| Fairburn DC-2 | 96340 | Lien on private property | 2026-01-20 | 2026-02-24 | 2026-03-26 | not sent | Still open | 2026-03-09 | Open | 2026-06-07 | Notice has not been sent, but it is not late until March 26 (30 days after first delivery). Unprotected today, protected for delivered goods once it goes. It gives nothing for goods released to the factory and not delivered. |
| Federal Records Annex | 0 | None | none | - | not required | - | - | - | None | - | Ridgeline's bond does not reach us. The Miller Act covers those who deal with the prime contractor or with a first-tier subcontractor. Lanier is first tier, Redan is second, and we would supply Redan. Lanier has no bond and issues no joint checks. No lien on federal property. If Lanier itself buys … |
| Shop stock | 117952 | None | - | - | not required | - | - | - | None | - | Goods are not tied to a property. |
| Diary, in date order |   |   |   |   |   |   |   |   |   |   |   |
| Date | Days left | Action |   |   |   |   | Amount |   |   | Job |   |
| 2026-03-19 | 3 | File affidavit of nonpayment, Bartow County; copy to owner and Brightwell-Kane by certified mail |   |   |   |   | 318450 |   |   | Etowah |   |
| 2026-03-20 | 4 | VA pumps: factory release date. No release without agreement and deposit |   |   |   |   | 126300 |   |   | VA |   |
| 2026-03-26 | 10 | Send Notice to Contractor to Corvane and the owner, certified mail |   |   |   |   | 96340 |   |   | Fairburn |   |
| 2026-03-27 | 11 | Rooftop units: factory release date. No release without agreement and deposit |   |   |   |   | 783700 |   |   | Allatoona |   |
| 2026-04-10 | 25 | Chillers: factory release date. Conditions met or no release |   |   |   |   | 1884000 |   |   | Fairburn |   |
| 2026-05-18 | 63 | Miller Act notice to Sandhill if anything is unpaid (moves with later deliveries) |   |   |   |   | 294870 |   |   | VA |   |
| 2026-05-20 | 65 | Lien date (moves with later deliveries) |   |   |   |   | 63780.1 |   |   | Decatur |   |
| 2026-05-21 | 66 | Affidavit of nonpayment if the February 20 waiver is unpaid, Fulton County |   |   |   |   | 85148.4 |   |   | Edgewood |   |
| 2026-05-25 | 70 | Lien date, Memorial Day: file by May 22 (moves with later deliveries) |   |   |   |   | 742186 |   |   | Etowah |   |
| 2026-05-27 | 72 | Protective bond notice to Tri-Basin, if counsel advises it |   |   |   |   | 386411 |   |   | Sweetwater |   |
| 2026-06-02 | 78 | Lien date (moves with later deliveries) |   |   |   |   | 210365 |   |   | Edgewood |   |
| Waiver practice: every interim waiver in the log was signed before the money arrived, on average 38 days before. Each one starts a 90-day clock. I suggest the desk diary an affidavit at day 75 for every unpaid waiver, and release waivers only against funds on this account. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Exposure\_request**

| Exposure if we agree to the request as written |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$6,000,000 limit, net 60 from April 1, every order filled on its scheduled dates. Protection counted on the rights we hold today. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| Present invoices |   | 1,809,548.36 | 42377.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| New shipments, unpaid |   | 670090 | 1769700 | 2139940 | 3369120 | 4534560 | 4398930 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Released to factory, not shipped |   | 910000 | 3765400 | 4603300 | 3819600 | 1617000 | 749700 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total exposure |   | 3,389,638.36 | 5,577,477.37 | 6743240 | 7188720 | 6151560 | 5148630 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Not protected |   | 1,955,937.44 | 4,591,032.69 | 5514810 | 4987610 | 4577300 | 4473400 | 4078400 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Protected |   | 1,433,700.92 | 986445 | 1228430 | 2201110 | 1574260 | 675230 | 45900 | 0 | 0 | 0 | 0 | 0 |
| Ceiling on unprotected exposure (CR-200, 4.1) |   | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 |
| Unprotected above the ceiling |   | 1,769,750.05 | 4,404,845.30 | 5,328,622.61 | 4,801,422.61 | 4,391,112.61 | 4,287,212.61 | 3,892,212.61 | 1,036,812.61 | 148413 | 0 | 0 | 0 |
| Total if Etowah and Northlake arrears stay unpaid |   | 3,537,414.50 | 6,467,888.98 | 7,633,651.61 | 8,079,131.61 | 6151560 | 5148630 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Not protected, same case |   | 1,955,937.44 | 4,739,258.05 | 5,663,035.36 | 5,135,835.36 | 4577300 | 4473400 | 4078400 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Highest month end, total |   | 7188720 | 2026-06-30 |   |   |   |   |   |   |   |   |   |   |
| Highest month end, not protected |   | 5514810 | 2026-05-31 |   |   |   |   |   |   |   |   |   |   |
| Highest month end if arrears stay unpaid |   | 8,079,131.61 | 2026-06-30 |   |   |   |   |   |   |   |   |   |   |
| Not protected, if the Fairburn notice goes out by March 26 |   | 1,571,197.44 | 4,090,027.57 | 4862010 | 4108310 | 1834700 | 1180400 | 1048700 | 1048700 | 272700 | 54500 | 26500 | 0 |
| Total counting goods only when they ship (the basis Redan describes) |   | 2,479,638.36 | 1,812,077.37 | 2139940 | 3369120 | 4534560 | 4398930 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
| Total exposure at other payment speeds |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
|   | 0 | 3,381,082.27 | 4865010 | 6743240 | 6231960 | 5495430 | 4164100 | 1847800 | 869100 | 54500 | 26500 | 0 | 0 |
|   | 12 | 3,288,978.57 | 5535100 | 6743240 | 6755020 | 5860210 | 4385200 | 3759800 | 896100 | 84000 | 54500 | 26500 | 0 |
|   | 24 | 3,389,638.36 | 5,577,477.37 | 6743240 | 7188720 | 6151560 | 5148630 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
|   | 36 | 3,643,231.37 | 5,988,531.22 | 7120040 | 7331570 | 6828610 | 5634830 | 4354200 | 3759800 | 895600 | 54500 | 26500 | 0 |
|   | 48 | 3,818,104.50 | 6,370,259.40 | 7413330 | 7331570 | 7373820 | 6194210 | 4784030 | 3787800 | 1035000 | 145900 | 54500 | 26500 |
|   | 60 | 3,905,125.79 | 6,921,398.13 | 7,602,913.68 | 7331570 | 7635370 | 6675160 | 5726230 | 4283500 | 1902300 | 334600 | 54500 | 26500 |
| The bank line matures June 30. At any of these payment speeds the highest month end falls between \$6.7 million and \$7.6 million, because factory orders count from release. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total exposure by job |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 148225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 780810 | 679150 | 710980 | 649060 | 299160 | 80930 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 73662.5 | 21850 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 398324 | 123850 | 52610 | 52610 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0352 | VA Chiller Plant | 391908 | 214700 | 269200 | 323400 | 180500 | 54200 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0355 | Edgewood Yards | 177950 | 179950 | 179950 | 284250 | 150200 | 150200 | 45900 | 0 | 0 | 0 | 0 | 0 |
| RED-0358 | Allatoona Schools | 919371 | 800795 | 852000 | 944400 | 944400 | 389900 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0364 | Fairburn DC-2 | 384740 | 3,356,405.12 | 3508200 | 3734700 | 3395400 | 3293000 | 3029700 | 174300 | 61900 | 0 | 0 | 0 |
| RED-0367 | Federal Records Annex | 0 | 148600 | 1112800 | 1112800 | 1095400 | 1095400 | 964200 | 964200 | 188700 | 0 | 0 | 0 |
| RED-0001 | Shop stock | 114648 | 52177.6 | 57500 | 87500 | 86500 | 85000 | 84500 | 84500 | 84000 | 54500 | 26500 | 0 |
| Total |   | 3,389,638.36 | 5,577,477.37 | 6743240 | 7188720 | 6151560 | 5148630 | 4124300 | 1223000 | 334600 | 54500 | 26500 | 0 |
| A. Present invoices still unpaid |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 148225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 594410 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 51812.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 327084 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0352 | VA Chiller Plant | 177208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0355 | Edgewood Yards | 177950 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0358 | Allatoona Schools | 135671 | 17094.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0364 | Fairburn DC-2 | 96340 | 15905.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0367 | Federal Records Annex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0001 | Shop stock | 100848 | 9377.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 1,809,548.36 | 42377.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B. New shipments, unpaid |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 186400 | 679150 | 710980 | 649060 | 299160 | 80930 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 21850 | 21850 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 71240 | 123850 | 52610 | 52610 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0352 | VA Chiller Plant | 88400 | 88400 | 269200 | 323400 | 180500 | 54200 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0355 | Edgewood Yards | 0 | 179950 | 179950 | 284250 | 150200 | 150200 | 45900 | 0 | 0 | 0 | 0 | 0 |
| RED-0358 | Allatoona Schools | 0 | 0 | 68300 | 944400 | 944400 | 389900 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0364 | Fairburn DC-2 | 288400 | 485100 | 652800 | 879300 | 2742600 | 3293000 | 3029700 | 174300 | 61900 | 0 | 0 | 0 |
| RED-0367 | Federal Records Annex | 0 | 148600 | 148600 | 148600 | 131200 | 345700 | 964200 | 964200 | 188700 | 0 | 0 | 0 |

… (26 more rows in the original file)

**Sheet: Exposure\_plan**

| Exposure under the recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net 30, deposits, joint check agreements, no Annex on account, shop stock for cash. Assumes every condition is met on time. Where it is not met, nothing ships and the figure is lower. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| Present invoices |   | 1,809,548.36 | 42377.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| New shipments, unpaid |   | 398650 | 1578300 | 1753100 | 1696660 | 2453000 | 2157080 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Released to factory, not shipped |   | 637000 | 2635780 | 2547370 | 1998780 | 456960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total exposure |   | 2,845,198.36 | 4,256,457.37 | 4300470 | 3695440 | 2909960 | 2157080 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Not protected |   | 576157 | 9377.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Protected |   | 2,269,040.92 | 4,247,079.80 | 4300470 | 3695440 | 2909960 | 2157080 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Ceiling on unprotected exposure (CR-200, 4.1) |   | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 | 186187 |
| Unprotected above the ceiling |   | 389970 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total if Etowah and Northlake arrears stay unpaid |   | 2,992,974.50 | 5,146,868.98 | 5,190,881.61 | 4,585,851.61 | 2909960 | 2157080 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Not protected, same case |   | 576157 | 157603 | 148225 | 148225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Highest month end, total |   | 4300470 | 2026-05-31 |   |   |   |   |   |   |   |   |   |   |
| Highest month end, not protected |   | 576157 | 2026-03-31 |   |   |   |   |   |   |   |   |   |   |
| Highest month end if arrears stay unpaid |   | 5,190,881.61 | 2026-05-31 |   |   |   |   |   |   |   |   |   |   |
| Row 14 should not arise if the conditions hold: the chillers are not released until everything more than 90 days old (\$466,675) is paid, and nothing new ships to Etowah before then. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factory orders, released or shipped, unpaid (named job limits) |   | 637000 | 2635780 | 2635780 | 2635780 | 2207030 | 1998780 | 0 | 0 | 0 | 0 | 0 | 0 |
| Everything else (open account limit) |   | 2,208,198.36 | 1,620,677.37 | 1664690 | 1059660 | 702930 | 158300 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Fairburn factory orders |   | 0 | 1998780 | 1998780 | 1998780 | 1998780 | 1998780 | 0 | 0 | 0 | 0 | 0 | 0 |
| Allatoona rooftop units |   | 548590 | 548590 | 548590 | 548590 | 208250 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VA pumps |   | 88410 | 88410 | 88410 | 88410 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Not protected if undertakings do not cover unshipped goods |   | 1,213,157.44 | 2,645,157.57 | 2547370 | 1998780 | 456960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total if Corvane buys the Fairburn factory orders direct |   | 2,845,198.36 | 2,257,677.37 | 2301690 | 1696660 | 911180 | 158300 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| Proposed limits |   | Limit | Highest use | Room |   |   |   |   |   |   |   |   |   |
| Open account, to April 30 |   | 2500000 | 2,208,198.36 | 291802 |   |   |   |   |   |   |   |   |   |
| Open account, from May 1 |   | 2000000 | 1664690 | 335310 |   |   |   |   |   |   |   |   |   |
| Fairburn factory orders |   | 2000000 | 1998780 | 1220 |   |   |   |   |   |   |   |   |   |
| Allatoona rooftop units |   | 550000 | 548590 | 1410 |   |   |   |   |   |   |   |   |   |
| VA pumps |   | 90000 | 88410 | 1590 |   |   |   |   |   |   |   |   |   |
| Total, all limits together |   | 4500000 | 4300470 | 199530 |   |   |   |   |   |   |   |   |   |
| Total exposure by job |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 148225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 594410 | 679150 | 568130 | 299160 | 80930 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 73662.5 | 21850 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 327084 | 123850 | 52610 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0352 | VA Chiller Plant | 354018 | 176810 | 231310 | 142610 | 54200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0355 | Edgewood Yards | 177950 | 179950 | 179950 | 104300 | 150200 | 45900 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0358 | Allatoona Schools | 684261 | 565685 | 616890 | 709290 | 300650 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0364 | Fairburn DC-2 | 384740 | 2,499,785.12 | 2651580 | 2440080 | 2323980 | 2111180 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| RED-0367 | Federal Records Annex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0001 | Shop stock | 100848 | 9377.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 2,845,198.36 | 4,256,457.37 | 4300470 | 3695440 | 2909960 | 2157080 | 174300 | 61900 | 0 | 0 | 0 | 0 |
| A. Present invoices still unpaid |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 148225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 594410 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 51812.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 327084 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0352 | VA Chiller Plant | 177208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0355 | Edgewood Yards | 177950 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0358 | Allatoona Schools | 135671 | 17094.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0364 | Fairburn DC-2 | 96340 | 15905.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0367 | Federal Records Annex | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0001 | Shop stock | 100848 | 9377.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 1,809,548.36 | 42377.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B. New shipments, unpaid |   | 2026-03-31 | 2026-04-30 | 2026-05-31 | 2026-06-30 | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 |
| RED-0338 | Northlake Commons | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0340 | Etowah Patient Tower | 0 | 679150 | 568130 | 299160 | 80930 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0343 | Decatur Square | 21850 | 21850 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED-0349 | Sweetwater Creek Plant 3 | 0 | 123850 | 52610 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (31 more rows in the original file)

**Sheet: Net\_worth**

| Adjusted tangible net worth and the ceiling on unprotected exposure |   |   |   |   |
|---|---|---|---|---|
| Starting from Redan's own unaudited balance sheet at February 28, 2026. |   |   |   |   |
|   | Kind to Redan | Base | Severe | Source or reason |
| Members' equity, February 28, 2026 | 10191663 | 10191663 | 10191663 | Interim balance sheet. |
| Less goodwill | -240000 | -240000 | -240000 |   |
| Less due from affiliate | -1633000 | -1633000 | -1633000 | Redan Properties, LLC, owned by the two members. Unsecured, no interest, no repayment date. Up \$85,000 since year end. |
| Tangible net worth, as the bank defines it | 8318663 | 8318663 | 8318663 | The bank minimum is \$8,000,000. |
| Less Etowah: booked profit reversed, loss provided | -1,776,764.07 | -4,480,764.07 | -5,058,764.07 | Etowah sheet. |
| Less disputed final bill, job 22-095 | -342105 | -684210 | -684210 | Halvorsen has disputed it since January 2025. No allowance was made. Kind case: half collected. |
| Less profit booked early on other jobs | 0 | -1,291,815.05 | -1,291,815.05 | Margin fade sheet. 14 of 15 past estimates fell. |
| Less Etowah late damages | 0 | 0 | -630000 | \$630,000 if charged in full. Shown in the severe case only. |
| Adjusted tangible net worth | 6,199,793.93 | 1,861,873.88 | 653874 |   |
| Ceiling on unprotected exposure | 619979 | 186187 | 65387.4 | CR-200, 4.1: 10%, or nil if net worth is nil or negative. |
| Unprotected today | 748928 | 748928 | 748928 | Open invoices where we hold no enforceable right today. |
| Times the ceiling | 1.208 | 4.0224 | 11.4537 |   |
| Ceiling on Redan's own figures, no adjustment beyond the bank definition |   | 831866 |   | Even this is far below the unprotected exposure the request would create. |
| 2025 net income if Etowah had been provided for at year end |   | -2,228,336.07 |   | Reported \$2,111,461. \$1,652,958 of it was Etowah profit. Part of the evidence arrived after year end but before the statements were issued on March 6. |

**Sheet: Etowah**

| Job 24-112, Etowah Regional Patient Tower: cost to finish and likely result |   |   |   |   |
|---|---|---|---|---|
| Redan shows an 8.0% profit and says its cost estimate has not changed. The records it sent us do not support that. |   |   |   |   |
|   | Kind to Redan | Base | Severe | Source or reason |
| Contract price we can count on |   |   |   |   |
| Executed contract and change orders | 21402750 | 21402750 | 21402750 | Change order log: \$20,650,000 plus executed orders CO-001 to CO-010. |
| PCO-014 smoke control: submitted \$743,180 | 743180 | 505000 | 505000 | Work directed in writing. Base uses Brightwell-Kane's own estimate of \$505,000. |
| PCO-017 resequencing and acceleration: submitted \$1,012,400 | 1012400 | 0 | 0 | Returned January 22, citing subcontract 9.4, no damages for delay. |
| PCO-019 supervision and premium time: submitted \$594,420 | 594420 | 0 | 0 | No response. The same clause is likely to be raised. |
| Price used | 23752750 | 21907750 | 21907750 | Redan carries \$23,752,750, all three claims at full value. |
| Cost to finish |   |   |   |   |
| Cost to date, Redan's books at February 28 | 20630265 | 20630265 | 20630265 | Job cost ledger. |
| Our invoices missing from Redan's books | 312214 | 312214 | 312214 | Five Etowah invoices, January 27 to February 24. In our ledger, not in Redan's payables. |
| Months of work left | 5 | 5 | 5 | March 1 to July 31, Redan's own completion date. |
| Field labor per month, share of February | 0.6 | 1 | 1 | Base holds February. Crew has eased only from 45 to 40 since October. Levels 5 to 8 pipe is still to ship. |
| Field labor, February 2026 | 429500 | 429500 | 429500 | Posted labor including burden, crew of 40. |
| Labor to finish | 1288500 | 2147500 | 2147500 | Redan's four labor codes have \$514,276 left. |
| Our materials still on order | 978310 | 978310 | 978310 | Orders sheet. Redan's budget for our materials has \$181,700 left, before the missing invoices. |
| All other budget lines, as Redan has them | 526300 | 526300 | 526300 | Accepted without change: insulation, controls, sheet metal, balancing and the rest. |
| Supervision, trailer and cranes beyond budget | 0 | 0 | 578000 | Severe: 16-month average for five more months, less budget left. The base leaves this out, which offsets any tailing off of labor. |
| Likely total cost | 23,735,589.07 | 24,594,589.07 | 25,172,589.07 | Redan: \$21,852,541. |
| Overrun against Redan's estimate | 1,883,048.07 | 2,742,048.07 | 3,320,048.07 |   |
| Result |   |   |   |   |
| Profit or (loss) at completion, before late damages | 17160.9 | -2,686,839.07 | -3,264,839.07 | Redan shows a profit of \$1,900,209. |
| Profit already booked by Redan | 1793925 | 1793925 | 1793925 | February contract schedule. |
| Reduction in net worth | 1,776,764.07 | 4,480,764.07 | 5,058,764.07 | Reverse the booked profit and provide for the loss in full, as Redan's own Note 2 requires. |
| Late damages: days from March 27 to July 31 | 126 | 126 | 126 | Note 8: \$5,000 a calendar day. The change order log shows no extension of time. |
| Late damages, if charged in full | 630000 | 630000 | 630000 | Left out of the base, because the general contractor changed the sequence and may grant time. In the severe case. |
| Cross-checks |   |   |   |   |
| Cost booked January and February, per month |   | 810564 |   | Five months at this rate is about \$4.1 million. Redan's budget has \$1.2 million left. |
| Our materials: Redan budget |   | 3584000 |   | Job cost code 15-310. |
| Our materials: booked plus missing plus on order |   | 4,692,824.07 |   |   |
| Our materials: over budget |   | 1,108,824.07 |   |   |
| Balancing work done |   | 0.2106 |   | A job that is 94% complete would be further on with test and balance. |

**Sheet: Margin\_fade**

| Do Redan's job profits hold? Estimates against results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every job open at the end of 2023 or 2024 that has since finished, compared with its final result. |   |   |   |   |   |   |   |
| Job | Project | Contract price then | Estimated margin | Final margin | Change, points | Profit then estimated | Final profit |
| 22-071 | Tucker Municipal Annex (Dec 2023) | 5867821 | 0.1063 | 0.1027 | -0.3601 | 623863 | 602733 |
| 22-087 | Habersham Place Office Tower (Dec 2023) | 9118344 | 0.1373 | 0.104 | -3.3294 | 1252118 | 967587 |
| 22-095 | Peachtree Corners Laboratory (Dec 2023) | 15196678 | 0.1345 | 0.1008 | -3.3717 | 2043657 | 1568060 |
| 22-104 | Lakeshore Middle School (Dec 2023) | 6479522 | 0.1219 | 0.0877 | -3.4191 | 789554 | 570619 |
| 23-009 | Pooler Distribution Campus (Dec 2023) | 10403650 | 0.139 | 0.1026 | -3.632 | 1445605 | 1075909 |
| 23-036 | Union City Fulfillment Center (Dec 2023) | 4256612 | 0.1311 | 0.1419 | 1.0784 | 557911 | 603816 |
| 23-015 | Canton Cold Storage (Dec 2023) | 11752689 | 0.1433 | 0.0968 | -4.6459 | 1683843 | 1162470 |
| 23-022 | Northridge Surgery Center (Dec 2023) | 7336056 | 0.1454 | 0.1 | -4.5413 | 1066618 | 764233 |
| 23-044 | Newnan Medical Plaza (Dec 2023) | 6902532 | 0.1383 | 0.0941 | -4.4152 | 954279 | 667259 |
| 23-015 | Canton Cold Storage (Dec 2024) | 11982689 | 0.1164 | 0.0968 | -1.9603 | 1394995 | 1162470 |
| 23-022 | Northridge Surgery Center (Dec 2024) | 7611056 | 0.132 | 0.1 | -3.197 | 1004287 | 764233 |
| 23-044 | Newnan Medical Plaza (Dec 2024) | 7052532 | 0.1225 | 0.0941 | -2.8437 | 864185 | 667259 |
| 24-018 | Riverbend Life Sciences (Dec 2024) | 13898339 | 0.1399 | 0.1015 | -3.839 | 1944567 | 1433797 |
| 24-033 | Midtown Residences Phase II (Dec 2024) | 8651630 | 0.1351 | 0.1044 | -3.0717 | 1168707 | 907901 |
| 24-051 | Airport South Logistics Center (Dec 2024) | 6118038 | 0.138 | 0.0996 | -3.8372 | 844363 | 609600 |
| Total and weighted average |   | 132628188 | 0.133 | 0.1016 | -3.1434 | 17638552 | 13527946 |
| Comparisons where the margin fell |   | 14 | of 15 |   |   |   |   |
| Completed jobs, 2024 and 2025 |   |   |   |   |   |   |   |
| Job | Project | Final price | Final cost | Final profit | Final margin | Year |   |
| 22-071 | Tucker Municipal Annex | 5867821 | 5265088 | 602733 | 0.1027 | 2024 |   |
| 22-087 | Habersham Place Office Tower | 9301522 | 8333935 | 967587 | 0.104 | 2024 |   |
| 22-095 | Peachtree Corners Laboratory | 15561851 | 13993791 | 1568060 | 0.1008 | 2024 |   |
| 22-104 | Lakeshore Middle School | 6509275 | 5938656 | 570619 | 0.0877 | 2024 |   |
| 23-009 | Pooler Distribution Campus | 10483247 | 9407338 | 1075909 | 0.1026 | 2024 |   |
| 23-036 | Union City Fulfillment Center | 4256612 | 3652796 | 603816 | 0.1419 | 2024 |   |
| 23-015 | Canton Cold Storage | 12007193 | 10844723 | 1162470 | 0.0968 | 2025 |   |
| 23-022 | Northridge Surgery Center | 7643768 | 6879535 | 764233 | 0.1 | 2025 |   |
| 23-044 | Newnan Medical Plaza | 7091091 | 6423832 | 667259 | 0.0941 | 2025 |   |
| 24-018 | Riverbend Life Sciences | 14122826 | 12689029 | 1433797 | 0.1015 | 2025 |   |
| 24-033 | Midtown Residences Phase II | 8699026 | 7791125 | 907901 | 0.1044 | 2025 |   |
| 24-051 | Airport South Logistics Center | 6118038 | 5508438 | 609600 | 0.0996 | 2025 |   |
| All twelve |   | 107662270 | 96728286 | 10933984 | 0.1016 |   |   |
| Open jobs at February 28, 2026: booked profit above the twelve-job average |   |   |   |   |   |   |   |
| Job | Project | Contract price | Redan margin | Margin used | Include? (Y/N) | Revenue earned | Profit overstated |
| 24-098 | Northlake Commons Repositioning | 5412133 | 0.1105 | 0.1016 | N | 5412133 | 0 |
| 24-112 | Etowah Regional Patient Tower | 23752750 | 0.08 | 0.08 | N | 22424190 | 0 |
| 24-120 | Decatur Square Office Conversion | 3217980 | 0.1066 | 0.1016 | Y | 3010977 | 15169.9 |
| 25-019 | Gwinnett Logistics Park Bldg 4 | 6452048 | 0.1336 | 0.1016 | Y | 6322091 | 202784 |
| 25-028 | Alpharetta Medical Office II | 8236069 | 0.1346 | 0.1016 | Y | 7417192 | 245378 |
| 25-031 | Sweetwater Creek Plant 3 Expansion | 14603594 | 0.1249 | 0.1016 | Y | 9167583 | 214025 |
| 25-047 | VA Medical Center Chiller Plant | 7849929 | 0.127 | 0.1016 | Y | 4307216 | 109466 |
| 25-058 | Smyrna Gateway Hotel | 7100035 | 0.1389 | 0.1016 | Y | 3124126 | 116627 |
| 25-066 | Edgewood Yards Mixed-Use | 9936817 | 0.1338 | 0.1016 | Y | 5353195 | 172405 |
| 25-072 | Allatoona Schools HVAC Renewal | 11299276 | 0.1301 | 0.1016 | Y | 3401808 | 97127.6 |
| 25-080 | Macon Food Processing Plant | 9598068 | 0.1436 | 0.1016 | Y | 2266687 | 95292.7 |
| 26-003 | Fairburn Compute Campus DC-2 | 24496893 | 0.1449 | 0.1016 | Y | 482362 | 20915 |
| 26-006 | Federal Records Annex East Point | 6902260 | 0.1414 | 0.1016 | Y | 65874 | 2625.35 |
| Total |   | 138857852 |   |   |   | 72755434 | 1,291,815.05 |
| Etowah is left out because it is treated on its own sheet, and Northlake because it is complete. |   |   |   |   |   |   |   |

**Sheet: Bank**

| First Altamaha Bank: what the line will really lend, and the covenants |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Borrowing base rebuilt from the loan agreement and Redan's February 28 receivables aging. We have not seen Redan's own certificate. |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Project | Account debtor | 0-30 | 31-60 | 61-90 | Over 90 | Total billed | Bonded for Redan? (e) | Debtor share over 90 | Debtor out? (f) | Eligible February 28 | Eligible if 61-90 goes unpaid to March 31 |
| 22-095 | Peachtree Corners Laboratory | Halvorsen Builders, Inc. | 0 | 0 | 0 | 684210 | 684210 | N | 0.3108 | Y | 0 | 0 |
| 23-044 | Newnan Medical Plaza | Keel &amp; Rowan Construction | 0 | 0 | 61340 | 83900 | 145240 | N | 0.5777 | Y | 0 | 0 |
| 24-018 | Riverbend Life Sciences | Brightwell-Kane Construction Group | 0 | 118450 | 191700 | 0 | 310150 | N | 0.1273 | N | 310150 | 0 |
| 24-098 | Northlake Commons Repositioning | Halvorsen Builders, Inc. | 119930 | 168400 | 44210 | 0 | 332540 | N | 0.3108 | Y | 0 | 0 |
| 24-112 | Etowah Regional Patient Tower | Brightwell-Kane Construction Group | 612300 | 704850 | 598120 | 324700 | 2239970 | N | 0.1273 | N | 1915270 | 0 |
| 24-120 | Decatur Square Office Conversion | Osgood Interiors &amp; Construction | 141200 | 98350 | 0 | 0 | 239550 | N | 0 | N | 239550 | 239550 |
| 25-019 | Gwinnett Logistics Park Bldg 4 | Marrow Creek Contractors, LLC | 342110 | 203900 | 0 | 0 | 546010 | N | 0 | N | 546010 | 546010 |
| 25-028 | Alpharetta Medical Office II | Halvorsen Builders, Inc. | 698700 | 486150 | 0 | 0 | 1184850 | N | 0.3108 | Y | 0 | 0 |
| 25-031 | Sweetwater Creek Plant 3 Expansion | Tri-Basin Constructors, Inc. | 1291300 | 842600 | 0 | 0 | 2133900 | N | 0 | N | 2133900 | 2133900 |
| 25-047 | VA Medical Center Chiller Plant | Sandhill Federal Contracting Co. | 612480 | 331900 | 0 | 0 | 944380 | Y | 0 | N | 0 | 0 |
| 25-058 | Smyrna Gateway Hotel | Marrow Creek Contractors, LLC | 412900 | 196650 | 0 | 0 | 609550 | N | 0 | N | 609550 | 609550 |
| 25-066 | Edgewood Yards Mixed-Use | Edgewood Yards Partners, LP (owner) | 812700 | 286900 | 0 | 0 | 1099600 | N | 0 | N | 1099600 | 1099600 |
| 25-072 | Allatoona Schools HVAC Renewal | Allatoona County School District (owner) | 1296400 | 537810 | 0 | 0 | 1834210 | Y | 0 | N | 0 | 0 |
| 25-080 | Macon Food Processing Plant | Coldbrook Design-Build, LLC | 597400 | 254300 | 0 | 0 | 851700 | N | 0 | N | 851700 | 851700 |
| 26-003 | Fairburn Compute Campus DC-2 | Corvane Construction Company | 882000 | 0 | 0 | 0 | 882000 | N | 0 | N | 882000 | 882000 |
| SVC | Service and small works | Service accounts (41 customers) | 604120 | 231870 | 88940 | 61250 | 986180 | N | 0.0621 | N | 924930 | 835990 |
| Total |   |   | 8423540 | 4462130 | 984310 | 1154060 | 15024040 |   |   |   | 9512660 | 7198300 |
| Borrowing base at 75% |   |   |   |   |   |   |   |   |   |   | 7134495 | 5398725 |
| Commitment |   |   |   |   |   |   |   |   |   |   | 9000000 | 9000000 |
| Most Redan may borrow (lesser) |   |   |   |   |   |   |   |   |   |   | 7134495 | 5398725 |
| Drawn at February 28 |   |   |   |   |   |   |   |   |   |   | 7150000 | 7150000 |
| Available, or (overdrawn) |   |   |   |   |   |   |   |   |   |   | -15505 | -1751275 |
| Redan's statement of unused line |   |   |   |   |   |   |   |   |   |   | 1850000 | 1850000 |
| Redan's \$1,850,000 is the \$9,000,000 commitment less \$7,150,000 drawn. It ignores the formula. Halvorsen is out because its disputed bill is 31% of what it owes. The right-hand column is an illustration: no new billing, no collections. It shows Brightwell-Kane dropping out as well. Any excess must … |   |   |   |   |   |   |   |   |   |   |   |   |
| Covenants, tested next on March 31 |   |   |   |   |   |   |   |   |   |   |   |   |
| Covenant |   |   | Dec 31, 2025 | Feb 28, 2026, Redan's books | Feb 28, 2026, base adjustment for Etowah only | Required |   |   |   |   |   |   |
| Tangible net worth |   |   | 8422171 | 8318663 | 3,837,898.93 | 8000000 |   |   |   |   |   |   |
| Total liabilities |   |   | 24265724 | 24875065 | 25,187,279.07 |   |   |   |   |   |   |   |
| Liabilities to tangible net worth |   |   | 2.8812 | 2.9903 | 6.5628 | 3.25 |   |   |   |   |   |   |
| Passes both? |   |   | Yes | Yes | No |   |   |   |   |   |   |   |
| Also: section 7.5 forbids liens other than the bank's and purchase money liens. Cumberland filed on all contract rights, accounts, equipment and materials, bonded and unbonded, on February 11, 2026. On its face that is an Event of Default today (9.1(b)), unless the bank has consented. Redan's … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Financials**

| Redan financial statements, spread |   |   |   |   |
|---|---|---|---|---|
| 2024 and 2025 reviewed by Pruitt Lassiter &amp; Co. (review, not audit). February 2026 internal and unaudited. Dollars. |   |   |   |   |
|   | Dec 31, 2024 | Dec 31, 2025 | Feb 28, 2026 | Comment |
| Income (2026 is two months) |   |   |   |   |
| Contract revenue | 58830997 | 79134693 | 10661362 |   |
| Service revenue | 7041300 | 9418650 | 1362480 |   |
| Total revenue | 65872297 | 88553343 | 12023842 | Up 34% in 2025, as Redan says. |
| Gross profit | 7573370 | 9359201 | 1390552 |   |
| General and administrative | -5712640 | -6874310 | -1181270 |   |
| Interest | -238640 | -431770 | -83910 | Up 81% in 2025. |
| Other income | 41200 | 58340 | 6120 |   |
| Net income | 1663290 | 2111461 | 131492 |   |
| Distributions to members | -700000 | -1250000 | -150000 |   |
| Balance sheet |   |   |   |   |
| Cash | 2938210 | 3184630 | 1762940 | Down \$1.4 million in two months. |
| Contracts receivable | 11643650 | 14326480 | 15024040 |   |
| Retainage | 5205894 | 6629417 | 7370358 |   |
| Costs and earnings in excess of billings | 511187 | 3208218 | 3800990 | \$3.63 million of February is Etowah. |
| Inventory and prepaid | 906650 | 1043550 | 1001300 |   |
| Due from affiliate | 1082000 | 1548000 | 1633000 |   |
| Total current assets | 22287591 | 29940295 | 30592628 |   |
| Fixed assets, deposits, goodwill | 4065500 | 4535600 | 4474100 |   |
| Total assets | 26353091 | 34475895 | 35066728 |   |
| Line of credit | 3250000 | 5950000 | 7150000 | More than doubled in fourteen months. |
| Accounts payable | 7978167 | 10301456 | 9290750 | February omits \$312,214 owed to us. |
| Other current liabilities | 2394000 | 3038200 | 2811000 |   |
| Billings in excess of costs and earnings | 1528814 | 3034268 | 3793915 | Cash taken in ahead of work still to be done. |
| Total current liabilities | 15150981 | 22323924 | 23045665 |   |
| Long-term debt | 1853400 | 1941800 | 1829400 |   |
| Members' equity | 9348710 | 10210171 | 10191663 |   |
| Total liabilities | 17004381 | 24265724 | 24875065 |   |
| Balance check (should be nil) | 0 | 0 | 0 |   |
| Measures |   |   |   |   |
| Gross margin | 0.115 | 0.1057 | 0.1156 |   |
| Net margin | 0.0253 | 0.0238 | 0.0109 |   |
| Current ratio | 1.471 | 1.3412 | 1.3275 |   |
| Current ratio, base adjustments |   |   | 0.9764 | Affiliate, Etowah, disputed bill and early profit removed. |
| Liabilities to tangible net worth | 2.1185 | 2.8812 | 2.9903 |   |
| Liabilities to adjusted tangible net worth |   |   | 13.5279 |   |
| Where the cash came from and went |   |   |   |   |
| Cash from operations | 1215830 | 527620 |   | 2025 profit of \$2.1 million produced \$0.5 million of cash. |
| Equipment | -1181000 | -1429900 |   |   |
| Advances to affiliate | -464000 | -466000 |   |   |
| Distributions | -700000 | -1250000 |   |   |
| Borrowed on line and notes | 1455900 | 2864700 |   | Borrowing paid for the advances and distributions. |
| Change in cash | 326730 | 246420 |   |   |
| Payables at February 28, 2026 |   |   |   |   |
| 61 to 90 days from invoice |   |   | 2072012 |   |
| Over 90 days |   |   | 1507809 |   |
| Over 60 days, share of payables |   |   | 0.3853 |   |

**Sheet: Payment\_record**

| How Redan pays us, and what it has not recorded |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From our ledger. Days late are dollar weighted on invoices paid in the month. |   |   |   |   |   |   |   |
| Month | Invoiced | Paid to us | Days late on payments | Meridian: days late, all suppliers | Owed at month end | Past due at month end | Share past due |
| 2025-02-28 | 874418 | 440959 | 4.8633 |   | 1,141,724.31 | 184126 | 0.1613 |
| 2025-03-31 | 850006 | 832514 | 8.8405 | 9 | 1,159,216.72 | 309211 | 0.2667 |
| 2025-04-30 | 820583 | 744873 | 6.4653 | 9 | 1,234,927.31 | 367285 | 0.2974 |
| 2025-05-31 | 655817 | 931539 | 13.5203 | 11 | 959206 | 303388 | 0.3163 |
| 2025-06-30 | 743065 | 601847 | 15.2602 | 12 | 1,100,423.68 | 357359 | 0.3247 |
| 2025-07-31 | 971834 | 826851 | 15.3597 | 12 | 1,245,406.34 | 273572 | 0.2197 |
| 2025-08-31 | 997905 | 660131 | 17.4591 | 15 | 1,583,179.60 | 585275 | 0.3697 |
| 2025-09-30 | 1,004,628.39 | 831816 | 20.5984 | 17 | 1,755,991.69 | 751363 | 0.4279 |
| 2025-10-31 | 726537 | 1,025,888.32 | 22.1106 | 19 | 1,456,640.44 | 730103 | 0.5012 |
| 2025-11-30 | 944876 | 890692 | 23.808 | 22 | 1,510,824.10 | 553948 | 0.3667 |
| 2025-12-31 | 741735 | 696582 | 24.4531 | 26 | 1,555,976.36 | 814242 | 0.5233 |
| 2026-01-31 | 737994 | 774529 | 24.6661 | 31 | 1,519,441.26 | 781447 | 0.5143 |
| 2026-02-28 | 1,189,838.28 | 450751 | 23.1486 | 36 | 2,258,528.44 | 1,060,328.74 | 0.4695 |
| 2026-03-13 | 196460 | 129952 | 20.578 |   | 2,325,035.79 | 1,482,069.97 | 0.6374 |
| Days late have levelled off near 24 only because the late jobs have stopped paying: nothing on Etowah since January 15 (oldest unpaid invoice November 17) or Northlake since January 8. Money received fell from \$1.03 million in October to \$0.45 million in February. |   |   |   |   |   |   |   |
| Our Etowah invoices against Redan's payables, February 28, 2026 |   |   |   |   |   |   |   |
| Age from invoice date | From day | To day | Our ledger | Redan's payables | Difference |   |   |
| 0-30 | 0 | 30 | 1,198,199.70 | 939722 | 258478 |   |   |
| 31-60 | 31 | 60 | 593653 | 539917 | 53736.4 |   |   |
| 61-90 | 61 | 90 | 216336 | 216336 | 0.23 |   |   |
| Over 90 | 91 | 999 | 250339 | 250339 | 0.13 |   |   |
| Total |   |   | 2,258,528.44 | 1946314 | 312214 |   |   |
| Meridian reports \$2,258,500 owed to us at February, which agrees with our ledger. |   |   |   |   |   |   |   |
| The five missing invoices | Invoice | Date |   |   | Amount |   |   |
| Etowah | 4505078 | 2026-01-27 |   |   | 53736.8 |   |   |
| Etowah | 4506131 | 2026-02-05 |   |   | 94039.4 |   |   |
| Etowah | 4506611 | 2026-02-12 |   |   | 38856.7 |   |   |
| Etowah | 4507156 | 2026-02-18 |   |   | 23036.8 |   |   |
| Etowah | 4507740 | 2026-02-24 |   |   | 102544 |   |   |
| Total |   |   |   |   | 312214 |   |   |
| Difference from the gap above |   |   |   |   | 0.37 |   |   |

… (5 more sheets in the original file: Guarantor, Open\_invoices, Orders, Ledger, Checks)

## Redan\_credit\_memo.docx

[Open the file](output/Redan_credit_memo.docx) · Word document, 43 KB

**Harbin Ansley Supply Company**

**Memorandum**

**To** Margaret Ellis, Director of Credit

**From** Credit, Atlanta

**Date** March 16, 2026

**Subject** Redan Mechanical Contractors, LLC, account 118-40627: request for a \$6,000,000 limit and net 60

#### What must be decided or done first

I recommend that we decline both the \$6,000,000 limit and net 60, move Redan from grade 3 to grade 6, and supply it only on protected terms at net 30. The first two items below should not wait for Wednesday's meeting.

| **By**                                     | **Action**                                                                                                                                                                                                                                                                                | **Who**                |
|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| **Thu, March 19** Instruct counsel at once | **File an affidavit of nonpayment in Bartow County for \$318,450 on the Etowah job.** We signed a lien waiver for that sum on December 19 and have not been paid. After 90 days, on Thursday, the law treats it as paid unless we file.                                                   | Ms. Ellis, counsel     |
| **At once**                                | **Put the whole account on credit hold.** Stock worth \$670,090 due to ship by March 31 is not on hold. Nor are \$910,000 of factory releases: the VA pumps (March 20) and the Allatoona rooftop units (March 27).                                                                        | Ms. Ellis, Chidi Adams |
| **Wed, March 18**                          | **Decide** the request, the grade and the job terms in section 3.                                                                                                                                                                                                                         | Ms. Ellis              |
| **Wed, March 18**                          | **Approve an exception to CR-200, section 4.** Even after the March 19 and March 26 steps, \$652,588 of what Redan already owes is unprotected, against a ceiling of about \$186,000. I expect it to be under the ceiling by May 31. If the affidavit is missed, the figure is \$971,038. | Mr. Richards           |
| **Thu, March 26**                          | **Send the Notice to Contractor on Fairburn** to Corvane and the owner. Without it we have no lien on anything we deliver there. Send it this week, and ship nothing more until it has gone.                                                                                              | Yuki James             |
| **Fri, April 10**                          | **Release the Fairburn chillers only if the conditions in section 3 are met.** The date can be kept, but it depends on Corvane's commitment, not on Redan's credit.                                                                                                                       | Ms. Ellis              |

#### 1. How sound is Redan? Grade 6, high risk

Redan is still trading and has paid us something every week this year, so I stop short of grade 7. But if matters take their likely course, I do not expect it to pay us in full from its own resources. There are four reasons.

- **The Etowah tower will probably lose about \$2.7 million, not earn \$1.9 million.** Redan counts \$2.35 million of unsigned change orders at full value. Brightwell-Kane has put \$505,000 on one, returned another and not answered the third. Redan has budgeted \$0.5 million more for field labor. It is spending \$0.43 million a month, with five months to go. It has \$0.18 million left for our materials, and we have \$0.98 million on order. Five of our invoices (\$312,214) are missing from its books. If Redan won every claim and cut labor by 40%, the job would only break even. Late damages could add \$630,000.

- **Its net worth is thin.** The table below takes reported equity down to about \$1.9 million. My range runs from \$0.7 million (severe) to \$6.2 million (kind to Redan).

- **Its bank line is full and at risk.** Ms. Ward writes of \$1,850,000 unused. Under the loan formula, the February 28 receivables support \$7,134,495, and Redan had drawn \$7,150,000. If its older bills go unpaid through March, that support falls to about \$5.4 million before new billing. Booking the Etowah loss would leave net worth near \$3.8 million by the bank's measure, against a minimum of \$8.0 million, next tested on March 31. On February 11 Redan's surety, Cumberland, filed a security interest over all its receivables and contract rights. The loan agreement forbids that, unless the bank has consented. Her letter mentions neither point. The line matures on June 30.

- **It is paying later, and paying less.** Payments to us ran 5 days late in February 2025 and run about 24 late now. All its suppliers together report 36. One has moved it to cash, and another has filed a lien on Etowah. Of the \$2,325,036 it owes us, \$1,604,532 is past due. Receipts fell from \$1.03 million in October to \$0.45 million in February. We have had nothing on Etowah since January 15.

| **Net worth at February 28, 2026**                  | **Amount**      | **Why**                                                                           |
|-----------------------------------------------------|-----------------|-----------------------------------------------------------------------------------|
| Members' equity, as Redan reports it                | \$10,191,663    | Unaudited                                                                         |
| Goodwill, and loans to the owners' property company | (1,873,000)     | No repayment date. The bank excludes both too                                     |
| Etowah                                              | (4,480,764)     | Reverses \$1.79 million of booked profit and provides for the \$2.69 million loss |
| Disputed final bill, Peachtree Corners              | (684,210)       | In dispute since January 2025, with no allowance                                  |
| Profit booked too early on other open jobs          | (1,291,815)     | Margins fell on 14 of 15 past estimates, by about 3 points                        |
| **Adjusted tangible net worth**                     | **\$1,861,874** | **Ceiling on unprotected exposure at 10%: \$186,187**                             |

Mr. Walsh is right that Redan has been a customer for ten years, and it paid every invoice we dated before mid-November. The concern is the next six months. Nor was 2025 its best year: with the Etowah loss provided for, the \$2.1 million profit becomes a loss of about \$2.2 million. Mr. Mitchell's guaranty adds little. Of the \$17.6 million he states, I count about \$1.0 million within reach, \$453,200 of it liquid, and he also guarantees the bank line. The guaranty we hold names the former corporation, not the LLC.

#### 2. What we would have outstanding

Today Redan owes us \$2,325,036. Of that, \$1,576,107 is protected by a lien or bond right and \$748,928 is not. If we agree to the request, and Redan goes on paying 24 days late, month ends look like this:

| **\$ thousands**                                  | **Mar 31** | **Apr 30** | **May 31** | **Jun 30** | **Jul 31** | **Aug 31** | **Sep 30** |
|---------------------------------------------------|------------|------------|------------|------------|------------|------------|------------|
| **As requested: total**                           | **3,390**  | **5,577**  | **6,743**  | **7,189**  | **6,152**  | **5,149**  | **4,124**  |
| of which not protected                            | 1,956      | 4,591      | 5,515      | 4,988      | 4,577      | 4,473      | 4,078      |
| total if Etowah and Northlake arrears stay unpaid | 3,537      | 6,468      | 7,634      | 8,079      | 6,152      | 5,149      | 4,124      |
| **As I recommend: total**                         | **2,845**  | **4,256**  | **4,300**  | **3,695**  | **2,910**  | **2,157**  | **174**    |
| of which not protected                            | 576        | 9          | 0          | 0          | 0          | 0          | 0          |

**The request would take us to \$7.2 million on June 30, the day the bank line matures,** and to \$8.1 million if the arrears on two jobs stay unpaid. Both are above the \$6,000,000 asked for. Redan worked from shipping dates, but we are committed from the day a factory order is released. At the end of May \$5.5 million of the \$6.7 million would be unprotected (\$4.9 million once the Fairburn notice is sent). A lien covers only goods delivered, so it does nothing for the \$2.9 million of Fairburn equipment while it is being built.

My recommended figures assume every condition is met on time. If one is not, that order does not ship and the figure is lower. If Northlake stays unpaid, \$148,225 remains unprotected, which is still under the ceiling.

#### 3. What I would have us do

- **Amount.** A total cap of \$4,500,000, within your authority. The open account stays at \$2,500,000 and drops to \$2,000,000 on May 1. Factory orders get separate limits: Fairburn \$2,000,000, Allatoona \$550,000 and the VA pumps \$90,000. Each opens only when its conditions are met, and closes when we are paid. They will not all be full at once. The highest month end I expect is \$4.3 million, in May.

- **Terms.** Net 30 on every job. CR-200 allows longer terms only at grade 4 or better. If another distributor will carry Fairburn on open net 60, we should let it.

- **Before any factory release.** Either the paying party buys the goods from us on its own purchase order, or we hold both its signed joint check agreement and a 30% deposit. The agreement must commit it to pay for our goods from the day of release, cancellation charges included. Without those words, up to \$2.6 million would be unprotected.

- **Before the chillers.** The \$466,675 more than 90 days old (Etowah and Northlake) must also be paid. With the \$565,200 chiller deposit, that is over \$1.0 million by April 10. Redan held \$1.8 million of cash in February and has no room on its line. **I would therefore ask Corvane first to buy the Fairburn equipment direct,** once we have checked its credit.

- **From Redan now.** New guaranties from Mr. Mitchell and Mr. Thomas and a new credit application, all naming the LLC; its bank certificates for January and February; the reason for Cumberland's filing; and monthly contract schedules. I would review the account monthly.

**Job by job,** with the largest decisions first:

| **Job**              | **Owed now** | **On order** | **Protected today?**                                              | **How to handle it**                                                                                                                                       |
|----------------------|--------------|--------------|-------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Etowah**           | 742,186      | 978,310      | Yes, by lien. \$318,450 of it lapses on March 19                  | File the affidavit. Ship nothing new until Brightwell-Kane signs a joint check agreement and the \$318,450 is paid. It has done this for another supplier. |
| **Fairburn**         | 96,340       | 4,296,100    | Not yet. Notice is due March 26                                   | Send the notice, then ship stock at net 30. Factory orders only on the terms above.                                                                        |
| **Federal Annex**    | 0            | 1,244,000    | No. We are too far down the chain for the prime contractor's bond | Nothing on Redan's account. Sell direct to Lanier, which would bring us under the bond, or for cash in advance.                                            |
| **Sweetwater**       | 386,411      | 123,850      | In doubt. Our bond notice went 22 days late                       | Hold stock until Tri-Basin signs a joint check agreement covering the old balance too. Counsel to advise on the bond.                                      |
| **Northlake**        | 148,225      | 0            | No. Our lien right ran out on March 2                             | Ask Halvorsen to pay us by joint check from its final payment.                                                                                             |
| **Allatoona**        | 264,906      | 944,400      | Yes, by Cumberland's bond                                         | Stock at net 30. Rooftop units on the factory terms above. Cumberland's written cover could replace the District's agreement.                              |
| **VA chiller plant** | 294,870      | 411,800      | Yes, by Sandhill's bond                                           | Stock at net 30. Pumps on the factory terms above. Give bond notice by May 18 if unpaid.                                                                   |
| **Edgewood**         | 210,365      | 330,150      | Yes, by lien. No notice was needed                                | Ship at net 30. Second affidavit by May 21 if \$85,148 is still unpaid.                                                                                    |
| **Decatur Square**   | 63,780       | 21,850       | Yes, by lien. No notice was needed                                | Ship at net 30, after one more search of the index.                                                                                                        |
| **Shop stock**       | 117,952      | 240,300      | No                                                                | Cash on delivery. Collect the balance as it falls due.                                                                                                     |

**What would change the grade.** To 7, and cash only: the bank calls or does not renew the line, Cumberland demands collateral, or two weeks pass without a payment. To 5: the line is renewed, the Etowah claims are settled in writing and our arrears are cleared.

**What I am less sure of.** The lien and bond points rest on my knowledge of the Georgia and federal statutes. Counsel should confirm them this week, the March 19 filing first. Redan's February figures are unaudited. The Etowah loss assumes labor holds at February's level to July 31, Redan's own completion date. The workbook lets you change each of these.
