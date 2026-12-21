# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STR\_26.4\_test\_schedule.xlsx

[Open the file](output/STR_26.4_test_schedule.xlsx) · Excel workbook, 21 KB

**Sheet: Overview**

| Store Systems Release 26.4: test schedule |   |   |
|---|---|---|
| Prepared by Jessica Payne, QA. For release planning, August 2026. Follows release calendar rev 3, PTO as of 8/11/2026 and lab reservations as of 8/12/2026. |   |   |
| Milestone | Date | Note |
| Build A in QA | 2026-08-24 |   |
| Build B in QA | 2026-08-31 |   |
| Build C in QA | 2026-09-08 | Last feature build. Monday 9/7 is a holiday |
| Feature testing complete | 2026-09-18 | First pass and retest closed on every story. Last test is Wed 9/16, then two open days |
| RC build in QA | 2026-09-21 |   |
| Processor certification, EMV kernel (STR-4398) | 2026-09-22 | Through Thu 9/24. Cannot be rebooked before November |
| User acceptance test | 2026-09-23 | Mornings through Fri 9/25 |
| Regression complete | 2026-09-25 | All suites finish on the RC before RC2 lands |
| RC2 in QA | 2026-09-28 |   |
| RC2 testing complete | 2026-09-29 | Payments runs on Tue 9/29, all other areas on Mon 9/28 |
| QA sign-off | 2026-09-30 | Packet to change board by 5 PM. Certification letter due from the processor the same day |
| Change board | 2026-10-01 |   |
| Pilot stores | 2026-10-06 |   |
| If-room items, in Julie's order |   |   |
| Item | In or out | Reason |
| STR-4490 Refund unused prepay to original card at the pump | Out, moved to 26.5 | There is no fuel bench for the retest. From Build C, first pass ends Wed 9/9 at the earliest and fixes are back Mon 9/14, but Forecourt Engineering has the bench 9/14 through 9/18.<br>It would have needed one full bench day from Forecourt on Wed 9/16 or Thu 9/17 (Omar is out 9/14 and 9/15). More … |
| STR-4502 Suspend a sale on one register, resume on another | In | Fits from Build C. 13 hours, 5 blocks. Omar and the store lab are open 9/10 and 9/11, retest Wed 9/16. |
| STR-4495 Push notification preferences screen | In | Fits from Build C. 9 hours, 4 blocks. Crystal and QA2 are open from 9/8, retest Mon 9/14. |
| Where there is no slack |   |   |
| Payments: Christopher is the only certified tester and the only one qualified in Payments. Certification takes 9/22 to 9/24, so regression ends Fri 9/25 PM and RC2 ends Tue 9/29 PM. If he loses any of those days, the date moves. |   |   |
| Fuel: the bench is booked by Forecourt from 9/11 through 9/21, so the open days 9/17 and 9/18 do not help Fuel. STR-4466 retests Tue 9/8. If it fails, only 9/9 and 9/10 are left on the bench, which is less than the two-day fix turnaround. STR-4502 would give way to make time for Omar. |   |   |
| Lab closure Wed 9/2: the booking covers STORE-LAB only, so PINPAD and FUEL-BENCH are planned as open. To confirm with Facilities. If they close too, the committed stories still finish by Thu 9/17. |   |   |
| Planning basis |   |   |
| Half-day blocks, 3 productive hours each. First pass, retest and each regression line rounded up separately. |   |   |
| Cases per hour, 26.3 actuals: POS 4.2, Payments 2.5, Fuel 2.1, Loyalty/Mobile 5.3, Back Office 4.4. |   |   |
| Retest as a share of first pass, 26.3 actuals: POS 24%, Payments 31%, Fuel 35%, Loyalty/Mobile 19%, Back Office 21%. |   |   |
| Retest starts after two full working days for fixes. First pass ends Tuesday, retest starts Friday. Same tester for both. |   |   |
| Regression and RC2 hours are the 26.3 actuals. No feature work on Fri 9/18, the last working day before the RC. |   |   |
| STR-4478 (remove handheld import job) is committed but has no QA work. Infrastructure verifies it, so it is not on the Schedule tab. |   |   |

**Sheet: Schedule**

