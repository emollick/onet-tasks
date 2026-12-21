# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KREC\_D-03\_Requirements\_Traceability\_Matrix\_v1.4.xlsx

[Open the file](inputs/KREC_D-03_Requirements_Traceability_Matrix_v1.4.xlsx) · Excel workbook, 10 KB

**Sheet: RTM**

| Requirements Traceability Matrix - KREC CIS Replacement (D-03) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Version 1.4, 03/09/2026. Baseline approved by KREC 11/14/2025; updated for CR-009. |   |   |   |   |   |   |
| Requirement ID | Functional Area | Requirement | Priority | Phase | Change Request | UAT Test Cases |
| REQ-ACT-01 | Member Accounts | Create a member account with one or more service locations | Must | Phase 1 |   | TC-ACT-001, TC-ACT-002, TC-ACT-003 |
| REQ-ACT-02 | Member Accounts | Transfer service between members with the closing and opening read on the same day | Must | Phase 1 |   | TC-ACT-004, TC-ACT-005 |
| REQ-ACT-03 | Member Accounts | Hold, accrue interest on, apply and refund security deposits | Must | Phase 1 |   | TC-ACT-004, TC-ACT-006, TC-ACT-007 |
| REQ-ACT-04 | Member Accounts | Maintain single, joint and estate memberships with ownership history | Must | Phase 1 |   | TC-ACT-008, TC-ACT-009 |
| REQ-ACT-05 | Member Accounts | Record a medical-equipment flag and show it on every service order | Must | Phase 1 |   | TC-ACT-010 |
| REQ-ACT-06 | Member Accounts | Find an account by name, phone, meter number or map location | Must | Phase 1 |   | TC-ACT-011, TC-ACT-012 |
| REQ-ACT-07 | Member Accounts | Maintain mailing address, paperless setting and third-party notice contact | Should | Phase 1 |   | TC-ACT-013 |
| REQ-ACT-08 | Member Accounts | Keep an audit trail of every change to an account | Must | Phase 1 |   | TC-ACT-014 |
| REQ-MTR-01 | Meter Data and AMI | Load the daily AMI read file before 6:00 a.m. | Must | Phase 1 |   | TC-MTR-001, TC-MTR-002 |
| REQ-MTR-02 | Meter Data and AMI | Screen reads for high and low usage and route exceptions for review | Must | Phase 1 |   | TC-MTR-005, TC-MTR-006 |
| REQ-MTR-03 | Meter Data and AMI | Estimate missing reads and mark them as estimated | Must | Phase 1 |   | TC-MTR-003, TC-MTR-004 |
| REQ-MTR-04 | Meter Data and AMI | Process a meter exchange using removal and installation reads | Must | Phase 1 |   | TC-MTR-007, TC-MTR-013 |
| REQ-MTR-05 | Meter Data and AMI | Import AMI outage, restoration and voltage events | Should | Phase 1 |   | TC-MTR-008, TC-MTR-009 |
| REQ-MTR-06 | Meter Data and AMI | Apply effective-dated multipliers to CT-metered services | Must | Phase 1 |   | TC-MTR-010, TC-MTR-011 |
| REQ-MTR-07 | Meter Data and AMI | Load delivered and received channels for net-metered services | Must | Phase 1 |   | TC-MTR-012, TC-MTR-013 |
| REQ-BIL-01 | Rates and Billing | Calculate residential bills: facility charge, energy and power cost adjustment | Must | Phase 1 |   | TC-BIL-001, TC-BIL-002, TC-BIL-003 |
| REQ-BIL-02 | Rates and Billing | Calculate commercial and large power bills with demand and power factor | Must | Phase 1 |   | TC-BIL-006, TC-BIL-009, TC-BIL-010 |
| REQ-BIL-03 | Rates and Billing | Calculate time-of-use bills, including holidays | Must | Phase 1 |   | TC-BIL-007, TC-BIL-008 |
| REQ-BIL-04 | Rates and Billing | Calculate net-metered bills and carry excess generation credit | Must | Phase 1 |   | TC-BIL-004, TC-BIL-005 |
| REQ-BIL-05 | Rates and Billing | Offer budget billing with an annual true-up | Must | Phase 1 |   | TC-BIL-011, TC-BIL-012 |
| REQ-BIL-06 | Rates and Billing | Bill seasonal irrigation services with the seasonal minimum | Must | Phase 1 |   | TC-BIL-013 |
| REQ-BIL-07 | Rates and Billing | Bill unmetered yard light rentals | Must | Phase 1 |   | TC-BIL-014 |
| REQ-BIL-08 | Rates and Billing | Apply Wisconsin sales tax, including residential winter and farm-use exemptions | Must | Phase 1 |   | TC-BIL-015, TC-BIL-016 |
| REQ-BIL-09 | Rates and Billing | Produce the bill print file and matching e-bill PDF | Must | Phase 1 |   | TC-BIL-001, TC-BIL-018 |
| REQ-BIL-10 | Rates and Billing | Cancel and rebill one or more prior periods | Must | Phase 1 |   | TC-BIL-017 |
| REQ-BIL-11 | Rates and Billing | Round bills up to the next dollar for the community fund | Could | Phase 1 |   | TC-BIL-019 |
| REQ-PAY-01 | Payments and Collections | Post counter, mail and drop-box payments in balanced batches | Must | Phase 1 |   | TC-PAY-001, TC-PAY-002, TC-PAY-003 |
| REQ-PAY-02 | Payments and Collections | Process card and ACH payments through the payment processor | Must | Phase 1 |   | TC-PAY-004, TC-PAY-005 |
| REQ-PAY-03 | Payments and Collections | Import the bank lockbox file and list unmatched items | Must | Phase 1 |   | TC-PAY-006, TC-PAY-007, TC-PAY-013 |
| REQ-PAY-04 | Payments and Collections | Reverse returned payments and add the returned-item fee | Must | Phase 1 |   | TC-PAY-008 |
| REQ-PAY-05 | Payments and Collections | Set up and monitor payment arrangements | Must | Phase 1 |   | TC-PAY-011, TC-PAY-012 |
| REQ-PAY-06 | Payments and Collections | Produce delinquent notices and the disconnect list, honoring the winter hold | Must | Phase 1 |   | TC-PAY-009, TC-PAY-010 |
| REQ-PAY-07 | Payments and Collections | Write off uncollectible accounts and build the agency file | Must | Phase 1 |   | TC-PAY-014 |
| REQ-PAY-08 | Payments and Collections | Assess late charges under the board-approved schedule | Must | Phase 1 |   | TC-PAY-014 |
| REQ-SVC-01 | Service Orders | Create and dispatch service orders from a member account | Must | Phase 1 |   | TC-SVC-001, TC-SVC-002 |
| REQ-SVC-02 | Service Orders | Assign orders to crews and keep mobile devices in step with the office | Must | Phase 1 |   | TC-SVC-002, TC-SVC-007, TC-SVC-008 |
| REQ-SVC-03 | Service Orders | Update account status when a connect or disconnect order is completed | Must | Phase 1 |   | TC-SVC-003, TC-SVC-004 |
| REQ-SVC-04 | Service Orders | Send remote disconnect and reconnect commands through AMI | Must | Phase 1 |   | TC-SVC-005, TC-SVC-006 |
| REQ-SVC-05 | Service Orders | Group trouble calls into outage tickets by feeder | Should | Phase 1 |   | TC-SVC-009 |
| REQ-SVC-06 | Service Orders | Charge labor and material on a service order to a member | Should | Phase 1 |   | TC-SVC-010 |
| REQ-POR-01 | Member Portal | Register, sign in and reset a password with e-mail verification | Must | Phase 1 |   | TC-POR-001, TC-POR-006 |
| REQ-POR-02 | Member Portal | Show daily and hourly usage | Must | Phase 1 |   | TC-POR-002 |
| REQ-POR-03 | Member Portal | Take one-time payments and manage AutoPay | Must | Phase 1 |   | TC-POR-003, TC-POR-004, TC-POR-005 |
| REQ-POR-04 | Member Portal | Submit move-in, move-out and other service requests | Should | Phase 1 |   | TC-POR-007 |
| REQ-POR-05 | Member Portal | Send text-message outage alerts to members who opt in | Should | Phase 2 | CR-009 | TC-POR-009 |
| REQ-POR-06 | Member Portal | Work on phones and tablets and with assistive technology | Must | Phase 1 |   | TC-POR-008, TC-POR-010 |
| REQ-CAP-01 | Capital Credits | Allocate annual margins to members by patronage | Must | Phase 1 |   | TC-CAP-001, TC-CAP-002 |
| REQ-CAP-02 | Capital Credits | Retire capital credits by bill credit or check and track unclaimed amounts | Must | Phase 1 |   | TC-CAP-004, TC-CAP-005, TC-CAP-007 |
| REQ-CAP-03 | Capital Credits | Retire capital credits to estates at discounted value | Must | Phase 1 |   | TC-CAP-003 |
| REQ-CAP-04 | Capital Credits | Produce a patronage history statement for a member | Should | Phase 1 |   | TC-CAP-006 |
| REQ-GLR-01 | GL Interface and Reporting | Produce a balanced daily export to the general ledger | Must | Phase 1 |   | TC-GLR-001, TC-GLR-002, TC-GLR-003 |
| REQ-GLR-02 | GL Interface and Reporting | Provide the standard month-end and RUS Form 7 reports | Must | Phase 1 |   | TC-GLR-003, TC-GLR-004 |
| REQ-GLR-03 | GL Interface and Reporting | Let trained users build, save and export queries | Should | Phase 1 |   | TC-GLR-005 |

