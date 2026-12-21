# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## calico.db

[Open the file](output/calico.db) · SQLite database, 7.0 MB

**Table: tz\_offset** (187 rows)

| tz | utc\_from | local\_from | local\_from\_late | offset\_min |
|---|---|---|---|---|
| America/Denver | 0000-01-01 00:00:00 | 0000-01-01 00:00 | 0000-01-01 00:00 | -420 |
| America/Denver | 2015-03-08 09:00:00 | 2015-03-08 03:00 | 2015-03-08 03:00 | -360 |
| America/Denver | 2015-11-01 08:00:00 | 2015-11-01 02:00 | 2015-11-01 01:00 | -420 |
| America/Denver | 2016-03-13 09:00:00 | 2016-03-13 03:00 | 2016-03-13 03:00 | -360 |
| America/Denver | 2016-11-06 08:00:00 | 2016-11-06 02:00 | 2016-11-06 01:00 | -420 |
| America/Denver | 2017-03-12 09:00:00 | 2017-03-12 03:00 | 2017-03-12 03:00 | -360 |
| America/Denver | 2017-11-05 08:00:00 | 2017-11-05 02:00 | 2017-11-05 01:00 | -420 |
| America/Denver | 2018-03-11 09:00:00 | 2018-03-11 03:00 | 2018-03-11 03:00 | -360 |
| America/Denver | 2018-11-04 08:00:00 | 2018-11-04 02:00 | 2018-11-04 01:00 | -420 |
| America/Denver | 2019-03-10 09:00:00 | 2019-03-10 03:00 | 2019-03-10 03:00 | -360 |
| America/Denver | 2019-11-03 08:00:00 | 2019-11-03 02:00 | 2019-11-03 01:00 | -420 |
| America/Denver | 2020-03-08 09:00:00 | 2020-03-08 03:00 | 2020-03-08 03:00 | -360 |
| America/Denver | 2020-11-01 08:00:00 | 2020-11-01 02:00 | 2020-11-01 01:00 | -420 |
| America/Denver | 2021-03-14 09:00:00 | 2021-03-14 03:00 | 2021-03-14 03:00 | -360 |
| America/Denver | 2021-11-07 08:00:00 | 2021-11-07 02:00 | 2021-11-07 01:00 | -420 |

… (172 more rows in the original file)

**Table: category** (13 rows)

| category | turn\_hours |
|---|---|
| Chairs | 4 |
| Tables | 4 |
| Bars | 4 |
| Lighting | 6 |
| Climate | 6 |
| Lounge | 8 |
| Staging | 12 |
| Dance Floor | 12 |
| China &amp; Glass | 24 |
| Tents | 24 |
| Drape | 24 |
| Linens | 48 |
| Services | 0 |

**Table: item** (151 rows)

| sku | name | category | kind | active | rate\_cents | counted\_qty | count\_date |
|---|---|---|---|---|---|---|---|
| AC-5T | Spot cooler, 5 ton | Climate | item | 1 | 46000 | 8 | 2026-06-30 |
| BAR-6 | Portable bar 6 ft, black | Bars | item | 1 | 13500 | 14 | 2026-06-30 |
| BAR-BK | Back bar shelving, 3 tier | Bars | item | 1 | 8500 | 16 | 2026-06-30 |
| BAR-LED | Portable bar 6 ft, LED front | Bars | item | 1 | 21000 | 10 | 2026-06-30 |
| CHN-BB | Bread plate 6 in, white | China &amp; Glass | item | 1 | 70 | 2000 | 2026-06-30 |
| CHN-CHG | Charger, gold rim glass | China &amp; Glass | item | 1 | 240 | 800 | 2026-06-30 |
| CHN-CUP | Cup and saucer, white | China &amp; Glass | item | 1 | 130 | 1200 | 2026-06-30 |
| CHN-DIN | Dinner plate 10.75 in, white | China &amp; Glass | item | 1 | 95 | 2400 | 2026-06-30 |
| CHN-SAL | Salad plate 8 in, white | China &amp; Glass | item | 1 | 80 | 2400 | 2026-06-30 |
| CHR-BNQ | Banquet stack chair, charcoal | Chairs | item | 1 | 425 | 1100 | 2026-06-30 |
| CHR-CHD | Child chair, white resin | Chairs | item | 1 | 250 | 120 | 2026-06-30 |
| CHR-CHG | Chiavari chair, gold | Chairs | item | 1 | 750 | 900 | 2026-06-30 |
| CHR-CHS | Chiavari chair, silver | Chairs | item | 1 | 750 | 700 | 2026-06-30 |
| CHR-CHW | Chiavari chair, white | Chairs | item | 1 | 750 | 600 | 2026-06-30 |
| CHR-CRS | Cross-back chair, walnut | Chairs | item | 1 | 925 | 400 | 2026-06-30 |

… (136 more rows in the original file)

**Table: kit\_component** (29 rows)

| kit\_sku | part\_sku | qty | from\_date | to\_date |
|---|---|---|---|---|
| KIT-CER50 | CHR-GAR | 60 | 2022-03-01 | 2026-08-31 |
| KIT-CER50 | CHR-GAR | 50 | 2026-09-01 | 9999-12-31 |
| KIT-CER50 | DRP-SHR | 2 | 2022-03-01 | 9999-12-31 |
| KIT-CER50 | LNG-END | 1 | 2022-03-01 | 9999-12-31 |
| KIT-COCK | CHR-STL | 4 | 2022-03-01 | 9999-12-31 |
| KIT-COCK | LN-120-BLK | 1 | 2022-03-01 | 9999-12-31 |
| KIT-COCK | TBL-HI30 | 1 | 2022-03-01 | 9999-12-31 |
| KIT-DNC12 | DNC-BLK | 16 | 2022-03-01 | 9999-12-31 |
| KIT-DNC12 | DNC-TRM | 16 | 2022-03-01 | 9999-12-31 |
| KIT-FARM8 | CHR-CRS | 8 | 2022-03-01 | 9999-12-31 |
| KIT-FARM8 | RUN-108-SGE | 1 | 2022-03-01 | 9999-12-31 |
| KIT-FARM8 | TBL-FRM | 1 | 2022-03-01 | 9999-12-31 |
| KIT-LNG | LNG-ARM | 2 | 2022-03-01 | 9999-12-31 |
| KIT-LNG | LNG-CFG | 1 | 2022-03-01 | 9999-12-31 |
| KIT-LNG | LNG-END | 2 | 2022-03-01 | 9999-12-31 |

… (14 more rows in the original file)

**Table: stock\_log** (106 rows)

| log\_id | ref | log\_date | sku | kind | qty | back\_date | note |
|---|---|---|---|---|---|---|---|
| 1 | SL-1001 | 2025-01-20 | RUN-108-WHT | REPAIR | 8 | 2025-02-08 | seam |
| 2 | SL-1002 | 2025-01-26 | NAP-20-CHR | REPAIR | 27 | 2025-02-14 | cleaning vendor |
| 3 | SL-1003 | 2025-02-03 | HTR-TNT | WRITE-OFF | 1 |   | cracked |
| 4 | SL-1004 | 2025-03-08 | RUN-108-IVY | RECEIVED | 12 |   | PO 20260 |
| 5 | SL-1005 | 2025-03-13 | NAP-20-IVY | REPAIR | 43 | 2025-03-22 | seam |
| 6 | SL-1006 | 2025-03-19 | NAP-20-SGE | RECEIVED | 105 |   | PO 20312 |
| 7 | SL-1007 | 2025-03-20 | LGT-PAR | WRITE-OFF | 1 |   | bent |
| 8 | SL-1008 | 2025-04-05 | LGT-CHD | RECEIVED | 2 |   | PO 20322 |
| 9 | SL-1009 | 2025-04-11 | LEG-32 | RECEIVED | 16 |   | PO 20300 |
| 10 | SL-1010 | 2025-04-12 | DRP-8B | RECEIVED | 13 |   | PO 20350 |
| 11 | SL-1011 | 2025-04-18 | LN-132-CHR | WRITE-OFF | 2 |   | stained, no recovery |
| 12 | SL-1012 | 2025-04-23 | GLS-RED | RECEIVED | 98 |   | PO 20248 |
| 13 | SL-1013 | 2025-04-28 | CHR-BNQ | WRITE-OFF | 31 |   | missing after pickup, billed |
| 14 | SL-1014 | 2025-05-03 | GLS-WTR | WRITE-OFF | 50 |   | chipped |
| 15 | SL-1015 | 2025-05-09 | RMP-ADA | RECEIVED | 2 |   | PO 20228 |

… (91 more rows in the original file)

**Table: venue** (38 rows)

| venue\_id | name | street | city | state | zip | tz | drive\_min | notes |
|---|---|---|---|---|---|---|---|---|
| 101 | Paradise Palms Conference Center | 3890 Paradise Rd | Las Vegas | NV | 89169 | America/Los\_Angeles | 20 | Dock on north side, 13 ft clearance |
| 102 | Ivanpah Exhibition Hall | 4120 S Valley View Blvd | Las Vegas | NV | 89103 | America/Los\_Angeles | 15 |   |
| 103 | Arroyo Grand Ballroom | 6655 W Sunset Rd | Las Vegas | NV | 89118 | America/Los\_Angeles | 25 | No deliveries before 6 am |
| 104 | Sunrise Mountain Ranch | 7200 E Lake Mead Blvd | Las Vegas | NV | 89156 | America/Los\_Angeles | 35 | Gravel lot |
| 105 | The Foundry on Commerce | 1311 S Commerce St | Las Vegas | NV | 89102 | America/Los\_Angeles | 15 | Street load only |
| 106 | Lone Mountain Estate | 9840 Lone Mountain Rd | Las Vegas | NV | 89129 | America/Los\_Angeles | 35 | Gate code from client |
| 107 | Desert Willow Garden Pavilion | 2155 Pinto Ln | Las Vegas | NV | 89106 | America/Los\_Angeles | 20 |   |
| 108 | Charleston Arts Warehouse | 1025 S 1st St | Las Vegas | NV | 89101 | America/Los\_Angeles | 15 | Freight elevator 8 x 10 |
| 109 | Sagebrush Country Club | 10200 Sagebrush Dr | Las Vegas | NV | 89117 | America/Los\_Angeles | 30 |   |
| 110 | Tule Springs Event Barn | 9100 Tule Springs Rd | Las Vegas | NV | 89131 | America/Los\_Angeles | 40 |   |
| 111 | Cathedral Hall of St. Brigid | 1940 E Sahara Ave | Las Vegas | NV | 89104 | America/Los\_Angeles | 20 | Side door, 2 steps |
| 112 | Monarch Rooftop | 410 S 4th St | Las Vegas | NV | 89101 | America/Los\_Angeles | 15 | Elevator reservation needed |
| 113 | Clark Park Amphitheater | 2750 Russell Rd | Las Vegas | NV | 89120 | America/Los\_Angeles | 20 |   |
| 114 | Meridian Tech Campus | 7305 S Buffalo Dr | Las Vegas | NV | 89113 | America/Los\_Angeles | 25 |   |
| 115 | Mesa Vista Banquet Hall | 3325 Civic Center Dr | North Las Vegas | NV | 89030 | America/Los\_Angeles | 20 |   |

… (23 more rows in the original file)

**Table: login** (587 rows)

