# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-11\_Halden\_delivery.eml

[Open the file](inputs/2026-03-11_Halden_delivery.eml) · email, 1 KB

```
From: Halden Imaging Order Desk <orders@haldenimaging.com>
To: Logan Hughes <logan@upperfallsvision.com>
Date: Wed, 11 Mar 2026 15:31:00 -0400
Subject: RE: Delivery, HX-16T and HX-8S, ref Q-26-1187

Hello Logan,

Current delivery, counted from receipt of order:

  HX-16T line scan camera          14 weeks, any quantity up to 6
  HX-8S line scan camera           1 week, 11 in stock today
  Brandt LS 95 lens                6 weeks
  Brandt LS 80 lens                2 weeks
  Lumiere Bay LB-1600 light        8 weeks

The HX-16T date is firm. The sensor wafers are already allocated and we cannot pull it in for a fee.

Your loan HX-16T (serial 16T-0093) is due back on May 29. Once we have an order for at least one HX-16T you are welcome to keep the loan unit until your own cameras are running.

Delivery terms hold through April 30.

Halden Imaging Order Desk
Q-26-1187
```

## 2026-03-12\_Foster\_to\_Jackson.eml

[Open the file](inputs/2026-03-12_Foster_to_Jackson.eml) · email, 2 KB

```
From: Frances Foster <ffoster@baycoatedfilms.com>
To: Bonnie Jackson <bonnie@upperfallsvision.com>
Date: Thu, 12 Mar 2026 08:52:00 -0400
Subject: Coater 3 inspection, spec attached

Bonnie,

Good to see you and the crew last month. Rev B of our spec for Coater 3 is done and Melissa is sending it to Marcus this morning. Please tell me plainly which parts you can meet. If something in there can't be done, I would much rather hear it this month than in August.

Some background that may help.

What is driving it: Larkfield Display wants a roll map with every roll once their new supply agreement starts on April 1, 2027. They take a little over half of what Coater 3 makes. I put August in the spec so we would have time to learn the system before anyone outside is relying on it.

Getting at the line: anything that bolts to the coater or opens the web path has to go in during a shutdown. This year that is July 6 to 10, then December 21 to January 1. We also have a maintenance Saturday every other week, 6 a.m. to 6 p.m., starting April 11. On those days your people can work on equipment that is already mounted, but not put up new steel.

Running at 60 m/min, a roll takes about 75 minutes. We run 12 to 14 rolls a day, and we are happy to let you collect data while we run as long as it doesn't slow us down.

Film with defects in it: Melissa has a cabinet full of scrap and can cut and measure more pieces. Tell her how many of each type you need and give her about three weeks.

If we go ahead I can have an order to you by Monday, April 6.

Frances

Frances Foster
Vice President, Operations
Bay Coated Films, Inc.
1180 Basket Road, Webster, NY 14580
```

## BCF-URS-0417\_rev\_B.docx

[Open the file](inputs/BCF-URS-0417_rev_B.docx) · Word document, 38 KB

Bay Coated Films, Inc., 1180 Basket Road, Webster, NY  
Document BCF-URS-0417, revision B, March 10, 2026  
Prepared by Melissa Nichols, process engineer. Approved by Frances Foster, vice president of operations.

#### Purpose

Coater 3 applies a clear coat to 50 µm polyester film for display and medical customers. Film is checked today by an operator at the rewind, who sees about one defect in three. We want every meter of every roll inspected, with a map that tells our slitter where the defects are.

#### Line and product

| **Item**                             | **Value**                                                                                                          |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Film                                 | Clear PET, 50 µm, clear coat on the top side                                                                       |
| Film width / coated width            | 1,420 mm / 1,380 mm                                                                                                |
| Roll length                          | 4,500 m                                                                                                            |
| Sideways wander at the guide         | ±5 mm                                                                                                              |
| Line speed today                     | 60 m/min on coated product. The drives allow 75.                                                                   |
| Line speed after the dryer extension | 90 m/min. Dryer extension and new drives go in during the year-end shutdown, December 21, 2026 to January 1, 2027. |
| Schedule                             | Three shifts, Monday to Friday                                                                                     |

#### Requirements

| **No.** | **Requirement**                                                                                                 |
|---------|-----------------------------------------------------------------------------------------------------------------|
| R1      | Inspect the full coated width, including wander, with no gaps.                                                  |
| R2      | Work at all line speeds up to 90 m/min.                                                                         |
| R3      | Detect voids, bubbles and gels of 100 µm and larger, and scratches 50 µm and wider that are at least 5 mm long. |
| R4      | Detect at least 95 % of the defects in R3, shown at 95 % confidence, for each defect type.                      |
| R5      | No more than 10 false flags per 4,500 m roll on average.                                                        |
| R6      | Report each defect position to ±2 mm across the web and ±50 mm along it.                                        |
| R7      | Name the defect type correctly at least 80 % of the time.                                                       |
| R8      | No new rollers, no change to the web path, nothing touching the coated side.                                    |
| R9      | Equipment to suit plant electrical standard BCF-E-03 and the area classification at its mounting position.      |
| R10     | Installed during the summer shutdown, July 6 to 10, 2026. Site acceptance complete by August 28, 2026.          |
| R11     | Roll map sent to our quality database at the end of each roll (SQL Server, table layout to be supplied).        |
| R12     | Site acceptance to be run on coated product at 90 m/min, using defect film prepared by BCF.                     |

#### Revision history

| **Rev** | **Date**         | **Change**                                                                   |
|---------|------------------|------------------------------------------------------------------------------|
| A       | February 9, 2026 | First issue. Defect sizes carried over from our release liner specification. |
| B       | March 10, 2026   | R7, R11 and R12 added. Design speed raised from 75 to 90 m/min.              |

## BCF\_returns\_2025-01\_to\_2026-02.csv

[Open the file](inputs/BCF_returns_2025-01_to_2026-02.csv) · CSV table, 4 KB

