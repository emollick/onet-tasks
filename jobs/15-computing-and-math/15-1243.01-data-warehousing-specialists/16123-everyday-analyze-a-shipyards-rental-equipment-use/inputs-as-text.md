# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Blakeley\_areas\_and\_calendar.xlsx

[Open the file](inputs/Blakeley_areas_and_calendar.xlsx) · Excel workbook, 7 KB

**Sheet: Areas**

| Which job site goes with which area |   |   |   |
|---|---|---|---|
| Your job site no. | What your paperwork says | Our area | Note |
| 0318841-001 | Main Yard, now North Yard | North Yard | We quit saying Main Yard this spring. Same place. |
| 0318841-002 | South Yard | South Yard |   |
| 0318841-003 | Fab Shop Bay 4 | North Yard | Bay 4 is inside the north gate and Heather's crew runs both |
| 0318841-005 | Dry Dock | Dry Dock |   |
| 0318841-006 | Blast/Paint Bldg | Blast &amp; Paint |   |
| 0318841-007 | Canal St Laydown, now South Outfitting | South Yard | Counts as South Yard the whole time, old name or new |

**Sheet: Work calendar**

| Blakeley Marine work calendar, Feb to July 2026 |   |
|---|---|
| We work Monday through Saturday, all areas. Sundays are off. |   |
| Days we were closed | Why |
| 2026-02-16 | Mardi Gras |
| 2026-02-17 | Mardi Gras |
| 2026-04-03 | Good Friday |
| 2026-05-25 | Memorial Day |
| 2026-06-18 | Weather, sent everybody home at 6 am |
| 2026-07-03 | Fourth of July |
| 2026-07-04 | Fourth of July |
| Month | Working days |
| February | 22 |
| March | 26 |
| April | 25 |
| May | 25 |
| June | 25 |
| July | 25 |
| Total | 148 |
| A few people do come in on Sundays or closed days for hot jobs. Leave those out of the percent used. |   |

## Rental\_mart\_data\_notes.docx

[Open the file](inputs/Rental_mart_data_notes.docx) · Word document, 38 KB

Causeway Equipment Rental, Inc., Mobile, AL  
Kept by Vikram Miller, data warehouse. Revision 7, May 14, 2026

These notes go out with every customer-account extract. They cover the five tables we normally pull and the conventions we use in customer reporting, so that two people pulling the same numbers get the same answer. Amounts are US dollars before tax. Dates in the files are YYYY-MM-DD.

#### 1. Tables

##### dim_ship_to

One row per version of a job site (type 2). When a site is renamed, the old row is closed and a new row opens with a new key. SHIP_TO_NO stays the same for the life of the site.

| Column           | Meaning                                                               |
|------------------|-----------------------------------------------------------------------|
| SHIP_TO_KEY      | Surrogate key, joins to fact_rental_line                              |
| SHIP_TO_NO       | Customer number and site suffix, as printed on contracts and invoices |
| SHIP_TO_NAME     | Site name for this version                                            |
| EFF_FROM, EFF_TO | Dates this version was in force. 9999-12-31 is open                   |
| CURR_FLG         | Y on the current version                                              |
| SVC_BRANCH       | Branch that services the site                                         |

##### dim_equipment

One row per rental unit.

| Column                | Meaning                                                              |
|-----------------------|----------------------------------------------------------------------|
| EQUIP_KEY             | Surrogate key                                                        |
| UNIT_NO               | Number on the decal, which is what customers and drivers use         |
| CAT_CLASS, CLASS_DESC | Rental class. Units in the same class substitute for each other      |
| CATEGORY              | Roll-up of classes                                                   |
| MAKE, MODEL, MODEL_YR | Manufacturer details                                                 |
| METERED_FLG           | Y if the unit has an hour meter and a telematics device              |
| OWN_BRANCH            | Home branch: MOB Mobile, THE Theodore, PAS Pascagoula, PNS Pensacola |

##### fact_rental_line

One row per unit per contract line. If a unit is swapped, the replacement gets its own row on the same contract line with the next EXCH_SEQ.

| Column                        | Meaning                                                                                                    |
|-------------------------------|------------------------------------------------------------------------------------------------------------|
| CONTRACT_NO, LINE_NO          | Contract line. This is the level we bill at                                                                |
| EXCH_SEQ                      | 0 for the first unit on the line, 1 for its replacement, and so on                                         |
| SHIP_TO_KEY                   | Site version in force on ON_RENT_DT                                                                        |
| EQUIP_KEY                     | Unit                                                                                                       |
| ON_RENT_DT                    | First day on rent                                                                                          |
| OFF_RENT_DT                   | Last day on rent: the day the customer called it off, or the day it was swapped. Blank means still on rent |
| PICKUP_DT                     | Day our truck collected it, often a few days after OFF_RENT_DT. No rent is due for those days              |
| CLOSE_REASON                  | OFF RENT, EXCHANGE or blank                                                                                |
| RATE_DAY, RATE_WEEK, RATE_4WK | Contract rates                                                                                             |

