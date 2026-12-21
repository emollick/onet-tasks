# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-STD-212\_shop\_floor\_tablets.pdf

[Open the file](inputs/IT-STD-212_shop_floor_tablets.pdf) · PDF, 3 KB

```
Wando Aerostructures, Inc.   Charleston, SC
IT-STD-212 v3.1
20 January 2026
Page 1
IT-STD-212: shop floor tablets
Owner: Tuan Hawkins, Plant Systems. Version 3.1, 20 January 2026.
1. Hardware
Item
Detail
Device
10.1 inch Android tablet, rugged case, fixed stand at the layup cell
Screen
1200 x 1920 physical. Browser page size in portrait is 800 x 1180 CSS pixels after the kiosk bar.
Stands do not rotate.
Count
22 in layup, one per cell station. Shared by everyone on the cell.
Input
Capacitive touch. No keyboard, mouse or scanner. The on-screen keyboard covers the lower 45% of
the page.
Sound
Disabled
2. Browser
Kiosk browser built on Chromium 109. Pages open full screen from a tile on the home page. There is no
address bar, no tabs, no downloads and no printing. The screen does not sleep or lock during the shift and
the page stays open until somebody closes it or the tablet restarts. Users do not sign in.
3. Network
Tablets in buildings 2 and 5 have no network during the shift. Content is copied to the tablet and opened as
a local file (file:///). A page cannot fetch anything from a server, the internet or another local file. Put
everything the page needs in one HTML file, 2 MB or less.
4. Updates
Content goes out once a week, Sunday at 22:00, while tablets are docked for charging. Files have to be
with Plant Systems by noon on the Friday before. There is no same-day push. An urgent change means
walking a USB stick to 22 tablets, which Plant Systems does about twice a year.
5. Data on the device
Browser storage is cleared at each restart and cannot be relied on. Do not store employee names or
numbers. Tablet clocks are set from the plant time server at the Sunday dock and have been within a
minute when checked.
6. Content owners
Each page needs a named owner and a visible version and date. Plant Systems removes pages with no
owner.
```

## NCR\_log\_out-time\_Oct25-Mar26.xlsx

[Open the file](inputs/NCR_log_out-time_Oct25-Mar26.xlsx) · Excel workbook, 11 KB

**Sheet: NCR log**

