# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRPS\_Shop\_Records\_Oct2026.xlsx

[Open the file](output/LRPS_Shop_Records_Oct2026.xlsx) · Excel workbook, 61 KB

**Sheet: Read Me**

- LICK RUN PIPE SURVEY, INC.  SHOP RECORDS
- Closed through 10/31/2026 (J. Jacobs, for B. Ellis). November POs not entered yet.
- One book for the equipment, the bench tickets and the parts crib. Every month end: post the tickets, post the slips, post the count, bring the register up to date, then rebuild PM Due and Reorder for the coming month. Save as a new file with the month in the name and leave last month's alone.
- Equipment
- Meter is total hours (crawlers, cameras) or total feet (reels) as of the last day of the month: last close plus the daily truck log. Stand time in the shop does not count.
- The hour meter on a crawler lives on the main board. New board, meter starts over at 0. Put the old total in Meter offset. Display + offset = total. The log and the register always carry the total.
- A PM-B includes everything in a PM-A, so it resets both. Outside cal counts from the date on the cert, not the day it came back.
- Last leak test changes any time a housing was opened and tested. Reel cable length comes down by every cut-back.
- Location and status are where things stand on the last day of the month.
- Service Log
- One line per ticket. Gas meter tickets get a line per meter. No gaps in the numbers, so a VOID gets a line too.
- Code the root cause, not what the operator saw. Codes are on the Setup tab.
- A ticket that carries over stays on its own line. Update the line, don't add another.
- Ledger and Parts
- Anything drawn from the crib or put back gets a ledger line, dated the day it was drawn or put back. Parts out of a truck kit are not posted: they left the crib when the kit was stocked.
- Receipts go in on the day the box came in, in stock units (each), not vendor packs.
- Count governs. Post the difference as ADJ, dated the day of the count. Say why if you can find out. Any single adjustment over \$50 gets a line in Close Notes.
- Unit cost is the PO price of the last lot received. On hand, On order and Value on the Parts tab figure themselves from the Ledger and the PO Log.
- If a vendor changes a part number, change Mfr PN, keep our item number, and put the old PN in the note.
- PO Log
- Frances enters the PO. We fill in the received columns. If a line comes in two boxes, total the quantity, use the later date and show both slip numbers.
- PM Due
- Coming month only. An asset is on the list if its calendar date falls on or before the last day of that month, or if the hours/feet it has left are no more than what it ran in the month just closed.
- Overdue work stays on with its original date. If PM-A and PM-B both come up, list it once as PM-B at the earlier date. Skip RMA and RT. If only the meter puts it on, still show the calendar date and mark it Meter.
- Reorder
- List a part when on hand plus on order is at or below Min. Bring it up to Max, rounded up to full packs. Min 0 / Max 0 means buy as needed. One block per vendor so Frances can cut POs straight from it.

**Sheet: Setup**

| Service codes (root cause) |   |   |   |
|---|---|---|---|
| Code | Use for |   |   |
| WI | Water intrusion: shaft seal, O-ring, housing leak |   |   |
| DT | Drive train wear or failure in normal use: motor, gearbox, chain, axle, bearing |   |   |
| EC | Electrical connection: cable, termination, connector, pigtail, slip ring, wiring |   |   |
| EB | Electronics: boards, power supplies, fans, firmware |   |   |
| LT | Lighting: LED rings and boards |   |   |
| OP | Camera optics and mechanism: pan, tilt, focus, window, leveling |   |   |
| OD | Outside damage: snagged, struck, broken by something in the line |   |   |
| PM | Preventive maintenance, A or B |   |   |
| CAL | Calibration |   |   |
| ADM | Kit restock, voids, paperwork |   |   |
| Equipment status |   |   |   |
| Code | Meaning |   |   |
| IS | In service on a truck, or shop test gear in use |   |   |
| SP | Spare, ready to go |   |   |
| DN | Down |   |   |
| RMA | Out at the factory |   |   |
| RT | Retired |   |   |
| Ledger types |   |   |   |
| Type | Meaning |   |   |
| CNT | Opening count, 7/1/2026 |   |   |
| RCV | Received on a PO (+) |   |   |
| ISS | Drawn from crib (-) |   |   |
| RET | Put back in crib (+) |   |   |
| ADJ | Count adjustment (+/-) |   |   |
| PM and calibration intervals (whichever comes first) |   |   |   |
| Type | Service | Days | Meter |
| Crawler | PM-A | 90 | 150 |
| Crawler | PM-B, reseal | 365 | 1200 |
| Camera | PM-A | 90 | 250 |
| Camera | PM-B, reseal | 365 |   |
| Cable reel | PM-A | 90 | 60000 |
| Cable reel | PM-B, slip ring and bearings | 365 |   |
| Control unit | PM-A | 180 |   |
| Lateral launcher | PM-A | 90 |   |
| 4-gas meter | CAL | 90 |   |
| Test equipment (TE) | CAL, outside lab | 365 |   |
| Initials |   |   |   |
| Who | Name |   |   |
| BE | Bruce Ellis, lead technician |   |   |
| JJ | Jamal Jacobs, equipment technician |   |   |
| FE | Frances Estrada, office and purchasing |   |   |

**Sheet: Equipment**