##### fact_invoice_line

One row per charge. Open lines are billed in advance every 28 days from ON_RENT_DT. When a line comes off rent, the last cycle is re-rated to the days actually used, and only the re-rated row is kept.

| Column                 | Meaning                                                                                                       |
|------------------------|---------------------------------------------------------------------------------------------------------------|
| DOC_NO, DOC_DT         | Invoice or credit memo number and date                                                                        |
| DOC_TYPE               | INV invoice, CM credit memo (negative AMT)                                                                    |
| CONTRACT_NO, LINE_NO   | Contract line. The invoice does not carry the unit                                                            |
| CHARGE_CD              | RENT rent and rent credits, DW damage waiver, ENV environmental fee, DEL delivery, PU pickup, FUEL refuelling |
| PERIOD_FROM, PERIOD_TO | First and last day the charge or credit covers. Blank on one-time charges                                     |
| AMT                    | Amount before tax                                                                                             |

##### fact_telematics_day

One row per metered unit for each day its device reported, from delivery until pickup.

| Column     | Meaning                                                                                  |
|------------|------------------------------------------------------------------------------------------|
| DATE_KEY   | Day, as YYYYMMDD                                                                         |
| EQUIP_KEY  | Unit                                                                                     |
| ENGINE_HRS | Hours run that day, in tenths. 0.0 means the device reported and the machine did not run |
| HOUR_METER | Meter reading at the last report of the day                                              |
| LAST_PING  | Time of the last report                                                                  |

#### 2. Conventions for customer reporting

- **On-rent days.** A unit is on rent from ON_RENT_DT through OFF_RENT_DT, counting both. A swapped unit and its replacement never share a day.

- **Rent by day.** Spread each RENT row evenly over the days from PERIOD_FROM through PERIOD_TO, counting both, and assign it to the unit that was on the line that day. Credits are spread the same way over the days they cover. Rent for a month, a site or a stretch of days is the sum of its days. This is calendar-day rent, so Sundays and holidays carry their share.

- **Utilization.** Days used divided by on-rent days reported, using metered units only. If the customer gives us a working calendar, both counts use working days only.

- **Days with no report.** A metered unit with no row for a day did not report, usually because of a flat battery or no signal. We do not know whether it ran. Leave those days out of utilization, do not count them as idle, and tell the customer which units were affected.

- **Units without meters.** Report them as rented, with use shown as not metered.

- **Site names.** Group by SHIP_TO_NO, not by key or name.

## dim\_equipment.csv

[Open the file](inputs/dim_equipment.csv) · CSV table, 9 KB

