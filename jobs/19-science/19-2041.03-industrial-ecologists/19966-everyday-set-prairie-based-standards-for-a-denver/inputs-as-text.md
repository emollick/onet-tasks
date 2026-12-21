# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SUS-M-07\_reference\_ecosystem\_standards\_v3.docx

[Open the file](inputs/SUS-M-07_reference_ecosystem_standards_v3.docx) · Word document, 39 KB

Montview Acoustical, Sustainability. Method note SUS-M-07, version 3, 2026-08-20. Caleb Montgomery

#### 1. What this is for

In 2025 the company committed to running each plant site so that it does the work of the ecosystem that would be there without us. This note says how we turn that into numbers. It covers all three plants. Denver goes first, then Pueblo and Casper.

A standard is what healthy local prairie does in an ordinary year, scaled to the **whole site**, roofs and yards included. It is never scaled to the planted area alone. We then work out what the site does today, the same way, and give the gap.

#### 2. Picking the reference studies

Take values from the grassland reference library. For the Denver plant, keep a record only if all of these hold:

- Native shortgrass or northern mixed-grass prairie, never plowed.

- Mean annual precipitation 300 to 450 mm and elevation 1,200 to 1,900 m.

- Ungrazed, or light or moderate grazing. No heavy grazing, fertilizer, irrigation or other treatment plots.

- For the yearly and seasonal rates (carbon exchange, evapotranspiration, nitrogen, sediment, runoff), at least two years of data.

- Soil carbon measured over 0 to 30 cm. Richness counted on 1 m² plots.

Use one value per site for each function. If a site has more than one, use the longest record. Put everything in the same unit, then take the **median** as the standard. Show the lowest and highest site value next to it, and the number of sites. Keep the list of what was dropped and why in the workbook.

#### 3. The seven functions

| **Function**                   | **Standard**                                                                                                                          | **Site today**                                                                                   |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| 1\. Holding rainfall           | Mean annual runoff from the daily gauge record and the curve number method, with every polygon treated as reference prairie (Table A) | Same record and method, with the actual cover                                                    |
| 2\. Storing carbon in soil     | Library median, 0 to 30 cm                                                                                                            | Survey cores averaged by cover type, times area. Roofs, pavement and gravel count as zero        |
| 3\. Taking up carbon each year | Library median, as net uptake in CO2                                                                                                  | Table B rates times area                                                                         |
| 4\. Cooling by evaporation     | Library median for June to August, in mm/day, and as heat removed (latent heat 2.45 MJ/kg)                                            | Table B rates times area. Only the rain-fed part counts. Show the irrigated part on its own line |
| 5\. Keeping nitrogen           | Library median, nitrogen leaving in runoff                                                                                            | Mean outfall total N times today’s annual runoff                                                 |
| 6\. Keeping soil               | Library median, sediment leaving in runoff                                                                                            | Mean outfall TSS times today’s annual runoff                                                     |
| 7\. Native plant richness      | Library median, native species per 1 m²                                                                                               | Mean of the survey quadrats for each planted cover type. Not added up across the site            |

**Runoff.** Initial abstraction is 0.2S. Run it day by day on each polygon and average over the ten years. Traces and missing days count as zero, and snow is treated as rain. The detention basin slows water down but releases all of it, so it counts only by its own cover. Check the result for prairie against the library’s plot runoff values. They should be in the same range.

**Capture depth.** For the civil engineer, also give the depth of runoff per day that would have to be held and soaked in from all roofs, pavement and gravel for mean annual site runoff to come down to the standard. Assume storage is empty again by the next day and leave the other cover types as they are. Give it as inches over those surfaces and as a volume.

**Carbon uptake.** Show the plant’s yearly Scope 1 and 2 emissions beside this standard, as a multiple of it. People will ask.

**Outfall samples.** Total N is TKN plus NO3+NO2. Use half the reporting limit for non-detects. Leave out rejected samples, keep estimated ones, and take the plain mean.

**Cores and quadrats.** Leave out a core that stopped short of 30 cm. Average all other cores of a cover type together, whichever polygon they came from. Plants not identified to species do not count as native.

#### 4. What we hand to designers

A standards sheet of two pages. For each function it gives the standard per acre and for the site, where the site is today, the gap, the range across studies, and what the number asks of the design. It says plainly which standards the grounds could meet with the buildings and yards as they are, and which they could not. The workbook sits behind it with the screening, the conversions and the working.

#### Table A. Curve numbers

| **Cover**                                      | **Soil group B** | **Soil group C** |
|------------------------------------------------|------------------|------------------|
| Reference prairie (herbaceous, good condition) | 62               | 74               |
| PRAI, native grass strip                       | 62               | 74               |
| TURF, irrigated lawn                           | 61               | 74               |
| XERI, shrub beds                               | 69               | 79               |
| DETN, grassed basin                            | 69               | 79               |
| GRAV, gravel and ballast                       | 85               | 89               |
| ROOF and PAVE                                  | 98               | 98               |

#### Table B. Rates for existing cover

Our own working set for the Front Range plants. Turf uptake is low because the clippings are hauled off.