| rma | date | customer | roll | defect | size\_um | how\_measured | meters\_credited | comment |
|---|---|---|---|---|---|---|---|---|
| R25-211 | 2025-01-03 | Larkfield Display | 241215-04 | Void | 140 | BCF lab microscope | 1375 |   |
| R25-212 | 2025-01-07 | Larkfield Display | 241226-04 | Void | 120 | BCF lab microscope | 250 |   |
| R25-213 | 2025-01-07 | Penfield Graphics | 241204-02 | Scratch | 110 | BCF lab microscope | 1025 |   |
| R25-214 | 2025-01-10 | Larkfield Display | 241215-06 | Void | 115 | BCF lab microscope | 400 |   |
| R25-215 | 2025-02-17 | Tessaro Medical Film | 250115-05 | Bubble | 125 | BCF lab microscope | 425 |   |
| R25-216 | 2025-02-19 | Larkfield Display | 250207-02 | Scratch | 95 | BCF lab microscope | 425 |   |
| R25-217 | 2025-02-21 | Larkfield Display | 250114-06 | Bubble | 290 | BCF lab microscope | 1225 |   |
| R25-218 | 2025-02-28 | Larkfield Display | 250212-02 | Void | 150 | BCF lab microscope | 75 |   |
| R25-219 | 2025-03-14 | Larkfield Display | 250216-03 | Scratch | 80 | BCF lab microscope | 700 |   |
| R25-220 | 2025-03-26 | Larkfield Display | 250302-05 | Gel | 180 | BCF lab microscope | 1125 |   |
| R25-221 | 2025-04-08 | Penfield Graphics | 250313-05 | Void | 105 | BCF lab microscope | 1100 |   |
| R25-222 | 2025-04-10 | Larkfield Display | 250313-03 | Gel | 275 | BCF lab microscope | 400 |   |
| R25-223 | 2025-04-18 | Larkfield Display | 250321-02 | Gel | 165 | BCF lab microscope | 1150 |   |
| R25-224 | 2025-05-02 | Larkfield Display | 250324-02 | Void | 310 | BCF lab microscope | 575 |   |
| R25-225 | 2025-05-30 | Larkfield Display | 250512-01 | Gel | 300 | BCF lab microscope | 925 |   |
| R25-226 | 2025-06-04 | Penfield Graphics | 250502-03 | Gel | 330 | BCF lab microscope | 1200 |   |
| R25-227 | 2025-06-05 | Larkfield Display | 250519-02 | Void | 285 | BCF lab microscope | 1125 |   |
| R25-228 | 2025-07-04 | Tessaro Medical Film | 250620-06 | Bubble | 210 | BCF lab microscope | 1025 |   |
| R25-229 | 2025-07-08 | Larkfield Display | 250612-01 | Scratch | 60 | BCF lab microscope | 400 |   |
| R25-230 | 2025-07-10 | Larkfield Display | 250604-04 | Void | 170 | BCF lab microscope | 900 |   |
| R25-231 | 2025-07-28 | Larkfield Display | 250627-03 | Void | 240 | BCF lab microscope | 800 |   |
| R25-232 | 2025-08-08 | Tessaro Medical Film | 250726-05 | Gel | \~130 | customer estimate, loupe | 1475 | sample not kept; could not confirm gel or dust |
| R25-233 | 2025-08-13 | Larkfield Display | 250718-01 | Bubble | 175 | BCF lab microscope | 400 |   |
| R25-234 | 2025-08-26 | Larkfield Display | 250725-06 | Void | 180 | BCF lab microscope | 1450 |   |
| R25-235 | 2025-08-29 | Larkfield Display | 250721-06 | Void | 110 | BCF lab microscope | 1400 |   |
| R25-236 | 2025-08-29 | Larkfield Display | 250806-02 | Void | 205 | BCF lab microscope | 225 |   |
| R25-237 | 2025-09-05 | Tessaro Medical Film | 250731-02 | Gel | 345 | BCF lab microscope | 1075 |   |
| R25-238 | 2025-09-15 | Larkfield Display | 250810-05 | Void | 165 | BCF lab microscope | 500 |   |
| R25-239 | 2025-09-17 | Larkfield Display | 250828-05 | Void | 125 | BCF lab microscope | 1300 |   |
| R25-240 | 2025-09-26 | Larkfield Display | 250903-04 | Gel | 190 | BCF lab microscope | 525 |   |
| R25-241 | 2025-09-26 | Larkfield Display | 250911-01 | Gel |   | not measured | 875 | sample not returned |
| R25-242 | 2025-10-09 | Larkfield Display | 250921-02 | Gel | 195 | BCF lab microscope | 550 |   |
| R25-243 | 2025-10-10 | Larkfield Display | 250912-03 | Scratch | 55 | BCF lab microscope | 725 |   |
| R25-244 | 2025-11-05 | Larkfield Display | 251008-05 | Gel | 170 | BCF lab microscope | 1400 |   |
| R25-245 | 2025-11-20 | Larkfield Display | 251018-06 | Void | 135 | BCF lab microscope | 125 |   |
| R25-246 | 2025-11-28 | Larkfield Display | 251106-02 | Bubble | 140 | BCF lab microscope | 250 |   |
| R25-247 | 2025-12-19 | Tessaro Medical Film | 251112-02 | Void | 190 | BCF lab microscope | 1200 |   |
| R25-248 | 2025-12-23 | Larkfield Display | 251207-01 | Gel | 210 | BCF lab microscope | 675 |   |
| R25-249 | 2025-12-29 | Larkfield Display | 251123-05 | Void | 220 | BCF lab microscope | 175 |   |
| R25-250 | 2025-12-30 | Tessaro Medical Film | 251123-02 | Gel | 225 | BCF lab microscope | 650 |   |
| R26-251 | 2026-01-12 | Larkfield Display | 251212-01 | Void | 260 | BCF lab microscope | 925 |   |
| R26-252 | 2026-01-15 | Tessaro Medical Film | 251222-03 | Scratch | 60 | BCF lab microscope | 1150 |   |
| R26-253 | 2026-01-20 | Penfield Graphics | 251224-06 | Void | 130 | BCF lab microscope | 300 |   |
| R26-254 | 2026-01-21 | Larkfield Display | 251229-05 | Bubble | 250 | BCF lab microscope | 350 |   |
| R26-255 | 2026-01-27 | Larkfield Display | 260113-04 | Bubble | 160 | BCF lab microscope | 1175 |   |
| R26-256 | 2026-01-30 | Tessaro Medical Film | 260104-03 | Void |   | not measured | 500 | sample not returned |
| R26-257 | 2026-02-13 | Larkfield Display | 260110-04 | Gel | 240 | BCF lab microscope | 1075 |   |
| R26-258 | 2026-02-13 | Penfield Graphics | 260106-05 | Gel | 260 | BCF lab microscope | 375 |   |
| R26-259 | 2026-02-16 | Penfield Graphics | 260115-03 | Scratch | 75 | BCF lab microscope | 1050 |   |

