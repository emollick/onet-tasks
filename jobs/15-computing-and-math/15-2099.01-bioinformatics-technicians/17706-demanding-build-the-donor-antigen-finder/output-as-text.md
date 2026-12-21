# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## antigen\_finder.html

[Open the file](output/antigen_finder.html) · web page, 2.5 MB

```
Antigen finder 

    Antigen finder

    DIN 
     
     Look up  

   Patient

     Any ABO  O  A  B  AB  
    Any D  D POS  D NEG  

    Day of transfusion 

   Rh type or shortcut

   Must be negative for

    More antigens  
 
   Unit

     Already irradiated 
     Leave out frozen units 
     Same ABO as the patient only 
   At most   days old on the day 
   Order   Shortest dated first  Freshest first   
    Clear all
```

## antigen\_finder.sqlite

[Open the file](output/antigen_finder.sqlite) · SQLite database, 30.4 MB

**Table: build\_info** (7 rows)

| item | value |
|---|---|
| shelf as of close of business | 2026-12-09 |
| built | 2026-12-10 23:01 |
| inventory file | rbc\_inventory\_2026-12-09.csv |
| array files | HT24\_genotypes\_v2\_runs.csv, HT24\_genotypes\_v3\_runs.csv |
| rules | SOP-IRL-022 rev 7 |
| panel | HemaType-24, manifest rev F |
| internal | Holds donor numbers. Not for hospitals (SOP-IRL-022 6.1) |

**Table: antigen** (35 rows)

| antigen | system | label\_negative | label\_positive | markers | sort |
|---|---|---|---|---|---|
| C | Rh | C− | C+ | HT24-01, HT24-03, HT24-04 | 0 |
| c | Rh | c− | c+ | HT24-01 | 1 |
| E | Rh | E− | E+ | HT24-02 | 2 |
| e | Rh | e− | e+ | HT24-02 | 3 |
| Cw | Rh | Cw− | Cw+ |   | 4 |
| V | Rh | V− | V+ | HT24-03, HT24-04 | 5 |
| VS | Rh | VS− | VS+ | HT24-03 | 6 |
| K | Kell | K− | K+ | HT24-05 | 7 |
| k | Kell | k− | k+ | HT24-05 | 8 |
| Kpa | Kell | Kp(a−) | Kp(a+) | HT24-06 | 9 |
| Kpb | Kell | Kp(b−) | Kp(b+) | HT24-06 | 10 |
| Jsa | Kell | Js(a−) | Js(a+) | HT24-07 | 11 |
| Jsb | Kell | Js(b−) | Js(b+) | HT24-07 | 12 |
| Fya | Duffy | Fy(a−) | Fy(a+) | HT24-09, HT24-08 | 13 |
| Fyb | Duffy | Fy(b−) | Fy(b+) | HT24-09, HT24-08, HT24-10 | 14 |

… (20 more rows in the original file)

**Table: donor** (5,203 rows)

| donor\_no | abo | rh | donor\_status | deferred\_until | deferral\_code | last\_donation | last\_procedure | next\_eligible |
|---|---|---|---|---|---|---|---|---|
| D104003 | O | NEG | ACTIVE |   |   | 2026-03-11 | WB | 2026-05-06 |
| D104006 | O | POS | ACTIVE |   |   | 2024-08-21 | WB | 2024-10-16 |
| D104015 | A | POS | ACTIVE |   |   | 2025-10-11 | WB | 2025-12-06 |
| D104027 | A | POS | ACTIVE |   |   | 2025-11-11 | WB | 2026-01-06 |
| D104029 | A | POS | ACTIVE |   |   | 2024-02-28 | WB | 2024-04-24 |
| D104034 | O | NEG | ACTIVE |   |   | 2024-01-02 | WB | 2024-02-27 |
| D104037 | O | POS | ACTIVE |   |   | 2023-12-17 | WB | 2024-02-11 |
| D104049 | A | POS | ACTIVE |   |   | 2025-10-02 | WB | 2025-11-27 |
| D104063 | O | NEG | ACTIVE |   |   | 2025-06-22 | WB | 2025-08-17 |
| D104067 | A | POS | DEFERRED-TEMP | 2027-07-29 | TRAVEL | 2025-10-31 | WB | 2025-12-26 |
| D104078 | A | POS | ACTIVE |   |   | 2026-12-05 | WB | 2027-01-30 |
| D104079 | O | POS | ACTIVE |   |   | 2024-06-05 | WB | 2024-07-31 |
| D104083 | B | POS | ACTIVE |   |   | 2026-07-31 | WB | 2026-09-25 |
| D104086 | O | POS | ACTIVE |   |   | 2024-04-23 | WB | 2024-06-18 |
| D104094 | O | POS | ACTIVE |   |   | 2026-11-14 | WB | 2027-01-09 |

… (5,188 more rows in the original file)

**Table: donor\_number** (5,270 rows)

| number\_used | donor\_no |
|---|---|
| D104003 | D104003 |
| D104006 | D104006 |
| D104015 | D104015 |
| D104027 | D104027 |
| D104029 | D104029 |
| D104034 | D104034 |
| D104037 | D104037 |
| D104049 | D104049 |
| D104063 | D104063 |
| D104067 | D104067 |
| D104078 | D104078 |
| D104079 | D104079 |
| D104083 | D104083 |
| D104086 | D104086 |
| D104094 | D104094 |

… (5,255 more rows in the original file)

**Table: donation** (13,261 rows)

| din | number\_used | donor\_no | collected | procedure | site |
|---|---|---|---|---|---|
| W812716249311 | D122540 | D122540 | 2016-10-20 | WB | MOB-2 |
| W812718122819 | D135189 | D135189 | 2018-02-14 | WB | MOB-1 |
| W812719162109 | D124251 | D124251 | 2019-05-03 | WB | TPA |
| W812720155104 | D128464 | D128464 | 2020-04-18 | WB | MOB-3 |
| W812721137753 | D138396 | D138396 | 2021-03-16 | WB | TPA |
| W812722179756 | D104299 | D104299 | 2022-06-06 | WB | MOB-2 |
| W812722212119 | D117146 | D117146 | 2022-08-09 | WB | MOB-2 |
| W812723101062 | D139255 | D139255 | 2023-01-03 | WB | CLW |
| W812723101121 | D125241 | D125241 | 2023-01-03 | WB | TPA |
| W812723101145 | D114113 | D114113 | 2023-01-03 | WB | CLW |
| W812723101213 | D131655 | D131655 | 2023-01-03 | WB | MOB-1 |
| W812723101252 | D117897 | D117897 | 2023-01-03 | WB | TPA |
| W812723101542 | D106180 | D106180 | 2023-01-04 | WB | MOB-1 |
| W812723101614 | D113373 | D113373 | 2023-01-04 | WB | TPA |
| W812723101622 | D115845 | D115845 | 2023-01-04 | WB | MOB-2 |

… (13,246 more rows in the original file)

**Table: array\_plate** (20 rows)

| plate | run\_date | suite | source\_file | samples | passed | reason |
|---|---|---|---|---|---|---|
| HT2-001 | 2024-03-20 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-002 | 2024-06-08 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-003 | 2024-08-17 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-004 | 2024-10-13 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-005 | 2025-01-02 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-006 | 2025-03-08 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-007 | 2025-05-30 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-008 | 2025-08-06 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-009 | 2025-09-30 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-010 | 2025-11-22 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-011 | 2026-01-29 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-012 | 2026-04-07 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-013 | 2026-06-05 | 2 | HT24\_genotypes\_v2\_runs.csv | 94 | 1 | controls passed |
| HT2-014 | 2026-08-10 | 2 | HT24\_genotypes\_v2\_runs.csv | 82 | 1 | controls passed |
| HT3-001 | 2026-11-02 | 3 | HT24\_genotypes\_v3\_runs.csv | 94 | 1 | controls passed |

… (5 more rows in the original file)

**Table: array\_call** (41,883 rows)

| plate | well | din | marker | gene | cdna\_change | as\_exported | cdna\_call |
|---|---|---|---|---|---|---|---|
| HT2-001 | A01 | W812724105400 | HT24-01 | RHCE | c.307C&gt;T | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-02 | RHCE | c.676G&gt;C | G/G | G/G |
| HT2-001 | A01 | W812724105400 | HT24-03 | RHCE | c.733C&gt;G | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-04 | RHCE | c.1006G&gt;T | G/G | G/G |
| HT2-001 | A01 | W812724105400 | HT24-05 | KEL | c.578C&gt;T | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-06 | KEL | c.841C&gt;T | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-07 | KEL | c.1790T&gt;C | T/T | T/T |
| HT2-001 | A01 | W812724105400 | HT24-08 | ACKR1 | c.-67T&gt;C | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-09 | ACKR1 | c.125G&gt;A | A/A | A/A |
| HT2-001 | A01 | W812724105400 | HT24-10 | ACKR1 | c.265C&gt;T | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-11 | SLC14A1 | c.838G&gt;A | G/G | G/G |
| HT2-001 | A01 | W812724105400 | HT24-12 | GYPA | c.59C&gt;T | T/T | T/T |
| HT2-001 | A01 | W812724105400 | HT24-13 | GYPB | c.143T&gt;C | T/C | C/T |
| HT2-001 | A01 | W812724105400 | HT24-14 | GYPB | c.230C&gt;T | C/C | C/C |
| HT2-001 | A01 | W812724105400 | HT24-15 | GYPB | c.270+5G&gt;T | G/G | G/G |

… (41,868 more rows in the original file)

**Table: determination** (74,738 rows)

| id | donor\_no | antigen | din | kind | method | test\_date | reported | result | counted | why\_not\_counted | note | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | D131533 | K | W812723101713 | serology | IS | 2023-01-04 | NEG | neg | 1 |   |   | AG200001 |
| 2 | D113654 | E | W812723101845 | serology | IS | 2023-01-04 | POS | pos | 1 |   |   | AG200002 |
| 3 | D113654 | K | W812723101845 | serology | IS | 2023-01-05 | NEG | neg | 1 |   |   | AG200003 |
| 4 | D131533 | C | W812723101713 | serology | IS | 2023-01-06 | POS | pos | 1 |   |   | AG200004 |
| 5 | D131533 | E | W812723101713 | serology | IS | 2023-01-06 | NEG | neg | 1 |   |   | AG200005 |
| 6 | D113654 | C | W812723101845 | serology | IS | 2023-01-06 | POS | pos | 1 |   |   | AG200006 |
| 7 | D108649 | K | W812723102211 | serology | IS | 2023-01-06 | NEG | neg | 1 |   |   | AG200007 |
| 8 | D112185 | C | W812723102726 | serology | IS | 2023-01-06 | POS | pos | 1 |   |   | AG200008 |
| 9 | D112185 | K | W812723102726 | serology | IS | 2023-01-06 | NEG | neg | 1 |   |   | AG200009 |
| 10 | D114068 | K | W812723102883 | serology | IS | 2023-01-06 | POS | pos | 1 |   |   | AG200010 |
| 11 | D130659 | e | W812723102956 | serology | IS | 2023-01-06 | POS | pos | 1 |   |   | AG200011 |
| 12 | D130659 | S | W812723102956 | serology | IAT | 2023-01-06 | POS | pos | 1 |   |   | AG200012 |
| 13 | D108649 | C | W812723102211 | serology | IS | 2023-01-07 | POS | pos | 1 |   |   | AG200013 |
| 14 | D108649 | E | W812723102211 | serology | IS | 2023-01-07 | NEG | neg | 1 |   |   | AG200014 |
| 15 | D123747 | C | W812723102658 | serology | IS | 2023-01-07 | POS | pos | 1 |   |   | AG200015 |

… (74,723 more rows in the original file)

**Table: antigen\_status** (182,105 rows)

| donor\_no | antigen | status | reason | explanation | n\_negative | n\_positive |
|---|---|---|---|---|---|---|
| D104003 | C | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | c | Positive | 1 positive, none negative |   | 0 | 1 |
| D104003 | E | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | e | Positive | 1 positive, none negative |   | 0 | 1 |
| D104003 | Cw | Not typed |   |   | 0 | 0 |
| D104003 | V | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | VS | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | K | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | k | Positive | 1 positive, none negative |   | 0 | 1 |
| D104003 | Kpa | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | Kpb | Positive | 1 positive, none negative |   | 0 | 1 |
| D104003 | Jsa | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | Jsb | Positive | 1 positive, none negative |   | 0 | 1 |
| D104003 | Fya | Screen negative | Negative on one donation only |   | 1 | 0 |
| D104003 | Fyb | Positive | 1 positive, none negative |   | 0 | 1 |

… (182,090 more rows in the original file)

**Table: unit** (775 rows)

| din | container | donor\_no | product | abo | rh | collected | expires\_label | irradiated | expires\_use | volume\_ml | status | location | frozen | hold |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W812726272386 | 1 | D122691 | RBC AS-1 LR | O | POS | 2026-12-06 | 2027-01-17 |   | 2027-01-17 | 331 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726272567 | 1 | D104208 | RBC AS-1 LR | O | POS | 2026-12-06 | 2027-01-17 |   | 2027-01-17 | 299 | ALLOCATED | TPA-REF2 | 0 |   |
| W812726261529 | 1 | D112819 | RBC AS-1 LR | B | POS | 2026-11-14 | 2026-12-26 |   | 2026-12-26 | 318 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726270065 | 2 | D113850 | RBC AS-3 LR APH | A | POS | 2026-12-01 | 2027-01-12 |   | 2027-01-12 | 289 | AVAILABLE | BRN-DEPOT | 0 |   |
| W812726267230 | 1 | D125303 | RBC AS-3 LR APH | A | POS | 2026-11-26 | 2027-01-07 |   | 2027-01-07 | 302 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726259675 | 1 | D115512 | RBC AS-5 LR | O | POS | 2026-11-11 | 2026-12-23 |   | 2026-12-23 | 308 | AVAILABLE | TPA-REF2 | 0 |   |
| W812726254332 | 1 | D138242 | RBC AS-1 LR | O | POS | 2026-10-31 | 2026-12-12 |   | 2026-12-12 | 340 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726273548 | 1 | D125733 | RBC AS-5 LR | A | NEG | 2026-12-08 | 2027-01-19 |   | 2027-01-19 | 301 | QUARANTINE | TPA-REF2 | 0 |   |
| W812726272844 | 2 | D120296 | RBC AS-3 LR APH | O | POS | 2026-12-07 | 2027-01-18 |   | 2027-01-18 | 289 | QUARANTINE | TPA-REF2 | 0 |   |
| W812726258883 | 1 | D132892 | RBC AS-5 LR | B | NEG | 2026-11-09 | 2026-12-21 |   | 2026-12-21 | 300 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726265640 | 1 | D112725 | RBC AS-1 LR | B | NEG | 2026-11-22 | 2027-01-03 |   | 2027-01-03 | 320 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726254594 | 1 | D137809 | RBC AS-1 LR | B | POS | 2026-11-01 | 2026-12-13 |   | 2026-12-13 | 285 | AVAILABLE | BRN-DEPOT | 0 |   |
| W812726259204 | 1 | D124832 | RBC AS-1 LR | O | POS | 2026-11-10 | 2026-12-22 |   | 2026-12-22 | 302 | ALLOCATED | BRN-DEPOT | 0 |   |
| W812726270537 | 1 | D124077 | RBC AS-1 LR | O | POS | 2026-12-02 | 2027-01-13 |   | 2027-01-13 | 306 | AVAILABLE | TPA-REF1 | 0 |   |
| W812726253822 | 1 | D107772 | RBC AS-1 LR | B | POS | 2026-10-30 | 2026-12-11 |   | 2026-12-11 | 328 | AVAILABLE | TPA-REF1 | 0 |   |

