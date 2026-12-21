# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Art\_search\_notes\_NMEM-004.pdf

[Open the file](inputs/Art_search_notes_NMEM-004.pdf) · PDF, 35 KB

```
Alvarado Thayer LLP   Privileged and confidential   NMEM-004-PR
Page 1
Quick art search: ribbed liquid-cell windows
Alvarado Thayer LLP, Boston. Rachel Alvarado, March 27, 2026. Our ref. NMEM-004-PR
Privileged and confidential. About three hours of searching, not a full search.
Gabriel, these are the ones that came closest. I have put down what each one shows. Section 10 of the form is
where your engineers tell me how yours differs.
D1. US 9,714,308 B2, "Liquid cell with spacing posts," Corvane Instruments, issued July 2017
Two-chip liquid cell for electron microscopy. 50 nm SiN windows on both chips. Posts 100 to 500 nm tall stand
on the base window, on the liquid side, and keep the two windows from touching when the cell is loaded.
The lid rests on the posts and is not attached to them. The text says the posts "prevent collapse". Outward
bowing is mentioned as a remaining limitation (col. 7).
D2. US 2019/0287431 A1, "Multi-aperture electron-transparent window," Hallam Scientific BV,
published September 2019
Thick carrier film (1 µm SiN) with a field of small holes, 5 to 10 µm across, each closed by a 10 to 20 nm film.
Bowing is small because each hole is small.
Clear area is 35% of the window in the example. The film is laid over the finished carrier, so one face of the
window has 1 µm steps. Can be used as a closed two-chip cell.
D3. US 8,952,117 B2, "Silicon-ribbed radiation window," Orrin X-Ray Corp., issued February 2015
X-ray detector window. A polymer or SiN film sits on ribs of single-crystal silicon left behind when the wafer is
etched from the back through a mask. Ribs 20 to 60 µm wide, 100 to 400 µm deep, pitch 150 to 300 µm. Open
area 75 to 80%.
The ribs are the wafer itself. No trench, no fill. Holds 1 atm over a 7 mm opening.
D4. T. Oyelaran and B. Finch, "Trench-refilled polysilicon stiffeners for pressure-sensor diaphragms," J.
Micro. Fabr. Syst. 21 (2011) 045012
Trenches 2 µm wide and 8 to 12 µm deep are etched in silicon, lined with 200 nm of thermal oxide, refilled
with LPCVD polysilicon. The same polysilicon, 1.5 µm thick, is the diaphragm. Back side etched in KOH,
stopping on the oxide, and the oxide is then removed in HF. Leaves a diaphragm with polysilicon ribs on the
back.
Closest on how the ribs are made. Nothing on windows, electrons or liquid. Ribs stop "at or inside" the
diaphragm edge to keep it flexible there.
D5. US 10,438,266 B2, "Bonded nanochannel specimen cell," Corvane Instruments, issued October
2019
Two wafers permanently bonded with a 100 nm channel between them and many narrow (4 µm) window
strips. Very little bowing.
Sample has to be flowed in through the ends of the channel. It cannot be opened, and nothing bigger than the
channel goes in.
D6. Neponset LC-50 flat window chips
Your own product, on sale since 2021 and in your catalog, so it is art against you too. 50 nm low-stress SiN, 50
x 200 µm window, no support.
```

## ELN\_export\_job2511.pdf

[Open the file](inputs/ELN_export_job2511.pdf) · PDF, 265 KB

