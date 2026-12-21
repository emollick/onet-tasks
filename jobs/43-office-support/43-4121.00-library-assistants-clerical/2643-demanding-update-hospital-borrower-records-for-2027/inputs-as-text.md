# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFF-2\_load\_profile.txt

[Open the file](inputs/AFF-2_load_profile.txt) · text, 3 KB

```
SEAWAY UNIVERSITY LIBRARIES - LIBRARY SYSTEMS
PATRON LOAD PROFILE AFF-2   (affiliate rosters)        rev. 02/11/2026

1. THE FILE
   CSV, UTF-8, comma separated, one header row, then one row per record.
   Text containing a comma goes in double quotes. Dates are YYYYMMDD.
   All 21 columns, with these names, in this order:

    1  UNIQUE_ID     THR + 6 digits. See manual 4.9.          required
    2  BARCODE       card number, 14 digits, no spaces         required
    3  STATUS        A active, C closed                        required
    4  PTYPE         61 62 63 64                               required
    5  LAST                                                    required
    6  FIRST                                                   required
    7  MIDDLE
    8  SUFFIX
    9  PREF_FIRST
   10  DOB           YYYYMMDD                                  required
   11  ADDR1                                                   required
   12  ADDR2
   13  CITY                                                    required
   14  STATE         2 letters                                 required
   15  ZIP           5 digits, or 5+4 with hyphen              required
   16  ADDR_DATE     YYYYMMDD                                  required
   17  ADDR_SOURCE   P or H                                    required
   18  PHONE         315-555-0100
   19  EMAIL
   20  EXPIRY        YYYYMMDD                                  required
   21  NOTE          200 characters at most

2. HOW A ROW FINDS ITS RECORD
   Rows are run from the top down. Each row is matched against the patron
   file as it stands when that row is reached, earlier rows included.
     a. Look for a record with the row's UNIQUE_ID. If there is one, that
        is the record.
     b. If not, look for a record with the row's BARCODE. If there is one,
        that is the record.
     c. If not, create a new record.
   Names and dates of birth are not compared.

3. WHAT IS WRITTEN
   All 21 fields on the row are written to the record. An empty field is
   written as empty. Two rows for the same record are run one after the
   other.
   Not touched: RECORD_NO, CREATED, LAST_ACTIVITY, loans, holds, bills.

4. WHAT IS REJECTED
   A row with a required field empty or a date in the wrong form.
   A row that would put a BARCODE or UNIQUE_ID on one record while it is
   still on another.
   BARCODE is checked for length and for digits only. Rejected rows go to
   the error list and the rest of the file carries on.

5. WHAT THE LOAD CANNOT DO
   Delete, merge, or move loans, holds or bills from record to record.
   Change records of PTYPE 10 to 40 by UNIQUE_ID, since it carries
   sponsor numbers only. (It can reach them by BARCODE.)
   These, and any single change to one record, are made by hand in the
   staff client, before the load or after it.

6. BACKING OUT
   There is no undo. The nightly backup runs at 1:00 am.

7. EXAMPLE
UNIQUE_ID,BARCODE,STATUS,PTYPE,LAST,FIRST,MIDDLE,SUFFIX,PREF_FIRST,DOB,ADDR1,ADDR2,CITY,STATE,ZIP,ADDR_DATE,ADDR_SOURCE,PHONE,EMAIL,EXPIRY,NOTE
THR000000,21187000000018,A,63,Sample,Patron,Q,,,19800131,100 Example St,Apt 1,Watertown,NY,13601,20260817,P,315-555-0100,sample@example.org,20261231,
```

## Access\_Services\_Manual\_ch4\_patron\_records.docx

[Open the file](inputs/Access_Services_Manual_ch4_patron_records.docx) · Word document, 38 KB

#### Chapter 4: Patron records

Seaway University Libraries, all campuses. Revised September 2025. Questions to your Access Services Supervisor (Watertown: Tammy Day, tday@seawayu.edu).

##### 4.1 One person, one record

Search before you create. Search on name, former name and date of birth, across every patron type, including closed records and Community cards. If the person already has a record, use it.

Someone with a Seaway card of their own (student, faculty or staff) who also turns up on a sponsor's roster keeps the Seaway record as it is, as long as that record runs past the date the sponsor's new term begins. No affiliate record is opened or renewed for them. If the Seaway record has run out, or runs out before the new term begins, change that record over: sponsor's number in place of the SU number, affiliate patron type, sponsor's expiry. A Community card is changed over in the same way.

##### 4.2 Registration

A new record needs a registration form the person has signed. The form stays good for the life of the record, including when a closed record is opened again or a record changes type.

##### 4.3 Names

- Enter the name the way the person writes it, with capitals, spaces, accents and punctuation as they use them. Do not retype a name from a sponsor's roster over one we took from the person.

- A change of surname may be made from the sponsor's roster or on proof shown at the desk. Put "Formerly" and the old surname in NOTE.

- PREF_FIRST is the name used on notices. Leave it blank if it is the same as FIRST.

##### 4.4 Addresses, phone and e-mail

- Keep one mailing address. When two sources differ, use the more recent one. ADDR_DATE is the date the person gave the address, to us or to the sponsor. ADDR_SOURCE is P for the patron and H for a sponsor's roster.

- Use upper and lower case and postal abbreviations (St, Ave, Apt). Apartment goes in ADDR2.

- Phone and e-mail belong to the patron. A roster may fill a blank, or replace a mailbox that no longer exists. It does not replace one the patron gave us.

##### 4.5 Who can ask for a change

The patron can, in person or from an e-mail address or phone number already on the record, or with ID. A patron may ask for an account to be closed at any time, provided nothing is checked out or owed.

##### 4.6 Patron types

| PTYPE | Who                                            |
|-------|------------------------------------------------|
| 10    | Seaway undergraduate                           |
| 20    | Seaway graduate student                        |
| 30    | Seaway faculty, including adjunct and clinical |
| 40    | Seaway staff                                   |
| 61    | Affiliate group A                              |
| 62    | Affiliate group B                              |
| 63    | Affiliate group C                              |
| 64    | Affiliate group D                              |
| 70    | Community card                                 |

##### 4.7 Expiry

Set affiliate records to the latest date the sponsor's agreement allows for that person.

##### 4.8 Leavers

When someone leaves the sponsor, set STATUS to C and EXPIRY to the last day worked. We do not delete patron records. Loans, holds and bills stay on a closed record until they are cleared. An affiliate record whose holder is not on the sponsor's roster, and not on its list of leavers either, is left to run out on its own date. Ask the sponsor about it.

##### 4.9 Sponsor numbers

