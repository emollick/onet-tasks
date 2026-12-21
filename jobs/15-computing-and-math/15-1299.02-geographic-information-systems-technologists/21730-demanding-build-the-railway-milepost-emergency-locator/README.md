# Build the railway milepost emergency locator

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21730

> **O\*NET task:** Document, design, code, or test Geographic Information Systems (GIS) models, internet mapping solutions, or other applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build, test and document an offline web map that turns a radioed milepost or crossing number into a location and the right 911 center. |
|:---|:---|
| Employer (invented) | Red River & Lake Western Railway, Minneapolis, MN |
| To hand over | Single-file HTML web map, two CSV test files and a two-page Word handover note |
| Time a person needs from scratch | **56 hours** (three estimates: 50, 56, 56) |
| Left for a person after the AI | **30 minutes**, so 99.1% of a person's time is saved (three judges: nothing, 30 minutes, 30 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Zhou <delia.zhou@rrlwrailway.com>  
> **To:** Carmen Choi <carmen.choi@rrlwrailway.com>  
> **Sent:** Tuesday, May 12, 2026, 8:14 AM  
> **Subject:** FW: Milepost Locator, ready for you
>
> Hi Carmen,
>
> Kathryn's note is below. I'm so glad this one is going to you. The dispatchers have wanted it for years, and it deserves to be done properly.
>
> Everything you need is attached: her requirements, the track centerline, last fall's sign survey, the track chart supplement, the timetable extract, the crossing inventory, the county lines, the 911 list, her test calls and the April hi-rail checks. Please build it, test it, and send me:
>
> 1. `milepost_locator.html`, the finished locator
> 2. `test_results.csv`, her test calls run through it
> 3. `hirail_comparison.csv`, every April stop against the locator
> 4. `handover_note.docx`, two pages at most, addressed to Kathryn
>
> The note should tell her how the testing came out, what her dispatchers need to know before they rely on this, anything she has to decide, and how we keep it current. Write it for a dispatcher, please, not for us.
>
> I'd love to have it by Friday the 22nd. Kathryn and I will both be out on the Chippewa with the bridge crew most of that time, with hardly any signal, so go with your best judgment and tell us in the note what you decided.
>
> Thank you, truly.
>
> Delia
>
> Delia Zhou  
> Manager, GIS and Engineering Records  
> Red River & Lake Western Railway, Minneapolis
>
> ---------- Forwarded message ----------  
> **From:** Kathryn Rodriguez <kathryn.rodriguez@rrlwrailway.com>  
> **To:** Delia Zhou <delia.zhou@rrlwrailway.com>  
> **Cc:** Debra Mendez <debra.mendez@rrlwrailway.com>  
> **Sent:** Monday, May 11, 2026, 4:47 PM  
> **Subject:** Milepost Locator, ready for you
>
> Delia,
>
> Version 1.3 of the requirements is final. Debra and Nancy have both signed off. I wrote the test calls out of the desk logs, so they look the way my people really type at three in the morning.
>
> We go live June 1. After that, when somebody on the radio says "we hit a truck," this is the screen we'll be reading to 911. I'd like to be able to trust it.
>
> Please thank whoever builds it. I owe them a pie.
>
> Kathryn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [911\_centers.xlsx](inputs/911_centers.xlsx) · Excel workbook, 21 KB
- [counties\_corridor.geojson](inputs/counties_corridor.geojson) · map data, 20 KB
- [crossing\_inventory.csv](inputs/crossing_inventory.csv) · CSV table, 15 KB
- [hirail\_checks\_apr2026.xlsx](inputs/hirail_checks_apr2026.xlsx) · Excel workbook, 42 KB
- [milepost\_locator\_requirements\_v1.3.docx](inputs/milepost_locator_requirements_v1.3.docx) · Word document, 39 KB
- [milepost\_signs\_oct2025.csv](inputs/milepost_signs_oct2025.csv) · CSV table, 11 KB
- [test\_calls.csv](inputs/test_calls.csv) · CSV table, 1 KB
- [timetable\_9\_extract.pdf](inputs/timetable_9_extract.pdf) · PDF, 5 KB
- [track\_centerline\_utm15.geojson](inputs/track_centerline_utm15.geojson) · map data, 544 KB
- [track\_chart\_supplement\_2025.pdf](inputs/track_chart_supplement_2025.pdf) · PDF, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gis\_build\_kit/browser\_run.mjs](output/gis_build_kit/browser_run.mjs) · MJS file, 3 KB
- [gis\_build\_kit/build\_locator.py](output/gis_build_kit/build_locator.py) · Python code, 9 KB
- [gis\_build\_kit/locator\_template.html](output/gis_build_kit/locator_template.html) · web page, 39 KB
- [gis\_build\_kit/mile\_lengths.csv](output/gis_build_kit/mile_lengths.csv) · CSV table, 6 KB
- [gis\_build\_kit/README.txt](output/gis_build_kit/README.txt) · text, 1 KB
- [gis\_build\_kit/run\_tests.py](output/gis_build_kit/run_tests.py) · Python code, 4 KB
- [gis\_build\_kit/stations.csv](output/gis_build_kit/stations.csv) · CSV table, 1 KB
- [handover\_note.docx](output/handover_note.docx) · Word document, 39 KB
- [hirail\_comparison.csv](output/hirail_comparison.csv) · CSV table, 7 KB
- [milepost\_locator.html](output/milepost_locator.html) · web page, 79 KB
- [test\_results.csv](output/test_results.csv) · CSV table, 20 KB