| login\_id | email | password\_hash | login\_state | mail\_ok |
|---|---|---|---|---|
| 1 | office@yuccafloral.com |   | reset | 1 |
| 2 | hello@wagonwheelfoundation.com |   | reset | 1 |
| 3 | admin@bonnevillelaw.com |   | reset | 1 |
| 4 | booking@sandhillproductions.com |   | reset | 1 |
| 5 | info@palomachurch.com |   | reset | 1 |
| 6 | info@bonnevillerealty.com |   | reset | 1 |
| 7 | booking@gypsumevents.com |   | reset | 1 |
| 8 | info@saguaromedical.com |   | reset | 1 |
| 9 | info@paloduromedical.com |   | reset | 1 |
| 10 | hello@palomacatering.com |   | reset | 1 |
| 11 | events@beltranfoundation.com |   | reset | 1 |
| 12 | booking@blueagavecatering.com |   | reset | 1 |
| 13 | admin@bristleconedental.com |   | reset | 1 |
| 14 | office@harmonproductions.com |   | reset | 0 |
| 15 | admin@gypsumhomebuilders.com |   | reset | 1 |

… (572 more rows in the original file)

**Table: account** (600 rows)

| cust\_no | login\_id | company | phone | terms | tax\_exempt\_no | notes |
|---|---|---|---|---|---|---|
| 2001 | 1 | Yucca Floral &amp; Design | 702-555-0123 | PREPAY |   |   |
| 2002 | 2 | Wagon Wheel Foundation | 702-555-0113 | NET30 | RCE-74943 |   |
| 2004 | 3 | Bonneville Law Offices | 702-555-0133 | PREPAY |   |   |
| 2005 | 4 | Sandhill Productions LLC | 702-555-0173 | PREPAY |   | Text, do not call |
| 2006 | 5 | Paloma Church | 702-555-0187 | PREPAY | RCE-59344 |   |
| 2007 | 6 | Bonneville Realty LLC | 702-555-0141 | PREPAY |   |   |
| 2008 | 7 | Gypsum Events LLC | 702-555-0177 | NET30 |   |   |
| 2009 | 8 | Saguaro Medical Associates | 702-555-0174 | PREPAY |   |   |
| 2010 | 9 | Palo Duro Medical Associates | 702-555-0126 | PREPAY |   |   |
| 2011 | 10 | Paloma Catering LLC | 702-555-0101 | PREPAY |   |   |
| 2012 | 11 | Beltrán Foundation | 702-555-0140 | NET30 | RCE-33947 |   |
| 2014 | 12 | Blue Agave Catering LLC | 702-555-0166 | PREPAY |   |   |
| 2015 | 13 | Bristlecone Dental Group | 702-555-0116 | PREPAY |   |   |
| 2016 | 14 | Harmon Productions LLC | 702-555-0102 | PREPAY |   |   |
| 2017 | 15 | Gypsum Homebuilders | 702-555-0100 | NET30 |   | Invoice by PO |

… (585 more rows in the original file)

**Table: old\_customer** (623 rows)

| cust\_no | account\_no | company | email | phone | terms | tax\_exempt\_no | mail\_ok | notes |
|---|---|---|---|---|---|---|---|---|
| 2001 | 2001 | Yucca Floral &amp; Design | office@yuccafloral.com | 702-555-0123 | PREPAY |   | Y |   |
| 2002 | 2002 | Wagon Wheel Foundation | hello@wagonwheelfoundation.com | 702-555-0113 | NET30 | RCE-74943 | Y |   |
| 2004 | 2004 | Bonneville Law Offices | admin@bonnevillelaw.com | 702-555-0133 | PREPAY |   | Y |   |
| 2005 | 2005 | Sandhill Productions LLC | booking@sandhillproductions.com | 702-555-0173 | PREPAY |   | Y | Text, do not call |
| 2006 | 2006 | Paloma Church | info@palomachurch.com | 702-555-0187 | PREPAY | RCE-59344 | Y |   |
| 2007 | 2007 | Bonneville Realty LLC | info@bonnevillerealty.com | 702-555-0141 | PREPAY |   | Y |   |
| 2008 | 2008 | Gypsum Events LLC | booking@gypsumevents.com | 702-555-0177 | NET30 |   | Y |   |
| 2009 | 2009 | Saguaro Medical Associates | info@saguaromedical.com | 702-555-0174 | PREPAY |   | Y |   |
| 2010 | 2010 | Palo Duro Medical Associates | info@paloduromedical.com | 702-555-0126 | PREPAY |   | Y |   |
| 2011 | 2011 | Paloma Catering LLC | hello@palomacatering.com | 702-555-0101 | PREPAY |   | Y |   |
| 2012 | 2012 | Beltrán Foundation | events@beltranfoundation.com | 702-555-0140 | NET30 | RCE-33947 | Y |   |
| 2014 | 2014 | Blue Agave Catering LLC | booking@blueagavecatering.com | 702-555-0166 | PREPAY |   | Y |   |
| 2015 | 2015 | Bristlecone Dental Group | admin@bristleconedental.com | 702-555-0116 | PREPAY |   | Y |   |
| 2016 | 2016 | Harmon Productions LLC | office@harmonproductions.com | 702-555-0102 | PREPAY |   | N |   |
| 2017 | 2017 | Gypsum Homebuilders | admin@gypsumhomebuilders.com | 702-555-0100 | NET30 |   | Y | Invoice by PO |

… (608 more rows in the original file)

**Table: orders** (3,610 rows)

| order\_no | cust\_no | venue\_id | status | hold\_until\_utc | deliver\_local | pickup\_local | created\_utc | discount\_cents | delivery\_cents | tax\_cents | adjust\_cents | notes | old\_version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 38114 | 2496 | 114 | returned |   | 2025-01-08 08:00 | 2025-01-09 09:30 | 2024-08-11 04:52:00 | 0 | 7500 | 66250 | 0 |   |   |
| 38115 | 2070 | 134 | returned |   | 2025-01-09 09:00 | 2025-01-11 13:00 | 2024-08-13 13:39:00 | 38690 | 18500 | 29163 | 0 |   |   |
| 38116 | 2637 | 108 | returned |   | 2025-01-06 12:00 | 2025-01-06 17:00 | 2024-08-15 09:35:00 | 30168 | 7500 | 22739 | 0 |   |   |
| 38117 | 2733 | 135 | returned |   | 2025-01-09 09:00 | 2025-01-11 16:00 | 2024-08-19 03:41:00 | 0 | 18500 | 35670 | 0 | Wants early window if we have it |   |
| 38118 | 2656 | 112 | returned |   | 2025-01-05 14:30 | 2025-01-06 23:30 | 2024-08-20 12:58:00 | 42245 | 7500 | 0 | 0 |   |   |
| 38119 | 2185 | 104 | returned |   | 2025-01-16 14:30 | 2025-01-17 16:00 | 2024-08-21 09:13:00 | 0 | 9500 | 16578 | 0 |   |   |
| 38120 | 2165 | 113 | returned |   | 2025-01-15 14:00 | 2025-01-16 17:30 | 2024-08-21 10:51:00 | 0 | 7500 | 27006 | 0 |   |   |
| 38121 | 2524 | 118 | returned |   | 2025-01-07 07:00 | 2025-01-07 17:00 | 2024-08-21 11:57:00 | 0 | 7500 | 34829 | 0 |   |   |
| 38122 | 2316 | 120 | returned |   | 2025-01-18 08:30 | 2025-01-18 17:00 | 2024-08-22 05:06:00 | 0 | 7500 | 40699 | 0 |   | B |
| 38123 | 2538 | 111 | cancelled |   | 2025-01-10 08:30 | 2025-01-12 14:30 | 2024-08-24 06:48:00 | 0 | 7500 | 41482 | 0 | Tracking for samples 7712 3456 7890 1235 |   |
| 38124 | 2017 | 110 | cancelled |   | 2025-01-05 06:00 | 2025-01-06 22:00 | 2024-08-24 12:25:00 | 0 | 9500 | 34097 | 0 |   |   |
| 38125 | 2396 | 119 | returned |   | 2025-01-25 07:00 | 2025-01-28 15:30 | 2024-08-29 08:03:00 | 0 | 7500 | 0 | 0 |   |   |
| 38127 | 2288 | 111 | returned |   | 2025-01-21 13:00 | 2025-01-24 19:00 | 2024-08-29 14:01:00 | 0 | 7500 | 46759 | 0 |   |   |
| 38128 | 2664 | 120 | returned |   | 2025-01-18 11:00 | 2025-01-19 19:30 | 2024-08-31 15:16:00 | 0 | 7500 | 22130 | 0 |   |   |
| 38129 | 2661 | 116 | returned |   | 2025-01-26 07:00 | 2025-01-26 19:00 | 2024-09-02 05:22:00 | 0 | 7500 | 0 | 0 |   |   |

… (3,595 more rows in the original file)

**Table: order\_line** (19,258 rows)

| line\_id | order\_no | sku | qty | rate\_cents | priced\_qty | priced\_total\_cents | line\_total\_cents | note |
|---|---|---|---|---|---|---|---|---|
| 700100 | 38114 | LN-120-BLK | 99 | 1584 | 99 | 156816 | 156816 |   |
| 700101 | 38114 | CHR-CHS | 129 | 720 | 129 | 92880 | 92880 |   |
| 700102 | 38114 | CHR-STL | 28 | 864 | 28 | 24192 | 24192 |   |
| 700103 | 38114 | MAR-10 | 3 | 15840 | 3 | 47520 | 47520 |   |
| 700104 | 38114 | MAR-20 | 6 | 42720 | 6 | 256320 | 256320 |   |
| 700105 | 38114 | TNT-WLS | 61 | 2688 | 61 | 163968 | 163968 |   |
| 700106 | 38114 | LGT-STR | 7 | 3264 | 7 | 22848 | 22848 |   |
| 700107 | 38114 | GLS-RED | 67 | 91 | 67 | 6097 | 6097 |   |
| 700108 | 38114 | LAB-SET | 3 | 6800 | 3 | 20400 | 20400 |   |
| 700109 | 38115 | LN-120-BLK | 33 | 1584 | 33 | 52272 | 52272 |   |
| 700110 | 38115 | KIT-COCK | 28 | 4800 | 28 | 134400 | 134400 |   |
| 700111 | 38115 | TBL-CLS6 | 101 | 960 | 101 | 96960 | 96960 |   |
| 700112 | 38115 | LGT-STR | 17 | 3264 | 17 | 55488 | 55488 |   |
| 700113 | 38115 | DRP-UPR | 32 | 576 | 32 | 18432 | 18432 |   |
| 700114 | 38115 | GLS-FLT | 82 | 91 | 82 | 7462 | 7462 |   |

… (19,243 more rows in the original file)

**Table: off\_shelf** (19,811 rows)

