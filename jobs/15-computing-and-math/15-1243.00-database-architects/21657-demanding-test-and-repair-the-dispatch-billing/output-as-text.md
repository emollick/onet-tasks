# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## dispatch\_2026-03-17\_patched.db

[Open the file](output/dispatch_2026-03-17_patched.db) · SQLite database, 776 KB

**Table: customers** (13 rows)

| customer\_id | cust\_code | name | bill\_addr | city | state | zip | ap\_email | terms\_days | active | min\_onsite | min\_remote | increment\_min | premium\_pct | late\_bill\_days | schedule\_no |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | UMH | Upper Mohawk Community Health | 211 Catherine St | Utica | NY | 13501 | invoices@uppermohawkhealth.example | 30 | 1 | 60 | 15 | 15 | 25 | 90 | BSL-C-2024-11 |
| 5 | TVL | Tri-Valley Legal Assistance | 120 Bleecker St, Ste 300 | Utica | NY | 13501 | accounts@trivalleylegal.example | 30 | 1 | 60 | 30 | 6 | 0 |   | BSL-C-2024-07 |
| 6 | MTN | Mohawk Terrace Nursing &amp; Rehabilitation | 2250 Burrstone Rd | New Hartford | NY | 13413 | ap@mohawkterrace.example | 45 | 1 | 120 | 15 | 15 | 50 |   | BSL-C-2024-05 |
| 7 | CHP | Cornhill Pediatrics | 1012 James St | Utica | NY | 13501 | billing@cornhillpeds.example | 30 | 1 | 60 | 15 | 15 | 25 | 90 | BSL-C-2024-08 |
| 8 | BSO | Burrstone Orthopedics | 1729 Burrstone Rd | New Hartford | NY | 13413 | payables@burrstoneortho.example | 30 | 1 | 60 | 30 | 15 | 25 | 60 | BSL-C-2025-02 |
| 10 | SCE | Sauquoit Creek Eye Associates | 33 Oneida St | Sauquoit | NY | 13456 | office@sauquoitcreekeye.example | 30 | 1 | 60 | 15 | 15 | 25 | 90 | BSL-C-2024-06 |
| 11 | CWP | Canal Corridor Workforce Partners | 209 Elizabeth St | Utica | NY | 13501 | fiscal@canalcorridorwp.example | 45 | 1 | 60 | 30 | 30 | 0 |   | BSL-C-2025-08 |
| 12 | WRD | Whitesboro Road Dental Group | 471 Whitesboro Rd | Utica | NY | 13502 | manager@whitesbororoaddental.example | 30 | 1 | 60 | 15 | 15 | 25 |   | BSL-C-2024-10 |
| 13 | PPB | Proctor Park Behavioral Health | 640 Culver Ave, Suite 2 | Utica | NY | 13501 | ap@proctorparkbh.example | 30 | 1 | 120 | 30 | 15 | 50 | 60 | BSL-C-2025-01 |
| 14 | HPT | Harbor Point Physical Therapy | 18 Wurz Ave | Utica | NY | 13502 | admin@harborpointpt.example | 30 | 1 | 60 | 15 | 15 | 25 | 90 | BSL-C-2025-12 |
| 15 | KFH | Kernan Family Health | 88 Kernan Ave | Utica | NY | 13502 | billing@kernanfamily.example | 30 | 1 | 90 | 30 | 15 | 25 |   | BSL-C-2025-03 |
| 17 | DVS | Deerfield Valley Central School District | 5902 Walker Rd, Business Office | Deerfield | NY | 13502 | businessoffice@deerfieldvalleycsd.example | 30 | 1 | 60 | 30 | 30 | 0 | 90 | BSL-C-2025-09 |
| 18 | SBH | St. Brendan's Hospital | 1400 Champlin Hill Rd, Accounts Payable, Bldg C | Utica | NY | 13502 | ap-invoices@stbrendanshospital.example | 45 | 1 | 120 | 30 | 15 | 50 | 60 | BSL-C-2025-07 |

… (more columns in the original file)

**Table: languages** (15 rows)

| language | tier |
|---|---|
| Spanish | A |
| Arabic | B |
| Bosnian | B |
| Burmese | B |
| Dari | B |
| Nepali | B |
| Russian | B |
| Swahili | B |
| Vietnamese | B |
| Somali | B |
| Karen | C |
| Maay Maay | C |
| Pashto | C |
| Kinyarwanda | C |
| ASL | D |

**Table: holidays** (8 rows)

| hol\_date | name |
|---|---|
| 2025-10-13 | Columbus / Indigenous Peoples Day |
| 2025-11-11 | Veterans Day |
| 2025-11-27 | Thanksgiving |
| 2025-12-25 | Christmas Day |
| 2026-01-01 | New Year's Day |
| 2026-01-19 | Martin Luther King Jr. Day |
| 2026-02-16 | Presidents' Day |
| 2026-05-25 | Memorial Day |

**Table: rates** (99 rows)

| rate\_id | customer\_id | tier | mode | hourly | effective\_from | effective\_to |
|---|---|---|---|---|---|---|
| 1 |   | A | ONS | 64 | 2025-01-01 | 2025-12-31 |
| 2 |   | A | VRI | 52 | 2025-01-01 | 2025-12-31 |
| 3 |   | A | OPI | 44 | 2025-01-01 | 2025-12-31 |
| 4 |   | B | ONS | 72 | 2025-01-01 | 2025-12-31 |
| 5 |   | B | VRI | 60 | 2025-01-01 | 2025-12-31 |
| 6 |   | B | OPI | 48 | 2025-01-01 | 2025-12-31 |
| 7 |   | C | ONS | 88 | 2025-01-01 | 2025-12-31 |
| 8 |   | C | VRI | 72 | 2025-01-01 | 2025-12-31 |
| 9 |   | C | OPI | 60 | 2025-01-01 | 2025-12-31 |
| 10 |   | D | ONS | 100 | 2025-01-01 | 2025-12-31 |
| 11 |   | D | VRI | 84 | 2025-01-01 | 2025-12-31 |
| 12 | 18 | A | ONS | 56 | 2025-07-01 | 2026-06-30 |
| 13 | 18 | A | VRI | 44 | 2025-07-01 | 2026-06-30 |
| 14 | 18 | A | OPI | 36 | 2025-07-01 | 2026-06-30 |
| 15 | 18 | B | ONS | 64 | 2025-07-01 | 2026-06-30 |

… (84 more rows in the original file)

**Table: jobs** (1,926 rows)

| job\_id | customer\_id | site | dept | interpreter | language | mode | start\_ts | end\_ts | status | patient\_ref | note | created\_at | updated\_at | invoice\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48212 | 18 | SBH-MAIN | Radiology | I-014 | Bosnian | ONS | 2025-10-01 08:10 | 2025-10-01 09:00 | COMP | MRN 425719 |   | 2025-09-06 12:37 | 2025-10-01 13:17 | 4126 |
| 48213 | 15 | KFH-KERN | Clinic | I-022 | Burmese | OPI | 2025-10-01 14:36 | 2025-10-01 14:48 | COMP | K-85975 |   | 2025-09-07 10:07 | 2025-10-02 04:21 | 4122 |
| 48214 | 2 | UMH-ROME | Adult Med | I-034 | Somali | ONS | 2025-10-04 14:30 | 2025-10-04 15:30 | COMP | MRN 7045956 | family mtg | 2025-09-09 10:44 | 2025-10-05 02:57 | 4128 |
| 48215 | 13 | PPB-CULV | Intake | I-023 | Maay Maay | ONS | 2025-10-01 14:00 | 2025-10-01 14:50 | COMP | PP-10624 |   | 2025-09-10 08:04 | 2025-10-01 21:21 | 4124 |
| 48216 | 2 | UMH-ROME | Peds | I-028 | Burmese | ONS | 2025-10-03 14:00 | 2025-10-03 15:15 | COMP | MRN 7086242 |   | 2025-09-10 15:19 | 2025-10-04 01:49 | 4128 |
| 48217 | 5 | TVL-CRT | City Court | I-018 | Russian | ONS | 2025-10-06 08:20 | 2025-10-06 09:10 | COMP | Case 25-1418 |   | 2025-09-10 16:56 | 2025-10-06 20:25 | 4127 |
| 48218 | 18 | SBH-MAIN | L&amp;D | I-015 | Burmese | ONS | 2025-10-06 14:00 | 2025-10-06 15:45 | COMP | MRN 477100 |   | 2025-09-12 12:34 | 2025-10-06 20:28 | 4126 |
| 48219 | 18 | SBH-ONC | Infusion | I-021 | Swahili | ONS | 2025-10-09 16:00 | 2025-10-09 16:45 | COMP | MRN 443732 |   | 2025-09-13 10:53 | 2025-10-09 19:35 | 4126 |
| 48220 | 15 | KFH-KERN | Clinic | I-005 | Spanish | ONS | 2025-10-03 14:15 | 2025-10-03 17:05 | LCX | K-64715 | cancelled 7am | 2025-09-13 16:15 | 2025-10-04 07:52 | 4122 |
| 48221 | 18 | SBH-ONC | Infusion | I-019 | Swahili | ONS | 2025-10-04 09:30 | 2025-10-04 11:45 | COMP | MRN 479617 | conf room B | 2025-09-14 16:59 | 2025-10-04 16:27 | 4126 |
| 48222 | 15 | KFH-KERN | Clinic | I-004 | Spanish | ONS | 2025-10-08 14:00 | 2025-10-08 15:00 | COMP | K-99943 |   | 2025-09-15 13:24 | 2025-10-08 19:34 | 4122 |
| 48223 | 10 | SCE-ONE | Clinic | I-029 | Burmese | ONS | 2025-10-08 15:20 | 2025-10-08 16:25 | COMP | SC26310 | conf room B | 2025-09-17 12:40 | 2025-10-08 22:52 | 4125 |
| 48224 | 2 | UMH-CATH | Dental | I-040 | Swahili | ONS | 2025-10-08 10:10 | 2025-10-08 11:25 | COMP | MRN 7019230 | interp requested by name | 2025-09-18 13:11 | 2025-10-08 19:29 | 4128 |
| 48225 | 18 | SBH-WHC | Women's Health | I-011 | ASL | VRI | 2025-10-14 09:14 | 2025-10-14 09:42 | COMP | MRN 480219 |   | 2025-09-19 09:28 | 2025-10-14 11:23 | 4126 |
| 48226 | 8 | BSO-BURR | PT | I-025 | Pashto | ONS | 2025-10-02 09:20 | 2025-10-02 11:35 | COMP | BO-82367 |   | 2025-09-19 11:41 | 2025-10-02 22:37 | 4118 |

… (1,911 more rows in the original file)

**Table: invoices** (138 rows)

| invoice\_id | invoice\_no | customer\_id | bill\_to\_name | period\_from | period\_to | invoice\_date | total |
|---|---|---|---|---|---|---|---|
| 4118 | BSL-872 | 8 | Burrstone Orthopedics | 2025-10-01 | 2025-10-15 | 2025-10-16 | 1044 |
| 4119 | BSL-873 | 11 | Canal Corridor Workforce Partners | 2025-10-01 | 2025-10-15 | 2025-10-16 | 468 |
| 4120 | BSL-874 | 7 | Cornhill Pediatrics | 2025-10-01 | 2025-10-15 | 2025-10-16 | 588 |
| 4121 | BSL-875 | 17 | Deerfield Valley Central School District | 2025-10-01 | 2025-10-15 | 2025-10-16 | 1250 |
| 4122 | BSL-876 | 15 | Kernan Family Health | 2025-10-01 | 2025-10-15 | 2025-10-16 | 954 |
| 4123 | BSL-877 | 6 | Mohawk Terrace Nursing &amp; Rehabilitation | 2025-10-01 | 2025-10-15 | 2025-10-16 | 730 |
| 4124 | BSL-878 | 13 | Proctor Park Behavioral Health | 2025-10-01 | 2025-10-15 | 2025-10-16 | 1699.5 |
| 4125 | BSL-879 | 10 | Sauquoit Creek Eye Associates | 2025-10-01 | 2025-10-15 | 2025-10-16 | 435 |
| 4126 | BSL-880 | 18 | St. Brendan's Hospital | 2025-10-01 | 2025-10-15 | 2025-10-16 | 3934.5 |
| 4127 | BSL-881 | 5 | Tri-Valley Legal Assistance | 2025-10-01 | 2025-10-15 | 2025-10-16 | 509.6 |
| 4128 | BSL-882 | 2 | Upper Mohawk Community Health | 2025-10-01 | 2025-10-15 | 2025-10-16 | 2245 |
| 4129 | BSL-883 | 12 | Whitesboro Road Dental Group | 2025-10-01 | 2025-10-15 | 2025-10-16 | 440 |
| 4130 | BSL-884 | 8 | Burrstone Orthopedics | 2025-10-16 | 2025-10-31 | 2025-11-03 | 956 |
| 4131 | BSL-885 | 11 | Canal Corridor Workforce Partners | 2025-10-16 | 2025-10-31 | 2025-11-03 | 988 |
| 4132 | BSL-886 | 7 | Cornhill Pediatrics | 2025-10-16 | 2025-10-31 | 2025-11-03 | 1317 |

… (123 more rows in the original file)

**Table: invoice\_lines** (2,026 rows)

