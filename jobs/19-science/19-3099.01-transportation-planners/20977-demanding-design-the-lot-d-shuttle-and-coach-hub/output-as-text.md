# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LotD\_Hub\_Bay\_Assignment.xlsx

[Open the file](output/LotD_Hub_Bay_Assignment.xlsx) · Excel workbook, 195 KB

**Sheet: How many bays**

| Lot D hub: 6 passenger bays and 2 layover stands |   |   |   |   |
|---|---|---|---|---|
| Timetable effective June 29, 2026. Design standard FD-07 Rev. 4, section 1. |   |   |   |   |
| Step 1. Busiest minute of the weekday |   |   |   |   |
| Vehicles holding a bay at once | Peak | First reached |   |   |
| 45 ft coaches | 2 | 06:40 |   |   |
| 45 ft coaches and 40 ft buses together | 5 | 14:41 |   |   |
| All vehicles, Mon Wed Fri | 6 | 14:41 |   |   |
| All vehicles, Tue Thu | 6 | 14:41 |   |   |
| On layover stands | 2 | 14:56 |   |   |
| Vehicles in the lot, bays and stands | 8 | 15:10 |   |   |
| Step 2. Turn peaks into bays |   |   |   |   |
| Bay size | Bays needed |   |   | How |
| 45 ft coach bays | 2 |   |   | Only a 45 ft bay can take a coach. |
| 40 ft bus bays | 3 |   |   | Coaches and 40 ft buses together need this many bays of 40 ft or more. Take off the coach bays. |
| 26 ft cutaway bays | 1 |   |   | Whatever is left of the overall peak can be the smallest bay. |
| TOTAL PASSENGER BAYS | 6 |   |   | A larger bay may take a smaller vehicle, never the reverse (FD-07 2). |
| LAYOVER STANDS | 2 |   |   | Counted separately (FD-07 1.5). |
| Step 3. Give every bus a bay |   |   |   |   |
| Bay and regular use | Bay | Takes up to (ft) | Stops, M W F | Overflow use |
| Bay 1: Coach S | 1 | 45 | 8 | One Gold unloading (2:52 p.m.) and one Blue ending its block (3:40 p.m.) |
| Bay 2: Orange | 2 | 40 | 26 | One Blue unloading before layover (2:40 p.m.) |
| Bay 3: Gold | 3 | 26 | 39 | None |
| Bay 4: Coach N and Coach J | 4 | 45 | 15 | Gold at 6:15 a.m., 1:22 p.m. and 3:35 p.m., when two Gold cutaways are in at once |
| Bay 5: Green | 5 | 40 | 81 | None |
| Bay 6: Blue | 6 | 40 | 87 | None |
| Total stops |   |   | 256 |   |
| Checks |   |   |   |   |
| Two buses in one bay at once, including the 2 minute gap | 0 |   |   |   |
| Buses longer than their bay | 0 |   |   |   |
| Stops sent to a bay other than the regular one, M W F | 6 |   |   |   |
| Timetable trips with no bay | 0 |   |   |   |
| Why not 8 |   |   |   |   |
| Bryan counted correctly. At 3:10 p.m. there are 8 vehicles in the lot. Six are at bays and two are laying over, which is what stands are for. See "3-10 pm count". |   |   |   |   |
| FD-07 1.5 says not to add spare bays. All six are in use at 2:41 p.m. and again from 3:10 to 3:13 p.m., so there is also no slack then: both stands are full at 3:10 as well. A bus that runs early or late into that window has to hold in the west leg of the roadway, which is 46 ft wide. |   |   |   |   |

(1 chart on this sheet)

**Sheet: Bay for every bus**

| Which bay every weekday bus uses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per stop at the hub. "Bay clear" is 2 minutes after the bus leaves (FD-07 1.4). Filter by bay, route or block. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days | Bay | Into bay | Out of bay | Bay clear | Vehicle | Route | Block | What the bus does | Arrives as trip | Leaves as trip | Regular bay for route | Same as regular? | Other buses in this bay, M W F | Other buses, T Th | Fits bay? |
| M-F | 6 | 05:01 | 05:06 | 05:08 | 40 ft bus | Blue | BL-1 | Block starts |   | B101 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 05:08 | 05:13 | 05:15 | 40 ft bus | Green | GR-1 | Block starts |   | G101 | 5 | yes | 0 | 0 | yes |
| M-F | 3 | 05:09 | 05:14 | 05:16 | 26 ft cutaway | Gold | GD-1 | Block starts |   | D101 | 3 | yes | 0 | 0 | yes |
| M-F | 2 | 05:11 | 05:16 | 05:18 | 40 ft bus | Orange | OR-1 | Block starts |   | O101 | 2 | yes | 0 | 0 | yes |
| M-F | 6 | 05:11 | 05:16 | 05:18 | 40 ft bus | Blue | BL-2 | Block starts |   | B102 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 05:18 | 05:23 | 05:25 | 40 ft bus | Green | GR-2 | Block starts |   | G102 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 05:21 | 05:26 | 05:28 | 40 ft bus | Blue | BL-3 | Block starts |   | B103 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 05:25 | 05:33 | 05:35 | 40 ft bus | Green | GR-1 | Turnaround | G103 | G104 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 05:30 | 05:36 | 05:38 | 40 ft bus | Blue | BL-1 | Turnaround | B104 | B105 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 05:34 | 05:44 | 05:46 | 26 ft cutaway | Gold | GD-1 | Turnaround | D102 | D103 | 3 | yes | 0 | 0 | yes |
| M-F | 5 | 05:35 | 05:43 | 05:45 | 40 ft bus | Green | GR-2 | Turnaround | G105 | G106 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 05:40 | 05:46 | 05:48 | 40 ft bus | Blue | BL-2 | Turnaround | B106 | B107 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 05:45 | 05:53 | 05:55 | 40 ft bus | Green | GR-1 | Turnaround | G107 | G108 | 5 | yes | 0 | 0 | yes |
| M-F | 2 | 05:45 | 05:56 | 05:58 | 40 ft bus | Orange | OR-1 | Turnaround | O102 | O103 | 2 | yes | 0 | 0 | yes |
| M-F | 6 | 05:50 | 05:56 | 05:58 | 40 ft bus | Blue | BL-3 | Turnaround | B108 | B109 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 05:55 | 06:03 | 06:05 | 40 ft bus | Green | GR-2 | Turnaround | G109 | G110 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 06:00 | 06:06 | 06:08 | 40 ft bus | Blue | BL-1 | Turnaround | B110 | B111 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 06:04 | 06:14 | 06:16 | 26 ft cutaway | Gold | GD-1 | Turnaround | D104 | D105 | 3 | yes | 0 | 0 | yes |
| M-F | 5 | 06:05 | 06:13 | 06:15 | 40 ft bus | Green | GR-1 | Turnaround | G111 | G112 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 06:10 | 06:16 | 06:18 | 40 ft bus | Blue | BL-2 | Turnaround | B112 | B113 | 6 | yes | 0 | 0 | yes |
| M-F | 4 | 06:15 | 06:20 | 06:22 | 26 ft cutaway | Gold | GD-2 | Block starts |   | D106 | 3 | overflow | 0 | 0 | yes |
| M-F | 5 | 06:15 | 06:23 | 06:25 | 40 ft bus | Green | GR-2 | Turnaround | G113 | G114 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 06:20 | 06:26 | 06:28 | 40 ft bus | Blue | BL-3 | Turnaround | B114 | B115 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 06:25 | 06:33 | 06:35 | 40 ft bus | Green | GR-1 | Turnaround | G115 | G116 | 5 | yes | 0 | 0 | yes |
| M-F | 2 | 06:25 | 06:36 | 06:38 | 40 ft bus | Orange | OR-1 | Turnaround | O104 | O105 | 2 | yes | 0 | 0 | yes |
| M-F | 6 | 06:30 | 06:36 | 06:38 | 40 ft bus | Blue | BL-1 | Turnaround | B116 | B117 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 06:34 | 06:44 | 06:46 | 26 ft cutaway | Gold | GD-1 | Turnaround | D107 | D108 | 3 | yes | 0 | 0 | yes |
| M-F | 5 | 06:35 | 06:43 | 06:45 | 40 ft bus | Green | GR-2 | Turnaround | G117 | G118 | 5 | yes | 0 | 0 | yes |
| M-F | 4 | 06:36 | 06:40 | 06:42 | 45 ft coach | Coach N | CN-D1 | Block ends | N101 |   | 4 | yes | 0 | 0 | yes |
| M-F | 1 | 06:40 | 06:44 | 06:46 | 45 ft coach | Coach S | CS-D1 | Block ends | S101 |   | 1 | yes | 0 | 0 | yes |
| M-F | 6 | 06:40 | 06:46 | 06:48 | 40 ft bus | Blue | BL-2 | Turnaround | B118 | B119 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 06:45 | 06:53 | 06:55 | 40 ft bus | Green | GR-1 | Turnaround | G119 | G120 | 5 | yes | 0 | 0 | yes |
| M-F | 4 | 06:46 | 06:50 | 06:52 | 45 ft coach | Coach J | CJ-D1 | Block ends | J101 |   | 4 | yes | 0 | 0 | yes |
| M-F | 6 | 06:50 | 06:56 | 06:58 | 40 ft bus | Blue | BL-3 | Turnaround | B120 | B121 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 06:55 | 07:03 | 07:05 | 40 ft bus | Green | GR-2 | Turnaround | G121 | G122 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 07:00 | 07:06 | 07:08 | 40 ft bus | Blue | BL-1 | Turnaround | B122 | B123 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 07:04 | 07:14 | 07:16 | 26 ft cutaway | Gold | GD-1 | Turnaround | D109 | D110 | 3 | yes | 0 | 0 | yes |
| M-F | 5 | 07:05 | 07:13 | 07:15 | 40 ft bus | Green | GR-1 | Turnaround | G123 | G124 | 5 | yes | 0 | 0 | yes |
| M-F | 2 | 07:05 | 07:16 | 07:18 | 40 ft bus | Orange | OR-1 | Turnaround | O106 | O107 | 2 | yes | 0 | 0 | yes |
| M-F | 6 | 07:10 | 07:16 | 07:18 | 40 ft bus | Blue | BL-2 | Turnaround | B124 | B125 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 07:15 | 07:23 | 07:25 | 40 ft bus | Green | GR-2 | Turnaround | G125 | G126 | 5 | yes | 0 | 0 | yes |
| M-F | 4 | 07:17 | 07:22 | 07:24 | 45 ft coach | Coach N | CN-D2 | Block starts |   | N102 | 4 | yes | 0 | 0 | yes |
| M-F | 1 | 07:20 | 07:25 | 07:27 | 45 ft coach | Coach S | CS-D2 | Block starts |   | S102 | 1 | yes | 0 | 0 | yes |
| M-F | 6 | 07:20 | 07:26 | 07:28 | 40 ft bus | Blue | BL-3 | Turnaround | B126 | B127 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 07:25 | 07:33 | 07:35 | 40 ft bus | Green | GR-1 | Turnaround | G127 | G128 | 5 | yes | 0 | 0 | yes |
| M-F | 4 | 07:30 | 07:35 | 07:37 | 45 ft coach | Coach J | CJ-D2 | Block starts |   | J102 | 4 | yes | 0 | 0 | yes |
| M-F | 6 | 07:30 | 07:36 | 07:38 | 40 ft bus | Blue | BL-1 | Turnaround | B128 | B129 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 07:34 | 07:44 | 07:46 | 26 ft cutaway | Gold | GD-1 | Turnaround | D111 | D112 | 3 | yes | 0 | 0 | yes |
| M-F | 5 | 07:35 | 07:43 | 07:45 | 40 ft bus | Green | GR-2 | Turnaround | G129 | G130 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 07:40 | 07:46 | 07:48 | 40 ft bus | Blue | BL-2 | Turnaround | B130 | B131 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 07:45 | 07:53 | 07:55 | 40 ft bus | Green | GR-1 | Turnaround | G131 | G132 | 5 | yes | 0 | 0 | yes |
| M-F | 2 | 07:45 | 07:56 | 07:58 | 40 ft bus | Orange | OR-1 | Turnaround | O108 | O109 | 2 | yes | 0 | 0 | yes |
| M-F | 3 | 07:49 | 08:00 | 08:02 | 26 ft cutaway | Gold | GD-2 | Turnaround | D113 | D114 | 3 | yes | 0 | 0 | yes |
| M-F | 6 | 07:50 | 07:56 | 07:58 | 40 ft bus | Blue | BL-3 | Turnaround | B132 | B133 | 6 | yes | 0 | 0 | yes |
| M-F | 5 | 07:55 | 08:03 | 08:05 | 40 ft bus | Green | GR-2 | Turnaround | G133 | G134 | 5 | yes | 0 | 0 | yes |
| M-F | 6 | 08:00 | 08:06 | 08:08 | 40 ft bus | Blue | BL-1 | Turnaround | B134 | B135 | 6 | yes | 0 | 0 | yes |
| M-F | 3 | 08:04 | 08:14 | 08:16 | 26 ft cutaway | Gold | GD-1 | Turnaround | D115 | D116 | 3 | yes | 0 | 0 | yes |

