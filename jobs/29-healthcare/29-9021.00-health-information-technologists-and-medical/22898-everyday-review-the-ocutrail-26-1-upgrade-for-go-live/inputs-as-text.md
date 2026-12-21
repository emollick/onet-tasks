# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OcuTrail\_26.1\_Release\_Notes.pdf

[Open the file](inputs/OcuTrail_26.1_Release_Notes.pdf) · PDF, 26 KB

```
--- page 1 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 1
Larkmoor Clinical Software
OcuTrail 26.1 Release Notes
For practices on version 25.4. Document RN-261-03, March 2, 2026.
About this release
OcuTrail 26.1 is the first quarterly release of 2026. It holds 39 items: new features, changes to how existing
features work, fixes, and three retirements. Please read the items that arrive automatically first. Some of them
need work at your practice before your upgrade date.
How to read each item
Term
Meaning
Automatic
In place for everyone the moment the upgrade finishes.
Automatic, can be turned
off
In place at the upgrade. A setting turns it off.
Opt-in
Installed but off. Nothing changes until you turn it on. It can be turned on at go-live or at any
later time.
Setup
Our estimate of staff time at a practice to configure the item. It does not include your own
testing or training.
Module
Items for a module you do not subscribe to do not appear in your system. Add-ons are sold
separately.
How the upgrade runs
Upgrades run on Saturday evenings from 6:00 pm Central. Allow eight hours. OcuTrail is read-only for the first
hour and then unavailable. Your sandbox is refreshed with a copy of your live system and upgraded to 26.1
ahead of time so that you can test. Settings you make in the sandbox are not carried to live. The upgrade
cannot be reversed once it has finished.
Items at a glance
Item
Title
Type
Arrives
Setup
26.1-01
Postal address check at registration
New
Opt-in
2 hours
26.1-02
Insurance card capture fills in plan and member ID
New
Opt-in
5 hours
26.1-03
Duplicate patient check matches on more fields
Changed
Automatic
1 hour
26.1-04
Appointment colors can follow the resource
New
Automatic
None
26.1-05
Waitlist offers by text message
New
Opt-in
8 hours
26.1-06
Kiosk check-in: larger text option
New
Automatic (can be
turned off)
None
26.1-07
Copied exam findings keep the correct eye
Fixed
Automatic
2 hours, after the
upgrade
26.1-08
IOP entries need a method and a time
Changed
Automatic (can be
turned off)
Half an hour per
template
26.1-09
Glaucoma stage prompt
New
Opt-in
2 hours
26.1-10
Copied text shows where it came from
Changed
Automatic
None

--- page 2 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 2
Item
Title
Type
Arrives
Setup
26.1-11
OcuTrail Listen: draft notes from the visit
conversation
New
Opt-in
16 hours
26.1-12
Version 1 note templates become read-only
Retired
Automatic
3 hours per template
26.1-13
Device connections need TLS 1.2 or later
Changed
Automatic
2 hours per device
26.1-14
Compare OCT scans from different visits side by
side
New
Automatic
None
26.1-15
New device drivers
New
Automatic
None unless you
own one of these
26.1-16
Space saver for older images
New
Opt-in
2 hours
26.1-17
Authenticator app version 2 is retired for controlled
substances
Retired
Automatic
Half an hour per
prescriber
26.1-18
Choose which drug interaction alerts interrupt
New
Opt-in
3 hours
26.1-19
Electronic prior authorization for drugs given in the
office
New
Opt-in
12 hours, plus payer
enrollment
26.1-20
Charge review when an exam and an injection are
on the same day
New
Automatic (can be
turned off)
1 hour
26.1-21
CPT and HCPCS updates load by themselves
New
Opt-in
1 hour
26.1-22
Referring provider NPI stays on secondary claims
Fixed
Automatic
None
26.1-23
Code helper for office visits
New
Opt-in
6 hours
26.1-24
Facility claims: implant invoice line
New
Automatic
None
26.1-25
Release Desk permission splits in two
Changed
Automatic
1 hour
26.1-26
Disclosure log fills itself in
New
Opt-in
2 hours
26.1-27
Suggested patient and document type for inbound
faxes
New
Opt-in
6 hours
26.1-28
Patients can ask for a chart correction through the
portal
New
Opt-in
3 hours
26.1-29
Large record exports include all scanned
documents
Fixed
Automatic
2 hours, after the
upgrade
26.1-30
Visit notes post to the portal when signed
Changed
Automatic
1 hour
26.1-31
Age at which a parent's portal access ends can be
set
New
Automatic
None
26.1-32
Three report fields are retired
Retired
Automatic
1 hour per report
26.1-33
Quality dashboard: 2026 measure logic
Changed
Automatic
1 hour, after the
upgrade
26.1-34
Scheduled reports send a link, not an attachment
Changed
Automatic
1 hour
26.1-35
Workstations need Windows 11, version 23H2 or
later
Changed
Automatic
By your IT support
26.1-36
Automatic sign-off default is now 10 minutes
Changed
Automatic
None
26.1-37
Summary documents carry USCDI version 3 data
Changed
Automatic
1 hour, after the
upgrade
26.1-38
Audit log can be exported for one patient
New
Automatic
None
26.1-39
Frame inventory counts by handheld scanner
New
Automatic
None

--- page 3 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 3
Registration and Scheduling
26.1-01  Postal address check at registration
New. Arrives: Opt-in, off until you turn it on. Module: Practice Management. Setup: 2 hours.
When staff save a new or changed address, OcuTrail compares it with the USPS file and offers the standard
form. Staff can accept the suggestion or keep what they typed. Addresses kept as typed are marked Unverified
and can be listed from Registration > Work Lists.
Setup: turn on ADDR_CHECK, choose which roles see the prompt, and decide whether to run the one-time
check of existing addresses (runs overnight, makes no changes by itself). Included in your Practice
Management subscription.
26.1-02  Insurance card capture fills in plan and member ID
New. Arrives: Opt-in, off until you turn it on. Module: Practice Management with Document Scan. Setup: 5 hours.
Scanning an insurance card from the registration screen now reads the payer, member ID, group number and
copay and offers them for staff to confirm. Both card images are filed under the Insurance Card document type.
Supported scanners: DS-620, DS-640 and DS-810. The DS-410 cannot be used because its driver does not
return both sides of the card as one image. Setup includes matching payer names on cards to your plan table.
26.1-03  Duplicate patient check matches on more fields
Changed. Arrives: Automatic. Module: Practice Management. Setup: 1 hour.
The check that runs when a new patient is added used to compare last name, date of birth and last four of the
SSN. It now compares last name, date of birth, and either ZIP code or any phone number on file. In pilot sites
this found about twice as many true duplicates, mostly patients with no SSN recorded.
The upgrade sets DUP_CHECK_MODE to Block for every client, whatever the setting was before. In Block
mode a new patient who resembles an existing one cannot be saved except by a user with the
MPI-OVERRIDE permission. In Warn mode any registration user can continue after picking a reason. The
setting can be changed back to Warn at any time after the upgrade under Settings > Registration.
26.1-04  Appointment colors can follow the resource
New. Arrives: Automatic. Module: Practice Management. Setup: None.
The day view has a second color option, By Resource, next to the present By Visit Type. Each user picks their
own. Views stay as they are until someone changes them.
26.1-05  Waitlist offers by text message
New. Arrives: Opt-in, off until you turn it on. Module: Messaging Plus (add-on). Setup: 8 hours.
When an appointment is cancelled, OcuTrail can text the opening to patients on the waitlist for that provider
and visit length. The first to reply YES is booked. Needs a Messaging Plus subscription. Ask your account
manager for a price.
26.1-06  Kiosk check-in: larger text option
New. Arrives: Automatic, can be turned off. Module: Kiosk. Setup: None.
Patients can double the text size on every kiosk screen. The choice clears when the session ends.

--- page 4 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 4
Exam and Charting
26.1-07  Copied exam findings keep the correct eye
Fixed. Arrives: Automatic. Module: Core EHR. Setup: 2 hours, after the upgrade.
When a prior exam held separate OD and OS lines for the same finding, Copy Forward could merge them into
a single line marked OU. This began with version 25.2. With 26.1, OD and OS lines copy forward as they were
recorded.
The upgrade does not change exams that are already signed. A new work list, Charting > Review > Copied
Laterality, lists every signed exam since 25.2 where lines were merged on copy. We suggest that each client
runs it soon after the upgrade and sends the exams to the signing provider for review and, where needed, an
addendum. Before go-live, test Copy Forward in the sandbox with your own templates.
26.1-08  IOP entries need a method and a time
Changed. Arrives: Automatic, can be turned off. Module: Core EHR. Setup: Half an hour per template.
A workup or exam that holds an IOP value cannot be signed until method (applanation, rebound, non-contact,
other) and time are filled in. Time defaults to the moment of entry where the time field is shown on the template.
Templates that hide IOP_METHOD or IOP_TIME will stop the user at signing with no field on screen to
complete. Unhide both fields on any active template that hides either one. To turn the requirement off for the
whole practice, set IOP_REQUIRE to No.
26.1-09  Glaucoma stage prompt
New. Arrives: Opt-in, off until you turn it on. Module: Core EHR. Setup: 2 hours.
When a provider picks a glaucoma diagnosis that takes a stage as its seventh character (for example the
H40.11- primary open-angle group), OcuTrail asks for the stage before the diagnosis is saved: mild, moderate,
severe or indeterminate. Unspecified can still be chosen, with one more click. If a visual field result is linked to
the visit it opens alongside.
Setup: turn on DX_STAGE_PROMPT and choose the providers who see it.
26.1-10  Copied text shows where it came from
Changed. Arrives: Automatic. Module: Core EHR. Setup: None.
Text brought into a note with Copy Forward now appears in gray with the date and author of the source note.
Text turns black once edited. The source line prints on exported notes and shows in the audit log. Notes signed
before the upgrade are not changed.
26.1-11  OcuTrail Listen: draft notes from the visit conversation
New. Arrives: Opt-in, off until you turn it on. Module: Listen (add-on). Setup: 16 hours.
Listen records the visit on an exam room device and drafts the history and plan sections for the provider to edit
and sign. Audio is deleted after 14 days unless you choose a shorter time. Clients are responsible for patient
consent wording and for their own policy on recordings. Sold per provider per month. Ask your account
manager for a price.
26.1-12  Version 1 note templates become read-only
Retired. Arrives: Automatic. Module: Core EHR. Setup: 3 hours per template.
As announced with 25.4, templates built on the version 1 note engine can no longer be used to start a note
once 26.1 is installed. Notes already written on them open and print as before.
Any version 1 template you still use has to be rebuilt in the version 2 editor before go-live. There is no
automatic conversion. You can build the new version in your live system now and leave it inactive until it is
needed. The engine version of each template is shown in your configuration export.

--- page 5 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 5
Imaging and Devices
26.1-13  Device connections need TLS 1.2 or later
Changed. Arrives: Automatic. Module: Device Link. Setup: 2 hours per device.
Device Link will refuse connections that use TLS 1.0 or 1.1. Devices connected through Device Link Agent 4.0
or later already use TLS 1.2. Devices on an older agent will stop sending results to OcuTrail at the moment of
the upgrade.
Install Agent 4.2 on the computer the device is attached to, then send a test result. Agent 4.2 works with both
25.4 and 26.1, so this can be done ahead of time. Results held on the device while it is disconnected are not
sent automatically later.
26.1-14  Compare OCT scans from different visits side by side
New. Arrives: Automatic. Module: Image Manager. Setup: None.
Select two or more OCT studies for the same eye and choose Compare. Scans scroll together. No setup. The
single-study viewer is unchanged.
26.1-15  New device drivers
New. Arrives: Automatic. Module: Device Link. Setup: None unless you own one of these.
Drivers are added for the Halden HX-3 widefield camera, the Orvane TopoScan 2 corneal topographer and the
Orvane Pachy-S handheld pachymeter.
26.1-16  Space saver for older images
New. Arrives: Opt-in, off until you turn it on. Module: Image Manager. Setup: 2 hours.
Image Manager can shrink images older than an age you choose (seven years is suggested). Files become
about 85 percent smaller. The method is lossy: the original file is replaced and cannot be brought back.
Measurements already saved with a study are kept, but new measurements on a reduced image are turned off.
Prescribing
26.1-17  Authenticator app version 2 is retired for controlled substances
Retired. Arrives: Automatic. Module: eRx with EPCS. Setup: Half an hour per prescriber.
Prescribers who sign controlled substance prescriptions with OcuTrail Authenticator version 2 must enroll
version 3 before the upgrade. After the upgrade a version 2 code is refused and the prescription cannot be sent
electronically. Other prescriptions are not affected.
Enrollment is done in person with the practice EPCS administrator and takes about 30 minutes per prescriber.
Version 3 works with 25.4, so it can be done now.
26.1-18  Choose which drug interaction alerts interrupt
New. Arrives: Opt-in, off until you turn it on. Module: eRx. Setup: 3 hours.
Interaction alerts can now be split by severity. Severe alerts always interrupt. Moderate and minor alerts can
interrupt, show quietly in the side panel, or be hidden. At present all three interrupt. We recommend that a
physician lead signs off on the levels chosen.

--- page 6 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 6
26.1-19  Electronic prior authorization for drugs given in the office
New. Arrives: Opt-in, off until you turn it on. Module: eRx. Setup: 12 hours, plus payer enrollment.
Prior authorization requests for in-office drugs, including intravitreal injections, can be started from the order.
Payer questions come back inside OcuTrail, with answers drawn from the chart where possible, and status
shows on the injection schedule.
The practice has to be enrolled with each payer through our clearinghouse partner before requests will go
through. Enrollment takes four to six weeks from the day the forms are sent in. It does not depend on your
version, so forms can be sent before you upgrade. No extra charge.
Coding and Billing
26.1-20  Charge review when an exam and an injection are on the same day
New. Arrives: Automatic, can be turned off. Module: Practice Management. Setup: 1 hour.
If an exam code and 67028 are charged for the same patient on the same date, the charge is held with the
question: does the note support a separately identifiable exam (modifier 25)? The biller can add the modifier,
remove the exam or release as is.
Built as charge edit STD-112. If you have written your own edit for this, turn one of them off, or each charge will
be held twice.
26.1-21  CPT and HCPCS updates load by themselves
New. Arrives: Opt-in, off until you turn it on. Module: Practice Management. Setup: 1 hour.
Quarterly code files can now load overnight on the effective date. New codes arrive with no fee and are listed
for review. Existing fees, notes and favorites are not touched. Codes that end are closed with an end date and
never removed. If left off, you continue to load the files by hand.
26.1-22  Referring provider NPI stays on secondary claims
Fixed. Arrives: Automatic. Module: Practice Management. Setup: None.
Secondary claims created automatically after a primary payment could go out without the referring provider NPI
(loop 2310A). The NPI is now carried over from the primary claim. If staff have been adding it by hand they can
stop after the upgrade.
26.1-23  Code helper for office visits
New. Arrives: Opt-in, off until you turn it on. Module: Practice Management. Setup: 6 hours.
For each office visit the helper looks at what was documented and shows whether an eye visit code (92002 to
92014) or an E/M code (99202 to 99215) is supported, and at what level. It suggests only. The user still picks
the code. Setup includes choosing payer rules and reviewing a sample of past visits.
26.1-24  Facility claims: implant invoice line
New. Arrives: Automatic. Module: ASC Facility. Setup: None.
Surgery center claims can carry an implant invoice amount and number on the line.

--- page 7 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 7
Records
26.1-25  Release Desk permission splits in two
Changed. Arrives: Automatic. Module: Release Desk. Setup: 1 hour.
The single ROI permission becomes ROI-VIEW (see requests and what was sent) and ROI-EXPORT (create,
print, fax or send a copy of the record). At the upgrade, every role that holds ROI receives ROI-VIEW. Only the
System Admin role receives ROI-EXPORT. Until you add it, nobody else can release records, and that
includes printing from Release Desk.
Both permissions can be given to roles as soon as the upgrade finishes, under Settings > Roles.
26.1-26  Disclosure log fills itself in
New. Arrives: Opt-in, off until you turn it on. Module: Release Desk. Setup: 2 hours.
Releases made through Release Desk for a reason that has to be accounted for are written to a Disclosure Log
on the chart with date, recipient, what was sent and purpose. Releases for treatment, payment or operations, to
the patient, or on a signed authorization are left out. An accounting for one patient can be printed for any dates
from the day the log is turned on.
Setup: go through your list of release reasons and mark which ones count. Disclosures made outside Release
Desk can be added by hand.
26.1-27  Suggested patient and document type for inbound faxes
New. Arrives: Opt-in, off until you turn it on. Module: Inbound Fax with Document Scan. Setup: 6 hours.
Incoming faxes are read and matched to a likely patient and document type. Staff confirm or correct before
filing. See Known Issues, KI-2, before you turn this on.
26.1-28  Patients can ask for a chart correction through the portal
New. Arrives: Opt-in, off until you turn it on. Module: Patient Portal with Release Desk. Setup: 3 hours.
Adds a Request a Correction form to the portal. Requests arrive in Release Desk with a 60-day due date and
template letters for accepted and denied requests. Setup: review the form wording and letters, and choose who
receives requests.
26.1-29  Large record exports include all scanned documents
Fixed. Arrives: Automatic. Module: Release Desk. Setup: 2 hours, after the upgrade.
Exports of more than 200 pages could leave out scanned documents filed under Consents and Outside
Records. The page count on the cover sheet was also wrong, so nothing showed that pages were missing.
This began with version 25.3. Exports made on 26.1 are complete.
To find earlier exports that may have been short, filter the Release Desk log for exports over 200 pages since
your 25.3 upgrade. The log now has a Missing Pages column that is filled in for past exports after the upgrade.
Patient Portal
26.1-30  Visit notes post to the portal when signed
Changed. Arrives: Automatic. Module: Patient Portal. Setup: 1 hour.
The setting that held visit notes back for a number of days (PORTAL_NOTE_DELAY_DAYS) is removed. From
the upgrade, a signed note is visible to the patient straight away. Notes that are waiting out a delay at the time
of the upgrade are posted that night.
A provider can hold one note at signing by picking a reason. The reasons are a fixed list and are kept in the
audit log. Test results already post straight away and do not change.

--- page 8 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 8
26.1-31  Age at which a parent's portal access ends can be set
New. Arrives: Automatic. Module: Patient Portal. Setup: None.
A parent or guardian's access to a child's portal account has always ended at 18. Practices can now choose an
earlier age. It stays at 18 unless you change it.
Reports and Quality
26.1-32  Three report fields are retired
Retired. Arrives: Automatic. Module: Report Builder. Setup: 1 hour per report.
The fields below are removed from Report Builder. A custom report that uses one of them will stop with an error
when it is next run or scheduled. Standard reports have been updated for you. The new fields are already there
in 25.4, so reports can be changed before the upgrade.
Retired field
Use instead
PT_PHONE_HOME
PT_PHONE_PRIMARY (the number the patient marked as preferred)
APPT_PROV_NAME
APPT_PROV_ID, with PROV_DISPLAY from the Providers table
DX_TEXT
DX_CODE and DX_DESC
26.1-33  Quality dashboard: 2026 measure logic
Changed. Arrives: Automatic. Module: Quality Dashboard. Setup: 1 hour, after the upgrade.
The dashboard calculates with the 2026 measure logic and recalculates from January 1, 2026. Expect some
rates to move. After the upgrade, check that the measures you selected for last year are still on your list and
compare a few patients against the chart.
26.1-34  Scheduled reports send a link, not an attachment
Changed. Arrives: Automatic. Module: Report Builder. Setup: 1 hour.
Reports scheduled to go out by email will no longer be attached. The message holds a link that opens the
report after signing in to OcuTrail. Recipients with no OcuTrail login will not be able to open it.
For those recipients, give them a login with the Report Reader role (no charge) or change the delivery to SFTP.
Reports saved to a folder or run on demand are not affected.
Security and Platform
26.1-35  Workstations need Windows 11, version 23H2 or later
Changed. Arrives: Automatic. Module: All. Setup: By your IT support.
OcuTrail 26.1 will not open on Windows 10, or on Windows 11 before version 23H2. Users see a message at
sign-in and cannot continue. Tablets that use the browser version are not affected.
26.1-36  Automatic sign-off default is now 10 minutes
Changed. Arrives: Automatic. Module: All. Setup: None.
The default time before an idle session is signed off goes from 20 minutes to 10. Clients that have set their own
time keep it.

--- page 9 of 9 ---
OcuTrail 26.1 Release Notes, document RN-261-03, March 2, 2026
Page 9
26.1-37  Summary documents carry USCDI version 3 data
Changed. Arrives: Automatic. Module: HIE Connect. Setup: 1 hour, after the upgrade.
Visit summaries (C-CDA) sent to health information exchanges and other practices now include the USCDI
version 3 data elements. The partner does not have to change anything. After the upgrade, we suggest
sending one test summary to each exchange you are connected to and checking that it is accepted.
26.1-38  Audit log can be exported for one patient
New. Arrives: Automatic. Module: All. Setup: None.
Users with the AUDIT permission can export everything that was viewed, changed or printed in one chart for
chosen dates, as a spreadsheet. Before, the log could only be read on screen.
Optical
26.1-39  Frame inventory counts by handheld scanner
New. Arrives: Automatic. Module: Optical. Setup: None.
Optical staff can count frame boards with a handheld barcode scanner and post differences to inventory in one
step.
Known issues
Number
Item
What happens
Status
KI-1
26.1-14
The first comparison of very large OCT studies (over 500 MB) can take
up to 30 seconds to open. After that it is quick.
Under review
KI-2
26.1-27
When one fax holds pages for more than one patient, the whole fax is
suggested for the first patient found. Staff who accept without looking
can file pages in the wrong chart.
Fix planned for 26.1.2,
June 2026
KI-3
None
Diagnosis favorites lists are sorted A to Z after the upgrade. Users can
drag them back into their own order. Nothing is lost.
Will not be changed
KI-4
26.1-01
Rural route addresses are sometimes shown as Unverified when they
are good. They can be kept as typed.
Under review
Before your upgrade date
Tell your account manager which upgrade date you want. Name the person we should call on the night.
Confirm that your workstations, device agents and controlled substance prescribers are ready (items 26.1-35,
26.1-13 and 26.1-17). We check those three with you by phone during the week before the upgrade.
```

