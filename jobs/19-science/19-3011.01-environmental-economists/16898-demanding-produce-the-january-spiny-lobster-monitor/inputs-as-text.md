# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-16\_Murray\_FW\_loan\_fund\_question.eml

[Open the file](inputs/2026-01-16_Murray_FW_loan_fund_question.eml) · email, 2 KB

```
From: Tuan Murray <tmurray@zunigapointmarine.org>
To: Juan Jordan <jjordan@zunigapointmarine.org>
Date: Fri, 16 Jan 2026 15:12:08 -0800
Subject: FW: Loan fund question ahead of the Monitor

Juan,

From Deborah Hawkins at the loan fund. She has been a subscriber since the first edition and
her committee leans on us. I told her she would have an answer by Tuesday the 27th. Could whoever
writes the Monitor draft it and I will send it?

Tuan Murray
Subscriber Liaison, Zuniga Point Marine Institute

---------- Forwarded message ----------
From: Deborah Hawkins, Harbor Trades Loan Fund
Date: Fri, Jan 16, 2026 at 11:47 AM
Subject: Loan fund question ahead of the Monitor

Hi Tuan,

Four lobster permit-and-boat purchases go to our committee on Thursday, January 29. Two would fish
Point Loma and La Jolla, one San Clemente Island, one Coronado and Imperial Beach. They are
seven-year loans, so I want the base case right.

We normally start from last season's average price and last season's pounds per boat. Here is what
I am minded to do this time:

  - Price. Everyone on the dock says it is down on last winter, so cut the price assumption by 10%.
  - Catch. By our count from your program numbers, pounds per boat are running about 20% ahead of
    last season. So raise the pounds-per-boat assumption by the same.

They roughly cancel, which would leave our debt coverage where it was. Does that look right to you?
Is this a soft patch in the market, or is something going on with the lobsters?

Could you also send me the landings and catch rate for each area so far this season? I need Coronado
and Imperial Beach in particular, since there is so little to go on down there.

Thanks,
Deborah
```

## 2026-01-19\_Berry\_Port\_tenants\_breakfast.eml

[Open the file](inputs/2026-01-19_Berry_Port_tenants_breakfast.eml) · email, 1 KB

```
From: Ronald Berry <rberry@zunigapointmarine.org>
To: Juan Jordan <jjordan@zunigapointmarine.org>
Cc: Tuan Murray <tmurray@zunigapointmarine.org>, Brandon Anderson <banderson@zunigapointmarine.org>
Date: Mon, 19 Jan 2026 08:26:41 -0800
Subject: Port tenants breakfast, Tues 27 Jan

Juan,

I have ten minutes at the Port tenants' breakfast on the 27th and will open with lobster. The new
Monitor will be on every table. What I have so far:

  "Prices are off about a tenth on last winter, but the catch is holding up. What we have is a
  market problem, not a lobster problem, and markets come back."

That is what I heard on the dock with Michael and it fits with what Tuan tells me subscribers are
saying. Brandon is building me one slide. He will lift a chart straight from the Monitor, so
please point him at the right one.

Ronald

Ronald Berry
Executive Director, Zuniga Point Marine Institute
```

## MRM-07\_how\_the\_lines\_are\_built.docx

[Open the file](inputs/MRM-07_how_the_lines_are_built.docx) · Word document, 37 KB

#### Spiny Lobster Monitor: how the lines are built

Zuniga Point Marine Institute · Market & Resource Monitoring · House note MRM-07, revision 4, August 2023

##### 1. What the Monitor is

The Monitor comes out each January, mid-season. It tells permit holders, buyers, lenders and the Port where the local spiny lobster market and the resource behind it are heading. It covers the boats in the Cooperative Dockside Program, not the whole State fishery.

##### 2. The five lines

Every edition prints five lines, each with this season, last season, the change and a call.

| Line               | Published measure                                                                                                                                                                                                                                                             | Call words                |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| Landings           | Pounds landed, opener to extract date, on tickets in hand at the extract. Compared with the same calendar dates last season.                                                                                                                                                  | Rising / Steady / Falling |
| Price              | Average ex-vessel price: dollars paid divided by pounds sold, all grades and receivers. Printed two ways, season to date and latest four weeks (28 days ending on the extract date), each against the same calendar dates last season. The call follows the four-week figure. | Rising / Steady / Falling |
| Catch rate         | Legal lobsters kept per trap hauled: total kept divided by total traps, all areas, opener to December 31.                                                                                                                                                                     | Rising / Steady / Falling |
| Shorts             | Undersize lobsters released per trap hauled, same basis as catch rate.                                                                                                                                                                                                        | Rising / Steady / Falling |
| Bottom temperature | Mean daily bottom temperature at the Ballast Point mooring, opener to extract date, less the mean for the same dates over 2017-18 to 2023-24.                                                                                                                                 | Warm / Near normal / Cool |

##### 3. Calls

A change of more than 5 percent either way is Rising or Falling. Anything inside that is Steady. For temperature, more than 0.5 °C above the reference is Warm and more than 0.5 °C below is Cool.

The call is the author's statement of what the market or the stock is doing. It normally follows the published measure. If the author has grounds to call it differently, the published measure still prints, on the published basis, and the text says why the call departs from it. Readers have six years of these numbers and some of them have written them into contracts, so we do not change a measure without saying so.

##### 4. Prices

Lines at \$0.00 are lobsters weighed and kept for crew or home use. They count as landings and not as sales. Printed prices are nominal. The long-view chart also shows season-to-date price in 2017-18 dollars, using the ZPMI cost deflator.

##### 5. Areas

The area table prints landings and catch rate for each fishing area to December 31. Tickets do not carry an area. Take it from the logbook through the ticket number. A trip belongs to one area.

