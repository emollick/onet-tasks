# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## lims\_snapshot\_20261116.db

[Open the file](inputs/lims_snapshot_20261116.db) · SQLite database, 2.0 MB

**Table: herd** (14 rows)

| herd\_id | herd\_code | herd\_name | town | state | field\_rep |
|---|---|---|---|---|---|
| 1 | H103 | Kettle Hollow Holsteins | Remsen | NY | Sven Medina |
| 2 | H107 | Nine Mile Run Dairy LLC | Westmoreland | NY | Sophia Castro |
| 3 | H108 | Van Alst Brothers Farm | Fort Plain | NY | Jessica Parker |
| 4 | H112 | Paris Hill Jerseys | Clinton | NY | Sophia Castro |
| 5 | H114 | Cold Brook Meadows | Newport | NY | Sven Medina |
| 6 | H119 | Steuben View Dairy | Holland Patent | NY | Sven Medina |
| 7 | H121 | Tibbitts &amp; Daughters | Little Falls | NY | Jessica Parker |
| 8 | H126 | Oneida Flats Farm | Vernon Center | NY | Sophia Castro |
| 9 | H130 | Starkville Swiss | Fort Plain | NY | Jessica Parker |
| 10 | H133 | Black River Bend Dairy | Boonville | NY | Sven Medina |
| 11 | H137 | Canajoharie Creek Farms | Canajoharie | NY | Jessica Parker |
| 12 | H141 | Waterville Ridge Dairy | Waterville | NY | Sophia Castro |
| 13 | H144 | Schuyler Lake Farm | Richfield Springs | NY | Jessica Parker |
| 14 | H146 | Trenton Falls Dairy | Barneveld | NY | Sven Medina |

**Table: herd\_program** (26 rows)

| herd\_id | program\_code | start\_date | end\_date |
|---|---|---|---|
| 1 | MATE | 2019-04-01 |   |
| 1 | GENO | 2019-04-01 |   |
| 2 | MATE | 2020-01-01 |   |
| 2 | GENO | 2019-09-01 |   |
| 3 | MATE | 2019-04-01 | 2022-12-31 |
| 3 | MATE | 2024-03-01 |   |
| 3 | GENO | 2019-04-01 |   |
| 4 | MATE | 2021-06-01 |   |
| 4 | GENO | 2020-02-01 |   |
| 5 | MATE | 2022-01-01 |   |
| 5 | GENO | 2021-10-01 |   |
| 6 | MATE | 2020-07-01 |   |
| 6 | GENO | 2020-07-01 |   |
| 7 | MATE | 2023-05-01 | 2026-12-31 |
| 7 | GENO | 2021-05-01 |   |

… (11 more rows in the original file)

**Table: sire** (133 rows)

| sire\_id | sire\_name | breed\_code |
|---|---|---|
| 1 | KESTREL GARRISON | HO |
| 2 | KESTREL HARBOR | HO |
| 3 | NORTHGATE GARRISON | HO |
| 4 | FENWICK COBALT | HO |
| 5 | CORVANE QUARRY | HO |
| 6 | RIDGELINE HALCYON | HO |
| 7 | RIDGELINE JASPER | JE |
| 8 | HAVERLY JASPER | JE |
| 9 | TANNERBY SUMMIT | BS |
| 10 | KESTREL SUMMIT | HO |
| 11 | LARKMEADOW BEACON | HO |
| 12 | MAPLEDELL WALNUT | HO |
| 13 | CRESTLYN STERLING | HO |
| 14 | HAVERLY COBALT | HO |
| 15 | HAVERLY FLINT | HO |

… (118 more rows in the original file)

**Table: sire\_naab** (179 rows)