## OcuTrail\_config\_export\_2026-03-09.xlsx

[Open the file](inputs/OcuTrail_config_export_2026-03-09.xlsx) · Excel workbook, 18 KB

**Sheet: Modules**

| Sheyenne Valley Eye Associates (client 20417) |   |   |   |
|---|---|---|---|
| Configuration export, OcuTrail 25.4.3, run 03/09/2026 by AFERGUSON |   |   |   |
| Module | Subscribed | Since | Note |
| Core EHR | Yes | 2019-09-14 |   |
| Practice Management | Yes | 2019-09-14 |   |
| Patient Portal | Yes | 2020-03-02 | About 11,400 active accounts |
| eRx with EPCS | Yes | 2020-06-08 |   |
| Image Manager | Yes | 2019-09-14 | 5 TB plan, 2.9 TB used |
| Device Link | Yes | 2019-09-14 |   |
| Document Scan | Yes | 2019-09-14 |   |
| Inbound Fax | Yes | 2021-01-11 | 3 fax lines |
| Release Desk | Yes | 2024-02-05 | Replaced paper ROI log |
| Report Builder | Yes | 2019-09-14 |   |
| Quality Dashboard | Yes | 2022-01-04 |   |
| HIE Connect | Yes | 2022-10-17 | NDHIN |
| Optical | No |   | Shops use FrameBook, not connected |
| Kiosk | No |   |   |
| ASC Facility | No |   | Surgery is done at two outside centers |
| Messaging Plus | No |   | Standard appointment reminders only |
| Listen | No |   |   |

