# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-2417\_reporting\_workbook.xlsx

[Open the file](output/NET-2417_reporting_workbook.xlsx) · Excel workbook, 161 KB

**Sheet: Start**

| NET-2417 Branch WAN Refresh: reporting workbook |   |   |
|---|---|---|
| Yellow means you type or paste there. Everything else calculates. |   |   |
|   | Report date (a Friday) | 2026-03-13 |
|   | Checks | All OK |
| Every Friday |   |   |
| 1 | Save a new copy | Save last week's file under the new date. Keep the old one. |
| 2 | Change the report date | Type this Friday's date in the yellow cell above. |
| 3 | Paste the three exports | First clear the old rows: on Carrier\_Orders, Equipment and Change\_Tickets, click the gray corner above row 1 to select the whole tab and press the Delete key. Then open each CSV in Excel, press Ctrl+A and Ctrl+C, click cell A1 on its tab and paste. |
| 4 | Type the comments | On Comments, type in this week's column until no yellow cells are left: what is holding the site, and the next date that matters. 90 characters at most. |
| 5 | Look at Checks | Every line should read OK. A line that reads FIX says what to do. |
| 6 | Lock the log row | On Weekly\_Log, select the six yellow numbers for this week. Press Ctrl+C, then Ctrl+Shift+V (paste values) on the same cells. Do this last. It stops next week's exports from changing this week's row. |
| 7 | Send the report | On Report, use File &gt; Save As &gt; PDF, or print. It is set to one letter page, landscape. |
|   | Go to this week's comment column | Go to this week's log row |
| Tabs |   |   |
|   | Report | The one-page weekly report. |
|   | Comments | Comments by site and week. Older weeks stay as a record. |
|   | Tracker | All 48 sites: milestones, stage, forecast, days late, status, waiting on. |
|   | Weekly\_Log | One row per week, never restated. |
|   | Carrier\_Orders, Equipment, Change\_Tickets | The three exports, as pasted. Room for 5,000 rows each. |
|   | Sites | Site list. Edit only when a Not before date, field lead or note changes. |
|   | Checks | Tests on the pasted data, and a short list of items to chase. |
|   | Calc, Chart\_Data, Rules | The working, and the Rev 3 settings behind it. |

**Sheet: Report**

| NET-2417 Branch WAN Refresh: weekly report |   |   |   |   |   |   |   |   |   |   |   | Report date: Friday, March 13, 2026 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cut over vs. baseline to date |   |   | Cut over vs. all sites |   |   | Red |   | Amber |   | Green |   | Forecast finish vs. baseline finish |   |
| 21 of 26 |   |   | 21 of 48 |   |   | 6 |   | 5 |   | 16 |   | June 25, 2026 |   |
| 5 behind baseline |   |   | 44% of project |   |   | +1 from 3/6 |   | no change from 3/6 |   | -3 from 3/6 |   | Baseline June 2, 2026, 23 days late |   |
| By wave |   |   |   |   |   |   |   |   |   |   |   | Cumulative cutovers by week, all sites (March 13: baseline 26, actual 21) |   |
| Wave | Sites | Baseline to date | Cut over | Ready | In progress | Not started | Red | Amber | Green | Last baseline | Last forecast |   |   |
| 1 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 2025-12-11 | 2025-12-11 |   |   |
| 2 | 8 | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 2026-01-29 | 2026-02-03 |   |   |
| 3 | 9 | 9 | 7 | 1 | 1 | 0 | 1 | 1 | 0 | 2026-02-26 | 2026-04-17 |   |   |
| 4 | 9 | 5 | 2 | 3 | 4 | 0 | 2 | 0 | 5 | 2026-03-26 | 2026-03-27 |   |   |
| 5 | 9 | 0 | 0 | 0 | 9 | 0 | 1 | 2 | 6 | 2026-04-30 | 2026-05-22 |   |   |
| 6 | 9 | 0 | 0 | 0 | 7 | 2 | 2 | 2 | 5 | 2026-06-02 | 2026-06-25 |   |   |
| Total | 48 | 26 | 21 | 4 | 21 | 2 | 6 | 5 | 16 | 2026-06-02 | 2026-06-25 |   |   |
| Red and amber sites (6 red, 5 amber) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Status | Site |   |   | Wave | Field lead |   | Baseline | Forecast | Days late | Waiting on |   | Comment |   |
| Red | B033 Longview |   |   | 3 | Scott Goldberg |   | 2026-02-17 | 2026-04-17 | 59 | Primary accepted |   | Railroad crossing permit open, approval expected late March. Circuit due April 3. | R |
| Red | B052 Pecos |   |   | 5 | Gabriel Lewis |   | 2026-04-15 | 2026-05-22 | 37 | Primary accepted |   | 1.4 mi of new aerial fiber, pole make-ready not finished. Circuit due May 8. | R |
| Red | B070 El Dorado |   |   | 6 | Scott Goldberg |   | 2026-05-28 | 2026-06-25 | 28 | Primary ordered |   | Not ordered: building entry agreement unsigned. Circuit due June 11 if ordered now. | R |
| Red | B047 Dallas RDC |   |   | 4 | Earl Mejia |   | 2026-03-03 | 2026-03-27 | 24 | Equipment on site |   | 3 of 4 access switches backordered, due March 20. Cutover change raised on delivery. | R |
| Red | B071 Ponca City |   |   | 6 | Gabriel Lewis |   | 2026-06-02 | 2026-06-25 | 23 | Primary ordered |   | Not ordered: two quotes in, carrier not picked. Circuit due June 11 if ordered now. | R |
| Red | B044 Shreveport |   |   | 4 | Scott Goldberg |   | 2026-03-10 | 2026-03-24 | 14 | Change approved |   | March 10 cutover backed out, suspect carrier optic. Retry March 24, not yet approved. | R |
| Amber | B030 Bryan |   |   | 3 | Earl Mejia |   | 2026-02-26 | 2026-03-18 | 20 | Cutover |   | Circuit late: fiber swapped for fixed wireless, accepted March 9. Cutover March 18. | R |
| Amber | B062 Elk City |   |   | 6 | Gabriel Lewis |   | 2026-05-20 | 2026-06-09 | 20 | Primary accepted |   | Branch moves yards first week of June, no cutover before June 9. Circuit due May 12. | R |
| Amber | B058 Lubbock |   |   | 5 | Gabriel Lewis |   | 2026-04-09 | 2026-04-24 | 15 | Primary accepted |   | City street-cut moratorium through March 31 delayed the circuit. Now due April 10. | R |
| Amber | B065 Mobile |   |   | 6 | Scott Goldberg |   | 2026-05-12 | 2026-05-27 | 15 | Primary accepted |   | Carrier still in engineering, no due date yet. Site survey rescheduled to March 19. | R |
| Amber | B053 Big Spring |   |   | 5 | Gabriel Lewis |   | 2026-04-14 | 2026-04-14 | 0 | Primary accepted |   | Fiber count short at carrier office. Carrier to confirm March 31 date by March 20. | R |
|   | Next 14 days |   |   |   | Approved cutovers |   |   |   |   | March 14 to March 27 |   | MPLS still billing after cutover | T |
| Date | Site |   |   | Wave | Field lead |   |   |   |   | Still open |   | 11 sites, \$8,311.45 a month in total. More than 45 days past cutover: | H |
| 2026-03-17 | B042 Belle Chasse |   |   | 4 | Scott Goldberg |   |   |   |   | None |   | B012 Channelview RDC, 92 days, \$1,577.25 a month | L |
| 2026-03-18 | B030 Bryan |   |   | 3 | Earl Mejia |   |   |   |   | None |   | B016 Port Arthur, 50 days, \$855.52 a month | L |
| 2026-03-19 | B039 Houma |   |   | 4 | Scott Goldberg |   |   |   |   | Backup |   |   | L |
| 2026-03-24 | B045 Monroe |   |   | 4 | Scott Goldberg |   |   |   |   | Equipment |   |   | L |
| Source: carrier order, equipment and change ticket exports, close of business March 13, 2026. Definitions: Reporting Rules Rev 3. Red: over 21 days late, or backed out with no later change approved. Amber: 8 to 21 days late, or primary circuit not accepted and in jeopardy. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Comments**

