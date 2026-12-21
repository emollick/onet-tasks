# Build the August image set for Sixmile Farm

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18265

> **O\*NET task:** Compile and format image data to increase its usefulness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine two cloudy satellite scenes into one clean, calibrated image file for an irrigated farm, and lay it out as three printable 11 x 17 image sheets. |
|:---|:---|
| Employer (invented) | Sellwood Farmland Management, Portland, OR |
| To hand over | Seven-band GeoTIFF image stack and a three-page 11 x 17 PDF of image sheets |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Hunter <thunter@sellwoodfarmland.com>  
> **To:** Folake Guzman <fguzman@sellwoodfarmland.com>  
> **Cc:** Maxine Foster  
> **Date:** Wednesday, August 19, 2026, 8:12 AM  
> **Subject:** Sixmile August image set
>
> Morning Folake!
>
> Sixmile's turn for the August image set. Same as every month, one stack and the three sheets. The owners are doing their ride-around with Vernon next Tuesday, so these are going to get held up against a truck windshield and argued over, which I love.
>
> Main scene is August 13. It has clouds on it, naturally. August 8 is nearly clean, so use that one to fill. Both clips are attached straight from the download tool, not touched.
>
> What else... oh, fields. Old Field 11 is two fields now, 11N and 11S. The field file attached is current as of last week, with Vernon's notes in it, so please use that and not whatever you had in July.
>
> Luz's standard is attached too. I know you know it, but she changed some of it in March. The fixed color ranges matter this time because Vernon is bringing his July sheets along.
>
> So what I need back:
>
> - the Sixmile stack (GeoTIFF), which goes to Guadalupe for her agronomy work
> - the sheets as one PDF, three pages, 11 x 17
>
> Maxine is printing the sheets at 100% on the big printer for the owner packets, and Vernon does lay a ruler on them, so please check the scale holds. A lot of the people looking at these have never read an infrared picture. Keep the "how to read this" lines friendly.
>
> Friday noon would be great. I'm at the dentist Thursday morning and then I'm all yours.
>
> Thanks!!  
> Theresa
>
> Attachments:
> - S2B_MSIL2A_20260813T184919_N0511_R070_T11TKL_20260813T221630_SXM.zip
> - S2C_MSIL2A_20260808T184919_N0511_R070_T11TKL_20260808T224508_SXM.zip
> - SXM_fields_2026.geojson
> - IM-04_Monthly_Image_Sets_Rev6.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IM-04\_Monthly\_Image\_Sets\_Rev6.docx](inputs/IM-04_Monthly_Image_Sets_Rev6.docx) · Word document, 39 KB
- [S2B\_MSIL2A\_20260813T184919\_N0511\_R070\_T11TKL\_20260813T221630\_SXM.zip](inputs/S2B_MSIL2A_20260813T184919_N0511_R070_T11TKL_20260813T221630_SXM.zip) · ZIP archive, 1.1 MB
- [S2C\_MSIL2A\_20260808T184919\_N0511\_R070\_T11TKL\_20260808T224508\_SXM.zip](inputs/S2C_MSIL2A_20260808T184919_N0511_R070_T11TKL_20260808T224508_SXM.zip) · ZIP archive, 1.1 MB
- [SXM\_fields\_2026.geojson](inputs/SXM_fields_2026.geojson) · map data, 33 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SXM\_20260813\_sheets.pdf](output/SXM_20260813_sheets.pdf) · PDF, 2.8 MB
- [SXM\_20260813\_stack.tif](output/SXM_20260813_stack.tif) · picture, 1.2 MB