| naab\_code | sire\_id | semen\_type |
|---|---|---|
| 097HO11128 | 1 | CONV |
| 091HO11164 | 2 | CONV |
| 091HO18858 | 3 | CONV |
| 091HO17970 | 4 | CONV |
| 083HO10557 | 5 | CONV |
| 083HO12181 | 6 | CONV |
| 097JE01721 | 7 | CONV |
| 097JE04756 | 8 | CONV |
| 097BS03655 | 9 | CONV |
| 091HO12217 | 10 | CONV |
| 091HO10991 | 11 | CONV |
| 097HO13914 | 12 | CONV |
| 091HO10154 | 13 | CONV |
| 091HO12041 | 14 | CONV |
| 091HO12066 | 15 | CONV |

… (164 more rows in the original file)

**Table: animal** (4,444 rows)

| animal\_id | herd\_id | official\_id | ear\_tag | barn\_name | breed\_code | sex | birth\_date | sire\_id | dam\_id | status\_code | status\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10001 | 13 | 840003234733707 | 201 | Delia | HO | F | 2015-01-01 |   |   | S | 2024-09-26 |
| 10002 | 2 | 840003216522115 | 1001 | Dot | HO | F | 2015-01-02 |   |   | S | 2026-04-05 |
| 10003 | 8 | 840003210039787 | 2 |   | HO | F | 2015-01-07 |   |   | S | 2023-03-01 |
| 10004 | 9 | 840003291554532 | 2 | Sage | BS | F | 2015-01-08 |   |   | S | 2021-01-28 |
| 10005 | 1 | 840003289325364 | 201 |   | HO | F | 2015-01-10 |   |   | S | 2024-12-07 |
| 10006 | 1 | 840003289325367 | 202 | Sassy | HO | F | 2015-01-12 |   |   | D | 2022-12-20 |
| 10007 | 13 | 840003234733715 | 202 |   | HO | F | 2015-01-12 |   |   | D | 2023-04-03 |
| 10008 | 9 | 840003291554540 | 4 | Sadie | BS | F | 2015-01-13 |   |   | S | 2023-08-16 |
| 10009 | 10 | 840003249450077 | 3002 |   | HO | F | 2015-01-17 |   |   | S | 2020-10-11 |
| 10010 | 9 | 840003291554544 | 5 | Edie | BS | F | 2015-01-19 |   |   | D | 2026-10-15 |
| 10011 | 8 | 840003210039791 | 3 |   | HO | F | 2015-01-23 |   |   | S | 2021-06-14 |
| 10012 | 10 | 840003249450083 | 3003 |   | HO | F | 2015-01-26 |   |   | S | 2019-04-16 |
| 10013 | 8 | 840003210039797 | 4 | Greta | HO | F | 2015-01-27 |   |   | S | 2024-06-06 |
| 10014 | 9 | 840003291554547 | 7 | Marge | BS | F | 2015-01-27 |   |   | D | 2020-08-31 |
| 10015 | 4 | 840003213159786 | 201 | Faith | JE | F | 2015-01-29 |   |   | S | 2024-12-29 |

… (4,429 more rows in the original file)

**Table: condition** (17 rows)

| condition\_id | condition\_code | condition\_name | category | omia\_id | on\_review | sort\_order |
|---|---|---|---|---|---|---|
| 1 | HH1 | Holstein haplotype 1 (embryonic loss) | RECESSIVE | 000001-9913 | 1 | 10 |
| 2 | HH3 | Holstein haplotype 3 (embryonic loss) | RECESSIVE | 001824-9913 | 1 | 20 |
| 3 | HH4 | Holstein haplotype 4 (embryonic loss) | RECESSIVE | 001826-9913 | 1 | 30 |
| 4 | HH5 | Holstein haplotype 5 (embryonic loss) | RECESSIVE | 001941-9913 | 1 | 40 |
| 5 | HH6 | Holstein haplotype 6 (embryonic loss) | RECESSIVE | 002149-9913 | 1 | 50 |
| 6 | HCD | Cholesterol deficiency | RECESSIVE | 001965-9913 | 1 | 60 |
| 7 | BY | Brachyspina | RECESSIVE | 000151-9913 | 1 | 70 |
| 8 | CVM | Complex vertebral malformation | RECESSIVE | 001340-9913 | 1 | 80 |
| 9 | BLAD | Bovine leukocyte adhesion deficiency | RECESSIVE | 000595-9913 | 1 | 90 |
| 10 | JH1 | Jersey haplotype 1 (embryonic loss) | RECESSIVE | 001697-9913 | 1 | 100 |
| 11 | BH2 | Brown Swiss haplotype 2 (perinatal loss) | RECESSIVE | 001939-9913 | 1 | 110 |
| 12 | DUMPS | Deficiency of uridine monophosphate synthase | RECESSIVE | 000262-9913 | 0 | 120 |
| 13 | WVR | Weaver (bovine progressive degenerative myeloencephalopathy) | RECESSIVE | 000827-9913 | 0 | 130 |
| 14 | HH7 | Holstein haplotype 7 (embryonic loss) | RECESSIVE |   | 0 | 140 |
| 15 | BCN | Beta-casein A1/A2 | TRAIT |   | 0 | 150 |