… (760 more rows in the original file)

**Table: issue** (57 rows)

| id | kind | reference | detail |
|---|---|---|---|
| 1 | Plate failed | HT3-003 | positive control wrong at 3 of 23 markers; no-template control gave 22 calls; A01 is blank and B01 reads as the positive control, which is what a plate turned 180 degrees looks like. None of its 94 samples are used |
| 2 | After cut-off | AG214181 | E on W812726273308 is dated 2026-12-10, after the shelf date. It will count from the next build |
| 3 | Unresolved antigen | D114316 | K: pos IS 3+ 2025-01-05 on W812725102376; neg HemaType-24 HT2-006 C12 2025-03-08 on W812725102376 |
| 4 | Unresolved antigen | D117870 | K: pos IS POS 2024-02-10 on W812724119924; neg HemaType-24 HT2-009 D03 2025-09-30 on W812725226400 |
| 5 | Unresolved antigen | D121043 | K: neg IS NEG 2024-03-10 on W812724135187; neg IS 0 2025-02-23 on W812725127334; pos IS 3+ 2025-12-16 on W812725276703; neg HemaType-24 HT2-014 G05 2026-08-10 on W812726182117 |
| 6 | Unresolved antigen | D123881 | E: pos IS POS 2024-05-07 on W812724164233; neg HemaType-24 HT2-002 E02 2024-06-08 on W812724164233 |
| 7 | Unresolved antigen | D124638 | K: pos IS 2+ 2026-11-25 on W812726265981; neg HemaType-24 HT3-004 A08 2026-11-27 on W812726265981 |
| 8 | Unresolved antigen | D126399 | E: pos IS 3+ 2026-05-23 on W812726171689; neg HemaType-24 HT2-011 D06 2026-01-29 on W812725284010 |
| 9 | Unresolved antigen | D128546 | C: neg IS 0 2026-01-14 on W812726105691; pos IS 3+ 2026-11-28 on W812726267864; neg HemaType-24 HT3-005 B06 2026-12-06 on W812726267864 |
| 10 | Unresolved antigen | D128835 | E: neg IS 0 2026-10-31 on W812726253344; pos HemaType-24 HT2-008 G03 2025-08-06 on W812725195887 |
| 11 | Unresolved antigen | D130646 | E: pos IS 2+ 2024-09-22 on W812724234616; neg HemaType-24 HT2-001 C01 2024-03-20 on W812724111376 |
| 12 | Unresolved antigen | D132086 | C: neg IS 0 2025-11-01 on W812725253482; pos HemaType-24 HT2-010 A12 2025-11-22 on W812725253482 |
| 13 | Unresolved antigen | D135370 | E: neg IS NEG 2024-02-29 on W812724129278; pos IS 2+ 2026-11-11 on W812726260009; neg HemaType-24 HT2-014 A11 2026-08-10 on W812726182395 |
| 14 | Unresolved antigen | D135714 | E: neg IS 0 2024-10-21 on W812724249844; pos HemaType-24 HT2-001 F10 2024-03-20 on W812724122044 |
| 15 | Unresolved antigen | D136735 | C: pos IS POS 2024-04-07 on W812724148714; neg HemaType-24 HT2-002 B04 2024-06-08 on W812724148714 |

… (42 more rows in the original file)

## antigen\_finder/finder/\_\_init\_\_.py

[Open the file](output/antigen_finder/finder/__init__.py) · Python code, 1 KB

```

```

## antigen\_finder/finder/build\_db.py

[Open the file](output/antigen_finder/finder/build_db.py) · Python code, 16 KB

```
"""Build the SQLite database from the exports."""
import datetime as dt
import sqlite3
from collections import defaultdict

from . import config as cfg
from . import load
from .genotype import check_plate, predict
from .status import decide

SCHEMA = """
CREATE TABLE build_info (item TEXT PRIMARY KEY, value TEXT);
CREATE TABLE antigen (antigen TEXT PRIMARY KEY, system TEXT, label_negative TEXT, label_positive TEXT,
    markers TEXT, sort INTEGER);
CREATE TABLE donor (donor_no TEXT PRIMARY KEY, abo TEXT, rh TEXT, donor_status TEXT, deferred_until TEXT,
    deferral_code TEXT, last_donation TEXT, last_procedure TEXT, next_eligible TEXT);
CREATE TABLE donor_number (number_used TEXT PRIMARY KEY, donor_no TEXT REFERENCES donor);
CREATE TABLE donation (din TEXT PRIMARY KEY, number_used TEXT, donor_no TEXT REFERENCES donor,
    collected TEXT, procedure TEXT, site TEXT);
CREATE TABLE array_plate (plate TEXT PRIMARY KEY, run_date TEXT, suite INTEGER, source_file TEXT,
    samples INTEGER, passed INTEGER, reason TEXT);
CREATE TABLE array_call (plate TEXT REFERENCES array_plate, well TEXT, din TEXT, marker TEXT, gene TEXT, cdna_change TEXT,
    as_exported TEXT, cdna_call TEXT, PRIMARY KEY (plate, well, marker));
CREATE TABLE determination (id INTEGER PRIMARY KEY, donor_no TEXT REFERENCES donor, antigen TEXT REFERENCES antigen,
    din TEXT REFERENCES donation, kind TEXT, method TEXT, test_date TEXT, reported TEXT, result TEXT,
    counted INTEGER, why_not_counted TEXT, note TEXT, source_ref TEXT);
CREATE TABLE antigen_status (donor_no TEXT REFERENCES donor, antigen TEXT REFERENCES antigen, status TEXT,
    reason TEXT, explanation TEXT, n_negative INTEGER, n_positive INTEGER, PRIMARY KEY (donor_no, antigen));
CREATE TABLE unit (din TEXT REFERENCES donation, container TEXT, donor_no TEXT REFERENCES donor, product TEXT, abo TEXT, rh TEXT,
    collected TEXT, expires_label TEXT, irradiated TEXT, expires_use TEXT, volume_ml INTEGER,
    status TEXT, location TEXT, frozen INTEGER, hold TEXT, PRIMARY KEY (din, container));
CREATE TABLE issue (id INTEGER PRIMARY KEY, kind TEXT, reference TEXT, detail TEXT);
CREATE INDEX ix_status ON antigen_status (antigen, status);
CREATE INDEX ix_det ON determination (donor_no, antigen);
CREATE INDEX ix_unit_donor ON unit (donor_no);
-- One row per container and antigen: the everyday query.
CREATE VIEW unit_antigen AS
    SELECT u.din, u.container, u.abo, u.rh, u.product, u.status AS unit_status, u.location, u.expires_use,
           u.irradiated, u.frozen, u.hold, s.antigen, s.status AS antigen_status, s.reason, s.explanation
    FROM unit u JOIN antigen_status s ON s.donor_no = u.donor_no;
-- The results behind a status (SOP 3.2): method, date and sample DIN.
CREATE VIEW unit_evidence AS
    SELECT u.din AS unit_din, u.container, d.antigen, d.kind, d.method, d.test_date, d.din AS sample_din,
           d.reported, d.result, d.counted, d.why_not_counted, d.note, d.source_ref
    FROM unit u JOIN determination d ON d.donor_no = u.donor_no;
"""


def plus_days(iso, days):
    return (dt.date.fromisoformat(iso) + dt.timedelta(days=days)).isoformat()


def build(folder, db_path, as_of=None):
    """Read the folder, write the database. Returns (as_of date, summary dict)."""
    found, arrays, inv_path, stamp, ignored = load.find_files(folder)
    as_of = as_of or stamp
    if not as_of:
        raise load.StopBuild("the inventory file has no date in its name: run again with --as-of YYYY-MM-DD")
    manifest = load.check_manifest(folder)
    issues = []

    def issue(kind, ref, detail):
        issues.append((kind, ref, detail))

    if not manifest:
        issue("Check", "manifest", "No panel manifest in the folder, so the marker table was not checked against it")
    for name in ignored:
        issue("Check", name, "File not recognized and not used")

    # ------------------------------------------------------------ donors
    merges = load._read(found["merges"][0])
    current, undone = load.resolve_merges(merges)
    masters = {r["donor_id"]: r for r in load._read(found["donors"][0]).to_dict("records")}
    donations = {}
    for r in load._read(found["donations"][0]).to_dict("records"):
        din = load.clean_din(r["din"])
        if not din:
            issue("Bad DIN", r["din"], "Donation row skipped: the DIN cannot be read")
            continue
        if din in donations:
            raise load.StopBuild(f"donation {din} appears twice in {found['donations'][0].name}")
        donations[din] = dict(number=r["donor_id"], donor=current(r["donor_id"]),
                              date=load.to_date(r["collect_date"]), procedure=r["procedure"], site=r["site"])
    inventory = load._read(inv_path).to_dict("records")
    strays = []
    for r in inventory:
        r["din13"] = load.clean_din(r["din"])
        if not r["din13"]:
            raise load.StopBuild(f"inventory DIN '{r['din']}' cannot be read")
        if r["din13"] not in donations:
            strays.append(r["din13"])
            donations[r["din13"]] = dict(number=f"NO RECORD {r['din13']}", donor=f"NO RECORD {r['din13']}",
                                         date=load.to_date(r["collected"]), procedure="", site="")
            issue("Unmatched unit", r["din13"], "On the shelf but not in the donations export. Shown as not typed and held")
    if len(strays) > 0.05 * len(inventory):
        raise load.StopBuild(f"{len(strays)} of {len(inventory)} units are not in the donations export. "
                             "Is it older than the inventory?")
    for start, end in undone:
        for din, d in donations.items():
            if d["number"] == start["surviving_id"] and start["entry_date"] <= d["date"] <= end["entry_date"]:
                issue("Donor number", din, f"Collected while {start['entry_no']} was open and later undone by "
                      f"{end['entry_no']}: Donor Services should confirm whose donation this is")
    by_donor = defaultdict(list)
    for din, d in donations.items():
        by_donor[d["donor"]].append(din)
    donors = sorted(set(by_donor) | {current(x) for x in masters})
    for donor in donors:
        if donor not in masters and not donor.startswith("NO RECORD"):
            issue("Donor number", donor, "Has donations but is not in the donor master")

    # ------------------------------------------------------------ array
    wells = load.read_arrays(arrays)
    plates = defaultdict(dict)
    for w in wells:
        plates[w["plate"]][w["well"]] = (w["sample"], w["calls"])
    verdict = {p: check_plate(ws) for p, ws in plates.items()}
    for p, (ok, why) in verdict.items():
        if not ok:
            n = sum(1 for w in wells if w["plate"] == p and w["din"])
            issue("Plate failed", p, f"{why}. None of its {n} samples are used")

    # ------------------------------------------------------------ determinations
    dets = []       # every result on file, counted or not

    def add(din, antigen, kind, method, date, reported, result, counted, why, note, ref):
        dets.append(dict(donor=donations[din]["donor"], antigen=antigen, din=din, kind=kind, method=method,
                         date=date, reported=reported, result=result, counted=counted, why=why, note=note, ref=ref))

    for r in load._read(found["serology"][0]).to_dict("records"):
        din, date = load.clean_din(r["din"]), load.to_date(r["test_date"])
        antigen = cfg.SEROLOGY_NAMES.get(r["antigen"], r["antigen"])
        if din not in donations:
            issue("Unmatched result", r["result_id"], f"Sample {r['din']} is not in the donations export")
            continue
        if antigen not in cfg.ANTIGENS:
            issue("Unknown antigen", r["result_id"], f"'{r['antigen']}' is not in finder/config.py")
            continue
        code = r["result"].upper()
        result = "pos" if code in cfg.RESULT_POS else "neg" if code in cfg.RESULT_NEG else None
        why = ""
        if result is None:
            why = {"NT": "not tested", "INV": "invalid test"}.get(code, f"result '{r['result']}' not recognized")
            if code not in cfg.RESULT_NONE:
                issue("Unknown result", r["result_id"], f"'{r['result']}' for {antigen} on {din} is not used")
        elif date > as_of:
            why = f"dated after {as_of}"
            issue("After cut-off", r["result_id"], f"{antigen} on {din} is dated {date}, after the shelf date. "
                  "It will count from the next build")
        add(din, antigen, "serology", r["method"], date, r["result"], result, not why, why, "", r["result_id"])
    for w in wells:
        if not w["din"]:
            if w["sample"] not in (cfg.POS_NAME, cfg.NTC_NAME):
                issue("Bad DIN", f"{w['plate']} {w['well']}", f"Array sample '{w['sample']}' cannot be read as a DIN")
            continue
        if w["din"] not in donations:
            issue("Unmatched result", f"{w['plate']} {w['well']}", f"Sample {w['din']} is not in the donations export")
            continue
        ok = verdict[w["plate"]][0]
        for antigen, (result, note) in predict(w["calls"]).items():
            markers = cfg.ANTIGENS[antigen][3]
            if not markers:
                continue
            reported = ", ".join(f"{cfg.MARKERS[m][0]} {cfg.MARKERS[m][1]} = {w['calls'][m] or 'no call'}"
                                 for m in markers)
            why = ("plate failed its controls" if not ok else
                   f"dated after {as_of}" if w["date"] > as_of else
                   "" if result else "no prediction possible")
            add(w["din"], antigen, "genotype", "HemaType-24", w["date"], reported, result, not why, why,
                note if ok else "", f"{w['plate']} {w['well']}")

    # ------------------------------------------------------------ status
    grouped = defaultdict(list)
    for d in dets:
        # An array result that gives no prediction still carries its note.
        if d["counted"] or (d["note"] and d["why"] == "no prediction possible"):
            grouped[d["donor"], d["antigen"]].append(d)
    status_rows, status = [], {}
    for donor in donors:
        for antigen in cfg.ANTIGENS:
            group = grouped.get((donor, antigen), [])
            s, reason, expl = decide(group)
            status[donor, antigen] = s
            status_rows.append((donor, antigen, s, reason if group else None, expl or None, sum(d["result"] == "neg" for d in group),
                                sum(d["result"] in ("pos", "weak") for d in group)))
            if s == cfg.UNRESOLVED:
                issue("Unresolved antigen", donor, f"{antigen}: " + "; ".join(
                    f"{d['result']} {d['method']} {d['reported'] if d['kind'] == 'serology' else d['ref']} "
                    f"{d['date']} on {d['din']}" for d in group if d["result"]))

    # ------------------------------------------------------------ units
    units, seen = [], set()
    for r in inventory:
        din = r["din13"]
        if (din, r["container"]) in seen:
            raise load.StopBuild(f"unit {r['din']} container {r['container']} is listed twice")
        seen.add((din, r["container"]))
        donor = donations[din]["donor"]
        m = masters.get(donor, {})
        label, irr = load.to_date(r["expires"]), load.to_date(r["irradiated"])
        use = min(label, plus_days(irr, cfg.IRRADIATED_DAYS)) if irr else label
        tag = f"{din} container {r['container']}"
        hold = ""
        if din in strays:
            hold = "Not in the donations export"
        elif m and (m["abo"], m["rh"]) != (r["abo"], r["rh"]):
            hold = "Blood group differs from the donor record"
            issue("Unit hold", tag, f"Labeled {r['abo']} {r['rh']}, donor record says {m['abo']} {m['rh']}")
        elif m.get("deferral_code") in cfg.HOLD_CODES:
            hold = "Donor record needs QA review"
            issue("Unit hold", tag, f"{r['status']} at {r['location']}, but the donor is deferred "
                  f"({m['status']}, {m['deferral_code']}). QA to decide before it moves")
        live = r["status"] in ("AVAILABLE", "ALLOCATED")
        if live and use <= as_of:
            issue("Expired unit", tag, f"{r['status']} at {r['location']} but "
                  + (f"expired {use}" if use < as_of else f"expires {use}, the shelf date"))
        if live and as_of < use < label:
            issue("Irradiated date", tag, f"{r['status']} at {r['location']}. Irradiated {irr}: usable to {use}, "
                  f"label says {label}")
        units.append((din, r["container"], donor, r["product"], r["abo"], r["rh"], load.to_date(r["collected"]), label,
                      irr, use, int(r["volume_ml"] or 0), r["status"], r["location"],
                      int("FROZEN" in r["product"].upper() or r["location"] == cfg.FROZEN_LOCATION), hold))

    # ------------------------------------------------------------ write
    donor_rows = []
    for donor in donors:
        m, dins = masters.get(donor, {}), by_donor.get(donor, [])
        last = max(dins, key=lambda x: donations[x]["date"], default=None)
        nxt = max((plus_days(donations[x]["date"], cfg.DONATION_INTERVAL.get(donations[x]["procedure"], 112))
                   for x in dins), default=None)
        donor_rows.append((donor, m.get("abo"), m.get("rh"), m.get("status"), m.get("deferred_until") or None,
                           m.get("deferral_code") or None, donations[last]["date"] if last else None,
                           donations[last]["procedure"] if last else None, nxt))
    db = sqlite3.connect(db_path)
    db.executescript(SCHEMA)
    info = {
        "shelf as of close of business": as_of, "built": dt.datetime.now().isoformat(" ", "minutes"),
        "inventory file": inv_path.name, "array files": ", ".join(a[0].name for a in arrays),
        "rules": "SOP-IRL-022 rev 7", "panel": "HemaType-24, manifest rev F",
        "internal": "Holds donor numbers. Not for hospitals (SOP-IRL-022 6.1)",
    }

    def put(table, rows):
        rows = list(rows)
        if rows:
            db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    put("build_info", info.items())
    put("antigen", [(a, v[2], v[0], v[1], ", ".join(v[3]), i) for i, (a, v) in enumerate(cfg.ANTIGENS.items())])
    put("donor", donor_rows)
    numbers = {d["number"] for d in donations.values()} | set(masters) | set(merges.retired_id)
    put("donor_number", sorted((n, current(n)) for n in numbers))
    put("donation", [(k, d["number"], d["donor"], d["date"], d["procedure"], d["site"]) for k, d in donations.items()])
    put("array_plate", [(p, next(w["date"] for w in wells if w["plate"] == p),
                         next(w["suite"] for w in wells if w["plate"] == p),
                         next(w["file"] for w in wells if w["plate"] == p),
                         sum(1 for w in wells if w["plate"] == p and w["din"]), int(ok), why)
                        for p, (ok, why) in verdict.items()])
    put("array_call", [(w["plate"], w["well"], w["din"] or w["sample"], m, *cfg.MARKERS[m], w["raw"][m], w["calls"][m])
                       for w in wells for m in cfg.MARKERS])
    put("determination", [(None, d["donor"], d["antigen"], d["din"], d["kind"], d["method"], d["date"], d["reported"],
                           d["result"], int(d["counted"]), d["why"] or None, d["note"] or None, d["ref"]) for d in dets])
    put("antigen_status", status_rows)
    put("unit", units)
    put("issue", [(None, *i) for i in issues])
    db.commit()
    bad = db.execute("PRAGMA foreign_key_check").fetchall()
    if [b for b in bad if b[0] not in ("donation", "unit", "determination")]:
        raise load.StopBuild(f"database links are broken: {bad[:3]}")
    db.close()
    return as_of, dict(donors=len(donors), donations=len(donations), units=len(units), determinations=len(dets),
                       plates=len(plates), issues=issues)
```

