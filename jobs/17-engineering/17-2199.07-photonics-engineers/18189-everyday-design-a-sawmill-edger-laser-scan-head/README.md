# Design a sawmill edger laser scan head

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › everyday assignment for O\*NET task 18189

> **O\*NET task:** Design electro-optical sensing or imaging systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the camera, lens, filter and laser layout for a board-profile scanner over a sawmill edger infeed, with a drawing, parts list and calculations. |
|:---|:---|
| Employer (invented) | Two Rivers Optical Controls LLC, Charleston, WV |
| To hand over | Layout drawing (PDF and DXF) and Excel workbook with parts list and calculations |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **72 minutes**, so 94.5% of a person's time is saved (three judges: 70 minutes, 72 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Matthew Hudson, Muddlety Hardwood Lumber Co.  
> **To:** Minh Robinson <mrobinson@tworiversoptical.com>  
> **Cc:** Karen Friedman <kfriedman@tworiversoptical.com>; Bobby Cruz; Diane George  
> **Date:** Tuesday, February 17, 2026, 7:12 AM  
> **Subject:** Edger infeed scan head, need the design by Friday noon
>
> Minh,
>
> We're going ahead with the laser scan head over the edger infeed. I need the optical design from you by noon Friday the 20th. Parts get ordered Monday and Bobby cuts bracket steel the same week, so what you send is what we build.
>
> Send me two things:
>
> 1. Layout drawing, one 11x17 sheet, PDF and DXF. Side view and section, drawn over our infeed drawing. Bobby needs the laser and camera located off chain top and station 0, the camera angle, and both housings to size so he can see they clear. Show the laser fan and what the camera sees. Put the laser class and the number behind it on the sheet for Diane.
>
> 2. Excel workbook, two tabs. Parts list with part numbers, quantities, list prices, lead times and a total. Then the calculations, checked line by line against our requirements, so I can see it makes spec at the new chain speed.
>
> One camera, one laser. Pick the parts from what you stock where you can. The head has to leave your shop March 10 and we only get the one shutdown weekend.
>
> Our drawing (DXF and PDF) and the requirements sheet are attached.
>
> Matthew Hudson  
> Projects and Maintenance  
> Muddlety Hardwood Lumber Co., Summersville, WV
>
> ---
>
> **From:** Karen Friedman  
> **To:** Minh Robinson  
> **Date:** Tuesday, February 17, 2026, 7:40 AM  
> **Subject:** FW: Edger infeed scan head, need the design by Friday noon
>
> Minh, this one's yours, job 2231. Eric's readings from the January visit, the current stock list and DR-03 are in the job folder with Matthew's files. Number the drawing 2231-OL-01, Rev 0. Send it straight to Matthew when it's done and copy me.
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2231\_site\_readings\_2026-01-22.xlsx](inputs/2231_site_readings_2026-01-22.xlsx) · Excel workbook, 15 KB
- [MHL-EDG-041\_RevC\_edger\_infeed.dxf](inputs/MHL-EDG-041_RevC_edger_infeed.dxf) · CAD drawing (DXF), 80 KB
- [MHL-EDG-041\_RevC\_edger\_infeed.pdf](inputs/MHL-EDG-041_RevC_edger_infeed.pdf) · PDF, 155 KB
- [MHL\_scan\_head\_requirements\_2026-02-13.docx](inputs/MHL_scan_head_requirements_2026-02-13.docx) · Word document, 37 KB
- [TROC\_DR-03\_rev6\_profile\_head\_rules.pdf](inputs/TROC_DR-03_rev6_profile_head_rules.pdf) · PDF, 4 KB
- [TROC\_stock\_price\_list\_2026-01.xlsx](inputs/TROC_stock_price_list_2026-01.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2231-OL-01\_Rev0\_scan\_head\_layout.dxf](output/2231-OL-01_Rev0_scan_head_layout.dxf) · CAD drawing (DXF), 119 KB
- [2231-OL-01\_Rev0\_scan\_head\_layout.pdf](output/2231-OL-01_Rev0_scan_head_layout.pdf) · PDF, 359 KB
- [2231\_scan\_head\_parts\_and\_calcs.xlsx](output/2231_scan_head_parts_and_calcs.xlsx) · Excel workbook, 24 KB

2231-OL-01\_Rev0\_scan\_head\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2231-OL-01_Rev0_scan_head_layout.dxf, page 1" width="420"></a>

