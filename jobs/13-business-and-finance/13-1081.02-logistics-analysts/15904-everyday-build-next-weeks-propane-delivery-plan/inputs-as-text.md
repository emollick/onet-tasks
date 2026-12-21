# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## degree\_days\_cheyenne.csv

[Open the file](inputs/degree_days_cheyenne.csv) · CSV table, 6 KB

| DATE | HIGH\_F | LOW\_F | AVG\_F | HDD65 | TYPE |
|---|---|---|---|---|---|
| 9/1/2025 | 69 | 51 | 60 | 5 | ACTUAL |
| 9/2/2025 | 72 | 42 | 57 | 8 | ACTUAL |
| 9/3/2025 | 65 | 39 | 52 | 13 | ACTUAL |
| 9/4/2025 | 63 | 41 | 52 | 13 | ACTUAL |
| 9/5/2025 | 62 | 32 | 47 | 18 | ACTUAL |
| 9/6/2025 | 64 | 41 | 53 | 12 | ACTUAL |
| 9/7/2025 | 58 | 35 | 47 | 18 | ACTUAL |
| 9/8/2025 | 69 | 46 | 58 | 7 | ACTUAL |
| 9/9/2025 | 59 | 38 | 49 | 16 | ACTUAL |
| 9/10/2025 | 61 | 36 | 49 | 16 | ACTUAL |
| 9/11/2025 | 65 | 43 | 54 | 11 | ACTUAL |
| 9/12/2025 | 54 | 36 | 45 | 20 | ACTUAL |
| 9/13/2025 | 57 | 32 | 45 | 20 | ACTUAL |
| 9/14/2025 | 57 | 31 | 44 | 21 | ACTUAL |
| 9/15/2025 | 62 | 36 | 49 | 16 | ACTUAL |
| 9/16/2025 | 59 | 32 | 46 | 19 | ACTUAL |
| 9/17/2025 | 56 | 28 | 42 | 23 | ACTUAL |
| 9/18/2025 | 79 | 50 | 65 | 0 | ACTUAL |
| 9/19/2025 | 78 | 48 | 63 | 2 | ACTUAL |
| 9/20/2025 | 61 | 38 | 50 | 15 | ACTUAL |
| 9/21/2025 | 51 | 21 | 36 | 29 | ACTUAL |
| 9/22/2025 | 55 | 30 | 43 | 22 | ACTUAL |
| 9/23/2025 | 68 | 45 | 57 | 8 | ACTUAL |
| 9/24/2025 | 71 | 43 | 57 | 8 | ACTUAL |
| 9/25/2025 | 63 | 38 | 51 | 14 | ACTUAL |
| 9/26/2025 | 68 | 35 | 52 | 13 | ACTUAL |
| 9/27/2025 | 75 | 47 | 61 | 4 | ACTUAL |
| 9/28/2025 | 81 | 52 | 67 | 0 | ACTUAL |
| 9/29/2025 | 73 | 48 | 61 | 4 | ACTUAL |
| 9/30/2025 | 69 | 43 | 56 | 9 | ACTUAL |
| 10/1/2025 | 71 | 43 | 57 | 8 | ACTUAL |
| 10/2/2025 | 72 | 47 | 60 | 5 | ACTUAL |
| 10/3/2025 | 61 | 35 | 48 | 17 | ACTUAL |
| 10/4/2025 | 63 | 36 | 50 | 15 | ACTUAL |
| 10/5/2025 | 55 | 30 | 43 | 22 | ACTUAL |
| 10/6/2025 | 64 | 37 | 51 | 14 | ACTUAL |
| 10/7/2025 | 62 | 35 | 49 | 16 | ACTUAL |
| 10/8/2025 | 52 | 26 | 39 | 26 | ACTUAL |
| 10/9/2025 | 66 | 39 | 53 | 12 | ACTUAL |
| 10/10/2025 | 53 | 26 | 40 | 25 | ACTUAL |
| 10/11/2025 | 54 | 28 | 41 | 24 | ACTUAL |
| 10/12/2025 | 62 | 39 | 51 | 14 | ACTUAL |
| 10/13/2025 | 44 | 23 | 34 | 31 | ACTUAL |
| 10/14/2025 | 44 | 23 | 34 | 31 | ACTUAL |
| 10/15/2025 | 36 | 15 | 26 | 39 | ACTUAL |
| 10/16/2025 | 26 | 6 | 16 | 49 | ACTUAL |
| 10/17/2025 | 56 | 29 | 43 | 22 | ACTUAL |
| 10/18/2025 | 58 | 31 | 45 | 20 | ACTUAL |
| 10/19/2025 | 52 | 29 | 41 | 24 | ACTUAL |
| 10/20/2025 | 52 | 32 | 42 | 23 | ACTUAL |
| 10/21/2025 | 63 | 34 | 49 | 16 | ACTUAL |
| 10/22/2025 | 66 | 39 | 53 | 12 | ACTUAL |
| 10/23/2025 | 65 | 39 | 52 | 13 | ACTUAL |
| 10/24/2025 | 76 | 47 | 62 | 3 | ACTUAL |
| 10/25/2025 | 60 | 38 | 49 | 16 | ACTUAL |
| 10/26/2025 | 63 | 38 | 51 | 14 | ACTUAL |
| 10/27/2025 | 68 | 41 | 55 | 10 | ACTUAL |
| 10/28/2025 | 63 | 39 | 51 | 14 | ACTUAL |
| 10/29/2025 | 58 | 37 | 48 | 17 | ACTUAL |