##### 6. What we do not do

The Monitor describes direction. It does not set catch limits, forecast a price or give lending or investment advice. Readers do use it for those purposes, so the calls should be worded with that in mind.

## README\_extract\_2026-01-18.txt

[Open the file](inputs/README_extract_2026-01-18.txt) · text, 2 KB

```
ZPMI MARKET & RESOURCE MONITORING
Extract notes for the January 2026 Monitor
Elijah Fuller, data manager            run: Sun Jan 18, 2026, 23:40

1. landing_tickets_2017-2026.csv       30,453 lines
   Every ticket line in the database at run time, 2017-18 opener to Jan 18, 2026.
   One line per grade per ticket.

   ticket_no       receiver ticket number
   rev             0 = as first entered, 1 = amended
   status          F = final    S = superseded by a later rev    V = void, reissued under another number
   season          fishing season
   vessel          boat code
   receiver        receiver code (see reference tables)
   ticket_form     E = electronic   P = paper, keyed here when it reaches us
   landing_date    date landed
   date_received   date the ticket entered the database
   grade           SEL / MED / LGE
   lobsters        count
   pounds          round weight, lb
   price_per_lb    dollars paid. 0.00 = not sold (crew / home)

   Use status F only. S and V are kept for the audit trail.

2. trap_logbook_2017-2025.csv          10,002 trips
   One line per trip. Through Dec 31, 2025. January pages come in with the February batch.
   December pages for V122 and V128 have not been turned in.

   log_no, season, vessel, haul_date
   area            fishing area
   traps_hauled    traps pulled on the trip
   nights_soaked   nights since the gear was last hauled. A few are blank on the page.
   legal_kept      legal lobsters kept, count
   shorts_released undersize lobsters put back, count
   ticket_no       landing ticket for the trip. Blank = nothing landed.

3. ballast_point_bottom_temp_daily.csv
   Daily mean bottom temperature, deg C, from the Ballast Point mooring loggers.
   Short gaps are service outages. See the mooring log.

4. monitor_reference_tables.xlsx
   Seasons and deflator, areas, receivers, grades, boats.

Questions to me, x214.
```

## Spiny\_Lobster\_Monitor\_2025-01.pdf

[Open the file](inputs/Spiny_Lobster_Monitor_2025-01.pdf) · PDF, 213 KB

```
--- page 1 of 3 ---
California Spiny Lobster Monitor
January 2025 · No. 8
Zuniga Point Marine Institute · Market & Resource Monitoring
1
Strong prices, thinner catch
Buyers are paying well. Over the four weeks to January 19 the average price was $24.75 a pound, against $19.65 in
the same weeks last winter. Landings are behind last season and boats are keeping fewer legal lobsters per trap.
Shorts are also down.
The season at a glance
Line
2024-25
2023-24
Change
Call
Landings, lb
200,363
226,551
-11.6%
Falling
Price per lb, latest four weeks
$24.75
$19.65
+26.0%
Rising
Price per lb, season to date
$18.63
$17.63
+5.7%
Catch rate, legal lobsters per trap
0.76
0.83
-8.1%
Falling
Shorts released per trap
1.02
1.23
-16.6%
Falling
Bottom temperature, °C from reference
-0.3
+0.5
-0.8 °C
Near normal
Opener (October 2, 2024) to January 19, 2025, against the same dates in 2023-24. Catch rate and shorts run to December 31. Temperature runs
to December 15. See house note MRM-07.
The market
The price line is called Rising. Weekly prices moved sideways through November at about $18 to $19, then climbed
from mid-December. Season to date the average is $18.63, up 5.7 percent.
Average price by week of season
Landings to January 19, thousand lb
Landings on tickets in hand are 200,363 lb, 11.6 percent below the same point last season. We call them Falling.

--- page 2 of 3 ---
California Spiny Lobster Monitor
January 2025 · No. 8
Zuniga Point Marine Institute · Market & Resource Monitoring
2
The long view: season-to-date price
The resource
Boats kept 0.76 legal lobsters per trap to December 31, down from 0.83. Shorts fell from 1.23 to 1.02 per trap. Both
are called Falling. The shorts figure is the lowest since the Monitor began and is worth watching.
Legal kept and shorts per trap, to December 31
Bottom temperature at Ballast Point

--- page 3 of 3 ---
California Spiny Lobster Monitor
January 2025 · No. 8
Zuniga Point Marine Institute · Market & Resource Monitoring
3
By area, to December 31, 2024
Area
Boats
Landings, lb
Change
Legal per trap
Last season
Oceanside – Carlsbad
12
26,908
+2%
0.66
0.74
Encinitas – Del Mar
11
24,502
-11%
0.63
0.70
La Jolla
15
34,985
-15%
0.74
0.86
Point Loma
18
35,976
-16%
0.62
0.66
Coronado – Imperial Beach
4
12,302
-2%
0.56
0.58
San Clemente Island
5
51,931
-2%
1.44
1.55
All areas
35
186,604
-9%
0.76
0.83
A boat that fished more than one area is counted in each.
What to watch
• Whether the winter price holds through to the close in March.
• Shorts per trap in the February and March logbooks.
• Any storm closure of more than three days. The season closes March 19.
Source: Cooperative Dockside Program tickets and logbooks, extract of January 19, 2025. Contact: Tuan Murray, Subscriber Liaison. Zuniga
Point Marine Institute, Shelter Island, San Diego. The Monitor describes direction. It is not investment or lending advice.
```

## ballast\_point\_bottom\_temp\_daily.csv

[Open the file](inputs/ballast_point_bottom_temp_daily.csv) · CSV table, 73 KB