… (200 more rows and more columns in the original file)

**Sheet: Every trip**

| Every timetable trip and its bay |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All 470 lines of the June 2026 timetable. Trips D152 to D155 differ between M W F and T Th. |   |   |   |   |   |   |   |   |   |   |   |
| Trip | Route | Block | Vehicle | Days | From | Depart | To | Arrive | At Lot D this trip | Bay | Timetable note |
| B101 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 05:06 | Torresdale Rail Stn | 05:17 | Leaves from | 6 | Block starts; runs empty from yard |
| B102 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 05:16 | Torresdale Rail Stn | 05:27 | Leaves from | 6 | Block starts; runs empty from yard |
| B103 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 05:26 | Torresdale Rail Stn | 05:37 | Leaves from | 6 | Block starts; runs empty from yard |
| B104 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 05:19 | LOT D | 05:30 | Arrives at | 6 |   |
| B105 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 05:36 | Torresdale Rail Stn | 05:47 | Leaves from | 6 |   |
| B106 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 05:29 | LOT D | 05:40 | Arrives at | 6 |   |
| B107 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 05:46 | Torresdale Rail Stn | 05:57 | Leaves from | 6 |   |
| B108 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 05:39 | LOT D | 05:50 | Arrives at | 6 |   |
| B109 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 05:56 | Torresdale Rail Stn | 06:07 | Leaves from | 6 |   |
| B110 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 05:49 | LOT D | 06:00 | Arrives at | 6 |   |
| B111 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 06:06 | Torresdale Rail Stn | 06:17 | Leaves from | 6 |   |
| B112 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 05:59 | LOT D | 06:10 | Arrives at | 6 |   |
| B113 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 06:16 | Torresdale Rail Stn | 06:27 | Leaves from | 6 |   |
| B114 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:09 | LOT D | 06:20 | Arrives at | 6 |   |
| B115 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 06:26 | Torresdale Rail Stn | 06:37 | Leaves from | 6 |   |
| B116 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:19 | LOT D | 06:30 | Arrives at | 6 |   |
| B117 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 06:36 | Torresdale Rail Stn | 06:47 | Leaves from | 6 |   |
| B118 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:29 | LOT D | 06:40 | Arrives at | 6 |   |
| B119 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 06:46 | Torresdale Rail Stn | 06:57 | Leaves from | 6 |   |
| B120 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:39 | LOT D | 06:50 | Arrives at | 6 |   |
| B121 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 06:56 | Torresdale Rail Stn | 07:07 | Leaves from | 6 |   |
| B122 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:49 | LOT D | 07:00 | Arrives at | 6 |   |
| B123 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 07:06 | Torresdale Rail Stn | 07:17 | Leaves from | 6 |   |
| B124 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 06:59 | LOT D | 07:10 | Arrives at | 6 |   |
| B125 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 07:16 | Torresdale Rail Stn | 07:27 | Leaves from | 6 |   |
| B126 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:09 | LOT D | 07:20 | Arrives at | 6 |   |
| B127 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 07:26 | Torresdale Rail Stn | 07:37 | Leaves from | 6 |   |
| B128 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:19 | LOT D | 07:30 | Arrives at | 6 |   |
| B129 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 07:36 | Torresdale Rail Stn | 07:47 | Leaves from | 6 |   |
| B130 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:29 | LOT D | 07:40 | Arrives at | 6 |   |
| B131 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 07:46 | Torresdale Rail Stn | 07:57 | Leaves from | 6 |   |
| B132 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:39 | LOT D | 07:50 | Arrives at | 6 |   |
| B133 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 07:56 | Torresdale Rail Stn | 08:07 | Leaves from | 6 |   |
| B134 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:49 | LOT D | 08:00 | Arrives at | 6 |   |
| B135 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 08:06 | Torresdale Rail Stn | 08:17 | Leaves from | 6 |   |
| B136 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 07:59 | LOT D | 08:10 | Arrives at | 6 |   |
| B137 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 08:16 | Torresdale Rail Stn | 08:27 | Leaves from | 6 |   |
| B138 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:09 | LOT D | 08:20 | Arrives at | 6 |   |
| B139 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 08:26 | Torresdale Rail Stn | 08:37 | Leaves from | 6 |   |
| B140 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:19 | LOT D | 08:30 | Arrives at | 6 |   |
| B141 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 08:36 | Torresdale Rail Stn | 08:47 | Leaves from | 6 |   |
| B142 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:29 | LOT D | 08:40 | Arrives at | 6 |   |
| B143 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 08:46 | Torresdale Rail Stn | 08:57 | Leaves from | 6 |   |
| B144 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:39 | LOT D | 08:50 | Arrives at | 6 |   |
| B145 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 08:56 | Torresdale Rail Stn | 09:07 | Leaves from | 6 |   |
| B146 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:49 | LOT D | 09:00 | Arrives at | 6 |   |
| B147 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 09:06 | Torresdale Rail Stn | 09:17 | Leaves from | 6 |   |
| B148 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 08:59 | LOT D | 09:10 | Arrives at | 6 |   |
| B149 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 09:16 | Torresdale Rail Stn | 09:27 | Leaves from | 6 |   |
| B150 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 09:09 | LOT D | 09:20 | Arrives at | 6 |   |
| B151 | Blue | BL-3 | 40 ft low-floor | M-F | LOT D | 09:26 | Torresdale Rail Stn | 09:37 | Leaves from | 6 |   |
| B152 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 09:19 | LOT D | 09:30 | Arrives at | 6 |   |
| B153 | Blue | BL-1 | 40 ft low-floor | M-F | LOT D | 09:36 | Torresdale Rail Stn | 09:47 | Leaves from | 6 |   |
| B154 | Blue | BL-2 | 40 ft low-floor | M-F | Torresdale Rail Stn | 09:29 | LOT D | 09:40 | Arrives at | 6 |   |
| B155 | Blue | BL-2 | 40 ft low-floor | M-F | LOT D | 09:46 | Torresdale Rail Stn | 09:57 | Leaves from | 6 |   |
| B156 | Blue | BL-3 | 40 ft low-floor | M-F | Torresdale Rail Stn | 09:39 | LOT D | 09:50 | Arrives at | 6 | Block ends; runs empty to yard |
| B157 | Blue | BL-1 | 40 ft low-floor | M-F | Torresdale Rail Stn | 09:49 | LOT D | 10:00 | Arrives at | 6 |   |

