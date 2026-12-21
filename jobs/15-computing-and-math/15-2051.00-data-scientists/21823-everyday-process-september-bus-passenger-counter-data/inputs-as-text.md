# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PL-014\_APC\_Processing\_Standard\_rev3.docx

[Open the file](inputs/PL-014_APC_Processing_Standard_rev3.docx) · Word document, 39 KB

Ballona Valley Transit, Planning Department  
Document PL-014, revision 3, effective June 14, 2026  
Owner: Daniel Matthews, Service Planning Manager

This standard sets how automatic passenger counter (APC) records are turned into monthly ridership and load figures. About two thirds of the fleet carries counters, so each month’s records are a sample of the trips operated, and the sample has to be expanded to the full schedule.

#### 1. Source files

| **File**         | **One row is**                      | **Fields**                                                                                                                   |
|------------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| apc_stop_events  | One stop on one counted trip        | rec_id (upload number of the trip record), service_date, trip_id, route, dir, veh_id, stop_seq, stop_id, arr_time, ons, offs |
| schedule_trips   | One scheduled trip                  | trip_id, service_type (WKD, SAT, SUN), route, dir, block, sched_start, sched_end, rev_hours (running time plus layover)      |
| stops_by_pattern | One stop on a route and direction   | route, dir, stop_seq, stop_id, stop_name, cum_miles (miles from the first stop)                                              |
| service_calendar | One day                             | service_date, day, service_type operated, note                                                                               |
| missed_trips     | One scheduled trip that did not run | Service date, trip ID, route, direction, block, scheduled start, reason, logged by                                           |

Times run past 24:00 for trips after midnight, which belong to the service date on which the bus pulled out. Every trip serves all the stops of its route and direction. trip_id is unique across service types.

| **Route** | **Name**            | **Seats per bus** | **Service**          |
|-----------|---------------------|-------------------|----------------------|
| 1         | Washington Bl       | 38                | Daily                |
| 2         | Jefferson Bl        | 38                | Daily                |
| 3         | Culver Bl Local     | 26                | Weekday and Saturday |
| 4         | Sepulveda Bl        | 38                | Daily                |
| 5         | Overland / Westwood | 38                | Daily                |

Time periods go by the scheduled start of the trip.

| **Early**   | **AM Peak**  | **Midday**    | **PM Peak**    | **Evening**             |
|-------------|--------------|---------------|----------------|-------------------------|
| Before 6:00 | 6:00 to 8:59 | 9:00 to 14:59 | 15:00 to 18:59 | 19:00 to end of service |

#### 2. Screening trip records

A trip record is all the rows with one rec_id. Apply the tests in this order and count each rejected record once, under the first test it fails.

a\) Duplicate. The garage upload sometimes sends a trip twice under two rec_ids. Keep the first for each service date and trip_id.

b\) Incomplete. Reject a record that does not have a row for every stop of its route and direction.

c\) No count. Reject a record whose total ons or total offs is zero.

d\) Out of balance. Reject a record where total ons and total offs differ by more than 3 passengers or 10 percent of the larger total, whichever is greater.

Records that pass all four are usable.

#### 3. Balancing and load

For each usable record, set the trip’s boardings to the average of total ons and total offs. Scale the ons at every stop by one factor, and the offs by another, so that both add to that figure. Do not round.

Load leaving a stop is the running total of balanced ons less balanced offs. Where the running total is below zero, report the load at that stop as zero, without resetting the running total. Passenger miles are the load leaving each stop times the miles to the next stop, summed over the trip.

#### 4. Expansion to the schedule

a\) Average the usable records of each scheduled trip, stop by stop, for ons, offs and load. These are the trip averages. Every scheduled trip then counts once, however many times it was sampled.

b\) If a scheduled trip has no usable record in the month, fill it stop by stop with the mean of the trip averages for the same route, direction, service type and time period. Mark it as filled.

c\) Average daily figures are the sum of the trip averages over all scheduled trips of that service type.