| Equipment register as of 10/31/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset | Type | Make / model | Serial | In service | Location | Status | Meter (total) | Unit | Meter offset | Last PM-A or cal | Meter at PM-A | Last PM-B | Meter at PM-B | Last leak test | Firmware |
| CR-01 | Crawler | Kestrel CX-150 | K150-18-0442 | 2018-04-11 | T1 | IS | 6501.6 | hr |   | 2026-10-20 | 6464 | 2026-10-20 | 6464 | 2026-10-20 | 3.6.0 |
| CR-02 | Crawler | Kestrel CX-225 | K225-20-0117 | 2020-03-02 | T2 | IS | 5210.3 | hr | 3140.2 | 2026-10-05 | 5116.6 | 2026-04-20 | 4502.6 | 2026-08-07 | 4.1.8 |
| CR-03 | Crawler | Kestrel CX-225 | K225-21-0203 | 2021-06-14 | T3 | IS | 3948.7 | hr |   | 2026-10-29 | 3944.7 | 2026-02-11 | 3002.3 | 2026-02-11 | 4.1.8 |
| CR-04 | Crawler | Kestrel CX-225 | K225-22-0268 | 2022-05-09 | T4 | IS | 2234.2 | hr | 2219.5 | 2026-09-17 | 2184.2 | 2026-09-17 | 2184.2 | 2026-10-14 | 4.2.1 |
| CR-05 | Crawler | Kestrel CX-225 | K225-20-0121 | 2020-03-02 | SHOP | SP | 3006.5 | hr |   | 2026-10-09 | 2997.5 | 2025-11-20 | 2790.4 | 2026-10-09 | 4.1.8 |
| CR-06 | Crawler | Kestrel CX-150 | K150-16-0309 | 2016-09-06 | SHOP | DN | 7226.4 | hr |   | 2026-08-11 | 7204.8 | 2026-03-17 | 7166.1 | 2026-03-17 | 3.6.0 |
| CA-01 | Camera | Kestrel PT-60 | P60-22-1180 | 2022-05-09 | T1 | IS | 3512.7 | hr |   | 2026-10-26 | 3493.4 | 2026-02-19 | 2688.4 | 2026-09-29 | 2.4 |
| CA-02 | Camera | Kestrel PT-60 | P60-21-1066 | 2021-06-14 | Kestrel | RMA | 4388.5 | hr |   | 2026-08-20 | 4208.2 | 2026-05-26 | 3960.5 | 2026-08-05 | 2.4 |
| CA-03 | Camera | Kestrel PT-60 | P60-23-1254 | 2023-08-21 | T3 | IS | 2846.8 | hr |   | 2026-10-14 | 2795.5 | 2025-12-03 | 1745 | 2025-12-03 | 2.5 |
| CA-04 | Camera | Kestrel PT-60 | P60-20-0988 | 2020-03-02 | T4 | IS | 3586.3 | hr |   | 2026-08-24 | 3468.4 | 2025-11-12 | 2790.6 | 2026-10-06 | 2.4 |
| CA-05 | Camera | Kestrel PT-60 | P60-20-0991 | 2020-03-02 | T2 | IS | 3568.2 | hr |   | 2026-08-31 | 3518.4 | 2026-06-09 | 3518.4 | 2026-06-09 | 2.4 |
| CA-06 | Camera | Kestrel PT-60 | P60-18-0714 | 2018-04-11 | SHOP | SP | 5210.9 | hr |   | 2026-07-22 | 5210.9 | 2026-01-21 | 5188 | 2026-01-21 | 2.2 |
| RL-01 | Cable reel | Kestrel AR-1000 | R10-18-0071 | 2018-04-11 | T1 | IS | 1524596 | ft |   | 2026-10-09 | 1504487 | 2026-01-28 |   |   |   |
| RL-02 | Cable reel | Kestrel AR-1000 | R10-20-0112 | 2020-03-02 | T2 | IS | 1313887 | ft |   | 2026-10-22 | 1304902 | 2026-04-07 |   |   |   |
| RL-03 | Cable reel | Kestrel AR-1000 | R10-21-0140 | 2021-06-14 | T3 | IS | 1000148 | ft |   | 2026-09-09 | 958346 | 2026-03-12 |   |   |   |
| RL-04 | Cable reel | Kestrel AR-1000 | R10-22-0166 | 2022-05-09 | T4 | IS | 508026 | ft |   | 2026-08-18 | 471947 | 2025-11-19 |   |   |   |
| CU-01 | Control unit | Kestrel RC-7 rack | RC7-18-055 | 2018-04-11 | T1 | IS |   |   |   | 2026-07-13 |   |   |   |   | 7.3 |
| CU-02 | Control unit | Kestrel RC-7 rack | RC7-20-081 | 2020-03-02 | T2 | IS |   |   |   | 2026-10-21 |   |   |   |   | 7.3 |
| CU-03 | Control unit | Kestrel RC-7 rack | RC7-21-096 | 2021-06-14 | T3 | IS |   |   |   | 2026-05-27 |   |   |   |   | 7.3 |
| CU-04 | Control unit | Kestrel RC-7 rack | RC7-22-109 | 2022-05-09 | T4 | IS |   |   |   | 2026-08-19 |   |   |   |   | 7.3 |
| LL-01 | Lateral launcher | Kestrel LX-2 | LX2-21-0037 | 2021-06-14 | SHOP | SP |   |   |   | 2026-10-27 |   |   |   | 2026-09-16 |   |
| GM-01 | 4-gas meter | Sentry Quad | SQ-70412 | 2023-03-05 | T1 | IS |   |   |   | 2026-10-07 |   |   |   |   |   |
| GM-02 | 4-gas meter | Sentry Quad | SQ-70413 | 2023-03-05 | T2 | IS |   |   |   | 2026-10-07 |   |   |   |   |   |
| GM-03 | 4-gas meter | Sentry Quad | SQ-81207 | 2024-09-12 | T3 | IS |   |   |   | 2026-10-07 |   |   |   |   |   |
| GM-04 | 4-gas meter | Sentry Quad | SQ-81209 | 2024-09-12 | T4 | IS |   |   |   | 2026-10-07 |   |   |   |   |   |
| TE-01 | Digital multimeter | Barlow 289T | BL-3390177 | 2021-11-02 | SHOP | IS |   |   |   | 2025-11-18 |   |   |   |   |   |
| TE-02 | Megohmmeter | Barlow 1550M | BL-2204518 | 2021-11-02 | SHOP | IS |   |   |   | 2026-10-26 |   |   |   |   |   |
| TE-03 | Leak test gauge set, 0-30 psi | Kestrel LT-30 | LT30-0218 | 2018-04-11 | SHOP | IS |   |   |   | 2026-02-09 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Service Log**

