# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L4-2026-07\_dust\_collection\_duct\_design.xlsx

[Open the file](output/L4-2026-07_dust_collection_duct_design.xlsx) · Excel workbook, 58 KB

**Sheet: Summary**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |
|---|---|---|
| Line 4 dust collection: design summary |   |   |
| Project L4-2026-07. Designed to ES-14 Rev 3 from drawing L4-M-401 Rev B, hood schedule L4-HS-01 Rev 2 and quotation TP-26-1187. |   |   |
| Results |   |   |
| Item | Value | Unit or note |
| Total airflow at the ES-14 minimums | 7075 | cfm |
| Final design airflow | 7390 | cfm |
| Fan static pressure | 12.4349 | in. wg |
| Collector DC-4 | BF-100 | Air-to-cloth 6.01 cfm per ft² |
| Isolation valve IV-4 | 18 | At 4,182 fpm |
| Fan FN-4 | HBI-245 | At 2,556 rpm, 18.6 bhp |
| Motor | 25 | Needs at least 21.4 hp |
| Tri-Parish order, before sales tax | 58250 | Delivered |
| ES-14 checks |   |   |
| Requirement | Result | Detail |
| Every hood at or above its minimum airflow | OK | Table 1 |
| Every duct within its velocity limits | OK | 21 segments; dirty side 3,580 to 5,215 fpm |
| Every junction at a ratio of 1.05 or less | OK | Highest is 1.045, at B |
| No correction left open at the starting flows | OK | Section 6 |
| Elevator lifts need no head pickup | OK | Lifts 22 ft and 24 ft; limit 30 ft |
| Air-to-cloth ratio | OK | Limit 6.5 cfm per ft² |
| Valve velocity in range, and size matches the main | OK | 3,500 to 5,000 fpm |
| Fan speed under maximum | OK | Maximum 2,800 rpm |
| Motor at least 1.15 × bhp | OK | Section 7 |
| To confirm |   |   |
| 1.  Fan FN-4 inlet and outlet sizes are not in the quotation. They are needed to match the 22 in. duct at M and N. |   |   |
| 2.  Location of valve IV-4 needs the vendor's certification for NFPA 660. Both points are in section 7 of the Selection sheet. |   |   |
| Basis and assumptions |   |   |
| 1.  Hood flows are rounded up to 5 cfm. |   |   |
| 2.  Material class of each submain follows ES-14 section 3: the west submain and the main carry field-run dust (4,000 fpm); the east submain carries cleaned dust only (3,500 fpm). |   |   |
| 3.  Each submain is charged a 60° elbow and the Y entry coefficient at J (drawing note 5 and Detail 1). |   |   |
| 4.  The stack and fan outlet carry only straight-duct friction. Fan inlet and outlet transitions are not included, as their sizes are not quoted. |   |   |
| 5.  No margin is added beyond the collector dirty loss, as ES-14 section 7 directs. |   |   |
| Sheets |   |   |
| Hood Airflow | Minimum and design airflow for the ten hoods |   |
| Duct Schedule | For the sheet metal shop; prints on two letter pages |   |
| Static Pressure | Segment losses, junction balance, fan static pressure |   |
| Selection | Order, with the comparison behind each choice |   |
| Size Trials | First-trial sizes and why they changed |   |
| Segment Data | Drawing geometry and the chosen diameters (input) |   |
| Reference | ES-14 tables and Tri-Parish data (input) |   |
| Yellow cells with blue figures are inputs. All other figures are formulas. |   |   |