| NCR | Opened | Shift | Material | Cause code | Disposition | Cost, \$ | What happened |
|---|---|---|---|---|---|---|---|
| NCR-1189 | 2025-10-03 | 2 | WMS 21-10 | OT-ADD | Scrap, later found good | 37900 | "Over 240, scrap it." Layup had finished at 198 h. Nothing wrong with part. |
| NCR-1195 | 2025-10-05 | 2 | WMS 23-07 | OTHER | Scrap | 1900 | Film adhesive roll dropped, edge crushed. |
| NCR-1204 | 2025-10-09 | 1 | WMS 21-10 | OT-ADD | Scrap | 13600 | Doubler stack. Card total checked by QA and correct at 228 h. 12 h available, 16 h job. |
| NCR-1211 | 2025-10-11 | 3 | WMS 21-40 | OT-TRN | Scrap | 5100 | Roll pulled 01:00, opened 05:30. 10 h thaw required. |
| NCR-1219 | 2025-10-12 | 2 | WMS 21-55 | OT-TRN | Scrap | 19800 | Cure slot missed by 5 h against mechanical life. Tech knew the hours but not what day and time they ran out. |
| NCR-1221 | 2025-10-13 | 1 | WMS 21-10 | OT-ADD | Use as is | 900 | Kit card started at 0 h. Roll only had 22 h. No limit passed. |
| NCR-1224 | 2025-10-16 | 2 | WMS 21-10 | OT-TRN | Scrap | 11200 | 75 lb roll opened after 8 h. Moisture on inner plies. Thaw needs 14 h. |
| NCR-1227 | 2025-10-17 | 2 | WMS 23-05 | OT-ADD | Rework | 3300 | Total 182 h on card, 232 h when re-added. Mistake is in the second unstamped line. |
| NCR-1232 | 2025-10-20 | 2 | WMS 21-14 | OT-ADD | Scrap | 8100 | Roll was good when opened. Started before a weekend, finished Monday. Clock ran all weekend and passed handling life Sunday. |
| NCR-1241 | 2025-10-21 | 1 | WMS 21-14 | OT-ADD | Scrap | 10150 | Started with 15 h left, needed 22. Tech says "it was in date when I opened it." |
| NCR-1246 | 2025-10-24 | 2 | WMS 21-55 | OT-DOC | Scrap, later found good | 52300 | BMI shroud pulled from load at 110 h and stripped. Handling life met at 81 h, mechanical life was 336 h. |
| NCR-1252 | 2025-10-25 | 1 | WMS 21-40 | OTHER | Held 6 days, used | 9800 | Part held because card read 266 h. Last ply was at 224 h. Released by M&amp;P, slot lost. |
| NCR-1257 | 2025-10-26 | 3 | WMS 21-14 | OT-ADD | Scrap | 7600 | Two evening lines added as minutes over 100. Total 9 h low. Neither line stamped. |
| NCR-1261 | 2025-10-27 | 2 | WMS 21-10 | OT-TRN | Scrap | 17200 | Spar web. Autoclave load bumped twice for a hot-bond job. Cure would have started past 720 h. Nobody had a date by which it had to go in. |
| NCR-1269 | 2025-10-29 | 2 | WMS 21-55 | OT-TRN | Scrap | 14300 | BMI kit opened after 90 min to start early. Porosity at inspection traced to moisture. |
| NCR-1277 | 2025-11-02 | 2 | WMS 21-14 | OT-TRN | Scrap | 6900 | Bag cut open 4 h after removal, roll over 25 lb. Tech said it felt warm. |
| NCR-1284 | 2025-11-04 | 2 | WMS 21-40 | OT-ADD | Scrap | 4100 | Overnight period written as 9 h, was 21 h. No MC stamp, returned 23:40. |
| NCR-1287 | 2025-11-08 | 2 | WMS 21-10 | OT-ADD | Scrap | 15900 | Outboard skin. Lead moved crew to another job for a shift. Came back with 4 h on the roll and 9 h of work. |
| NCR-1290 | 2025-11-11 | 1 | WMS 21-10 | OT-TRN | Scrap | 10600 | Thaw start not known to day shift, bag opened on a guess. Card showed 6 h of 14. |
| NCR-1294 | 2025-11-13 | 2 | WMS 21-14 | OT-ADD | Scrap | 8800 | Access door, 3 of 3. Roll had enough for two doors, not three. Third finished 7 h over. |
| NCR-1296 | 2025-11-16 | 2 | WMS 21-14 | OT-ADD | Scrap | 8450 | Kit hours right, roll hours left out. 138 h missing. |
| NCR-1298 | 2025-11-25 | 1 | WMS 21-40 | OT-DOC | Use as is | 600 | Batch number on card illegible. Traced by purchase order. |
| NCR-1302 | 2025-12-01 | 1 | WMS 21-14 | OT-ADD | Scrap | 9650 | Door skin started Thursday on a roll with 19 h left. Crew stopped at end of 2nd shift, limit passed overnight with 6 plies to go. |
| NCR-1310 | 2025-12-10 | 3 | WMS 23-05 | OTHER | Rework | 5200 | Bonded doubler. Film adhesive limit came up before the skin's. Slot was set from the skin only. |
| NCR-1315 | 2025-12-14 | 2 | WMS 25-02 | OT-TRN | Scrap | 7700 | Surfacing film laid in time, but panel waited for the slot and film passed 240 h before heat-up. Tape still had 300 h. |
| NCR-1322 | 2025-12-17 | 3 | WMS 21-10 | OTHER | Held 4 days, used | 8400 | Inspector on nights held a good laid-up spar against the 240 h limit. |
| NCR-1325 | 2025-12-23 | 1 | WMS 21-14 | OTHER | Scrap | 6100 | Backing film left between plies 4 and 5. Found at ultrasonic inspection. |
| NCR-1330 | 2025-12-28 | 3 | WMS 21-10 | OTHER | Rework | 3800 | Vacuum bag leak at debulk. Rebagged. |
| NCR-1336 | 2025-12-29 | 2 | WMS 21-10 | OT-ADD | Scrap | 12400 | Parent roll number on kit card but not its hours. Tech had no way to see the roll card, roll was used up. |
| NCR-1343 | 2025-12-30 | 3 | WMS 21-10 | OT-ADD | Use as is | 1000 | Subtraction slip, 6 h low on a Saturday line. Not stamped. Inside limit after correction. |
| NCR-1351 | 2026-01-03 | 1 | WMS 21-30 | OT-DOC | Scrap | 3900 | Phenolic interior panel. 120 h material, job stretched over two weekends. Last ply at 131 h. |
| NCR-1360 | 2026-01-08 | 3 | WMS 21-30 | OT-ADD | Scrap | 3500 | Power loss F-2 in November. Excursion hours never reached the cards in that freezer. |
| NCR-1365 | 2026-01-13 | 2 | WMS 21-40 | OT-ADD | Scrap | 5400 | Radome blank. Card shows 209 h at start, correct. Second half of layup ran past 240 h when tool was pulled for repair. |
| NCR-1374 | 2026-01-16 | 2 | WMS 21-10 | OT-ADD | Scrap | 13300 | Kit K-5214. No parent roll time on kit card. Roll card shows 148 h at cut. |
| NCR-1379 | 2026-01-18 | 2 | WMS 21-10 | OT-ADD | Scrap | 14800 | LH flap skin. 26 h of handling life left when layup began, job is about 34 h. Last 11 plies went down after 240 h. Card total was right. |
| NCR-1381 | 2026-01-20 | 2 | WMS 21-10 | OT-ADD | Scrap | 12100 | Running total dropped a carry. Card 148 h, actual 248 h. Lines after last MC stamp. |
| NCR-1384 | 2026-01-21 | 1 | WMS 21-14 | OT-ADD | Scrap | 9200 | Kit card started at 0 h. Parent roll had 171 h when the kit was cut. Actual 254 h at last ply. |
| NCR-1387 | 2026-01-26 | 2 | WMS 21-40 | OT-DOC | Scrap | 4300 | Kit card total 18 h, roll 206 h at cut. Part was cured before audit found it. |
| NCR-1389 | 2026-01-29 | 1 | WMS 21-40 | OTHER | Scrap | 4600 | Fairing on tool at shift change. Incoming crew assumed next day was fine. Handling life ended 02:00. |
| NCR-1394 | 2026-01-30 | 2 | WMS 21-30 | OT-ADD | Scrap | 2900 | Period across two midnights counted as one day. Total 24 h low. Not stamped. |
| NCR-1399 | 2026-02-11 | 1 | WMS 23-05 | OT-ADD | Rework | 3600 | Pre-cut adhesive set carded as new. Parent roll had 190 h. |
| NCR-1402 | 2026-02-13 | 2 | WMS 21-14 | OT-ADD | Scrap | 8300 | AM and PM mixed on a return entry. 12 h short. Evening return, no stamp. |
| NCR-1406 | 2026-02-14 | 3 | WMS 21-14 | OT-ADD | Use as is | 1100 | Kit opened at zero. With roll time added it was 222 h, inside the limit. Paper corrected. |
| NCR-1410 | 2026-02-15 | 2 | WMS 21-10 | OTHER | Rework | 2700 | Ply 7 laid at 45 instead of minus 45. Removed and replaced, within life. |
| NCR-1412 | 2026-02-17 | 3 | WMS 21-10 | OT-ADD | Use as is | 950 | Added same line twice. Total 12 h high. Weekend return, not stamped. |
| NCR-1416 | 2026-02-18 | 3 | WMS 21-10 | OT-ADD | Scrap | 12900 | Rib layup begun at 221 h on the card. Job traveler shows 28 h of layup. Not possible from the start. |
| NCR-1420 | 2026-02-20 | 2 | WMS 23-05 | OT-TRN | Rework | 2400 | Film adhesive opened at 2 h. Water beads on liner. |
| NCR-1422 | 2026-02-24 | 1 | WMS 23-20 | OTHER | Rework | 6300 | Foaming adhesive in a core panel reached its mechanical life the night before the autoclave slot. Other materials had weeks left. Core splice ground out. |
| NCR-1424 | 2026-02-26 | 1 | WMS 21-14 | OT-TRN | Scrap | 5800 | Thaw time had passed but bag still wet outside. Opened anyway. Plies contaminated. |
| NCR-1432 | 2026-02-27 | 2 | WMS 21-14 | OT-ADD | Scrap | 7900 | Cutting room opened kit card with blank total. Layup read blank as zero. |
| NCR-1441 | 2026-03-01 | 1 | WMS 21-55 | OT-DOC | Scrap | 16900 | BMI kit. 61 h on the roll not carried to the kit. Went over 96 h during layup. |
| NCR-1444 | 2026-03-02 | 2 | WMS 21-14 | OT-DOC | Scrap, later found good | 28700 | Crew scrapped bagged door at 240 h. Limit that applied was 504 h to cure start. |
| NCR-1452 | 2026-03-14 | 2 | WMS 21-14 | OT-ADD | Scrap | 7300 | Roll in F-3 on 28 Feb when compressor failed. 12 h not on card. Over limit at last ply. |
| NCR-1457 | 2026-03-18 | 1 | WMS 21-10 | OT-ADD | Scrap | 11800 | Three kits off one roll, all carded at 0 h. Roll was at 193 h. Two kits used, one caught. |
| NCR-1464 | 2026-03-23 | 2 | WMS 21-14 | OT-ADD | Use as is | 800 | Total 4 h low, not rounded up per period. Still inside limit. Unstamped lines. |
| NCR-1468 | 2026-03-24 | 1 | WMS 21-55 | OT-TRN | Scrap | 21400 | BMI shroud. 96 h handling life, crew planned it like epoxy. Last ply at 103 h. |
| NCR-1473 | 2026-03-25 | 2 | WMS 21-30 | OT-TRN | Scrap | 3100 | Phenolic kits cut from a roll at 88 h, carded 0 h. Over 120 h at layup. |
| NCR-1475 | 2026-03-27 | 1 | WMS 21-10 | OT-DOC | Use as is | 1300 | F-1 warm on 17 Mar, 5 h not added by layup. Still inside limit when corrected. |
| NCR-1477 | 2026-03-29 | 1 | WMS 21-10 | OTHER | Scrap, later found good | 41600 | Laid-up skin cut off tool at 252 h. All plies down by 231 h. M&amp;P review: good to 720 h, should have been cured. |

… (1 more rows in the original file)

**Sheet: Codes**

| Cause code | Meaning |
|---|---|
| OT-ADD | Out-time arithmetic |
| OT-TRN | Out-time, training |
| OT-DOC | Out-time, paperwork |
| OTHER | Other |
|   | Codes are chosen by the inspector when the NCR is opened and are not changed later. |

## PS-4417-K\_departure\_list\_2026-04-13.pdf

[Open the file](inputs/PS-4417-K_departure_list_2026-04-13.pdf) · PDF, 3 KB