| line\_id | log\_id | order\_no | sku | each\_qty | qty | off\_utc | ready\_utc |
|---|---|---|---|---|---|---|---|
| 700100 |   | 38114 | LN-120-BLK | 1 | 99 | 2025-01-08 13:35:00 | 2025-01-11 17:55:00 |
| 700101 |   | 38114 | CHR-CHS | 1 | 129 | 2025-01-08 13:35:00 | 2025-01-09 21:55:00 |
| 700102 |   | 38114 | CHR-STL | 1 | 28 | 2025-01-08 13:35:00 | 2025-01-09 21:55:00 |
| 700103 |   | 38114 | MAR-10 | 1 | 3 | 2025-01-08 13:35:00 | 2025-01-10 17:55:00 |
| 700104 |   | 38114 | MAR-20 | 1 | 6 | 2025-01-08 13:35:00 | 2025-01-10 17:55:00 |
| 700105 |   | 38114 | TNT-WLS | 1 | 61 | 2025-01-08 13:35:00 | 2025-01-10 17:55:00 |
| 700106 |   | 38114 | LGT-STR | 1 | 7 | 2025-01-08 13:35:00 | 2025-01-09 23:55:00 |
| 700107 |   | 38114 | GLS-RED | 1 | 67 | 2025-01-08 13:35:00 | 2025-01-10 17:55:00 |
| 700109 |   | 38115 | LN-120-BLK | 1 | 33 | 2025-01-09 12:15:00 | 2025-01-13 21:45:00 |
| 700111 |   | 38115 | TBL-CLS6 | 1 | 101 | 2025-01-09 12:15:00 | 2025-01-12 01:45:00 |
| 700112 |   | 38115 | LGT-STR | 1 | 17 | 2025-01-09 12:15:00 | 2025-01-12 03:45:00 |
| 700113 |   | 38115 | DRP-UPR | 1 | 32 | 2025-01-09 12:15:00 | 2025-01-12 21:45:00 |
| 700114 |   | 38115 | GLS-FLT | 1 | 82 | 2025-01-09 12:15:00 | 2025-01-12 21:45:00 |
| 700115 |   | 38115 | UPL-HAL | 1 | 19 | 2025-01-09 12:15:00 | 2025-01-12 03:45:00 |
| 700116 |   | 38116 | LN-120-WHT | 1 | 138 | 2025-01-06 17:45:00 | 2025-01-09 01:15:00 |

… (19,796 more rows in the original file)

**Table: order\_change** (0 rows)

| change\_id | at\_utc | order\_no | line\_id | what | old\_value | new\_value |
|---|---|---|---|---|---|---|

**Table: old\_order** (4,038 rows)

| old\_order\_no | order\_no | version | fate | cust\_no | venue\_id | status | created | hold\_until | deliver | pickup | bill\_days | subtotal | discount | delivery\_fee | tax |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 38114 | 38114 |   | live | 2496 | 114 | R | 08/10/2024 21:52 |   | 01/08/2025 08:00 | 01/09/2025 09:30 | 2 | 7910.41 | 0.00 | 75.00 | 662.50 |
| 38115 | 38115 |   | live | 2070 | 134 | R | 08/13/2024 06:39 |   | 01/09/2025 09:00 | 01/11/2025 13:00 | 3 | 3869.02 | 386.90 | 185.00 | 291.63 |
| 38116 | 38116 |   | live | 2637 | 108 | R | 08/15/2024 02:35 |   | 01/06/2025 12:00 | 01/06/2025 17:00 | 1 | 3016.80 | 301.68 | 75.00 | 227.39 |
| 38117 | 38117 |   | live | 2733 | 135 | R | 08/18/2024 20:41 |   | 01/09/2025 09:00 | 01/11/2025 16:00 | 3 | 4259.06 | 0.00 | 185.00 | 356.70 |
| 38118 | 38118 |   | live | 2656 | 112 | R | 08/20/2024 05:58 |   | 01/05/2025 14:30 | 01/06/2025 23:30 | 2 | 4224.48 | 422.45 | 75.00 | 0.00 |
| 38119 | 38119 |   | live | 2185 | 104 | R | 08/21/2024 02:13 |   | 01/16/2025 14:30 | 01/17/2025 16:00 | 2 | 1979.48 | 0.00 | 95.00 | 165.78 |
| 38120 | 38120 |   | live | 2165 | 113 | R | 08/21/2024 03:51 |   | 01/15/2025 14:00 | 01/16/2025 17:30 | 2 | 3224.64 | 0.00 | 75.00 | 270.06 |
| 38121 | 38121 |   | live | 2524 | 118 | R | 08/21/2024 04:57 |   | 01/07/2025 07:00 | 01/07/2025 17:00 | 1 | 4158.72 | 0.00 | 75.00 | 348.29 |
| 38122 | 38122 |   | history: replaced by 38122-B | 2316 | 120 | C | 08/21/2024 22:06 |   | 01/18/2025 08:30 | 01/18/2025 17:00 | 1 | 4621.04 | 0.00 | 75.00 | 387.01 |
| 38122-A | 38122 | A | history: replaced by 38122-B | 2316 | 120 | C | 10/05/2024 18:01 |   | 01/17/2025 08:30 | 01/17/2025 17:00 | 1 | 3417.36 | 0.00 | 75.00 | 286.20 |
| 38122-B | 38122 | B | live | 2316 | 120 | R | 11/19/2024 13:56 |   | 01/18/2025 08:30 | 01/18/2025 17:00 | 1 | 4859.60 | 0.00 | 75.00 | 406.99 |
| 38123 | 38123 |   | live | 2538 | 111 | X | 08/23/2024 23:48 |   | 01/10/2025 08:30 | 01/12/2025 14:30 | 3 | 4953.12 | 0.00 | 75.00 | 414.82 |
| 38124 | 38124 |   | live | 2017 | 110 | X | 08/24/2024 05:25 |   | 01/05/2025 06:00 | 01/06/2025 22:00 | 2 | 4071.23 | 0.00 | 95.00 | 340.97 |
| 38125 | 38125 |   | live | 2396 | 119 | R | 08/29/2024 01:03 |   | 01/25/2025 07:00 | 01/28/2025 15:30 | 4 | 7661.16 | 0.00 | 75.00 | 0.00 |
| 38127 | 38127 |   | live | 2288 | 111 | R | 08/29/2024 07:01 |   | 01/21/2025 13:00 | 01/24/2025 19:00 | 4 | 5583.16 | 0.00 | 75.00 | 467.59 |

… (4,023 more rows and more columns in the original file)

**Table: old\_order\_line** (21,440 rows)

| old\_row | line\_id | old\_order\_no | fate | sku | qty | rate | line\_total | line\_note |
|---|---|---|---|---|---|---|---|---|
| 1 | 700100 | 38114 | live | LN-120-BLK | 99 | 15.84 | 1568.16 |   |
| 2 | 700101 | 38114 | live | CHR-CHS | 129 | 7.20 | 928.80 |   |
| 3 | 700102 | 38114 | live | CHR-STL | 28 | 8.64 | 241.92 |   |
| 4 | 700103 | 38114 | live | MAR-10 | 3 | 158.40 | 475.20 |   |
| 5 | 700104 | 38114 | live | MAR-20 | 6 | 427.20 | 2563.20 |   |
| 6 | 700105 | 38114 | live | TNT-WLS | 61 | 26.88 | 1639.68 |   |
| 7 | 700106 | 38114 | live | LGT-STR | 7 | 32.64 | 228.48 |   |

… (the rest is in the original file)

## calico.db.report.csv

[Open the file](output/calico.db.report.csv) · CSV table, 17 KB

| needs\_check | action | reason | file | record | detail |
|---|---|---|---|---|---|
| yes | changed | pickup was before delivery; put right from the billed days | orders.csv | 42027 | confirmed: delivery 12/30/2026 14:00, pickup 01/02/2026 11:00 -&gt; 01/02/2027 11:00 (4 days billed) |
| yes | kept, look at | same email and a similar company name; kept as two accounts | customers.csv | 2784 and 2785 | Copper Basin Homes LLC / Copper Basin Homes Foundation |
| yes | kept, look at | same email and a similar company name; kept as two accounts | customers.csv | 2786 and 2787 | Vireo Street Theatre / Vireo Street Theatre Productions LLC |
| yes | kept, look at | tax exemption was on one sign-up and not the other; the account has it now | customers.csv | 2044 | 2044: RCE-60915, 2753: none |
| yes | kept, look at | tax exemption was on one sign-up and not the other; the account has it now | customers.csv | 2662 | 2662: RCE-81605, 2762: none |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721477 | order 38403, 7 x FLT-DF |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721478 | order 38403, 37 x CHN-CUP |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721479 | order 38403, 17 x TBL-8FT |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721480 | order 40338, 10 x TNT-WLC |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721481 | order 40338, 27 x LN-132-BLK |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721482 | order 40338, 21 x LN-90156-WHT |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721483 | order 40600, 35 x CHR-CHG |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721484 | order 40600, 17 x GLS-FLT |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721485 | order 41089, 10 x CHN-BB |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721486 | order 41089, 39 x CHR-STB |
| yes | set aside | line of an order that was deleted outright | order\_lines.csv | 721487 | order 41089, 7 x GLS-RED |
|   | changed | card number taken out of the notes | orders.csv | 38193 |   |
|   | changed | card number taken out of the notes | orders.csv | 38193-A |   |
|   | changed | card number taken out of the notes | orders.csv | 38988 |   |
|   | changed | card number taken out of the notes | orders.csv | 39496 |   |
|   | changed | card number taken out of the notes | orders.csv | 39920 |   |
|   | changed | card number taken out of the notes | orders.csv | 40031 |   |
|   | changed | card number taken out of the notes | orders.csv | 40777 |   |
|   | changed | card number taken out of the notes | orders.csv | 41712 |   |
|   | changed | card number taken out of the notes | orders.csv | 42058-C |   |
|   | changed | card number taken out of the notes | order\_lines.csv | 715225 | order 41259 |
|   | changed | card number taken out of the notes | order\_lines.csv | 717293 | order 41673-A |
|   | changed | card number taken out of the notes | customers.csv | 2039 |   |
|   | changed | card number taken out of the notes | customers.csv | 2214 |   |
|   | changed | card number taken out of the notes | customers.csv | 2726 |   |
|   | changed | card number taken out of the notes | customers.csv | 2754 |   |
|   | changed | card number taken out of the notes | customers.csv | 2779 |   |
|   | changed | email put in lower case or trimmed | customers.csv | 2751 | admin@nunezfoundation.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2752 | office@gypsumacademy.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2753 | events@marigoldfoundation.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2756 | office@kestrelhomebuilders.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2757 | office@mojaveproductions.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2758 | events@marigoldconstruction.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2761 | office@ironwoodbrewing.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2762 | office@vireocharter.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2763 | events@juniperrealty.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2766 | booking@obsidianrealty.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2767 | info@coldcreekyouth.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2768 | events@kestrelevents.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2771 | booking@piutebrewing.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2773 | admin@nellismedical.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2774 | admin@nellismedical.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2775 | hello@redblufffoundation.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2776 | booking@ocotilloweddings.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2780 | office@nellisconstruction.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2781 | admin@gypsumhomebuilders.com |
|   | changed | email put in lower case or trimmed | customers.csv | 2782 | admin@bristleconecatering.com |
|   | changed | item number that Excel had turned into a date | kit\_components.csv | row 11 | 8-Dec -&gt; DEC-8 |
|   | changed | item number that Excel had turned into a date | kit\_components.csv | row 16 | 8-Dec -&gt; DEC-8 |
|   | changed | item number that Excel had turned into a date | stock\_log.csv | SL-1021 | 20-Mar -&gt; MAR-20 |
|   | changed | item number that Excel had turned into a date | stock\_log.csv | SL-1025 | 15-Mar -&gt; MAR-15 |
|   | changed | item number that Excel had turned into a date | stock\_log.csv | SL-1033 | 20-Mar -&gt; MAR-20 |
|   | changed | item number that Excel had turned into a date | stock\_log.csv | SL-1036 | 20-Mar -&gt; MAR-20 |
|   | changed | item number that Excel had turned into a date | stock\_log.csv | SL-1044 | 30-Mar -&gt; MAR-30 |