… (2 more rows in the original file)

**Table: marker** (17 rows)

| marker\_id | marker\_name | condition\_id | gene | chromosome | other\_allele | target\_allele |
|---|---|---|---|---|---|---|
| 1 | HH1\_APAF1 | 1 | APAF1 | 5 | C | T |
| 2 | HH3\_SMC2 | 2 | SMC2 | 8 | T | C |
| 3 | HH4\_GART | 3 | GART | 1 | A | C |
| 4 | HH5\_TFB1M\_del | 4 | TFB1M | 9 | I | D |
| 5 | HH6\_SDE2 | 5 | SDE2 | 16 | A | G |
| 6 | HCD\_APOB\_ins | 6 | APOB | 11 | D | I |
| 7 | BY\_FANCI\_del | 7 | FANCI | 21 | I | D |
| 8 | CVM\_SLC35A3\_F | 8 | SLC35A3 | 3 | G | T |
| 9 | CVM\_SLC35A3\_R | 8 | SLC35A3 | 3 | C | A |
| 10 | BLAD\_ITGB2 | 9 | ITGB2 | 1 | A | G |
| 11 | JH1\_CWC15 | 10 | CWC15 | 15 | C | T |
| 12 | BH2\_TUBD1 | 11 | TUBD1 | 19 | T | C |
| 13 | DUMPS\_UMPS | 12 | UMPS | 1 | C | T |
| 14 | WVR\_PNPLA8 | 13 | PNPLA8 | 4 | G | A |
| 15 | CSN2\_A2 | 15 | CSN2 | 6 | A | C |

… (2 more rows in the original file)

**Table: sire\_condition** (919 rows)

| sire\_id | condition\_id | result\_code | published\_date |
|---|---|---|---|
| 1 | 1 | F | 2013-08-06 |
| 1 | 2 | F | 2013-08-11 |
| 1 | 3 | F | 2013-12-04 |
| 1 | 4 | F | 2013-04-08 |
| 1 | 6 | F | 2013-12-04 |
| 1 | 7 | F | 2013-12-05 |
| 1 | 8 | F | 2013-12-07 |
| 1 | 9 | F | 2013-12-08 |
| 1 | 12 | F | 2013-08-10 |
| 2 | 1 | F | 2013-04-04 |
| 2 | 2 | F | 2013-12-09 |
| 2 | 3 | F | 2013-04-09 |
| 2 | 4 | F | 2013-04-02 |
| 2 | 6 | F | 2013-08-03 |
| 2 | 7 | F | 2013-12-08 |

… (904 more rows in the original file)

**Table: chip** (3 rows)

| chip\_id | chip\_name | first\_used | last\_used |
|---|---|---|---|
| 2 | DR-LD v2 | 2019-04-01 | 2022-02-28 |
| 3 | DR-LD v3 | 2022-03-01 | 2025-01-31 |
| 4 | DR-LD v4 | 2025-02-01 |   |