… (413 more rows in the original file)

**Sheet: Layover**

| Layover stands |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Turnaround over 12 minutes: unload 4 minutes, move to a stand, back in a bay 5 minutes before departure (FD-07 1.2). Same on all five weekdays. |   |   |   |   |   |   |   |   |   |
| Stand | Block | Vehicle | Route | Arrives | Onto stand | Off stand | Unloads in bay | Loads in bay | Leaves |
| L1 | BL-2 | 40 ft bus | Blue | 14:40 | 14:44 | 15:41 | 2 | 6 | 15:46 |
| L2 | GD-2 | 26 ft cutaway | Gold | 14:52 | 14:56 | 15:35 | 1 | 4 | 15:40 |
| The two layovers overlap from 2:56 to 3:35 p.m., so the hub needs two stands: one for a 40 ft bus and one for a 26 ft cutaway. |   |   |   |   |   |   |   |   |   |
| The long midday gaps in blocks BL-3 (09:50 to 14:26) and GR-2 (09:35 to 14:03) are not layovers. The timetable ends the block and starts a new one, with the bus at the yard in between. |   |   |   |   |   |   |   |   |   |
| Stand L1 is ahead of stand L2 with 35 ft between them. L2 can leave while L1 is occupied, and does at 3:35 p.m. |   |   |   |   |   |   |   |   |   |

**Sheet: 3-10 pm count**

| Who was in the lot at 3:10 p.m. (Monday, Wednesday, Friday pattern) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Matches Bryan's count of eight on Friday, July 10. |   |   |   |   |   |   |   |   |
| No. | Route | Block | Vehicle | In | Out | Where | Bay or stand | Note |
| 1 | Coach S | CS-P2 | 45 ft coach | 15:10 | 15:15 | Passenger bay | 1 | Block starts |
| 2 | Orange | OR-1 | 40 ft bus | 15:05 | 15:16 | Passenger bay | 2 | Turnaround |
| 3 | Gold | GD-1 | 26 ft cutaway | 15:04 | 15:14 | Passenger bay | 3 | Turnaround |
| 4 | Coach N | CN-P2 | 45 ft coach | 15:07 | 15:12 | Passenger bay | 4 | Block starts |
| 5 | Green | GR-1 | 40 ft bus | 15:05 | 15:13 | Passenger bay | 5 | Turnaround |
| 6 | Blue | BL-4 | 40 ft bus | 15:10 | 15:16 | Passenger bay | 6 | Turnaround |
| 7 | Blue | BL-2 | 40 ft bus | 14:44 | 15:41 | Laying over, no passengers | L1 | Needs a place to stand, not a bay |
| 8 | Gold | GD-2 | 26 ft cutaway | 14:56 | 15:35 | Laying over, no passengers | L2 | Needs a place to stand, not a bay |
|   | At bays | 6 |   |   |   |   |   |   |
|   | Laying over | 2 |   |   |   |   |   |   |
|   | On Tuesday and Thursday the Gold bus GD-1 is in from 15:06 to 15:15 instead. The count at 3:10 is the same. |   |   |   |   |   |   |   |

**Sheet: Afternoon peak board**

| Bays and stands, 2:30 to 3:55 p.m., M W F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per minute. Grey is the 2 minute gap. Times across the top are every 5 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 14:30 |   | 14:35 |   |   | 14:40 |   |   | 14:45 |   | 14:50 |   |   | 14:55 |   |
| Bay 1 (45 ft) |   |   |   |   |   | CS-P1 |   |   |   |   |   | GD-2 |   |   |   |
| Bay 2 (40 ft) | OR-1 |   |   |   |   | BL-2 |   |   |   |   |   |   |   |   |   |
| Bay 3 (26 ft) |   | GD-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay 4 (45 ft) |   |   |   | CN-P1 |   |   |   |   |   | CJ-P1 |   |   |   |   |   |
| Bay 5 (40 ft) |   |   | GR-2 |   |   |   |   |   | GR-1 |   |   |   |   | GR-2 |   |
| Bay 6 (40 ft) | BL-1 |   |   |   |   |   | BL-4 |   |   |   | BL-3 |   |   |   |   |
| Stand L1 |   |   |   |   |   |   |   | BL-2 |   |   |   |   |   |   |   |
| Stand L2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   | GD-2 |
|   | Blue |   |   |   | Green |   |   |   |   | Orange |   |   | Gold |   |   |
| Route letters: BL Blue, GR Green, OR Orange, GD Gold, CN CS CJ coaches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Minute count**

| Vehicles needing a bay or a stand, minute by minute |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted from "Bay for every bus" and "Layover". A bay is held until it is clear (2 minutes after departure). |   |   |   |   |   |   |   |   |   |
| Time | Minute | 45 ft coach, bay | 40 ft bus, bay | 26 ft cutaway, bay | 45 + 40 ft | All bays, M W F | All bays, T Th | On layover stand | In the lot (no 2 min gap) |
| 05:00 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 05:01 | 301 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:02 | 302 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:03 | 303 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:04 | 304 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:05 | 305 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:06 | 306 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 05:07 | 307 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 05:08 | 308 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:09 | 309 | 0 | 1 | 1 | 1 | 2 | 2 | 0 | 2 |
| 05:10 | 310 | 0 | 1 | 1 | 1 | 2 | 2 | 0 | 2 |
| 05:11 | 311 | 0 | 3 | 1 | 3 | 4 | 4 | 0 | 4 |
| 05:12 | 312 | 0 | 3 | 1 | 3 | 4 | 4 | 0 | 4 |
| 05:13 | 313 | 0 | 3 | 1 | 3 | 4 | 4 | 0 | 3 |
| 05:14 | 314 | 0 | 3 | 1 | 3 | 4 | 4 | 0 | 2 |
| 05:15 | 315 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 2 |
| 05:16 | 316 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 0 |
| 05:17 | 317 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 0 |
| 05:18 | 318 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:19 | 319 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:20 | 320 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:21 | 321 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:22 | 322 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:23 | 323 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 1 |
| 05:24 | 324 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 1 |
| 05:25 | 325 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:26 | 326 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 1 |
| 05:27 | 327 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 1 |
| 05:28 | 328 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:29 | 329 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 05:30 | 330 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:31 | 331 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:32 | 332 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:33 | 333 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 1 |
| 05:34 | 334 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 2 |
| 05:35 | 335 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 3 |
| 05:36 | 336 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 2 |
| 05:37 | 337 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 2 |
| 05:38 | 338 | 0 | 1 | 1 | 1 | 2 | 2 | 0 | 2 |
| 05:39 | 339 | 0 | 1 | 1 | 1 | 2 | 2 | 0 | 2 |
| 05:40 | 340 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 3 |
| 05:41 | 341 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 3 |
| 05:42 | 342 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 3 |
| 05:43 | 343 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 2 |
| 05:44 | 344 | 0 | 2 | 1 | 2 | 3 | 3 | 0 | 1 |
| 05:45 | 345 | 0 | 3 | 1 | 3 | 4 | 4 | 0 | 3 |
| 05:46 | 346 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 2 |
| 05:47 | 347 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 2 |
| 05:48 | 348 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:49 | 349 | 0 | 2 | 0 | 2 | 2 | 2 | 0 | 2 |
| 05:50 | 350 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 3 |
| 05:51 | 351 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 3 |
| 05:52 | 352 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 3 |
| 05:53 | 353 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 2 |
| 05:54 | 354 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 2 |
| 05:55 | 355 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 3 |
| 05:56 | 356 | 0 | 3 | 0 | 3 | 3 | 3 | 0 | 1 |