**Sheet: Settings**

| Area | Setting | Our value | Vendor default | Last changed | Changed by | Note |
|---|---|---|---|---|---|---|
| Registration | DUP\_CHECK\_MODE | Warn | Warn | 2023-06-19 | HMEYER | Tried Block for a week in June 2023. Front desk could not add walk-ins after 5 pm or Saturdays when HIM is closed |
| Registration | DUP\_CHECK\_REASON | Required | Optional | 2023-06-19 | HMEYER |   |
| Registration | SSN\_REQUIRED | No | No | 2019-09-14 | INSTALL |   |
| Registration | ADDR\_CHECK | Off | Off | 2026-03-09 | SYSTEM | Arrives with 26.1 |
| Registration | REG\_WORKLIST\_OWNER | Front Desk Lead | (none) | 2024-01-22 | KJOHNSON |   |
| Scheduling | APPT\_COLOR | By Visit Type | By Visit Type | 2019-09-14 | INSTALL |   |
| Scheduling | REMINDER\_DAYS | 3 | 2 | 2022-04-11 | KJOHNSON | Voice and email |
| Scheduling | WAITLIST | On | On | 2019-09-14 | INSTALL | Worked by phone |
| Exam | COPY\_FORWARD | On | On | 2019-09-14 | INSTALL |   |
| Exam | COPY\_FORWARD\_SECTIONS | Slit lamp, Fundus, HPI | All | 2021-11-08 | CWASHINGTON | Assessment and plan may not be copied |
| Exam | IOP\_REQUIRE | No | No | 2019-09-14 | INSTALL | Not used before 26.1. Goes to Yes at upgrade |
| Exam | DX\_STAGE\_PROMPT | Off | Off | 2026-03-09 | SYSTEM | Arrives with 26.1 |
| Exam | SIGN\_REMINDER\_HOURS | 48 | 72 | 2023-02-13 | HMEYER |   |
| Imaging | IMG\_ORIGINAL\_YEARS | 10 | (none) | 2021-08-30 | HMEYER | Records policy 7.1. Minors: 10 years or to age 21, whichever is longer |
| Imaging | IMG\_AUTOFILE | On | On | 2019-09-14 | INSTALL |   |
| Prescribing | INTERACTION\_INTERRUPT | Severe, Moderate, Minor | Severe, Moderate, Minor | 2020-06-08 | INSTALL |   |
| Prescribing | EPCS\_ADMIN | AFERGUSON | (none) | 2020-06-08 | INSTALL | Backup HMEYER |
| Prescribing | PRIOR\_AUTH | Off | Off | 2020-06-08 | INSTALL | Retina PAs are done on payer sites, about 45 a week |
| Billing | CUSTOM\_EDIT CE-014 | On | (none) | 2022-10-03 | MVASQUEZ | Exam and 67028 same day: hold for modifier 25 check. Our own edit |
| Billing | CUSTOM\_EDIT CE-019 | On | (none) | 2023-05-15 | MVASQUEZ | J-code with no units: hold |
| Billing | CUSTOM\_EDIT CE-022 | On | (none) | 2024-01-08 | MVASQUEZ | 92134 and 92250 same day: hold |
| Billing | CODE\_AUTOLOAD | Off | Off | 2019-09-14 | INSTALL | MVASQUEZ loads by hand each quarter |
| Billing | SECONDARY\_AUTO | On | On | 2019-09-14 | INSTALL |   |
| Records | ROI\_REASONS | 14 reasons | 9 reasons | 2024-02-05 | HMEYER |   |
| Records | DISCLOSURE\_LOG | Off | Off | 2026-03-09 | SYSTEM | Kept in a spreadsheet by HIM |
| Records | ROI\_COVER\_SHEET | On | On | 2024-02-05 | HMEYER |   |
| Records | FAX\_SUGGEST | Off | Off | 2026-03-09 | SYSTEM | Arrives with 26.1. About 60 faxes a day, indexed by hand |
| Portal | PORTAL\_NOTE\_DELAY\_DAYS | 3 | 0 | 2020-05-04 | CWASHINGTON | Set when portal started |
| Portal | PORTAL\_RESULT\_DELAY\_DAYS | 0 | 0 | 2021-04-05 | HMEYER |   |
| Portal | PROXY\_END\_AGE | 18 (fixed) | 18 (fixed) | 2020-03-02 | INSTALL |   |
| Quality | MEASURES\_SELECTED | 6 measures | (none) | 2026-01-19 | HMEYER | 2025 list carried over |
| Security | AUTO\_SIGNOFF\_MIN | 15 | 20 | 2025-12-06 | AFERGUSON |   |
| Security | PASSWORD\_DAYS | 180 | 90 | 2022-03-14 | AFERGUSON |   |
| Security | REMOTE\_MFA | On | On | 2019-09-14 | INSTALL |   |
| Interfaces | HIE\_PARTNER | NDHIN | (none) | 2022-10-17 | AFERGUSON | Sends visit summary at signing |
| Interfaces | CLEARINGHOUSE | Larkmoor Claims | Larkmoor Claims | 2019-09-14 | INSTALL |   |

