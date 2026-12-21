# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## May\_2026\_Report\_Workbook.xlsx

[Open the file](output/May_2026_Report_Workbook.xlsx) · Excel workbook, 754 KB

**Sheet: Start here**

| May 2026 network report: the numbers behind it |   |
|---|---|
| Every figure in the report traces back to this workbook. Change a blue input and the totals follow. |   |
| If a partner calls about a building |   |
| Step 1 | Open "Look up a building" and pick the building in the yellow cell. It shows every outage, what was counted and why, the availability sum and the credit. |
| Step 2 | Each outage gives its ticket number and log line numbers. "Log records" has the exact log text for those lines. |
| Step 3 | Partner credit totals, May and April, are on "Credits". |
| Report figures |   |
| Credits due, total | 2559 |
| for May | 1605 |
| missed in April | 954 |
| Resident-weighted availability | 0.9939 |
| Buildings below 99.50% | 9 |
| Internet transit, billable (Mbps) | 3040 |
| Data delivered (TB) | 509.612 |
| Help desk tickets opened | 191 |
| April resident-weighted availability, corrected | 0.9975 |
| Sheets |   |
| Look up a building | One building at a time. Start here for partner questions |
| Buildings | All 14 buildings: minutes, availability, credit, data. Report Sections 2 and 6 |
| Outages | Every drop at every building, with times, cause, rule applied and proof. Report Section 3 |
| Credits | Credits by partner and building, May and April. Report Section 6 |
| Fund measure | Resident-weighted availability and what cost the most. Report Sections 1 and 2 |
| April correction | April as reported and as corrected. Report Sections 6 and 8 |
| Planned work | The five-business-day notice test. Report Section 4 |
| Monitoring check | Why the monitoring summary does not match the report |
| Transit | Carrier invoice against the service order. Report Section 5 |
| Transit samples | The 5-minute readings behind it |
| Data delivered | Counter readings. Report Section 2 |
| Help desk | Ticket counts. Report Section 7 |
| Tickets | The tickets, without unit or phone number |
| Log records | Log lines and monitoring events, word for word |
| Ground rules |   |
| Time | May runs from 12:00 AM May 1 to 12:00 AM June 1, Eastern. Logs and monitoring are in UTC, 4 hours ahead. The carrier bills on a UTC month. |
| Outage times | From the router and radio logs, which record the link dropping and returning. Monitoring, resident traffic and tickets were used to check them and to catch what the logs or monitoring missed. |
| Rounding | Each outage to the nearest minute. Availability to two decimals, then the tier. |
| Colors | Blue text was typed in from a record. Black text is a formula or a label. Shaded rows are buildings below 99.50%. |

**Sheet: Look up a building**

| Look up a building |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pick a building in the yellow cell. Everything below changes to match. |   |   |   |   |   |   |   |   |   |
| Building | Mount Holly Towers |   |   |   | April, corrected |   |   |   |   |
| Partner | Druid Ridge Housing Partners |   |   |   | Minutes as first reported | 0 |   |   |   |
| Active subs, May 31 | 141 |   |   |   | Minutes corrected | 0 |   |   |   |
| Monthly building fee | 2400 |   |   |   | Availability as first reported | 1 |   |   |   |
| Minutes off, all causes | 310 |   |   |   | Availability corrected | 1 |   |   |   |
| less: not counted | 37 |   |   |   | April credit owed | 0 |   |   |   |
| plus: joined drops | 0 |   |   |   | May + April credit | 240 |   |   |   |
| Minutes counted | 273 |   |   |   |   |   |   |   |   |
| Minutes in May | 44640 |   |   |   |   |   |   |   |   |
| Availability = (minutes in May - counted) / minutes in May | 0.9939 |   |   |   |   |   |   |   |   |
| Credit rate (Schedule B4) | 0.1 |   |   |   |   |   |   |   |   |
| May credit = fee x rate | 240 |   |   |   |   |   |   |   |   |
| Data delivered (TB) | 51.5894 |   |   |   |   |   |   |   |   |
| Outages in May |   |   |   |   |   |   |   |   |   |
| Off (Eastern) | Back (Eastern) | Minutes off | Not counted | Joined | Minutes counted | Cause | How the service standard was applied | Ticket | Log lines and other proof |
| 2026-05-06 01:12 | 2026-05-06 01:49 | 37 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead | HD-26914 | Log lines 649, 651, 655 |
| 2026-05-12 10:05 | 2026-05-12 10:45 | 40 | 0 | 0 | 40 | Roof radio knocked out of line during roof painting, re-aimed | Counted in full | HD-26953 | Log lines 1453, 1456 |
| 2026-05-28 00:36 | 2026-05-28 04:29 | 233 | 0 | 0 | 233 | Planned roof radio replacement | Counted in full: notice sent May 20 was 4 full business days ahead, 5 are required (May 25 was a holiday) | HD-27054 | Log lines 3362, 3380 |

**Sheet: Buildings**

| Availability and credits by building, May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes come from the Outages sheet. Credit tiers are Schedule B, section B4. Report Sections 2 and 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Building | Partner | Hub | Active subs 5/31 | Monthly fee | Minutes off (all causes) | Not counted | Added by joining | Minutes counted | Availability (partner standard) | Credit rate | Credit | Data delivered (TB) | Lost subscriber-minutes (Fund) |
| B01 | Auchentoroly Gardens | Druid Ridge Housing Partners | hub-north | 118 | 2040 | 63 | 37 | 0 | 26 | 0.9994 | 0 | 0 | 44.7992 | 7434 |
| B02 | Liberty Heights Commons | Druid Ridge Housing Partners | hub-north | 96 | 1680 | 382 | 37 | 0 | 345 | 0.9923 | 0.1 | 168 | 36.8591 | 36672 |
| B03 | Whittier House | Westside Senior Residences Trust | hub-north | 74 | 1260 | 177 | 37 | 0 | 140 | 0.9969 | 0 | 0 | 28.0215 | 13098 |
| B04 | Reservoir View Apartments | Druid Ridge Housing Partners | hub-north | 132 | 2250 | 389 | 257 | 0 | 132 | 0.997 | 0 | 0 | 47.3549 | 51348 |
| B05 | Gwynns Falls Terrace | Harlem Square Homes, Inc. | hub-north | 88 | 1560 | 350 | 37 | 0 | 313 | 0.993 | 0.1 | 156 | 33.7949 | 30800 |
| B06 | Mount Holly Towers | Druid Ridge Housing Partners | hub-north | 141 | 2400 | 310 | 37 | 0 | 273 | 0.9939 | 0.1 | 240 | 51.5894 | 43710 |
| B07 | Poplar Grove Residences | Westside Senior Residences Trust | hub-north | 63 | 1080 | 270 | 37 | 0 | 233 | 0.9948 | 0.1 | 108 | 23.0517 | 17010 |
| B08 | Edmondson Square | Harlem Square Homes, Inc. | hub-north | 109 | 1860 | 349 | 262 | 0 | 87 | 0.9981 | 0 | 0 | 38.7077 | 38041 |
| B09 | Carroll Park Lofts | Harlem Square Homes, Inc. | hub-south | 127 | 2160 | 243 | 0 | 0 | 243 | 0.9946 | 0.1 | 216 | 45.7741 | 30861 |
| B10 | Bayard Street Apartments | Harlem Square Homes, Inc. | hub-south | 84 | 1440 | 397 | 0 | 0 | 397 | 0.9911 | 0.1 | 144 | 31.1667 | 33348 |
| B11 | Wilkens Manor | Westside Senior Residences Trust | hub-south | 102 | 1740 | 17 | 0 | 0 | 17 | 0.9996 | 0 | 0 | 39.6602 | 1734 |
| B12 | Ramsay Court | Harlem Square Homes, Inc. | hub-south | 71 | 1200 | 264 | 0 | 0 | 264 | 0.9941 | 0.1 | 120 | 26.2192 | 18744 |
| B13 | Monroe Street Homes | Druid Ridge Housing Partners | hub-south | 115 | 1980 | 243 | 0 | 0 | 243 | 0.9946 | 0.1 | 198 | 41.8089 | 27945 |
| B14 | Mill Hill House | Westside Senior Residences Trust | hub-south | 58 | 1020 | 373 | 0 | 99 | 472 | 0.9894 | 0.25 | 255 | 20.8046 | 21634 |
|   | Total |   |   | 1378 | 23670 | 3827 | 741 | 99 | 3185 | 9 of 14 below |   | 1605 | 509.612 | 372379 |
|   | Shaded rows are below 99.50%. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Month and tiers |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Minutes | 44640 | May 1 12:00 AM to June 1 12:00 AM, Eastern |   |   |   |   |   |   |   |   |   |   |   |
|   | Credit tiers (Schedule B4) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 99.50% or higher | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 99.00% to 99.49% | 0.1 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 98.00% to 98.99% | 0.25 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Below 98.00% | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Outages**