| EQUIP\_KEY | UNIT\_NO | CAT\_CLASS | CLASS\_DESC | CATEGORY | MAKE | MODEL | MODEL\_YR | METERED\_FLG | OWN\_BRANCH |
|---|---|---|---|---|---|---|---|---|---|
| 20121 | 2011178 | 110-8040 | BOOM TELE 80' DSL | BOOM LIFTS | JLG | 800S | 2020 | Y | PAS |
| 20238 | 2514554 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | MILLER | BIG BLUE 400 | 2025 | Y | MOB |
| 20292 | 1910520 | 100-3368 | SCISSOR LIFT 33' RT DSL | SCISSOR LIFTS | GENIE | GS-3369 RT | 2019 | Y | PAS |
| 20341 | 2311175 | 110-6040 | BOOM TELE 60' DSL | BOOM LIFTS | JLG | 600S | 2023 | Y | PNS |
| 20388 | 2316163 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | TEMPEST | TD-20 | 2023 | N | MOB |
| 20433 | 1715305 | 150-0004 | LIGHT TOWER 4-LAMP DSL | LIGHTING | GENERAC | MLT6SM | 2017 | Y | THE |
| 20744 | 2014189 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | LINCOLN | VANTAGE 400 | 2020 | Y | PNS |
| 20929 | 2210680 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3219 | 2022 | Y | PNS |
| 20934 | 1710292 | 100-2603 | SCISSOR LIFT 26' ELEC | SCISSOR LIFTS | GENIE | GS-2632 | 2017 | Y | MOB |
| 20944 | 1810743 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3219 | 2018 | Y | MOB |
| 21016 | 2212530 | 120-0500 | FORKLIFT 5K IC PNEU | MATERIAL HANDLING | HYSTER | H50FT | 2022 | Y | MOB |
| 21072 | 2010920 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | GENIE | GS-1930 | 2020 | Y | PAS |
| 21138 | 1710122 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | GENIE | GS-1930 | 2017 | Y | MOB |
| 21198 | 1716943 | 160-2250 | DEHUMIDIFIER DESIC 2250 | AIR MOVING | MUNTERS | HC-2250 | 2017 | N | PAS |
| 21221 | 2513713 | 130-0375 | AIR COMPRESSOR 375 CFM | AIR | SULLAIR | 375HH | 2025 | Y | MOB |
| 21238 | 1911968 | 110-6040 | BOOM TELE 60' DSL | BOOM LIFTS | GENIE | S-60 | 2019 | Y | THE |
| 21447 | 1812869 | 120-0500 | FORKLIFT 5K IC PNEU | MATERIAL HANDLING | HYSTER | H50FT | 2018 | Y | MOB |
| 21459 | 2411585 | 110-4534 | BOOM ARTIC 45' DSL | BOOM LIFTS | GENIE | Z-45/25 RT | 2024 | Y | MOB |
| 21461 | 1914717 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | MILLER | BIG BLUE 400 | 2019 | Y | MOB |
| 21554 | 1711512 | 110-4534 | BOOM ARTIC 45' DSL | BOOM LIFTS | GENIE | Z-45/25 RT | 2017 | Y | MOB |
| 21737 | 1910656 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3219 | 2019 | Y | MOB |
| 21879 | 1813354 | 130-0185 | AIR COMPRESSOR 185 CFM | AIR | DOOSAN | P185 | 2018 | Y | MOB |
| 21938 | 2210362 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | JLG | 1930ES | 2022 | Y | PNS |
| 21969 | 2312659 | 120-0842 | TELEHANDLER 8K 42' | MATERIAL HANDLING | SKYTRAK | 8042 | 2023 | Y | MOB |
| 21986 | 1910602 | 100-3368 | SCISSOR LIFT 33' RT DSL | SCISSOR LIFTS | GENIE | GS-3369 RT | 2019 | Y | THE |
| 22042 | 1916122 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2019 | N | PAS |
| 22080 | 2316674 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2023 | N | THE |
| 22091 | 1716477 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | TEMPEST | TD-20 | 2017 | N | PAS |
| 22165 | 2311258 | 110-4534 | BOOM ARTIC 45' DSL | BOOM LIFTS | GENIE | Z-45/25 RT | 2023 | Y | MOB |
| 22303 | 2011211 | 110-6040 | BOOM TELE 60' DSL | BOOM LIFTS | GENIE | S-60 | 2020 | Y | PAS |
| 22378 | 2216708 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2022 | N | THE |
| 22581 | 2414791 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | LINCOLN | VANTAGE 400 | 2024 | Y | PAS |
| 22604 | 2410716 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | JLG | 1930ES | 2024 | Y | THE |
| 22606 | 2010196 | 100-2603 | SCISSOR LIFT 26' ELEC | SCISSOR LIFTS | JLG | 2632ES | 2020 | Y | MOB |
| 22879 | 2215800 | 150-0004 | LIGHT TOWER 4-LAMP DSL | LIGHTING | GENERAC | MLT6SM | 2022 | Y | THE |
| 22891 | 2516298 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2025 | N | MOB |
| 22960 | 2413665 | 130-0185 | AIR COMPRESSOR 185 CFM | AIR | SULLAIR | 185 | 2024 | Y | THE |
| 23008 | 2314836 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | LINCOLN | VANTAGE 400 | 2023 | Y | MOB |
| 23080 | 2310850 | 100-2603 | SCISSOR LIFT 26' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3226 | 2023 | Y | MOB |
| 23115 | 2013743 | 130-0185 | AIR COMPRESSOR 185 CFM | AIR | DOOSAN | P185 | 2020 | Y | MOB |
| 23212 | 2216499 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2022 | N | PNS |
| 23301 | 2210871 | 100-2603 | SCISSOR LIFT 26' ELEC | SCISSOR LIFTS | JLG | 2632ES | 2022 | Y | THE |
| 23371 | 2110299 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3219 | 2021 | Y | MOB |
| 23478 | 2316853 | 160-0020 | VENT BLOWER 20 IN ELEC | AIR MOVING | AMERICAN AIR | AM20 | 2023 | N | MOB |
| 23479 | 2112804 | 120-0842 | TELEHANDLER 8K 42' | MATERIAL HANDLING | SKYTRAK | 8042 | 2021 | Y | MOB |
| 23642 | 2410155 | 100-2603 | SCISSOR LIFT 26' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3226 | 2024 | Y | THE |
| 23871 | 2014467 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | LINCOLN | VANTAGE 400 | 2020 | Y | MOB |
| 23901 | 1810286 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | SKYJACK | SJIII 3219 | 2018 | Y | PNS |
| 24042 | 1811844 | 110-8040 | BOOM TELE 80' DSL | BOOM LIFTS | JLG | 800S | 2018 | Y | PAS |
| 24118 | 1910622 | 100-1901 | SCISSOR LIFT 19' ELEC | SCISSOR LIFTS | JLG | 1930ES | 2019 | Y | MOB |
| 24126 | 2213727 | 130-0375 | AIR COMPRESSOR 375 CFM | AIR | SULLAIR | 375HH | 2022 | Y | THE |
| 24217 | 2513382 | 130-0375 | AIR COMPRESSOR 375 CFM | AIR | DOOSAN | P375 | 2025 | Y | PNS |
| 24795 | 1915312 | 150-0004 | LIGHT TOWER 4-LAMP DSL | LIGHTING | GENERAC | MLT6SM | 2019 | Y | MOB |
| 24834 | 2512988 | 120-0842 | TELEHANDLER 8K 42' | MATERIAL HANDLING | SKYTRAK | 8042 | 2025 | Y | MOB |
| 24959 | 2014545 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | MILLER | BIG BLUE 400 | 2020 | Y | THE |
| 24968 | 1913342 | 130-0185 | AIR COMPRESSOR 185 CFM | AIR | DOOSAN | P185 | 2019 | Y | PAS |
| 24980 | 1811428 | 110-6040 | BOOM TELE 60' DSL | BOOM LIFTS | GENIE | S-60 | 2018 | Y | MOB |
| 24994 | 2514903 | 140-0400 | WELDER ENG DRIVE 400A | WELDING | LINCOLN | VANTAGE 400 | 2025 | Y | MOB |
| 25008 | 2311805 | 110-6040 | BOOM TELE 60' DSL | BOOM LIFTS | JLG | 600S | 2023 | Y | MOB |