| Service log, July 2026 on (January to June is in the 2026 H1 book) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ticket | Opened | Closed | Asset | Truck | Meter (total) | Code | Problem / request | Work done | Leak test | Tech | Hours | Status |
| 26-118 | 2026-07-02 | 2026-07-02 | CR-03 | T3 | 3599.3 | OD | Operator reports crawler pulling left | RF wheel chunked on broken joint. Replaced wheel and pin. |   | JJ | 0.5 | Closed |
| 26-119 | 2026-07-07 | 2026-07-08 | CR-05 | SHOP | 2977 | PM | PM-A (spare) | PM-A. Wheels, chain, gear oil top-off. Ran on bench 20 min. |   | JJ | 2 | Closed |
| 26-120 | 2026-07-09 | 2026-07-09 | GM-01 | T1 |   | CAL | 90-day calibration, all four meters | Calibrated LEL/O2/CO/H2S. All in tolerance, stickers updated. |   | BE | 1.5 | Closed |
| 26-120 | 2026-07-09 | 2026-07-09 | GM-02 | T2 |   | CAL | 90-day calibration, all four meters | Calibrated LEL/O2/CO/H2S. All in tolerance, stickers updated. |   | BE |   | Closed |
| 26-120 | 2026-07-09 | 2026-07-09 | GM-03 | T3 |   | CAL | 90-day calibration, all four meters | Calibrated LEL/O2/CO/H2S. All in tolerance, stickers updated. |   | BE |   | Closed |
| 26-120 | 2026-07-09 | 2026-07-09 | GM-04 | T4 |   | CAL | 90-day calibration, all four meters | Calibrated LEL/O2/CO/H2S. All in tolerance, stickers updated. |   | BE |   | Closed |
| 26-121 | 2026-07-10 | 2026-07-10 | RL-02 | T2 | 1197083 | EC | Video snow when reel turns | Slip ring brushes worn to holder. New brush set, cleaned rings. |   | BE | 1.5 | Closed |
| 26-122 | 2026-07-13 | 2026-07-13 | CU-01 | T1 |   | PM | PM-A | PM-A. Filter, vacuumed rack, checked all terminals. |   | JJ | 1 | Closed |
| 26-123 | 2026-07-15 | 2026-07-15 | CR-02 | T2 | 4855.6 | PM | PM-A due by hours | PM-A. Both rear wheels at wear line, replaced. |   | JJ | 2.5 | Closed |
| 26-124 | 2026-07-16 | 2026-07-16 | CA-03 | T3 | 2533.1 | PM | PM-A | PM-A. New connector O-ring, N2 topped to 10 psi. |   | BE | 1 | Closed |
| 26-125 | 2026-07-20 | 2026-07-20 | CR-01 | T1 | 6178.2 | PM | PM-A due by hours | PM-A. Chain at 1.5% stretch, replaced. |   | BE | 2.5 | Closed |
| 26-126 | 2026-07-21 | 2026-07-21 | CR-03 | T3 | 3648.3 | PM | PM-A due by hours | PM-A. No findings. |   | JJ | 2 | Closed |
| 26-127 | 2026-07-22 | 2026-07-22 | CA-06 | SHOP | 5210.9 | PM | PM-A | PM-A. No findings. |   | JJ | 0.8 | Closed |
| 26-128 | 2026-07-23 | 2026-07-24 | LL-01 | SHOP |   | OP | Launch camera will not hold upright | Self-leveling pivot dirty. Cleaned, new port O-rings, light film of grease. |   | BE | 1.5 | Closed |
| 26-129 | 2026-07-27 | 2026-07-27 | T1 kit / T2 kit | T1/T2 |   | ADM | Truck kit restock | Restocked to kit list. |   | JJ | 0.5 | Closed |
| 26-130 | 2026-07-28 | 2026-07-28 | RL-03 | T3 | 922601 | PM | PM-A due by date | PM-A. Level wind pawl worn, replaced. |   | BE | 1.5 | Closed |
| 26-131 | 2026-07-29 | 2026-07-29 | LL-01 | SHOP |   | PM | PM-A | PM-A. Skid bearings rough, replaced. |   | JJ | 1.2 | Closed |
| 26-132 | 2026-08-03 | 2026-08-04 | CR-04 | T4 | 2119.5 | PM | PM-A due by date | PM-A. No findings. |   | JJ | 2 | Closed |
| 26-133 | 2026-08-05 | 2026-08-05 | CA-02 | T2 | 4155 | LT | Left bank of lights out | LED ring open on one string. Replaced ring, new window and port O-rings. | 10 psi, 15 min, OK | BE | 2 | Closed |
| 26-134 | 2026-08-06 | 2026-08-07 | CR-02 | T2 | 4935.6 | WI | Moisture alarm at MH 14 | LF shaft seal cut by wire. Dried out, both front seals and bearings, new cover O-ring. CR-05 covered T2. | 10 psi, 15 min, OK | BE | 4.5 | Closed |
| 26-135 | 2026-08-06 | 2026-08-06 | CA-01 | T1 | 3240 | PM | PM-A | PM-A. Wiped out and re-greased connector. |   | JJ | 1 | Closed |
| 26-136 | 2026-08-11 | 2026-08-11 | CR-06 | SHOP | 7204.8 | PM | PM-A (spare) | PM-A. Front wheels hard and cracked, fitted a new pair. |   | JJ | 2 | Closed |
| 26-137 | 2026-08-12 | 2026-08-12 | RL-01 | T1 | 1450421 | PM | PM-A | PM-A. No findings. |   | BE | 1 | Closed |
| 26-138 | 2026-08-14 | 2026-08-14 | CU-04 | T4 |   | EC | Rack dead on arrival | F3 blown, chafed lead to 24 V supply. Re-sleeved lead, new fuse, new relay. |   | BE | 1.5 | Closed |
| 26-139 | 2026-08-18 | 2026-08-18 | RL-04 | T4 | 471947 | PM | PM-A due by date | PM-A. No findings. |   | JJ | 1 | Closed |
| 26-140 | 2026-08-19 | 2026-08-19 | CU-04 | T4 |   | PM | PM-A | PM-A. Filter, terminals. |   | JJ | 1 | Closed |
| 26-141 | 2026-08-20 | 2026-08-20 | CA-02 | T2 | 4208.2 | PM | PM-A | PM-A. Pan motion a little notchy, watch it. |   | BE | 1 | Closed |
| 26-142 | 2026-08-21 | 2026-08-21 | RL-01 | T1 | 1459873 | EC | No comms to crawler, comes and goes | Conductor 4 broken at termination. Cut off 22 ft, new termination and grip. Footage counter re-zeroed. |   | BE | 3 | Closed |
| 26-143 | 2026-08-24 | 2026-08-24 | CA-04 | T4 | 3468.4 | PM | PM-A | PM-A. No findings. |   | JJ | 0.8 | Closed |
| 26-144 | 2026-08-24 | 2026-08-24 | RL-02 | T2 | 1245925 | PM | PM-A due by footage | PM-A. Level wind bearing noisy, replaced pair. |   | BE | 1.8 | Closed |
| 26-145 | 2026-08-25 | 2026-08-25 | GM-02 | T2 |   | ADM | VOID | VOID. Written on the wrong pad. |   | JJ | 0 | Void |
| 26-146 | 2026-08-26 | 2026-08-26 | CR-02 | T2 | 4998.4 | PM | PM-A due by hours | PM-A. Replaced axle shaft RR, spline worn. |   | JJ | 3 | Closed |
| 26-147 | 2026-08-28 | 2026-08-28 | T3 kit / T4 kit | T3/T4 |   | ADM | Truck kit restock | Restocked to kit list. |   | JJ | 0.5 | Closed |
| 26-148 | 2026-08-31 | 2026-08-31 | CA-05 | SHOP | 3518.4 | PM | PM-A (spare) | PM-A. No findings. |   | JJ | 0.8 | Closed |
| 26-149 | 2026-09-02 | 2026-09-02 | CR-01 | T1 | 6323.1 | PM | PM-A due by hours | PM-A. Chain and wheels good. RR axle shaft replaced. |   | BE | 2.5 | Closed |
| 26-150 | 2026-09-08 | 2026-09-08 | CA-04 | T4 | 3488.7 | OP | Out of focus past 10 ft | Window pitted from jetting. Replaced window and O-ring. | 10 psi, 15 min, OK | BE | 1.5 | Closed |
| 26-151 | 2026-09-08 | 2026-09-08 | CR-03 | T3 | 3789.3 | PM | PM-A due by hours | PM-A. Pigtail jacket split, replaced. |   | BE | 3 | Closed |
| 26-152 | 2026-09-09 | 2026-09-09 | RL-03 | T3 | 958346 | PM | PM-A, early, truck in the yard | PM-A. No findings. |   | JJ | 1 | Closed |
| 26-153 | 2026-09-14 | 2026-09-17 | CR-04 | SHOP | 2184.2 | PM | PM-B annual | PM-B. Full reseal, axle bearings and seals, gear oil change. CR-05 on T4 for the week. | 10 psi, 15 min, OK | BE | 9 | Closed |
| 26-154 | 2026-09-16 | 2026-09-16 | LL-01 | SHOP |   | LT | Aux light dim | Replaced LED board and head O-ring. | 5 psi, 10 min, OK | JJ | 1 | Closed |
| 26-155 | 2026-09-21 | 2026-09-21 | T1 kit / T3 kit | T1/T3 |   | ADM | Truck kit restock | Restocked to kit list. |   | JJ | 0.5 | Closed |
| 26-156 | 2026-09-22 | 2026-10-09 | CR-05 | SHOP | 2997.5 | DT | RH side locked up at MH 220, winched out | RH gearbox stripped, second gear. Pulled gearbox and RH axles. Gearbox on rush order. CR-04 back on T4. 10/8 fitted new RH gearbox, axles, seals, cover O-ring, fresh oil. Used 2 of the 4 bearings, 2 back to bin. PM-A done while open. | 10 psi, 15 min, OK | BE | 9 | Closed |
| 26-157 | 2026-09-25 | 2026-09-25 | CU-03 | T3 |   | EB | Overheat shutdown twice | Rack fan seized. Replaced fan and filter. |   | JJ | 1 | Closed |
| 26-158 | 2026-09-29 | 2026-09-29 | CA-01 | T1 | 3406.4 | EC | Pan works, no tilt | Two pins burned in bulkhead connector. Replaced connector, purged and charged. | 10 psi, 15 min, OK | BE | 3 | Closed |
| 26-159 | 2026-10-02 | 2026-10-02 | RL-03 | T3 | 976971 | EC | Picture tears and drops to black when crawler is loaded, worse past 400 ft | Conductor 2 low at crawler end, jacket nicked and wet at the grip. Cut off 38 ft, new termination, grip and heat shrink. Megger over 500 Mohm. Footage counter re-zeroed. |   | BE | 3 | Closed |
| 26-160 | 2026-10-05 | 2026-10-05 | CR-02 | T2 | 5116.6 | PM | PM-A due by hours | PM-A. Both rear wheels at wear line, replaced. |   | JJ | 2.5 | Closed |
| 26-161 | 2026-10-06 | 2026-10-06 | CA-04 | T4 | 3538.3 | LT | Right side of picture dark | One string dead on main LED ring. Replaced ring, new window and port O-rings. Purged and charged. | 10 psi, 15 min, OK | BE | 2 | Closed |
| 26-162 | 2026-10-07 | 2026-10-07 | GM-01 | T1 |   | CAL | 90-day calibration, all four meters | Zeroed in clean air, spanned on 58 L mix. As found within 5%. Passed, sticker updated. |   | JJ | 1.5 | Closed |
| 26-162 | 2026-10-07 | 2026-10-07 | GM-02 | T2 |   | CAL | 90-day calibration, all four meters | Zeroed in clean air, spanned on 58 L mix. As found within 5%. Passed, sticker updated. |   | JJ |   | Closed |
| 26-162 | 2026-10-07 | 2026-10-07 | GM-03 | T3 |   | CAL | 90-day calibration, all four meters | Zeroed in clean air, spanned on 58 L mix. CO read 91 on 100 ppm as found, spanned in. Passed, sticker updated. |   | JJ |   | Closed |
| 26-162 | 2026-10-07 | 2026-10-07 | GM-04 | T4 |   | CAL | 90-day calibration, all four meters | Zeroed in clean air, spanned on 58 L mix. As found within 5%. Passed, sticker updated. |   | JJ |   | Closed |
| 26-163 | 2026-10-09 | 2026-10-09 | RL-01 | T1 | 1504487 | PM | PM-A due by footage | PM-A. Slip ring brushes about half. No findings. |   | BE | 1 | Closed |
| 26-164 | 2026-10-12 | 2026-10-14 | CR-04 | T4 | 2219.5 | EB | Quit in the pipe at 212 ft. No drive, no telemetry | Main board dead, no 5 V rail. Replaced board (firmware 4.2.1), new cover O-ring and desiccant. Old board read 2,219.5, new one starts at 0. CR-06 covered T4. | 10 psi, 15 min, OK | BE | 4.5 | Closed |
| 26-165 | 2026-10-13 | 2026-10-13 | T1 kit / T2 kit | T1/T2 |   | ADM | Truck kit restock | Restocked to kit list. |   | JJ | 0.5 | Closed |
| 26-166 | 2026-10-14 | 2026-10-14 | CA-03 | T3 | 2795.5 | PM | PM-A due by date | PM-A. New connector O-ring, N2 topped from 9.5 to 10 psi. No findings. |   | BE | 1 | Closed |
| 26-167 | 2026-10-15 | 2026-10-15 | CU-02 | T2 |   | ADM | VOID | VOID. Truck went out on an emergency call before the PM. Done on 26-171. |   | JJ | 0 | Void |
| 26-168 | 2026-10-16 |   | CA-02 | T2 | 4388.5 | OP | Pan stalls at 90 deg and trips the overload | Pan gear train binding. Tried the crib pan motor, no change, motor back on shelf. Shipped to Kestrel 10/19, RMA K-26-3318, 4 weeks quoted. They will do the PM-A. CA-05 on T2 from noon 10/16. |   | BE | 2 | Open |
| 26-169 | 2026-10-19 | 2026-10-20 | CR-01 | T1 | 6464 | PM | PM-B annual | PM-B. Full reseal, axle bearings and seals, gear oil change. Old oil clean, no water. CR-05 covered T1 both days. | 10 psi, 15 min, OK | BE | 8.5 | Closed |