| Every outage, building by building |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per building per drop, in time order within each building. Blue = taken from the records. Black = worked out here. Report Section 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Site | Building | Off (UTC, as logged) | Back (UTC, as logged) | Off (Eastern) | Back (Eastern) | Counts from / to month edge? | Minutes off in May | Not counted from | Not counted to | Minutes not counted | Minutes added by joining | Minutes counted | Cause | How the service standard was applied |
| 1 | B01 | Auchentoroly Gardens | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 2 | B01 | Auchentoroly Gardens | 2026-05-21 15:32 | 2026-05-21 15:58 | 2026-05-21 11:32 | 2026-05-21 11:58 | All in May | 26 |   |   | 0 | 0 | 26 | Safety outlet in the roof cabinet tripped, reset | Counted: our cabinet, not a utility failure |
| 3 | B02 | Liberty Heights Commons | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 4 | B02 | Liberty Heights Commons | 2026-05-09 20:34 | 2026-05-10 02:19 | 2026-05-09 16:34 | 2026-05-09 22:19 | All in May | 345 |   |   | 0 | 0 | 345 | A settings change on the building switch left out the residents' network. Setting restored | Counted in full |
| 5 | B03 | Whittier House | 2026-05-01 01:50 | 2026-05-01 05:20 | 2026-04-30 21:50 | 2026-05-01 01:20 | Began in April | 80 |   |   | 0 | 0 | 80 | Corroded connector on the roof radio, replaced | Counted from midnight May 1. The first 130 minutes (from 9:50 PM Apr 30) belong to April |
| 6 | B03 | Whittier House | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 7 | B03 | Whittier House | 2026-05-15 17:10 | 2026-05-15 18:10 | 2026-05-15 13:10 | 2026-05-15 14:10 | All in May | 60 |   |   | 0 | 0 | 60 | Power unit for the roof radio failed, replaced | Counted in full |
| 8 | B04 | Reservoir View Apartments | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 9 | B04 | Reservoir View Apartments | 2026-05-14 04:20 | 2026-05-14 09:50 | 2026-05-14 00:20 | 2026-05-14 05:50 | All in May | 330 | 2026-05-14 | 2026-05-14 04:00 | 220 | 0 | 110 | Planned switch replacement. Conduit was blocked and new fiber had to be pulled, so work ran 1 hour 50 minutes past the window | Split: 12:20 to 4:00 AM not counted (notice sent May 5, 6 full business days ahead); 4:00 to 5:50 AM counted |
| 10 | B04 | Reservoir View Apartments | 2026-05-27 19:15 | 2026-05-27 19:37 | 2026-05-27 15:15 | 2026-05-27 15:37 | All in May | 22 |   |   | 0 | 0 | 22 | Loose power cord behind the new switch, secured | Counted in full |
| 11 | B05 | Gwynns Falls Terrace | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 12 | B05 | Gwynns Falls Terrace | 2026-05-23 03:05 | 2026-05-23 08:18 | 2026-05-22 23:05 | 2026-05-23 04:18 | All in May | 313 |   |   | 0 | 0 | 313 | Radio port at Hub North locked up, restarted | Counted in full |
| 13 | B06 | Mount Holly Towers | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 14 | B06 | Mount Holly Towers | 2026-05-12 14:05 | 2026-05-12 14:45 | 2026-05-12 10:05 | 2026-05-12 10:45 | All in May | 40 |   |   | 0 | 0 | 40 | Roof radio knocked out of line during roof painting, re-aimed | Counted in full |
| 15 | B06 | Mount Holly Towers | 2026-05-28 04:36 | 2026-05-28 08:29 | 2026-05-28 00:36 | 2026-05-28 04:29 | All in May | 233 |   |   | 0 | 0 | 233 | Planned roof radio replacement | Counted in full: notice sent May 20 was 4 full business days ahead, 5 are required (May 25 was a holiday) |
| 16 | B07 | Poplar Grove Residences | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 17 | B07 | Poplar Grove Residences | 2026-05-28 04:36 | 2026-05-28 08:29 | 2026-05-28 00:36 | 2026-05-28 04:29 | All in May | 233 |   |   | 0 | 0 | 233 | Planned roof radio replacement | Counted in full: notice sent May 20 was 4 full business days ahead, 5 are required (May 25 was a holiday) |
| 18 | B08 | Edmondson Square | 2026-05-06 05:12 | 2026-05-06 05:49 | 2026-05-06 01:12 | 2026-05-06 01:49 | All in May | 37 | 2026-05-06 01:00 | 2026-05-06 04:00 | 37 | 0 | 0 | Planned software update at the Hub North router | Not counted: inside the 1:00 to 4:00 AM window; notice sent Apr 24, 7 full business days ahead |
| 19 | B08 | Edmondson Square | 2026-05-19 20:21 | 2026-05-20 01:33 | 2026-05-19 16:21 | 2026-05-19 21:33 | All in May | 312 | 2026-05-19 17:40 | 2026-05-19 21:25 | 225 | 0 | 87 | Building lost utility power 3:40 to 9:25 PM. Our cabinet batteries ran out after 41 minutes | Split: the first two hours of the power failure count (to 5:40 PM), and so does the time after power returned. 5:40 to 9:25 PM is not counted |
| 20 | B09 | Carroll Park Lofts | 2026-05-17 22:52 | 2026-05-18 02:55 | 2026-05-17 18:52 | 2026-05-17 22:55 | All in May | 243 |   |   | 0 | 0 | 243 | Hub South power supply (rectifier) module failed, same unit as Apr 17. Replaced with our spare | Counted in full |
| 21 | B10 | Bayard Street Apartments | 2026-05-17 22:52 | 2026-05-18 02:55 | 2026-05-17 18:52 | 2026-05-17 22:55 | All in May | 243 |   |   | 0 | 0 | 243 | Hub South power supply (rectifier) module failed, same unit as Apr 17. Replaced with our spare | Counted in full |
| 22 | B10 | Bayard Street Apartments | 2026-06-01 01:26 | 2026-06-01 06:10 | 2026-05-31 21:26 | 2026-06-01 02:10 | Ended in June | 154 |   |   | 0 | 0 | 154 | Roof radio failed, replaced with a demonstration unit | Counted to midnight May 31. The last 130 minutes (to 2:10 AM June 1) belong to June |
| 23 | B11 | Wilkens Manor | 2026-05-26 17:24 | 2026-05-26 17:41 | 2026-05-26 13:24 | 2026-05-26 13:41 | All in May | 17 |   |   | 0 | 0 | 17 | Switch part reseated during our inspection; main and backup links both dropped | Counted: no notice was sent |
| 24 | B12 | Ramsay Court | 2026-05-11 12:47 | 2026-05-11 13:08 | 2026-05-11 08:47 | 2026-05-11 09:08 | All in May | 21 |   |   | 0 | 0 | 21 | Network cabinet was unplugged during floor cleaning, plugged back in | Counted: any cause counts, including building staff |
| 25 | B12 | Ramsay Court | 2026-05-17 22:52 | 2026-05-18 02:55 | 2026-05-17 18:52 | 2026-05-17 22:55 | All in May | 243 |   |   | 0 | 0 | 243 | Hub South power supply (rectifier) module failed, same unit as Apr 17. Replaced with our spare | Counted in full |
| 26 | B13 | Monroe Street Homes | 2026-05-17 22:52 | 2026-05-18 02:55 | 2026-05-17 18:52 | 2026-05-17 22:55 | All in May | 243 |   |   | 0 | 0 | 243 | Hub South power supply (rectifier) module failed, same unit as Apr 17. Replaced with our spare | Counted in full |
| 27 | B14 | Mill Hill House | 2026-05-17 22:52 | 2026-05-18 02:55 | 2026-05-17 18:52 | 2026-05-17 22:55 | All in May | 243 |   |   | 0 | 0 | 243 | Hub South power supply (rectifier) module failed, same unit as Apr 17. Replaced with our spare | Counted in full |
| 28 | B14 | Mill Hill House | 2026-05-19 20:08 | 2026-05-19 20:19 | 2026-05-19 16:08 | 2026-05-19 16:19 | All in May | 11 |   |   | 0 | 0 | 11 | Heavy rain on the radio path to Hub South | Counted. First drop of the storm |
| 29 | B14 | Mill Hill House | 2026-05-19 20:27 | 2026-05-19 20:35 | 2026-05-19 16:27 | 2026-05-19 16:35 | All in May | 8 |   |   | 0 | 8 | 16 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 30 | B14 | Mill Hill House | 2026-05-19 20:44 | 2026-05-19 21:01 | 2026-05-19 16:44 | 2026-05-19 17:01 | All in May | 17 |   |   | 0 | 9 | 26 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 31 | B14 | Mill Hill House | 2026-05-19 21:09 | 2026-05-19 21:14 | 2026-05-19 17:09 | 2026-05-19 17:14 | All in May | 5 |   |   | 0 | 8 | 13 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 32 | B14 | Mill Hill House | 2026-05-19 21:26 | 2026-05-19 21:41 | 2026-05-19 17:26 | 2026-05-19 17:41 | All in May | 15 |   |   | 0 | 12 | 27 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 33 | B14 | Mill Hill House | 2026-05-19 21:53 | 2026-05-19 22:02 | 2026-05-19 17:53 | 2026-05-19 18:02 | All in May | 9 |   |   | 0 | 12 | 21 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 34 | B14 | Mill Hill House | 2026-05-19 22:15 | 2026-05-19 22:26 | 2026-05-19 18:15 | 2026-05-19 18:26 | All in May | 11 |   |   | 0 | 13 | 24 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 35 | B14 | Mill Hill House | 2026-05-19 22:39 | 2026-05-19 22:46 | 2026-05-19 18:39 | 2026-05-19 18:46 | All in May | 7 |   |   | 0 | 13 | 20 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 36 | B14 | Mill Hill House | 2026-05-19 22:58 | 2026-05-19 23:12 | 2026-05-19 18:58 | 2026-05-19 19:12 | All in May | 14 |   |   | 0 | 12 | 26 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 37 | B14 | Mill Hill House | 2026-05-19 23:24 | 2026-05-19 23:51 | 2026-05-19 19:24 | 2026-05-19 19:51 | All in May | 27 |   |   | 0 | 12 | 39 | Heavy rain on the radio path to Hub South | Counted. Drops less than 15 minutes apart count as one outage, so the gap before this drop counts too |
| 38 | B14 | Mill Hill House | 2026-05-20 00:30 | 2026-05-20 00:36 | 2026-05-19 20:30 | 2026-05-19 20:36 | All in May | 6 |   |   | 0 | 0 | 6 | Heavy rain on the radio path to Hub South | Counted on its own: 39 minutes after the previous drop |
|   |   | Total |   |   |   |   |   | 3827 |   |   | 741 | 99 | 3185 |   |   |
|   |   | Not in this list, on purpose: |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | May 17, Wilkens Manor: switched to its backup link through Hub North in 38 seconds (log 22:52:03 to 22:52:41 UTC). Under one minute, so not an outage. Its traffic kept flowing all evening. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | May 7, moving one internet connection to a new router: all traffic ran on the other connection. No building lost service. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | May 21, Carroll Park Lofts: planned work was cancelled on May 19. No drop in the logs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | May 22 10:14 PM to May 23 6:41 AM, all equipment shown "down" or "unreachable" in monitoring: our office lost its link, not the network. The router log shows only the office line dropping. Gwynns Falls Terrace did go down separately that night and is listed. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Credits**