SXM\_20260813\_sheets.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SXM_20260813_sheets.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SXM_20260813_sheets.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Theresa, the Sixmile August set is ready: the stack for Guadalupe and the three 11 x 17 sheets in one PDF.
>
> **Before Tuesday's ride-around**
> - **Field 6 looks odd.** It was cut August 10–11, between the two pictures. The cloud-filled parts (26.5% of the field) are from August 8, so they show standing hay next to cut ground. Luz's standard says not to blend the dates, so I left it and put a note on every sheet.
> - **11N is mostly the August 8 picture.** It is 72.3% August 8 and 20.6% August 13. The other 7.1% is flat gray because neither date was usable there. Field 4 has a small gray sliver too (0.4%).
> - **Field 3 will probably look different by Tuesday.** The picture was taken before the vine kill scheduled for August 17. I only have the schedule, so please check with Vernon that it happened.
> - **Field 4 has pale patches and Field 12 has a pale streak.** Both show on both dates, so they are on the ground and not cloud. The images can't say why, but they're worth a stop.
> - **Vernon's July sheets:** I used the fixed color ranges from the March standard. If his sheets used the same ranges, the colors compare directly. I haven't seen them. They may still show Field 11 as one field.
>
> **For Maxine**
> - Print at 100% or "actual size", never "fit to page".
> - The scale is exact in the file: at 1:15,000 the map frame is 300 x 240 mm (11.81 x 9.45 in), and 1 inch is 1,250 feet. Have her measure the frame on the first print, since I couldn't test the printer.
>
> **For Guadalupe**
> - Band 7 of the stack shows which date each pixel came from. She should leave out the August 8 pixels (value 2) in Field 6 before averaging anything there.
> - The scale factor is stored in the file, so some programs, QGIS for one, may show 0.25 where the stored value is 2500.
> - I checked the pixel values against the original downloads, but I had no GIS program here. Please have her confirm it loads in the right place.
>
> The unnumbered circles at the edges of the map aren't in Vernon's field file, so I left them unlabeled and said so on the sheets.
>
> Files are in output/:
> - SXM_20260813_stack.tif
> - SXM_20260813_sheets.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The data file matches the source images exactly, and the sheets follow the house standard and print to scale. One small Field 4 patch was seen on one date, not two, but the advice to check it on the ground still holds.
- **Nothing** (the middle answer). Data file matches the source pictures exactly, field percentages check out, and the map scale is true. One small patch is wrongly said to show on both dates, but the advice to check the ground still holds.
- **Nothing**. The data file matches the source images and house rules, and the sheets are to scale and clear. The note is wrong about one small patch, but its advice to check the ground still holds.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Check each Field 4 patch against the August 8 picture, then reword the note on all three sheets to say the small round patch shows only August 13 and may be new.
- **15 minutes** (counts). Compare both dates over Field 4, then reword the note on all three sheets to say the small round patch was clouded on August 8 and may be new, and re-export the PDF.
- **20 minutes**. Check each Field 4 patch against the August 8 picture, then reword the note on all three sheets: the small round patch shows only August 13 and may be new.

**Confirmed mistakes**

Mistakes that matter:

1. All three sheets say the pale patches in Field 4 show on both dates. One small round patch, right of the field's center, was under cloud on August 8, so it is seen only on August 13 and could be new. *(fact or figure)*

