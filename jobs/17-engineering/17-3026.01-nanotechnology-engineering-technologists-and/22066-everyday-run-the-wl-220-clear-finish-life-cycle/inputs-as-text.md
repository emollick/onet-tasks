# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bailey\_request\_2026-07-10.eml

[Open the file](inputs/Bailey_request_2026-07-10.eml) · email, 1 KB

```
From: Nancy Bailey <nbailey@pushawcedarhomes.com>
To: Sara Riley <sara@treatfallsfinishes.com>
Date: Fri, 10 Jul 2026 14:22:41 -0400
Subject: Footprint numbers for WL-220

Hi Sara,

We are quoting six cabins for a land trust up the river, all cedar siding, and
we have WL-220 down as the finish. The trust's building committee wants
environmental information on everything that goes on the outside. They are fine
with the cedar. The finish is where they have questions, mostly because the
label says "nano".

What they asked me:

1. What is the carbon footprint of finishing a square metre of siding and
   keeping it finished over the life of the cabin? They are using 30 years.
2. Which part of that is the biggest, and is there anything we or they can do
   about it?
3. How much of the nano zinc washes off, and where does it go? Two of the
   cabins are about 200 feet from the stream.
4. Would they be better off with your plain clear, without the zinc?

I have to turn the package in on Wednesday the 22nd. A short report I can
attach would be ideal. There is one engineer on the committee, the rest are
not technical.

Thanks,
Nancy

Nancy Bailey
Design and Purchasing
Pushaw Cedar Homes, Old Town, ME
```

## LCA-26-02\_goal\_and\_scope\_revB.docx

[Open the file](inputs/LCA-26-02_goal_and_scope_revB.docx) · Word document, 39 KB

Study LCA-26-02, revision B, 26 June 2026. Adaeze Foster, PhD, materials lead, Treat Falls Finishes LLC. Method follows ISO 14040 and 14044 at screening level.

#### 1. Goal

WL-220 is our waterborne acrylic clear for exterior cedar, with nano zinc oxide as the UV absorber. The study gives its environmental impact from raw materials to disposal, shows which stages drive it, and tracks where the nano-ZnO ends up. It will be used by us for product decisions and by builders who buy from us. It is not critically reviewed, so the report has to say so and it cannot support a public claim that WL-220 beats another product.

#### 2. Functional unit

One square metre of exterior eastern white cedar siding, kept clear-finished for 30 years. The base case is two coats at the start and one maintenance coat every 5 years. No coat goes on at year 30. The siding itself is outside the study.

#### 3. Stages

| **Stage**           | **What goes in it**                                                                                                                                 |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Raw materials     | Every material charged to DZ-40 and WL-220, including what went into the rejected batch and the losses.                                             |
| 2 Inbound transport | Materials and packaging, supplier to Bangor.                                                                                                        |
| 3 Manufacturing     | Batch electricity for both steps, building electricity and propane, wash water, waste paint and wash water hauled away.                             |
| 4 Packaging         | Making the pails, cans and cartons.                                                                                                                 |
| 5 Distribution      | Bangor to the job site, 190 miles by LTL truck, on gross weight (paint plus packaging).                                                             |
| 6 Application       | VOC to air, and 0.5 L of brush wash water per square metre per coat, drawn from the tap and put down a municipal sewer. Hand application, no power. |
| 7 Use               | Zinc washed off the siding by rain.                                                                                                                 |
| 8 End of life       | Dried paint left in cans, used packaging, and the film that leaves with the old siding.                                                             |

#### 4. Inventory rules

- Batch data are January to June 2026. Take total inputs over total good output for the period, so the reject and the losses are carried by the paint we shipped. Rework was charged once already and brings no new burden.

- DZ-40 is also used in WL-340. Work it out per kg of good dispersion and charge WL-220 for what it used. The lot from December 2025 can be taken as the same as the 2026 average.

- If a batch kWh reading is missing, use the mean of the other normal single-pass batches and mark it as filled in.

- Building electricity is the site bill less process equipment. Spread it, and the propane, over all finished product by kg. Use the full 12 months, since half a year would overload the winter heating.

- Waste paint is mass charged less good output, in each step. It is hauled for fuel blending or incineration. Treat wash water as 1 kg per litre.

- Coverage, density and solids come from the WL-220 data sheet.

- Of the paint bought, 90 % goes on the wall, 8 % stays in the can, dries and is landfilled, and 2 % is washed out of brushes to the sewer. The 2 % adds nothing to the sewer volume.

- All the coalescent and propylene glycol in the paint bought evaporates to air, whatever happens to the rest. Count it once, in stage 6. Do not add CO2 from its later breakdown.

- Used packaging goes to landfill with no recycling credit.

- At year 30 the film leaves with the siding: 70 % to C&D landfill, 30 % to C&D wood fuel, ash landfilled. For impacts take the film as the applied solids and ignore weathering loss.

- Cut-off is 1 % of product mass. Labels and pallets are out, and so is zinc leaching from landfill.

