# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Break\_rates\_and\_zones\_memo.pdf

[Open the file](inputs/Break_rates_and_zones_memo.pdf) · PDF, 3 KB

```
Longleaf Water Service Company
MEMO
To: Debra Dixon, Asset Information
From: Emma Ray, P.E., System Planning
Date: November 4, 2026
Re: Break rates and zone grades for ranking valve repairs, Holland Mill system
1. What to rank on
You asked for one number to rank valve repairs by. Use expected customer interruptions per year:
Sum, over every foot of main, of (chance that foot breaks in a year) x (customers out when it
does).
"Customers out" is isolated plus cut off, exactly as SOP D-14 counts them. A repaired valve shuts off and
sits in its normal position. What a repair package is worth is how far it brings the system total down. Every
foot in the mains export counts, hydrant leads and transmission included.
2. Break rates
Pooled from the work orders of all 14 systems we run, 2016 through 2025. Holland Mill alone has too few
breaks to stand by itself, so its own count is shown for information only.
Material
Size
Adopted rate
(breaks / 100 mi / yr)
Holland Mill
breaks 2016-2025
Cast iron (CI)
6 in.
34
14
Asbestos cement (AC)
6 in.
14
17
Asbestos cement (AC)
8 in.
11
2
Ductile iron (DI)
all
5
6
PVC
all
3
4
Galvanized (GALV)
2 in.
62
3
Rates are per pipe material and size only. I looked at age and soil and neither held up once material was
in.
3. Pressure zones
Zone
Hydraulic grade (ft)
Set by
Fed from
MAIN
540
Holland Mill tank (T-1)
City master meter S-1
HIGH
620
Summit standpipe (T-2)
MAIN, through booster BP-1
LOW
450
PRV-1, with PRV-2 trailing
MAIN, through PRV-1 and PRV-2
With T-2 drained for recoating, BP-1 is holding 620 on its drives. Grades are static and I would not expect
them to move more than 5 ft on a normal day.
Average use by account is on the meter export (AVG_GPD, trailing 12 months). Peak hour in this system
runs about 2.1 times average.
Emma Ray, ext. 214
```

## Dispatch\_PC\_and\_how\_we\_will\_use\_it.eml

[Open the file](inputs/Dispatch_PC_and_how_we_will_use_it.eml) · email, 2 KB

```
From: Adam Ross <aross@longleafwaterservice.com>
To: Debra Dixon <ddixon@longleafwaterservice.com>
Cc: Dakota Park <dpark@longleafwaterservice.com>
Date: Thu, 12 Nov 2026 16:22:08 -0500
Subject: Dispatch PC and how we will use it

Debra,

You asked what the shutdown script has to live with over here.

The PC: Windows 11, Python 3.11 with numpy, pandas and openpyxl. That is all
IT will put on it. No ArcGIS, no admin rights, and on storm nights no internet.

The folder: the script sits in C:\shutdown with a folder under it called
"inputs". The nightly GIS export lands there, and Earl's valve log gets saved
over the old copy whenever his crew turns in sheets. File names do not change.
I am not going to edit anything inside the script.

Who uses it: whoever is on the desk. At night that is one person with two
phones ringing. The crew reads us the lat/long off their phone, and that is
good to maybe 15 feet on a clear night. If they can see the pipe they will tell
us the size. If they can't, we have nothing but the point.

What we do with it: read the valves over the radio to the crew one at a time,
then start calling. The crew needs the valve number, where it is and what size
key to have ready. I need to know who to call first, how many are out, and
which streets to send door hangers to. Dakota has been doing this off the paper
map books and it takes her 40 minutes on a good night.

If it can't work something out I want it to say so in plain words. Last thing
we need is a page of error text at 3 in the morning.

Adam Ross
Dispatch Supervisor
Longleaf Water Service Company
```

## GIS\_export\_notes.txt

[Open the file](inputs/GIS_export_notes.txt) · text, 2 KB

```
HOLLAND MILL SYSTEM - GIS EXPORT NOTES
Longleaf Water Service Company, Asset Information
Export date 11/13/2026. Written nightly to the same file names.

COORDINATES
  NAD 1983 StatePlane North Carolina FIPS 3200, US survey feet (EPSG 2264).
  Applies to every .geojson file and to X_FT / Y_FT in customer_meters.csv.
  The .geojson files are in state plane feet, not degrees.

HOW THE MAINS ARE DRAWN
  A main runs from fitting to fitting. It is not split where a valve sits on it
  or where a branch tees off partway along.
  Two mains are joined where an END of one touches the other, at its end or
  anywhere along it. Drawn ends land within half a foot of what they join.
  Mains that cross with no end at the crossing are not joined. One passes under
  the other.
  Valves are drawn within half a foot of the main they are on.
  Facilities sit where the main on one side ends and the main on the other
  side begins.

water_mains.geojson
  MAINID, TYPE (TRANSMISSION, DISTRIBUTION, HYDRANT LEAD), DIAM_IN,
  MATERIAL (CI, AC, DI, PVC, GALV), YR_INST, STREET, ZONE, LEN_FT

system_valves.geojson
  VALVEID, VTYPE, SIZE_IN, NORMPOS (position in normal operation),
  USE (LINE, HYDRANT), LOCATION (as read to crews), YR_INST
  Condition is NOT kept here. It is on the valve exercise log.

hydrants.geojson
  HYDID, STREET, ZONE, LEADID (MAINID of the hydrant lead)

facilities.geojson
  FACID, FTYPE (SUPPLY, TANK, BOOSTER, PRV), NAME, ZONE_IN, ZONE_OUT,
  STATUS, REMARKS

customer_meters.csv
  ACCT, SERVICE_ADDRESS, NAME, CLASS (RES, APT, COM, SCH, MED), UNITS,
  CRIT, STATUS, AVG_GPD, MAINID (main the service is tapped on),
  X_FT, Y_FT (at the meter box), ELEV_FT (ground at the meter)
  Services are not drawn. Taps are square off the main from the meter box.
```

## SOP\_D-14\_Emergency\_Shutdown\_Rev5.docx

[Open the file](inputs/SOP_D-14_Emergency_Shutdown_Rev5.docx) · Word document, 38 KB

#### SOP D-14: Emergency shutdown of water mains

| Owner      | Douglas Garrett, Distribution Superintendent |
|------------|----------------------------------------------|
| Applies to | Dispatch, valve crews, on-call supervisors   |
| System     | Holland Mill (PWS 03-92-417)                 |
| Effective  | March 2, 2026                                |
| Replaces   | Rev. 4, August 2022                          |

##### 1. Purpose

When a main breaks, the crew closes the fewest streets it can, gets the water off, and Dispatch tells the right people. This procedure fixes the terms so that Dispatch, Operations and the Asset group count the same way.

##### 2. Finding the shutdown

Start at the break and go out along every connected main until you reach a valve that will shut off. Everything inside is the shutdown.

- A valve counts as a shutoff only if its most recent visit on the valve exercise log shows it can stop the water. If it cannot, go through it to the next one.

- A valve with no line on the log has not been exercised. Count it, and tell the crew it has not been exercised so they can have a second valve in mind.

- The booster station, the PRVs and any check valve are not shutoffs. Go through them to the next gate valve.

- Hydrant lead valves follow the same rules as valves in the street. If the break is on a hydrant lead and the lead valve holds, that is the whole shutdown.

Valves to close are all the open valves on the edge of the shutdown, including any on legs that go to a dead end. We close those too so the far side does not drain back. Do not list valves that end up inside the shutdown. A valve on the edge that is already closed goes on a separate "confirm shut" line, not on the close list.

##### 3. Who is out

Two groups are out of water, and Dispatch reports both:

- Isolated: served from a main inside the shutdown.

- Cut off: outside the shutdown, but with the valves closed there is no open route left from a supply.

Supplies are the City of Raleigh master meter (S-1) and any tank shown IN SERVICE in the facilities export. A supply that falls inside the shutdown is off.

Count customers, not meters. A customer is a dwelling unit or a business, so an apartment master meter counts for all its units (UNITS on the meter export). Accounts marked INACTIVE have had the meter pulled and count zero. Counts are taken before anyone opens an interconnect.

Accounts with CRIT = Y are called by phone before the first valve is turned, whether isolated or cut off. If the break is blowing, call while the crew is on the way.

Hydrants inside the shutdown or cut off are reported to Wake County fire communications by hydrant number.

##### 4. Interconnects

A few valves are kept closed in normal operation because they separate pressure zones. Opening one can sometimes put cut-off customers back on from the neighboring zone while the repair is made. It is allowed only when:

- the valve works,

- the customers who would be fed through it stay within acceptable service pressure, all of them, and

- the on-call supervisor approves it. Dispatch recommends. Dispatch does not order it.

The valve goes back to closed before the repaired main is returned to service.

##### 5. After the shutdown

