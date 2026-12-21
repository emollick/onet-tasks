# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HR\_note\_DContreras\_2026-07-01.eml

[Open the file](inputs/HR_note_DContreras_2026-07-01.eml) · email, 2 KB

```
From: Deepa Contreras <dcontreras@carriganfluid.com>
To: Jennifer Vasquez <jvasquez@carriganfluid.com>
Cc: Kavita Richards <krichards@carriganfluid.com>
Date: Wed, 01 Jul 2026 08:14:22 -0400
Subject: Jacqueline H. - HR side

Hi both,

Here's what I have on Jacqueline, and what I'd like to do.

Jacqueline Haddad, employee 104882. Second shift quality supervisor, Plant 2, since 2019. Salaried. Shift is 2 to 10, and she usually stays a few minutes for handover. No discipline on file. She was off the week of June 8 (Mon 6/8 to Fri 6/12), approved PTO, at her parents' place up in Marquette. Like everyone in plant quality she's off for shutdown and back Monday 7/13.

Her two team leads and the quality techs are hourly and in the UAW unit. First shift is the same setup.

What I'd like to do:

1. Call her at home Monday 7/6 at 9, tell her what's been reported and get her side while it's fresh.
2. Put her on paid leave the same morning. I change her status in Workday and the rest happens on its own: account off, badge off, laptop picked up.
3. Ask her to drop off her phone. She's on the stipend plan so it's her own phone, but it has work email and Teams on it, so I'd think we can have the lab copy it.

I'd rather not have her walk back in on the 13th with this hanging over everyone.

One other thing, since somebody will ask. The Q2 quality bonus pays July 24. First pass yield is 40% of it. Supervisors on both shifts are in that plan, and so is Doug. IT is not.

Let me know if Monday works.

Deepa

Deepa Contreras
HR Business Partner, Plant 2
Carrigan Fluid Systems, Inc. | Flint, MI
```

## Hotline\_report\_HL-2026-0147.pdf

[Open the file](inputs/Hotline_report_HL-2026-0147.pdf) · PDF, 3 KB

```
ClearPath Ethics Line. Confidential to the client's named recipients.
Page 1
ClearPath Ethics Line
Report HL-2026-0147
Client
Carrigan Fluid Systems, Inc.
Received
Monday, June 29, 2026, 7:12 PM Eastern, web form
Location named
Plant 2, Dort Highway, Flint, MI
Category chosen
Falsified records
Reporter
Anonymous. Says they are a current employee
Reporter callback
Reporter can check messages with their report key. No messages yet
Released to
J. Vasquez, K. Richards, June 30, 2026, 8:00 AM
What happened?
at plant 2 the leak test fails are getting changed to pass in the computer. jacqueline haddad on
seconds. this has been going on since at least may. parts that were in the red bin end up on the pallet. i
have seen the bin empty at end of shift when i know there was 8 or 10 in it and nobody retested nothing
these are BRAKE hoses
How do you know?
i work near there. you can see it on the screen when it gets changed it comes up with her login. ask
anybody on seconds they all know her number so dont let them tell you they never heard of it
Who else knows about this?
quality knows. doug harvey got told in may about the numbers being too good and he said good
numbers are good numbers
Have you told anyone at the company?
no because of the above
Is there any document or other evidence?
the stands keep there own record. thats all i will say
Follow-up questions left for the reporter
None as of release.
```

## Huron\_Ridge\_retainer\_terms.pdf

[Open the file](inputs/Huron_Ridge_retainer_terms.pdf) · PDF, 3 KB

```
Huron Ridge Forensics LLC, HRF-R-2291
Page 1
Huron Ridge Forensics LLC, Ann Arbor, Michigan
Incident and investigation retainer, summary of terms
Client
Carrigan Fluid Systems, Inc., Office of General Counsel, attention Kavita Richards
Agreement
HRF-R-2291
Term
January 1 to December 31, 2026
Prepaid hours
40. Used to date: 0
1. Activation
The retainer is activated by written notice from the Office of General Counsel, with a one-paragraph
description of the matter. Email is fine. The clock starts when the notice is received.
2. Response
A named examiner calls back within 4 hours. Remote work can begin the next business day. On site in
Genesee County by the start of the second business day after notice. Weekends and federal holidays,
including observed holidays, are not business days.
3. People and hours
Up to two examiners. On-site work is charged at a minimum of 8 hours per examiner per day, travel
included. Remote work is charged by the quarter hour. Hours past the prepaid 40 need a signed
change order.
4. What we bring
Two imagers, write blockers, memory and live response tools, 40 TB of encrypted storage. SQL Server
and mobile device specialists are available remotely with one business day of notice.
5. How we work with counsel
We take direction from the Office of General Counsel and report to it. Notes and drafts are kept on our
side and marked as counsel directs.
6. Independence
We have checked for conflicts with Halvorsen Truck and Brightwell Test Systems and have none.
```

## Lab\_times\_and\_availability.xlsx

[Open the file](inputs/Lab_times_and_availability.xlsx) · Excel workbook, 9 KB

**Sheet: Time and space**

| Digital forensics lab: planning times |   |   |   |   |   |
|---|---|---|---|---|---|
| Hours are one examiner, start to hash verified, from jobs in 2024 to 2026 |   |   |   |   |   |
| Register ID | Job | Where | Hours | GB | Note |
| S-03 | HMI live capture (memory, overlay, logs), per HMI | Plant 2 floor | 2 | 22 | At the panel the whole time |
| S-03 | HMI disk image, powered off, per HMI | Plant 2 floor | 1.5 | 64 |   |
| S-04 | Curve store copy, per controller | Plant 2 floor | 1 | 5 | Over the service port, read only |
| S-05 | RG-2 log and config export | Plant 2 floor | 1 | 0.1 |   |
| S-06 | Video export, targeted | HQ security room | 0.5 | 1.1 | 0.5 h set-up per visit plus 0.25 h per camera-hour. GB is per camera-hour |
| S-06 | Video export, all cameras, full 24 days | HQ security room | 64 | 19400 |   |
| S-07 | Badge report | HQ | 0.5 | 0.1 |   |
| S-01 | QTrace tables and audit columns, read-only account | HQ | 4 | 60 |   |
| S-02 | QTrace app server image | HQ | 4 | 180 |   |
| B-01 | Log backup set, copy and hash | HQ | 1.5 | 90 | Retention change itself is 10 minutes for the backup admin |
| B-02 | Restore points, copy and hash | HQ | 2 | 640 | Same |
| B-02 | Restore one point and compare to live | HQ | 1.5 | 60 | Per point |
| B-03 | Snapshot export | HQ | 2 | 180 |   |
| S-08 | 6am csv files from share, plus mail copies | HQ | 1 | 0.2 |   |
| S-09 | Entra sign-ins and unified audit log export | HQ or remote | 1.5 | 2 |   |
| S-09 | Mailbox and OneDrive, per person | HQ or remote | 2 | 40 |   |
| S-11 | SIEM pulls: DC, VPN, servers | HQ or remote | 3 | 15 |   |
| S-12 | EDR telemetry export, per host | HQ or remote | 1.5 | 4 |   |
| S-13 | QL-WS-07 disk image | Plant 2 floor or lab | 3 | 512 | 0.5 h hands on if taken to the lab, rest runs alone |
| S-14 | Laptop disk image, each | Lab | 3 | 512 | 0.5 h hands on, rest runs alone |
| S-15 | Override binder, photograph and index | Plant 2 floor | 1.5 | 1 |   |
| S-16 | Punches and PTO | HQ | 0.5 | 0.1 |   |
| S-17 | Pallet and shipment history for a serial list | HQ | 1 | 0.1 |   |
| S-19 | File share image, quality | HQ | 3 | 900 |   |
| S-20 | Label printer job logs | Plant 2 floor | 1.5 | 0.1 |   |

**Sheet: July availability**

| Who is around, July 2 to 10 |   |   |   |
|---|---|---|---|
| When | Who | Hours | Note |
| Thu 7/2 | J. Harper | 13:00 to 21:00 |   |
| Fri 7/3 | J. Harper | Off | Company holiday |
| Sat 7/4 | J. Harper | 06:00 to 10:00 |   |
| Sun 7/5 | J. Harper | Off |   |
| Mon 7/6 | J. Harper | 07:00 to 17:00 |   |
| Tue 7/7 | J. Harper | 07:00 to 17:00 |   |
| Wed 7/8 | J. Harper | Not available | Subpoena, Genesee County Circuit Court, all day |
| Thu 7/9 | J. Harper | 07:00 to 17:00 |   |
| Fri 7/10 | J. Harper | 07:00 to 17:00 |   |
| Every day | Security desk officer, HQ | 24 hours | One on duty. Trained on video export, not on hashing or forms |
| Thu 7/2, Mon 7/6 on | B. McCoy | 08:00 to 17:00, on call after | On call through the holiday weekend |
| 7/2, 7/4, 7/6 to 7/10 | Plant 2 escort | See K. Howell's notice | One escort, one group at a time |

**Sheet: Kit**