d\) Monthly figures are each trip average times the number of days that trip operated: the days of its service type in the calendar, less the days it appears in the missed trips log. Revenue hours are treated the same way.

e\) Ratios for a route or a total are the ratio of the sums, not the average of ratios.

#### 5. Tables

One workbook, one sheet per table, in this order.

| **Sheet**   | **Rows**                                                                        | **Columns**                                                                                                                                                                                                                                                               |
|-------------|---------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Route Day | Service type and route, with a system total for each service type               | Scheduled trips, average daily boardings, passenger miles, revenue hours, boardings per revenue hour, average trip length (passenger miles per boarding)                                                                                                                  |
| 2 Period    | Service type, route and direction                                               | Average daily boardings in each time period, and all day                                                                                                                                                                                                                  |
| 3 Stops     | Weekday: route, direction and stop in sequence, with a total for each direction | Stop ID, stop name, average daily ons, average daily offs, average load leaving the stop (mean over scheduled trips)                                                                                                                                                      |
| 4 Max Load  | Weekday: route, direction and time period                                       | Maximum load point (the stop with the highest average load, taken over the scheduled trips in the period), that average load, seats, load factor (load divided by seats), usable records, and share of usable records whose own load leaving that stop is above the seats |
| 5 Month     | Service type and route, with service type totals and a system total             | Days, trips scheduled, trips missed, trips operated, boardings, passenger miles, revenue hours                                                                                                                                                                            |
| 6 Coverage  | Service type and route, with service type totals and a system total             | Records received, rejected under each of the four tests, usable, usable records as a share of trips operated, scheduled trips filled                                                                                                                                      |
| 7 Trips     | Every scheduled trip                                                            | Trip ID, service type, route, direction, time period, scheduled start, usable records, filled (Y/N), average boardings, average passenger miles, average highest load (the highest of the stop average loads)                                                             |

#### 6. Presentation

Keep full precision in the cells and round by number format: boardings, ons, offs, passenger miles in whole numbers; loads, revenue hours and boardings per hour to one decimal; trip length and load factor to two; shares as percentages to one decimal. When testing a load against the seats, round the load to two decimals first. Leave a period blank where no trips are scheduled.

Boardings must agree between sheets: 2 to 1, 3 to the weekday rows of 1, and 7 to 1.

## apc\_stop\_events\_2026-09.zip

[Open the file](inputs/apc_stop_events_2026-09.zip) · ZIP archive, 1.4 MB

```
apc_stop_events_2026-09.csv  (9,923,801 bytes)
```

## missed\_trips\_2026-09.xlsx

[Open the file](inputs/missed_trips_2026-09.xlsx) · Excel workbook, 8 KB

**Sheet: Missed Sep 2026**