| Service credits owed |   |   |   |
|---|---|---|---|
| Schedule B4: credit = monthly building fee x tier. A credit missed in an earlier month of the same year is owed too. Report Section 6. |   |   |   |
| Partner | May 2026 | April 2026 (missed) | Total to credit |
| Druid Ridge Housing Partners | 606 | 198 | 804 |
| Harlem Square Homes, Inc. | 636 | 480 | 1116 |
| Westside Senior Residences Trust | 363 | 276 | 639 |
| Total | 1605 | 954 | 2559 |
| Building | May credit | April credit | Total |
| Auchentoroly Gardens | 0 | 0 | 0 |
| Liberty Heights Commons | 168 | 0 | 168 |
| Whittier House | 0 | 0 | 0 |
| Reservoir View Apartments | 0 | 0 | 0 |
| Gwynns Falls Terrace | 156 | 0 | 156 |
| Mount Holly Towers | 240 | 0 | 240 |
| Poplar Grove Residences | 108 | 0 | 108 |
| Edmondson Square | 0 | 0 | 0 |
| Carroll Park Lofts | 216 | 216 | 432 |
| Bayard Street Apartments | 144 | 144 | 288 |
| Wilkens Manor | 0 | 174 | 174 |
| Ramsay Court | 120 | 120 | 240 |
| Monroe Street Homes | 198 | 198 | 396 |
| Mill Hill House | 255 | 102 | 357 |
| Total | 1605 | 954 | 2559 |

**Sheet: Fund measure**

| Resident-weighted availability, May 2026 |   |   |   |
|---|---|---|---|
| Exhibit C2: actual minutes off, every cause, weighted by active subscriptions. No time left out and no joining. Report Sections 1 and 2. |   |   |   |
| Lost subscriber-minutes | 372379 |   | Minutes off x active subscriptions, added over 14 buildings |
| Active subscriptions, May 31 | 1378 |   | Site list |
| Minutes in May | 44640 |   |   |
| Resident-weighted availability | 0.9939 |   | 1 - lost / (subscriptions x minutes) |
| Target | 0.995 |   | Exhibit C3 |
| Met? | No, below target |   |   |
| What cost the most | Lost subscriber-minutes | Share | Where and when |
| Planned work | 121469 | 0.3262 | Hub North May 6, Reservoir View May 14, Mount Holly and Poplar Grove May 28 |
| Hub South power supply | 110565 | 0.2969 | Five buildings, May 17 |
| Building power, Edmondson | 34008 | 0.0913 | Edmondson Square, May 19 |
| Settings change, Liberty Heights | 33120 | 0.0889 | Liberty Heights Commons, May 9 |
| Stuck radio port, Gwynns Falls Terrace | 27544 | 0.074 | Gwynns Falls Terrace, May 22 to 23 |
| Other repairs | 45673 | 0.1227 | Nine smaller events |
| Total | 372379 | 1 | Agrees with the total above |
| For reference: without the planned work | 0.9959 |   |   |

**Sheet: April correction**

| April 2026, corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| April used the monitoring summary, which leaves out "unreachable" time. It missed the Apr 17 Hub South outage and the start of the Apr 30 Whittier House outage. Report Sections 6 and 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes in April |   | 43200 |   |   |   |   |   |   |   |   |   |   |   |
| Site | Building | Partner | Active subs (April report) | Minutes, as reported | Availability, as reported | Minutes left out | Minutes, corrected | Availability, corrected | Credit rate | Monthly fee | Credit owed | Lost sub-minutes, as reported | Lost sub-minutes, corrected |
| B01 | Auchentoroly Gardens | Druid Ridge Housing Partners | 116 | 47 | 0.9989 | 0 | 47 | 0.9989 | 0 | 2040 | 0 | 5452 | 5452 |
| B02 | Liberty Heights Commons | Druid Ridge Housing Partners | 95 | 0 | 1 | 0 | 0 | 1 | 0 | 1680 | 0 | 0 | 0 |
| B03 | Whittier House | Westside Senior Residences Trust | 74 | 0 | 1 | 130 | 130 | 0.997 | 0 | 1260 | 0 | 0 | 9620 |
| B04 | Reservoir View Apartments | Druid Ridge Housing Partners | 129 | 19 | 0.9996 | 0 | 19 | 0.9996 | 0 | 2250 | 0 | 2451 | 2451 |
| B05 | Gwynns Falls Terrace | Harlem Square Homes, Inc. | 88 | 0 | 1 | 0 | 0 | 1 | 0 | 1560 | 0 | 0 | 0 |
| B06 | Mount Holly Towers | Druid Ridge Housing Partners | 140 | 0 | 1 | 0 | 0 | 1 | 0 | 2400 | 0 | 0 | 0 |
| B07 | Poplar Grove Residences | Westside Senior Residences Trust | 62 | 16 | 0.9996 | 0 | 16 | 0.9996 | 0 | 1080 | 0 | 992 | 992 |
| B08 | Edmondson Square | Harlem Square Homes, Inc. | 107 | 0 | 1 | 0 | 0 | 1 | 0 | 1860 | 0 | 0 | 0 |
| B09 | Carroll Park Lofts | Harlem Square Homes, Inc. | 126 | 0 | 1 | 232 | 232 | 0.9946 | 0.1 | 2160 | 216 | 0 | 29232 |
| B10 | Bayard Street Apartments | Harlem Square Homes, Inc. | 83 | 0 | 1 | 232 | 232 | 0.9946 | 0.1 | 1440 | 144 | 0 | 19256 |
| B11 | Wilkens Manor | Westside Senior Residences Trust | 99 | 0 | 1 | 232 | 232 | 0.9946 | 0.1 | 1740 | 174 | 0 | 22968 |
| B12 | Ramsay Court | Harlem Square Homes, Inc. | 71 | 28 | 0.9994 | 232 | 260 | 0.994 | 0.1 | 1200 | 120 | 1988 | 18460 |
| B13 | Monroe Street Homes | Druid Ridge Housing Partners | 112 | 0 | 1 | 232 | 232 | 0.9946 | 0.1 | 1980 | 198 | 0 | 25984 |
| B14 | Mill Hill House | Westside Senior Residences Trust | 58 | 0 | 1 | 232 | 232 | 0.9946 | 0.1 | 1020 | 102 | 0 | 13456 |
|   | Total |   | 1360 |   |   |   |   | 6 of 14 below |   |   | 954 | 10883 | 147871 |
|   | Resident-weighted availability |   |   |   |   |   |   |   |   |   |   | 0.9998 | 0.9975 |
| What was left out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hub South, Apr 17 |   | 232 | 1:52 to 5:44 AM. Listed in April's own outage table, and the cause note says the buildings behind the hub could not be reached. All six buildings were cut off: the Wilkens Manor backup link did not go in until Apr 28. |   |   |   |   |   |   |   |   |   |   |
| Whittier House, Apr 30 |   | 130 | 9:50:05 PM to midnight Eastern. The rest of this outage (to 1:20 AM May 1) is in May. Log line 15, ticket HD-26887. |   |   |   |   |   |   |   |   |   |   |
| January to March came from the same monitoring summary. The records to recheck them are not in this folder. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Planned work**