```
--- page 1 of 5 ---
Neponset Membranes, Inc.   Confidential   ELN export, job 2511
Page 1
Job 2511: stiff windows for liquid cells
Electronic notebook export, entries 001 to 012, exported 2026-04-10. Neponset Membranes, Inc., Unit 6, 84 Readville Yard Road, Hyde
Park, Boston, MA 02136
ELN-2511-001
2025-06-10
Gabriel Rice
Kickoff: windows bow out in liquid cells
Third complaint this spring about LC-50 in liquid work. Two flat window chips, 150 nm spacer, so the customer
expects about 150 nm of liquid. Once the holder is under vacuum both windows bow out and the liquid in the
middle ends up microns thick. Resolution goes away exactly where people want to look.
What I want: each window moves 200 nm or less at 1 atm. Keep at least 85% of the window clear. Keep it a
two-piece cell, people have to be able to put a sample on one chip and close it. Keep the 50 x 200 µm window
and the 200 µm wafers so it fits existing holders. No obvious idea from me, going narrower just loses field of
view. Over to Kwame and Wei.
Signed electronically: Gabriel Rice, 2025-06-10. Read and understood: K. Nichols, 2025-06-10.
ELN-2511-002
2025-06-17
Kwame Nichols
Idea: thin deep ribs on the vacuum side, made by filling trenches
Put ribs across the short (50 µm) direction, on the vacuum side only. To make them: etch narrow trenches in
the front of the wafer first, fill them with the window material, then do the normal KOH from the back. The
silicon between the trenches goes away and leaves the ribs hanging off the membrane. The liquid side is what
used to be the wafer surface so it stays flat.
Numbers. Treat one rib as a beam clamped at both ends, L = 50 µm, 0.5 µm wide, E = 250 GPa. At 5 µm pitch it
carries about 0.51 N/m at 1 atm. Centre sag = qL4/384EI. 1 µm deep: about 0.8 µm. 4 µm deep: about 12 nm.
Goes as depth cubed, so depth is the thing to push, and the ribs can stay thin and cost little area (0.5 in 5 µm is
10%). Ignores tension, which can only help.
Between ribs the film still bows, but over 4.5 µm instead of 50. Start with all-nitride fill since we have it.
Signed electronically: Kwame Nichols, 2025-06-17. Read and understood: W. Ward, 2025-06-18.

--- page 2 of 5 ---
Neponset Membranes, Inc.   Confidential   ELN export, job 2511
Page 2
ELN-2511-003
2025-07-09
Kwame Nichols
Lot R1: all-nitride ribs. Not good
Trenches 0.50 µm wide, 4 µm deep, filled with low-stress LPCVD nitride (260 nm to close). They fill fine. The
problem is getting back to a thin window: 260 nm has to come down to 30 nm by RIE in the same material, so
there is nothing to stop on. Windows on one wafer ran from 14 to 47 nm, some etched through. Thickness
scatter is not something we can sell.
Ribs themselves look good where the window survived.
Signed electronically: Kwame Nichols, 2025-07-09. Read and understood: C. Martinez, 2025-07-09.
ELN-2511-004
2025-07-22
Kwame Nichols
Lot R2: alumina in bare trenches, nitride on top. Not good
Filled the bare silicon trenches with ALD Al2O3, stripped the top, then put 30 nm nitride over everything.
Window thickness is right this time. But KOH reaches the alumina as soon as the silicon around the rib is gone
and eats it. After release: empty nitride windows with no ribs, or stubs. 0 of 40 usable.
Signed electronically: Kwame Nichols, 2025-07-22. Read and understood: W. Ward, 2025-07-22.
ELN-2511-005
2025-07-29
Wei Ward
Idea: nitride skin first, then alumina core
Swap the order from R2. Grow the 30 nm nitride first. LPCVD is conformal so the same film lines the trench
and is the window. Then fill what is left of the trench with ALD alumina and take the alumina off the top.
Two things at once: (1) the skin is the etch-back stop. Phosphoric at 60 °C takes ALD alumina and does not
touch nitride, so the window thickness is just the deposition thickness. Fixes R1. (2) KOH comes from the back
and only ever sees nitride. Fixes R2. No seam between rib and window either, it is one film.
Fill rule: alumina thickness has to be more than half of (trench width minus two skins). For 0.50 and 30 nm that
is 220 nm. Use 240.
Core does not have to be alumina. Anything ALD puts down conformally that strips selectively to nitride: HfO2,
TiO2, an Al2O3/TiO2 laminate. Not tried. Al2O3 is fast and cheap here.
Signed electronically: Wei Ward, 2025-07-29. Read and understood: K. Nichols, 2025-07-29.

--- page 3 of 5 ---
Neponset Membranes, Inc.   Confidential   ELN export, job 2511
Page 3
ELN-2511-006
2025-08-06
Wei Ward
How thin can the skin be? KOH coupons
Blanket nitride over 4 µm trenches, alumina filled, back-released in 30% KOH at 80 °C. Looked for attacked
cores in the microscope, 20 ribs per coupon.
Skin (nm)
Ribs with core attack
Comment
10
13 of 20
pinholes
20
0 of 20
30
0 of 20
use this
50
0 of 20
fine, but thicker window than we want
20 nm is the floor I would trust. Over 50 nothing stops working, the electrons just have more to get through.
Caleb ran the KOH from my run sheet.
Signed electronically: Wei Ward, 2025-08-06. Read and understood: K. Nichols, 2025-08-07.
ELN-2511-007
2025-08-27
Kwame Nichols
Lot R3: skin/core ribs work, windows tear at the rib ends. Run the ribs into the frame
First skin/core lot. Ribs survive KOH, windows are 30 nm. But I had drawn the ribs 44 µm long, stopping 3 µm
short of each long edge, because I was worried about the corner. Wrong way round: the film tears at the rib
tips. 5 of 40 windows intact after release, and those tore on first pump-down.
Fix: run each rib past the window edge so the end is buried in the silicon frame and properly clamped. KOH
wall is at 54.7°, so a 4 µm rib is fully buried 4/1.41 = 2.8 µm in from the edge. Add 2 µm for front-back
alignment and 3.5 µm for ±5 µm of wafer thickness. 8.3 µm, call it 10. Ribs now 70 µm long.
Signed electronically: Kwame Nichols, 2025-08-27. Read and understood: W. Ward, 2025-08-27.
ELN-2511-008
2025-09-25
Kwame Nichols
Lot R4: first one that works
4 µm ribs, 5 µm pitch, 10 µm into the frame at each end, skin/core. Released 2025-09-23: 37 of 40 windows
intact.
Today Jason pumped R4-12 on the interferometer: 57 nm maximum at 101 kPa. Flat 30 nm chip on the same
rig right after: 1.4 µm. Then cycled R4-12 twenty times between 0 and 101 kPa: still 57 nm, no damage. Meets

--- page 4 of 5 ---
Neponset Membranes, Inc.   Confidential   ELN export, job 2511
Page 4
everything on Gabriel's list.
Signed electronically: Kwame Nichols, 2025-09-25. Read and understood: J. Li, 2025-09-25.
ELN-2511-009
2025-10-15
Kwame Nichols
Lot R5 plan: map depth and pitch
Depth 1, 2, 4 µm (one wafer each) by pitch 5, 10, 20 µm (all on each wafer), plus a flat 30 nm wafer and LC-50
from stock. Rib width 0.50 µm, skin 30 nm, 10 µm into the frame, same throughout. Six chips of each for
deflection, three of those go on to burst. Traveler has the process.
Signed electronically: Kwame Nichols, 2025-10-15. Read and understood: W. Ward, 2025-10-15.
ELN-2511-010
2025-11-07
Jason Li
Lot R5: measurements done
Everything is in R5_deflection_and_burst.xlsx, raw, averages not written up. The movement has two parts and
you can see both in the line profile: the whole rib sags, and the film bows between ribs. Depth fixes the first
and does nothing for the second. At 20 µm pitch the film alone is about 0.36 µm, whatever the rib does.
Burst rig tops out at 405 kPa, so for the stiff ones all we know is that they are above that. One chip lost in
handling (W1-09).
Signed electronically: Jason Li, 2025-11-07. Read and understood: K. Nichols, 2025-11-10.
ELN-2511-011
2025-12-09
Kwame Nichols
Lot R6: lid and base pairs shipped to Pedro Knight
Repeat of the 4 µm / 5 µm design, 30 nm skin. Base chips also get 150 nm SiO2 spacer pads outside the
window (traveler step 100). Assembled with both flat faces toward the liquid and both sets of ribs outward.
We do not try to line the lid ribs up with the base ribs (they run the same way, offset is whatever it is). Worst
case they block 20% between them, best case 10%. Sent 4 ribbed pairs and 2 flat 30 nm pairs. NDA with
Fenway is in place (2025-12-03).
Signed electronically: Kwame Nichols, 2025-12-09. Read and understood: W. Ward, 2025-12-09.

--- page 5 of 5 ---
Neponset Membranes, Inc.   Confidential   ELN export, job 2511
Page 5
ELN-2511-012
2026-02-03
Jason Li
Variations, from lunch with Kwame and Wei
Mine: for a big square window (say 200 x 200 µm) ribs one way are too long. Run them both ways, a grid,
trenches cross and fill in the same steps. Crossing points are wider than 0.50 so the fill has to be checked
there, or open up the crossing with a gap. Idea only, not built.
Wei: cap the liquid side with 3 to 5 nm of nitride or SiO2 after etch-back, so the sample never touches the
alumina at the rib tops. Not built.
Kwame: one chip ribbed and the other flat but narrow would be cheaper and may be enough for some users.
Not built. Same ribs should work for gas cells and for X-ray windows, nothing about it is special to liquid.
Kwame on ranges he would expect to work: rib width 0.3 to 1.0 µm (narrower and the litho and fill get hard,
wider blocks too much), depth 2 to 8 µm, pitch 3 to 10 µm, skin 20 to 50 nm. Tested so far only 0.50 wide, 1 to
4 deep, 5 to 20 pitch.
Signed electronically: Jason Li, 2026-02-03. Read and understood: K. Nichols, W. Ward, 2026-02-03.
```