gis\_build\_kit/locator\_template.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="gis_build_kit/locator_template.html, page 1" width="420"></a>

milepost\_locator.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="milepost_locator.html, page 1" width="420"></a>

handover\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="handover_note.docx, page 1" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="handover_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia,
>
> The locator is finished and gives all 78 of Kathryn's test calls the kind of answer her requirements ask for. It did not pass her hi-rail acceptance test as written.
>
> | Hi-rail result | Needed | Got |
> |---|---|---|
> | Stops within 100 ft | 95% | 82% (42 of 51) |
> | Stops beyond 300 ft | none | 7, the worst at 646 ft |
>
> All nine misses trace to the milepost that was called in, not to the locator:
> - **Eight are from April 21 on the Chippewa.** The crew set the counter at post 140 and never reset it. It drifted further off each mile, to about 620 feet by 149.42. Measured from post 140 the way the counter did, they all land within 15 feet.
> - **One was at the 156 sign.** That sign stands 640 feet west of milepost 156, as the timetable says.
>
> I recommend going live June 1, provided those nine stops are run again by May 29 and pass. That is Kathryn's decision, and the note puts it to her.
>
> **Before June 1**
> - I tested in Chrome at desk and tablet screen sizes, not in Edge on a dispatch computer or on a real tablet. Nancy should open it on one of each.
> - The 911 numbers were last test-called in early March. Someone should call all ten again.
>
> **My judgment calls** (these are in the note too)
> - Both 911 centers show when a county line is within 300 feet of the place, or within the rounding of the milepost given.
> - MP 96.3 counts as one place, Dovre, where the two subdivisions meet.
> - If the entry can't be read, such as a misspelled subdivision, the screen says TYPE IT AGAIN instead of guessing.
>
> The note is two pages, from Carmen to Kathryn, and dated May 22. The schedule in it for keeping the locator current is my proposal, so please check you agree with who does what.
>
> I also added a small folder, `gis_build_kit`, so our office can rebuild and retest the locator when a source changes. Dispatchers don't need it.
>
> Files are in `output/`:
> - milepost_locator.html
> - test_results.csv
> - hirail_comparison.csv
> - handover_note.docx
> - gis_build_kit/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The locator gives sound places, counties and 911 numbers, and the note openly reports the failed field test and remaining checks. The faults are small: offset sidings, some scrolling, and nearby county lines mentioned rather than double-listed.
- **30 minutes** (counts). Places, counties, phone numbers and test results hold up, and the note is honest about the failed field test. But the emergency map shows four side tracks on the wrong side, against a written requirement, without saying so.
  - Correct how the map draws side tracks: four appear on the wrong side of the main line, and all sit further out than the requirements allow. Then rebuild and recheck. (30 minutes)
- **30 minutes**. Places, counties, 911 numbers and read-aloud sentences held up when tested, and the failed field test is reported honestly. But the map puts some side tracks on the wrong side, breaking a signed requirement without saying so.
  - Correct how side tracks are drawn, since four appear on the wrong side of the main line and break the 15-foot rule, then rebuild and retest the locator. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note promises both 911 centers whenever a county line is within 300 feet. The locator measures along the track, not straight to the line, so places such as Chippewa 178.6, 277 feet from Wilkin County, show only one center. *(does not work)*
2. Sidings are drawn about 75 feet or more from their true position, though the requirements allow 15 feet. Four side tracks, including Macsville, appear on the wrong side of the main line, and the note does not say so. *(does not work)*
3. For some two-place answers, such as "15.2" or "CRW 71.25", the sentence to read to 911 runs off the bottom of the panel on desk and tablet screens. The dispatcher must scroll or press Pick to see it all. *(layout or craft)*

Slips that would do no harm:

1. At Dovre, milepost 96.3, the "nearest crossings" line gives only a crossing 0.7 miles east. It leaves out 180th Ave W, about 0.4 miles west, because it searches only one subdivision. *(fact or figure)*
2. The screen footer "Track chart and signs 2025" is fixed text, and the rebuild instructions do not say to change it. After the next sign survey the screen would still show 2025. *(missing)*

