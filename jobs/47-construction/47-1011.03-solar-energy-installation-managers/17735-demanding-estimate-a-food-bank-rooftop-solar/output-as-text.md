# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2604\_Food\_Share\_memo.docx

[Open the file](output/2604_Food_Share_memo.docx) · Word document, 39 KB

**MEMO**

**To:** Lorraine Scott, VP Operations  
**From:** Jerry Mendoza, Solar Installation Manager  
**Date:** Friday, February 20, 2026  
**Subject:** Food Share takeoff, job 2604

We can build all 486 modules between March 23 and April 17 and give Pedro back on time. That depends on four things we do not have yet: a ship date for the modules, two more journeyman electricians, the engineer's yes on roof attachments, and a Sunday shutdown on April 12 with the freezer on a rented generator. **Please call Julie today. She is out February 23 to 27.**

##### The big numbers

[TABLE]

##### How I got them

**Racking** is counted from the CAD file, base by base. Ballast is from the Cordova guide at Exposure C, which is what the drawings call for. **Wire** is measured string by string. **Hours** are our own rates from the five ballasted jobs. I left out the shingle houses, the canopy and the synagogue, and left the Byberry job out of hoisting and ballast because it had no crane. **Weather:** our two March to April jobs lost about one day in five, so I allow 4 lost days out of 19. Roofing still fits with 6 lost days, electrical with 5.

##### Calls I made

- **The long-lead module, HS-580N-140L.** The drawings say only HS-580N. The stock version has 1 ft leads, which cannot reach the next module when they lie sideways. The 140L is made to order in full pallets, and we have no lead time. I picked the silver frame (-S). Black works too if it ships sooner, or if the contract asks for it.

- **Attachments, not fewer modules.** With full ballast, C, E and F are over the engineer's limits. Ten deck anchors in C and 13 joist kits on the annex bring them under. The annex deck cannot hold a deck anchor, so it has to be joist kits. Taking modules off would need a new check from the engineer and cuts toward the 250 kW grant minimum.

- **Little room on weight.** C ends at 4.92 psf against 4.95, and F at 3.77 against 3.80. In C, blocks that weigh a third of a pound more than 34 lb use up the room. We weigh ten from the first truck, and I have spare anchors on order.

- **Smaller lifts.** A full block pallet is 3,105 lb. The roof takes 2,750 on the warehouse and 1,000 on the annex. Blocks go up 75 and 25 at a time, annex modules 12 at a time. The 40 ton crane cannot set those loads in much of the warehouse, the 60 ton can everywhere. It takes five days because loads need empty landing zones and the yard is ours only Mondays and Fridays.

- **A generator for the freezer.** Our past tie-ins had power off 5 to 7 hours. Julie's limit is 2. The freezer runs on about 103 kVA and needs far more for a few seconds when a compressor starts, so I sized it at 200 kW (250 kVA). Our own generators cannot run it.

- **Guardrail all the way around.** We work within 6 ft of the edges, the parapet is 14 in, and the step down to the annex is a 10 ft drop.

##### What has to be settled before we commit

| **Who**                | **What**                                                                                                                                                                                                   | **By**                         |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| Julie Tidwell          | **Sunday April 12 shutdown**, 8 hours, freezer on our generator. April 5 is Easter. Her refrigeration contractor on site. Where the freezer panel is and where the generator can stand.                    | Today, or March 2              |
| Julie Tidwell          | Nobody under the landing zones on crane days: March 23, 27, 30, April 6 and 17. Packing line covered or stopped while we drill above it. A spare yard morning April 14 to 16 if wind stops the last crane. | March 9                        |
| PECO                   | Approval to connect, a crew for April 12, and the fault current at the switchboard. Layla cannot buy the panel, disconnect or fuses without that last one.                                                 | Ask by Feb 27                  |
| Penn Treaty            | Yes in principle to the 23 attachments, and how fast he can confirm positions once Cordova's sealed report is in. **We cannot drill, or finish C, E and F, without it.**                                   | March 2. Positions by March 30 |
| Halvard, through Layla | Ship date for the 140L, at the dock by March 26. If it is later, the plan moves.                                                                                                                           | Before we order, next week     |
| Samir                  | Two journeymen, March 23 to April 17. They take about two weeks to line up.                                                                                                                                | Call by March 2                |
| Roof membrane makers   | Written approval and flashing details, so both warranties stand. Pedro will ask.                                                                                                                           | March 6                        |
| You                    | Frame color in the contract, if it says. Your OK for Charles and the electricians to work that Sunday and take a weekday off instead.                                                                      | Before we order                |

Blocks and attachment positions can change when Cordova's sealed report comes, so the block order waits for it. The workbook marks each item buy now, confirm or hold. Smaller questions and all assumptions are on its Open items sheet.

## 2604\_Food\_Share\_takeoff.xlsx

[Open the file](output/2604_Food_Share_takeoff.xlsx) · Excel workbook, 599 KB

**Sheet: Summary**

| Job 2604, Lower Northeast Food Share: takeoff summary |   |   |   |
|---|---|---|---|
| Every figure here is linked to the sheet named beside it. Blue figures in the workbook are typed inputs, black figures are formulas. |   |   |   |
|   | Figure | Unit | Where it comes from, and why |
| The array |   |   |   |
| Modules | 486 | each | Racking count. CAD, string map and drawings agree |
| Array size | 281.88 | kW DC | Grant needs 250 or more. No module is taken off |
| Module order | 16 | pallets | 16 x 31 = 496. Halvard HS-580N-140L-S, the long-lead code |
| Bases | 675 | each | Racking count, every grid point with a module corner |
| Blocks by the guide, no attachments | 1747 | each | Too heavy in C, E and F |
| Attached bases: LA-1 in C / JK-2 in E and F | 10 / 13 | bases | Weight check |
| Blocks to set | 1570 | each | Bases and Roof map |
| Blocks to order | 1620 | each | 18 pallets of 90, re-stacked for the roof limits |
| Roof weight, psf |   |   |   |
| Sub-array C: full ballast / with attachments / allowed | 5.49 / 4.92 / 4.95 | psf | Weight check |
| Sub-array E: full ballast / with attachments / allowed | 4.81 / 3.70 / 3.80 | psf | Weight check |
| Sub-array F: full ballast / with attachments / allowed | 4.81 / 3.77 / 3.80 | psf | Weight check |
| Sub-arrays A, B, D: highest / allowed | 5.44 / 5.75 | psf | Full ballast is fine here |
| Electrical |   |   |   |
| PV Wire, 10 AWG | 6500 | ft ordered | DC wire. 54 home run wires and 37 jumpers |
| MC4-Evo2 pairs / H4 pairs | 64 / 27 | net | Two makes. Modules are MC4-Evo2, inverters are H4 |
| Conduit | 1314 | ft net | E-2, with both conduits of C-7 and C-8 |
| Equipment |   |   |   |
| Crane, 60 ton BR-60 | 5 | days | March 23, 27, 30, April 6 and 17 |
| Crane lifts | 97 | lifts | Crane |
| Guardrail to rent, 10 ft sections | 65 | sections | 95 needed, we own 30 |
| Skylight screens to find | 5 | each | Eight skylights, we own three |
| Generator for the freezer | 250 | kVA | 200 kW, 480 V. Running load 103 kVA, worst start about 319 kVA |
| People |   |   |   |
| Roofing hours | 708 | hours | People |
| Electrical hours | 645 | hours | People |
| All craft hours | 1353 | hours | Foreman not included |
| Journeymen to find | 2 | people | March 23 to April 17 |
| Roofing capacity used | 0.8429 | of 15 dry days | Seven people we already have |
| Electrical capacity used, ours only / with two hires | 141% / 91% | of dry days | Plus indoor work on wet days |
| Sheets |   |   |   |
| Materials, Equipment, People |   |   | The takeoff. Layla and Samir work from these |
| Crane, Freezer power |   |   | Sizing for the two large rentals |
| Open items |   |   | Questions, assumptions, exclusions |
| Inputs to Hour rates (blue tabs) |   |   | The working |
| Job records, Modules (gray tabs) |   |   | Source data |

**Sheet: Materials**