… (944 more rows in the original file)

**Sheet: Assumptions**

| What was assumed |   |
|---|---|
| 1 | Timetable: weekday trips effective June 29, 2026. Buses run on time. Late running is not modelled. |
| 2 | Turnaround of 12 minutes or less: the bus stays in its bay from arrival to departure (FD-07 1.1). |
| 3 | Turnaround of more than 12 minutes: 4 minutes to unload, then a stand, then a bay 5 minutes before departure (FD-07 1.2). |
| 4 | Block ends: 4 minutes, then away empty. Block starts: in the bay 5 minutes before departure (FD-07 1.3). |
| 5 | Where the timetable says "Block ends; runs empty to yard" and the same block number starts again later, the bus is treated as at the yard in between, not on a stand. |
| 6 | A bay is free 2 minutes after the bus before it is due out. The next bus may take it on that minute (FD-07 1.4). |
| 7 | Each route has one regular bay. Buses go elsewhere only when the regular bay is taken or the bus is about to lay over. |
| 8 | Coaches: N and J share bay 4, the coach bay nearer the door, because Coach N carries a wheelchair user most weeks. S uses bay 1. |
| 9 | Green and Blue, the two busiest routes, have bays 5 and 6. They leave to the west, and the exit is right there. |
| 10 | Assignments use only movements drawn and checked on sheets C-2 to C-4. Stand L1 can be reached from bay 2 and feeds bay 6. Stand L2 can be reached from bay 1 and feeds bay 4. |
| 11 | Yard trips arrive and leave in the same street direction as the route. The yard location is not in the timetable. |
| 12 | Bays were assigned by an optimizer that keeps routes at their regular bay as often as possible. The conflict columns on "Bay for every bus" recheck the result with live formulas. |

## LotD\_Hub\_Concept\_Drawings.pdf

[Open the file](output/LotD_Hub_Concept_Drawings.pdf) · PDF, 480 KB