**Sheet: Roles**

| Role | Users | REGISTER | ROI | MPI-OVERRIDE | INDEX | AUDIT | SETTINGS | Note |
|---|---|---|---|---|---|---|---|---|
| System Admin | 2 | Y | Y | Y | Y | Y | Y |   |
| HIM Manager | 1 | Y | Y | Y | Y | Y |   | Hannah |
| HIM Specialist | 4 | Y | Y | Y | Y |   |   | Release requests, indexing, chart corrections. Mon to Fri 8 to 5 |
| Front Desk Lead | 5 | Y | Y |   |   |   |   | ROI added 02/2024: leads at all five offices print and hand over records for walk-in requests, HIM reviews weekly |
| Front Desk | 19 | Y |   |   |   |   |   | Sends all record requests to the lead or HIM |
| Billing Specialist | 8 |   | Y |   |   | Y |   | ROI is to look up what was sent to a payer. HIM sends the records |
| Ophthalmic Technician | 31 |   |   |   |   |   |   |   |
| Provider | 13 |   |   |   |   |   |   |   |
| Optical Staff | 14 |   |   |   |   |   |   | Schedule view only |
| Report Reader | 6 |   |   |   |   |   |   |   |

**Sheet: Templates**

| ID | Template | Owner | Engine version | Status | Notes started, last 90 days | Last used | Hidden fields |
|---|---|---|---|---|---|---|---|
| T-001 | Comprehensive Exam | Core | 2 | Active | 2410 | 2026-03-06 |   |
| T-004 | Established Patient, Short | Core | 2 | Active | 1655 | 2026-03-06 |   |
| T-007 | Tech Workup, Standard | I. Ortega | 2 | Active | 4980 | 2026-03-06 |   |
| T-008 | Tech Workup, Fast | I. Ortega | 2 | Active | 1322 | 2026-03-06 | IOP\_METHOD, IOP\_TIME |
| T-011 | Glaucoma Follow-up | PRV-04 | 2 | Active | 1106 | 2026-03-06 |   |
| T-012 | Glaucoma IOP Check | PRV-04 | 2 | Active | 487 | 2026-03-06 | IOP\_TIME |
| T-014 | Retina New Patient | C. Washington | 2 | Active | 391 | 2026-03-06 |   |
| T-015 | Retina Injection Visit | C. Washington | 1 | Active | 1240 | 2026-03-06 | IOP\_METHOD |
| T-016 | Retina Follow-up | C. Washington | 2 | Active | 968 | 2026-03-06 |   |
| T-019 | Cataract Evaluation | PRV-02 | 2 | Active | 702 | 2026-03-06 |   |
| T-020 | Post-op Day 1 | PRV-02 | 2 | Active | 318 | 2026-03-06 | IOP\_METHOD |
| T-021 | Post-op Week 1 and Month 1 | PRV-02 | 2 | Active | 604 | 2026-03-06 |   |
| T-023 | Peds and Strabismus Exam | PRV-09 | 1 | Active | 276 | 2026-03-06 |   |
| T-024 | Peds Vision Screen Referral | PRV-09 | 2 | Active | 91 | 2026-03-06 |   |
| T-026 | Contact Lens Fit | PRV-07 | 2 | Active | 513 | 2026-03-06 |   |
| T-027 | Contact Lens Follow-up | PRV-07 | 2 | Active | 240 | 2026-03-06 |   |
| T-029 | Dry Eye Visit | PRV-08 | 2 | Active | 355 | 2026-03-06 |   |
| T-030 | Oculoplastics Consult | PRV-11 | 1 | Active | 148 | 2026-03-06 |   |
| T-031 | Minor Procedure Note | PRV-11 | 2 | Active | 166 | 2026-03-06 |   |
| T-033 | Urgent Visit | Core | 2 | Active | 429 | 2026-03-06 | IOP\_METHOD, IOP\_TIME |
| T-034 | Nursing Home Visit | PRV-06 | 1 | Active | 0 | 2024-08-22 | IOP\_TIME |
| T-035 | Low Vision Evaluation | PRV-12 | 2 | Active | 62 | 2026-03-06 |   |
| T-036 | Diabetic Eye Exam Letter | Core | 2 | Active | 540 | 2026-03-06 |   |
| T-038 | Cataract Evaluation OLD | PRV-02 | 1 | Inactive | 0 | 2022-03-30 |   |
| T-040 | Glaucoma Workup 2021 | PRV-04 | 2 | Inactive | 0 | 2022-11-15 | IOP\_TIME |
| T-041 | Exam (converted 2019) | Core | 1 | Inactive | 0 | 2020-12-20 |   |