2231-OL-01\_Rev0\_scan\_head\_layout.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2231-OL-01_Rev0_scan_head_layout.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> **To:** Matthew Hudson  
> **Cc:** Karen Friedman  
> **Subject:** Job 2231, edger infeed scan head design, drawing 2231-OL-01 Rev 0
>
> Matthew,
>
> The layout drawing and the workbook are attached. The head makes your spec at 320 ft/min with one camera and one Class 3R laser. All parts ship from stock on our January count. The hardware is \$6,071 at list against your \$7,500.
>
> **Two things are still open, and both are ours to close:**
> - **Mount bolt pattern.** I don't have the hole pattern for the MT-ST1 mounts. Bobby can cut steel to the positions on the drawing, but he should not drill for the mounts until we send it.
> - **Temperature ratings.** Our stock list doesn't say whether the camera and laser are rated for your 10 to 100 F. We need that from the makers before parts are released Monday.
>
> **For Bobby**
>
> | | Station | Above chain top | Axis |
> |---|---|---|---|
> | Laser exit face | 12 | 40 in | Straight down |
> | Camera pupil (1 in behind its window) | 36 | 36 1/8 in | 35.0° off vertical, looking back upstream |
>
> - Both are on centerline, directly under your two cross-ties.
> - The tightest gap from a housing to the envelope is 2 in, on the upstream side of the laser housing. The air purge shrouds are not drawn because I have no size for them.
> - In the DXF, 0,0 is station 0 at chain top, full size.
>
> **For Diane**
> - The laser is Class 3R, 660 nm visible red, with 50 mW spread across the line.
> - The number behind the class is 4.2 mW through a 7 mm opening at 100 mm from the exit. The 3R limit is 5 mW.
>
> **Against your requirements**
>
> | | You need | Design |
> |---|---|---|
> | Top chain speed at 1/4 in profiles | 320 ft/min | 374 ft/min |
> | Across the board | 0.020 in | 0.016 in |
> | Thickness repeatability | 0.010 in | 0.0072 in |
> | Smear | 1/16 in | 0.021 in |
> | Laser against direct sun (our rule) | 5 times | 6.6 times |
>
> - **Sun:** that figure rests on the one sunny reading we took, January 22. It covers sun about 30% stronger.
> - **Wet bark:** at the far edges of the scan it passes our signal rule by only about 4%. Leave the lens and exposure as set.
>
> **Karen:** please hold the job 2231 parts today, because there is only one TG-30 calibration target on the shelf. I also need the MT-ST1 hole pattern and the temperature ratings. The drawn and checked boxes on the drawing are blank for signatures.
>
> Minh
>
> Files are in output/:
> - 2231-OL-01_Rev0_scan_head_layout.pdf
> - 2231-OL-01_Rev0_scan_head_layout.dxf
> - 2231_scan_head_parts_and_calcs.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 72 minutes | 4 | 2 |
| Without it | 20 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The parts, positions, clearances, laser class and cost hold up, so ordering and bracket work can go ahead. But the safety manager would get a weaker laser's warning, and the CAD file is nearly unreadable on a dark screen.
  - Replace the laser warning on the drawing, in both the PDF and CAD file, with the correct Class 3R wording: "Avoid direct eye exposure". (10 minutes)
  - Change the pure black layers in the CAD file to the colour that switches with the background, so dimensions, housings and tables show on a dark screen. (10 minutes)
- **20 minutes** (counts). The design, parts and positions are sound and meet the requirements, with two supplier questions openly flagged. But the safety officer would get the wrong laser warning, and the CAD dimensions nearly vanish on a normal screen.
  - Replace the laser warning on the drawing, which belongs to a weaker laser class, with the Class 3R wording, and reissue the PDF and CAD file. (10 minutes)
  - Change the CAD file's black text, dimensions and outlines to the colour that switches with the background, so the bracket maker can read them on a dark screen. (10 minutes)
- **55 minutes**. The design is sound: parts are in stock, under budget, and meet the limits at the new speed. But two openly flagged gaps hold up ordering and drilling, and the safety wording and CAD colours need quick fixes.
  - Confirm with the makers that the camera and laser are rated for 10 to 100 F, which the workbook leaves open, before parts are ordered. (20 minutes)
  - Get the bolt hole pattern for the two mounts and add it to the drawing, so the bracket steel can be drilled. (20 minutes)
  - Replace the laser warning on the PDF and CAD drawing with the Class 3R wording, "Avoid direct eye exposure". (5 minutes)
  - Change the fixed black text, dimensions and outlines in the CAD file to the standard switching colour, so they show on a dark screen. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The drawing's laser safety block says "Do not stare into beam", the standard's warning for the weaker Class 2. For the Class 3R laser shown it should say "Avoid direct eye exposure". The class and the 4.2 mW figure are right. *(fact or figure)*
