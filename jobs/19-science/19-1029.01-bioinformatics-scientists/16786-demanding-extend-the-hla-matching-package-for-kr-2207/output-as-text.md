# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## hlamatch-1.7.0.zip

[Open the file](output/hlamatch-1.7.0.zip) · ZIP archive, 151 KB

```
hlamatch-1.7.0/CHANGELOG.md  (1,379 bytes)
hlamatch-1.7.0/README.md  (6,309 bytes)
hlamatch-1.7.0/pyproject.toml  (516 bytes)
hlamatch-1.7.0/src/hlamatch/__init__.py  (107 bytes)
hlamatch-1.7.0/src/hlamatch/__main__.py  (52 bytes)
hlamatch-1.7.0/src/hlamatch/ard.py  (2,676 bytes)
hlamatch-1.7.0/src/hlamatch/cli.py  (2,017 bytes)
hlamatch-1.7.0/src/hlamatch/cord.py  (2,231 bytes)
hlamatch-1.7.0/src/hlamatch/labs.py  (4,780 bytes)
hlamatch-1.7.0/src/hlamatch/pairing.py  (6,164 bytes)
hlamatch-1.7.0/src/hlamatch/parser.py  (1,881 bytes)
hlamatch-1.7.0/src/hlamatch/reference.py  (1,845 bytes)
hlamatch-1.7.0/src/hlamatch/retype.py  (2,709 bytes)
hlamatch-1.7.0/src/hlamatch/study.py  (16,527 bytes)
hlamatch-1.7.0/src/hlamatch/data/allele_codes.txt  (668 bytes)
hlamatch-1.7.0/src/hlamatch/data/dpb1_tce_groups.csv  (766 bytes)
hlamatch-1.7.0/src/hlamatch/data/hla_g_groups.txt  (3,513 bytes)
hlamatch-1.7.0/src/hlamatch/data/hla_p_groups.txt  (3,190 bytes)
hlamatch-1.7.0/studies/KR-2207/expected/pair_match.csv  (32,627 bytes)
hlamatch-1.7.0/studies/KR-2207/expected/retype_list.csv  (2,019 bytes)
hlamatch-1.7.0/studies/KR-2207/inputs/dna_inventory.csv  (44,717 bytes)
hlamatch-1.7.0/studies/KR-2207/inputs/pairs.csv  (25,215 bytes)
hlamatch-1.7.0/studies/KR-2207/inputs/typing_reports.csv  (801,402 bytes)
hlamatch-1.7.0/tests/test_cord_frozen.py  (1,982 bytes)
hlamatch-1.7.0/tests/test_cord_regression.py  (617 bytes)
hlamatch-1.7.0/tests/test_parser.py  (1,298 bytes)
hlamatch-1.7.0/tests/test_study.py  (10,598 bytes)
hlamatch-1.7.0/tests/regression/cord_expected.csv  (35,318 bytes)
hlamatch-1.7.0/tests/regression/cord_patients.csv  (3,128 bytes)
hlamatch-1.7.0/tests/regression/cord_units.csv  (41,676 bytes)
```

## pair\_match.csv

[Open the file](output/pair_match.csv) · CSV table, 32 KB