| Kit on hand 7/1 |   |   |
|---|---|---|
| Item | Qty | State |
| Portable imager, 2 bay | 1 | OK |
| Write blocker, SATA/NVMe | 2 | OK |
| Live capture USB kit | 2 | OK, both wiped 6/24 |
| Evidence NAS, 24 TB | 1 | 6.2 TB free |
| Evidence drives, 4 TB, sealed | 6 | OK |
| Evidence locker | 1 | HQ lab, two keys: J. Harper, J. Vasquez |

## P2\_outage\_and\_access\_notice.pdf

[Open the file](inputs/P2_outage_and_access_notice.pdf) · PDF, 3 KB

```
Plant 2 Controls and Facilities, notice 26-14
Page 1
Carrigan Fluid Systems, Plant 2
Power outage Sunday July 5 and floor access through July 10
From
Keith Howell, Controls and Facilities Engineering
To
Plant 2 leads, Maintenance, IT, Shipping, Corporate Security
Issued
Monday, June 29, 2026
The main switchgear in Plant 2 gets replaced on Sunday, July 5. The building feed is off from 06:00 to
18:00. The utility crew and the contractor are booked and the date cannot move. Temporary power on
site is for the contractor's tools and emergency lighting only.
What goes off
Everything on the production side: stands, HMIs, controllers, control cabinets, the quality lab, plant
offices and floor network. My crew takes equipment down in order starting Saturday, July 4 at 10:00, so
nothing trips when the feed drops. It comes back Monday, July 6 from 07:00. Finished goods coolers
and the HQ server room are on other feeds and are not affected.
Getting on the floor
Plant 2 is locked out for shutdown. That includes the quality lab and plant offices. You need one of my
people with you the whole time, and I have one escort for visitors.
Day
Escort available
Wed July 1
None, crane test
Thu July 2
13:00 to 17:00
Fri July 3
None, building alarmed
Sat July 4
06:00 to 10:00
Sat July 4, 10:00 to Mon July 6, 07:00
None, outage crew only
Mon July 6 to Fri July 10
07:00 to 15:00
Finished goods and shipping are outside the lockout and keep their normal dock hours.
Before Saturday at 10:00
If you have something that must not be powered down, tell me by noon Thursday. I can change the
order we take things down in. I cannot leave anything on past Saturday evening because the feeders
are grounded Saturday night.
If you need to move a job on the work list, call me. Most of them can shift a day or two. The Brightwell
visit is a fixed date, though I can have them leave the old parts here if somebody asks.
Keith Howell
```

## P2\_pallets\_7714A\_0427-0626.csv

[Open the file](inputs/P2_pallets_7714A_0427-0626.csv) · CSV table, 39 KB

| pallet\_id | part\_no | qty | built | status | ship\_date | customer | location | bol |
|---|---|---|---|---|---|---|---|---|
| P2-4411 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4412 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4413 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4414 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4415 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4416 | 7714-A | 360 | 2026-04-27 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4417 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4418 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4419 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4420 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4421 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4422 | 7714-A | 480 | 2026-04-27 | SHIPPED | 2026-04-28 | HALVORSEN TRUCK |   | BOL88309 |
| P2-4423 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4424 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4425 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4426 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4427 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4428 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4429 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4430 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4431 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4432 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-29 | HALVORSEN TRUCK |   | BOL88316 |
| P2-4433 | 7714-A | 480 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4434 | 7714-A | 240 | 2026-04-28 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4435 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4436 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4437 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4438 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4439 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4440 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4441 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4442 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4443 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4444 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4445 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4446 | 7714-A | 480 | 2026-04-29 | SHIPPED | 2026-04-30 | HALVORSEN TRUCK |   | BOL88323 |
| P2-4447 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4448 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4449 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4450 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4451 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4452 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4453 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4454 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4455 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4456 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4457 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4458 | 7714-A | 480 | 2026-04-30 | SHIPPED | 2026-05-01 | HALVORSEN TRUCK |   | BOL88330 |
| P2-4459 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4460 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4461 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-05 | HALVORSEN TRUCK |   | BOL88358 |
| P2-4462 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4463 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4464 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4465 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4466 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-05 | HALVORSEN TRUCK |   | BOL88358 |
| P2-4467 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-04 | HALVORSEN TRUCK |   | BOL88351 |
| P2-4468 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-05 | HALVORSEN TRUCK |   | BOL88358 |
| P2-4469 | 7714-A | 480 | 2026-05-01 | SHIPPED | 2026-05-05 | HALVORSEN TRUCK |   | BOL88358 |

… (463 more rows in the original file)

## P2\_shutdown\_work\_list\_RevF.xlsx

[Open the file](inputs/P2_shutdown_work_list_RevF.xlsx) · Excel workbook, 9 KB

**Sheet: Work list**

| Plant 2 summer shutdown work list, June 29 to July 12, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev F, issued Tue June 30 |   |   |   |   |   |   |
| Work order | Date | Start | Area | Work | Who | Status |
| WO-26-3307 | 2026-06-29 | 06:00 | Paint | Drain and clean e-coat tank 2 | Maintenance | Done |
| WO-26-3310 | 2026-06-29 | 07:00 | Crimp 1-2 | Die set inspection, crimp presses 1 to 8 | Tooling | Done |
| WO-26-3313 | 2026-06-29 | 07:00 | Roof | Section C membrane repair, weather permitting | Contractor | Open |
| WO-26-3316 | 2026-06-29 | 08:00 | Braid | Rebuild take-up motors, braiders 11, 14, 19 | Maintenance | Done |
| WO-26-3319 | 2026-06-30 | 07:00 | Leak test | HMI and controller health check, LT-1 to LT-6 (read only) | Controls | Done |
| WO-26-3322 | 2026-06-30 | 07:00 | Compressors | Oil and separator change, units 1 and 3 | Maintenance | Done |
| WO-26-3325 | 2026-06-30 | 09:00 | Cut | Replace guard interlocks, cutters 2 and 5 | Maintenance | Done |
| WO-26-3328 | 2026-07-01 | 06:00 | Crimp 3-4 | Crimp press 12 ram seal | Maintenance | Open |
| WO-26-3331 | 2026-07-01 | 07:00 | Floor | Crane 2 annual load test, all day. Leak test aisle closed | Contractor | Open |
| WO-26-3334 | 2026-07-02 | 06:00 | Floor | Crane 1 annual load test until 12:00. Leak test aisle closed | Contractor | Planned |
| WO-26-3337 | 2026-07-02 | 13:00 | Electrical | Label panels for Sunday | Maintenance | Planned |
| WO-26-3340 | 2026-07-02 | 13:00 | Braid | Vibration readings, braiders 1 to 24 | Maintenance | Planned |
| WO-26-3343 | 2026-07-04 | 06:00 | Electrical | Pre-outage checks | Maintenance | Planned |
| WO-26-3346 | 2026-07-04 | 10:00 | All | Orderly shutdown of panels, HMIs, controllers, lab PCs and cabinets | Controls | Planned |
| WO-26-3349 | 2026-07-05 | 06:00 | Electrical | Switchgear replacement, main feed off 06:00 to 18:00 | Contractor | Planned |
| WO-26-3352 | 2026-07-06 | 07:00 | All | Re-energize panels, power up HMIs and controllers | Controls | Planned |
| WO-26-3355 | 2026-07-06 | 08:00 | Ship | Load check, bank pallets for 7/7 truck | Shipping | Planned |
| WO-26-3358 | 2026-07-06 | 09:00 | Wash | Replace washer 2 heater bank | Maintenance | Planned |
| WO-26-3361 | 2026-07-06 | 10:00 | Crimp 3-4 | Calibrate crimp presses 9 to 16 | Metrology | Planned |
| WO-26-3364 | 2026-07-07 | 06:00 | Ship | Halvorsen bank truck 1, doors 4 and 5 | Shipping | Planned |
| WO-26-3367 | 2026-07-07 | 07:00 | Braid | Replace PLC battery, braiders 1 to 24 | Controls | Planned |
| WO-26-3370 | 2026-07-07 | 08:00 | Offices, lab | PC refresh pickup, see PC refresh tab. Leave docked. Reimage at depot same day | IT depot | Planned |
| WO-26-3373 | 2026-07-07 | 10:00 | Compressors | Dryer 2 desiccant | Maintenance | Planned |
| WO-26-3376 | 2026-07-08 | 07:00 | Leak test | LT-4 controller and SSD swap, Brightwell on site. Old unit goes back with them for core credit | Controls / Brightwell | Planned |
| WO-26-3379 | 2026-07-08 | 07:00 | Crimp 1-2 | Light curtain tests, presses 1 to 8 | Safety | Planned |
| WO-26-3382 | 2026-07-08 | 09:00 | Paint | Refill e-coat tank 2 and titrate | Maintenance | Planned |
| WO-26-3385 | 2026-07-09 | 06:00 | Leak test | Gauge R&amp;R and master leak runs, LT-1 to LT-6, 1,200 cycles per stand | Metrology | Planned |
| WO-26-3388 | 2026-07-09 | 06:00 | Ship | Halvorsen bank truck 2, doors 4 and 5 | Shipping | Planned |
| WO-26-3391 | 2026-07-09 | 08:00 | Wash | Title V stack test support | EHS | Planned |
| WO-26-3394 | 2026-07-09 | 13:00 | Floor | Repaint aisle F and G lines | Contractor | Planned |
| WO-26-3397 | 2026-07-10 | 07:00 | All | Guarding walk, sign-off for restart | Safety | Planned |
| WO-26-3400 | 2026-07-10 | 09:00 | Braid | Trial run, braiders 11, 14, 19 | Production | Planned |
| WO-26-3403 | 2026-07-10 | 13:00 | Floor | Housekeeping and scrap haul | Maintenance | Planned |
| WO-26-3406 | 2026-07-13 | 06:00 | All | Production restart, normal rate, both shifts | Production | Planned |
| WO-26-3409 | 2026-07-13 | 06:00 | Ship | Halvorsen bank truck 3, doors 4 and 5 | Shipping | Planned |
| WO-26-3412 | 2026-07-14 | 06:00 | Crimp 3-4 | Return loaned die set 44-B | Tooling | Planned |

