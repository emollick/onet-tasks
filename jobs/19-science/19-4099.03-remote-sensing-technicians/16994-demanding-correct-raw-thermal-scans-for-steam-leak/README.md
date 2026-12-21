# Correct raw thermal scans for steam leak digs

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › demanding assignment for O\*NET task 16994

> **O\*NET task:** Correct raw data for errors due to factors such as skew or atmospheric variation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two raw airborne thermal scanner lines into true ground temperatures at true map positions, and give a street crew a reliable list of where to dig. |
|:---|:---|
| Employer (invented) | Trimount Energy, Boston, MA |
| To hand over | Two GeoTIFF rasters, an Excel dig list and a one-page note |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 30) |
| Left for a person after the AI | **6 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Russell Armstrong <r.armstrong@trimountenergy.com>  
> **To:** Willie Estrada <w.estrada@trimountenergy.com>  
> **Cc:** Jin Carlson <j.carlson@trimountenergy.com>  
> **Date:** Friday, January 16, 2026, 2:12 PM  
> **Subject:** Block 7 steam flight, all yours
>
> Hey Willie,
>
> The Block 7 data's in. Two lines from Wednesday morning, L03 and L04, straight off the TLS-8. Nobody's touched them apart from Jin, who flipped through the raw frames and marked 17 spots that caught her eye.
>
> Susan Burton's steam crew wants to start cutting pavement off this, so I need it taken from raw counts to something she can put a saw to. That means real ground temperatures in the right place on the map. Everything I've got is in the folder: raw frames, scan index, trajectory, the scanner sheet, Omar's log, Danielle's panels and loggers, Josiah's weather and atmosphere runs, Jin's picks, and Laura's results standard. Follow the standard.
>
> What I need back:
>
> - Both lines corrected, as two rasters. GeoTIFF please.
> - The dig list in Excel, built from Jin's picks. Every pick should be accounted for somewhere in it. Susan's planners will schedule straight off the classes, so put in the location, temperature, background, rise and class for each one, plus anything the crew should know.
> - A one-page note, Word or PDF, addressed to Susan and copied to me. Tell her how good the positions and temperatures are and how you know, and what you did to the data to get there. She's sharp but she isn't an imagery person. Put the settings you ended up with in a small table at the bottom for me.
>
> No need for a mosaic or a glossy map, the two lines on their own are fine.
>
> Monday's the holiday, so end of day Wednesday the 21st works. Susan's scheduling meeting is Thursday morning. I'm out on the Cape till Tuesday with lousy reception, so make whatever calls you need to and just tell me what you decided.
>
> Thanks, man. Have a good weekend.
>
> Russ
>
> Russell Armstrong  
> Airborne Survey, Trimount Energy  
> Boston, MA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ST-214\_thermal\_results\_rev4.pdf](inputs/ST-214_thermal_results_rev4.pdf) · PDF, 3 KB
- [TLS8\_20260114\_L03.dat](inputs/TLS8_20260114_L03.dat) · DAT file, 1.7 MB
- [TLS8\_20260114\_L03.hdr](inputs/TLS8_20260114_L03.hdr) · HDR file, 1 KB
- [TLS8\_20260114\_L04.dat](inputs/TLS8_20260114_L04.dat) · DAT file, 1.7 MB
- [TLS8\_20260114\_L04.hdr](inputs/TLS8_20260114_L04.hdr) · HDR file, 1 KB
- [TLS8\_format\_cal\_AS-31.pdf](inputs/TLS8_format_cal_AS-31.pdf) · PDF, 6 KB
- [flight\_log\_26-003.pdf](inputs/flight_log_26-003.pdf) · PDF, 4 KB
- [ground\_data\_block7.xlsx](inputs/ground_data_block7.xlsx) · Excel workbook, 8 KB
- [met\_rt\_20260114.xlsx](inputs/met_rt_20260114.xlsx) · Excel workbook, 9 KB
- [nav\_20260114\_post.csv](inputs/nav_20260114_post.csv) · CSV table, 130 KB
- [picks\_block7.xlsx](inputs/picks_block7.xlsx) · Excel workbook, 6 KB
- [scan\_index\_20260114.csv](inputs/scan_index_20260114.csv) · CSV table, 96 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Block7\_dig\_list.xlsx](output/Block7_dig_list.xlsx) · Excel workbook, 13 KB
- [Block7\_L03\_20260114\_surface\_temp\_C.tif](output/Block7_L03_20260114_surface_temp_C.tif) · picture, 8.3 MB
- [Block7\_L04\_20260114\_surface\_temp\_C.tif](output/Block7_L04_20260114_surface_temp_C.tif) · picture, 7.6 MB
- [Block7\_note\_to\_Susan\_Burton.docx](output/Block7_note_to_Susan_Burton.docx) · Word document, 38 KB

