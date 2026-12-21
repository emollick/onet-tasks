# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARQ-0217\_v1.3.sql

[Open the file](inputs/ARQ-0217_v1.3.sql) · SQL code, 2 KB

```
/* ---------------------------------------------------------------
   ARQ-0217   Recalled implant - patients to contact
   Version    1.3
   Client     Harborcreek Orthopaedic Hospital (HOH)
   Source     HOH JRX extract (SQLite)
   Written    2017-02-13  A. Warren
   Changed    2017-02-20  A. Warren   1.1 drop deceased
              2017-03-06  A. Warren   1.2 drop revised hips
              2019-03-04  K. Padilla  1.3 Corvane added 4 lots
   Purpose    One row per living patient with a Strand femoral head from
              a lot in Corvane recall RA-2017-02 and no later hip revision.
   --------------------------------------------------------------- */
WITH recall_lot(lot_no) AS (VALUES
    ('C101775'), ('C145248'), ('C165425'), ('C194752'), ('C207229'), ('C227045'),
    ('C269433'), ('C282461'), ('C292044'), ('C295345'), ('C312651'), ('C325969'),
    ('C338608'), ('C357915'), ('C431515'), ('C436148'), ('C439530'), ('C441716'),
    ('C467214'), ('C493423'), ('C515523'), ('C544287'), ('C576547'), ('C601177'),
    ('C617771'), ('C619072'), ('C694387'), ('C694621'), ('C721069'), ('C725250'),
    ('C731677'), ('C731885'), ('C746495'), ('C757089'), ('C811308'), ('C912815'),
    ('C925816'), ('C936893'), ('C950938'), ('C964586'), ('C965711')
),
idx AS (
  SELECT   l.mrn, MIN(l.surg_dt) AS implant_dt, MIN(l.lot_no) AS lot_no
  FROM     implant_log l
  WHERE    l.mfr = 'CORVANE'
    AND    l.lot_no IN (SELECT lot_no FROM recall_lot)
  GROUP BY l.mrn
)
SELECT   p.mrn, p.last_name, p.first_name, p.dob, p.addr1, p.city, p.state,
         p.zip, p.phone, i.implant_dt, i.lot_no
FROM     idx i
JOIN     patient p ON p.mrn = i.mrn
WHERE    p.death_dt IS NULL
  AND    p.mrn NOT IN (
           SELECT c.mrn
           FROM   prof_charge c
           WHERE  c.mrn = i.mrn
             AND  c.cpt IN ('27132','27134','27137','27138','27090','27091')
             AND  c.dos > i.implant_dt)
ORDER BY p.last_name, p.first_name;
```

## ARQ-0217\_v1.3\_archive\_record.docx

[Open the file](inputs/ARQ-0217_v1.3_archive_record.docx) · Word document, 37 KB

| **Query**        | ARQ-0217, Recalled implant: patients to contact         |
|------------------|---------------------------------------------------------|
| **Version**      | 1.3                                                     |
| **Replaces**     | 1.2 (March 6, 2017)                                     |
| **Client**       | Harborcreek Orthopaedic Hospital                        |
| **Requested by** | Marilyn Perkins, Director of Quality and Patient Safety |
| **Source**       | HOH JRX extract, SQLite                                 |
| **Author**       | Arthur Warren (1.0 to 1.2), Kavita Padilla (1.3)        |
| **Archived**     | March 4, 2019                                           |

#### Purpose

Lists living patients who received a Strand femoral head from a lot in Corvane recall RA-2017-02 and have had no hip revision since. The hospital uses the list to write to patients.

#### Parameters

recall_lot: 41 lot numbers from the Corvane notice of February 2017 and its addendum of February 2019.

#### Logic

Finds implant_log rows with manufacturer CORVANE and a lot on the list. Takes one row per MRN with the earliest surgery date. Drops patients with a date of death. Drops patients with a later professional charge for hip revision or removal: CPT 27132, 27134, 27137, 27138, 27090, 27091.

#### Changes in this version

Four lots added from the addendum. No change to logic.

#### Testing

Run on the extract of March 1, 2019. Returned 31 patients. Ten were checked against the OR sticker sheets and all ten were right.

#### Known limits

None recorded.

#### Runs

v1.2: March 6, 2017, letters mailed March 10, 2017. v1.3: March 4, 2019, letters mailed March 8, 2019.

## Corvane\_shipments\_acct40718.xlsx

[Open the file](inputs/Corvane_shipments_acct40718.xlsx) · Excel workbook, 13 KB

**Sheet: Shipments**

