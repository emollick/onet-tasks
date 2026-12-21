# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## sacriver\_dw\_PY2026\_draft.db

[Open the file](output/sacriver_dw_PY2026_draft.db) · SQLite database, 2.1 MB

**Table: dim\_supplier** (6 rows)

| supplier\_id | supplier\_name | city | state |
|---|---|---|---|
| HFM | Hartsell Feed Mills, Inc. | Carthage | MO |
| KWG | Kinzer Wire &amp; Gate Co. | Fort Smith | AR |
| OCA | Ozark Crest Animal Health | Joplin | MO |
| TLP | Tallgrass Lawn &amp; Power, Inc. | Emporia | KS |
| BSS | Bluestem Seed Company | Marshall | MO |
| MHW | Marlow Hardware Distributing | Tulsa | OK |

**Table: dim\_member** (34 rows)

| member\_id | member\_name | city | state | joined\_date | withdrawn\_date |
|---|---|---|---|---|---|
| 1003 | Wheeler's Feed &amp; Supply, Inc. | Bolivar | MO | 1998-06-01 |   |
| 1006 | Rose Farm &amp; Home LLC | Marshfield | MO | 2001-06-01 |   |
| 1009 | Pomme de Terre Farm Supply, Inc. | Hermitage | MO | 2003-06-01 |   |
| 1012 | Finley Valley Feed LLC | Ozark | MO | 1999-06-01 |   |
| 1014 | Buffalo Ranch Store LLC | Buffalo | MO | 2006-06-01 |   |
| 1017 | Niangua Valley Ag Supply | Lebanon | MO | 2002-06-01 |   |
| 1018 | Porter Mercantile Co. | Ava | MO | 1998-06-01 |   |
| 1021 | Wright County Feed &amp; Seed | Mountain Grove | MO | 2005-06-01 |   |
| 1023 | Howell Valley Farm Center, Inc. | West Plains | MO | 2000-06-01 |   |
| 1026 | Aurora Feed &amp; Hardware | Aurora | MO | 2004-06-01 |   |
| 1027 | Monett Stockman's Supply LLC | Monett | MO | 2008-06-01 |   |
| 1030 | Lawrence County Farm Store | Mount Vernon | MO | 2007-06-01 |   |
| 1033 | Cedar County Ranch &amp; Home | Stockton | MO | 2009-06-01 |   |
| 1034 | Osage Prairie Supply, Inc. | Nevada | MO | 2010-06-01 |   |
| 1038 | Dade County Feed Company | Greenfield | MO | 2003-06-01 |   |

… (19 more rows in the original file)

**Table: dim\_store** (49 rows)

| store\_key | store\_no | store\_name | state | member\_id | eff\_from | eff\_to | is\_current |
|---|---|---|---|---|---|---|---|
| 2001 | 101 | Bolivar | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2002 | 102 | Humansville | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2003 | 103 | Fair Play | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2004 | 106 | Marshfield | MO | 1006 | 2019-01-01 | 9999-12-31 | 1 |
| 2005 | 107 | Conway | MO | 1006 | 2019-01-01 | 9999-12-31 | 1 |
| 2006 | 110 | Hermitage | MO | 1009 | 2019-01-01 | 9999-12-31 | 1 |
| 2007 | 111 | Wheatland | MO | 1009 | 2019-01-01 | 9999-12-31 | 1 |
| 2008 | 117 | Urbana | MO | 1009 | 2019-01-01 | 2025-12-01 | 0 |
| 2009 | 120 | Ozark | MO | 1012 | 2019-01-01 | 9999-12-31 | 1 |
| 2010 | 121 | Nixa | MO | 1012 | 2019-01-01 | 9999-12-31 | 1 |
| 2011 | 124 | Buffalo | MO | 1014 | 2019-01-01 | 9999-12-31 | 1 |
| 2012 | 128 | Lebanon | MO | 1017 | 2019-01-01 | 9999-12-31 | 1 |
| 2013 | 129 | Phillipsburg | MO | 1017 | 2019-01-01 | 9999-12-31 | 1 |
| 2014 | 131 | Ava | MO | 1018 | 2019-01-01 | 9999-12-31 | 1 |
| 2015 | 133 | Mountain Grove | MO | 1021 | 2019-01-01 | 9999-12-31 | 1 |

… (34 more rows in the original file)

**Table: dim\_item** (55 rows)

| item\_key | sku | supplier\_id | item\_desc | program\_class | eff\_from | eff\_to |
|---|---|---|---|---|---|---|
| 501 | H1012 | HFM | 12% Sweet Horse Feed 50# | STD | 2019-01-01 | 9999-12-31 |
| 502 | H1014 | HFM | 14% Cattle Creep Pellet 50# | STD | 2019-01-01 | 9999-12-31 |
| 503 | H1020 | HFM | 20% Range Cube 50# | STD | 2019-01-01 | 9999-12-31 |
| 504 | H1116 | HFM | 16% Layer Crumble 50# | STD | 2019-01-01 | 9999-12-31 |
| 505 | H1138 | HFM | 38% Protein Tub 200# | STD | 2019-01-01 | 9999-12-31 |
| 506 | H1160 | HFM | Grower Ration Bulk Ton | STD | 2019-01-01 | 9999-12-31 |
| 507 | H1165 | HFM | Finisher Ration Bulk Ton | STD | 2019-01-01 | 9999-12-31 |
| 508 | H1210 | HFM | Goat Developer 16% 50# | STD | 2019-01-01 | 9999-12-31 |
| 509 | H1801 | HFM | CTC 4G Crumble 50# | MED | 2019-01-01 | 9999-12-31 |
| 510 | H1804 | HFM | Calf Starter B-90 50# | MED | 2019-01-01 | 9999-12-31 |
| 511 | H1330 | HFM | Mineral Block w/ Fly Control 33# | STD | 2019-01-01 | 2026-02-01 |
| 512 | H1330 | HFM | Mineral Block w/ Fly Control 33# | MED | 2026-02-01 | 9999-12-31 |
| 513 | K-BW4 | KWG | Barbed Wire 4pt 1320' | STD | 2019-01-01 | 9999-12-31 |
| 514 | K-WW47 | KWG | Woven Wire 47in 330' | STD | 2019-01-01 | 9999-12-31 |
| 515 | K-TP6 | KWG | T-Post 6ft 1.25# | STD | 2019-01-01 | 9999-12-31 |

… (40 more rows in the original file)

**Table: fact\_purchase** (17,211 rows)

| purchase\_id | supplier\_id | store\_key | item\_key | doc\_type | invoice\_no | invoice\_line | doc\_date | orig\_invoice\_no | qty | ext\_amount | freight\_amount | load\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 300001 | BSS | 2036 | 541 | INV | 30261 | 1 | 2024-06-04 |   | 1 | 224.75 | 0 | 2024-06-07 |
| 300002 | BSS | 2036 | 536 | INV | 30261 | 2 | 2024-06-04 |   | 2 | 124.2 | 0 | 2024-06-07 |
| 300003 | HFM | 2036 | 505 | INV | 718201 | 1 | 2024-06-03 |   | 23 | 2267.8 | 0 | 2024-06-07 |
| 300004 | HFM | 2036 | 503 | INV | 718201 | 2 | 2024-06-03 |   | 185 | 2099.75 | 37.23 | 2024-06-07 |
| 300005 | HFM | 2005 | 505 | INV | 718202 | 1 | 2024-06-03 |   | 5 | 493 | 11.64 | 2024-06-07 |
| 300006 | HFM | 2005 | 508 | INV | 718202 | 2 | 2024-06-03 |   | 42 | 587.16 | 13.52 | 2024-06-07 |
| 300007 | HFM | 2005 | 510 | INV | 718202 | 3 | 2024-06-03 |   | 51 | 1012.35 | 22.46 | 2024-06-07 |
| 300008 | HFM | 2039 | 505 | INV | 718203 | 1 | 2024-06-03 |   | 15 | 1479 | 37.33 | 2024-06-07 |
| 300009 | HFM | 2039 | 503 | INV | 718203 | 2 | 2024-06-03 |   | 214 | 2428.9 | 0 | 2024-06-07 |
| 300010 | HFM | 2044 | 504 | INV | 718204 | 1 | 2024-06-03 |   | 61 | 777.14 | 25.2 | 2024-06-07 |
| 300011 | HFM | 2044 | 507 | INV | 718204 | 2 | 2024-06-03 |   | 2 | 549.5 | 15.65 | 2024-06-07 |
| 300012 | HFM | 2044 | 505 | INV | 718204 | 3 | 2024-06-03 |   | 4 | 394.4 | 10.86 | 2024-06-07 |
| 300013 | HFM | 2038 | 504 | INV | 718205 | 1 | 2024-06-03 |   | 127 | 1617.98 | 0 | 2024-06-07 |
| 300014 | HFM | 2038 | 506 | INV | 718205 | 2 | 2024-06-03 |   | 6 | 1719 | 39.14 | 2024-06-07 |
| 300015 | HFM | 2038 | 507 | INV | 718205 | 3 | 2024-06-03 |   | 6 | 1648.5 | 24.96 | 2024-06-07 |

… (17,196 more rows in the original file)

**Table: fact\_advance** (988 rows)

| advance\_id | program\_year | quarter | supplier\_id | member\_id | purchases | advance\_amount | status | paid\_date | check\_no |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025 | Q1 | BSS | 1003 | 6211.5 | 124.23 | POSTED | 2024-09-27 | 5211 |
| 2 | 2025 | Q1 | BSS | 1006 | 3575.75 | 71.52 | POSTED | 2024-09-27 | 5212 |
| 3 | 2025 | Q1 | BSS | 1009 | 8575.2 | 171.5 | POSTED | 2024-09-27 | 5213 |
| 4 | 2025 | Q1 | BSS | 1012 | 7332.85 | 146.66 | POSTED | 2024-09-27 | 5214 |
| 5 | 2025 | Q1 | BSS | 1014 | 2856.8 | 57.14 | POSTED | 2024-09-27 | 5215 |
| 6 | 2025 | Q1 | BSS | 1017 | 5446.5 | 108.93 | POSTED | 2024-09-27 | 5216 |
| 7 | 2025 | Q1 | BSS | 1018 | 1152.7 | 23.05 | POSTED | 2024-09-27 | 5217 |
| 8 | 2025 | Q1 | BSS | 1021 | 2467.2 | 49.34 | POSTED | 2024-09-27 | 5218 |
| 9 | 2025 | Q1 | BSS | 1023 | 10361.2 | 207.22 | POSTED | 2024-09-27 | 5219 |
| 10 | 2025 | Q1 | BSS | 1026 | 2397.2 | 47.94 | POSTED | 2024-09-27 | 5220 |
| 11 | 2025 | Q1 | BSS | 1027 | 5201.9 | 104.04 | POSTED | 2024-09-27 | 5221 |
| 12 | 2025 | Q1 | BSS | 1030 | 2376.7 | 47.53 | POSTED | 2024-09-27 | 5222 |
| 13 | 2025 | Q1 | BSS | 1033 | 1677.1 | 33.54 | POSTED | 2024-09-27 | 5223 |
| 14 | 2025 | Q1 | BSS | 1034 | 6831.35 | 136.63 | POSTED | 2024-09-27 | 5224 |
| 15 | 2025 | Q1 | BSS | 1038 | 1620.7 | 32.41 | POSTED | 2024-09-27 | 5225 |

… (973 more rows in the original file)

**Table: fact\_supplier\_remittance** (14 rows)

| remittance\_id | program\_year | supplier\_id | remit\_type | received\_date | amount | supplier\_ref | memo |
|---|---|---|---|---|---|---|---|
| 1 | 2025 | HFM | CY | 2025-06-11 | 58258.6 | HFM-RB-0611 |   |
| 2 | 2025 | KWG | CY | 2025-06-13 | 28018.1 | KW 25-0418 |   |
| 3 | 2025 | BSS | CY | 2025-06-17 | 22739 | BSC/25/077 |   |
| 4 | 2025 | MHW | CY | 2025-06-18 | 32792.7 | R0025591 |   |
| 5 | 2025 | TLP | CY | 2025-08-27 | 13598.6 | TG-REB-25-31 |   |
| 6 | 2026 | HFM | CY | 2026-06-10 | 63428.9 | HFM-RB-0688 |   |
| 7 | 2025 | HFM | PYA | 2026-06-10 | -61.52 | HFM-RB-0688 | 2024-25 credits issued after 5/31/25 |
| 8 | 2026 | OCA | CY | 2026-06-12 | 36000 | OC-GF-2026-07 | Growth fund 2025-26 |
| 9 | 2026 | KWG | CY | 2026-06-12 | 33817.9 | KW 26-0433 |   |
| 10 | 2025 | KWG | PYA | 2026-06-12 | -44.54 | KW 26-0433 | 2024-25 credits issued after 5/31/25 |
| 11 | 2026 | BSS | CY | 2026-06-16 | 27000.3 | BSC/26/081 |   |
| 12 | 2025 | BSS | PYA | 2026-06-16 | -2516.08 | BSC/26/081 | 2024-25 credits issued after 5/31/25 |
| 13 | 2026 | MHW | CY | 2026-06-17 | 25958.6 | R0026304 | Short - see advice 6/17 |
| 14 | 2025 | MHW | PYA | 2026-06-17 | -3.18 | R0026304 | 2024-25 credits issued after 5/31/25 |

**Table: fact\_settlement** (335 rows)