| Comments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week of March 13: 11 red and amber sites, 11 with a comment. Type in the yellow cells of this week's column, 90 characters at most. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Comment by report week |   |   |   |   |   |   |   |   |   |
| Site | Status | Days late | Waiting on | Forecast | Notes from the exports | 2026-03-13 | 2026-03-20 | 2026-03-27 | 2026-04-03 | 2026-04-10 | 2026-04-17 | 2026-04-24 | 2026-05-01 | 2026-05-08 | 2026-05-15 |
| B033 Longview | Red | 59 | Primary accepted | 2026-04-17 | Carrier: Railroad crossing permit. Approval expected late Mar, new FOC 4/3. | Railroad crossing permit open, approval expected late March. Circuit due April 3. |   |   |   |   |   |   |   |   |   |
| B030 Bryan | Amber | 20 | Cutover | 2026-03-18 | Carrier: Tested 98/97 Mbps, 9 ms to Houston. | Circuit late: fiber swapped for fixed wireless, accepted March 9. Cutover March 18. |   |   |   |   |   |   |   |   |   |
| B047 Dallas RDC | Red | 24 | Equipment on site | 2026-03-27 | Equipment: Backordered at distributor, ETA 3/20  \|  Site: 24x7 site. Cut whole building in one window. | 3 of 4 access switches backordered, due March 20. Cutover change raised on delivery. |   |   |   |   |   |   |   |   |   |
| B044 Shreveport | Red | 14 | Change approved | 2026-03-24 | Back-out: Backed out 22:15. BGP to primary carrier flapping, bad optic suspected on carrier NID. | March 10 cutover backed out, suspect carrier optic. Retry March 24, not yet approved. |   |   |   |   |   |   |   |   |   |
| B048 Fort Worth | Green |   | Cutover | 2026-03-13 |   |   |   |   |   |   |   |   |   |   |   |
| B042 Belle Chasse | Green |   | Cutover | 2026-03-17 |   |   |   |   |   |   |   |   |   |   |   |
| B039 Houma | Green |   | Cutover | 2026-03-19 |   |   |   |   |   |   |   |   |   |   |   |
| B045 Monroe | Green |   | Equipment on site | 2026-03-24 |   |   |   |   |   |   |   |   |   |   |   |
| B049 Waco | Green |   | Primary accepted | 2026-03-26 |   |   |   |   |   |   |   |   |   |   |   |
| B050 Odessa RDC | Green |   | Equipment on site | 2026-04-07 |   |   |   |   |   |   |   |   |   |   |   |
| B051 Midland | Green |   | Primary accepted | 2026-04-08 |   |   |   |   |   |   |   |   |   |   |   |
| B058 Lubbock | Amber | 15 | Primary accepted | 2026-04-24 | Carrier: Carrier moved date, city street-cut moratorium through 3/31. | City street-cut moratorium through March 31 delayed the circuit. Now due April 10. |   |   |   |   |   |   |   |   |   |
| B053 Big Spring | Amber | 0 | Primary accepted | 2026-04-14 | Carrier: Fiber count short at CO. Carrier holding 3/31, will confirm by 3/20. | Fiber count short at carrier office. Carrier to confirm March 31 date by March 20. |   |   |   |   |   |   |   |   |   |
| B052 Pecos | Red | 37 | Primary accepted | 2026-05-22 | Carrier: 1.4 mi of new aerial. Pole make-ready not finished. | 1.4 mi of new aerial fiber, pole make-ready not finished. Circuit due May 8. |   |   |   |   |   |   |   |   |   |
| B055 Hobbs | Green |   | Primary accepted | 2026-04-21 |   |   |   |   |   |   |   |   |   |   |   |
| B056 Carlsbad | Green |   | Primary accepted | 2026-04-22 |   |   |   |   |   |   |   |   |   |   |   |
| B057 Farmington | Green |   | Primary accepted | 2026-05-04 |   |   |   |   |   |   |   |   |   |   |   |
| B059 Borger | Green |   | Primary accepted | 2026-05-07 |   |   |   |   |   |   |   |   |   |   |   |
| B060 Oklahoma City | Green |   | Primary accepted | 2026-05-05 |   |   |   |   |   |   |   |   |   |   |   |
| B061 Tulsa | Green |   | Primary accepted | 2026-05-07 |   |   |   |   |   |   |   |   |   |   |   |
| B065 Mobile | Amber | 15 | Primary accepted | 2026-05-27 | Carrier: Survey rescheduled to 3/19. | Carrier still in engineering, no due date yet. Site survey rescheduled to March 19. |   |   |   |   |   |   |   |   |   |
| B066 Pascagoula | Green |   | Primary accepted | 2026-05-18 |   |   |   |   |   |   |   |   |   |   |   |
| B068 Laurel | Green |   | Primary accepted | 2026-05-19 |   |   |   |   |   |   |   |   |   |   |   |
| B062 Elk City | Amber | 20 | Primary accepted | 2026-06-09 | Carrier: New address, Hwy 6 yard. Conduit by builder.  \|  Site: Branch moves to new yard on Hwy 6 first week of June. No cutover at old address. | Branch moves yards first week of June, no cutover before June 9. Circuit due May 12. |   |   |   |   |   |   |   |   |   |
| B064 Ardmore | Green |   | Primary accepted | 2026-05-26 |   |   |   |   |   |   |   |   |   |   |   |
| B070 El Dorado | Red | 28 | Primary ordered | 2026-06-25 | Carrier: Waiting on signed building entry agreement. | Not ordered: building entry agreement unsigned. Circuit due June 11 if ordered now. |   |   |   |   |   |   |   |   |   |
| B071 Ponca City | Red | 23 | Primary ordered | 2026-06-25 | Carrier: Two quotes in, carrier not picked. | Not ordered: two quotes in, carrier not picked. Circuit due June 11 if ordered now. |   |   |   |   |   |   |   |   |   |
| B003 Pasadena |   |   | None | 2025-12-02 |   |   |   |   |   |   |   |   |   |   |   |
| B007 Stafford |   |   | None | 2025-12-04 |   |   |   |   |   |   |   |   |   |   |   |
| B019 Conroe |   |   | None | 2025-12-09 |   |   |   |   |   |   |   |   |   |   |   |
| B012 Channelview RDC |   |   | MPLS disconnected | 2025-12-11 |   |   |   |   |   |   |   |   |   |   |   |
| B002 Houston Northwest |   |   | None | 2026-01-06 |   |   |   |   |   |   |   |   |   |   |   |
| B005 Baytown |   |   | None | 2026-01-08 |   |   |   |   |   |   |   |   |   |   |   |
| B009 Texas City |   |   | None | 2026-01-14 |   |   |   |   |   |   |   |   |   |   |   |
| B011 Freeport |   |   | Backup accepted | 2026-01-15 |   |   |   |   |   |   |   |   |   |   |   |
| B014 Beaumont |   |   | MPLS disconnected | 2026-01-28 |   |   |   |   |   |   |   |   |   |   |   |
| B016 Port Arthur |   |   | MPLS disconnected | 2026-01-22 |   |   |   |   |   |   |   |   |   |   |   |
| B021 Victoria |   |   | None | 2026-02-03 |   |   |   |   |   |   |   |   |   |   |   |
| B024 Corpus Christi |   |   | None | 2026-01-29 |   |   |   |   |   |   |   |   |   |   |   |
| B026 San Antonio |   |   | None | 2026-02-03 |   |   |   |   |   |   |   |   |   |   |   |
| B028 Pflugerville |   |   | MPLS disconnected | 2026-02-05 |   |   |   |   |   |   |   |   |   |   |   |
| B035 Sulphur |   |   | MPLS disconnected | 2026-02-10 |   |   |   |   |   |   |   |   |   |   |   |
| B036 Lake Charles |   |   | Backup accepted | 2026-02-17 |   |   |   |   |   |   |   |   |   |   |   |
| B038 Lafayette |   |   | MPLS disconnected | 2026-02-12 |   |   |   |   |   |   |   |   |   |   |   |
| B031 Tyler |   |   | MPLS disconnected | 2026-02-19 |   |   |   |   |   |   |   |   |   |   |   |
| B027 Pleasanton |   |   | MPLS disconnected | 2026-03-10 |   |   |   |   |   |   |   |   |   |   |   |
| B040 Port Allen |   |   | MPLS disconnected | 2026-03-05 |   |   |   |   |   |   |   |   |   |   |   |
| B041 Gonzales |   |   | Backup accepted | 2026-03-11 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tracker**