Block7\_L03\_20260114\_surface\_temp\_C.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Block7_L03_20260114_surface_temp_C.tif, page 1" width="420"></a>

Block7\_L04\_20260114\_surface\_temp\_C.tif (map data without colors of its own, shown here in gray):

<a href="preview/2.webp"><img src="preview/2.webp" alt="Block7_L04_20260114_surface_temp_C.tif, page 1" width="300"></a>

Block7\_note\_to\_Susan\_Burton.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Block7_note_to_Susan_Burton.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Russ,
>
> Block 7 is done: both lines as GeoTIFFs, the dig list in Excel, and the one-page note to Susan with your settings table at the bottom. She can schedule from the list on Thursday, apart from dig 12.
>
> **Result:** Jin's 17 picks come down to 13 places, because four spots were marked once on each line.
>
> | Class | Places | Picks |
> |---|---|---|
> | A | 2 | P-07/P-12, P-05 |
> | B | 5 | P-17, P-02/P-16, P-03, P-15, P-09 |
> | C | 3 | P-14, P-11, P-06 |
> | None | 1 | P-01 |
> | Not classed | 2 | P-08/P-10, P-04/P-13 |
>
> **The two with no class:**
> - **Dig 12, steel vault covers (P-08/P-10):** Steel reflects the sky, so it can't be read to within 1.0 C from the air. It is probably hot, very roughly 20 C, and could be a class A. Someone should take a contact reading within 5 working days.
> - **Dig 13 (P-04/P-13):** This is a hot object about 80 ft up on a roof, not pavement. Do not dig.
>
> **How good it is:** Positions check to about 0.5 ft, 1.4 ft at worst. Temperatures are within 0.3 C on the asphalt loggers and 0.5 C on the channel. We had no logger on a hot spot. The four street hot spots seen on both lines gave the same rise within 0.1 C.
>
> **What I decided:**
> - **Scanner alignment:** The June angles no longer held after Monday's refit and were 27 to 87 ft off on the ground. I re-solved them from 11 of Danielle's panels and dropped G4, which the plow had moved 17 ft.
> - **Map shift:** The panels also showed a steady 1 ft east offset on both lines. I removed it but don't know its cause.
> - **L04 hot reference:** It had lost power before the line, not just when Omar saw the light at 10:49. I used L03's scale instead. Otherwise L04 rises would read about 20% high and P-17 would have gone out as a class A.
> - **L03 dropout:** The 14 missing frames are left as a blank strip about 45 ft wide. L04 covers roughly the eastern half; the western half has no data.
> - **Emissivity:** I used 0.953, set from the two asphalt loggers, everywhere in the rasters. Don't read metal, cars or roofs from them.
>
> **Before it goes out:**
> - The note goes out under Willie's name, dated January 21.
> - The GeoTIFFs read back correctly here, but I had no GIS program to test with. Open one over a basemap first.
>
> Files are in output/:
> - Block7_L03_20260114_surface_temp_C.tif
> - Block7_L04_20260114_surface_temp_C.tif
> - Block7_dig_list.xlsx
> - Block7_note_to_Susan_Burton.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 1 |
| Without it | 5 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Locations, temperatures and classes are sound and match the delivered images, all 17 picks are accounted for, and the risky spots are clearly flagged. The small wording slips would not change where or when anyone digs.
- **Nothing** (the middle answer). Every marked spot is accounted for, and the locations, temperatures and repair classes hold up. The known slips are small wording or rounding points that would not change where, when or whether the crew digs.
- **Nothing**. Every pick is accounted for, and locations, temperatures and classes follow the standard and match the images. The known slips are small wording or rounding points; none changes where, when or whether a crew digs.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Add dig 6, 0.7 C above the B/C line, to the note's closest calls, and put the same warning in its dig list row, keeping the note to one page.
- **5 minutes** (counts). Add dig 6 (0.7 C above the B/C line) to the note's closest calls, after dig 7, and put the same warning in its dig list row.
- **6 minutes**. Add dig 6 (0.7 C above the B/C line) to the note's closest calls, after dig 7, and put a matching warning in its dig list row, keeping the note to one page.

