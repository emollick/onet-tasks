# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-640\_Characterization\_Report\_TR-0226\_RevB.pdf

[Open the file](inputs/CR-640_Characterization_Report_TR-0226_RevB.pdf) · PDF, 103 KB

```
--- page 1 of 3 ---
Calder Reach Imaging  |  TR-0226 Rev B  |  Company confidential
Page 1
CR-640 Camera Core: Characterization Report
Calder Reach Imaging, Inc., Alexandria, Virginia
TR-0226 Rev B | May 8, 2026 | Stephen Bennett, VP Engineering
1. Scope
This report gives the measured performance of six pre-production CR-640 cores (serial numbers 0226-03,
-04, -07, -09, -11, -12) and the thermal capability of the three sealed packages offered with the core. Rev B
adds the package thermal runs of April 28 to May 1 and corrects the low-gain full well reported in Rev A.
2. Configuration
Item
Value
Detector
InGaAs on InP, planar PIN, lattice-matched, front illuminated
Format
640 columns x 512 rows, 15 µm pitch
Readout
Capacitive transimpedance, global shutter, integrate-while-read, 14 bit
Frame rate
60 Hz full frame. Row windowing: 60 Hz x 512 / (rows read), to a maximum of 1,000 Hz. Column windowing
does not increase rate.
Integration time
10 µs to 10 s, not longer than the frame period
Standard lens
25 mm, F/1.4, transmission 0.85 from 0.9 to 1.7 µm
Camera throughput
7.66 x 10-7 cm²·sr per pixel (pixel area x lens solid angle x lens transmission), standard lens wide open,
confirmed on the integrating sphere to 2%
Signal electrons are scene photon radiance (photons/s/cm²/sr) x throughput x external QE x integration time.
3. Readout
Gain mode
Full well (e-)
Read noise (e- rms, CDS)
Non-linearity
High
22,000
18
0.6%
Low
1,000,000
160
0.4%
Gain mode is selected in firmware, frame by frame if required. After two-point correction the residual fixed
pattern is 0.05% of signal. It is removed by differencing frames of the same scene. Throughout our customer
correspondence "SNR" means the signal, or the signal difference to be seen, divided by the rms temporal
noise of one measurement (read, dark shot and photon shot noise combined) after the mean dark level is
subtracted.
4. Dark current
Median pixel, 0.1 V reverse bias, shutter closed, mean of six units. Unit-to-unit spread is ±12%.
FPA temperature (°C)
+20
+15
0
-10
-20
-35
-50
Dark current (nA/cm²)
3.05
1.98
0.556
0.236
0.103
0.0316
0.0112

--- page 2 of 3 ---
Calder Reach Imaging  |  TR-0226 Rev B  |  Company confidential
Page 2
5. Spectral response
External QE was measured on all six units against a calibrated reference diode. The FPA was held at +20 °C
for every run. No spectral runs were made at the package set-points. Tabulated data are in
CR-640_spectral_response_TR-0226.csv; the mean_QE column is used for design.
6. Packages
The FPA is sealed into one of three thermoelectrically cooled packages. The package fixes the FPA set-point
for the life of the core: the non-uniformity tables, anti-reflection stack and TEC driver are built around it.
Code
Cooler
FPA set-point
Maximum TEC ∆T with FPA
load
Core power at 25 °C
ambient
Mass
P1
Single stage
+15 °C
45 °C
3.1 W
148 g
P2
Two stage
-10 °C
78 °C
6.8 W
171 g
P3
Three stage
-50 °C
110 °C
14.5 W
236 g
∆T is measured from the FPA to the heat-sink face of the core. In steady state at 60 Hz, in still air in our
standard enclosure, the heat-sink face runs 12 °C above the air at the mounting point for all three packages;
P2 and P3 enclosures have larger fins to achieve this. If the TEC cannot hold the set-point, the correction
tables no longer apply, the core raises fault 0x21 and video output is blanked until the set-point is recovered.
TEC drive is bipolar, and all three packages held their set-points down to an ambient of -35 °C.

--- page 3 of 3 ---
Calder Reach Imaging  |  TR-0226 Rev B  |  Company confidential
Page 3
7. Recommendation
Dark current limits an InGaAs camera. P3 gives a dark current more than 170 times lower than P1 and about
20 times lower than P2, and Engineering recommends it as the standard build wherever the cost can be
carried.
8. Revision history
Rev
Date
Change
A
March 27, 2026
First issue
B
May 8, 2026
Package thermal runs added; low-gain full well corrected from 0.94 to 1.00 Me-
```

## CR-640\_Inquiry\_File\_2026-06-09.docx

[Open the file](inputs/CR-640_Inquiry_File_2026-06-09.docx) · Word document, 46 KB

Compiled by Winona Arnold, Commercial Development, Calder Reach Imaging, Inc. \| Closed June 9, 2026

These are the 25 inquiries open when the file closed, grouped by the Exhibit B field each falls under. The text is from the prospects' own emails and calls, cut down. Numbers are theirs unless we say otherwise. Volumes, prices and our adaptation costs are in the planning workbook. Every prospect has signed a letter of intent for the volumes there, conditional on the camera meeting the need stated here. "First units" is when they will take delivery of, and pay for, production units.

#### B-1 Degraded Visual Environment Imaging

##### INQ-01 Lower Bay Pilots Association

| Location      | Norfolk, Virginia         | Received    | Jan 14, 2026 |
|---------------|---------------------------|-------------|--------------|
| Air at camera | Launch mast, -10 to 38 °C | First units | Q4 2027      |

Seventy-one licensed pilots, 14 launches, and an arrangement with three terminal operators to equip assisted ships. "When the fog sets in we stop the port. It costs our customers about \$90,000 an hour. We want a picture we can work from when the eye sees nothing."

Stated need: in sea fog with meteorological visibility of 1/8 nautical mile (about 230 m), recognize an unlit buoy or a 25 ft boat at 1.0 nautical mile, live video, no transmitter of any kind because of the traffic service. They do not need an improvement in haze, where radar and AIS are good enough. They rode along on our March trial (Sea Trial Note KH-031) and want 24 units in the first quarter they can get them.

##### INQ-02 Blue Ridge Commuter Air

| Location      | Roanoke, Virginia    | Received    | Feb 3, 2026 |
|---------------|----------------------|-------------|-------------|
| Air at camera | Radome, -40 to 45 °C | First units | Q3 2028     |

Regional turboprop operator with 33 aircraft. They want an enhanced vision camera that shows the pilot the runway environment at night and in low cloud before it can be seen by eye. "A short-wave camera picks up the approach and edge lamps miles before the crew does. We saw it at our home field in 2022 and it was very impressive."

Stated need: approach, threshold and edge lights visible on the display at 2.5 nautical miles on a clear night. Nine of their eleven destination airports have replaced approach and edge lamps with LED fixtures under airport improvement grants. The last two are scheduled for summer 2027. The camera would be part of a supplemental type certificate held by their avionics shop, which has not been started.

##### INQ-03 High Cascade Fire Protection District

| Location      | Redmond, Oregon             | Received    | Feb 11, 2026 |
|---------------|-----------------------------|-------------|--------------|
| Air at camera | Lookout tower, -15 to 45 °C | First units | Q2 2027      |

Twelve lookout towers and a few trailer-mounted masts. Their visible cameras go blind from about the third day of a fire when smoke fills the valleys. They want to see ridge lines, roads and the active fire edge through drifting wood smoke by day at 2 to 8 miles. Ten frames a second is plenty. They know that the picture will not be perfect through the column itself and only ask for the valley smoke, a day or more old, "brown and fine, like a haze you can taste".

Not for aircraft. They will buy off the shelf with a rain housing.

#### B-2 Night Security and Search

##### INQ-04 Great Lakes Intermodal Terminals

