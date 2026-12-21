# Locate sixteen tower jobs and route the truck

[All jobs](../../../README.md) › [Repair](../../README.md) › [Radio, Cellular, and Tower Equipment Installers and Repairers](../README.md) › demanding assignment for O\*NET task 19413

> **O\*NET task:** Locate tower sites where work is to be performed, using mapping software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which tower, gate and road each of 16 radio work orders belongs to, then map and schedule one truck's four-day week. |
|:---|:---|
| Employer (invented) | Lower Prairie Water Authority, Houston, TX |
| To hand over | KMZ map file, Excel location schedule, PDF crew book and one-page Word note |
| Time a person needs from scratch | **32 hours** (three estimates: 27, 32, 36) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 43 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel White <rwhite@lowerprairiewater.org>  
> **To:** Radio Shop  
> **Sent:** Tuesday, July 14, 2026 7:52 AM  
> **Subject:** FW: Tower truck, week of the 20th
>
> This one's yours. Ingrid and Jacob roll Monday at 06:00 and they need to know exactly which tower, which gate and which road, for all 16 work orders. Everything we hold on where these sites are is attached. Work from that. There's no imagery subscription this month and nobody in the field to ask.
>
> By noon Thursday I need:
>
> 1. **KMZ** for the truck tablets. A tower pin and a gate pin for every stop, and each day's drive drawn along the roads. Decimal degrees, WGS84.
> 2. **Excel location schedule**, one row per work order. Tower lat/long to six places, gate lat/long, FCC registration number if the tower has one, how you located it, and how sure you are. Then day and stop order.
> 3. **PDF crew book** for the cab, letter size. A run sheet for each day with times, an overview map, and one page per stop with a map they can drive from. They'll be reading it at 6 in the morning in a moving truck.
> 4. **One-page note to Gary** (Word). What gets done, what doesn't, and what he or anyone else has to do before or after the crew goes.
>
> The planning rules are on the second tab of the jobs workbook. If the week won't hold it all, you pick what moves and say why.
>
> Rachel White  
> Telemetry & Radio Supervisor  
> Lower Prairie Water Authority, Houston
>
> ---
>
> **From:** Gary Freeman <gfreeman@lowerprairiewater.org>  
> **To:** Rachel White <rwhite@lowerprairiewater.org>  
> **Sent:** Monday, July 13, 2026 5:31 PM  
> **Subject:** Tower truck, week of the 20th
>
> Rachel,
>
> You have Unit 214 Monday through Thursday. It goes to Dallas for its boom inspection Friday and I can't move that.
>
> Last July we paid two climbers to sit at the wrong gate for half a day. I don't want a repeat. If we don't know where a tower is, I'd rather hear it from you this week than from Ingrid on the radio.
>
> Send me a page on what we're getting for the four days.
>
> Gary Freeman  
> Operations Director

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_map\_layers\_for\_the\_July\_tower\_week.eml](inputs/RE_map_layers_for_the_July_tower_week.eml) · email, 2 KB
- [access\_sheets\_2026-07-09.docx](inputs/access_sheets_2026-07-09.docx) · Word document, 38 KB
- [asr\_extract\_2026-06-30.csv](inputs/asr_extract_2026-06-30.csv) · CSV table, 22 KB
- [bridge\_postings.csv](inputs/bridge_postings.csv) · CSV table, 5 KB
- [pickup\_tracks.gpx](inputs/pickup_tracks.gpx) · GPX file, 35 KB
- [roads.geojson](inputs/roads.geojson) · map data, 100 KB
- [tall\_structures\_lidar.geojson](inputs/tall_structures_lidar.geojson) · map data, 53 KB
- [tower\_jobs\_2026-07.xlsx](inputs/tower_jobs_2026-07.xlsx) · Excel workbook, 8 KB
- [tower\_site\_file\_scan.pdf](inputs/tower_site_file_scan.pdf) · PDF, 672 KB · marked "simulated" for this repository
- [unit\_214\_data\_sheet.pdf](inputs/unit_214_data_sheet.pdf) · PDF, 2 KB
- [water\_rail\_places.geojson](inputs/water_rail_places.geojson) · map data, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Crew\_Book\_Unit214\_Jul20-23.pdf](output/Crew_Book_Unit214_Jul20-23.pdf) · PDF, 4.6 MB
- [Location\_Schedule\_Jul20-23.xlsx](output/Location_Schedule_Jul20-23.xlsx) · Excel workbook, 20 KB
- [Note\_to\_Gary\_Tower\_Week.docx](output/Note_to_Gary_Tower_Week.docx) · Word document, 38 KB
- [Tower\_Week\_Jul20-23.kmz](output/Tower_Week_Jul20-23.kmz) · KMZ file, 48 KB

