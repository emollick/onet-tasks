# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DrawPoint\_dashboard\_2026-08-14.pdf

[Open the file](inputs/DrawPoint_dashboard_2026-08-14.pdf) · PDF, 4 KB

```
Random Program Dashboard
Stolley Park Testing Services  |  All pools  |  Report date 08/14/2026  |  STATUS: ON TRACK
Random drug tests - 2026
goal 50%
pace 31%
30%
Random alcohol tests - 2026
goal 10%
pace 6%
7%
Year by year
Year
Avg members
Names drawn
Closed
Drug rate
Alcohol rate
Goal
Status
2024
454.5
281
281
62%
12%
50 / 10
MET
2025
454.0
226
226
50%
10%
50 / 10
MET
2026 to 8/14
456.0
171
138
30%
7%
50 / 10
ON TRACK
Draws
Draw
Draw date
Members at draw
Names drawn
Closed
Open
2025-Q1
01/06/2025
444
55
55
0
2025-Q2
04/07/2025
454
57
57
0
2025-Q3
07/07/2025
456
57
57
0
2025-Q4
10/06/2025
462
57
57
0
2026-Q1
01/05/2026
452
56
56
0
2026-Q2
04/06/2026
454
57
57
0
2026-Q3
07/06/2026
462
58
25
33
Rate = closed draws / average active members at draw. Alcohol rate = closed draws that carried an alcohol test / average active
members. Pace = goal x calendar days elapsed / 365. Rates shown to the nearest whole percent.
DrawPoint Random Manager 7.0.3 - printed 08/14/2026 16:09 by KTHIBODEAUX - page 1 of 1
```

## DrawPoint\_settings\_export\_2026-08-14.txt

[Open the file](inputs/DrawPoint_settings_export_2026-08-14.txt) · text, 3 KB

```
[system]
product = DrawPoint Random Manager
version = 7.0.3
site = STOLLEYPARK-GI
export.run = 2026-08-14 16:12
export.user = KTHIBODEAUX
support.contact = Keith Taylor, support@drawpointsoftware.com

[pools]
01.name = Stolley Park Consortium
01.mode = DOT-FMCSA
01.active.members = 398
02.name = Prairie Loup Feeds
02.mode = DOT-FMCSA
02.active.members = 64
pools.draw.together = N

[draw]
draw.frequency = QUARTERLY
draw.day = MANUAL
draw.size.basis = MEMBERS
draw.size.pct = 12.5
draw.alcohol.share = 20
draw.alcohol.assign = FIRST_N
draw.alternates = 0
draw.method = BAL-2
draw.seed = AUTO
draw.lock.after.run = Y

[members]
member.import = MANUAL
member.id.format = EMPNO-SEQ
member.class.required = N
member.duplicate.check = DRIVER_ID
member.inactive.on.close = N

[closing]
close.codes = COMP,NLE,LOA,OTR,SEAS,NR
close.reason.text = OPTIONAL
close.comp.requires = FORM_NO
close.formno.match.member = N
close.unresolved.at.next.draw = WARN

[notices]
notify.der.on.draw = Y
notify.channel = EMAIL
notify.reminder.days = 30

[dashboard]
dash.scope = ALL_POOLS
dash.rate.numerator = CLOSED_DRAWS
dash.rate.denominator = AVG_MEMBERS
dash.goal.drug = 50
dash.goal.alcohol = 10
dash.pace = CALENDAR_DAYS
dash.rounding = 0

[audit]
# date        user          key                      old      new      note
2021-06-14    KTHIBODEAUX   pool.02                  -        created  Prairie Loup own pool
2021-06-14    KTHIBODEAUX   pools.draw.together      Y        N
2022-01-04    KTHIBODEAUX   dash.goal.drug           50       50       confirmed for new yr
2022-03-11    KTHIBODEAUX   notify.channel           FAX      EMAIL
2023-01-03    KTHIBODEAUX   draw.size.pct            15.0     15.5
2023-01-03    KTHIBODEAUX   dash.goal.drug           50       50       confirmed for new yr
2023-05-16    LKELLY        close.codes              -        SEAS     added code
2023-08-21    KTHIBODEAUX   notify.reminder.days     45       30
2024-01-03    KTHIBODEAUX   dash.goal.drug           50       50       confirmed for new yr
2025-01-03    LRICHARDSON   draw.size.pct            15.5     12.5     2024 finished at 62
2025-01-03    KTHIBODEAUX   dash.goal.drug           50       50       confirmed for new yr
2025-09-29    SYSTEM        version                  6.4.8    7.0.1    scheduled upgrade
2025-09-29    SYSTEM        draw.method              RND-1    BAL-2    7.0 default
2025-09-29    SYSTEM        draw.seed                CLOCK    AUTO     7.0 default
2025-09-29    SYSTEM        draw.lock.after.run      N        Y        7.0 default
2025-09-29    SYSTEM        close.unresolved.at.next.draw  OFF  WARN   7.0 default
2026-01-02    KTHIBODEAUX   dash.goal.drug           50       50       confirmed for new yr
2026-03-19    SYSTEM        version                  7.0.1    7.0.3    patch
```

## Prairie\_Loup\_letter\_DRAFT.docx

[Open the file](inputs/Prairie_Loup_letter_DRAFT.docx) · Word document, 36 KB

Stolley Park Testing Services  
2417 W. Stolley Park Road, Suite 4, Grand Island, NE 68801

August 28, 2026

Ebony Green  
Safety and HR Manager  
Prairie Loup Feeds  
Loup City, NE

Re: DOT random drug and alcohol testing program

Dear Ebony,

You asked for a letter your insurance carrier can keep on file for the September 1 renewal.

This letter confirms that Stolley Park Testing Services administers the DOT random testing program for Prairie Loup Feeds and that the program meets FMCSA requirements. Your drivers are selected at random from your own pool every quarter.

For 2025 the program finished at 50 percent for drugs and 10 percent for alcohol. As of August 14, 2026, it stands at 30 percent for drugs and 7 percent for alcohol and is on pace to meet the 50 and 10 percent annual minimums by December 31.

All drivers selected this year have been tested or properly excused.

Please call me if your carrier needs anything else.

Sincerely,

Latoya Richardson  
Owner

## Random\_Program\_Procedure\_rev4.docx

[Open the file](inputs/Random_Program_Procedure_rev4.docx) · Word document, 37 KB

#### Random Testing Program: Office Procedure

Stolley Park Testing Services, Grand Island, NE  
Rev. 4, March 2023 (close codes updated May 2023). Owner: K. Thibodeaux

##### 1. Pools

Pool 01 is the consortium. Every client is in it except Prairie Loup Feeds, which has been its own pool (02) since June 2021 at its request. The two pools are drawn separately on the same day.

A client adds or drops drivers by email or phone. Keoni keys them in DrawPoint. Driver IDs are the client number and a sequence number. Once a year, in July, we send each client its list and ask for it back marked up. Corrections from the July lists are keyed when the fall work slows down.

##### 2. Draws

Draws run on a Monday early in each quarter. DrawPoint sizes the draw from the number of members in the pool and the percentage in settings. The first names on the list, 20 percent of the draw, carry alcohol as well as drug.

The DER for each client gets the names by email the day of the draw or within a couple of days. For owner-operators we contact the driver ourselves.

##### 3. Collections

Van A runs Tuesday, Van B Wednesday, Van C Thursday. The office collects Tuesday through Thursday. Van days for the year are mailed to all clients in January. The DER brings the driver in on the client's van day.

Alcohol is done when a BAT is on that stop. If there is no BAT, collect the drug specimen and move on.

The collector writes the donor's ID on the log with the form number. The DER's office tells us the form number for the name being closed.

##### 4. Closing names

Every name on a draw is closed before the next draw. Codes:

| Code | Use                                                                                           |
|------|-----------------------------------------------------------------------------------------------|
| COMP | Test done. Enter the form number.                                                             |
| NLE  | No longer employed, per the DER. Closing a name NLE does not take the driver out of the pool. |
| LOA  | Leave of absence or medical.                                                                  |
| OTR  | On the road, could not be brought in.                                                         |
| SEAS | Laid off for the season.                                                                      |
| NR   | No response from the DER or, for owner-operators, from the driver.                            |

The DER's word is enough for any code. Owner-operators get two calls and a certified letter, then close NR at quarter end. Note what was done.

##### 5. Harvest hold

From mid-September to mid-November clients who ask are put on harvest hold and we do not call their drivers in. In practice the vans park the random list for those weeks and everything in the fourth-quarter draw is collected between mid-November and New Year's.

##### 6. Results

MRO results post to the test log by form number. Every collection goes in the log, whatever the reason for the test: random, pre-employment, post-accident, reasonable suspicion. Site codes: VAN-A, VAN-B, VAN-C, OFFICE, ON-CALL, CLINIC-HAS (Hastings), CLINIC-COL (Columbus). Collectors: LK Linda Kelly, KT Keoni Thibodeaux.

##### 7. Reporting to clients

The dashboard is checked at the end of each month. Year-end rates from the dashboard go into each client's January summary letter.

## client\_list.xlsx

[Open the file](inputs/client_list.xlsx) · Excel workbook, 10 KB

**Sheet: Clients**

| Employer no | Client | Town | Pool | Type | DER | DER email | Van / office day | Harvest hold (Y/N) | Extra CDL drivers for fall, per DER | Client since |
|---|---|---|---|---|---|---|---|---|---|---|
| 1004 | Alda Grain &amp; Freight | Alda | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | Y | 2 | 2019 |
| 1007 | Boelus Agronomy Supply | Boelus | 01 | Multi-driver | Ama Moreno | amoreno@boelusagronomy.com | Thu - Van C | Y |   | 2016 |
| 1009 | Buffalo Bend Ready-Mix | Kearney | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2018 |
| 1012 | Cedar Bluff Livestock Hauling | Ravenna | 01 | Multi-driver | Terrence Morgan | tmorgan@cedarblufflivestock.com | Thu - Van C | Y |   | 2015 |
| 1015 | Chapman Sand &amp; Gravel | Chapman | 01 | Multi-driver | Bradley Weber | bweber@chapmansandgravel.com | Tue - Van A | N |   | 2012 |
| 1018 | Central Platte Fuel &amp; Propane | Central City | 01 | Multi-driver | on file |   | Tue - Van A | Y | 1 | 2021 |
| 1021 | Clay County Bulk Transport | Sutton | 01 | Multi-driver | on file |   | Wed - Van B | Y | 2 | 2018 |
| 1023 | Crane Meadows Trucking | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2020 |
| 1026 | Davenport Feed &amp; Seed Haulers | Hastings | 01 | Multi-driver | on file |   | Wed - Van B | Y | 1 | 2017 |
| 1029 | Elm Creek Crossing Towing | Kearney | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2014 |
| 1031 | Fairgrounds Waste Service | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2016 |
| 1034 | Fullerton Farm Center | Fullerton | 01 | Multi-driver | on file |   | Tue - Van A | Y | 2 | 2013 |
| 1037 | Geneva Street Moving &amp; Storage | Hastings | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2022 |
| 1040 | Hall County Excavating | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2019 |
| 1043 | High Line Irrigation Pipe | Columbus | 01 | Multi-driver | on file |   | Tue - Van A | Y |   | 2016 |
| 1046 | Husker Flats Dairy Transport | Columbus | 01 | Multi-driver | on file |   | Tue - Van A | N |   | 2013 |
| 1049 | Island Roofing Supply | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2022 |
| 1052 | J Street Pallet | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2019 |
| 1055 | Lincoln Highway Freight | Wood River | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2016 |
| 1058 | Locust Street Concrete Pumping | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2013 |
| 1061 | Merrick Cattle Express | Central City | 01 | Multi-driver | on file |   | Tue - Van A | Y |   | 2022 |
| 1064 | Middle Loup Hay &amp; Grain | Loup City | 01 | Multi-driver | on file |   | Thu - Van C | Y | 2 | 2019 |
| 1067 | Mormon Island Septic | Doniphan | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2016 |
| 1070 | Nance Valley Grain | Fullerton | 01 | Multi-driver | on file |   | Tue - Van A | Y | 2 | 2013 |
| 1073 | North Channel Asphalt | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2022 |
| 1076 | Ord Valley Transport | Ord | 01 | Multi-driver | on file |   | Thu - Van C | Y | 1 | 2019 |
| 1079 | Osceola Cooperative Haulers | Osceola | 01 | Multi-driver | on file |   | Tue - Van A | Y | 2 | 2016 |
| 1082 | Pawnee Trace Drywall Supply | Hastings | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2013 |
| 1085 | Plainsman Crane &amp; Rigging | Grand Island | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | N |   | 2022 |
| 1088 | Polk Line Ag Services | Osceola | 01 | Multi-driver | on file |   | Tue - Van A | Y | 1 | 2019 |
| 1091 | Prosser Road Trailer Sales | Hastings | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2016 |
| 1094 | Sandhill Express | Ord | 01 | Multi-driver | on file |   | Thu - Van C | N |   | 2013 |
| 1097 | Seven Mile Egg Transport | Aurora | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2022 |
| 1100 | Shelton Bottoms Seed | Wood River | 01 | Multi-driver | on file |   | Tue/Wed/Thu - office | Y | 2 | 2019 |
| 1103 | Sutton Line Grain | Sutton | 01 | Multi-driver | on file |   | Wed - Van B | Y | 1 | 2016 |
| 1106 | Turkey Creek Tank Lines | Aurora | 01 | Multi-driver | on file |   | Wed - Van B | N |   | 2013 |
| 1109 | West Hamilton Fertilizer | Aurora | 01 | Multi-driver | on file |   | Wed - Van B | Y |   | 2022 |
| 1112 | Wiegers Fork Trucking | St. Paul | 01 | Multi-driver | on file |   | Thu - Van C | N |   | 2019 |
| 2001 | Bluestem Hauling | Grand Island | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | N |   | 2014 |
| 2004 | Two Forks Trucking | Cairo | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | Y |   | 2011 |
| 2007 | Dannebrog Road Transport | Hastings | 01 | Owner-operator | self |   | Wed - Van B | N |   | 2020 |
| 2010 | Yellow Banks Hauling | Aurora | 01 | Owner-operator | self |   | Wed - Van B | Y |   | 2017 |
| 2013 | Sweetwater Hopper Service | St. Paul | 01 | Owner-operator | self |   | Thu - Van C | Y |   | 2014 |
| 2016 | Rockville Flatbed | Ord | 01 | Owner-operator | self |   | Thu - Van C | Y |   | 2011 |
| 2019 | Cotesfield Cattle Hauling | Central City | 01 | Owner-operator | self |   | Tue - Van A | Y |   | 2020 |
| 2022 | Arcadia Line | Columbus | 01 | Owner-operator | self |   | Tue - Van A | Y |   | 2017 |
| 2025 | Marquette Hauling | Loup City | 01 | Owner-operator | self |   | Thu - Van C | Y |   | 2014 |
| 2028 | Phillips Crossing Trucking | Grand Island | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | Y |   | 2011 |
| 2031 | Giltner Grain Haul | Cairo | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | Y |   | 2020 |
| 2034 | Palmer Hopper | Hastings | 01 | Owner-operator | self |   | Wed - Van B | Y |   | 2017 |
| 2037 | Silver Creek Haul | Aurora | 01 | Owner-operator | self |   | Wed - Van B | Y |   | 2014 |
| 2040 | Archer Transport | St. Paul | 01 | Owner-operator | self |   | Thu - Van C | N |   | 2011 |
| 2043 | Clarks Siding Trucking | Ord | 01 | Owner-operator | self |   | Thu - Van C | N |   | 2020 |
| 2046 | Elba Freight | Central City | 01 | Owner-operator | self |   | Tue - Van A | Y |   | 2017 |
| 2049 | North Loup Hauling | Columbus | 01 | Owner-operator | self |   | Tue - Van A | Y |   | 2014 |
| 2052 | Scotia Transport | Loup City | 01 | Owner-operator | self |   | Thu - Van C | Y |   | 2011 |
| 2055 | Ashton Bull Haulers | Grand Island | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | Y |   | 2020 |
| 2058 | Farwell Trucking | Cairo | 01 | Owner-operator | self |   | Tue/Wed/Thu - office | N |   | 2017 |
| 2061 | Juniata Express | Hastings | 01 | Owner-operator | self |   | Wed - Van B | Y |   | 2014 |