| Key | Item | Area | Phase | Build | Cases | Est. hours | Blocks | Tester | Environment | Start | End | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STR-4398 | EMV kernel upgrade on inside PIN pads | Payments | First pass | A | 70 | 28 | 10 | Christopher Anderson | PINPAD | 2026-08-24 | 2026-08-28 |   |
| STR-4412 | Scan driver license barcode for age-restricted sales | POS | First pass | A | 80 | 19 | 7 | Jessica Payne | STORE-LAB | 2026-08-24 | 2026-09-01 | Mornings only. |
| STR-4420 | Pump controller firmware 7.2 interface | Fuel | First pass | A | 40 | 19 | 7 | Omar McCoy | FUEL-BENCH | 2026-08-24 | 2026-08-27 | Bench booked by Forecourt 8/26 PM. |
| STR-4429 | Offers wallet in mobile app | Loyalty/Mobile | First pass | A | 88 | 16.6 | 6 | Crystal Papadakis | QA2 | 2026-08-24 | 2026-08-31 |   |
| STR-4433 | Daily cash over/short report by shift | Back Office | First pass | A | 48 | 10.9 | 4 | Janice Burns | QA2 | 2026-08-24 | 2026-08-25 |   |
| STR-4437 | Split tender: gift card plus cash or card | POS | First pass | A | 58 | 13.8 | 5 | Janice Burns | STORE-LAB | 2026-08-26 | 2026-08-28 |   |
| STR-4433 | Daily cash over/short report by shift | Back Office | Retest | A |   | 2.3 | 1 | Janice Burns | QA2 | 2026-08-28 | 2026-08-28 |   |
| STR-4455 | Fleet card prompts (odometer, driver ID) at inside lanes | Payments | First pass | B | 42 | 16.8 | 6 | Christopher Anderson | PINPAD | 2026-08-31 | 2026-09-02 | Includes 9/2. See Overview, lab closure. |
| STR-4466 | Loyalty cents-off rollback at the pump | Fuel | First pass | B | 34 | 16.2 | 6 | Omar McCoy | FUEL-BENCH | 2026-08-31 | 2026-09-02 | Includes 9/2. See Overview, lab closure. |
| STR-4471 | Car wash subscription purchase and redemption in app | Loyalty/Mobile | First pass | B | 102 | 19.2 | 7 | Crystal Papadakis | QA2 | 2026-08-31 | 2026-09-03 |   |
| STR-4398 | EMV kernel upgrade on inside PIN pads | Payments | Retest | A |   | 8.7 | 3 | Christopher Anderson | PINPAD | 2026-09-03 | 2026-09-04 | Must close before the RC. Certified 9/22 to 9/24. |
| STR-4420 | Pump controller firmware 7.2 interface | Fuel | Retest | A |   | 6.7 | 3 | Omar McCoy | FUEL-BENCH | 2026-09-03 | 2026-09-04 |   |
| STR-4412 | Scan driver license barcode for age-restricted sales | POS | Retest | A |   | 4.6 | 2 | Jessica Payne | STORE-LAB | 2026-09-04 | 2026-09-11 | Mornings of 9/4 and 9/11. |
| STR-4429 | Offers wallet in mobile app | Loyalty/Mobile | Retest | A |   | 3.2 | 2 | Crystal Papadakis | QA2 | 2026-09-04 | 2026-09-04 |   |
| STR-4460 | Mix-and-match pricing, roller grill and fountain combos | POS | First pass | B | 70 | 16.7 | 6 | Christopher Anderson | STORE-LAB | 2026-09-04 | 2026-09-11 |   |
| STR-4481 | Spanish-language customer receipt | POS | First pass | B | 34 | 8.1 | 3 | Omar McCoy | STORE-LAB | 2026-09-04 | 2026-09-09 |   |
| STR-4455 | Fleet card prompts (odometer, driver ID) at inside lanes | Payments | Retest | B |   | 5.2 | 2 | Christopher Anderson | PINPAD | 2026-09-08 | 2026-09-08 |   |
| STR-4466 | Loyalty cents-off rollback at the pump | Fuel | Retest | B |   | 5.7 | 2 | Omar McCoy | FUEL-BENCH | 2026-09-08 | 2026-09-08 | No bench from 9/11 until Tue 9/22. |
| STR-4474 | DSD vendor invoice matching (EDI 810 to receiving) | Back Office | First pass | B | 60 | 13.6 | 5 | Janice Burns | QA2 | 2026-09-08 | 2026-09-10 |   |
| STR-4495 | Push notification preferences screen | Loyalty/Mobile | First pass | C | 40 | 7.5 | 3 | Crystal Papadakis | QA2 | 2026-09-08 | 2026-09-09 | If room, rank 3. |
| STR-4499 | Approved-hours export to payroll, new file layout | Back Office | First pass | C | 36 | 8.2 | 3 | Jessica Payne | QA2 | 2026-09-08 | 2026-09-10 |   |
| STR-4471 | Car wash subscription purchase and redemption in app | Loyalty/Mobile | Retest | B |   | 3.7 | 2 | Crystal Papadakis | QA2 | 2026-09-09 | 2026-09-10 |   |
| STR-4437 | Split tender: gift card plus cash or card | POS | Retest | A |   | 3.3 | 2 | Janice Burns | STORE-LAB | 2026-09-10 | 2026-09-11 | Fixes are ready 9/2. Janice is back 9/8. |
| STR-4502 | Suspend a sale on one register, resume on another | POS | First pass | C | 44 | 10.5 | 4 | Omar McCoy | STORE-LAB | 2026-09-10 | 2026-09-11 | If room, rank 2. |
| STR-4495 | Push notification preferences screen | Loyalty/Mobile | Retest | C |   | 1.4 | 1 | Crystal Papadakis | QA2 | 2026-09-14 | 2026-09-14 | If room, rank 3. |
| STR-4474 | DSD vendor invoice matching (EDI 810 to receiving) | Back Office | Retest | B |   | 2.9 | 1 | Janice Burns | QA2 | 2026-09-15 | 2026-09-15 |   |
| STR-4499 | Approved-hours export to payroll, new file layout | Back Office | Retest | C |   | 1.7 | 1 | Jessica Payne | QA2 | 2026-09-15 | 2026-09-15 |   |
| STR-4460 | Mix-and-match pricing, roller grill and fountain combos | POS | Retest | B |   | 4 | 2 | Christopher Anderson | STORE-LAB | 2026-09-16 | 2026-09-16 |   |
| STR-4481 | Spanish-language customer receipt | POS | Retest | B |   | 1.9 | 1 | Omar McCoy | STORE-LAB | 2026-09-16 | 2026-09-16 | Omar is out 9/14 and 9/15. |
| STR-4502 | Suspend a sale on one register, resume on another | POS | Retest | C |   | 2.5 | 1 | Omar McCoy | STORE-LAB | 2026-09-16 | 2026-09-16 | If room, rank 2. Omar is out 9/14 and 9/15. |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 20 | 7 | Janice Burns | STORE-LAB | 2026-09-21 | 2026-09-25 | One suite, 35 hours, split three ways. |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 9 | 3 | Omar McCoy | STORE-LAB | 2026-09-21 | 2026-09-24 | Mon 9/21 all day and Thu 9/24 PM. |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 6 | 2 | Jessica Payne | STORE-LAB | 2026-09-21 | 2026-09-22 |   |
| RG-PAY | Regression, Payments manual suite | Payments | Regression | RC |   | 11 | 4 | Christopher Anderson | PINPAD | 2026-09-21 | 2026-09-25 | Mon 9/21 and Fri 9/25, around certification. |
| RG-FUEL | Regression, Fuel manual suite | Fuel | Regression | RC |   | 17 | 6 | Omar McCoy | FUEL-BENCH | 2026-09-22 | 2026-09-25 | Bench booked by Forecourt 9/21 and 9/24 PM. |
| RG-LOY | Regression, Loyalty/Mobile manual suite | Loyalty/Mobile | Regression | RC |   | 11 | 4 | Crystal Papadakis | QA2 | 2026-09-21 | 2026-09-22 |   |
| RG-BO | Regression, Back Office manual suite | Back Office | Regression | RC |   | 10.5 | 4 | Crystal Papadakis | QA2 | 2026-09-23 | 2026-09-24 |   |
| RG-AUTO | Overnight automated suite, triage | All | Regression | RC |   | 5.5 | 2 | Janice Burns | All | 2026-09-22 | 2026-09-22 | Suite runs the night of Mon 9/21. |
| CERT | Processor certification, EMV kernel (STR-4398) | Payments | Certification | RC |   | 18 | 6 | Christopher Anderson | PINPAD | 2026-09-22 | 2026-09-24 | Host slot with Concho, all day for three days. |
| UAT | UAT floor support for Store Operations | POS | UAT | RC |   | 9 | 3 | Jessica Payne | STORE-LAB | 2026-09-23 | 2026-09-25 | Mornings. UAT on lanes 5-6, QA on lanes 1-4. |
| RC2-POS | RC2 fix verification and smoke, POS | POS | RC2 | RC2 |   | 5.5 | 2 | Janice Burns | STORE-LAB | 2026-09-28 | 2026-09-28 |   |
| RC2-PAY | RC2 fix verification and smoke, Payments | Payments | RC2 | RC2 |   | 5 | 2 | Christopher Anderson | PINPAD | 2026-09-29 | 2026-09-29 | Christopher is out Mon 9/28. |
| RC2-FUEL | RC2 fix verification and smoke, Fuel | Fuel | RC2 | RC2 |   | 5.5 | 2 | Omar McCoy | FUEL-BENCH | 2026-09-28 | 2026-09-28 | Bench booked by Forecourt 9/29 PM. |
| RC2-LOY | RC2 fix verification and smoke, Loyalty/Mobile | Loyalty/Mobile | RC2 | RC2 |   | 2.5 | 1 | Crystal Papadakis | QA2 | 2026-09-28 | 2026-09-28 |   |
| RC2-BO | RC2 fix verification and smoke, Back Office | Back Office | RC2 | RC2 |   | 2 | 1 | Crystal Papadakis | QA2 | 2026-09-28 | 2026-09-28 |   |
| SIGNOFF | Test summary and sign-off packet | All | Sign-off | RC2 |   | 6 | 2 | Jessica Payne |   | 2026-09-29 | 2026-09-30 | Due 5 PM 9/30. Two blocks, same as 26.3. |