| **Cover**     | **Net carbon uptake (g C/m²/yr)** | **Evapotranspiration, Jun to Aug, rain-fed (mm/day)** | **Added by irrigation (mm/day)** |
|---------------|-----------------------------------|-------------------------------------------------------|----------------------------------|
| PRAI          | 20                                | 1.8                                                   | 0                                |
| TURF          | 5                                 | 1.3                                                   | 3.4                              |
| XERI          | 8                                 | 1.2                                                   | 0                                |
| DETN          | 10                                | 1.5                                                   | 0                                |
| GRAV          | 0                                 | 0.2                                                   | 0                                |
| ROOF and PAVE | 0                                 | 0.1                                                   | 0                                |

## campus\_land\_cover\_2026-07.csv

[Open the file](inputs/campus_land_cover_2026-07.csv) · CSV table, 1 KB

| poly\_id | cover | description | hsg | area\_sqft |
|---|---|---|---|---|
| LC-01a | PRAI | North native strip, along fence line | B | 68712 |
| LC-01b | PRAI | North native strip, along fence line | C | 47544 |
| LC-02a | PAVE | Truck court and north drive | B | 97342 |
| LC-02b | PAVE | Truck court and north drive | C | 67354 |
| LC-03 | TURF | West lawn | B | 94842 |
| LC-04a | ROOF | Plant 1, panel line and finishing | B | 296980 |
| LC-04b | ROOF | Plant 1, panel line and finishing | C | 40236 |
| LC-05 | PAVE | Fire lane between Plant 1 and warehouse | C | 39278 |
| LC-06 | ROOF | Warehouse | C | 105918 |
| LC-07 | PAVE | Warehouse docks | C | 27244 |
| LC-08 | GRAV | Rail spur, ballast | C | 58438 |
| LC-09 | XERI | Shrub beds, visitor entry | B | 59572 |
| LC-10 | PAVE | Employee parking | B | 186632 |
| LC-11 | XERI | Parking island 1 | B | 4480 |
| LC-12 | XERI | Parking island 2 | B | 4480 |
| LC-13 | XERI | Parking island 3 | B | 4480 |
| LC-14 | ROOF | Office and lab | B | 54488 |
| LC-15 | TURF | Office lawn | B | 36064 |
| LC-16a | PAVE | Trailer lot | B | 27720 |
| LC-16b | PAVE | Trailer lot | C | 110880 |
| LC-17 | GRAV | Laydown yard | C | 90628 |
| LC-18 | DETN | Detention basin, grassed, outlet to Outfall 001 | C | 59984 |
| LC-19a | TURF | South frontage lawn | B | 50716 |
| LC-19b | TURF | South frontage lawn | C | 35092 |

## campus\_land\_cover\_plan.pdf

[Open the file](inputs/campus_land_cover_plan.pdf) · PDF, 27 KB

```
Soil group B  
Soil group C
Outfall 001
1,384 ft
1,206 ft
LC-01b
LC-01a   North native strip
LC-02b
LC-02a   Truck court and north drive
LC-03
West
lawn
LC-04b
LC-04a
Plant 1
panel line and finishing
LC-05
Fire
lane
LC-06
Warehouse
LC-07
Docks
LC-08
Rail
spur
LC-09
Shrub beds, visitor entry
LC-10
Employee parking
LC-11
LC-12
LC-13
LC-14
Office
and lab
LC-15
Office
lawn
LC-16b
LC-16a
LC-16b
Trailer lot
LC-17
Laydown yard
LC-18
Detention basin
LC-19b
LC-19a   South frontage lawn
MONTVIEW ACOUSTICAL
Denver plant and campus
LAND COVER PLAN
N
ROOF  Roof
PAVE  Asphalt and concrete
GRAV  Gravel and ballast
TURF  Irrigated lawn
XERI  Mulched shrub beds
PRAI  Native grass strip
DETN  Detention basin, grassed
Hydrologic soil group line
0
100
200 ft
Scale 1 in = 120 ft (17 x 11 sheet)
NOTES
1. Areas are in campus_land_cover_2026-07.csv.
    Split polygons carry a and b.
2. Cover walked and checked 2026-07-13.
3. LC-10 area excludes the three islands.
4. All surface water leaves by Outfall 001.
5. Soil group from county soil survey and
    two borings (2021).
Drawn
L. Stallworth
Checked
T. Mensah
Date
2026-07-20
Drawing
DEN-SITE-014, rev B
```

## campus\_soil\_veg\_survey\_2026-07.xlsx

[Open the file](inputs/campus_soil_veg_survey_2026-07.xlsx) · Excel workbook, 16 KB

**Sheet: Soil cores**