| Location      | Toledo, Ohio       | Received    | Feb 19, 2026 |
|---------------|--------------------|-------------|--------------|
| Air at camera | Pole, -25 to 40 °C | First units | Q3 2027      |

Owner of nine container and rail transfer yards. They have trespassers crossing the unlit aprons and have been told by the neighbors and the rail operator that they cannot add lights or illuminators of any wavelength. They want passive video on moonless nights.

Stated need: show a walking person against ballast at our standard lens and full frame rate of 30 Hz (33 ms exposure). Their integrator specifies an SNR of at least 3.0 on the difference between person and ground, after 2 x 2 digital binning and averaging of 4 frames. They measured clothing reflectance of about 0.41 and ballast of about 0.19 across our band; use 0.30 as the mean scene reflectance for shot noise. Their consultant measured the night-sky irradiance at the darkest yard; file INQ-04_site_night_irradiance.csv. Treat ground and person as matte surfaces lit by that sky.

The acceptance trial will be on a clear moonless night at the irradiance in that file. On overcast nights they keep their guards. A commercial buyer, no government end user. Firm order for 12 in the third quarter of 2027 once the trial passes.

##### INQ-05 Sawtooth County Search and Rescue Cooperative

| Location      | Hailey, Idaho                   | Received    | Feb 24, 2026 |
|---------------|---------------------------------|-------------|--------------|
| Air at camera | Handheld and mast, -25 to 30 °C | First units | Q4 2027      |

Buying group for 22 volunteer teams. They have borrowed thermal scopes in the past and find them "blurry", and our sample pictures look much sharper to them.

Stated need: find a lost person at night by body heat (exposed skin about 32 °C, clothing cooler) against ground at 5 °C, with no illumination, at ranges to 400 m, 30 Hz. They need it to work under tree canopy and on overcast nights when there is no useful light from the sky. They would replace the thermal scopes and carry one camera only.

#### B-3 Industrial Process Thermography

##### INQ-06 Monongah Coated Steel

| Location      | Weirton, West Virginia                   | Received    | Dec 9, 2025 |
|---------------|------------------------------------------|-------------|-------------|
| Air at camera | Line frame, 20 to 52 °C (measured, July) | First units | Q2 2027     |

Three hot-dip galvanizing lines, with a sister company that has five more. They want strip temperature maps between the pot exit and the cooling tower at 440 to 480 °C. "Our long-wave camera is useless on bright zinc. It reads whatever the emissivity happens to be that minute."

Stated need: resolve a 2 °C step at 460 °C on strip with an emissivity near 0.15, SNR 10 or better in a single exposure of 1 ms or less, full frame at 30 Hz. The camera sits inside a closed shroud on the line frame with no daylight. The air there reaches 52 °C in summer and the lines run through it. There is no cooling water, plant air or cabinet cooling at the position and they will not run any: the safety case depends on there being nothing to leak above the pot. Standard enclosure only. First order 10 units on completion of the spring 2027 outage.

##### INQ-07 Valdarno Packaging Machinery

| Location      | Bologna, Italy               | Received    | Jan 22, 2026 |
|---------------|------------------------------|-------------|--------------|
| Air at camera | Machine cabinet, 15 to 32 °C | First units | Q3 2027      |

Builder of form-fill-seal machines for coffee and pet food. They want a camera in every new machine looking at the heated jaw through a small port to catch cold spots before they make leaking bags. One camera per machine, all built in and shipped from Bologna.

Stated need: jaw surface at 118 °C nominal, coated, emissivity 0.85. A 3 °C colder area must show with an SNR of at least 3.8 in one exposure of 4 ms (the jaw is open for no longer), after 2 x 2 digital binning. The cabinet is dark and closed. Standard lens. One measurement per bag, about 70 bags a minute. They tried a microbolometer and it smeared: time constant too long.

##### INQ-08 Piedmont Aggregates

| Location      | Lynchburg, Virginia | Received    | Mar 2, 2026 |
|---------------|---------------------|-------------|-------------|
| Air at camera | Mast, -15 to 42 °C  | First units | Q2 2027     |

Eleven quarries with 38 miles of outdoor conveyor. They have had two idler fires in three years and want to spot hot bearings from a vehicle driving beside the belt at walking pace, in working hours, which means daylight and often full sun.

Stated need: tell a bearing housing at 80 °C (painted steel, emissivity 0.9) from its neighbors at 35 °C. Exposure 2 ms or less because of vibration. "We are told short-wave sees hot metal, and your price is better than the cooled cameras."

#### B-4 Photovoltaic Asset Inspection

##### INQ-09 Meridian Solar Services

| Location      | Henderson, Nevada      | Received    | Dec 17, 2025 |
|---------------|------------------------|-------------|--------------|
| Air at camera | Cart mast, -5 to 43 °C | First units | Q2 2027      |

Operations contractor for 4.1 GW of utility-scale silicon plant. Crews want electroluminescence images of cracked cells and failed strings in place, without taking down modules. Night work costs them double and the union agreement caps it, so this has to run in daylight.

Their rig back-feeds the string with current that they can switch on and off at half the frame rate. At the current they can supply, modules emit 1.2 x 10¹² photons/s/cm²/sr inside a 50 nm filter centered at 1,150 nm. In midday sun the same filter passes 2.2 x 10¹⁴ photons/s/cm²/sr of reflected sunlight from the glass and cells. Stated need: SNR of at least 20 per pixel on the electroluminescence from no more than 2 seconds of 60 Hz full-frame video on a stationary cart. First 18 carts are budgeted for spring 2027.

##### INQ-10 Tri-Rivers Cell Works

| Location      | Kingsport, Tennessee | Received    | Jan 8, 2026 |
|---------------|----------------------|-------------|-------------|
| Air at camera | Clean line, 22 °C    | First units | Q3 2027     |

New 2 GW silicon cell and module plant. They want electroluminescence cameras on the end-of-line testers, one on each of 16 testers in the first phase, to grade every cell and module before it is packed. Dark box, long exposure allowed (0.5 s), full current injection. Technically an easy job for us. They have seen our sample images and have no objection to price.

#### B-5 Gas Emission Detection

##### INQ-11 Anacostia Gas Light

| Location      | Washington, DC         | Received    | Jan 29, 2026 |
|---------------|------------------------|-------------|--------------|
| Air at camera | Handheld, -10 to 38 °C | First units | Q4 2027      |

Distribution utility with 1,400 miles of main and about 160 walking leak surveyors. They want to replace the sniffers with an imager that shows street-level methane leaks in sunlight with no laser.

Stated need: a 3-sigma detection of 40 ppm·m of methane at each pixel, with the picture updated 10 times a second because the surveyor is walking. They will fit our camera with a 12 nm filter centered at 1,666 nm. Their gas laboratory measured a band-average absorbance (natural log) of 2.2 x 10⁻⁶ per ppm·m through that filter. Sunlit pavement gives 1.5 x 10¹⁴ photons/s/cm²/sr in the filter band.

##### INQ-12 Northern Plains Landfill Gas

| Location      | Sioux Falls, South Dakota | Received    | Feb 5, 2026 |
|---------------|---------------------------|-------------|-------------|
| Air at camera | Tripod, -20 to 40 °C      | First units | Q4 2027     |

Operates gas collection at 26 landfills. They have to find large surface releases quickly and do not care about small ones.

Stated need: a 3-sigma detection of 1,000 ppm·m at each pixel with a 10 Hz update, tripod-mounted, in sunlight, by differencing the moving plume against a still background. Same filter as INQ-11 (12 nm at 1,666 nm, 2.2 x 10⁻⁶ per ppm·m), and soil gives about the same 1.5 x 10¹⁴ photons/s/cm²/sr in the filter band. Standard lens.

#### B-6 Food and Agricultural Sorting

