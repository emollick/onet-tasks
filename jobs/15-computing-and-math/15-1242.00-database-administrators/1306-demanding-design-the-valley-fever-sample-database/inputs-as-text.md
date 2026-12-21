# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-STD-03\_data\_model\_standard.docx

[Open the file](inputs/DB-STD-03_data_model_standard.docx) · Word document, 37 KB

#### DB-STD-03 Data model standard

Encanto Veterinary Biorepository. Version 3, 14 October 2025. Owner: Monique Roberts, Operations. Applies to every new database and every new schema.

##### Platform

- PostgreSQL 16. Both servers run with the time zone set to UTC.

- Extensions installed and allowed: btree_gist, pg_trgm, pgcrypto. Nothing else.

- One schema per study, named for the study in lower case. For VF-24-02 that is vf2402.

##### Names and keys

- Lower case, words joined by underscores, singular table names. No abbreviations that a new hire could not read.

- Every table has one primary key column named for the table, such as clinic_id. Say in the dictionary whether its values are generated or come from outside.

- Foreign key columns carry the name of the key they point to, with a role in front where a table is pointed to twice.

- Name every constraint.

##### Values

- Short lists of allowed values go in lookup tables. Do not create enum types.

- Put the unit in the column name where there is one, such as volume_ul.

##### Rules

- Rules about the data belong in the database where PostgreSQL can hold them as a constraint. A trigger is allowed where a constraint cannot do it. List each trigger, and each rule left to the application, in the design memo.

- Every table and column has a COMMENT that says what it means to the business.

##### What a model submission contains

- Diagram: PDF, crow's foot notation, 11 by 17 or smaller, readable when printed. An overview page first, then one page for each subject area if it does not all fit. Show keys, foreign keys and whether each relationship is optional.

- Script: one file, run once on an empty database with psql and ON_ERROR_STOP on. It creates the schema, tables, constraints, indexes, views, lookup rows and comments.

- Dictionary: one row per column, with table, column, type, whether it may be empty, meaning, allowed values, an example from the real data, and the source.

- Source map: every column in every source file, and where it goes. If a column is not carried over, say why.

- The diagram, script and dictionary must agree.

## SOP-014\_sample\_handling\_rev6.pdf