**Sheet: Change Log**

| RTM change log |   |   |   |
|---|---|---|---|
| Version | Date | Change | By |
| 1.0 | 2025-11-14 | Baseline, 53 requirements | M. Austin |
| 1.1 | 2025-12-12 | Wording of REQ-PAY-06 changed to add winter hold | M. Austin |
| 1.2 | 2026-01-23 | UAT test cases linked | S. Jimenez |
| 1.3 | 2026-02-27 | REQ-POR-05 moved to Phase 2 under CR-009. Text-message vendor contract not in place before go-live. TC-POR-009 withdrawn. | M. Austin |
| 1.4 | 2026-03-09 | Added TC-CAP-007 and TC-PAY-013 | S. Jimenez |

## KREC\_UAT\_Defect\_Log\_2026-04-13.csv

[Open the file](inputs/KREC_UAT_Defect_Log_2026-04-13.csv) · CSV table, 7 KB

| Defect ID | Opened | Opened By | Test Case ID | Functional Area | Severity | Summary | Description | Status | Resolution | Fixed In Build | Closed | Target Build | Assigned Queue | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DEF-001 | 03/16/2026 | L. Delgado | TC-ACT-002 | Member Accounts | 4 | Field label reads 'Sevice location' | Spelling on enrollment screen, page 2. | Closed | Fixed | 4.2.5 | 04/06/2026 |   | Dev - Accounts |   |
| DEF-002 | 03/16/2026 | M. Chavez | TC-MTR-003 | Meter Data and AMI | 2 | Estimated reads not marked as estimated on bill | AMI read missing for two days; system estimates the read but the E flag does not reach the bill or the read history. | Closed | Fixed | 4.2.3 | 03/30/2026 |   | Dev - Metering |   |
| DEF-003 | 03/16/2026 | G. Fernandez | TC-BIL-001 | Rates and Billing | 4 | Logo clipped at right edge of printed bill | About 2 mm cut off in the window-envelope layout. Amounts and address not affected. | Closed | Fixed | 4.2.5 | 04/06/2026 |   | Dev - Billing |   |
| DEF-004 | 03/16/2026 | G. Fernandez | TC-BIL-005 | Rates and Billing | 1 | Cycle billing aborts when net usage is negative | Calc job stops at the first account with received kWh above delivered kWh. No bills produced for the rest of the cycle. Hit on acct 22860-01. | Closed | Fixed | 4.2.5 | 04/06/2026 |   | Dev - Billing | Reopened 3/27, fixed in 4.2.5 |
| DEF-005 | 03/17/2026 | L. Delgado | TC-ACT-004 | Member Accounts | 2 | Deposit stays on old account after transfer of service | Transfer completes but the deposit and its interest remain on the closed account. Seen on acct 40117-03 to 40117-04. | Closed | Fixed | 4.2.3 | 03/27/2026 |   | Dev - Accounts |   |
| DEF-006 | 03/17/2026 | M. Chavez | TC-MTR-005 | Meter Data and AMI | 4 | Exception queue loses sort order after refresh | List goes back to route order after each release. | Closed | Fixed | 4.2.5 | 04/07/2026 |   | Dev - Metering |   |
| DEF-007 | 03/17/2026 | G. Fernandez | TC-BIL-009 | Rates and Billing | 2 | Demand charge uses calendar-month peak instead of cycle peak | Cycle 3 reads run 20th to 20th. Charge picks up the peak from the 1st onward. | Closed | Fixed | 4.2.3 | 03/26/2026 |   | Dev - Billing |   |
| DEF-008 | 03/18/2026 | L. Delgado | TC-ACT-007 | Member Accounts | 3 | Deposit refund eligibility counts 11 payments, not 12 | Refund offered one month early. Counter starts at zero. | Closed | Fixed | 4.2.3 | 03/27/2026 |   | Dev - Accounts |   |
| DEF-009 | 03/18/2026 | M. Chavez | TC-MTR-008 | Meter Data and AMI | 3 | Voltage events with a comma in the device note are dropped on import | Importer splits the note at the comma and rejects the row without an error. 6 of 48 events lost in the test file. | Open |   |   |   | 4.3.0 | Dev - Metering | Reopened 3/30 |
| DEF-010 | 03/18/2026 | G. Fernandez | TC-BIL-012 | Rates and Billing | 2 | Budget billing true-up posts to the wrong month | April settlement posts to the May bill. | Closed | Fixed | 4.2.3 | 03/31/2026 |   | Dev - Billing |   |
| DEF-011 | 03/18/2026 | G. Fernandez | TC-BIL-014 | Rates and Billing | 3 | Yard light rental omitted when account has no meter | Rental line appears only if a metered service is active at the same location. | Closed | Fixed | 4.2.3 | 03/30/2026 |   | Dev - Billing |   |
| DEF-012 | 03/20/2026 | G. Fernandez | TC-PAY-003 | Payments and Collections | 1 | Payments post twice when a cashier batch is reopened | Every payment in the batch posts again on second close. Batch 0320-1, 14 payments, \$2,206.41 duplicated in test. | Closed | Fixed | 4.2.3 | 03/26/2026 |   | Dev - Payments |   |
| DEF-013 | 03/23/2026 | G. Fernandez | TC-PAY-009 | Payments and Collections | 2 | Disconnect list includes accounts under winter hold | Hold is honored for residential rate 10 but not for residential time-of-use rate 12. | Closed | Fixed | 4.2.3 | 03/27/2026 |   | Dev - Payments |   |
| DEF-014 | 03/23/2026 | G. Fernandez | TC-PAY-011 | Payments and Collections | 3 | Payment arrangement letter shows five installments, not six | Schedule on screen is right; letter drops the last line. | Closed | Fixed | 4.2.3 | 03/30/2026 |   | Dev - Payments |   |
| DEF-015 | 03/23/2026 | M. Chavez | TC-SVC-003 | Service Orders | 3 | Account stays Pending after connect order is completed | Status changes only after the overnight job runs. | Closed | Fixed | 4.2.3 | 03/26/2026 |   | Dev - Operations |   |
| DEF-016 | 03/23/2026 | L. Delgado | TC-POR-002 | Member Portal | 4 | Usage chart legend overlaps the axis on small phones | Seen on a 5.4-inch screen held upright. Values are right. | Open |   |   |   | 4.3.2 | Dev - Portal |   |
| DEF-017 | 03/24/2026 | G. Fernandez | TC-PAY-014 | Payments and Collections | 3 | Late charge not added on the 15th | Expected late charge on 3/15; none added. | Closed | Not a Defect |   | 03/30/2026 |   | Dev - Payments | Working as specified. Due date fell on a Sunday. |
| DEF-018 | 03/24/2026 | M. Chavez | TC-SVC-006 | Service Orders | 3 | Remote reconnect waits for next batch instead of sending on payment | Command queued up to 4 hours after payment posted. | Closed | Fixed | 4.2.3 | 03/31/2026 |   | Dev - Operations |   |
| DEF-019 | 03/24/2026 | M. Chavez | TC-SVC-008 | Service Orders | 3 | Reassigned order stays on first crew's device | Order shows on both crews' tablets until the first crew signs out and back in. | Open |   |   |   | 4.3.0 | Dev - Operations | Reopened 4/8 |
| DEF-020 | 03/24/2026 | L. Delgado | TC-POR-004 | Member Portal | 2 | AutoPay enrollment does not save the payment method | Member sees a confirmation but no payment method is stored, so no draft is made on the due date. | Closed | Fixed | 4.2.3 | 03/30/2026 |   | Dev - Portal |   |
| DEF-021 | 03/24/2026 | L. Delgado | TC-POR-005 | Member Portal | 3 | Changed bank account not saved for AutoPay | New bank account missing after save. Same cause as AutoPay enrollment. | Closed | Duplicate |   | 03/30/2026 |   | Dev - Portal | Duplicate of DEF-020 |
| DEF-022 | 03/24/2026 | G. Fernandez | TC-CAP-002 | Capital Credits | 2 | Margin allocation skips the prior owner when ownership changed mid-year | New owner receives a correct part-year share. Prior owner's share is not allocated and is not listed as an exception. Seen on acct 31552-01. | Open |   |   |   | 4.3.0 | Dev - Billing | Reopened 4/8. First fix only lists the account as an exception. |
| DEF-023 | 03/25/2026 | L. Delgado | TC-POR-007 | Member Portal | 3 | Move-out request accepts a date in the past | No date check on the form; order created with a closed date. | Closed | Fixed | 4.2.3 | 03/31/2026 |   | Dev - Portal |   |
| DEF-024 | 03/25/2026 | G. Fernandez | TC-GLR-002 | GL Interface and Reporting | 2 | GL export out of balance when a write-off is reversed the same day | Reversal exports the credit only. Test file out by \$184.20. | Closed | Fixed | 4.2.3 | 04/01/2026 |   | Dev - Billing |   |
| DEF-025 | 03/30/2026 | G. Fernandez | TC-CAP-005 | Capital Credits | 3 | Checks produced below the \$10.00 minimum | Minimum is tested before the two owner shares are split. | Closed | Fixed | 4.2.5 | 04/07/2026 |   | Dev - Billing |   |
| DEF-026 | 03/31/2026 | G. Fernandez | TC-BIL-017 | Rates and Billing | 3 | Rebill drops PCA line on the older of two periods | Passed on 4.2.1; failed on 4.2.3. Came in with the demand fix. | Closed | Fixed | 4.2.5 | 04/07/2026 |   | Dev - Billing | Regression from DEF-007 fix |
| DEF-027 | 03/31/2026 | G. Fernandez | TC-GLR-004 | GL Interface and Reporting | 4 | Report footer shows run time in UTC | Footer time is 5 hours ahead. Report figures not affected. | Open |   |   |   | 4.3.2 | Dev - Billing |   |