| Site tracker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report date March 13, 2026. A date means the milestone is met. Status color applies only to sites not yet cut over. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Milestones |   |   |   |   |   |   |   |   |
| Site | Branch | State | Wave | Field lead | Baseline cutover | Not before | Primary ordered | Primary accepted | Equipment on site | Change approved | Cut over | Backup accepted | MPLS disconnected | Stage | Forecast cutover |
| B003 | Pasadena | TX | 1 | Earl Mejia | 2025-12-02 |   | 2025-09-18 | 2025-11-17 | 2025-11-26 | Yes | 2025-12-02 | 2025-11-18 | 2026-01-09 | Closed | 2025-12-02 |
| B007 | Stafford | TX | 1 | Earl Mejia | 2025-12-04 |   | 2025-09-15 | 2025-11-19 | 2025-11-26 | Yes | 2025-12-04 | 2025-11-11 | 2026-01-12 | Closed | 2025-12-04 |
| B019 | Conroe | TX | 1 | Earl Mejia | 2025-12-09 |   | 2025-09-19 | 2025-11-17 | 2025-12-02 | Yes | 2025-12-09 | 2025-11-10 | 2026-01-19 | Closed | 2025-12-09 |
| B012 | Channelview RDC | TX | 1 | Earl Mejia | 2025-12-11 |   | 2025-09-15 | 2025-11-24 | 2025-12-01 | Yes | 2025-12-11 | 2025-12-02 | Open | Cut over | 2025-12-11 |
| B002 | Houston Northwest | TX | 2 | Earl Mejia | 2026-01-06 |   | 2025-10-03 | 2025-12-19 | 2025-12-29 | Yes | 2026-01-06 | 2025-12-11 | 2026-02-12 | Closed | 2026-01-06 |
| B005 | Baytown | TX | 2 | Earl Mejia | 2026-01-08 |   | 2025-09-19 | 2025-12-19 | 2025-12-26 | Yes | 2026-01-08 | 2025-12-12 | 2026-02-16 | Closed | 2026-01-08 |
| B009 | Texas City | TX | 2 | Earl Mejia | 2026-01-13 |   | 2025-10-10 | 2025-12-30 | 2026-01-02 | Yes | 2026-01-14 | 2025-12-26 | 2026-02-20 | Closed | 2026-01-14 |
| B011 | Freeport | TX | 2 | Earl Mejia | 2026-01-15 |   | 2025-09-18 | 2025-12-19 | 2026-01-09 | Yes | 2026-01-15 | Open | 2026-02-25 | Cut over | 2026-01-15 |
| B014 | Beaumont | TX | 2 | Earl Mejia | 2026-01-20 |   | 2025-10-07 | 2026-01-02 | 2026-01-13 | Yes | 2026-01-28 | 2026-01-21 | Open | Cut over | 2026-01-28 |
| B016 | Port Arthur | TX | 2 | Earl Mejia | 2026-01-22 |   | 2025-10-17 | 2025-12-31 | 2026-01-16 | Yes | 2026-01-22 | 2026-01-05 | Open | Cut over | 2026-01-22 |
| B021 | Victoria | TX | 2 | Earl Mejia | 2026-01-27 |   | 2025-11-11 | 2026-01-19 | 2026-01-28 | Yes | 2026-02-03 | 2026-01-14 | 2026-03-10 | Closed | 2026-02-03 |
| B024 | Corpus Christi | TX | 2 | Earl Mejia | 2026-01-29 |   | 2025-10-20 | 2026-01-06 | 2026-01-16 | Yes | 2026-01-29 | 2026-01-16 | 2026-03-06 | Closed | 2026-01-29 |
| B026 | San Antonio | TX | 3 | Earl Mejia | 2026-02-03 |   | 2025-10-23 | 2026-01-12 | 2026-01-27 | Yes | 2026-02-03 | 2026-01-27 | 2026-03-09 | Closed | 2026-02-03 |
| B028 | Pflugerville | TX | 3 | Earl Mejia | 2026-02-04 |   | 2025-10-15 | 2026-01-16 | 2026-01-23 | Yes | 2026-02-05 | 2026-01-15 | Open | Cut over | 2026-02-05 |
| B035 | Sulphur | LA | 3 | Scott Goldberg | 2026-02-10 |   | 2025-10-10 | 2026-01-15 | 2026-02-04 | Yes | 2026-02-10 | 2026-02-03 | Open | Cut over | 2026-02-10 |
| B036 | Lake Charles | LA | 3 | Scott Goldberg | 2026-02-11 |   | 2025-11-13 | 2026-01-23 | 2026-02-10 | Yes | 2026-02-17 | Open | Open | Cut over | 2026-02-17 |
| B038 | Lafayette | LA | 3 | Scott Goldberg | 2026-02-12 |   | 2025-11-07 | 2026-01-27 | 2026-01-30 | Yes | 2026-02-12 | 2026-01-27 | Open | Cut over | 2026-02-12 |
| B033 | Longview | TX | 3 | Scott Goldberg | 2026-02-17 |   | 2025-10-27 | Open | 2026-02-05 | Open | Open | 2026-01-12 | Open | In progress | 2026-04-17 |
| B031 | Tyler | TX | 3 | Scott Goldberg | 2026-02-18 |   | 2025-11-18 | 2026-02-05 | 2026-02-06 | Yes | 2026-02-19 | 2026-02-06 | Open | Cut over | 2026-02-19 |
| B027 | Pleasanton | TX | 3 | Earl Mejia | 2026-02-24 |   | 2025-12-17 | 2026-02-23 | 2026-02-27 | Yes | 2026-03-10 | 2026-02-27 | Open | Cut over | 2026-03-10 |
| B030 | Bryan | TX | 3 | Earl Mejia | 2026-02-26 |   | 2026-01-19 | 2026-03-09 | 2026-02-18 | Yes | Open | 2026-02-12 | Open | Ready | 2026-03-18 |
| B047 | Dallas RDC | TX | 4 | Earl Mejia | 2026-03-03 |   | 2025-11-17 | 2026-02-10 | Open | Open | Open | 2026-01-20 | Open | In progress | 2026-03-27 |
| B040 | Port Allen | LA | 4 | Scott Goldberg | 2026-03-05 |   | 2025-11-14 | 2026-02-16 | 2026-02-24 | Yes | 2026-03-05 | 2026-02-11 | Open | Cut over | 2026-03-05 |
| B044 | Shreveport | LA | 4 | Scott Goldberg | 2026-03-10 |   | 2025-11-19 | 2026-02-17 | 2026-02-26 | Open | Open | 2026-01-23 | Open | In progress | 2026-03-24 |
| B041 | Gonzales | LA | 4 | Scott Goldberg | 2026-03-11 |   | 2025-11-26 | 2026-02-13 | 2026-03-04 | Yes | 2026-03-11 | Open | Open | Cut over | 2026-03-11 |
| B048 | Fort Worth | TX | 4 | Earl Mejia | 2026-03-12 |   | 2025-11-24 | 2026-02-23 | 2026-03-03 | Yes | Open | 2026-02-02 | Open | Ready | 2026-03-13 |
| B042 | Belle Chasse | LA | 4 | Scott Goldberg | 2026-03-17 |   | 2025-12-01 | 2026-03-02 | 2026-03-06 | Yes | Open | 2026-02-05 | Open | Ready | 2026-03-17 |
| B039 | Houma | LA | 4 | Scott Goldberg | 2026-03-19 |   | 2025-12-02 | 2026-02-27 | 2026-03-10 | Yes | Open | Open | Open | Ready | 2026-03-19 |
| B045 | Monroe | LA | 4 | Scott Goldberg | 2026-03-24 |   | 2025-12-04 | 2026-03-05 | Open | Yes | Open | 2026-02-19 | Open | In progress | 2026-03-24 |
| B049 | Waco | TX | 4 | Earl Mejia | 2026-03-26 |   | 2025-12-08 | Open | 2026-03-12 | Open | Open | 2026-02-26 | Open | In progress | 2026-03-26 |
| B050 | Odessa RDC | TX | 5 | Gabriel Lewis | 2026-04-07 | 2026-04-01 | 2025-12-08 | 2026-03-06 | Open | Open | Open | 2026-03-03 | Open | In progress | 2026-04-07 |
| B051 | Midland | TX | 5 | Gabriel Lewis | 2026-04-08 |   | 2025-12-15 | Open | Open | Open | Open | 2026-03-06 | Open | In progress | 2026-04-08 |
| B058 | Lubbock | TX | 5 | Gabriel Lewis | 2026-04-09 |   | 2025-12-16 | Open | Open | Open | Open | 2026-03-12 | Open | In progress | 2026-04-24 |
| B053 | Big Spring | TX | 5 | Gabriel Lewis | 2026-04-14 |   | 2026-01-05 | Open | Open | Open | Open | Open | Open | In progress | 2026-04-14 |
| B052 | Pecos | TX | 5 | Gabriel Lewis | 2026-04-15 |   | 2025-12-18 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-22 |
| B055 | Hobbs | NM | 5 | Gabriel Lewis | 2026-04-21 |   | 2026-01-12 | Open | Open | Open | Open | Open | Open | In progress | 2026-04-21 |
| B056 | Carlsbad | NM | 5 | Gabriel Lewis | 2026-04-22 |   | 2026-02-09 | Open | Open | Open | Open | Open | Open | In progress | 2026-04-22 |
| B057 | Farmington | NM | 5 | Gabriel Lewis | 2026-04-28 |   | 2026-01-20 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-04 |
| B059 | Borger | TX | 5 | Gabriel Lewis | 2026-04-30 |   | 2026-01-23 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-07 |
| B060 | Oklahoma City | OK | 6 | Gabriel Lewis | 2026-05-05 |   | 2026-01-26 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-05 |
| B061 | Tulsa | OK | 6 | Gabriel Lewis | 2026-05-07 |   | 2026-01-27 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-07 |
| B065 | Mobile | AL | 6 | Scott Goldberg | 2026-05-12 |   | 2026-02-12 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-27 |
| B066 | Pascagoula | MS | 6 | Scott Goldberg | 2026-05-13 |   | 2026-02-03 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-18 |
| B068 | Laurel | MS | 6 | Scott Goldberg | 2026-05-19 |   | 2026-02-04 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-19 |
| B062 | Elk City | OK | 6 | Gabriel Lewis | 2026-05-20 | 2026-06-09 | 2026-02-10 | Open | Open | Open | Open | Open | Open | In progress | 2026-06-09 |
| B064 | Ardmore | OK | 6 | Gabriel Lewis | 2026-05-26 |   | 2026-03-02 | Open | Open | Open | Open | Open | Open | In progress | 2026-05-26 |
| B070 | El Dorado | AR | 6 | Scott Goldberg | 2026-05-28 |   | Open | Open | Open | Open | Open | Open | Open | Not started | 2026-06-25 |
| B071 | Ponca City | OK | 6 | Gabriel Lewis | 2026-06-02 |   | Open | Open | Open | Open | Open | Open | Open | Not started | 2026-06-25 |

… (more columns in the original file)

**Sheet: Weekly\_Log**

| Weekly log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per week, never restated. This week's row fills itself in. Lock it (Start, step 6) once the report is final. |   |   |   |   |   |   |   |   |   |   |
| Week ending | Baseline cutovers to date | Actual cutovers to date | Red | Amber | Green | MPLS still billing after cutover | Row status | Live figures from the exports | This week | Last week's row |
| 2025-12-05 | 2 | 2 | 0 | 3 | 43 | 2 | Locked | Baseline cutovers to date | 26 | 23 |
| 2025-12-12 | 4 | 4 | 0 | 4 | 40 | 4 | Locked | Actual cutovers to date | 21 | 19 |
| 2025-12-19 | 4 | 4 | 1 | 3 | 40 | 4 | Locked | Red | 6 | 5 |
| 2025-12-26 | 4 | 4 | 1 | 3 | 40 | 4 | Locked | Amber | 5 | 5 |
| 2026-01-02 | 4 | 4 | 1 | 4 | 39 | 4 | Locked | Green | 16 | 19 |
| 2026-01-09 | 6 | 6 | 1 | 4 | 37 | 5 | Locked | MPLS still billing after cutover | 11 | 11 |
| 2026-01-16 | 8 | 8 | 2 | 4 | 34 | 6 | Locked |   |   |   |
| 2026-01-23 | 10 | 9 | 2 | 5 | 32 | 6 | Locked |   |   |   |
| 2026-01-30 | 12 | 11 | 2 | 4 | 31 | 8 | Locked |   |   |   |
| 2026-02-06 | 14 | 14 | 3 | 4 | 27 | 11 | Locked |   |   |   |
| 2026-02-13 | 17 | 16 | 3 | 5 | 24 | 12 | Locked |   |   |   |
| 2026-02-20 | 19 | 18 | 4 | 4 | 22 | 12 | Locked |   |   |   |
| 2026-02-27 | 21 | 18 | 4 | 5 | 21 | 11 | Locked |   |   |   |
| 2026-03-06 | 23 | 19 | 5 | 5 | 19 | 11 | Locked |   |   |   |
| 2026-03-13 | 26 | 21 | 6 | 5 | 16 | 11 | Locked |   |   |   |
| 2026-03-20 |   |   |   |   |   |   |   |   |   |   |
| 2026-03-27 |   |   |   |   |   |   |   |   |   |   |
| 2026-04-03 |   |   |   |   |   |   |   |   |   |   |
| 2026-04-10 |   |   |   |   |   |   |   |   |   |   |
| 2026-04-17 |   |   |   |   |   |   |   |   |   |   |
| 2026-04-24 |   |   |   |   |   |   |   |   |   |   |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-05-08 |   |   |   |   |   |   |   |   |   |   |
| 2026-05-15 |   |   |   |   |   |   |   |   |   |   |
| 2026-05-22 |   |   |   |   |   |   |   |   |   |   |
| 2026-05-29 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-05 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-12 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-19 |   |   |   |   |   |   |   |   |   |   |
| 2026-06-26 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-03 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-10 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-17 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-24 |   |   |   |   |   |   |   |   |   |   |
| 2026-07-31 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-07 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-14 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-21 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-28 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-04 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-11 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-18 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-25 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-02 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-09 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-16 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-23 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-30 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-06 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-13 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-20 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-27 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-04 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-11 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-18 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-25 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Carrier\_Orders**