… (9 more rows in the original file)

**Sheet: Parts**

| Parts crib as of 10/31/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Item | Description | Mfr PN | Vendor | Bin | UOM | Pack | Min | Max | Unit cost | On hand | On order | Value | Used on / note |
| SE-001 | O-ring, AS568-012, NBR 70 | 2-012 N70 | Tri-Valley Bearing &amp; Seal | A-01 | EA | 25 | 50 | 150 | 0.09 | 151 | 0 | 13.59 | Light ports, PT-60 |
| SE-002 | O-ring, AS568-016, NBR 70 | 2-016 N70 | Tri-Valley Bearing &amp; Seal | A-02 | EA | 25 | 25 | 100 | 0.11 | 65 | 0 | 7.15 | LL launch arm; CU panel glands |
| SE-003 | O-ring, AS568-028, NBR 70 | 2-028 N70 | Tri-Valley Bearing &amp; Seal | A-03 | EA | 25 | 25 | 75 | 0.16 | 51 | 0 | 8.16 | Aux light head |
| SE-004 | O-ring, AS568-042, NBR 70 | 2-042 N70 | Tri-Valley Bearing &amp; Seal | A-04 | EA | 25 | 15 | 50 | 0.31 | 40 | 0 | 12.4 | Camera front window, PT-60 |
| SE-005 | O-ring, AS568-116, NBR 70 | 2-116 N70 | Tri-Valley Bearing &amp; Seal | A-05 | EA | 25 | 25 | 100 | 0.14 | 24 | 0 | 3.36 | Camera/crawler connector face |
| SE-006 | O-ring, AS568-152, NBR 70 | 2-152 N70 | Tri-Valley Bearing &amp; Seal | A-06 | EA | 10 | 10 | 30 | 0.58 | 23 | 0 | 13.34 | CX-150 top cover |
| SE-007 | O-ring, AS568-236, NBR 70 | 2-236 N70 | Tri-Valley Bearing &amp; Seal | A-07 | EA | 10 | 10 | 30 | 0.72 | 19 | 0 | 13.68 | CX-225 top cover |
| SE-010 | Shaft seal, 12x22x7 TC | TC12227N | Tri-Valley Bearing &amp; Seal | A-09 | EA | 1 | 6 | 24 | 3.85 | 12 | 8 | 46.2 | CX-150 axles (4 per crawler) |
| SE-011 | Shaft seal, 15x26x7 TC | TC15267N | Tri-Valley Bearing &amp; Seal | A-10 | EA | 1 | 12 | 32 | 4.35 | 32 | 0 | 139.2 | CX-225 axles (4 per crawler) |
| SE-012 | Reseal kit, PT-60 camera | 40-2260 | Kestrel Pipe Robotics | A-12 | EA | 1 | 1 | 3 | 86 | 2 | 0 | 172 | PM-B, cameras |
| SE-013 | Reseal kit, CX-150 | 40-1150 | Kestrel Pipe Robotics | A-13 | EA | 1 | 1 | 2 | 74.5 | 1 | 0 | 74.5 | PM-B, CR-01, CR-06. Shaft seals not in kit |
| SE-014 | Reseal kit, CX-225 | 40-1225 | Kestrel Pipe Robotics | A-14 | EA | 1 | 1 | 3 | 92 | 3 | 0 | 276 | PM-B, CR-02 to CR-05. Shaft seals not in kit |
| BR-001 | Ball bearing, 6001-2RS | 6001-2RS C3 | Tri-Valley Bearing &amp; Seal | B-01 | EA | 1 | 8 | 20 | 4.65 | 8 | 0 | 37.2 | CX-150 axles |
| BR-002 | Ball bearing, 6002-2RS | 6002-2RS C3 | Tri-Valley Bearing &amp; Seal | B-02 | EA | 1 | 8 | 24 | 5.2 | 13 | 0 | 67.6 | CX-225 axles |
| BR-003 | Ball bearing, 6203-2RS | 6203-2RS C3 | Tri-Valley Bearing &amp; Seal | B-03 | EA | 1 | 2 | 6 | 6.9 | 6 | 0 | 41.4 | Reel level wind |
| BR-004 | Ball bearing, 608-2RS | 608-2RS | Tri-Valley Bearing &amp; Seal | B-04 | EA | 10 | 10 | 30 | 1.35 | 20 | 0 | 27 | Level wind rollers, LL skid |
| BR-005 | Flange bearing, UCFL204-12, 3/4 in. | UCFL204-12 | Tri-Valley Bearing &amp; Seal | B-05 | EA | 1 | 1 | 2 | 18.4 | 2 | 0 | 36.8 | Reel drum shaft |
| DR-001 | Drive motor, 48 VDC, CX-150 | 40-1310 | Kestrel Pipe Robotics | B-11 | EA | 1 | 1 | 2 | 418 | 2 | 0 | 836 |   |
| DR-002 | Drive motor, 48 VDC, CX-225 | 40-1325 | Kestrel Pipe Robotics | B-12 | EA | 1 | 1 | 2 | 486 | 2 | 0 | 972 |   |
| DR-003 | Gearbox, RH, CX-225 | 40-1341 | Kestrel Pipe Robotics | B-13 | EA | 1 | 0 | 0 | 735 | 0 | 0 | 0 | Buy as needed |
| DR-004 | Gearbox, LH, CX-225 | 40-1342 | Kestrel Pipe Robotics | B-13 | EA | 1 | 0 | 0 | 735 | 1 | 0 | 735 | Buy as needed |
| DR-005 | Roller chain, #35, 10 ft box | 35-1R-10 | Tri-Valley Bearing &amp; Seal | B-14 | EA | 1 | 1 | 3 | 21.75 | 2 | 0 | 43.5 | Reel drive, CX-150 side drive |
| DR-006 | Connecting link, #35 | 35-CL | Tri-Valley Bearing &amp; Seal | B-15 | EA | 10 | 5 | 20 | 0.68 | 13 | 0 | 8.84 |   |
| DR-007 | Axle shaft, CX-150 | 40-1355 | Kestrel Pipe Robotics | B-16 | EA | 1 | 2 | 4 | 58 | 4 | 0 | 232 |   |
| DR-008 | Axle shaft, CX-225 | 40-1356 | Kestrel Pipe Robotics | B-17 | EA | 1 | 2 | 6 | 64 | 4 | 0 | 256 |   |
| DR-009 | Level wind pawl | 40-3107A | Kestrel Pipe Robotics | B-18 | EA | 1 | 2 | 5 | 17.25 | 5 | 0 | 86.25 | RL-01 to RL-04. Was 40-3107 |
| WH-001 | Wheel, 4 in. rubber, CX-150 | 40-1401 | Kestrel Pipe Robotics | C-01 | EA | 1 | 4 | 12 | 38.5 | 7 | 0 | 269.5 |   |
| WH-002 | Wheel, 6 in. rubber, CX-225 | 40-1402 | Kestrel Pipe Robotics | C-02 | EA | 1 | 6 | 16 | 55.5 | 12 | 0 | 666 |   |
| WH-003 | Wheel, 4-1/2 in. carbide grit, CX-225 | 40-1410 | Kestrel Pipe Robotics | C-03 | EA | 1 | 4 | 8 | 79 | 4 | 0 | 316 | Greasy/PVC lines |
| WH-004 | Wheel retaining pin, quick release | 40-1420 | Kestrel Pipe Robotics | C-04 | EA | 5 | 10 | 30 | 2.9 | 23 | 0 | 66.7 |   |
| EL-001 | Fuse, 5x20 mm, T5A 250 V | 0218005.HXP | Norwood Avenue Electronics | D-01 | EA | 10 | 20 | 60 | 0.52 | 7 | 0 | 3.64 | CU-01 to CU-04 |
| EL-002 | Fuse, ATC blade, 15 A | ATC-15 | Norwood Avenue Electronics | D-02 | EA | 25 | 20 | 75 | 0.24 | 9 | 0 | 2.16 | Truck rack |
| EL-003 | Main board, CX-225, rev C | 40-1610C | Kestrel Pipe Robotics | D-03 | EA | 1 | 0 | 0 | 1140 | 0 | 0 | 0 | Buy as needed |
| EL-004 | Slip ring brush set | 40-3120 | Kestrel Pipe Robotics | D-04 | EA | 1 | 2 | 4 | 46.5 | 3 | 0 | 139.5 | RL-01 to RL-04 |
| EL-005 | Cooling fan, 80 mm, 24 VDC | FD08025-24 | Norwood Avenue Electronics | D-05 | EA | 1 | 1 | 3 | 14.8 | 2 | 0 | 29.6 | CU-01 to CU-04 |
| EL-006 | Fan filter, 80 mm | FF-80 | Norwood Avenue Electronics | D-06 | EA | 5 | 5 | 15 | 1.6 | 14 | 0 | 22.4 | CU PM-A |
| EL-007 | Pan motor assembly, PT-60 | 40-2315 | Kestrel Pipe Robotics | D-07 | EA | 1 | 0 | 0 | 264 | 1 | 0 | 264 | Use up, then buy as needed |
| EL-008 | Relay, DPDT, 24 VDC | RY2S-24D | Norwood Avenue Electronics | D-08 | EA | 1 | 2 | 4 | 8.9 | 5 | 0 | 44.5 |   |
| CN-001 | Cable termination kit, 6-cond. | 40-3205 | Kestrel Pipe Robotics | D-11 | EA | 1 | 2 | 5 | 118 | 2 | 0 | 236 | Reel cable, crawler end |
| CN-002 | Pigtail, crawler rear, 8-pin | 40-1188 | Kestrel Pipe Robotics | D-12 | EA | 1 | 1 | 3 | 142 | 1 | 2 | 142 |   |
| CN-003 | Bulkhead connector, camera, 8-pin | 40-2188 | Kestrel Pipe Robotics | D-13 | EA | 1 | 1 | 2 | 96 | 2 | 0 | 192 |   |
| CN-004 | Contact pin, gold, #16 | 40-3211 | Kestrel Pipe Robotics | D-14 | EA | 25 | 25 | 75 | 0.85 | 56 | 0 | 47.6 |   |
| CN-005 | Dust cap, 8-pin | 40-1190 | Kestrel Pipe Robotics | D-15 | EA | 5 | 5 | 15 | 3.4 | 6 | 0 | 20.4 |   |
| CN-006 | Heat shrink, adhesive lined, 3/4 in. x 4 ft | HSA-075-4 | Norwood Avenue Electronics | D-16 | EA | 1 | 3 | 8 | 6.25 | 3 | 0 | 18.75 |   |
| CN-007 | Cable grip, Kevlar, strain relief | 40-3230 | Kestrel Pipe Robotics | D-17 | EA | 1 | 2 | 4 | 39 | 3 | 0 | 117 |   |
| LT-001 | LED ring, main, PT-60 | 40-2410 | Kestrel Pipe Robotics | D-21 | EA | 1 | 1 | 3 | 128 | 1 | 0 | 128 |   |
| LT-002 | LED board, aux light head | 40-2420 | Kestrel Pipe Robotics | D-22 | EA | 1 | 1 | 2 | 88 | 2 | 0 | 176 |   |
| LT-003 | Window, front, PT-60 | 40-2433 | Kestrel Pipe Robotics | D-23 | EA | 1 | 1 | 3 | 64.5 | 3 | 0 | 193.5 |   |
| LU-001 | O-ring lubricant, silicone, 5.3 oz | SL-53 | Tri-Valley Bearing &amp; Seal | E-01 | EA | 1 | 2 | 5 | 13.9 | 4 | 0 | 55.6 |   |
| LU-002 | Gear oil, synthetic ISO 220, 8 oz | GO220-8 | Tri-Valley Bearing &amp; Seal | E-02 | EA | 1 | 6 | 18 | 9.75 | 13 | 0 | 126.75 |   |
| LU-003 | Threadlocker, medium (blue), 50 ml | TLB-50 | Spring Grove Fastener Supply | E-03 | EA | 1 | 1 | 3 | 19.6 | 1 | 0 | 19.6 |   |
| LU-004 | Contact cleaner, 11 oz | CC-11 | Norwood Avenue Electronics | E-04 | EA | 1 | 4 | 12 | 8.4 | 7 | 0 | 58.8 |   |
| LU-005 | Nitrogen, 20 cu ft cylinder exchange | N2-20 | Ohio Basin Welding &amp; Gas | E-05 | EA | 1 | 1 | 3 | 27 | 1 | 0 | 27 | Leak test/purge |
| LU-006 | Dielectric grease, 5.3 oz | DG-53 | Norwood Avenue Electronics | E-06 | EA | 1 | 2 | 4 | 11.2 | 2 | 0 | 22.4 |   |
| LU-007 | Desiccant pack, 2 g | DP-2 | Norwood Avenue Electronics | E-07 | EA | 10 | 10 | 40 | 0.65 | 9 | 0 | 5.85 |   |
| LU-008 | Chain lube, aerosol, 12 oz | CL-12 | Tri-Valley Bearing &amp; Seal | E-08 | EA | 1 | 2 | 6 | 10.3 | 3 | 0 | 30.9 |   |
| LU-009 | Cal gas, 4-gas mix, 58 L | CG4-58 | Ohio Basin Welding &amp; Gas | E-09 | EA | 1 | 1 | 2 | 164 | 1 | 0 | 164 | GM-01 to GM-04 |
| LU-010 | Lens wipes, IPA, box of 100 | LW-100 | Norwood Avenue Electronics | E-10 | EA | 1 | 2 | 6 | 12.5 | 2 | 0 | 25 |   |