… (57 more rows in the original file)

## dim\_ship\_to.csv

[Open the file](inputs/dim_ship_to.csv) · CSV table, 1 KB

| SHIP\_TO\_KEY | SHIP\_TO\_NO | SHIP\_TO\_NAME | EFF\_FROM | EFF\_TO | CURR\_FLG | CITY | STATE | SVC\_BRANCH |
|---|---|---|---|---|---|---|---|---|
| 40112 | 0318841-001 | BLAKELEY MARINE - MAIN YARD | 2019-04-08 | 2026-03-29 | N | MOBILE | AL | MOB |
| 41903 | 0318841-001 | BLAKELEY MARINE - NORTH YARD | 2026-03-30 | 9999-12-31 | Y | MOBILE | AL | MOB |
| 40113 | 0318841-002 | BLAKELEY MARINE - SOUTH YARD | 2019-04-08 | 9999-12-31 | Y | MOBILE | AL | MOB |
| 40380 | 0318841-003 | BLAKELEY MARINE - FAB SHOP BAY 4 | 2020-09-14 | 9999-12-31 | Y | MOBILE | AL | MOB |
| 40791 | 0318841-005 | BLAKELEY MARINE - DRY DOCK | 2022-01-17 | 9999-12-31 | Y | MOBILE | AL | MOB |
| 40802 | 0318841-006 | BLAKELEY MARINE - BLAST/PAINT BLDG | 2022-03-07 | 9999-12-31 | Y | MOBILE | AL | MOB |
| 41377 | 0318841-007 | BMF - CANAL ST LAYDOWN | 2024-06-03 | 2026-05-17 | N | MOBILE | AL | MOB |
| 41958 | 0318841-007 | BLAKELEY MARINE - SOUTH OUTFITTING | 2026-05-18 | 9999-12-31 | Y | MOBILE | AL | MOB |

## extract\_manifest.txt

[Open the file](inputs/extract_manifest.txt) · text, 1 KB

```
CAUSEWAY EQUIPMENT RENTAL - DATA WAREHOUSE
Extract request   DW-2614
Requested by      B. Wheeler, account manager
Account           0318841  Blakeley Marine Fabrication, all job sites
Activity range    2026-02-01 through 2026-07-31
Run               2026-08-03 06:12
Format            CSV, comma delimited, header row

FILE                        ROWS   CONTROL TOTAL
dim_ship_to.csv                8
dim_equipment.csv            116
fact_rental_line.csv         119
fact_invoice_line.csv      1,839   AMT, all charges     682,176.09
                                   AMT, RENT only       585,367.11
fact_telematics_day.csv   11,761   ENGINE_HRS             28,438.8

NOTES
- Rental lines: every line on rent for any part of the range, with its
  original ON_RENT_DT.
- Invoice lines: every charge whose period touches the range. Cycles that
  start before 02/01 or run past 07/31 are included whole, so the RENT
  total above is more than the rent for the range itself. One-time charges
  are included if the document date is in the range.
- Telematics: only days the unit was out to this account.
- Off-rent and pickup dates are as of the run date.
```

## fact\_invoice\_line.csv

[Open the file](inputs/fact_invoice_line.csv) · CSV table, 140 KB