… (146 more rows in the original file)

## delivery\_planning\_guide.docx

[Open the file](inputs/delivery_planning_guide.docx) · Word document, 39 KB

Cheyenne plant, keep-full and will-call deliveries. Arthur Lewis, revised 10/14/2025.

#### 1. Forecast every keep-full tank

We forecast the level of each tank on the morning of each day. Between two mornings a tank uses:

> **gallons used = (BASE_GPD x number of days) + (degree days / K_FACTOR)**

Degree days are base 65. Start from PCT_AFTER on the last delivery date and count from that day through the day before the morning you want. A tank filled on the 2nd and forecast for the morning of the 5th gets the 2nd, 3rd and 4th.

If the tank has a monitor, start from the reading instead. They report at 6 AM, so count the day of the reading in full. If a monitor has not reported in the last three days, ignore it and go by the last delivery.

#### 2. Who goes on the plan

- **Must-go.** Any tank that will be at 20% or less by the Tuesday morning after the plan week. It gets its delivery before the day it reaches 20%. If it gets there over the weekend or on that Monday or Tuesday, that means by Friday. If it is already at 20% by Monday or gets there Tuesday morning, it goes Monday.

- **Will-call.** Delivered on or before the day we promised.

- **Top-off.** A tank at 35% or less on the morning we would be there. Use these to fill out a load that is already going to that zone, lowest first. Nobody has to have one.

- **Hold.** Credit hold (STATUS H) stays off the trucks until the credit desk releases it. If one is going to be a must-go, credit needs to know and needs the date it reaches 20%.

- **Open ticket.** Anything with an OPEN_TKT date is already on a truck that day and will be filled to 80%. Leave it off.

#### 3. How many gallons

Fill to 80% of tank capacity: 80% less the forecast level on the morning of the delivery. Moving a stop to another day changes its gallons. For a will-call, use the gallons ordered. If the order says FILL, use 80% less the gauge reading the customer gave us.

#### 4. Building loads

- Stay within the max planned load for the truck. It already has a cushion in it for forecast misses.

- One zone to a load, or two zones if they are neighbors on the zone table.

- Never split one tank between two loads.

- Read the notes. Some places only truck 17 can get into.

- Trucks come back and reload, so a truck can run more than one load a day as long as the time fits.

