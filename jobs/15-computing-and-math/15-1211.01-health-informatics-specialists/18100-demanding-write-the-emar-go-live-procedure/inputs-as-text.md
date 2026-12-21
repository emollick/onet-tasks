# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fieldstone\_mock\_cutover\_report\_MC1.pdf

[Open the file](inputs/Fieldstone_mock_cutover_report_MC1.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Fieldstone Clinical Systems  |  FCS-CCRC-MC1
Page 1
Mock cutover report
Site: Crane Creek Recovery Center, Columbia, SC (16 beds)
Mock date: Tuesday, March 10, 2026, activation at 07:00 in the training copy
Prepared by: Patricia Anderson, Implementation Manager, Fieldstone Clinical Systems
Report no.: FCS-CCRC-MC1
Summary
Measure
Result
Patients loaded
14 of 14
Orders loaded
118 of 118
Fields matched to source
469 of 472 (99.4%)
Mismatches corrected the same day
3 of 3
Orders showing on the worklist after activation
118 of 118
Overall
PASS (target 98%)
What we did
The day charge nurse keyed the open lines on the paper MARs into the load template at 07:00. We loaded the
template, a pharmacist verified the orders in bulk for the mock, and we activated the site. We then exported the first
task for each order (file mock_eMAR_first_tasks_2026-03-10.csv).
Four fields were compared for each order: drug, dose, route and frequency.
Mismatches
Order
Field
Found
Corrected to
4398-02
Frequency
QID
q6h
4397-06
Dose
50 mg
25 mg
4410-01
Dose
1 film
2 films
Timings
Step
People
Time observed
Key and proofread orders in the template
1 licensed nurse
1.5 min per order
Pharmacist verification, one order at a time*
1 pharmacist
1 min per order
Back-charting, one person reading and one keying, with
read-back*
2 licensed nurses per Conversion
session
2.5 min per dose
Beginning count, 9 controlled items*
Pharmacist and 1 nurse
38 min
Activation
Site administrator
14 min
Downtime MAR, print all
Any user
6 min
* Timed in the classroom with practice patients on 3/9. No doses were back-charted for the 14 mock patients.

--- page 2 of 2 ---
Fieldstone Clinical Systems  |  FCS-CCRC-MC1
Page 2
Open items
No.
Severity
Item
Status
CCRC-31
1
A dose made of two or more tablets is charted as one
tablet after the first scan
Fix in release 4.2.1, installs Wed
3/18
CCRC-34
3
Wristband printer cuts off long surnames
Workaround in use
CCRC-36
4
Worklist font small on cart tablets
Planned for 4.3
Result
The mock met the target. Fieldstone considers the site ready to book activation.
P. Anderson, 3/10/2026
```

## Lantern\_eMAR\_cutover\_reference\_LX-CUT-42.pdf

[Open the file](inputs/Lantern_eMAR_cutover_reference_LX-CUT-42.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Lantern eMAR 4.2  |  LX-CUT-42 rev. C
Page 1
Lantern eMAR 4.2
Configuration and cutover reference for residential and inpatient sites
Fieldstone Clinical Systems. Document LX-CUT-42, rev. C, January 2026
This reference describes how Lantern behaves from the day orders are first entered until the site is charting live. It
covers site-wide activation, the only mode offered to sites with a single nursing unit. For screens and clicks, see the
Nurse Quick Guide and the Pharmacist Quick Guide.
1. Roles
Role
Can do
Cannot do
Nurse
Chart administrations, place and release holds on a
prescriber order, view all reports
Stage orders, back-chart
Conversion
Everything in Nurse, plus stage orders, edit staged orders
and back-chart. Licensed nurses only. Assigned by the site
administrator.
Verify orders
Pharmacist
Verify orders, edit staged orders, enter beginning counts with
a nurse as witness
Chart administrations
Prescriber
Enter, change, hold and discontinue orders
Back-chart
Site administrator
Assign roles, set report schedules, activate and deactivate
the site
Any clinical entry
Fieldstone staff
View in support mode while a site user is signed in
Any clinical entry. This is a contract
term and is not waived at cutover.
The licence allows two Conversion sessions open at one time. A third sign-in is refused. Sessions may be used from
any workstation.
2. Order status
Status
Meaning
Staged
Entered but not verified. No tasks exist.
Verified
Checked by a pharmacist. Tasks are calculated but hidden from nurses until the site is active.
Active
The site is live and tasks show on the nurse worklist.
Held
Tasks are suppressed until the hold is released. The order stays on the chart.
Completed / Discontinued
No further tasks.
Editing the dose, frequency, start date, taper start date, quantity limit or first-task time of a Verified order sends it
back to Staged. Administrations already charted against it are kept. Placing a hold does not change verification.
A site cannot be activated while any order is Staged.
3. Order load
Orders can be keyed or loaded from the spreadsheet template. The template carries drug, dose, route and
frequency. Start date is filled with the load date unless a different date is typed in afterwards. Holds are not in the
template, and every loaded order arrives without one. Free-text MAR notes load to the Comments tab, which does
not show on the worklist.
Orders may be loaded up to 10 days before activation. From the time of load until activation, changes made on paper
are not known to Lantern and have to be keyed as well.

--- page 2 of 3 ---
Lantern eMAR 4.2  |  LX-CUT-42 rev. C
Page 2
4. How the first task is calculated
Lantern works out the first task for each scheduled order at the moment the site is activated.
Situation
First task
No administration charted against the order
The first standard time after activation
One or more administrations charted
The first standard time after activation that is also at least the minimum
interval after the latest charted administration
First-task time typed in
That date and time, whatever else is charted. Later tasks follow the
normal schedule.
Minimum intervals at your site were copied from your policy MA-4, section 4: daily and bedtime 16 hours, twice daily
8 hours, three times daily 3 hours, four times daily 3 hours, every 6 hours 5 hours, weekly 6 days.
No task is created for a standard time that passed before activation, whether or not the dose was given.
5. Back-charting
Back-charting records a dose that was given before activation. The user enters the order, date, time, dose and the
initials of the nurse who gave it. It needs the Conversion role, and the order must be Verified first.
The time given can be no more than 72 hours before the time of entry. Earlier times are refused.
A back-charted dose behaves like any other charted dose. It shows on the Administration History with a "B" flag,
feeds the first-task calculation, and counts toward limits, PRN checks and drug counts.
6. Order types that behave differently
6.1 Tapers
A taper is one order with numbered day steps. The step in force is worked out from the taper start date: start date is
Day 1. Charted administrations have no effect on the step. A taper start date may be up to 14 days in the past. When
it is, Lantern creates the earlier steps as overdue tasks unless "Suppress prior tasks" is ticked. The box is clear by
default.
6.2 Quantity limits
Courses such as "x 3 days" or "28 doses" use the Quantity limit field. Each administration charted against the order,
live or back-charted, uses one. The order completes when the limit is reached. The load template fills the field with
the full course.
6.3 One-time orders
A one-time order shows as due now from activation until one administration is charted or the order is discontinued.
6.4 Patches and weekly orders
Weekly orders follow section 4. The removal task for a patch is created when the application is charted in Lantern. A
patch with no charted application has no removal task.
6.5 PRN orders
The interval check and the 24-hour maximum look only at administrations charted in Lantern. The 24-hour look-back
rolls from the time of scanning. With nothing charted, the order shows as available and the 24-hour total is zero. A
nurse who scans a PRN dose too early gets a hard stop and can go on only with a reason code.
6.6 Symptom-triggered orders
CIWA-Ar and COWS scores live in the Assessments tab. Lantern does not carry a score across from paper. An order
tied to a score asks for a new score at the first dose.

--- page 3 of 3 ---
Lantern eMAR 4.2  |  LX-CUT-42 rev. C
Page 3
7. Controlled drug counts
The count module keeps a running balance for each Schedule II to V item. The balance starts when a beginning
count is entered by a pharmacist and witnessed by a nurse. From then on each administration charted for that item,
live or back-charted, lowers the balance by the amount given, at the moment it is charted. Wastage and receipts are
entered separately.
Beginning counts can be entered only before activation. After activation a balance can be changed only by a
discrepancy entry, which needs two users and prints on the monthly discrepancy report.
8. Activation and deactivation
Activation is started by the site administrator and takes 12 to 15 minutes. Nobody can chart while it runs. It applies to
every patient in the building.
Deactivation is possible at any time and takes about 5 minutes. Orders go back to Verified and the worklist empties.
Charting already done stays in Lantern and prints on the Administration History. Nothing is written back to paper.
Reactivation recalculates every first task from what has been charted.
9. Downtime
The Downtime MAR is a PDF for each patient that lists active orders, the last charted dose and the tasks for the next
24 hours. It can be printed on demand, about 6 minutes for a site of 16 beds, or saved on a schedule of every 1 to 12
hours to one downtime computer. The schedule is off at installation. The downtime computer opens saved files
without the network, but it needs its own printer cable and a battery backup.
When Lantern comes back, doses given during downtime are back-charted.
10. Scanning
At the bedside the nurse scans the wristband and then each package. If a package will not scan, the nurse picks
"Manual entry", searches for the drug, and chooses a reason code. If the wristband will not scan, the same route is
open after two identifiers are typed. Manual entry can be used without trying a scan first. The site may require a
second user on manual entry by drug or by schedule. This is off at installation.
Reason codes at installation: package damaged, no barcode, code not recognised, scanner fault, patient asleep or
isolated, emergency, other.
11. Reports
Report
Contents
Administration History
Every administration charted, live and back-charted, with user, time and method (scan or
manual)
Scan Performance
Scan rate by nurse, drug and day. Rate = successful scans divided by scan attempts
Overdue Tasks
Tasks more than 60 minutes past due
Early / PRN Stops
Hard stops shown and the reason codes used to pass them
Count Discrepancies
Every discrepancy entry by item, user and witness
Order Audit
Every change to every order
12. Support
On-site support is as booked. Remote support answers day and night for 14 days from activation, then weekdays
07:00 to 19:00. The standard activation time is 07:00 at change of shift.
```

## MA-4\_medication\_administration\_policy.docx

[Open the file](inputs/MA-4_medication_administration_policy.docx) · Word document, 38 KB

#### Policy MA-4: Medication administration and the paper MAR

Crane Creek Recovery Center. Owner: Director of Nursing. Effective 6/1/2023, reviewed 5/14/2025. To be revised when the eMAR goes live.

##### 1. Purpose and scope

This policy covers every dose given on the 16-bed withdrawal unit by an RN or LPN. The paper MAR is the legal record of medication administration.

##### 2. Writing the MAR

The admitting nurse copies orders to the MAR. A second nurse checks each line against the signed order and initials the line before the first dose, except for a first dose ordered "now".

When a MAR page is full it is recopied. Two nurses check the new page against the old one. The old page is lined through, marked "recopied", dated and kept in the chart.

##### 3. Standard times

| **Frequency**          | **Times**                  |
|------------------------|----------------------------|
| Daily                  | 08:00                      |
| Daily before breakfast | 06:00                      |
| Twice daily            | 08:00, 21:00               |
| Three times daily      | 08:00, 12:00, 17:00        |
| Four times daily       | 08:00, 12:00, 17:00, 21:00 |
| Every 6 hours          | 00:00, 06:00, 12:00, 18:00 |
| Bedtime                | 21:00                      |

A dose may be given from 60 minutes before to 60 minutes after its standard time. The 08:00, 12:00 and 17:00 passes are the heaviest. The 08:00 pass takes both nurses the full window.

##### 4. How early the next dose may be given

When a dose was given late, or a first dose was given on admission, the next dose is not given until the gap below has passed, unless the prescriber orders it.

| **Frequency**           | **Shortest gap** |
|-------------------------|------------------|
| Daily, bedtime          | 16 hours         |
| Twice daily             | 8 hours          |
| Three times daily       | 3 hours          |
| Four times daily        | 3 hours          |
| Every 6 hours           | 5 hours          |
| Weekly patch or capsule | 6 days           |

##### 5. Doses not given

Circle the time, initial it and write the reason. "Refused" closes the dose. A dose put off because the patient was asleep or off the unit stays open and is given as soon as the patient is available.

##### 6. PRN medication

Before giving a PRN dose, check the time of the last dose and the total for the past 24 hours on the MAR. Write the reason, and the effect within one hour. Symptom-triggered lorazepam needs a CIWA-Ar score taken within the past 30 minutes.

##### 7. Holds

Only a prescriber can order or lift a hold. Write HOLD, the prescriber, date and time in the MAR note, and the reason or recheck date.

##### 8. Controlled drugs

Each controlled item has a numbered count sheet. The nurse signs out each dose on the sheet when it is removed. Two nurses count every item at 07:00 and 19:00 and sign. A difference that cannot be explained is reported to the DON and the consultant pharmacist before either nurse leaves.

##### 9. Agency and per diem nurses

Agency nurses read this policy and sign the acknowledgement before their first shift.

##### Appendix A. Taper protocols

Day 1 is the calendar day of the first 08:00 dose. A loading dose or an evening dose before that does not count as Day 1.

| **Day** | **PB-5 phenobarbital**         | **CD-4 chlordiazepoxide** |
|---------|--------------------------------|---------------------------|
| 1       | 64.8 mg four times daily       | 50 mg four times daily    |
| 2       | 48.6 mg four times daily       | 25 mg four times daily    |
| 3       | 32.4 mg four times daily       | 25 mg twice daily         |
| 4       | 16.2 mg four times daily       | 25 mg at bedtime          |
| 5       | 16.2 mg twice daily, then stop | Stopped                   |

Hold the dose and call the prescriber for a respiratory rate under 12, or if the patient is hard to rouse.

## RE\_Lantern\_activation\_dates.eml

[Open the file](inputs/RE_Lantern_activation_dates.eml) · email, 2 KB

```
From: Patricia Anderson <panderson@fieldstoneclinical.com>
To: Ebony Jimenez <ejimenez@cranecreekrecovery.org>
Cc: Darnell Lopez <dlopez@cranecreekrecovery.org>, Homer Hoffman <hhoffman@pinckneypharmacy.com>
Date: Wed, 11 Mar 2026 08:52:00 -0400
Subject: RE: Lantern activation dates

Hi Ebony,

Here is what I can still offer. I need your pick by end of day Monday 3/16 so I can book travel.

  Tue 3/17
  Tue 3/24
  Thu 3/26
  Tue 3/31
  then nothing until Tue 6/16

Whichever you choose, two of us are on site that day and the next two days, 08:00 to 18:00. Phone support is round the clock for two weeks. Most sites activate at 07:00 at change of shift. We can do another time if you tell me when you book, as long as it falls inside our on-site hours.

Release 4.2.1 goes onto your system Wednesday 3/18.

Patricia Anderson
Fieldstone Clinical Systems

-----Original Message-----
From: Homer Hoffman
Sent: Tuesday, March 10, 2026 4:41 PM
To: Ebony Jimenez; Patricia Anderson
Cc: Darnell Lopez
Subject: RE: Lantern activation dates

I'm on site at Crane Creek Tuesdays and Thursdays, 08:00 to 16:30. I have to leave at 16:30, the nursing home in Cayce expects me at 17:00. I'm away Monday 3/23 through Wednesday 3/25 and nobody is covering on site. I can't verify from a laptop, our contract says on the premises.

The new labels for the phenobarbital come Tuesday 3/24 in the afternoon. The technician will put them away in your med room, but someone there will have to test scan them.

April paper MAR pages go to the printer on Friday 3/27 unless you tell me to stop them.

Homer

-----Original Message-----
From: Darnell Lopez
Sent: Tuesday, March 10, 2026 2:15 PM
To: Ebony Jimenez
Cc: Patricia Anderson; Homer Hoffman
Subject: RE: Lantern activation dates

The internet circuit swap is set for Wednesday 3/25, 01:00 to 05:00. The building will be offline for those hours. If it doesn't take, the carrier's backup slot is Friday 3/27, same hours. They said I can move the backup with 5 business days' notice.

I'll be here for activation whichever day it is. The downtime computer is still in its box.

Darnell
```

## barcode\_scan\_test\_2026-03-09.xlsx

[Open the file](inputs/barcode_scan_test_2026-03-09.xlsx) · Excel workbook, 9 KB

**Sheet: Scan test 3-9**

| Pinckney Institutional Pharmacy: bedside scan test, Crane Creek floor stock, 3/9/2026 (H. Hoffman, PharmD) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Result: 54 of 62 items scan (87.1%) |   |   |   |   |   |   |   |
| Item | Description | Sched. | Packaging | Doses given Feb 2026 | Scan result | Reason | Fix and date |
| CC1007 | Phenobarbital 16.2 mg tab | CIV | Repack | 486 | Fail | Repack label has no barcode | New label stock, delivery Tue 3/24 p.m. |
| CC1014 | Phenobarbital 32.4 mg tab | CIV | Repack | 402 | Fail | Repack label has no barcode | New label stock, delivery Tue 3/24 p.m. |
| CC1021 | Phenobarbital 64.8 mg tab | CIV | Unit dose | 171 | Pass |   |   |
| CC1028 | Phenobarbital 130 mg/mL inj | CIV | Vial | 22 | Pass |   |   |
| CC1035 | Buprenorphine-naloxone 8-2 mg film | CIII | Mfr pouch | 418 | Fail | Code not in drug file | Drug file update Thu 3/19 |
| CC1042 | Buprenorphine-naloxone 2-0.5 mg film | CIII | Mfr pouch | 58 | Fail | Code not in drug file | Drug file update Thu 3/19 |
| CC1049 | Chlordiazepoxide 25 mg cap | CIV | Repack | 204 | Fail | Smeared print | Reprint, delivery Fri 3/20 |
| CC1056 | Lorazepam 1 mg tab | CIV | Unit dose | 97 | Pass |   |   |
| CC1063 | Lorazepam 2 mg/mL inj | CIV | Vial | 6 | Pass |   |   |
| CC1070 | Gabapentin 300 mg cap | - | Repack | 219 | Fail | Label wraps round the cup, will not read | Flat bag label, delivery Mon 3/30 |
| CC1077 | Loperamide 2 mg cap | - | Blister | 74 | Fail | Barcode torn at the perforation | Switch supplier, about 4/7 |
| CC1084 | Insulin lispro 100 unit/mL vial | - | Multi-dose vial | 31 | Fail | No patient label to scan | Pen supply, date not set |
| CC1091 | Clonidine 0.1 mg tab | - | Unit dose | 188 | Pass |   |   |
| CC1098 | Clonidine 0.1 mg/24 h patch | - | Mfr pouch | 9 | Pass |   |   |
| CC1105 | Hydroxyzine pamoate 50 mg cap | - | Unit dose | 402 | Pass |   |   |
| CC1112 | Hydroxyzine pamoate 25 mg cap | - | Unit dose | 63 | Pass |   |   |
| CC1119 | Ondansetron ODT 4 mg tab | - | Blister | 176 | Pass |   |   |
| CC1126 | Ondansetron ODT 8 mg tab | - | Blister | 21 | Pass |   |   |
| CC1133 | Trazodone 50 mg tab | - | Unit dose | 214 | Pass |   |   |
| CC1140 | Acetaminophen 325 mg tab | - | Unit dose | 259 | Pass |   |   |
| CC1147 | Ibuprofen 600 mg tab | - | Unit dose | 231 | Pass |   |   |
| CC1154 | Methocarbamol 750 mg tab | - | Unit dose | 118 | Pass |   |   |
| CC1161 | Dicyclomine 20 mg tab | - | Unit dose | 97 | Pass |   |   |
| CC1168 | Thiamine 100 mg tab | - | Unit dose | 186 | Pass |   |   |
| CC1175 | Thiamine 100 mg/mL inj | - | Vial | 92 | Pass |   |   |
| CC1182 | Folic acid 1 mg tab | - | Unit dose | 231 | Pass |   |   |
| CC1189 | Multivitamin tab | - | Unit dose | 233 | Pass |   |   |
| CC1196 | Nicotine 21 mg/24 h patch | - | Mfr pouch | 147 | Pass |   |   |
| CC1203 | Nicotine 14 mg/24 h patch | - | Mfr pouch | 64 | Pass |   |   |
| CC1210 | Nicotine 2 mg gum | - | Blister | 83 | Pass |   |   |
| CC1217 | Amlodipine 5 mg tab | - | Unit dose | 47 | Pass |   |   |
| CC1224 | Amlodipine 10 mg tab | - | Unit dose | 36 | Pass |   |   |
| CC1231 | Lisinopril 10 mg tab | - | Unit dose | 44 | Pass |   |   |
| CC1238 | Lisinopril 20 mg tab | - | Unit dose | 38 | Pass |   |   |
| CC1245 | Metoprolol tartrate 25 mg tab | - | Unit dose | 68 | Pass |   |   |
| CC1252 | Metformin 1,000 mg tab | - | Unit dose | 51 | Pass |   |   |
| CC1259 | Metformin 500 mg tab | - | Unit dose | 34 | Pass |   |   |
| CC1266 | Levothyroxine 50 mcg tab | - | Unit dose | 24 | Pass |   |   |
| CC1273 | Levothyroxine 75 mcg tab | - | Unit dose | 21 | Pass |   |   |
| CC1280 | Pantoprazole 40 mg tab | - | Unit dose | 72 | Pass |   |   |
| CC1287 | Sertraline 50 mg tab | - | Unit dose | 53 | Pass |   |   |
| CC1294 | Sertraline 100 mg tab | - | Unit dose | 41 | Pass |   |   |
| CC1301 | Escitalopram 10 mg tab | - | Unit dose | 37 | Pass |   |   |
| CC1308 | Bupropion XL 150 mg tab | - | Unit dose | 29 | Pass |   |   |
| CC1315 | Quetiapine 50 mg tab | - | Unit dose | 44 | Pass |   |   |
| CC1322 | Mirtazapine 15 mg tab | - | Unit dose | 31 | Pass |   |   |
| CC1329 | Levetiracetam 500 mg tab | - | Unit dose | 48 | Pass |   |   |
| CC1336 | Atorvastatin 40 mg tab | - | Unit dose | 29 | Pass |   |   |
| CC1343 | Cephalexin 500 mg cap | - | Unit dose | 61 | Pass |   |   |
| CC1350 | Nitrofurantoin macro 100 mg cap | - | Unit dose | 23 | Pass |   |   |
| CC1357 | Doxycycline 100 mg cap | - | Unit dose | 27 | Pass |   |   |
| CC1364 | Sulfamethoxazole-trimethoprim DS tab | - | Unit dose | 19 | Pass |   |   |
| CC1371 | Ergocalciferol 50,000 unit cap | - | Unit dose | 6 | Pass |   |   |
| CC1378 | Famotidine 20 mg tab | - | Unit dose | 34 | Pass |   |   |
| CC1385 | Docusate 100 mg cap | - | Unit dose | 42 | Pass |   |   |
| CC1392 | Calcium carbonate 500 mg chew | - | Blister | 39 | Pass |   |   |
| CC1399 | Magnesium oxide 400 mg tab | - | Unit dose | 58 | Pass |   |   |

… (5 more rows in the original file)

## eMAR\_go-live\_T\_Hollis.eml

[Open the file](inputs/eMAR_go-live_T_Hollis.eml) · email, 1 KB

```
From: Thomas Hollis <thollis@cranecreekrecovery.org>
To: Ebony Jimenez <ejimenez@cranecreekrecovery.org>
Date: Tue, 10 Mar 2026 17:26:00 -0400
Subject: eMAR go-live

Ebony,

Good board meeting last night. They're excited about the eMAR and I told them we'd be live by the end of the month.

My preference is the 31st. It gives everybody the most time to get ready.

I also want us to keep the paper MARs going next to the computer for the first two weeks, every dose signed in both places. We did that at my last hospital and it made everyone feel better. If the system loses something we still have it.

I told the board we'd cut medication errors in half by the June meeting. We had 14 event reports in December through February, so 7 or fewer for March through May. Please build that in as the measure.

I'm with the county Wednesday and Thursday and back Friday afternoon. If any of this is a problem I need to know why in plain terms.

Thomas
```

## eMAR\_project\_charter\_CC-IT-07.docx

[Open the file](inputs/eMAR_project_charter_CC-IT-07.docx) · Word document, 38 KB

#### Project charter: eMAR and bedside scanning

Crane Creek Recovery Center, 2140 Monticello Trail, Columbia, SC. Project CC-IT-07. Approved by the steering group February 2, 2026.

##### Why

Crane Creek gives about 6,000 doses a month from paper MARs to adults in medically monitored withdrawal. The 16-bed unit turns over every five to six days, so MARs are rewritten constantly. Lantern eMAR with bedside scanning will replace the paper MAR for every patient.

##### In scope

Medication orders, the MAR, bedside scanning and controlled drug counts. Nursing notes, CIWA-Ar and COWS flowsheets move at a later phase, apart from scores tied to a medication order.

##### Budget

Implementation fee \$61,400, carts and scanners \$18,250, training time \$9,600. A change of activation date made after March 16, or a move to a date past March 31, is billed by Fieldstone at \$7,500.

##### Who decides

| **Person**                                             | **Role**                                                                       |
|--------------------------------------------------------|--------------------------------------------------------------------------------|
| Thomas Hollis, Executive Director                      | Sponsor. Chairs the steering group.                                            |
| Ebony Jimenez, RN, Director of Nursing                 | Owns nursing procedure, staffing and training. Steering group.                 |
| Dr. Ama Bryant, Medical Director                       | Owns orders and admissions. Steering group.                                    |
| Homer Hoffman, PharmD, Pinckney Institutional Pharmacy | Consultant pharmacist. Owns order verification and drug stock. Steering group. |
| Darnell Lopez, Facilities and IT                       | Site administrator for Lantern. Network, carts, printers.                      |
| Nursing informatics                                    | Writes the go-live procedure and runs the evaluation.                          |

##### Readiness requirements

All eight must be met, or waived where the table allows, before the steering group confirms an activation date.

| **No.** | **Requirement**                                                                                                                                                      | **Can it be waived?**                                                          |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| R1      | Every nurse who will chart a live dose has passed both the class and the scan check-off. This includes per diem and agency nurses, for as long as Lantern is in use. | No                                                                             |
| R2      | A superuser is one of the two nurses on every shift that touches the first 72 hours after activation. The DON does not count toward this.                            | No                                                                             |
| R3      | A nurse whose class or superuser course was more than 30 days before her or his first live shift has done the refresher.                                             | No                                                                             |
| R4      | At least 95% of doses given can be scanned at the bedside.                                                                                                           | Yes, by the steering group in writing, with a stated safeguard and an end date |
| R5      | No Severity 1 item is open.                                                                                                                                          | No                                                                             |
| R6      | A pharmacist is on site from the start of final order verification until activation is complete.                                                                     | No                                                                             |
| R7      | No planned network or power outage in the first 72 hours after activation.                                                                                           | No                                                                             |
| R8      | Fieldstone staff are on site at activation and through the first full medication pass in Lantern.                                                                    | No                                                                             |

##### Admissions

Dr. Bryant has agreed to pause admissions from 19:00 the evening before activation until the first full medication pass in Lantern is finished. Callers are offered a place on the next morning or referred to a hospital emergency department if they cannot wait safely.

## medication\_event\_reports\_Dec25-Feb26.csv

[Open the file](inputs/medication_event_reports_Dec25-Feb26.csv) · CSV table, 1 KB

| event\_no | date | shift | stage | what\_happened | ncc\_merp\_category |
|---|---|---|---|---|---|
| ME-25-031 | 12/3/2025 | Night | Transcription | Lisinopril copied as 20 mg, ordered 10 mg. One dose given. | C |
| ME-25-032 | 12/9/2025 | Day | Administration | Hydroxyzine given 4 h after last PRN dose. | C |
| ME-25-033 | 12/17/2025 | Day | Administration | Wrong patient given multivitamin and folic acid. | C |
| ME-25-034 | 12/22/2025 | Night | Ordering | Metformin ordered with Cr 2.1. Caught by pharmacist. | B |
| ME-25-035 | 12/30/2025 | Night | Administration | 21:00 sertraline missed, found at recopy. | C |
| ME-26-001 | 1/6/2026 | Day | Transcription | Taper day miscounted at MAR recopy. Day 3 dose given on Day 4. | D |
| ME-26-002 | 1/14/2026 | Night | Administration | Trazodone given twice, two nurses. | D |
| ME-26-003 | 1/21/2026 | Day | Dispensing | Wrong strength clonidine in bin. Caught at bedside. | B |
| ME-26-004 | 1/29/2026 | Day | Monitoring | BP not taken before clonidine. | C |
| ME-26-005 | 2/4/2026 | Day | Administration | Nicotine patch applied, old patch not removed. | C |
| ME-26-006 | 2/10/2026 | Night | Transcription | Hold on gabapentin not carried to new page. One dose given. | D |
| ME-26-007 | 2/13/2026 | Day | Ordering | Two PRN sleep aids ordered. | B |
| ME-26-008 | 2/19/2026 | Day | Administration | Chlordiazepoxide 12:00 dose signed, not given. Found at the 19:00 count. | C |
| ME-26-009 | 2/26/2026 | Day | Monitoring | CIWA-Ar score not recorded with lorazepam. | C |

## mock\_eMAR\_first\_tasks\_2026-03-10.csv

[Open the file](inputs/mock_eMAR_first_tasks_2026-03-10.csv) · CSV table, 11 KB

| order\_id | mrn | bed | medication | route | order\_type | status | start\_date | first\_task | first\_task\_dose | qty\_limit | qty\_remaining | prn\_24h\_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4402-01 | CC-4402 | 01 | Phenobarbital taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 64.8 mg |   |   |   |
| 4402-02 | CC-4402 | 01 | Thiamine 100 mg/mL inj | IM | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg | 3 | 3 |   |
| 4402-03 | CC-4402 | 01 | Thiamine 100 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg |   |   |   |
| 4402-04 | CC-4402 | 01 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4402-05 | CC-4402 | 01 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4402-06 | CC-4402 | 01 | Amlodipine 5 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 5 mg |   |   |   |
| 4402-07 | CC-4402 | 01 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4402-08 | CC-4402 | 01 | Ondansetron ODT 4 mg tab | SL | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 4 mg |   |   | 0 |
| 4402-09 | CC-4402 | 01 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4402-10 | CC-4402 | 01 | Acetaminophen 325 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 650 mg |   |   | 0 |
| 4397-01 | CC-4397 | 02 | Phenobarbital taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 64.8 mg |   |   |   |
| 4397-02 | CC-4397 | 02 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4397-03 | CC-4397 | 02 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4397-04 | CC-4397 | 02 | Thiamine 100 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg |   |   |   |
| 4397-05 | CC-4397 | 02 | Ergocalciferol 50,000 unit cap | PO | WEEKLY | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 50,000 units |   |   |   |
| 4397-06 | CC-4397 | 02 | Metoprolol tartrate 25 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 25 mg |   |   |   |
| 4397-07 | CC-4397 | 02 | Pantoprazole 40 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-11 06:00 | 40 mg |   |   |   |
| 4397-08 | CC-4397 | 02 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4397-09 | CC-4397 | 02 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4397-10 | CC-4397 | 02 | Ondansetron ODT 4 mg tab | SL | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 4 mg |   |   | 0 |
| 4405-01 | CC-4405 | 03 | Phenobarbital taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 64.8 mg |   |   |   |
| 4405-02 | CC-4405 | 03 | Thiamine 100 mg/mL inj | IM | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg | 3 | 3 |   |
| 4405-03 | CC-4405 | 03 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4405-04 | CC-4405 | 03 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4405-05 | CC-4405 | 03 | Pantoprazole 40 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-11 06:00 | 40 mg |   |   |   |
| 4405-06 | CC-4405 | 03 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4405-07 | CC-4405 | 03 | Ondansetron ODT 4 mg tab | SL | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 4 mg |   |   | 0 |
| 4405-08 | CC-4405 | 03 | Acetaminophen 325 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 650 mg |   |   | 0 |
| 4405-09 | CC-4405 | 03 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4411-01 | CC-4411 | 04 | Phenobarbital 130 mg/mL inj (loading) | IM | ONE-TIME | ACTIVE | 2026-03-10 | 2026-03-10 07:00 | 130 mg | 1 | 1 |   |
| 4411-02 | CC-4411 | 04 | Phenobarbital taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 64.8 mg |   |   |   |
| 4411-03 | CC-4411 | 04 | Thiamine 100 mg/mL inj | IM | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg | 3 | 3 |   |
| 4411-04 | CC-4411 | 04 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4411-05 | CC-4411 | 04 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4411-06 | CC-4411 | 04 | Tuberculin PPD 5 TU/0.1 mL | ID | ONE-TIME | ACTIVE | 2026-03-10 | 2026-03-10 07:00 | 0.1 mL | 1 | 1 |   |
| 4411-07 | CC-4411 | 04 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4411-08 | CC-4411 | 04 | Ondansetron ODT 4 mg tab | SL | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 4 mg |   |   | 0 |
| 4411-09 | CC-4411 | 04 | Acetaminophen 325 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 650 mg |   |   | 0 |
| 4411-10 | CC-4411 | 04 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4406-01 | CC-4406 | 05 | Chlordiazepoxide taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 50 mg |   |   |   |
| 4406-02 | CC-4406 | 05 | Thiamine 100 mg/mL inj | IM | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg | 3 | 3 |   |
| 4406-03 | CC-4406 | 05 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4406-04 | CC-4406 | 05 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4406-05 | CC-4406 | 05 | Ondansetron ODT 8 mg tab | SL | ONE-TIME | ACTIVE | 2026-03-10 | 2026-03-10 07:00 | 8 mg | 1 | 1 |   |
| 4406-06 | CC-4406 | 05 | Lorazepam 1 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 1 mg |   |   | 0 |
| 4406-07 | CC-4406 | 05 | Acetaminophen 325 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 650 mg |   |   | 0 |
| 4406-08 | CC-4406 | 05 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4406-09 | CC-4406 | 05 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4396-01 | CC-4396 | 06 | Chlordiazepoxide taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 50 mg |   |   |   |
| 4396-02 | CC-4396 | 06 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |
| 4396-03 | CC-4396 | 06 | Multivitamin tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 tab |   |   |   |
| 4396-04 | CC-4396 | 06 | Thiamine 100 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 100 mg |   |   |   |
| 4396-05 | CC-4396 | 06 | Lisinopril 20 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 20 mg |   |   |   |
| 4396-06 | CC-4396 | 06 | Atorvastatin 40 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 21:00 | 40 mg |   |   |   |
| 4396-07 | CC-4396 | 06 | Hydroxyzine pamoate 50 mg cap | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4396-08 | CC-4396 | 06 | Trazodone 50 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 50 mg |   |   | 0 |
| 4396-09 | CC-4396 | 06 | Acetaminophen 325 mg tab | PO | PRN | ACTIVE | 2026-03-10 | AVAILABLE | 650 mg |   |   | 0 |
| 4391-01 | CC-4391 | 07 | Phenobarbital taper | PO | TAPER | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 64.8 mg |   |   |   |
| 4391-02 | CC-4391 | 07 | Folic acid 1 mg tab | PO | SCHEDULED | ACTIVE | 2026-03-10 | 2026-03-10 08:00 | 1 mg |   |   |   |

… (59 more rows in the original file)

## mock\_paper\_MAR\_2026-03-10.xlsx

[Open the file](inputs/mock_paper_MAR_2026-03-10.xlsx) · Excel workbook, 31 KB

**Sheet: Active orders**

| Order ID | MRN | Bed | Admitted | Medication | Dose | Route | Frequency / directions | Order start | Limit | MAR note |
|---|---|---|---|---|---|---|---|---|---|---|
| 4402-01 | CC-4402 | 01 | 2026-03-07 13:40 | Phenobarbital taper | per protocol | PO | PB-5 (MA-4 App. A) | 2026-03-08 08:00 |   | Day 1 = 3/8 |
| 4402-02 | CC-4402 | 01 | 2026-03-07 13:40 | Thiamine 100 mg/mL inj | 100 mg | IM | Daily | 2026-03-07 14:30 | x 3 days (3 doses) |   |
| 4402-03 | CC-4402 | 01 | 2026-03-07 13:40 | Thiamine 100 mg tab | 100 mg | PO | Daily | 2026-03-10 08:00 |   | Starts after IM course |
| 4402-04 | CC-4402 | 01 | 2026-03-07 13:40 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-07 13:40 |   |   |
| 4402-05 | CC-4402 | 01 | 2026-03-07 13:40 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-07 13:40 |   |   |
| 4402-06 | CC-4402 | 01 | 2026-03-07 13:40 | Amlodipine 5 mg tab | 5 mg | PO | Daily | 2026-03-08 08:00 |   |   |
| 4402-07 | CC-4402 | 01 | 2026-03-07 13:40 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-07 14:15 | Max 200 mg / 24 h |   |
| 4402-08 | CC-4402 | 01 | 2026-03-07 13:40 | Ondansetron ODT 4 mg tab | 4 mg | SL | q6h PRN nausea | 2026-03-07 14:15 | Max 16 mg / 24 h |   |
| 4402-09 | CC-4402 | 01 | 2026-03-07 13:40 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-07 14:15 | Max 100 mg / 24 h |   |
| 4402-10 | CC-4402 | 01 | 2026-03-07 13:40 | Acetaminophen 325 mg tab | 650 mg | PO | q6h PRN pain/fever | 2026-03-07 14:15 | Max 2,000 mg / 24 h |   |
| 4397-01 | CC-4397 | 02 | 2026-03-06 14:20 | Phenobarbital taper | per protocol | PO | PB-5 (MA-4 App. A) | 2026-03-07 08:00 |   | Day 1 = 3/7 |
| 4397-02 | CC-4397 | 02 | 2026-03-06 14:20 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-06 14:20 |   |   |
| 4397-03 | CC-4397 | 02 | 2026-03-06 14:20 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-06 14:20 |   |   |
| 4397-04 | CC-4397 | 02 | 2026-03-06 14:20 | Thiamine 100 mg tab | 100 mg | PO | Daily | 2026-03-09 08:00 |   |   |
| 4397-05 | CC-4397 | 02 | 2026-03-06 14:20 | Ergocalciferol 50,000 unit cap | 50,000 units | PO | Weekly | 2026-03-08 08:25 |   |   |
| 4397-06 | CC-4397 | 02 | 2026-03-06 14:20 | Metoprolol tartrate 25 mg tab | 25 mg | PO | BID | 2026-03-06 20:00 |   | Hold for SBP &lt; 100 or HR &lt; 55 |
| 4397-07 | CC-4397 | 02 | 2026-03-06 14:20 | Pantoprazole 40 mg tab | 40 mg | PO | Daily 0600 | 2026-03-07 06:00 |   | Before breakfast |
| 4397-08 | CC-4397 | 02 | 2026-03-06 14:20 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-06 14:55 | Max 200 mg / 24 h |   |
| 4397-09 | CC-4397 | 02 | 2026-03-06 14:20 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-06 14:55 | Max 100 mg / 24 h |   |
| 4397-10 | CC-4397 | 02 | 2026-03-06 14:20 | Ondansetron ODT 4 mg tab | 4 mg | SL | q6h PRN nausea | 2026-03-06 14:55 | Max 16 mg / 24 h |   |
| 4405-01 | CC-4405 | 03 | 2026-03-08 11:15 | Phenobarbital taper | per protocol | PO | PB-5 (MA-4 App. A) | 2026-03-09 08:00 |   | Day 1 = 3/9 |
| 4405-02 | CC-4405 | 03 | 2026-03-08 11:15 | Thiamine 100 mg/mL inj | 100 mg | IM | Daily | 2026-03-08 12:20 | x 3 days (3 doses) |   |
| 4405-03 | CC-4405 | 03 | 2026-03-08 11:15 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-08 11:15 |   |   |
| 4405-04 | CC-4405 | 03 | 2026-03-08 11:15 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-08 11:15 |   |   |
| 4405-05 | CC-4405 | 03 | 2026-03-08 11:15 | Pantoprazole 40 mg tab | 40 mg | PO | Daily 0600 | 2026-03-09 06:00 |   | Before breakfast |
| 4405-06 | CC-4405 | 03 | 2026-03-08 11:15 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-08 11:50 | Max 200 mg / 24 h |   |
| 4405-07 | CC-4405 | 03 | 2026-03-08 11:15 | Ondansetron ODT 4 mg tab | 4 mg | SL | q6h PRN nausea | 2026-03-08 11:50 | Max 16 mg / 24 h |   |
| 4405-08 | CC-4405 | 03 | 2026-03-08 11:15 | Acetaminophen 325 mg tab | 650 mg | PO | q6h PRN pain/fever | 2026-03-08 11:50 | Max 2,000 mg / 24 h |   |
| 4405-09 | CC-4405 | 03 | 2026-03-08 11:15 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-08 11:50 | Max 100 mg / 24 h |   |
| 4411-01 | CC-4411 | 04 | 2026-03-10 00:55 | Phenobarbital 130 mg/mL inj (loading) | 130 mg | IM | x1 | 2026-03-10 01:40 | 1 dose | Load before PB-5 |
| 4411-02 | CC-4411 | 04 | 2026-03-10 00:55 | Phenobarbital taper | per protocol | PO | PB-5 (MA-4 App. A) | 2026-03-10 08:00 |   | Day 1 = 3/10 |
| 4411-03 | CC-4411 | 04 | 2026-03-10 00:55 | Thiamine 100 mg/mL inj | 100 mg | IM | Daily | 2026-03-10 01:50 | x 3 days (3 doses) | First dose now |
| 4411-04 | CC-4411 | 04 | 2026-03-10 00:55 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-10 02:00 |   | First dose now |
| 4411-05 | CC-4411 | 04 | 2026-03-10 00:55 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-10 02:00 |   | First dose now |
| 4411-06 | CC-4411 | 04 | 2026-03-10 00:55 | Tuberculin PPD 5 TU/0.1 mL | 0.1 mL | ID | x1 | 2026-03-10 08:00 | 1 dose | Place on day shift 3/10 |
| 4411-07 | CC-4411 | 04 | 2026-03-10 00:55 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-10 01:30 | Max 200 mg / 24 h |   |
| 4411-08 | CC-4411 | 04 | 2026-03-10 00:55 | Ondansetron ODT 4 mg tab | 4 mg | SL | q6h PRN nausea | 2026-03-10 01:30 | Max 16 mg / 24 h |   |
| 4411-09 | CC-4411 | 04 | 2026-03-10 00:55 | Acetaminophen 325 mg tab | 650 mg | PO | q6h PRN pain/fever | 2026-03-10 01:30 | Max 2,000 mg / 24 h |   |
| 4411-10 | CC-4411 | 04 | 2026-03-10 00:55 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-10 01:30 | Max 100 mg / 24 h |   |
| 4406-01 | CC-4406 | 05 | 2026-03-08 13:50 | Chlordiazepoxide taper | per protocol | PO | CD-4 (MA-4 App. A) | 2026-03-09 08:00 |   | Day 1 = 3/9 |
| 4406-02 | CC-4406 | 05 | 2026-03-08 13:50 | Thiamine 100 mg/mL inj | 100 mg | IM | Daily | 2026-03-08 14:35 | x 3 days (3 doses) |   |
| 4406-03 | CC-4406 | 05 | 2026-03-08 13:50 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-08 13:50 |   |   |
| 4406-04 | CC-4406 | 05 | 2026-03-08 13:50 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-08 13:50 |   |   |
| 4406-05 | CC-4406 | 05 | 2026-03-08 13:50 | Ondansetron ODT 8 mg tab | 8 mg | SL | x1 | 2026-03-09 23:50 | 1 dose | Vomiting |
| 4406-06 | CC-4406 | 05 | 2026-03-08 13:50 | Lorazepam 1 mg tab | 1 mg | PO | q2h PRN CIWA-Ar 10 or higher | 2026-03-08 14:25 | Max 8 mg / 24 h |   |
| 4406-07 | CC-4406 | 05 | 2026-03-08 13:50 | Acetaminophen 325 mg tab | 650 mg | PO | q6h PRN pain/fever | 2026-03-08 14:25 | Max 2,000 mg / 24 h |   |
| 4406-08 | CC-4406 | 05 | 2026-03-08 13:50 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-08 14:25 | Max 200 mg / 24 h |   |
| 4406-09 | CC-4406 | 05 | 2026-03-08 13:50 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-08 14:25 | Max 100 mg / 24 h |   |
| 4396-01 | CC-4396 | 06 | 2026-03-06 11:05 | Chlordiazepoxide taper | per protocol | PO | CD-4 (MA-4 App. A) | 2026-03-07 08:00 |   | Day 1 = 3/7 |
| 4396-02 | CC-4396 | 06 | 2026-03-06 11:05 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-06 11:05 |   |   |
| 4396-03 | CC-4396 | 06 | 2026-03-06 11:05 | Multivitamin tab | 1 tab | PO | Daily | 2026-03-06 11:05 |   |   |
| 4396-04 | CC-4396 | 06 | 2026-03-06 11:05 | Thiamine 100 mg tab | 100 mg | PO | Daily | 2026-03-09 08:00 |   |   |
| 4396-05 | CC-4396 | 06 | 2026-03-06 11:05 | Lisinopril 20 mg tab | 20 mg | PO | Daily | 2026-03-07 08:00 |   | HOLD per Dr. Bryant 3/8 18:10. Cr 1.9, recheck 3/11 |
| 4396-06 | CC-4396 | 06 | 2026-03-06 11:05 | Atorvastatin 40 mg tab | 40 mg | PO | HS | 2026-03-06 20:00 |   |   |
| 4396-07 | CC-4396 | 06 | 2026-03-06 11:05 | Hydroxyzine pamoate 50 mg cap | 50 mg | PO | q6h PRN anxiety | 2026-03-06 11:40 | Max 200 mg / 24 h |   |
| 4396-08 | CC-4396 | 06 | 2026-03-06 11:05 | Trazodone 50 mg tab | 50 mg | PO | PRN at bedtime for sleep, may repeat x1 | 2026-03-06 11:40 | Max 100 mg / 24 h |   |
| 4396-09 | CC-4396 | 06 | 2026-03-06 11:05 | Acetaminophen 325 mg tab | 650 mg | PO | q6h PRN pain/fever | 2026-03-06 11:40 | Max 2,000 mg / 24 h |   |
| 4391-01 | CC-4391 | 07 | 2026-03-05 16:45 | Phenobarbital taper | per protocol | PO | PB-5 (MA-4 App. A) | 2026-03-06 08:00 |   | Day 1 = 3/6 |
| 4391-02 | CC-4391 | 07 | 2026-03-05 16:45 | Folic acid 1 mg tab | 1 mg | PO | Daily | 2026-03-05 16:45 |   |   |

… (59 more rows in the original file)

**Sheet: Administrations**

| Order ID | MRN | Medication | Date / time | Dose | Status | Initials (emp. no.) | Comment |
|---|---|---|---|---|---|---|---|
| 4390-01 | CC-4390 | Clonidine 0.1 mg/24 h patch | 2026-03-05 10:15 | 1 patch | Given | N10 |   |
| 4390-07 | CC-4390 | Methocarbamol 750 mg tab | 2026-03-05 12:34 | 750 mg | Given | N10 |   |
| 4390-06 | CC-4390 | Ibuprofen 600 mg tab | 2026-03-05 12:55 | 600 mg | Given | N10 |   |
| 4390-05 | CC-4390 | Hydroxyzine pamoate 50 mg cap | 2026-03-05 14:43 | 50 mg | Given | N10 |   |
| 4391-09 | CC-4391 | Trazodone 50 mg tab | 2026-03-05 21:25 | 50 mg | Given | N09 |   |
| 4391-08 | CC-4391 | Ibuprofen 600 mg tab | 2026-03-05 21:46 | 600 mg | Given | N09 |   |
| 4391-07 | CC-4391 | Hydroxyzine pamoate 50 mg cap | 2026-03-05 23:57 | 50 mg | Given | N09 |   |
| 4390-05 | CC-4390 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 00:56 | 50 mg | Given | N07 |   |
| 4390-06 | CC-4390 | Ibuprofen 600 mg tab | 2026-03-06 01:32 | 600 mg | Given | N07 |   |
| 4390-07 | CC-4390 | Methocarbamol 750 mg tab | 2026-03-06 05:08 | 750 mg | Given | N07 |   |
| 4390-03 | CC-4390 | Levothyroxine 50 mcg tab | 2026-03-06 06:34 | 50 mcg | Given | N07 |   |
| 4391-01 | CC-4391 | Phenobarbital taper | 2026-03-06 08:03 | 64.8 mg | Given | N01 |   |
| 4391-03 | CC-4391 | Multivitamin tab | 2026-03-06 08:03 | 1 tab | Given | N01 |   |
| 4391-02 | CC-4391 | Folic acid 1 mg tab | 2026-03-06 08:05 | 1 mg | Given | N01 |   |
| 4391-06 | CC-4391 | Sertraline 50 mg tab | 2026-03-06 08:05 | 50 mg | Given | N01 |   |
| 4391-05 | CC-4391 | Amlodipine 10 mg tab | 2026-03-06 08:06 | 10 mg | Given | N01 |   |
| 4390-04 | CC-4390 | Lisinopril 10 mg tab | 2026-03-06 08:12 | 10 mg | Given | N03 |   |
| 4390-02 | CC-4390 | Buprenorphine-naloxone 8-2 mg film | 2026-03-06 08:13 | 1 film | Given | N03 |   |
| 4395-01 | CC-4395 | Clonidine 0.1 mg/24 h patch | 2026-03-06 09:40 | 1 patch | Given | N03 |   |
| 4390-05 | CC-4390 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 10:37 | 50 mg | Given | N03 |   |
| 4391-01 | CC-4391 | Phenobarbital taper | 2026-03-06 12:12 | 64.8 mg | Given | N01 |   |
| 4395-06 | CC-4395 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 12:25 | 50 mg | Given | N03 |   |
| 4395-05 | CC-4395 | Methocarbamol 750 mg tab | 2026-03-06 12:35 | 750 mg | Given | N03 |   |
| 4390-06 | CC-4390 | Ibuprofen 600 mg tab | 2026-03-06 13:13 | 600 mg | Given | N03 |   |
| 4396-09 | CC-4396 | Acetaminophen 325 mg tab | 2026-03-06 14:20 | 650 mg | Given | N01 |   |
| 4396-07 | CC-4396 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 14:26 | 50 mg | Given | N01 |   |
| 4395-08 | CC-4395 | Ibuprofen 600 mg tab | 2026-03-06 14:28 | 600 mg | Given | N03 |   |
| 4395-07 | CC-4395 | Dicyclomine 20 mg tab | 2026-03-06 15:16 | 20 mg | Given | N03 |   |
| 4391-08 | CC-4391 | Ibuprofen 600 mg tab | 2026-03-06 15:46 | 600 mg | Given | N01 |   |
| 4391-07 | CC-4391 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 16:16 | 50 mg | Given | N01 |   |
| 4391-01 | CC-4391 | Phenobarbital taper | 2026-03-06 16:41 | 64.8 mg | Given | N01 |   |
| 4390-07 | CC-4390 | Methocarbamol 750 mg tab | 2026-03-06 16:58 | 750 mg | Given | N03 |   |
| 4398-07 | CC-4398 | Dicyclomine 20 mg tab | 2026-03-06 19:11 | 20 mg | Given | N07 |   |
| 4397-10 | CC-4397 | Ondansetron ODT 4 mg tab | 2026-03-06 19:24 | 4 mg | Given | N02 |   |
| 4397-08 | CC-4397 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 20:01 | 50 mg | Given | N02 |   |
| 4398-05 | CC-4398 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 20:27 | 50 mg | Given | N07 |   |
| 4396-06 | CC-4396 | Atorvastatin 40 mg tab | 2026-03-06 20:44 | 40 mg | Given | N02 |   |
| 4399-02 | CC-4399 | Cephalexin 500 mg cap | 2026-03-06 20:52 | 500 mg | Given | N07 |   |
| 4398-01 | CC-4398 | Nitrofurantoin macro 100 mg cap | 2026-03-06 21:09 | 100 mg | Given | N07 |   |
| 4395-03 | CC-4395 | Metformin 1,000 mg tab | 2026-03-06 21:10 | 1,000 mg | Given | N07 |   |
| 4397-06 | CC-4397 | Metoprolol tartrate 25 mg tab | 2026-03-06 21:16 | 25 mg | Given | N02 |   |
| 4396-08 | CC-4396 | Trazodone 50 mg tab | 2026-03-06 21:20 | 50 mg | Given | N02 |   |
| 4391-01 | CC-4391 | Phenobarbital taper | 2026-03-06 21:21 | 64.8 mg | Given | N02 |   |
| 4391-09 | CC-4391 | Trazodone 50 mg tab | 2026-03-06 21:22 | 50 mg | Given | N02 |   |
| 4397-09 | CC-4397 | Trazodone 50 mg tab | 2026-03-06 21:25 | 50 mg | Given | N02 |   |
| 4390-02 | CC-4390 | Buprenorphine-naloxone 8-2 mg film | 2026-03-06 21:37 | 1 film | Given | N07 |   |
| 4399-07 | CC-4399 | Hydroxyzine pamoate 50 mg cap | 2026-03-06 21:57 | 50 mg | Given | N07 |   |
| 4399-08 | CC-4399 | Dicyclomine 20 mg tab | 2026-03-06 23:16 | 20 mg | Given | N07 |   |
| 4398-06 | CC-4398 | Clonidine 0.1 mg tab | 2026-03-06 23:40 | 0.1 mg | Given | N07 |   |
| 4399-05 | CC-4399 | Ibuprofen 600 mg tab | 2026-03-07 00:14 | 600 mg | Given | N07 |   |
| 4399-06 | CC-4399 | Clonidine 0.1 mg tab | 2026-03-07 01:11 | 0.1 mg | Given | N07 |   |
| 4390-05 | CC-4390 | Hydroxyzine pamoate 50 mg cap | 2026-03-07 01:25 | 50 mg | Given | N07 |   |
| 4390-06 | CC-4390 | Ibuprofen 600 mg tab | 2026-03-07 01:51 | 600 mg | Given | N07 |   |
| 4396-09 | CC-4396 | Acetaminophen 325 mg tab | 2026-03-07 02:57 | 650 mg | Given | N02 |   |
| 4391-07 | CC-4391 | Hydroxyzine pamoate 50 mg cap | 2026-03-07 03:50 | 50 mg | Given | N02 |   |
| 4397-07 | CC-4397 | Pantoprazole 40 mg tab | 2026-03-07 05:38 | 40 mg | Given | N02 |   |
| 4391-08 | CC-4391 | Ibuprofen 600 mg tab | 2026-03-07 05:50 | 600 mg | Given | N02 |   |
| 4390-03 | CC-4390 | Levothyroxine 50 mcg tab | 2026-03-07 06:08 | 50 mcg | Given | N07 |   |
| 4399-03 | CC-4399 | Levothyroxine 75 mcg tab | 2026-03-07 06:24 | 75 mcg | Given | N07 |   |

… (352 more rows in the original file)

**Sheet: About**

- Paper MAR transcription for the mock cutover
- Snapshot: Tuesday 3/10/2026 07:00. 14 patients in house.
- Keyed from the paper MARs on 3/10 by the day charge nurse (T. Papadakis) and checked by the DON. Patient names removed for the project folder.
- Active orders: every line still open on a paper MAR at 07:00.
- Administrations: every dose signed, refused or circled since admission, through 07:00 on 3/10.
- Times are as written on the paper MAR.

## nurse\_schedule\_Mar15-Apr11.xlsx

[Open the file](inputs/nurse_schedule_Mar15-Apr11.xlsx) · Excel workbook, 8 KB

**Sheet: Mar 15 - Apr 11**

| Crane Creek Recovery Center: nursing schedule, posted 3/6/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D = 07:00-19:00   N = 19:00-07:00, listed on the day it starts   Two nurses per shift, at least one RN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Sun | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Mon | Tue | Wed | Thu | Fri |
| Nurse | Lic. | Super-user | 3/15 | 3/16 | 3/17 | 3/18 | 3/19 | 3/20 | 3/21 | 3/22 | 3/23 | 3/24 | 3/25 | 3/26 | 3/27 |
| N01  T. Papadakis (day charge) | RN | Y |   | D | D |   | D |   |   |   | D |   |   | D | D |
| N02  J. Sandoval (night charge) | RN | Y | N |   |   | N | N |   |   |   | N |   |   | N | N |
| N03 | RN |   |   | D |   | D |   | D |   |   | D | D |   | D |   |
| N04 | RN | Y | D |   |   | D |   |   | D | D |   |   | D |   |   |
| N05 | LPN |   |   |   | D |   | D |   | D | D |   | D |   |   | D |
| N06 | RN |   |   |   | N |   |   | N |   |   |   | N |   | N |   |
| N07 | LPN |   | N |   | N |   |   |   | N | N |   |   | N |   | N |
| N08  M. Jordan | LPN |   |   | N |   | N |   | N |   |   | N | N |   |   |   |
| N09 | RN | Y |   | N |   |   |   |   | N | N |   |   | N |   | PTO |
| N10 (per diem) | RN |   | D |   |   |   |   | D |   |   |   |   | D |   |   |
| N11 (per diem) | RN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N12 | LPN |   | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA | LOA |
| AGENCY (open, to be assigned) | RN |   |   |   |   |   | N |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scheduling rules**

- Scheduling rules in force (nursing staffing plan, rev. 1/2026)
- 1. No more than three 12-hour shifts in a row.
- 2. At least 10 hours off between any two pieces of work, training and project time included.
- 3. No switching between days and nights inside a Sunday to Saturday week.
- 4. No more than 48 hours in a Sunday to Saturday week. Anything over 40 needs the DON's sign-off.
- 5. Approved PTO and leave are not called back.
- 6. At least one RN on every shift. An LPN cannot cover an RN slot.
- 7. Project or training time under 6 hours is not a shift for rules 1 and 3. It does count toward hours and toward the 10 hours off.
- 8. Agency slots can be released without charge up to 72 hours ahead. The agency sends whoever is free and names the nurse the day before.

## training\_tracker.xlsx

[Open the file](inputs/training_tracker.xlsx) · Excel workbook, 7 KB

**Sheet: Tracker**

| Emp. no. | Name | Lic. | Course | Class date | Scan check-off date | Check-off result | Class status | Notes |
|---|---|---|---|---|---|---|---|---|
| DON | E. Jimenez | RN | Superuser course | 2026-03-03 | 2026-03-04 | Pass | Complete |   |
| N01 | T. Papadakis | RN | Superuser course | 2026-03-03 | 2026-03-04 | Pass | Complete |   |
| N02 | J. Sandoval | RN | Superuser course | 2026-03-03 | 2026-03-04 | Pass | Complete |   |
| N03 |   | RN | Nurse class | 2026-02-24 | 2026-02-25 | Pass | Complete |   |
| N04 |   | RN | Superuser course | 2026-03-03 | 2026-03-04 | Pass | Complete |   |
| N05 |   | LPN | Nurse class | 2026-02-24 | 2026-02-25 | Pass | Complete |   |
| N06 |   | RN | Nurse class | 2026-03-05 |   |   | Complete | Cart 2 scanner down 3/6, to be rebooked |
| N07 |   | LPN | Nurse class | 2026-02-19 | 2026-03-09 | Pass | Complete | Repeat. First try 2/20 not passed |
| N08 | M. Jordan | LPN | Nurse class | 2026-02-19 | 2026-02-20 | Pass | Complete |   |
| N09 |   | RN | Superuser course | 2026-03-03 | 2026-03-04 | Pass | Complete |   |
| N10 |   | RN | Nurse class | 2026-02-24 | 2026-02-25 | Pass | Complete | Per diem |
| N11 |   | RN |   |   |   |   | Not started | Per diem. Could not make Feb or early March dates |
| N12 |   | LPN |   |   |   |   | Not started | On leave through 3/29 |
| Nurses complete: 10 of 12 (83%), as of 3/10/2026 |   |   |   |   |   |   |   |   |

**Sheet: Sessions left**

| Session | Date | Time | Length | Leader | Notes |
|---|---|---|---|---|---|
| Nurse class | Thu 3/12/2026 | 13:00 | 3 h | T. Papadakis | Training room |
| Nurse class | Thu 3/19/2026 | 09:00 | 3 h | N04 | Training room. Last one on the calendar |
| Scan check-off | Wed 3/18/2026 | 14:00 | 45 min | T. Papadakis | Cart 1 |
| Scan check-off | Thu 3/19/2026 | 14:00 | 45 min | N04 | Cart 1 |
| Refresher | Any time | n/a | 30 min | Self-paced | Online module with a 10-question quiz |
| One-to-one class or check-off | By arrangement | n/a | 3 h / 45 min | Any superuser | Superuser must be on site and not counted in floor staffing |