| PAIR\_ID | PATIENT\_ID | DONOR\_ID | M\_A | M\_B | M\_C | M\_DRB1 | M\_DQB1 | MATCH10\_LO | MATCH10\_HI | MM\_LOCUS | MM\_DIR | DPB1\_CLASS | GROUP | REPORTS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KR22-0001 | KP37794 | KD75104 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | RCH-26-22501;RCH-25-22523 |
| KR22-0002 | KP36178 | KD95194 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-22-22807;SEV-20-22829 |
| KR22-0005 | KP47364 | KD66045 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | SEV-23-25962;SEV-20-25979 |
| KR22-0006 | KP25926 | KD61288 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-22-31532;SEV-23-31554 |
| KR22-0007 | KP30792 | KD75242 | 2 | 1 | 2 | 2 | 2 | 9 | 9 | B | BOTH | INDETERMINATE | M9 | PVL-06-28547;PVL-06-28567 |
| KR22-0008 | KP28825 | KD68789 | 2 | 2 | 2 | 2 | 1 | 9 | 9 | DQB1 | BOTH | INDETERMINATE | M9 | PVL-06-27970;PVL-06-27981 |
| KR22-0011 | KP39506 | KD87025 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | BOTH | INDETERMINATE | M9 | SEV-23-27742;RCH-19-27765 |
| KR22-0012 | KP10170 | KD89985 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | RCH-26-26483;SEV-21-26504 |
| KR22-0013 | KP24863 | KD70950 | 2 | 2 | 2 | 1 | 1 | 8 | 8 |   |   | INDETERMINATE | EXCL | PVL-06-30897;PVL-06-30911 |
| KR22-0014 | KP40314 | KD94852 | 2 | 0-2 | 2 | 2 | 2 | 8 | 10 |   |   | PERMISSIVE | PENDING | RCH-20-32725;RCH-23-32741 |
| KR22-0015 | KP18853 | KD54501 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | SEV-21-26359;SEV-20-26379 |
| KR22-0016 | KP15513 | KD76036 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | INDETERMINATE | PENDING | RCH-19-34070;SEV-25-34094 |
| KR22-0017 | KP17032 | KD74080 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | HVG | PERMISSIVE | M9 | RCH-22-31373;SEV-20-31392 |
| KR22-0018 | KP45767 | KD93288 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | INDETERMINATE | PENDING | SEV-22-34028;SEV-21-34049 |
| KR22-0019 | KP34891 | KD95836 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | RCH-19-22701;RCH-20-22716 |
| KR22-0020 | KP11419 | KD58752 | 2 | 2 | 2 | 1 | 2 | 9 | 9 | DRB1 | HVG | PERMISSIVE | M9 | RCH-20-28512;SEV-22-28538 |
| KR22-0021 | KP25109 | KD90742 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-24-22308;SEV-22-22326 |
| KR22-0024 | KP27739 | KD81911 | 2 | 2 | 1 | 2 | 2 | 9 | 9 | C | BOTH | INDETERMINATE | M9 | RCH-20-29883;SEV-25-29899 |
| KR22-0027 | KP11476 | KD67900 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-23-24421;SEV-25-24444 |
| KR22-0028 | KP10984 | KD83400 | 2 | 2 | 1 | 1 | 1 | 7 | 7 |   |   | NONPERM\_HVG | EXCL | SEV-21-30355;SEV-24-30380 |
| KR22-0029 | KP22106 | KD61097 | 2 | 1 | 2 | 2 | 2 | 9 | 9 | B | GVH | INDETERMINATE | M9 | PVL-07-28059;PVL-07-28077 |
| KR22-0032 | KP44940 | KD76616 | 1 | 1 | 2 | 1 | 1 | 6 | 6 |   |   | INDETERMINATE | EXCL | RCH-21-30236;SEV-23-30256 |
| KR22-0033 | KP11325 | KD90387 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | GVH | INDETERMINATE | M9 | PVL-07-28975;PVL-07-28992 |
| KR22-0034 | KP25860 | KD96971 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | RCH-21-22136;RCH-20-22158 |
| KR22-0037 | KP45979 | KD75284 | 2 | 2 | 1 | 2 | 2 | 9 | 9 | C | BOTH | INDETERMINATE | M9 | SEV-23-28330;RCH-20-28352 |
| KR22-0039 | KP23429 | KD79572 | 2 | 2 | 1 | 2 | 2 | 9 | 9 | C | BOTH | INDETERMINATE | M9 | PVL-07-32473;PVL-07-32483 |
| KR22-0040 | KP21738 | KD67675 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-23-21789;SEV-22-21807 |
| KR22-0041 | KP42966 | KD71300 | 2 | 2 | 2 | 1 | 2 | 9 | 9 | DRB1 | BOTH | MATCHED | M9 | SEV-22-27553;RCH-21-27575 |
| KR22-0042 | KP13048 | KD83404 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | SEV-24-23866;SEV-21-23891 |
| KR22-0043 | KP43435 | KD58423 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | HVG | NONPERM\_HVG | M9 | RCH-22-28290;RCH-23-28309 |
| KR22-0044 | KP10696 | KD86755 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-24-21707;SEV-22-21728 |
| KR22-0045 | KP16319 | KD88543 | 2 | 2 | 2 | 2 | 1 | 9 | 9 | DQB1 | BOTH | INDETERMINATE | M9 | PVL-07-29669;PVL-07-29681 |
| KR22-0046 | KP43542 | KD52141 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-24-32099;SEV-19-32123 |
| KR22-0047 | KP18911 | KD71908 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | SEV-21-23060;RCH-24-23085 |
| KR22-0048 | KP15522 | KD97996 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_HVG | M10\_DPN\_HVG | RCH-25-26872;SEV-21-26894 |
| KR22-0049 | KP26259 | KD52881 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | SEV-25-32440;RCH-22-32465 |
| KR22-0050 | KP31284 | KD53080 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | SEV-23-25098;SEV-19-25123 |
| KR22-0051 | KP13338 | KD62221 | 2 | 1 | 1 | 2 | 1 | 7 | 7 |   |   | INDETERMINATE | EXCL | RCH-21-30525;SEV-20-30542 |
| KR22-0052 | KP29268 | KD92872 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | RCH-20-21875;RCH-24-21890 |
| KR22-0054 | KP15751 | KD57042 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | RCH-23-26444;RCH-23-26461 |
| KR22-0057 | KP17325 | KD86766 | 2 | 2 | 1 | 2 | 2 | 9 | 9 | C | BOTH | PERMISSIVE | M9 | SEV-20-28155;RCH-21-28178 |
| KR22-0060 | KP32306 | KD69595 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-26-24221;RCH-22-24248 |
| KR22-0062 | KP23241 | KD90372 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | INDETERMINATE | PENDING | RCH-22-33992;SEV-24-34012 |
| KR22-0063 | KP46150 | KD58882 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-25-25058;SEV-22-25075 |
| KR22-0065 | KP22792 | KD76104 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | MATCHED | M10\_DPM | SEV-25-21748;RCH-24-21767 |
| KR22-0066 | KP24564 | KD73878 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | BOTH | INDETERMINATE | M9 | PVL-08-27945;PVL-08-27964 |
| KR22-0067 | KP36976 | KD82330 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-24-24679;SEV-25-24701 |
| KR22-0068 | KP29447 | KD74384 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-23-23514;RCH-20-23540 |
| KR22-0071 | KP40322 | KD96234 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | PERMISSIVE | M10\_DPP | RCH-22-24574;RCH-22-24596 |
| KR22-0073 | KP11547 | KD56887 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_HVG | M10\_DPN\_HVG | SEV-26-26746;RCH-26-26764 |
| KR22-0074 | KP25133 | KD63367 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | RCH-21-25832;SEV-25-25852 |
| KR22-0075 | KP48139 | KD83858 | 2 | 1 | 2 | 1 | 1 | 7 | 7 |   |   | INDETERMINATE | EXCL | PVL-08-30749;PVL-08-30760 |
| KR22-0076 | KP35969 | KD91186 | 2 | 1 | 2 | 2 | 2 | 9 | 9 | B | GVH | INDETERMINATE | M9 | PVL-08-28663;PVL-08-28677 |
| KR22-0077 | KP35334 | KD97223 | 2 | 2 | 2 | 2 | 1 | 9 | 9 | DQB1 | HVG | INDETERMINATE | M9 | RCH-19-29498;RCH-24-29514 |
| KR22-0078 | KP26526 | KD54292 | 1 | 2 | 2 | 2 | 2 | 9 | 9 | A | BOTH | INDETERMINATE | M9 | PVL-09-32489;PVL-09-32506 |
| KR22-0079 | KP23303 | KD64179 | 2 | 1 | 2 | 2 | 2 | 9 | 9 | B | HVG | INDETERMINATE | M9 | PVL-09-28844;PVL-08-28858 |
| KR22-0080 | KP19410 | KD80619 | 2 | 2 | 2 | 1 | 1 | 8 | 8 |   |   | INDETERMINATE | EXCL | PVL-09-31244;PVL-09-31258 |
| KR22-0083 | KP31545 | KD70887 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | SEV-20-26003;SEV-25-26023 |
| KR22-0084 | KP35097 | KD55872 | 2 | 2 | 2 | 2 | 2 | 10 | 10 |   |   | NONPERM\_GVH | M10\_DPN\_GVH | RCH-24-26087;SEV-21-26110 |