| DOC\_NO | DOC\_DT | DOC\_TYPE | CONTRACT\_NO | LINE\_NO | CHARGE\_CD | CHARGE\_DESC | PERIOD\_FROM | PERIOD\_TO | AMT |
|---|---|---|---|---|---|---|---|---|---|
| I703157 | 2026-01-05 | INV | R418237 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1133.00 |
| I703157 | 2026-01-05 | INV | R418237 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 135.96 |
| I703157 | 2026-01-05 | INV | R418237 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 22.66 |
| I703167 | 2026-01-05 | INV | R418283 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1133.00 |
| I703167 | 2026-01-05 | INV | R418283 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 135.96 |
| I703167 | 2026-01-05 | INV | R418283 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 22.66 |
| I703179 | 2026-01-05 | INV | R418318 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 408.00 |
| I703179 | 2026-01-05 | INV | R418318 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 48.96 |
| I703179 | 2026-01-05 | INV | R418318 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 8.16 |
| I703205 | 2026-01-05 | INV | R418454 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 706.00 |
| I703205 | 2026-01-05 | INV | R418454 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 84.72 |
| I703205 | 2026-01-05 | INV | R418454 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 14.12 |
| I703222 | 2026-01-05 | INV | R418540 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1814.00 |
| I703222 | 2026-01-05 | INV | R418540 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 217.68 |
| I703222 | 2026-01-05 | INV | R418540 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 36.28 |
| I703222 | 2026-01-05 | INV | R418540 | 2 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 677.00 |
| I703222 | 2026-01-05 | INV | R418540 | 2 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 81.24 |
| I703222 | 2026-01-05 | INV | R418540 | 2 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 13.54 |
| I703222 | 2026-01-05 | INV | R418540 | 3 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 677.00 |
| I703222 | 2026-01-05 | INV | R418540 | 3 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 81.24 |
| I703222 | 2026-01-05 | INV | R418540 | 3 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 13.54 |
| I703247 | 2026-01-05 | INV | R418716 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 408.00 |
| I703247 | 2026-01-05 | INV | R418716 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 48.96 |
| I703247 | 2026-01-05 | INV | R418716 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 8.16 |
| I703247 | 2026-01-05 | INV | R418716 | 2 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 547.00 |
| I703247 | 2026-01-05 | INV | R418716 | 2 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 65.64 |
| I703247 | 2026-01-05 | INV | R418716 | 2 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 10.94 |
| I703274 | 2026-01-05 | INV | R418732 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1133.00 |
| I703274 | 2026-01-05 | INV | R418732 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 135.96 |
| I703274 | 2026-01-05 | INV | R418732 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 22.66 |
| I703274 | 2026-01-05 | INV | R418732 | 2 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 235.00 |
| I703274 | 2026-01-05 | INV | R418732 | 2 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 28.20 |
| I703274 | 2026-01-05 | INV | R418732 | 2 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 4.70 |
| I703274 | 2026-01-05 | INV | R418732 | 3 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 235.00 |
| I703274 | 2026-01-05 | INV | R418732 | 3 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 28.20 |
| I703274 | 2026-01-05 | INV | R418732 | 3 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 4.70 |
| I703274 | 2026-01-05 | INV | R418732 | 4 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 235.00 |
| I703274 | 2026-01-05 | INV | R418732 | 4 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 28.20 |
| I703274 | 2026-01-05 | INV | R418732 | 4 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 4.70 |
| I703274 | 2026-01-05 | INV | R418732 | 5 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 235.00 |
| I703274 | 2026-01-05 | INV | R418732 | 5 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 28.20 |
| I703274 | 2026-01-05 | INV | R418732 | 5 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 4.70 |
| I703283 | 2026-01-05 | INV | R418827 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1180.00 |
| I703283 | 2026-01-05 | INV | R418827 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 141.60 |
| I703283 | 2026-01-05 | INV | R418827 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 23.60 |
| I703286 | 2026-01-05 | INV | R418860 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 660.00 |
| I703286 | 2026-01-05 | INV | R418860 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 79.20 |
| I703286 | 2026-01-05 | INV | R418860 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 13.20 |
| I703295 | 2026-01-05 | INV | R418886 | 1 | RENT | RENTAL | 2026-01-05 | 2026-02-01 | 1890.00 |
| I703295 | 2026-01-05 | INV | R418886 | 1 | DW | DAMAGE WAIVER | 2026-01-05 | 2026-02-01 | 226.80 |
| I703295 | 2026-01-05 | INV | R418886 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-05 | 2026-02-01 | 37.80 |
| I703303 | 2026-01-12 | INV | R418375 | 1 | RENT | RENTAL | 2026-01-12 | 2026-02-08 | 1421.00 |
| I703303 | 2026-01-12 | INV | R418375 | 1 | DW | DAMAGE WAIVER | 2026-01-12 | 2026-02-08 | 170.52 |
| I703303 | 2026-01-12 | INV | R418375 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-12 | 2026-02-08 | 28.42 |
| I703307 | 2026-01-12 | INV | R418476 | 1 | RENT | RENTAL | 2026-01-12 | 2026-02-08 | 408.00 |
| I703307 | 2026-01-12 | INV | R418476 | 1 | DW | DAMAGE WAIVER | 2026-01-12 | 2026-02-08 | 48.96 |
| I703307 | 2026-01-12 | INV | R418476 | 1 | ENV | ENVIRONMENTAL FEE | 2026-01-12 | 2026-02-08 | 8.16 |
| I703307 | 2026-01-12 | INV | R418476 | 2 | RENT | RENTAL | 2026-01-12 | 2026-02-08 | 408.00 |
| I703307 | 2026-01-12 | INV | R418476 | 2 | DW | DAMAGE WAIVER | 2026-01-12 | 2026-02-08 | 48.96 |

… (1,780 more rows in the original file)

## fact\_rental\_line.csv

[Open the file](inputs/fact_rental_line.csv) · CSV table, 7 KB