| Core | Polygon | Cover | Date | Depth top (cm) | Depth bottom (cm) | Bulk density (g/cm3) | Organic C (%) | Coarse fragments (% vol) | Field note |
|---|---|---|---|---|---|---|---|---|---|
| T-1 | LC-03 | TURF | 2026-07-14 | 0 | 10 | 1.22 | 1.32 | 1 |   |
| T-1 | LC-03 | TURF | 2026-07-14 | 10 | 20 | 1.43 | 0.76 | 2 |   |
| T-1 | LC-03 | TURF | 2026-07-14 | 20 | 30 | 1.42 | 0.48 | 4 |   |
| T-2 | LC-03 | TURF | 2026-07-14 | 0 | 10 | 1.3 | 1.78 | 4 |   |
| T-2 | LC-03 | TURF | 2026-07-14 | 10 | 20 | 1.45 | 0.94 | 2 |   |
| T-2 | LC-03 | TURF | 2026-07-14 | 20 | 30 | 1.48 | 0.72 | 3 |   |
| T-3 | LC-15 | TURF | 2026-07-14 | 0 | 10 | 1.31 | 1.55 | 1 |   |
| T-3 | LC-15 | TURF | 2026-07-14 | 10 | 20 | 1.42 | 0.86 | 2 |   |
| T-3 | LC-15 | TURF | 2026-07-14 | 20 | 30 | 1.46 | 0.55 | 2 |   |
| T-4 | LC-19a | TURF | 2026-07-14 | 0 | 10 | 1.29 | 1.51 | 2 | Thatch layer removed before weighing |
| T-4 | LC-19a | TURF | 2026-07-14 | 10 | 20 | 1.39 | 0.89 | 2 |   |
| T-4 | LC-19a | TURF | 2026-07-14 | 20 | 30 | 1.44 | 0.56 | 2 |   |
| T-5 | LC-19b | TURF | 2026-07-14 | 0 | 10 | 1.27 | 1.28 | 1 |   |
| T-5 | LC-19b | TURF | 2026-07-14 | 10 | 20 | 1.4 | 0.76 | 3 |   |
| T-5 | LC-19b | TURF | 2026-07-14 | 20 | 30 | 1.47 | 0.49 | 4 |   |
| P-1 | LC-01a | PRAI | 2026-07-15 | 0 | 10 | 1.21 | 1.39 | 4 |   |
| P-1 | LC-01a | PRAI | 2026-07-15 | 10 | 20 | 1.33 | 0.83 | 2 |   |
| P-1 | LC-01a | PRAI | 2026-07-15 | 20 | 30 | 1.39 | 0.58 | 2 |   |
| P-2 | LC-01a | PRAI | 2026-07-15 | 0 | 10 | 1.21 | 1.49 | 1 |   |
| P-2 | LC-01a | PRAI | 2026-07-15 | 10 | 20 | 1.35 | 0.89 | 1 |   |
| P-2 | LC-01a | PRAI | 2026-07-15 | 20 | 30 | 1.39 | 0.71 | 4 |   |
| P-3 | LC-01b | PRAI | 2026-07-15 | 0 | 10 | 1.27 | 1.33 | 4 |   |
| P-3 | LC-01b | PRAI | 2026-07-15 | 10 | 20 | 1.32 | 0.83 | 4 |   |
| P-3 | LC-01b | PRAI | 2026-07-15 | 20 | 30 | 1.38 | 0.59 | 1 |   |
| P-4 | LC-01b | PRAI | 2026-07-15 | 0 | 10 | 1.25 | 1.36 | 4 |   |
| P-4 | LC-01b | PRAI | 2026-07-15 | 10 | 20 | 1.38 | 0.82 | 4 |   |
| P-4 | LC-01b | PRAI | 2026-07-15 | 20 | 30 | 1.37 | 0.62 | 4 |   |
| X-1 | LC-09 | XERI | 2026-07-14 | 0 | 10 | 1.38 | 0.91 | 6 |   |
| X-1 | LC-09 | XERI | 2026-07-14 | 10 | 20 | 1.51 | 0.56 | 12 |   |
| X-1 | LC-09 | XERI | 2026-07-14 | 20 | 30 | 1.52 | 0.43 | 8 |   |
| X-2 | LC-09 | XERI | 2026-07-14 | 0 | 10 | 1.39 | 0.92 | 6 |   |
| X-2 | LC-09 | XERI | 2026-07-14 | 10 | 20 | 1.49 | 0.52 | 9 |   |
| X-2 | LC-09 | XERI | 2026-07-14 | 20 | 30 | 1.56 | 0.35 | 9 |   |
| X-3 | LC-12 | XERI | 2026-07-14 | 0 | 10 | 1.32 | 0.79 | 12 |   |
| X-3 | LC-12 | XERI | 2026-07-14 | 10 | 20 | 1.48 | 0.51 | 7 | Refusal at 21 cm on old curb base, 20-30 not taken |
| X-4 | LC-09 | XERI | 2026-07-14 | 0 | 10 | 1.36 | 0.85 | 9 |   |
| X-4 | LC-09 | XERI | 2026-07-14 | 10 | 20 | 1.5 | 0.56 | 4 |   |
| X-4 | LC-09 | XERI | 2026-07-14 | 20 | 30 | 1.57 | 0.43 | 5 |   |
| D-1 | LC-18 | DETN | 2026-07-16 | 0 | 10 | 1.51 | 0.69 | 10 |   |
| D-1 | LC-18 | DETN | 2026-07-16 | 10 | 20 | 1.54 | 0.43 | 8 |   |
| D-1 | LC-18 | DETN | 2026-07-16 | 20 | 30 | 1.55 | 0.32 | 7 |   |
| D-2 | LC-18 | DETN | 2026-07-16 | 0 | 10 | 1.48 | 0.58 | 5 | Silt deposit on surface, included |
| D-2 | LC-18 | DETN | 2026-07-16 | 10 | 20 | 1.58 | 0.34 | 8 |   |
| D-2 | LC-18 | DETN | 2026-07-16 | 20 | 30 | 1.65 | 0.26 | 4 |   |
| D-3 | LC-18 | DETN | 2026-07-16 | 0 | 10 | 1.45 | 0.85 | 6 |   |
| D-3 | LC-18 | DETN | 2026-07-16 | 10 | 20 | 1.59 | 0.47 | 9 |   |
| D-3 | LC-18 | DETN | 2026-07-16 | 20 | 30 | 1.62 | 0.38 | 11 |   |
| D-4 | LC-18 | DETN | 2026-07-16 | 0 | 10 | 1.46 | 0.67 | 4 |   |
| D-4 | LC-18 | DETN | 2026-07-16 | 10 | 20 | 1.52 | 0.4 | 9 |   |
| D-4 | LC-18 | DETN | 2026-07-16 | 20 | 30 | 1.53 | 0.3 | 9 |   |