… (302 more rows in the original file)

## release\_note.docx

[Open the file](output/release_note.docx) · Word document, 40 KB

**To:** Olga Spencer, Director of Outcomes Research  
**Copy:** Emeka Jones, Biostatistics; Kenneth Perkins, Cord Blood Search Services  
**Date:** 23 October 2026

The new release places 319 of the 361 pairs in a certain group. The other 42 are open: 39 PENDING and 3 HOLD. The November run can settle 32 of them, and that uses all 32 places. The nightly cord search gives the same output as before, byte for byte. While checking it I found a fault that was there already. It affects at least three patients in the 31 August search file. **Kenneth should read action 1 first.**

#### Pairs in each group

| **Group**   | **Meaning**                                   | **Pairs** |
|-------------|-----------------------------------------------|-----------|
| M10_DPM     | 10/10, DPB1 matched                           | 31        |
| M10_DPP     | 10/10, DPB1 permissive                        | 88        |
| M10_DPN_GVH | 10/10, DPB1 non-permissive, graft-versus-host | 33        |
| M10_DPN_HVG | 10/10, DPB1 non-permissive, host-versus-graft | 29        |
| M9          | 9/10                                          | 93        |
| EXCL        | 8/10 or lower, not analysed                   | 45        |
| PENDING     | More than one group still possible            | 39        |
| HOLD        | Reports conflict                              | 3         |
| **Total**   |                                               | **361**   |