| CONTRACT\_NO | LINE\_NO | EXCH\_SEQ | SHIP\_TO\_KEY | EQUIP\_KEY | ON\_RENT\_DT | OFF\_RENT\_DT | PICKUP\_DT | CLOSE\_REASON | RATE\_DAY | RATE\_WEEK | RATE\_4WK |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R418237 | 1 | 0 | 40112 | 26374 | 2025-08-18 |   |   |   | 187 | 509 | 1133 |
| R418283 | 1 | 0 | 40113 | 21016 | 2025-08-18 |   |   |   | 187 | 509 | 1133 |
| R418318 | 1 | 0 | 40113 | 28451 | 2025-09-15 |   |   |   | 108 | 228 | 408 |
| R418375 | 1 | 0 | 40802 | 28747 | 2025-09-22 | 2026-05-07 | 2026-05-08 | EXCHANGE | 235 | 605 | 1421 |
| R418375 | 1 | 1 | 40802 | 24217 | 2026-05-08 |   |   |   | 235 | 605 | 1421 |
| R418398 | 1 | 0 | 40112 | 27245 | 2025-10-06 |   |   |   | 309 | 802 | 1814 |
| R418454 | 1 | 0 | 40113 | 23115 | 2025-10-13 |   |   |   | 127 | 322 | 706 |
| R418476 | 1 | 0 | 40112 | 21138 | 2025-10-20 |   |   |   | 108 | 228 | 408 |
| R418476 | 2 | 0 | 40112 | 21737 | 2025-10-20 |   |   |   | 108 | 228 | 408 |
| R418476 | 3 | 0 | 40112 | 25906 | 2025-10-20 |   |   |   | 119 | 302 | 677 |
| R418476 | 4 | 0 | 40112 | 21461 | 2025-10-20 |   |   |   | 119 | 302 | 677 |
| R418492 | 1 | 0 | 40112 | 25063 | 2025-11-03 |   |   |   | 334 | 874 | 2102 |
| R418504 | 1 | 0 | 40802 | 23371 | 2025-11-03 |   |   |   | 108 | 228 | 408 |
| R418504 | 2 | 0 | 40802 | 26294 | 2025-11-03 |   |   |   | 305 | 902 | 2544 |
| R418540 | 1 | 0 | 40113 | 27536 | 2025-11-10 |   |   |   | 309 | 802 | 1814 |
| R418540 | 2 | 0 | 40113 | 24994 | 2025-11-10 |   |   |   | 119 | 302 | 677 |
| R418540 | 3 | 0 | 40113 | 23871 | 2025-11-10 |   |   |   | 119 | 302 | 677 |
| R418579 | 1 | 0 | 40112 | 20934 | 2025-11-17 |   |   |   | 152 | 331 | 634 |
| R418579 | 2 | 0 | 40112 | 23080 | 2025-11-17 | 2026-05-15 | 2026-05-20 | OFF RENT | 152 | 331 | 634 |
| R418579 | 3 | 0 | 40112 | 20433 | 2025-11-17 | 2026-04-15 | 2026-04-17 | OFF RENT | 104 | 254 | 547 |
| R418579 | 4 | 0 | 40112 | 26657 | 2025-11-17 |   |   |   | 104 | 254 | 547 |
| R418602 | 1 | 0 | 40380 | 22604 | 2025-11-17 |   |   |   | 108 | 228 | 408 |
| R418639 | 1 | 0 | 40112 | 22303 | 2025-12-01 |   |   |   | 394 | 1042 | 2438 |
| R418677 | 1 | 0 | 40791 | 26273 | 2025-12-01 |   |   |   | 108 | 228 | 408 |
| R418716 | 1 | 0 | 40113 | 25221 | 2025-12-08 | 2026-04-22 | 2026-04-23 | EXCHANGE | 108 | 228 | 408 |
| R418716 | 1 | 1 | 40113 | 25759 | 2026-04-23 |   |   |   | 108 | 228 | 408 |
| R418716 | 2 | 0 | 40113 | 24795 | 2025-12-08 |   |   |   | 104 | 254 | 547 |
| R418732 | 1 | 0 | 40802 | 27103 | 2025-12-08 |   |   |   | 187 | 509 | 1133 |
| R418732 | 2 | 0 | 40802 | 22378 | 2025-12-08 |   |   |   | 44 | 108 | 235 |
| R418732 | 3 | 0 | 40802 | 23478 | 2025-12-08 |   |   |   | 44 | 108 | 235 |
| R418732 | 4 | 0 | 40802 | 28377 | 2025-12-08 |   |   |   | 44 | 108 | 235 |
| R418732 | 5 | 0 | 40802 | 26123 | 2025-12-08 |   |   |   | 44 | 108 | 235 |
| R418754 | 1 | 0 | 40112 | 21554 | 2025-12-15 | 2026-03-18 | 2026-03-19 | EXCHANGE | 309 | 802 | 1814 |
| R418754 | 1 | 1 | 40112 | 28339 | 2026-03-19 | 2026-05-29 | 2026-06-02 | OFF RENT | 309 | 802 | 1814 |
| R418814 | 1 | 0 | 40113 | 25603 | 2025-12-15 |   |   |   | 152 | 331 | 634 |
| R418827 | 1 | 0 | 40112 | 26988 | 2026-01-05 | 2026-05-20 | 2026-05-24 | OFF RENT | 195 | 530 | 1180 |
| R418860 | 1 | 0 | 40791 | 26445 | 2026-01-05 | 2026-04-10 | 2026-04-12 | OFF RENT | 158 | 345 | 660 |
| R418886 | 1 | 0 | 40802 | 26811 | 2026-01-05 |   |   |   | 322 | 835 | 1890 |
| R418918 | 1 | 0 | 40112 | 23901 | 2026-01-12 | 2026-06-12 | 2026-06-17 | OFF RENT | 112 | 238 | 425 |
| R418918 | 2 | 0 | 40112 | 28572 | 2026-01-12 |   |   |   | 112 | 238 | 425 |
| R418918 | 3 | 0 | 40112 | 26514 | 2026-01-12 |   |   |   | 132 | 335 | 735 |
| R418944 | 1 | 0 | 40113 | 25008 | 2026-01-12 |   |   |   | 410 | 1085 | 2540 |
| R418988 | 1 | 0 | 40380 | 22581 | 2026-01-12 | 2026-05-08 | 2026-05-11 | OFF RENT | 124 | 315 | 705 |
| R419034 | 1 | 0 | 40791 | 20944 | 2026-01-19 |   |   |   | 112 | 238 | 425 |
| R419034 | 2 | 0 | 40791 | 28816 | 2026-01-19 |   |   |   | 108 | 265 | 570 |
| R419058 | 1 | 0 | 40802 | 24126 | 2026-01-19 |   |   |   | 245 | 630 | 1480 |
| R419105 | 1 | 0 | 40112 | 20292 | 2026-01-20 | 2026-06-05 | 2026-06-06 | OFF RENT | 248 | 590 | 1240 |
| R419144 | 1 | 0 | 40112 | 21238 | 2026-01-26 | 2026-05-08 | 2026-05-10 | OFF RENT | 410 | 1085 | 2540 |
| R419158 | 1 | 0 | 40380 | 22606 | 2026-01-26 |   |   |   | 158 | 345 | 660 |
| R419188 | 1 | 0 | 40380 | 21459 | 2026-02-02 | 2026-06-19 | 2026-06-20 | OFF RENT | 322 | 835 | 1890 |
| R419233 | 1 | 0 | 40112 | 24968 | 2026-02-09 | 2026-04-22 | 2026-04-25 | OFF RENT | 132 | 335 | 735 |
| R419233 | 2 | 0 | 40112 | 23008 | 2026-02-09 | 2026-06-03 | 2026-06-04 | OFF RENT | 124 | 315 | 705 |
| R419294 | 1 | 0 | 40380 | 27235 | 2026-02-09 | 2026-05-22 | 2026-05-24 | OFF RENT | 112 | 238 | 425 |
| R419307 | 1 | 0 | 40791 | 28027 | 2026-02-11 |   |   |   | 322 | 835 | 1890 |
| R419317 | 1 | 0 | 40112 | 28284 | 2026-02-18 | 2026-04-30 | 2026-05-05 | OFF RENT | 158 | 345 | 660 |
| R419376 | 1 | 0 | 40791 | 24834 | 2026-02-18 |   |   |   | 348 | 910 | 2190 |
| R419395 | 1 | 0 | 40112 | 23479 | 2026-02-23 | 2026-05-01 | 2026-05-02 | OFF RENT | 348 | 910 | 2190 |
| R419446 | 1 | 0 | 40113 | 24118 | 2026-02-23 |   |   |   | 112 | 238 | 425 |
| R419446 | 2 | 0 | 40113 | 26702 | 2026-02-23 | 2026-02-27 | 2026-03-01 | OFF RENT | 655 | 1760 | 4240 |