**Sheet: Quadrats (1 m2)**

| Quadrat | Polygon | Cover | Date | Species | Common name | Origin | Cover (%) |
|---|---|---|---|---|---|---|---|
| Q01 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 24 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Bouteloua dactyloides | buffalograss | N | 18 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 10 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Sphaeralcea coccinea | scarlet globemallow | N | 2 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Gutierrezia sarothrae | broom snakeweed | N | 4 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Bromus tectorum | cheatgrass | I | 15 |
| Q01 | LC-01a | PRAI | 2026-07-15 | Convolvulus arvensis | field bindweed | I | 4 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 37 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Bouteloua dactyloides | buffalograss | N | 12 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 8 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Sporobolus cryptandrus | sand dropseed | N | 4 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Artemisia frigida | fringed sage | N | 3 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Opuntia polyacantha | plains pricklypear | N | 4 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Ratibida columnifera | prairie coneflower | N | 1 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Plantago patagonica | woolly plantain | N | 1 |
| Q02 | LC-01a | PRAI | 2026-07-15 | Bromus tectorum | cheatgrass | I | 12 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 34 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Bouteloua dactyloides | buffalograss | N | 14 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 11 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Sphaeralcea coccinea | scarlet globemallow | N | 3 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Artemisia frigida | fringed sage | N | 3 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Gutierrezia sarothrae | broom snakeweed | N | 4 |
| Q03 | LC-01a | PRAI | 2026-07-15 | Bromus tectorum | cheatgrass | I | 10 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 28 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 6 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Sporobolus cryptandrus | sand dropseed | N | 5 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Aristida purpurea | purple threeawn | N | 6 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Opuntia polyacantha | plains pricklypear | N | 2 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Gutierrezia sarothrae | broom snakeweed | N | 3 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Plantago patagonica | woolly plantain | N | 1 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Bromus tectorum | cheatgrass | I | 12 |
| Q04 | LC-01a | PRAI | 2026-07-15 | Unknown forb (vegetative) |   | U | 1 |
| Q05 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 37 |
| Q05 | LC-01a | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 10 |
| Q05 | LC-01a | PRAI | 2026-07-15 | Aristida purpurea | purple threeawn | N | 4 |
| Q05 | LC-01a | PRAI | 2026-07-15 | Opuntia polyacantha | plains pricklypear | N | 3 |
| Q05 | LC-01a | PRAI | 2026-07-15 | Bassia scoparia | kochia | I | 4 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 22 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Bouteloua dactyloides | buffalograss | N | 16 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Aristida purpurea | purple threeawn | N | 4 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Ratibida columnifera | prairie coneflower | N | 1 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Plantago patagonica | woolly plantain | N | 1 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Bromus tectorum | cheatgrass | I | 11 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Bassia scoparia | kochia | I | 3 |
| Q06 | LC-01a | PRAI | 2026-07-15 | Convolvulus arvensis | field bindweed | I | 5 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 26 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 6 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Sporobolus cryptandrus | sand dropseed | N | 6 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Sphaeralcea coccinea | scarlet globemallow | N | 1 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Gutierrezia sarothrae | broom snakeweed | N | 3 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Heterotheca villosa | hairy false goldenaster | N | 3 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Bassia scoparia | kochia | I | 3 |
| Q07 | LC-01b | PRAI | 2026-07-15 | Convolvulus arvensis | field bindweed | I | 2 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Bouteloua gracilis | blue grama | N | 24 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Pascopyrum smithii | western wheatgrass | N | 10 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Sporobolus cryptandrus | sand dropseed | N | 4 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Artemisia frigida | fringed sage | N | 2 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Ratibida columnifera | prairie coneflower | N | 1 |
| Q08 | LC-01b | PRAI | 2026-07-15 | Plantago patagonica | woolly plantain | N | 1 |

… (102 more rows in the original file)

**Sheet: Notes**