```
--- page 1 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
LAYOUT PLAN
Scale: 1 in = 20 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-1
N
0
20
40
60
80
FEET   1 in = 20 ft
REQUEST AND RESULT
What was asked for
This layout
Why
8 bays
6 bays + 2 layover
8 was 6 in bays and 2 laying over at 3:10 p.m.
60 patient spaces
50 spaces
Buses stay off the tank, cars stay out of the bus roadway,
and 20% of spaces must be accessible (wider)
Both big trees
Both kept
No digging or curb inside 20 ft of either trunk
Two shelters
Two
Bays 3/4 (coaches N, J, Gold) and bays 5/6 (Green, Blue)
BAYS AND LAYOVER STANDS (bus-by-bus use is in the workbook)
Bay
Built for
Pitch / face
Tooth
Nose-return
Platform
Door, lift
Regular use
1
45 ft coach
72'-0"
8'-0"
4 ft
10 ft min
Lift 31 ft back
Coach S
2
40 ft bus
45'-8" face
8'-0"
4 ft
10 ft min
Front ramp
Orange
3
26 ft cutaway
60'-0"
6'-0"
4 ft
10 ft walk
Lift 21 ft back
Gold
4
45 ft coach
49'-6" face
8'-0"
4 ft
10 ft walk
Lift 31 ft back
Coach N, Coach J
5
40 ft bus
65'-0"
8'-0"
4 ft
10 ft min
Front ramp
Green
6
40 ft bus
45'-0" face
8'-0"
4 ft
10 ft min
Front ramp
Blue
L1
40 ft bus
41 x 11 ft
Layover, front stand
L2
26 ft cutaway
26 x 11 ft
Layover, rear stand
PATIENT PARKING
Patient parking
Spaces
Basis
Accessible, van (8 ft + shared 8 ft aisle)
2
ADA 208.2.4: 1 in 6 of the accessible spaces
Accessible, car (8 ft min + shared 5 ft aisle)
8
ADA 208.2.2: 20% at an outpatient physical therapy facility
Standard, 9 x 18 ft
40
Same stall size and 24 ft aisle as today
TOTAL
50
Lease 11.1 requires 40. Striping on the survey shows about 169 today.
NOTES
1. Buses run one way: in at the west cut, south, east along the pavilion, north, out at the new cut. Doors are on the right, so every
    bay faces a platform and nobody crosses the bus roadway to reach the pavilion.
2. Coaches arrive from the east and leave to the east. They never pass the school.
3. Cars use only the existing east cut. No connection between the parking and the bus roadway.
4. All bus movement is west of X = 228, on the old laundry slab (cores P-1 to P-7: 8.8 to 9.2 in. of sound concrete).
5. New platform edges are 6 in. above the bus roadway. Along bays 3 and 4 the new overlay is thickened by up to 3 in. at the curb so the
    platform meets the existing walk at 2% or flatter.
6. Bay 3 pitch is 60 ft, not the 45 ft minimum, so that coaches can pass behind it into bay 4.
7. Stand L1 feeds bay 6 and stand L2 feeds bay 4. Those are the only stand-to-bay moves the schedule needs.
8. Tank position is from record drawing C-7 tied to the lot lines. Trees, poles, hydrant and curb cuts are from the survey.
9. Survey striping is hidden here for clarity and kept on layer V-STRP in the DXF.
BUS CURB SETTING-OUT, FACE OF CURB (survey grid, ft)
Pt
X
Y
W1
0.0
157.0
W2
17.4
157.0
W3
18.0
151.0
W4
10.0
101.5
W5
18.0
79.0
W6
10.0
34.0
W7
6.0
24.0
W8
6.0
5.0
Pt
X
Y
W9
11.0
0.0
S1
69.0
0.0
S2
77.0
6.0
S3
107.0
0.0
S4
137.0
8.0
S5
186.5
0.0
S6
192.5
0.0
S7
218.0
0.0
Pt
X
Y
S8
224.0
6.0
E1
224.0
72.0
E2
212.0
80.0
E3
220.0
125.0
E4
212.0
145.0
E5
220.0
190.0
E6
226.0
190.0
LEGEND
New 6 in. curb at bus roadway
New platform
New or rebuilt driveway apron
Edge of no-vehicle island (paint, posts)
Bus at the bay, drawn to size
Passenger door (heavy), coach luggage doors
Ramp or lift, and level boarding space
Layover stand
Shelter, 5 x 14 ft
20 ft tree protection
Buried tank (record drawing C-7)
Light pole out (X), new position (circle)
Curb parking removed
HOW THE PARTS WERE SET
Bus roadway, tooth tips to the far edge or stand line: 46 ft west leg, 32 ft south leg, 32 ft east leg. FD-07 minimum is 26 ft.
Swept paths on C-2 to C-4 set the rest.
Layover gap: 35 ft between stands. FD-07 minimum is 25 ft.
Shelters: at least 2.5 ft back from the platform edge. Clear walk behind: 6.4 ft at shelter 1, 4.6 ft at shelter 2.
New exit: 32 ft at the property line, returns of 10 ft (west) and 12 ft (east). Pole 4471 is about 4 ft from the west return and the
hydrant is 24 ft away.
Bay 6: the front bumper stops 2.4 ft inside the property line. The driver stops again at the walk before pulling out.
Wingate, south curb: parking comes off for 30 ft west and 20 ft east of the west cut, and from 15 ft west of the hydrant to the
east cut. The long stretch is what lets a coach turn right without swinging wide.
72'-0" PITCH (BAY 1)
45'-8" BAY 2 FACE (LAST BAY)
60'-0" PITCH (BAY 3)
49'-6" BAY 4 FACE (LAST BAY)
65'-0" PITCH (BAY 5)
45'-0" BAY 6
46'-0" CLEAR
32'-0" CLEAR
32'-0" CLEAR
10'-0"
10'-0"
6'-0"
35'-0"
11'-0"
14'-0"
EXIST CUT 30'-0"
150'-0"
NEW CUT 32'-0"
86'-0"
EXIST 24'-0"
15 AT 9'-0" = 135'-0"
13 AT 9'-0" = 117'-0"
18'-0"
24'-0" AISLE
18'-0"
18'-0"
26'-0" AISLE
5'
18'-0"
24'-0"
110'-0" ACCESSIBLE ROW
77'-0" TO BAY 3
18'-0"
4'
190'-0" LOT D
340'-0" LOT D
PAVILION C (3 STORY BRICK)
6 FT FENCE, ADJ. PARCEL ORLAND COLD STORAGE
RETAINING WALL WITH RAILING (LOW SIDE EAST)
E. WINGATE STREET  (60' R/W - 40' CARTWAY, TWO-WAY)
INLET
INLET
MH RIM 59.9 (ACCESS 1)
MH RIM 60.6 (ACCESS 2)
15" RCP
BAY 1  COACH S
45 FT
BAY 2  ORANGE
40 FT
BAY 3 GOLD
26 FT
BAY 4  COACH N, J
45 FT
BAY 5  GREEN
40 FT
BAY 6  BLUE
40 FT
LAYOVER L1
40 FT
LAYOVER L2
26 FT
NO-VEHICLE ISLAND, 13,000 SQ FT
PAINT AND FLEXIBLE POSTS ONLY.
EXISTING ASPHALT STAYS. NO CURB, NO DIGGING.
34" LONDON PLANE
KEPT. 20 FT NO-DIG
30" LONDON PLANE
KEPT. 20 FT NO-DIG
BUSES ONLY
IN
BUSES
ONLY
OUT
CARS IN AND OUT
BY EXISTING EAST CUT
15 SPACES
13 SPACES
12 SPACES
10 ACCESSIBLE SPACES, 2 OF THEM VAN
ADA
ADA
VAN
VAN
ADA
ADA
ADA
ADA
ADA
ADA
NORTH ENTRANCE
SHELTER 1, 5 x 14: BAYS 3 AND 4
DRIVER CROSSWALK TO RELIEF ROOM
RAMP REBUILT AT 1:12
LP-4 STAYS; STALL HATCHED OUT
LP-2 STAYS
BURIED TANK (DWG C-7), 74 x 80 FT:
CARS ONLY, NO BUSES, NO TRUCKS
OVER 10 TONS, NO FOUNDATIONS
EXISTING 10 FT WALK LINKS EVERY PLATFORM TO THE DOOR
HYDRANT: NOT TOUCHED
POLE 4471: NOT TOUCHED
4 FT CLEAR OF CURB RETURN
NO STOPPING 30 FT
20 FT
NO STOPPING, EAST CURB CUT TO 15 FT WEST OF THE HYDRANT (167 FT)
CURB PARKING STAYS (81 FT)
LP-1 NEW
LP-1 OUT
LP-3 NEW
LP-3 OUT
LP-5 NEW
LP-5 OUT
LP-6 NEW
LP-6 OUT
EAST EDGE OF OLD CONCRETE
SLAB, X = 228 (BUSES STAY WEST)
W1
W2
W3
W4
W5
W6
W7
W8
W9
S1
S2
S3
S4
S5
S6
S7
S8
E1
E2
E3
E4
E5
E6

--- page 2 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
HOW THE BUSES GET IN, AROUND AND OUT
Scale: 1 in = 20 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-2
45 FT COACH, FROM THE EAST AND BACK TO THE EAST: BAYS 1 AND 4
N
40 FT BUS, FROM THE WEST AND BACK TO THE WEST: BAY 5
N
0
20
40
60
80
FEET   1 in = 20 ft
SWEPT-PATH CHECK: every movement the schedule uses, with every other bay and stand occupied. FD-07 requires 2 ft to a fixed object or standing vehicle, and tail swing over a platform of 18 in. or less.
Movement
Vehicle
To a bus, ft
To parked car or post, ft
To island, ft
Tail over platform, in.
Bay 1, in from the east
45 ft coach
clear
12.6
clear
0
Bay 1, out to the east
45 ft coach
2.4
9.3
4.6
12
Bay 1, in from the west
40 ft bus
clear
3.0
21.1
0
Bay 1, out to the west
40 ft bus
2.6
2.6
8.0
5
Bay 1, in from the west
26 ft cutaway
clear
4.8
clear
0
Bay 2, in from the east
40 ft bus
3.4
12.7
23.4
0
Bay 2, out to the east
40 ft bus
3.0
10.3
7.1
5
Bay 2, in from the west
40 ft bus
3.4
2.6
15.6
0
Bay 3, in from the west
26 ft cutaway
3.3
12.7
21.1
0
Bay 3, out to the east
26 ft cutaway
2.6
17.5
6.1
0
Bay 4, in from the east
45 ft coach
2.3
12.6
20.5
0
Movement
Vehicle
To a bus, ft
To parked car or post, ft
To island, ft
Tail over platform, in.
Bay 4, out to the east
45 ft coach
2.6
8.9
3.0
11
Bay 4, in from the west
26 ft cutaway
2.7
11.5
19.0
0
Bay 4, out to the east
26 ft cutaway
3.1
16.9
5.9
0
Bay 5, in from the west
40 ft bus
2.5
2.6
18.5
0
Bay 5, out to the west
40 ft bus
3.1
3.1
4.3
5
Bay 6, in from the west
40 ft bus
2.6
3.2
16.7
0
Bay 6, out to the west
40 ft bus
23.2
4.2
17.6
0
Bay 2 to stand L1
40 ft bus
2.8
clear
7.9
0
Bay 1 to stand L2
26 ft cutaway
5.3
clear
14.5
0
Stand L1 to bay 6
40 ft bus
3.2
clear
13.2
0
Stand L2 to bay 4
26 ft cutaway
10.1
clear
14.5
0
HOW IT RUNS
1. In at the west cut. Coaches and Orange turn left in from the east.
    Blue, Green and Gold turn right in from the west.
2. Counterclockwise. The door side is always the platform side.
3. Any bay can be entered or left with every other bay full. No reversing.
4. Out at the new cut. Coaches, Orange and Gold go right. Blue and Green go left.
5. Stop bar at the walk before the exit. Pedestrians first.
6. Drivers leaving a layover stand go to bay 6 (from L1) or bay 4 (from L2).
Paths are modelled at creep speed from the Fleet Data Sheet axle dimensions,
at no more than 95% of full lock. Mirrors add 10 in. each side and are not in
the body outline. Walk or cone-test bays 1, 4 and 5 before final design.
The tightest gap is 2.3 ft: coach into bay 4, passing a bus standing in bay 3.
ON THE PLANS
Blue: arriving. Red: leaving. Orange: moving to or from a stand. Pink: other buses, all in place.
Black outline: bus stopped at its bay.
1
2
3
4
5
6
L1
L2
E. WINGATE STREET
PARKED CARS STAY
PARKING REMOVED
NO-VEHICLE ISLAND
PATIENT PARKING
(CARS USE EAST CUT)
TO NORTH ENTRANCE
Right turn out stays on our side
of the Wingate center line
Left turn in from westbound lane
1
2
3
4
5
6
L1
L2
E. WINGATE STREET
PARKED CARS STAY
PARKING REMOVED
NO-VEHICLE ISLAND
PATIENT PARKING
(CARS USE EAST CUT)
TO NORTH ENTRANCE
Right turn in from eastbound lane
Left turn out

--- page 3 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
BUS ARRIVALS, EVERY BAY
Scale: 1 in = 40 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-3
1. Bay 1, in from the east. 45 ft coach
2. Bay 1, in from the west. 40 ft bus
3. Bay 1, in from the west. 26 ft cutaway
4. Bay 2, in from the east. 40 ft bus
5. Bay 2, in from the west. 40 ft bus
6. Bay 3, in from the west. 26 ft cutaway
7. Bay 4, in from the east. 45 ft coach
8. Bay 4, in from the west. 26 ft cutaway
9. Bay 5, in from the west. 40 ft bus
10. Bay 6, in from the west. 40 ft bus
READING THESE PANELS
Each panel is one movement at 1 in = 40 ft, drawn with every other bay and both stands full.
Shaded area: everything the bus body passes over. Thin outlines: the bus every 8 ft or so.
Dashed line: path of the rear (drive) axle. Black outline: bus stopped at the bay.
Gray boxes on Wingate: parked cars that stay.
Which routes use which movement
Blue, Green: in from the west, out to the west (bays 5 and 6).
Orange: in from the east, out to the east (bay 2).
Gold: in from the west, out to the east (bay 3, overflow bay 4).
Coaches N, S, J: in from the east, out to the east (bays 1 and 4).
Bay 1 from the west: one Gold (2:52 p.m., before layover), one Blue (3:40 p.m., ends block).
Bay 2 from the west: one Blue (2:40 p.m., before layover).
Assumed: buses starting or ending a block come from and return to the yard
the same way their route runs. The timetable does not say where the yard is.
1
2
3
4
5
6
L1
L2
Least gap
12.6 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
3.0 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
4.8 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
3.4 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.6 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
3.3 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.3 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.7 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.5 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.6 ft
Tail over
platform
0 in.

--- page 4 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
BUS DEPARTURES AND LAYOVER MOVES
Scale: 1 in = 40 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-4
1. Bay 1, out to the east. 45 ft coach
2. Bay 1, out to the west. 40 ft bus
3. Bay 2, out to the east. 40 ft bus
4. Bay 3, out to the east. 26 ft cutaway
5. Bay 4, out to the east. 45 ft coach
6. Bay 4, out to the east. 26 ft cutaway
7. Bay 5, out to the west. 40 ft bus
8. Bay 6, out to the west. 40 ft bus
9. Bay 2 to stand L1. 40 ft bus
10. Bay 1 to stand L2. 26 ft cutaway
11. Stand L1 to bay 6. 40 ft bus
12. Stand L2 to bay 4. 26 ft cutaway
1
2
3
4
5
6
L1
L2
Least gap
2.4 ft
Tail over
platform
12 in.
1
2
3
4
5
6
L1
L2
Least gap
2.6 ft
Tail over
platform
5 in.
1
2
3
4
5
6
L1
L2
Least gap
3.0 ft
Tail over
platform
5 in.
1
2
3
4
5
6
L1
L2
Least gap
2.6 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.6 ft
Tail over
platform
11 in.
1
2
3
4
5
6
L1
L2
Least gap
3.1 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
3.1 ft
Tail over
platform
5 in.
1
2
3
4
5
6
L1
L2
Least gap
4.2 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
2.8 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
5.3 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
3.2 ft
Tail over
platform
0 in.
1
2
3
4
5
6
L1
L2
Least gap
10.1 ft
Tail over
platform
0 in.

--- page 5 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
ENLARGED PLATFORMS AND ACCESSIBLE PARKING
Scale: 1 in = 10 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-5
A.  SOUTH PLATFORM (BAYS 3 AND 4), NORTH ENTRANCE AND ACCESSIBLE PARKING
B.  WEST PLATFORM (BAYS 1 AND 2). NORTH TO THE RIGHT
C.  EAST PLATFORM (BAYS 5 AND 6). NORTH TO THE RIGHT
0
10
20
30
40
50
60
FEET   1 in = 10 ft
N
N
ACCESSIBILITY BASIS (2010 ADA Standards)
1. Boarding space at every bay: 8 ft deep by 5 ft long for the ramp buses. Lift bays get 5 ft of clear floor beyond the lowered lift.
2. Boarding spaces slope 2% or less across the platform. Along the curb they follow the roadway, 1.6% at bays 1, 2, 5 and 6.
3. Every bay door connects to the North Entrance on platform and walk, with no roadway crossing.
4. Accessible parking is 20% of the spaces (208.2.2, outpatient physical therapy), 2 of them van (208.2.4), nearest the door (208.3.1).
5. Car stalls 8 ft minimum with a 5 ft aisle. Van stalls 8 ft with an 8 ft aisle lined up on the entrance ramp.
6. Existing accessible stalls fall 3.7 to 3.9% away from the door. The limit is 2.1%. That is why this area has to be regraded.
7. No shelter, pole, bench or sign in any boarding space, luggage-door zone or within 2.5 ft of the platform edge.
DOORS, RAMPS AND LIFTS (Fleet Data Sheet FY27)
Vehicle
Bays
Front door
Rear door
Lift, behind bumper
Lift or ramp reach
Clear space shown
40 ft low-floor bus
2, 5, 6
3.5 ft
23.5 ft
none
Ramp, 3 ft at 1:6
5 x 8 ft
45 ft coach
1, 4
3.0 ft
none
31.0 ft
Lift, 4 ft 6 in.
5 x 9.5 ft
26 ft cutaway
3 (4 at peak)
5.5 ft
none
21.0 ft
Lift, 4 ft 4 in.
5 x 9.3 ft
BAYS 3 AND 4: OVERLAY BUILD-UP SO THE PLATFORM MEETS THE WALK
Bay
Existing pavement at curb
Platform edge to meet walk at 2%
Overlay added at curb
3, lift
62.03
62.75
2.7 in.
3, front door
62.10
62.81
2.6 in.
4, lift
62.15
62.74
1.0 in.
4, front door
62.28
62.83
0.5 in.
No base is opened for this. The extra overlay feathers out across the 32 ft south leg and stays off the platform side of the stands.
6.4'
8'-0"
6'-0"
10'-0"
9'
5'
8'
8'
8'
8'
8'
5'
8'
8'
5'
8'
8'
5'
9'
5'
18'
24' AISLE
BAY 3  GOLD, 26 FT CUTAWAY
BAY 4  COACH N AND COACH J, 45 FT COACH
Side lift, 21 ft behind bumper, 4 ft 4 in. reach. Level space 5 x 9.3 ft
Front door, 5.5 ft back
Side lift, 31 ft behind bumper, 4 ft 6 in. reach. Level space 5 x 9.5 ft
Front door, 3 ft back
Luggage doors, 8 to 24 ft back: keep clear
Shelter 1, 5 x 14 ft, open to the curb
Driver crosswalk, 6 ft, curb ramp at platform
LAYOVER L1 (bay 6 next)
LAYOVER L2 (bay 4 next)
EXISTING 10 FT WALK, EL. 62.9 TO 63.0
BUS ROADWAY
EAST LEG
WALK
6 FT
ACCESSIBLE
ACCESSIBLE
VAN
ACCESSIBLE
VAN
ACCESSIBLE
ACCESSIBLE
ACCESSIBLE
ACCESSIBLE
ACCESSIBLE
ACCESSIBLE
ACCESSIBLE
5 FT ACCESSIBLE ROUTE AT LOT LEVEL TO THE ENTRANCE RAMP. WHEEL STOPS HOLD CARS BACK.
Ramp rebuilt: 8 ft wide, 7 ft long, rises 0.56 ft (1:12.5).
Existing is 6 ft long (1:10.3), too steep. 3 ft landing plus recess.
AUTO DOOR, SILL 62.96
EX 62.38  NEW 62.39
EX 62.38  NEW 62.39
EX 62.05  NEW 61.99
EX 61.51  NEW 61.99
EX 61.53  NEW 61.99
EX 60.95  NEW 61.24
EX 60.96  NEW 61.24
REGRADE: 1.8% AWAY FROM THE WALK ACROSS ROUTE AND STALLS (2% MAX ANY WAY), THEN 5% DOWN THE AISLE TO MEET EXISTING
10'-0"
72'-0" PITCH
8'-0"
6'-0"
6'
BAY 1  COACH S, 45 FT COACH
BAY 2  ORANGE, 40 FT BUS
Side lift, 31 ft back, level space 5 x 9.5 ft
Front door
Luggage doors, 8 to 24 ft back
Ramp at front door, 1:6 to 6 in. curb, level space 5 x 8 ft
Rear door, 23.5 ft back
PLATFORM, 2% TO THE CURB
BUS ROADWAY, ONE WAY (SOUTH, TO THE LEFT)
EXISTING FENCE, ADJOINING PARCEL
LP-1
LP-5
EXISTING
ASPHALT
10'-0"
4.6'
65'-0" PITCH
6'-0"
2.4'
BAY 5  GREEN, 40 FT BUS
BAY 6  BLUE, 40 FT BUS
Ramp at front door, level space 5 x 8 ft
Ramp at front door, level space 5 x 8 ft
Rear door
Rear door
Shelter 2, 5 x 14 ft, open to the curb
PATIENT PARKING
SIDEWALK AND
NEW EXIT APRON
LP-3
LP-6

--- page 6 of 6 ---
TACONY CREEK MEDICAL CENTER
LOT D SHUTTLE AND COACH HUB, BEHIND PAVILION C
Concept for building committee review and civil engineer hand-off
CONCEPT
Not for construction.
No construction details or cost.
EARTH DISTURBANCE, GRADING AND PAVEMENT
Scale: 1 in = 20 ft on 24 x 36 in. sheet
Survey grid, feet. Survey: Bailey & Sons job 26-0318, issued 06/02/2026.
WISSAHICKON SHUTTLE & PARKING, INC.
Facility Design
Design standard: FD-07 Rev. 4
Fleet data: FY27 Rev. 1
DATE
July 28, 2026
Drawn:           Checked:
Rev. 0
C-6
N
0
20
40
60
80
FEET   1 in = 20 ft
EARTH DISTURBANCE COUNT
No.
Opened to stone or dirt
Sq ft
1
West platform and curb (bays 1, 2)
2,160
2
South platform infill and curb (bays 3, 4)
560
3
East platform, walk and curbs (bays 5, 6)
2,450
4
New exit driveway apron, 32 ft plus returns, with 2 ft street tie-in
550
5
West driveway apron rebuilt as bus section, with 2 ft street tie-in
420
6
Regraded accessible parking and aisle
5,380
7
North Entrance ramp rebuilt at 1:12 with side flares
100
8
Driver crosswalk curb ramp in existing walk
10
9
Four new light pole bases (25 sf each) and 350 ft of 2 ft conduit trench
800
TOTAL
12,430
Limit before Water Department plan review (memo item 1: stay under)
15,000
Room left
2,570
Areas include 1 ft of digging outside each new curb face. Not counted: milling and overlay that leaves the base alone.
IF THE OLD SLAB STOPS SHORT OF WINGATE
The northernmost core is at Y = 155. The joint in the asphalt suggests the slab runs the full depth of the lot, but nobody has
cored the last 35 ft. If there is no slab there, the bus lanes (about 2,210 sq ft, both legs) need full-depth concrete and the count
becomes about 14,640. Still under 15,000, with almost no room. Three cores at the red crosses settle it.
REGRADING AT THE NORTH ENTRANCE (item 6)
Today: 3.7 to 3.9% north-south across the accessible stalls and up to 4.6% crosswise between X = 235 and X = 260.
New: 1.8% from the walk across the route and stalls (Y = 0 to 23). Then 5% to meet existing at about Y = 54.
Most fill is 0.5 ft, at the foot of the stalls. No fill reaches the tank, which starts at Y = 92.
The west edge tapers to existing between X = 230 and X = 259. Spot figures read existing > new.
The entrance ramp is rebuilt from 1:10.3 to 1:12.5.
PAVEMENT
Bus roadway: existing 8.8 to 9.2 in. concrete passes FD-07 section 4 (8 in. or more). Mill and overlay only.
Aprons: 8 in. concrete on 6 in. stone. The existing west apron is uncored, so it is counted as rebuilt.
East of X = 228: 3 in. asphalt on 4 in. stone, no concrete. Cars only. Restripe; regrade only where shown.
Over the tank: no thicker paving than today. Its roof was designed for the present cover plus an H-10 truck (20,000 lb, 16,000 lb axle).
Our 40 ft bus weighs 42,500 lb with a 27,500 lb rear axle. Keep plows, trash and construction trucks off it as well: post a 10 ton limit.
LIGHT POLES AND TREES
Moved: LP-1, LP-3, LP-5, LP-6 (in the bus roadway or on a platform edge). New positions on C-1.
Stay: LP-2 (in the island) and LP-4 (2 ft from the tank; a stall is given up so no new base goes near it).
Nearest digging is 66 ft from the 30 in. plane and 80 ft from the 34 in. plane. No bus enters either 20 ft circle.
Planting the island later is possible, but every square foot opened counts toward the 15,000.
ASSUMPTIONS BEHIND THIS LAYOUT
1. The June 2026 timetable is the design schedule. A bus running early or late is not modelled.
2. Dwell, 2 minute gap, unload and layover times follow FD-07 section 1.
3. Yard trips follow the same street direction as the route.
4. The slab reaches from Y = 0 to the Wingate property line (cores stop at Y = 155).
5. Streets approves the 32 ft cut and the parking changes. Wanda has only had a first talk.
6. The tank sits where record drawing C-7 puts it. Both survey manholes fall inside that outline.
7. All 50 spaces serve Pavilion C patients and visitors, so the 20% accessible rule applies to all of them.
8. Accessible stall and aisle widths are the ADA minimums, except the two end stalls (9 ft). The row has 2 ft to spare.
9. Conduit trench length is an allowance. Nobody has located the existing lighting circuits.
PAVILION C (3 STORY BRICK)
6 FT FENCE, ADJ. PARCEL ORLAND COLD STORAGE
RETAINING WALL WITH RAILING (LOW SIDE EAST)
E. WINGATE STREET  (60' R/W - 40' CARTWAY, TWO-WAY)
INLET
INLET
MH RIM 59.9 (ACCESS 1)
MH RIM 60.6 (ACCESS 2)
15" RCP
1
2
3
4
5
6
7
8
LP-1 OUT
LP-2 STAYS
LP-3 OUT
LP-4 STAYS
LP-5 OUT
LP-6 OUT
P-1: 9.2 IN
P-2: 9.0 IN
P-3: 8.8 IN
P-4: 9.1 IN
P-5: 9.0 IN
P-6: 8.9 IN
P-7: 9.0 IN
P-8: NONE
P-9: NONE
P-10: NONE
P-11: NONE
CORE BEFORE FINAL DESIGN (3)
SLAB EDGE, X = 228
TANK, DWG C-7: X 262 TO 336,
Y 92 TO 172. 9 IN. ROOF SLAB,
DESIGNED FOR H-10 TRUCK
NO BUSES, NO DIGGING,
NO ADDED FILL OVER TANK
NOT DUG
BUS ROADWAY: MILL 2 IN. AND OVERLAY
ON EXISTING CONCRETE. BASE NOT OPENED.
62.37 > 62.39
62.38 > 62.39
61.70 > 62.08
61.71 > 62.08
61.51 > 61.99
61.52 > 61.99
60.79 > 61.04
60.81 > 61.04
60.50 > 60.64
60.48 > 60.64
60.48 > 60.44
60.46 > 60.44
```

