# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## C71\_Energy\_Model\_Inputs.xlsx

[Open the file](output/C71_Energy_Model_Inputs.xlsx) · Excel workbook, 46 KB

**Sheet: Instructions**

| Kestrel Building Performance: Energy Model Input Form, Architectural |   |   |
|---|---|---|
| Form KBP-02, rev 4. IECC 2015 Section C407 projects. |   |   |
| 1 | Architect completes tabs 1 to 8. Yellow cells are inputs. Gray cells calculate. Add rows where needed. |   |
| 2 | Put the sheet or document you used in the Source column of every row. |   |
| 3 | Floor areas: measure to the outside face of exterior walls and the centerline of interior partitions, so that rooms add up to gross floor area. |   |
| 4 | Wall areas: gross exterior wall, from top of slab to top of roof deck. Leave out parapets. Where one volume rises above a lower roof, count its wall from the lower roof deck up. Report each façade and each construction on its own row. |   |
| 5 | Façades: name them by project orientation and give the true azimuth, in degrees clockwise from true north. |   |
| 6 | Fenestration: includes windows, storefront, skylights and any door whose glass is more than half the door area. All other doors are opaque doors. Use nominal frame dimensions. |   |
| 7 | Enter glazed entrance doors within storefront on their own row and deduct them from the storefront row. |   |
| 8 | Glazing values: whole-assembly (NFRC) U-factor, SHGC and VT. Not center-of-glass. |   |
| 9 | Opaque constructions: list layers from outside to inside. Use the values on the Reference tab for films, boards and framed cavities, and project values for insulation. |   |
| 10 | Cladding: take any drained or ventilated cavity, and everything outside it, as R-0. |   |
| 11 | Lighting: interior watts include drivers. Leave exit signs out. Exterior lighting goes in its own section. |   |
| 12 | Equipment: connected nameplate load by room. Leave out HVAC, exhaust fans and water heating. Our mechanical group has those. |   |
| 13 | Schedule fraction: building headcount in the hour divided by the total of peak people on tab 2. |   |
| 14 | Anything the documents do not settle goes on tab 9 with the value you entered. |   |
|   | Project | Center 71 Lakewood (SEL-2571) |
|   | Completed by | Ethan Cox |
|   | Date | 2026-02-11 |
|   | Drawing issue used | 100% DD, January 30, 2026 |

**Sheet: 1 Project**

| 1  Project and site |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Source |
| Project name | Center 71 Lakewood |   | G-001 |
| Project address | 1865 Lakewood Avenue SE, Atlanta, Georgia 30315 |   | G-001 |
| County | Fulton County, Georgia |   | G-001 |
| IECC climate zone | 3A |   | G-001 |
| Energy code and compliance path | Georgia State Energy Code: IECC 2015 with Georgia amendments. Section C407, Total Building Performance |   | G-001 |
| Building use | Early learning center (child care), Group E |   | G-001 |
| Stories | 1 |   | G-001 |
| Gross floor area | 11584 | SF | G-001 |
| Conditioned floor area | 11584 | SF | G-001 (all space heated and cooled) |
| Floor area under low roof | 10072 | SF | A-101, A-131 (tab 10) |
| Floor area under high roof | 1512 | SF | A-101, A-131 (tab 10) |
| Low volume, slab to roof deck at exterior wall | 12 | ft | A-201, A-301 |
| High volume, slab to roof deck at exterior wall | 18 | ft | A-201, A-301 |
| True azimuth, project north façade | 18 | deg | G-001, A-101 (true north 18° west of project north) |
| True azimuth, project east façade | 108 | deg | G-001, A-101 |
| True azimuth, project south façade | 198 | deg | G-001, A-101 |
| True azimuth, project west façade | 288 | deg | G-001, A-101 |
| Slab on grade, exposed perimeter | 488 | ft | A-101 (tab 10) |
| Slab edge insulation R-value | R-10 |   | Outline Spec 07 21 00 |
| Slab edge insulation depth and position | 24 in. down from top of slab, vertical, inside face of stem wall, full perimeter. See tab 9, item 1 |   | Outline Spec 07 21 00, A-301 detail 5 |
| Air leakage limit, whole building, at 75 Pa | 0.25 | cfm/SF | Outline Spec 07 27 26 (ASTM E779) |
| Entrance vestibule (yes or no) | Yes, Room 114 |   | A-101 |
| Roof solar reflectance, 3-year aged | 0.7 |   | Outline Spec 07 54 23 (CRRC rated) |
| Roof thermal emittance, 3-year aged | 0.86 |   | Outline Spec 07 54 23 (CRRC rated) |
| Hours open to children, weekday | 6:30 AM to 6:30 PM, Monday to Friday |   | Operations Profile, Hours and calendar |
| Staff hours, weekday | 6:00 AM to 7:00 PM, Monday to Friday |   | Operations Profile, Hours and calendar |
| Days open to children per year | 250 | days | Operations Profile, Hours and calendar (2027; tab 10) |
| Kitchen operating hours | 7:00 AM to 2:00 PM |   | Operations Profile, Hours and calendar |
| Total peak people (from tab 2) | 219 | people | Tab 2, Operations Profile |
| Highest hourly headcount (from tab 8) | 147 | people | Tab 8, Operations Profile |

**Sheet: 2 Rooms**