**Sheet: Hood Airflow**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hood airflow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ES-14 section 2 and Table 1, with data from hood schedule L4-HS-01 Rev 2. Yellow cells are inputs; everything else is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Minimum airflow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hood | Equipment tag | Equipment | Hood type | Open area, ft² | Casing, ft | Casing, ft | Lift, ft | Belt width, in. | Belt speed, fpm | Deck, ft | Deck, ft | Maker's airflow, cfm | From rate, cfm | From open-area floor, cfm | Minimum airflow, cfm |
| 1 | BU-401 | Bulk bag unloader | Dump hood | 4.5 |   |   |   |   |   |   |   |   | 900 | – | 900 |
| 2 | BE-402 | Bucket elevator, field-run beans | Bucket elevator boot |   | 3.5 | 1 | 22 |   |   |   |   |   | 350 | – | 350 |
| 3 | SC-403 | Two-deck screen cleaner | Enclosed screen | 5 |   |   |   |   |   | 4 | 8 |   | 1600 | 1000 | 1600 |
| 4 | DS-404 | Destoner | Maker's airflow |   |   |   |   |   |   |   |   | 1200 | 1200 | – | 1200 |
| 5 | BC-405 | Belt conveyor, loading point | Belt transfer | 1.2 |   |   |   | 18 | 180 |   |   |   | 525 | 180 | 525 |
| 6 | BE-406 | Bucket elevator, cleaned beans | Bucket elevator boot |   | 3 | 1 | 24 |   |   |   |   |   | 300 | – | 300 |
| 7 | BN-407 | Surge bin, 120 cu ft | Bin vent | 2 |   |   |   |   |   |   |   |   | 400 | – | 400 |
| 8 | BC-409 | Belt conveyor, loading point | Belt transfer | 2.5 |   |   |   | 24 | 240 |   |   |   | 1000 | 500 | 1000 |
| 9 | PK-410 | VFFS bagger, 1 lb and 2 lb | Bag fill head |   |   |   |   |   |   |   |   |   | 400 | – | 400 |
| 10 | PK-411 | VFFS bagger, 4 lb and 10 lb | Bag fill head |   |   |   |   |   |   |   |   |   | 400 | – | 400 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 7075 |
| 2. Design airflow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hood | Equipment tag | Equipment | Material class | Branch | Branch dia., in. | Min. velocity, fpm | Flow to hold velocity, cfm | Flow set by designer, cfm | Starting flow, cfm | Balance ratio at start | Design airflow, cfm | Over minimum, % | Branch velocity, fpm | What sets the design airflow |   |
| 1 | BU-401 | Bulk bag unloader | Field-run | 1-A | 6.5 | 4000 | 921.752 | 1050 | 1050 | End run | 1050 | 0.1667 | 4556.54 | Set to balance at A; see Size Trials. |   |
| 2 | BE-402 | Bucket elevator, field-run beans | Field-run | 2-A | 4 | 4000 | 349.066 |   | 350 | 1.0044 | 350 | 0 | 4010.7 | ES-14 minimum. In balance at A. |   |
| 3 | SC-403 | Two-deck screen cleaner | Field-run | 3-B | 7.5 | 4000 | 1227.18 |   | 1600 | 1.0448 | 1600 | 0 | 5215.19 | ES-14 minimum. In balance at B. |   |
| 4 | DS-404 | Destoner | Field-run | 4-C | 6.5 | 4000 | 921.752 |   | 1200 | 1.0354 | 1200 | 0 | 5207.47 | Maker's airflow. In balance at C. |   |
| 5 | BC-405 | Belt conveyor, loading point | Cleaned | 5-D | 4.5 | 3500 | 386.563 |   | 525 | 1.017 | 525 | 0 | 4753.43 | ES-14 minimum. In balance at D. |   |
| 6 | BE-406 | Bucket elevator, cleaned beans | Cleaned | 6-H | 4 | 3500 | 305.433 | 370 | 370 | 1.0153 | 370 | 0.2333 | 4239.89 | Set to balance at H; see Size Trials. |   |
| 7 | BN-407 | Surge bin, 120 cu ft | Cleaned | 7-G | 4 | 3500 | 305.433 |   | 400 | 1.044 | 400 | 0 | 4583.66 | ES-14 minimum. In balance at G. |   |
| 8 | BC-409 | Belt conveyor, loading point | Cleaned | 8-F | 6.5 | 3500 | 806.533 |   | 1000 | 1.1375 | 1070 | 0.07 | 4643.33 | Corrected for balance at F. |   |
| 9 | PK-410 | VFFS bagger, 1 lb and 2 lb | Cleaned | 9-E | 4.5 | 3500 | 386.563 |   | 400 | 1.1106 | 425 | 0.0625 | 3848.01 | Corrected for balance at E. |   |
| 10 | PK-411 | VFFS bagger, 4 lb and 10 lb | Cleaned | 10-E | 4.5 | 3500 | 386.563 |   | 400 | End run | 400 | 0 | 3621.66 | ES-14 minimum. End run of east submain. |   |
| Total |   |   |   |   |   |   |   |   | 7295 |   | 7390 | 0.0445 |   |   |   |
| Starting flow is the largest of the ES-14 minimum, the flow that holds transport velocity in the chosen duct, and any flow set by the designer, rounded up to 5 cfm. Design airflow is the starting flow after the ES-14 section 6 correction, Q × √(SP higher / SP lower), worked on the Static Pressure … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Duct Schedule**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Duct schedule, Line 4 dust collection DC-4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project L4-2026-07. Segments as named on drawing L4-M-401 Rev B. Round galvanized steel, welded or flanged, bonded and grounded (ES-14 section 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Segments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Type | Airflow, cfm | Diameter, in. | Gauge | Vertical | Level | Total length | Hood take-off | 90° elbows | 60° elbows | Elbow CL radius, in. | Entry fitting at downstream end | Velocity, fpm | Remarks |
| 1-A | Branch | 1050 | 6.5 | 20 | 10'-6" | 34'-0" | 44'-6" | Tapered 45° | 2 | – | 13 | – | 4556.54 | Hood 1, BU-401 |
| 2-A | Branch | 350 | 4 | 20 | 15'-0" | 19'-0" | 34'-0" | Tapered 45° | 2 | 1 | 8 | Branch 30° | 4010.7 | Hood 2, BE-402 |
| A-B | Submain | 1400 | 8 | 20 | – | 9'-0" | 9'-0" | – | – | – | – | – | 4010.7 |   |
| 3-B | Branch | 1600 | 7.5 | 20 | 7'-0" | 20'-0" | 27'-0" | Tapered 45° | 1 | 1 | 15 | Branch 30° | 5215.19 | Hood 3, SC-403 |
| B-C | Submain | 3000 | 11 | 18 | – | 9'-0" | 9'-0" | – | – | – | – | – | 4545.78 |   |
| 4-C | Branch | 1200 | 6.5 | 20 | 9'-0" | 18'-0" | 27'-0" | Tapered 45° | 1 | 1 | 13 | Branch 30° | 5207.47 | Hood 4, DS-404 |
| C-D | Submain | 4200 | 13 | 18 | – | 7'-0" | 7'-0" | – | – | – | – | – | 4556.54 |   |
| 5-D | Branch | 525 | 4.5 | 20 | 13'-0" | 18'-0" | 31'-0" | Tapered 45° | 1 | 1 | 9 | Branch 30° | 4753.43 | Hood 5, BC-405 |
| D-J | Submain | 4725 | 14 | 18 | – | 6'-0" | 6'-0" | – | – | 1 | 28 | Y leg 30° | 4419.96 | West leg of the double branch at J |
| 10-E | Branch | 400 | 4.5 | 20 | 8'-0" | 37'-0" | 45'-0" | Tapered 45° | 2 | – | 9 | – | 3621.66 | Hood 10, PK-411 |
| 9-E | Branch | 425 | 4.5 | 20 | 8'-0" | 28'-0" | 36'-0" | Tapered 45° | 1 | 1 | 9 | Branch 30° | 3848.01 | Hood 9, PK-410 |
| E-F | Submain | 825 | 6.5 | 20 | – | 9'-0" | 9'-0" | – | – | – | – | – | 3580.14 |   |
| 8-F | Branch | 1070 | 6.5 | 20 | 10'-0" | 21'-0" | 31'-0" | Tapered 45° | 1 | 1 | 13 | Branch 30° | 4643.33 | Hood 8, BC-409 |
| F-G | Submain | 1895 | 9.5 | 18 | – | 9'-0" | 9'-0" | – | – | – | – | – | 3849.77 |   |
| 7-G | Branch | 400 | 4 | 20 | 3'-0" | 16'-0" | 19'-0" | Flanged end | 1 | 1 | 8 | Branch 30° | 4583.66 | Hood 7, BN-407 |
| G-H | Submain | 2295 | 9.5 | 18 | – | 7'-0" | 7'-0" | – | – | – | – | – | 4662.38 |   |
| 6-H | Branch | 370 | 4 | 20 | 15'-0" | 21'-0" | 36'-0" | Tapered 45° | 2 | 1 | 8 | Branch 30° | 4239.89 | Hood 6, BE-406 |
| H-J | Submain | 2665 | 11 | 18 | – | 13'-0" | 13'-0" | – | – | 1 | 22 | Y leg 30° | 4038.17 | East leg of the double branch at J |
| J-K | Main | 7390 | 18 | 16 | 6'-0" | 17'-0" | 23'-0" | – | 2 | – | 36 | – | 4181.88 | Isolation valve IV-4, 18 in., in this run |
| L-M | Clean-air duct | 7390 | 22 | 18 | 15'-0" | 9'-0" | 24'-0" | – | 2 | – | 44 | – | 2799.44 | Clean-air side |
| N-P | Stack | 7390 | 22 | 18 | 30'-0" | – | 30'-0" | – | – | – | – | – | 2799.44 | No-loss stack head at P |
| 2. Junction fittings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Junction | Fitting | Straight run in |   | Branch in |   | Leaving |   | Gauge | Transition at junction |   |   |   |   |   |
| A | 30° branch | 1-A | 6.5 | 2-A | 4 | A-B | 8 | 20 | 6.5 in. to 8.0 in. |   |   |   |   |   |
| B | 30° branch | A-B | 8 | 3-B | 7.5 | B-C | 11 | 18 | 8.0 in. to 11.0 in. |   |   |   |   |   |
| C | 30° branch | B-C | 11 | 4-C | 6.5 | C-D | 13 | 18 | 11.0 in. to 13.0 in. |   |   |   |   |   |
| D | 30° branch | C-D | 13 | 5-D | 4.5 | D-J | 14 | 18 | 13.0 in. to 14.0 in. |   |   |   |   |   |
| E | 30° branch | 10-E | 4.5 | 9-E | 4.5 | E-F | 6.5 | 20 | 4.5 in. to 6.5 in. |   |   |   |   |   |
| F | 30° branch | E-F | 6.5 | 8-F | 6.5 | F-G | 9.5 | 18 | 6.5 in. to 9.5 in. |   |   |   |   |   |
| G | 30° branch | F-G | 9.5 | 7-G | 4 | G-H | 9.5 | 18 | None |   |   |   |   |   |
| H | 30° branch | G-H | 9.5 | 6-H | 4 | H-J | 11 | 18 | 9.5 in. to 11.0 in. |   |   |   |   |   |
| J | Double Y, 30° | D-J | 14 | H-J | 11 | J-K | 18 | 16 | Both legs into 18.0 in. |   |   |   |   |   |
| 3. Notes for the shop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  Lengths are duct centerline lengths to the intersections of centerlines (drawing note 1). They are not cut lengths: deduct the take-up of elbows, branch fittings, flanges and the valve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  At each 30° entry, lengths are measured square to the submain. Lay out the 60° elbow and the 30° diagonal from Detail 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Elbows are five-piece, centerline radius 2.0 diameters, in the gauge of their segment. Gauges are the ES-14 minimums. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.  No blast gates or dampers anywhere on the dirty-air side (hoods to K). The system balances on the diameters listed; do not substitute sizes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.  Hold the connections at K, L, M and N, and the valve gap in J-K, until Tri-Parish certified drawings arrive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Static Pressure**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Static pressure calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ES-14 velocity pressure method, standard air 0.075 lb/ft³. Pressures in in. wg, coefficients in velocity pressures (VP). Worked at the final design airflows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Loss in each segment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Airflow, cfm | Dia., in. | Area, ft² | Limits, fpm | Velocity, fpm | Velocity check | VP | Hf, VP/ft | Length, ft | Friction, VP | Accel., VP | Hood entry, VP | Elbows, VP | Branch / Y entry, VP | Total, VP |
| 1-A | 1050 | 6.5 | 0.2304 | 4,000 – 6,000 | 4556.54 | OK | 1.2944 | 0.0387 | 44.5 | 1.7242 | 1 | 0.25 | 0.38 | 0 | 3.3542 |
| 2-A | 350 | 4 | 0.0873 | 4,000 – 6,000 | 4010.7 | OK | 1.0029 | 0.0709 | 34 | 2.4108 | 1 | 0.25 | 0.5073 | 0.18 | 4.3481 |
| A-B | 1400 | 8 | 0.3491 | 4,000 – 5,000 | 4010.7 | OK | 1.0029 | 0.0304 | 9 | 0.2732 | 0 | 0 | 0 | 0 | 0.2732 |
| 3-B | 1600 | 7.5 | 0.3068 | 4,000 – 6,000 | 5215.19 | OK | 1.6956 | 0.0322 | 27 | 0.8687 | 1 | 0.25 | 0.3173 | 0.18 | 2.616 |
| B-C | 3000 | 11 | 0.66 | 4,000 – 5,000 | 4545.78 | OK | 1.2883 | 0.0204 | 9 | 0.1832 | 0 | 0 | 0 | 0 | 0.1832 |
| 4-C | 1200 | 6.5 | 0.2304 | 4,000 – 6,000 | 5207.47 | OK | 1.6906 | 0.0383 | 27 | 1.0352 | 1 | 0.25 | 0.3173 | 0.18 | 2.7825 |
| C-D | 4200 | 13 | 0.9218 | 4,000 – 5,000 | 4556.54 | OK | 1.2944 | 0.0166 | 7 | 0.1161 | 0 | 0 | 0 | 0 | 0.1161 |
| 5-D | 525 | 4.5 | 0.1104 | 3,500 – 6,000 | 4753.43 | OK | 1.4087 | 0.0606 | 31 | 1.8776 | 1 | 0.25 | 0.3173 | 0.18 | 3.6249 |
| D-J | 4725 | 14 | 1.069 | 4,000 – 5,000 | 4419.96 | OK | 1.218 | 0.0152 | 6 | 0.0911 | 0 | 0 | 0.1273 | 0.18 | 0.3984 |
| 10-E | 400 | 4.5 | 0.1104 | 3,500 – 6,000 | 3621.66 | OK | 0.8177 | 0.0619 | 45 | 2.7848 | 1 | 0.25 | 0.38 | 0 | 4.4148 |
| 9-E | 425 | 4.5 | 0.1104 | 3,500 – 6,000 | 3848.01 | OK | 0.9231 | 0.0616 | 36 | 2.2172 | 1 | 0.25 | 0.3173 | 0.18 | 3.9645 |
| E-F | 825 | 6.5 | 0.2304 | 3,500 – 5,000 | 3580.14 | OK | 0.7991 | 0.0395 | 9 | 0.3554 | 0 | 0 | 0 | 0 | 0.3554 |
| 8-F | 1070 | 6.5 | 0.2304 | 3,500 – 6,000 | 4643.33 | OK | 1.3442 | 0.0387 | 31 | 1.1993 | 1 | 0.25 | 0.3173 | 0.18 | 2.9466 |
| F-G | 1895 | 9.5 | 0.4922 | 3,500 – 5,000 | 3849.77 | OK | 0.924 | 0.0247 | 9 | 0.2221 | 0 | 0 | 0 | 0 | 0.2221 |
| 7-G | 400 | 4 | 0.0873 | 3,500 – 6,000 | 4583.66 | OK | 1.3098 | 0.0702 | 19 | 1.3331 | 1 | 0.49 | 0.3173 | 0.18 | 3.3204 |
| G-H | 2295 | 9.5 | 0.4922 | 3,500 – 5,000 | 4662.38 | OK | 1.3552 | 0.0243 | 7 | 0.1701 | 0 | 0 | 0 | 0 | 0.1701 |
| 6-H | 370 | 4 | 0.0873 | 3,500 – 6,000 | 4239.89 | OK | 1.1207 | 0.0706 | 36 | 2.5414 | 1 | 0.25 | 0.5073 | 0.18 | 4.4787 |
| H-J | 2665 | 11 | 0.66 | 3,500 – 5,000 | 4038.17 | OK | 1.0166 | 0.0205 | 13 | 0.2671 | 0 | 0 | 0.1273 | 0.18 | 0.5744 |
| J-K | 7390 | 18 | 1.7671 | 4,000 – 5,000 | 4181.88 | OK | 1.0903 | 0.0112 | 23 | 0.2579 | 0 | 0 | 0.38 | 0 | 0.6379 |
| L-M | 7390 | 22 | 2.6398 | ≤ 3,000 | 2799.44 | OK | 0.4886 | 0.0091 | 24 | 0.2173 | 0 | 0 | 0.38 | 0 | 0.5973 |
| N-P | 7390 | 22 | 2.6398 | ≤ 3,000 | 2799.44 | OK | 0.4886 | 0.0091 | 30 | 0.2716 | 0 | 0 | 0 | 0 | 0.2716 |
| Zero carried in means the duct starts at a hood, or at the fan outlet (N-P). L-M starts from the SP at K plus the collector flange-to-flange loss. Static pressures are suction, except N-P, which is pressure at the fan outlet. VP rise: where the leaving duct has a higher VP than VPr, the difference … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Balance at each junction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Junction | Submain duct | SP at junction | Branch duct | Hood starting flow, cfm | Velocity at start, fpm | VP | SP at junction | Ratio at start, higher / lower | Lower side | ES-14 action |   |   | Corrected flow, cfm | Final SP, submain | Final SP, branch |
| A | 1-A | 4.3416 | 2-A | 350 | 4010.7 | 1.0029 | 4.3605 | 1.0044 | Submain | Accept |   |   | 350 | 4.3416 | 4.3605 |
| B | A-B | 4.6345 | 3-B | 1600 | 5215.19 | 1.6956 | 4.4359 | 1.0448 | Branch | Accept |   |   | 1600 | 4.6345 | 4.4359 |
| C | B-C | 4.8705 | 4-C | 1200 | 5207.47 | 1.6906 | 4.7041 | 1.0354 | Branch | Accept |   |   | 1200 | 4.8705 | 4.7041 |
| D | C-D | 5.0208 | 5-D | 525 | 4753.43 | 1.4087 | 5.1063 | 1.017 | Submain | Accept |   |   | 525 | 5.0208 | 5.1063 |
| E | 10-E | 3.6101 | 9-E | 400 | 3621.66 | 0.8177 | 3.2506 | 1.1106 | Branch | Raise branch flow |   |   | 425 | 3.6101 | 3.6598 |
| F | E-F | 3.9438 | 8-F | 1000 | 4339.56 | 1.1741 | 3.467 | 1.1375 | Branch | Raise branch flow |   |   | 1070 | 3.9438 | 3.9608 |
| G | F-G | 4.166 | 7-G | 400 | 4583.66 | 1.3098 | 4.3492 | 1.044 | Submain | Accept |   |   | 400 | 4.166 | 4.3492 |
| H | G-H | 4.9438 | 6-H | 370 | 4239.89 | 1.1207 | 5.0195 | 1.0153 | Submain | Accept |   |   | 370 | 4.9438 | 5.0195 |
| J | D-J | 5.5916 | H-J | – | – | – | 5.6034 | 1.0021 | West (D-J) | Accept |   |   | – | 5.5916 | 5.6034 |
| Submain SP is at the corrected flows of every hood upstream. At J the two entering ducts are the west submain (D-J) and the east submain (H-J). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Fan static pressure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SP at K, collector inlet |   |   |   | 7.4989 |   |   |   |   |   |   |   |   |   |   |   |
| Collector loss, flange to flange, dirty |   |   |   | 5 |   |   |   |   |   |   |   |   |   |   |   |
| SP at M, fan inlet (suction) |   |   |   | 12.7907 |   |   |   |   |   |   |   |   |   |   |   |
| SP at N, fan outlet |   |   |   | 0.1327 |   |   |   |   |   |   |   |   |   |   |   |
| VP at M, fan inlet |   |   |   | 0.4886 |   |   |   |   |   |   |   |   |   |   |   |
| Fan SP (inlet + outlet − VP) |   |   |   | 12.4349 |   |   |   |   |   |   |   |   |   |   |   |
| Fan airflow, cfm |   |   |   | 7390 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Selection**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Equipment selection |   |   |   |   |   |   |   |   |   |   |   |   |
| Tri-Parish quotation TP-26-1187, 2 December 2026. Prices held to 31 December 2026; delivered, sales tax not included, terms net 30; delivery 10 to 12 weeks from order. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Order |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   | Order |   | Rating at the design duty |   |   |   |   |   |   | Price, \$ |
| Bag filter DC-4 |   |   | BF-100 |   | Air-to-cloth 6.01 (limit 6.5). Inlet collar 18 in., outlet collar 22 in. |   |   |   |   |   |   | 40900 |
| Isolation flap valve IV-4 |   |   | 18 |   | Duct velocity 4,182 fpm in segment J-K (valve range 3,500 to 5,000) |   |   |   |   |   |   | 5820 |
| Fan FN-4 |   |   | HBI-245 |   | 7,390 cfm at 12.43 in. wg fan SP; 2,556 rpm; 18.6 bhp |   |   |   |   |   |   | 8650 |
| Motor with drive and guard |   |   | 25 |   | TEFC premium, 460 V, 3 ph. Sheaves for 2,556 rpm fan speed |   |   |   |   |   |   | 2880 |
| Total, before sales tax |   |   |   |   |   |   |   |   |   |   |   | 58250 |
| 2. Duty |   |   |   |   |   |   |   |   |   |   |   |   |
| Final design airflow, cfm |   |   |   | 7390 |   |   |   |   |   |   |   |   |
| Fan static pressure, in. wg |   |   |   | 12.4349 |   |   |   |   |   |   |   |   |
| Collector loss, dirty, in. wg |   |   |   | 5 |   |   |   |   |   |   |   |   |
| Valve IV-4 loss, in. wg |   |   |   | 1.2 |   |   |   |   |   |   |   |   |
| Velocity at valve (segment J-K), fpm |   |   |   | 4181.88 |   |   |   |   |   |   |   |   |
| Main duct J-K diameter, in. |   |   |   | 18 |   |   |   |   |   |   |   |   |
| Clean-air duct L-M diameter, in. |   |   |   | 22 |   |   |   |   |   |   |   |   |
| Stack N-P diameter, in. |   |   |   | 22 |   |   |   |   |   |   |   |   |
| 3. Collector: smallest filter at or under 6.5 cfm per ft² |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Cloth, ft² | Air-to-cloth | Price, \$ | Result |   |   |   |   |   |   |   |   |
| BF-64 | 788 | 9.3782 | 31400 | Over limit |   |   |   |   |   |   |   |   |
| BF-81 | 997 | 7.4122 | 35850 | Over limit |   |   |   |   |   |   |   |   |
| BF-100 | 1230 | 6.0081 | 40900 | OK |   |   |   |   |   |   |   |   |
| BF-100 | Selected |   |   |   |   |   |   |   |   |   |   |   |
| 4. Isolation valve: same size as the main duct, so no transitions are needed |   |   |   |   |   |   |   |   |   |   |   |   |
| Size, in. | Velocity in this size, fpm | In valve range | Main duct size | Price, \$ |   |   |   |   |   |   |   |   |
| 16 | 5292.7 | No | – | 5150 |   |   |   |   |   |   |   |   |
| 17 | 4688.34 | OK | – | 5480 |   |   |   |   |   |   |   |   |
| 18 | 4181.88 | OK | Selected | 5820 |   |   |   |   |   |   |   |   |
| 19 | 3753.27 | OK | – | 6240 |   |   |   |   |   |   |   |   |
| 20 | 3387.33 | No | – | 6690 |   |   |   |   |   |   |   |   |
| 5. Fan: lowest brake horsepower among those that meet the duty within maximum speed |   |   |   |   |   |   |   |   |   |   |   |   |
| Table rows used | Lower | Upper | Fraction |   |   |   |   |   |   |   |   |   |
| cfm | 7000 | 7500 | 0.78 |   |   |   |   |   |   |   |   |   |
| in. wg | 12 | 13 | 0.4349 |   |   |   |   |   |   |   |   |   |
| Fan | rpm: low cfm, low SP | rpm: low cfm, high SP | rpm: high cfm, low SP | rpm: high cfm, high SP | Speed at duty, rpm | bhp: low cfm, low SP | bhp: low cfm, high SP | bhp: high cfm, low SP | bhp: high cfm, high SP | bhp at duty | Max. rpm | Result |
| HBI-222 | 2867 | – | – | – | – | 17.1 | – | – | – | – | 2900 | Outside rating table |
| HBI-245 | 2494 | 2577 | 2528 | 2610 | 2556.27 | 17 | 18.4 | 18.2 | 19.7 | 18.5787 | 2800 | OK, lowest bhp |
| HBI-300 | 1933 | 2006 | 1945 | 2017 | 1973.77 | 18.2 | 20 | 19.2 | 21 | 19.7628 | 2250 | OK, higher bhp |
| HBI-245 | Selected. Speed at duty, rpm |   |   | 2556.27 | Brake horsepower at duty |   |   |   | 18.5787 |   |   |   |
| 6. Motor |   |   |   |   |   |   |   |   |   |   |   |   |
| Nameplate needed: 1.15 × bhp at duty, hp |   |   |   | 21.3655 |   |   |   |   |   |   |   |   |
| Next standard size up, hp |   |   |   | 25 |   |   |   |   |   |   |   |   |
| 7. To state or confirm on the order |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.  Fan FN-4: inlet centerline at EL 5'-0" and vertical discharge at EL 8'-0", as Section A-A. The quotation does not give the fan inlet and outlet sizes; ask Tri-Parish for them so that the 22 in. duct can be matched at M and N. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Valve IV-4: the drawing places it about 12½ ft downstream of J, which leaves about 10½ ft of duct to the collector inlet. Tri-Parish to certify that location for NFPA 660 isolation, as ES-14 section 1 requires. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Collector DC-4: explosion vents and isolation certified by Tri-Parish for Kst 92 bar·m/s and Pmax 7.6 bar, the values in their quotation. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Size Trials**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Size trials |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How the sizes and starting flows were reached. First trials use the largest shop size that holds transport velocity at the ES-14 minimum airflow. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Branches |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Branch | Trial | Dia., in. | Airflow, cfm | Velocity, fpm | VP | Branch SP, in. wg | Other duct at junction | Other duct SP, in. wg | Ratio, higher / lower | Lower side | Outcome | Final dia., in. | Final airflow, cfm |
| 1-A | First | 6 | 900 | 4583.66 | 1.3098 | 4.6248 | 2-A | 4.3605 | 1.0606 | 2-A | Correct the flow on 2-A | 6.5 | 1050 |
| 1-A | Second | 6.5 | 925 | 4014.09 | 1.0045 | 3.3869 | 2-A | 4.3605 | 1.2875 | 1-A | Over 1.20: change size or flow | 6.5 | 1050 |
| 1-A | Third | 6.5 | 1050 | 4556.54 | 1.2944 | 4.3416 | 2-A | 4.3605 | 1.0044 | 1-A | Accept | 6.5 | 1050 |
| 2-A | First | 4 | 350 | 4010.7 | 1.0029 | 4.3605 | 1-A | 4.3416 | 1.0044 | 1-A | Accept | 4 | 350 |
| 3-B | First | 8.5 | 1600 | 4060.27 | 1.0278 | 2.5772 | A-B | 4.6345 | 1.7983 | 3-B | Over 1.20: change size or flow | 7.5 | 1600 |
| 4-C | First | 7 | 1200 | 4490.12 | 1.2569 | 3.3985 | B-C | 4.8705 | 1.4331 | 4-C | Over 1.20: change size or flow | 6.5 | 1200 |
| 5-D | First | 5 | 525 | 3850.28 | 0.9242 | 3.1659 | C-D | 5.0208 | 1.5859 | 5-D | Over 1.20: change size or flow | 4.5 | 525 |
| 9-E | First | 4.5 | 400 | 3621.66 | 0.8177 | 3.2506 | 10-E | 3.6101 | 1.1106 | 9-E | Correct the flow on 9-E | 4.5 | 425 |
| 8-F | First | 7 | 1000 | 3741.77 | 0.8729 | 2.4977 | E-F | 3.9438 | 1.579 | 8-F | Over 1.20: change size or flow | 6.5 | 1070 |
| 7-G | First | 4.5 | 400 | 3621.66 | 0.8177 | 2.5866 | F-G | 4.166 | 1.6106 | 7-G | Over 1.20: change size or flow | 4 | 400 |
| 6-H | First | 4 | 310 | 3552.34 | 0.7867 | 3.5517 | G-H | 4.9438 | 1.3919 | 6-H | Over 1.20: change size or flow | 4 | 370 |
| 6-H | Second | 3.5 | 300 | 4490.12 | 1.2569 | 6.1797 | G-H | 4.9438 | 1.25 | G-H | Over 1.20: change size or flow | 4 | 370 |
| 6-H | Third | 4 | 370 | 4239.89 | 1.1207 | 5.0195 | G-H | 4.9438 | 1.0153 | G-H | Accept | 4 | 370 |
| 1-A: the first trial could be balanced, but it carries a higher static pressure down the whole west submain and needs more air than the maker states at the destoner. At 6½ in. and 1,050 cfm, hoods 2 to 5 all stay at their ES-14 minimums. 10-E, the other end run, is the largest size at its minimum … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Submain G-H, checked at junction J |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Duct | Trial | Dia., in. | Airflow, cfm | Velocity, fpm | VP | SP at H, in. wg | VPr at H | H-J SP at J, in. wg | West SP at J, in. wg | Ratio, higher / lower | Outcome | Final dia., in. | Final airflow, cfm |
| G-H | First | 10 | 2295 | 4207.8 | 1.1038 | 4.6396 | 1.1062 | 5.2235 | 5.5916 | 1.0705 | Raises all five east hoods | 9.5 | 2295 |
| G-H | Second | 9.5 | 2295 | 4662.38 | 1.3552 | 4.9438 | 1.3227 | 5.5277 | 5.5916 | 1.0116 | Accept | 9.5 | 2295 |
| SP at H is taken as the submain value, with 6-H balanced to it. All other submains and the main are the largest shop size that holds transport velocity. The clean-air duct and stack are the smallest size under 3,000 fpm. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Segment Data**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Segment data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Geometry from drawing L4-M-401 Rev B; connection elevations from L4-HS-01 Rev 2. The diameters that drive the whole workbook are chosen here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Duct type | Material class carried | Air side | Diameter, in. | Lower EL, ft | Upper EL, ft | Vertical, ft | Level run 1, ft | Level run 2, ft | Total length, ft | Hood take-off | 90° elbows | 60° elbows | Entry at downstream end | Basis |
| 1-A | Branch | Field-run | Dirty | 6.5 | 7.5 | 18 | 10.5 | 26 | 8 | 44.5 | Tapered 45° | 2 | 0 | – | Riser; 90° elbow at top; 90° elbow into the submain line (note 4). |
| 2-A | Branch | Field-run | Dirty | 4 | 3 | 18 | 15 | 3 | 16 | 34 | Tapered 45° | 2 | 1 | Branch 30° | Side connection; 3 ft level; riser; run to A; Detail 1 at A. |
| A-B | Submain | Field-run | Dirty | 8 |   |   | 0 | 9 |   | 9 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 3-B | Branch | Field-run | Dirty | 7.5 | 11 | 18 | 7 | 20 |   | 27 | Tapered 45° | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| B-C | Submain | Field-run | Dirty | 11 |   |   | 0 | 9 |   | 9 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 4-C | Branch | Field-run | Dirty | 6.5 | 9 | 18 | 9 | 18 |   | 27 | Tapered 45° | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| C-D | Submain | Field-run | Dirty | 13 |   |   | 0 | 7 |   | 7 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 5-D | Branch | Cleaned | Dirty | 4.5 | 5 | 18 | 13 | 18 |   | 31 | Tapered 45° | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| D-J | Submain | Field-run | Dirty | 14 |   |   | 0 | 6 |   | 6 | – | 0 | 1 | Y leg 30° | Straight to J, then 60° elbow and 30° leg (note 5, Detail 1). |
| 10-E | Branch | Cleaned | Dirty | 4.5 | 10 | 18 | 8 | 28 | 9 | 45 | Tapered 45° | 2 | 0 | – | Riser; 90° elbow at top; 90° elbow into the submain line (note 4). |
| 9-E | Branch | Cleaned | Dirty | 4.5 | 10 | 18 | 8 | 28 |   | 36 | Tapered 45° | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| E-F | Submain | Cleaned | Dirty | 6.5 |   |   | 0 | 9 |   | 9 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 8-F | Branch | Cleaned | Dirty | 6.5 | 8 | 18 | 10 | 21 |   | 31 | Tapered 45° | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| F-G | Submain | Cleaned | Dirty | 9.5 |   |   | 0 | 9 |   | 9 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 7-G | Branch | Cleaned | Dirty | 4 | 15 | 18 | 3 | 16 |   | 19 | Flanged end | 1 | 1 | Branch 30° | Riser; 90° elbow at top; run to the submain; Detail 1. |
| G-H | Submain | Cleaned | Dirty | 9.5 |   |   | 0 | 7 |   | 7 | – | 0 | 0 | – | Straight through; no fitting loss. |
| 6-H | Branch | Cleaned | Dirty | 4 | 3 | 18 | 15 | 3 | 18 | 36 | Tapered 45° | 2 | 1 | Branch 30° | Side connection; 3 ft level; riser; run to H; Detail 1 at H. |
| H-J | Submain | Cleaned | Dirty | 11 |   |   | 0 | 13 |   | 13 | – | 0 | 1 | Y leg 30° | Straight to J, then 60° elbow and 30° leg (note 5, Detail 1). |
| J-K | Main | Field-run | Dirty | 18 | 12 | 18 | 6 | 14 | 3 | 23 | – | 2 | 0 | – | Section A-A. Valve IV-4 is in this run. |
| L-M | Clean-air duct | – | Clean | 22 | 5 | 20 | 15 | 4 | 5 | 24 | – | 2 | 0 | – | Section A-A. |
| N-P | Stack | – | Clean | 22 | 8 | 38 | 30 |   |   | 30 | – | 0 | 0 | – | Section A-A. No-loss head at P. |
| Lengths are along duct centerlines to the intersections of centerlines, as dimensioned (drawing note 1). The 30° diagonal at a branch entry is measured as the square run; the drawing gives no offset for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Reference**

| GENTILLY BEAN &amp; RICE COMPANY |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Reference data |   |   |   |   |   |   |   |   |   |   |   |
| Copied from ES-14 Rev 3 (14 March 2025) and Tri-Parish quotation TP-26-1187 (2 December 2026). All other sheets read these values. |   |   |   |   |   |   |   |   |   |   |   |
| ES-14 Table 1. Minimum airflow at the hood |   |   | TP-26-1187 item 1. Bag filters |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Model | Cloth, ft² | Dirty loss, in. wg | Price, \$ |   |   |   |   |   |
| Dump hood, per ft² of open face | 200 | cfm/ft² | BF-64 | 788 | 5 | 31400 |   |   |   |   |   |
| Bucket elevator boot, per ft² of casing | 100 | cfm/ft² | BF-81 | 997 | 5 | 35850 |   |   |   |   |   |
| Lift above which a head pickup is also needed | 30 | ft | BF-100 | 1230 | 5 | 40900 |   |   |   |   |   |
| Enclosed screen, per ft² of plan area | 50 | cfm/ft² |   |   |   |   |   |   |   |   |   |
| Enclosed screen, floor per ft² of hood open area | 200 | cfm/ft² | Item 2. Isolation flap valve IV-4, 3,500 to 5,000 fpm |   |   |   |   |   |   |   |   |
| Belt speed dividing the two belt rates | 200 | fpm | Size, in. | Loss, in. wg | Min. fpm | Max. fpm | Price, \$ |   |   |   |   |
| Belt under 200 fpm, per ft of belt width | 350 | cfm/ft | 16 | 1.2 | 3500 | 5000 | 5150 |   |   |   |   |
| Belt under 200 fpm, floor per ft² of hood open area | 150 | cfm/ft² | 17 | 1.2 | 3500 | 5000 | 5480 |   |   |   |   |
| Belt 200 fpm and over, per ft of belt width | 500 | cfm/ft | 18 | 1.2 | 3500 | 5000 | 5820 |   |   |   |   |
| Belt 200 fpm and over, floor per ft² of hood open area | 200 | cfm/ft² | 19 | 1.2 | 3500 | 5000 | 6240 |   |   |   |   |
| Bin vent, per ft² of open area | 200 | cfm/ft² | 20 | 1.2 | 3500 | 5000 | 6690 |   |   |   |   |
| Bag fill head, per head | 400 | cfm |   |   |   |   |   |   |   |   |   |
|   |   |   | Item 3. Fans and motors |   |   |   |   |   |   |   |   |
| ES-14 Table 2 and section 3. Duct velocity |   |   | Model | Wheel, in. | Max. rpm | Price less motor, \$ |   |   |   |   |   |
| Item | Value | Unit | HBI-222 | 22.25 | 2900 | 7900 |   |   |   |   |   |
| Field-run, minimum | 4000 | fpm | HBI-245 | 24.5 | 2800 | 8650 |   |   |   |   |   |
| Cleaned, minimum | 3500 | fpm | HBI-300 | 30 | 2250 | 11300 |   |   |   |   |   |
| Branch, maximum | 6000 | fpm |   |   |   |   |   |   |   |   |   |
| Submain and main, maximum | 5000 | fpm | Motor, hp | Price with drive, \$ |   |   |   |   |   |   |   |
| Clean-air duct and stack, maximum | 3000 | fpm | 15 | 2050 |   |   |   |   |   |   |   |
|   |   |   | 20 | 2420 |   |   |   |   |   |   |   |
| ES-14 Table 4. Loss coefficients, velocity pressures |   |   | 25 | 2880 |   |   |   |   |   |   |   |
| Item | Value | Unit | 30 | 3310 |   |   |   |   |   |   |   |
| Acceleration at the hood | 1 | VP | 40 | 4150 |   |   |   |   |   |   |   |
| Hood entry, tapered take-off, 45° | 0.25 | VP |   |   |   |   |   |   |   |   |   |
| Hood entry, flanged duct end | 0.49 | VP |   |   |   |   |   |   |   |   |   |
| Elbow, 90° | 0.19 | VP | HBI-222 rating table: speed, rpm |   |   |   |   |   |   |   |   |
| Elbow, 60°, share of the 90° value | 0.67 | × | cfm \\ in. wg | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| Branch entry, 30° | 0.18 | VP | 6000 | 2476 | 2576 | 2673 | 2766 | 2857 | – | – | – |
| Double branch (Y), each entering duct | 0.18 | VP | 6500 | 2532 | 2629 | 2724 | 2815 | – | – | – | – |
| No-loss stack head | 0 | VP | 7000 | 2591 | 2686 | 2778 | 2867 | – | – | – | – |
|   |   |   | 7500 | 2654 | 2747 | 2836 | – | – | – | – | – |
| ES-14 sections 5, 6 and 7. Constants and limits |   |   | 8000 | 2720 | 2810 | 2897 | – | – | – | – | – |
| Item | Value | Unit | 8500 | 2789 | 2876 | – | – | – | – | – | – |
| Velocity pressure constant | 4005 | fpm | 9000 | 2861 | – | – | – | – | – | – | – |
| Friction constant | 0.0307 |   | 9500 | – | – | – | – | – | – | – | – |
| Friction exponent on velocity | 0.533 |   | 10000 | – | – | – | – | – | – | – | – |
| Friction exponent on airflow | 0.612 |   |   |   |   |   |   |   |   |   |   |
| Balance ratio: accept up to | 1.05 |   | HBI-222 rating table: brake horsepower |   |   |   |   |   |   |   |   |
| Balance ratio: correct the flow up to | 1.2 |   | cfm \\ in. wg | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| Air-to-cloth ratio, maximum | 6.5 | cfm/ft² | 6000 | 11 | 12.1 | 13.3 | 14.5 | 15.8 | – | – | – |
| Motor nameplate, minimum multiple of brake horsepower | 1.15 | × | 6500 | 12 | 13.2 | 14.5 | 15.8 | – | – | – | – |
| Hood flows rounded up to the next (office practice) | 5 | cfm | 7000 | 13.1 | 14.4 | 15.7 | 17.1 | – | – | – | – |
|   |   |   | 7500 | 14.4 | 15.7 | 17.1 | – | – | – | – | – |
| ES-14 Table 3. Minimum gauge, and section 4 shop diameters |   |   | 8000 | 15.7 | 17.1 | 18.5 | – | – | – | – | – |
| Diameter from, in. | Dirty-air side, ga | Clean-air side, ga | 8500 | 17 | 18.5 | – | – | – | – | – | – |
| 3 | 20 | 22 | 9000 | 18.5 | – | – | – | – | – | – | – |
| 8.5 | 18 | 20 | 9500 | – | – | – | – | – | – | – | – |
| 15 | 16 | 18 | 10000 | – | – | – | – | – | – | – | – |
| Shop rolls 3 to 10 in. in half-inch steps and 11 to 24 in. in one-inch steps. Available sizes: |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   | HBI-245 rating table: speed, rpm |   |   |   |   |   |   |   |   |
| 3.5 |   |   | cfm \\ in. wg | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| 4 |   |   | 6000 | 2155 | 2251 | 2343 | 2432 | 2518 | 2601 | 2682 | 2760 |
| 4.5 |   |   | 6500 | 2190 | 2284 | 2374 | 2461 | 2546 | 2628 | 2707 | 2785 |
| 5 |   |   | 7000 | 2227 | 2319 | 2408 | 2494 | 2577 | 2657 | 2736 | – |

… (42 more rows in the original file)