| Order No | Order Type | Location | Role | Carrier | Service | Bandwidth | Circuit ID | Status | Created | Submitted | FOC Date | Revised FOC | Installed | Accepted/Completed | Jeopardy Code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TO-410227 | New | B007 - Stafford TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA1207-501051 | Accepted | 2025-09-12 | 2025-09-15 | 2025-11-17 |   | 2025-11-17 | 2025-11-19 |   |
| TO-410236 | New | B012 - Channelview RDC TX | Primary | Southmark Communications | DIA - Fiber | 500M | DIA6702-157346 | Accepted | 2025-09-12 | 2025-09-15 | 2025-11-21 |   | 2025-11-21 | 2025-11-24 |   |
| TO-410242 | New | B003 - Pasadena TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA5798-863976 | Accepted | 2025-09-15 | 2025-09-18 | 2025-11-13 |   | 2025-11-13 | 2025-11-17 |   |
| TO-410250 | New | B011 - Freeport TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA9122-543005 | Accepted | 2025-09-15 | 2025-09-18 | 2025-12-15 |   | 2025-12-15 | 2025-12-19 |   |
| TO-410254 | New | B005 - Baytown TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7663-646023 | Accepted | 2025-09-16 | 2025-09-19 | 2025-12-18 |   | 2025-12-17 | 2025-12-19 |   |
| TO-410262 | New | B019 - Conroe TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA2733-792005 | Accepted | 2025-09-16 | 2025-09-19 | 2025-11-14 |   | 2025-11-14 | 2025-11-17 |   |
| TO-410266 | New | B002 - Houston Northwest TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA5546-719314 | Accepted | 2025-09-30 | 2025-10-03 | 2025-12-15 |   | 2025-12-15 | 2025-12-19 |   |
| TO-410275 | New | B007 - Stafford TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5764-499870 | Accepted | 2025-10-01 | 2025-10-03 | 2025-11-10 |   | 2025-11-10 | 2025-11-11 |   |
| TO-410277 | New | B014 - Beaumont TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7379-659684 | Accepted | 2025-10-03 | 2025-10-07 | 2025-12-31 |   | 2025-12-31 | 2026-01-02 |   |
| TO-410282 | New | B009 - Texas City TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA6992-196681 | Accepted | 2025-10-07 | 2025-10-10 | 2025-12-26 |   | 2025-12-26 | 2025-12-30 |   |
| TO-410291 | New | B035 - Sulphur LA | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7928-640524 | Accepted | 2025-10-07 | 2025-10-10 | 2026-01-14 |   | 2026-01-14 | 2026-01-15 |   |
| TO-410299 | New | B003 - Pasadena TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5495-216126 | Accepted | 2025-10-10 | 2025-10-13 | 2025-11-14 |   | 2025-11-14 | 2025-11-18 |   |
| TO-410306 | New | B028 - Pflugerville TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA3885-305395 | Accepted | 2025-10-10 | 2025-10-15 | 2026-01-14 |   | 2026-01-14 | 2026-01-16 |   |
| TO-410308 | New | B016 - Port Arthur TX | Primary | Southmark Communications | DIA - Fiber | 200M | DIA7431-963582 | Accepted | 2025-10-14 | 2025-10-17 | 2025-12-30 |   | 2025-12-30 | 2025-12-31 |   |
| TO-410313 | New | B019 - Conroe TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB7908-573230 | Accepted | 2025-10-17 | 2025-10-20 | 2025-11-10 |   | 2025-11-10 | 2025-11-10 |   |
| TO-410320 | New | B024 - Corpus Christi TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA6907-903281 | Accepted | 2025-10-17 | 2025-10-20 | 2026-01-02 |   | 2026-01-02 | 2026-01-06 |   |
| TO-410324 | New | B026 - San Antonio TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA3058-194960 | Accepted | 2025-10-20 | 2025-10-23 | 2026-01-09 |   | 2026-01-09 | 2026-01-12 |   |
| TO-410327 | New | B033 - Longview TX | Primary | Southmark Communications | DIA - Fiber | 200M |   | Jeopardy | 2025-10-24 | 2025-10-27 | 2026-01-30 | 2026-04-03 |   |   | PERMIT |
| TO-410336 | New | B012 - Channelview RDC TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB9250-313418 | Accepted | 2025-10-31 | 2025-11-03 | 2025-11-28 |   | 2025-11-28 | 2025-12-02 |   |
| TO-410342 | New | B038 - Lafayette LA | Primary | Southmark Communications | DIA - Fiber | 200M | DIA6672-134630 | Accepted | 2025-11-04 | 2025-11-07 | 2026-01-23 |   | 2026-01-23 | 2026-01-27 |   |
| TO-410346 | New | B021 - Victoria TX | Primary | Bayou Lightwave | DIA - Fiber | 100M | DIA7884-169396 | Accepted | 2025-11-07 | 2025-11-11 | 2026-01-09 | 2026-01-16 | 2026-01-16 | 2026-01-19 |   |
| TO-410350 | New | B033 - Longview TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB5913-843700 | Accepted | 2025-11-07 | 2025-11-10 | 2026-01-09 |   | 2026-01-09 | 2026-01-12 |   |
| TO-410353 | New | B030 - Bryan TX | Primary | Southmark Communications | DIA - Fiber | 100M |   | Cancelled | 2025-11-10 | 2025-11-12 | 2026-02-06 | 2026-06-12 |   |   | CONSTR |
| TO-410362 | New | B036 - Lake Charles LA | Primary | Southmark Communications | DIA - Fiber | 100M | DIA3102-215569 | Accepted | 2025-11-10 | 2025-11-13 | 2026-01-14 | 2026-01-21 | 2026-01-21 | 2026-01-23 |   |
| TO-410368 | New | B040 - Port Allen LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA6507-504828 | Accepted | 2025-11-11 | 2025-11-14 | 2026-02-13 |   | 2026-02-13 | 2026-02-16 |   |
| TO-410372 | New | B002 - Houston Northwest TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7351-232364 | Accepted | 2025-11-12 | 2025-11-14 | 2025-12-10 |   | 2025-12-10 | 2025-12-11 |   |
| TO-410377 | New | B031 - Tyler TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA8092-202104 | Accepted | 2025-11-14 | 2025-11-18 | 2026-02-03 |   | 2026-02-03 | 2026-02-05 |   |
| TO-410383 | New | B044 - Shreveport LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA8992-247799 | Accepted | 2025-11-14 | 2025-11-19 | 2026-02-13 |   | 2026-02-12 | 2026-02-17 |   |
| TO-410387 | New | B047 - Dallas RDC TX | Primary | Southmark Communications | DIA - Fiber | 500M | DIA2318-768027 | Accepted | 2025-11-14 | 2025-11-17 | 2026-02-06 |   | 2026-02-05 | 2026-02-10 |   |
| TO-410391 | New | B005 - Baytown TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7561-974118 | Accepted | 2025-11-19 | 2025-11-21 | 2025-12-12 |   | 2025-12-12 | 2025-12-12 |   |
| TO-410399 | New | B009 - Texas City TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB6916-858641 | Accepted | 2025-11-19 | 2025-11-21 | 2025-12-24 |   | 2025-12-24 | 2025-12-26 |   |
| TO-410402 | New | B041 - Gonzales LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA2426-780486 | Accepted | 2025-11-21 | 2025-11-26 | 2026-02-12 |   | 2026-02-12 | 2026-02-13 |   |
| TO-410406 | New | B047 - Dallas RDC TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB2638-385282 | Accepted | 2025-11-21 | 2025-11-24 | 2026-01-16 |   | 2026-01-16 | 2026-01-20 |   |
| TO-410409 | New | B048 - Fort Worth TX | Primary | Bayou Lightwave | DIA - Fiber | 200M | DIA1460-535658 | Accepted | 2025-11-21 | 2025-11-24 | 2026-02-20 |   | 2026-02-19 | 2026-02-23 |   |
| TO-410414 | New | B039 - Houma LA | Primary | Pelican Fiber Networks | DIA - Fiber | 200M | DIA4914-802827 | Accepted | 2025-11-28 | 2025-12-02 | 2026-02-25 |   | 2026-02-25 | 2026-02-27 |   |
| TO-410417 | New | B042 - Belle Chasse LA | Primary | Pelican Fiber Networks | DIA - Fiber | 100M | DIA9383-407082 | Accepted | 2025-11-28 | 2025-12-01 | 2026-02-20 | 2026-02-27 | 2026-02-26 | 2026-03-02 |   |
| TO-410425 | New | B044 - Shreveport LA | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB9266-129819 | Accepted | 2025-11-28 | 2025-12-01 | 2026-01-21 |   | 2026-01-21 | 2026-01-23 |   |
| TO-410426 | New | B045 - Monroe LA | Primary | Pelican Fiber Networks | DIA - Fiber | 100M | DIA1248-515380 | Accepted | 2025-12-01 | 2025-12-04 | 2026-03-02 |   | 2026-03-02 | 2026-03-05 |   |
| TO-410434 | New | B048 - Fort Worth TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB8528-108416 | Accepted | 2025-12-01 | 2025-12-03 | 2026-01-28 |   | 2026-01-28 | 2026-02-02 |   |
| TO-410441 | New | B028 - Pflugerville TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB8782-883882 | Accepted | 2025-12-03 | 2025-12-05 | 2026-01-14 |   | 2026-01-14 | 2026-01-15 |   |
| TO-410444 | New | B049 - Waco TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA6402-947520 | Installed - Pending Acceptance | 2025-12-05 | 2025-12-08 | 2026-03-11 |   | 2026-03-11 |   |   |
| TO-410451 | New | B050 - Odessa RDC TX | Primary | Caprock Fiber | DIA - Fiber | 500M | DIA9892-195923 | Accepted | 2025-12-05 | 2025-12-08 | 2026-03-04 |   | 2026-03-04 | 2026-03-06 |   |
| TO-410455 | Disconnect | B003 - Pasadena TX | Legacy | Meridian National | MPLS | 20M | MPLS/73KXGS/310967/GL | Completed | 2025-12-08 | 2025-12-08 | 2026-01-09 |   |   | 2026-01-09 |   |
| TO-410460 | New | B039 - Houma LA | Backup | Gulf States Cable | Broadband - Cable | 300M/30M |   | FOC Received | 2025-12-08 | 2025-12-10 | 2026-03-18 |   |   |   |   |
| TO-410469 | New | B042 - Belle Chasse LA | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB2102-353902 | Accepted | 2025-12-08 | 2025-12-10 | 2026-02-03 |   | 2026-02-03 | 2026-02-05 |   |
| TO-410477 | Disconnect | B007 - Stafford TX | Legacy | Meridian National | MPLS | 20M | MPLS/92KXGS/786595/GL | Completed | 2025-12-09 | 2025-12-09 | 2026-01-12 |   |   | 2026-01-12 |   |
| TO-410483 | New | B016 - Port Arthur TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7674-457997 | Accepted | 2025-12-09 | 2025-12-11 | 2026-01-02 |   | 2026-01-02 | 2026-01-05 |   |
| TO-410491 | New | B021 - Victoria TX | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB3176-265676 | Accepted | 2025-12-09 | 2025-12-11 | 2026-01-12 |   | 2026-01-12 | 2026-01-14 |   |
| TO-410496 | New | B011 - Freeport TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M |   | FOC Received | 2025-12-10 | 2025-12-12 | 2026-01-09 | 2026-03-24 |   |   |   |
| TO-410501 | New | B045 - Monroe LA | Backup | Crescent Cellular Business | 5G Business Internet | 100M | BB6904-624737 | Accepted | 2025-12-10 | 2025-12-12 | 2026-02-17 |   | 2026-02-17 | 2026-02-19 |   |
| TO-410503 | Disconnect | B019 - Conroe TX | Legacy | Meridian National | MPLS | 10M | MPLS/63KXGS/818176/GL | Completed | 2025-12-12 | 2025-12-12 | 2026-01-16 |   |   | 2026-01-19 |   |
| TO-410508 | New | B027 - Pleasanton TX | Primary | Southmark Communications | DIA - Fiber | 100M | DIA6687-956525 | Accepted | 2025-12-12 | 2025-12-17 | 2026-02-13 | 2026-02-20 | 2026-02-19 | 2026-02-23 |   |
| TO-410515 | New | B049 - Waco TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB7223-782479 | Accepted | 2025-12-12 | 2025-12-15 | 2026-02-24 |   | 2026-02-24 | 2026-02-26 |   |
| TO-410516 | New | B050 - Odessa RDC TX | Backup | High Plains Cable | Broadband - Cable | 300M/30M | BB2935-929320 | Accepted | 2025-12-12 | 2025-12-15 | 2026-02-27 |   | 2026-02-27 | 2026-03-03 |   |
| TO-410519 | New | B051 - Midland TX | Primary | Caprock Fiber | DIA - Fiber | 200M |   | FOC Received | 2025-12-12 | 2025-12-15 | 2026-03-24 |   |   |   |   |
| TO-410527 | New | B058 - Lubbock TX | Primary | Caprock Fiber | DIA - Fiber | 100M |   | FOC Received | 2025-12-12 | 2025-12-16 | 2026-03-20 | 2026-04-10 |   |   |   |
| TO-410534 | New | B052 - Pecos TX | Primary | Caprock Fiber | DIA - Fiber | 100M |   | Jeopardy | 2025-12-15 | 2025-12-18 | 2026-03-27 | 2026-05-08 |   |   | CONSTR |
| TO-410540 | Disconnect | B012 - Channelview RDC TX | Legacy | Meridian National | MPLS | 50M | MPLS/89KXGS/587232/GL | FOC Received | 2025-12-17 | 2025-12-17 | 2026-01-19 | 2026-04-03 |   |   |   |
| TO-410546 | New | B014 - Beaumont TX | Backup | Gulf States Cable | Broadband - Cable | 300M/30M | BB3771-442872 | Accepted | 2025-12-17 | 2025-12-19 | 2026-01-16 |   | 2026-01-16 | 2026-01-21 |   |