## KREC\_UAT\_Test\_Export\_2026-04-13.xlsx

[Open the file](inputs/KREC_UAT_Test_Export_2026-04-13.xlsx) · Excel workbook, 20 KB

**Sheet: Test Cases**

| KREC CIS Replacement - UAT test cases |   |   |   |   |   |
|---|---|---|---|---|---|
| Export from test tool 04/13/2026 8:05 a.m. (S. Jimenez) |   |   |   |   |   |
| Test Case ID | Functional Area | Title | Assigned Tester | State | Note |
| TC-ACT-001 | Member Accounts | Enroll residential member, one service location | L. Delgado | Active |   |
| TC-ACT-002 | Member Accounts | Enroll commercial member, three service locations | L. Delgado | Active |   |
| TC-ACT-003 | Member Accounts | Enrollment stopped when membership agreement is missing | L. Delgado | Active |   |
| TC-ACT-004 | Member Accounts | Same-day transfer of service; deposit follows the member | L. Delgado | Active |   |
| TC-ACT-005 | Member Accounts | Service reverts to landlord between tenants | L. Delgado | Active |   |
| TC-ACT-006 | Member Accounts | Apply deposit and interest to final bill | L. Delgado | Active |   |
| TC-ACT-007 | Member Accounts | Refund deposit after 12 on-time payments | L. Delgado | Active |   |
| TC-ACT-008 | Member Accounts | Convert single membership to joint | L. Delgado | Active |   |
| TC-ACT-009 | Member Accounts | Change ownership to estate after a member's death | L. Delgado | Active |   |
| TC-ACT-010 | Member Accounts | Set medical flag; confirm it shows on service order | L. Delgado | Active |   |
| TC-ACT-011 | Member Accounts | Find account by meter number and by map location | L. Delgado | Active |   |
| TC-ACT-012 | Member Accounts | Find account by partial name and by phone | L. Delgado | Active |   |
| TC-ACT-013 | Member Accounts | Switch to paperless and add third-party notice contact | L. Delgado | Active |   |
| TC-ACT-014 | Member Accounts | Audit trail shows user, time, old and new value | L. Delgado | Active |   |
| TC-MTR-001 | Meter Data and AMI | Load daily AMI read file, all routes | M. Chavez | Active |   |
| TC-MTR-002 | Meter Data and AMI | Reject malformed AMI file and alert the operator | M. Chavez | Active |   |
| TC-MTR-003 | Meter Data and AMI | Estimate a missing read and mark it estimated | M. Chavez | Active |   |
| TC-MTR-004 | Meter Data and AMI | Replace estimate when the actual read arrives late | M. Chavez | Active |   |
| TC-MTR-005 | Meter Data and AMI | High/low exception goes to the billing queue | M. Chavez | Active |   |
| TC-MTR-006 | Meter Data and AMI | Release exception after review and bill approved read | M. Chavez | Active |   |
| TC-MTR-007 | Meter Data and AMI | Exchange meter mid-cycle; bill usage from both meters | M. Chavez | Active |   |
| TC-MTR-008 | Meter Data and AMI | Import AMI voltage events with device notes | M. Chavez | Active |   |
| TC-MTR-009 | Meter Data and AMI | Import AMI outage and restoration events | M. Chavez | Active |   |
| TC-MTR-010 | Meter Data and AMI | Bill CT-metered service with 40x multiplier | M. Chavez | Active |   |
| TC-MTR-011 | Meter Data and AMI | Change multiplier with an effective date | M. Chavez | Active |   |
| TC-MTR-012 | Meter Data and AMI | Load delivered and received channels separately | M. Chavez | Active |   |
| TC-MTR-013 | Meter Data and AMI | Exchange meter on a net-metered service | M. Chavez | Active |   |
| TC-BIL-001 | Rates and Billing | Residential bill, one meter, printed | G. Fernandez | Active |   |
| TC-BIL-002 | Rates and Billing | Residential bill with PCA change mid-cycle | G. Fernandez | Active |   |
| TC-BIL-003 | Rates and Billing | Prorated first bill | G. Fernandez | Active |   |
| TC-BIL-004 | Rates and Billing | Net-metered bill with net usage | G. Fernandez | Active |   |
| TC-BIL-005 | Rates and Billing | Net-metered bill with excess generation credit | G. Fernandez | Active |   |
| TC-BIL-006 | Rates and Billing | Three-phase commercial bill below demand threshold | G. Fernandez | Active |   |
| TC-BIL-007 | Rates and Billing | Time-of-use bill, on-peak and off-peak split | G. Fernandez | Active |   |
| TC-BIL-008 | Rates and Billing | Time-of-use bill, holiday billed as off-peak | G. Fernandez | Active |   |
| TC-BIL-009 | Rates and Billing | Large power bill, demand charge from cycle peak | G. Fernandez | Active |   |
| TC-BIL-010 | Rates and Billing | Power factor adjustment on large power bill | G. Fernandez | Active |   |
| TC-BIL-011 | Rates and Billing | Enroll in budget billing and set monthly amount | G. Fernandez | Active |   |
| TC-BIL-012 | Rates and Billing | Budget billing annual true-up | G. Fernandez | Active |   |
| TC-BIL-013 | Rates and Billing | Irrigation service, seasonal minimum | G. Fernandez | Active |   |
| TC-BIL-014 | Rates and Billing | Yard light rental on account with no meter | G. Fernandez | Active |   |
| TC-BIL-015 | Rates and Billing | Residential winter sales tax exemption, April to May | G. Fernandez | Active |   |
| TC-BIL-016 | Rates and Billing | Farm-use exemption certificate on file | G. Fernandez | Active |   |
| TC-BIL-017 | Rates and Billing | Cancel and rebill two prior periods | G. Fernandez | Active |   |
| TC-BIL-018 | Rates and Billing | E-bill PDF matches print file | G. Fernandez | Active |   |
| TC-BIL-019 | Rates and Billing | Round-up donation to next dollar | G. Fernandez | Active |   |
| TC-PAY-001 | Payments and Collections | Post cash and checks at the counter | G. Fernandez | Active |   |
| TC-PAY-002 | Payments and Collections | Split one check across four accounts | G. Fernandez | Active |   |
| TC-PAY-003 | Payments and Collections | Reopen and correct a cashier batch | G. Fernandez | Active |   |
| TC-PAY-004 | Payments and Collections | Card payment posts the same day | G. Fernandez | Active |   |
| TC-PAY-005 | Payments and Collections | Build ACH draft file and post results | G. Fernandez | Active |   |
| TC-PAY-006 | Payments and Collections | Import lockbox sample file in the bank's published format | G. Fernandez | Active |   |
| TC-PAY-007 | Payments and Collections | Unmatched lockbox items appear on exception list | G. Fernandez | Active |   |
| TC-PAY-008 | Payments and Collections | Reverse NSF check and add returned-item fee | G. Fernandez | Active |   |
| TC-PAY-009 | Payments and Collections | Winter hold keeps protected accounts off disconnect list | G. Fernandez | Active |   |
| TC-PAY-010 | Payments and Collections | Print delinquent notices by due date | G. Fernandez | Active |   |
| TC-PAY-011 | Payments and Collections | Set up six-month payment arrangement | G. Fernandez | Active |   |