Of the 39 PENDING pairs, 22 are 10/10 but lack a DPB1 class, 14 are either 9/10 or 10/10, and 3 may prove to be 8/10 or lower.

#### Decisions and actions

[TABLE]

#### What the repeat typing will and will not settle

**Will settle: 32 pairs (30 PENDING, 2 HOLD).** Each is certain to reach one group whatever the new typing shows, though we cannot say now which group. No other choice of 32 samples settles as many.

**Will not settle: 10 pairs.**

| **Pairs**                   | **Why**                                                                                                                                                                                                                                 |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| KR22-0016, 0018, 0062, 0418 | No place left. Neither person was typed for DPB1, so each pair needs two samples: eight more places in all.                                                                                                                             |
| KR22-0149, 0297, 0365, 0524 | The only DNA left from the patient is from blood taken after transplant, which is the donor’s. New DNA would have to come from cultured fibroblasts or a specimen kept from before transplant. Pair 0297 needs the donor typed as well. |
| KR22-0240                   | No DNA left from the donor (KD71245).                                                                                                                                                                                                   |
| KR22-0305 (HOLD)            | No DNA left from the donor whose reports conflict (KD86051).                                                                                                                                                                            |

The three HOLD subjects are KD86051, KD65563 and KP34485 (pairs KR22-0305, 0344 and 0410). In each, the later report makes a 10/10 pair with the partner and the registration report does not. The registration report is therefore the more likely error, but section 5.6 does not allow a choice between them, so I made none.

#### How I handled what the protocol leaves open

| **Question**                                                  | **What I did**                                                                                                                                 | **Effect**                                                                                                                   |
|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Is a patient’s blood taken after transplant a valid specimen? | No. It is made by the donor’s marrow. I set these reports aside and left such DNA off the list. Cultured fibroblasts are accepted at any date. | 23 reports set aside. All 23 agree with the donor at every locus. Using them would change 14 pairs, five of them to M10_DPM. |
| How does a null allele count?                                 | As no product. The person counts as homozygous for the other allele.                                                                           | 17 pairs have one possible or present. Counting it as expressed would change 14.                                             |
| What can “XX” or “?” be?                                      | Any allele of the family (XX) or the locus (?), including alleles not in the P group extract and null alleles.                                 | Never treated as resolved, even when the extract lists only one allele.                                                      |
| Which way is a DPB1 mismatch non-permissive?                  | Graft-versus-host if the patient has the lower TCE group, host-versus-graft if the donor has. Equal groups are permissive.                     | Decides between the two non-permissive groups.                                                                               |
| What may a HOLD subject’s new typing show?                    | Anything. I assumed nothing from the old reports.                                                                                              | The pair still counts as settled, because the partner is fully typed.                                                        |

#### Checks