| Materials to order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Layla: buy from columns D, J and L. Net is what the drawings count. Order is net plus waste or spares, rounded up to whole packs. No prices. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Item | Unit | Exact product to order | Net qty | Added for waste or spares | Added, % | Needed | Pack size | Packs to order | Pack | Order qty | Left over | How the net is counted | Why this product, or what to watch | Buy |
| A. Modules and racking |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Solar modules | each | Halvard HS-580N-140L-S. 580 W, 1,400 mm leads both ends, silver frame. NOT a 30P code. | 486 | 5 | 0.0103 | 491 | 31 | 16 | pallet of 31 | 496 | 10 | Racking count | Stock 30P code has 300 mm leads. In landscape the junction boxes are 7.52 ft apart and two 300 mm leads reach 1.97 ft. Comes to order in full pallets only: get the ship date first. Drawings give no frame color; silver is our pick, all one color. | Confirm color, then buy |
| 2 | Base with ballast tray | each | Cordova FL-B | 675 | 14 | 0.0207 | 689 | 96 | 8 | pallet of 96 | 768 | 93 | Racking count, row 6 | Seven pallets is 672, three short of net. Ask Cordova for seven pallets plus a part pallet. | Buy now |
| 3 | Wind deflector | each | Cordova FL-D | 486 | 10 | 0.0206 | 496 | 100 | 5 | pallet of 100 | 500 | 14 | One per module |   | Buy now |
| 4 | Mid clamp | each | Cordova FL-MC | 786 | 24 | 0.0305 | 810 | 100 | 9 | box of 100 | 900 | 114 | Two per joint |   | Buy now |
| 5 | End clamp | each | Cordova FL-EC | 372 | 12 | 0.0323 | 384 | 100 | 4 | box of 100 | 400 | 28 | Two at each end of 93 runs | Skylights and units break the rows, so there are many more ends than there are rows. | Buy now |
| 6 | Wire clip | each | Cordova FL-WC | 2430 | 122 | 0.0502 | 2552 | 250 | 11 | bag of 250 | 2750 | 320 | Five per module |   | Buy now |
| 7 | Ground lug | each | Cordova FL-GL | 8 | 2 | 0.25 | 10 | 1 | 10 | each | 10 | 2 | One per 100 modules or part, each sub-array |   | Buy now |
| 8 | Slip sheet, TPO, 20 x 30 in | each | Cordova FL-SS, TPO | 548 | 17 | 0.031 | 565 | 50 | 12 | bundle of 50 | 600 | 52 | One per warehouse base | Must match the roof. Spares, cut in half, go under conduit and wireway supports. | Buy now |
| 9 | Slip sheet, EPDM, 20 x 30 in | each | Cordova FL-SS, EPDM | 127 | 4 | 0.0315 | 131 | 50 | 3 | bundle of 50 | 150 | 23 | One per annex base | Annex only. Do not mix with TPO. | Buy now |
| 10 | Deck standoff | each | Cordova LA-1 | 10 | 2 | 0.2 | 12 | 10 | 2 | box of 10 | 20 | 10 | Weight check: 10 bases in C | Deck screws and standoff length must suit 5.2 in of insulation and 22 ga deck. Second box covers added positions in the sealed report. | Confirm length, then buy |
| 11 | Joist kit | each | Cordova JK-2 (two LA-1 and 66 in strut, complete) | 13 | 2 | 0.1538 | 15 | 1 | 15 | single | 15 | 2 | Weight check: 8 in E, 5 in F | LA-1 alone is not allowed on the annex deck. Length must suit 5.2 in insulation plus 2 in plank down to the joist top chord. | Confirm length, then buy |
| 12 | Ballast block | each | Solid concrete block, 4 x 8 x 16 in nominal, 34 lb | 1570 | 48 | 0.0306 | 1618 | 90 | 18 | pallet of 90 | 1620 | 50 | Bases sheet, after attachments | Full pallet is 3,105 lb and cannot land on either roof. Ask the supplier for 75-block and 25-block pallets. Ask for the real block weight. | Hold release for sealed report |
| B. Roofing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | Flashing for LA-1, white TPO | each | Standoff flashing and 60 mil white TPO target patch, from the warehouse membrane maker | 10 | 2 | 0.2 | 12 | 1 | 12 | each | 12 | 2 | One per LA-1 | Maker is not named in the survey. Must be the same maker to keep the warranty to 2039. | Hold for maker's detail |
| 14 | Flashing for JK-2, black EPDM | each | Standoff flashing and 60 mil black EPDM target patch, from the annex membrane maker | 26 | 4 | 0.1538 | 30 | 1 | 30 | each | 30 | 4 | Two per JK-2 | Each kit makes two holes. Warranty to 2036. | Hold for maker's detail |
| 15 | Vapor retarder seal, annex | each | Closed-cell foam and vapor retarder sealant, per hole | 26 | 4 | 0.1538 | 30 | 1 | 30 | each | 30 | 4 | One per annex hole | Freezer is at 0 F. Each hole is sealed at the vapor retarder as well as at the membrane. | Hold for maker's detail |
| 16 | TPO cleaner, primer, cut-edge sealant | set | From the warehouse membrane maker | 1 | 0 | 0 | 1 | 1 | 1 | set | 1 | 0 | Ten flashings |   | Hold for maker's detail |
| 17 | EPDM primer, splice tape, lap sealant, water block | set | From the annex membrane maker | 1 | 0 | 0 | 1 | 1 | 1 | set | 1 | 0 | 26 flashings |   | Hold for maker's detail |
| C. DC electrical |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | PV Wire, red | ft | 10 AWG copper PV Wire, 2 kV, red, 500 ft reel | 2316 | 272 | 0.1174 | 2588 | 500 | 6 | 500 ft reel | 3000 | 684 | DC wire, positive home runs | Reel cutting plan on DC wire shows six reels cover it without a splice. | Buy now |
| 19 | PV Wire, black | ft | 10 AWG copper PV Wire, 2 kV, black, 500 ft reel | 3151 | 266 | 0.0844 | 3417 | 500 | 7 | 500 ft reel | 3500 | 349 | Negative home runs plus 37 jumpers | Added covers the 5 ft inverter tails and 5% waste. | Buy now |
| 20 | MC4 plug (male), field fit | each | Staubli MC4-Evo2, genuine, plug, for 10 AWG PV Wire | 64 | 10 | 0.1562 | 74 | 1 | 74 | each | 74 | 10 | One per string and one per jumper | Same make and type as the module connector. Nothing that is only "MC4 compatible". | Buy now |
| 21 | MC4 socket (female), field fit | each | Staubli MC4-Evo2, genuine, socket, for 10 AWG PV Wire | 64 | 10 | 0.1562 | 74 | 1 | 74 | each | 74 | 10 | One per string and one per jumper | Same make and type as the module connector. | Buy now |
| 22 | H4 plug (male), field fit | each | Amphenol H4, genuine, plug, for 10 AWG PV Wire | 27 | 5 | 0.1852 | 32 | 1 | 32 | each | 32 | 5 | One per string at the inverter | Inverter inputs are Amphenol H4 and the carton has no mating plugs. MC4 must not be plugged into H4. | Buy now |
| 23 | H4 socket (female), field fit | each | Amphenol H4, genuine, socket, for 10 AWG PV Wire | 27 | 5 | 0.1852 | 32 | 1 | 32 | each | 32 | 5 | One per string at the inverter | As above. Crimp with the H4 tool only. | Buy now |
| 24 | Array ground wire | ft | 6 AWG bare copper, 500 ft reel | 270 | 46 | 0.1704 | 316 | 500 | 1 | 500 ft reel | 500 | 230 | DC wire, eight lugs | Rest of the reel bonds the wireway sections and the rack. | Buy now |
| 25 | DC wireway, 10 ft | section | 4 x 4 in NEMA 3R galvanized wireway, 10 ft, screw cover | 23 | 1 | 0.0435 | 24 | 1 | 24 | 10 ft section | 24 | 1 | DC wire: 215 ft | Size is not on the drawings. | Hold for Tinicum size |
| 26 | Wireway fittings | set | Couplings 22, end plates 4, 90 degree elbow 1, for the wireway above | 1 | 0 | 0 | 1 | 1 | 1 | set | 1 | 0 | Counted from the two routes on PV-1 | Two wireways, one turn. | Hold for Tinicum size |
| 27 | Wireway entry bushings | each | Bushed opening or cord grip for PV Wire | 34 | 4 | 0.1176 | 38 | 1 | 38 | each | 38 | 4 | One at each row where strings enter (34 rows) |   | Hold for Tinicum size |
| 28 | Wireway roof support | each | Listed rubber-base strut support, 10 in | 48 | 2 | 0.0417 | 50 | 1 | 50 | each | 50 | 2 | DC wire, 5 ft or less | Straddle the walk pads at the two crossings. | Hold for Tinicum size |
| D. Inverters and AC electrical |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 | Inverter | each | Brightwell BX-50K-480, 50 kWac, 480 V 3-phase | 5 | 0 | 0 | 5 | 1 | 5 | each | 5 | 0 | E-1 |   | Buy now |
| 30 | Inverter rack | each | IR-4 ballasted strut rack for four inverters | 1 | 0 | 0 | 1 | 1 | 1 | each | 1 | 0 | E-1 |   | Buy now |
| 31 | Pavers for IR-4 | each | Paver to the IR-4 maker's size and weight | 12 | 0 | 0 | 12 | 1 | 12 | each | 12 | 0 | E-1 | Ask whether they come with the rack. Do not swap in ballast blocks: the engineer checked this weight. | Confirm who supplies |
| 32 | Mounting frame for INV-5 | set | Galvanized strut frame, fixed to the step wall above the base flashing, for 167 lb | 1 | 0 | 0 | 1 | 1 | 1 | set | 1 | 0 | One inverter on the annex | No mount is shown on the drawings. Our assumption. | Hold for Tinicum detail |
| 33 | Gateway GW-1 | each | Brightwell gateway for BX series | 1 | 0 | 0 | 1 | 1 | 1 | each | 1 | 0 | E-1 | Needs a power outlet and network port in the electrical room. | Buy now |
| 34 | EMT 1-1/4 in | ft | 1-1/4 in steel EMT, 10 ft | 915 | 73 | 0.0798 | 988 | 10 | 99 | 10 ft stick | 990 | 75 | C-1 to C-5 |   | Buy now |
| 35 | EMT 3/4 in | ft | 3/4 in steel EMT, 10 ft | 323 | 32 | 0.0991 | 355 | 10 | 36 | 10 ft stick | 360 | 37 | C-6 |   | Buy now |
| 36 | EMT 2 in | ft | 2 in steel EMT, 10 ft | 76 | 11 | 0.1447 | 87 | 10 | 9 | 10 ft stick | 90 | 14 | C-7, C-8 |   | Buy now |
| 37 | EMT coupling, 1-1/4 in | each | 1-1/4 in EMT compression coupling, steel, raintight | 92 | 10 | 0.1087 | 102 | 1 | 102 | each | 102 | 10 | One per 10 ft |   | Buy now |
| 38 | EMT coupling, 3/4 in | each | 3/4 in EMT compression coupling, steel, raintight | 33 | 4 | 0.1212 | 37 | 1 | 37 | each | 37 | 4 | One per 10 ft |   | Buy now |
| 39 | EMT coupling, 2 in | each | 2 in EMT compression coupling, steel, raintight | 8 | 1 | 0.125 | 9 | 1 | 9 | each | 9 | 1 | One per 10 ft |   | Buy now |
| 40 | EMT connector, 1-1/4 in | each | 1-1/4 in EMT compression connector, steel, raintight, insulated throat | 20 | 2 | 0.1 | 22 | 1 | 22 | each | 22 | 2 | Both ends of each run and the pull box |   | Buy now |
| 41 | EMT connector, 3/4 in | each | 3/4 in EMT compression connector, steel, raintight, insulated throat | 4 | 2 | 0.5 | 6 | 1 | 6 | each | 6 | 2 | Both ends of each run and the pull box |   | Buy now |
| 42 | EMT connector, 2 in | each | 2 in EMT compression connector, steel, raintight, insulated throat | 8 | 2 | 0.25 | 10 | 1 | 10 | each | 10 | 2 | Both ends of each run and the pull box |   | Buy now |
| 43 | EMT 90, 2 in | each | 2 in EMT factory elbow | 8 | 1 | 0.125 | 9 | 1 | 9 | each | 9 | 1 | Two per conduit, C-7 and C-8 | Smaller sizes are bent on site. | Buy now |
| 44 | Expansion fitting, 1-1/4 in | each | 1-1/4 in EMT expansion and deflection fitting, raintight, with bonding jumper | 1 | 0 | 0 | 1 | 1 | 1 | each | 1 | 0 | C-5 at the step wall | C-5 and C-6 cross the building expansion joint. | Buy now |
| 45 | Expansion fitting, 3/4 in | each | 3/4 in EMT expansion and deflection fitting, raintight, with bonding jumper | 1 | 0 | 0 | 1 | 1 | 1 | each | 1 | 0 | C-6 at the step wall |   | Buy now |
| 46 | Pull box, east roof edge | each | NEMA 3R pull box, 24 x 24 x 8 in | 1 | 0 | 0 | 1 | 1 | 1 | each | 1 | 0 | Our routing, C-1 to C-6 before the wall drop | Final size by the electrician. | Buy now |
| 47 | Roof support, wide | each | Listed rubber-base strut support, 24 in | 12 | 1 | 0.0833 | 13 | 1 | 13 | each | 13 | 1 | C-1 to C-6 trunk | No fastening through the membrane. | Buy now |
| 48 | Roof support, narrow | each | Listed rubber-base strut support, 10 in | 21 | 2 | 0.0952 | 23 | 1 | 23 | each | 23 | 2 | C-5 and C-6 legs |   | Buy now |
| 49 | Strut channel | ft | 1-5/8 in galvanized slotted strut, 10 ft | 34 | 6 | 0.1765 | 40 | 10 | 4 | 10 ft stick | 40 | 6 | 17 racks, 2 ft each | With anchors for wall and ceiling. | Buy now |
| 50 | Strut clamp, 1-1/4 in | each | 1-1/4 in EMT strut clamp, galvanized | 123 | 7 | 0.0569 | 130 | 1 | 130 | each | 130 | 7 | Conduit and AC wire |   | Buy now |
| 51 | Strut clamp, 3/4 in | each | 3/4 in EMT strut clamp, galvanized | 43 | 3 | 0.0698 | 46 | 1 | 46 | each | 46 | 3 | Conduit and AC wire |   | Buy now |
| 52 | Strut clamp, 2 in | each | 2 in EMT strut clamp, galvanized | 14 | 1 | 0.0714 | 15 | 1 | 15 | each | 15 | 1 | Conduit and AC wire |   | Buy now |
| 53 | THWN-2, 4 AWG | ft | 4 AWG copper THWN-2, three cut reels of 670 ft, one each brown, orange, yellow | 1776 | 215 | 0.1211 | 1991 | 670 | 3 | 670 ft cut reel | 2010 | 234 | C-1 to C-4 | Continuous reels, four pulls of 158 ft from each. | Buy now |