… (16 more rows in the original file)

**Sheet: Pools**

| Pool | Name | Who is in it | Note |
|---|---|---|---|
| 01 | Stolley Park Consortium | All clients except 3001 | One combined draw |
| 02 | Prairie Loup Feeds | 3001 only | Own pool at client request, since 2021. Separate draw |

## draw\_selections\_2024Q1-2026Q3.csv

[Open the file](inputs/draw_selections_2024Q1-2026Q3.csv) · CSV table, 58 KB

| draw | draw\_date | pool | seq | driver\_id | employer\_no | tests\_drawn | der\_notified | status | close\_code | close\_date | ccf\_no | close\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2024-Q1 | 01/08/2024 | 01 | 1 | 1073-23 | 1073 | D+A | 01/08/2024 | CLOSED | LOA | 04/05/2024 |   | FMLA, form rec'd |
| 2024-Q1 | 01/08/2024 | 01 | 2 | 1015-01 | 1015 | D+A | 01/09/2024 | CLOSED | COMP | 03/19/2024 | DX70418549 |   |
| 2024-Q1 | 01/08/2024 | 01 | 3 | 1009-06 | 1009 | D+A | 01/10/2024 | CLOSED | COMP | 02/12/2024 | DX70418317 |   |
| 2024-Q1 | 01/08/2024 | 01 | 4 | 1088-07 | 1088 | D+A | 01/08/2024 | CLOSED | COMP | 04/02/2024 | DX70418683 |   |
| 2024-Q1 | 01/08/2024 | 01 | 5 | 1012-28 | 1012 | D+A | 01/09/2024 | CLOSED | SEAS | 01/29/2024 |   | laid off for season |
| 2024-Q1 | 01/08/2024 | 01 | 6 | 1040-10 | 1040 | D+A | 01/10/2024 | CLOSED | COMP | 02/14/2024 | DX70418329 |   |
| 2024-Q1 | 01/08/2024 | 01 | 7 | 1106-13 | 1106 | D+A | 01/08/2024 | CLOSED | NLE | 02/23/2024 |   | quit |
| 2024-Q1 | 01/08/2024 | 01 | 8 | 1023-18 | 1023 | D+A | 01/09/2024 | CLOSED | OTR | 04/05/2024 |   | on road til Fri per DER |
| 2024-Q1 | 01/08/2024 | 01 | 9 | 1007-30 | 1007 | D+A | 01/09/2024 | CLOSED | NLE | 02/15/2024 |   | terminated per DER |
| 2024-Q1 | 01/08/2024 | 01 | 10 | 1021-16 | 1021 | D+A | 01/08/2024 | CLOSED | COMP | 02/20/2024 | DX70418331 |   |
| 2024-Q1 | 01/08/2024 | 01 | 11 | 1009-05 | 1009 | D+A | 01/08/2024 | CLOSED | COMP | 03/25/2024 | DX70418581 |   |
| 2024-Q1 | 01/08/2024 | 01 | 12 | 1109-06 | 1109 | D+A | 01/10/2024 | CLOSED | COMP | 03/22/2024 | DX70418578 |   |
| 2024-Q1 | 01/08/2024 | 01 | 13 | 2088-01 | 2088 | D | 01/08/2024 | CLOSED | LOA | 04/05/2024 |   | med leave - dr note on file |
| 2024-Q1 | 01/08/2024 | 01 | 14 | 1012-01 | 1012 | D | 01/09/2024 | CLOSED | COMP | 04/01/2024 | DX70418652 |   |
| 2024-Q1 | 01/08/2024 | 01 | 15 | 1012-16 | 1012 | D | 01/08/2024 | CLOSED | COMP | 03/25/2024 | DX70418609 |   |
| 2024-Q1 | 01/08/2024 | 01 | 16 | 1004-14 | 1004 | D | 01/09/2024 | CLOSED | COMP | 03/18/2024 | DX70418506 |   |
| 2024-Q1 | 01/08/2024 | 01 | 17 | 2106-01 | 2106 | D | 01/10/2024 | CLOSED | LOA | 04/05/2024 |   | med leave - dr note on file |
| 2024-Q1 | 01/08/2024 | 01 | 18 | 1076-07 | 1076 | D | 01/09/2024 | CLOSED | COMP | 02/26/2024 | DX70418364 |   |
| 2024-Q1 | 01/08/2024 | 01 | 19 | 1082-01 | 1082 | D | 01/10/2024 | CLOSED | COMP | 03/25/2024 | DX70418571 |   |
| 2024-Q1 | 01/08/2024 | 01 | 20 | 1023-16 | 1023 | D | 01/09/2024 | CLOSED | COMP | 04/05/2024 | DX70418696 |   |
| 2024-Q1 | 01/08/2024 | 01 | 21 | 1018-11 | 1018 | D | 01/08/2024 | CLOSED | COMP | 03/25/2024 | DX70418558 |   |
| 2024-Q1 | 01/08/2024 | 01 | 22 | 1043-04 | 1043 | D | 01/09/2024 | CLOSED | SEAS | 04/05/2024 |   | laid off for season |
| 2024-Q1 | 01/08/2024 | 01 | 23 | 1055-11 | 1055 | D | 01/10/2024 | CLOSED | COMP | 03/22/2024 | DX70418576 |   |
| 2024-Q1 | 01/08/2024 | 01 | 24 | 1037-03 | 1037 | D | 01/10/2024 | CLOSED | COMP | 03/29/2024 | DX70418627 |   |
| 2024-Q1 | 01/08/2024 | 01 | 25 | 2040-01 | 2040 | D | 01/08/2024 | CLOSED | COMP | 03/18/2024 | DX70418498 |   |
| 2024-Q1 | 01/08/2024 | 01 | 26 | 1070-01 | 1070 | D | 01/08/2024 | CLOSED | COMP | 03/22/2024 | DX70418555 |   |
| 2024-Q1 | 01/08/2024 | 01 | 27 | 1103-05 | 1103 | D | 01/10/2024 | CLOSED | COMP | 04/01/2024 | DX70418623 |   |
| 2024-Q1 | 01/08/2024 | 01 | 28 | 2019-01 | 2019 | D | 01/08/2024 | CLOSED | COMP | 04/04/2024 | DX70418670 |   |
| 2024-Q1 | 01/08/2024 | 01 | 29 | 1040-09 | 1040 | D | 01/10/2024 | CLOSED | COMP | 01/18/2024 | DX70418225 |   |
| 2024-Q1 | 01/08/2024 | 01 | 30 | 1009-15 | 1009 | D | 01/08/2024 | CLOSED | COMP | 03/22/2024 | DX70418582 |   |
| 2024-Q1 | 01/08/2024 | 01 | 31 | 1055-18 | 1055 | D | 01/09/2024 | CLOSED | COMP | 02/26/2024 | DX70418353 |   |
| 2024-Q1 | 01/08/2024 | 01 | 32 | 1091-01 | 1091 | D | 01/09/2024 | CLOSED | COMP | 03/11/2024 | DX70418444 |   |
| 2024-Q1 | 01/08/2024 | 01 | 33 | 1023-28 | 1023 | D | 01/10/2024 | CLOSED | COMP | 03/22/2024 | DX70418565 |   |
| 2024-Q1 | 01/08/2024 | 01 | 34 | 1021-22 | 1021 | D | 01/09/2024 | CLOSED | OTR | 04/05/2024 |   | DER: out of state |
| 2024-Q1 | 01/08/2024 | 01 | 35 | 1012-22 | 1012 | D | 01/09/2024 | CLOSED | COMP | 03/20/2024 | DX70418518 |   |
| 2024-Q1 | 01/08/2024 | 01 | 36 | 1061-04 | 1061 | D | 01/10/2024 | CLOSED | COMP | 03/07/2024 | DX70418438 |   |
| 2024-Q1 | 01/08/2024 | 01 | 37 | 1031-05 | 1031 | D | 01/10/2024 | CLOSED | COMP | 03/18/2024 | DX70418520 |   |
| 2024-Q1 | 01/08/2024 | 01 | 38 | 1070-08 | 1070 | D | 01/09/2024 | CLOSED | NLE | 03/08/2024 |   | quit |
| 2024-Q1 | 01/08/2024 | 01 | 39 | 1082-03 | 1082 | D | 01/08/2024 | CLOSED | COMP | 02/26/2024 | DX70418356 |   |
| 2024-Q1 | 01/08/2024 | 01 | 40 | 1046-21 | 1046 | D | 01/08/2024 | CLOSED | COMP | 04/04/2024 | DX70418667 |   |
| 2024-Q1 | 01/08/2024 | 01 | 41 | 1018-16 | 1018 | D | 01/08/2024 | CLOSED | COMP | 04/08/2024 | DX70418672 |   |
| 2024-Q1 | 01/08/2024 | 01 | 42 | 1043-01 | 1043 | D | 01/08/2024 | CLOSED | COMP | 03/22/2024 | DX70418540 |   |
| 2024-Q1 | 01/08/2024 | 01 | 43 | 1100-04 | 1100 | D | 01/09/2024 | CLOSED | COMP | 02/08/2024 | DX70418304 |   |
| 2024-Q1 | 01/08/2024 | 01 | 44 | 1007-24 | 1007 | D | 01/08/2024 | CLOSED | COMP | 03/18/2024 | DX70418517 |   |
| 2024-Q1 | 01/08/2024 | 01 | 45 | 1094-08 | 1094 | D | 01/08/2024 | CLOSED | COMP | 03/20/2024 | DX70418522 |   |
| 2024-Q1 | 01/08/2024 | 01 | 46 | 2085-01 | 2085 | D | 01/08/2024 | CLOSED | COMP | 03/18/2024 | DX70418485 |   |
| 2024-Q1 | 01/08/2024 | 01 | 47 | 1023-13 | 1023 | D | 01/10/2024 | CLOSED | COMP | 01/26/2024 | DX70418273 |   |
| 2024-Q1 | 01/08/2024 | 01 | 48 | 1103-10 | 1103 | D | 01/09/2024 | CLOSED | NR | 04/05/2024 |   | no reply from DER |
| 2024-Q1 | 01/08/2024 | 01 | 49 | 1055-27 | 1055 | D | 01/09/2024 | CLOSED | NLE | 02/29/2024 |   | quit |
| 2024-Q1 | 01/08/2024 | 01 | 50 | 1067-07 | 1067 | D | 01/09/2024 | CLOSED | NLE | 03/22/2024 |   |   |
| 2024-Q1 | 01/08/2024 | 01 | 51 | 1021-07 | 1021 | D | 01/09/2024 | CLOSED | COMP | 02/19/2024 | DX70418332 |   |
| 2024-Q1 | 01/08/2024 | 01 | 52 | 2031-01 | 2031 | D | 01/10/2024 | CLOSED | COMP | 03/27/2024 | DX70418594 |   |
| 2024-Q1 | 01/08/2024 | 01 | 53 | 1085-01 | 1085 | D | 01/08/2024 | CLOSED | COMP | 01/29/2024 | DX70418276 |   |
| 2024-Q1 | 01/08/2024 | 01 | 54 | 1055-07 | 1055 | D | 01/09/2024 | CLOSED | COMP | 03/18/2024 | DX70418508 |   |
| 2024-Q1 | 01/08/2024 | 01 | 55 | 1094-05 | 1094 | D | 01/09/2024 | CLOSED | COMP | 03/04/2024 | DX70418422 |   |
| 2024-Q1 | 01/08/2024 | 01 | 56 | 1031-15 | 1031 | D | 01/08/2024 | CLOSED | COMP | 04/03/2024 | DX70418632 |   |
| 2024-Q1 | 01/08/2024 | 01 | 57 | 1004-19 | 1004 | D | 01/10/2024 | CLOSED | NLE | 04/05/2024 |   | terminated per DER |
| 2024-Q1 | 01/08/2024 | 01 | 58 | 1064-07 | 1064 | D | 01/08/2024 | CLOSED | COMP | 03/25/2024 | DX70418585 |   |
| 2024-Q1 | 01/08/2024 | 01 | 59 | 1021-24 | 1021 | D | 01/09/2024 | CLOSED | COMP | 02/05/2024 | DX70418291 |   |