##### INQ-13 San Joaquin Nut Processors

| Location      | Modesto, California     | Received    | Jan 19, 2026 |
|---------------|-------------------------|-------------|--------------|
| Air at camera | Plant floor, 5 to 35 °C | First units | Q2 2027      |

Cooperative with 11 almond and walnut plants. They want shell and moldy or wet kernels taken out on the belt by comparing a water and oil band at 1,450 nm with a reference at 1,300 nm. Existing sorters use color and miss shell of the same brown.

Stated need: belt 3.0 m/s, 0.6 mm per pixel along and across the belt, blur no more than half a pixel, each band imaged on alternate frames with full belt coverage in both, SNR 100 in each band. Their strobed LED bars give 4 x 10¹⁵ photons/s/cm²/sr from the product in either band. One camera per lane. First lane set for the 2027 harvest.

##### INQ-14 Vantage Optical Sorters

| Location      | Fresno, California         | Received    | Mar 5, 2026 |
|---------------|----------------------------|-------------|-------------|
| Air at camera | Machine frame, 10 to 38 °C | First units | Q3 2027     |

Maker of free-fall chute sorters for rice, pulses and seed. They want to drop in our core in place of a line-scan array on their next machine.

Stated need: grain crosses the view at 4.2 m/s; 0.35 mm per pixel; four strobed bands (1,070, 1,200, 1,300 and 1,450 nm) on successive frames, with every grain seen in all four bands and no gaps in coverage. One camera only per chute. The frame has no room for a second and the price would not stand it. They are happy for us to use a reduced window if that helps the rate.

#### B-7 Surface Condition Sensing

##### INQ-15 Upper Midwest Bridge Authority

| Location      | La Crosse, Wisconsin | Received    | Dec 2, 2025 |
|---------------|----------------------|-------------|-------------|
| Air at camera | Gantry, -35 to 45 °C | First units | Q4 2027     |

Joint authority for 61 long bridges. They want deck cameras that tell dry, wet, snow and ice apart so that the de-icing sprays run only when needed. Operates all year because it also drives the wet-road signs.

Stated need: look down at the deck from 15 m, classify from three bands (1,310, 1,460 and 1,550 nm), SNR of 100 per band in 2 ms. Their flood gives about 6 x 10¹³ photons/s/cm²/sr from a dry deck in each band; wet decks are darker and they accept longer exposure then. First 14 for winter 2027-28, to be ordered in October 2027.

##### INQ-16 Commonwealth Deicing Services

| Location      | Dulles, Virginia   | Received    | Feb 26, 2026 |
|---------------|--------------------|-------------|--------------|
| Air at camera | Boom, -30 to 35 °C | First units | Q2 2028      |

De-ices aircraft at five airports. They want to look at a wing after treatment and show any clear ice remaining, in place of the hands-on check. "If the camera says clean, the aircraft goes."

They have not talked to the FAA or to their airline customers. The orders are conditional on the airlines' ground deicing programs being revised to accept the camera in place of the tactile check. Their chief of operations expects that to be "a formality" and has put first units in spring 2028.

#### B-8 Cultural Heritage Imaging

##### INQ-17 Calvert Street Conservation Center

| Location      | Washington, DC | Received    | Jan 12, 2026 |
|---------------|----------------|-------------|--------------|
| Air at camera | Studio, 20 °C  | First units | Q1 2027      |

Serves 40 museums. They want to see preparatory drawing beneath paint on 15th to 17th century panels: charcoal and bone black on white chalk ground, under azurite, lead-tin yellow and vermilion. Their old tube camera has failed and the silicon camera they borrowed stops at the blue and green passages.

Static subject, halogen light at conservation levels, exposures of seconds allowed, 0.1 mm per pixel with a mosaic stage they already have.

##### INQ-18 Tidewater Historical Records Trust

| Location      | Williamsburg, Virginia | Received    | Feb 9, 2026 |
|---------------|------------------------|-------------|-------------|
| Air at camera | Reading room, 20 °C    | First units | Q2 2027     |

Consortium of 34 county archives. Between them they have about 210,000 pages of court books and letters from 1690 to 1850, written in iron gall ink. Many pages have faded. In others the text was struck out later with lampblack ink, and the reader wants what is beneath. They have had good advice on ultraviolet but their conservators do not like the exposure.

Stated need: bring up the faded iron gall text, and read iron gall text under the lampblack cancellations, in short-wave infrared light. "You can see through paint with this, so ink should be easy."

##### INQ-19 Fenland Manuscripts Laboratory

| Location      | Ely, United Kingdom | Received    | Mar 11, 2026 |
|---------------|---------------------|-------------|--------------|
| Air at camera | Laboratory, 20 °C   | First units | Q4 2027      |

University-linked laboratory working on parchment scrolls and fragments written in carbon ink (lampblack and gum). The parchment has darkened to near black and the text cannot be read by eye. They have seen older work at 900 to 1,000 nm and want better contrast with less show-through. Static, long exposures allowed, flat fragments.

#### B-9 Life Science and Medical Imaging

##### INQ-20 Halcyon Surgical Imaging

| Location      | Bethesda, Maryland    | Received    | Jan 27, 2026 |
|---------------|-----------------------|-------------|--------------|
| Air at camera | Operating room, 20 °C | First units | Q1 2028      |

Start-up that wants to show blood flow to the surgeon during bowel and reconstructive surgery by imaging the fluorescence of indocyanine green beyond 1,000 nm. Technically sound: their lab has good images from a rival core.

For use on patients in US hospitals. They want to sell a finished system in the first quarter of 2028 and have 30 hospital letters. No quality system, design controls or electrical safety testing in place, and no meeting with the FDA yet. "Our adviser says we can use the same route as the older 800 nm systems."

##### INQ-21 Seneca Creek Preclinical

| Location      | Gaithersburg, Maryland | Received    | Feb 17, 2026 |
|---------------|------------------------|-------------|--------------|
| Air at camera | Laboratory, 21 °C      | First units | Q3 2027      |

Contract laboratory imaging mice and tissue, research use only. They look at weak fluorescent tags whose emission between 1,000 and 1,400 nm averages 2.6 x 10⁸ photons/s/cm²/sr (total in band, peak near 1,150 nm).

Stated need: SNR of 8 per pixel in one exposure, 2 seconds at most because the animal breathes, no binning and no averaging, standard lens, dark box.

#### B-10 Water and Wastewater Infrastructure

##### INQ-22 Mattaponi Water Authority

| Location      | West Point, Virginia                | Received    | Feb 23, 2026 |
|---------------|-------------------------------------|-------------|--------------|
| Air at camera | Sealed housing in river, 2 to 22 °C | First units | Q4 2027      |

Six river intakes with bar screens. Divers now check them for debris and eels twice a month. They want a fixed camera in a dry housing that looks through about 0.6 m of river water at the bars. The water is tea-colored with fine silt and the visible cameras they tried gave a brown blur. They would supply any lamp that we ask for, up to 500 W.

"You told us that short-wave goes through haze. This is just haze in water."

##### INQ-23 Capital Crossing Tunnels

| Location      | Newark, New Jersey             | Received    | Mar 4, 2026 |
|---------------|--------------------------------|-------------|-------------|
| Air at camera | Inspection vehicle, 5 to 25 °C | First units | Q2 2027     |

Maintains 23 miles of road and utility tunnel. They want damp patches and seeps on tiled and concrete linings mapped from a slow vehicle, before water reaches the steel.


… (the rest is in the original file)

## CR-640\_Planning\_Basis\_2026-06-08.xlsx

[Open the file](inputs/CR-640_Planning_Basis_2026-06-08.xlsx) · Excel workbook, 15 KB

**Sheet: Basis**