**Sheet: PC refresh**

| PC refresh, batch 3 |   |   |   |   |
|---|---|---|---|---|
| # | Asset tag | Pickup | Replace with | Notes |
| 1 | CFS-L-20807 | Tue 7/7 08:00 | Latitude 5450 |   |
| 2 | CFS-L-20778 | Tue 7/7 08:00 | Latitude 5450 | second monitor stays |
| 3 | CFS-L-20232 | Tue 7/7 08:00 | Latitude 5450 |   |
| 4 | CFS-L-20837 | Tue 7/7 08:00 | Latitude 5450 |   |
| 5 | CFS-L-20626 | Tue 7/7 08:00 | Latitude 5450 | dock stays |
| 6 | CFS-D-11917 | Tue 7/7 08:00 | OptiPlex 7020 |   |
| 7 | CFS-L-20839 | Tue 7/7 08:00 | Latitude 5450 |   |
| 8 | CFS-L-20748 | Tue 7/7 08:00 | Latitude 5450 |   |
| 9 | CFS-L-20146 | Tue 7/7 08:00 | Latitude 5450 |   |
| 10 | CFS-L-20700 | Tue 7/7 08:00 | Latitude 5450 |   |
| 11 | CFS-L-20710 | Tue 7/7 08:00 | Latitude 5450 |   |
| 12 | CFS-L-20650 | Tue 7/7 08:00 | Latitude 5450 |   |
| 13 | CFS-L-20417 | Tue 7/7 08:00 | Latitude 5450 |   |
| 14 | CFS-D-11862 | Tue 7/7 08:00 | OptiPlex 7020 |   |
| 15 | CFS-L-20599 | Tue 7/7 08:00 | Latitude 5450 |   |
| 16 | CFS-L-20221 | Tue 7/7 08:00 | Latitude 5450 |   |
| 17 | CFS-L-20545 | Tue 7/7 08:00 | Latitude 5450 | dock stays |
| 18 | CFS-L-20119 | Tue 7/7 08:00 | Latitude 5450 |   |
| 19 | CFS-L-20412 | Tue 7/7 08:00 | Latitude 5450 | second monitor stays |
| 20 | CFS-L-20790 | Tue 7/7 08:00 | Latitude 5450 |   |
| 21 | CFS-L-20775 | Tue 7/7 08:00 | Latitude 5450 |   |
| 22 | CFS-L-20784 | Tue 7/7 08:00 | Latitude 5450 |   |
| 23 | CFS-L-20684 | Tue 7/7 08:00 | Latitude 5450 |   |
| 24 | CFS-L-20132 | Tue 7/7 08:00 | Latitude 5450 |   |
| 25 | CFS-L-20817 | Tue 7/7 08:00 | Latitude 5450 |   |
| 26 | CFS-L-20215 | Tue 7/7 08:00 | Latitude 5450 |   |
| 27 | CFS-L-20801 | Tue 7/7 08:00 | Latitude 5450 |   |
| 28 | CFS-D-11708 | Tue 7/7 08:00 | OptiPlex 7020 |   |
| 29 | CFS-L-20537 | Tue 7/7 08:00 | Latitude 5450 |   |
| 30 | CFS-L-20498 | Tue 7/7 08:00 | Latitude 5450 |   |
| 31 | CFS-D-11937 | Tue 7/7 08:00 | OptiPlex 7020 | second monitor stays |
| 32 | CFS-L-20478 | Tue 7/7 08:00 | Latitude 5450 | second monitor stays |
| 33 | CFS-L-20632 | Tue 7/7 08:00 | Latitude 5450 |   |
| 34 | CFS-L-20830 | Tue 7/7 08:00 | Latitude 5450 |   |
| 35 | CFS-L-20781 | Tue 7/7 08:00 | Latitude 5450 |   |
| 36 | CFS-L-20859 | Tue 7/7 08:00 | Latitude 5450 |   |
| 37 | CFS-L-20764 | Tue 7/7 08:00 | Latitude 5450 |   |
| 38 | CFS-D-11987 | Tue 7/7 08:00 | OptiPlex 7020 |   |
| 39 | CFS-L-20384 | Tue 7/7 08:00 | Latitude 5450 | dock stays |
| 40 | CFS-L-20397 | Tue 7/7 08:00 | Latitude 5450 | dock stays |
| 41 | CFS-L-20318 | Tue 7/7 08:00 | Latitude 5450 |   |
| 42 | CFS-L-20712 | Tue 7/7 08:00 | Latitude 5450 |   |
| 43 | CFS-L-20240 | Tue 7/7 08:00 | Latitude 5450 |   |
| 44 | CFS-L-20805 | Tue 7/7 08:00 | Latitude 5450 |   |

## QTrace\_vs\_6am\_export\_DHarvey.xlsx

[Open the file](inputs/QTrace_vs_6am_export_DHarvey.xlsx) · Excel workbook, 24 KB

**Sheet: Compare**