| 2  Rooms |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Peak people are room by room, not at the same time. |   |   |   |   |   |   |   |   |   |   |   |
| Room no. | Room name | Space type | Floor area (SF) | Ceiling height (ft) | Peak people | Lighting (W) | Lighting (W/SF) | Electric equipment (W) | Equipment (W/SF) | Gas equipment (MBH) | Source |
| 101 | Infants A | Classroom | 732 | 9 | 15 | 398 | 0.5437 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 102 | Infants B | Classroom | 732 | 9 | 15 | 398 | 0.5437 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 103 | Bottle Prep | Food preparation | 96 | 9 | 0 | 56 | 0.5833 | 2640 | 27.5 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 104 | Toddlers A | Classroom | 732 | 9 | 18 | 484 | 0.6612 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 105 | Toddlers B | Classroom | 732 | 9 | 18 | 484 | 0.6612 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 106 | Toilet | Restroom | 96 | 9 | 0 | 80 | 0.8333 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 107 | Twos A | Classroom | 732 | 9 | 22 | 484 | 0.6612 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 108 | Twos B | Classroom | 732 | 9 | 22 | 484 | 0.6612 | 61 | 0.0833 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 109 | Toilet | Restroom | 96 | 9 | 0 | 80 | 0.8333 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 110 | Laundry | Laundry | 112 | 9 | 0 | 64 | 0.5714 | 6500 | 58.0357 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 111 | Elec / Riser | Electrical / mechanical | 128 | 9 | 0 | 64 | 0.5 | 770 | 6.0156 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 112 | Corridor | Corridor | 1312 | 9 | 0 | 448 | 0.3415 | 370 | 0.282 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 113 | Lobby / Reception | Lobby | 760 | 9 | 4 | 418 | 0.55 | 350 | 0.4605 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 114 | Vestibule | Vestibule | 80 | 9 | 0 | 28 | 0.35 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 115 | Director | Office, enclosed | 180 | 9 | 3 | 76 | 0.4222 | 90 | 0.5 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 116 | Conference | Conference | 180 | 9 | 6 | 112 | 0.6222 | 210 | 1.1667 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 117 | Staff Workroom | Lounge / breakroom | 384 | 9 | 6 | 180 | 0.4688 | 3960 | 10.3125 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 118 | Staff Toilet | Restroom | 48 | 9 | 0 | 52 | 1.0833 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 119 | Toilet | Restroom | 48 | 9 | 0 | 52 | 1.0833 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 120 | Kitchen | Food preparation | 520 | 9 | 2 | 450 | 0.8654 | 18160 | 34.9231 | 145 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 121 | Pantry | Storage | 80 | 9 | 0 | 32 | 0.4 | 240 | 3 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 122 | Threes | Classroom | 732 | 9 | 22 | 484 | 0.6612 | 256 | 0.3497 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 123 | Pre-K | Classroom | 732 | 9 | 22 | 484 | 0.6612 | 256 | 0.3497 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 124 | Toilet | Restroom | 96 | 9 | 0 | 80 | 0.8333 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 125 | Big Room | Multipurpose | 1392 | 18 | 44 | 864 | 0.6207 | 504 | 0.3621 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| 126 | Storage | Storage | 120 | 9 | 0 | 64 | 0.5333 | 0 | 0 | 0 | A-101, A-121, Operations Profile, Equipment Schedule R2 |
| Total |   |   | 11584 |   | 219 | 6900 | 0.5956 | 34672 | 2.9931 | 145 |   |

**Sheet: 3 Envelope**

| 3  Envelope areas |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Façade | True azimuth (deg) | Construction | Gross wall (SF) | Fenestration (SF) | Opaque doors (SF) | Net opaque wall (SF) | Source |
| North | 18 | EW-1 brick veneer | 1536 | 406 | 24.5 | 1105.5 | A-101, A-201, A-601 |
| North | 18 | EW-2 fiber cement | 648 | 108 | 0 | 540 | A-101, A-201, A-601 |
| East | 108 | EW-1 brick veneer | 456 | 0 | 42 | 414 | A-101, A-201, A-601 |
| East | 108 | EW-2 fiber cement | 756 | 93 | 0 | 663 | A-101, A-201, A-601 |
| South | 198 | EW-1 brick veneer | 1968 | 486 | 0 | 1482 | A-101, A-201, A-601 |
| South | 198 | EW-2 fiber cement | 216 | 36 | 0 | 180 | A-101, A-201, A-601 (incl. wall above low roof, A-201 note 2) |
| West | 288 | EW-1 brick veneer | 816 | 90 | 21 | 705 | A-101, A-201, A-601 |
| West | 288 | EW-2 fiber cement | 396 | 0 | 0 | 396 | A-101, A-201, A-601 (incl. wall above low roof, A-201 note 2) |
| Total |   |   | 6792 | 1219 | 87.5 | 5485.5 |   |
| Façade | Gross wall (SF) | Fenestration (SF) | Window-to-wall ratio |   |   |   |   |
| North | 2184 | 514 | 0.2353 |   |   |   |   |
| East | 1212 | 93 | 0.0767 |   |   |   |   |
| South | 2184 | 522 | 0.239 |   |   |   |   |
| West | 1212 | 90 | 0.0743 |   |   |   |   |
| Building | 6792 | 1219 | 0.1795 |   |   |   |   |
| Roof | Construction | Gross roof (SF) | Skylights (SF) | Net opaque roof (SF) | Source |   |   |
| Low roof | RF-1 | 10072 | 64 | 10008 | A-131, A-301, A-601 |   |   |
| High roof | RF-1 | 1512 | 0 | 1512 | A-131, A-301 |   |   |
| Total |   | 11584 | 64 | 11520 |   |   |   |
| Floor | Construction | Slab area (SF) | Exposed perimeter (ft) | Source |   |   |   |
| Slab on grade | SOG-1 | 11584 | 488 | A-101, A-301 |   |   |   |

**Sheet: 4 Fenestration**