#### 5. Nano-ZnO release and fate

The runoff file holds two years of collections from test panels in our yard, vertical, facing south, coated with WL-220 (two coats) and set out 1 July 2024. Panels A, B and C are coated. Panel U is bare cedar and is the control. Each panel is 0.60 m by 1.20 m. Zinc was measured by ICP-MS at an outside lab, total after acid digestion and dissolved after 3 kDa ultrafiltration. The reporting limit is 2.0 µg/L.

- Work in mg Zn per square metre for each collection, then add up each exposure year. Net release is the mean of the coated panels less the control.

- Take a result below the reporting limit as half the limit. If a coated panel has no result for a collection, use the mean of the other two for that collection.

- Total less dissolved is the particulate part. It is the upper limit on what leaves as nanoparticles, because it also includes zinc bound up in bits of film.

- Each time the wall is coated, the next year counts at the year 1 rate. All other years count at the year 2 rate. The two starting coats are one event.

- Of the zinc washed off, 70 % goes to soil at the foot of the wall and 30 % to surface water through drains.

- Of the zinc sent to the sewer, 95 % goes to sludge, which is landfilled because Maine bans land spreading. The other 5 % goes to surface water.

- Give the whole zinc balance per functional unit, as g ZnO, from what is charged at the plant to final resting place. Inputs and outputs must close. ZnO is 80.34 % zinc.

#### 6. Impact categories

Global warming, acidification, eutrophication, smog and fossil energy from factor library v7, by stage. Freshwater ecotoxicity for direct zinc emissions only (runoff and sewer), on its own line.

#### 7. Cases to run

| **Case**       | **Product** | **Recoat interval**           | **Coats in 30 years** |
|----------------|-------------|-------------------------------|-----------------------|
| Base           | WL-220      | 5 years                       | 7                     |
| Sheltered wall | WL-220      | 6 years (years 6, 12, 18, 24) | 6                     |
| Hard exposure  | WL-220      | 4 years (years 4 to 28)       | 9                     |
| Plain clear    | WL-200      | 3 years (years 3 to 27)       | 11                    |

WL-200 is our plain clear without UV absorber. Model it as the WL-220 record with the DZ-40 swapped for the same weight of DI water. Yield, packaging, coverage and solids stay as they are. The 3 year interval is what our customers report. Run all four cases through every category.

#### 8. Report

Four to six pages: goal and scope in brief, inventory summary, results by stage with the main drivers, the ZnO balance with a figure, the four cases, data quality and limits, and conclusions. Biocide leaching has not been measured and should be named as a gap.

## LCIA\_factor\_library\_v7.xlsx

[Open the file](inputs/LCIA_factor_library_v7.xlsx) · Excel workbook, 10 KB

**Sheet: Factors**