… (7 more rows in the original file)

**Sheet: Ledger**

| Parts ledger from the 7/1/2026 count |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Type | Item | Qty | Ref | Asset | By | Remark |
| 2026-07-01 | CNT | SE-001 | 78 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-002 | 71 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-003 | 52 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-004 | 43 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-005 | 72 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-006 | 24 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-007 | 22 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-010 | 7 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-011 | 20 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-012 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-013 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | SE-014 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | BR-001 | 14 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | BR-002 | 21 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | BR-003 | 5 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | BR-004 | 22 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | BR-005 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-001 | 1 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-002 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-003 | 0 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-004 | 1 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-005 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-006 | 17 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-007 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-008 | 5 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | DR-009 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | WH-001 | 9 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | WH-002 | 12 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | WH-003 | 8 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | WH-004 | 21 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-001 | 44 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-002 | 48 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-003 | 0 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-004 | 4 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-005 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-006 | 8 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-007 | 1 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | EL-008 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-001 | 4 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-002 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-003 | 1 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-004 | 64 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-005 | 12 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-006 | 7 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | CN-007 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LT-001 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LT-002 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LT-003 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-001 | 4 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-002 | 14 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-003 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-004 | 10 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-005 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-006 | 3 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-007 | 26 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-008 | 5 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-009 | 2 | Count 7/1 |   | BE | Opening count |
| 2026-07-01 | CNT | LU-010 | 5 | Count 7/1 |   | BE | Opening count |