| Corvane Orthopaedics: shipment history by account |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account 40718, Harborcreek Orthopaedic Hospital |   |   |   |   |   |   |
| Catalog series HK310, HK320, SL720. Shipped 09/01/2011 to 05/01/2026. Run 05/04/2026. |   |   |   |   |   |   |
| Ship date | Order no. | Type | Catalog no. | Description | Lot | Qty |
| 2011-09-16 | SO-618218 | SHIP | HK310-3-11 | Halden Knee CR tibial insert, size 3, 11 mm | H081616 | 9 |
| 2011-09-23 | SO-618258 | SHIP | SL720-32-50 | Strand Hip acetabular liner, 32 mm ID, 50 mm shell | S097259 | 10 |
| 2011-09-26 | SO-618295 | SHIP | HK310-2-09 | Halden Knee CR tibial insert, size 2, 9 mm | H039857 | 7 |
| 2011-10-21 | SO-618306 | SHIP | SL720-28-50 | Strand Hip acetabular liner, 28 mm ID, 50 mm shell | S091476 | 7 |
| 2011-10-21 | SO-618332 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S040864 | 5 |
| 2011-11-14 | SO-618373 | SHIP | HK310-2-09 | Halden Knee CR tibial insert, size 2, 9 mm | H072311 | 10 |
| 2011-11-18 | SO-618406 | SHIP | HK320-4-11 | Halden Knee PS tibial insert, size 4, 11 mm | H050652 | 9 |
| 2011-12-09 | SO-618449 | SHIP | HK310-5-13 | Halden Knee CR tibial insert, size 5, 13 mm | H042672 | 9 |
| 2011-12-30 | SO-618489 | SHIP | HK310-3-09 | Halden Knee CR tibial insert, size 3, 9 mm | H073819 | 9 |
| 2011-12-30 | SO-618496 | SHIP | SL720-36-58 | Strand Hip acetabular liner, 36 mm ID, 58 mm shell | S034872 | 2 |
| 2012-01-13 | SO-618537 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S071644 | 4 |
| 2012-01-19 | SO-618540 | SHIP | HK310-4-11 | Halden Knee CR tibial insert, size 4, 11 mm | H046982 | 7 |
| 2012-01-27 | SO-618596 | SHIP | HK310-1-09 | Halden Knee CR tibial insert, size 1, 9 mm | H076064 | 3 |
| 2012-02-02 | SO-618629 | SHIP | SL720-32-52 | Strand Hip acetabular liner, 32 mm ID, 52 mm shell | S053910 | 4 |
| 2012-02-03 | SO-618648 | SHIP | HK310-5-13 | Halden Knee CR tibial insert, size 5, 13 mm | H081172 | 7 |
| 2012-02-10 | SO-618686 | SHIP | HK310-3-09 | Halden Knee CR tibial insert, size 3, 9 mm | H048722 | 3 |
| 2012-03-07 | SO-618703 | SHIP | HK320-3-11 | Halden Knee PS tibial insert, size 3, 11 mm | H045242 | 3 |
| 2012-04-04 | SO-618718 | SHIP | SL720-36-56 | Strand Hip acetabular liner, 36 mm ID, 56 mm shell | S038078 | 4 |
| 2012-04-09 | SO-618766 | SHIP | SL720-28-50 | Strand Hip acetabular liner, 28 mm ID, 50 mm shell | S045692 | 5 |
| 2012-04-12 | SO-618799 | SHIP | HK320-5-11 | Halden Knee PS tibial insert, size 5, 11 mm | H033844 | 4 |
| 2012-04-18 | SO-618836 | SHIP | HK320-5-11 | Halden Knee PS tibial insert, size 5, 11 mm | H091204 | 3 |
| 2012-05-24 | SO-618892 | SHIP | SL720-36-54 | Strand Hip acetabular liner, 36 mm ID, 54 mm shell | S055087 | 2 |
| 2012-06-08 | SO-618930 | SHIP | HK310-1-09 | Halden Knee CR tibial insert, size 1, 9 mm | H076064 | 4 |
| 2012-06-27 | SO-618963 | SHIP | HK310-3-09 | Halden Knee CR tibial insert, size 3, 9 mm | H028124 | 3 |
| 2012-07-13 | SO-618991 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S071644 | 5 |
| 2012-07-20 | SO-619034 | SHIP | HK310-2-09 | Halden Knee CR tibial insert, size 2, 9 mm | H052186 | 3 |
| 2012-07-20 | SO-619092 | SHIP | SL720-36-54 | Strand Hip acetabular liner, 36 mm ID, 54 mm shell | S056892 | 2 |
| 2012-08-28 | SO-619104 | SHIP | HK320-4-11 | Halden Knee PS tibial insert, size 4, 11 mm | H086593 | 2 |
| 2012-11-02 | SO-619121 | SHIP | HK310-3-11 | Halden Knee CR tibial insert, size 3, 11 mm | H022566 | 7 |
| 2012-11-05 | CR-619164 | RETURN | SL720-32-50 | Strand Hip acetabular liner, 32 mm ID, 50 mm shell | S097259 | 1 |
| 2012-12-07 | SO-619176 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S077778 | 3 |
| 2013-01-30 | SO-619234 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S022863 | 3 |
| 2013-02-06 | SO-619270 | SHIP | HK320-5-11 | Halden Knee PS tibial insert, size 5, 11 mm | H033844 | 5 |
| 2013-04-01 | SO-619297 | SHIP | HK320-4-11 | Halden Knee PS tibial insert, size 4, 11 mm | H086593 | 3 |
| 2013-05-10 | SO-619347 | SHIP | HK310-3-09 | Halden Knee CR tibial insert, size 3, 9 mm | H028124 | 4 |
| 2013-06-07 | SO-619350 | SHIP | SL720-36-56 | Strand Hip acetabular liner, 36 mm ID, 56 mm shell | S050853 | 2 |
| 2013-06-14 | SO-619395 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S080334 | 4 |
| 2013-07-08 | SO-619447 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S022863 | 4 |
| 2013-07-09 | SO-619454 | SHIP | HK310-3-09 | Halden Knee CR tibial insert, size 3, 9 mm | H048722 | 4 |
| 2013-07-22 | SO-619467 | SHIP | HK320-5-11 | Halden Knee PS tibial insert, size 5, 11 mm | H091204 | 4 |
| 2013-07-30 | SO-619518 | SHIP | SL720-32-50 | Strand Hip acetabular liner, 32 mm ID, 50 mm shell | S043156 | 8 |
| 2013-07-31 | SO-619558 | SHIP | HK320-3-11 | Halden Knee PS tibial insert, size 3, 11 mm | H059735 | 3 |
| 2013-09-20 | SO-619563 | SHIP | HK310-5-13 | Halden Knee CR tibial insert, size 5, 13 mm | H040873 | 6 |
| 2013-11-25 | CR-619585 | RETURN | SL720-32-50 | Strand Hip acetabular liner, 32 mm ID, 50 mm shell | S043156 | 1 |
| 2013-12-06 | SO-619637 | SHIP | HK320-3-09 | Halden Knee PS tibial insert, size 3, 9 mm | H096288 | 3 |
| 2013-12-06 | SO-619641 | SHIP | SL720-36-58 | Strand Hip acetabular liner, 36 mm ID, 58 mm shell | S087930 | 4 |
| 2013-12-16 | SO-619696 | SHIP | SL720-36-58 | Strand Hip acetabular liner, 36 mm ID, 58 mm shell | S034872 | 3 |
| 2013-12-27 | SO-619754 | SHIP | SL720-32-50 | Strand Hip acetabular liner, 32 mm ID, 50 mm shell | S059072 | 2 |
| 2014-01-24 | CR-619774 | RETURN | HK310-2-09 | Halden Knee CR tibial insert, size 2, 9 mm | H072311 | 1 |
| 2014-02-18 | SO-619807 | SHIP | HK320-5-11 | Halden Knee PS tibial insert, size 5, 11 mm | H083707 | 2 |
| 2014-03-07 | SO-619848 | SHIP | HK310-2-11 | Halden Knee CR tibial insert, size 2, 11 mm | H083454 | 1 |
| 2014-03-25 | SO-619897 | SHIP | SL720-36-52 | Strand Hip acetabular liner, 36 mm ID, 52 mm shell | S080334 | 5 |
| 2014-04-16 | SO-619956 | SHIP | SL720-36-56 | Strand Hip acetabular liner, 36 mm ID, 56 mm shell | S092664 | 2 |
| 2014-04-24 | SO-619983 | SHIP | HK320-4-13 | Halden Knee PS tibial insert, size 4, 13 mm | H027667 | 3 |
| 2014-05-06 | SO-620031 | SHIP | HK310-4-11 | Halden Knee CR tibial insert, size 4, 11 mm | H052962 | 10 |
| 2014-05-09 | SO-620084 | SHIP | SL720-32-52 | Strand Hip acetabular liner, 32 mm ID, 52 mm shell | S051380 | 2 |