Time for a load, in minutes:

| Piece                  | Minutes                                                                                                 |
|------------------------|---------------------------------------------------------------------------------------------------------|
| Loading at the plant   | 30                                                                                                      |
| Round trip to the zone | From the zone table. Two zones: use the longer one and add 15                                           |
| Each stop              | 14, plus gallons / pump rate                                                                            |
| Between stops          | From the zone table, for each stop after the first. Two zones: use each zone's own figure for its stops |

A driver has 525 minutes a day for loads. That is a 10-hour shift less lunch and the pre- and post-trip. Drivers work out their own stop order inside a load, so list stops in any sensible order.

We would rather send one full truck to Chugwater than two half-full ones. Get the must-gos and will-calls covered first, then look at how many trips each zone is getting, then top off.

#### 5. Transports

Walk the plant forward day by day: on hand in the morning, plus transports landing, less what the bobtails load, less dock sales. Call in enough to stay above the floor at the end of every day, and do not go over what the tanks will hold.

#### Codes in the tank export

| Field              | Meaning                                                                    |
|--------------------|----------------------------------------------------------------------------|
| CAP_GAL            | Tank size in water gallons. Manifolded tanks show the total                |
| K_FACTOR           | Degree days per gallon                                                     |
| BASE_GPD           | Gallons a day that do not depend on weather (water heat, cooking, process) |
| LAST_DEL, LAST_GAL | Date and gallons of the last posted delivery                               |
| PCT_AFTER          | Gauge % when the driver left                                               |
| STATUS             | A = active, H = credit hold                                                |
| OPEN_TKT           | Date of a ticket that is out and not posted yet                            |

## keepfull\_tanks\_2026-03-13.csv

[Open the file](inputs/keepfull_tanks_2026-03-13.csv) · CSV table, 37 KB