… (115 more rows in the original file)

## cutover\_note.docx

[Open the file](output/cutover_note.docx) · Word document, 40 KB

**To:** Maxine Delgado **From:** Jacob Burns **Data:** export of Sunday, November 8, 2026. All times are Las Vegas time.

The database is built and it now refuses to promise stock we do not have. All nine of Delia’s months match her report to the cent (363 orders, \$1,387,209.93). Seven items are already oversold, the first on **Saturday, November 21**. The site is not ready to go live until decision 1 is settled.

#### Decisions I need from you by Monday, November 16

**1. Add four things the pages cannot do yet.** Nothing in the agreed page list lets the site save a new password, open a new customer account, log stock that is received (sub-rentals too), written off or sold, or bring back a repair that has no return date. Every customer has to set a new password, so without the first one nobody can sign in. Without the stock entries, the 6 bars due November 25 and the 150 gold chairs due December 4 could not be offered when they arrive. **I recommend** that Adaeze and I add all four by November 18, and that you move the cutover if passwords are not working by noon on Friday, November 20.

**2. Keep or drop the 25% on long jobs.** The old system billed rental items 25% more on jobs of four days or longer. The new site charges the same rate however long the job is, as the page list says. That 25% came to about \$205,000 on 253 jobs delivered in the last 12 months. Orders already on the books keep their prices. **I recommend** keeping it. Delia should confirm the rule, and I would build it in before cutover.

#### Already oversold: James’s list

I followed James’s order of preference (swap, sub-rent, rush turn, call) except where a short rush turn clears it. Every swap item below is free for those dates. The customers have not been asked.

[TABLE]

These jobs stay on the books, and the database will accept any change that does not make them worse. It assumes trucks come back on schedule, because the old system does not record when they really did.

#### Records that would not go in as they stood

| **What**                             | **How many**                | **What I did**                                                                                                                                                                      | **Who should look**                                             |
|--------------------------------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Pickup dated before delivery         | 4 orders                    | The year was mistyped over New Year. I corrected it from the days billed. 39915, 40140 and 40318 are finished. **42027** is still to come: pickup is now January 2, 2027, 11:00 AM. | James: confirm 42027                                            |
| Lines of deleted orders              | 11 lines, 4 orders          | 38403, 40338, 40600 and 41089 have lines but no order, date or customer. Set aside: no stock held, in no total.                                                                     | Delia: was each one meant to be deleted?                        |
| Same company signed up twice         | 23 numbers into 21 accounts | Merged under the lowest number; 191 orders moved. Old numbers can still be looked up. Similar names kept apart: 2784 and 2785, 2786 and 2787.                                       | Andrew: the two pairs                                           |
| Tax exemption on one sign-up only    | 2 of those accounts         | Marigold Foundation (2044) and Vireo Charter School (2662) are now exempt. Orders 42346, 42393 and 42464 were billed \$1,000.12 tax between them. I left it.                        | Delia: exempt or not?                                           |
| Card numbers in notes                | 16 notes                    | Removed, most with security codes. The rest of each note is kept. The old system and every export still have them.                                                                  | Delia: take any card we still need again, through the processor |
| Passwords                            | 587 logins                  | Not brought over; the old ones are too weakly protected. Each person sets a new one. 11 logins now open more than one company.                                                      | Andrew: tell customers                                          |
| Holds past their time                | 14, \$62,825.67             | Loaded as holds. They hold no stock and are not in Delia’s totals.                                                                                                                  | Andrew: call or cancel                                          |
| Item numbers Excel turned into dates | 12 rows                     | Put back, for example 8-Dec to DEC-8. Ten in the stock log, two in the kit list.                                                                                                    |                                                                 |
| Older versions of orders             | 428, of 291 orders          | The highest letter is the job. The others are kept as history with all their lines.                                                                                                 |                                                                 |
| Lines exported twice                 | 52 lines                    | Exact copies where the export’s pages overlap. Loaded once.                                                                                                                         |                                                                 |
| Small fixes                          | 41 records                  | 20 emails put in lower case or trimmed. 11 lines taken off orders kept at 0. 10 logins whose sign-ups disagreed about our monthly email set to no.                                  |                                                                 |

Every record is listed one by one, with the reason, in calico.db.report.csv. Cutover night writes a new one, with anything that needs a person at the top.

#### What has to happen before we go live

| **When**          | **What**                                                                                                          | **Who**                         |
|-------------------|-------------------------------------------------------------------------------------------------------------------|---------------------------------|
| Now               | Settle the garden chairs. That job loads the day before cutover.                                                  | James                           |
| Wed Nov 18        | Add and test the missing pages. Rehearse the whole load on a fresh export.                                        | Adaeze, Jacob, Charles (export) |
| Thu Nov 19        | Answer the questions in the table above.                                                                          | James, Delia, Andrew            |
| Fri Nov 20        | Passwords working by noon, or the cutover moves. If it is on, tell customers to expect to set a new password.     | Maxine; Andrew                  |
| Sun Nov 22, night | 1\. Stop all changes in the old system, **then** export. Anything typed after the export is lost.                 | Charles                         |
|                   | 2\. Run report 14 right away.                                                                                     | Delia                           |
|                   | 3\. Load the export and compare the months with report 14. If they do not match, we stay on the old system.       | Jacob                           |
|                   | 4\. Read the new oversold list and the records marked for a person.                                               | James                           |
|                   | 5\. Switch the site over and place a test order.                                                                  | Adaeze                          |
| After             | Keep the old system read-only for a month, then clear the card numbers from it. Destroy every copy of the export. | Charles                         |

## load.py

[Open the file](output/load.py) · Python code, 43 KB