| serial | part\_no | stand | cycle\_no | test\_ts | result\_in\_6am\_export | export\_file | result\_in\_qtrace\_now | retest\_ct | retest\_cycle\_no | modified\_by | modified\_at | client\_host | pallet\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 77A26-228794 | 7714-A | LT-6 | 603940 | 2026-04-29 16:51 | FAIL | FPY\_20260430\_0600.csv | PASS | 1 | 604542 | qt3340 | 2026-04-30 15:26 | LT-HMI-06 | P2-4455 |
| 77A26-235120 | 7714-A | LT-3 | 1117016 | 2026-04-30 19:12 | FAIL | FPY\_20260501\_0600.csv | PASS | 1 | 1117343 | qt3371 | 2026-05-01 13:09 | LT-HMI-03 | P2-4465 |
| 77A26-235537 | 7714-A | LT-3 | 1117082 | 2026-04-30 20:24 | FAIL | FPY\_20260501\_0600.csv | PASS | 1 | 1117263 | qt3358 | 2026-05-01 11:40 | LT-HMI-03 | P2-4467 |
| 77A26-236117 | 7714-A | LT-6 | 605147 | 2026-05-01 06:05 | FAIL | FPY\_20260502\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:38 | QL-WS-07 | P2-4497 |
| 77A26-236264 | 7714-A | LT-6 | 605171 | 2026-05-01 06:31 | FAIL | FPY\_20260502\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:41 | QL-WS-07 | P2-4497 |
| 77A26-242467 | 7714-A | LT-2 | 1171611 | 2026-05-04 08:29 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:38 | QL-WS-07 | P2-4495 |
| 77A26-243084 | 7714-A | LT-1 | 1149803 | 2026-05-04 10:17 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:41 | QL-WS-07 | P2-4504 |
| 77A26-243777 | 7714-A | LT-6 | 606410 | 2026-05-04 12:17 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:39 | QL-WS-07 | P2-4495 |
| 77A26-243933 | 7714-A | LT-5 | 952861 | 2026-05-04 12:44 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:40 | QL-WS-07 | P2-4506 |
| 77A26-244242 | 7714-A | LT-3 | 1118470 | 2026-05-04 13:38 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:42 | QL-WS-07 | P2-4504 |
| 77A26-244470 | 7714-A | LT-2 | 1171952 | 2026-05-04 14:18 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:42 | QL-WS-07 | P2-4501 |
| 77A26-244853 | 7714-A | LT-2 | 1172017 | 2026-05-04 15:24 | FAIL | FPY\_20260505\_0600.csv | PASS | 1 | 1172593 | qt3358 | 2026-05-05 13:09 | LT-HMI-02 | P2-4490 |
| 77A26-245023 | 7714-A | LT-1 | 1150119 | 2026-05-04 15:54 | FAIL | FPY\_20260505\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-06 01:39 | QL-WS-07 | P2-4501 |
| 77A26-245450 | 7714-A | LT-2 | 1172119 | 2026-05-04 17:08 | FAIL | FPY\_20260505\_0600.csv | PASS | 1 | 1172833 | qt3340 | 2026-05-05 17:17 | LT-HMI-02 | P2-4483 |
| 77A26-245554 | 7714-A | LT-1 | 1150205 | 2026-05-04 17:26 | FAIL | FPY\_20260505\_0600.csv | PASS | 1 | 1150690 | qt3340 | 2026-05-05 14:03 | LT-HMI-01 | P2-4485 |
| 77A26-246355 | 7714-A | LT-5 | 953269 | 2026-05-04 19:45 | FAIL | FPY\_20260505\_0600.csv | PASS | 1 | 953627 | qt3371 | 2026-05-05 13:54 | LT-HMI-05 | P2-4489 |
| 77A26-250771 | 7714-A | LT-6 | 607562 | 2026-05-05 16:34 | FAIL | FPY\_20260506\_0600.csv | PASS | 1 | 608088 | qt3371 | 2026-05-06 13:48 | LT-HMI-06 | P2-4499 |
| 77A26-251435 | 7714-A | LT-1 | 1151164 | 2026-05-05 18:29 | FAIL | FPY\_20260506\_0600.csv | PASS | 1 | 1151725 | qt3371 | 2026-05-06 16:27 | LT-HMI-01 | P2-4498 |
| 77A26-255842 | 7714-A | LT-6 | 608398 | 2026-05-06 15:15 | FAIL | FPY\_20260507\_0600.csv | PASS | 1 | 608858 | qt3371 | 2026-05-07 11:19 | LT-HMI-06 | P2-4507 |
| 77A26-261313 | 7714-A | LT-6 | 609300 | 2026-05-07 15:07 | FAIL | FPY\_20260508\_0600.csv | PASS | 1 | 609842 | qt3371 | 2026-05-08 12:36 | LT-HMI-06 | P2-4522 |
| 77A26-272534 | 7714-A | LT-4 | 1207836 | 2026-05-11 15:38 | FAIL | FPY\_20260512\_0600.csv | PASS | 1 | 1208370 | qt3358 | 2026-05-12 12:32 | LT-HMI-04 | P2-4550 |
| 77A26-272771 | 7714-A | LT-5 | 957719 | 2026-05-11 16:20 | FAIL | FPY\_20260512\_0600.csv | PASS | 1 | 958194 | qt3358 | 2026-05-12 12:30 | LT-HMI-05 | P2-4545 |
| 77A26-275246 | 7714-A | LT-2 | 1177193 | 2026-05-12 07:30 | FAIL | FPY\_20260513\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:54 | LT-HMI-01 | P2-4588 |
| 77A26-278454 | 7714-A | LT-3 | 1123924 | 2026-05-12 16:48 | FAIL | FPY\_20260513\_0600.csv | PASS | 1 | 1124608 | qt3358 | 2026-05-13 17:14 | LT-HMI-03 | P2-4559 |
| 77A26-279574 | 7714-A | LT-5 | 958865 | 2026-05-12 20:03 | FAIL | FPY\_20260513\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:55 | LT-HMI-01 | P2-4580 |
| 77A26-281168 | 7714-A | LT-1 | 1156012 | 2026-05-13 08:40 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:56 | LT-HMI-01 | P2-4588 |
| 77A26-282661 | 7714-A | LT-3 | 1124595 | 2026-05-13 13:00 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:53 | LT-HMI-01 | P2-4582 |
| 77A26-282801 | 7714-A | LT-5 | 959409 | 2026-05-13 13:24 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:55 | LT-HMI-01 | P2-4581 |
| 77A26-282899 | 7714-A | LT-6 | 612859 | 2026-05-13 13:41 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:56 | LT-HMI-01 | P2-4582 |
| 77A26-283526 | 7714-A | LT-1 | 1156396 | 2026-05-13 15:30 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:51 | LT-HMI-01 | P2-4582 |
| 77A26-284849 | 7714-A | LT-1 | 1156612 | 2026-05-13 19:20 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:53 | LT-HMI-01 | P2-4587 |
| 77A26-284992 | 7714-A | LT-4 | 1210003 | 2026-05-13 19:45 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:55 | LT-HMI-01 | P2-4585 |
| 77A26-285345 | 7714-A | LT-5 | 959838 | 2026-05-13 20:46 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:51 | LT-HMI-01 | P2-4588 |
| 77A26-285682 | 7714-A | LT-2 | 1178970 | 2026-05-13 21:45 | FAIL | FPY\_20260514\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-15 01:52 | LT-HMI-01 | P2-4579 |
| 77A26-289534 | 7714-A | LT-2 | 1179626 | 2026-05-14 16:55 | FAIL | FPY\_20260515\_0600.csv | PASS | 1 | 1180265 | qt3312 | 2026-05-15 15:44 | LT-HMI-02 | P2-4588 |
| 77A26-291049 | 7714-A | LT-5 | 960799 | 2026-05-14 21:18 | FAIL | FPY\_20260515\_0600.csv | PASS | 1 | 961028 | qt3312 | 2026-05-15 13:12 | LT-HMI-05 | P2-4579 |
| 77A26-299370 | 7714-A | LT-4 | 1212503 | 2026-05-18 13:25 | FAIL | FPY\_20260519\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:46 | QL-WS-07 | P2-4630 |
| 77A26-300811 | 7714-A | LT-2 | 1181547 | 2026-05-18 17:36 | FAIL | FPY\_20260519\_0600.csv | PASS | 1 | 1182184 | qt3312 | 2026-05-19 16:26 | LT-HMI-02 | P2-4608 |
| 77A26-301439 | 7714-A | LT-6 | 615915 | 2026-05-18 19:25 | FAIL | FPY\_20260519\_0600.csv | PASS | 1 | 616426 | qt3312 | 2026-05-19 16:22 | LT-HMI-06 | P2-4605 |
| 77A26-301660 | 7714-A | LT-4 | 1212902 | 2026-05-18 20:04 | FAIL | FPY\_20260519\_0600.csv | PASS | 1 | 1213088 | qt3371 | 2026-05-19 11:07 | LT-HMI-04 | P2-4603 |
| 77A26-302618 | 7714-A | LT-5 | 962748 | 2026-05-19 06:50 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:45 | QL-WS-07 | P2-4631 |
| 77A26-303083 | 7714-A | LT-1 | 1159585 | 2026-05-19 08:11 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:47 | QL-WS-07 | P2-4635 |
| 77A26-303318 | 7714-A | LT-4 | 1213190 | 2026-05-19 08:52 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:44 | QL-WS-07 | P2-4630 |
| 77A26-303615 | 7714-A | LT-4 | 1213242 | 2026-05-19 09:44 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:46 | QL-WS-07 | P2-4628 |
| 77A26-304232 | 7714-A | LT-5 | 963020 | 2026-05-19 11:31 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:48 | QL-WS-07 | P2-4636 |
| 77A26-304540 | 7714-A | LT-5 | 963072 | 2026-05-19 12:25 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:49 | QL-WS-07 | P2-4634 |
| 77A26-305837 | 7714-A | LT-5 | 963290 | 2026-05-19 16:10 | FAIL | FPY\_20260520\_0600.csv | PASS | 1 | 963827 | qt3371 | 2026-05-20 13:24 | LT-HMI-05 | P2-4616 |
| 77A26-306798 | 7714-A | LT-3 | 1128442 | 2026-05-19 18:57 | FAIL | FPY\_20260520\_0600.csv | PASS | 1 | 1128699 | qt3340 | 2026-05-20 11:36 | LT-HMI-03 | P2-4622 |
| 77A26-307308 | 7714-A | LT-3 | 1128524 | 2026-05-19 20:26 | FAIL | FPY\_20260520\_0600.csv | PASS | 1 | 1128907 | qt3312 | 2026-05-20 15:21 | LT-HMI-03 | P2-4616 |
| 77A26-307435 | 7714-A | LT-5 | 963559 | 2026-05-19 20:48 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:45 | QL-WS-07 | P2-4634 |
| 77A26-307644 | 7714-A | LT-1 | 1160329 | 2026-05-19 21:25 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:49 | QL-WS-07 | P2-4635 |
| 77A26-307746 | 7714-A | LT-4 | 1213960 | 2026-05-19 21:42 | FAIL | FPY\_20260520\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-21 01:48 | QL-WS-07 | P2-4628 |
| 77A26-312243 | 7714-A | LT-4 | 1214742 | 2026-05-20 18:44 | FAIL | FPY\_20260521\_0600.csv | PASS | 1 | 1215019 | qt3340 | 2026-05-21 11:21 | LT-HMI-04 | P2-4627 |
| 77A26-312952 | 7714-A | LT-5 | 964489 | 2026-05-20 20:48 | FAIL | FPY\_20260521\_0600.csv | PASS | 1 | 964901 | qt3371 | 2026-05-21 15:53 | LT-HMI-05 | P2-4633 |
| 77A26-325326 | 7714-A | LT-6 | 619853 | 2026-05-26 08:40 | FAIL | FPY\_20260527\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-29 01:47 | LT-HMI-04 | P2-4688 |
| 77A26-331404 | 7714-A | LT-4 | 1218075 | 2026-05-27 10:17 | FAIL | FPY\_20260528\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-29 01:47 | LT-HMI-04 | P2-4689 |
| 77A26-332065 | 7714-A | LT-1 | 1164310 | 2026-05-27 12:12 | FAIL | FPY\_20260528\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-29 01:48 | LT-HMI-04 | P2-4687 |
| 77A26-332322 | 7714-A | LT-3 | 1132512 | 2026-05-27 12:56 | FAIL | FPY\_20260528\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-29 01:49 | LT-HMI-04 | P2-4694 |
| 77A26-333579 | 7714-A | LT-4 | 1218453 | 2026-05-27 16:35 | FAIL | FPY\_20260528\_0600.csv | PASS | 0 |   | jhaddad | 2026-05-29 01:50 | LT-HMI-04 | P2-4687 |