## Fenway\_core\_report\_2026-01-20.pdf

[Open the file](inputs/Fenway_core_report_2026-01-20.pdf) · PDF, 35 KB

```
Fenway Institute Electron Microscopy Core   Confidential
Page 1
Imaging report: ribbed liquid-cell windows
Fenway Institute Electron Microscopy Core, Boston, MA
To: Kwame Nichols, Neponset Membranes, Inc.
From: Pedro Knight, Core Manager
Date: January 20, 2026. Work done January 12 to 16, 2026.
Confidential under NDA dated December 3, 2025
What I ran
Your lid and base pairs, assembled in our static liquid holder with 10 nm gold particles in water, 200 kV TEM.
Pairs 1 to 3 ribbed, pairs 5 and 6 flat 30 nm. Ribbed pair 4 was not used, I still have it in the dry box along with
the used chips. I followed your assembly note and changed nothing.
Water thickness
From the energy-loss log-ratio, with 310 nm as the mean free path in water at 200 kV (our own calibration)
and the two nitride windows subtracted. "Centre" is the middle of the window, midway between ribs.
"Corner" is within 5 µm of a window corner.
Pair
Type
Centre (nm)
Corner (nm)
Window clear of ribs
1
ribbed
255
160
82%
2
ribbed
272
166
81%
3
ribbed
262
158
85%
5
flat 30 nm
too thick to measure, over 1,900
410
100%
6
flat 30 nm
too thick to measure, over 1,900
385
100%
On the flat pairs there was no usable zero-loss peak at the centre (t/λ above 6), so that number is a floor and
not a measurement.
Image sharpness
20 to 80% edge width on 10 nm gold at the window centre, bright field, 25 particles per pair, same dose and
defocus procedure.
Pair
Type
Edge width (nm), mean ± s.d.
1
ribbed
1.9 ± 0.3
2
ribbed
2.1 ± 0.4
3
ribbed
1.9 ± 0.3
5
flat 30 nm
6.6 ± 1.5
6
flat 30 nm
7.1 ± 1.8
Other things
No leaks and no broken windows in 5 runs of about 2 hours each. The ribs are black in the image and easy to
steer around. The space between two ribs is big enough for a full frame at normal working magnifications.
Tilting toward a rib shadows part of the bay, so this is better for work at zero or small tilt.
Pedro Knight
```

## Invention\_Disclosure\_Form\_NMEM-004.docx

[Open the file](inputs/Invention_Disclosure_Form_NMEM-004.docx) · Word document, 40 KB

**Alvarado Thayer LLP**

**Invention Disclosure Form**

Privileged and confidential. Prepared at the request of counsel to obtain legal advice.

| **Client**          | Neponset Membranes, Inc. |
|---------------------|--------------------------|
| **Our reference**   | NMEM-004-PR              |
| **Attorney**        | Rachel Alvarado          |
| **Prepared by**     |                          |
| **Date sent to us** |                          |