| Treat Falls Finishes - house LCIA factor library, version 7 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Exported from the openLCA project 2 March 2026. Cradle-to-gate or per-service factors, TRACI 2.1 characterization. Maintained by Adaeze Foster. |   |   |   |   |   |   |   |   |   |   |
| ID | Group | Flow | Unit | Global warming, kg CO2e | Acidification, kg SO2e | Eutrophication, kg N e | Smog, kg O3e | Fossil energy, MJ | Data grade (1 best, 5 weakest) | Comment |
| M01 | Materials | Acrylic emulsion, 45-50 % solids | kg | 1.94 | 0.0074 | 0.0006 | 0.096 | 41.5 | 2 | Wet weight as delivered |
| M02 | Materials | Vinyl acetate-ethylene emulsion, 55 % solids | kg | 1.58 | 0.0059 | 0.0006 | 0.081 | 36.2 | 2 | Wet weight as delivered |
| M03 | Materials | Alkyd resin, long oil, 70 % in white spirit | kg | 2.37 | 0.0148 | 0.0051 | 0.162 | 48 | 3 |   |
| M04 | Materials | Zinc oxide, French process, pigment grade | kg | 2.86 | 0.0192 | 0.0023 | 0.171 | 38.7 | 2 | Not for nano grades |
| M05 | Materials | Zinc oxide, nano, precipitated and calcined, powder | kg | 5.42 | 0.0318 | 0.0043 | 0.294 | 69.5 | 3 | Built from supplier process data plus literature yields, 2024 |
| M06 | Materials | Titanium dioxide, rutile, chloride process | kg | 4.95 | 0.0247 | 0.0026 | 0.231 | 72.4 | 2 |   |
| M07 | Materials | Cerium oxide, nano, aqueous sol, 20 % | kg | 4.1 | 0.0288 | 0.0037 | 0.252 | 53.1 | 4 |   |
| M08 | Materials | Silica, colloidal, 30 % | kg | 0.88 | 0.0041 | 0.0005 | 0.047 | 11.9 | 3 |   |
| M09 | Materials | Polyacrylate dispersant, 40 % | kg | 1.36 | 0.0049 | 0.0005 | 0.066 | 27.8 | 3 | Wet weight |
| M10 | Materials | Ester alcohol coalescent | kg | 3.12 | 0.0096 | 0.0011 | 0.148 | 79 | 3 |   |
| M11 | Materials | Propylene glycol | kg | 4.21 | 0.0137 | 0.0019 | 0.197 | 83.6 | 2 |   |
| M12 | Materials | Light stabilizer (HALS) dispersion, 50 % | kg | 4.65 | 0.0171 | 0.0029 | 0.215 | 82 | 4 | Fine chemical proxy |
| M13 | Materials | Urethane thickener (HEUR), 20 % | kg | 1.18 | 0.004 | 0.0005 | 0.058 | 21.6 | 3 | Wet weight |
| M14 | Materials | Wax emulsion, 35 % | kg | 0.94 | 0.0034 | 0.0003 | 0.049 | 27.3 | 3 | Wet weight |
| M15 | Materials | Biocide blend, 30 % active | kg | 4.02 | 0.0183 | 0.0035 | 0.188 | 64 | 4 | Fine chemical proxy |
| M16 | Materials | Defoamer, mineral oil | kg | 1.47 | 0.0071 | 0.0006 | 0.089 | 55.2 | 3 |   |
| M17 | Materials | Deionized water, small skid, incl. reject | kg | 0.0011 | 0 | 0 | 0 | 0.0125 | 2 |   |
| M18 | Materials | Tap water | kg | 0.0004 | 0 | 0 | 0 | 0.0041 | 2 |   |
| E01 | Energy | Electricity, ISO New England mix, low voltage | kWh | 0.338 | 0.0005 | 0.0001 | 0.0078 | 4.85 | 2 | Includes upstream and line loss |
| E02 | Energy | Electricity, US average mix, low voltage | kWh | 0.441 | 0.0012 | 0.0001 | 0.0171 | 5.62 | 2 |   |
| E03 | Energy | Propane, burned in space heater or boiler | gal | 6.92 | 0.0131 | 0.0009 | 0.312 | 106 | 2 | Includes supply chain |
| E04 | Energy | Heating oil No. 2, burned in boiler | gal | 12.2 | 0.0299 | 0.0021 | 0.498 | 171 | 2 | Includes supply chain |
| T01 | Transport | Truck, full truckload, diesel | t-km | 0.0942 | 0.0004 | 0 | 0.0118 | 1.29 | 2 | Metric ton x km |
| T02 | Transport | Truck, LTL, diesel | t-km | 0.171 | 0.0008 | 0.0001 | 0.0216 | 2.34 | 2 | Metric ton x km |
| T03 | Transport | Rail, freight, diesel | t-km | 0.0226 | 0.0003 | 0 | 0.0089 | 0.31 | 2 | Metric ton x km |
| T04 | Transport | Ocean, container ship | t-km | 0.0113 | 0.0002 | 0 | 0.0051 | 0.152 | 2 | Metric ton x km, statute km |
| P01 | Packaging | HDPE pail, injection molded | kg | 2.97 | 0.0088 | 0.0006 | 0.129 | 88.2 | 2 |   |
| P02 | Packaging | Tinplate can, lined | kg | 2.71 | 0.0103 | 0.0012 | 0.138 | 30.4 | 2 |   |
| P03 | Packaging | Corrugated board | kg | 0.93 | 0.0044 | 0.0012 | 0.052 | 14.1 | 2 | Biogenic carbon not counted |
| P04 | Packaging | LDPE stretch film | kg | 2.69 | 0.0086 | 0.0006 | 0.121 | 80.1 | 2 |   |
| W01 | Waste | Waste liquid paint, hauled, fuel blended or incinerated | kg | 1.21 | 0.0012 | 0.0002 | 0.0183 | 2.65 | 3 | Wet weight, includes haul |
| W02 | Waste | Wash water, drummed, hauled, treated | kg | 0.043 | 0.0002 | 0.0001 | 0.0041 | 0.56 | 3 | Includes haul |
| W03 | Waste | Landfill, inert or dried coating solids | kg | 0.0214 | 0.0001 | 0 | 0.0034 | 0.295 | 2 |   |
| W04 | Waste | Landfill, plastic, metal or mixed packaging | kg | 0.0382 | 0.0001 | 0.0001 | 0.0037 | 0.31 | 2 |   |
| W05 | Waste | Coated wood burned as C&amp;D wood fuel, coating solids only | kg | 1.83 | 0.0027 | 0.0004 | 0.0395 | 0.41 | 4 | No energy credit |
| W06 | Waste | Municipal sewer and treatment | L | 0.0004 | 0 | 0 | 0 | 0.0049 | 2 | Per litre to the sewer |
| X01 | Direct to air | Ester alcohol coalescent, evaporated | kg | 0 | 0 | 0 | 0.81 | 0 | 2 | Smog from maximum incremental reactivity |
| X02 | Direct to air | Propylene glycol, evaporated | kg | 0 | 0 | 0 | 2.58 | 0 | 2 | Smog from maximum incremental reactivity |
| X03 | Direct to air | Mineral spirits, evaporated | kg | 0 | 0 | 0 | 1.27 | 0 | 3 |   |

