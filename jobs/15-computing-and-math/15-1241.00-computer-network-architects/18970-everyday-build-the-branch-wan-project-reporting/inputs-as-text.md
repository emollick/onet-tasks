# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-2417\_reporting\_rules\_rev3.docx

[Open the file](inputs/NET-2417_reporting_rules_rev3.docx) · Word document, 38 KB

Tidelands Pipe & Supply Company, IT Project Office  
Rev 3, March 9, 2026. Owner: Kelly Harrison. Approved for the steering committee: Richard Smith, VP Information Technology

#### 1. Reporting week

The report date is always a Friday. Carrier, equipment and change exports are pulled at close of business that day. The steering committee meets the following Tuesday. The project covers 48 sites, each moving from Meridian MPLS to SD-WAN on a primary DIA circuit and a broadband or 5G backup.

#### 2. Milestones

| **Milestone**     | **Met when**                                                                                                           | **Source**     |
|-------------------|------------------------------------------------------------------------------------------------------------------------|----------------|
| Primary ordered   | Primary order has a Submitted date                                                                                     | Carrier orders |
| Primary accepted  | Primary order has an Accepted date                                                                                     | Carrier orders |
| Equipment on site | Every equipment line for the site has a Delivered date                                                                 | Equipment      |
| Change approved   | Latest cutover change is in Scheduled, Implement or Review                                                             | Change tickets |
| Cut over          | Latest cutover change is Closed as Successful or Successful with issues. The cutover date is the date of Actual start. | Change tickets |
| Backup accepted   | Backup order has an Accepted date                                                                                      | Carrier orders |
| MPLS disconnected | Disconnect order has a Completed date                                                                                  | Carrier orders |

- Leave out cancelled orders, cancelled changes, and equipment lines marked RMA or Cancelled.

- A cutover change is one with category Branch WAN cutover. Where a site has more than one, the latest is the highest change number.

#### 3. Site stage

| **Stage**   | **Definition**                                                                                 |
|-------------|------------------------------------------------------------------------------------------------|
| Not started | Primary not ordered                                                                            |
| In progress | Primary ordered, not yet Ready                                                                 |
| Ready       | Primary accepted, equipment on site and change approved. The backup is not needed to cut over. |
| Cut over    | Cut over, but the backup is not accepted or the MPLS is not disconnected                       |
| Closed      | Cut over, backup accepted and MPLS disconnected                                                |

“Waiting on” is the first open milestone, in the order of the table in section 2. A Ready site is waiting on its cutover.

#### 4. Forecast cutover date

- Site already cut over: the actual cutover date.

- Change approved: the planned start date of that change.

- All other sites: the latest of (a) the baseline date, (b) the Not before date, (c) primary circuit date plus 10 working days, (d) last equipment date plus 5 working days, and (e) the planned start of any open cutover change.

- A site that is not cut over never shows a forecast earlier than the report date.

The primary circuit date is the Accepted date; if none, the Revised FOC; if none, the FOC Date. With no FOC at all, use the Submitted date plus the standard interval: 90 calendar days for DIA fiber, 45 for DIA fixed wireless. If the order is still a draft, count the interval from the report date. The equipment date is the Delivered date, or Est Delivery if not delivered. Working days are Monday to Friday; holidays are ignored.

Days late = forecast minus baseline, in calendar days.

#### 5. Status color

Only sites not yet cut over carry a color. Take the first one that applies.

| **Color** | **Rule**                                                                                                             |
|-----------|----------------------------------------------------------------------------------------------------------------------|
| Red       | More than 21 days late, or a cutover attempt was backed out (Closed as Unsuccessful) and no later change is approved |
| Amber     | 8 to 21 days late, or the primary order is not accepted and carries a jeopardy code                                  |
| Green     | Everything else                                                                                                      |

#### 6. The weekly report

One letter-size page, landscape, in this order:

1.  Headline: report date, sites cut over against baseline to date and against 48, the count of red, amber and green sites with the change from last week, and forecast finish against baseline finish.

2.  By wave: sites, due by baseline to date, cut over (Cut over and Closed together), ready, in progress, not started, red, amber, green, last baseline date, last forecast date. Total row.

3.  Chart: cumulative cutovers by week, baseline against actual, for the full project. Actual stops at the report date.

4.  Red and amber sites: red first, then most days late. Site, wave, field lead, baseline, forecast, days late, waiting on, and a one-line comment. The comment is the only text typed by hand.

5.  Next 14 days: every approved cutover planned in the 14 days after the report date, with date, site, field lead and which of primary accepted, equipment on site and backup accepted are still open.

6.  MPLS still billing: cut-over sites where the MPLS is not disconnected, with the number of sites and total monthly charge. Name the sites more than 45 days past cutover.

#### 7. Weekly log

One row per week, never restated. Baseline to date counts sites with a baseline date on or before the report date.

## NET-2417\_site\_list.xlsx