| date | station | bottom\_temp\_c |
|---|---|---|
| 2017-07-01 | BP-12 | 17.43 |
| 2017-07-02 | BP-12 | 17.27 |
| 2017-07-03 | BP-12 | 17.34 |
| 2017-07-04 | BP-12 | 17.43 |
| 2017-07-05 | BP-12 | 17.48 |
| 2017-07-06 | BP-12 | 17.49 |
| 2017-07-07 | BP-12 | 17.44 |
| 2017-07-08 | BP-12 | 17.46 |
| 2017-07-09 | BP-12 | 17.71 |
| 2017-07-10 | BP-12 | 17.81 |
| 2017-07-11 | BP-12 | 17.72 |
| 2017-07-12 | BP-12 | 17.74 |
| 2017-07-13 | BP-12 | 17.97 |
| 2017-07-14 | BP-12 | 18.09 |
| 2017-07-15 | BP-12 | 18.16 |
| 2017-07-16 | BP-12 | 18.08 |
| 2017-07-17 | BP-12 | 18.11 |
| 2017-07-18 | BP-12 | 18.11 |
| 2017-07-19 | BP-12 | 18.32 |
| 2017-07-20 | BP-12 | 18.6 |
| 2017-07-21 | BP-12 | 18.44 |
| 2017-07-22 | BP-12 | 18.45 |
| 2017-07-23 | BP-12 | 18.3 |
| 2017-07-24 | BP-12 | 18.5 |
| 2017-07-25 | BP-12 | 18.46 |
| 2017-07-26 | BP-12 | 18.25 |
| 2017-07-27 | BP-12 | 18.02 |
| 2017-07-28 | BP-12 | 18.13 |
| 2017-07-29 | BP-12 | 18.27 |
| 2017-07-30 | BP-12 | 18.2 |
| 2017-07-31 | BP-12 | 18.26 |
| 2017-08-01 | BP-12 | 18.1 |
| 2017-08-02 | BP-12 | 18.22 |
| 2017-08-03 | BP-12 | 18.19 |
| 2017-08-04 | BP-12 | 18.31 |
| 2017-08-05 | BP-12 | 18.35 |
| 2017-08-06 | BP-12 | 18.44 |
| 2017-08-07 | BP-12 | 18.62 |
| 2017-08-08 | BP-12 | 18.59 |
| 2017-08-09 | BP-12 | 18.64 |
| 2017-08-10 | BP-12 | 18.75 |
| 2017-08-11 | BP-12 | 18.91 |
| 2017-08-12 | BP-12 | 19.12 |
| 2017-08-13 | BP-12 | 19.15 |
| 2017-08-14 | BP-12 | 19.12 |
| 2017-08-15 | BP-12 | 19.32 |
| 2017-08-16 | BP-12 | 19.09 |
| 2017-08-17 | BP-12 | 19.14 |
| 2017-08-18 | BP-12 | 19.22 |
| 2017-08-19 | BP-12 | 19.13 |
| 2017-08-20 | BP-12 | 19.48 |
| 2017-08-21 | BP-12 | 19.46 |
| 2017-08-22 | BP-12 | 19.75 |
| 2017-08-23 | BP-12 | 19.79 |
| 2017-08-24 | BP-12 | 19.95 |
| 2017-08-25 | BP-12 | 19.95 |
| 2017-08-26 | BP-12 | 19.97 |
| 2017-08-27 | BP-12 | 19.85 |
| 2017-08-28 | BP-12 | 20.02 |

… (3,191 more rows in the original file)

## ballast\_point\_mooring\_log.xlsx

[Open the file](inputs/ballast_point_mooring_log.xlsx) · Excel workbook, 6 KB

**Sheet: Service log**

| Date | Station | Depth (m) | Action | By | Notes |
|---|---|---|---|---|---|
| 2017-06-28 | BP-12 | 12 | Deploy | V. Park | New line, Ballast Point. HOBO-type logger s/n 2207731, 30 min interval |
| 2017-12-11 | BP-12 | 12 | Service | V. Park | Download, battery, scrub |
| 2018-06-20 | BP-12 | 12 | Service | V. Park | Download. Light fouling |
| 2018-12-04 | BP-12 | 12 | Service | A. Foster | Download, new shackle |
| 2019-06-03 | BP-12 | 12 | Fault | V. Park | Logger stopped. Pulled for repair |
| 2019-06-22 | BP-12 | 12 | Redeploy | V. Park | s/n 2207731 back in. Ice-point check +0.02 C |
| 2019-12-09 | BP-12 | 12 | Service | V. Park | Download |
| 2020-08-12 | BP-12 | 12 | Service | A. Foster | Late, boat restrictions. Download ok |
| 2021-02-17 | BP-12 | 12 | Service | A. Foster | Download |
| 2021-09-01 | BP-12 | 12 | Service | V. Park | Download, zincs |
| 2022-04-11 | BP-12 | 12 | Fault | V. Park | Float lost, logger recovered by diver |
| 2022-04-20 | BP-12 | 12 | Redeploy | V. Park | New float. Ice-point check +0.01 C |
| 2022-11-15 | BP-12 | 12 | Service | V. Park | Download |
| 2023-05-24 | BP-12 | 12 | Service | A. Foster | Download, heavy fouling |
| 2023-11-30 | BP-12 | 12 | Service | V. Park | Download |
| 2024-05-16 | BP-12 | 12 | Service | V. Park | Port advises site falls inside new anchorage works from 2025. Need to be off it by year end |
| 2024-07-08 | BP-20 | 20 | Deploy | V. Park | Replacement line 600 m SW of BP-12. s/n 2319054. Ice-point check 0.00 C |
| 2024-10-22 | BP-20 | 20 | Service | V. Park | Download ok |
| 2024-10-22 | BP-12 | 12 | Service | V. Park | Download ok |
| 2024-12-15 | BP-12 | 12 | Recover | V. Park | Final recovery. Station closed |
| 2025-05-06 | BP-20 | 20 | Fault | A. Foster | Battery. Out one week |
| 2025-05-13 | BP-20 | 20 | Redeploy | A. Foster | Ice-point check -0.01 C |
| 2025-10-28 | BP-20 | 20 | Service | V. Park | Download ok |
| 2026-01-18 | BP-20 | 20 | Download | V. Park | Telemetry pull for January Monitor |