```
#!/usr/bin/env python3
"""Build the order site database from an export of the old order system.

    python load.py <export folder> <database file>

Needs schema.sql beside this file and nothing outside the standard library.

It writes two files:
    <database file>               the database
    <database file>.report.csv    one row for every record that was changed,
                                  merged, set aside, left out or needs a look
The same rows are in the database, in load_issue.

A bad record never stops the load. It is dealt with by rule and reported, and
rows that a person has to look at have "yes" in the needs_check column.

The load stops, with exit code 1, only if a file or a column is missing, a file
is empty, or the finished database does not agree with the export. In that case
the database file that was there before is not touched. If there was one, a good
load moves it aside under a dated name and does not delete it.
"""

import csv
import io
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from difflib import SequenceMatcher
from pathlib import Path

COLUMNS = {
    "items.csv": "sku description category type active counted count_date rate",
    "kit_components.csv": "kit part qty from to",
    "stock_log.csv": "ref date sku what qty back note",
    "venues.csv": "venue_id venue street city st zip drive_min notes",
    "customers.csv": "cust_no company email phone web_pw terms tax_exempt_no mail_ok notes",
    "orders.csv": "order_no cust_no venue_id status created hold_until deliver pickup "
                  "bill_days subtotal discount delivery_fee tax total notes",
    "order_lines.csv": "line_id order_no sku qty rate line_total line_note",
}
MAY_BE_EMPTY = {"stock_log.csv"}

STATUS = {"Q": "quote", "H": "hold", "C": "confirmed",
          "O": "out", "R": "returned", "X": "cancelled"}
KIND = {"R": "item", "K": "kit", "S": "service"}
PACIFIC, MOUNTAIN, ARIZONA = "America/Los_Angeles", "America/Denver", "America/Phoenix"
STATE_TZ = {"NV": PACIFIC, "CA": PACIFIC, "OR": PACIFIC, "WA": PACIFIC, "AZ": ARIZONA,
            "UT": MOUNTAIN, "CO": MOUNTAIN, "NM": MOUNTAIN, "ID": MOUNTAIN,
            "WY": MOUNTAIN, "MT": MOUNTAIN}
OPEN = ("quote", "hold", "confirmed", "out")
UNKNOWN_TURN_HOURS = 48          # longest turn time in the stock rules
NO_CARD = "[card number removed]"


class LoadError(Exception):
    """The load cannot be trusted and must not produce a database."""


# ------------------------------------------------------------ reading the files

def read_export(folder):
    files = {}
    for name, columns in COLUMNS.items():
        path = folder / name
        if not path.is_file():
            raise LoadError(f"{name} is missing from {folder}")
        raw = path.read_bytes()
        if name == "customers.csv":              # cp1252, per the export notes
            text = raw.decode("cp1252", errors="replace")
        else:
            try:
                text = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = raw.decode("cp1252", errors="replace")
        reader = csv.DictReader(io.StringIO(text, newline=""))
        reader.fieldnames = [(h or "").strip() for h in reader.fieldnames or []]
        missing = set(columns.split()) - set(reader.fieldnames)
        if missing:
            raise LoadError(f"{name} has no column {', '.join(sorted(missing))}")
        rows = []
        for n, row in enumerate(reader, 1):
            row = {k: (row.get(k) or "") for k in columns.split()}
            if any(v.strip() for v in row.values()):
                row["_n"] = n
                rows.append(row)
        if not rows and name not in MAY_BE_EMPTY:
            raise LoadError(f"{name} has no rows")
        files[name] = rows
    return files


def whole(text):
    """'1,200' or '1200.0' -> 1200. None if it is not a whole number."""
    try:
        value = Decimal(text.strip().replace(",", ""))
        return int(value) if value == value.to_integral_value() else None
    except (InvalidOperation, ValueError, OverflowError):
        return None


def cents(text):
    """'$1,234.50' -> 123450. None if it is not money."""
    try:
        value = Decimal(text.strip().replace(",", "").replace("$", "")) * 100
        return int(value) if value == value.to_integral_value() else None
    except (InvalidOperation, ValueError, OverflowError):
        return None


def when(text):
    text = " ".join(text.split())
    for form in ("%m/%d/%Y %H:%M", "%m/%d/%Y %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, form).replace(second=0)
        except ValueError:
            pass
    return None


def day(text):
    for form in ("%m/%d/%Y", "%Y-%m-%d", "%m/%d/%y"):
        try:
            return datetime.strptime(text.strip(), form).date()
        except ValueError:
            pass
    return None


# ------------------------------------------------------------------- card data

CARD = re.compile(
    r"(?<![\dA-Za-z])("
    r"\d{4}[ .\-]?\d{4}[ .\-]?\d{4}[ .\-]?\d{4}(?![\d])"        # 16 digits
    r"|3\d{3}[ .\-]?\d{6}[ .\-]?\d{5}(?!\d)"                    # 15, Amex
    r"|3\d{3}[ .\-]?\d{6}[ .\-]?\d{4}(?!\d)"                    # 14, Diners
    r"|\d{13,19}(?!\d))")
CARD_TAIL = re.compile(                         # expiry and code after the number
    r"[\s,;]*(?:exp(?:ires|iry|\.)?[\s:]*)?(?:\d{1,2}\s*[/\-]\s*\d{2,4})?"
    r"[\s,;]*(?:\(\s*\d{3,4}\s*\)"
    r"|(?:cvv2?|cvc2?|cid|csc|sec(?:urity)?\.?\s*code|code)?[\s:#]*\d{3,4}(?![\d/\-]))?", re.I)
CARD_CODE = re.compile(
    r"\b(?:cvv2?|cvc2?|cid|csc|sec(?:urity)?\.?\s*code)\b[\s:#]*\(?\d{3,4}\)?", re.I)
CARD_EXPIRY = re.compile(r"\bexp(?:ires|iry|\.)?[\s:]*\d{1,2}\s*[/\-]\s*\d{2,4}", re.I)
CARD_WORDS = re.compile(
    r"\b(card|cc|visa|amex|mastercard|mc|discover|cvv2?|cvc2?|cid|sec(?:urity)? code|exp)\b", re.I)
OTHER_NUMBER = re.compile(r"\b(po|p\.o\.|tracking|track|ups|fedex|invoice|acct|account)\b[^\d]*$", re.I)


def is_card(digits, text, start):
    """Right prefix for a card and a good check digit, or called a card in words.

    The tracking and purchase order numbers in the notes are also 16 digits. One
    of them even passes the check digit, so the prefix has to be right as well.
    """
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch) * (1 + i % 2)
        total += n - 9 if n > 9 else n
    n, good = len(digits), total % 10 == 0
    two, four = int(digits[:2]), int(digits[:4])
    brand = ((digits[0] == "4" and n in (13, 16, 19))
             or (n == 16 and (51 <= two <= 55 or 2221 <= four <= 2720))
             or (n == 15 and two in (34, 37))
             or (n == 14 and two in (30, 36, 38, 39))
             or (n >= 16 and (two in (60, 62, 64, 65) or two == 35)))
    if good and brand:
        return True
    return bool(CARD_WORDS.search(text)) and not OTHER_NUMBER.search(text[:start])


def strip_cards(text):
    """Take out card numbers with their expiry and security code. Keep the rest."""
    out, at, found = [], 0, 0
    for m in CARD.finditer(text):
        if m.start() < at or not is_card(re.sub(r"\D", "", m.group()), text, m.start()):
            continue
        tail = CARD_TAIL.match(text, m.end())
        out += [text[at:m.start()], NO_CARD]
        at = tail.end() if tail and tail.group().strip() else m.end()
        found += 1
    if not found:
        return text, 0
    text = "".join(out) + text[at:]
    text = CARD_EXPIRY.sub("", CARD_CODE.sub("", text))
    return re.sub(r"[ \t]{2,}", " ", text).strip(), found


# ----------------------------------------------------------------- names, codes

NAME_ENDINGS = {"llc", "inc", "co", "corp", "ltd", "company", "incorporated",
                "corporation", "limited", "lp", "llp", "pllc", "the"}


def name_key(company):
    """Same key for 'Nuñez Foundation', 'NUNEZ FOUNDATION ' and 'Nunez Foundation, Inc.'"""
    text = unicodedata.normalize("NFKD", company)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = re.sub(r"[.'’]", "", text.replace("&", " and "))
    words = re.sub(r"[^a-z0-9]+", " ", text).split()
    return " ".join(w for w in words if w not in NAME_ENDINGS) or " ".join(words)


def names_close(a, b):
    short, long = sorted((a, b), key=len)
    return long.startswith(short) or SequenceMatcher(None, a, b).ratio() >= 0.8


def unmangle(code, known):
    """Excel turns DEC-8 into 8-Dec and saves it that way. Turn it back."""
    code = code.strip().upper()
    if code in known:
        return code
    guesses = []
    m = re.fullmatch(r"(\d{1,2})-([A-Z]{3})(?:-\d{2,4})?", code)
    if m:
        guesses.append(f"{m[2]}-{int(m[1])}")
    m = re.fullmatch(r"([A-Z]{3})-0?(\d{1,2})", code)
    if m:
        guesses.append(f"{m[1]}-{int(m[2])}")
    d = day(code)
    if d:
        guesses.append(f"{d:%b}-{d.day}".upper())
    hits = [g for g in guesses if g in known]
    return hits[0] if hits else None


# ------------------------------------------------------------------ the loader

class Loader:
    def __init__(self, con, files):
        self.con, self.files = con, files
        self.issues = []
        self.counts = {}
        self.offsets = defaultdict(list)
        for tz, local_from, minutes in con.execute(
                "SELECT tz, local_from, offset_min FROM tz_offset ORDER BY tz, utc_from"):
            self.offsets[tz].append((local_from, minutes))

    def issue(self, action, reason, source, record, detail="", check=False):
        self.issues.append((int(check), action, reason, source, str(record), str(detail)))

    def vegas_to_utc(self, moment):
        text = moment.strftime("%Y-%m-%d %H:%M")
        minutes = [m for start, m in self.offsets[PACIFIC] if start <= text][-1]
        return (moment - timedelta(minutes=minutes)).strftime("%Y-%m-%d %H:%M:%S")

    def insert(self, table, **row):
        names = ", ".join(row)
        marks = ", ".join(":" + k for k in row)
        return self.con.execute(f"INSERT INTO {table} ({names}) VALUES ({marks})", row).lastrowid

    def clean_notes(self):
        """First of all, so that no card number gets any further than this."""
        for name, column, key in (("orders.csv", "notes", "order_no"),
                                  ("order_lines.csv", "line_note", "line_id"),
                                  ("customers.csv", "notes", "cust_no"),
                                  ("venues.csv", "notes", "venue_id"),
                                  ("stock_log.csv", "note", "ref")):
            for row in self.files[name]:
                row[column], found = strip_cards(row[column].strip())
                if found:
                    self.issue("changed", "card number taken out of the notes", name, row[key],
                               f"order {row['order_no']}" if name == "order_lines.csv" else "")

    # -- catalog and stock

    def placeholder(self, sku, source, record):
        self.insert("item", sku=sku, name=f"NOT IN items.csv: {sku}", category="Linens",
                    kind="item", active=0, rate_cents=0, counted_qty=0, count_date="2000-01-01")
        self.kinds[sku] = "item"
        self.issue("kept, look at", "item number is not in items.csv; added with none in stock",
                   source, record, sku, check=True)

    def items(self):
        self.kinds = {}
        known = {c for c, in self.con.execute("SELECT category FROM category")}
        for row in self.files["items.csv"]:
            sku, category = row["sku"].strip().upper(), row["category"].strip()
            kind = KIND.get(row["type"].strip().upper())
            rate = cents(row["rate"])
            if not sku or sku in self.kinds:
                self.issue("left out", "item number is blank or already used", "items.csv",
                           f"row {row['_n']}", sku, check=True)
                continue
            if kind is None:
                kind = "item"
                self.issue("changed", "item type not known; loaded as a rental piece",
                           "items.csv", sku, row["type"], check=True)
            if rate is None or rate < 0:
                rate = 0
                self.issue("changed", "item rate cannot be read; loaded as 0", "items.csv", sku,
                           row["rate"], check=True)
            if category not in known:
                known.add(category)
                self.insert("category", category=category, turn_hours=UNKNOWN_TURN_HOURS)
                self.issue("kept, look at", f"category has no turn time in the stock rules; "
                           f"using {UNKNOWN_TURN_HOURS} hours", "items.csv", sku, category, check=True)
            counted, counted_on = None, None
            if kind == "item":
                counted, counted_on = whole(row["counted"]), day(row["count_date"])
                if counted is None or counted < 0 or counted_on is None:
                    self.issue("changed", "count or count date cannot be read; loaded with none in stock",
                               "items.csv", sku, f"{row['counted']} on {row['count_date']}", check=True)
                    counted, counted_on = 0, counted_on or date.today()
            self.insert("item", sku=sku, name=row["description"].strip(), category=category,
                        kind=kind, active=int(row["active"].strip().upper() != "N"),
                        rate_cents=rate, counted_qty=counted,
                        count_date=counted_on and counted_on.isoformat())
            self.kinds[sku] = kind

    def sku(self, text, source, record):
        """The item number, put right if Excel changed it. None if not known."""
        sku = unmangle(text, self.kinds)
        if sku and sku != text.strip().upper():
            self.issue("changed", "item number that Excel had turned into a date", source, record,
                       f"{text.strip()} -> {sku}")
        return sku

    def kit_parts(self):
        periods = defaultdict(list)
        for row in self.files["kit_components.csv"]:
            where = f"row {row['_n']}"
            kit = self.sku(row["kit"], "kit_components.csv", where)
            part = self.sku(row["part"], "kit_components.csv", where)
            qty, start = whole(row["qty"]), day(row["from"])
            end = day(row["to"]) if row["to"].strip() else date(9999, 12, 31)
            if part is None and row["part"].strip():
                part = row["part"].strip().upper()      # none in stock, so the kit is not offered
                self.placeholder(part, "kit_components.csv", where)
            problem = ("kit is not in items.csv" if self.kinds.get(kit) != "kit" else
                       "part is blank, the kit itself or a service"
                       if part in (None, kit) or self.kinds[part] == "service" else
                       "quantity cannot be read" if not qty or qty < 0 else
                       "dates cannot be read" if not start or not end or end < start else
                       "overlaps another row for the same part"
                       if any(start <= e and s <= end for s, e in periods[kit, part]) else None)
            if problem:
                self.issue("set aside", f"kit part: {problem}", "kit_components.csv", where,
                           " ".join(row[k] for k in ("kit", "part", "qty", "from", "to")), check=True)
                continue
            periods[kit, part].append((start, end))
            self.insert("kit_component", kit_sku=kit, part_sku=part, qty=qty,
                        from_date=start.isoformat(), to_date=end.isoformat())

    def stock_log(self):
        seen, refs = set(), set()
        today = date.today()
        for row in self.files["stock_log.csv"]:
            where = row["ref"].strip() or f"row {row['_n']}"
            as_text = " ".join(row[k].strip() for k in ("date", "sku", "what", "qty", "back", "note"))
            same = (where, as_text)
            if same in seen:
                self.issue("left out", "stock log row repeated exactly", "stock_log.csv", where, as_text)
                continue
            seen.add(same)
            if where in refs:
                self.issue("kept, look at", "two different stock log rows with one reference",
                           "stock_log.csv", where, as_text, check=True)
            refs.add(where)
            sku = self.sku(row["sku"], "stock_log.csv", where)
            logged, qty = day(row["date"]), whole(row["qty"])
            kind = " ".join(row["what"].upper().replace("_", " ").split()).replace("WRITE OFF", "WRITE-OFF")
            back = day(row["back"]) if row["back"].strip() else None
            problem = ("item is not a rental piece we know" if self.kinds.get(sku) != "item" else
                       "kind of entry not known"
                       if kind not in ("RECEIVED", "WRITE-OFF", "SOLD", "REPAIR", "ON ORDER") else
                       "date cannot be read" if logged is None else
                       "quantity cannot be read" if not qty or qty < 0 else
                       "received on a day that has not come yet"
                       if kind == "RECEIVED" and logged > today else None)
            if problem:
                self.issue("set aside", f"stock log: {problem}", "stock_log.csv", where, as_text, check=True)
                continue
            if row["back"].strip() and (back is None or back < logged or kind != "REPAIR"):
                self.issue("changed", "back date cannot be right; loaded with no date back",
                           "stock_log.csv", where, as_text, check=kind == "REPAIR")
                back = None
            self.insert("stock_log", ref=where, log_date=logged.isoformat(), sku=sku, kind=kind,
                        qty=qty, back_date=back and back.isoformat(), note=row["note"].strip())

    # -- venues and customers

    def venues(self):
        self.venue_ids = set()
        for row in self.files["venues.csv"]:
            number, state = whole(row["venue_id"]), row["st"].strip().upper()
            if number is None or number in self.venue_ids:
                self.issue("left out", "venue number is blank or already used", "venues.csv",
                           f"row {row['_n']}", row["venue"], check=True)
                continue
            tz = STATE_TZ.get(state)
            if "wendover" in row["city"].lower():
                tz = MOUNTAIN
            if tz is None:
                tz = PACIFIC
                self.issue("changed", "time zone not known for the state; loaded as Las Vegas time",
                           "venues.csv", number, row["st"], check=True)
            drive = whole(row["drive_min"])
            if drive is None or drive < 0:
                drive = self.longest_drive()
                self.issue("changed", f"drive time cannot be read; using the longest, {drive} minutes",
                           "venues.csv", number, row["drive_min"], check=True)
            self.insert("venue", venue_id=number, name=row["venue"].strip(), street=row["street"].strip(),
                        city=row["city"].strip(), state=state, zip=row["zip"].strip(), tz=tz,
                        drive_min=drive, notes=row["notes"])
            self.venue_ids.add(number)

    def longest_drive(self):
        return max((whole(r["drive_min"]) or 0 for r in self.files["venues.csv"]), default=0)

    def customers(self):
        """One login per email. One account per company, under its lowest number."""
        people, seen = defaultdict(list), {}
        for row in self.files["customers.csv"]:
            number = whole(row["cust_no"])
            if number is None or number in seen:
                self.issue("set aside", "customer number is blank or already used", "customers.csv",

… (the rest is in the original file)
```