2. In the CAD file, new text, dimensions, housing outlines and tables are fixed as pure black, so they nearly vanish on a normal dark CAD screen. They should use the standard colour that switches with the background. The PDF reads fine. *(layout or craft)*

Slips that would do no harm:

1. The workbook says changing any blue input updates every check, but its sunlight table covers only 640 to 700 nm. Entering the wider stock filter shows 4.2 times sunlight instead of the correct 3.5. The submitted design is unaffected. *(does not work)*
2. The camera's view is worked out as if focused at infinity, giving 28.2 in wide; focused at working distance it is about 27.8 in. Sliding the camera 1 in closer gives about 27.1 in, not "still over the 27.3 in needed". *(fact or figure)*
3. Note 7 says the CAD model is full size, but Detail A is drawn four times size with its dimensions typed in by hand. Measuring the detail in CAD gives 16 in for a 4 in height. The note should exclude it. *(wording)*

The verdict: The design is sound: parts, positions, clearances, laser class and \$6,071 total all check out, and open items are stated honestly. Before issue, correct the laser warning, which is for a weaker class, and the CAD text that nearly disappears on dark screens.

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
| What it does best | It picks a stocked camera, lens, filter and laser that meet every checkable requirement, and proves it line by line with live formulas. | It picks an in-stock, under-budget set of parts that meets every checked requirement, and proves it line by line with live formulas. | It picks an all-in-stock, in-budget set of parts that meets every requirement, and proves it line by line with live formulas. |
| What holds it back | The laser safety block carries the weaker Class 2 warning wording, and the CAD file's black text nearly vanishes on a dark screen. | The laser warning uses the wording for a weaker class, and much of the CAD file nearly vanishes on a dark screen. | The laser warning uses Class 2 wording on a Class 3R sheet, and black CAD linework nearly disappears on a dark screen. |
| Why this grade | The design works, fits the space, is in stock and under budget, and the bracket positions are clear. The wrong warning phrase and CAD colours are quick fixes that do not change what gets ordered or built. | The parts, positions, clearances and laser class figure are right and ready to build from, and open items are flagged honestly. The wrong warning phrase and black CAD text are quick fixes that don't change the design. | The design works, fits the space and can be ordered and built from. Unknowns such as the bolt pattern are flagged honestly. The wrong warning phrase and CAD colours are quick fixes that change no part or position. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The parts, layout and main calculations are sound and meet the requirements. But the bracket maker is told to cut steel without knowing where the mounts attach, and two laser safety statements are too lenient.
  - Give the position along each housing where its mount attaches, on the drawing and in the message, or tell Bobby to hold cutting bracket steel until it is sent. (40 minutes)
  - Lower the workbook's laser power acceptance limit from 59.2 to about 56 milliwatts, so a laser in the forbidden class cannot pass the shop check. (10 minutes)
  - Replace the laser warning on both drawing files with the Class 3R wording, "Avoid direct eye exposure", because the present wording belongs to a weaker class. (10 minutes)
  - Change the fixed black lines and text in the CAD file to the colour that switches with the background, so the new design is readable on a dark screen. (10 minutes)
- **72 minutes** (counts). The design meets the mill's requirements and the parts choice is sound. But the bracket maker is told to cut steel without knowing where the mounts attach, and the laser warning and power limit are too lenient.
  - Give the station, height and angle where each housing's mount attaches, on the drawing and in the message, or tell Bobby not to cut bracket steel yet. (40 minutes)
  - Replace the laser warning on the drawing with the correct Class 3R wording, "Avoid direct eye exposure", and reissue the PDF and DXF. (10 minutes)
  - Lower the workbook's pre-shipment laser power limit from 59.2 to about 56 milliwatts, so a laser in the forbidden class cannot pass. (10 minutes)
  - Change the CAD file's fixed black lines and text to the colour that switches with the background, so Bobby can read it on a dark screen. (12 minutes)
- **75 minutes**. The design, parts and main calculations hold up and meet the requirements. But the steel cutter is told to go ahead without knowing where the mounts attach, and the laser warning and power check are too lenient.
  - Show where along each housing its mount attaches, with station and height, or tell Bobby to hold cutting steel until that is known; correct the drawing and message. (45 minutes)
  - Replace the laser warning on the drawing with the Class 3R wording, "Avoid direct eye exposure", in both the PDF and the CAD file. (10 minutes)
  - Lower the laser power limit for the pre-shipping meter check from 59.2 to about 56 mW, so a laser in the forbidden class cannot pass. (8 minutes)
  - Change the black lines and text in the CAD file to the colour that switches with the background, so they can be read on a dark screen. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing never says where along each housing its mount attaches: station and height are dashes. The message still tells Bobby he can cut bracket steel and lists only the bolt holes as missing. The positions should be given, or cutting put on hold. *(missing)*