| Service Date | Trip ID | Route | Dir | Block | Sched Start | Reason | Logged By |
|---|---|---|---|---|---|---|---|
| 2026-09-01 | 111051 | 1 | WB | 1109 | 16:55 | Late pull-out, trip cut | JD |
| 2026-09-01 | 111061 | 1 | WB | 1109 | 18:55 | Late pull-out, trip cut | RT |
| 2026-09-03 | 511007 | 5 | SB | 5102 | 07:47 | Traffic collision | RT |
| 2026-09-03 | 511014 | 5 | SB | 5102 | 10:37 | Traffic collision | LM |
| 2026-09-05 | 121007 | 1 | WB | 1201 | 08:37 | Mechanical - road call | LM |
| 2026-09-05 | 220018 | 2 | EB | 2204 | 17:50 | No operator available | RT |
| 2026-09-05 | 220021 | 2 | EB | 2204 | 20:10 | No operator available | JD |
| 2026-09-06 | 130006 | 1 | EB | 1303 | 08:30 | Traffic collision | JD |
| 2026-09-06 | 531011 | 5 | SB | 5302 | 17:07 | Traffic collision | RT |
| 2026-09-08 | 411018 | 4 | SB | 4113 | 08:22 | Street closure / police activity | JD |
| 2026-09-08 | 411033 | 4 | SB | 4113 | 11:42 | Street closure / police activity | RT |
| 2026-09-08 | 111036 | 1 | WB | 1102 | 13:37 | No operator available | RT |
| 2026-09-08 | 111046 | 1 | WB | 1102 | 15:55 | No operator available | JD |
| 2026-09-08 | 411069 | 4 | SB | 4102 | 18:52 | Mechanical - road call | LM |
| 2026-09-09 | 411050 | 4 | SB | 4110 | 15:42 | No operator available | RT |
| 2026-09-09 | 511025 | 5 | SB | 5108 | 15:47 | No operator available | JD |
| 2026-09-09 | 510036 | 5 | NB | 5108 | 19:40 | No operator available | JD |
| 2026-09-10 | 511033 | 5 | SB | 5101 | 18:27 | Mechanical - road call | LM |
| 2026-09-11 | 110028 | 1 | EB | 1101 | 11:30 | Street closure / police activity | RT |
| 2026-09-11 | 510033 | 5 | NB | 5105 | 18:20 | Street closure / police activity | LM |
| 2026-09-11 | 510036 | 5 | NB | 5108 | 19:40 | Street closure / police activity | RT |
| 2026-09-11 | 510038 | 5 | NB | 5105 | 21:00 | Street closure / police activity | JD |
| 2026-09-11 | 410081 | 4 | NB | 4103 | 22:35 | Street closure / police activity | JD |
| 2026-09-13 | 531009 | 5 | SB | 5302 | 15:07 | Mechanical - road call | JD |
| 2026-09-13 | 531011 | 5 | SB | 5302 | 17:07 | Mechanical - road call | JD |
| 2026-09-13 | 130033 | 1 | EB | 1301 | 17:40 | Mechanical - road call | JD |
| 2026-09-14 | 110015 | 1 | EB | 1104 | 08:24 | Mechanical - pull-out | RT |
| 2026-09-14 | 110025 | 1 | EB | 1104 | 10:45 | Late pull-out, trip cut | JD |
| 2026-09-14 | 110035 | 1 | EB | 1104 | 13:15 | Late pull-out, trip cut | LM |
| 2026-09-14 | 511025 | 5 | SB | 5108 | 15:47 | Mechanical - road call | JD |
| 2026-09-14 | 211034 | 2 | WB | 2102 | 18:47 | Traffic collision | JD |
| 2026-09-15 | 110001 | 1 | EB | 1101 | 05:00 | Mechanical - pull-out | LM |
| 2026-09-15 | 410052 | 4 | NB | 4115 | 15:55 | Street closure / police activity | JD |
| 2026-09-16 | 511006 | 5 | SB | 5105 | 07:27 | Mechanical - pull-out | RT |
| 2026-09-16 | 110033 | 1 | EB | 1110 | 12:45 | Late pull-out, trip cut | JD |
| 2026-09-17 | 111006 | 1 | WB | 1108 | 06:43 | Street closure / police activity | LM |
| 2026-09-17 | 510028 | 5 | NB | 5109 | 16:40 | Street closure / police activity | RT |
| 2026-09-17 | 510035 | 5 | NB | 5109 | 19:00 | Street closure / police activity | LM |
| 2026-09-17 | 110075 | 1 | EB | 1108 | 24:00 | Street closure / police activity | RT |
| 2026-09-19 | 420035 | 4 | NB | 4205 | 15:45 | Mechanical - pull-out | RT |
| 2026-09-19 | 120029 | 1 | EB | 1206 | 16:00 | No operator available | JD |
| 2026-09-19 | 120035 | 1 | EB | 1206 | 18:00 | No operator available | LM |
| 2026-09-19 | 420044 | 4 | NB | 4205 | 18:00 | Mechanical - pull-out | RT |
| 2026-09-19 | 521020 | 5 | SB | 5203 | 19:17 | Street closure / police activity | RT |
| 2026-09-20 | 431014 | 4 | SB | 4307 | 11:22 | Late pull-out, trip cut | LM |
| 2026-09-20 | 130031 | 1 | EB | 1305 | 17:00 | No operator available | RT |
| 2026-09-20 | 430045 | 4 | NB | 4307 | 22:45 | Late pull-out, trip cut | LM |
| 2026-09-21 | 411016 | 4 | SB | 4101 | 08:02 | Traffic collision | RT |
| 2026-09-21 | 411020 | 4 | SB | 4103 | 08:42 | No operator available | RT |
| 2026-09-21 | 510035 | 5 | NB | 5109 | 19:00 | Street closure / police activity | JD |
| 2026-09-21 | 411072 | 4 | SB | 4118 | 19:32 | No operator available | JD |
| 2026-09-22 | 511004 | 5 | SB | 5106 | 06:47 | No operator available | RT |
| 2026-09-22 | 111007 | 1 | WB | 1102 | 06:55 | No operator available | JD |
| 2026-09-22 | 510007 | 5 | NB | 5106 | 07:40 | No operator available | JD |
| 2026-09-22 | 410035 | 4 | NB | 4104 | 12:05 | No operator available | JD |
| 2026-09-23 | 211025 | 2 | WB | 2107 | 15:47 | Mechanical - road call | LM |
| 2026-09-24 | 411064 | 4 | SB | 4119 | 18:02 | Late pull-out, trip cut | RT |
| 2026-09-24 | 111061 | 1 | WB | 1109 | 18:55 | Street closure / police activity | JD |
| 2026-09-25 | 411021 | 4 | SB | 4108 | 08:52 | Street closure / police activity | LM |