## queries/account\_orders.sql

[Open the file](output/queries/account_orders.sql) · SQL code, 1 KB

```
-- Orders for every company this person books for.
SELECT o.order_no, a.company, o.status, o.deliver_local, o.pickup_local, t.total_cents
FROM login g
JOIN account a     ON a.login_id = g.login_id
JOIN orders o      ON o.cust_no = a.cust_no
JOIN order_total t ON t.order_no = o.order_no
WHERE g.email = lower(trim(:email))
ORDER BY o.deliver_local DESC, o.order_no DESC;
```

## queries/add\_line.sql

[Open the file](output/queries/add_line.sql) · SQL code, 1 KB

```
-- Today's rate times the quantity. Fails if a job that holds stock would go short.
INSERT INTO order_line (order_no, sku, qty, rate_cents, priced_qty, priced_total_cents)
VALUES (:order_no, :sku, :qty,
        (SELECT rate_cents FROM item WHERE sku = :sku),
        :qty,
        :qty * (SELECT rate_cents FROM item WHERE sku = :sku))
RETURNING line_id;
```

## queries/catalog\_availability.sql

[Open the file](output/queries/catalog_availability.sql) · SQL code, 3 KB

```
-- What we could hand over and leave alone for the whole time a new job needs it.
-- One row for every active item and kit. Kits are packed as they are today.
-- No rows come back if the venue or the dates cannot be read.
WITH
job AS MATERIALIZED (
    SELECT datetime(:as_of_utc) AS as_of,
           date(:as_of_utc, (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = 'America/Los_Angeles' AND z.utc_from <= datetime(:as_of_utc)
               ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS today,
           datetime(:deliver_local, (-v.drive_min - 120 - (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = v.tz AND z.local_from <= :deliver_local
               ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS load_utc,
           datetime(:pickup_local, (v.drive_min - (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = v.tz AND z.local_from_late <= :pickup_local
               ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS back_utc
    FROM venue v
    WHERE v.venue_id = :venue_id
      AND datetime(:as_of_utc) IS NOT NULL
      AND :deliver_local = strftime('%Y-%m-%d %H:%M', :deliver_local)
      AND :pickup_local  = strftime('%Y-%m-%d %H:%M', :pickup_local)
      AND :pickup_local > :deliver_local),
need AS MATERIALIZED (
    SELECT i.sku, h.qty AS owned, j.load_utc AS off_utc,
           datetime(j.back_utc, c.turn_hours || ' hours') AS ready_utc
    FROM job j
    CROSS JOIN item i
    JOIN category c ON c.category = i.category
    JOIN on_hand h  ON h.sku = i.sku
    WHERE i.kind = 'item'),
used AS MATERIALIZED (
    SELECT u.sku, u.qty, max(u.off_utc, n.off_utc) AS off_utc, u.ready_utc,
           n.ready_utc AS need_until
    FROM need n
    JOIN in_use u ON u.sku = n.sku AND u.ready_utc > n.off_utc AND u.off_utc < n.ready_utc
    WHERE u.until_utc IS NULL OR u.until_utc > (SELECT as_of FROM job)),
moment AS (
    SELECT sku, at_utc, sum(delta) AS delta
    FROM (SELECT sku, off_utc AS at_utc, qty AS delta FROM used
          UNION ALL
          SELECT sku, ready_utc, -qty FROM used WHERE ready_utc < need_until)
    GROUP BY sku, at_utc),
peak AS (
    SELECT sku, max(level) AS qty
    FROM (SELECT sku, sum(delta) OVER (PARTITION BY sku ORDER BY at_utc) AS level
          FROM moment)
    GROUP BY sku),
free AS MATERIALIZED (
    SELECT n.sku, max(0, n.owned - coalesce(p.qty, 0)) AS qty
    FROM need n LEFT JOIN peak p ON p.sku = n.sku),
packed AS (
    SELECT k.kit_sku, k.part_sku, sum(k.qty) AS qty
    FROM kit_part k, job j
    WHERE j.today BETWEEN k.from_date AND k.to_date
    GROUP BY k.kit_sku, k.part_sku)
SELECT i.sku, i.name, i.category, i.kind,
       CASE i.kind
           WHEN 'item' THEN f.qty
           ELSE coalesce((SELECT min(pf.qty / p.qty)
                          FROM packed p JOIN free pf ON pf.sku = p.part_sku
                          WHERE p.kit_sku = i.sku), 0)
       END AS available,
       i.rate_cents
FROM job j
CROSS JOIN item i
LEFT JOIN free f ON f.sku = i.sku
WHERE i.active = 1 AND i.kind IN ('item', 'kit')
ORDER BY i.sku;
```

## queries/change\_dates.sql

[Open the file](output/queries/change_dates.sql) · SQL code, 1 KB

```
UPDATE orders
SET deliver_local = :deliver_local, pickup_local = :pickup_local
WHERE order_no = :order_no;
```

## queries/create\_order.sql

[Open the file](output/queries/create_order.sql) · SQL code, 1 KB

```
-- A customer number that was merged goes to the account it is part of now.
INSERT INTO orders (cust_no, venue_id, status, deliver_local, pickup_local, created_utc)
VALUES (coalesce((SELECT account_no FROM old_customer WHERE cust_no = :cust_no), :cust_no),
        :venue_id, 'quote', :deliver_local, :pickup_local, datetime(:created_utc))
RETURNING order_no;
```

## queries/log\_repair.sql

[Open the file](output/queries/log_repair.sql) · SQL code, 1 KB

```
-- Never refused for want of stock. If it leaves a job short, oversold.sql shows it.
INSERT INTO stock_log (log_date, sku, kind, qty, back_date)
VALUES (:out_date, :sku, 'REPAIR', :qty, :back_date);
```

## queries/login\_lookup.sql

[Open the file](output/queries/login_lookup.sql) · SQL code, 1 KB

```
SELECT login_id, email, password_hash, login_state, mail_ok
FROM login
WHERE email = lower(trim(:email));
```

## queries/open\_value\_by\_month.sql

[Open the file](output/queries/open_value_by_month.sql) · SQL code, 1 KB

```
-- Out, confirmed and on hold, by the month of the delivery at the venue.
-- Holds past their time are left out, the same as report 14.
SELECT substr(o.deliver_local, 1, 7) AS month,
       count(*) AS orders,
       sum(t.total_cents) AS total_cents
FROM orders o
JOIN order_total t ON t.order_no = o.order_no
WHERE o.status IN ('out', 'confirmed')
   OR (o.status = 'hold' AND o.hold_until_utc > datetime(:as_of_utc))
GROUP BY month
ORDER BY month;
```

## queries/order\_detail.sql

[Open the file](output/queries/order_detail.sql) · SQL code, 1 KB

```
-- Every line on the order. A line that was taken off is still here with qty 0.
SELECT l.line_id, l.sku, i.name, l.qty, l.rate_cents, l.line_total_cents
FROM order_line l
JOIN item i ON i.sku = l.sku
WHERE l.order_no = :order_no
ORDER BY l.line_id;
```

## queries/oversold.sql

[Open the file](output/queries/oversold.sql) · SQL code, 2 KB

```
-- Every unbroken stretch, from :as_of_utc on, in which more of an item is
-- promised than we can send. A stretch already under way starts at :as_of_utc.
-- short_to_utc is NULL only if the shortage has no end (repairs with no date back).
WITH
used AS MATERIALIZED (
    SELECT sku, order_no, qty, max(off_utc, datetime(:as_of_utc)) AS off_utc, ready_utc
    FROM in_use
    WHERE ready_utc > datetime(:as_of_utc)
      AND (until_utc IS NULL OR until_utc > datetime(:as_of_utc))),
moment AS (
    SELECT sku, at_utc, sum(delta) AS delta
    FROM (SELECT sku, off_utc AS at_utc, qty AS delta FROM used
          UNION ALL
          SELECT sku, ready_utc, -qty FROM used)
    GROUP BY sku, at_utc),
level AS (
    SELECT sku, at_utc,
           sum(delta) OVER (PARTITION BY sku ORDER BY at_utc) AS qty,
           lead(at_utc) OVER (PARTITION BY sku ORDER BY at_utc) AS next_utc
    FROM moment),
short AS (
    SELECT l.sku, l.at_utc, l.next_utc, l.qty - h.qty AS qty,
           lag(l.next_utc) OVER (PARTITION BY l.sku ORDER BY l.at_utc) AS prev_end
    FROM level l JOIN on_hand h ON h.sku = l.sku
    WHERE l.qty > h.qty AND l.next_utc IS NOT NULL),
numbered AS (
    SELECT *, sum(prev_end IS NULL OR prev_end <> at_utc)
              OVER (PARTITION BY sku ORDER BY at_utc) AS stretch
    FROM short),
stretch AS (
    SELECT sku, min(at_utc) AS from_utc, max(next_utc) AS to_utc, max(qty) AS qty
    FROM numbered
    GROUP BY sku, stretch)
SELECT s.sku,
       strftime('%Y-%m-%d %H:%M', s.from_utc) AS short_from_utc,
       CASE WHEN s.to_utc < '9999' THEN strftime('%Y-%m-%d %H:%M', s.to_utc) END
           AS short_to_utc,
       s.qty AS short_qty,
       coalesce((SELECT group_concat(order_no)
                 FROM (SELECT DISTINCT u.order_no FROM used u
                       WHERE u.sku = s.sku AND u.order_no IS NOT NULL
                         AND u.off_utc < s.to_utc AND u.ready_utc > s.from_utc
                       ORDER BY u.order_no)), '') AS order_nos
FROM stretch s
ORDER BY s.from_utc, s.sku;
```

## queries/set\_line\_qty.sql

[Open the file](output/queries/set_line_qty.sql) · SQL code, 1 KB

```
-- The line total follows by itself, in proportion to the price first agreed.
UPDATE order_line SET qty = :qty WHERE line_id = :line_id;
```