| Planned work and the five-business-day notice rule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Schedule B3(a): five full business days between the day the notice is sent and the day of the work, not counting either. Report Section 4. |   |   |   |   |   |   |   |
| Work | Notice sent | Work date | Full business days between | Enough (5)? | Announced window | Actually off | Result |
| Software update, Hub North | 2026-04-24 11:12 | 2026-05-06 | 7 | Yes | 1:00 to 4:00 AM | 1:12 to 1:49 AM | Not counted: 37 minutes at each of eight buildings |
| Move one internet connection | 2026-04-30 14:05 | 2026-05-07 | 4 | No | 2:00 to 4:00 AM | No interruption | Nothing to count: service stayed on, so the notice rule does not matter here |
| Switch replacement, Reservoir View | 2026-05-05 09:40 | 2026-05-14 | 6 | Yes | 12:00 to 4:00 AM | 12:20 to 5:50 AM | 220 minutes not counted; 110 minutes past the window counted |
| Roof mast, Carroll Park Lofts | 2026-05-12 15:31 | 2026-05-21 | 6 | Yes | 1:00 to 5:00 AM | Cancelled May 19 | Nothing to count. New date to come |
| Roof radios, Mount Holly and Poplar Grove | 2026-05-20 16:48 | 2026-05-28 | 4 | No | 12:30 to 4:30 AM | 12:36 to 4:29 AM | Counted in full: 233 minutes each. The notice had to go out by May 19 |
| Federal holidays |   |   |   |   |   |   |   |
| Memorial Day | 2026-05-25 |   |   |   |   |   |   |
| Juneteenth | 2026-06-19 |   |   |   |   |   |   |
| Independence Day (observed) | 2026-07-03 |   |   |   |   |   |   |
| What the late May 28 notice cost |   |   |   |   |   |   |   |
| Mount Holly Towers credit | 240 | Without it: 40 minutes counted, 99.91%, no credit |   |   |   |   |   |
| Poplar Grove Residences credit | 108 | Without it: 0 minutes counted, 100.00%, no credit |   |   |   |   |   |
| Total | 348 |   |   |   |   |   |   |

**Sheet: Monitoring check**

| Why the report does not use the monitoring summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The summary divides up time by up + down and leaves out "unreachable". It also runs on a UTC month. This compares it with the report. |   |   |   |   |   |   |   |   |
| Site | Building | Monitoring: down (s) | Monitoring: unreachable (s) | Monitoring availability | Report availability | Credit on monitoring figure | Credit in report | Why they differ |
| B01 | Auchentoroly Gardens | 1571 | 32600 | 0.9994 | 0.9994 | 0 | 0 | Small outage, both agree |
| B02 | Liberty Heights Commons | 0 | 32593 | 1 | 0.9923 | 0 | 168 | Switch answered pings all evening while residents had no service on May 9 |
| B03 | Whittier House | 16194 | 32616 | 0.9939 | 0.9969 | 126 | 0 | Includes Apr 30, 9:50 PM to midnight, which belongs to April |
| B04 | Reservoir View Apartments | 21132 | 32620 | 0.992 | 0.997 | 225 | 0 | Charges all of the May 14 job, including the part inside the announced window |
| B05 | Gwynns Falls Terrace | 0 | 32591 | 1 | 0.993 | 0 | 156 | May 22 to 23 outage happened while the office was cut off; shown as "unreachable", not down |
| B06 | Mount Holly Towers | 16375 | 32604 | 0.9938 | 0.9939 | 240 | 240 | Same events, near agreement |
| B07 | Poplar Grove Residences | 13981 | 32612 | 0.9947 | 0.9948 | 108 | 108 | Same event, near agreement |
| B08 | Edmondson Square | 18710 | 32598 | 0.9929 | 0.9981 | 186 | 0 | Charges the long part of the power failure that Schedule B leaves out |
| B09 | Carroll Park Lofts | 0 | 44968 | 1 | 0.9946 | 0 | 216 | May 17 Hub South outage shown as "unreachable", not down |
| B10 | Bayard Street Apartments | 0 | 44946 | 1 | 0.9911 | 0 | 144 | Same as Carroll Park, and stops at 8:00 PM May 31, before that night's outage |
| B11 | Wilkens Manor | 1025 | 44994 | 0.9996 | 0.9996 | 0 | 0 | Near agreement. The May 17 "unreachable" time was not an outage: backup link worked |
| B12 | Ramsay Court | 1268 | 44952 | 0.9995 | 0.9941 | 0 | 120 | May 17 Hub South outage shown as "unreachable" |
| B13 | Monroe Street Homes | 0 | 44999 | 1 | 0.9946 | 0 | 198 | May 17 Hub South outage shown as "unreachable" |
| B14 | Mill Hill House | 7768 | 44977 | 0.997 | 0.9894 | 0 | 255 | May 17 shown as "unreachable"; storm drops not joined |
|   | Total |   |   |   |   | 885 | 1605 |   |

**Sheet: Transit**

| Internet transit: what the carrier billed and what the order says |   |   |   |   |
|---|---|---|---|---|
| Service Order PCS-22817, section 2: 95th percentile of combined traffic on all ports, rounded up. Report Section 5. |   |   |   |   |
| 95th percentile of the month (Mbps) | Our readings | Carrier invoice | Difference | How |
| Readings in the month | 8825 |   |   | Five-minute readings. A full UTC May is 8,928; 103 are missing (May 23, office cut off) |
| Highest 5% set aside | 441 |   |   | The next highest reading is the 95th percentile |
| Port 1 on its own | 1886 | 1886 | 0 | Matches the carrier, so the two sets of readings agree |
| Port 2 on its own | 1898 | 1894 | 4 | Within 4 Mbps of the carrier. Confirms the rebuilt port 2 readings (below) |
| Both ports combined (what the order bills on) | 3040 | 3780 | 740 | The carrier added the two separate peaks. They fell in different parts of the month, so the sum is more than we ever used at the 95th percentile |
| Charge | By the order | Carrier invoice | Overbilled | Rate and source |
| Commit, 2,000 Mbps | 1100 | 1100 | 0 | \$0.55 per Mbps |
| Burst above commit | 728 | 1246 | 518 | \$0.70 per Mbps above 2,000 |
| Two ports | 250 | 250 | 0 | \$125.00 each |
| Total | 2078 | 2596 | 518 | Invoice INV-0626-60418. The overbilled amount is the amount to dispute |
| Last day to dispute in writing | 2026-06-17 |   |   | 15 days from the invoice date, June 2 (order section 3). To Jason Nakamura, jnakamura@patapscocarrier.net |
| Undisputed amount still due | 2078 |   |   | Due July 2 |
| From the service order |   |   |   |   |
| Commit (Mbps) | 2000 |   |   |   |
| Commit rate | 0.55 |   |   |   |
| Burst rate | 0.7 |   |   |   |
| Port charge | 125 |   |   |   |
| How port 2 was rebuilt after May 7 |   |   |   |   |
| The new router was added to monitoring with an old protocol version (SNMP v1). Its traffic counter only goes to about 4.3 billion bytes and then starts over, several times in five minutes. The reading shows the remainder but not how many times it rolled over. |   |   |   |   |
| Traffic into the buildings tells us how many: before May 7 the two ports together tracked the building total within 5 Mbps. One rollover is about 115 Mbps, so in busy hours only one answer fits. Outbound traffic is far below inbound, so inbound sets the bill. |   |   |   |   |
| One rollover, in Mbps | 114.532 |   |   | 4,294,967,296 bytes over 300 seconds |
| Ports vs buildings: multiply by | 1.003 |   |   | Straight-line fit, May 1 to 7, when both ports could be read directly |
| Ports vs buildings: then add (Mbps) | 7.5224 |   |   |   |
| If the 103 missing readings were all low | 3038 |   |   | The lowest the carrier's own combined figure is likely to be. Changes the overbilled amount by under \$2 |