… (57 more rows and more columns in the original file)

**Sheet: Equipment**

| Site | Device Role | Model | Serial No | PO No | PO Line | Status | Received | Staged | Shipped | Est Delivery | Delivered | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B003 | Edge router 1 | C8200L-1N-4T | FJC2833TWKA | PO-88213 | 1 | Installed | 2025-10-29 | 2025-11-19 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B003 | Edge router 2 | C8200L-1N-4T | FGL2849G24N | PO-88213 | 2 | Installed | 2025-10-29 | 2025-11-19 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B003 | Switch 1 | C9200L-48P-4G | FDO2935C0S3 | PO-88213 | 3 | Installed | 2025-10-29 | 2025-11-19 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B003 | Switch 2 | C9200L-24P-4G | FGL2905W62W | PO-88213 | 4 | Installed | 2025-10-29 | 2025-11-19 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B003 | Switch 3 | C9200L-24P-4G | FCW2918WCT1 | PO-88213 | 5 | Installed | 2025-10-29 | 2025-11-19 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B007 | Edge router 1 | C8200L-1N-4T | FJC2929VU87 | PO-88213 | 6 | Installed | 2025-10-31 | 2025-11-17 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B007 | Edge router 2 | C8200L-1N-4T | FJC2809VJTS | PO-88213 | 7 | Installed | 2025-10-31 | 2025-11-17 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B007 | Switch 1 | C9200L-48P-4G | FGL2914NPH6 | PO-88213 | 8 | Installed | 2025-10-31 | 2025-11-17 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B007 | Switch 2 | C9200L-24P-4G | FDO2813QANL | PO-88213 | 9 | Installed | 2025-10-31 | 2025-11-17 | 2025-11-21 | 2025-11-26 | 2025-11-26 |   |
| B019 | Edge router 1 | C8200L-1N-4T | FGL29437VXR | PO-88213 | 10 | Installed | 2025-11-04 | 2025-11-26 | 2025-11-28 | 2025-12-02 | 2025-12-02 |   |
| B019 | Switch 1 | C9200L-24P-4G | FCW2922481Q | PO-88213 | 11 | Installed | 2025-11-04 | 2025-11-26 | 2025-11-28 | 2025-12-02 | 2025-12-02 |   |
| B019 | 5G gateway | CG522-E | FGL2928FK74 | PO-88213 | 12 | Installed | 2025-11-04 | 2025-11-26 | 2025-11-28 | 2025-12-02 | 2025-12-02 |   |
| B012 | Edge router 1 | C8300-1N1S-4T2X | FCW2916TH4D | PO-88213 | 13 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | Edge router 2 | C8300-1N1S-4T2X | FGL2932BP1W | PO-88213 | 14 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | Switch 1 | C9300-48P-A | FCW29317NPH | PO-88213 | 15 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | Switch 2 | C9200L-48P-4G | FJC2845CETD | PO-88213 | 16 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | Switch 3 | C9200L-48P-4G | FGL2825M4AN | PO-88213 | 17 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | Switch 4 | C9200L-48P-4G | FCW2936937R | PO-88213 | 18 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B012 | 5G gateway | CG522-E | FCW2939GHNS | PO-88213 | 19 | Installed | 2025-11-04 | 2025-11-24 | 2025-11-28 | 2025-12-01 | 2025-12-01 |   |
| B002 | Edge router 1 | C8200L-1N-4T | FJC2909DZX4 | PO-88497 | 1 | Installed | 2025-11-28 | 2025-12-22 | 2025-12-24 | 2025-12-29 | 2025-12-29 |   |
| B002 | Edge router 2 | C8200L-1N-4T | FDO29463TMC | PO-88497 | 2 | Installed | 2025-11-28 | 2025-12-22 | 2025-12-24 | 2025-12-29 | 2025-12-29 |   |
| B002 | Switch 1 | C9200L-48P-4G | FJC2902SKX9 | PO-88497 | 3 | Installed | 2025-11-28 | 2025-12-22 | 2025-12-24 | 2025-12-29 | 2025-12-29 |   |
| B002 | Switch 2 | C9200L-24P-4G | FGL290474FN | PO-88497 | 4 | Installed | 2025-11-28 | 2025-12-22 | 2025-12-24 | 2025-12-29 | 2025-12-29 |   |
| B002 | Switch 3 | C9200L-24P-4G | FDO2912FRL1 | PO-88497 | 5 | Installed | 2025-11-28 | 2025-12-22 | 2025-12-24 | 2025-12-29 | 2025-12-29 |   |
| B005 | Edge router 1 | C8200L-1N-4T | FCW2928SKKH | PO-88497 | 6 | Installed | 2025-11-17 | 2025-12-19 | 2025-12-23 | 2025-12-26 | 2025-12-26 |   |
| B005 | Edge router 2 | C8200L-1N-4T | FJC29016H2H | PO-88497 | 7 | Installed | 2025-11-17 | 2025-12-19 | 2025-12-23 | 2025-12-26 | 2025-12-26 |   |
| B005 | Switch 1 | C9200L-48P-4G | FJC2945TFJ6 | PO-88497 | 8 | Installed | 2025-11-17 | 2025-12-19 | 2025-12-23 | 2025-12-26 | 2025-12-26 |   |
| B005 | Switch 2 | C9200L-24P-4G | FJC2914HVHA | PO-88497 | 9 | Installed | 2025-11-17 | 2025-12-19 | 2025-12-23 | 2025-12-26 | 2025-12-26 |   |
| B009 | Edge router 1 | C8200L-1N-4T | FCW2846U2W8 | PO-88497 | 10 | Installed | 2025-11-28 | 2025-12-24 | 2025-12-29 | 2026-01-02 | 2026-01-02 |   |
| B009 | Edge router 2 | C8200L-1N-4T | FCW2902479R | PO-88497 | 11 | Installed | 2025-11-28 | 2025-12-24 | 2025-12-29 | 2026-01-02 | 2026-01-02 |   |
| B009 | Switch 1 | C9200L-48P-4G | FGL28364NKM | PO-88497 | 12 | Installed | 2025-11-28 | 2025-12-24 | 2025-12-29 | 2026-01-02 | 2026-01-02 |   |
| B009 | Switch 2 | C9200L-24P-4G | FJC2815UPBT | PO-88497 | 13 | Installed | 2025-11-28 | 2025-12-24 | 2025-12-29 | 2026-01-02 | 2026-01-02 |   |
| B011 | Edge router 1 | C8200L-1N-4T | FCW2902YECB | PO-88497 | 14 | Installed | 2025-11-25 | 2026-01-02 | 2026-01-06 | 2026-01-09 | 2026-01-09 |   |
| B011 | Switch 1 | C9200L-24P-4G | FCW2814C6A2 | PO-88497 | 15 | Installed | 2025-11-25 | 2026-01-02 | 2026-01-06 | 2026-01-09 | 2026-01-09 |   |
| B014 | Edge router 1 | C8200L-1N-4T | FDO2817V6X0 | PO-88497 | 16 | Installed | 2025-11-21 | 2026-01-05 | 2026-01-09 | 2026-01-13 | 2026-01-13 |   |
| B014 | Edge router 2 | C8200L-1N-4T | FJC284988H0 | PO-88497 | 17 | Installed | 2025-11-21 | 2026-01-05 | 2026-01-09 | 2026-01-13 | 2026-01-13 |   |
| B014 | Switch 1 | C9200L-48P-4G | FDO2850MJAR | PO-88497 | 18 | Installed | 2025-11-21 | 2026-01-05 | 2026-01-09 | 2026-01-13 | 2026-01-13 |   |
| B014 | Switch 2 | C9200L-24P-4G | FDO283099YU | PO-88497 | 19 | Installed | 2025-11-21 | 2026-01-05 | 2026-01-09 | 2026-01-13 | 2026-01-13 |   |
| B016 | Edge router 1 | C8200L-1N-4T | FGL2940D3DJ | PO-88497 | 20 | Installed | 2025-11-25 | 2026-01-07 | 2026-01-12 | 2026-01-16 | 2026-01-16 |   |
| B016 | Edge router 2 | C8200L-1N-4T | FGL2923WK2R | PO-88497 | 21 | Installed | 2025-11-25 | 2026-01-07 | 2026-01-12 | 2026-01-16 | 2026-01-16 |   |
| B016 | Switch 1 | C9200L-48P-4G | FGL2948N3A6 | PO-88497 | 22 | Installed | 2025-11-25 | 2026-01-07 | 2026-01-12 | 2026-01-16 | 2026-01-16 |   |
| B016 | Switch 2 | C9200L-24P-4G | FGL2902UY6H | PO-88497 | 23 | Installed | 2025-11-25 | 2026-01-07 | 2026-01-12 | 2026-01-16 | 2026-01-16 |   |
| B021 | Edge router 1 | C8200L-1N-4T | FGL2807MW4E | PO-88497 | 24 | Installed | 2025-11-25 | 2026-01-16 | 2026-01-23 | 2026-01-28 | 2026-01-28 |   |
| B021 | Switch 1 | C9200L-24P-4G | FCW2803FNWR | PO-88497 | 25 | Installed | 2025-11-25 | 2026-01-16 | 2026-01-23 | 2026-01-28 | 2026-01-28 |   |
| B021 | 5G gateway | CG522-E | FCW2818ANCA | PO-88497 | 26 | Installed | 2025-11-25 | 2026-01-16 | 2026-01-23 | 2026-01-28 | 2026-01-28 |   |
| B024 | Edge router 1 | C8200L-1N-4T | FGL2842DH1X | PO-88497 | 27 | Installed | 2025-11-18 | 2026-01-09 | 2026-01-13 | 2026-01-16 | 2026-01-16 |   |
| B024 | Edge router 2 | C8200L-1N-4T | FJC2919B4KD | PO-88497 | 28 | Installed | 2025-11-18 | 2026-01-09 | 2026-01-13 | 2026-01-16 | 2026-01-16 |   |
| B024 | Switch 1 | C9200L-48P-4G | FCW2910ZLYY | PO-88497 | 29 | Installed | 2025-11-18 | 2026-01-09 | 2026-01-13 | 2026-01-16 | 2026-01-16 |   |
| B024 | Switch 2 | C9200L-24P-4G | FGL28388JLP | PO-88497 | 30 | RMA | 2025-11-18 |   |   | 2026-01-16 |   | DOA at staging, PSU fault. Replaced under same line. |
| B024 | Switch 2 | C9200L-24P-4G | FJC2935ZB93 | PO-88497 | 30 | Installed | 2025-11-18 | 2026-01-09 | 2026-01-13 | 2026-01-16 | 2026-01-16 | Replacement for RMA unit |
| B026 | Edge router 1 | C8200L-1N-4T | FJC2934CDK3 | PO-88846 | 1 | Installed | 2025-12-24 | 2026-01-19 | 2026-01-23 | 2026-01-27 | 2026-01-27 |   |
| B026 | Edge router 2 | C8200L-1N-4T | FDO2823W5HK | PO-88846 | 2 | Installed | 2025-12-24 | 2026-01-19 | 2026-01-23 | 2026-01-27 | 2026-01-27 |   |
| B026 | Switch 1 | C9200L-48P-4G | FCW2922L5SH | PO-88846 | 3 | Installed | 2025-12-24 | 2026-01-19 | 2026-01-23 | 2026-01-27 | 2026-01-27 |   |
| B026 | Switch 2 | C9200L-24P-4G | FDO2912ZYLB | PO-88846 | 4 | Installed | 2025-12-24 | 2026-01-19 | 2026-01-23 | 2026-01-27 | 2026-01-27 |   |
| B028 | Edge router 1 | C8200L-1N-4T | FJC29268HAL | PO-88846 | 5 | Installed | 2025-12-23 | 2026-01-16 | 2026-01-20 | 2026-01-23 | 2026-01-23 |   |
| B028 | Switch 1 | C9200L-24P-4G | FDO2827U47C | PO-88846 | 6 | Installed | 2025-12-23 | 2026-01-16 | 2026-01-20 | 2026-01-23 | 2026-01-23 |   |
| B035 | Edge router 1 | C8200L-1N-4T | FGL2941JDW7 | PO-88846 | 7 | Installed | 2025-12-16 | 2026-01-23 | 2026-01-30 | 2026-02-04 | 2026-02-04 |   |
| B035 | Edge router 2 | C8200L-1N-4T | FJC28258DH7 | PO-88846 | 8 | Installed | 2025-12-16 | 2026-01-23 | 2026-01-30 | 2026-02-04 | 2026-02-04 |   |
| B035 | Switch 1 | C9200L-48P-4G | FDO2849TATS | PO-88846 | 9 | Installed | 2025-12-16 | 2026-01-23 | 2026-01-30 | 2026-02-04 | 2026-02-04 |   |