**Sheet: Custom reports**

| ID | Report | Owner | Fields used | Last run | Runs, last 90 days | Schedule | Delivery | Recipient has no OcuTrail login |
|---|---|---|---|---|---|---|---|---|
| R-101 | Recall list, postcards | Kavita Johnson | PT\_LAST, PT\_FIRST, ADDR1, CITY, ZIP, RECALL\_DATE | 2026-03-09 | 13 | Weekly, Mon 5 am | Email: orders@redrivermailhouse.com | Yes |
| R-102 | Recall list, phone calls | Kavita Johnson | PT\_LAST, PT\_FIRST, PT\_PHONE\_HOME, RECALL\_DATE | 2026-03-06 | 61 | On demand | Screen |   |
| R-104 | No-shows by provider | Kavita Johnson | APPT\_DATE, APPT\_STATUS, APPT\_PROV\_NAME | 2026-03-02 | 3 | Monthly, 1st | Email: kjohnson@sveyeassociates.com | No |
| R-105 | Unsigned notes over 48 hours | Hannah Meyer | NOTE\_ID, APPT\_PROV\_ID, VISIT\_DATE, SIGN\_STATUS | 2026-03-09 | 64 | Daily, 6 am | Email: hmeyer@sveyeassociates.com | No |
| R-107 | Possible duplicate patients | Hannah Meyer | MRN, PT\_LAST, PT\_FIRST, DOB, SSN4, REG\_USER | 2026-03-06 | 13 | Weekly, Fri | Folder: HIM |   |
| R-108 | Injection schedule and PA status | Charlotte Washington | APPT\_DATE, MRN, DRUG, PA\_NOTE, APPT\_PROV\_NAME | 2026-03-09 | 58 | On demand | Screen |   |
| R-110 | Drug units used by lot | Isabella Ortega | DRUG, LOT, UNITS, SITE | 2026-03-05 | 22 | On demand | Screen |   |
| R-111 | Charges held by edit | Martha Vasquez | CHARGE\_ID, EDIT\_CODE, DOS, BILLER | 2026-03-09 | 64 | Daily, 7 am | Email: mvasquez@sveyeassociates.com | No |
| R-113 | Denials by reason | Martha Vasquez | CLAIM\_ID, PAYER, CARC, DX\_TEXT, AMT | 2026-03-03 | 12 | On demand | Screen |   |
| R-114 | Secondary claims with no referring NPI | Martha Vasquez | CLAIM\_ID, PAYER, REF\_NPI | 2026-03-09 | 27 | On demand | Screen |   |
| R-116 | Practice monthly summary | Jack Walker | VISITS, NEW\_PT, CHARGES, PAYMENTS, SITE | 2026-03-02 | 3 | Monthly, 1st | Email: jwalker@sveyeassociates.com | Yes |
| R-118 | Diabetic patients due for exam | Charlotte Washington | MRN, PT\_LAST, DX\_CODE, LAST\_EXAM | 2026-02-17 | 3 | On demand | Screen |   |
| R-119 | Glaucoma patients with no visit in 12 months | PRV-04 | MRN, PT\_LAST, PT\_PHONE\_HOME, DX\_TEXT, LAST\_EXAM | 2026-02-24 | 4 | On demand | Screen |   |
| R-121 | Release requests open over 10 days | Hannah Meyer | ROI\_ID, REQ\_DATE, REQ\_TYPE, STATUS | 2026-03-06 | 26 | Twice weekly | Folder: HIM |   |
| R-122 | Faxes waiting to be indexed | Hannah Meyer | FAX\_ID, RECVD, LINE, STATUS | 2026-03-09 | 70 | On demand | Screen |   |
| R-124 | COVID symptom screen log | Isabella Ortega | APPT\_DATE, MRN, PT\_PHONE\_HOME, SCREEN | 2023-05-11 | 0 | On demand | Screen |   |
| R-125 | Referral letters not sent | Kavita Johnson | VISIT\_DATE, MRN, REF\_PROV, LETTER\_STATUS | 2026-03-04 | 25 | On demand | Screen |   |
| R-127 | Visits by diagnosis group, 2022 grant | Hannah Meyer | VISIT\_DATE, DX\_TEXT, SITE | 2023-01-18 | 0 | On demand | Screen |   |
| R-128 | Tech workup times | Isabella Ortega | APPT\_DATE, ROOM\_TIME, WORKUP\_USER | 2026-02-27 | 6 | On demand | Screen |   |
| R-130 | Portal sign-ups by office | Kavita Johnson | SITE, PORTAL\_STATUS, ENROLL\_DATE | 2026-03-02 | 3 | Monthly, 1st | Email: kjohnson@sveyeassociates.com | No |
| R-131 | Returned statements | Martha Vasquez | ACCT, PT\_LAST, ADDR1, CITY, ZIP, RETURN\_DATE | 2026-03-03 | 6 | On demand | Screen |   |

**Sheet: Devices**