… (144 more rows in the original file)

**Sheet: My notes**

- Doug H - notes, updated Tue 6/30
- What this is: every 7714-A serial from 4/27 to 6/26 where the 6am FPY export (the csv that gets emailed out every morning) said FAIL and QTrace says PASS today. 203 of them. I didn't filter anything out.
- I pulled the QTrace side with the normal report writer, Zach added the last few columns for me (modified\_by on over) because the report doesn't show them.
- Why I started looking: Halvorsen sent back 3 hoses from their pre-delivery check on 6/22, all seeping at the crimp. See RMA tab. Birth certificates on all three say PASS. I went to the 6am csv for those days and all three were FAIL.
- Yellow = Jacqueline's login. Times on the yellow ones run from about 1:30 to 3 in the morning. Plant is dark then. Second shift ends at 10 and third is only maintenance and changeovers, so she has to be coming back in or getting in from home after everyone has gone.
- Supervisor override takes a 4-digit PIN. Nobody but Jacqueline uses hers.
- Second shift first pass yield was 96.8 for May. First shift was 94.1. Same stands, same parts.
- I have not said anything to her. I did ask Zach to pull everything he can out of QTrace before anything goes missing.
- Still have all the 6am emails in my inbox if anyone wants them.

**Sheet: RMA**

| rma | serial | stand | found | condition | where found | birth cert | part is now |
|---|---|---|---|---|---|---|---|
| RMA-H-3318 | 77A26-242467 | LT-2 | 2026-06-22 | Fluid seep at crimp, caliper end | Halvorsen Truck, pre-delivery inspection | PASS | In my office, bottom drawer |
| RMA-H-3319 | 77A26-281168 | LT-1 | 2026-06-22 | Fluid seep at crimp, caliper end | Halvorsen Truck, pre-delivery inspection | PASS | In my office, bottom drawer |
| RMA-H-3321 | 77A26-352265 | LT-4 | 2026-06-22 | Fluid seep at crimp, caliper end | Halvorsen Truck, pre-delivery inspection | PASS | In my office, bottom drawer |

## SEC-PR-012\_Internal\_investigations\_protocol.docx

[Open the file](inputs/SEC-PR-012_Internal_investigations_protocol.docx) · Word document, 39 KB

Owner: Corporate Security. Approved by: Office of General Counsel. Applies to all Flint locations.

#### 1. When this applies

This protocol covers any matter where company systems, data or devices may have been misused, or where they may hold evidence of other misconduct. It does not cover routine IT incidents closed by the help desk.

#### 2. Who does what

| **Role**                    | **Duties**                                                                                            |
|-----------------------------|-------------------------------------------------------------------------------------------------------|
| Counsel                     | Opens the matter, directs the work, approves the plan, decides who is told, makes any outside report. |
| Manager, Corporate Security | Sponsors the investigation. Runs video, door access and the security desk.                            |
| Digital forensics analyst   | Writes the plan. Preserves, collects and examines evidence. Keeps the evidence log.                   |
| Human Resources             | Employment actions, labor relations, leads interviews with Counsel.                                   |
| System owners               | Give access and explain how the system works.                                                         |

#### 3. The plan

No examination starts without a plan approved by Counsel. The plan sets out what is alleged, what the company needs to find out, what is in and out of scope, the evidence and how it will be preserved, who does what and when, how findings will be tested, and the points at which Counsel will be asked to decide what happens next. Length should suit the matter.

#### 4. Preserving and collecting

4.1 Preservation in place means extending retention, locking or copying backups, exporting video, and stopping a scheduled deletion, rebuild or disposal. The Manager, Corporate Security may direct it at any time, before a plan is approved. Counsel is told the same day.

4.2 Collection from a device or mailbox assigned to a named employee, and any live capture from a running computer, needs Counsel's signature on the plan.

4.3 Routine data requests go through ServiceDesk, category Data Request, and are filled by the technical owner of the system.

4.4 Where a routine request does not suit, Counsel or the Manager, Corporate Security may issue a preservation directive (form SEC-F-031) straight to the person who will act on it. A directive can be given by phone and confirmed on the form within one business day.

4.5 Every item gets an evidence number, a SHA-256 hash at collection, a custody form and a second copy. Originals stay in the lab locker.

4.6 Company-owned systems and devices carry no expectation of privacy under the Acceptable Use Policy, acknowledged by every employee each January. The policy is silent on personally owned devices beyond the right to remove company apps and data.

#### 5. Keeping it quiet

Matters are shared with people who need to know in order to act. The plan names them. People outside that group who must do something, such as hold a pallet or move a work order, are told what to do and given no more than a truthful operational reason.

#### 6. Interviews and employment actions

HR leads interviews, with Counsel or Counsel's delegate present. The order and timing follow the plan. Employment actions during an open matter are agreed with Counsel first.

#### 7. Outside help and outside reports

Only the Office of General Counsel may engage outside examiners or contact law enforcement, a regulator or a customer about an open matter.

#### 8. Closing

Counsel closes the matter in writing. Evidence is kept for seven years after closing or until released by Counsel, whichever is later.

## ServiceDesk\_export\_QTrace\_P2\_Apr20-Jun30.csv

[Open the file](inputs/ServiceDesk_export_QTrace_P2_Apr20-Jun30.csv) · CSV table, 9 KB