… (16 more rows and more columns in the original file)

**Sheet: Equipment**

| Equipment: what we use from our yard and what we bring in |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Window is Monday March 23 to Friday April 17. Yard numbers are from the Feb 2026 crew and yard list. |   |   |   |   |   |   |   |   |
| Item | Size or type | Unit | Free in our yard | Need | Use ours | Bring in | From and to | Why, and how counted |
| A. Keeping people from falling |   |   |   |   |   |   |   |   |
| Free-standing guardrail, 10 ft, warehouse | 42 in, weighted base | section | 30 | 68 | 30 | 38 | Mar 23 to Apr 17 | All four sides, 680 ft. The west side drops 10 ft to the annex, so it needs rail there too. Bases sit 5.6 ft from the east and west edges and the parapet is only 14 in. |
| Free-standing guardrail, 10 ft, annex | 42 in, weighted base | section | 0 | 27 | 0 | 27 | Mar 23 to Apr 17 | North, west and south, 262 ft. The landing zones end less than 1 ft from the north edge. Our 30 sections are all used on the warehouse. |
| Self-closing gate for the rail | To suit the rented rail | each | 0 | 1 | 0 | 1 | Mar 23 to Apr 17 | Top of the fixed ladder at the warehouse southwest corner. |
| Skylight screens | 4 x 8 ft, clamp to 9 in curb | each | 3 | 8 | 3 | 5 | Mar 23 to Apr 17 | Eight skylights from 1989, no screens, volunteers working below. All eight on before any material lands. |
| Portable roof anchor, dead weight | One or two users, non-penetrating | each | 0 | 4 | 0 | 4 | Mar 23 to Apr 17 | Two a roof, for the crew that puts the rail up and takes it down. Ours are both at Holmesburg. Weight of each must suit the zone limits. |
| Harness and 6 ft lanyard |   | each | 14 | 14 | 14 | 0 | Mar 23 to Apr 17 | Seven roof hands, Pedro, up to six electricians. |
| Warning line stands | 34 to 39 in, with flagged line | each | 64 | 40 | 40 | 0 | Mar 23 to Apr 17 | Rings the lift area, the skylights during setup, and the step wall ladder. |
| B. Lifting and moving |   |   |   |   |   |   |   |   |
| Hydraulic truck crane with operator and oiler | BR-60, 60 ton, setup 24 x 40 ft | crane day | 0 | 5 | 0 | 5 | Mar 23, 27, 30, Apr 6, 17 | See Crane. Holds: Apr 10 and 13. |
| Second qualified signal person | From the crane company, 48 hours notice | day | 0 | 5 | 0 | 5 | Same five days | One person on the ground and one on the roof. Christian can only be in one place. |
| Roof cart, pneumatic tires | 500 lb, loaded to 400 lb on warehouse, 250 lb on annex | each | 4 | 3 | 3 | 0 | Mar 23 to Apr 17 | One of our five has a bad wheel and may be among the four that are free, so plan on three. |
| Two-wheel block dolly |   | each | 4 | 4 | 4 | 0 | Mar 27 to Apr 13 |   |
| Pallet jack |   | each | 2 | 1 | 1 | 0 | Mar 16 to Apr 17 | Dock 7. |
| Forklift, at Food Share | 5,000 lb, theirs | each | 0 | 1 | 0 | 1 | Mar 16 to Apr 10 | Julie offers it to anyone with a card. Our own stays at the shop. Not a rental, but we need a carded driver. |
| Articulating boom lift | 45 ft | week | 0 | 1 | 0 | 1 | Week of Mar 30 | East wall: six conduits drop 26 ft. Assumes the drop is outside and there is firm ground. If it is inside, use a 26 ft scissor lift. |
| Pickup with 14 ft trailer |   | each | 2 | 1 | 1 | 0 | Mar 16 to Apr 17 | Waste and empty pallets. |
| C. Roofing tools |   |   |   |   |   |   |   |   |
| Roof protection sheets, plywood and foam | 4 x 8 ft | sheet | 40 | 40 | 40 | 0 | Mar 23 to Apr 17 | Five aisle zones at 4, annex zones 8, cart paths 12. |
| Hot air welder, TPO |   | each | 2 | 1 | 1 | 0 | Mar 30 to Apr 10 | Ten flashings. |
| EPDM roller and primer kit |   | each | 3 | 2 | 2 | 0 | Mar 30 to Apr 10 | 26 flashings. |
| Cordless impact with torque adapter | 13 and 25 ft-lb sockets | each | 6 | 6 | 6 | 0 | Mar 23 to Apr 17 | Clamps 13 ft-lb, LA-1 nut 25 ft-lb. |
| Two-way radios |   | each | 8 | 6 | 6 | 0 | Mar 23 to Apr 17 | Crane days: operator, rigger, signal person, Pedro, inside watch, spare. |
| D. Electrical tools |   |   |   |   |   |   |   |   |
| Hand bender, 3/4 in |   | each | 2 | 1 | 1 | 0 | Mar 23 to Apr 10 | C-6. |
| Hand bender, 1-1/4 in |   | each | 1 | 1 | 1 | 0 | Mar 23 to Apr 10 | C-1 to C-5. |
| Hydraulic bender with 2 in shoe | 1-1/4 to 2 in | week | 0 | 1 | 0 | 1 | Week of Mar 30 | For offsets on C-7 and C-8. Ours is at Holmesburg through April. |
| Wire reel stand |   | each | 4 | 3 | 3 | 0 | Mar 23 to Apr 10 |   |
| Cable puller, electric | 2,000 lb | each | 1 | 1 | 1 | 0 | Mar 30 to Apr 10 | C-5 is 323 ft. |
| Crimp tool, MC4 | Die for MC4-Evo2, 10 AWG | each | 4 | 2 | 2 | 0 | Mar 30 to Apr 10 | Check the dies fit Evo2. |
| Crimp tool, H4 | Amphenol's own tool, 10 AWG | each | 0 | 1 | 0 | 1 | By Mar 27 | We own none. 54 ends at the inverters. Buy it. |
| Multimeter | 1,000 V DC | each | 4 | 2 | 2 | 0 | Apr 6 to Apr 17 | Strings reach 986 V at design low. |
| Insulation tester | 1,000 V | each | 1 | 1 | 1 | 0 | Apr 6 to Apr 17 |   |
| IV curve tracer | 1,000 V, 27 strings | week | 0 | 1 | 0 | 1 | Apr 13 to Apr 17 | We own none, rented on past jobs. Any string testing in the sun before tie-in is a bonus. |
| Infrared camera |   | each | 1 | 1 | 1 | 0 | Apr 13 to Apr 17 |   |
| E. The Sunday shutdown, April 12 |   |   |   |   |   |   |   |   |
| Towable diesel generator | 200 kW / 250 kVA, 480 V 3-phase | each | 0 | 1 | 0 | 1 | Deliver Fri Apr 10, off Mon Apr 13 | Feeds the freezer. See Freezer power. Our 7.5 kW units are single phase and cannot run it. Fuel for 12 hours, about 90 gallons at part load. Rental house to keep a second set on call that Sunday. |
| Temporary power cable and connection | 480 V 3-phase and ground, 225 A or more, with lockable disconnect | set | 0 | 1 | 0 | 1 | same | Length from a site walk. There is no generator plug at RP-2. |
| Portable generator | 7.5 kW, 120/240 V | each | 2 | 2 | 2 | 0 | Apr 12 | Lights and tools while the building is dark. |
| Full rail for the whole job is the choice here: we work within 15 ft of every edge, and a warning line alone does not cover work that close. If Samir wants to price less rail, it can be moved from roof to roof, but that costs crane lifts and crew hours and needs a written fall protection plan from … |   |   |   |   |   |   |   |   |