| 4  Fenestration and opaque doors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per mark per façade. Height to overhang is from head of opening to underside of overhang. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Façade or roof | Mark | Type | Rooms | Qty | Width (ft) | Height (ft) | Net area each (SF) | Total area (SF) | U-factor | SHGC | VT | Overhang projection (ft) | Head to overhang (ft) | Source |
| North | SF1 | Storefront | 113, 114 | 1 | 16 | 10 | 118 | 118 | 0.41 | 0.25 | 0.52 | 8 | 0.5 | A-101, A-201, A-601, Outline Spec 08 80 00, canopy A-201. Net of D1 |
| North | D1 | Entrance door | 114 | 1 | 6 | 7 | 42 | 42 | 0.63 | 0.19 | 0.33 | 8 | 3.5 | A-101, A-201, A-601, Outline Spec 08 80 00, canopy A-201 |
| North | A | Fixed window | 122, 123 (2 each) | 4 | 6 | 5 | 30 | 120 | 0.36 | 0.24 | 0.47 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| North | B | Fixed window | 115, 117 (2 each) | 4 | 3 | 5 | 15 | 60 | 0.36 | 0.24 | 0.47 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| North | C | Fixed window | 120 | 2 | 4 | 3 | 12 | 24 | 0.36 | 0.24 | 0.47 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| North | D2 | Entrance door | 122, 123 (1 each) | 2 | 3 | 7 | 21 | 42 | 0.63 | 0.19 | 0.33 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| North | D3 | Opaque door | 120 | 1 | 3.5 | 7 | 24.5 | 24.5 | 0.37 | n/a | n/a | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 11 13 |
| North | SF2 | Storefront | 125 | 1 | 12 | 9 | 108 | 108 | 0.41 | 0.25 | 0.52 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| East | D4 | Opaque door | 111, 112 (1 each) | 2 | 3 | 7 | 21 | 42 | 0.37 | n/a | n/a | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 11 13 |
| East | D | Fixed window | 125 (clerestory) | 6 | 4 | 3 | 12 | 72 | 0.36 | 0.22 | 0.38 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| East | D2 | Entrance door | 125 | 1 | 3 | 7 | 21 | 21 | 0.63 | 0.19 | 0.33 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| South | A | Fixed window | 101, 102, 104, 105, 107, 108 (2 each) | 12 | 6 | 5 | 30 | 360 | 0.36 | 0.24 | 0.47 | 4 | 1.5 | A-101, A-201, A-601, Outline Spec 08 80 00, canopy A-201. Roller shades at 101, 102 only |
| South | D2 | Entrance door | 101, 102, 104, 105, 107, 108 (1 each) | 6 | 3 | 7 | 21 | 126 | 0.63 | 0.19 | 0.33 | 4 | 1.5 | A-101, A-201, A-601, Outline Spec 08 80 00, canopy A-201 |
| South | E | Fixed window | 125 (above low roof) | 3 | 6 | 2 | 12 | 36 | 0.36 | 0.22 | 0.38 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00 |
| West | A | Fixed window | 113 (2), 101 (1) | 3 | 6 | 5 | 30 | 90 | 0.36 | 0.24 | 0.47 | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 80 00. Roller shade at 101 only |
| West | D4 | Opaque door | 112 | 1 | 3 | 7 | 21 | 21 | 0.37 | n/a | n/a | 0 | n/a | A-101, A-201, A-601, Outline Spec 08 11 13 |
| Roof | SK-1 | Skylight | 112 | 4 | 4 | 4 | 16 | 64 | 0.48 | 0.33 | 0.44 | 0 | n/a | A-131, A-601, Outline Spec 08 62 00, 08 80 00 |
| Total, fenestration in walls |   |   |   |   |   |   |   | 1219 |   |   |   |   |   |   |
| Total, skylights |   |   |   |   |   |   |   | 64 |   |   |   |   |   |   |
| Total, opaque doors |   |   |   |   |   |   |   | 87.5 |   |   |   |   |   |   |

**Sheet: 5 Constructions**