| ticket | type | opened | closed | requested\_by | handled\_by | item | summary | resolution |
|---|---|---|---|---|---|---|---|---|
| INC-47824 | Incident | 2026-04-21 11:17 | 2026-04-21 14:46 | Plant 2 quality | IT depot | QL-WS-07 | Label printer offline at lab bench | Driver reinstalled |
| INC-47849 | Incident | 2026-04-22 13:57 | 2026-04-23 03:27 | Plant 2 materials | Z. Valdez | SRV-QTDB01 | Disk space warning, data drive | Extended volume by 200 GB |
| INC-47872 | Incident | 2026-04-23 13:46 | 2026-04-23 23:21 | Plant 2 shipping | Z. Valdez | QTrace | Report writer times out on 90 day range | Told user to split the range |
| INC-47876 | Incident | 2026-04-23 15:44 | 2026-04-23 17:06 | 1st shift lead | Z. Valdez | QTrace | New hire needs technician login | Created per form |
| INC-47889 | Incident | 2026-04-24 07:08 | 2026-04-24 18:31 | Plant 2 quality | IT depot | SH-WS-01 | Scanner beeps but no scan | Swapped cable |
| INC-47964 | Incident | 2026-04-27 12:50 | 2026-04-28 05:23 | Plant 2 quality | Z. Valdez | QTrace export | Add two people to FPY email list | Added |
| INC-47981 | Incident | 2026-04-28 06:20 | 2026-04-28 07:05 | D. Harvey | Z. Valdez | QTrace export | 6am csv did not arrive | Job rerun by hand, sent 06:52 |
| INC-48008 | Incident | 2026-04-29 09:43 | 2026-04-29 15:03 | Plant 2 quality | IT service desk | CR-WS-02 | Crimp height chart will not open | Reinstalled viewer |
| INC-48041 | Incident | 2026-04-30 20:13 | 2026-05-01 05:14 | Maintenance | IT service desk | VPN | Cannot connect from home | Password expired, reset |
| INC-48062 | Incident | 2026-05-01 17:56 | 2026-05-01 18:33 | Plant 2 quality | IT service desk | Laptop | Dock not charging | Dock replaced |
| CHG-20848 | Change | 2026-05-04 08:30 | 2026-05-04 11:00 | D. Harvey | Z. Valdez | QTrace | Turn off daily override count on the FPY email, makes it too long for phones | Removed from template, data still in QTrace |
| INC-48133 | Incident | 2026-05-04 19:31 | 2026-05-04 23:01 | Plant 2 shipping | Z. Valdez | QTrace | Pallet link missing on 14 serials | Relinked from ERP |
| INC-48158 | Incident | 2026-05-05 20:54 | 2026-05-05 23:48 | Plant 2 quality | IT depot | LB-WS-01 | Birth certificate prints blurry | Print head cleaned |
| INC-48168 | Incident | 2026-05-06 07:08 | 2026-05-06 19:14 | 2nd shift lead | IT service desk | MT-WS-04 | PM calendar not syncing | Cleared cache |
| INC-48175 | Incident | 2026-05-06 15:12 | 2026-05-07 10:57 | Plant 2 materials | IT service desk | ERP | BOL reprint needed | Reprinted |
| INC-48197 | Incident | 2026-05-07 13:34 | 2026-05-08 09:52 | Plant 2 quality | IT service desk | Badge | Door 3 reader slow | Reader replaced |
| INC-48199 | Incident | 2026-05-07 15:22 | 2026-05-08 09:12 | 2nd shift lead | Z. Valdez | QTrace | Override rejected, says PIN locked | Reset lock count on jhaddad. Reminded lead that overrides are for supervisors |
| INC-48222 | Incident | 2026-05-08 15:46 | 2026-05-09 12:52 | Plant 2 materials | IT service desk | Email | Mailbox full | Archived older mail |
| INC-48229 | Incident | 2026-05-08 16:48 | 2026-05-08 19:18 | 2nd shift lead | Z. Valdez | QTrace | Stand LT-2 shows offline, is running | Restarted listener |
| INC-48292 | Incident | 2026-05-11 15:54 | 2026-05-11 19:37 | HQ finance | IT service desk | RC-WS-02 | Monitor flickers | Replaced |
| INC-48329 | Incident | 2026-05-13 06:07 | 2026-05-14 01:17 | 1st shift lead | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-48355 | Incident | 2026-05-14 09:10 | 2026-05-14 22:49 | Plant 2 quality | Z. Valdez | SRV-QTAPP01 | Monthly Windows patches | Installed, restarted in window |
| INC-48389 | Incident | 2026-05-15 19:43 | 2026-05-16 07:27 | Maintenance | IT depot | Laptop | BitLocker recovery screen after BIOS update | Key given to user from Entra |
| INC-48481 | Incident | 2026-05-19 19:22 | 2026-05-19 22:14 | Plant 2 materials | IT depot | TL-WS-01 | CAM post missing | Copied from backup |
| INC-48497 | Incident | 2026-05-20 12:12 | 2026-05-21 09:54 | HQ finance | IT depot | Teams | Cannot join supplier call | Guest access enabled |
| INC-48504 | Incident | 2026-05-20 18:38 | 2026-05-21 02:12 | Plant 2 shipping | IT service desk | Email | Mailbox full | Archived older mail |
| INC-48519 | Incident | 2026-05-21 10:20 | 2026-05-22 04:21 | Plant 2 materials | IT depot | Laptop | Dock not charging | Dock replaced |
| INC-48526 | Incident | 2026-05-21 18:03 | 2026-05-21 19:06 | Maintenance | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-48543 | Incident | 2026-05-22 11:45 | 2026-05-23 04:58 | 1st shift lead | Z. Valdez | QTrace | Report writer times out on 90 day range | Told user to split the range |
| CHG-20897 | Change | 2026-05-26 10:15 | 2026-05-29 05:30 | Plant 2 controls | Plant 2 controls | LT-HMI-02 | Network drop moved to new switch | Done, panel restarted 5/29 |
| CHG-20902 | Change | 2026-05-27 09:00 | 2026-06-01 05:40 | Plant 2 controls | Plant 2 controls | LT-HMI-04 | Touchscreen replacement | Done before first shift 6/1, panel restarted |
| INC-48662 | Incident | 2026-05-27 14:23 | 2026-05-27 17:52 | HQ finance | IT service desk | Laptop | Dock not charging | Dock replaced |
| INC-48681 | Incident | 2026-05-28 10:01 | 2026-05-28 11:36 | Plant 2 shipping | IT service desk | SH-WS-01 | Scanner beeps but no scan | Swapped cable |
| INC-48776 | Incident | 2026-06-01 12:18 | 2026-06-02 01:57 | Plant 2 shipping | IT service desk | ERP | BOL reprint needed | Reprinted |
| INC-48779 | Incident | 2026-06-01 15:09 | 2026-06-01 15:55 | 1st shift lead | Z. Valdez | QTrace | New hire needs technician login | Created per form |
| INC-48797 | Incident | 2026-06-02 10:08 | 2026-06-03 07:19 | Plant 2 materials | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-48841 | Incident | 2026-06-04 07:26 | 2026-06-04 17:39 | Maintenance | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-48870 | Incident | 2026-06-05 13:47 | 2026-06-05 16:10 | D. Harvey | Z. Valdez | QTrace | 2nd shift needs supervisor override while J. Haddad is out 6/8 to 6/12 | No temp override role without a vendor change. Per requester, leads will use the existing supervisor PIN for the week. Closed |
| INC-48876 | Incident | 2026-06-05 15:56 | 2026-06-06 09:42 | 2nd shift lead | IT depot | Laptop | Dock not charging | Dock replaced |
| INC-48934 | Incident | 2026-06-08 07:59 | 2026-06-08 09:32 | Plant 2 shipping | Z. Valdez | QTrace | Technician forgot password | Reset |
| CHG-20931 | Change | 2026-06-08 14:20 | 2026-06-11 08:05 | Z. Valdez | Z. Valdez | SRV-QTAPP01; SRV-QTDB01 | QTrace 7.4.2 hotfix from Brightwell. Window Wed 6/10 22:00 to 24:00, vendor remote over RG-2 | App stopped 22:31. Hotfix applied by vendor. Post-deploy script reconcile\_disposition run from APP01 to clear stuck supervisor items. Services up 23:12. Pre-change snapshot PRE-742 of APP01 and DB01 kept 30 days, auto-delete 7/10 17:00 |
| INC-48963 | Incident | 2026-06-09 13:37 | 2026-06-10 02:08 | Plant 2 shipping | IT service desk | Email | Mailbox full | Archived older mail |
| INC-48970 | Incident | 2026-06-09 16:52 | 2026-06-09 19:10 | Plant 2 shipping | IT service desk | VPN | Cannot connect from home | Password expired, reset |
| INC-48987 | Incident | 2026-06-10 15:16 | 2026-06-11 03:17 | 2nd shift lead | Z. Valdez | QTrace | New hire needs technician login | Created per form |
| INC-49039 | Incident | 2026-06-12 20:27 | 2026-06-13 08:39 | 2nd shift lead | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-49086 | Incident | 2026-06-14 21:40 | 2026-06-15 05:25 | Maintenance | Plant 2 controls | LT-HMI-05 | Panel slow over weekend PM | Restarted 6/15 before first shift |
| INC-49098 | Incident | 2026-06-15 09:46 | 2026-06-15 13:13 | HQ finance | Z. Valdez | QTrace | Report writer times out on 90 day range | Told user to split the range |
| INC-49109 | Incident | 2026-06-15 20:50 | 2026-06-15 22:45 | Plant 2 materials | Z. Valdez | QTrace | Technician forgot password | Reset |
| INC-49118 | Incident | 2026-06-16 06:31 | 2026-06-17 02:08 | HQ finance | Z. Valdez | QTrace | New hire needs technician login | Created per form |
| INC-49169 | Incident | 2026-06-18 11:15 | 2026-06-19 06:39 | Maintenance | IT service desk | VPN | Cannot connect from home | Password expired, reset |
| INC-49197 | Incident | 2026-06-19 15:39 | 2026-06-20 02:49 | 2nd shift lead | IT service desk | VPN | Cannot connect from home | Password expired, reset |
| INC-49249 | Incident | 2026-06-21 22:10 | 2026-06-22 05:31 | Maintenance | Plant 2 controls | LT-HMI-06 | Loose power connector | Reseated, restarted 6/22 |
| INC-49266 | Incident | 2026-06-22 15:03 | 2026-06-23 06:08 | Plant 2 quality | IT depot | Email | Mailbox full | Archived older mail |
| INC-49281 | Incident | 2026-06-23 06:38 | 2026-06-23 23:19 | Plant 2 quality | Z. Valdez | QTrace | Report writer times out on 90 day range | Told user to split the range |
| INC-49289 | Incident | 2026-06-23 15:30 | 2026-06-24 03:46 | HQ finance | IT service desk | RC-WS-02 | Monitor flickers | Replaced |
| INC-49308 | Incident | 2026-06-24 11:05 | 2026-06-25 04:25 | 1st shift lead | Z. Valdez | QTrace | New hire needs technician login | Created per form |
| INC-49357 | Incident | 2026-06-26 13:36 | 2026-06-26 13:58 | Plant 2 controls | Plant 2 controls | LT-HMI-01; LT-HMI-03 | Both panels frozen at end of shift | Power cycled both, came back clean |
| INC-49360 | Incident | 2026-06-26 15:09 | 2026-06-27 12:38 | Plant 2 quality | IT service desk | RC-WS-02 | Monitor flickers | Replaced |
| INC-49429 | Incident | 2026-06-29 16:14 | 2026-06-30 02:27 | Plant 2 shipping | IT service desk | SH-WS-01 | Scanner beeps but no scan | Swapped cable |

… (1 more rows in the original file)

## Systems\_and\_retention\_register.xlsx

[Open the file](inputs/Systems_and_retention_register.xlsx) · Excel workbook, 16 KB

**Sheet: Systems**