**Table: sample** (3,845 rows)

| sample\_id | barcode | animal\_id | sample\_type | collected\_date | received\_date | status\_code |
|---|---|---|---|---|---|---|
| 1 | DR19-00001 | 10816 | TSU | 2019-04-01 | 2019-04-04 | L |
| 2 | DR19-00002 | 11090 | TSU | 2019-04-01 | 2019-04-04 | L |
| 3 | DR19-00003 | 10613 | TSU | 2019-04-02 | 2019-04-05 | L |
| 4 | DR19-00004 | 10418 | TSU | 2019-04-04 | 2019-04-08 | L |
| 5 | DR19-00005 | 10449 | TSU | 2019-04-01 | 2019-04-08 | L |
| 6 | DR19-00006 | 10708 | TSU | 2019-04-04 | 2019-04-08 | L |
| 7 | DR19-00007 | 10974 | HAIR | 2019-04-05 | 2019-04-08 | L |
| 8 | DR19-00008 | 10991 | TSU | 2019-04-04 | 2019-04-08 | L |
| 9 | DR19-00009 | 10037 | TSU | 2019-04-07 | 2019-04-10 | L |
| 10 | DR19-00010 | 10276 | TSU | 2019-04-02 | 2019-04-10 | L |
| 11 | DR19-00011 | 10697 | TSU | 2019-04-03 | 2019-04-10 | L |
| 12 | DR19-00012 | 11111 | TSU | 2019-04-07 | 2019-04-10 | L |
| 13 | DR19-00013 | 10081 | TSU | 2019-04-03 | 2019-04-11 | L |
| 14 | DR19-00014 | 10410 | TSU | 2019-04-05 | 2019-04-11 | L |
| 15 | DR19-00015 | 10612 | TSU | 2019-04-03 | 2019-04-11 | L |

… (3,830 more rows in the original file)

**Table: genotype\_run** (3,785 rows)

| run\_id | sample\_id | chip\_id | run\_at | call\_rate | qc\_code |
|---|---|---|---|---|---|
| 20001 | 2 | 2 | 2019-04-16 13:11 | 0.9899 | P |
| 20002 | 5 | 2 | 2019-04-16 13:12 | 0.8344 | F |
| 20003 | 10 | 2 | 2019-04-16 13:13 | 0.9909 | P |
| 20004 | 1 | 2 | 2019-04-18 13:11 | 0.9894 | P |
| 20005 | 4 | 2 | 2019-04-18 13:12 | 0.9816 | P |
| 20006 | 6 | 2 | 2019-04-18 13:13 | 0.9807 | P |
| 20007 | 9 | 2 | 2019-04-18 13:14 | 0.9909 | P |
| 20008 | 13 | 2 | 2019-04-18 13:15 | 0.9986 | P |
| 20009 | 14 | 2 | 2019-04-18 13:16 | 0.9783 | P |
| 20010 | 3 | 2 | 2019-04-23 13:11 | 0.9948 | P |
| 20011 | 5 | 2 | 2019-04-23 13:12 | 0.9886 | P |
| 20012 | 7 | 2 | 2019-04-23 13:13 | 0.9979 | P |
| 20013 | 8 | 2 | 2019-04-23 13:14 | 0.9809 | H |
| 20014 | 11 | 2 | 2019-04-23 13:15 | 0.9891 | P |
| 20015 | 12 | 2 | 2019-04-23 13:16 | 0.9851 | P |

… (3,770 more rows in the original file)

**Table: genotype\_call** (52,975 rows)

| run\_id | marker\_id | allele1 | allele2 |
|---|---|---|---|
| 20001 | 1 | C | C |
| 20001 | 2 | T | T |
| 20001 | 3 | A | A |
| 20001 | 4 | D | I |
| 20001 | 7 | I | I |
| 20001 | 8 | G | G |
| 20001 | 10 | A | A |
| 20001 | 11 | C | C |
| 20001 | 12 | T | T |
| 20001 | 13 | C | C |
| 20001 | 15 | A | A |
| 20002 | 1 | C | C |
| 20002 | 2 | T | T |
| 20002 | 3 | - | - |
| 20002 | 4 | I | I |