| 5  Opaque constructions |   |   |   |   |
|---|---|---|---|---|
| Layers from outside to inside, including air films. One block per construction. |   |   |   |   |
| Construction | EW-1 brick veneer | Used at | Main building, all façades |   |
| Layer | Description | Thickness (in) | R-value used | Source |
| 1 | Exterior air film | n/a | 0.17 | Reference tab |
| 2 | Face brick veneer (outside drained cavity) | 3.625 | 0 | A-301 detail 2; Instructions 10 |
| 3 | Drained air space | 1.5 | 0 | A-301 detail 2; Instructions 10 |
| 4 | Continuous insulation, XPS, ASTM C578 Type IV, R-5.0 per inch | 1.5 | 7.5 | A-301 detail 2; Outline Spec 07 21 00 |
| 5 | Fluid-applied air and water barrier | n/a | 0 | A-301 detail 2; Reference tab |
| 6 | Glass-mat gypsum sheathing, 1/2 in. | 0.5 | 0.45 | A-301 detail 2; Reference tab |
| 7 | 6 in. steel studs, 18 ga, 16 in. on center, with R-19 fiberglass batt (effective R of framing and cavity together) | 6 | 7.1 | A-301 detail 2; Outline Spec 05 40 00, 07 21 00; Reference tab |
| 8 | Gypsum board, 5/8 in. | 0.625 | 0.56 | A-301 detail 2; Reference tab |
| 9 | Interior air film, wall | n/a | 0.68 | Reference tab |
| 10 | Not used |   |   |   |
|   | Total R |   | 16.46 |   |
|   | U-factor, Btu/h·SF·°F |   | 0.0608 |   |
| Construction | EW-2 fiber cement | Used at | Big Room volume (125, 126), all façades, incl. above low roof |   |
| Layer | Description | Thickness (in) | R-value used | Source |
| 1 | Exterior air film | n/a | 0.17 | Reference tab |
| 2 | Fiber cement panel, 5/16 in. (outside ventilated cavity) | 0.3125 | 0 | A-301 detail 3; Instructions 10 |
| 3 | 3/4 in. galvanized hat furring, ventilated cavity open top and bottom | 0.75 | 0 | A-301 detail 3; Outline Spec 07 46 46; Instructions 10 |
| 4 | Continuous insulation, semi-rigid mineral wool board, ASTM C612, R-4.2 per inch. Furring is screw-fastened through it | 2 | 8.4 | A-301 detail 3; Outline Spec 07 21 00 |
| 5 | Fluid-applied air and water barrier | n/a | 0 | A-301 detail 3; Reference tab |
| 6 | Glass-mat gypsum sheathing, 1/2 in. | 0.5 | 0.45 | A-301 detail 3; Reference tab |
| 7 | 8 in. steel studs, 16 ga, 16 in. on center, with R-25 fiberglass batt (effective R of framing and cavity together) | 8 | 7.8 | A-301 detail 3; Outline Spec 05 40 00, 07 21 00; Reference tab |
| 8 | Gypsum board, 5/8 in., impact resistant | 0.625 | 0.56 | A-301 detail 3; Reference tab |
| 9 | Interior air film, wall | n/a | 0.68 | Reference tab |
| 10 | Not used |   |   |   |
|   | Total R |   | 18.06 |   |
|   | U-factor, Btu/h·SF·°F |   | 0.0554 |   |
| Construction | RF-1 | Used at | Low roof and high roof |   |
| Layer | Description | Thickness (in) | R-value used | Source |
| 1 | Exterior air film | n/a | 0.17 | Reference tab |
| 2 | TPO membrane, 60 mil, white, fully adhered | 0.06 | 0 | A-301 detail 4; Reference tab |
| 3 | Gypsum roof cover board, 1/2 in. | 0.5 | 0.45 | A-301 detail 4; Reference tab |
| 4 | Polyisocyanurate, ASTM C1289 Type II, first layer, joints staggered (LTTR) | 2.6 | 15 | A-301 detail 4; Outline Spec 07 54 23 |
| 5 | Polyisocyanurate, ASTM C1289 Type II, second layer (LTTR) | 2.6 | 15 | A-301 detail 4; Outline Spec 07 54 23 |
| 6 | Vapor retarder, self-adhered | n/a | 0 | A-301 detail 4; Reference tab |
| 7 | Steel roof deck, 1 1/2 in. | 1.5 | 0 | A-301 detail 4; Reference tab |
| 8 | Interior air film, roof (heat flow up) | n/a | 0.61 | Reference tab |
| 9 | Not used |   |   |   |
| 10 | Not used |   |   |   |
|   | Total R |   | 31.23 |   |
|   | U-factor, Btu/h·SF·°F |   | 0.032 |   |
| Construction | SOG-1 | Used at | Entire building, slab on grade |   |
| Layer | Description | Thickness (in) | R-value used | Source |
| 1 | Gravel base | 4 | See tab 9 | Outline Spec 03 30 00 |
| 2 | Vapor retarder, 15 mil | 0.015 | See tab 9 | Outline Spec 03 30 00 |
| 3 | Cast-in-place concrete slab, 3,500 psi | 4 | See tab 9 | A-301 detail 5; Outline Spec 03 30 00 |
| 4 | Sheet vinyl or LVT, all rooms except 111 and 126 (sealed concrete) | n/a | See tab 9 | A-301 note 4 |
| 5 | At perimeter only: XPS, R-10, vertical, inside face of stem wall, 24 in. down from top of slab. Not a layer under the slab | 2 | Edge only | A-301 detail 5; Outline Spec 07 21 00 |
| 6 | Not used |   |   |   |
| 7 | Not used |   |   |   |
| 8 | Not used |   |   |   |
| 9 | Not used |   |   |   |
| 10 | Not used |   |   |   |
|   | Total R |   |   |   |
|   | U-factor, Btu/h·SF·°F |   |   |   |
| Opaque doors |   |   |   |   |
| Mark | Description |   | U-factor | Source |

… (3 more rows in the original file)

**Sheet: 6 Lighting**

| 6  Interior and exterior lighting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Put luminaire types in row 5 and input watts in row 6. Count luminaires by room below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Luminaire type | L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 | n/a | n/a |   |   |   |   |
|   | Input watts each | 38 | 28 | 14 | 96 | 24 | 22 | 32 | 45 | 0 | 0 |   |   |   |   |
| Room no. | Room name | Qty 1 | Qty 2 | Qty 3 | Qty 4 | Qty 5 | Qty 6 | Qty 7 | Qty 8 | Qty 9 | Qty 10 | Room watts | Occupancy control | Dimming | Daylight control |
| 101 | Infants A | 9 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 398 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 102 | Infants B | 9 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 398 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 103 | Bottle Prep | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 56 | Occupancy sensor, 20 min | None | None |
| 104 | Toddlers A | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 105 | Toddlers B | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 106 | Toilet | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 80 | Occupancy sensor, 20 min | None | None |
| 107 | Twos A | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 108 | Twos B | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 109 | Toilet | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 80 | Occupancy sensor, 20 min | None | None |
| 110 | Laundry | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 64 | Occupancy sensor, 20 min | None | None |
| 111 | Elec / Riser | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 64 | None | None | None |
| 112 | Corridor | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 448 | Occupancy sensor, to 50% | Continuous to 10% | Under skylights, photocell |
| 113 | Lobby / Reception | 0 | 6 | 10 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 418 | None | Continuous to 10% | Lobby row nearest north storefront, photocell |
| 114 | Vestibule | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 28 | None | Continuous to 10% | None |
| 115 | Director | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 76 | Vacancy sensor, 20 min | Continuous to 10% | Perimeter zone, photocell |
| 116 | Conference | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 112 | Vacancy sensor, 20 min | Continuous to 10% | None |
| 117 | Staff Workroom | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | Vacancy sensor, 20 min | Continuous to 10% | Perimeter zone, photocell |
| 118 | Staff Toilet | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 52 | Occupancy sensor, 20 min | None | None |
| 119 | Toilet | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 52 | Occupancy sensor, 20 min | None | None |
| 120 | Kitchen | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 450 | None | None | None |
| 121 | Pantry | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 32 | Occupancy sensor, 20 min | None | None |
| 122 | Threes | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 123 | Pre-K | 12 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 484 | Vacancy sensor, 20 min | Continuous to 10% | Row nearest windows, photocell |
| 124 | Toilet | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 80 | Occupancy sensor, 20 min | None | None |
| 125 | Big Room | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 864 | Occupancy sensor, 20 min | Continuous to 10% | All zones, photocell |
| 126 | Storage | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 64 | Occupancy sensor, 20 min | None | None |
|   | Total | 96 | 37 | 32 | 9 | 5 | 5 | 7 | 10 | 0 | 0 | 6900 |   |   |   |
| Exterior lighting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Description | Qty | Watts each | Total watts |   |   |   |   |   |   |   |   |   |   |   |
| C1 | Canopy LED downlight | 9 | 12 | 108 |   |   |   |   |   |   |   |   |   |   |   |
| W1 | Full-cutoff LED wall pack | 7 | 22 | 154 |   |   |   |   |   |   |   |   |   |   |   |
|   | Not used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Total |   |   | 262 |   |   |   |   |   |   |   |   |   |   |   |
|   | Control | Photocell, off at dawn. Off 1 hr after close (8:00 PM, see tab 9, item 2) to 5:30 AM. Source, all exterior lighting: A-121 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 7 Equipment**