**Sheet: Transit samples**

| Five-minute traffic readings, May 2026 (UTC billing month) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Mbps into our network over the five minutes ending at the time shown. Port 2 moved to edge2 on May 7. |   |   |   |   |   |   |   |   |
| Time (UTC) | Port 1 | Port 2, read directly | Port 2, counter remainder | All buildings, total | Times counter rolled over | Port 2 | Combined | Note |
| 2026-05-01 00:05 | 1628.83 | 1576.08 |   | 3189.08 |   | 1576.08 | 3204.91 |   |
| 2026-05-01 00:10 | 1638.71 | 1541.45 |   | 3162.78 |   | 1541.45 | 3180.16 |   |
| 2026-05-01 00:15 | 1670.77 | 1560.67 |   | 3216.28 |   | 1560.67 | 3231.43 |   |
| 2026-05-01 00:20 | 1710.02 | 1556.99 |   | 3249.93 |   | 1556.99 | 3267.01 |   |
| 2026-05-01 00:25 | 1716.29 | 1575.88 |   | 3274.39 |   | 1575.88 | 3292.17 |   |
| 2026-05-01 00:30 | 1747.72 | 1598.06 |   | 3326.26 |   | 1598.06 | 3345.78 |   |
| 2026-05-01 00:35 | 1741.69 | 1600.95 |   | 3324.74 |   | 1600.95 | 3342.64 |   |
| 2026-05-01 00:40 | 1686.44 | 1578.94 |   | 3247.02 |   | 1578.94 | 3265.38 |   |
| 2026-05-01 00:45 | 1682.43 | 1568.44 |   | 3233.67 |   | 1568.44 | 3250.86 |   |
| 2026-05-01 00:50 | 1735.94 | 1578.41 |   | 3298.59 |   | 1578.41 | 3314.35 |   |
| 2026-05-01 00:55 | 1758.05 | 1533.69 |   | 3275.1 |   | 1533.69 | 3291.73 |   |
| 2026-05-01 01:00 | 1741.22 | 1499.69 |   | 3224.67 |   | 1499.69 | 3240.91 |   |
| 2026-05-01 01:05 | 1709.73 | 1473.45 |   | 3167.91 |   | 1473.45 | 3183.19 |   |
| 2026-05-01 01:10 | 1672.54 | 1477.42 |   | 3135.53 |   | 1477.42 | 3149.96 |   |
| 2026-05-01 01:15 | 1645.38 | 1434.61 |   | 3064.56 |   | 1434.61 | 3079.99 |   |
| 2026-05-01 01:20 | 1623.26 | 1439.14 |   | 3045.45 |   | 1439.14 | 3062.4 |   |
| 2026-05-01 01:25 | 1588.22 | 1456.66 |   | 3027.06 |   | 1456.66 | 3044.88 |   |
| 2026-05-01 01:30 | 1566.85 | 1440.17 |   | 2991.83 |   | 1440.17 | 3007.02 |   |
| 2026-05-01 01:35 | 1560.16 | 1421.48 |   | 2963.26 |   | 1421.48 | 2981.63 |   |
| 2026-05-01 01:40 | 1514.24 | 1375.33 |   | 2873.53 |   | 1375.33 | 2889.57 |   |
| 2026-05-01 01:45 | 1531.35 | 1424.28 |   | 2940.63 |   | 1424.28 | 2955.63 |   |
| 2026-05-01 01:50 | 1523.11 | 1446.58 |   | 2949.85 |   | 1446.58 | 2969.7 |   |
| 2026-05-01 01:55 | 1437.52 | 1348.53 |   | 2773.71 |   | 1348.53 | 2786.05 |   |
| 2026-05-01 02:00 | 1462.86 | 1341.45 |   | 2788.48 |   | 1341.45 | 2804.31 |   |
| 2026-05-01 02:05 | 1449.85 | 1331.45 |   | 2765.25 |   | 1331.45 | 2781.29 |   |
| 2026-05-01 02:10 | 1394.43 | 1285.53 |   | 2662.94 |   | 1285.53 | 2679.96 |   |
| 2026-05-01 02:15 | 1366.86 | 1296.25 |   | 2647.52 |   | 1296.25 | 2663.11 |   |
| 2026-05-01 02:20 | 1302.71 | 1258.73 |   | 2547.29 |   | 1258.73 | 2561.45 |   |
| 2026-05-01 02:25 | 1287.87 | 1208.84 |   | 2481.09 |   | 1208.84 | 2496.71 |   |
| 2026-05-01 02:30 | 1232.88 | 1196.01 |   | 2412.58 |   | 1196.01 | 2428.89 |   |
| 2026-05-01 02:35 | 1191.73 | 1197.41 |   | 2373.9 |   | 1197.41 | 2389.14 |   |
| 2026-05-01 02:40 | 1155.42 | 1126.2 |   | 2266.53 |   | 1126.2 | 2281.61 |   |
| 2026-05-01 02:45 | 1145.86 | 1124.57 |   | 2257.86 |   | 1124.57 | 2270.42 |   |
| 2026-05-01 02:50 | 1116.66 | 1107.97 |   | 2210.61 |   | 1107.97 | 2224.63 |   |
| 2026-05-01 02:55 | 1129.77 | 1097.86 |   | 2213.67 |   | 1097.86 | 2227.63 |   |
| 2026-05-01 03:00 | 1146.18 | 1078.79 |   | 2210.91 |   | 1078.79 | 2224.97 |   |
| 2026-05-01 03:05 | 1099.13 | 1048.92 |   | 2134.2 |   | 1048.92 | 2148.05 |   |
| 2026-05-01 03:10 | 1065.25 | 1011.92 |   | 2062.91 |   | 1011.92 | 2077.17 |   |
| 2026-05-01 03:15 | 1067.37 | 994.223 |   | 2048.68 |   | 994.223 | 2061.59 |   |
| 2026-05-01 03:20 | 1053 | 956.114 |   | 1994.26 |   | 956.114 | 2009.12 |   |
| 2026-05-01 03:25 | 976.492 | 922.535 |   | 1885.54 |   | 922.535 | 1899.03 |   |
| 2026-05-01 03:30 | 931.373 | 907.323 |   | 1826.42 |   | 907.323 | 1838.7 |   |
| 2026-05-01 03:35 | 921.609 | 879.44 |   | 1787.95 |   | 879.44 | 1801.05 |   |
| 2026-05-01 03:40 | 897.263 | 873.355 |   | 1757.47 |   | 873.355 | 1770.62 |   |
| 2026-05-01 03:45 | 858.716 | 847.037 |   | 1693.93 |   | 847.037 | 1705.75 |   |
| 2026-05-01 03:50 | 853.164 | 841.76 |   | 1682.56 |   | 841.76 | 1694.92 |   |
| 2026-05-01 03:55 | 830.601 | 815.486 |   | 1633.11 |   | 815.486 | 1646.09 |   |
| 2026-05-01 04:00 | 806.39 | 804.813 |   | 1599.48 |   | 804.813 | 1611.2 |   |
| 2026-05-01 04:05 | 762.56 | 758.37 |   | 1508.24 |   | 758.37 | 1520.93 |   |
| 2026-05-01 04:10 | 739.43 | 717.48 |   | 1445.19 |   | 717.48 | 1456.91 |   |
| 2026-05-01 04:15 | 717.213 | 690.966 |   | 1397.94 |   | 690.966 | 1408.18 |   |
| 2026-05-01 04:20 | 699.163 | 674.572 |   | 1362.04 |   | 674.572 | 1373.73 |   |
| 2026-05-01 04:25 | 667.195 | 644.261 |   | 1298.95 |   | 644.261 | 1311.46 |   |
| 2026-05-01 04:30 | 656.805 | 602.697 |   | 1249.1 |   | 602.697 | 1259.5 |   |
| 2026-05-01 04:35 | 649.822 | 577.986 |   | 1216.42 |   | 577.986 | 1227.81 |   |
| 2026-05-01 04:40 | 624.667 | 556.696 |   | 1170.63 |   | 556.696 | 1181.36 |   |
| 2026-05-01 04:45 | 583.975 | 545.135 |   | 1118.99 |   | 545.135 | 1129.11 |   |