*Grey notes tell you what we need. Delete them as you go if you like. Plain engineering language, please. I will turn it into patent language. Say what you measured as measured and what you only expect as expected, because the two get different treatment in an application. Write enough that another engineer in your field could build the thing from this form alone.*

#### 1. Title

*Short and descriptive. No product names.*

#### 2. People

*2a. Everyone who contributed an idea to anything in sections 7 or 8. Say which idea and where it is written down. Do not decide who is legally an inventor, that is my job. Home addresses and citizenship come later.*

| **Name** | **Employer and status at the time** | **Idea contributed** | **Record and date** |
|----------|-------------------------------------|----------------------|---------------------|
|          |                                     |                      |                     |
|          |                                     |                      |                     |
|          |                                     |                      |                     |
|          |                                     |                      |                     |

*2b. People who did work on it but did not add to the idea, inside or outside the company.*

| **Name** | **Organization** | **What they did** |
|----------|------------------|-------------------|
|          |                  |                   |
|          |                  |                   |
|          |                  |                   |
|          |                  |                   |

#### 3. Dates

*Give the record for each (notebook entry, lot, report).*

| **Event**                                      | **Date** | **Record** |
|------------------------------------------------|----------|------------|
| First written down, each main part of the idea |          |            |
| First built                                    |          |            |
| First tested and shown to work                 |          |            |
| Later builds and tests                         |          |            |

#### 4. Disclosure, offers and use outside the company

*Everything that has happened and everything that is planned: talks, posters, abstracts, papers, web pages, quotes, sales, samples, outside testing. For each, who saw it, what it showed and what it did not, and whether they were under a confidentiality agreement. Quotes count even if nobody bought.*

| **Date** | **What and to whom** | **Confidential?** | **What it revealed** |
|----------|----------------------|-------------------|----------------------|
|          |                      |                   |                      |
|          |                      |                   |                      |
|          |                      |                   |                      |
|          |                      |                   |                      |
|          |                      |                   |                      |

*Filing deadlines that follow from these dates, as you understand them. I will confirm.*

#### 5. Funding and other parties

*Grants or government contracts, customers who paid for work, outside facilities, contractors, anyone who might have a claim.*

#### 6. The problem

*What goes wrong today, how badly (numbers), and why the obvious fixes do not solve it.*

#### 7. The invention

##### 7a. In two or three sentences

##### 7b. Structure

*Describe the device part by part, using the part numbers on your drawings. Give dimensions and materials.*

##### 7c. How it is made

*In order, with the settings you used. Point out the steps the result depends on and say why.*

##### 7d. How it works

*Why it solves the problem in section 6.*

##### 7e. Ranges

*For each dimension or setting that matters: the value in your preferred version, the range you have tested, the range you would expect to work, and the reason for the limits.*

| **Feature** | **Preferred** | **Tested** | **Expected to work** | **Why these limits** |
|-------------|---------------|------------|----------------------|----------------------|
|             |               |            |                      |                      |
|             |               |            |                      |                      |
|             |               |            |                      |                      |
|             |               |            |                      |                      |
|             |               |            |                      |                      |
|             |               |            |                      |                      |

#### 8. Variations

*Other materials, shapes, ways of making it, other uses. Say which have been built. Include what you tried that failed, and why.*

#### 9. Results

*A table of averages with the number of samples, and the spread. Always show the comparison with what existed before. Say how it was measured and give any limits of the equipment. Attach raw data only if I ask.*

#### 10. Closest known art

*Take the references in my search notes plus anything else you know of, including your own products. Be candid about what each one already has.*

| **Reference** | **What it already has** | **What it lacks compared with yours** |
|---------------|-------------------------|---------------------------------------|
|               |                         |                                       |
|               |                         |                                       |
|               |                         |                                       |
|               |                         |                                       |
|               |                         |                                       |
|               |                         |                                       |

#### 11. What you think is new

*Number the features from the most important down. Start with the broadest statement you believe is both new and works, then the narrower ones that add to it. Not claims, just sentences.*

#### 12. Drawings

*Put them at the end of this form, one to a page, numbered FIG. 1, FIG. 2 and so on. Black lines on white, no color or shading, parts marked with numbers (10, 12, 14 ...) and lead lines, the same number for the same part in every figure. They need not be to scale, but say so. At least: a plan view, a section across the ribs, a section along one rib showing its end, the assembled cell, the process in steps, and the main result as a graph. A photograph or micrograph can go in as an extra figure. List them here.*

| **FIG.** | **What it shows** |
|----------|-------------------|
|          |                   |
|          |                   |
|          |                   |
|          |                   |
|          |                   |
|          |                   |
|          |                   |
|          |                   |

*Part numbers used.*

| **No.** | **Part** |
|---------|----------|
|         |          |
|         |          |
|         |          |
|         |          |
|         |          |
|         |          |
|         |          |
|         |          |

#### 13. Signatures

*Leave blank. We collect these by e-signature once I have settled section 2.*

| **Name** | **Signature** | **Date** |
|----------|---------------|----------|
|          |               |          |
|          |               |          |
|          |               |          |

## R5-W3\_rib\_section\_SEM.png

[Open the file](inputs/R5-W3_rib_section_SEM.png) · picture, 869 KB

Picture, 1280 x 1024 pixels (869 KB).

## R5\_deflection\_and\_burst.xlsx

[Open the file](inputs/R5_deflection_and_burst.xlsx) · Excel workbook, 18 KB

**Sheet: Deflection**