```
Wando Aerostructures, Inc.   Charleston, SC
PS-4417-K departures
As of 13 April 2026
Page 1
PS-4417 Rev K: departure list
Status as of 13 April 2026. Issued by Materials and Process Engineering. Replaces the list dated 16 March
2026.
No.
Material
What changes
Valid
Status
PSD-4417-K-01
All
Desiccant packs to MIL-D-3464 Type II accepted in
place of Type I for resealing. No change to any
limit.
From 1 Dec 2025,
no end date
Active
PSD-4417-K-02
WMS 21-30
Handling life 144 h in place of 120 h while supplier
trial was open.
8 Jan 2026 to 31
Mar 2026
Expired,
not
renewed
PSD-4417-K-03
WMS 21-55
Mechanical life 408 h in place of 336 h, to cover the
BMI autoclave thermocouple replacement. Applies
only where cure starts on or before 30 April 2026.
Handling life stays at 96 h.
2 Mar 2026 to 30
Apr 2026, 23:59
Active
PSD-4417-K-04
WMS 21-10
Batches 7F2214 to 7F2219 inclusive: handling life
160 h in place of 240 h. Low tack reported above
170 h. Mechanical life stays at 720 h. Applies to
rolls and to kits cut from them.
From 12 Mar 2026
until further notice
Active
PSD-4417-K-05
WMS 23-07
Retest interval for lap shear coupons. Laboratory
only.
From 30 Mar 2026
Active
Notes
1. A departure is part of the specification while it is active. When it ends, the table value in Rev K applies
again.
2. WMS 21-55, K-03: a cure that cannot start by 23:59 on 30 April has the 336 h limit, whenever the
material was taken out.
3. Questions to Stephanie Henry, M&P, ext. 4460.
```

## PS-4417\_RevK.pdf

[Open the file](inputs/PS-4417_RevK.pdf) · PDF, 13 KB

```
--- page 1 of 5 ---
Wando Aerostructures, Inc.   Charleston, SC
PS-4417 Rev K
Controlled document. Effective 3 November 2025
Page 1
PS-4417 Rev K
Control of Time and Temperature Sensitive Materials
Process owner
Materials and Process Engineering (M&P)
Approved by
Stephanie Henry, M&P; Eric Ferguson, Quality Engineering
Effective
3 November 2025
Supersedes
PS-4417 Rev J
Applies to
Buildings 2, 3 and 5; all frozen prepregs, film adhesives, foaming adhesives and surfacing films
Printed copies are for reference. Check the revision in the document system. Active departures are listed
separately and are part of this specification until they close.
1. Scope
1.1
This specification sets the storage, thaw, out-time and return rules for uncured materials kept in
freezers F-1 to F-4. It covers material from receipt until the start of cure.
1.2
It does not cover core, dry fabric, liquid resins, sealants or paint. See PS-4420 and PS-4431.
1.3
Where a drawing or contract gives a shorter life, the shorter life applies and the job card will say so.
2. Related documents
Document
Subject
PS-4402
Autoclave and oven cure
PS-4420
Two-part adhesives and sealants
QP-13-01
Control of nonconforming material
WI-2207
Freezer operation and alarms
Form WA-1187
Out-time card, roll, pack or kit
Form WA-1195
Freezer notice (yellow)
Form WA-1199
Hold tag (red)
3. Terms
Out period. The time from when a package leaves a freezer to when it is back in a freezer.
Out-time. The sum of all out periods, plus freezer excursions, for one package. Thaw time counts as
out-time.
Handling life. The out-time allowed up to the last ply of that material being placed on the tool.
Mechanical life. The out-time allowed up to the start of cure. Material already laid keeps its mechanical
life after its handling life has ended.
Start of cure. The moment autoclave air temperature passes 120°F on the rising ramp.
Storage life. The calendar life printed on the manufacturer or extension label.
Package. A roll, film roll, sheet pack or kit with its own WA-1187 card.
Kit. Cut plies bagged together from one roll.

--- page 2 of 5 ---
Wando Aerostructures, Inc.   Charleston, SC
PS-4417 Rev K
Controlled document. Effective 3 November 2025
Page 2
Excursion. Time when a freezer is recorded as warmer than 10°F. See 5.4.
Material Control stamp. A round "MC" stamp with date, time and initials on a card line. See 6.6.
4. Responsibilities
4.1
Layup technicians record every removal and return on the card at the time it happens, and stop
when a limit has passed or cannot be shown to be met.
4.2
Cutting room opens a card for every kit and copies the parent roll card to the kit.
4.3
Material Control receives material, runs the freezers, posts notices, and checks and stamps cards.
Material Control is staffed Monday to Friday, 06:00 to 14:30.
4.4
Quality dispositions held material with M&P. Only Material Review may scrap material or release it
from hold.
4.5
M&P owns the limits in this specification and any departure from them.
5. Storage
5.1
Store at 10°F or colder in a sealed moisture barrier bag. Normal setpoint is 0°F.
5.2
Storage life ends at 23:59 on the date on the label. It applies whether the material is in the freezer,
on the bench or laid on the tool. Cure shall start before storage life ends.
5.3
Each freezer has an air probe and a load probe. The load probe sits in a sealed block of cured
laminate and follows the temperature of stored material. The air probe follows defrost cycles and
door openings and is used for alarms only.
5.4
An excursion runs from the first load probe reading above 10°F to the first later reading at or below
10°F. It counts as out-time for every package that was in that freezer, as one separate period, for
as long as the package was in there.
5.5
If the load probe has no record for more than 60 minutes, the whole gap counts as an excursion,
from the last reading before the gap to the first reading after it.
5.6
When an excursion is found, Material Control or the shift inspector posts a yellow WA-1195 notice
on the freezer door with start, end and hours. Notices come down after 14 days.
6. Out-time
6.1
An out period starts when the package leaves the freezer and ends when it is back in a freezer.
6.2
Round each completed out period and each excursion up to the next whole hour, then add. Do not
add minutes first and round once.
6.3
If a return or removal was not written down, count the whole time between the recorded entries on
either side of it as one out period. The entry on the later side then starts its own period as usual.
6.4
A kit takes on the out-time of its parent roll up to the moment the kit was cut. The roll’s open period
is taken up to the cut and rounded up. The kit’s own first period starts at the cut. A kit also carries its
parent’s batch number, storage life and any restriction.
6.5
The limits are in Table 1. The time at which a limit is reached is the time of the last removal plus the
limit, less the hours of all earlier periods. A limit is met if the event happens at or before that time.

--- page 3 of 5 ---
Wando Aerostructures, Inc.   Charleston, SC
PS-4417 Rev K
Controlled document. Effective 3 November 2025
Page 3
6.6
When a package is returned while Material Control is staffed, Material Control re-adds the card
from the first line, adds any excursions in that package’s freezer up to then, corrects the total and
stamps the line. Totals on lines without a stamp have not been checked.
6.7
The last ply of each material shall be placed within the handling life of that material. Write the time
of the last ply on the job traveler.
6.8
Cure shall start within the mechanical life of every material in the part. The earliest limit governs the
part.
6.9
Do not begin a layup unless the planned last ply and the planned start of cure both fall inside the
limits. If they do not, the material is still good. Offer it to Material Control for a shorter job, or return it
if section 8 allows.
6.10
If a laid-up part is still inside its limits but its autoclave slot is not, ask Autoclave Scheduling (ext.
4432, all shifts) for an earlier load. The part goes on hold only if the limit passes.
7. Thaw
7.1
Keep the moisture barrier bag sealed until the time in Table 2 has passed since the package was
last taken out, and the outside of the bag is dry. Thaw starts again at each removal.
7.2
Do not use heat, fans or hot tools to shorten thaw.
7.3
Material opened before both conditions in 7.1 were met goes on hold.
7.4
A kit cut from thawed material and not put in a freezer since needs no thaw.
8. Return to freezer
8.1
A package may go back in a freezer only if all of these are true:
a. no part of it has been laid on a tool;
b. if it was opened, it has been resealed with new desiccant;
c.
its storage life has not ended;
d. the handling life left at the time of return is at least the thaw time in Table 2 plus 24 hours.
8.2
WMS 23-20 sheet packs shall not be returned once opened.
8.3
Material that does not meet 8.1 d. or 8.2 may still be used within its limits. Keep it out of the freezer,
tell Material Control how many hours are left, and do not scrap it.
9. Storage life extension
9.1
M&P may extend storage life once, after retest. Extended packages carry a blue label with a new
date, which replaces the manufacturer’s date.
9.2
Extension does not reset out-time.
9.3
For WMS 23-05, 23-07 and 23-20, an extended package has half the handling life in Table 1.
Mechanical life does not change. Other materials keep both limits.
10. Hold
10.1
Put material on hold when a handling life, mechanical life or storage life has passed without the
required event, when 7.3 applies, or when a limit cannot be shown to be met.

--- page 4 of 5 ---
Wando Aerostructures, Inc.   Charleston, SC
PS-4417 Rev K
Controlled document. Effective 3 November 2025
Page 4
10.2
Fill in a red WA-1199 tag. Call Material Control, ext. 4410, when staffed. At all other times call the
shift quality inspector, ext. 4475.
10.3
Material not yet laid is bagged and put on the hold shelf in freezer F-4, whatever section 8 says, so
that it does not age further while it waits. A laid-up part stays on its tool under vacuum.
10.4
Do not cut up, strip or throw away held material. Hold is not scrap.
11. Records
11.1
The WA-1187 card is the record of out-time. It travels with the package and is filed with the job
traveler when the package is used up. No other list, screen or calculator replaces it.
11.2
Corrections are a single line through the error, initialed and dated.
Table 1. Life limits
Material
Description
Storage life at
10°F or colder,
months
Handling
life, h
Mechanical
life, h
WMS 21-10
Carbon/epoxy unidirectional tape, 350°F cure
12
240
720
WMS 21-14
Carbon/epoxy plain weave fabric, 350°F cure
12
240
504
WMS 21-30
Glass/phenolic fabric, interiors
6
120
240
WMS 21-40
Glass/epoxy fabric, 350°F cure
12
240
480
WMS 21-55
Carbon/bismaleimide (BMI) tape
6
96
336
WMS 23-05
Film adhesive, 350°F cure
6
240
360
WMS 23-07
Film adhesive, 250°F cure
6
120
240
WMS 23-20
Foaming core splice adhesive
6
72
144
WMS 25-02
Surfacing film with copper mesh
6
120
240
Table 2. Minimum thaw time, sealed, at 65 to 75°F
Package
Net weight
Hours
Roll, prepreg
Over 60 lb
14
Roll, prepreg
25 to 60 lb
10
Roll, prepreg
Under 25 lb
6
Kit
Over 10 lb
5
Kit
10 lb or less
3
Film roll (WMS 23-05, 23-07, 25-02)
Any
4
Sheet pack (WMS 23-20)
Any
2

--- page 5 of 5 ---
Wando Aerostructures, Inc.   Charleston, SC
PS-4417 Rev K
Controlled document. Effective 3 November 2025
Page 5
Appendix A. Worked example
WMS 21-40 kit K-4902, 8 lb, cut from roll R-9921.
Entry
Time
Hours counted
Roll earlier total, stamped
41
Roll out
Mon 10 Nov 22:20
Kit cut from roll
Tue 11 Nov 06:00
7 h 40 min, count 8
Kit card opens at
49
Kit into F-2
Tue 11 Nov 09:15
3 h 15 min, count 4
Kit out of F-2
Thu 13 Nov 05:00
total so far 53
Handling life 240 h, less 53, leaves 187 h from Thu 13 Nov 05:00. Last ply by Fri 21 Nov 00:00.
Mechanical life 480 h, less 53, leaves 427 h. Cure start by Mon 1 Dec 00:00. Bag may be opened from Thu
13 Nov 08:00 if it is dry.
Revision history
Rev
Date
Change
H
12 Feb 2024
Added WMS 25-02.
J
9 Dec 2024
Load probes fitted in all freezers. Excursions now taken from load probe (5.3, 5.4).
K
3 Nov 2025
Kit rule reworded (6.4). Return limit changed from a flat 24 h to thaw time plus 24 h (8.1 d).
Extended adhesive limit added (9.3).
```