| 7  Plug, process and kitchen equipment |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Room no. | Item | Qty | Watts each | Total watts | Gas each (MBH) | Total gas (MBH) | Source or note |
| 101 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 101 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 101 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 102 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 102 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 102 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 103 | Bottle warmer, 6 well | 2 | 300 | 600 | 0 | 0 | Equipment Schedule R2, E-04 |
| 103 | Refrigerator, undercounter, 5 cu ft | 2 | 120 | 240 | 0 | 0 | Equipment Schedule R2, E-05 |
| 103 | Dishwasher, undercounter, sanitizing | 1 | 1800 | 1800 | 0 | 0 | Equipment Schedule R2, E-06 |
| 104 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 104 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 104 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 105 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 105 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 105 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 107 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 107 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 107 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 108 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 108 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 108 | White noise and music player | 1 | 15 | 15 | 0 | 0 | Equipment Schedule R2, E-02 |
| 110 | Washer, commercial, 20 lb, 120 V | 1 | 1100 | 1100 | 0 | 0 | Equipment Schedule R2, E-08 |
| 110 | Dryer, electric, 208 V, 1 ph | 1 | 5400 | 5400 | 0 | 0 | Equipment Schedule R2, E-09 |
| 111 | Network rack with UPS | 1 | 650 | 650 | 0 | 0 | Equipment Schedule R2, E-10 |
| 111 | Fire alarm and access control panels | 1 | 120 | 120 | 0 | 0 | Equipment Schedule R2, E-11 |
| 112 | Drinking fountain with bottle filler | 1 | 370 | 370 | 0 | 0 | Equipment Schedule R2, E-12 |
| 113 | Front desk computer and two monitors | 1 | 120 | 120 | 0 | 0 | Equipment Schedule R2, E-13 |
| 113 | Lobby display, 55 in. | 1 | 140 | 140 | 0 | 0 | Equipment Schedule R2, E-14 |
| 113 | Parent check-in kiosk | 2 | 45 | 90 | 0 | 0 | Equipment Schedule R2, E-15 |
| 115 | Computer and monitor | 1 | 90 | 90 | 0 | 0 | Equipment Schedule R2, E-16 |
| 116 | Interactive display, 65 in. | 1 | 210 | 210 | 0 | 0 | Equipment Schedule R2, E-07 |
| 117 | Copier, multifunction | 1 | 1500 | 1500 | 0 | 0 | Equipment Schedule R2, E-17 |
| 117 | Computer and monitor | 2 | 90 | 180 | 0 | 0 | Equipment Schedule R2, E-16 |
| 117 | Refrigerator, 18 cu ft | 1 | 180 | 180 | 0 | 0 | Equipment Schedule R2, E-18 |
| 117 | Microwave, countertop | 1 | 1200 | 1200 | 0 | 0 | Equipment Schedule R2, E-19 |
| 117 | Coffee maker | 1 | 900 | 900 | 0 | 0 | Equipment Schedule R2, E-20 |
| 120 | Range, 4 burner with griddle and oven, gas | 1 | 0 | 0 | 145 | 145 | Equipment Schedule R2, E-22. No electric load listed. See tab 9, item 5 |
| 120 | Convection oven, electric, half size, 208 V | 1 | 5600 | 5600 | 0 | 0 | Equipment Schedule R2, E-23 |
| 120 | Refrigerator, reach-in, two door | 1 | 620 | 620 | 0 | 0 | Equipment Schedule R2, E-24 |
| 120 | Freezer, reach-in, one door | 1 | 710 | 710 | 0 | 0 | Equipment Schedule R2, E-25 |
| 120 | Dishwasher, undercounter, high temp, 208 V | 1 | 6900 | 6900 | 0 | 0 | Equipment Schedule R2, E-26. Includes built-in booster heater. See tab 9, item 4 |
| 120 | Heated holding cabinet | 1 | 1500 | 1500 | 0 | 0 | Equipment Schedule R2, E-27 |
| 120 | Microwave, commercial | 1 | 1600 | 1600 | 0 | 0 | Equipment Schedule R2, E-28 |
| 120 | Food processor | 1 | 750 | 750 | 0 | 0 | Equipment Schedule R2, E-29 |
| 120 | Ice maker, undercounter | 1 | 480 | 480 | 0 | 0 | Equipment Schedule R2, E-30. Moved from 117 at Rev 2 |
| 121 | Chest freezer, 15 cu ft | 1 | 240 | 240 | 0 | 0 | Equipment Schedule R2, E-32 |
| 122 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 122 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 122 | Interactive display, 65 in. | 1 | 210 | 210 | 0 | 0 | Equipment Schedule R2, E-07 |
| 123 | Tablet and charging dock, check-in | 1 | 30 | 30 | 0 | 0 | Equipment Schedule R2, E-01 |
| 123 | Monitor camera | 2 | 8 | 16 | 0 | 0 | Equipment Schedule R2, E-03 |
| 123 | Interactive display, 65 in. | 1 | 210 | 210 | 0 | 0 | Equipment Schedule R2, E-07 |
| 125 | Projector and sound system | 1 | 480 | 480 | 0 | 0 | Equipment Schedule R2, E-33 |
| 125 | Monitor camera | 3 | 8 | 24 | 0 | 0 | Equipment Schedule R2, E-34 |
| Others | None in 106, 109, 114, 118, 119, 124 and 126 | 0 | 0 |   | 0 |   | Equipment Schedule R2 lists nothing for these rooms |
|   | Total |   |   | 34672 |   | 145 |   |