| CR-640 planning basis, 2027 to 2029 |   |   |   |
|---|---|---|---|
| Winona Arnold, updated June 8, 2026. Agreed with Finance June 5. |   |   |   |
| Item | Value | Unit | Note |
| Core ceiling | 640 | cores | Total production cores we can deliver from now to December 31, 2029. Set by the detector foundry allocation. Every unit uses one core, whatever the package. |
| Development ceiling | 1000000 | USD | All non-recurring engineering to the end of 2029: qualifying the one package we choose, plus adaptation for every inquiry we serve. The board will not raise it. License fees and royalties are paid from a separate account and do not count against this ceiling. |
| Package qualification | see Packages | USD | Spent once, on the package chosen. |
| Inquiry rule | all or none |   | Each letter of intent is for the full three-year volume. We serve an inquiry in full or not at all. We can elect a field and serve only some of the inquiries in it. |
| Measure | contribution | USD | Cumulative 2027 to 2029. Units x (price - unit cost), less package qualification, adaptation, election fees and royalties including any top-up to the minimum. No discounting, no probability weighting, no overhead. |
| Royalty and election fees | see agreement |   | Use the agreement as amended. Net Sales = units x price here. |
| Non-US shipments | 9 Hz cap |   | INQ-07 and INQ-19 ship outside the US. Plan is to cap firmware at 8.6 Hz on those units so that no export license is needed. Same price and cost. |
| Evaluation units | excluded |   | Loan and trial units are not in these volumes. |

**Sheet: Pipeline**

| Inquiry | Prospect | Exhibit B ref. | Field | Units 2027 | Units 2028 | Units 2029 | Units total | Price each (USD) | Gross sales (USD) | Adaptation NRE (USD) | Letter of intent dated | Sales remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INQ-01 | Lower Bay Pilots Association | B-1 | Degraded Visual Environment Imaging | 24 | 70 | 110 | 204 | 27500 | 5610000 | 310000 | Apr 2, 2026 | Top priority. Port closures are front-page news. |
| INQ-02 | Blue Ridge Commuter Air | B-1 | Degraded Visual Environment Imaging | 0 | 26 | 40 | 66 | 34000 | 2244000 | 420000 | May 19, 2026 | Follow-on fleet interest from two other carriers. |
| INQ-03 | High Cascade Fire Protection District | B-1 | Degraded Visual Environment Imaging | 6 | 14 | 16 | 36 | 21500 | 774000 | 85000 | Apr 14, 2026 |   |
| INQ-04 | Great Lakes Intermodal Terminals | B-2 | Night Security and Search | 12 | 58 | 84 | 154 | 19800 | 3049200 | 225000 | May 27, 2026 | Trial pole ready. Integrator easy to work with. |
| INQ-05 | Sawtooth County Search and Rescue Cooperative | B-2 | Night Security and Search | 10 | 32 | 48 | 90 | 23500 | 2115000 | 160000 | Apr 22, 2026 |   |
| INQ-06 | Monongah Coated Steel | B-3 | Industrial Process Thermography | 10 | 34 | 46 | 90 | 33000 | 2970000 | 175000 | Jun 3, 2026 | Sister company (5 lines) included in 2028-29. |
| INQ-07 | Valdarno Packaging Machinery | B-3 | Industrial Process Thermography | 14 | 48 | 66 | 128 | 19600 | 2508800 | 130000 | May 5, 2026 | All units ship to Bologna. |
| INQ-08 | Piedmont Aggregates | B-3 | Industrial Process Thermography | 20 | 56 | 80 | 156 | 14900 | 2324400 | 110000 | Mar 30, 2026 | Budget tight, price already cut. |
| INQ-09 | Meridian Solar Services | B-4 | Photovoltaic Asset Inspection | 18 | 62 | 88 | 168 | 20500 | 3444000 | 265000 | May 12, 2026 | Wants exclusivity in utility solar. Said no. |
| INQ-10 | Tri-Rivers Cell Works | B-4 | Photovoltaic Asset Inspection | 16 | 40 | 44 | 100 | 26000 | 2600000 | 120000 | Apr 2, 2026 | Easy win technically. |
| INQ-11 | Anacostia Gas Light | B-5 | Gas Emission Detection | 30 | 90 | 120 | 240 | 22500 | 5400000 | 220000 | May 19, 2026 | Local, large, visible. Would be a great reference. |
| INQ-12 | Northern Plains Landfill Gas | B-5 | Gas Emission Detection | 4 | 10 | 14 | 28 | 31000 | 868000 | 195000 | Apr 14, 2026 |   |
| INQ-13 | San Joaquin Nut Processors | B-6 | Food and Agricultural Sorting | 16 | 66 | 96 | 178 | 18900 | 3364200 | 285000 | May 27, 2026 | Harvest starts August, needs units by June. |
| INQ-14 | Vantage Optical Sorters | B-6 | Food and Agricultural Sorting | 12 | 48 | 60 | 120 | 19900 | 2388000 | 140000 | Apr 22, 2026 |   |
| INQ-15 | Upper Midwest Bridge Authority | B-7 | Surface Condition Sensing | 14 | 44 | 70 | 128 | 18200 | 2329600 | 230000 | Jun 3, 2026 |   |
| INQ-16 | Commonwealth Deicing Services | B-7 | Surface Condition Sensing | 0 | 18 | 36 | 54 | 42000 | 2268000 | 380000 | May 5, 2026 | High price, strong margin. |
| INQ-17 | Calvert Street Conservation Center | B-8 | Cultural Heritage Imaging | 4 | 8 | 9 | 21 | 24500 | 514500 | 45000 | Mar 30, 2026 |   |
| INQ-18 | Tidewater Historical Records Trust | B-8 | Cultural Heritage Imaging | 10 | 34 | 30 | 74 | 26500 | 1961000 | 60000 | May 12, 2026 | 34 archives, one purchase agreement. |
| INQ-19 | Fenland Manuscripts Laboratory | B-8 | Cultural Heritage Imaging | 2 | 4 | 4 | 10 | 26500 | 265000 | 30000 | Apr 2, 2026 | Ships to UK. |
| INQ-20 | Halcyon Surgical Imaging | B-9 | Life Science and Medical Imaging | 0 | 30 | 64 | 94 | 46000 | 4324000 | 690000 | May 19, 2026 | Highest price in the file. |
| INQ-21 | Seneca Creek Preclinical | B-9 | Life Science and Medical Imaging | 8 | 18 | 24 | 50 | 33000 | 1650000 | 110000 | Apr 14, 2026 |   |
| INQ-22 | Mattaponi Water Authority | B-10 | Water and Wastewater Infrastructure | 8 | 30 | 36 | 74 | 21000 | 1554000 | 130000 | May 27, 2026 |   |
| INQ-23 | Capital Crossing Tunnels | B-10 | Water and Wastewater Infrastructure | 6 | 14 | 18 | 38 | 17800 | 676400 | 95000 | Apr 22, 2026 |   |
| INQ-24 | Patuxent Materials Recovery | B-11 | Recycling and Materials Recovery | 22 | 64 | 84 | 170 | 24500 | 4165000 | 180000 | Jun 3, 2026 | Second priority. State landfill rules help us. |
| INQ-25 | Keystone Flake Recovery | B-11 | Recycling and Materials Recovery | 8 | 22 | 26 | 56 | 22000 | 1232000 | 210000 | May 5, 2026 |   |
| Total |   |   |   | 274 | 940 | 1313 | 2527 |   | 60599100 | 5000000 |   |   |

**Sheet: Packages**

| Package | Cooler | FPA set-point (°C) | Unit cost, complete camera (USD) | Qualification NRE (USD) | Note |
|---|---|---|---|---|---|
| P1 | Single stage | 15 | 5400 | 60000 | Package in production at supplier. |
| P2 | Two stage | -10 | 7900 | 190000 | Second source not qualified. |
| P3 | Three stage | -50 | 14800 | 460000 | Includes vacuum life test. |
| Unit cost is the same for every inquiry. Optics, filters and housings particular to an inquiry are in its adaptation NRE or billed to the customer at cost. |   |   |   |   |   |