## RE\_out-time\_checker\_requests.eml

[Open the file](inputs/RE_out-time_checker_requests.eml) · email, 4 KB

```
From: Jacqueline Russell <jrussell@wandoaerostructures.com>
To: Technical Training <techtraining@wandoaerostructures.com>
Cc: Abigail Ramos <aramos@wandoaerostructures.com>
Date: Thu, 16 Apr 2026 08:52:11 -0400
Subject: FW: RE: out-time checker, what people want in it

Forwarding the whole thread so it is in the work order. Nothing in here has been agreed.

Jacqueline Russell
Technical Training

-----Original Message-----
From: Glenda Morrison
Sent: Thursday, April 16, 2026 8:05 AM
To: Abigail Ramos; Timothy Ruiz; Eric Ferguson; Stephanie Henry; Tuan Hawkins; Carol Tanaka
Subject: RE: RE: out-time checker, what people want in it

I don't keep a list of excursions. The yellow notice goes on the door and comes down after two
weeks, and I add the hours when I stamp. I ran the probe export from January 1 to this morning's
date so whoever builds this can pull them out. It is every 15 minutes for four freezers, sorry.

The 20 cards for the release check are typed up as written, mistakes included. Parent roll cards
are in there for the kits.

Glenda Morrison, Material Control, ext. 4410

-----Original Message-----
From: Timothy Ruiz
Sent: Wednesday, April 15, 2026 1:31 AM
To: Abigail Ramos; Eric Ferguson; Stephanie Henry; Glenda Morrison; Tuan Hawkins; Carol Tanaka
Subject: RE: out-time checker, what people want in it

From 2nd shift:
1. One big green or red screen. They should see it from the tool without reading anything.
2. A lead override. At 2 a.m. there is no M&P and no Material Control. If the tool says no by an
   hour and I know the material is fine I need a code to turn it green so the crew can keep going.
3. Let them just key the last total on the card. Nobody is going to type in a whole card.
4. Remember the last roll so the next person doesn't start over.

Timothy Ruiz, Layup, 2nd shift

-----Original Message-----
From: Eric Ferguson
Sent: Tuesday, April 14, 2026 4:40 PM
To: Abigail Ramos; Timothy Ruiz; Stephanie Henry; Glenda Morrison; Tuan Hawkins; Carol Tanaka
Subject: RE: out-time checker, what people want in it

Quality needs the spec revision and paragraph behind every answer, and the hours shown line by
line so an inspector can follow it. The card stays the record. I'd like every line of the card
entered every time, so we know it has been re-added.

Also: if the tool is ever wrong in the direction of saying yes, I will have it taken down that day.

Eric Ferguson, Quality Engineering, ext. 4471

-----Original Message-----
From: Carol Tanaka
Sent: Tuesday, April 14, 2026 3:12 PM
To: Abigail Ramos; Stephanie Henry; Eric Ferguson; Timothy Ruiz; Glenda Morrison; Tuan Hawkins
Subject: RE: out-time checker, what people want in it

From training compliance: please put a short lesson on out-time at the front, five or six screens,
with a three question quiz they pass before the checker opens. That would give us a training
record for the corrective action.

Carol Tanaka, Training Compliance

-----Original Message-----
From: Stephanie Henry
Sent: Tuesday, April 14, 2026 1:47 PM
To: Abigail Ramos; Eric Ferguson; Timothy Ruiz; Glenda Morrison; Tuan Hawkins; Carol Tanaka
Subject: RE: out-time checker, what people want in it

Limits are in Rev K and the departure list dated the 13th. Please don't copy them from anywhere
else. The posters in building 5 are still Rev J.

I'd rather it said hold when it can't tell than guessed. I would also rather it didn't say hold
when it doesn't have to. Half of what reaches me on hold is good material, and it ages while it
waits for me.

Stephanie Henry, M&P, ext. 4460

-----Original Message-----
From: Abigail Ramos
Sent: Tuesday, April 14, 2026 11:20 AM
To: Eric Ferguson; Stephanie Henry; Timothy Ruiz; Glenda Morrison; Tuan Hawkins; Carol Tanaka
Subject: out-time checker, what people want in it

I'm asking Technical Training to build an out-time checker for the layup tablets. Send me what you
need from it by tomorrow and I'll put it in the work order.

Abigail Ramos, Layup Operations, ext. 4420
```

