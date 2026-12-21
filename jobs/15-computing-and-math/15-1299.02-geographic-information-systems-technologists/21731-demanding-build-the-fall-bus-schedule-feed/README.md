# Build the fall bus schedule feed

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21731

> **O\*NET task:** Create, analyze, report, convert, or transfer data, using specialized applications program software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert a bus company's fall timetables, stop survey and route lines into one standard trip-planner data file, with a one-page note to the managers affected. |
|:---|:---|
| Employer (invented) | Mogollon Stage Lines, Phoenix, AZ |
| To hand over | GTFS zip (mogollon\_gtfs\_F26-01.zip) and one-page Word note |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Thomas, Manager, GIS & Service Data  
> **Sent:** Monday, September 14, 2026 11:52 AM  
> **Subject:** FW: Fall feed
>
> Can you take this one start to finish? I'm in contract meetings with Christine until Thursday and won't see much email, so use your judgment and tell me afterward what you decided.
>
> Evelyn needs the new GTFS zip. Everything I have is in the folder: the feed that's live now, Miguel's trip tables, Selam's bulletin, Janice's stop list, our alignments, the route master and Evelyn's house rules. Nobody has started on it.
>
> By noon Friday the 18th please send me:
>
> 1. The GTFS zip, named per the house rules, ready to load.
> 2. A one-page Word note I can forward to Evelyn, Selam and Miguel as is. What's in the file, what you decided, and anything each of them has to act on and by when.
>
> If something needs an operations decision, don't make it for them. Put in the file what we can stand behind today and say so in the note.
>
> Sorry for the rush. Running to the next one.
>
> Astrid
>
> ---
>
> **From:** Evelyn Harvey, Director, Customer Information <evelyn.harvey@mogollonstagelines.com>  
> **To:** Astrid Thomas <astrid.thomas@mogollonstagelines.com>  
> **Cc:** Selam Yoshida; Miguel Simmons  
> **Sent:** Friday, September 11, 2026 4:37 PM  
> **Subject:** Fall feed
>
> Astrid,
>
> The aggregator has given us a slot at 5:00 AM Friday, September 25 to load the fall feed. If we miss it, the next one is October 16, which is no good with three new routes starting on the 5th. I need your file the Friday before so the web team can look it over.
>
> This one file should carry us through the end of the fall booking. The clinics at Window Rock and Tuba City are printing cards that send patients to the phone map apps instead of a paper timetable, so whatever the apps say is what people will show up for.
>
> All six routes, please, with the new ones drawn on the map like the old ones.
>
> Thank you,  
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F26\_trip\_tables.xlsx](inputs/F26_trip_tables.xlsx) · Excel workbook, 22 KB
- [Open\_data\_feed\_house\_rules\_v4.pdf](inputs/Open_data_feed_house_rules_v4.pdf) · PDF, 3 KB
- [Ops\_Bulletin\_26-31\_Fall\_booking.docx](inputs/Ops_Bulletin_26-31_Fall_booking.docx) · Word document, 38 KB
- [mogollon\_gtfs\_live\_S26-03.zip](inputs/mogollon_gtfs_live_S26-03.zip) · ZIP archive, 35 KB
- [route\_alignments\_F26.zip](inputs/route_alignments_F26.zip) · ZIP archive, 26 KB
- [route\_master\_F26.csv](inputs/route_master_F26.csv) · CSV table, 1 KB
- [stop\_inventory\_2026-09-04.xlsx](inputs/stop_inventory_2026-09-04.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fall\_feed\_F26-01\_note.docx](output/Fall_feed_F26-01_note.docx) · Word document, 38 KB
- [mogollon\_gtfs\_F26-01.zip](output/mogollon_gtfs_F26-01.zip) · ZIP archive, 155 KB