## LotD\_Hub\_Concept\_Layout.dxf

[Open the file](output/LotD_Hub_Concept_Layout.dxf) · CAD drawing (DXF), 825 KB

```
Drawing with 1,055 objects on the layers 0, Defpoints, V-PROP, V-CURB, V-BLDG, V-WALK, V-STRP, V-TREE, V-UTIL, V-LITE, V-PVMT-JOINT, V-ROAD-CL, V-SPOT, V-TEXT, V-TTLB, C-CURB-BUS, C-CURB-WALK, C-DRWY, C-PLAT, C-ISLD, C-ISLD-PATT, C-BAY-VEHI, C-BAY-DOOR, C-BAY-BPAD, C-STND, C-PKNG-STRP, C-PKNG-ADA, C-PKNG-HATC, C-WALK-ADA, C-SHEL, C-XWLK, C-LITE-RELO, C-TREE-PROT, C-TANK-RCRD, C-SLAB-EDGE, C-SITE-REGR, C-SITE-DIST, C-ROAD-NPRK, C-ARRW, C-ANNO-DIMS, C-ANNO-TEXT, C-SWPT-45FT-BAY1-IN-FROM-EAST, C-SWPT-45FT-BAY1-OUT-TO-EAST, C-SWPT-40FT-BAY1-IN-FROM-WEST, C-SWPT-40FT-BAY1-OUT-TO-WEST, C-SWPT-26FT-BAY1-IN-FROM-WEST, C-SWPT-40FT-BAY2-IN-FROM-EAST, C-SWPT-40FT-BAY2-OUT-TO-EAST, C-SWPT-40FT-BAY2-IN-FROM-WEST, C-SWPT-26FT-BAY3-IN-FROM-WEST, C-SWPT-26FT-BAY3-OUT-TO-EAST, C-SWPT-45FT-BAY4-IN-FROM-EAST, C-SWPT-45FT-BAY4-OUT-TO-EAST, C-SWPT-26FT-BAY4-IN-FROM-WEST, C-SWPT-26FT-BAY4-OUT-TO-EAST, C-SWPT-40FT-BAY5-IN-FROM-WEST, C-SWPT-40FT-BAY5-OUT-TO-WEST, C-SWPT-40FT-BAY6-IN-FROM-WEST, C-SWPT-40FT-BAY6-OUT-TO-WEST, C-SWPT-40FT-BAY2-TO-L1, C-SWPT-26FT-BAY1-TO-L2, C-SWPT-40FT-L1-TO-BAY6, C-SWPT-26FT-L2-TO-BAY4, C-SITE-GRAD
Text in the drawing:
LOT D LIMIT / PROPERTY LINE  N 89%%d58'E  340.00'
PAVILION C  (3 STY BRICK)
NORTH ENTRANCE (AUTO DR)  CL X=266.0
EX 10' CONC WALK, 6" CURB AT LOT EDGE, FLUSH AT DOOR
EX RAMP
6' CHAIN LINK FENCE, ADJ. PARCEL N/F ORLAND COLD STORAGE
RET. WALL (LOW SIDE EAST), RAILING
EX CURB CUT 30'
EX CURB CUT 24'
E. WINGATE STREET  (60' R/W - 40' CARTWAY, TWO-WAY)
PARKING LANE 8'
EASTBOUND 12'
WESTBOUND 12'
PARKING LANE 8'
EX 12' CONC SIDEWALK
HC
HC
HC
HC
EX LOT D - BITUMINOUS, STRIPING WORN.  4 EX HC STALLS AT NORTH ENTRANCE
34" LONDON PLANE
30" LONDON PLANE
LP-1
LP-2
LP-3
LP-4
LP-5
LP-6
FIRE HYD
UP 4471
INLET
INLET
MH RIM 59.9 (ACCESS 1)
MH RIM 60.6 (ACCESS 2)
15" RCP
BURIED DETENTION STRUCTURE HERE - NOT LOCATED BY THIS SURVEY, SEE RECORD DWG C-7
REFLECTED JOINT IN PAVEMENT, X=228 +/-
61.69
61.69
61.76
61.78
61.82
61.85
61.90
61.96
61.98
62.03
62.08
62.10
61.70
61.71
61.72
61.31
61.34
61.40
61.44
61.46
61.51
61.55
61.61
61.64
61.66
61.73
61.73
60.79
60.81
60.81
61.21
61.22
61.28
61.31
61.35
61.39
61.44
61.49
61.51
61.56
61.57
61.64
60.51
60.48
60.50
60.88
60.91
60.95
61.02
61.04
61.08
61.13
61.18
61.19
61.25
61.29
61.35
60.36
60.38
60.35
60.58
60.62
60.66
60.71
60.75
60.78
60.81
60.87
60.90
60.95
61.01
61.04
60.24
60.24
60.24
60.29
60.33
60.35
60.42
60.43
60.47
60.52
60.56
60.60
60.63
60.67
60.72
60.07
60.08
60.09
59.98
60.01
60.08
60.13
60.15
60.19
60.21
60.25
60.30
60.34
60.40
60.42
59.96
59.96
59.98
59.70
59.74
59.76
59.80
59.84
59.90
59.93
59.98
60.00
60.04
60.10
60.15
59.83
59.81
59.80
59.37
59.42
59.46
59.52
59.57
59.59
59.65
59.69
59.73
59.74
59.78
59.82
59.69
59.69
59.70
59.07
59.14
59.19
59.22
59.26
59.29
59.32
59.38
59.40
59.46
59.51
59.53
59.56
59.56
59.56
TOPOGRAPHIC & FEATURE SURVEY - LOT D, TACONY CREEK MEDICAL CENTER
PREPARED BY: BAILEY & SONS LAND SURVEYORS, PHILADELPHIA PA   O. BAILEY PLS    JOB 26-0318   FIELD 05/19/2026  ISSUED 06/02/2026
UNITS: US SURVEY FEET.  LOCAL GRID, ORIGIN (0,0) = SW CORNER OF LOT D.  +Y = SITE NORTH.  ELEVATIONS CITY DATUM.
SPOT GRADES: SEE LotD_spot_elevations.csv FOR FULL POINT LIST.  SUBSURFACE UTILITIES FROM RECORDS ONLY EXCEPT WHERE RIM SHOWN.
N
40 FT
BAY 1  COACH S
45 FT
BAY 2  ORANGE
40 FT
BAY 3 GOLD
26 FT
BAY 4  COACH N, J
45 FT
BAY 5  GREEN
40 FT
BAY 6  BLUE
40 FT
LAYOVER L1
40 FT
LAYOVER L2
26 FT
NO-VEHICLE ISLAND, 13,000 SQ FT
PAINT AND FLEXIBLE POSTS ONLY.
EXISTING ASPHALT STAYS. NO CURB, NO DIGGING.
34" LONDON PLANE
KEPT. 20 FT NO-DIG
30" LONDON PLANE
KEPT. 20 FT NO-DIG
BUSES ONLY
IN
BUSES
ONLY
OUT
CARS IN AND OUT
BY EXISTING EAST CUT
15 SPACES
13 SPACES
12 SPACES
10 ACCESSIBLE SPACES, 2 OF THEM VAN
ADA
ADA
VAN
VAN
ADA
ADA
ADA
ADA
ADA
ADA
NORTH ENTRANCE
SHELTER 1, 5 x 14: BAYS 3 AND 4
DRIVER CROSSWALK TO RELIEF ROOM
RAMP REBUILT AT 1:12
LP-4 STAYS; STALL HATCHED OUT
LP-2 STAYS
BURIED TANK (DWG C-7), 74 x 80 FT:
CARS ONLY, NO BUSES, NO TRUCKS
OVER 10 TONS, NO FOUNDATIONS
EXISTING 10 FT WALK LINKS EVERY PLATFORM TO THE DOOR
HYDRANT: NOT TOUCHED
POLE 4471: NOT TOUCHED
4 FT CLEAR OF CURB RETURN
NO STOPPING 30 FT
20 FT
NO STOPPING, EAST CURB CUT TO 15 FT WEST OF THE HYDRANT (167 FT)
CURB PARKING STAYS (81 FT)
LP-1 NEW
LP-1 OUT
LP-3 NEW
LP-3 OUT
LP-5 NEW
LP-5 OUT
LP-6 NEW
LP-6 OUT
EAST EDGE OF OLD CONCRETE
SLAB, X = 228 (BUSES STAY WEST)
62.40
62.31
61.99
62.40
62.31
61.99
61.24
60.44
62.40
62.31
61.99
61.24
60.44
62.40
62.31
61.99
61.24
60.44
LOT D SHUTTLE HUB - CONCEPT LAYOUT. NOT FOR CONSTRUCTION. JULY 28, 2026.
SURVEY BY BAILEY & SONS JOB 26-0318 RETAINED UNCHANGED ON V- LAYERS. NEW WORK ON C- LAYERS. US SURVEY FEET, SURVEY GRID.
SWEPT PATHS (C-SWPT-*), PROPOSED SPOT GRADES, REGRADING AND DISTURBANCE LIMITS ARE ON LAYERS TURNED OFF. TURN ON AS NEEDED.
TANK LOCATION FROM RECORD DRAWING C-7 (1998), NOT FROM SURVEY.
```