| Lot R5 - window deflection at 1 atm (job 2511) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| White-light interferometer (WLI), scanned from the flat side, rib side pumped. dP = 101 kPa. Window 50 x 200 um. Both columns measured at the middle of the window, relative to the Si frame. |   |   |   |   |   |   |   |   |   |   |
| Rib = deflection on the rib nearest window centre. Bay = deflection midway between the two centre ribs (the maximum). Flat chips: centre of window only. 5 nm AuPd flash for reflectivity, no correction. |   |   |   |   |   |   |   |   |   |   |
| Chip | Wafer | Type | Rib depth, nominal (um) | Rib pitch (um) | Film (nm) | Rib deflection (nm) | Bay / max deflection (nm) | Date | By | Remarks |
| R5-W1-01 | W1 | ribbed | 1 | 5 | 30 | 487 | 519 | 2025-11-04 | JL |   |
| R5-W1-02 | W1 | ribbed | 1 | 5 | 30 | 441 | 476 | 2025-11-04 | JL |   |
| R5-W1-03 | W1 | ribbed | 1 | 5 | 30 | 454 | 490 | 2025-11-04 | JL |   |
| R5-W1-04 | W1 | ribbed | 1 | 5 | 30 | 461 | 495 | 2025-11-04 | JL |   |
| R5-W1-05 | W1 | ribbed | 1 | 5 | 30 | 438 | 475 | 2025-11-04 | JL |   |
| R5-W1-06 | W1 | ribbed | 1 | 5 | 30 | 470 | 502 | 2025-11-04 | JL |   |
| R5-W1-07 | W1 | ribbed | 1 | 10 | 30 | 745 | 867 | 2025-11-04 | JL |   |
| R5-W1-08 | W1 | ribbed | 1 | 10 | 30 | 682 | 792 | 2025-11-04 | JL |   |
| R5-W1-09 | W1 | ribbed | 1 | 10 | 30 |   |   | 2025-11-04 | JL | broke loading into the chuck (tweezers) - no data |
| R5-W1-10 | W1 | ribbed | 1 | 10 | 30 | 680 | 802 | 2025-11-04 | JL |   |
| R5-W1-11 | W1 | ribbed | 1 | 10 | 30 | 731 | 848 | 2025-11-04 | JL |   |
| R5-W1-12 | W1 | ribbed | 1 | 10 | 30 | 686 | 804 | 2025-11-04 | JL |   |
| R5-W1-13 | W1 | ribbed | 1 | 20 | 30 | 969 | 1342 | 2025-11-04 | JL |   |
| R5-W1-14 | W1 | ribbed | 1 | 20 | 30 | 1025 | 1363 | 2025-11-04 | JL |   |
| R5-W1-15 | W1 | ribbed | 1 | 20 | 30 | 899 | 1267 | 2025-11-04 | JL |   |
| R5-W1-16 | W1 | ribbed | 1 | 20 | 30 | 969 | 1281 | 2025-11-04 | JL |   |
| R5-W1-17 | W1 | ribbed | 1 | 20 | 30 | 1018 | 1377 | 2025-11-04 | JL |   |
| R5-W1-18 | W1 | ribbed | 1 | 20 | 30 | 1018 | 1412 | 2025-11-04 | JL |   |
| R5-W2-01 | W2 | ribbed | 2 | 5 | 30 | 110 | 143 | 2025-11-05 | JL |   |
| R5-W2-02 | W2 | ribbed | 2 | 5 | 30 | 113 | 147 | 2025-11-05 | JL |   |
| R5-W2-03 | W2 | ribbed | 2 | 5 | 30 | 101 | 135 | 2025-11-05 | JL |   |
| R5-W2-04 | W2 | ribbed | 2 | 5 | 30 | 110 | 147 | 2025-11-05 | JL | fibre on window, blew off and rescanned; second scan recorded |
| R5-W2-05 | W2 | ribbed | 2 | 5 | 30 | 110 | 144 | 2025-11-05 | JL |   |
| R5-W2-06 | W2 | ribbed | 2 | 5 | 30 | 114 | 150 | 2025-11-05 | JL |   |
| R5-W2-07 | W2 | ribbed | 2 | 10 | 30 | 237 | 358 | 2025-11-05 | JL |   |
| R5-W2-08 | W2 | ribbed | 2 | 10 | 30 | 237 | 354 | 2025-11-05 | JL |   |
| R5-W2-09 | W2 | ribbed | 2 | 10 | 30 | 222 | 336 | 2025-11-05 | JL |   |
| R5-W2-10 | W2 | ribbed | 2 | 10 | 30 | 225 | 340 | 2025-11-05 | JL |   |
| R5-W2-11 | W2 | ribbed | 2 | 10 | 30 | 208 | 335 | 2025-11-05 | JL |   |
| R5-W2-12 | W2 | ribbed | 2 | 10 | 30 | 229 | 342 | 2025-11-05 | JL |   |
| R5-W2-13 | W2 | ribbed | 2 | 20 | 30 | 391 | 734 | 2025-11-05 | JL |   |
| R5-W2-14 | W2 | ribbed | 2 | 20 | 30 | 384 | 743 | 2025-11-05 | JL |   |
| R5-W2-15 | W2 | ribbed | 2 | 20 | 30 | 391 | 749 | 2025-11-05 | JL |   |
| R5-W2-16 | W2 | ribbed | 2 | 20 | 30 | 409 | 759 | 2025-11-05 | JL |   |
| R5-W2-17 | W2 | ribbed | 2 | 20 | 30 | 418 | 790 | 2025-11-05 | JL |   |
| R5-W2-18 | W2 | ribbed | 2 | 20 | 30 | 407 | 774 | 2025-11-05 | JL |   |
| R5-W3-01 | W3 | ribbed | 4 | 5 | 30 | 17 | 51 | 2025-11-06 | JL |   |
| R5-W3-02 | W3 | ribbed | 4 | 5 | 30 | 16 | 50 | 2025-11-06 | JL | line profile on LineProfile tab |
| R5-W3-03 | W3 | ribbed | 4 | 5 | 30 | 19 | 54 | 2025-11-06 | JL |   |
| R5-W3-04 | W3 | ribbed | 4 | 5 | 30 | 17 | 52 | 2025-11-06 | JL |   |
| R5-W3-05 | W3 | ribbed | 4 | 5 | 30 | 18 | 54 | 2025-11-06 | JL |   |
| R5-W3-06 | W3 | ribbed | 4 | 5 | 30 | 17 | 55 | 2025-11-06 | JL |   |
| R5-W3-07 | W3 | ribbed | 4 | 10 | 30 | 34 | 167 | 2025-11-06 | JL |   |
| R5-W3-08 | W3 | ribbed | 4 | 10 | 30 | 33 | 154 | 2025-11-06 | JL |   |
| R5-W3-09 | W3 | ribbed | 4 | 10 | 30 | 35 | 152 | 2025-11-06 | JL |   |
| R5-W3-10 | W3 | ribbed | 4 | 10 | 30 | 33 | 153 | 2025-11-06 | JL |   |
| R5-W3-11 | W3 | ribbed | 4 | 10 | 30 | 35 | 144 | 2025-11-06 | JL |   |
| R5-W3-12 | W3 | ribbed | 4 | 10 | 30 | 35 | 149 | 2025-11-06 | JL |   |
| R5-W3-13 | W3 | ribbed | 4 | 20 | 30 | 67 | 435 | 2025-11-06 | JL |   |
| R5-W3-14 | W3 | ribbed | 4 | 20 | 30 | 66 | 405 | 2025-11-06 | JL | one rib short at the litho step edge, outside centre bays |
| R5-W3-15 | W3 | ribbed | 4 | 20 | 30 | 65 | 437 | 2025-11-06 | JL |   |
| R5-W3-16 | W3 | ribbed | 4 | 20 | 30 | 72 | 421 | 2025-11-06 | JL |   |
| R5-W3-17 | W3 | ribbed | 4 | 20 | 30 | 67 | 431 | 2025-11-06 | JL |   |
| R5-W3-18 | W3 | ribbed | 4 | 20 | 30 | 69 | 407 | 2025-11-06 | JL |   |
| R5-W4-01 | W4 | flat |   |   | 30 |   | 1350 | 2025-11-06 | JL |   |
| R5-W4-02 | W4 | flat |   |   | 30 |   | 1360 | 2025-11-06 | JL |   |