… (131 more rows in the original file)

## HOH\_JRX\_data\_dictionary.xlsx

[Open the file](inputs/HOH_JRX_data_dictionary.xlsx) · Excel workbook, 8 KB

**Sheet: Feeds**

| HOH JRX extract: data dictionary |   |   |
|---|---|---|
| Kept by Daniel Butler, interfaces, Peninsula Registry Services. Revised 03/02/2026. |   |   |
| Table | Source at HOH | What to know |
| All | Nightly joint registry extract | SQLite file, one per Friday, named by date. Covers surgery from 01/01/2012. Same tables and columns every week. Dates are text, YYYY-MM-DD. All codes are text, stored as billed and without decimal points. |
| patient | Registration | One row per medical record number (MRN). mrn\_status is ACTIVE or RETIRED. A retired MRN keeps its row as it stood when it was retired. |
| mrn\_event | MPI desk (Carl Luna) | Every merge and unmerge, in event\_id order. MERGE: from\_mrn was retired into to\_mrn. UNMERGE: that merge was undone. Other tables keep the MRN that was in use on the day of service. They are not rewritten after a merge. |
| encounter | Hospital billing | Inpatient stays and outpatient visits. dsch\_disp is the UB-04 patient discharge status. |
| implant\_log | OR system | One row per item opened or logged in a case. Corrections are sent as a new row with the same case\_id and line\_no and the next ver. Earlier versions stay in the table. |
| implant\_log | OR system | Barcode scanning began 01/14/2019. A scanned line carries the raw label string in udi\_raw, and cat\_no and lot\_no are empty. Lines are still typed by hand when the scanner is down. |
| implant\_log | OR system | The OR system was replaced between 07/11/2016 and 08/19/2016. Cases in those weeks were recorded on paper. Materials staff keyed them afterwards from the sheets on file. |
| prof\_charge | Physician group billing | Surgeon and assistant charges from Harborcreek Orthopaedic Associates only. Two independent surgeons bill through their own offices and send us nothing. |
| fac\_proc | Hospital coding | Procedure codes from inpatient hospital claims. Outpatient surgery has no rows here. code\_sys 9 is ICD-9-CM, code\_sys 0 is ICD-10-PCS. |
| diagnosis | Hospital coding | Diagnosis codes for every encounter. code\_sys 9 is ICD-9-CM, code\_sys 0 is ICD-10-CM. |

**Sheet: Columns**

| Table | Column | Meaning |
|---|---|---|
| patient | mrn | Medical record number, 7 digits with leading zeros |
| patient | last\_name, first\_name, dob, sex | Demographics |
| patient | addr1, city, state, zip, phone | Last address and phone held on this MRN |
| patient | death\_dt | Date of death if registration has been told of it |
| patient | mrn\_status | ACTIVE or RETIRED |
| mrn\_event | event\_id, event\_dt | Sequence number and date |
| mrn\_event | event\_type | MERGE or UNMERGE |
| mrn\_event | from\_mrn, to\_mrn | MRN retired, MRN kept |
| encounter | enc\_id, mrn | Encounter number and MRN |
| encounter | adm\_dt, dsch\_dt | Admission and discharge dates |
| encounter | pt\_class | I inpatient, O outpatient |
| encounter | dsch\_disp | UB-04 patient discharge status, two digits |
| implant\_log | log\_id | Row number |
| implant\_log | case\_id, line\_no, ver | Case, line within the case, version of that line |
| implant\_log | mrn, surg\_dt | MRN and date of surgery |
| implant\_log | side | R or L. Empty if the nurse left it blank |
| implant\_log | mfr | Manufacturer |
| implant\_log | cat\_no, lot\_no | As typed from the label sticker |
| implant\_log | udi\_raw | As read by the scanner. Some labels are read with brackets around the identifiers, some without. Where the label has a separator (ASCII 29) it is kept |
| implant\_log | item\_desc | Item master description |
| implant\_log | disp\_cd | I implanted, W opened and wasted, R returned to shelf unopened, X taken out of the patient |
| implant\_log | qty | Quantity |
| implant\_log | entered\_by | Staff initials or workstation |
| prof\_charge | chg\_id, mrn, dos | Charge number, MRN, date of service |
| prof\_charge | cpt | CPT code |
| prof\_charge | mod1, mod2, mod3 | CPT modifiers, in the order billed |
| prof\_charge | rend\_prov | Provider number |
| prof\_charge | chg\_status | P posted, V voided |
| fac\_proc | enc\_id, seq, mrn, proc\_dt | Encounter, sequence, MRN, date of procedure |
| fac\_proc | code\_sys, code | 9 or 0, and the procedure code |
| diagnosis | enc\_id, seq, mrn, dx\_dt | Encounter, sequence, MRN, date |
| diagnosis | code\_sys, code | 9 or 0, and the diagnosis code |

## HOH\_JRX\_extract\_20260508.db

[Open the file](inputs/HOH_JRX_extract_20260508.db) · SQLite database, 2.1 MB

**Table: patient** (1,816 rows)

| mrn | last\_name | first\_name | dob | sex | addr1 | city | state | zip | phone | death\_dt | mrn\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0102234 | DOUGHERTY | LEONARD | 1943-09-14 | M | 7992 Depot Rd | Erie | PA | 16509 | 814-555-5653 |   | ACTIVE |
| 0102252 | FIORELLI | CHESTER | 1942-08-22 | M | 2739 E Lake Rd | Ashtabula | OH | 44004 | 440-555-2883 |   | ACTIVE |
| 0102337 | ZURN | GERALD | 1949-05-24 | M | 4473 Poplar St | Union City | PA | 16438 | 814-555-3992 |   | ACTIVE |
| 0102549 | WEBER | SHARON | 1968-06-02 | F | 8135 Hershey Rd | Waterford | PA | 16441 | 814-555-6236 |   | ACTIVE |
| 0102584 | JOBES | REGINA | 1955-03-26 | F | 2463 Shannon Rd | North East | PA | 16428 | 814-555-1251 |   | ACTIVE |
| 0102641 | LEWANDOWSKI | PHILIP | 1957-06-13 | M | 9180 Greengarden Blvd | Girard | PA | 16417 | 814-555-1706 |   | ACTIVE |
| 0102715 | HAMMOND | RALPH | 1945-08-13 | M | 7464 Myrtle St | Erie | PA | 16509 | 814-555-3257 |   | RETIRED |
| 0102745 | PRATT | DOLORES | 1952-07-30 | F | 7547 Station Rd | Fairview | PA | 16415 | 814-555-0948 |   | ACTIVE |
| 0102747 | BURDICK | REGINA | 1944-01-31 | F | 2437 Greengarden Blvd | Erie | PA | 16511 | 814-555-5993 |   | ACTIVE |
| 0102764 | TOMCZAK | MARLENE | 1948-05-29 | F | 6361 Depot Rd | Erie | PA | 16502 | 814-555-5746 |   | ACTIVE |
| 0102774 | SECHRIST | ROSEMARY | 1937-11-14 | F | 5350 Cherry St | Waterford | PA | 16441 | 814-555-4044 |   | ACTIVE |
| 0102909 | YOST | THE | 1937-11-23 | F | 800 W 26th St | North East | PA | 16428 | 814-555-2648 |   | ACTIVE |
| 0102946 | CARLSON | GLORIA | 1967-11-11 | F | 1215 Wattsburg Rd | Erie | PA | 16502 | 814-555-2960 |   | ACTIVE |
| 0102969 | FILIPKOWSKI | EARL | 1971-12-17 | M | 7191 Plum St | Meadville | PA | 16335 | 814-555-3883 |   | ACTIVE |
| 0103002 | FARRELL | CONSTANCE | 1943-02-16 | F | 3850 Sassafras St | Waterford | PA | 16441 | 814-555-4542 |   | ACTIVE |