**Sheet: Grid**

| Story number = first pass    R = retest    RG = regression suite    CERT = processor certification    other = not on this release    blank = open |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week | Date | Milestone | Jessica AM | Jessica PM | Christopher AM | Christopher PM | Janice AM | Janice PM | Omar AM | Omar PM | Crystal AM | Crystal PM |
| 2026-08-24 | 2026-08-24 | Build A in QA | 4412 | other | 4398 | 4398 | 4433 | 4433 | 4420 | 4420 | 4429 | other |
| 2026-08-24 | 2026-08-25 |   | 4412 | other | 4398 | 4398 | 4433 | 4433 | 4420 | 4420 | 4429 | other |
| 2026-08-24 | 2026-08-26 |   | 4412 | other | 4398 | 4398 | 4437 | 4437 | 4420 |   | 4429 | other |
| 2026-08-24 | 2026-08-27 |   | 4412 | other | 4398 | 4398 | 4437 | 4437 | 4420 | 4420 | 4429 | other |
| 2026-08-24 | 2026-08-28 |   | 4412 | other | 4398 | 4398 | 4433 R | 4437 |   |   | 4429 | other |
| 2026-08-31 | 2026-08-31 | Build B in QA | 4412 | other | 4455 | 4455 | PTO | PTO | 4466 | 4466 | 4429 | 4471 |
| 2026-08-31 | 2026-09-01 |   | 4412 | other | 4455 | 4455 | PTO | PTO | 4466 | 4466 | 4471 | 4471 |
| 2026-08-31 | 2026-09-02 |   |   | other | 4455 | 4455 | PTO | PTO | 4466 | 4466 | 4471 | 4471 |
| 2026-08-31 | 2026-09-03 |   |   | other | 4398 R | 4398 R | PTO | PTO | 4420 R | 4420 R | 4471 | 4471 |
| 2026-08-31 | 2026-09-04 |   | 4412 R | other | 4398 R | 4460 | PTO | PTO | 4420 R | 4481 | 4429 R | 4429 R |
| 2026-09-07 | 2026-09-07 | Labor Day | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday |
| 2026-09-07 | 2026-09-08 | Build C in QA | 4499 | other | 4455 R | 4455 R | 4474 | 4474 | 4466 R | 4466 R | 4495 | 4495 |
| 2026-09-07 | 2026-09-09 |   | 4499 | other | 4460 | 4460 | 4474 | 4474 | 4481 | 4481 | 4495 | 4471 R |
| 2026-09-07 | 2026-09-10 |   | 4499 | other | 4460 | 4460 | 4474 | 4437 R | 4502 | 4502 | 4471 R | PTO |
| 2026-09-07 | 2026-09-11 |   | 4412 R | other | 4460 |   | 4437 R |   | 4502 | 4502 |   |   |
| 2026-09-14 | 2026-09-14 |   |   | other |   |   |   |   | PTO | PTO | 4495 R |   |
| 2026-09-14 | 2026-09-15 |   | 4499 R | other |   |   | 4474 R |   | PTO | PTO |   |   |
| 2026-09-14 | 2026-09-16 |   |   | other | 4460 R | 4460 R |   |   | 4481 R | 4502 R |   |   |
| 2026-09-14 | 2026-09-17 |   |   | other |   |   |   |   |   |   |   |   |
| 2026-09-14 | 2026-09-18 | Feature testing complete (overflow day) |   | other |   |   |   |   |   |   |   |   |
| 2026-09-21 | 2026-09-21 | RC build in QA | RG-POS | other | RG-PAY | RG-PAY | RG-POS | RG-POS | RG-POS | RG-POS | RG-LOY | RG-LOY |
| 2026-09-21 | 2026-09-22 | Certification starts | RG-POS | other | CERT | CERT | RG-AUTO | RG-AUTO | RG-FUEL | RG-FUEL | RG-LOY | RG-LOY |
| 2026-09-21 | 2026-09-23 | UAT starts | UAT | other | CERT | CERT | RG-POS | RG-POS | RG-FUEL | RG-FUEL | RG-BO | RG-BO |
| 2026-09-21 | 2026-09-24 | Certification ends | UAT | other | CERT | CERT | RG-POS | RG-POS | RG-FUEL | RG-POS | RG-BO | RG-BO |
| 2026-09-21 | 2026-09-25 | Regression complete, UAT ends | UAT | other | RG-PAY | RG-PAY | RG-POS |   | RG-FUEL |   |   |   |
| 2026-09-28 | 2026-09-28 | RC2 in QA |   | other | PTO | PTO | RC2-POS | RC2-POS | RC2-FUEL | RC2-FUEL | RC2-LOY | RC2-BO |
| 2026-09-28 | 2026-09-29 | RC2 testing complete | SIGNOFF | other | RC2-PAY | RC2-PAY |   |   |   |   |   |   |
| 2026-09-28 | 2026-09-30 | QA sign-off | SIGNOFF | other |   |   |   |   |   |   |   |   |