[Open the file](inputs/NET-2417_site_list.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| Site code | Branch | City | State | Region | Site class | Headcount | Wave | Baseline cutover | Not before | Field lead | Legacy MPLS circuit ID | MPLS monthly charge | Site notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B003 | Pasadena | Pasadena | TX | Gulf Coast | B | 38 | 1 | 2025-12-02 |   | Earl Mejia | MPLS/73KXGS/310967/GL | 798.92 |   |
| B007 | Stafford | Stafford | TX | Gulf Coast | B | 31 | 1 | 2025-12-04 |   | Earl Mejia | MPLS/92KXGS/786595/GL | 850.75 |   |
| B019 | Conroe | Conroe | TX | Gulf Coast | C | 14 | 1 | 2025-12-09 |   | Earl Mejia | MPLS/63KXGS/818176/GL | 429.95 |   |
| B012 | Channelview RDC | Channelview | TX | Gulf Coast | A | 96 | 1 | 2025-12-11 |   | Earl Mejia | MPLS/89KXGS/587232/GL | 1577.25 | 24x7 site. Cutover window Thu 21:00-01:00 only. |
| B002 | Houston Northwest | Houston | TX | Gulf Coast | B | 42 | 2 | 2026-01-06 |   | Earl Mejia | MPLS/75KXGS/554821/GL | 891.11 |   |
| B005 | Baytown | Baytown | TX | Gulf Coast | B | 34 | 2 | 2026-01-08 |   | Earl Mejia | MPLS/48KXGS/974661/GL | 716.13 |   |
| B009 | Texas City | Texas City | TX | Gulf Coast | B | 27 | 2 | 2026-01-13 |   | Earl Mejia | MPLS/95KXGS/279285/GL | 816.75 |   |
| B011 | Freeport | Freeport | TX | Gulf Coast | C | 18 | 2 | 2026-01-15 |   | Earl Mejia | MPLS/22KXGS/937731/GL | 455.96 |   |
| B014 | Beaumont | Beaumont | TX | Gulf Coast | B | 36 | 2 | 2026-01-20 |   | Earl Mejia | MPLS/92KXGS/120378/GL | 818.37 |   |
| B016 | Port Arthur | Port Arthur | TX | Gulf Coast | B | 24 | 2 | 2026-01-22 |   | Earl Mejia | MPLS/44KXGS/576051/GL | 855.52 |   |
| B021 | Victoria | Victoria | TX | Gulf Coast | C | 15 | 2 | 2026-01-27 |   | Earl Mejia | MPLS/42KXGS/205143/GL | 473.52 |   |
| B024 | Corpus Christi | Corpus Christi | TX | Gulf Coast | B | 33 | 2 | 2026-01-29 |   | Earl Mejia | MPLS/91KXGS/274477/GL | 774.32 |   |
| B026 | San Antonio | San Antonio | TX | Central | B | 29 | 3 | 2026-02-03 |   | Earl Mejia | MPLS/24KXGS/572698/GL | 854.47 |   |
| B028 | Pflugerville | Pflugerville | TX | Central | C | 17 | 3 | 2026-02-04 |   | Earl Mejia | MPLS/63KXGS/641372/GL | 444.35 |   |
| B035 | Sulphur | Sulphur | LA | East | B | 30 | 3 | 2026-02-10 |   | Scott Goldberg | MPLS/75KXGS/936539/GL | 806.89 |   |
| B036 | Lake Charles | Lake Charles | LA | East | C | 19 | 3 | 2026-02-11 |   | Scott Goldberg | MPLS/45KXGS/746063/GL | 446.78 |   |
| B038 | Lafayette | Lafayette | LA | East | B | 35 | 3 | 2026-02-12 |   | Scott Goldberg | MPLS/45KXGS/418573/GL | 885.83 |   |
| B033 | Longview | Longview | TX | East | B | 26 | 3 | 2026-02-17 |   | Scott Goldberg | MPLS/32KXGS/662657/GL | 871.51 |   |
| B031 | Tyler | Tyler | TX | East | C | 16 | 3 | 2026-02-18 |   | Scott Goldberg | MPLS/84KXGS/906339/GL | 513.77 |   |
| B027 | Pleasanton | Pleasanton | TX | Central | C | 13 | 3 | 2026-02-24 |   | Earl Mejia | MPLS/22KXGS/342297/GL | 536.13 | Open 05:00 for rig crews. Done by 04:00. |
| B030 | Bryan | Bryan | TX | Central | C | 12 | 3 | 2026-02-26 |   | Earl Mejia | MPLS/68KXGS/722791/GL | 508.22 |   |
| B047 | Dallas RDC | Grand Prairie | TX | Central | A | 88 | 4 | 2026-03-03 |   | Earl Mejia | MPLS/97KXGS/238360/GL | 1244.9 | 24x7 site. Cut whole building in one window. |
| B040 | Port Allen | Port Allen | LA | East | B | 37 | 4 | 2026-03-05 |   | Scott Goldberg | MPLS/91KXGS/876308/GL | 711.64 |   |
| B044 | Shreveport | Shreveport | LA | East | B | 25 | 4 | 2026-03-10 |   | Scott Goldberg | MPLS/50KXGS/523958/GL | 774.63 |   |
| B041 | Gonzales | Gonzales | LA | East | B | 28 | 4 | 2026-03-11 |   | Scott Goldberg | MPLS/66KXGS/271117/GL | 714.92 |   |
| B048 | Fort Worth | Fort Worth | TX | Central | B | 32 | 4 | 2026-03-12 |   | Earl Mejia | MPLS/69KXGS/116263/GL | 801.52 |   |
| B042 | Belle Chasse | Belle Chasse | LA | East | C | 18 | 4 | 2026-03-17 |   | Scott Goldberg | MPLS/54KXGS/898960/GL | 415.18 | Port access card needed, call branch mgr a day ahead. |
| B039 | Houma | Houma | LA | East | B | 23 | 4 | 2026-03-19 |   | Scott Goldberg | MPLS/85KXGS/156150/GL | 857.14 |   |
| B045 | Monroe | West Monroe | LA | East | C | 11 | 4 | 2026-03-24 |   | Scott Goldberg | MPLS/27KXGS/743847/GL | 464.52 |   |
| B049 | Waco | Waco | TX | Central | C | 14 | 4 | 2026-03-26 |   | Earl Mejia | MPLS/25KXGS/357234/GL | 532.51 |   |
| B050 | Odessa RDC | Odessa | TX | West | A | 74 | 5 | 2026-04-07 | 2026-04-01 | Gabriel Lewis | MPLS/54KXGS/994439/GL | 1247.61 | No changes at RDC during quarter-end count, 3/23-3/31. |
| B051 | Midland | Midland | TX | West | B | 39 | 5 | 2026-04-08 |   | Gabriel Lewis | MPLS/76KXGS/480846/GL | 750.69 |   |
| B058 | Lubbock | Lubbock | TX | West | C | 16 | 5 | 2026-04-09 |   | Gabriel Lewis | MPLS/60KXGS/683632/GL | 495.75 |   |
| B053 | Big Spring | Big Spring | TX | West | C | 13 | 5 | 2026-04-14 |   | Gabriel Lewis | MPLS/76KXGS/534279/GL | 479.87 |   |
| B052 | Pecos | Pecos | TX | West | C | 18 | 5 | 2026-04-15 |   | Gabriel Lewis | MPLS/14KXGS/651491/GL | 430.58 |   |
| B055 | Hobbs | Hobbs | NM | West | B | 26 | 5 | 2026-04-21 |   | Gabriel Lewis | MPLS/67KXGS/957450/GL | 779.91 |   |
| B056 | Carlsbad | Carlsbad | NM | West | C | 19 | 5 | 2026-04-22 |   | Gabriel Lewis | MPLS/54KXGS/316204/GL | 467.98 |   |
| B057 | Farmington | Farmington | NM | West | C | 15 | 5 | 2026-04-28 |   | Gabriel Lewis | MPLS/39KXGS/523978/GL | 523.21 |   |
| B059 | Borger | Borger | TX | West | C | 12 | 5 | 2026-04-30 |   | Gabriel Lewis | MPLS/79KXGS/250148/GL | 517.91 |   |
| B060 | Oklahoma City | Oklahoma City | OK | West | B | 34 | 6 | 2026-05-05 |   | Gabriel Lewis | MPLS/22KXGS/552485/GL | 907.91 |   |
| B061 | Tulsa | Tulsa | OK | West | B | 31 | 6 | 2026-05-07 |   | Gabriel Lewis | MPLS/53KXGS/471500/GL | 846.36 |   |
| B065 | Mobile | Mobile | AL | East | B | 24 | 6 | 2026-05-12 |   | Scott Goldberg | MPLS/45KXGS/763723/GL | 896.28 |   |
| B066 | Pascagoula | Pascagoula | MS | East | C | 17 | 6 | 2026-05-13 |   | Scott Goldberg | MPLS/96KXGS/637026/GL | 474.08 | Landlord escort required for riser access, 48 hrs notice. |
| B068 | Laurel | Laurel | MS | East | C | 12 | 6 | 2026-05-19 |   | Scott Goldberg | MPLS/66KXGS/479748/GL | 410.45 | Counter only, no warehouse Wi-Fi. |
| B062 | Elk City | Elk City | OK | West | C | 14 | 6 | 2026-05-20 | 2026-06-09 | Gabriel Lewis | MPLS/41KXGS/551273/GL | 476.94 | Branch moves to new yard on Hwy 6 first week of June. No cutover at old address. |
| B064 | Ardmore | Ardmore | OK | West | C | 9 | 6 | 2026-05-26 |   | Gabriel Lewis | MPLS/50KXGS/252527/GL | 449.73 |   |
| B070 | El Dorado | El Dorado | AR | East | C | 15 | 6 | 2026-05-28 |   | Scott Goldberg | MPLS/85KXGS/600908/GL | 451.13 |   |
| B071 | Ponca City | Ponca City | OK | West | C | 13 | 6 | 2026-06-02 |   | Gabriel Lewis | MPLS/41KXGS/720320/GL | 429.01 |   |

**Sheet: Codes**

| Site class | Meaning | Edge routers | Primary circuit |
|---|---|---|---|
| A | Regional distribution center | 2 (HA pair) | DIA 500 Mbps |
| B | Full-line branch, 20 or more people | 2 (HA pair) | DIA 200 Mbps |
| C | Counter or yard | 1 | DIA 100 Mbps |
| List history |   |   |   |
| 10/20/2025 | Baseline dates approved by steering committee. 48 sites, 6 waves. |   |   |
| 01/12/2026 | B062 Not before date added (yard move). |   |   |
| 02/09/2026 | B050 Not before date added (quarter-end count). |   |   |
| 02/27/2026 | Field lead for Central sites changed to E. Mejia. |   |   |
| Houston HQ and the two data centers are on NET-2388, not on this list. |   |   |   |

## carrier\_orders\_2026-03-13.csv

[Open the file](inputs/carrier_orders_2026-03-13.csv) · CSV table, 19 KB

| Order No | Order Type | Location | Role | Carrier | Service | Bandwidth | Circuit ID | Status | Created | Submitted | FOC Date | Revised FOC | Installed | Accepted/Completed | Jeopardy Code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TO-410227 | New | B007 - Stafford TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA1207-501051 | Accepted | 09/12/2025 | 09/15/2025 | 11/17/2025 |   | 11/17/2025 | 11/19/2025 |   |
| TO-410236 | New | B012 - Channelview RDC TX | Primary | Southmark Communications | DIA - Fiber | 500M | DIA6702-157346 | Accepted | 09/12/2025 | 09/15/2025 | 11/21/2025 |   | 11/21/2025 | 11/24/2025 |   |
| TO-410242 | New | B003 - Pasadena TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA5798-863976 | Accepted | 09/15/2025 | 09/18/2025 | 11/13/2025 |   | 11/13/2025 | 11/17/2025 |   |
| TO-410250 | New | B011 - Freeport TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA9122-543005 | Accepted | 09/15/2025 | 09/18/2025 | 12/15/2025 |   | 12/15/2025 | 12/19/2025 |   |
| TO-410254 | New | B005 - Baytown TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7663-646023 | Accepted | 09/16/2025 | 09/19/2025 | 12/18/2025 |   | 12/17/2025 | 12/19/2025 |   |
| TO-410262 | New | B019 - Conroe TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA2733-792005 | Accepted | 09/16/2025 | 09/19/2025 | 11/14/2025 |   | 11/14/2025 | 11/17/2025 |   |
| TO-410266 | New | B002 - Houston Northwest TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA5546-719314 | Accepted | 09/30/2025 | 10/03/2025 | 12/15/2025 |   | 12/15/2025 | 12/19/2025 |   |
| TO-410275 | New | B007 - Stafford TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5764-499870 | Accepted | 10/01/2025 | 10/03/2025 | 11/10/2025 |   | 11/10/2025 | 11/11/2025 |   |
| TO-410277 | New | B014 - Beaumont TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7379-659684 | Accepted | 10/03/2025 | 10/07/2025 | 12/31/2025 |   | 12/31/2025 | 01/02/2026 |   |
| TO-410282 | New | B009 - Texas City TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA6992-196681 | Accepted | 10/07/2025 | 10/10/2025 | 12/26/2025 |   | 12/26/2025 | 12/30/2025 |   |
| TO-410291 | New | B035 - Sulphur LA | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7928-640524 | Accepted | 10/07/2025 | 10/10/2025 | 01/14/2026 |   | 01/14/2026 | 01/15/2026 |   |
| TO-410299 | New | B003 - Pasadena TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5495-216126 | Accepted | 10/10/2025 | 10/13/2025 | 11/14/2025 |   | 11/14/2025 | 11/18/2025 |   |
| TO-410306 | New | B028 - Pflugerville TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA3885-305395 | Accepted | 10/10/2025 | 10/15/2025 | 01/14/2026 |   | 01/14/2026 | 01/16/2026 |   |
| TO-410308 | New | B016 - Port Arthur TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7431-963582 | Accepted | 10/14/2025 | 10/17/2025 | 12/30/2025 |   | 12/30/2025 | 12/31/2025 |   |
| TO-410313 | New | B019 - Conroe TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB7908-573230 | Accepted | 10/17/2025 | 10/20/2025 | 11/10/2025 |   | 11/10/2025 | 11/10/2025 |   |
| TO-410320 | New | B024 - Corpus Christi TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA6907-903281 | Accepted | 10/17/2025 | 10/20/2025 | 01/02/2026 |   | 01/02/2026 | 01/06/2026 |   |
| TO-410324 | New | B026 - San Antonio TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA3058-194960 | Accepted | 10/20/2025 | 10/23/2025 | 01/09/2026 |   | 01/09/2026 | 01/12/2026 |   |
| TO-410327 | New | B033 - Longview TX | Primary | Southmark Communications | DIA - Fiber | 200M |   | Jeopardy | 10/24/2025 | 10/27/2025 | 01/30/2026 | 04/03/2026 |   |   | PERMIT |
| TO-410336 | New | B012 - Channelview RDC TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB9250-313418 | Accepted | 10/31/2025 | 11/03/2025 | 11/28/2025 |   | 11/28/2025 | 12/02/2025 |   |
| TO-410342 | New | B038 - Lafayette LA | Primary | Southmark Communications | DIA - Fiber | 200M | DIA6672-134630 | Accepted | 11/04/2025 | 11/07/2025 | 01/23/2026 |   | 01/23/2026 | 01/27/2026 |   |
| TO-410346 | New | B021 - Victoria TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA7884-169396 | Accepted | 11/07/2025 | 11/11/2025 | 01/09/2026 | 01/16/2026 | 01/16/2026 | 01/19/2026 |   |
| TO-410350 | New | B033 - Longview TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5913-843700 | Accepted | 11/07/2025 | 11/10/2025 | 01/09/2026 |   | 01/09/2026 | 01/12/2026 |   |
| TO-410353 | New | B030 - Bryan TX | Primary | Southmark Communications | DIA - Fiber | 100M |   | Cancelled | 11/10/2025 | 11/12/2025 | 02/06/2026 | 06/12/2026 |   |   | CONSTR |
| TO-410362 | New | B036 - Lake Charles LA | Primary | Southmark Communications | DIA - Fiber | 100M | DIA3102-215569 | Accepted | 11/10/2025 | 11/13/2025 | 01/14/2026 | 01/21/2026 | 01/21/2026 | 01/23/2026 |   |
| TO-410368 | New | B040 - Port Allen LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA6507-504828 | Accepted | 11/11/2025 | 11/14/2025 | 02/13/2026 |   | 02/13/2026 | 02/16/2026 |   |
| TO-410372 | New | B002 - Houston Northwest TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7351-232364 | Accepted | 11/12/2025 | 11/14/2025 | 12/10/2025 |   | 12/10/2025 | 12/11/2025 |   |
| TO-410377 | New | B031 - Tyler TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA8092-202104 | Accepted | 11/14/2025 | 11/18/2025 | 02/03/2026 |   | 02/03/2026 | 02/05/2026 |   |
| TO-410383 | New | B044 - Shreveport LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA8992-247799 | Accepted | 11/14/2025 | 11/19/2025 | 02/13/2026 |   | 02/12/2026 | 02/17/2026 |   |
| TO-410387 | New | B047 - Dallas RDC TX | Primary | Southmark Communications | DIA - Fiber | 500M | DIA2318-768027 | Accepted | 11/14/2025 | 11/17/2025 | 02/06/2026 |   | 02/05/2026 | 02/10/2026 |   |
| TO-410391 | New | B005 - Baytown TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7561-974118 | Accepted | 11/19/2025 | 11/21/2025 | 12/12/2025 |   | 12/12/2025 | 12/12/2025 |   |
| TO-410399 | New | B009 - Texas City TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB6916-858641 | Accepted | 11/19/2025 | 11/21/2025 | 12/24/2025 |   | 12/24/2025 | 12/26/2025 |   |
| TO-410402 | New | B041 - Gonzales LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA2426-780486 | Accepted | 11/21/2025 | 11/26/2025 | 02/12/2026 |   | 02/12/2026 | 02/13/2026 |   |
| TO-410406 | New | B047 - Dallas RDC TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB2638-385282 | Accepted | 11/21/2025 | 11/24/2025 | 01/16/2026 |   | 01/16/2026 | 01/20/2026 |   |
| TO-410409 | New | B048 - Fort Worth TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA1460-535658 | Accepted | 11/21/2025 | 11/24/2025 | 02/20/2026 |   | 02/19/2026 | 02/23/2026 |   |
| TO-410414 | New | B039 - Houma LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA4914-802827 | Accepted | 11/28/2025 | 12/02/2025 | 02/25/2026 |   | 02/25/2026 | 02/27/2026 |   |
| TO-410417 | New | B042 - Belle Chasse LA | Primary | Pelican Fiber Networks | DIA - Fiber | 100M | DIA9383-407082 | Accepted | 11/28/2025 | 12/01/2025 | 02/20/2026 | 02/27/2026 | 02/26/2026 | 03/02/2026 |   |
| TO-410425 | New | B044 - Shreveport LA | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB9266-129819 | Accepted | 11/28/2025 | 12/01/2025 | 01/21/2026 |   | 01/21/2026 | 01/23/2026 |   |
| TO-410426 | New | B045 - Monroe LA | Primary | Pelican Fiber Networks | DIA - Fiber | 100M | DIA1248-515380 | Accepted | 12/01/2025 | 12/04/2025 | 03/02/2026 |   | 03/02/2026 | 03/05/2026 |   |
| TO-410434 | New | B048 - Fort Worth TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB8528-108416 | Accepted | 12/01/2025 | 12/03/2025 | 01/28/2026 |   | 01/28/2026 | 02/02/2026 |   |
| TO-410441 | New | B028 - Pflugerville TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB8782-883882 | Accepted | 12/03/2025 | 12/05/2025 | 01/14/2026 |   | 01/14/2026 | 01/15/2026 |   |
| TO-410444 | New | B049 - Waco TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA6402-947520 | Installed - Pending Acceptance | 12/05/2025 | 12/08/2025 | 03/11/2026 |   | 03/11/2026 |   |   |
| TO-410451 | New | B050 - Odessa RDC TX | Primary | Caprock Fiber | DIA - Fiber | 500M | DIA9892-195923 | Accepted | 12/05/2025 | 12/08/2025 | 03/04/2026 |   | 03/04/2026 | 03/06/2026 |   |
| TO-410455 | Disconnect | B003 - Pasadena TX | Legacy | Meridian National | MPLS | 20M | MPLS/73KXGS/310967/GL | Completed | 12/08/2025 | 12/08/2025 | 01/09/2026 |   |   | 01/09/2026 |   |
| TO-410460 | New | B039 - Houma LA | Backup | Gulf States Cable | Broadband - Cable | 300M/30M |   | FOC Received | 12/08/2025 | 12/10/2025 | 03/18/2026 |   |   |   |   |
| TO-410469 | New | B042 - Belle Chasse LA | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB2102-353902 | Accepted | 12/08/2025 | 12/10/2025 | 02/03/2026 |   | 02/03/2026 | 02/05/2026 |   |
| TO-410477 | Disconnect | B007 - Stafford TX | Legacy | Meridian National | MPLS | 20M | MPLS/92KXGS/786595/GL | Completed | 12/09/2025 | 12/09/2025 | 01/12/2026 |   |   | 01/12/2026 |   |
| TO-410483 | New | B016 - Port Arthur TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7674-457997 | Accepted | 12/09/2025 | 12/11/2025 | 01/02/2026 |   | 01/02/2026 | 01/05/2026 |   |
| TO-410491 | New | B021 - Victoria TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB3176-265676 | Accepted | 12/09/2025 | 12/11/2025 | 01/12/2026 |   | 01/12/2026 | 01/14/2026 |   |
| TO-410496 | New | B011 - Freeport TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M |   | FOC Received | 12/10/2025 | 12/12/2025 | 01/09/2026 | 03/24/2026 |   |   |   |
| TO-410501 | New | B045 - Monroe LA | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB6904-624737 | Accepted | 12/10/2025 | 12/12/2025 | 02/17/2026 |   | 02/17/2026 | 02/19/2026 |   |
| TO-410503 | Disconnect | B019 - Conroe TX | Legacy | Meridian National | MPLS | 10M | MPLS/63KXGS/818176/GL | Completed | 12/12/2025 | 12/12/2025 | 01/16/2026 |   |   | 01/19/2026 |   |
| TO-410508 | New | B027 - Pleasanton TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA6687-956525 | Accepted | 12/12/2025 | 12/17/2025 | 02/13/2026 | 02/20/2026 | 02/19/2026 | 02/23/2026 |   |
| TO-410515 | New | B049 - Waco TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7223-782479 | Accepted | 12/12/2025 | 12/15/2025 | 02/24/2026 |   | 02/24/2026 | 02/26/2026 |   |
| TO-410516 | New | B050 - Odessa RDC TX | Backup | High Plains Cable | Broadband - Cable | 300M/30M | BB2935-929320 | Accepted | 12/12/2025 | 12/15/2025 | 02/27/2026 |   | 02/27/2026 | 03/03/2026 |   |
| TO-410519 | New | B051 - Midland TX | Primary | Caprock Fiber | DIA - Fiber | 200M |   | FOC Received | 12/12/2025 | 12/15/2025 | 03/24/2026 |   |   |   |   |
| TO-410527 | New | B058 - Lubbock TX | Primary | Caprock Fiber | DIA - Fiber | 100M |   | FOC Received | 12/12/2025 | 12/16/2025 | 03/20/2026 | 04/10/2026 |   |   |   |
| TO-410534 | New | B052 - Pecos TX | Primary | Caprock Fiber | DIA - Fiber | 100M |   | Jeopardy | 12/15/2025 | 12/18/2025 | 03/27/2026 | 05/08/2026 |   |   | CONSTR |
| TO-410540 | Disconnect | B012 - Channelview RDC TX | Legacy | Meridian National | MPLS | 50M | MPLS/89KXGS/587232/GL | FOC Received | 12/17/2025 | 12/17/2025 | 01/19/2026 | 04/03/2026 |   |   |   |
| TO-410546 | New | B014 - Beaumont TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB3771-442872 | Accepted | 12/17/2025 | 12/19/2025 | 01/16/2026 |   | 01/16/2026 | 01/21/2026 |   |

… (57 more rows and more columns in the original file)

## change\_tickets\_2026-03-13.csv

[Open the file](inputs/change_tickets_2026-03-13.csv) · CSV table, 14 KB

| Number | Opened | Short description | Configuration item | Category | State | Close code | Planned start | Planned end | Actual start | Actual end | Assigned to | Close notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG0048124 | 2025-11-13 | Conroe - DIA test and acceptance | B019-Conroe | Circuit turn-up | Closed | Successful | 2025-11-17 10:00 | 2025-11-17 12:00 | 2025-11-17 10:05 | 2025-11-17 11:35 | Nicholas Garcia |   |
| CHG0048139 | 2025-11-17 | Pasadena - cut over to SD-WAN (NET-2417) | B003-Pasadena | Branch WAN cutover | Closed | Successful | 2025-12-02 19:00 | 2025-12-02 23:00 | 2025-12-02 19:05 | 2025-12-02 22:20 | Earl Mejia |   |
| CHG0048157 | 2025-11-20 | Stafford - cut over to SD-WAN (NET-2417) | B007-Stafford | Branch WAN cutover | Closed | Successful | 2025-12-04 19:00 | 2025-12-04 23:00 | 2025-12-04 19:03 | 2025-12-04 22:33 | Earl Mejia |   |
| CHG0048173 | 2025-11-21 | Channelview RDC - DIA test and acceptance | B012-Channelview | Circuit turn-up | Closed | Successful | 2025-11-24 10:00 | 2025-11-24 12:00 | 2025-11-24 10:05 | 2025-11-24 11:20 | Nicholas Garcia |   |
| CHG0048178 | 2025-11-26 | Channelview RDC - cut over to SD-WAN (NET-2417) | B012-Channelview | Branch WAN cutover | Closed | Successful | 2025-12-11 21:00 | 2025-12-12 01:00 | 2025-12-11 21:08 | 2025-12-12 00:38 | Earl Mejia |   |
| CHG0048180 | 2025-11-26 | Conroe - cut over to SD-WAN (NET-2417) | B019-Conroe | Branch WAN cutover | Closed | Successful | 2025-12-09 19:00 | 2025-12-09 23:00 | 2025-12-09 19:00 | 2025-12-09 22:15 | Earl Mejia |   |
| CHG0048196 | 2025-12-08 | SD-WAN controller upgrade to 20.15.3 | HOU-DC1 | Software upgrade | Closed | Successful | 2025-12-16 21:00 | 2025-12-16 23:00 | 2025-12-16 21:04 | 2025-12-16 23:34 | Hassan Turner |   |
| CHG0048215 | 2025-12-12 | Baytown - DIA test and acceptance | B005-Baytown | Circuit turn-up | Closed | Successful | 2025-12-19 10:00 | 2025-12-19 12:00 | 2025-12-19 10:10 | 2025-12-19 11:25 | Nicholas Garcia |   |
| CHG0048220 | 2025-12-12 | Houston Northwest - DIA test and acceptance | B002-Houston | Circuit turn-up | Closed | Successful | 2025-12-19 10:00 | 2025-12-19 12:00 | 2025-12-19 10:20 | 2025-12-19 11:50 | Nicholas Garcia |   |
| CHG0048238 | 2025-12-16 | Freeport - DIA test and acceptance | B011-Freeport | Circuit turn-up | Closed | Successful | 2025-12-19 10:00 | 2025-12-19 12:00 | 2025-12-19 10:05 | 2025-12-19 11:05 | Nicholas Garcia |   |
| CHG0048260 | 2025-12-19 | Baytown - cut over to SD-WAN (NET-2417) | B005-Baytown | Branch WAN cutover | Closed | Successful | 2026-01-08 19:00 | 2026-01-08 23:00 | 2026-01-08 19:05 | 2026-01-08 22:35 | Earl Mejia |   |
| CHG0048270 | 2025-12-24 | Houston Northwest - cut over to SD-WAN (NET-2417) | B002-Houston | Branch WAN cutover | Closed | Successful | 2026-01-06 19:00 | 2026-01-06 23:00 | 2026-01-06 19:12 | 2026-01-06 22:27 | Earl Mejia |   |
| CHG0048279 | 2025-12-26 | Beaumont - DIA test and acceptance | B014-Beaumont | Circuit turn-up | Closed | Successful | 2026-01-02 10:00 | 2026-01-02 12:00 | 2026-01-02 10:20 | 2026-01-02 12:50 | Nicholas Garcia |   |
| CHG0048299 | 2025-12-26 | Port Arthur - DIA test and acceptance | B016-PortArthur | Circuit turn-up | Closed | Successful | 2025-12-31 10:00 | 2025-12-31 12:00 | 2025-12-31 10:10 | 2025-12-31 11:10 | Nicholas Garcia |   |
| CHG0048304 | 2025-12-26 | Texas City - DIA test and acceptance | B009-TexasCity | Circuit turn-up | Closed | Successful | 2025-12-30 10:00 | 2025-12-30 12:00 | 2025-12-30 10:05 | 2025-12-30 11:20 | Nicholas Garcia |   |
| CHG0048325 | 2025-12-29 | Texas City - cut over to SD-WAN (NET-2417) | B009-TexasCity | Branch WAN cutover | Closed | Successful with issues | 2026-01-14 19:00 | 2026-01-14 23:00 | 2026-01-14 19:05 | 2026-01-14 22:20 | Earl Mejia | Ran 40 min over, port channel mismatch on switch 2. |
| CHG0048330 | 2026-01-02 | Corpus Christi - DIA test and acceptance | B024-CorpusChristi | Circuit turn-up | Closed | Successful | 2026-01-06 10:00 | 2026-01-06 12:00 | 2026-01-06 10:10 | 2026-01-06 12:40 | Nicholas Garcia |   |
| CHG0048351 | 2026-01-02 | Freeport - cut over to SD-WAN (NET-2417) | B011-Freeport | Branch WAN cutover | Closed | Successful | 2026-01-15 19:00 | 2026-01-15 23:00 | 2026-01-15 19:12 | 2026-01-15 22:42 | Earl Mejia |   |
| CHG0048370 | 2026-01-05 | Add branch prefixes to DC1 route filters, wave 2 | HOU-DC1 | Routing | Closed | Successful | 2026-01-12 21:00 | 2026-01-12 23:00 | 2026-01-12 21:04 | 2026-01-12 22:19 | Hassan Turner |   |
| CHG0048388 | 2026-01-05 | Beaumont - cut over to SD-WAN (NET-2417) | B014-Beaumont | Branch WAN cutover | Closed | Unsuccessful | 2026-01-20 19:00 | 2026-01-20 23:00 | 2026-01-20 19:00 | 2026-01-20 22:15 | Earl Mejia | Backed out 21:50. ERP terminals could not reach HQ over tunnel, MTU. Fix tested in lab 1/22. |
| CHG0048403 | 2026-01-05 | Port Arthur - cut over to SD-WAN (NET-2417) | B016-PortArthur | Branch WAN cutover | Closed | Successful with issues | 2026-01-22 19:00 | 2026-01-22 23:00 | 2026-01-22 19:03 | 2026-01-22 22:18 | Earl Mejia | Badge reader lost DHCP, fixed with helper address next morning. |
| CHG0048424 | 2026-01-08 | San Antonio - DIA test and acceptance | B026-SanAntonio | Circuit turn-up | Closed | Successful | 2026-01-12 10:00 | 2026-01-12 12:00 | 2026-01-12 10:10 | 2026-01-12 11:25 | Nicholas Garcia |   |
| CHG0048446 | 2026-01-09 | Sulphur - DIA test and acceptance | B035-Sulphur | Circuit turn-up | Closed | Successful | 2026-01-15 10:00 | 2026-01-15 12:00 | 2026-01-15 10:10 | 2026-01-15 12:40 | Nicholas Garcia |   |
| CHG0048468 | 2026-01-12 | Pflugerville - DIA test and acceptance | B028-Pflugerville | Circuit turn-up | Closed | Successful | 2026-01-16 10:00 | 2026-01-16 12:00 | 2026-01-16 10:20 | 2026-01-16 11:35 | Nicholas Garcia |   |
| CHG0048473 | 2026-01-12 | Victoria - cut over to SD-WAN (NET-2417) | B021-Victoria | Branch WAN cutover | Canceled |   | 2026-01-27 19:00 | 2026-01-27 23:00 |   |   | Earl Mejia | Circuit late, rescheduled. |
| CHG0048479 | 2026-01-13 | Victoria - DIA test and acceptance | B021-Victoria | Circuit turn-up | Closed | Successful | 2026-01-19 10:00 | 2026-01-19 12:00 | 2026-01-19 10:10 | 2026-01-19 11:40 | Nicholas Garcia |   |
| CHG0048488 | 2026-01-14 | Corpus Christi - cut over to SD-WAN (NET-2417) | B024-CorpusChristi | Branch WAN cutover | Closed | Successful | 2026-01-29 19:00 | 2026-01-29 23:00 | 2026-01-29 19:08 | 2026-01-29 22:38 | Earl Mejia |   |
| CHG0048490 | 2026-01-14 | Stafford - move counter printers to VLAN 40 | B007-Stafford | LAN | Closed | Successful | 2026-01-21 17:00 | 2026-01-21 18:30 | 2026-01-21 17:10 | 2026-01-21 17:40 | Earl Mejia |   |
| CHG0048512 | 2026-01-16 | San Antonio - cut over to SD-WAN (NET-2417) | B026-SanAntonio | Branch WAN cutover | Closed | Successful | 2026-02-03 19:00 | 2026-02-03 23:00 | 2026-02-03 19:00 | 2026-02-03 22:30 | Earl Mejia |   |
| CHG0048522 | 2026-01-20 | Lake Charles - DIA test and acceptance | B036-LakeCharles | Circuit turn-up | Closed | Successful | 2026-01-23 10:00 | 2026-01-23 12:00 | 2026-01-23 10:10 | 2026-01-23 11:10 | Nicholas Garcia |   |
| CHG0048535 | 2026-01-21 | Lafayette - DIA test and acceptance | B038-Lafayette | Circuit turn-up | Closed | Successful | 2026-01-27 10:00 | 2026-01-27 12:00 | 2026-01-27 10:05 | 2026-01-27 11:20 | Nicholas Garcia |   |
| CHG0048555 | 2026-01-22 | Beaumont - cut over to SD-WAN (NET-2417) | B014-Beaumont | Branch WAN cutover | Closed | Successful | 2026-01-28 19:00 | 2026-01-28 23:00 | 2026-01-28 19:00 | 2026-01-28 22:15 | Earl Mejia |   |
| CHG0048569 | 2026-01-23 | Lafayette - cut over to SD-WAN (NET-2417) | B038-Lafayette | Branch WAN cutover | Closed | Successful | 2026-02-12 19:00 | 2026-02-12 23:00 | 2026-02-12 19:12 | 2026-02-12 23:42 | Scott Goldberg |   |
| CHG0048587 | 2026-01-23 | Pflugerville - cut over to SD-WAN (NET-2417) | B028-Pflugerville | Branch WAN cutover | Closed | Successful | 2026-02-05 19:00 | 2026-02-05 23:00 | 2026-02-05 19:08 | 2026-02-05 23:38 | Earl Mejia |   |
| CHG0048589 | 2026-01-26 | Add branch prefixes to DC1 route filters, wave 3 | HOU-DC1 | Routing | Closed | Successful | 2026-02-02 21:00 | 2026-02-02 23:00 | 2026-02-02 21:04 | 2026-02-02 22:04 | Hassan Turner |   |
| CHG0048598 | 2026-01-26 | Sulphur - cut over to SD-WAN (NET-2417) | B035-Sulphur | Branch WAN cutover | Closed | Successful | 2026-02-10 19:00 | 2026-02-10 23:00 | 2026-02-10 19:00 | 2026-02-10 22:15 | Scott Goldberg |   |
| CHG0048611 | 2026-01-26 | Victoria - cut over to SD-WAN (NET-2417) | B021-Victoria | Branch WAN cutover | Closed | Successful | 2026-02-03 19:00 | 2026-02-03 23:00 | 2026-02-03 19:12 | 2026-02-03 23:42 | Earl Mejia |   |
| CHG0048633 | 2026-01-30 | Lake Charles - cut over to SD-WAN (NET-2417) | B036-LakeCharles | Branch WAN cutover | Closed | Successful with issues | 2026-02-17 19:00 | 2026-02-17 23:00 | 2026-02-17 19:03 | 2026-02-17 22:03 | Scott Goldberg | One printer re-addressed. |
| CHG0048651 | 2026-01-30 | Longview - cut over to SD-WAN (NET-2417) | B033-Longview | Branch WAN cutover | Canceled |   | 2026-02-17 19:00 | 2026-02-17 23:00 |   |   | Scott Goldberg | No circuit. Re-raise when FOC holds. |
| CHG0048667 | 2026-01-30 | Tyler - DIA test and acceptance | B031-Tyler | Circuit turn-up | Closed | Successful | 2026-02-05 10:00 | 2026-02-05 12:00 | 2026-02-05 10:20 | 2026-02-05 11:50 | Nicholas Garcia |   |
| CHG0048680 | 2026-02-04 | Dallas RDC - DIA test and acceptance | B047-GrandPrairie | Circuit turn-up | Closed | Successful | 2026-02-10 10:00 | 2026-02-10 12:00 | 2026-02-10 10:05 | 2026-02-10 11:35 | Nicholas Garcia |   |
| CHG0048685 | 2026-02-05 | Tyler - cut over to SD-WAN (NET-2417) | B031-Tyler | Branch WAN cutover | Closed | Successful | 2026-02-19 19:00 | 2026-02-19 23:00 | 2026-02-19 19:12 | 2026-02-19 22:27 | Scott Goldberg |   |
| CHG0048701 | 2026-02-06 | Gonzales - DIA test and acceptance | B041-Gonzales | Circuit turn-up | Closed | Successful | 2026-02-13 10:00 | 2026-02-13 12:00 | 2026-02-13 10:10 | 2026-02-13 11:10 | Nicholas Garcia |   |
| CHG0048714 | 2026-02-10 | Pleasanton - cut over to SD-WAN (NET-2417) | B027-Pleasanton | Branch WAN cutover | Canceled |   | 2026-02-24 19:00 | 2026-02-24 23:00 |   |   | Earl Mejia | Circuit late, rescheduled. |
| CHG0048730 | 2026-02-11 | Shreveport - DIA test and acceptance | B044-Shreveport | Circuit turn-up | Closed | Successful | 2026-02-17 10:00 | 2026-02-17 12:00 | 2026-02-17 10:05 | 2026-02-17 11:05 | Nicholas Garcia |   |
| CHG0048746 | 2026-02-12 | Port Allen - DIA test and acceptance | B040-PortAllen | Circuit turn-up | Closed | Successful | 2026-02-16 10:00 | 2026-02-16 12:00 | 2026-02-16 10:20 | 2026-02-16 11:35 | Nicholas Garcia |   |
| CHG0048754 | 2026-02-13 | Dallas RDC - cut over to SD-WAN (NET-2417) | B047-GrandPrairie | Branch WAN cutover | Canceled |   | 2026-03-03 20:00 | 2026-03-04 00:00 |   |   | Earl Mejia | Access switches not here. Re-raise on delivery. |
| CHG0048765 | 2026-02-16 | Port Allen - cut over to SD-WAN (NET-2417) | B040-PortAllen | Branch WAN cutover | Closed | Successful | 2026-03-05 19:00 | 2026-03-05 23:00 | 2026-03-05 19:08 | 2026-03-05 22:38 | Scott Goldberg |   |
| CHG0048787 | 2026-02-18 | Fort Worth - DIA test and acceptance | B048-FortWorth | Circuit turn-up | Closed | Successful | 2026-02-23 10:00 | 2026-02-23 12:00 | 2026-02-23 10:05 | 2026-02-23 11:35 | Nicholas Garcia |   |
| CHG0048798 | 2026-02-18 | Lafayette - add warehouse AP, bay 6 | B038-Lafayette | Wireless | Closed | Successful | 2026-02-25 08:00 | 2026-02-25 11:00 | 2026-02-25 08:15 | 2026-02-25 10:15 | Scott Goldberg |   |
| CHG0048811 | 2026-02-19 | Pleasanton - DIA test and acceptance | B027-Pleasanton | Circuit turn-up | Closed | Successful | 2026-02-23 10:00 | 2026-02-23 12:00 | 2026-02-23 10:20 | 2026-02-23 11:20 | Nicholas Garcia |   |
| CHG0048813 | 2026-02-20 | Gonzales - cut over to SD-WAN (NET-2417) | B041-Gonzales | Branch WAN cutover | Closed | Successful | 2026-03-11 19:00 | 2026-03-11 23:00 | 2026-03-11 19:05 | 2026-03-11 22:35 | Scott Goldberg |   |
| CHG0048827 | 2026-02-20 | Houma - DIA test and acceptance | B039-Houma | Circuit turn-up | Closed | Successful | 2026-02-27 10:00 | 2026-02-27 12:00 | 2026-02-27 10:20 | 2026-02-27 11:35 | Nicholas Garcia |   |
| CHG0048839 | 2026-02-23 | Add branch prefixes to DC1 route filters, wave 4 | HOU-DC1 | Routing | Closed | Successful | 2026-03-02 21:00 | 2026-03-02 23:00 | 2026-03-02 21:04 | 2026-03-02 22:34 | Hassan Turner |   |
| CHG0048861 | 2026-02-24 | Pleasanton - cut over to SD-WAN (NET-2417) | B027-Pleasanton | Branch WAN cutover | Closed | Successful | 2026-03-10 19:00 | 2026-03-10 23:00 | 2026-03-10 19:05 | 2026-03-10 23:35 | Earl Mejia |   |
| CHG0048869 | 2026-02-24 | Shreveport - cut over to SD-WAN (NET-2417) | B044-Shreveport | Branch WAN cutover | Closed | Unsuccessful | 2026-03-10 19:00 | 2026-03-10 23:00 | 2026-03-10 19:00 | 2026-03-10 22:00 | Scott Goldberg | Backed out 22:15. BGP to primary carrier flapping, bad optic suspected on carrier NID. |
| CHG0048891 | 2026-02-26 | Belle Chasse - DIA test and acceptance | B042-BelleChasse | Circuit turn-up | Closed | Successful | 2026-03-02 10:00 | 2026-03-02 12:00 | 2026-03-02 10:20 | 2026-03-02 11:20 | Nicholas Garcia |   |
| CHG0048908 | 2026-02-26 | Fort Worth - cut over to SD-WAN (NET-2417) | B048-FortWorth | Branch WAN cutover | Review |   | 2026-03-12 19:00 | 2026-03-12 23:00 | 2026-03-12 19:00 | 2026-03-12 22:00 | Earl Mejia |   |
| CHG0048931 | 2026-02-27 | Monroe - DIA test and acceptance | B045-WestMonroe | Circuit turn-up | Closed | Successful | 2026-03-05 10:00 | 2026-03-05 12:00 | 2026-03-05 10:20 | 2026-03-05 12:50 | Nicholas Garcia |   |

… (12 more rows in the original file)

## equipment\_2026-03-13.csv

[Open the file](inputs/equipment_2026-03-13.csv) · CSV table, 18 KB

| Site | Device Role | Model | Serial No | PO No | PO Line | Status | Received | Staged | Shipped | Est Delivery | Delivered | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B003 | Edge router 1 | C8200L-1N-4T | FJC2833TWKA | PO-88213 | 1 | Installed | 10/29/2025 | 11/19/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B003 | Edge router 2 | C8200L-1N-4T | FGL2849G24N | PO-88213 | 2 | Installed | 10/29/2025 | 11/19/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B003 | Switch 1 | C9200L-48P-4G | FDO2935C0S3 | PO-88213 | 3 | Installed | 10/29/2025 | 11/19/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B003 | Switch 2 | C9200L-24P-4G | FGL2905W62W | PO-88213 | 4 | Installed | 10/29/2025 | 11/19/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B003 | Switch 3 | C9200L-24P-4G | FCW2918WCT1 | PO-88213 | 5 | Installed | 10/29/2025 | 11/19/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B007 | Edge router 1 | C8200L-1N-4T | FJC2929VU87 | PO-88213 | 6 | Installed | 10/31/2025 | 11/17/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B007 | Edge router 2 | C8200L-1N-4T | FJC2809VJTS | PO-88213 | 7 | Installed | 10/31/2025 | 11/17/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B007 | Switch 1 | C9200L-48P-4G | FGL2914NPH6 | PO-88213 | 8 | Installed | 10/31/2025 | 11/17/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B007 | Switch 2 | C9200L-24P-4G | FDO2813QANL | PO-88213 | 9 | Installed | 10/31/2025 | 11/17/2025 | 11/21/2025 | 11/26/2025 | 11/26/2025 |   |
| B019 | Edge router 1 | C8200L-1N-4T | FGL29437VXR | PO-88213 | 10 | Installed | 11/04/2025 | 11/26/2025 | 11/28/2025 | 12/02/2025 | 12/02/2025 |   |
| B019 | Switch 1 | C9200L-24P-4G | FCW2922481Q | PO-88213 | 11 | Installed | 11/04/2025 | 11/26/2025 | 11/28/2025 | 12/02/2025 | 12/02/2025 |   |
| B019 | 5G gateway | CG522-E | FGL2928FK74 | PO-88213 | 12 | Installed | 11/04/2025 | 11/26/2025 | 11/28/2025 | 12/02/2025 | 12/02/2025 |   |
| B012 | Edge router 1 | C8300-1N1S-4T2X | FCW2916TH4D | PO-88213 | 13 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | Edge router 2 | C8300-1N1S-4T2X | FGL2932BP1W | PO-88213 | 14 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | Switch 1 | C9300-48P-A | FCW29317NPH | PO-88213 | 15 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | Switch 2 | C9200L-48P-4G | FJC2845CETD | PO-88213 | 16 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | Switch 3 | C9200L-48P-4G | FGL2825M4AN | PO-88213 | 17 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | Switch 4 | C9200L-48P-4G | FCW2936937R | PO-88213 | 18 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B012 | 5G gateway | CG522-E | FCW2939GHNS | PO-88213 | 19 | Installed | 11/04/2025 | 11/24/2025 | 11/28/2025 | 12/01/2025 | 12/01/2025 |   |
| B002 | Edge router 1 | C8200L-1N-4T | FJC2909DZX4 | PO-88497 | 1 | Installed | 11/28/2025 | 12/22/2025 | 12/24/2025 | 12/29/2025 | 12/29/2025 |   |
| B002 | Edge router 2 | C8200L-1N-4T | FDO29463TMC | PO-88497 | 2 | Installed | 11/28/2025 | 12/22/2025 | 12/24/2025 | 12/29/2025 | 12/29/2025 |   |
| B002 | Switch 1 | C9200L-48P-4G | FJC2902SKX9 | PO-88497 | 3 | Installed | 11/28/2025 | 12/22/2025 | 12/24/2025 | 12/29/2025 | 12/29/2025 |   |
| B002 | Switch 2 | C9200L-24P-4G | FGL290474FN | PO-88497 | 4 | Installed | 11/28/2025 | 12/22/2025 | 12/24/2025 | 12/29/2025 | 12/29/2025 |   |
| B002 | Switch 3 | C9200L-24P-4G | FDO2912FRL1 | PO-88497 | 5 | Installed | 11/28/2025 | 12/22/2025 | 12/24/2025 | 12/29/2025 | 12/29/2025 |   |
| B005 | Edge router 1 | C8200L-1N-4T | FCW2928SKKH | PO-88497 | 6 | Installed | 11/17/2025 | 12/19/2025 | 12/23/2025 | 12/26/2025 | 12/26/2025 |   |
| B005 | Edge router 2 | C8200L-1N-4T | FJC29016H2H | PO-88497 | 7 | Installed | 11/17/2025 | 12/19/2025 | 12/23/2025 | 12/26/2025 | 12/26/2025 |   |
| B005 | Switch 1 | C9200L-48P-4G | FJC2945TFJ6 | PO-88497 | 8 | Installed | 11/17/2025 | 12/19/2025 | 12/23/2025 | 12/26/2025 | 12/26/2025 |   |
| B005 | Switch 2 | C9200L-24P-4G | FJC2914HVHA | PO-88497 | 9 | Installed | 11/17/2025 | 12/19/2025 | 12/23/2025 | 12/26/2025 | 12/26/2025 |   |
| B009 | Edge router 1 | C8200L-1N-4T | FCW2846U2W8 | PO-88497 | 10 | Installed | 11/28/2025 | 12/24/2025 | 12/29/2025 | 01/02/2026 | 01/02/2026 |   |
| B009 | Edge router 2 | C8200L-1N-4T | FCW2902479R | PO-88497 | 11 | Installed | 11/28/2025 | 12/24/2025 | 12/29/2025 | 01/02/2026 | 01/02/2026 |   |
| B009 | Switch 1 | C9200L-48P-4G | FGL28364NKM | PO-88497 | 12 | Installed | 11/28/2025 | 12/24/2025 | 12/29/2025 | 01/02/2026 | 01/02/2026 |   |
| B009 | Switch 2 | C9200L-24P-4G | FJC2815UPBT | PO-88497 | 13 | Installed | 11/28/2025 | 12/24/2025 | 12/29/2025 | 01/02/2026 | 01/02/2026 |   |
| B011 | Edge router 1 | C8200L-1N-4T | FCW2902YECB | PO-88497 | 14 | Installed | 11/25/2025 | 01/02/2026 | 01/06/2026 | 01/09/2026 | 01/09/2026 |   |
| B011 | Switch 1 | C9200L-24P-4G | FCW2814C6A2 | PO-88497 | 15 | Installed | 11/25/2025 | 01/02/2026 | 01/06/2026 | 01/09/2026 | 01/09/2026 |   |
| B014 | Edge router 1 | C8200L-1N-4T | FDO2817V6X0 | PO-88497 | 16 | Installed | 11/21/2025 | 01/05/2026 | 01/09/2026 | 01/13/2026 | 01/13/2026 |   |
| B014 | Edge router 2 | C8200L-1N-4T | FJC284988H0 | PO-88497 | 17 | Installed | 11/21/2025 | 01/05/2026 | 01/09/2026 | 01/13/2026 | 01/13/2026 |   |
| B014 | Switch 1 | C9200L-48P-4G | FDO2850MJAR | PO-88497 | 18 | Installed | 11/21/2025 | 01/05/2026 | 01/09/2026 | 01/13/2026 | 01/13/2026 |   |
| B014 | Switch 2 | C9200L-24P-4G | FDO283099YU | PO-88497 | 19 | Installed | 11/21/2025 | 01/05/2026 | 01/09/2026 | 01/13/2026 | 01/13/2026 |   |
| B016 | Edge router 1 | C8200L-1N-4T | FGL2940D3DJ | PO-88497 | 20 | Installed | 11/25/2025 | 01/07/2026 | 01/12/2026 | 01/16/2026 | 01/16/2026 |   |
| B016 | Edge router 2 | C8200L-1N-4T | FGL2923WK2R | PO-88497 | 21 | Installed | 11/25/2025 | 01/07/2026 | 01/12/2026 | 01/16/2026 | 01/16/2026 |   |
| B016 | Switch 1 | C9200L-48P-4G | FGL2948N3A6 | PO-88497 | 22 | Installed | 11/25/2025 | 01/07/2026 | 01/12/2026 | 01/16/2026 | 01/16/2026 |   |
| B016 | Switch 2 | C9200L-24P-4G | FGL2902UY6H | PO-88497 | 23 | Installed | 11/25/2025 | 01/07/2026 | 01/12/2026 | 01/16/2026 | 01/16/2026 |   |
| B021 | Edge router 1 | C8200L-1N-4T | FGL2807MW4E | PO-88497 | 24 | Installed | 11/25/2025 | 01/16/2026 | 01/23/2026 | 01/28/2026 | 01/28/2026 |   |
| B021 | Switch 1 | C9200L-24P-4G | FCW2803FNWR | PO-88497 | 25 | Installed | 11/25/2025 | 01/16/2026 | 01/23/2026 | 01/28/2026 | 01/28/2026 |   |
| B021 | 5G gateway | CG522-E | FCW2818ANCA | PO-88497 | 26 | Installed | 11/25/2025 | 01/16/2026 | 01/23/2026 | 01/28/2026 | 01/28/2026 |   |
| B024 | Edge router 1 | C8200L-1N-4T | FGL2842DH1X | PO-88497 | 27 | Installed | 11/18/2025 | 01/09/2026 | 01/13/2026 | 01/16/2026 | 01/16/2026 |   |
| B024 | Edge router 2 | C8200L-1N-4T | FJC2919B4KD | PO-88497 | 28 | Installed | 11/18/2025 | 01/09/2026 | 01/13/2026 | 01/16/2026 | 01/16/2026 |   |
| B024 | Switch 1 | C9200L-48P-4G | FCW2910ZLYY | PO-88497 | 29 | Installed | 11/18/2025 | 01/09/2026 | 01/13/2026 | 01/16/2026 | 01/16/2026 |   |
| B024 | Switch 2 | C9200L-24P-4G | FGL28388JLP | PO-88497 | 30 | RMA | 11/18/2025 |   |   | 01/16/2026 |   | DOA at staging, PSU fault. Replaced under same line. |
| B024 | Switch 2 | C9200L-24P-4G | FJC2935ZB93 | PO-88497 | 30 | Installed | 11/18/2025 | 01/09/2026 | 01/13/2026 | 01/16/2026 | 01/16/2026 | Replacement for RMA unit |
| B026 | Edge router 1 | C8200L-1N-4T | FJC2934CDK3 | PO-88846 | 1 | Installed | 12/24/2025 | 01/19/2026 | 01/23/2026 | 01/27/2026 | 01/27/2026 |   |
| B026 | Edge router 2 | C8200L-1N-4T | FDO2823W5HK | PO-88846 | 2 | Installed | 12/24/2025 | 01/19/2026 | 01/23/2026 | 01/27/2026 | 01/27/2026 |   |
| B026 | Switch 1 | C9200L-48P-4G | FCW2922L5SH | PO-88846 | 3 | Installed | 12/24/2025 | 01/19/2026 | 01/23/2026 | 01/27/2026 | 01/27/2026 |   |
| B026 | Switch 2 | C9200L-24P-4G | FDO2912ZYLB | PO-88846 | 4 | Installed | 12/24/2025 | 01/19/2026 | 01/23/2026 | 01/27/2026 | 01/27/2026 |   |
| B028 | Edge router 1 | C8200L-1N-4T | FJC29268HAL | PO-88846 | 5 | Installed | 12/23/2025 | 01/16/2026 | 01/20/2026 | 01/23/2026 | 01/23/2026 |   |
| B028 | Switch 1 | C9200L-24P-4G | FDO2827U47C | PO-88846 | 6 | Installed | 12/23/2025 | 01/16/2026 | 01/20/2026 | 01/23/2026 | 01/23/2026 |   |
| B035 | Edge router 1 | C8200L-1N-4T | FGL2941JDW7 | PO-88846 | 7 | Installed | 12/16/2025 | 01/23/2026 | 01/30/2026 | 02/04/2026 | 02/04/2026 |   |
| B035 | Edge router 2 | C8200L-1N-4T | FJC28258DH7 | PO-88846 | 8 | Installed | 12/16/2025 | 01/23/2026 | 01/30/2026 | 02/04/2026 | 02/04/2026 |   |
| B035 | Switch 1 | C9200L-48P-4G | FDO2849TATS | PO-88846 | 9 | Installed | 12/16/2025 | 01/23/2026 | 01/30/2026 | 02/04/2026 | 02/04/2026 |   |

… (110 more rows in the original file)

## weekly\_log.csv

[Open the file](inputs/weekly_log.csv) · CSV table, 1 KB

| Week ending | Baseline cutovers to date | Actual cutovers to date | Red | Amber | Green | MPLS still billing after cutover |
|---|---|---|---|---|---|---|
| 12/05/2025 | 2 | 2 | 0 | 3 | 43 | 2 |
| 12/12/2025 | 4 | 4 | 0 | 4 | 40 | 4 |
| 12/19/2025 | 4 | 4 | 1 | 3 | 40 | 4 |
| 12/26/2025 | 4 | 4 | 1 | 3 | 40 | 4 |
| 01/02/2026 | 4 | 4 | 1 | 4 | 39 | 4 |
| 01/09/2026 | 6 | 6 | 1 | 4 | 37 | 5 |
| 01/16/2026 | 8 | 8 | 2 | 4 | 34 | 6 |
| 01/23/2026 | 10 | 9 | 2 | 5 | 32 | 6 |
| 01/30/2026 | 12 | 11 | 2 | 4 | 31 | 8 |
| 02/06/2026 | 14 | 14 | 3 | 4 | 27 | 11 |
| 02/13/2026 | 17 | 16 | 3 | 5 | 24 | 12 |
| 02/20/2026 | 19 | 18 | 4 | 4 | 22 | 12 |
| 02/27/2026 | 21 | 18 | 4 | 5 | 21 | 11 |
| 03/06/2026 | 23 | 19 | 5 | 5 | 19 | 11 |