… (1,801 more rows in the original file)

**Table: mrn\_event** (60 rows)

| event\_id | event\_dt | event\_type | from\_mrn | to\_mrn |
|---|---|---|---|---|
| 3100 | 2013-01-09 | MERGE | 0158752 | 0129745 |
| 3101 | 2013-05-24 | MERGE | 0141869 | 0126127 |
| 3102 | 2013-08-13 | MERGE | 0158009 | 0103788 |
| 3103 | 2013-09-03 | MERGE | 0107973 | 0142403 |
| 3104 | 2014-04-30 | MERGE | 0119410 | 0141008 |
| 3105 | 2014-05-06 | MERGE | 0132834 | 0180563 |
| 3106 | 2014-05-08 | MERGE | 0109376 | 0135997 |
| 3107 | 2014-06-16 | MERGE | 0160034 | 0154668 |
| 3108 | 2015-01-29 | MERGE | 0166526 | 0184671 |
| 3109 | 2015-02-12 | MERGE | 0171754 | 0139686 |
| 3110 | 2015-04-08 | MERGE | 0121808 | 0174798 |
| 3111 | 2015-04-30 | MERGE | 0140259 | 0123141 |
| 3112 | 2015-06-16 | MERGE | 0121500 | 0114546 |
| 3113 | 2015-07-07 | MERGE | 0153021 | 0106110 |
| 3114 | 2015-09-16 | MERGE | 0184671 | 0103269 |

… (45 more rows in the original file)

**Table: encounter** (3,743 rows)

| enc\_id | mrn | adm\_dt | dsch\_dt | pt\_class | dsch\_disp |
|---|---|---|---|---|---|
| E700000 | 0165125 | 2012-01-05 | 2012-01-06 | I | 06 |
| E700007 | 0118734 | 2012-01-09 | 2012-01-12 | I | 01 |
| E700014 | 0126510 | 2012-01-10 | 2012-01-13 | I | 06 |
| E700021 | 0145538 | 2012-01-13 | 2012-01-14 | I | 06 |
| E700028 | 0177023 | 2012-01-16 | 2012-01-19 | I | 01 |
| E700035 | 0135390 | 2012-01-17 | 2012-01-21 | I | 01 |
| E700042 | 0134558 | 2012-01-18 | 2012-01-20 | I | 06 |
| E700049 | 0171452 | 2012-01-24 | 2012-01-27 | I | 01 |
| E700056 | 0152386 | 2012-01-25 | 2012-01-28 | I | 06 |
| E700063 | 0141652 | 2012-01-27 | 2012-01-28 | I | 03 |
| E700070 | 0158908 | 2012-01-30 | 2012-02-02 | I | 06 |
| E700077 | 0181288 | 2012-01-30 | 2012-02-02 | I | 06 |
| E700084 | 0174549 | 2012-01-31 | 2012-02-01 | I | 06 |
| E700091 | 0184685 | 2012-02-09 | 2012-02-12 | I | 06 |
| E700098 | 0178263 | 2012-02-14 | 2012-02-17 | I | 06 |

… (3,728 more rows in the original file)

**Table: implant\_log** (10,172 rows)

| log\_id | case\_id | line\_no | ver | mrn | surg\_dt | side | mfr | cat\_no | lot\_no | udi\_raw | item\_desc | disp\_cd | qty | entered\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 200002 | C12-00002 | 1 | 1 | 0165125 | 2012-01-05 | L | BEXLEY MEDICAL | BX-268-90 | G45R490 |   | BEXLEY FEM CMPNT SZ 5 | I | 1 | or2 |
| 200004 | C12-00002 | 2 | 1 | 0165125 | 2012-01-05 | L | BEXLEY MEDICAL | BX-287-51 | B31K534 |   | BEXLEY TIB BASE SZ 5 | I | 1 | lbd |
| 200008 | C12-00002 | 3 | 1 | 0165125 | 2012-01-05 | L | BEXLEY MEDICAL | BX-500-80 | B35M378 |   | BEXLEY PAT DOME 35MM | I | 1 | jrs |
| 200010 | C12-00002 | 4 | 1 | 0165125 | 2012-01-05 | L | BEXLEY MEDICAL | BX-81396 | E42M866 |   | BEXLEY TIB BEARING SZ 5 12MM | I | 1 | or2 |
| 200013 | C12-00002 | 5 | 1 | 0165125 | 2012-01-05 | L |   | CMT-40 | 1999 |   | BONE CEMENT 40G | I | 1 | mhc |
| 200016 | C12-00004 | 1 | 1 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | BX-991-16 | A74P186 |   | BEXLEY ACET CUP 54 | I | 1 | or2 |
| 200018 | C12-00004 | 2 | 1 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | BX-732-10 | F94N68 |   | BEXLEY HIP STEM 4 | I | 1 | mhc |
| 200023 | C12-00004 | 3 | 1 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | BX-402-83 | F22P350 |   | BEXLEY HEAD 32 BIOLOX | I | 1 | mhc |
| 200026 | C12-00004 | 4 | 1 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | BX-51382 | E15P380 |   | BEXLEY ACET LINER 32 10DEG | I | 1 | or2 |
| 200029 | C12-00004 | 5 | 1 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | SCR-6525 | A66M980 |   | CANC SCREW 6.5 X 25 | I | 1 | jrs |
| 200032 | C12-00004 | 2 | 2 | 0118734 | 2012-01-09 | L | BEXLEY MEDICAL | BX-732-10 | F94N684 |   | BEXLEY HIP STEM 4 | I | 1 | mhc |
| 200034 | C12-00005 | 1 | 1 | 0126510 | 2012-01-10 | L | CORVANE | SF457-96 | C296962 |   | STRAND ACET SHELL 50MM | I | 1 | or2 |
| 200036 | C12-00005 | 2 | 1 | 0126510 | 2012-01-10 | L | CORVANE | SF964-25 | C408884 |   | STRAND FEM STEM SZ 1 | I | 1 | lbd |
| 200039 | C12-00005 | 3 | 1 | 0126510 | 2012-01-10 | L | CORVANE | SF711-20 | C101775 |   | STRAND FEM HEAD 36MM CER | I | 1 | mhc |
| 200043 | C12-00005 | 4 | 1 | 0126510 | 2012-01-10 | L | CORVANE | SL740-36-50 | C813065 |   | STRAND VE ACET LINER 36MM ID 50MM SHELL | I | 1 | or2 |