- Crew calls in each valve as it closes, with the turns count, and Dispatch writes it on the work order.

- If water is still coming after the last valve, the crew says so and Dispatch reruns the shutdown with the suspect valve marked bad.

- Flush, disinfect and sample per SOP W-03. Advisories are decided by the ORC, not by Dispatch.

- Every valve touched gets a line on the exercise log within two working days.

##### 6. Revisions

| Rev. | Date          | Change                                                                 |
|------|---------------|------------------------------------------------------------------------|
| 3    | May 2019      | Hydrant reporting added                                                |
| 4    | August 2022   | Units replace meters in customer counts                                |
| 5    | March 2, 2026 | Cut-off customers reported separately. Interconnect section rewritten. |

## TarRiver\_quote\_TR-2611-08.pdf

[Open the file](inputs/TarRiver_quote_TR-2611-08.pdf) · PDF, 3 KB

```
Tar River Valve & Tap, LLC
1180 Depot Yard Road, Garner, NC 27529
NC Utility Contractor, unlimited
Quote TR-2611-08    November 10, 2026    Valid through January 31, 2027
To: Longleaf Water Service Company, Raleigh. Attn: Earl Dunn
Job: Gate valve repairs, Holland Mill system, quantities to be set by owner
Item
Work
Unit price
1
Mobilization, one release, any number of valves
$2,500
2
PAVED: expose box, raise to grade, patch, exercise valve
$1,650 each
3
SPINS: dig up, replace stem, nut and bonnet parts in place
$3,900 each
4
Valve turns but does not run its full travel: clear and work
with power exerciser until it seats
$950 each
5
FRZ or LEAKS: cut out and replace gate valve, 2 in.
$6,800 each
6
FRZ or LEAKS: cut out and replace gate valve, 6 in.
$9,200 each
7
FRZ or LEAKS: cut out and replace gate valve, 8 in.
$11,400 each
8
FRZ or LEAKS: cut out and replace gate valve, 12 in.
$18,600 each
Terms. Prices include traffic control, 811 locates, pavement patch and haul-off. Owner operates all other
valves and handles customer notice. Hydrant lead valves are priced the same as line valves of the same
size.
Item 4 is billed only if the valve seats. Items 2 and 3 include the parts needed to leave a working valve.
Items 5 to 8 will not respond to power exercising, we tried enough of them last spring to know.
One release means one purchase order and one continuous visit. A second visit is a second mobilization.
Schedule. Earliest start January 11, 2027. Allow 10 working days for up to 12 valves.
Net 30. Sales tax included.
John Carlson, estimator
```

## breaks\_to\_run.csv

[Open the file](inputs/breaks_to_run.csv) · CSV table, 1 KB

| WORK\_ORDER | REPORTED | LAT | LON | MAIN\_SIZE\_IN | MATERIAL | WHERE | CREW\_REMARKS |
|---|---|---|---|---|---|---|---|
| WO-23-11807 | 11/22/2023 06:40 | 35.590608 | -78.784817 | 6 | AC | Heron Ct, across from Memory Care entrance | Circumferential crack, AC main. Repaired with 12 in. full circle clamp. |
| WO-23-12230 | 12/14/2023 02:15 | 35.597980 | -78.789719 | 6 | CI | Spinner St between Spindle and Mill | Beam break, cast iron. Took over an hour to find valves that would hold. |
| WO-24-00318 | 1/9/2024 23:05 | 35.600942 | -78.802224 | 8 | DI | Ashby Glen Blvd, uphill of the entrance sign | Leak at bell joint, water across both lanes. |
| WO-24-00455 | 1/16/2024 04:50 | 35.603914 | -78.798393 | 8 | DI | Sorrell Rd about halfway up the hill | Pinhole cluster, 8 in. ductile. Replaced 10 ft. |
| WO-25-00731 | 2/3/2025 05:30 | 35.600002 | -78.775204 | 8 | DI | Eakes Landing Blvd, at the creek culvert | Pipe pulled apart at culvert, 8 in. |
| WO-25-01964 | 3/19/2025 14:20 | 35.608716 | -78.812180 | 8 | AC | Ridge Crossing Dr west of Ridge Church Rd | Contractor hit 8 in. main with auger. |
| WO-25-02877 | 5/7/2025 09:10 | 35.599597 | -78.790271 | 6 | CI | Holland Mill Rd in front of mill houses, EB lane | Old 6 in. cast iron, split bell. Not the 12. |
| WO-25-03340 | 6/4/2025 17:45 | 35.603025 | -78.783821 | 6 | DI | Flue Cured Way at hydrant | Hydrant lead leaking at the shoe, hydrant hit by delivery truck. |
| WO-26-04412 | 8/11/2026 11:00 | 35.592685 | -78.788596 | 12 | DI | Gin House easement below the PRV vault | 12 in. ductile, corrosion hole downstream of vault. |
| WO-26-05290 | 10/13/2026 03:35 | 35.596007 | -78.785775 | 6 | CI | Weaver St near Bobbin | Beam break, cast iron. |

## customer\_meters.csv

[Open the file](inputs/customer_meters.csv) · CSV table, 228 KB