| ID | Office | Type | Model | Connection | Agent version | TLS | Status | Last result received |
|---|---|---|---|---|---|---|---|---|
| D-01 | Fargo | OCT | Orvane SpectraView 5 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-02 | Fargo | OCT | Orvane SpectraView 5 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-03 | Fargo | Visual field | Halden FieldPro 3 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-04 | Fargo | Fundus camera | Halden HX-1 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-05 | Fargo | Optical biometer | Orvane AxiaScan 700 | Agent | 3.9 | 1.1 | Active | 2026-03-09 |
| D-06 | Fargo | Autorefractor | Kessner AR-20 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-07 | West Fargo | OCT | Orvane SpectraView 4 | Agent | 4.0 | 1.2 | Active | 2026-03-09 |
| D-08 | West Fargo | Visual field | Halden FieldPro 3 | Agent | 4.0 | 1.2 | Active | 2026-03-09 |
| D-09 | West Fargo | Autorefractor | Kessner AR-20 | Agent | 4.0 | 1.2 | Active | 2026-03-09 |
| D-10 | Moorhead | OCT | Orvane SpectraView 4 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-11 | Moorhead | Visual field | Halden FieldPro 3 | Agent | 4.1 | 1.2 | Active | 2026-03-09 |
| D-12 | Jamestown | OCT | Orvane SpectraView 4 | Agent | 4.0 | 1.2 | Active | 2026-03-09 |
| D-13 | Jamestown | Visual field | Halden FieldPro 2 | Agent | 3.8 | 1.0 | Active | 2026-03-09 |
| D-14 | Wahpeton | Fundus camera | Halden HX-1 | Agent | 4.0 | 1.2 | Active | 2026-03-09 |
| D-15 | Wahpeton | Visual field | Halden FieldPro 2 | Agent | 3.8 | 1.0 | Out of service | 2025-10-02 |
| S-01 | Fargo | Card and document scanner (3) | DS-620 | USB |   |   | Active |   |
| S-02 | West Fargo | Card and document scanner (2) | DS-620 | USB |   |   | Active |   |
| S-03 | Moorhead | Card and document scanner (2) | DS-410 | USB |   |   | Active |   |
| S-04 | Wahpeton | Card and document scanner (1) | DS-410 | USB |   |   | Active |   |
| S-05 | Jamestown | Card and document scanner (1) | DS-410 | USB |   |   | Active |   |

**Sheet: Prescribers**

| Provider ID | Credential | Specialty | Controlled substances (EPCS) | Authenticator version | Note |
|---|---|---|---|---|---|
| PRV-01 | OD | Optometry | Y | 3 |   |
| PRV-02 | MD | Cataract and anterior segment | Y | 2 |   |
| PRV-03 | MD | Retina (C. Washington) | Y | 2 |   |
| PRV-04 | MD | Glaucoma | Y | 3 |   |
| PRV-05 | MD | Comprehensive | Y | 2 |   |
| PRV-06 | OD | Optometry | N |   |   |
| PRV-07 | OD | Contact lens | N |   |   |
| PRV-08 | OD | Dry eye | Y | 3 |   |
| PRV-09 | MD | Pediatric | Y | 2 |   |
| PRV-10 | MD | Retina | Y | 3 |   |
| PRV-11 | MD | Oculoplastics | Y | 2 |   |
| PRV-12 | OD | Low vision | N |   |   |
| PRV-13 | DO | Comprehensive | Y | 2 | Jamestown Tue and Thu, Wahpeton Wed |
| PRV-14 | MD | Comprehensive | Y | 2 | Retired. Login closed 12/31/2025 |

## Office\_calendar\_Mar-May\_2026.xlsx

[Open the file](inputs/Office_calendar_Mar-May_2026.xlsx) · Excel workbook, 6 KB

**Sheet: Mar to May 2026**

| Sheyenne Valley Eye Associates: office calendar, mid-March to May 2026 |   |   |   |   |
|---|---|---|---|---|
| Starts | Ends | What | Where or who | Note |
| 2026-03-16 | 2026-03-16 | 26.1 sandbox opens |   |   |
| 2026-03-24 | 2026-03-24 | Systems group, 12:15 pm | Fargo conference room | Votes on 26.1 |
| 2026-03-30 | 2026-04-03 | Dr. Washington away |   | Back Mon 4/6 |
| 2026-03-31 | 2026-04-03 | March month-end close | Billing |   |
| 2026-04-03 | 2026-04-03 | All offices close at noon | All | Good Friday |
| 2026-04-06 | 2026-04-08 | Hannah away | HIM | Reach by email |
| 2026-04-11 | 2026-04-11 | Saturday clinic, 8 to noon | Fargo |   |
| 2026-04-14 | 2026-04-14 | Provider meeting, 7 am | Online | 15 minutes free for system news |
| 2026-04-17 | 2026-04-19 | Wahpeton office move | Wahpeton | Office closed Friday. New PCs set up Saturday and Sunday by Reggie. Opens Mon 4/20 at the new address |
| 2026-04-22 | 2026-04-22 | Front desk and tech huddle, 7:30 am | All, online | 30 minutes |
| 2026-04-28 | 2026-04-28 | Systems group, 12:15 pm | Fargo conference room |   |
| 2026-04-30 | 2026-05-05 | April month-end close | Billing |   |
| 2026-05-09 | 2026-05-09 | Saturday clinic, 8 to noon | Fargo |   |
| 2026-05-14 | 2026-05-20 | Arjun away | Systems | No cover for system work |
| 2026-05-25 | 2026-05-25 | Closed, Memorial Day | All |   |
| 2026-05-26 | 2026-05-26 | Systems group, 12:15 pm | Fargo conference room |   |

## RE\_26.1\_upgrade\_dates\_and\_prices.eml

[Open the file](inputs/RE_26.1_upgrade_dates_and_prices.eml) · email, 2 KB

```
From: Joe Vargas <joe.vargas@larkmoorclinical.com>
To: Hannah Meyer <hmeyer@sveyeassociates.com>
Cc: Arjun Ferguson <aferguson@sveyeassociates.com>
Date: Fri, 06 Mar 2026 14:22:08 -0600
Subject: RE: 26.1 upgrade dates and prices

Hi Hannah,

Good to talk yesterday. Here is what I have for client 20417.

Your sandbox goes to 26.1 on Monday, March 16, with a copy of your live
system from the Saturday before.

Open upgrade nights, all Saturday, 6 pm start Central:

  April 11
  April 25
  May 2
  May 16   (last night for 26.1, everyone is on it after this)

I can hold one for you until the end of the day on Friday, March 27. Let me
know the date and who we call on the night. If you book and then need to
move, I can do that up to 10 days ahead as long as a later night still has
room. Right now they all do.

Prices you asked about, both optional and both month to month:

  Messaging Plus (waitlist texts)   $210 a month for the practice
  Listen (draft notes)              $149 a month for each provider,
                                    at least 5 providers

Everything else in the notes is included in what you pay now.

The payer enrollment forms for electronic prior auth are ready whenever you
want them. Payers are taking four to six weeks right now.

Joe

Joe Vargas
Account Manager, Larkmoor Clinical Software


On Thu, Mar 5, 2026 at 4:47 PM Hannah Meyer wrote:
> Hi Joe, can you send the open dates for 26.1, and what the two add-ons
> would run us? Jack will ask. Thanks, Hannah
```

## Release\_review\_workbook.xlsx

[Open the file](inputs/Release_review_workbook.xlsx) · Excel workbook, 14 KB

**Sheet: How we do this**