| line\_id | invoice\_id | job\_id | descr | minutes | rate | amount | due\_amount | due\_reason | corrects\_line\_id |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4118 | 48248 | 2025-10-01 13:18 Karen OPI BSO-BURR BO-54116 | 45 | 60 | 45 |   |   |   |
| 2 | 4118 | 48226 | 2025-10-02 09:20 Pashto ONS BSO-BURR BO-82367 | 135 | 88 | 198 |   |   |   |
| 3 | 4118 | 48306 | 2025-10-03 11:30 Burmese ONS BSO-BURR BO-77907 | 135 | 72 | 162 |   |   |   |
| 4 | 4118 | 48269 | 2025-10-06 13:20 Kinyarwanda ONS BSO-BURR BO-26325 | 105 | 88 | 154 |   |   |   |
| 5 | 4118 | 48278 | 2025-10-07 10:20 Vietnamese ONS BSO-BURR BO-17272 | 90 | 72 | 108 |   |   |   |
| 6 | 4118 | 48297 | 2025-10-07 13:00 ASL VRI BSO-BURR BO-74365 | 45 | 84 | 63 |   |   |   |
| 7 | 4118 | 48327 | 2025-10-08 13:20 Dari VRI BSO-BURR BO-49365 | 45 | 60 | 45 | 30 | 45 min billed, 30 due |   |
| 8 | 4118 | 48347 | 2025-10-09 11:15 Spanish VRI BSO-BURR BO-35406 | 30 | 52 | 26 |   |   |   |
| 9 | 4118 | 48387 | 2025-10-14 16:00 Russian ONS BSO-BURR BO-12064 | 165 | 72 | 198 | 180 | 165 min billed, 150 due |   |
| 10 | 4118 | 48281 | 2025-10-15 09:02 Pashto OPI BSO-BURR BO-91989 | 45 | 60 | 45 |   |   |   |
| 11 | 4119 | 48240 | 2025-10-01 14:45 Swahili ONS CWP-ELIZ | 120 | 72 | 144 |   |   |   |
| 12 | 4119 | 48354 | 2025-10-07 15:20 Dari ONS CWP-ELIZ | 90 | 72 | 108 |   |   |   |
| 13 | 4119 | 48373 | 2025-10-14 14:30 Swahili ONS CWP-ELIZ | 60 | 72 | 72 |   |   |   |
| 14 | 4119 | 48427 | 2025-10-15 15:00 Somali ONS CWP-ELIZ | 120 | 72 | 144 |   |   |   |
| 15 | 4120 | 48259 | 2025-10-01 14:30 Vietnamese ONS CHP-JAMES CP59111 | 165 | 72 | 198 | 180 | 165 min billed, 150 due |   |

… (2,011 more rows in the original file)

**Table: payments** (110 rows)

| payment\_id | invoice\_id | paid\_on | amount | ref |
|---|---|---|---|---|
| 1 | 4118 | 2025-12-08 | 1044 | ck 39048 |
| 2 | 4119 | 2025-11-17 | 468 | ck 25350 |
| 3 | 4120 | 2025-11-24 | 588 | ACH |
| 4 | 4121 | 2025-11-12 | 1250 | ck 48010 |
| 5 | 4122 | 2025-11-21 | 954 | ck 41099 |
| 6 | 4123 | 2025-11-20 | 730 | ck 35127 |
| 7 | 4124 | 2025-11-18 | 1020 | ck 30693 |
| 8 | 4124 | 2025-12-02 | 679.5 | ACH |
| 9 | 4125 | 2025-11-12 | 435 | ACH |
| 10 | 4126 | 2025-11-28 | 3934.5 | ck 5828 |
| 11 | 4127 | 2025-11-17 | 509.6 | ACH |
| 12 | 4128 | 2025-11-28 | 1347 | ACH |
| 13 | 4128 | 2025-12-12 | 898 | ck 15765 |
| 14 | 4129 | 2025-12-04 | 440 | ACH |
| 15 | 4130 | 2025-12-09 | 956 | ACH |

… (95 more rows in the original file)

## HOW\_TO\_RUN.txt

[Open the file](output/HOW_TO_RUN.txt) · text, 4 KB

```
HOW TO RUN THE DISPATCH PATCH
=============================

SUNDAY NIGHT, MARCH 22 (Ed). About ten minutes. Finish before 1:00 a.m., when
the backup drive runs. The nightly sync follows at 2:05 and must find the new script.

1. Everyone out of Dispatch Desk, Roger's laptop included. Close DB Browser too.

2. Go to the folder the two scripts run from now. Rename the old ones to
   run_invoices.old and sync_customers.old. Copy in the four .py files:
   patch_dispatch.py, run_invoices.py, sync_customers.py, test_dispatch.py.

3. Open a command prompt in that folder and type:

       python patch_dispatch.py C:\BSL\data\dispatch.db

   It makes a backup next to the database first, then takes a few seconds.
   Wait for:  DONE. All checks passed. The patch is in.
   (To see what it would do without changing anything, add --dry-run.
   You can do that any evening this week.)

4. Type:

       python test_dispatch.py C:\BSL\data\dispatch.db

   Wait for:  ALL PASSED.  It only works on copies, never on the live file.

5. Open Desk and look. I could not run Desk itself, so please do not skip this.
     Preview, from March 1 ... St. Brendan's has 68 lines for March 1-15, not a handful
     Unbilled ................ has rows
     Open A/R ................ BSL-888 shows 255.00 and BSL-913 shows 560.00
                               (unless they have been paid since)
     Any February job ........ add a word to the note and save: it saves
                               change its end time and save: it is refused
   The 68 can be a little different if March jobs change this week.


IF IT GOES WRONG

  It says STOPPED ............. Nothing was changed. Keep the message for me.
                                Leave the new sync script in place. Do not run
                                the March invoices.
  It says DONE, but Desk or
  the tests look wrong ........ Same night only: close Desk. Rename dispatch.db to
                                dispatch_bad.db. Rename the backup (its name starts
                                dispatch.db.before-patch-) to dispatch.db.
                                Keep the new sync script. Do not run the invoices.
  People have worked in it
  since ....................... Do not put the backup back. Their work would be lost.

  Running the patch twice is harmless. The second time it says there is nothing to do.


MONDAY, MARCH 23 (Jennifer)

1. Everyone out of Desk for a minute. Make a copy of dispatch.db.
2. python run_invoices.py C:\BSL\data\dispatch.db 2026-03-01 2026-03-15 2026-03-23
3. Compare with March_1-15_invoices.xlsx. A difference should trace to a job that
   changed after 6:00 p.m. on March 17.
4. Wrong, and nothing sent yet? Put the copy from step 1 back.
5. Type in the translation lines as usual, then send.
   Harbor Point's is a credit. Enter it in QuickBooks as a credit.


FROM NOW ON (Jennifer, in DB Browser)

- New customer. The sync adds it with default terms. Key in its terms from the
  signed schedule, then its schedule number in customers.schedule_no. Until
  schedule_no is filled in, the invoice run holds that customer and says so.

- Late timesheet for a job already invoiced. Desk now refuses the change (ticket 41).
  Sophia puts the real times in the note. Jennifer finds the job's original line in
  invoice_lines, puts the right dollar amount in due_amount and a few words in
  due_reason. The next run bills or credits the difference.

- A customer's terms change. The database holds one set of terms per customer. Run
  the last invoice under the old terms before keying in new ones.

- Rates run out June 30 (St. Brendan's, Deerfield Valley) and December 31 (Proctor
  Park). Jobs after that have no price until new rates are keyed in. The invoice
  run lists them. It no longer falls back to the standard card.

- The holidays table stops at Memorial Day, May 25, 2026. Add July 4 and the rest,
  or the after-hours premium will be missed on those days.

- Visits too old to bill stay on the Unbilled screen (36 of them after Monday).
  The invoice run skips them and says how many.
```

## March\_1-15\_invoices.xlsx

[Open the file](output/March_1-15_invoices.xlsx) · Excel workbook, 90 KB

**Sheet: Totals**

| March 1-15, 2026 invoices |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dated March 23, 2026. Run in the March 17 copy of the database. Amounts in dollars; a minus is a credit. These will move if jobs are edited before Sunday night. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | March 1-15 visits |   | Earlier visits never billed |   | Increases on old invoices |   | Credits on old invoices |   |   | Customer account |   |   |
| Invoice | Customer | Visits | \$ | Visits | \$ | Lines | \$ | Lines | \$ | INVOICE TOTAL | Owed before this invoice | Owed after it | Too old to bill (not on the invoice) |
| BSL-997 | Burrstone Orthopedics | 4 | 624 | 0 | 0 | 1 | 46 | 19 | -516 | 154 | 664 | 818 | 153 |
| BSL-998 | Canal Corridor Workforce Partners | 0 | 0 | 3 | 400 | 0 | 0 | 6 | -236 | 164 | 973 | 1137 | 0 |
| BSL-999 | Cornhill Pediatrics | 12 | 2099 | 4 | 360 | 0 | 0 | 14 | -399 | 2060 | 1766 | 3826 | 0 |
| BSL-1000 | Deerfield Valley Central School District | 11 | 1024 | 7 | 598 | 0 | 0 | 23 | -664 | 958 | 1720 | 2678 | 0 |
| BSL-1001 | Harbor Point Physical Therapy | 8 | 1129 | 1 | 72 | 0 | 0 | 24 | -2070 | -869 | 3234 | 2365 | 0 |
| BSL-1002 | Kernan Family Health | 9 | 1134 | 26 | 2576 | 9 | 164 | 25 | -429 | 3445 | 1930 | 5375 | 0 |
| BSL-1003 | Mohawk Terrace Nursing &amp; Rehabilitation | 7 | 1229 | 2 | 1026 | 2 | 130 | 14 | -577.5 | 1807.5 | 1486 | 3293.5 | 0 |
| BSL-1004 | Proctor Park Behavioral Health | 13 | 3372 | 0 | 0 | 20 | 967.5 | 25 | -396 | 3943.5 | 2810.25 | 6753.75 | 5154 |
| BSL-1005 | Sauquoit Creek Eye Associates | 4 | 490 | 2 | 104 | 0 | 0 | 11 | -480 | 114 | 1404 | 1518 | 0 |
| BSL-1006 | St. Brendan's Hospital | 68 | 8661 | 17 | 1601.5 | 50 | 2032.75 | 57 | -1104.25 | 11191 | 8325.5 | 19516.5 | 1670.5 |
| BSL-1007 | Tri-Valley Legal Assistance | 12 | 1472.8 | 1 | 122.4 | 0 | 0 | 8 | -190.8 | 1404.4 | 1804 | 3208.4 | 0 |
| BSL-1008 | Upper Mohawk Community Health | 25 | 1981.5 | 0 | 0 | 0 | 0 | 55 | -1307 | 674.5 | 5869.75 | 6544.25 | 70 |
| BSL-1009 | Whitesboro Road Dental Group | 5 | 601 | 1 | 80 | 0 | 0 | 7 | -311 | 370 | 1270 | 1640 | 0 |
|   | All customers | 178 | 23817.3 | 64 | 6939.9 | 82 | 3340.25 | 288 | -8680.55 | 25416.9 | 33256.5 | 58673.4 | 7047.5 |
| Harbor Point's invoice is a credit. QuickBooks may want it entered as a credit memo. It covers part of the older invoices Harbor Point still has open. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Document translation for March 1-15 is not here. Jennifer types those lines in after the run, as always. The seven already billed are unchanged. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Owed before: past invoices less payments through March 16. Invoice BSL-912 (\$7.00 open) is counted under Kernan, where it belongs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Too old to bill: the customer's own schedule bars it (60 or 90 days from the visit to March 23). Listed on its own sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Job by job**