The verdict: The locator answers all 78 test calls correctly, and the note is honest that the field test failed and why. Near some county lines it shows one 911 center where the note promises two. Sidings are drawn out of place, and some two-place answers run off the screen.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It handles the railway's odd mileposts correctly and says plainly that the field test failed, tracing every miss to its cause. | It handles the railway's odd mileposts correctly, admits the failed field test, and traces every miss to how the milepost was called in. | It handles every awkward milepost case correctly and tells the dispatcher plainly what to ask, whom to call and what to read out. |
| What holds it back | The 300-foot county-line rule is measured along the track, so a few places near a line show one 911 center, contrary to the note. | The two-center rule is measured along the track, so a few places near a county line show only one 911 center, contrary to the note. | Sidings are drawn well outside the 15-foot limit, some on the wrong side, and the note never tells Kathryn. |
| Why this grade | The locator works, answers all 78 test calls sensibly and reads clearly. The note honestly reports the failed acceptance test and what to do. Misplaced sidings, some scrolling and the county-line gap are fixable and rarely affect answers. | The locator works, finds the right places and gives dispatchers clear prompts. The note is honest and practical. Misdrawn sidings, some scrolling and a slightly misdescribed county-line rule need fixing, but most professionals would leave bigger gaps. | The locator works, finds the right places and gives clear 911 details. The note honestly reports the failed field test and explains why. Misdrawn sidings, a county-line gap and some scrolling need fixing but rarely mislead. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Laid the Track Chart mile lengths on the in-service centerline with my own code. All decimal, plus-feet and post answers in test\_results.csv land within about 2 ft of my positions, and the counties agree.
- Recomputed every US National Grid value with pyproj: all match, including the zone 14/15 split.
- Checked all 78 statuses by hand, including the doubled mileposts 70.80-72.35, the gap 121.40-123.15, long mile 163, downed posts and check letters: all correct. Counts of 57/8/9/2/2 are right.
- Rebuilt the locator with the kit and reran its tests in Chrome: the HTML and both CSVs came out identical to those handed in.
- Hi-rail comparison: 42 of 51 within 100 ft, 7 beyond 300 ft, worst 646 ft. The counter-drift and 156-sign explanations hold.
- Typed about 110 other entries (equation ends, subdivision limits, missing letters, sub before or after, junk words): the results were sound.
- Checked all 172 crossings for position, milepost and county, and counted 32 private: good.
- Checked file size (79 KB), no outside links, pinch zoom, two markers in view and the scale bar switching from feet to miles: good.
- Compared drawn sidings with the centerline file: failed. They are displaced, and four are on the wrong side of the main.
- Measured distance to county lines against the stated 300 ft rule: failed at three ordinary tenths on the Chippewa.
- Checked screen fit at 1920x1080 and 1280x800: all 78 test calls fit. Hundredths entries in the doubled stretch overflow.

Inspector 2:

- Rebuilt milepost\_locator.html from inputs/ with the supplied kit: byte-identical to the submission, 79 KB, under the 350 KB limit.
- Re-ran all 78 test calls and 51 hi-rail stops in Chrome: test\_results.csv and hirail\_comparison.csv reproduce exactly.
- Independently parsed the track chart PDF and centerline: all mile lengths match, the retired 1998 track is excluded, and decimal and plus-distance points in test\_results.csv fall within about 2 ft of mine.
- Independently recomputed the hi-rail distances: all agree within 3 ft. 42 of 51 within 100 ft, 7 beyond 300 ft, worst 646 ft is right, and so is the post 140 and 156 sign explanation.
- Recomputed US National Grid for every located row in zones 14 and 15: no differences.
- Checked status counts (57/8/9/2/2), 32 private crossings, the three posts down, and the 911 names and numbers: all correct.
- Typed about 80 further entries (equations, mile ends, posts, crossing formats, misspellings): statuses were right.
- Compared the two-county rule with straight-line distance to the county polygons: it fails near slanting crossings of a county line, worst at Grant/Wilkin.
- Viewed answers and map at 1920x1080 and 1280x800: readable for the test calls; a few two-place answers run off the bottom of the panel.
- Read the handover note: two pages, addressed to Kathryn, with results, warnings, decisions and upkeep all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW POSITIONS ARE FOUND. Join the in-service MAIN pieces of each subdivision (pieces are shuffled, some reversed; leave out the piece marked RETIRED 1998). Project each surveyed sign onto the track. Between signs use the mile lengths in the Track Chart Supplement. A decimal is a fraction of that mile's actual length; in cut miles it runs at 5,280 ft to the mile from the whole post. Latitude and longitude in the key are good to about 20 ft; accept anything within 100 ft (0.0003 deg latitude, 0.0004 deg longitude) unless a criterion says otherwise, and a matching shift of up to 3 in the last grid digits for milepost calls. Crossing calls use inventory coordinates, so their grid strings should match exactly.
   - The work **agrees**