## WA-1187\_card\_R-10455.png

[Open the file](inputs/WA-1187_card_R-10455.png) · picture, 389 KB

Picture, 1512 x 1076 pixels (389 KB).

## floor\_observation\_notes\_Mar2026.docx

[Open the file](inputs/floor_observation_notes_Mar2026.docx) · Word document, 37 KB

#### Floor observation: out-time cards in layup

Linh Rivera, Technical Training. Three visits: Tue 24 March 2nd shift, Thu 26 March 1st shift, Sat 28 March weekend crew. Buildings 2 and 5. I watched 31 card checks by 14 technicians and went through the 40 cards that were on the racks on the 26th.

##### What people do at the rack

They pull the package, hold the card in one hand and look at the last number in the Total column. If it is below the handling life they know by heart, they go. In 31 checks nobody re-added a card. Four people looked at the stamp. Two people checked whether the job would finish in time, both cell leads.

The tablet is on a fixed stand at arm’s length, about chest height. They tap with the free hand, or a knuckle. Nitrile gloves always, cut gloves over them in the cutting room. Two people took a glove off to use the tablet and had to re-glove before touching material.

##### Timing

I had six technicians enter card data on a blank form on the tablet, gloves on. Averages:

| Action                                                            | Seconds |
|-------------------------------------------------------------------|---------|
| Read a short question and tap one of a few large buttons          | 3       |
| Type an hours total on the on-screen keyboard                     | 6       |
| Type one date and time on the on-screen keyboard                  | 12      |
| Find the right line on a card                                     | 4       |
| Tap the wrong thing and fix it (about 1 in 9 taps on small links) | 8       |

People gave up at about 90 seconds and asked somebody instead.

##### The 40 cards

- Median 8 lines, longest 15. The open line, where the package is out now, is included.

- Lines after the last MC stamp, open line included: median 2, most 5. 1st shift cards mostly have 1.

- I re-added all 40 with Glenda Morrison. Every stamped total was right. 11 of the 27 cards with unstamped totals were wrong, most of them low.

- Six kit cards had no roll hours on them. The roll card was stapled behind on four of the six.

- Three cards had a return or removal time missing.

- Most parts use one or two materials. Core panels use four or five.

##### Things people said

- “Two-forty and it’s trash. Doesn’t matter if it’s on the tool.” (2nd shift, 11 years)

- “If the bag feels warm you can open it.” (weekend crew)

- “I don’t know how many hours is left. I want to know is it Thursday or is it Friday.” (1st shift)

- “The last guy’s stuff is always still on the screen.” (about the tooling tablet page)

- “If I don’t know something it makes me put something, so I put zero.” (same page)

- “When it says no, then what? I’m standing there with a roll.” (2nd shift)

##### Who to ask, as it works now

On 1st shift they walk to Material Control. After 14:30 and on weekends most said they ask the cell lead. Only three of nine knew the inspector’s extension.

##### Other

- On Saturday F-2’s recorder was blank for part of the afternoon. Glenda dealt with it on Monday.

- Card times are written 24-hour on 1st shift and both ways on 2nd.

- Technicians call it the “hours card”, never “WA-1187”. Nobody used the words “mechanical life”. They say “time to cook”.

## freezer\_probe\_export\_20260101-20260416.csv

[Open the file](inputs/freezer_probe_export_20260101-20260416.csv) · CSV table, 1.3 MB

| timestamp\_site\_local | freezer | air\_probe\_F | load\_probe\_F | status |
|---|---|---|---|---|
| 2026-01-01 00:00 | F-1 | -4.5 | -1.6 | OK |
| 2026-01-01 00:00 | F-2 | -1.2 | -0.6 | OK |
| 2026-01-01 00:00 | F-3 | 1.1 | 1.3 | OK |
| 2026-01-01 00:00 | F-4 | -1.5 | -1.6 | OK |
| 2026-01-01 00:15 | F-1 | -1.2 | -1.4 | OK |
| 2026-01-01 00:15 | F-2 | -4.6 | -1.3 | OK |
| 2026-01-01 00:15 | F-3 | -0.8 | 0.5 | OK |
| 2026-01-01 00:15 | F-4 | -5.1 | -1.5 | OK |
| 2026-01-01 00:30 | F-1 | -2.6 | -1.9 | OK |
| 2026-01-01 00:30 | F-2 | -1.7 | -1.1 | OK |
| 2026-01-01 00:30 | F-3 | -2.2 | 1.1 | OK |
| 2026-01-01 00:30 | F-4 | -4.3 | -2.0 | OK |
| 2026-01-01 00:45 | F-1 | -1.1 | -2.2 | OK |
| 2026-01-01 00:45 | F-2 | -7.3 | -0.9 | OK |
| 2026-01-01 00:45 | F-3 | -2.7 | 1.6 | OK |
| 2026-01-01 00:45 | F-4 | -2.6 | -1.0 | OK |
| 2026-01-01 01:00 | F-1 | -1.1 | -2.1 | OK |
| 2026-01-01 01:00 | F-2 | -5.3 | -0.5 | OK |
| 2026-01-01 01:00 | F-3 | 0.9 | 0.9 | OK |
| 2026-01-01 01:00 | F-4 | -3.5 | -1.1 | OK |
| 2026-01-01 01:15 | F-1 | -5.1 | -1.8 | OK |
| 2026-01-01 01:15 | F-2 | -4.0 | -0.6 | OK |
| 2026-01-01 01:15 | F-3 | 3.3 | 1.5 | OK |
| 2026-01-01 01:15 | F-4 | -2.8 | -1.6 | OK |
| 2026-01-01 01:30 | F-1 | -1.0 | -2.1 | OK |
| 2026-01-01 01:30 | F-2 | -0.7 | -1.0 | OK |
| 2026-01-01 01:30 | F-3 | 0.3 | 0.9 | OK |
| 2026-01-01 01:30 | F-4 | -2.4 | -1.0 | OK |
| 2026-01-01 01:45 | F-1 | -4.9 | -2.7 | OK |
| 2026-01-01 01:45 | F-2 | -4.7 | -1.2 | OK |
| 2026-01-01 01:45 | F-3 | 0.4 | 1.4 | OK |
| 2026-01-01 01:45 | F-4 | -2.7 | -1.1 | OK |
| 2026-01-01 02:00 | F-1 | -2.5 | -2.5 | OK |
| 2026-01-01 02:00 | F-2 | -3.4 | -0.2 | OK |
| 2026-01-01 02:00 | F-3 | -0.2 | 1.1 | OK |
| 2026-01-01 02:00 | F-4 | -5.0 | -1.6 | OK |
| 2026-01-01 02:15 | F-1 | -1.5 | -2.5 | OK |
| 2026-01-01 02:15 | F-2 | 1.1 | -0.3 | OK |
| 2026-01-01 02:15 | F-3 | 1.5 | 0.3 | OK |
| 2026-01-01 02:15 | F-4 | -5.5 | -1.4 | OK |
| 2026-01-01 02:30 | F-1 | -4.0 | -2.3 | OK |
| 2026-01-01 02:30 | F-2 | -1.7 | -1.6 | OK |
| 2026-01-01 02:30 | F-3 | -0.8 | 0.5 | OK |
| 2026-01-01 02:30 | F-4 | -4.0 | -1.3 | OK |
| 2026-01-01 02:45 | F-1 | -2.6 | -2.0 | OK |
| 2026-01-01 02:45 | F-2 | -2.0 | -1.1 | OK |
| 2026-01-01 02:45 | F-3 | 2.4 | 0.9 | OK |
| 2026-01-01 02:45 | F-4 | -2.3 | -1.3 | OK |
| 2026-01-01 03:00 | F-1 | -3.7 | -2.7 | OK |
| 2026-01-01 03:00 | F-2 | -0.2 | -0.3 | OK |
| 2026-01-01 03:00 | F-3 | -0.6 | 1.6 | OK |
| 2026-01-01 03:00 | F-4 | -2.4 | -1.2 | OK |
| 2026-01-01 03:15 | F-1 | -2.5 | -2.3 | OK |
| 2026-01-01 03:15 | F-2 | -0.8 | 0.3 | OK |
| 2026-01-01 03:15 | F-3 | -0.7 | 1.3 | OK |
| 2026-01-01 03:15 | F-4 | 21.2 | 0.0 | DEFROST |
| 2026-01-01 03:30 | F-1 | -4.2 | -1.7 | OK |
| 2026-01-01 03:30 | F-2 | -2.4 | -1.2 | OK |
| 2026-01-01 03:30 | F-3 | 0.2 | 1.1 | OK |