## dock\_notes\_2025-26.docx

[Open the file](inputs/dock_notes_2025-26.docx) · Word document, 37 KB

#### Dock notes, 2025-26 season

Michael Luna, Dockside Program. Running notes from the weekly walk: Driscoll's, Tuna Harbor, Oceanside. For internal use.

**Mon Sep 29.** Traps stacked to the rails at Tuna Harbor. Fewer boats than last year, I count eight of ours not gearing up. R03 is off paper and set up on e-tickets for the opener. R08's cooler is empty and the sign is down. R05 and R06 say they will take what R08 used to.

**Fri Oct 3.** Opener Wednesday, flat calm. Everybody hauled by Friday. Good money on deck, usual grumbling about the opening price.

**Fri Oct 10.** Boats working close to their trap limit. Two skippers told me they bought gear off the boats that quit. Bait up again, \$1.10 for mackerel.

**Fri Oct 24.** More of the Point Loma and La Jolla guys making the San Clemente run, some for the first time. Fuel hurts but they say it beats hauling empties at home. One turned back with a hydraulic leak.

**Fri Nov 7.** Letting gear lie longer. "No point hauling it every other night." Weather two days this week.

**Fri Nov 14.** R02 says China took its extra ten points off US seafood on the 10th and he expects to see it in orders. R01 says he will believe it when the phone rings.

**Tue Nov 25.** Quiet week, half the fleet off for Thanksgiving. Nice big animals in the boxes at R06, restaurants like them for the holidays. R04 grumbles that he can't fill an order of selects.

**Fri Dec 5.** Swell from the west, boats tied up two days. Water still feels warm, divers on the Ballast Point job in thin suits.

**Fri Dec 12.** Asked around on price. About where it has been since Halloween.

**Mon Dec 22.** R01: China is soft, phone isn't ringing. This time last year he was turning boats away. R04 the same. Skippers are comparing with last Christmas and not happy.

**Fri Jan 2.** First tickets of the year light. Everyone I talk to says prices are down on last winter, catch about the same per haul. Ronald came down for the walk and heard the same.

**Fri Jan 9.** R02 put a dollar and a half on selects. Two boats down at Coronado sitting out the weekend for swell.

**Fri Jan 16.** R01 and R04 up again this week. Still well short of what they paid last January. Paper tickets from R05, R06 and R07: I picked up one bundle, the rest "after the holidays".

## dockside\_participation\_agreement\_CDP-2.pdf

[Open the file](inputs/dockside_participation_agreement_CDP-2.pdf) · PDF, 51 KB

```
--- page 1 of 2 ---
ZPMI Form CDP-2 (rev. 06/2017)
Page 1
Cooperative Dockside Program
Participation agreement between Zuniga Point Marine Institute ("the Institute") and the permit holder or
receiver named below ("the Participant")
1. Purpose
The Cooperative Dockside Program collects landing tickets and trap logbooks from commercial lobster
boats and their receivers in San Diego County. The Institute uses them to track the fishery and the market
for the benefit of the people who work in it.
2. What the Participant provides
A copy of each landing ticket and one logbook line per trip, with haul date, fishing area, traps hauled,
nights soaked, legal lobsters kept and undersize lobsters released. Receivers provide tickets on paper or
electronically, as suits them. Logbook pages are due by the end of the month after the month fished.
3. What the Institute provides
A free subscription to the January Monitor, a season summary of the Participant's own records on request,
and $150 a season toward record keeping.
4. Ownership
Records remain the property of the Participant. The Institute holds them for the uses in clause 1.
5. Codes
Boats and receivers are held under code numbers. The key is kept by the program coordinator and is not
shared with other staff, agencies or subscribers.
6. Confidentiality
The Institute will not publish, or give to any person outside the Institute, any figure from which the catch,
effort, fishing location or sales of a Participant could reasonably be worked out. This covers figures that
would allow it when read alongside other figures the Institute has published, and figures another
Participant could use in that way with knowledge of his or her own records. It applies to bulletins, letters,
talks and data files alike.
7. Requests from others
Requests for a Participant's records from any agency, lender, insurer or court will be passed to the
Participant. The Institute will not answer them without written consent unless the law requires it.
8. Term and withdrawal
This agreement runs until either side ends it in writing. Records already provided stay in the program and
stay under clause 6 after withdrawal.
9. Breach
If clause 6 is broken the Participant may withdraw all records, including those from past seasons, on seven
days' notice.

--- page 2 of 2 ---
ZPMI Form CDP-2 (rev. 06/2017)
Page 2
Participant (print)
______________________________
Permit / license no.
______________
Signature
______________________________
Date
______________
For the Institute
______________________________
Date
______________
Blank form. Signed copies are held by Michael Luna, Dockside Program.
```

## landing\_tickets\_2017-2026.csv

[Open the file](inputs/landing_tickets_2017-2026.csv) · CSV table, 2.0 MB