- Denver campus soil and vegetation survey, July 2026
- Field crew: Noah Evans, Leticia Stallworth
- Polygon IDs match campus\_land\_cover\_2026-07.csv. Cover codes: ROOF roofs, PAVE asphalt and concrete, GRAV gravel and ballast, TURF irrigated bluegrass lawn, XERI mulched shrub beds (drip for first two seasons only, now off), PRAI native grass strip, DETN grassed detention basin.
- Cores: 5 cm diameter, 10 cm increments to 30 cm. Organic C by dry combustion after acid treatment, so carbonates are out.
- Quadrats: 1 m x 1 m, random points. Origin N = native to Colorado, I = introduced, U = not identified to species. Planted natives are coded N.
- No cores or quadrats under roofs, pavement or gravel.

## grassland\_reference\_library.xlsx

[Open the file](inputs/grassland_reference_library.xlsx) · Excel workbook, 13 KB

**Sheet: Studies**

| Rec | Function | Site | Location | Elev (m) | MAP (mm) | Vegetation | Land history | Soil texture | Treatment | Years of data | Measure | Value | Unit as reported | Source type | Extraction note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR-001 | Soil carbon | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2011 | SOC, 0-30 cm | 3.42 | kg C/m2 | Journal article |   |
| GR-002 | Soil carbon | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2016 | SOC, 0-10 cm | 14.9 | Mg C/ha | Journal article | Surface layer only |
| GR-003 | Soil carbon | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Heavy grazing | 2011 | SOC, 0-30 cm | 3.05 | kg C/m2 | Journal article | Same paper as GR-001 |
| GR-004 | Soil carbon | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2014 | SOC, 0-30 cm | 47.1 | Mg C/ha | Agency report |   |
| GR-005 | Soil carbon | Carrizo Bench | Baca Co., CO | 1320 | 396 | Shortgrass, blue grama / galleta | Native, never plowed | loam | Moderate grazing | 2008 | SOC, 0-30 cm | 31.5 | Mg C/ha | Thesis |   |
| GR-006 | Soil carbon | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2012 | SOC, 0-30 cm | 44.8 | Mg C/ha | Thesis |   |
| GR-007 | Soil carbon | Rattlesnake Table | El Paso Co., CO | 1790 | 431 | Shortgrass, blue grama / western wheatgrass | Native, never plowed | sandy clay loam | Ungrazed | 2019 | SOC, 0-30 cm | 38.6 | Mg C/ha | Thesis | Exclosure since 1996 |
| GR-008 | Soil carbon | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2017 | SOC, 0-30 cm | 4030 | g C/m2 | Thesis |   |
| GR-009 | Soil carbon | Hasty Draw | Prowers Co., CO | 1240 | 355 | Shortgrass, blue grama / buffalograss | Native, never plowed | clay loam | Moderate grazing | 2009 | SOC, 0-100 cm | 78.2 | Mg C/ha | Thesis | Not split by depth in the paper |
| GR-010 | Soil carbon | Bijou Terrace | Morgan Co., CO | 1405 | 338 | Shortgrass, blue grama / sand dropseed | Native, never plowed | sandy loam | Moderate grazing | 2020 | SOC, 0-30 cm | 29.7 | Mg C/ha | Thesis |   |
| GR-011 | Soil carbon | Keota Old Field | Weld Co., CO | 1560 | 345 | Reseeded grass (crested wheatgrass mix) | Plowed for wheat to 1987, then reseeded | sandy loam | Ungrazed | 2015 | SOC, 0-30 cm | 26.1 | Mg C/ha | Journal article | 28 years after reseeding |
| GR-012 | Soil carbon | Wildcat Ridge | Riley Co., KS | 390 | 838 | Tallgrass, big bluestem / Indiangrass | Native, never plowed | silty clay loam | Ungrazed | 2010 | SOC, 0-30 cm | 81.4 | Mg C/ha | Agency report |   |
| GR-013 | Soil carbon | Gore Park | Grand Co., CO | 2610 | 478 | Montane, Arizona fescue / oatgrass | Native, never plowed | loam | Light grazing | 2013 | SOC, 0-30 cm | 72 | Mg C/ha | Agency report |   |
| GR-014 | Annual carbon exchange | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2005-2013 | NEE, annual mean | -31 | g C/m2/yr | Thesis | Negative NEE = uptake by the land |
| GR-015 | Annual carbon exchange | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2007-2009 | NEE, annual mean | -58 | g C/m2/yr | Thesis | Three wet years out of the same tower record |
| GR-016 | Annual carbon exchange | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2012-2016 | NEP, annual mean | 44 | g C/m2/yr | Journal article | NEP, positive = uptake |
| GR-017 | Annual carbon exchange | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2003-2008 | NEE, annual mean | -52 | g C/m2/yr | Journal article | Negative = uptake |
| GR-018 | Annual carbon exchange | Rattlesnake Table | El Paso Co., CO | 1790 | 431 | Shortgrass, blue grama / western wheatgrass | Native, never plowed | sandy clay loam | Ungrazed | 2015-2019 | NEE, annual mean | -95 | g CO2/m2/yr | Thesis | Reported as CO2, not C. Negative = uptake |
| GR-019 | Annual carbon exchange | Carrizo Bench | Baca Co., CO | 1320 | 396 | Shortgrass, blue grama / galleta | Native, never plowed | loam | Moderate grazing | 2010-2013 | NEE, annual mean | 9 | g C/m2/yr | Journal article | Net source over a drought run. Negative = uptake |
| GR-020 | Annual carbon exchange | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2014-2018 | NEP, annual mean | 18 | g C/m2/yr | Agency report |   |
| GR-021 | Annual carbon exchange | Bijou Terrace | Morgan Co., CO | 1405 | 338 | Shortgrass, blue grama / sand dropseed | Native, never plowed | sandy loam | Moderate grazing | 2018-2021 | NEP, annual mean | 22 | g C/m2/yr | Agency report |   |
| GR-022 | Annual carbon exchange | Hasty Draw | Prowers Co., CO | 1240 | 355 | Shortgrass, blue grama / buffalograss | Native, never plowed | clay loam | Moderate grazing | 2015 | NEE, annual | -77 | g C/m2/yr | Agency report | Single year |
| GR-023 | Annual carbon exchange | Keota Old Field | Weld Co., CO | 1560 | 345 | Reseeded grass (crested wheatgrass mix) | Plowed for wheat to 1987, then reseeded | sandy loam | Ungrazed | 2010-2014 | NEE, annual mean | -61 | g C/m2/yr | Journal article | Soil still rebuilding |
| GR-024 | Annual carbon exchange | Wildcat Ridge | Riley Co., KS | 390 | 838 | Tallgrass, big bluestem / Indiangrass | Native, never plowed | silty clay loam | Burned annually | 1997-2006 | NEE, annual mean | -128 | g C/m2/yr | Journal article |   |
| GR-025 | Annual carbon exchange | Jornada Flat | Socorro Co., NM | 1605 | 244 | Desert grassland, black grama | Native, never plowed | loamy sand | Ungrazed | 2008-2015 | NEP, annual mean | -12 | g C/m2/yr | Thesis |   |
| GR-026 | Summer evapotranspiration | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2005-2013 | ET, Jun-Aug mean | 1.9 | mm/day | Thesis |   |
| GR-027 | Summer evapotranspiration | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2012-2016 | ET, Jun-Aug mean | 2.2 | mm/day | Journal article |   |
| GR-028 | Summer evapotranspiration | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2003-2008 | ET, Jun-Aug mean | 184 | mm per Jun-Aug (92 days) | Journal article |   |
| GR-029 | Summer evapotranspiration | Rattlesnake Table | El Paso Co., CO | 1790 | 431 | Shortgrass, blue grama / western wheatgrass | Native, never plowed | sandy clay loam | Ungrazed | 2015-2019 | Latent heat flux, Jun-Aug 24 h mean | 58 | W/m2 | Thesis |   |
| GR-030 | Summer evapotranspiration | Carrizo Bench | Baca Co., CO | 1320 | 396 | Shortgrass, blue grama / galleta | Native, never plowed | loam | Moderate grazing | 2010-2013 | ET, Jun-Aug mean | 1.6 | mm/day | Journal article |   |
| GR-031 | Summer evapotranspiration | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2014-2018 | ET, Jun-Aug mean | 2.1 | mm/day | Agency report |   |
| GR-032 | Summer evapotranspiration | Bijou Terrace | Morgan Co., CO | 1405 | 338 | Shortgrass, blue grama / sand dropseed | Native, never plowed | sandy loam | Moderate grazing | 2018-2021 | ET, Jun-Aug mean | 1.7 | mm/day | Agency report |   |
| GR-033 | Summer evapotranspiration | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Irrigated +100 mm | 2011-2013 | ET, Jun-Aug mean | 3 | mm/day | Journal article | Water addition plots |
| GR-034 | Summer evapotranspiration | Wildcat Ridge | Riley Co., KS | 390 | 838 | Tallgrass, big bluestem / Indiangrass | Native, never plowed | silty clay loam | Ungrazed | 1997-2006 | ET, Jun-Aug mean | 4.4 | mm/day | Journal article |   |
| GR-035 | Nitrogen export | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2006-2012 | Total N in runoff | 0.12 | kg N/ha/yr | Journal article |   |
| GR-036 | Nitrogen export | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | +N 10 g/m2/yr | 2006-2012 | Total N in runoff | 0.55 | kg N/ha/yr | Journal article | Fertilized plots |
| GR-037 | Nitrogen export | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2012-2015 | Total N in runoff | 0.31 | kg N/ha/yr | Agency report |   |
| GR-038 | Nitrogen export | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2004-2008 | Total N in runoff | 18 | mg N/m2/yr | Thesis |   |
| GR-039 | Nitrogen export | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2014-2017 | Total N in runoff | 0.22 | kg N/ha/yr | Agency report |   |
| GR-040 | Nitrogen export | Bijou Terrace | Morgan Co., CO | 1405 | 338 | Shortgrass, blue grama / sand dropseed | Native, never plowed | sandy loam | Moderate grazing | 2018-2021 | Total N in runoff | 0.15 | kg N/ha/yr | Agency report |   |
| GR-041 | Nitrogen export | Hasty Draw | Prowers Co., CO | 1240 | 355 | Shortgrass, blue grama / buffalograss | Native, never plowed | clay loam | Moderate grazing | 2015 | Total N in runoff | 0.4 | kg N/ha/yr | Agency report | Single year, one 80 mm storm |
| GR-042 | Nitrogen export | Wildcat Ridge | Riley Co., KS | 390 | 838 | Tallgrass, big bluestem / Indiangrass | Native, never plowed | silty clay loam | Burned annually | 1998-2007 | Total N in runoff | 1.4 | kg N/ha/yr | Agency report |   |
| GR-043 | Nitrogen export | Sandhill Meadow | Cherry Co., NE | 1020 | 522 | Sandhills mixed, sand bluestem | Native, never plowed | fine sand | Moderate grazing | 2009-2012 | Total N in runoff | 0.05 | kg N/ha/yr | Thesis |   |
| GR-044 | Sediment export | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2006-2012 | Sediment yield | 45 | kg/ha/yr | Journal article |   |
| GR-045 | Sediment export | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Heavy grazing | 2006-2012 | Sediment yield | 260 | kg/ha/yr | Journal article |   |
| GR-046 | Sediment export | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2012-2015 | Sediment yield | 0.11 | t/ha/yr | Agency report | Metric tonnes |
| GR-047 | Sediment export | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2004-2008 | Sediment yield | 38 | kg/ha/yr | Thesis |   |
| GR-048 | Sediment export | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2014-2017 | Sediment yield | 8.4 | g/m2/yr | Agency report |   |
| GR-049 | Sediment export | Hasty Draw | Prowers Co., CO | 1240 | 355 | Shortgrass, blue grama / buffalograss | Native, never plowed | clay loam | Moderate grazing | 1974-1981 | Sediment yield | 125 | lb/ac/yr | Agency report | Small watershed with stock pond survey |
| GR-050 | Sediment export | Bijou Terrace | Morgan Co., CO | 1405 | 338 | Shortgrass, blue grama / sand dropseed | Native, never plowed | sandy loam | Moderate grazing | 2018-2021 | Sediment yield | 62 | kg/ha/yr | Agency report |   |
| GR-051 | Sediment export | Carrizo Bench | Baca Co., CO | 1320 | 396 | Shortgrass, blue grama / galleta | Native, never plowed | loam | Moderate grazing | 2009-2013 | Sediment yield | 152 | kg/ha/yr | Journal article |   |
| GR-052 | Sediment export | Keota Old Field | Weld Co., CO | 1560 | 345 | Reseeded grass (crested wheatgrass mix) | Plowed for wheat to 1987, then reseeded | sandy loam | Ungrazed | 2010-2013 | Sediment yield | 96 | kg/ha/yr | Journal article |   |
| GR-053 | Sediment export | Jornada Flat | Socorro Co., NM | 1605 | 244 | Desert grassland, black grama | Native, never plowed | loamy sand | Ungrazed | 2008-2012 | Sediment yield | 610 | kg/ha/yr | Journal article |   |
| GR-054 | Native plant richness | Owl Creek Steppe | Weld Co., CO | 1640 | 342 | Shortgrass, blue grama / buffalograss | Native, never plowed | sandy loam | Moderate grazing | 2012 | Native vascular species, 1 m2 | 8.6 | species/plot | Thesis |   |
| GR-055 | Native plant richness | Vona Flats | Kit Carson Co., CO | 1385 | 412 | Shortgrass, blue grama / buffalograss | Native, never plowed | silt loam | Light grazing | 2014 | All vascular species, 1 m2, 80 % native | 8.9 | species/plot | Agency report | Native share is given in the paper, take 80 % |
| GR-056 | Native plant richness | Chalk Bench East | Laramie Co., WY | 1845 | 384 | Northern mixed, western wheatgrass / blue grama | Native, never plowed | loam | Light grazing | 2005 | Native vascular species, 1 m2 | 11.8 | species/plot | Journal article |   |
| GR-057 | Native plant richness | Rattlesnake Table | El Paso Co., CO | 1790 | 431 | Shortgrass, blue grama / western wheatgrass | Native, never plowed | sandy clay loam | Ungrazed | 2019 | Native vascular species, 1 m2 | 12.4 | species/plot | Thesis |   |
| GR-058 | Native plant richness | Arickaree Breaks | Washington Co., CO | 1430 | 425 | Shortgrass, blue grama / buffalograss | Native, never plowed | loam | Moderate grazing | 2016 | Native vascular species, 1 m2 | 9.3 | species/plot | Journal article |   |
| GR-059 | Native plant richness | Carrizo Bench | Baca Co., CO | 1320 | 396 | Shortgrass, blue grama / galleta | Native, never plowed | loam | Moderate grazing | 2011 | Native vascular species, 1 m2 | 6.4 | species/plot | Journal article |   |