**Sheet: People**

| People: hours, headcount and crew fit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hours = quantity from this takeoff x our own pooled hours per unit. Foreman (Pedro) is not in these hours, same as the job cost records. |   |   |   |   |   |   |   |   |
| 1. Hours by type of work |   |   |   |   |   |   |   |   |
| Code | Work | Trade | Quantity | Unit | Hours per unit | Hours |   | Where the quantity comes from |
| 100 | Edge and roof protection, setup | Roofing | 34.72 | 1,000 sq ft | 1.9778 | 69 |   | Both roofs |
| 110 | Hoisting, ground and roof crew | Roofing | 97 | crane lift | 1.1905 | 115 |   | Crane sheet, up and down. More lifts than past jobs because of the annex limits |
| 200 | Layout, slip sheets, bases | Roofing | 675 | base | 0.2256 | 152 |   | Net bases |
| 210 | Distribute and set ballast | Roofing | 1570 | block | 0.0544 | 85 |   | Net blocks |
| 220A | LA-1 attachments and flashing | Roofing | 10 | attached base | 0.9062 | 9 |   | Sub-array C |
| 220B | Joist kits and flashing | Roofing | 13 | attached base | 2.8158 | 37 |   | Sub-arrays E and F |
| 230 | Set and clamp modules, deflectors | Roofing | 486 | module | 0.414 | 201 |   |   |
| 900 | Clean up, demobilize | Roofing | 486 | module | 0.082 | 40 |   |   |
|   | Roofing hours |   |   |   |   | 708 |   |   |
| 300 | DC wiring, home runs, array ground | Electrical | 486 | module | 0.381 | 185 |   |   |
| 310 | Mount and terminate inverters | Electrical | 5 | inverter | 9 | 45 |   |   |
| 320 | Conduit and AC wire | Electrical | 1314 | ft of conduit | 0.2074 | 273 |   | All conduit on E-2 |
| 330 | Panel, disconnect, tie-in | Electrical | 1 | job | 66.1 | 66 |   | Includes the Sunday |
| 400 | Testing, labels, commissioning | Electrical | 486 | module | 0.1557 | 76 |   |   |
|   | Electrical hours |   |   |   |   | 645 |   |   |
|   | All craft hours |   |   |   |   | 1353 |   | Foreman, travel and weather standby are extra |
| 2. Do we have the people? |   |   |   |   |   |   |   |   |
|   |   | Roofing | Electrical, ours | Electrical, with hires |   |   |   | How |
|   | Working days, March 23 to April 17 | 19 | 19 | 19 |   |   |   | 20 weekdays less Good Friday |
|   | Weather days to expect | 4 | 4 | 4 |   |   |   | Share lost on our two March to April jobs, 10 of 47 |
|   | Dry days | 15 | 15 | 15 |   |   |   |   |
|   | People working | 7 | 3 | 5 |   |   |   | Roofing: 5 mechanics, 2 laborers. Electrical: 2 journeymen, 1 apprentice, then 2 more journeymen. Charles is half time and supervising, so he is not counted |
|   | Hours on dry days | 840 | 360 | 600 |   |   |   | 8 hour day, no overtime |
|   | Indoor work for wet days | 0 | 96 | 109 |   |   |   | Panel, disconnect, tie-in and indoor conduit can be done in rain. Limited to that work |
|   | Hours we can give | 840 | 456 | 709 |   |   |   |   |
|   | Hours needed | 708 | 645 | 645 |   |   |   |   |
|   | Share of capacity used | 0.8429 | 1.4145 | 0.9097 |   |   |   |   |
|   | Result | Fits | SHORT | Fits |   |   |   | Our own electricians alone do not make it. Roofing does with the crew we have |
|   | Most weather days before it stops fitting | 6 |   | 5 |   |   |   | Past this we need a Saturday or more hands |
| 3. Headcount |   |   |   |   |   |   |   |   |
|   | Position | Need | Have for 2604 | Find |   |   |   | Where from, and by when |
|   | Solar foreman | 1 | 1 | 0 |   |   |   | Pedro Stone, full time. Free again after April 17 |
|   | Roofing mechanic | 5 | 5 | 0 |   |   |   | Includes Christian Stallworth, our one rigger and signal person |
|   | Laborer | 2 | 2 | 0 |   |   |   |   |
|   | Master electrician | 0.5 | 0.5 | 0 |   |   |   | Charles Martin. Permits, supervision, the tie-in. All day Sunday April 12 |
|   | Journeyman electrician | 4 | 2 | 2 |   |   |   | Two more, March 23 to April 17, from the union hall or an agency. Two weeks to line up, so the call goes out by Monday March 2, March 9 at the latest |
|   | Electrical apprentice | 1 | 1 | 0 |   |   |   | One per journeyman at most. One is enough |
|   | Second signal person, crane days only | 1 | 0 | 1 |   |   |   | Betsy Ross, 48 hours notice, five days |
|   | Forklift driver with a card | 1 | 0 | 1 |   |   |   | From our crew if someone holds a card. The crew list does not say. Pedro to check by March 9 |
| 4. Crew fit by week, craft hours. Assumes one lost day a week |   |   |   |   |   |   |   |   |
| Trade | Work | Mar 23-27 | Mar 30-Apr 2 | Apr 6-10 | Apr 12-17 | Total | Check | What has to be true |
| Roof | Setup and protection | 55 | 0 | 0 | 14 | 69 | OK |   |
| Roof | Hoisting | 62 | 18 | 18 | 17 | 115 | OK | Cranes Mar 23, 27, 30, Apr 6, 17 |
| Roof | Bases | 90 | 0 | 62 | 0 | 152 | OK | B, D, E, F first. A and C after the zones under them are empty |
| Roof | Ballast | 10 | 38 | 37 | 0 | 85 | OK | B, D and annex block Mar 27, the rest Apr 6 |
| Roof | LA-1 | 0 | 0 | 9 | 0 | 9 | OK | Needs the sealed report and the engineer's yes |
| Roof | Joist kits | 0 | 25 | 12 | 0 | 37 | OK | same, by Mar 30 |
| Roof | Modules | 0 | 85 | 84 | 32 | 201 | OK | Modules at dock 7 by Thursday March 26 |
| Roof | Clean up | 0 | 0 | 0 | 40 | 40 | OK |   |
| Elec | Conduit and AC wire | 160 | 85 | 28 | 0 | 273 | OK | Conduit lifted Mar 23 |
| Elec | Panel, tie-in | 30 | 10 | 0 | 26 | 66 | OK | PECO cut Sunday April 12 |
| Elec | Inverters | 0 | 45 | 0 | 0 | 45 | OK |   |
| Elec | DC wiring | 0 | 15 | 130 | 40 | 185 | OK | Follows the modules |
| Elec | Testing | 0 | 0 | 0 | 76 | 76 | OK |   |
| Roof | Hours planned | 217 | 166 | 222 | 103 | 708 |   |   |
| Roof | Hours we can give | 224 | 168 | 224 | 224 | 840 |   | Dry days 4, 3, 4, 4 |