| March 1-15 invoices, job by job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every line on the thirteen invoices. Patient numbers are left out on purpose; look a job up by its number. Dollar columns add up to the Totals sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Customer | Kind of line | Job | Starts | Ends | Language | Type | Site | Status | Minutes worked | Minutes billed | Rate per hour | After-hours premium | Right price | Billed before |
| BSL-997 | Burrstone Orthopedics | March 1-15 visit | 49794 | 2026-03-03 10:45 | 2026-03-03 13:00 | Dari | On-site | BSO-BURR | Late cancel | 135 | 60 | 76 | 0 | 76 | 0 |
| BSL-997 | Burrstone Orthopedics | March 1-15 visit | 49868 | 2026-03-03 15:20 | 2026-03-03 18:10 | Swahili | On-site | BSO-BURR | Done | 170 | 180 | 76 | 0 | 228 | 0 |
| BSL-997 | Burrstone Orthopedics | March 1-15 visit | 49675 | 2026-03-09 11:00 | 2026-03-09 12:00 | Karen | On-site | BSO-BURR | Done | 60 | 60 | 92 | 0 | 92 | 0 |
| BSL-997 | Burrstone Orthopedics | March 1-15 visit | 49908 | 2026-03-12 13:30 | 2026-03-12 16:30 | Somali | On-site | BSO-BURR | Done | 180 | 180 | 76 | 0 | 228 | 0 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48327 | 2025-10-08 13:20 | 2025-10-08 13:50 | Dari | Video | BSO-BURR | Done | 30 | 30 | 60 | 0 | 30 | 45 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48387 | 2025-10-14 16:00 | 2025-10-14 18:30 | Russian | On-site | BSO-BURR | Done | 150 | 150 | 72 | 0 | 180 | 198 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48464 | 2025-10-21 08:30 | 2025-10-21 09:30 | Nepali | On-site | BSO-BURR | Done | 60 | 60 | 72 | 0 | 72 | 90 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48451 | 2025-10-21 09:15 | 2025-10-21 10:30 | Spanish | On-site | BSO-BURR | Done | 75 | 75 | 64 | 0 | 80 | 96 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48587 | 2025-10-31 15:10 | 2025-10-31 17:10 | Karen | On-site | BSO-BURR | Done | 120 | 120 | 88 | 0 | 176 | 198 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48532 | 2025-11-05 09:15 | 2025-11-05 10:15 | Spanish | On-site | BSO-BURR | Done | 60 | 60 | 64 | 0 | 64 | 80 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48810 | 2025-11-25 10:00 | 2025-11-25 11:00 | Burmese | On-site | BSO-BURR | Done | 60 | 60 | 72 | 0 | 72 | 90 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48903 | 2025-12-03 16:30 | 2025-12-03 19:30 | Spanish | On-site | BSO-BURR | Done | 180 | 0 | 64 | 0 | 0 | 192 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48955 | 2025-12-12 14:30 | 2025-12-12 16:30 | Karen | On-site | BSO-BURR | Done | 120 | 120 | 88 | 0 | 176 | 198 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48825 | 2025-12-18 16:20 | 2025-12-18 16:50 | Spanish | Phone | BSO-BURR | Done | 30 | 30 | 44 | 0 | 22 | 33 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 48845 | 2025-12-19 08:20 | 2025-12-19 09:20 | ASL | On-site | BSO-BURR | Done | 60 | 60 | 100 | 0 | 100 | 125 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49048 | 2025-12-22 14:15 | 2025-12-22 15:30 | Spanish | On-site | BSO-BURR | Done | 75 | 75 | 64 | 0 | 80 | 96 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49133 | 2025-12-30 09:15 | 2025-12-30 10:30 | Burmese | On-site | BSO-BURR | Done | 75 | 75 | 72 | 0 | 90 | 108 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49147 | 2026-01-07 13:00 | 2026-01-07 13:30 | Bosnian | Phone | BSO-BURR | Done | 30 | 30 | 52 | 0 | 26 | 39 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49333 | 2026-01-13 10:00 | 2026-01-13 12:30 | Nepali | On-site | BSO-BURR | Done | 150 | 150 | 76 | 0 | 190 | 209 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49328 | 2026-02-02 10:10 | 2026-02-02 11:25 | Burmese | On-site | BSO-BURR | Done | 75 | 75 | 76 | 0 | 95 | 114 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49569 | 2026-02-09 10:00 | 2026-02-09 12:30 | Burmese | On-site | BSO-BURR | Done | 150 | 150 | 76 | 0 | 190 | 209 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49407 | 2026-02-13 09:00 | 2026-02-13 09:30 | Vietnamese | Video | BSO-BURR | Done | 30 | 30 | 64 | 0 | 32 | 48 |
| BSL-997 | Burrstone Orthopedics | Credit on an old invoice | 49707 | 2026-02-17 13:00 | 2026-02-17 14:00 | Karen | On-site | BSO-BURR | Done | 60 | 60 | 92 | 0 | 92 | 115 |
| BSL-997 | Burrstone Orthopedics | Increase on an old invoice | 49662 | 2026-02-27 08:15 | 2026-02-27 10:55 | Pashto | On-site | BSO-BURR | Done | 160 | 165 | 92 | 0 | 253 | 207 |
| BSL-998 | Canal Corridor Workforce Partners | Earlier visit, never billed | 49175 | 2025-12-31 08:00 | 2025-12-31 10:00 | Spanish | On-site | CWP-ELIZ | Done | 120 | 120 | 64 | 0 | 128 | 0 |
| BSL-998 | Canal Corridor Workforce Partners | Earlier visit, never billed | 49170 | 2025-12-31 09:00 | 2025-12-31 11:00 | Swahili | On-site | CWP-ELIZ | Done | 120 | 120 | 72 | 0 | 144 | 0 |
| BSL-998 | Canal Corridor Workforce Partners | Earlier visit, never billed | 48964 | 2025-12-31 16:20 | 2025-12-31 18:20 | Spanish | On-site | CWP-ELIZ | Done | 120 | 120 | 64 | 0 | 128 | 0 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 48261 | 2025-10-17 08:30 | 2025-10-17 10:30 | ASL | On-site | CWP-ELIZ | Done | 120 | 120 | 100 | 0 | 200 | 250 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 48425 | 2025-10-20 16:00 | 2025-10-20 18:30 | Bosnian | On-site | CWP-ELIZ | Done | 150 | 150 | 72 | 0 | 180 | 216 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 48331 | 2025-10-27 08:30 | 2025-10-27 09:30 | Somali | On-site | CWP-ELIZ | Done | 60 | 60 | 72 | 0 | 72 | 108 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 49267 | 2026-01-07 11:15 | 2026-01-07 13:15 | Burmese | On-site | CWP-ELIZ | Done | 120 | 120 | 76 | 0 | 152 | 190 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 49457 | 2026-01-30 08:20 | 2026-01-30 09:20 | Russian | On-site | CWP-ELIZ | Done | 60 | 60 | 76 | 0 | 76 | 114 |
| BSL-998 | Canal Corridor Workforce Partners | Credit on an old invoice | 49709 | 2026-02-20 14:30 | 2026-02-20 15:30 | Arabic | On-site | CWP-ELIZ | Done | 60 | 60 | 76 | 0 | 76 | 114 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49850 | 2026-03-02 15:30 | 2026-03-02 17:30 | Karen | On-site | CHP-JAMES | Done | 120 | 120 | 92 | 0 | 184 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49848 | 2026-03-04 08:00 | 2026-03-04 11:00 | Karen | On-site | CHP-JAMES | Done | 180 | 180 | 92 | 0 | 276 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49588 | 2026-03-04 10:00 | 2026-03-04 11:45 | Spanish | On-site | CHP-JAMES | Done | 105 | 105 | 68 | 0 | 119 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49679 | 2026-03-04 10:00 | 2026-03-04 11:15 | Karen | On-site | CHP-JAMES | Done | 75 | 75 | 92 | 0 | 115 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49598 | 2026-03-04 10:20 | 2026-03-04 11:40 | Karen | On-site | CHP-JAMES | Done | 80 | 90 | 92 | 0 | 138 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49877 | 2026-03-06 10:00 | 2026-03-06 13:00 | Somali | On-site | CHP-JAMES | Done | 180 | 180 | 76 | 0 | 228 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49929 | 2026-03-10 16:00 | 2026-03-10 18:50 | Arabic | On-site | CHP-JAMES | Done | 170 | 180 | 76 | 0 | 228 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 50018 | 2026-03-12 11:15 | 2026-03-12 13:15 | Burmese | On-site | CHP-JAMES | Done | 120 | 120 | 76 | 0 | 152 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 50007 | 2026-03-12 14:30 | 2026-03-12 17:30 | Burmese | On-site | CHP-JAMES | Done | 180 | 180 | 76 | 0 | 228 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49820 | 2026-03-13 08:20 | 2026-03-13 10:20 | Kinyarwanda | On-site | CHP-JAMES | Done | 120 | 120 | 92 | 0 | 184 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 49940 | 2026-03-13 09:45 | 2026-03-13 12:00 | Burmese | On-site | CHP-JAMES | Done | 135 | 135 | 76 | 0 | 171 | 0 |
| BSL-999 | Cornhill Pediatrics | March 1-15 visit | 50031 | 2026-03-13 14:00 | 2026-03-13 14:50 | Vietnamese | On-site | CHP-JAMES | Done | 50 | 60 | 76 | 0 | 76 | 0 |
| BSL-999 | Cornhill Pediatrics | Earlier visit, never billed | 49168 | 2025-12-31 09:30 | 2025-12-31 10:30 | Burmese | On-site | CHP-JAMES | Done | 60 | 60 | 72 | 0 | 72 | 0 |
| BSL-999 | Cornhill Pediatrics | Earlier visit, never billed | 49145 | 2025-12-31 11:10 | 2025-12-31 12:00 | Arabic | On-site | CHP-JAMES | Done | 50 | 60 | 72 | 0 | 72 | 0 |
| BSL-999 | Cornhill Pediatrics | Earlier visit, never billed | 49196 | 2025-12-31 15:15 | 2025-12-31 17:00 | Russian | On-site | CHP-JAMES | Done | 105 | 105 | 72 | 0 | 126 | 0 |
| BSL-999 | Cornhill Pediatrics | Earlier visit, never billed | 49206 | 2025-12-31 15:45 | 2025-12-31 16:50 | Swahili | On-site | CHP-JAMES | Done | 65 | 75 | 72 | 0 | 90 | 0 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48259 | 2025-10-01 14:30 | 2025-10-01 17:00 | Vietnamese | On-site | CHP-JAMES | Done | 150 | 150 | 72 | 0 | 180 | 198 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48285 | 2025-10-16 14:20 | 2025-10-16 15:10 | Maay Maay | On-site | CHP-JAMES | Done | 50 | 0 | 88 | 0 | 0 | 88 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48403 | 2025-10-20 10:30 | 2025-10-20 12:30 | Spanish | On-site | CHP-JAMES | Done | 120 | 120 | 64 | 0 | 128 | 144 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48338 | 2025-10-27 10:10 | 2025-10-27 10:40 | Somali | Video | CHP-JAMES | Done | 30 | 30 | 60 | 0 | 30 | 45 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48541 | 2025-10-27 11:20 | 2025-10-27 13:20 | Spanish | On-site | CHP-JAMES | Done | 120 | 120 | 64 | 0 | 128 | 144 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48592 | 2025-10-30 13:30 | 2025-10-30 15:30 | Karen | On-site | CHP-JAMES | Done | 120 | 120 | 88 | 0 | 176 | 198 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48467 | 2025-11-04 09:00 | 2025-11-04 11:00 | Maay Maay | On-site | CHP-JAMES | Done | 120 | 120 | 88 | 0 | 176 | 198 |
| BSL-999 | Cornhill Pediatrics | Credit on an old invoice | 48609 | 2025-11-07 08:30 | 2025-11-07 09:30 | Karen | On-site | CHP-JAMES | Done | 60 | 60 | 88 | 0 | 88 | 110 |

… (555 more rows and more columns in the original file)

**Sheet: Too old to bill**

| Too old to bill |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Work we did but can no longer charge for, as of an invoice dated March 23, 2026. None of this is on the invoices. |   |   |   |   |   |   |   |   |   |
| Customer | Job | Starts | Days old | Limit | Right price | Billed before | Not billed | What it is | Cause |
| Burrstone Orthopedics | 49105 | 2025-12-31 08:30 | 82 | 60 | 108 | 0 | 108 | Visit never billed | Last day of a rate |
| Burrstone Orthopedics | 49169 | 2025-12-31 10:00 | 82 | 60 | 45 | 0 | 45 | Visit never billed | Last day of a rate |
| Proctor Park Behavioral Health | 48542 | 2025-11-01 08:30 | 142 | 60 | 42 | 0 | 42 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48558 | 2025-11-05 15:00 | 138 | 60 | 24 | 0 | 24 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48391 | 2025-11-06 05:20 | 137 | 60 | 225 | 0 | 225 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48653 | 2025-11-06 09:45 | 137 | 60 | 168 | 0 | 168 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48664 | 2025-11-07 14:10 | 136 | 60 | 136 | 0 | 136 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48671 | 2025-11-08 08:45 | 135 | 60 | 204 | 0 | 204 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48498 | 2025-11-10 09:45 | 133 | 60 | 120 | 0 | 120 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48571 | 2025-11-11 18:00 | 132 | 60 | 229.5 | 0 | 229.5 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48634 | 2025-11-17 09:00 | 126 | 60 | 120 | 0 | 120 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48656 | 2025-11-17 15:00 | 126 | 60 | 136 | 0 | 136 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48574 | 2025-11-17 20:10 | 126 | 60 | 204 | 0 | 204 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48669 | 2025-11-18 09:30 | 125 | 60 | 136 | 0 | 136 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48620 | 2025-11-24 14:10 | 119 | 60 | 192 | 0 | 192 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48683 | 2025-11-26 10:30 | 117 | 60 | 204 | 0 | 204 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48642 | 2025-11-28 16:10 | 115 | 60 | 28 | 0 | 28 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 48684 | 2025-12-05 10:00 | 108 | 60 | 168 | 0 | 168 | Visit never billed | Sync cut job off from its customer |
| Proctor Park Behavioral Health | 49122 | 2025-12-31 15:00 | 82 | 60 | 136 | 0 | 136 | Visit never billed | Last day of a rate |
| Proctor Park Behavioral Health | 49054 | 2025-12-31 19:15 | 82 | 60 | 252 | 0 | 252 | Visit never billed | Last day of a rate |
| Proctor Park Behavioral Health | 49107 | 2025-12-31 19:30 | 82 | 60 | 378 | 0 | 378 | Visit never billed | Last day of a rate |
| Proctor Park Behavioral Health | 48746 | 2025-11-19 09:00 | 124 | 60 | 120 | 96 | 24 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48794 | 2025-11-20 09:10 | 123 | 60 | 136 | 126 | 10 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48789 | 2025-11-21 20:45 | 122 | 60 | 180 | 80 | 100 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48804 | 2025-11-25 11:30 | 118 | 60 | 136 | 108 | 28 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48837 | 2025-11-26 10:45 | 117 | 60 | 120 | 80 | 40 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48850 | 2025-11-26 20:00 | 117 | 60 | 204 | 135 | 69 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48802 | 2025-11-27 13:45 | 116 | 60 | 252 | 137.5 | 114.5 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 48723 | 2025-11-30 19:05 | 113 | 60 | 49.5 | 45 | 4.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48815 | 2025-12-02 06:00 | 111 | 60 | 204 | 90 | 114 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48717 | 2025-12-04 18:00 | 109 | 60 | 252 | 110 | 142 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48948 | 2025-12-06 06:30 | 107 | 60 | 270 | 240 | 30 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48820 | 2025-12-08 05:15 | 105 | 60 | 204 | 112.5 | 91.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48876 | 2025-12-10 06:15 | 103 | 60 | 54 | 48.75 | 5.25 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48744 | 2025-12-10 10:00 | 103 | 60 | 120 | 96 | 24 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 48995 | 2025-12-10 10:15 | 103 | 60 | 120 | 80 | 40 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49046 | 2025-12-16 05:45 | 97 | 60 | 63 | 56.25 | 6.75 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48834 | 2025-12-17 10:15 | 96 | 60 | 120 | 64 | 56 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49071 | 2025-12-17 13:00 | 96 | 60 | 120 | 96 | 24 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49065 | 2025-12-17 19:00 | 96 | 60 | 255 | 247.5 | 7.5 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 49074 | 2025-12-17 20:30 | 96 | 60 | 76.5 | 67.5 | 9 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49056 | 2025-12-18 13:20 | 95 | 60 | 136 | 108 | 28 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 49100 | 2025-12-21 10:30 | 92 | 60 | 252 | 192.5 | 59.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49131 | 2025-12-26 18:00 | 87 | 60 | 202.5 | 180 | 22.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 48907 | 2025-12-27 14:20 | 86 | 60 | 180 | 120 | 60 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 49251 | 2026-01-04 21:20 | 78 | 60 | 216 | 142.5 | 73.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49068 | 2026-01-06 10:00 | 76 | 60 | 144 | 114 | 30 | Increase on an old invoice | Sync wiped billing terms and rates; Rounding |
| Proctor Park Behavioral Health | 49200 | 2026-01-06 10:20 | 76 | 60 | 144 | 76 | 68 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49230 | 2026-01-06 21:00 | 76 | 60 | 33 | 30 | 3 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49139 | 2026-01-07 14:45 | 75 | 60 | 128 | 85 | 43 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49207 | 2026-01-09 09:45 | 73 | 60 | 128 | 68 | 60 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49313 | 2026-01-11 13:20 | 71 | 60 | 216 | 95 | 121 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49083 | 2026-01-12 08:30 | 70 | 60 | 144 | 95 | 49 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49135 | 2026-01-12 08:45 | 70 | 60 | 144 | 76 | 68 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49184 | 2026-01-12 19:45 | 70 | 60 | 58.5 | 52.5 | 6 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49081 | 2026-01-14 06:30 | 68 | 60 | 192 | 127.5 | 64.5 | Increase on an old invoice | Sync wiped billing terms and rates |
| Proctor Park Behavioral Health | 49319 | 2026-01-16 14:47 | 66 | 60 | 22 | 12 | 10 | Increase on an old invoice | Sync wiped billing terms and rates |

… (23 more rows in the original file)

**Sheet: Back-to-back visits**