UNIQUE_ID for Tug Hill Regional is THR and the employee number filled out to six digits (THR000412). No two records may have the same UNIQUE_ID. If a number has to come off a record, put Z in front of it (ZTHR000412).

##### 4.10 Two records for one person

Keep the record that goes with the card the person is using now. The other is closed and then merged into it by hand by the supervisor. The load cannot do it. For each pair, list the RECORD_NO to keep, the RECORD_NO to retire, and what has to move across (loans, holds, bills, notes).

##### 4.11 Notes

NOTE is for what the next person at the desk needs to know. Keep what is there unless it is out of date. Add to it after a semicolon.

##### 4.12 When this chapter doesn't cover it

Use your judgment, write down what you did, and tell your supervisor.

## THRMC\_affiliate\_agreement\_with\_amendments.pdf

[Open the file](inputs/THRMC_affiliate_agreement_with_amendments.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
SUL-AFF-2023-11 with Amendments 1 and 2
Page 1
AFFILIATE BORROWER AGREEMENT
Seaway University Libraries and Tug Hill Regional Medical Center
Agreement no. SUL-AFF-2023-11
This Agreement is between Seaway University, on behalf of its Libraries (the "University"), and Tug
Hill Regional Medical Center, Watertown, New York (the "Hospital").
1. Purpose
The Hospital takes Seaway students for clinical training. In return the Watertown Campus Library
lends to the Hospital's house staff, visiting students and regular staff on the terms below.
2. Term
This Agreement begins July 1, 2023 and ends June 30, 2026 unless extended in writing.
3. Who is eligible
3.1 An Eligible Person is someone who, on the day borrowing is to begin, is (a) a resident or fellow on
the Hospital's house staff, or a student of any institution on a clinical placement at the Hospital that is
still running; or (b) employed by the Hospital in one or more regular positions scheduled for 20 hours a
week or more in all.
3.2 Per diem staff, agency and traveling staff, contractors and volunteers are not Eligible Persons. A
leave of absence does not end eligibility.
3.3 The Hospital will send a roster before each January 1 and August 15. The University opens or
renews a record only for a person on the current roster, and opens a new record only on a signed
registration.
4. Number of borrowers
4.1 No more than 250 affiliate records may be active at one time.
4.2 Affiliate records are grouped as follows. A person who fits more than one group goes in the first
that applies.
Group A. House staff, and students on placement.
Group B. Regular staff signed up as preceptors for Seaway students.
Group C. Other regular staff in the clinical titles in Schedule A.
Group D. All other regular staff.
4.3 A closed or expired record is not active. A person who borrows on Seaway status of his or her own
is not an affiliate borrower and is not counted.
5. Expiry
No affiliate record may carry an expiry date later than the earlier of (a) the end date the Hospital gives
for the person's appointment, placement or fixed term, if any, and (b) the last day of the term of this
Agreement as then in effect.
6. Unreturned materials
Borrowers are responsible for what they borrow. Where a separated borrower has not returned materials
90 days after the last day worked, the University may invoice the Hospital for the replacement cost. The

--- page 2 of 3 ---
SUL-AFF-2023-11 with Amendments 1 and 2
Page 2
invoice will state the number of items and the total.
7. Information from the Hospital
The Hospital will send its roster as a spreadsheet giving name, date of birth, employee number,
position, hours, dates and contact details. The University will use it only to keep borrower records.
8. Contacts
For the University: Access Services Supervisor, Watertown Campus Library. For the Hospital:
Manager, Clinical Education.
For the University
For the Hospital
(signed) R. Halvorsen, Dean of Libraries, 6/12/2023
(signed) M. Quinlan, VP Medical Affairs, 6/15/2023
Schedule A. Clinical titles (Group C)
Registered Nurse; Licensed Practical Nurse; Nurse Practitioner; Physician Assistant; Staff Physician;
Pharmacist; Respiratory Therapist; Physical Therapist; Occupational Therapist; Speech-Language
Pathologist; Radiologic Technologist; Medical Laboratory Scientist; Registered Dietitian; Clinical
Social Worker.

--- page 3 of 3 ---
SUL-AFF-2023-11 with Amendments 1 and 2
Page 3
AMENDMENT NO. 1
Agreement no. SUL-AFF-2023-11
Section 2 is amended so that the term of the Agreement runs through June 30, 2027. The parties may
extend it further by a letter signed by both before May 1, 2027. All other terms stay as they are.
For the University
For the Hospital
(signed) R. Halvorsen, 4/22/2026
(signed) M. Quinlan, 4/27/2026
AMENDMENT NO. 2
Agreement no. SUL-AFF-2023-11
1. Effective January 1, 2027, the number in Section 4.1 is changed from 250 to 220.
2. The following is added after Section 4.3:
4.4 If, when the roster load for January 1, 2027 is run, there are more Eligible Persons with
complete registrations than places, places are filled by group in the order A, B, C, D. Within a
group, persons who already hold an active affiliate record come before new applicants, and new
applicants are then taken in order of Hire Date on the Hospital's roster, earliest first.
4.5 A person whose registration is not complete does not hold a place until it is. If no place is open
by then, the person joins the waiting list.
4.6 The University keeps a waiting list in the same order and fills places from it as they come
open.
All other terms stay as they are.
For the University
For the Hospital
(signed) R. Halvorsen, 10/19/2026
(signed) M. Quinlan, 10/23/2026
```

## THRMC\_library\_roster\_2026-12-07.xlsx

[Open the file](inputs/THRMC_library_roster_2026-12-07.xlsx) · Excel workbook, 43 KB

**Sheet: Active**

| Emp No | Last Name | First Name | MI | DOB | Job Title | Dept | Site | Class | Hrs/Wk | On Leave | Precepting | Hire Date | End Date | Home Address | City |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2381 | ACKERMAN | VICKI | E | 1968-04-01 | Registered Nurse | Periop | Main | RFT | 36 |   |   | 2016-10-26 |   | 583 BUGBEE DR | WATERTOWN |
| 8431 | ADAMS | HEIDI | A | 1990-01-28 | Registered Nurse | Behavioral Health | Main | RFT | 40 |   |   | 2026-09-12 |   | 1236 ALEXANDRIA ST | CARTHAGE |
| 3318 | ALDRICH | CURTIS | W | 1997-11-28 | Registered Nurse | Dialysis | Main | PD | 16 |   |   | 2017-08-19 |   | 1264 MILL ST | WATERTOWN |
| 3150 | ALLEN | PAUL | G | 1991-08-07 | Infection Prevention Coordinator | Quality | Main | RPT | 24 |   |   | 2010-09-05 |   | 1843 COLORADO AVE N APT 12 | WATERTOWN |
| 2136 | ALLEN | TIFFANY | L | 1994-01-12 | Resident Physician PGY-1 | Diagnostic Imaging | Main | HS | 40 |   |   | 2026-07-01 | 2029-06-30 | 734 JAMES ST APT 1 | CLAYTON |
| 4634 | BARNES | BRETT | D | 1999-12-06 | Registered Dietitian | Nutrition Services | Lowville Clinic | RFT | 36 |   |   | 2018-06-24 |   | 420 CENTRAL ST | WATERTOWN |
| 3254 | BARTLETT | JOSEPH | C | 1997-03-11 | Physical Therapist | Rehab Services | Main | RFT | 36 |   |   | 2020-11-06 |   | 975 HUNTINGTON ST APT 2B | WATERTOWN |
| 3399 | BENNETT | MARY | P | 1973-02-02 | Respiratory Therapist | Respiratory Care | Carthage | RFT | 36 |   |   | 2006-05-09 |   | 180 E MAIN ST | GOUVERNEUR |
| 2203 | BICKFORD | BRENDA | N | 1975-06-20 | Radiologic Technologist | Diagnostic Imaging | Main | RFT | 40 |   | Y | 2007-06-01 |   | 14331 CO RTE 69 | WATERTOWN |
| 5795 | BIONDOLILLO | CRAIG | L | 1989-04-13 | Registered Nurse | Maternity | Main | RFT | 36 |   |   | 2011-03-14 |   | 465 MILL ST | WATERTOWN |
| 4778 | BOURGEOIS | LINDSAY | S | 1977-07-30 | Radiologic Technologist | Diagnostic Imaging | Main | RPT | 20 |   |   | 2005-10-01 |   | 527 COFFEEN ST | WATERTOWN |
| 2762 | BOYER | JACQUELINE | L | 1965-07-28 | Registered Nurse | Oncology | Lowville Clinic | RFT | 40 |   |   | 2011-10-05 |   | 1639 ALDRICH ST | PHILADELPHIA |
| 8476 | BRIGGS | TARA | N | 1993-12-12 | Speech-Language Pathologist | Rehab Services | Main | RFT | 36 |   |   | 2026-09-08 |   | 1330 WILLIAM ST | WATERTOWN |
| 8475 | BROUTY | RACHEL | E | 1978-12-05 | Chaplain | Spiritual Care | Main | RFT | 40 |   |   | 2020-02-03 |   | 213 N CLINTON ST APT 4 | CARTHAGE |
| 3051 | BURDICK | TINA | G | 1989-02-21 | Licensed Practical Nurse | Med/Surg 4 | Main | RFT | 36 |   |   | 2022-09-08 |   | 1286 MAIN ST | COPENHAGEN |
| 6355 | BURNHAM | CASSANDRA | T | 1962-09-12 | Registered Nurse | Maternity | Main | RFT | 40 |   |   | 2014-08-31 |   | 1405 BRADLEY ST APT 3 | WATERTOWN |
| 8006 | BUTTS | KIMBERLY | R | 1983-01-11 | Registered Nurse | Dialysis | Carthage | RFT | 36 |   |   | 2006-12-20 |   | 940 CLINTON ST | WATERTOWN |
| 5058 | CADWELL | TREVOR | R | 1979-01-25 | Physician Assistant | Surgery | Main | RFT | 40 |   |   | 2022-03-03 |   | 366 MASSEY ST N | WATERTOWN |
| 3972 | CAMPANY | AUDREY | S | 1980-02-26 | Registered Nurse | Maternity | Main | RFT | 37.5 |   |   | 2008-09-17 |   | 888 STONE ST | WATERTOWN |
| 2644 | CAMPBELL | BRENDA | C | 1993-04-20 | Resident Physician PGY-2 | Quality | Main | HS | 36 |   |   | 2025-07-01 | 2027-06-30 | 326 COOPER ST | WATERTOWN |
| 1386 | CARROLL | BRETT | W | 1963-07-24 | Registered Nurse | Med/Surg 4 | Main | RFT | 36 |   |   | 2019-02-23 |   | 601 COFFEEN ST | WATERTOWN |
| 8219 | CASKINETTE | LARRY | P | 1997-10-08 | Medical Assistant | Primary Care Clinic | Main | RFT | 36 |   |   | 2026-11-06 |   | 1495 MILL ST | WATERTOWN |
| 6370 | CASKINETTE | RONALD | R | 1981-12-05 | Physical Therapist | Rehab Services | Main | RFT | 36 |   |   | 2021-07-04 |   | 1653 IROQUOIS AVE E APT B | WATERTOWN |
| 2018 | CHRISTIE | RENEE | D | 1998-02-16 | Registered Nurse | Periop | Main | RFT | 36 |   |   | 2017-10-02 |   | 205 MORGAN ST | THERESA |
| 853 | CLARK | GAIL | B | 1964-09-15 | Registered Nurse | ICU | Lowville Clinic | RFT | 40 |   |   | 2007-04-25 |   | 32838 NYS RTE 180 | WATERTOWN |
| 8020 | CLEMENT | TODD | B | 1981-08-21 | Registered Nurse | Periop | Carthage | RPT | 24 |   | Y | 2013-07-08 |   | 125 ACADEMY ST APT 1 | WATERTOWN |
| 3092 | COBB | CALEB | M | 1988-05-01 | Nurse Practitioner | Primary Care Clinic | Carthage | RFT | 36 |   |   | 2020-04-07 |   | 1106 PEARL ST | WATERTOWN |
| 8159 | COLE | HEATHER | H | 1964-03-27 | Health Information Technician | Health Information | Carthage | RFT | 36 |   |   | 2012-07-02 |   | 1429 TRINITY AVE APT 1 | LOWVILLE |
| 3904 | COLELLO | DIANE | S | 1996-11-04 | Resident Physician PGY-2 | Rehab Services | Main | HS | 36 |   |   | 2025-07-01 | 2027-06-30 | 1176 WASHINGTON ST APT A | WATERTOWN |
| 713 | COLLINS | TINA | J | 1967-10-18 | Pharmacist | Pharmacy | Main | RPT | 30 |   |   | 2016-01-21 |   | 737 CENTRAL ST APT 4 | WATERTOWN |
| 5639 | COMPO | LORI | P | 1980-07-13 | Registered Nurse | Maternity | Main | RPT | 24 |   |   | 2019-03-26 |   | 988 KEYES AVE APT 4 | WATERTOWN |
| 4654 | COMPO | SETH | W | 1979-12-15 | Registered Nurse | Maternity | Main | RFT | 36 |   |   | 2026-09-28 |   | 1021 CATARACT ST | COPENHAGEN |
| 8287 | CONKLIN | ERIN | D | 1984-03-18 | Licensed Practical Nurse | Med/Surg 3 | Main | RFT | 37.5 |   |   | 2026-08-23 |   | 813 BRADLEY ST APT 1 | WATERTOWN |
| 6702 | CONKLIN | ROBERT | H | 1987-10-01 | Health Unit Coordinator | Med/Surg 3 | Main | RFT | 36 |   |   | 2017-09-30 |   | 1851 CATARACT ST APT B | COPENHAGEN |
| 2894 | CONVERSE | JILL | G | 1980-11-13 | Licensed Practical Nurse | Med/Surg 3 | Main | RFT | 37.5 |   |   | 2015-02-25 |   | 127 TEN EYCK ST | WATERTOWN |
| 8493 | COOK | LUCAS | N | 1978-01-29 | Physical Therapist | Rehab Services | Main | RFT | 36 |   |   | 2026-11-02 |   | 119 POINT ST APT 1 | CAPE VINCENT |
| 441 | CORBIN | GARY | J | 1964-08-06 | Clinical Social Worker | Case Management | Main | RFT | 36 |   |   | 2015-05-05 |   | 485 SUPERIOR ST | WATERTOWN |
| 1249 | COTE | CHRISTINE | S | 1978-12-09 | Surgical Technologist | Surgery | Main | RFT | 36 |   |   | 2004-10-11 |   | 858 TEN EYCK ST | WATERTOWN |
| 8032 | COUNTRYMAN | JASON | N | 1986-08-26 | Physician Assistant | Emergency | Carthage | RFT | 40 |   |   | 2015-04-29 |   | 725 MAPLE ST | BLACK RIVER |
| 3717 | CROSBY | AMANDA | D | 1993-04-21 | Resident Physician PGY-3 | Med/Surg 3 | Lowville Clinic | HS | 36 |   |   | 2024-07-01 | 2027-06-30 | 1580 HIGH ST APT 1 | WATERTOWN |
| 6479 | CURTIS | AUDREY | C | 1998-11-23 | Resident Physician PGY-2 | Surgery | Main | HS | 36 |   |   | 2025-07-01 | 2028-06-30 | 465 CHESTNUT ST | WATERTOWN |
| 5093 | DAILEY | DONNA | W | 1992-08-27 | Registered Nurse | Emergency | Main | RFT | 36 |   |   | 2011-03-22 |   | 1501 SUPERIOR ST | WATERTOWN |
| 8018 | DANGELO | LAUREN | H | 1989-10-20 | Registered Nurse | Emergency | Carthage | RPT | 24 |   | Y | 2014-07-11 |   | 332 THOMPSON BLVD | WATERTOWN |
| 4651 | DANIELS | DANIELLE | K | 1986-09-09 | Nurse Practitioner | Ambulatory Care | Main | RFT | 36 |   | Y | 2015-12-11 |   | 955 SHERMAN ST | WATERTOWN |
| 6813 | DAWSON | JACQUELINE | J | 1999-06-28 | Licensed Practical Nurse | Med/Surg 4 | Lowville Clinic | RFT | 40 |   | Y | 2018-11-25 |   | 944 S MAIN ST | EVANS MILLS |
| 5525 | DEAN | HEATHER | W | 1967-08-23 | Registered Nurse | Maternity | Main | RFT | 36 |   |   | 2013-01-27 |   | 221 CATARACT ST APT 2B | COPENHAGEN |
| 1994 | DELACRUZ | WENDY | N | 1972-03-15 | Health Information Technician | Health Information | Main | RFT | 36 |   |   | 2020-03-05 |   | 396 S MAIN ST | EVANS MILLS |
| 5005 | DELUCA | CINDY | T | 1966-12-15 | Health Information Technician | Health Information | Main | RFT | 36 |   |   | 2019-11-15 |   | 268 FLOWER AVE E | WATERTOWN |
| 1131 | DUBOIS | DEREK | B | 1998-06-27 | Resident Physician PGY-3 | Primary Care Clinic | Main | HS | 37.5 |   |   | 2024-07-01 | 2027-06-30 | 408 ARSENAL ST APT 2 | WATERTOWN |
| 3079 | DUFFANY | GRACE | L | 1990-10-17 | Pharmacist | Pharmacy | Main | RFT | 40 |   |   | 2012-11-12 |   | 241 NOBLE ST | EVANS MILLS |
| 1173 | DUFFANY | MARTIN | M | 1990-10-28 | Registered Nurse | Med/Surg 4 | Main | PD | 8 |   |   | 2015-03-31 |   | 599 MAIN ST E | WATERTOWN |
| 3454 | EDWARDS | CHRISTOPHER | R | 1968-02-07 | Registered Nurse | Emergency | Main | AG | 36 |   |   | 2026-10-12 | 2027-01-31 | 1516 CLINTON ST APT 5 | WATERTOWN |
| 8048 | EDWARDS | VICKI | C | 1977-10-27 | Licensed Practical Nurse | Med/Surg 4 | Carthage | RPT | 20 |   |   | 2007-10-11 |   | 29164 NYS RTE 3 | THERESA |
| 4028 | EDWARDS | WENDY | L | 1975-05-29 | Registered Nurse | ICU | Main | RPT | 30 |   |   | 2017-01-06 |   | 539 BUGBEE DR | WATERTOWN |
| 8135 | ELLIOTT | JAMES | D | 1968-08-18 | Radiologic Technologist | Diagnostic Imaging | Carthage | RFT | 40 |   |   | 2005-09-27 |   | 332 MAPLE ST APT A | BLACK RIVER |
| 1116 | FELDER | OLIVIA | P | 1987-11-29 | Medical Laboratory Scientist | Laboratory | Main | PD | 12 |   |   | 2014-03-18 |   | 596 THOMPSON BLVD | WATERTOWN |
| 2324 | FERGUSON | MARIA | B | 1995-12-21 | Resident Physician PGY-2 | Ambulatory Care | Main | HS | 36 |   |   | 2025-07-01 | 2027-06-30 | 18215 CO RTE 47 | WATERTOWN |
| 8323 | FERGUSON | SEAN | N | 1999-06-18 | Nursing Student (placement) | Pharmacy | Main | ST | 36 |   |   | 2026-08-04 | 2027-05-14 | 1850 BURCHARD ST | WATERTOWN |
| 1893 | FIELDS | HEIDI | T | 1994-01-29 | Resident Physician PGY-2 | Quality | Main | HS | 37.5 |   |   | 2025-07-01 | 2027-06-30 | 983 BUGBEE DR | WATERTOWN |

… (200 more rows and more columns in the original file)

**Sheet: Separated**

| Emp No | Last Name | First Name | MI | DOB | Job Title | Site | Last Day | Reason |
|---|---|---|---|---|---|---|---|---|
| 7108 | BENNETT | MARY | P | 1973-02-02 | Respiratory Therapist | Carthage | 2026-09-30 | XP |
| 3017 | BLACKBURN | CRAIG | F | 1976-02-14 | Clinical Social Worker | Lowville Clinic | 2026-11-20 | RS |
| 5384 | BRADFORD | PAMELA | K | 1976-09-13 | Surgical Technologist | Lowville Clinic | 2026-11-30 | EC |
| 7537 | BUTTS | KIMBERLY | R | 1983-01-11 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 798 | CAMPBELL | PAULA | H | 1999-05-10 | Registered Nurse | Main | 2026-11-29 | RS |
| 6121 | CASKINETTE | CASSANDRA | B | 1964-08-02 | Pharmacy Technician | Main | 2026-10-24 | RT |
| 7357 | CLEMENT | TODD | B | 1981-08-21 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 7216 | COBB | CALEB | M | 1988-05-01 | Nurse Practitioner | Carthage | 2026-09-30 | XP |
| 7754 | COLE | HEATHER | H | 1964-03-27 | Health Information Technician | Carthage | 2026-09-30 | XP |
| 2356 | COMPO | VICKI | S | 1990-04-01 | Health Unit Coordinator | Main | 2026-11-05 | RS |
| 7509 | COUNTRYMAN | JASON | N | 1986-08-26 | Physician Assistant | Carthage | 2026-09-30 | XP |
| 7120 | DANGELO | LAUREN | H | 1989-10-20 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 6769 | DILLENBECK | KEVIN | F | 1972-02-04 | Patient Care Technician | Main | 2026-11-03 | RS |
| 7688 | EDWARDS | VICKI | C | 1977-10-27 | Licensed Practical Nurse | Carthage | 2026-09-30 | XP |
| 7566 | ELLIOTT | JAMES | D | 1968-08-18 | Radiologic Technologist | Carthage | 2026-09-30 | XP |
| 3197 | FARNEY | NATALIE | S | 1986-02-23 | Licensed Practical Nurse | Main | 2026-08-24 | RS |
| 6343 | FARR | KAREN | N | 1998-12-26 | Quality Improvement Analyst | Main | 2026-09-14 | EC |
| 7796 | FISKE | ALLISON | M | 1995-01-02 | Patient Care Technician | Carthage | 2026-09-30 | XP |
| 3092 | FOWLER | JASON | J | 1967-04-07 | Radiologic Technologist | Main | 2026-11-04 | RS |
| 2432 | GAMBLE | JENNIFER | T | 1995-09-07 | Surgical Technologist | Lowville Clinic | 2026-12-01 | RS |
| 643 | GLEASON | JENNIFER | E | 1997-12-13 | Medical Coder | Main | 2026-09-15 | RS |
| 977 | GRANT | MATTHEW | T | 1990-10-08 | Patient Access Specialist | Main | 2026-10-16 | RS |
| 6432 | HART | ELIZABETH | N | 1961-09-22 | Registered Dietitian | Main | 2026-11-17 | RT |
| 2136 | HESS | JODI | W | 1978-03-18 | Pharmacist | Main | 2026-08-28 | RS |
| 7595 | HICKS | ANTHONY | C | 1987-12-12 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 1659 | HIRSCHEY | RACHEL | P | 1967-07-16 | Physical Therapist | Lowville Clinic | 2026-09-27 | RS |
| 7340 | INGERSON | DIANE | S | 1982-01-06 | Physical Therapist | Carthage | 2026-09-30 | XP |
| 6540 | INGERSON | GRACE | T | 1989-05-08 | Physical Therapist | Lowville Clinic | 2026-10-24 | RS |
| 930 | JACKSON | CARLOS | R | 1961-03-22 | Staff Physician | Main | 2026-09-01 | RT |
| 7310 | LACLAIR | PAMELA | A | 1964-03-23 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 7417 | LAFAVE | VALERIE | E | 1971-09-27 | Patient Access Specialist | Carthage | 2026-09-30 | XP |
| 1727 | LAMPMAN | JONATHAN | R | 1970-10-07 | Patient Care Technician | Main | 2026-11-24 | EC |
| 7913 | LANE | PAULA | B | 1998-01-09 | Radiologic Technologist | Carthage | 2026-09-30 | XP |
| 5589 | LEONARD | EMILY | M | 1966-07-10 | Surgical Technologist | Main | 2026-09-21 | RS |
| 6733 | LEWIS | KIMBERLY | K | 1975-12-20 | Medical Coder | Main | 2026-10-16 | EC |
| 7215 | LIVERMORE | LISA | C | 1986-09-28 | Radiologic Technologist | Carthage | 2026-09-30 | XP |
| 2891 | LYNG | TERRY | E | 1994-03-04 | Registered Nurse | Main | 2026-08-24 | EC |
| 7650 | MORETTI | HENRY | A | 1984-06-07 | Respiratory Therapist | Carthage | 2026-09-30 | XP |
| 6368 | MULLIN | DAVID | F | 1963-08-20 | Registered Nurse | Main | 2026-10-16 | RT |
| 7308 | ODONNELL | KIMBERLY | K | 1966-09-18 | Medical Assistant | Carthage | 2026-09-30 | XP |
| 4093 | PARKER | BRENDA | A | 1987-01-21 | Registered Nurse | Lowville Clinic | 2026-12-01 | RS |
| 7252 | PAYNE | MARC | B | 1993-06-22 | Community Health Worker | Carthage | 2026-09-30 | XP |
| 2276 | PERCY | SHAWN | J | 1993-08-16 | Radiologic Technologist | Main | 2026-08-31 | RS |
| 4595 | PETERS | STACY | H | 1976-05-11 | Patient Access Specialist | Main | 2026-11-28 | RS |
| 7190 | PHILLIPS | LETICIA | M | 1979-11-14 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 7695 | RICE | RONALD | P | 1979-04-29 | Radiologic Technologist | Carthage | 2026-09-30 | XP |
| 7859 | RIVERS | APRIL | R | 1983-12-16 | Physical Therapist | Carthage | 2026-09-30 | XP |
| 6746 | ROBERTS | AMANDA | B | 1963-07-29 | Occupational Therapist | Main | 2026-10-12 | RT |
| 7498 | ROGERS | MARC | G | 1962-07-03 | Physician Assistant | Carthage | 2026-09-30 | XP |
| 7326 | ROGGIE | TREVOR | K | 1996-06-03 | Physical Therapist | Carthage | 2026-09-30 | XP |
| 7444 | SAVAGE | GRACE | P | 1994-02-05 | Licensed Practical Nurse | Carthage | 2026-09-30 | XP |
| 2284 | SHARLOW | CHARLENE | J | 1973-03-07 | Respiratory Therapist | Main | 2026-09-19 | RS |
| 7368 | STEVENS | COLIN | H | 1990-03-07 | Health Information Technician | Carthage | 2026-09-30 | XP |
| 7873 | STUMPF | MIRANDA | W | 1976-06-23 | Registered Dietitian | Carthage | 2026-09-30 | XP |
| 7170 | SULLIVAN | VANESSA | F | 1998-08-12 | Respiratory Therapist | Carthage | 2026-09-30 | XP |
| 7485 | THOMPSON | PATRICK | H | 1986-07-31 | Clinical Social Worker | Carthage | 2026-09-30 | XP |
| 3735 | WARD | JOSHUA | R | 1961-12-26 | Registered Nurse | Lowville Clinic | 2026-11-14 | RT |
| 7360 | WEST | MARY | M | 1966-07-06 | Registered Nurse | Carthage | 2026-09-30 | XP |
| 5850 | WOODRUFF | DEBORAH | P | 1961-07-13 | Radiologic Technologist | Main | 2026-09-18 | RT |

… (3 more rows in the original file)

**Sheet: Codes**

| THRMC Human Resources: extract for Seaway Univ. library cards |   |
|---|---|
| Run 12/07/2026 from payroll as of pay period ending 12/05/2026. Separated tab covers 8/17/2026 to 12/05/2026. |   |
| Class |   |
| RFT | Regular full time |
| RPT | Regular part time |
| PD | Per diem |
| AG | Agency / traveler |
| HS | House staff (residents) |
| ST | Student on clinical placement |
| VOL | Volunteer |
| Reason |   |
| RS | Resigned |
| RT | Retired |
| EC | End of contract |
| XP | Off old payroll (Carthage site moved to main payroll 10/1/2026, new Emp Nos issued) |
| Other columns |   |
| Hrs/Wk | Scheduled hours for that position. Someone with two positions has two lines. |
| Precepting | Y = signed up as preceptor for Seaway students, spring 2027 |
| End Date | Last day of appointment, placement or fixed term, if there is one |
| Addr Eff | Date the employee gave HR that address |
| Work Email | @carthagecommhosp.org mailboxes were shut off 11/30/2026. Everyone is on @tughillregional.org. |

## circ\_mailbox\_THRMC\_folder.txt

[Open the file](inputs/circ_mailbox_THRMC_folder.txt) · text, 6 KB

```
Watertown Campus Library, circulation mailbox (wtn-circ@seawayu.edu)
Folder: THRMC / patron records    Printed 12/09/2026 8:41 AM    15 messages, oldest first

==========================================================================
Date:     Mon 09/14/2026 4:52 PM
From:     Allison Grems <gremsa@northcountrymail.net>
To:       wtn-circ@seawayu.edu
Subject:  moved

Hi, I moved over Labor Day weekend. New place is 1874 W Main St, Sackets
Harbor NY 13685. Same phone. Thanks!

[Desk note: Changed on record 9/15. KB]

==========================================================================
Date:     Tue 10/06/2026 9:18 AM
From:     Evan Woolever <ewoolever@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  lost library card

My card went through the wash and won't scan. Can I get another one? I'm
in the building Thursday.

[Desk note: Came in 10/8, showed hospital ID. Replacement issued:
21187000416883. Old card cut up. Record not updated yet, desk client was
down. LW]

==========================================================================
Date:     Thu 10/22/2026 7:40 PM
From:     Miranda Towne <mtowne@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  address

Please update my mailing address to 828 S James St, Apt 3, Carthage NY
13619. We close on the house next week.

==========================================================================
Date:     Mon 11/09/2026 12:15 PM
From:     Tina Burdick-Reilly <tburdick@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  name change

I got married in October and I'm now Tina Burdick-Reilly, with the hyphen.
Could you change my library record? The hospital says HR won't catch up
until January. I can bring the certificate by if you need to see it.

[Desk note: Stopped in 11/10 with certificate and ID. OK to change. KB]

==========================================================================
Date:     Thu 11/12/2026 8:03 AM
From:     Charlene Lewis <clewis@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  email for notices

Please stop sending due date notices to my work address, I never see them
in time. Use this one instead: charlene.lewis@northcountrymail.net

==========================================================================
Date:     Wed 11/18/2026 1:34 PM
From:     Leticia Phillips <lphillips@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  lost card

I lost my wallet last week and my library card was in it. Please cancel it
and give me a new one. I will come by after my shift today.

[Desk note: Came in 11/18, hospital badge shown. Replacement issued:
21187000417063. Record still shows the old card, fix with the December
load. LW]

==========================================================================
Date:     Fri 11/20/2026 10:27 AM
From:     Donna Percy <dpercy41@blackriverlink.net>
To:       wtn-circ@seawayu.edu
Subject:  new address

Hello, as of December 1 my address is 646 Broad St, Sackets Harbor NY
13685. Please send anything after that there.

==========================================================================
Date:     Wed 11/25/2026 11:06 AM
From:     Seaway student <ksawyer7@seawayu.edu>
To:       wtn-circ@seawayu.edu
Subject:  renew?

Can I renew the anatomy atlas over break or do I have to bring it in?
Thanks.

[Desk note: Answered 11/25. KB]

==========================================================================
Date:     Mon 11/30/2026 6:12 PM
From:     Kimberly Butts <kbutts86@blackriverlink.net>
To:       wtn-circ@seawayu.edu
Subject:  name on notices

Nobody calls me Kimberly. Can my notices say Kim? Leave my legal name on
the account, I just want the greeting to be right.

==========================================================================
Date:     Tue 12/01/2026 9:45 AM
From:     Craig Blackburn <blackburnc@northcountrymail.net>
To:       wtn-circ@seawayu.edu
Subject:  books I still have

I left the hospital this fall and still have library books at home. I'll
drop them off right after Christmas, please don't send a bill before then.

[Desk note: Noted. LW]

==========================================================================
Date:     Wed 12/02/2026 8:20 PM
From:     Miranda Towne <mtowne@tughillregional.org>
To:       wtn-circ@seawayu.edu
Subject:  address again

Hi, I wrote in October about a new address. The sale fell through. We've
taken a place at 1875 Huntington St, Watertown NY 13601 instead, moved in
this weekend. Please use that one.

==========================================================================
Date:     Thu 12/03/2026 5:55 PM
From:     Brian Griffin <bgriffin81@tugmail.net>
To:       wtn-circ@seawayu.edu
Subject:  my wife's card

My wife Sandra Fowler has a card with you through the hospital. Please
change her address to 751 West St, Apt 12, Carthage NY 13619 and have her
notices come to this e-mail from now on.

==========================================================================
Date:     Fri 12/04/2026 2:31 PM
From:     Juan Kowalski <jkowalski4@seawayu.edu>
To:       wtn-circ@seawayu.edu
Subject:  wrong person

I'm a sophomore in the business program. I keep getting e-mails about
radiology books I never checked out. I think there's another Juan Kowalski
at the hospital. Can you take my e-mail off his account?

==========================================================================
Date:     Mon 12/07/2026 7:58 AM
From:     Gail Clark <gail423@northcountrymail.net>
To:       wtn-circ@seawayu.edu
Subject:  close my account

I have a card through Tug Hill Regional. I don't use it and would like my
library account closed, please. I have nothing checked out. I'm still at
the hospital, I just don't want the account.

==========================================================================
Date:     Mon 12/07/2026 3:16 PM
From:     Michelle Rockwood <mrockwood6@seawayu.edu>
To:       wtn-circ@seawayu.edu
Subject:  card after graduation

I finish my master's this month and my student card runs out at the end of
December. I work at Tug Hill Regional. Will I still be able to borrow
after that?

[Desk note: Told her we'd look at it with the hospital list. KB]
```

## patron\_extract\_2026-12-08.csv

[Open the file](inputs/patron_extract_2026-12-08.csv) · CSV table, 189 KB

| RECORD\_NO | PTYPE | STATUS | UNIQUE\_ID | BARCODE | LAST | FIRST | MIDDLE | SUFFIX | PREF\_FIRST | DOB | ADDR1 | ADDR2 | CITY | STATE | ZIP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p104230 | 64 | A |   | 21187000397471 | Hollenbeck | Kathy |   |   |   | 08/25/1971 | 987 Massey St N |   | Watertown | NY | 13601 |
| p104239 | 63 | A | THR007340 | 21187000258020 | Ingerson | Diane | S |   |   | 01/06/1982 | 932 Coffeen St |   | Watertown | NY | 13601 |
| p104259 | 63 | A | THR000824 | 21187000211995 | Strader | Laura |   |   |   | 12/19/1962 | 587 Winslow St | Apt 5 | Watertown | NY | 13601 |
| p104272 | 63 | A | THR006355 | 21187000215723 | Burnham | Cassandra | T |   |   | 09/12/1962 | 1405 Bradley St | Apt 3 | Watertown | NY | 13601 |
| p104283 | 40 | A | SU1072713 | 21187000341420 | Groff | Amy | A |   |   | 03/28/1990 | 749 William St |   | Watertown | NY | 13601 |
| p104302 | 63 | A | THR003414 | 21187000290965 | Morgia | Linda | K |   |   | 12/13/1973 | 777 Commercial St | Apt 4 | Theresa | NY | 13691 |
| p104315 | 63 | A | THR003328 | 21187000276303 | Underwood | Brianna | B |   |   | 08/09/1990 | 1278 Riverside Dr |   | Clayton | NY | 13624 |
| p104335 | 63 | A | THR000853 | 21187000241414 | Clark | Gail | B |   |   | 09/15/1964 | 32838 NYS Rte 180 |   | Watertown | NY | 13601 |
| p104342 | 64 | A | THR005589 | 21187000282475 | Leonard | Emily | M |   |   | 07/10/1966 | 580 LeRay St |   | Watertown | NY | 13601 |
| p104345 | 30 | A | SU1024089 | 21187000351742 | Timmerman | Derek | K |   |   | 02/08/1991 | 988 Park Ave |   | Watertown | NY | 13601 |
| p104363 | 63 | A | THR002670 | 21187000395541 | Lock | Angela | M |   |   | 02/25/1986 | 954 Riverside Dr |   | Clayton | NY | 13624 |
| p104385 | 30 | A | SU1075766 | 21187000235697 | Lock | Colleen | B |   |   | 03/22/1991 | 987 Market St |   | Cape Vincent | NY | 13618 |
| p104396 | 30 | A | SU1029014 | 21187000305730 | Spencer | Brian | G |   |   | 06/25/1992 | 677 Boyd St |   | Watertown | NY | 13601 |
| p104405 | 64 | A | THR005006 | 21187000232850 | Waterbury | Rachel | A |   |   | 02/11/1977 | 950 Howe St | Apt 5 | Black River | NY | 13612 |
| p104406 | 64 | A | THR007368 | 21187000330753 | Stevens | Colin | H |   |   | 03/07/1990 | 896 Barben Ave |   | Watertown | NY | 13601 |
| p104411 | 40 | A | SU1021128 | 21187000256594 | Root | Ryan | J |   |   | 02/04/1972 | 514 Chestnut St |   | Watertown | NY | 13601 |
| p104420 | 63 | C | THR005698 | 21187000293522 | Kellogg | Joseph | F |   |   | 06/17/1958 | 535 Rutland St N |   | Watertown | NY | 13601 |
| p104422 | 30 | A | SU1031835 | 21187000399543 | Percy | Audrey | N |   |   | 06/15/1982 | 249 Thompson Blvd |   | Watertown | NY | 13601 |
| p104431 | 61 | C | THR001956 | 21187000226183 | Stumpf | Andrea |   |   |   | 06/30/1991 | 18046 NYS Rte 12 |   | Watertown | NY | 13601 |
| p104446 | 63 | A | THR007873 | 21187000272849 | Stumpf | Miranda |   |   |   | 06/23/1976 | 288 Burchard St | Apt B | Watertown | NY | 13601 |
| p104447 | 63 | A | THR001122 | 21187000306654 | Hoch | Marissa | A |   |   | 11/24/1989 | 29706 NYS Rte 12 |   | Theresa | NY | 13691 |
| p104450 | 30 | A | SU1092261 | 21187000289850 | Harris | Wendy | A |   |   | 03/12/1966 | 853 Park Ave |   | Watertown | NY | 13601 |
| p104457 | 30 | A | SU1054849 | 21187000327239 | Ives | Lynn | H |   |   | 03/22/1978 | 759 Barben Ave |   | Watertown | NY | 13601 |
| p104461 | 63 | A | THR002721 | 21187000362921 | Griffin | Sarah | M |   |   | 01/06/1976 | 266 Main St | Apt 3 | Philadelphia | NY | 13673 |
| p104481 | 63 | A | THR001659 | 21187000366757 | Hirschey | Rachel | P |   |   | 07/16/1967 | 238 Superior St | Apt 2 | Watertown | NY | 13601 |
| p104499 | 63 | A | THR007537 | 21187000392902 | Butts | Kimberly | R |   |   | 01/11/1983 | 940 Clinton St |   | Watertown | NY | 13601 |
| p104511 | 63 | A | THR004703 | 21187000373167 | Giltz | Hannah | G |   |   | 04/07/1983 | 605 S Main St |   | Evans Mills | NY | 13637 |
| p104527 | 63 | A | THR001173 | 21187000348227 | Duffany | Martin | M |   |   | 10/28/1990 | 599 Main St E |   | Watertown | NY | 13601 |
| p104539 | 63 | A | THR002136 | 21187000349126 | Hess | Jodi | W |   |   | 03/18/1978 | 1576 Coffeen St |   | Watertown | NY | 13601 |
| p104554 | 30 | A | SU1086658 | 21187000309476 | Pitkin | Crystal | K |   |   | 06/11/1965 | 451 Dayan St |   | Lowville | NY | 13367 |
| p104571 | 64 | A | THR006175 | 21187000211441 | Hollenbeck | Katherine | J |   |   | 08/25/1971 | 569 Franklin St |   | Watertown | NY | 13601 |
| p104574 | 63 | A | THR003493 | 21187000331637 | Thomas | Steven | T |   |   | 02/20/1966 | 1364 Rutland St N |   | Watertown | NY | 13601 |
| p104587 | 62 | C | THR001482 | 21187000255406 | Gallagher | Tracy | J |   |   | 09/17/1974 | 243 Leray St |   | Black River | NY | 13612 |
| p104589 | 63 | A | THR007509 | 21187000303230 | Countryman | Jason | N |   |   | 08/26/1986 | 725 Maple St |   | Black River | NY | 13612 |
| p104608 | 63 | A | THR002894 | 21187000333856 | Converse | Jill | G |   |   | 11/13/1980 | 127 Ten Eyck St |   | Watertown | NY | 13601 |
| p104617 | 64 | C | THR005715 | 21187000375576 | Aldrich | Tiffany | T |   |   | 07/21/1997 | 1437 Main St |   | Copenhagen | NY | 13626 |
| p104634 | 63 | A | THR005093 | 21187000334219 | Dailey | Donna |   |   |   | 08/27/1992 | 1501 Superior St |   | Watertown | NY | 13601 |
| p104654 | 20 | A | SU1044392 | 21187000231183 | Biondolillo | Craig | L |   |   | 04/13/1989 | 465 Mill St |   | Watertown | NY | 13601 |
| p104661 | 63 | A | THR002549 | 21187000273524 | Gordon | Ashley | S |   |   | 01/13/1984 | 366 Clinton St |   | Watertown | NY | 13601 |
| p104675 | 63 | A | THR004778 | 21187000392365 | Aldrich | Lindsay | S |   |   | 07/30/1977 | 527 Coffeen St |   | Watertown | NY | 13601 |
| p104691 | 62 | A | THR006244 | 21187000258368 | Lawton | Tiffany | G |   |   | 01/05/1969 | 704 Cataract St | Apt 1 | Copenhagen | NY | 13626 |
| p104709 | 63 | A | THR002206 | 21187000292722 | Powell | Mary |   |   |   | 07/14/1980 | 757 Ten Eyck St |   | Watertown | NY | 13601 |
| p104719 | 64 | C | THR004306 | 21187000365254 | Holland | Carla | F |   |   | 06/02/1958 | 448 Leray St | Apt 4 | Evans Mills | NY | 13637 |
| p104739 | 63 | C | THR005827 | 21187000406264 | Frary | Shawn | P |   |   | 10/05/1978 | 1691 Grove St |   | Adams | NY | 13605 |
| p104741 | 62 | A | THR004651 | 21187000297499 | Daniels | Danielle | K |   |   | 09/09/1986 | 955 Sherman St |   | Watertown | NY | 13601 |
| p104743 | 40 | A | SU1005294 | 21187000352153 | Zehr | George | S |   |   | 03/13/1991 | 454 Main St |   | Copenhagen | NY | 13626 |
| p104765 | 64 | A | THR002057 | 21187000305805 | Harding | Barbara | R |   |   | 02/12/1968 | 629 Bugbee Dr |   | Watertown | NY | 13601 |
| p104778 | 64 | A | THR002937 | 21187000372409 | Rudd | Amy | B |   |   | 08/03/1966 | 237 Haley St | Apt 5 | Watertown | NY | 13601 |
| p104784 | 30 | A | SU1011731 | 21187000257634 | Wright | Renee | M |   |   | 03/23/1975 | 686 Massey St N |   | Watertown | NY | 13601 |
| p104802 | 62 | A | THR003204 | 21187000231258 | Graves | Rosemary | R |   |   | 05/06/1974 | 1179 N Main St |   | Adams | NY | 13605 |
| p104815 | 64 | A | THR001218 | 21187000289157 | Ramsey | Carol | K |   |   | 02/03/1992 | 24440 Co Rte 47 |   | Black River | NY | 13612 |
| p104825 | 30 | A | SU1056838 | 21187000205856 | Hammond | Jason |   |   |   | 08/06/1966 | 1177 Boyd St |   | Watertown | NY | 13601 |
| p104845 | 63 | C | THR000981 | 21187000407155 | Sloat | Noah | N |   |   | 07/22/1964 | 228 Franklin St | Apt 5 | Clayton | NY | 13624 |
| p104846 | 63 | C | THR001128 | 21187000294785 | Henderson | Joanne | D |   |   | 06/09/1998 | 476 N State St |   | Lowville | NY | 13367 |
| p104851 | 63 | A | THR002891 | 21187000370460 | Lyng | Terry | E |   |   | 03/04/1994 | 340 Keyes Ave |   | Watertown | NY | 13601 |
| p104872 | 63 | A | THR005575 | 21187000349068 | Harper | Terry | H |   |   | 08/02/1988 | 351 Colorado Ave N |   | Watertown | NY | 13601 |
| p104887 | 62 | C | THR000797 | 21187000358424 | Overton | April | J |   |   | 07/17/1986 | 1064 John St |   | Clayton | NY | 13624 |
| p104901 | 30 | A | SU1039886 | 21187000345520 | Bell | Aaron | W |   |   | 06/16/1965 | 1119 Ten Eyck St | Apt 5 | Watertown | NY | 13601 |
| p104911 | 63 | A | THR003079 | 21187000365833 | Duffany | Grace | L |   |   | 10/17/1990 | 183 N Main St |   | Adams | NY | 13605 |

… (924 more rows and more columns in the original file)

## registration\_forms\_THR-26\_scan.pdf

[Open the file](inputs/registration_forms_THR-26_scan.pdf) · PDF, 3.0 MB

14 drawn or scanned pages (3,033 KB).