**Sheet: Zn ecotoxicity**

| Freshwater ecotoxicity, direct zinc emissions only |   |   |   |   |
|---|---|---|---|---|
| ID | Emission | Unit | CTUe per kg Zn | Comment |
| Z01 | Zinc to fresh surface water | kg Zn | 38600 | USEtox interim factor for Zn(II) |
| Z02 | Zinc to natural soil | kg Zn | 19300 | USEtox interim factor for Zn(II) |
| - | Note |   |   | No factor exists for zinc in nano form. All released zinc is treated as Zn(II), which is the usual screening choice for ZnO because it dissolves. |
| - | Note |   |   | Background flows in the Factors tab carry no ecotoxicity value, so report zinc ecotoxicity on its own line and do not call it a life cycle total. |

## WL-220\_materials\_and\_packaging.xlsx

[Open the file](inputs/WL-220_materials_and_packaging.xlsx) · Excel workbook, 8 KB

**Sheet: Materials**

| WL-220 and DZ-40 purchased materials - where they come from |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Dana Peters, 6 July 2026. Miles are supplier plant to our dock. Where we buy through a distributor the first leg is included. Ocean miles are statute miles. |   |   |   |   |   |   |   |   |   |   |
| House code | What it is | Supplier | Ships from | Solids or active, % wt | Volatile organic, % wt | Truckload miles | LTL miles | Ocean miles | Pack in | Remarks |
| AE-47 | Acrylic copolymer emulsion | Carolina Dispersion Polymers | Gastonia, NC | 47 | 0 | 1080 | 0 | 0 | 275-gal tote | Totes go back, no pack waste |
| ZN-30 | Nano zinc oxide powder, precipitated, primary size about 30 nm | Elbmark Spezialoxide GmbH | Hamburg, Germany | 100 | 0 | 0 | 310 | 3920 | 20 kg bag | LTL miles are both ends together. Landed at Boston |
| PA-40 | Sodium polyacrylate dispersant, 40 % | Merrimack Chemical Supply | Lowell, MA | 40 | 0 | 0 | 690 | 0 | 55-gal drum |   |
| EA-12 | Ester alcohol coalescent | Merrimack Chemical Supply | Lowell, MA | 0 | 100 | 0 | 1290 | 0 | 55-gal drum | All of it flashes off as the film dries |
| PG | Propylene glycol, industrial | Merrimack Chemical Supply | Lowell, MA | 0 | 100 | 0 | 1940 | 0 | 55-gal drum | Counts as VOC |
| LS-50 | Hindered amine light stabilizer dispersion, 50 % | Norfold Additives | Newark, NJ | 50 | 0 | 0 | 475 | 0 | 5-gal pail |   |
| RU-20 | Urethane associative thickener (HEUR), 20 % | Norfold Additives | Newark, NJ | 20 | 0 | 0 | 475 | 0 | 55-gal drum | Butyl-free grade |
| WX-35 | Paraffin/PE wax emulsion, 35 % | Quaboag Emulsions | Palmer, MA | 35 | 0 | 0 | 330 | 0 | 55-gal drum |   |
| BC-30 | Dry-film fungicide and in-can preservative blend, 30 % active | Norfold Additives | Newark, NJ | 30 | 0 | 0 | 475 | 0 | 5-gal pail |   |
| DF-1 | Mineral oil defoamer | Merrimack Chemical Supply | Lowell, MA | 100 | 0 | 0 | 690 | 0 | 5-gal pail | Non-volatile |
| DI water | Bangor city water through our DI skid | City supply | - | 0 | 0 | 0 | 0 | 0 | - | Piped |

**Sheet: Packaging**

| WL-220 packaging |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Material | Weight each, kg | Used per | Supplier | Ships from | Truckload miles | LTL miles | Remarks |
| 5-gal pail with lid | HDPE, injection molded | 1.09 | each 5-gal pail | Wachusett Plastics | Leominster, MA | 0 | 255 | Wire bail weight included, count it all as HDPE |
| 1-gal can with lid | Tinplate, lined | 0.365 | each 1-gal can | Ohio Can &amp; Closure | Mansfield, OH | 0 | 905 |   |
| Carton, 4 x 1-gal | Corrugated | 0.31 | every 4 cans | Presumpscot Box | Westbrook, ME | 0 | 135 | Part cartons get topped up from the next batch |
| Label | Film | 0.004 | each container | Local printer | Brewer, ME | 0 | 3 | Below cut-off |
| Pallet | Hardwood, 48 x 40 | - | - | Reused | - | 0 | 0 | Comes back or gets reused, not counted |

## WL-220\_production\_Jan-Jun\_2026.xlsx