## Bench\_trial\_C3\_film\_2026-03-03.xlsx

[Open the file](inputs/Bench_trial_C3_film_2026-03-03.xlsx) · Excel workbook, 35 KB

**Sheet: Setup**

| Bench trial, C3 film | Upper Falls Vision Systems |
|---|---|
| Run | Tuesday, March 3, 2026, rewind stand, our shop |
| By | L. Hughes, T. Chavez |
| Film | 60 m length slit 360 mm wide from C3 roll 260218-04, 50 um PET with clear coat, supplied by M. Nichols |
| Film path | Held flat over the glass platen between two nip rolls |
| Line speed | 15 m/min (top speed of the rewind stand) |
| Camera | Halden HX-16T loan unit, 1-line mode, gain 1.0, 8-bit |
| Lens | Brandt LS 95, set at f/4, focused on the platen |
| Object pixel | 22 um, both directions |
| Exposure | 80 us |
| Light, transmitted (T) | LB-1600 sample section below the film, 630 nm, 40 % drive |
| Light, reflected (R) | Same section above the film at the mirror angle, film on a black roll |
| Raw background level | 168 DN mean, both set-ups |
| After flat field | Background set to 170 DN; peak\_dev\_dn is the largest departure from background inside the blob |
| Passes | Same 60 m run five times with each light set-up |
| Flag rule | A blob is flagged when peak\_dev\_dn is at or above the threshold. Thresholds looked at: 12, 18, 25 DN |
| Defect list | Found and measured by BCF under the microscope before the film was sent. Size is the smaller in-plane dimension; for scratches, the width |

**Sheet: Defects**

| defect\_id | type | size\_um | length\_mm | x\_mm | y\_m | BCF note |
|---|---|---|---|---|---|---|
| D001 | Gel | 115 |   | 22.6 | 0.89 |   |
| D002 | Gel | 95 |   | 344.5 | 1.72 |   |
| D003 | Bubble | 310 |   | 237.5 | 3.18 |   |
| D004 | Bubble | 95 |   | 297.8 | 3.96 |   |
| D005 | Scratch | 60 | 54.4 | 198.6 | 6.75 |   |
| D006 | Void | 375 |   | 116.5 | 10.53 |   |
| D007 | Bubble | 120 |   | 299 | 10.89 |   |
| D008 | Bubble | 240 |   | 259.4 | 11.77 | near slit edge |
| D009 | Gel | 140 |   | 343.4 | 12.5 |   |
| D010 | Scratch | 75 | 46 | 182.9 | 13.57 |   |
| D011 | Bubble | 65 |   | 206.9 | 13.77 |   |
| D012 | Gel | 195 |   | 288.9 | 13.87 |   |
| D013 | Bubble | 250 |   | 182.1 | 14.51 |   |
| D014 | Void | 325 |   | 40.9 | 14.83 |   |
| D015 | Gel | 190 |   | 337.9 | 15 |   |
| D016 | Scratch | 100 | 16.6 | 170.8 | 15.25 |   |
| D017 | Bubble | 130 |   | 243.3 | 15.38 |   |
| D018 | Gel | 145 |   | 21.5 | 15.58 |   |
| D019 | Bubble | 80 |   | 110.5 | 15.83 |   |
| D020 | Scratch | 65 | 6.4 | 221.2 | 16.77 | two close together, larger one measured |
| D021 | Void | 110 |   | 100.6 | 17.9 |   |
| D022 | Void | 220 |   | 192.1 | 17.91 |   |
| D023 | Void | 100 |   | 10.7 | 18.28 |   |
| D024 | Scratch | 40 | 18.4 | 168.7 | 18.62 |   |
| D025 | Gel | 100 |   | 142.6 | 18.69 |   |
| D026 | Void | 285 |   | 152.3 | 19.47 |   |
| D027 | Void | 150 |   | 341.9 | 19.72 |   |
| D028 | Void | 215 |   | 154.4 | 19.76 |   |
| D029 | Scratch | 110 | 32.2 | 235.1 | 19.96 |   |
| D030 | Void | 125 |   | 259.8 | 20.75 |   |
| D031 | Void | 360 |   | 213.6 | 21.9 |   |
| D032 | Gel | 170 |   | 350.4 | 23.75 |   |
| D033 | Gel | 325 |   | 56.8 | 25.39 |   |
| D034 | Scratch | 95 | 37.2 | 49.9 | 25.4 |   |
| D035 | Void | 360 |   | 294.9 | 25.58 |   |
| D036 | Gel | 350 |   | 90.7 | 25.83 |   |
| D037 | Bubble | 115 |   | 123.2 | 25.95 |   |
| D038 | Gel | 150 |   | 303.5 | 26.02 |   |
| D039 | Scratch | 120 | 33.8 | 291.5 | 26.15 |   |
| D040 | Gel | 110 |   | 138.4 | 26.44 |   |
| D041 | Scratch | 55 | 33.7 | 288.6 | 26.63 |   |
| D042 | Scratch | 85 | 57.6 | 350.8 | 26.88 | remeasured 2/27 |
| D043 | Bubble | 265 |   | 81 | 26.91 |   |
| D044 | Void | 120 |   | 243.6 | 27.07 |   |
| D045 | Bubble | 260 |   | 173.6 | 29.66 |   |
| D046 | Scratch | 50 | 33.6 | 255.2 | 29.98 |   |
| D047 | Gel | 130 |   | 139.1 | 30.4 |   |
| D048 | Bubble | 255 |   | 58.9 | 30.69 |   |
| D049 | Void | 70 |   | 105.8 | 31.07 |   |
| D050 | Gel | 80 |   | 178.7 | 31.13 |   |
| D051 | Void | 135 |   | 309.1 | 31.81 |   |
| D052 | Scratch | 60 | 13.8 | 223.9 | 32.13 |   |
| D053 | Bubble | 100 |   | 244.7 | 32.8 |   |
| D054 | Gel | 230 |   | 13.2 | 33.14 |   |
| D055 | Gel | 85 |   | 63.1 | 33.57 |   |
| D056 | Bubble | 285 |   | 251.3 | 35.06 |   |
| D057 | Gel | 155 |   | 14 | 35.17 |   |
| D058 | Scratch | 70 | 52 | 136.7 | 36.63 |   |
| D059 | Void | 140 |   | 173.4 | 36.95 |   |

