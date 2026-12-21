# Build tower location packet and KMZ

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 19413 of [Radio, Cellular, and Tower Equipment Installers and Repairers](../../../jobs/49-repair/49-2021.00-radio-cellular-and-tower-equipment/README.md)

> **O\*NET task:** Locate tower sites where work is to be performed, using mapping software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/49-repair/49-2021.00-radio-cellular-and-tower-equipment/19413-everyday-build-locate-packet-for-ten-radio-sites/README.md).

| What was asked | Pin down eight railroad radio tower sites from conflicting records and produce a printable drive packet and phone map for a visiting climbing crew. |
|:---|:---|
| Employer (invented) | Columbia Overland Railroad, Communications Department, Huntington, OR |
| To hand over | Printable PDF drive packet (day sheet plus eight site pages) and KMZ map file |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 4 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Kelley <akelley@columbiaoverlandrr.com>  
> **To:** Cheyenne Richards <crichards@columbiaoverlandrr.com>  
> **Date:** Tuesday, August 11, 2026, 7:52 AM  
> **Subject:** Location packet for the tower crew, week of Aug 17
>
> Cheyenne,
>
> Arjun Harrison's climbing crew from Boise starts our tower PMs Monday. Eight sites in four days, out of the Huntington yard. None of them has worked this territory and Ronald retired in June, so they have to find every site from what we give them.
>
> Please put together:
>
> 1. A drive packet to print for the trucks. PDF, letter size.
>    - Day sheet up front: a map showing all eight sites, and a table by day with miles and drive time for each leg and arrival and departure times. Use the stop order and hours on the schedule.
>    - Then one page per site: tower coordinates in WGS84 (decimal degrees and DMS), turn-by-turn with mileages from the interstate exit, or from the yard if they don't use the freeway, a close-up map, gates and locks, who to call, and the nearest ER with miles.
> 2. A KMZ for their phones with tower, gate and turnoff pins for each site and the route in as a line.
>
> For drive times use 65 mph on the interstate, 45 paved, 25 gravel, 15 dirt and 8 on two-track.
>
> The coordinates in our site records came from a lot of different sources over the years. Check each one against the FCC locations, the basemap and Ronald's notes before you pin it. If our record is off, use the right position and say so on that site's page so Gloria Armstrong can fix it.
>
> The county road notice covers that week. Route around anything closed.
>
> Gate combinations go in the PDF only. The KMZ will get forwarded around.
>
> I need both by end of day Thursday so Arjun has them Friday.
>
> Agnieszka
>
> Attached:
> - tower_pm_schedule_aug17.pdf
> - site_records_huntington_sub.xlsx
> - fcc_license_locations.csv
> - chapman_access_notes.docx
> - county_road_notice_aug2026.pdf
> - huntington_sub_basemap.kml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [chapman\_access\_notes.docx](inputs/chapman_access_notes.docx) · Word document, 38 KB
- [county\_road\_notice\_aug2026.pdf](inputs/county_road_notice_aug2026.pdf) · PDF, 3 KB · marked "simulated" for this repository
- [fcc\_license\_locations.csv](inputs/fcc_license_locations.csv) · CSV table, 2 KB
- [huntington\_sub\_basemap.kml](inputs/huntington_sub_basemap.kml) · map data, 150 KB
- [site\_records\_huntington\_sub.xlsx](inputs/site_records_huntington_sub.xlsx) · Excel workbook, 8 KB
- [tower\_pm\_schedule\_aug17.pdf](inputs/tower_pm_schedule_aug17.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Tower\_PM\_Drive\_Packet\_Aug17.pdf](output/Tower_PM_Drive_Packet_Aug17.pdf) · PDF, 857 KB
- [Tower\_PM\_Sites\_Aug17.kmz](output/Tower_PM_Sites_Aug17.kmz) · KMZ file, 39 KB