**Sheet: Field ranking**

| Exhibit B ref. | Field | Units, all inquiries | Gross sales, all inquiries (USD) |
|---|---|---|---|
| B-1 | Degraded Visual Environment Imaging | 306 | 8628000 |
| B-3 | Industrial Process Thermography | 374 | 7803200 |
| B-5 | Gas Emission Detection | 268 | 6268000 |
| B-4 | Photovoltaic Asset Inspection | 268 | 6044000 |
| B-9 | Life Science and Medical Imaging | 144 | 5974000 |
| B-6 | Food and Agricultural Sorting | 298 | 5752200 |
| B-11 | Recycling and Materials Recovery | 226 | 5397000 |
| B-2 | Night Security and Search | 244 | 5164200 |
| B-7 | Surface Condition Sensing | 182 | 4597600 |
| B-8 | Cultural Heritage Imaging | 105 | 2740500 |
| B-10 | Water and Wastewater Infrastructure | 112 | 2230400 |
| Ranked by gross sales as if every inquiry is served. WA |   |   |   |

## CR-640\_spectral\_response\_TR-0226.csv

[Open the file](inputs/CR-640_spectral_response_TR-0226.csv) · CSV table, 9 KB

| # Calder Reach Imaging TR-0226 Rev B - external quantum efficiency (electrons per incident photon at the FPA) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # FPA temperature +20.0 C all units; monochromator bandwidth 4 nm; run 2026-04-21 / 2026-04-22 |   |   |   |   |   |   |   |
| wavelength\_nm | SN0226-03 | SN0226-04 | SN0226-07 | SN0226-09 | SN0226-11 | SN0226-12 | mean\_QE |
| 850 | 0.008 | 0.007 | 0.008 | 0.004 | 0.009 | 0.006 | 0.007 |
| 855 | 0.012 | 0.011 | 0.011 | 0.012 | 0.012 | 0.008 | 0.011 |
| 860 | 0.016 | 0.017 | 0.015 | 0.014 | 0.017 | 0.017 | 0.016 |
| 865 | 0.021 | 0.023 | 0.023 | 0.022 | 0.022 | 0.033 | 0.024 |
| 870 | 0.037 | 0.036 | 0.035 | 0.036 | 0.037 | 0.035 | 0.036 |
| 875 | 0.054 | 0.055 | 0.053 | 0.051 | 0.053 | 0.052 | 0.053 |
| 880 | 0.080 | 0.077 | 0.078 | 0.076 | 0.075 | 0.082 | 0.078 |
| 885 | 0.112 | 0.111 | 0.114 | 0.112 | 0.111 | 0.106 | 0.111 |
| 890 | 0.157 | 0.155 | 0.158 | 0.156 | 0.153 | 0.157 | 0.156 |
| 895 | 0.211 | 0.215 | 0.213 | 0.211 | 0.212 | 0.210 | 0.212 |
| 900 | 0.278 | 0.280 | 0.281 | 0.276 | 0.278 | 0.275 | 0.278 |
| 905 | 0.349 | 0.354 | 0.355 | 0.351 | 0.346 | 0.345 | 0.350 |
| 910 | 0.422 | 0.426 | 0.424 | 0.421 | 0.418 | 0.421 | 0.422 |
| 915 | 0.489 | 0.490 | 0.491 | 0.483 | 0.486 | 0.489 | 0.488 |
| 920 | 0.546 | 0.546 | 0.548 | 0.542 | 0.544 | 0.538 | 0.544 |
| 925 | 0.587 | 0.595 | 0.594 | 0.585 | 0.585 | 0.588 | 0.589 |
| 930 | 0.622 | 0.628 | 0.627 | 0.616 | 0.619 | 0.620 | 0.622 |
| 935 | 0.646 | 0.651 | 0.654 | 0.644 | 0.648 | 0.639 | 0.647 |
| 940 | 0.662 | 0.668 | 0.671 | 0.664 | 0.660 | 0.659 | 0.664 |
| 945 | 0.676 | 0.681 | 0.681 | 0.672 | 0.674 | 0.672 | 0.676 |
| 950 | 0.683 | 0.692 | 0.689 | 0.681 | 0.678 | 0.681 | 0.684 |
| 955 | 0.690 | 0.695 | 0.696 | 0.687 | 0.689 | 0.683 | 0.690 |
| 960 | 0.696 | 0.701 | 0.700 | 0.690 | 0.691 | 0.692 | 0.695 |
| 965 | 0.696 | 0.704 | 0.704 | 0.693 | 0.692 | 0.699 | 0.698 |
| 970 | 0.700 | 0.709 | 0.708 | 0.696 | 0.697 | 0.696 | 0.701 |
| 975 | 0.703 | 0.712 | 0.712 | 0.698 | 0.701 | 0.692 | 0.703 |
| 980 | 0.705 | 0.712 | 0.711 | 0.701 | 0.700 | 0.701 | 0.705 |
| 985 | 0.704 | 0.713 | 0.711 | 0.703 | 0.704 | 0.701 | 0.706 |
| 990 | 0.706 | 0.714 | 0.712 | 0.703 | 0.703 | 0.704 | 0.707 |
| 995 | 0.708 | 0.716 | 0.713 | 0.706 | 0.705 | 0.706 | 0.709 |
| 1000 | 0.709 | 0.716 | 0.716 | 0.705 | 0.705 | 0.709 | 0.710 |
| 1005 | 0.712 | 0.718 | 0.715 | 0.707 | 0.706 | 0.708 | 0.711 |
| 1010 | 0.709 | 0.719 | 0.719 | 0.706 | 0.710 | 0.709 | 0.712 |
| 1015 | 0.713 | 0.720 | 0.720 | 0.709 | 0.711 | 0.705 | 0.713 |
| 1020 | 0.714 | 0.719 | 0.721 | 0.709 | 0.709 | 0.712 | 0.714 |
| 1025 | 0.717 | 0.723 | 0.720 | 0.712 | 0.711 | 0.707 | 0.715 |
| 1030 | 0.715 | 0.719 | 0.722 | 0.710 | 0.712 | 0.718 | 0.716 |
| 1035 | 0.714 | 0.722 | 0.724 | 0.715 | 0.714 | 0.713 | 0.717 |
| 1040 | 0.717 | 0.722 | 0.724 | 0.715 | 0.714 | 0.716 | 0.718 |
| 1045 | 0.719 | 0.724 | 0.723 | 0.715 | 0.716 | 0.717 | 0.719 |
| 1050 | 0.720 | 0.729 | 0.725 | 0.717 | 0.718 | 0.711 | 0.720 |
| 1055 | 0.722 | 0.727 | 0.728 | 0.720 | 0.719 | 0.710 | 0.721 |
| 1060 | 0.722 | 0.731 | 0.728 | 0.717 | 0.721 | 0.713 | 0.722 |
| 1065 | 0.723 | 0.730 | 0.727 | 0.721 | 0.721 | 0.716 | 0.723 |
| 1070 | 0.724 | 0.730 | 0.727 | 0.719 | 0.721 | 0.723 | 0.724 |
| 1075 | 0.724 | 0.732 | 0.732 | 0.720 | 0.724 | 0.718 | 0.725 |
| 1080 | 0.725 | 0.733 | 0.730 | 0.721 | 0.725 | 0.722 | 0.726 |
| 1085 | 0.726 | 0.734 | 0.732 | 0.723 | 0.723 | 0.724 | 0.727 |
| 1090 | 0.725 | 0.737 | 0.733 | 0.721 | 0.725 | 0.727 | 0.728 |
| 1095 | 0.728 | 0.734 | 0.735 | 0.730 | 0.724 | 0.723 | 0.729 |
| 1100 | 0.728 | 0.737 | 0.733 | 0.724 | 0.728 | 0.730 | 0.730 |
| 1105 | 0.732 | 0.737 | 0.737 | 0.731 | 0.727 | 0.722 | 0.731 |
| 1110 | 0.731 | 0.739 | 0.739 | 0.728 | 0.728 | 0.727 | 0.732 |
| 1115 | 0.736 | 0.742 | 0.735 | 0.729 | 0.729 | 0.727 | 0.733 |
| 1120 | 0.733 | 0.744 | 0.741 | 0.731 | 0.731 | 0.724 | 0.734 |
| 1125 | 0.734 | 0.744 | 0.742 | 0.730 | 0.734 | 0.726 | 0.735 |
| 1130 | 0.735 | 0.742 | 0.741 | 0.731 | 0.729 | 0.738 | 0.736 |