… (239 more rows in the original file)

**Sheet: PO Log**

| Purchase orders, August 2026 on. Quantities and prices per each |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PO | Date | Vendor | Item | Description | Qty ordered | Unit cost | Qty rec'd | Date rec'd | Packing slip | Still open | Status | By |
| P26-041 | 2026-08-03 | Kestrel Pipe Robotics | DR-001 | Drive motor, 48 VDC, CX-150 | 1 | 418 | 1 | 2026-08-11 | KPR-50871 | 0 | Closed | FE |
| P26-041 | 2026-08-03 | Kestrel Pipe Robotics | DR-009 | Level wind pawl | 3 | 17.25 | 3 | 2026-10-08 | KPR-51733 | 0 | Closed | FE |
| P26-041 | 2026-08-03 | Kestrel Pipe Robotics | CN-003 | Bulkhead connector, camera, 8-pin | 1 | 96 | 1 | 2026-08-11 | KPR-50871 | 0 | Closed | FE |
| P26-042 | 2026-08-03 | Tri-Valley Bearing &amp; Seal | DR-005 | Roller chain, #35, 10 ft box | 2 | 21.75 | 2 | 2026-08-06 | 118204 | 0 | Closed | FE |
| P26-043 | 2026-08-03 | Ohio Basin Welding &amp; Gas | LU-009 | Cal gas, 4-gas mix, 58 L | 1 | 164 | 1 | 2026-08-06 | OB-7713 | 0 | Closed | FE |
| P26-044 | 2026-09-01 | Kestrel Pipe Robotics | CN-007 | Cable grip, Kevlar, strain relief | 2 | 39 | 2 | 2026-09-10 | KPR-51288 | 0 | Closed | FE |
| P26-045 | 2026-09-01 | Tri-Valley Bearing &amp; Seal | BR-003 | Ball bearing, 6203-2RS | 4 | 6.9 | 4 | 2026-09-04 | 118930 | 0 | Closed | FE |
| P26-045 | 2026-09-01 | Tri-Valley Bearing &amp; Seal | LU-008 | Chain lube, aerosol, 12 oz | 5 | 10.3 | 5 | 2026-09-04 | 118930 | 0 | Closed | FE |
| P26-046 | 2026-09-01 | Norwood Avenue Electronics | EL-008 | Relay, DPDT, 24 VDC | 2 | 8.9 | 2 | 2026-09-08 | NAE44527 | 0 | Closed | FE |
| P26-046 | 2026-09-01 | Norwood Avenue Electronics | LU-004 | Contact cleaner, 11 oz | 9 | 8.4 | 9 | 2026-09-08 | NAE44527 | 0 | Closed | FE |
| P26-046 | 2026-09-01 | Norwood Avenue Electronics | LU-006 | Dielectric grease, 5.3 oz | 2 | 11.2 | 2 | 2026-09-08 | NAE44527 | 0 | Closed | FE |
| P26-047 | 2026-09-23 | Kestrel Pipe Robotics | DR-003 | Gearbox, RH, CX-225 | 1 | 735 | 1 | 2026-10-08 | KPR-51733 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | SE-014 | Reseal kit, CX-225 | 2 | 92 | 2 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | DR-007 | Axle shaft, CX-150 | 2 | 58 | 2 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | WH-002 | Wheel, 6 in. rubber, CX-225 | 10 | 55.5 | 10 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | WH-004 | Wheel retaining pin, quick release | 20 | 2.9 | 20 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | CN-002 | Pigtail, crawler rear, 8-pin | 2 | 142 |   |   |   | 2 | Open | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | CN-003 | Bulkhead connector, camera, 8-pin | 1 | 96 | 1 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | LT-002 | LED board, aux light head | 1 | 88 | 1 | 2026-10-14 | KPR-51844 | 0 | Closed | FE |
| P26-048 | 2026-10-01 | Kestrel Pipe Robotics | LT-003 | Window, front, PT-60 | 2 | 64.5 | 2 | 2026-10-09 | KPR-51790 | 0 | Closed | FE |
| P26-049 | 2026-10-01 | Tri-Valley Bearing &amp; Seal | SE-001 | O-ring, AS568-012, NBR 70 | 125 | 0.09 | 125 | 2026-10-06 | 119371 | 0 | Closed | FE |
| P26-049 | 2026-10-01 | Tri-Valley Bearing &amp; Seal | SE-010 | Shaft seal, 12x22x7 TC | 18 | 3.85 | 10 | 2026-10-30 | 119688 | 8 | Open | FE |
| P26-049 | 2026-10-01 | Tri-Valley Bearing &amp; Seal | SE-011 | Shaft seal, 15x26x7 TC | 20 | 4.35 | 20 | 2026-10-06 | 119371 | 0 | Closed | FE |
| P26-049 | 2026-10-01 | Tri-Valley Bearing &amp; Seal | LU-001 | O-ring lubricant, silicone, 5.3 oz | 3 | 13.9 | 3 | 2026-10-06 | 119371 | 0 | Closed | FE |
| P26-049 | 2026-10-01 | Tri-Valley Bearing &amp; Seal | LU-002 | Gear oil, synthetic ISO 220, 8 oz | 15 | 9.75 | 15 | 2026-10-06 | 119371 | 0 | Closed | FE |
| P26-050 | 2026-10-01 | Norwood Avenue Electronics | EL-006 | Fan filter, 80 mm | 10 | 1.6 | 10 | 2026-10-07 | NAE44816 | 0 | Closed | FE |
| P26-051 | 2026-10-01 | Spring Grove Fastener Supply | HW-002 | Socket head cap screw, M5x16, 316 SS | 100 | 0.24 | 100 | 2026-10-09 | SG20833 | 0 | Closed | FE |
| P26-051 | 2026-10-01 | Spring Grove Fastener Supply | HW-003 | Retaining ring, external, 12 mm SS | 50 | 0.34 | 50 | 2026-10-09 | SG20833 | 0 | Closed | FE |
| P26-052 | 2026-10-12 | Kestrel Pipe Robotics | EL-003 | Main board, CX-225, rev C | 1 | 1140 | 1 | 2026-10-14 | KPR-51844 | 0 | Closed | FE |