| settlement\_id | program\_year | member\_id | supplier\_id | qualifying\_purchases | gross\_rebate | retention | net\_rebate | advances\_applied | status | posted\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025 | 1003 | HFM | 213721 | 3740.13 | 374.01 | 3366.12 | 1518.8 | POSTED | 2025-07-11 |
| 2 | 2025 | 1006 | HFM | 137016 | 2397.77 | 239.78 | 2157.99 | 1053.99 | POSTED | 2025-07-11 |
| 3 | 2025 | 1009 | HFM | 327472 | 8186.81 | 818.68 | 7368.13 | 2469.3 | POSTED | 2025-07-11 |
| 4 | 2025 | 1012 | HFM | 366617 | 9165.42 | 916.54 | 8248.88 | 2762.8 | POSTED | 2025-07-11 |
| 5 | 2025 | 1014 | HFM | 81993.5 | 819.93 | 81.99 | 737.94 | 657.08 | POSTED | 2025-07-11 |
| 6 | 2025 | 1017 | HFM | 153672 | 2689.26 | 268.93 | 2420.33 | 1186.14 | POSTED | 2025-07-11 |
| 7 | 2025 | 1018 | HFM | 88664.7 | 886.65 | 88.67 | 797.98 | 663.4 | POSTED | 2025-07-11 |
| 8 | 2025 | 1021 | HFM | 91552.3 | 915.52 | 91.55 | 823.97 | 696.76 | POSTED | 2025-07-11 |
| 9 | 2025 | 1023 | HFM | 251525 | 6288.13 | 628.81 | 5659.32 | 1990.27 | POSTED | 2025-07-11 |
| 10 | 2025 | 1026 | HFM | 65878.7 | 658.79 | 65.88 | 592.91 | 487.17 | POSTED | 2025-07-11 |
| 11 | 2025 | 1027 | HFM | 210235 | 3679.11 | 367.91 | 3311.2 | 1597.3 | POSTED | 2025-07-11 |
| 12 | 2025 | 1030 | HFM | 51396.5 | 513.97 | 51.4 | 462.57 | 371.88 | POSTED | 2025-07-11 |
| 13 | 2025 | 1033 | HFM | 73275.8 | 732.76 | 73.28 | 659.48 | 512.33 | POSTED | 2025-07-11 |
| 14 | 2025 | 1034 | HFM | 237003 | 4147.56 | 414.76 | 3732.8 | 1783.11 | POSTED | 2025-07-11 |
| 15 | 2025 | 1038 | HFM | 61135.3 | 611.35 | 61.14 | 550.21 | 475.95 | POSTED | 2025-07-11 |

… (320 more rows in the original file)

**Table: rule\_advance\_rate** (6 rows)

| supplier\_id | rate | eff\_from | eff\_to | authority |
|---|---|---|---|---|
| HFM | 0.01 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| KWG | 0.015 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| TLP | 0.02 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| BSS | 0.02 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| MHW | 0.01 | 2024-06-01 | 2025-06-01 | Board 2024-05-21 |
| MHW | 0.012 | 2025-06-01 | 9999-12-31 | Board 2025-05-20 |

**Table: rule\_program** (11 rows)

| supplier\_id | method | eff\_from | eff\_to | authority |
|---|---|---|---|---|
| HFM | VOLUME\_BY\_OWNER | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | VOLUME\_BY\_OWNER | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| KWG | STEP | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.3: 2024-25 rates were the left-hand column |
| KWG | STEP | 2025-06-01 | 2026-06-01 | Kinzer letter 2025-05-02, Supplier Terms 2025-26 rev 3 p.3 |
| OCA | GROWTH | 2025-06-01 | 2026-06-01 | Ozark Crest letter 2025-05-28, Supplier Terms 2025-26 rev 3 p.4 |
| TLP | VOLUME | 2024-06-01 | 2025-06-01 | Tallgrass letter 2024-03-03, two-year term, Supplier Terms 2025-26 rev 3 p.5 |
| TLP | VOLUME | 2025-06-01 | 2026-06-01 | Tallgrass letter 2024-03-03, two-year term, Supplier Terms 2025-26 rev 3 p.5 |
| BSS | VOLUME | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.6, Schedule A |
| BSS | VOLUME | 2025-06-01 | 2026-06-01 | Bluestem letter 2025-05-12, Supplier Terms 2025-26 rev 3 p.6 |
| MHW | VOLUME | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| MHW | VOLUME | 2025-06-01 | 2026-06-01 | Marlow letter 2025-04-30, Supplier Terms 2025-26 rev 3 p.7 |

**Table: rule\_rate** (31 rows)

| supplier\_id | volume\_from | rate | eff\_from | eff\_to | authority |
|---|---|---|---|---|---|
| HFM | 0 | 0.01 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | 100000 | 0.0175 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | 250000 | 0.025 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | 500000 | 0.0325 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | 0 | 0.01 | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| HFM | 100000 | 0.0175 | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| HFM | 250000 | 0.025 | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| HFM | 500000 | 0.0325 | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| KWG | 0 | 0.02 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.3: 2024-25 rates were the left-hand column |
| KWG | 40000 | 0.03 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.3: 2024-25 rates were the left-hand column |
| KWG | 100000 | 0.04 | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.3: 2024-25 rates were the left-hand column |
| KWG | 0 | 0.02 | 2025-06-01 | 2026-01-01 | Kinzer letter 2025-05-02, Supplier Terms 2025-26 rev 3 p.3 |
| KWG | 40000 | 0.03 | 2025-06-01 | 2026-01-01 | Kinzer letter 2025-05-02, Supplier Terms 2025-26 rev 3 p.3 |
| KWG | 100000 | 0.04 | 2025-06-01 | 2026-01-01 | Kinzer letter 2025-05-02, Supplier Terms 2025-26 rev 3 p.3 |
| KWG | 0 | 0.02 | 2026-01-01 | 2026-06-01 | Kinzer Amendment 1 of 2025-12-09, Supplier Terms 2025-26 rev 3 p.3 |

… (16 more rows in the original file)

**Table: rule\_excluded\_class** (8 rows)

| supplier\_id | program\_class | eff\_from | eff\_to | authority |
|---|---|---|---|---|
| HFM | MED | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| HFM | MED | 2025-06-01 | 2026-06-01 | Hartsell letter 2025-04-14, Supplier Terms 2025-26 rev 3 p.2 |
| TLP | GOV | 2024-06-01 | 2025-06-01 | Tallgrass letter 2024-03-03, two-year term, Supplier Terms 2025-26 rev 3 p.5 |
| TLP | GOV | 2025-06-01 | 2026-06-01 | Tallgrass letter 2024-03-03, two-year term, Supplier Terms 2025-26 rev 3 p.5 |
| BSS | TRT | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| BSS | TRT | 2025-06-01 | 2026-06-01 | Bluestem letter 2025-05-12, Supplier Terms 2025-26 rev 3 p.6 |
| MHW | CLO | 2024-06-01 | 2025-06-01 | Supplier Terms 2025-26 rev 3 p.1: 2024-25 terms were the same |
| MHW | CLO | 2025-06-01 | 2026-06-01 | Marlow letter 2025-04-30, Supplier Terms 2025-26 rev 3 p.7 |

**Table: rule\_setting** (8 rows)

| setting | supplier\_id | value | eff\_from | eff\_to | authority |
|---|---|---|---|---|---|
| RETENTION\_RATE | ALL | 0.1 | 2024-06-01 | 2025-06-01 | Policy F-7 of 2024-05-21. 10% agrees with every posted 2024-25 row |
| RETENTION\_RATE | ALL | 0.1 | 2025-06-01 | 9999-12-31 | Policy F-7 s.5, Board 2025-05-20 |
| RETENTION\_RATE | OCA | 0 | 2025-06-01 | 2026-06-01 | Ozark Crest letter 2025-05-28, Supplier Terms 2025-26 rev 3 p.4: no part may be kept |
| GROWTH\_FUND | OCA | 36000 | 2025-06-01 | 2026-06-01 | Ozark Crest letter 2025-05-28, Supplier Terms 2025-26 rev 3 p.4 |
| GROWTH\_CAP | OCA | 0.12 | 2025-06-01 | 2026-06-01 | Ozark Crest letter 2025-05-28, Supplier Terms 2025-26 rev 3 p.4 |
| MIN\_REBATE\_RATE | ALL | 0.015 | 2025-06-01 | 9999-12-31 | Board Motion 26-03, 2026-01-20 |
| SMALL\_PAYMENT | ALL | 25 | 2024-06-01 | 9999-12-31 | Policy F-7 s.9, Board 2025-05-20 |
| BUDGET\_TRANSFER | ALL | 12000 | 2025-06-01 | 2026-06-01 | Board Motion 26-08, 2026-05-19 (minutes not yet approved) |

**Table: rule\_supplier\_deduction** (1 rows)

| program\_year | supplier\_id | member\_id | amount | deduction\_date | authority |
|---|---|---|---|---|---|
| 2026 | MHW | 1042 | 1184.6 | 2026-06-17 | Marlow remittance advice R0026304 of 2026-06-17, past-due balance, acct 4471 |

**Table: rule\_not\_in\_good\_standing** (0 rows)

| program\_year | member\_id | authority |
|---|---|---|

**Table: rule\_carry\_collected** (0 rows)

| member\_id | amount | collected\_date | authority |
|---|---|---|---|

**Table: rule\_prior\_cutoff** (5 rows)

| program\_year | supplier\_id | cutoff\_date | authority |
|---|---|---|---|
| 2025 | HFM | 2025-06-20 | Warehouse notes, fact\_settlement, 2026-05-27 |
| 2025 | KWG | 2025-06-20 | Warehouse notes, fact\_settlement, 2026-05-27 |
| 2025 | BSS | 2025-06-20 | Warehouse notes, fact\_settlement, 2026-05-27 |
| 2025 | MHW | 2025-06-20 | Warehouse notes, fact\_settlement, 2026-05-27 |
| 2025 | TLP | 2025-09-05 | Warehouse notes, fact\_settlement, 2026-05-27 |

**Table: fact\_settlement\_program** (5 rows)

| program\_year | supplier\_id | as\_of | cash\_received | named\_deductions | rebates\_earned | rebates\_paid | left\_in\_clearing | status | posted\_date |
|---|---|---|---|---|---|---|---|---|---|
| 2026 | BSS | 2026-06-19 | 27000.3 | 0 | 25122.1 | 25122.1 | 1878.23 | DRAFT |   |
| 2026 | HFM | 2026-06-19 | 63428.9 | 0 | 63381.4 | 63381.4 | 47.53 | DRAFT |   |
| 2026 | KWG | 2026-06-19 | 33817.9 | 0 | 33817.9 | 33817.9 | 0 | DRAFT |   |
| 2026 | MHW | 2026-06-19 | 25958.6 | 1184.6 | 29039.8 | 27143.2 | 0 | DRAFT |   |
| 2026 | OCA | 2026-06-19 | 36000 | 0 | 36000 | 36000 | 0 | DRAFT |   |

**Table: fact\_settlement\_working** (243 rows)

| working\_id | program\_year | supplier\_id | member\_id | store\_no | step\_from | rate\_from | purchases | base\_purchases | level\_member\_id | level\_volume | rate | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026 | BSS | 1003 |   |   |   | 72672.6 |   | 1003 | 72672.6 | 0.045 | DRAFT |
| 2 | 2026 | BSS | 1006 |   |   |   | 32770.4 |   | 1006 | 32770.4 | 0.045 | DRAFT |
| 3 | 2026 | BSS | 1009 |   |   |   | 39606.2 |   | 1009 | 39606.2 | 0.045 | DRAFT |
| 4 | 2026 | BSS | 1012 |   |   |   | 72077.6 |   | 1012 | 72077.6 | 0.045 | DRAFT |
| 5 | 2026 | BSS | 1014 |   |   |   | 20592 |   | 1014 | 20592 | 0.02 | DRAFT |
| 6 | 2026 | BSS | 1017 |   |   |   | 30628.3 |   | 1017 | 30628.3 | 0.045 | DRAFT |
| 7 | 2026 | BSS | 1018 |   |   |   | 19927 |   | 1018 | 19927 | 0.02 | DRAFT |
| 8 | 2026 | BSS | 1021 |   |   |   | 17011.6 |   | 1021 | 17011.6 | 0.02 | DRAFT |
| 9 | 2026 | BSS | 1023 |   |   |   | 54166.3 |   | 1023 | 54166.3 | 0.045 | DRAFT |
| 10 | 2026 | BSS | 1026 |   |   |   | 14584.1 |   | 1026 | 14584.1 | 0.02 | DRAFT |
| 11 | 2026 | BSS | 1027 |   |   |   | 39923.6 |   | 1027 | 39923.6 | 0.045 | DRAFT |
| 12 | 2026 | BSS | 1030 |   |   |   | 20418.5 |   | 1030 | 20418.5 | 0.02 | DRAFT |
| 13 | 2026 | BSS | 1033 |   |   |   | 14315.3 |   | 1033 | 14315.3 | 0.02 | DRAFT |
| 14 | 2026 | BSS | 1034 |   |   |   | 37954.9 |   | 1034 | 37954.9 | 0.045 | DRAFT |
| 15 | 2026 | BSS | 1038 |   |   |   | 9920.65 |   | 1038 | 9920.65 | 0.02 | DRAFT |

… (228 more rows in the original file)

**Table: fact\_settlement\_line** (6,971 rows)

| program\_year | purchase\_id | supplier\_id | member\_id | store\_no | counted\_date | amount | status |
|---|---|---|---|---|---|---|---|
| 2026 | 308725 | BSS | 1003 | 103 | 2025-06-20 | 224.75 | DRAFT |
| 2026 | 308726 | BSS | 1003 | 103 | 2025-06-20 | 136.4 | DRAFT |
| 2026 | 308737 | BSS | 1003 | 102 | 2025-06-24 | 189.9 | DRAFT |
| 2026 | 308738 | BSS | 1003 | 102 | 2025-06-24 | 58.6 | DRAFT |
| 2026 | 308739 | BSS | 1003 | 102 | 2025-06-24 | 162.4 | DRAFT |
| 2026 | 309669 | BSS | 1003 | 102 | 2025-06-24 | -81.2 | DRAFT |
| 2026 | 309822 | BSS | 1003 | 102 | 2025-08-08 | 993.6 | DRAFT |
| 2026 | 309823 | BSS | 1003 | 102 | 2025-08-08 | 818.4 | DRAFT |
| 2026 | 309841 | BSS | 1003 | 103 | 2025-08-13 | 954.8 | DRAFT |
| 2026 | 309842 | BSS | 1003 | 103 | 2025-08-13 | 1461.6 | DRAFT |
| 2026 | 310146 | BSS | 1003 | 101 | 2025-08-22 | 3353.4 | DRAFT |
| 2026 | 310147 | BSS | 1003 | 101 | 2025-08-22 | 3141 | DRAFT |
| 2026 | 310698 | BSS | 1003 | 103 | 2025-09-12 | 349 | DRAFT |
| 2026 | 310699 | BSS | 1003 | 103 | 2025-09-12 | 974.4 | DRAFT |
| 2026 | 310700 | BSS | 1003 | 103 | 2025-09-12 | 761.8 | DRAFT |