## queries/set\_status.sql

[Open the file](output/queries/set_status.sql) · SQL code, 1 KB

```
UPDATE orders
SET status = :status,
    hold_until_utc = CASE WHEN :status = 'hold' THEN datetime(:hold_until_utc) END
WHERE order_no = :order_no;
```

## schema.sql

[Open the file](output/schema.sql) · SQL code, 27 KB

```
-- Calico Basin Event Rentals: order site database. SQLite 3.45, no extensions.
--
-- Conventions
--   Money is whole cents. *_utc is 'YYYY-MM-DD HH:MM:SS' in UTC. *_local is the
--   clock at the venue, 'YYYY-MM-DD HH:MM'. *_date is a Las Vegas calendar date.
--   Every period is half open: a piece ready at 14:00 can start loading at 14:00.
--
-- The stock rules (revision 6) are enforced by the triggers at the end of this
-- file, not by the pages. They raise sqlite3.IntegrityError.
--
-- The site's connection does not turn foreign keys on, so the triggers also
-- check the references that a page can get wrong.

PRAGMA foreign_keys = OFF;


-- ---------------------------------------------------------------- time zones
-- SQLite has no time zone data of its own. One row per change of offset.
-- To read a venue clock: take the last row with local_from <= the clock time.
--   A time that is skipped in March is read with the winter offset.
--   A time that happens twice in November is read as the first one for a
--   delivery and the second one for a pickup (local_from_late), so that the
--   pieces are never promised an hour too early.
CREATE TABLE tz_offset (
    tz              TEXT    NOT NULL,
    utc_from        TEXT    NOT NULL,
    local_from      TEXT    NOT NULL,
    local_from_late TEXT    NOT NULL,
    offset_min      INTEGER NOT NULL,
    PRIMARY KEY (tz, utc_from)
) STRICT, WITHOUT ROWID;

-- US rule since 2007: second Sunday in March to first Sunday in November, at
-- 02:00. Arizona does not change. If the law changes, change these rows.
INSERT INTO tz_offset
WITH RECURSIVE
    zone(tz, winter, changes) AS (
        VALUES ('America/Los_Angeles', -480, 1),
               ('America/Denver',      -420, 1),
               ('America/Phoenix',     -420, 0)),
    yr(y) AS (SELECT 2015 UNION ALL SELECT y + 1 FROM yr WHERE y < 2060),
    sunday(mar, nov) AS (
        SELECT date(y || '-03-01', 'weekday 0', '+7 days'),
               date(y || '-11-01', 'weekday 0')
        FROM yr)
SELECT tz, '0000-01-01 00:00:00', '0000-01-01 00:00', '0000-01-01 00:00', winter
FROM zone
UNION ALL
SELECT tz, datetime(mar || ' 02:00', (-winter) || ' minutes'),
       mar || ' 03:00', mar || ' 03:00', winter + 60
FROM zone, sunday WHERE changes
UNION ALL
SELECT tz, datetime(nov || ' 02:00', (-winter - 60) || ' minutes'),
       nov || ' 02:00', nov || ' 01:00', winter
FROM zone, sunday WHERE changes;


-- ------------------------------------------------------------ catalog, stock
CREATE TABLE category (
    category   TEXT PRIMARY KEY,
    turn_hours INTEGER NOT NULL CHECK (turn_hours >= 0)
) STRICT;

INSERT INTO category VALUES            -- stock rules, section 1
    ('Chairs', 4), ('Tables', 4), ('Bars', 4),
    ('Lighting', 6), ('Climate', 6),
    ('Lounge', 8),
    ('Staging', 12), ('Dance Floor', 12),
    ('China & Glass', 24), ('Tents', 24), ('Drape', 24),
    ('Linens', 48),
    ('Services', 0);

CREATE TABLE item (
    sku         TEXT PRIMARY KEY,
    name        TEXT    NOT NULL,
    category    TEXT    NOT NULL REFERENCES category,
    kind        TEXT    NOT NULL CHECK (kind IN ('item', 'kit', 'service')),
    active      INTEGER NOT NULL CHECK (active IN (0, 1)),
    rate_cents  INTEGER NOT NULL CHECK (rate_cents >= 0),
    counted_qty INTEGER CHECK (counted_qty >= 0),
    count_date  TEXT    CHECK (count_date IS date(count_date)),
    CHECK ((kind = 'item') = (counted_qty IS NOT NULL)),
    CHECK ((kind = 'item') = (count_date IS NOT NULL))
) STRICT;

-- What is packed in a kit, and from when until when (both days included).
-- A repack closes the old row and adds a new one. Do not overwrite.
CREATE TABLE kit_component (
    kit_sku   TEXT    NOT NULL REFERENCES item,
    part_sku  TEXT    NOT NULL REFERENCES item,
    qty       INTEGER NOT NULL CHECK (qty > 0),
    from_date TEXT    NOT NULL CHECK (from_date IS date(from_date)),
    to_date   TEXT    NOT NULL DEFAULT '9999-12-31' CHECK (to_date IS date(to_date)),
    PRIMARY KEY (kit_sku, part_sku, from_date),
    CHECK (to_date >= from_date),
    CHECK (kit_sku <> part_sku)
) STRICT, WITHOUT ROWID;

-- The shop's log. ON ORDER is kept for reference and never counts as stock.
CREATE TABLE stock_log (
    log_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    ref       TEXT,                    -- SL- number from the shop's sheet
    log_date  TEXT    NOT NULL CHECK (log_date IS date(log_date)),
    sku       TEXT    NOT NULL REFERENCES item,
    kind      TEXT    NOT NULL CHECK (kind IN
                  ('RECEIVED', 'WRITE-OFF', 'SOLD', 'REPAIR', 'ON ORDER')),
    qty       INTEGER NOT NULL CHECK (qty > 0),
    back_date TEXT    CHECK (back_date IS date(back_date)),  -- NULL: not back
    note      TEXT    NOT NULL DEFAULT '',
    CHECK (back_date IS NULL OR kind = 'REPAIR'),
    CHECK (back_date IS NULL OR back_date >= log_date)
) STRICT;
CREATE INDEX stock_log_sku ON stock_log (sku, kind);


-- --------------------------------------------------------- venues, customers
CREATE TABLE venue (
    venue_id  INTEGER PRIMARY KEY,
    name      TEXT    NOT NULL,
    street    TEXT    NOT NULL DEFAULT '',
    city      TEXT    NOT NULL DEFAULT '',
    state     TEXT    NOT NULL DEFAULT '',
    zip       TEXT    NOT NULL DEFAULT '',
    tz        TEXT    NOT NULL CHECK (tz IN
                  ('America/Los_Angeles', 'America/Denver', 'America/Phoenix')),
    drive_min INTEGER NOT NULL CHECK (drive_min >= 0),       -- one way
    notes     TEXT    NOT NULL DEFAULT ''
) STRICT;

-- A login is a person. One per email, whatever the capitals.
-- Passwords are argon2id only. The old MD5 values were not brought over, so
-- every login starts as 'reset' with no password.
CREATE TABLE login (
    login_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    email         TEXT    NOT NULL UNIQUE
                  CHECK (email = lower(trim(email)) AND email LIKE '%_@_%'),
    password_hash TEXT    CHECK (password_hash LIKE '$argon2id$%'),
    login_state   TEXT    NOT NULL DEFAULT 'reset'
                  CHECK (login_state IN ('active', 'reset', 'locked')),
    mail_ok       INTEGER NOT NULL DEFAULT 0 CHECK (mail_ok IN (0, 1)),
    CHECK (login_state <> 'active' OR password_hash IS NOT NULL)
) STRICT;

-- An account is a company we bill. Several accounts can share one login.
CREATE TABLE account (
    cust_no       INTEGER PRIMARY KEY AUTOINCREMENT,
    login_id      INTEGER REFERENCES login,
    company       TEXT NOT NULL,
    phone         TEXT NOT NULL DEFAULT '',
    terms         TEXT NOT NULL,
    tax_exempt_no TEXT,
    notes         TEXT NOT NULL DEFAULT ''
) STRICT;
CREATE INDEX account_login ON account (login_id);

-- Every customer number the old system ever gave out, as it was signed up, and
-- the account it belongs to now. Look here when paperwork quotes an old number.
CREATE TABLE old_customer (
    cust_no       INTEGER PRIMARY KEY,
    account_no    INTEGER NOT NULL REFERENCES account (cust_no),
    company       TEXT NOT NULL,
    email         TEXT NOT NULL,
    phone         TEXT NOT NULL,
    terms         TEXT NOT NULL,
    tax_exempt_no TEXT NOT NULL,
    mail_ok       TEXT NOT NULL,
    notes         TEXT NOT NULL
) STRICT;
CREATE INDEX old_customer_account ON old_customer (account_no);


-- -------------------------------------------------------------------- orders
CREATE TABLE orders (
    order_no       INTEGER PRIMARY KEY AUTOINCREMENT,
    cust_no        INTEGER NOT NULL REFERENCES account,
    venue_id       INTEGER NOT NULL REFERENCES venue,
    status         TEXT    NOT NULL DEFAULT 'quote' CHECK (status IN
                     ('quote', 'hold', 'confirmed', 'out', 'returned', 'cancelled')),
    hold_until_utc TEXT    CHECK (hold_until_utc IS datetime(hold_until_utc)),
    deliver_local  TEXT    NOT NULL
                     CHECK (deliver_local IS strftime('%Y-%m-%d %H:%M', deliver_local)),
    pickup_local   TEXT    NOT NULL
                     CHECK (pickup_local IS strftime('%Y-%m-%d %H:%M', pickup_local)),
    created_utc    TEXT    NOT NULL           -- when the job was first entered
                     CHECK (created_utc IS datetime(created_utc)),
    discount_cents INTEGER NOT NULL DEFAULT 0,
    delivery_cents INTEGER NOT NULL DEFAULT 0,
    tax_cents      INTEGER NOT NULL DEFAULT 0,
    -- Only the loader uses this: the difference, if any, between the total the
    -- old system billed and what its lines add up to. Normally 0.
    adjust_cents   INTEGER NOT NULL DEFAULT 0,
    notes          TEXT    NOT NULL DEFAULT '',
    old_version    TEXT    NOT NULL DEFAULT '', -- letter this job came from
    CHECK (pickup_local > deliver_local),
    CHECK ((status = 'hold') = (hold_until_utc IS NOT NULL))
) STRICT;
CREATE INDEX orders_cust   ON orders (cust_no, deliver_local);
CREATE INDEX orders_status ON orders (status, deliver_local);

-- The price agreed for a line is priced_total_cents for priced_qty pieces. The
-- total is always worked out from those two, so changing a quantity and
-- changing it back gives the same cents, and 0 can be undone.
CREATE TABLE order_line (
    line_id            INTEGER PRIMARY KEY AUTOINCREMENT,
    order_no           INTEGER NOT NULL REFERENCES orders,
    sku                TEXT    NOT NULL REFERENCES item,
    qty                INTEGER NOT NULL CHECK (qty >= 0),
    rate_cents         INTEGER NOT NULL CHECK (rate_cents >= 0),
    priced_qty         INTEGER NOT NULL CHECK (priced_qty >= 0),
    priced_total_cents INTEGER NOT NULL CHECK (priced_total_cents >= 0),
    line_total_cents   INTEGER NOT NULL GENERATED ALWAYS AS (
        CASE WHEN priced_qty = 0 THEN qty * rate_cents
             ELSE (2 * priced_total_cents * qty + priced_qty) / (2 * priced_qty)
        END) STORED,
    note               TEXT    NOT NULL DEFAULT ''
) STRICT;
CREATE INDEX order_line_order ON order_line (order_no);

-- Everything that takes pieces off the shelf, piece by piece, and for how long:
-- order lines and repairs. Kits are opened into their parts as packed on the
-- day the job was first entered. Written by triggers only. shelf_check is empty
-- when it is right.
CREATE TABLE off_shelf (
    line_id   INTEGER REFERENCES order_line,            -- an order line
    log_id    INTEGER UNIQUE REFERENCES stock_log,      -- or a repair
    order_no  INTEGER REFERENCES orders,
    sku       TEXT    NOT NULL REFERENCES item,
    each_qty  INTEGER NOT NULL CHECK (each_qty > 0),    -- pieces per unit
    qty       INTEGER NOT NULL CHECK (qty >= 0),        -- each_qty x line qty
    off_utc   TEXT    NOT NULL,                         -- loading starts
    ready_utc TEXT    NOT NULL,                         -- turn time is over
    UNIQUE (line_id, sku),
    CHECK ((line_id IS NULL) <> (log_id IS NULL)),
    CHECK ((line_id IS NULL) = (order_no IS NULL))
) STRICT;
CREATE INDEX off_shelf_sku   ON off_shelf (sku, ready_utc);
CREATE INDEX off_shelf_order ON off_shelf (order_no);
CREATE INDEX off_shelf_ready ON off_shelf (ready_utc);

-- Every change made after the job was entered. The old system kept a copy of
-- the whole order for this.
CREATE TABLE order_change (
    change_id  INTEGER PRIMARY KEY AUTOINCREMENT,
    at_utc     TEXT    NOT NULL DEFAULT (datetime('now')),
    order_no   INTEGER NOT NULL,
    line_id    INTEGER,
    what       TEXT    NOT NULL,
    old_value  TEXT,
    new_value  TEXT
) STRICT;
CREATE INDEX order_change_order ON order_change (order_no);


-- ------------------------------------------------- history from the old system
-- Every version of every order, and every line, as exported. Card numbers are
-- taken out of the notes. fate says what became of each row.
CREATE TABLE old_order (
    old_order_no TEXT PRIMARY KEY,              -- with the letter
    order_no     INTEGER,
    version      TEXT NOT NULL,
    fate         TEXT NOT NULL,
    cust_no TEXT, venue_id TEXT, status TEXT, created TEXT, hold_until TEXT,
    deliver TEXT, pickup TEXT, bill_days TEXT, subtotal TEXT, discount TEXT,
    delivery_fee TEXT, tax TEXT, total TEXT, notes TEXT
) STRICT;
CREATE INDEX old_order_no ON old_order (order_no);

CREATE TABLE old_order_line (
    old_row      INTEGER PRIMARY KEY,           -- row in order_lines.csv
    line_id      TEXT,
    old_order_no TEXT,
    fate         TEXT NOT NULL,
    sku TEXT, qty TEXT, rate TEXT, line_total TEXT, line_note TEXT
) STRICT;
CREATE INDEX old_order_line_order ON old_order_line (old_order_no);

-- One row for each thing the loader changed, merged, set aside or left out.
CREATE TABLE load_issue (
    issue_id    INTEGER PRIMARY KEY,
    needs_check INTEGER NOT NULL CHECK (needs_check IN (0, 1)),
    action      TEXT NOT NULL CHECK (action IN
                    ('changed', 'merged', 'set aside', 'left out', 'kept, look at')),
    reason      TEXT NOT NULL,
    source_file TEXT NOT NULL,
    record      TEXT NOT NULL,
    detail      TEXT NOT NULL
) STRICT;


-- --------------------------------------------------------------------- views
CREATE VIEW clock AS SELECT datetime('now') AS now_utc;

-- Counted, plus what came in after the count, less what was written off or sold.
CREATE VIEW on_hand AS
SELECT i.sku,
       i.counted_qty + coalesce((
           SELECT sum(CASE g.kind WHEN 'RECEIVED' THEN g.qty ELSE -g.qty END)
           FROM stock_log g
           WHERE g.sku = i.sku
             AND g.kind IN ('RECEIVED', 'WRITE-OFF', 'SOLD')
             AND g.log_date > i.count_date), 0) AS qty
FROM item i
WHERE i.kind = 'item';

-- Kits opened all the way down, with the days each packing was good for.
CREATE VIEW kit_part AS
WITH RECURSIVE opened(kit_sku, part_sku, qty, from_date, to_date, depth) AS (
    SELECT kit_sku, part_sku, qty, from_date, to_date, 1 FROM kit_component
    UNION ALL
    SELECT o.kit_sku, c.part_sku, o.qty * c.qty,
           max(o.from_date, c.from_date), min(o.to_date, c.to_date), o.depth + 1
    FROM opened o
    JOIN kit_component c ON c.kit_sku = o.part_sku
    WHERE max(o.from_date, c.from_date) <= min(o.to_date, c.to_date)
      AND o.depth < 8)
SELECT o.kit_sku, o.part_sku, o.qty, o.from_date, o.to_date
FROM opened o
JOIN item i ON i.sku = o.part_sku AND i.kind = 'item';

-- Two hours to load, the drive out, the drive back. Turn time is added later
-- because it depends on the piece.
CREATE VIEW order_time AS
SELECT o.order_no,
       datetime(o.deliver_local, (-v.drive_min - 120 - (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = v.tz AND z.local_from <= o.deliver_local
           ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS load_utc,
       datetime(o.pickup_local, (v.drive_min - (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = v.tz AND z.local_from_late <= o.pickup_local
           ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS back_utc,
       date(o.created_utc, (
           SELECT z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.utc_from <= o.created_utc
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS entered_date
FROM orders o
JOIN venue v ON v.venue_id = o.venue_id;

-- What off_shelf should hold for a line.
CREATE VIEW line_need AS
WITH part(line_id, sku, each_qty) AS (
    SELECT l.line_id, l.sku, 1
    FROM order_line l JOIN item i ON i.sku = l.sku AND i.kind = 'item'
    UNION ALL
    SELECT l.line_id, k.part_sku, sum(k.qty)
    FROM order_line l
    JOIN order_time t ON t.order_no = l.order_no
    JOIN kit_part k   ON k.kit_sku = l.sku
                     AND t.entered_date BETWEEN k.from_date AND k.to_date
    GROUP BY l.line_id, k.part_sku)
SELECT p.line_id, p.sku, l.order_no, p.each_qty, p.each_qty * l.qty AS qty,
       t.load_utc AS off_utc,
       datetime(t.back_utc, c.turn_hours || ' hours') AS ready_utc
FROM part p
JOIN order_line l ON l.line_id = p.line_id
JOIN order_time t ON t.order_no = l.order_no
JOIN item i       ON i.sku = p.sku
JOIN category c   ON c.category = i.category;

-- What off_shelf should hold for a repair: from the start of the day the pieces
-- went out to the start of the day they come back. No date back means not back.
CREATE VIEW repair_need AS
SELECT g.log_id, g.sku, g.qty,
       datetime(g.log_date, (
           SELECT -z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.local_from <= g.log_date || ' 00:00'
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS off_utc,
       coalesce(datetime(g.back_date, (
           SELECT -z.offset_min FROM tz_offset z
           WHERE z.tz = 'America/Los_Angeles' AND z.local_from <= g.back_date || ' 00:00'
           ORDER BY z.utc_from DESC LIMIT 1) || ' minutes'), '9999-12-31 00:00:00') AS ready_utc
FROM stock_log g
WHERE g.kind = 'REPAIR';

CREATE VIEW shelf_check AS
WITH right_now AS (
    SELECT line_id, NULL AS log_id, order_no, sku, each_qty, qty, off_utc, ready_utc
    FROM line_need
    UNION ALL
    SELECT NULL, log_id, NULL, sku, 1, qty, off_utc, ready_utc FROM repair_need)
SELECT 'not in off_shelf' AS problem, *
FROM (SELECT * FROM right_now EXCEPT SELECT * FROM off_shelf)
UNION ALL
SELECT 'should not be in off_shelf', *
FROM (SELECT * FROM off_shelf EXCEPT SELECT * FROM right_now);

-- The part of off_shelf that counts. until_utc is set for holds only: a row
-- counts while until_utc IS NULL OR until_utc > the moment you ask about.
-- A returned job is still here because its turn time may not be over.
CREATE VIEW in_use AS
SELECT s.sku, s.qty, s.off_utc, s.ready_utc, s.order_no, o.hold_until_utc AS until_utc
FROM off_shelf s
LEFT JOIN orders o ON o.order_no = s.order_no
WHERE s.qty > 0
  AND (s.order_no IS NULL OR o.status IN ('confirmed', 'out', 'returned', 'hold'));

CREATE VIEW in_use_now AS
SELECT sku, qty, off_utc, ready_utc, order_no
FROM in_use
WHERE until_utc IS NULL OR until_utc > (SELECT now_utc FROM clock);

-- Jobs that hold stock at this moment (stock rules, section 3).
CREATE VIEW job_holding AS
SELECT order_no FROM orders
WHERE status IN ('confirmed', 'out', 'returned')
   OR (status = 'hold' AND hold_until_utc > (SELECT now_utc FROM clock));

CREATE VIEW order_total AS
SELECT o.order_no,
       coalesce((SELECT sum(l.line_total_cents) FROM order_line l
                 WHERE l.order_no = o.order_no), 0)
       - o.discount_cents + o.delivery_cents + o.tax_cents + o.adjust_cents
       AS total_cents
FROM orders o;


-- ------------------------------------------------------------ triggers: stock
-- Refuse anything that puts more off the shelf than we have, by any route.
-- Never refuse a change that gives pieces back or leaves the load the same.
-- Repairs and write-offs are never refused.

-- The one place where the rule is written. Nothing is stored here: putting a
-- row in asks "may this job have this many of this piece, from off_utc to
-- ready_utc?" and fails if not. old_off_utc to old_ready_utc is the time for
-- which the job already had at least that many. It is not asked about again,
-- even if it is short. The two are equal if the job had nothing.
CREATE VIEW stock_check AS
SELECT NULL AS order_no, NULL AS sku, NULL AS qty, NULL AS off_utc, NULL AS ready_utc,
       NULL AS old_off_utc, NULL AS old_ready_utc
WHERE 0;

-- The number in use only goes up when something leaves, so it is enough to look
-- at the moment this job starts to load, the moment its old time ends, and each
-- moment in between when another job or a repair leaves.
CREATE TRIGGER stock_checked INSTEAD OF INSERT ON stock_check
BEGIN
    SELECT RAISE(ABORT, 'not enough stock')
    FROM (SELECT NEW.off_utc AS at_utc
          UNION
          SELECT NEW.old_ready_utc
          UNION
          SELECT p.off_utc FROM in_use_now p
          WHERE p.sku = NEW.sku AND p.ready_utc > NEW.off_utc
            AND p.off_utc > NEW.off_utc AND p.off_utc < NEW.ready_utc
            AND p.order_no IS NOT NEW.order_no) m
    WHERE m.at_utc >= NEW.off_utc AND m.at_utc < NEW.ready_utc

… (the rest is in the original file)
```