| ACCT | TANK | SITE | ADDRESS | ZONE | CLASS | CAP\_GAL | K\_FACTOR | BASE\_GPD | LAST\_DEL | LAST\_GAL | PCT\_AFTER | STATUS | OPEN\_TKT | NOTES |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10349 | 1 | Residence | 7445 W College Dr | S | RES | 500 | 8.71 | 0.8 | 3/10/2026 | 290.4 | 78 | A |   |   |
| 10445 | 1 | Residence | 5303 S Greeley Hwy | S | RES | 500 | 7.57 | 0.8 | 1/26/2026 | 236.4 | 78 | A |   |   |
| 10589 | 1 | Residence | 7378 Iron Mountain Rd | N | RES | 500 | 8.39 | 0.8 | 2/11/2026 | 234.1 | 80 | A |   |   |
| 10618 | 1 | Residence | 385 Harriman Rd | W | RES | 500 | 8.00 | 0.8 | 2/26/2026 | 264.6 | 80 | A |   | TRUCK 17 ONLY - narrow drive |
| 10653 | 1 | Residence | 8986 Torrington Rd | N | RES | 500 | 7.46 | 0.5 | 1/27/2026 | 211.6 | 79 | A |   |   |
| 10868 | 1 | Residence | 2141 Rd 142 | B | RES | 500 | 6.60 | 1.2 | 2/20/2026 | 128.0 | 60 | A |   |   |
| 10906 | 1 | Residence | 2793 US Hwy 30 | E | RES | 1000 | 4.26 | 1.2 | 3/9/2026 | 500.6 | 80 | A |   |   |
| 10949 | 1 | Residence | 8659 WY Hwy 216 | P | RES | 500 | 8.41 | 0.5 | 1/22/2026 | 244.2 | 79 | A |   |   |
| 10961 | 1 | Residence - shop only | 7235 Torrington Rd | N | RES | 500 | 16.99 | 0 | 11/5/2025 | 295.8 | 80 | A |   |   |
| 11192 | 1 | Residence | 3495 US Hwy 30 | B | RES | 500 | 7.89 | 1 | 3/3/2026 | 304.6 | 80 | A |   |   |
| 11315 | 1 | Residence | 9236 Riding Club Rd | N | RES | 500 | 5.92 | 0.8 | 3/12/2026 | 248.4 | 80 | A |   |   |
| 11322 | 1 | Residence | 2829 US Hwy 30 | B | RES | 500 | 9.54 | 0.6 | 1/28/2026 | 273.6 | 77 | A |   |   |
| 11333 | 1 | Residence | 3674 Rd 124 | N | RES | 500 | 5.83 | 0.6 | 2/26/2026 | 224.5 | 78 | A |   | Use N drive |
| 11351 | 1 | Residence - shop only | 7530 Otto Rd | W | RES | 500 | 14.48 | 0 | 2/17/2026 | 301.9 | 80 | A |   |   |
| 11445 | 1 | Residence | 5534 Rd 142 | B | RES | 500 | 6.24 | 1.2 | 3/10/2026 | 234.7 | 78 | A |   |   |
| 11486 | 1 | Residence | 6958 Rd 203 | S | RES | 500 | 9.52 | 1 | 1/29/2026 | 219.2 | 80 | A |   |   |
| 11518 | 1 | Residence | 7806 Rd 109 | W | RES | 500 | 7.71 | 0.8 | 2/2/2026 | 272.5 | 75 | A |   |   |
| 11642 | 1 | Residence | 9390 Rd 225 | P | RES | 500 | 6.36 | 0.6 | 1/28/2026 | 221.4 | 80 | A |   |   |
| 11876 | 1 | Residence | 9796 Main St Burns | B | RES | 320 | 12.65 | 0.5 | 2/13/2026 | 145.3 | 79 | A |   |   |
| 11913 | 1 | Nine Mile Ranch - bunkhouse | 7691 Ty Basin Rd | G | AG | 1000 | 4.67 | 0.5 | 3/6/2026 | 526.0 | 80 | A |   |   |
| 11983 | 1 | Residence | 2225 Otto Rd | W | RES | 500 | 6.33 | 1.2 | 2/12/2026 | 233.8 | 75 | A |   |   |
| 12257 | 1 | Residence | 9337 Chief Two Moon Rd | N | RES | 500 | 8.08 | 1.2 | 2/26/2026 | 284.7 | 79 | A |   |   |
| 12276 | 1 | Residence | 9300 WY Hwy 216 | P | RES | 320 | 8.75 | 0.5 | 3/12/2026 | 148.9 | 80 | A |   |   |
| 12285 | 1 | Residence | 2733 Christensen Rd | E | RES | 500 | 6.52 | 1.2 | 2/9/2026 | 307.4 | 80 | A |   |   |
| 12326 | 1 | Residence - shop only | 3174 S Greeley Hwy | S | RES | 500 | 15.92 | 0 | 12/29/2025 | 280.2 | 78 | A |   |   |
| 12331 | 1 | Residence | 4426 Granite Canon Rd | W | RES | 500 | 7.40 | 1 | 3/3/2026 | 221.2 | 77 | A |   |   |
| 12481 | 1 | Residence | 5723 Rd 109 | W | RES | 500 | 8.12 | 1.2 | 2/26/2026 | 207.9 | 75 | A |   | TRUCK 17 ONLY - low branches, tight turn |
| 12502 | 1 | Residence | 6383 Granite Canon Rd | W | RES | 500 | 7.06 | 1 | 1/30/2026 | 288.7 | 80 | A |   |   |
| 12632 | 1 | Residence | 7976 I-25 Service Rd | G | RES | 500 | 10.00 | 1 | 2/11/2026 | 275.2 | 80 | A |   | Long hose |
| 12732 | 1 | Residence | 4190 WY Hwy 313 | G | RES | 500 | 5.64 | 0.6 | 2/27/2026 | 261.7 | 77 | A |   |   |
| 12954 | 1 | Residence - mobile | 2793 Rd 225 | P | RES | 250 | 15.24 | 0.3 | 1/22/2026 | 116.3 | 80 | A |   |   |
| 13012 | 1 | Residence - shop only | 7151 Rd 161 | P | RES | 500 | 14.95 | 0 | 3/3/2026 | 294.3 | 80 | A |   |   |
| 13070 | 1 | Prairie Edge Greenhouse | 8448 Rd 209 | E | COM | 1000 | 2.35 | 3 | 2/27/2026 | 478.0 | 75 | A |   |   |
| 13081 | 1 | Residence - mobile | 3577 Rd 164 | P | RES | 250 | 11.02 | 0.3 | 2/16/2026 | 132.1 | 78 | H |   |   |
| 13157 | 1 | Residence | 8273 Rd 164 | P | RES | 500 | 7.08 | 0.6 | 2/24/2026 | 287.5 | 80 | A |   |   |
| 13214 | 1 | Residence | 2065 Rd 203 | C | RES | 500 | 5.68 | 0.6 | 2/25/2026 | 280.1 | 80 | A |   |   |
| 13520 | 1 | Residence | 5621 Archer Pkwy | E | RES | 500 | 8.77 | 0.6 | 1/19/2026 | 223.9 | 80 | A | 3/13/2026 |   |
| 13680 | 1 | Residence | 8635 Archer Pkwy | E | RES | 500 | 7.47 | 0.6 | 3/6/2026 | 270.7 | 80 | A |   |   |
| 13792 | 1 | Residence | 6535 Otto Rd | W | RES | 1000 | 4.05 | 1 | 1/15/2026 | 494.8 | 80 | A |   |   |
| 13819 | 1 | Residence | 118 US Hwy 30 | B | RES | 1000 | 3.42 | 1.2 | 3/3/2026 | 504.7 | 80 | A |   |   |
| 13905 | 1 | Residence - shop only | 7921 1st St Chugwater | G | RES | 500 | 16.92 | 0 | 2/3/2026 | 299.5 | 80 | A |   |   |
| 14286 | 1 | Residence | 6035 Rd 143 | B | RES | 500 | 5.98 | 1 | 2/12/2026 | 278.6 | 78 | A |   |   |
| 14310 | 1 | Residence - mobile | 4340 Rd 143 | B | RES | 250 | 9.79 | 0.3 | 2/9/2026 | 118.2 | 80 | A |   |   |
| 14500 | 1 | Residence | 1591 Four Mile Rd | N | RES | 500 | 5.47 | 0.8 | 3/6/2026 | 218.4 | 77 | A |   |   |
| 14519 | 1 | Border Fireworks Warehouse | 6865 S Greeley Hwy | S | COM | 1000 | 1.88 | 4 | 2/17/2026 | 609.8 | 80 | A |   |   |
| 14588 | 1 | Residence - shop only | 7000 Happy Jack Rd | W | RES | 500 | 15.74 | 0 | 1/26/2026 | 253.0 | 80 | A |   | TRUCK 17 ONLY - weight limit on bridge |
| 14615 | 1 | Residence | 5558 Four Mile Rd | N | RES | 500 | 5.99 | 1.2 | 2/5/2026 | 239.5 | 80 | A |   |   |
| 14626 | 1 | Residence - mobile | 3627 Ty Basin Rd | G | RES | 250 | 13.61 | 0.3 | 1/29/2026 | 130.1 | 80 | A |   |   |
| 14668 | 1 | Crystal Lake Trail Lodge | 8327 Crystal Lake Rd | W | COM | 2000 | 1.69 | 0 | 1/27/2026 | 1127.4 | 80 | A |   | 2x1000 manifolded, one fill |
| 15007 | 1 | Residence | 8752 Rd 124 | N | RES | 500 | 5.35 | 1.2 | 3/2/2026 | 210.6 | 75 | A |   |   |
| 15093 | 1 | Residence | 8104 Iron Mountain Rd | N | RES | 320 | 9.84 | 0.5 | 2/25/2026 | 151.6 | 80 | A |   |   |
| 15098 | 1 | Residence | 3846 Four Mile Rd | N | RES | 500 | 7.80 | 1 | 2/24/2026 | 229.3 | 80 | A |   |   |
| 15170 | 1 | Residence | 8671 Yellowstone Rd | N | RES | 500 | 6.68 | 0.8 | 2/16/2026 | 226.1 | 80 | A |   |   |
| 15615 | 1 | Residence | 271 Happy Jack Rd | W | RES | 1000 | 5.34 | 0.8 | 3/6/2026 | 599.1 | 78 | A |   |   |
| 15647 | 1 | Egbert Seed &amp; Feed | 6347 Rd 143 | B | COM | 1000 | 1.97 | 2 | 2/19/2026 | 546.1 | 80 | A |   |   |
| 15655 | 1 | Residence - mobile | 1909 WY Hwy 216 | P | RES | 250 | 13.85 | 0.3 | 3/9/2026 | 124.3 | 78 | A |   | Long hose |
| 15673 | 1 | Residence | 4095 Horse Creek Rd | W | RES | 500 | 9.07 | 1 | 1/26/2026 | 253.6 | 80 | A |   | TRUCK 17 ONLY - narrow drive |
| 15763 | 1 | Residence | 2132 Whitney Rd | N | RES | 500 | 7.35 | 1.2 | 2/5/2026 | 219.6 | 80 | A |   |   |
| 15767 | 1 | Residence | 6046 Rd 161 | P | RES | 500 | 8.20 | 0.5 | 1/22/2026 | 219.0 | 80 | A |   | Call 30 min ahead |