[Open the file](inputs/WL-220_production_Jan-Jun_2026.xlsx) · Excel workbook, 13 KB

**Sheet: Notes**

- Treat Falls Finishes LLC - Bangor, ME
- WL-220 production record summary, January to June 2026
- Pulled from the paper batch cards by Bryan Washington, checked by Dana Peters 8 July 2026
- DZ-40 tab: every nano-ZnO dispersion batch milled in the period. DZ-40 goes into WL-220 and into WL-340 spar finish.
- WL-220 tab: every WL-220 letdown batch started in the period, including the one we drummed.
- Site utilities tab: whole building, 12 months, all products.
- kWh on the DZ-40 tab is the bead mill plus its chiller. kWh on the WL-220 tab is the high-speed disperser, transfer pump and fill line.
- The batch sub-meters went in at New Year 2026, so there are no batch kWh before that. Lot DZ-25-19, used in January, was milled in December.
- Fill weights: 5-gal pail = 18.93 L = 19.68 kg net. 1-gal can = 3.785 L = 3.94 kg net. Filled kg is the count times these.
- Wash water is the tap water used to rinse the mill, tank and fill line after the batch. It is drummed and hauled, none goes to the floor drain.
- All weights are kg unless the Unit column says lb.

**Sheet: DZ-40**

| DZ-40 nano-ZnO dispersion, 40 % ZnO by weight, target D50 60 nm or less |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch | Date | Oper. | Unit | ZnO powder ZN-30 | DI water | Dispersant PA-40 | Good dispersion out | Mill + chiller kWh | Wash water L | D50 nm (DLS) | QC | Remarks |
| DZ-26-01 | 2026-01-13 | CR | kg | 26 | 35 | 3.9 | 62.7 | 123.3 | 45 | 52 | Pass |   |
| DZ-26-02 | 2026-01-29 | BW | kg | 26 | 35.2 | 3.9 | 61.9 | 130.2 | 48 | 50 | Pass |   |
| DZ-26-03 | 2026-02-17 | BW | lb | 57.3 | 77.4 | 8.6 | 136.9 | 136.9 | 42 | 49 | Pass | Platform scale out for calibration, weighed on the dock scale in lb. |
| DZ-26-04 | 2026-03-05 | BW | kg | 26.1 | 35.1 | 3.8 | 61.8 | 135.4 | 48 | 57 | Pass |   |
| DZ-26-05 | 2026-03-19 | CR | kg | 26 | 35.1 | 4 | 62.3 | 130.2 | 45 | 58 | Pass |   |
| DZ-26-06 | 2026-04-07 | CR | kg | 25.9 | 35 | 3.9 |   | 134.2 | 48 | 84 | Fail | D50 high, bead charge was low. Topped up beads, whole batch held for a second pass. |
| DZ-26-06R | 2026-04-08 | CR | kg |   |   |   | 62.1 | 71.5 | 45 | 55 | Pass | Second pass of DZ-26-06. No new material charged. |
| DZ-26-07 | 2026-04-23 | BW | kg | 25.9 | 35.1 | 4 | 61.5 | 119.7 | 42 | 53 | Pass |   |
| DZ-26-08 | 2026-05-07 | CR | kg | 26 | 35.2 | 3.9 | 62 |   | 40 | 51 | Pass | Sub-meter display dead, no reading. Normal single pass. |
| DZ-26-09 | 2026-05-28 | CR | kg | 26 | 35.2 | 3.9 | 62.1 | 139.7 | 48 | 58 | Pass |   |
| DZ-26-10 | 2026-06-11 | BW | kg | 26 | 35 | 3.9 | 62.7 | 131.2 | 45 | 49 | Pass | Last of lot ZN-30 / 5117. |

**Sheet: WL-220**