… (60 more rows in the original file)

## fact\_telematics\_day.csv

[Open the file](inputs/fact_telematics_day.csv) · CSV table, 503 KB

| DATE\_KEY | EQUIP\_KEY | ENGINE\_HRS | HOUR\_METER | LAST\_PING |
|---|---|---|---|---|
| 20260201 | 20292 | 0.0 | 3215.3 | 2026-02-01 21:11 |
| 20260201 | 20433 | 0.0 | 1408.8 | 2026-02-01 21:03 |
| 20260201 | 20934 | 0.0 | 2064.9 | 2026-02-01 21:40 |
| 20260201 | 20944 | 1.7 | 1123.2 | 2026-02-01 23:00 |
| 20260201 | 21016 | 0.0 | 1600.0 | 2026-02-01 18:20 |
| 20260201 | 21138 | 0.0 | 1040.5 | 2026-02-01 19:36 |
| 20260201 | 21238 | 4.0 | 2258.8 | 2026-02-01 22:05 |
| 20260201 | 21461 | 0.0 | 2962.0 | 2026-02-01 19:00 |
| 20260201 | 21554 | 0.0 | 3268.6 | 2026-02-01 19:34 |
| 20260201 | 21737 | 0.0 | 2641.3 | 2026-02-01 20:54 |
| 20260201 | 22303 | 0.0 | 713.1 | 2026-02-01 19:14 |
| 20260201 | 22581 | 5.1 | 1235.6 | 2026-02-01 20:43 |
| 20260201 | 22604 | 0.0 | 336.4 | 2026-02-01 20:28 |
| 20260201 | 22606 | 0.0 | 2056.1 | 2026-02-01 20:17 |
| 20260201 | 23080 | 0.0 | 997.4 | 2026-02-01 20:42 |
| 20260201 | 23115 | 0.0 | 2848.3 | 2026-02-01 22:49 |
| 20260201 | 23371 | 0.0 | 469.4 | 2026-02-01 18:43 |
| 20260201 | 23871 | 0.0 | 2408.3 | 2026-02-01 22:44 |
| 20260201 | 23901 | 0.0 | 3198.8 | 2026-02-01 22:55 |
| 20260201 | 24126 | 0.0 | 1379.4 | 2026-02-01 19:54 |
| 20260201 | 24795 | 0.0 | 3352.0 | 2026-02-01 20:45 |
| 20260201 | 24994 | 0.0 | 323.8 | 2026-02-01 21:20 |
| 20260201 | 25008 | 0.0 | 1219.1 | 2026-02-01 23:12 |
| 20260201 | 25063 | 0.0 | 1554.2 | 2026-02-01 23:27 |
| 20260201 | 25221 | 0.0 | 356.8 | 2026-02-01 21:00 |
| 20260201 | 25603 | 0.0 | 1902.6 | 2026-02-01 19:29 |
| 20260201 | 25906 | 0.0 | 2502.5 | 2026-02-01 20:20 |
| 20260201 | 26273 | 0.0 | 1292.5 | 2026-02-01 19:58 |
| 20260201 | 26374 | 0.0 | 518.8 | 2026-02-01 19:32 |
| 20260201 | 26445 | 0.0 | 2191.2 | 2026-02-01 21:49 |
| 20260201 | 26514 | 0.0 | 3330.8 | 2026-02-01 19:20 |
| 20260201 | 26657 | 0.0 | 1234.8 | 2026-02-01 23:09 |
| 20260201 | 26811 | 5.3 | 1740.3 | 2026-02-01 21:52 |
| 20260201 | 26988 | 0.0 | 318.1 | 2026-02-01 21:11 |
| 20260201 | 27103 | 0.0 | 822.3 | 2026-02-01 23:48 |
| 20260201 | 27245 | 0.3 | 860.9 | 2026-02-01 22:53 |
| 20260201 | 27536 | 0.0 | 1820.0 | 2026-02-01 23:25 |
| 20260201 | 28451 | 0.0 | 1271.6 | 2026-02-01 23:14 |
| 20260201 | 28572 | 0.0 | 1270.0 | 2026-02-01 21:20 |
| 20260201 | 28747 | 0.0 | 972.4 | 2026-02-01 23:39 |
| 20260201 | 28816 | 0.0 | 628.3 | 2026-02-01 20:37 |
| 20260202 | 20292 | 3.5 | 3218.8 | 2026-02-02 19:37 |
| 20260202 | 20433 | 8.2 | 1417.0 | 2026-02-02 23:29 |
| 20260202 | 20934 | 3.5 | 2068.4 | 2026-02-02 21:19 |
| 20260202 | 20944 | 2.7 | 1125.9 | 2026-02-02 20:47 |
| 20260202 | 21016 | 4.1 | 1604.1 | 2026-02-02 20:38 |
| 20260202 | 21138 | 1.5 | 1042.0 | 2026-02-02 22:48 |
| 20260202 | 21238 | 5.0 | 2263.8 | 2026-02-02 20:18 |
| 20260202 | 21459 | 4.3 | 1216.5 | 2026-02-02 21:31 |
| 20260202 | 21461 | 6.3 | 2968.3 | 2026-02-02 19:51 |
| 20260202 | 21554 | 3.9 | 3272.5 | 2026-02-02 23:37 |
| 20260202 | 21737 | 4.4 | 2645.7 | 2026-02-02 18:56 |
| 20260202 | 22303 | 2.8 | 715.9 | 2026-02-02 18:17 |
| 20260202 | 22581 | 5.5 | 1241.1 | 2026-02-02 19:57 |
| 20260202 | 22604 | 3.3 | 339.7 | 2026-02-02 18:28 |
| 20260202 | 22606 | 3.8 | 2059.9 | 2026-02-02 23:56 |
| 20260202 | 23080 | 2.0 | 999.4 | 2026-02-02 19:57 |
| 20260202 | 23115 | 6.4 | 2854.7 | 2026-02-02 22:57 |
| 20260202 | 23371 | 3.3 | 472.7 | 2026-02-02 21:57 |

… (11,702 more rows in the original file)