… (387 more rows in the original file)

## tank\_monitors\_2026-03-13.csv

[Open the file](inputs/tank_monitors_2026-03-13.csv) · CSV table, 2 KB

| ACCT | TANK | MONITOR\_ID | LAST\_REPORT | PCT\_FULL | BATTERY |
|---|---|---|---|---|---|
| 11876 | 1 | TM205949 | 3/13/2026 06:00 | 59.5 | LOW |
| 11913 | 1 | TM208458 | 2/24/2026 06:00 | 41.8 | LOW |
| 12732 | 1 | TM205068 | 3/13/2026 06:00 | 59.4 | OK |
| 13070 | 1 | TM208947 | 3/13/2026 06:00 | 53.2 | OK |
| 14668 | 1 | TM209125 | 3/13/2026 06:00 | 34.3 | LOW |
| 15647 | 1 | TM204536 | 3/13/2026 06:00 | 42.1 | LOW |
| 16432 | 1 | TM204107 | 3/13/2026 06:00 | 31.2 | OK |
| 17260 | 1 | TM206124 | 3/13/2026 06:00 | 48.1 | OK |
| 18563 | 1 | TM205919 | 3/13/2026 06:00 | 43.5 | OK |
| 19704 | 1 | TM209874 | 3/13/2026 06:00 | 37.8 | OK |
| 20432 | 1 | TM208431 | 3/13/2026 06:00 | 25.6 | OK |
| 20432 | 2 | TM207902 | 3/13/2026 06:00 | 32.7 | OK |
| 21542 | 1 | TM209235 | 3/13/2026 06:00 | 62.2 | OK |
| 22552 | 1 | TM205899 | 3/13/2026 06:00 | 48.4 | OK |
| 25222 | 1 | TM208285 | 3/13/2026 06:00 | 66.4 | OK |
| 25262 | 1 | TM204124 | 3/13/2026 06:00 | 27.6 | OK |
| 25615 | 1 | TM205305 | 3/13/2026 06:00 | 67.1 | LOW |
| 25816 | 1 | TM204350 | 3/13/2026 06:00 | 52.0 | OK |
| 26341 | 1 | TM204254 | 3/13/2026 06:00 | 35.8 | OK |
| 26889 | 1 | TM207872 | 3/13/2026 06:00 | 35.9 | LOW |
| 27095 | 1 | TM209888 | 3/13/2026 06:00 | 65.1 | OK |
| 27720 | 1 | TM209850 | 3/13/2026 06:00 | 63.6 | OK |
| 30733 | 1 | TM207235 | 3/13/2026 06:00 | 42.0 | LOW |
| 33768 | 1 | TM207642 | 3/13/2026 06:00 | 49.5 | OK |
| 33923 | 1 | TM206994 | 3/13/2026 06:00 | 51.1 | OK |
| 34141 | 1 | TM204293 | 3/13/2026 06:00 | 45.5 | OK |
| 34515 | 1 | TM208054 | 3/13/2026 06:00 | 58.4 | OK |
| 35450 | 1 | TM206113 | 3/13/2026 06:00 | 22.4 | OK |
| 35617 | 1 | TM209133 | 3/13/2026 06:00 | 43.8 | OK |
| 37559 | 1 | TM207450 | 3/13/2026 06:00 | 53.2 | OK |
| 38132 | 1 | TM207161 | 3/13/2026 06:00 | 34.9 | LOW |
| 40564 | 1 | TM206874 | 3/13/2026 06:00 | 39.9 | OK |
| 41578 | 1 | TM208792 | 2/24/2026 06:00 | 62.8 | LOW |
| 42176 | 1 | TM207338 | 3/13/2026 06:00 | 45.8 | LOW |
| 42461 | 1 | TM205903 | 3/13/2026 06:00 | 37.5 | OK |
| 43034 | 1 | TM209586 | 3/13/2026 06:00 | 51.7 | OK |
| 45384 | 1 | TM206291 | 3/13/2026 06:00 | 50.8 | LOW |
| 45429 | 1 | TM209499 | 3/13/2026 06:00 | 28.9 | OK |
| 46683 | 1 | TM209723 | 3/13/2026 06:00 | 38.2 | OK |
| 47330 | 1 | TM208438 | 3/13/2026 06:00 | 37.7 | LOW |
| 47894 | 1 | TM208662 | 3/13/2026 06:00 | 77.3 | OK |
| 48482 | 1 | TM209847 | 3/13/2026 06:00 | 59.9 | OK |