| WL-220 letdown batches. Weights in kg. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch | Date | Oper. | DZ-40 lot | Emulsion AE-47 | DI water | DZ-40 dispersion | Coalescent EA-12 | Propylene glycol | HALS disp. LS-50 | Rheology mod. RU-20 | Wax emulsion WX-35 | Biocide BC-30 | Defoamer DF-1 | Rework added | Total charge |
| WL-26-01 | 2026-01-08 | CR | DZ-25-19 | 254.9 | 96.3 | 20.9 | 10.45 | 8.4 | 4.25 | 6.32 | 15.24 | 2.09 | 1.31 |   | 420.2 |
| WL-26-02 | 2026-01-15 | BW | DZ-25-19 | 256.1 | 96.4 | 21.1 | 10.45 | 8.36 | 4.25 | 6.32 | 15.14 | 2.11 | 1.3 |   | 421.5 |
| WL-26-03 | 2026-01-22 | CR | DZ-26-01 | 254.5 | 95.6 | 21 | 10.5 | 8.33 | 4.26 | 6.31 | 15.04 | 2.09 | 1.3 |   | 418.9 |
| WL-26-04 | 2026-02-03 | CR | DZ-26-01 | 255.3 | 95.4 | 21 | 10.54 | 8.41 | 4.17 | 6.22 | 15.36 | 2.1 | 1.31 |   | 419.8 |
| WL-26-05 | 2026-02-10 | BW | DZ-26-02 | 254.8 | 95.4 | 20.9 | 10.45 | 8.46 | 4.19 | 6.34 | 15.27 | 2.1 | 1.29 |   | 419.2 |
| WL-26-06 | 2026-02-19 | BW | DZ-26-02 | 255.7 | 96.4 | 20.9 | 10.53 | 8.45 | 4.24 | 6.26 | 15.49 | 2.09 | 1.28 |   | 421.3 |
| WL-26-07 | 2026-02-26 | CR | DZ-26-03 | 255.3 | 95.6 | 21 | 10.46 | 8.46 | 4.19 | 6.27 | 15.18 | 2.11 | 1.3 |   | 419.9 |
| WL-26-08 | 2026-03-10 | CR | DZ-26-03 | 255.7 | 95.7 | 21 | 10.53 | 8.47 | 4.23 | 6.27 | 15.36 | 2.06 | 1.32 |   | 420.6 |
| WL-26-09 | 2026-03-17 | CR | DZ-26-04 | 255.2 | 96.3 | 20.9 | 10.46 | 8.36 | 4.2 | 6.33 | 15.16 | 2.11 | 1.32 |   | 420.3 |
| WL-26-10 | 2026-03-24 | CR | DZ-26-04 | 255.1 | 96.8 | 20.9 | 10.39 | 8.41 | 4.23 | 6.33 | 15.23 | 2.06 | 1.29 |   | 420.7 |
| WL-26-11 | 2026-03-31 | BW | DZ-26-05 | 255.1 | 96 | 21.1 | 10.53 | 8.35 | 4.13 | 6.29 | 15.28 | 2.08 | 1.31 |   | 420.2 |
| WL-26-12 | 2026-04-09 | CR | DZ-26-05 | 254 | 96.4 | 21.1 | 10.42 | 8.45 | 4.15 | 6.22 | 15.2 | 2.13 | 1.31 |   | 419.4 |
| WL-26-13 | 2026-04-14 | CR | DZ-26-06R | 254 | 96.5 | 21 | 10.31 | 8.41 | 4.15 | 6.31 | 15.11 | 2.1 | 1.33 |   | 419.2 |
| WL-26-14 | 2026-04-16 | BW | DZ-26-06R | 230.8 | 87.7 | 19.1 | 9.7 | 7.67 | 3.77 | 5.72 | 13.9 | 1.89 | 1.19 | 38 | 419.4 |
| WL-26-15 | 2026-04-28 | CR | DZ-26-07 | 255.4 | 96.2 | 20.9 | 10.48 | 8.47 | 4.16 | 6.23 | 15.27 | 2.09 | 1.27 |   | 420.5 |
| WL-26-16 | 2026-05-05 | CR | DZ-26-07 | 254.7 | 95.3 | 20.9 | 10.45 | 8.42 | 4.22 | 6.29 | 15.23 | 2.1 | 1.3 |   | 418.9 |
| WL-26-17 | 2026-05-12 | CR | DZ-26-08 | 254.8 | 96.1 | 21 | 10.6 | 8.45 | 4.23 | 6.26 | 15.2 | 2.14 | 1.3 |   | 420.1 |
| WL-26-18 | 2026-05-19 | BW | DZ-26-08 | 255.5 | 96.1 | 21.1 | 10.51 | 8.41 | 4.14 | 6.35 | 15.25 | 2.1 | 1.34 |   | 420.8 |
| WL-26-19 | 2026-05-26 | CR | DZ-26-09 | 254.2 | 96.7 | 21 | 10.46 | 8.36 | 4.15 | 6.27 | 15.16 | 2.09 | 1.28 |   | 419.7 |
| WL-26-20 | 2026-06-04 | CR | DZ-26-09 | 254.8 | 94.7 | 21.1 | 10.5 | 8.35 | 4.28 | 6.28 | 15.15 | 2.11 | 1.31 |   | 418.6 |
| WL-26-21 | 2026-06-16 | CR | DZ-26-10 | 254.6 | 95.6 | 20.9 | 10.46 | 8.43 | 4.2 | 6.27 | 15.23 | 2.1 | 1.3 |   | 419.1 |
| WL-26-22 | 2026-06-25 | CR | DZ-26-10 | 254.5 | 96 | 21 | 10.51 | 8.32 | 4.16 | 6.29 | 15.16 | 2.08 | 1.3 |   | 419.3 |

… (more columns in the original file)

**Sheet: Site utilities**