| St. Brendan's back-to-back visits, March 1-15 (Amendment 2) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same interpreter, same site, same day, 30 minutes or less between on-site visits. Worked time is added, rounded up once, with one two-hour minimum. |   |   |   |   |   |   |   |   |   |   |   |   |
| Engagement | Job | Dept | Interpreter | Language | Starts | Ends | Minutes worked | Minutes billed | Rate per hour | Premium | Price if billed alone | Price billed |
| 1 | 49769 | Pre-Op | I-003 | Spanish | 2026-03-02 09:00 | 2026-03-02 09:45 | 45 | 120 | 56 | 0 | 112 | 112 |
| 1 | 49837 | Radiology | I-003 | Spanish | 2026-03-02 10:00 | 2026-03-02 10:50 | 50 | 0 | 56 | 0 | 112 | 0 |
| 2 | 49846 | Radiology | I-022 | Karen | 2026-03-03 13:00 | 2026-03-03 13:40 | 40 | 120 | 80 | 0 | 160 | 160 |
| 2 | 49822 | Med-Surg | I-022 | Karen | 2026-03-03 14:10 | 2026-03-03 14:55 | 45 | 0 | 80 | 0 | 160 | 0 |
| 3 | 49825 | Pre-Op | I-017 | Nepali | 2026-03-04 08:30 | 2026-03-04 09:20 | 50 | 135 | 64 | 0 | 128 | 144 |
| 3 | 49787 | Radiology | I-017 | Nepali | 2026-03-04 09:45 | 2026-03-04 10:25 | 40 | 0 | 64 | 0 | 128 | 0 |
| 3 | 49854 | Med-Surg | I-017 | Nepali | 2026-03-04 10:50 | 2026-03-04 11:35 | 45 | 0 | 64 | 0 | 128 | 0 |
| 4 | 49797 | Med-Surg | I-005 | Spanish | 2026-03-05 16:50 | 2026-03-05 17:45 | 55 | 135 | 56 | 0 | 112 | 126 |
| 4 | 49823 | ED | I-005 | Spanish | 2026-03-05 18:05 | 2026-03-05 19:20 | 75 | 0 | 56 | 0 | 168 | 0 |
| 5 | 49936 | Radiology | I-022 | Burmese | 2026-03-11 13:00 | 2026-03-11 13:50 | 50 | 135 | 64 | 0 | 128 | 144 |
| 5 | 49899 | Med-Surg | I-022 | Karen | 2026-03-11 14:05 | 2026-03-11 15:25 | 80 | 0 | 64 | 0 | 160 | 0 |
| 6 | 49912 | Pre-Op | I-001 | Spanish | 2026-03-12 08:00 | 2026-03-12 09:10 | 70 | 180 | 56 | 0 | 112 | 168 |
| 6 | 49967 | Med-Surg | I-001 | Spanish | 2026-03-12 09:20 | 2026-03-12 10:15 | 55 | 0 | 56 | 0 | 112 | 0 |
| 6 | 49900 | Radiology | I-001 | Spanish | 2026-03-12 10:45 | 2026-03-12 11:30 | 45 | 0 | 56 | 0 | 112 | 0 |
| 7 | 49924 | Pre-Op | I-025 | Pashto | 2026-03-13 06:20 | 2026-03-13 07:05 | 45 | 120 | 80 | 0.5 | 240 | 240 |
| 7 | 49988 | Med-Surg | I-025 | Pashto | 2026-03-13 07:20 | 2026-03-13 08:30 | 70 | 0 | 80 | 0.5 | 160 | 0 |
| Total |   |   |   |   |   |   |   |   |   |   | 2232 | 1094 |
| Looked at and kept apart: March 6, jobs 49821 and 49872 (31 minutes apart); March 9, 49847 and 49873 (different sites); March 10, 49864 and 49865 (40 minutes apart, with a late cancel between); March 13, 49937 (a video call). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What caused it**

| What caused the past errors |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One row per cause. A line with two causes is counted under the first, so the dollars are not counted twice. |   |   |   |   |   |   |   |
| Cause | In plain words | Lines charged too much | \$ to credit | Lines charged too little or missed | \$ short | ... of that, billed now | ... of that, too old to bill |
| Sync cut job off from its customer | When QuickBooks sent a changed customer, the nightly sync deleted the customer and added it again under a new number. Jobs booked under the old number dropped out of billing. | 0 | 0 | 79 | 8368.5 | 4553.5 | 3815 |
| Sync wiped billing terms and rates | The same replacement put the customer back on default minimums, increments, premiums and the standard rate card. Some of these lines also had the rounding error. | 82 | -1351.25 | 119 | 5215.75 | 3164.25 | 2051.5 |
| Last day of a rate | A rate was not applied on its own last day. December 31 visits got no price and were skipped; Upper Mohawk's October 31 visits got the standard card. | 6 | -50 | 21 | 3305.4 | 2386.4 | 919 |
| Clock change | Overnight visits through the November clock change were an hour longer than start and end times suggest. | 0 | 0 | 4 | 370 | 108 | 262 |
| Timesheet corrected after billing | The job was corrected in Desk, but the invoice had already gone. | 1 | -34 | 2 | 68 | 68 | 0 |
| Rounding | Visits that ended exactly on a quarter hour (or other increment) were sometimes pushed up to the next one. | 168 | -3243.3 | 0 | 0 | 0 | 0 |
| Kernan number reused for Harbor Point | Kernan was closed and reopened in December. Harbor Point was given Kernan's old number in between, and 17 Kernan visits with it. | 17 | -1939 | 0 | 0 | 0 | 0 |
| Note edited in Desk after billing | Saving a note in Desk unhooked the job from its invoice, so the next run billed it again. | 14 | -2063 | 0 | 0 | 0 | 0 |
| Total |   | 288 | -8680.55 | 225 | 17327.7 | 10280.1 | 7047.5 |

**Sheet: Assumptions**

| What was assumed |   |
|---|---|
|   | Assumption |
| 1 | The signed schedules decide every price. Where the database disagreed, the schedule won. |
| 2 | Days old are counted from the date of the visit to the invoice date, March 23, 2026. Day 60 (January 22) can still be billed; day 61 cannot. For 90-day customers the last day is December 23. |
| 3 | Credits are given in full. Where a job was billed twice, the second bill is credited whole, even if the first was too low and too old to raise. |
| 4 | A job that was both over- and undercharged in different ways is corrected by the net difference, because it was one charge. |
| 5 | Overnight visits through a clock change are billed for real hours: November 1-2 is one hour longer than the clock times, March 7-8 one hour shorter. |
| 6 | For back-to-back visits the first line carries the price and the others show 0.00, so every visit is on the invoice and nothing is split. |
| 7 | The 17 Kernan visits on Harbor Point's invoices are credited to Harbor Point and billed to Kernan at Kernan's rates. Kernan's schedule has no time limit. The credit lines give no site or patient number. |
| 8 | Cancelled (CXL) jobs were taken as they stand. Eleven of them were last edited less than 24 hours before the visit, which can mean a late cancel. Their status says cancelled in time, so they are not billed. |
| 9 | Tonight's customer file (Upper Mohawk, Floyd Avenue, Sauquoit) is not in this copy. It changes no amount here. |
| 10 | Finished jobs dated March 16 and 17 wait for the next run. The 36 visits too old to bill stay on the Unbilled screen; nothing has been written off. |

## Memo\_to\_Greg.docx

[Open the file](output/Memo_to_Greg.docx) · Word document, 40 KB

**MEMO**

**To:** Greg Abebe **From:** Database desk **Copy:** Edward Carroll **Date:** March 17, 2026  
**Re:** The dispatch database: what went wrong, what it comes to, what you need to decide

The March 1-15 invoices come to **\$25,416.90** across all thirteen customers, and they settle every billing error I found back to October 1. March work is \$23,817.30 of that. We add \$10,280.15 we had missed or undercharged and give back \$8,680.55 we had overcharged. A further **\$7,047.50** is too old to bill under the customers’ own schedules, so it is lost.

The repair is tested on a copy. Ed puts it in on Sunday night, March 22, so until then nothing has changed. The totals will move a little if jobs are edited this week.

#### What you need to decide

1.  **Kernan’s patient numbers went to Harbor Point. Please deal with this one first.** In December the system mixed up the two customers. Seventeen Kernan visits, with Kernan’s patient record numbers, were printed on Harbor Point’s invoices BSL-924 and BSL-936. No names were on them. We have a Business Associate Agreement with Kernan, and it probably requires us to tell them. I have not seen the agreement. Have your lawyer read it this week, because a notice deadline may already be running, and ask what to request of Harbor Point.

2.  **Let the \$7,047.50 go?** It is Proctor Park \$5,154.00, St. Brendan’s \$1,670.50, Burrstone \$153.00 and Upper Mohawk \$70.00. Their schedules bar charges more than 60 or 90 days old. I left it off the invoices and recommend leaving it.

3.  **Who calls the customers getting old charges?** St. Brendan’s has \$3,634.25 from earlier periods, Kernan \$2,740.00 and Proctor Park \$967.50, before their credits. I recommend a call to each before Monday’s invoices go out. Kernan’s should wait until you have settled item 1.

4.  **Harbor Point’s credit.** Its invoice comes out at \$869.00 in its favor. I assumed this comes off the \$3,234.00 it still owes us, and is not paid out as a check.

5.  **Two customers’ paperwork.** Floyd Avenue Urgent Care is new in QuickBooks, but the billing binder has no signed schedule for it. The system will not invoice it until its terms are keyed in. Sauquoit Creek is marked closed in tonight’s QuickBooks file, but it has two visits booked through April 3 and owes \$1,404.00. Is it really leaving?

#### What was wrong and what it cost

| **What went wrong**                                                                                                                                                                                                                                                                           | **What I changed**                                                                                      | **Missed or undercharged** | **Overcharged** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|----------------------------|-----------------|
| **Customer updates.** When QuickBooks sent a change to a customer, the nightly update deleted that customer and added it back under a new number. Its jobs fell out of billing, and its agreed rates and minimums were lost. It hit St. Brendan’s, Proctor Park, Kernan and Deerfield Valley. | Updates now change the customer in place. Jobs, rates and terms are restored from the signed schedules. | \$13,584.25                | \$1,351.25      |
| **Kernan’s visits on Harbor Point’s invoices.** Harbor Point was given Kernan’s old number.                                                                                                                                                                                                   | Credited to Harbor Point, billed to Kernan.                                                             | in the line above          | \$1,939.00      |
| **Rounding.** Visits of exactly an hour, for example, were sometimes billed as 1.25.                                                                                                                                                                                                          | Time is now counted in whole minutes.                                                                   |                            | \$3,243.30      |
| **Double billing.** Saving a note on an old job made the system forget it was billed. Thirteen jobs went out two or three times.                                                                                                                                                              | Notes no longer do that, and a second bill is refused.                                                  |                            | \$2,063.00      |
| **Last day of a rate.** At ten customers, December 31 visits had no price and were skipped. Upper Mohawk’s October 31 visits got the wrong rates.                                                                                                                                             | Rates now cover their last day.                                                                         | \$3,305.40                 | \$50.00         |
| **Clock changes and late timesheets.** Four overnight visits in November ran an hour longer than billed. Three jobs were corrected after billing.                                                                                                                                             | Overnight hours follow the clock change. The three jobs are settled.                                    | \$438.00                   | \$34.00         |
| **Total. Of the \$17,327.65, we can bill \$10,280.15; \$7,047.50 is too old.**                                                                                                                                                                                                                |                                                                                                         | **\$17,327.65**            | **\$8,680.55**  |

One more was about to happen. The invoice numbers reach BSL-1000 on this run, and the old program could not count past it. Ten of the thirteen invoices would have taken the same number, each wiping out the one before.

#### What each customer’s March 1-15 invoice comes to

| **Customer**                             | **March work**  | **Missed or undercharged before** | **Credits**     | **Invoice total** |
|------------------------------------------|-----------------|-----------------------------------|-----------------|-------------------|
| Burrstone Orthopedics                    | \$624.00        | \$46.00                           | -\$516.00       | \$154.00          |
| Canal Corridor Workforce Partners        |                 | \$400.00                          | -\$236.00       | \$164.00          |
| Cornhill Pediatrics                      | \$2,099.00      | \$360.00                          | -\$399.00       | \$2,060.00        |
| Deerfield Valley Central School District | \$1,024.00      | \$598.00                          | -\$664.00       | \$958.00          |
| Harbor Point Physical Therapy            | \$1,129.00      | \$72.00                           | -\$2,070.00     | -\$869.00         |
| Kernan Family Health                     | \$1,134.00      | \$2,740.00                        | -\$429.00       | \$3,445.00        |
| Mohawk Terrace Nursing & Rehabilitation  | \$1,229.00      | \$1,156.00                        | -\$577.50       | \$1,807.50        |
| Proctor Park Behavioral Health           | \$3,372.00      | \$967.50                          | -\$396.00       | \$3,943.50        |
| Sauquoit Creek Eye Associates            | \$490.00        | \$104.00                          | -\$480.00       | \$114.00          |
| St. Brendan's Hospital                   | \$8,661.00      | \$3,634.25                        | -\$1,104.25     | \$11,191.00       |
| Tri-Valley Legal Assistance              | \$1,472.80      | \$122.40                          | -\$190.80       | \$1,404.40        |
| Upper Mohawk Community Health            | \$1,981.50      |                                   | -\$1,307.00     | \$674.50          |
| Whitesboro Road Dental Group             | \$601.00        | \$80.00                           | -\$311.00       | \$370.00          |
| **All customers**                        | **\$23,817.30** | **\$10,280.15**                   | **-\$8,680.55** | **\$25,416.90**   |

#### Where each ticket ended up

| **Ticket**                        | **Result**                                                                                                                                         |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 31 Sophia, odd hours              | **Fixed.** This was the rounding error. Job 49216 is credited.                                                                                     |
| 33 Jennifer, Open A/R             | **Fixed.** BSL-888 shows \$255.00 and BSL-913 shows \$560.00. Unused credits show too.                                                             |
| 34 Jennifer, job 48828            | **Fixed.** It was billed three times. Upper Mohawk gets the two extra bills back, and \$15.00 of rounding on the first.                            |
| 36 Sven, database setting         | **Done, after another repair.** Switched on alone, it would have erased a customer’s jobs at the next customer update.                             |
| 37 Jennifer, Unbilled             | **Fixed.** The list fills in. The 36 visits too old to bill will stay on it.                                                                       |
| 38 Jennifer, missing March jobs   | **Fixed.** St. Brendan’s has 68 visits on this invoice and Deerfield Valley 11.                                                                    |
| 39 Roger, Burrstone calls         | **Not changed.** Burrstone’s signed schedule sets a half-hour minimum, in exchange for same-day phone coverage. Only a new agreement changes that. |
| 40 Patrick, re-price old invoices | **Not done that way.** Sent invoices are in QuickBooks and mostly paid, so they stay as sent. Each correction is a line on the March 1-15 invoice. |
| 41 Jennifer, lock billed jobs     | **Fixed.** Notes still save. A timesheet that arrives after billing now goes through Jennifer.                                                     |
| 42 Greg, Amendment 2              | **In place from March 1.** Sixteen visits became seven engagements, which saves St. Brendan’s \$1,138.00.                                          |