… (35 more rows in the original file)

**Sheet: Run Log**

| UAT run log - all cycles |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cycle 1: 03/16-03/25, build 4.2.1.  Cycle 2: 03/26-04/02, build 4.2.3.  Cycle 3: 04/06-04/10, build 4.2.5.  Co-op closed 04/03. |   |   |   |   |   |   |   |   |
| Run ID | Test Case ID | Cycle | Run Date | Build | Tester | Result | Defect ID | Comment |
| R-0001 | TC-ACT-001 | 1 | 2026-03-16 | 4.2.1 | L. Delgado | Pass |   | As expected |
| R-0002 | TC-ACT-002 | 1 | 2026-03-16 | 4.2.1 | L. Delgado | Pass | DEF-001 | Works. Cosmetic item logged. |
| R-0003 | TC-ACT-003 | 1 | 2026-03-16 | 4.2.1 | L. Delgado | Pass |   | As expected |
| R-0004 | TC-MTR-001 | 1 | 2026-03-16 | 4.2.1 | M. Chavez | Pass |   |   |
| R-0005 | TC-MTR-002 | 1 | 2026-03-16 | 4.2.1 | M. Chavez | Pass |   | OK |
| R-0006 | TC-MTR-003 | 1 | 2026-03-16 | 4.2.1 | M. Chavez | Fail | DEF-002 | See defect |
| R-0007 | TC-BIL-001 | 1 | 2026-03-16 | 4.2.1 | G. Fernandez | Pass | DEF-003 | Works. Cosmetic item logged. |
| R-0008 | TC-BIL-002 | 1 | 2026-03-16 | 4.2.1 | G. Fernandez | Pass |   | OK |
| R-0009 | TC-BIL-003 | 1 | 2026-03-16 | 4.2.1 | G. Fernandez | Pass |   | Matches tariff sheet |
| R-0010 | TC-BIL-004 | 1 | 2026-03-16 | 4.2.1 | G. Fernandez | Pass |   | Matches tariff sheet |
| R-0011 | TC-BIL-005 | 1 | 2026-03-16 | 4.2.1 | G. Fernandez | Fail | DEF-004 | Job stopped, acct 22860-01 |
| R-0012 | TC-ACT-004 | 1 | 2026-03-17 | 4.2.1 | L. Delgado | Fail | DEF-005 | Deposit left on 40117-03 |
| R-0013 | TC-ACT-005 | 1 | 2026-03-17 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0014 | TC-ACT-006 | 1 | 2026-03-17 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0015 | TC-MTR-004 | 1 | 2026-03-17 | 4.2.1 | M. Chavez | Pass |   | OK |
| R-0016 | TC-MTR-005 | 1 | 2026-03-17 | 4.2.1 | M. Chavez | Pass | DEF-006 | Works. Cosmetic item logged. |
| R-0017 | TC-MTR-006 | 1 | 2026-03-17 | 4.2.1 | M. Chavez | Pass |   |   |
| R-0018 | TC-MTR-009 | 1 | 2026-03-17 | 4.2.1 | M. Chavez | Blocked |   | Waiting on sample outage file |
| R-0019 | TC-BIL-006 | 1 | 2026-03-17 | 4.2.1 | G. Fernandez | Pass |   | As expected |
| R-0020 | TC-BIL-007 | 1 | 2026-03-17 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0021 | TC-BIL-008 | 1 | 2026-03-17 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0022 | TC-BIL-009 | 1 | 2026-03-17 | 4.2.1 | G. Fernandez | Fail | DEF-007 | See defect |
| R-0023 | TC-BIL-010 | 1 | 2026-03-17 | 4.2.1 | G. Fernandez | Pass |   | Matches tariff sheet |
| R-0024 | TC-ACT-007 | 1 | 2026-03-18 | 4.2.1 | L. Delgado | Fail | DEF-008 | See defect |
| R-0025 | TC-ACT-008 | 1 | 2026-03-18 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0026 | TC-ACT-009 | 1 | 2026-03-18 | 4.2.1 | L. Delgado | Pass |   | As expected |
| R-0027 | TC-MTR-007 | 1 | 2026-03-18 | 4.2.1 | M. Chavez | Pass |   | OK |
| R-0028 | TC-MTR-008 | 1 | 2026-03-18 | 4.2.1 | M. Chavez | Fail | DEF-009 | See defect |
| R-0029 | TC-BIL-011 | 1 | 2026-03-18 | 4.2.1 | G. Fernandez | Pass |   | OK |
| R-0030 | TC-BIL-012 | 1 | 2026-03-18 | 4.2.1 | G. Fernandez | Fail | DEF-010 | See defect |
| R-0031 | TC-BIL-013 | 1 | 2026-03-18 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0032 | TC-BIL-014 | 1 | 2026-03-18 | 4.2.1 | G. Fernandez | Fail | DEF-011 | See defect |
| R-0033 | TC-BIL-015 | 1 | 2026-03-18 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0034 | TC-SVC-005 | 1 | 2026-03-18 | 4.2.1 | M. Chavez | Blocked |   | AMI command gateway login not set up in test |
| R-0035 | TC-ACT-010 | 1 | 2026-03-19 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0036 | TC-ACT-011 | 1 | 2026-03-19 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0037 | TC-MTR-010 | 1 | 2026-03-19 | 4.2.1 | M. Chavez | Pass |   | As expected |
| R-0038 | TC-MTR-011 | 1 | 2026-03-19 | 4.2.1 | M. Chavez | Pass |   | OK |
| R-0039 | TC-MTR-012 | 1 | 2026-03-19 | 4.2.1 | M. Chavez | Pass |   |   |
| R-0040 | TC-BIL-016 | 1 | 2026-03-19 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0041 | TC-BIL-017 | 1 | 2026-03-19 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0042 | TC-BIL-018 | 1 | 2026-03-19 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0043 | TC-BIL-019 | 1 | 2026-03-19 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0044 | TC-PAY-001 | 1 | 2026-03-19 | 4.2.1 | G. Fernandez | Pass |   | As expected |
| R-0045 | TC-ACT-012 | 1 | 2026-03-20 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0046 | TC-ACT-013 | 1 | 2026-03-20 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0047 | TC-ACT-014 | 1 | 2026-03-20 | 4.2.1 | L. Delgado | Pass |   |   |
| R-0048 | TC-MTR-013 | 1 | 2026-03-20 | 4.2.1 | M. Chavez | Pass |   |   |
| R-0049 | TC-PAY-002 | 1 | 2026-03-20 | 4.2.1 | G. Fernandez | Pass |   | As expected |
| R-0050 | TC-PAY-003 | 1 | 2026-03-20 | 4.2.1 | G. Fernandez | Fail | DEF-012 | See defect |
| R-0051 | TC-PAY-004 | 1 | 2026-03-20 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0052 | TC-PAY-005 | 1 | 2026-03-20 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0053 | TC-PAY-006 | 1 | 2026-03-20 | 4.2.1 | G. Fernandez | Pass |   |   |
| R-0054 | TC-SVC-001 | 1 | 2026-03-20 | 4.2.1 | M. Chavez | Pass |   | OK |
| R-0055 | TC-SVC-002 | 1 | 2026-03-20 | 4.2.1 | M. Chavez | Pass |   |   |
| R-0056 | TC-MTR-009 | 1 | 2026-03-23 | 4.2.1 | M. Chavez | Pass |   | As expected |
| R-0057 | TC-PAY-007 | 1 | 2026-03-23 | 4.2.1 | G. Fernandez | Pass |   |   |