… (619 more rows in the original file)

## keoni\_fall\_schedule\_2026-08-13.eml

[Open the file](inputs/keoni_fall_schedule_2026-08-13.eml) · email, 2 KB

```
From: Keoni Thibodeaux <kthibodeaux@stolleyparktesting.com>
To: Samir Burns <sburns@stolleyparktesting.com>
Cc: Latoya Richardson <lrichardson@stolleyparktesting.com>
Date: Thu, 13 Aug 2026 15:27:40 -0500
Subject: fall schedule / Q4 draw

Samir,

Latoya said you'd want this.

- Q4 draw is set for Monday Oct 5, 12.5 percent each pool same as the others, unless you tell me different. Anything you want changed in DrawPoint I can key the same day, or I call Keith Taylor if it's something I can't get to.
- Harvest hold is Monday Sept 14 through Friday Nov 13. Same as always, random list is parked, vans only do pre-employments and whatever else comes up.
- What we can do: about 9 randoms a week, vans and office put together, on top of the other work. I would not count on more. Less the week of Thanksgiving and the week of Christmas.
- Linda is still our only BAT. She rides A and C and is in the office Wednesdays. I do Van B and the office the other two days. She's off Oct 5 through Oct 16 for her knee, so no alcohol from us those two weeks and I'm by myself.
- The Hastings and Columbus clinics will take overflow, drug only. Four a week between them is what they told me. They bill us 62 a test, our own cost is about 41.
- July lists: 16 clients never sent theirs back, mostly one-truck guys. I have compiled what came in but nothing from it is keyed yet. The fall driver numbers in the client list are what the DERs told me on the phone, and those are people who are not in the pool today. Boelus's seasonal crew isn't in that number.

Keoni
```

## moreno\_seasonal\_crew\_2026-07-22.eml

[Open the file](inputs/moreno_seasonal_crew_2026-07-22.eml) · email, 1 KB