… (10,157 more rows in the original file)

**Table: prof\_charge** (3,842 rows)

| chg\_id | mrn | dos | cpt | mod1 | mod2 | mod3 | rend\_prov | chg\_status |
|---|---|---|---|---|---|---|---|---|
| 500000 | 0165125 | 2012-01-05 | 27447 | LT |   |   | 1136 | P |
| 500001 | 0118734 | 2012-01-09 | 27130 | LT |   |   | 1142 | P |
| 500002 | 0126510 | 2012-01-10 | 27130 | LT |   |   | 1142 | P |
| 500003 | 0145538 | 2012-01-13 | 27447 | RT |   |   | 1136 | P |
| 500004 | 0135390 | 2012-01-17 | 27447 | LT |   |   | 1142 | P |
| 500005 | 0134558 | 2012-01-18 | 27130 | LT |   |   | 1120 | P |
| 500006 | 0171452 | 2012-01-24 | 27447 | LT |   |   | 1136 | P |
| 500007 | 0152386 | 2012-01-25 | 27130 | LT |   |   | 1142 | P |
| 500008 | 0141652 | 2012-01-27 | 27447 | RT |   |   | 1120 | P |
| 500009 | 0158908 | 2012-01-30 | 27447 | LT |   |   | 1120 | P |
| 500010 | 0158908 | 2012-01-30 | 27447 | LT | AS |   | 2218 | P |
| 500011 | 0181288 | 2012-01-30 | 27130 | RT |   |   | 1120 | P |
| 500012 | 0174549 | 2012-01-31 | 27130 | LT |   |   | 1136 | P |
| 500013 | 0184685 | 2012-02-09 | 27130 | LT |   |   | 1120 | P |
| 500014 | 0178263 | 2012-02-14 | 27130 | LT |   |   | 1117 | P |

… (3,827 more rows in the original file)

**Table: fac\_proc** (1,678 rows)

| enc\_id | seq | mrn | proc\_dt | code\_sys | code |
|---|---|---|---|---|---|
| E700000 | 1 | 0165125 | 2012-01-05 | 9 | 8154 |
| E700007 | 1 | 0118734 | 2012-01-09 | 9 | 8151 |
| E700014 | 1 | 0126510 | 2012-01-10 | 9 | 8151 |
| E700021 | 1 | 0145538 | 2012-01-13 | 9 | 8154 |
| E700028 | 1 | 0177023 | 2012-01-16 | 9 | 8151 |
| E700035 | 1 | 0135390 | 2012-01-17 | 9 | 8154 |
| E700042 | 1 | 0134558 | 2012-01-18 | 9 | 8151 |
| E700049 | 1 | 0171452 | 2012-01-24 | 9 | 8154 |
| E700056 | 1 | 0152386 | 2012-01-25 | 9 | 8151 |
| E700063 | 1 | 0141652 | 2012-01-27 | 9 | 8154 |
| E700070 | 1 | 0158908 | 2012-01-30 | 9 | 8154 |
| E700077 | 1 | 0181288 | 2012-01-30 | 9 | 8151 |
| E700084 | 1 | 0174549 | 2012-01-31 | 9 | 8151 |
| E700091 | 1 | 0184685 | 2012-02-09 | 9 | 8151 |
| E700098 | 1 | 0178263 | 2012-02-14 | 9 | 8151 |

… (1,663 more rows in the original file)

**Table: diagnosis** (8,067 rows)

| enc\_id | seq | mrn | dx\_dt | code\_sys | code |
|---|---|---|---|---|---|
| E700000 | 1 | 0165125 | 2012-01-05 | 9 | 71536 |
| E700000 | 2 | 0165125 | 2012-01-05 | 9 | 53081 |
| E700000 | 3 | 0165125 | 2012-01-05 | 9 | 4019 |
| E700007 | 1 | 0118734 | 2012-01-09 | 9 | 71535 |
| E700007 | 2 | 0118734 | 2012-01-09 | 9 | 2724 |
| E700007 | 3 | 0118734 | 2012-01-09 | 9 | 4019 |
| E700014 | 1 | 0126510 | 2012-01-10 | 9 | 71535 |
| E700014 | 2 | 0126510 | 2012-01-10 | 9 | 25000 |
| E700014 | 3 | 0126510 | 2012-01-10 | 9 | 2724 |
| E700021 | 1 | 0145538 | 2012-01-13 | 9 | 71536 |
| E700021 | 2 | 0145538 | 2012-01-13 | 9 | 4019 |
| E700021 | 3 | 0145538 | 2012-01-13 | 9 | 25000 |
| E700028 | 1 | 0177023 | 2012-01-16 | 9 | 71535 |
| E700028 | 2 | 0177023 | 2012-01-16 | 9 | 25000 |
| E700028 | 3 | 0177023 | 2012-01-16 | 9 | 4019 |

… (8,052 more rows in the original file)

## HOH\_shelf\_count\_2026-05-05.xlsx

[Open the file](inputs/HOH_shelf_count_2026-05-05.xlsx) · Excel workbook, 6 KB

**Sheet: Shelf count 5 May**