| Systems and log retention register, Flint (HQ and Plant 2) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Corporate Security, last reviewed 2026-06-30. Retention values are as configured. |   |   |   |   |   |   |   |   |   |
| ID | System | What it holds | Where | Business owner | Technical owner | Who has rights | Retention | Clock | Notes |
| S-01 | QTrace database | Leak test results, dispositions, audit columns, pallet link | SRV-QTDB01, HQ server room | D. Harvey | Z. Valdez | db\_owner: zvaldez, svc\_qtrace, BTS\_support (Brightwell vendor login) | No purge | test\_ts is passed through from the stand (plant local). modified\_at is set with SYSUTCDATETIME(). | SQL Server 2019, full recovery model. modified\_by, modified\_at and client\_host are written by the application, not by SQL auditing. SQL Server Audit not enabled. |
| S-02 | QTrace application server | App and IIS logs, scheduled scripts, service account sessions | SRV-QTAPP01, VM, HQ server room | D. Harvey | Z. Valdez | Local admin: zvaldez, bmccoy, BTS\_support | IIS and app logs 90 days; Windows Security log about 45 days at current volume | Plant local | Supervisor override is an application login plus 4-digit PIN. Not tied to the Windows logon. |
| S-03 | LT-HMI-01 to -06 | Operator panels at the leak test stands. QTrace client log (badge taps at sign-on, override prompts, sign-off), Windows logs | Plant 2 floor | K. Howell | Plant 2 controls | Workgroup PCs, auto-logon LTOPER | Local only, see HMI tab | Plant local | Windows 10 IoT Enterprise LTSC. UWF on, C: protected, RAM overlay. Not in EDR, not forwarded to SIEM. |
| S-04 | LT-1 to LT-6 test controllers | One pressure-decay curve file per cycle, with serial and stand result. Written by the controller, QTrace cannot write back | Plant 2 floor | K. Howell | Plant 2 controls / Brightwell | Controls laptop, local | Circular store, 26,000 cycle files per controller, oldest overwritten first | Plant local | Industrial SSD in the controller. Not backed up. |
| S-05 | RG-2 remote gateway | Vendor remote sessions into Plant 2 controls and QTrace app server: user, start, stop, target | Plant 2 controls cabinet C4 | K. Howell | Plant 2 controls | Brightwell named accounts, Plant 2 controls | 10,000 lines in memory. Oldest line on 6/30 was 2026-06-02 | UTC | Syslog forwarding never configured. Fed from panel LP-2C. |
| S-06 | Video recorder | 64 cameras, continuous, no audio | SRV-NVR01, HQ security room (generator) | J. Vasquez | Corporate Security desk | Corporate Security only | 24 days rolling, oldest overwritten first | Fixed UTC-5, daylight saving not applied | See Cameras tab. Export by camera and time range from the desk console. |
| S-07 | Door access | Badge reads by door and person | HQ | J. Vasquez | Corporate Security desk | Corporate Security only | 400 days | Plant local | Reads in only. No read on exit at either site. |
| B-01 | QTrace transaction log backups | 15-minute log backups of S-01 | Backup repository VBR01, HQ | B. McCoy | B. McCoy | Admin: bmccoy. Operator on QTrace jobs: zvaldez | 14 days, then deleted by the job | UTC in the log, plant local on the file | Job runs through shutdown. |
| B-02 | QTrace restore points | Daily full restore point of S-01 and S-02, taken 01:00 | Backup repository VBR01, HQ | B. McCoy | B. McCoy | Admin: bmccoy. Operator on QTrace jobs: zvaldez | 30 daily points. Monthly full (first Sunday) kept 12 months, copied offsite | Plant local | Offsite copy is monthly fulls only. |
| B-03 | VM snapshots | Ad hoc, taken under change tickets | vCenter, HQ | B. McCoy | B. McCoy | Admin: bmccoy, zvaldez | Per change ticket | UTC |   |
| S-08 | 6am FPY export | Daily csv of prior-day results by serial, emailed to the FPY list and dropped on the share | \\\\fs01\\quality\\fpy and mailboxes | D. Harvey | Z. Valdez | Write: svc\_qtrace, zvaldez, dharvey | Share 180 days | Plant local | Plain csv, no checksum. |
| S-09 | Microsoft 365 | Mail, OneDrive, Teams, Entra sign-ins, unified audit log | Cloud | B. McCoy | B. McCoy | Global admin: bmccoy | M365 E3 with Entra ID P1. Log retention left at tenant default, nothing exported to SIEM | UTC | VPN and Workday sign in through Entra. |
| S-10 | Firewall and VPN | Remote access sessions, HQ and Plant 2 | HQ | B. McCoy | B. McCoy | Network team | 90 days in SIEM | UTC |   |
| S-11 | SIEM | Domain controllers, firewall, VPN, servers in domain | HQ | J. Vasquez | J. Harper | Corporate Security | 90 days | UTC | QTrace servers forward Windows Security log only. |
| S-12 | EDR | Process, logon and network telemetry on office PCs and servers | Cloud | J. Vasquez | J. Harper | Corporate Security | 30 days of raw telemetry | UTC | Includes QL-WS-07 and SRV-QTAPP01. HMIs excluded. |
| S-13 | QL-WS-07 | Shared PC on the quality lab bench. QTrace client, label printing | Plant 2 quality lab | D. Harvey | B. McCoy | Auto-logon QLAB, no screen lock | Local disk | Plant local | Windows 11, BitLocker (TPM), key in Entra. |
| S-14 | Assigned laptops | See Assets tab | Various | Line managers | B. McCoy | Assigned user | Local disk | Plant local | Windows 11, BitLocker (TPM), key in Entra. |
| S-15 | Override forms binder | Paper QA-F-112, one per supervisor override | Plant 2 quality lab, shelf over the bench | D. Harvey | Quality lab | Open shelf | Current year plus one | n/a | Paper only. |
| S-16 | Timekeeping | Punches, shift assignment, PTO | Workday | D. Contreras | HR systems | HR | 7 years | Plant local |   |
| S-17 | Plant ERP | Pallets, shipments, work orders | HQ | Plant 2 materials | B. McCoy | Materials, shipping | 7 years | Plant local |   |
| S-18 | Phones in Intune | Work mail and Teams on personal phones under the stipend plan, app protection only | Cloud | B. McCoy | B. McCoy | n/a | n/a | UTC | No company-owned phones in plant quality. |
| S-19 | File server FS01 | Department shares | HQ | B. McCoy | B. McCoy | By share | Restore points 30 days | Plant local |   |
| S-20 | Label printers, Plant 2 | Birth certificate reprints | Plant 2 floor | Plant 2 materials | Plant 2 controls | n/a | Last 2,000 jobs | Plant local |   |
| S-21 | Help desk | Incidents and changes | ServiceDesk, cloud | B. McCoy | B. McCoy | IT | 7 years | Plant local | Category Data Request mails the business owner and technical owner when a ticket is opened. |

**Sheet: HMI and stands**

| Leak test stands and operator panels, Plant 2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From the 6/30 controls health check. Production runs 06:00 to 22:00, Monday to Friday. |   |   |   |   |   |   |   |   |   |
| Stand | HMI | HMI last boot | RAM | Overlay size | Overlay used 6/30 | Controller serial | Curve store (cycles) | Cycle counter at end of production 6/26 | Average cycles per production day, Q2 |
| LT-1 | LT-HMI-01 | 2026-06-26 13:41 | 16 GB | 8,192 MB | 3% | BTS-PD4-1918 | 26000 | 1184212 | 900 |
| LT-2 | LT-HMI-02 | 2026-05-29 05:12 | 16 GB | 8,192 MB | 61% | BTS-PD4-1358 | 26000 | 1207655 | 940 |
| LT-3 | LT-HMI-03 | 2026-06-26 13:44 | 16 GB | 8,192 MB | 3% | BTS-PD4-1433 | 26000 | 1151930 | 880 |
| LT-4 | LT-HMI-04 | 2026-06-01 05:20 | 16 GB | 8,192 MB | 58% | BTS-PD4-1302 | 26000 | 1239418 | 960 |
| LT-5 | LT-HMI-05 | 2026-06-15 05:08 | 16 GB | 8,192 MB | 34% | BTS-PD4-1346 | 26000 | 988274 | 930 |
| LT-6 | LT-HMI-06 | 2026-06-22 05:15 | 16 GB | 8,192 MB | 19% | BTS-PD4-1297 | 26000 | 641087 | 910 |

**Sheet: Cameras**

| Cameras used in prior requests (full list of 64 at the security desk) |   |
|---|---|
| Camera | View |
| CAM-1-01 | HQ lobby |
| CAM-1-03 | HQ server room door |
| CAM-1-05 | HQ second floor, IT corridor |
| CAM-1-08 | HQ loading dock |
| CAM-1-11 | HQ east stair |
| CAM-2-01 | Plant 2 main entrance |
| CAM-2-02 | Plant 2 employee entrance, west |
| CAM-2-03 | Plant 2 turnstiles |
| CAM-2-06 | Leak test aisle, LT-1 to LT-3 |
| CAM-2-07 | Leak test aisle, LT-4 to LT-6 |
| CAM-2-09 | Crimp cell 3 |
| CAM-2-10 | Crimp cell 4 |
| CAM-2-12 | Quality lab, corridor side of door |
| CAM-2-14 | Quality lab, bench |
| CAM-2-17 | Supervisor office corridor |
| CAM-2-21 | Finished goods, aisle F |
| CAM-2-22 | Finished goods, staging |
| CAM-2-25 | Shipping doors 4 to 7 |
| CAM-2-30 | Controls cabinets C1 to C6 |
| CAM-2-33 | North lot |

**Sheet: Assets**