… (40,314 more rows in the original file)

## release\_check\_cards.xlsx

[Open the file](inputs/release_check_cards.xlsx) · Excel workbook, 17 KB

**Sheet: Checks**

| No. | Question | Check as of | Job or part | Card(s) | Planned last ply | Planned start of cure | Tool answer | Last ply by | Cure started by | What the technician is told to do next |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Can I lay this up now? | 2026-04-14 07:30 | Ply package, inboard flap skin 4471-21 LH | R-10418 | 2026-04-16 13:00 | 2026-04-17 04:00 |   |   |   |   |
| 2 | Can I lay this up now? | 2026-04-14 09:00 | Access door 4480-07, 2 of 3 | K-5530 | 2026-04-15 11:00 | 2026-04-16 02:00 |   |   |   |   |
| 3 | Can I lay this up now? | 2026-04-14 07:00 | Fairing 4466-03 | R-10502 | 2026-04-14 22:00 | 2026-04-15 18:00 |   |   |   |   |
| 4 | Can I lay this up now? | 2026-04-14 12:30 | Spar web doubler 4471-58 | R-10296 | 2026-04-15 13:30 | 2026-04-15 23:00 |   |   |   |   |
| 5 | Is the laid-up part good for its slot? | 2026-04-14 10:00 | Rib 4471-33 RH, bagged on tool T-118 | R-10440 |   | 2026-04-16 06:00 |   |   |   |   |
| 6 | Is the laid-up part good for its slot? | 2026-04-14 14:45 | Outboard flap panel 4472-01 LH, honeycomb core, bagged on tool T-204 | R-10521, R-10488, R-10509, P-2207 |   | 2026-04-15 18:00 |   |   |   |   |
| 7 | Can I lay this up now? | 2026-04-14 09:00 | Nacelle chine bond 4490-12 | R-10455 | 2026-04-15 21:00 | 2026-04-16 09:00 |   |   |   |   |
| 8 | Can I lay this up now? | 2026-04-14 12:30 | Radome blank 4466-11 | R-10431 | 2026-04-16 09:00 | 2026-04-17 02:00 |   |   |   |   |
| 9 | Can this go back in the freezer? | 2026-04-14 15:20 | Left over after 4471-21 RH | R-10361 |   |   |   |   |   |   |
| 10 | Can I lay this up now? | 2026-04-14 09:10 | Stringer run-out 4471-72 | K-5541 | 2026-04-14 21:00 | 2026-04-15 19:00 |   |   |   |   |
| 11 | Can I lay this up now? | 2026-04-14 10:15 | Bonded bracket set 4490-31 | R-10244 | 2026-04-14 23:00 | 2026-04-15 20:00 |   |   |   |   |
| 12 | Can I lay this up now? | 2026-04-15 16:30 | Exhaust shroud 4495-02 | R-10533 | 2026-04-17 22:00 | 2026-04-30 15:00 |   |   |   |   |
| 13 | Is the laid-up part good for its slot? | 2026-04-14 13:40 | Interior close-out 4455-19, bagged on tool T-087 | R-10310 |   | 2026-04-18 02:00 |   |   |   |   |
| 14 | Can I lay this up now? | 2026-04-14 07:15 | Access door 4480-07, 3 of 3 | K-5602 | 2026-04-17 15:00 | 2026-04-18 10:00 |   |   |   |   |
| 15 | Can this go back in the freezer? | 2026-04-14 11:05 | Left over after 4472-01 RH | P-2211 |   |   |   |   |   |   |
| 16 | Is the laid-up part good for its slot? | 2026-04-14 08:45 | Lower fairing 4466-08, bagged on tool T-131 | R-10515, R-10493 |   | 2026-04-15 06:00 |   |   |   |   |
| 17 | Can I lay this up now? | 2026-04-14 10:00 | Rib cap 4471-35 | K-5588 | 2026-04-15 15:00 | 2026-04-16 11:00 |   |   |   |   |
| 18 | Is the laid-up part good for its slot? | 2026-04-14 16:20 | Interior panel 4455-26, bagged on tool T-092 | R-10526 |   | 2026-04-16 14:00 |   |   |   |   |
| 19 | Is the laid-up part good for its slot? | 2026-04-14 16:25 | Interior panel 4455-27, bagged on tool T-093 | R-10527 |   | 2026-04-16 14:00 |   |   |   |   |
| 20 | Can this go back in the freezer? | 2026-04-14 13:50 | Left over after 4490-28 | R-10498 |   |   |   |   |   |   |

**Sheet: Cards**