… (124 more rows in the original file)

## Exhibit\_D\_Field\_Election\_Notice\_form.docx

[Open the file](inputs/Exhibit_D_Field_Election_Notice_form.docx) · Word document, 38 KB

**EXHIBIT D  
FIELD ELECTION NOTICE**

Agreement No. PSRF-2024-0117, as amended

To: Director of Licensing, Patapsco State University Research Foundation

**1. Licensee**

| Name of Licensee                 |     |
|----------------------------------|-----|
| Officer giving notice, and title |     |
| Date of notice                   |     |

**2. Elected Fields (no more than three)**

| **Exhibit B ref.** | **Candidate Field**            | **Election fee** |
|--------------------|--------------------------------|------------------|
|                    |                                |                  |
|                    |                                |                  |
|                    |                                |                  |
|                    | Total payable with this notice |                  |

**3. Reference Build (one only, Section 3.4)**

| Package code       |     |
|--------------------|-----|
| FPA set-point (°C) |     |

**4. Supported Uses relied on (Sections 1.9 and 3.5)**

| **Elected Field** | **Supported Use and inquiry ref.** | **Requirement stated by user** | **Performance of Reference Build, and whether shown by test or calculation** |
|-------------------|------------------------------------|--------------------------------|------------------------------------------------------------------------------|
|                   |                                    |                                |                                                                              |
|                   |                                    |                                |                                                                              |
|                   |                                    |                                |                                                                              |
|                   |                                    |                                |                                                                              |
|                   |                                    |                                |                                                                              |

**5. Uses inquired about in the Elected Fields that are not Supported Uses (Section 3.5)**

| **Elected Field** | **Use and inquiry ref.** | **Reason** |
|-------------------|--------------------------|------------|
|                   |                          |            |
|                   |                          |            |
|                   |                          |            |
|                   |                          |            |

**6. Planned First Commercial Sale (Section 5.2)**

| **Elected Field** | **Customer** | **Planned quarter** | **Clearances or licenses needed first** |
|-------------------|--------------|---------------------|-----------------------------------------|
|                   |              |                     |                                         |
|                   |              |                     |                                         |
|                   |              |                     |                                         |

**7. Certification**

The undersigned officer certifies that the statements in this notice are accurate on its date and understands that the notice is irrevocable (Section 3.6).

| Signature      |     |
|----------------|-----|
| Name and title |     |
| Date           |     |

## INQ-04\_site\_night\_irradiance.csv

[Open the file](inputs/INQ-04_site_night_irradiance.csv) · CSV table, 3 KB

| # Horizontal photon irradiance, east apron of yard, moonless, clear, 2026-03-19 02:10-03:25 local, 5 nm bins, all yard lights off |   |
|---|---|
| # units: photons / s / cm^2 / nm |   |
| wavelength\_nm | photon\_irradiance |
| 850 | 3.900e+06 |
| 855 | 3.970e+06 |
| 860 | 4.270e+06 |
| 865 | 4.110e+06 |
| 870 | 3.740e+06 |
| 875 | 4.000e+06 |
| 880 | 3.900e+06 |
| 885 | 4.020e+06 |
| 890 | 3.750e+06 |
| 895 | 4.050e+06 |
| 900 | 4.080e+06 |
| 905 | 4.370e+06 |
| 910 | 4.310e+06 |
| 915 | 4.600e+06 |
| 920 | 4.610e+06 |
| 925 | 5.900e+06 |
| 930 | 5.480e+06 |
| 935 | 6.630e+06 |
| 940 | 6.410e+06 |
| 945 | 6.120e+06 |
| 950 | 5.780e+06 |
| 955 | 5.260e+06 |
| 960 | 4.980e+06 |
| 965 | 4.490e+06 |
| 970 | 4.510e+06 |
| 975 | 3.810e+06 |
| 980 | 4.060e+06 |
| 985 | 3.910e+06 |
| 990 | 4.230e+06 |
| 995 | 3.860e+06 |
| 1000 | 4.400e+06 |
| 1005 | 4.900e+06 |
| 1010 | 5.150e+06 |
| 1015 | 6.540e+06 |
| 1020 | 7.270e+06 |
| 1025 | 8.440e+06 |
| 1030 | 9.100e+06 |
| 1035 | 8.650e+06 |
| 1040 | 8.490e+06 |
| 1045 | 8.070e+06 |
| 1050 | 7.500e+06 |
| 1055 | 6.660e+06 |
| 1060 | 5.660e+06 |
| 1065 | 5.440e+06 |
| 1070 | 5.540e+06 |
| 1075 | 6.050e+06 |
| 1080 | 6.740e+06 |
| 1085 | 7.280e+06 |
| 1090 | 8.130e+06 |
| 1095 | 7.140e+06 |
| 1100 | 6.640e+06 |
| 1105 | 6.100e+06 |
| 1110 | 5.100e+06 |
| 1115 | 4.750e+06 |
| 1120 | 4.620e+06 |
| 1125 | 4.850e+06 |
| 1130 | 4.830e+06 |

… (124 more rows in the original file)

## PSRF-2024-0117\_Amendment\_No\_1.pdf

[Open the file](inputs/PSRF-2024-0117_Amendment_No_1.pdf) · PDF, 3 KB

```
PSRF-2024-0117 Amendment No. 1  |  Executed copy
Page 1
AMENDMENT NO. 1
to Exclusive License and Option Agreement No. PSRF-2024-0117
Amendment date: March 12, 2026
Patapsco State University Research Foundation and Calder Reach Imaging, Inc. amend the Agreement as
follows. Capitalized terms have the meanings given in the Agreement.
1. Election Deadline. In Section 3.1, "March 31, 2026" is replaced by "June 30, 2026".
2. First Commercial Sale. Section 5.2 is replaced by: "Licensee shall achieve the First Commercial Sale in
each Elected Field not later than December 31, 2027."
3. Running royalty. In Section 4.2, "five percent (5.0%)" is replaced by "four and one-half percent (4.5%)".
4. Minimum annual royalty. In Section 4.3, the first sentence is replaced by: "For each Elected Field,
Licensee shall pay a minimum annual royalty of forty thousand dollars ($40,000) for calendar year 2028 and
sixty thousand dollars ($60,000) for calendar year 2029 and each calendar year after it."
5. Extension fee. Licensee has paid Foundation $15,000 for this Amendment. The payment is not creditable
against any other amount.
6. No other change. In all other respects the Agreement continues unchanged. Sections 3.4, 3.6 and 5.4 are
confirmed.
For Patapsco State University Research Foundation
For Calder Reach Imaging, Inc.
/s/ Harold Marshall
Harold Marshall, Director of Licensing
March 12, 2026
/s/ Olga James
Olga James, President
March 11, 2026
```