… (14 more rows in the original file)

## schedule\_trips\_2026-06-14.csv

[Open the file](inputs/schedule_trips_2026-06-14.csv) · CSV table, 40 KB

| trip\_id | service\_type | route | dir | block | sched\_start | sched\_end | rev\_hours |
|---|---|---|---|---|---|---|---|
| 110001 | WKD | 1 | EB | 1101 | 05:00 | 05:39 | 0.75 |
| 110002 | WKD | 1 | EB | 1103 | 05:30 | 06:09 | 0.75 |
| 110003 | WKD | 1 | EB | 1102 | 06:00 | 06:44 | 0.83 |
| 110004 | WKD | 1 | EB | 1105 | 06:12 | 06:56 | 0.83 |
| 110005 | WKD | 1 | EB | 1104 | 06:24 | 07:08 | 0.83 |
| 110006 | WKD | 1 | EB | 1107 | 06:36 | 07:20 | 0.83 |
| 110007 | WKD | 1 | EB | 1109 | 06:48 | 07:32 | 0.83 |
| 110008 | WKD | 1 | EB | 1101 | 07:00 | 07:49 | 0.92 |
| 110009 | WKD | 1 | EB | 1103 | 07:12 | 08:01 | 0.92 |
| 110010 | WKD | 1 | EB | 1106 | 07:24 | 08:13 | 0.92 |
| 110011 | WKD | 1 | EB | 1108 | 07:36 | 08:25 | 0.92 |
| 110012 | WKD | 1 | EB | 1102 | 07:48 | 08:37 | 0.92 |
| 110013 | WKD | 1 | EB | 1110 | 08:00 | 08:49 | 0.92 |
| 110014 | WKD | 1 | EB | 1105 | 08:12 | 09:01 | 0.92 |
| 110015 | WKD | 1 | EB | 1104 | 08:24 | 09:13 | 0.92 |
| 110016 | WKD | 1 | EB | 1107 | 08:36 | 09:25 | 0.92 |
| 110017 | WKD | 1 | EB | 1109 | 08:48 | 09:37 | 0.92 |
| 110018 | WKD | 1 | EB | 1101 | 09:00 | 09:49 | 0.92 |
| 110019 | WKD | 1 | EB | 1103 | 09:15 | 10:04 | 0.92 |
| 110020 | WKD | 1 | EB | 1106 | 09:30 | 10:14 | 0.83 |
| 110021 | WKD | 1 | EB | 1108 | 09:45 | 10:29 | 0.83 |
| 110022 | WKD | 1 | EB | 1102 | 10:00 | 10:44 | 0.83 |
| 110023 | WKD | 1 | EB | 1110 | 10:15 | 10:59 | 0.83 |
| 110024 | WKD | 1 | EB | 1105 | 10:30 | 11:14 | 0.83 |
| 110025 | WKD | 1 | EB | 1104 | 10:45 | 11:29 | 0.83 |
| 110026 | WKD | 1 | EB | 1107 | 11:00 | 11:44 | 0.83 |
| 110027 | WKD | 1 | EB | 1109 | 11:15 | 11:59 | 0.83 |
| 110028 | WKD | 1 | EB | 1101 | 11:30 | 12:14 | 0.83 |
| 110029 | WKD | 1 | EB | 1103 | 11:45 | 12:29 | 0.83 |
| 110030 | WKD | 1 | EB | 1106 | 12:00 | 12:44 | 0.83 |
| 110031 | WKD | 1 | EB | 1108 | 12:15 | 12:59 | 0.83 |
| 110032 | WKD | 1 | EB | 1102 | 12:30 | 13:14 | 0.83 |
| 110033 | WKD | 1 | EB | 1110 | 12:45 | 13:29 | 0.83 |
| 110034 | WKD | 1 | EB | 1105 | 13:00 | 13:44 | 0.83 |
| 110035 | WKD | 1 | EB | 1104 | 13:15 | 13:59 | 0.83 |
| 110036 | WKD | 1 | EB | 1107 | 13:30 | 14:14 | 0.83 |
| 110037 | WKD | 1 | EB | 1109 | 13:45 | 14:29 | 0.83 |
| 110038 | WKD | 1 | EB | 1101 | 14:00 | 14:44 | 0.83 |
| 110039 | WKD | 1 | EB | 1103 | 14:15 | 14:59 | 0.83 |
| 110040 | WKD | 1 | EB | 1106 | 14:30 | 15:14 | 0.83 |
| 110041 | WKD | 1 | EB | 1108 | 14:45 | 15:29 | 0.83 |
| 110042 | WKD | 1 | EB | 1102 | 15:00 | 15:44 | 0.83 |
| 110043 | WKD | 1 | EB | 1110 | 15:12 | 15:56 | 0.83 |
| 110044 | WKD | 1 | EB | 1105 | 15:24 | 16:08 | 0.83 |
| 110045 | WKD | 1 | EB | 1104 | 15:36 | 16:25 | 0.92 |
| 110046 | WKD | 1 | EB | 1107 | 15:48 | 16:37 | 0.92 |
| 110047 | WKD | 1 | EB | 1109 | 16:00 | 16:49 | 0.92 |
| 110048 | WKD | 1 | EB | 1101 | 16:12 | 17:01 | 0.92 |
| 110049 | WKD | 1 | EB | 1103 | 16:24 | 17:13 | 0.92 |
| 110050 | WKD | 1 | EB | 1106 | 16:36 | 17:25 | 0.92 |
| 110051 | WKD | 1 | EB | 1108 | 16:48 | 17:37 | 0.92 |
| 110052 | WKD | 1 | EB | 1102 | 17:00 | 17:49 | 0.92 |
| 110053 | WKD | 1 | EB | 1110 | 17:12 | 18:01 | 0.92 |
| 110054 | WKD | 1 | EB | 1105 | 17:24 | 18:13 | 0.92 |
| 110055 | WKD | 1 | EB | 1104 | 17:36 | 18:25 | 0.92 |
| 110056 | WKD | 1 | EB | 1107 | 17:48 | 18:37 | 0.92 |
| 110057 | WKD | 1 | EB | 1109 | 18:00 | 18:49 | 0.92 |
| 110058 | WKD | 1 | EB | 1101 | 18:12 | 19:01 | 0.92 |
| 110059 | WKD | 1 | EB | 1103 | 18:24 | 19:13 | 0.92 |