| OR implant room: Corvane poly count |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted 05/05/2026 by Marvin Cooper, OR Materials. Everything Corvane with poly in it, recalled or not. |   |   |   |   |   |
| Bin | Catalog no. | Lot | Expires | Qty | Note |
| K01 | HK310-1-09 | H044071 | 2029-07-05 | 1 |   |
| K02 | HK310-1-09 | H024694 | 2032-09-07 | 1 |   |
| K03 | HK310-1-09 | H050904 | 2028-12-05 | 2 |   |
| K04 | HK310-2-09 | H069949 | 2030-02-16 | 1 | back of bin |
| K05 | HK310-2-11 | H021051 | 2029-04-08 | 1 |   |
| K06 | HK310-3-11 | H063270 | 2031-04-21 | 1 |   |
| K07 | HK310-4-11 | H049518 | 2033-12-23 | 1 |   |
| K08 | HK310-5-13 | H055153 | 2034-04-14 | 1 |   |
| K09 | HK320-2-09 | H088236 | 2029-01-12 | 1 |   |
| K01 | HK320-2-09 | H039325 | 2029-01-02 | 1 |   |
| K02 | HK320-2-09 | H048187 | 2029-07-10 | 1 |   |
| K03 | HK320-3-11 | H031075 | 2029-08-28 | 1 | box corner crushed |
| K04 | HK320-3-11 | H051568 | 2031-03-22 | 1 |   |
| K05 | HK320-3-11 | H028753 | 2029-12-26 | 1 |   |
| K06 | HK320-4-13 | H047758 | 2028-02-22 | 1 |   |
| K07 | HK320-5-11 | H063925 | 2028-05-31 | 1 |   |
| K08 | HK330-3-11 | C415712 | 2034-05-18 | 2 |   |
| K09 | HK330-4-09 | C812278 | 2033-05-17 | 1 |   |
| H01 | SL720-28-50 | S084660 | 2028-03-16 | 1 |   |
| H02 | SL720-28-50 | S046368 | 2034-07-07 | 1 |   |
| H03 | SL720-32-50 | S078712 | 2028-05-29 | 2 |   |
| H04 | SL720-32-50 | S026764 | 2028-05-22 | 2 |   |
| H05 | SL720-36-54 | S020885 | 2030-02-13 | 1 |   |
| H06 | SL720-36-54 | S068623 | 2028-07-11 | 1 |   |
| H07 | SL720-36-56 | S022254 | 2028-12-25 | 1 |   |
| H08 | SL720-36-56 | S023192 | 2028-02-04 | 1 |   |
| H09 | SL740-32-50 | C455370 | 2031-07-15 | 1 |   |
| H01 | SL740-32-50 | C163519 | 2031-06-14 | 3 |   |
| H02 | SL740-36-52 | C745710 | 2032-01-15 | 2 |   |
|   |   |   | Total | 36 |   |

## QL-STD-04\_query\_library\_standard.docx

[Open the file](inputs/QL-STD-04_query_library_standard.docx) · Word document, 37 KB

QL-STD-04. In force from January 14, 2025. Owner: Kavita Padilla, query library, Peninsula Registry Services, Erie, PA.

#### 1. What the library is for

Clients rerun archived queries for years after the person who wrote them has moved on. A query goes into the archive only when someone who has never seen it can run it, read it and trust the answer.

#### 2. Versions

Archived versions are never edited or deleted. A change to the logic takes the next whole number. A change only to parameters takes the next decimal.

File name: query number, underscore, version, such as ARQ-0217_v1.3.sql.

#### 3. The script

The header states the query number, version, client, source, author, dates, purpose and change history.

Parameters sit together at the top of the script: product and lot lists, code lists, dates. Nobody should have to edit the logic to rerun it or to add a lot.

Code lists name the code system and say in a comment what each code means here. A retired code stays in the list for as long as the extract holds dates on which it was valid.

No patient, case or row may be written into the script as an exception. If one record needs special handling, write a rule or put it on the review list.

The script must run from start to finish on the weekly extract opened read-only, with no other files and no add-ins. Temporary tables and views are allowed.

Output has a fixed sort order and gives the same answer each time it is run on the same file.

#### 4. Testing

Before archiving, run the outgoing version with the new parameters as well as the new version. Record both counts and account for the difference, by reason.

Reconcile to a source outside the extract where one exists.

#### 5. The archive record

Each version has an archive record under the headings used in the last one. The record must be enough for a successor to maintain the query. Known limits are stated plainly, with the number of records they touch.

If testing turns up a fault in an archived version, the record says which past runs it could have affected.

## RA-2026-07\_recall\_notice.pdf

[Open the file](inputs/RA-2026-07_recall_notice.pdf) · PDF, 16 KB