## PSRF-2024-0117\_License\_and\_Option\_Agreement.pdf

[Open the file](inputs/PSRF-2024-0117_License_and_Option_Agreement.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
PSRF-2024-0117  |  Executed copy
Page 1
EXCLUSIVE LICENSE AND OPTION AGREEMENT
Agreement No. PSRF-2024-0117
between
Patapsco State University Research Foundation
and
Calder Reach Imaging, Inc.
Effective Date: September 30, 2024
This Exclusive License and Option Agreement (the "Agreement") is made as of the Effective Date between
Patapsco State University Research Foundation, a Maryland non-stock corporation having an office at 1400
Relay Mill Road, Baltimore, Maryland ("Foundation"), and Calder Reach Imaging, Inc., a Virginia
corporation having an office at 2210 Eisenhower Yard, Suite 400, Alexandria, Virginia ("Licensee").
RECITALS
A. Foundation owns the Patent Rights, which concern indium gallium arsenide (InGaAs) focal plane arrays
with low-leakage passivation and an associated dual-gain readout integrated circuit, invented in the
laboratories of Patapsco State University.
B. The inventions were conceived in part under a cooperative agreement with an agency of the United States
Government, and the Government holds certain rights in them.
C. Licensee designs short-wave infrared camera cores and wishes to take a license in fields of use that it will
select by election after it has characterized the licensed technology in product form.
The parties therefore agree as follows.
ARTICLE 1. DEFINITIONS
1.1 "Candidate Field" means each field of use listed and defined in Exhibit B.
1.2 "Elected Field" means a Candidate Field that Licensee has elected in a timely Field Election Notice
under Article 3.
1.3 "First Commercial Sale" means, for an Elected Field, the first bona fide arm's-length sale, for value
and for end use in that Elected Field, of a Licensed Product that has received every regulatory clearance,
approval or acceptance required for that end use. Sales or loans of prototypes, demonstration units,
evaluation units or units supplied for trials are not a First Commercial Sale.
1.4 "Licensed Product" means a camera core, camera or system that is covered by a Valid Claim of the
Patent Rights in the country in which it is made, used or sold.
1.5 "Net Sales" means the gross invoiced price of Licensed Products sold by Licensee, its Affiliates or
Sublicensees, less (a) returns and allowances actually credited, (b) separately stated taxes, duties and freight.
1.6 "Patent Rights" means the patents and applications listed in Exhibit A, with their continuations,
divisionals, reissues and foreign counterparts.
1.7 "Reference Build" means the single hardware configuration of the Licensed Product identified by
package code and focal plane set-point in the Field Election Notice.

--- page 2 of 5 ---
PSRF-2024-0117  |  Executed copy
Page 2
1.8 "Reserved Field" means each field of use listed in Exhibit C, in which Foundation has granted or
retained rights.
1.9 "Supported Use" means a particular end use within an Elected Field that the Reference Build is able to
perform to the requirement stated by the prospective user, as shown by test data or by calculation from test
data existing on the date of the Field Election Notice.
1.10 "Valid Claim" means an issued, unexpired claim of the Patent Rights that has not been held invalid or
unenforceable in a decision from which no appeal can be taken, or a claim of an application pending for
fewer than seven years.
ARTICLE 2. GRANT
2.1 License. Subject to the terms of this Agreement, Foundation grants Licensee an exclusive,
royalty-bearing license under the Patent Rights to make, have made, use, offer for sale, sell and import
Licensed Products in the Elected Fields only.
2.2 Evaluation license. From the Effective Date until the Election Deadline, Licensee has a non-exclusive,
royalty-free license to make and use Licensed Products for characterization and customer demonstration in
all Candidate Fields.
2.3 Reserved Fields. No license is granted in any Reserved Field, whether or not a use also falls within the
words of a Candidate Field. Where a use falls within both, Exhibit C controls.
2.4 Sublicenses. Licensee may sublicense in an Elected Field with Foundation's prior written consent, not to
be unreasonably withheld.
2.5 Government rights. The license is subject to the rights of the United States under 35 U.S.C. §§ 200-212.
Licensed Products used or sold in the United States shall be manufactured substantially in the United States
unless a waiver is obtained under 35 U.S.C. § 204.
2.6 Retained rights. Foundation and Patapsco State University retain the right to practice the Patent Rights
for research and education.
ARTICLE 3. FIELD ELECTION
3.1 Election. Licensee may elect up to three (3) Candidate Fields by delivering to Foundation, on or before
the Election Deadline, a Field Election Notice in the form of Exhibit D, signed by an officer of Licensee.
The Election Deadline is March 31, 2026.
3.2 Unelected fields. All Candidate Fields not elected by the Election Deadline revert to Foundation without
further notice. If no Field Election Notice is delivered by the Election Deadline this Agreement expires.
3.3 Election is by whole field. A Candidate Field is elected as defined in Exhibit B and may not be elected in
part.
3.4 One Reference Build. The Field Election Notice shall identify one Reference Build, which shall apply to
every Elected Field. Until the First Commercial Sale has occurred in every Elected Field, Licensee shall not
offer or sell Licensed Products in any other hardware configuration. Lenses, filters, firmware, illumination
and enclosures are not part of the Reference Build.
3.5 Statement of uses. The Field Election Notice shall list the Supported Uses on which Licensee relies in
each Elected Field, and shall disclose each use within an Elected Field about which Licensee has received an
inquiry and which is not a Supported Use. A Field Election Notice that lists as a Supported Use one that
does not meet Section 1.9 is a material breach.

--- page 3 of 5 ---
PSRF-2024-0117  |  Executed copy
Page 3
3.6 Irrevocable. A Field Election Notice may not be withdrawn or amended after delivery.
ARTICLE 4. CONSIDERATION
4.1 Election fees. With the Field Election Notice, Licensee shall pay the election fee stated in Exhibit B for
each Elected Field. Election fees are non-refundable and are not creditable against royalties.
4.2 Running royalty. Licensee shall pay a running royalty of five percent (5.0%) of Net Sales in each
calendar year.
4.3 Minimum annual royalty. For each Elected Field, Licensee shall pay a minimum annual royalty of sixty
thousand dollars ($60,000) for calendar year 2028 and for each calendar year after it. Running royalties paid
on Net Sales in that Elected Field in the same calendar year are creditable against the minimum for that
Elected Field only. There is no minimum for calendar years before 2028.
4.4 Payment. Running royalties are due within forty-five (45) days after each calendar half-year, with a
report in the form Foundation reasonably requires. Any shortfall against a minimum is due with the second
report of the year.
4.5 Records. Licensee shall keep records sufficient to verify amounts due for five years and shall permit
audit once in any calendar year on thirty days' notice.
4.6 Late payment. Late amounts bear interest at one percent (1.0%) per month.
ARTICLE 5. DILIGENCE
5.1 General. Licensee shall use commercially reasonable efforts to bring Licensed Products to market in
every Elected Field.
5.2 First Commercial Sale. Licensee shall achieve the First Commercial Sale in each Elected Field not later
than eighteen (18) months after the Election Deadline.
5.3 Progress reports. Licensee shall report progress in each Elected Field on January 31 and July 31 of each
year.
5.4 Failure. If Licensee fails to achieve the First Commercial Sale in any Elected Field by the date required
by Section 5.2, Foundation may terminate this Agreement in its entirety, as to all Elected Fields, on sixty
(60) days' written notice. There is no right to cure by withdrawing from the Elected Field concerned.
ARTICLE 6. PATENT PROSECUTION AND ENFORCEMENT
6.1 Foundation controls prosecution and maintenance of the Patent Rights and shall keep Licensee
reasonably informed. Licensee shall reimburse twenty-five percent (25%) of out-of-pocket prosecution costs
incurred after the Effective Date, to a cap of $18,000 in any calendar year.
6.2 Licensee has the first right, not the obligation, to enforce the Patent Rights against infringement in an
Elected Field. Recoveries after costs are treated as Net Sales.
ARTICLE 7. COMPLIANCE
7.1 Export. Each party shall comply with the export control laws of the United States. Licensee is solely
responsible for classifying Licensed Products and for obtaining any license required to export them or to
release controlled technology. Foundation makes no representation that any export may be made without a
license.

--- page 4 of 5 ---
PSRF-2024-0117  |  Executed copy
Page 4
7.2 Laws and standards. Licensee is responsible for all regulatory clearances, certifications and product
safety requirements applying to Licensed Products in each Elected Field.
ARTICLE 8. TERM AND TERMINATION
8.1 This Agreement begins on the Effective Date and, unless it expires under Section 3.2 or is terminated
earlier, continues until the last Valid Claim expires.
8.2 Foundation may terminate on thirty (30) days' written notice for non-payment, and on sixty (60) days'
written notice for any other material breach, if the breach is not cured within the notice period.
8.3 Licensee may terminate at any time after the Election Deadline on ninety (90) days' written notice.
Amounts accrued to the date of termination, including minimum annual royalties for the year of termination,
remain payable.
8.4 Sections 1, 4.5, 8.3, 9 and 10 survive.
ARTICLE 9. WARRANTIES AND LIABILITY
9.1 Foundation represents that it has the right to grant the license. FOUNDATION MAKES NO OTHER
WARRANTY, EXPRESS OR IMPLIED, INCLUDING AS TO MERCHANTABILITY, FITNESS FOR A
PARTICULAR PURPOSE OR FREEDOM FROM INFRINGEMENT.
9.2 Licensee shall indemnify Foundation and Patapsco State University against third-party claims arising
from Licensed Products. Licensee shall carry product liability cover of not less than $5,000,000 per
occurrence from the First Commercial Sale.
9.3 Neither party is liable for indirect or consequential loss.
ARTICLE 10. GENERAL
10.1 Notices are effective on receipt by hand or by recognized overnight courier at the addresses above, for
Foundation to the attention of the Director of Licensing.
10.2 This Agreement is governed by the laws of Maryland, is the entire agreement of the parties on its
subject, and may be amended only in writing signed by both.
10.3 Licensee may assign this Agreement only with the sale of substantially all of the business to which it
relates.
For Patapsco State University Research Foundation
For Calder Reach Imaging, Inc.
/s/ Harold Marshall
Harold Marshall, Director of Licensing
September 27, 2024
/s/ Olga James
Olga James, President
September 30, 2024

--- page 5 of 5 ---
PSRF-2024-0117  |  Executed copy
Page 5
EXHIBIT A. PATENT RIGHTS
Docket
Title
Status at Effective
Date
PSU-19-044-US1
Low-leakage planar InGaAs photodiode array with two-layer passivation
Issued
PSU-19-044-US2
Method of forming low-leakage planar photodiodes (divisional)
Pending
PSU-21-012-US1
Dual-gain capacitive transimpedance readout circuit for infrared arrays
Issued
PSU-21-012-EP1
Dual-gain readout circuit (European counterpart)
Pending
PSU-22-071-US1
Integrated thermoelectric sealed package for infrared focal plane arrays
Pending
EXHIBIT B. CANDIDATE FIELDS AND ELECTION FEES
Ref.
Candidate Field
Definition
Election fee
B-1
Degraded Visual Environment
Imaging
Imaging to aid navigation, piloting or observation of scenes through
fog, haze, smoke, dust or precipitation, or at low visibility.
$120,000
B-2
Night Security and Search
Imaging of persons, vehicles or premises at night for security, safety
or search, for civil users.
$75,000
B-3
Industrial Process
Thermography
Radiometric or thermographic imaging of materials, tooling or plant
in industrial operations.
$60,000
B-4
Photovoltaic Asset Inspection
Imaging inspection of photovoltaic cells, modules and arrays.
$60,000
B-5
Gas Emission Detection
Imaging to detect, locate or quantify gas releases.
$75,000
B-6
Food and Agricultural Sorting
Imaging to grade, sort or inspect food, feed, seed and agricultural
products.
$50,000
B-7
Surface Condition Sensing
Imaging to detect ice, snow, frost or water on roads, bridges, runways
and aircraft surfaces.
$50,000
B-8
Cultural Heritage Imaging
Imaging of works of art, manuscripts, archives and artifacts.
$25,000
B-9
Life Science and Medical
Imaging
Imaging of cells, tissue, animals or patients for research, diagnosis or
surgical guidance.
$100,000
B-10
Water and Wastewater
Infrastructure
Imaging inspection of intakes, conduits, tunnels, tanks and associated
works.
$25,000
B-11
Recycling and Materials
Recovery
Imaging to identify or sort waste and secondary materials.
$50,000
EXHIBIT C. RESERVED FIELDS
Ref.
Reserved Field
Definition
Holder
R-1
Semiconductor and
Photovoltaic Manufacture
Inspection, metrology or alignment of semiconductor wafers,
dies and devices, and of photovoltaic cells and modules, at any
point up to their shipment from the facility in which they are
made.
Third-party exclusive
licensee
R-2
Optical Communications
Beam acquisition, tracking, alignment, characterization or
reception of light used to carry communications.
Third-party exclusive
licensee
R-3
Defense and Intelligence
Any sale to, or for end use by, a defense or intelligence
organization of any government.
Retained by
Foundation
EXHIBIT D. FORM OF FIELD ELECTION NOTICE
Supplied to Licensee by Foundation as a separate Word document.
```

## Sea\_Trial\_Note\_KH-031.pdf

[Open the file](inputs/Sea_Trial_Note_KH-031.pdf) · PDF, 4 KB

```
Calder Reach Imaging  |  KH-031
Page 1
Sea Trial Note KH-031: CR-640 in reduced visibility
Kelly Holmes, Field Applications | March 30, 2026 | Calder Reach Imaging, Inc.
Purpose
To show a harbor pilots' association what the CR-640 does when visibility is poor. Trials were run from the
pilot launch in the upper Chesapeake over three mornings. Core SN 0226-07 with the 25 mm lens and a
1,500 nm long-pass filter was mounted beside a color visible camera with the same field of view.
Conditions
Light winds, hazy, no precipitation. The haze was the brown, dry kind that has sat over the bay this spring,
with controlled burning reported on the Eastern Shore on March 23 to 25. Air temperature 9 to 17 °C.
Visibility was read from the airport ASOS nearest the trial area; relative humidity from the launch.
Results
Run
Local time
Visibility
(nmi)
RH (%)
Target
Visible camera lost
target (nmi)
CR-640 lost target
(nmi)
1
Mar 24 07:40
2.6
64
Ch. marker 16
1.4
3.1
2
Mar 24 09:15
2.9
61
Work boat, 30 ft
1.7
3.9
3
Mar 24 10:50
3.3
57
Ch. marker 18
1.9
4.4
4
Mar 25 08:05
2.2
68
Work boat, 30 ft
1.2
2.9
5
Mar 25 11:30
3.8
55
Bridge fender
2.6
6.2
6
Mar 26 08:20
2.4
66
Ch. marker 16
1.3
3.0
7
Mar 26 13:10
4.1
52
Bridge fender
2.8
6.6
Average range advantage over the visible camera: 2.3 times. In every run the CR-640 held the target beyond
the reported visibility, and the pilots on board were impressed.
Conclusion
The CR-640 sees through reduced visibility. I recommend that pilotage in fog leads our field election. The
pilots have 40 to 60 fog closures a year and would buy for every launch and most of the assisted ships.
Raw video is on the shared drive under KH-031. No filter other than the long-pass was used, and gain was
set to low with automatic exposure.
```