| ACCT | SERVICE\_ADDRESS | NAME | CLASS | UNITS | CRIT | STATUS | AVG\_GPD | MAINID | X\_FT | Y\_FT | ELEV\_FT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 40210556 | 762 Foxglove Ct |   | RES | 1 | N | ACTIVE | 222 | WM-1272 | 2057959.8 | 672938.6 | 383.5 |
| 40211024 | 968 Larkspur Ln |   | RES | 1 | N | ACTIVE | 294 | WM-1270 | 2059604.7 | 672815.1 | 388.5 |
| 40211301 | 1283 Flue Cured Way |   | RES | 1 | N | ACTIVE | 208 | WM-1056 | 2062364.7 | 674833.0 | 413.8 |
| 40211913 | 2012 Cattail Dr |   | RES | 1 | N | ACTIVE | 185 | WM-1324 | 2068354.4 | 674976.3 | 404.2 |
| 40212012 | 1366 Auctioneer Ln |   | RES | 1 | N | ACTIVE | 181 | WM-1054 | 2063003.5 | 674399.8 | 418.6 |
| 40212155 | 850 Bay Mare Ln |   | RES | 1 | N | ACTIVE | 106 | WM-1240 | 2059343.3 | 677273.0 | 451.4 |
| 40213341 | 554 Serviceberry Way |   | RES | 1 | N | ACTIVE | 158 | WM-1116 | 2056973.2 | 677388.7 | 483.1 |
| 40213649 | 1577 Otter Slide Rd |   | RES | 1 | N | ACTIVE | 183 | WM-1175 | 2064018.3 | 669239.3 | 319.8 |
| 40213663 | 479 Sourwood Ct |   | RES | 1 | N | ACTIVE | 223 | WM-1115 | 2056369.7 | 677054.9 | 481.6 |
| 40214233 | 488 Serviceberry Way |   | RES | 1 | N | ACTIVE | 269 | WM-1116 | 2056474.3 | 677456.3 | 484.6 |
| 40214280 | 1962 Cattail Dr |   | RES | 1 | N | ACTIVE | 210 | WM-1324 | 2067974.0 | 675038.5 | 402.1 |
| 40214863 | 329 Serviceberry Way |   | RES | 1 | N | ACTIVE | 262 | WM-1116 | 2055240.2 | 677666.9 | 487.9 |
| 40215059 | 1321 Mussel Bend |   | RES | 1 | N | ACTIVE | 262 | WM-1356 | 2061847.9 | 669285.4 | 324.3 |
| 40215082 | 368 Sourwood Ct |   | RES | 1 | N | ACTIVE | 169 | WM-1115 | 2055529.2 | 677308.6 | 487.1 |
| 40215148 | 362 Cairn Ct |   | RES | 1 | N | ACTIVE | 235 | WM-1368 | 2055847.4 | 679287.6 | 500.6 |
| 40215165 | 1192 Creekside Dr |   | RES | 1 | N | ACTIVE | 191 | WM-1167 | 2061073.2 | 670833.8 | 343.5 |
| 40215509 | 608 Blackjack Rd |   | RES | 1 | N | ACTIVE | 252 | WM-1123 | 2057529.8 | 677912.0 | 485.2 |
| 40215535 | 927 Roan Ct |   | RES | 1 | N | ACTIVE | 229 | WM-1232 | 2059688.5 | 676089.7 | 449.3 |
| 40215623 | 840 Bay Mare Ln |   | RES | 1 | N | ACTIVE | 149 | WM-1240 | 2059266.2 | 677291.6 | 451.8 |
| 40215919 | 1288 Spinner St |   | RES | 1 | N | ACTIVE | 250 | WM-1013 | 2062115.4 | 672696.0 | 396.3 |
| 40216114 | 967 Roan Ct |   | RES | 1 | N | ACTIVE | 252 | WM-1232 | 2059988.3 | 676001.9 | 444.6 |
| 40216355 | 1471 Curing Ct |   | RES | 1 | N | ACTIVE | 249 | WM-1062 | 2064104.8 | 675512.9 | 418.2 |
| 40216448 | 291 Standpipe Rd |   | RES | 1 | N | ACTIVE | 177 | WM-1378 | 2055417.0 | 680326.8 | 498.4 |
| 40216576 | 1461 Warehouse Row |   | RES | 1 | N | ACTIVE | 222 | WM-1061 | 2063967.1 | 675169.0 | 414.0 |
| 40216628 | 1985 Pontoon Ct |   | RES | 1 | N | ACTIVE | 197 | WM-1322 | 2068072.1 | 674293.7 | 402.4 |
| 40216790 | 1433 Carder St |   | RES | 1 | N | ACTIVE | 169 | WM-1007 | 2063323.4 | 672732.3 | 402.2 |
| 40216811 | 1467 Flue Cured Way |   | RES | 1 | N | ACTIVE | 230 | WM-1056 | 2063835.7 | 674489.6 | 409.2 |
| 40216893 | 1227 Dragonfly Ln |   | RES | 1 | N | ACTIVE | 217 | WM-1360 | 2060969.2 | 669058.6 | 320.3 |
| 40216964 | 757 Foxglove Ct |   | RES | 1 | N | ACTIVE | 184 | WM-1272 | 2057896.4 | 672881.8 | 383.8 |
| 40217082 | 1460 Weaver St |   | RES | 1 | N | ACTIVE | 279 | WM-1019 | 2063481.4 | 671995.7 | 397.7 |
| 40217505 | 1443 Otter Slide Rd |   | RES | 1 | N | ACTIVE | 201 | WM-1175 | 2062920.2 | 669343.5 | 322.0 |
| 40217757 | 1412 Tobacco Barn Dr |   | RES | 1 | N | ACTIVE | 241 | WM-1052 | 2063350.2 | 673661.3 | 413.0 |
| 40217863 | 1103 Creekside Dr |   | RES | 1 | N | ACTIVE | 177 | WM-1167 | 2060358.0 | 670862.0 | 345.9 |
| 40218194 | 1421 Holland Mill Rd |   | RES | 1 | N | ACTIVE | 97 | WM-1001 | 2063284.7 | 673018.8 | 402.1 |
| 40218545 | 1503 Tobacco Barn Dr |   | RES | 1 | N | ACTIVE | 209 | WM-1052 | 2064053.1 | 673431.6 | 404.1 |
| 40218772 | 291 Lookout Ln |   | RES | 1 | N | ACTIVE | 118 | WM-1371 | 2055324.0 | 679656.0 | 496.9 |
| 40219193 | 1193 Selvage Ln |   | RES | 1 | N | ACTIVE | 251 | WM-1048 | 2061352.2 | 672379.0 | 392.5 |
| 40219514 | 2030 Eakes Landing Dr |   | RES | 1 | N | ACTIVE | 177 | WM-1318 | 2068405.2 | 673947.9 | 405.7 |
| 40220512 | 1136 Heron Ct |   | RES | 1 | N | ACTIVE | 234 | WM-1168 | 2060603.7 | 670543.0 | 339.5 |
| 40221042 | 2003 Pontoon Ct |   | RES | 1 | N | ACTIVE | 247 | WM-1322 | 2068214.1 | 674262.8 | 402.9 |
| 40221053 | 1353 Mussel Bend |   | RES | 1 | N | ACTIVE | 310 | WM-1356 | 2062104.5 | 669224.7 | 326.5 |
| 40221152 | 1038 Dapple Way |   | RES | 1 | N | ACTIVE | 193 | WM-1234 | 2060614.3 | 676192.5 | 445.7 |
| 40221256 | 1788 Boathouse Rd |   | RES | 1 | N | ACTIVE | 253 | WM-1329 | 2066780.2 | 675971.9 | 388.8 |
| 40221737 | 783 Larkspur Ln |   | RES | 1 | N | ACTIVE | 328 | WM-1269 | 2058166.2 | 673181.8 | 388.2 |
| 40221944 | 1304 Leaf House Rd |   | RES | 1 | N | ACTIVE | 172 | WM-1053 | 2062508.3 | 674191.6 | 416.1 |
| 40222006 | 1473 Leaf House Rd |   | RES | 1 | N | ACTIVE | 105 | WM-1053 | 2063831.6 | 673803.7 | 409.3 |
| 40222441 | 278 Summit Dr |   | RES | 1 | N | INACTIVE | 0 | WM-1367 | 2055088.6 | 679099.2 | 496.5 |
| 40222679 | 636 Sourwood Ct |   | RES | 1 | N | ACTIVE | 264 | WM-1115 | 2057556.2 | 676895.7 | 483.6 |
| 40222891 | 1380 Doffer St |   | RES | 1 | N | ACTIVE | 309 | WM-1014 | 2062849.4 | 672359.3 | 404.0 |
| 40223200 | 380 Ridge Crossing Dr |   | RES | 1 | N | ACTIVE | 181 | WM-1109 | 2055487.1 | 676660.4 | 476.6 |
| 40223332 | 1527 Cypress Knee Dr |   | RES | 1 | N | ACTIVE | 234 | WM-1364 | 2063339.8 | 668262.2 | 304.1 |
| 40223475 | 1347 Doffer St |   | RES | 1 | N | INACTIVE | 0 | WM-1014 | 2062564.6 | 672323.5 | 401.1 |
| 40223636 | 1294 Kingfisher Way |   | RES | 1 | N | ACTIVE | 137 | WM-1172 | 2061819.9 | 670021.2 | 325.7 |
| 40224476 | 1389 Kingfisher Way |   | RES | 1 | N | ACTIVE | 270 | WM-1172 | 2062547.5 | 669757.8 | 327.5 |
| 40224993 | 280 Blackjack Rd |   | RES | 1 | N | ACTIVE | 148 | WM-1123 | 2054935.7 | 678484.8 | 486.2 |
| 40225168 | 1438 Curing Ct |   | RES | 1 | N | ACTIVE | 330 | WM-1062 | 2063858.6 | 675585.9 | 422.2 |
| 40225203 | 1283 Curing Ct |   | RES | 1 | N | ACTIVE | 170 | WM-1062 | 2062579.8 | 675781.4 | 424.0 |
| 40225263 | 1244 Heron Ct |   | RES | 1 | N | ACTIVE | 254 | WM-1168 | 2061453.9 | 670432.0 | 331.2 |
| 40225333 | 1176 Dragonfly Ln |   | RES | 1 | N | ACTIVE | 290 | WM-1360 | 2060581.5 | 669181.8 | 325.7 |

… (2,831 more rows in the original file)

## facilities.geojson

[Open the file](inputs/facilities.geojson) · map data, 2 KB

```
{"type":"FeatureCollection","name":"facilities","crs":{"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2264"}},"features":[
{"type":"Feature","properties":{"FACID":"S-1","FTYPE":"SUPPLY","NAME":"City of Raleigh master meter vault","ZONE_IN":"CITY","ZONE_OUT":"MAIN","STATUS":"IN SERVICE","REMARKS":"16 in. tap, contract max 1.5 MGD"},"geometry":{"type":"Point","coordinates":[2069202.88,672070.87]}},
{"type":"Feature","properties":{"FACID":"T-1","FTYPE":"TANK","NAME":"Holland Mill elevated tank, 0.50 MG","ZONE_IN":"MAIN","ZONE_OUT":"MAIN","STATUS":"IN SERVICE","REMARKS":"Overflow 540.0"},"geometry":{"type":"Point","coordinates":[2052632.76,675337.11]}},
{"type":"Feature","properties":{"FACID":"T-2","FTYPE":"TANK","NAME":"Summit standpipe, 0.30 MG","ZONE_IN":"HIGH","ZONE_OUT":"HIGH","STATUS":"OUT OF SERVICE","REMARKS":"Overflow 620.0. Drained 10/19/2026 for interior/exterior recoat, contract return to service 2/26/2027"},"geometry":{"type":"Point","coordinates":[2054504.88,680554.78]}},
{"type":"Feature","properties":{"FACID":"BP-1","FTYPE":"BOOSTER","NAME":"Ridge Church booster station","ZONE_IN":"MAIN","ZONE_OUT":"HIGH","STATUS":"IN SERVICE","REMARKS":"2 x 450 gpm, standby generator. Holding High zone on VFD while T-2 is down"},"geometry":{"type":"Point","coordinates":[2056040.44,675265.62]}},
{"type":"Feature","properties":{"FACID":"PRV-1","FTYPE":"PRV","NAME":"Gin House PRV vault","ZONE_IN":"MAIN","ZONE_OUT":"LOW","STATUS":"IN SERVICE","REMARKS":"8 in. Cla-Val, set to hold 450 HGL"},"geometry":{"type":"Point","coordinates":[2062927.38,671000.53]}},
{"type":"Feature","properties":{"FACID":"PRV-2","FTYPE":"PRV","NAME":"Sedge Run PRV vault","ZONE_IN":"MAIN","ZONE_OUT":"LOW","STATUS":"IN SERVICE","REMARKS":"6 in. Cla-Val, set to hold 448 HGL"},"geometry":{"type":"Point","coordinates":[2059496.67,671131.67]}}
]}
```