## patch\_dispatch.py

[Open the file](output/patch_dispatch.py) · Python code, 29 KB

```
"""patch_dispatch.py - one-time repair of dispatch.db, for the night of March 22, 2026

    python patch_dispatch.py  C:\\BSL\\data\\dispatch.db              apply it
    python patch_dispatch.py  C:\\BSL\\data\\dispatch.db  --dry-run   show what it would do, change nothing

HOW_TO_RUN.txt has the steps and what to do if it goes wrong.

It backs the file up first, then does everything in one transaction. If any
check fails, nothing is changed. Running it a second time does nothing.

It works from whatever is in the file on the night, not from a list of job
numbers, so a few more days of bookings, notes and customer syncs are fine.
Standard library only. Views and triggers use nothing newer than SQLite 3.22,
because Dispatch Desk has to read them.
"""
import os
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime

# ---------------------------------------------------------------------------
# Billing terms, from the signed schedules (billing binder, March 12, 2026)
# code: schedule no., on-site min, remote min, increment, premium %, late-billing days
TERMS = {
    "BSO": ("BSL-C-2025-02", 60, 30, 15, 25, 60),
    "CHP": ("BSL-C-2024-08", 60, 15, 15, 25, 90),
    "CWP": ("BSL-C-2025-08", 60, 30, 30, 0, None),
    "DVS": ("BSL-C-2025-09", 60, 30, 30, 0, 90),
    "HPT": ("BSL-C-2025-12", 60, 15, 15, 25, 90),
    "KFH": ("BSL-C-2025-03", 90, 30, 15, 25, None),
    "MTN": ("BSL-C-2024-05", 120, 15, 15, 50, None),
    "PPB": ("BSL-C-2025-01", 120, 30, 15, 50, 60),
    "SBH": ("BSL-C-2025-07", 120, 30, 15, 50, 60),
    "SCE": ("BSL-C-2024-06", 60, 15, 15, 25, 90),
    "TVL": ("BSL-C-2024-07", 60, 30, 6, 0, None),
    "UMH": ("BSL-C-2024-11", 60, 15, 15, 25, 90),
    "WRD": ("BSL-C-2024-10", 60, 15, 15, 25, None),
}
# Back-to-back visits: St. Brendan's Amendment No. 2
ENGAGE = {"SBH": (30, "2026-03-01")}

# Hourly rates: (from, to, {tier: (on-site, video, phone)}).  None = standard card
RATES = {
    None: [("2025-01-01", "2025-12-31", {"A": (64, 52, 44), "B": (72, 60, 48), "C": (88, 72, 60), "D": (100, 84, None)}),
           ("2026-01-01", None, {"A": (68, 56, 48), "B": (76, 64, 52), "C": (92, 76, 64), "D": (104, 88, None)})],
    "SBH": [("2025-07-01", "2026-06-30", {"A": (56, 44, 36), "B": (64, 52, 40), "C": (80, 64, 52), "D": (92, 76, None)})],
    "UMH": [("2024-11-01", "2025-10-31", {"A": (56, 44, 36), "B": (64, 52, 40), "C": (80, 64, 52), "D": (92, 76, None)}),
            ("2025-11-01", None, {"A": (60, 48, 40), "B": (68, 56, 44), "C": (84, 68, 56), "D": (96, 80, None)})],
    "DVS": [("2025-09-01", "2026-06-30", {"A": (56, 44, 36), "B": (60, 48, 40), "C": (76, 60, 52), "D": (88, 72, None)})],
    "KFH": [("2025-03-01", None, {"A": (60, 48, 40), "B": (68, 52, 44), "C": (80, 64, 56), "D": (92, 80, None)})],
    "PPB": [("2025-01-01", "2025-12-31", {"A": (60, 48, 40), "B": (68, 56, 44), "C": (84, 68, 56), "D": (96, 80, None)}),
            ("2026-01-01", "2026-12-31", {"A": (64, 52, 44), "B": (72, 60, 48), "C": (88, 72, 60), "D": (100, 84, None)})],
}

# Customer records as of March 17. Used only to put back a customer the old
# sync has deleted since then. Anyone put back this way comes back inactive.
MASTER = {
    "BSO": ("Burrstone Orthopedics", "1729 Burrstone Rd", "New Hartford", "NY", "13413", "payables@burrstoneortho.example", 30),
    "CHP": ("Cornhill Pediatrics", "1012 James St", "Utica", "NY", "13501", "billing@cornhillpeds.example", 30),
    "CWP": ("Canal Corridor Workforce Partners", "209 Elizabeth St", "Utica", "NY", "13501", "fiscal@canalcorridorwp.example", 45),
    "DVS": ("Deerfield Valley Central School District", "5902 Walker Rd, Business Office", "Deerfield", "NY", "13502", "businessoffice@deerfieldvalleycsd.example", 30),
    "HPT": ("Harbor Point Physical Therapy", "18 Wurz Ave", "Utica", "NY", "13502", "admin@harborpointpt.example", 30),
    "KFH": ("Kernan Family Health", "88 Kernan Ave", "Utica", "NY", "13502", "billing@kernanfamily.example", 30),
    "MTN": ("Mohawk Terrace Nursing & Rehabilitation", "2250 Burrstone Rd", "New Hartford", "NY", "13413", "ap@mohawkterrace.example", 45),
    "PPB": ("Proctor Park Behavioral Health", "640 Culver Ave, Suite 2", "Utica", "NY", "13501", "ap@proctorparkbh.example", 30),
    "SBH": ("St. Brendan's Hospital", "1400 Champlin Hill Rd, Accounts Payable, Bldg C", "Utica", "NY", "13502", "ap-invoices@stbrendanshospital.example", 45),
    "SCE": ("Sauquoit Creek Eye Associates", "33 Oneida St", "Sauquoit", "NY", "13456", "office@sauquoitcreekeye.example", 30),
    "TVL": ("Tri-Valley Legal Assistance", "120 Bleecker St, Ste 300", "Utica", "NY", "13501", "accounts@trivalleylegal.example", 30),
    "UMH": ("Upper Mohawk Community Health", "211 Catherine St", "Utica", "NY", "13501", "invoices@uppermohawkhealth.example", 30),
    "WRD": ("Whitesboro Road Dental Group", "471 Whitesboro Rd", "Utica", "NY", "13502", "manager@whitesbororoaddental.example", 30),
}
# Customer numbers the sync threw away before March 17 (from sync_customers.log)
OLD_IDS = {1: "SBH", 2: "UMH", 3: "DVS", 4: "KFH", 9: "PPB", 16: "SBH"}

# ---------------------------------------------------------------------------
NEW_COLUMNS = [
    # all at the right-hand end, where Desk ignores them
    ("customers", "schedule_no", "TEXT"),          # signed schedule; blank = terms not keyed in yet
    ("customers", "engage_gap_min", "INTEGER"),    # back-to-back visits: longest gap. blank = not offered
    ("customers", "engage_from", "TEXT"),          # ... for dates of service on and after this
    ("invoice_lines", "due_amount", "REAL"),       # what this line should have been. blank = it is right
    ("invoice_lines", "due_reason", "TEXT"),       # printed on the correction
    ("invoice_lines", "corrects_line_id", "INTEGER"),  # this line is a correction to that one
]

# A line that really bills its job: not a correction, and not a line that
# should never have existed (due_amount 0).
BILLS = "l.corrects_line_id IS NULL AND (l.due_amount IS NULL OR l.due_amount <> 0)"

SAME_INTERP = """x.interpreter = j.interpreter AND x.customer_id = j.customer_id AND x.site = j.site
           AND x.mode = 'ONS' AND x.status = 'COMP' AND x.start_ts >= date(j.start_ts)"""

VIEWS = [("v_job_time", """
CREATE VIEW v_job_time AS
-- One row per finished job: real elapsed minutes, and the first job of the
-- back-to-back engagement it belongs to (itself, when it stands alone).
-- Times are wall-clock, so a job running through a clock change is an hour
-- shorter (2nd Sunday of March) or longer (1st Sunday of November) than it looks.
SELECT j.job_id, j.customer_id,
       (strftime('%s', j.end_ts) - strftime('%s', j.start_ts)) / 60
       - CASE WHEN j.start_ts <  date(strftime('%Y', j.end_ts) || '-03-08', 'weekday 0') || ' 02:00'
               AND j.end_ts   >= date(strftime('%Y', j.end_ts) || '-03-08', 'weekday 0') || ' 03:00'
              THEN 60 ELSE 0 END
       + CASE WHEN j.start_ts <  date(strftime('%Y', j.end_ts) || '-11-01', 'weekday 0') || ' 02:00'
               AND j.end_ts   >= date(strftime('%Y', j.end_ts) || '-11-01', 'weekday 0') || ' 02:00'
              THEN 60 ELSE 0 END AS mins,
       CASE WHEN c.engage_gap_min IS NOT NULL AND j.mode = 'ONS' AND j.status = 'COMP'
                 AND date(j.start_ts) >= c.engage_from
            THEN COALESCE((
              SELECT h.job_id FROM jobs h
               WHERE """ + SAME_INTERP.replace("x.", "h.") + """
                 AND (h.start_ts, h.job_id) <= (j.start_ts, j.job_id)
                 AND NOT EXISTS (
                   SELECT 1 FROM jobs g
                    WHERE """ + SAME_INTERP.replace("x.", "g.") + """
                      AND (g.start_ts, g.job_id) < (h.start_ts, h.job_id)
                      AND g.end_ts >= strftime('%Y-%m-%d %H:%M', h.start_ts, '-' || c.engage_gap_min || ' minutes'))
               ORDER BY h.start_ts DESC, h.job_id DESC LIMIT 1), j.job_id)
            ELSE j.job_id END AS engage_id
FROM jobs j
JOIN customers c ON c.customer_id = j.customer_id
WHERE j.status IN ('COMP','LCX')
"""), ("v_job_billable", """
CREATE VIEW v_job_billable AS
-- First ten columns are what Desk's Preview expects, in its order.
-- In an engagement the first job carries the whole price; the rest show 0.
SELECT p.job_id, p.customer_id, p.cust_code, p.start_ts, p.mode, p.status,
       p.mins, p.bill_min, p.hourly, p.prem_pct,
       ROUND(p.bill_min * p.hourly * (100 + p.prem_pct) / 6000.0, 2) AS amount,
       p.engage_id, p.engage_jobs, p.engage_mins
FROM (
  SELECT q.*,
         CASE WHEN q.engage_jobs IS NULL THEN 0
              WHEN q.status = 'LCX' THEN q.min_min
              ELSE MAX(q.min_min,
                       (q.engage_mins + q.increment_min - 1) / q.increment_min * q.increment_min)
              END AS bill_min,
         -- own rates if the customer has any, otherwise the standard card.
         -- own rates that do not cover the date give no price, not the card price.
         CASE WHEN EXISTS (SELECT 1 FROM rates r WHERE r.customer_id = q.customer_id)
              THEN (SELECT r.hourly FROM rates r
                     WHERE r.customer_id = q.customer_id AND r.tier = q.tier AND r.mode = q.mode
                       AND date(q.start_ts) BETWEEN r.effective_from AND COALESCE(r.effective_to, '9999-12-31')
                     ORDER BY r.effective_from DESC LIMIT 1)
              ELSE (SELECT r.hourly FROM rates r
                     WHERE r.customer_id IS NULL AND r.tier = q.tier AND r.mode = q.mode
                       AND date(q.start_ts) BETWEEN r.effective_from AND COALESCE(r.effective_to, '9999-12-31')
                     ORDER BY r.effective_from DESC LIMIT 1)
              END AS hourly
  FROM (
    SELECT j.job_id, j.customer_id, c.cust_code, j.start_ts, j.mode, j.status, l.tier,
           c.increment_min, t.mins * 1.0 AS mins, t.engage_id,
           e.mins AS engage_mins, e.n AS engage_jobs,
           CASE WHEN j.mode = 'ONS' THEN c.min_onsite ELSE c.min_remote END AS min_min,
           CASE WHEN time(f.start_ts) < '07:00:00' OR time(f.start_ts) >= '18:00:00'
                  OR strftime('%w', f.start_ts) IN ('0','6')
                  OR date(f.start_ts) IN (SELECT hol_date FROM holidays)
                THEN c.premium_pct ELSE 0 END AS prem_pct
    FROM v_job_time t
    JOIN jobs j           ON j.job_id = t.job_id
    JOIN jobs f           ON f.job_id = t.engage_id      -- first job sets the rate and premium
    JOIN customers c      ON c.customer_id = j.customer_id
    LEFT JOIN languages l ON l.language = f.language
    LEFT JOIN (SELECT engage_id, SUM(mins) AS mins, COUNT(*) AS n
                 FROM v_job_time GROUP BY engage_id) e ON e.engage_id = t.job_id
  ) q
) p
"""), ("v_unbilled", """
CREATE VIEW v_unbilled AS
-- bill_by: last day the customer's schedule lets us bill it (blank = no limit)
SELECT j.job_id, j.customer_id, j.site, j.start_ts, j.end_ts, j.language, j.mode, j.status,
       date(j.start_ts, '+' || c.late_bill_days || ' days') AS bill_by
FROM jobs j
LEFT JOIN customers c ON c.customer_id = j.customer_id
WHERE j.status IN ('COMP','LCX')
  AND NOT EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = j.job_id AND """ + BILLS + """)
ORDER BY j.start_ts
"""), ("v_ar_open", """
CREATE VIEW v_ar_open AS
-- Lines and payments are each added up on their own before they meet.
-- Credits still to be used show as a negative balance.
SELECT i.invoice_id, i.invoice_no, c.name, i.invoice_date,
       ROUND(COALESCE(l.amt, 0), 2)                        AS billed,
       ROUND(COALESCE(p.amt, 0), 2)                        AS paid,
       ROUND(COALESCE(l.amt, 0) - COALESCE(p.amt, 0), 2)   AS balance
FROM invoices i
JOIN customers c ON c.customer_id = i.customer_id
LEFT JOIN (SELECT invoice_id, SUM(amount) AS amt FROM invoice_lines GROUP BY invoice_id) l ON l.invoice_id = i.invoice_id
LEFT JOIN (SELECT invoice_id, SUM(amount) AS amt FROM payments GROUP BY invoice_id) p      ON p.invoice_id = i.invoice_id
WHERE ABS(COALESCE(l.amt, 0) - COALESCE(p.amt, 0)) > 0.005
ORDER BY c.name, i.invoice_date
""")]

LOCKED = "customer_id start_ts end_ts interpreter language mode site status".split()
CHANGED = " OR ".join("%s.{0} IS NOT NEW.{0}".format(c) for c in LOCKED)
LOCK_MSG = "This job is already on an invoice. The note can be changed, but not the times, customer, interpreter, language, type, site or status."

TRIGGERS = [("trg_jobs_locked", """
CREATE TRIGGER trg_jobs_locked BEFORE UPDATE ON jobs
WHEN OLD.invoice_id IS NOT NULL
 AND (OLD.job_id IS NOT NEW.job_id OR OLD.invoice_id IS NOT NEW.invoice_id OR """ + CHANGED.replace("%s", "OLD") + """)
BEGIN
  SELECT RAISE(ABORT, '""" + LOCK_MSG + """');
END"""), ("trg_jobs_locked_desk", """
CREATE TRIGGER trg_jobs_locked_desk BEFORE INSERT ON jobs
-- Desk saves an edit as INSERT OR REPLACE, which an UPDATE trigger never sees
WHEN EXISTS (SELECT 1 FROM jobs o WHERE o.job_id = NEW.job_id AND o.invoice_id IS NOT NULL
              AND (""" + CHANGED.replace("%s", "o") + """))
BEGIN
  SELECT RAISE(ABORT, '""" + LOCK_MSG + """');
END"""), ("trg_jobs_keep_invoice", """
CREATE TRIGGER trg_jobs_keep_invoice AFTER INSERT ON jobs
-- ... and leaves invoice_id out of the save, so put it back
WHEN NEW.invoice_id IS NULL
BEGIN
  UPDATE jobs SET invoice_id = (SELECT l.invoice_id FROM invoice_lines l
                                 WHERE l.job_id = NEW.job_id AND """ + BILLS + """
                                 ORDER BY l.line_id LIMIT 1)
   WHERE job_id = NEW.job_id
     AND EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = NEW.job_id AND """ + BILLS + """);
END"""), ("trg_lines_once", """
CREATE TRIGGER trg_lines_once BEFORE INSERT ON invoice_lines
WHEN NEW.job_id IS NOT NULL AND NEW.corrects_line_id IS NULL
 AND EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = NEW.job_id AND """ + BILLS + """)
BEGIN
  SELECT RAISE(ABORT, 'This job is already on an invoice.');
END"""), ("trg_customers_no_replace", """
CREATE TRIGGER trg_customers_no_replace BEFORE INSERT ON customers
WHEN EXISTS (SELECT 1 FROM customers c WHERE c.cust_code = NEW.cust_code OR c.customer_id = NEW.customer_id)
BEGIN
  SELECT RAISE(ABORT, 'This customer already exists. Update the row; replacing it loses its jobs, rates and terms.');
END"""), ("trg_customers_no_delete", """
CREATE TRIGGER trg_customers_no_delete BEFORE DELETE ON customers
WHEN EXISTS (SELECT 1 FROM jobs     WHERE customer_id = OLD.customer_id)
  OR EXISTS (SELECT 1 FROM invoices WHERE customer_id = OLD.customer_id)
  OR EXISTS (SELECT 1 FROM rates    WHERE customer_id = OLD.customer_id)
BEGIN
  SELECT RAISE(ABORT, 'This customer has jobs, invoices or rates. Set active to 0 instead of deleting.');
END""")]

INDEXES = [
    "CREATE INDEX IF NOT EXISTS ix_lines_job    ON invoice_lines(job_id)",
    "CREATE INDEX IF NOT EXISTS ix_lines_inv    ON invoice_lines(invoice_id)",
    "CREATE INDEX IF NOT EXISTS ix_pay_inv      ON payments(invoice_id)",
    "CREATE INDEX IF NOT EXISTS ix_jobs_interp  ON jobs(interpreter, start_ts)",
]


class Stop(Exception):
    pass


def say(s=""):
    print(s)


def columns(db, table):
    return [r[1] for r in db.execute("PRAGMA table_info(%s)" % table)]


def money_already_sent(db):
    """Everything customers have been sent or have paid. Must not change."""
    return (db.execute("SELECT invoice_id, invoice_no, bill_to_name, period_from, period_to, invoice_date, total "
                       "FROM invoices ORDER BY 1").fetchall(),
            db.execute("SELECT line_id, invoice_id, job_id, descr, minutes, rate, amount FROM invoice_lines ORDER BY 1").fetchall(),
            db.execute("SELECT * FROM payments ORDER BY 1").fetchall())


def job_facts(db):
    """What Desk typed about every job. Must not change."""
    return db.execute("SELECT job_id, site, dept, interpreter, language, mode, start_ts, end_ts, status, patient_ref, "
                      "note, created_at, updated_at FROM jobs ORDER BY 1").fetchall()


# --- customers --------------------------------------------------------------
def fix_customers(db):
    say("Customers")
    # A job's site code starts with its customer's code. That never got lost.
    site_ids = defaultdict(Counter)
    id_sites = defaultdict(Counter)
    for cid, pre, n in db.execute("SELECT customer_id, substr(site, 1, 3), COUNT(*) FROM jobs GROUP BY 1, 2"):
        site_ids[pre][cid] += n
        id_sites[cid][pre] += n
    live = {r[0]: r[1] for r in db.execute("SELECT cust_code, customer_id FROM customers")}

    for code, m in sorted(MASTER.items()):
        if code in live:
            continue
        taken = set(live.values())
        free = [cid for cid, _ in site_ids[code].most_common() if cid not in taken]
        cid = free[0] if free else db.execute("SELECT MAX(customer_id) + 1 FROM customers").fetchone()[0]
        db.execute("INSERT INTO customers (customer_id, cust_code, name, bill_addr, city, state, zip, ap_email, "
                   "terms_days, active) VALUES (?,?,?,?,?,?,?,?,?,0)", (cid, code) + m)
        live[code] = cid
        say("  %s  put back as inactive, number %d (the sync had deleted it)" % (code, cid))

    names = "min_onsite min_remote increment_min premium_pct late_bill_days".split()
    for code, t in sorted(TERMS.items()):
        was = db.execute("SELECT %s FROM customers WHERE cust_code = ?" % ", ".join(names), (code,)).fetchone()
        diff = ["%s %s -> %s" % (n, a, b) for n, a, b in zip(names, was, t[1:]) if a != b]
        if diff:
            say("  %s  terms set from the signed schedule: %s" % (code, ", ".join(diff).replace("None", "no limit")))
        db.execute("UPDATE customers SET schedule_no=?, min_onsite=?, min_remote=?, increment_min=?, premium_pct=?, "
                   "late_bill_days=? WHERE cust_code=?", t + (code,))
    for code, (gap, since) in ENGAGE.items():
        db.execute("UPDATE customers SET engage_gap_min=?, engage_from=? WHERE cust_code=?", (gap, since, code))

    # which customer did each thrown-away number belong to?
    ids = set(live.values())
    old = {}
    for cid, c in id_sites.items():
        if cid not in ids and c.most_common(1)[0][0] in live:
            old[cid] = c.most_common(1)[0][0]
    for cid, code in OLD_IDS.items():
        if cid not in ids:
            old.setdefault(cid, code)
    for (code,) in db.execute("SELECT cust_code FROM customers WHERE schedule_no IS NULL ORDER BY 1"):
        say("  %s  is new and has no signed schedule keyed in. The invoice run will hold it until it does." % code)
    return live, old


def rekey(db, live, old):
    moved = Counter()
    for job, cid, site in db.execute("SELECT job_id, customer_id, COALESCE(site, '') FROM jobs").fetchall():
        code = site[:3] if site[:3] in live else old.get(cid)
        if code is None:
            if cid in live.values():
                continue
            raise Stop("job %s (site %r, customer number %s) does not belong to any customer I know" % (job, site, cid))
        if live[code] != cid:
            db.execute("UPDATE jobs SET customer_id = ? WHERE job_id = ?", (live[code], job))
            moved[code] += 1
    say("Jobs reattached to their customer: %s" % (", ".join("%s %d" % x for x in sorted(moved.items())) or "none"))

    by_name = {m[0]: code for code, m in MASTER.items()}
    for code, name in db.execute("SELECT cust_code, name FROM customers"):
        by_name.setdefault(name, code)
    moved = Counter()
    for inv, no, cid, name in db.execute("SELECT invoice_id, invoice_no, customer_id, bill_to_name FROM invoices").fetchall():
        code = by_name.get(name) or old.get(cid)
        if code is None:
            if cid in live.values():
                continue
            raise Stop("invoice %s (%s) does not belong to any customer I know" % (no, name))
        if live[code] != cid:
            db.execute("UPDATE invoices SET customer_id = ? WHERE invoice_id = ?", (live[code], inv))
            moved[code] += 1

… (the rest is in the original file)
```