| OcuTrail release review |   |
|---|---|
| Every item in the release notes gets a row, even the ones that are not ours. Then the jobs that come out of it go on the To-do tab. |   |
| Impact |   |
| High | Unless we do something, part of our work stops, the chart or what we send out is wrong, or the wrong people can see, get or release patient information. Every High has an owner and a sandbox test. |
| Medium | Staff will notice a change in their daily work, or numbers, claims or charges need a second look. |
| Low | We have it, but it changes little or nothing for us. |
| Not ours | A module we do not have or a device we do not own. |
| Recommendation |   |
| Accept | Arrives automatically. Nothing to set up first. |
| Accept, prep first | Arrives automatically. Something has to be done before or right at go-live. |
| Turn off | Arrives automatically but has an off switch, and we want it off. |
| On at go-live | Opt-in. We want it from day one. |
| On later | Opt-in. We want it, not yet. Say when or what it is waiting for. |
| Leave off | Opt-in or add-on. We do not want it now. |
| Not ours | As above. |
| House rules |   |
| Sandbox | At least three weeks between the sandbox opening and go-live. |
| Month-end | No go-live on a weekend that falls inside a month-end close. |
| Cover | Arjun works the week after go-live. |
| Opt-in items | On at go-live only if it answers a ticket and the setup fits in the hours we have. Needed prep comes first. |
| Clinical alerts | The level of any drug alert is Dr. Washington's decision, with the providers. |
| Images | Diagnostic images stay at original quality for the full time in Records policy 7.1. |
| Costs | Anything with a price goes to Jack with the yearly figure. |
| Who owns what |   |
| Hannah Meyer | Health information manager. Records, release of information, duplicates, portal, quality measures |
| HIM team | Record exports, indexing, chart corrections |
| Arjun Ferguson | EHR analyst. Settings, roles, templates, reports, device agents, EPCS administrator |
| Martha Vasquez | Billing lead. Charge edits, code files, claims |
| Isabella Ortega | Lead ophthalmic technician. Workups, imaging, tech training |
| Kavita Johnson | Front desk lead, all offices. Registration, scheduling, recalls |
| Dr. Charlotte Washington | Physician lead. Anything providers see or sign |
| Reggie Gonzalez | IT support. Workstations, network, printers |
| Jack Walker | Practice administrator. Contracts and spending |
| Joe Vargas | Our account manager at Larkmoor |

**Sheet: 26.1 Review**

| OcuTrail 26.1 release review |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Item | Title | Arrives | How we are set up now, and what changes for us | Impact | Recommendation | Why | Owner | Sandbox test | Who to tell | Tickets |

**Sheet: 26.1 To-do**

| OcuTrail 26.1: jobs before and after go-live |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. | Job | Item | Owner | Setup hours | Before or after go-live | Due | Done |

**Sheet: 25.4 Review (last time)**

| OcuTrail 25.4 release review, go-live Saturday 12/06/2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Item | Title | Arrives | How we are set up now, and what changes for us | Impact | Recommendation | Why | Owner | Sandbox test | Who to tell | Tickets |
| 25.4-01 | Text reminders wording | Not ours | Messaging Plus only. | Not ours | Not ours | We do not have Messaging Plus. |   |   |   |   |
| 25.4-02 | Note sign-off list sorts by age | Automatic | Providers see oldest unsigned notes first. | Low | Accept | Helps with our 48-hour rule. | Hannah Meyer |   | Providers |   |
| 25.4-03 | Auto sign-off can be set by site | Automatic | Was fixed at 20 min. We can now choose. | Medium | Accept, prep first | Shared workup rooms. Group agreed on 15 min. | Arjun Ferguson | Set 15 min, leave a session idle, confirm it signs off and the open workup is kept | All staff | OT-1166 |
| 25.4-04 | Scanned document preview | Automatic | Shows page one on hover. | Low | Accept | No change to how we file. | HIM team |   | HIM |   |
| 25.4-05 | New claim status codes | Automatic | Martha's denial work list picks up 3 new codes. | Medium | Accept | Needs a second look on the first run. | Martha Vasquez | Run the denial work list, check the new codes sort to the right biller | Billing |   |
| 25.4-06 | Lab interface for outside pathology | Opt-in | Oculoplastics sends about 5 specimens a month on paper. | Low | Leave off | Too few to be worth 10 hours of setup. | Arjun Ferguson |   |   |   |
| 25.4-07 | Notice: version 1 templates end with 26.1 | Automatic | We still have some on version 1. | Low | Accept | Nothing happens in 25.4. Come back to it with 26.1. | Arjun Ferguson |   | Template owners |   |
| 25.4-08 | Printer settings move to the user profile | Automatic | Printer choice was saved on the PC. | High | Accept, prep first | Exam rooms and front desk would lose their printers on Monday. | Reggie Gonzalez | Sign in as a tech and as front desk, print a visit summary and a glasses Rx at each office | All staff |   |
| 25.4-09 | Surgery center block schedule | Automatic | ASC Facility only. | Not ours | Not ours | We do not have the module. |   |   |   |   |
| 25.4-10 | Open requests counter in Release Desk | Automatic | HIM counts them from R-121. | Low | Accept | Nice to have. R-121 stays. | HIM team |   | HIM |   |
| 25.4-11 | Portal: pay a balance | Opt-in | Payments go through the clearinghouse page. | Medium | On later | Wait for the new merchant agreement in 2026. | Martha Vasquez |   | Billing |   |

**Sheet: 25.4 To-do (last time)**

| OcuTrail 25.4: jobs before and after go-live |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. | Job | Item | Owner | Setup hours | Before or after go-live | Due | Done |
| 1 | Set auto sign-off to 15 min in sandbox and test | 25.4-03 | Arjun Ferguson | 0.5 | Before | 2025-11-19 | Yes |
| 2 | List printers by room and office | 25.4-08 | Reggie Gonzalez | IT | Before | 2025-11-21 | Yes |
| 3 | Email to all staff: printers and sign-off | 25.4-08 | Hannah Meyer | 0.5 | Before | 2025-12-03 | Yes |
| 4 | Set auto sign-off to 15 min in live | 25.4-03 | Arjun Ferguson | 0.25 | After | 2025-12-06 | Yes |
| 5 | Reset printers for anyone missed | 25.4-08 | Reggie Gonzalez | IT | After | 2025-12-08 | 2 left, OT-1291 |
| 6 | Check first denial work list | 25.4-05 | Martha Vasquez | 0.5 | After | 2025-12-09 | Yes |

## open\_tickets\_2026-03-09.csv

[Open the file](inputs/open_tickets_2026-03-09.csv) · CSV table, 5 KB