… (85 more rows in the original file)

**Sheet: Parallel Bill**

| Parallel bill comparison - March 2026 billing, legacy CIS vs. new CIS |   |   |   |   |   |
|---|---|---|---|---|---|
| Run 04/07-04/08/2026 on build 4.2.5. Same accounts and reads in both systems. Amounts are total billed before tax. |   |   |   |   |   |
| Billing Cycle | Rate Class | Bills | Legacy Billed (\$) | New CIS Billed (\$) | Bills That Differ |
| 1 | Residential (10) | 2805 | 418696 | 418695 | 136 |
| 1 | Residential TOU (12) | 96 | 16137.9 | 16137.8 | 4 |
| 1 | Small Commercial (20) | 262 | 85290.5 | 85290.5 | 12 |
| 1 | Large Power (40) | 9 | 56534.9 | 56534.9 | 1 |
| 2 | Residential (10) | 2861 | 435788 | 435787 | 80 |
| 2 | Residential TOU (12) | 118 | 20000.3 | 20000.4 | 3 |
| 2 | Small Commercial (20) | 274 | 88547.1 | 88547.2 | 11 |
| 2 | Large Power (40) | 12 | 74713.1 | 74713.1 | 1 |
| 2 | Irrigation (50) | 3 | 281.96 | 281.96 | 0 |
| 3 | Residential (10) | 2588 | 404706 | 404707 | 110 |
| 3 | Residential TOU (12) | 74 | 12330.1 | 12330.1 | 3 |
| 3 | Small Commercial (20) | 301 | 95463 | 95463.1 | 7 |
| 3 | Large Power (40) | 22 | 133275 | 132026 | 11 |
| 3 | Irrigation (50) | 11 | 1033.29 | 1033.29 | 0 |
| 4 | Residential (10) | 2702 | 397970 | 397971 | 101 |
| 4 | Residential TOU (12) | 103 | 17161.8 | 17161.8 | 3 |
| 4 | Small Commercial (20) | 238 | 77474.9 | 77474.9 | 11 |
| 4 | Large Power (40) | 6 | 36574.1 | 36574.1 | 3 |
| 4 | Irrigation (50) | 2 | 194.5 | 194.5 | 0 |
| Notes (G. Fernandez, 04/08/2026) |   |   |   |   |   |
| Cycle 3 Large Power: legacy still charges the power factor penalty below 95%. Board tariff changed the limit to 90% effective 01/01/2026. I checked all 11 bills by hand and the new CIS is right on each one. |   |   |   |   |   |
| All other differences are rounding. Legacy rounds each line of the bill, new CIS rounds the total. No other bill differs by more than \$0.02. |   |   |   |   |   |