… (46 more rows in the original file)

**Sheet: Passes**

| light | pass | defect\_id | peak\_dev\_dn |
|---|---|---|---|
| T | 1 | D001 | 21.9 |
| T | 1 | D002 | 11.6 |
| T | 1 | D003 | 56 |
| T | 1 | D004 | 24.4 |
| T | 1 | D005 | 32.1 |
| T | 1 | D006 | 65.1 |
| T | 1 | D007 | 33.5 |
| T | 1 | D008 | 45.2 |
| T | 1 | D009 | 23.1 |
| T | 1 | D010 | 33.6 |
| T | 1 | D011 | 9.5 |
| T | 1 | D012 | 32.8 |
| T | 1 | D013 | 48.7 |
| T | 1 | D014 | 59.7 |
| T | 1 | D015 | 30.1 |
| T | 1 | D016 | 35.8 |
| T | 1 | D017 | 34.5 |
| T | 1 | D018 | 32.5 |
| T | 1 | D019 | 16.4 |
| T | 1 | D020 | 31.3 |
| T | 1 | D021 | 31.7 |
| T | 1 | D022 | 45.1 |
| T | 1 | D023 | 31.6 |
| T | 1 | D024 | 16 |
| T | 1 | D025 | 10.5 |
| T | 1 | D026 | 55.8 |
| T | 1 | D027 | 41.8 |
| T | 1 | D028 | 44.2 |
| T | 1 | D029 | 36.6 |
| T | 1 | D030 | 34.3 |
| T | 1 | D031 | 64.1 |
| T | 1 | D032 | 22.5 |
| T | 1 | D033 | 35.1 |
| T | 1 | D034 | 33.6 |
| T | 1 | D035 | 61.4 |
| T | 1 | D036 | 40.5 |
| T | 1 | D037 | 28.8 |
| T | 1 | D038 | 21.8 |
| T | 1 | D039 | 38.9 |
| T | 1 | D040 | 19.4 |
| T | 1 | D041 | 23 |
| T | 1 | D042 | 35 |
| T | 1 | D043 | 47.8 |
| T | 1 | D044 | 35.1 |
| T | 1 | D045 | 51.6 |
| T | 1 | D046 | 20.6 |
| T | 1 | D047 | 23.1 |
| T | 1 | D048 | 45.9 |
| T | 1 | D049 | 15.6 |
| T | 1 | D050 | 8.1 |
| T | 1 | D051 | 36.3 |
| T | 1 | D052 | 30.8 |
| T | 1 | D053 | 32.6 |
| T | 1 | D054 | 35.2 |
| T | 1 | D055 | 8.6 |
| T | 1 | D056 | 53.6 |
| T | 1 | D057 | 23.6 |
| T | 1 | D058 | 35.4 |
| T | 1 | D059 | 38.3 |

… (991 more rows in the original file)

**Sheet: False flags**