2. The laser safety block prints "Do not stare into beam" under Class 3R. In the standard it cites, that is the warning for the weaker Class 2. Class 3R calls for "Avoid direct eye exposure", so the safety reviewer sees an understated precaution. *(fact or figure)*
3. The workbook says to meter the laser before shipping and accept anything under 59.2 mW. By the sheet's own stricter case, the 5 mW safety limit is reached at about 56 mW, so a laser in the forbidden class could pass. *(reasoning or advice)*
4. In the CAD file, the new text, dimensions, tables and housing outlines are fixed as black, so they almost disappear on the dark background most CAD programs use. They should use the colour that switches with the background, as the customer's file does. *(layout or craft)*

Slips that would do no harm:

1. The workbook claims every check updates when an input changes. Several passes only compare typed numbers, and the sunlight table starts too high for the wider filter, giving 4.2 times sunlight instead of about 3.5. *(does not work)*
2. Note 7 says the CAD model is full size, but Detail A is drawn four times size in the same space with typed-in dimensions. Measuring it gives 16 in where the label says 4. The note should exempt the detail. *(wording)*

The verdict: The optical design is sound: parts, positions, speed, accuracy, sunlight margin, laser class and cost all check out. Before steel is cut, the drawing needs the missing mount positions, and the laser warning wording and laser test limit need correcting.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks a stocked camera, lens, filter and laser that together meet every speed, accuracy, sunlight and laser class limit, with line-by-line checks. | It picks a workable stock camera, lens, filter and laser, and shows by calculation that they meet speed, sunlight, safety, space and budget limits. | It picks a stocked camera, lens, filter and laser that meet every speed, sunlight, safety and budget limit, with the calculations shown line by line. |
| What holds it back | It clears Bobby to cut bracket steel without saying where along each housing the mounts attach. | The drawing leaves the mount station and height blank, yet the message tells Bobby he can cut bracket steel. | The drawing leaves the mount station and height blank while telling Bobby he can cut bracket steel. |
| Why this grade | The core design is sound, fits the space, budget and dates, and is clearly explained. Missing mount positions, a too-mild laser warning and a loose laser test limit need quick fixes, but most professionals would leave bigger gaps. | The optical design is sound, avoids the unsuitable stock parts and is checked against every requirement. Missing mount positions, a too-mild laser warning and a loose metering limit need a quick revision, not a redesign. | The design works, fits the space and budget, and can be ordered Monday. Missing mount positions, a too-mild laser warning, a loose power check and poor CAD colours need a quick revision, not a redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed geometry independently (camera angle 35.02°, field 28.19 in at +4, 0.0160 in/pt, row height 0.0290 in, repeatability 0.0072 in): matches
- Recomputed frame rate 329.6/s, top speed 374 ft/min, smear 0.021 in, data rate, and defocus blur: match
- Recomputed irradiance, direct-sun band (8.61 W/m², 6.55x), bark and maple electrons, and filter edges: match
- Recomputed emission through 7 mm at 100 mm: 4.22 mW on a flat line, 4.45 mW if uniform in angle; both are under 5 mW
- Checked all 15 parts against the stock list for part no., price, lead time and stock, and against the DR-03 ship list; total of \$6,071 is correct
- Checked the reasons given for rejecting other stock parts: they hold
- Measured the DXF: datum, envelope, cross-ties, housings, pupil, laser face and all clearances agree with the table and with MHL-EDG-041
- Measured PDF sheet: 11x17, main views at 1 in = 1 ft, no unreadable text
- Recalculated the workbook in LibreOffice: 42 pass, 0 fail, 2 open as stated; then changed blue inputs to test the checks
- Checked the message figures against the workbook and drawing: they agree

Inspector 2:

