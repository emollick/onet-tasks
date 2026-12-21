# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-16\_extracts\_note.eml

[Open the file](inputs/2026-07-16_extracts_note.eml) · email, 1 KB

```
From: Emeka Banks <emeka.banks@hawkinspointvehicle.com>
To: Minh Matthews <minh.matthews@hawkinspointvehicle.com>
Cc: Jeremy Vandenberg <jeremy.vandenberg@hawkinspointvehicle.com>
Date: Thu, 16 Jul 2026 08:52:00 -0400
Subject: Norvane model - extracts are in your folder

Minh,

Files for the Norvane job. I pulled everything at 06:00 ET on Tuesday 14 July, by voyage, for the seven ships from 17 March to 18 June.

yard_event.csv          5,397 rows
hold.csv                529 rows
hold_audit.csv          260 rows
voyage_manifest.csv     768 rows
storage_tariff.xlsx     the three billing tables as they stand
norvane_invoices_2026Q2.xlsx   register plus 754 lines, from AR
yard_schema.sql         table definitions and code lists

The April, May and June invoices are the only ones they care about. Jeremy ran all three and they went out on the dates in the register.

Amendment 3 was signed on 18 June and Jeremy keyed the new rates on the 22nd. No memo has gone to Norvane for May yet. He is waiting for your numbers.

The agreement excerpt, the amendment and Douglas's modeling standard are in there too. Rosa sent the requirements direct.

I'm out from this afternoon until the 27th.

Emeka
```

## DM-07\_data\_modeling\_standard\_rev5.docx

[Open the file](inputs/DM-07_data_modeling_standard_rev5.docx) · Word document, 37 KB

#### DM-07 Data modeling standard

Hawkins Point Vehicle Services, Inc. Revision 5, 9 February 2026 Owner: Douglas Carroll, Data Governance  
Applies to every database HPVS builds or supplies, on any engine.

| **Rule** | Subject          | Requirement                                                                                                                                                                                                                                                          |
|----------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**    | Names            | Lower-case snake_case, singular table names. Suffixes: \_id identifier, \_no business number, \_cd code, \_dt date, \_ts timestamp, \_amt money, \_qty count, \_flag yes/no. Views start with v\_.                                                                   |
| **2**    | Grain            | State in one sentence what one row of each table and view stands for.                                                                                                                                                                                                |
| **3**    | Keys             | Where an industry identifier exists (VIN, IMO number, UN/LOCODE, SCAC) it is the primary key. Do not create a surrogate key beside it.                                                                                                                               |
| **4**    | Integrity        | Rules the data must obey are enforced in the database by constraint or trigger. A check in the load script does not satisfy this rule.                                                                                                                               |
| **5**    | Derived data     | Nothing that can be calculated from base tables is stored in a base table. Calculated results are views.                                                                                                                                                             |
| **6**    | History          | A table whose rows change over time carries one pair of columns, effective_from_dt and effective_to_dt. effective_to_dt is the last day the row applies; open rows carry 9999-12-31.                                                                                 |
| **7**    | Timestamps       | Stored in UTC. Business dates are terminal local dates, and the model documents how they are derived.                                                                                                                                                                |
| **8**    | Money            | Exact types only. No floating point in stored amounts or rates.                                                                                                                                                                                                      |
| **9**    | Codes            | Every \_cd column refers to a code table. Codes are never held in a CHECK list.                                                                                                                                                                                      |
| **10**   | Source           | Each row loaded from another system carries that system's row identifier and the load batch.                                                                                                                                                                         |
| **11**   | Metadata tables  | Each database holds its own metadata: one row per table and view (purpose, grain, source) and one row per column (definition, unit, source or rule, and whether and how it may be added up). It covers views as well as tables and must match the database as built. |
| **12**   | Repeatable build | The database builds from script on an empty file, and a batch loaded twice leaves the same data as a batch loaded once.                                                                                                                                              |
| **13**   | Departures       | A model may depart from a rule that would stop it doing its job. The design note lists each departure: rule number, reason, what is done instead. Departures are not implied by silence.                                                                             |

## VSA-2024-017\_Amendment\_3.pdf

[Open the file](inputs/VSA-2024-017_Amendment_3.pdf) · PDF, 3 KB

```
VSA-2024-017, Amendment No. 3
Page 1
AMENDMENT NO. 3 TO VEHICLE SERVICES AGREEMENT
VSA-2024-017
This Amendment is made on 18 June 2026 between Hawkins Point Vehicle Services, Inc. and Norvane
Motors of America, Inc. Terms defined in the Agreement have the same meaning here.
1. Rates. For Storage Days on and after 1 May 2026 the Schedule C rates are:
Size Class
Days 1 to 14
Days 15 to 30
Day 31 on
A
3.90
6.50
12.50
B
4.60
7.75
14.75
C
6.25
10.25
19.50
Chargeable Days before 1 May 2026 keep their numbers, and the numbering continues from them.
2. Free Time. For Receipts on and after 1 May 2026, Free Time is 10 Storage Days for Size Class A, 10 for
Size Class B and 7 for Size Class C. A Receipt before 1 May 2026 keeps the Free Time it had.
3. Size Class. With effect from 1 May 2026 the Skarv (N560) moves from Size Class C to Size Class B.
4. Invoices already issued. Section 7.2 of the Agreement applies to any invoice issued before the date of
this Amendment for Storage Days on or after 1 May 2026.
5. All other terms are unchanged.
For Hawkins Point Vehicle Services, Inc.
For Norvane Motors of America, Inc.
Stephen Oliver
Chief Operating Officer
18 June 2026
Thomas Ross
Vice President, Supply Chain
18 June 2026
```

## VSA-2024-017\_excerpt.pdf