## PMO-FRM-04A\_Deliverable\_Transmittal\_and\_Acceptance.docx

[Open the file](inputs/PMO-FRM-04A_Deliverable_Transmittal_and_Acceptance.docx) · Word document, 38 KB

Yahara Utility Data Cooperative, Project Management Office

##### Part A. Deliverable

| **Client**                        |     |
|-----------------------------------|-----|
| **Project**                       |     |
| **Statement of work**             |     |
| **Deliverable ID and title**      |     |
| **Version**                       |     |
| **File name**                     |     |
| **Contract due date**             |     |
| **Date submitted**                |     |
| **Submitted to (name and title)** |     |
| **Submitted by (name and title)** |     |
| **Milestone payment**             |     |
| **Client response due**           |     |

##### Part B. Author quality check

| **No.** | **Check**                                                                      | **Ref.** | **Yes / No / N/A** | **Where to confirm, or note** |
|---------|--------------------------------------------------------------------------------|----------|--------------------|-------------------------------|
| 1       | Contains every content item the statement of work requires                     | SOW      |                    |                               |
| 2       | File name and version follow the standard                                      | 1.1, 1.2 |                    |                               |
| 3       | PMO template used; section order kept; guidance text removed                   | 2.1      |                    |                               |
| 4       | Document control and revision history complete                                 | 2.2      |                    |                               |
| 5       | Header and footer complete                                                     | 2.3      |                    |                               |
| 6       | Figures agree with the source records; sources named                           | 3.1      |                    |                               |
| 7       | Figures agree throughout; totals add                                           | 3.2      |                    |                               |
| 8       | Decimal places follow the standard; counts shown behind rates                  | 3.3      |                    |                               |
| 9       | Missed targets reported as missed                                              | 3.4      |                    |                               |
| 10      | Duplicate and Not a Defect records left out of counts and the number stated    | 3.5      |                    |                               |
| 11      | Defects described by effect; abbreviations spelled out; dates in standard form | 4.1-4.3  |                    |                               |
| 12      | No member names, account numbers, addresses or phone numbers                   | 5.1      |                    |                               |
| 13      | Tables numbered, captioned and repeat their header rows; contents list updated | 6.1-6.3  |                    |                               |
| 14      | Status not shown by color alone                                                | 6.4      |                    |                               |

##### Part C. Exceptions and conditions

List each exit or acceptance criterion that was not met, and each condition agreed with the client. Write None if there are none.

| **Item** | **Result and reason** | **Closing action** | **Owner** | **Date** |
|----------|-----------------------|--------------------|-----------|----------|
|          |                       |                    |           |          |
|          |                       |                    |           |          |
|          |                       |                    |           |          |
|          |                       |                    |           |          |

##### Part D. Peer review (quality coordinator)

| **Name**                              |     |
|---------------------------------------|-----|
| **Result (Ready / Return to author)** |     |
| **Comments**                          |     |
| **Signature and date**                |     |

##### Part E. Release (Director, PMO)

| **Name**               |     |
|------------------------|-----|
| **Signature and date** |     |

##### Part F. Client decision

| **Decision**                   | ☐ Accepted ☐ Accepted with conditions ☐ Rejected |
|--------------------------------|--------------------------------------------------|
| **Conditions or deficiencies** |                                                  |
| **Name and title**             |                                                  |
| **Signature and date**         |                                                  |

## PMO-STD-04\_Client\_Deliverable\_Quality\_Standard\_r5.pdf