## LotD\_Hub\_Cover\_Memo.docx

[Open the file](output/LotD_Hub_Cover_Memo.docx) · Word document, 38 KB

**Memo**

**To:** Heather Allen, for the Building Committee  
**From:** Astrid Castro, Facility Design, Wissahickon Shuttle & Parking, Inc.  
**Date:** July 28, 2026  
**Subject:** Lot D shuttle and coach hub: the concept we ask you to approve

We recommend a hub with **six bus bays, two layover stands and 50 patient spaces**. Both big trees stay, and there are two shelters. Every bus on the weekday timetable has a bay, and any bay can be entered or left with all the others full.

**What we are getting**

- Mary’s plan at heart: bays by the pavilion, a new exit on Wingate Street, and buses kept apart from cars. We turned it around, with buses on the west and patients on the east, nearest the door. The buried tank on the east side cannot carry a bus. Going west along the pavilion would also put the bus doors on the wrong side.

- Buses enter at the west driveway, loop once, and leave by the new one. Passengers reach the door without crossing a bus lane. Coaches come from the east, leave to the east, and no longer have to swing around parked cars.

- 50 patient spaces; the lease requires 40. Ten are accessible, in a row at the entrance, because federal rules require 20 percent at a physical therapy clinic. The slope there is too steep today and will be regraded.