… (8,769 more rows in the original file)

**Sheet: Data delivered**

| Data delivered to each building, May 2026 (Eastern month) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counter at the end of the month minus counter at the start, plus the last reading before any restart. 1 TB = 1,000,000,000,000 bytes. Report Section 2. |   |   |   |   |   |   |   |   |
| Site | Building | Start reading (UTC) | Bytes at start | End reading (UTC) | Bytes at end | Bytes before counter restarted | TB | Note |
| B01 | Auchentoroly Gardens | 2026-05-01 04:00 | 22648544643767 | 2026-06-01 04:00 | 67447705346635 | 0 | 44.7992 |   |
| B02 | Liberty Heights Commons | 2026-05-01 04:00 | 58171935146918 | 2026-06-01 04:00 | 95031006546440 | 0 | 36.8591 |   |
| B03 | Whittier House | 2026-05-01 01:45 | 30991361686349 | 2026-06-01 04:00 | 59012866314642 | 0 | 28.0215 | Building was down at the start of the month, so the last reading before it is used |
| B04 | Reservoir View Apartments | 2026-05-01 04:00 | 30121577997775 | 2026-06-01 04:00 | 27627324059190 | 49849112752208 | 47.3549 | Counter restarted at zero; last reading before was 2026-05-14 04:15 UTC (new switch) |
| B05 | Gwynns Falls Terrace | 2026-05-01 04:00 | 45472697230156 | 2026-06-01 04:00 | 79267629550462 | 0 | 33.7949 |   |
| B06 | Mount Holly Towers | 2026-05-01 04:00 | 38561630912829 | 2026-06-01 04:00 | 90151053896882 | 0 | 51.5894 |   |
| B07 | Poplar Grove Residences | 2026-05-01 04:00 | 54475390150409 | 2026-06-01 04:00 | 77527108508272 | 0 | 23.0517 |   |
| B08 | Edmondson Square | 2026-05-01 04:00 | 23917841565329 | 2026-06-01 04:00 | 15493619415915 | 47131941340090 | 38.7077 | Counter restarted at zero; last reading before was 2026-05-19 20:20 UTC (power failure) |
| B09 | Carroll Park Lofts | 2026-05-01 04:00 | 87386344054808 | 2026-06-01 04:00 | 133160478231720 | 0 | 45.7741 |   |
| B10 | Bayard Street Apartments | 2026-05-01 04:00 | 79136071343511 | 2026-06-01 01:25 | 110302744708958 | 0 | 31.1667 | Building was down at the end of the month, so the last reading before it is used |
| B11 | Wilkens Manor | 2026-05-01 04:00 | 55368644756891 | 2026-06-01 04:00 | 95028804128533 | 0 | 39.6602 |   |
| B12 | Ramsay Court | 2026-05-01 04:00 | 70921701678848 | 2026-06-01 04:00 | 97140908728492 | 0 | 26.2192 |   |
| B13 | Monroe Street Homes | 2026-05-01 04:00 | 41095902733963 | 2026-06-01 04:00 | 82904818775058 | 0 | 41.8089 |   |
| B14 | Mill Hill House | 2026-05-01 04:00 | 42350844883691 | 2026-06-01 04:00 | 63155417335662 | 0 | 20.8046 |   |
|   | Total |   |   |   |   |   | 509.612 |   |

… (3 more sheets in the original file: Help desk, Tickets, Log records)

## Monthly\_Network\_Report\_2026-05.docx

[Open the file](output/Monthly_Network_Report_2026-05.docx) · Word document, 47 KB

**May 2026**

Gwynns Falls Community Broadband, Inc., Baltimore, MD. Prepared June 9, 2026 by Network Operations for building partners, the Board of Directors and the Chesapeake Digital Access Fund.

#### 1. The month at a glance

May was a hard month. Resident-weighted availability was **99.39%, below the Fund's target of 99.50%**. Nine of 14 buildings fell below the 99.50% service standard, and \$1,605.00 in credits is due for May. Planned upgrade work and a power supply failure at our Hub South rooftop site cost residents the most time. Section 2 lists the main causes and what we are doing about each.

**We are also correcting April.** Our April report left out an outage on April 17 when it worked out availability and credits. Six buildings should have received credits, \$954.00 in all. With May, the total due is **\$2,559.00**. Sections 6 and 8 have the details.

| **Measure**                                   | **May 2026**   | **Target**        |
|-----------------------------------------------|----------------|-------------------|
| **Service credits due to partners**           | **\$2,559.00** |                   |
| for May                                       | \$1,605.00     |                   |
| missed in April                               | \$954.00       |                   |
| Resident-weighted availability (Fund measure) | 99.39%         | 99.50%            |
| Buildings below the 99.50% service standard   | 9 of 14        | 0                 |
| Internet transit, billable 95th percentile    | 3,040 Mbps     | 2,000 Mbps commit |
| Data delivered to buildings                   | 509.6 TB       |                   |
| Help desk tickets opened                      | 191            |                   |

#### 2. Availability by building

| **Building**              | **Partner**                      | **Active subs** | **Minutes off** | **Minutes counted** | **Availability** | **Data (TB)** |
|---------------------------|----------------------------------|-----------------|-----------------|---------------------|------------------|---------------|
| Auchentoroly Gardens      | Druid Ridge Housing Partners     | 118             | 63              | 26                  | 99.94%           | 44.8          |
| Liberty Heights Commons   | Druid Ridge Housing Partners     | 96              | 382             | 345                 | 99.23%           | 36.9          |
| Whittier House            | Westside Senior Residences Trust | 74              | 177             | 140                 | 99.69%           | 28.0          |
| Reservoir View Apartments | Druid Ridge Housing Partners     | 132             | 389             | 132                 | 99.70%           | 47.4          |
| Gwynns Falls Terrace      | Harlem Square Homes, Inc.        | 88              | 350             | 313                 | 99.30%           | 33.8          |
| Mount Holly Towers        | Druid Ridge Housing Partners     | 141             | 310             | 273                 | 99.39%           | 51.6          |
| Poplar Grove Residences   | Westside Senior Residences Trust | 63              | 270             | 233                 | 99.48%           | 23.1          |
| Edmondson Square          | Harlem Square Homes, Inc.        | 109             | 349             | 87                  | 99.81%           | 38.7          |
| Carroll Park Lofts        | Harlem Square Homes, Inc.        | 127             | 243             | 243                 | 99.46%           | 45.8          |
| Bayard Street Apartments  | Harlem Square Homes, Inc.        | 84              | 397             | 397                 | 99.11%           | 31.2          |
| Wilkens Manor             | Westside Senior Residences Trust | 102             | 17              | 17                  | 99.96%           | 39.7          |
| Ramsay Court              | Harlem Square Homes, Inc.        | 71              | 264             | 264                 | 99.41%           | 26.2          |
| Monroe Street Homes       | Druid Ridge Housing Partners     | 115             | 243             | 243                 | 99.46%           | 41.8          |
| Mill Hill House           | Westside Senior Residences Trust | 58              | 373             | 472                 | 98.94%           | 20.8          |
| **Network, Fund measure** |                                  | **1,378**       |                 |                     | **99.39%**       | **509.6**     |

Shaded buildings are below 99.50%. TB means 1,000,000,000,000 bytes delivered to the building; building figures are rounded.

- **Minutes off** is all the time residents had no service, whatever the cause.

- **Minutes counted** follows the partner service standard. It leaves out planned work done inside a window we announced at least five full business days ahead, and the part of a long building power failure after the first two hours. It also treats drops less than 15 minutes apart as one outage. That is why Mill Hill House shows more minutes counted than minutes off. Each building's availability uses this figure.

- **The network figure** uses the Fund's measure, which counts every minute off and weights each building by its active subscriptions.

- **A change from April:** April's figures came from our monitoring system's monthly summary, which can miss real outages. This month's come from equipment logs, checked against monitoring records, resident traffic and help desk tickets.

##### What kept us below the Fund's target

Residents lost 372,379 subscriber-minutes in May (minutes off times active subscriptions). Where they went:

| **Cause**                                                               | **Subscriber-minutes** | **Share** | **What we did, and what comes next**                                                                                                                                                                                                        |
|-------------------------------------------------------------------------|------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Planned work at Hub North, Reservoir View, Mount Holly and Poplar Grove | 121,469                | 33%       | All three jobs are finished. They put in current router software, a new switch, and new radios that are faster and handle rain better.                                                                                                      |
| Power supply failure, Hub South, May 17                                 | 110,565                | 30%       | The same part failed on April 17. We replaced it with our spare that evening and have opened a return with the vendor. A backup link for Monroe Street Homes is planned for July 2026. Wilkens Manor already has one, and it stayed online. |
| Building power failure, Edmondson Square, May 19                        | 34,008                 | 9%        | The building had no utility power for 5 hours 45 minutes. Our backup batteries there should last two hours but lasted 41 minutes. They are old and need to be replaced.                                                                     |
| Settings error, Liberty Heights Commons, May 9                          | 33,120                 | 9%        | A change we made cut off residents while the equipment still looked healthy to our monitoring. We restored the setting that night. This report now checks resident traffic too.                                                             |
| Stuck radio port, Gwynns Falls Terrace, May 22 to 23                    | 27,544                 | 7%        | We restarted the port. A power fault at our office had cut off our monitoring that night, so we learned of it from residents' calls.                                                                                                        |
| Nine smaller events                                                     | 45,673                 | 12%       | See Section 3.                                                                                                                                                                                                                              |
| **Total**                                                               | **372,379**            | **100%**  |                                                                                                                                                                                                                                             |

#### 3. Outages

| **Date** | **Off**    | **Back on**     | **Where**                                                                                        | **Cause and fix**                                                                                          | **Minutes off** | **Minutes counted** |
|----------|------------|-----------------|--------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-----------------|---------------------|
| May 1    | 12:00 AM\* | 1:20 AM         | Whittier House                                                                                   | Corroded connector on the roof radio, replaced                                                             | 80              | 80                  |
| May 6    | 1:12 AM    | 1:49 AM         | All eight buildings on Hub North                                                                 | Planned software update                                                                                    | 37              | 0                   |
| May 9    | 4:34 PM    | 10:19 PM        | Liberty Heights Commons                                                                          | Settings change on our switch cut off residents. Setting restored                                          | 345             | 345                 |
| May 11   | 8:47 AM    | 9:08 AM         | Ramsay Court                                                                                     | Our cabinet was unplugged during floor work, plugged back in                                               | 21              | 21                  |
| May 12   | 10:05 AM   | 10:45 AM        | Mount Holly Towers                                                                               | Roof radio knocked out of line during roof work, re-aimed                                                  | 40              | 40                  |
| May 14   | 12:20 AM   | 5:50 AM         | Reservoir View Apartments                                                                        | Planned switch replacement. A blocked conduit meant pulling new fiber, so the job ran past its 4:00 AM end | 330             | 110                 |
| May 15   | 1:10 PM    | 2:10 PM         | Whittier House                                                                                   | Power unit for the roof radio failed, replaced                                                             | 60              | 60                  |
| May 17   | 6:52 PM    | 10:55 PM        | Carroll Park Lofts, Bayard Street Apartments, Ramsay Court, Monroe Street Homes, Mill Hill House | Hub South power supply failed, replaced with our spare                                                     | 243             | 243                 |
| May 19   | 4:08 PM    | 7:51 PM         | Mill Hill House                                                                                  | Heavy rain on the radio path. Ten drops, counted as one outage                                             | 124             | 223                 |
| May 19   | 4:21 PM    | 9:33 PM         | Edmondson Square                                                                                 | Utility power out 3:40 to 9:25 PM. Our backup batteries ran out at 4:21 PM                                 | 312             | 87                  |
| May 19   | 8:30 PM    | 8:36 PM         | Mill Hill House                                                                                  | Heavy rain, one more drop                                                                                  | 6               | 6                   |
| May 21   | 11:32 AM   | 11:58 AM        | Auchentoroly Gardens                                                                             | Safety outlet in the roof cabinet tripped, reset                                                           | 26              | 26                  |
| May 22   | 11:05 PM   | 4:18 AM, May 23 | Gwynns Falls Terrace                                                                             | Radio port at Hub North locked up, restarted                                                               | 313             | 313                 |
| May 26   | 1:24 PM    | 1:41 PM         | Wilkens Manor                                                                                    | Switch part reseated during our inspection, both links dropped                                             | 17              | 17                  |
| May 27   | 3:15 PM    | 3:37 PM         | Reservoir View Apartments                                                                        | Loose power cord at the new switch, secured                                                                | 22              | 22                  |
| May 28   | 12:36 AM   | 4:29 AM         | Mount Holly Towers, Poplar Grove Residences                                                      | Planned roof radio replacement. Notice was one business day short, so it counts in full                    | 233             | 233                 |
| May 31   | 9:26 PM    | 12:00 AM\*      | Bayard Street Apartments                                                                         | Roof radio failed, replaced with a demonstration unit                                                      | 154             | 154                 |

Times are Eastern. Where more than one building is listed, the minutes are for each building. \*The May 1 outage began at 9:50 PM on April 30, and the May 31 outage ended at 2:10 AM on June 1. Only the May minutes are shown. When Hub South failed on May 17, Wilkens Manor switched to its backup link and stayed online.

#### 4. Planned work

| **Date** | **Work**                                                          | **Notice sent** | **Window**       | **Result**                                                                                                                                      |
|----------|-------------------------------------------------------------------|-----------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| May 6    | Software update at Hub North, eight buildings                     | Apr 24          | 1:00 to 4:00 AM  | Off 37 minutes, inside the window. Not counted.                                                                                                 |
| May 7    | Moved one of our two internet connections to a new router         | Apr 30          | 2:00 to 4:00 AM  | No interruption.                                                                                                                                |
| May 14   | New switch at Reservoir View Apartments                           | May 5           | 12:00 to 4:00 AM | Off 330 minutes. The 220 inside the window are not counted. The 110 after it are.                                                               |
| May 21   | New roof mast at Carroll Park Lofts                               | May 12          | 1:00 to 5:00 AM  | Cancelled May 19 because the mast had not arrived. New date to come.                                                                            |
| May 28   | New roof radios at Mount Holly Towers and Poplar Grove Residences | May 20          | 12:30 to 4:30 AM | Off 233 minutes each, inside the window. Counted in full: the notice went out four full business days ahead, not five, because of Memorial Day. |

#### 5. Internet transit

| **Item**                | **Carrier invoice (Mbps)** | **Under our contract (Mbps)** | **Rate** | **Carrier invoice** | **Under our contract** |
|-------------------------|----------------------------|-------------------------------|----------|---------------------|------------------------|
| Port 1, 95th percentile | 1,886                      |                               |          |                     |                        |
| Port 2, 95th percentile | 1,894                      |                               |          |                     |                        |
| Billable usage          | 3,780                      | 3,040                         |          |                     |                        |
| Commit                  | 2,000                      | 2,000                         | \$0.55   | \$1,100.00          | \$1,100.00             |
| Burst above commit      | 1,780                      | 1,040                         | \$0.70   | \$1,246.00          | \$728.00               |
| Port charges (2)        |                            |                               | \$125.00 | \$250.00            | \$250.00               |
| **Total**               |                            |                               |          | **\$2,596.00**      | **\$2,078.00**         |

We believe the carrier's May invoice, INV-0626-60418, is \$518.00 too high, and we are raising it with them. The invoice adds the busiest level of each port. Our contract bills on the two ports' combined traffic. Traffic was moved between the ports during May, so each port was busiest in a different part of the month and adding them overstates what we used. The 3,040 Mbps figure is our own measurement.

#### 6. Service credits

A building below 99.50% for the month earns its partner a credit against that building's fee: 10% from 99.00% to 99.49%, 25% from 98.00% to 98.99%, and 50% below 98.00%. Credits go on the next invoice. Partners do not need to ask.

| **Partner**                      | **May**        | **Missed in April** | **Total due**  |
|----------------------------------|----------------|---------------------|----------------|
| Druid Ridge Housing Partners     | \$606.00       | \$198.00            | \$804.00       |
| Harlem Square Homes, Inc.        | \$636.00       | \$480.00            | \$1,116.00     |
| Westside Senior Residences Trust | \$363.00       | \$276.00            | \$639.00       |
| **Total**                        | **\$1,605.00** | **\$954.00**        | **\$2,559.00** |

##### May, by building

| **Building**             | **Partner**                      | **Availability** | **Credit rate** | **Credit**     |
|--------------------------|----------------------------------|------------------|-----------------|----------------|
| Liberty Heights Commons  | Druid Ridge Housing Partners     | 99.23%           | 10%             | \$168.00       |
| Gwynns Falls Terrace     | Harlem Square Homes, Inc.        | 99.30%           | 10%             | \$156.00       |
| Mount Holly Towers       | Druid Ridge Housing Partners     | 99.39%           | 10%             | \$240.00       |
| Poplar Grove Residences  | Westside Senior Residences Trust | 99.48%           | 10%             | \$108.00       |
| Carroll Park Lofts       | Harlem Square Homes, Inc.        | 99.46%           | 10%             | \$216.00       |
| Bayard Street Apartments | Harlem Square Homes, Inc.        | 99.11%           | 10%             | \$144.00       |
| Ramsay Court             | Harlem Square Homes, Inc.        | 99.41%           | 10%             | \$120.00       |
| Monroe Street Homes      | Druid Ridge Housing Partners     | 99.46%           | 10%             | \$198.00       |
| Mill Hill House          | Westside Senior Residences Trust | 98.94%           | 25%             | \$255.00       |
| **Total**                |                                  |                  |                 | **\$1,605.00** |