## antigen\_finder/finder/config.py

[Open the file](output/antigen_finder/finder/config.py) · Python code, 5 KB

```
"""Everything a scientist may want to check or change is in this file.

Nothing here depends on the data. If the panel, the analysis software or the
SOP changes, this is the place to edit, and tests/ is the place to prove it.
"""

# --------------------------------------------------------------- array panel
# marker: (gene, cDNA change as printed in manifest rev F)
MARKERS = {
    "HT24-01": ("RHCE", "c.307C>T"),
    "HT24-02": ("RHCE", "c.676G>C"),
    "HT24-03": ("RHCE", "c.733C>G"),
    "HT24-04": ("RHCE", "c.1006G>T"),
    "HT24-05": ("KEL", "c.578C>T"),
    "HT24-06": ("KEL", "c.841C>T"),
    "HT24-07": ("KEL", "c.1790T>C"),
    "HT24-08": ("ACKR1", "c.-67T>C"),
    "HT24-09": ("ACKR1", "c.125G>A"),
    "HT24-10": ("ACKR1", "c.265C>T"),
    "HT24-11": ("SLC14A1", "c.838G>A"),
    "HT24-12": ("GYPA", "c.59C>T"),
    "HT24-13": ("GYPB", "c.143T>C"),
    "HT24-14": ("GYPB", "c.230C>T"),
    "HT24-15": ("GYPB", "c.270+5G>T"),
    "HT24-16": ("BCAM", "c.230G>A"),
    "HT24-17": ("SLC4A1", "c.2561C>T"),
    "HT24-18": ("AQP1", "c.134C>T"),
    "HT24-19": ("ART4", "c.793A>G"),
    "HT24-20": ("ART4", "c.323G>T"),
    "HT24-21": ("ART4", "c.350C>T"),
    "HT24-22": ("ACHE", "c.1057C>A"),
    "HT24-23": ("HBB", "c.20A>T"),
}

# Strand of each gene on GRCh38. Suite 3.x exports the plus strand, so calls
# for "-" genes must be complemented to get back to the cDNA in the manifest.
# HT24-02, -03 and -23 are C/G or A/T changes: they look valid on either
# strand, so a missed complement would swap the antigens without any error.
GENE_STRAND = {
    "RHCE": "-", "KEL": "-", "GYPA": "-", "GYPB": "-", "SLC4A1": "-",
    "ART4": "-", "ACHE": "-", "HBB": "-",
    "ACKR1": "+", "SLC14A1": "+", "BCAM": "+", "AQP1": "+",
}

# The wells the controls must be in (manifest, Notes sheet), and the genotype
# the positive control gives in cDNA terms.
POS_WELL, POS_NAME = "G12", "CTRL-HT-POS"
NTC_WELL, NTC_NAME = "H12", "NTC"
POS_EXPECTED = dict(zip(MARKERS, (
    "C/T G/G C/C G/G C/T C/C T/T T/T A/G C/C A/G C/T "
    "C/T C/C G/G G/G C/C C/C A/G G/G C/C C/C A/A").split()))

# ------------------------------------------------------------------ antigens
# key: (label when negative, label when positive, system, markers behind it)
ANTIGENS = {
    "C":   ("C−", "C+", "Rh", ["HT24-01", "HT24-03", "HT24-04"]),
    "c":   ("c−", "c+", "Rh", ["HT24-01"]),
    "E":   ("E−", "E+", "Rh", ["HT24-02"]),
    "e":   ("e−", "e+", "Rh", ["HT24-02"]),
    "Cw":  ("Cw−", "Cw+", "Rh", []),
    "V":   ("V−", "V+", "Rh", ["HT24-03", "HT24-04"]),
    "VS":  ("VS−", "VS+", "Rh", ["HT24-03"]),
    "K":   ("K−", "K+", "Kell", ["HT24-05"]),
    "k":   ("k−", "k+", "Kell", ["HT24-05"]),
    "Kpa": ("Kp(a−)", "Kp(a+)", "Kell", ["HT24-06"]),
    "Kpb": ("Kp(b−)", "Kp(b+)", "Kell", ["HT24-06"]),
    "Jsa": ("Js(a−)", "Js(a+)", "Kell", ["HT24-07"]),
    "Jsb": ("Js(b−)", "Js(b+)", "Kell", ["HT24-07"]),
    "Fya": ("Fy(a−)", "Fy(a+)", "Duffy", ["HT24-09", "HT24-08"]),
    "Fyb": ("Fy(b−)", "Fy(b+)", "Duffy", ["HT24-09", "HT24-08", "HT24-10"]),
    "Jka": ("Jk(a−)", "Jk(a+)", "Kidd", ["HT24-11"]),
    "Jkb": ("Jk(b−)", "Jk(b+)", "Kidd", ["HT24-11"]),
    "M":   ("M−", "M+", "MNS", ["HT24-12"]),
    "N":   ("N−", "N+", "MNS", ["HT24-12"]),
    "S":   ("S−", "S+", "MNS", ["HT24-13", "HT24-14", "HT24-15"]),
    "s":   ("s−", "s+", "MNS", ["HT24-13"]),
    "U":   ("U−", "U+", "MNS", ["HT24-13", "HT24-14", "HT24-15"]),
    "Lua": ("Lu(a−)", "Lu(a+)", "Lutheran", ["HT24-16"]),
    "Lub": ("Lu(b−)", "Lu(b+)", "Lutheran", ["HT24-16"]),
    "Dia": ("Di(a−)", "Di(a+)", "Diego", ["HT24-17"]),
    "Dib": ("Di(b−)", "Di(b+)", "Diego", ["HT24-17"]),
    "Coa": ("Co(a−)", "Co(a+)", "Colton", ["HT24-18"]),
    "Cob": ("Co(b−)", "Co(b+)", "Colton", ["HT24-18"]),
    "Doa": ("Do(a−)", "Do(a+)", "Dombrock", ["HT24-19"]),
    "Dob": ("Do(b−)", "Do(b+)", "Dombrock", ["HT24-19"]),
    "Hy":  ("Hy−", "Hy+", "Dombrock", ["HT24-20"]),
    "Joa": ("Jo(a−)", "Jo(a+)", "Dombrock", ["HT24-21", "HT24-20"]),
    "Yta": ("Yt(a−)", "Yt(a+)", "Cartwright", ["HT24-22"]),
    "Ytb": ("Yt(b−)", "Yt(b+)", "Cartwright", ["HT24-22"]),
    "HbS": ("HbS negative", "HbS positive", "Hemoglobin", ["HT24-23"]),
}

# name used in the serology file -> key above, where they differ
SEROLOGY_NAMES = {"HGBS": "HbS"}

RESULT_POS = {"POS", "1+", "2+", "3+", "4+", "W+", "WK", "W", "MF"}
RESULT_NEG = {"NEG", "0"}
RESULT_NONE = {"NT", "INV"}          # SOP 2: not determinations

# -------------------------------------------------------------- status words
CONFIRMED, SCREEN, POSITIVE, UNRESOLVED, NOT_TYPED = (
    "Confirmed negative", "Screen negative", "Positive", "Unresolved", "Not typed")
STATUS_CODE = {CONFIRMED: "C", SCREEN: "S", POSITIVE: "P", UNRESOLVED: "U", NOT_TYPED: "N"}

# ------------------------------------------------------------------ shelf
# An irradiated unit is good for 28 days from irradiation or until its own
# expiry, whichever is sooner. The inventory export does not apply this.
IRRADIATED_DAYS = 28
FROZEN_LOCATION = "FRZ-2"
# Donor deferral codes that put a hold on that donor's units still on the shelf.
HOLD_CODES = {"TTI"}
# Days from one red cell donation to the next.
DONATION_INTERVAL = {"WB": 56, "2RBC": 112}
```

## antigen\_finder/finder/genotype.py

[Open the file](output/antigen_finder/finder/genotype.py) · Python code, 8 KB