… (11 more rows in the original file)

**Sheet: Crane**

| Crane: reach, size and pick count |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Center pin P1 is 10 ft east and 30 ft south of the warehouse southwest corner. Radius is to the center of each landing zone. |   |   |   |   |   |   |   |   |   |
| 1. Reach and capacity at each landing zone. Table radius is the next longer one on the Betsy Ross sheet, capacity is after taking off 320 lb |   |   |   |   |   |   |   |   |   |
| Zone | Center x | Center y | Radius ft | Table radius ft | BR-40 net lb | BR-60 net lb | BR-90 net lb |   | Note |
| LW-1 | 15 | 22 | 52.2398 | 60 | 6580 | 17480 | 29180 |   | Under the array. Use before the racking goes in here |
| LW-2 | 35 | 22 | 57.6975 | 60 | 6580 | 17480 | 29180 |   | Under the array. Use before the racking goes in here |
| LW-3 | 75 | 22 | 83.2406 | 90 | 2930 | 9080 | 16280 |   | Under the array. Use before the racking goes in here |
| LW-4 | 91 | 22 | 96.2549 | 100 | 2330 | 7280 | 13580 |   | Under the array. Use before the racking goes in here |
| LW-5 | 14 | 46 | 76.1052 | 80 | 3780 | 11280 | 19580 |   | Under the array. Use before the racking goes in here |
| LW-6 | 46 | 46 | 84.0952 | 90 | 2930 | 9080 | 16280 |   | Under the array. Use before the racking goes in here |
| LW-7 | 87 | 46 | 108.19 | 110 | 1880 | 5880 | 11380 |   | Under the array. Use before the racking goes in here |
| LW-8 | 15 | 66.7 | 96.8292 | 100 | 2330 | 7280 | 13580 |   | In the aisle, clear of the array |
| LW-9 | 33 | 66.7 | 99.3976 | 100 | 2330 | 7280 | 13580 |   | In the aisle, clear of the array |
| LW-10 | 51 | 66.7 | 105.033 | 110 | 1880 | 5880 | 11380 |   | In the aisle, clear of the array |
| LW-11 | 69 | 66.7 | 113.278 | 120 | 1530 | 4730 | 9580 |   | In the aisle, clear of the array |
| LW-12 | 87 | 66.7 | 123.612 | 130 | 1230 | 3830 | 8080 |   | In the aisle, clear of the array |
| LW-13 | 15 | 82 | 112.112 | 120 | 1530 | 4730 | 9580 |   | Under the array. Use before the racking goes in here |
| LW-14 | 35 | 82 | 114.756 | 120 | 1530 | 4730 | 9580 |   | Under the array. Use before the racking goes in here |
| LW-15 | 55 | 82 | 120.702 | 130 | 1230 | 3830 | 8080 |   | Under the array. Use before the racking goes in here |
| LX-1 | -80 | 65.2 | 131.008 | 140 | 980 | 3080 | 6780 |   | Clear of the array |
| LX-2 | -60 | 65.2 | 118.165 | 120 | 1530 | 4730 | 9580 |   | Clear of the array |
| LX-3 | -40 | 65.2 | 107.532 | 110 | 1880 | 5880 | 11380 |   | Clear of the array |
| LX-4 | -20 | 65.2 | 99.815 | 100 | 2330 | 7280 | 13580 |   | Clear of the array |
| Least capacity, warehouse zones |   |   |   |   | 1230 | 3830 | 8080 |   | Heaviest warehouse load is a 75-block pallet, 2,595 lb |
| Least capacity, annex zones |   |   |   |   | 980 | 3080 | 6780 |   | Heaviest annex load is 12 modules, 933 lb |
| Rated, lb. Radius ft | BR-40 | BR-60 | BR-90 |   |   |   |   |   |   |
| 60 | 6900 | 17800 | 29500 |   | Choice: BR-60, 60 ton, with operator and oiler.<br>BR-40 cannot set a module pallet (2,265 lb) in 7 of the 15 warehouse zones, or a 75-block pallet in 10 of them, and has only 980 lb at LX-1.<br>BR-60 has at least 3,080 lb in hand everywhere, more than the roof itself allows. BR-90 only adds a … |   |   |   |   |
| 70 | 5300 | 14300 | 24200 |   |   |   |   |   |   |
| 80 | 4100 | 11600 | 19900 |   |   |   |   |   |   |
| 90 | 3250 | 9400 | 16600 |   |   |   |   |   |   |
| 100 | 2650 | 7600 | 13900 |   |   |   |   |   |   |
| 110 | 2200 | 6200 | 11700 |   |   |   |   |   |   |
| 120 | 1850 | 5050 | 9900 |   |   |   |   |   |   |
| 130 | 1550 | 4150 | 8400 |   |   |   |   |   |   |
| 140 | 1300 | 3400 | 7100 |   |   |   |   |   |   |
| 150 | 1050 | 2750 | 6000 |   |   |   |   |   |   |
| 2. What one lift can carry |   |   |   |   |   |   |   |   |   |
| Load | Weight each lb | Pallet lb | Units per lift | Lift weight lb | Zone limit lb | Result |   |   | How |
| Blocks, warehouse | 34 | 45 | 75 | 2595 | 2750 | OK |   |   | Five layers of 15. A full 90 pallet is 3,105 lb |
| Blocks, annex | 34 | 45 | 25 | 895 | 1000 | OK |   |   | 28 would be 997 lb. Too close with wet block |
| Modules, warehouse | 70.1 | 92 | 31 | 2265.1 | 2750 | OK |   |   | Full factory pallet |
| Modules, annex | 70.1 | 92 | 12 | 933.2 | 1000 | OK |   |   | 13 would be over. Split on the ground and strap again |
| Guardrail sections, warehouse | 85 | 45 | 15 | 1320 | 2750 | OK |   |   | Cradle of 15 is 1,320 lb |
| Guardrail sections, annex | 85 | 45 | 9 | 810 | 1000 | OK |   |   | A full cradle is over the limit |
| 3. Lifts and crane days. One load per zone, zone cleared before the next |   |   |   |   |   |   |   |   |   |
| Load | Quantity | Per lift | Lifts | Crane 1<br>Mon Mar 23 | Crane 2<br>Fri Mar 27 | Crane 3<br>Mon Mar 30 | Crane 4<br>Mon Apr 6 | Crane 5<br>Fri Apr 17 | Note |
| Guardrail up, warehouse | 68 | 15 | 5 | 5 |   |   |   |   | First lifts of the job |
| Guardrail up, annex | 27 | 9 | 3 | 3 |   |   |   |   |   |
| Screens, anchors, carts, roof protection, warehouse | 3 | 1 | 3 | 3 |   |   |   |   | Screens go on before anything else is landed |
| Anchors, carts, protection, annex | 1 | 1 | 1 | 1 |   |   |   |   |   |
| Bases, warehouse | 558.96 | 96 | 6 | 6 |   |   |   |   | 640 lb a pallet |
| Bases, annex | 129.54 | 96 | 2 | 2 |   |   |   |   |   |
| Deflectors, warehouse | 396 | 100 | 4 | 4 |   |   |   |   | 830 lb a pallet |
| Deflectors, annex | 90 | 100 | 1 | 1 |   |   |   |   |   |
| Small parts and flashing, warehouse | 1 | 1 | 1 | 1 |   |   |   |   |   |
| Small parts and flashing, annex | 1 | 1 | 1 | 1 |   |   |   |   |   |
| Wireway, conduit, supports, warehouse | 2 | 1 | 2 | 2 |   |   |   |   | Lets the electricians start in week 1 |
| Wireway and supports, annex | 1 | 1 | 1 | 1 |   |   |   |   |   |
| Wire reels | 1 | 1 | 1 | 1 |   |   |   |   |   |
| Blocks, warehouse, for B and D | 825 | 75 | 11 |   | 11 |   |   |   | Eleven loads, into the zones inside A and C |