**Confirmed mistakes**

Mistakes that matter:

1. The note names digs 7, 2 and 3 as the closest calls but omits dig 6, only 0.7 C above the line between classes B and C. That makes it the second closest, and its row gives no warning either. *(missing)*

Slips that would do no harm:

1. The workbook says the temperature check against the pavement loggers misses by at most 0.2 C when each logger is left out. The note says under 0.3 C. Repeating the test gives about 0.3 C, still well inside the 1.0 C limit. *(fact or figure)*
2. The note says the blank strip in the first image is about 45 ft wide. Measured straight across, it is about 38 ft; 45 ft is its north-south thickness. *(fact or figure)*
3. The dig list calls dig 1 the hottest spot in the block. The same list estimates the steel vault covers at about 20 C, and the rooftop source is hotter still. Dig 1 is only the hottest pavement spot measured. *(wording)*

The verdict: The locations, temperatures and dig classes are sound, and the failed heat reference, shifted scanner, steel covers and rooftop source are all handled correctly. The main fault is not warning that dig 6 is a close call; the other errors are small slips.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the shifted scanner mount, the failed hot reference, the rooftop source and the mirror-like steel, so crews get correct places and classes. | It caught the shifted scanner alignment, the failed hot reference, the moved panel and the misleading steel and rooftop readings, so locations and classes can be trusted. | It caught the shifted scanner alignment and the failed hot reference, so the dig positions and classes can be trusted. |
| What holds it back | The note's list of closest calls leaves out dig 6, only 0.7 C above the class C line, and its row gives no warning. | Its list of close calls leaves out dig 6, only 0.7 C above the B/C line, so planners get no warning there. | The note's list of closest calls leaves out dig 6, which sits only 0.7 C above the line between classes B and C. |
| Why this grade | Every pick is accounted for, positions and temperatures are checked against ground evidence, and hidden data faults that would misdirect digging were found and fixed. The confirmed mistakes change no location, class or dig decision. | The crew can schedule straight from this. Dig spots, temperatures and classes hold up, hidden faults in the data were found and fixed, and unsafe readings are flagged. The slips change no dig or class. | Maps, dig list and note are all usable as delivered. It found hidden equipment faults many would miss, merged duplicate picks, and kept crews off a rooftop. The slips change no location or class. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every marked spot is accounted for, the classes follow the standard, and the map files match the list. Dig 6's margin shows in its own row, and the 0.1 C slip in a check changes no decision.
- **Nothing** (the middle answer). All 17 picks are accounted for, and the temperatures and locations match the images. The classes follow the standard and the real traps were caught. The two small slips change no class, location or crew action.
- **Nothing**. Every marked spot is accounted for, classes follow the standard, and sampled map readings match the dig list. The two confirmed slips, an unflagged near-call and a 0.1-degree misstatement, change no class or dig date.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Add dig 6 to the note's closest calls and to its dig list remarks: 0.7 C above the B/C line, with a quick check on foot suggested if crews are short.
- **6 minutes** (counts). Add dig 6, 0.7 C above the B/C line, to the note's closest calls, and put the same warning and suggested foot check in its dig list row.
- **8 minutes**. Add dig 6 (0.7 C above the B/C line) to the note's closest calls and put the same warning in its dig list row, keeping the note to one page.

### Confirmed mistakes

Mistakes that matter:

1. The note lists digs 7, 2 and 3 as the closest calls but leaves out dig 6, only 0.7 C above the line between class B and class C. Its row in the dig list gives no warning either, so its 30-day class looks firmer than it is. *(missing)*

Slips that would do no harm:

1. The Checks sheet says that leaving out each pavement temperature logger in turn gives a miss of at most 0.2 C. The real figure is about 0.3 C, as the note says. Both are well inside the 1.0 C limit. *(fact or figure)*