The verdict: The image file matches the source scenes and house standard exactly, and the sheets are true to scale, correctly colored and clearly explained. One note is wrong: it says every pale patch in Field 4 shows on both dates, but cloud hid one on August 8.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The image stack matches the written standard pixel for pixel, and the sheets warn owners that Field 6 mixes before-cut and after-cut pictures. | The image stack matches the company standard pixel for pixel, and the field percentages and map scale all check out. | The image stack matches the farm's written standard pixel for pixel, and the sheets explain Field 6's two-date look in plain words. |
| What holds it back | Every sheet says all pale patches in Field 4 show on both dates, but one was under cloud on August 8 and could be new. | All three sheets say every pale patch in Field 4 shows on both dates, but one was under cloud on August 8. | All three sheets say every pale patch in Field 4 shows on both dates, but one was under cloud August 8 and could be new. |
| Why this grade | I rebuilt the data file from the source images and it matched exactly. The maps are sized to print true to scale, with friendly, useful notes. One overstated note about a small patch still sends people to check it. | I rebuilt the data file and it matched exactly, as did the field table. The sheets are true to scale and explain the confusing spots kindly. One overstated note about a small patch still sends people to look. | I rebuilt the data file from the source images and it matched exactly. The sheets are sized to scale, readable and warn of likely misreadings. One overstated note about Field 4 needs fixing but still sends people to look. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The image data, colors, field percentages and print scale all match the source files and the company standard. The one slip, about a small patch in Field 4, would not change what anyone does.
- **Nothing** (counts). The image data matches the original downloads exactly, the field percentages are right, and the maps are true to scale and clearly explained. One small patch was visible on only one date, but the advice to look at it still holds.
- **Nothing**. Rebuilding the image file from the original downloads matched every pixel, and the field percentages and map scale check out. The one wrong remark, about a small patch in Field 4, changes nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The sheets and message say Field 4's pale patches show on both dates. One small round patch southeast of the label was under cloud on August 8, so only August 13 shows it. It is cloud-free that day, so probably still real ground. *(fact or figure)*

The verdict: The image file matches the source pictures pixel for pixel, and the three sheets are true to scale, correctly colored and clearly explained. The only slip is saying every pale patch in Field 4 shows on both dates, when cloud hid one small patch on August 8.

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
| What it does best | The image stack matches the source downloads and house standard pixel for pixel, and the sheets explain Field 6's two-date appearance in plain words. | The image stack matches the source downloads and the house standard exactly, and the sheets warn owners about Field 6's misleading before-and-after-cutting patches. | Follows the house standard exactly and warns lay readers, in plain words, about every spot they could misread, especially half-cut Field 6. |
| What holds it back | The margin notes are dense, and the claim that all Field 4's pale patches show on both dates is slightly overstated. | It says all Field 4's pale patches show on both dates, though one was under cloud on August 8; the margin text is also rather dense. | The notes column is dense and small for a truck windshield, and one Field 4 patch was visible on only one date. |
| Why this grade | The data file is exactly right, the maps are true to scale, and friendly notes head off likely misreadings such as the half-cut hay field. Only one trivial overstatement was found, so it can go straight to printing. | Every pixel checked out against the originals, the map is drawn to true scale, and the notes explain in plain words what owners could misread. The one slip is tiny. Most professionals would miss something here. | The data file and three maps follow the company standard, the scale is true, and cloud-filled areas are clearly marked. Notes explain confusing spots in friendly language. The only confirmed slip is trivial, so it can be used as is. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the stack from the two zips (offset -1000, SCL mask 0/1/3/8/9/10, 5x5 growth on the full clip, nearest neighbor for 20 m bands, fill, crop): all 7 bands match with 0 differing pixels.
- Stack georeferencing: EPSG:32611, upper-left 288000/5060600, 450 x 360 at 10 m, uint16, nodata 0. Band names, dates and scale factor are in the metadata. All correct.
- Recounted main/fill/no-data percentages for all 16 fields by pixel centers: the 10 table rows and the 'every other field is 100%' line are correct.
- Crops, acres and notes (Field 3 kill 8/17, Field 6 cut 8/10-8/11, Field 7 harvest 7/14, Field 18 planted 8/1) match the field file.
- Compared the map image on each sheet with the standard's band combinations, fixed ranges and gamma 1.2: every pixel matches within rounding, and nodata is flat gray.
- Measured the PDF: 3 pages at 11 x 17, map frame 300.0 x 240.0 mm, 5,000 ft bar 101.6 mm, 1,500 m bar 100 mm. True 1:15,000.
- Field outlines land on the projected field coordinates. 11N and 11S are drawn and labeled separately.
- Local time 11:49 AM PDT and the satellites match the metadata. All margin items the standard requires are on every sheet.
- Compared Aug 8 and Aug 13 for the Field 4 patches and the Field 12 streak: all show on both dates except one Field 4 patch, which is under cloud on Aug 8.

Inspector 2:

- Rebuilt the stack from both zips (SCL 0,1,3,8,9,10, 5x5 growth on the clip before cutting, -1000 offset, nearest neighbor, 2-date fill): all 7 bands match the submitted TIFF with 0 differing pixels
- GeoTIFF opened in rasterio: 450 x 360, uint16, 10 m, EPSG:32611, upper-left corner 288000/5060600, nodata 0, with band names, scene dates and scale factor present
- Recounted main, fill and no-data percentages for all 16 fields by pixel center: every table row matches to one decimal, and the six unlisted fields are 100% main scene
- Crops, acres and notes checked against the geojson: all match, including 11N/11S, the Field 6 cutting, Field 3 vine kill, Field 7 harvest and Field 18 planting
- Map images on sheets A, B and C compared with the fixed ranges and gamma 1.2: within rounding at every pixel, with no smoothing, and no data in flat gray
- Scale measured in the PDF: 11 x 17 in page, map frame 300.0 x 240.0 mm, feet bar 101.6 mm for 5,000 ft, meter bar 100 mm for 1,500 m, all true at 1:15,000
- Field outlines compared with the reprojected geojson: positions match to 0.01 pt; dashed fill outlines follow the source band
- Field 4 patches and Field 12 streak viewed on each date separately: present on both, as stated
- Watering wedges in Fields 3, 7 and 18 visible in the August 13 shortwave image, as stated
- Time checked: 18:49 UTC is 11:49 AM PDT; satellites 2B and 2C match the metadata
- Margin items required by IM-04 section 4 checked on all three sheets: all present and readable, no overlaps or cut-off text
- File names and the message's figures and claims checked against the files: correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stack geometry: 450 columns x 360 rows x 7 bands, uint16, 10 m, EPSG:32611, upper-left corner 288000 E / 5060600 N, lower-right 292500 E / 5057000 N, from the SXM row of the frame table (24 columns and 20 rows in from the corner of the delivered clip).
   - The work **agrees**
2. Values: delivered DN minus 1000 (BOA\_ADD\_OFFSET in the metadata extract), floored at 1, nodata 0. Check pixel at 290085 E / 5059405 N (main scene) B02,B03,B04,B05,B08,B11,source = [900, 1289, 1746, 2061, 2678, 3883, 1]; check pixel at 289275 E / 5058905 N (fill scene) = [523, 851, 827, 1346, 3423, 2702, 2].
   - The work **agrees**
3. Source band over the farm frame: 148,028 pixels (91.4%) from August 13, 13,620 (8.4%) from August 8, 352 (0.2%) no data, after masking SCL 0/1/3/8/9/10 and growing by a 5 x 5 window at 20 m.
   - The work **agrees**
4. Fields not 100% main scene (main / fill / no data, %): 1: 92.8/7.2/0; 4: 95.3/4.3/0.4; 6: 73.5/26.5/0; 9: 72.2/27.8/0; 11N: 20.6/72.3/7.1; 11S: 83.0/17.0/0; 15: 98.8/1.2/0; 16: 92.1/7.9/0; 17: 61.1/38.9/0; 18: 96.1/3.9/0. Fields 2, 3, 7, 8, 12 and 14 are 100% main scene and stay off the list.
   - The work **agrees**
5. Sheet scale: at 1:15,000 the 4,500 x 3,600 m frame must measure 300 x 240 mm (11.81 x 9.45 in) on the 11 x 17 page, with main scene time 11:49 AM PDT (18:49 UTC).
   - The work **agrees**
6. Notes box should cover Field 6: alfalfa was cut August 10-11, between the two scenes, so the filled 26.5% shows tall green alfalfa and the rest shows cut ground. The step is a date difference, not a crop problem. Field 11N is mostly August 8 imagery with a 7.1% gap.
   - The work **agrees**
7. Band combinations: A = B04/B03/B02, B = B08/B04/B03, C = B11/B08/B02, with the fixed reflectance ranges from the standard and gamma 1.2, no auto-stretch.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