A second program, written separately, gave the same result for all 361 pairs and the same 32 samples. Versions 1.6.2 and 1.7.0 gave identical cord output on the CR-0488 set (810 rows) and on 141,343 rows from made-up typings. I tested on Python 3.11 to 3.13, not on the server or on 3.9. The zip includes the coded study files, so please store it accordingly.

## retype\_list.csv

[Open the file](output/retype_list.csv) · CSV table, 2 KB

| LINE | SAMPLE\_ID | SUBJECT\_ID | PAIRS | REASON |
|---|---|---|---|---|
| 1 | BX-03254 | KD94852 | KR22-0014 | B phase not known: 35:01:01G+57:01:01 or 35:03:01G+57:03:01 |
| 2 | BX-03900 | KD53751 | KR22-0113 | DPB1 not typed |
| 3 | BX-04099 | KD71663 | KR22-0140 | B not fully resolved: 08:01,44:KTG |
| 4 | BX-04166 | KD92431 | KR22-0152 | DPB1 not typed |
| 5 | BX-04232 | KD65645 | KR22-0159;KR22-0249 | B not fully resolved: 27:05,07:XX |
| 6 | BX-04317 | KP44049 | KR22-0179 | A not fully resolved: 02:01,24:KTB |
| 7 | BX-04374 | KP24742 | KR22-0187 | DPB1 not typed |
| 8 | BX-04565 | KD64131 | KR22-0217;KR22-0299 | DPB1 not typed |
| 9 | BX-04583 | KP33957 | KR22-0217 | DPB1 not typed |
| 10 | BX-04690 | KD50997 | KR22-0231 | DRB1 second allele not seen: 01:01,? |
| 11 | BX-04753 | KP18994 | KR22-0239 | C not fully resolved: 07:XX,04:01 |
| 12 | BX-04769 | KP11286 | KR22-0190 | B not fully resolved: 35:KTH,39:01 |
| 13 | BX-04809 | KD92882 | KR22-0248 | B not fully resolved: 07:02,51:KTC |
| 14 | BX-04877 | KP31603 | KR22-0255 | DRB1 not fully resolved: 04:KAD,15:01 |
| 15 | BX-04920 | KD50660 | KR22-0267 | DRB1 not fully resolved: 11:KTK,15:01 |
| 16 | BX-04987 | KD93941 | KR22-0278 | A not fully resolved: 01:01,02:KBD |
| 17 | BX-05022 | KD77173 | KR22-0283 | DQB1 not fully resolved: 03:XX,06:02 |
| 18 | BX-05096 | KP14660 | KR22-0299 | DPB1 not typed |
| 19 | BX-05247 | KP13462 | KR22-0317 | DQB1 second allele not seen: 05:01,? |
| 20 | BX-05274 | KD75796 | KR22-0318;KR22-0370 | DPB1 not typed |
| 21 | BX-05327 | KD83139 | KR22-0320 | B not fully resolved: 35:KTH,07:02 |
| 22 | BX-05362 | KP31764 | KR22-0326 | DRB1 not fully resolved: 04:KAD,15:01 |
| 23 | BX-05468 | KD66206 | KR22-0343 | DPB1 not typed |
| 24 | BX-05497 | KP14189 | KR22-0341 | DPB1 phase not known: 02:01:02+04:02:01G or 04:01:01G+05:01:01G |
| 25 | BX-05515 | KD65563 | KR22-0344 | Reports conflict at A, B, DRB1: TDL-16-35137 v SEV-24-35141 |
| 26 | BX-05555 | KP28551 | KR22-0352 | DPB1 not typed |
| 27 | BX-05899 | KD52859 | KR22-0401;KR22-0457 | DPB1 not typed |
| 28 | BX-05908 | KP43805 | KR22-0397 | DPB1 not typed |
| 29 | BX-05924 | KP28719 | KR22-0401 | DPB1 not typed |
| 30 | BX-06028 | KP34485 | KR22-0410 | Reports conflict at A, B, DRB1: TDL-17-35165 v RCH-20-35172 |
| 31 | BX-06338 | KP21554 | KR22-0457 | DPB1 not typed |
| 32 | BX-06864 | KP39501 | KR22-0538 | DPB1 not typed |
