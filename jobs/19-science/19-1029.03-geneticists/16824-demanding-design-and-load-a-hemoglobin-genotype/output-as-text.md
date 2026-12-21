# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## hgr2.sqlite

[Open the file](output/hgr2.sqlite) · SQLite database, 1.9 MB

**Table: build\_setting** (5 rows)

| name | value | note |
|---|---|---|
| as\_of\_date | 2026-06-01 | Date used for consent and age (requirements section 5). Change here and every view follows. |
| requirements | HGR-2 requirements v0.7, 30 April 2026 |   |
| work\_order | WO-26-0518 |   |
| registry\_export\_date | 2026-05-11 |   |
| hbb\_reference | NC\_000011.10 (GRCh38.p14); NM\_000518.5 (MANE Select) | All HBB descriptions were checked against HBB\_reference\_GRCh38.txt |

**Table: source\_file** (8 rows)

| source\_file\_id | file\_name | owner | sha256 | data\_rows | note |
|---|---|---|---|---|---|
| 1 | HRL\_registry\_export\_2026-05-11.xlsx | Judy Fowler | 22fdd2b19e93e95d5eb433af1e5af0d867bbe85858fa8fe7e41b842654ceca07 | 879 | Kept as source\_row JSON, one line per row |
| 2 | LIMS\_HBB\_sequencing\_2016-2026.csv | Katherine Cook | e00c9c22a307ba13ca2b340f12090300fe27a85c5b6814a7592e04d92e83a4ab | 837 | Kept as source\_row JSON, one line per row |
| 3 | MLPA\_globin\_deletion\_runs.xlsx | Katherine Cook | fe445cb4020348d327a984bbe12b7f5743abf3864cdf0b33971a9d658f642399 | 161 | Kept as source\_row JSON, one line per row |
| 4 | NBS\_followup\_referrals\_2009-2026.csv | Lorraine Alvarado | bf6a2958867cabbe6034c32217b8cc80e8b629f6c2be3700de321e87e6f8ab61 | 82 | Kept as source\_row JSON, one line per row |
| 5 | family\_links.csv | Guadalupe Simmons | ab287918cdfdfcd4147a70b4af9c7ef4cd2de23a987237139ec8e6ff91f9d239 | 31 | Kept as source\_row JSON, one line per row |
| 6 | Apheresis\_cell\_therapy\_log.xlsx | Jerry Hayes | b177c63e809535c0b2b104d729109e0bab761a0c24e545d3d626146af4233678 | 15 | Kept as source\_row JSON, one line per row |
| 7 | consent\_log.csv | Rosa Nakamura | b1a4493a025e235eb91948105775dc40309c0dcddaa909d4cf7fb911aee3f581 | 361 | Kept as source\_row JSON, one line per row |
| 8 | HBB\_reference\_GRCh38.txt | Katherine Cook | 14daf527b063b535f45fbf789d2a9dcb26ef851b292636c50f819604d3994e91 | 0 | Reference only |

**Table: source\_row** (2,366 rows)