| Whole building, all products. Electric and propane from the bills, process kWh from the sub-meter panel. |   |   |   |   |   |
|---|---|---|---|---|---|
| Month | Site electric kWh | Of which process equipment kWh (all products) | Propane gal | Finished product filled, all products, kg | Remarks |
| 2025-07-01 | 4610 | 833 | 38 | 5480 | Process kWh July to December 2025 read at the panel, not by batch. |
| 2025-08-01 | 4580 | 753 | 35 | 5120 |   |
| 2025-09-01 | 4120 | 714 | 74 | 4830 |   |
| 2025-10-01 | 3960 | 617 | 212 | 4210 |   |
| 2025-11-01 | 4050 | 503 | 371 | 3390 |   |
| 2025-12-01 | 4320 | 412 | 548 | 2760 | Shut 24 Dec to 1 Jan. |
| 2026-01-01 | 4480 | 592 | 624 | 3240 |   |
| 2026-02-01 | 4230 | 514 | 561 | 3610 |   |
| 2026-03-01 | 4190 | 715 | 438 | 4380 |   |
| 2026-04-01 | 3980 | 810 | 256 | 4910 |   |
| 2026-05-01 | 4020 | 811 | 108 | 5560 | Process kWh from the panel total, which kept running when the mill display failed. |
| 2026-06-01 | 4390 | 689 | 46 | 5830 |   |

## WL-220\_technical\_data\_sheet.pdf

[Open the file](inputs/WL-220_technical_data_sheet.pdf) · PDF, 4 KB

```
WL-220 UV Clear
Waterborne clear finish for exterior cedar and pine. Technical data sheet, issue 5, March 2026
Description
A clear acrylic finish that keeps the natural color of new cedar. Nano zinc oxide in the film absorbs ultraviolet light
without clouding the finish. Low odor, water clean-up. For siding, trim, log walls and covered decks. Not for floors or for
use below the waterline.
Typical properties
Property
Value
Density at 25 °C
1.04 kg/L (8.68 lb/gal)
Solids by weight
33 %
VOC, less water
below 150 g/L
Viscosity
78 to 84 KU
pH
8.4 to 8.9
Gloss at 60°
18 to 25
Minimum film-forming temperature
5 °C (41 °F)
Pack sizes
1 US gal can (3.785 L), 5 US gal pail (18.93 L)
Shelf life
24 months unopened. Keep from freezing.
Coverage on smooth or planed cedar, per coat
Coat
m² per litre
ft² per US gal
First coat, bare wood
7.5
305
Second coat and every maintenance coat
11.0
448
Figures are for paint that reaches the wall. Allow extra for brush loss and what stays in the can. Rough-sawn boards
take about a third more.
Application
Wood moisture below 16 %. Surface clean, dry and free of mill glaze. Stir well, do not shake. Brush or pad, working
with the grain. Air and wood between 7 and 32 °C (45 to 90 °F), with no rain due for 12 hours. Touch dry in 1 hour,
second coat after 4 hours.
Maintenance
Two coats on new wood. Wash the wall and put on one maintenance coat every 5 years. South and west walls in full
sun may need it at 4 years. North walls and walls under a deep eave can go 6.
Clean-up and disposal
Clean brushes with water into a drain that leads to a municipal sewer. Do not rinse brushes outdoors or into a storm
drain. Let paint left in the can dry out, then put it in the trash.
Safety
May cause skin sensitization from the preservative. Wear gloves. Sanding old film makes dust that contains zinc oxide:
wear a P100 or N95 respirator and collect the dust. See the safety data sheet.
Treat Falls Finishes LLC, Bangor, ME 04401. Values are typical, not a specification.
```

## runoff\_zinc\_panels\_2024-2026.csv

[Open the file](inputs/runoff_zinc_panels_2024-2026.csv) · CSV table, 4 KB

