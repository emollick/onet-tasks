# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvida SOW UFT-2206.pdf

[Open the file](inputs/Corvida%20SOW%20UFT-2206.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Corvida Systems, Inc.  |  SOW UFT-2206  |  Confidential
Page 1
Statement of Work
Corvida Tissue Cloud: implementation services for Upper Falls Tissue Services, Inc.
SOW UFT-2206 under Master Subscription Agreement CMA-1187. Effective June 12, 2026
1. Background
Upper Falls Tissue Services, Inc. ("Customer") recovers, processes, stores and distributes musculoskeletal,
skin and ocular tissue from five locations in New York State. Corvida Systems, Inc. ("Corvida") will implement
Corvida Tissue Cloud release 11.4 to replace Customer's DonorPath 6.2 system. This SOW sets out what
Corvida will deliver, what Customer will do, and how the work will be accepted and paid for.
The services are provided for a fixed fee. Corvida is not responsible for work not listed in Section 2.
2. Deliverables
ID
Deliverable
Form
Milestone
C-01
Kickoff and configuration workbook
Workbook, signed by both parties
P1
C-02
Provisioned tenants: Sandbox, Validation,
Production
Tenant hand-over record for each
P2
C-03
Configured modules: Referral, Recovery,
Donor Eligibility, Processing, Inventory,
Distribution
Configuration promoted to all three tenants
P2
C-04
ISBT 128 label templates
Up to eight templates
P2
C-05
Standard report pack
22 reports (Exhibit C)
P2
C-06
Structured data load: trial, mock, final
Load log and exception file for each cycle
P3 (mock), P4
(final)
C-07
Supplier validation package
IQ and OQ protocols with executed evidence;
functional trace
P3
C-08
API credentials and endpoint guide
Credentials per tenant; PDF guide
P2
C-09
Super-user class
Two three-day sessions in Rochester, up to 12
participants each
P4
C-10
Corvida Field tablet application
Enrollment kit and form configuration (optional,
Section 8)
On delivery
C-11
Cutover support
Named engineer on call through the cutover
window
P4
C-12
Hypercare
20 business days from go-live, daily call
P5
3. Description of services
3.1 Configuration (C-01, C-03)
Corvida will lead up to fourteen remote workshops and record Customer's decisions in the configuration
workbook. Corvida will configure the six modules from the signed workbook. The Recovery module accepts
entry through a browser or through Corvida Field. The Distribution module includes a courier manifest and
packing slip, which can be sent to a carrier by scheduled SFTP.
3.2 Labels (C-04)
Corvida will build up to eight label templates from layouts approved by Customer. Further templates may be
built by Customer in Label Designer, which is part of the subscription, or by Corvida at the rate in Section 7.

--- page 2 of 4 ---
Corvida Systems, Inc.  |  SOW UFT-2206  |  Confidential
Page 2
3.3 Reports (C-05)
The standard pack is delivered as described in Exhibit C. Customer's users may build additional reports in
Report Studio.
3.4 Data load (C-06)
Corvida will load structured records for donors recovered on or after January 1, 2021, with their tissue, test
result and distribution records, from files in the Corvida load template (Exhibit B). Three cycles are included.
Each cycle produces a load log and an exception file. Correction of source data is a Customer task.
Documents, images and scanned charts are not part of the load; the Documents API described in C-08 is
available for Customer's use.
3.5 Supplier validation package (C-07)
Corvida Tissue Cloud is delivered pre-validated. After C-03 is complete, Corvida will execute its installation
qualification (IQ) and operational qualification (OQ) protocols in Customer's Validation tenant and provide the
executed evidence with a trace to the Corvida Functional Specification, release 11.4.
3.6 Training (C-09)
The class prepares super users to support their colleagues. Corvida does not provide end-user training. Class
materials may be reused inside Customer's organization.
3.7 Cutover and hypercare (C-11, C-12)
Corvida will perform the final load in a single window of 36 consecutive hours, during which the source system
must be frozen and Production is closed to users. A named engineer is on call throughout. Hypercare follows
for 20 business days.
4. Customer responsibilities
4.1   Appoint one project manager with authority to accept deliverables.
4.2   Make subject-matter staff available for workshops and decide open configuration points within five
business days.
4.3   Provide product codes, fee schedule, and hospital and surgeon lists in the master data template.
4.4   Configure Customer's identity provider for single sign-on (Exhibit A).
4.5   Define user roles and assign users to them.
4.6   Provide load files in the Corvida load template for each cycle.
4.7   Provide and manage workstations, printers, scanners, tablets and network access meeting Exhibit A.
4.8   Prepare Customer's own procedures and train end users.
4.9   Develop and operate any interface with other systems, directly or through a third party.
5. Assumptions
5.1   Customer's contact for each module attends all workshops for that module.
5.2   Sandbox is used for configuration, trial load and interface development; Validation for qualification and
mock load; Production is opened at go-live.
5.3   C-07 covers the configured modules as delivered by Corvida. Customer's procedures, labels, third-party
interfaces and migrated data are outside the package.
5.4   Corvida publishes four releases a year. Release notes and updated supplier evidence are provided under
the subscription, not this SOW.
5.5   Travel for C-09 is included. Other travel is billed at cost with prior approval.

--- page 3 of 4 ---
Corvida Systems, Inc.  |  SOW UFT-2206  |  Confidential
Page 3
6. Acceptance
Customer has five business days from delivery to accept a deliverable or to reject it in writing with reasons. A
deliverable not rejected in that time is deemed accepted. Corvida will correct a rejected deliverable and
resubmit it, and a new five-day period applies.
7. Fees
Milestone
Falls due on acceptance of
Share
Amount
P1
C-01
20%
$57,600
P2
C-02, C-03, C-04, C-05, C-08
30%
$86,400
P3
C-06 mock load, C-07
20%
$57,600
P4
C-06 final load, C-09, C-11 (go-live)
20%
$57,600
P5
C-12
10%
$28,800
Fixed fee
100%
$288,000
Additional label template: $1,150 each. Additional load cycle: $7,400. Changes to this SOW are made by
written change order signed by both parties.
8. Optional element
C-10 is priced separately at $12,600, payable on delivery, and is not part of the fixed fee. Customer may call for
C-10 by written notice at any time up to June 30, 2028 at that price. No other deliverable depends on C-10.

--- page 4 of 4 ---
Corvida Systems, Inc.  |  SOW UFT-2206  |  Confidential
Page 4
Exhibit A. Technical requirements
Item
Requirement
Browser
Current or previous major version of Edge or Chrome
Sign-on
SAML 2.0 identity provider with multi-factor authentication
Network
Outbound HTTPS (443) to three Corvida address ranges; 10 Mbps per site
Tissue label printers
ZPL II, 300 dpi or better, with built-in Ethernet. USB-only printers are not supported. Printers
used only for shipping labels are not affected.
Scanners
2D imager, keyboard-wedge mode, Data Matrix and Code 128
Tablets (Corvida Field)
iPadOS 17 or later under mobile device management
Exhibit B. Load template conventions
Files are UTF-8, pipe-delimited, one file per entity, with a header row and a control file carrying the row count.
Dates are ISO 8601. Coded fields use the Corvida code lists in the endpoint guide.
Entity
Key fields
Rule
DONOR
DONOR_ID, RECOVERY_DT
One row per donor. Duplicate donors are rejected.
RESULT
DONOR_ID, TEST_CD, RESULT_CD
TEST_CD from Corvida list TL-4.
GRAFT
DIN, PRODUCT_CD, STATUS_CD,
EXPIRY_DT
PRODUCT_CD is the ISBT 128 product description code.
STOCK
DIN, LOC_CD
Every graft in stock carries a LOC_CD that exists in the storage
location table. A graft without one is rejected. Put-away and pick
are confirmed by scanning the LOC_CD barcode at the location;
there is no keyed entry.
DISTRIB
DIN, CONSIGNEE_ID, SHIP_DT
CONSIGNEE_ID from the hospital list in master data.
USE
DIN, USE_DT, USE_TYPE
Optional. Blank where the hospital has not reported use.
Exhibit C. Standard report pack
No.
Report
No.
Report
R-01
Referrals by hospital and outcome
R-12
Inventory expiring in 90 days
R-02
Referral response time
R-13
Location contents
R-03
Recovery log
R-14
Distribution log
R-04
Donors pending eligibility
R-15
Shipments by consignee
R-05
Eligibility decisions
R-16
Returns and discards
R-06
Serology results by donor
R-17
Graft trace, donor to consignee
R-07
Culture results by donor
R-18
Graft trace, consignee to donor
R-08
Processing batch record
R-19
Recall list
R-09
Processing yield
R-20
Label print history
R-10
Grafts in quarantine
R-21
User access and audit trail
R-11
Inventory on hand
R-22
Monthly volumes
Signed for Corvida Systems, Inc.: VP Delivery, June 12, 2026      Signed for Upper Falls Tissue Services, Inc.:
Folake Pena, Chief Operating Officer, June 12, 2026
```

## DonorPath SQL Agent jobs.csv

[Open the file](inputs/DonorPath%20SQL%20Agent%20jobs.csv) · CSV table, 4 KB

| job\_name | enabled | schedule | last\_run | last\_outcome | step\_type | target | owner | description |
|---|---|---|---|---|---|---|---|---|
| DP\_BKP\_DIFF | 1 | Daily 01:00 | 2026-07-08 01:00 | Succeeded | T-SQL | \\\\ufts-bk01\\sql | dp\_svc | Differential backup |
| DP\_BKP\_FULL | 1 | Weekly Sun 01:00 | 2026-07-05 01:00 | Succeeded | T-SQL | \\\\ufts-bk01\\sql | dp\_svc | Full backup |
| DP\_BKP\_LOG | 1 | Every 15 min | 2026-07-08 08:45 | Succeeded | T-SQL | \\\\ufts-bk01\\sql | dp\_svc | Log backup |
| DP\_EXPIRE\_GRAFTS | 1 | Daily 00:05 | 2026-07-08 00:05 | Succeeded | T-SQL | local | dp\_svc | Set status to expired at expiry date |
| DP\_EXP\_INTACCT\_INV | 1 | Daily 22:00 | 2026-07-07 22:00 | Succeeded | SSIS | \\\\ufts-if01\\out\\intacct | dp\_svc | Invoice file |
| DP\_IMP\_CULT\_CANALST | 1 | Daily 07:00, 15:00 | 2026-07-08 07:00 | Succeeded | SSIS | \\\\ufts-if01\\in\\csm | dp\_svc | Culture result files |
| DP\_IMP\_INTACCT\_CUST | 1 | Daily 22:30 | 2026-07-07 22:30 | Succeeded | SSIS | \\\\ufts-if01\\in\\intacct | dp\_svc | Invoice acknowledgment, customer status |
| DP\_IMP\_SERO\_FLRL | 1 | Every 10 min | 2026-07-08 08:50 | Succeeded | SSIS | \\\\ufts-if01\\in\\flrl | dp\_svc | Serology result files |
| DP\_LBL\_QUEUE\_CLEAR | 1 | Daily 00:30 | 2026-07-08 00:30 | Succeeded | PowerShell | ufts-prn01 | dp\_svc | Clear label print queue |
| DP\_MAINT\_CHECKDB | 1 | Weekly Sun 04:00 | 2026-07-05 04:00 | Succeeded | T-SQL | local | dp\_svc | Integrity check |
| DP\_MAINT\_INDEX | 1 | Weekly Sat 23:00 | 2026-07-04 23:00 | Succeeded | T-SQL | local | dp\_svc | Index rebuild |
| DP\_MAINT\_PURGE\_LOG | 1 | Monthly day 1 | 2026-07-01 03:00 | Succeeded | T-SQL | local | dp\_svc | Trim error log over 90 days |
| DP\_MAINT\_STATS | 1 | Daily 02:30 | 2026-07-08 02:30 | Succeeded | T-SQL | local | dp\_svc | Update statistics |
| DP\_PORTAL\_VIEW\_REFRESH | 1 | Every 2 min | 2026-07-08 08:56 | Succeeded | T-SQL | local | dp\_svc | Refresh order status view |
| DP\_QUAR\_CRYO\_SWEEP | 1 | Every 5 min | 2026-07-08 08:55 | Succeeded | T-SQL | local | dp\_svc | Apply CryoWatch holds to grafts |
| DP\_REF\_ADT\_LISTENER\_CHK | 1 | Every 5 min | 2026-07-08 08:55 | Succeeded | PowerShell | ufts-if01 | dp\_svc | Restart ADT listener if stopped |
| DP\_REG\_LOOKUP\_RETRY | 1 | Every 5 min | 2026-07-08 08:55 | Succeeded | PowerShell | registry gateway | dp\_svc | Retry failed registry queries |
| DP\_RPT\_BACKORD | 1 | Weekdays 07:30 | 2026-07-08 07:30 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Tissue request back-orders to distribution |
| DP\_RPT\_CARTEMP | 1 | Weekly Tue 06:15 | 2026-07-07 06:15 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Carrier temperature exceptions |
| DP\_RPT\_EXPIRY | 1 | Weekly Mon 06:00 | 2026-07-06 06:00 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Inventory expiring in 90 days |
| DP\_RPT\_FAMTASK | 1 | Daily 08:00 | 2026-07-08 08:00 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Open family contact tasks |
| DP\_RPT\_MDQUEUE | 1 | Daily 06:30 | 2026-07-08 06:30 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Medical director review queue |
| DP\_RPT\_MONTHVOL | 1 | Monthly day 2 | 2026-07-02 06:00 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Monthly volumes to COO |
| DP\_RPT\_QUAR | 1 | Daily 06:45 | 2026-07-08 06:45 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Grafts in quarantine to QA |
| DP\_RPT\_REFRESP | 1 | Weekly Mon 06:15 | 2026-07-06 06:15 | Succeeded | SSRS | mail.upperfallstissue.org | dp\_svc | E-mail Referral response time |
| DP\_SCAN\_PATHCHK | 1 | Weekly Sun 05:00 | 2026-07-05 05:00 | Succeeded | PowerShell | \\\\ufts-fs02\\charts | dp\_svc | Check that chart scan paths in DonorPath open |
| DP\_TEST\_JK | 0 | None | 2019-04-11 14:02 | Failed | T-SQL | local | jk\_contract | test |
| DP\_USER\_SYNC\_AD | 1 | Daily 04:30 | 2026-07-08 04:30 | Succeeded | PowerShell | ufts-dc01 | dp\_svc | Disable leavers |
| DP\_XFR\_CAR\_MANIFEST | 1 | Weekdays 16:30 | 2026-07-07 16:30 | Succeeded | SSIS | sftp://ftp.empirecourier.com/ufts | dp\_svc | Courier manifest, next-day shipments |
| DP\_XFR\_CORNSTAT | 0 | Monthly day 3 | 2024-03-03 05:00 | Succeeded | SSIS | \\\\ufts-if01\\out\\stat | dp\_svc | Cornea statistics. Now entered on the association's web page |
| DP\_XFR\_LPH\_IMPTRC | 1 | Daily 03:15 | 2026-07-08 03:15 | Succeeded | SSIS | sftp://xfer.lakeplainshealth.org/tissue/in | dp\_svc | Grafts shipped to LPH hospitals, for their implant log |
| DP\_XFR\_ME\_WKLY | 1 | Weekly Mon 05:00 | 2026-07-06 05:00 | Succeeded | SSIS | sftp://transfer.meoffice-roc.org/ufts | dp\_svc | Case disposition by ME number |
| DP\_XFR\_OLDLAB\_ACK | 0 | Hourly | 2022-09-30 23:00 | Succeeded | SSIS | ftp://10.20.4.11 | dp\_svc | Acknowledgments to former laboratory |
| DP\_XFR\_SKINAVAIL | 1 | Daily 06:00 | 2026-07-08 06:00 | Failed | SSIS | sftp://burnnet.local/avail | dp\_svc | Skin on hand for burn program. Program closed Nov 2023, host gone |
| DP\_XFR\_VALVE\_INV | 0 | Weekly Fri | 2022-12-02 18:00 | Succeeded | SSIS | sftp://partners.local | dp\_svc | Valve consignment list. Line discontinued |

## DonorPath record counts.csv

[Open the file](inputs/DonorPath%20record%20counts.csv) · CSV table, 1 KB

| recovery\_year | donors | grafts | grafts\_distributed | grafts\_with\_use\_date\_reported | scan\_files\_fs02 | scan\_gb |
|---|---|---|---|---|---|---|
| 2009 | 541 | 6678 | 5803 | 3299 | 15428 | 13.6 |
| 2010 | 571 | 6431 | 5325 | 2936 | 15774 | 13.0 |
| 2011 | 623 | 7921 | 6663 | 4340 | 18293 | 16.6 |
| 2012 | 678 | 8624 | 7268 | 4082 | 20588 | 18.7 |
| 2013 | 706 | 8154 | 6977 | 4494 | 19824 | 16.6 |
| 2014 | 725 | 8291 | 7161 | 5049 | 19676 | 18.2 |
| 2015 | 767 | 8752 | 7468 | 4335 | 21107 | 17.6 |
| 2016 | 828 | 9725 | 8007 | 5266 | 25060 | 20.3 |
| 2017 | 846 | 10796 | 9410 | 6221 | 25699 | 22.3 |
| 2018 | 878 | 10547 | 8996 | 5600 | 26522 | 24.2 |
| 2019 | 904 | 10588 | 9019 | 6106 | 26880 | 23.6 |
| 2020 | 955 | 11990 | 10648 | 7113 | 26846 | 23.4 |
| 2021 | 971 | 11351 | 9319 | 6248 | 31410 | 27.1 |
| 2022 | 1043 | 12328 | 10923 | 6992 | 32634 | 27.3 |
| 2023 | 1070 | 12784 | 11232 | 7267 | 31863 | 26.7 |
| 2024 | 1112 | 14315 | 12415 | 7769 | 33520 | 28.6 |
| 2025 | 1164 | 14919 | 11015 | 4321 | 39050 | 34.0 |
| 2026 | 582 | 6866 | 2535 | 903 | 18935 | 17.4 |

## DonorPath systems inventory.xlsx

[Open the file](inputs/DonorPath%20systems%20inventory.xlsx) · Excel workbook, 17 KB

**Sheet: Interfaces**

| DonorPath interface inventory, March 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| L. Russell, March 19, 2026 |   |   |   |   |   |   |   |
| Ref | Interface | Other system / party | Direction | Present method | Frequency | Business owner | Comment |
| IF-01 | Serology results | Finger Lakes Reference Laboratory | In | HL7 file drop | About 6 batches a day | B. Ellis | Holds donor release until received |
| IF-02 | Culture results | Canal Street Microbiology | In | HL7 file drop | 2 a day | W. Tidwell |   |
| IF-03 | Distribution invoices | Sage Intacct | Out | CSV import | Nightly | R. Gutierrez |   |
| IF-04 | Hospital order portal | orders.upperfallstissue.org | Both | Portal reads and writes the DonorPath database directly | Live | W. Tidwell | Every page opens a DonorPath table or view. 11 hospitals |
| IF-05 | Hospital death referrals | Hospital ADT feeds, web form | In | HL7 and web form | Live, 24 hours | S. Aguilar |   |
| IF-06 | Donor registry lookup | State donor registry | Both | Web query | Each referral | S. Aguilar |   |
| IF-07 | Freezer alarms | CryoWatch temperature monitor | In | CryoWatch writes to the DonorPath quarantine table | On alarm | W. Tidwell | An out-of-range alarm puts every graft in the unit on hold until QA clears it |

**Sheet: Labels**

| Graft label formats |   |   |   |   |   |
|---|---|---|---|---|---|
| From print history, June 25, 2026 |   |   |   |   |   |
| Format | Graft type | Size | Printed, last 12 months | Last printed | Status |
| LBL-01 | Freeze-dried bone, jar | 2 x 1 | 6120 | 2026-06-24 | In use |
| LBL-02 | Frozen bone, pouch | 4 x 3 | 2480 | 2026-06-23 | In use |
| LBL-03 | Demineralized bone, syringe | 1.5 x 0.5 | 1935 | 2026-06-24 | In use |
| LBL-04 | Frozen tendon, pouch | 4 x 3 | 1710 | 2026-06-22 | In use |
| LBL-05 | Skin, cryopreserved, cassette | 3 x 2 | 1288 | 2026-06-19 | In use |
| LBL-06 | Skin, cassette (old layout) | 3 x 2 | 0 | 2023-08-02 | Replaced by LBL-05 |
| LBL-07 | Cornea, viewing chamber | 2 x 0.75 | 964 | 2026-06-24 | In use |
| LBL-08 | Sclera, vial | 1 x 0.5 | 402 | 2026-06-18 | In use |
| LBL-09 | Cartilage, vial | 1.5 x 0.5 | 377 | 2026-06-15 | In use |
| LBL-10 | Heart valve, pouch | 4 x 3 | 0 | 2022-11-30 | Line discontinued 2022 |
| LBL-11 | Amnion, foil pack | 2 x 1 | 1152 | 2026-06-23 | In use |
| LBL-12 | Meniscus, pouch | 4 x 3 | 218 | 2026-06-09 | In use |
| LBL-13 | Bone, jar, export text | 2 x 1 | 0 | 2021-05-14 | Export ended 2021 |
| LBL-14 | Research tissue, not for transplant | 4 x 3 | 146 | 2026-05-28 | In use |

**Sheet: Reports**

| DonorPath reports, with Corvida equivalents |   |   |   |   |
|---|---|---|---|---|
| Run counts from the report server log, June 25, 2026. Equivalents from SOW UFT-2206, Exhibit C |   |   |   |   |
| No. | DonorPath report | Runs, Jul 2025 to Jun 2026 | Last run | Corvida standard report |
| DP-001 | Heart valve sizing summary | 0 | 2022-12-05 | None |
| DP-002 | Referrals by county | 0 | 2025-05-03 | R-01 |
| DP-003 | Location contents | 0 | 2024-11-21 | R-13 |
| DP-004 | Referral outcomes, monthly | 12 | 2026-06-18 | R-01 |
| DP-005 | Tissue request back-orders | 248 | 2026-06-05 | None |
| DP-006 | Shipments by consignee | 12 | 2026-06-23 | R-15 |
| DP-007 | Graft trace, donor to consignee | 12 | 2026-06-11 | R-17 |
| DP-008 | Label print history | 0 | 2024-03-13 | R-20 |
| DP-009 | Ocular time from death to preservation | 52 | 2026-06-07 | None |
| DP-010 | Quarantine over 30 days | 61 | 2026-06-07 | R-10 |
| DP-011 | Serology results by donor | 12 | 2026-06-08 | R-06 |
| DP-012 | Binghamton shift mileage | 0 | 2025-02-11 | None |
| DP-013 | Inventory on hand | 364 | 2026-06-14 | R-11 |
| DP-014 | Recall list | 4 | 2026-06-21 | R-19 |
| DP-015 | Returns by hospital | 0 | 2024-01-27 | R-16 |
| DP-016 | Donors pending eligibility | 52 | 2026-06-24 | R-04 |
| DP-017 | Freezer 9 move list | 0 | 2024-04-30 | None |
| DP-018 | Referrals by hospital and outcome | 12 | 2026-06-03 | R-01 |
| DP-019 | Distribution log | 288 | 2026-06-06 | R-14 |
| DP-020 | Export certificates issued | 0 | 2021-06-02 | None |
| DP-021 | User access and audit trail | 24 | 2026-06-24 | R-21 |
| DP-022 | Culture results by donor | 24 | 2026-06-21 | R-07 |
| DP-023 | Recovery log | 12 | 2026-06-10 | R-03 |
| DP-024 | Overtime by call-out | 0 | 2025-05-30 | None |
| DP-025 | Graft trace, consignee to donor | 12 | 2026-06-13 | R-18 |
| DP-026 | Carrier temperature exceptions | 88 | 2026-06-07 | None |
| DP-027 | Referral response time | 54 | 2026-06-11 | R-02 |
| DP-028 | Shipments by day | 251 | 2026-06-07 | R-14 |
| DP-029 | Grafts in quarantine | 371 | 2026-06-25 | R-10 |
| DP-030 | FDA establishment listing, tissue types | 1 | 2025-11-18 | None |
| DP-031 | Processing yield | 0 | 2024-11-03 | R-09 |
| DP-032 | Open family contact tasks | 412 | 2026-06-09 | None |
| DP-033 | Bone stock expiring | 0 | 2025-03-18 | R-12 |
| DP-034 | Monthly volumes | 19 | 2026-06-01 | R-22 |
| DP-035 | Medical director review queue | 368 | 2026-06-19 | None |
| DP-036 | Processing batch record | 24 | 2026-06-22 | R-08 |
| DP-037 | Eligibility decisions | 12 | 2026-06-18 | R-05 |
| DP-038 | Recovery team call-outs by county | 96 | 2026-06-09 | None |
| DP-039 | Serology late results | 52 | 2026-06-05 | R-06 |
| DP-040 | Returns and discards | 118 | 2026-06-04 | R-16 |
| DP-041 | Donors awaiting medical director | 12 | 2026-06-23 | R-04 |
| DP-042 | Inventory expiring in 90 days | 57 | 2026-06-07 | R-12 |
| DP-043 | Batch yields by week | 0 | 2025-02-16 | R-09 |
| DP-044 | Stock by freezer | 61 | 2026-06-05 | R-13 |
| DP-045 | Hospital referral compliance letter list | 12 | 2026-06-05 | None |
| DP-046 | Skin meshing yield by technician | 51 | 2026-06-07 | None |

**Sheet: Devices**

| Label printers, scanners, shared workstations |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| R. Kelley's team, walk-round June 2026 |   |   |   |   |   |   |   |   |
| Asset tag | Site | Room | Type | Model | Print dpi | Connection | Use | Acquired |
| UF-2207 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2017-09-08 |
| UF-2222 | SYR | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2020-06-19 |
| UF-2114 | ROC | Labeling room | Label printer | Zebra ZT230 | 203 | Ethernet | Tissue label | 2024-06-26 |
| UF-2139 | BUF | Recovery suite | Label printer | Zebra ZT230 | 203 | Ethernet | Tissue label | 2023-05-04 |
| UF-2154 | BGM | Recovery suite | Label printer | Zebra GX420d | 203 | USB | Tissue label | 2019-12-05 |
| UF-2107 | ROC | Labeling room | Label printer | Zebra ZT411 | 300 | Ethernet | Tissue label | 2019-02-14 |
| UF-2208 | BUF | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2016-07-05 |
| UF-2130 | ROC | Shipping dock | Label printer | Zebra ZT230 | 203 | Ethernet | Shipping label | 2025-08-12 |
| UF-2215 | BUF | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2021-07-16 |
| UF-2225 | SYR | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2022-01-08 |
| UF-2109 | ROC | Labeling room | Label printer | Zebra ZT411 | 300 | Ethernet | Tissue label | 2023-10-15 |
| UF-2249 | ROC | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2025-02-17 |
| UF-2118 | ROC | Labeling room | Label printer | Zebra ZD420 | 300 | USB | Tissue label | 2025-05-02 |
| UF-2143 | BUF | Back office | Label printer | Zebra GX420d | 203 | USB | Shipping label | 2021-06-15 |
| UF-2242 | ALB | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2022-09-08 |
| UF-2256 | ROC | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2018-06-03 |
| UF-2101 | ROC | Labeling room | Label printer | Zebra ZT411 | 300 | Ethernet | Tissue label | 2024-09-11 |
| UF-2211 | BUF | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2016-06-20 |
| UF-2174 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2025-12-07 |
| UF-2119 | ROC | Ocular lab | Label printer | Zebra ZD621 | 300 | Ethernet | Tissue label | 2020-06-23 |
| UF-2253 | ROC | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2017-09-14 |
| UF-2182 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2018-02-22 |
| UF-2229 | SYR | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2018-05-07 |
| UF-2201 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2018-12-06 |
| UF-2163 | ALB | Specimen bench | Label printer | Zebra ZT230 | 203 | Ethernet | Tissue label | 2023-11-10 |
| UF-2137 | BUF | Recovery suite | Label printer | Zebra ZD621 | 300 | Ethernet | Tissue label | 2023-10-09 |
| UF-2111 | ROC | Labeling room | Label printer | Zebra ZT230 | 203 | Ethernet | Tissue label | 2025-04-20 |
| UF-2268 | SYR | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2022-01-21 |
| UF-2230 | SYR | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2023-11-28 |
| UF-2247 | ALB | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2020-04-14 |
| UF-2188 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2016-03-27 |
| UF-2274 | BGM | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2023-01-24 |
| UF-2169 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2020-07-25 |
| UF-2153 | SYR | Back office | Label printer | Zebra ZT230 | 203 | Ethernet | Shipping label | 2025-08-14 |
| UF-2192 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2024-05-09 |
| UF-2236 | BGM | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2022-05-16 |
| UF-2219 | SYR | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2016-07-01 |
| UF-2202 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2020-02-10 |
| UF-2193 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2017-05-28 |
| UF-2204 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2018-10-15 |
| UF-2105 | ROC | Labeling room | Label printer | Zebra ZT411 | 300 | Ethernet | Tissue label | 2017-01-07 |
| UF-2121 | ROC | Ocular lab | Label printer | Zebra ZD420 | 300 | USB | Tissue label | 2018-11-07 |
| UF-2158 | ALB | Recovery suite | Label printer | Zebra ZD621 | 300 | Ethernet | Tissue label | 2017-04-04 |
| UF-2162 | ALB | Recovery suite | Label printer | Zebra GX420d | 203 | USB | Tissue label | 2017-09-22 |
| UF-2266 | BUF | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2021-03-19 |
| UF-2185 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2023-10-18 |
| UF-2133 | ROC | Recovery suite | Label printer | Zebra ZD621 | 300 | Ethernet | Tissue label | 2025-07-16 |
| UF-2270 | SYR | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2025-01-06 |
| UF-2148 | SYR | Recovery suite | Label printer | Zebra ZD621 | 300 | Ethernet | Tissue label | 2021-08-08 |
| UF-2248 | ALB | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2019-12-22 |
| UF-2165 | ALB | Back office | Label printer | Zebra GX420d | 203 | USB | Shipping label | 2025-05-18 |
| UF-2264 | BUF | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2021-11-19 |
| UF-2278 | ALB | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2022-12-23 |
| UF-2172 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2022-06-25 |
| UF-2178 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2024-11-19 |
| UF-2260 | ROC | Various | Workstation | Dell OptiPlex 7010 |   | Ethernet | Shared | 2025-01-22 |
| UF-2198 | ROC | Various | Scanner | Zebra DS2278 |   | Bluetooth | 2D imager | 2018-05-27 |

… (19 more rows in the original file)

**Sheet: Storage**

| Storage units, Rochester |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| W. Tidwell, June 12, 2026 |   |   |   |   |   |   |
| Unit | Room | Type | Shelves | Bins | How locations are marked | Sample entry in DonorPath |
| FRZ-01 | Cold room A | -80 C | 5 | 40 | Typed tag | F1 sh3 |
| FRZ-02 | Cold room A | -80 C | 5 | 40 | None on bins | frz 2 top left |
| FRZ-03 | Cold room B | -80 C | 5 | 30 | None on bins | unit 3 back |
| FRZ-04 | Cold room B | -80 C | 5 | 20 | Typed tag | F4 sh3 |
| FRZ-05 | Cold room B | -80 C | 5 | 30 | Typed tag | Freezer 5, 2nd shelf |
| FRZ-06 | Cold room A | -80 C | 5 | 20 | Typed tag | Freezer 6, 2nd shelf |
| FRZ-07 | Cold room A | -80 C | 5 | 40 | Marker on tape | Freezer 7, 2nd shelf |
| FRZ-08 | Cold room A | -80 C | 5 | 30 | Typed tag | frz 8 top left |
| FRZ-09 | Cold room A | -80 C | 5 | 20 | Marker on tape | F9 sh3 |
| FRZ-10 | Cold room B | -80 C | 5 | 20 | None on bins | F10 sh3 |
| FRZ-11 | Cold room A | -80 C | 5 | 40 | Marker on tape | F11 sh3 |
| FRZ-12 | Cold room B | -80 C | 5 | 20 | Marker on tape | unit 12 back |
| FRZ-13 | Cold room A | -80 C | 5 | 40 | Typed tag | frz 13 top left |
| FRZ-14 | Cold room B | -80 C | 5 | 30 | Typed tag | F14 sh3 |
| FRZ-15 | Cold room A | -80 C | 5 | 20 | Marker on tape | Freezer 15, 2nd shelf |
| FRZ-16 | Cold room B | -80 C | 5 | 20 | Typed tag | F16 sh3 |
| FRZ-17 | Cold room A | -80 C | 5 | 20 | Typed tag | Freezer 17, 2nd shelf |
| FRZ-18 | Cold room A | Vapor LN2 | 4 | 24 | Marker on tape | unit 18 back |
| FRZ-19 | Cold room A | Vapor LN2 | 4 | 16 | Typed tag | F19 sh3 |
| FRZ-20 | Cold room A | Vapor LN2 | 4 | 16 | Typed tag | Freezer 20, 2nd shelf |
| FRZ-21 | Cold room B | Vapor LN2 | 4 | 16 | Typed tag | frz 21 top left |
| STO-22 | Finished goods | 2-8 C | 6 | 36 | Typed tag | unit 22 back |
| STO-23 | Finished goods | 2-8 C | 6 | 48 | Marker on tape | frz 23 top left |
| STO-24 | Finished goods | 2-8 C | 6 | 24 | Typed tag | 24-b-4 |
| STO-25 | Finished goods | Ambient cabinet | 6 | 24 | Typed tag | frz 25 top left |
| STO-26 | Finished goods | Ambient cabinet | 6 | 48 | Typed tag | F26 sh3 |
| STO-27 | Finished goods | Ambient cabinet | 6 | 48 | Typed tag | frz 27 top left |
| STO-28 | Finished goods | Ambient cabinet | 6 | 24 | None on bins | F28 sh3 |

**Sheet: Daily volume**

| Records created per day |   |
|---|---|
| Average, January to May 2026, all seven days of the week |   |
| Records created in DonorPath | Average per 24 hours |
| Referrals | 71 |
| Recovery cases | 3 |
| Processing and inventory transactions | 22 |
| Distribution shipments | 16 |
| All | 112 |

## Gutierrez cost coding 2026-07-09.eml

[Open the file](inputs/Gutierrez%20cost%20coding%202026-07-09.eml) · email, 2 KB

```
From: Robert Gutierrez <rgutierrez@upperfallstissue.org>
To: Ravi Reyes <rreyes@upperfallstissue.org>
Cc: Lorraine Austin <laustin@upperfallstissue.org>
Date: Thu, 09 Jul 2026 10:42:18 -0400
Subject: PRJ-2026-014, cost coding in the WBS

Dear Ravi,

Finance will capitalize part of the DonorPath replacement, and the auditors
will test it. Payroll hours booked to Capital packages go into the month-end
entry, so the coding has to be right at the package and not at some higher
level.

I should like to see Capital and Expense as the two headings at Level 2, with
everything else beneath them, so that I can take the totals straight from the
page.

For the coding itself:

  - Corvida is a hosted service. We follow current GAAP for the cost of
    putting such a service in place. We have not adopted the 2025 update early.
  - Printers, scanners and tablets fall below our $5,000 threshold. The
    purchase is expensed, and the hours to install them follow the purchase.
  - Project management hours: code them Expense. I will make any allocation
    at year end myself.
  - Please propose a code for every package. I will go over it with the
    auditors in August, and they will ask for the reason wherever it is not
    plain.

I will also need to match Corvida's and Lakemont's invoices to the packages
that release them.

Yours sincerely,

Robert Gutierrez
Controller
Upper Falls Tissue Services, Inc.
```

## Lakemont SOW LIG-0417.pdf

[Open the file](inputs/Lakemont%20SOW%20LIG-0417.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Lakemont Integration Group, LLC  |  SOW LIG-0417
Page 1
Statement of Work LIG-0417
Interfaces and data extraction for the DonorPath Replacement Project
Lakemont Integration Group, LLC and Upper Falls Tissue Services, Inc. Dated June 22, 2026
1. Purpose
Lakemont Integration Group ("Lakemont") will build the interfaces between Corvida Tissue Cloud and the systems named
below, and will extract records from DonorPath for loading by Corvida Systems. Upper Falls Tissue Services is referred to
as "Client".
2. Deliverables
ID
Deliverable
Description
Invoice
L-01
Interface design specifications
One per interface: message, trigger, mapping, error handling
M1
L-02
Integration runtime
LinkBridge runtime installed on Client's test and production servers
M1
L-03
Six interfaces, built and unit tested
See Section 3
M2
L-04
DonorPath extraction utility
Reads the DonorPath SQL Server tables and writes Corvida load
template files, using Client's staging database and translation tables
M2
L-05
Extraction runs
Three: trial, mock, final
M3
L-06
Extraction reconciliation reports
Row counts and control totals, source to file, for each run
M3
L-07
Interface test support
Up to 80 hours during Client's end-to-end testing
M3
L-08
Cutover support
Final run and interface switch-over
M4
L-09
Runbook and knowledge transfer
Operations guide; two 2-hour sessions for Client's IT staff
M4
3. Interfaces
Client ref.
Interface
Direction
Method
IF-01
Serology results from Finger Lakes Reference Laboratory
In
HL7 v2.5.1 ORU over VPN
IF-02
Culture results from Canal Street Microbiology
In
HL7 v2.5.1 ORU over VPN
IF-03
Distribution invoices to Sage Intacct
Out
Intacct web services
IF-04
Hospital order portal, orders and status
Both
REST. Replaces the portal's direct reads of
the DonorPath database
IF-05
Hospital death referrals
In
HL7 v2.3 ADT and web form
IF-06
State donor registry lookup
Both
Web service query
4. Client responsibilities
4.1   Two Windows servers to the specification in the LinkBridge install guide; service accounts; backups.
4.2   Network connections to the laboratories and to Corvida.
4.3   Field mapping from DonorPath to the Corvida load template, and the staging database and translation tables that L-04
reads.
4.4   Correction of source data in DonorPath before each run.
4.5   Review of each specification within five business days.
4.6   End-to-end testing with the outside parties, and any validation testing.
4.7   Changes to the order portal's own pages.

--- page 2 of 2 ---
Lakemont Integration Group, LLC  |  SOW LIG-0417
Page 2
5. Scope and assumptions
5.1   Lakemont's work on interfaces is limited to the six in Section 3.
5.2   L-04 reads tables in the DonorPath database. It does not read file shares or other stores that the database points to.
5.3   Records are selected by donor recovery date, on or after January 1, 2021.
5.4   Each run takes a single snapshot. Records created in or after the snapshot are not picked up by a later delta.
5.5   Interface development uses the Corvida Sandbox tenant and the endpoint guide (Corvida C-08).
5.6   Remote delivery. One site visit is included.
6. Acceptance and fees
Client accepts or rejects each deliverable in writing within five business days. Silence after ten business days is acceptance.
Invoice
On acceptance of
Amount
M1
L-01, L-02
$23,500
M2
L-03, L-04
$47,000
M3
L-05, L-06, L-07
$23,500
M4
L-08, L-09
$17,600
Fixed fee
$111,600
Additional one-way interface: $9,800. Other additional services: $165 per hour. Changes are by signed change order.
For Lakemont Integration Group, LLC: Managing Partner, June 22, 2026
For Upper Falls Tissue Services, Inc.: Folake Pena, Chief Operating Officer, June 22, 2026
```

## Lead estimates first pass 2026-06-18.xlsx

[Open the file](inputs/Lead%20estimates%20first%20pass%202026-06-18.xlsx) · Excel workbook, 19 KB

**Sheet: Project office**

| Project office: R. Reyes |   |   |   |   |   |
|---|---|---|---|---|---|
| First pass, June 18, 2026 |   |   |   |   |   |
| Line | Work | Weeks | Hours a week | Hours | Remarks |
| PM-01 | Project coordination, weekly team meeting, Steering Committee preparation and minutes | 34 | 16 | 544 | July 2026 to end of hypercare |
| PM-02 | Upkeep of scope, schedule, issue and change logs | 34 | 4 | 136 |   |
| PM-03 | Managing the two contracts: deliverable tracking, written acceptances, invoice approval | 34 | 5 | 170 |   |
| PM-04 | Cutover plan and hour-by-hour runbook |   |   | 40 |   |
| PM-05 | Notices to hospitals, surgeons' offices, laboratories and couriers about the change |   |   | 36 |   |
| PM-06 | Go/no-go criteria and readiness review |   |   | 16 |   |
| PM-07 | Lessons learned, close-out report, handover to IT Operations |   |   | 28 |   |
| PM-08 | Kickoff, working agreements, project file set-up |   |   | 12 |   |
|   | Total hours |   |   | 982 |   |

**Sheet: Russell**

| Applications &amp; Data: L. Russell |   |   |   |   |
|---|---|---|---|---|
| June 17. Hours, my team only |   |   |   |   |
| Line | Task | Vendor ref | Hrs | Notes |
| LR-01 | Read and sign off Corvida configuration workbook | C-01 | 24 |   |
| LR-02 | Configuration workshops: Referral, Recovery |   | 40 | my team's time only |
| LR-03 | Configuration workshops: Donor Eligibility |   | 32 |   |
| LR-04 | Configuration workshops: Processing, Inventory |   | 48 |   |
| LR-05 | Configuration workshops: Distribution |   | 24 |   |
| LR-06 | User roles and permission matrix |   | 28 | about 160 named users |
| LR-07 | Corvida login with our Entra accounts, MFA groups |   | 40 |   |
| LR-08 | Master data: graft product codes, fees, hospital and surgeon lists |   | 56 |   |
| LR-09 | Check the three tenants on hand-over | C-02 | 8 |   |
| LR-10 | Check configured modules against the workbook | C-03 | 40 |   |
| LR-11 | Data conversion: staging database and code-translation tool; clean-up of donor and tissue records |   | 150 | 60 for the tool, 90 for the clean-up (duplicate donors 50, broken graft links 40) |
| LR-12 | Scripts to pull donors, grafts and distributions out of the DonorPath tables |   | 96 |   |
| LR-13 | Field mapping, DonorPath to Corvida load template |   | 64 |   |
| LR-14 | Trial load: check and defect list | C-06 | 44 |   |
| LR-15 | Mock load: check and defect list | C-06 | 36 |   |
| LR-16 | Final load: check and sign-off | C-06 | 24 |   |
| LR-17 | Review interface specifications, 6 at 5 h |   | 30 |   |
| LR-18 | Build serology and culture result links ourselves |   | 120 | only if the integrator has not signed by June 30 |
| LR-19 | End-to-end interface tests, 6 at 12 h |   | 72 |   |
| LR-20 | Regression test of Intacct 2026 R3 |   | 24 |   |
| LR-21 | Custom reports, 14 at 8 h |   | 112 | the ones Corvida has no equivalent for, per the March report list |
| LR-22 | Check the standard report pack | C-05 | 33 | 22 at 1.5 h |
| LR-23 | Management dashboards |   | 176 | data model 66, then 5 dashboards at 22 |
| LR-24 | Hospital order portal: switch to Corvida |   | 88 | page and status changes 52, testing with 3 hospitals 36 |
| LR-25 | Cutover runbook |   | 36 |   |
| LR-26 | Mock cutover, applications |   | 40 |   |
| LR-27 | Cutover weekend, applications |   | 48 |   |
| LR-28 | Donor family letters: templates and triggers |   | 64 |   |
| LR-29 | Hypercare, applications |   | 120 | 4 wks at 30 h |
| LR-30 | End-user training materials, 6 modules at 12 h |   | 72 |   |
| LR-31 | Teaching end-user classes, 18 at 3 h |   | 54 |   |
| LR-32 | User acceptance test: scripts, sessions, defect triage |   | 78 | my analysts; testers' time is with Shirley and Wanda |
| LR-33 | Put DonorPath into read-only at cutover |   | 8 |   |
| LR-34 | Service desk articles and support handover |   | 24 |   |
| LR-35 | Corvida super-user class, 3 analysts at 3 days | C-09 | 67.5 |   |
|   | Total hrs |   | 2020.5 |   |

**Sheet: Kelley**

| Infrastructure: R. Kelley |   |   |   |
|---|---|---|---|
| All in working DAYS |   |   |   |
| Ref | Item | Days | Comment |
| RK-01 | Firewall rules and network paths to Corvida, all sites | 4 |   |
| RK-02 | Interface server for the integrator's software, test and production | 5 | 2 VMs |
| RK-03 | Site readiness, Rochester | 6 | survey, wireless, workstations, sign-off |
| RK-04 | Site readiness, Buffalo | 4 | same |
| RK-05 | Site readiness, Syracuse | 4 | same |
| RK-06 | Site readiness, Binghamton | 4 | same |
| RK-07 | Site readiness, Albany | 4 | same |
| RK-08 | Single sign-on, Entra ID to Corvida (SAML), incl. MFA groups | 5 |   |
| RK-09 | Swap label printers that do not meet the Corvida specification |   | 3 h each, all sites. Count to come from the device list |
| RK-10 | Scanner profiles, built once and pushed out | 3 |   |
| RK-11 | Field tablets: buy, enroll and secure 24 | 12 | MDM profile 5 d, enroll and test 7 d |
| RK-12 | VPN tunnels to the two testing laboratories | 3 |   |
| RK-13 | Failover internet line test, Referral Center | 2 |   |
| RK-14 | Retire DonorPath servers, wipe and dispose | 4 |   |
| RK-15 | Call distribution upgrade on the phone system | 3 |   |
| RK-16 | Mock cutover, infrastructure | 2 |   |
| RK-17 | Cutover weekend, infrastructure | 3 |   |
| RK-18 | Hypercare, infrastructure and service desk | 12 | 4 wks at 3 d |
| RK-19 | Final DonorPath backup and test restore | 2 |   |
| RK-20 | Monitoring and alerts on the interface server | 2 |   |
|   | Days, not counting RK-09 | 84 |   |

**Sheet: Aguilar**

| Donor Services: S. Aguilar |   |   |   |   |   |
|---|---|---|---|---|---|
| Referral Center and recovery teams. 6/18 |   |   |   |   |   |
| No. | Activity | People | Hours each | Total hours | Remarks |
| SA-01 | Configuration decisions, Referral and Recovery | 3 | 14 | 42 |   |
| SA-02 | Call-taker screening script reworked for the new screens | 2 | 16 | 32 | script, not an SOP |
| SA-03 | Referral and recovery SOPs, 9 at 8 h | 1 | 72 | 72 |   |
| SA-04 | Training attendance, Referral Center | 38 | 6 | 228 |   |
| SA-05 | Training attendance, Buffalo | 14 | 6 | 84 |   |
| SA-06 | Training attendance, Syracuse | 16 | 6 | 96 |   |
| SA-07 | Training attendance, Binghamton | 8 | 6 | 48 |   |
| SA-08 | Training attendance, Albany | 12 | 6 | 72 |   |
| SA-09 | Training attendance, Rochester recovery team | 18 | 6 | 108 |   |
| SA-10 | Field tablets: recovery form layout, then pilot | 2 | 73 | 146 | layout 66 h in all, pilot with two teams 80 h in all |
| SA-11 | Acceptance testers | 5 | 10 | 50 |   |
| SA-12 | Mock cutover, Donor Services | 3 | 8 | 24 |   |
| SA-13 | Cutover weekend, staff checking loaded donors | 4 | 12 | 48 |   |
| SA-14 | Go-live floor support, Buffalo | 2 | 8 | 16 |   |
| SA-15 | Go-live floor support, Syracuse | 2 | 8 | 16 |   |
| SA-16 | Go-live floor support, Binghamton | 2 | 8 | 16 |   |
| SA-17 | Go-live floor support, Albany | 2 | 8 | 16 |   |
| SA-18 | Corvida super-user class, 3 days | 9 | 22.5 | 202.5 |   |
|   | Total hours |   |   | 1316.5 |   |

**Sheet: Tidwell**

| Processing &amp; Distribution: W. Tidwell |   |   |   |
|---|---|---|---|
| Returned June 16 |   |   |   |
| Line | What | Hours | Notes |
| WT-01 | Configuration decisions, Processing / Inventory / Distribution | 40 | 2 people |
| WT-02 | Label content decisions and layout sign-off | 36 |   |
| WT-03 | Label proofs: print, scan, compare | 44 |   |
| WT-04 | Change out the labeling room printers | 10 | Rochester |
| WT-05 | Processing, labeling and distribution SOPs, 10 at 8 h | 80 |   |
| WT-06 | Wall-to-wall freezer count before the final load | 45 | 3 people, 2 days each |
| WT-07 | Barcode every freezer shelf and bin | 164 | S-09. Code scheme and label run 44, cold-room labeling 60 + 60 (two crews) |
| WT-08 | Training attendance, Processing and Distribution | 276 | 46 people at 6 h |
| WT-09 | Acceptance testers | 40 | 4 people |
| WT-10 | Mock cutover, Processing | 24 |   |
| WT-11 | Cutover weekend, Processing: checking loaded grafts | 36 |   |
| WT-12 | Second-person check of shipments, first two weeks | 40 |   |
| WT-13 | Courier manifest and packing slip: set up in Corvida, then show the shipping clerks | 30 | 18 set-up, 12 showing the clerks |
| WT-14 | Corvida super-user class, 8 people at 3 days | 180 |   |
|   | Total | 1045 |   |

**Sheet: Ellis**

| Quality &amp; Regulatory: B. Ellis |   |   |   |
|---|---|---|---|
| Days. Returned June 18, 2026 |   |   |   |
| Line | Task | Days | Notes |
| BE-01 | Validation plan and risk assessment | 5 |   |
| BE-02 | User requirements specification and trace matrix | 8 |   |
| BE-03 | Installation qualification: protocol and execution | 4 |   |
| BE-04 | Operational qualification: protocol and execution | 9 |   |
| BE-05 | Performance qualification protocols, by process | 10 |   |
| BE-06 | Performance qualification execution and deviations | 12 | referral to eligibility 5 d, processing to distribution 5 d, deviations 2 d |
| BE-07 | Electronic records, e-signature and audit trail assessment | 3 |   |
| BE-08 | Migrated records: independent sample check | 4 | separate from Lauren's load checks |
| BE-09 | Validation summary report and release | 3 |   |
| BE-10 | Supplier assessment, review of Corvida's test evidence | 2 |   |
| BE-11 | Write the 19 revised SOPs, all departments | 19 |   |
| BE-12 | Change control record and controlled-document set for the project | 3 |   |
| BE-13 | Re-validation of Corvida quarterly releases, first year | 8 |   |
| BE-14 | Training records and competency sign-off | 4 |   |
| BE-15 | Donor eligibility rules: check configured rules against current criteria | 5 |   |
|   | Total days | 99 |   |

## PMO-07 WBS Standard rev 3.pdf

[Open the file](inputs/PMO-07%20WBS%20Standard%20rev%203.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PMO-07 rev 3  |  Upper Falls Tissue Services, Inc.  |  Internal use
Page 1
PMO-07 Work Breakdown Structure Standard
Upper Falls Tissue Services, Inc. Information Technology, Project Management Office
Revision 3, effective February 2, 2026. Owner: Lorraine Austin, Chief Information Officer
1. Use
This standard applies to every IT project with more than 500 internal hours. The work breakdown structure
(WBS), once approved by the Steering Committee, is the scope baseline. Hours, status and cost coding are all
kept against it.
2. Levels and numbering
2.1   Level 1 is the project. No branch goes below Level 4.
2.2   Numbers are decimal (1, 1.3, 1.3.2, 1.3.2.4) and are never reused.
2.3   The lowest element on any branch is a work package. Hours are entered on work packages only and
summed upward.
3. Work packages
3.1   A work package is 8 to 80 internal hours. Level-of-effort packages (project management, hypercare) and
class attendance may exceed 80.
3.2   Each has one accountable owner, who is a named UFTS employee. The work may be done by others.
3.3   Work performed by a vendor under a fixed fee carries no internal hours.
3.4   Each is coded Capital or Expense. A package may not be both.
3.5   Status is reported by the owner each Friday as not started, in progress or accepted.
4. WBS dictionary
Every work package has a dictionary entry with: WBS number and title; description of the work and what is left
out, where that is not obvious; the thing produced; acceptance criterion; accountable owner; performed by;
internal hours and the source of the figure; Capital or Expense; site or sites; and source reference (charter item,
contract deliverable, Committee decision or estimate line).
5. Estimates
5.1   One working day is 7.5 hours.
5.2   The lead's estimate is used where there is one. If two leads have estimated the same work, the figure from
the lead whose staff will do it is used and the other is dropped.
5.3   Every estimate line received is accounted for: carried, changed or dropped, with the reason. One line may
feed several packages, and one package may draw on several lines.
5.4   Work for which no lead has given a figure is entered at the planning rate in Appendix B and marked
"planning rate".
5.5   Contingency is held by the sponsor and is not entered in the WBS.
6. Approval
The sponsor approves the WBS on the Steering Committee's advice. After approval, packages are added or
removed only by change request (form PMO-11).

--- page 2 of 2 ---
PMO-07 rev 3  |  Upper Falls Tissue Services, Inc.  |  Internal use
Page 2
Appendix A. Site codes
Code
Site
ROC
Rochester: headquarters, Referral Center, processing, distribution, recovery
BUF
Buffalo recovery site
SYR
Syracuse recovery site
BGM
Binghamton recovery site
ALB
Albany recovery site
ALL
Work that serves every site
Appendix B. Planning rates
Internal hours, from 31 projects closed 2021 to 2025. Rates cover specification, build and test unless stated.
Ref.
Work
Rate
B-01
File export or import, scheduled, one way
30 h each
B-02
Inbound link that changes the status of records in the receiving system
56 h each
B-03
Two-way interface with an outside party
90 h each
B-04
Label template, designed in the vendor's tool, proofed and approved
10 h each
B-05
Report, built in the vendor's tool
8 h each
B-06
Bulk load of documents through an API
24 h set-up, plus 2 h per 10,000
files or part
B-07
Read-only archive of a retired application: searchable, access controlled,
retrieval tested
72 h each
B-08
Paper forms and drill for a planned outage
40 h each outage
B-09
Keying records captured on paper, with check
0.25 h per record
B-10
Virtual server, built and handed over
12 h each
B-11
Site-to-site VPN tunnel
7.5 h each
B-12
SharePoint site for a department
20 h each
B-13
Mailbox or calendar migration
0.5 h per user
B-14
Classroom session, prepared and taught
6 h each
```

## PRJ-2026-014 Project Charter v1.0.docx

[Open the file](inputs/PRJ-2026-014%20Project%20Charter%20v1.0.docx) · Word document, 39 KB

Project Charter, PRJ-2026-014, version 1.0. Approved by the Steering Committee May 14, 2026.

#### 1. Background

Upper Falls Tissue Services, Inc. (UFTS) is a nonprofit tissue bank with 214 employees. Its Referral Center in Rochester takes hospital death referrals at all hours. Recovery teams work from Rochester, Buffalo, Syracuse, Binghamton and Albany. Tissue is processed, stored and distributed from Rochester to hospitals and surgery centers across New York State.

All of this runs on DonorPath 6.2, installed on our own servers in 2009. The company that wrote it has closed. A contract programmer keeps it running under an agreement that ends March 31, 2027, and the database software beneath it passes out of extended support on July 14, 2026. The Board has approved moving to Corvida Tissue Cloud, a subscription service hosted by Corvida Systems.

#### 2. Objectives

1.  Corvida Tissue Cloud in use for every step from referral to distribution by the end of February 2027.

2.  Every donor and graft traceable in both directions throughout the change.

3.  No interruption of referral intake longer than 30 minutes.

4.  DonorPath switched off by March 31, 2027.

#### 3. Scope

The priority column tells the project manager what to raise first with the Committee if hours run short: Could before Should, and Should before Must.

| **Item** | **In scope**                                                                                                                        | **Priority** |
|----------|-------------------------------------------------------------------------------------------------------------------------------------|--------------|
| S-01     | Corvida configured for referral, recovery, donor eligibility, processing, inventory, labeling and distribution, with single sign-on | Must         |
| S-02     | Donor, tissue and distribution records moved to Corvida, including chart and consent scans                                          | Must         |
| S-03     | The seven interfaces in the March inventory                                                                                         | Must         |
| S-04     | ISBT 128 labels for every graft format in use                                                                                       | Must         |
| S-05     | Five sites ready: network, workstations, tissue label printers, scanners                                                            | Must         |
| S-06     | Hospital order portal switched to Corvida                                                                                           | Should       |
| S-07     | Field tablets for recovery teams                                                                                                    | Should       |
| S-08     | Management dashboards                                                                                                               | Should       |
| S-09     | Freezer shelves and bins barcoded                                                                                                   | Could        |
| S-10     | Procedures revised and staff trained                                                                                                | Must         |
| S-11     | Operating reports                                                                                                                   | Must         |
| S-12     | Cutover, go-live and 20 business days of hypercare                                                                                  | Must         |
| S-13     | Donor family letters produced from Corvida                                                                                          | Could        |

#### 4. Not in scope

- Sage Intacct upgrades and the accounting processes behind them.

- The telephone system and call distribution.

- The public website.

- New hardware, except where a device cannot be used with Corvida.

- Retirement of the DonorPath servers. IT Operations will do this after the project closes.

- Running Corvida after hypercare, including Corvida's quarterly releases.

#### 5. Limits

- Internal effort: 6,000 hours. This counts all UFTS staff time on the project, including training attendance. Only the Board can raise it, and the Board next meets on October 21, 2026.

- Vendor fees: as contracted. The sponsor holds a separate contingency.

- Planned go-live: the weekend of February 20, 2027.

#### 6. People

| **Name**         | **Title**                                | **Role on the project**                                                     |
|------------------|------------------------------------------|-----------------------------------------------------------------------------|
| Folake Pena      | Chief Operating Officer                  | Sponsor; chairs the Steering Committee                                      |
| Lorraine Austin  | Chief Information Officer                | Executive responsible for delivery                                          |
| Ravi Reyes       | IT Project Manager                       | Project manager; accepts deliverables for UFTS                              |
| Lauren Russell   | Manager, Applications and Data           | Configuration, data, interfaces, reports                                    |
| Reggie Kelley    | Manager, Infrastructure                  | Network, servers, identity (Entra ID), devices                              |
| Shirley Aguilar  | Director, Donor Services                 | Referral Center and all recovery teams                                      |
| Wanda Tidwell    | Manager, Processing and Distribution     | Processing, inventory, labeling, distribution                               |
| Brian Ellis      | Director, Quality and Regulatory Affairs | Controlled documents, training records, release of computer systems for use |
| Robert Gutierrez | Controller                               | Cost coding and contract payments                                           |

#### 7. Approval

Approved at the Steering Committee meeting of May 14, 2026. Signed: Folake Pena, Lorraine Austin.

## Steering Committee minutes May-June 2026.docx

[Open the file](inputs/Steering%20Committee%20minutes%20May-June%202026.docx) · Word document, 38 KB

DonorPath Replacement Project, PRJ-2026-014. Meetings of May 28, June 11 and June 25, 2026.

#### May 28, 2026

Present: Ms. Pena (chair), Ms. Austin, Ms. Aguilar, Mr. Ellis, Mr. Gutierrez, Mr. Kelley, Ms. Russell, Ms. Tidwell, Mr. Reyes. Held in the Carthage Street conference room, 2:00 to 2:55 p.m.

1\. Terms of reference. The Committee will meet every second Thursday. Four members make a quorum.

> **Decision SC-01.** Terms of reference adopted.

2\. Vendor selection. Ms. Austin reported that Corvida's contract is with counsel. Two firms bid for the interface work. Lakemont was the lower and has worked with Corvida before.

> **Decision SC-02.** Ms. Austin to conclude terms with Lakemont, not to exceed \$115,000.

3\. Go-live. Mr. Ellis asked that no go-live fall in the last two weeks of December. Ms. Aguilar said the third week of February is usually the quietest for referrals. Ms. Tidwell agreed.

> **Decision SC-03.** Plan for the weekend of February 20, 2027.

4\. Estimates. Mr. Reyes to send the leads a form. Returns due June 18.

#### June 11, 2026

Present: Ms. Pena (chair), Ms. Austin, Ms. Aguilar, Mr. Ellis, Mr. Gutierrez, Ms. Russell, Ms. Tidwell, Mr. Reyes. Apologies: Mr. Kelley. 2:00 to 3:10 p.m.

1\. Minutes of May 28 approved.

2\. Corvida statement of work. Ms. Austin took the Committee through UFT-2206. Twelve deliverables, \$288,000 fixed. The tablet application is priced separately.

> **Decision SC-04.** Ms. Pena authorized to sign UFT-2206.

3\. How much history to load. Corvida's price covers donors recovered from January 1, 2021. Loading everything back to 2009 would add about \$41,000 and a fourth load cycle. Ms. Tidwell said her staff seldom look up anything older than four years.

> **Decision SC-05.** Donors recovered on or after January 1, 2021 go to Corvida. Older records stay where they are in DonorPath.

4\. Training. Ms. Aguilar asked whether training could be done by video. Mr. Ellis prefers classes with a signed competency check. Classes of two 3-hour parts, 6 hours a person, were agreed. Ms. Russell's team will teach.

> **Decision SC-06.** Classroom training for all users of the system.

5\. Order portal. Ms. Russell noted that eleven hospitals use the portal daily. Three have agreed to help test.

#### June 25, 2026

Present: Ms. Pena (chair), Ms. Austin, Ms. Aguilar, Mr. Gutierrez, Mr. Kelley, Ms. Russell, Ms. Tidwell, Mr. Reyes. Apologies: Mr. Ellis (accreditation visit, Albany). 2:00 to 3:25 p.m.

1\. Minutes of June 11 approved. Both vendor contracts are now signed.

2\. Binghamton. Ms. Pena reported that the Binghamton lease will not be renewed. The site closes September 30, 2026. Its eight recovery staff transfer to Syracuse and will work from there.

> **Decision SC-07.** Binghamton is removed from the list of sites to be made ready. Its printers and workstations go to surplus.

3\. Reports. Ms. Russell has found that a good many DonorPath reports are no longer run by anyone.

> **Decision SC-08.** A report not run since July 1, 2025 will not be rebuilt.

4\. Donor family letters. Ms. Aguilar's team is content with the present mail-merge and would rather not change it this year.

> **Decision SC-09.** Item S-13 withdrawn from the project.

5\. Internal hours. Mr. Reyes reported that the leads' first-pass estimates come to 6,736.5 hours, before any figure for printers, against the limit of 6,000. The Committee does not wish to go to the Board. Ms. Austin pointed out that Corvida's system is delivered pre-validated and that deliverable C-07 includes executed test evidence, so that UFTS would be paying twice for the same testing. Ms. Pena asked whether anyone saw a difficulty. None was raised.

> **Decision SC-10.** Corvida's validation package is accepted in place of UFTS's own validation. Lines BE-01 to BE-10 (450 hours) are struck.

Mr. Reyes said the remainder should come from duplicated lines and work the vendors are contracted to do.

6\. Work breakdown structure. Ms. Pena would like it arranged by site, with each site's work under its own heading, so that site supervisors can see what is theirs. Mr. Gutierrez has a different arrangement in mind for cost coding and will write to Mr. Reyes. The WBS will come to the meeting of July 23 for approval.

There was no meeting on July 9, as several members were on leave. Minutes taken by R. Reyes.

## Workshop notes 2026-07-08.txt

[Open the file](inputs/Workshop%20notes%202026-07-08.txt) · text, 2 KB

```
DonorPath Replacement - scoping workshop, Wed July 8 2026, 9:00-11:30
Carthage St, room 2. Notes: R. Reyes
Present: Lauren, Reggie, Shirley, Wanda, me. Brian on the phone for the first half hour.

PROCEDURES
- 19 SOPs change: 9 Donor Services, 10 Processing & Distribution.
- Shirley's and Wanda's people write their own. Brian's group reviews, formats
  and issues them. Brian: two hours each is enough for that.
- No QA SOPs of its own need changing.

RECOVERY TEAMS
- Today: team fills in the paper recovery packet in the field, coordinator keys
  it into DonorPath on return. Works the same way with Corvida in a browser.
- Tablets would save the keying. Shirley's teams keen, Buffalo especially.
- Binghamton people start in Syracuse Oct 5. Same eight people, nobody leaving.
- Shirley: 71 referrals a day, round the clock, weekends no lighter.

CUTOVER
- Lauren holds the pen on the runbook. Go/no-go list is mine.
- One mock cutover, all teams. Not repeated.
- Lauren switches DonorPath to read-only when the final extract starts.
- Shirley is putting extra people on that weekend to check loaded donors, Wanda
  the same for grafts.

PRINTERS, NETWORK, SIGN-ON
- Reggie's technicians change every printer, labeling room included. 3 h each:
  unbox, network, test print, take the old one away.
- Sign-on is Reggie's, with the Entra groups.
- Interface server: two VMs, Reggie's. Backups and alerts too.

DATA
- Corvida throws out duplicate donors, so the clean-up has to happen first.
- Location in DonorPath is free text. Nobody has ever cleaned it.
- Chart scans and consents are PDFs on \\ufts-fs02\charts. DonorPath keeps only
  the path. Medical director and QA open them whenever a chart is queried.
- Wanda: wall-to-wall count the week before final load.

ORDER PORTAL
- Lauren's web people change the pages. Lakemont does the link behind them.
- Three test hospitals lined up.

REPORTS AND DASHBOARDS
- Standard pack covers most of it. Lauren to build the rest in Report Studio.
- Dashboards: five, for Folake and the directors. They use the Monthly volumes
  e-mail at present and Corvida has the same report in the pack.

OTHER THINGS RAISED
- Wanda: live courier tracking on shipments. Shirley: text messages to funeral
  homes. Both parked. I said they would need a request to the Committee.
- Reggie: the phone system upgrade is going ahead in November on its own budget.
- Training: Lauren's group teaches, Brian's keeps the records and signs people
  off. Super users: 9 from Shirley, 8 from Wanda, 3 from Lauren.
```
