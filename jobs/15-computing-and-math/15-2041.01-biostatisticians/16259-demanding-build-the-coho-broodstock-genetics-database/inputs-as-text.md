# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_KPS-DS-07\_data\_delivery\_specification.pdf

[Open the file](inputs/01_KPS-DS-07_data_delivery_specification.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kasilof Parentage Services LLC
Data Delivery Specification KPS-DS-07, revision 3
Client: Turnagain Regional Aquaculture Association (TARAA), Anchorage. Project: parent-based assignment of
coho returns to Tincan Creek Hatchery, 2026 onward. Prepared by Emeka Gilbert, 9 July 2026.
1. Purpose
KPS will hold the TARAA broodstock as the candidate-parent file and assign returning adults to parent pairs by
exclusion. Every adult sampled at the Tincan Creek rack from October 2026 will be compared with every
released parent of a possible brood year. We read the delivery by program. We do not see the bench or the
spawning table, and we have no means of telling a good record from a bad one after it reaches us.
2. Form of delivery
One SQLite 3 database file. Internal table design is the client's own affair. KPS reads only the four views in
section 4, which must exist under these names with these columns in this order.
3. Rules
3.1 Individuals. An individual is one animal, not one fish number. Where an animal carries more than one fish
number, individual_id is the first number issued to it. Dams and sires are given by individual_id.
3.2 Loci and alleles. Locus names are those of the Palouse v2 panel. Alleles are bases, in the orientation and
coding of the Palouse v2 panel, whichever laboratory produced the call. allele1 is the alphabetically lower of
the two. Loci that are not on the v2 panel are not delivered.
3.3 One row per call. v_genotype has one row per individual and locus. Where there is no call there is no row.
We do not accept missing-value codes.
3.4 Call rate. A well in which fewer than 80% of the nuclear loci run were called contributes nothing to
v_genotype.
3.5 Repeat typing. Where an individual has usable calls from more than one well, matching calls are reported
once. If they differ at a locus, that locus is omitted for that individual.
3.6 Suitability. v_genotype carries only loci suitable for exclusion of parent pairs under two-parent Mendelian
inheritance.
3.7 Attribution. Release only genotypes that TARAA is prepared to attribute to that animal, and only alleles
whose orientation TARAA is prepared to state. A missing parent costs us one family. A wrong parent costs us
the assignments of other families as well.
3.8 Status. An individual with no released genotype stays in v_fish. Its status is HELD if a sample was run and
NOT TYPED if none was.
4. Views
View
Columns, in order
Notes
v_fish
individual_id, fish_numbers, return_year,
first_spawn_date, phenotypic_sex,
genetic_sex, total_age, brood_year,
length_mm, length_type, genotype_status,
hold_reason
One row per individual. fish_numbers comma-separated.
first_spawn_date is the Alaska calendar date,
YYYY-MM-DD. phenotypic_sex F or M. genetic_sex XX, XY
or null, from usable wells. total_age in years from fertilization
to return. brood_year is the year the fish's own parents
spawned; null if it cannot be determined. length_type MEF or
FL; length as first measured. genotype_status RELEASED,
HELD or NOT TYPED.

--- page 2 of 2 ---
v_locus
locus, v1_assay, allele_a, allele_b,
marker_class, released, note
One row per v2 locus. marker_class NUCLEAR,
MITOCHONDRIAL or SEX. released Y or N.
v_genotype
individual_id, locus, allele1, allele2
Released genotypes only.
v_cross
cross_id, spawn_date, dam_id, sire_id,
eggs_taken, both_released
One row per cross card. both_released Y or N.
5. Updates
Each December the client adds the season's fish, crosses and laboratory results and sends KPS the same file.
A correction to an earlier season is to be made in the database, so that the next delivery carries it. If KPS
queries a genotype, TARAA will be asked for the laboratory's original call and for the reason the delivered
value differs from it.
```

## 02\_SOP-HB-04\_numbering\_sampling\_plates.docx

[Open the file](inputs/02_SOP-HB-04_numbering_sampling_plates.docx) · Word document, 37 KB

**Turnagain Regional Aquaculture Association**

#### SOP-HB-04 Broodstock numbering, sampling and plate loading

Tincan Creek Hatchery, coho. Revision 6, 2 September 2024. Written by W. Pruitt. Approved by E. Bergstrom.

##### 1. Fish numbers

Every fish that comes to the table gets the next number in the season series, TCyy-nnn, starting at 001 each fall. The 2021 log was kept with the last three digits only.

The number goes on the clip vial, the scale card and the cross card. Numbers are never reissued.

##### 2. At the table

Sex is recorded by what the fish gives: eggs or milt. Fish that give neither are not numbered.

Males may be partially stripped and put back in the raceway if milt is short. A fish handled again is numbered as it comes to the table. Crew should look for an opercle punch, but the punch closes over within days and is easy to miss in low light.

Log the time the fish comes to the table. Through 2023 this was written from the wall clock. Since 2024 the tablet stamps it.

Through 2023 length was mid-eye to fork on the old cradle. The boards bought for 2024 measure snout to fork.

##### 3. Scales

Two preferred-area scales per fish. Kachemak Molecular read the cards through 2023. They are now read in house by a reader on the seasonal crew. Enter the age exactly as the reader reports it. Enter regenerated scales as reported too.

##### 4. Crosses

One cross card per female and male pairing. Eggs from one female may be split between two males. Green eggs are by volume at the time of the take. Eggs that are not viable are discarded and no card is made.

##### 5. Fin clips

Two clips per fish into ethanol. One is shipped after the season. The second goes to the archive freezer in Anchorage and is kept for ten years. Fish marked "no clip" in the log have neither.

##### 6. Loading plates

Load in fish-number order down the columns: A1 to H1, then A2 to H2, and so on. A full plate has 94 fish.

Position G12 takes the reference extract, REF. This is one large extraction made from a single male in 2018 and divided into aliquots. The same extract goes on every plate to every laboratory. Position H12 takes water, NTC.

On a part-filled plate, mark unused wells EMPTY. G12 and H12 do not move.

Send the plate map with the plate. Laboratories report by well.

##### 7. Records

Laboratory files are kept as received.

## 03\_spawn\_log\_2019-2023.xlsx

[Open the file](inputs/03_spawn_log_2019-2023.xlsx) · Excel workbook, 45 KB

**Sheet: 2019**

| Tincan Creek Hatchery - coho broodstock spawn log 2019 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table lead: E. Bergstrom    Scales read by Kachemak Molecular |   |   |   |   |   |   |   |
| Fish # | Date | Time | Sex | Age (G-R) | MEF (mm) | Clip? | Remarks |
| TC19-001 | 2019-10-13 | 10:39 | F | 32 | 601 | Y | small eggs |
| TC19-002 | 2019-10-13 | 11:15 | F | 32 | 570 | Y |   |
| TC19-003 | 2019-10-13 | 11:57 | F | 32 | 561 | Y |   |
| TC19-004 | 2019-10-13 | 13:25 | M | 32 | 601 | Y |   |
| TC19-005 | 2019-10-13 | 13:49 | M | 32 | 572 | Y |   |
| TC19-006 | 2019-10-13 | 13:56 | F | 32 | 584 | Y |   |
| TC19-007 | 2019-10-13 | 14:00 | F | 32 | 555 | Y |   |
| TC19-008 | 2019-10-13 | 14:35 | F | 43 | 591 | Y |   |
| TC19-009 | 2019-10-13 | 16:38 | F | 32 | 596 | Y | eggs good |
| TC19-010 | 2019-10-13 | 17:05 | M | 22 | 293 | Y | milt good |
| TC19-011 | 2019-10-13 | 17:50 | M | 32 | 524 | Y | milt watery |
| TC19-012 | 2019-10-13 | 18:00 | M | 32 | 591 | Y |   |
| TC19-013 | 2019-10-16 | 08:25 | M | 32 | 554 | Y |   |
| TC19-014 | 2019-10-16 | 08:32 | M | 32 | 562 | Y | milt good |
| TC19-015 | 2019-10-16 | 08:48 | M | 32 | 536 | Y | net mark |
| TC19-016 | 2019-10-16 | 08:48 | M | 32 | 503 | Y | net mark |
| TC19-017 | 2019-10-16 | 08:51 | F | RG | 565 | Y | few loose eggs |
| TC19-018 | 2019-10-16 | 08:59 | F | 32 | 579 | Y |   |
| TC19-019 | 2019-10-16 | 09:19 | M | 32 | 591 | Y |   |
| TC19-020 | 2019-10-16 | 10:38 | M | 43 | 580 | Y |   |
| TC19-021 | 2019-10-16 | 10:45 | F | 32 | 598 | Y | eggs good |
| TC19-022 | 2019-10-16 | 11:33 | M | 54 | 606 | Y |   |
| TC19-023 | 2019-10-16 | 11:49 | F | 32 | 573 | N | small eggs; no clip taken |
| TC19-024 | 2019-10-16 | 11:55 | F | RG | 533 | Y |   |
| TC19-025 | 2019-10-16 | 12:01 | M | 32 | 579 | Y | milt good |
| TC19-026 | 2019-10-16 | 12:09 | F | 32 | 588 | Y |   |
| TC19-027 | 2019-10-16 | 12:16 | F | 32 | 604 | Y | eggs not viable, discarded |
| TC19-028 | 2019-10-16 | 12:46 | M | 32 | 560 | Y |   |
| TC19-029 | 2019-10-16 | 13:25 | F | RG | 555 | Y |   |
| TC19-030 | 2019-10-16 | 13:31 | M | 43 | 584 | Y |   |
| TC19-031 | 2019-10-16 | 13:44 | M | 32 | 596 | Y |   |
| TC19-032 | 2019-10-16 | 14:01 | F | 32 | 613 | Y |   |
| TC19-033 | 2019-10-16 | 14:04 | F | 32 | 566 | Y | few loose eggs |
| TC19-034 | 2019-10-16 | 14:22 | F | 32 | 577 | Y | small eggs |
| TC19-035 | 2019-10-16 | 14:37 | M | 43 | 542 | Y |   |
| TC19-036 | 2019-10-16 | 14:37 | M | 32 | 548 | Y | milt good |
| TC19-037 | 2019-10-16 | 14:59 | M | 32 | 564 | Y | partial strip, returned to raceway |
| TC19-038 | 2019-10-16 | 15:00 | M | 32 | 551 | Y |   |
| TC19-039 | 2019-10-16 | 15:03 | M | 43 | 574 | Y |   |
| TC19-040 | 2019-10-16 | 15:27 | F | 32 | 641 | Y |   |
| TC19-041 | 2019-10-16 | 16:48 | F | 32 | 541 | Y |   |
| TC19-042 | 2019-10-16 | 16:52 | F | 43 | 514 | Y |   |
| TC19-043 | 2019-10-16 | 18:09 | M | 32 | 616 | Y |   |
| TC19-044 | 2019-10-16 | 18:27 | M | 43 | 602 | Y |   |
| TC19-045 | 2019-10-16 | 18:32 | M | 43 | 559 | Y | milt good |
| TC19-046 | 2019-10-16 | 18:40 | M | 54 | 497 | Y | partial strip, returned to raceway |
| TC19-047 | 2019-10-20 | 08:33 | F | RG | 565 | Y | net mark |
| TC19-048 | 2019-10-20 | 08:34 | F | 43 | 610 | Y | fungus on caudal |
| TC19-049 | 2019-10-20 | 09:14 | M | 32 | 594 | Y | milt good |
| TC19-050 | 2019-10-20 | 09:26 | M | 32 | 553 | Y |   |
| TC19-051 | 2019-10-20 | 09:46 | F | 32 | 569 | Y |   |
| TC19-052 | 2019-10-20 | 09:48 | M | 32 | 578 | N | fungus on caudal; no clip taken |
| TC19-053 | 2019-10-20 | 09:58 | F | RG | 583 | Y | fungus on caudal |
| TC19-054 | 2019-10-20 | 10:05 | M | 32 | 602 | Y |   |
| TC19-055 | 2019-10-20 | 10:20 | F | 32 | 543 | Y |   |
| TC19-056 | 2019-10-20 | 10:56 | F | 32 | 573 | Y | fungus on caudal |
| TC19-057 | 2019-10-20 | 11:22 | M | 43 | 610 | Y |   |

… (136 more rows in the original file)

**Sheet: 2020**

| Tincan Creek Hatchery - coho broodstock spawn log 2020 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table lead: E. Bergstrom    Scales read by Kachemak Molecular |   |   |   |   |   |   |   |
| Fish # | Date | Time | Sex | Age (G-R) | MEF (mm) | Clip? | Remarks |
| TC20-001 | 2020-10-14 | 10:03 | F | 32 | 580 | Y |   |
| TC20-002 | 2020-10-14 | 10:46 | M | 32 | 571 | Y | fungus on caudal |
| TC20-003 | 2020-10-14 | 12:23 | M | 32 | 643 | Y | partial strip, returned to raceway |
| TC20-004 | 2020-10-14 | 13:47 | F | RG | 574 | Y |   |
| TC20-005 | 2020-10-14 | 15:44 | F | 32 | 637 | Y |   |
| TC20-006 | 2020-10-14 | 16:48 | F | 32 | 545 | Y | IHN ovarian fluid taken |
| TC20-007 | 2020-10-14 | 16:55 | M | 22 | 281 | Y | partial strip, returned to raceway |
| TC20-008 | 2020-10-14 | 17:11 | M | 32 | 568 | Y |   |
| TC20-009 | 2020-10-14 | 17:13 | M | 22 | 308 | Y | partial strip, returned to raceway |
| TC20-010 | 2020-10-14 | 17:51 | F | 32 | 584 | Y | eggs good |
| TC20-011 | 2020-10-14 | 17:54 | F | 32 | 583 | Y | few loose eggs |
| TC20-012 | 2020-10-14 | 18:05 | M | 32 | 615 | Y |   |
| TC20-013 | 2020-10-14 | 18:25 | M | 32 | 611 | Y | fungus on caudal |
| TC20-014 | 2020-10-18 | 08:38 | M | 43 | 610 | Y | partial strip, returned to raceway |
| TC20-015 | 2020-10-18 | 08:42 | M | 32 | 590 | Y |   |
| TC20-016 | 2020-10-18 | 08:43 | F | 32 | 619 | Y | IHN ovarian fluid taken |
| TC20-017 | 2020-10-18 | 08:51 | F | 32 | 636 | Y |   |
| TC20-018 | 2020-10-18 | 09:02 | M | RG | 308 | Y |   |
| TC20-019 | 2020-10-18 | 09:37 | F | 32 | 619 | Y |   |
| TC20-020 | 2020-10-18 | 10:01 | F | 32 | 595 | Y |   |
| TC20-021 | 2020-10-18 | 10:50 | F | 43 | 595 | Y | few loose eggs |
| TC20-022 | 2020-10-18 | 11:40 | M | RG | 541 | Y |   |
| TC20-023 | 2020-10-18 | 12:26 | M | 32 | 579 | Y |   |
| TC20-024 | 2020-10-18 | 12:41 | F | RG | 535 | Y |   |
| TC20-025 | 2020-10-18 | 12:43 | M | 32 | 569 | Y | fungus on caudal |
| TC20-026 | 2020-10-18 | 12:47 | F | 32 | 564 | Y |   |
| TC20-027 | 2020-10-18 | 12:50 | F | 32 | 591 | Y |   |
| TC20-028 | 2020-10-18 | 13:03 | F | 43 | 602 | Y | small eggs |
| TC20-029 | 2020-10-18 | 13:17 | F | 32 | 544 | Y | fungus on caudal |
| TC20-030 | 2020-10-18 | 13:39 | F | 32 | 599 | Y | IHN ovarian fluid taken |
| TC20-031 | 2020-10-18 | 14:04 | M | 32 | 605 | Y | partial strip, returned to raceway |
| TC20-032 | 2020-10-18 | 14:11 | M | 32 | 569 | Y |   |
| TC20-033 | 2020-10-18 | 14:25 | M | 43 | 539 | Y | fungus on caudal |
| TC20-034 | 2020-10-18 | 14:52 | M | 32 | 664 | Y | fungus on caudal |
| TC20-035 | 2020-10-18 | 15:01 | M | 43 | 638 | Y | net mark |
| TC20-036 | 2020-10-18 | 15:17 | F | 32 | 583 | Y | few loose eggs |
| TC20-037 | 2020-10-18 | 15:25 | F | 32 | 600 | Y |   |
| TC20-038 | 2020-10-18 | 15:53 | M | 43 | 652 | Y | milt good |
| TC20-039 | 2020-10-18 | 16:20 | M | 32 | 602 | Y | milt good |
| TC20-040 | 2020-10-18 | 16:22 | M | 22 | 301 | Y | partial strip, returned to raceway |
| TC20-041 | 2020-10-18 | 17:03 | M | 32 | 533 | Y |   |
| TC20-042 | 2020-10-18 | 17:12 | M | 32 | 562 | Y | partial strip, returned to raceway |
| TC20-043 | 2020-10-18 | 17:30 | F | 32 | 560 | Y | fungus on caudal |
| TC20-044 | 2020-10-18 | 17:31 | M | 32 | 591 | Y | milt good |
| TC20-045 | 2020-10-18 | 17:37 | M | 32 | 611 | Y |   |
| TC20-046 | 2020-10-18 | 17:40 | F | 54 | 571 | Y | IHN ovarian fluid taken |
| TC20-047 | 2020-10-18 | 17:42 | F | 32 | 610 | Y |   |
| TC20-048 | 2020-10-18 | 18:01 | M | 32 | 605 | Y |   |
| TC20-049 | 2020-10-18 | 18:02 | F | 32 | 582 | Y |   |
| TC20-050 | 2020-10-18 | 18:12 | F | 32 | 586 | Y | IHN ovarian fluid taken |
| TC20-051 | 2020-10-22 | 08:34 | M | 32 | 544 | Y |   |
| TC20-052 | 2020-10-22 | 08:48 | F | 32 | 545 | Y |   |
| TC20-053 | 2020-10-22 | 09:04 | M | 32 | 548 | Y |   |
| TC20-054 | 2020-10-22 | 10:33 | M | 32 | 601 | Y |   |
| TC20-055 | 2020-10-22 | 11:24 | F | 32 | 504 | Y | small eggs |
| TC20-056 | 2020-10-22 | 11:38 | F | 32 | 575 | Y | fungus on caudal |
| TC20-057 | 2020-10-22 | 12:16 | M | 22 | 330 | Y |   |

… (133 more rows in the original file)

**Sheet: 2021**

| Tincan Creek Hatchery - coho broodstock spawn log 2021 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table lead: W. Pruitt    Scales read by Kachemak Molecular |   |   |   |   |   |   |   |
| No. | Spawn date | Time | M/F | Age (G-R) | Length MEF mm | Clip taken | Remarks |
| 1 | 2021-10-15 | 08:37 | M | 32 | 631 | Y | partial strip, returned to raceway |
| 2 | 2021-10-15 | 09:49 | M | 43 | 584 | Y |   |
| 3 | 2021-10-15 | 11:27 | F | 43 | 584 | Y | fungus on caudal |
| 4 | 2021-10-15 | 12:00 | M | 32 | 604 | Y |   |
| 5 | 2021-10-15 | 12:59 | M | 32 | 525 | Y | partial strip, returned to raceway |
| 6 | 2021-10-15 | 13:20 | F | 32 | 564 | Y | net mark |
| 7 | 2021-10-15 | 14:33 | F | 32 | 544 | Y | IHN ovarian fluid taken |
| 8 | 2021-10-15 | 15:09 | M | 32 | 611 | Y |   |
| 9 | 2021-10-15 | 15:29 | F | 32 | 612 | Y |   |
| 10 | 2021-10-15 | 16:36 | M | 32 | 560 | Y |   |
| 11 | 2021-10-15 | 17:05 | M | 43 | 535 | Y |   |
| 12 | 2021-10-15 | 17:14 | F | 32 | 581 | Y |   |
| 13 | 2021-10-20 | 08:38 | M | 32 | 565 | Y |   |
| 14 | 2021-10-20 | 08:41 | M | 32 | 636 | Y | milt watery |
| 15 | 2021-10-20 | 08:52 | M | 32 | 510 | Y | partial strip, returned to raceway |
| 16 | 2021-10-20 | 09:29 | F | 32 | 608 | Y |   |
| 17 | 2021-10-20 | 09:34 | F | 32 | 557 | Y | few loose eggs |
| 18 | 2021-10-20 | 09:42 | M | 32 | 539 | Y | milt good |
| 19 | 2021-10-20 | 09:50 | M | 32 | 607 | Y | milt watery |
| 20 | 2021-10-20 | 09:55 | M | 32 | 546 | Y | partial strip, returned to raceway |
| 21 | 2021-10-20 | 09:55 | M | 32 | 602 | Y |   |
| 22 | 2021-10-20 | 10:03 | M | 22 | 297 | Y | partial strip, returned to raceway |
| 23 | 2021-10-20 | 10:25 | M | 43 | 585 | N | fungus on caudal; no clip taken |
| 24 | 2021-10-20 | 10:39 | M | 32 | 590 | Y |   |
| 25 | 2021-10-20 | 11:10 | M | 32 | 499 | Y | net mark |
| 26 | 2021-10-20 | 11:37 | F | 32 | 580 | Y | eggs good |
| 27 | 2021-10-20 | 11:47 | F | 32 | 579 | Y | small eggs |
| 28 | 2021-10-20 | 12:30 | M | 32 | 572 | Y | milt good |
| 29 | 2021-10-20 | 12:31 | F | 32 | 577 | Y |   |
| 30 | 2021-10-20 | 12:40 | M | 32 | 581 | Y | partial strip, returned to raceway |
| 31 | 2021-10-20 | 13:53 | F | 43 | 593 | Y | eggs good |
| 32 | 2021-10-20 | 14:54 | M | 43 | 548 | Y | partial strip, returned to raceway |
| 33 | 2021-10-20 | 15:07 | M | 32 | 605 | Y |   |
| 34 | 2021-10-20 | 15:14 | F | 43 | 620 | Y |   |
| 35 | 2021-10-20 | 15:27 | M | RG | 518 | Y | partial strip, returned to raceway |
| 36 | 2021-10-20 | 15:41 | M | 32 | 572 | Y | milt good |
| 37 | 2021-10-20 | 15:48 | M | RG | 586 | Y | partial strip, returned to raceway |
| 38 | 2021-10-20 | 17:45 | M | 54 | 505 | Y | milt watery |
| 39 | 2021-10-20 | 18:00 | F | 32 | 633 | Y | small eggs |
| 40 | 2021-10-20 | 18:14 | F | 43 | 594 | Y |   |
| 41 | 2021-10-20 | 18:16 | M | 32 | 575 | Y |   |
| 42 | 2021-10-20 | 18:40 | F | 32 | 567 | N | net mark; no clip taken |
| 43 | 2021-10-23 | 08:25 | F | 32 | 568 | Y |   |
| 44 | 2021-10-23 | 08:54 | M | RG | 503 | Y |   |
| 45 | 2021-10-23 | 09:36 | F | 32 | 553 | Y | eggs good |
| 46 | 2021-10-23 | 09:50 | F | 32 | 551 | Y | eggs not viable, discarded |
| 47 | 2021-10-23 | 10:04 | M | 22 | 319 | Y | milt good |
| 48 | 2021-10-23 | 10:06 | M | 22 | 301 | Y | partial strip, returned to raceway |
| 49 | 2021-10-23 | 10:07 | M | 32 | 582 | Y | net mark |
| 50 | 2021-10-23 | 10:22 | M | 32 | 589 | Y | milt watery |
| 51 | 2021-10-23 | 10:55 | F | 32 | 582 | Y |   |
| 52 | 2021-10-23 | 11:09 | M | 32 | 558 | Y | milt watery |
| 53 | 2021-10-23 | 11:19 | M | 22 | 323 | Y |   |
| 54 | 2021-10-23 | 11:24 | M | 32 | 558 | Y | partial strip, returned to raceway |
| 55 | 2021-10-23 | 11:35 | F | 32 | 593 | Y |   |
| 56 | 2021-10-23 | 11:36 | M | 32 | 582 | Y |   |
| 57 | 2021-10-23 | 12:26 | F | 32 | 588 | Y | IHN ovarian fluid taken |

… (138 more rows in the original file)

**Sheet: 2022**

| Tincan Creek Hatchery - coho broodstock spawn log 2022 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table lead: E. Bergstrom    Scales read by Kachemak Molecular |   |   |   |   |   |   |   |
| Fish No | Spawn date | Time | M/F | Age (G-R) | Length MEF mm | Clip taken | Remarks |
| TC22-001 | 2022-10-14 | 08:31 | F | RG | 596 | Y | fungus on caudal |
| TC22-002 | 2022-10-14 | 08:55 | F | 32 | 545 | Y | fungus on caudal |
| TC22-003 | 2022-10-14 | 11:15 | M | 43 | 653 | Y | net mark |
| TC22-004 | 2022-10-14 | 11:30 | F | 32 | 596 | Y |   |
| TC22-005 | 2022-10-14 | 11:32 | F | 32 | 586 | Y |   |
| TC22-006 | 2022-10-14 | 14:11 | F | 32 | 593 | Y | net mark |
| TC22-007 | 2022-10-14 | 14:34 | M | 32 | 514 | Y | partial strip, returned to raceway |
| TC22-008 | 2022-10-14 | 14:42 | M | 43 | 630 | Y |   |
| TC22-009 | 2022-10-14 | 14:55 | M | 32 | 555 | Y | fungus on caudal |
| TC22-010 | 2022-10-14 | 15:32 | F | 32 | 572 | Y |   |
| TC22-011 | 2022-10-14 | 16:08 | M | 43 | 597 | N | no clip taken |
| TC22-012 | 2022-10-14 | 17:37 | F | 32 | 546 | Y |   |
| TC22-013 | 2022-10-14 | 17:50 | F | RG | 622 | Y |   |
| TC22-014 | 2022-10-18 | 08:58 | F | 32 | 577 | Y | small eggs |
| TC22-015 | 2022-10-18 | 09:43 | M | 32 | 487 | Y |   |
| TC22-016 | 2022-10-18 | 09:47 | M | 32 | 551 | Y | net mark |
| TC22-017 | 2022-10-18 | 10:00 | F | 32 | 570 | Y |   |
| TC22-018 | 2022-10-18 | 10:06 | M | 32 | 581 | Y | partial strip, returned to raceway |
| TC22-019 | 2022-10-18 | 10:37 | F | 32 | 547 | Y | net mark |
| TC22-020 | 2022-10-18 | 10:59 | M | 43 | 605 | Y | milt watery |
| TC22-021 | 2022-10-18 | 11:26 | F | 32 | 577 | Y | eggs good |
| TC22-022 | 2022-10-18 | 11:46 | F | 32 | 590 | Y |   |
| TC22-023 | 2022-10-18 | 12:10 | M | 32 | 614 | Y | partial strip, returned to raceway |
| TC22-024 | 2022-10-18 | 12:13 | F | 43 | 570 | Y | eggs good |
| TC22-025 | 2022-10-18 | 12:40 | M | 32 | 554 | Y | partial strip, returned to raceway |
| TC22-026 | 2022-10-18 | 12:46 | F | 32 | 591 | Y |   |
| TC22-027 | 2022-10-18 | 13:02 | F | RG | 589 | Y |   |
| TC22-028 | 2022-10-18 | 13:03 | M | 32 | 607 | Y |   |
| TC22-029 | 2022-10-18 | 13:07 | F | 32 | 549 | Y |   |
| TC22-030 | 2022-10-18 | 13:08 | M | 32 | 578 | Y |   |
| TC22-031 | 2022-10-18 | 13:43 | F | 32 | 564 | Y |   |
| TC22-032 | 2022-10-18 | 13:50 | F | 32 | 560 | Y |   |
| TC22-033 | 2022-10-18 | 13:56 | M | 32 | 580 | Y |   |
| TC22-034 | 2022-10-18 | 13:59 | M | 43 | 554 | Y | fungus on caudal |
| TC22-035 | 2022-10-18 | 14:01 | M | RG | 648 | Y | partial strip, returned to raceway |
| TC22-036 | 2022-10-18 | 14:23 | M | 32 | 545 | Y |   |
| TC22-037 | 2022-10-18 | 14:32 | F | 32 | 622 | Y | few loose eggs |
| TC22-038 | 2022-10-18 | 14:36 | F | 32 | 620 | Y | eggs good |
| TC22-039 | 2022-10-18 | 14:37 | F | 54 | 618 | Y | few loose eggs |
| TC22-040 | 2022-10-18 | 15:01 | F | 32 | 632 | Y |   |
| TC22-041 | 2022-10-18 | 15:05 | F | 43 | 559 | Y |   |
| TC22-042 | 2022-10-18 | 15:15 | M | 32 | 504 | Y | partial strip, returned to raceway |
| TC22-043 | 2022-10-18 | 15:32 | F | 32 | 605 | Y | eggs not viable, discarded |
| TC22-044 | 2022-10-18 | 15:37 | M | 32 | 492 | Y | milt good |
| TC22-045 | 2022-10-18 | 16:22 | M | 32 | 590 | Y |   |
| TC22-046 | 2022-10-18 | 16:35 | M | 32 | 553 | Y | milt watery |
| TC22-047 | 2022-10-18 | 17:13 | M | 32 | 561 | Y | partial strip, returned to raceway |
| TC22-048 | 2022-10-18 | 17:28 | M | 22 | 306 | Y |   |
| TC22-049 | 2022-10-18 | 17:36 | M | 22 | 315 | Y |   |
| TC22-050 | 2022-10-18 | 17:55 | M | 32 | 581 | Y |   |
| TC22-051 | 2022-10-18 | 18:11 | M | 32 | 622 | Y | partial strip, returned to raceway |
| TC22-052 | 2022-10-22 | 08:26 | M | RG | 543 | Y |   |
| TC22-053 | 2022-10-22 | 08:39 | M | 32 | 501 | Y |   |
| TC22-054 | 2022-10-22 | 09:26 | M | RG | 514 | Y | fungus on caudal |
| TC22-055 | 2022-10-22 | 09:27 | F | 32 | 597 | Y |   |
| TC22-056 | 2022-10-22 | 09:42 | M | 32 | 548 | Y | milt good |
| TC22-057 | 2022-10-22 | 10:01 | M | 32 | 522 | Y |   |

… (134 more rows in the original file)

**Sheet: 2023**

| Tincan Creek Hatchery - coho broodstock spawn log 2023 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Table lead: E. Bergstrom    Scales read by Kachemak Molecular |   |   |   |   |   |   |   |
| Fish No | Spawn date | Time | M/F | Age (G-R) | Length MEF mm | Clip taken | Remarks |
| TC23-001 | 2023-10-14 | 08:27 | M | 32 | 596 | Y |   |
| TC23-002 | 2023-10-14 | 08:58 | M | 32 | 548 | Y | partial strip, returned to raceway |
| TC23-003 | 2023-10-14 | 09:15 | F | 32 | 631 | Y |   |
| TC23-004 | 2023-10-14 | 09:23 | M | 22 | 308 | Y |   |
| TC23-005 | 2023-10-14 | 09:45 | M | 43 | 603 | Y | milt good |
| TC23-006 | 2023-10-14 | 09:48 | F | 32 | 586 | Y |   |
| TC23-007 | 2023-10-14 | 10:14 | M | 32 | 609 | Y |   |
| TC23-008 | 2023-10-14 | 10:26 | F | 32 | 603 | Y | eggs good |
| TC23-009 | 2023-10-14 | 10:49 | M | 32 | 549 | Y |   |
| TC23-010 | 2023-10-14 | 11:15 | M | 32 | 561 | Y | partial strip, returned to raceway |
| TC23-011 | 2023-10-14 | 12:33 | F | 32 | 587 | Y | eggs good |
| TC23-012 | 2023-10-14 | 13:27 | M | 32 | 577 | Y | partial strip, returned to raceway |
| TC23-013 | 2023-10-14 | 13:37 | F | 32 | 586 | Y |   |
| TC23-014 | 2023-10-14 | 13:52 | F | 32 | 495 | Y |   |
| TC23-015 | 2023-10-14 | 15:00 | F | 32 | 606 | Y |   |
| TC23-016 | 2023-10-14 | 15:58 | F | 32 | 597 | Y | fungus on caudal |
| TC23-017 | 2023-10-14 | 16:02 | F | 32 | 536 | Y | IHN ovarian fluid taken |
| TC23-018 | 2023-10-14 | 16:12 | M | 32 | 580 | Y |   |
| TC23-019 | 2023-10-14 | 17:03 | M | 32 | 535 | Y |   |
| TC23-020 | 2023-10-14 | 17:16 | M | 32 | 481 | Y |   |
| TC23-021 | 2023-10-14 | 17:25 | F | 43 | 605 | N | no clip taken |
| TC23-022 | 2023-10-14 | 18:01 | M | 43 | 605 | Y |   |
| TC23-023 | 2023-10-17 | 08:41 | M | 43 | 600 | Y | milt good |
| TC23-024 | 2023-10-17 | 08:45 | F | 32 | 594 | Y | eggs not viable, discarded |
| TC23-025 | 2023-10-17 | 09:09 | F | 32 | 568 | Y | net mark |
| TC23-026 | 2023-10-17 | 09:13 | F | 32 | 588 | Y | small eggs |
| TC23-027 | 2023-10-17 | 10:20 | M | RG | 510 | Y |   |
| TC23-028 | 2023-10-17 | 10:31 | F | 32 | 594 | Y |   |
| TC23-029 | 2023-10-17 | 10:35 | M | 22 | 319 | N | no clip taken |
| TC23-030 | 2023-10-17 | 10:40 | F | 32 | 603 | Y |   |
| TC23-031 | 2023-10-17 | 10:42 | F | 43 | 597 | Y | eggs good |
| TC23-032 | 2023-10-17 | 11:28 | M | 32 | 570 | Y | fungus on caudal |
| TC23-033 | 2023-10-17 | 11:45 | M | RG | 574 | Y | partial strip, returned to raceway |
| TC23-034 | 2023-10-17 | 12:14 | F | 32 | 571 | Y |   |
| TC23-035 | 2023-10-17 | 12:20 | M | 32 | 612 | Y | partial strip, returned to raceway |
| TC23-036 | 2023-10-17 | 13:14 | F | 32 | 532 | Y |   |
| TC23-037 | 2023-10-17 | 13:20 | M | 32 | 549 | Y |   |
| TC23-038 | 2023-10-17 | 13:23 | F | 32 | 609 | Y |   |
| TC23-039 | 2023-10-17 | 13:30 | M | 32 | 592 | Y |   |
| TC23-040 | 2023-10-17 | 13:32 | M | 22 | 304 | Y | partial strip, returned to raceway |
| TC23-041 | 2023-10-17 | 13:52 | F | 32 | 557 | Y |   |
| TC23-042 | 2023-10-17 | 14:06 | F | 32 | 586 | Y | IHN ovarian fluid taken |
| TC23-043 | 2023-10-17 | 14:24 | M | 32 | 577 | Y |   |
| TC23-044 | 2023-10-17 | 14:30 | M | 22 | 293 | N | no clip taken |
| TC23-045 | 2023-10-17 | 14:57 | M | 43 | 605 | Y |   |
| TC23-046 | 2023-10-17 | 15:12 | M | 22 | 310 | Y |   |
| TC23-047 | 2023-10-17 | 16:06 | F | 32 | 578 | Y | fungus on caudal |
| TC23-048 | 2023-10-17 | 16:26 | M | 43 | 551 | Y | net mark |
| TC23-049 | 2023-10-17 | 16:57 | M | 32 | 581 | Y |   |
| TC23-050 | 2023-10-17 | 17:16 | M | 32 | 607 | Y |   |
| TC23-051 | 2023-10-17 | 17:45 | M | 32 | 553 | Y |   |
| TC23-052 | 2023-10-17 | 17:58 | F | 32 | 605 | Y |   |
| TC23-053 | 2023-10-17 | 18:08 | M | 32 | 569 | Y | net mark |
| TC23-054 | 2023-10-17 | 18:33 | M | 32 | 584 | Y |   |
| TC23-055 | 2023-10-22 | 08:28 | M | 32 | 591 | Y | partial strip, returned to raceway |
| TC23-056 | 2023-10-22 | 08:36 | F | 43 | 572 | Y | few loose eggs |
| TC23-057 | 2023-10-22 | 08:41 | F | 43 | 597 | Y | eggs good |

… (135 more rows in the original file)

## 04\_spawn\_log\_tablet\_2024-2025.csv

[Open the file](inputs/04_spawn_log_tablet_2024-2025.csv) · CSV table, 37 KB

| rec\_id | fish\_no | spawned\_at | sex | scale\_age | fork\_length\_mm | clip | device | remarks |
|---|---|---|---|---|---|---|---|---|
| 40113 | TC24-001 | 2024-10-13T17:09:58Z | M | 2.1 | 561 | TRUE | TAB-02 | fungus on caudal |
| 40114 | TC24-002 | 2024-10-13T17:19:54Z | M | 1.1 | 635 | TRUE | TAB-02 |   |
| 40116 | TC24-003 | 2024-10-13T17:24:25Z | F | 1.1 | 602 | TRUE | TAB-02 | eggs good |
| 40118 | TC24-004 | 2024-10-13T18:09:47Z | F | 2.1 | 598 | TRUE | TAB-01 | eggs good |
| 40119 | TC24-005 | 2024-10-13T19:37:29Z | M | 2.1 | 586 | TRUE | TAB-01 | milt good |
| 40120 | TC24-006 | 2024-10-13T19:59:37Z | M | 1.1 | 658 | TRUE | TAB-01 | partial strip, returned to raceway |
| 40122 | TC24-007 | 2024-10-13T21:46:16Z | F | 3.1 | 632 | TRUE | TAB-02 | eggs good |
| 40123 | TC24-008 | 2024-10-13T21:49:23Z | M | R.1 | 690 | TRUE | TAB-02 |   |
| 40124 | TC24-009 | 2024-10-13T22:38:49Z | M | 1.1 | 613 | TRUE | TAB-02 |   |
| 40126 | TC24-010 | 2024-10-13T22:58:10Z | F | 1.1 | 660 | TRUE | TAB-02 | net mark |
| 40127 | TC24-011 | 2024-10-13T23:14:22Z | F | 1.1 | 599 | TRUE | TAB-01 |   |
| 40129 | TC24-012 | 2024-10-14T00:35:38Z | M | 2.1 | 558 | TRUE | TAB-02 |   |
| 40130 | TC24-013 | 2024-10-14T00:47:51Z | M | 1.1 | 637 | TRUE | TAB-01 | partial strip, returned to raceway |
| 40132 | TC24-014 | 2024-10-14T01:00:37Z | F | 1.1 | 619 | TRUE | TAB-02 |   |
| 40133 | TC24-015 | 2024-10-14T01:09:02Z | F | 1.1 | 650 | TRUE | TAB-02 |   |
| 40135 | TC24-016 | 2024-10-14T01:17:51Z | F | 1.1 | 589 | TRUE | TAB-01 |   |
| 40136 | TC24-017 | 2024-10-14T01:49:18Z | F | R.1 | 673 | TRUE | TAB-01 |   |
| 40137 | TC24-018 | 2024-10-14T02:20:16Z | F | 1.1 | 640 | TRUE | TAB-02 | fungus on caudal |
| 40138 | TC24-019 | 2024-10-16T16:34:53Z | F | 1.1 | 596 | TRUE | TAB-02 | net mark |
| 40139 | TC24-020 | 2024-10-16T16:40:11Z | M | 1.1 | 613 | TRUE | TAB-01 |   |
| 40140 | TC24-021 | 2024-10-16T16:52:34Z | M | 1.1 | 664 | TRUE | TAB-01 | partial strip, returned to raceway |
| 40141 | TC24-022 | 2024-10-16T16:54:55Z | F | 1.1 | 577 | TRUE | TAB-02 |   |
| 40142 | TC24-023 | 2024-10-16T17:17:01Z | F | 1.1 | 609 | TRUE | TAB-02 |   |
| 40143 | TC24-024 | 2024-10-16T17:24:16Z | F | 2.1 | 608 | TRUE | TAB-01 |   |
| 40145 | TC24-025 | 2024-10-16T17:41:35Z | F | 1.1 | 605 | TRUE | TAB-01 |   |
| 40146 | TC24-026 | 2024-10-16T17:53:45Z | F | 1.1 | 628 | TRUE | TAB-02 | fungus on caudal |
| 40147 | TC24-027 | 2024-10-16T18:08:24Z | F | 1.1 | 618 | TRUE | TAB-02 |   |
| 40149 | TC24-028 | 2024-10-16T18:42:07Z | F | 1.1 | 631 | TRUE | TAB-01 |   |
| 40150 | TC24-029 | 2024-10-16T19:18:36Z | M | 1.1 | 609 | TRUE | TAB-01 | milt good |
| 40151 | TC24-030 | 2024-10-16T19:26:23Z | M | 1.1 | 607 | TRUE | TAB-02 | milt watery |
| 40152 | TC24-031 | 2024-10-16T20:06:02Z | M | R.1 | 604 | TRUE | TAB-02 |   |
| 40153 | TC24-032 | 2024-10-16T20:35:10Z | F | 1.1 | 636 | TRUE | TAB-01 |   |
| 40155 | TC24-033 | 2024-10-16T20:39:44Z | M | R.1 | 658 | TRUE | TAB-01 |   |
| 40157 | TC24-034 | 2024-10-16T20:41:44Z | F | 1.1 | 594 | TRUE | TAB-02 |   |
| 40158 | TC24-035 | 2024-10-16T20:52:33Z | M | 1.1 | 614 | TRUE | TAB-02 | partial strip, returned to raceway |
| 40159 | TC24-036 | 2024-10-16T21:04:17Z | M | 1.1 | 554 | TRUE | TAB-01 |   |
| 40161 | TC24-037 | 2024-10-16T21:36:54Z | F | 1.1 | 599 | TRUE | TAB-01 | net mark |
| 40162 | TC24-038 | 2024-10-16T21:37:38Z | F | 1.1 | 636 | TRUE | TAB-02 |   |
| 40163 | TC24-039 | 2024-10-16T21:41:30Z | M | R.1 | 582 | TRUE | TAB-02 |   |
| 40164 | TC24-040 | 2024-10-16T21:41:09Z | M | 1.1 | 621 | TRUE | TAB-02 |   |
| 40165 | TC24-041 | 2024-10-16T21:43:08Z | M | 2.1 | 604 | TRUE | TAB-01 | partial strip, returned to raceway |
| 40167 | TC24-042 | 2024-10-16T21:48:10Z | F | 1.1 | 653 | TRUE | TAB-01 | eggs good |
| 40168 | TC24-043 | 2024-10-16T22:43:14Z | F | 1.1 | 570 | TRUE | TAB-02 |   |
| 40169 | TC24-044 | 2024-10-16T22:46:13Z | M | 1.1 | 636 | TRUE | TAB-01 |   |
| 40170 | TC24-045 | 2024-10-16T23:12:20Z | F | 1.1 | 622 | TRUE | TAB-02 | fungus on caudal |
| 40171 | TC24-046 | 2024-10-16T23:18:45Z | F | 1.1 | 596 | TRUE | TAB-02 |   |
| 40173 | TC24-047 | 2024-10-16T23:18:20Z | M | 1.1 | 596 | TRUE | TAB-02 | net mark |
| 40175 | TC24-048 | 2024-10-16T23:46:16Z | M | 2.1 | 602 | TRUE | TAB-02 |   |
| 40177 | TC24-049 | 2024-10-16T23:47:37Z | F | 1.1 | 618 | TRUE | TAB-02 | IHN ovarian fluid taken |
| 40178 | TC24-050 | 2024-10-17T00:10:42Z | M | 1.1 | 628 | TRUE | TAB-01 | partial strip, returned to raceway |
| 40179 | TC24-051 | 2024-10-17T00:12:22Z | F | 1.1 | 634 | TRUE | TAB-02 | eggs good |
| 40180 | TC24-052 | 2024-10-17T00:56:59Z | M | 2.1 | 661 | TRUE | TAB-02 | net mark |
| 40181 | TC24-053 | 2024-10-17T01:07:00Z | F | 1.1 | 607 | TRUE | TAB-01 |   |
| 40182 | TC24-054 | 2024-10-17T01:16:57Z | F | 1.1 | 648 | TRUE | TAB-01 |   |
| 40183 | TC24-055 | 2024-10-17T01:26:31Z | M | 1.0 | 322 | TRUE | TAB-02 |   |
| 40184 | TC24-056 | 2024-10-17T01:38:56Z | M | R.1 | 696 | TRUE | TAB-01 |   |
| 40185 | TC24-057 | 2024-10-17T02:20:31Z | M | 1.1 | 548 | TRUE | TAB-01 |   |
| 40187 | TC24-058 | 2024-10-17T02:29:03Z | F | 1.1 | 660 | TRUE | TAB-02 |   |
| 40189 | TC24-059 | 2024-10-17T02:36:16Z | F | 2.1 | 608 | TRUE | TAB-01 |   |

… (503 more rows in the original file)

## 05\_cross\_cards\_2019-2025.csv

[Open the file](inputs/05_cross_cards_2019-2025.csv) · CSV table, 42 KB

| cross\_id | spawn\_date | female\_no | male\_no | green\_eggs | incubator\_tray |
|---|---|---|---|---|---|
| X19-001 | 10/13/2019 | TC19-001 | TC19-012 | 1955 | B12-7 |
| X19-002 | 10/13/2019 | TC19-001 | TC19-005 | 1956 | D10-1 |
| X19-003 | 10/13/2019 | TC19-002 | TC19-011 | 3641 | C08-5 |
| X19-004 | 10/13/2019 | TC19-003 | TC19-010 | 3713 | D01-5 |
| X19-005 | 10/13/2019 | TC19-006 | TC19-004 | 4159 | D14-1 |
| X19-006 | 10/13/2019 | TC19-007 | TC19-012 | 1649 | D02-1 |
| X19-007 | 10/13/2019 | TC19-007 | TC19-005 | 1649 | A11-4 |
| X19-008 | 10/13/2019 | TC19-008 | TC19-011 | 3453 | D05-5 |
| X19-009 | 10/13/2019 | TC19-009 | TC19-010 | 3957 | C02-7 |
| X19-010 | 10/16/2019 | TC19-017 | TC19-039 | 2038 | B08-8 |
| X19-011 | 10/16/2019 | TC19-017 | TC19-030 | 2038 | D10-6 |
| X19-012 | 10/16/2019 | TC19-018 | TC19-035 | 1765 | A14-5 |
| X19-013 | 10/16/2019 | TC19-018 | TC19-022 | 1765 | C13-5 |
| X19-014 | 10/16/2019 | TC19-021 | TC19-031 | 3656 | C11-1 |
| X19-015 | 10/16/2019 | TC19-023 | TC19-046 | 3349 | C04-1 |
| X19-016 | 10/16/2019 | TC19-024 | TC19-025 | 4184 | C15-6 |
| X19-017 | 10/16/2019 | TC19-026 | TC19-020 | 3196 | D09-5 |
| X19-018 | 10/16/2019 | TC19-029 | TC19-013 | 4660 | B08-7 |
| X19-019 | 10/16/2019 | TC19-032 | TC19-019 | 4047 | C15-5 |
| X19-020 | 10/16/2019 | TC19-033 | TC19-037 | 1816 | A11-7 |
| X19-021 | 10/16/2019 | TC19-033 | TC19-038 | 1816 | D10-7 |
| X19-022 | 10/16/2019 | TC19-034 | TC19-015 | 4282 | B08-8 |
| X19-023 | 10/16/2019 | TC19-040 | TC19-036 | 3919 | C15-1 |
| X19-024 | 10/16/2019 | TC19-041 | TC19-028 | 4269 | B06-8 |
| X19-025 | 10/16/2019 | TC19-042 | TC19-045 | 1790 | C08-1 |
| X19-026 | 10/16/2019 | TC19-042 | TC19-043 | 1791 | A03-7 |
| X19-027 | 10/20/2019 | TC19-047 | TC19-063 | 3659 | A10-2 |
| X19-028 | 10/20/2019 | TC19-048 | TC19-078 | 5091 | D11-1 |
| X19-029 | 10/20/2019 | TC19-051 | TC19-057 | 4347 | B14-1 |
| X19-030 | 10/20/2019 | TC19-053 | TC19-082 | 1720 | C03-3 |
| X19-031 | 10/20/2019 | TC19-053 | TC19-054 | 1720 | A09-3 |
| X19-032 | 10/20/2019 | TC19-055 | TC19-086 | 4416 | C07-4 |
| X19-033 | 10/20/2019 | TC19-056 | TC19-049 | 3490 | D15-8 |
| X19-034 | 10/20/2019 | TC19-058 | TC19-074 | 1770 | C02-8 |
| X19-035 | 10/20/2019 | TC19-058 | TC19-076 | 1770 | B08-2 |
| X19-036 | 10/20/2019 | TC19-059 | TC19-052 | 4499 | B04-7 |
| X19-037 | 10/20/2019 | TC19-060 | TC19-061 | 3880 | B02-4 |
| X19-038 | 10/20/2019 | TC19-062 | TC19-068 | 3756 | B02-7 |
| X19-039 | 10/20/2019 | TC19-064 | TC19-071 | 3792 | C11-8 |
| X19-040 | 10/20/2019 | TC19-065 | TC19-050 | 3576 | A01-5 |
| X19-041 | 10/20/2019 | TC19-066 | TC19-070 | 4291 | B08-4 |
| X19-042 | 10/20/2019 | TC19-067 | TC19-080 | 4308 | C06-5 |
| X19-043 | 10/20/2019 | TC19-069 | TC19-077 | 3389 | B10-6 |
| X19-044 | 10/20/2019 | TC19-072 | TC19-063 | 3638 | B14-6 |
| X19-045 | 10/20/2019 | TC19-073 | TC19-078 | 3799 | B06-3 |
| X19-046 | 10/20/2019 | TC19-079 | TC19-057 | 1498 | A05-5 |
| X19-047 | 10/20/2019 | TC19-079 | TC19-082 | 1499 | D09-1 |
| X19-048 | 10/20/2019 | TC19-081 | TC19-054 | 2325 | D15-7 |
| X19-049 | 10/20/2019 | TC19-081 | TC19-086 | 2326 | B03-1 |
| X19-050 | 10/20/2019 | TC19-084 | TC19-049 | 4080 | A01-1 |
| X19-051 | 10/20/2019 | TC19-085 | TC19-074 | 1782 | A13-6 |
| X19-052 | 10/20/2019 | TC19-085 | TC19-076 | 1783 | B16-5 |
| X19-053 | 10/24/2019 | TC19-089 | TC19-090 | 3303 | C08-8 |
| X19-054 | 10/24/2019 | TC19-091 | TC19-109 | 2224 | A03-5 |
| X19-055 | 10/24/2019 | TC19-091 | TC19-093 | 2224 | B02-6 |
| X19-056 | 10/24/2019 | TC19-092 | TC19-088 | 4388 | A15-7 |
| X19-057 | 10/24/2019 | TC19-096 | TC19-125 | 3255 | B04-1 |
| X19-058 | 10/24/2019 | TC19-098 | TC19-110 | 2551 | A01-1 |
| X19-059 | 10/24/2019 | TC19-100 | TC19-097 | 1725 | D09-8 |

… (825 more rows in the original file)

## 06\_plate\_maps.xlsx

[Open the file](inputs/06_plate_maps.xlsx) · Excel workbook, 21 KB

**Sheet: Kachemak 2019**

| Plate KM-1901 |   |   | Shipped 11/28/2019 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC19-001 | TC19-009 | TC19-017 | TC19-026 | TC19-034 | TC19-042 | TC19-050 | TC19-059 | TC19-067 | TC19-075 | TC19-083 | TC19-091 |
| B | TC19-002 | TC19-010 | TC19-018 | TC19-027 | TC19-035 | TC19-043 | TC19-051 | TC19-060 | TC19-068 | TC19-076 | TC19-084 | TC19-092 |
| C | TC19-003 | TC19-011 | TC19-019 | TC19-028 | TC19-036 | TC19-044 | TC19-053 | TC19-061 | TC19-069 | TC19-077 | TC19-085 | TC19-093 |
| D | TC19-004 | TC19-012 | TC19-020 | TC19-029 | TC19-037 | TC19-045 | TC19-054 | TC19-062 | TC19-070 | TC19-078 | TC19-086 | TC19-094 |
| E | TC19-005 | TC19-013 | TC19-021 | TC19-030 | TC19-038 | TC19-046 | TC19-055 | TC19-063 | TC19-071 | TC19-079 | TC19-087 | TC19-095 |
| F | TC19-006 | TC19-014 | TC19-022 | TC19-031 | TC19-039 | TC19-047 | TC19-056 | TC19-064 | TC19-072 | TC19-080 | TC19-088 | TC19-096 |
| G | TC19-007 | TC19-015 | TC19-024 | TC19-032 | TC19-040 | TC19-048 | TC19-057 | TC19-065 | TC19-073 | TC19-081 | TC19-089 | REF |
| H | TC19-008 | TC19-016 | TC19-025 | TC19-033 | TC19-041 | TC19-049 | TC19-058 | TC19-066 | TC19-074 | TC19-082 | TC19-090 | NTC |
| Plate KM-1902 |   |   | Shipped 11/28/2019 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC19-097 | TC19-105 | TC19-113 | TC19-121 | TC19-129 | TC19-137 | TC19-146 | TC19-154 | TC19-163 | TC19-171 | TC19-179 | TC19-188 |
| B | TC19-098 | TC19-106 | TC19-114 | TC19-122 | TC19-130 | TC19-138 | TC19-147 | TC19-155 | TC19-164 | TC19-172 | TC19-181 | TC19-189 |
| C | TC19-099 | TC19-107 | TC19-115 | TC19-123 | TC19-131 | TC19-139 | TC19-148 | TC19-156 | TC19-165 | TC19-173 | TC19-182 | TC19-190 |
| D | TC19-100 | TC19-108 | TC19-116 | TC19-124 | TC19-132 | TC19-141 | TC19-149 | TC19-157 | TC19-166 | TC19-174 | TC19-183 | TC19-191 |
| E | TC19-101 | TC19-109 | TC19-117 | TC19-125 | TC19-133 | TC19-142 | TC19-150 | TC19-159 | TC19-167 | TC19-175 | TC19-184 | TC19-192 |
| F | TC19-102 | TC19-110 | TC19-118 | TC19-126 | TC19-134 | TC19-143 | TC19-151 | TC19-160 | TC19-168 | TC19-176 | TC19-185 | TC19-193 |
| G | TC19-103 | TC19-111 | TC19-119 | TC19-127 | TC19-135 | TC19-144 | TC19-152 | TC19-161 | TC19-169 | TC19-177 | TC19-186 | REF |
| H | TC19-104 | TC19-112 | TC19-120 | TC19-128 | TC19-136 | TC19-145 | TC19-153 | TC19-162 | TC19-170 | TC19-178 | TC19-187 | NTC |

**Sheet: Kachemak 2020**

| Plate KM-2001 |   |   | Shipped 11/28/2020 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC20-001 | TC20-009 | TC20-017 | TC20-025 | TC20-033 | TC20-041 | TC20-049 | TC20-057 | TC20-065 | TC20-073 | TC20-081 | TC20-089 |
| B | TC20-002 | TC20-010 | TC20-018 | TC20-026 | TC20-034 | TC20-042 | TC20-050 | TC20-058 | TC20-066 | TC20-074 | TC20-082 | TC20-090 |
| C | TC20-003 | TC20-011 | TC20-019 | TC20-027 | TC20-035 | TC20-043 | TC20-051 | TC20-059 | TC20-067 | TC20-075 | TC20-083 | TC20-091 |
| D | TC20-004 | TC20-012 | TC20-020 | TC20-028 | TC20-036 | TC20-044 | TC20-052 | TC20-060 | TC20-068 | TC20-076 | TC20-084 | TC20-092 |
| E | TC20-005 | TC20-013 | TC20-021 | TC20-029 | TC20-037 | TC20-045 | TC20-053 | TC20-061 | TC20-069 | TC20-077 | TC20-085 | TC20-093 |
| F | TC20-006 | TC20-014 | TC20-022 | TC20-030 | TC20-038 | TC20-046 | TC20-054 | TC20-062 | TC20-070 | TC20-078 | TC20-086 | TC20-094 |
| G | TC20-007 | TC20-015 | TC20-023 | TC20-031 | TC20-039 | TC20-047 | TC20-055 | TC20-063 | TC20-071 | TC20-079 | TC20-087 | REF |
| H | TC20-008 | TC20-016 | TC20-024 | TC20-032 | TC20-040 | TC20-048 | TC20-056 | TC20-064 | TC20-072 | TC20-080 | TC20-088 | NTC |
| Plate KM-2002 |   |   | Shipped 11/28/2020 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC20-095 | TC20-103 | TC20-112 | TC20-120 | TC20-128 | TC20-137 | TC20-145 | TC20-153 | TC20-161 | TC20-169 | TC20-177 | TC20-185 |
| B | TC20-096 | TC20-104 | TC20-113 | TC20-121 | TC20-130 | TC20-138 | TC20-146 | TC20-154 | TC20-162 | TC20-170 | TC20-178 | TC20-186 |
| C | TC20-097 | TC20-106 | TC20-114 | TC20-122 | TC20-131 | TC20-139 | TC20-147 | TC20-155 | TC20-163 | TC20-171 | TC20-179 | TC20-187 |
| D | TC20-098 | TC20-107 | TC20-115 | TC20-123 | TC20-132 | TC20-140 | TC20-148 | TC20-156 | TC20-164 | TC20-172 | TC20-180 | TC20-188 |
| E | TC20-099 | TC20-108 | TC20-116 | TC20-124 | TC20-133 | TC20-141 | TC20-149 | TC20-157 | TC20-165 | TC20-173 | TC20-181 | TC20-189 |
| F | TC20-100 | TC20-109 | TC20-117 | TC20-125 | TC20-134 | TC20-142 | TC20-150 | TC20-158 | TC20-166 | TC20-174 | TC20-182 | TC20-190 |
| G | TC20-101 | TC20-110 | TC20-118 | TC20-126 | TC20-135 | TC20-143 | TC20-151 | TC20-159 | TC20-167 | TC20-175 | TC20-183 | REF |
| H | TC20-102 | TC20-111 | TC20-119 | TC20-127 | TC20-136 | TC20-144 | TC20-152 | TC20-160 | TC20-168 | TC20-176 | TC20-184 | NTC |

**Sheet: Kachemak 2021**

| Plate KM-2101 |   |   | Shipped 11/28/2021 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC21-001 | TC21-009 | TC21-017 | TC21-026 | TC21-034 | TC21-043 | TC21-051 | TC21-059 | TC21-067 | TC21-076 | TC21-084 | TC21-092 |
| B | TC21-002 | TC21-010 | TC21-018 | TC21-027 | TC21-035 | TC21-044 | TC21-052 | TC21-060 | TC21-068 | TC21-077 | TC21-085 | TC21-093 |
| C | TC21-003 | TC21-011 | TC21-019 | TC21-028 | TC21-036 | TC21-045 | TC21-053 | TC21-061 | TC21-069 | TC21-078 | TC21-086 | TC21-094 |
| D | TC21-004 | TC21-012 | TC21-020 | TC21-029 | TC21-037 | TC21-046 | TC21-054 | TC21-062 | TC21-070 | TC21-079 | TC21-087 | TC21-095 |
| E | TC21-005 | TC21-013 | TC21-021 | TC21-030 | TC21-038 | TC21-047 | TC21-055 | TC21-063 | TC21-071 | TC21-080 | TC21-088 | TC21-096 |
| F | TC21-006 | TC21-014 | TC21-022 | TC21-031 | TC21-039 | TC21-048 | TC21-056 | TC21-064 | TC21-072 | TC21-081 | TC21-089 | TC21-097 |
| G | TC21-007 | TC21-015 | TC21-024 | TC21-032 | TC21-040 | TC21-049 | TC21-057 | TC21-065 | TC21-073 | TC21-082 | TC21-090 | REF |
| H | TC21-008 | TC21-016 | TC21-025 | TC21-033 | TC21-041 | TC21-050 | TC21-058 | TC21-066 | TC21-075 | TC21-083 | TC21-091 | NTC |
| Plate KM-2102 |   |   | Shipped 11/28/2021 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC21-098 | TC21-106 | TC21-115 | TC21-124 | TC21-132 | TC21-140 | TC21-148 | TC21-156 | TC21-165 | TC21-173 | TC21-181 | TC21-190 |
| B | TC21-099 | TC21-107 | TC21-116 | TC21-125 | TC21-133 | TC21-141 | TC21-149 | TC21-157 | TC21-166 | TC21-174 | TC21-182 | TC21-191 |
| C | TC21-100 | TC21-108 | TC21-118 | TC21-126 | TC21-134 | TC21-142 | TC21-150 | TC21-158 | TC21-167 | TC21-175 | TC21-183 | TC21-192 |
| D | TC21-101 | TC21-109 | TC21-119 | TC21-127 | TC21-135 | TC21-143 | TC21-151 | TC21-159 | TC21-168 | TC21-176 | TC21-184 | TC21-193 |
| E | TC21-102 | TC21-110 | TC21-120 | TC21-128 | TC21-136 | TC21-144 | TC21-152 | TC21-160 | TC21-169 | TC21-177 | TC21-185 | TC21-194 |
| F | TC21-103 | TC21-111 | TC21-121 | TC21-129 | TC21-137 | TC21-145 | TC21-153 | TC21-161 | TC21-170 | TC21-178 | TC21-187 | TC21-195 |
| G | TC21-104 | TC21-112 | TC21-122 | TC21-130 | TC21-138 | TC21-146 | TC21-154 | TC21-162 | TC21-171 | TC21-179 | TC21-188 | REF |
| H | TC21-105 | TC21-114 | TC21-123 | TC21-131 | TC21-139 | TC21-147 | TC21-155 | TC21-164 | TC21-172 | TC21-180 | TC21-189 | NTC |

**Sheet: Kachemak 2022**

| Plate KM-2201 |   |   | Shipped 11/28/2022 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC22-001 | TC22-009 | TC22-018 | TC22-026 | TC22-034 | TC22-042 | TC22-050 | TC22-058 | TC22-066 | TC22-074 | TC22-082 | TC22-090 |
| B | TC22-002 | TC22-010 | TC22-019 | TC22-027 | TC22-035 | TC22-043 | TC22-051 | TC22-059 | TC22-067 | TC22-075 | TC22-083 | TC22-091 |
| C | TC22-003 | TC22-012 | TC22-020 | TC22-028 | TC22-036 | TC22-044 | TC22-052 | TC22-060 | TC22-068 | TC22-076 | TC22-084 | TC22-092 |
| D | TC22-004 | TC22-013 | TC22-021 | TC22-029 | TC22-037 | TC22-045 | TC22-053 | TC22-061 | TC22-069 | TC22-077 | TC22-085 | TC22-093 |
| E | TC22-005 | TC22-014 | TC22-022 | TC22-030 | TC22-038 | TC22-046 | TC22-054 | TC22-062 | TC22-070 | TC22-078 | TC22-086 | TC22-094 |
| F | TC22-006 | TC22-015 | TC22-023 | TC22-031 | TC22-039 | TC22-047 | TC22-055 | TC22-063 | TC22-071 | TC22-079 | TC22-087 | TC22-095 |
| G | TC22-007 | TC22-016 | TC22-024 | TC22-032 | TC22-040 | TC22-048 | TC22-056 | TC22-064 | TC22-072 | TC22-080 | TC22-088 | REF |
| H | TC22-008 | TC22-017 | TC22-025 | TC22-033 | TC22-041 | TC22-049 | TC22-057 | TC22-065 | TC22-073 | TC22-081 | TC22-089 | NTC |
| Plate KM-2202 |   |   | Shipped 11/28/2022 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC22-096 | TC22-104 | TC22-112 | TC22-121 | TC22-129 | TC22-137 | TC22-145 | TC22-154 | TC22-162 | TC22-170 | TC22-178 | TC22-186 |
| B | TC22-097 | TC22-105 | TC22-113 | TC22-122 | TC22-130 | TC22-138 | TC22-146 | TC22-155 | TC22-163 | TC22-171 | TC22-179 | TC22-187 |
| C | TC22-098 | TC22-106 | TC22-114 | TC22-123 | TC22-131 | TC22-139 | TC22-147 | TC22-156 | TC22-164 | TC22-172 | TC22-180 | TC22-188 |
| D | TC22-099 | TC22-107 | TC22-115 | TC22-124 | TC22-132 | TC22-140 | TC22-148 | TC22-157 | TC22-165 | TC22-173 | TC22-181 | TC22-189 |
| E | TC22-100 | TC22-108 | TC22-116 | TC22-125 | TC22-133 | TC22-141 | TC22-149 | TC22-158 | TC22-166 | TC22-174 | TC22-182 | TC22-190 |
| F | TC22-101 | TC22-109 | TC22-117 | TC22-126 | TC22-134 | TC22-142 | TC22-150 | TC22-159 | TC22-167 | TC22-175 | TC22-183 | TC22-191 |
| G | TC22-102 | TC22-110 | TC22-118 | TC22-127 | TC22-135 | TC22-143 | TC22-151 | TC22-160 | TC22-168 | TC22-176 | TC22-184 | REF |
| H | TC22-103 | TC22-111 | TC22-119 | TC22-128 | TC22-136 | TC22-144 | TC22-153 | TC22-161 | TC22-169 | TC22-177 | TC22-185 | NTC |

**Sheet: Kachemak 2023**

| Plate KM-2301 |   |   | Shipped 11/28/2023 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC23-001 | TC23-009 | TC23-017 | TC23-026 | TC23-035 | TC23-043 | TC23-052 | TC23-060 | TC23-068 | TC23-076 | TC23-084 | TC23-092 |
| B | TC23-002 | TC23-010 | TC23-018 | TC23-027 | TC23-036 | TC23-045 | TC23-053 | TC23-061 | TC23-069 | TC23-077 | TC23-085 | TC23-093 |
| C | TC23-003 | TC23-011 | TC23-019 | TC23-028 | TC23-037 | TC23-046 | TC23-054 | TC23-062 | TC23-070 | TC23-078 | TC23-086 | TC23-094 |
| D | TC23-004 | TC23-012 | TC23-020 | TC23-030 | TC23-038 | TC23-047 | TC23-055 | TC23-063 | TC23-071 | TC23-079 | TC23-087 | TC23-095 |
| E | TC23-005 | TC23-013 | TC23-022 | TC23-031 | TC23-039 | TC23-048 | TC23-056 | TC23-064 | TC23-072 | TC23-080 | TC23-088 | TC23-096 |
| F | TC23-006 | TC23-014 | TC23-023 | TC23-032 | TC23-040 | TC23-049 | TC23-057 | TC23-065 | TC23-073 | TC23-081 | TC23-089 | TC23-097 |
| G | TC23-007 | TC23-015 | TC23-024 | TC23-033 | TC23-041 | TC23-050 | TC23-058 | TC23-066 | TC23-074 | TC23-082 | TC23-090 | REF |
| H | TC23-008 | TC23-016 | TC23-025 | TC23-034 | TC23-042 | TC23-051 | TC23-059 | TC23-067 | TC23-075 | TC23-083 | TC23-091 | NTC |
| Plate KM-2302 |   |   | Shipped 11/28/2023 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC23-098 | TC23-106 | TC23-114 | TC23-122 | TC23-130 | TC23-139 | TC23-147 | TC23-155 | TC23-163 | TC23-171 | TC23-179 | TC23-187 |
| B | TC23-099 | TC23-107 | TC23-115 | TC23-123 | TC23-131 | TC23-140 | TC23-148 | TC23-156 | TC23-164 | TC23-172 | TC23-180 | TC23-188 |
| C | TC23-100 | TC23-108 | TC23-116 | TC23-124 | TC23-132 | TC23-141 | TC23-149 | TC23-157 | TC23-165 | TC23-173 | TC23-181 | TC23-189 |
| D | TC23-101 | TC23-109 | TC23-117 | TC23-125 | TC23-133 | TC23-142 | TC23-150 | TC23-158 | TC23-166 | TC23-174 | TC23-182 | TC23-190 |
| E | TC23-102 | TC23-110 | TC23-118 | TC23-126 | TC23-135 | TC23-143 | TC23-151 | TC23-159 | TC23-167 | TC23-175 | TC23-183 | TC23-191 |
| F | TC23-103 | TC23-111 | TC23-119 | TC23-127 | TC23-136 | TC23-144 | TC23-152 | TC23-160 | TC23-168 | TC23-176 | TC23-184 | TC23-192 |
| G | TC23-104 | TC23-112 | TC23-120 | TC23-128 | TC23-137 | TC23-145 | TC23-153 | TC23-161 | TC23-169 | TC23-177 | TC23-185 | REF |
| H | TC23-105 | TC23-113 | TC23-121 | TC23-129 | TC23-138 | TC23-146 | TC23-154 | TC23-162 | TC23-170 | TC23-178 | TC23-186 | NTC |

**Sheet: Palouse 2024**

| Plate PAS-2401 |   |   | Shipped 11/26/2024 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC24-001 | TC24-009 | TC24-017 | TC24-025 | TC24-033 | TC24-041 | TC24-049 | TC24-057 | TC24-065 | TC24-073 | TC24-081 | TC24-089 |
| B | TC24-002 | TC24-010 | TC24-018 | TC24-026 | TC24-034 | TC24-042 | TC24-050 | TC24-058 | TC24-066 | TC24-074 | TC24-082 | TC24-090 |
| C | TC24-003 | TC24-011 | TC24-019 | TC24-027 | TC24-035 | TC24-043 | TC24-051 | TC24-059 | TC24-067 | TC24-075 | TC24-083 | TC24-091 |
| D | TC24-004 | TC24-012 | TC24-020 | TC24-028 | TC24-036 | TC24-044 | TC24-052 | TC24-060 | TC24-068 | TC24-076 | TC24-084 | TC24-092 |
| E | TC24-005 | TC24-013 | TC24-021 | TC24-029 | TC24-037 | TC24-045 | TC24-053 | TC24-061 | TC24-069 | TC24-077 | TC24-085 | TC24-093 |
| F | TC24-006 | TC24-014 | TC24-022 | TC24-030 | TC24-038 | TC24-046 | TC24-054 | TC24-062 | TC24-070 | TC24-078 | TC24-086 | TC24-094 |
| G | TC24-007 | TC24-015 | TC24-023 | TC24-031 | TC24-039 | TC24-047 | TC24-055 | TC24-063 | TC24-071 | TC24-079 | TC24-087 | REF |
| H | TC24-008 | TC24-016 | TC24-024 | TC24-032 | TC24-040 | TC24-048 | TC24-056 | TC24-064 | TC24-072 | TC24-080 | TC24-088 | NTC |
| Plate PAS-2402 |   |   | Shipped 11/26/2024 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC24-096 | TC24-104 | TC24-112 | TC24-120 | TC24-128 | TC24-137 | TC24-145 | TC24-153 | TC24-161 | TC24-170 | TC24-178 | TC24-186 |
| B | TC24-097 | TC24-105 | TC24-113 | TC24-121 | TC24-129 | TC24-138 | TC24-146 | TC24-154 | TC24-162 | TC24-171 | TC24-179 | TC24-187 |
| C | TC24-098 | TC24-106 | TC24-114 | TC24-122 | TC24-130 | TC24-139 | TC24-147 | TC24-155 | TC24-163 | TC24-172 | TC24-180 | TC24-188 |
| D | TC24-099 | TC24-107 | TC24-115 | TC24-123 | TC24-131 | TC24-140 | TC24-148 | TC24-156 | TC24-164 | TC24-173 | TC24-181 | TC24-189 |
| E | TC24-100 | TC24-108 | TC24-116 | TC24-124 | TC24-132 | TC24-141 | TC24-149 | TC24-157 | TC24-166 | TC24-174 | TC24-182 | TC24-190 |
| F | TC24-101 | TC24-109 | TC24-117 | TC24-125 | TC24-133 | TC24-142 | TC24-150 | TC24-158 | TC24-167 | TC24-175 | TC24-183 | TC24-191 |
| G | TC24-102 | TC24-110 | TC24-118 | TC24-126 | TC24-134 | TC24-143 | TC24-151 | TC24-159 | TC24-168 | TC24-176 | TC24-184 | REF |
| H | TC24-103 | TC24-111 | TC24-119 | TC24-127 | TC24-135 | TC24-144 | TC24-152 | TC24-160 | TC24-169 | TC24-177 | TC24-185 | NTC |
| Plate PAS-2403 |   |   | Shipped 11/26/2024 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC24-192 | TC24-200 | TC24-208 | TC24-216 | TC24-225 | TC24-233 | TC24-241 | TC24-249 | TC24-257 | TC24-266 | TC24-274 | TC24-282 |
| B | TC24-193 | TC24-201 | TC24-209 | TC24-217 | TC24-226 | TC24-234 | TC24-242 | TC24-250 | TC24-258 | TC24-267 | TC24-275 | TC24-283 |
| C | TC24-194 | TC24-202 | TC24-210 | TC24-218 | TC24-227 | TC24-235 | TC24-243 | TC24-251 | TC24-259 | TC24-268 | TC24-276 | TC24-284 |
| D | TC24-195 | TC24-203 | TC24-211 | TC24-219 | TC24-228 | TC24-236 | TC24-244 | TC24-252 | TC24-260 | TC24-269 | TC24-277 | TC24-285 |
| E | TC24-196 | TC24-204 | TC24-212 | TC24-220 | TC24-229 | TC24-237 | TC24-245 | TC24-253 | TC24-261 | TC24-270 | TC24-278 | TC24-286 |
| F | TC24-197 | TC24-205 | TC24-213 | TC24-221 | TC24-230 | TC24-238 | TC24-246 | TC24-254 | TC24-263 | TC24-271 | TC24-279 | TC24-287 |
| G | TC24-198 | TC24-206 | TC24-214 | TC24-222 | TC24-231 | TC24-239 | TC24-247 | TC24-255 | TC24-264 | TC24-272 | TC24-280 | REF |
| H | TC24-199 | TC24-207 | TC24-215 | TC24-223 | TC24-232 | TC24-240 | TC24-248 | TC24-256 | TC24-265 | TC24-273 | TC24-281 | NTC |

**Sheet: Palouse 2025**

| Plate PAS-2501 |   |   | Shipped 11/26/2025 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC25-001 | TC25-009 | TC25-017 | TC25-025 | TC25-033 | TC25-041 | TC25-050 | TC25-058 | TC25-068 | TC25-076 | TC25-084 | TC25-092 |
| B | TC25-002 | TC25-010 | TC25-018 | TC25-026 | TC25-034 | TC25-042 | TC25-051 | TC25-059 | TC25-069 | TC25-077 | TC25-085 | TC25-093 |
| C | TC25-003 | TC25-011 | TC25-019 | TC25-027 | TC25-035 | TC25-043 | TC25-052 | TC25-060 | TC25-070 | TC25-078 | TC25-086 | TC25-094 |
| D | TC25-004 | TC25-012 | TC25-020 | TC25-028 | TC25-036 | TC25-044 | TC25-053 | TC25-061 | TC25-071 | TC25-079 | TC25-087 | TC25-095 |
| E | TC25-005 | TC25-013 | TC25-021 | TC25-029 | TC25-037 | TC25-045 | TC25-054 | TC25-062 | TC25-072 | TC25-080 | TC25-088 | TC25-096 |
| F | TC25-006 | TC25-014 | TC25-022 | TC25-030 | TC25-038 | TC25-046 | TC25-055 | TC25-063 | TC25-073 | TC25-081 | TC25-089 | TC25-097 |
| G | TC25-007 | TC25-015 | TC25-023 | TC25-031 | TC25-039 | TC25-047 | TC25-056 | TC25-065 | TC25-074 | TC25-082 | TC25-090 | REF |
| H | TC25-008 | TC25-016 | TC25-024 | TC25-032 | TC25-040 | TC25-049 | TC25-057 | TC25-066 | TC25-075 | TC25-083 | TC25-091 | NTC |
| Plate PAS-2502 |   |   | Shipped 11/26/2025 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC25-098 | TC25-106 | TC25-114 | TC25-122 | TC25-130 | TC25-138 | TC25-146 | TC25-154 | TC25-162 | TC25-170 | TC25-178 | TC25-186 |
| B | TC25-099 | TC25-107 | TC25-115 | TC25-123 | TC25-131 | TC25-139 | TC25-147 | TC25-155 | TC25-163 | TC25-171 | TC25-179 | TC25-187 |
| C | TC25-100 | TC25-108 | TC25-116 | TC25-124 | TC25-132 | TC25-140 | TC25-148 | TC25-156 | TC25-164 | TC25-172 | TC25-180 | TC25-188 |
| D | TC25-101 | TC25-109 | TC25-117 | TC25-125 | TC25-133 | TC25-141 | TC25-149 | TC25-157 | TC25-165 | TC25-173 | TC25-181 | TC25-189 |
| E | TC25-102 | TC25-110 | TC25-118 | TC25-126 | TC25-134 | TC25-142 | TC25-150 | TC25-158 | TC25-166 | TC25-174 | TC25-182 | TC25-190 |
| F | TC25-103 | TC25-111 | TC25-119 | TC25-127 | TC25-135 | TC25-143 | TC25-151 | TC25-159 | TC25-167 | TC25-175 | TC25-183 | TC25-191 |
| G | TC25-104 | TC25-112 | TC25-120 | TC25-128 | TC25-136 | TC25-144 | TC25-152 | TC25-160 | TC25-168 | TC25-176 | TC25-184 | REF |
| H | TC25-105 | TC25-113 | TC25-121 | TC25-129 | TC25-137 | TC25-145 | TC25-153 | TC25-161 | TC25-169 | TC25-177 | TC25-185 | NTC |
| Plate PAS-2503 |   |   | Shipped 11/26/2025 |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC25-192 | TC25-201 | TC25-209 | TC25-217 | TC25-225 | TC25-233 | TC25-241 | TC25-250 | TC25-258 | TC25-266 | TC25-274 | EMPTY |
| B | TC25-194 | TC25-202 | TC25-210 | TC25-218 | TC25-226 | TC25-234 | TC25-242 | TC25-251 | TC25-259 | TC25-267 | TC25-275 | EMPTY |
| C | TC25-195 | TC25-203 | TC25-211 | TC25-219 | TC25-227 | TC25-235 | TC25-243 | TC25-252 | TC25-260 | TC25-268 | EMPTY | EMPTY |
| D | TC25-196 | TC25-204 | TC25-212 | TC25-220 | TC25-228 | TC25-236 | TC25-244 | TC25-253 | TC25-261 | TC25-269 | EMPTY | EMPTY |
| E | TC25-197 | TC25-205 | TC25-213 | TC25-221 | TC25-229 | TC25-237 | TC25-245 | TC25-254 | TC25-262 | TC25-270 | EMPTY | EMPTY |
| F | TC25-198 | TC25-206 | TC25-214 | TC25-222 | TC25-230 | TC25-238 | TC25-246 | TC25-255 | TC25-263 | TC25-271 | EMPTY | EMPTY |
| G | TC25-199 | TC25-207 | TC25-215 | TC25-223 | TC25-231 | TC25-239 | TC25-248 | TC25-256 | TC25-264 | TC25-272 | EMPTY | REF |
| H | TC25-200 | TC25-208 | TC25-216 | TC25-224 | TC25-232 | TC25-240 | TC25-249 | TC25-257 | TC25-265 | TC25-273 | EMPTY | NTC |

**Sheet: Palouse bridge**

| Plate PAS-B01 |   |   | Shipped 11/26/2024 |   |   | Second clips from archive, layout as KM-2202 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC22-096 | TC22-104 | TC22-112 | TC22-121 | TC22-129 | TC22-137 | TC22-145 | TC22-154 | TC22-162 | TC22-170 | TC22-178 | TC22-186 |
| B | TC22-097 | TC22-105 | TC22-113 | TC22-122 | TC22-130 | TC22-138 | TC22-146 | TC22-155 | TC22-163 | TC22-171 | TC22-179 | TC22-187 |
| C | TC22-098 | TC22-106 | TC22-114 | TC22-123 | TC22-131 | TC22-139 | TC22-147 | TC22-156 | TC22-164 | TC22-172 | TC22-180 | TC22-188 |
| D | TC22-099 | TC22-107 | TC22-115 | TC22-124 | TC22-132 | TC22-140 | TC22-148 | TC22-157 | TC22-165 | TC22-173 | TC22-181 | TC22-189 |
| E | TC22-100 | TC22-108 | TC22-116 | TC22-125 | TC22-133 | TC22-141 | TC22-149 | TC22-158 | TC22-166 | TC22-174 | TC22-182 | TC22-190 |
| F | TC22-101 | TC22-109 | TC22-117 | TC22-126 | TC22-134 | TC22-142 | TC22-150 | TC22-159 | TC22-167 | TC22-175 | TC22-183 | TC22-191 |
| G | TC22-102 | TC22-110 | TC22-118 | TC22-127 | TC22-135 | TC22-143 | TC22-151 | TC22-160 | TC22-168 | TC22-176 | TC22-184 | REF |
| H | TC22-103 | TC22-111 | TC22-119 | TC22-128 | TC22-136 | TC22-144 | TC22-153 | TC22-161 | TC22-169 | TC22-177 | TC22-185 | NTC |
| Plate PAS-B02 |   |   | Shipped 11/26/2024 |   |   | Second clips from archive, layout as KM-2301 |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | TC23-001 | TC23-009 | TC23-017 | TC23-026 | TC23-035 | TC23-043 | TC23-052 | TC23-060 | TC23-068 | TC23-076 | TC23-084 | TC23-092 |
| B | TC23-002 | TC23-010 | TC23-018 | TC23-027 | TC23-036 | TC23-045 | TC23-053 | TC23-061 | TC23-069 | TC23-077 | TC23-085 | TC23-093 |
| C | TC23-003 | TC23-011 | TC23-019 | TC23-028 | TC23-037 | TC23-046 | TC23-054 | TC23-062 | TC23-070 | TC23-078 | TC23-086 | TC23-094 |
| D | TC23-004 | TC23-012 | TC23-020 | TC23-030 | TC23-038 | TC23-047 | TC23-055 | TC23-063 | TC23-071 | TC23-079 | TC23-087 | TC23-095 |
| E | TC23-005 | TC23-013 | TC23-022 | TC23-031 | TC23-039 | TC23-048 | TC23-056 | TC23-064 | TC23-072 | TC23-080 | TC23-088 | TC23-096 |
| F | TC23-006 | TC23-014 | TC23-023 | TC23-032 | TC23-040 | TC23-049 | TC23-057 | TC23-065 | TC23-073 | TC23-081 | TC23-089 | TC23-097 |
| G | TC23-007 | TC23-015 | TC23-024 | TC23-033 | TC23-041 | TC23-050 | TC23-058 | TC23-066 | TC23-074 | TC23-082 | TC23-090 | REF |
| H | TC23-008 | TC23-016 | TC23-025 | TC23-034 | TC23-042 | TC23-051 | TC23-059 | TC23-067 | TC23-075 | TC23-083 | TC23-091 | NTC |

## 07\_lab\_run\_log.csv

[Open the file](inputs/07_lab_run_log.csv) · CSV table, 2 KB

| plate | lab | received | run\_date | reagent\_lot | instrument | analyst | samples | controls | remarks |
|---|---|---|---|---|---|---|---|---|---|
| KM-1901 | Kachemak Molecular | 2019-11-30 | 2020-01-14 | FL18-442 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-1902 | Kachemak Molecular | 2019-12-01 | 2020-01-21 | FL18-442 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2001 | Kachemak Molecular | 2020-11-30 | 2021-01-11 | FL20-015 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass | ROX normalised, 2 fields re-imaged |
| KM-2002 | Kachemak Molecular | 2020-12-04 | 2021-01-20 | FL20-015 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2101 | Kachemak Molecular | 2021-11-30 | 2022-01-12 | FL20-015 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2102 | Kachemak Molecular | 2021-12-03 | 2022-02-05 | FL21-107 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass | held 2 wks for reagent back-order |
| KM-2201 | Kachemak Molecular | 2022-12-01 | 2023-01-13 | FL21-107 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2202 | Kachemak Molecular | 2022-12-03 | 2023-01-20 | FL21-107 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2301 | Kachemak Molecular | 2023-12-01 | 2024-01-14 | FL22-093 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| KM-2302 | Kachemak Molecular | 2023-11-30 | 2024-01-23 | FL22-093 | Biomark HD | A. Grant | 94 | 1 REF pass; 1 NTC pass |   |
| PAS-2401 | Palouse Amplicon Services | 2024-11-28 | 2025-01-15 | GT24-311 | NextSeq 2000 | C. Wilson | 94 | 1 REF pass; 1 NTC pass |   |
| PAS-2402 | Palouse Amplicon Services | 2024-12-02 | 2025-01-16 | GT24-311 | NextSeq 2000 | R. Banks | 94 | 1 REF pass; 1 NTC pass | library re-quantified |
| PAS-2403 | Palouse Amplicon Services | 2024-12-02 | 2025-01-17 | GT24-311 | NextSeq 2000 | C. Wilson | 94 | 1 REF pass; 1 NTC pass |   |
| PAS-2501 | Palouse Amplicon Services | 2025-12-02 | 2026-01-15 | GT25-284 | NextSeq 2000 | R. Banks | 94 | 1 REF pass; 1 NTC pass |   |
| PAS-2502 | Palouse Amplicon Services | 2025-11-30 | 2026-01-16 | GT25-284 | NextSeq 2000 | R. Banks | 94 | 1 REF pass; 1 NTC pass |   |
| PAS-2503 | Palouse Amplicon Services | 2025-12-01 | 2026-01-17 | GT25-284 | NextSeq 2000 | C. Wilson | 82 | 1 REF pass; 1 NTC pass | part plate |
| PAS-B01 | Palouse Amplicon Services | 2024-11-30 | 2025-01-14 | GT24-311 | NextSeq 2000 | C. Wilson | 94 | 1 REF pass; 1 NTC pass | archive clips |
| PAS-B02 | Palouse Amplicon Services | 2024-11-30 | 2025-01-14 | GT24-311 | NextSeq 2000 | R. Banks | 94 | 1 REF pass; 1 NTC pass | archive clips |

## 08\_panel\_manifests.xlsx

[Open the file](inputs/08_panel_manifests.xlsx) · Excel workbook, 17 KB

**Sheet: Kachemak v1**

| Kachemak Molecular - OKI-96 assay list, rev 5 (June 2021) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Strand = strand of the reported bases relative to Okis\_V2. Flanking sequence withheld (supplier licence). |   |   |   |   |   |   |
| assay | VIC base | FAM base | strand | in use from | in use to | note |
| OkiSEX\_sdY1 | X | Y |   | 2019-01 |   | sdY presence/absence, control amplicon = X |
| Oki\_100163-1088 | T | C | - | 2019-01 |   |   |
| Oki\_100166-1032 | C | G | + | 2019-01 |   |   |
| Oki\_100401-616 | C | A | - | 2019-01 |   |   |
| Oki\_100632-700 | A | C | + | 2019-01 |   |   |
| Oki\_100997-1002 | G | C | + | 2019-01 |   |   |
| Oki\_101164-868 | G | A | - | 2019-01 |   |   |
| Oki\_101272-48 | G | A | - | 2019-01 |   |   |
| Oki\_101332-607 | A | G | - | 2019-01 |   |   |
| Oki\_101513-674 | A | C | - | 2019-01 |   |   |
| Oki\_102102-1025 | G | C | + | 2019-01 |   |   |
| Oki\_102174-1105 | A | G | + | 2019-01 |   |   |
| Oki\_102440-912 | T | C | - | 2019-01 |   |   |
| Oki\_103972-100 | A | G | + | 2019-01 |   |   |
| Oki\_105190-381 | T | C | + | 2019-01 |   |   |
| Oki\_105627-68 | A | G | - | 2019-01 |   |   |
| Oki\_106474-720 | A | G | - | 2019-01 |   |   |
| Oki\_106872-790 | A | G | - | 2019-01 |   |   |
| Oki\_107583-1170 | T | C | + | 2019-01 |   |   |
| Oki\_108134-499 | T | A | + | 2019-01 |   |   |
| Oki\_108218-363 | A | G | - | 2019-01 |   |   |
| Oki\_109436-1100 | C | A | + | 2019-01 |   |   |
| Oki\_109745-956 | A | G | - | 2019-01 |   |   |
| Oki\_110059-383 | A | G | - | 2019-01 |   |   |
| Oki\_110281-648 | A | T | + | 2019-01 |   |   |
| Oki\_110461-78 | A | G | - | 2019-01 |   |   |
| Oki\_110842-365 | C | T | + | 2019-01 |   |   |
| Oki\_110873-746 | C | T | + | 2019-01 |   |   |
| Oki\_110902-706 | G | A | + | 2019-01 |   |   |
| Oki\_110996-790 | T | C | - | 2019-01 |   |   |
| Oki\_111812-899 | T | A | - | 2019-01 |   |   |
| Oki\_112031-1043 | C | A | - | 2019-01 |   |   |
| Oki\_113393-174 | A | G | + | 2019-01 |   |   |
| Oki\_113439-91 | T | C | - | 2019-01 |   |   |
| Oki\_113659-729 | T | G | + | 2019-01 |   |   |
| Oki\_113747-1094 | G | A | + | 2019-01 |   |   |
| Oki\_114237-650 | A | G | - | 2019-01 |   |   |
| Oki\_114656-823 | C | T | + | 2019-01 |   |   |
| Oki\_114962-807 | T | C | - | 2019-01 |   |   |
| Oki\_115366-986 | C | T | - | 2019-01 |   |   |
| Oki\_116371-981 | G | A | + | 2019-01 |   |   |
| Oki\_116665-85 | C | T | + | 2019-01 |   |   |
| Oki\_117514-926 | G | A | + | 2019-01 |   |   |
| Oki\_117774-60 | G | T | + | 2019-01 |   |   |
| Oki\_118141-504 | T | C | - | 2019-01 |   |   |
| Oki\_118414-426 | C | T | - | 2019-01 |   |   |
| Oki\_119033-660 | T | C | + | 2019-01 |   |   |
| Oki\_119058-518 | A | G | + | 2019-01 |   |   |
| Oki\_119367-853 | A | G | + | 2019-01 |   |   |
| Oki\_119784-843 | A | G | - | 2019-01 |   |   |
| Oki\_120134-1170 | G | A | - | 2019-01 |   |   |
| Oki\_120264-732 | A | G | - | 2019-01 |   |   |
| Oki\_120539-905 | G | T | + | 2019-01 |   |   |
| Oki\_121241-1053 | G | A | - | 2019-01 |   |   |
| Oki\_121243-967 | C | G | - | 2019-01 |   |   |
| Oki\_121480-457 | A | G | + | 2019-01 |   |   |
| Oki\_121750-286 | C | T | + | 2019-01 |   |   |

… (40 more rows in the original file)

**Sheet: Palouse v2**

| Palouse Amplicon Services - OkiGT-192 panel manifest, v2.1 (Sept 2024) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bases are reported on the strand shown, relative to Okis\_V2. |   |   |   |   |   |   |
| locus | chrom | position | base\_1 | base\_2 | strand | v1 assay (if carried over) |
| OkiGT\_01\_3955109 | LG01 | 3955109 | T | A | - |   |
| OkiGT\_01\_7779887 | LG01 | 7779887 | A | G | + | Oki\_96716-970 |
| OkiGT\_01\_17294565 | LG01 | 17294565 | C | A | + |   |
| OkiGT\_01\_17460030 | LG01 | 17460030 | T | C | + |   |
| OkiGT\_01\_17702136 | LG01 | 17702136 | A | C | + |   |
| OkiGT\_01\_30548481 | LG01 | 30548481 | A | G | + |   |
| OkiGT\_02\_26938672 | LG02 | 26938672 | A | T | + |   |
| OkiGT\_02\_46536189 | LG02 | 46536189 | T | C | - | Oki\_110996-790 |
| OkiGT\_02\_48806882 | LG02 | 48806882 | G | A | + | Oki\_97193-231 |
| OkiGT\_03\_7847629 | LG03 | 7847629 | A | G | + |   |
| OkiGT\_03\_11611504 | LG03 | 11611504 | G | T | + |   |
| OkiGT\_03\_16415246 | LG03 | 16415246 | G | T | + |   |
| OkiGT\_03\_43021274 | LG03 | 43021274 | G | T | + |   |
| OkiGT\_03\_51071701 | LG03 | 51071701 | G | A | - | Oki\_128740-1033 |
| OkiGT\_03\_51292379 | LG03 | 51292379 | T | C | + | Oki\_101164-868 |
| OkiGT\_03\_55798791 | LG03 | 55798791 | T | G | + | Oki\_101513-674 |
| OkiGT\_04\_32005661 | LG04 | 32005661 | A | G | - |   |
| OkiGT\_04\_32063459 | LG04 | 32063459 | C | A | - | Oki\_112031-1043 |
| OkiGT\_04\_50590215 | LG04 | 50590215 | G | A | + |   |
| OkiGT\_04\_56355114 | LG04 | 56355114 | A | G | + |   |
| OkiGT\_05\_490524 | LG05 | 490524 | G | A | + |   |
| OkiGT\_05\_5900220 | LG05 | 5900220 | T | C | - | Oki\_110902-706 |
| OkiGT\_05\_30480996 | LG05 | 30480996 | A | C | - |   |
| OkiGT\_05\_31637158 | LG05 | 31637158 | G | A | + |   |
| OkiGT\_05\_32704235 | LG05 | 32704235 | A | G | + | Oki\_97964-820 |
| OkiGT\_05\_33135709 | LG05 | 33135709 | G | A | + | Oki\_103972-100 |
| OkiGT\_05\_40471233 | LG05 | 40471233 | G | C | - | Oki\_98780-487 |
| OkiGT\_05\_45585285 | LG05 | 45585285 | C | T | + | Oki\_126773-1014 |
| OkiGT\_05\_48149585 | LG05 | 48149585 | T | C | + |   |
| OkiGT\_06\_18590353 | LG06 | 18590353 | G | C | - | Oki\_121243-967 |
| OkiGT\_06\_24590664 | LG06 | 24590664 | C | T | + | Oki\_109745-956 |
| OkiGT\_06\_37406214 | LG06 | 37406214 | T | C | + |   |
| OkiGT\_06\_49021573 | LG06 | 49021573 | C | G | + | Oki\_102102-1025 |
| OkiGT\_06\_58375202 | LG06 | 58375202 | C | T | + |   |
| OkiGT\_07\_1703061 | LG07 | 1703061 | A | G | + | Oki\_123293-1180 |
| OkiGT\_07\_4682861 | LG07 | 4682861 | A | G | + |   |
| OkiGT\_07\_5019106 | LG07 | 5019106 | T | C | + | Oki\_119784-843 |
| OkiGT\_07\_21325378 | LG07 | 21325378 | T | C | - | Oki\_125455-816 |
| OkiGT\_07\_30076037 | LG07 | 30076037 | G | T | + |   |
| OkiGT\_07\_32653967 | LG07 | 32653967 | A | C | + |   |
| OkiGT\_07\_40484933 | LG07 | 40484933 | G | A | + |   |
| OkiGT\_07\_46235769 | LG07 | 46235769 | G | A | + |   |
| OkiGT\_08\_882041 | LG08 | 882041 | C | A | + |   |
| OkiGT\_08\_12601363 | LG08 | 12601363 | C | T | + |   |
| OkiGT\_08\_17583410 | LG08 | 17583410 | T | C | - |   |
| OkiGT\_08\_29058295 | LG08 | 29058295 | A | G | + | Oki\_100163-1088 |
| OkiGT\_08\_34803441 | LG08 | 34803441 | A | C | - |   |
| OkiGT\_08\_43039665 | LG08 | 43039665 | C | A | + |   |
| OkiGT\_08\_48134097 | LG08 | 48134097 | T | C | + | Oki\_114237-650 |
| OkiGT\_08\_50062870 | LG08 | 50062870 | G | T | + |   |
| OkiGT\_08\_53436493 | LG08 | 53436493 | C | T | - | Oki\_128519-256 |
| OkiGT\_09\_6860801 | LG09 | 6860801 | C | T | + | Oki\_130043-790 |
| OkiGT\_09\_21840738 | LG09 | 21840738 | T | C | - |   |
| OkiGT\_09\_27478185 | LG09 | 27478185 | C | T | - |   |
| OkiGT\_09\_37341260 | LG09 | 37341260 | T | C | + |   |
| OkiGT\_09\_50124405 | LG09 | 50124405 | T | G | + |   |
| OkiGT\_09\_55568554 | LG09 | 55568554 | A | T | - | Oki\_108134-499 |

… (135 more rows in the original file)

## 09\_kachemak\_v1\_calls\_2019-2023.csv

[Open the file](inputs/09_kachemak_v1_calls_2019-2023.csv) · CSV table, 395 KB

| Plate | Well | SampleID | Oki\_113439-91 | Oki\_97006-185 | Oki\_115366-986 | Oki\_96641-845 | Oki\_98780-487 | Oki\_111812-899 | Oki\_107583-1170 | Oki\_117774-60 | Oki\_128248-414 | Oki\_96716-970 | Oki\_106872-790 | Oki\_118414-426 | Oki\_96729-125 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KM-1901 | A1 | TC19\_001 | T:T | C:T | C:C | C:T | C:G | T:T | C:C | G:G | T:T | C:T | A:A | T:T | G:G |
| KM-1901 | B1 | TC19\_002 | T:T | C:T | C:C | C:T | C:C | T:T | C:C | G:T | C:T | T:T | A:A | T:T | G:G |
| KM-1901 | C1 | TC19\_003 | C:T | C:T | C:C | C:T | C:C | A:T | C:C | T:T | T:T | C:T | A:A | C:T | G:G |
| KM-1901 | D1 | TC19\_004 | T:T | T:T | C:T | T:T | C:C | T:T | C:C | G:T | T:T | T:T | A:A | C:T | A:A |
| KM-1901 | E1 | TC19\_005 | T:T | T:T | C:C | C:T | No Call | T:T | No Call | T:T | C:T | T:T | A:G | C:T | A:A |
| KM-1901 | F1 | TC19\_006 | T:T | T:T | C:T | T:T | C:C | A:T | C:T | T:T | T:T | T:T | A:A | T:T | G:G |
| KM-1901 | G1 | TC19\_007 | T:T | C:C | C:C | C:T | C:C | A:T | C:T | G:G | C:T | C:T | A:A | No Call | No Call |
| KM-1901 | H1 | TC19\_008 | T:T | C:T | C:C | C:T | C:G | A:T | C:T | T:T | T:T | T:T | A:A | C:T | A:A |
| KM-1901 | A2 | TC19\_009 | T:T | T:T | C:T | T:T | C:C | A:T | C:T | G:G | C:T | T:T | G:G | C:C | G:G |
| KM-1901 | B2 | TC19\_010 | C:T | T:T | C:T | C:C | C:C | T:T | C:C | T:T | C:T | C:C | A:A | C:T | G:G |
| KM-1901 | C2 | TC19\_011 | C:T | C:T | C:T | T:T | G:G | T:T | C:C | G:T | T:T | T:T | A:A | T:T | A:G |
| KM-1901 | D2 | TC19\_012 | T:T | T:T | C:C | C:T | C:G | A:T | T:T | G:T | T:T | C:T | A:A | C:T | A:G |
| KM-1901 | E2 | TC19\_013 | C:T | T:T | C:C | C:T | C:G | A:A | C:C | G:T | C:T | C:T | A:A | C:T | A:G |
| KM-1901 | F2 | TC19\_014 | C:C | C:T | No Call | T:T | C:C | T:T | C:C | G:T | T:T | T:T | A:G | C:T | G:G |
| KM-1901 | G2 | TC19\_015 | C:T | T:T | C:T | C:T | C:C | T:T | C:T | G:G | T:T | C:T | A:G | C:T | G:G |
| KM-1901 | H2 | TC19\_016 | T:T | C:T | C:C | C:C | C:C | A:T | C:C | T:T | C:T | C:T | A:A | C:C | A:G |
| KM-1901 | A3 | TC19\_017 | C:T | T:T | C:C | T:T | G:G | T:T | C:C | T:T | T:T | C:T | No Call | C:T | G:G |
| KM-1901 | B3 | TC19\_018 | T:T | T:T | T:T | C:T | C:G | A:A | C:C | T:T | C:T | C:T | A:A | C:T | A:G |
| KM-1901 | C3 | TC19\_019 | C:T | C:T | C:T | C:C | C:G | A:T | C:T | G:G | T:T | C:T | A:A | C:T | A:G |
| KM-1901 | D3 | TC19\_020 | C:T | C:T | C:C | C:T | C:C | T:T | C:C | G:G | T:T | T:T | G:G | C:C | G:G |
| KM-1901 | E3 | TC19\_021 | T:T | T:T | C:C | C:T | G:G | T:T | C:C | G:G | T:T | T:T | No Call | C:T | G:G |
| KM-1901 | F3 | TC19\_022 | C:T | T:T | C:C | T:T | C:C | T:T | C:T | G:T | C:C | C:T | A:A | C:T | G:G |
| KM-1901 | G3 | TC19\_024 | T:T | T:T | C:C | C:T | C:G | A:T | C:T | G:T | C:T | T:T | A:A | C:C | G:G |
| KM-1901 | H3 | TC19\_025 | T:T | C:T | C:C | C:T | C:C | T:T | C:T | G:T | No Call | C:T | A:G | C:T | G:G |
| KM-1901 | A4 | TC19\_026 | No Call | C:T | C:C | C:T | C:G | A:A | T:T | G:T | T:T | C:T | G:G | C:C | G:G |
| KM-1901 | B4 | TC19\_027 | C:T | C:T | C:T | C:T | C:G | A:T | C:C | G:T | C:T | C:T | A:G | C:T | A:G |
| KM-1901 | C4 | TC19\_028 | T:T | T:T | C:C | T:T | C:G | T:T | C:C | G:T | C:T | C:T | A:A | C:C | A:G |
| KM-1901 | D4 | TC19\_029 | T:T | T:T | C:C | T:T | C:C | A:T | C:C | G:T | C:T | No Call | A:A | C:T | A:G |
| KM-1901 | E4 | TC19\_030 | T:T | T:T | C:T | C:C | G:G | A:T | C:C | T:T | T:T | No Call | A:A | C:T | G:G |
| KM-1901 | F4 | TC19\_031 | T:T | T:T | C:T | T:T | C:C | A:T | C:T | T:T | T:T | C:T | A:G | C:C | A:G |
| KM-1901 | G4 | TC19\_032 | T:T | C:T | C:T | C:T | G:G | A:T | C:C | T:T | C:T | T:T | A:A | T:T | A:G |
| KM-1901 | H4 | TC19\_033 | T:T | T:T | C:T | C:C | G:G | A:T | C:C | T:T | T:T | C:T | A:G | C:C | A:G |
| KM-1901 | A5 | TC19\_034 | C:T | T:T | C:T | T:T | C:G | T:T | C:C | T:T | T:T | T:T | A:A | C:C | G:G |
| KM-1901 | B5 | TC19\_035 | C:T | C:T | C:T | C:T | C:C | A:T | C:T | G:G | T:T | T:T | A:A | C:C | G:G |
| KM-1901 | C5 | TC19\_036 | T:T | T:T | C:C | T:T | C:C | A:T | C:C | G:T | T:T | C:T | A:G | C:C | A:G |
| KM-1901 | D5 | TC19\_037 | C:T | T:T | C:T | T:T | C:C | T:T | C:T | G:G | C:T | C:T | A:A | C:T | A:G |
| KM-1901 | E5 | TC19\_038 | T:T | T:T | C:C | C:C | C:G | A:A | C:T | T:T | T:T | T:T | A:A | C:C | A:G |
| KM-1901 | F5 | TC19\_039 | C:T | C:T | C:T | C:T | C:G | A:T | C:C | T:T | T:T | T:T | A:G | T:T | A:G |
| KM-1901 | G5 | TC19\_040 | T:T | T:T | C:C | C:T | C:G | T:T | C:C | T:T | T:T | C:C | A:A | T:T | A:A |
| KM-1901 | H5 | TC19\_041 | No Call | T:T | C:C | No Call | C:C | A:A | C:C | No Call | No Call | T:T | No Call | T:T | A:G |
| KM-1901 | A6 | TC19\_042 | T:T | T:T | C:C | C:T | C:G | A:T | C:T | G:T | C:T | C:C | A:A | C:T | G:G |
| KM-1901 | B6 | TC19\_043 | T:T | C:T | C:T | T:T | C:G | A:T | C:T | G:G | C:T | C:T | A:A | C:T | A:A |
| KM-1901 | C6 | TC19\_044 | T:T | T:T | C:T | C:T | C:C | A:T | C:C | G:T | C:T | C:T | A:A | C:T | A:A |
| KM-1901 | D6 | TC19\_045 | C:T | C:T | C:C | T:T | G:G | T:T | C:T | G:T | C:T | T:T | A:A | C:T | G:G |
| KM-1901 | E6 | TC19\_046 | T:T | C:T | C:C | T:T | C:C | A:T | C:T | G:T | C:T | C:C | A:A | C:T | G:G |
| KM-1901 | F6 | TC19\_047 | C:T | C:T | T:T | T:T | C:G | A:A | C:C | T:T | C:T | C:T | A:G | C:T | G:G |
| KM-1901 | G6 | TC19\_048 | C:T | C:T | C:C | C:T | C:C | A:T | C:C | T:T | T:T | C:T | A:A | T:T | G:G |
| KM-1901 | H6 | TC19\_049 | C:T | C:T | C:C | C:T | C:C | T:T | C:C | T:T | C:T | T:T | A:G | C:C | A:A |
| KM-1901 | A7 | TC19\_050 | C:T | C:T | C:C | T:T | G:G | A:T | C:T | T:T | T:T | T:T | A:G | C:T | A:G |
| KM-1901 | B7 | TC19\_051 | T:T | T:T | C:C | C:T | G:G | A:T | C:C | G:T | C:T | C:C | A:G | C:T | G:G |
| KM-1901 | C7 | TC19\_053 | T:T | T:T | T:T | C:C | G:G | A:T | C:C | No Call | No Call | C:T | A:A | C:C | A:G |
| KM-1901 | D7 | TC19\_054 | C:T | T:T | C:C | C:T | C:C | A:T | No Call | G:T | T:T | No Call | A:A | C:C | A:G |
| KM-1901 | E7 | TC19\_055 | C:T | T:T | C:C | C:T | C:C | T:T | C:T | T:T | T:T | C:C | A:A | T:T | G:G |
| KM-1901 | F7 | TC19\_056 | C:T | C:T | C:C | T:T | C:G | T:T | C:C | T:T | T:T | C:T | A:A | T:T | G:G |
| KM-1901 | G7 | TC19\_057 | C:T | T:T | C:T | C:T | C:G | A:T | C:T | G:T | C:T | T:T | A:G | T:T | G:G |
| KM-1901 | H7 | TC19\_058 | C:T | T:T | C:T | C:T | C:G | A:T | C:C | T:T | C:T | T:T | A:G | T:T | A:G |
| KM-1901 | A8 | TC19\_059 | T:T | C:T | C:T | C:T | C:G | A:A | C:C | T:T | T:T | C:T | A:A | T:T | A:G |
| KM-1901 | B8 | TC19\_060 | T:T | C:T | C:C | C:T | C:G | T:T | T:T | T:T | T:T | C:C | A:A | C:C | G:G |
| KM-1901 | C8 | TC19\_061 | C:C | C:T | C:C | C:C | G:G | T:T | C:C | G:T | T:T | C:T | A:A | C:T | G:G |

… (901 more rows and more columns in the original file)

## 10\_palouse\_v2\_calls\_2024-2025.csv

[Open the file](inputs/10_palouse_v2_calls_2024-2025.csv) · CSV table, 455 KB

| plate | well | total\_reads | on\_target\_reads | OkiGT\_01\_3955109 | OkiGT\_01\_7779887 | OkiGT\_01\_17294565 | OkiGT\_01\_17460030 | OkiGT\_01\_17702136 | OkiGT\_01\_30548481 | OkiGT\_02\_26938672 | OkiGT\_02\_46536189 | OkiGT\_02\_48806882 | OkiGT\_03\_7847629 | OkiGT\_03\_11611504 | OkiGT\_03\_16415246 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAS-2401 | A1 | 207709 | 138335 | AT | AA | AC | TT | AC | 00 | AA | TT | GG | AA | GT | GT |
| PAS-2401 | A2 | 153390 | 90133 | TT | AA | AA | CT | AA | AG | AA | TT | AG | AA | GG | TT |
| PAS-2401 | A3 | 221958 | 149575 | AT | AA | CC | CT | AC | AG | AA | CT | GG | AA | GT | GT |
| PAS-2401 | A4 | 166828 | 108387 | TT | AG | AC | TT | AA | AG | AA | CT | GG | AA | GG | GG |
| PAS-2401 | A5 | 223650 | 143575 | AT | AG | AC | TT | AA | AG | AA | TT | GG | AG | TT | TT |
| PAS-2401 | A6 | 156508 | 92545 | AT | AA | CC | CT | AA | GG | AT | TT | GG | GG | GG | GG |
| PAS-2401 | A7 | 164806 | 100937 | AT | AG | AA | CT | AA | AG | AA | CC | AG | AA | GT | TT |
| PAS-2401 | A8 | 143636 | 96711 | AT | AA | AC | CT | AA | AG | AA | TT | AG | AG | GT | TT |
| PAS-2401 | A9 | 185137 | 121182 | AT | AA | CC | TT | AC | AG | TT | TT | GG | AA | TT | GT |
| PAS-2401 | A10 | 144396 | 91533 | TT | AA | CC | CT | AC | AG | AT | TT | GG | AG | GT | GT |
| PAS-2401 | A11 | 171278 | 112135 | TT | AA | AA | TT | AA | GG | AA | TT | AA | AA | GG | GT |
| PAS-2401 | A12 | 160786 | 104027 | TT | AA | AC | TT | AA | GG | AA | CT | AG | AA | TT | GT |
| PAS-2401 | B1 | 168194 | 102113 | AA | AG | CC | CT | AA | AG | TT | CT | GG | AG | GG | GG |
| PAS-2401 | B2 | 168861 | 114522 | AT | AA | CC | CT | AA | AG | AA | CC | GG | AA | GT | GG |
| PAS-2401 | B3 | 140004 | 92749 | AT | AA | CC | CT | AC | AG | AA | TT | GG | AA | GT | GT |
| PAS-2401 | B4 | 165879 | 111723 | AA | AG | AA | TT | AA | AG | AT | TT | AG | AA | TT | GG |
| PAS-2401 | B5 | 183631 | 127156 | AT | AA | AC | CT | AC | AA | AT | CT | GG | AG | GT | GG |
| PAS-2401 | B6 | 195371 | 116387 | AT | AG | CC | TT | AA | AG | AA | CT | AG | AA | TT | GT |
| PAS-2401 | B7 | 196940 | 138840 | AT | AG | AC | TT | AA | AA | AA | TT | GG | AA | GT | TT |
| PAS-2401 | B8 | 192388 | 133625 | AT | AA | AC | CT | AC | AA | AT | 00 | AG | AG | TT | GT |
| PAS-2401 | B9 | 189029 | 117065 | TT | AA | CC | TT | AA | GG | AT | CC | GG | AA | GT | GT |
| PAS-2401 | B10 | 166792 | 101398 | AA | AG | AC | TT | AA | AG | TT | CT | AG | AA | GT | GT |
| PAS-2401 | B11 | 199032 | 136799 | TT | AA | AC | TT | AA | GG | AA | CT | GG | AA | GT | GG |
| PAS-2401 | B12 | 202799 | 137465 | AT | AA | CC | CT | AC | AG | AA | TT | AG | AG | GG | GT |
| PAS-2401 | C1 | 161649 | 96268 | AT | AA | CC | CT | AA | AG | AA | CT | AG | AG | GT | GG |
| PAS-2401 | C2 | 190770 | 117924 | AT | AG | AC | CT | AC | GG | AT | CT | GG | AA | GG | GG |
| PAS-2401 | C3 | 220689 | 154619 | TT | AA | CC | TT | AA | AG | TT | TT | AG | AA | GT | GG |
| PAS-2401 | C4 | 162861 | 97445 | AT | AG | AC | CT | AA | AG | AA | CT | GG | AA | GG | GT |
| PAS-2401 | C5 | 132078 | 89312 | AT | AA | CC | CT | AA | AA | AT | CT | GG | AA | GG | GG |
| PAS-2401 | C6 | 107974 | 68024 | TT | 00 | AC | TT | AA | AA | AA | TT | AG | AA | GT | TT |
| PAS-2401 | C7 | 218946 | 134645 | AA | AA | AC | CT | AC | AG | AA | CC | AG | AA | GT | GT |
| PAS-2401 | C8 | 167322 | 107753 | AT | AG | AA | TT | AA | AA | AT | TT | GG | AG | GG | GT |
| PAS-2401 | C9 | 153437 | 106647 | AT | AA | CC | TT | AA | AA | AA | TT | GG | AA | GG | GT |
| PAS-2401 | C10 | 170025 | 113963 | TT | AG | AC | CT | AA | GG | AT | CT | GG | AA | GT | GG |
| PAS-2401 | C11 | 114763 | 76946 | AT | GG | AC | CT | AA | AA | AA | TT | AG | AG | GT | GT |
| PAS-2401 | C12 | 122615 | 77092 | TT | AG | CC | CT | AC | AG | TT | TT | AG | AA | GT | GG |
| PAS-2401 | D1 | 196825 | 114194 | AT | AA | AC | CT | AA | AG | AA | TT | GG | AA | GT | TT |
| PAS-2401 | D2 | 156085 | 104384 | 00 | AA | AC | TT | AC | AG | AT | TT | AG | AG | GG | GG |
| PAS-2401 | D3 | 125842 | 76953 | AT | AA | AA | CT | AA | GG | AT | TT | GG | AA | GG | GG |
| PAS-2401 | D4 | 155712 | 110457 | AT | AG | AA | TT | AA | AA | AA | CT | GG | AA | GG | TT |
| PAS-2401 | D5 | 221859 | 140721 | AT | AA | AA | CT | AA | AG | AA | TT | GG | AA | GG | GT |
| PAS-2401 | D6 | 123917 | 83977 | TT | AG | AC | TT | AC | AG | AT | TT | GG | AG | GG | GT |
| PAS-2401 | D7 | 163600 | 106994 | TT | AG | CC | CT | AA | AG | AA | CT | AG | AA | GG | GG |
| PAS-2401 | D8 | 207657 | 139531 | AA | AA | CC | TT | AC | GG | AT | TT | AG | AG | GT | GT |
| PAS-2401 | D9 | 162511 | 101959 | AT | AG | AC | CT | CC | AA | AA | TT | AG | AG | GT | GT |
| PAS-2401 | D10 | 182299 | 108037 | TT | AA | AC | CT | AA | AG | AT | TT | GG | AA | GT | GT |
| PAS-2401 | D11 | 157397 | 98276 | TT | AA | CC | TT | AA | AG | TT | CC | AG | AG | GT | TT |
| PAS-2401 | D12 | 164649 | 109111 | TT | AA | CC | CT | AA | AG | AT | TT | GG | AA | GG | 00 |
| PAS-2401 | E1 | 180737 | 123741 | AA | AA | AC | TT | AA | AA | AA | TT | AG | AA | GT | TT |
| PAS-2401 | E2 | 168906 | 101482 | 00 | AA | AC | TT | AC | AA | AT | CT | GG | AA | GG | GG |
| PAS-2401 | E3 | 169205 | 116075 | AT | GG | AC | TT | AA | AG | AA | TT | GG | AA | GG | GG |
| PAS-2401 | E4 | 152974 | 89852 | AT | AG | CC | CT | AA | AA | AT | CT | GG | AA | GT | GT |
| PAS-2401 | E5 | 75891 | 53033 | AT | AG | AA | CT | AA | GG | AA | CT | AG | AA | GT | GT |
| PAS-2401 | E6 | 123638 | 85630 | TT | AA | AC | CT | 00 | AA | AT | CT | AG | AG | GT | 00 |
| PAS-2401 | E7 | 185170 | 117916 | TT | AA | AC | TT | AC | AA | TT | CC | AG | AG | TT | GG |
| PAS-2401 | E8 | 178644 | 106153 | AT | AG | CC | CC | AC | AG | AA | TT | AG | AG | GT | GG |
| PAS-2401 | E9 | 161061 | 110933 | TT | AG | CC | TT | AA | AA | AT | TT | AG | GG | TT | TT |
| PAS-2401 | E10 | 181955 | 109678 | AT | GG | AA | CC | AC | AG | AT | CC | AG | AG | TT | GG |
| PAS-2401 | E11 | 180927 | 114449 | AA | GG | AA | TT | AC | AG | AA | CC | GG | AA | GG | GT |

… (709 more rows and more columns in the original file)

## 11\_lab\_correspondence\_2026-07.eml

[Open the file](inputs/11_lab_correspondence_2026-07.eml) · email, 2 KB

```
From: Cynthia Wilson <cwilson@palouseamplicon.com>
To: Layla Morgan <lmorgan@turnagainaquaculture.org>
Cc: Frances Anderson <fanderson@turnagainaquaculture.org>
Date: Thu, 23 Jul 2026 14:22:07 -0700
Subject: RE: RE: OkiGT-192 final calls, manifest, and space on our September plate

Layla,

The combined v2 call file is attached again with the manifest. It covers all eight plates: the two archive plates, three from 2024 and three from 2025. Calls are reported by well, as read on our deck. "00" is no call. Every plate returned one clean blank and one REF that matched our file genotype, so we have closed the order.

Bases are on the strand in the manifest. For the carried-over loci we matched to Kachemak by map position, not by assay chemistry. If you want to merge the two sets you will need Kachemak's strand column, which Albert says is in his list.

On the re-run: we are filling a plate on September 4 and can give TARAA 12 positions at no charge. One fresh clip per position, and please do not send pooled or duplicate clips. Results by September 25. After that our next open plate is in January.

Regards,
Cynthia Wilson
Laboratory Manager, Palouse Amplicon Services, Moscow, Idaho


> On Jul 21, 2026, at 9:40 AM, Albert Grant <agrant@kachemakmolecular.com> wrote:
>
> Layla, Cynthia,
>
> The assay list is attached, rev 5. The call file has not changed since
> we sent it in February 2024. Letters are what the software gives for
> each dye, using the base in our list for that dye.
>
> Oki_95746-893 has no strand in our records. The designer
> has left and the supplier will not release the flanking sequence. We
> retired it after the January 2021 runs and put
> Oki_94370-1075 in its place. "NR" in the file means the
> assay was not on the plate that year.
>
> Reagent lots are in the run log I sent with each plate.
>
> Albert Grant
> Kachemak Molecular, Homer


>> On Jul 20, 2026, at 4:15 PM, Layla Morgan <lmorgan@turnagainaquaculture.org> wrote:
>>
>> Albert, Cynthia,
>>
>> Frances has asked me to collect the final files from both of you. Could
>> you each send the calls and the panel list, and confirm nothing is
>> outstanding?
>>
>> Thank you,
>> Layla Morgan
>> Data Technician, TARAA
```