| ticket\_no | rev | status | season | vessel | receiver | ticket\_form | landing\_date | date\_received | grade | lobsters | pounds | price\_per\_lb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40001 | 0 | F | 2017-18 | V103 | R03 | P | 2017-10-04 | 2017-10-29 | SEL | 35 | 50.5 | 16.0 |
| 40001 | 0 | F | 2017-18 | V103 | R03 | P | 2017-10-04 | 2017-10-29 | MED | 34 | 68.0 | 14.5 |
| 40001 | 0 | F | 2017-18 | V103 | R03 | P | 2017-10-04 | 2017-10-29 | LGE | 15 | 47.0 | 10.25 |
| 40002 | 0 | F | 2017-18 | V115 | R06 | P | 2017-10-04 | 2017-11-15 | SEL | 24 | 35.2 | 12.5 |
| 40002 | 0 | F | 2017-18 | V115 | R06 | P | 2017-10-04 | 2017-11-15 | MED | 17 | 33.8 | 11.0 |
| 40002 | 0 | F | 2017-18 | V115 | R06 | P | 2017-10-04 | 2017-11-15 | LGE | 14 | 42.3 | 7.5 |
| 40004 | 0 | F | 2017-18 | V121 | R04 | E | 2017-10-04 | 2017-10-04 | SEL | 30 | 43.6 | 16.75 |
| 40004 | 0 | F | 2017-18 | V121 | R04 | E | 2017-10-04 | 2017-10-04 | MED | 11 | 22.9 | 15.5 |
| 40004 | 0 | F | 2017-18 | V121 | R04 | E | 2017-10-04 | 2017-10-04 | LGE | 9 | 27.9 | 10.25 |
| 40006 | 0 | F | 2017-18 | V101 | R04 | E | 2017-10-05 | 2017-10-08 | SEL | 51 | 74.5 | 15.75 |
| 40006 | 0 | F | 2017-18 | V101 | R04 | E | 2017-10-05 | 2017-10-08 | MED | 21 | 42.1 | 15.0 |
| 40006 | 0 | F | 2017-18 | V101 | R04 | E | 2017-10-05 | 2017-10-08 | LGE | 15 | 45.8 | 10.25 |
| 40008 | 0 | F | 2017-18 | V102 | R02 | E | 2017-10-05 | 2017-10-05 | SEL | 106 | 154.2 | 16.0 |
| 40008 | 0 | F | 2017-18 | V102 | R02 | E | 2017-10-05 | 2017-10-05 | MED | 21 | 42.5 | 14.75 |
| 40008 | 0 | F | 2017-18 | V102 | R02 | E | 2017-10-05 | 2017-10-05 | LGE | 19 | 58.9 | 10.5 |
| 40010 | 0 | F | 2017-18 | V104 | R05 | P | 2017-10-05 | 2017-11-22 | SEL | 108 | 159.5 | 12.0 |
| 40010 | 0 | F | 2017-18 | V104 | R05 | P | 2017-10-05 | 2017-11-22 | MED | 41 | 84.0 | 11.25 |
| 40010 | 0 | F | 2017-18 | V104 | R05 | P | 2017-10-05 | 2017-11-22 | LGE | 27 | 83.0 | 7.5 |
| 40012 | 0 | F | 2017-18 | V105 | R03 | P | 2017-10-05 | 2017-11-30 | SEL | 119 | 172.8 | 16.0 |
| 40012 | 0 | F | 2017-18 | V105 | R03 | P | 2017-10-05 | 2017-11-30 | MED | 53 | 108.9 | 14.75 |
| 40012 | 0 | F | 2017-18 | V105 | R03 | P | 2017-10-05 | 2017-11-30 | LGE | 33 | 98.1 | 10.0 |
| 40014 | 0 | F | 2017-18 | V107 | R01 | E | 2017-10-05 | 2017-10-05 | SEL | 71 | 104.3 | 16.5 |
| 40014 | 0 | F | 2017-18 | V107 | R01 | E | 2017-10-05 | 2017-10-05 | MED | 16 | 32.4 | 15.25 |
| 40014 | 0 | F | 2017-18 | V107 | R01 | E | 2017-10-05 | 2017-10-05 | LGE | 9 | 27.5 | 10.25 |
| 40016 | 0 | F | 2017-18 | V108 | R01 | E | 2017-10-05 | 2017-10-06 | SEL | 215 | 317.2 | 17.0 |
| 40016 | 0 | F | 2017-18 | V108 | R01 | E | 2017-10-05 | 2017-10-06 | MED | 126 | 260.8 | 15.0 |
| 40016 | 0 | F | 2017-18 | V108 | R01 | E | 2017-10-05 | 2017-10-06 | LGE | 73 | 222.6 | 10.0 |
| 40018 | 0 | F | 2017-18 | V109 | R04 | E | 2017-10-05 | 2017-10-08 | SEL | 46 | 67.5 | 15.75 |
| 40018 | 0 | F | 2017-18 | V109 | R04 | E | 2017-10-05 | 2017-10-08 | MED | 16 | 32.1 | 15.25 |
| 40018 | 0 | F | 2017-18 | V109 | R04 | E | 2017-10-05 | 2017-10-08 | LGE | 6 | 18.0 | 10.25 |
| 40020 | 0 | F | 2017-18 | V110 | R03 | P | 2017-10-05 | 2017-10-23 | SEL | 54 | 78.4 | 16.5 |
| 40020 | 0 | F | 2017-18 | V110 | R03 | P | 2017-10-05 | 2017-10-23 | MED | 34 | 68.7 | 15.0 |
| 40020 | 0 | F | 2017-18 | V110 | R03 | P | 2017-10-05 | 2017-10-23 | LGE | 21 | 66.4 | 9.5 |
| 40021 | 0 | F | 2017-18 | V111 | R04 | E | 2017-10-05 | 2017-10-06 | SEL | 77 | 113.0 | 16.75 |
| 40021 | 0 | F | 2017-18 | V111 | R04 | E | 2017-10-05 | 2017-10-06 | MED | 24 | 48.8 | 15.0 |
| 40021 | 0 | F | 2017-18 | V111 | R04 | E | 2017-10-05 | 2017-10-06 | LGE | 16 | 49.4 | 10.0 |
| 40022 | 0 | F | 2017-18 | V117 | R01 | E | 2017-10-05 | 2017-10-05 | SEL | 37 | 54.2 | 16.75 |
| 40022 | 0 | F | 2017-18 | V117 | R01 | E | 2017-10-05 | 2017-10-05 | MED | 18 | 37.0 | 15.25 |
| 40022 | 0 | F | 2017-18 | V117 | R01 | E | 2017-10-05 | 2017-10-05 | LGE | 9 | 28.6 | 10.25 |
| 40024 | 0 | F | 2017-18 | V123 | R01 | E | 2017-10-05 | 2017-10-09 | SEL | 117 | 174.9 | 16.0 |
| 40024 | 0 | F | 2017-18 | V123 | R01 | E | 2017-10-05 | 2017-10-09 | MED | 36 | 72.8 | 14.75 |
| 40024 | 0 | F | 2017-18 | V123 | R01 | E | 2017-10-05 | 2017-10-09 | LGE | 35 | 105.0 | 10.0 |
| 40025 | 0 | F | 2017-18 | V126 | R02 | E | 2017-10-05 | 2017-10-08 | SEL | 90 | 130.3 | 17.25 |
| 40025 | 0 | F | 2017-18 | V126 | R02 | E | 2017-10-05 | 2017-10-08 | MED | 34 | 68.3 | 15.0 |
| 40025 | 0 | F | 2017-18 | V126 | R02 | E | 2017-10-05 | 2017-10-08 | LGE | 23 | 70.6 | 10.0 |
| 40027 | 0 | F | 2017-18 | V132 | R03 | P | 2017-10-05 | 2017-10-29 | SEL | 70 | 101.0 | 16.5 |
| 40027 | 0 | F | 2017-18 | V132 | R03 | P | 2017-10-05 | 2017-10-29 | MED | 27 | 56.1 | 15.0 |
| 40027 | 0 | F | 2017-18 | V132 | R03 | P | 2017-10-05 | 2017-10-29 | LGE | 25 | 74.8 | 9.75 |
| 40029 | 0 | F | 2017-18 | V136 | R03 | P | 2017-10-05 | 2017-12-06 | SEL | 117 | 169.3 | 16.25 |
| 40029 | 0 | F | 2017-18 | V136 | R03 | P | 2017-10-05 | 2017-12-06 | MED | 47 | 96.1 | 15.0 |
| 40029 | 0 | F | 2017-18 | V136 | R03 | P | 2017-10-05 | 2017-12-06 | LGE | 38 | 117.1 | 10.0 |
| 40031 | 0 | F | 2017-18 | V137 | R01 | E | 2017-10-05 | 2017-10-06 | SEL | 73 | 102.7 | 16.25 |
| 40031 | 0 | F | 2017-18 | V137 | R01 | E | 2017-10-05 | 2017-10-06 | MED | 37 | 74.8 | 15.0 |
| 40031 | 0 | F | 2017-18 | V137 | R01 | E | 2017-10-05 | 2017-10-06 | LGE | 26 | 80.8 | 10.25 |
| 40032 | 0 | F | 2017-18 | V138 | R02 | E | 2017-10-05 | 2017-10-05 | SEL | 100 | 143.5 | 16.25 |
| 40032 | 0 | F | 2017-18 | V138 | R02 | E | 2017-10-05 | 2017-10-05 | MED | 31 | 62.9 | 14.75 |
| 40032 | 0 | F | 2017-18 | V138 | R02 | E | 2017-10-05 | 2017-10-05 | LGE | 30 | 89.8 | 10.0 |
| 40034 | 0 | F | 2017-18 | V103 | R06 | P | 2017-10-06 | 2017-10-15 | SEL | 139 | 208.9 | 11.75 |
| 40034 | 0 | F | 2017-18 | V103 | R06 | P | 2017-10-06 | 2017-10-15 | MED | 50 | 100.6 | 11.0 |