```
"""From nucleotides to a predicted phenotype."""
from . import config as cfg

COMP = {"A": "T", "T": "A", "C": "G", "G": "C"}


class CallError(ValueError):
    pass


def to_cdna(marker, raw, suite):
    """Return the call as 'X/Y' on the coding strand, or None for a no-call."""
    raw = raw.strip()
    gene, change = cfg.MARKERS[marker]
    allowed = set(change[-3] + change[-1])
    if suite == 2:
        if raw == "NC":
            return None
        alleles = raw.split("/")
    elif suite == 3:
        if raw == "--":
            return None
        alleles = list(raw)
        if cfg.GENE_STRAND[gene] == "-":
            alleles = [COMP.get(a, "?") for a in alleles]
    else:
        raise CallError(f"no reading rule for Analysis Suite {suite}")
    if len(alleles) != 2 or not set(alleles) <= allowed:
        raise CallError(f"{marker} {gene} {change}: call '{raw}' does not fit the marker")
    return "/".join(sorted(alleles))


def predict(calls):
    """calls: {marker: 'X/Y' or None}. Returns {antigen: (result, note)}.

    result is 'neg', 'pos', 'weak' (positive, weak expression) or None when the
    array cannot say. note is the molecular reason where the plain reading of
    the antigen marker would mislead.
    """
    g = {m[-2:]: calls.get(m) for m in cfg.MARKERS}

    def dose(m, allele):
        return None if g[m] is None else g[m].split("/").count(allele)

    def simple(m, allele):
        d = dose(m, allele)
        return (None, "") if d is None else (("pos" if d else "neg"), "")

    out = {
        "c": simple("01", "C"), "E": simple("02", "C"), "e": simple("02", "G"),
        "K": simple("05", "T"), "k": simple("05", "C"),
        "Kpa": simple("06", "T"), "Kpb": simple("06", "C"),
        "Jsa": simple("07", "C"), "Jsb": simple("07", "T"),
        "Jka": simple("11", "G"), "Jkb": simple("11", "A"),
        "M": simple("12", "C"), "N": simple("12", "T"), "s": simple("13", "C"),
        "Lua": simple("16", "A"), "Lub": simple("16", "G"),
        "Dia": simple("17", "T"), "Dib": simple("17", "C"),
        "Coa": simple("18", "C"), "Cob": simple("18", "T"),
        "Doa": simple("19", "A"), "Dob": simple("19", "G"),
        "Yta": simple("22", "C"), "Ytb": simple("22", "A"),
        "VS": simple("03", "G"), "HbS": simple("23", "T"), "Cw": (None, ""),
    }

    # --- Rh C. c.307T makes C. But the r'S haplotype (c.733G with c.1006T)
    # usually carries C from a hybrid RHD gene this panel cannot see.
    t307, g733, t1006 = dose("01", "T"), dose("03", "G"), dose("04", "T")
    if t307 is None:
        out["C"] = (None, "")
    elif t307:
        out["C"] = ("pos", "")
    elif t1006:
        out["C"] = (None, "RHCE c.1006T is present. It usually travels with a hybrid RHD gene that "
                          "makes C antigen this array cannot see, so the array is not used for C here")
    elif t1006 is None and g733 != 0:
        out["C"] = (None, "RHCE c.1006 gave no call, so the r'S haplotype cannot be excluded and "
                          "the array is not used for C here")
    else:
        out["C"] = ("neg", "")
    # --- V needs c.733G without c.1006T on the same haplotype
    if g733 == 0:
        out["V"] = ("neg", "")
    elif g733 is None or t1006 is None:
        out["V"] = (None, "")
    elif g733 > t1006:
        out["V"] = ("pos", "")
    else:
        out["V"] = ("neg", "c.733G is paired with c.1006T, which gives V− VS+")

    # --- Duffy. c.-67C (GATA) switches the gene off on red cells. In people it
    # sits on the Fyb form of the gene.
    gata, fa, fb, fx = dose("08", "C"), dose("09", "G"), dose("09", "A"), dose("10", "T")
    if gata == 2:
        note = "ACKR1 c.-67C/C (GATA change) switches Duffy off on red cells: Fy(a−b−)"
        out["Fya"] = ("neg", note)
        out["Fyb"] = ("neg", note)
    else:
        if fa is None:
            out["Fya"] = out["Fyb"] = (None, "")
        else:
            out["Fya"] = (("neg", "") if fa == 0 else
                          (None, "ACKR1 c.-67 gave no call") if gata is None else ("pos", ""))
            if fb == 0:
                out["Fyb"] = ("neg", "")
            elif gata is None:
                out["Fyb"] = (None, "ACKR1 c.-67 gave no call, so a silenced Fyb gene cannot be excluded")
            elif gata >= fb:
                out["Fyb"] = ("neg", "c.125A is present, but the one Fyb gene carries the c.-67C "
                                     "(GATA) change and is silent on red cells")
            elif fx:
                out["Fyb"] = ("weak", "ACKR1 c.265T (Fyx) gives a weak Fyb that routine anti-Fyb can miss")
            else:
                out["Fyb"] = ("pos", "")

    # --- S, s and U. c.230T and c.270+5T each silence an S-type GYPB gene.
    s_dose, v230, v270 = dose("13", "T"), dose("14", "T"), dose("15", "T")
    silent_note = "GYPB {} silences S: the S gene is there but S is not on the red cell"
    if s_dose is None:
        out["S"] = out["U"] = (None, "")
        if g["14"] is None and g["15"] is None:
            others = [m for m in g if m not in ("13", "14", "15")]
            if sum(g[m] is None for m in others) <= 2:
                out["U"] = (None, "All three GYPB markers failed while the rest of the sample worked. That is "
                                  "the pattern of a missing GYPB gene (S−s−U−), but a no-call is "
                                  "not a determination: type for U")
    elif s_dose == 0:
        out["S"], out["U"] = ("neg", ""), ("pos", "")
    elif v230 is None or v270 is None:
        known = (v230 or 0) + (v270 or 0)
        reason = "a GYPB silencing marker gave no call"
        if known >= s_dose:
            out["S"] = ("neg", silent_note.format("c.230T" if v230 else "c.270+5T"))
        else:
            out["S"] = (None, reason)
        out["U"] = ("pos", "") if s_dose == 1 else (None, reason)
    else:
        silent = v230 + v270
        if silent >= s_dose:
            out["S"] = ("neg", silent_note.format("c.230T" if v230 else "c.270+5T"))
            out["U"] = (("pos", "") if s_dose == 1 else
                        ("weak", "Both GYPB genes are silenced S forms: S−s− but U variant (weak U), "
                                 "not U−"))
        else:
            out["S"], out["U"] = ("pos", ""), ("pos", "")

    # --- Dombrock
    hy, jo = dose("20", "T"), dose("21", "T")
    out["Hy"] = (None, "") if hy is None else (("neg" if hy == 2 else "pos"), "")
    if (hy or 0) + (jo or 0) >= 2:
        out["Joa"] = ("neg", "")
    elif hy is None or jo is None:
        out["Joa"] = (None, "")
    else:
        out["Joa"] = ("pos", "")
    return {a: out[a] for a in cfg.ANTIGENS}


def check_plate(wells):
    """wells: {well: (sample name, {marker: call})}. Returns (passed, reason)."""
    problems = []
    pos, ntc = wells.get(cfg.POS_WELL), wells.get(cfg.NTC_WELL)
    if not pos or pos[0] != cfg.POS_NAME:
        problems.append(f"positive control missing from {cfg.POS_WELL}")
    else:
        bad = [m for m in cfg.MARKERS if pos[1][m] != cfg.POS_EXPECTED[m]]
        if bad:
            problems.append(f"positive control wrong at {len(bad)} of {len(cfg.MARKERS)} markers")
    if not ntc or ntc[0] != cfg.NTC_NAME:
        problems.append(f"no-template control missing from {cfg.NTC_WELL}")
    else:
        called = [m for m in cfg.MARKERS if ntc[1][m] is not None]
        if called:
            problems.append(f"no-template control gave {len(called)} calls")
    if not problems:
        return True, "controls passed"
    a01, b01 = wells.get("A01"), wells.get("B01")
    if a01 and b01 and not any(a01[1].values()) and b01[1] == cfg.POS_EXPECTED:
        problems.append("A01 is blank and B01 reads as the positive control, "
                        "which is what a plate turned 180 degrees looks like")
    return False, "; ".join(problems)
```

## antigen\_finder/finder/load.py

[Open the file](output/antigen_finder/finder/load.py) · Python code, 7 KB

```
"""Read the exports. Files are recognized by their column headings, not by name."""
import csv
import datetime as dt
import re
from pathlib import Path

import openpyxl
import pandas as pd

from . import config as cfg
from .genotype import CallError, to_cdna


class StopBuild(Exception):
    """Something is wrong enough that yesterday's page is safer than today's."""


COLUMNS = {
    "donations": ["din", "donor_id", "collect_date", "procedure", "site"],
    "donors": ["donor_id", "abo", "rh", "status", "deferred_until", "deferral_code"],
    "merges": ["entry_no", "entry_date", "action", "retired_id", "surviving_id"],
    "inventory": ["din", "container", "product", "abo", "rh", "collected", "expires",
                  "irradiated", "volume_ml", "status", "location"],
    "serology": ["result_id", "din", "test_date", "antigen", "method", "result"],
}
ARRAY_2X = ["Plate", "RunDate", "Well", "SampleID"]
ARRAY_3X = ["plate_id", "run_date", "well", "sample_barcode"]


def clean_din(text):
    """Any way a DIN is written -> 13 characters, or None.

    Handles the text form, the spaced form with flag digits, and the raw
    ISBT 128 scan (=W8127 26 123456 00).
    """
    t = re.sub(r"[\s-]", "", str(text)).upper().lstrip("=")
    m = re.fullmatch(r"([A-Z]\d{12})(\d{2})?([0-9A-Z*])?", t)
    return m.group(1) if m else None


def to_date(text):
    text = str(text).strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            pass
    raise StopBuild(f"date '{text}' is neither YYYY-MM-DD nor MM/DD/YYYY")


def _read(path, skip=0):
    df = pd.read_csv(path, dtype=str, keep_default_na=False, skiprows=skip, encoding="utf-8-sig")
    df.columns = [c.strip() for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()
    return df


def find_files(folder):
    """Sort the folder's CSV files into what they are."""
    found = {k: [] for k in COLUMNS}
    arrays, ignored = [], []
    for path in sorted(Path(folder).glob("*.csv")):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            lines = [fh.readline() for _ in range(30)]
        comments = []
        while lines and lines[0].startswith("#"):
            comments.append(lines.pop(0).strip())
        head = [c.strip() for c in next(csv.reader([lines[0]]), [])] if lines else []
        if head[:4] == ARRAY_2X and not comments:
            arrays.append((path, 2, 0))
        elif head[:4] == ARRAY_3X:
            version = re.search(r"Analysis Suite (\d+)\.(\d+)", " ".join(comments))
            if not version or version.groups() != ("3", "0"):
                raise StopBuild(f"{path.name}: the header does not say Analysis Suite 3.0. The suite version "
                                "decides which DNA strand is reported, so check the release notes first")
            arrays.append((path, 3, len(comments)))
        elif any(c.startswith("HT24-") for c in head):
            raise StopBuild(f"{path.name}: looks like an array export, but in a layout this application "
                            "has no rule for")
        else:
            kind = next((k for k, cols in COLUMNS.items() if set(cols) <= set(head)), None)
            if kind:
                found[kind].append(path)
            else:
                ignored.append(path.name)
    for kind in COLUMNS:
        if not found[kind]:
            raise StopBuild(f"no {kind} export found in {folder}")
        if kind != "inventory" and len(found[kind]) > 1:
            raise StopBuild(f"more than one {kind} export: " + ", ".join(p.name for p in found[kind]))
    if not arrays:
        raise StopBuild(f"no array export found in {folder}")

    def stamp(p):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", p.name)
        return m.group(1) if m else ""
    newest = max(found["inventory"], key=stamp)
    if len(found["inventory"]) > 1 and not all(stamp(p) for p in found["inventory"]):
        raise StopBuild("several inventory files and not all have a date in the name")
    return found, arrays, newest, stamp(newest), ignored


def check_manifest(folder):
    """The marker table in config.py must still match the manufacturer's manifest."""
    for path in sorted(Path(folder).glob("*anifest*.xlsx")):
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        seen = {}
        for row in book.worksheets[0].iter_rows(values_only=True):
            if row and str(row[0]).startswith("HT24-"):
                seen[row[0]] = (row[1], row[3])
        if seen and seen != cfg.MARKERS:
            diff = sorted(m for m in set(seen) | set(cfg.MARKERS) if seen.get(m) != cfg.MARKERS.get(m))
            raise StopBuild(f"{path.name} does not match finder/config.py at {', '.join(diff)}")
        return path.name
    return None


def read_arrays(arrays):
    """-> list of wells: plate, date, well, sample, din, suite, raw{}, calls{}"""
    wells, seen = [], set()
    for path, suite, skip in arrays:
        df = _read(path, skip)
        plate, date, well, sample = ARRAY_2X if suite == 2 else ARRAY_3X
        missing = [m for m in cfg.MARKERS if m not in df.columns]
        if missing:
            raise StopBuild(f"{path.name}: no column for {', '.join(missing)}")
        for row in df.to_dict("records"):
            key = (row[plate], row[well])
            if key in seen:
                raise StopBuild(f"{path.name}: plate {key[0]} well {key[1]} appears twice")
            seen.add(key)
            raw = {m: row[m] for m in cfg.MARKERS}
            try:
                calls = {m: to_cdna(m, raw[m], suite) for m in cfg.MARKERS}
            except CallError as err:
                raise StopBuild(f"{path.name} plate {key[0]} well {key[1]}: {err}")
            wells.append(dict(plate=row[plate], date=to_date(row[date]), well=row[well],
                              sample=row[sample], din=clean_din(row[sample]), suite=suite,
                              file=path.name, raw=raw, calls=calls))
    return wells


def resolve_merges(df):
    """Replay the merge log in date order. Returns (lookup function, undone list)."""
    parent, opened, undone = {}, {}, []
    df = df.sort_values(["entry_date", "entry_no"], kind="stable")
    for r in df.to_dict("records"):
        old, new = r["retired_id"], r["surviving_id"]
        if r["action"] == "MERGE":
            if old in parent:
                raise StopBuild(f"{r['entry_no']}: {old} is already merged")
            parent[old] = new
            opened[old] = r
        elif r["action"] == "UNMERGE":
            if parent.get(old) != new:
                raise StopBuild(f"{r['entry_no']}: undoes a merge that is not in the log")
            del parent[old]
            undone.append((opened.pop(old), r))
        else:
            raise StopBuild(f"{r['entry_no']}: unknown action '{r['action']}'")

    def current(donor):
        path = {donor}
        while donor in parent:
            donor = parent[donor]
            if donor in path:
                raise StopBuild(f"the merge log sends {donor} round in a circle")
            path.add(donor)
        return donor
    return current, undone
```

## antigen\_finder/finder/page.py

[Open the file](output/antigen_finder/finder/page.py) · Python code, 5 KB

```
"""Write the search page: one HTML file, data inside, nothing fetched.

Two versions come from the same template:
  desk      every unit in the inventory, plus the type history of any past DIN
  hospital  only units that can be offered today
Neither may hold anything but the DIN to identify a donor (SOP 6.1), so donors
become positions in a list ordered by DIN, and the finished file is searched
for donor numbers and phone numbers before it is released.
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from . import config as cfg
from .load import StopBuild

TEMPLATE = Path(__file__).with_name("template.html")


def make_data(db_path, hospital):
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    info = dict(tuple(r) for r in db.execute("SELECT item, value FROM build_info"))
    as_of = info["shelf as of close of business"]
    keys = list(cfg.ANTIGENS)
    ag_ix = {a: i for i, a in enumerate(keys)}
    mk = list(cfg.MARKERS)
    mk_ix = {m: i for i, m in enumerate(mk)}

    units = [dict(r) for r in db.execute("SELECT * FROM unit ORDER BY din, container")]
    if hospital:
        units = [u for u in units if u["status"] == "AVAILABLE" and not u["hold"] and u["expires_use"] > as_of]
    donations = [dict(r) for r in db.execute("SELECT din, donor_no FROM donation ORDER BY din")]
    wanted = {u["donor_no"] for u in units} if hospital else {d["donor_no"] for d in donations}
    order = {}
    for d in donations:
        if d["donor_no"] in wanted:
            order.setdefault(d["donor_no"], len(order))

    texts, text_ix = [""], {"": 0}

    def t(text):
        text = text or ""
        if text not in text_ix:
            text_ix[text] = len(texts)
            texts.append(text)
        return text_ix[text]

    people = [{"s": ["N"] * len(keys), "w": {}, "r": [], "g": []} for _ in order]
    for r in db.execute("SELECT * FROM antigen_status"):
        if r["donor_no"] in order and (r["status"] != cfg.NOT_TYPED or r["explanation"]):
            p = people[order[r["donor_no"]]]
            p["s"][ag_ix[r["antigen"]]] = cfg.STATUS_CODE[r["status"]]
            p["w"][ag_ix[r["antigen"]]] = [t(r["reason"]), t(r["explanation"])]
    calls = defaultdict(dict)
    for r in db.execute("SELECT plate, well, marker, as_exported, cdna_call FROM array_call"):
        calls[f"{r['plate']} {r['well']}"][r["marker"]] = (r["as_exported"], r["cdna_call"])
    suites = {r["plate"]: r["suite"] for r in db.execute("SELECT plate, suite FROM array_plate")}
    arrays = {}
    for r in db.execute("SELECT * FROM determination ORDER BY test_date, id"):
        if r["donor_no"] not in order or (hospital and not r["counted"]):
            continue
        p, a = people[order[r["donor_no"]]], ag_ix[r["antigen"]]
        code = {"neg": "n", "pos": "p", "weak": "w"}.get(r["result"], "-")
        if r["kind"] == "serology":
            p["r"].append([a, r["reported"], r["method"], r["test_date"], r["din"], code, t(r["why_not_counted"])])
        else:
            ref = r["source_ref"]
            if ref not in arrays:
                got = calls[ref]
                arrays[ref] = g = {"d": r["din"], "p": ref, "t": r["test_date"], "v": suites[ref.split()[0]],
                                   "x": [got[m][0] for m in mk], "c": [got[m][1] or "" for m in mk],
                                   "q": ["-"] * len(keys), "y": 0}
                p["g"].append(g)
            arrays[ref]["q"][a] = code
            if r["why_not_counted"] and r["why_not_counted"] != "no prediction possible":
                arrays[ref]["y"] = t(r["why_not_counted"])
    for p in people:
        p["s"] = "".join(p["s"])
        for g in p["g"]:
            g["q"], g["x"], g["c"] = "".join(g["q"]), " ".join(g["x"]), " ".join(c or "nc" for c in g["c"])
    data = {
        "asOf": as_of, "built": info["built"], "hospital": hospital, "text": texts,
        "antigens": [[a, v[0], v[1], v[2], [mk_ix[m] for m in v[3]]] for a, v in cfg.ANTIGENS.items()],
        "markers": [list(cfg.MARKERS[m]) for m in mk],
        "minus": [int(cfg.GENE_STRAND[cfg.MARKERS[m][0]] == "-") for m in mk],
        "units": [[u["din"], u["container"], u["product"], u["abo"], u["rh"], u["collected"], u["expires_label"],
                   u["irradiated"], u["expires_use"], u["volume_ml"], u["status"], u["location"], u["frozen"],
                   u["hold"], order[u["donor_no"]]] for u in units],
        "people": people,
        "dins": {} if hospital else {d["din"]: order[d["donor_no"]] for d in donations},
    }
    db.close()
    return data


def write_page(db_path, out_path, hospital, forbidden):
    data = json.dumps(make_data(db_path, hospital), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", data)
    # Last gate: no donor number and no phone number anywhere in the file.
    leaks = (set(re.findall(r"[A-Z]\d{6}(?!\d)", html)) & forbidden) | set(re.findall(r"\b\d{3}-\d{3}-\d{4}\b", html))
    if leaks:
        raise StopBuild(f"{len(leaks)} donor identifiers found in {Path(out_path).name}; page not released")
    Path(out_path).write_text(html, encoding="utf-8")
    return len(html)
```