… (14 more rows in the original file)

**Sheet: Freezer power**

| Freezer power during the PECO shutdown |   |   |   |   |
|---|---|---|---|---|
| Sizes the rented generator for panel RP-2. Nameplate figures are from Julie Tidwell's February 11 email. |   |   |   |   |
| RP-2 load | Full load A | On generator? | Amps counted | Note |
| Compressor 1, 40 HP | 52 | 1 | 52 | Across-the-line starter |
| Compressor 2, 40 HP | 52 | 1 | 52 | Across-the-line starter. Both run in normal use |
| Condenser fans | 8 | 1 | 8 |   |
| Evaporator fans | 9 | 1 | 9 |   |
| Defrost heaters, 24 kW | 28.8675 | 0 | 0 | Locked out for the day by the refrigeration contractor |
| Controls and door heaters | 3 | 1 | 3 |   |
| Running load, A |   |   | 124 |   |
| Running load, kVA at 480 V |   |   | 103.092 |   |
| Running load, kW at 0.85 power factor |   |   | 87.6279 | Above 30% of a 200 kW set, so it runs warm enough |
| Starting |   |   |   |   |
| Starting current, times full load | 6 |   |   | Assumed. Not on the nameplates Julie copied. Contractor to confirm the motor code letter |
| One compressor starting, A |   |   | 312 | Never let both start together |
| Worst moment: one starting, everything else running, A |   |   | 384 |   |
| Worst moment, kVA |   |   | 319.252 |   |
| Generator |   |   |   |   |
| Chosen size, kVA |   |   | 250 | 200 kW class, 480 V 3-phase, towable |
| Running load as share of size |   |   | 0.4124 |   |
| Voltage dip on start, estimate |   |   | 0.1719 | Reactance 0.20 assumed. Rental house to confirm 25% or less at the worst moment above |
| Full load current of the generator, A |   |   | 300.703 | RP-2 main is 225 A, cable is sized for that |
| How long the power is off |   |   |   |   |
| Past ballasted jobs | Hours off |   |   |   |
| 2207 | 5 |   |   |   |
| 2311 | 6.5 |   |   |   |
| 2315 | 7 |   |   |   |
| 2406 | 5.5 |   |   |   |
| 2503, on a rented generator | 7 |   |   |   |
| Average | 6.2 |   |   |   |
| Longest | 7 |   |   | Food Share's limit without refrigeration is 2 hours. No past job came near it, so the freezer must have its own power |
| Order of the day, Sunday April 12 (April 5 is Easter; March 29 is too early) |   |   |   |   |
| 1. Friday April 10: generator set and test run. Cable laid. Contractor locks out defrost and pulls the room down cold. |   |   |   |   |
| 2. Change-over 1, before PECO: RP-2 off and locked out from MSB, normal feed lifted, generator on, check motor rotation, start compressor 1, then 2. Allow 45 minutes, stop limit 90. |   |   |   |   |
| 3. PECO cuts. Tap at MSB, C-8, test. Plan 6 to 7 hours. PECO reconnects. |   |   |   |   |
| 4. Change-over 2: same steps in reverse. Allow 45 minutes. Each change-over is its own short stop, well inside two hours. Someone logs freezer temperature all day. |   |   |   |   |
| 5. If the generator fails and is not back in 60 minutes, we stop and put RP-2 back on normal power before PECO leaves. If PECO has already cut, the rental house must have a second set on call. |   |   |   |   |
| Site facts still needed: where RP-2 is, cable route and length, where the generator stands, exhaust clear of intakes. |   |   |   |   |

**Sheet: Open items**

| Open items, assumptions and what is not included |   |   |   |   |   |
|---|---|---|---|---|---|
| Who has to answer what, and by when. The items that can stop us are also in the memo. |   |   |   |   |   |
| # | Who | What we need | Why it matters | Needed by | Who asks |
| 1 | Julie Tidwell | A yes to Sunday April 12 for the shutdown, with the freezer on a rented generator. Where RP-2 is and where the generator can stand. Her refrigeration contractor there to lock out defrost, start the compressors one at a time, check rotation, and confirm the motors' starting current. | Past tie-ins had power off 5 to 7 hours. Her limit is 2. | Today, Fri Feb 20. She is out Feb 23 to 27. Otherwise Mon Mar 2 | Lorraine |
| 2 | Julie Tidwell | No one under the landing zones on the crane days, March 23, 27, 30, April 6 and 17, or at the skylights while screens go on. The packing line covered or stopped while we drill ten LA-1 through the deck above it. | Loads pass over a roof with volunteers under it. Deck drilling drops metal shavings over food. | Mar 9 | Lorraine |
| 3 | Julie Tidwell | A spare yard morning between April 14 and 16 if wind stops the last crane day. | April 17 is both the last crane Friday and our last day. The guardrail has to come down by crane. | Mar 9 | Lorraine |
| 4 | PECO | Interconnection approval, a crew to cut and reconnect on Sunday April 12, and the available fault current at MSB. | Only workable Sunday. April 5 is Easter. April 19 is after the roof window. Fault current sets the rating of PVP-1, ACD-1 and the fuses. | Request in by Feb 27 | Lorraine, with Charles |
| 5 | Penn Treaty (William Williams) | Agreement in principle to 10 LA-1 in C, 8 JK-2 in E and 5 in F, at 4.92, 3.70 and 3.77 psf. How many days he needs to confirm final positions. That he accepts the rail bases at the roof edges. | His letter asks for positions after the sealed report. We cannot drill, or finish C, E and F, until he has written back. | Principle by Mar 2. Positions by Mar 30 | Lorraine |
| 6 | Halvard / distributor | Ship date for 16 full pallets of the 140L code, at the dock by March 26. Frame color. | The 140L is made to order and the sheet gives no lead time. This can move the whole job. Either color works, all one color. | Before the order, week of Feb 23 | Layla |
| 7 | Cordova | Ship date. How soon after order the sealed report comes. LA-1 and JK-2 length for 5.2 in of insulation, plus 2 in plank on the annex. Screws for 22 ga deck. Actual block weight they assume. | Guide does not give standoff heights. Report is needed by about March 23. | With the order | Layla |
| 8 | Membrane makers, both roofs | Written approval of the array and the holes, with their flashing detail and any inspection. Names from our 2016 and 2019 files. | Both are 20 year full system warranties. The survey does not name the makers. | Mar 6 | Pedro |
| 9 | Tinicum | Order code 140L and H4 plugs on the drawings. Wireway size. Mount for INV-5. Whether the DC run to INV-5, outside the array, needs anything more for rapid shutdown. Whether 100 ft straight EMT legs need expansion fittings beyond the joint. | Drawings say HS-580N only. A buyer reading them would get the stock code. | Mar 2 | Jerry |
| 10 | Charles Martin | Open MSB and look: maker, bus, room for the taps. Confirm class of fuse and that ACD-1 is service rated. | Tap lugs are made for one switchboard. | Mar 6 | Jerry |
| 11 | Food Share contract | Whether the contract says black or silver frames. | I have not seen the contract. | Before the module order | Lorraine |
| Assumptions |   |   |   |   |   |
| - Ballast comes from the Cordova guide, Exposure C, as PV-0 says. The sealed report can change blocks and attachment positions. Bases, clamps and deflectors will not change with it. |   |   |   |   |   |
| - Attachment positions are one arrangement that meets guide rules 6.1 and 6.2. They are for counting, not for drilling. |   |   |   |   |   |
| - The engineer's landing limits include pallet and packaging. Our heaviest lifts are 2,595 lb on the warehouse and 933 lb on the annex. |   |   |   |   |   |
| - PV Wire is bought on 500 ft reels, EMT in 10 ft sticks, and AC wire cut to length. The folder gives no pack sizes for these. Layla can change the pack size in column I and the order follows. |   |   |   |   |   |
| - Added for waste or spares is our judgment, shown line by line. |   |   |   |   |   |
| - Conduit supports, clamps, fittings, pull box and wall racks are counted from the routing on E-2. Drawings do not detail them. |   |   |   |   |   |
| - Sunday April 12 hours are inside the 330 hours. The electricians take a weekday off in exchange, so there is no overtime. |   |   |   |   |   |
| - Hours come from pooled records and have no extra margin. The margin is in the crew fit. |   |   |   |   |   |
| Not included |   |   |   |   |   |
| - Prices. |   |   |   |   |   |
| - PECO's own work and meter, City permits, engineer's and inspector's fees. |   |   |   |   |   |
| - Structural strengthening, roof repair beyond our own holes, work on existing units. |   |   |   |   |   |
| - Food Share network cabling and a power outlet for the gateway. |   |   |   |   |   |
| - A second generator on site. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Figures copied from the folder. Change one here and the workbook follows. |   |   |   |   |   |   |   |
| Array base grid origin, ft | A | B | C | D | E | F | Source |
| West base line, x | 5.6 | 104.2 | 5.6 | 104.2 | -89 | -36.4 | PV-1 and CAD, warehouse SW corner = 0,0 |
| South base line, y | 73.4 | 73.4 | 8.2 | 8.2 | 7.6 | 7.6 | CAD. Matches the edge dimensions on PV-1 |
| Roof: W = warehouse, X = annex | W | W | W | W | X | X |   |
| Allowable average dead load, psf | 5.75 | 5.75 | 4.95 | 5.75 | 3.8 | 3.8 | Penn Treaty letter, table 1 |
| Roof | Warehouse | Annex |   |   |   |   | Source |
| East-west, ft | 200 | 96 |   |   |   |   | PV-1, roof survey |
| North-south, ft | 140 | 70 |   |   |   |   | PV-1, roof survey |
| Mean roof height h, ft | 28 | 18 |   |   |   |   | PV-0, PV-2 |
| Edge zone width 0.6h, ft | 16.8 | 10.8 |   |   |   |   | Guide section 3. Warehouse: all four sides are edges, and the west side counts for its full length. Annex: west, north and south only. The step wall is not an edge. |
| Blocks per base, Exposure C | 1 module | 2 modules | 3 modules | 4 modules |   |   | Source |
| WField | 1 | 2 | 2 | 3 |   |   | Warehouse, h over 20 ft. Guide section 4, Exposure C (PV-0) |
| WEdge | 2 | 3 | 3 | 4 |   |   | Warehouse, h over 20 ft. Guide section 4, Exposure C (PV-0) |
| WCorner | 4 | 5 | 5 | 6 |   |   | Warehouse, h over 20 ft. Guide section 4, Exposure C (PV-0) |
| XField | 1 | 2 | 2 | 2 |   |   | Annex, h up to 20 ft. Guide section 4, Exposure C (PV-0) |
| XEdge | 2 | 3 | 3 | 3 |   |   | Annex, h up to 20 ft. Guide section 4, Exposure C (PV-0) |
| XCorner | 3 | 4 | 4 | 4 |   |   | Annex, h up to 20 ft. Guide section 4, Exposure C (PV-0) |
| Weights and sizes | Value | Unit |   |   |   |   | Source |
| Module | 70.1 | lb |   |   |   |   | Halvard sheet |
| FL-B base, with clamps and slip sheet | 6.2 | lb |   |   |   |   | Guide section 2 |
| FL-D wind deflector | 7.8 | lb |   |   |   |   | Guide section 2 |
| Ballast block | 34 | lb |   |   |   |   | Guide section 4 |
| LA-1 adds | 3 | lb |   |   |   |   | Guide section 6 |
| JK-2 adds | 12 | lb |   |   |   |   | Guide section 6 |
| Wire, clips and lugs, per module | 0.75 | lb |   |   |   |   | WRS allowance. The engineer counts everything that stays on the roof |
| Array area per module | 39.48 | sq ft |   |   |   |   | Guide section 5 |
| Grid along the row | 7.52 | ft |   |   |   |   | Guide section 1 |
| Grid row to row | 5.25 | ft |   |   |   |   | Guide section 1 |
| Blocks one LA-1 base can replace | 6 | blocks |   |   |   |   | Guide section 6, steel deck |
| Blocks one JK-2 base can replace | 9 | blocks |   |   |   |   | Guide section 6, joists up to 5 ft 6 in |
| Module lead, each (1,400 mm) | 4.59 | ft |   |   |   |   | Halvard sheet, 140L codes |
| Module lead, stock code (300 mm) | 0.98 | ft |   |   |   |   | Halvard sheet, 30P codes |
| Module power | 580 | W |   |   |   |   | Halvard sheet |
| Most on one base | 300 | lb |   |   |   |   | Penn Treaty letter |
| Landing zone limit, warehouse | 2750 | lb |   |   |   |   | Penn Treaty letter, with pallet and packaging |
| Landing zone limit, annex | 1000 | lb |   |   |   |   | Penn Treaty letter |
| Empty pallet under blocks | 45 | lb |   |   |   |   | Guide section 4 |
| Module pallet and packaging | 92 | lb |   |   |   |   | Halvard sheet |
| Hook block, forks and slings | 320 | lb |   |   |   |   | Betsy Ross sheet |
| Conduit/wire make-up at each end | 5 | ft |   |   |   |   | WRS allowance |
| Working days Mar 23 to Apr 17, less Good Friday | 19 | days |   |   |   |   | Tidwell email |