**Sheet: 8 Schedule**

| 8  Weekday occupancy schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Average weekday, school year. Enter 0 for hours with nobody in the building. |   |   |   |   |   |   |
| Hour | From | To | Children | Staff | Total headcount | Fraction of total peak people |
| 1 | 00:00 | 01:00 | 0 | 0 | 0 | 0 |
| 2 | 01:00 | 02:00 | 0 | 0 | 0 | 0 |
| 3 | 02:00 | 03:00 | 0 | 0 | 0 | 0 |
| 4 | 03:00 | 04:00 | 0 | 0 | 0 | 0 |
| 5 | 04:00 | 05:00 | 0 | 0 | 0 | 0 |
| 6 | 05:00 | 06:00 | 0 | 0 | 0 | 0 |
| 7 | 06:00 | 07:00 | 19 | 6 | 25 | 0.1142 |
| 8 | 07:00 | 08:00 | 63 | 14 | 77 | 0.3516 |
| 9 | 08:00 | 09:00 | 115 | 20 | 135 | 0.6164 |
| 10 | 09:00 | 10:00 | 124 | 22 | 146 | 0.6667 |
| 11 | 10:00 | 11:00 | 124 | 23 | 147 | 0.6712 |
| 12 | 11:00 | 12:00 | 124 | 23 | 147 | 0.6712 |
| 13 | 12:00 | 13:00 | 124 | 22 | 146 | 0.6667 |
| 14 | 13:00 | 14:00 | 124 | 22 | 146 | 0.6667 |
| 15 | 14:00 | 15:00 | 122 | 22 | 144 | 0.6575 |
| 16 | 15:00 | 16:00 | 113 | 21 | 134 | 0.6119 |
| 17 | 16:00 | 17:00 | 87 | 18 | 105 | 0.4795 |
| 18 | 17:00 | 18:00 | 44 | 11 | 55 | 0.2511 |
| 19 | 18:00 | 19:00 | 11 | 5 | 16 | 0.0731 |
| 20 | 19:00 | 20:00 | 0 | 0 | 0 | 0 |
| 21 | 20:00 | 21:00 | 0 | 0 | 0 | 0 |
| 22 | 21:00 | 22:00 | 0 | 0 | 0 | 0 |
| 23 | 22:00 | 23:00 | 0 | 0 | 0 | 0 |
| 24 | 23:00 | 00:00 | 0 | 0 | 0 | 0 |
| Source | Operations Profile, January 22, 2026: Weekday headcount, and Hours and calendar (2027). Children = infants + toddlers + twos + threes + Pre-K. |   |   |   |   |   |
| No. | Date closed | Reason |   |   |   |   |
| 1 | 2027-01-01 | New Year's Day |   |   |   |   |
| 2 | 2027-01-18 | Martin Luther King Jr. Day |   |   |   |   |
| 3 | 2027-03-12 | Staff training day (staff only, 8:00 AM to 4:00 PM) |   |   |   |   |
| 4 | 2027-05-31 | Memorial Day |   |   |   |   |
| 5 | 2027-06-18 | Juneteenth, observed |   |   |   |   |
| 6 | 2027-07-05 | Independence Day, observed |   |   |   |   |
| 7 | 2027-08-06 | Staff training day (staff only, 8:00 AM to 4:00 PM) |   |   |   |   |
| 8 | 2027-09-06 | Labor Day |   |   |   |   |
| 9 | 2027-11-25 | Thanksgiving Day |   |   |   |   |
| 10 | 2027-11-26 | Day after Thanksgiving |   |   |   |   |
| 11 | 2027-12-24 | Christmas, observed |   |   |   |   |
| 12 |   | Not used |   |   |   |   |
| 13 |   | Not used |   |   |   |   |
| 14 |   | Not used |   |   |   |   |
| 15 |   | Not used |   |   |   |   |

**Sheet: 9 Open Items**