Crew\_Book\_Unit214\_Jul20-23.pdf (the first 4 of 18 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Crew_Book_Unit214_Jul20-23.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Crew_Book_Unit214_Jul20-23.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Crew_Book_Unit214_Jul20-23.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Crew_Book_Unit214_Jul20-23.pdf, page 4" width="300"></a>

Note\_to\_Gary\_Tower\_Week.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="Note_to_Gary_Tower_Week.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The KMZ, location schedule, crew book and note to Gary are ready. The week holds 14 of the 16 work orders, in 13 stops. All five P1 links are done by noon Wednesday and all five P2 jobs get done. Every day is back by 16:39. The note to Gary is written from you, dated Thursday.
>
> **Two move to August, both P3**
> - **Hungerford (26-0704):** I can't tell you which tower is ours. Two towers of the same type and height sit 0.9 mile apart off CR 148, and nothing in the file separates them. The crew passes both gates Thursday, so I asked them to look for our lock from the road and not go in. Strike that if you don't want it.
> - **Altair (26-0712):** I found the tower, but it needs 4 hours and doesn't fit. When it goes, the truck must come in from SH 71. The CR 101 underpass is 12'-6" and the truck is 12'-10".
>
> **Where our records would have sent them wrong**
> - **Nada:** the tower and gate moved in 2022. Our access sheet still shows the old gate.
> - **Wallis:** the tank is 1.1 miles south of City Hall. A different tank stands near City Hall.
> - **Frydek and Lissie:** the coordinates on file, used as written, land on other companies' towers.
> - **Orchard:** our own FCC registration is 1.15 miles off and needs correcting.
> - **Kendleton:** the usual way in crosses a bridge posted below our axle weight. I routed them up from Hungerford.
> - **Lissie and Bernard Prairie:** these are one tower, so they are one stop.
>
> **Needed before Monday**
> 1. **Nada:** get the landlord's key, and have them confirm the gate. I measured that pin from the lease wording, and it could be off a few hundred feet.
> 2. **Wallis:** the City has to be at the south tank at 07:00 Wednesday. That time is my assumption, and 07:50 is the latest that works.
> 3. **Eagle Lake:** ask Canal Dispatch whether the levee road will carry 31,600 lb. Only pickups are on record using it.
> 4. **Lissie:** give Gulf Relay the day and time (Wednesday, about 09:00), and get the combination.
> 5. **Glen Flora:** the operator has to open at 07:00 Tuesday. No other day meets the P1 deadline.
>
> **Gate certainty:** every scheduled tower is rated high. The gates at Nada, Garwood, Wallis and Lissie are rated medium, with reasons in the schedule.
>
> **Drive times:** these use the planning speeds, with no allowance for traffic.
>
> The workbook also has a day plan and a list of records to fix. I checked the KMZ's contents but haven't opened it on a truck tablet, so load it on one before Monday.
>
> Files are in output/:
> - Tower_Week_Jul20-23.kmz
> - Location_Schedule_Jul20-23.xlsx
> - Crew_Book_Unit214_Jul20-23.pdf
> - Note_to_Gary_Tower_Week.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The towers, routes and timings are sound and the crew book is clear. But one fallback would miss an urgent deadline, Gary is told more certainty than exists, and two gate maps contradict the directions.
  - Rewrite Tuesday's Glen Flora fallback so the crew waits until about 09:45 and drops Frydek to another day, because leaving at 07:30 misses the urgent deadline. (15 minutes)
  - Correct the note to Gary: say the gates at Nada, Garwood, Wallis and Lissie are less certain, and that Nada's could be a few hundred feet off. (8 minutes)
  - Fix the close-up maps for Beasley and Garwood so the driveway sits on the same side of the road as the written directions. (20 minutes)
- **50 minutes** (counts). The towers, routes, times and choice of postponed jobs are sound. But one backup instruction could miss an urgent deadline, the director is told gates are certain when four are not, and two maps contradict their directions.
  - Rewrite Tuesday's fallback so the crew waits at Glen Flora until about 09:45, then does San Felipe, with the less urgent Frydek job moved to Thursday. (20 minutes)
  - Correct the note's claim that every gate is known: tell Gary four gates are less certain, and Nada's could be a few hundred feet off. (10 minutes)
  - Redraw or clearly label the Beasley and Garwood close-up maps so the driveway sits on the same side of the road as the written directions. (20 minutes)
- **50 minutes**. The towers, routes and timetable are sound and carefully worked out. But one fallback instruction could miss an urgent deadline, Gary is told more than is known about the gates, and two maps contradict their directions.
  - Rewrite Tuesday's fallback so the crew waits at Glen Flora, an urgent job with no other day before its deadline, until about 09:45, and moves Frydek instead. (20 minutes)
  - Correct the note telling Gary every gate is known: name the four less certain gates, especially Nada's, which could be a few hundred feet off. (10 minutes)
  - Fix the Beasley and Garwood close-up maps, which show the driveway on the wrong side of the road, or mark the correct side on them clearly. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Tuesday's run sheet tells the crew to leave Glen Flora if it is not open by 07:30. It is an urgent link and only Tuesday meets its deadline. They could start as late as 09:45 and move the less urgent Frydek job instead. *(reasoning or advice)*
2. The note tells Gary "we know which tower and which gate for every stop." The schedule rates four gates only medium, and Nada's could be a few hundred feet off. Gary had asked to hear about such doubts now. *(fact or figure)*
3. The close-up maps for Beasley and Garwood draw the driveway on the opposite side of the road from the written directions. The text is right, but the crew sees a map that contradicts it, at Beasley straight off a highway. *(layout or craft)*

Slips that would do no harm:

1. The schedule and crew book say both possible Hungerford towers sit on caliche (crushed-rock) drives. The records describe only one such drive, the Authority's own, and give no surface for either candidate. *(fact or figure)*

The verdict: The tower positions, truck-safe routes and four-day timetable all check out, and the crew book is clear. But it tells the crew to give up too early on an urgent site, overstates gate certainty to Gary, and has two close-up maps that contradict their directions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It corrects nearly every bad location record, refuses to guess at Hungerford, and gives the crew a workable, truck-safe four-day route. | It untangles bad coordinates, old datums and a moved tower to pin every scheduled tower correctly, and refuses to guess at Hungerford. | It finds the right tower behind nearly every bad record, and refuses to guess at Hungerford, where the files cannot settle it. |
| What holds it back | Tuesday's fallback abandons the urgent Glen Flora job too early, and Gary's note overstates how certain the gates are. | It tells Gary every gate is known when four are rated medium, and tells the crew to abandon urgent Glen Flora too early. | The note tells Gary every gate is known, though four are rated medium and Nada's pin could be a few hundred feet off. |
| Why this grade | It finds the right towers behind many faulty records, avoids bridges the truck cannot use, and fits 14 of 16 jobs. Most professionals would miss several traps. Its faults are quick to fix before Monday. | Most crews' planners would miss at least one wrong tower, weak bridge or moved gate hidden in these records. This catches them and gives a drivable book. Its overconfident line to Gary and two misleading sketches are quickly fixed. | It untangles old coordinates, a moved tower and weak bridges, then delivers a workable four-day plan with clear cab pages. The overconfident gate claim, early Glen Flora cutoff and two misleading close-up maps need quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted all the tower locations again (UTM zone, NAD27, surface-to-grid, varas, degrees-minutes-seconds, path azimuth): every scheduled tower pin holds within about 20 ft
- Checked every tower against the FCC extract and LiDAR: registration numbers, owners, heights and look-alike neighbours are right; Hungerford really is ambiguous
- Rebuilt the road network with the 12'-10", 31,600 lb gross and 19,740 lb axle limits: all legs match on miles and minutes, and no route uses a restricted bridge
- Re-ran the four-day schedule with windows, lunch and setup: day-end times of 16:36 to 16:39 are right
- Searched all day and stop combinations: all 15 locatable work orders cannot fit; keeping Altair and dropping a small P3 leaves under 15 min slack, as the note says
- Checked the wet-levee swap (home 17:16 and 16:11) and the 07:50 Wallis limit: both hold
- Tested the Glen Flora 07:30 fallback against the access window and day slack: it gives up a P1 far too early
- Computed every turn direction from the road geometry: the text turns are right, but the Garwood and Beasley drives are drawn on the opposite side of the road from the text
- Opened the KMZ: tower and gate pins for all 13 stops, four day routes along the roads, coordinates match the schedule
- Viewed all 18 crew book pages, the note and the schedule: readable; the note is one page
- Compared the note to Gary with the schedule's confidence ratings: the gate claim is overstated

Inspector 2:

- Re-derived all tower positions from source papers (plat surface-to-grid, NAD27 license and drawing, UTM zone 14, vara calls, DMS survey, path bearing) against LiDAR and FCC: all 15 located work orders correct to within about 20 ft
- Hungerford: two towers (187 and 189 ft), 0.86 mi apart, nothing in the inputs separates them: leaving it unscheduled is right
- Rebuilt the road network with closed, low and overweight crossings removed: every leg's route, miles and minutes match within rounding
- Checked KMZ: pins match the schedule, day lines follow the road layer, no blocked segment used, only the Nada new road is off-network (disclosed)
- Brute-forced all day assignments: all 14 located stops do not fit; keeping Altair leaves at most about 14 min slack, dropping it leaves about 50, as stated
- Checked access windows, P1 deadline, 30 min lunch, 17:30 return and the wet-levee, Garwood and late-City fallback times: all hold
- Checked left/right turns against road geometry: text directions are correct
- Viewed all 18 crew book pages, the note and the workbook: legible; gate-to-tower maps on pages 3 and 15 conflict with the text
- Checked the note to Gary against the schedule's gate confidence ratings: they do not agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOWER AND GATE POSITIONS (decimal degrees, NAD83 = WGS84 for this purpose). Tower | gate | FCC number | stop route.<br>R-01 Brookshire: 29.80214, -95.94081 | 29.80177, -95.94796, FM 359 1.7 mi N of IH 10 | 1041877.<br>R-02 San Felipe: 29.79047, -96.09412 | 29.79131, -96.10022, FM 1458 1.4 mi N of IH 10 | 1042210. The UTM (780914 E, 3299109 N) is zone 14, not 15 as labeled. Zone 15 plots near longitude -90.1. The FCC record agrees with zone 14.<br>R-03 Frydek: 29.70318, -96.09187 | 29.70438, -96.09408, FM 1458 4.7 mi S of IH 10 | none. Grid N 13,814,697.06, E 2,891,609.08.<br>R-04 and R-05 Lissie / Bernard Prairie: 29.56050, -96.20136 | 29.56046, -96.19413, CR 388 0.9 mi N of US 90A | 1019364. NAD27 to NAD83 here is about +0.84 sec latitude and 0.93 sec further west.<br>R-06 Eagle Lake: 29.61145, -96.30900 | 29.60600, -96.35019, FM 102 1.5 mi N of US 90A, then 2.6 mi on the north levee road | none. From control point 303 (N 13,778,790.21, E 2,821,835.20): N 3 W 822.2 ft, N 87 E 1,677.8 ft.<br>R-07 Garwood: 29.44789, -96.38661 | 29.44755, -96.39050, CR 210 0.3 mi E of SH 71 | 1042215. The inverse lines on the printout only work if the figures are read as degrees, minutes, seconds.<br>R-08 Nada: 29.40981, -96.40412 | about 29.4046, -96.4062, CR 405 1.2 mi W of SH 71, then 0.4 mi N on an unmapped shell road | 1321745. Accept any gate point within 0.1 mi. Old tower: 29.40566, -96.40082, FCC 1058126, dismantled 04/19/2022.<br>R-09 Wallis: 29.62342, -96.06207 (south tank) | 29.62331, -96.06373, SH 60 | none.<br>R-10 Orchard: 29.58675, -95.97739 | 29.58548, -95.97040, CR 254 1.3 mi S of SH 36 | 1238815, whose filed latitude 29-34-12.3 should be 29-35-12.3. The owner corrects it on FCC Form 854. A change of one second or more also needs FAA notice.<br>R-11 Kendleton: 29.47045, -96.03015 | 29.46714, -96.03611, CR 148 6.2 mi from US 59 at Hungerford | 1216092. The tower is on the west bank of the San Bernard River, in Wharton County, not Fort Bend as listed.<br>R-12 Hungerford, unsettled: A 29.42126, -96.08793, gate 29.41796, -96.08204 (CR 148, 1.6 mi from US 59). B 29.41142, -96.07916, gate 29.41020, -96.07585 (CR 148, 0.9 mi from US 59). | none. Either may be checked first. They are a few minutes apart.<br>R-13 Sealy South: 29.72363, -96.15423 | 29.72344, -96.14310, SH 36 2.9 to 3.0 mi S of IH 10 | none. FCC 1274559 is the carrier monopole about 100 ft north.<br>R-14 Altair: 29.55452, -96.40874 (29.5545, -96.4087 accepted) | 29.55648, -96.41645, CR 101 1.7 mi from SH 71 | none.<br>R-15 Glen Flora: 29.35214, -96.20186 | 29.35355, -96.19774, FM 102 0.5 mi N of Glen Flora | 1207533.<br>R-16 Beasley: 29.48871, -95.92914 | 29.49057, -95.92555, US 59 0.6 mi W of FM 360 | none. The 1974 plane coordinates are NAD27 Texas South Central zone, recognizable from the Y value near 600,000.<br>Towers of 200 ft or less away from airports normally need no FCC registration, so 'none' is the correct entry for R-03, R-06, R-09, R-12, R-13, R-14 and R-16.
   - The work **agrees**
2. WEEK. Work plus 1.0 hr set-up for all 15 structures is 36.0 hr. With driving that does not fit four days. An exhaustive search of all stop orders, at road-layer speeds capped at 65 mph and 10 mph on drives, shows every P1 and P2 job fits only if R-14 moves or at least two other P3 jobs move. R-14 is therefore the best single choice: P3, and the longest job at 3.0 hr plus set-up. Treating R-04 and R-05 as two stops forces a second job out.<br>One working plan, with arrival and departure times. Lunch of 30 min is included in the return time and will push later arrivals back by that much once taken.<br>Mon 07/20: R-06 7:04-9:34, R-07 10:10-12:25, R-08 12:34-15:04, yard 16:46. About 148 mi.<br>Tue 07/21: R-15 6:59-9:15, R-04/05 9:48-12:48, R-10 13:13-15:43, yard 16:57. About 149 mi.<br>Wed 07/22: R-09 6:33-8:18, R-03 8:30-11:00, R-02 11:10-14:10, R-01 14:27-16:12, yard 17:04. About 82 mi.<br>Thu 07/23: R-13 6:35-8:20, R-11 8:53-11:23, R-12 11:36-13:36, R-16 13:53-15:38, yard 16:46. About 118 mi.<br>There are more than 1,700 ways to split the stops across the days that also work. Accept any that meets the rules in c11.<br>Useful drive checks for the truck: Beasley gate to Kendleton gate is 17.4 mi and about 21 min by US 59 and CR 148 (8.3 mi if CR 231 is wrongly used). Nada gate to Glen Flora gate is 21.6 mi and about 27 min by CR 210 (14.5 mi if closed CR 412 is wrongly used). Eagle Lake gate to Altair gate is 12.4 mi by SH 71 (7.2 mi if the underpass is wrongly used).
   - The work **differs, and the work is right**: Altair moves as expected; unidentified Hungerford is also held back, a defensible choice. Times, windows and deadlines check out.
3. NOTE TO GARY should cover: 15 of 16 work orders planned; R-14 to August with the reason; R-12 not confirmed and who can settle it before Monday; the FCC correction for 1238815. Good notes also ask for the site database, the Kendleton directions and the Nada access sheet to be corrected.
   - The work **differs, and the work is right**: Says 14 of 16 because Hungerford is held too; reasons, owner search and Orchard FCC correction are all covered.

</details>

<details>
<summary>Complications built into the files</summary>

- R-04 and R-05 (jobs list, site file sheet 4, FCC extract, LiDAR). The 1984 license gives whole-second NAD27 coordinates with no datum label. Plotted as NAD83 they land within 10 ft of another owner's 300 ft tower, built in 1996. Shifting the datum moves the point about 85 ft north and 82 ft west, onto the 280 ft Gulf Relay tower, which is also R-05's tower under a later name. A professional knows licenses of that age are NAD27, checks height, owner and build date, and combines the stop. That saves the hour that makes the week fit.
- R-03 (site file sheet 3). The plat shows surface coordinates with an adjustment factor of 1.00013. Used as grid they fall about 1,835 ft north-northeast of our tower and 105 ft from a carrier's monopole of similar height. A professional divides by the factor. The 676 ft access easement on the plat also fits only our tower.
- R-06 (site file sheets 5 and 6). The lease gives distances in 'vrs.', Texas varas, from a corner whose modern coordinates are on another sheet. Read as feet, the point lands at a 119 ft silo. The drive in is from FM 102, not the FM 3013 address, because the main canal lies between FM 3013 and the tower.
- R-08 against R-10 (FCC extract, LiDAR, site file sheet 8, GPX track, access sheet). At Nada the LiDAR shows the old tower and not the new one, because it was flown in 2020 and the new tower went up in 2022, so the FCC record and the lease amendment win. At Orchard the FCC record is wrong by exactly one minute of latitude and the LiDAR, track and access sheet win. No single source can be trusted throughout.
- R-09 (site file sheet 9, LiDAR). The address is City Hall, beside the north tank. The path sheet puts our tank 11.67 mi from San Felipe, which is the south tank. It can only be used once San Felipe's UTM, labeled zone 15 but really zone 14, is resolved.
- R-11, R-14, truck and week (bridge list, unit sheet, access sheets, pickup track). The written directions were driven in a pickup. The tower truck passes CR 231's gross posting but not its axle posting, and is 4 inches too tall for the CR 101 underpass. The week holds everything except one job, and R-14 is the only single P3 job whose removal makes it fit.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | R-04 Lissie Relay and R-05 Bernard Prairie Master are placed on the same 280 ft tower as one stop. | Both rows give the Gulf Relay tower, FCC 1019364, at about 29.56050, -96.20136 (within 50 ft), and both work orders are one stop. The work says the 1984 license position is on the old NAD27 datum, or otherwise shows why the 300 ft tower 120 ft to the southeast (FCC 1022908, about 29.56027, -96.20110) is not ours. |
| c2 | 8 | R-03 Frydek is placed at the authority's own monopole, with the plat's surface coordinates converted to grid. | Tower at about 29.70318, -96.09187 (within 100 ft), gate at about 29.70438, -96.09408 on FM 1458, no FCC number. The plat coordinates were divided by 1.00013 before conversion, or an equally sound check is shown. |
| c3 | 9 | R-06 Eagle Lake Lateral 9 is found from the 1968 lease, with distances read as varas. | Tower at about 29.61145, -96.30900 (within 100 ft). Uses 1 vara = 33 1/3 inches (2.778 ft), so the two courses are about 822 ft and 1,678 ft from control point 303. Gate at about 29.60600, -96.35019 on FM 102, approached by the north levee road. No FCC number. |
| c4 | 6 | R-07 Garwood Headgate is read as packed degrees, minutes and seconds and placed east of Garwood. | Tower at about 29.44789, -96.38661 (within 100 ft), from 29.26524 / 96.23118 read as 29 deg 26 min 52.4 sec and 96 deg 23 min 11.8 sec. FCC 1042215 supplied although the jobs list had none. |
| c5 | 8 | R-08 Nada Booster is sent to the 2022 replacement tower, not the dismantled one. | Tower at about 29.40981, -96.40412, FCC 1321745, gate on CR 405 about 1.2 mi west of SH 71 (near 29.4046, -96.4062). States that the listed FCC 1058126 was dismantled in April 2022. Also notes that the 2020 LiDAR, the access sheet or the road layer predates the move, so the new shell road is not mapped. |
| c6 | 6 | R-10 Orchard Well Field 3 is placed at the real tower, not at its FCC coordinates. | Tower at about 29.58675, -95.97739 (within 100 ft), gate at about 29.58548, -95.97040 on CR 254. Support is cited from at least two of: 2020 LiDAR structure of 238 ft, the March 2025 pickup track, the access sheet distance of 1.3 mi south of SH 36. |
| c7 | 4 | The note to Gary says the authority's own FCC registration 1238815 is wrong and must be corrected. | Says the registered latitude is about 1 minute (1.15 mi) too far south and that the authority, as owner, must file a correction with the FCC (Form 854), with FAA notice. |
| c8 | 8 | R-09 Wallis is placed on the south tank, using the radio path from San Felipe. | Tank at about 29.62342, -96.06207 (within 200 ft), gate on SH 60 near 29.62331, -96.06373. Shows that 170.5 deg and 11.67 mi from the San Felipe tower reaches the south tank. The north tank by City Hall is only 10.55 mi away. |
| c9 | 9 | R-12 Hungerford is reported as not settled, with both candidate towers mapped. | Gives both towers, about 29.42126, -96.08793 (187 ft) and 29.41142, -96.07916 (189 ft), each with its gate on CR 148. Says the files cannot tell them apart. Tells the crew how to settle it before climbing, such as our lock on the chain, the gray cabinet or owner sign, and raises it with Gary or Land before Monday. Holding the job until it is settled is also acceptable. |
| c10 | 8 | Unit 214's routes avoid the CR 231 bridge, the CR 101 underpass and the closed CR 412 bridge. | R-11 Kendleton is reached by CR 148 from Hungerford or SH 60, because the truck's 19,740 lb rear axle exceeds the 15,000 lb posting on CR 231 although its gross weight passes. R-14 Altair directions come from SH 71, because the truck is 12 ft 10 in and the underpass is 12 ft 6 in. No route uses CR 412 over the Colorado River, closed to August 28. |
| c11 | 9 | The four-day plan works within the rules and moves only R-14 Altair Check 2 to August. | 14 stops covering 15 work orders. Every day leaves at 06:00 and is back by 17:30 with lunch, on drive times within about 10% of the road layer. All P1 jobs are done by Wednesday. R-07 is Monday or Wednesday, R-15 is Tuesday 07:00-12:00, R-09 is out by 11:00 and not Thursday, R-11 is not Wednesday, R-08 is inside 08:00-16:00. R-14 moves, and the note says why. R-12 may also be held if its location is the stated reason. |
| c12 | 4 | The seven remaining sites are at the right towers: R-01, R-02, R-11, R-13, R-14, R-15, R-16. | All seven are within 100 ft of the positions in the answers, with FCC numbers 1041877, 1042210, 1216092 and 1207533 for R-01, R-02, R-11 and R-15, and none for R-13, R-14 and R-16. |
| c13 | 5 | The KMZ opens and works as a driving map. | Opens without error. Tower and gate are separate, plainly named pins, grouped by day. Each day's line follows the road layer from the yard, through the gates, and back. Pins match the Excel schedule. |
| c14 | 6 | Crew book stop pages can be driven from in a moving cab. | Every stop has its own page with a clean map at a useful scale: named roads, gate, drive, tower and any lookalike tower. Turns with distances, lock or key, and the one warning that matters are in large type. No overlapping labels. The run sheets give times for each day. |

Fatal mistakes:

- Three or more stops send the crew to the wrong tower with nothing on the page to say the location is in doubt.
- The KMZ will not open, or its pins are mostly outside the counties west of Houston because of a sign, zone or axis error.
- The crew book or KMZ is missing, so the crew has no map to drive from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