… (1,013 more rows in the original file)

## service\_calendar\_2026-09.csv

[Open the file](inputs/service_calendar_2026-09.csv) · CSV table, 1 KB

| service\_date | day | service\_type | note |
|---|---|---|---|
| 2026-09-01 | Tue | WKD |   |
| 2026-09-02 | Wed | WKD |   |
| 2026-09-03 | Thu | WKD |   |
| 2026-09-04 | Fri | WKD |   |
| 2026-09-05 | Sat | SAT |   |
| 2026-09-06 | Sun | SUN |   |
| 2026-09-07 | Mon | SUN | Labor Day - Sunday schedule |
| 2026-09-08 | Tue | WKD |   |
| 2026-09-09 | Wed | WKD |   |
| 2026-09-10 | Thu | WKD |   |
| 2026-09-11 | Fri | WKD |   |
| 2026-09-12 | Sat | SAT |   |
| 2026-09-13 | Sun | SUN |   |
| 2026-09-14 | Mon | WKD |   |
| 2026-09-15 | Tue | WKD |   |
| 2026-09-16 | Wed | WKD |   |
| 2026-09-17 | Thu | WKD |   |
| 2026-09-18 | Fri | WKD |   |
| 2026-09-19 | Sat | SAT |   |
| 2026-09-20 | Sun | SUN |   |
| 2026-09-21 | Mon | WKD |   |
| 2026-09-22 | Tue | WKD |   |
| 2026-09-23 | Wed | WKD |   |
| 2026-09-24 | Thu | WKD |   |
| 2026-09-25 | Fri | WKD |   |
| 2026-09-26 | Sat | SAT |   |
| 2026-09-27 | Sun | SUN |   |
| 2026-09-28 | Mon | WKD |   |
| 2026-09-29 | Tue | WKD |   |
| 2026-09-30 | Wed | WKD |   |