| 9  Open items |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Item | Tab and row | Value entered for now | Basis | Who can settle it |
| 1 | Top of slab edge insulation. The spec starts the XPS at the top of slab. A-301 detail 5 draws it starting at the underside of the slab, so the 4 in. slab edge bears on the stem wall with no thermal break. | Tab 1 rows 22, 23. Tab 5 row 58 | R-10, 24 in. down from top of slab | Outline Spec 07 21 00 gives the position in words, and A-301 note 1 refers to the spec for product requirements. | Gregory George, Sweetgum Architecture. Detail 5 or the spec needs correcting |
| 2 | Exterior lighting off time. A-121 says "off 1 hr after close" and does not say which closing time. Children leave by 6:30 PM and staff by 7:00 PM. | Tab 6 row 52 | Off 8:00 PM to 5:30 AM | One hour after the last staff leave at 7:00 PM (Operations Profile). Counting from 6:30 PM would give 7:30 PM. | Opal Porter, Center Operations |
| 3 | Window A glass. A-601 calls for a laminated interior lite at A. The GL-1 makeup does not list one, and the spec gives one GL-1 rating for A, B and C. It is not clear that the rating covers the laminated unit. | Tab 4 rows 7, 16, 19 | U-0.36, SHGC 0.24, VT 0.47 | Outline Spec 08 80 00, GL-1 in fixed window, names mark A. It is the only assembly rating given. Window A is 570 SF of the 1,219 SF of wall fenestration. | Sweetgum Architecture, with the glass supplier |
| 4 | Dishwasher E-26 in Kitchen 120. The 6,900 W nameplate includes a built-in booster heater. The form leaves water heating to Kestrel's mechanical group, and Rev 2 does not split the load. | Tab 7 row 44 | 6,900 W, full nameplate | Connected nameplate load, Equipment Schedule R2. Kestrel should confirm the booster is not also counted under water heating. | Kestrel mechanical group |
| 5 | Range E-22 in Kitchen 120. Rev 2 gives the gas input only. A gas range with an oven usually has a small electric load for ignition and controls. | Tab 7 row 40 | 145 MBH gas, 0 W electric | Equipment Schedule R2 leaves the watts cell empty. | Sweetgum Construction (buyer), from the cut sheet |
| 6 | Ceiling height at 118 and 119. A-121 labels every other room and leaves these two without a height. The 9'-0" in the spec is for acoustical ceilings, and these rooms are gypsum board. | Tab 2 rows 22, 23 | 9.0 ft | Same as every other finished ceiling on A-121, including the gypsum board ceilings at 110, 111 and 126. | Sweetgum Architecture |
| 7 | Big Room 125 height. The room is open to structure. A-121 note 2 puts the underside of deck at +18'-0". A-201 and A-301 put the top of deck there. The deck is 1 1/2 in. thick and also slopes down 1/4 in. per foot to the drain. | Tab 2 row 29 | 18.0 ft | A-121 note 2, at the exterior walls. No deduction for deck thickness or slope. Wall areas are measured to +18'-0" top of deck and do not change. | Sweetgum Architecture. Kestrel, if it wants an average height |
| 8 | Space types for 103 and 117. The drawings do not assign form space types. Bottle Prep has warmers, refrigerators and a dishwasher. The Staff Workroom is used for both breaks and prep. | Tab 2 rows 7, 21 | 103 Food preparation. 117 Lounge / breakroom | Use listed in the Operations Profile and equipment in Rev 2. | Kestrel |
| 9 | Slab layer R-values. The Reference tab and the spec give no R-values for gravel, concrete or floor finish, so the SOG-1 block has no total R or U-factor. | Tab 5 rows 54 to 65 | Layers and thicknesses only. Edge insulation R-10 | The slab is described by its area (11,584 SF), exposed perimeter (488 ft) and edge insulation. | Kestrel |
| 10 | Blank cells in the A-121 Lighting Controls table. The sheet does not say whether blank means no control. Vestibule 114 also shares a row with Lobby 113, but the daylight control named there is only for the lobby row. | Tab 6 rows 8 to 33, columns N to Q | None | A-121 as drawn. No control is added that the table does not show. | Sweetgum Architecture |
| 11 |   |   |   |   |   |
| 12 |   |   |   |   |   |
| 13 |   |   |   |   |   |
| 14 |   |   |   |   |   |
| 15 |   |   |   |   |   |
| 16 |   |   |   |   |   |

**Sheet: 10 Takeoff Backup**