… (6,956 more rows in the original file)

## Settlement\_2025-26.xlsx

[Open the file](output/Settlement_2025-26.xlsx) · Excel workbook, 70 KB

**Sheet: Settlement 7-10-2026**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Year-end rebate settlement, program year 2026 (June 1, 2025 to May 31, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DRAFT until signed off and posted. Tallgrass has not paid and is not in this settlement. Amounts in parentheses reduce the payment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member no. | Member | HFM rebate after retention | KWG rebate after retention | BSS rebate after retention | MHW rebate after retention | OCA growth fund share (no retention) | Total after retention | Top-up to 1.50% minimum | 2024-25 credits since last settlement | Past-due account held back by Marlow | Less advances paid | Net | Carried to next payment | Paid 7/10/2026 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 3168.58 | 1916.85 | 2943.23 | 1638.45 | 2628.17 | 12295.3 | 0 | -51.66 | 0 | -3829.57 | 8414.05 | 0 | 8414.05 |
| 1006 | Rose Farm &amp; Home LLC | 2485.84 | 1233.13 | 1327.2 | 1159.96 | 4320 | 10526.1 | 0 | -490.96 | 0 | -2635.4 | 7399.77 | 0 | 7399.77 |
| 1009 | Pomme de Terre Farm Supply, Inc. | 5139.08 | 1810.41 | 1604.05 | 1654.54 | 2298.76 | 12506.8 | 0 | -58.65 | 0 | -4238.8 | 8209.39 | 0 | 8209.39 |
| 1012 | Finley Valley Feed LLC | 13243.2 | 4540.37 | 2919.14 | 3824.05 | 3539.62 | 28066.4 | 0 | -43.7 | 0 | -6606.54 | 21416.1 | 0 | 21416.1 |
| 1014 | Buffalo Ranch Store LLC | 725.02 | 586.42 | 370.66 | 482.4 | 1605.38 | 3769.88 | 0 | -2.45 | 0 | -1513.11 | 2254.32 | 0 | 2254.32 |
| 1017 | Niangua Valley Ag Supply | 2697.67 | 1284.9 | 1240.44 | 1293.99 | 0 | 6517 | 0 | 0 | 0 | -2682.03 | 3834.97 | 0 | 3834.97 |
| 1018 | Porter Mercantile Co. | 742.13 | 529.93 | 358.69 | 333.91 | 0 | 1964.66 | 636.25 | 0 | 0 | -1343.75 | 1257.16 | 0 | 1257.16 |
| 1021 | Wright County Feed &amp; Seed | 1678.19 | 772.46 | 306.21 | 511.55 | 1889.25 | 5157.66 | 0 | 0 | 0 | -1788.11 | 3369.55 | 0 | 3369.55 |
| 1023 | Howell Valley Farm Center, Inc. | 3838.81 | 3688.26 | 2193.73 | 2098.57 | 804.18 | 12623.5 | 0 | -1230 | 0 | -4571.43 | 6822.12 | 0 | 6822.12 |
| 1026 | Aurora Feed &amp; Hardware | 544.09 | 424.22 | 262.51 | 334.35 | 1098.28 | 2663.45 | 0 | -1.12 | 0 | -1103.75 | 1558.58 | 0 | 1558.58 |
| 1027 | Monett Stockman's Supply LLC | 2786.23 | 1849.34 | 1616.9 | 1650.56 | 0 | 7903.03 | 0 | -6.84 | 0 | -3330.76 | 4565.43 | 0 | 4565.43 |
| 1030 | Lawrence County Farm Store | 993.37 | 714.35 | 367.53 | 439.58 | 1582.92 | 4097.75 | 0 | 0 | 0 | -1032.61 | 3065.14 | 0 | 3065.14 |
| 1033 | Cedar County Ranch &amp; Home | 613.34 | 435.34 | 257.68 | 334.87 | 201.13 | 1842.36 | 340.41 | 0 | 0 | -1171.48 | 1011.29 | 0 | 1011.29 |
| 1034 | Osage Prairie Supply, Inc. | 5933.47 | 1863.2 | 1537.17 | 1859.31 | 4320 | 15513.1 | 0 | -14.92 | 0 | -3966.41 | 11531.8 | 0 | 11531.8 |
| 1038 | Dade County Feed Company | 501.73 | 403.71 | 178.57 | 257.04 | 0 | 1341.05 | 376.87 | -1.06 | 0 | -981.2 | 735.66 | 0 | 735.66 |
| 1041 | Clear Creek Farm &amp; Garden LLC | 679.32 | 504.87 | 274 | 354.28 | 664.32 | 2476.79 | 0 | -13.67 | 0 | -1301.36 | 1161.76 | 0 | 1161.76 |
| 1042 | Billings Hardware &amp; Feed | 422.05 | 312.42 | 186.17 | 223.35 | 62.11 | 1206.1 | 271.86 | -4.63 | -1184.6 | -815.8 | -527.07 | -527.07 | 0 |
| 1045 | Seymour Farmers Supply | 506.86 | 417.23 | 247.09 | 308.21 | 527.12 | 2006.51 | 0 | 0 | 0 | -1045 | 961.51 | 0 | 961.51 |
| 1047 | Big Piney Farm &amp; Home | 551.38 | 466.96 | 228.15 | 345.41 | 365.14 | 1957.04 | 108.78 | 0 | 0 | -1139.77 | 926.05 | 0 | 926.05 |
| 1050 | Salem Feed &amp; Fence LLC | 616.01 | 495.87 | 265.82 | 363.13 | 910.21 | 2651.04 | 0 | -2.24 | 0 | -1259.04 | 1389.76 | 0 | 1389.76 |
| 1052 | Boone Ridge Farm Supply | 2355.9 | 1116.19 | 1300.73 | 1335.59 | 1298.48 | 7406.89 | 0 | -42.74 | 0 | -2577.64 | 4786.51 | 0 | 4786.51 |
| 1055 | Kings River Feed &amp; Hardware | 571.84 | 546.33 | 234.97 | 357.57 | 500.07 | 2210.78 | 47.45 | -2.45 | 0 | -1176.21 | 1079.57 | 0 | 1079.57 |
| 1058 | Twin Lakes Ranch Supply, Inc. | 830.31 | 632.05 | 333.01 | 479.11 | 549.13 | 2823.61 | 209.07 | 0 | 0 | -1562.43 | 1470.25 | 0 | 1470.25 |
| 1061 | Crawford County Ag LLC | 662.9 | 621.56 | 321.55 | 350.86 | 474.39 | 2431.26 | 79.99 | -14.73 | 0 | -1275.83 | 1220.69 | 0 | 1220.69 |
| 1062 | Marmaton Farm &amp; Home | 758.02 | 532.44 | 264.01 | 341.86 | 0 | 1896.33 | 657.34 | -5.27 | 0 | -1394.19 | 1154.21 | 0 | 1154.21 |
| 1066 | Cabin Creek Stock &amp; Feed | 585.5 | 397.62 | 198.16 | 304.34 | 190.94 | 1676.56 | 279.95 | -4.05 | 0 | -1023.29 | 929.17 | 0 | 929.17 |
| 1069 | Neosho River Supply LLC | 597.94 | 426.14 | 307.47 | 279.22 | 4320 | 5930.77 | 0 | -2.11 | 0 | -1131.82 | 4796.84 | 0 | 4796.84 |
| 1071 | Theodosia Country Store | 325.75 | 219.39 | 135.96 | 176.18 | 640.01 | 1497.29 | 0 | -1.35 | 0 | -616.1 | 879.84 | 0 | 879.84 |
| 1074 | Turnback Creek Feed, Inc. | 690.5 | 310.21 | 143.07 | 277.92 | 0 | 1421.7 | 0 | -2.92 | 0 | -1132.93 | 285.85 | 0 | 285.85 |
| 1077 | Swan Creek Farm Supply | 411.21 | 360.06 | 157.25 | 223.95 | 910.35 | 2062.82 | 0 | -3.42 | 0 | -815.2 | 1244.2 | 0 | 1244.2 |
| 1080 | Crane Feed &amp; Lumber | 341.88 | 291.32 | 137.12 | 239.09 | 0 | 1009.41 | 284.31 | -5.52 | 0 | -694.59 | 593.61 | 0 | 593.61 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 331.6 | 226.3 | 141.99 | 225.59 | 0 | 925.48 | 256.26 | -3.51 | 0 | -651.41 | 526.82 | 0 | 526.82 |
| 1085 | Long Lane Feed &amp; Saddle | 242.33 | 182.47 | 99.49 | 138.15 | 300.04 | 962.48 | 0 | 0 | 0 | -498.69 | 463.79 | 0 | 463.79 |
| 1088 | Strafford Ranch &amp; Garden LLC | 471.16 | 323.74 | 150.12 | 231.88 | 0 | 1176.9 | 378.67 | 0 | 0 | -679.78 | 875.79 | 0 | 875.79 |
|   | Total | 57043.2 | 30436.1 | 22609.8 | 24428.8 | 36000 | 170518 | 3927.21 | -2009.97 | -1184.6 | -61586 | 109665 | -527.07 | 110192 |
| 1042 Billings: Marlow kept \$1,184.60 of our rebate for its past-due account. Policy F-7 charges that to Billings in full. It gets no check, and the balance is taken from its next payment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1074 Turnback Creek withdrew February 28. It is settled on purchases through that day. It has no growth fund share and no top-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1023 Howell Valley and 1006 Rose: seed returns credited after June 20, 2025 dropped them one Bluestem level for 2024-25. See 2024-25 changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OCA: no member may have more than 12% of the \$36,000.00 fund (\$4,320.00). 1006, 1034 and 1069 are at that limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MHW: every member's Marlow rebate is cut to 93.47% of what it earned, because Marlow held money back from the group without naming a member. The cuts come to \$1,896.66. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Member by supplier**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Program year 2026, each member and supplier |   |   |   |   |   |   |   |   |   |   |   |
| Same figures as fact\_settlement in the warehouse. "Rebate" is what the retention is taken on. |   |   |   |   |   |   |   |   |   |   |   |
| Member no. | Member | Supplier | Qualifying purchases | Rate and how it was reached | Rebate earned | Cut, supplier paid short | Rebate | Retention | Rebate after retention | Less advances paid | Net for this supplier |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | HFM | 201179 | 1.75% | 3520.64 | 0 | 3520.64 | 352.06 | 3168.58 | 1640.97 | 1527.61 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | KWG | 77995.2 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 2129.83 | 0 | 2129.83 | 212.98 | 1916.85 | 739.09 | 1177.76 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | 72672.6 | 4.50% | 3270.26 | 0 | 3270.26 | 327.03 | 2943.23 | 711.72 | 2231.51 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | MHW | 77908.5 | 2.50% | 1947.71 | -127.21 | 1820.5 | 182.05 | 1638.45 | 737.79 | 900.66 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | OCA | 64183.1 | Growth 4,133.47 | 2628.17 | 0 | 2628.17 | 0 | 2628.17 | 0 | 2628.17 |
| 1006 | Rose Farm &amp; Home LLC | HFM | 157831 | 1.75% | 2762.04 | 0 | 2762.04 | 276.2 | 2485.84 | 1270.88 | 1214.96 |
| 1006 | Rose Farm &amp; Home LLC | KWG | 56290.1 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 1370.15 | 0 | 1370.15 | 137.02 | 1233.13 | 538.94 | 694.19 |
| 1006 | Rose Farm &amp; Home LLC | BSS | 32770.4 | 4.50% | 1474.67 | 0 | 1474.67 | 147.47 | 1327.2 | 302.71 | 1024.49 |
| 1006 | Rose Farm &amp; Home LLC | MHW | 55155.9 | 2.50% | 1378.9 | -90.06 | 1288.84 | 128.88 | 1159.96 | 522.87 | 637.09 |
| 1006 | Rose Farm &amp; Home LLC | OCA | 50988.7 | Growth 10,265.75, at 12% limit | 4320 | 0 | 4320 | 0 | 4320 | 0 | 4320 |
| 1009 | Pomme de Terre Farm Supply, Inc. | HFM | 261418 | 1.75%; Urbana 3.25% | 5710.09 | 0 | 5710.09 | 571.01 | 5139.08 | 2127.41 | 3011.67 |
| 1009 | Pomme de Terre Farm Supply, Inc. | KWG | 75447.1 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 2011.57 | 0 | 2011.57 | 201.16 | 1810.41 | 858.99 | 951.42 |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | 39606.2 | 4.50% | 1782.28 | 0 | 1782.28 | 178.23 | 1604.05 | 491.48 | 1112.57 |
| 1009 | Pomme de Terre Farm Supply, Inc. | MHW | 78673.4 | 2.50% | 1966.83 | -128.45 | 1838.38 | 183.84 | 1654.54 | 760.92 | 893.62 |
| 1009 | Pomme de Terre Farm Supply, Inc. | OCA | 60461.9 | Growth 3,615.38 | 2298.76 | 0 | 2298.76 | 0 | 2298.76 | 0 | 2298.76 |
| 1012 | Finley Valley Feed LLC | HFM | 452759 | 3.25% | 14714.7 | 0 | 14714.7 | 1471.47 | 13243.2 | 3489.05 | 9754.15 |
| 1012 | Finley Valley Feed LLC | KWG | 145122 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 5044.86 | 0 | 5044.86 | 504.49 | 4540.37 | 1285.73 | 3254.64 |
| 1012 | Finley Valley Feed LLC | BSS | 72077.6 | 4.50% | 3243.49 | 0 | 3243.49 | 324.35 | 2919.14 | 708.8 | 2210.34 |
| 1012 | Finley Valley Feed LLC | MHW | 129881 | 3.50% | 4545.85 | -296.9 | 4248.95 | 424.9 | 3824.05 | 1122.96 | 2701.09 |
| 1012 | Finley Valley Feed LLC | OCA | 101229 | Growth 5,566.95 | 3539.62 | 0 | 3539.62 | 0 | 3539.62 | 0 | 3539.62 |
| 1014 | Buffalo Ranch Store LLC | HFM | 80558.1 | 1.00% | 805.58 | 0 | 805.58 | 80.56 | 725.02 | 639.67 | 85.35 |
| 1014 | Buffalo Ranch Store LLC | KWG | 32579.2 | 2.00%, first step only | 651.58 | 0 | 651.58 | 65.16 | 586.42 | 325.04 | 261.38 |
| 1014 | Buffalo Ranch Store LLC | BSS | 20592 | 2.00% | 411.84 | 0 | 411.84 | 41.18 | 370.66 | 205.23 | 165.43 |
| 1014 | Buffalo Ranch Store LLC | MHW | 38230.2 | 1.50% | 573.45 | -37.45 | 536 | 53.6 | 482.4 | 343.17 | 139.23 |
| 1014 | Buffalo Ranch Store LLC | OCA | 27254.1 | Growth 2,524.86 | 1605.38 | 0 | 1605.38 | 0 | 1605.38 | 0 | 1605.38 |
| 1017 | Niangua Valley Ag Supply | HFM | 171280 | 1.75% | 2997.41 | 0 | 2997.41 | 299.74 | 2697.67 | 1301.66 | 1396.01 |
| 1017 | Niangua Valley Ag Supply | KWG | 57933.5 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 1427.67 | 0 | 1427.67 | 142.77 | 1284.9 | 564.35 | 720.55 |
| 1017 | Niangua Valley Ag Supply | BSS | 30628.3 | 4.50% | 1378.27 | 0 | 1378.27 | 137.83 | 1240.44 | 296.31 | 944.13 |
| 1017 | Niangua Valley Ag Supply | MHW | 61529.2 | 2.50% | 1538.23 | -100.46 | 1437.77 | 143.78 | 1293.99 | 519.71 | 774.28 |
| 1017 | Niangua Valley Ag Supply | OCA | 43417.2 | No growth (3,011.96) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1018 | Porter Mercantile Co. | HFM | 82459.2 | 1.00% | 824.59 | 0 | 824.59 | 82.46 | 742.13 | 651.09 | 91.04 |
| 1018 | Porter Mercantile Co. | KWG | 29440.4 | 2.00%, first step only | 588.81 | 0 | 588.81 | 58.88 | 529.93 | 268.04 | 261.89 |
| 1018 | Porter Mercantile Co. | BSS | 19927 | 2.00% | 398.54 | 0 | 398.54 | 39.85 | 358.69 | 168.72 | 189.97 |
| 1018 | Porter Mercantile Co. | MHW | 26462.1 | 1.50% | 396.93 | -25.92 | 371.01 | 37.1 | 333.91 | 255.9 | 78.01 |
| 1018 | Porter Mercantile Co. | OCA | 23575.6 | No growth (207.44) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1021 | Wright County Feed &amp; Seed | HFM | 106552 | 1.75% | 1864.66 | 0 | 1864.66 | 186.47 | 1678.19 | 799.94 | 878.25 |
| 1021 | Wright County Feed &amp; Seed | KWG | 41665.3 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 858.29 | 0 | 858.29 | 85.83 | 772.46 | 424.95 | 347.51 |
| 1021 | Wright County Feed &amp; Seed | BSS | 17011.6 | 2.00% | 340.23 | 0 | 340.23 | 34.02 | 306.21 | 161.86 | 144.35 |
| 1021 | Wright County Feed &amp; Seed | MHW | 40540.7 | 1.50% | 608.11 | -39.72 | 568.39 | 56.84 | 511.55 | 401.36 | 110.19 |
| 1021 | Wright County Feed &amp; Seed | OCA | 29656.5 | Growth 2,971.33 | 1889.25 | 0 | 1889.25 | 0 | 1889.25 | 0 | 1889.25 |
| 1023 | Howell Valley Farm Center, Inc. | HFM | 243735 | 1.75% | 4265.35 | 0 | 4265.35 | 426.54 | 3838.81 | 1807.23 | 2031.58 |
| 1023 | Howell Valley Farm Center, Inc. | KWG | 126167 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 4098.07 | 0 | 4098.07 | 409.81 | 3688.26 | 1261.2 | 2427.06 |
| 1023 | Howell Valley Farm Center, Inc. | BSS | 54166.3 | 4.50% | 2437.48 | 0 | 2437.48 | 243.75 | 2193.73 | 524.44 | 1669.29 |
| 1023 | Howell Valley Farm Center, Inc. | MHW | 99786.9 | 2.50% | 2494.67 | -162.93 | 2331.74 | 233.17 | 2098.57 | 978.56 | 1120.01 |
| 1023 | Howell Valley Farm Center, Inc. | OCA | 71590.8 | Growth 1,264.78 | 804.18 | 0 | 804.18 | 0 | 804.18 | 0 | 804.18 |
| 1026 | Aurora Feed &amp; Hardware | HFM | 60453.9 | 1.00% | 604.54 | 0 | 604.54 | 60.45 | 544.09 | 456.22 | 87.87 |
| 1026 | Aurora Feed &amp; Hardware | KWG | 23568 | 2.00%, first step only | 471.36 | 0 | 471.36 | 47.14 | 424.22 | 241.68 | 182.54 |
| 1026 | Aurora Feed &amp; Hardware | BSS | 14584.1 | 2.00% | 291.68 | 0 | 291.68 | 29.17 | 262.51 | 147.97 | 114.54 |
| 1026 | Aurora Feed &amp; Hardware | MHW | 26497.1 | 1.50% | 397.46 | -25.96 | 371.5 | 37.15 | 334.35 | 257.88 | 76.47 |
| 1026 | Aurora Feed &amp; Hardware | OCA | 19056.2 | Growth 1,727.32 | 1098.28 | 0 | 1098.28 | 0 | 1098.28 | 0 | 1098.28 |
| 1027 | Monett Stockman's Supply LLC | HFM | 176903 | 1.75% | 3095.81 | 0 | 3095.81 | 309.58 | 2786.23 | 1420.35 | 1365.88 |
| 1027 | Monett Stockman's Supply LLC | KWG | 75852.1 | Steps: 2% / 3-3.5% / 4-5%, see KWG steps | 2054.82 | 0 | 2054.82 | 205.48 | 1849.34 | 732.64 | 1116.7 |
| 1027 | Monett Stockman's Supply LLC | BSS | 39923.6 | 4.50% | 1796.56 | 0 | 1796.56 | 179.66 | 1616.9 | 392.78 | 1224.12 |
| 1027 | Monett Stockman's Supply LLC | MHW | 78484.5 | 2.50% | 1962.11 | -128.15 | 1833.96 | 183.4 | 1650.56 | 784.99 | 865.57 |
| 1027 | Monett Stockman's Supply LLC | OCA | 50173.1 | No growth (2,765.16) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1030 | Lawrence County Farm Store | HFM | 63070.7 | 1.75% | 1103.74 | 0 | 1103.74 | 110.37 | 993.37 | 362.6 | 630.77 |

… (115 more rows in the original file)

**Sheet: Minimum test**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Member minimum, 1.50% of qualifying purchases from all six suppliers (Board Motion 26-03) |   |   |   |   |   |   |   |   |   |   |   |
| Rate | 0.015 | Tallgrass is counted at 3.00% of purchases to date. It is tested again when Tallgrass pays. |   |   |   |   |   |   |   |   |   |
| Member no. | Member | Purchases, five settled suppliers | Purchases, Tallgrass | Purchases, all six | Minimum at 1.50% | Rebates after retention, five suppliers | Tallgrass expected, after retention | Rebates after retention, all six | Good standing May 31 | Rebate rate before top-up | Top-up |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 493939 | 27940.9 | 521880 | 7828.19 | 12295.3 | 754.41 | 13049.7 | Yes | 0.025 | 0 |
| 1006 | Rose Farm &amp; Home LLC | 353036 | 17686.7 | 370722 | 5560.83 | 10526.1 | 477.54 | 11003.7 | Yes | 0.0297 | 0 |
| 1009 | Pomme de Terre Farm Supply, Inc. | 515606 | 31727.9 | 547334 | 8210.01 | 12506.8 | 856.66 | 13363.5 | Yes | 0.0244 | 0 |
| 1012 | Finley Valley Feed LLC | 901069 | 46252.7 | 947322 | 14209.8 | 28066.4 | 1248.82 | 29315.2 | Yes | 0.0309 | 0 |
| 1014 | Buffalo Ranch Store LLC | 199214 | 5520.97 | 204734 | 3071.02 | 3769.88 | 149.07 | 3918.95 | Yes | 0.0191 | 0 |
| 1017 | Niangua Valley Ag Supply | 364789 | 17918.9 | 382707 | 5740.61 | 6517 | 483.81 | 7000.81 | Yes | 0.0183 | 0 |
| 1018 | Porter Mercantile Co. | 181864 | 10588.5 | 192453 | 2886.79 | 1964.66 | 285.88 | 2250.54 | Yes | 0.0117 | 636.25 |
| 1021 | Wright County Feed &amp; Seed | 235426 | 17228.9 | 252655 | 3789.82 | 5157.66 | 465.18 | 5622.84 | Yes | 0.0223 | 0 |
| 1023 | Howell Valley Farm Center, Inc. | 595445 | 34617 | 630062 | 9450.94 | 12623.5 | 934.66 | 13558.2 | Yes | 0.0215 | 0 |
| 1026 | Aurora Feed &amp; Hardware | 144159 | 7509.53 | 151669 | 2275.03 | 2663.45 | 202.76 | 2866.21 | Yes | 0.0189 | 0 |
| 1027 | Monett Stockman's Supply LLC | 421337 | 28874.4 | 450211 | 6753.16 | 7903.03 | 779.61 | 8682.64 | Yes | 0.0193 | 0 |
| 1030 | Lawrence County Farm Store | 188611 | 22540 | 211151 | 3167.26 | 4097.75 | 608.58 | 4706.33 | Yes | 0.0223 | 0 |
| 1033 | Cedar County Ranch &amp; Home | 152875 | 9196.74 | 162072 | 2431.08 | 1842.36 | 248.31 | 2090.67 | Yes | 0.0129 | 340.41 |
| 1034 | Osage Prairie Supply, Inc. | 528546 | 27787.4 | 556334 | 8345.01 | 15513.1 | 750.26 | 16263.4 | Yes | 0.0292 | 0 |
| 1038 | Dade County Feed Company | 123382 | 11068.7 | 134451 | 2016.77 | 1341.05 | 298.85 | 1639.9 | Yes | 0.0122 | 376.87 |
| 1041 | Clear Creek Farm &amp; Garden LLC | 167533 | 9002.09 | 176535 | 2648.02 | 2476.79 | 243.05 | 2719.84 | Yes | 0.0154 | 0 |
| 1042 | Billings Hardware &amp; Feed | 104175 | 7055.79 | 111231 | 1668.46 | 1206.1 | 190.5 | 1396.6 | Yes | 0.0126 | 271.86 |
| 1045 | Seymour Farmers Supply | 135221 | 4988.56 | 140209 | 2103.14 | 2006.51 | 134.69 | 2141.2 | Yes | 0.0153 | 0 |
| 1047 | Big Piney Farm &amp; Home | 146282 | 10701.1 | 156984 | 2354.75 | 1957.04 | 288.93 | 2245.97 | Yes | 0.0143 | 108.78 |
| 1050 | Salem Feed &amp; Fence LLC | 159218 | 6711.21 | 165929 | 2488.93 | 2651.04 | 181.21 | 2832.25 | Yes | 0.0171 | 0 |
| 1052 | Boone Ridge Farm Supply | 339664 | 23154.8 | 362818 | 5442.28 | 7406.89 | 625.18 | 8032.07 | Yes | 0.0221 | 0 |
| 1055 | Kings River Feed &amp; Hardware | 157679 | 8912.67 | 166592 | 2498.87 | 2210.78 | 240.64 | 2451.42 | Yes | 0.0147 | 47.45 |
| 1058 | Twin Lakes Ranch Supply, Inc. | 209767 | 9486.13 | 219253 | 3288.8 | 2823.61 | 256.12 | 3079.73 | Yes | 0.014 | 209.07 |
| 1061 | Crawford County Ag LLC | 177224 | 12258.9 | 189482 | 2842.24 | 2431.26 | 330.99 | 2762.25 | Yes | 0.0146 | 79.99 |
| 1062 | Marmaton Farm &amp; Home | 175977 | 7164.62 | 183141 | 2747.12 | 1896.33 | 193.45 | 2089.78 | Yes | 0.0114 | 657.34 |
| 1066 | Cabin Creek Stock &amp; Feed | 139439 | 11256.2 | 150695 | 2260.43 | 1676.56 | 303.92 | 1980.48 | Yes | 0.0131 | 279.95 |
| 1069 | Neosho River Supply LLC | 155954 | 11560.4 | 167514 | 2512.71 | 5930.77 | 312.13 | 6242.9 | Yes | 0.0373 | 0 |
| 1071 | Theodosia Country Store | 79535.3 | 6692.53 | 86227.9 | 1293.42 | 1497.29 | 180.7 | 1677.99 | Yes | 0.0195 | 0 |
| 1074 | Turnback Creek Feed, Inc. | 106731 | 4623.32 | 111354 | 1670.31 | 1421.7 | 124.83 | 1546.53 | No | 0.0139 | 0 |
| 1077 | Swan Creek Farm Supply | 106352 | 5932.4 | 112285 | 1684.27 | 2062.82 | 160.17 | 2222.99 | Yes | 0.0198 | 0 |
| 1080 | Crane Feed &amp; Lumber | 91577 | 6660.92 | 98237.9 | 1473.57 | 1009.41 | 179.85 | 1189.26 | Yes | 0.0121 | 284.31 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 85251.1 | 8084.58 | 93335.6 | 1400.03 | 925.48 | 218.29 | 1143.77 | Yes | 0.0123 | 256.26 |
| 1085 | Long Lane Feed &amp; Saddle | 61614.6 | 8926.81 | 70541.4 | 1058.12 | 962.48 | 241.02 | 1203.5 | Yes | 0.0171 | 0 |
| 1088 | Strafford Ranch &amp; Garden LLC | 111964 | 10325 | 122289 | 1834.34 | 1176.9 | 278.77 | 1455.67 | Yes | 0.0119 | 378.67 |
|   | Total | 8,110,454.80 | 489957 | 8,600,411.87 | 129006 | 170518 | 13228.8 | 183747 |   |   | 3927.21 |

**Sheet: HFM by location**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hartsell, rate by location (terms p. 2) |   |   |   |   |   |   |   |   |   |
| The owner on May 31 sets the rate, from the whole year of every location it owns that day. The member billed is paid the rebate. |   |   |   |   |   |   |   |   |   |
| Location | Name | Paid to | Member billed | Qualifying purchases | Owner May 31 | Owner | Owner's locations, whole year | Rate | Rebate before rounding |
| 101 | Bolivar | 1003 | Wheeler's Feed &amp; Supply, Inc. | 114210 | 1003 | Wheeler's Feed &amp; Supply, Inc. | 201179 | 0.0175 | 1998.68 |
| 102 | Humansville | 1003 | Wheeler's Feed &amp; Supply, Inc. | 46246.5 | 1003 | Wheeler's Feed &amp; Supply, Inc. | 201179 | 0.0175 | 809.314 |
| 103 | Fair Play | 1003 | Wheeler's Feed &amp; Supply, Inc. | 40722.7 | 1003 | Wheeler's Feed &amp; Supply, Inc. | 201179 | 0.0175 | 712.647 |
| 106 | Marshfield | 1006 | Rose Farm &amp; Home LLC | 116091 | 1006 | Rose Farm &amp; Home LLC | 157831 | 0.0175 | 2031.59 |
| 107 | Conway | 1006 | Rose Farm &amp; Home LLC | 41739.8 | 1006 | Rose Farm &amp; Home LLC | 157831 | 0.0175 | 730.447 |
| 110 | Hermitage | 1009 | Pomme de Terre Farm Supply, Inc. | 104205 | 1009 | Pomme de Terre Farm Supply, Inc. | 185733 | 0.0175 | 1823.59 |
| 111 | Wheatland | 1009 | Pomme de Terre Farm Supply, Inc. | 81527.4 | 1009 | Pomme de Terre Farm Supply, Inc. | 185733 | 0.0175 | 1426.73 |
| 117 | Urbana | 1009 | Pomme de Terre Farm Supply, Inc. | 75685.2 | 1012 | Finley Valley Feed LLC | 528444 | 0.0325 | 2459.77 |
| 117 | Urbana | 1012 | Finley Valley Feed LLC | 56047.9 | 1012 | Finley Valley Feed LLC | 528444 | 0.0325 | 1821.56 |
| 120 | Ozark | 1012 | Finley Valley Feed LLC | 206328 | 1012 | Finley Valley Feed LLC | 528444 | 0.0325 | 6705.67 |
| 121 | Nixa | 1012 | Finley Valley Feed LLC | 190383 | 1012 | Finley Valley Feed LLC | 528444 | 0.0325 | 6187.44 |
| 124 | Buffalo | 1014 | Buffalo Ranch Store LLC | 80558.1 | 1014 | Buffalo Ranch Store LLC | 80558.1 | 0.01 | 805.581 |
| 128 | Lebanon | 1017 | Niangua Valley Ag Supply | 139028 | 1017 | Niangua Valley Ag Supply | 171280 | 0.0175 | 2432.99 |
| 129 | Phillipsburg | 1017 | Niangua Valley Ag Supply | 32252.2 | 1017 | Niangua Valley Ag Supply | 171280 | 0.0175 | 564.413 |
| 131 | Ava | 1018 | Porter Mercantile Co. | 82459.2 | 1018 | Porter Mercantile Co. | 82459.2 | 0.01 | 824.592 |
| 133 | Mountain Grove | 1021 | Wright County Feed &amp; Seed | 106552 | 1021 | Wright County Feed &amp; Seed | 106552 | 0.0175 | 1864.66 |
| 135 | West Plains | 1023 | Howell Valley Farm Center, Inc. | 133444 | 1023 | Howell Valley Farm Center, Inc. | 243735 | 0.0175 | 2335.26 |
| 136 | Willow Springs | 1023 | Howell Valley Farm Center, Inc. | 66876.4 | 1023 | Howell Valley Farm Center, Inc. | 243735 | 0.0175 | 1170.34 |
| 137 | Alton | 1023 | Howell Valley Farm Center, Inc. | 43414.5 | 1023 | Howell Valley Farm Center, Inc. | 243735 | 0.0175 | 759.755 |
| 140 | Aurora | 1026 | Aurora Feed &amp; Hardware | 60453.9 | 1026 | Aurora Feed &amp; Hardware | 60453.9 | 0.01 | 604.539 |
| 142 | Monett | 1027 | Monett Stockman's Supply LLC | 105773 | 1027 | Monett Stockman's Supply LLC | 176903 | 0.0175 | 1851.03 |
| 143 | Cassville | 1027 | Monett Stockman's Supply LLC | 71129.9 | 1027 | Monett Stockman's Supply LLC | 176903 | 0.0175 | 1244.77 |
| 145 | Mount Vernon | 1030 | Lawrence County Farm Store | 46387.2 | 1030 | Lawrence County Farm Store | 106912 | 0.0175 | 811.775 |
| 147 | Stockton | 1033 | Cedar County Ranch &amp; Home | 68148.8 | 1033 | Cedar County Ranch &amp; Home | 68148.8 | 0.01 | 681.487 |
| 149 | Nevada | 1034 | Osage Prairie Supply, Inc. | 127482 | 1034 | Osage Prairie Supply, Inc. | 263710 | 0.025 | 3187.06 |
| 150 | El Dorado Springs | 1034 | Osage Prairie Supply, Inc. | 136227 | 1034 | Osage Prairie Supply, Inc. | 263710 | 0.025 | 3405.68 |
| 152 | Greenfield | 1038 | Dade County Feed Company | 55748.3 | 1038 | Dade County Feed Company | 55748.3 | 0.01 | 557.483 |
| 154 | Willard | 1041 | Clear Creek Farm &amp; Garden LLC | 75479.7 | 1041 | Clear Creek Farm &amp; Garden LLC | 75479.7 | 0.01 | 754.797 |
| 156 | Billings | 1042 | Billings Hardware &amp; Feed | 46893.8 | 1042 | Billings Hardware &amp; Feed | 46893.8 | 0.01 | 468.938 |
| 158 | Seymour | 1045 | Seymour Farmers Supply | 56318.4 | 1045 | Seymour Farmers Supply | 56318.4 | 0.01 | 563.184 |
| 160 | Houston | 1047 | Big Piney Farm &amp; Home | 61264.8 | 1047 | Big Piney Farm &amp; Home | 61264.8 | 0.01 | 612.648 |
| 162 | Salem | 1050 | Salem Feed &amp; Fence LLC | 68446.2 | 1050 | Salem Feed &amp; Fence LLC | 68446.2 | 0.01 | 684.462 |
| 164 | Harrison | 1052 | Boone Ridge Farm Supply | 116519 | 1052 | Boone Ridge Farm Supply | 149581 | 0.0175 | 2039.09 |
| 165 | Jasper | 1052 | Boone Ridge Farm Supply | 33061.5 | 1052 | Boone Ridge Farm Supply | 149581 | 0.0175 | 578.576 |
| 167 | Berryville | 1055 | Kings River Feed &amp; Hardware | 63537.6 | 1055 | Kings River Feed &amp; Hardware | 63537.6 | 0.01 | 635.376 |
| 169 | Mountain Home | 1058 | Twin Lakes Ranch Supply, Inc. | 92257 | 1058 | Twin Lakes Ranch Supply, Inc. | 92257 | 0.01 | 922.57 |
| 171 | Pittsburg | 1061 | Crawford County Ag LLC | 73655.9 | 1061 | Crawford County Ag LLC | 73655.9 | 0.01 | 736.559 |
| 173 | Fort Scott | 1062 | Marmaton Farm &amp; Home | 84223.8 | 1062 | Marmaton Farm &amp; Home | 84223.8 | 0.01 | 842.238 |
| 175 | Vinita | 1066 | Cabin Creek Stock &amp; Feed | 65055.6 | 1066 | Cabin Creek Stock &amp; Feed | 65055.6 | 0.01 | 650.556 |
| 177 | Miami | 1069 | Neosho River Supply LLC | 66438.4 | 1069 | Neosho River Supply LLC | 66438.4 | 0.01 | 664.384 |
| 179 | Theodosia | 1071 | Theodosia Country Store | 36194.4 | 1071 | Theodosia Country Store | 36194.4 | 0.01 | 361.945 |
| 181 | Miller | 1030 | Lawrence County Farm Store | 16683.6 | 1030 | Lawrence County Farm Store | 106912 | 0.0175 | 291.962 |
| 181 | Miller | 1074 | Turnback Creek Feed, Inc. | 43841.1 | 1030 | Lawrence County Farm Store | 106912 | 0.0175 | 767.219 |
| 183 | Forsyth | 1077 | Swan Creek Farm Supply | 45689.7 | 1077 | Swan Creek Farm Supply | 45689.7 | 0.01 | 456.897 |
| 185 | Crane | 1080 | Crane Feed &amp; Lumber | 37987 | 1080 | Crane Feed &amp; Lumber | 37987 | 0.01 | 379.87 |
| 187 | Bennett Spring | 1083 | Bennett Spring Farm &amp; Ranch LLC | 36844.1 | 1083 | Bennett Spring Farm &amp; Ranch LLC | 36844.1 | 0.01 | 368.441 |
| 189 | Long Lane | 1085 | Long Lane Feed &amp; Saddle | 26926.2 | 1085 | Long Lane Feed &amp; Saddle | 26926.2 | 0.01 | 269.262 |
| 191 | Strafford | 1088 | Strafford Ranch &amp; Garden LLC | 52350.7 | 1088 | Strafford Ranch &amp; Garden LLC | 52350.7 | 0.01 | 523.507 |
|   | Total |   |   | 3,628,791.08 |   |   |   |   | 63381.3 |
| Shaded: the member billed is not the May 31 owner (Urbana before December 1, Miller before March 1). El Dorado Springs changed hands June 8, after year-end, so Osage Prairie is still the May 31 owner. |   |   |   |   |   |   |   |   |   |

**Sheet: KWG steps**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kinzer, purchases in each step (terms p. 3 and Amendment 1) |   |   |   |   |   |   |   |   |
| Purchases fill the steps in invoice-date order. The steps do not start over on January 1. |   |   |   |   |   |   |   |   |
| Member no. | Member | First \$40,000, all year | Next \$60,000, invoices thru 12/31 | Next \$60,000, invoices from 1/1 | Over \$100,000, invoices thru 12/31 | Over \$100,000, invoices from 1/1 | Total | Rebate |
|   | Rate | 0.02 | 0.03 | 0.035 | 0.04 | 0.05 |   |   |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 40000 | 0 | 37995.2 | 0 | 0 | 77995.2 | 2129.83 |
| 1006 | Rose Farm &amp; Home LLC | 40000 | 0 | 16290 | 0 | 0 | 56290.1 | 1370.15 |
| 1009 | Pomme de Terre Farm Supply, Inc. | 40000 | 5815.97 | 29631.2 | 0 | 0 | 75447.1 | 2011.57 |
| 1012 | Finley Valley Feed LLC | 40000 | 22249 | 37751.1 | 0 | 45122.2 | 145122 | 5044.86 |
| 1014 | Buffalo Ranch Store LLC | 32579.2 | 0 | 0 | 0 | 0 | 32579.2 | 651.58 |
| 1017 | Niangua Valley Ag Supply | 40000 | 0 | 17933.5 | 0 | 0 | 57933.5 | 1427.67 |
| 1018 | Porter Mercantile Co. | 29440.4 | 0 | 0 | 0 | 0 | 29440.4 | 588.81 |
| 1021 | Wright County Feed &amp; Seed | 40000 | 0 | 1665.3 | 0 | 0 | 41665.3 | 858.29 |
| 1023 | Howell Valley Farm Center, Inc. | 40000 | 22055.1 | 37944.9 | 0 | 26167 | 126167 | 4098.07 |
| 1026 | Aurora Feed &amp; Hardware | 23568 | 0 | 0 | 0 | 0 | 23568 | 471.36 |
| 1027 | Monett Stockman's Supply LLC | 40000 | 0 | 35852.1 | 0 | 0 | 75852.1 | 2054.82 |
| 1030 | Lawrence County Farm Store | 39686.2 | 0 | 0 | 0 | 0 | 39686.2 | 793.72 |
| 1033 | Cedar County Ranch &amp; Home | 24185.7 | 0 | 0 | 0 | 0 | 24185.7 | 483.71 |
| 1034 | Osage Prairie Supply, Inc. | 40000 | 0 | 36292 | 0 | 0 | 76292 | 2070.22 |
| 1038 | Dade County Feed Company | 22428.6 | 0 | 0 | 0 | 0 | 22428.6 | 448.57 |
| 1041 | Clear Creek Farm &amp; Garden LLC | 28048.6 | 0 | 0 | 0 | 0 | 28048.6 | 560.97 |
| 1042 | Billings Hardware &amp; Feed | 17356.6 | 0 | 0 | 0 | 0 | 17356.6 | 347.13 |
| 1045 | Seymour Farmers Supply | 23179.5 | 0 | 0 | 0 | 0 | 23179.5 | 463.59 |
| 1047 | Big Piney Farm &amp; Home | 25942.2 | 0 | 0 | 0 | 0 | 25942.2 | 518.84 |
| 1050 | Salem Feed &amp; Fence LLC | 27548.5 | 0 | 0 | 0 | 0 | 27548.5 | 550.97 |
| 1052 | Boone Ridge Farm Supply | 40000 | 0 | 12577.5 | 0 | 0 | 52577.5 | 1240.21 |
| 1055 | Kings River Feed &amp; Hardware | 30351.7 | 0 | 0 | 0 | 0 | 30351.7 | 607.03 |
| 1058 | Twin Lakes Ranch Supply, Inc. | 35113.8 | 0 | 0 | 0 | 0 | 35113.8 | 702.28 |
| 1061 | Crawford County Ag LLC | 34531 | 0 | 0 | 0 | 0 | 34531 | 690.62 |
| 1062 | Marmaton Farm &amp; Home | 29580 | 0 | 0 | 0 | 0 | 29580 | 591.6 |
| 1066 | Cabin Creek Stock &amp; Feed | 22090 | 0 | 0 | 0 | 0 | 22090 | 441.8 |
| 1069 | Neosho River Supply LLC | 23674.3 | 0 | 0 | 0 | 0 | 23674.3 | 473.49 |
| 1071 | Theodosia Country Store | 12188.7 | 0 | 0 | 0 | 0 | 12188.7 | 243.77 |
| 1074 | Turnback Creek Feed, Inc. | 17234.1 | 0 | 0 | 0 | 0 | 17234.1 | 344.68 |
| 1077 | Swan Creek Farm Supply | 20003.6 | 0 | 0 | 0 | 0 | 20003.6 | 400.07 |
| 1080 | Crane Feed &amp; Lumber | 16184.5 | 0 | 0 | 0 | 0 | 16184.5 | 323.69 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 12572 | 0 | 0 | 0 | 0 | 12572 | 251.44 |
| 1085 | Long Lane Feed &amp; Saddle | 10137.5 | 0 | 0 | 0 | 0 | 10137.5 | 202.75 |
| 1088 | Strafford Ranch &amp; Garden LLC | 17985.7 | 0 | 0 | 0 | 0 | 17985.7 | 359.71 |
|   | Total | 975610 | 50120 | 263933 | 0 | 71289.1 | 1,360,952.20 | 33817.9 |

**Sheet: OCA growth fund**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ozark Crest growth fund, \$36,000.00 (terms p. 4) |   |   |   |   |   |   |   |   |
| Share = part of the fund in proportion to growth. A member over 12% is held at \$4,320.00 and the rest is divided again among the others. |   |   |   |   |   |   |   |   |
| Member no. | Member | 2025-26 purchases, locations with a base | 2024-25 base | Growth | Growth that shares | Share of fund | Percent of fund | Note |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 64183.1 | 60049.6 | 4133.47 | 4133.47 | 2628.17 | 0.073 |   |
| 1006 | Rose Farm &amp; Home LLC | 50988.7 | 40722.9 | 10265.8 | 10265.8 | 4320 | 0.12 | At the limit |
| 1009 | Pomme de Terre Farm Supply, Inc. | 60461.9 | 56846.5 | 3615.38 | 3615.38 | 2298.76 | 0.0639 |   |
| 1012 | Finley Valley Feed LLC | 101229 | 95661.9 | 5566.95 | 5566.95 | 3539.62 | 0.0983 |   |
| 1014 | Buffalo Ranch Store LLC | 27254.1 | 24729.2 | 2524.86 | 2524.86 | 1605.38 | 0.0446 |   |
| 1017 | Niangua Valley Ag Supply | 43417.2 | 46429.1 | -3011.96 | 0 | 0 | 0 | No growth |
| 1018 | Porter Mercantile Co. | 23575.6 | 23783.1 | -207.44 | 0 | 0 | 0 | No growth |
| 1021 | Wright County Feed &amp; Seed | 29656.5 | 26685.1 | 2971.33 | 2971.33 | 1889.25 | 0.0525 |   |
| 1023 | Howell Valley Farm Center, Inc. | 71590.8 | 70326 | 1264.78 | 1264.78 | 804.18 | 0.0223 |   |
| 1026 | Aurora Feed &amp; Hardware | 19056.2 | 17328.9 | 1727.32 | 1727.32 | 1098.28 | 0.0305 |   |
| 1027 | Monett Stockman's Supply LLC | 50173.1 | 52938.2 | -2765.16 | 0 | 0 | 0 | No growth |
| 1030 | Lawrence County Farm Store | 30599 | 28109.5 | 2489.55 | 2489.55 | 1582.92 | 0.044 |   |
| 1033 | Cedar County Ranch &amp; Home | 19686.6 | 19370.3 | 316.33 | 316.33 | 201.13 | 0.0056 |   |
| 1034 | Osage Prairie Supply, Inc. | 62179.5 | 54330.2 | 7849.23 | 7849.23 | 4320 | 0.12 | At the limit |
| 1038 | Dade County Feed Company | 14914.2 | 15476.5 | -562.3 | 0 | 0 | 0 | No growth |
| 1041 | Clear Creek Farm &amp; Garden LLC | 20704.8 | 19660 | 1044.81 | 1044.81 | 664.32 | 0.0185 |   |
| 1042 | Billings Hardware &amp; Feed | 11881 | 11783.3 | 97.68 | 97.68 | 62.11 | 0.0017 |   |
| 1045 | Seymour Farmers Supply | 17569.2 | 16740.1 | 829.03 | 829.03 | 527.12 | 0.0146 |   |
| 1047 | Big Piney Farm &amp; Home | 19026.5 | 18452.2 | 574.28 | 574.28 | 365.14 | 0.0101 |   |
| 1050 | Salem Feed &amp; Fence LLC | 19676.2 | 18244.7 | 1431.54 | 1431.54 | 910.21 | 0.0253 |   |
| 1052 | Boone Ridge Farm Supply | 41880.8 | 39838.6 | 2042.19 | 2042.19 | 1298.48 | 0.0361 |   |
| 1055 | Kings River Feed &amp; Hardware | 22397.9 | 21611.4 | 786.48 | 786.48 | 500.07 | 0.0139 |   |
| 1058 | Twin Lakes Ranch Supply, Inc. | 25926.1 | 25062.5 | 863.65 | 863.65 | 549.13 | 0.0153 |   |
| 1061 | Crawford County Ag LLC | 23366.9 | 22620.8 | 746.09 | 746.09 | 474.39 | 0.0132 |   |
| 1062 | Marmaton Farm &amp; Home | 20414.3 | 21313.2 | -898.85 | 0 | 0 | 0 | No growth |
| 1066 | Cabin Creek Stock &amp; Feed | 17165.5 | 16865.2 | 300.3 | 300.3 | 190.94 | 0.0053 |   |
| 1069 | Neosho River Supply LLC | 26631.7 | 19453.6 | 7178.09 | 7178.09 | 4320 | 0.12 | At the limit |
| 1071 | Theodosia Country Store | 9636.15 | 8629.57 | 1006.58 | 1006.58 | 640.01 | 0.0178 |   |
| 1074 | Turnback Creek Feed, Inc. | 15682.3 | 14808.5 | 873.86 | 0 | 0 | 0 | Withdrew February 28 |
| 1077 | Swan Creek Farm Supply | 14174.9 | 12743.1 | 1431.75 | 1431.75 | 910.35 | 0.0253 |   |
| 1080 | Crane Feed &amp; Lumber | 10839.8 | 11526 | -686.2 | 0 | 0 | 0 | No growth |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 10068.4 | 10530.5 | -462.1 | 0 | 0 | 0 | No growth |
| 1085 | Long Lane Feed &amp; Saddle | 8075.44 | 7603.55 | 471.89 | 471.89 | 300.04 | 0.0083 |   |
| 1088 | Strafford Ranch &amp; Garden LLC | 0 | 0 | 0 | 0 | 0 | 0 | Location had no 2024-25 purchases |
|   | Total | 1,004,083.02 | 950274 | 53809.2 | 61529.3 | 36000 |   |   |

**Sheet: OCA by location**

| Sac River Dealers Cooperative |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ozark Crest growth by location (terms p. 4) |   |   |   |   |   |   |
| Where a location changed hands, each owner has the base for its own dates one year earlier: Urbana (December 1) and Miller (March 1). |   |   |   |   |   |   |
| Location | Name | Member no. | Member | 2025-26 purchases | 2024-25 base | Growth |
| 101 | Bolivar | 1003 | Wheeler's Feed &amp; Supply, Inc. | 35579.2 | 32262.3 | 3316.86 |
| 102 | Humansville | 1003 | Wheeler's Feed &amp; Supply, Inc. | 17425.7 | 15777.9 | 1647.82 |
| 103 | Fair Play | 1003 | Wheeler's Feed &amp; Supply, Inc. | 11178.2 | 12009.4 | -831.21 |
| 106 | Marshfield | 1006 | Rose Farm &amp; Home LLC | 36466.2 | 28173.3 | 8292.87 |
| 107 | Conway | 1006 | Rose Farm &amp; Home LLC | 14522.5 | 12549.6 | 1972.88 |
| 110 | Hermitage | 1009 | Pomme de Terre Farm Supply, Inc. | 25036.1 | 23472 | 1564.1 |
| 111 | Wheatland | 1009 | Pomme de Terre Farm Supply, Inc. | 21860.7 | 20734.9 | 1125.73 |
| 117 | Urbana | 1009 | Pomme de Terre Farm Supply, Inc. | 13565.1 | 12639.5 | 925.55 |
| 117 | Urbana | 1012 | Finley Valley Feed LLC | 13342.8 | 13299.1 | 43.74 |
| 120 | Ozark | 1012 | Finley Valley Feed LLC | 47464.7 | 43348.3 | 4116.4 |
| 121 | Nixa | 1012 | Finley Valley Feed LLC | 40421.3 | 39014.5 | 1406.81 |
| 124 | Buffalo | 1014 | Buffalo Ranch Store LLC | 27254.1 | 24729.2 | 2524.86 |
| 128 | Lebanon | 1017 | Niangua Valley Ag Supply | 33790.6 | 35920.4 | -2129.82 |
| 129 | Phillipsburg | 1017 | Niangua Valley Ag Supply | 9626.58 | 10508.7 | -882.14 |
| 131 | Ava | 1018 | Porter Mercantile Co. | 23575.6 | 23783.1 | -207.44 |
| 133 | Mountain Grove | 1021 | Wright County Feed &amp; Seed | 29656.5 | 26685.1 | 2971.33 |
| 135 | West Plains | 1023 | Howell Valley Farm Center, Inc. | 37882 | 36455.4 | 1426.68 |
| 136 | Willow Springs | 1023 | Howell Valley Farm Center, Inc. | 21895.2 | 20505.5 | 1389.66 |
| 137 | Alton | 1023 | Howell Valley Farm Center, Inc. | 11813.6 | 13365.1 | -1551.56 |
| 140 | Aurora | 1026 | Aurora Feed &amp; Hardware | 19056.2 | 17328.9 | 1727.32 |
| 142 | Monett | 1027 | Monett Stockman's Supply LLC | 29448.7 | 30879.8 | -1431.1 |
| 143 | Cassville | 1027 | Monett Stockman's Supply LLC | 20724.4 | 22058.5 | -1334.06 |
| 145 | Mount Vernon | 1030 | Lawrence County Farm Store | 23793.3 | 22075.7 | 1717.57 |
| 147 | Stockton | 1033 | Cedar County Ranch &amp; Home | 19686.6 | 19370.3 | 316.33 |
| 149 | Nevada | 1034 | Osage Prairie Supply, Inc. | 34897.5 | 29918.1 | 4979.44 |
| 150 | El Dorado Springs | 1034 | Osage Prairie Supply, Inc. | 27282 | 24412.2 | 2869.79 |
| 152 | Greenfield | 1038 | Dade County Feed Company | 14914.2 | 15476.5 | -562.3 |
| 154 | Willard | 1041 | Clear Creek Farm &amp; Garden LLC | 20704.8 | 19660 | 1044.81 |
| 156 | Billings | 1042 | Billings Hardware &amp; Feed | 11881 | 11783.3 | 97.68 |
| 158 | Seymour | 1045 | Seymour Farmers Supply | 17569.2 | 16740.1 | 829.03 |
| 160 | Houston | 1047 | Big Piney Farm &amp; Home | 19026.5 | 18452.2 | 574.28 |
| 162 | Salem | 1050 | Salem Feed &amp; Fence LLC | 19676.2 | 18244.7 | 1431.54 |
| 164 | Harrison | 1052 | Boone Ridge Farm Supply | 33414.7 | 30547.5 | 2867.17 |
| 165 | Jasper | 1052 | Boone Ridge Farm Supply | 8466.1 | 9291.08 | -824.98 |
| 167 | Berryville | 1055 | Kings River Feed &amp; Hardware | 22397.9 | 21611.4 | 786.48 |
| 169 | Mountain Home | 1058 | Twin Lakes Ranch Supply, Inc. | 25926.1 | 25062.5 | 863.65 |
| 171 | Pittsburg | 1061 | Crawford County Ag LLC | 23366.9 | 22620.8 | 746.09 |
| 173 | Fort Scott | 1062 | Marmaton Farm &amp; Home | 20414.3 | 21313.2 | -898.85 |
| 175 | Vinita | 1066 | Cabin Creek Stock &amp; Feed | 17165.5 | 16865.2 | 300.3 |
| 177 | Miami | 1069 | Neosho River Supply LLC | 26631.7 | 19453.6 | 7178.09 |
| 179 | Theodosia | 1071 | Theodosia Country Store | 9636.15 | 8629.57 | 1006.58 |
| 181 | Miller | 1030 | Lawrence County Farm Store | 6805.72 | 6033.74 | 771.98 |
| 181 | Miller | 1074 | Turnback Creek Feed, Inc. | 15682.3 | 14808.5 | 873.86 |
| 183 | Forsyth | 1077 | Swan Creek Farm Supply | 14174.9 | 12743.1 | 1431.75 |
| 185 | Crane | 1080 | Crane Feed &amp; Lumber | 10839.8 | 11526 | -686.2 |
| 187 | Bennett Spring | 1083 | Bennett Spring Farm &amp; Ranch LLC | 10068.4 | 10530.5 | -462.1 |
| 189 | Long Lane | 1085 | Long Lane Feed &amp; Saddle | 8075.44 | 7603.55 | 471.89 |
|   | Total |   |   | 1,004,083.02 | 950274 | 53809.2 |
| Strafford, location 191, is left out because it had no purchases in 2024-25. |   |   |   |   |   |   |

**Sheet: 2024-25 changes**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Program year 2025, changed by credits loaded since June 20, 2025 (Policy F-7 s. 8) |   |   |   |   |   |   |   |   |   |   |   |
| Posted figures are not changed. The difference after retention goes into this settlement. |   |   |   |   |   |   |   |   |   |   |   |
| Member no. | Member | Supplier | Purchases as posted | Purchases now | Rebate as posted | Rebate now | Change in rebate | Less 10% retention | Change after retention | Rate then | Rate now |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | 45513.8 | 44078.7 | 1820.55 | 1763.15 | -57.4 | 5.74 | -51.66 | 4.00% | 4.00% |
| 1006 | Rose Farm &amp; Home LLC | BSS | 25887.5 | 24499.6 | 1035.5 | 489.99 | -545.51 | 54.55 | -490.96 | 4.00% | 2.00% |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | 49458.7 | 47829.6 | 1978.35 | 1913.18 | -65.17 | 6.52 | -58.65 | 4.00% | 4.00% |
| 1012 | Finley Valley Feed LLC | BSS | 55231.2 | 54017.2 | 2209.25 | 2160.69 | -48.56 | 4.86 | -43.7 | 4.00% | 4.00% |
| 1014 | Buffalo Ranch Store LLC | BSS | 16576.7 | 16440.3 | 331.53 | 328.81 | -2.72 | 0.27 | -2.45 | 2.00% | 2.00% |
| 1023 | Howell Valley Farm Center, Inc. | BSS | 62017 | 58859 | 3721.02 | 2354.36 | -1366.66 | 136.66 | -1230 | 6.00% | 4.00% |
| 1026 | Aurora Feed &amp; Hardware | BSS | 11861.4 | 11799.2 | 237.23 | 235.99 | -1.24 | 0.12 | -1.12 | 2.00% | 2.00% |
| 1027 | Monett Stockman's Supply LLC | BSS | 35642.7 | 35452.8 | 1425.71 | 1418.11 | -7.6 | 0.76 | -6.84 | 4.00% | 4.00% |
| 1034 | Osage Prairie Supply, Inc. | BSS | 39882.3 | 39467.7 | 1595.29 | 1578.71 | -16.58 | 1.66 | -14.92 | 4.00% | 4.00% |
| 1038 | Dade County Feed Company | BSS | 9921 | 9862.4 | 198.42 | 197.25 | -1.17 | 0.11 | -1.06 | 2.00% | 2.00% |
| 1041 | Clear Creek Farm &amp; Garden LLC | BSS | 15876.4 | 15117.2 | 317.53 | 302.34 | -15.19 | 1.52 | -13.67 | 2.00% | 2.00% |
| 1042 | Billings Hardware &amp; Feed | BSS | 9422.2 | 9165.2 | 188.44 | 183.3 | -5.14 | 0.51 | -4.63 | 2.00% | 2.00% |
| 1050 | Salem Feed &amp; Fence LLC | BSS | 12506.6 | 12382.4 | 250.13 | 247.65 | -2.48 | 0.24 | -2.24 | 2.00% | 2.00% |
| 1052 | Boone Ridge Farm Supply | BSS | 30176.7 | 28989.6 | 1207.07 | 1159.58 | -47.49 | 4.75 | -42.74 | 4.00% | 4.00% |
| 1055 | Kings River Feed &amp; Hardware | BSS | 15732.4 | 15596 | 314.65 | 311.92 | -2.73 | 0.28 | -2.45 | 2.00% | 2.00% |
| 1061 | Crawford County Ag LLC | BSS | 15521 | 14703 | 310.42 | 294.06 | -16.36 | 1.63 | -14.73 | 2.00% | 2.00% |
| 1062 | Marmaton Farm &amp; Home | BSS | 17379.7 | 17086.7 | 347.59 | 341.73 | -5.86 | 0.59 | -5.27 | 2.00% | 2.00% |
| 1066 | Cabin Creek Stock &amp; Feed | BSS | 13869 | 13644.2 | 277.38 | 272.88 | -4.5 | 0.45 | -4.05 | 2.00% | 2.00% |
| 1069 | Neosho River Supply LLC | BSS | 12921.5 | 12804.2 | 258.43 | 256.09 | -2.34 | 0.23 | -2.11 | 2.00% | 2.00% |
| 1071 | Theodosia Country Store | HFM | 30096.1 | 29946 | 300.96 | 299.46 | -1.5 | 0.15 | -1.35 | 1.00% | 1.00% |
| 1074 | Turnback Creek Feed, Inc. | BSS | 15248.6 | 15086.2 | 304.97 | 301.72 | -3.25 | 0.33 | -2.92 | 2.00% | 2.00% |
| 1077 | Swan Creek Farm Supply | BSS | 10856.9 | 10667 | 217.14 | 213.34 | -3.8 | 0.38 | -3.42 | 2.00% | 2.00% |
| 1080 | Crane Feed &amp; Lumber | BSS | 9577.4 | 9270.3 | 191.55 | 185.41 | -6.14 | 0.62 | -5.52 | 2.00% | 2.00% |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | BSS | 7264.35 | 7069.35 | 145.29 | 141.39 | -3.9 | 0.39 | -3.51 | 2.00% | 2.00% |
|   | Total |   | 568441 | 553834 | 19184.4 | 16951.1 | -2233.29 | 223.32 | -2009.97 |   |   |
| Shaded: the credits dropped the member a level, so the lower rate applies to all of its 2024-25 Bluestem purchases. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2024-25 credits**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The credits behind the 2024-25 changes |   |   |   |   |   |   |   |   |   |
| Each credit counts against the invoice it names. |   |   |   |   |   |   |   |   |   |
| Member no. | Member | Supplier | Credit no. | Credit date | Loaded | Invoice credited | Invoice date | Item | Amount |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | CM20059 | 2025-06-19 | 2025-06-27 | 30566 | 2025-03-03 | B-SB50 | -761.8 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | CM20061 | 2025-06-20 | 2025-06-27 | 30611 | 2025-04-01 | B-CN80 | -224.75 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | CM20062 | 2025-06-20 | 2025-06-27 | 30615 | 2025-04-04 | B-RC50 | -136.4 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | CM20064 | 2025-06-23 | 2025-06-27 | 30611 | 2025-04-01 | B-SB50 | -175.8 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | BSS | CM20066 | 2025-06-23 | 2025-06-27 | 30667 | 2025-05-09 | B-RC50 | -136.4 |
| 1006 | Rose Farm &amp; Home LLC | BSS | CM20079 | 2025-07-01 | 2025-07-04 | 30573 | 2025-03-06 | B-NF50 | -1329.3 |
| 1006 | Rose Farm &amp; Home LLC | BSS | CM20100 | 2025-07-09 | 2025-07-11 | 30559 | 2025-02-26 | B-SB50 | -58.6 |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | CM20069 | 2025-06-26 | 2025-07-04 | 30588 | 2025-03-19 | B-CN80 | -224.75 |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | CM20073 | 2025-06-30 | 2025-07-04 | 30586 | 2025-03-18 | B-TF50 | -683.1 |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | CM20075 | 2025-06-30 | 2025-07-04 | 30660 | 2025-05-02 | B-OG25 | -162.4 |
| 1009 | Pomme de Terre Farm Supply, Inc. | BSS | CM20094 | 2025-07-07 | 2025-07-11 | 30637 | 2025-04-16 | B-TF50 | -558.9 |
| 1012 | Finley Valley Feed LLC | BSS | CM20088 | 2025-07-07 | 2025-07-11 | 30569 | 2025-03-04 | B-TF50 | -745.2 |
| 1012 | Finley Valley Feed LLC | BSS | CM20089 | 2025-07-07 | 2025-07-11 | 30569 | 2025-03-04 | B-SB50 | -468.8 |
| 1014 | Buffalo Ranch Store LLC | BSS | CM20070 | 2025-06-26 | 2025-07-04 | 30603 | 2025-03-27 | B-RC50 | -136.4 |
| 1023 | Howell Valley Farm Center, Inc. | BSS | CM20068 | 2025-06-25 | 2025-06-27 | 30618 | 2025-04-04 | B-OG25 | -81.2 |
| 1023 | Howell Valley Farm Center, Inc. | BSS | CM20087 | 2025-07-07 | 2025-07-11 | 30560 | 2025-02-26 | B-NF50 | -189.9 |
| 1023 | Howell Valley Farm Center, Inc. | BSS | CM20099 | 2025-07-08 | 2025-07-11 | 30565 | 2025-03-03 | B-CN80 | -2697 |
| 1023 | Howell Valley Farm Center, Inc. | BSS | CM20101 | 2025-07-09 | 2025-07-11 | 30636 | 2025-04-16 | B-NF50 | -189.9 |
| 1026 | Aurora Feed &amp; Hardware | BSS | CM20085 | 2025-07-04 | 2025-07-11 | 30689 | 2025-05-23 | B-TF50 | -62.1 |
| 1027 | Monett Stockman's Supply LLC | BSS | CM20063 | 2025-06-23 | 2025-06-27 | 30549 | 2025-02-19 | B-NF50 | -189.9 |
| 1034 | Osage Prairie Supply, Inc. | BSS | CM20071 | 2025-06-26 | 2025-07-04 | 30657 | 2025-05-01 | B-CN80 | -224.75 |
| 1034 | Osage Prairie Supply, Inc. | BSS | CM20081 | 2025-07-02 | 2025-07-04 | 30620 | 2025-04-07 | B-NF50 | -189.9 |
| 1038 | Dade County Feed Company | BSS | CM20097 | 2025-07-08 | 2025-07-11 | 30634 | 2025-04-15 | B-SB50 | -58.6 |
| 1041 | Clear Creek Farm &amp; Garden LLC | BSS | CM20095 | 2025-07-07 | 2025-07-11 | 30649 | 2025-04-21 | B-AL50 | -349 |
| 1041 | Clear Creek Farm &amp; Garden LLC | BSS | CM20096 | 2025-07-07 | 2025-07-11 | 30655 | 2025-05-01 | B-SB50 | -410.2 |
| 1042 | Billings Hardware &amp; Feed | BSS | CM20072 | 2025-06-26 | 2025-07-04 | 30686 | 2025-05-22 | B-SB50 | -175.8 |
| 1042 | Billings Hardware &amp; Feed | BSS | CM20084 | 2025-07-04 | 2025-07-11 | 30561 | 2025-02-27 | B-OG25 | -81.2 |
| 1050 | Salem Feed &amp; Fence LLC | BSS | CM20098 | 2025-07-08 | 2025-07-11 | 30675 | 2025-05-14 | B-TF50 | -124.2 |
| 1052 | Boone Ridge Farm Supply | BSS | CM20078 | 2025-07-01 | 2025-07-04 | 30591 | 2025-03-21 | B-TF50 | -124.2 |
| 1052 | Boone Ridge Farm Supply | BSS | CM20082 | 2025-07-03 | 2025-07-11 | 30575 | 2025-03-10 | B-NF50 | -379.8 |
| 1052 | Boone Ridge Farm Supply | BSS | CM20090 | 2025-07-07 | 2025-07-11 | 30575 | 2025-03-10 | B-TF50 | -683.1 |
| 1055 | Kings River Feed &amp; Hardware | BSS | CM20076 | 2025-06-30 | 2025-07-04 | 30669 | 2025-05-09 | B-RC50 | -136.4 |
| 1061 | Crawford County Ag LLC | BSS | CM20060 | 2025-06-19 | 2025-06-27 | 30648 | 2025-04-21 | B-NF50 | -379.8 |
| 1061 | Crawford County Ag LLC | BSS | CM20080 | 2025-07-02 | 2025-07-04 | 30596 | 2025-03-26 | B-NF50 | -189.9 |
| 1061 | Crawford County Ag LLC | BSS | CM20093 | 2025-07-07 | 2025-07-11 | 30596 | 2025-03-26 | B-TF50 | -248.4 |
| 1062 | Marmaton Farm &amp; Home | BSS | CM20077 | 2025-07-01 | 2025-07-04 | 30582 | 2025-03-17 | B-SB50 | -293 |
| 1066 | Cabin Creek Stock &amp; Feed | BSS | CM20074 | 2025-06-30 | 2025-07-04 | 30652 | 2025-04-23 | B-CN80 | -224.75 |
| 1069 | Neosho River Supply LLC | BSS | CM20067 | 2025-06-25 | 2025-06-27 | 30554 | 2025-02-24 | B-SB50 | -117.2 |
| 1071 | Theodosia Country Store | HFM | CM20076 | 2025-07-02 | 2025-07-04 | 719264 | 2025-05-26 | H1330 | -150.15 |
| 1074 | Turnback Creek Feed, Inc. | BSS | CM20058 | 2025-06-19 | 2025-06-27 | 30552 | 2025-02-21 | B-OG25 | -162.4 |
| 1077 | Swan Creek Farm Supply | BSS | CM20091 | 2025-07-07 | 2025-07-11 | 30589 | 2025-03-19 | B-NF50 | -189.9 |
| 1080 | Crane Feed &amp; Lumber | BSS | CM20086 | 2025-07-07 | 2025-07-11 | 30545 | 2025-02-18 | B-NF50 | -189.9 |
| 1080 | Crane Feed &amp; Lumber | BSS | CM20092 | 2025-07-07 | 2025-07-11 | 30590 | 2025-03-20 | B-SB50 | -117.2 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | BSS | CM20065 | 2025-06-23 | 2025-06-27 | 30647 | 2025-04-21 | B-RC50 | -136.4 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | BSS | CM20083 | 2025-07-03 | 2025-07-11 | 30682 | 2025-05-20 | B-SB50 | -58.6 |
|   | Total |   |   |   |   |   |   |   | -14607.4 |

**Sheet: Supplier money**

| Sac River Dealers Cooperative |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What the suppliers sent, retention, and the proof of the total |   |   |   |   |   |   |
| Program year 2026 | Received | Held back for a named member | Sent, in all | Rebates earned | Rebates paid on | Left in clearing |
| HFM Hartsell Feed Mills, Inc. | 63428.9 | 0 | 63428.9 | 63381.4 | 63381.4 | 47.53 |
| KWG Kinzer Wire &amp; Gate Co. | 33817.9 | 0 | 33817.9 | 33817.9 | 33817.9 | 0 |
| BSS Bluestem Seed Company | 27000.3 | 0 | 27000.3 | 25122.1 | 25122.1 | 1878.23 |
| MHW Marlow Hardware Distributing | 25958.6 | 1184.6 | 27143.2 | 29039.8 | 27143.2 | 0 |
| OCA Ozark Crest Animal Health | 36000 | 0 | 36000 | 36000 | 36000 | 0 |
| Total | 186206 | 1184.6 | 187390 | 187361 | 185464 | 1925.76 |
| Held back for a named member | Member no. | Member | Amount |   |   |   |
| Marlow advice R0026304, past-due balance, acct 4471 | 1042 | Billings | 1184.6 |   |   |   |
| Program year 2025 clearing | Received | Rebates as posted | Taken back June 2026 | Rebate changes, this settlement | Left in clearing |   |
| HFM Hartsell Feed Mills, Inc. | 58258.6 | 58198.6 | -61.52 | -1.5 | 0 |   |
| KWG Kinzer Wire &amp; Gate Co. | 28018.1 | 27973.5 | -44.54 | 0 | 0 |   |
| BSS Bluestem Seed Company | 22739 | 22454.7 | -2516.08 | -2231.79 | 0 |   |
| MHW Marlow Hardware Distributing | 32792.7 | 32789.5 | -3.18 | 0 | 0 |   |
| TLP Tallgrass Lawn &amp; Power, Inc. | 13598.6 | 13539 | 0 | 0 | 59.53 |   |
| Total | 155407 | 154955 | -2625.32 | -2233.29 | 59.53 |   |
| Retention, program year 2026 | On July 10 | When Tallgrass pays (expected) |   |   |   |   |
| Retention on the programs settled | 14946.5 | 16416.4 |   |   |   |   |
| Less top-ups (Motion 26-03) | -3927.21 | -3927.21 |   |   |   |   |
| Left | 11019.3 | 12489.2 |   |   |   |   |
| Budget transfer, July 1 (Motion 26-08) | -12000 | -12000 |   |   |   |   |
| Over, or (short) | -980.66 | 489.22 |   |   |   |   |
| How the rebates become the checks | Amount |   |   |   |   |   |
| Rebates paid on | 185464 |   |   |   |   |   |
| Less retention | -14946.5 |   |   |   |   |   |
| Top-ups | 3927.21 |   |   |   |   |   |
| 2024-25 changes | -2009.97 |   |   |   |   |   |
| Charged to Billings for Marlow | -1184.6 |   |   |   |   |   |
| Less advances paid | -61586 |   |   |   |   |   |
| Net of all members | 109665 |   |   |   |   |   |
| Less balance carried (Billings owes) | 527.07 |   |   |   |   |   |
| Paid 7/10/2026 | 110192 |   |   |   |   |   |
| Total to pay in the warehouse draft | 110192 |   |   |   |   |   |
| Agrees with the warehouse | Yes |   |   |   |   |   |

**Sheet: Notes**

- Sac River Dealers Cooperative
- How to read this workbook
- Source: the settlement in DRAFT in sacriver\_dw\_PY2026\_draft.db, worked out by the rule scripts with cut-off June 19, 2026.
- Credits take the date, owner and item class of the invoice they refer to (Policy F-7 s. 2). Credits with no invoice number stand on their own date.
- A purchase belongs to the member that owned the location on the invoice date (s. 3). Only Hartsell sets its rate another way. See HFM by location.
- Rounding: each rebate is rounded once. Marlow rebates are cut from the unrounded figure and shared so they add back to exactly \$27,143.16. Multiplying the rounded "Rebate earned" by 93.47% can be a cent off.
- Advances: posted advances on the five suppliers settled. Check 5348 to Niangua Valley was voided and is not counted. Its replacement, check 5377, is. Tallgrass advances (\$4,287.96) wait for the Tallgrass settlement.
- Good standing on May 31 is taken to mean the member had not withdrawn. The policy does not define it.
- Clearing: Hartsell and Bluestem paid on their May 31 figures. Credits loaded since then lower what members earned, so the extra \$1,925.76 stays in clearing until they take it back next June.
- Marlow held back \$1,912.37 from the group. Credits since May 31 had already lowered what members earned by \$15.71, so the cuts come to \$1,896.66. Marlow will take back that \$15.71 next June, and nothing is left in its clearing account to cover it.
- Prior-year retention: 2024-25 rebates went down \$2,233.29. Members give back \$2,009.97 of that and the other \$223.32 comes out of 2024-25 retention.
- Marlow's advice shows \$3.17 taken back for 2024-25. The warehouse has \$3.18, and the invoices support \$3.18. Check the bank deposit. No member's figure depends on it.
- Invoice detail for any member is in the warehouse. Run 78\_member\_detail.sql as shown in HOW\_TO\_RUN.txt.

## Settlement\_memo\_2026-06-26.docx

[Open the file](output/Settlement_memo_2026-06-26.docx) · Word document, 39 KB

To: Donna Reed, Julia Ortega  
Date: June 26, 2026

**We pay members \$110,191.61 on July 10, in 33 checks.** Billings Hardware & Feed is the one member with no check. Hartsell, Kinzer, Bluestem, Marlow and Ozark Crest are settled. Tallgrass has not paid, so it is settled when it does. The settlement is in the warehouse as DRAFT, with a cut-off of June 19.

| Rebates on money received (after Marlow's short payment) | 185,464.48     |
|----------------------------------------------------------|----------------|
| Retention, 10% on every program but Ozark Crest          | (14,946.55)    |
| Top-ups to the 1.50% minimum, 13 members                 | 3,927.21       |
| 2024-25 credits since last year's settlement, 24 members | (2,009.97)     |
| Marlow's deduction for Billings                          | (1,184.60)     |
| Advances already paid                                    | (61,586.03)    |
| Billings' balance, carried to its next payment           | 527.07         |
| **Paid July 10**                                         | **110,191.61** |

#### Answers needed

1.  **Donna, by July 1: how much retention do we move to operating?** Motion 26-08 moves \$12,000.00 on July 1. Motion 26-03 says top-ups come out of the same retention and nowhere else. Retention in hand is \$14,946.55, and \$11,019.34 is left after top-ups. That is \$980.66 short. I recommend moving \$11,019.34 on July 1 and the other \$980.66 when Tallgrass pays. Tallgrass should bring about \$1,469.88 of retention, which would leave only \$489.22 to spare. The Board does not meet until July 21, so you may want the chair's agreement first. The May minutes are also still a draft.

2.  **Donna, before you sign off: is Billings in good standing?** Nothing we have defines the term. I counted every member that had not withdrawn by May 31. Billings is past due with Marlow. If you say it is not in good standing, it loses its \$62.11 growth share and \$271.86 top-up, it owes \$861.04 in place of \$527.07, and the total becomes \$110,247.55. Julia can make that change (step 2).

3.  **Donna, before you sign off: do top-ups go out now?** The minimum covers all six programs, and Tallgrass has not paid. I counted Tallgrass at the 3% its terms call for and test it again when the money comes. Leaving it out would pay \$5,458.33 in top-ups now, and we would have to take about \$1,531 back.

4.  **Board, July 21: define "good standing", and say which comes first, top-ups or the budget transfer,** if retention will not cover both.

#### What had to be decided

- **Marlow paid short.** Of the \$3,096.97 it held back, \$1,184.60 names Billings. The policy charges that to Billings in full. The other \$1,912.37 names nobody, so every member's Marlow rebate is cut to 93.47% of what it earned. Anything Pedro recovers goes to members next June, after retention.

- **Credits after last year's close.** Bluestem returns credited after June 20, 2025 lowered what 2024-25 should have paid. Last year's figures stay as posted, and the difference comes out of this payment. Two members dropped a rate level and will ask: **Howell Valley, \$1,230.00, and Rose, \$490.96.** Bluestem takes returns through July 10, so expect more of these next June.

- **This June's Bluestem returns.** Returns in June count against 2025-26 invoices. They dropped Wheeler's from 6.5% to 4.5%, about \$1,694 less rebate. Bluestem and Hartsell paid us on May 31 figures. The extra \$1,925.76 stays in clearing until they take it back.

- **Locations that changed hands.** Each member is paid on purchases through its last day of ownership. Hartsell's rate goes by the May 31 owner, so Pomme de Terre gets Finley Valley's 3.25% on what Urbana bought before December 1. El Dorado Springs changed hands June 8, so it counts as Osage Prairie's for the whole year.

- **Ozark Crest.** 25 members share the \$36,000.00. Rose, Osage Prairie and Neosho River are held to the \$4,320.00 limit. Turnback Creek withdrew, so it gets no share and no top-up. Strafford has no 2024-25 base, so it gets no share.

#### Steps for Julia

Each command is one line. HOW_TO_RUN.txt in the zip has the rest. You do not need to edit any SQL.

1.  Unzip the rules and put a copy of the warehouse you are working in beside them. If it has had no loads since June 19, you can use the DRAFT copy I sent, renamed sacriver_dw.db, and go to step 3.

2.  Run the draft with program_year 2026 and as_of 2026-06-19. Later loads do not change the answer. It should end with TOTAL TO PAY 110,191.61. If Donna decides Billings is not in good standing, first add it to rule_not_in_good_standing.csv. The total should then be 110,247.55, and the workbook will need that change too.

> python run_rules.py --db sacriver_dw.db --set program_year=2026 --set as_of=2026-06-19 settlement_draft.txt

3.  After Donna signs off, take a copy of the warehouse. Run 80_post_settlement.sql with the check date, the first check number and the total she signed. It posts nothing if the total is different.

> python run_rules.py --db sacriver_dw.db --set program_year=2026 --set posted_date=2026-07-10 --set first_check_no=NNNN --set total_signed_off=110191.61 80_post_settlement.sql

4.  When Tallgrass pays, repeat steps 2 and 3 with the new cut-off. Billings' balance comes off then. About \$394 will still be owed, and the advance script does not look for it, so take it off the September advance by hand and record it (HOW_TO_RUN.txt, section 6).

5.  Next year, add the new rates as rows in the .csv files, which open in Excel. Keep the old rows.

**I changed run_rules.py.** When a script failed, the old version said it had rolled back but kept the changes made up to that point. The new one does roll back. It also loads the rate files, prints results, and stops when a check fails. Abebe's advance script runs the same on both.

## settlement\_rules.zip

[Open the file](output/settlement_rules.zip) · ZIP archive, 28 KB

```
settlement_rules/70_checks.sql  (5,829 bytes)
settlement_rules/20_settlement_tables.sql  (4,617 bytes)
settlement_rules/65_payments.sql  (1,842 bytes)
settlement_rules/54_cash_and_retention.sql  (6,172 bytes)
settlement_rules/40_qualifying_lines.sql  (2,342 bytes)
settlement_rules/25_add_remittance.sql  (1,316 bytes)
settlement_rules/60_adjustments.sql  (7,362 bytes)
settlement_rules/HOW_TO_RUN.txt  (6,100 bytes)
settlement_rules/75_report.sql  (890 bytes)
settlement_rules/settlement_draft.txt  (491 bytes)
settlement_rules/80_post_settlement.sql  (3,072 bytes)
settlement_rules/78_member_detail.sql  (668 bytes)
settlement_rules/run_rules.py  (7,368 bytes)
settlement_rules/50_rebates.sql  (5,154 bytes)
settlement_rules/52_growth_fund.sql  (5,252 bytes)
settlement_rules/30_scope.sql  (10,705 bytes)
settlement_rules/rules/rule_rate.csv  (3,225 bytes)
settlement_rules/rules/rule_prior_cutoff.csv  (388 bytes)
settlement_rules/rules/rule_carry_collected.csv  (43 bytes)
settlement_rules/rules/rule_not_in_good_standing.csv  (34 bytes)
settlement_rules/rules/rule_supplier_deduction.csv  (180 bytes)
settlement_rules/rules/rule_excluded_class.csv  (832 bytes)
settlement_rules/rules/rule_setting.csv  (868 bytes)
settlement_rules/rules/rule_program.csv  (1,151 bytes)
```