[Open the file](inputs/VSA-2024-017_excerpt.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
VSA-2024-017, conformed excerpt
Page 1
VEHICLE SERVICES AGREEMENT VSA-2024-017
Conformed excerpt: Articles 1, 6 and 7 and Schedule C (2026)
Hawkins Point Vehicle Services, Inc. ("Processor"), Baltimore, Maryland, and Norvane Motors of America,
Inc. ("Customer"). Dated 14 November 2024. Schedule C as reset for calendar year 2026.
ARTICLE 1. DEFINITIONS (selected)
1.4 Terminal means the Processor's vehicle terminal at Hawkins Point, Baltimore.
1.5 Unit means one vehicle consigned to or for the Customer.
1.6 Receipt means the arrival of a Unit on the Terminal: at first place of rest for a Unit discharged from a
vessel, and at in-gate for a Unit arriving by road or rail. Section 6.2 governs Units that come back.
1.7 Release means the passage of a Unit out of the Terminal gate.
1.8 Storage Day means a calendar day, at local time in Baltimore, at the close of which (midnight) the Unit
is on the Terminal. The day of Receipt is a Storage Day if the Unit is still there at midnight. The day of
Release is not.
1.9 Responsible Party means the party recorded against a hold as answerable for it: Customer, Processor,
Ocean Carrier or Government.
1.10 Size Class means the class assigned to a model in Schedule C.
ARTICLE 6. STORAGE
6.1 Storage account. Each Receipt opens its own storage account. A Unit received a second time has a
second account, with its own Free Time and its own count of Chargeable Days.
6.2 Units that come back. Where a Unit re-enters the Terminal within seventy-two (72) hours of its
Release, it is treated as never having been finally released: the original Receipt continues, and Free Time and
the count of Chargeable Days resume where they stopped. Days on which the Unit was off the Terminal at
midnight are not Storage Days. A Unit that re-enters after more than seventy-two hours is a new Receipt.
6.3 Free Time. The first Storage Days of each Receipt, in the number shown in Schedule C, are free. The
number is fixed once, on the date of Receipt, by the Size Class of the Unit and the Free Time in effect on
that date. It does not change afterwards.
6.4 Excluded Days. A Storage Day at the close of which a hold is open on the Unit with the Processor or the
Ocean Carrier as Responsible Party is an Excluded Day. This applies whatever other holds are open on the
Unit. An Excluded Day is not charged and does not use Free Time.
6.5 Chargeable Days. Every other Storage Day after Free Time is used is a Chargeable Day. Chargeable
Days are numbered from one for each Receipt. The numbering runs on across month-end and does not
restart.
6.6 Rate. The charge for a Chargeable Day is the Schedule C rate for the Unit's Size Class and for the tier in
which that day's number falls, each as in effect on that Storage Day.

--- page 2 of 2 ---
VSA-2024-017, conformed excerpt
Page 2
6.7 Holds without a Responsible Party determination are recorded against the Customer until determined.
When the determination is made it applies from the time the hold was placed.
ARTICLE 7. INVOICES AND RECORDS
7.1 The Processor invoices storage monthly, for the Storage Days falling in the month, from its records as
they stand at a stated cut-off.
7.2 An issued invoice is not altered, withdrawn or reissued. Where records are corrected, or terms change,
after the cut-off, the difference is settled by a separate credit or debit memo that refers to the invoice.
7.3 A correction is recognized whichever party it favors.
7.4 The Processor keeps the yard records supporting each charge for thirty-six (36) months and gives the
Customer those that relate to its own Units on request.
SCHEDULE C. STORAGE TERMS FOR 2026 (effective 1 January 2026)
Free Time, Storage Days per Receipt, and rates in US dollars per Unit per Chargeable Day.
Size Class
Free Time
Days 1 to 10
Days 11 to 30
Day 31 on
A
7
4.25
6.50
11.00
B
7
5.00
7.75
13.00
C
5
6.75
10.25
17.50
Model
Code
Size Class
Tindra
N310
A
Tindra Estate
N315
A
Brisk
N610
A
Fjell
N420
B
Fjell Electric
N425
B
Skarv
N560
C
```

## hold.csv

[Open the file](inputs/hold.csv) · CSV table, 73 KB

| hold\_id | vin | hold\_cd | resp\_party | placed\_ts | released\_ts | created\_ts | created\_by | last\_updated\_ts | last\_updated\_by | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 60113 | YX7F4SKE8TG021778 | CS | C | 2026-03-18 11:27:56 | 2026-03-31 12:00:13 | 2026-03-18 11:47:56 | ebanks | 2026-03-31 12:15:13 | klindqvist |   |
| 60114 | YX7T3WAE0TG021739 | DP | P | 2026-03-18 13:50:20 | 2026-03-24 12:32:57 | 2026-03-18 13:51:20 | jvandenberg | 2026-03-24 13:09:57 | rtolliver | RR door dent |
| 60115 | SKRH3SBG1TG005429 | DP | P | 2026-03-18 14:19:58 | 2026-03-20 16:11:40 | 2026-03-18 14:52:58 | rtolliver | 2026-03-20 16:13:40 | apruitt |   |
| 60116 | YX7F4SKE8TG021702 | DP | P | 2026-03-18 15:05:48 | 2026-03-23 11:46:08 | 2026-03-18 15:08:48 | rtolliver | 2026-03-23 12:33:08 | rtolliver | mirror LH |
| 60117 | YX7T3BAE1TG021550 | QH | C | 2026-03-18 16:54:27 | 2026-03-22 15:16:23 | 2026-03-18 16:58:27 | apruitt | 2026-03-22 15:49:23 | apruitt | QB-2240 infotainment flash |
| 60118 | YX7T3WAE0TG021739 | PD | C | 2026-03-18 16:51:14 | 2026-03-19 16:59:28 | 2026-03-18 17:07:14 | jvandenberg | 2026-03-19 17:21:28 | apruitt |   |
| 60119 | YX7F4SBGXTG021637 | CS | C | 2026-03-19 11:23:33 | 2026-03-21 16:50:55 | 2026-03-19 11:30:33 | klindqvist | 2026-03-21 17:27:55 | apruitt | NMA-26-014 airbag module |
| 60120 | SKRH3SBG2TG005438 | DP | P | 2026-03-19 12:19:48 | 2026-04-03 17:38:20 | 2026-03-19 12:48:48 | klindqvist | 2026-04-03 18:01:20 | klindqvist | mirror LH |
| 60121 | YX7F4SKE8TG021702 | QH | C | 2026-03-19 17:41:33 | 2026-03-26 15:05:53 | 2026-03-19 17:56:33 | jvandenberg | 2026-03-26 15:20:53 | jvandenberg | QB-2240 infotainment flash |
| 60122 | YX7F4SBG3TG021639 | AW | P | 2026-03-20 16:28:29 | 2026-03-22 16:16:57 | 2026-03-20 17:06:29 | apruitt | 2026-03-22 16:27:57 | mcosta | rails back-ordered |
| 60123 | SKRM2RAEXTG005410 | DT | C | 2026-03-20 16:49:28 | 2026-03-29 16:06:30 | 2026-03-20 17:22:28 | rtolliver | 2026-03-29 16:19:30 | ebanks |   |
| 60124 | YX7B6HDE9TG021779 | CS | C | 2026-03-20 16:52:16 | 2026-03-23 13:03:11 | 2026-03-20 17:24:16 | ebanks | 2026-03-23 13:09:11 | apruitt | NMA-26-014 airbag module |
| 60125 | YX7S5VCG1TG021781 | QH | C | 2026-03-20 20:55:31 | 2026-03-31 18:55:31 | 2026-03-20 21:22:31 | rtolliver | 2026-03-31 19:02:31 | jvandenberg | QB-2231 brake hose check |
| 60126 | YX7F4SBG3TG021639 | PD | C | 2026-03-21 12:06:38 | 2026-03-22 12:15:47 | 2026-03-21 12:25:38 | rtolliver | 2026-03-22 12:55:47 | ebanks | credit hold dealer |
| 60127 | YX7S5VCG2TG021661 | DT | C | 2026-03-21 16:30:49 | 2026-03-26 13:57:29 | 2026-03-21 16:39:49 | rtolliver | 2026-03-26 14:09:29 | jvandenberg |   |
| 60128 | YX7T3BAE0TG021572 | DP | P | 2026-03-21 16:43:25 | 2026-03-25 16:49:56 | 2026-03-21 16:47:25 | jvandenberg | 2026-03-25 17:33:56 | rtolliver | mirror LH |
| 60129 | YX7T3BAE5TG021566 | QH | C | 2026-03-21 16:50:57 | 2026-04-07 14:56:46 | 2026-03-21 16:54:57 | klindqvist | 2026-04-07 15:07:46 | mcosta |   |
| 60130 | YX7S5VCG9TG021642 | DV | K | 2026-03-22 16:07:21 | 2026-04-04 16:24:58 | 2026-03-22 16:35:21 | rtolliver | 2026-04-04 16:31:58 | ebanks | lashing mark LF wheel |
| 60131 | YX7T3WAE0TG021739 | KY | P | 2026-03-22 16:46:53 | 2026-03-31 15:19:18 | 2026-03-22 16:57:53 | ebanks | 2026-03-31 16:01:18 | mcosta |   |
| 60132 | YX7B6HDE2TG021638 | CU | G | 2026-03-22 18:18:23 | 2026-03-28 13:36:41 | 2026-03-22 18:29:23 | jvandenberg | 2026-03-28 13:45:41 | klindqvist |   |
| 60133 | YX7B6HDEXTG021693 | QH | C | 2026-03-23 12:40:10 | 2026-03-25 16:51:28 | 2026-03-23 12:46:10 | klindqvist | 2026-03-25 17:36:28 | jvandenberg | QB-2240 infotainment flash |
| 60134 | SKRH3SBG1TG005429 | DP | P | 2026-03-23 14:57:37 | 2026-04-01 16:32:19 | 2026-03-23 15:13:37 | rtolliver | 2026-04-01 16:57:19 | klindqvist | RR door dent |
| 60135 | YX7B6HDE2TG021638 | DV | K | 2026-03-23 16:38:40 | 2026-03-26 16:42:19 | 2026-03-23 16:57:40 | ebanks | 2026-03-26 16:58:19 | ebanks |   |
| 60136 | YX7T3WAE2TG021564 | DP | P | 2026-03-23 18:17:56 | 2026-03-25 16:34:18 | 2026-03-23 18:56:56 | rtolliver | 2026-03-25 16:37:18 | jvandenberg | bumper scuff, bay move |
| 60137 | YX7S5VCG1TG021781 | QH | C | 2026-03-23 18:55:31 | 2026-04-05 21:55:31 | 2026-03-23 19:19:31 | ebanks | 2026-04-05 22:07:31 | apruitt | QB-2240 infotainment flash |
| 60138 | YX7T3WAE0TG021708 | DP | P | 2026-03-24 15:43:36 | 2026-03-30 16:40:06 | 2026-03-24 15:55:36 | klindqvist | 2026-03-30 17:27:06 | ebanks | RR door dent |
| 60139 | YX7F4SBG2TG021745 | QH | C | 2026-03-24 16:25:54 | 2026-03-25 16:32:45 | 2026-03-24 16:43:54 | apruitt | 2026-03-25 16:33:45 | mcosta | QB-2240 infotainment flash |
| 60140 | YX7S5VCG9TG021690 | DP | P | 2026-03-24 16:49:40 | 2026-04-05 16:51:19 | 2026-03-24 17:09:40 | rtolliver | 2026-04-05 17:23:19 | rtolliver | mirror LH |
| 60141 | YX7T3WAE0TG021708 | CU | G | 2026-03-25 12:32:21 | 2026-04-03 14:10:35 | 2026-03-25 12:56:21 | ebanks | 2026-04-03 14:17:35 | ebanks | CBP exam |
| 60142 | SKRH3SBG2TG005438 | QH | C | 2026-03-25 16:40:19 | 2026-03-26 16:34:33 | 2026-03-25 16:49:19 | mcosta | 2026-03-26 16:43:33 | mcosta | QB-2240 infotainment flash |
| 60143 | YX7T3BAE5TG021728 | DV | K | 2026-03-25 16:55:26 | 2026-03-27 11:05:37 | 2026-03-25 17:12:26 | apruitt | 2026-03-27 11:42:37 | ebanks | lashing mark LF wheel |
| 60144 | YX7B6HDE2TG021638 | DT | C | 2026-03-26 16:53:43 | 2026-03-27 16:57:02 | 2026-03-26 17:01:43 | rtolliver | 2026-03-27 17:45:02 | jvandenberg |   |
| 60145 | YX7S5VCG9TG021690 | CS | C | 2026-03-26 16:43:13 | 2026-04-03 16:47:21 | 2026-03-26 17:05:13 | apruitt | 2026-04-03 17:26:21 | ebanks | NMA-26-011 seat rail |
| 60146 | SKRH3SBG4TG005392 | QH | C | 2026-03-26 16:54:56 | 2026-03-28 14:37:40 | 2026-03-26 17:05:56 | rtolliver | 2026-03-28 15:25:40 | klindqvist | QB-2252 label |
| 60147 | YX7B6HDE9TG021779 | AW | P | 2026-03-26 16:49:54 | 2026-04-01 16:47:26 | 2026-03-26 17:13:54 | ebanks | 2026-04-01 17:34:26 | klindqvist |   |
| 60148 | YX7T3BAE1TG021550 | QH | C | 2026-03-27 12:02:41 | 2026-04-11 16:33:59 | 2026-03-27 12:04:41 | apruitt | 2026-04-11 17:07:59 | mcosta |   |
| 60149 | YX7F4SBG2TG021745 | DV | K | 2026-03-28 16:29:37 | 2026-04-05 13:50:35 | 2026-03-28 16:57:37 | ebanks | 2026-04-05 13:52:35 | ebanks |   |
| 60151 | YX7F4SBG2TG021745 | DP | P | 2026-03-28 16:39:13 | 2026-03-30 11:02:39 | 2026-03-28 17:17:13 | ebanks | 2026-03-30 11:34:39 | ebanks | RR door dent |
| 60152 | YX7T3BAE0TG021572 | DP | P | 2026-03-29 11:24:43 | 2026-03-31 20:05:09 | 2026-03-29 11:46:43 | jvandenberg | 2026-03-31 20:54:09 | jvandenberg | bumper scuff, bay move |
| 60153 | YX7F4SKE8TG021778 | DT | C | 2026-03-29 15:38:08 | 2026-04-05 11:27:34 | 2026-03-29 15:59:08 | jvandenberg | 2026-04-05 11:51:34 | jvandenberg |   |
| 60154 | YX7T3BAE1TG021550 | AW | P | 2026-03-29 16:08:45 | 2026-04-03 16:56:29 | 2026-03-29 16:12:45 | apruitt | 2026-04-03 17:37:29 | ebanks |   |
| 60155 | YX7S5VCG1TG021781 | DP | P | 2026-03-29 18:55:31 | 2026-04-03 18:55:31 | 2026-03-29 19:21:31 | ebanks | 2026-04-03 19:35:31 | ebanks | mirror LH |
| 60156 | YX7S5VCG9TG021642 | QH | C | 2026-03-29 19:17:47 | 2026-04-03 16:38:12 | 2026-03-29 19:32:47 | jvandenberg | 2026-04-03 17:26:12 | ebanks | QB-2231 brake hose check |
| 60157 | YX7T3BAE5TG021776 | CS | C | 2026-03-30 11:54:00 | 2026-04-03 15:09:35 | 2026-03-30 12:16:00 | rtolliver | 2026-04-03 15:34:35 | ebanks |   |
| 60158 | YX7T3WAE3TG021783 | CS | C | 2026-03-30 16:10:34 | 2026-04-03 16:30:01 | 2026-03-30 16:20:34 | rtolliver | 2026-04-03 16:49:01 | rtolliver |   |
| 60159 | YX7T3WAE2TG021564 | QH | C | 2026-03-30 16:09:04 | 2026-04-01 16:05:10 | 2026-03-30 16:42:04 | jvandenberg | 2026-04-01 16:45:10 | rtolliver | QB-2252 label |
| 60160 | SKRH3SBG2TG005438 | DP | P | 2026-03-30 16:34:27 | 2026-04-09 19:32:12 | 2026-03-30 16:53:27 | ebanks | 2026-04-09 19:33:12 | ebanks | mirror LH |
| 60161 | YX7T3WAE3TG021783 | QH | C | 2026-03-31 13:08:33 | 2026-04-08 16:24:36 | 2026-03-31 13:46:33 | mcosta | 2026-04-08 16:26:36 | klindqvist | QB-2240 infotainment flash |
| 60162 | SKRM2RAEXTB005517 | PD | C | 2026-04-01 14:00:08 | 2026-04-10 14:07:36 | 2026-04-01 14:40:08 | rtolliver | 2026-04-10 14:16:36 | apruitt | credit hold dealer |
| 60163 | YX7B6HDEXTG021693 | CU | G | 2026-04-01 16:09:35 | 2026-04-05 16:27:48 | 2026-04-01 16:39:35 | ebanks | 2026-04-05 16:28:48 | apruitt |   |
| 60164 | YX7F4SBG7TB021866 | DT | C | 2026-04-01 16:56:26 | 2026-04-07 16:28:40 | 2026-04-01 17:05:26 | ebanks | 2026-04-07 16:39:40 | ebanks |   |
| 60165 | YX7F4SBG7TB021866 | DT | C | 2026-04-01 17:40:54 | 2026-04-03 17:12:58 | 2026-04-01 17:44:54 | ebanks | 2026-04-03 17:52:58 | ebanks | survey pending |
| 60166 | YX7T3BAE0TB022024 | QH | C | 2026-04-02 16:21:40 | 2026-04-21 16:20:49 | 2026-04-02 16:28:40 | mcosta | 2026-04-21 16:21:49 | apruitt | QB-2240 infotainment flash |
| 60167 | YX7T3BAE5TG021776 | DV | K | 2026-04-02 16:44:56 | 2026-04-17 16:53:52 | 2026-04-02 16:54:56 | ebanks | 2026-04-17 17:38:52 | ebanks | roof scratch - stow |
| 60168 | SKRH3SBG1TB005489 | DP | P | 2026-04-03 12:23:42 | 2026-04-08 15:11:03 | 2026-04-03 13:03:42 | apruitt | 2026-04-08 16:01:03 | mcosta |   |
| 60169 | SKRH3SBG1TB005489 | KY | P | 2026-04-03 14:07:42 | 2026-04-11 16:12:26 | 2026-04-03 14:14:42 | apruitt | 2026-04-11 16:49:26 | rtolliver |   |
| 60170 | YX7F4SKE4TB021919 | QH | C | 2026-04-03 14:35:31 | 2026-04-05 16:07:25 | 2026-04-03 14:38:31 | mcosta | 2026-04-05 16:57:25 | jvandenberg |   |
| 60171 | YX7F4SBG5TB021994 | PD | C | 2026-04-03 16:12:24 | 2026-04-08 19:23:19 | 2026-04-03 16:17:24 | apruitt | 2026-04-08 19:42:19 | rtolliver | dealer realloc |
| 60172 | SKRH3SBG7TB005545 | QH | C | 2026-04-03 16:24:00 | 2026-04-12 16:37:55 | 2026-04-03 16:30:00 | klindqvist | 2026-04-12 17:14:55 | mcosta | QB-2252 label |

… (470 more rows in the original file)

## hold\_audit.csv

[Open the file](inputs/hold_audit.csv) · CSV table, 20 KB

| audit\_id | hold\_id | op | column\_name | old\_value | new\_value | changed\_ts | changed\_by |
|---|---|---|---|---|---|---|---|
| 4401 | 60331 | U | released\_ts |   | 2026-05-18 13:42:45 | 2026-05-18 14:01:45 | apruitt |
| 4402 | 60402 | U | released\_ts |   | 2026-05-18 15:58:27 | 2026-05-18 16:05:27 | klindqvist |
| 4403 | 60424 | U | released\_ts |   | 2026-05-18 16:48:12 | 2026-05-18 17:04:12 | klindqvist |
| 4404 | 60358 | U | released\_ts |   | 2026-05-18 16:55:29 | 2026-05-18 17:09:29 | rtolliver |
| 4405 | 60414 | U | released\_ts |   | 2026-05-18 16:38:59 | 2026-05-18 17:17:59 | ebanks |
| 4406 | 60409 | U | released\_ts |   | 2026-05-18 19:50:43 | 2026-05-18 20:17:43 | ebanks |
| 4407 | 60411 | U | released\_ts |   | 2026-05-18 19:50:32 | 2026-05-18 20:40:32 | apruitt |
| 4408 | 60379 | U | released\_ts |   | 2026-05-19 16:18:38 | 2026-05-19 16:53:38 | mcosta |
| 4409 | 60326 | U | released\_ts |   | 2026-05-19 16:46:07 | 2026-05-19 17:08:07 | klindqvist |
| 4410 | 60389 | U | released\_ts |   | 2026-05-19 16:29:35 | 2026-05-19 17:09:35 | klindqvist |
| 4411 | 60381 | U | released\_ts |   | 2026-05-19 16:46:58 | 2026-05-19 17:17:58 | apruitt |
| 4412 | 60359 | U | released\_ts |   | 2026-05-20 00:38:23 | 2026-05-20 01:08:23 | klindqvist |
| 4413 | 60368 | U | released\_ts |   | 2026-05-20 13:53:22 | 2026-05-20 14:12:22 | rtolliver |
| 4414 | 60408 | U | released\_ts |   | 2026-05-20 15:28:21 | 2026-05-20 15:30:21 | apruitt |
| 4415 | 60429 | U | released\_ts |   | 2026-05-20 16:05:41 | 2026-05-20 16:40:41 | mcosta |
| 4416 | 60419 | U | released\_ts |   | 2026-05-20 16:32:07 | 2026-05-20 16:59:07 | jvandenberg |
| 4417 | 60413 | U | released\_ts |   | 2026-05-20 16:34:10 | 2026-05-20 17:03:10 | mcosta |
| 4418 | 60425 | U | released\_ts |   | 2026-05-20 16:54:49 | 2026-05-20 17:23:49 | jvandenberg |
| 4419 | 60431 | U | released\_ts |   | 2026-05-21 11:18:05 | 2026-05-21 11:36:05 | klindqvist |
| 4420 | 60439 | U | released\_ts |   | 2026-05-21 15:08:56 | 2026-05-21 15:15:56 | rtolliver |
| 4421 | 60447 | U | released\_ts |   | 2026-05-21 16:04:22 | 2026-05-21 16:07:22 | jvandenberg |
| 4422 | 60396 | U | released\_ts |   | 2026-05-21 16:04:58 | 2026-05-21 16:37:58 | apruitt |
| 4423 | 60367 | U | released\_ts |   | 2026-05-21 16:37:42 | 2026-05-21 16:39:42 | mcosta |
| 4424 | 60434 | U | released\_ts |   | 2026-05-21 16:06:36 | 2026-05-21 16:55:36 | ebanks |
| 4425 | 60361 | U | released\_ts |   | 2026-05-21 16:21:30 | 2026-05-21 17:04:30 | apruitt |
| 4426 | 60394 | U | released\_ts |   | 2026-05-21 18:35:16 | 2026-05-21 18:36:16 | klindqvist |
| 4427 | 60428 | U | released\_ts |   | 2026-05-21 19:46:28 | 2026-05-21 20:04:28 | rtolliver |
| 4428 | 60363 | U | released\_ts |   | 2026-05-22 13:00:03 | 2026-05-22 13:45:03 | rtolliver |
| 4429 | 60445 | U | released\_ts |   | 2026-05-22 16:17:54 | 2026-05-22 16:26:54 | klindqvist |
| 4430 | 60441 | U | released\_ts |   | 2026-05-22 16:12:44 | 2026-05-22 16:44:44 | rtolliver |
| 4431 | 60412 | U | released\_ts |   | 2026-05-22 16:33:23 | 2026-05-22 16:50:23 | jvandenberg |
| 4432 | 60458 | U | released\_ts |   | 2026-05-22 16:21:34 | 2026-05-22 16:51:34 | rtolliver |
| 4433 | 60374 | U | released\_ts |   | 2026-05-22 16:18:50 | 2026-05-22 16:52:50 | ebanks |
| 4434 | 60404 | U | released\_ts |   | 2026-05-22 16:29:21 | 2026-05-22 17:00:21 | klindqvist |
| 4435 | 60442 | U | released\_ts |   | 2026-05-22 16:41:59 | 2026-05-22 17:09:59 | mcosta |
| 4436 | 60426 | U | released\_ts |   | 2026-05-22 16:44:51 | 2026-05-22 17:17:51 | mcosta |
| 4437 | 60443 | U | released\_ts |   | 2026-05-22 16:55:15 | 2026-05-22 17:23:15 | jvandenberg |
| 4438 | 60450 | U | released\_ts |   | 2026-05-22 16:35:50 | 2026-05-22 17:23:50 | rtolliver |
| 4439 | 60438 | U | released\_ts |   | 2026-05-22 17:52:54 | 2026-05-22 18:19:54 | jvandenberg |
| 4440 | 60427 | U | released\_ts |   | 2026-05-22 20:00:09 | 2026-05-22 20:48:09 | mcosta |
| 4441 | 60455 | U | released\_ts |   | 2026-05-23 11:15:17 | 2026-05-23 11:24:17 | klindqvist |
| 4442 | 60436 | U | released\_ts |   | 2026-05-23 12:52:37 | 2026-05-23 13:25:37 | apruitt |
| 4443 | 60375 | U | released\_ts |   | 2026-05-23 16:12:19 | 2026-05-23 16:49:19 | ebanks |
| 4444 | 60462 | U | released\_ts |   | 2026-05-23 18:00:52 | 2026-05-23 18:42:52 | mcosta |
| 4445 | 60463 | U | released\_ts |   | 2026-05-23 19:34:18 | 2026-05-23 20:08:18 | klindqvist |
| 4446 | 60456 | U | released\_ts |   | 2026-05-24 11:35:28 | 2026-05-24 11:46:28 | rtolliver |
| 4447 | 60461 | U | released\_ts |   | 2026-05-24 11:11:04 | 2026-05-24 11:54:04 | mcosta |
| 4448 | 60421 | U | released\_ts |   | 2026-05-24 14:34:34 | 2026-05-24 15:02:34 | ebanks |
| 4449 | 60448 | U | released\_ts |   | 2026-05-24 14:49:00 | 2026-05-24 15:05:00 | klindqvist |
| 4450 | 60437 | U | released\_ts |   | 2026-05-24 16:14:45 | 2026-05-24 16:19:45 | rtolliver |
| 4451 | 60449 | U | released\_ts |   | 2026-05-24 16:03:56 | 2026-05-24 16:29:56 | klindqvist |
| 4452 | 60467 | U | released\_ts |   | 2026-05-24 16:05:11 | 2026-05-24 16:42:11 | mcosta |
| 4453 | 60435 | U | released\_ts |   | 2026-05-24 16:07:47 | 2026-05-24 16:45:47 | ebanks |
| 4454 | 60423 | U | released\_ts |   | 2026-05-24 16:52:13 | 2026-05-24 16:59:13 | ebanks |
| 4455 | 60407 | U | released\_ts |   | 2026-05-24 16:36:16 | 2026-05-24 17:13:16 | ebanks |
| 4456 | 60451 | U | released\_ts |   | 2026-05-24 17:12:13 | 2026-05-24 17:20:13 | jvandenberg |
| 4457 | 60440 | U | released\_ts |   | 2026-05-24 19:46:16 | 2026-05-24 20:29:16 | mcosta |
| 4458 | 60459 | U | released\_ts |   | 2026-05-25 11:48:10 | 2026-05-25 12:01:10 | rtolliver |
| 4459 | 60460 | U | released\_ts |   | 2026-05-25 16:28:38 | 2026-05-25 16:37:38 | ebanks |

… (201 more rows in the original file)

## norvane\_data\_requirements\_rev4.docx

[Open the file](inputs/norvane_data_requirements_rev4.docx) · Word document, 38 KB

#### VIN storage data: what the model has to answer

Norvane Motors of America, Inbound Logistics and Finance. Revision 4, 13 July 2026.  
Owners: Rosa Mendez (Inbound Logistics), Wayne Lynch (Finance).

##### 1. Use

One database covering every Norvane unit handled at the Hawkins Point terminal, opened by Logistics, Finance and our two haul-away carriers. Most users know Excel and basic SQL and will work from the views. Finance will add the extract HPVS sends each month, at least to the end of 2027. March 2026 storage is settled; report from April.

##### 2. Questions

| **No.** | The model must be able to answer                                                                                                                                                   |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R1**  | Where any unit stood at any past date and time: on or off the terminal, and which holds were open.                                                                                 |
| **R2**  | For each unit and month: storage days, excluded days, free days used, chargeable days by rate tier, and the charge, on the records as they are now and the agreement as it is now. |
| **R3**  | The same figures on the records as they stood at any past date and time we choose, including each invoice cut-off.                                                                 |
| **R4**  | What was invoiced, line by line, exactly as issued. Finance books to these lines and they can never move.                                                                          |
| **R5**  | For any line where the charge now differs from the invoice: how much, and what caused it.                                                                                          |
| **R6**  | Days on hold by month, by hold code and by responsible party, with totals that do not count a day twice.                                                                           |
| **R7**  | Average dwell by model, by month, and rolled up to quarter and year.                                                                                                               |
| **R8**  | For any charged day, the yard records that put the unit on the terminal that day and the rate row that priced it.                                                                  |
| **R9**  | New hold codes, models, size classes, rate tiers, amendments and a second terminal (planned for 2027) go in as data. We do not want to alter tables.                               |

##### 3. Figures to send with the model

One worksheet each, April to June 2026, taken from the views.

| **No.** | Figure                                                                                                                                                            |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **F1**  | Units on the terminal at the close of 30 April, 31 May and 30 June, by model.                                                                                     |
| **F2**  | R2 totals by month.                                                                                                                                               |
| **F3**  | Storage charge for each invoice month on the records as they stood at that invoice's cut-off, set against the invoice.                                            |
| **F4**  | Every invoice line and every unit-month with a charge now: invoiced, current, difference, cause. Totals by month and by cause that add to the overall difference. |
| **F5**  | R6 for each month and the quarter.                                                                                                                                |
| **F6**  | R7 for each month and the quarter, by model and overall.                                                                                                          |
| **F7**  | For the eight VINs below: each receipt with its in and out times, then invoiced and current charge by month.                                                      |

VINs for F7:

> YX7F4SBG5TB022076 YX7T3BAE9TB022507
>
> YX7T3BAE4TG022420 YX7T3BAE7TG022296
>
> YX7T3WAE4TG022280 YX7T3BAE7TG022170
>
> YX7S5VCG7TB022530 YX7S5VCG2TG021692

##### 4. Definitions

- Storage day, excluded day, free time, chargeable day, receipt and release: as in the services agreement.

- Hold day: a storage day at the close of which at least one hold is open on the unit. Holds of any responsible party count.

- Dwell: elapsed time from receipt to final release, in days to one decimal, for receipts whose final release fell in the period. Time off the terminal inside one receipt is not deducted.

- Month: calendar month of the storage day, or of the final release for dwell, at terminal local time.

## norvane\_invoices\_2026Q2.xlsx

[Open the file](inputs/norvane_invoices_2026Q2.xlsx) · Excel workbook, 44 KB

**Sheet: Register**

| Norvane Motors of America - storage invoices, Q2 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| invoice\_no | period | charge type | record cut-off (ET) | issued | lines | total\_usd | run\_by | batch\_job | note |
| INV-260418 | 2026-04 | Storage | 2026-05-04 18:00 | 2026-05-06 | 219 | 19639 | svc\_billing | BILL\_STG01 |   |
| INV-260533 | 2026-05 | Storage | 2026-06-03 18:00 | 2026-06-05 | 292 | 30592.2 | svc\_billing | BILL\_STG01 |   |
| INV-260641 | 2026-06 | Storage | 2026-07-06 18:00 | 2026-07-08 | 243 | 23109.4 | svc\_billing | BILL\_STG01 | Amd 3 rates |

**Sheet: Lines**

| invoice\_no | line\_no | vin | model\_cd | size\_class | receipt\_dt | tier1\_days | tier2\_days | tier3\_days | chargeable\_days | amount\_usd |
|---|---|---|---|---|---|---|---|---|---|---|
| INV-260418 | 1 | YX7F4SKEXTG021541 | N425 | B | 2026-03-17 | 2 | 10 | 0 | 12 | 87.5 |
| INV-260418 | 2 | YX7T3BAE1TG021550 | N310 | A | 2026-03-17 | 5 | 6 | 0 | 11 | 60.25 |
| INV-260418 | 3 | YX7T3BAE5TG021552 | N310 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 4 | YX7T3BAE6TG021558 | N310 | A | 2026-03-17 | 2 | 20 | 6 | 28 | 204.5 |
| INV-260418 | 5 | YX7T3WAE2TG021564 | N315 | A | 2026-03-17 | 4 | 20 | 6 | 30 | 213 |
| INV-260418 | 6 | YX7F4SBG0TG021565 | N420 | B | 2026-03-17 | 2 | 16 | 0 | 18 | 134 |
| INV-260418 | 7 | YX7T3BAE5TG021566 | N310 | A | 2026-03-17 | 2 | 8 | 0 | 10 | 60.5 |
| INV-260418 | 8 | YX7T3BAE0TG021572 | N310 | A | 2026-03-17 | 8 | 6 | 0 | 14 | 73 |
| INV-260418 | 9 | YX7T3WAE3TG021573 | N315 | A | 2026-03-17 | 2 | 16 | 0 | 18 | 112.5 |
| INV-260418 | 10 | YX7S5VCG0TG021576 | N560 | C | 2026-03-17 | 0 | 12 | 0 | 12 | 123 |
| INV-260418 | 11 | YX7S5VCG4TG021581 | N560 | C | 2026-03-17 | 0 | 18 | 0 | 18 | 184.5 |
| INV-260418 | 12 | YX7F4SBG3TG021592 | N420 | B | 2026-03-17 | 2 | 9 | 0 | 11 | 79.75 |
| INV-260418 | 13 | YX7S5VCG8TG021597 | N560 | C | 2026-03-17 | 0 | 3 | 0 | 3 | 30.75 |
| INV-260418 | 14 | YX7S5VCGXTG021598 | N560 | C | 2026-03-17 | 0 | 4 | 0 | 4 | 41 |
| INV-260418 | 15 | YX7F4SKE7TG021612 | N425 | B | 2026-03-17 | 2 | 20 | 5 | 27 | 230 |
| INV-260418 | 16 | YX7B6HDE7TG021618 | N610 | A | 2026-03-17 | 2 | 10 | 0 | 12 | 73.5 |
| INV-260418 | 17 | YX7S5VCG2TG021627 | N560 | C | 2026-03-17 | 0 | 20 | 10 | 30 | 380 |
| INV-260418 | 18 | YX7F4SBGXTG021637 | N420 | B | 2026-03-17 | 2 | 12 | 0 | 14 | 103 |
| INV-260418 | 19 | YX7S5VCG9TG021642 | N560 | C | 2026-03-17 | 9 | 0 | 0 | 9 | 60.75 |
| INV-260418 | 20 | YX7S5VCGXTG021651 | N560 | C | 2026-03-17 | 0 | 14 | 0 | 14 | 143.5 |
| INV-260418 | 21 | YX7F4SKE5TG021656 | N425 | B | 2026-03-17 | 2 | 6 | 0 | 8 | 56.5 |
| INV-260418 | 22 | YX7T3WAE3TG021671 | N315 | A | 2026-03-17 | 2 | 20 | 5 | 27 | 193.5 |
| INV-260418 | 23 | YX7T3BAE4TG021672 | N310 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 24 | YX7T3BAE5TG021681 | N310 | A | 2026-03-17 | 2 | 4 | 0 | 6 | 34.5 |
| INV-260418 | 25 | YX7T3WAEXTG021683 | N315 | A | 2026-03-17 | 2 | 10 | 0 | 12 | 73.5 |
| INV-260418 | 26 | YX7B6HDE6TG021688 | N610 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 27 | YX7S5VCG9TG021690 | N560 | C | 2026-03-17 | 1 | 0 | 0 | 1 | 6.75 |
| INV-260418 | 28 | YX7S5VCG2TG021692 | N560 | C | 2026-03-17 | 0 | 20 | 10 | 30 | 380 |
| INV-260418 | 29 | YX7B6HDEXTG021693 | N610 | A | 2026-03-17 | 2 | 20 | 4 | 26 | 182.5 |
| INV-260418 | 30 | YX7F4SBG5TG021707 | N420 | B | 2026-03-17 | 2 | 0 | 0 | 2 | 10 |
| INV-260418 | 31 | YX7T3WAE0TG021708 | N315 | A | 2026-03-17 | 8 | 0 | 0 | 8 | 34 |
| INV-260418 | 32 | YX7F4SBG9TG021709 | N420 | B | 2026-03-17 | 2 | 20 | 8 | 30 | 269 |
| INV-260418 | 33 | YX7F4SBG7TG021711 | N420 | B | 2026-03-17 | 2 | 6 | 0 | 8 | 56.5 |
| INV-260418 | 34 | YX7T3BAE0TG021720 | N310 | A | 2026-03-17 | 2 | 11 | 0 | 13 | 80 |
| INV-260418 | 35 | YX7F4SKE3TG021722 | N425 | B | 2026-03-17 | 2 | 15 | 0 | 17 | 126.25 |
| INV-260418 | 36 | YX7F4SBG7TG021725 | N420 | B | 2026-03-17 | 2 | 20 | 8 | 30 | 269 |
| INV-260418 | 37 | YX7S5VCG4TG021726 | N560 | C | 2026-03-17 | 0 | 20 | 3 | 23 | 257.5 |
| INV-260418 | 38 | YX7T3BAE2TG021735 | N310 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 39 | YX7T3WAE5TG021736 | N315 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 40 | YX7F4SBG3TG021737 | N420 | B | 2026-03-17 | 2 | 20 | 8 | 30 | 269 |
| INV-260418 | 41 | YX7T3BAE6TG021740 | N310 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 42 | YX7F4SBG2TG021745 | N420 | B | 2026-03-17 | 2 | 0 | 0 | 2 | 10 |
| INV-260418 | 43 | YX7S5VCGXTG021746 | N560 | C | 2026-03-17 | 0 | 1 | 0 | 1 | 10.25 |
| INV-260418 | 44 | YX7F4SBG8TG021748 | N420 | B | 2026-03-17 | 2 | 20 | 8 | 30 | 269 |
| INV-260418 | 45 | YX7F4SBG1TG021753 | N420 | B | 2026-03-17 | 2 | 20 | 8 | 30 | 269 |
| INV-260418 | 46 | YX7S5VCG8TG021762 | N560 | C | 2026-03-17 | 0 | 16 | 0 | 16 | 164 |
| INV-260418 | 47 | YX7F4SBG1TG021767 | N420 | B | 2026-03-17 | 2 | 19 | 0 | 21 | 157.25 |
| INV-260418 | 48 | YX7T3WAE9TG021769 | N315 | A | 2026-03-17 | 1 | 0 | 0 | 1 | 4.25 |
| INV-260418 | 49 | YX7T3BAE4TG021770 | N310 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 50 | YX7F4SBG0TG021775 | N420 | B | 2026-03-17 | 2 | 4 | 0 | 6 | 41 |
| INV-260418 | 51 | YX7T3BAE5TG021776 | N310 | A | 2026-03-17 | 2 | 13 | 0 | 15 | 93 |
| INV-260418 | 52 | YX7F4SKE8TG021778 | N425 | B | 2026-03-17 | 2 | 20 | 6 | 28 | 243 |
| INV-260418 | 53 | YX7B6HDE9TG021779 | N610 | A | 2026-03-17 | 6 | 0 | 0 | 6 | 25.5 |
| INV-260418 | 54 | YX7F4SBG4TG021780 | N420 | B | 2026-03-17 | 2 | 4 | 0 | 6 | 41 |
| INV-260418 | 55 | YX7S5VCG1TG021781 | N560 | C | 2026-03-17 | 3 | 20 | 5 | 28 | 312.75 |
| INV-260418 | 56 | YX7T3WAE3TG021783 | N315 | A | 2026-03-17 | 2 | 20 | 8 | 30 | 226.5 |
| INV-260418 | 57 | YX7S5VCG8TB021788 | N560 | C | 2026-03-31 | 10 | 4 | 0 | 14 | 108.5 |
| INV-260418 | 58 | YX7T3BAE6TB021797 | N310 | A | 2026-03-31 | 8 | 0 | 0 | 8 | 34 |
| INV-260418 | 59 | YX7F4SKE1TB021800 | N425 | B | 2026-03-31 | 10 | 14 | 0 | 24 | 158.5 |

… (695 more rows in the original file)

## storage\_tariff.xlsx

[Open the file](inputs/storage_tariff.xlsx) · Excel workbook, 9 KB

**Sheet: storage\_rate**

| rate\_id | cust\_cd | size\_class | from\_day | to\_day | rate\_usd | cost\_floor\_usd | eff\_from\_dt | entered\_ts | entered\_by | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|
| 301 | NORV | A | 1 | 10 | 4.25 | 3.1 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 302 | NORV | A | 11 | 30 | 6.5 | 3.1 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 303 | NORV | A | 31 |   | 11 | 3.1 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 304 | NORV | B | 1 | 10 | 5 | 3.65 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 305 | NORV | B | 11 | 30 | 7.75 | 3.65 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 306 | NORV | B | 31 |   | 13 | 3.65 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 307 | NORV | C | 1 | 10 | 6.75 | 5.05 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 308 | NORV | C | 11 | 30 | 10.25 | 5.05 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 309 | NORV | C | 31 |   | 17.5 | 5.05 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 310 | NORV | A | 1 | 14 | 3.9 | 3.1 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 311 | NORV | A | 15 | 30 | 6.5 | 3.1 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 312 | NORV | A | 31 |   | 12.5 | 3.1 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 313 | NORV | B | 1 | 14 | 4.6 | 3.65 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 314 | NORV | B | 15 | 30 | 7.75 | 3.65 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 315 | NORV | B | 31 |   | 14.75 | 3.65 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 316 | NORV | C | 1 | 14 | 6.25 | 5.05 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 317 | NORV | C | 15 | 30 | 10.25 | 5.05 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 318 | NORV | C | 31 |   | 19.5 | 5.05 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 319 | KSTL | KA | 1 | 20 | 3.6 | 3.05 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 320 | KSTL | KA | 21 |   | 5.8 | 3.05 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 321 | KSTL | KB | 1 | 20 | 4.15 | 3.4 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 322 | KSTL | KB | 21 |   | 6.9 | 3.4 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |

**Sheet: free\_time**

| free\_id | cust\_cd | size\_class | free\_days | eff\_from\_dt | entered\_ts | entered\_by | source\_ref |
|---|---|---|---|---|---|---|---|
| 51 | NORV | A | 7 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 52 | NORV | B | 7 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 53 | NORV | C | 5 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 54 | KSTL | KA | 12 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 55 | KSTL | KB | 12 | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 56 | NORV | A | 10 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 57 | NORV | B | 10 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |
| 58 | NORV | C | 7 | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |

**Sheet: model\_class**

| map\_id | cust\_cd | model\_cd | model\_name | size\_class | eff\_from\_dt | entered\_ts | entered\_by | source\_ref |
|---|---|---|---|---|---|---|---|---|
| 81 | NORV | N310 | Tindra | A | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 82 | NORV | N315 | Tindra Estate | A | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 83 | NORV | N420 | Fjell | B | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 84 | NORV | N425 | Fjell Electric | B | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 85 | NORV | N560 | Skarv | C | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 86 | NORV | N610 | Brisk | A | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2024-017 Sch C |
| 87 | KSTL | K20 | Merlin | KA | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 88 | KSTL | K35 | Harrier | KB | 2026-01-01 | 2025-12-19 15:12 | jvandenberg | VSA-2023-009 Sch B |
| 89 | NORV | N560 | Skarv | B | 2026-05-01 | 2026-06-22 14:40 | jvandenberg | VSA-2024-017 Amd 3 |

## voyage\_manifest.csv

[Open the file](inputs/voyage_manifest.csv) · CSV table, 93 KB

| voyage\_no | vessel\_name | pol\_cd | pod\_cd | arrival\_dt | vin | cust\_cd | model\_cd | model\_name | model\_yr | spec\_cd | order\_type | color | dest\_dealer | bl\_no |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKEXTG021541 | NORV | N425 | Fjell Electric | 2026 | US | STK | Moss | PITTSBURGH PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE1TG021550 | NORV | N310 | Tindra | 2026 | US | STK | Signal Red | KING OF PRUSSIA PA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE5TG021552 | NORV | N310 | Tindra | 2026 | US | STK | Signal Red | COLUMBUS OH | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG1TG021557 | NORV | N420 | Fjell | 2026 | US | STK | Signal Red | CHARLOTTE NC | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE6TG021558 | NORV | N310 | Tindra | 2026 | US | STK | Ink Black | KING OF PRUSSIA PA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE9TG021563 | NORV | N425 | Fjell Electric | 2026 | US | STK | Granite | COLUMBUS OH | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE2TG021564 | NORV | N315 | Tindra Estate | 2026 | US | STK | Birch White | NORFOLK VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG0TG021565 | NORV | N420 | Fjell | 2026 | US | STK | Fjord Blue | CHARLOTTE NC | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE5TG021566 | NORV | N310 | Tindra | 2026 | US | STK | Signal Red | COLUMBUS OH | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAEXTG021571 | NORV | N315 | Tindra Estate | 2026 | US | STK | Granite | RALEIGH NC | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE0TG021572 | NORV | N310 | Tindra | 2026 | US | STK | Birch White | KING OF PRUSSIA PA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE3TG021573 | NORV | N315 | Tindra Estate | 2026 | US | STK | Silver Frost | CHARLOTTE NC | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG3TG021575 | NORV | N420 | Fjell | 2026 | US | STK | Silver Frost | WILMINGTON DE | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG0TG021576 | NORV | N560 | Skarv | 2026 | US | STK | Birch White | RALEIGH NC | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG2TG021577 | NORV | N560 | Skarv | 2026 | US | STK | Ink Black | PITTSBURGH PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAEXTG021580 | NORV | N310 | Tindra | 2026 | US | STK | Birch White | ROANOKE VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG4TG021581 | NORV | N560 | Skarv | 2026 | US | STK | Signal Red | PITTSBURGH PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE3TG021582 | NORV | N310 | Tindra | 2026 | US | STK | Moss | PITTSBURGH PA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG7TG021591 | NORV | N560 | Skarv | 2026 | US | STK | Granite | RALEIGH NC | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG3TG021592 | NORV | N420 | Fjell | 2026 | US | STK | Granite | ROANOKE VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG8TG021597 | NORV | N560 | Skarv | 2026 | US | STK | Moss | WILMINGTON DE | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCGXTG021598 | NORV | N560 | Skarv | 2026 | US | STK | Silver Frost | COLUMBUS OH | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE4TG021607 | NORV | N310 | Tindra | 2026 | US | STK | Fjord Blue | ANNAPOLIS MD | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE7TG021612 | NORV | N425 | Fjell Electric | 2026 | US | STK | Moss | TOWSON MD | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG4TG021617 | NORV | N420 | Fjell | 2026 | US | STK | Signal Red | ROANOKE VA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7B6HDE7TG021618 | NORV | N610 | Brisk | 2026 | US | STK | Fjord Blue | ROANOKE VA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG2TG021627 | NORV | N560 | Skarv | 2026 | US | STK | Moss | CHERRY HILL NJ | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE2TG021628 | NORV | N315 | Tindra Estate | 2026 | US | STK | Fjord Blue | RICHMOND VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBGXTG021637 | NORV | N420 | Fjell | 2026 | US | STK | Signal Red | KING OF PRUSSIA PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7B6HDE2TG021638 | NORV | N610 | Brisk | 2026 | US | STK | Granite | TYSONS VA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG3TG021639 | NORV | N420 | Fjell | 2026 | US | STK | Granite | FREDERICK MD | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG9TG021642 | NORV | N560 | Skarv | 2026 | US | STK | Granite | FREDERICK MD | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCGXTG021651 | NORV | N560 | Skarv | 2026 | US | STK | Signal Red | ROANOKE VA | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE5TG021656 | NORV | N425 | Fjell Electric | 2026 | US | STK | Moss | PITTSBURGH PA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG2TG021661 | NORV | N560 | Skarv | 2026 | US | STK | Birch White | TYSONS VA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE0TG021662 | NORV | N425 | Fjell Electric | 2026 | US | STK | Signal Red | COLUMBUS OH | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE3TG021671 | NORV | N315 | Tindra Estate | 2026 | US | STK | Fjord Blue | ROANOKE VA | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE4TG021672 | NORV | N310 | Tindra | 2026 | US | STK | Moss | KING OF PRUSSIA PA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE5TG021681 | NORV | N310 | Tindra | 2026 | US | STK | Ink Black | CHERRY HILL NJ | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG4TG021682 | NORV | N420 | Fjell | 2026 | US | STK | Silver Frost | RICHMOND VA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAEXTG021683 | NORV | N315 | Tindra Estate | 2026 | US | STK | Fjord Blue | CHARLOTTE NC | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7B6HDE6TG021688 | NORV | N610 | Brisk | 2026 | US | STK | Granite | COLUMBUS OH | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG9TG021690 | NORV | N560 | Skarv | 2026 | US | STK | Signal Red | FREDERICK MD | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG2TG021692 | NORV | N560 | Skarv | 2026 | US | STK | Ink Black | CHARLOTTE NC | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7B6HDEXTG021693 | NORV | N610 | Brisk | 2026 | US | STK | Moss | KING OF PRUSSIA PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE8TG021702 | NORV | N425 | Fjell Electric | 2026 | US | STK | Moss | WILMINGTON DE | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG5TG021707 | NORV | N420 | Fjell | 2026 | US | STK | Moss | FREDERICK MD | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE0TG021708 | NORV | N315 | Tindra Estate | 2026 | US | STK | Ink Black | RICHMOND VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG9TG021709 | NORV | N420 | Fjell | 2026 | US | STK | Signal Red | ROANOKE VA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG7TG021711 | NORV | N420 | Fjell | 2026 | US | STK | Fjord Blue | TOWSON MD | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE0TG021720 | NORV | N310 | Tindra | 2026 | US | STK | Signal Red | CHERRY HILL NJ | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE1TG021721 | NORV | N425 | Fjell Electric | 2026 | US | STK | Silver Frost | ROANOKE VA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SKE3TG021722 | NORV | N425 | Fjell Electric | 2026 | US | STK | Fjord Blue | TYSONS VA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG7TG021725 | NORV | N420 | Fjell | 2026 | US | STK | Fjord Blue | WILMINGTON DE | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7S5VCG4TG021726 | NORV | N560 | Skarv | 2026 | US | STK | Fjord Blue | NORFOLK VA | NM611N03 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE5TG021728 | NORV | N310 | Tindra | 2026 | US | STK | Fjord Blue | TYSONS VA | NM611N01 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7F4SBG6TG021733 | NORV | N420 | Fjell | 2026 | US | STK | Silver Frost | KING OF PRUSSIA PA | NM611N02 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3BAE2TG021735 | NORV | N310 | Tindra | 2026 | US | STK | Granite | TOWSON MD | NM611N04 |
| NM611 | Nordic Meridian | SEGOT | USBAL | 2026-03-17 | YX7T3WAE5TG021736 | NORV | N315 | Tindra Estate | 2026 | US | STK | Birch White | TOWSON MD | NM611N01 |

… (709 more rows in the original file)

## yard\_event.csv

[Open the file](inputs/yard_event.csv) · CSV table, 571 KB

| event\_id | vin | event\_cd | event\_ts | recorded\_ts | ref\_event\_id | new\_vin | voyage\_no | terminal\_cd | location\_cd | device\_id | user\_id | cust\_cd | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8814020 | YX7B6HDEXTG021693 | FPR | 2026-03-17 11:03:12 | 2026-03-17 11:03:31 |   |   | NM611 | HPT | C09-19 | HH-08 | op107 | NORV |   |
| 8814024 | YX7T3BAE5TG021681 | FPR | 2026-03-17 11:14:13 | 2026-03-17 11:15:01 |   |   | NM611 | HPT | F19-18 | HH-18 | op139 | NORV |   |
| 8814027 | YX7T3WAE0TG021739 | FPR | 2026-03-17 11:22:41 | 2026-03-17 11:23:30 |   |   | NM611 | HPT | H07-19 | HH-17 | op121 | NORV |   |
| 8814029 | YX7S5VCG9TG021690 | FPR | 2026-03-17 11:27:50 | 2026-03-17 11:29:12 |   |   | NM611 | HPT | K04-08 | HH-14 | op107 | NORV |   |
| 8814034 | YX7S5VCG9TG021642 | FPR | 2026-03-17 11:30:59 | 2026-03-17 11:32:27 |   |   | NM611 | HPT | D19-20 | HH-08 | op126 | NORV |   |
| 8814035 | YX7B6HDE7TG021618 | FPR | 2026-03-17 11:25:55 | 2026-03-17 11:39:29 |   |   | NM611 | HPT | J14-20 | HH-17 | op139 | NORV |   |
| 8814040 | YX7F4SBG3TG021737 | FPR | 2026-03-17 11:48:57 | 2026-03-17 11:49:20 |   |   | NM611 | HPT | B14-18 | HH-13 | op161 | NORV |   |
| 8814041 | YX7F4SKE8TG021778 | FPR | 2026-03-17 11:49:31 | 2026-03-17 11:50:10 |   |   | NM611 | HPT | E05-16 | HH-12 | op133 | NORV |   |
| 8814045 | YX7B6HDE6TG021688 | FPR | 2026-03-17 11:49:01 | 2026-03-17 11:50:31 |   |   | NM611 | HPT | G03-25 | HH-01 | op155 | NORV |   |
| 8814048 | YX7F4SBG1TG021767 | FPR | 2026-03-17 11:51:56 | 2026-03-17 11:53:17 |   |   | NM611 | HPT | E19-16 | HH-03 | op155 | NORV |   |
| 8814052 | YX7T3WAE2TG021564 | FPR | 2026-03-17 11:53:05 | 2026-03-17 11:54:23 |   |   | NM611 | HPT | E17-14 | HH-10 | op118 | NORV |   |
| 8814053 | YX7S5VCGXTG021598 | FPR | 2026-03-17 11:54:43 | 2026-03-17 11:55:42 |   |   | NM611 | HPT | J06-28 | HH-14 | op133 | NORV |   |
| 8814057 | YX7S5VCGXTG021598 | FPR | 2026-03-17 11:57:20 | 2026-03-17 11:58:35 |   |   | NM611 | HPT | J06-28 | HH-15 | op112 | NORV |   |
| 8814061 | YX7T3WAE5TG021736 | FPR | 2026-03-17 11:58:50 | 2026-03-17 11:59:55 |   |   | NM611 | HPT | F08-05 | HH-03 | op133 | NORV |   |
| 8814062 | YX7F4SKE0TG021662 | FPR | 2026-03-17 11:31:16 | 2026-03-17 12:05:24 |   |   | NM611 | HPT | D12-26 | HH-15 | op107 | NORV |   |
| 8814067 | SKRH3SBG1TG005401 | FPR | 2026-03-17 12:06:22 | 2026-03-17 12:07:13 |   |   | NM611 | HPT | D21-23 | HH-16 | op107 | KSTL |   |
| 8814069 | YX7S5VCG2TG021627 | FPR | 2026-03-17 12:15:24 | 2026-03-17 12:15:40 |   |   | NM611 | HPT | B05-20 | HH-02 | op104 | NORV |   |
| 8814073 | YX7T3BAE2TG021735 | FPR | 2026-03-17 12:14:48 | 2026-03-17 12:15:44 |   |   | NM611 | HPT | H03-01 | HH-04 | op104 | NORV |   |
| 8814075 | SKRH3SBG4TG005392 | FPR | 2026-03-17 12:19:24 | 2026-03-17 12:20:49 |   |   | NM611 | HPT | K22-13 | HH-07 | op139 | KSTL |   |
| 8814077 | YX7S5VCG8TG021597 | FPR | 2026-03-17 11:47:41 | 2026-03-17 12:30:07 |   |   | NM611 | HPT | G02-10 | HH-16 | op152 | NORV |   |
| 8814081 | YX7S5VCG0TG021576 | FPR | 2026-03-17 12:34:01 | 2026-03-17 12:34:05 |   |   | NM611 | HPT | A15-26 | HH-15 | op112 | NORV |   |
| 8814085 | YX7T3WAE2TG021628 | FPR | 2026-03-17 12:36:27 | 2026-03-17 12:36:38 |   |   | NM611 | HPT | G07-23 | HH-10 | op133 | NORV |   |
| 8814087 | YX7S5VCG7TG021591 | FPR | 2026-03-17 12:50:47 | 2026-03-17 12:52:09 |   |   | NM611 | HPT | C08-01 | HH-02 | op104 | NORV |   |
| 8814091 | SKRM2RAEXTG005391 | FPR | 2026-03-17 13:05:29 | 2026-03-17 13:05:33 |   |   | NM611 | HPT | C01-22 | HH-11 | op107 | KSTL |   |
| 8814092 | SKRH3SBG0TG005440 | FPR | 2026-03-17 13:06:41 | 2026-03-17 13:07:13 |   |   | NM611 | HPT | A01-02 | HH-04 | op104 | KSTL |   |
| 8814097 | SKRH3SBG8TG005458 | FPR | 2026-03-17 13:06:17 | 2026-03-17 13:07:35 |   |   | NM611 | HPT | K08-04 | HH-05 | op126 | KSTL |   |
| 8814100 | SKRH3SBG4TG005389 | FPR | 2026-03-17 13:07:42 | 2026-03-17 13:08:13 |   |   | NM611 | HPT | F10-25 | HH-11 | op121 | KSTL |   |
| 8814101 | SKRH3SBG0TG005390 | FPR | 2026-03-17 13:10:26 | 2026-03-17 13:11:22 |   |   | NM611 | HPT | A14-12 | HH-15 | op126 | KSTL |   |
| 8814105 | SKRM2RAE9TG005446 | FPR | 2026-03-17 13:16:14 | 2026-03-17 13:16:57 |   |   | NM611 | HPT | E21-28 | HH-13 | op107 | KSTL |   |
| 8814108 | YX7T3BAE9TG021747 | FPR | 2026-03-17 13:23:42 | 2026-03-17 13:25:07 |   |   | NM611 | HPT | J23-07 | HH-03 | op139 | NORV |   |
| 8814112 | YX7T3BAE5TG021552 | FPR | 2026-03-17 13:35:21 | 2026-03-17 13:36:24 |   |   | NM611 | HPT | C10-22 | HH-13 | op112 | NORV |   |
| 8814114 | YX7F4SBG4TG021780 | FPR | 2026-03-17 13:37:11 | 2026-03-17 13:37:43 |   |   | NM611 | HPT | D17-27 | HH-18 | op152 | NORV |   |
| 8814117 | YX7T3BAE1TG021550 | FPR | 2026-03-17 13:42:17 | 2026-03-17 13:43:06 |   |   | NM611 | HPT | D15-17 | HH-06 | op133 | NORV |   |
| 8814120 | YX7F4SBG3TG021592 | FPR | 2026-03-17 13:25:47 | 2026-03-17 13:46:04 |   |   | NM611 | HPT | K09-13 | HH-06 | op118 | NORV |   |
| 8814124 | SKRH3SBG1TG005429 | FPR | 2026-03-17 12:43:22 | 2026-03-17 14:03:22 |   |   | NM611 | HPT | D09-20 | HH-12 | op118 | KSTL |   |
| 8814126 | YX7F4SBG4TG021617 | FPR | 2026-03-17 14:09:02 | 2026-03-17 14:10:22 |   |   | NM611 | HPT | E07-21 | HH-17 | op121 | NORV |   |
| 8814129 | YX7T3WAE3TG021671 | FPR | 2026-03-17 14:15:42 | 2026-03-17 14:17:12 |   |   | NM611 | HPT | G14-08 | HH-12 | op140 | NORV |   |
| 8814131 | YX7S5VCGXTG021746 | FPR | 2026-03-17 14:22:15 | 2026-03-17 14:22:52 |   |   | NM611 | HPT | F05-14 | HH-06 | op118 | NORV |   |
| 8814136 | YX7T3BAE0TG021572 | FPR | 2026-03-17 14:23:44 | 2026-03-17 14:24:57 |   |   | NM611 | HPT | B20-22 | HH-14 | op140 | NORV |   |
| 8814139 | SKRM2RAEXTG005410 | FPR | 2026-03-17 12:32:46 | 2026-03-17 14:27:12 |   |   | NM611 | HPT | H16-07 | HH-04 | op155 | KSTL |   |
| 8814140 | YX7S5VCG2TG021692 | FPR | 2026-03-17 14:28:29 | 2026-03-17 14:29:37 |   |   | NM611 | HPT | J10-13 | HH-13 | op121 | NORV |   |
| 8814145 | YX7F4SBG1TG021557 | FPR | 2026-03-17 14:33:32 | 2026-03-17 14:33:40 |   |   | NM611 | HPT | D05-22 | HH-03 | op152 | NORV |   |
| 8814148 | YX7T3BAE5TG021728 | FPR | 2026-03-17 14:18:52 | 2026-03-17 14:40:21 |   |   | NM611 | HPT | E06-16 | HH-09 | op139 | NORV |   |
| 8814150 | YX7F4SBG3TG021575 | FPR | 2026-03-17 14:48:19 | 2026-03-17 14:49:49 |   |   | NM611 | HPT | K01-26 | HH-06 | op155 | NORV |   |
| 8814152 | YX7F4SKE9TG021563 | FPR | 2026-03-17 15:01:21 | 2026-03-17 15:02:36 |   |   | NM611 | HPT | G19-22 | HH-15 | op126 | NORV |   |
| 8814155 | YX7F4SKE8TG021702 | FPR | 2026-03-17 15:08:15 | 2026-03-17 15:08:46 |   |   | NM611 | HPT | K15-15 | HH-16 | op118 | NORV |   |
| 8814160 | YX7F4SBG3TG021639 | FPR | 2026-03-17 15:09:32 | 2026-03-17 15:10:49 |   |   | NM611 | HPT | C17-22 | HH-18 | op107 | NORV |   |
| 8814161 | SKRH3SBG2TG005438 | FPR | 2026-03-17 15:13:02 | 2026-03-17 15:13:25 |   |   | NM611 | HPT | F20-04 | HH-13 | op126 | KSTL |   |
| 8814164 | SKRH3SBG9TG005419 | FPR | 2026-03-17 15:14:03 | 2026-03-17 15:15:19 |   |   | NM611 | HPT | A10-27 | HH-08 | op161 | KSTL |   |
| 8814167 | YX7T3WAE9TG021769 | FPR | 2026-03-17 15:15:37 | 2026-03-17 15:16:04 |   |   | NM611 | HPT | A21-26 | HH-07 | op140 | NORV |   |
| 8814170 | YX7F4SKE1TG021721 | FPR | 2026-03-17 15:16:25 | 2026-03-17 15:17:55 |   |   | NM611 | HPT | B05-13 | HH-11 | op104 | NORV |   |
| 8814174 | YX7T3WAEXTG021683 | FPR | 2026-03-17 15:19:02 | 2026-03-17 15:19:35 |   |   | NM611 | HPT | F13-01 | HH-16 | op118 | NORV |   |
| 8814176 | YX7T3WAE3TG021783 | FPR | 2026-03-17 15:19:16 | 2026-03-17 15:19:37 |   |   | NM611 | HPT | E11-20 | HH-04 | op107 | NORV |   |
| 8814181 | YX7B6HDE9TG021779 | FPR | 2026-03-17 15:22:18 | 2026-03-17 15:23:28 |   |   | NM611 | HPT | J18-27 | HH-10 | op161 | NORV |   |
| 8814182 | YX7F4SBG4TG021682 | FPR | 2026-03-17 15:24:32 | 2026-03-17 15:25:33 |   |   | NM611 | HPT | H17-06 | HH-03 | op126 | NORV |   |
| 8814185 | YX7T3BAE3TG021582 | FPR | 2026-03-17 15:25:05 | 2026-03-17 15:25:58 |   |   | NM611 | HPT | F24-26 | HH-14 | op161 | NORV |   |
| 8814190 | YX7F4SKE3TG021722 | FPR | 2026-03-17 15:34:36 | 2026-03-17 15:35:24 |   |   | NM611 | HPT | B01-04 | HH-04 | op155 | NORV |   |
| 8814191 | YX7B6HDE2TG021638 | FPR | 2026-03-17 15:45:11 | 2026-03-17 15:45:32 |   |   | NM611 | HPT | K05-16 | HH-08 | op126 | NORV |   |
| 8814194 | YX7T3BAE4TG021672 | FPR | 2026-03-17 15:59:34 | 2026-03-17 16:00:45 |   |   | NM611 | HPT | G11-09 | HH-01 | op104 | NORV |   |

… (5,338 more rows in the original file)

## yard\_schema.sql

[Open the file](inputs/yard_schema.sql) · SQL code, 6 KB

```
-- HPVS yard system (YMS) and billing: tables behind the July extract
-- PostgreSQL 15, database yms_prod, schema yard. Structure only, exported 2026-07-14.
-- Database, application servers and service accounts all run with TimeZone = 'UTC'.
-- Every *_ts column is "timestamp without time zone".

CREATE TABLE yard.event_code (event_cd varchar(4) PRIMARY KEY, event_name text NOT NULL);
INSERT INTO yard.event_code VALUES
 ('FPR','First place of rest after vessel discharge'),
 ('ING','In-gate by road or rail'),
 ('MOV','Move to another bay'),
 ('PDI','Pre-delivery inspection'),
 ('ACC','Accessory fitted'),
 ('WSH','Wash before loading'),
 ('OUT','Out-gate'),
 ('VOID','Cancels the event named in ref_event_id'),
 ('VINC','Corrects the VIN on the event named in ref_event_id; right VIN is in new_vin');

CREATE TABLE yard.yard_event (
  event_id      bigint PRIMARY KEY,
  vin           char(17) NOT NULL,          -- as scanned or keyed
  event_cd      varchar(4) NOT NULL REFERENCES yard.event_code,
  event_ts      timestamp NOT NULL,         -- when it happened
  recorded_ts   timestamp NOT NULL,         -- when the row reached the database
  ref_event_id  bigint REFERENCES yard.yard_event,
  new_vin       char(17),
  voyage_no     varchar(8),
  terminal_cd   varchar(4) NOT NULL,
  location_cd   varchar(8),
  device_id     varchar(8),
  user_id       varchar(16),
  cust_cd       varchar(4),                 -- looked up on voyage_manifest when the row is written
  remarks       text
);
COMMENT ON TABLE yard.yard_event IS
 'Insert only. Mistakes are corrected by a later VOID or VINC row, never by update.
  A VOID row can itself be voided, which restores the event it cancelled.
  Handhelds out of coverage send their scans when they reconnect.
  A repeat FPR scan while the unit is already on the terminal is ignored.';

CREATE TABLE yard.hold_code (hold_cd varchar(2) PRIMARY KEY, hold_name text NOT NULL, default_party varchar(1) NOT NULL);
INSERT INTO yard.hold_code VALUES
 ('QH','OEM quality hold','C'),
 ('CS','Campaign stop-sale','C'),
 ('PD','Pending dealer allocation','C'),
 ('DT','Damage, responsibility to be decided','C'),
 ('DP','Damage, terminal','P'),
 ('DV','Damage, vessel','K'),
 ('KY','Keys missing','P'),
 ('AW','Accessory parts wait','P'),
 ('CU','Customs exam','G');
-- party: C customer, P processor, K ocean carrier, G government

CREATE TABLE yard.hold (
  hold_id          integer PRIMARY KEY,
  vin              char(17) NOT NULL,
  hold_cd          varchar(2) NOT NULL REFERENCES yard.hold_code,
  resp_party       varchar(1) NOT NULL,     -- starts at hold_code.default_party, then as determined
  placed_ts        timestamp NOT NULL,
  released_ts      timestamp,
  created_ts       timestamp NOT NULL,
  created_by       varchar(16) NOT NULL,
  last_updated_ts  timestamp NOT NULL,
  last_updated_by  varchar(16) NOT NULL,
  remarks          text
);
COMMENT ON TABLE yard.hold IS 'One row per hold, updated in place. A unit may have several holds open at once, including two of the same code.';

CREATE TABLE yard.hold_audit (
  audit_id     integer PRIMARY KEY,
  hold_id      integer NOT NULL,            -- no foreign key: deleted holds stay here
  op           char(1) NOT NULL,            -- U update, D delete
  column_name  varchar(32) NOT NULL,        -- '*' for a delete; old_value is then the whole row as JSON
  old_value    text,
  new_value    text,
  changed_ts   timestamp NOT NULL,
  changed_by   varchar(16) NOT NULL
);
CREATE TRIGGER trg_hold_audit AFTER UPDATE OR DELETE ON yard.hold
  FOR EACH ROW EXECUTE FUNCTION yard.f_hold_audit();   -- CHG-4471, enabled 2026-05-18 13:00
  -- logs changes to resp_party, placed_ts, released_ts

CREATE TABLE yard.voyage_manifest (
  voyage_no varchar(8) NOT NULL, vessel_name text NOT NULL, pol_cd char(5) NOT NULL, pod_cd char(5) NOT NULL,
  arrival_dt date NOT NULL,
  vin char(17) PRIMARY KEY,                 -- from the shipper's file, not keyed at the terminal
  cust_cd varchar(4) NOT NULL, model_cd varchar(4) NOT NULL, model_name text NOT NULL, model_yr smallint NOT NULL,
  spec_cd char(2) NOT NULL,                 -- market the vehicle was built for
  order_type varchar(3) NOT NULL,           -- STK dealer stock, MIL military and diplomatic sales
  color text, dest_dealer text, bl_no varchar(12)
);

-- Billing tables (storage_tariff.xlsx has one sheet for each)
CREATE TABLE billing.storage_rate (
  rate_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, size_class varchar(2) NOT NULL,
  from_day smallint NOT NULL, to_day smallint,            -- chargeable day numbers; blank to_day = no upper limit
  rate_usd numeric(7,2) NOT NULL, cost_floor_usd numeric(7,2),
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
CREATE TABLE billing.free_time (
  free_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, size_class varchar(2) NOT NULL, free_days smallint NOT NULL,
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
CREATE TABLE billing.model_class (
  map_id integer PRIMARY KEY, cust_cd varchar(4) NOT NULL, model_cd varchar(4) NOT NULL, model_name text NOT NULL, size_class varchar(2) NOT NULL,
  eff_from_dt date NOT NULL, entered_ts timestamp NOT NULL, entered_by varchar(16) NOT NULL, source_ref text NOT NULL
);
COMMENT ON TABLE billing.storage_rate IS
 'Rows are added, never changed. A set of rows applies from eff_from_dt until a later set for the same customer takes over. Same for free_time and model_class.';

-- Storage invoice lines are written by job BILL_STG01 (account svc_billing) from yard_event, hold and the tables above,
-- one line per unit receipt with a charge in the month. The job runs at the cut-off and keeps no working tables.
```