## trucks\_zones\_plant.xlsx

[Open the file](inputs/trucks_zones_plant.xlsx) · Excel workbook, 8 KB

**Sheet: Trucks**

| Bobtails - Cheyenne plant |   |   |   |   |
|---|---|---|---|---|
| Truck | Tank (water gal) | Max planned load (gal) | Pump rate (gpm) | Notes |
| 21 | 3200 | 2600 | 50 | 2019 Freightliner |
| 24 | 3200 | 2600 | 50 | 2017 Freightliner |
| 17 | 2400 | 1900 | 50 | 2011 Ford F-750. Single axle, short wheelbase - goes where the others can't |

**Sheet: Week of 3-16**

| Who is driving what, week of 3/16/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Truck | Mon 3/16 | Tue 3/17 | Wed 3/18 | Thu 3/19 | Fri 3/20 |
| 21 | Otis Morales | Otis Morales | Otis Morales | Otis Morales | Otis Morales |
| 24 | Lucas Porter | Lucas Porter | SHOP - annual inspection | Lucas Porter | Lucas Porter |
| 17 | Jesse Khoury | - | Lucas Porter | Jesse Khoury | - |
| Jesse is on service calls Tue / Wed / Fri. |   |   |   |   |   |

**Sheet: Zones**

| Delivery zones and planning times (minutes, winter roads) |   |   |   |   |
|---|---|---|---|---|
| Zone | Area | Round trip, plant to zone and back | Between stops | Neighbor zones |
| N | Ranchettes / North Cheyenne | 36 | 6 | E, W, G |
| E | East Cheyenne / Archer | 36 | 7 | N, S, B |
| S | South Greeley Hwy / Terry Ranch | 34 | 7 | E, W |
| W | Granite Canon / Horse Creek | 76 | 11 | N, S |
| B | Burns / Hillsdale / Egbert | 74 | 9 | E, C, P |
| C | Carpenter | 84 | 9 | B |
| P | Pine Bluffs / Albin | 108 | 9 | B |
| G | Chugwater / Iron Mountain N | 116 | 11 | N |
| Will-calls use the same zones. |   |   |   |   |