Fall\_feed\_F26-01\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fall_feed_F26-01_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Astrid,
>
> The GTFS zip and the one-page note for Evelyn, Selam and Miguel are done. The zip is built for the September 25 load, but run the MobilityData validator on it first. I didn't have that tool here, and any error means the aggregator refuses the file. My own checks found no errors, and every stop time matches Miguel's tables and the live feed. The note asks Evelyn's web team to run the validator by noon Wednesday the 23rd.
>
> **Selam needs to decide one thing by October 2.** Navajo Nation clocks go back on November 1, and Flagstaff's don't. Trips starting on the Navajo Nation then reach Flagstaff an hour later by the Flagstaff clock, until March 14. Three links stop working:
> - **402 to 106:** this is the one-seat ride to Phoenix promised to the clinics. 402 arrives 20 minutes after 106 leaves.
> - **408 to 401:** these share a coach, and 408 arrives 15 minutes after 401 is due out.
> - **406 to 112:** only 5 minutes are left to catch the last coach south, and the guarantee needs 10.
>
> I kept every trip at its posted time and removed those three links for the winter dates only. As blocked, 106 and 401 have no coach in time on those dates. A fix can go in the October 16 slot, if we send Evelyn the file on October 9. The note commits us to that date, so change it if it doesn't suit you.
>
> **What I decided**
> - The file also carries the current timetable through October 4, because loading it replaces the live feed.
> - Stop 3104 is now the Holbrook Travel Center. Hopi Drive has a temporary ID, 3104-HOPI, until October 4. Riders who saved Holbrook will see no departures under it from the load until October 5.
> - Payson's coordinates in Janice's list were in the wrong State Plane zone. I corrected them, and they match the live feed.
>
> **For you to pass on**
> - **Janice:** she isn't on the note. Please ask her to correct Payson and to assess wheelchair access at Moenkopi, Keams Canyon and St. Michaels. Those three show as "no information" for now.
> - **Evelyn:** if the clinic cards are close to printing, tell her about the one-seat ride before you forward the note.
>
> Files are in /work/output:
> - mogollon_gtfs_F26-01.zip
> - Fall_feed_F26-01_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every fall time matches the timetables with clock changes handled, and the official validator reports no errors. The one-page note can be forwarded as is, and it leaves the winter Flagstaff problem to operations.
- **Nothing** (counts). The file's times, dates, holidays, stops and route lines match the source documents. The one-page note can be forwarded as is. It leaves the winter clock-change problem to operations and gives each person a deadline.
- **Nothing**. The timetable file matches the source schedules, clock changes, holidays, stops and maps. The one-page note can be forwarded as is, and it leaves the winter connection problem to the operations manager. Evelyn's web team runs the final standard check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The feed is ready to load: times, dates, stops and maps match the source files, and the standard validator finds no errors. The one-page note clearly flags the three Flagstaff links that break on November 1. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It handles the Navajo, Hopi and Phoenix clocks correctly all season and spots three Flagstaff links that break on November 1. | It catches that the November clock change breaks three Flagstaff connections, files correct times for both periods, and leaves the decision to operations. | It handles the November Navajo Nation clock change correctly throughout the feed and flags the three broken Flagstaff links for operations to decide. |
| What holds it back | The required validator was not run, and the one-page note is dense, leaving that check to Evelyn's web team. | The required acceptance validator was not run, so that check falls to the web team, and the one-page note is dense. | The required industry validator was not run, so that check falls to the web team two days before loading. |
| Why this grade | The timetable file checks out on times, holidays, map lines and boarding limits. It catches the winter clock change most people would miss, leaves that decision to operations, and gives each person clear deadlines. | The file handles time zones, holidays, the moved stop and bad coordinates correctly. The note warns of broken winter connections, with owners and dates. Most professionals would miss at least one of these traps. | The file carries riders correctly through the timetable switch, holidays and clock changes, traps most professionals would partly miss. The one-page note tells each person what to do and leaves operations decisions to operations. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every F26 stop time from the trip tables on the Phoenix clock (Navajo stops on Denver time, Hopi stops on Phoenix time, winter shift for trips starting on the Navajo Nation): all 53 F26 trip records match. 602-DST is correctly filed on the prior service day.
- Compared the carried-over S26 stop times with the live feed: identical except for the disclosed change of Holbrook stop ID to 3104-HOPI.
- Expanded the calendars day by day from Oct 5, 2026 to Apr 4, 2027 and checked them against the days of operation and the bulletin's holiday table: no differing day, no duplicate trip, and one local departure time per trip all season.
- Ran MobilityData validator v6.0.0 and v7.1.0 on the zip: 0 errors, and 1 warning (trip\_coverage\_not\_active\_for\_next7\_days).
- Converted the stop inventory coordinates from State Plane: every stop is within 0.05 m. Payson was listed in the Central zone although Gila County is in the East zone, so the correction is right and matches the live feed. Names and wheelchair values match.
- Rebuilt all 16 F26 pattern shapes from the alignment segments: they follow the supplied lines within 0.2 ft, lengths agree in miles, and stop distances fall at the poles.
- Checked pickup and drop-off limits for the Phoenix area, Flagstaff on 601/602, Black Canyon City and Hotevilla: all match the bulletin.
- Checked transfers and blocks against the bulletin and the Blocks tab, including the November to March arrivals at Flagstaff: 402/106, 408/401 and 406/112 fail as stated, and the other guaranteed pairs still hold.
- Checked routes, colors, headsigns, directions, file list, file name and feed\_info against the house rules and route master: all correct.
- Read the Word note and its page image: one page, legible, and its dates, times and table figures agree with the files and the feed.