```
From: Ama Moreno <amoreno@boelusagronomy.com>
To: Keoni Thibodeaux <kthibodeaux@stolleyparktesting.com>
Date: Wed, 22 Jul 2026 10:03:05 -0500
Subject: RE: your driver list - please mark up and return

Hi Keoni,

List is attached, marked up. I wrote our 14 seasonal tender truck drivers at the bottom so you have them, but please don't add them. They only run spring and fall and they're on the seasonal restricted CDL, the farm service one, not a regular CDL, so they never took the test or the road exam. My understanding is the drug and alcohol program is for regular CDL holders. We have always done it that way and it saves us 14 fees.

The same 14 are coming back September 8 for fall fertilizer and will be done by Thanksgiving.

Thanks!
Ama Moreno
Boelus Agronomy Supply

> On Jul 13, 2026, Keoni Thibodeaux wrote:
> Attached is your list as of the 7/6 draw. Please mark who is still there,
> who left and when, and anyone we are missing, and send it back by 7/31.
```

## pool\_snapshots\_2024Q1-2026Q3.csv

[Open the file](inputs/pool_snapshots_2024Q1-2026Q3.csv) · CSV table, 482 KB

| draw | draw\_date | pool | employer\_no | employer | driver\_id | cdl\_no\_masked | license\_class | position | date\_added |
|---|---|---|---|---|---|---|---|---|---|
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-01 | H\*\*\*37001 | CDL-A | Driver | 06/27/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-02 | H\*\*\*81233 | CDL-A | Driver/operator | 12/13/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-04 | H\*\*\*32901 | CDL-A | Driver | 03/30/2017 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-05 | H\*\*\*78203 | CDL-A | Driver | 12/07/2019 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-06 | H\*\*\*57533 | CDL-A | Driver/operator | 06/08/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-08 | H\*\*\*63268 | CDL-A | Driver | 12/16/2017 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-10 | H\*\*\*54053 | CDL-A | Driver | 01/12/2023 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-12 | H\*\*\*77132 | CDL-A | Driver | 08/21/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-13 | H\*\*\*21134 | CDL-A | Driver | 12/18/2021 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-14 | H\*\*\*94556 | CDL-A | Driver | 08/15/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-15 | H\*\*\*95198 | CDL-A | Driver | 01/22/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-16 | H\*\*\*24537 | CDL-B | Driver | 07/15/2019 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-18 | H\*\*\*13046 | CDL-A | Driver/operator | 07/23/2017 |
| 2024-Q1 | 01/08/2024 | 01 | 1004 | Alda Grain &amp; Freight | 1004-19 | H\*\*\*32161 | CDL-A | Driver/operator | 10/07/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-01 | H\*\*\*68187 | CDL-A | Spreader operator | 07/29/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-04 | H\*\*\*80624 | CDL-A | Spreader operator | 01/19/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-06 | H\*\*\*99349 | CDL-A | Spreader operator | 06/06/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-10 | H\*\*\*34351 | CDL-A | Spreader operator | 09/03/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-13 | H\*\*\*16873 | CDL-A | Tender driver | 10/21/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-14 | H\*\*\*51890 | CDL-B | Tender driver | 10/26/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-16 | H\*\*\*56268 | CDL-A | Spreader operator | 08/29/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-18 | H\*\*\*83570 | CDL-A | Tender driver | 01/17/2019 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-20 | H\*\*\*83147 | CDL-B | Spreader operator | 10/22/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-21 | H\*\*\*73951 | CDL-A | Spreader operator | 12/11/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-23 | H\*\*\*33110 | CDL-B | Tender driver | 09/06/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-24 | H\*\*\*10645 | CDL-A | Spreader operator | 05/29/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-25 | H\*\*\*46173 | CDL-A | Spreader operator | 09/03/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-26 | H\*\*\*29830 | CDL-A | Tender driver | 02/06/2023 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-29 | H\*\*\*25314 | CDL-B | Tender driver | 05/29/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-30 | H\*\*\*11793 | CDL-A | Spreader operator | 02/05/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1007 | Boelus Agronomy Supply | 1007-33 | H\*\*\*25111 | CDL-A | Tender driver | 03/06/2019 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-01 | H\*\*\*10582 | CDL-B | Mixer driver | 03/14/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-03 | H\*\*\*82013 | CDL-B | Mixer driver | 01/05/2019 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-05 | H\*\*\*57883 | CDL-B | Mixer driver | 12/23/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-06 | H\*\*\*17103 | CDL-B | Mixer driver | 01/18/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-08 | H\*\*\*16205 | CDL-B | Mixer driver | 06/04/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-09 | H\*\*\*78056 | CDL-A | Mixer driver | 09/29/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-10 | H\*\*\*43214 | CDL-A | Mixer driver | 02/08/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-11 | H\*\*\*39183 | CDL-B | Mixer driver | 08/02/2015 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-13 | H\*\*\*57938 | CDL-B | Mixer driver | 04/06/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-14 | H\*\*\*23331 | CDL-B | Mixer driver | 07/09/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-15 | H\*\*\*60967 | CDL-B | Mixer driver | 06/19/2018 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-16 | H\*\*\*13936 | CDL-A | Mixer driver | 06/17/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-18 | H\*\*\*94582 | CDL-B | Mixer driver | 02/16/2023 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-19 | H\*\*\*56905 | CDL-B | Mixer driver | 12/07/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-21 | H\*\*\*16741 | CDL-B | Mixer driver | 10/04/2021 |
| 2024-Q1 | 01/08/2024 | 01 | 1009 | Buffalo Bend Ready-Mix | 1009-23 | H\*\*\*75793 | Class O | Batch plant operator | 11/28/2023 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-01 | H\*\*\*86019 | CDL-A | Cattle pot driver | 09/16/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-04 | H\*\*\*74956 | CDL-A | Cattle pot driver | 04/24/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-08 | H\*\*\*86274 | CDL-A | Cattle pot driver | 08/23/2021 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-09 | H\*\*\*18240 | CDL-A | Cattle pot driver | 07/14/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-10 | H\*\*\*95681 | CDL-A | Cattle pot driver | 03/21/2017 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-11 | H\*\*\*97029 | CDL-A | Cattle pot driver | 02/18/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-12 | H\*\*\*13354 | CDL-A | Cattle pot driver | 03/25/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-14 | H\*\*\*77746 | CDL-A | Cattle pot driver | 02/26/2020 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-16 | H\*\*\*61951 | CDL-A | Cattle pot driver | 01/23/2022 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-18 | H\*\*\*23458 | CDL-A | Cattle pot driver | 06/30/2016 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-19 | H\*\*\*57291 | CDL-A | Cattle pot driver | 02/05/2017 |
| 2024-Q1 | 01/08/2024 | 01 | 1012 | Cedar Bluff Livestock Hauling | 1012-21 | H\*\*\*14423 | CDL-A | Cattle pot driver | 10/12/2020 |

… (4,943 more rows in the original file)

## roster\_confirmations\_July2026.xlsx

[Open the file](inputs/roster_confirmations_July2026.xlsx) · Excel workbook, 23 KB

**Sheet: Returned lists**