| lab\_id | collected | exposure\_year | panel | runoff\_L | Zn\_total\_ug\_per\_L | Zn\_dissolved\_ug\_per\_L | note |
|---|---|---|---|---|---|---|---|
| KV4411 | 2024-07-31 | 1 | A | 6.79 | 1041 | 669 |   |
| KV4412 | 2024-07-31 | 1 | B | 6.57 | 888 | 548 |   |
| KV4413 | 2024-07-31 | 1 | C | 6.88 | 1023 | 641 |   |
| KV4414 | 2024-07-31 | 1 | U | 6.84 | 5.6 | 3.7 |   |
| KV4446 | 2024-08-30 | 1 | A | 6.05 | 885 | 579 |   |
| KV4447 | 2024-08-30 | 1 | B | 5.66 | 837 | 509 |   |
| KV4448 | 2024-08-30 | 1 | C | 5.86 | 812 | 525 |   |
| KV4449 | 2024-08-30 | 1 | U | 5.92 | 6.7 | 5.1 |   |
| KV4459 | 2024-09-30 | 1 | A | 7.64 | 697 | 452 |   |
| KV4460 | 2024-09-30 | 1 | B | 7.36 | 613 | 378 |   |
| KV4461 | 2024-09-30 | 1 | C | 7.74 | 748 | 488 |   |
| KV4462 | 2024-09-30 | 1 | U | 7.47 | 5.7 | 4.6 |   |
| KV4491 | 2024-10-31 | 1 | A | 10.7 | 641 | 402 |   |
| KV4492 | 2024-10-31 | 1 | B | 9.92 | 609 | 369 |   |
| KV4493 | 2024-10-31 | 1 | C | 10.47 | 607 | 384 |   |
| KV4494 | 2024-10-31 | 1 | U | 10.67 | 4.1 | 2.7 |   |
| KV4520 | 2024-11-27 | 1 | A | 9.98 | 576 | 339 |   |
| KV4521 | 2024-11-27 | 1 | B | 9.17 | 499 | 300 |   |
| KV4522 | 2024-11-27 | 1 | C | 9.55 | 569 | 339 |   |
| KV4523 | 2024-11-27 | 1 | U | 9.7 | 8.8 | 7.1 |   |
| KV4556 | 2024-12-20 | 1 | A | 6.35 | 511 | 325 |   |
| KV4557 | 2024-12-20 | 1 | B | 6.12 | 409 | 239 |   |
| KV4558 | 2024-12-20 | 1 | C | 6.54 | 489 | 293 |   |
| KV4559 | 2024-12-20 | 1 | U | 6.5 | 6.9 | 4.9 |   |
| KV4587 | 2025-02-28 | 1 | A | 6.11 | 490 | 292 | Jan-Feb composite, thawed indoors |
| KV4588 | 2025-02-28 | 1 | B | 5.77 | 417 | 252 | Jan-Feb composite, thawed indoors |
| KV4589 | 2025-02-28 | 1 | C | 6.03 | 446 | 263 | Jan-Feb composite, thawed indoors |
| KV4590 | 2025-02-28 | 1 | U | 6.06 | 3.4 | 2.2 | Jan-Feb composite, thawed indoors |
| KV4608 | 2025-03-31 | 1 | A | 7.49 | 397 | 261 |   |
| KV4609 | 2025-03-31 | 1 | B | 7.46 | 423 | 262 |   |
| KV4610 | 2025-03-31 | 1 | C | 7.48 | 472 | 300 |   |
| KV4611 | 2025-03-31 | 1 | U | 7.53 | 4.7 | 3.7 |   |
| KV4645 | 2025-04-30 | 1 | A | 8.45 | 422 | 259 |   |
| KV4646 | 2025-04-30 | 1 | B | 7.96 | 387 | 229 |   |
| KV4647 | 2025-04-30 | 1 | C | 8.43 | 390 | 247 | Pollen in carboy, acidified and digested as usual |
| KV4648 | 2025-04-30 | 1 | U | 8.23 | 4.0 | 2.9 |   |
| KV4677 | 2025-05-30 | 1 | A | 7.41 | 392 | 235 |   |
| KV4678 | 2025-05-30 | 1 | B | 6.71 | 370 | 238 |   |
| KV4679 | 2025-05-30 | 1 | C | 7.31 | 372 | 248 |   |
| KV4680 | 2025-05-30 | 1 | U | 7.15 | 5.9 | 4.4 |   |
| KV4696 | 2025-06-30 | 1 | A | 8.27 | 417 | 249 |   |
| KV4697 | 2025-06-30 | 1 | B | 7.6 | 331 | 198 |   |
| KV4698 | 2025-06-30 | 1 | C | 7.74 | 358 | 223 |   |
| KV4699 | 2025-06-30 | 1 | U | 8.06 | &lt;2.0 | &lt;2.0 |   |
| KV4718 | 2025-07-31 | 2 | A | 6.71 | 290 | 204 |   |
| KV4719 | 2025-07-31 | 2 | B | 6.53 | 257 | 178 |   |
| KV4720 | 2025-07-31 | 2 | C | 6.95 | 250 | 165 |   |
| KV4721 | 2025-07-31 | 2 | U | 6.53 | 8.4 | 5.8 |   |
| KV4745 | 2025-08-29 | 2 | A | 5.8 | 268 | 180 |   |
| KV4746 | 2025-08-29 | 2 | B | 5.5 | 230 | 160 |   |
| KV4747 | 2025-08-29 | 2 | C | 5.52 | 241 | 154 |   |
| KV4748 | 2025-08-29 | 2 | U | 5.56 | 5.0 | 4.1 |   |
| KV4752 | 2025-09-30 | 2 | A | 9.61 | 236 | 165 |   |
| KV4753 | 2025-09-30 | 2 | B | 9.03 | 233 | 150 |   |
| KV4754 | 2025-09-30 | 2 | C | 9.44 | 245 | 167 |   |
| KV4755 | 2025-09-30 | 2 | U | 9.23 | 6.0 | 4.5 |   |
| KV4796 | 2025-10-31 | 2 | A | 9.88 | 218 | 157 |   |
| KV4797 | 2025-10-31 | 2 | B | 9.34 |   |   | Bottle cracked in transit, not analyzed |
| KV4798 | 2025-10-31 | 2 | C | 9.6 | 224 | 150 |   |

… (29 more rows in the original file)