| Assigned PCs, HQ and Plant 2 (extract) |   |   |   |   |   |
|---|---|---|---|---|---|
| Asset tag | Type | Model | Hostname (shared PCs) | Assigned to (employee no.) | Location |
| CFS-D-11708 | Desktop | OptiPlex 7010 | QL-WS-05 | shared | Plant 2 quality lab |
| CFS-D-11718 | Desktop | OptiPlex 7010 | CR-WS-03 | shared | Plant 2 floor |
| CFS-D-11746 | Desktop | OptiPlex 7010 | MT-WS-04 | shared | Plant 2 floor |
| CFS-D-11749 | Desktop | OptiPlex 5000 | CR-WS-02 | shared | Plant 2 floor |
| CFS-D-11769 | Desktop | OptiPlex 5000 | LB-WS-01 | shared | Plant 2 floor |
| CFS-D-11793 | Desktop | OptiPlex 7010 | TL-WS-02 | shared | Plant 2 floor |
| CFS-D-11830 | Desktop | OptiPlex 5000 | SH-WS-01 | shared | Plant 2 floor |
| CFS-D-11843 | Desktop | OptiPlex 7010 | RC-WS-02 | shared | Plant 2 floor |
| CFS-D-11862 | Desktop | OptiPlex 5000 | QL-WS-07 | shared | Plant 2 quality lab |
| CFS-D-11888 | Desktop | OptiPlex 7010 | QL-WS-06 | shared | Plant 2 quality lab |
| CFS-D-11889 | Desktop | OptiPlex 5000 | LB-WS-02 | shared | Plant 2 floor |
| CFS-D-11917 | Desktop | OptiPlex 5000 | RC-WS-03 | shared | Plant 2 floor |
| CFS-D-11937 | Desktop | OptiPlex 5000 | TL-WS-01 | shared | Plant 2 floor |
| CFS-D-11940 | Desktop | OptiPlex 5000 | SH-WS-03 | shared | Plant 2 floor |
| CFS-D-11952 | Desktop | OptiPlex 5000 | QL-WS-08 | shared | Plant 2 quality lab |
| CFS-D-11961 | Desktop | OptiPlex 5000 | MT-WS-01 | shared | Plant 2 floor |
| CFS-D-11980 | Desktop | OptiPlex 5000 | CR-WS-01 | shared | Plant 2 floor |
| CFS-D-11987 | Desktop | OptiPlex 7010 | SH-WS-02 | shared | Plant 2 floor |
| CFS-L-20119 | Laptop | Latitude 5430 |   | 102332 | Plant 2 maintenance |
| CFS-L-20128 | Laptop | Latitude 5430 |   | 103383 | Plant 2 supervisors |
| CFS-L-20129 | Laptop | Latitude 7430 |   | 100914 | HQ purchasing |
| CFS-L-20132 | Laptop | Latitude 5440 |   | 104261 | Plant 2 quality office |
| CFS-L-20146 | Laptop | Latitude 5430 |   | 101160 | HQ purchasing |
| CFS-L-20160 | Laptop | Latitude 7430 |   | 104068 | Plant 2 maintenance |
| CFS-L-20168 | Laptop | Latitude 5430 |   | 100487 | Plant 2 materials |
| CFS-L-20171 | Laptop | Latitude 7430 |   | 104328 | Plant 2 materials |
| CFS-L-20182 | Laptop | Latitude 5430 |   | 102833 | HQ purchasing |
| CFS-L-20190 | Laptop | Latitude 7430 |   | 106352 | HQ engineering |
| CFS-L-20195 | Laptop | Latitude 7430 |   | 100863 | Plant 2 maintenance |
| CFS-L-20198 | Laptop | Latitude 5430 |   | 100918 | Plant 2 supervisors |
| CFS-L-20202 | Laptop | Latitude 5430 |   | 104574 | HQ finance |
| CFS-L-20215 | Laptop | Latitude 5430 |   | 104301 | HQ purchasing |
| CFS-L-20221 | Laptop | Latitude 7430 |   | 101879 | HQ purchasing |
| CFS-L-20232 | Laptop | Latitude 7430 |   | 100523 | Plant 2 quality office |
| CFS-L-20240 | Laptop | Latitude 5440 |   | 103133 | HQ purchasing |
| CFS-L-20250 | Laptop | Latitude 5430 |   | 101995 | HQ purchasing |
| CFS-L-20254 | Laptop | Latitude 7430 |   | 106579 | Plant 2 materials |
| CFS-L-20258 | Laptop | Latitude 7430 |   | 102230 | Plant 2 maintenance |
| CFS-L-20274 | Laptop | Latitude 7430 |   | 103745 | HQ engineering |
| CFS-L-20279 | Laptop | Latitude 7430 |   | 105911 | Plant 2 supervisors |
| CFS-L-20303 | Laptop | Latitude 7430 |   | 104355 | Plant 2 supervisors |
| CFS-L-20308 | Laptop | Latitude 7430 |   | 101377 | Plant 2 quality office |
| CFS-L-20318 | Laptop | Latitude 5440 |   | 101770 | HQ IT |
| CFS-L-20327 | Laptop | Latitude 5440 |   | 103498 | Plant 2 materials |
| CFS-L-20367 | Laptop | Latitude 5430 |   | 106287 | HQ purchasing |
| CFS-L-20371 | Laptop | Latitude 7430 |   | 103078 | HQ finance |
| CFS-L-20384 | Laptop | Latitude 5440 |   | 105366 | HQ IT |
| CFS-L-20387 | Laptop | Latitude 5440 |   | 106427 | Plant 2 maintenance |
| CFS-L-20390 | Laptop | Latitude 5430 |   | 104971 | Plant 2 maintenance |
| CFS-L-20392 | Laptop | Latitude 5430 |   | 106691 | Plant 2 maintenance |
| CFS-L-20397 | Laptop | Latitude 7430 |   | 106602 | HQ purchasing |
| CFS-L-20400 | Laptop | Latitude 5430 |   | 105969 | Plant 2 materials |
| CFS-L-20404 | Laptop | Latitude 5430 |   | 106863 | HQ IT |
| CFS-L-20412 | Laptop | Latitude 5440 |   | 104272 | HQ finance |
| CFS-L-20417 | Laptop | Latitude 5430 |   | 104882 | Plant 2 supervisors |
| CFS-L-20426 | Laptop | Latitude 7430 |   | 103510 | Plant 2 supervisors |
| CFS-L-20432 | Laptop | Latitude 7430 |   | 103978 | Plant 2 quality office |
| CFS-L-20441 | Laptop | Latitude 5440 |   | 104925 | HQ engineering |

… (67 more rows in the original file)

## WI-QA-0417\_RevJ\_Leak\_test\_and\_disposition.docx

[Open the file](inputs/WI-QA-0417_RevJ_Leak_test_and_disposition.docx) · Word document, 39 KB

#### 1. Purpose

How to leak test, retest and disposition 7714-A assemblies for Halvorsen Truck. Leak rate is a safety characteristic \<S\> on the control plan. Every assembly is tested.

#### 2. Test

1.  Tap your badge at the HMI to sign on. The HMI shows your name until you sign off or someone else taps in.

2.  Load the assembly, close the door, press both palm buttons. The stand fills, settles and measures pressure decay.

3.  The stand decides PASS or FAIL and saves the curve. The HMI sends the result to QTrace.

4.  PASS: the birth certificate prints. Apply it and pack.

5.  FAIL: the HMI locks. Put the part in the red bin and tap to unlock.

#### 3. Retest

Seals can take a set after a short cycle, so a failed part gets one retest. A quality technician retests it on the same stand after at least 4 hours and within 24 hours. The retest is a new cycle with its own curve. QTrace updates the result from the new cycle and sets the retest count to 1. A part that fails again is scrap.

#### 4. Supervisor override

A supervisor may change FAIL to PASS without a retest only where the fixture, not the part, caused the fail, for example a torn fixture seal.

| **Step** | **What to do**                                                                                        |
|----------|-------------------------------------------------------------------------------------------------------|
| 1        | Confirm the fixture fault with maintenance. Write the maintenance work order number on form QA-F-112. |
| 2        | At any HMI, or at the lab bench PC, open the serial in QTrace and choose Override.                    |
| 3        | Enter the supervisor login and 4-digit PIN. The screen goes back to the operator's session when done. |
| 4        | File QA-F-112 in the binder in the quality lab the same shift.                                        |

Expect fewer than five overrides a month across both shifts.

#### 5. Red bin

Parts waiting for retest stay in the red bin, tagged with the time of the fail. Second shift empties the bin to scrap or to pack at the end of the shift, once every part in it has been dispositioned.

#### 6. Records

| **Record**             | **Where**           | **Kept**                      |
|------------------------|---------------------|-------------------------------|
| Result and disposition | QTrace              | Life of program plus 15 years |
| Curve                  | Stand controller    | Until overwritten             |
| QA-F-112               | Binder, quality lab | Current year plus one         |
| Daily first pass yield | 6am export          | 180 days                      |

#### 7. Changes

| **Rev** | **Date**   | **Change**                                              |
|---------|------------|---------------------------------------------------------|
| J       | 2026-02-02 | Retest window 24 hours, was end of next shift           |
| H       | 2025-08-11 | Override allowed at the lab bench PC as well as the HMI |
| G       | 2025-03-03 | Badge tap added at HMI sign-on                          |
