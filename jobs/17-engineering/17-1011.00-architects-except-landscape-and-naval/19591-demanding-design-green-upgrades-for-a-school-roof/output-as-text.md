# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTC\_green\_upgrades\_calculations.xlsx

[Open the file](output/CTC_green_upgrades_calculations.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| CTC green upgrades: calculations |   |   |   |
|---|---|---|---|
| Work order FAC-26-0417. Goes with the design report. Every figure here is a live link to the tabs behind it. |   |   |   |
| Result | Value | Unit | Where it comes from |
| Money |   |   |   |
| Project total | 259027 | \$ | Cost |
| Left under \$260,000 | 972.731 | \$ | Cost |
| Living roof, with teaching plot | 104069 | \$ | Cost |
| Shop daylight | 69564 | \$ | Cost |
| Rain tank | 72963.7 | \$ | Cost |
| New closets and urinals | 12430.7 | \$ | Cost |
| Roofs |   |   |   |
| Planted area, media wing | 1832 | sf | Layout |
| Spare capacity after re-roof, classroom wing | 1 | psf | Roof loads, section 2 |
| Spare capacity after re-roof, shop | 8.5 | psf | Roof loads, section 2 |
| Spare capacity after re-roof, media wing | 29 | psf | Roof loads, section 2. LR-40 needs 27.2. |
| Highest media wing joist | 0.9772 | of allowable | Roof loads, section 4 |
| Highest shop joist | 0.8617 | of allowable | Roof loads, section 6 |
| Classroom wing today at design snow | 1.1 | of allowable | Roof loads, sections 2 and 7. Two roofs up there. |
| Water |   |   |   |
| Runoff from the two roofs | 57185.4 | gal/yr | Water, section 3 |
| Rain put to use | 49004 | gal/yr | Water, section 4 |
| Toilet and urinal water met by rain | 0.6189 |   | Water, section 3 |
| Summer garden water met by rain (June 10 to August) | 0.2925 |   | Water, section 3 |
| Net city water saved | 179862 | gal/yr | Water, section 6 |
| Share of all metered water | 0.5471 |   | Water, section 6 |
| Daylight |   |   |   |
| Class hours with south lights off (zone average over 30 fc) | 0.661 |   | Light hours |
| Class hours with north lights off | 0.628 |   | Light hours |
| Class hours with every point over 30 fc | 0.3841 |   | Light hours |
| Day-class lighting energy saved | 0.9809 |   | Light hours |
| Checks |   |   |   |
| Checks that fail | 0 | of 16 | Checks |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in. White rows come from the file named at right. Yellow cells are my assumptions, not from your files; change them and everything recalculates. |   |   |   |   |
| Roof structure |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| J-1 shop joist, allowable total load | 280 | plf | J1\_allow | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-1 spacing | 5 | ft | J1\_sp | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-1 span | 60 | ft | J1\_span | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-2 classroom joist, allowable total load | 208 | plf | J2\_allow | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-2 spacing | 4 | ft | J2\_sp | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-3 media joist, allowable total load | 395 | plf | J3\_allow | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-3A, first joist south of shop wall | 500 | plf | J3A\_allow | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-3 spacing | 5 | ft | J3\_sp | Lookout Ridge letter, 3/9/2026, sec. 1 |
| J-3 span, each bay | 36 | ft | J3\_span | Lookout Ridge letter, 3/9/2026, sec. 1 |
| Dead load that stays, shop | 9.5 | psf | D\_shop | Lookout Ridge letter, 3/9/2026, sec. 2 |
| Dead load that stays, classroom wing | 13 | psf | D\_class | Lookout Ridge letter, 3/9/2026, sec. 2 |
| Dead load that stays, media wing | 12 | psf | D\_media | Lookout Ridge letter, 3/9/2026, sec. 2 |
| Balanced roof snow, insulation as it is today | 30 | psf | Snow\_now | Lookout Ridge letter, 3/9/2026, sec. 3 |
| Balanced roof snow after R-30 re-roof | 34 | psf | Snow\_new | Lookout Ridge letter, 3/9/2026, sec. 3 |
| Media wing drift surcharge at shop wall | 54 | psf | Drift\_max | Lookout Ridge letter, 3/9/2026, sec. 3 |
| Drift length from shop wall | 11.5 | ft | Drift\_len | Lookout Ridge letter, 3/9/2026, sec. 3 |
| Roof live load, occupied roof or roof garden | 100 | psf | LL\_occ | Building code value for roof gardens and assembly use (IBC/OSSC Table 1607.1). Not in your files; Jason to confirm. |
| New roof, all three wings |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| Vapor retarder / temporary roof | 0.3 | psf | NR1 | Jacobs report 26-118, replacement roof table |
| Polyiso, two layers, 5.2 in., R-30 | 1 | psf | NR2 | Jacobs report 26-118, replacement roof table |
| 1/2 in. gypsum-fiber cover board | 2 | psf | NR3 | Jacobs report 26-118, replacement roof table |
| 80-mil PVC, white, adhered | 0.7 | psf | NR4 | Jacobs report 26-118, replacement roof table |
| New roof, total | 4 | psf | Roof\_new | Sum |
| New roof build-up above deck | 5.8 | in. | Roof\_thk | 5.2 in. insulation + 1/2 in. board + membrane and retarder, rounded |
| Required height, finished roof to top of curb | 8 | in. | Curb\_min | Jacobs report, note on curbs |
| UX-4896 factory curb height | 12 | in. | Curb\_fac | Product packet B |
| Added curb base | 3 | in. | Curb\_add | Two 2x wood plates on the deck. My detail; not in the unit price, carried in contingency. |
| Product weights |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| LR-25 saturated | 17.5 | psf | W25 | Product packet, A. Not offered where precipitation is under 15 in. a year. |
| LR-40 saturated, plants mature | 26.5 | psf | W40 | Product packet, A (ASTM E2399) |
| LR-60 saturated | 40 | psf | W60 | Product packet, A |
| Root barrier, slip sheet, drip line | 0.7 | psf | W\_acc | Product packet, A |
| Stone border, 3 in. | 30 | psf | W\_stone | Unit prices, G-6 |
| Walkway pads | 1 | psf | W\_pad | Unit prices, G-7 |
| Edge guardrail, weighted base | 14 | plf | W\_rail | Unit prices, G-12 |
| UX-4896 skylight with curb | 210 | lb | W\_sky | Product packet, B |
| Screen, curb base and deck angles, per skylight | 60 | lb | W\_skyx | My allowance. No weight given for these. |
| V-1000 tank, empty | 190 | lb | W\_tank | Product packet, D |
| V-1000 capacity | 1000 | gal | Tank\_gal | Product packet, D |
| V-1000 diameter | 64 | in. | Tank\_dia | Product packet, D |
| V-1000 height | 80 | in. | Tank\_ht | Product packet, D |
| Water |   |   |   |   |
| Item | Value | Unit | Name in formulas | Source |
| Classroom roof draining to the 8 in. leader | 7200 | sf | A\_class | EX-1 and walk-through notes (RD-1 to RD-4) |
| Shop roof draining to the 8 in. leader | 4800 | sf | A\_shop | EX-1 and walk-through notes (RD-5, RD-6) |
| Catchment | 12000 | sf | A\_catch | Media wing drains to the east drywell and is not collected |
| Gallons per cubic foot | 7.4805 | gal/cf | Gal\_cf | Conversion |
| Water weight | 8.34 | lb/gal | Lb\_gal | Conversion |
| Runoff coefficient, smooth PVC | 0.9 |   | C\_run | Usual range 0.85 to 0.95 |
| Lost each wet day: wetting and first flush | 0.02 | in. | Wet\_loss | About 150 gal off 12,000 sf |
| Female, students and staff | 64 | people | N\_f | CTC\_operating\_data.xlsx, People and fixtures |
| Male, students and staff | 76 | people | N\_m | CTC\_operating\_data.xlsx, People and fixtures |
| Closet flushes per female per day | 3 |   | Use\_f | Common planning figure, all-day occupants |
| Closet flushes per male per day | 1 |   | Use\_mc | Same |

… (41 more rows in the original file)

**Sheet: Layout**

| Layout |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Feet from the SW corner of the shop, x east and y north, same origin as CTC\_existing\_roof\_plan.dxf. These are the coordinates drawn on sheet A-1. |   |   |   |   |   |   |   |
| Living roof, LR-40 trays (2 ft x 2 ft) |   |   |   |   |   |   |   |
| Block | x west | x east | y south | y north | Area, sf | Trays | Note |
| A. North band, both bays | 12 | 78 | -30 | -10 | 1320 | 330 |   |
| B. South block, west bay | 12 | 44 | -46 | -30 | 512 | 128 |   |
| Planted area |   |   |   |   | 1832 | 458 | Trays only. No stone, pads or aisles counted. |
| Edge restraint, around the outside |   |   |   |   | 204 |   | lf. An L-shape has the perimeter of its bounding box. |
| Guardrail, walkway pads |   |   |   |   |   |   |   |
| Run | x1 | y1 | x2 | y2 | Length, lf | Type | Note |
| West edge | 8 | -50 | 8 | 0 | 50 | Rail |   |
| South edge, west bay | 8 | -50 | 44 | -50 | 36 | Rail |   |
| East edge | 80 | -30 | 80 | 0 | 30 | Rail |   |
| North aisle | 10 | -9 | 78 | -9 | 68 | Pads | From the roof hatch |
| West aisle | 10 | -10 | 10 | -46 | 36 | Pads | From the roof hatch |
| Guardrail |   |   |   |   | 116 |   |   |
| Pads |   |   |   |   | 104 |   |   |
| Skylights, UX-4896, long side north-south |   |   |   |   |   |   |   |
| Unit | x center | y center | West joist | East joist | Clear to bridging, ft | In design (1/0) | Note |
| SK-1 | 7.5 | 18 | 5 | 10 | 1.9167 | 1 | Set to 0 to see the effect of leaving one out |
| SK-2 | 27.5 | 18 | 25 | 30 | 1.9167 | 1 |   |
| SK-3 | 42.5 | 18 | 40 | 45 | 1.9167 | 1 |   |
| SK-4 | 72.5 | 18 | 70 | 75 | 1.9167 | 1 |   |
| SK-5 | 17.5 | 42 | 15 | 20 | 1.9167 | 1 |   |
| SK-6 | 62.5 | 42 | 60 | 65 | 1.9167 | 1 |   |
| Skylights in design |   |   |   |   |   | 6 |   |
| Curb is 4 ft 2 in. x 8 ft 2 in.; clear between J-1 chords is 4 ft 7 in. Bridging rows are at y = 12, 24, 36, 48. |   |   |   |   |   |   |   |
| North window band, four 16 ft x 4 ft openings, each split into four 4 ft panels for the light calculation |   |   |   |   |   |   |   |
| Opening | x west | Panel 1 center | Panel 2 center | Panel 3 center | Panel 4 center | In design (1/0) |   |
| W1 | 3.2 | 5.2 | 9.2 | 13.2 | 17.2 | 1 |   |
| W2 | 22.4 | 24.4 | 28.4 | 32.4 | 36.4 | 1 |   |
| W3 | 41.6 | 43.6 | 47.6 | 51.6 | 55.6 | 1 |   |
| W4 | 60.8 | 62.8 | 66.8 | 70.8 | 74.8 | 1 |   |
| Band area, sf |   |   |   |   |   | 256 |   |
| LED high bays, 4 x 4 |   |   |   |   |   |   |   |
| Unit | x | y |   |   |   |   |   |
| L-1 | 10 | 7.5 |   |   |   |   |   |
| L-2 | 30 | 7.5 |   |   |   |   |   |
| L-3 | 50 | 7.5 |   |   |   |   |   |
| L-4 | 70 | 7.5 |   |   |   |   |   |
| L-5 | 10 | 22.5 |   |   |   |   |   |
| L-6 | 30 | 22.5 |   |   |   |   |   |
| L-7 | 50 | 22.5 |   |   |   |   |   |
| L-8 | 70 | 22.5 |   |   |   |   |   |
| L-9 | 10 | 37.5 |   |   |   |   |   |
| L-10 | 30 | 37.5 |   |   |   |   |   |
| L-11 | 50 | 37.5 |   |   |   |   |   |
| L-12 | 70 | 37.5 |   |   |   |   |   |
| L-13 | 10 | 52.5 |   |   |   |   |   |
| L-14 | 30 | 52.5 |   |   |   |   |   |
| L-15 | 50 | 52.5 |   |   |   |   |   |
| L-16 | 70 | 52.5 |   |   |   |   |   |
| Rain tanks in Rm 118 |   |   |   |   |   |   |   |
| Tank | x center | y center |   |   |   |   |   |
| T-1, V-1000 | -19.9 | 48.9 |   |   |   |   |   |
| T-2, V-1000 | -14.1 | 48.9 |   |   |   |   |   |
| T-3, V-1000 | -8.3 | 48.9 |   |   |   |   |   |
| T-4, V-1000 | -19.9 | 57.1 |   |   |   |   |   |
| Tanks | 4 |   |   |   |   |   |   |
| Storage, gal | 4000 |   |   |   |   |   |   |

**Sheet: Roof loads**

| Roof loads |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All loads psf or plf, dead plus snow, gravity only. Allowables are Lookout Ridge Structural figures (letter 26-031). |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. What is on the roofs today (Jacobs cores, dry weights, psf) |   |   |   |   |   |   |   |   |   |   |   |   |
| Core | x | y | Layer 1 | Layer 2 | Layer 3 | Layer 4 | Layer 5 | Layer 6 | Total |   |   |   |
| C-1 | -110 | 12 | 2.1 | 0.8 | 3.6 | 1.6 | 2.7 | 3.8 | 14.6 |   |   |   |
| C-2 | -88 | 48 | 2 | 0.7 | 3.5 | 1.5 | 2.5 | 3.7 | 13.9 |   |   |   |
| C-3 | -70 | 20 | 2.2 | 0.8 | 3.7 | 1.5 | 2.6 | 3.6 | 14.4 |   |   |   |
| C-4 | -52 | 41 | 2 | 0.8 | 3.6 | 1.6 | 2.5 | 3.6 | 14.1 |   |   |   |
| C-5 | -34 | 9 | 1.9 | 0.8 | 3.4 | 1.5 | 2.6 | 3.6 | 13.8 |   |   |   |
| C-6 | -14 | 30 | 2.1 | 0.8 | 3.6 | 1.6 | 2.5 | 3.8 | 14.4 |   |   |   |
| S-1 | 12 | 50 | 2.2 | 0.7 | 5 |   |   |   | 7.9 |   |   |   |
| S-2 | 41 | 30 | 2.4 | 0.8 | 5.1 |   |   |   | 8.3 |   |   |   |
| S-3 | 70 | 10 | 2.3 | 0.8 | 5 |   |   |   | 8.1 |   |   |   |
| M-1 | 20 | -8 | 1.4 | 2.7 | 5.1 |   |   |   | 9.2 |   |   |   |
| M-2 | 38 | -30 | 1.5 | 2.8 | 5.2 |   |   |   | 9.5 |   |   |   |
| M-3 | 72 | -24 | 1.4 | 2.7 | 5.1 |   |   |   | 9.2 |   |   |   |
| The classroom wing carries two complete built-up roofs. The drawings, and the capacity letter that used them, show one (6.5 psf). |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Each roof: today, after the re-roof, and what is left |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Classroom wing | Shop | Media wing |   |   |   |   |   |   |   |   |   |
| Allowable total load, psf (plf / spacing) | 52 | 56 | 79 |   |   |   |   |   |   |   |   |   |
| Deck, joists, ceiling, services | 13 | 9.5 | 12 |   |   |   |   |   |   |   |   |   |
| Existing roofing per drawings | 6.5 | 6.5 | 7 |   |   |   |   |   |   |   |   |   |
| Existing roofing per cores, average | 14.2 | 8.1 | 9.3 |   |   |   |   |   |   |   |   |   |
| Today: dead + roofing as cored + snow | 57.2 | 47.6 | 51.3 |   |   |   |   |   |   |   |   |   |
| Today: load / allowable | 1.1 | 0.85 | 0.6494 |   |   |   |   |   |   |   |   |   |
| After re-roof: dead + new roof + snow | 51 | 47.5 | 50 |   |   |   |   |   |   |   |   |   |
| After re-roof: spare capacity, psf | 1 | 8.5 | 29 |   |   |   |   |   |   |   |   |   |
| 3. Does it fit? (added load including 0.7 psf of barrier and drip under trays, against spare capacity) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Classroom wing | Shop | Media wing | Added, psf |   |   |   |   |   |   |   |   |
| LR-25 trays (also void under 15 in. of rain) | no | no | fits | 18.2 |   |   |   |   |   |   |   |   |
| LR-40 trays | no | no | fits | 27.2 |   |   |   |   |   |   |   |   |
| LR-60 trays | no | no | no | 40.7 |   |   |   |   |   |   |   |   |
| Stone border, full joist width | no | no | no | 30 |   |   |   |   |   |   |   |   |
| People on bare roof, 100 psf in place of snow | no | no | no | 66 |   |   |   |   |   |   |   |   |
| LR-40 trays plus people, in place of snow | no | no | no | 93.2 |   |   |   |   |   |   |   |   |
| Drift strips excluded: media wing within 11.5 ft of the shop wall (section 4), and the east 12 ft of the classroom wing, which has nothing to give. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Media wing, joist by joist, after the re-roof with the living roof in place |   |   |   |   |   |   |   |   |   |   |   |   |
| Joist line and bay | y | Dead + new roof, plf | Snow, plf | Drift, plf | Trays on this joist, ft | Trays, plf | Pads, plf | Rail, plf | Total, plf | Allowable, plf | Load / allow. | Result |
| J-3A, west bay | -5 | 80 | 170 | 152.609 | 0 | 0 | 0 | 0 | 402.609 | 500 | 0.8052 | OK |
| J-3, west bay | -10 | 80 | 170 | 37.5652 | 2.5 | 68 | 2 | 0 | 357.565 | 395 | 0.9052 | OK |
| J-3, west bay | -15 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -20 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -25 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -30 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -35 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -40 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, west bay | -45 | 80 | 170 | 0 | 3.5 | 95.2 | 0 | 2.8 | 348 | 395 | 0.881 | OK |
| J-3A, east bay | -5 | 80 | 170 | 152.609 | 0 | 0 | 0 | 0 | 402.609 | 500 | 0.8052 | OK |
| J-3, east bay | -10 | 80 | 170 | 37.5652 | 2.5 | 68 | 2 | 0 | 357.565 | 395 | 0.9052 | OK |
| J-3, east bay | -15 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, east bay | -20 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, east bay | -25 | 80 | 170 | 0 | 5 | 136 | 0 | 0 | 386 | 395 | 0.9772 | OK |
| J-3, east bay | -30 | 80 | 170 | 0 | 2.5 | 68 | 0 | 0 | 318 | 395 | 0.8051 | OK |
| J-3, east bay (RTU-2 joist) | -35 | 80 | 170 | 0 | 0 | 0 | 0 | 0 | 250 | 395 | 0.6329 | OK, nothing added |
| J-3, east bay (RTU-2 joist) | -40 | 80 | 170 | 0 | 0 | 0 | 0 | 0 | 250 | 395 | 0.6329 | OK, nothing added |
| J-3, east bay | -45 | 80 | 170 | 0 | 0 | 0 | 0 | 0 | 250 | 395 | 0.6329 | OK |
| Highest joist load / allowable |   |   |   |   |   |   |   |   |   |   | 0.9772 |   |
| Load to each joist is by tributary width (half way to the next joist). Trays start on the joist at y = -10 and, in the east bay, stop on the joist at y = -30, so no tray sits on deck that spans to J-3A or to an RTU-2 joist. The two RTU-2 joists show the uniform load only; RTU-2 itself (1,250 lb) is … |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Media wing, end reactions with guardrail weight (rail posts bear near the joist ends) |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay | Uniform, plf | Tray plf | Tray start from wall, ft | Tray end, ft | Rail point load, lb | Reaction at wall, lb | Allowable, lb | Result |   |   |   |   |

… (41 more rows in the original file)

**Sheet: Water**

| Water |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Demand, what the roof sheds, what a tank can hold on to. |   |   |   |   |   |   |   |   |
| 1. Toilets and urinals, gallons per school day |   |   |   |   |   |   |   |   |
|   | Uses per day | Existing gpf | New gpf | Existing gal | New gal |   |   |   |
| Closets, 116 and 117 | 268 | 3.5 | 1.28 | 938 | 343.04 |   |   |   |
| Urinals, 117 | 152 | 1.5 | 0.125 | 228 | 19 |   |   |   |
| Total |   |   |   | 1166 | 362.04 |   |   |   |
| 2. Monthly demand and the meters |   |   |   |   |   |   |   |   |
| Month | Month no. | School days 2026-27 | Toilets today, gal | Toilets new, gal | Building meter, 3-yr avg | Garden meter, 3-yr avg | Garden June-Aug, gal | Gauge, in., 15-yr avg |
| January | 1 | 19 | 22154 | 6878.76 | 32900 | 0 | 0 | 0.858 |
| February | 2 | 18 | 20988 | 6516.72 | 27200 | 0 | 0 | 0.6207 |
| March | 3 | 17 | 19822 | 6154.68 | 26900 | 0 | 0 | 0.8853 |
| April | 4 | 21 | 24486 | 7602.84 | 32633.3 | 0 | 0 | 0.9187 |
| May | 5 | 20 | 23320 | 7240.8 | 31533.3 | 5200 | 0 | 1.4693 |
| June | 6 | 7 | 8162 | 2534.28 | 11300 | 10400 | 10400 | 1.2193 |
| July | 7 | 0 | 0 | 0 | 3100 | 14900 | 14900 | 0.5007 |
| August | 8 | 0 | 0 | 0 | 2866.67 | 13600 | 13600 | 0.514 |
| September | 9 | 19 | 22154 | 6878.76 | 29700 | 6900 | 0 | 0.5227 |
| October | 10 | 21 | 24486 | 7602.84 | 32500 | 0 | 0 | 0.7127 |
| November | 11 | 16 | 18656 | 5792.64 | 24733.3 | 0 | 0 | 0.8973 |
| December | 12 | 14 | 16324 | 5068.56 | 22366.7 | 0 | 0 | 0.9513 |
| Year |   | 172 | 200552 | 62270.9 | 277733 | 51000 | 38900 | 10.07 |
| Check: building meter per school day, Oct to Dec | 1560.78 | gal |   |   |   |   |   |   |
| The use-per-person figures put toilets and urinals at about three quarters of metered building water on a school day, which leaves a believable remainder for sinks and cleaning. January building average includes the stuck valve of January 2025. |   |   |   |   |   |   |   |   |
| 3. What the two roofs shed and what the design tank delivers, by year |   |   |   |   |   |   |   |   |
| Year | Gauge, in. | Runoff, gal | Toilet demand | Rain to toilets | Toilets met | Garden demand, Jun 10-Aug | Rain to garden | Garden met |
| 2011 | 7.72 | 42751.1 | 62270.9 | 36914.5 | 0.5928 | 35780 | 5595.13 | 0.1564 |
| 2012 | 6.68 | 36153.3 | 62270.9 | 23824.7 | 0.3826 | 35780 | 9400.59 | 0.2627 |
| 2013 | 7.79 | 44097.5 | 62270.9 | 35302.6 | 0.5669 | 35780 | 7271.05 | 0.2032 |
| 2014 | 13.9 | 82203.2 | 62270.9 | 42426.5 | 0.6813 | 35780 | 15394.8 | 0.4303 |
| 2015 | 7.14 | 38980.9 | 62270.9 | 27739.9 | 0.4455 | 35780 | 10224 | 0.2857 |
| 2016 | 7.37 | 40866 | 62270.9 | 34317.5 | 0.5511 | 35780 | 4847.36 | 0.1355 |
| 2017 | 12.88 | 73518.4 | 62270.9 | 43179.5 | 0.6934 | 35780 | 12437.7 | 0.3476 |
| 2018 | 7.75 | 42010.5 | 62270.9 | 32398.1 | 0.5203 | 35780 | 8758.57 | 0.2448 |
| 2019 | 8.68 | 49079.6 | 62270.9 | 31850.5 | 0.5115 | 35780 | 14296.8 | 0.3996 |
| 2020 | 10.22 | 55812 | 62270.9 | 42146.1 | 0.6768 | 35780 | 4754.62 | 0.1329 |
| 2021 | 11.46 | 66382 | 62270.9 | 42433 | 0.6814 | 35780 | 12353.3 | 0.3453 |
| 2022 | 11.16 | 63554.3 | 62270.9 | 46682 | 0.7497 | 35780 | 9156.13 | 0.2559 |
| 2023 | 14.01 | 81462.6 | 62270.9 | 49845.3 | 0.8005 | 35780 | 19035.7 | 0.532 |
| 2024 | 12.32 | 72239.2 | 62270.9 | 44324.2 | 0.7118 | 35780 | 15370.8 | 0.4296 |
| 2025 | 11.97 | 68671 | 62270.9 | 44696.5 | 0.7178 | 35780 | 8081.95 | 0.2259 |
| Average | 10.07 | 57185.4 | 62270.9 | 38538.7 | 0.6189 | 35780 | 10465.2 | 0.2925 |
| Driest year, 2012 | 6.68 | 36153.3 | 62270.9 | 23824.7 | 0.3826 | 35780 | 9400.59 | 0.2627 |
| 3b. Average month: rain put to use against demand, gallons |   |   |   |   |   |   |   |   |
| Month | Month no. | Toilet demand | Rain to toilets | City to toilets | Garden meter | Rain to garden | City to garden |   |
| September | 9 | 6878.76 | 2444.07 | 4434.69 | 6900 | 0 | 6900 |   |
| October | 10 | 7602.84 | 3694.16 | 3908.68 | 0 | 0 | 0 |   |
| November | 11 | 5792.64 | 3697.82 | 2094.82 | 0 | 0 | 0 |   |
| December | 12 | 5068.56 | 4052.17 | 1016.39 | 0 | 0 | 0 |   |
| January | 1 | 6878.76 | 5426.81 | 1451.95 | 0 | 0 | 0 |   |
| February | 2 | 6516.72 | 3115.67 | 3401.05 | 0 | 0 | 0 |   |
| March | 3 | 6154.68 | 4273.4 | 1881.28 | 0 | 0 | 0 |   |
| April | 4 | 7602.84 | 4576.11 | 3026.73 | 0 | 0 | 0 |   |
| May | 5 | 7240.8 | 5262.92 | 1977.88 | 5200 | 0 | 5200 |   |
| June | 6 | 2534.28 | 1995.61 | 538.666 | 10400 | 4285.28 | 6114.72 |   |
| July | 7 | 0 | 0 | 0 | 14900 | 3348.72 | 11551.3 |   |
| August | 8 | 0 | 0 | 0 | 13600 | 2831.23 | 10768.8 |   |
| 4. Tank size: gallons of rain put to use per year, toilets and summer garden together |   |   |   |   |   |   |   |   |
| Tank | Size, gal | Used, gal/yr | Share of runoff | Gain over size above, gal/yr |   |   |   |   |
| 2 x V-1000 | 2000 | 40913.6 | 0.7155 |   |   |   |   |   |

… (27 more rows in the original file)

**Sheet: Rain daily**

| Daily rain tank simulation, 2011 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bus barn gauge. Trace and missing (19 days, gauge down) count as zero. Each day: yesterday's water plus today's runoff, capped at tank size; toilets draw first, then garden. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | DESIGN TANK |   |   |   | 2000 |   | 3000 |   | 5000 |
| Date | Year | Month | Gauge, in. | Runoff, gal | Toilet demand | Garden demand | Available | To toilets | To garden | End of day | Served | End | Served | End | Served |
| 2011-01-01 | 2011 | 1 | T | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-02 | 2011 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-03 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-04 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-05 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-06 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-07 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-08 | 2011 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-09 | 2011 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-10 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-11 | 2011 | 1 | T | 0 | 327.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-12 | 2011 | 1 | 0.15 | 875.218 | 327.56 | 0 | 875.218 | 327.56 | 0 | 547.659 | 327.56 | 547.659 | 327.56 | 547.659 | 327.56 |
| 2011-01-13 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 547.659 | 327.56 | 0 | 220.099 | 327.56 | 220.099 | 327.56 | 220.099 | 327.56 |
| 2011-01-14 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 220.099 | 220.099 | 0 | 0 | 220.099 | 0 | 220.099 | 0 | 220.099 |
| 2011-01-15 | 2011 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-16 | 2011 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-01-17 | 2011 | 1 | 0.07 | 336.623 | 327.56 | 0 | 336.623 | 327.56 | 0 | 9.0625 | 327.56 | 9.0625 | 327.56 | 9.0625 | 327.56 |
| 2011-01-18 | 2011 | 1 | 0.09 | 471.272 | 327.56 | 0 | 480.334 | 327.56 | 0 | 152.774 | 327.56 | 152.774 | 327.56 | 152.774 | 327.56 |
| 2011-01-19 | 2011 | 1 | 0.21 | 1279.17 | 327.56 | 0 | 1431.94 | 327.56 | 0 | 1104.38 | 327.56 | 1104.38 | 327.56 | 1104.38 | 327.56 |
| 2011-01-20 | 2011 | 1 | 0.02 | 0 | 327.56 | 0 | 1104.38 | 327.56 | 0 | 776.819 | 327.56 | 776.819 | 327.56 | 776.819 | 327.56 |
| 2011-01-21 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 776.819 | 327.56 | 0 | 449.26 | 327.56 | 449.26 | 327.56 | 449.26 | 327.56 |
| 2011-01-22 | 2011 | 1 | 0.26 | 1615.79 | 0 | 0 | 2065.05 | 0 | 0 | 2065.05 | 0 | 2000 | 0 | 2065.05 | 0 |
| 2011-01-23 | 2011 | 1 | 0 | 0 | 0 | 0 | 2065.05 | 0 | 0 | 2065.05 | 0 | 2000 | 0 | 2065.05 | 0 |
| 2011-01-24 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 2065.05 | 327.56 | 0 | 1737.49 | 327.56 | 1672.44 | 327.56 | 1737.49 | 327.56 |
| 2011-01-25 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 1737.49 | 327.56 | 0 | 1409.93 | 327.56 | 1344.88 | 327.56 | 1409.93 | 327.56 |
| 2011-01-26 | 2011 | 1 | 0.05 | 201.974 | 327.56 | 0 | 1611.9 | 327.56 | 0 | 1284.34 | 327.56 | 1219.29 | 327.56 | 1284.34 | 327.56 |
| 2011-01-27 | 2011 | 1 | 0.03 | 67.3245 | 327.56 | 0 | 1351.67 | 327.56 | 0 | 1024.11 | 327.56 | 959.058 | 327.56 | 1024.11 | 327.56 |
| 2011-01-28 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 1024.11 | 327.56 | 0 | 696.545 | 327.56 | 631.498 | 327.56 | 696.545 | 327.56 |
| 2011-01-29 | 2011 | 1 | 0 | 0 | 0 | 0 | 696.545 | 0 | 0 | 696.545 | 0 | 631.498 | 0 | 696.545 | 0 |
| 2011-01-30 | 2011 | 1 | 0 | 0 | 0 | 0 | 696.545 | 0 | 0 | 696.545 | 0 | 631.498 | 0 | 696.545 | 0 |
| 2011-01-31 | 2011 | 1 | 0 | 0 | 327.56 | 0 | 696.545 | 327.56 | 0 | 368.986 | 327.56 | 303.938 | 327.56 | 368.986 | 327.56 |
| 2011-02-01 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 368.986 | 325.836 | 0 | 43.1495 | 303.938 | 0 | 325.836 | 43.1495 | 325.836 |
| 2011-02-02 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 43.1495 | 43.1495 | 0 | 0 | 0 | 0 | 43.1495 | 0 | 43.1495 |
| 2011-02-03 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-04 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-05 | 2011 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-06 | 2011 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-07 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-08 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-09 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-10 | 2011 | 2 | 0.15 | 875.218 | 325.836 | 0 | 875.218 | 325.836 | 0 | 549.383 | 325.836 | 549.383 | 325.836 | 549.383 | 325.836 |
| 2011-02-11 | 2011 | 2 | 0.09 | 471.272 | 325.836 | 0 | 1020.65 | 325.836 | 0 | 694.818 | 325.836 | 694.818 | 325.836 | 694.818 | 325.836 |
| 2011-02-12 | 2011 | 2 | 0 | 0 | 0 | 0 | 694.818 | 0 | 0 | 694.818 | 0 | 694.818 | 0 | 694.818 | 0 |
| 2011-02-13 | 2011 | 2 | 0 | 0 | 0 | 0 | 694.818 | 0 | 0 | 694.818 | 0 | 694.818 | 0 | 694.818 | 0 |
| 2011-02-14 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 694.818 | 325.836 | 0 | 368.982 | 325.836 | 368.982 | 325.836 | 368.982 | 325.836 |
| 2011-02-15 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 368.982 | 325.836 | 0 | 43.146 | 325.836 | 43.146 | 325.836 | 43.146 | 325.836 |
| 2011-02-16 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 43.146 | 43.146 | 0 | 0 | 43.146 | 0 | 43.146 | 0 | 43.146 |
| 2011-02-17 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-18 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-19 | 2011 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-20 | 2011 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-21 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2011-02-22 | 2011 | 2 | 0.22 | 1346.49 | 325.836 | 0 | 1346.49 | 325.836 | 0 | 1020.65 | 325.836 | 1020.65 | 325.836 | 1020.65 | 325.836 |
| 2011-02-23 | 2011 | 2 | T | 0 | 325.836 | 0 | 1020.65 | 325.836 | 0 | 694.818 | 325.836 | 694.818 | 325.836 | 694.818 | 325.836 |
| 2011-02-24 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 694.818 | 325.836 | 0 | 368.982 | 325.836 | 368.982 | 325.836 | 368.982 | 325.836 |
| 2011-02-25 | 2011 | 2 | 0 | 0 | 325.836 | 0 | 368.982 | 325.836 | 0 | 43.146 | 325.836 | 43.146 | 325.836 | 43.146 | 325.836 |

… (5,423 more rows and more columns in the original file)

**Sheet: Daylight grid**

| Shop daylight, point by point |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Light at bench height (3 ft) on a 10 ft grid, per 1 footcandle outdoors. Multiply by the outdoor reading for the hour. Method: each source is a diffusing surface; direct light by the inverse-square cosine law, plus one uniform reflected term. |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Reflected term, skylights | 0.0022 |
| A. Skylights |   |   |   |   |   |   |   |   | Reflected term, window band | 0.0012 |
| y \\ x | 5 | 15 | 25 | 35 | 45 | 55 | 65 | 75 | Reflected term, LEDs (fc) | 7.4461 |
| 55 | 0.0061 | 0.0088 | 0.008 | 0.006 | 0.0059 | 0.0079 | 0.0086 | 0.006 |   |   |
| 45 | 0.0098 | 0.0179 | 0.0147 | 0.0089 | 0.0087 | 0.0142 | 0.0174 | 0.0095 |   |   |
| 35 | 0.0118 | 0.0184 | 0.0168 | 0.0126 | 0.0117 | 0.0147 | 0.0168 | 0.0111 |   |   |
| 25 | 0.0167 | 0.0193 | 0.0214 | 0.0211 | 0.0187 | 0.0141 | 0.0155 | 0.0155 |   |   |
| 15 | 0.0186 | 0.0199 | 0.0232 | 0.0239 | 0.0211 | 0.0135 | 0.0153 | 0.0172 |   |   |
| 5 | 0.0097 | 0.011 | 0.0123 | 0.0127 | 0.0112 | 0.0087 | 0.0087 | 0.0088 |   |   |
| B. North window band |   |   |   |   |   |   |   |   |   |   |
| y \\ x | 5 | 15 | 25 | 35 | 45 | 55 | 65 | 75 |   |   |
| 55 | 0.0072 | 0.0095 | 0.0097 | 0.0099 | 0.0099 | 0.0097 | 0.0095 | 0.0072 |   |   |
| 45 | 0.0057 | 0.0074 | 0.0079 | 0.0081 | 0.0081 | 0.0079 | 0.0074 | 0.0057 |   |   |
| 35 | 0.0034 | 0.0041 | 0.0045 | 0.0047 | 0.0047 | 0.0045 | 0.0041 | 0.0034 |   |   |
| 25 | 0.0024 | 0.0027 | 0.003 | 0.003 | 0.003 | 0.003 | 0.0027 | 0.0024 |   |   |
| 15 | 0.002 | 0.0021 | 0.0022 | 0.0023 | 0.0023 | 0.0022 | 0.0021 | 0.002 |   |   |
| 5 | 0.0017 | 0.0018 | 0.0019 | 0.0019 | 0.0019 | 0.0019 | 0.0018 | 0.0017 |   |   |
| C. LEDs at full output, footcandles |   |   |   |   |   |   |   |   |   |   |
| y \\ x | 5 | 15 | 25 | 35 | 45 | 55 | 65 | 75 |   |   |
| 55 | 34.712 | 40.7687 | 42.5961 | 43.1629 | 43.1629 | 42.5961 | 40.7687 | 34.712 |   |   |
| 45 | 40.1541 | 47.9468 | 50.316 | 51.0371 | 51.0371 | 50.316 | 47.9468 | 40.1541 |   |   |
| 35 | 43.3207 | 51.7261 | 54.3277 | 55.1258 | 55.1258 | 54.3277 | 51.7261 | 43.3207 |   |   |
| 25 | 43.3207 | 51.7261 | 54.3277 | 55.1258 | 55.1258 | 54.3277 | 51.7261 | 43.3207 |   |   |
| 15 | 40.1541 | 47.9468 | 50.316 | 51.0371 | 51.0371 | 50.316 | 47.9468 | 40.1541 |   |   |
| 5 | 34.712 | 40.7687 | 42.5961 | 43.1629 | 43.1629 | 42.5961 | 40.7687 | 34.712 |   |   |
| D. Averages by lighting zone (north: y 30 to 60, south: y 0 to 30) |   |   |   |   |   |   |   |   |   |   |
|   | Sky, avg | Window, avg | LED avg, fc | LED min, fc |   |   |   |   |   |   |
| North | 0.0114 | 0.0068 | 46.2662 | 34.712 |   |   |   |   |   |   |
| South | 0.0158 | 0.0022 | 46.2662 | 34.712 |   |   |   |   |   |   |
| All | 0.0136 | 0.0045 | 46.2662 | 34.712 |   |   |   |   |   |   |
| E. Example hour. Type any outdoor reading to see the floor |   |   |   |   |   |   |   |   |   |   |
| Outdoor, total | 4040 | fc. March, 2 to 3 pm, average of all days |   |   |   |   |   |   |   |   |
| Overcast | 1960 | fc. Same hour, overcast days, used for the window band |   |   |   |   |   |   |   |   |
| Footcandles at bench height, lights off |   |   |   |   |   |   |   |   |   |   |
| y \\ x | 5 | 15 | 25 | 35 | 45 | 55 | 65 | 75 |   |   |
| 55 | 38.9406 | 54.1405 | 51.4441 | 43.6508 | 43.3751 | 50.7833 | 53.4337 | 38.4015 |   |   |
| 45 | 50.8056 | 86.7767 | 75.042 | 51.9889 | 51.0182 | 72.8188 | 84.7421 | 49.5511 |   |   |
| 35 | 54.3896 | 82.22 | 76.5672 | 60.1429 | 56.5354 | 68.0507 | 76.0716 | 51.5985 |   |   |
| 25 | 72.1589 | 83.4708 | 92.1678 | 91.032 | 81.3767 | 62.7492 | 68.1224 | 67.1879 |   |   |
| 15 | 78.9619 | 84.5458 | 98.2214 | 101.146 | 89.7501 | 58.9043 | 65.9152 | 73.4065 |   |   |
| 5 | 42.3955 | 48.1387 | 53.2482 | 54.8405 | 49.0718 | 38.6416 | 38.8383 | 38.7337 |   |   |

**Sheet: Light hours**

| Shop lights through the school year, 8:00 to 3:30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outdoor light from CTC\_operating\_data.xlsx, Exterior light. Overcast days and all other days are run separately; "other days" is the average with the overcast days taken out. The 3 to 4 pm hour counts half. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Hour from | School hours | All days, fc | Overcast, fc | Share overcast | Other days, fc | North avg, overcast | North avg, other | South avg, overcast | South avg, other | Darkest point, overcast | Darkest point, other | Hours north off | Hours south off | Hours whole floor over 30 |
| 9 | 8 | 19 | 2640 | 980 | 0.2 | 3055 | 17.8298 | 41.3838 | 17.6391 | 50.3248 | 10.2552 | 25.4236 | 15.2 | 15.2 | 0 |
| 9 | 9 | 19 | 4050 | 1510 | 0.2 | 4685 | 27.4725 | 63.5129 | 27.1787 | 77.1917 | 15.8014 | 39.0397 | 15.2 | 15.2 | 15.2 |
| 9 | 10 | 19 | 5170 | 1920 | 0.2 | 5982.5 | 34.9319 | 81.0466 | 34.5583 | 98.5513 | 20.0919 | 49.7927 | 19 | 19 | 15.2 |
| 9 | 11 | 19 | 5920 | 2210 | 0.2 | 6847.5 | 40.2081 | 92.8498 | 39.7781 | 112.829 | 23.1266 | 57.0814 | 19 | 19 | 15.2 |
| 9 | 12 | 19 | 6260 | 2330 | 0.2 | 7242.5 | 42.3913 | 98.1546 | 41.938 | 119.32 | 24.3823 | 60.3202 | 19 | 19 | 15.2 |
| 9 | 13 | 19 | 6150 | 2290 | 0.2 | 7115 | 41.6635 | 96.4337 | 41.218 | 117.222 | 23.9637 | 59.2657 | 19 | 19 | 15.2 |
| 9 | 14 | 19 | 5610 | 2090 | 0.2 | 6490 | 38.0248 | 87.9706 | 37.6182 | 106.927 | 21.8708 | 54.068 | 19 | 19 | 15.2 |
| 9 | 15 | 9.5 | 4670 | 1740 | 0.2 | 5402.5 | 31.657 | 73.2312 | 31.3185 | 89.0106 | 18.2083 | 45.0096 | 9.5 | 9.5 | 7.6 |
| 10 | 8 | 21 | 1300 | 570 | 0.37 | 1728.73 | 10.3704 | 23.5235 | 10.2595 | 28.512 | 5.9648 | 14.4977 | 0 | 0 | 0 |
| 10 | 9 | 21 | 2440 | 1070 | 0.37 | 3244.6 | 19.4672 | 44.1519 | 19.2591 | 53.5137 | 11.197 | 27.2116 | 13.23 | 13.23 | 0 |
| 10 | 10 | 21 | 3340 | 1460 | 0.37 | 4444.13 | 26.5628 | 60.4366 | 26.2787 | 73.2851 | 15.2782 | 37.2315 | 13.23 | 13.23 | 13.23 |
| 10 | 11 | 21 | 3920 | 1710 | 0.37 | 5217.94 | 31.1112 | 70.9309 | 30.7785 | 86.036 | 17.8943 | 43.6839 | 21 | 21 | 13.23 |
| 10 | 12 | 21 | 4140 | 1810 | 0.37 | 5508.41 | 32.9306 | 74.9124 | 32.5784 | 90.8363 | 18.9408 | 46.1503 | 21 | 21 | 13.23 |
| 10 | 13 | 21 | 4000 | 1740 | 0.37 | 5327.3 | 31.657 | 72.3776 | 31.3185 | 87.8261 | 18.2083 | 44.5574 | 21 | 21 | 13.23 |
| 10 | 14 | 21 | 3490 | 1520 | 0.37 | 4646.98 | 27.6544 | 63.1498 | 27.3587 | 76.6153 | 15.9061 | 38.8832 | 13.23 | 13.23 | 13.23 |
| 10 | 15 | 10.5 | 2650 | 1160 | 0.37 | 3525.08 | 21.1047 | 47.9514 | 20.879 | 58.134 | 12.1388 | 29.5459 | 6.615 | 6.615 | 0 |
| 11 | 8 | 16 | 1090 | 630 | 0.58 | 1725.24 | 11.462 | 23.8944 | 11.3394 | 28.5918 | 6.5926 | 14.9087 | 0 | 0 | 0 |
| 11 | 9 | 16 | 1730 | 1000 | 0.58 | 2738.1 | 18.1937 | 37.9234 | 17.9991 | 45.3778 | 10.4645 | 23.6623 | 6.72 | 6.72 | 0 |
| 11 | 10 | 16 | 2150 | 1240 | 0.58 | 3406.67 | 22.5602 | 47.1547 | 22.3189 | 56.4485 | 12.976 | 29.4099 | 6.72 | 6.72 | 0 |
| 11 | 11 | 16 | 2310 | 1330 | 0.58 | 3663.33 | 24.1976 | 50.684 | 23.9388 | 60.6938 | 13.9178 | 31.6011 | 6.72 | 6.72 | 6.72 |
| 11 | 12 | 16 | 2210 | 1270 | 0.58 | 3508.1 | 23.106 | 48.5113 | 22.8589 | 58.1137 | 13.2899 | 30.2357 | 6.72 | 6.72 | 6.72 |
| 11 | 13 | 16 | 1840 | 1060 | 0.58 | 2917.14 | 19.2853 | 40.3663 | 19.0791 | 48.333 | 11.0924 | 25.1707 | 6.72 | 6.72 | 0 |
| 11 | 14 | 16 | 1240 | 710 | 0.58 | 1971.9 | 12.9175 | 27.2418 | 12.7794 | 32.6571 | 7.4298 | 16.9677 | 0 | 6.72 | 0 |
| 11 | 15 | 8 | 460 | 270 | 0.58 | 722.381 | 4.9123 | 10.0474 | 4.8598 | 11.9857 | 2.8254 | 6.2872 | 0 | 0 | 0 |
| 12 | 8 | 14 | 560 | 370 | 0.65 | 912.857 | 6.7317 | 12.8938 | 6.6597 | 15.2108 | 3.8719 | 8.1524 | 0 | 0 | 0 |
| 12 | 9 | 14 | 1140 | 740 | 0.65 | 1882.86 | 13.4633 | 26.4363 | 13.3194 | 31.3218 | 7.7437 | 16.6483 | 0 | 4.9 | 0 |
| 12 | 10 | 14 | 1530 | 990 | 0.65 | 2532.86 | 18.0118 | 35.5252 | 17.8191 | 42.1224 | 10.3599 | 22.3563 | 4.9 | 4.9 | 0 |
| 12 | 11 | 14 | 1700 | 1110 | 0.65 | 2795.71 | 20.195 | 39.3301 | 19.979 | 46.5326 | 11.6156 | 24.8006 | 4.9 | 4.9 | 0 |
| 12 | 12 | 14 | 1640 | 1070 | 0.65 | 2698.57 | 19.4672 | 37.9537 | 19.2591 | 44.9125 | 11.197 | 23.9286 | 4.9 | 4.9 | 0 |
| 12 | 13 | 14 | 1360 | 880 | 0.65 | 2251.43 | 16.0104 | 31.578 | 15.8392 | 37.4421 | 9.2088 | 19.8722 | 4.9 | 4.9 | 0 |
| 12 | 14 | 14 | 870 | 570 | 0.65 | 1427.14 | 10.3704 | 20.1001 | 10.2595 | 23.7613 | 5.9648 | 12.6844 | 0 | 0 | 0 |
| 12 | 15 | 7 | 240 | 160 | 0.65 | 388.571 | 2.911 | 5.5056 | 2.8799 | 6.4803 | 1.6743 | 3.4882 | 0 | 0 | 0 |
| 1 | 8 | 19 | 570 | 350 | 0.62 | 928.947 | 6.3678 | 12.9396 | 6.2997 | 15.4193 | 3.6626 | 8.1051 | 0 | 0 | 0 |
| 1 | 9 | 19 | 1240 | 760 | 0.62 | 2023.16 | 13.8272 | 28.1657 | 13.6793 | 33.5768 | 7.953 | 17.6358 | 0 | 7.22 | 0 |
| 1 | 10 | 19 | 1720 | 1050 | 0.62 | 2813.16 | 19.1034 | 39.1175 | 18.8991 | 46.6726 | 10.9877 | 24.4735 | 7.22 | 7.22 | 0 |
| 1 | 11 | 19 | 1970 | 1210 | 0.62 | 3210 | 22.0144 | 44.717 | 21.7789 | 53.2832 | 12.6621 | 28.0115 | 7.22 | 7.22 | 0 |
| 1 | 12 | 19 | 1980 | 1210 | 0.62 | 3236.32 | 22.0144 | 45.0157 | 21.7789 | 53.6977 | 12.6621 | 28.1697 | 7.22 | 7.22 | 0 |
| 1 | 13 | 19 | 1740 | 1060 | 0.62 | 2849.47 | 19.2853 | 39.5982 | 19.0791 | 47.2671 | 11.0924 | 24.7639 | 7.22 | 7.22 | 0 |
| 1 | 14 | 19 | 1260 | 770 | 0.62 | 2059.47 | 14.0091 | 28.6464 | 13.8593 | 34.1713 | 8.0577 | 17.9262 | 0 | 7.22 | 0 |
| 1 | 15 | 9.5 | 600 | 370 | 0.62 | 975.263 | 6.7317 | 13.6022 | 6.6597 | 16.1939 | 3.8719 | 8.5276 | 0 | 0 | 0 |
| 2 | 8 | 18 | 1270 | 680 | 0.56 | 2020.91 | 12.3717 | 27.5928 | 12.2394 | 33.3616 | 7.1159 | 17.0463 | 0 | 7.92 | 0 |
| 2 | 9 | 18 | 2090 | 1120 | 0.56 | 3324.55 | 20.3769 | 45.4014 | 20.159 | 54.8853 | 11.7203 | 28.0522 | 7.92 | 7.92 | 0 |
| 2 | 10 | 18 | 2690 | 1440 | 0.56 | 4280.91 | 26.1989 | 58.447 | 25.9187 | 70.6691 | 15.0689 | 36.1062 | 7.92 | 7.92 | 7.92 |
| 2 | 11 | 18 | 3010 | 1610 | 0.56 | 4791.82 | 29.2918 | 65.4097 | 28.9786 | 79.099 | 16.8479 | 40.4019 | 7.92 | 7.92 | 7.92 |
| 2 | 12 | 18 | 3040 | 1630 | 0.56 | 4834.55 | 29.6557 | 66.0315 | 29.3386 | 79.817 | 17.0572 | 40.8028 | 7.92 | 7.92 | 7.92 |
| 2 | 13 | 18 | 2770 | 1490 | 0.56 | 4399.09 | 27.1086 | 60.1306 | 26.8187 | 72.6431 | 15.5921 | 37.1767 | 7.92 | 7.92 | 7.92 |
| 2 | 14 | 18 | 2230 | 1190 | 0.56 | 3553.64 | 21.6505 | 48.4809 | 21.419 | 58.6513 | 12.4528 | 29.9336 | 7.92 | 7.92 | 0 |
| 2 | 15 | 9 | 1440 | 770 | 0.56 | 2292.73 | 14.0091 | 31.2941 | 13.8593 | 37.8455 | 8.0577 | 19.3286 | 3.96 | 3.96 | 0 |
| 3 | 8 | 17 | 1340 | 650 | 0.5 | 2030 | 11.8259 | 27.4907 | 11.6994 | 33.4374 | 6.8019 | 16.885 | 0 | 8.5 | 0 |
| 3 | 9 | 17 | 2460 | 1190 | 0.5 | 3730 | 21.6505 | 50.4828 | 21.419 | 61.4294 | 12.4528 | 30.994 | 8.5 | 8.5 | 8.5 |
| 3 | 10 | 17 | 3380 | 1640 | 0.5 | 5120 | 29.8376 | 69.3402 | 29.5186 | 84.336 | 17.1618 | 42.5911 | 8.5 | 8.5 | 8.5 |
| 3 | 11 | 17 | 4030 | 1950 | 0.5 | 6110 | 35.4777 | 82.6992 | 35.0983 | 100.627 | 20.4058 | 50.7753 | 17 | 17 | 8.5 |
| 3 | 12 | 17 | 4370 | 2120 | 0.5 | 6620 | 38.5706 | 89.6515 | 38.1581 | 109.043 | 22.1848 | 55.0656 | 17 | 17 | 8.5 |
| 3 | 13 | 17 | 4370 | 2120 | 0.5 | 6620 | 38.5706 | 89.6515 | 38.1581 | 109.043 | 22.1848 | 55.0656 | 17 | 17 | 8.5 |
| 3 | 14 | 17 | 4040 | 1960 | 0.5 | 6120 | 35.6596 | 82.8811 | 35.2783 | 100.807 | 20.5104 | 50.9074 | 17 | 17 | 8.5 |
| 3 | 15 | 8.5 | 3390 | 1640 | 0.5 | 5140 | 29.8376 | 69.5673 | 29.5186 | 84.651 | 17.1618 | 42.7113 | 4.25 | 4.25 | 4.25 |
| 4 | 8 | 21 | 2660 | 1210 | 0.44 | 3799.29 | 22.0144 | 51.4062 | 21.7789 | 62.5657 | 12.6621 | 31.5545 | 11.76 | 11.76 | 11.76 |

… (40 more rows and more columns in the original file)

**Sheet: Cost**

| Cost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Powder Basin unit prices of June 2, 2026, marked up 12%, 15% and 4% one on the other. Re-roofing (line 4407) is not in here. |   |   |   |   |   |   |   |
| Item | Description | Unit | Quantity | Unit price \$ | Amount \$ | With markups \$ | Note |
| Living roof |   |   |   |   |   |   |   |
| G-2 | LR-40 trays, planted | sf | 1832 | 23.5 | 43052 | 57669 | Trays on the media wing roof |
| G-4 | Root barrier and slip sheet under trays | sf | 1832 | 2.1 | 3847.2 | 5153.4 |   |
| G-5 | Aluminum edge restraint | lf | 204 | 11 | 2244 | 3005.88 |   |
| G-7 | Membrane walkway pads | lf | 104 | 9 | 936 | 1253.79 | Hatch to both blocks |
| G-8 | Drip irrigation with controller and winter blow-out, one zone | ls | 1 | 6800 | 6800 | 9108.74 | City water, winter blow-out |
| G-9 | Electronic leak test of membrane before planting | ls | 1 | 2900 | 2900 | 3884.61 | Before any tray goes up |
| G-10 | Roof hatch rail, ladder post and grab bar | ls | 1 | 5200 | 5200 | 6965.5 | Existing hatch, Rm 131 |
| G-12 | Roof-edge guardrail, 42 in., weighted base | lf | 116 | 88 | 10208 | 13673.8 | West, south (west bay) and east edges |
| G-2 | LR-40 trays, planted | sf | 64 | 23.5 | 1504 | 2014.64 | Teaching plot on the ground by the garden, 16 trays. Not counted for the Rice Fund. |
| ALW-1 | Roof camera, mount and cable | ls | 1 | 1000 | 1000 | 1339.52 | My allowance, not a quote: camera on the shop wall over the living roof |
|   | Living roof, subtotal |   |   |   | 77691.2 | 104069 |   |
| Shop daylight |   |   |   |   |   |   |   |
| D-3 | Take off metal cover panels, clean steel sash, fit TW-40 panels | sf | 256 | 52 | 13312 | 17831.7 | Four openings, 16 ft x 4 ft |
| D-1 | UX-4896 skylight with curb, deck angles, flashing | ea | 6 | 4150 | 24900 | 33354 |   |
| D-2 | Fall-protection screen for D-1 | ea | 6 | 340 | 2040 | 2732.62 |   |
| D-5 | HB-150 LED high bay, replace existing | ea | 16 | 430 | 6880 | 9215.9 | 16 replace 24; take down the other 8 |
| D-6 | PC-2 controller, two zones, wiring and setup | ls | 1 | 4800 | 4800 | 6429.7 | North and south zones |
|   | Shop daylight, subtotal |   |   |   | 51932 | 69564 |   |
| Rain tank |   |   |   |   |   |   |   |
| R-2 | V-1000 tank, set | ea | 4 | 1480 | 5920 | 7929.96 | Largest size that fits the 6 ft x 7 ft doors |
| R-6 | Manifold, flexible connectors, overflow to storm line | ls | 1 | 2600 | 2600 | 3482.75 |   |
| R-8 | Pump, filters, UV, controls, on one skid | ls | 1 | 18400 | 18400 | 24647.2 |   |
| R-9 | Make-up water with air gap | ls | 1 | 3100 | 3100 | 4152.51 | City water tops up the tank when rain runs out |
| R-10 | Intercept leaders in Rm 118, strainer and first-flush | ls | 1 | 7900 | 7900 | 10582.2 |   |
| R-11 | Separate purple supply to fixtures in 116 and 117 | ls | 1 | 11600 | 11600 | 15538.4 |   |
| R-12 | Branch to garden valve box | ls | 1 | 4300 | 4300 | 5759.94 | Summer rain to the garden |
| R-13 | Signs and pipe labels | ls | 1 | 650 | 650 | 870.688 |   |
|   | Rain tank, subtotal |   |   |   | 54470 | 72963.7 |   |
| New closets and urinals |   |   |   |   |   |   |   |
| P-1 | FV-128 closet and valve, replace existing | ea | 8 | 815 | 6520 | 8733.67 | 5 in girls, 3 in boys |
| P-2 | UR-012 urinal and valve, replace existing | ea | 4 | 690 | 2760 | 3697.08 | Boys |
|   | New closets and urinals, subtotal |   |   |   | 9280 | 12430.7 |   |
| Total |   |   |   |   |   |   |   |
|   | Sum of unit prices |   |   |   | 193373 |   |   |
|   | Contractor overhead and profit, 12% |   |   |   | 23204.8 |   |   |
|   | Design contingency, 15% |   |   |   | 32486.7 |   |   |
|   | Escalation to summer 2027, 4% |   |   |   | 9962.59 |   |   |
|   | Project total |   |   |   | 259027 | 259027 | Both routes agree |
|   | Ceiling |   |   |   | 260000 |   |   |
|   | Left under the ceiling |   |   |   | 972.731 |   |   |
|   | From the Rice Family Fund |   |   |   | 60000 |   |   |
|   | From capital reserve |   |   |   | 199027 |   |   |
| What was asked for and not bought, with markups |   |   |   |   |   |   |   |
|   | Item | Unit | Quantity | Unit price \$ | Amount \$ | With markups \$ | Note |
|   | Strengthen the classroom wing for 3,000 sf of living roof (S-1) | sf | 3000 | 34 | 102000 | 136631 | Joists only. Trays, rail and drip are extra. |
|   | Same, plus 3,000 sf of LR-40 trays and barrier | sf | 3000 | 59.6 | 178800 | 239506 | Would leave almost nothing for daylight or rain |
|   | Three more skylights with screens | ea | 3 | 4490 | 13470 | 18043.3 | About the same money as the window band |
|   | Window band | sf | 256 | 52 | 13312 | 17831.7 |   |
|   | One skylight with screen | ea | 1 | 4490 | 4490 | 6014.44 | What each one comes off the total if bids run high |
|   | Garden branch | ls | 1 | 4300 | 4300 | 5759.94 | First thing to drop if bids run high |

**Sheet: Unit prices**

| Powder Basin unit prices |   |   |   |
|---|---|---|---|
| Copied from Powder\_Basin\_unit\_prices\_2026-06.xlsx, OC-2025-07. Before markups. |   |   |   |
| Item | Description | Unit | Price \$ |
| G-1 | LR-25 trays, planted | sf | 16.8 |
| G-2 | LR-40 trays, planted | sf | 23.5 |
| G-3 | LR-60 trays, planted | sf | 34.25 |
| G-4 | Root barrier and slip sheet under trays | sf | 2.1 |
| G-5 | Aluminum edge restraint | lf | 11 |
| G-6 | Washed stone border, 3 in. deep | sf | 4.6 |
| G-7 | Membrane walkway pads | lf | 9 |
| G-8 | Drip irrigation with controller and winter blow-out, one zone | ls | 6800 |
| G-9 | Electronic leak test of membrane before planting | ls | 2900 |
| G-10 | Roof hatch rail, ladder post and grab bar | ls | 5200 |
| G-11 | Roof anchor for fall arrest | ea | 1650 |
| G-12 | Roof-edge guardrail, 42 in., weighted base | lf | 88 |
| S-1 | Reinforce existing open-web joists from below, ceiling out and back | sf | 34 |
| D-1 | UX-4896 skylight with curb, deck angles, flashing | ea | 4150 |
| D-2 | Fall-protection screen for D-1 | ea | 340 |
| D-3 | Take off metal cover panels, clean steel sash, fit TW-40 panels | sf | 52 |
| D-4 | New opening in masonry wall with lintel, TW-40 panel | sf | 148 |
| D-5 | HB-150 LED high bay, replace existing | ea | 430 |
| D-6 | PC-2 controller, two zones, wiring and setup | ls | 4800 |
| R-1 | V-500 tank, set | ea | 940 |
| R-2 | V-1000 tank, set | ea | 1480 |
| R-3 | V-1550 tank, set | ea | 1890 |
| R-4 | V-2500 tank, set | ea | 2750 |
| R-5 | V-5000 tank, set | ea | 5900 |
| R-6 | Manifold, flexible connectors, overflow to storm line | ls | 2600 |
| R-7 | Concrete pad outdoors, per tank up to V-5000 | ea | 2850 |
| R-8 | Pump, filters, UV, controls, on one skid | ls | 18400 |
| R-9 | Make-up water with air gap | ls | 3100 |
| R-10 | Intercept leaders in Rm 118, strainer and first-flush | ls | 7900 |
| R-11 | Separate purple supply to fixtures in 116 and 117 | ls | 11600 |
| R-12 | Branch to garden valve box | ls | 4300 |
| R-13 | Signs and pipe labels | ls | 650 |
| R-14 | Haul 20,000 gal fiberglass tank from Haines | ls | 4200 |
| R-15 | Excavate, shore and backfill for R-14 | ls | 19500 |
| R-16 | Dewatering during R-15 | week | 5500 |
| R-17 | Concrete deadmen and straps for R-14 | ls | 17800 |
| R-18 | Pump vault and trench to building for R-14 | ls | 18500 |
| R-19 | Patch paving over R-14 | ls | 6800 |
| P-1 | FV-128 closet and valve, replace existing | ea | 815 |
| P-2 | UR-012 urinal and valve, replace existing | ea | 690 |
| P-3 | Lavatory faucet, 0.35 gpm | ea | 265 |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Every limit the design has to live inside. |   |   |   |   |
| Check | Design | Limit | Result | Source |
| Total cost, \$ | 259027 | 260000 | OK | Business Office |
| Planted area, sf | 1832 | 1800 | OK | Rice Fund, term 1 |
| Media wing, highest joist load / allowable | 0.9772 | 1 | OK | Roof loads, section 4 |
| Load added to RTU-2 joists, plf | 0 | 0 | OK | Lookout Ridge sec. 4 |
| Trays in drift strip north of y = -10, sf | 0 | 0 | OK | Keeps load off J-3A |
| Shop, highest joist load / allowable | 0.8617 | 1 | OK | Roof loads, section 6 |
| Skylight curb outside width, in., against 4 ft 7 in. clear | 50 | 55 | OK | Lookout Ridge sec. 4; product packet B |
| Smallest gap, skylight curb to bridging, ft | 1.9167 | 1 | OK | 1 ft working room, my figure |
| Skylight curb above finished roof, in. | 9.2 | 8 | OK | Jacobs report |
| Trays to RD-7, edge to edge, in. | 21 | 18 | OK | Product packet A |
| Trays to roof hatch, in. | 30 | 18 | OK | Product packet A |
| Tank diameter through doors, in. | 64 | 72 | OK | Walk-through notes |
| Tank height through doors, in. | 80 | 84 | OK | Walk-through notes |
| Tank height under the leader, in. | 80 | 100 | OK | Leader at 9 ft 4 in., less 12 in. for strainer and inlet |
| LED light after dark, lowest grid point, fc | 34.712 | 30 | OK | 30 fc, insurance walk |
| Irrigated area on one zone, sf | 1832 | 3200 | OK | Unit prices, G-8 |

## CTC\_green\_upgrades\_design\_report.pdf

[Open the file](output/CTC_green_upgrades_design_report.pdf) · PDF, 117 KB

```
--- page 1 of 10 ---
Green upgrades for the Career & Technical Center
Recommendation: approve this design at $259,027, built with the summer 2027 re-roof. That is within the $260,000
ceiling and includes the Rice Family Fund gift of $60,000. All three ideas go in, each in a different shape from how it was
first described.
Classroom wing: new roof only
Shop
Living roof
Rain tanks
Reopened north windows
Teaching
plot
Media wing
N
0
20
40 ft
Roof seen from above. Yellow: new daylight.
Green: planting. Blue: rain storage, indoors.
Living roof
$104,069
1,832 sq ft planted over the media
wing, with sedum, bunchgrass and
wildflowers on a drip line. Guardrail for
the crew, a roof camera, and a teaching
plot of the same trays on the ground.
Rice gift pays $60,000 of this.
Shop daylight
$69,564
Lights off 63% of class hours, dimmed
for the rest. Four 1962 north windows
uncovered, six skylights, and 16
dimming LED lights in place of 24 old
ones.
Rain tanks and toilets $85,394
City water use down about 55%. 4,000
gallons of storage in the old boiler
room, new low-flow toilets and urinals.
Rain supplies 62% of what they flush.
What is different from what you have heard
• The living roof is 1,832 sq ft over the media wing, not 3,000 over the classrooms. After the re-roof the classroom joists
can take 1 more pound per square foot. The lightest planting sold for a climate this dry weighs 27. The media wing was
built heavy in 1984 and can carry it.
• Students will not go up. No roof here is strong enough for a class, and the only way up is a ladder. They work the
teaching plot and watch the roof by camera.
• The tank will not carry the garden through summer. It catches summer storms and covers about 29% of the garden's
summer water. Baker City gets 10 inches a year, and the garden drinks most in the driest months.
What we need from the Board on July 14: approval of this design and $199,027 from capital reserve. The Rice gift lapses
if the Board has not approved by August 31, 2026, or if the roof is not planted by October 31, 2027.
One condition to attach: our structural engineer has checked these roofs for weight and snow but not yet for earthquake.
The living roof makes the media wing roof heavier, so he has to clear that before we bid. Any bracing he calls for is not in
this price.
Before this winter: the classroom roof is over its limit today. May's roof cores found two complete roofs on the classroom
wing, where the drawings show one. In a design snowstorm its joists carry 10% more than they are allowed. The 2027
re-roof cures it. Until then it needs a snow-removal plan, in place by November 1 (page 6).
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 1 of 10

--- page 2 of 10 ---
What was asked, what gives, and why
Asked for
In this design
Why
3,000 sf of living roof over
the classroom wing
1,832 sf over the media wing
Classroom wing spare capacity is 1 psf; trays with their underlay need
27.2. Strengthening the joists would cost $136,631 before a single
plant. The media wing has 29 psf to spare, except by the shop wall
(drift) and under RTU-2. This layout fills what is left and clears the
1,800 sf the Rice Fund requires.
Students on the roof weekly
Teaching plot on the ground,
roof camera, crew-only roof
Code asks for 100 psf where people gather. With planting in place the
media wing would need 143 psf and is allowed 79. It also has no stair,
no accessible route and a 10 in. parapet. The Rice Fund asks that
students "see it and learn from it", which this meets.
Skylights, lights off all day
Six skylights plus the four
covered north windows. Off
63% of class hours
Behind the 1979 metal panels on the north wall are 256 sf of window
already framed. Reopening them puts no hole and no load on the new
roof, and they work when snow covers the skylights. November
through February is too dark for daylight alone; LEDs fill in.
A tank to carry the garden
through summer
4,000 gal, toilets first, garden
when school is out
The garden uses 38,900 gal from June through August. All the rain off
both roofs in those months is about 13,400 gal, and it comes in
bursts. During the school year the same tank refills and empties into
the toilets week after week, so it does far more work there.
Free 20,000 gal dairy tank,
buried
Declined
Free to own, $104,215 to bury; the four indoor tanks cost $7,930.
Groundwater in the north lot stands 3.4 to 4.5 ft down, so an empty
tank would push up with 83 tons. It would catch only about 8,100
more gallons a year than the four small tanks, because the roofs do
not shed more.
Questions you asked
Do we need a water right to catch rain? No. Oregon exempts rain collected from a roof or other artificial impervious
surface (ORS 537.141(1)(h)). I cited that from memory; the local watermaster can confirm it in one call. Water rights do
apply to streams, springs and wells, which may be what the co-op heard. We do need a plumbing permit for the toilet
supply, and the City will want backflow protection, which is in the design.
Will the toilets run brown? No. Living-roof runoff is tea-colored for two seasons, but that roof drains to the east drywell
and never meets the tanks. Toilet water comes off the white membrane on the other two roofs, through a strainer, filters
and UV light. Jeanette can tell parents it should look like tap water and that the fixtures will be labeled non-potable.
Tomatoes? Not up there. The 6 in. tray weighs 40 psf soaked, over the limit. The raised beds are the place for them.
How this meets the Rice Family Fund terms
Term
This design
1,800 sf or more actually planted
1,832 sf of trays (458 at 4 sf each). Walks, margins and the teaching plot are not
counted. The margin is 32 sf, or 8 trays, so none can be trimmed later.
Board approval by August 31, 2026; planted by
October 31, 2027
Board July 14, 2026. Trays go up in September 2027 (page 10).
Kept alive, photo each June for five years
Permanent drip irrigation, as the tray maker requires in this climate. The roof
camera takes the photo.
Students can see it and learn from it
Camera feed in class, hands-on plot by the garden.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 2 of 10

--- page 3 of 10 ---
Page 3 of 10
Career & Technical Center, green upgrades
Elkhorn Education Service District, Baker City, Oregon.  Work order FAC-26-0417.  June 2026
Roof plan
1/16 in. = 1 ft-0 in. on 11 x 17. Linework from CTC_existing_roof_plan.dxf
Design for Board approval. Not for construction.
Roof loads subject to Lookout Ridge Structural review and stamp.
A-1
RD-1
RD-2
RD-3
RD-4
RD-5
RD-6
RD-7
RD-8
RTU-2
EF-1
EF-2
duct
Roof hatch, existing. New rail and grab bar
SK-1
SK-2
SK-3
SK-4
SK-5
SK-6
North window band, four openings 16 ft x 4 ft
Metal off, new translucent panels in. Sill 12 ft up.
Rm 118: four 1,000 gal tanks and pump skid, indoors (A-3)
Existing 8 in. leader above corridor ceiling: RD-1 to RD-6 all run through Rm 118
CLASSROOM WING: RE-ROOF ONLY
1 psf of spare capacity after the re-roof. Nothing new goes on this roof.
7,200 sf, drains to the rain tanks
East 12 ft: snow drift strip, no spare capacity
SHOP: SIX SKYLIGHTS
4,800 sf, drains to the rain tanks
LIVING ROOF, 1,832 SF PLANTED
458 LR-40 trays, 2 ft x 2 ft x 4 in. deep. Aluminum edge all round.
South block
32 ft x 16 ft = 512 sf
North band 66 ft x 20 ft = 1,320 sf
RTU-2 joists: add nothing
Drift strip, 11 ft-6 in. from shop wall
Girder line x = 44
4'
32'-0"
34'-0"
2'
72'-0"
4'
36'-0"
10'-0"
20'-0"
20'-0"
10'-0"
7'-6"
20'-0"
15'-0"
30'-0"
7'-6"
17'-6"
45'-0"
17'-6"
18'-0"
24'-0"
18'-0"
80'-0"
120'-0"
60'-0"
60'-0"
A
A-2, looking east
B
A-3, looking west
GARDEN
Teaching plot
16 of the same trays,
8 ft x 8 ft, on the
ground. Garden crew
to settle the spot.
Garden valve box,
new rain branch
Roof camera
Reading this plan
Living roof trays (planted area)
Walkway pads, 104 ft, from the hatch
Guardrail, 42 in., weighted base, 116 ft
Skylight, curb 4 ft-2 in. x 8 ft-2 in., with fall screen
Snow drift strip
RTU-2 joists, east bay, at their limit
Joist bridging in the shop, stays
N
0
10
20
40 ft
Notes
Trays start and stop on joist lines. The north edge sits on the joist 10 ft
from the shop wall, so nothing lands on the first joist, which carries the
deepest drift. In the east bay the south edge sits on the joist at 30 ft, so
nothing reaches the two RTU-2 joists.
No stone border. At 30 psf it is over what the media wing can spare
(29 psf). The margins are bare membrane.
Clearances. Trays are 21 in. from RD-7 and 30 in. from the hatch; 18
in. is the minimum.
Skylights sit centered between joists (4 ft-7 in. clear) and between
rows of bridging. No joist or bridging is cut. Deck angles by Lookout
Ridge.
Guardrail covers every edge the planting crew works beside. Past the
rail, toward RTU-2 and RD-8, nothing changes. Paint a stop line there;
the garden crew stays out.
Media wing drains (RD-7, RD-8) go to the east drywell. Water off the
living roof never reaches the tanks.

--- page 4 of 10 ---
Page 4 of 10
Career & Technical Center, green upgrades
Elkhorn Education Service District, Baker City, Oregon.  Work order FAC-26-0417.  June 2026
Living roof
Section 3/16 in. = 1 ft-0 in.; details 1-1/2 in. = 1 ft-0 in. on 11 x 17
Design for Board approval. Not for construction.
Roof loads subject to Lookout Ridge Structural review and stamp.
A-2
120 SHOP
5
10
15
20
25
30
35
40
45
130 CORRIDOR
132 MEDIA and 133 SEMINAR
Drift 54 psf
Design snow: 34 psf everywhere, plus the drift wedge at the shop wall, zero at 11 ft-6 in. (load diagram, not snow depth)
East guardrail beyond
Roof camera on the shop wall, for classes and the June photograph
RD-7 beyond the cut,
to the east drywell,
not to the tanks
Guardrail, 42 in.
Weighted base, 14 plf,
nothing through the roof
Existing 10 in.
parapet
10'-0" bare, no trays
36'-0" of trays
4'-0"
12'-0"
8'-0"
Numbers under the roof are joist lines, feet from the shop wall. Joists run east-west. Ceiling shown dashed and joist depth shown by eye: neither was measured.
SECTION A-A, LIVING ROOF, LOOKING EAST
Drip line, city water, blown out each fall
LR-40 tray, 4 in. of soil: sedum, bunchgrass, forbs
Root barrier and slip sheet
80-mil PVC membrane on 1/2 in. cover board
5.2 in. insulation, R-30, two layers
Vapor retarder
Existing steel deck on J-3 joists
Aluminum edge
2 ft or more of bare roof
DETAIL 1, EDGE OF THE LIVING ROOF
1-1/2 in. = 1 ft-0 in. Layers below the root barrier belong to the re-roof, line 4407
WHAT A MEDIA WING JOIST CARRIES, PSF
Deck, joists, ceiling, services
12.0
New roof, R-30
4.0
Snow after the re-roof
34.0
Trays, soaked, plants mature
26.5
Root barrier, slip sheet, drip
0.7
Total
77.2
386 plf at 5 ft spacing
Allowable
79.0
395 plf, Lookout Ridge
CARE
Who goes up: Facilities staff and the trained garden crew, by the hatch. No classes. The roof is not built for a crowd and has
no stair.
Walking on trays is fine for weeding. Nothing heavier is stored on the roof: no soil piles, planters or stone.
Water: about 570 gallons a week, June through August, on its own drip controller.
Snow: do not pile shoveled snow on the trays or against the shop wall.

--- page 5 of 10 ---
Page 5 of 10
Career & Technical Center, green upgrades
Elkhorn Education Service District, Baker City, Oregon.  Work order FAC-26-0417.  June 2026
Shop daylight and Room 118 rain tanks
Section and Rm 118: 3/16 in. = 1 ft-0 in.; skylight detail 1 in. = 1 ft-0 in. on 11 x 17
Design for Board approval. Not for construction.
Roof loads subject to Lookout Ridge Structural review and stamp.
A-3
MEDIA WING
Living roof starts
10 ft from the wall
SK-3 in this bay
SK-5, SK-6 beyond
Cross-bridging rows at 12, 24, 36, 48 ft stay
New LED high bay,
dims with daylight
Bench height, 3 ft: target 30 footcandles
Benches and layout floor
Machine tools (center), weld booths (NE)
120 SHOP
North window band
1962 steel sash opened up, cleaned, fitted
with TW-40 translucent panels.
Four openings, 64 ft in all.
12'-0"
4'-0"
4'-0"
12'-0"
8'-0"
18'-0"
24'-0"
18'-0"
8'-2" curb
17'-0" clear
2'-6"
SECTION B-B, SHOP, LOOKING WEST
T-1
1,000 gal
T-2
1,000 gal
T-3
1,000 gal
T-4
1,000 gal
Pump skid
3 ft x 5 ft
Floor drain
Leader overhead,
route by eye
Keep clear:
main, backflow,
panel
Doors, 6 ft x 7 ft
Pipe chase to 116 and 117
22'-0" clear
14'-0" clear
ROOM 118, PLAN
Existing 8 in. leader, 9 ft-4 in. above floor
Strainer, first flush
6'-8"
9'-4"
ROOM 118, LOOKING SOUTH
Tanks T-1 to T-3. Heated to 55 F, so nothing freezes.
A full tank weighs 8,530 lb: 382 psf on the 6 in. slab.
Tanks overflow to the existing storm line.
4'-7" clear between joists
4'-2" curb
9 in. up
3 in. wood base, added. Curb alone would
stand only 6 in. above the roof; 8 is the minimum.
Factory curb, 12 in.
Fall-protection screen below the dome
Deck-edge angles, sized by Lookout Ridge. Joists are not cut.
DETAIL 2, SKYLIGHT ACROSS THE JOISTS
1 in. = 1 ft-0 in.

--- page 6 of 10 ---
Roof loads, for Lookout Ridge to check
Gravity only, against the allowables in letter 26-031. Workings are in the Roof loads tab; the layout is on A-1.
Dead plus snow, psf
Classroom wing
Shop
Media wing
Allowable (Lookout Ridge, plf over spacing)
52.0
56.0
79.0
Deck, joists, ceiling, services
13.0
9.5
12.0
Existing roofing: drawings
6.5
6.5
7.0
Existing roofing: average of May 2026 cores
14.2
8.1
9.3
Today, as cored, 30 psf snow
57.2 (110%)
47.6 (85%)
51.3 (65%)
After re-roof: new roof 4.0, snow 34
51.0
47.5
50.0
Spare for anything new
1.0
8.5
29.0
Media wing with the living roof, plf on each joist. Tributary width, 5 ft spacing. Trays and underlay at 27.2 psf, soaked. Drift is the area
under the 54 psf wedge. Totals include 2 plf of walkway pad at joist 10 and 2.8 plf of guardrail at joist 45.
Joist, ft from
shop wall
Dead
Snow
Drift
Trays, west
bay
West total
Trays, east
bay
East total
Allow.
Highest
5 (J-3A)
80
170
153
0
403
0
403
500
81%
10
80
170
38
68
358
68
358
395
91%
15
80
170
0
136
386
136
386
395
98%
20
80
170
0
136
386
136
386
395
98%
25
80
170
0
136
386
136
386
395
98%
30
80
170
0
136
386
68
318
395
98%
35
80
170
0
136
386
RTU-2
no change
395
98%
40
80
170
0
136
386
RTU-2
no change
395
98%
45
80
170
0
95
348
0
250
395
88%
Shop. Each 210 lb skylight, with 60 lb allowed for its screen, base and angles, hands half its weight to the joist on each side. No joist picks
up more than one. The worst J-1 goes from 237.5 to 241 plf against 280 (86%).
Classroom wing until the re-roof. Two built-up roofs, 14.2 psf on average, put J-2 at 229 plf against 208. The letter used 6.5 psf from the
drawings. The joists can take about 24 psf of snow, or 4.7 in. of melted water, and less in the east 12 ft. This fits the bowed ceiling tiles in
109 last January. After the re-roof J-2 carries 204 plf, so it passes with nothing to spare. Lookout Ridge should set the depth or weight at
which crews shovel.
To confirm before bidding
• Seismic. The living roof adds about 31,000 lb net to the media wing roof, 40% more than its roof weighs today. The letter leaves lateral
out. A check may be required and any bracing it calls for is not in the price. This is the largest open risk in the design.
• RTU-2 joists. Nothing is added to them. The re-roof itself takes them from 49 psf on the letter's figures (12 + 7 + 30) to 50 (12 + 4 + 34),
before the unit. Please confirm they still pass.
• Rm 118 slab. Four full tanks at 8,530 lb, 382 psf each on the 6 in. slab, plus tank restraints.
• Skylight openings. Deck-edge angles for six openings, 4 ft-2 in. x 8 ft-2 in., centered between joists.
• Occupied load. 100 psf is the code figure I used to rule out classes on the roof; it is not in the letter.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 6 of 10

--- page 7 of 10 ---
Rain and water
Fix the toilets first, then the tank makes sense. Today 116 and 117 flush about 1,166 gallons a school day, which agrees
with the meter (1,561 gallons for the whole building). New 1.28 gallon closets and 0.125 gallon urinals cut that to 362.
Over the year that comes to 62,271 gallons, close to the 57,185 the two roofs shed in an average year.
0
4,000
8,000
12,000
16,000
Sep
Oct
Nov
Dec
Jan
Feb
Mar
Apr
May
Jun
Jul
Aug
Toilets, rain
Toilets, city water
Garden, rain
Garden, city water
Gallons per month, average of 2011-2025 weather
The toilets have first call until school ends June 9. From June 10 through August the tank is the garden's. On average rain
meets 62% of toilet water and 29% of the garden's water in that summer period. In the driest year on the gauge (2012,
6.7 in.) toilets drop to 38%. City water refills the tank through an air gap whenever rain runs out, so the toilets always
work. The garden keeps its city supply.
Storage
Rain used, gal a year
Share of roof runoff
Tank cost with markups
2,000 gal
40,914
72%
$3,965
3,000 gal
45,955
80%
$5,947
4,000 gal (this design)
49,004
86%
$7,930
5,000 gal
50,659
89%
$9,912
20,000 gal, buried
57,085
nearly all
$104,215
Why 4,000 gallons, indoors
Rm 118 is heated, has a floor drain, and the existing leader carrying six of the eight roof drains already passes through it.
The 1,000 gallon tank (64 in. across, 80 in. tall) is the largest that fits through the 6 ft x 7 ft doors; the next size is 87 in.
across. Four leave room to work around the pump and keep one corner clear for the water main and electrical panel. I
assumed those are in the southeast corner and need that checked. A fifth tank would add only about 1,700 gallons a year.
City water saved
Gallons a year
New toilets and urinals
138,281
Rain to toilets
38,539
Rain to garden
10,465
Less drip irrigation for the living roof
-7,423
Net saving, 55% of all metered water
179,862
Details that matter. Connect the tanks only after both new roofs are on, so no runoff from the old asbestos-bearing roofing gets in. Rain
and city lines to the garden stay separate, with a swing connection so both can never be open at once. Rain outlets are labeled non-potable.
Test the water once before anyone hand-waters produce; the shop roof carries the weld and dust exhaust.
Method. Daily simulation, 5,479 days of bus barn gauge records. 90% runoff, 0.02 in. lost each wet day, trace and 19 missing days counted
as zero. Snow is counted the day it falls, so winter supply will lag by days to weeks.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 7 of 10

--- page 8 of 10 ---
Daylight in the shop
The general lights can be off 63% of day-class hours. That is nearly all of them in September, April, May and June, about
70% in October and March, and 20% to 40% from November through February. The rest of the time the LEDs run
dimmed and top the floor up to 30 footcandles. More glass would not fix winter: on an overcast December day there is
too little light outside.
39
54
51
44
43
51
53
38
51
87
75
52
51
73
85
50
54
82
77
60
57
68
76
52
72
83
92
91
81
63
68
67
79
85
98
101
90
59
66
73
42
48
53
55
49
39
39
39
March, 2 to 3 pm, average day
4,040 fc outdoors. Lights off.
16
22
21
19
19
21
22
16
19
31
27
21
20
27
30
18
18
27
26
21
20
23
25
18
23
27
29
29
26
21
22
22
25
27
31
32
28
19
21
23
14
16
17
18
16
13
13
13
January, noon, overcast
1,210 fc outdoors. LEDs on, dimmed.
Footcandles at bench height from daylight alone, north at top. Red is under 30. Outlines are skylights; the bar on top is the window band.
0%
25%
50%
75%
100%
Sep
95%
Oct
69%
Nov
28%
Dec
19%
Jan
20%
Feb
38%
Mar
70%
Apr
94%
May
95%
Jun
100%
Share of class hours lights are off (both zones average 30 fc)
Every spot on the floor at 30 fc from daylight
How it works
• Four skylights over the benches and layout floor, where Jeanette hears about the gloom, and two over the machine
tools. They sit at 7.5, 27.5, 42.5 and 72.5 ft because EF-2 and the dust duct take the bays around 52 ft. The prismatic
domes scatter the sun, so no sun patches on the layout floor and no glare off sheet steel.
• The north band costs $17,832. Three more skylights ($18,043) would give about the same light on paper. I chose the
band because it adds no load, no curbs to leak, and keeps working under snow. It also replaces rusting sash and painted
glass that need attention anyway.
• The lights have to change too. Metal halide cannot dim and takes minutes to restart, so it would stay on all day. Sixteen
LEDs on two photocell zones replace 24 fixtures and still give at least 35 fc at every grid point for Tuesday and
Thursday night welding.
• Electricity for day classes falls from 14,200 to about 300 kWh a year. Be fair about credit: the LED swap alone saves
11,100 of that, daylight and dimming 2,800.
How sure is this? "Off" is set by the average in each half of the room. Corners run lower: if the insurer reads 30 fc as a minimum at every
spot, off-hours drop to 38% and the LEDs dim instead. Agree the test with them before the controls are set. This is a point-by-point hand
method, not a ray-traced model, and takes no loss for snow on the domes. Dirt matters most: the figure runs from about 50% if the domes
are let go to about 70% if they are kept clean.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 8 of 10

--- page 9 of 10 ---
Cost
$259,027, which leaves $973 under the ceiling. Powder Basin prices of June 2, 2026, plus 12% contractor markup, 15%
design contingency and 4% to reach summer 2027, each on top of the last (x 1.340). The contingency is $32,487 before
escalation. Roofing is in line 4407 and not counted here.
Item
Quantity
Unit price
With markups
Living roof
$104,069
LR-40 trays, planted
1,832 sf
$23.50
$57,669
Root barrier and slip sheet under trays
1,832 sf
$2.10
$5,153
Aluminum edge restraint
204 lf
$11
$3,006
Membrane walkway pads
104 lf
$9
$1,254
Drip irrigation with controller and winter blow-out, one zone
lump sum
$6,800
$9,109
Electronic leak test of membrane before planting
lump sum
$2,900
$3,885
Roof hatch rail, ladder post and grab bar
lump sum
$5,200
$6,966
Roof-edge guardrail, 42 in., weighted base
116 lf
$88
$13,674
Teaching plot on the ground, LR-40 trays
64 sf
$23.50
$2,015
Roof camera, mount and cable (my allowance, not a quote)
lump sum
$1,000
$1,340
Shop daylight
$69,564
Take off metal cover panels, clean steel sash, fit TW-40 panels
256 sf
$52
$17,832
UX-4896 skylight with curb, deck angles, flashing
6 ea
$4,150
$33,354
Fall-protection screen, one per skylight
6 ea
$340
$2,733
HB-150 LED high bay, replace existing
16 ea
$430
$9,216
PC-2 controller, two zones, wiring and setup
lump sum
$4,800
$6,430
Rain tank
$72,964
V-1000 tank, set
4 ea
$1,480
$7,930
Manifold, flexible connectors, overflow to storm line
lump sum
$2,600
$3,483
Pump, filters, UV, controls, on one skid
lump sum
$18,400
$24,647
Make-up water with air gap
lump sum
$3,100
$4,153
Intercept leaders in Rm 118, strainer and first-flush
lump sum
$7,900
$10,582
Separate purple supply to fixtures in 116 and 117
lump sum
$11,600
$15,538
Branch to garden valve box
lump sum
$4,300
$5,760
Signs and pipe labels
lump sum
$650
$871
New closets and urinals
$12,431
FV-128 closet and valve, replace existing
8 ea
$815
$8,734
UR-012 urinal and valve, replace existing
4 ea
$690
$3,697
Project total
$259,027
Who pays: Rice Family Fund $60,000, capital reserve $199,027. Without the gift the District has $200,000, and the living roof would have
to go.
What the contingency already has to cover. No quote exists for the 3 in. wood bases under the skylight curbs, tank restraints, taking down
the eight surplus light fixtures, or seismic work on the media wing if Lookout Ridge calls for it. The first three are small. The fourth may not
be.
If prices come in high, drop these in order: the garden rain branch ($5,760), then SK-5 and SK-6 ($6,014 each, which would leave the north
half of the shop in daylight only about a third of class hours). Leave the trays, guardrail, irrigation and new toilets alone. Without them the
gift, the crew's safety or the tank's usefulness goes.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 9 of 10

--- page 10 of 10 ---
Schedule and what is still open
When
What
Who
June 26, 2026
Board packet closes
Elizabeth
July 14, 2026
Board approves the design and funding, subject to the seismic check. Send
Betty Rice the signed approval; her deadline is August 31.
Regina, Board
July to September 2026
Structural check of this layout, seismic first. If the media wing needs
bracing, we learn it before spending on drawings.
Lookout Ridge
By November 1, 2026
Snow-removal plan for the classroom wing
Lookout Ridge, Facilities
October to December
2026
Construction drawings, building and plumbing permits, PVC maker's
approval of the trays on its membrane
District Architect
January 2027
Re-roof bids. Put the skylight curbs, leak test and tray dates in the same
documents so the two contracts cannot trip over each other.
Business Office
February 2027
Order trays to be grown for September delivery
Contractor
June 14 to August 20,
2027
Re-roof. Skylight curbs framed ahead of the membrane crew. Windows,
lights, tanks and toilets while the building is empty.
Contractor
Late August 2027
Electronic leak test of the media wing roof, then guardrail and drip line.
Connect the tanks once both new roofs are on.
Contractor
September 2027
Trays up and watered in. Contract date September 30, a month ahead of
the Rice deadline of October 31.
Contractor, garden crew
June 2028
First photograph to the Rice Family Fund, then each June through 2032
Josiah
Who needs to know what
• Jeanette: change the 2027-28 course guide. "Rooftop lab" becomes a ground plot and a camera.
• Josiah: the living roof needs weeding by his crew and about 570 gallons of city water a week, June through August. If
more than a quarter dies and is not replaced within a year, the Rice Fund can ask for money back.
• Carlos: keep the 18 in. around drains clear, wash the domes and window panels once a year, change the rain filters, and
have the backflow device tested yearly.
What I assumed
• Occupants flush three times a day (women), once plus two urinal uses (men). This matches the meter within reason.
• School days follow the 2026-27 calendar in every simulated year.
• Shop surface brightness, dirt and sky conditions on the north wall are standard values, listed in yellow on the Inputs tab.
Change them there and every figure in the workbook updates.
• Media wing joist depth, ceiling height, and the leader's route across Rm 118 are drawn by eye.
• The north parking lot does not change. Nothing here touches the soft, wet ground in boring B-2.
• The drip line for the living roof connects to city water in the media wing, within the quoted lump sum.
CTC green upgrades, design report. Work order FAC-26-0417. June 2026
Page 10 of 10
```