… (30,394 more rows in the original file)

## monitor\_reference\_tables.xlsx

[Open the file](inputs/monitor_reference_tables.xlsx) · Excel workbook, 10 KB

**Sheet: Seasons**

| Season | Commercial opener | Season close | ZPMI cost deflator (2017-18 = 100) | Remarks |
|---|---|---|---|---|
| 2017-18 | 2017-10-04 | 2018-03-21 | 100 |   |
| 2018-19 | 2018-10-03 | 2019-03-20 | 102.6 |   |
| 2019-20 | 2019-10-02 | 2020-03-18 | 105.1 | Export orders stopped in the last week of January 2020 |
| 2020-21 | 2020-10-07 | 2021-03-17 | 106.4 |   |
| 2021-22 | 2021-10-06 | 2022-03-16 | 111.9 |   |
| 2022-23 | 2022-10-05 | 2023-03-22 | 120.8 |   |
| 2023-24 | 2023-10-04 | 2024-03-20 | 125.6 |   |
| 2024-25 | 2024-10-02 | 2025-03-19 | 129.1 |   |
| 2025-26 | 2025-10-01 | 2026-03-18 | 132.7 | Season open at extract |

**Sheet: Areas**

| Grounds share = hard bottom inside 40 m open to commercial traps, from the 2021 habitat layer. Excludes closed areas. |   |   |   |
|---|---|---|---|
| Area code | Name | Share of trap grounds | Typical run from Shelter Island |
| N1 | Oceanside – Carlsbad | 0.14 | 2.5 to 3 h, or from Oceanside Harbor |
| N2 | Encinitas – Del Mar | 0.12 | 2 h |
| C1 | La Jolla | 0.16 | 1 h |
| C2 | Point Loma | 0.28 | under 1 h |
| S1 | Coronado – Imperial Beach | 0.08 | under 1 h |
| SC | San Clemente Island | 0.22 | 5 to 7 h; overnight trips |