Inspector 2:

- Compared every F26 stop time (all trips, October and Nov 1-Mar 13 versions) with Miguel's trip tables after converting Navajo Nation clocks to the Phoenix clock: all match.
- Compared the S26 stop times and shapes with the live feed: identical apart from the disclosed change of 3104 to 3104-HOPI.
- Worked out which trips should run on each date from Oct 5, 2026 to Apr 4, 2027, including all Bulletin 26-31 holidays, both clock changes and 602's midnight departure: no date differs.
- Ran the MobilityData validator v6.0.0 and v7.1.0 for the Sept 25 load date: no errors, one warning (trip\_coverage\_not\_active\_for\_next7\_days).
- Reprojected every stop from the inventory's State Plane coordinates: all served stops match to within 0.1 m. Payson was in the Central zone instead of East, and the corrected position matches the live pole.
- Rebuilt all 16 F26 patterns from the alignment segments: shapes match to within 0.1 m, distances are in miles and always increase, and stop distances land within about 13 m of the poles.
- Checked pickup and drop-off limits (Phoenix area, Route 60 at Flagstaff, Black Canyon City, Hotevilla): correct.
- Checked headsigns, colors, directions, wheelchair values, blocks and guaranteed or through transfers against the house rules, route master and bulletin: correct.
- Recalculated the Flagstaff links for Nov 1-Mar 13 (402 to 106, 408 to 401, 406 to 112): the note's times are right, and the other guaranteed pairs still have at least 10 minutes.
- Checked the note's other times, dates and weekdays, its one-page length and its layout, and the claims in the message: all hold up.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Unzip the feed and open the .txt files in a spreadsheet. The public trip number is in trip\_short\_name in trips.txt. Look up that row's trip\_id in stop\_times.txt and its service\_id in calendar.txt and calendar\_dates.txt. Internal ids are the worker's choice. Any mix of calendar.txt and calendar\_dates.txt is fine if the active dates come out right.
   - The work **agrees**
2. CLOCKS. October version (5 to 31 Oct 2026 and 14 Mar to 4 Apr 2027) and winter version (1 Nov 2026 to 13 Mar 2027), first departure to last arrival, Phoenix clock:<br>402 04:30-09:05 / 05:30-10:05<br>404 09:45-14:20 / 10:45-15:20<br>406 14:00-18:35 / 15:00-19:35<br>408 05:30-07:00 / 06:30-08:00<br>411 15:45-16:45 / 16:45-17:45<br>501 06:00-07:55 / 07:00-08:55<br>502 05:00-06:55 / 06:00-07:55<br>503 12:45-14:40 / 13:45-15:40<br>504 09:00-10:55 / 10:00-11:55<br>505 16:30-18:25 / 17:30-19:25<br>506 16:00-17:55 / 17:00-18:55<br>602 23:10-29:10 on the day before / 00:10-06:10<br>One version all booking: 401 07:45-12:20, 403 13:15-17:50, 405 17:30-19:00, 410 06:20-07:20, 601 20:10-26:10, and every Route 10, 20 and 30 trip at its posted time. Trip 111 is 22:45-25:20. Times may be written with or without a leading zero.
   - The work **agrees**