… (10 more rows in the original file)

**Sheet: Burst**

| Lot R5 - burst, same rig, rib side pumped / flat side pressurised, ramp about 10 kPa/s |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rig regulator stops at 405 kPa. "No break" = went to 405 kPa and held 60 s. |   |   |   |   |   |   |   |   |
| Chip | Rib depth, nominal (um) | Rib pitch (um) | Film (nm) | Burst dP (kPa) | Result | Where it broke | Date | By |
| R5-W1-01 | 1 | 5 | 30 | 320 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-03 | 1 | 5 | 30 | 315 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-05 | 1 | 5 | 30 | 335 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-07 | 1 | 10 | 30 | 290 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-10 | 1 | 10 | 30 | 320 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-11 | 1 | 10 | 30 | 305 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W1-13 | 1 | 20 | 30 | 230 | Broke | mid bay | 2025-11-07 | CM |
| R5-W1-15 | 1 | 20 | 30 | 215 | Broke | mid bay | 2025-11-07 | CM |
| R5-W1-17 | 1 | 20 | 30 | 250 | Broke | mid bay | 2025-11-07 | CM |
| R5-W2-01 | 2 | 5 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W2-03 | 2 | 5 | 30 | 390 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W2-05 | 2 | 5 | 30 | 400 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W2-07 | 2 | 10 | 30 | 300 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W2-09 | 2 | 10 | 30 | 365 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W2-11 | 2 | 10 | 30 | 375 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W2-13 | 2 | 20 | 30 | 240 | Broke | mid bay | 2025-11-07 | CM |
| R5-W2-15 | 2 | 20 | 30 | 280 | Broke | mid bay | 2025-11-07 | CM |
| R5-W2-17 | 2 | 20 | 30 | 290 | Broke | mid bay | 2025-11-07 | CM |
| R5-W3-01 | 4 | 5 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-03 | 4 | 5 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-05 | 4 | 5 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-07 | 4 | 10 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-09 | 4 | 10 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-11 | 4 | 10 | 30 |   | No break |   | 2025-11-07 | CM |
| R5-W3-13 | 4 | 20 | 30 | 340 | Broke | mid bay | 2025-11-07 | CM |
| R5-W3-15 | 4 | 20 | 30 | 345 | Broke | mid bay | 2025-11-07 | CM |
| R5-W3-17 | 4 | 20 | 30 | 360 | Broke | mid bay | 2025-11-07 | CM |
| R5-W4-01 |   |   | 30 | 220 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W4-03 |   |   | 30 | 180 | Broke | long edge of window | 2025-11-07 | CM |
| R5-W4-05 |   |   | 30 | 205 | Broke | long edge of window | 2025-11-07 | CM |
| LC50-2213 |   |   | 50 | 305 | Broke | long edge of window | 2025-11-07 | CM |
| LC50-2215 |   |   | 50 | 280 | Broke | long edge of window | 2025-11-07 | CM |
| LC50-2217 |   |   | 50 | 295 | Broke | long edge of window | 2025-11-07 | CM |