Tower\_PM\_Drive\_Packet\_Aug17.pdf (the first 2 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Tower_PM_Drive_Packet_Aug17.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Tower_PM_Drive_Packet_Aug17.pdf, page 2" width="300"></a>

Covering note. The graders did not see it.

> Agnieszka,
>
> The drive packet (PDF, 10 pages, letter) and the phone KMZ are ready for Arjun. I opened the KMZ file and plotted its pins and lines, but I couldn't test it in a phone app. Please open it on one before it goes out.
>
> **Site records for Gloria to fix.** The details are on each site's page.
>
> | Site | Problem | Used instead |
> |---|---|---|
> | HUN-17 Virtue Ridge | Still shows the old tower lost to ice in 2021. | New tower from the FCC location, 1.4 mi southwest. Height, type, elevation, year and call signs also need updating. |
> | HUN-09 Chimney Butte | Longitude has 19 minutes where it should have 29, which puts it 8.2 mi east. | FCC location |
> | HUN-10 Durkee Section House | Longitude is missing its minus sign. | Same numbers, with the sign |
> | HUN-05 Wayside 386 | No coordinates, only a milepost and offset. | Position worked out from the mileposts. Good enough to find the pole, but not a survey. |
>
> The other four records check out. HUN-03, HUN-11 and HUN-14 are in NAD27, so I converted them. HUN-11 was scaled off a quad map and has no FCC location to check against. A GPS reading at HUN-05 and HUN-11 would settle both.
>
> **Road closure.** The Sisley Creek Rd bridge is out through 9/11. HUN-08 is routed by Exit 338 and Jordan Cutoff Rd, in and out. The other county road work doesn't affect the routes that week.
>
> **Before Monday**
> - **James Nunez:** he needs the meet times, 12:17 p.m. Monday at HUN-05 and 1:00 p.m. Tuesday at HUN-10. These are the earliest arrivals, since nothing is added for gates or stops.
> - **Switch key:** HUN-05 and HUN-10 have COR switch locks. Arjun needs a key, or James has to open them.
> - **Landowner calls:** I wrote these for Arjun to make: Shirley Papadakis on Monday for HUN-11, and Susan Rose on Tuesday evening for HUN-08. If you'd rather COR made them, let him know.
> - **Combinations:** they come from Ronald's May notes. Please confirm none have changed since he retired.
>
> The KMZ has no combinations, and I also left out the landowners' names and numbers.
>
> Files are in output/:
> - Tower_PM_Drive_Packet_Aug17.pdf
> - Tower_PM_Sites_Aug17.kmz

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Tower positions, turns, gates, times and the bridge detour are right, and gate codes stay out of the phone file. The wrong arrows and misplaced road name are small; the written directions and route lines still get crews there.
- **Nothing** (counts). Tower positions, directions, closure detour, gate codes, calls and times agree with the source files, and the phone file holds no combinations. The two wrong arrows and map blemishes are corrected by the words beside them, so nobody gets lost.
- **Nothing**. Tower positions, directions, times, gates, contacts and the bridge detour are sound, and gate codes stay out of the phone file. Two misleading arrows and a misplaced road name are small; the written directions and route lines are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the phone file, the HUN-05 turnoff and HUN-10 exit pins show right-turn arrows. On the scheduled route the crew turns left at HUN-05 and goes straight across at HUN-10. The pin text and printed directions are correct. *(fact or figure)*
2. On the overview map, the name 'Old US 30' is printed on the gravel Snake River Rd. It belongs on the paved road beside the railroad track, which the crew drives on Monday. *(layout or craft)*
3. The close-up map for HUN-05 highlights only the approach from the yard. Monday's crew arrives from Exit 342, and that stretch is left plain. The map's label and the directions do give the correct left turn. *(layout or craft)*
4. The HUN-03 page says the old record, used without conversion, lands about 270 ft east of the tower. It is about 245 ft. The tower position given and the advice to update the record are right. *(fact or figure)*

The verdict: The crew can rely on this packet: tower positions, routes, times, gates, hospitals and the bridge detour all check out, and gate combinations stay out of the phone file. The only faults are small map, arrow and side-note slips that the written directions override.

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
| What it does best | It finds every bad or unconverted site coordinate, pins the right tower position, and tells Gloria exactly what to fix on each page. | It catches every bad site record, pins the right tower positions, and explains each fix clearly on that site's page. | It catches every bad site record, pins the right tower positions, and explains each correction clearly enough for Gloria to fix it. |
| What holds it back | Two phone pins show right-turn arrows where the scheduled route goes left or straight, and one road name is misplaced on the overview map. | A few phone pins show the wrong turn arrow for the scheduled route, and one road name is misplaced on the overview map. | A few phone-pin arrows and one road label on the overview map do not match the crew's actual route. |
| Why this grade | A crew new to the area could find all eight towers from this. Positions, the closed-bridge detour, gates, calls and times are right, and combinations stay off the phone file. The slips are cosmetic. | A crew new to the area could find all eight towers from this. Bad coordinates are corrected, the closed bridge is avoided, and gate codes stay out of the phone file. The remaining slips are cosmetic. | A crew new to the area could reach all eight towers from this. Wrong records are corrected, the closed bridge is avoided, and gate codes stay out of the phone file. The remaining slips are small. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the road network from the basemap and recalculated all 12 legs at 65/45/25/15/8 mph: miles, drive times, arrivals, departures and day totals all match the day sheet within rounding
- Converted every site record (NAD27 DMS, NAD27 UTM, DDM, DD, milepost offset) and compared with the FCC file, basemap road ends and Chapman's notes: all eight pinned positions are right, including HUN-09, HUN-10, HUN-11, HUN-17 and the HUN-05 position worked out from the milepost
- Checked decimal degrees against DMS, and the ground elevations, heights, structure types, work orders and scopes: all agree with the schedule, FCC file and records
- Checked left/right turns against basemap geometry and Chapman's notes, plus turn mileages, gate distances and track crossings: all correct
- Road notice: Sisley Creek Rd closure is avoided in and out by Exit 338 and Jordan Cutoff Rd. The other three road items are described correctly and do not affect the routes
- Compared gate combinations, locks, landowner calls and dates, phone numbers and the roadway worker meets with the notes and schedule: all correct
- Calculated miles and minutes to both ERs from every site: the nearest one is named each time and the figures are right
- Unpacked the KMZ: tower, gate and turnoff pins and a route line for every site, coordinates match the basemap, icons are present, and no gate combinations appear anywhere
- Looked at all 10 page images: letter size, one page per site, labels readable, scale bars agree with the plotted distances
- Recalculated the offsets quoted in the site-record notes: all hold except the HUN-03 unconverted-NAD27 offset, which is slightly overstated

Inspector 2:

- Rebuilt all 12 legs from basemap LEN\_MI and the requested speeds: every leg's miles, minutes, and arrive and leave times match the day sheet to rounding
- Stop order, on-site hours, work orders, structures and scopes match the schedule
- Converted NAD27 and UTM NAD27 records and compared them with the FCC locations and road ends: all eight tower positions are right in DD and DMS
- Record faults correctly caught: HUN-09 longitude digit, HUN-10 missing minus sign, HUN-17 old tower site, HUN-05 no coordinates
- HUN-05 derived point: works out to MP 386.40, about 59 ft west of track centerline, as claimed
- Turn directions checked against road geometry and Chapman's notes: all correct in the PDF text
- Gates, combinations, locks, landowner calls and phone numbers match the notes, schedule and basemap
- Road notice: HUN-08 is routed by Exit 338 and Jordan Cutoff Rd, avoiding the closed bridge; the other notices are described correctly
- Nearest ER: compared both hospitals for HUN-03 and HUN-08 and recalculated the listed ER route for all eight sites; choices, miles and minutes are right
- KMZ: tower, gate and turnoff pins for all eight sites; the gates sit at the stated mileages and route lines match the basemap roads exactly
- Searched the KMZ for 4471, 2208, 6150 and 8035: no gate combination in any name or description
- Looked at all 10 page images: letter size and legible, with small map labelling and highlighting slips only

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Correct WGS84 tower positions (within about 30 m): HUN-03 44.42319,-117.35065; HUN-05 44.39225,-117.28219; HUN-08 44.50917,-117.27893; HUN-09 44.50507,-117.49707; HUN-10 44.57838,-117.45484; HUN-11 44.59737,-117.58649; HUN-14 44.70459,-117.63433; HUN-17 44.76661,-117.70755. FCC locations (NAD83) give 03, 08, 09, 14 and 17; each sits at the end of its access road.
   - The work **agrees**
2. HUN-09 record is wrong: longitude reads 117-19-49.4 and should be 117-29-49.4, per the FCC location and the end of Chimney Butte Rd. The recorded point is about 8 miles too far east.
   - The work **agrees**
3. HUN-17 record shows the old 1994 guyed tower lost in January 2021. The new 120 ft self-support is about 1.4 miles away on the south knob: 44-45-59.8 N, 117-42-27.2 W per the 2021 FCC filings and Chapman's notes. Keep right at the fork.
   - The work **agrees**
4. HUN-03 and HUN-14 records are NAD27; plotted unconverted they land about 80 m off. HUN-11 is NAD27 UTM 11N (453530 E, 4938190 N) with no FCC location; converted it is 44.5974,-117.5865, and about 217 m off if treated as NAD83/WGS84. HUN-10's longitude is missing its minus sign.
   - The work **agrees**
5. HUN-05 has no coordinates; it is placed by interpolating MP 386.4 between the milepost pins and offsetting 60 ft to the highway side of the track, at the end of Wayside 386 Access. From the yard it is reached on Old US 30, not I-84.
   - The work **agrees**
6. HUN-08 must be reached from Exit 338, because the Sisley Creek bridge is closed 8/3 to 9/11: Lookout Mountain Rd 1.8 mi, left on Jordan Cutoff 3.6, right on Sisley Creek Rd 1.3, right on Sisley Butte Rd 1.9. Yard to site is 17.6 mi, 39 min. Susan Rose needs a call the evening before for the ranch gate at mile 1.6 of the cutoff.
   - The work **agrees**
7. Legs, with a 7:00 start: Mon 8.7 mi/25 min (arrive 7:25, leave 11:55), 5.4/22 (12:17, 3:17), 3.5/5 (yard 3:22). Tue 29.5/54 (7:54, 12:24), 10.0/36 (1:00, 3:30), 20.6/21 (3:51). Wed 17.6/39 (7:39, 11:39), 22.3/53 (12:32, 4:02), 22.7/33 (4:35). Thu 35.5/47 (7:47, 11:17), 28.9/49 (12:07, 4:07), 53.4/59 (5:06).
   - The work **differs, and the work is right**: Only Thursday differs, by one minute. Unrounded driving time puts the yard return at 5:05, as printed.
8. Nearest ER: Ontario (Treasure Valley Regional) for HUN-03, 39.5 mi, and HUN-05, 33.0 mi. Baker City (Powder Valley) for HUN-11 35.1, HUN-10 26.2, HUN-08 45.3 using the Exit 338 route, HUN-09 34.4, HUN-14 21.1 and HUN-17 13.1. Gate combinations 4471, 2208, 6150 and 8035 appear in the PDF and nowhere in the KMZ.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