```
--- page 1 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 1
URGENT: MEDICAL DEVICE RECALL
Recall RA-2026-07
March 24, 2026
To: Director of Quality and Patient Safety; Operating Room Materials Manager
Harborcreek Orthopaedic Hospital, Harborcreek, PA (Account 40718)
Products: Halden Knee tibial inserts, HK310 and HK320 series
Strand Hip acetabular liners, SL720 series
Why we are writing
Corvane is recalling certain lots of polyethylene tibial inserts and acetabular liners. These lots were sealed in
vacuum bags that lack one of the specified oxygen barrier layers. Polyethylene stored in these bags can
oxidize on the shelf. Oxidized inserts and liners may wear early, crack or cause bone loss around the
implant, and may need to be revised sooner than expected.
The metal, ceramic and cemented parts of the Halden and Strand systems are packaged differently and are
not part of this recall. HK330 and SL740 vitamin E products are not part of this recall.
Which units are affected
A unit is affected if its catalog number is in Appendix A and its catalog number and lot number appear
together in Appendix B. Other lots with the same catalog numbers were packed in conforming bags. They
are not affected, whatever their age.
What we ask you to do
1. Stop using affected units. Remove them from your shelves and hold them for collection.
2. Identify every patient in whom an affected insert or liner was implanted and is still in place, and contact
them. Patients should be told about the recall and offered a review with their surgeon. We do not recommend
removing a well functioning implant that shows no sign of wear.
3. Contact patients in this order. Priority 1: the unit was implanted more than five years after its sterilization
date in Appendix B. Priority 2: all others. Where a patient has more than one affected unit in place, use the
higher priority.
4. Return the reply form on the next page by May 22, 2026, even if you hold no affected units.
This recall is being made with the knowledge of the U.S. Food and Drug Administration.
Tammy Rose
Field Action Coordinator, Corvane Orthopaedics

--- page 2 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 2
Reply form, recall RA-2026-07
Report units, not patients. Every affected unit shipped to your account must appear on one line, and on one
line only. Lines B to H must add up to line A.
Line
Count of affected units
What belongs here
Units
A
Received
All affected units shipped to your account, before returns.
B
Returned to Corvane
Sent back unused and credited before this notice.
C
On hand
Unused, on your shelves or in quarantine.
D
Opened, not implanted
Opened in the operating room and discarded.
E
Implanted, since removed
The affected insert or liner itself has been taken out. Count the unit
here even if the patient has since died.
F
Implanted, patient deceased
The patient has died and the unit was not removed before death.
G
Implanted, in place
The patient is living and the unit is in place. Include any unit whose
removal you cannot confirm.
H
Not located
Received but not traced to any line above. Include any unit whose
lot number you cannot confirm from your records.
Account number: 40718
Completed by: ________________________   Title: __________________   Date: ____________
Send counts only. Do not send patient names, record numbers, dates of birth or dates of surgery to Corvane.
If we need details of an individual case we will ask for them through the complaint process.

--- page 3 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 3
Appendix A. Catalog numbers
GTIN is the number carried in the barcode on the unit label.
Catalog no.
Description
GTIN
HK310-1-09
Halden Knee CR tibial insert, size 1, 9 mm
00850417310373
HK310-2-09
Halden Knee CR tibial insert, size 2, 9 mm
00850417310748
HK310-2-11
Halden Knee CR tibial insert, size 2, 11 mm
00850417311110
HK310-3-09
Halden Knee CR tibial insert, size 3, 9 mm
00850417311486
HK310-3-11
Halden Knee CR tibial insert, size 3, 11 mm
00850417311851
HK310-4-11
Halden Knee CR tibial insert, size 4, 11 mm
00850417312223
HK310-5-13
Halden Knee CR tibial insert, size 5, 13 mm
00850417312599
HK320-2-09
Halden Knee PS tibial insert, size 2, 9 mm
00850417312964
HK320-3-09
Halden Knee PS tibial insert, size 3, 9 mm
00850417313336
HK320-3-11
Halden Knee PS tibial insert, size 3, 11 mm
00850417313701
HK320-4-11
Halden Knee PS tibial insert, size 4, 11 mm
00850417314074
HK320-4-13
Halden Knee PS tibial insert, size 4, 13 mm
00850417314449
HK320-5-11
Halden Knee PS tibial insert, size 5, 11 mm
00850417314814
SL720-28-50
Strand Hip acetabular liner, 28 mm ID, 50 mm shell
00850417315187
SL720-32-50
Strand Hip acetabular liner, 32 mm ID, 50 mm shell
00850417315552
SL720-32-52
Strand Hip acetabular liner, 32 mm ID, 52 mm shell
00850417315927
SL720-36-52
Strand Hip acetabular liner, 36 mm ID, 52 mm shell
00850417316290
SL720-36-54
Strand Hip acetabular liner, 36 mm ID, 54 mm shell
00850417316665
SL720-36-56
Strand Hip acetabular liner, 36 mm ID, 56 mm shell
00850417317037
SL720-36-58
Strand Hip acetabular liner, 36 mm ID, 58 mm shell
00850417317402

--- page 4 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 4
Appendix B. Affected lots
176 lots, listed by catalog number, then sterilization date (MM/DD/YYYY).
Catalog no.
Lot
Sterilized
Catalog no.
Lot
Sterilized
HK310-1-09
H076064
03/01/2010
HK310-3-09
H062000
01/17/2019
HK310-1-09
H047639
04/10/2012
HK310-3-11
H090217
04/18/2012
HK310-1-09
H070105
01/10/2013
HK310-3-11
H022566
05/03/2012
HK310-1-09
H037787
05/23/2013
HK310-3-11
H060197
06/03/2013
HK310-1-09
H061318
10/05/2013
HK310-3-11
H058947
09/08/2014
HK310-1-09
H025989
01/10/2017
HK310-3-11
H073401
07/26/2015
HK310-1-09
H074233
03/05/2017
HK310-3-11
H038416
11/24/2017
HK310-1-09
H044071
07/05/2019
HK310-4-11
H049786
12/20/2010
HK310-1-09
H032251
07/28/2019
HK310-4-11
H046982
11/24/2011
HK310-1-09
H020470
02/12/2020
HK310-4-11
H071991
09/12/2012
HK310-2-09
H067036
02/27/2010
HK310-4-11
H068821
02/01/2013
HK310-2-09
H095881
05/01/2010
HK310-4-11
H024960
02/10/2013
HK310-2-09
H039857
05/09/2011
HK310-4-11
H093337
07/19/2013
HK310-2-09
H094434
11/13/2011
HK310-4-11
H045927
10/31/2014
HK310-2-09
H052186
05/14/2012
HK310-4-11
H027245
06/28/2015
HK310-2-09
H071884
06/03/2012
HK310-4-11
H077020
08/06/2016
HK310-2-09
H039212
01/20/2015
HK310-5-13
H081172
02/03/2010
HK310-2-09
H067489
12/27/2015
HK310-5-13
H079617
01/20/2011
HK310-2-09
H021415
02/19/2017
HK310-5-13
H040873
07/01/2013
HK310-2-09
H086412
01/29/2019
HK310-5-13
H053443
10/20/2013
HK310-2-09
H051239
02/12/2019
HK310-5-13
H075456
11/15/2013
HK310-2-09
H054714
07/17/2019
HK310-5-13
H037121
06/23/2014
HK310-2-09
H069430
05/20/2020
HK310-5-13
H093909
10/18/2014
HK310-2-11
H080621
06/28/2011
HK310-5-13
H097493
08/24/2016
HK310-2-11
H032194
11/11/2014
HK310-5-13
H032828
08/09/2017
HK310-2-11
H062519
02/21/2015
HK310-5-13
H094116
08/18/2018
HK310-2-11
H045604
06/13/2015
HK310-5-13
H080244
06/21/2020
HK310-2-11
H036635
02/09/2016
HK320-2-09
H035117
03/31/2016
HK310-2-11
H035698
09/08/2018
HK320-2-09
H068780
08/03/2016
HK310-2-11
H043268
03/04/2019
HK320-2-09
H063306
04/12/2017
HK310-2-11
H088741
07/01/2020
HK320-2-09
H055838
04/01/2018
HK310-3-09
H048722
05/13/2010
HK320-2-09
H039325
01/02/2019
HK310-3-09
H028124
10/23/2011
HK320-2-09
H088236
01/12/2019
HK310-3-09
H057422
07/09/2012
HK320-2-09
H021847
05/02/2019
HK310-3-09
H029601
12/14/2013
HK320-3-09
H030166
05/07/2013
HK310-3-09
H040940
03/11/2014
HK320-3-09
H096288
10/08/2013
HK310-3-09
H028362
08/05/2014
HK320-3-09
H079565
07/23/2016
HK310-3-09
H071440
10/01/2014
HK320-3-09
H020012
11/03/2016

--- page 5 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 5
Catalog no.
Lot
Sterilized
Catalog no.
Lot
Sterilized
HK320-3-09
H050887
04/17/2020
SL720-28-50
S034599
01/14/2019
HK320-3-09
H025043
05/14/2020
SL720-32-50
S043156
10/22/2012
HK320-3-11
H045242
09/19/2010
SL720-32-50
S078285
02/21/2013
HK320-3-11
H084769
11/20/2012
SL720-32-50
S059072
06/09/2013
HK320-3-11
H059735
05/15/2013
SL720-32-50
S087216
05/16/2014
HK320-3-11
H047897
10/23/2015
SL720-32-50
S045421
05/28/2014
HK320-3-11
H048463
07/25/2018
SL720-32-50
S039948
01/04/2017
HK320-3-11
H031075
08/28/2019
SL720-32-50
S042723
10/08/2017
HK320-3-11
H039441
09/14/2019
SL720-32-50
S088550
01/03/2018
HK320-4-11
H067355
03/21/2010
SL720-32-50
S032304
06/22/2019
HK320-4-11
H049045
04/07/2010
SL720-32-50
S094942
09/03/2019
HK320-4-11
H091695
05/26/2012
SL720-32-50
S063028
10/25/2019
HK320-4-11
H086593
07/03/2012
SL720-32-50
S021404
03/26/2020
HK320-4-11
H097147
09/09/2014
SL720-32-52
S089537
03/03/2010
HK320-4-11
H090938
02/16/2016
SL720-32-52
S089258
06/06/2010
HK320-4-13
H033559
05/02/2012
SL720-32-52
S053229
03/13/2011
HK320-4-13
H027667
09/29/2013
SL720-32-52
S085462
07/25/2012
HK320-4-13
H096324
07/17/2014
SL720-32-52
S082352
10/21/2012
HK320-4-13
H042765
03/02/2015
SL720-32-52
S051380
01/17/2013
HK320-4-13
H033973
06/08/2016
SL720-32-52
S036031
06/19/2013
HK320-4-13
H031581
09/20/2017
SL720-32-52
S040636
09/09/2013
HK320-4-13
H055367
10/03/2017
SL720-32-52
S086045
03/01/2015
HK320-4-13
H060859
05/02/2018
SL720-32-52
S040183
03/23/2016
HK320-5-11
H098548
02/20/2012
SL720-32-52
S056237
06/16/2018
HK320-5-11
H083707
12/23/2013
SL720-32-52
S046929
10/18/2019
HK320-5-11
H021680
04/22/2018
SL720-36-52
S040864
03/12/2011
HK320-5-11
H063925
05/31/2018
SL720-36-52
S077778
10/17/2012
HK320-5-11
H073624
12/11/2019
SL720-36-52
S076549
11/04/2012
HK320-5-11
H045016
01/27/2020
SL720-36-52
S078831
03/21/2014
SL720-28-50
S098357
02/23/2010
SL720-36-52
S023979
06/01/2015
SL720-28-50
S045692
01/19/2012
SL720-36-52
S080965
07/17/2015
SL720-28-50
S076303
06/04/2013
SL720-36-52
S083175
09/22/2015
SL720-28-50
S020551
06/18/2013
SL720-36-52
S030525
05/20/2016
SL720-28-50
S089313
08/31/2013
SL720-36-52
S033274
07/11/2016
SL720-28-50
S067208
10/07/2014
SL720-36-54
S027433
08/10/2010
SL720-28-50
S061003
02/21/2016
SL720-36-54
S055087
04/18/2011
SL720-28-50
S058538
03/16/2016
SL720-36-54
S056892
04/03/2012
SL720-28-50
S084660
03/16/2018
SL720-36-54
S058604
07/09/2013

--- page 6 of 6 ---
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07, March 24, 2026
Page 6
Catalog no.
Lot
Sterilized
Catalog no.
Lot
Sterilized
SL720-36-54
S022349
04/21/2014
SL720-36-58
S047803
06/11/2010
SL720-36-54
S080142
10/27/2015
SL720-36-58
S033627
06/25/2010
SL720-36-54
S067591
06/17/2016
SL720-36-58
S062442
09/28/2010
SL720-36-54
S072040
09/20/2019
SL720-36-58
S091167
09/04/2011
SL720-36-56
S038078
04/21/2011
SL720-36-58
S034872
11/06/2011
SL720-36-56
S087753
09/28/2011
SL720-36-58
S087930
12/17/2012
SL720-36-56
S092664
06/23/2012
SL720-36-58
S060212
10/17/2015
SL720-36-56
S050853
11/29/2012
SL720-36-58
S046275
04/29/2016
SL720-36-56
S071806
10/06/2016
SL720-36-58
S079969
05/10/2016
SL720-36-56
S084436
02/14/2017
SL720-36-58
S035913
12/16/2016
SL720-36-56
S096558
05/21/2019
SL720-36-58
S073464
12/13/2017
SL720-36-56
S062378
07/21/2020
SL720-36-58
S030094
07/03/2020
```