## stops\_by\_pattern.csv

[Open the file](inputs/stops_by_pattern.csv) · CSV table, 7 KB

| route | dir | stop\_seq | stop\_id | stop\_name | cum\_miles |
|---|---|---|---|---|---|
| 1 | EB | 1 | 2101 | Pacific &amp; Windward | 0.0 |
| 1 | EB | 2 | 2102 | Pacific &amp; Venice Way | 0.3 |
| 1 | EB | 3 | 2103 | Pacific &amp; Washington | 0.9 |
| 1 | EB | 4 | 2104 | Washington &amp; Via Marina | 1.2 |
| 1 | EB | 5 | 2105 | Washington &amp; Abbot Kinney | 1.6 |
| 1 | EB | 6 | 2106 | Washington &amp; Lincoln | 2.1 |
| 1 | EB | 7 | 2107 | Washington &amp; Glencoe | 2.5 |
| 1 | EB | 8 | 2108 | Washington &amp; Beethoven | 2.9 |
| 1 | EB | 9 | 2109 | Washington &amp; Wade | 3.2 |
| 1 | EB | 10 | 2110 | Washington &amp; Centinela | 3.6 |
| 1 | EB | 11 | 2111 | Washington &amp; Inglewood | 4.1 |
| 1 | EB | 12 | 2112 | Washington &amp; Berryman | 4.5 |
| 1 | EB | 13 | 2113 | Washington &amp; Sepulveda | 4.9 |
| 1 | EB | 14 | 2114 | Washington &amp; Elenda | 5.3 |
| 1 | EB | 15 | 2115 | Washington &amp; Overland | 5.8 |
| 1 | EB | 16 | 2116 | Washington &amp; Motor | 6.1 |
| 1 | EB | 17 | 2117 | Washington &amp; Madison | 6.5 |
| 1 | EB | 18 | 2118 | Washington &amp; Hughes | 6.8 |
| 1 | EB | 19 | 2119 | Washington &amp; Ince | 7.1 |
| 1 | EB | 20 | 3001 | Culver City Station | 7.5 |
| 1 | WB | 1 | 3002 | Culver City Station | 0.0 |
| 1 | WB | 2 | 2120 | Washington &amp; Ince | 0.4 |
| 1 | WB | 3 | 2121 | Washington &amp; Hughes | 0.7 |
| 1 | WB | 4 | 2122 | Washington &amp; Madison | 1.0 |
| 1 | WB | 5 | 2123 | Washington &amp; Motor | 1.4 |
| 1 | WB | 6 | 2124 | Washington &amp; Overland | 1.7 |
| 1 | WB | 7 | 2125 | Washington &amp; Elenda | 2.2 |
| 1 | WB | 8 | 2126 | Washington &amp; Sepulveda | 2.6 |
| 1 | WB | 9 | 2127 | Washington &amp; Berryman | 3.0 |
| 1 | WB | 10 | 2128 | Washington &amp; Inglewood | 3.4 |
| 1 | WB | 11 | 2129 | Washington &amp; Centinela | 3.9 |
| 1 | WB | 12 | 2130 | Washington &amp; Wade | 4.3 |
| 1 | WB | 13 | 2131 | Washington &amp; Beethoven | 4.6 |
| 1 | WB | 14 | 2132 | Washington &amp; Glencoe | 5.0 |
| 1 | WB | 15 | 2133 | Washington &amp; Lincoln | 5.4 |
| 1 | WB | 16 | 2134 | Washington &amp; Abbot Kinney | 5.9 |
| 1 | WB | 17 | 2135 | Washington &amp; Via Marina | 6.3 |
| 1 | WB | 18 | 2136 | Pacific &amp; Washington | 6.6 |
| 1 | WB | 19 | 2137 | Pacific &amp; Venice Way | 7.2 |
| 1 | WB | 20 | 2138 | Pacific &amp; Windward | 7.5 |
| 2 | EB | 1 | 2201 | Playa Vista &amp; Jefferson | 0.0 |
| 2 | EB | 2 | 2202 | Jefferson &amp; Lincoln | 0.4 |
| 2 | EB | 3 | 2203 | Jefferson &amp; McConnell | 0.9 |
| 2 | EB | 4 | 2204 | Jefferson &amp; Alla | 1.3 |
| 2 | EB | 5 | 2205 | Jefferson &amp; Centinela | 1.8 |
| 2 | EB | 6 | 2206 | Jefferson &amp; Grosvenor | 2.1 |
| 2 | EB | 7 | 2207 | Jefferson &amp; Inglewood | 2.4 |
| 2 | EB | 8 | 2208 | Jefferson &amp; Mesmer | 2.7 |
| 2 | EB | 9 | 2209 | Jefferson &amp; Slauson | 3.2 |
| 2 | EB | 10 | 2210 | Jefferson &amp; Sepulveda | 3.5 |
| 2 | EB | 11 | 2211 | Jefferson &amp; Machado | 4.0 |
| 2 | EB | 12 | 2212 | Jefferson &amp; Overland | 4.4 |
| 2 | EB | 13 | 2213 | Jefferson &amp; Duquesne | 5.1 |
| 2 | EB | 14 | 2214 | Jefferson &amp; Higuera | 5.7 |
| 2 | EB | 15 | 2215 | Jefferson &amp; National | 6.2 |
| 2 | EB | 16 | 2216 | Jefferson &amp; La Cienega | 6.7 |
| 2 | EB | 17 | 2217 | Jefferson &amp; Hauser | 7.4 |
| 2 | EB | 18 | 2218 | Expo/La Brea Station | 8.0 |
| 2 | WB | 1 | 2219 | Expo/La Brea Station | 0.0 |

… (127 more rows in the original file)