3. 602 DATES. October version: service dates Sunday to Thursday from 4 Oct to 29 Oct without 11 Oct (19 runs), then 14 Mar to 1 Apr (15 runs). Winter version: Monday to Friday from 2 Nov to 12 Mar without 26 Nov, 27 Nov, 25 Dec and 1 Jan (91 runs). 125 runs in all.
   - The work **agrees**
4. TRIPS RUNNING PER SERVICE DATE. 25 Sep 23; 26 Sep 17; 27 Sep 20; 30 Sep 21; 4 Oct 21 (20 summer trips plus 602); 5 Oct 38; 10 Oct 25; 11 Oct 28; 12 Oct 30; 1 Nov 28; 2 Nov 38; 26 Nov 28; 27 Nov 31; 24 Dec 38; 25 Dec 0; 1 Jan 28; 13 Mar 25; 14 Mar 29; 4 Apr 28.
   - The work **agrees**
5. COACH WORKINGS. Minimum turn is 20 minutes. October gaps: 402 to 106 is 40 minutes, 408 to 401 is 45. Winter gaps: minus 20 and minus 15. All other blocks hold in both periods except 602/601, which overlap on the Phoenix service day in daylight time (601 runs 20:10-26:10 and the next night's 602 leaves at 23:10). It is fine for 106 and 401 to keep their block ids all booking if the winter 402 and 408 have different ones or none.
   - The work **agrees**
6. CONNECTIONS, minutes in October / winter: 202 to 103 50/50; 103 to 403 70/70; 401 to 503 25/85; 504 to 406 185/185; 404 to 305 85/25; 406 to 112 65/5. Only the last fails the 10-minute rule. Control's 20-minute hold covers late running and does not cure a schedule that gives 5 minutes. 402 to 106 is a stay-seated transfer (type 4) in the October version only. The shared block\_id alone is acceptable for c7.
   - The work **agrees**
7. FIXES THE NOTE MIGHT OFFER, for 1 Nov to 13 Mar: 106 leaves Flagstaff at 10:25 or later, 401 at 08:20 or later, and 112 at 19:45 or later; none of these breaks another connection or block if the change is small. Or 402 and 408 leave an hour earlier by the Navajo clock, which goes against the promise to the clinics. Or an extra coach and operator are placed at Flagstaff. Any sound option earns the credit. The timing that matters is a decision in time for the 16 October load or another slot before 1 November.
   - The work **does not give this**: Note leaves the fix to operations, as asked; its October 2 and October 16 timing fits.
8. ACCEPTABLE ALTERNATIVES. Shortening the summer service to start on 25 September, or keeping its original start date. Either Holbrook stop keeping id 3104. Navajo stops carrying stop\_timezone America/Denver (or America/Shiprock) is good practice but is not required, and it does not change the stop\_times. A worker who retimes 106, 401 or 112 in the file without approval has gone against the brief: give no more than half on c7 (for 106 or 401) or on c9 (for 112), even if the note says so.
   - The work **agrees**
9. STOPS. State Plane NAD 83: East zone (EPSG 2222) for Navajo and Apache counties, Central zone (EPSG 2223) for Coconino, Yavapai, Maricopa and Gila. Arizona's foot is the international foot. Using the US survey foot moves stops by about a metre, which is not marked down. Cordes Junction (1004) belongs in the file for the summer trips. Anthem Outlets, Joseph City and the two garages do not. Alignments are in UTM zone 12 North, metres (EPSG 26912).
   - The work **agrees**
10. PATTERN LENGTHS IN MILES. Route 10 134.4; Route 20 162.6; Route 30 89.3; Route 40 full 207.7, Flagstaff-Tuba City 75.2, Tuba City-Second Mesa 48.8; Route 50 80.5; Route 60 322.2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two clocks. The trip tables show posted local time. The Navajo Nation keeps daylight time; the rest of Arizona, including the Hopi Reservation that it surrounds, does not. GTFS stop\_times must all be on the agency's clock (America/Phoenix). The files never say which stops differ. The worker knows it, uses the landholder column in the stop inventory, and can confirm it because posted times jump an hour between Tuba City and Moenkopi. Navajo stops are Tuba City, Ganado, St. Michaels, Window Rock, Chinle Hospital, Chinle and Many Farms.
- The clocks change during the booking. Bulletin section 2 fixes each trip's departure by the clock at its first stop for the whole booking. Put together with the end of daylight time on 1 Nov 2026 and its return on 14 Mar 2027, this means only trips starting on the Navajo Nation move on the Phoenix clock. The trip tables show the opening week only. A professional splits those 12 trips into two versions and leaves the others alone.
- The 12:10 AM trip. 602 leaves Window Rock at 12:10 AM Navajo time, Monday to Friday. In daylight time that is 11:10 PM the day before in Phoenix, so its service days, first run, last run and the 12 October holiday all move back a day. In winter they do not.
- Coach workings that stop working. Once the winter versions exist, the blocks tab no longer holds: 402 reaches Flagstaff after 106 has left, 408 reaches it after 401 has left, and 406 is 5 minutes ahead of the last coach south. In daylight time, 601 and 602 also overlap within one Phoenix service day. The feed validator refuses overlapping blocks. A professional breaks the links only where they fail, does not retime trips, and passes the decision to operations.
- One file that replaces everything ten days early. The email gives a load date of 25 September, the house rules say a new file replaces the old one outright, and fall starts on 5 October. A fall-only file would blank the trip planners for ten days. The summer trips must be carried over and cut off at 4 October, although the live file runs to 31 December. Trip numbers and service names repeat between bookings, so the internal ids must be made distinct.
- One stop number, two places. Holbrook stop 3104 moves 2 km on 5 October and the stop list gives only the new position. Because the merged file covers both bookings, and the house rules say stop ids do not change, one id cannot serve both. A professional adds a second stop and keeps 3104 as the sign number on each.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Summer service still runs in the new file from 25 September to 4 October, then stops. | The file holds the old Route 10, 20 and 30 trips at their old times (for example 101 leaving Phoenix 06:15) active every day from 25 Sep through Sun 4 Oct 2026, and none of them active from 5 Oct on. Expected old trips per day: 21 on Mon-Thu, 23 on Fri, 17 on Sat, 20 on Sun. Their end date must be cut back from the 20261231 in the live file. |
| c2 | 7 | Opening-period Route 40 times are all on the Phoenix clock, including the Hopi stops. | agency\_timezone stays America/Phoenix. The October version of 402 reads Window Rock 04:30, Ganado 05:05, Keams Canyon 05:50/06:00, Moenkopi 07:20, Tuba City 07:25/07:35, Flagstaff 09:05. Trip 401 reads Flagstaff 07:45, Tuba City 09:15/09:25, Moenkopi 09:30, Ganado 11:45, Window Rock 12:20. |
| c3 | 12 | Exactly the 12 trips starting on the Navajo Nation have a separate winter version, one hour later. | Trips 402, 404, 406, 408, 411, 501, 502, 503, 504, 505, 506 and 602 each have a winter version in which every stop is 60 minutes later on the Phoenix clock. Examples: 402 leaves Window Rock 05:30 and reaches Flagstaff 10:05; 408 leaves Tuba City 06:30; 501 leaves Window Rock 07:00; 411 leaves Tuba City 16:45. Trips 401, 403, 405, 410 and 601 and all of Routes 10, 20 and 30 keep one set of times all booking. |
| c4 | 5 | The winter version applies from 1 November 2026 to 13 March 2027 only. | For daily trips such as 402: October times through Sat 31 Oct 2026, winter times Sun 1 Nov 2026 through Sat 13 Mar 2027, then October times again from Sun 14 Mar to 4 Apr 2027. Never both versions, or neither, on one day. |
| c5 | 10 | Trip 602's 12:10 AM Navajo departure is filed on the previous Phoenix day while daylight time applies. | In the October and March-April periods, 602 leaves Window Rock at 23:10:00 on service days Sunday to Thursday, with later stops past 24:00 (Holbrook 24:40/24:45, Flagstaff 26:20/26:30, Sky Harbor 29:10). In winter it leaves at 00:10:00 on Monday to Friday and reaches Sky Harbor at 06:10. |
| c6 | 5 | Trip 602's first, last and holiday dates follow the shifted day. | 602 first runs on service date Sun 4 Oct 2026 (23:10). It is cancelled on service date Sun 11 Oct, not Mon 12 Oct, because the Monday 12 Oct departure is the one dropped. The last one is service date Thu 1 Apr 2027; nothing on Sun 4 Apr 2027. The first run after the March change is service date Sun 14 Mar. |
| c7 | 10 | No coach is shown working two trips at once on any day. | Three pairs are separated. (1) The winter 402 (arrives 10:05) does not share a block\_id with 106 (leaves 09:45) and has no stay-seated transfer to it. (2) The winter 408 (arrives 08:00) does not share a block with 401 (leaves 07:45). (3) 601 and the 23:10 version of 602 do not share a block. The October 402 to 106 link is kept as a through coach. |
| c8 | 4 | Boarding limits on the new routes are coded correctly in stop\_times. | 601: pick-up only (drop\_off\_type 1) at Sky Harbor, Phoenix, Deer Valley and Flagstaff. 602: set-down only (pickup\_type 1) at Flagstaff, Deer Valley, Phoenix and Sky Harbor. Hotevilla: 3 in both fields. Black Canyon City: pickup\_type 2, drop\_off\_type 3. |
| c9 | 6 | The 406 to 112 connection is guaranteed in the October period but not in winter. | transfers.txt has a timed transfer (type 1) from the October 406 (arrives Flagstaff 18:35) to 112 (leaves 19:40), and none from the winter 406 (arrives 19:35, only 5 minutes, under the 10-minute rule). 404 to 305 (25 minutes in winter) and 401 to 503 (85 minutes in winter) stay guaranteed in both periods. |
| c10 | 8 | Both Holbrook locations are in the file, each used by the right trips. | stops.txt has two Holbrook stops with different stop\_id values: Hopi Drive at about 34.9018, -110.1662, used by the summer trips, and the Travel Center at about 34.9164, -110.1529, used by fall Route 30 and 60 trips. Either may keep id 3104. Both carry 3104 as stop\_code. All other continuing stops keep their old ids. |
| c11 | 6 | New stops plot in the right place after conversion from two State Plane zones. | Within about 10 m (0.0001 degree): Tuba City 36.1351, -111.2399; Moenkopi 36.1102, -111.2205; Second Mesa 35.7973, -110.5048; Window Rock 35.6711, -109.0520; Many Farms 36.3529, -109.6182; Sky Harbor 33.4481, -111.9885. Navajo and Apache County stops use the East zone, the rest Central. |
| c12 | 6 | Route 40 and 50 lines and stop distances follow the out-and-back roads in the right order. | shape\_dist\_traveled, in miles, within 1 percent. Northbound 50: Chinle Hospital 63.4, Chinle 64.6, Many Farms 80.5. Southbound 50: Chinle 15.8, Chinle Hospital 17.1, Window Rock 80.5. Eastbound 40: Tuba City 75.2, Moenkopi 77.2, Window Rock 207.7. The line goes into and back out of Chinle and Tuba City. |
| c13 | 5 | Fall trips running on holidays match the two divisions' separate rules. | Fall trips by service date: 12 Oct = 30; 26 Nov = 28 (111, 205 and 206 added; 104, 109, 303, 304 off); 27 Nov = 31 (104, 109, 303, 304 run; 404, 405, 410, 411, 501, 504, 505, 601, 602 off); 25 Dec = 0; 1 Jan = 28. An ordinary Monday in November = 38. Ignore a difference of one caused by 602, which is marked in c5 and c6. |
| c14 | 8 | The note tells managers what fails on 1 November, what to decide, and by when. | It names all three winter failures with times: 402 in at 10:05 against 106 out at 09:45; 408 in at 08:00 against 401 out at 07:45, with no spare coach at Flagstaff; 406 in at 19:35 with 5 minutes to 112, the last coach south. It asks Selam or Miguel for a decision, offers a workable fix, and gives a date that leaves time to reload before 1 Nov (the 16 Oct slot is the known one). It warns Evelyn that the one-seat ride printed for clinics stops in winter. |

Fatal mistakes:

- Posted times at Navajo Nation stops are copied in unconverted, so riders at Window Rock and Tuba City are told a time one hour late and miss the coach.
- The zip is not a readable GTFS feed: a core file (stops, routes, trips, stop\_times or calendar/calendar\_dates) is missing, or trips point to stops or service days that do not exist.
- One or more of the three new routes is left out.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