## RA-2026-07\_update\_1.pdf

[Open the file](inputs/RA-2026-07_update_1.pdf) · PDF, 3 KB

```
CORVANE ORTHOPAEDICS
Field Action Desk, Fort Wayne, Indiana
RA-2026-07 Update 1, April 28, 2026
Page 1
RECALL UPDATE 1
Recall RA-2026-07
April 28, 2026
To: Harborcreek Orthopaedic Hospital, Harborcreek, PA (Account 40718)
This update changes Appendix B of our notice of March 24, 2026. Everything else in that notice stands,
including the reply date of May 22, 2026.
1. Lots added
A further review of packaging records found 12 more lots packed in the same bags. They are affected.
Catalog no.
Lot
Sterilized
HK310-1-09
H034024
12/09/2019
HK320-4-11
H042524
12/18/2018
HK320-4-11
H095029
07/13/2014
HK320-4-13
H027916
03/08/2016
HK320-5-11
H062334
03/14/2010
HK320-5-11
H091204
10/28/2011
SL720-28-50
S091476
02/10/2011
SL720-32-50
S052830
12/31/2017
SL720-32-50
S065850
12/12/2011
SL720-36-54
S065509
10/30/2019
SL720-36-58
S049195
04/02/2014
SL720-36-58
S050405
09/30/2019
2. Lots withdrawn
These lots were listed in error. They were packed in conforming bags and are not affected.
Catalog no.
Lot
Sterilized
HK310-3-09
H040940
03/11/2014
HK320-3-09
H030166
05/07/2013
SL720-36-52
S083175
09/22/2015
SL720-36-56
S084436
02/14/2017
3. Date corrected
The sterilization date of lot H093909 (HK310-5-13) was printed as 10/18/2014. The correct date is
10/18/2011.
Tammy Rose
Field Action Coordinator, Corvane Orthopaedics
```