**Sheet: Plant**

| Bulk plant - Cheyenne |   |   |
|---|---|---|
| Item | Gallons | Comment |
| Storage, two 30,000 gal tanks | 60000 | Water capacity |
| Most we can hold | 51000 | 85% of water capacity |
| On hand, Mon 3/16 at 5 AM | 21000 | Kai's estimate after Friday's trucks and Saturday's dock sales |
| Lowest we let it go, end of any day | 12000 |   |
| Cylinder dock and dispenser sales | 400 | Per day, Mon-Fri |
| Transport load | 9000 | Per load. Counts as on hand the day it lands. No more than 2 a day |
| Monday transports have to be called in by 3 PM Friday. All others by 3 PM the day before, but the supplier likes the whole week at once. |   |   |

## will\_call\_orders.xlsx

[Open the file](inputs/will_call_orders.xlsx) · Excel workbook, 6 KB

**Sheet: Open will-calls**

| Will-call orders open as of Fri 3/13/2026, 9:00 AM |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Order | Taken | Acct | Site | Address | Zone | Tank (gal) | Gauge % at order | Ordered | Promised by | Notes |
| WC-6816 | 3/11/2026 | 28308 | Residence | 9101 Yellowstone Rd | N | 500 | 22 | FILL | Tue 3/17 |   |
| WC-6819 | 3/11/2026 | 39113 | Residence | 479 Main St Burns | B | 500 | 18 | FILL | Tue 3/17 |   |
| WC-6821 | 3/11/2026 | 42929 | Residence | 4986 Rd 225 | P | 1000 | 24 | 400 | Wed 3/18 | 400 only, paying by check |
| WC-6825 | 3/12/2026 | 36370 | Residence - shop only | 8073 Rd 209 | E | 320 | 15 | FILL | Mon 3/16 |   |
| WC-6827 | 3/12/2026 | 45311 | Residence | 658 Rd 203 | S | 500 | 20 | 200 | Wed 3/18 | Prepaid 200 |
| WC-6829 | 3/12/2026 | 34716 | Residence - mobile | 7364 Rd 203 | S | 250 | 16 | FILL | Mon 3/16 |   |
| WC-6832 | 3/12/2026 | 44235 | Residence | 2737 Harriman Rd | W | 500 | 25 | FILL | Thu 3/19 |   |
| WC-6836 | 3/12/2026 | 23663 | Wedding barn - Long Prairie | 9078 Iron Mountain Rd | N | 1000 | 30 | FILL | Fri 3/20 | Event Saturday |
| WC-6839 | 3/12/2026 | 42185 | Residence | 7244 Chalk Bluff Rd E | C | 500 | 21 | 250 | Thu 3/19 |   |
| WC-6843 | 3/12/2026 | 39410 | Residence | 568 Yellowstone Rd | N | 500 | 28 | 200 | Fri 3/20 |   |
| WC-6845 | 3/13/2026 | 18068 | Residence | 7570 Slater Rd | G | 500 | 19 | FILL | Fri 3/20 | Told him end of week |
| WC-6848 | 3/13/2026 | 18420 | Construction heat - Archer lot 14 | 6379 Pershing Blvd E | E | 500 | 26 | FILL | Wed 3/18 | Site trailer, set 2/9 |