… (52,960 more rows in the original file)

**Table: service** (4,239 rows)

| service\_id | animal\_id | service\_date | service\_type | naab\_code | sire\_animal\_id |
|---|---|---|---|---|---|
| 50001 | 10885 | 2025-07-01 | AI | 591HO13614 |   |
| 50002 | 11143 | 2025-07-01 | NS |   | 12494 |
| 50003 | 11495 | 2025-07-01 | AI | 91HO11653 |   |
| 50004 | 12078 | 2025-07-01 | AI | 091AN02866 |   |
| 50005 | 12097 | 2025-07-01 | AI | 091AN02866 |   |
| 50006 | 12571 | 2025-07-01 | AI | 091AN02866 |   |
| 50007 | 12939 | 2025-07-01 | AI | 091HO12476 |   |
| 50008 | 13036 | 2025-07-01 | AI | 597JE03021 |   |
| 50009 | 13063 | 2025-07-01 | AI | 591HO11805 |   |
| 50010 | 13083 | 2025-07-01 | AI | 591HO13614 |   |
| 50011 | 10846 | 2025-07-02 | AI | 091AN02866 |   |
| 50012 | 12273 | 2025-07-02 | AI | 97HO13743 |   |
| 50013 | 12888 | 2025-07-02 | AI | 591HO18490 |   |
| 50014 | 12937 | 2025-07-02 | NS |   | 12619 |
| 50015 | 13032 | 2025-07-02 | AI | 591HO13227 |   |

… (4,224 more rows in the original file)

**Table: preg\_check** (4,098 rows)

| check\_id | animal\_id | check\_date | result\_code |
|---|---|---|---|
| 70001 | 12063 | 2025-07-01 | P |
| 70002 | 12083 | 2025-07-01 | O |
| 70003 | 12532 | 2025-07-01 | P |
| 70004 | 12539 | 2025-07-01 | P |
| 70005 | 12583 | 2025-07-01 | O |
| 70006 | 12954 | 2025-07-01 | P |
| 70007 | 13012 | 2025-07-01 | P |
| 70008 | 11991 | 2025-07-02 | P |
| 70009 | 12562 | 2025-07-02 | P |
| 70010 | 13051 | 2025-07-02 | P |
| 70011 | 11590 | 2025-07-03 | O |
| 70012 | 11697 | 2025-07-03 | P |
| 70013 | 12547 | 2025-07-03 | R |
| 70014 | 12634 | 2025-07-03 | O |
| 70015 | 12949 | 2025-07-03 | P |

… (4,083 more rows in the original file)

## lims\_snapshot\_data\_dictionary.pdf