The other five buildings met the standard and have no credit: Auchentoroly Gardens, Whittier House, Reservoir View Apartments, Edmondson Square and Wilkens Manor.

##### Missed in April, by building

| **Building**             | **Partner**                      | **Availability, corrected** | **Credit rate** | **Credit**   |
|--------------------------|----------------------------------|-----------------------------|-----------------|--------------|
| Carroll Park Lofts       | Harlem Square Homes, Inc.        | 99.46%                      | 10%             | \$216.00     |
| Bayard Street Apartments | Harlem Square Homes, Inc.        | 99.46%                      | 10%             | \$144.00     |
| Wilkens Manor            | Westside Senior Residences Trust | 99.46%                      | 10%             | \$174.00     |
| Ramsay Court             | Harlem Square Homes, Inc.        | 99.40%                      | 10%             | \$120.00     |
| Monroe Street Homes      | Druid Ridge Housing Partners     | 99.46%                      | 10%             | \$198.00     |
| Mill Hill House          | Westside Senior Residences Trust | 99.46%                      | 10%             | \$102.00     |
| **Total**                |                                  |                             |                 | **\$954.00** |

#### 7. Help desk

| **Tickets**          | **Count** |
|----------------------|-----------|
| Opened in May        | 191       |
| Closed in May        | 184       |
| Still open on May 31 | 13        |

Most common reasons: no internet during an outage (46), slow or weak Wi-Fi (27), password resets (20), router swaps (19), new activations (17). Tickets opened also include 18 our own staff opened for network jobs. Closed and open counts leave out up to three older tickets carried over from before April 28.

#### 8. Month to month

|                                | **Jan 2026** | **Feb 2026** | **Mar 2026** | **Apr 2026, corrected** | **May 2026** |
|--------------------------------|--------------|--------------|--------------|-------------------------|--------------|
| Resident-weighted availability | 99.97%       | 99.99%       | 99.96%       | 99.75%                  | 99.39%       |
| Buildings below standard       | 0            | 0            | 0            | 6                       | 9            |
| Transit, billable Mbps         | 2,566        | 2,598        | 2,671        | 2,713                   | 3,040        |
| Data delivered (TB)            | 436.0        | 402.7        | 458.2        | 476.4                   | 509.6        |
| Tickets opened                 | 133          | 109          | 126          | 121                     | 191          |

January to March availability is as first reported. It came from the same monitoring summary as April's and has not been rechecked. January to April transit figures are from the carrier's invoices.

##### Correction to the April report

April's availability came from a monitoring summary that leaves out time when a building cannot be reached because the hub in front of it is down. As a result, the April 17 Hub South outage (232 minutes) appeared in April's outage list but not in the availability of the six buildings behind it. The report also left out 130 minutes at Whittier House on the night of April 30.

| **April 2026**                                     | **As first reported** | **Corrected**   |
|----------------------------------------------------|-----------------------|-----------------|
| Resident-weighted availability (Fund measure)      | 99.98%                | 99.75%          |
| Buildings below the 99.50% service standard        | 0 of 14               | 6 of 14         |
| Service credits due                                | \$0.00                | \$954.00        |
| Whittier House, minutes and availability           | 0 min, 100.00%        | 130 min, 99.70% |
| Carroll Park Lofts, minutes and availability       | 0 min, 100.00%        | 232 min, 99.46% |
| Bayard Street Apartments, minutes and availability | 0 min, 100.00%        | 232 min, 99.46% |
| Wilkens Manor, minutes and availability            | 0 min, 100.00%        | 232 min, 99.46% |
| Ramsay Court, minutes and availability             | 28 min, 99.94%        | 260 min, 99.40% |
| Monroe Street Homes, minutes and availability      | 0 min, 100.00%        | 232 min, 99.46% |
| Mill Hill House, minutes and availability          | 0 min, 100.00%        | 232 min, 99.46% |

Corrected, April still met the Fund's 99.50% target. No other April figures have changed.

Questions: Jeanette Carter, Network Operations Manager, jcarter@gfcbroadband.org

## Note\_to\_Jeanette\_May\_Report.docx

[Open the file](output/Note_to_Jeanette_May_Report.docx) · Word document, 39 KB

**May report: what to know before it goes out**

For Jeanette only. Not for the partners, the board or the Fund.

**May was bad.** We missed the Fund's target (99.39% against 99.50%), nine of 14 buildings fell below standard, and we owe \$1,605.00 in credits.

**April was wrong.** We told everyone the six buildings behind Hub South were at or near 100%. They were all down for 232 minutes on April 17. That is six missed credits, \$954.00, and April drops from 99.98% to 99.75%. Schedule B and the Fund's Exhibit C both require us to fix it, so it is in the report. I would call the three partners and Andrea before it lands.

##### Dates

| **When**                         | **What**                                                                                                                                                                                                                                                                                                                                           |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wed, June 10                     | Report is due to Andrea Fields. Your send date is the Fund's deadline, so there is no slack.                                                                                                                                                                                                                                                       |
| Wed, June 17                     | Last day to dispute the Patapsco invoice, in writing, to Jason Nakamura. After that it is final. They billed 3,780 Mbps by adding the two ports' separate peaks. The order says combined traffic, which was 3,040. Dispute \$518.00 and pay the other \$2,078.00 by July 2. Send it before the 10th if you can: the report says we are raising it. |
| Next invoices                    | Credits of \$2,559.00: Druid Ridge \$804.00, Harlem Square \$1,116.00, Westside \$639.00.                                                                                                                                                                                                                                                          |
| Before the Carroll Park mast job | Notice must go out five full business days ahead, not counting the day sent or the day of the work. Juneteenth (June 19) and July 3 are holidays and do not count.                                                                                                                                                                                 |

##### For you to decide

1.  **Buy a Hub South power supply now?** I would. The same module failed April 17 (it was only reseated) and again May 17. Our one spare is now in use and the replacement has no date. If it fails again, five buildings go down and we have no part. The report says a return is open. It does not say we have no spare; tell Andrea if you want her to know.

2.  **When do the batteries get replaced?** Edmondson's are stamped 2019 and lasted 41 minutes. Schedule B says they are sized for two hours. The report says they need replacing, but I had no date to give. Have the other cabinets checked too.

3.  **Who rechecks January to March?** Those reports used the same faulty method. I need the old monitoring and syslog exports. Any credit we missed this year is still owed, and the report says those months have not been rechecked.

4.  **Can planned work be cut back or spread out?** It cost residents more time than the Hub South failure. Without it May would have been 99.59%, a pass. A second miss within six months means a meeting with Andrea, and June already has 130 minutes at Bayard Street, which is running on a demo radio.

##### What I picked, and why

- **Logs, not the monitoring summary.** The summary has Liberty Heights and Gwynns Falls Terrace at 100%. Each was down more than five hours. Using it would have credited three wrong buildings and missed seven.

- **May 28 radio work counts in full.** Zachary's notice gave four business days, not five, because of Memorial Day. That costs us \$348.00 (Mount Holly \$240.00, Poplar Grove \$108.00).

- **Edmondson power cut: 87 of 312 minutes count,** so no credit. Schedule B excuses only the stretch after the first two hours and before power came back.

- **Mill Hill storm drops are joined** where they were under 15 minutes apart, as Schedule B says. That makes the credit \$255.00 instead of \$102.00.

- **The 3,040 Mbps is partly rebuilt.** Since the May 7 port move, monitoring cannot read port 2 properly. I worked it out from building traffic. It matches the carrier on port 1 and is within 4 Mbps on port 2. Zachary needs to switch edge2 to SNMP v2c now, or we cannot check June's bill either.

- **Names, units and the Ramsay Court super are left out.** The Fund posts the report publicly. Each partner will also see the others' credits.

- **Help desk counts may be off by three.** Three April tickets are older than the export, so I cannot tell if they closed.

**Expect a call about Liberty Heights,** one of Tunde's buildings. Pedro's Saturday settings change on May 9 took residents offline at 4:34 PM and was not undone until 10:19 PM, though tickets started at 5:00. Two residents said they missed telehealth visits.