| No. | Card | Role | Material | Batch | Package | Net weight, lb | Label expiry | Extension label | Received into freezer | First freezer | Cut from roll | Cut at | Bag opened | Outside of bag | Last ply placed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R-10418 | On the bench | WMS 21-10 | 7F2231 | Roll, prepreg | 64.5 | 2026-09-22 |   | 2026-01-06 11:20 | F-1 |   |   | Still sealed | Dry |   |
| 2 | R-10377 | Parent roll card | WMS 21-14 | FB60812 | Roll, prepreg | 22 | 2026-10-30 |   | 2026-01-08 13:10 | F-3 |   |   |   |   |   |
| 2 | K-5530 | On the bench | WMS 21-14 | FB60812 / R-10377 | Kit | 9.2 | 2026-10-30 |   |   |   | R-10377 | 2026-03-26 02:40 | Still sealed | Dry |   |
| 3 | R-10502 | On the bench | WMS 21-40 | GE118-904 | Roll, prepreg | 62 | 2027-01-18 |   | 2026-02-02 13:40 | F-4 |   |   | Still sealed | Dry |   |
| 4 | R-10296 | On the bench | WMS 21-14 | FB60655 | Roll, prepreg | 18.4 | 2026-07-11 |   | 2026-01-05 10:15 | F-4 |   |   | Still sealed | Dry |   |
| 5 | R-10440 | On the bench | WMS 21-10 | 7F2233 | Roll, prepreg | 41 | 2026-11-04 |   | 2026-01-20 12:40 | F-2 |   |   | Laid |   | 2026-04-09 14:20 |
| 6 | R-10521 | On the bench | WMS 25-02 | SF-0331 | Film roll | 12 | 2026-08-30 |   | 2026-03-02 13:30 | F-4 |   |   | Laid |   | 2026-04-09 10:00 |
| 6 | R-10488 | On the bench | WMS 21-10 | 7F2240 | Roll, prepreg | 66 | 2026-12-12 |   | 2026-01-27 12:00 | F-1 |   |   | Laid |   | 2026-04-12 09:30 |
| 6 | R-10509 | On the bench | WMS 23-05 | FA5-2217 | Film roll | 8 | 2026-08-15 |   | 2026-02-10 11:40 | F-2 |   |   | Laid |   | 2026-04-12 15:45 |
| 6 | P-2207 | On the bench | WMS 23-20 | CS20-0118 | Sheet pack | 2.4 | 2026-07-09 |   | 2026-03-09 10:30 | F-4 |   |   | Laid |   | 2026-04-10 18:10 |
| 7 | R-10455 | On the bench | WMS 23-05 | FA5-2209 | Film roll | 6.5 | 2026-06-30 |   | 2026-01-22 12:30 | F-3 |   |   | Still sealed | Dry |   |
| 8 | R-10431 | On the bench | WMS 21-40 | GE118-877 | Roll, prepreg | 38.5 | 2026-12-02 |   | 2026-01-14 13:00 | F-2 |   |   | Still sealed | Dry |   |
| 9 | R-10361 | On the bench | WMS 21-10 | 7F2228 | Roll, prepreg | 71 | 2026-08-19 |   | 2026-01-05 13:30 | F-1 |   |   | 2026-04-13 20:15 |   |   |
| 10 | R-10402 | Parent roll card | WMS 21-10 | 7F2216 | Roll, prepreg | 12 | 2026-09-03 |   | 2026-01-08 10:10 | F-1 |   |   |   |   |   |
| 10 | K-5541 | On the bench | WMS 21-10 | 7F2216 / R-10402 | Kit | 14 | 2026-09-03 |   |   |   | R-10402 | 2026-03-25 19:45 | Still sealed | Dry |   |
| 11 | R-10244 | On the bench | WMS 23-07 | FA7-1180 | Film roll | 5.1 | 2026-03-31 | 2026-07-31 | 2026-01-05 11:00 | F-2 |   |   | Still sealed | Dry |   |
| 12 | R-10533 | On the bench | WMS 21-55 | BT-4410 | Roll, prepreg | 31 | 2026-09-10 |   | 2026-03-24 09:40 | F-1 |   |   | Still sealed | Dry |   |
| 13 | R-10310 | On the bench | WMS 21-30 | PH-7702 | Roll, prepreg | 29 | 2026-04-17 |   | 2026-01-05 14:30 | F-4 |   |   | Laid |   | 2026-04-14 11:10 |
| 14 | R-10470 | Parent roll card | WMS 21-14 | FB60840 | Roll, prepreg | 47 | 2026-12-20 |   | 2026-01-27 12:45 | F-2 |   |   |   |   |   |
| 14 | K-5602 | On the bench | WMS 21-14 | FB60840 / R-10470 | Kit | 6.3 | 2026-12-20 |   |   |   | R-10470 | 2026-04-14 06:30 | Still sealed | Dry |   |
| 15 | P-2211 | On the bench | WMS 23-20 | CS20-0122 | Sheet pack | 3.1 | 2026-07-30 |   | 2026-03-23 10:30 | F-3 |   |   | 2026-04-14 08:15 |   |   |
| 16 | R-10515 | On the bench | WMS 25-02 | SF-0327 | Film roll | 9 | 2026-08-09 |   | 2026-02-24 13:30 | F-1 |   |   | Laid |   | 2026-04-12 13:25 |
| 16 | R-10493 | On the bench | WMS 21-40 | GE118-899 | Roll, prepreg | 44 | 2026-12-28 |   | 2026-02-02 14:00 | F-4 |   |   | Laid |   | 2026-04-13 21:20 |
| 17 | R-10428 | Parent roll card | WMS 21-14 | FB60829 | Roll, prepreg | 35 | 2026-11-18 |   | 2026-01-13 10:10 | F-3 |   |   |   |   |   |
| 17 | K-5588 | On the bench | WMS 21-14 | FB60829 / R-10428 | Kit | 12.6 | 2026-11-18 |   |   |   | R-10428 | 2026-04-07 14:50 | 2026-04-14 08:10 |   |   |
| 18 | R-10526 | On the bench | WMS 21-30 | PH-7719 | Roll, prepreg | 26 | 2026-08-28 |   | 2026-03-03 12:50 | F-4 |   |   | Laid |   | Not written on traveler |
| 19 | R-10527 | On the bench | WMS 21-30 | PH-7719 | Roll, prepreg | 27.5 | 2026-08-28 |   | 2026-03-03 12:50 | F-1 |   |   | Laid |   | Not written on traveler |
| 20 | R-10498 | On the bench | WMS 23-07 | FA7-1204 | Film roll | 7 | 2026-07-22 |   | 2026-02-03 12:00 | F-4 |   |   | 2026-04-14 09:05 |   |   |

… (more columns in the original file)

**Sheet: Card lines**