| Employer no | Driver ID | CDL (masked) | Class | DER mark | Date | DER comment |
|---|---|---|---|---|---|---|
| 1004 | 1004-01 | H\*\*\*37001 | CDL-A | Active |   |   |
| 1004 | 1004-03 | H\*\*\*68260 | CDL-B | Active |   |   |
| 1004 | 1004-04 | H\*\*\*32901 | CDL-A | Active |   |   |
| 1004 | 1004-05 | H\*\*\*78203 | CDL-A | Active |   |   |
| 1004 | 1004-07 | H\*\*\*50774 | CDL-A | Active |   |   |
| 1004 | 1004-09 | H\*\*\*89876 | CDL-A | Active |   |   |
| 1004 | 1004-11 | H\*\*\*54813 | CDL-A | Active |   |   |
| 1004 | 1004-12 | H\*\*\*77132 | CDL-A | Active |   |   |
| 1004 | 1004-13 | H\*\*\*21134 | CDL-A | Active |   |   |
| 1004 | 1004-14 | H\*\*\*94556 | CDL-A | Active |   |   |
| 1004 | 1004-15 | H\*\*\*95198 | CDL-A | Active |   |   |
| 1004 | 1004-17 | H\*\*\*69166 | CDL-A | Active |   |   |
| 1004 | 1004-18 | H\*\*\*13046 | CDL-A | Active |   |   |
| 1004 | 1004-20 | H\*\*\*31662 | CDL-B | Active |   |   |
| 1004 | 1004-21 | H\*\*\*90234 | Class O | Active |   |   |
| 1007 | 1007-03 | H\*\*\*46799 | CDL-A | Active |   |   |
| 1007 | 1007-05 | H\*\*\*54696 | CDL-A | Active |   |   |
| 1007 | 1007-09 | H\*\*\*31907 | CDL-B | Active |   |   |
| 1007 | 1007-12 | H\*\*\*59255 | CDL-A | Active |   |   |
| 1007 | 1007-13 | H\*\*\*16873 | CDL-A | Active |   |   |
| 1007 | 1007-15 | H\*\*\*83689 | CDL-B | Active |   |   |
| 1007 | 1007-17 | H\*\*\*40499 | CDL-A | Active |   |   |
| 1007 | 1007-19 | H\*\*\*18322 | CDL-A | Active |   |   |
| 1007 | 1007-20 | H\*\*\*83147 | CDL-B | Active |   |   |
| 1007 | 1007-22 | H\*\*\*62419 | CDL-A | Active |   |   |
| 1007 | 1007-23 | H\*\*\*33110 | CDL-B | Active |   |   |
| 1007 | 1007-24 | H\*\*\*10645 | CDL-A | Active |   |   |
| 1007 | 1007-25 | H\*\*\*46173 | CDL-A | Active |   |   |
| 1007 | 1007-27 | H\*\*\*62247 | CDL-A | Left | 2025-12-14 |   |
| 1007 | 1007-28 | H\*\*\*20034 | CDL-A | Active |   |   |
| 1007 | 1007-29 | H\*\*\*25314 | CDL-B | Active |   |   |
| 1007 | 1007-32 | H\*\*\*65384 | CDL-A | Active |   |   |
| 1007 | 1007-33 | H\*\*\*25111 | CDL-A | Active |   |   |
| 1007 | (not on list) | H\*\*\*61131 | Restr. CDL-B | Do not add | 2026-03-31 | seasonal, 3/31 - 6/12, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*18643 | Restr. CDL-B | Do not add | 2026-03-31 | seasonal, 3/31 - 6/16, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*89571 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/16, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*98758 | Restr. CDL-B | Do not add | 2026-04-01 | seasonal, 4/1 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*63413 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*73650 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*26912 | Restr. CDL-B | Do not add | 2026-03-31 | seasonal, 3/31 - 6/12, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*25603 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*91912 | Restr. CDL-B | Do not add | 2026-03-31 | seasonal, 3/31 - 6/12, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*11287 | Restr. CDL-B | Do not add | 2026-04-01 | seasonal, 4/1 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*92087 | Restr. CDL-B | Do not add | 2026-04-01 | seasonal, 4/1 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*18642 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/19, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*56917 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/12, back 9/8 to 11/25 |
| 1007 | (not on list) | H\*\*\*24091 | Restr. CDL-B | Do not add | 2026-03-30 | seasonal, 3/30 - 6/19, back 9/8 to 11/25 |
| 1009 | 1009-02 | H\*\*\*79505 | CDL-B | Active |   |   |
| 1009 | 1009-04 | H\*\*\*42543 | CDL-B | Active |   |   |
| 1009 | 1009-05 | H\*\*\*57883 | CDL-B | Active |   |   |
| 1009 | 1009-07 | H\*\*\*61739 | CDL-B | Active |   |   |
| 1009 | 1009-08 | H\*\*\*16205 | CDL-B | Active |   |   |
| 1009 | 1009-09 | H\*\*\*78056 | CDL-A | Active |   |   |
| 1009 | 1009-10 | H\*\*\*43214 | CDL-A | Active |   |   |
| 1009 | 1009-12 | H\*\*\*12927 | CDL-B | Active |   |   |
| 1009 | 1009-13 | H\*\*\*57938 | CDL-B | Active |   |   |
| 1009 | 1009-14 | H\*\*\*23331 | CDL-B | Active |   |   |
| 1009 | 1009-15 | H\*\*\*60967 | CDL-B | Active |   |   |
| 1009 | 1009-17 | H\*\*\*90329 | CDL-B | Active |   |   |

… (399 more rows in the original file)

**Sheet: Who answered**

| Employer no | Client | Sent | Came back | How | KT compiled 8/3. Lists sent = the 7/6 pool. |
|---|---|---|---|---|---|
| 1004 | Alda Grain &amp; Freight | 2026-07-13 | 2026-07-25 | text photo |   |
| 1007 | Boelus Agronomy Supply | 2026-07-13 | 2026-07-14 | text photo |   |
| 1009 | Buffalo Bend Ready-Mix | 2026-07-13 | 2026-07-25 | text photo |   |
| 1012 | Cedar Bluff Livestock Hauling | 2026-07-13 | 2026-07-14 | text photo |   |
| 1015 | Chapman Sand &amp; Gravel | 2026-07-13 | 2026-07-15 | email |   |
| 1018 | Central Platte Fuel &amp; Propane | 2026-07-13 | 2026-07-20 | email |   |
| 1021 | Clay County Bulk Transport | 2026-07-13 | 2026-07-21 | text photo |   |
| 1023 | Crane Meadows Trucking | 2026-07-13 | 2026-07-25 | fax |   |
| 1026 | Davenport Feed &amp; Seed Haulers | 2026-07-13 | 2026-07-30 | fax |   |
| 1029 | Elm Creek Crossing Towing | 2026-07-13 | 2026-07-28 | email |   |
| 1031 | Fairgrounds Waste Service | 2026-07-13 | 2026-07-25 | fax |   |
| 1034 | Fullerton Farm Center | 2026-07-13 | 2026-07-15 | text photo |   |
| 1037 | Geneva Street Moving &amp; Storage | 2026-07-13 |   |   |   |
| 1040 | Hall County Excavating | 2026-07-13 | 2026-07-16 | email |   |
| 1043 | High Line Irrigation Pipe | 2026-07-13 | 2026-07-24 | fax |   |
| 1046 | Husker Flats Dairy Transport | 2026-07-13 | 2026-07-18 | fax |   |
| 1049 | Island Roofing Supply | 2026-07-13 | 2026-07-22 | email |   |
| 1052 | J Street Pallet | 2026-07-13 |   |   |   |
| 1055 | Lincoln Highway Freight | 2026-07-13 | 2026-07-23 | fax |   |
| 1058 | Locust Street Concrete Pumping | 2026-07-13 | 2026-07-23 | email |   |
| 1061 | Merrick Cattle Express | 2026-07-13 | 2026-07-16 | email |   |
| 1064 | Middle Loup Hay &amp; Grain | 2026-07-13 | 2026-07-23 | text photo |   |
| 1067 | Mormon Island Septic | 2026-07-13 |   |   |   |
| 1070 | Nance Valley Grain | 2026-07-13 | 2026-07-19 | email |   |
| 1073 | North Channel Asphalt | 2026-07-13 | 2026-07-16 | text photo |   |
| 1076 | Ord Valley Transport | 2026-07-13 | 2026-07-15 | email |   |
| 1079 | Osceola Cooperative Haulers | 2026-07-13 | 2026-07-25 | fax |   |
| 1082 | Pawnee Trace Drywall Supply | 2026-07-13 | 2026-07-28 | text photo |   |
| 1085 | Plainsman Crane &amp; Rigging | 2026-07-13 | 2026-07-18 | email |   |
| 1088 | Polk Line Ag Services | 2026-07-13 | 2026-07-15 | text photo |   |
| 1091 | Prosser Road Trailer Sales | 2026-07-13 |   |   |   |
| 1094 | Sandhill Express | 2026-07-13 | 2026-07-24 | email |   |
| 1097 | Seven Mile Egg Transport | 2026-07-13 | 2026-07-18 | email |   |
| 1100 | Shelton Bottoms Seed | 2026-07-13 | 2026-07-27 | email |   |
| 1103 | Sutton Line Grain | 2026-07-13 | 2026-07-19 | text photo |   |
| 1106 | Turkey Creek Tank Lines | 2026-07-13 | 2026-07-25 | email |   |
| 1109 | West Hamilton Fertilizer | 2026-07-13 | 2026-07-15 | text photo |   |
| 1112 | Wiegers Fork Trucking | 2026-07-13 | 2026-07-23 | email |   |
| 2001 | Bluestem Hauling | 2026-07-13 | 2026-07-28 | email |   |
| 2004 | Two Forks Trucking | 2026-07-13 | 2026-07-30 | text photo |   |
| 2007 | Dannebrog Road Transport | 2026-07-13 | 2026-07-29 | fax |   |
| 2010 | Yellow Banks Hauling | 2026-07-13 | 2026-07-29 | fax |   |
| 2013 | Sweetwater Hopper Service | 2026-07-13 | 2026-07-23 | text photo |   |
| 2016 | Rockville Flatbed | 2026-07-13 | 2026-07-26 | email |   |
| 2019 | Cotesfield Cattle Hauling | 2026-07-13 |   |   |   |
| 2022 | Arcadia Line | 2026-07-13 | 2026-07-17 | text photo |   |
| 2025 | Marquette Hauling | 2026-07-13 | 2026-07-19 | text photo |   |
| 2028 | Phillips Crossing Trucking | 2026-07-13 | 2026-07-24 | email |   |
| 2031 | Giltner Grain Haul | 2026-07-13 | 2026-07-16 | text photo |   |
| 2034 | Palmer Hopper | 2026-07-13 |   |   |   |
| 2037 | Silver Creek Haul | 2026-07-13 | 2026-07-22 | fax |   |
| 2040 | Archer Transport | 2026-07-13 |   |   |   |
| 2043 | Clarks Siding Trucking | 2026-07-13 | 2026-07-16 | fax |   |
| 2046 | Elba Freight | 2026-07-13 | 2026-07-15 | fax |   |
| 2049 | North Loup Hauling | 2026-07-13 |   |   |   |
| 2052 | Scotia Transport | 2026-07-13 | 2026-07-25 | fax |   |
| 2055 | Ashton Bull Haulers | 2026-07-13 |   |   |   |
| 2058 | Farwell Trucking | 2026-07-13 | 2026-07-29 | fax |   |
| 2061 | Juniata Express | 2026-07-13 | 2026-07-23 | fax |   |