| light | pass | x\_mm | y\_m | peak\_dev\_dn | blob\_px | review |
|---|---|---|---|---|---|---|
| T | 1 | 329.2 | 4.33 | 15 | 11 | lint |
| T | 1 | 250.4 | 10.09 | 12.5 | 11 | dust |
| T | 1 | 56.6 | 18.18 | 14.9 | 6 | nothing visible |
| T | 1 | 91.1 | 21.7 | 13.6 | 4 | nothing visible |
| T | 1 | 130.3 | 24.32 | 14.7 | 9 | nothing visible |
| T | 1 | 223.8 | 34.67 | 17.2 | 3 | nothing visible |
| T | 1 | 344.7 | 39.05 | 16.3 | 4 | dust |
| T | 1 | 253.3 | 43.54 | 13.9 | 5 | nothing visible |
| T | 1 | 6.5 | 50.35 | 16 | 3 | dust |
| T | 1 | 151.6 | 52.37 | 13.8 | 9 | nothing visible |
| T | 1 | 54.8 | 53.57 | 13.4 | 8 | not found again |
| T | 2 | 298.1 | 5.33 | 15.3 | 3 | lint |
| T | 2 | 323 | 10.66 | 14.4 | 9 | dust |
| T | 2 | 78 | 13.06 | 14.8 | 11 | nothing visible |
| T | 2 | 40.6 | 16.9 | 14.9 | 9 | dust |
| T | 2 | 38.6 | 23.75 | 14.3 | 9 | not found again |
| T | 2 | 355.5 | 30.73 | 12.5 | 10 | nothing visible |
| T | 2 | 34.6 | 34.33 | 14.3 | 10 | dust |
| T | 2 | 268.9 | 43 | 15.5 | 8 | nothing visible |
| T | 2 | 43.3 | 43.53 | 14.9 | 5 | nothing visible |
| T | 2 | 36.8 | 45.72 | 12.5 | 3 | not found again |
| T | 2 | 263.1 | 53.01 | 23 | 7 | not found again |
| T | 2 | 160.7 | 54.49 | 16.7 | 10 | dust |
| T | 3 | 55.6 | 3.21 | 12.4 | 7 | not found again |
| T | 3 | 247.7 | 16.16 | 22.7 | 9 | nothing visible |
| T | 3 | 53.8 | 37.71 | 17 | 8 | nothing visible |
| T | 3 | 53.1 | 40.4 | 13.9 | 9 | nothing visible |
| T | 3 | 125.5 | 46.45 | 15.1 | 3 | not found again |
| T | 3 | 281.4 | 57.02 | 16.7 | 8 | nothing visible |
| T | 4 | 269.2 | 1.57 | 12.4 | 4 | lint |
| T | 4 | 293.4 | 8.9 | 12.7 | 9 | dust |
| T | 4 | 257.7 | 18.41 | 16 | 3 | nothing visible |
| T | 4 | 80.8 | 20.93 | 14.6 | 8 | not found again |
| T | 4 | 83.2 | 29.4 | 16.5 | 4 | nothing visible |
| T | 4 | 257.7 | 30.99 | 19.4 | 6 | dust |
| T | 4 | 189.6 | 41.36 | 12.6 | 10 | nothing visible |
| T | 4 | 290.1 | 43.37 | 14.6 | 3 | nothing visible |
| T | 4 | 326.7 | 49.32 | 13.9 | 8 | nothing visible |
| T | 4 | 177.2 | 54.05 | 20.2 | 8 | nothing visible |
| T | 5 | 98.1 | 11.99 | 13.9 | 6 | nothing visible |
| T | 5 | 313 | 19.28 | 13.3 | 6 | dust |
| T | 5 | 350.7 | 26.25 | 18.6 | 11 | dust |
| T | 5 | 173.3 | 33.81 | 13.7 | 5 | nothing visible |
| T | 5 | 137.7 | 43.08 | 14.4 | 9 | lint |
| T | 5 | 145.4 | 47.05 | 15.5 | 4 | nothing visible |
| T | 5 | 337.6 | 59.34 | 17 | 6 | dust |
| R | 1 | 281.7 | 5.65 | 12.1 | 7 | lint |
| R | 1 | 278.8 | 7.93 | 16.9 | 3 | nothing visible |
| R | 1 | 339.7 | 8.28 | 15 | 11 | lint |
| R | 1 | 100.8 | 8.36 | 17.3 | 11 | not found again |
| R | 1 | 214.1 | 18.78 | 15.8 | 10 | lint |
| R | 1 | 13.7 | 24.12 | 16.3 | 10 | not found again |
| R | 1 | 182.9 | 27.02 | 16.9 | 10 | nothing visible |
| R | 1 | 60.7 | 30.53 | 16.3 | 4 | not found again |
| R | 1 | 51.2 | 32.88 | 12 | 6 | nothing visible |
| R | 1 | 142 | 40.1 | 16.4 | 7 | nothing visible |
| R | 1 | 74.2 | 41.31 | 13.8 | 11 | not found again |
| R | 1 | 284 | 43.64 | 16.8 | 10 | nothing visible |
| R | 1 | 194.1 | 50.73 | 12.2 | 5 | nothing visible |

… (58 more rows in the original file)

## C3\_component\_datasheets.pdf