… (11 more rows in the original file)

**Sheet: About**

- Great Plains grassland reference library, extraction table
- Compiled by Jamal Tran, last update 2026-08-28
- One row per value pulled from a source. Values and units are as printed in the source, nothing has been converted.
- MAP = mean annual precipitation at the site. SOC = soil organic carbon. NEE = net ecosystem exchange. NEP = net ecosystem production. ET = evapotranspiration.
- The library covers the wider Plains on purpose, so it holds sites that will not suit every plant. Screen before use.
- Site vegetation and land history are from the site descriptions in the sources.

## outfall\_001\_storm\_samples\_2024-2025.xlsx

[Open the file](inputs/outfall_001_storm_samples_2024-2025.xlsx) · Excel workbook, 6 KB

**Sheet: Outfall 001**

| Montview Acoustical, Denver plant. Outfall 001, storm event samples 2024 and 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Automatic sampler, flow-weighted composite over the event. Whole campus drains to Outfall 001. |   |   |   |   |   |   |   |
| Sample ID | Storm date | Event rain (in) | TSS (mg/L) | TKN (mg/L as N) | NO3+NO2 (mg/L as N) | Lab flag | Lab comment |
| OF1-24-01 | 2024-06-01 | 0.26 | 141 | 1.7 | 1.06 |   |   |
| OF1-24-02 | 2024-07-11 | 0.57 | 133 | 2.3 | 0.61 |   |   |
| OF1-24-03 | 2024-07-29 | 0.34 | 61 | 2.2 | 0.46 |   |   |
| OF1-24-04 | 2024-08-13 | 0.78 | 43 | 2.5 | 0.66 |   |   |
| OF1-24-05 | 2024-08-21 | 0.38 | 64 | 1.2 | &lt;0.10 | U | NO3+NO2 not detected at reporting limit |
| OF1-25-06 | 2025-04-04 | 1.49 | 73 | 1.7 | 0.7 |   |   |
| OF1-25-07 | 2025-04-05 | 0.33 | 100 | 0.9 | 0.42 |   |   |
| OF1-25-08 | 2025-05-09 | 0.23 | 412 | 6.8 | 1.9 | R | Rejected. Arrived at 14 C, sampler bottle overtopped |
| OF1-25-09 | 2025-05-26 | 1.49 | 322 | 1.1 | 0.33 |   |   |
| OF1-25-10 | 2025-06-05 | 0.81 | 90 | 2.6 | 0.94 | J | TSS duplicate RPD 22 %, estimated |
| OF1-25-11 | 2025-08-21 | 0.25 | 37 | 1.6 | 0.76 |   |   |
| OF1-25-12 | 2025-09-26 | 1.18 | 87 | 1.6 | 0.41 |   |   |
| Flags: U below reporting limit, J estimated but usable, R rejected. |   |   |   |   |   |   |   |