[Open the file](inputs/PMO-STD-04_Client_Deliverable_Quality_Standard_r5.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PMO-STD-04, Revision 5
Internal  |  Page 1
PMO-STD-04
Client Deliverable Quality Standard
Yahara Utility Data Cooperative, Project Management Office
Revision 5, effective January 12, 2026. Owner: Kathryn Reid, Director, PMO
This standard applies to every document sent to a member cooperative as a contract deliverable.
1. File and version
1.1 File name: [client]_[SOW number]_[deliverable ID]_[short title, words joined by
hyphens]_v[version]. Example:
KREC_SOW-2025-118_D-05_Data-Conversion-Results_v1.0.docx. The transmittal form uses the
same pattern, with "Transmittal" as the short title.
1.2 Drafts are 0.1, 0.2 and so on. The first issue to the client is 1.0. Corrections after issue are 1.1,
1.2. A resubmission after rejection is 2.0.
1.3 The date on the cover is the date of submission.
2. Document control
2.1 Use the PMO template for the deliverable type. Keep its section order and styles. Remove all
guidance text.
2.2 Complete the document control and revision history tables. Leave review and release dates blank
until the people named have acted.
2.3 The header carries the client, the deliverable ID and the title. The footer carries the version and
the page number.
3. Figures
3.1 Every figure must agree with the source record. Name the source and its date under the table or in
the text.
3.2 A figure that appears in more than one place must be the same in each place. Table totals must
add.
3.3 Pass and completion rates: one decimal place. Billing variances: dollars and cents, and
percentages to two decimal places. Show the counts behind every rate at least once.
3.4 Report a target that was missed as missed. Put the explanation beside it.
3.5 Defects closed as Duplicate or Not a Defect are left out of defect counts. State how many were left
out.
4. Wording
4.1 Write for the sponsor. Describe a defect by its effect on the co-op's work, not by its cause in the
code.
4.2 Spell out each abbreviation where it first appears.
4.3 Write dates in text as April 17, 2026. Tables may use 04/17/2026.
5. Member privacy
5.1 No member names, account numbers, addresses or phone numbers may appear in a deliverable.
Refer to the test case or defect ID instead. Names of project staff are allowed.

--- page 2 of 2 ---
PMO-STD-04, Revision 5
Internal  |  Page 2
6. Layout
6.1 Number and caption every table, with the caption above. Refer to each body table in the text.
6.2 Repeat the header row when a table runs past one page. Do not let a row split across pages.
6.3 Update the table of contents before issue.
6.4 Do not use color alone to show status.
7. Check, review and release
7.1 Author check. The author completes Part B of form PMO-FRM-04A against the finished
document. Each line gets Yes, No or N/A, and the place in the document where the reviewer can
confirm it.
7.2 Peer review. A quality coordinator who did not write the document completes Part D.
7.3 Release. The Director, PMO signs Part E. Nothing goes to the client before that.
7.4 An exit or acceptance criterion that was not met goes in Part C, with the conditions agreed with the
client.
Revision history
Rev
Date
Change
3
March 4, 2024
Added member privacy section
4
February 10, 2025
Added Part C for exceptions
5
January 12, 2026
Set decimal places for rates and variances; duplicate defects left out of
counts
```

## PMO-TPL-07\_Test\_Results\_Report\_Template.docx

[Open the file](inputs/PMO-TPL-07_Test_Results_Report_Template.docx) · Word document, 39 KB

**Yahara Utility Data Cooperative**

\[Deliverable ID\]: \[Deliverable title\]

\[Project name\]

| **Prepared for**      | \[Client name, sponsor and title\]              |
|-----------------------|-------------------------------------------------|
| **Statement of work** | \[SOW number\]                                  |
| **Version**           | \[x.x\]                                         |
| **Date**              | \[Date of submission\]                          |
| **Status**            | \[Draft / Submitted for acceptance / Accepted\] |

Table 1. \[Caption above the table\]

**Document control**

| **Role**         | **Name and title**      | **Date** |
|------------------|-------------------------|----------|
| Prepared by      | \[Project manager\]     |          |
| Peer reviewed by | \[Quality coordinator\] |          |
| Released by      | \[Director, PMO\]       |          |

**Revision history**

| **Version** | **Date** | **Description** | **Author** |
|-------------|----------|-----------------|------------|
| \[x.x\]     | \[Date\] | \[Description\] | \[Name\]   |

**Contents**

\[Right-click and choose Update Field\]

#### Summary and Recommendation

\[One page at most. Say whether testing met the exit criteria, give the few figures the sponsor needs, name anything that was missed, and say what we recommend.\]

#### Scope and Approach

##### What was tested

\[Functional areas, number of test cases and requirements. List anything withdrawn or deferred with its change request.\]

##### How testing was done

\[Cycles, dates, builds, testers, sources used for this report.\]

#### Test Results

\[Final and first-run results by functional area, with a total row. Say what stands out.\]

| **\[Column\]** | **\[Column\]** | **\[Column\]** | **\[Column\]** |
|----------------|----------------|----------------|----------------|
|                |                |                |                |
| Total          |                |                |                |

Source: \[record and date\]

#### Exit Criteria

\[One row for each criterion in the statement of work: target, actual, Met or Not Met.\]

#### Defects

##### Defects by severity

\[Total, closed and open for each severity.\]

##### Open defects

\[Severity, effect, workaround, owner, fix date and retest date.\]

#### Parallel Bill Comparison

\[Billing system projects only. Delete for other projects.\]

#### Exceptions and Conditions for Acceptance

\[Each criterion that was not met and each condition agreed with the client: closing action, owner, date.\]

#### Requirements Coverage

\[Every in-scope requirement, its test cases and its verification status.\]

#### Test Case Results

\[Every in-scope test case and its final result.\]

## SOW-2025-118\_Exhibit\_B\_Deliverables.pdf

[Open the file](inputs/SOW-2025-118_Exhibit_B_Deliverables.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
SOW-2025-118, Exhibit B
KREC / YUDC  |  Page 1
EXHIBIT B
DELIVERABLES AND ACCEPTANCE
Statement of Work SOW-2025-118, under Master Services Agreement MSA-2019-07
Contractor: Yahara Utility Data Cooperative ("YUDC"), 2410 Pankratz Street, Madison, WI 53704
Cooperative: Kickapoo Ridge Electric Cooperative ("KREC"), 815 Decker Street, Viroqua, WI 54665
Project: Customer Information System (CIS) Replacement
SOW effective date: September 22, 2025
1. Deliverables and milestone payments
ID
Deliverable
Due
Milestone
payment
D-01
Project Management Plan
October 17, 2025
$21,500
D-02
Requirements Specification
November 14, 2025
$38,200
D-03
Requirements Traceability Matrix
November 14, 2025
With D-02
D-04
Configured System, Phase 1
January 30, 2026
$112,000
D-05
Data Conversion Results Report
February 27, 2026
$54,300
D-06
UAT Plan and Test Cases
March 6, 2026
$17,900
D-07
User Acceptance Testing (UAT) Results Report
April 17, 2026
$48,600
D-08
Training Materials and Delivery
May 15, 2026
$26,400
D-09
Go-Live Readiness Assessment
May 20, 2026
$19,800
D-10
Post-Go-Live Support and Closeout Report
July 31, 2026
$40,300
Planned go-live is June 1, 2026. Payment for a milestone is invoiced when the Cooperative accepts the
deliverable, with or without conditions.
2. D-07, UAT Results Report
2.1 Purpose. D-07 records what was tested, the results, and whether the exit criteria in section 3 were met.
Acceptance of D-07 does not authorize go-live. That decision is made under D-09.
2.2 Required content. D-07 shall include:
(a) A summary with the overall result and the Contractor's recommendation.
(b) The scope of testing, including anything withdrawn or deferred and the change request that authorized it; the
test dates, cycles and builds; and who tested.
(c) For each functional area and in total: in-scope test cases, final results (Pass, Fail, Blocked), first-run pass rate
and final pass rate.
(d) Each exit criterion with its target, the actual result, and Met or Not Met.
(e) Defect counts by severity, showing total, closed and open.
(f) For each open defect: severity, effect on the Cooperative, workaround, owner and date of the fix.
(g) The parallel bill comparison by billing cycle and in total, with the cause of each material difference.
(h) Any exception or condition for acceptance, with the closing action, owner and date.
(i) Appendix: every in-scope requirement with its test cases and verification status.

--- page 2 of 3 ---
SOW-2025-118, Exhibit B
KREC / YUDC  |  Page 2
(j) Appendix: every in-scope test case with its number of runs, the date of its final run, its final result, and any
open defect.
2.3 Definitions.
Term
Meaning
In-scope test case
A test case in the test tool with the state Active.
First-run result
The first run of a case that ended in Pass or Fail.
Final result
The result of the most recent run.
Pass rate
Cases with a Pass result divided by all in-scope test cases. The same base is used for first-run
and final rates.
Executed
The final result is Pass or Fail. A case whose final result is Blocked is not executed.
Verification status
Verified: every linked test case has a final result of Pass. Partially Verified: at least one Pass,
but not all. Not Verified: no Pass.
2.4 Severity
Severity
Meaning
1 Critical
A core function stops or produces wrong money or data, with no workaround.
2 High
An important function gives a wrong result. It can be worked around with effort.
3 Medium
A function is impaired. A simple workaround exists or use is limited.
4 Low
Cosmetic. No effect on function or data.
3. UAT exit criteria
No.
Criterion
Target
EC-1
In-scope test cases executed
100%
EC-2
Final pass rate
95.0% or higher
EC-3
Open Severity 1 defects
None
EC-4
Open Severity 2 defects
Each has a workaround accepted by the
Cooperative, and a fix delivered for retest at
least 10 business days before planned go-live
EC-5
In-scope requirements with at least one test case whose final
result is Pass
100%
EC-6
Parallel bill comparison: net difference, new CIS against
legacy, as a percentage of legacy billed
Within 0.10% in total, and within 0.25% for
each billing cycle
4. Submission with an exception
If an exit criterion is not met, the Contractor may submit D-07 with a written exception, if the Cooperative has
agreed to it beforehand. The exception states the criterion, the actual result, the reason, the closing action, the
owner and the date. The Cooperative may then accept D-07 with conditions.
5. Submission and acceptance
5.1 The Contractor submits each deliverable with a signed transmittal form to the Cooperative's Project Sponsor,
Abigail Whitfield, Chief Financial Officer.

--- page 3 of 3 ---
SOW-2025-118, Exhibit B
KREC / YUDC  |  Page 3
5.2 The Cooperative has ten (10) business days to accept, accept with conditions, or reject the deliverable in
writing. The first business day after receipt is day one. Federal holidays and Good Friday are not business days.
5.3 A rejection lists each deficiency against this Exhibit. The Contractor corrects and resubmits within five (5)
business days.
```

## UAT\_Closeout\_Notes\_2026-04-13.eml

[Open the file](inputs/UAT_Closeout_Notes_2026-04-13.eml) · email, 3 KB

```
From: Svetlana Jimenez <sjimenez@yaharautility.example>
To: Minh Austin <maustin@yaharautility.example>
Cc: Kathryn Reid <kreid@yaharautility.example>, Igor Little <ilittle@yaharautility.example>, Abigail Whitfield <awhitfield@kickapooridge.example>, Leilani Delgado <ldelgado@kickapooridge.example>, Grace Fernandez <gfernandez@kickapooridge.example>, Michelle Chavez <mchavez@kickapooridge.example>
Date: Mon, 13 Apr 2026 16:22:00 -0500
Subject: KREC UAT closeout meeting, April 13 - notes and open items

All,

Notes from today's UAT closeout, 1:00-2:10 p.m. by video.

ATTENDED

KREC: Abigail Whitfield (Chief Financial Officer, sponsor), Leilani Delgado
(Member Services Manager), Grace Fernandez (Billing Supervisor), Michelle
Chavez (Metering and Operations Coordinator)
YUDC: Kathryn Reid (Director, PMO), Minh Austin (Project Manager), Igor
Little (Development Lead), Svetlana Jimenez (Test Lead)

The test tool export and the defect log I pulled at 8:05
this morning are final. Nothing has been run or changed since Friday.

OPEN DEFECTS

DEF-022 (TC-CAP-002), margin allocation and prior owners
  Workaround: run the ownership-change query before the allocation, then key
  the prior owner's share by hand. Grace expects about 85 accounts a year.
  The 2025 allocation is not scheduled until August 2026.
  Grace and Abigail accepted the workaround.
  Fix in build 4.3.0. Grace retests May 12.

DEF-009 (TC-MTR-008), voltage events dropped on import
  Workaround: export the AMI event file without the device note column. Load
  it as usual. Michelle tried this last week and all 48 events came in.
  Fix in build 4.3.0. Michelle retests May 12.

DEF-019 (TC-SVC-008), reassigned order stays on first crew's tablet
  Workaround: dispatch calls the first crew, who sign out and back in.
  Fix in build 4.3.0. Michelle retests May 13.

DEF-016 (TC-POR-002), chart legend on small phones
  Workaround: turn the phone sideways. Fix in build 4.3.2. Leilani will
  check it after release.

DEF-027 (TC-GLR-004), UTC time in report footer
  No workaround needed, the report figures are right. Fix in build 4.3.2.
  Grace will check it after release.

Igor owns all five fixes. Build 4.3.0 goes to the UAT environment Friday,
May 8. Build 4.3.2 is planned for Friday, June 26, after go-live. Abigail is
fine with the two cosmetic items going live as they are.

BLOCKED TEST

TC-PAY-013, live lockbox file. Bad Axe Valley Bank has still not sent the test
file. The bank has now committed to April 28. Grace will run the case on
May 5. The import itself passed on the bank's published sample format
(TC-PAY-006), so we expect no surprises. If the live file is late or fails,
Grace's team will key lockbox payments from the bank's daily remittance
report, as they do today when the file is down.

DECISIONS

1. Abigail agreed that D-07 can be submitted on April 17 with TC-PAY-013 not
   yet run. It goes in as a written exception under Exhibit B, section 4.
2. Conditions she wants on the acceptance: TC-PAY-013 run and passed, and
   TC-CAP-002, TC-MTR-008 and TC-SVC-008 retested and passed on 4.3.0.
   All four by May 15.
3. Minh will issue an addendum to D-07 by May 15 with those four results.
4. Go-live stays June 1. That decision belongs to D-09, not D-07.

Svetlana

Svetlana Jimenez
Test Lead, Yahara Utility Data Cooperative
```