[Open the file](inputs/C3_component_datasheets.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
C3 component data sheets, page 1
Halden HX-16T line scan camera
16,384 pixel multi-line camera for wide web and flat panel inspection
Pixels
16,384 across, 4 lines
Pixel size
5.0 µm × 5.0 µm
Sensor length
81.9 mm
Maximum line rate
100 kHz in every line mode
Maximum exposure
Line period less 1.5 µs
Output
8, 10 or 12 bit
Interface
CoaXPress CXP-12, 4 connections
Trigger
Encoder line trigger required in 2-line and 4-line modes
Lens mount
M95 × 1
Body
100 × 100 mm face, 70 mm deep behind the sensor including connectors
Power
24 V DC, 22 W
Protection
IP40
Approvals
CE, FCC, UKCA
Response at 630 nm, gain 1.0, 8 bit
Line mode
1-line
2-line
4-line
DN per nJ/cm²
150
300
600
In 2-line and 4-line modes the same strip of the object is exposed on successive lines and the charge is summed in the camera. Exposure
time is set per line. Halden Imaging data sheet DS-HX16T rev 4.

--- page 2 of 3 ---
C3 component data sheets, page 2
Halden HX-8S line scan camera
8,192 pixel single-line camera for general inspection
Pixels
8,192, single line
Pixel size
7.0 µm × 7.0 µm
Sensor length
57.3 mm
Maximum line rate
42 kHz
Maximum exposure
Line period less 1.5 µs
Output
8 or 10 bit
Interface
Camera Link HS
Response at 630 nm, gain 1.0, 8 bit
294 DN per nJ/cm²
Lens mount
M72 × 0.75
Body
80 × 80 mm face, 70 mm deep behind the sensor including connectors
Power
24 V DC, 11 W
Protection
IP40
Approvals
CE, FCC, UKCA
Halden Imaging data sheet DS-HX8S rev 7.

--- page 3 of 3 ---
C3 component data sheets, page 3
Brandt LS line scan lenses
Low-distortion lenses for large sensors
LS 80
LS 95
Focal length
80 mm
95 mm
Image circle
62 mm
90 mm
Magnification range
0.10 to 0.35
0.15 to 0.35
Aperture, marked at infinity
f/4 to f/16, click stops: 4, 5.6, 8, 11,
16
f/4 to f/16, click stops: 4, 5.6, 8, 11,
16
Transmission at 630 nm
0.88
0.88
Distortion
under 0.05 %
under 0.05 %
Mount
M72 × 0.75
M95 × 1
Brandt Optik catalog extract, page 41.
Lumiere Bay LB-1600 line light
Continuous LED line light for transmitted or reflected use
Lit length
1,600 mm
Housing
85 mm wide × 120 mm high × 1,720 mm long
Wavelength
630 nm, ±10 nm
Drive
0 to 100 %, output proportional to drive
Working distance
30 to 90 mm from housing face to film
Uniformity
±8 % over the lit length
Cooling
Fan, filtered, rear face
Power
48 V DC, 620 W at 100 %
Protection
IP54
Approvals
CE, UL 8750
Lumiere Bay data sheet LB-series rev 2.
```

## C3\_concept\_notes\_Hughes.docx

[Open the file](inputs/C3_concept_notes_Hughes.docx) · Word document, 37 KB

Logan Hughes, March 13, 2026. For Marcus.

#### Three ways to build it

|                        | **Concept 1**               | **Concept 2**    | **Concept 3**    |
|------------------------|-----------------------------|------------------|------------------|
| Cameras                | 4 × Halden HX-16T           | 4 × Halden HX-8S | 7 × Halden HX-8S |
| Object pixel           | 22 µm                       | 44 µm            | 26 µm            |
| Lens                   | Brandt LS 95                | Brandt LS 80     | Brandt LS 80     |
| Film to back of camera | 700 mm                      | 746 mm           | 549 mm           |
| Light                  | Lumiere Bay LB-1600, 630 nm | Same             | Same             |
| Image PCs              | 2                           | 1                | 2                |

Aperture, light level and HX-16T line mode are still to be set for all three. Cameras sit side by side across the web, all on one frame. I kept 10 mm of overlap between neighbors, plus the wander.

#### Where the light goes

Transmitted light (T) needs a free span, so station N or M on Dwight’s survey. Reflected light (R) at this angle only works where the film is held on a roll, so station R. Off a roll, a small tilt in the film throws the reflection out of the lens. N, M and R are about 110 mm, 1,500 mm and 3,000 mm past roller R22.

I have drawn all three concepts at station M with transmitted light. It has clear access from both sides and nothing overhead, so it is the easiest place to service.

#### Bench trial, March 3

Tammy and I ran 60 m of C3 film on the rewind stand with the loan HX-16T at 22 µm. The file has 88 defects that are big enough to count under R3, and we ran them five times in each light. At a threshold of 18 DN in transmitted light we caught 426 of 440, or 96.8 %. The lower 95 % confidence limit on that is 95.1 %, so as I read it R4 is met. We had 5 false flags in the five passes. At 25 DN there were none.

Reflected light was worse overall: 335 of 440 at the same threshold.

#### Shop practice on light level

We keep the raw background at 110 DN or more at gain 1.0 before flat field, and under about 230 so nothing clips. Below 110 the noise comes up with the correction and the thresholds from the bench no longer mean much.

#### My vote

Concept 1 at station M, in July. The HX-16T delivery is long (see the vendor email). If that worries us, Concept 3 uses cameras that are on the shelf, keeps nearly the same pixel and gets us to the July shutdown.

## C3\_site\_survey\_2026-02-24.pdf

[Open the file](inputs/C3_site_survey_2026-02-24.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Elevation, operator side, dryer exit to R23
Upper Falls Vision Systems, for Bay Coated Films, Webster NY
UFVS-C3-SK01  sheet 1 of 3   D. Peters  Feb 24, 2026   scale 1:20   mm
floor
hoist beam, underside 1,650 above web
DRYER 3
exit face
exhaust duct, underside 760 above web
cable tray, top 210 below web
R22
R23
to rewind
web, coated side up
N
M
R
limit of Class I, Division 2, Group D area
(dryer exit), per BCF drawing E-310
900
1,010
1,525
2,400
3,900
1,650
760

--- page 2 of 3 ---
Station N, detail at R22
Upper Falls Vision Systems, for Bay Coated Films, Webster NY
UFVS-C3-SK01  sheet 2 of 3   D. Peters  Feb 24, 2026   scale 1:5   mm
exhaust duct (drawn 260 low to fit the sheet; true underside 760 above web)
R22
120 dia
cable tray
N
110
210
web, coated side up, running left to right

--- page 3 of 3 ---
Survey notes
Upper Falls Vision Systems, for Bay Coated Films, Webster NY
UFVS-C3-SK01  sheet 3 of 3   D. Peters  Feb 24, 2026   scale none   mm
Notes to the survey
1. Measured with Melissa Nichols on Tuesday, February 24, 2026, between 9:30 and 1:00. Horizontal dimensions are from the dryer exit face. The web is level
from the dryer to R23.
2. Web height was recorded with a laser displacement sensor at the web center line, 200 readings a second for 10 seconds per run. Zero is the web standing still
under tension at each station. Runs H01 to H03 are station N, H04 to H06 station M and H07 to H09 station R, each at 45, 60 and 75 m/min on coated product.
Tension was 180 N throughout. 75 m/min is as fast as the drives will go.
3. A splice went through at about 6.4 seconds in run H03. Operators cut splices out at the slitter.
4. No height runs were taken anywhere except N, M and R.
5. R22 and R23 are both 120 mm diameter, driven, 0.02 mm runout. R23 is matt black chrome and is wrapped 90 degrees.
6. The frame can stand on the floor on both sides of the web anywhere between R22 and R23. There is a 1.1 m aisle on the operator side and 0.8 m on the drive
side.
7. Compressed air (6 bar, dry, oil free) and 480 V are available at column C7, about 4 m from R22. Plant network drop is at the same column.
8. BCF requires a permit for hand tools and laptops near the dryer exit. Melissa arranged ours on the day.
Station
From dryer
Clear above web
Clear below web
Web
N
1,010
760 to duct
210 to tray
free span
M
2,400
1,650 to hoist beam
210 to tray
free span
R
3,900
1,650 to hoist beam
on roll
held on R23
```

## C3\_task\_hours.xlsx

[Open the file](inputs/C3_task_hours.xlsx) · Excel workbook, 6 KB

**Sheet: Task hours**

| C3 web inspection: task list and hours |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each person gave their own hours on March 11. Straight hours, nothing added on top. Written for Concept 1. |   |   |   |   |   |   |   |   |   |
| Task | What | Needs first | Liam | Logan | Cheyenne | Dwight | Tammy | Outside time | Notes |
| 10 | Optical layout and camera, lens, light order specs | Order from BCF |   | 36 |   |   |   |   |   |
| 20 | Buy cameras, lenses, lights | 10 |   |   |   |   |   | See vendor email |   |
| 30 | Mounting frame and enclosure design | 10 |   |   |   | 76 |   |   | Standard IP65 enclosures |
| 40 | Frame fabrication | 30 |   |   |   |   |   | 5 weeks | Outside shop, Gates |
| 50 | Electrical design, encoder, line signals | 10 |   |   | 60 |   |   |   |   |
| 60 | Panel and harness build | 50 |   |   |   |   | 56 |   |   |
| 70 | Acquisition and four-camera stitching | 10 | 130 |   |   |   |   |   | Loan camera is enough to develop on |
| 80 | Detection and classification recipes | 70 | 90 | 70 |   |   |   |   |   |
| 90 | Roll map, operator screen, link to BCF quality database | 70 | 100 |   |   |   |   |   |   |
| 100 | Integration and shop acceptance run | 20, 40, 60, 80, 90 | 36 | 24 | 24 | 8 | 40 | 1 week | All cameras on the frame |
| 110 | Install on C3 | 100; line down | 16 |   | 24 | 28 | 28 | 1 week |   |
| 120 | Commissioning and site acceptance | 110; line running | 60 | 50 | 16 |   |   |   | Duration depends on BCF production |
|   | Total |   | 432 | 180 | 124 | 112 | 124 |   |   |
|   | Concept 2: same hours as Concept 1. |   |   |   |   |   |   |   |   |
|   | Concept 3: add 40 h to task 70 and 16 h to task 100, both Liam, for three more cameras. |   |   |   |   |   |   |   |   |

## C3\_web\_height\_runs\_2026-02-24.csv

[Open the file](inputs/C3_web_height_runs_2026-02-24.csv) · CSV table, 393 KB

| run | station | line\_speed\_m\_min | t\_s | web\_height\_mm |
|---|---|---|---|---|
| H01 | N | 45 | 0.000 | -0.013 |
| H01 | N | 45 | 0.005 | -0.030 |
| H01 | N | 45 | 0.010 | -0.007 |
| H01 | N | 45 | 0.015 | 0.022 |
| H01 | N | 45 | 0.020 | 0.052 |
| H01 | N | 45 | 0.025 | 0.086 |
| H01 | N | 45 | 0.030 | 0.117 |
| H01 | N | 45 | 0.035 | 0.121 |
| H01 | N | 45 | 0.040 | 0.128 |
| H01 | N | 45 | 0.045 | 0.080 |
| H01 | N | 45 | 0.050 | 0.022 |
| H01 | N | 45 | 0.055 | -0.039 |
| H01 | N | 45 | 0.060 | -0.077 |
| H01 | N | 45 | 0.065 | -0.091 |
| H01 | N | 45 | 0.070 | -0.089 |
| H01 | N | 45 | 0.075 | -0.052 |
| H01 | N | 45 | 0.080 | -0.009 |
| H01 | N | 45 | 0.085 | 0.016 |
| H01 | N | 45 | 0.090 | 0.034 |
| H01 | N | 45 | 0.095 | 0.069 |
| H01 | N | 45 | 0.100 | 0.078 |
| H01 | N | 45 | 0.105 | 0.077 |
| H01 | N | 45 | 0.110 | 0.091 |
| H01 | N | 45 | 0.115 | 0.120 |
| H01 | N | 45 | 0.120 | 0.139 |
| H01 | N | 45 | 0.125 | 0.158 |
| H01 | N | 45 | 0.130 | 0.158 |
| H01 | N | 45 | 0.135 | 0.120 |
| H01 | N | 45 | 0.140 | 0.072 |
| H01 | N | 45 | 0.145 | 0.019 |
| H01 | N | 45 | 0.150 | -0.045 |
| H01 | N | 45 | 0.155 | -0.090 |
| H01 | N | 45 | 0.160 | -0.127 |
| H01 | N | 45 | 0.165 | -0.096 |
| H01 | N | 45 | 0.170 | -0.068 |
| H01 | N | 45 | 0.175 | -0.031 |
| H01 | N | 45 | 0.180 | 0.003 |
| H01 | N | 45 | 0.185 | 0.024 |
| H01 | N | 45 | 0.190 | 0.026 |
| H01 | N | 45 | 0.195 | 0.033 |
| H01 | N | 45 | 0.200 | 0.039 |
| H01 | N | 45 | 0.205 | 0.034 |
| H01 | N | 45 | 0.210 | 0.044 |
| H01 | N | 45 | 0.215 | 0.069 |
| H01 | N | 45 | 0.220 | 0.072 |
| H01 | N | 45 | 0.225 | 0.071 |
| H01 | N | 45 | 0.230 | 0.041 |
| H01 | N | 45 | 0.235 | -0.006 |
| H01 | N | 45 | 0.240 | -0.066 |
| H01 | N | 45 | 0.245 | -0.118 |
| H01 | N | 45 | 0.250 | -0.152 |
| H01 | N | 45 | 0.255 | -0.160 |
| H01 | N | 45 | 0.260 | -0.132 |
| H01 | N | 45 | 0.265 | -0.083 |
| H01 | N | 45 | 0.270 | -0.042 |
| H01 | N | 45 | 0.275 | 0.009 |
| H01 | N | 45 | 0.280 | 0.044 |
| H01 | N | 45 | 0.285 | 0.059 |
| H01 | N | 45 | 0.290 | 0.074 |

… (17,941 more rows in the original file)

## UFVS\_closed\_jobs.xlsx

[Open the file](inputs/UFVS_closed_jobs.xlsx) · Excel workbook, 6 KB

**Sheet: Closed jobs**

| Job | Customer | Type | Optics est | Optics act | Mech est | Mech act | Elec est | Elec act | Software est | Software act | Assembly est | Assembly act | Installed | Accepted | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2209 | Avon Closures | Single-part cell | 40 | 42 | 90 | 88 | 60 | 66 | 120 | 131 | 70 | 74 | 2022-09-12 | 2022-09-30 |   |
| 2217 | Flower City Laminates | Web, 2 cameras | 60 | 71 | 80 | 86 | 50 | 52 | 210 | 303 | 64 | 70 | 2023-01-23 | 2023-02-27 | Stitching at the overlap took three tries on site |
| 2305 | Ridgeway Dental Supply | Single-part cell | 30 | 28 | 60 | 63 | 44 | 40 | 95 | 99 | 48 | 50 | 2023-05-15 | 2023-05-26 |   |
| 2318 | Cobbs Hill Nonwovens | Web, 4 cameras | 80 | 88 | 110 | 121 | 70 | 78 | 300 | 468 | 90 | 96 | 2024-01-08 | 2024-02-26 | Contract programmer for ten weeks. Liam spent about six of them bringing him up to speed |
| 2402 | Avon Closures | Single-part cell | 24 | 25 | 50 | 48 | 40 | 43 | 90 | 94 | 44 | 41 | 2024-04-22 | 2024-05-03 | Repeat of 2209 |
| 2411 | Letchworth Fasteners | Single-part cell | 36 | 40 | 84 | 95 | 52 | 50 | 140 | 158 | 66 | 72 | 2024-09-09 | 2024-10-04 |   |
| 2426 | Flower City Laminates | Web, 3 cameras | 64 | 70 | 90 | 93 | 56 | 60 | 240 | 354 | 70 | 73 | 2025-03-17 | 2025-04-28 | Second line. Reused 2217 frame. Most of the overrun was false flags on site |
| 2503 | Ridgeway Dental Supply | Single-part cell | 28 | 30 | 66 | 70 | 46 | 49 | 110 | 121 | 52 | 55 | 2025-08-18 | 2025-09-05 |   |

## UFVS\_workload\_2026.xlsx

[Open the file](inputs/UFVS_workload_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Read me**

| Upper Falls Vision Systems: workload, April 2026 to January 2027 |   |
|---|---|
| Kept by Bonnie. Last updated Monday, March 16, 2026. |   |
| Capacity | Hours each person can put on customer jobs that week, after vacation, holidays, quoting, training and shop time. This is what we really get, not 40. |
| Committed | Hours already promised to live jobs. Dates on all of these are in signed orders. |
| Liam Thomas | Vision software. Wrote our image acquisition and camera stitching library and is the only one who maintains it. Named lead on 2604 and 2607. |
| Logan Hughes | Optics and applications. Can set up and tune inspection recipes; does not write code. |
| Cheyenne Estrada | Controls and electrical. PLC and panel design. |
| Dwight Peters | Mechanical design. |
| Tammy Chavez | Assembly, wiring, shop and field install. |
| Marcus Guzman | Engineering manager. Not loaded here. |
| Weeks run Monday to Friday and are labelled by the Monday. |   |

**Sheet: Capacity**

| Person | 2026-04-06 | 2026-04-13 | 2026-04-20 | 2026-04-27 | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 | 2026-07-13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Liam Thomas | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 26 | 32 | 32 | 32 | 32 | 26 | 32 | 32 |
| Logan Hughes | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 24 | 30 | 30 | 30 | 30 | 24 | 30 | 30 |
| Cheyenne Estrada | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 24 | 30 | 30 | 30 | 30 | 0 | 30 | 30 |
| Dwight Peters | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 26 | 32 | 32 | 32 | 32 | 26 | 32 | 32 |
| Tammy Chavez | 34 | 0 | 34 | 34 | 34 | 34 | 34 | 27 | 34 | 34 | 34 | 34 | 27 | 34 | 34 |

… (more columns in the original file)

**Sheet: Committed**

| Person | Job | Description | 2026-04-06 | 2026-04-13 | 2026-04-20 | 2026-04-27 | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Liam Thomas | SUP | Warranty and support calls | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Liam Thomas | 2531 | Batavia closures cell | 14 | 14 | 14 | 14 | 14 | 14 | 6 | 6 | 6 |   |   |   |   |
| Liam Thomas | 2604 | Geneva glass tubing gauge | 6 | 6 | 6 | 6 | 6 | 6 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Liam Thomas | 2607 | Syracuse tray reader |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Logan Hughes | SUP | Warranty and support calls | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Logan Hughes | 2604 | Geneva glass tubing gauge | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |   |   |   |   |
| Logan Hughes | 2607 | Syracuse tray reader |   |   |   |   |   |   |   |   |   |   |   | 10 | 10 |
| Cheyenne Estrada | SUP | Warranty and support calls | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |   |
| Cheyenne Estrada | 2531 | Batavia closures cell | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 |   |   |   |   |   |
| Cheyenne Estrada | 2609 | Henrietta connector rig |   |   |   |   |   |   |   |   |   | 14 | 14 | 14 |   |
| Dwight Peters | 2604 | Geneva glass tubing gauge | 12 | 12 | 12 | 12 | 6 | 6 |   |   |   |   |   |   |   |
| Dwight Peters | 2609 | Henrietta connector rig |   |   |   |   |   |   | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| Dwight Peters | SUP | Warranty and support calls | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Tammy Chavez | 2531 | Batavia closures cell | 12 |   | 12 | 12 | 12 | 12 | 12 | 12 | 12 |   |   |   |   |
| Tammy Chavez | 2604 | Geneva glass tubing gauge |   |   |   |   |   |   |   |   |   | 10 | 10 | 10 | 10 |
| Tammy Chavez | SUP | Warranty and support calls | 4 |   | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |

… (more columns in the original file)