| 10  Architect takeoff backup |   |   |   |   |   |
|---|---|---|---|---|---|
| Show the arithmetic behind room, wall, roof and opening areas. |   |   |   |   |   |
| Item | Façade or room | Dimensions and arithmetic | Result | Unit | Sheet |
| A. ROOM AREAS |   |   |   |   |   |
| Room area | 101 Infants A | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 103) | 732 | SF | A-101 |
| Room area | 102 Infants B | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 103) | 732 | SF | A-101 |
| Room area | 103 Bottle Prep | 12'-0" × 8'-0" | 96 | SF | A-101 |
| Room area | 104 Toddlers A | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 106) | 732 | SF | A-101 |
| Room area | 105 Toddlers B | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 106) | 732 | SF | A-101 |
| Room area | 106 Toilet | 12'-0" × 8'-0" | 96 | SF | A-101 |
| Room area | 107 Twos A | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 109) | 732 | SF | A-101 |
| Room area | 108 Twos B | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 109) | 732 | SF | A-101 |
| Room area | 109 Toilet | 12'-0" × 8'-0" | 96 | SF | A-101 |
| Room area | 110 Laundry | 8'-0" × 14'-0" | 112 | SF | A-101 |
| Room area | 111 Elec / Riser | 8'-0" × 16'-0" | 128 | SF | A-101 |
| Room area | 112 Corridor | 164'-0" × 8'-0" | 1312 | SF | A-101 |
| Room area | 113 Lobby / Reception | (10'-0" + 18'-0") × 30'-0", less 10'-0" × 8'-0" (114) | 760 | SF | A-101 |
| Room area | 114 Vestibule | 10'-0" × 8'-0" | 80 | SF | A-101 |
| Room area | 115 Director | 12'-0" × 15'-0" | 180 | SF | A-101 |
| Room area | 116 Conference | 12'-0" × 15'-0" | 180 | SF | A-101 |
| Room area | 117 Staff Workroom | 16'-0" × 30'-0", less 12'-0" × 8'-0" (118 and 119) | 384 | SF | A-101 |
| Room area | 118 Staff Toilet | 6'-0" × 8'-0" | 48 | SF | A-101 |
| Room area | 119 Toilet | 6'-0" × 8'-0" | 48 | SF | A-101 |
| Room area | 120 Kitchen | 20'-0" × 30'-0", less 8'-0" × 10'-0" (121) | 520 | SF | A-101 |
| Room area | 121 Pantry | 8'-0" × 10'-0" | 80 | SF | A-101 |
| Room area | 122 Threes | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 124) | 732 | SF | A-101 |
| Room area | 123 Pre-K | 26'-0" × 30'-0", less 6'-0" × 8'-0" (half of 124) | 732 | SF | A-101 |
| Room area | 124 Toilet | 12'-0" × 8'-0" | 96 | SF | A-101 |
| Room area | 125 Big Room | 36'-0" × 42'-0", less 12'-0" × 10'-0" (126) | 1392 | SF | A-101 |
| Room area | 126 Storage | 12'-0" × 10'-0" | 120 | SF | A-101 |
| Room area, total | All 26 rooms | Sum of the 26 rooms above | 11584 | SF | A-101 |
| B. FLOOR, ROOF AND SLAB |   |   |   |   |   |
| Low roof volume, floor and roof | All except 125, 126 | 164'-0" × 38'-0" + 128'-0" × 30'-0" | 10072 | SF | A-101, A-131 |
| High roof volume, floor and roof | 125, 126 | 36'-0" × 42'-0" | 1512 | SF | A-101, A-131 |
| Skylights SK-1, low roof | 112 | 4 × (4'-0" × 4'-0") roof opening | 64 | SF | A-131, A-601 |
| Slab exposed perimeter | All façades | N 128'-0" + 36'-0"; E 80'-0"; S 164'-0"; W 68'-0" + 12'-0" | 488 | ft | A-101 |
| C. GROSS EXTERIOR WALL |   |   |   |   |   |
| Gross wall, EW-1 | North | 128'-0" × 12'-0" (slab to low deck) | 1536 | SF | A-101, A-201 |
| Gross wall, EW-2 | North | 36'-0" × 18'-0" (slab to high deck) | 648 | SF | A-101, A-201 |
| Gross wall, EW-1 | East | 38'-0" × 12'-0" | 456 | SF | A-101, A-201 |
| Gross wall, EW-2 | East | 42'-0" × 18'-0" | 756 | SF | A-101, A-201 |
| Gross wall, EW-1 | South | 164'-0" × 12'-0" | 1968 | SF | A-101, A-201 |
| Gross wall, EW-2 | South | 36'-0" × 6'-0" (all above low roof, +12'-0" to +18'-0") | 216 | SF | A-201 note 2, A-301 |
| Gross wall, EW-1 | West | 68'-0" × 12'-0" | 816 | SF | A-101, A-201 |
| Gross wall, EW-2 | West | 12'-0" × 18'-0" (from slab) + 30'-0" × 6'-0" (above low roof) | 396 | SF | A-101, A-201 note 2 |
| Gross wall, total | All façades | Sum of the eight walls above. Parapets left out (2'-0" above each deck) | 6792 | SF | A-201 |
| D. DOOR TEST: GLASS MORE THAN HALF OF DOOR? |   |   |   |   |   |
| Glass share, D1 | 114 | 2 × (28 in. × 72 in. ÷ 144) ÷ (6'-0" × 7'-0"). Over half: fenestration | 0.6667 |   | A-601 |
| Glass share, D2 | Classrooms, 125 | (28 in. × 72 in. ÷ 144) ÷ (3'-0" × 7'-0"). Over half: fenestration | 0.6667 |   | A-601 |
| Glass share, D4 | 111, 112 | (6 in. × 27 in. ÷ 144) ÷ (3'-0" × 7'-0"). Under half: opaque door | 0.0536 |   | A-601 |
| Glass share, D3 | 120 | No glass: opaque door | 0 |   | A-601 |
| E. FENESTRATION, BY FAÇADE AND WALL TYPE |   |   |   |   |   |
| Fenestration in EW-1 | North | SF1 net of D1 (16×10 − 6×7 = 118) + D1 (6×7 = 42) + 4 A (6×5 = 30) + 4 B (3×5 = 15) + 2 C (4×3 = 12) + 2 D2 (3×7 = 21) | 406 | SF | A-101, A-201, A-601 |
| Fenestration in EW-2 | North | 1 SF2 (12×9 = 108) | 108 | SF | A-101, A-201, A-601 |
| Fenestration in EW-1 | East | None | 0 | SF | A-101, A-201, A-601 |
| Fenestration in EW-2 | East | 6 D (4×3 = 12) + 1 D2 (3×7 = 21) | 93 | SF | A-101, A-201, A-601 |
| Fenestration in EW-1 | South | 12 A (6×5 = 30) + 6 D2 (3×7 = 21) | 486 | SF | A-101, A-201, A-601 |
| Fenestration in EW-2 | South | 3 E (6×2 = 12) | 36 | SF | A-101, A-201, A-601 |
| Fenestration in EW-1 | West | 3 A (6×5 = 30) | 90 | SF | A-101, A-201, A-601 |
| Fenestration in EW-2 | West | None | 0 | SF | A-101, A-201, A-601 |

… (31 more rows in the original file)

**Sheet: Reference**

| Reference values for tab 5 |   |   |
|---|---|---|
| Films, boards and effective framed-cavity values follow ASHRAE 90.1-2013 Normative Appendix A. |   |   |
| Layer | R-value |   |
| Exterior air film, all surfaces | 0.17 |   |
| Interior air film, wall (horizontal heat flow) | 0.68 |   |
| Interior air film, roof (heat flow up) | 0.61 |   |
| Gypsum board or gypsum sheathing, 1/2 in. | 0.45 |   |
| Gypsum board, 5/8 in. | 0.56 |   |
| Gypsum roof cover board, 1/2 in. | 0.45 |   |
| Membranes, vapor retarders, air barriers | 0 |   |
| Steel roof deck | 0 |   |
| Drained or ventilated cavity and all cladding outside it | 0 |   |
| Steel stud wall: effective R of framing and cavity insulation together (Table A9.2-2) |   |   |
| Stud depth and rated cavity R | 16 in. on center | 24 in. on center |
| 3.5 in., R-11 | 5.5 | 6.6 |
| 3.5 in., R-13 | 6 | 7.2 |
| 3.5 in., R-15 | 6.4 | 7.8 |
| 6.0 in., R-19 | 7.1 | 8.6 |
| 6.0 in., R-21 | 7.4 | 9 |
| 8.0 in., R-25 | 7.8 | 9.6 |