## hydrants.geojson

[Open the file](inputs/hydrants.geojson) · map data, 40 KB

```
{"type":"FeatureCollection","name":"hydrants","crs":{"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2264"}},"features":[
{"type":"Feature","properties":{"HYDID":"FH-012","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1491"},"geometry":{"type":"Point","coordinates":[2054849.47,676795.4]}},
{"type":"Feature","properties":{"HYDID":"FH-013","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1506"},"geometry":{"type":"Point","coordinates":[2054973.8,677118.25]}},
{"type":"Feature","properties":{"HYDID":"FH-014","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1526"},"geometry":{"type":"Point","coordinates":[2055016.61,677752.17]}},
{"type":"Feature","properties":{"HYDID":"FH-015","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1543"},"geometry":{"type":"Point","coordinates":[2055113.97,678380.58]}},
{"type":"Feature","properties":{"HYDID":"FH-016","STREET":"Mountain Laurel Dr","ZONE":"HIGH","LEADID":"WM-1534"},"geometry":{"type":"Point","coordinates":[2055123.89,678077.47]}},
{"type":"Feature","properties":{"HYDID":"FH-017","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1512"},"geometry":{"type":"Point","coordinates":[2055126.49,677415.7]}},
{"type":"Feature","properties":{"HYDID":"FH-018","STREET":"Summit Dr","ZONE":"HIGH","LEADID":"WM-1734"},"geometry":{"type":"Point","coordinates":[2055328.52,679018.41]}},
{"type":"Feature","properties":{"HYDID":"FH-019","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1494"},"geometry":{"type":"Point","coordinates":[2055348.46,676656.18]}},
{"type":"Feature","properties":{"HYDID":"FH-021","STREET":"Lookout Ln","ZONE":"HIGH","LEADID":"WM-1748"},"geometry":{"type":"Point","coordinates":[2055350.19,679695.18]}},
{"type":"Feature","properties":{"HYDID":"FH-022","STREET":"Cairn Ct","ZONE":"HIGH","LEADID":"WM-1739"},"geometry":{"type":"Point","coordinates":[2055377.81,679316.16]}},
{"type":"Feature","properties":{"HYDID":"FH-023","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1507"},"geometry":{"type":"Point","coordinates":[2055462.22,676981.7]}},
{"type":"Feature","properties":{"HYDID":"FH-025","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1513"},"geometry":{"type":"Point","coordinates":[2055465.5,677284.78]}},
{"type":"Feature","properties":{"HYDID":"FH-026","STREET":"Standpipe Rd","ZONE":"HIGH","LEADID":"WM-1761"},"geometry":{"type":"Point","coordinates":[2055546.68,680358.69]}},
{"type":"Feature","properties":{"HYDID":"FH-027","STREET":"Firetower Rd","ZONE":"HIGH","LEADID":"WM-1753"},"geometry":{"type":"Point","coordinates":[2055549.75,679979.47]}},
{"type":"Feature","properties":{"HYDID":"FH-028","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1527"},"geometry":{"type":"Point","coordinates":[2055643.36,677593.34]}},
{"type":"Feature","properties":{"HYDID":"FH-029","STREET":"Mountain Laurel Dr","ZONE":"HIGH","LEADID":"WM-1535"},"geometry":{"type":"Point","coordinates":[2055650.89,677895.5]}},
{"type":"Feature","properties":{"HYDID":"FH-030","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1544"},"geometry":{"type":"Point","coordinates":[2055718.57,678253.78]}},
{"type":"Feature","properties":{"HYDID":"FH-032","STREET":"Cairn Ct","ZONE":"HIGH","LEADID":"WM-1741"},"geometry":{"type":"Point","coordinates":[2055862.12,679267.93]}},
{"type":"Feature","properties":{"HYDID":"FH-033","STREET":"Lookout Ln","ZONE":"HIGH","LEADID":"WM-1750"},"geometry":{"type":"Point","coordinates":[2055905.74,679587.47]}},
{"type":"Feature","properties":{"HYDID":"FH-035","STREET":"Summit Dr","ZONE":"HIGH","LEADID":"WM-1735"},"geometry":{"type":"Point","coordinates":[2055918.28,678914.26]}},
{"type":"Feature","properties":{"HYDID":"FH-036","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1508"},"geometry":{"type":"Point","coordinates":[2055935.12,676813.06]}},
{"type":"Feature","properties":{"HYDID":"FH-038","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1497"},"geometry":{"type":"Point","coordinates":[2055935.39,676500.15]}},
{"type":"Feature","properties":{"HYDID":"FH-039","STREET":"Firetower Rd","ZONE":"HIGH","LEADID":"WM-1754"},"geometry":{"type":"Point","coordinates":[2056098.18,679923.06]}},
{"type":"Feature","properties":{"HYDID":"FH-040","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1530"},"geometry":{"type":"Point","coordinates":[2056103.49,677491.39]}},
{"type":"Feature","properties":{"HYDID":"FH-041","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1516"},"geometry":{"type":"Point","coordinates":[2056104.95,677110.03]}},
{"type":"Feature","properties":{"HYDID":"FH-043","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1545"},"geometry":{"type":"Point","coordinates":[2056162.12,678190.89]}},
{"type":"Feature","properties":{"HYDID":"FH-044","STREET":"Standpipe Rd","ZONE":"HIGH","LEADID":"WM-1762"},"geometry":{"type":"Point","coordinates":[2056255.39,680247.03]}},
{"type":"Feature","properties":{"HYDID":"FH-045","STREET":"Mountain Laurel Dr","ZONE":"HIGH","LEADID":"WM-1538"},"geometry":{"type":"Point","coordinates":[2056345.61,677816.29]}},
{"type":"Feature","properties":{"HYDID":"FH-046","STREET":"Cairn Ct","ZONE":"HIGH","LEADID":"WM-1744"},"geometry":{"type":"Point","coordinates":[2056363.1,679183.52]}},
{"type":"Feature","properties":{"HYDID":"FH-048","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1500"},"geometry":{"type":"Point","coordinates":[2056424.65,676386.65]}},
{"type":"Feature","properties":{"HYDID":"FH-049","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1509"},"geometry":{"type":"Point","coordinates":[2056474.48,676731.01]}},
{"type":"Feature","properties":{"HYDID":"FH-050","STREET":"Summit Dr","ZONE":"HIGH","LEADID":"WM-1736"},"geometry":{"type":"Point","coordinates":[2056505.2,678840.36]}},
{"type":"Feature","properties":{"HYDID":"FH-051","STREET":"Lookout Ln","ZONE":"HIGH","LEADID":"WM-1751"},"geometry":{"type":"Point","coordinates":[2056548.28,679502.27]}},
{"type":"Feature","properties":{"HYDID":"FH-053","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1519"},"geometry":{"type":"Point","coordinates":[2056572.32,677071.01]}},
{"type":"Feature","properties":{"HYDID":"FH-055","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1531"},"geometry":{"type":"Point","coordinates":[2056613.23,677400.23]}},
{"type":"Feature","properties":{"HYDID":"FH-057","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1546"},"geometry":{"type":"Point","coordinates":[2056695.44,678119.69]}},
{"type":"Feature","properties":{"HYDID":"FH-058","STREET":"Standpipe Rd","ZONE":"HIGH","LEADID":"WM-1764"},"geometry":{"type":"Point","coordinates":[2056740.51,680123.85]}},
{"type":"Feature","properties":{"HYDID":"FH-060","STREET":"Firetower Rd","ZONE":"HIGH","LEADID":"WM-1757"},"geometry":{"type":"Point","coordinates":[2056745.2,679816.33]}},
{"type":"Feature","properties":{"HYDID":"FH-062","STREET":"Cairn Ct","ZONE":"HIGH","LEADID":"WM-1745"},"geometry":{"type":"Point","coordinates":[2056859.61,679117.13]}},
{"type":"Feature","properties":{"HYDID":"FH-063","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1502"},"geometry":{"type":"Point","coordinates":[2056979.7,676309.95]}},
{"type":"Feature","properties":{"HYDID":"FH-065","STREET":"Mountain Laurel Dr","ZONE":"HIGH","LEADID":"WM-1539"},"geometry":{"type":"Point","coordinates":[2057006.84,677713.59]}},
{"type":"Feature","properties":{"HYDID":"FH-067","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1510"},"geometry":{"type":"Point","coordinates":[2057043.36,676659.06]}},
{"type":"Feature","properties":{"HYDID":"FH-068","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1522"},"geometry":{"type":"Point","coordinates":[2057151.43,676960.45]}},
{"type":"Feature","properties":{"HYDID":"FH-069","STREET":"Summit Dr","ZONE":"HIGH","LEADID":"WM-1738"},"geometry":{"type":"Point","coordinates":[2057173.05,678653.74]}},
{"type":"Feature","properties":{"HYDID":"FH-071","STREET":"Lookout Ln","ZONE":"HIGH","LEADID":"WM-1752"},"geometry":{"type":"Point","coordinates":[2057206.65,679304.64]}},
{"type":"Feature","properties":{"HYDID":"FH-073","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1532"},"geometry":{"type":"Point","coordinates":[2057219.6,677287.2]}},
{"type":"Feature","properties":{"HYDID":"FH-074","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1548"},"geometry":{"type":"Point","coordinates":[2057223.64,677992.84]}},
{"type":"Feature","properties":{"HYDID":"FH-075","STREET":"Standpipe Rd","ZONE":"HIGH","LEADID":"WM-1766"},"geometry":{"type":"Point","coordinates":[2057317.11,679935.2]}},
{"type":"Feature","properties":{"HYDID":"FH-076","STREET":"Firetower Rd","ZONE":"HIGH","LEADID":"WM-1758"},"geometry":{"type":"Point","coordinates":[2057319.79,679600.27]}},
{"type":"Feature","properties":{"HYDID":"FH-077","STREET":"Cairn Ct","ZONE":"HIGH","LEADID":"WM-1746"},"geometry":{"type":"Point","coordinates":[2057331.47,678961.38]}},
{"type":"Feature","properties":{"HYDID":"FH-078","STREET":"Meadowsweet Way","ZONE":"MAIN","LEADID":"WM-1645"},"geometry":{"type":"Point","coordinates":[2057497.72,672649.32]}},
{"type":"Feature","properties":{"HYDID":"FH-079","STREET":"Sourwood Ct","ZONE":"HIGH","LEADID":"WM-1525"},"geometry":{"type":"Point","coordinates":[2057519.04,676861.57]}},
{"type":"Feature","properties":{"HYDID":"FH-080","STREET":"Bellwort Dr","ZONE":"MAIN","LEADID":"WM-1657"},"geometry":{"type":"Point","coordinates":[2057548.69,671972.78]}},
{"type":"Feature","properties":{"HYDID":"FH-081","STREET":"Foxglove Ct","ZONE":"MAIN","LEADID":"WM-1641"},"geometry":{"type":"Point","coordinates":[2057570.86,672948.33]}},
{"type":"Feature","properties":{"HYDID":"FH-082","STREET":"Trillium Trl","ZONE":"MAIN","LEADID":"WM-1651"},"geometry":{"type":"Point","coordinates":[2057580.91,672267.19]}},
{"type":"Feature","properties":{"HYDID":"FH-083","STREET":"Chestnut Oak Ln","ZONE":"HIGH","LEADID":"WM-1511"},"geometry":{"type":"Point","coordinates":[2057585.82,676509.02]}},
{"type":"Feature","properties":{"HYDID":"FH-085","STREET":"Ridge Crossing Dr","ZONE":"HIGH","LEADID":"WM-1505"},"geometry":{"type":"Point","coordinates":[2057605.94,676164.14]}},
{"type":"Feature","properties":{"HYDID":"FH-086","STREET":"Mountain Laurel Dr","ZONE":"HIGH","LEADID":"WM-1542"},"geometry":{"type":"Point","coordinates":[2057656.05,677478.32]}},
{"type":"Feature","properties":{"HYDID":"FH-087","STREET":"Larkspur Ln","ZONE":"MAIN","LEADID":"WM-1636"},"geometry":{"type":"Point","coordinates":[2057683.04,673299.3]}},
{"type":"Feature","properties":{"HYDID":"FH-089","STREET":"Serviceberry Way","ZONE":"HIGH","LEADID":"WM-1533"},"geometry":{"type":"Point","coordinates":[2057686.51,677163.57]}},
{"type":"Feature","properties":{"HYDID":"FH-090","STREET":"Blackjack Rd","ZONE":"HIGH","LEADID":"WM-1549"},"geometry":{"type":"Point","coordinates":[2057804.68,677773.5]}},
{"type":"Feature","properties":{"HYDID":"FH-092","STREET":"Ashby Glen Dr","ZONE":"MAIN","LEADID":"WM-1629"},"geometry":{"type":"Point","coordinates":[2057850.31,673589.37]}},
{"type":"Feature","properties":{"HYDID":"FH-094","STREET":"Meadowsweet Way","ZONE":"MAIN","LEADID":"WM-1646"},"geometry":{"type":"Point","coordinates":[2058042.31,672565.18]}},
{"type":"Feature","properties":{"HYDID":"FH-095","STREET":"Bellwort Dr","ZONE":"MAIN","LEADID":"WM-1658"},"geometry":{"type":"Point","coordinates":[2058113.51,671838.75]}},
{"type":"Feature","properties":{"HYDID":"FH-096","STREET":"Trillium Trl","ZONE":"MAIN","LEADID":"WM-1652"},"geometry":{"type":"Point","coordinates":[2058174.68,672174.26]}},
{"type":"Feature","properties":{"HYDID":"FH-097","STREET":"Foxglove Ct","ZONE":"MAIN","LEADID":"WM-1642"},"geometry":{"type":"Point","coordinates":[2058237.11,672875.91]}},
{"type":"Feature","properties":{"HYDID":"FH-098","STREET":"Larkspur Ln","ZONE":"MAIN","LEADID":"WM-1637"},"geometry":{"type":"Point","coordinates":[2058305.23,673171.45]}},

… (the rest is in the original file)
```