**Sheet: Receivers**

| Receiver | Trade | Ticket form | Electronic from | Remarks |
|---|---|---|---|---|
| R01 | Live export | E | Since 2016 |   |
| R02 | Live export | E | Since 2016 |   |
| R03 | Live export | E | Oct 1, 2025 | Paper tickets through the 2024-25 season |
| R04 | Live export | E | Since 2017 |   |
| R05 | Local / restaurant | P |   |   |
| R06 | Local / restaurant | P |   |   |
| R07 | Local / retail | P |   |   |
| R08 | Local / retail | P |   | Stopped buying lobster; closed April 2025 |

**Sheet: Grades**

| Grade | Name | Weight range (lb) |
|---|---|---|
| SEL | Select | legal size to 1.75 |
| MED | Medium | 1.75 to 2.5 |
| LGE | Large | over 2.5 |

**Sheet: Boats**

| Cooperating boats. Codes only; the name key is held by the program coordinator. |   |   |   |   |
|---|---|---|---|---|
| Boat code | First season in program | Home area at enrolment | Withdrawn | Reason given |
| V101 | 2017-18 | C2 | 2025-07-21 | Permit sold |
| V102 | 2017-18 | C2 |   |   |
| V103 | 2017-18 | C2 |   |   |
| V104 | 2017-18 | S1 |   |   |
| V105 | 2017-18 | C1 |   |   |
| V106 | 2017-18 | S1 |   |   |
| V107 | 2017-18 | N2 |   |   |
| V108 | 2017-18 | SC |   |   |
| V109 | 2017-18 | N2 |   |   |
| V110 | 2017-18 | C2 |   |   |
| V111 | 2017-18 | N1 | 2025-09-04 | Owner retired |
| V113 | 2017-18 | N1 |   |   |
| V114 | 2017-18 | N1 |   |   |
| V115 | 2017-18 | S1 | 2025-09-08 | Not fishing 2025-26 |
| V116 | 2018-19 | C1 |   |   |
| V117 | 2017-18 | N2 | 2025-07-10 | Permit sold |
| V119 | 2020-21 | SC |   |   |
| V121 | 2017-18 | C2 |   |   |
| V122 | 2017-18 | SC |   |   |
| V123 | 2017-18 | C2 |   |   |
| V124 | 2017-18 | SC |   |   |
| V125 | 2017-18 | C1 | 2025-07-18 | Boat laid up |
| V126 | 2017-18 | C1 | 2025-08-19 | Permit sold |
| V127 | 2017-18 | SC |   |   |
| V128 | 2017-18 | C2 |   |   |
| V129 | 2019-20 | C2 |   |   |
| V130 | 2017-18 | C1 |   |   |
| V131 | 2017-18 | N2 |   |   |
| V132 | 2017-18 | N1 |   |   |
| V133 | 2017-18 | S1 | 2025-07-26 | Moved to crab |
| V134 | 2017-18 | N1 |   |   |
| V135 | 2017-18 | C2 | 2025-09-01 | Not fishing 2025-26 |
| V136 | 2017-18 | N2 |   |   |
| V137 | 2017-18 | N1 |   |   |
| V138 | 2017-18 | C1 |   |   |

## trap\_logbook\_2017-2025.csv

[Open the file](inputs/trap_logbook_2017-2025.csv) · CSV table, 509 KB