[Open the file](inputs/lims_snapshot_data_dictionary.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
Page 1
LIMS snapshot data dictionary
Deerfield Ridge Genetics Cooperative, Data Management. Revised September 14, 2026. Maintained by Dennis Warren.
The snapshot is a SQLite 3 copy of the lab database, written nightly at 23:30 to
lims_snapshot_YYYYMMDD.db; the date in the name is the morning it is ready for use. Treat it as read-only,
since other jobs read the same file. Dates are text in YYYY-MM-DD form unless noted.
herd
One row per member herd.
Column
Type
Notes
herd_id
INTEGER
Key
herd_code
TEXT
Herd code used on paperwork, e.g. H112
herd_name
TEXT
town
TEXT
state
TEXT
field_rep
TEXT
Assigned field representative
herd_program
Program enrollments. A herd can leave and rejoin, which gives it a second row.
Column
Type
Notes
herd_id
INTEGER
References herd
program_code
TEXT
MATE = mating program; GENO = genomic testing
start_date
TEXT
First day enrolled
end_date
TEXT
Last day enrolled; null = no end date
animal
All animals on file, including ones that have left.
Column
Type
Notes
animal_id
INTEGER
Key
herd_id
INTEGER
Current herd, or last herd if gone. References herd
official_id
TEXT
15-digit 840 number, stored as text
ear_tag
TEXT
Herd tag number, stored as text
barn_name
TEXT
Often blank
breed_code
TEXT
HO Holstein, JE Jersey, BS Brown Swiss, XX crossbred
sex
TEXT
F / M
birth_date
TEXT
sire_id
INTEGER
AI sire, if known and on file (herd-bull calves are null). References sire
dam_id
INTEGER
animal_id of dam, if on file. References animal
status_code
TEXT
A = active in herd; R = at heifer raiser, still owned by the herd; S = sold; D = died
status_date
TEXT
Date the current status took effect

--- page 2 of 4 ---
Page 2
condition
Genetic conditions and traits we report.
Column
Type
Notes
condition_id
INTEGER
Key
condition_code
TEXT
Short code, e.g. HH1
condition_name
TEXT
category
TEXT
RECESSIVE or TRAIT
omia_id
TEXT
OMIA reference, where recorded
on_review
INTEGER
1 = included in mating review; 0 = not
sort_order
INTEGER
Display order
marker
Assay markers on our chips. A condition can have more than one marker: CVM was redesigned to the opposite strand for v4.
Column
Type
Notes
marker_id
INTEGER
Key
marker_name
TEXT
condition_id
INTEGER
References condition
gene
TEXT
chromosome
TEXT
Bovine chromosome
other_allele
TEXT
Non-target allele as this marker reads it
target_allele
TEXT
Allele being tested for (the risk allele for recessives), as this marker reads it. I/D =
insertion/deletion
chip
Genotyping chip versions.
Column
Type
Notes
chip_id
INTEGER
Key
chip_name
TEXT
first_used
TEXT
last_used
TEXT
Null = current
sample
Samples received by the lab.
Column
Type
Notes
sample_id
INTEGER
Key
barcode
TEXT
Tube or card label
animal_id
INTEGER
References animal
sample_type
TEXT
TSU = tissue sampling unit; HAIR; BLOOD
collected_date
TEXT
received_date
TEXT
status_code
TEXT
Q = in queue, not yet run; L = loaded and run; X = rejected at receiving

--- page 3 of 4 ---
Page 3
genotype_run
One row each time a sample is run. A sample can be rerun.
Column
Type
Notes
run_id
INTEGER
Key
sample_id
INTEGER
References sample
chip_id
INTEGER
References chip
run_at
TEXT
Date and time, YYYY-MM-DD HH:MM
call_rate
REAL
0 to 1
qc_code
TEXT
P = passed; F = failed; H = on hold, parentage or ID conflict
genotype_call
Calls by run and marker. Calls are loaded for every run, whatever the QC code.
Column
Type
Notes
run_id
INTEGER
References genotype_run
marker_id
INTEGER
References marker
allele1
TEXT
A, C, G, T, I or D; - = no call
allele2
TEXT
Same. Allele order has no meaning
sire
AI sires.
Column
Type
Notes
sire_id
INTEGER
Key
sire_name
TEXT
breed_code
TEXT
As animal, plus AN Angus
sire_naab
NAAB codes for each sire. Sexed semen is sold under its own stud code, so one bull can have two codes.
Column
Type
Notes
naab_code
TEXT
Full code: three-digit stud, breed, five-digit bull number, e.g. 091HO11065
sire_id
INTEGER
References sire
semen_type
TEXT
CONV or SEXED
sire_condition
Published condition results for AI sires.
Column
Type
Notes
sire_id
INTEGER
References sire
condition_id
INTEGER
References condition
result_code
TEXT
F = tested free; C = carrier. No row = no published result
published_date
TEXT

--- page 4 of 4 ---
Page 4
service
Breedings from the herd software feed, from July 1, 2025.
Column
Type
Notes
service_id
INTEGER
Key
animal_id
INTEGER
Female served. References animal
service_date
TEXT
service_type
TEXT
AI = artificial insemination; NS = natural service; ET = embryo transfer
naab_code
TEXT
As sent by the herd’s software; some packages drop the leading zero of the stud code.
For ET, the sire of the embryo. Null for NS
sire_animal_id
INTEGER
Herd bull’s animal_id for NS; otherwise null. References animal
preg_check
Pregnancy checks from the same feed. Checks are linked to the animal, not to a service.
Column
Type
Notes
check_id
INTEGER
Key
animal_id
INTEGER
References animal
check_date
TEXT
result_code
TEXT
P = pregnant; O = open; R = recheck
```

## mating\_review\_2026-10-19\_H121.xlsx

[Open the file](inputs/mating_review_2026-10-19_H121.xlsx) · Excel workbook, 9 KB

**Sheet: Carriers**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Breed | Birth date | Age (mo) | Condition | Genotype | Result | Run date | Chip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H121 | Tibbitts &amp; Daughters | 1143 | Gemma | 840003248217059 | HO | 2023-06-11 | 40 | HH3 | C/T | Carrier | 2023-07-13 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1144 | Callie | 840003248217066 | HO | 2023-06-12 | 40 | HH1 | C/T | Carrier | 2023-07-18 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1144 | Callie | 840003248217066 | HO | 2023-06-12 | 40 | HH5 | I/D | Carrier | 2023-07-18 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1145 |   | 840003248217069 | HO | 2023-06-15 | 40 | HH5 | D/I | Carrier | 2023-08-24 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1156 | Pippa | 840003248217105 | HO | 2023-10-09 | 36 | HCD | D/I | Carrier | 2023-12-19 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1158 | Abby | 840003248217108 | HO | 2023-12-16 | 34 | BY | D/I | Carrier | 2026-03-10 | DR-LD v4 |
| H121 | Tibbitts &amp; Daughters | 1164 | Sassy | 840003248217139 | HO | 2024-03-22 | 30 | HH3 | C/T | Carrier | 2024-05-02 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1166 | Tilly | 840003248217144 | HO | 2024-04-21 | 29 | HH1 | C/T | Carrier | 2024-05-21 | DR-LD v3 |
| H121 | Tibbitts &amp; Daughters | 1185 | Hazel | 840003248217226 | HO | 2025-03-08 | 19 | HH3 | C/T | Carrier | 2025-04-10 | DR-LD v4 |
| H121 | Tibbitts &amp; Daughters | 1197 | Shelby | 840003248217283 | HO | 2025-06-24 | 15 | HH5 | D/I | Carrier | 2025-08-26 | DR-LD v4 |
| H121 | Tibbitts &amp; Daughters | 1209 |   | 840003248217332 | HO | 2025-11-01 | 11 | BY | D/I | Carrier | 2025-12-09 | DR-LD v4 |

**Sheet: At-risk services**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Condition | Service date | Days since | Type | Bull code | Bull name | Preg status | Due date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H121 | Tibbitts &amp; Daughters | 1145 |   | 840003248217069 | HH5 | 2026-10-17 | 2 | AI | 091HO13227 | RIDGELINE WALNUT | Not confirmed | 2027-07-24 |
| H121 | Tibbitts &amp; Daughters | 1197 | Shelby | 840003248217283 | HH5 | 2026-09-17 | 32 | AI | 591HO13227 | RIDGELINE WALNUT | Not confirmed | 2027-06-24 |

**Sheet: Needs sample**

| Herd code | Herd name | Ear tag | Barn name | Official ID | Breed | Birth date | Age (mo) | Reason | Last barcode | Last received |
|---|---|---|---|---|---|---|---|---|---|---|
| H121 | Tibbitts &amp; Daughters | 1004 | Cinder | 840003248216489 | HO | 2015-06-13 | 136 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1008 | Lena | 840003248216496 | HO | 2015-08-08 | 134 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1073 |   | 840003248216767 | HO | 2020-03-19 | 79 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1097 | Nutmeg | 840003248216859 | HO | 2021-04-17 | 66 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1132 | Tansy | 840003248217007 | HO | 2022-11-21 | 46 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1165 | Marge | 840003248217140 | HO | 2024-04-16 | 30 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1178 | Honey | 840003248217188 | HO | 2024-10-21 | 23 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1183 | Olive | 840003248217214 | HO | 2025-02-13 | 20 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1189 | Patsy | 840003248217243 | BS | 2025-04-24 | 17 | Never sampled |   |   |
| H121 | Tibbitts &amp; Daughters | 1205 |   | 840003248217318 | HO | 2025-08-17 | 14 | Never sampled |   |   |

## mating\_review\_notes.docx

[Open the file](inputs/mating_review_notes.docx) · Word document, 38 KB

#### Monthly mating review: what the pull needs to do

Astrid Grant, Genetics \| November 13, 2026

The field reps take this to the herds each month. It replaces the lists Linh has been putting together one herd at a time. Column names and order for all three tabs are in her October workbook for H121; keep those.

##### Who is in it

- Herds enrolled in the mating program (MATE) on the as-of date. GENO-only herds are not included.

- Females still in the herd. That means active, and also the ones away at the heifer raiser, since those are the heifers about to be bred.

- The as-of date sets the enrollment check, the ages and the service window. I don’t need it to rebuild what the database looked like on some past date; use whatever is in the snapshot.

##### Which genotype to use

- Only runs that passed QC. Failed runs have calls loaded too, so please leave those out. Runs on ID hold may not even be the right animal, so leave them out until the lab releases them.

- If an animal has been run more than once, take each condition from her most recent passed run that has a call for it. If the newest run is a no-call for HH5, go back to the one before.

- One copy of the risk allele = Carrier, two copies = Affected.

- If she has no call for a condition on any passed run, leave that condition off. The v2 chip didn’t have HCD or HH6 and we know about that.

- Conditions are whatever is switched on for review in the condition table. HH7 will be switched on in January when its marker is loaded, and I’d like that to need no change to the script.

##### Tab 1: Carriers

Females 11 months or older (completed months) that are Carrier or Affected. One row per animal per condition.

##### Tab 2: At-risk services

Pregnancies, or possible pregnancies, where the dam and the service bull both carry the same condition. One row per service per condition.

- Look at each female’s most recent service only, whatever type it was. Anything earlier didn’t take. Include it if it falls within 120 days of the as-of date (day 120 counts).

- If that service is an embryo transfer, leave her out. The recipient isn’t the genetic dam, and we review donor matings separately.

- If her latest preg check since that service is open, leave her out. If the latest is pregnant, show “Pregnant”. If it’s a recheck or there isn’t one yet, show “Not confirmed”.

- AI bulls: use the published results in sire_condition. Herd bulls: use our own genotype, same rules as for the cows. For a herd bull put his official ID under Bull code and his barn name under Bull name.

- Show AI bull codes in the full form (three-digit stud code). Due date is service date plus 280 days.

- Some new bulls aren’t in our sire tables yet. Have the script print any AI bull code it can’t find that was used on these females in the 120-day window, so Linh can load the bull. All services in the window, not just the latest ones.

##### Tab 3: Needs sample

Females 11 months or older with no passed run at all. The reason comes from her latest sample by received date, and from the latest run if that sample was run more than once:

| Reason        | When                                                              |
|---------------|-------------------------------------------------------------------|
| Never sampled | No sample on file                                                 |
| In lab        | Latest sample is in the queue and hasn’t been run                 |
| Resample      | Latest sample was rejected, or its run failed                     |
| ID hold       | Latest run is on hold for an ID conflict (the rep checks the tag) |

Sort every tab by herd code, then ear tag in number order. On tabs 1 and 2, where an animal has more than one condition, use the sort order in the condition table.