## system\_valves.geojson

[Open the file](inputs/system_valves.geojson) · map data, 184 KB

```
{"type":"FeatureCollection","name":"system_valves","crs":{"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2264"}},"features":[
{"type":"Feature","properties":{"VALVEID":"GV-0101","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 8 ft N of Carder St","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2061628.88,673022.76]}},
{"type":"Feature","properties":{"VALVEID":"GV-0102","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 7 ft S of Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2061668.77,673284.13]}},
{"type":"Feature","properties":{"VALVEID":"GV-0103","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Holland Mill Rd, 7 ft E of Loom Ave","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2061676.66,673289.6]}},
{"type":"Feature","properties":{"VALVEID":"GV-0104","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-202 lead, Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062397.36,673198.94]}},
{"type":"Feature","properties":{"VALVEID":"GV-0105","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-186 lead, Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062003.95,673237.51]}},
{"type":"Feature","properties":{"VALVEID":"GV-0106","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 8 ft N of Carder St","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062855.83,672864.52]}},
{"type":"Feature","properties":{"VALVEID":"GV-0108","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-251 lead, Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2063428.14,673008.56]}},
{"type":"Feature","properties":{"VALVEID":"GV-0109","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-229 lead, Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062953.73,673122.63]}},
{"type":"Feature","properties":{"VALVEID":"GV-0110","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 6 ft S of Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062916.52,673126.14]}},
{"type":"Feature","properties":{"VALVEID":"GV-0111","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Holland Mill Rd, 7 ft E of Mill Ave","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062925.16,673131.28]}},
{"type":"Feature","properties":{"VALVEID":"GV-0112","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Holland Mill Rd, 8 ft W of Mill Ave","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2062909.69,673133.78]}},
{"type":"Feature","properties":{"VALVEID":"GV-0113","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Bobbin St, 7 ft S of Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2064148.48,672825.2]}},
{"type":"Feature","properties":{"VALVEID":"GV-0114","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Holland Mill Rd, 5 ft W of Bobbin St","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2064145.52,672832.51]}},
{"type":"Feature","properties":{"VALVEID":"GV-0115","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-278 lead, Holland Mill Rd","YR_INST":1954},"geometry":{"type":"Point","coordinates":[2063897.52,672882.24]}},
{"type":"Feature","properties":{"VALVEID":"GV-0117","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-173 lead, Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061771.81,671969.37]}},
{"type":"Feature","properties":{"VALVEID":"GV-0118","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-177 lead, Weaver St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061822.59,672200.29]}},
{"type":"Feature","properties":{"VALVEID":"GV-0119","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 8 ft S of Selvage Ln","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061595.92,672260.56]}},
{"type":"Feature","properties":{"VALVEID":"GV-0120","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 6 ft N of Selvage Ln","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061597.29,672274.59]}},
{"type":"Feature","properties":{"VALVEID":"GV-0122","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Doffer St, 7 ft E of Loom Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061614.86,672511.36]}},
{"type":"Feature","properties":{"VALVEID":"GV-0123","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-174 lead, Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061787.14,672718.08]}},
{"type":"Feature","properties":{"VALVEID":"GV-0124","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 5 ft S of Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061612.46,672757.95]}},
{"type":"Feature","properties":{"VALVEID":"GV-0125","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Spinner St, 8 ft E of Loom Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061619.71,672760.76]}},
{"type":"Feature","properties":{"VALVEID":"GV-0126","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Loom Ave, 7 ft N of Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061612.79,672769.25]}},
{"type":"Feature","properties":{"VALVEID":"GV-0127","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Carder St, 8 ft E of Loom Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061635.89,673012.79]}},
{"type":"Feature","properties":{"VALVEID":"GV-0128","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Shuttle St, 4 ft E of Mill Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062774.48,671792.32]}},
{"type":"Feature","properties":{"VALVEID":"GV-0129","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Shuttle St, 5 ft W of Mill Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062765.59,671792.92]}},
{"type":"Feature","properties":{"VALVEID":"GV-0130","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 5 ft N of Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062770.76,671797.05]}},
{"type":"Feature","properties":{"VALVEID":"GV-0132","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-191 lead, Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062212.75,671856.63]}},
{"type":"Feature","properties":{"VALVEID":"GV-0134","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 6 ft S of Weaver St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062786.45,672055.52]}},
{"type":"Feature","properties":{"VALVEID":"GV-0135","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Weaver St, 5 ft E of Mill Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062791.97,672061.51]}},
{"type":"Feature","properties":{"VALVEID":"GV-0136","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 5 ft N of Weaver St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062786.68,672067.52]}},
{"type":"Feature","properties":{"VALVEID":"GV-0137","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-201 lead, Weaver St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062331.77,672107.42]}},
{"type":"Feature","properties":{"VALVEID":"GV-0139","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Doffer St, 7 ft W of Mill Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062789.63,672332.33]}},
{"type":"Feature","properties":{"VALVEID":"GV-0140","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Mill Ave, 6 ft N of Doffer St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062796.44,672338.14]}},
{"type":"Feature","properties":{"VALVEID":"GV-0141","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-206 lead, Doffer St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062436.16,672365.33]}},
{"type":"Feature","properties":{"VALVEID":"GV-0143","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Doffer St, 4 ft E of Spindle Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062197.07,672388.54]}},
{"type":"Feature","properties":{"VALVEID":"GV-0144","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-181 lead, Doffer St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061945.79,672433.31]}},
{"type":"Feature","properties":{"VALVEID":"GV-0146","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-217 lead, Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062766.61,672600.6]}},
{"type":"Feature","properties":{"VALVEID":"GV-0147","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Spindle Ave, 4 ft S of Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062204.19,672651.31]}},
{"type":"Feature","properties":{"VALVEID":"GV-0148","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-190 lead, Spinner St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062137.46,672666.26]}},
{"type":"Feature","properties":{"VALVEID":"GV-0149","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-214 lead, Carder St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062599.68,672885.32]}},
{"type":"Feature","properties":{"VALVEID":"GV-0150","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Spindle Ave, 8 ft S of Carder St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062232.39,672914.7]}},
{"type":"Feature","properties":{"VALVEID":"GV-0151","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Carder St, 5 ft E of Spindle Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062238.9,672922.11]}},
{"type":"Feature","properties":{"VALVEID":"GV-0152","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Carder St, 5 ft W of Spindle Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062228.81,672923.02]}},
{"type":"Feature","properties":{"VALVEID":"GV-0153","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-185 lead, Carder St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2061986.55,672953.13]}},
{"type":"Feature","properties":{"VALVEID":"GV-0154","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-268 lead, Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2063649.1,671681.1]}},
{"type":"Feature","properties":{"VALVEID":"GV-0156","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-243 lead, Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2063221.97,671748.6]}},
{"type":"Feature","properties":{"VALVEID":"GV-0157","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"HYDRANT","LOCATION":"Hydrant FH-220 lead, Shuttle St","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2062820.61,671785.83]}},
{"type":"Feature","properties":{"VALVEID":"GV-0158","VTYPE":"GATE","SIZE_IN":6,"NORMPOS":"OPEN","USE":"LINE","LOCATION":"Weaver St, 6 ft E of Warp Ave","YR_INST":1956},"geometry":{"type":"Point","coordinates":[2063392.86,671985.21]}},

… (the rest is in the original file)
```