… (16 more rows in the original file)

## test\_log\_2024-01-01\_to\_2026-08-14.csv

[Open the file](inputs/test_log_2024-01-01_to_2026-08-14.csv) · CSV table, 112 KB

| form\_no | collected | time | site | collector | employer\_no | donor\_id | donor\_cdl\_masked | program | reason | test | result | result\_date | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DX70418217 | 01/08/2024 | 15:23 | OFFICE | LK | 1082 | 1082-NEW | H\*\*\*85242 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/11/2024 |   |
| DX70418221 | 01/11/2024 | 11:51 | OFFICE | KT | 1034 | 1034-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 01/15/2024 |   |
| DX70418225 | 01/16/2024 | 07:24 | OFFICE | KT | 1040 | 1040-09 | H\*\*\*71563 | DOT-FMCSA | Random | DRUG | Negative | 01/18/2024 |   |
| DX70418232 | 01/17/2024 | 08:17 | OFFICE | LK | 1012 | 1012-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 01/22/2024 |   |
| DX70418240 | 01/17/2024 | 09:07 | OFFICE | KT | 1055 | 1055-20 | H\*\*\*42643 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/23/2024 |   |
| DX70418245 | 01/18/2024 | 13:34 | VAN-C | LK | 3001 | 3001-33 | H\*\*\*27938 | DOT-FMCSA | Random | DRUG | Negative | 01/24/2024 |   |
| DX70418252 | 01/19/2024 | 08:46 | OFFICE | LK | 1058 | 1058-12 | H\*\*\*92286 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/22/2024 |   |
| DX70418260 | 01/19/2024 | 10:24 | CLINIC-COL | clinic | 1023 | 1023-08 | H\*\*\*43746 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/22/2024 |   |
| DX70418265 | 01/19/2024 | 15:35 | OFFICE | LK | 1037 | 1037-NEW | H\*\*\*12341 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/22/2024 |   |
| DX70418267 | 01/23/2024 | 13:01 | OFFICE | LK | 1043 | 1043-NEW | H\*\*\*63260 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/25/2024 |   |
| DX70418273 | 01/24/2024 | 10:24 | OFFICE | LK | 1023 | 1023-13 | H\*\*\*41430 | DOT-FMCSA | Random | DRUG | Negative | 01/26/2024 |   |
| DX70418276 | 01/25/2024 | 12:34 | OFFICE | KT | 1085 | 1085-01 | H\*\*\*50937 | DOT-FMCSA | Random | DRUG | Negative | 01/29/2024 |   |
| DX70418283 | 01/26/2024 | 08:44 | OFFICE | KT | 1012 | 1012-05 | H\*\*\*83112 | DOT-FMCSA | Pre-employment | DRUG | Negative | 01/29/2024 |   |
| DX70418291 | 01/31/2024 | 10:15 | VAN-B | KT | 1021 | 1021-24 | H\*\*\*65267 | DOT-FMCSA | Random | DRUG | Negative | 02/05/2024 |   |
| DX70418292 | 02/01/2024 | 08:55 | VAN-C | LK | 3001 | 3001-43 | H\*\*\*12623 | DOT-FMCSA | Random | DRUG | Negative | 02/07/2024 |   |
| DX70418299 | 02/01/2024 | 10:56 | OFFICE | LK | 1043 | 1043-09 | H\*\*\*55926 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/05/2024 |   |
| DX70418302 | 02/01/2024 | 12:02 | OFFICE | KT | 1058 | 1058-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 02/05/2024 |   |
| DX70418304 | 02/06/2024 | 10:19 | OFFICE | KT | 1100 | 1100-04 | H\*\*\*42321 | DOT-FMCSA | Random | DRUG | Negative | 02/08/2024 |   |
| A331044 | 02/06/2024 | 12:00 | ON-CALL | LK | 1058 | 1058-05 | H\*\*\*23894 | DOT-FMCSA | Post-accident | ALCOHOL | 0.000 | 02/06/2024 |   |
| DX70418313 | 02/06/2024 | 13:15 | ON-CALL | KT | 1058 | 1058-05 | H\*\*\*23894 | DOT-FMCSA | Post-accident | DRUG | Negative | 02/12/2024 |   |
| DX70418317 | 02/07/2024 | 10:32 | VAN-B | KT | 1009 | 1009-06 | H\*\*\*17103 | DOT-FMCSA | Random | DRUG | Negative | 02/12/2024 |   |
| DX70418324 | 02/09/2024 | 07:33 | OFFICE | LK | 1037 | 1037-09 | H\*\*\*17180 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/13/2024 |   |
| DX70418329 | 02/14/2024 | 10:29 | OFFICE | LK | 1040 | 1040-10 | H\*\*\*94616 | DOT-FMCSA | Random | DRUG | Negative | 02/19/2024 |   |
| DX70418331 | 02/14/2024 | 11:47 | VAN-B | KT | 1021 | 1021-16 | H\*\*\*91483 | DOT-FMCSA | Random | DRUG | Negative | 02/20/2024 |   |
| A331047 | 02/14/2024 | 14:16 | OFFICE | LK | 1040 | 1040-10 | H\*\*\*94616 | DOT-FMCSA | Random | ALCOHOL | 0.000 | 02/14/2024 |   |
| DX70418332 | 02/14/2024 | 15:59 | VAN-B | KT | 1021 | 1021-07 | H\*\*\*76932 | DOT-FMCSA | Random | DRUG | Negative | 02/19/2024 |   |
| DX70418334 | 02/15/2024 | 08:09 | CLINIC-HAS | clinic | 1007 | 1007-31 | H\*\*\*12063 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/21/2024 |   |
| DX70418341 | 02/15/2024 | 09:25 | CLINIC-COL | clinic | 1007 | 1007-07 | H\*\*\*76114 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/19/2024 |   |
| DX70418350 | 02/16/2024 | 14:28 | OFFICE | LK | 1026 | 1026-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 02/19/2024 |   |
| A331051 | 02/19/2024 | 08:17 | ON-CALL | LK | 3001 | 3001-52 | H\*\*\*43708 | DOT-FMCSA | Post-accident | ALCOHOL | 0.000 | 02/19/2024 |   |
| DX70418352 | 02/19/2024 | 10:11 | ON-CALL | KT | 3001 | 3001-52 | H\*\*\*43708 | DOT-FMCSA | Post-accident | DRUG | Negative | 02/21/2024 |   |
| DX70418353 | 02/20/2024 | 08:40 | OFFICE | KT | 1055 | 1055-18 | H\*\*\*78864 | DOT-FMCSA | Random | DRUG | Negative | 02/26/2024 |   |
| DX70418356 | 02/21/2024 | 09:32 | VAN-B | KT | 1082 | 1082-03 | H\*\*\*51444 | DOT-FMCSA | Random | DRUG | Negative | 02/26/2024 |   |
| DX70418364 | 02/22/2024 | 07:28 | VAN-C | LK | 1076 | 1076-07 | H\*\*\*55816 | DOT-FMCSA | Random | DRUG | Negative | 02/26/2024 |   |
| DX70418365 | 02/23/2024 | 09:13 | OFFICE | KT | 1088 | 1088-06 | H\*\*\*63278 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/27/2024 |   |
| DX70418368 | 02/23/2024 | 11:00 | OFFICE | LK | 1023 | 1023-11 | H\*\*\*51832 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/26/2024 |   |
| DX70418372 | 02/23/2024 | 13:03 | OFFICE | KT | 1029 | 1029-02 | H\*\*\*17075 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/26/2024 |   |
| DX70418375 | 02/23/2024 | 13:08 | OFFICE | KT | 3001 | 3001-62 | H\*\*\*63884 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/26/2024 |   |
| DX70418379 | 02/23/2024 | 13:35 | OFFICE | LK | 1023 | 1023-24 | H\*\*\*10832 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/26/2024 |   |
| DX70418388 | 02/27/2024 | 07:12 | OFFICE | KT | 1073 | 1073-13 | H\*\*\*76317 | DOT-FMCSA | Pre-employment | DRUG | Negative | 02/29/2024 |   |
| DX70418394 | 02/27/2024 | 09:52 | OFFICE | KT | 1049 | 1049-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 02/29/2024 |   |
| DX70418400 | 02/27/2024 | 10:02 | CLINIC-COL | clinic | 3001 | 3001-48 | H\*\*\*82098 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/01/2024 |   |
| DX70418409 | 02/29/2024 | 07:17 | VAN-C | LK | 3001 | 3001-46 | H\*\*\*82305 | DOT-FMCSA | Random | DRUG | Negative | 03/04/2024 |   |
| DX70418414 | 02/29/2024 | 09:14 | CLINIC-HAS | clinic | 1021 | 1021-04 | H\*\*\*27123 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/04/2024 |   |
| DX70418422 | 02/29/2024 | 11:52 | VAN-C | LK | 1094 | 1094-05 | H\*\*\*12876 | DOT-FMCSA | Random | DRUG | Negative | 03/04/2024 |   |
| A331052 | 02/29/2024 | 15:36 | VAN-C | LK | 3001 | 3001-46 | H\*\*\*82305 | DOT-FMCSA | Random | ALCOHOL | 0.000 | 02/29/2024 |   |
| DX70418429 | 03/01/2024 | 12:50 | CLINIC-COL | clinic | 1021 | 1021-27 | H\*\*\*75843 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/07/2024 |   |
| DX70418430 | 03/01/2024 | 13:24 | OFFICE | LK | 1046 | 1046-NEW |   | NON-DOT | Pre-employment | DRUG | Negative | 03/04/2024 |   |
| DX70418438 | 03/05/2024 | 11:04 | VAN-A | LK | 1061 | 1061-04 | H\*\*\*57819 | DOT-FMCSA | Random | DRUG | Negative | 03/07/2024 |   |
| DX70418444 | 03/06/2024 | 07:16 | VAN-B | KT | 1091 | 1091-01 | H\*\*\*17150 | DOT-FMCSA | Random | DRUG | Negative | 03/11/2024 |   |
| DX70418448 | 03/06/2024 | 14:46 | CLINIC-COL | clinic | 3001 | 3001-22 | H\*\*\*67025 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/08/2024 |   |
| DX70418453 | 03/06/2024 | 15:47 | OFFICE | LK | 1070 | 1070-09 | H\*\*\*90108 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/08/2024 |   |
| DX70418459 | 03/07/2024 | 11:57 | VAN-C | LK | 3001 | 3001-26 | H\*\*\*28255 | DOT-FMCSA | Random | DRUG | Negative | 03/11/2024 |   |
| DX70418468 | 03/08/2024 | 12:15 | OFFICE | KT | 1106 | 1106-14 | H\*\*\*18382 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/11/2024 |   |
| DX70418475 | 03/08/2024 | 13:09 | OFFICE | KT | 1031 | 1031-04 | H\*\*\*41274 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/11/2024 |   |
| DX70418476 | 03/11/2024 | 08:51 | CLINIC-HAS | clinic | 1012 | 1012-48 | H\*\*\*88254 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/13/2024 |   |
| DX70418485 | 03/12/2024 | 15:21 | OFFICE | KT | 2085 | 2085-01 | H\*\*\*46676 | DOT-FMCSA | Random | DRUG | Negative | 03/18/2024 |   |
| DX70418492 | 03/13/2024 | 09:28 | OFFICE | KT | 1112 | 1112-NEW | H\*\*\*97247 | DOT-FMCSA | Pre-employment | DRUG | Negative | 03/18/2024 |   |
| DX70418498 | 03/14/2024 | 07:49 | VAN-C | LK | 2040 | 2040-01 | H\*\*\*30573 | DOT-FMCSA | Random | DRUG | Negative | 03/18/2024 |   |

… (995 more rows in the original file)

## weber\_none\_of\_my\_guys\_2026-08-12.eml

[Open the file](inputs/weber_none_of_my_guys_2026-08-12.eml) · email, 1 KB

```
From: Bradley Weber <bweber@chapmansandgravel.com>
To: Latoya Richardson <lrichardson@stolleyparktesting.com>
Date: Wed, 12 Aug 2026 06:52:14 -0500
Subject: random tests - none of my guys??

Latoya,

I have six drivers and not one of them has been pulled this year. January, April, July, nothing. I talked to a fellow at the co-op who said every company has to test half its drivers every year or DOT writes you up. By his math I should have had three done by Christmas.

Are we legal or not? If I need to just send three guys over on a Tuesday say so and I will. I would rather do it now than in December.

Bradley Weber
Chapman Sand & Gravel
```