**Sheet: LineProfile**

| WLI profile along the 200 um axis at mid-width, dP = 101 kPa. Zero = Si frame, positive = bowed out toward vacuum. |   |   |
|---|---|---|
| 0.5 um steps. R5-W3-02: 4 um ribs, 5 um pitch, first rib at x = 5 um. R5-W4-03: flat 30 nm. |   |   |
| x (um) | R5-W4-03 flat (nm) | R5-W3-02 ribbed (nm) |
| 0 | 0 | 0 |
| 0.5 | 19 | 6 |
| 1 | 53 | 21 |
| 1.5 | 75 | 29 |
| 2 | 116 | 35 |
| 2.5 | 149 | 38 |
| 3 | 187 | 37 |
| 3.5 | 229 | 32 |
| 4 | 256 | 27 |
| 4.5 | 296 | 15 |
| 5 | 329 | 7 |
| 5.5 | 368 | 16 |
| 6 | 403 | 31 |
| 6.5 | 440 | 38 |
| 7 | 485 | 41 |
| 7.5 | 518 | 47 |
| 8 | 549 | 47 |
| 8.5 | 587 | 42 |
| 9 | 625 | 31 |
| 9.5 | 658 | 19 |
| 10 | 700 | 16 |
| 10.5 | 719 | 23 |
| 11 | 739 | 34 |
| 11.5 | 764 | 41 |
| 12 | 793 | 48 |
| 12.5 | 835 | 50 |
| 13 | 864 | 48 |
| 13.5 | 889 | 44 |
| 14 | 920 | 33 |
| 14.5 | 934 | 21 |
| 15 | 958 | 14 |
| 15.5 | 987 | 23 |
| 16 | 1021 | 36 |
| 16.5 | 1022 | 42 |
| 17 | 1043 | 46 |
| 17.5 | 1058 | 51 |
| 18 | 1077 | 48 |
| 18.5 | 1090 | 43 |
| 19 | 1116 | 35 |
| 19.5 | 1137 | 23 |
| 20 | 1151 | 16 |
| 20.5 | 1153 | 23 |
| 21 | 1174 | 37 |
| 21.5 | 1196 | 43 |
| 22 | 1200 | 48 |
| 22.5 | 1224 | 49 |
| 23 | 1228 | 47 |
| 23.5 | 1237 | 43 |
| 24 | 1257 | 35 |
| 24.5 | 1258 | 21 |
| 25 | 1271 | 16 |
| 25.5 | 1279 | 24 |
| 26 | 1286 | 37 |
| 26.5 | 1288 | 43 |
| 27 | 1294 | 48 |
| 27.5 | 1302 | 52 |
| 28 | 1314 | 47 |

… (344 more rows in the original file)

## R5\_traveler.xlsx

[Open the file](inputs/R5_traveler.xlsx) · Excel workbook, 7 KB

**Sheet: R5 traveler**

| Neponset Membranes, Inc. - Process traveler |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lot R5   Job 2511   Started 2025-10-16   Closed 2025-11-03   Owner: K. Nichols   Operator: C. Martinez |   |   |   |   |   |   |   |
| W1 = 1 um ribs, W2 = 2 um ribs, W3 = 4 um ribs, W4 = flat control (skips 20-60). Each ribbed wafer carries 5, 10 and 20 um pitch chips.   (KSC) = run at Kendall Shared Cleanroom |   |   |   |   |   |   |   |
| Step | Operation | Tool | Recipe / target | Measured | Date | By | Notes |
| 10 | Incoming wafers | - | 100 mm Si (100), p-type, double-side polished, 200 +/- 5 um | W1 201, W2 198, W3 200, W4 202 um | 2025-10-16 | CM | Same wafer stock as LC-50 |
| 20 | Litho 1, front: rib trenches | i-line stepper (KSC) | Lines 0.40 um wide x 70 um long drawn, running across the 50 um direction, along &lt;110&gt; | Resist CD 0.40 - 0.41 um | 2025-10-17 | CM | 70 um = 50 um window + 10 um past each long edge |
| 30 | Trench etch | Bosch DRIE (KSC) | SF6 / C4F8. Depth 1.0 / 2.0 / 4.0 um | Depth 1.03 / 2.04 / 3.97 um; width 0.41 um | 2025-10-20 | CM | Sidewall scallops \~35 nm before smoothing |
| 40 | Strip and clean | Asher, piranha | O2 ash 10 min, piranha 10 min | OK | 2025-10-20 | CM |   |
| 50 | Smoothing oxidation | Wet oxidation tube | 100 nm SiO2, 1000 C | 101 nm on monitor | 2025-10-21 | CM | Takes out scallops and rounds the trench bottom |
| 60 | Oxide strip | BOE 7:1 | Strip to dewet + 30 s | Trench width 0.50 um (SEM, W3 scrap die) | 2025-10-21 | CM | 100 nm oxide eats \~44 nm Si per wall |
| 70 | Skin nitride, both sides | LPCVD (KSC) | Low-stress SiNx 30 nm, 825 C. Lines the trenches and makes the membrane in one go | 30.2 nm +/- 0.4; stress +205 MPa (tensile) | 2025-10-22 | KN | Conformal in the 4 um trench: 29 nm at bottom (SEM) |
| 80 | Core fill, both sides | Thermal ALD (KSC) | Al2O3, TMA + H2O, 200 C, 2400 cycles, 240 nm | 241 nm on monitor (0.10 nm/cycle) | 2025-10-23 | WW | Gap after skin = 0.50 - 2 x 0.030 = 0.44 um, so 220 nm closes it. Overnight run. |
| 90 | Etch-back | Wet bench | 85% H3PO4, 60 C. 20 min to clear + 3 min over-etch. Stops on skin nitride | Al2O3 rate 12 nm/min. Nitride 30.1 nm after (no loss seen). Core recess \~40 nm at rib tops | 2025-10-27 | WW | Clears the back side in the same bath |
| 100 | Spacer (base chips only) | Evaporator, lift-off | 150 nm SiO2 pads outside the window | - | - | - | NOT RUN on R5 (single-chip tests). Runs here on assembly lots, e.g. R6 |
| 110 | Litho 2, back: KOH openings | Contact aligner, RIE | 333 x 483 um openings, front-to-back aligned. CF4 RIE through back nitride | Alignment within 2 um | 2025-10-28 | CM | Opening = window + 2 x 200 um / tan 54.7 = window + 283 um |
| 120 | KOH release | KOH bath, one-sided holder | 30 wt% KOH, 80 C, \~79 um/h, until windows clear | 2 h 35 min (W2) to 2 h 45 min (W4) | 2025-10-29 | CM | Front (core side) sealed by holder. KOH only ever sees skin nitride. Silicon between ribs goes last and the ribs are left standing. |
| 130 | Rinse and dry | Wet bench | DI x3, IPA, slow dry | OK, no stuck ribs | 2025-10-29 | CM |   |
| 140 | Separate chips | Cleave on KOH streets | 2.6 x 2.6 mm | - | 2025-10-31 | CM |   |
| 150 | Final inspection | Optical | Intact windows / windows on wafer | W1 108/120, W2 111/120, W3 109/120, W4 103/120 | 2025-11-03 | JL | Losses mostly handling, at the wafer edge |