**Sheet: PM Due**

| PM and calibration due, November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset | Type | Service | Due by | Due date | Last done | Meter 10/31 | Due at meter | Left | Ran in Oct | Location | Status | Note |
| CA-06 | Camera | PM-A | Date | 2026-10-20 | 2026-07-22 | 5210.9 | 5460.9 | 250 | 0 | SHOP | SP | OVERDUE from October. Do it first, it is the only spare camera |
| CR-06 | Crawler | PM-A | Date | 2026-11-09 | 2026-08-11 | 7226.4 | 7354.8 | 128.4 | 21.6 | SHOP | DN | Do it while it is open on 26-173 |
| CA-04 | Camera | PM-B | Date | 2026-11-12 | 2025-11-12 | 3586.3 |   |   | 54.3 | T4 | IS | Covers the PM-A due 11/22 |
| RL-04 | Cable reel | PM-B | Date | 2026-11-16 | 2025-11-19 | 508026 |   |   | 15561 | T4 | IS | PM-A is due 11/16, PM-B 11/19. Do both in one stop. No spare reel, T4 is down while it is in |
| TE-01 | Digital multimeter | CAL | Date | 2026-11-18 | 2025-11-18 |   |   |   |   | SHOP | IS | Book the lab now, they run two weeks |
| CR-05 | Crawler | PM-B | Date | 2026-11-20 | 2025-11-20 | 3006.5 | 3990.4 | 983.9 | 9 | SHOP | SP | Spare. Allow two days, like CR-01. Finish CR-06 first or there is no spare crawler |
| CU-03 | Control unit | PM-A | Date | 2026-11-23 | 2026-05-27 |   |   |   |   | T3 | IS | About an hour. Do it with RL-03 |
| CA-05 | Camera | PM-A | Date | 2026-11-29 | 2026-08-31 | 3568.2 | 3768.4 | 200.2 | 49.8 | T2 | IS | 11/29 is a Sunday. Do it with CR-02 |
| RL-03 | Cable reel | PM-A | Meter | 2026-12-08 | 2026-09-09 | 1000148 | 1018346 | 18198 | 25052 | T3 | IS | At the October pace it hits the limit about 11/23 |
| CR-02 | Crawler | PM-A | Meter | 2027-01-03 | 2026-10-05 | 5210.3 | 5266.6 | 56.3 | 108.3 | T2 | IS | At the October pace it hits the limit about 11/17. CR-05 can cover |

**Sheet: Reorder**