| ticket | opened | office | from | area | subject | details | type | status |
|---|---|---|---|---|---|---|---|---|
| OT-1183 | 2025-06-11 | Fargo | Kavita Johnson | Scheduling | Text people on the waitlist when someone cancels | We call down the list by hand. By the time we reach someone the slot is gone. About 10 cancellations a day across offices. | Request | Open |
| OT-1201 | 2025-07-02 | Fargo | Charlotte Washington | Prescribing | Too many interaction pop-ups | Every eye drop refill throws two or three minor alerts. People are clicking through without reading. Can we show only the ones that matter? | Request | Open |
| OT-1214 | 2025-07-21 | West Fargo | Front Desk | Registration | Add preferred name to the sign-in sheet | Sheet prints legal name only. | Request | Open |
| OT-1222 | 2025-08-05 | Fargo | Martha Vasquez | Billing | Statements coming back undeliverable | 62 returned in July. Mostly missing apartment numbers and old ZIPs. Can the system check addresses at registration? | Request | Open |
| OT-1230 | 2025-08-19 | Fargo | HIM Specialist | Records | Disclosure spreadsheet is missing entries | Found 4 public health and court order releases in Release Desk that never made it to the spreadsheet. Can it log itself? | Request | Open |
| OT-1241 | 2025-09-08 | Jamestown | Front Desk Lead | Registration | Address prompt | Same as Martha's. We get recall cards back for rural routes too. | Request | Open |
| OT-1247 | 2025-09-16 | Fargo | Isabella Ortega | Exam | Drawing tool slow in exam rooms 7 to 12 | Takes 5 to 10 seconds to open. Worse in the afternoon. | Problem | Open |
| OT-1255 | 2025-09-30 | Fargo | Martha Vasquez | Billing | Glaucoma claims denied for unspecified stage | 19 denials in Q3 with stage 0 on H40.11-. Stage is in the note but not in the code. A prompt at diagnosis would fix it. | Request | Open |
| OT-1262 | 2025-10-13 | Fargo | Charlotte Washington | Prescribing | Prior auth for injections from inside OcuTrail | Two staff spend most of the day on payer websites. Three injections moved last week because the PA was not back. | Request | Open |
| OT-1269 | 2025-10-22 | Moorhead | Front Desk Lead | Registration | Typing insurance card numbers | Typos on member IDs cause rejections. Other offices say there is a scan to fill option coming? | Request | Open |
| OT-1274 | 2025-11-03 | Fargo | Martha Vasquez | Billing | Referring NPI drops off secondary claims | Happens when the secondary is created on its own after Medicare pays. We run R-114 and add it by hand, 25 to 30 a week. | Problem | With vendor |
| OT-1280 | 2025-11-12 | Fargo | PRV-04 | Exam | Copied exam says both eyes | Prior exam had cup-to-disc on separate OD and OS lines. Copy Forward made one OU line with the OD value. Caught it before signing. | Problem | With vendor |
| OT-1285 | 2025-11-20 | Fargo | HIM Specialist | Records | Fax queue behind by two days | About 60 faxes a day to index by hand. Any way to have it guess the patient? | Request | Open |
| OT-1291 | 2025-12-08 | Fargo | Reggie Gonzalez | Other | Printer mapping lost after 25.4 | Fixed for 5 users by hand. Two left in West Fargo. | Problem | Open |
| OT-1296 | 2025-12-15 | Jamestown | Ophthalmic Technician | Exam | IOP time is blank on fast workup | No way to tell if pressure was taken before or after drops. Field is not on the template. | Problem | Open |
| OT-1303 | 2026-01-07 | Fargo | Martha Vasquez | Billing | January codes loaded late | I was out the first week. Claims with new codes sat until the 9th. Can the code files load on their own? | Request | Open |
| OT-1307 | 2026-01-12 | Fargo | HIM Specialist | Records | Record export short, consents missing | Attorney called. Export of 340 pages had no consents in it. Page count on the cover sheet looked fine. Sent the rest by hand. | Problem | With vendor |
| OT-1311 | 2026-01-16 | Fargo | HIM Specialist | Registration | Duplicate made at front desk again | New chart made through the warning with reason "other". SSN blank on both. Third one this month. | Problem | Open |
| OT-1315 | 2026-01-22 | Wahpeton | Front Desk | Portal | Parent cannot see teen's glasses Rx | Teen turned 18. Explained. No change needed but asked to log it. | Question | Open |
| OT-1319 | 2026-01-27 | West Fargo | PRV-02 | Exam | Laterality wrong on copied slit lamp | Cataract grade OD 2+, OS trace. Copied as OU 2+. Signed before I saw it, addendum done 1/27. | Problem | With vendor |
| OT-1322 | 2026-02-02 | Fargo | Hannah Meyer | Records | Patients asking how to correct a chart | We mail a paper form. Two or three a month. Online would be nice, no rush. | Request | Open |
| OT-1326 | 2026-02-05 | Fargo | Isabella Ortega | Imaging | Compare last OCT with today | Have to open two windows and scroll each one. | Request | Open |
| OT-1329 | 2026-02-10 | Moorhead | Front Desk | Scheduling | Block double booking on the visual field machine | Two patients at 10:15 again. | Request | Open |
| OT-1332 | 2026-02-12 | Fargo | Martha Vasquez | Billing | Which visit code to use, eye or E/M | Providers pick by habit. Would like a tool that compares. Not urgent. | Request | Open |
| OT-1336 | 2026-02-18 | Fargo | PRV-11 | Exam | Voice notes | A friend's practice has the software that listens and writes the note. Can we look at it? | Request | Open |
| OT-1338 | 2026-02-20 | Fargo | Hannah Meyer | Records | Audit log for one chart | Privacy question from a patient. Had to copy 11 screens by hand. An export would help. | Request | Open |
| OT-1341 | 2026-02-25 | Jamestown | Ophthalmic Technician | Imaging | Visual field results slow to arrive | Takes about 10 minutes to show in the chart on some days. | Problem | Open |
| OT-1344 | 2026-03-03 | Fargo | Front Desk | Scheduling | Cannot see which provider at a glance | Day view colors go by visit type only. | Request | Open |
| OT-1347 | 2026-03-05 | West Fargo | Optical Staff | Other | See exam Rx without the full chart | Optical has to call the tech for the final Rx. | Request | Open |

## workstation\_inventory.csv

[Open the file](inputs/workstation_inventory.csv) · CSV table, 5 KB

| asset\_tag | office | location | os | os\_version | memory | year\_bought | runs\_ocutrail | note |
|---|---|---|---|---|---|---|---|---|
| SV-101 | Fargo | Front desk 1 | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-102 | Fargo | Front desk 2 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-103 | Fargo | Front desk 3 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-104 | Fargo | Front desk lead | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-105 | Fargo | Check-out 1 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-106 | Fargo | Check-out 2 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-107 | Fargo | Exam 1 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-108 | Fargo | Exam 2 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-109 | Fargo | Exam 3 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-110 | Fargo | Exam 4 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-111 | Fargo | Exam 5 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-112 | Fargo | Exam 6 | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-113 | Fargo | Exam 7 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-114 | Fargo | Exam 8 | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-115 | Fargo | Exam 9 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-116 | Fargo | Exam 10 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-117 | Fargo | Exam 11 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-118 | Fargo | Exam 12 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-119 | Fargo | Workup 1 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-120 | Fargo | Workup 2 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-121 | Fargo | Workup 3 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-122 | Fargo | Workup 4 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-123 | Fargo | Workup 5 | Windows 10 | 22H2 | 16 GB | 2019 | Y | Can take Windows 11 |
| SV-124 | Fargo | Imaging 1 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-125 | Fargo | Imaging 2 | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-126 | Fargo | Visual field | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-127 | Fargo | HIM 1 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-128 | Fargo | HIM 2 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-129 | Fargo | HIM 3 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-130 | Fargo | HIM manager | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-131 | Fargo | Billing 1 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-132 | Fargo | Billing 2 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-133 | Fargo | Billing 3 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-134 | Fargo | Billing 4 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-135 | Fargo | Billing 5 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-136 | Fargo | Admin 1 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-137 | West Fargo | Front desk 1 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-138 | West Fargo | Front desk 2 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-139 | West Fargo | Check-out | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-140 | West Fargo | Exam 1 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-141 | West Fargo | Exam 2 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-142 | West Fargo | Exam 3 | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-143 | West Fargo | Exam 4 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-144 | West Fargo | Exam 5 | Windows 11 | 22H2 | 16 GB | 2022 | Y | Feature update not yet pushed |
| SV-145 | West Fargo | Exam 6 | Windows 11 | 22H2 | 16 GB | 2022 | Y | Feature update not yet pushed |
| SV-146 | West Fargo | Workup 1 | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-147 | West Fargo | Workup 2 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-148 | West Fargo | Imaging | Windows 11 | 24H2 | 8 GB | 2024 | Y |   |
| SV-149 | West Fargo | Billing 1 | Windows 11 | 22H2 | 8 GB | 2022 | Y | Feature update not yet pushed |
| SV-150 | West Fargo | Billing 2 | Windows 11 | 22H2 | 16 GB | 2022 | Y | Feature update not yet pushed |
| SV-151 | Moorhead | Front desk 1 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-152 | Moorhead | Front desk 2 | Windows 11 | 24H2 | 8 GB | 2023 | Y |   |
| SV-153 | Moorhead | Check-out | Windows 11 | 24H2 | 16 GB | 2022 | Y |   |
| SV-154 | Moorhead | Exam 1 | Windows 11 | 24H2 | 8 GB | 2022 | Y |   |
| SV-155 | Moorhead | Exam 2 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-156 | Moorhead | Exam 3 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-157 | Moorhead | Exam 4 | Windows 11 | 24H2 | 16 GB | 2023 | Y |   |
| SV-158 | Moorhead | Exam 5 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |
| SV-159 | Moorhead | Workup 1 | Windows 11 | 24H2 | 16 GB | 2024 | Y |   |

… (22 more rows in the original file)