[Open the file](inputs/SOP-014_sample_handling_rev6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SOP-014 rev. 6   Encanto Veterinary Biorepository, Phoenix AZ
Page 1
Encanto Veterinary Biorepository
SOP-014 Receiving, storing and tracking study samples
Revision
6
Effective
3 February 2025
Owner
Christina Gomez, Laboratory Manager
Reviewed by
Anita Reid, Quality
Applies to
VF-24-02 and all other stored study samples
Next review
February 2027
1. Receiving
1.1  A draw is one visit by one dog to one clinic. The clinic fills two or more tubes and one tube card for the
draw, and writes the draw date and time on the card by the clinic's own clock.
1.2  From the moment the carrier hands the tubes over, every time we write is by the wall clock in the
receiving room.
1.3  Check tubes against the card. If the card and the tubes disagree, hold the draw and phone the clinic.
1.4  Spin serum tubes for 10 minutes. Fill three to five serum vials. Fill one or two vials of whole blood from
the EDTA tube without spinning.
1.5  Vials must be in a freezer within 8 hours of the draw. Vials from a late draw are kept, but the sponsor
is told which draws were late.
2. Labels
2.1  Vial labels are HV and six digits, printed on cryo stock in rolls.
2.2  Once a vial has been shipped, used up or destroyed, its number goes back in the drawer and may be
put on a new vial after 21 days. Two vials in the building never carry the same number at the same
time.
2.3  Pool numbers (PL-01 and up) and box numbers (BX-001 and up) are not reused.
3. Boxes and freezers
3.1  Boxes hold 81 vials in a 9 by 9 grid, A1 to I9. Serum, whole blood and DNA go in separate boxes.
3.2  A position may be refilled once the vial in it has left.
3.3  Boxes move between freezers. A single vial may be refiled into another box. Either way, write the
move in the moves log when it happens: the item, where from, where to, and the time.
3.4  Freezers F-01 to F-04 are set at -80 °C.
4. Counting thaws
4.1  Each time a frozen vial is brought out and thawed counts as one thaw of that vial. Write it in the thaw
log at the time.
4.2  A vial filled from a thawed vial starts with the count its source had reached at that moment, the thaw
just done included. What happens to the source afterwards does not carry over.
4.3  A pool takes the highest count among the vials mixed into it. Vials filled from the mixing tube start with
the pool's count.
4.4  DNA starts again at zero, whatever the blood it came from had been through.

--- page 2 of 2 ---
SOP-014 rev. 6   Encanto Veterinary Biorepository, Phoenix AZ
Page 2
4.5  When a freezer is warmer than -40 °C, every vial that spends more than 30 minutes of that time in it is
counted as thawed once, the same as a thaw on the bench. One event counts once. These events
are read from the monitor file. They are not written in the thaw log.
4.6  A vial at four thaws or more is not used for serology.
5. Filling, pooling and DNA
5.1  Write on the bench sheet the source vial, the volume taken and the time the new vials were filled.
5.2  Serum from several dogs may be mixed to make a control pool. Record each vial that went in and how
many microliters were taken from it. An earlier pool may go into a later one. Mix well before filling, so
that each vial holds the same blend as the tube.
5.3  The mixing tube is used up the day the pool is made and is never stored.
5.4  DNA is extracted from whole blood only.
6. Freezer monitor
6.1  Each freezer has one probe. The monitor saves a reading every four hours and every two minutes
while a probe is in alarm.
6.2  The alarm is sent to the on-call phone at -65 °C. The on-call person comes in and, if the freezer is not
recovering, moves boxes to another unit.
6.3  The monitor file is exported at the end of each quarter and kept with the study file.
7. Shipping
7.1  Vials ship whole, on dry ice. We do not split a vial to ship part of it.
7.2  Before pulling vials, check that the owner's consent allows the use and the destination.
7.3  One shipment has one destination and one purpose.
8. Owner consent and withdrawal
8.1  Owners sign at the clinic. The clinic sends us the form and we enter it in the consent tracker.
8.2  An owner may withdraw by telling a clinic. We enter the day the clinic received the notice and the day
we put it in the tracker. The two are often not the same.
8.3  What a withdrawal stops depends on the form. Read the form.
Revision history
Rev.
Date
Change
4
11 March 2024
VF-24-02 added. EDTA whole blood added to section 1.
5
9 September 2024
Pools added (4.3, 5.2, 5.3).
6
3 February 2025
Section 8 rewritten for owner consent form 2.0.
```

## VF-24-02\_sample\_workbook.xlsx

[Open the file](inputs/VF-24-02_sample_workbook.xlsx) · Excel workbook, 288 KB

**Sheet: Notes**

- VF-24-02 sample workbook
- Study: Canine Valley fever natural history and treatment, protocol VF-24-02
- Sponsor: Palo Cristi Animal Health, Tempe AZ
- Kept by: Encanto Veterinary Biorepository, Phoenix AZ
- Copy taken: close of business 31 March 2026
- Sample types: SER serum, EDT whole blood in EDTA, DNA extracted DNA, POOL mixing tube for a pooled serum
- Made from: the label of the vial this one was filled from, or the pool number for a mixing tube. Blank for vials filled at receiving.
- Box and Pos: where the vial is now. For vials that have left, the last place it was.
- FT: tally marks off the side of the box map, one each time that vial was thawed.
- Boxes hold 81 vials, A1 to I9.

**Sheet: Clinics**

| Code | Clinic | Address | Town | State | ZIP | Phone | Signed up |
|---|---|---|---|---|---|---|---|
| PHX | Arcadia Small Animal Hospital | 3820 E Indian School Rd | Phoenix | AZ | 85018 | 602-555-0148 | 2024-03-04 |
| MES | Red Mountain Pet Clinic | 2955 N Power Rd | Mesa | AZ | 85215 | 480-555-0117 | 2024-03-04 |
| TUC | Rillito Veterinary Center | 4110 N Oracle Rd | Tucson | AZ | 85705 | 520-555-0162 | 2024-03-11 |
| FLG | Switzer Canyon Animal Clinic | 1415 N Fort Valley Rd | Flagstaff | AZ | 86001 | 928-555-0129 | 2024-03-11 |
| CHI | Canyon Mouth Veterinary Clinic | US Hwy 191, mile 447 | Chinle | AZ | 86503 | 928-555-0171 | 2024-03-25 |
| GAL | Red Rock Animal Care | 2208 E Aztec Ave | Gallup | NM | 87301 | 505-555-0136 | 2024-03-25 |

**Sheet: Dogs**

| Subject no. | Clinic | Enrolled | Dog | Breed | Sex | Birth date | Microchip | Weight kg at enrolment | Owner at enrolment |
|---|---|---|---|---|---|---|---|---|---|
| PHX-001 | PHX | 2024-03-19 | Tucker | Great Dane | F spayed | 2020-07-09 | 985112969534361 | 60.9 | OW-1005 |
| PHX-002 | PHX | 2024-04-25 | Finn | Great Dane | M neutered | 2017-08-12 | 985141330623906 | 63.8 | OW-1008 |
| PHX-003 | PHX | 2024-05-06 | Juniper | Mixed | M | 2014-09-16 | 985112631851049 | 28.7 | OW-1009 |
| PHX-004 | PHX | 2024-05-17 | Poppy | Chihuahua | M neutered | 2023-01-25 | 981020262026966 | 3.9 | OW-1013 |
| PHX-005 | PHX | 2024-05-29 | Coco | Golden Retriever | M neutered | 2014-09-13 | 956000932825214 | 33.1 | OW-1015 |
| PHX-006 | PHX | 2024-05-31 | Maggie | Chihuahua | F spayed | 2013-12-27 | 981020857861214 | 3.8 | OW-1020 |
| PHX-007 | PHX | 2024-06-07 | Maggie | Doberman | M | 2020-11-19 | 981020283027759 | 29.4 | OW-1023 |
| PHX-008 | PHX | 2024-06-12 | Pepper | Dachshund | F spayed | 2018-02-18 | 985141549301649 | 9.3 | OW-1025 |
| PHX-009 | PHX | 2024-06-24 | Cooper | Doberman | M neutered | 2022-01-06 | 985112597260355 | 42.2 | OW-1029 |
| PHX-010 | PHX | 2024-06-25 | Waylon | Boxer | M neutered | 2014-10-24 | 900215917012269 | 29.8 | OW-1030 |
| PHX-011 | PHX | 2024-07-12 | Milo | Doberman | F spayed | 2021-02-14 | 985112986260340 | 41.6 | OW-1034 |
| PHX-012 | PHX | 2024-07-23 | Archie | Australian Shepherd | M neutered | 2022-04-08 | 956000539291649 | 19.4 | OW-1038 |
| PHX-013 | PHX | 2024-08-16 | Bear | Great Dane | M | 2017-03-01 |   | 57.3 | OW-1041 |
| PHX-014 | PHX | 2024-08-29 | Jasper | Doberman | M | 2014-02-24 | 985141240529748 | 32.5 | OW-1042 |
| PHX-015 | PHX | 2024-08-30 | Nala | Border Collie | F spayed | 2016-08-31 | 985112681105268 | 17.8 | OW-1046 |
| PHX-016 | PHX | 2024-09-02 | Pepper | Husky | F spayed | 2016-10-07 | 981020392408642 | 23.3 | OW-1048 |
| PHX-017 | PHX | 2024-09-04 | Copper | Pointer | M neutered | 2016-04-01 | 985112730348907 | 21.2 | OW-1052 |
| PHX-018 | PHX | 2024-09-13 | Sage | Pit Bull Terrier | F spayed | 2021-10-24 | 985112218016939 | 20 | OW-1054 |
| PHX-019 | PHX | 2024-09-17 | Pepper | Great Dane | M neutered | 2016-01-11 | 985141870082514 | 52.7 | OW-1057 |
| PHX-020 | PHX | 2024-09-19 | Willow | Border Collie | M neutered | 2020-02-29 | 985141767180639 | 20.4 | OW-1061 |
| PHX-021 | PHX | 2024-09-25 | Zeke | Husky | M | 2014-07-15 | 981020342664382 | 25.4 | OW-1064 |
| PHX-022 | PHX | 2024-09-30 | Poppy | Labrador Retriever | F spayed | 2019-06-20 | 900215653352329 | 27.1 | OW-1066 |
| PHX-023 | PHX | 2024-10-24 | Rio | Golden Retriever | M neutered | 2021-08-14 | 985112396684365 | 33.8 | OW-1069 |
| PHX-024 | PHX | 2024-12-23 | Gus | Border Collie | M neutered | 2018-09-28 | 956000985610999 | 15 | OW-1072 |
| PHX-025 | PHX | 2024-12-23 | Remy | Beagle | M neutered | 2015-07-18 | 981020266484996 | 12.7 | OW-1077 |
| PHX-026 | PHX | 2024-12-27 | Jasper | Labrador Retriever | F spayed | 2020-09-17 | 900215530876553 | 26.6 | OW-1079 |
| PHX-027 | PHX | 2024-12-30 | Nala | Boxer | M neutered | 2018-02-14 | 985141557845401 | 24 | OW-1082 |
| PHX-028 | PHX | 2024-12-30 | Bear | Border Collie | M | 2019-02-07 | 981020355105489 | 20.1 | OW-1086 |
| PHX-029 | PHX | 2025-01-08 | Koda | Australian Shepherd | M | 2020-02-28 | 985141134699552 | 20.5 | OW-1088 |
| PHX-030 | PHX | 2025-01-08 | Chico | Dachshund | M neutered | 2020-05-14 | 985112115492933 | 7.5 | OW-1092 |
| PHX-031 | PHX | 2025-02-27 | Millie | Australian Shepherd | M | 2023-02-18 | 900215132182828 | 29.8 | OW-1094 |
| PHX-032 | PHX | 2025-03-03 | Zeke | Beagle | M neutered | 2014-02-17 | 985141150548837 | 14.5 | OW-1098 |
| PHX-033 | PHX | 2025-03-07 | Remy | Blue Heeler | F spayed | 2023-04-16 | 956000434548993 | 17.3 | OW-1100 |
| PHX-034 | PHX | 2025-03-25 | Bella | Great Dane | M neutered | 2022-06-13 | 985112629971280 | 69.1 | OW-1103 |
| PHX-035 | PHX | 2025-04-14 | Rosie | Dachshund | M neutered | 2020-10-15 | 985112344497650 | 9.8 | OW-1105 |
| PHX-036 | PHX | 2025-04-24 | Rosie | Dachshund | F spayed | 2022-08-19 | 981020546667892 | 10.7 | OW-1110 |
| PHX-037 | PHX | 2025-04-28 | Copper | Blue Heeler | F spayed | 2022-12-17 | 900215575321293 | 16.6 | OW-1112 |
| PHX-038 | PHX | 2025-05-07 | Penny | Pointer | M neutered | 2018-03-14 | 900215648948982 | 32.3 | OW-1115 |
| PHX-039 | PHX | 2025-06-16 | Hank | Labrador Retriever | M neutered | 2020-08-30 | 985112622705470 | 34 | OW-1117 |
| PHX-040 | PHX | 2025-08-25 | Scout | Chihuahua | M neutered | 2021-04-27 | 981020761216682 | 3.9 | OW-1120 |
| PHX-041 | PHX | 2025-09-15 | Waylon | Doberman | F | 2019-02-23 | 985141168095542 | 41.5 | OW-1125 |
| PHX-042 | PHX | 2025-10-15 | Lola | Husky | F spayed | 2020-01-01 | 900215892943219 | 20.3 | OW-1128 |
| PHX-043 | PHX | 2025-10-30 | Mesa | Australian Shepherd | F spayed | 2018-05-10 | 956000619230564 | 22.3 | OW-1129 |
| PHX-044 | PHX | 2025-11-26 | Bella | Pit Bull Terrier | F spayed | 2020-02-24 | 900215577676443 | 19.3 | OW-1133 |
| MES-001 | MES | 2024-03-18 | Ace | Great Dane | FS | 2022-07-18 | 985112993709465 | 49.5 | OW-1136 |
| MES-002 | MES | 2024-03-22 | Ranger | Australian Shepherd | MN | 2015-04-15 | 981020713379932 | 18.8 | OW-1140 |
| MES-003 | MES | 2024-06-07 | Archie | Chihuahua | M | 2016-06-04 | 985141744126257 | 2.6 | OW-1142 |
| MES-004 | MES | 2024-06-12 | Duke | Australian Shepherd | MN | 2018-11-24 | 956000619617800 | 25.2 | OW-1145 |
| MES-005 | MES | 2024-06-13 | Ace | Labrador Retriever | FS | 2016-02-12 | 956000679134607 | 25 | OW-1149 |
| MES-006 | MES | 2024-06-14 | Cooper | Dachshund | M | 2020-04-27 | 985112250252174 | 10.7 | OW-1152 |
| MES-007 | MES | 2024-06-24 | Rosie | Mixed | MN | 2015-03-07 | 985112650293723 | 16.8 | OW-1153 |
| MES-008 | MES | 2024-07-02 | Thor | Border Collie | F | 2020-02-28 | 956000642227697 | 16.2 | OW-1158 |
| MES-009 | MES | 2024-07-16 | Poppy | Boxer | FS | 2021-03-18 | 956000939907052 | 31.4 | OW-1160 |
| MES-010 | MES | 2024-08-12 | Nacho | Boxer | MN | 2016-02-04 | 981020189715200 | 28.3 | OW-1163 |
| MES-011 | MES | 2024-09-11 | Jasper | Australian Shepherd | MN | 2015-08-07 | 985112647420232 | 21.8 | OW-1167 |
| MES-012 | MES | 2024-09-16 | Koda | Boxer | FS | 2018-08-17 | 981020183273235 | 28.3 | OW-1169 |
| MES-013 | MES | 2024-09-20 | Jasper | Beagle | FS | 2014-07-29 | 985112731870452 | 13.2 | OW-1171 |
| MES-014 | MES | 2024-10-30 | Poppy | Border Collie | FS | 2016-12-14 | 981020840568678 | 14.4 | OW-1174 |
| MES-015 | MES | 2024-12-17 | Waylon | German Shepherd | FS | 2020-05-15 | 981020943880827 | 40.6 | OW-1178 |

… (115 more rows in the original file)

**Sheet: Owners**

| Owner no. | Initials | Mobile | Town | State | ZIP |
|---|---|---|---|---|---|
| OW-1005 | V.Z. | 623-555-5008 | Phoenix | AZ | 85018 |
| OW-1008 | B.R. | 480-555-2460 | Phoenix | AZ | 85018 |
| OW-1009 | C.K. | 623-555-9064 | Phoenix | AZ | 85018 |
| OW-1013 | W.B. | 623-555-6590 | Phoenix | AZ | 85018 |
| OW-1015 | B.E. | 602-555-8926 | Phoenix | AZ | 85018 |
| OW-1020 | T.A. | 623-555-3741 | Phoenix | AZ | 85018 |
| OW-1023 | W.Z. | 602-555-5685 | Phoenix | AZ | 85018 |
| OW-1025 | R.P. | 623-555-5706 | Phoenix | AZ | 85018 |
| OW-1029 | A.S. | 623-555-1118 | Phoenix | AZ | 85018 |
| OW-1030 | N.P. | 480-555-9180 | Phoenix | AZ | 85018 |
| OW-1034 | W.Z. | 623-555-5261 | Phoenix | AZ | 85018 |
| OW-1038 | M.R. | 480-555-0261 | Phoenix | AZ | 85018 |
| OW-1041 | H.V. | 623-555-0216 | Phoenix | AZ | 85018 |
| OW-1042 | S.F. | 623-555-0893 | Phoenix | AZ | 85018 |
| OW-1046 | M.C. | 623-555-2819 | Phoenix | AZ | 85018 |
| OW-1048 | H.S. | 480-555-0997 | Phoenix | AZ | 85018 |
| OW-1052 | M.B. | 480-555-5966 | Phoenix | AZ | 85018 |
| OW-1054 | M.M. | 480-555-8514 | Phoenix | AZ | 85018 |
| OW-1057 | K.L. | 602-555-2542 | Phoenix | AZ | 85018 |
| OW-1061 | G.T. | 480-555-9483 | Phoenix | AZ | 85018 |
| OW-1064 | H.H. | 480-555-4741 | Phoenix | AZ | 85018 |
| OW-1066 | N.F. | 480-555-4101 | Phoenix | AZ | 85018 |
| OW-1069 | E.Z. | 480-555-6729 | Phoenix | AZ | 85018 |
| OW-1072 | E.L. | 623-555-0824 | Phoenix | AZ | 85018 |
| OW-1077 | K.A. | 480-555-8930 | Phoenix | AZ | 85018 |
| OW-1079 | L.P. | 623-555-6922 | Phoenix | AZ | 85018 |
| OW-1082 | A.S. | 623-555-7875 | Phoenix | AZ | 85018 |
| OW-1086 | L.C. | 602-555-2200 | Phoenix | AZ | 85018 |
| OW-1088 | J.F. | 602-555-7641 | Phoenix | AZ | 85018 |
| OW-1092 | R.P. | 623-555-8579 | Phoenix | AZ | 85018 |
| OW-1094 | D.W. | 480-555-1212 | Phoenix | AZ | 85018 |
| OW-1098 | C.B. | 928-555-7213 | Phoenix | AZ | 85018 |
| OW-1100 | B.D. | 602-555-1257 | Phoenix | AZ | 85018 |
| OW-1103 | D.V. | 480-555-8811 | Phoenix | AZ | 85018 |
| OW-1105 | E.E. | 602-555-4601 | Phoenix | AZ | 85018 |
| OW-1110 | S.J. | 480-555-5951 | Phoenix | AZ | 85018 |
| OW-1112 | R.H. | 602-555-4870 | Phoenix | AZ | 85018 |
| OW-1115 | M.T. | 480-555-5501 | Phoenix | AZ | 85018 |
| OW-1117 | A.D. | 480-555-4381 | Phoenix | AZ | 85018 |
| OW-1120 | V.B. | 602-555-9818 | Phoenix | AZ | 85018 |
| OW-1125 | B.E. | 480-555-9235 | Phoenix | AZ | 85018 |
| OW-1128 | H.B. | 623-555-8792 | Phoenix | AZ | 85018 |
| OW-1129 | L.R. | 480-555-9878 | Phoenix | AZ | 85018 |
| OW-1133 | W.E. | 480-555-0452 | Phoenix | AZ | 85018 |
| OW-1136 | S.L. | 623-555-1052 | Mesa | AZ | 85215 |
| OW-1140 | V.D. | 602-555-6825 | Mesa | AZ | 85215 |
| OW-1142 | M.T. | 602-555-3281 | Mesa | AZ | 85215 |
| OW-1145 | M.A. | 480-555-7682 | Mesa | AZ | 85215 |
| OW-1149 | J.N. | 480-555-8221 | Mesa | AZ | 85215 |
| OW-1152 | E.W. | 602-555-7749 | Mesa | AZ | 85215 |
| OW-1153 | J.R. | 480-555-8036 | Mesa | AZ | 85215 |
| OW-1158 | V.H. | 623-555-1948 | Mesa | AZ | 85215 |
| OW-1160 | D.M. | 623-555-3098 | Mesa | AZ | 85215 |
| OW-1163 | L.K. | 602-555-0857 | Mesa | AZ | 85215 |
| OW-1167 | M.L. | 623-555-0657 | Mesa | AZ | 85215 |
| OW-1169 | W.E. | 602-555-1231 | Mesa | AZ | 85215 |
| OW-1171 | H.G. | 623-555-5532 | Mesa | AZ | 85215 |
| OW-1174 | N.A. | 623-555-9231 | Mesa | AZ | 85215 |
| OW-1178 | E.P. | 602-555-7107 | Mesa | AZ | 85215 |

… (122 more rows in the original file)

**Sheet: Owner changes**

| Subject no. | From owner | To owner | Changed hands | How we heard |
|---|---|---|---|---|
| TUC-004 | OW-1247 | OW-1527 | 2024-10-13 | New owner at visit |
| FLG-001 | OW-1347 | OW-1539 | 2024-11-24 | New owner at visit |
| MES-002 | OW-1140 | OW-1540 | 2024-12-02 | New owner at visit |
| PHX-015 | OW-1046 | OW-1531 | 2025-01-04 | Clinic phoned |
| MES-012 | OW-1169 | OW-1529 | 2025-03-02 | Clinic phoned |
| GAL-007 | OW-1490 | OW-1546 | 2025-03-16 | New owner at visit |
| PHX-012 | OW-1038 | OW-1534 | 2025-03-22 | Old owner emailed clinic |
| FLG-009 | OW-1369 | OW-1543 | 2025-03-29 | New owner at visit |

**Sheet: Draws**

| Draw no. | Subject no. | Visit | Draw date | Draw time | Arrived | Frozen | SER vials | EDT vials | Carrier |
|---|---|---|---|---|---|---|---|---|---|
| DR-20401 | MES-001 | Enrolment | 2024-03-18 | 08:57 | 2024-03-18 11:07 | 2024-03-18 12:06 | 4 | 2 | Encanto van |
| DR-20402 | PHX-001 | Enrolment | 2024-03-19 | 07:25 | 2024-03-19 08:15 | 2024-03-19 09:18 | 3 | 1 | Encanto van |
| DR-20403 | MES-002 | Enrolment | 2024-03-22 | 10:14 | 2024-03-22 11:21 | 2024-03-22 12:29 | 4 | 2 | Encanto van |
| DR-20404 | TUC-001 | Enrolment | 2024-03-22 | 08:37 | 2024-03-22 11:45 | 2024-03-22 12:50 | 5 | 2 | Sun Route Courier |
| DR-20405 | GAL-001 | Enrolment | 2024-03-22 | 08:06 | 2024-03-22 13:59 | 2024-03-22 14:43 | 4 | 2 | High Desert Delivery |
| DR-20406 | FLG-001 | Enrolment | 2024-03-25 | 09:49 | 2024-03-25 14:30 | 2024-03-25 15:33 | 3 | 2 | Sun Route Courier |
| DR-20407 | FLG-002 | Enrolment | 2024-04-05 | 08:31 | 2024-04-05 12:56 | 2024-04-05 13:54 | 3 | 1 | Sun Route Courier |
| DR-20408 | TUC-002 | Enrolment | 2024-04-11 | 10:44 | 2024-04-11 13:20 | 2024-04-11 14:04 | 4 | 2 | Sun Route Courier |
| DR-20409 | CHI-001 | Enrolment | 2024-04-22 | 07:05 | 2024-04-22 11:06 | 2024-04-22 11:50 | 3 | 2 | High Desert Delivery |
| DR-20410 | GAL-002 | Enrolment | 2024-04-22 | 09:13 | 2024-04-22 12:56 | 2024-04-22 13:48 | 4 | 2 | High Desert Delivery |
| DR-20411 | PHX-002 | Enrolment | 2024-04-25 | 08:42 | 2024-04-25 09:55 | 2024-04-25 10:50 | 3 | 2 | Encanto van |
| DR-20412 | GAL-003 | Enrolment | 2024-04-26 | 09:13 | 2024-04-26 13:39 | 2024-04-26 14:37 | 4 | 2 | High Desert Delivery |
| DR-20413 | PHX-003 | Enrolment | 2024-05-06 | 08:30 | 2024-05-06 09:41 | 2024-05-06 10:49 | 3 | 1 | Encanto van |
| DR-20414 | CHI-002 | Enrolment | 2024-05-08 | 08:13 | 2024-05-08 13:00 | 2024-05-08 14:09 | 4 | 2 | High Desert Delivery |
| DR-20415 | TUC-003 | Enrolment | 2024-05-13 | 09:18 | 2024-05-13 12:31 | 2024-05-13 13:38 | 4 | 2 | Sun Route Courier |
| DR-20416 | PHX-004 | Enrolment | 2024-05-17 | 09:15 | 2024-05-17 11:33 | 2024-05-17 12:40 | 5 | 2 | Encanto van |
| DR-20417 | GAL-004 | Enrolment | 2024-05-21 | 08:12 | 2024-05-21 12:16 | 2024-05-21 13:03 | 3 | 2 | High Desert Delivery |
| DR-20418 | CHI-003 | Enrolment | 2024-05-22 | 07:03 | 2024-05-22 11:09 | 2024-05-22 12:19 | 5 | 2 | High Desert Delivery |
| DR-20419 | PHX-005 | Enrolment | 2024-05-29 | 08:53 | 2024-05-29 10:48 | 2024-05-29 11:35 | 4 | 2 | Encanto van |
| DR-20420 | PHX-006 | Enrolment | 2024-05-31 | 09:01 | 2024-05-31 11:07 | 2024-05-31 12:14 | 4 | 2 | Encanto van |
| DR-20421 | TUC-004 | Enrolment | 2024-05-31 | 10:28 | 2024-05-31 13:11 | 2024-05-31 14:08 | 5 | 2 | Sun Route Courier |
| DR-20422 | FLG-003 | Enrolment | 2024-05-31 | 07:11 | 2024-05-31 11:13 | 2024-05-31 12:18 | 3 | 2 | Sun Route Courier |
| DR-20423 | TUC-005 | Enrolment | 2024-06-03 | 09:34 | 2024-06-03 12:44 | 2024-06-03 13:48 | 4 | 2 | Sun Route Courier |
| DR-20424 | PHX-007 | Enrolment | 2024-06-07 | 09:39 | 2024-06-07 11:53 | 2024-06-07 12:37 | 4 | 2 | Encanto van |
| DR-20425 | MES-003 | Enrolment | 2024-06-07 | 10:24 | 2024-06-07 12:14 | 2024-06-07 13:02 | 4 | 2 | Encanto van |
| DR-20426 | FLG-004 | Enrolment | 2024-06-07 | 07:17 | 2024-06-07 12:35 | 2024-06-07 13:42 | 4 | 2 | Sun Route Courier |
| DR-20427 | CHI-004 | Enrolment | 2024-06-07 | 07:23 | 2024-06-07 11:28 | 2024-06-07 12:35 | 4 | 2 | High Desert Delivery |
| DR-20428 | MES-001 | Month 3 | 2024-06-10 | 11:42 | 2024-06-10 13:17 | 2024-06-10 14:15 | 3 | 2 | Encanto van |
| DR-20429 | FLG-005 | Enrolment | 2024-06-10 | 08:20 | 2024-06-10 11:53 | 2024-06-10 12:55 | 3 | 2 | Sun Route Courier |
| DR-20430 | PHX-008 | Enrolment | 2024-06-12 | 11:57 | 2024-06-12 13:08 | 2024-06-12 13:55 | 4 | 2 | Encanto van |
| DR-20431 | MES-004 | Enrolment | 2024-06-12 | 08:06 | 2024-06-12 09:03 | 2024-06-12 09:45 | 4 | 2 | Encanto van |
| DR-20432 | MES-005 | Enrolment | 2024-06-13 | 10:46 | 2024-06-13 12:00 | 2024-06-13 12:56 | 4 | 2 | Encanto van |
| DR-20433 | MES-006 | Enrolment | 2024-06-14 | 08:12 | 2024-06-14 09:05 | 2024-06-14 09:50 | 4 | 1 | Encanto van |
| DR-20434 | MES-002 | Month 3 | 2024-06-18 | 09:39 | 2024-06-18 10:39 | 2024-06-18 11:24 | 4 | 2 | Encanto van |
| DR-20435 | GAL-001 | Month 3 | 2024-06-18 | 09:04 | 2024-06-18 13:04 | 2024-06-18 14:03 | 5 | 2 | High Desert Delivery |
| DR-20436 | GAL-005 | Enrolment | 2024-06-18 | 09:34 | 2024-06-18 16:57 | 2024-06-18 17:40 | 4 | 2 | High Desert Delivery |
| DR-20437 | TUC-006 | Enrolment | 2024-06-19 | 09:37 | 2024-06-19 13:34 | 2024-06-19 14:43 | 4 | 2 | Sun Route Courier |
| DR-20438 | FLG-001 | Month 3 | 2024-06-19 | 08:11 | 2024-06-19 12:01 | 2024-06-19 12:51 | 3 | 2 | Sun Route Courier |
| DR-20439 | PHX-009 | Enrolment | 2024-06-24 | 08:42 | 2024-06-24 10:35 | 2024-06-24 11:20 | 4 | 2 | Encanto van |
| DR-20440 | MES-007 | Enrolment | 2024-06-24 | 08:31 | 2024-06-24 10:02 | 2024-06-24 11:00 | 4 | 2 | Encanto van |
| DR-20441 | PHX-010 | Enrolment | 2024-06-25 | 09:38 | 2024-06-25 11:17 | 2024-06-25 12:29 | 4 | 2 | Encanto van |
| DR-20442 | PHX-001 | Month 3 | 2024-06-27 | 08:25 | 2024-06-27 09:29 | 2024-06-27 10:24 | 4 | 2 | Encanto van |
| DR-20443 | GAL-006 | Enrolment | 2024-07-01 | 08:25 | 2024-07-01 12:55 | 2024-07-01 13:42 | 4 | 2 | High Desert Delivery |
| DR-20444 | MES-008 | Enrolment | 2024-07-02 | 07:00 | 2024-07-02 08:33 | 2024-07-02 09:42 | 3 | 1 | Encanto van |
| DR-20445 | TUC-002 | Month 3 | 2024-07-03 | 07:25 | 2024-07-03 10:50 | 2024-07-03 11:56 | 4 | 2 | Sun Route Courier |
| DR-20446 | FLG-002 | Month 3 | 2024-07-11 | 07:22 | 2024-07-11 14:33 | 2024-07-11 15:42 | 4 | 2 | Sun Route Courier |
| DR-20447 | PHX-011 | Enrolment | 2024-07-12 | 09:16 | 2024-07-12 10:24 | 2024-07-12 11:24 | 4 | 2 | Encanto van |
| DR-20448 | MES-009 | Enrolment | 2024-07-16 | 08:01 | 2024-07-16 10:32 | 2024-07-16 11:29 | 4 | 2 | Encanto van |
| DR-20449 | GAL-007 | Enrolment | 2024-07-16 | 08:02 | 2024-07-16 12:03 | 2024-07-16 13:11 | 3 | 2 | High Desert Delivery |
| DR-20450 | GAL-003 | Month 3 | 2024-07-18 | 08:30 | 2024-07-18 14:21 | 2024-07-18 15:33 | 4 | 2 | High Desert Delivery |
| DR-20451 | PHX-002 | Month 3 | 2024-07-22 | 09:52 | 2024-07-22 11:13 | 2024-07-22 12:21 | 4 | 1 | Encanto van |
| DR-20452 | PHX-012 | Enrolment | 2024-07-23 | 08:28 | 2024-07-23 09:33 | 2024-07-23 10:22 | 4 | 2 | Encanto van |
| DR-20453 | GAL-002 | Month 3 | 2024-07-26 | 09:45 | 2024-07-26 15:44 | 2024-07-26 16:39 | 4 | 2 | High Desert Delivery |
| DR-20454 | CHI-001 | Month 3 | 2024-07-29 | 07:34 | 2024-07-29 11:17 | 2024-07-29 12:26 | 4 | 2 | High Desert Delivery |
| DR-20455 | FLG-006 | Enrolment | 2024-08-02 | 08:27 | 2024-08-02 13:10 | 2024-08-02 14:10 | 4 | 2 | Sun Route Courier |
| DR-20456 | GAL-008 | Enrolment | 2024-08-02 | 09:34 | 2024-08-02 14:28 | 2024-08-02 15:18 | 4 | 1 | High Desert Delivery |
| DR-20457 | PHX-003 | Month 3 | 2024-08-05 | 08:31 | 2024-08-05 09:25 | 2024-08-05 10:32 | 4 | 2 | Encanto van |
| DR-20458 | FLG-007 | Enrolment | 2024-08-05 | 07:51 | 2024-08-05 11:58 | 2024-08-05 12:52 | 3 | 1 | Sun Route Courier |
| DR-20459 | CHI-005 | Enrolment | 2024-08-05 | 08:14 | 2024-08-05 13:54 | 2024-08-05 14:57 | 4 | 2 | High Desert Delivery |

… (516 more rows in the original file)

**Sheet: Vials**

| Label | Type | Draw no. | Made from | Made | Filled µL | Left µL | Box | Pos | FT | Status | Status date | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HV004001 | SER | DR-20401 |   | 2024-03-18 12:06 | 450 | 0 | BX-001 | A1 |   | Destroyed | 2025-10-16 |   |
| HV004002 | SER | DR-20401 |   | 2024-03-18 12:06 | 400 | 400 | BX-001 | A2 |   | On hand |   |   |
| HV004003 | SER | DR-20401 |   | 2024-03-18 12:06 | 450 | 450 | BX-001 | A3 |   | On hand |   |   |
| HV004004 | SER | DR-20401 |   | 2024-03-18 12:06 | 450 | 0 | BX-001 | A4 |   | Destroyed | 2025-10-16 |   |
| HV004005 | EDT | DR-20401 |   | 2024-03-18 12:06 | 1000 | 0 | BX-002 | A1 |   | Destroyed | 2025-10-16 |   |
| HV004006 | EDT | DR-20401 |   | 2024-03-18 12:06 | 1000 | 0 | BX-002 | A2 |   | Destroyed | 2025-10-16 |   |
| HV004007 | SER | DR-20402 |   | 2024-03-19 09:18 | 500 | 0 | BX-001 | A5 |   | Shipped | 2024-09-09 | SH-24-001 |
| HV004008 | SER | DR-20402 |   | 2024-03-19 09:18 | 500 | 500 | BX-001 | A6 |   | On hand |   |   |
| HV004009 | SER | DR-20402 |   | 2024-03-19 09:18 | 500 | 500 | BX-001 | A7 |   | On hand |   |   |
| HV004010 | EDT | DR-20402 |   | 2024-03-19 09:18 | 1000 | 1000 | BX-002 | A3 |   | On hand |   |   |
| HV004011 | SER | DR-20403 |   | 2024-03-22 12:29 | 500 | 500 | BX-007 | D3 |   | On hand |   |   |
| HV004012 | SER | DR-20403 |   | 2024-03-22 12:29 | 500 | 500 | BX-001 | A9 |   | On hand |   |   |
| HV004013 | SER | DR-20403 |   | 2024-03-22 12:29 | 400 | 400 | BX-001 | B1 |   | On hand |   |   |
| HV004014 | SER | DR-20403 |   | 2024-03-22 12:29 | 500 | 500 | BX-001 | B2 |   | On hand |   |   |
| HV004015 | EDT | DR-20403 |   | 2024-03-22 12:29 | 1000 | 1000 | BX-002 | A4 |   | On hand |   |   |
| HV004016 | EDT | DR-20403 |   | 2024-03-22 12:29 | 1000 | 1000 | BX-002 | A5 |   | On hand |   |   |
| HV004017 | SER | DR-20404 |   | 2024-03-22 12:50 | 500 | 500 | BX-001 | B3 |   | On hand |   |   |
| HV004018 | SER | DR-20404 |   | 2024-03-22 12:50 | 500 | 0 | BX-001 | B4 |   | Destroyed | 2025-06-13 |   |
| HV004019 | SER | DR-20404 |   | 2024-03-22 12:50 | 400 | 0 | BX-001 | B5 |   | Destroyed | 2025-06-13 |   |
| HV004020 | SER | DR-20404 |   | 2024-03-22 12:50 | 400 | 0 | BX-001 | B6 |   | Destroyed | 2025-06-13 |   |
| HV004021 | SER | DR-20404 |   | 2024-03-22 12:50 | 450 | 450 | BX-001 | B7 |   | On hand |   |   |
| HV004022 | EDT | DR-20404 |   | 2024-03-22 12:50 | 1000 | 0 | BX-002 | A6 |   | Destroyed | 2025-06-13 |   |
| HV004023 | EDT | DR-20404 |   | 2024-03-22 12:50 | 1000 | 0 | BX-002 | A7 |   | Destroyed | 2025-06-13 |   |
| HV004024 | SER | DR-20405 |   | 2024-03-22 14:43 | 500 | 0 | BX-001 | B8 | 5 | Used up | 2024-12-31 |   |
| HV004025 | SER | DR-20405 |   | 2024-03-22 14:43 | 500 | 260 | BX-001 | B9 | 2 | On hand |   |   |
| HV004026 | SER | DR-20405 |   | 2024-03-22 14:43 | 450 | 450 | BX-001 | C1 |   | On hand |   |   |
| HV004027 | SER | DR-20405 |   | 2024-03-22 14:43 | 500 | 500 | BX-001 | C2 |   | On hand |   |   |
| HV004028 | EDT | DR-20405 |   | 2024-03-22 14:43 | 1000 | 0 | BX-002 | A8 | 1 | Used up | 2026-02-11 |   |
| HV004029 | EDT | DR-20405 |   | 2024-03-22 14:43 | 1000 | 1000 | BX-002 | A9 |   | On hand |   |   |
| HV004030 | SER | DR-20406 |   | 2024-03-25 15:33 | 500 | 500 | BX-001 | C3 |   | On hand |   |   |
| HV004031 | SER | DR-20406 |   | 2024-03-25 15:33 | 400 | 400 | BX-001 | C4 |   | On hand |   |   |
| HV004032 | SER | DR-20406 |   | 2024-03-25 15:33 | 500 | 500 | BX-001 | C5 |   | On hand |   | label smudged |
| HV004033 | EDT | DR-20406 |   | 2024-03-25 15:33 | 1000 | 1000 | BX-002 | B1 |   | On hand |   |   |
| HV004034 | EDT | DR-20406 |   | 2024-03-25 15:33 | 1000 | 1000 | BX-002 | B2 |   | On hand |   |   |
| HV004035 | SER | DR-20407 |   | 2024-04-05 13:54 | 500 | 500 | BX-001 | C6 |   | On hand |   |   |
| HV004036 | SER | DR-20407 |   | 2024-04-05 13:54 | 500 | 0 | BX-001 | C7 |   | Shipped | 2024-09-16 | SH-24-002 |
| HV004037 | SER | DR-20407 |   | 2024-04-05 13:54 | 450 | 150 | BX-001 | C8 | 1 | On hand |   |   |
| HV004038 | EDT | DR-20407 |   | 2024-04-05 13:54 | 1000 | 1000 | BX-002 | B3 |   | On hand |   |   |
| HV004039 | SER | DR-20408 |   | 2024-04-11 14:04 | 400 | 0 | BX-001 | C9 | 3 | Used up | 2025-05-23 |   |
| HV004040 | SER | DR-20408 |   | 2024-04-11 14:04 | 450 | 450 | BX-001 | D1 | 4 | On hand |   |   |
| HV004041 | SER | DR-20408 |   | 2024-04-11 14:04 | 500 | 300 | BX-001 | D2 | 2 | On hand |   |   |
| HV004042 | SER | DR-20408 |   | 2024-04-11 14:04 | 500 | 300 | BX-001 | D3 | 1 | On hand |   |   |
| HV004043 | EDT | DR-20408 |   | 2024-04-11 14:04 | 1000 | 1000 | BX-002 | B4 |   | On hand |   |   |
| HV004044 | EDT | DR-20408 |   | 2024-04-11 14:04 | 1000 | 500 | BX-002 | B5 | 1 | On hand |   |   |
| HV004045 | SER | DR-20409 |   | 2024-04-22 11:50 | 500 | 0 | BX-001 | D4 | 2 | Shipped | 2024-12-18 | SH-24-004 |
| HV004046 | SER | DR-20409 |   | 2024-04-22 11:50 | 500 | 0 | BX-001 | D5 | 2 | Used up | 2024-06-17 |   |
| HV004047 | SER | DR-20409 |   | 2024-04-22 11:50 | 450 | 450 | BX-001 | D6 | 1 | On hand |   |   |
| HV004048 | EDT | DR-20409 |   | 2024-04-22 11:50 | 1000 | 0 | BX-002 | B6 | 2 | Used up | 2024-09-04 |   |
| HV004049 | EDT | DR-20409 |   | 2024-04-22 11:50 | 1000 | 0 | BX-002 | B7 | 1 | Used up | 2024-08-26 |   |
| HV004050 | SER | DR-20410 |   | 2024-04-22 13:48 | 500 | 500 | BX-001 | D7 |   | On hand |   |   |
| HV004051 | SER | DR-20410 |   | 2024-04-22 13:48 | 500 | 100 | BX-001 | D8 | 3 | On hand |   |   |
| HV004052 | SER | DR-20410 |   | 2024-04-22 13:48 | 450 | 150 | BX-013 | E9 | 2 | On hand |   |   |
| HV004053 | SER | DR-20410 |   | 2024-04-22 13:48 | 500 | 0 | BX-001 | E1 | 3 | Used up | 2024-06-06 |   |
| HV004054 | EDT | DR-20410 |   | 2024-04-22 13:48 | 1000 | 0 | BX-002 | B8 | 1 | Used up | 2024-09-30 |   |
| HV004055 | EDT | DR-20410 |   | 2024-04-22 13:48 | 1000 | 1000 | BX-002 | B9 |   | On hand |   |   |
| HV004056 | SER | DR-20411 |   | 2024-04-25 10:50 | 500 | 0 | BX-001 | E2 | 1 | Shipped | 2024-09-16 | SH-24-002 |
| HV004057 | SER | DR-20411 |   | 2024-04-25 10:50 | 400 | 200 | BX-001 | E3 | 5 | On hand |   |   |
| HV004058 | SER | DR-20411 |   | 2024-04-25 10:50 | 450 | 0 | BX-001 | E4 |   | Shipped | 2025-05-13 | SH-25-009 |
| HV004059 | EDT | DR-20411 |   | 2024-04-25 10:50 | 1000 | 500 | BX-002 | C1 | 1 | On hand |   |   |

… (3,813 more rows in the original file)

**Sheet: Pools**

| Pool no. | Mixed | From vial | µL used | Mixed by |
|---|---|---|---|---|
| PL-01 | 2024-09-17 09:43 | HV004129 | 150 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004463 | 100 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004392 | 100 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004270 | 150 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004187 | 100 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004344 | 150 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004314 | 100 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004108 | 150 | A Fields |
| PL-01 | 2024-09-17 09:43 | HV004336 | 200 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004654 | 200 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004450 | 100 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004563 | 150 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004270 | 200 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004127 | 100 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004255 | 150 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004244 | 150 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004072 | 200 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004238 | 100 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004593 | 150 | A Fields |
| PL-02 | 2024-11-12 09:27 | HV004164 | 100 | A Fields |
| PL-03 | 2025-02-04 09:37 | HV004755 | 100 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV004926 | 150 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV004150 | 100 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV005038 | 200 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV005207 | 200 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV005100 | 200 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV004491 | 100 | G Jones |
| PL-03 | 2025-02-04 09:37 | HV004804 | 100 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004301 | 200 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004602 | 100 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004530 | 200 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV005446 | 150 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004887 | 100 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004179 | 150 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV005217 | 200 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV005010 | 200 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004151 | 150 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004080 | 200 | G Jones |
| PL-04 | 2025-03-18 09:56 | HV004164 | 100 | G Jones |
| PL-05 | 2025-05-20 09:25 | HV005405 | 200 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV004144 | 150 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV004614 | 200 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV005339 | 150 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV005828 | 150 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV004755 | 200 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV005886 | 100 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV004424 | 150 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV005254 | 200 | A Fields |
| PL-05 | 2025-05-20 09:25 | HV005625 | 200 | A Fields |
| PL-06 | 2025-07-08 09:53 | HV005560 | 150 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV006188 | 100 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV006192 | 200 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV004960 | 100 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV006158 | 200 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV004769 | 100 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV006031 | 100 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV004430 | 200 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV005550 | 100 | G Jones |
| PL-06 | 2025-07-08 09:53 | HV005833 | 150 | G Jones |

… (53 more rows in the original file)

**Sheet: Boxes**

| Box | Type | Opened | Freezer now | Holds |
|---|---|---|---|---|
| BX-001 | Serum | 2024-03-18 | F-01 | 81 |
| BX-002 | EDTA blood | 2024-03-18 | F-02 | 81 |
| BX-003 | Serum | 2024-05-31 | F-01 | 81 |
| BX-004 | DNA | 2024-06-03 | F-02 | 81 |
| BX-005 | Serum | 2024-06-24 | F-02 | 81 |
| BX-006 | EDTA blood | 2024-07-01 | F-02 | 81 |
| BX-007 | Serum | 2024-08-05 | F-04 | 81 |
| BX-008 | Serum | 2024-09-04 | F-01 | 81 |
| BX-009 | EDTA blood | 2024-09-16 | F-02 | 81 |
| BX-010 | Serum | 2024-09-19 | F-04 | 81 |
| BX-011 | Serum | 2024-10-09 | F-04 | 81 |
| BX-012 | EDTA blood | 2024-10-30 | F-01 | 81 |
| BX-013 | Serum | 2024-11-07 | F-04 | 81 |
| BX-014 | Serum | 2024-11-27 | F-04 | 81 |
| BX-015 | Serum | 2024-12-16 | F-02 | 81 |
| BX-016 | EDTA blood | 2024-12-18 | F-03 | 81 |
| BX-017 | Serum | 2024-12-30 | F-02 | 81 |
| BX-018 | Serum | 2025-01-27 | F-02 | 81 |
| BX-019 | EDTA blood | 2025-02-13 | F-03 | 81 |
| BX-020 | Serum | 2025-02-21 | F-03 | 81 |
| BX-021 | Serum | 2025-03-18 | F-03 | 81 |
| BX-022 | Serum | 2025-03-31 | F-01 | 81 |
| BX-023 | EDTA blood | 2025-03-31 | F-01 | 81 |
| BX-024 | Serum | 2025-04-14 | F-01 | 81 |
| BX-025 | Serum | 2025-05-02 | F-02 | 81 |
| BX-026 | EDTA blood | 2025-05-14 | F-03 | 81 |
| BX-027 | Serum | 2025-05-21 | F-04 | 81 |
| BX-028 | Serum | 2025-06-10 | F-04 | 81 |
| BX-029 | Serum | 2025-06-27 | F-03 | 81 |
| BX-030 | EDTA blood | 2025-07-07 | F-04 | 81 |
| BX-031 | Serum | 2025-07-18 | F-02 | 81 |
| BX-032 | DNA | 2025-07-23 | F-03 | 81 |
| BX-033 | Serum | 2025-08-13 | F-03 | 81 |
| BX-034 | EDTA blood | 2025-08-26 | F-02 | 81 |
| BX-035 | Serum | 2025-09-05 | F-01 | 81 |
| BX-036 | Serum | 2025-09-26 | F-04 | 81 |
| BX-037 | Serum | 2025-10-21 | F-04 | 81 |
| BX-038 | EDTA blood | 2025-10-21 | F-01 | 81 |
| BX-039 | Serum | 2025-11-13 | F-03 | 81 |
| BX-040 | Serum | 2025-12-09 | F-04 | 81 |
| BX-041 | EDTA blood | 2026-01-08 | F-01 | 81 |
| BX-042 | Serum | 2026-01-12 | F-01 | 81 |
| BX-043 | Serum | 2026-02-02 | F-03 | 81 |
| BX-044 | Serum | 2026-03-02 | F-04 | 81 |

**Sheet: Moves log**

| Entry | Moved | Item | From | To | By | Why |
|---|---|---|---|---|---|---|
| 1 | 2024-09-02 15:44 | hv004399 | BX-007/C7 | BX-001/E1 | R Fox | Box full |
| 2 | 2024-09-11 15:02 | HV004457 | BX-007/G8 | BX-005/D8 | G Jones | Box full |
| 3 | 2024-09-12 12:54 | HV004388 | BX-007/C1 | BX-005/F7 | A Fields | Box full |
| 4 | 2024-09-17 11:17 | HV004105 | BX-001/H9 | BX-007/C7 | R Fox | Box full |
| 5 | 2024-09-23 09:30 | HV004487 | BX-007/I9 | BX-003/B2 | A Fields | Box full |
| 6 | 2024-09-26 09:53 | HV004591 | BX-008/I1 | BX-001/E2 | A Fields | Consolidating |
| 7 | 2024-09-30 09:43 | HV004437 | BX-007/F9 | BX-001/H9 | A Le | Box full |
| 8 | 2024-10-02 15:22 | BX-002 | F-03 | F-02 | A Fields | Sorting by type |
| 9 | 2024-10-21 12:00 | HV004140 | BX-003/C8 | BX-008/I1 | R Fox | Returned to wrong box, refiled |
| 10 | 2024-10-21 14:47 | HV004096 | BX-001/H2 | BX-007/C1 | A Le | Box full |
| 11 | 2024-10-21 15:31 | HV004683 | BX-010/G1 | BX-001/G5 | G Jones | Box full |
| 12 | 2024-10-24 11:52 | BX-005 | F-02 | F-03 | G Jones | Sorting by type |
| 13 | 2024-10-25 16:45 | HV004678 | BX-010/F2 | BX-001/H5 | G Jones | Consolidating |
| 14 | 2024-10-30 13:56 | HV004087 | BX-001/G6 | BX-007/I9 | A Le | Returned to wrong box, refiled |
| 15 | 2024-10-31 16:17 | HV004460 | BX-006/F9 | BX-002/I1 | G Jones | Box full |
| 16 | 2024-11-08 10:07 | HV004748 | BX-011/B2 | BX-003/C8 | R Fox | Consolidating |
| 17 | 2024-11-12 10:16 | HV004582 | BX-008/H9 | BX-001/H8 | A Fields | Consolidating |
| 18 | 2024-11-18 09:05 | HV004602 | BX-008/I5 | BX-005/E2 | A Le | Consolidating |
| 19 | 2024-11-19 13:41 | HV004838 | BX-011/I2 | BX-005/F5 | A Fields | Box full |
| 20 | 2024-11-25 11:51 | BX-006 | F-03 | F-02 | G Jones | Defrost |
| 21 | 2024-11-28 11:53 | HV004218 | BX-003/H4 | BX-007/A5 | G Jones | Returned to wrong box, refiled |
| 22 | 2024-12-02 12:36 | HV004910 | BX-013/E6 | BX-008/H9 | A Le | Consolidating |
| 23 | 2024-12-09 09:02 | HV004628 | BX-010/B5 | BX-003/B1 | A Le | Box full |
| 24 | 2024-12-10 16:45 | HV004129 | BX-003/A7 | BX-010/B5 | R Fox | Returned to wrong box, refiled |
| 25 | 2024-12-16 16:53 | HV005048 | BX-012/G3 | BX-009/B8 | A Fields | Returned to wrong box, refiled |
| 26 | 2024-12-17 09:06 | HV004321 | BX-005/G2 | BX-011/I2 | G Jones | Returned to wrong box, refiled |
| 27 | 2024-12-25 13:15 | HV004711 | BX-010/I1 | BX-001/A5 | A Le | Returned to wrong box, refiled |
| 28 | 2024-12-30 15:18 | BX-005 | F-03 | F-01 | G Jones | Defrost |
| 29 | 2024-12-31 13:20 | HV004534 | BX-006/I3 | BX-012/G3 | A Le | Box full |
| 30 | 2025-01-02 13:24 | HV004877 | BX-013/C2 | BX-005/G6 | R Fox | Consolidating |
| 31 | 2025-01-10 14:49 | HV004606 | BX-010/A6 | BX-001/H2 | G Jones | Consolidating |
| 32 | 2025-01-13 15:08 | HV004246 | BX-005/A1 | BX-008/H8 | A Fields | Consolidating |
| 33 | 2025-01-21 12:30 | HV004964 | BX-012/D6 | BX-002/C6 | A Le | Box full |
| 34 | 2025-01-27 08:04 | HV005298 | BX-016/F4 | BX-002/I6 | G Jones | Returned to wrong box, refiled |
| 35 | 2025-01-29 14:00 | HV004152 | BX-003/B9 | BX-010/G1 | G Jones | Returned to wrong box, refiled |
| 36 | 2025-02-03 16:26 | HV004364 | BX-007/A2 | BX-001/C7 | R Fox | Consolidating |
| 37 | 2025-02-05 13:31 | HV005074 | BX-014/I2 | BX-008/A2 | A Le | Consolidating |
| 38 | 2025-02-06 08:16 | BX-013 | F-02 | F-03 | A Le | Space |
| 39 | 2025-02-14 11:19 | HV004871 | BX-013/B5 | BX-011/B5 | A Le | Consolidating |
| 40 | 2025-02-20 09:02 | HV004634 | BX-010/C4 | BX-008/C8 | A Fields | Box full |
| 41 | 2025-02-26 12:21 | HV005001 | BX-014/C6 | BX-008/E8 | A Fields | Consolidating |
| 42 | 2025-03-03 11:52 | HV004134 | BX-003/A8 | BX-007/G8 | G Jones | Consolidating |
| 43 | 2025-03-10 10:15 | HV004460 | BX-002/I1 | BX-012/D6 | A Fields | Returned to wrong box, refiled |
| 44 | 2025-03-10 10:51 | HV005165 | BX-016/B5 | BX-009/I7 | R Fox | Consolidating |
| 45 | 2025-03-12 14:33 | HV004874 | BX-013/B8 | BX-011/B2 | A Le | Returned to wrong box, refiled |
| 46 | 2025-03-18 09:57 | BX-004 | F-04 | F-03 | A Fields | Defrost |
| 47 | 2025-03-20 08:36 | HV004322 | BX-005/G3 | BX-013/B8 | A Le | Box full |
| 48 | 2025-03-24 08:56 | HV004556 | BX-008/F6 | BX-005/E1 | A Le | Consolidating |
| 49 | 2025-03-31 12:13 | HV004580 | BX-008/H7 | BX-010/F3 | A Le | Box full |
| 50 | 2025-04-04 09:40 | HV005258 | BX-017/E2 | BX-014/B1 | A Fields | Consolidating |
| 51 | 2025-04-15 09:10 | HV005241 | BX-017/C4 | BX-003/I8 | G Jones | Returned to wrong box, refiled |
| 52 | 2025-04-21 13:25 | HV004319 | BX-005/F9 | BX-011/F6 | A Le | Box full |
| 53 | 2025-04-23 13:58 | HV004258 | BX-005/B4 | BX-007/F9 | A Le | Returned to wrong box, refiled |
| 54 | 2025-04-24 14:58 | HV005377 | BX-018/E5 | BX-007/D3 | A Le | Box full |
| 55 | 2025-04-25 13:58 | BX-019 | F-02 | F-03 | A Fields | Sorting by type |
| 56 | 2025-05-14 08:11 | HV005325 | BX-018/A4 | BX-013/F8 | A Fields | Returned to wrong box, refiled |
| 57 | 2025-05-19 13:05 | HV004196 | BX-003/F5 | BX-010/F1 | A Fields | Consolidating |
| 58 | 2025-05-29 09:10 | HV005788 | BX-023/C2 | BX-009/A6 | A Fields | Returned to wrong box, refiled |
| 59 | 2025-06-03 12:31 | HV005832 | BX-023/D8 | BX-016/A9 | R Fox | Box full |

… (74 more rows in the original file)

## consent\_tracker.csv

[Open the file](inputs/consent_tracker.csv) · CSV table, 12 KB

| row | clinic | subject\_no | owner\_no | form\_version | signed | genetic | other\_labs | keep\_after\_study | covers\_earlier\_samples | withdrawal\_notice\_received | withdrawal\_entered | comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | MES | MES-001 | OW-1136 | 1.2 | 03/18/2024 |   |   |   |   | 09/19/2025 | 10/06/2025 |   |
| 2 | PHX | PHX-001 | OW-1005 | 1.2 | 03/19/2024 |   |   |   |   |   |   |   |
| 3 | GAL | GAL-001 | OW-1473 | 1.2 | 03/22/2024 |   |   |   |   |   |   |   |
| 4 | MES | MES-002 | OW-1140 | 1.2 | 03/22/2024 |   |   |   |   |   |   |   |
| 5 | TUC | TUC-001 | OW-1238 | 1.2 | 03/22/2024 |   |   |   |   |   |   |   |
| 6 | FLG | FLG-001 | OW-1347 | 1.2 | 03/25/2024 |   |   |   |   |   |   |   |
| 7 | FLG | FLG-002 | OW-1348 | 1.2 | 04/05/2024 |   |   |   |   |   |   |   |
| 8 | TUC | TUC-002 | OW-1242 | 1.2 | 04/11/2024 |   |   |   |   |   |   |   |
| 9 | CHI | CHI-001 | OW-1413 | 1.2 | 04/22/2024 |   |   |   |   |   |   |   |
| 10 | GAL | GAL-002 | OW-1476 | 1.2 | 04/22/2024 |   |   |   |   |   |   |   |
| 11 | PHX | PHX-002 | OW-1008 | 1.2 | 04/25/2024 |   |   |   |   |   |   |   |
| 12 | GAL | GAL-003 | OW-1477 | 1.2 | 04/26/2024 |   |   |   |   |   |   |   |
| 13 | PHX | PHX-003 | OW-1009 | 1.2 | 05/06/2024 |   |   |   |   |   |   |   |
| 14 | CHI | CHI-002 | OW-1415 | 1.2 | 05/08/2024 |   |   |   |   |   |   |   |
| 15 | TUC | TUC-003 | OW-1243 | 1.2 | 05/13/2024 |   |   |   |   |   |   |   |
| 16 | PHX | PHX-004 | OW-1013 | 1.2 | 05/17/2024 |   |   |   |   |   |   |   |
| 17 | GAL | GAL-004 | OW-1481 | 1.2 | 05/21/2024 |   |   |   |   |   |   |   |
| 18 | CHI | CHI-003 | OW-1417 | 1.2 | 05/22/2024 |   |   |   |   |   |   |   |
| 19 | PHX | PHX-005 | OW-1015 | 1.2 | 05/29/2024 |   |   |   |   |   |   |   |
| 20 | FLG | FLG-003 | OW-1351 | 1.2 | 05/31/2024 |   |   |   |   |   |   |   |
| 21 | PHX | PHX-006 | OW-1020 | 1.2 | 05/31/2024 |   |   |   |   |   |   |   |
| 22 | TUC | TUC-004 | OW-1247 | 1.2 | 05/31/2024 |   |   |   |   |   |   |   |
| 23 | TUC | TUC-005 | OW-1249 | 1.2 | 06/03/2024 |   |   |   |   |   |   |   |
| 24 | CHI | CHI-004 | OW-1421 | 1.2 | 06/07/2024 |   |   |   |   |   |   |   |
| 25 | FLG | FLG-004 | OW-1354 | 1.2 | 06/07/2024 |   |   |   |   |   |   |   |
| 26 | MES | MES-003 | OW-1142 | 1.2 | 06/07/2024 |   |   |   |   |   |   |   |
| 27 | PHX | PHX-007 | OW-1023 | 1.2 | 06/07/2024 |   |   |   |   |   |   |   |
| 28 | FLG | FLG-005 | OW-1357 | 1.2 | 06/10/2024 |   |   |   |   |   |   |   |
| 29 | MES | MES-004 | OW-1145 | 1.2 | 06/12/2024 |   |   |   |   |   |   |   |
| 30 | PHX | PHX-008 | OW-1025 | 1.2 | 06/12/2024 |   |   |   |   |   |   |   |
| 31 | MES | MES-005 | OW-1149 | 1.2 | 06/13/2024 |   |   |   |   | 07/10/2025 | 07/19/2025 |   |
| 32 | MES | MES-006 | OW-1152 | 1.2 | 06/14/2024 |   |   |   |   |   |   |   |
| 33 | GAL | GAL-005 | OW-1483 | 1.2 | 06/18/2024 |   |   |   |   |   |   |   |
| 34 | TUC | TUC-006 | OW-1252 | 1.2 | 06/19/2024 |   |   |   |   |   |   |   |
| 35 | MES | MES-007 | OW-1153 | 1.2 | 06/24/2024 |   |   |   |   |   |   |   |
| 36 | PHX | PHX-009 | OW-1029 | 1.2 | 06/24/2024 |   |   |   |   |   |   |   |
| 37 | PHX | PHX-010 | OW-1030 | 1.2 | 06/25/2024 |   |   |   |   |   |   |   |
| 38 | GAL | GAL-006 | OW-1488 | 1.2 | 07/01/2024 |   |   |   |   |   |   |   |
| 39 | MES | MES-008 | OW-1158 | 1.2 | 07/02/2024 |   |   |   |   |   |   |   |
| 40 | PHX | PHX-011 | OW-1034 | 1.2 | 07/12/2024 |   |   |   |   |   |   |   |
| 41 | GAL | GAL-007 | OW-1490 | 1.2 | 07/16/2024 |   |   |   |   |   |   |   |
| 42 | MES | MES-009 | OW-1160 | 1.2 | 07/16/2024 |   |   |   |   | 05/06/2025 | 06/09/2025 |   |
| 43 | PHX | PHX-012 | OW-1038 | 1.2 | 07/23/2024 |   |   |   |   |   |   |   |
| 44 | FLG | FLG-006 | OW-1362 | 1.2 | 08/02/2024 |   |   |   |   |   |   |   |
| 45 | GAL | GAL-008 | OW-1493 | 1.2 | 08/02/2024 |   |   |   |   |   |   |   |
| 46 | CHI | CHI-005 | OW-1423 | 1.2 | 08/05/2024 |   |   |   |   |   |   |   |
| 47 | FLG | FLG-007 | OW-1365 | 1.2 | 08/05/2024 |   |   |   |   |   |   |   |
| 48 | MES | MES-010 | OW-1163 | 1.2 | 08/12/2024 |   |   |   |   |   |   |   |
| 49 | PHX | PHX-013 | OW-1041 | 1.2 | 08/16/2024 |   |   |   |   |   |   |   |
| 50 | CHI | CHI-006 | OW-1428 | 1.2 | 08/20/2024 |   |   |   |   |   |   |   |
| 51 | FLG | FLG-008 | OW-1368 | 1.2 | 08/26/2024 |   |   |   |   |   |   |   |
| 52 | FLG | FLG-009 | OW-1369 | 1.2 | 08/26/2024 |   |   |   |   |   |   |   |
| 53 | PHX | PHX-014 | OW-1042 | 1.2 | 08/29/2024 |   |   |   |   |   |   |   |
| 54 | PHX | PHX-015 | OW-1046 | 1.2 | 08/30/2024 |   |   |   |   | 08/12/2025 | 08/15/2025 |   |
| 55 | CHI | CHI-007 | OW-1429 | 1.2 | 09/02/2024 |   |   |   |   |   |   |   |
| 56 | PHX | PHX-016 | OW-1048 | 1.2 | 09/02/2024 |   |   |   |   |   |   |   |
| 57 | PHX | PHX-017 | OW-1052 | 1.2 | 09/04/2024 |   |   |   |   |   |   |   |
| 58 | MES | MES-011 | OW-1167 | 1.2 | 09/11/2024 |   |   |   |   |   |   |   |
| 59 | PHX | PHX-018 | OW-1054 | 1.2 | 09/13/2024 |   |   |   |   |   |   |   |

… (164 more rows in the original file)

## draft\_tables\_Ivanova.docx

[Open the file](inputs/draft_tables_Ivanova.docx) · Word document, 37 KB

#### Draft table list for VF-24-02

Justin Ivanova, Palo Cristi Animal Health. 27 March 2026. First pass, taken from the workbook tabs.

##### DOG

| Field                               | Kind       | Note              |
|-------------------------------------|------------|-------------------|
| SubjectID                           | text, key  | PHX-001 and so on |
| Clinic                              | text       |                   |
| DogName, Breed, Sex, BirthDate      | text, date |                   |
| Microchip                           | number     |                   |
| OwnerNo, OwnerInitials, OwnerMobile | text       | current owner     |
| ConsentVersion, ConsentDate         | text, date | latest form       |
| GeneticOK, OtherLabsOK, KeepOK      | yes/no     | latest form       |
| WithdrawnDate                       | date       | blank if still in |

##### DRAW

| Field                           | Kind      | Note                      |
|---------------------------------|-----------|---------------------------|
| DrawNo                          | text, key |                           |
| SubjectID                       | text      | to DOG                    |
| Visit                           | text      | Enrolment, Month 3, 6, 12 |
| DrawDateTime                    | date/time |                           |
| ArrivedDateTime, FrozenDateTime | date/time |                           |
| HoursToFreezer                  | number    | Frozen less Draw          |

##### VIAL

| Field                  | Kind         | Note                                 |
|------------------------|--------------|--------------------------------------|
| Label                  | text, key    | HV number                            |
| SubjectID              | text         | to DOG                               |
| DrawNo                 | text         | to DRAW                              |
| ParentLabel            | text         | to VIAL, the vial it was filled from |
| Type, FilledUL, LeftUL | text, number |                                      |
| Freezer, Box, Position | text         | where it is now                      |
| ThawCount              | number       | add one each time                    |
| Status, StatusDate     | text, date   |                                      |
| ShipmentNo             | text         | to SHIPMENT                          |

##### POOL

| Field         | Kind      | Note                                     |
|---------------|-----------|------------------------------------------|
| PoolNo        | text, key |                                          |
| MixedDateTime | date/time |                                          |
| Vials         | text      | labels that went in, separated by commas |

##### SHIPMENT

| Field                          | Kind       | Note |
|--------------------------------|------------|------|
| ShipmentNo                     | text, key  |      |
| ShipDate, Destination, Purpose | date, text |      |

##### TITER

| Field            | Kind               | Note                                        |
|------------------|--------------------|---------------------------------------------|
| SubjectID, Visit | text, key together |                                             |
| IgM              | text               | Pos or Neg                                  |
| IgG              | number             | the second half of the ratio, so 1:16 is 16 |

## freezer\_monitor.csv

[Open the file](inputs/freezer_monitor.csv) · CSV table, 690 KB

| time\_utc | freezer | temp\_c | mode |
|---|---|---|---|
| 2024-03-15T00:03Z | F-01 | -78.9 | routine |
| 2024-03-15T00:06Z | F-02 | -79.9 | routine |
| 2024-03-15T00:09Z | F-03 | -77.9 | routine |
| 2024-03-15T00:12Z | F-04 | -80.8 | routine |
| 2024-03-15T04:03Z | F-01 | -79.1 | routine |
| 2024-03-15T04:06Z | F-02 | -79.1 | routine |
| 2024-03-15T04:09Z | F-03 | -78.0 | routine |
| 2024-03-15T04:12Z | F-04 | -78.8 | routine |
| 2024-03-15T08:03Z | F-01 | -78.6 | routine |
| 2024-03-15T08:06Z | F-02 | -80.8 | routine |
| 2024-03-15T08:09Z | F-03 | -79.1 | routine |
| 2024-03-15T08:12Z | F-04 | -79.8 | routine |
| 2024-03-15T12:03Z | F-01 | -79.1 | routine |
| 2024-03-15T12:06Z | F-02 | -80.3 | routine |
| 2024-03-15T12:09Z | F-03 | -78.2 | routine |
| 2024-03-15T12:12Z | F-04 | -79.3 | routine |
| 2024-03-15T16:03Z | F-01 | -78.9 | routine |
| 2024-03-15T16:06Z | F-02 | -79.0 | routine |
| 2024-03-15T16:09Z | F-03 | -77.8 | routine |
| 2024-03-15T16:12Z | F-04 | -80.9 | routine |
| 2024-03-15T20:03Z | F-01 | -78.7 | routine |
| 2024-03-15T20:06Z | F-02 | -79.3 | routine |
| 2024-03-15T20:09Z | F-03 | -78.2 | routine |
| 2024-03-15T20:12Z | F-04 | -79.6 | routine |
| 2024-03-16T00:03Z | F-01 | -78.6 | routine |
| 2024-03-16T00:06Z | F-02 | -79.7 | routine |
| 2024-03-16T00:09Z | F-03 | -78.0 | routine |
| 2024-03-16T00:12Z | F-04 | -79.8 | routine |
| 2024-03-16T04:03Z | F-01 | -78.3 | routine |
| 2024-03-16T04:06Z | F-02 | -79.9 | routine |
| 2024-03-16T04:09Z | F-03 | -77.4 | routine |
| 2024-03-16T04:12Z | F-04 | -80.6 | routine |
| 2024-03-16T08:03Z | F-01 | -78.1 | routine |
| 2024-03-16T08:06Z | F-02 | -79.8 | routine |
| 2024-03-16T08:09Z | F-03 | -77.9 | routine |
| 2024-03-16T08:12Z | F-04 | -80.4 | routine |
| 2024-03-16T12:03Z | F-01 | -79.4 | routine |
| 2024-03-16T12:06Z | F-02 | -80.4 | routine |
| 2024-03-16T12:09Z | F-03 | -77.2 | routine |
| 2024-03-16T12:12Z | F-04 | -80.2 | routine |
| 2024-03-16T16:03Z | F-01 | -78.4 | routine |
| 2024-03-16T16:06Z | F-02 | -79.1 | routine |
| 2024-03-16T16:09Z | F-03 | -78.5 | routine |
| 2024-03-16T16:12Z | F-04 | -81.1 | routine |
| 2024-03-16T20:03Z | F-01 | -78.9 | routine |
| 2024-03-16T20:06Z | F-02 | -79.6 | routine |
| 2024-03-16T20:09Z | F-03 | -77.8 | routine |
| 2024-03-16T20:12Z | F-04 | -79.9 | routine |
| 2024-03-17T00:03Z | F-01 | -78.9 | routine |
| 2024-03-17T00:06Z | F-02 | -78.7 | routine |
| 2024-03-17T00:09Z | F-03 | -77.7 | routine |
| 2024-03-17T00:12Z | F-04 | -82.2 | routine |
| 2024-03-17T04:03Z | F-01 | -78.2 | routine |
| 2024-03-17T04:06Z | F-02 | -79.8 | routine |
| 2024-03-17T04:09Z | F-03 | -77.7 | routine |
| 2024-03-17T04:12Z | F-04 | -80.3 | routine |
| 2024-03-17T08:03Z | F-01 | -78.1 | routine |
| 2024-03-17T08:06Z | F-02 | -80.0 | routine |
| 2024-03-17T08:09Z | F-03 | -78.2 | routine |

… (18,572 more rows in the original file)

## monthly\_extract\_layout\_v1.4.xlsx

[Open the file](inputs/monthly_extract_layout_v1.4.xlsx) · Excel workbook, 7 KB

**Sheet: Fields**

| # | Field | Type | Length | Required | Rule |
|---|---|---|---|---|---|
| 1 | VIAL\_ID | Text | 8 | Yes | Unique in the file. The label on the tube. |
| 2 | SUBJECT\_ID | Text | 7 | Yes | One subject number, must be on the enrolment list |
| 3 | VISIT | Text | 3 | Yes | ENR, M03, M06, M12 |
| 4 | SAMPLE\_TYPE | Text | 3 | Yes | SER, EDT, DNA |
| 5 | PARENT\_ID | Text | 8 | No | VIAL\_ID of the vial it was filled from. Must be in the same file. |
| 6 | DRAW\_DTTM | Date/time | 16 | Yes | YYYY-MM-DD HH:MM |
| 7 | FREEZE\_DTTM | Date/time | 16 | Yes | YYYY-MM-DD HH:MM |
| 8 | HOURS\_TO\_FREEZE | Number | 4.1 | Yes | 0.0 to 99.9 |
| 9 | THAW\_CT | Number | 2 | Yes | Count under SOP-014 |
| 10 | FILLED\_UL | Number | 5 | Yes |   |
| 11 | LEFT\_UL | Number | 5 | Yes | 0 if the vial has left |
| 12 | FREEZER | Text | 4 | No | Blank if the vial has left |
| 13 | BOX | Text | 6 | No |   |
| 14 | POSITION | Text | 2 | No |   |
| 15 | STATUS | Text | 1 | Yes | H on hand, S shipped, U used up, D destroyed |
| 16 | STATUS\_DT | Date | 10 | No | YYYY-MM-DD |
| 17 | SHIPMENT\_NO | Text | 9 | No |   |
| 18 | CONSENT\_VER | Text | 3 | Yes | 1.2 or 2.0 |
| 19 | CONSENT\_OK | Text | 1 | Yes | Y or N |
| 20 | WITHDRAWN\_DT | Date | 10 | No | YYYY-MM-DD |

**Sheet: File rules**

- VF-24-02 monthly sample extract, layout 1.4, 16 February 2026
- Owner: Leilani Hawkins, Palo Cristi Animal Health
- 1. One CSV file a month, due on the 5th, covering up to the last day of the month before.
- 2. One row for every vial registered since the study began, including vials that have left.
- 3. Fields in the order on the Fields tab. No extra fields.
- 4. Our study system checks the file when it loads. If a required field is empty, a VIAL\_ID appears twice or a SUBJECT\_ID is not on the enrolment list, it rejects the whole file.
- 5. The layout is fixed until our August 2026 release. Companion files can be sent alongside and are stored with the study, but are not loaded.

## owner\_consent\_forms\_1.2\_and\_2.0.pdf

[Open the file](inputs/owner_consent_forms_1.2_and_2.0.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
VF-24-02 owner consent
Page 1
Palo Cristi Animal Health
Owner consent, study VF-24-02
Form 1.2. In use from 4 March 2024 to 12 January 2025
Dog
Clinic
Owner
Phone
1.  My dog has, or may have, Valley fever. I agree that the clinic may take blood from my dog at enrolment
and at later visits.
2.  Encanto Veterinary Biorepository will store the samples. Encanto and Palo Cristi Animal Health will use
them to test for Valley fever antibodies and to check those tests.
3.  My dog's samples may be mixed with samples from other dogs to make control serum.
4.  My dog's samples will not be used for genetic testing, alone or mixed with others.
5.  My dog's samples will not be sent to any other laboratory, alone or mixed with others.
6.  This form covers samples taken from my dog at any clinic in the study, from today and for as long as I
own the dog.
7.  If my dog goes to a new owner, this form still covers the samples taken while the dog was mine. The
new owner must sign before more samples are taken.
8.  I may stop at any time by telling any clinic in the study. This takes effect on the day the clinic receives
my notice. From that day, no sample taken from my dog while I owned it may be used or sent
anywhere, whether it is on its own or mixed with samples from other dogs. What remains will be
destroyed.
Signed ____________________________   Date ________________

--- page 2 of 2 ---
VF-24-02 owner consent
Page 2
Palo Cristi Animal Health
Owner consent, study VF-24-02
Form 2.0. In use from 13 January 2025
Dog
Clinic
Owner
Phone
1.  My dog has, or may have, Valley fever. I agree that the clinic may take blood from my dog at enrolment
and at later visits.
2.  Encanto Veterinary Biorepository will store the samples. Encanto and Palo Cristi Animal Health will use
them to test for Valley fever antibodies and to check those tests. The samples may be mixed with
samples from other dogs.
3.  I also agree to the uses I tick here. A use I do not tick is not allowed, whether my dog's sample is on its
own or mixed with others.
[  ] Genetic testing of the samples
[  ] Sending the samples to laboratories other than Encanto and Palo Cristi
[  ] Keeping the samples after the study ends
4.  This form covers samples taken from my dog at any clinic in the study, from today and for as long as I
own the dog. For those samples it replaces any form I signed before.
5.  Samples already taken from my dog while I have owned it:
[  ] This form covers those as well
If I do not tick this, they stay under the form I signed before.
6.  If my dog goes to a new owner, this form still covers the samples taken while the dog was mine. The
new owner must sign before more samples are taken.
7.  I may stop at any time by telling any clinic in the study. This takes effect on the day the clinic receives
my notice, and it covers every sample taken from my dog while I owned it. From that day my dog's own
vials, and anything filled or extracted from them, may not be used or sent anywhere, and will be
destroyed. Samples that were mixed with those of other dogs before that day stay in use.
Signed ____________________________   Date ________________
```

## questions\_for\_the\_database.docx

[Open the file](inputs/questions_for_the_database.docx) · Word document, 37 KB

#### What we need the database to answer

Study VF-24-02. Leilani Hawkins, Palo Cristi Animal Health, 2 April 2026

These are the questions we asked most often over the last year. Each took somebody a day or more with the workbook. Where a date is needed, use close of business on 31 March 2026, the day the files were copied.

1.  How many different dogs are in the study? Which subject numbers belong to the same dog?

2.  Which draws took more than 8 hours to get from the dog to the freezer? Give the number and list the draw numbers.

3.  On the evening F-03 failed in January, how many vials have to be counted as thawed under SOP-014?

4.  Of the vials on hand, how many stand at no thaws, one, two, three, and four or more, counted the way SOP-014 counts them?

5.  Of the vials on hand, how many could we send to Rincon Genomics for genetic testing under the owners' consent as it stands? Split the number by sample type.

6.  Which vials have we shipped that the owner's consent did not allow on the day they shipped? Give the shipment, label and reason for each. Where the owner had withdrawn, say whether the withdrawal was already in the consent tracker on the ship date.

7.  Which dogs are in pool PL-07, and how many microliters of it came from each dog?

8.  For how many subject numbers was the Month 6 IgG titer a quarter of the Enrolment titer or less? Read \<1:2 as 1:1 and \>=1:256 as 1:256. Where a report was corrected, use the correction.

We will ask all eight again next quarter, for other dates, other freezers and other pools.

## serology\_results.csv

[Open the file](inputs/serology_results.csv) · CSV table, 51 KB

| report\_no | reported | draw\_no | test | result | status | replaces |
|---|---|---|---|---|---|---|
| R-03101 | 03/22/2024 | DR-20401 | IgG | 1:8 | Final |   |
| R-03102 | 03/22/2024 | DR-20401 | IgM | Neg | Final |   |
| R-03103 | 03/25/2024 | DR-20402 | IgG | 1:16 | Final |   |
| R-03104 | 03/25/2024 | DR-20402 | IgM | Pos | Final |   |
| R-03105 | 03/25/2024 | DR-20403 | IgG | 1:16 | Final |   |
| R-03106 | 03/25/2024 | DR-20403 | IgM | Pos | Final |   |
| R-03107 | 03/27/2024 | DR-20404 | IgG | &gt;=1:256 | Final |   |
| R-03108 | 03/27/2024 | DR-20404 | IgM | Pos | Final |   |
| R-03109 | 03/27/2024 | DR-20406 | IgG | 1:8 | Final |   |
| R-03110 | 03/27/2024 | DR-20406 | IgM | Pos | Final |   |
| R-03111 | 03/29/2024 | DR-20405 | IgG | 1:32 | Final |   |
| R-03112 | 03/29/2024 | DR-20405 | IgM | Neg | Final |   |
| R-03113 | 04/07/2024 | DR-20407 | IgG | 1:64 | Final |   |
| R-03114 | 04/07/2024 | DR-20407 | IgM | Pos | Final |   |
| R-03115 | 04/16/2024 | DR-20408 | IgG | 1:64 | Final |   |
| R-03116 | 04/16/2024 | DR-20408 | IgM | Pos | Final |   |
| R-03117 | 04/27/2024 | DR-20409 | IgG | 1:64 | Final |   |
| R-03118 | 04/27/2024 | DR-20409 | IgM | Pos | Final |   |
| R-03119 | 04/27/2024 | DR-20410 | IgG | &gt;=1:256 | Final |   |
| R-03120 | 04/27/2024 | DR-20410 | IgM | Pos | Final |   |
| R-03121 | 05/01/2024 | DR-20411 | IgG | 1:64 | Final |   |
| R-03122 | 05/01/2024 | DR-20411 | IgM | Pos | Final |   |
| R-03123 | 05/01/2024 | DR-20412 | IgG | 1:128 | Final |   |
| R-03124 | 05/01/2024 | DR-20412 | IgM | Neg | Final |   |
| R-03125 | 05/08/2024 | DR-20413 | IgG | 1:32 | Final |   |
| R-03126 | 05/08/2024 | DR-20413 | IgM | Neg | Final |   |
| R-03127 | 05/12/2024 | DR-20414 | IgG | 1:8 | Final |   |
| R-03128 | 05/12/2024 | DR-20414 | IgM | Neg | Final |   |
| R-03129 | 05/18/2024 | DR-20415 | IgG | 1:16 | Final |   |
| R-03130 | 05/18/2024 | DR-20415 | IgM | Pos | Final |   |
| R-03131 | 05/21/2024 | DR-20416 | IgG | 1:32 | Final |   |
| R-03132 | 05/21/2024 | DR-20416 | IgM | Neg | Final |   |
| R-03133 | 05/25/2024 | DR-20417 | IgG | 1:64 | Final |   |
| R-03134 | 05/25/2024 | DR-20417 | IgM | Pos | Final |   |
| R-03135 | 05/25/2024 | DR-20418 | IgG | 1:128 | Final |   |
| R-03136 | 05/25/2024 | DR-20418 | IgM | Neg | Final |   |
| R-03137 | 06/02/2024 | DR-20419 | IgG | 1:128 | Final |   |
| R-03138 | 06/02/2024 | DR-20419 | IgM | Pos | Final |   |
| R-03139 | 06/04/2024 | DR-20422 | IgG | 1:64 | Final |   |
| R-03140 | 06/04/2024 | DR-20422 | IgM | Pos | Final |   |
| R-03141 | 06/05/2024 | DR-20420 | IgG | 1:32 | Final |   |
| R-03142 | 06/05/2024 | DR-20420 | IgM | Pos | Final |   |
| R-03143 | 06/05/2024 | DR-20421 | IgG | 1:32 | Final |   |
| R-03144 | 06/05/2024 | DR-20421 | IgM | Pos | Final |   |
| R-03145 | 06/09/2024 | DR-20425 | IgG | 1:32 | Final |   |
| R-03146 | 06/09/2024 | DR-20425 | IgM | Pos | Final |   |
| R-03147 | 06/09/2024 | DR-20426 | IgG | 1:64 | Final |   |
| R-03148 | 06/09/2024 | DR-20426 | IgM | Neg | Final |   |
| R-03149 | 06/10/2024 | DR-20423 | IgG | 1:8 | Final |   |
| R-03150 | 06/10/2024 | DR-20423 | IgM | Neg | Final |   |
| R-03151 | 06/11/2024 | DR-20427 | IgG | 1:128 | Final |   |
| R-03152 | 06/11/2024 | DR-20427 | IgM | Neg | Final |   |
| R-03153 | 06/12/2024 | DR-20424 | IgG | 1:128 | Final |   |
| R-03154 | 06/12/2024 | DR-20424 | IgM | Pos | Final |   |
| R-03155 | 06/14/2024 | DR-20431 | IgG | 1:64 | Final |   |
| R-03156 | 06/14/2024 | DR-20431 | IgM | Pos | Final |   |
| R-03157 | 06/15/2024 | DR-20429 | IgG | &gt;=1:256 | Final |   |
| R-03158 | 06/15/2024 | DR-20429 | IgM | Neg | Final |   |
| R-03159 | 06/16/2024 | DR-20428 | IgG | 1:2 | Final |   |

… (1,110 more rows in the original file)

## shipments.csv

[Open the file](inputs/shipments.csv) · CSV table, 27 KB

| shipment | line | shipped | to | purpose | label | type | ul\_sent |
|---|---|---|---|---|---|---|---|
| SH-24-001 | 1 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004136 | SER | 150 |
| SH-24-001 | 2 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004289 | SER | 500 |
| SH-24-001 | 3 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004315 | SER | 500 |
| SH-24-001 | 4 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004007 | SER | 500 |
| SH-24-001 | 5 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004099 | SER | 500 |
| SH-24-001 | 6 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004400 | SER | 400 |
| SH-24-001 | 7 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004086 | SER | 140 |
| SH-24-001 | 8 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004369 | SER | 500 |
| SH-24-001 | 9 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004069 | SER | 500 |
| SH-24-001 | 10 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004284 | SER | 150 |
| SH-24-001 | 11 | 2024-09-09 | Palo Cristi Animal Health | Confirmatory serology | HV004313 | SER | 500 |
| SH-24-002 | 1 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004294 | SER | 400 |
| SH-24-002 | 2 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004102 | SER | 400 |
| SH-24-002 | 3 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004095 | SER | 450 |
| SH-24-002 | 4 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004056 | SER | 500 |
| SH-24-002 | 5 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004036 | SER | 500 |
| SH-24-002 | 6 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004074 | SER | 500 |
| SH-24-002 | 7 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004097 | SER | 500 |
| SH-24-002 | 8 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004143 | SER | 500 |
| SH-24-002 | 9 | 2024-09-16 | Palo Cristi Animal Health | Confirmatory serology | HV004333 | SER | 100 |
| SH-24-003 | 1 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004518 | SER | 500 |
| SH-24-003 | 2 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004595 | SER | 400 |
| SH-24-003 | 3 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004798 | SER | 450 |
| SH-24-003 | 4 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004062 | SER | 400 |
| SH-24-003 | 5 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004985 | SER | 100 |
| SH-24-003 | 6 | 2024-12-12 | Palo Cristi Animal Health | Confirmatory serology | HV004727 | SER | 450 |
| SH-24-004 | 1 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004264 | SER | 450 |
| SH-24-004 | 2 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004946 | SER | 500 |
| SH-24-004 | 3 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004794 | SER | 400 |
| SH-24-004 | 4 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004489 | SER | 400 |
| SH-24-004 | 5 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004581 | SER | 500 |
| SH-24-004 | 6 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | hv004662 | SER | 500 |
| SH-24-004 | 7 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004203 | SER | 150 |
| SH-24-004 | 8 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004921 | SER | 500 |
| SH-24-004 | 9 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004753 | SER | 400 |
| SH-24-004 | 10 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004045 | SER | 500 |
| SH-24-004 | 11 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004782 | SER | 450 |
| SH-24-004 | 12 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004149 | SER | 400 |
| SH-24-004 | 13 | 2024-12-18 | Palo Cristi Animal Health | Confirmatory serology | HV004672 | SER | 450 |
| SH-25-005 | 1 | 2025-02-17 | Rincon Genomics | Genetic | HV004355 | EDT | 1000 |
| SH-25-005 | 2 | 2025-02-17 | Rincon Genomics | Genetic | HV005360 | EDT | 1000 |
| SH-25-005 | 3 | 2025-02-17 | Rincon Genomics | Genetic | HV004832 | EDT | 500 |
| SH-25-005 | 4 | 2025-02-17 | Rincon Genomics | Genetic | HV004826 | EDT | 1000 |
| SH-25-005 | 5 | 2025-02-17 | Rincon Genomics | Genetic | HV004827 | EDT | 1000 |
| SH-25-005 | 6 | 2025-02-17 | Rincon Genomics | Genetic | HV005344 | EDT | 1000 |
| SH-25-005 | 7 | 2025-02-17 | Rincon Genomics | Genetic | HV005359 | EDT | 1000 |
| SH-25-006 | 1 | 2025-02-26 | Rincon Genomics | Genetic | HV004546 | EDT | 1000 |
| SH-25-007 | 1 | 2025-04-21 | Rincon Genomics | Genetic | HV004547 | EDT | 1000 |
| SH-25-007 | 2 | 2025-04-21 | Rincon Genomics | Genetic | HV005158 | EDT | 1000 |
| SH-25-008 | 1 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004638 | SER | 500 |
| SH-25-008 | 2 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004773 | SER | 100 |
| SH-25-008 | 3 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004874 | SER | 100 |
| SH-25-008 | 4 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV005329 | SER | 500 |
| SH-25-008 | 5 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004884 | SER | 500 |
| SH-25-008 | 6 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV005134 | SER | 150 |
| SH-25-008 | 7 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004250 | SER | 450 |
| SH-25-008 | 8 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004395 | SER | 500 |
| SH-25-008 | 9 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004134 | SER | 150 |
| SH-25-008 | 10 | 2025-05-12 | Palo Cristi Animal Health | Confirmatory serology | HV004678 | SER | 120 |

… (287 more rows in the original file)

## thaw\_log.csv

[Open the file](inputs/thaw_log.csv) · CSV table, 32 KB

| entry | thawed\_at | label | reason | by |
|---|---|---|---|---|
| 1 | 05/06/2024 10:12 | HV004057 | Assay rerun | A Fields |
| 2 | 05/06/2024 15:27 | HV004064 | QC | A Fields |
| 3 | 05/08/2024 15:24 | HV004053 | Volume check | A Le |
| 4 | 05/13/2024 12:17 | HV004061 | Assay rerun | A Le |
| 5 | 05/15/2024 11:15 | HV004039 | Assay rerun | R Fox |
| 6 | 05/15/2024 11:26 | HV004045 | Assay rerun | G Jones |
| 7 | 05/16/2024 09:32 | HV004057 | Assay rerun | A Le |
| 8 | 05/17/2024 14:48 | HV004053 | Assay rerun | G Jones |
| 9 | 05/20/2024 13:47 | HV004064 | Volume check | R Fox |
| 10 | 05/20/2024 15:21 | HV004057 | Volume check | A Le |
| 11 | 05/21/2024 13:46 | HV004051 | Assay rerun | A Le |
| 12 | 05/22/2024 13:26 | HV004069 | Volume check | A Fields |
| 13 | 05/24/2024 13:45 | HV004040 | Assay rerun | A Fields |
| 14 | 05/27/2024 08:44 | HV004061 | Volume check | A Le |
| 15 | 05/28/2024 11:17 | HV004024 | QC | G Jones |
| 16 | 05/31/2024 09:18 | HV004040 | QC | A Le |
| 17 | 06/03/2024 10:58 | HV004064 | Volume check | A Fields |
| 18 | 06/03/2024 13:10 | HV004059 | DNA extraction | A Le |
| 19 | 06/03/2024 13:56 | HV004048 | DNA extraction | A Le |
| 20 | 06/03/2024 14:48 | HV004077 | QC | G Jones |
| 21 | 06/06/2024 13:01 | HV004053 | Sub-aliquot | A Fields |
| 22 | 06/07/2024 14:13 | HV004064 | Volume check | A Fields |
| 23 | 06/10/2024 09:48 | HV004024 | Assay rerun | A Le |
| 24 | 06/10/2024 12:16 | HV004092 | Sub-aliquot | A Le |
| 25 | 06/10/2024 12:32 | HV004061 | Volume check | G Jones |
| 26 | 06/10/2024 13:40 | HV004075 | DNA extraction | A Le |
| 27 | 06/10/2024 15:11 | HV004046 | Assay rerun | A Fields |
| 28 | 06/11/2024 11:06 | HV004077 | Sub-aliquot | G Jones |
| 29 | 06/11/2024 11:31 | HV004060 | DNA extraction | G Jones |
| 30 | 06/17/2024 12:45 | HV004046 | Sub-aliquot | G Jones |
| 31 | 06/21/2024 08:51 | HV004068 | Assay rerun | A Le |
| 32 | 06/21/2024 09:14 | HV004025 | Sub-aliquot | R Fox |
| 33 | 06/21/2024 09:59 | HV004097 | Assay rerun | A Le |
| 34 | 06/21/2024 12:49 | HV004065 | DNA extraction | R Fox |
| 35 | 06/24/2024 08:27 | HV004040 | Assay rerun | A Fields |
| 36 | 06/24/2024 09:46 | HV004176 | Volume check | G Jones |
| 37 | 06/27/2024 09:49 | HV004068 | Assay rerun | A Le |
| 38 | 06/28/2024 11:54 | HV004210 | QC | A Le |
| 39 | 06/28/2024 12:52 | HV004222 | DNA extraction | R Fox |
| 40 | 07/01/2024 13:28 | HV004041 | Volume check | A Le |
| 41 | 07/03/2024 09:36 | HV004104 | Sub-aliquot | A Fields |
| 42 | 07/04/2024 10:55 | HV004138 | QC | R Fox |
| 43 | 07/08/2024 09:45 | HV004188 | DNA extraction | R Fox |
| 44 | 07/08/2024 12:44 | HV004039 | Sub-aliquot | G Jones |
| 45 | 07/10/2024 13:35 | HV004052 | Sub-aliquot | R Fox |
| 46 | 07/10/2024 14:02 | HV004086 | Sub-aliquot | A Le |
| 47 | 07/15/2024 10:04 | HV004141 | DNA extraction | A Le |
| 48 | 07/19/2024 10:41 | HV004249 | Sub-aliquot | A Le |
| 49 | 07/22/2024 09:40 | HV004133 | Volume check | G Jones |
| 50 | 07/22/2024 13:04 | HV004112 | DNA extraction | R Fox |
| 51 | 07/22/2024 14:47 | HV004273 | QC | R Fox |
| 52 | 07/23/2024 11:02 | HV004041 | Sub-aliquot | A Le |
| 53 | 07/23/2024 11:42 | HV004247 | DNA extraction | G Jones |
| 54 | 07/26/2024 09:33 | HV004215 | DNA extraction | R Fox |
| 55 | 07/26/2024 15:17 | HV004063 | Volume check | A Fields |
| 56 | 07/29/2024 09:57 | HV004254 | DNA extraction | G Jones |
| 57 | 07/29/2024 10:46 | HV004117 | DNA extraction | A Le |
| 58 | 07/29/2024 13:47 | HV004182 | DNA extraction | A Fields |
| 59 | 07/31/2024 13:58 | HV004092 | Assay rerun | G Jones |

… (600 more rows in the original file)