… (110 more rows in the original file)

**Sheet: Change\_Tickets**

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
| CHG0048754 | 2026-02-13 | Dallas RDC - cut over to SD-WAN (NET-2417) | B047-GrandPrairie | Branch WAN cutover | Canceled |   | 2026-03-03 20:00 | 2026-03-04 |   |   | Earl Mejia | Access switches not here. Re-raise on delivery. |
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

**Sheet: Sites**

| Site code | Branch | City | State | Region | Site class | Headcount | Wave | Baseline cutover | Not before | Field lead | Legacy MPLS circuit ID | MPLS monthly charge | Site notes | List history |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B003 | Pasadena | Pasadena | TX | Gulf Coast | B | 38 | 1 | 2025-12-02 |   | Earl Mejia | MPLS/73KXGS/310967/GL | 798.92 |   | 2025-10-20 | Baseline dates approved by steering committee. 48 sites, 6 waves. |
| B007 | Stafford | Stafford | TX | Gulf Coast | B | 31 | 1 | 2025-12-04 |   | Earl Mejia | MPLS/92KXGS/786595/GL | 850.75 |   | 2026-01-12 | B062 Not before date added (yard move). |
| B019 | Conroe | Conroe | TX | Gulf Coast | C | 14 | 1 | 2025-12-09 |   | Earl Mejia | MPLS/63KXGS/818176/GL | 429.95 |   | 2026-02-09 | B050 Not before date added (quarter-end count). |
| B012 | Channelview RDC | Channelview | TX | Gulf Coast | A | 96 | 1 | 2025-12-11 |   | Earl Mejia | MPLS/89KXGS/587232/GL | 1577.25 | 24x7 site. Cutover window Thu 21:00-01:00 only. | 2026-02-27 | Field lead for Central sites changed to E. Mejia. |
| B002 | Houston Northwest | Houston | TX | Gulf Coast | B | 42 | 2 | 2026-01-06 |   | Earl Mejia | MPLS/75KXGS/554821/GL | 891.11 |   |   |   |
| B005 | Baytown | Baytown | TX | Gulf Coast | B | 34 | 2 | 2026-01-08 |   | Earl Mejia | MPLS/48KXGS/974661/GL | 716.13 |   | Houston HQ and the two data centers are on NET-2388, not on this list. |   |
| B009 | Texas City | Texas City | TX | Gulf Coast | B | 27 | 2 | 2026-01-13 |   | Earl Mejia | MPLS/95KXGS/279285/GL | 816.75 |   | Change a Not before date, field lead or note here. Do not change baselines or reorder rows. |   |
| B011 | Freeport | Freeport | TX | Gulf Coast | C | 18 | 2 | 2026-01-15 |   | Earl Mejia | MPLS/22KXGS/937731/GL | 455.96 |   |   |   |
| B014 | Beaumont | Beaumont | TX | Gulf Coast | B | 36 | 2 | 2026-01-20 |   | Earl Mejia | MPLS/92KXGS/120378/GL | 818.37 |   |   |   |
| B016 | Port Arthur | Port Arthur | TX | Gulf Coast | B | 24 | 2 | 2026-01-22 |   | Earl Mejia | MPLS/44KXGS/576051/GL | 855.52 |   |   |   |
| B021 | Victoria | Victoria | TX | Gulf Coast | C | 15 | 2 | 2026-01-27 |   | Earl Mejia | MPLS/42KXGS/205143/GL | 473.52 |   |   |   |
| B024 | Corpus Christi | Corpus Christi | TX | Gulf Coast | B | 33 | 2 | 2026-01-29 |   | Earl Mejia | MPLS/91KXGS/274477/GL | 774.32 |   |   |   |
| B026 | San Antonio | San Antonio | TX | Central | B | 29 | 3 | 2026-02-03 |   | Earl Mejia | MPLS/24KXGS/572698/GL | 854.47 |   |   |   |
| B028 | Pflugerville | Pflugerville | TX | Central | C | 17 | 3 | 2026-02-04 |   | Earl Mejia | MPLS/63KXGS/641372/GL | 444.35 |   |   |   |
| B035 | Sulphur | Sulphur | LA | East | B | 30 | 3 | 2026-02-10 |   | Scott Goldberg | MPLS/75KXGS/936539/GL | 806.89 |   |   |   |
| B036 | Lake Charles | Lake Charles | LA | East | C | 19 | 3 | 2026-02-11 |   | Scott Goldberg | MPLS/45KXGS/746063/GL | 446.78 |   |   |   |
| B038 | Lafayette | Lafayette | LA | East | B | 35 | 3 | 2026-02-12 |   | Scott Goldberg | MPLS/45KXGS/418573/GL | 885.83 |   |   |   |
| B033 | Longview | Longview | TX | East | B | 26 | 3 | 2026-02-17 |   | Scott Goldberg | MPLS/32KXGS/662657/GL | 871.51 |   |   |   |
| B031 | Tyler | Tyler | TX | East | C | 16 | 3 | 2026-02-18 |   | Scott Goldberg | MPLS/84KXGS/906339/GL | 513.77 |   |   |   |
| B027 | Pleasanton | Pleasanton | TX | Central | C | 13 | 3 | 2026-02-24 |   | Earl Mejia | MPLS/22KXGS/342297/GL | 536.13 | Open 05:00 for rig crews. Done by 04:00. |   |   |
| B030 | Bryan | Bryan | TX | Central | C | 12 | 3 | 2026-02-26 |   | Earl Mejia | MPLS/68KXGS/722791/GL | 508.22 |   |   |   |
| B047 | Dallas RDC | Grand Prairie | TX | Central | A | 88 | 4 | 2026-03-03 |   | Earl Mejia | MPLS/97KXGS/238360/GL | 1244.9 | 24x7 site. Cut whole building in one window. |   |   |
| B040 | Port Allen | Port Allen | LA | East | B | 37 | 4 | 2026-03-05 |   | Scott Goldberg | MPLS/91KXGS/876308/GL | 711.64 |   |   |   |
| B044 | Shreveport | Shreveport | LA | East | B | 25 | 4 | 2026-03-10 |   | Scott Goldberg | MPLS/50KXGS/523958/GL | 774.63 |   |   |   |
| B041 | Gonzales | Gonzales | LA | East | B | 28 | 4 | 2026-03-11 |   | Scott Goldberg | MPLS/66KXGS/271117/GL | 714.92 |   |   |   |
| B048 | Fort Worth | Fort Worth | TX | Central | B | 32 | 4 | 2026-03-12 |   | Earl Mejia | MPLS/69KXGS/116263/GL | 801.52 |   |   |   |
| B042 | Belle Chasse | Belle Chasse | LA | East | C | 18 | 4 | 2026-03-17 |   | Scott Goldberg | MPLS/54KXGS/898960/GL | 415.18 | Port access card needed, call branch mgr a day ahead. |   |   |
| B039 | Houma | Houma | LA | East | B | 23 | 4 | 2026-03-19 |   | Scott Goldberg | MPLS/85KXGS/156150/GL | 857.14 |   |   |   |
| B045 | Monroe | West Monroe | LA | East | C | 11 | 4 | 2026-03-24 |   | Scott Goldberg | MPLS/27KXGS/743847/GL | 464.52 |   |   |   |
| B049 | Waco | Waco | TX | Central | C | 14 | 4 | 2026-03-26 |   | Earl Mejia | MPLS/25KXGS/357234/GL | 532.51 |   |   |   |
| B050 | Odessa RDC | Odessa | TX | West | A | 74 | 5 | 2026-04-07 | 2026-04-01 | Gabriel Lewis | MPLS/54KXGS/994439/GL | 1247.61 | No changes at RDC during quarter-end count, 3/23-3/31. |   |   |
| B051 | Midland | Midland | TX | West | B | 39 | 5 | 2026-04-08 |   | Gabriel Lewis | MPLS/76KXGS/480846/GL | 750.69 |   |   |   |
| B058 | Lubbock | Lubbock | TX | West | C | 16 | 5 | 2026-04-09 |   | Gabriel Lewis | MPLS/60KXGS/683632/GL | 495.75 |   |   |   |
| B053 | Big Spring | Big Spring | TX | West | C | 13 | 5 | 2026-04-14 |   | Gabriel Lewis | MPLS/76KXGS/534279/GL | 479.87 |   |   |   |
| B052 | Pecos | Pecos | TX | West | C | 18 | 5 | 2026-04-15 |   | Gabriel Lewis | MPLS/14KXGS/651491/GL | 430.58 |   |   |   |
| B055 | Hobbs | Hobbs | NM | West | B | 26 | 5 | 2026-04-21 |   | Gabriel Lewis | MPLS/67KXGS/957450/GL | 779.91 |   |   |   |
| B056 | Carlsbad | Carlsbad | NM | West | C | 19 | 5 | 2026-04-22 |   | Gabriel Lewis | MPLS/54KXGS/316204/GL | 467.98 |   |   |   |
| B057 | Farmington | Farmington | NM | West | C | 15 | 5 | 2026-04-28 |   | Gabriel Lewis | MPLS/39KXGS/523978/GL | 523.21 |   |   |   |
| B059 | Borger | Borger | TX | West | C | 12 | 5 | 2026-04-30 |   | Gabriel Lewis | MPLS/79KXGS/250148/GL | 517.91 |   |   |   |
| B060 | Oklahoma City | Oklahoma City | OK | West | B | 34 | 6 | 2026-05-05 |   | Gabriel Lewis | MPLS/22KXGS/552485/GL | 907.91 |   |   |   |
| B061 | Tulsa | Tulsa | OK | West | B | 31 | 6 | 2026-05-07 |   | Gabriel Lewis | MPLS/53KXGS/471500/GL | 846.36 |   |   |   |
| B065 | Mobile | Mobile | AL | East | B | 24 | 6 | 2026-05-12 |   | Scott Goldberg | MPLS/45KXGS/763723/GL | 896.28 |   |   |   |
| B066 | Pascagoula | Pascagoula | MS | East | C | 17 | 6 | 2026-05-13 |   | Scott Goldberg | MPLS/96KXGS/637026/GL | 474.08 | Landlord escort required for riser access, 48 hrs notice. |   |   |
| B068 | Laurel | Laurel | MS | East | C | 12 | 6 | 2026-05-19 |   | Scott Goldberg | MPLS/66KXGS/479748/GL | 410.45 | Counter only, no warehouse Wi-Fi. |   |   |
| B062 | Elk City | Elk City | OK | West | C | 14 | 6 | 2026-05-20 | 2026-06-09 | Gabriel Lewis | MPLS/41KXGS/551273/GL | 476.94 | Branch moves to new yard on Hwy 6 first week of June. No cutover at old address. |   |   |
| B064 | Ardmore | Ardmore | OK | West | C | 9 | 6 | 2026-05-26 |   | Gabriel Lewis | MPLS/50KXGS/252527/GL | 449.73 |   |   |   |
| B070 | El Dorado | El Dorado | AR | East | C | 15 | 6 | 2026-05-28 |   | Scott Goldberg | MPLS/85KXGS/600908/GL | 451.13 |   |   |   |
| B071 | Ponca City | Ponca City | OK | West | C | 13 | 6 | 2026-06-02 |   | Gabriel Lewis | MPLS/41KXGS/720320/GL | 429.01 |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |   |
|---|---|---|---|---|---|
| FIX: the report is not right until this is sorted. OK: nothing to do. |   |   |   |   |   |
| Check | Result | What was found | If it says FIX | Totals |   |
| Report date is a Friday inside the log calendar | OK | Friday, March 13, 2026 | Correct the date on Start. Log and Comments run March 13 to December 25, 2026. | 0 | to fix |
| Site list: 48 different sites, each with a baseline | OK | 48 sites | Restore the Sites tab from last week's file. | 0 | to do |
| Carrier\_Orders: columns in the expected order | OK | Headings match | Paste with the top-left cell in A1, headings included. If the export layout changed, the formulas need updating. |   |   |
| Equipment: columns in the expected order | OK | Headings match | Paste with the top-left cell in A1, headings included. If the export layout changed, the formulas need updating. |   |   |
| Change\_Tickets: columns in the expected order | OK | Headings match | Paste with the top-left cell in A1, headings included. If the export layout changed, the formulas need updating. |   |   |
| Carrier\_Orders: every row is inside the formula range | OK | 116 rows of 5,000 | Clear the tab and paste again. If the export is over 5,000 rows, raise 5001 in Formulas &gt; Name Manager. |   |   |
| Equipment: every row is inside the formula range | OK | 169 rows of 5,000 | Clear the tab and paste again. If the export is over 5,000 rows, raise 5001 in Formulas &gt; Name Manager. |   |   |
| Change\_Tickets: every row is inside the formula range | OK | 71 rows of 5,000 | Clear the tab and paste again. If the export is over 5,000 rows, raise 5001 in Formulas &gt; Name Manager. |   |   |
| Carrier\_Orders: export is from this week | OK | Latest activity March 12, 2026 | Old or wrong export, or the report date was not changed. Pull the export again. If nothing really moved this week, carry on. |   |   |
| Equipment: export is from this week | OK | Latest activity March 12, 2026 | Old or wrong export, or the report date was not changed. Pull the export again. If nothing really moved this week, carry on. |   |   |
| Change\_Tickets: export is from this week | OK | Latest activity March 13, 2026 | Old or wrong export, or the report date was not changed. Pull the export again. If nothing really moved this week, carry on. |   |   |
| Date columns hold real dates, not text | OK | 0 text entries | Open the CSV by double-clicking it in Excel, then copy and paste. Do not copy from Notepad or email. |   |   |
| No repeated order or change numbers | OK | 0 repeats | Old rows were left under the new paste. Clear the tab and paste again. |   |   |
| Every order, equipment line and cutover change matches a site | OK | 0 rows with an unknown site code | Find the bad site code in the export and have it corrected at source. |   |   |
| One live primary and one live backup order per site, one disconnect at most | OK | All sites | Ask the carrier desk which order is live and have the other cancelled. The highest order number is used until then. |   |   |
| Every site has equipment lines, and every live line has a date | OK | All sites | Get an estimated delivery date for the line. The forecast ignores it until then. |   |   |
| Change states, close codes and circuit types are ones the rules cover | OK | All known | A new state or code has appeared, or a date is missing on the change. Ask the change owner, or Kelly Harrison if it is a new value. |   |   |
| No cutover is dated after the report date | OK | 0 later cutovers | The exports are newer than the report date. Use the exports pulled on the report date. |   |   |
| Cut over + red + amber + green = 48, and waves add up | OK | 21 + 6 + 5 + 16 = 48 | A formula has been overwritten. Go back to last week's file. |   |   |
| Last week is in the log | OK | Row for March 6 found | Last week's row was not locked. Open last week's saved file and copy its six numbers into the log by value. |   |   |
| Cutover dates agree with every week in the log | OK | 0 weeks differ | A cutover date or close code changed after the week was reported. Do not restate the log. Tell Kelly Harrison. |   |   |
| Every red and amber site has a comment | OK | 11 of 11 | Type the comment on Comments, in this week's column. |   |   |
| Comments fit on one line | OK | All 90 characters or less | Shorten to 90 characters. |   |   |
| Report page has room for the lists | OK | 18 lines needed, room for 26 | On Report, select rows 43 to 64, right-click, Unhide. It still prints on one page. Hide them again when the list is shorter. |   |   |
| This week's log row matches the report | OK | Same | The row was locked before the exports or rules inputs changed. If the report has not gone out, type the live figures over it. |   |   |
| This week's log row is locked | OK | Locked | Start, step 6. Do it last, once everything else reads OK. |   |   |
| Worth chasing this week |   |   |   |   |   |
| Item | Sites | Which | Why it matters |   |   |
| Cut over, but no MPLS disconnect order | 2 | B027 Pleasanton; B041 Gonzales | Meridian keeps billing until an order is placed and completed. |   |   |
| Cutover date passed, change not closed | 1 | B048 Fort Worth | The site counts as cut over only when the change is closed as successful. |   |   |
| Approved cutover in the next 14 days, primary or equipment still open | 1 | B045 Monroe | The approved date stands in the forecast even if the circuit or equipment is late. |   |   |
| Primary circuit date passed, not accepted | 1 | B049 Waco | The forecast keeps using the passed date until the order is accepted or gets a new one. |   |   |
| Equipment date passed, not delivered | 0 | None | The forecast keeps using the passed date until a new one is entered. |   |   |