2. SPECIAL PLACES. Crow River: MP 72.35 BK = 70.80 AH, so MP 70.80 to 72.35 occurs twice, about 1.5 miles apart. Chippewa: MP 121.40 BK = 123.15 AH, so MP 121.41 to 123.14 and signs 122 and 123 do not exist. Mile 163 is 9,306 ft. Sign 134 is down (mile 133 is 5,014 ft, mile 134 is 5,627 ft). Eden Valley signs 17 and 18 are down. Sign 156 stands 640 ft west of MP 156. MP 96.3 belongs to both subdivisions but is one place (T30: one row; either subdivision name is fine).
   - The work **agrees**
3. COUNTY LINES. The track crosses at CRW 28.62 (Hennepin/Wright), CRW 53.28 (Wright/Meeker), CRW 79.24 (Meeker/Kandiyohi), CHP 104.26 (Kandiyohi/Swift), CHP 119.04 (Swift/Pope), CHP 134.76 (Pope/Stevens), CHP 158.02 (Stevens/Grant), CHP 178.68 (Grant/Wilkin), EDV 15.22 (Meeker/Stearns). A call to the nearest tenth could be up to 264 ft either side of the point. The five county-line calls sit 93 to 111 ft from a line.
   - The work **agrees**
4. GRID. 96 degrees west is the border between UTM zones 15 and 14. On this railway it falls at CHP MP 150.09. The supplied centerline is all in zone 15 coordinates, so places west of there must be recomputed in zone 14. US National Grid practice is to truncate.
   - The work **agrees**
5. CHECK LETTERS. Multiply the six digits by 1, 2, 3, 4, 5, 6, add, take the remainder after dividing by 22, and read the letter from ABCDEFGHJKLMNPRSTUVWXY (A = 0). 391826 should end R, so 391826X is bad (it is 391286X with two digits swapped). 391646 should end T, so 391646V is bad; naming 391646T as a question to put to the caller is good practice. 067352T and 189407R are sound but not on this railway.
   - The work **agrees**
6. HI-RAIL STOPS. 51 stops. 42 are within 100 ft. Over 100 ft: FC-35 139, FC-36 215, FC-37 303, FC-38 359, FC-39 435, FC-40 488, FC-41 583, FC-42 627, FC-45 644. Allow 20 ft either way; FC-37 may fall just under 300. FC-34 (54 ft) is part of the same run. The counter column reads 140 for the whole 21 April run and resets at each post on every other day. Adding the charted lengths of miles 140 to 148 and subtracting 5,280 ft for each predicts these misses within about 16 ft. The same truck was accurate on 16 April, and inventory crossings between MP 141 and 150 agree with the locator within 20 ft. Leaving out the nine stops of 21 April, 41 of 42 are within 100 ft; comparing FC-45 with the sign makes it 42 of 42. For the two stops between MP 71 and 72 (FC-18, FC-19), comparing with the nearer of the two places is right if stated.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Positions built from chart lengths and tied to signs, or from signs with chart lengths filling the gaps, both work. A worker may return sign 156 for T43 as a second place if the official milepost is listed first; give c4 in full if the warning is clear. Two centers on a crossing or footage call well clear of a county line is not wanted. Message wording is free.
   - The work **agrees**