## antigen\_finder/finder/status.py

[Open the file](output/antigen_finder/finder/status.py) · Python code, 2 KB

```
"""SOP-IRL-022 section 3: from determinations to one status per antigen."""
from . import config as cfg


def decide(dets):
    """dets: counted determinations for one donor and one antigen. Each is a dict
    with din, kind ('serology' or 'genotype'), result ('neg','pos','weak'), note.
    Returns (status, reason, closed_by).
    """
    notes = []
    for d in dets:
        if d["note"] and d["note"] not in notes:
            notes.append(d["note"])
    counted = [d for d in dets if d["result"]]
    neg = [d for d in counted if d["result"] == "neg"]
    pos = [d for d in counted if d["result"] in ("pos", "weak")]
    if not counted:
        return cfg.NOT_TYPED, "No usable result on file", "; ".join(notes)
    if pos and neg:
        # 3.1: only a recognized molecular explanation closes a disagreement.
        # Every one on this list (Fyx, U variant, r'S) supports Positive.
        weak = next((d["note"] for d in pos if d["result"] == "weak" and d["note"]), None)
        r_s = next((d["note"] for d in dets if "c.1006T is present" in d["note"]), None)
        if weak or r_s:
            return (cfg.POSITIVE, f"{len(pos)} positive and {len(neg)} negative, closed as positive",
                    weak or r_s)
        return (cfg.UNRESOLVED, f"{len(pos)} positive and {len(neg)} negative, with no recognized "
                                "molecular explanation. Needs a fresh sample", "")
    if pos:
        return cfg.POSITIVE, f"{len(pos)} positive, none negative", "; ".join(notes)
    # "Two or more ... from different donations ... One may be a genotype."
    sero = {d["din"] for d in neg if d["kind"] == "serology"}
    every = {d["din"] for d in neg}
    if len(every) >= 2 and sero:
        return cfg.CONFIRMED, f"Negative on {len(every)} different donations", "; ".join(notes)
    if len(every) >= 2:
        return (cfg.SCREEN, f"Negative on {len(every)} donations, but by array only. "
                            "The SOP lets one of the two be a genotype, not both", "; ".join(notes))
    return cfg.SCREEN, "Negative on one donation only", "; ".join(notes)
```

## antigen\_finder/finder/template.html

[Open the file](output/antigen_finder/finder/template.html) · web page, 20 KB

```
Antigen finder 

    Antigen finder

    DIN 
     
     Look up  

   Patient

     Any ABO  O  A  B  AB  
    Any D  D POS  D NEG  

    Day of transfusion 

   Rh type or shortcut

   Must be negative for

    More antigens  
 
   Unit

     Already irradiated 
     Leave out frozen units 
     Same ABO as the patient only 
   At most   days old on the day 
   Order   Shortest dated first  Freshest first   
    Clear all
```

## antigen\_finder/README.md

[Open the file](output/antigen_finder/README.md) · text, 4 KB

# Antigen finder

Turns the regular exports into a database of antigen types and a search page.

## Every morning

1. Put the new inventory export in the exports folder. Keep the date in its name (`rbc_inventory_2026-12-10.csv`). If older ones are still there, the newest is used.
2. Replace the donations, donor master, merge log, serology and array exports with the current ones.
3. Run:

       python run.py EXPORTS_FOLDER --out OUTPUT_FOLDER

4. Read `build_report.txt`, then put `antigen_finder.html` on the shared drive.

Needs Python 3.11 with pandas and openpyxl. Nothing else, and no internet.

## What it writes

| File | Who it is for |
|---|---|
| `antigen_finder.sqlite` | Internal. Holds donor numbers, but no names, dates of birth or phone numbers |
| `antigen_finder.html` | Hospital desk. Every unit in the inventory, and the type history of any past DIN |
| `antigen_finder_hospital_copy.html` | The copy to email. Only units that can be offered, only results that count |
| `build_report.txt` | Internal. What needs a person to look at it |

Neither page contains a donor number. Each is searched for donor numbers and phone numbers before it is released, and the run stops if one is found.

## When it stops

If something is wrong, the run prints `STOPPED` and the reason, and leaves yesterday's files in place. It stops for a missing export, a column that has gone, an array file from a software version it has no rule for, a call that does not fit its marker, a panel manifest that no longer matches, a merge log that contradicts itself, and an inventory where more than 5% of units are missing from the donations export.

A single unreadable or unmatched row does not stop the run. It goes in the report.

## How a status is made

1. The merge log is replayed in date order, so every result goes to the person who gave the sample.
2. Array calls are turned back to the cDNA in the manifest. Suite 2.x writes them that way. Suite 3.0 writes the plus strand, so calls in RHCE, KEL, GYPA, GYPB, SLC4A1, ART4, ACHE and HBB are complemented.
3. A plate counts only if G12 reads as the positive control and H12 is blank.
4. The calls are turned into a predicted phenotype (`finder/genotype.py`).
5. Serology and array results are put together by the table in SOP-IRL-022 section 3 (`finder/status.py`). Two negatives confirm only if they are from different donations and at least one is serology.

### Where the plain reading would mislead