**Sheet: Calc**

| Calculation, one row per site. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order in site list | Site | Branch | State | Class | Wave | Field lead | Baseline | Not before | MPLS monthly charge | Site note | Label | Primary orders, live | Primary order no. | Primary row | Backup orders, live |
| 1 | B003 | Pasadena | TX | B | 1 | Earl Mejia | 2025-12-02 |   | 798.92 |   | B003 Pasadena | 1 | 410242 | 3 | 1 |
| 2 | B007 | Stafford | TX | B | 1 | Earl Mejia | 2025-12-04 |   | 850.75 |   | B007 Stafford | 1 | 410227 | 1 | 1 |
| 3 | B019 | Conroe | TX | C | 1 | Earl Mejia | 2025-12-09 |   | 429.95 |   | B019 Conroe | 1 | 410262 | 6 | 1 |
| 4 | B012 | Channelview RDC | TX | A | 1 | Earl Mejia | 2025-12-11 |   | 1577.25 | 24x7 site. Cutover window Thu 21:00-01:00 only. | B012 Channelview RDC | 1 | 410236 | 2 | 1 |
| 5 | B002 | Houston Northwest | TX | B | 2 | Earl Mejia | 2026-01-06 |   | 891.11 |   | B002 Houston Northwest | 1 | 410266 | 7 | 1 |
| 6 | B005 | Baytown | TX | B | 2 | Earl Mejia | 2026-01-08 |   | 716.13 |   | B005 Baytown | 1 | 410254 | 5 | 1 |
| 7 | B009 | Texas City | TX | B | 2 | Earl Mejia | 2026-01-13 |   | 816.75 |   | B009 Texas City | 1 | 410282 | 10 | 1 |
| 8 | B011 | Freeport | TX | C | 2 | Earl Mejia | 2026-01-15 |   | 455.96 |   | B011 Freeport | 1 | 410250 | 4 | 1 |
| 9 | B014 | Beaumont | TX | B | 2 | Earl Mejia | 2026-01-20 |   | 818.37 |   | B014 Beaumont | 1 | 410277 | 9 | 1 |
| 10 | B016 | Port Arthur | TX | B | 2 | Earl Mejia | 2026-01-22 |   | 855.52 |   | B016 Port Arthur | 1 | 410308 | 14 | 1 |
| 11 | B021 | Victoria | TX | C | 2 | Earl Mejia | 2026-01-27 |   | 473.52 |   | B021 Victoria | 1 | 410346 | 21 | 1 |
| 12 | B024 | Corpus Christi | TX | B | 2 | Earl Mejia | 2026-01-29 |   | 774.32 |   | B024 Corpus Christi | 1 | 410320 | 16 | 1 |
| 13 | B026 | San Antonio | TX | B | 3 | Earl Mejia | 2026-02-03 |   | 854.47 |   | B026 San Antonio | 1 | 410324 | 17 | 1 |
| 14 | B028 | Pflugerville | TX | C | 3 | Earl Mejia | 2026-02-04 |   | 444.35 |   | B028 Pflugerville | 1 | 410306 | 13 | 1 |
| 15 | B035 | Sulphur | LA | B | 3 | Scott Goldberg | 2026-02-10 |   | 806.89 |   | B035 Sulphur | 1 | 410291 | 11 | 1 |
| 16 | B036 | Lake Charles | LA | C | 3 | Scott Goldberg | 2026-02-11 |   | 446.78 |   | B036 Lake Charles | 1 | 410362 | 24 | 1 |
| 17 | B038 | Lafayette | LA | B | 3 | Scott Goldberg | 2026-02-12 |   | 885.83 |   | B038 Lafayette | 1 | 410342 | 20 | 1 |
| 18 | B033 | Longview | TX | B | 3 | Scott Goldberg | 2026-02-17 |   | 871.51 |   | B033 Longview | 1 | 410327 | 18 | 1 |
| 19 | B031 | Tyler | TX | C | 3 | Scott Goldberg | 2026-02-18 |   | 513.77 |   | B031 Tyler | 1 | 410377 | 27 | 1 |
| 20 | B027 | Pleasanton | TX | C | 3 | Earl Mejia | 2026-02-24 |   | 536.13 | Open 05:00 for rig crews. Done by 04:00. | B027 Pleasanton | 1 | 410508 | 52 | 1 |
| 21 | B030 | Bryan | TX | C | 3 | Earl Mejia | 2026-02-26 |   | 508.22 |   | B030 Bryan | 1 | 410622 | 73 | 1 |
| 22 | B047 | Dallas RDC | TX | A | 4 | Earl Mejia | 2026-03-03 |   | 1244.9 | 24x7 site. Cut whole building in one window. | B047 Dallas RDC | 1 | 410387 | 29 | 1 |
| 23 | B040 | Port Allen | LA | B | 4 | Scott Goldberg | 2026-03-05 |   | 711.64 |   | B040 Port Allen | 1 | 410368 | 25 | 1 |
| 24 | B044 | Shreveport | LA | B | 4 | Scott Goldberg | 2026-03-10 |   | 774.63 |   | B044 Shreveport | 1 | 410383 | 28 | 1 |
| 25 | B041 | Gonzales | LA | B | 4 | Scott Goldberg | 2026-03-11 |   | 714.92 |   | B041 Gonzales | 1 | 410402 | 32 | 1 |
| 26 | B048 | Fort Worth | TX | B | 4 | Earl Mejia | 2026-03-12 |   | 801.52 |   | B048 Fort Worth | 1 | 410409 | 34 | 1 |
| 27 | B042 | Belle Chasse | LA | C | 4 | Scott Goldberg | 2026-03-17 |   | 415.18 | Port access card needed, call branch mgr a day ahead. | B042 Belle Chasse | 1 | 410417 | 36 | 1 |
| 28 | B039 | Houma | LA | B | 4 | Scott Goldberg | 2026-03-19 |   | 857.14 |   | B039 Houma | 1 | 410414 | 35 | 1 |
| 29 | B045 | Monroe | LA | C | 4 | Scott Goldberg | 2026-03-24 |   | 464.52 |   | B045 Monroe | 1 | 410426 | 38 | 1 |
| 30 | B049 | Waco | TX | C | 4 | Earl Mejia | 2026-03-26 |   | 532.51 |   | B049 Waco | 1 | 410444 | 41 | 1 |
| 31 | B050 | Odessa RDC | TX | A | 5 | Gabriel Lewis | 2026-04-07 | 2026-04-01 | 1247.61 | No changes at RDC during quarter-end count, 3/23-3/31. | B050 Odessa RDC | 1 | 410451 | 42 | 1 |
| 32 | B051 | Midland | TX | B | 5 | Gabriel Lewis | 2026-04-08 |   | 750.69 |   | B051 Midland | 1 | 410519 | 55 | 1 |
| 33 | B058 | Lubbock | TX | C | 5 | Gabriel Lewis | 2026-04-09 |   | 495.75 |   | B058 Lubbock | 1 | 410527 | 56 | 1 |
| 34 | B053 | Big Spring | TX | C | 5 | Gabriel Lewis | 2026-04-14 |   | 479.87 |   | B053 Big Spring | 1 | 410585 | 64 | 1 |
| 35 | B052 | Pecos | TX | C | 5 | Gabriel Lewis | 2026-04-15 |   | 430.58 |   | B052 Pecos | 1 | 410534 | 57 | 1 |
| 36 | B055 | Hobbs | NM | B | 5 | Gabriel Lewis | 2026-04-21 |   | 779.91 |   | B055 Hobbs | 1 | 410603 | 70 | 1 |
| 37 | B056 | Carlsbad | NM | C | 5 | Gabriel Lewis | 2026-04-22 |   | 467.98 |   | B056 Carlsbad | 1 | 410730 | 93 | 1 |
| 38 | B057 | Farmington | NM | C | 5 | Gabriel Lewis | 2026-04-28 |   | 523.21 |   | B057 Farmington | 1 | 410629 | 74 | 1 |
| 39 | B059 | Borger | TX | C | 5 | Gabriel Lewis | 2026-04-30 |   | 517.91 |   | B059 Borger | 1 | 410647 | 77 | 1 |