## plant\_rain\_gauge\_daily\_2016-2025.csv

[Open the file](inputs/plant_rain_gauge_daily_2016-2025.csv) · CSV table, 60 KB

| # Montview Acoustical - Denver plant weather station - heated tipping bucket on roof of Plant 1 |   |
|---|---|
| # Daily total midnight to midnight in inches; snow as melted water; T = trace; M = missing |   |
| date | precip\_in |
| 2016-01-01 | 0.00 |
| 2016-01-02 | 0.02 |
| 2016-01-03 | 0.20 |
| 2016-01-04 | 0.14 |
| 2016-01-05 | 0.00 |
| 2016-01-06 | 0.00 |
| 2016-01-07 | 0.00 |
| 2016-01-08 | 0.00 |
| 2016-01-09 | 0.00 |
| 2016-01-10 | 0.00 |
| 2016-01-11 | 0.00 |
| 2016-01-12 | 0.00 |
| 2016-01-13 | 0.00 |
| 2016-01-14 | 0.00 |
| 2016-01-15 | 0.00 |
| 2016-01-16 | 0.00 |
| 2016-01-17 | 0.00 |
| 2016-01-18 | 0.00 |
| 2016-01-19 | 0.00 |
| 2016-01-20 | 0.09 |
| 2016-01-21 | T |
| 2016-01-22 | 0.00 |
| 2016-01-23 | 0.05 |
| 2016-01-24 | 0.00 |
| 2016-01-25 | 0.00 |
| 2016-01-26 | 0.00 |
| 2016-01-27 | 0.00 |
| 2016-01-28 | 0.00 |
| 2016-01-29 | 0.00 |
| 2016-01-30 | 0.00 |
| 2016-01-31 | 0.00 |
| 2016-02-01 | 0.00 |
| 2016-02-02 | T |
| 2016-02-03 | 0.00 |
| 2016-02-04 | 0.00 |
| 2016-02-05 | 0.04 |
| 2016-02-06 | 0.08 |
| 2016-02-07 | 0.00 |
| 2016-02-08 | 0.00 |
| 2016-02-09 | 0.00 |
| 2016-02-10 | 0.00 |
| 2016-02-11 | 0.00 |
| 2016-02-12 | 0.00 |
| 2016-02-13 | 0.00 |
| 2016-02-14 | 0.00 |
| 2016-02-15 | 0.00 |
| 2016-02-16 | 0.00 |
| 2016-02-17 | 0.00 |
| 2016-02-18 | 0.00 |
| 2016-02-19 | 0.00 |
| 2016-02-20 | 0.00 |
| 2016-02-21 | 0.00 |
| 2016-02-22 | 0.00 |
| 2016-02-23 | 0.00 |
| 2016-02-24 | 0.00 |
| 2016-02-25 | 0.00 |
| 2016-02-26 | 0.00 |

… (3,596 more rows in the original file)