| log\_no | season | vessel | haul\_date | area | traps\_hauled | nights\_soaked | legal\_kept | shorts\_released | ticket\_no |
|---|---|---|---|---|---|---|---|---|---|
| 7001 | 2017-18 | V103 | 2017-10-04 | C2 | 180 | 1 | 84 | 250 | 40001 |
| 7002 | 2017-18 | V115 | 2017-10-04 | S1 | 170 | 1 | 55 | 201 | 40002 |
| 7003 | 2017-18 | V121 | 2017-10-04 | C2 | 115 | 1 | 50 | 151 | 40004 |
| 7004 | 2017-18 | V101 | 2017-10-05 | C2 | 185 | 2 | 87 | 188 | 40006 |
| 7005 | 2017-18 | V102 | 2017-10-05 | C2 | 150 | 2 | 146 | 200 | 40008 |
| 7006 | 2017-18 | V104 | 2017-10-05 | S1 | 260 | 2 | 176 | 218 | 40010 |
| 7007 | 2017-18 | V105 | 2017-10-05 | C1 | 110 | 2 | 205 | 254 | 40012 |
| 7008 | 2017-18 | V107 | 2017-10-05 | N2 | 115 | 2 | 96 | 198 | 40014 |
| 7009 | 2017-18 | V108 | 2017-10-05 | SC | 155 | 2 | 414 | 202 | 40016 |
| 7010 | 2017-18 | V109 | 2017-10-05 | N2 | 140 | 2 | 68 | 259 | 40018 |
| 7011 | 2017-18 | V110 | 2017-10-05 | C2 | 155 | 2 | 109 | 155 | 40020 |
| 7012 | 2017-18 | V111 | 2017-10-05 | N1 | 200 | 2 | 117 | 316 | 40021 |
| 7013 | 2017-18 | V117 | 2017-10-05 | N2 | 120 | 2 | 64 | 145 | 40022 |
| 7014 | 2017-18 | V123 | 2017-10-05 | C2 | 215 | 2 | 188 | 406 | 40024 |
| 7015 | 2017-18 | V126 | 2017-10-05 | C1 | 165 | 2 | 147 | 268 | 40025 |
| 7016 | 2017-18 | V132 | 2017-10-05 | N2 | 155 | 2 | 122 | 233 | 40027 |
| 7017 | 2017-18 | V136 | 2017-10-05 | C2 | 215 | 2 | 202 | 433 | 40029 |
| 7018 | 2017-18 | V137 | 2017-10-05 | N1 | 170 | 2 | 136 | 383 | 40031 |
| 7019 | 2017-18 | V138 | 2017-10-05 | C1 | 140 | 2 | 161 | 228 | 40032 |
| 7020 | 2017-18 | V103 | 2017-10-06 | C2 | 190 | 2 | 220 | 235 | 40034 |
| 7021 | 2017-18 | V106 | 2017-10-06 | S1 | 170 | 3 | 206 | 189 | 40036 |
| 7022 | 2017-18 | V113 | 2017-10-06 | N1 | 85 | 3 | 87 | 174 | 40038 |
| 7023 | 2017-18 | V114 | 2017-10-06 | N1 | 130 | 3 | 138 | 240 | 40039 |
| 7024 | 2017-18 | V122 | 2017-10-06 | SC | 185 | 3 | 402 | 145 | 40040 |
| 7025 | 2017-18 | V123 | 2017-10-06 | C2 | 160 | 1 | 46 | 229 | 40041 |
| 7026 | 2017-18 | V125 | 2017-10-06 | C1 | 210 | 3 | 201 | 417 | 40042 |
| 7027 | 2017-18 | V127 | 2017-10-06 | SC | 250 | 3 | 404 | 226 | 40043 |
| 7028 | 2017-18 | V133 | 2017-10-06 | S1 | 155 | 3 | 169 | 180 | 40045 |
| 7029 | 2017-18 | V134 | 2017-10-06 | N1 | 155 | 3 | 143 | 160 | 40046 |
| 7030 | 2017-18 | V135 | 2017-10-06 | C2 | 190 | 3 | 173 | 343 | 40047 |
| 7031 | 2017-18 | V102 | 2017-10-07 | C2 | 115 | 2 | 77 | 156 | 40048 |
| 7032 | 2017-18 | V105 | 2017-10-07 | C1 | 105 | 2 | 225 | 242 | 40050 |
| 7033 | 2017-18 | V111 | 2017-10-07 | N1 | 175 | 2 | 132 | 245 | 40051 |
| 7034 | 2017-18 | V115 | 2017-10-07 | S1 | 135 | 3 | 72 | 129 | 40052 |
| 7035 | 2017-18 | V117 | 2017-10-07 | N2 | 140 | 2 | 68 | 178 | 40054 |
| 7036 | 2017-18 | V130 | 2017-10-07 | C1 | 135 | 4 | 178 | 339 | 40055 |
| 7037 | 2017-18 | V131 | 2017-10-07 | N2 | 155 | 4 | 254 | 324 | 40057 |
| 7038 | 2017-18 | V135 | 2017-10-07 | C2 | 235 | 1 | 89 | 209 | 40059 |
| 7039 | 2017-18 | V137 | 2017-10-07 | N1 | 165 | 2 | 158 | 302 | 40061 |
| 7040 | 2017-18 | V138 | 2017-10-07 | C1 | 200 | 2 | 219 | 342 | 40062 |
| 7041 | 2017-18 | V101 | 2017-10-08 | C2 | 190 | 3 | 151 | 193 | 40064 |
| 7042 | 2017-18 | V103 | 2017-10-08 | N2 | 150 | 2 | 140 | 292 | 40066 |
| 7043 | 2017-18 | V107 | 2017-10-08 | N2 | 120 | 3 | 103 | 307 | 40067 |
| 7044 | 2017-18 | V110 | 2017-10-08 | N1 | 160 | 3 | 162 | 260 | 40068 |
| 7045 | 2017-18 | V114 | 2017-10-08 | N1 | 110 | 2 | 65 | 149 | 40070 |
| 7046 | 2017-18 | V124 | 2017-10-08 | SC | 190 | 5 | 288 | 124 | 40071 |
| 7047 | 2017-18 | V125 | 2017-10-08 | C1 | 220 | 2 | 166 | 294 | 40073 |
| 7048 | 2017-18 | V128 | 2017-10-08 | C2 | 160 | 5 | 126 | 320 | 40074 |
| 7049 | 2017-18 | V134 | 2017-10-08 | N1 | 140 | 2 | 101 | 167 | 40075 |
| 7050 | 2017-18 | V136 | 2017-10-08 | C2 | 160 | 3 | 191 | 294 | 40076 |
| 7051 | 2017-18 | V102 | 2017-10-09 | C2 | 145 | 2 | 104 | 164 | 40077 |
| 7052 | 2017-18 | V107 | 2017-10-09 | C1 | 135 | 1 | 89 | 142 | 40079 |
| 7053 | 2017-18 | V111 | 2017-10-09 | N1 | 185 | 2 | 129 | 220 | 40081 |
| 7054 | 2017-18 | V113 | 2017-10-09 | N1 | 100 | 3 | 100 | 207 | 40082 |
| 7055 | 2017-18 | V117 | 2017-10-09 | N2 | 145 | 2 | 63 | 211 | 40084 |
| 7056 | 2017-18 | V125 | 2017-10-09 | C1 | 155 | 1 | 100 | 163 | 40085 |
| 7057 | 2017-18 | V127 | 2017-10-09 | SC | 220 | 3 | 449 | 172 | 40087 |
| 7058 | 2017-18 | V134 | 2017-10-09 | N1 | 140 | 1 | 44 | 189 | 40088 |
| 7059 | 2017-18 | V138 | 2017-10-09 | C1 | 180 | 2 | 175 | 419 | 40090 |

… (9,943 more rows in the original file)