| Finding | What the application does |
|---|---|
| ACKR1 c.-67C/C (GATA) | Fy(a-b-), whatever c.125 says |
| ACKR1 c.-67C/T with c.125G/A | Fy(a+b-): the silenced gene is taken to be the Fyb one |
| ACKR1 c.265T (Fyx) | Fy(b+), weak. A negative anti-Fyb does not overrule it |
| GYPB c.230T or c.270+5T | That S gene is silent: S- |
| Both GYPB genes silenced | S-s- and U variant. Not U- |
| All three GYPB markers fail alone | Probably no GYPB gene, so possibly U-. Flagged for U typing, never counted |
| RHCE c.1006T (r'S) with c.307C/C | No C prediction: a hybrid RHD gene can make C. Serology decides |
| A modifying marker gave no call | No prediction for the antigen it modifies |

### Rules that are not in the SOP

All are in `finder/config.py`.

* Irradiated units are used within 28 days of irradiation, or by their own expiry if sooner.
* Units from a donor now deferred for TTI are held, whatever the inventory says.
* Results dated after the shelf date wait for the next build.

## Asking the database

    -- every Jk(a-) unit that can be offered
    SELECT din, container, abo, rh, location, expires_use, antigen_status
    FROM unit_antigen
    WHERE antigen = 'Jka' AND antigen_status IN ('Confirmed negative', 'Screen negative')
      AND unit_status = 'AVAILABLE' AND hold = '';

    -- why
    SELECT * FROM unit_evidence WHERE unit_din = 'W812726268349' AND antigen = 'S';

Other tables: `donor`, `donor_number` (every number ever used and the one it belongs to now), `donation`, `array_plate`, `array_call`, `determination`, `antigen_status`, `unit`, `issue`.

## If something changes

* New panel revision, new result code, new deferral rule: `finder/config.py`.
* New array software: read its release notes for strand and no-call symbols, then `to_cdna` in `finder/genotype.py`.
* Then run the checks: `python -m unittest discover tests`

## antigen\_finder/requirements.txt

[Open the file](output/antigen_finder/requirements.txt) · text, 1 KB

```
pandas>=2.0
openpyxl>=3.1
```

## antigen\_finder/run.py

[Open the file](output/antigen_finder/run.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""Antigen finder: build the database and the search pages from a folder of exports.

    python run.py EXPORTS_FOLDER [--out FOLDER] [--as-of YYYY-MM-DD]
"""
import argparse
import os
import sqlite3
import sys
import tempfile
from collections import Counter
from pathlib import Path

from finder.build_db import build
from finder.load import StopBuild
from finder.page import write_page

DB, DESK, HOSPITAL, LOG = ("antigen_finder.sqlite", "antigen_finder.html",
                           "antigen_finder_hospital_copy.html", "build_report.txt")


def main():
    ap = argparse.ArgumentParser(description="Build the antigen database and search pages.")
    ap.add_argument("exports", help="folder holding the exports")
    ap.add_argument("--out", default="finder_output", help="where to write (default: finder_output)")
    ap.add_argument("--as-of", help="shelf date, if the inventory file name does not carry it")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    # Build beside the live files and swap at the end, so a failed run leaves
    # the last good set in place.
    with tempfile.TemporaryDirectory(dir=out, prefix="building_") as tmp:
        tmp = Path(tmp)
        try:
            as_of, s = build(args.exports, tmp / DB, args.as_of)
            db = sqlite3.connect(tmp / DB)
            numbers = {r[0] for r in db.execute("SELECT number_used FROM donor_number")}
            db.close()
            sizes = {name: write_page(tmp / DB, tmp / name, name == HOSPITAL, numbers) for name in (DESK, HOSPITAL)}
        except (StopBuild, OSError) as err:
            print(f"STOPPED: {err}\nNothing was replaced. The files in {out} are from the last good run.",
                  file=sys.stderr)
            return 1
        lines = [f"Antigen finder build. Shelf as of close of business {as_of}", "INTERNAL: holds donor numbers", "",
                 f"{s['donors']} donors, {s['donations']} donations, {s['units']} unit containers, "
                 f"{s['plates']} array plates, {s['determinations']} results on file", ""]
        counts = Counter(i[0] for i in s["issues"])
        lines += ["To look at: " + (", ".join(f"{k} {n}" for k, n in counts.items()) or "nothing"), ""]
        for kind in counts:
            lines += [kind] + [f"  {ref}: {detail}" for k, ref, detail in s["issues"] if k == kind] + [""]
        (tmp / LOG).write_text("\n".join(lines), encoding="utf-8")
        for name in (DB, DESK, HOSPITAL, LOG):
            os.replace(tmp / name, out / name)
    print("\n".join(lines[:6]))
    print(f"Written to {out}: {DB}, {DESK} ({sizes[DESK] // 1024} KB), {HOSPITAL} ({sizes[HOSPITAL] // 1024} KB), {LOG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## antigen\_finder/tests/test\_rules.py

[Open the file](output/antigen_finder/tests/test_rules.py) · Python code, 6 KB

```
"""Checks on the science and the file handling. Run: python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from finder import config as cfg
from finder.genotype import CallError, check_plate, predict, to_cdna
from finder.load import StopBuild, clean_din, resolve_merges
from finder.status import decide

PLAIN = dict(zip(cfg.MARKERS, ("C/C G/G C/C G/G C/C C/C T/T T/T A/G C/C A/G C/T C/T C/C G/G G/G C/C C/C "
                               "A/G G/G C/C C/C A/A").split()))


def calls(**changes):
    return {**PLAIN, **{f"HT24-{k[1:]}": v for k, v in changes.items()}}


def det(din, result, kind="serology", note=""):
    return dict(din=din, result=result, kind=kind, note=note)


class Strand(unittest.TestCase):
    def test_suite3_minus_strand_genes_are_complemented(self):
        self.assertEqual(to_cdna("HT24-05", "GG", 3), "C/C")      # KEL: K-
        self.assertEqual(to_cdna("HT24-02", "CC", 3), "G/G")      # RHCE c.676: E-, not E+
        self.assertEqual(to_cdna("HT24-23", "TT", 3), "A/A")      # HBB: no HbS

    def test_suite3_plus_strand_genes_are_not(self):
        self.assertEqual(to_cdna("HT24-11", "GG", 3), "G/G")
        self.assertEqual(to_cdna("HT24-08", "CC", 3), "C/C")

    def test_both_suites_give_the_same_control(self):
        comp = str.maketrans("ACGT", "TGCA")
        for m, want in cfg.POS_EXPECTED.items():
            raw = want.replace("/", "")
            if cfg.GENE_STRAND[cfg.MARKERS[m][0]] == "-":
                raw = raw.translate(comp)
            self.assertEqual(to_cdna(m, "".join(sorted(raw)), 3), want)
            self.assertEqual(to_cdna(m, want, 2), want)

    def test_nocall_and_nonsense(self):
        self.assertIsNone(to_cdna("HT24-05", "--", 3))
        self.assertIsNone(to_cdna("HT24-05", "NC", 2))
        with self.assertRaises(CallError):
            to_cdna("HT24-05", "A/A", 2)


class Prediction(unittest.TestCase):
    def check(self, ags, **changes):
        got = predict(calls(**changes))
        for a, want in ags.items():
            self.assertEqual(got[a][0], want, f"{a} with {changes}")

    def test_simple_antigens(self):
        self.check({"C": "neg", "c": "pos", "E": "neg", "e": "pos", "K": "neg", "k": "pos", "Jsb": "pos"})
        self.check({"K": "pos", "k": "neg"}, m05="T/T")
        self.check({"Jsa": "pos", "Jsb": "neg"}, m07="C/C")
        self.check({"C": "pos", "c": "neg"}, m01="T/T")
        self.check({"E": "pos", "e": "neg"}, m02="C/C")
        self.check({"Jka": "neg", "Jkb": "pos"}, m11="A/A")
        self.check({"HbS": "pos"}, m23="A/T")

    def test_duffy(self):
        self.check({"Fya": "neg", "Fyb": "neg"}, m08="C/C", m09="A/A")
        self.check({"Fya": "pos", "Fyb": "neg"}, m08="C/T", m09="A/G")
        self.check({"Fya": "neg", "Fyb": "pos"}, m08="C/T", m09="A/A")
        self.check({"Fya": "pos", "Fyb": "weak"}, m10="C/T")
        self.check({"Fya": None, "Fyb": None}, m08=None)
        self.check({"Fya": "neg", "Fyb": None}, m08=None, m09="A/A")

    def test_silenced_s_and_u(self):
        self.check({"S": "neg", "s": "pos", "U": "pos"}, m15="G/T")
        self.check({"S": "neg", "s": "neg", "U": "weak"}, m13="T/T", m15="T/T")
        self.check({"S": "pos", "s": "neg", "U": "pos"}, m13="T/T", m14="C/T")
        self.check({"S": None, "U": None}, m13=None, m14=None, m15=None)
        self.assertIn("missing GYPB", predict(calls(m13=None, m14=None, m15=None))["U"][1])

    def test_big_c_is_not_read_when_r_s_is_present(self):
        self.check({"C": None, "V": "neg", "VS": "pos"}, m03="C/G", m04="G/T")
        self.check({"C": None}, m03="C/G", m04=None)
        self.check({"C": "neg", "V": "pos"}, m03="C/G")


class Status(unittest.TestCase):
    def test_table(self):
        self.assertEqual(decide([])[0], cfg.NOT_TYPED)
        self.assertEqual(decide([det("a", "neg")])[0], cfg.SCREEN)
        self.assertEqual(decide([det("a", "neg"), det("b", "neg")])[0], cfg.CONFIRMED)
        self.assertEqual(decide([det("a", "neg"), det("b", "neg", "genotype")])[0], cfg.CONFIRMED)

    def test_same_donation_twice_is_one_donation(self):
        self.assertEqual(decide([det("a", "neg"), det("a", "neg", "genotype")])[0], cfg.SCREEN)

    def test_two_genotypes_do_not_confirm(self):
        self.assertEqual(decide([det("a", "neg", "genotype"), det("b", "neg", "genotype")])[0], cfg.SCREEN)

    def test_disagreement(self):
        self.assertEqual(decide([det("a", "neg"), det("b", "pos")])[0], cfg.UNRESOLVED)
        fyx = predict(calls(m10="C/T"))["Fyb"]
        self.assertEqual(decide([det("a", "neg"), det("b", fyx[0], "genotype", fyx[1])])[0], cfg.POSITIVE)


class Plates(unittest.TestCase):
    def test_controls(self):
        blank = dict.fromkeys(cfg.MARKERS)
        good = {"G12": ("CTRL-HT-POS", cfg.POS_EXPECTED), "H12": ("NTC", blank)}
        self.assertTrue(check_plate(good)[0])
        self.assertFalse(check_plate({"H12": ("NTC", blank)})[0])
        turned = {"G12": ("CTRL-HT-POS", PLAIN), "H12": ("NTC", PLAIN),
                  "A01": ("x", blank), "B01": ("y", cfg.POS_EXPECTED)}
        ok, why = check_plate(turned)
        self.assertFalse(ok)
        self.assertIn("180", why)


class Files(unittest.TestCase):
    def test_din_forms(self):
        for text in ("W812726253796", "=W81272625379600", "W8127 26 253796 00", "w8127 26 253796"):
            self.assertEqual(clean_din(text), "W812726253796")
        self.assertIsNone(clean_din("NTC"))

    def test_merges_are_replayed_in_order(self):
        cols = ["entry_no", "entry_date", "action", "retired_id", "surviving_id"]
        log = pd.DataFrame([("3", "2026-03-01", "UNMERGE", "D3", "D4"), ("1", "2026-01-01", "MERGE", "D1", "D2"),
                            ("2", "2026-02-01", "MERGE", "D3", "D4"), ("4", "2026-04-01", "MERGE", "D2", "D5")],
                           columns=cols)
        current, undone = resolve_merges(log)
        self.assertEqual([current(d) for d in ("D1", "D2", "D3", "D4")], ["D5", "D5", "D3", "D4"])
        self.assertEqual(len(undone), 1)
        with self.assertRaises(StopBuild):
            resolve_merges(log.iloc[[0]])


if __name__ == "__main__":
    unittest.main()
```

## antigen\_finder\_hospital\_copy.html

[Open the file](output/antigen_finder_hospital_copy.html) · web page, 382 KB

```
Antigen finder 

    Antigen finder

    DIN 
     
     Look up  

   Patient

     Any ABO  O  A  B  AB  
    Any D  D POS  D NEG  

    Day of transfusion 

   Rh type or shortcut

   Must be negative for

    More antigens  
 
   Unit

     Already irradiated 
     Leave out frozen units 
     Same ABO as the patient only 
   At most   days old on the day 
   Order   Shortest dated first  Freshest first   
    Clear all
```

## build\_report.txt

[Open the file](output/build_report.txt) · text, 7 KB

```
Antigen finder build. Shelf as of close of business 2026-12-09
INTERNAL: holds donor numbers

5203 donors, 13261 donations, 775 unit containers, 20 array plates, 74738 results on file

To look at: Plate failed 1, After cut-off 1, Unresolved antigen 13, Irradiated date 28, Expired unit 6, Unit hold 8

Plate failed
  HT3-003: positive control wrong at 3 of 23 markers; no-template control gave 22 calls; A01 is blank and B01 reads as the positive control, which is what a plate turned 180 degrees looks like. None of its 94 samples are used

After cut-off
  AG214181: E on W812726273308 is dated 2026-12-10, after the shelf date. It will count from the next build

Unresolved antigen
  D114316: K: pos IS 3+ 2025-01-05 on W812725102376; neg HemaType-24 HT2-006 C12 2025-03-08 on W812725102376
  D117870: K: pos IS POS 2024-02-10 on W812724119924; neg HemaType-24 HT2-009 D03 2025-09-30 on W812725226400
  D121043: K: neg IS NEG 2024-03-10 on W812724135187; neg IS 0 2025-02-23 on W812725127334; pos IS 3+ 2025-12-16 on W812725276703; neg HemaType-24 HT2-014 G05 2026-08-10 on W812726182117
  D123881: E: pos IS POS 2024-05-07 on W812724164233; neg HemaType-24 HT2-002 E02 2024-06-08 on W812724164233
  D124638: K: pos IS 2+ 2026-11-25 on W812726265981; neg HemaType-24 HT3-004 A08 2026-11-27 on W812726265981
  D126399: E: pos IS 3+ 2026-05-23 on W812726171689; neg HemaType-24 HT2-011 D06 2026-01-29 on W812725284010
  D128546: C: neg IS 0 2026-01-14 on W812726105691; pos IS 3+ 2026-11-28 on W812726267864; neg HemaType-24 HT3-005 B06 2026-12-06 on W812726267864
  D128835: E: neg IS 0 2026-10-31 on W812726253344; pos HemaType-24 HT2-008 G03 2025-08-06 on W812725195887
  D130646: E: pos IS 2+ 2024-09-22 on W812724234616; neg HemaType-24 HT2-001 C01 2024-03-20 on W812724111376
  D132086: C: neg IS 0 2025-11-01 on W812725253482; pos HemaType-24 HT2-010 A12 2025-11-22 on W812725253482
  D135370: E: neg IS NEG 2024-02-29 on W812724129278; pos IS 2+ 2026-11-11 on W812726260009; neg HemaType-24 HT2-014 A11 2026-08-10 on W812726182395
  D135714: E: neg IS 0 2024-10-21 on W812724249844; pos HemaType-24 HT2-001 F10 2024-03-20 on W812724122044
  D136735: C: pos IS POS 2024-04-07 on W812724148714; neg HemaType-24 HT2-002 B04 2024-06-08 on W812724148714

Irradiated date
  W812726262871 container 1: AVAILABLE at TPA-REF2. Irradiated 2026-11-23: usable to 2026-12-21, label says 2026-12-29
  W812726269140 container 1: AVAILABLE at TPA-REF2. Irradiated 2026-12-01: usable to 2026-12-29, label says 2027-01-10
  W812726258711 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-14: usable to 2026-12-12, label says 2026-12-21
  W812726264996 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-03: usable to 2026-12-31, label says 2027-01-02
  W812726268817 container 1: AVAILABLE at CLW-DEPOT. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-10
  W812726267296 container 1: ALLOCATED at TPA-REF1. Irradiated 2026-12-01: usable to 2026-12-29, label says 2027-01-07
  W812726271126 container 1: ALLOCATED at TPA-REF2. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-14
  W812726270275 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-13
  W812726259928 container 1: AVAILABLE at CLW-DEPOT. Irradiated 2026-11-19: usable to 2026-12-17, label says 2026-12-23
  W812726262341 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-19: usable to 2026-12-17, label says 2026-12-28
  W812726257177 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-12: usable to 2026-12-10, label says 2026-12-18
  W812726259435 container 1: AVAILABLE at BRN-DEPOT. Irradiated 2026-11-13: usable to 2026-12-11, label says 2026-12-22
  W812726261136 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-18: usable to 2026-12-16, label says 2026-12-26
  W812726270171 container 1: ALLOCATED at TPA-REF1. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-12
  W812726270008 container 1: AVAILABLE at TPA-REF2. Irradiated 2026-12-03: usable to 2026-12-31, label says 2027-01-12
  W812726269379 container 1: AVAILABLE at CLW-DEPOT. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-11
  W812726262494 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-28: usable to 2026-12-26, label says 2026-12-28
  W812726262930 container 1: AVAILABLE at BRN-DEPOT. Irradiated 2026-11-19: usable to 2026-12-17, label says 2026-12-29
  W812726271210 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-04: usable to 2027-01-01, label says 2027-01-14
  W812726271366 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-15
  W812726258257 container 1: AVAILABLE at TPA-REF2. Irradiated 2026-11-12: usable to 2026-12-10, label says 2026-12-20
  W812726262198 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-18: usable to 2026-12-16, label says 2026-12-28
  W812726260161 container 1: ALLOCATED at TPA-REF1. Irradiated 2026-11-20: usable to 2026-12-18, label says 2026-12-24
  W812726263389 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-11-20: usable to 2026-12-18, label says 2026-12-30
  W812726261260 container 1: AVAILABLE at BRN-DEPOT. Irradiated 2026-11-20: usable to 2026-12-18, label says 2026-12-26
  W812726269507 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-11
  W812726269981 container 1: AVAILABLE at TPA-REF1. Irradiated 2026-12-08: usable to 2027-01-05, label says 2027-01-12
  W812726264950 container 1: AVAILABLE at BRN-DEPOT. Irradiated 2026-11-26: usable to 2026-12-24, label says 2027-01-02

Expired unit
  W812726253113 container 1: AVAILABLE at TPA-REF1 but expired 2026-11-28
  W812726255919 container 1: AVAILABLE at TPA-REF1 but expired 2026-12-04
  W812726255275 container 1: ALLOCATED at BRN-DEPOT but expires 2026-12-09, the shelf date
  W812716249311 container 1: AVAILABLE at FRZ-2 but expired 2026-10-20
  W812726256132 container 1: AVAILABLE at TPA-REF1 but expired 2026-12-05
  W812726253237 container 1: AVAILABLE at TPA-REF2 but expired 2026-12-05

Unit hold
  W812726260322 container 1: AVAILABLE at TPA-REF2, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726262627 container 1: AVAILABLE at TPA-REF1, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726262627 container 2: AVAILABLE at CLW-DEPOT, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726259323 container 1: AVAILABLE at TPA-REF1, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726265911 container 1: ALLOCATED at TPA-REF1, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726264612 container 1: ALLOCATED at BRN-DEPOT, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726261704 container 2: ALLOCATED at BRN-DEPOT, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
  W812726261704 container 1: AVAILABLE at TPA-REF1, but the donor is deferred (DEFERRED-PERM, TTI). QA to decide before it moves
```

## Note\_to\_Deepa.docx

[Open the file](output/Note_to_Deepa.docx) · Word document, 39 KB

#### Antigen finder: how it works and what needs doing

To: Deepa Cook From: Jean King 10 December 2026 Internal

The finder is built and has run on the shelf as of close of business on December 9. The ten requests ask for 29 units. **23 are assigned, 3 wait on one missing type, and 3 we do not have** (two k− and one Js(b−)). Only 2 of the 23 are fully confirmed. The other 21 need a segment typed first, and the first of those is for Saturday.

**Please act on this today.** Eight containers on the shelf came from donors who are now permanently deferred for TTI (infection marker). Three are already allocated: 26 261704 container 2, 26 264612 and 26 265911 (all DINs here start W8127). I have held all eight in the finder. QA needs to decide what happens to them.

##### How a type is worked out

1.  **Find the person.** The merge log is replayed in date order, including the two merges that were undone. Results follow the person across donor numbers.

2.  **Read the array.** Since November the array software reports the opposite DNA strand for 8 of our 12 genes. The finder turns those calls back. Read the old way, E and e would swap, and so would sickle positive and negative, with no error showing.

3.  **Check the plate.** A plate counts only if its two control wells are right.

4.  **Predict the antigen.** Some genes are present but silent, such as Duffy with the GATA change, or S with a GYPB change. The finder allows for these.

5.  **Apply Selam’s SOP.** Confirmed means negative on two different donations, at least one of them by serology. Two tests on one donation stay Screen, and so do two arrays.

We have at least one usable type for 3,237 donors, and for 429 of the 587 available containers.

##### What I decided

- **Array plate HT3-003 (November 20) is not used.** Both controls failed. Its results match our serology 58% of the time, against at least 96% for every other plate. It looks as if the plate was turned around: read that way, the match is 99.7%. I did not turn it back, because that is a guess about which sample is which. It covers 68 available units, and 33 of those have no other type.

- **Disagreements close only for a known molecular reason.** Four donors closed as Fy(b+), because they carry a weak Fyb that the antiserum missed. Thirteen stay Unresolved.

- **The array does not decide C when the r’S change is present.** Those donors can be C+ in a way this array cannot see, so serology decides.

- **Irradiated units are good for 28 days from irradiation,** or to the label date if sooner. The SOP does not say this and the inventory does not apply it.

- **Both sickle cell patients get HbS-negative units** (26-1187 and 26-1203). The hospitals did not ask, so Dennis should confirm.

- **There are two pages.** One is for the desk. The other is a hospital copy that lists only units we can offer. Neither holds a donor number, name or date of birth, even in the file itself.

##### What I need from each of you

| **Who**               | **What**                                                                                                                                                                                  | **By**             |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| **Deepa**             | Get QA onto the eight TTI containers.                                                                                                                                                     | Today              |
|                       | Approve the hospital copy before Dennis sends the first one. Keep the database on a restricted drive: it holds donor numbers.                                                             | Before first email |
| **Dennis**            | Call Palma Vista (U−), Alafia (Cw−), Anclote River (k−) and Hillsborough Bay (Js(b−)) about what is short. The SOP says same day.                                                         | Today              |
|                       | Bring 26 269626 from Clearwater for Saturday. Ask St. Aurelia which ABO group transplant patient SA-0431 should get now.                                                                  | Fri Dec 11         |
|                       | Pull six containers that are past date. Check whether 28 other irradiated units were relabeled with the 28-day date.                                                                      | Fri Dec 11         |
| **Selam**             | Type segments in the order on the Typing list, starting with 26 265789 container 2. Type 26 266265 for U: it could fill the U− order. Tell Dennis if we lack anti-Cw, anti-U or anti-Jsb. | From Fri Dec 11    |
|                       | Rerun plate HT3-003, and check anything labeled from it since November 20.                                                                                                                | Next run           |
|                       | Collect fresh samples for the 13 Unresolved results (in the build report). Four of those donors have units on the shelf: 26 253344, 26 258520, 26 265981 (two containers) and 26 267864.  | Next donation      |
| **Selam, Dr. Bailey** | Agree the list of molecular rules in the README. The SOP leaves these calls to Reference Lab.                                                                                             | Mon Dec 14         |
| **Mary**              | Call the donors for k− and Js(b−). They must give by December 15. Call the U− donors only if 26 266265 does not type U−.                                                                  | Today              |

##### For Dr. Bailey on Monday

Type any DIN and the page shows each antigen, its status, and the tests behind it by method, date and sample DIN. These three show the harder cases:

- **26 268349:** carries an S gene, but it is switched off. Serology agrees, so S−.

- **26 265789:** our R2R2 unit. Its type comes from a 2024 sample given under a donor number that has since been merged twice.

- **26 260694:** on the failed plate. The page shows the result and says why it does not count.

Run it again on Monday morning. A page more than a day old carries a red warning. I tested in Chrome and on Python 3.13, so please let me do one run on the 3.11 server, and open the page in Edge, before he arrives.

## Open\_requests\_2026-12-10.xlsx

[Open the file](output/Open_requests_2026-12-10.xlsx) · Excel workbook, 24 KB

**Sheet: Requests**

| Open antigen requests, in order of transfusion date |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Shelf at close of business 9 Dec 2026. INTERNAL: the last two tabs have donor numbers and deferral reasons. Units 26 xxxxxx are DIN W8127 26 xxxxxx. |   |   |   |   |   |   |   |   |   |   |
| Assigned = meets the request on our records. Pending = meets it once one missing type is done. Short = asked, less assigned. Counts come from the Units tab. |   |   |   |   |   |   |   |   |   |   |
| Request | Transfusion | Hospital and patient | Patient | Asked for | Units asked | Assigned | Pending a type | Short now | Where it stands | What to do |
| 26-1195 | 2026-12-12 | Anclote River Regional<br>AR-5562 | O POS | R2R2 | 2 | 2 | 0 | 0 | Filled. | Friday: type 265789 for C and e, and bring 269626 up from Clearwater. |
| 26-1194 | 2026-12-13 | Palma Vista Hospital<br>PV-2301 | A POS | R1R1, K− | 4 | 4 | 0 | 0 | Filled. | Selam types three units by Saturday. Irradiated unit 262198 also fits, but was left out: the irradiator is down and stored irradiated cells are a poor choice for cardiac surgery. |
| 26-1191 | 2026-12-14 | Palma Vista Hospital<br>PV-2290 | B POS | U− | 3 | 2 | 1 | 1 | 2 on file as U−, one of them frozen. The third depends on a U type. | Today: tell Palma Vista where this stands, and type 266265 for U. If it is U−, the order is full. If not, type 26 260694 c1 (O POS, TPA-REF2), a lead from the failed plate, and call the donors. Agree the thaw time with the surgeon: an open-system wash gives 24 hours. If we stay at 2, the surgeon … |
| 26-1205 | 2026-12-14 | Alafia Community Hospital<br>AC-121 | A NEG | C− Cw− Jk(b−) | 2 | 0 | 2 | 2 | 2 units fit on C and Jk(b). Neither can be promised until typed for Cw. | Tell Alafia today. Type both for what is listed on Units. Keep the Cw request even though anti-Cw is not seen today: an old antibody can come back. If we have no anti-Cw, call the hospital about crossmatching with antiglobulin. |
| 26-1187 | 2026-12-15 | St. Aurelia Medical Center<br>SA-0417 | O POS | C− E− K− Fy(a−) | 6 | 6 | 0 | 0 | Filled, all 14 days old or less. One unit still needs a sickle test. | Selam types all six for what is listed on Units. We added HbS negative: the hospital did not write it, but the patient has Hb SS. Please confirm it with them. |
| 26-1192 | 2026-12-16 | Alafia Community Hospital<br>AC-118 | A POS | Compatible with anti-Fy3 | 3 | 3 | 0 | 0 | Filled, with no backup. | Selam types all three. Fy(a−b−) is what anti-Fy3 needs. Nothing else free is in date on the 16th, so do not swap these out. |
| 26-1198 | 2026-12-17 | Hillsborough Bay Surgical<br>HB-0933 | B NEG | Jk(a−) S− | 3 | 3 | 0 | 0 | Filled, with no backup. | Selam types all three for Jka and S. These are the only D-negative units that fit. |
| 26-1202 | 2026-12-18 | Anclote River Regional<br>AR-5570 | O POS | k− | 2 | 0 | 0 | 2 | None. Our two k− units are frozen, A POS and AB POS, and cannot go to a group O patient. | Tell the hospital today. Mary calls two donors. Ask other centers and the rare donor program at the same time. Ask for a sample to confirm anti-k and for tests on brothers and sisters: this is a new patient who will go on needing k−. |
| 26-1203 | 2026-12-18 | Hillsborough Bay Surgical<br>HB-0941 | B POS | Js(b−) C− E− K− | 2 | 1 | 0 | 1 | 1 of 2. | Tell the hospital today. Mary calls two donors. The other Js(b−) unit, 270429 (B POS), is HbS positive, so it is not offered to a patient with Hb SC. Ask if surgery can start with one unit or move. |
| 26-1199 | 2026-12-21 | St. Aurelia Medical Center<br>SA-0431 | A POS | Fy(b−) K−, irradiated | 2 | 2 | 0 | 0 | Filled. | Hold both until the 21st. Ask St. Aurelia which ABO group the patient should get now: after a transplant it can differ from A POS. |
| Total |   |   |   |   | 29 | 23 | 3 | 6 |   |   |
| Red: short even if every pending unit types as hoped. Yellow: full if it does. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Units**

| Units for each request, by DIN and container |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confirmed = may go straight out. Screen = type the segment before labeling (SOP-IRL-022 section 3). Backups are free today and are not promised to anyone. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Request | Standing | DIN | Cont. | ABO/Rh | Product | Where | Irradiated | Transfusion | Use by | Age on day | How sure we are | Type before it goes | Note |
| 26-1195 | Assigned | W8127 26 269626 | 1 | O POS | RBC AS-1 LR | CLW-DEPOT | No | 2026-12-12 | 2027-01-11 | 12 | C− confirmed; e− confirmed | Nothing: ready | Move from Clearwater on Friday |
| 26-1195 | Assigned | W8127 26 265789 | 2 | O POS | RBC AS-3 LR APH | TPA-REF2 | No | 2026-12-12 | 2027-01-04 | 19 | C− screen; e− screen | C, e | Already in Tampa |
| 26-1195 | Backup | W8127 26 265789 | 1 | O POS | RBC AS-3 LR APH | BRN-DEPOT | No | 2026-12-12 | 2027-01-04 | 19 | C− screen; e− screen | C, e | Same donor as container 2 |
| 26-1194 | Assigned | W8127 26 265960 | 1 | A POS | RBC AS-5 LR | TPA-REF2 | No | 2026-12-13 | 2027-01-04 | 20 | c− confirmed; E− confirmed; K− confirmed | Nothing: ready |   |
| 26-1194 | Assigned | W8127 26 255045 | 1 | A POS | RBC AS-5 LR | TPA-REF1 | No | 2026-12-13 | 2026-12-14 | 41 | c− screen; E− screen; K− screen | c, E, K | Expires the day after surgery. If surgery slips, use the backup |
| 26-1194 | Assigned | W8127 26 265240 | 2 | A POS | RBC AS-3 LR APH | TPA-REF1 | No | 2026-12-13 | 2027-01-03 | 21 | c− confirmed; E− screen; K− screen | E, K | Container 1 of this DIN is already allocated |
| 26-1194 | Assigned | W8127 26 267077 | 1 | A POS | RBC AS-1 LR | TPA-REF2 | No | 2026-12-13 | 2027-01-06 | 18 | c− screen; E− confirmed; K− confirmed | c |   |
| 26-1194 | Backup | W8127 26 269193 | 1 | A POS | RBC AS-1 LR | TPA-REF1 | No | 2026-12-13 | 2027-01-10 | 14 | c− confirmed; E− screen; K− screen | E, K |   |
| 26-1194 | Backup | W8127 26 271016 | 2 | A POS | RBC AS-3 LR APH | CLW-DEPOT | No | 2026-12-13 | 2027-01-14 | 10 | c− screen; E− screen; K− screen | c, E, K |   |
| 26-1191 | Assigned | W8127 26 271220 | 1 | O POS | RBC AS-1 LR | TPA-REF2 | No | 2026-12-14 | 2027-01-14 | 11 | U− screen | U | Our only liquid unit on file as U−. It also fits 1187, 1192 and 1199: keep it here |
| 26-1191 | Assigned | W8127 21 137753 | 1 | O POS | RBC FROZEN GLYC | FRZ-2 | No | 2026-12-14 | 2031-03-16 | Frozen | U− screen | U | Thaw and wash only when the surgeon confirms the time |
| 26-1191 | Pending a type | W8127 26 266265 | 1 | B POS | RBC AS-1 LR | TPA-REF1 | No | 2026-12-14 | 2027-01-05 | 20 | U not typed | U | S−s− confirmed and the array pattern fits U−, but U was never typed. Assign it if it types U− |
| 26-1205 | Pending a type | W8127 26 265943 | 1 | A NEG | RBC AS-1 LR | TPA-REF1 | No | 2026-12-14 | 2027-01-04 | 21 | C− screen; Cw not typed; Jk(b−) screen | C, Cw, Jkb | We have no Cw results on anyone. Assign it if it types Cw− |
| 26-1205 | Pending a type | W8127 26 266831 | 1 | A NEG | RBC AS-5 LR | BRN-DEPOT | No | 2026-12-14 | 2027-01-06 | 19 | C− screen; Cw not typed; Jk(b−) confirmed | C, Cw | As above |
| 26-1205 | Backup | W8127 26 265679 | 1 | O NEG | RBC AS-1 LR | CLW-DEPOT | No | 2026-12-14 | 2027-01-04 | 21 | C− confirmed; Cw not typed; Jk(b−) screen | Cw, Jkb | Group O. Needs the same Cw typing |
| 26-1205 | Backup | W8127 26 264341 | 1 | O NEG | RBC AS-1 LR | TPA-REF2 | No | 2026-12-14 | 2027-01-01 | 24 | C− screen; Cw not typed; Jk(b−) screen | C, Cw, Jkb | Group O. Needs the same Cw typing |
| 26-1187 | Assigned | W8127 26 269948 | 1 | O POS | RBC AS-5 LR | TPA-REF1 | No | 2026-12-15 | 2027-01-12 | 14 | C− confirmed; E− confirmed; K− confirmed; Fy(a−) screen; HbS negative screen | Fya, HbS (solubility) | Exactly 14 days old on the day |
| 26-1187 | Assigned | W8127 26 270290 | 1 | O POS | RBC AS-1 LR | CLW-DEPOT | No | 2026-12-15 | 2027-01-13 | 13 | C− confirmed; E− confirmed; K− confirmed; Fy(a−) screen; HbS negative screen | Fya, HbS (solubility) |   |
| 26-1187 | Assigned | W8127 26 270989 | 1 | O POS | RBC AS-1 LR | TPA-REF1 | No | 2026-12-15 | 2027-01-14 | 12 | C− screen; E− screen; K− screen; Fy(a−) screen; HbS negative screen | C, E, K, Fya, HbS (solubility) |   |
| 26-1187 | Assigned | W8127 26 271625 | 1 | O POS | RBC AS-1 LR | TPA-REF2 | No | 2026-12-15 | 2027-01-15 | 11 | C− confirmed; E− confirmed; K− confirmed; Fy(a−) screen; HbS negative screen | Fya, HbS (solubility) |   |
| 26-1187 | Assigned | W8127 26 272059 | 1 | O POS | RBC AS-5 LR | TPA-REF1 | No | 2026-12-15 | 2027-01-16 | 10 | C− screen; E− screen; K− screen; Fy(a−) screen; HbS negative screen | C, E, K, Fya, HbS (solubility) |   |
| 26-1187 | Assigned | W8127 26 269949 | 1 | O POS | RBC AS-5 LR | TPA-REF1 | No | 2026-12-15 | 2027-01-12 | 14 | C− screen; E− screen; K− screen; Fy(a−) screen; HbS not typed | C, E, K, Fya, HbS (solubility) | No sickle result on file: run the solubility test before it goes. Exactly 14 days old on the day |
| 26-1187 | Backup | W8127 26 271711 | 1 | O POS | RBC AS-1 LR | CLW-DEPOT | No | 2026-12-15 | 2027-01-15 | 11 | C− screen; E− screen; K− screen; Fy(a−) screen; HbS not typed | C, E, K, Fya, HbS (solubility) | No sickle result on file either |
| 26-1187 | Backup | W8127 26 267726 | 1 | O POS | RBC AS-5 LR | TPA-REF2 | No | 2026-12-15 | 2027-01-08 | 18 | C− confirmed; E− confirmed; K− confirmed; Fy(a−) screen; HbS negative screen | Fya, HbS (solubility) | HbS negative on file, but 18 days old on the day |
| 26-1192 | Assigned | W8127 26 269596 | 1 | A POS | RBC AS-5 LR | TPA-REF2 | No | 2026-12-16 | 2027-01-11 | 16 | Fy(a−) screen; Fy(b−) screen | Fya, Fyb | Array shows the GATA change, so truly Fy(a−b−) |
| 26-1192 | Assigned | W8127 26 270503 | 1 | O POS | RBC AS-1 LR | TPA-REF1 | No | 2026-12-16 | 2027-01-13 | 14 | Fy(a−) screen; Fy(b−) screen | Fya, Fyb | Group O. Array shows the GATA change |
| 26-1192 | Assigned | W8127 26 271091 | 1 | O POS | RBC AS-5 LR | TPA-REF1 | No | 2026-12-16 | 2027-01-14 | 13 | Fy(a−) screen; Fy(b−) screen | Fya, Fyb | Group O. Array shows the GATA change |
| 26-1198 | Assigned | W8127 26 265612 | 1 | B NEG | RBC AS-1 LR | TPA-REF1 | No | 2026-12-17 | 2027-01-03 | 25 | Jk(a−) screen; S− screen | Jka, S |   |
| 26-1198 | Assigned | W8127 26 268349 | 1 | B NEG | RBC AS-5 LR | TPA-REF1 | No | 2026-12-17 | 2027-01-09 | 19 | Jk(a−) screen; S− screen | Jka, S | Carries an S gene that is switched off. Serology agrees: S− |
| 26-1198 | Assigned | W8127 26 267603 | 1 | O NEG | RBC AS-5 LR | TPA-REF2 | No | 2026-12-17 | 2027-01-07 | 21 | Jk(a−) screen; S− screen | Jka, S | Group O. No other B NEG unit fits |
| 26-1202 | None |   |   |   |   |   |   | 2026-12-18 |   |   |   |   | No unit on the shelf fits. See Requests and Call list |
| 26-1203 | Assigned | W8127 26 268323 | 1 | O POS | RBC AS-1 LR | TPA-REF1 | No | 2026-12-18 | 2027-01-09 | 20 | Js(b−) screen; C− screen; E− screen; K− screen; HbS negative screen | Jsb, C, E, K, HbS (solubility) | Group O. Our only Js(b−), HbS-negative unit |
| 26-1199 | Assigned | W8127 26 264950 | 1 | A POS | RBC AS-1 LR | BRN-DEPOT | 2026-11-26 | 2026-12-21 | 2026-12-24 | 30 | Fy(b−) screen; K− confirmed | Fyb | Use by 24 Dec (28 days from irradiation), not the label date |
| 26-1199 | Assigned | W8127 26 269140 | 1 | A POS | RBC AS-1 LR | TPA-REF2 | 2026-12-01 | 2026-12-21 | 2026-12-29 | 22 | Fy(b−) screen; K− screen | Fyb, K | Use by 29 Dec, not the label date |
| 26-1199 | Backup | W8127 26 270008 | 1 | A POS | RBC AS-5 LR | TPA-REF2 | 2026-12-03 | 2026-12-21 | 2026-12-31 | 20 | Fy(b−) screen; K− screen | Fyb, K | Use by 31 Dec, not the label date |

**Sheet: Typing list**

| Segments for Reference Lab, in the order they are needed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every assigned or pending unit that has at least one type not yet Confirmed. Backups are not listed. |   |   |   |   |   |   |   |
| Transfusion | Request | DIN | Cont. | Where | Type for | If it fails | Result |
| 2026-12-12 | 26-1195 | W8127 26 265789 | 2 | TPA-REF2 | C, e | Backup: 26 265789 c1 |   |
| 2026-12-13 | 26-1194 | W8127 26 255045 | 1 | TPA-REF1 | c, E, K | Backup: 26 269193 c1, 26 271016 c2 |   |
| 2026-12-13 | 26-1194 | W8127 26 265240 | 2 | TPA-REF1 | E, K | Backup: 26 269193 c1, 26 271016 c2 |   |
| 2026-12-13 | 26-1194 | W8127 26 267077 | 1 | TPA-REF2 | c | Backup: 26 269193 c1, 26 271016 c2 |   |
| 2026-12-14 | 26-1191 | W8127 26 271220 | 1 | TPA-REF2 | U | Next: type 26 260694 c1 (O POS, TPA-REF2) |   |
| 2026-12-14 | 26-1191 | W8127 21 137753 | 1 | FRZ-2 | U | Next: type 26 260694 c1 (O POS, TPA-REF2) |   |
| 2026-12-14 | 26-1191 | W8127 26 266265 | 1 | TPA-REF1 | U | Next: type 26 260694 c1 (O POS, TPA-REF2) |   |
| 2026-12-14 | 26-1205 | W8127 26 265943 | 1 | TPA-REF1 | C, Cw, Jkb | Backup: 26 265679 c1, 26 264341 c1 |   |
| 2026-12-14 | 26-1205 | W8127 26 266831 | 1 | BRN-DEPOT | C, Cw | Backup: 26 265679 c1, 26 264341 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 269948 | 1 | TPA-REF1 | Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 270290 | 1 | CLW-DEPOT | Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 270989 | 1 | TPA-REF1 | C, E, K, Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 271625 | 1 | TPA-REF2 | Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 272059 | 1 | TPA-REF1 | C, E, K, Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-15 | 26-1187 | W8127 26 269949 | 1 | TPA-REF1 | C, E, K, Fya, HbS (solubility) | Backup: 26 271711 c1, 26 267726 c1 |   |
| 2026-12-16 | 26-1192 | W8127 26 269596 | 1 | TPA-REF2 | Fya, Fyb | No backup: tell Dennis at once |   |
| 2026-12-16 | 26-1192 | W8127 26 270503 | 1 | TPA-REF1 | Fya, Fyb | No backup: tell Dennis at once |   |
| 2026-12-16 | 26-1192 | W8127 26 271091 | 1 | TPA-REF1 | Fya, Fyb | No backup: tell Dennis at once |   |
| 2026-12-17 | 26-1198 | W8127 26 265612 | 1 | TPA-REF1 | Jka, S | No backup: tell Dennis at once |   |
| 2026-12-17 | 26-1198 | W8127 26 268349 | 1 | TPA-REF1 | Jka, S | No backup: tell Dennis at once |   |
| 2026-12-17 | 26-1198 | W8127 26 267603 | 1 | TPA-REF2 | Jka, S | No backup: tell Dennis at once |   |
| 2026-12-18 | 26-1203 | W8127 26 268323 | 1 | TPA-REF1 | Jsb, C, E, K, HbS (solubility) | No backup: tell Dennis at once |   |
| 2026-12-21 | 26-1199 | W8127 26 264950 | 1 | BRN-DEPOT | Fyb | Backup: 26 270008 c1 |   |
| 2026-12-21 | 26-1199 | W8127 26 269140 | 1 | TPA-REF2 | Fyb, K | Backup: 26 270008 c1 |   |

**Sheet: Call list**

| Call list for Donor Recruitment |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| INTERNAL (SOP-IRL-022 6.2). Donor numbers only. Remove this tab before the file goes to anyone outside the Center. |   |   |   |   |   |   |   |
| All are active, not deferred and past 56 days (whole blood) or 112 days (double red cell), counting donations under every number they have had. |   |   |   |   |   |   |   |
| Give by = three days before transfusion: on 9 Dec, units collected on the 6th were released and units from the 7th were not. |   |   |   |   |   |   |   |
| Request | Call order | Donor number | ABO/Rh | Last gave | Can give from | Give by | Why this donor |
| 26-1191 | 1 | D138396 | O POS | 2024-08-14 | Now | 2026-12-11 | On file as U− (S−s− too). Gave the frozen unit |
| 26-1191 | 2 | D122540 | O POS | 2024-05-09 | Now | 2026-12-11 | S−s− by serology and the array pattern fits U−. Type for U when they come in |
| 26-1191 | 3 | D104149 | B POS | 2025-10-19 | Now | 2026-12-11 | Array pattern fits U−. Never typed for S, s or U. Type all three |
| 26-1191 | 4 | D122510 | B POS | 2026-10-08 | Now | 2026-12-11 | Array pattern fits U−. Never typed for S, s or U. Type all three |
| 26-1202 | 1 | D119876 | O POS | 2026-07-14 | Now | 2026-12-15 | k− by array. Type for k |
| 26-1202 | 2 | D106229 | O POS | 2026-10-20 | 2026-12-15 | 2026-12-15 | k− by array. Type for k. Cannot give before 15 Dec, so no slack at all |
| 26-1203 | 1 | D111501 | B POS | 2026-08-20 | Now | 2026-12-15 | Js(b−) by array, C−E−K− confirmed, HbS negative. Same group as the patient |
| 26-1203 | 2 | D123375 | O POS | 2026-07-06 | Now | 2026-12-15 | Js(b−), C−E−K− by one donation, HbS negative |
| 26-1203 | 3 | D133021 | B POS | 2026-07-02 | Now | 2026-12-15 | Js(b−) but C+. Only if the hospital agrees to drop C−, which was asked as prophylaxis |
| Right type, but do not call for these requests |   |   |   |   |   |   |   |
| 26-1191 |   | D110721 | O POS | 2026-12-03 | 2027-01-28 |   | Gave on 3 Dec (the unit we assigned). |
| 26-1191 |   | D111301 | B POS | 2026-11-24 | 2027-01-19 |   | Gave on 24 Nov (the unit to type for U). |
| 26-1202 |   | D113505 | O NEG | 2026-09-22 | 2027-01-12 |   | Double red cell in September. Good for this patient later. |
| 26-1202 |   | D110011 | O POS | 2026-04-02 |   |   | Permanently deferred. Do not call |
| 26-1203 |   | D116761 | O POS | 2026-09-10 | 2026-12-31 |   | Double red cell in September. |
| 26-1203 |   | D134454 | O POS | 2026-11-28 | 2027-01-23 |   | Gave on 28 Nov (the unit we assigned). |
| 26-1203 |   | D135068 | B POS | 2026-12-02 | 2027-01-27 |   | HbS positive, so not for this patient. |
| 26-1203 |   | D111347 | O POS | 2025-09-26 |   |   | E+, and C unknown. Not suitable for this patient |
| 26-1191 is needed on Monday the 14th, so those donors would have to give on Friday the 11th. Call them only if 266265 does not type U−. |   |   |   |   |   |   |   |

**Sheet: Shelf problems**

| Units to pull, hold or re-date |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| None of these is assigned above, except where noted. Both the search page and this workbook already leave out held and expired units. |   |   |   |   |   |   |   |   |
| Do | DIN | Cont. | ABO/Rh | Inventory status | Where | Use by | Label says | Why |
| Hold for QA | W8127 26 261704 | 2 | A POS | ALLOCATED | BRN-DEPOT | 2026-12-27 | 2026-12-27 | The donor is now permanently deferred for TTI. Already allocated: stop it today |
| Hold for QA | W8127 26 264612 | 1 | A POS | ALLOCATED | BRN-DEPOT | 2027-01-01 | 2027-01-01 | The donor is now permanently deferred for TTI. Already allocated: stop it today |
| Hold for QA | W8127 26 265911 | 1 | O POS | ALLOCATED | TPA-REF1 | 2027-01-04 | 2027-01-04 | The donor is now permanently deferred for TTI. Already allocated: stop it today |
| Hold for QA | W8127 26 259323 | 1 | A POS | AVAILABLE | TPA-REF1 | 2026-12-22 | 2026-12-22 | The donor is now permanently deferred for TTI |
| Hold for QA | W8127 26 260322 | 1 | B POS | AVAILABLE | TPA-REF2 | 2026-12-24 | 2026-12-24 | The donor is now permanently deferred for TTI |
| Hold for QA | W8127 26 261704 | 1 | A POS | AVAILABLE | TPA-REF1 | 2026-12-27 | 2026-12-27 | The donor is now permanently deferred for TTI |
| Hold for QA | W8127 26 262627 | 1 | O POS | AVAILABLE | TPA-REF1 | 2026-12-29 | 2026-12-29 | The donor is now permanently deferred for TTI |
| Hold for QA | W8127 26 262627 | 2 | O POS | AVAILABLE | CLW-DEPOT | 2026-12-29 | 2026-12-29 | The donor is now permanently deferred for TTI |
| Pull | W8127 16 249311 | 1 | O POS | AVAILABLE | FRZ-2 | 2026-10-20 | 2026-10-20 | Frozen unit, expired in October |
| Pull | W8127 26 253113 | 1 | A POS | AVAILABLE | TPA-REF1 | 2026-11-28 | 2026-12-10 | Past 28 days from irradiation |
| Pull | W8127 26 255919 | 1 | B POS | AVAILABLE | TPA-REF1 | 2026-12-04 | 2026-12-15 | Past 28 days from irradiation |
| Pull | W8127 26 253237 | 1 | O POS | AVAILABLE | TPA-REF2 | 2026-12-05 | 2026-12-10 | Past 28 days from irradiation |
| Pull | W8127 26 256132 | 1 | O POS | AVAILABLE | TPA-REF1 | 2026-12-05 | 2026-12-16 | Past 28 days from irradiation |
| Pull | W8127 26 255275 | 1 | A POS | ALLOCATED | BRN-DEPOT | 2026-12-09 | 2026-12-14 | Past 28 days from irradiation |
| Check label | W8127 26 257177 | 1 | A POS | AVAILABLE | TPA-REF1 | 2026-12-10 | 2026-12-18 | 28 days from irradiation (12 Nov) comes before the label date |
| Check label | W8127 26 258257 | 1 | O POS | AVAILABLE | TPA-REF2 | 2026-12-10 | 2026-12-20 | 28 days from irradiation (12 Nov) comes before the label date |
| Check label | W8127 26 259435 | 1 | AB POS | AVAILABLE | BRN-DEPOT | 2026-12-11 | 2026-12-22 | 28 days from irradiation (13 Nov) comes before the label date |
| Check label | W8127 26 258711 | 1 | B POS | AVAILABLE | TPA-REF1 | 2026-12-12 | 2026-12-21 | 28 days from irradiation (14 Nov) comes before the label date |
| Check label | W8127 26 261136 | 1 | O POS | AVAILABLE | TPA-REF1 | 2026-12-16 | 2026-12-26 | 28 days from irradiation (18 Nov) comes before the label date |
| Check label | W8127 26 262198 | 1 | A POS | AVAILABLE | TPA-REF1 | 2026-12-16 | 2026-12-28 | 28 days from irradiation (18 Nov) comes before the label date |
| Check label | W8127 26 259928 | 1 | B POS | AVAILABLE | CLW-DEPOT | 2026-12-17 | 2026-12-23 | 28 days from irradiation (19 Nov) comes before the label date |
| Check label | W8127 26 262341 | 1 | O POS | AVAILABLE | TPA-REF1 | 2026-12-17 | 2026-12-28 | 28 days from irradiation (19 Nov) comes before the label date |
| Check label | W8127 26 262930 | 1 | O POS | AVAILABLE | BRN-DEPOT | 2026-12-17 | 2026-12-29 | 28 days from irradiation (19 Nov) comes before the label date |
| Check label | W8127 26 260161 | 1 | O POS | ALLOCATED | TPA-REF1 | 2026-12-18 | 2026-12-24 | 28 days from irradiation (20 Nov) comes before the label date |
| Check label | W8127 26 261260 | 1 | A POS | AVAILABLE | BRN-DEPOT | 2026-12-18 | 2026-12-26 | 28 days from irradiation (20 Nov) comes before the label date |
| Check label | W8127 26 263389 | 1 | B POS | AVAILABLE | TPA-REF1 | 2026-12-18 | 2026-12-30 | 28 days from irradiation (20 Nov) comes before the label date |
| Check label | W8127 26 262871 | 1 | A NEG | AVAILABLE | TPA-REF2 | 2026-12-21 | 2026-12-29 | 28 days from irradiation (23 Nov) comes before the label date |
| Check label | W8127 26 264950 | 1 | A POS | AVAILABLE | BRN-DEPOT | 2026-12-24 | 2027-01-02 | 28 days from irradiation (26 Nov) comes before the label date. Assigned on 26-1199 |
| Check label | W8127 26 262494 | 1 | AB POS | AVAILABLE | TPA-REF1 | 2026-12-26 | 2026-12-28 | 28 days from irradiation (28 Nov) comes before the label date |
| Check label | W8127 26 267296 | 1 | O POS | ALLOCATED | TPA-REF1 | 2026-12-29 | 2027-01-07 | 28 days from irradiation (1 Dec) comes before the label date |
| Check label | W8127 26 269140 | 1 | A POS | AVAILABLE | TPA-REF2 | 2026-12-29 | 2027-01-10 | 28 days from irradiation (1 Dec) comes before the label date. Assigned on 26-1199 |
| Check label | W8127 26 264996 | 1 | A NEG | AVAILABLE | TPA-REF1 | 2026-12-31 | 2027-01-02 | 28 days from irradiation (3 Dec) comes before the label date |
| Check label | W8127 26 270008 | 1 | A POS | AVAILABLE | TPA-REF2 | 2026-12-31 | 2027-01-12 | 28 days from irradiation (3 Dec) comes before the label date. Backup on 26-1199 |
| Check label | W8127 26 271210 | 1 | A POS | AVAILABLE | TPA-REF1 | 2027-01-01 | 2027-01-14 | 28 days from irradiation (4 Dec) comes before the label date |
| Check label | W8127 26 268817 | 1 | O POS | AVAILABLE | CLW-DEPOT | 2027-01-05 | 2027-01-10 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 269379 | 1 | O POS | AVAILABLE | CLW-DEPOT | 2027-01-05 | 2027-01-11 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 269507 | 1 | A POS | AVAILABLE | TPA-REF1 | 2027-01-05 | 2027-01-11 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 269981 | 1 | O POS | AVAILABLE | TPA-REF1 | 2027-01-05 | 2027-01-12 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 270171 | 1 | O POS | ALLOCATED | TPA-REF1 | 2027-01-05 | 2027-01-12 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 270275 | 1 | O NEG | AVAILABLE | TPA-REF1 | 2027-01-05 | 2027-01-13 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 271126 | 1 | A POS | ALLOCATED | TPA-REF2 | 2027-01-05 | 2027-01-14 | 28 days from irradiation (8 Dec) comes before the label date |
| Check label | W8127 26 271366 | 1 | A POS | AVAILABLE | TPA-REF1 | 2027-01-05 | 2027-01-15 | 28 days from irradiation (8 Dec) comes before the label date |