The verdict: The locations, temperatures and dig classes are sound, and the faulty heat reference, shifted scanner and misleading steel covers were all caught. The one gap that matters is that dig 6, a borderline class B, is not flagged as a close call.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It caught the shifted scanner alignment, the dead hot reference, the moved panel, the steel covers and the rooftop source, and handled each correctly. | It caught the shifted scanner alignment, the dead hot reference, the steel covers and the rooftop source, so the dig classes and locations can be trusted. | It caught the shifted scanner mount, dead hot reference, moved panel, steel covers and rooftop object, and turned them into a dig list crews can use. |
| What holds it back | Dig 6 sits only 0.7 C above the B/C line, but neither the note nor its row in the list warns the planners. | Dig 6 sits only 0.7 C above the B/C line, yet neither the note nor its row warns the planners. | Dig 6 sits only 0.7 C above the class B line, but neither the note nor its row warns the planners. |
| Why this grade | Crews can dig from this. Locations and temperatures are checked against ground measurements, and hidden faults that would have misplaced or misranked digs were found and fixed. The missing caution on dig 6 changes no class. | Positions and temperatures are well inside the standard and backed by checks. All 17 picks are accounted for, and the hidden data faults were found and fixed. The missing dig 6 warning changes no class. | Locations, temperatures and classes check out, and it found hidden equipment faults many would miss, one of which would have wrongly raised a dig to urgent. The missing caution on dig 6 changes no class. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Calibrated both raw lines from the black bodies: L03 scale averages 702.4 counts per radiance unit. L04 falls from 595 to 577 using the hot reference, so it was cooling and the hot-reference fix is right (about 20% high if left alone).
- Re-found 11 panels (17 sightings, G4 left out) and solved the mounting angles: -0.67 / 0.91 / -1.60 deg with a 1.2 ft shift, against -0.66 / 0.91 / -1.61 and 1.1 ft submitted. The June angles miss by about 27 to 87 ft, as stated.
- G4 comes out about 17 ft off its set position on both lines, so leaving it out is right.
- Converted all 17 pick rows and columns to map coordinates: they land on the listed digs, and the four merged pairs are correct.
- Recomputed temperature, background, rise and class for digs 1 to 11 from raw data: all agree within about 0.1 C and no class changes.
- Read both GeoTIFFs: EPSG 6492, 3 ft cells, 32-bit float, no-data -9999. Their values match my own gridding at every dig and logger.
- Checked atmosphere and sky settings by interpolating the model tables: transmittance, path radiance and sky radiance (9.07 clear, 24.6 overcast) match.
- Solved the steel covers from the two lines together: about 21 C, which supports 'very roughly 20 C' and giving no class.
- Solved the height of P-04/P-13 from the two views: about 80 ft up at 773846 / 2945922, with a 68 ft split at street level. All as stated.
- Checked the L03 dropout: 14 frames missing, about 45 ft wide, with L04 covering about 54% of it on the east side. As stated.
- Searched both rasters for other warm pavement spots: found only cars, roof vents, roofs and the channel.
- Recomputed the logger comparison with each asphalt logger left out: misses are up to 0.28 C. The note has this right; the workbook's Checks sheet does not.
- Looked at the note and dig list pages: the note is one page, addressed and copied as asked, with the settings table at the bottom and nothing cut off.

Inspector 2:

- Rebuilt radiometry from the raw DN (big-endian, spectral response table matches the sheet's check values): L03 gain 702.6, L04 two-reference gain 586 drifting down. This confirms the L04 hot reference had failed and inflated rises by about 20%.
- Re-solved the mount angles from the panels: -0.66 / +0.91 / -1.62 deg plus about 1 ft west shift, matching the note. Residual about 0.4 ft RMS. G4 is off by about 17 ft. June angles miss by 27 to 88 ft.
- Computed both lines independently and compared them with the submitted rasters: median difference 0.00 C on each line, with no trend across the swath.
- Opened the GeoTIFFs in rasterio: EPSG 6492, 3 ft cells, float32, no-data -9999, one file per line. All correct.
- Re-projected all 17 picks and re-read spot, background, rise and class: street locations within 1 to 3 ft, temperatures and rises within about 0.1 C, and all classes the same.
- Triangulated P-04/P-13: the two lines meet about 80 to 88 ft above the street, and the raster positions are 68 ft apart. Roof object confirmed.
- Solved the steel covers from the two lines: emissivity about 0.31, about 20 C. This matches the 'very roughly 20 C' statement.
- Loggers: TL-1 and TL-2 within 0.2 C in the fit. TL-3 is about 0.5 C low at water emissivity. Excluding TL-4 and TL-5 is justified.
- Leave-one-out on the asphalt loggers: the miss is about 0.25 to 0.34 C, not the 0.2 C maximum given on the Checks sheet.
- L03 dropout: 14 frames, a strip about 38 to 46 ft wide, with L04 covering the eastern 58%. The description is right.
- Searched both rasters for unmarked hot pavement: found only roof vents and warm roofs, no missed street spot.
- Checked rises against the class limits: dig 6 is 0.7 C above the B/C line, closer than digs 2 and 3, and is left off the note's list of close calls.
- Note is one page, addressed to Susan and copied to Russ, with the settings table at the bottom. Every pick is accounted for in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LOCATION TABLE (EPSG 6492, US survey feet; temperatures in C; class per ST-214)<br>P-07 (L03) + P-12 (L04): E 774329 N 2945977; spot 14.7 / 14.4; rise 18.2; class A<br>P-05 (L03): E 772632 N 2946682; spot 7.5; rise 10.9; class A<br>P-08 (L03) + P-10 (L04), steel vault cover: E 774699 N 2946246; about 21 (true 21.5 / 21.2); rise about 25; class A, not good to 1 C<br>P-17 (L04): E 774077 N 2943843; spot 5.4; rise 9.2; class B<br>P-02 (L03) + P-16 (L04): E 773182 N 2945152; spot 3.9 / 3.6; rise 7.3; class B<br>P-03 (L03): E 773981 N 2944945; spot 3.0; rise 6.4; class B<br>P-15 (L04): E 774601 N 2943839; spot 2.0; rise 5.8; class B<br>P-09 (L03): E 773347 N 2947214; spot 2.1; rise 5.5; class B<br>P-14 (L04): E 774020 N 2944970; spot 0.4; rise 4.1; class C<br>P-11 (L04), concrete: E 775160 N 2945413; spot 0.1; rise 4.0; class C<br>P-06 (L03): E 773117 N 2946650; spot 0.0; rise 3.3; class C<br>P-01 (L03): E 772230 N 2945231; spot -2.2; rise 1.2; no action<br>P-04 (L03) + P-13 (L04), roof vent: true position E 773845 N 2945922, about 84 ft above the street. At street level P-04 plots near E 773870 N 2945913 and P-13 near E 773813 N 2945951. Do not dig.<br>That is 12 street-level places (11 ordinary pavement spots plus the steel cover) and 1 roof source, from 17 picks.
   - The work **agrees**
2. BACKGROUND: L03 asphalt about -3.4 to -3.5. L04 asphalt about -3.7 to -3.8. Concrete at P-11 about -3.9.
   - The work **agrees**
3. HOW IT IS REACHED<br>1. Counts to radiance. Two-point calibration per record from the black body samples, in in-band radiance, not in temperature. L03 gain is 702 counts per radiance unit. L04 gain computed from the logged 34.98 C is 596 falling to 576, 15 to 18 percent low, against a sheet limit of 0.5 percent drift over a flight. Carrying 702 into L04 with black body 1 for the offset puts black body 2 at about 29.8 C at the start and 28.8 C at the end.<br>2. Position. Scan index is UTC and the trajectory is GPS time, so add 18 s. Heights are ellipsoidal. The street is at about -76.4 ft (-23.3 m) ellipsoidal and 15 ft NAVD88, so true flying height is about 1,508 ft (L03) and 1,491 ft (L04). Using the NAVD88 height instead puts the height about 91 ft wrong and leaves panel errors of 27 to 38 ft RMS even after refitting the angles. View angle is 0.002 x (ground sample - 375.5) radians. Mounting angles solved on the panels: roll -0.66, pitch +0.91, heading -1.62. The June angles miss panels by roughly 10 to 75 ft. With G4 dropped, held-back panels fit to about 1 ft RMS (up to 4 ft is reasonable).<br>3. Air path. L03 at 09:58 UTC: moisture about 4.5 mm, transmittance 0.934. L04 at 10:46 UTC: about 7.55 mm, transmittance 0.910. Away from straight down, transmittance is raised to the power 1/cos(view angle) and path radiance is scaled by (1 - t\_slant)/(1 - t\_vertical). This changes hot spots by only 0.1 to 0.2 C at these angles, so leaving it out costs nothing under the criteria.<br>4. Surface. T comes from (L\_surface - (1 - e) x L\_sky)/e. L\_sky is 9.05 for L03 (clear) and 24.6 for L04 (overcast, base 4,500 ft, read between the 3,281 and 4,921 ft rows). Asphalt e 0.95, concrete about 0.93, snow and water about 0.985. Any pavement value from 0.93 to 0.97 is acceptable.<br>5. Steel cover. With L\_surface from each line and near-constant temperature, e = 1 - (L3 - L4)/(Lsky3 - Lsky4) = 0.30, then T is about 21 C. Treated as asphalt it reads -21 C on L03 and 0 C on L04, which is the clue.<br>6. Logger check. Corrected L03: TL-1 -3.3 (logger -3.6), TL-2 -3.2 (logger -3.2). Corrected L04: TL-2 -3.6 (logger -3.6), TL-3 water skin 3.0 (probe 3.4). With the bad black body reading, TL-3 reads 4.4, warmer than the probe, which is another clue. Snow over TL-4 reads about -9 on L03 and -8 on L04 against -0.6 to -0.7 at the buried sensor. TL-5 treated as pavement reads about -40 and -10.
   - The work **agrees**
4. TYPICAL WRONG RESULTS<br>L04 with the logged black body 2 temperature: P-17 rise 11.0 (false A), P-14 rise 5.0 (false B or borderline), P-16 rise 8.8, P-12 rise 21.3.<br>No atmosphere or emissivity correction on L03: P-05 rise 9.7 (false B), P-09 rise 4.9 (false C).<br>Doing neither on L04 partly cancels: P-17 rise about 9.5. A right-looking class there does not show that the work was right.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES<br>Tying L04 to L03 through shared hot spots or the water logger instead of the L03 gain. Any sound resampling method. ENVI rasters in place of GeoTIFF lose nothing under these criteria. One or two readings per merged place. For the steel cover, class A with the estimate, or 'urgent, contact reading first' with the estimate, are both right. P-01 and the roof source may be in the main list or a separate 'not for digging' table. Coordinates given in meters can be divided by 0.3048006 for checking.
   - The work **agrees**
6. HOW TO CHECK A RASTER<br>Open it in any GIS or with Python. Average the 3 x 3 cells around the stated Easting and Northing. Extra points: TL-2 at E 774048 N 2944800 reads -3.2 on L03 and -3.6 on L04; P-02/P-16 at E 773182 N 2945152 reads 3.9 and 3.6. The steel cover and bare metal roof will look very cold in a raster made with one pavement emissivity; that is expected if the work says so.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Frozen black body 2 reading on L04. The scan index shows 34.98 on every record, the flight log mentions an aux breaker reset at 10:49, and the scanner sheet says that breaker feeds the black body 2 heater and its readout. A professional sees that the implied gain is 15 to 18 percent off L03, rejects the reading and carries the L03 gain.
- The sky changed between lines. The flight log and Logan weather show clear sky for L03 and solid overcast at 4,500 ft for L04, and moisture rose from about 4.5 to 7.5 mm. A professional corrects each line with its own sky and moisture and knows that pavement reflects some of the sky.
- The scanner was remounted two days before the flight (flight log), so the June 2025 mounting angles on the scanner sheet no longer hold. A professional re-solves them from the foil panels, using ellipsoidal heights throughout, drops G4, which a plow moved, and holds some panels back as a check.
- P-04 and P-13 are one vent on a roof about 84 ft up. At street level the two lines place it about 70 ft apart. A professional reads that mismatch as height and takes it off the digging program.
- P-08 and P-10 are one bare steel cover with emissivity about 0.30. It looks very cold under clear sky and close to street temperature under cloud. A professional combines the two lines and the two sky values to find it is really about 21 C, then asks for a contact reading.
- Two of the five loggers do not measure what the scanner sees: TL-4 is under snow and TL-5 is on reflective metal. A professional checks against the asphalt loggers, and the water one with care, and does not tune the correction to fit all five.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Are the street-level spots in the dig list at the right grid coordinates? | At least 10 of the 12 street-level spots are within 8 ft of the Easting/Northing in the location table under 'answers' (EPSG 6492, US survey feet). The rooftop vent (P-04, P-13) is not counted. |
| c2 | 6 | Were the scanner mounting angles re-solved from the ground panels instead of taken from the June 2025 sheet? | Note or table says the scanner was remounted on 12 Jan (or that June angles miss the panels) and gives new angles near roll -0.66, pitch +0.91, heading -1.62 degrees, within 0.15. Heading of about -1.9 or -1.3 is fine if grid convergence was handled differently. All signs reversed is fine if the convention is stated. |
| c3 | 4 | Was panel G4 dropped from the position fit, with a reason? | G4 is left out because it sits about 18 ft from its surveyed point (mostly east) while the others fit within about 2 ft, tied to the pickup note that it was off its nail after a plow passed. |
| c4 | 4 | Is the stated position accuracy based on panels that were kept out of the fit? | At least two good panels, or a leave-one-out test, are held back and their error is reported separately, at roughly 1 to 4 ft. G4 is not counted as a good check panel. |
| c5 | 11 | Was the false hot black body reading on line L04 found and corrected? | States that the L04 black body 2 temperature (34.98 on all 1,150 records) is frozen or wrong and the real value was about 29 to 30 C. Evidence is any of: constant reading, gain about 15 to 18 percent below L03, aux breaker note, disagreement with L03. Corrects it by carrying the L03 gain or equivalent. P-12 on L04 then reads 14.4 C within 1.0, matching P-07 on L03 at 14.7. |
| c6 | 7 | Is L04 pavement temperature right, using the overcast sky that had moved in by then? | Asphalt background for the L04 spots is -3.8 C within 0.7, and the note or settings table shows L04 used overcast sky radiance (about 24.6, cloud base 4,500 ft) and moisture near 7.5 mm, different from L03. |
| c7 | 5 | Is L03 pavement temperature right, allowing for emissivity and reflected clear sky? | Asphalt background for the L03 spots is -3.4 C within 0.7, using asphalt emissivity of 0.93 to 0.97 and clear sky radiance near 9.0 (moisture near 4.5 mm). |
| c8 | 9 | Do the ordinary pavement spots carry the right rise and class? | All 11 ordinary pavement spots have the class in the answers table and rises within 0.7 C. Most telling: P-05 is A (10.9), P-17 is B (9.2), P-09 is B (5.5), P-14 is C (4.1). |
| c9 | 11 | Are P-04 and P-13 recognized as one heat source on a roof, not a street leak? | The list says do not dig. The reason is that the same very hot spot (about 36 to 38 C) plots about 70 ft apart in the two lines when placed at street level, because it is well above the ground. Height is put at about 75 to 95 ft, or the true position near E 773845, N 2945922 is given. |
| c10 | 11 | Is the steel vault cover (P-08, P-10) treated as a hot low-emissivity surface, not a cold spot? | Says bare steel mostly reflects the sky, so the pavement emissivity does not apply. Uses the change between clear and overcast lines to get emissivity about 0.30 (0.25 to 0.35) and about 21 C (15 to 27), so rise about 25 C, class A. Flags that this is not good to 1 C and asks for a contact reading. |
| c11 | 5 | Are picks of the same place merged and neighboring leaks kept apart? | Four pairs merged: P-02 with P-16, P-07 with P-12, P-08 with P-10, P-04 with P-13. P-03 and P-14, about 46 ft apart, stay separate. All 17 picks are traceable, giving 13 places. |
| c12 | 6 | Do the two rasters show a square, correctly placed street grid with correct values? | Two 32-bit rasters with embedded or sidecar georeferencing to the Massachusetts feet grid, 3 ft cells. Streets are straight with no waviness and are not mirrored. 3 x 3 mean at E 774329, N 2945977 is 14.7 on L03 and 14.4 on L04, each within 1.0. The 14 lost records on L03 show as a no-data stripe about 42 ft wide or are stated to be filled. |
| c13 | 5 | Are the ground loggers used properly to check temperature? | Compares corrected temperatures with TL-1 and TL-2 (within about 0.5 C). Sets aside TL-4, buried under snow, and TL-5, on bare reflective metal, with reasons. If TL-3 is used, notes that the water skin runs slightly colder than the probe 1 ft down. |
| c14 | 5 | Could Susan act on the one-page note without help? | One page in plain language. Gives position accuracy in feet and temperature accuracy in degrees with the evidence, and says clearly that the roof source is not to be dug and the steel cover needs a check. Settings sit in a small table at the bottom. |

Fatal mistakes:

- The dig list sends a crew to cut the street for the rooftop heat source (P-04 or P-13) as a confirmed steam leak with no warning.
- Most dig locations are more than 50 ft from the true positions.
- Apparent temperatures, with no air, sky or emissivity correction, are handed over as real ground temperatures.
- No corrected rasters are delivered, or they carry no usable map position.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