| source\_row\_id | source\_file\_id | sheet | row\_no | raw\_json |
|---|---|---|---|---|
| 1 | 1 | Registrants | 2 | {"hrl\_no": "HRL-10272", "initials": "SJK", "dob": "1993-08-17", "sex": "F", "zip3": "191", "date\_registered": "1998-02-14", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 2 | 1 | Registrants | 3 | {"hrl\_no": "HRL-10328", "initials": "TNJ", "dob": "1963-07-24", "sex": "M", "zip3": "080", "date\_registered": "1998-03-05", "vital\_status": "Deceased", "date\_deceased": "2018-11-02", "remarks": null} |
| 3 | 1 | Registrants | 4 | {"hrl\_no": "HRL-10365", "initials": "DIW", "dob": "1977-11-24", "sex": "F", "zip3": "191", "date\_registered": "1998-04-12", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 4 | 1 | Registrants | 5 | {"hrl\_no": "HRL-10393", "initials": "MSH", "dob": "1975-09-24", "sex": "M", "zip3": "191", "date\_registered": "1998-08-02", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 5 | 1 | Registrants | 6 | {"hrl\_no": "HRL-10436", "initials": "D-H", "dob": "1978-11-03", "sex": "F", "zip3": "191", "date\_registered": "1998-09-17", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 6 | 1 | Registrants | 7 | {"hrl\_no": "HRL-10477", "initials": "GRN", "dob": "1985-02-16", "sex": "F", "zip3": "191", "date\_registered": "1998-10-04", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 7 | 1 | Registrants | 8 | {"hrl\_no": "HRL-10527", "initials": "JGR", "dob": "1977-10-07", "sex": "F", "zip3": "081", "date\_registered": "1999-01-04", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 8 | 1 | Registrants | 9 | {"hrl\_no": "HRL-10565", "initials": "T-G", "dob": "1973-09-14", "sex": "M", "zip3": "194", "date\_registered": "1999-01-05", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 9 | 1 | Registrants | 10 | {"hrl\_no": "HRL-10600", "initials": "RAC", "dob": "1974-12-04", "sex": "F", "zip3": "194", "date\_registered": "1999-03-09", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 10 | 1 | Registrants | 11 | {"hrl\_no": "HRL-10640", "initials": "DIC", "dob": "1963-01-04", "sex": "M", "zip3": "080", "date\_registered": "1999-05-15", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 11 | 1 | Registrants | 12 | {"hrl\_no": "HRL-10667", "initials": "WIN", "dob": "1993-02-13", "sex": "F", "zip3": "081", "date\_registered": "1999-08-22", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 12 | 1 | Registrants | 13 | {"hrl\_no": "HRL-10693", "initials": "DWE", "dob": "1981-05-10", "sex": "F", "zip3": "081", "date\_registered": "1999-10-14", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 13 | 1 | Registrants | 14 | {"hrl\_no": "HRL-10749", "initials": "TGI", "dob": "1992-07-01", "sex": "F", "zip3": "191", "date\_registered": "1999-11-25", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |
| 14 | 1 | Registrants | 15 | {"hrl\_no": "HRL-10778", "initials": "BRN", "dob": "1988-09-25", "sex": "M", "zip3": "194", "date\_registered": "1999-11-30", "vital\_status": "Deceased", "date\_deceased": "2021-11-25", "remarks": null} |
| 15 | 1 | Registrants | 16 | {"hrl\_no": "HRL-10822", "initials": "KHB", "dob": "1978-07-14", "sex": "F", "zip3": "194", "date\_registered": "2000-01-07", "vital\_status": "Living", "date\_deceased": null, "remarks": null} |

… (2,351 more rows in the original file)

**Table: lk\_genotype\_group** (12 rows)

| code | meaning | added\_by\_build |
|---|---|---|
| SS | Homozygous Hb S, shown by DNA | 0 |
| SC | Hb S with Hb C | 0 |
| S-beta0 | Hb S with a beta0-thalassemia allele (includes whole or partial HBB deletions) | 0 |
| S-beta+ | Hb S with a beta+-thalassemia allele | 0 |
| S-other | Hb S with another beta-chain variant, HPFH deletion or Hb Lepore on the other chromosome | 0 |
| carrier | One chromosome carries HBB variant(s), the other is normal. Includes two variants on the same chromosome | 0 |
| other | Two abnormal HBB alleles without Hb S that do not fit beta-thal (Hb CC, EE, C-beta thal, E-beta thal) | 0 |
| none | No HBB variant and no alpha finding | 0 |
| SS/S-beta0 | Sickle cell disease with Hb S and no Hb A, but SS and S-beta0 not told apart. HPLC, RFLP and the newborn screen cannot separate them | 1 |
| beta-thal | Beta-thalassemia alleles on both chromosomes (major or intermedia) | 1 |
| alpha | HBB normal, alpha-globin deletion, triplication or variant found. See hba | 1 |
| unresolved | Results conflict, or it is not known whether two variants are on one chromosome or two | 1 |

**Table: lk\_evidence** (6 rows)

| code | label | is\_molecular | is\_complete | meaning |
|---|---|---|---|---|
| DNA\_COMPLETE | DNA sequence, both alleles accounted for | 1 | 1 | HBB sequenced and the second allele is explained by a second variant, a deletion test, two visible copies of the gene, or Hb A on HPLC |
| DNA\_PARTIAL | DNA sequence, one point open | 1 | 0 | HBB sequenced but a hidden deletion, or the phase, has not been excluded |
| DNA\_TARGETED | Targeted DNA test | 0 | 0 | RFLP, ASO or ARMS only. These see only the sites they were set up for |
| PROTEIN | HPLC/IEF only | 0 | 0 | Hemoglobin pattern, no DNA result |
| SCREEN | Newborn screen only | 0 | 0 | State screen pattern, never confirmed in our files |
| CONFLICT | Results conflict | 1 | 0 | Two results under one number cannot both be right |

**Table: lk\_method** (8 rows)

| code | name | in\_use | limits |
|---|---|---|---|
| HPLC/IEF | Cation-exchange HPLC with IEF confirmation | 1998 - | Shows what is in the blood that day. Cannot separate SS from S-beta0, and is wrong for the inherited genotype after transfusion, transplant or gene therapy |
| RFLP | Exon 1 PCR product, Dde I digest | 1998 - 2004 | Codon 5-7 site only. Does not detect Hb C: three patients called S heterozygous by Dde I have Hb SC by sequencing |
| ASO panel | Allele-specific oligo dot blot | 1998 - 2011 | Only the variants on the panel. N means not on the panel or not seen, not normal |
| ARMS | Allele-specific PCR | 2006 - 2011 | As ASO panel |
| Sanger | HBB gene Sanger sequencing, promoter to poly(A) | 2006 - | Cannot see a deletion of the whole primer region: the other allele looks homozygous |
| Globin NGS panel | Globin NGS panel | 2018 - | Same blind spot for deletions. Pipelines 1.4.2 and 2.0.0 report GRCh37 positions, 2.1.3 reports GRCh38 |
| MLPA | MLPA, HBB and HBA clusters | 2018 - | Copy number only, no base changes except the HBA2 c.427T&gt;C probe |
| Newborn screen | State newborn screen pattern | 2009 - | Letters in order of amount. Screen only, no DNA |

**Table: lk\_allele\_class** (10 rows)

| code | meaning |
|---|---|
| S | Sickle allele |
| C | Hb C |
| E | Hb E |
| beta0 | No beta chain from this allele |
| beta+ | Reduced beta chain from this allele |
| Hb variant | Other beta-chain variant |
| HPFH | Hereditary persistence of fetal hemoglobin deletion |
| Lepore | Delta-beta fusion |
| alpha | Alpha-globin finding |
| benign | Polymorphism |

**Table: lk\_tissue\_state** (7 rows)

| code | meaning | informs\_inherited |
|---|---|---|
| own blood | patient's own blood | 1 |
| own tissue | cultured skin fibroblasts, not affected by transplant | 1 |
| newborn blood | newborn heel-prick, screen pattern only | 1 |
| transfused | transfused shortly before sampling | 0 |
| after transplant | blood after allogeneic transplant shows the donor | 0 |
| after gene therapy | blood after gene therapy; the hemoglobin pattern is altered by treatment | 0 |
| fetus | prenatal sample; the result is the fetus's, not the mother's | 0 |

**Table: person** (497 rows)

| person\_id | initials | sex | dob | zip3 | vital\_status | date\_deceased | remarks |
|---|---|---|---|---|---|---|---|
| 1001 | SJK | F | 1993-08-17 | 191 | Living |   |   |
| 1002 | TNJ | M | 1963-07-24 | 080 | Deceased | 2018-11-02 |   |
| 1003 | DIW | F | 1977-11-24 | 191 | Living |   |   |
| 1004 | MSH | M | 1975-09-24 | 191 | Living |   |   |
| 1005 | D-H | F | 1978-11-03 | 191 | Living |   |   |
| 1006 | GRN | F | 1985-02-16 | 191 | Living |   |   |
| 1007 | JGR | F | 1977-10-07 | 081 | Living |   |   |
| 1008 | T-G | M | 1973-09-14 | 194 | Living |   |   |
| 1009 | RAC | F | 1974-12-04 | 194 | Living |   |   |
| 1010 | DIC | M | 1963-01-04 | 080 | Living |   |   |
| 1011 | WIN | F | 1993-02-13 | 081 | Living |   |   |
| 1012 | DWE | F | 1981-05-10 | 081 | Living |   |   |
| 1013 | TGI | F | 1992-07-01 | 191 | Living |   |   |
| 1014 | BRN | M | 1988-09-25 | 194 | Deceased | 2021-11-25 |   |
| 1015 | KHB | F | 1978-07-14 | 194 | Living |   |   |

… (482 more rows in the original file)

**Table: person\_identifier** (792 rows)

| id\_value | id\_system | person\_id | link\_basis | link\_confidence |
|---|---|---|---|---|
| HRL-10272 | HRL | 1001 | registry number | certain |
| HRL-10328 | HRL | 1002 | registry number | certain |
| HRL-10365 | HRL | 1003 | registry number | certain |
| HRL-10393 | HRL | 1004 | registry number | certain |
| WP0054606 | WP | 1004 | HRL number entered in LIMS | certain |
| HRL-10436 | HRL | 1005 | registry number | certain |
| WP0053338 | WP | 1005 | no HRL number in LIMS; same initials, date of birth and sex, and only one match | certain |
| HRL-10477 | HRL | 1006 | registry number | certain |
| WP0045375 | WP | 1006 | HRL number entered in LIMS | certain |
| HRL-10527 | HRL | 1007 | registry number | certain |
| HRL-10565 | HRL | 1008 | registry number | certain |
| HRL-10600 | HRL | 1009 | registry number | certain |
| WP0040259 | WP | 1009 | HRL number entered in LIMS | certain |
| HRL-10640 | HRL | 1010 | registry number | certain |
| WP0050589 | WP | 1010 | HRL number entered in LIMS | certain |

… (777 more rows in the original file)

**Table: person\_as\_received** (792 rows)

| person\_as\_received\_id | person\_id | id\_value | initials | dob | sex | zip3 | source\_row\_id |
|---|---|---|---|---|---|---|---|
| 1 | 1001 | HRL-10272 | SJK | 1993-08-17 | F | 191 | 1 |
| 2 | 1002 | HRL-10328 | TNJ | 1963-07-24 | M | 080 | 2 |
| 3 | 1003 | HRL-10365 | DIW | 1977-11-24 | F | 191 | 3 |
| 4 | 1004 | HRL-10393 | MSH | 1975-09-24 | M | 191 | 4 |
| 5 | 1005 | HRL-10436 | D-H | 1978-11-03 | F | 191 | 5 |
| 6 | 1006 | HRL-10477 | GRN | 1985-02-16 | F | 191 | 6 |
| 7 | 1007 | HRL-10527 | JGR | 1977-10-07 | F | 081 | 7 |
| 8 | 1008 | HRL-10565 | T-G | 1973-09-14 | M | 194 | 8 |
| 9 | 1009 | HRL-10600 | RAC | 1974-12-04 | F | 194 | 9 |
| 10 | 1010 | HRL-10640 | DIC | 1963-01-04 | M | 080 | 10 |
| 11 | 1011 | HRL-10667 | WIN | 1993-02-13 | F | 081 | 11 |
| 12 | 1012 | HRL-10693 | DWE | 1981-05-10 | F | 081 | 12 |
| 13 | 1013 | HRL-10749 | TGI | 1992-07-01 | F | 191 | 13 |
| 14 | 1014 | HRL-10778 | BRN | 1988-09-25 | M | 194 | 14 |
| 15 | 1015 | HRL-10822 | KHB | 1978-07-14 | F | 194 | 15 |

… (777 more rows in the original file)

**Table: identity\_decision** (16 rows)

| identity\_decision\_id | person\_id | decision | reason | confidence |
|---|---|---|---|---|
| 1 | 1119 | HRL-19705 joined to HRL-14421 | second registration: same initials, date of birth, sex, ZIP and results as HRL-14421 | probable |
| 2 | 1134 | HRL-20100 joined to HRL-14984 | second registration without middle initial: same date of birth, sex, ZIP, first and last initial and results as HRL-14984 | probable |
| 3 | 1146 | HRL-20525 joined to HRL-15275 | second registration, new surname initial: shares WP0043299 with HRL-15275 | certain |
| 4 | 1163 | HRL-19736 joined to HRL-15858 | second registration, day and month of birth swapped: shares WP0043377 with HRL-15858 | certain |
| 5 | 1180 | HRL-20145 joined to HRL-16420 | second registration: shares WP0043426 with HRL-16420 | certain |
| 6 | 1199 | NBS11-0037 joined to HRL-16969 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 7 | 1248 | NBS14-0016 joined to HRL-18613 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 8 | 1296 | NBS18-0014 joined to HRL-20325 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 9 | 1300 | NBS11-0028 joined to HRL-20450 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 10 | 1301 | NBS15-0014 joined to HRL-20478 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 11 | 1323 | NBS13-0018 joined to HRL-21166 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 12 | 1337 | NBS16-0044 joined to HRL-21577 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 13 | 1343 | NBS11-0019 joined to HRL-21844 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 14 | 1348 | NBS15-0027 joined to HRL-22013 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |
| 15 | 1362 | NBS16-0065 joined to HRL-22660 | no HRL number on the referral; same date of birth, sex, ZIP and surname initial, and the pattern fits the genotype | probable |

… (1 more rows in the original file)

**Table: relationship** (79 rows)

| relationship\_id | person\_id | related\_person\_id | related\_is | family\_no | link\_status | source\_row\_id |
|---|---|---|---|---|---|---|
| 1 | 1238 | 1375 | mother | F101 | as recorded | 1960 |
| 2 | 1238 | 1374 | father | F101 | as recorded | 1960 |
| 3 | 1314 | 1377 | mother | F102 | as recorded | 1961 |
| 4 | 1314 | 1376 | father | F102 | as recorded | 1961 |
| 5 | 1378 | 1290 | mother | F103 | as recorded | 1962 |
| 6 | 1378 | 1379 | father | F103 | as recorded | 1962 |
| 7 | 1380 | 1200 | mother | F104 | as recorded | 1963 |
| 8 | 1380 | 1381 | father | F104 | as recorded | 1963 |
| 9 | 1382 | 1384 | mother | F105 | as recorded | 1964 |
| 10 | 1382 | 1383 | father | F105 | as recorded | 1964 |
| 11 | 1389 | 1390 | mother | F106 | as recorded | 1965 |
| 12 | 1389 | 1370 | father | F106 | as recorded | 1965 |
| 13 | 1392 | 1393 | mother | F107 | as recorded | 1966 |
| 14 | 1392 | 1320 | father | F107 | as recorded | 1966 |
| 15 | 1289 | 1394 | mother | F108 | as recorded | 1967 |

… (64 more rows in the original file)

**Table: cell\_therapy** (15 rows)

| cell\_therapy\_id | person\_id | product | infusion\_date | donor\_person\_id | link\_basis | source\_row\_id |
|---|---|---|---|---|---|---|
| 1 | 1100 | Allogeneic HSCT | 2016-11-03 | 1371 | number on the log | 1991 |
| 2 | 1151 | Allogeneic HSCT | 2017-09-12 | 1373 | number on the log | 1992 |
| 3 | 1185 | Allogeneic HSCT | 2018-09-13 | 1385 | number on the log | 1993 |
| 4 | 1147 | Allogeneic HSCT | 2019-12-24 | 1391 | number on the log | 1994 |
| 5 | 1099 | Allogeneic HSCT | 2020-03-12 | 1395 | no number on the log; matched on initials and date of birth | 1995 |
| 6 | 1143 | Allogeneic HSCT | 2020-04-02 | 1398 | number on the log | 1996 |
| 7 | 1167 | Allogeneic HSCT | 2020-06-12 | 1400 | number on the log | 1997 |
| 8 | 1118 | Allogeneic HSCT | 2020-09-23 | 1405 | number on the log | 1998 |
| 9 | 1183 | Allogeneic HSCT | 2021-06-08 | 1407 | number on the log | 1999 |
| 10 | 1135 | Allogeneic HSCT | 2022-05-21 | 1416 | number on the log | 2000 |
| 11 | 1189 | Allogeneic HSCT | 2022-05-27 | 1417 | number on the log | 2001 |
| 12 | 1222 | exa-cel | 2024-07-17 |   | number on the log | 2002 |
| 13 | 1247 | lovo-cel | 2025-04-09 |   | number on the log | 2003 |
| 14 | 1174 | lovo-cel | 2025-06-11 |   | number on the log | 2004 |
| 15 | 1217 | exa-cel | 2025-07-13 |   | number on the log | 2005 |

**Table: consent\_form** (361 rows)

| form\_no | person\_id | id\_on\_form | signed\_date | signed\_by | research\_use | recontact | status | status\_date | source\_row\_id |
|---|---|---|---|---|---|---|---|---|---|
| C-2011 | 1066 | HRL-12663 | 2012-03-03 | self | Y | N | active | 2012-03-03 | 2006 |
| C-2014 | 1110 | HRL-14143 | 2012-04-16 | self | Y | Y | active | 2012-04-16 | 2007 |
| C-2017 | 1015 | HRL-10822 | 2012-06-14 | self | N | Y | active | 2012-06-14 | 2008 |
| C-2020 | 1044 | HRL-11750 | 2012-06-14 | self | Y | Y | active | 2012-06-14 | 2009 |
| C-2023 | 1057 | HRL-12281 | 2012-06-25 | self | Y | Y | active | 2012-06-25 | 2010 |
| C-2026 | 1058 | HRL-12307 | 2012-07-01 | self | Y | Y | active | 2012-07-01 | 2011 |
| C-2029 | 1009 | HRL-10600 | 2012-07-11 | self | Y | Y | active | 2012-07-11 | 2012 |
| C-2032 | 1136 | HRL-15001 | 2012-07-30 | self | Y | N | withdrawn | 2014-12-03 | 2013 |
| C-2035 | 1086 | HRL-13336 | 2012-08-30 | parent | Y | N | active | 2012-08-30 | 2014 |
| C-2038 | 1109 | HRL-14133 | 2012-09-05 | parent | Y | Y | active | 2012-09-05 | 2015 |
| C-2041 | 1056 | HRL-12249 | 2012-10-03 | self | Y | Y | active | 2012-10-03 | 2016 |
| C-2044 | 1033 | HRL-11398 | 2012-11-29 | self | Y | Y | active | 2012-11-29 | 2017 |
| C-2047 | 1087 | HRL-13378 | 2012-12-03 | parent | N | Y | active | 2012-12-03 | 2018 |
| C-2050 | 1067 | HRL-12702 | 2013-01-13 | self | Y | Y | withdrawn | 2014-02-01 | 2019 |
| C-2053 | 1131 | HRL-14815 | 2013-02-13 | parent | Y | Y | active | 2013-02-13 | 2020 |

… (346 more rows in the original file)

**Table: variant** (59 rows)

| variant\_id | gene | kind | transcript | hgvs\_c | hgvs\_p | hgvs\_g | vcf\_chrom | vcf\_pos | vcf\_ref | vcf\_alt | common\_name | allele\_class | description\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HBB | sequence | NM\_000518.5 | c.20A&gt;T | p.(Glu7Val) | NC\_000011.10:g.5227002T&gt;A | chr11 | 5227002 | T | A | Hb S (codon 6 GAG&gt;GTG, Glu6Val old numbering) | S |   |
| 2 | HBB | sequence | NM\_000518.5 | c.19G&gt;A | p.(Glu7Lys) | NC\_000011.10:g.5227003C&gt;T | chr11 | 5227003 | C | T | Hb C (codon 6 GAG&gt;AAG, Glu6Lys old numbering) | C |   |
| 3 | HBB | sequence | NM\_000518.5 | c.79G&gt;A | p.(Glu27Lys) | NC\_000011.10:g.5226943C&gt;T | chr11 | 5226943 | C | T | Hb E (codon 26 GAG&gt;AAG) | E |   |
| 4 | HBB | sequence | NM\_000518.5 | c.364G&gt;A | p.(Glu122Lys) | NC\_000011.10:g.5225678C&gt;T | chr11 | 5225678 | C | T | Hb O-Arab (codon 121 GAA&gt;AAA) | Hb variant |   |
| 5 | HBB | sequence | NM\_000518.5 | c.364G&gt;C | p.(Glu122Gln) | NC\_000011.10:g.5225678C&gt;G | chr11 | 5225678 | C | G | Hb D-Punjab / D-Los Angeles (codon 121 GAA&gt;CAA) | Hb variant |   |
| 6 | HBB | sequence | NM\_000518.5 | c.67G&gt;C | p.(Glu23Gln) | NC\_000011.10:g.5226955C&gt;G | chr11 | 5226955 | C | G | Hb D-Iran (codon 22 GAA&gt;CAA) | Hb variant |   |
| 7 | HBB | sequence | NM\_000518.5 | c.68A&gt;C | p.(Glu23Ala) | NC\_000011.10:g.5226954T&gt;G | chr11 | 5226954 | T | G | Hb G-Coushatta (codon 22 GAA&gt;GCA) | Hb variant |   |
| 8 | HBB | sequence | NM\_000518.5 | c.220G&gt;A | p.(Asp74Asn) | NC\_000011.10:g.5226672C&gt;T | chr11 | 5226672 | C | T | Hb Korle-Bu (codon 73 GAT&gt;AAT); with c.20A&gt;T on the same chromosome it is Hb C-Harlem | Hb variant |   |
| 9 | HBB | sequence | NM\_000518.5 | c.59A&gt;G | p.(Asn20Ser) | NC\_000011.10:g.5226963T&gt;C | chr11 | 5226963 | T | C | Hb Malay (codon 19 AAC&gt;AGC) | beta+ |   |
| 10 | HBB | sequence | NM\_000518.5 | c.-151C&gt;T | p.? | NC\_000011.10:g.5227172G&gt;A | chr11 | 5227172 | G | A | -101 C&gt;T | beta+ |   |
| 11 | HBB | sequence | NM\_000518.5 | c.-138C&gt;T | p.? | NC\_000011.10:g.5227159G&gt;A | chr11 | 5227159 | G | A | -88 C&gt;T | beta+ |   |
| 12 | HBB | sequence | NM\_000518.5 | c.-137C&gt;G | p.? | NC\_000011.10:g.5227158G&gt;C | chr11 | 5227158 | G | C | -87 C&gt;G | beta+ |   |
| 13 | HBB | sequence | NM\_000518.5 | c.-79A&gt;G | p.? | NC\_000011.10:g.5227100T&gt;C | chr11 | 5227100 | T | C | -29 A&gt;G | beta+ |   |
| 14 | HBB | sequence | NM\_000518.5 | c.-78A&gt;G | p.? | NC\_000011.10:g.5227099T&gt;C | chr11 | 5227099 | T | C | -28 A&gt;G | beta+ |   |
| 15 | HBB | sequence | NM\_000518.5 | c.-29G&gt;A | p.? | NC\_000011.10:g.5227050C&gt;T | chr11 | 5227050 | C | T | 5'UTR +22 G&gt;A (CAP +22) | beta+ |   |

… (44 more rows in the original file)

**Table: variant\_alias** (195 rows)

| alias\_id | as\_written | site | change | naming\_system | variant\_id | status | candidates | explanation | seen\_in\_files |
|---|---|---|---|---|---|---|---|---|---|
| 1 | β6 Glu→Val |   |   | Old protein name | 1 | settled |   | Old codon numbering (no initiator Met): add 1 to the codon. | 1 |
| 2 | c.-138C&gt;T |   |   | HGVS c. | 11 | settled |   | Current. | 1 |
| 3 | HbS c.20A&gt;T p.E7V |   |   | HGVS with Hb name | 1 | settled |   | Correct; short protein form. | 1 |
| 4 | c.20A&gt;T |   |   | HGVS c. | 1 | settled |   | Current. | 1 |
| 5 | c.20A&gt;T (p.Glu6Val) |   |   | HGVS c., old protein number | 1 | settled |   | The c. part is right, the p. part is old numbering (now Glu7). | 1 |
| 6 | p.Gln39X |   |   | Old protein name written as p. | 32 | settled |   | Old codon numbering (no initiator Met): add 1 to the codon. HGVS residue 39 is threonine. | 1 |
| 7 | IVS1-110G&gt;A |   |   | Old intron name | 29 | settled |   | Old intron numbering counts from the first base of the intron. | 1 |
| 8 | p.Glu6Lys |   |   | Old protein name written as p. | 2 | settled |   | Old codon numbering (no initiator Met): add 1 to the codon. HGVS residue 6 is proline, so this can only be Hb C. | 1 |
| 9 | c.39C&gt;T (Q39X) |   |   | Codon number written as c. | 32 | settled |   | 39 is the old codon, not a base position. Base c.39 is not a C. | 1 |
| 10 | CD41/42 (-TTCT) |   |   | Old codon name | 33 | settled |   | Same deletion/insertion. HGVS places it at the most 3' position. | 1 |
| 11 | c.79G&gt;A p.E27K |   |   | HGVS c. and p. | 3 | settled |   | Correct; short protein form. | 1 |
| 12 | HbC c.19G&gt;A p.E7K |   |   | HGVS with Hb name | 2 | settled |   | Correct; short protein form. | 1 |
| 13 | n.168C&gt;T |   |   | Transcript (n.) numbering | 32 | settled |   | Counts from the first base of the mRNA; 50 bases of 5'UTR, 168-50=118. | 1 |
| 14 | IVS1-21G&gt;A |   |   | Mixed intron name | 29 | settled |   | Intron 1, 21 bases before exon 2. It is the same variant as IVS-I-110. It is not base 21 of the intron, which is not a G. | 1 |
| 15 | c.19G&gt;A |   |   | HGVS c. | 2 | settled |   | Current. | 1 |

… (180 more rows in the original file)

**Table: specimen** (935 rows)

| specimen\_id | person\_id | accession | specimen\_type | collected | tissue\_state | state\_reason |
|---|---|---|---|---|---|---|
| 1 | 1218 | M16-00003 | Blood | 2016-03-11 | own blood |   |
| 2 | 1232 | M16-00016 | Blood | 2016-03-25 | own blood |   |
| 3 | 1070 | M16-00022 | Blood | 2016-03-31 | own blood |   |
| 4 | 1009 | M16-00026 | Blood | 2016-05-02 | own blood |   |
| 5 | 1100 | M16-00051 | Blood | 2016-06-14 | own blood |   |
| 6 | 1160 | M16-00076 | Blood | 2016-06-15 | own blood |   |
| 7 | 1189 | M16-00094 | Blood | 2016-06-15 | own blood |   |
| 8 | 1064 | M16-00112 | Blood | 2016-06-17 | own blood |   |
| 9 | 1099 | M16-00140 | Blood | 2016-07-01 | own blood |   |
| 10 | 1371 | M16-00152 | Blood | 2016-07-05 | own blood |   |
| 11 | 1120 | M16-00167 | Blood | 2016-07-07 | own blood |   |
| 12 | 1048 | M16-00189 | Blood | 2016-07-15 | own blood |   |
| 13 | 1326 | M16-00212 | Blood | 2016-07-17 | own blood |   |
| 14 | 1184 | M16-00225 | Blood | 2016-07-22 | own blood |   |
| 15 | 1080 | M16-00237 | Blood | 2016-07-28 | own blood |   |

… (920 more rows in the original file)

**Table: test** (1,096 rows)

| test\_id | specimen\_id | method | source\_label | test\_date | reported\_date | reported\_as | qc | pipeline\_ver | coordinate\_build | tech | remarks | source\_row\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Sanger | LIMS M16-00003 | 2016-03-11 | 2016-03-20 |   | pass |   |   |   |   | 880 |
| 2 | 2 | Sanger | LIMS M16-00016 | 2016-03-25 | 2016-04-09 |   | pass |   |   |   |   | 882 |
| 3 | 3 | Sanger | LIMS M16-00022 | 2016-03-31 | 2016-04-15 |   | pass |   |   |   |   | 883 |
| 4 | 4 | Sanger | LIMS M16-00026 | 2016-05-02 | 2016-05-19 |   | pass |   |   |   |   | 884 |
| 5 | 5 | Sanger | LIMS M16-00051 | 2016-06-14 | 2016-07-06 |   | pass |   |   |   |   | 885 |
| 6 | 6 | Sanger | LIMS M16-00076 | 2016-06-15 | 2016-07-08 |   | pass |   |   |   |   | 887 |
| 7 | 7 | Sanger | LIMS M16-00094 | 2016-06-15 | 2016-06-28 |   | pass |   |   |   |   | 888 |
| 8 | 8 | Sanger | LIMS M16-00112 | 2016-06-17 | 2016-06-30 |   | pass |   |   |   |   | 889 |
| 9 | 9 | Sanger | LIMS M16-00140 | 2016-07-01 | 2016-07-09 |   | pass |   |   |   |   | 890 |
| 10 | 10 | Sanger | LIMS M16-00152 | 2016-07-05 | 2016-07-21 |   | pass |   |   |   |   | 891 |
| 11 | 11 | Sanger | LIMS M16-00167 | 2016-07-07 | 2016-07-28 |   | pass |   |   |   |   | 892 |
| 12 | 12 | Sanger | LIMS M16-00189 | 2016-07-15 | 2016-07-25 |   | pass |   |   |   |   | 894 |
| 13 | 13 | Sanger | LIMS M16-00212 | 2016-07-17 | 2016-07-25 |   | pass |   |   |   |   | 895 |
| 14 | 14 | Sanger | LIMS M16-00225 | 2016-07-22 | 2016-08-09 |   | pass |   |   |   |   | 897 |
| 15 | 15 | Sanger | LIMS M16-00237 | 2016-07-28 | 2016-08-14 |   | pass |   |   |   |   | 899 |

… (1,081 more rows in the original file)

**Table: hb\_fraction** (386 rows)

| test\_id | hb\_pattern | hb\_a | hb\_a2 | hb\_f | hb\_s | hb\_other |
|---|---|---|---|---|---|---|
| 516 | A, E, A2 | 69.9 | 2.7 | 1.1 |   | 26.6 |
| 517 | S, F, A2 |   | 2.8 | 9.4 | 86.6 |   |
| 519 | S, F, A2 |   | 3.3 | 12.2 | 83.8 |   |
| 521 | S, F, A2 |   | 2.6 | 9.8 | 86.2 |   |
| 522 | A, A2 (raised) | 92.7 | 4.4 | 0.4 |   |   |
| 523 | S, F, A2 |   | 2.5 | 6.6 | 89.4 |   |
| 524 | S, F, A2 |   | 2.6 | 10.2 | 85.8 |   |
| 525 | S, F, A2 |   | 2.5 | 8.4 | 87.6 |   |
| 528 | A, S, A2 | 56.7 | 3 | 0.4 | 39.8 |   |
| 530 | A, S, A2 | 61.4 | 3 | 0.4 | 35.1 |   |
| 531 | A, E, A2 | 71.4 | 2.5 | 1.4 |   | 28.2 |
| 532 | S, F, A2 |   | 2.4 | 12.9 | 83.1 |   |
| 535 | S, F, A2 |   | 2.6 | 6.7 | 89.3 |   |
| 536 | S, F, A2 |   | 3.2 | 4.7 | 91.3 |   |
| 537 | S, F, A2 |   | 2.9 | 9 | 87 |   |

… (371 more rows in the original file)

## hgr2\_note.docx

[Open the file](output/hgr2_note.docx) · Word document, 40 KB

To: Judy Fowler. For forwarding to Gary Espinoza and Omar Kennedy. WO-26-0518. Exports of 11 May 2026; consent and ages as of 1 June 2026.

#### 1. Bellwether BWC-311: 26 that hold up, not fifty

Please do not repeat "fifty or so". **26 patients meet every criterion with a complete DNA result. Another 7 meet them, but one point in their DNA result is open.** The counts come from v_feasibility; I also recounted them straight from the export files and got the same 33 people.

| **Genotype**                   | **Firm** | **Softer** | **Total** | **Comment**                                                                                                                  |
|--------------------------------|----------|------------|-----------|------------------------------------------------------------------------------------------------------------------------------|
| HbSS                           | 15       | 6          | 21        | Sequencing shows only Hb S, but the test for a hidden deletion was never done. A deletion could make them S-beta0 or S/HPFH. |
| HbS/beta0-thalassemia          | 6        | 0          | 6         | Five of the six are "Hb SS" in FileMaker. The deletion test or sequencing shows beta0.                                       |
| HbS/beta+-thalassemia          | 5        | 0          | 5         | All five have measurable Hb A, as expected.                                                                                  |
| SS or S-beta0, not known which | 0        | 1          | 1         | The deletion test failed twice. Needs a new sample.                                                                          |
| **Total**                      | **26**   | **7**      | **33**    |                                                                                                                              |

**How much the soft ones matter.** Of 79 patients who looked homozygous and had the deletion test, 8 had a deletion or fusion. The six untested patients all have a normal Hb A2, which favors SS.

**Where fifty comes from.** Adding the 19 patients known only by HPLC gives 52. Alexis asks for molecular confirmation, so they do not count yet; sequencing them is the quickest way to raise the number. Three more meet everything except that we have no vital status for them, and 10 more would qualify if they signed for themselves, because their parent's permission ended at 18.

**From 76 to 33.** 76 people aged 12 to 35 have one of these genotypes by DNA. Out go 3 with no vital status, 13 already treated (12 SS, 1 S-beta0), and 27 without permission to contact in force. Three S/HPFH patients meet all the other criteria but are not an eligible genotype, although FileMaker calls them SS.

**For Alexis:** "26 confirmed: 15 HbSS, 6 HbS/beta0, 5 HbS/beta+. Seven more are likely: 6 HbSS awaiting deletion testing, and 1 that is either HbSS or HbS/beta0. Transplants done elsewhere may not be known to us." Two of the 15 agreed to contact but not to research use of their data; I counted them because she asks only about contact.

#### 2. What is in it and how it is built

Everything in the folder is loaded: **497 people, 1,096 tests, 59 variants, 361 consent forms**. The 375 registry numbers are 370 people. Another 65 are known only to LIMS and 62 only from the newborn screen. All five views work, and the foreign key check is clean.

**Four layers, kept apart.** (1) Every row as received, so the original text can always be pulled up (v_original_text). (2) People, with all their numbers. (3) Specimens, tests and findings, each marked as the patient's own blood, after transplant, after gene therapy, transfused, or fetal. (4) The inherited genotype, with the tests it rests on and what is not settled.

A variant is stored once, checked against Katherine's reference sequence, and carries every old spelling as an alias. LIMS pipelines 1.4.2 and 2.0.0 gave positions on the older genome build (GRCh37); they are converted.

#### 3. What I did differently from the requirements

| **Requirement**                         | **What I did**                                                                                                                          | **Why**                                                                                                                                                                               |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v_genotype shows the most recent result | It shows the **inherited** genotype. Jerry's one line per patient is a separate view, **v_latest_result**, with a warning where needed. | The latest result is not the patient's own inherited genotype for 19 people: 10 show their transplant donor, 4 are after gene therapy, 5 are a fetus's result filed under the mother. |
| genotype_group list                     | Added SS/S-beta0, beta-thal, alpha, unresolved.                                                                                         | HPLC, the Dde I digest and the newborn screen cannot tell SS from S-beta0. 53 people with no sequencing are loaded as SS/S-beta0.                                                     |
| Two allele slots                        | Alpha variants moved to the hba column (10 people).                                                                                     | Hb S/G-Philadelphia, S/Hasharon and S/O-Indonesia are Hb S trait, not sickle cell disease.                                                                                            |
| Show which parent a variant came from   | In its own view, **v_inheritance**, for counseling.                                                                                     | Keeps family information out of the view research uses.                                                                                                                               |
| HGVS for every variant                  | Deletions, and alpha variants seen only on HPLC, have no HGVS c. name.                                                                  | The files do not give breakpoints, gene or base. I did not guess.                                                                                                                     |
| v_feasibility columns                   | Added "strength": firm or soft.                                                                                                         | The sponsor asked which part is softer.                                                                                                                                               |

#### 4. Before families are seen in June

- **Eight people in four families have two variants on one chromosome.** On paper they look like S-beta+, Hb S/O-Arab or Hb S with Korle-Bu; they are carriers (one family has Hb C-Harlem trait). This rests on parent testing, with no HPLC on file. Get an HPLC first.

- **Thirteen people have a genotype by DNA that differs from, or settles, the FileMaker label** "Hb SS" or "Hb SS / S-beta0": 10 are S-beta0 and 3 are S/HPFH.

- **Eight people called "Normal" have an alpha-globin finding.** One has the genotype of deletional Hb H disease and one carries --SEA.

- **One family's recorded links need review before they are used for counseling.** The link is marked "under review" in v_inheritance. Judy has the details; they are deliberately not in this note, the database text or the release view.

#### 5. Still open

Patient-level detail is in v_open_item under these numbers. In all, 105 people are loaded as unsettled, each with the reason in v_genotype; 62 of them have only a newborn screen and 40 only HPLC or an old targeted test.

| **Who**                        | **What they need to settle**                                                                                                                                                                                                                                                                                        | **Item**                      |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| Katherine Cook                 | One LIMS number with two different genotypes (SS in 2019, SC in 2023). Deletion test: 1 repeat, 6 never done. Names for the eight deletions, duplications and fusions. Gene for three alpha variants. One unidentified Hb D. Sign-off on the beta0/beta+ class of each variant, which I set from general knowledge. | OI-01, 02, 03, 12, 15, 16, 17 |
| Guadalupe Simmons              | Two pairs of registrations I joined as one person on matching details. One date of birth. One patient with Hb S and O-Arab whose phase is not known. HPLC for the eight people above. Vital status for three. The family under review, with Judy.                                                                   | OI-04, 05, 07, 09, 14, 21     |
| Lorraine Alvarado              | 11 newborn referrals joined to patients without a shared number.                                                                                                                                                                                                                                                    | OI-08                         |
| Rosa Nakamura                  | Whether "contact yes, research use no" counts for a sponsor. Whether to re-approach the 24 people whose parent's permission ended at 18.                                                                                                                                                                            | OI-19                         |
| Jerry Hayes                    | Transplants or gene therapy done elsewhere.                                                                                                                                                                                                                                                                         | OI-18                         |
| Judy Fowler                    | The family under review. Amended reports for the 13, and follow-up for the 8 "Normal". "Codon 15 G\>A" in one patient fits two variants. One HPLC that adds to 79.5%.                                                                                                                                               | OI-06, 10, 11, 13, 21         |
| Omar Kennedy and Gary Espinoza | **Access.** SQLite has no user accounts, so anyone with the file sees every table, including family links. Until PostgreSQL roles exist, give research an export of v_research_release and not the file. For the move, GROUP_CONCAT becomes STRING_AGG in three views.                                              | OI-20                         |

## variant\_crosswalk.xlsx

[Open the file](output/variant_crosswalk.xlsx) · Excel workbook, 32 KB

**Sheet: Crosswalk**

| Variant crosswalk: old name to current name |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 195 spellings found in the files. Search column A for what is written on the report; column B is what to write now. HBB = NM\_000518.5. Orange rows (3) do not point to one variant: do not guess. |   |   |   |   |   |   |   |   |   |   |   |   |
| Positions on chr11 are at the bottom of the list. GRCh37 (pipelines 1.4.2 and 2.0.0) and GRCh38 (pipeline 2.1.3) differ by 21,230 in HBB. |   |   |   |   |   |   |   |   |   |   |   |   |
| Written as | Write now | Protein | Gene | Common name | Why, and what to watch for | Where it appears (rows) | Rows | People | First | Last | Kind of name | Status |
| 1.39 kb HBB deletion, het | 1.39 kb HBB deletion (no HGVS yet) |   | HBB | 1.39 kb HBB deletion | Deletion named by size or type. No HGVS yet: breakpoints are not in the files. | MLPA runs, hbb\_cluster\_call: 4 | 4 | 4 | 2018-07-03 | 2023-04-10 | MLPA call | Named, no HGVS yet |
| -101 C&gt;T | c.-151C&gt;T | p.? | HBB | -101 C&gt;T | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2005-10-25 | 2005-10-25 | Registry site + change | Settled |
| 121 GAA&gt;TAA | c.364G&gt;T | p.(Glu122Ter) | HBB | Codon 121 GAA&gt;TAA | Old codon numbering (no initiator Met): add 1 to the codon. Codon 121 also carries Hb O-Arab and Hb D-Punjab; only the base change tells them apart. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2001-05-12 | 2001-05-12 | Registry site + change | Settled |
| 15 G&gt;A | NOT SETTLED: c.47G&gt;A or c.48G&gt;A |   | HBB |   | Codon 15 is TGG. Either G can change to A (TAG or TGA) and both stop the protein at Trp16. The text does not say which. One of the two patients was later sequenced and has c.47G&gt;A; the other has no sequence. | Registry, DNA allele slots: ASO panel 2 | 2 | 2 | 2003-04-30 | 2004-05-01 | Registry site + change | Not settled |
| 16 del C | c.51del | p.(Lys18ArgfsTer2) | HBB | Codon 16 (-C) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: Sanger 2 | 2 | 2 | 2009-04-06 | 2009-04-12 | Registry site + change | Settled |
| 17 AAG&gt;TAG | c.52A&gt;T | p.(Lys18Ter) | HBB | Codon 17 AAG&gt;TAG | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2008-09-04 | 2008-09-04 | Registry site + change | Settled |
| 19 AAC&gt;AGC | c.59A&gt;G | p.(Asn20Ser) | HBB | Hb Malay (codon 19 AAC&gt;AGC) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2000-11-28 | 2000-11-28 | Registry site + change | Settled |
| 24 T&gt;A | c.75T&gt;A | p.(Gly25=) | HBB | Codon 24 GGT&gt;GGA | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2011-06-28 | 2011-06-28 | Registry site + change | Settled |
| 26 GAG&gt;AAG | c.79G&gt;A | p.(Glu27Lys) | HBB | Hb E (codon 26 GAG&gt;AAG) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ARMS 1, ASO panel 1 | 2 | 2 | 2004-08-01 | 2009-10-29 | Registry site + change | Settled |
| -28 A&gt;G | c.-78A&gt;G | p.? | HBB | -28 A&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. | Registry, DNA allele slots: Sanger 2 | 2 | 2 | 2006-09-14 | 2011-12-20 | Registry site + change | Settled |
| -29 A&gt;G | c.-79A&gt;G | p.? | HBB | -29 A&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. | Registry, DNA allele slots: ASO panel 2, Sanger 1 | 3 | 3 | 2004-03-06 | 2009-01-03 | Registry site + change | Settled |
| 30 AGG&gt;ACG | c.92G&gt;C | p.(Arg31Thr) | HBB | Codon 30 AGG&gt;ACG (Hb Monroe) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2002-09-22 | 2002-09-22 | Registry site + change | Settled |
| 36/37 del T | c.112del | p.(Trp38GlyfsTer24) | HBB | Codon 36/37 (-T) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2000-07-05 | 2000-07-05 | Registry site + change | Settled |
| 37 TGG&gt;TGA | c.114G&gt;A | p.(Trp38Ter) | HBB | Codon 37 TGG&gt;TGA | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2002-09-16 | 2002-09-16 | Registry site + change | Settled |
| 39 C&gt;T | c.118C&gt;T | p.(Gln40Ter) | HBB | Codon 39 CAG&gt;TAG (Q39X old numbering) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2009-05-18 | 2009-05-18 | Registry site + change | Settled |
| 39 CAG&gt;TAG | c.118C&gt;T | p.(Gln40Ter) | HBB | Codon 39 CAG&gt;TAG (Q39X old numbering) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2010-02-13 | 2010-02-13 | Registry site + change | Settled |
| 41/42 del CTTT | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2008-09-04 | 2008-09-04 | Registry site + change | Settled |
| 41/42 del TTCT | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ARMS 1, Sanger 1 | 2 | 2 | 2009-10-29 | 2011-10-15 | Registry site + change | Settled |
| 44 del C | c.135del | p.(Phe46LeufsTer16) | HBB | Codon 44 (-C) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2000-07-18 | 2000-07-18 | Registry site + change | Settled |
| 5 del CT | c.17\_18del | p.(Pro6ArgfsTer17) | HBB | Codon 5 (-CT) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2002-11-09 | 2002-11-09 | Registry site + change | Settled |
| 5'UTR +22 G&gt;A | c.-29G&gt;A | p.? | HBB | 5'UTR +22 G&gt;A (CAP +22) | Counts from the mRNA start; 51-22=29 bases before the ATG. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2002-09-02 | 2002-09-02 | Registry site + change | Settled |
| 6 A&gt;T | c.20A&gt;T | p.(Glu7Val) | HBB | Hb S (codon 6 GAG&gt;GTG, Glu6Val old numbering) | Old codon numbering (no initiator Met): add 1 to the codon. Same variant as "6 GAG&gt;GTG". | Registry, DNA allele slots: ASO panel 4, RFLP 9, Sanger 1 | 14 | 14 | 1998-04-04 | 2007-03-09 | Registry site + change | Settled |
| 6 del A | c.20del | p.(Glu7GlyfsTer13) | HBB | Codon 6 (-A) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2011-08-03 | 2011-08-03 | Registry site + change | Settled |
| 6 GAG&gt;AAG | c.19G&gt;A | p.(Glu7Lys) | HBB | Hb C (codon 6 GAG&gt;AAG, Glu6Lys old numbering) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ARMS 1, ASO panel 1, Sanger 1 | 3 | 3 | 2004-06-10 | 2012-04-10 | Registry site + change | Settled |
| 6 GAG&gt;GTG | c.20A&gt;T | p.(Glu7Val) | HBB | Hb S (codon 6 GAG&gt;GTG, Glu6Val old numbering) | Old codon numbering (no initiator Met): add 1 to the codon. | Registry, DNA allele slots: ARMS 1, ASO panel 3, RFLP 12, Sanger 1 | 17 | 17 | 1998-04-04 | 2012-04-10 | Registry site + change | Settled |
| 619 bp HBB deletion, het | 619 bp HBB deletion (no HGVS yet) |   | HBB | 619 bp HBB deletion | Deletion named by size or type. No HGVS yet: breakpoints are not in the files. | MLPA runs, hbb\_cluster\_call: 4 | 4 | 4 | 2020-01-20 | 2025-02-07 | MLPA call | Named, no HGVS yet |
| 71/72 ins A | c.217dup | p.(Ser73LysfsTer2) | HBB | Codon 71/72 (+A) | A duplication in current HGVS. | Registry, DNA allele slots: Sanger 1 | 1 | 1 | 2010-09-24 | 2010-09-24 | Registry site + change | Settled |
| 8 del AA | c.25\_26del | p.(Lys9ValfsTer14) | HBB | Codon 8 (-AA) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2004-07-17 | 2004-07-17 | Registry site + change | Settled |
| 82/83 del G | c.251del | p.(Gly84AlafsTer6) | HBB | Codon 82/83 (-G) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2003-12-03 | 2003-12-03 | Registry site + change | Settled |
| -87 C&gt;G | c.-137C&gt;G | p.? | HBB | -87 C&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. | Registry, DNA allele slots: ASO panel 1 | 1 | 1 | 2000-10-27 | 2000-10-27 | Registry site + change | Settled |
| -87C&gt;G | c.-137C&gt;G | p.? | HBB | -87 C&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. Written without c., and read as the old number. | Registry, dna\_text: 1 | 1 | 1 | 2017-08-21 | 2017-08-21 | Old promoter name | Settled |
| -88 C&gt;T | c.-138C&gt;T | p.? | HBB | -88 C&gt;T | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. | Registry, DNA allele slots: Sanger 2 | 2 | 2 | 2008-10-14 | 2010-03-24 | Registry site + change | Settled |
| 9-Aug ins G | c.27dup | p.(Ser10ValfsTer14) | HBB | Codon 8/9 (+G) | This was "8/9 ins G" (codon 8/9) and Excel turned it into a date, 9 August. One of the two patients has NGS, the other Sanger; both show c.27dup. | Registry, DNA allele slots: ASO panel 2 | 2 | 2 | 2002-08-12 | 2004-09-04 | Registry site + change | Settled |
| -a3.7 | -a3.7 deletion (no HGVS yet) |   | HBA | -a3.7 deletion | One alpha gene deleted on this chromosome. | MLPA runs, hba\_cluster\_call: 39 | 39 | 39 | 2018-04-09 | 2026-03-27 | MLPA call | Named, no HGVS yet |
| -a4.2 | -a4.2 deletion (no HGVS yet) |   | HBA | -a4.2 deletion | One alpha gene deleted on this chromosome. | MLPA runs, hba\_cluster\_call: 1 | 1 | 1 | 2018-04-11 | 2018-04-11 | MLPA call | Named, no HGVS yet |
| aaa(anti3.7) | anti-3.7 alpha triplication (no HGVS yet) |   | HBA | anti-3.7 alpha triplication | Three alpha genes on this chromosome. | MLPA runs, hba\_cluster\_call: 1 | 1 | 1 | 2019-09-24 | 2019-09-24 | MLPA call | Named, no HGVS yet |
| c.-137C&gt;G | c.-137C&gt;G | p.? | HBB | -87 C&gt;G | Current. | LIMS, hgvs\_c: 1 | 1 | 1 | 2023-12-06 | 2023-12-06 | HGVS c. | Already current |
| c.-138C&gt;T | c.-138C&gt;T | p.? | HBB | -88 C&gt;T | Current. | LIMS, hgvs\_c: 4 | 4 | 4 | 2016-03-11 | 2024-10-07 | HGVS c. | Already current |
| c.-151C&gt;T | c.-151C&gt;T | p.? | HBB | -101 C&gt;T | Current. | Registry, dna\_text: 2 | 2 | 2 | 2015-12-09 | 2018-01-25 | HGVS c. | Already current |
| c.-28A&gt;G | c.-78A&gt;G | p.? | HBB | -28 A&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. Base c.-28 is not an A. | Registry, dna\_text: 1 | 1 | 1 | 2025-03-20 | 2025-03-20 | Old promoter number written as c. | Settled |
| c.-29A&gt;G | c.-79A&gt;G | p.? | HBB | -29 A&gt;G | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. Base c.-29 is a G. Do not confuse with c.-29G&gt;A. | Registry, dna\_text: 1 | 1 | 1 | 2017-03-18 | 2017-03-18 | Old promoter number written as c. | Settled |
| c.-29G&gt;A | c.-29G&gt;A | p.? | HBB | 5'UTR +22 G&gt;A (CAP +22) | Current. This one really is c.-29 (old name 5'UTR +22). Do not confuse with "c.-29A&gt;G". | LIMS, hgvs\_c: 1; Registry, dna\_text: 1 | 2 | 1 | 2015-09-09 | 2021-07-21 | HGVS c. | Already current |
| c.-78A&gt;G | c.-78A&gt;G | p.? | HBB | -28 A&gt;G | Current. | LIMS, hgvs\_c: 1 | 1 | 1 | 2024-03-21 | 2024-03-21 | HGVS c. | Already current |
| c.-79A&gt;G | c.-79A&gt;G | p.? | HBB | -29 A&gt;G | Current. | LIMS, hgvs\_c: 5 | 5 | 5 | 2017-04-15 | 2025-03-15 | HGVS c. | Already current |
| c.-88C&gt;T | c.-138C&gt;T | p.? | HBB | -88 C&gt;T | Old promoter numbering counts from the mRNA start (cap). HGVS counts from the ATG, 50 bases further on, so add 50. Base c.-88 is not a C. | Registry, dna\_text: 1 | 1 | 1 | 2015-11-04 | 2015-11-04 | Old promoter number written as c. | Settled |
| c.111delT | c.112del | p.(Trp38GlyfsTer24) | HBB | Codon 36/37 (-T) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, dna\_text: 1 | 1 | 1 | 2017-11-19 | 2017-11-19 | HGVS c., not shifted | Settled |
| c.114G&gt;A | c.114G&gt;A | p.(Trp38Ter) | HBB | Codon 37 TGG&gt;TGA | Current. | LIMS, hgvs\_c: 1 | 1 | 1 | 2023-06-15 | 2023-06-15 | HGVS c. | Already current |
| c.118C&gt;T | c.118C&gt;T | p.(Gln40Ter) | HBB | Codon 39 CAG&gt;TAG (Q39X old numbering) | Current. | LIMS, hgvs\_c: 8; Registry, dna\_text: 2 | 10 | 9 | 2015-10-01 | 2025-10-04 | HGVS c. | Already current |
| c.118C&gt;T p.Q40\* | c.118C&gt;T | p.(Gln40Ter) | HBB | Codon 39 CAG&gt;TAG (Q39X old numbering) | Correct; short protein form. | LIMS, hgvs\_c: 1; Registry, dna\_text: 1 | 2 | 2 | 2017-05-28 | 2018-01-25 | HGVS c. and p. | Settled |
| c.124\_127delTTCT | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Same deletion/insertion. HGVS places it at the most 3' position. | LIMS, hgvs\_c: 1; Registry, dna\_text: 1 | 2 | 2 | 2017-09-26 | 2017-09-30 | HGVS c., not shifted | Settled |
| c.125\_128delTCTT | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, dna\_text: 1 | 1 | 1 | 2013-05-13 | 2013-05-13 | HGVS c., not shifted | Settled |
| c.126\_129del | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Current. | LIMS, hgvs\_c: 3 | 3 | 3 | 2021-08-10 | 2025-12-22 | HGVS c. | Already current |
| c.126\_129delCTTT | c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | Correct position; deleted bases are no longer written. | LIMS, hgvs\_c: 1; Registry, dna\_text: 1 | 2 | 2 | 2017-09-19 | 2022-01-01 | HGVS c., bases listed | Settled |
| c.134delC | c.135del | p.(Phe46LeufsTer16) | HBB | Codon 44 (-C) | Same deletion/insertion. HGVS places it at the most 3' position. | Registry, dna\_text: 1 | 1 | 1 | 2014-08-06 | 2014-08-06 | HGVS c., not shifted | Settled |
| c.135del | c.135del | p.(Phe46LeufsTer16) | HBB | Codon 44 (-C) | Current. | LIMS, hgvs\_c: 1 | 1 | 1 | 2021-10-28 | 2021-10-28 | HGVS c. | Already current |
| c.17\_18delCT | c.17\_18del | p.(Pro6ArgfsTer17) | HBB | Codon 5 (-CT) | Deleted bases are no longer written. | LIMS, hgvs\_c: 1; Registry, dna\_text: 2 | 3 | 2 | 2016-10-27 | 2018-01-20 | HGVS c., bases listed | Settled |

… (139 more rows in the original file)

**Sheet: By variant**

| One row per variant, with every old name it has had |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| In gene order. Positions are GRCh38 (NC\_000011.10), VCF-normalized. Classes beta0 / beta+ are from the general literature and need Katherine Cook's sign-off. |   |   |   |   |   |   |   |   |   |   |   |
| Current name | Protein | Gene | Common name | Class | GRCh38 HGVS | VCF pos | REF | ALT | Old names in our files | People | Note |
| c.-151C&gt;T | p.? | HBB | -101 C&gt;T | beta+ | NC\_000011.10:g.5227172G&gt;A | 5227172 | G | A | -101 C&gt;T | 3 |   |
| c.-138C&gt;T | p.? | HBB | -88 C&gt;T | beta+ | NC\_000011.10:g.5227159G&gt;A | 5227159 | G | A | -88 C&gt;T<br>c.-88C&gt;T | 9 |   |
| c.-137C&gt;G | p.? | HBB | -87 C&gt;G | beta+ | NC\_000011.10:g.5227158G&gt;C | 5227158 | G | C | -87 C&gt;G<br>-87C&gt;G | 3 |   |
| c.-79A&gt;G | p.? | HBB | -29 A&gt;G | beta+ | NC\_000011.10:g.5227100T&gt;C | 5227100 | T | C | -29 A&gt;G<br>c.-29A&gt;G | 11 |   |
| c.-78A&gt;G | p.? | HBB | -28 A&gt;G | beta+ | NC\_000011.10:g.5227099T&gt;C | 5227099 | T | C | -28 A&gt;G<br>c.-28A&gt;G | 3 |   |
| c.-29G&gt;A | p.? | HBB | 5'UTR +22 G&gt;A (CAP +22) | beta+ | NC\_000011.10:g.5227050C&gt;T | 5227050 | C | T | 5'UTR +22 G&gt;A | 2 |   |
| c.9T&gt;C | p.(His3=) | HBB | Codon 2 CAC/CAT polymorphism | benign | NC\_000011.10:g.5227013A&gt;G | 5227013 | A | G | only the current name | 153 |   |
| c.19G&gt;A | p.(Glu7Lys) | HBB | Hb C (codon 6 GAG&gt;AAG, Glu6Lys old numbering) | C | NC\_000011.10:g.5227003C&gt;T | 5227003 | C | T | 6 GAG&gt;AAG<br>Hb C<br>HbC c.19G&gt;A p.E7K<br>p.Glu6Lys | 54 |   |
| c.17\_18del | p.(Pro6ArgfsTer17) | HBB | Codon 5 (-CT) | beta0 | NC\_000011.10:g.5227004\_5227005del | 5227003 | CAG | C | 5 del CT<br>c.17\_18delCT | 3 |   |
| c.20A&gt;T | p.(Glu7Val) | HBB | Hb S (codon 6 GAG&gt;GTG, Glu6Val old numbering) | S | NC\_000011.10:g.5227002T&gt;A | 5227002 | T | A | 6 A&gt;T<br>6 GAG&gt;GTG<br>Hb S<br>HbS c.20A&gt;T p.E7V<br>c.20A&gt;T (p.Glu6Val)<br>β6 Glu→Val | 283 |   |
| c.20del | p.(Glu7GlyfsTer13) | HBB | Codon 6 (-A) | beta0 | NC\_000011.10:g.5227002del | 5227001 | CT | C | 6 del A | 3 |   |
| c.25\_26del | p.(Lys9ValfsTer14) | HBB | Codon 8 (-AA) | beta0 | NC\_000011.10:g.5226996\_5226997del | 5226995 | CTT | C | 8 del AA<br>c.25\_26delAA | 4 |   |
| c.27dup | p.(Ser10ValfsTer14) | HBB | Codon 8/9 (+G) | beta0 | NC\_000011.10:g.5226995dup | 5226994 | A | AC | 9-Aug ins G<br>CD8/9 (+G)<br>c.27\_28insG<br>c.27dupG | 5 |   |
| c.47G&gt;A | p.(Trp16Ter) | HBB | Codon 15 TGG&gt;TAG | beta0 | NC\_000011.10:g.5226975C&gt;T | 5226975 | C | T | only the current name | 1 |   |
| c.51del | p.(Lys18ArgfsTer2) | HBB | Codon 16 (-C) | beta0 | NC\_000011.10:g.5226971del | 5226970 | TG | T | 16 del C | 2 |   |
| c.52A&gt;T | p.(Lys18Ter) | HBB | Codon 17 AAG&gt;TAG | beta0 | NC\_000011.10:g.5226970T&gt;A | 5226970 | T | A | 17 AAG&gt;TAG<br>c.52A&gt;T (K17X) | 3 |   |
| c.59A&gt;G | p.(Asn20Ser) | HBB | Hb Malay (codon 19 AAC&gt;AGC) | beta+ | NC\_000011.10:g.5226963T&gt;C | 5226963 | T | C | 19 AAC&gt;AGC<br>c.59A&gt;G (Hb Malay) | 2 |   |
| c.67G&gt;C | p.(Glu23Gln) | HBB | Hb D-Iran (codon 22 GAA&gt;CAA) | Hb variant | NC\_000011.10:g.5226955C&gt;G | 5226955 | C | G | only the current name | 1 |   |
| c.68A&gt;C | p.(Glu23Ala) | HBB | Hb G-Coushatta (codon 22 GAA&gt;GCA) | Hb variant | NC\_000011.10:g.5226954T&gt;G | 5226954 | T | G | only the current name | 1 |   |
| c.75T&gt;A | p.(Gly25=) | HBB | Codon 24 GGT&gt;GGA | beta+ | NC\_000011.10:g.5226947A&gt;T | 5226947 | A | T | 24 T&gt;A | 3 |   |
| c.79G&gt;A | p.(Glu27Lys) | HBB | Hb E (codon 26 GAG&gt;AAG) | E | NC\_000011.10:g.5226943C&gt;T | 5226943 | C | T | 26 GAG&gt;AAG<br>Hb E<br>c.79G&gt;A (p.Glu26Lys)<br>c.79G&gt;A p.E27K | 18 |   |
| c.92G&gt;C | p.(Arg31Thr) | HBB | Codon 30 AGG&gt;ACG (Hb Monroe) | beta0 | NC\_000011.10:g.5226930C&gt;G | 5226930 | C | G | 30 AGG&gt;ACG | 2 |   |
| c.92+1G&gt;A | p.? | HBB | IVS-I-1 G&gt;A | beta0 | NC\_000011.10:g.5226929C&gt;T | 5226929 | C | T | IVS-I-1 G&gt;A | 4 |   |
| c.92+1G&gt;T | p.? | HBB | IVS-I-1 G&gt;T | beta0 | NC\_000011.10:g.5226929C&gt;A | 5226929 | C | A | IVS-I-1 G&gt;T | 2 |   |
| c.92+5G&gt;C | p.? | HBB | IVS-I-5 G&gt;C | beta+ | NC\_000011.10:g.5226925C&gt;G | 5226925 | C | G | IVS1+5G&gt;C | 4 |   |
| c.92+6T&gt;C | p.? | HBB | IVS-I-6 T&gt;C | beta+ | NC\_000011.10:g.5226924A&gt;G | 5226924 | A | G | IVS-I-6 T&gt;C<br>IVS1+6T&gt;C | 4 |   |
| c.93-21G&gt;A | p.? | HBB | IVS-I-110 G&gt;A | beta+ | NC\_000011.10:g.5226820C&gt;T | 5226820 | C | T | IVS I nt110 G-A<br>IVS-I-110 G&gt;A<br>IVS1-110G&gt;A<br>IVS1-21G&gt;A | 9 |   |
| c.112del | p.(Trp38GlyfsTer24) | HBB | Codon 36/37 (-T) | beta0 | NC\_000011.10:g.5226781del | 5226779 | CA | C | 36/37 del T<br>c.111delT | 2 |   |
| c.114G&gt;A | p.(Trp38Ter) | HBB | Codon 37 TGG&gt;TGA | beta0 | NC\_000011.10:g.5226778C&gt;T | 5226778 | C | T | 37 TGG&gt;TGA | 2 |   |
| c.118C&gt;T | p.(Gln40Ter) | HBB | Codon 39 CAG&gt;TAG (Q39X old numbering) | beta0 | NC\_000011.10:g.5226774G&gt;A | 5226774 | G | A | 39 C&gt;T<br>39 CAG&gt;TAG<br>c.118C&gt;T p.Q40\*<br>c.39C&gt;T (Q39X)<br>n.168C&gt;T<br>p.Gln39X | 16 |   |
| c.126\_129del | p.(Phe42LeufsTer19) | HBB | Codon 41/42 (-TTCT / -CTTT) | beta0 | NC\_000011.10:g.5226765\_5226768del | 5226762 | CAAAG | C | 41/42 del CTTT<br>41/42 del TTCT<br>CD41/42 (-TTCT)<br>c.124\_127delTTCT<br>c.125\_128delTCTT<br>c.126\_129delCTTT | 9 |   |
| c.135del | p.(Phe46LeufsTer16) | HBB | Codon 44 (-C) | beta0 | NC\_000011.10:g.5226758del | 5226756 | AG | A | 44 del C<br>c.134delC | 3 |   |
| c.217dup | p.(Ser73LysfsTer2) | HBB | Codon 71/72 (+A) | beta0 | NC\_000011.10:g.5226675dup | 5226674 | C | CT | 71/72 ins A<br>c.216\_217insA | 2 |   |
| c.220G&gt;A | p.(Asp74Asn) | HBB | Hb Korle-Bu (codon 73 GAT&gt;AAT); with c.20A&gt;T on the same chromosome it is Hb C-Harlem | Hb variant | NC\_000011.10:g.5226672C&gt;T | 5226672 | C | T | Hb C-Harlem | 6 |   |
| c.251del | p.(Gly84AlafsTer6) | HBB | Codon 82/83 (-G) | beta0 | NC\_000011.10:g.5226643del | 5226640 | GC | G | 82/83 del G<br>c.249delG | 2 |   |
| c.315+1G&gt;A | p.? | HBB | IVS-II-1 G&gt;A | beta0 | NC\_000011.10:g.5226576C&gt;T | 5226576 | C | T | IVS-II-1 G&gt;A<br>IVS2+1G&gt;A | 4 |   |
| c.315+16G&gt;C | p.? | HBB | IVS-II-16 polymorphism | benign | NC\_000011.10:g.5226561C&gt;G | 5226561 | C | G | only the current name | 129 |   |
| c.315+74T&gt;G | p.? | HBB | IVS-II-74 polymorphism | benign | NC\_000011.10:g.5226503A&gt;C | 5226503 | A | C | only the current name | 82 |   |
| c.316-197C&gt;T | p.? | HBB | IVS-II-654 C&gt;T | beta+ | NC\_000011.10:g.5225923G&gt;A | 5225923 | G | A | IVS-II-654 C&gt;T | 4 |   |
| c.316-106C&gt;G | p.? | HBB | IVS-II-745 C&gt;G | beta+ | NC\_000011.10:g.5225832G&gt;C | 5225832 | G | C | only the current name | 3 |   |
| c.316-14T&gt;G | p.? | HBB | IVS-II-837 T&gt;G | beta+ | NC\_000011.10:g.5225740A&gt;C | 5225740 | A | C | IVS-II-837 T&gt;G | 2 |   |
| c.316-3C&gt;A | p.? | HBB | IVS-II-848 C&gt;A | beta+ | NC\_000011.10:g.5225729G&gt;T | 5225729 | G | T | IVS-II-848 C&gt;A | 2 |   |
| c.316-2A&gt;G | p.? | HBB | IVS-II-849 A&gt;G | beta0 | NC\_000011.10:g.5225728T&gt;C | 5225728 | T | C | IVS-II-849 A&gt;G | 2 |   |
| c.364G&gt;A | p.(Glu122Lys) | HBB | Hb O-Arab (codon 121 GAA&gt;AAA) | Hb variant | NC\_000011.10:g.5225678C&gt;T | 5225678 | C | T | Hb O-Arab<br>c.364G&gt;A p.E122K | 7 |   |
| c.364G&gt;C | p.(Glu122Gln) | HBB | Hb D-Punjab / D-Los Angeles (codon 121 GAA&gt;CAA) | Hb variant | NC\_000011.10:g.5225678C&gt;G | 5225678 | C | G | c.364G&gt;C (p.Glu121Gln) | 2 |   |
| c.364G&gt;T | p.(Glu122Ter) | HBB | Codon 121 GAA&gt;TAA | beta0 | NC\_000011.10:g.5225678C&gt;A | 5225678 | C | A | 121 GAA&gt;TAA | 1 |   |
| c.\*110T&gt;C | p.? | HBB | Poly(A) signal AATAAA&gt;AACAAA | beta+ | NC\_000011.10:g.5225488A&gt;G | 5225488 | A | G | PolyA AATAAA&gt;AACAAA | 3 |   |
| 1.39 kb HBB deletion |   | HBB cluster | 1.39 kb HBB deletion | beta0 |   |   |   |   | 1.39 kb HBB deletion, het | 4 | Breakpoints are not in the files, so no HGVS description yet. Removes the start of the gene: sequencing shows only the other allele and looks homozygous. |
| 619 bp HBB deletion |   | HBB cluster | 619 bp HBB deletion | beta0 |   |   |   |   | 619 bp HBB deletion, het | 4 | Breakpoints are not in the files, so no HGVS description yet. Removes the end of the gene: sequencing of exons 1 and 2 looks heterozygous. |
| HPFH-2 (Ghana) deletion |   | HBB cluster | HPFH-2 (Ghana) deletion | HPFH |   |   |   |   | HPFH-2 (Ghana) deletion, het | 3 | Breakpoints are not in the files, so no HGVS description yet. Removes HBB: sequencing shows only the other allele and looks homozygous. |
| Hb Lepore (HBD-HBB fusion) |   | HBB cluster | Hb Lepore (HBD-HBB fusion) | Lepore |   |   |   |   | Hb Lepore (HBD-HBB fusion), het | 1 | Lepore type and breakpoints are not in the files, so no HGVS description yet. |
| -a3.7 deletion |   | HBA cluster | -a3.7 deletion | alpha |   |   |   |   | -a3.7 | 39 | One alpha gene lost. Breakpoints not in the files. |
| -a4.2 deletion |   | HBA cluster | -a4.2 deletion | alpha |   |   |   |   | -a4.2 | 1 | One alpha gene lost. Breakpoints not in the files. |
| --SEA deletion |   | HBA cluster | --SEA deletion | alpha |   |   |   |   | --SEA | 2 | Both alpha genes lost on one chromosome. Breakpoints not in the files. |
| anti-3.7 alpha triplication |   | HBA cluster | anti-3.7 alpha triplication | alpha |   |   |   |   | aaa(anti3.7) | 1 | One extra alpha gene. Breakpoints not in the files. |
| c.427T&gt;C | p.(Ter143GlnextTer31) | HBA2 | Hb Constant Spring (codon 142 TAA&gt;CAA) | alpha |   |   |   |   | HBA2:c.427T&gt;C | 1 | Reported by MLPA. No HBA2 reference in the folder to check it against. Coordinates not needed in this phase. |
| Hb G-Philadelphia | p.(Asn69Lys) | HBA1 or HBA2 | Hb G-Philadelphia | alpha |   |   |   |   | Hb G-Philadelphia | 8 | Alpha chain, not beta. Seen on HPLC/IEF only, so gene and base are not known: HBA2 NM\_000517.6 or HBA1 NM\_000558.5, c.207C&gt;G or c.207C&gt;A. |

… (2 more rows in the original file)

**Sheet: Not variant names**

| Words and codes in our files that are not a variant |   |   |   |
|---|---|---|---|
| Kept as received in HGR-2. Do not convert these to a variant. |   |   |   |
| Written as | What it means | Where it appears | Rows |
| N (allele slot) | Not "normal". On RFLP, ASO and ARMS it means the site was not on the panel or not seen. On Sanger it means no second variant was found. | Registry, allele slots | 47 |
| Hb A (allele slot) | No variant seen on the protein from that allele. | Registry, allele slots | 166 |
| β-thal (allele slot) | A beta-thalassemia allele, variant not stated. 118 people had it; DNA now names the variant in all but 3. Always write the variant. | Registry, allele slots | 135 |
| S, A (A-T87Q), A2 | The Hb A-T87Q is made by the lovo-cel gene therapy. It is not inherited and is not a variant of the patient. | Registry, hb\_pattern | 2 |
| A, S, H, hybrid | H is Hb Hasharon (alpha chain), not Hb H. | Registry, hb\_pattern | 1 |
| A, S, O, hybrid | O is Hb O-Indonesia (alpha chain), not Hb O-Arab. | Registry, hb\_pattern | 1 |
| G in A, G / A, S, G, hybrid / A, C, G, hybrid | Hb G-Philadelphia (alpha chain). | Registry, hb\_pattern | 8 |
| G in S, G, F | A beta-chain G: sequencing shows Hb G-Coushatta, c.68A&gt;C. | Registry, hb\_pattern | 1 |
| D in S, D, F | Any Hb D. Needs sequencing: D-Punjab with S is severe, D-Iran with S is mild. | Registry, hb\_pattern | 4 |
| aa/aa | Four alpha genes, normal. | MLPA runs, hba\_cluster\_call | 116 |
| No HBB del/dup | No deletion or duplication at HBB. | MLPA runs, hbb\_cluster\_call | 147 |
| no call | Test failed. Not a negative result. | MLPA runs | 2 |
| Hb C trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 13 |
| Hb C-Harlem trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb C-β thal | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb C/G-Philadelphia | Hb C trait with an alpha variant. | Registry, reported\_as | 1 |
| Hb CC | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 2 |
| Hb E trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 5 |
| Hb E-β thal | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 7 |
| Hb EE | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 3 |
| Hb G-Philadelphia trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 2 |
| Hb O-Arab trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb S + Hb A | After lovo-cel gene therapy. The patient's inherited genotype is SS. | Registry, reported\_as | 2 |
| Hb S / C-Harlem | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb S heterozygous (Dde I) | The Dde I digest cannot see Hb C. All three people called this have Hb SC on sequencing. | Registry, reported\_as | 3 |
| Hb S trait | One Hb S allele. 3 of these rows are transplant recipients with SS whose blood now shows the donor. | Registry, reported\_as | 43 |
| Hb S with high F | After exa-cel gene therapy. Not the inherited genotype. | Registry, reported\_as | 2 |
| Hb S-β+ thal | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 20 |
| Hb S-β0 thal | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 7 |
| Hb S-β0 thal ? | This patient has Hb S with Hb Lepore. | Registry, reported\_as | 1 |
| Hb S/G-Philadelphia | Hb S trait with an alpha variant. Not a sickle cell disease genotype. | Registry, reported\_as | 5 |
| Hb S/Hasharon | Hb S trait with an alpha variant. | Registry, reported\_as | 1 |
| Hb S/O-Indonesia | Hb S trait with an alpha variant. Not Hb S/O-Arab. | Registry, reported\_as | 1 |
| Hb SC | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 33 |
| Hb SD | See Hb D. | Registry, reported\_as | 4 |
| Hb SE | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 2 |
| Hb SG | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb SO-Arab | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 1 |
| Hb SS | HPLC wording. HPLC cannot tell SS from S-beta0 or S with a deletion. DNA has changed it in 8 people. Write SS only when DNA shows it. | Registry, reported\_as | 90 |
| Hb SS / S-β0 | Not separated by HPLC. DNA settles it. | Registry, reported\_as | 37 |
| Normal | Normal by HPLC only. Eight people with this wording have an alpha-globin deletion, triplication or variant on MLPA; one was a transplant recipient showing the donor. | Registry, reported\_as | 16 |
| see HPLC | No interpretation on the DNA row. Read the variant text. | Registry, reported\_as | 110 |
| β-thalassemia major/intermedia | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 16 |
| β-thalassemia trait | Interpretation of the pattern, not a variant name. The variants are on the DNA rows. | Registry, reported\_as | 67 |
| F | Only Hb F: beta-thalassemia major likely. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 3 |
| FAC | Hb C trait likely. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 11 |
| FAS | More A than S: Hb S trait likely. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 11 |
| FC | Hb CC or C-beta thalassemia. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 1 |
| FE | Hb EE or E-beta thalassemia. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 9 |
| FS | F, S and no A: SS, S-beta0 or S with a deletion. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 25 |
| FSA | More S than A: S-beta+ likely. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 11 |
| FSC | Hb SC likely. Letters are in order of amount. Screen only. | Newborn referrals, initial\_pattern | 11 |