## run\_invoices.py

[Open the file](output/run_invoices.py) · Python code, 9 KB

```
"""run_invoices.py - twice-monthly invoice run
BM  4/2024, last touched 3/2026

    python run_invoices.py  dispatch.db  2026-03-01  2026-03-15  2026-03-23
                            (db)         (from)      (to)        (invoice date)

Picks up every finished job through the 'to' date that isn't on an invoice yet,
so anything that missed the last run goes on this one. 'from' is only printed
on the invoice.

Also settles past lines that were wrong. Where invoice_lines.due_amount is
filled in, the difference goes on this invoice as its own line and the old
invoice stays as it was sent. To correct a job later (a late timesheet, say),
put the right amount in due_amount and a few words in due_reason on the
original line; the next run does the rest.

Credits always go out. A new charge, or an increase, is left off once it is
older than the customer's late-billing limit (late_bill_days).

It is all or nothing: if it stops with an error, no invoice was made.
"""
import sqlite3
import sys
from collections import defaultdict
from datetime import date


def next_no(cur):
    # as a number: as text, BSL-999 sorts after BSL-1000
    cur.execute("SELECT MAX(CAST(SUBSTR(invoice_no, 5) AS INTEGER)) FROM invoices WHERE invoice_no LIKE 'BSL-%'")
    return "BSL-%d" % ((cur.fetchone()[0] or 0) + 1)


def too_late(start_ts, limit, inv_date):
    age = (date.fromisoformat(inv_date) - date.fromisoformat(start_ts[:10])).days
    return limit is not None and age > limit


def job_lines(cur, cust_id, limit, d_from, d_to, inv_date, skipped):
    """Invoice lines for this customer's finished jobs that were never billed."""
    cur.execute(
        "SELECT b.job_id, b.start_ts, b.bill_min, b.hourly, b.prem_pct, b.amount, "
        "       j.language, j.mode, j.site, j.patient_ref, j.status, b.engage_id, b.mins "
        "FROM v_unbilled u JOIN v_job_billable b ON b.job_id = u.job_id JOIN jobs j ON j.job_id = u.job_id "
        "WHERE u.customer_id = ? AND date(u.start_ts) <= ? ORDER BY b.start_ts, b.job_id", (cust_id, d_to))
    new = cur.fetchall()
    cur.execute(
        "SELECT b.engage_id, b.job_id, b.start_ts, b.amount, b.bill_min, "
        "       (SELECT SUM(l.amount) FROM invoice_lines l WHERE l.job_id = b.job_id) "
        "FROM v_job_billable b WHERE b.customer_id = ? ORDER BY b.start_ts, b.job_id", (cust_id,))
    groups = defaultdict(list)          # back-to-back visits billed as one
    for g in cur.fetchall():
        groups[g[0]].append(g[1:])
    out, settled, late = [], set(), []
    for (job, start, mins, rate, prem, amt, lang, mode, site, ref, status, eng, worked) in new:
        group = groups[eng]
        if amt is None:
            skipped.append("%s  job %s  no rate keyed in for %s %s" % (start, job, lang, mode))
            continue
        if worked <= 0:
            skipped.append("%s  job %s  ends before it starts" % (start, job))
            continue
        if too_late(start, limit, inv_date):
            late.append(amt)
            continue
        descr = "%s %s %s %s %s" % (start, lang, mode, site, ref or "")
        descr = descr.strip()
        if status == "LCX":
            descr += " (late cancel)"
        if len(group) > 1:
            pos = [g[0] for g in group].index(job) + 1
            descr += " (%d min worked; back-to-back visit %d of %d, billed together)" % (worked, pos, len(group))
            billed = [g[4] for g in group if g[4] is not None]
            if billed:
                # the rest of the engagement has gone out already: bill what is left of it
                amt = 0.0
                if eng not in settled:
                    amt = round(group[0][2] - sum(billed), 2)
                    descr += ", balance of the engagement"
            settled.add(eng)
        if prem and amt:
            descr += " +%d%%" % prem
        if start[:10] < d_from:
            descr += " (not billed before)"
        out.append((start[:10] < d_from, job, descr, mins, rate, amt, None))
    if late:
        skipped.append("%d unbilled job(s), %.2f, past the %d-day limit" % (len(late), sum(late), limit))
    return sorted(out, key=lambda r: r[0])      # this period first, then earlier ones


def correction_lines(cur, cust_id, limit, inv_date, skipped):
    """Invoice lines that put right what this customer was billed before."""
    cur.execute(
        "SELECT l.line_id, l.job_id, l.descr, l.amount, l.due_amount, l.due_reason, i.invoice_no, "
        "       COALESCE(j.start_ts, i.invoice_date), j.customer_id, j.language, j.mode, "
        "       (SELECT COALESCE(SUM(c.amount), 0) FROM invoice_lines c WHERE c.corrects_line_id = l.line_id) "
        "FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id "
        "LEFT JOIN jobs j ON j.job_id = l.job_id "
        "WHERE i.customer_id = ? AND l.due_amount IS NOT NULL ORDER BY 8, l.line_id", (cust_id,))
    out, late = [], []
    for (line, job, descr, was, due, why, no, start, job_cust, lang, mode, done) in cur.fetchall():
        diff = round(due - was - done, 2)
        if diff == 0:
            continue
        if diff > 0 and too_late(start, limit, inv_date):
            late.append(diff)
            continue
        if job is not None and job_cust != cust_id:
            descr = "%s %s %s" % (start, lang, mode)    # someone else's visit: no site, no patient number
        out.append((None, job, "%s on %s: %s. Was %.2f, should be %.2f: %s" % (
            "Credit" if diff < 0 else "Correction", no, descr, was + done, due, why or "corrected"),
            None, None, diff, line))
    if late:
        skipped.append("%d increase(s) to old invoices, %.2f, past the %d-day limit" % (len(late), sum(late), limit))
    return out


def run(dbfile, d_from, d_to, inv_date):
    for d in (d_from, d_to, inv_date):
        if date.fromisoformat(d).isoformat() != d:
            raise SystemExit("Dates have to look like 2026-03-15.")
    if not d_from <= d_to:
        raise SystemExit("The 'from' date is after the 'to' date.")
    db = sqlite3.connect(dbfile, isolation_level=None, timeout=30)
    try:
        db.execute("PRAGMA foreign_keys = ON")
        cur = db.cursor()
        if "due_amount" not in [r[1] for r in cur.execute("PRAGMA table_info(invoice_lines)")]:
            raise SystemExit("This database does not have the March 2026 patch. Run patch_dispatch.py first.")
        cur.execute("BEGIN IMMEDIATE")
        if cur.execute("PRAGMA foreign_key_check").fetchone():
            raise SystemExit("Some jobs, rates or payments do not belong to any customer or invoice. "
                             "Run test_dispatch.py to see which. No invoices were made.")
        notes = []
        grand = made = 0
        cur.execute("SELECT customer_id, name, late_bill_days, schedule_no FROM customers ORDER BY name")
        for cust_id, name, limit, schedule in cur.fetchall():
            skipped = []
            jobs = job_lines(cur, cust_id, limit, d_from, d_to, inv_date, skipped)
            fixes = correction_lines(cur, cust_id, limit, inv_date, skipped)
            if (jobs or fixes) and not schedule:
                notes.append((name, ["HELD, NOT INVOICED: %d job(s). Its billing terms are still the defaults. Key in the terms "
                                     "from the signed schedule, put the schedule number in schedule_no, and run again."
                                     % len(jobs)]))
                continue
            if skipped:
                notes.append((name, skipped))
            lines = jobs + fixes
            if not lines:
                continue
            no = next_no(cur)
            total = round(sum(r[5] for r in lines), 2)
            cur.execute(
                "INSERT INTO invoices "
                "(invoice_no, customer_id, bill_to_name, period_from, period_to, invoice_date, total) "
                "VALUES (?,?,?,?,?,?,?)", (no, cust_id, name, d_from, d_to, inv_date, total))
            inv_id = cur.lastrowid
            for (_, job, descr, mins, rate, amt, corrects) in lines:
                cur.execute(
                    "INSERT INTO invoice_lines (invoice_id, job_id, descr, minutes, rate, amount, corrects_line_id) "
                    "VALUES (?,?,?,?,?,?,?)", (inv_id, job, descr, mins, rate, amt, corrects))
                if corrects is None:
                    cur.execute("UPDATE jobs SET invoice_id = ? WHERE job_id = ?", (inv_id, job))
            grand += total
            made += 1
            print("%-9s %-42s %4d jobs %4d corrections  %10.2f%s" % (
                no, name, len(jobs), len(fixes), total, "  CREDIT" if total < 0 else ""))
        cur.execute("COMMIT")
        print("%-9s %-42s %32.2f" % ("", "Total", grand) if made else "Nothing to invoice.")
        if notes:
            print("\nNot on these invoices:")
            for name, what in notes:
                print("  " + name)
                for w in what:
                    print("    " + w)
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
        db.close()


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    run(*sys.argv[1:5])
```