| No. | Card | Line | Out | In | Into freezer | Total written, h | MC stamp | Where used, remarks |
|---|---|---|---|---|---|---|---|---|
| 1 | R-10418 | 1 | 2026-01-05 23:30 | 2026-01-06 11:20 | F-1 | 12 | MC 1/6 11:32 GM | Receiving insp. |
| 1 | R-10418 | 2 | 2026-02-03 06:05 | 2026-02-03 13:45 | F-1 | 20 | MC 2/3 13:57 GM | Cell 2 |
| 1 | R-10418 | 3 | 2026-03-05 05:50 | 2026-03-06 07:35 | F-1 | 46 | MC 3/6 07:47 GM | Cell 2 |
| 1 | R-10418 | 4 | 2026-03-23 10:15 | 2026-03-24 06:10 | F-1 | 71 | MC 3/24 06:22 GM | Cell 4, incl. 5 h F-1 notice 3/17 |
| 1 | R-10418 | 5 | 2026-04-13 15:00 |   |   |   |   | Cell 2 |
| 2 | R-10377 | 1 | 2026-01-08 01:30 | 2026-01-08 13:10 | F-3 | 12 | MC 1/8 13:22 GM | Receiving insp. |
| 2 | R-10377 | 2 | 2026-01-20 05:55 | 2026-01-21 13:45 | F-3 | 44 | MC 1/21 13:57 GM | Cell 1 |
| 2 | R-10377 | 3 | 2026-02-10 05:00 | 2026-02-12 12:45 | F-3 | 100 | MC 2/12 12:57 GM | Cell 3 |
| 2 | R-10377 | 4 | 2026-03-10 22:30 | 2026-03-12 13:25 | F-3 | 151 | MC 3/12 13:37 GM | Cell 1, incl. 12 h F-3 notice 2/28 |
| 2 | R-10377 | 5 | 2026-03-24 14:00 |   |   |   |   | Cutting, all remaining cut to kits |
| 2 | K-5530 | 1 | 2026-03-26 02:40 | 2026-03-27 00:25 | F-2 | 22 |   | Cut, staged, frozen |
| 2 | K-5530 | 2 | 2026-04-14 05:00 |   |   |   |   | Cell 3 |
| 3 | R-10502 | 1 | 2026-02-02 03:00 | 2026-02-02 13:40 | F-4 | 11 | MC 2/2 13:52 GM | Receiving insp. |
| 3 | R-10502 | 2 | 2026-02-26 06:10 | 2026-02-27 12:55 | F-4 | 42 | MC 2/27 13:07 GM | Cell 5 |
| 3 | R-10502 | 3 | 2026-04-13 22:30 |   |   |   |   | Cell 5 |
| 4 | R-10296 | 1 | 2026-01-04 23:00 | 2026-01-05 10:15 | F-4 | 12 | MC 1/5 10:27 GM | Receiving insp. |
| 4 | R-10296 | 2 | 2026-01-13 06:00 | 2026-01-15 13:40 | F-4 | 68 | MC 1/15 13:52 GM | Cell 2 |
| 4 | R-10296 | 3 | 2026-02-03 05:45 | 2026-02-06 13:35 | F-4 | 148 | MC 2/6 13:47 GM | Cell 2, tool repair |
| 4 | R-10296 | 4 | 2026-03-10 22:00 | 2026-03-12 12:30 | F-4 | 187 | MC 3/12 12:42 GM | Cell 6 |
| 4 | R-10296 | 5 | 2026-03-31 15:20 | 2026-04-01 02:55 | F-4 | 197 |   | Cell 6 |
| 4 | R-10296 | 6 | 2026-04-14 06:00 |   |   |   |   | Cell 2 |
| 5 | R-10440 | 1 | 2026-01-20 01:50 | 2026-01-20 12:40 | F-2 | 11 | MC 1/20 12:52 GM | Receiving insp. |
| 5 | R-10440 | 2 | 2026-02-17 06:00 | 2026-02-18 11:40 | F-2 | 41 | MC 2/18 11:52 GM | Cell 1 |
| 5 | R-10440 | 3 | 2026-03-11 04:30 | 2026-03-11 23:20 | F-1 | 60 |   | Cell 1 |
| 5 | R-10440 | 4 | 2026-04-02 08:00 |   |   |   |   | Cell 1 |
| 6 | R-10521 | 1 | 2026-03-02 09:00 | 2026-03-02 13:30 | F-4 | 5 | MC 3/2 13:42 GM | Receiving insp. |
| 6 | R-10521 | 2 | 2026-03-17 06:00 | 2026-03-19 13:50 | F-4 | 61 | MC 3/19 14:02 GM | Cell 4 |
| 6 | R-10521 | 3 | 2026-03-31 07:50 | 2026-03-31 12:35 | F-4 | 66 | MC 3/31 12:47 GM | Cell 4 |
| 6 | R-10521 | 4 | 2026-04-08 14:00 |   |   |   |   | Cell 4 |
| 6 | R-10488 | 1 | 2026-01-27 01:10 | 2026-01-27 12:00 | F-1 | 11 | MC 1/27 12:12 GM | Receiving insp. |
| 6 | R-10488 | 2 | 2026-03-18 06:00 | 2026-03-19 13:40 | F-1 | 48 | MC 3/19 13:52 GM | Cell 4, incl. 5 h F-1 notice 3/17 |
| 6 | R-10488 | 3 | 2026-04-08 18:30 |   |   |   |   | Cell 4 |
| 6 | R-10509 | 1 | 2026-02-10 06:00 | 2026-02-10 11:40 | F-2 | 6 | MC 2/10 11:52 GM | Receiving insp. |
| 6 | R-10509 | 2 | 2026-03-31 06:05 | 2026-03-31 13:50 | F-2 | 21 | MC 3/31 14:02 GM | Cell 4, incl. 7 h F-2 notice 3/28 |
| 6 | R-10509 | 3 | 2026-04-09 12:00 |   |   |   |   | Cell 4 |
| 6 | P-2207 | 1 | 2026-03-09 07:00 | 2026-03-09 10:30 | F-4 | 4 | MC 3/9 10:42 GM | Receiving insp. |
| 6 | P-2207 | 2 | 2026-04-07 06:00 | 2026-04-07 08:40 | F-4 | 22 | MC 4/7 08:52 GM | Cell 4, not opened, incl. 15 h F-4 notice 4/4 |
| 6 | P-2207 | 3 | 2026-04-10 06:00 |   |   |   |   | Cell 4 |
| 7 | R-10455 | 1 | 2026-01-22 08:45 | 2026-01-22 12:30 | F-3 | 4 | MC 1/22 12:42 GM | Receiving insp. |
| 7 | R-10455 | 2 | 2026-02-09 06:00 | 2026-02-12 13:35 | F-3 | 84 | MC 2/12 13:47 GM | Cell 6 |
| 7 | R-10455 | 3 | 2026-03-09 05:45 | 2026-03-11 06:25 | F-3 | 145 | MC 3/11 06:37 GM | Cell 6, incl. 12 h F-3 notice 2/28 |
| 7 | R-10455 | 4 | 2026-03-24 22:05 | 2026-03-26 00:55 | F-3 | 172 |   | Cell 4 |
| 7 | R-10455 | 5 | 2026-04-08 06:00 | 2026-04-09 05:00 | F-3 | 195 |   | Cell 6 |
| 7 | R-10455 | 6 | 2026-04-14 04:00 |   |   |   |   | Cell 6 |
| 8 | R-10431 | 1 | 2026-01-13 23:15 | 2026-01-14 13:00 | F-2 | 14 | MC 1/14 13:12 GM | Receiving insp. |
| 8 | R-10431 | 2 | 2026-02-11 06:00 | 2026-02-11 13:50 | F-2 | 22 | MC 2/11 14:02 GM | Cell 5 |
| 8 | R-10431 | 3 | 2026-03-24 06:00 | 2026-03-26 13:45 | F-2 | 78 | MC 3/26 13:57 GM | Cell 5 |
| 8 | R-10431 | 4 | 2026-03-29 22:00 | 2026-03-30 00:40 | F-2 | 81 |   | Cell 5, not used |
| 8 | R-10431 | 5 | 2026-04-01 22:00 |   | F-2 | 90 |   | Cell 5, return not written |
| 8 | R-10431 | 6 | 2026-04-03 06:00 | 2026-04-03 15:10 | F-2 | 100 |   | Cell 5 |
| 8 | R-10431 | 7 | 2026-04-14 02:00 |   |   |   |   | Cell 5 |
| 9 | R-10361 | 1 | 2026-01-05 02:00 | 2026-01-05 13:30 | F-1 | 12 | MC 1/5 13:42 GM | Receiving insp. |
| 9 | R-10361 | 2 | 2026-01-27 06:00 | 2026-01-29 13:50 | F-1 | 68 | MC 1/29 14:02 GM | Cell 2 |
| 9 | R-10361 | 3 | 2026-02-17 05:30 | 2026-02-19 14:15 | F-1 | 125 | MC 2/19 14:27 GM | Cell 2 |
| 9 | R-10361 | 4 | 2026-03-26 06:00 | 2026-03-27 13:40 | F-1 | 162 | MC 3/27 13:52 GM | Cell 2, incl. 5 h F-1 notice 3/17 |
| 9 | R-10361 | 5 | 2026-04-07 21:30 | 2026-04-08 05:15 | F-1 | 160 |   | Cell 2 |
| 9 | R-10361 | 6 | 2026-04-13 06:00 |   |   |   |   | Cell 2 |
| 10 | R-10402 | 1 | 2026-01-07 22:00 | 2026-01-08 10:10 | F-1 | 13 | MC 1/8 10:22 GM | Receiving insp. |
| 10 | R-10402 | 2 | 2026-02-04 06:00 | 2026-02-06 13:30 | F-1 | 69 | MC 2/6 13:42 GM | Cell 3 |

… (44 more rows in the original file)