## Re\_Ribbed\_windows\_questions.eml

[Open the file](inputs/Re_Ribbed_windows_questions.eml) · email, 3 KB

```
From: Gabriel Rice <gabriel@neponsetmembranes.com>
To: Rachel Alvarado <ralvarado@alvaradothayer.com>
Cc: Kwame Nichols <kwame@neponsetmembranes.com>
Date: Fri, 10 Apr 2026 16:42:10 -0400
Subject: Re: Ribbed windows: questions before the form (NMEM-004-PR)

Rachel,

Answers under your questions. Kwame checked the dates with me.

> 1. Has anyone outside the company seen it or been offered it?

Two so far.

Matthew Peterson at Lowell Interface Sciences. I emailed him quote Q-1187 on November 18, 2025 for 20 lid and base pairs, $4,600, delivery in 8 weeks. He passed, no budget. No NDA with them. I looked at what I wrote: "fine ribs on the vacuum side, 5 um apart, less than 100 nm of bulge at 1 atm, drop-in for LC-50." Nothing on what the ribs are made of, how we make them, or the rib ends. No samples and no drawings went to him.

Pedro Knight at the Fenway Institute microscopy core. NDA signed December 3, 2025, pairs shipped December 9, his report came back January 20, 2026. He has all the chips still. No charge either way, he did it as a favor.

Nothing on our website and nothing in the catalog. We have not sold any.

> 2. Anything coming up?

Yes, this is the one that worries me. Kwame has a poster at the Northeast Microscopy Forum spring meeting in Woods Hole on Thursday, May 7. He sent the abstract in on March 20. The organizers keep abstracts to themselves until they put the abstract book online, which is Thursday, April 30. The abstract has the deflection numbers, a cross-section of a rib and one sentence saying nitride skin, alumina core.

> 3. Who paid for the work?

We did, all of it, job 2511. No grant and no customer money. Our SBIR was the X-ray windows and it closed in December 2024, before any of this.

Litho, trench etch, nitride and ALD were run by our own people at the Kendall Shared Cleanroom under the ordinary user agreement. They charge by the hour and the agreement says they claim nothing in users' inventions.

> 4. Was everybody an employee?

Kwame, Jason and Caleb yes, the whole time, all with signed invention assignments. Wei was a consultant to us until August 31, 2025 and an employee from September 1. The consulting agreement has an assignment clause too. I will send you the signed copy of that separately.

> 5. What did Caleb and Jason do?

Caleb ran the wafers from Kwame's and Wei's run sheets. Jason did the measuring, and the crossed-rib version for big windows is his.

> 6. Do you care about patents outside the US?

Yes, Europe and Japan if we can afford it. Our two biggest resellers are there.

Abebe Boudreaux is filling in the form for us. Abebe joined in February so is not on any of the old records.

Gabriel


On Thu, Apr 9, 2026 at 11:05 AM Rachel Alvarado <ralvarado@alvaradothayer.com> wrote:
> Gabriel,
>
> Happy to take this on as a provisional. The form and my search notes
> are with you already. Six questions (your answers above). Whatever
> you tell me should also go in sections 2, 4 and 5 of the form, so I
> have it all in one place.
>
> If I have the finished form by Friday, April 17, I can file by
> Tuesday, April 28.
>
> Rachel
>
> Rachel Alvarado
> Alvarado Thayer LLP, Boston
```