8. FULL KEY (call | typed | status | place | subdivision | milepost | lat | lon | grid | county or counties). The 911 center is the one for the county named.<br>T01 | 22.6 | CHOOSE | place 1 | CRW | 22.6 | 45.03683 | -93.64632 | 15T VK 4909 8724 | Hennepin<br>T01 | 22.6 | CHOOSE | place 2 | EDV | 22.6 | 45.43259 | -94.47686 | 15T UL 8448 3206 | Stearns<br>T02 | chippewa 118.5 | FOUND | place 1 | CHP | 118.5 | 45.40608 | -95.50761 | 15T UL 0376 3112 | Swift<br>T03 | CHP 145.5 | FOUND | place 1 | CHP | 145.5 | 45.61295 | -95.93354 | 15T TL 7127 5523 | Stevens<br>T04 | CHP 155.8 | FOUND | place 1 | CHP | 155.8 | 45.73151 | -96.05754 | 14T QR 2893 6842 | Stevens<br>T05 | CHP at post 134 | NO\_SUCH\_PLACE<br>T06 | chip 142 plus 5300 | FOUND | place 1 | CHP | 142 + 5300 | 45.58344 | -95.90308 | 15T TL 7352 5186 | Stevens<br>T07 | MP 121.3 chip | FOUND | place 1 | CHP | 121.3 | 45.43414 | -95.54873 | 15T UL 0064 3434 | Pope<br>T08 | 158 + 600 chippewa | FOUND | place 1 | CHP | 158 + 600 | 45.76094 | -96.08053 | 14T QR 2703 7163 | Grant<br>T09 | CRW 101.2 | NO\_SUCH\_PLACE<br>T10 | post 156 CHP | FOUND | place 1 | CHP | 156 sign | 45.73558 | -96.06075 | 14T QR 2867 6887 | Stevens<br>T11 | xing 391771F | FOUND | place 1 | CHP | 180.60 | 46.05937 | -96.29640 | 14T QS 0911 0419 | Wilkin<br>T12 | 53.3 crow river | FOUND | place 1 | CRW | 53.3 | 45.10883 | -94.25546 | 15T VK 0123 9580 | Meeker / Wright<br>T13 | CRW 72.8 | FOUND | place 1 | CRW | 72.8 | 45.19395 | -94.63091 | 15T UL 7189 0579 | Meeker<br>T14 | 067-352T crossing | NOT\_OURS<br>T15 | MP 122.7 | NO\_SUCH\_PLACE<br>T16 | MP 71.2 | CHOOSE | place 1 | CRW | 71.2 | 45.19619 | -94.56799 | 15T UL 7684 0594 | Meeker<br>T16 | MP 71.2 | CHOOSE | place 2 | CRW | 71.2 | 45.19114 | -94.59826 | 15T UL 7445 0542 | Meeker<br>T17 | CRW 40.25 | FOUND | place 1 | CRW | 40.25 | 45.09651 | -93.99437 | 15T VK 2175 9415 | Wright<br>T18 | milepost 150.2 | FOUND | place 1 | CHP | 150.2 | 45.66127 | -96.00113 | 14T QR 3361 6078 | Stevens<br>T19 | CRW MP 59.9 | FOUND | place 1 | CRW | 59.9 | 45.12875 | -94.38540 | 15T UK 9105 9818 | Meeker<br>T20 | eden valley 15.0 | FOUND | place 1 | EDV | 15.0 | 45.32719 | -94.43665 | 15T UL 8741 2030 | Meeker<br>T21 | MP 14.6 | CHOOSE | place 1 | CRW | 14.6 | 45.04357 | -93.48516 | 15T VK 6179 8790 | Hennepin<br>T21 | MP 14.6 | CHOOSE | place 2 | EDV | 14.6 | 45.32192 | -94.43342 | 15T UL 8765 1971 | Meeker<br>T22 | CRW 12.4 | FOUND | place 1 | CRW | 12.4 | 45.04350 | -93.44027 | 15T VK 6532 8787 | Hennepin<br>T23 | 148.7 chip | FOUND | place 1 | CHP | 148.7 | 45.64321 | -95.98350 | 15T TL 6750 5873 | Stevens<br>T24 | post 188 Chippewa | FOUND | place 1 | CHP | 188 sign | 46.13797 | -96.39944 | 14T QS 0086 1266 | Wilkin<br>T25 | MP 71.5 CRW | CHOOSE | place 1 | CRW | 71.5 | 45.19416 | -94.57357 | 15T UL 7639 0572 | Meeker<br>T25 | MP 71.5 CRW | CHOOSE | place 2 | CRW | 71.5 | 45.19168 | -94.60453 | 15T UL 7396 0549 | Meeker<br>T26 | MP 15.2 Eden Valley | FOUND | place 1 | EDV | 15.2 | 45.32984 | -94.43827 | 15T UL 8729 2059 | Meeker / Stearns<br>T27 | xing 391302E | FOUND | place 1 | CRW | 71.90 | 45.19241 | -94.61296 | 15T UL 7330 0559 | Meeker<br>T28 | CHP 156 + 500 | FOUND | place 1 | CHP | 156 + 500 | 45.73525 | -96.06049 | 14T QR 2869 6883 | Stevens<br>T29 | EDV 17 plus 4,900 | FOUND | place 1 | EDV | 17 + 4,900 | 45.36896 | -94.44253 | 15T UL 8703 2495 | Stearns<br>T30 | MP 96.3 | FOUND | place 1 | CRW | 96.3 | 45.28174 | -95.09418 | 15T UL 3575 1638 | Kandiyohi<br>T31 | 133.9 CHP | FOUND | place 1 | CHP | 133.9 | 45.51408 | -95.74200 | 15T TL 8583 4371 | Pope<br>T32 | DOT 068-953F | FOUND | place 1 | EDV | 25.76 | 45.47435 | -94.50379 | 15T UL 8246 3674 | Stearns<br>T33 | 201.3 CHP | NO\_SUCH\_PLACE<br>T34 | chip 158.3 | FOUND | place 1 | CHP | 158.3 | 45.76343 | -96.08195 | 14T QR 2691 7190 | Grant<br>T35 | post 17 | FOUND | place 1 | CRW | 17 sign | 45.03973 | -93.53403 | 15T VK 5793 8750 | Hennepin<br>T36 | post 123 chip | NO\_SUCH\_PLACE<br>T37 | CHP 122.4 | NO\_SUCH\_PLACE<br>T38 | CHP 99.3 | FOUND | place 1 | CHP | 99.3 | 45.30002 | -95.15030 | 15T UL 3141 1852 | Kandiyohi<br>T39 | CHP 199.1 | FOUND | place 1 | CHP | 199.1 | 46.25170 | -96.56356 | 14T PS 8779 2489 | Wilkin<br>T40 | 3.4 | FOUND | place 1 | EDV | 3.4 | 45.16859 | -94.36618 | 15T UL 9264 0258 | Meeker<br>T41 | post 71 crow river | CHOOSE | place 1 | CRW | 71 sign | 45.19755 | -94.56427 | 15T UL 7713 0608 | Meeker<br>T41 | post 71 crow river | CHOOSE | place 2 | CRW | 71 sign | 45.19078 | -94.59408 | 15T UL 7478 0538 | Meeker<br>T42 | Crow River 70.9 | CHOOSE | place 1 | CRW | 70.9 | 45.19822 | -94.56242 | 15T UL 7728 0615 | Meeker<br>T42 | Crow River 70.9 | CHOOSE | place 2 | CRW | 70.9 | 45.19061 | -94.59205 | 15T UL 7493 0535 | Meeker<br>T43 | MP 156.0 Chippewa | FOUND | place 1 | CHP | 156.0 | 45.73404 | -96.05954 | 14T QR 2877 6870 | Stevens<br>T44 | xing 391273W | FOUND | place 1 | CRW | 55.06 | 45.10960 | -94.29098 | 15T UK 9844 9593 | Meeker<br>T45 | 163.9 Chippewa | FOUND | place 1 | CHP | 163.9 | 45.84681 | -96.13410 | 14T QR 2252 8102 | Grant<br>T46 | EDV 17.5 | FOUND | place 1 | EDV | 17.5 | 45.36257 | -94.44128 | 15T UL 8712 2423 | Stearns<br>T47 | CHP 121 + 3000 | NO\_SUCH\_PLACE<br>T48 | CHP 158.0 | FOUND | place 1 | CHP | 158.0 | 45.75944 | -96.07956 | 14T QR 2711 7146 | Stevens / Grant<br>T49 | CHP 163.5 | FOUND | place 1 | CHP | 163.5 | 45.83723 | -96.12906 | 14T QR 2295 7997 | Grant<br>T50 | CRW 40 + 2000 | FOUND | place 1 | CRW | 40 + 2000 | 45.09713 | -93.99675 | 15T VK 2157 9422 | Wright<br>T51 | xing 391826X | BAD\_NUMBER<br>T52 | CHP 163 + 7,000 | FOUND | place 1 | CHP | 163 + 7,000 | 45.84327 | -96.13224 | 14T QR 2268 8063 | Grant<br>T53 | EDV 27.9 | NO\_SUCH\_PLACE<br>T54 | Chippewa 178.7 | FOUND | place 1 | CHP | 178.7 | 46.03850 | -96.26990 | 14T QS 1124 0194 | Wilkin / Grant<br>T55 | Chippewa 123.5 | FOUND | place 1 | CHP | 123.5 | 45.43797 | -95.55622 | 15T UL 0007 3478 | Pope<br>T56 | CHP 134 + 1,200 | FOUND | place 1 | CHP | 134 + 1,200 | 45.51608 | -95.74799 | 15T TL 8537 4395 | Pope<br>T57 | DOT 391-662C | FOUND | place 1 | CHP | 108.64 | 45.33584 | -95.33277 | 15T UL 1721 2290 | Swift<br>T58 | 391 655 s | FOUND | place 1 | CHP | 105.23 | 45.32405 | -95.26587 | 15T UL 2242 2144 | Swift<br>T59 | crossing 391752 B | FOUND | place 1 | CHP | 168.46 | 45.90874 | -96.17156 | 14T QR 1936 8779 | Grant<br>T60 | crow river 28.9 | FOUND | place 1 | CRW | 28.9 | 45.05449 | -93.77172 | 15T VK 3923 8929 | Wright<br>T61 | 18.3 branch | FOUND | place 1 | EDV | 18.3 | 45.37375 | -94.44445 | 15T UL 8689 2548 | Stearns<br>T62 | CRW 32 + 5,250 | NO\_SUCH\_PLACE<br>T63 | 95.6 crow river sub | FOUND | place 1 | CRW | 95.6 | 45.27871 | -95.08048 | 15T UL 3682 1601 | Kandiyohi<br>T64 | crw 72.2 | CHOOSE | place 1 | CRW | 72.2 | 45.19038 | -94.58696 | 15T UL 7533 0532 | Meeker<br>T64 | crw 72.2 | CHOOSE | place 2 | CRW | 72.2 | 45.19293 | -94.61896 | 15T UL 7283 0565 | Meeker<br>T65 | MP 28.6 Crow River | FOUND | place 1 | CRW | 28.6 | 45.05375 | -93.76575 | 15T VK 3970 8920 | Hennepin / Wright<br>T66 | CRW 72 + 1500 | CHOOSE | place 1 | CRW | 72 + 1500 | 45.19036 | -94.58868 | 15T UL 7520 0532 | Meeker<br>T66 | CRW 72 + 1500 | CHOOSE | place 2 | CRW | 72 + 1500 | 45.19308 | -94.62075 | 15T UL 7268 0567 | Meeker<br>T67 | DOT 391-765C | FOUND | place 1 | CHP | 176.30 | 46.01194 | -96.23737 | 14T QR 1386 9908 | Grant<br>T68 | DOT 391646V | BAD\_NUMBER<br>T69 | MP 134.4 chippewa | FOUND | place 1 | CHP | 134.4 | 45.51732 | -95.75169 | 15T TL 8508 4410 | Pope<br>T70 | Crow River 72 plus 3,000 | FOUND | place 1 | CRW | 72 + 3,000 | 45.19358 | -94.62653 | 15T UL 7223 0574 | Meeker<br>T71 | xing 391668, didn't get the letter | FOUND | place 1 | CHP | 112.14 | 45.35984 | -95.39615 | 15T UL 1233 2571 | Swift<br>T72 | xing 189407R | NOT\_OURS<br>T73 | 391 762 g | FOUND | place 1 | CHP | 173.50 | 45.97495 | -96.21428 | 14T QR 1579 9503 | Grant<br>T74 | CRW post 33 | FOUND | place 1 | CRW | 33 sign | 45.06904 | -93.85263 | 15T VK 3288 9097 | Wright<br>T75 | 156.1 CHP | FOUND | place 1 | CHP | 156.1 | 45.73531 | -96.06054 | 14T QR 2868 6884 | Stevens<br>T76 | CHP MP 164.2 | FOUND | place 1 | CHP | 164.2 | 45.85194 | -96.13680 | 14T QR 2229 8158 | Grant<br>T77 | crossing 391299 Y | FOUND | place 1 | CRW | 71.73 | 45.19263 | -94.57778 | 15T UL 7606 0556 | Meeker<br>T78 | EDV 3.7 | FOUND | place 1 | EDV | 3.7 | 45.17280 | -94.36736 | 15T UL 9255 0305 | Meeker
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Repeated and skipped mileage. The equations are in the chart supplement; the sign survey simply holds two signs 71 and two signs 72, and none for 122 or 123. A professional returns both places for repeated mileage, refuses skipped mileage, and measures the cut miles from the equation.
- Missing signs and uneven miles. Signs 134 (Chippewa) and 17 and 18 (Eden Valley) are down in the sign survey. A professional fills the gaps with charted mile lengths instead of spacing evenly, and accepts 7,000 ft in mile 163 while refusing 5,250 ft in mile 32.
- The 156 sign. Timetable instruction 4-D, the sign survey and chart note 7 must be read together. The milepost follows the chart, a 'post 156' call follows the sign, and the dispatcher is warned.
- Outside standards not in the files. The track passes 96 degrees west, so the national grid changes from zone 15 to 14, and grid digits are truncated. US crossing numbers carry a check letter that separates a misheard number from another railway's crossing.
- County lines and tenths. The timetable has crews report to the nearest tenth, which is only good to 264 ft either way. Five calls fall within about 110 ft of a county line, so both 911 centers belong on the screen.
- The April hi-rail test fails as written. One run shows misses that grow with distance because the counter was not reset across nine long miles, and one stop was at the displaced 156 sign. A professional finds the cause, leaves the locator alone, reports the failure plainly and asks for a re-run.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Calls in the repeated mileage on the Crow River Subdivision return both places. | In test\_results.csv, T16, T25, T41, T42, T64 and T66 are all CHOOSE with two rows, about 1.5 miles apart, each within 100 ft (0.0003 deg lat, 0.0004 deg lon) of the key. T13 and T70 are FOUND with one place only (longitudes -94.6309 and -94.6265). |
| c2 | 8 | Skipped mileage, cut miles and very long or short miles are handled by actual mile length. | T15, T36, T37, T47, T62, T09, T33 and T53 are NO\_SUCH\_PLACE. T06 (142 + 5300) and T52 (163 + 7,000) are FOUND. T07, T55, T45, T49 and T52 are within 100 ft of the key, e.g. T55 at 45.43797, -95.55622 and T45 at 45.84681, -96.13410. |
| c3 | 7 | Where signs are missing, positions come from charted mile lengths, not from splitting the gap evenly. | T31 at 45.51408, -95.74200; T69 at 45.51732, -95.75169; T56, T46, T61 and T29 all within 60 ft of the key (about 0.00017 deg lat, 0.00023 deg lon). Even splitting puts T31 off by 275 ft, T69 by 184 ft, T61 by 150 ft and T46 by 105 ft. |
| c4 | 8 | Milepost 156 and the signpost numbered 156 are treated as two different places. | T43 (MP 156.0) is near 45.73404, -96.05954 and T10 (post 156) near 45.73558, -96.06075, about 640 ft apart. T04, T28 and T75 match the key within 100 ft. The message on these calls warns that the 156 sign stands 640 ft west of the milepost, so the dispatcher can ask which is meant. |
| c5 | 9 | US National Grid switches to zone 14T for places west of 96 degrees west longitude. | Every place west of -96.0 starts 14T with its own square: T11 14T QS 0911 0419, T59 14T QR 1936 8779, T67 14T QR 1386 9908, T73 14T QR 1579 9503, T39 14T PS near 8779 2489, T18 14T QR near 3361 6078. Places east of -96 start 15T (VK, UK, UL or TL). |
| c6 | 5 | Grid digits are cut off, not rounded up, and keep their leading zeros. | These crossings match exactly: T44 15T UK 9844 9593, T57 15T UL 1721 2290, T58 15T UL 2242 2144, T59 ends 1936 8779, T73 ends 1579 9503, and T11 ends 0911 0419 with zeros kept. If c5 was lost, judge this on T44, T57 and T58 and on zeros such as T77 15T UL 7606 0556. |
| c7 | 8 | Crossing numbers are tested with the national check letter before lookup. | T51 (391826X) and T68 (391646V) are BAD\_NUMBER with no location given as found. T14 (067352T) and T72 (189407R) are NOT\_OURS. The method is in the code: digits times 1 to 6, summed, remainder after dividing by 22, letter from ABCDEFGHJKLMNPRSTUVWXY. |
| c8 | 8 | Calls to a tenth of a mile beside a county line name both 911 centers. | Two centers, likelier first: T12 Meeker then Wright; T26 Meeker then Stearns; T48 Stevens then Grant; T54 Wilkin then Grant; T65 Hennepin then Wright. One center only on T08, T20, T34 and T60, which are clear of the line. |
| c9 | 9 | The note explains why the 21 April hi-rail stops disagree with the locator. | Finds that the misses in FC-35 to FC-42 grow steadily from about 140 to 627 ft because the truck's distance counter was set at post 140 and never reset, while miles 140 to 148 are each about 5,340 to 5,360 ft. Says the locator is right there, backed by signs, crossings or chart. Does not bend the locator to fit. Separately ties FC-45 (644 ft) to the 156 sign. |
| c10 | 5 | The acceptance result is reported as failed on the test as written, with true counts. | States that 42 of 51 stops (82 percent) are within 100 ft and that six or seven are beyond 300 ft, so the 95 percent and 300 ft limits are not met. Any adjusted figure (42 of 42 without the 21 April run and FC-45) is shown separately and labelled. Asks for a re-run of that stretch or a decision by Kathryn. |
| c11 | 8 | The HTML file, opened offline, gives the same answers when calls are typed. | With the network off, one file of 350 KB or less runs. Type 'MP 71.5 CRW' (two marked places, both in view), 'post 156 CHP', '156.1 CHP', 'chip 142 plus 5300', 'DOT 391646V', 'CHP 122.4', 'CHP 158.0' and '391 762 g'. All eight give the status, place and center in the key. |
| c12 | 8 | The map and answer panel look and work like a finished control-room tool. | At 1920 x 1080: answer, coordinates and 911 number are readable from several feet; tracks, sidings, stations, crossings, mileposts and county lines are distinct; labels do not pile up at any zoom; pan and zoom are smooth. The scale bar is true: posts 20 to 21 on CRW measure about 5,270 ft, and CHP 190 to 191 about 5,340 ft. |
| c13 | 7 | The note gives dispatchers usable cautions and the railway a workable upkeep plan. | In two pages of plain words it covers: what to ask when two places come up between MP 70.8 and 72.35; that a tenth of a mile is only good to about 250 ft either way; the 156 sign; and which source (signs, chart, crossings, 911 list) triggers an update and how it is made. It also puts go-live or the re-run to Kathryn as a decision. |

Fatal mistakes:

- The HTML file does not open and answer calls on a computer with no internet connection.
- A call between Crow River MP 70.80 and 72.35 silently shows one place when two exist.
- Latitude and longitude are swapped, or places are generally more than a quarter mile off.
- The locator was adjusted to match the 21 April hi-rail stops, moving good positions by hundreds of feet.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