**Sheet: Load**

| Blocks booked against blocks available, by week |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week of | Measure | Jessica Payne | Christopher Anderson | Janice Burns | Omar McCoy | Crystal Papadakis | Team |
| 2026-08-24 | Available | 5 | 10 | 10 | 10 | 5 | 40 |
| 2026-08-24 | Booked | 5 | 10 | 10 | 7 | 5 | 37 |
| 2026-08-24 | Load | 1 | 1 | 1 | 0.7 | 1 | 0.925 |
| 2026-08-31 | Available | 5 | 10 | 0 | 10 | 10 | 35 |
| 2026-08-31 | Booked | 3 | 10 | 0 | 10 | 10 | 33 |
| 2026-08-31 | Load | 0.6 | 1 | 0 | 1 | 1 | 0.9429 |
| 2026-09-07 | Available | 4 | 8 | 8 | 8 | 7 | 35 |
| 2026-09-07 | Booked | 4 | 7 | 7 | 8 | 5 | 31 |
| 2026-09-07 | Load | 1 | 0.875 | 0.875 | 1 | 0.7143 | 0.8857 |
| 2026-09-14 | Available | 5 | 10 | 10 | 6 | 10 | 41 |
| 2026-09-14 | Booked | 1 | 2 | 1 | 2 | 1 | 7 |
| 2026-09-14 | Load | 0.2 | 0.2 | 0.1 | 0.3333 | 0.1 | 0.1707 |
| 2026-09-21 | Available | 5 | 10 | 10 | 10 | 10 | 45 |
| 2026-09-21 | Booked | 5 | 10 | 9 | 9 | 8 | 41 |
| 2026-09-21 | Load | 1 | 1 | 0.9 | 0.9 | 0.8 | 0.9111 |
| 2026-09-28 | Available | 3 | 4 | 6 | 6 | 6 | 25 |
| 2026-09-28 | Booked | 2 | 2 | 2 | 2 | 2 | 10 |
| 2026-09-28 | Load | 0.6667 | 0.5 | 0.3333 | 0.3333 | 0.3333 | 0.4 |