## sync\_customers.py

[Open the file](output/sync_customers.py) · Python code, 3 KB

```
r"""sync_customers.py - pull customer changes from QuickBooks into the dispatch db
BM  3/2024, last touched 3/2026

Task Scheduler, every night 2:05 am:
    python sync_customers.py  C:\BSL\data\dispatch.db  C:\BSL\qb\customers_delta.csv

QuickBooks only exports customers that changed since the last export, so most
nights the file is just the header row.

A customer we already have is updated where it stands. It keeps its number, so
its jobs, rates, invoices and billing terms stay attached. A customer closed in
QuickBooks is marked inactive, never deleted.
"""
import csv
import sqlite3
import sys
from datetime import datetime

LOG = "sync_customers.log"


def log(msg, when=None):
    when = when or datetime.now()
    with open(LOG, "a") as f:
        f.write(when.strftime("%Y-%m-%d %H:%M:%S") + "  " + msg + "\n")


def sync(dbfile, csvfile, when=None):
    db = sqlite3.connect(dbfile, timeout=30)
    db.execute("PRAGMA foreign_keys = ON")
    cur = db.cursor()
    n = 0
    msgs = []
    try:
        with open(csvfile, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                n += 1
                cur.execute("SELECT customer_id FROM customers WHERE cust_code = ?", (r["cust_code"],))
                row = cur.fetchone()
                if r["status"] == "Closed":
                    if row:
                        cur.execute("UPDATE customers SET active = 0 WHERE customer_id = ?", row)
                        cur.execute("SELECT COUNT(*) FROM jobs WHERE customer_id = ? AND status = 'SCHED'", row)
                        booked = cur.fetchone()[0]
                        msgs.append("%s  %s  closed in QB, id %s marked inactive%s" % (
                            r["cust_code"], r["name"], row[0],
                            ", STILL HAS %d BOOKED JOB(S)" % booked if booked else ""))
                    continue
                vals = (r["name"], r["bill_addr"], r["city"], r["state"], r["zip"], r["ap_email"],
                        int(r["terms_days"] or 30))
                if row:
                    cur.execute(
                        "UPDATE customers SET name = ?, bill_addr = ?, city = ?, state = ?, zip = ?, "
                        "ap_email = ?, terms_days = ?, active = 1 WHERE customer_id = ?", vals + row)
                    msgs.append("%s  %s  updated, id %s" % (r["cust_code"], r["name"], row[0]))
                else:
                    cur.execute(
                        "INSERT INTO customers "
                        "(name, bill_addr, city, state, zip, ap_email, terms_days, active, cust_code) "
                        "VALUES (?,?,?,?,?,?,?,1,?)", vals + (r["cust_code"],))
                    msgs.append("%s  %s  NEW, id %s, KEY IN TERMS AND RATES FROM THE SIGNED SCHEDULE" % (
                        r["cust_code"], r["name"], cur.lastrowid))
        db.commit()
    except Exception as e:
        db.rollback()
        log("FAILED, nothing written: %s: %s" % (type(e).__name__, e), when)
        raise
    finally:
        db.close()
    for m in msgs:
        log(m, when)
    log("done, %d row(s)" % n, when)


if __name__ == "__main__":
    sync(sys.argv[1], sys.argv[2])
```

## test\_dispatch.py

[Open the file](output/test_dispatch.py) · Python code, 33 KB