**What we are not getting**

- **Eight bays.** Eight buses really were there at 3:10 p.m. Two of them were laying over, so they need a place to wait, not a bay.

- **Sixty patient spaces.** Ten short. Accessible spaces take more room, and the open ground around the trees can only be reached by driving through the buses. The lot is striped for about 169 cars today, so other people who park there will need somewhere else.

- **A shelter at every bay.** One serves bays 3 and 4, with two of the three coach routes. The other serves Green and Blue, our busiest. Coach S, at bay 1, has no shelter and the longest walk, about 360 feet.

- **New planting, for now.** Digging it up would use up our margin on the 15,000 square foot limit below.

**What could still bite us**

- **The City.** The Streets Department has to approve the new driveway and the loss of about 217 feet of curb parking on our side. So far there has only been a first talk. Without both, this layout does not work.

- **Digging limit.** We open 12,430 square feet, and at 15,000 the stormwater review starts. This counts on old concrete running all the way to Wingate, where nobody has drilled. If it stops short, we are at about 14,640. Three test cores will tell us, and they should come first.

- **The lease during construction.** We owe the clinic 40 equivalent spaces within 400 feet of the North Entrance while we build. Nobody has identified them yet.

- **The afternoon peak.** Just after 3:10 p.m. every bay and stand is full. A bus off schedule then has to wait in the bus lane.

- **The tank.** Patients’ cars are fine. Construction, trash and plow trucks over 10 tons must stay off it.

**What we need from you**

Approve the layout, and authorize the three cores and the formal application to Streets. Drawings, the survey-grid file and the bay workbook are attached.