## valve\_exercise\_log.xlsx

[Open the file](inputs/valve_exercise_log.xlsx) · Excel workbook, 55 KB

**Sheet: Log**

| Valve exercise log - Holland Mill system (PWS 03-92-417) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Keyed from crew field sheets. One line per valve per visit. Last sheet keyed: 11/6/2026 |   |   |   |   |   |   |   |   |   |
| ENTRY | DATE | VALVE ID | SIZE | CREW | RESULT | TURNS | FOUND | LEFT | NOTES |
| 2103 | 2021-03-01 | GV-0543 | 6 | E. Dunn / crew 2 | OK | 19 | O | O | Slight seep at packing |
| 2104 | 2021-03-02 | GV-0759 | 8 | E. Dunn / crew 2 | OK | 25 | O | O |   |
| 2105 | 2021-03-11 | GV-0266 | 6 | crew 4 | HARD | 19 | O | O |   |
| 2106 | 2021-03-12 | GV-0464 | 6 | E. Dunn / crew 2 | OK | 20 | O | O |   |
| 2107 | 2021-03-11 | GV-0862 | 6 | Contract - TRVT | OK | 20 | O | O |   |
| 2108 | 2021-03-12 | GV-0195 | 8 | crew 4 | OK | 26 | O | O |   |
| 2109 | 2021-03-16 | GV-0680 | 6 | crew 4 | OK | 21 | O | O |   |
| 2110 | 2021-03-16 | GV-0583 | 12 | E. Dunn / crew 2 | OK | 39 | O | O | No ID tag, confirmed off map |
| 2111 | 2021-03-17 | GV-1005 | 12 | E. Dunn / crew 2 | OK | 39 | O | O |   |
| 2112 | 2021-03-18 | GV-0527 | 12 | E. Dunn / crew 2 | OK | 38 | O | O | Painted blue |
| 2113 | 2021-03-18 | GV-0982 | 6 | crew 4 | OK | 21 | O | O | Riser OK |
| 2114 | 2021-03-19 | GV-0736 | 6 | crew 4 | OK | 20 | O | O |   |
| 2115 | 2021-03-23 | GV-0358 | 6 | crew 4 | OK | 20 | O | O | Lid swapped |
| 2116 | 2021-03-31 | GV-1008 | 12 | Contract - TRVT | OK | 39 | O | O | No ID tag, confirmed off map |
| 2117 | 2021-04-01 | GV-0855 | 6 | crew 4 | OK | 21 | O | O |   |
| 2118 | 2021-04-09 | GV-0186 | 6 | crew 4 | OK | 21 | O | O | No ID tag, confirmed off map |
| 2119 | 2021-04-15 | GV-0700 | 6 | E. Dunn / crew 2 | OK | 21 | O | O |   |
| 2120 | 2021-04-19 | GV-0536 | 6 | E. Dunn / crew 2 | PAVED |   |   |   | Under overlay, metal detector hit |
| 2121 | 2021-04-16 | GV-0571 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Riser OK |
| 2122 | 2021-04-20 | GV-0595 | 6 | Contract - TRVT | OK | 20 | O | O |   |
| 2123 | 2021-04-23 | GV-0269 | 6 | crew 4 | OK | 19 | O | O |   |
| 2124 | 2021-04-28 | GV-0489 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Box full of mud, vac'd out |
| 2125 | 2021-04-29 | GV-0340 | 6 | crew 4 | PAVED |   |   |   | Under overlay, metal detector hit |
| 2126 | 2021-04-29 | GV-0663 | 6 | E. Dunn / crew 2 | OK | 20 | O | O |   |
| 2127 | 2021-04-27 | GV-0896 | 6 | Contract - TRVT | OK | 21 | O | O | Box full of mud, vac'd out |
| 2128 | 2021-04-29 | GV-0678 | 8 | crew 4 | OK | 27 | O | O | Riser OK |
| 2129 | 2021-05-12 | GV-0355 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Cotter key lid |
| 2130 | 2021-05-10 | GV-0247 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Box full of mud, vac'd out |
| 2131 | 2021-05-11 | GV-0803 | 6 | E. Dunn / crew 2 | OK | 21 | O | O |   |
| 2132 | 2021-05-21 | GV-0718 | 6 | crew 4 | OK | 20 | O | O |   |
| 2133 | 2021-05-24 | GV-0852 | 6 | crew 4 | OK | 20 | O | O |   |
| 2134 | 2021-05-25 | GV-0753 | 8 | E. Dunn / crew 2 | FRZ | 0 | O | O | Would not budge w/ machine |
| 2135 | 2021-05-28 | GV-0114 | 6 | Contract - TRVT | OK | 21 | O | O | Riser OK |
| 2136 | 2021-06-02 | GV-0530 | 6 | crew 4 | OK | 21 | O | O | Box full of mud, vac'd out |
| 2137 | 2021-06-03 | GV-0568 | 6 | Contract - TRVT | OK | 19 | O | O |   |
| 2138 | 2021-06-07 | GV-0330 | 6 | crew 4 | OK | 20 | O | O |   |
| 2139 | 2021-06-08 | GV-0991 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Lid swapped |
| 2140 | 2021-06-17 | GV-0233 | 6 | E. Dunn / crew 2 | OK | 19 | O | O | Parked car, came back pm |
| 2141 | 2021-06-28 | GV-0259 | 6 | Contract - TRVT | OK | 20 | O | O |   |
| 2142 | 2021-06-28 | GV-0404 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | No ID tag, confirmed off map |
| 2143 | 2021-07-01 | GV-0417 | 6 | E. Dunn / crew 2 | OK | 20 | O | O |   |
| 2144 | 2021-07-02 | GV-0127 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Parked car, came back pm |
| 2145 | 2021-07-05 | GV-0665 | 6 | crew 4 | OK | 21 | O | O | No ID tag, confirmed off map |
| 2146 | 2021-07-13 | GV-0132 | 6 | E. Dunn / crew 2 | HARD | 20 | O | O | Box full of mud, vac'd out |
| 2147 | 2021-07-12 | GV-0271 | 6 | E. Dunn / crew 2 | OK | 20 | O | O |   |
| 2148 | 2021-07-15 | GV-0562 | 6 | crew 4 | OK | 21 | O | O |   |
| 2149 | 2021-07-14 | GV-1001 | 6 | crew 4 | OK | 21 | O | O | Cotter key lid |
| 2150 | 2021-07-16 | GV-0783 | 6 | Contract - TRVT | OK | 20 | O | O | Slight seep at packing |
| 2151 | 2021-07-15 | GV-0248 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Lid swapped |
| 2152 | 2021-07-21 | GV-0101 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Box full of mud, vac'd out |
| 2153 | 2021-07-20 | GV-0540 | 6 | crew 4 | OK | 20 | O | O |   |
| 2155 | 2021-07-26 | GV-0229 | 6 | Contract - TRVT | OK | 20 | O | O |   |
| 2156 | 2021-07-29 | GV-0933 | 6 | E. Dunn / crew 2 | OK | 20 | O | O | Box full of mud, vac'd out |
| 2157 | 2021-07-29 | GV-0295 | 6 | crew 4 | OK | 21 | O | O |   |
| 2158 | 2021-04-06 | GV-0762 | 6 | crew 4 | OK | 20 | O | O |   |
| 2159 | 2021-08-06 | GV-0397 | 6 | crew 4 | OK | 9 | O | O |   |
| 2160 | 2021-08-06 | GV-0305 | 6 | crew 4 | OK | 6 | O | O |   |