**Sheet: Racking count**

| Racking count by sub-array |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counted from the CAD positions, not from the module total. Links to Modules and Bases. |   |   |   |   |   |   |   |   |
| Count | A | B | C | D | E | F | Total | How it is counted |
| Modules | 108 | 108 | 90 | 90 | 54 | 36 | 486 | Module blocks in the CAD file |
| Bases FL-B (grid points with a module corner) | 146 | 146 | 129 | 127 | 74 | 53 | 675 | Guide section 1. Neighbors share a base. The outline changes at skylights and units, so a ratio per module will not give this number |
| Joints between side-by-side modules | 91 | 89 | 73 | 73 | 42 | 25 | 393 | Modules with a neighbor directly east |
| Runs of modules | 17 | 19 | 17 | 17 | 12 | 11 | 93 | A gap for a skylight or unit ends the run |
| Mid clamps FL-MC | 182 | 178 | 146 | 146 | 84 | 50 | 786 | Two per joint |
| End clamps FL-EC | 68 | 76 | 68 | 68 | 48 | 44 | 372 | Two at each end of each run |
| Wind deflectors FL-D | 108 | 108 | 90 | 90 | 54 | 36 | 486 | One per module |
| Wire clips FL-WC | 540 | 540 | 450 | 450 | 270 | 180 | 2430 | Five per module |
| Ground lugs FL-GL | 2 | 2 | 1 | 1 | 1 | 1 | 8 | One per 100 modules or part, per sub-array |
| Slip sheets, TPO | 146 | 146 | 129 | 127 | 0 | 0 | 548 | Warehouse is TPO |
| Slip sheets, EPDM | 0 | 0 | 0 | 0 | 74 | 53 | 127 | Annex is EPDM |
| Bases in field zone | 103 | 103 | 88 | 88 | 53 | 45 | 480 | Guide section 3, zone width 0.6h |
| Bases in edge zone | 39 | 40 | 38 | 37 | 21 | 8 | 183 | Guide section 3, zone width 0.6h |
| Bases in corner zone | 4 | 3 | 3 | 2 | 0 | 0 | 12 | Guide section 3, zone width 0.6h |
| Blocks by the guide, no attachments | 400 | 397 | 342 | 337 | 163 | 108 | 1747 | Guide section 4, Exposure C |
| Attached bases, LA-1 (deck) | 0 | 0 | 10 | 0 | 0 | 0 | 10 | Sub-array C only. Warehouse joists at 6 ft 3 in are too far apart for JK-2, the 22 ga steel deck takes LA-1 |
| Attached bases, JK-2 (joist kit) | 0 | 0 | 0 | 0 | 8 | 5 | 13 | Annex. Wood fiber deck is not listed for fastening, joists at 5 ft 0 in are within the 5 ft 6 in limit |
| Blocks taken out | 0 | 0 | 60 | 0 | 72 | 45 | 177 | See Weight check |
| Blocks to set | 400 | 397 | 282 | 337 | 91 | 63 | 1570 | Every base that is not attached keeps at least one |
| Checks |   |   |   |   |   |   |   |   |
| Bases not attached and left with no block | 0 |   |   |   |   |   |   | Must be 0 (guide 6.2) |
| Heaviest base, lb | 288.1 |   |   |   |   |   |   | Limit 300 lb (Penn Treaty). Seven blocks fit the tray, but a full base with seven would be over 300 lb |
| Array size, kW DC | 281.88 |   |   |   |   |   |   | State grant needs 250 kW DC or more. 432 modules is the least that clears it |

**Sheet: Weight check**