- Geometry reworked independently (axis angle 35.02 deg, camera field 28.2 in, laser line 29.8 in, point spacing 0.0160 in, row/4 = 0.0072 in): all match
- Frame rate 329.6/s at 176 rows, 374 ft/min with reserve, smear 0.021 in, data rate 86.5 MB/s: all correct
- Defocus blur at f/2.8 (3.8 and 3.5 um) and filter shift with angle and temperature: correct and within the rules
- Light budget (bark 2,730 e-, worst corner 1,037 e-, maple 23,651 e-) and laser/sun ratio 6.55: correct; site readings match the source file
- Laser emission: 50 mW x 7 / 82.8 mm = 4.22 mW, under 5 mW: correct
- Parts list: part numbers, prices, leads and stock counts match the January list; total \$6,071 is correct; all DR-03 ship-with items are present
- Workbook recalculated in LibreOffice: no value changed, 42 pass / 0 fail / 2 open confirmed
- DXF coordinates: housings, pupil, exit face, envelope and base geometry match the tables and MHL-EDG-041; clearances are correct
- PDF sheet: 11x17, scale 1 in = 1 ft holds, readable, only minor text-over-line crossings
- Checked the laser warning wording, the bracket location table and the DXF layer colors: problems found, listed below

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Camera CA-1012 (1920 x 1200, 5.86 um, GigE) is the clear pick. CA-1005 gives about 0.023 in per pixel (limit 0.020); CA-1015 has a 5 week lead against a 3/10/26 ship date; CA-1021 is USB3 with a 5 m limit against a 65 ft run; CA-1030 is 10 weeks and needs 10GigE. CA-0930 is not for sale.
   - The work **agrees**
2. Lens LN-1610, 16 mm with 16 mm image circle. Field must be at least 27.3 in (26 in x 1.05) at 4 in above chain. At that field 12 mm puts the camera housing below the 30 in floor of the envelope; opening the field to about 31 to 33 in lifts it clear, but the 25 degree field edge leaves the 665/35 filter at about 667.0 nm, no margin. 25 mm puts the housing out of the envelope. LN-1602 has an 11.0 mm circle, short of the 11.25 mm sensor width.
   - The work **agrees**
3. Camera position at the minimum field: for a 30 degree angle the entrance pupil is about 37.1 in above chain top and 20.3 in along the line from the laser sheet; housing spans about 34.8 to 48.0 in above chain. Angles of roughly 25 to 40 degrees work: below about 24.3 degrees repeatability misses 0.010 in, and near 40 to 41 degrees the housing drops under 30 in and frame rate nears the 281.6/s floor. Slightly larger fields shift these figures.
   - The work **agrees**
4. Resolution at 30 degrees: field about 29.9 in at 1/4 in below chain top, so 0.0156 in per pixel (limit 0.020). One row covers about 0.0325 in of height there, so repeatability at 1/4 row is about 0.008 in (limit 0.010).
   - The work **agrees**
5. Speed: 320 ft/min = 64 in/s, at 1/4 in spacing = 256 profiles/s (281.6 with the 1.1 rule). At 30 degrees the scan height covers about 143 rows, ROI about 160 rows, frame rate about 360/s. Exposure limit is 1/16 in / 64 in/s = 0.977 ms.
   - The work **agrees**
6. Laser LS-6650-45 (660 nm, 50 mW, 45 degree fan). Emission through 7 mm at 100 mm is 50 x 7 / 82.8 = about 4.2 mW, under the 5 mW Class 3R limit. The 100 mW, 80 mW (450 nm) and 50 mW/30 degree units come out 3B. Exit face must be between about 37 and 48 in above chain: line at least 27.3 in wide at 4 in height, and 10 in housing under 58 in.
   - The work **agrees**
7. Filter FL-665-35 (665 nm, 35 nm FWHM, M35.5). At the 19.4 degree field edge the band shifts about 9 nm, leaving 647.5 to 673 nm common, which covers the laser range 650 to 667 nm. FL-660N-35 (10 nm) loses the line at the edges. In direct sun (reading C, about 0.25 W/m2/nm, 8.7 W/m2 in band) laser to ambient is about 6.5:1 with the laser at 40 in (rule 5:1); the 65 nm filter gives about 3.5:1 and the 30 mW laser about 3.9:1.
   - The work **agrees**
8. Light and focus at f/4, laser at 40 in, 0.5 ms: about 2,100 e- on wet bark (floor 1,000) and about 16,000 e- on hard maple at 4 in height (ceiling 25,600), so 0.24 to 0.80 ms works. Defocus under one pixel needs about +/-47 mm along the axis at 30 degrees; f/4 gives about -89/+108 mm, f/2.8 also passes, so no tilt adapter. Parts list with the full DR-03 kit (two mounts, two air purge kits, three 75 ft cables) totals \$6,071.00 at list, under the \$7,500 PO, all from stock.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