… (1,025 more rows in the original file)

**Sheet: Codes**

| RESULT | Meaning on the field sheet |
|---|---|
| OK | Box found, key on the nut, valve turned, left in normal position |
| HARD | Same as OK but needed the machine |
| PAVED | Box paved over or buried, could not get on it |
| SPINS | Nut or stem turns free, gate not moving |
| FRZ | Seized. See FOUND / LEFT for where the gate is sitting |
| LEAKS | Closed all the way, still passes water |
| Other columns |   |
| TURNS | Turns counted one way on the key or machine |
| FOUND / LEFT | O = open, C = closed |
| SIZE | Inches |

## water\_mains.geojson

[Open the file](inputs/water_mains.geojson) · map data, 230 KB

```
{"type":"FeatureCollection","name":"water_mains","crs":{"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::2264"}},"features":[
{"type":"Feature","properties":{"MAINID":"WM-1001","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1954,"STREET":"Holland Mill Rd","ZONE":"MAIN","LEN_FT":2527.1},"geometry":{"type":"LineString","coordinates":[[2061669.99,673290.78],[2061710.03,673283.47],[2061750.08,673276.45],[2061790.26,673269.82],[2061830.55,673263.56],[2061870.95,673257.68],[2061911.47,673252.13],[2061952.09,673246.9],[2061992.8,673241.95],[2062033.61,673237.27],[2062074.5,673232.82],[2062115.47,673228.55],[2062156.5,673224.45],[2062197.6,673220.47],[2062403.67,673201.01],[2062486.22,673192.72],[2062527.48,673188.32],[2062568.73,673183.72],[2062609.96,673178.86],[2062651.16,673173.74],[2062692.32,673168.32],[2062733.44,673162.58],[2062774.52,673156.51],[2062815.54,673150.08],[2062856.52,673143.3],[2062897.43,673136.14],[2062938.29,673128.61],[2062979.09,673120.7],[2063019.82,673112.42],[2063060.5,673103.78],[2063101.12,673094.79],[2063141.68,673085.46],[2063182.18,673075.82],[2063222.63,673065.88],[2063263.03,673055.66],[2063303.39,673045.21],[2063343.7,673034.54],[2063383.98,673023.68],[2063464.45,673001.58],[2063625.21,672956.81],[2063705.6,672934.77],[2063745.82,672923.98],[2063786.06,672913.37],[2063826.33,672903.0],[2063866.64,672892.89],[2063906.98,672883.08],[2063947.37,672873.58],[2063987.8,672864.44],[2064028.28,672855.66],[2064068.81,672847.26],[2064109.4,672839.27],[2064150.09,672831.51]]}},
{"type":"Feature","properties":{"MAINID":"WM-1002","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1954,"STREET":"Loom Ave","ZONE":"MAIN","LEN_FT":279.9},"geometry":{"type":"LineString","coordinates":[[2061670.1,673290.71],[2061663.35,673256.28],[2061657.0,673221.67],[2061651.07,673187.08],[2061645.57,673152.51],[2061640.52,673117.94],[2061635.92,673083.39],[2061631.77,673048.85],[2061628.19,673014.34]]}},
{"type":"Feature","properties":{"MAINID":"WM-1005","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1954,"STREET":"Mill Ave","ZONE":"MAIN","LEN_FT":283.1},"geometry":{"type":"LineString","coordinates":[[2062918.01,673132.31],[2062900.73,673064.12],[2062892.38,673029.83],[2062884.23,672995.43],[2062876.31,672960.91],[2062868.68,672926.27],[2062861.34,672891.5],[2062854.4,672856.51]]}},
{"type":"Feature","properties":{"MAINID":"WM-1006","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1954,"STREET":"Bobbin St","ZONE":"MAIN","LEN_FT":275.8},"geometry":{"type":"LineString","coordinates":[[2064149.94,672831.71],[2064141.95,672797.86],[2064133.67,672764.16],[2064125.24,672730.59],[2064082.3,672564.23]]}},
{"type":"Feature","properties":{"MAINID":"WM-1007","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Carder St","ZONE":"MAIN","LEN_FT":2500.4},"geometry":{"type":"LineString","coordinates":[[2061628.15,673014.32],[2061666.89,673005.6],[2061705.86,672997.31],[2061744.96,672989.42],[2061784.18,672981.96],[2061823.54,672974.9],[2061863.03,672968.24],[2061902.63,672961.97],[2061942.36,672956.08],[2061982.21,672950.54],[2062022.17,672945.33],[2062062.24,672940.43],[2062102.4,672935.8],[2062142.66,672931.42],[2062183.01,672927.26],[2062263.94,672919.43],[2062467.24,672901.0],[2062508.0,672897.2],[2062589.56,672889.2],[2062630.34,672884.92],[2062671.12,672880.41],[2062711.88,672875.65],[2062752.62,672870.6],[2062793.34,672865.25],[2062834.02,672859.56],[2062874.67,672853.54],[2062915.28,672847.15],[2062955.85,672840.4],[2062996.38,672833.27],[2063036.86,672825.76],[2063077.3,672817.88],[2063117.69,672809.63],[2063158.03,672801.01],[2063198.33,672792.05],[2063238.58,672782.75],[2063278.8,672773.13],[2063318.98,672763.23],[2063359.13,672753.06],[2063399.24,672742.66],[2063439.34,672732.05],[2063479.42,672721.27],[2063559.54,672699.33],[2063719.83,672655.04],[2063800.09,672633.3],[2063840.28,672622.66],[2063880.51,672612.23],[2063920.78,672602.04],[2063961.11,672592.12],[2064001.49,672582.51],[2064041.94,672573.21],[2064082.41,672564.46]]}},
{"type":"Feature","properties":{"MAINID":"WM-1010","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Spinner St","ZONE":"MAIN","LEN_FT":264.8},"geometry":{"type":"LineString","coordinates":[[2061612.54,672762.75],[2061649.1,672753.36],[2061685.77,672744.24],[2061722.55,672735.48],[2061759.43,672727.1],[2061796.43,672719.1],[2061833.53,672711.48],[2061870.77,672704.18]]}},
{"type":"Feature","properties":{"MAINID":"WM-1013","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Spinner St","ZONE":"MAIN","LEN_FT":2124.1},"geometry":{"type":"LineString","coordinates":[[2061939.8,672691.85],[2061979.23,672685.46],[2062018.71,672679.41],[2062058.31,672673.74],[2062098.02,672668.43],[2062137.83,672663.45],[2062177.74,672658.78],[2062217.75,672654.38],[2062257.84,672650.23],[2062298.01,672646.29],[2062338.25,672642.52],[2062418.92,672635.35],[2062580.8,672621.34],[2062661.87,672613.88],[2062702.41,672609.9],[2062742.94,672605.7],[2062783.47,672601.27],[2062823.97,672596.56],[2062864.46,672591.55],[2062904.91,672586.22],[2062945.33,672580.55],[2062985.71,672574.52],[2063026.06,672568.12],[2063066.36,672561.34],[2063106.62,672554.17],[2063146.83,672546.62],[2063187.0,672538.69],[2063227.13,672530.38],[2063267.21,672521.7],[2063307.26,672512.68],[2063347.26,672503.33],[2063387.24,672493.67],[2063427.18,672483.72],[2063467.1,672473.52],[2063507.0,672463.09],[2063546.88,672452.48],[2063626.63,672430.81],[2063786.24,672386.83],[2063866.22,672365.15],[2063906.27,672354.53],[2063946.37,672344.11],[2063986.53,672333.91],[2064026.94,672323.98]]}},
{"type":"Feature","properties":{"MAINID":"WM-1014","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Doffer St","ZONE":"MAIN","LEN_FT":2426.7},"geometry":{"type":"LineString","coordinates":[[2061607.82,672513.66],[2061645.51,672502.71],[2061683.31,672492.17],[2061721.19,672481.95],[2061759.16,672472.1],[2061797.22,672462.62],[2061835.38,672453.53],[2061873.63,672444.85],[2061911.98,672436.59],[2061950.43,672428.75],[2061988.99,672421.33],[2062027.65,672414.32],[2062066.4,672407.73],[2062105.26,672401.55],[2062144.21,672395.75],[2062183.25,672390.32],[2062222.39,672385.24],[2062261.6,672380.5],[2062300.9,672376.05],[2062340.27,672371.87],[2062379.71,672367.93],[2062419.2,672364.19],[2062498.35,672357.2],[2062657.07,672344.01],[2062736.52,672337.2],[2062776.23,672333.6],[2062815.94,672329.84],[2062855.63,672325.87],[2062895.29,672321.66],[2062934.92,672317.19],[2062974.52,672312.43],[2063014.07,672307.35],[2063053.58,672301.94],[2063093.05,672296.18],[2063132.46,672290.06],[2063171.83,672283.57],[2063211.14,672276.7],[2063250.4,672269.46],[2063289.6,672261.84],[2063328.75,672253.85],[2063367.85,672245.5],[2063406.91,672236.82],[2063445.92,672227.8],[2063484.89,672218.48],[2063523.82,672208.88],[2063562.72,672199.02],[2063601.59,672188.94],[2063679.29,672168.22],[2063718.12,672157.66],[2063912.41,672104.32],[2063990.51,672083.44]]}},
{"type":"Feature","properties":{"MAINID":"WM-1017","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Weaver St","ZONE":"MAIN","LEN_FT":1479.4},"geometry":{"type":"LineString","coordinates":[[2061596.62,672268.96],[2061634.95,672257.02],[2061673.29,672245.49],[2061711.67,672234.19],[2061750.11,672223.18],[2061788.61,672212.47],[2061827.17,672202.1],[2061865.81,672192.09],[2061904.52,672182.46],[2061943.31,672173.23],[2061982.18,672164.41],[2062021.13,672156.01],[2062060.17,672148.04],[2062099.3,672140.5],[2062138.51,672133.4],[2062177.8,672126.71],[2062217.17,672120.44],[2062256.62,672114.56],[2062296.15,672109.08],[2062335.75,672103.95],[2062375.42,672099.17],[2062415.14,672094.69],[2062454.93,672090.5],[2062494.76,672086.57],[2062534.64,672082.84],[2062574.55,672079.3],[2062654.46,672072.61],[2062814.37,672059.68],[2062894.25,672052.81],[2062934.15,672049.14],[2062974.01,672045.27],[2063013.82,672041.16],[2063053.43,672036.75]]}},
{"type":"Feature","properties":{"MAINID":"WM-1019","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Weaver St","ZONE":"MAIN","LEN_FT":872.4},"geometry":{"type":"LineString","coordinates":[[2063123.8,672028.54],[2063163.07,672023.16],[2063202.33,672017.64],[2063241.52,672011.75],[2063280.64,672005.51],[2063319.69,671998.89],[2063358.67,671991.9],[2063397.58,671984.53],[2063436.42,671976.8],[2063475.19,671968.71],[2063513.89,671960.28],[2063552.53,671951.51],[2063591.11,671942.44],[2063629.64,671933.08],[2063668.11,671923.46],[2063706.54,671913.61],[2063744.94,671903.56],[2063821.64,671882.99],[2063974.82,671840.82]]}},
{"type":"Feature","properties":{"MAINID":"WM-1020","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Shuttle St","ZONE":"MAIN","LEN_FT":887.9},"geometry":{"type":"LineString","coordinates":[[2061565.76,672029.55],[2061643.1,672005.41],[2061681.84,671993.46],[2061720.61,671981.68],[2061759.42,671970.1],[2061798.26,671958.75],[2061837.16,671947.67],[2061876.11,671936.88],[2061915.12,671926.41],[2061954.18,671916.29],[2061993.32,671906.54],[2062032.52,671897.18],[2062071.8,671888.23],[2062111.15,671879.69],[2062150.57,671871.57],[2062190.07,671863.87],[2062229.64,671856.61],[2062269.28,671849.76],[2062308.99,671843.33],[2062348.78,671837.3],[2062388.62,671831.66],[2062428.48,671826.46]]}},
{"type":"Feature","properties":{"MAINID":"WM-1021","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Shuttle St","ZONE":"MAIN","LEN_FT":1489.5},"geometry":{"type":"LineString","coordinates":[[2062499.74,671817.9],[2062540.04,671813.46],[2062580.41,671809.34],[2062620.82,671805.46],[2062661.25,671801.79],[2062742.16,671794.92],[2062903.96,671781.99],[2062984.72,671775.3],[2063025.03,671771.75],[2063065.3,671768.04],[2063105.5,671764.11],[2063145.65,671759.95],[2063185.72,671755.51],[2063225.72,671750.78],[2063265.63,671745.73],[2063305.47,671740.35],[2063345.22,671734.62],[2063384.87,671728.52],[2063424.44,671722.05],[2063463.91,671715.2],[2063503.3,671707.99],[2063542.59,671700.4],[2063581.79,671692.44],[2063620.9,671684.13],[2063659.93,671675.49],[2063698.88,671666.53],[2063737.75,671657.27],[2063776.55,671647.75],[2063815.28,671637.98],[2063853.95,671628.0],[2063892.56,671617.84],[2063969.61,671597.28]]}},
{"type":"Feature","properties":{"MAINID":"WM-1022","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Loom Ave","ZONE":"MAIN","LEN_FT":252.0},"geometry":{"type":"LineString","coordinates":[[2061628.22,673014.32],[2061624.64,672978.32],[2061621.68,672942.35],[2061619.13,672906.39],[2061616.99,672870.45],[2061615.2,672834.54],[2061613.73,672798.67],[2061612.48,672762.92]]}},
{"type":"Feature","properties":{"MAINID":"WM-1023","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Loom Ave","ZONE":"MAIN","LEN_FT":249.3},"geometry":{"type":"LineString","coordinates":[[2061612.59,672762.7],[2061611.57,672727.03],[2061610.8,672691.28],[2061607.74,672513.7]]}},
{"type":"Feature","properties":{"MAINID":"WM-1024","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Loom Ave","ZONE":"MAIN","LEN_FT":245.1},"geometry":{"type":"LineString","coordinates":[[2061607.78,672513.52],[2061607.0,672478.28],[2061606.01,672443.08],[2061604.79,672408.0],[2061603.28,672373.02],[2061601.45,672338.15],[2061599.26,672303.4],[2061596.69,672268.77]]}},
{"type":"Feature","properties":{"MAINID":"WM-1026","TYPE":"DISTRIBUTION","DIAM_IN":6,"MATERIAL":"CI","YR_INST":1956,"STREET":"Loom Ave","ZONE":"MAIN","LEN_FT":241.2},"geometry":{"type":"LineString","coordinates":[[2061596.66,672268.59],[2061593.65,672234.26],[2061590.18,672199.87],[2061586.25,672165.59],[2061581.83,672131.44],[2061576.93,672097.39],[2061571.54,672063.46],[2061565.85,672029.64]]}},

… (the rest is in the original file)
```