… (the rest is in the original file)

## NET-2417\_weekly\_report\_2026-03-13.pdf

[Open the file](output/NET-2417_weekly_report_2026-03-13.pdf) · PDF, 34 KB

```
NET-2417 Branch WAN Refresh: weekly report
Report date: Friday, March 13, 2026
Cut over vs. baseline to date
Cut over vs. all sites
Red
Amber
Green
Forecast finish vs. baseline finish
21 of 26
21 of 48
6
5
16
June 25, 2026
5 behind baseline
44% of project
+1 from 3/6
no change from 3/6
-3 from 3/6
Baseline June 2, 2026, 23 days late
By wave
Cumulative cutovers by week, all sites (March 13: baseline 26, actual 21)
Wave
Sites
Cut over
Ready
In progress
Red
Amber
Green
Last baseline Last forecast
1
4
4
4
-
-
-
-
-
-
12/11/25
12/11/25
2
8
8
8
-
-
-
-
-
-
1/29/26
2/3/26
3
9
9
7
1
1
-
1
1
-
2/26/26
4/17/26
4
9
5
2
3
4
-
2
-
5
3/26/26
3/27/26
5
9
-
-
-
9
-
1
2
6
4/30/26
5/22/26
6
9
-
-
-
7
2
2
2
5
6/2/26
6/25/26
Total
48
26
21
4
21
2
6
5
16
6/2/26
6/25/26
Red and amber sites (6 red, 5 amber)
Status
Site
Wave
Field lead
Baseline
Forecast
Days late Waiting on
Comment
Red
B033 Longview
3
Scott Goldberg
2/17/26
4/17/26
59
Primary accepted
Railroad crossing permit open, approval expected late March. Circuit due April 3.
Red
B052 Pecos
5
Gabriel Lewis
4/15/26
5/22/26
37
Primary accepted
1.4 mi of new aerial fiber, pole make-ready not finished. Circuit due May 8.
Red
B070 El Dorado
6
Scott Goldberg
5/28/26
6/25/26
28
Primary ordered
Not ordered: building entry agreement unsigned. Circuit due June 11 if ordered now.
Red
B047 Dallas RDC
4
Earl Mejia
3/3/26
3/27/26
24
Equipment on site
3 of 4 access switches backordered, due March 20. Cutover change raised on delivery.
Red
B071 Ponca City
6
Gabriel Lewis
6/2/26
6/25/26
23
Primary ordered
Not ordered: two quotes in, carrier not picked. Circuit due June 11 if ordered now.
Red
B044 Shreveport
4
Scott Goldberg
3/10/26
3/24/26
14
Change approved
March 10 cutover backed out, suspect carrier optic. Retry March 24, not yet approved.
Amber
B030 Bryan
3
Earl Mejia
2/26/26
3/18/26
20
Cutover
Circuit late: fiber swapped for fixed wireless, accepted March 9. Cutover March 18.
Amber
B062 Elk City
6
Gabriel Lewis
5/20/26
6/9/26
20
Primary accepted
Branch moves yards first week of June, no cutover before June 9. Circuit due May 12.
Amber
B058 Lubbock
5
Gabriel Lewis
4/9/26
4/24/26
15
Primary accepted
City street-cut moratorium through March 31 delayed the circuit. Now due April 10.
Amber
B065 Mobile
6
Scott Goldberg
5/12/26
5/27/26
15
Primary accepted
Carrier still in engineering, no due date yet. Site survey rescheduled to March 19.
Amber
B053 Big Spring
5
Gabriel Lewis
4/14/26
4/14/26
0
Primary accepted
Fiber count short at carrier office. Carrier to confirm March 31 date by March 20.
Next 14 days
Approved cutovers
March 14 to March 27
MPLS still billing after cutover
Date
Site
Wave
Field lead
Still open
11 sites, $8,311.45 a month in total. More than 45 days past cutover:
3/17/26 B042 Belle Chasse
4
Scott Goldberg
None
B012 Channelview RDC, 92 days, $1,577.25 a month
3/18/26 B030 Bryan
3
Earl Mejia
None
B016 Port Arthur, 50 days, $855.52 a month
3/19/26 B039 Houma
4
Scott Goldberg
Backup
3/24/26 B045 Monroe
4
Scott Goldberg
Equipment
Source: carrier order, equipment and change ticket exports, close of business March 13, 2026. Definitions: Reporting Rules Rev 3. Red: over 21 days late, or backed out with no later change approved. Amber: 8 to 21 days late, or primary circuit not accepted and in jeopardy.
Baseline 
to date
Not 
started
12/5 12/19
1/2
1/16
1/30
2/13
2/27
3/13
3/27
4/10
4/24
5/8
5/22
6/5
6/19
0
12
24
36
48
Baseline
Actual
```