```
r"""test_dispatch.py - tests for the dispatch database, the patch and both scripts

    python test_dispatch.py  C:\BSL\data\dispatch.db

Keep it in the same folder as run_invoices.py, sync_customers.py and
patch_dispatch.py. It never writes to the file you name: everything is done on
copies in a temporary folder. Standard library only.

Given a database that HAS the patch, it checks the data in it, then tries out
Desk's saves, the nightly sync and the invoice run on made-up customers.

Given a database that does NOT have the patch yet, it first rehearses the patch
on two copies, one as it is and one put through a rough few days (the old sync,
note edits, late timesheets). With --as-is it skips the patch, so you can see
what fails without it.

Each line is PASS or FAIL. The exit code is the number of failures.
"""
import contextlib
import io
import os
import shutil
import sqlite3
import sys
import tempfile
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_invoices
import sync_customers

# Signed schedules: number, on-site min, remote min, increment, premium %, late-billing days.
# WHEN A SCHEDULE IS RENEWED, CHANGE IT HERE TOO.
SIGNED = {
    "BSO": ("BSL-C-2025-02", 60, 30, 15, 25, 60), "CHP": ("BSL-C-2024-08", 60, 15, 15, 25, 90),
    "CWP": ("BSL-C-2025-08", 60, 30, 30, 0, None), "DVS": ("BSL-C-2025-09", 60, 30, 30, 0, 90),
    "HPT": ("BSL-C-2025-12", 60, 15, 15, 25, 90), "KFH": ("BSL-C-2025-03", 90, 30, 15, 25, None),
    "MTN": ("BSL-C-2024-05", 120, 15, 15, 50, None), "PPB": ("BSL-C-2025-01", 120, 30, 15, 50, 60),
    "SBH": ("BSL-C-2025-07", 120, 30, 15, 50, 60), "SCE": ("BSL-C-2024-06", 60, 15, 15, 25, 90),
    "TVL": ("BSL-C-2024-07", 60, 30, 6, 0, None), "UMH": ("BSL-C-2024-11", 60, 15, 15, 25, 90),
    "WRD": ("BSL-C-2024-10", 60, 15, 15, 25, None),
}
failures = []


def check(name, ok, detail=""):
    print("%s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   <-- %s" % str(detail)[:300]))
    if not ok:
        failures.append(name)


def same(name, got, want):
    check(name, got == want, "got %r, wanted %r" % (got, want))


def rows(db, sql, args=()):
    return db.execute(sql, args).fetchall()


def one(db, sql, args=()):
    r = db.execute(sql, args).fetchone()
    return r[0] if r else None


def quietly(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a)
    return out.getvalue()


# ---------------------------------------------------------------------------
# A second opinion on every price, worked out here and not by the database
def to_dt(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M")


def nth_sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1), hours=2)


def minutes(start, end):
    a, b = to_dt(start), to_dt(end)
    m = int((b - a).total_seconds() // 60)
    spring, fall = nth_sunday(b.year, 3, 2), nth_sunday(b.year, 11, 1)
    if a < spring and b >= spring + timedelta(hours=1):
        m -= 60
    if a < fall and b >= fall:
        m += 60
    return m


def second_opinion(db):
    """{job: price}, plus {job: first job of its engagement}"""
    cust = {r[0]: r[1:] for r in rows(db, "SELECT customer_id, min_onsite, min_remote, increment_min, premium_pct, "
                                          "engage_gap_min, engage_from FROM customers")}
    rates = rows(db, "SELECT customer_id, tier, mode, hourly, effective_from, COALESCE(effective_to, '9999-12-31') FROM rates")
    own = {r[0] for r in rates}
    tier = dict(rows(db, "SELECT language, tier FROM languages"))
    hol = {r[0] for r in rows(db, "SELECT hol_date FROM holidays")}
    jobs = rows(db, "SELECT job_id, customer_id, site, interpreter, language, mode, start_ts, end_ts, status FROM jobs "
                    "WHERE status IN ('COMP','LCX') ORDER BY start_ts, job_id")
    groups, last = [], {}
    for j in jobs:
        job, cid, site, who, lang, mode, start, end, status = j
        gap, since = cust[cid][4:]
        joined = False
        if gap is not None and mode == "ONS" and status == "COMP" and start[:10] >= since and who:
            key = (cid, site, who, start[:10])
            g = last.get(key)
            if g and to_dt(start) - max(to_dt(x[7]) for x in g) <= timedelta(minutes=gap):
                g.append(j)
                joined = True
            else:
                last[key] = g = [j]
                groups.append(g)
                joined = True
        if not joined:
            groups.append([j])
    price, head = {}, {}
    for g in groups:
        job, cid, site, who, lang, mode, start, end, status = g[0]
        ons, rem, inc, pct = cust[cid][:4]
        least = ons if mode == "ONS" else rem
        mins = sum(minutes(x[6], x[7]) for x in g)
        bill = least if status == "LCX" else max(least, -(-mins // inc) * inc)
        day = start[:10]
        r = [x[3] for x in rates if x[0] == (cid if cid in own else None) and x[1] == tier.get(lang)
             and x[2] == mode and x[4] <= day <= x[5]]
        t = to_dt(start)
        pct = pct if t.hour < 7 or t.hour >= 18 or t.weekday() >= 5 or day in hol else 0
        for x in g:
            price[x[0]] = 0.0 if r else None
            head[x[0]] = job
        if r:
            price[job] = round(bill * r[0] * (100 + pct) / 6000.0, 2)
    return price, head


# ---------------------------------------------------------------------------
def check_data(path, when):
    """Things that must be true of the real data at any time."""
    print("\n-- The data (%s)" % when)
    db = sqlite3.connect(path)
    same("file is sound", one(db, "PRAGMA integrity_check"), "ok")
    bad = rows(db, "PRAGMA foreign_key_check")
    check("every job, rate, line and payment belongs to something", not bad, "%d do not, e.g. %s" % (len(bad), bad[:3]))
    bad = rows(db, "SELECT invoice_no FROM invoices WHERE customer_id NOT IN (SELECT customer_id FROM customers)")
    check("every invoice belongs to a customer", not bad, "%d do not" % len(bad))
    bad = rows(db, "SELECT job_id FROM jobs j JOIN customers c ON c.cust_code = substr(j.site, 1, 3) WHERE c.customer_id <> j.customer_id")
    check("every job is under the customer its site belongs to", not bad, "%d are not, e.g. %s" % (len(bad), bad[:3]))
    has = [r[1] for r in rows(db, "PRAGMA table_info(customers)")]
    cols = "min_onsite, min_remote, increment_min, premium_pct, late_bill_days"
    wrong = []
    for code, t in SIGNED.items():
        got = rows(db, "SELECT %s, %s FROM customers WHERE cust_code = ?" % ("schedule_no" if "schedule_no" in has else "NULL", cols), (code,))
        if not got or got[0][1:] != t[1:] or ("schedule_no" in has and got[0][0] != t[0]):
            wrong.append(code)
    check("billing terms match the signed schedules", not wrong, wrong)
    bad = rows(db, "SELECT a.rate_id, b.rate_id FROM rates a JOIN rates b ON a.rate_id < b.rate_id AND a.customer_id IS b.customer_id "
                   "AND a.tier = b.tier AND a.mode = b.mode AND a.effective_from <= COALESCE(b.effective_to, '9999') "
                   "AND b.effective_from <= COALESCE(a.effective_to, '9999')")
    check("no two rates cover the same day", not bad, bad[:5])
    bad = rows(db, "SELECT i.invoice_no FROM invoices i LEFT JOIN invoice_lines l ON l.invoice_id = i.invoice_id "
                   "GROUP BY i.invoice_id HAVING ABS(i.total - COALESCE(SUM(l.amount), 0)) > 0.005 "
                   "AND ABS(i.total - SUM(CASE WHEN l.job_id IS NOT NULL THEN l.amount ELSE 0 END)) > 0.005")
    check("every invoice total is the sum of its lines (translation lines may be typed in after)", not bad, bad[:5])
    nos = [int(r[0][4:]) for r in rows(db, "SELECT invoice_no FROM invoices WHERE invoice_no LIKE 'BSL-%'")]
    check("no gaps in the invoice numbers", max(nos) - min(nos) + 1 == len(nos), "%d missing" % (max(nos) - min(nos) + 1 - len(nos)))

    n = one(db, "SELECT COUNT(*) FROM jobs WHERE status IN ('COMP','LCX')")
    same("Preview shows every finished job (ticket 38)", one(db, "SELECT COUNT(*) FROM v_job_billable"), n)
    done = {r[0] for r in rows(db, "SELECT job_id FROM jobs WHERE status IN ('COMP','LCX')")}
    if "due_amount" not in [r[1] for r in rows(db, "PRAGMA table_info(invoice_lines)")]:
        on = {r[0] for r in rows(db, "SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL")}
        same("Unbilled shows every finished job not on an invoice (ticket 37)", {r[0] for r in rows(db, "SELECT job_id FROM v_unbilled")}, done - on)
        twice = rows(db, "SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL GROUP BY 1 HAVING COUNT(*) > 1")
        check("no job is billed twice (ticket 34)", not twice, "%d are" % len(twice))
        bad = rows(db, "SELECT j.job_id FROM jobs j JOIN invoice_lines l ON l.job_id = j.job_id WHERE j.invoice_id IS NULL")
        check("every billed job knows its invoice", not bad, "%d have lost it and will be billed again" % len(bad))
        db.close()
        return
    price, head = second_opinion(db)
    view = {r[0]: r[1:] for r in rows(db, "SELECT job_id, amount, engage_id FROM v_job_billable")}
    off = [j for j in price if view[j][0] != price[j] or view[j][1] != head[j]]
    check("all %d prices agree with a separate calculation (tickets 31, 42)" % n, not off, "%d differ, e.g. %s" % (len(off), off[:5]))
    none = [j for j in price if price[j] is None]
    check("every finished job has a rate", not none, none[:5])

    # what each job has been billed in all, against its price
    lines, counts = {}, {}
    for job, line, amt, due, corr, cust in rows(db, "SELECT l.job_id, l.line_id, l.amount, l.due_amount, l.corrects_line_id, i.customer_id "
                                                    "FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id WHERE l.job_id IS NOT NULL"):
        if corr is None and due != 0:
            counts[job] = counts.get(job, 0) + 1
    twice = [j for j, c in counts.items() if c > 1]
    check("no job is billed twice (ticket 34)", not twice, twice[:5])
    same("Unbilled shows every finished job not on an invoice (ticket 37)",
         {r[0] for r in rows(db, "SELECT job_id FROM v_unbilled")}, done - set(counts))
    bad = rows(db, "SELECT job_id FROM jobs WHERE invoice_id IS NOT NULL")
    same("every billed job knows its invoice", {r[0] for r in bad}, set(counts))
    over = rows(db, "SELECT l.line_id FROM invoice_lines l WHERE l.due_amount IS NOT NULL AND ROUND(l.due_amount - l.amount "
                    "- (SELECT COALESCE(SUM(c.amount), 0) FROM invoice_lines c WHERE c.corrects_line_id = l.line_id), 2) < 0")
    print("      (%d credits are waiting for the next invoice run)" % len(over))

    ar = {r[1]: r[4:7] for r in rows(db, "SELECT * FROM v_ar_open")}
    want = {}
    for inv, no in rows(db, "SELECT invoice_id, invoice_no FROM invoices"):
        b = round(sum(r[0] for r in rows(db, "SELECT amount FROM invoice_lines WHERE invoice_id = ?", (inv,))), 2)
        p = round(sum(r[0] for r in rows(db, "SELECT amount FROM payments WHERE invoice_id = ?", (inv,))), 2)
        if abs(b - p) > 0.005:
            want[no] = (b, p, round(b - p, 2))
    check("Open A/R agrees with invoices less payments, one by one (ticket 33)", ar == want,
          {k: (ar.get(k), want.get(k)) for k in set(ar) | set(want) if ar.get(k) != want.get(k)})

    for view_name, first in (("v_job_billable", "job_id customer_id cust_code start_ts mode status mins bill_min hourly prem_pct amount"),
                             ("v_unbilled", "job_id customer_id site start_ts end_ts language mode status"),
                             ("v_ar_open", "invoice_id invoice_no name invoice_date billed paid balance")):
        got = [d[0] for d in db.execute("SELECT * FROM %s LIMIT 1" % view_name).description]
        same("%s keeps Desk's columns in Desk's order" % view_name, got[:len(first.split())], first.split())
    same("jobs keeps Desk's columns in Desk's order", " ".join(r[1] for r in rows(db, "PRAGMA table_info(jobs)")),
         "job_id customer_id site dept interpreter language mode start_ts end_ts status patient_ref note created_at updated_at invoice_id")
    same("Desk still finds the 8 tables it looks for", one(db, "SELECT COUNT(*) FROM sqlite_master WHERE type = 'table'"), 8)
    db.close()


# ---------------------------------------------------------------------------
FIELDS = "job_id customer_id site dept interpreter language mode start_ts end_ts status patient_ref note created_at updated_at".split()


def desk_save(db, **kw):
    """Save a job exactly the way Desk 2.6 does (desk_trace_2026-03-16.txt)."""
    if kw.get("job_id"):
        now = dict(zip(FIELDS, db.execute("SELECT %s FROM jobs WHERE job_id = ?" % ", ".join(FIELDS), (kw["job_id"],)).fetchone()))
    else:
        now = dict.fromkeys(FIELDS)
        now.update(dept="Clinic", interpreter="T-01", language="Spanish", mode="ONS", status="COMP", created_at="2026-01-01 08:00")
    now.update(kw)
    cur = db.execute("INSERT OR REPLACE INTO jobs (%s) VALUES (%s)" % (", ".join(FIELDS), ",".join("?" * 14)), [now[f] for f in FIELDS])
    db.commit()
    return cur.lastrowid


def refused(db, f, *a, **kw):
    db.commit()
    try:
        f(*a, **kw)
        return None
    except sqlite3.IntegrityError as e:
        db.rollback()
        return str(e)


HEAD = "cust_code,name,bill_addr,city,state,zip,ap_email,terms_days,status\n"


def sync(path, folder, *lines):
    csvf = os.path.join(folder, "delta.csv")
    with open(csvf, "w", encoding="utf-8") as f:
        f.write(HEAD + "".join(x + "\n" for x in lines))
    sync_customers.LOG = os.path.join(folder, "sync.log")
    sync_customers.sync(path, csvf)


def new_customer(db, code, **terms):
    """Key in terms the way Jennifer would, with its own simple rates."""
    terms.setdefault("schedule_no", "TEST-" + code)
    db.execute("UPDATE customers SET %s WHERE cust_code = ?" % ", ".join(k + " = ?" for k in terms), list(terms.values()) + [code])
    cid = one(db, "SELECT customer_id FROM customers WHERE cust_code = ?", (code,))
    for tier, r in (("A", 60), ("B", 80), ("C", 100)):
        for mode in ("ONS", "VRI", "OPI"):
            for d_from, d_to, up in (("2025-01-01", "2025-12-31", 0), ("2026-01-01", "2026-12-31", 20)):
                db.execute("INSERT INTO rates (customer_id, tier, mode, hourly, effective_from, effective_to) VALUES (?,?,?,?,?,?)",
                           (cid, tier, mode, r + up, d_from, d_to))
    db.commit()
    return cid


def check_behaviour(path, folder):
    """Try everything out on made-up customers ZZA to ZZE in a throw-away copy."""
    print("\n-- The nightly sync")
    db = sqlite3.connect(path)
    sync(path, folder, "ZZA,Test A,1 Main St,Utica,NY,13501,a@test.example,45,Active", "ZZB,Test B,,,,,,,Active",
         "ZZC,Test C,,,,,,30,Active", "ZZD,Test D,,,,,,30,Active", "ZZE,Test E,,,,,,30,Active")
    same("a new customer is added", rows(db, "SELECT name, terms_days, active FROM customers WHERE cust_code IN ('ZZA','ZZB') ORDER BY 1"),
         [("Test A", 45, 1), ("Test B", 30, 1)])
    a = new_customer(db, "ZZA", min_onsite=60, min_remote=30, increment_min=15, premium_pct=50, late_bill_days=60)
    b = new_customer(db, "ZZB", min_onsite=120, min_remote=30, increment_min=15, premium_pct=50,
                     engage_gap_min=30, engage_from="2026-03-01")
    c = new_customer(db, "ZZC", min_onsite=60, min_remote=15, increment_min=6, premium_pct=0)
    d = new_customer(db, "ZZD", min_onsite=60, late_bill_days=90)
    e = one(db, "SELECT customer_id FROM customers WHERE cust_code = 'ZZE'")      # terms never keyed in
    same("every standard customer starts with its own number", len({a, b, c, d, e}), 5)

    def add(cust, start, end, **kw):
        site = {a: "ZZA-1", b: "ZZB-1", c: "ZZC-1", d: "ZZD-1", e: "ZZE-1"}[cust]
        return desk_save(db, **dict(dict(customer_id=cust, site=site, start_ts=start, end_ts=end), **kw))

    first = add(a, "2026-03-03 10:00", "2026-03-03 11:00")
    before = rows(db, "SELECT * FROM customers WHERE cust_code = 'ZZA'")[0]
    jobs_before = one(db, "SELECT COUNT(*) FROM jobs"), one(db, "SELECT COUNT(*) FROM rates")
    sync(path, folder, "ZZA,Test A renamed,2 Main St,Rome,NY,13440,new@test.example,30,Active")
    after = rows(db, "SELECT * FROM customers WHERE cust_code = 'ZZA'")[0]
    same("a changed customer keeps its number and billing terms (tickets 36, 38)", (after[0],) + after[10:], (before[0],) + before[10:])
    same("... and gets the new address, email and payment terms", after[2:10],
         ("Test A renamed", "2 Main St", "Rome", "NY", "13440", "new@test.example", 30, 1))
    sync(path, folder, "ZZA,Test A,,,,,,30,Closed")
    same("a closed customer is kept, inactive", one(db, "SELECT active FROM customers WHERE customer_id = ?", (a,)), 0)
    same("... with all its jobs and rates", (one(db, "SELECT COUNT(*) FROM jobs"), one(db, "SELECT COUNT(*) FROM rates")), jobs_before)
    sync(path, folder, "ZZA,Test A,,,,,,30,Active")
    same("a customer that reopens is the same customer", rows(db, "SELECT customer_id, active FROM customers WHERE cust_code = 'ZZA'"), [(a, 1)])
    db.execute("PRAGMA foreign_keys = ON")
    check("the database refuses to replace a customer (the old sync's way)", refused(
        db, db.execute, "INSERT OR REPLACE INTO customers (cust_code, name) VALUES ('ZZA', 'x')"))
    check("the database refuses to delete a customer with jobs", refused(db, db.execute, "DELETE FROM customers WHERE customer_id = ?", (a,)))
    db.execute("PRAGMA foreign_keys = OFF")     # as Desk leaves it

    print("\n-- Pricing (worked by hand; rates are $60/$80/$100 in 2025, $80/$100/$120 in 2026)")

    def price(job):
        return rows(db, "SELECT bill_min, hourly, prem_pct, amount FROM v_job_billable WHERE job_id = ?", (job,))[0]
    wrong = []
    for h in range(7, 17):                      # every start minute: an hour is an hour
        for m in range(60):
            s = datetime(2026, 2, 4, h, m)
            x = add(c, s.strftime("%Y-%m-%d %H:%M"), (s + timedelta(minutes=60)).strftime("%Y-%m-%d %H:%M"))
            if price(x)[0] != 60:
                wrong.append(s)
            db.execute("DELETE FROM jobs WHERE job_id = ?", (x,))
    db.commit()
    check("an hour is billed as an hour at all 600 start times (ticket 31)", not wrong, "%d are not" % len(wrong))
    for name, args, kw, want in (
        ("one minute over goes to the next quarter", (a, "2026-02-04 10:00", "2026-02-04 11:01"), {}, (75, 80, 0, 100)),
        ("six-minute increment", (c, "2026-02-04 10:00", "2026-02-04 11:07"), {}, (72, 80, 0, 96)),
        ("on-site minimum", (a, "2026-02-04 10:00", "2026-02-04 10:20"), {}, (60, 80, 0, 80)),
        ("half-hour phone minimum stays a half hour (ticket 39)", (a, "2026-02-04 10:00", "2026-02-04 10:08"), dict(mode="OPI"), (30, 80, 0, 40)),
        ("late cancel is billed at the minimum", (a, "2026-02-04 10:00", "2026-02-04 13:00"), dict(status="LCX"), (60, 80, 0, 80)),
        ("7:00 a.m. is not after hours", (a, "2026-02-04 07:00", "2026-02-04 08:00"), {}, (60, 80, 0, 80)),
        ("6:59 a.m. is", (a, "2026-02-04 06:59", "2026-02-04 07:59"), {}, (60, 80, 50, 120)),
        ("6:00 p.m. is", (a, "2026-02-04 18:00", "2026-02-04 19:00"), {}, (60, 80, 50, 120)),
        ("Saturday is", (a, "2026-02-07 10:00", "2026-02-07 11:00"), {}, (60, 80, 50, 120)),
        ("a holiday is", (a, "2026-02-16 10:00", "2026-02-16 11:00"), {}, (60, 80, 50, 120)),
        ("last day of a rate uses that rate", (a, "2025-12-31 10:00", "2025-12-31 11:00"), {}, (60, 60, 0, 60)),
        ("first day of the next uses the next", (a, "2026-01-02 10:00", "2026-01-02 11:00"), {}, (60, 80, 0, 80)),
        ("clocks go forward: 10 p.m. to 6 a.m. is 7 hours", (a, "2026-03-07 22:00", "2026-03-08 06:00"), {}, (420, 80, 50, 840)),

… (the rest is in the original file)
```