| Roof weight check, with and without attachments |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average dead load by sub-array, Cordova guide section 5, against the Penn Treaty letter of January 29. |   |   |   |   |   |   |   |   |
| Pounds unless noted | A | B | C | D | E | F | Total | Note |
| Modules, count | 108 | 108 | 90 | 90 | 54 | 36 | 486 |   |
| Array area, sq ft | 4263.84 | 4263.84 | 3553.2 | 3553.2 | 2131.92 | 1421.28 | 19187.3 | Modules x 39.48. Aisles and gaps do not count |
| Modules, weight | 7570.8 | 7570.8 | 6309 | 6309 | 3785.4 | 2523.6 | 34068.6 |   |
| Bases | 905.2 | 905.2 | 799.8 | 787.4 | 458.8 | 328.6 | 4185 |   |
| Deflectors | 842.4 | 842.4 | 702 | 702 | 421.2 | 280.8 | 3790.8 |   |
| Wire, clips and lugs | 81 | 81 | 67.5 | 67.5 | 40.5 | 27 | 364.5 | Our allowance |
| Blocks by the guide | 13600 | 13498 | 11628 | 11458 | 5542 | 3672 | 59398 |   |
| A. Full ballast, no attachments |   |   |   |   |   |   |   |   |
| Total weight | 22999.4 | 22897.4 | 19506.3 | 19323.9 | 10247.9 | 6832 | 101807 |   |
| Average, psf | 5.3941 | 5.3701 | 5.4898 | 5.4384 | 4.8069 | 4.8069 |   |   |
| Allowed, psf | 5.75 | 5.75 | 4.95 | 5.75 | 3.8 | 3.8 |   | Penn Treaty table 1 |
| Result | OK | OK | OVER | OK | OVER | OVER |   | C, E and F are over. Taking modules off is not the fix: it changes the layout the engineer checked and eats the grant margin |
| Over the limit by, lb | 0 | 0 | 1917.96 | 0 | 2146.6 | 1431.14 | 5495.7 |   |
| B. Attached bases needed |   |   |   |   |   |   |   |   |
| Weight one attached base takes off, net | 0 | 0 | 201 | 0 | 294 | 294 |   | Blocks it replaces less its own weight. LA-1: 6 x 34 - 3. JK-2: 9 x 34 - 12 |
| Least number of attached bases | 0 | 0 | 10 | 0 | 8 | 5 | 23 | Round up |
| Attached bases in the base schedule | 0 | 0 | 10 | 0 | 8 | 5 | 23 | Same number. A workable position was found for each, using guide rules 6.1 and 6.2 |
| Blocks taken out | 0 | 0 | 60 | 0 | 72 | 45 | 177 |   |
| C. With attachments |   |   |   |   |   |   |   |   |
| Total weight | 22999.4 | 22897.4 | 17496.3 | 19323.9 | 7895.9 | 5362 | 95974.9 |   |
| Average, psf | 5.3941 | 5.3701 | 4.9241 | 5.4384 | 3.7037 | 3.7727 |   |   |
| Result | OK | OK | OK | OK | OK | OK |   |   |
| Room left, lb | 1517.68 | 1619.68 | 92.04 | 1107 | 205.396 | 38.864 | 4580.66 | C and F are tight |
| Room left, lb per block on the sub-array | 3.7942 | 4.0798 | 0.3264 | 3.2849 | 2.2571 | 0.6169 |   | If real blocks weigh this much more than 34 lb, the room is gone. Weigh ten from the first truck before we set any on C, E or F |
| The order has 10 spare LA-1 and 2 spare JK-2 (see Materials), so an attached base can be added to any of the three if the sealed report asks for it. |   |   |   |   |   |   |   |   |

**Sheet: Roof map**

- Roof map: bases, blocks and preliminary attachments
- The number at each base is the blocks it finally gets. Attachment positions are preliminary until the sealed ballast report.

**Sheet: Bases**

| Base schedule: every base, its zone and its blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Column line 0 is the west line of the sub-array, row line 0 is the south line. Feet from the warehouse SW corner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub-array | Column line | Row line | x | y | Modules touching | To N or S edge, ft | To E or W edge, ft | Zone | Blocks by the guide | Attached with | Blocks taken out | Blocks to set | Load on base, lb | Taken against base (row line, column line) |
| A | 2 | 0 | 20.64 | 73.4 | 1 | 66.6 | 20.64 | Field | 1 |   |   | 1 | 59.675 |   |
| A | 3 | 0 | 28.16 | 73.4 | 2 | 66.6 | 28.16 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 4 | 0 | 35.68 | 73.4 | 2 | 66.6 | 35.68 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 5 | 0 | 43.2 | 73.4 | 2 | 66.6 | 43.2 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 6 | 0 | 50.72 | 73.4 | 2 | 66.6 | 50.72 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 7 | 0 | 58.24 | 73.4 | 2 | 66.6 | 58.24 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 8 | 0 | 65.76 | 73.4 | 2 | 66.6 | 65.76 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 9 | 0 | 73.28 | 73.4 | 2 | 66.6 | 73.28 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 10 | 0 | 80.8 | 73.4 | 1 | 66.6 | 80.8 | Field | 1 |   |   | 1 | 59.675 |   |
| A | 0 | 1 | 5.6 | 78.65 | 1 | 61.35 | 5.6 | Edge | 2 |   |   | 2 | 93.675 |   |
| A | 1 | 1 | 13.12 | 78.65 | 2 | 61.35 | 13.12 | Edge | 3 |   |   | 3 | 147.15 |   |
| A | 2 | 1 | 20.64 | 78.65 | 3 | 61.35 | 20.64 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 3 | 1 | 28.16 | 78.65 | 4 | 61.35 | 28.16 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 4 | 1 | 35.68 | 78.65 | 4 | 61.35 | 35.68 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 5 | 1 | 43.2 | 78.65 | 4 | 61.35 | 43.2 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 6 | 1 | 50.72 | 78.65 | 4 | 61.35 | 50.72 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 7 | 1 | 58.24 | 78.65 | 4 | 61.35 | 58.24 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 8 | 1 | 65.76 | 78.65 | 4 | 61.35 | 65.76 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 9 | 1 | 73.28 | 78.65 | 4 | 61.35 | 73.28 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 10 | 1 | 80.8 | 78.65 | 3 | 61.35 | 80.8 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 11 | 1 | 88.32 | 78.65 | 2 | 61.35 | 88.32 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 12 | 1 | 95.84 | 78.65 | 1 | 61.35 | 95.84 | Field | 1 |   |   | 1 | 59.675 |   |
| A | 0 | 2 | 5.6 | 83.9 | 2 | 56.1 | 5.6 | Edge | 3 |   |   | 3 | 147.15 |   |
| A | 1 | 2 | 13.12 | 83.9 | 4 | 56.1 | 13.12 | Edge | 4 |   |   | 4 | 220.1 |   |
| A | 2 | 2 | 20.64 | 83.9 | 4 | 56.1 | 20.64 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 3 | 2 | 28.16 | 83.9 | 4 | 56.1 | 28.16 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 4 | 2 | 35.68 | 83.9 | 4 | 56.1 | 35.68 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 5 | 2 | 43.2 | 83.9 | 4 | 56.1 | 43.2 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 6 | 2 | 50.72 | 83.9 | 4 | 56.1 | 50.72 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 7 | 2 | 58.24 | 83.9 | 4 | 56.1 | 58.24 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 8 | 2 | 65.76 | 83.9 | 4 | 56.1 | 65.76 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 9 | 2 | 73.28 | 83.9 | 4 | 56.1 | 73.28 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 10 | 2 | 80.8 | 83.9 | 4 | 56.1 | 80.8 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 11 | 2 | 88.32 | 83.9 | 4 | 56.1 | 88.32 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 12 | 2 | 95.84 | 83.9 | 2 | 56.1 | 95.84 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 0 | 3 | 5.6 | 89.15 | 2 | 50.85 | 5.6 | Edge | 3 |   |   | 3 | 147.15 |   |
| A | 1 | 3 | 13.12 | 89.15 | 4 | 50.85 | 13.12 | Edge | 4 |   |   | 4 | 220.1 |   |
| A | 2 | 3 | 20.64 | 89.15 | 4 | 50.85 | 20.64 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 3 | 3 | 28.16 | 89.15 | 3 | 50.85 | 28.16 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 4 | 3 | 35.68 | 89.15 | 2 | 50.85 | 35.68 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 5 | 3 | 43.2 | 89.15 | 2 | 50.85 | 43.2 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 6 | 3 | 50.72 | 89.15 | 2 | 50.85 | 50.72 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 7 | 3 | 58.24 | 89.15 | 2 | 50.85 | 58.24 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 8 | 3 | 65.76 | 89.15 | 2 | 50.85 | 65.76 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 9 | 3 | 73.28 | 89.15 | 2 | 50.85 | 73.28 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 10 | 3 | 80.8 | 89.15 | 3 | 50.85 | 80.8 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 11 | 3 | 88.32 | 89.15 | 4 | 50.85 | 88.32 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 12 | 3 | 95.84 | 89.15 | 2 | 50.85 | 95.84 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 0 | 4 | 5.6 | 94.4 | 2 | 45.6 | 5.6 | Edge | 3 |   |   | 3 | 147.15 |   |
| A | 1 | 4 | 13.12 | 94.4 | 4 | 45.6 | 13.12 | Edge | 4 |   |   | 4 | 220.1 |   |
| A | 2 | 4 | 20.64 | 94.4 | 4 | 45.6 | 20.64 | Field | 3 |   |   | 3 | 186.1 |   |
| A | 3 | 4 | 28.16 | 94.4 | 3 | 45.6 | 28.16 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 4 | 4 | 35.68 | 94.4 | 2 | 45.6 | 35.68 | Field | 2 |   |   | 2 | 113.15 |   |
| A | 5 | 4 | 43.2 | 94.4 | 1 | 45.6 | 43.2 | Field | 1 |   |   | 1 | 59.675 |   |
| A | 9 | 4 | 73.28 | 94.4 | 1 | 45.6 | 73.28 | Field | 1 |   |   | 1 | 59.675 |   |
| A | 10 | 4 | 80.8 | 94.4 | 3 | 45.6 | 80.8 | Field | 2 |   |   | 2 | 132.625 |   |
| A | 11 | 4 | 88.32 | 94.4 | 4 | 45.6 | 88.32 | Field | 3 |   |   | 3 | 186.1 |   |

… (618 more rows in the original file)

… (5 more sheets in the original file: DC wire, Conduit and AC wire, Hour rates, Job records, Modules)