| Reorder list from the 10/30/2026 count |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Item | Description | Mfr PN | Vendor | On hand | On order | Min | Max | Order qty | Pack | Packs | Unit cost | Extended |
| SE-013 | Reseal kit, CX-150 | 40-1150 | Kestrel Pipe Robotics | 1 | 0 | 1 | 2 | 1 | 1 | 1 | 74.5 | 74.5 |
| WH-003 | Wheel, 4-1/2 in. carbide grit, CX-225 | 40-1410 | Kestrel Pipe Robotics | 4 | 0 | 4 | 8 | 4 | 1 | 4 | 79 | 316 |
| CN-001 | Cable termination kit, 6-cond. | 40-3205 | Kestrel Pipe Robotics | 2 | 0 | 2 | 5 | 3 | 1 | 3 | 118 | 354 |
| LT-001 | LED ring, main, PT-60 | 40-2410 | Kestrel Pipe Robotics | 1 | 0 | 1 | 3 | 2 | 1 | 2 | 128 | 256 |
|   |   |   | Kestrel Pipe Robotics total |   |   |   |   |   |   |   |   | 1000.5 |
| SE-005 | O-ring, AS568-116, NBR 70 | 2-116 N70 | Tri-Valley Bearing &amp; Seal | 24 | 0 | 25 | 100 | 100 | 25 | 4 | 0.14 | 14 |
| BR-001 | Ball bearing, 6001-2RS | 6001-2RS C3 | Tri-Valley Bearing &amp; Seal | 8 | 0 | 8 | 20 | 12 | 1 | 12 | 4.65 | 55.8 |
|   |   |   | Tri-Valley Bearing &amp; Seal total |   |   |   |   |   |   |   |   | 69.8 |
| EL-001 | Fuse, 5x20 mm, T5A 250 V | 0218005.HXP | Norwood Avenue Electronics | 7 | 0 | 20 | 60 | 60 | 10 | 6 | 0.52 | 31.2 |
| EL-002 | Fuse, ATC blade, 15 A | ATC-15 | Norwood Avenue Electronics | 9 | 0 | 20 | 75 | 75 | 25 | 3 | 0.24 | 18 |
| CN-006 | Heat shrink, adhesive lined, 3/4 in. x 4 ft | HSA-075-4 | Norwood Avenue Electronics | 3 | 0 | 3 | 8 | 5 | 1 | 5 | 6.25 | 31.25 |
| LU-006 | Dielectric grease, 5.3 oz | DG-53 | Norwood Avenue Electronics | 2 | 0 | 2 | 4 | 2 | 1 | 2 | 11.2 | 22.4 |
| LU-007 | Desiccant pack, 2 g | DP-2 | Norwood Avenue Electronics | 9 | 0 | 10 | 40 | 40 | 10 | 4 | 0.65 | 26 |
| LU-010 | Lens wipes, IPA, box of 100 | LW-100 | Norwood Avenue Electronics | 2 | 0 | 2 | 6 | 4 | 1 | 4 | 12.5 | 50 |
|   |   |   | Norwood Avenue Electronics total |   |   |   |   |   |   |   |   | 178.85 |
| LU-003 | Threadlocker, medium (blue), 50 ml | TLB-50 | Spring Grove Fastener Supply | 1 | 0 | 1 | 3 | 2 | 1 | 2 | 19.6 | 39.2 |
|   |   |   | Spring Grove Fastener Supply total |   |   |   |   |   |   |   |   | 39.2 |
| LU-005 | Nitrogen, 20 cu ft cylinder exchange | N2-20 | Ohio Basin Welding &amp; Gas | 1 | 0 | 1 | 3 | 2 | 1 | 2 | 27 | 54 |
| LU-009 | Cal gas, 4-gas mix, 58 L | CG4-58 | Ohio Basin Welding &amp; Gas | 1 | 0 | 1 | 2 | 1 | 1 | 1 | 164 | 164 |
|   |   |   | Ohio Basin Welding &amp; Gas total |   |   |   |   |   |   |   |   | 218 |
|   |   |   | Total, all vendors |   |   |   |   |   |   |   |   | 1506.35 |

**Sheet: Close Notes**

| Close notes |   |   |
|---|---|---|
| Close | By | Note |
| 2026-07-31 | BE | Count: 3 adjustments, net -\$2.21. None over \$50. |
| 2026-07-31 | BE | No open tickets. All four trucks running. |
| 2026-07-31 | BE | EL-007 pan motor: holding one on the shelf, will not restock. Pan failures have mostly been factory jobs. |
| 2026-08-31 | BE | Count: 3 adjustments, net -\$6.69. None over \$50. |
| 2026-08-31 | BE | 26-145 is a void, written on the wrong pad. |
| 2026-08-31 | BE | DR-009 level wind pawl, 3 ea on P26-041, still backordered at Kestrel. |
| 2026-08-31 | BE | No open tickets. |
| 2026-09-30 | BE | Count: 5 adjustments, net -\$33.57. None over \$50. |
| 2026-09-30 | BE | CR-05 is down on its ticket waiting on the RH gearbox, P26-047 rush. No spare CX-225 until it is back. |
| 2026-09-30 | BE | DR-009 pawls on P26-041 still backordered. Kestrel says first full week of October. |
| 2026-09-30 | BE | CA-02 pan feels notchy since August PM. If it stalls, send it in. |
| 2026-10-31 | JJ | Count 10/30: 8 adjustments, net -\$96.80. One over \$50. |
| 2026-10-31 | JJ | WH-002 6 in. wheel short 1, \$55.50. Truck log 10/22: S. Lee took one off the shelf for T3, no ticket. The T3 kit was also refilled 10/28, so T3 should have one extra wheel on board. Not confirmed. |
| 2026-10-31 | JJ | SE-010 shaft seals: 2 counted, then 10 came in on P26-049 at 3:40 pm after the count. 12 on hand, 8 still backordered, expected mid November. |
| 2026-10-31 | JJ | LU-005 nitrogen short 1 for the second month, \$27.00. 1 full and 1 empty in the cage. September's empty went out for exchange, but no PO or receipt for a full one has been posted since. |
| 2026-10-31 | JJ | Open: 26-173, CR-06 down with water in the front compartment. It was waiting on 4 shaft seals and they are here now. |
| 2026-10-31 | JJ | Open: 26-168, CA-02 at Kestrel on RMA K-26-3318, shipped 10/19, 4 weeks quoted. CA-05 is on T2 until it is back. |
| 2026-10-31 | JJ | CR-05 is back from the gearbox job (26-156) and is the only ready spare crawler. |
| 2026-10-31 | JJ | CR-04 got a new main board 10/14 (26-164). Meter offset is 2,219.5. |
| 2026-10-31 | JJ | CA-06 PM-A was due 10/20 and did not get done. Carried to the November PM Due at its original date. |
| 2026-10-31 | JJ | 26-167 is a void. CU-02 went out on an emergency call, PM done on 26-171. |
| 2026-10-31 | JJ | CN-002 pigtails, 2 ea on P26-048, backordered at Kestrel. They say on or about 11/13. |
| 2026-10-31 | JJ | DR-009 pawls are in and P26-041 is complete. Kestrel changed the part number from 40-3107 to 40-3107A. |
| 2026-10-31 | JJ | Unit cost up on the last lots: WH-002 \$54.00 to \$55.50, LT-003 \$61.00 to \$64.50, SE-011 \$4.10 to \$4.35. |
| 2026-10-31 | JJ | Truck log has no T4 line for 10/30. Closed as a day it did not run. |
