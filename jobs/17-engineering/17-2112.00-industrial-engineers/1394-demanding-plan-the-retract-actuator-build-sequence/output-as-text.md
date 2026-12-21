# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 71-4400\_process\_plan.xlsx

[Open the file](output/71-4400_process_plan.xlsx) · Excel workbook, 55 KB

**Sheet: 71-4410 Rod**

| MFG-114  SHOP ROUTER      DRAFT, NOT RELEASED |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no.: 71-4410-1          Rev: B          Description: PISTON ROD |   |   |   |   |   |   |   |   |   |   |   |
| Material / blank size: 4340 bar Ø2.75, AMS 6414, 22.25 to 22.31 long          Lot size: 12          Pieces per month: 36 |   |   |   |   |   |   |   |   |   |   |   |
| Planner:                                        Date: |   |   |   |   |   |   |   |   |   |   |   |
| Op | WC | Operation | Locate / hold from | In-process dimensions (limits) | Spec / cycle | Time limit or hold | Setup h / lot | Run h | Per (pc, load, charge) | Remarks, masks, tools, inspection | Labor std |
| 10 | S-03 | Saw bar Ø2.75 to length. Tag each blank with S/N and heat no. | Bar in vise | Length 22.25 to 22.31 | AMS 6414, normalized and tempered |   | 0.4 | 0.1 | pc | 22.010 as hardened + .12 facing each end. Includes the .65 tooling extension at the lug end. | SAW-ST |
| 20 | T-14 | Rough turn all ODs, shoulder and ends. Turn tooling extension on lug end. Drill 60° center in piston end and in the extension. | Chuck on bar, turn one end, transfer to second spindle. Finish ODs between the two centers. | Main OD Ø1.776 to 1.780<br>Land Ø1.410 to 1.414<br>Thread blank Ø1.285 to 1.289<br>Lug barrel Ø2.530 to 2.550<br>Extension Ø.870 to .880, .640 to .660 past lug end<br>Shoulder to piston end 2.598 to 2.602<br>Fillet R.060 to .080<br>Overall 22.000 to 22.020<br>Transition taper: .018 per side … |   |   | 1.5 | 2.1 | pc | Hardening stock .036 on dia: bow .0110 + scale .004 + clean-up .003 = .018 per side on 22.0 in. Faces carry .010.<br>NO CENTER IN THE LUG ITSELF (dwg note 9). The extension carries it and is cut off at op 180. | TURN-ST-R1 |
| 30 | M-22 | Mill lug flats and full radius to finish. Rough cross bore. Leave extension standing. | Vees on main OD; axial stop on shoulder; flats set square to bore | Lug thickness 1.495 to 1.505, centered on OD within .005<br>Lug radius R1.245 to 1.255 up to extension<br>Cross bore Ø1.2235 to 1.2295<br>Shoulder to bore CL 17.508 to 17.512 |   |   | 1.5 | 0.9 | pc | Lug is finished here: M-22 cannot cut it after hardening. Bore is .022 to .028 under jig-grind size. Shoulder still carries .010 stock, so 17.510 here is 17.500 finished. | MILL-ST-L1 |
| 40 | B-10 | Deburr and break edges | Bench | Lug edges .03 min. Other edges .015 to .030 | Dwg note 1 | All edge breaks complete before hardening | 0.1 | 0.3 | pc | No sharp edge goes into the quench. | DBR-ST |
| 50 | HT-1 | Austenitize, oil quench, temper. Wash, dry blast, hardness check. | Hung vertical | 52 to 54 HRC<br>Bow .022 TIR max, between centers | AMS 2759/2, 260-280 ksi. Standard HARD-260 | Temper promptly after quench, per AMS 2759/2 | 0 | 11 | charge of 12 | One lot = one full charge. Run tensile and decarb coupons with the load: partial decarb .003 max (lug faces and radius stay as hardened).<br>Do NOT straighten (MPM-210 3.4). Over .022 TIR: tag and hold.<br>Record temper temperature; later bakes reach 400°F. | HARD-260 |
| 60 | CL-2 | Lap both 60° centers | Both centers | Piston end center Ø.312 max<br>Bearing 75% min, both ends |   | After op 50, before any hard turning or grinding | 0.5 | 0.12 | pc | These two centers are used for ops 70, 80, 90 and 170. Plug and protect them at every wet, blast and plate operation. | CTR-LAP |
| 70 | T-14 | Hard turn main OD, transition, land, thread blank, shoulder and piston end face. Leave grind stock. | Between centers of op 60. Length set from rough cross bore CL. | Main OD Ø1.7500 to 1.7520<br>Land Ø1.3840 to 1.3860<br>Thread blank Ø1.2540 to 1.2560<br>Transition: .006 per side stock<br>Bore CL to shoulder 17.504 to 17.506<br>Shoulder to piston end 2.598 to 2.602 | CBN, flood coolant |   | 1 | 0.55 | pc | Leaves about .012 on dia for G-20. Takes the bow and decarb out on T-14 so G-20 is not overloaded.<br>TT-1180 CBN. A hard-turned surface is not a finished surface: everything cut here is ground at op 80. | TURN-ST-H1 |
| 80 | G-20 | Grind main OD, transition, land, thread major, shoulder with fillet, and piston end face to pre-plate size. | Between the SAME two centers. Dog on extension. | Main OD Ø1.7385 to 1.7395 (pre-chrome)<br>Land Ø1.3725 to 1.3734 (pre-cad)<br>Thread major Ø1.2376 to 1.2484 (pre-cad)<br>Bore CL to shoulder 17.497 to 17.503<br>Shoulder to piston end 2.596 to 2.604<br>Shoulder to end of land 1.246 to 1.254<br>Fillet R.050 to .070<br>All dia TIR .0005 max to … | Low-stress grinding, flood coolant. Shoulder Ra 32 |   | 1 | 0.74 | pc | Pre-chrome size includes .0005 per side for runout, so chrome finishes .003 to .005 everywhere.<br>Run h = .25 + .02 x 12 thou stock + .05 x 5 extra diameters and faces.<br>TG-0611 centers, TG-0618 dogs. | ODG-H-L |
| 90 | G-44 | Grind 1.2500-12 UNJF-3A thread to pre-cad limits | Between the SAME two centers | Pitch dia 1.1893 to 1.1927 (pre-cad)<br>Major dia 1.2376 to 1.2484 (from op 80)<br>UNJ root radius per AS8879 | AS8879, pre-cad limits at left |   | 1 | 0.75 | pc | DO NOT gauge to drawing limits here; cad adds .0020 to .0032 to pitch dia (4 x thickness).<br>Do not roll: part is 52-54 HRC, TR-5 limit is 40. | THG-12 |
| 100 | J-07 | Jig grind lug cross bore to pre-cad size | TJ-0330: vees on ground main OD, stop on ground shoulder | Bore Ø1.2516 to 1.2520 (pre-cad)<br>Shoulder to bore CL 17.4960 to 17.5030<br>Ra 32 max |   |   | 1 | 0.62 | pc | Hold ±.0002 about Ø1.2518. Cad takes it to 1.2500 to 1.2510.<br>Stock at op 30 allows the bore to clean up. | JIG-B1 |
| 110 | TE-1 | Temper etch, full immersion, and inspect | Racked; centers open | No overtempered or rehardened areas | AMS 2649, dwg note 7 | Start by 08:00 so op 120 can be charged by noon. TE-1 crew is 06:00 to 14:30. | 0.3 | 0.15 | pc | Covers every surface ground or hard turned since hardening: ODs, shoulder, fillet, thread, bore, end face. Must be before peen and chrome, which hide burns. | TE-FULL-L |
| 120 | OV-1/2 | Stress relief and etch hydrogen bake | 12 rods = full charge |   | 375 ±25°F, 4 h soak. CYCLE E-4 | Door shut within 4 h of etch. Charging 06:00 to 18:00 only; aim for noon. | 0 | 6 | charge of 12 | Relieves grinding stress before peen and plate. Must be BEFORE op 140. 0.5 oven-day. | E-4 |
| 130 | NM-1 | Magnetic particle inspect, 100%, head and coil. Demag and clean. | Padded heads on extension and piston end | No linear indications | ASTM E1444, dwg note 8 | After op 120, before op 140 | 0.2 | 0.25 | pc | Looking for quench cracks, grinding cracks and anything the etch opened. Before peening, because peening closes cracks. Check thread roots, fillet and bore edges. | MPI-L |
| 140 | SP-2 | Shot peen all over except threads, lug bore and centers | Rotary fixture; centers plugged | No size change allowed for | AMS 2430, .008-.012A, 200% coverage. Steel media | After ops 120 and 130. Clean off all media before op 150. | 0.5 | 0.35 | pc | Includes the OD under the chrome. Mask thread and lug bore; plug both centers. | PEEN-L |
| 150 | CR-1 | Mask and rack (day before). Reverse etch, hard chrome plate main OD. Strip maskant, rinse, dry, move to oven. | Racked vertical, 6 per tank, both tanks same day | Plate zone 14.87 to 14.93 long, starting .08 to .12 from shoulder<br>As-plated Ø1.7535 to 1.7565 (aim 1.7550)<br>Deposit .008 per side nominal, .0090 max | AMS 2460 Class 2 | MASK DAY BEFORE. Tank 1 current on 06:15, tank 2 by 07:00 LATEST. Run 8.5 h nominal, 9.5 h max, no interruption. Then go straight to op 160. | 0 | 11 | tank load of 6 | Run h = 1.5 mask + 8.5 in tank + 1.0 strip. A lot of 12 is 2 tank-days. Give CR-1 a week's notice for both tanks.<br>Record tank and S/N: each 6 is a traceable half-lot.<br>Mask ends, lug, land, thread (TM-0550) and both centers. Chrome to feather out, no build-up. | CR-MASK, CR-RUN, CR-STRIP |
| 160 | OV-1/2 | Hydrogen embrittlement bake after chrome | Both tank loads together, 12 rods |   | 375 ±25°F, 23 h soak. CYCLE E-23 | Door shut within 4 h of current off on the FIRST tank, and by 18:00. One charge, loaded complete. | 0 | 25 | charge of 12 | Not optional and not deferrable to op 240. Do not grind before this bake. 1 oven-day. May run unattended overnight or over a weekend. | E-23 |
| 170 | G-20 | Grind chrome to finish | Between the SAME two centers as op 80. Clean them; do not re-lap. | Main OD Ø1.7465 to 1.7475<br>Chrome .003 to .005 per side<br>Ra 8 to 16<br>Runout to centers .0010 TIR max | AMS 2460 Class 2. Low-stress grind, soft wheel, flood coolant |   | 1 | 0.49 | pc | Last use of the centers. Run h = .25 + .03 x 8 thou stock. Feather edges, no step at zone ends. Sleeve the chrome afterwards. | ODG-CR-L |
| 180 | B-10 | Cut off tooling extension. Blend lug end to full radius. | Held on lug flats, chrome sleeved | Lug radius R1.245 to 1.255, no flat, no center remnant<br>Blend smooth into milled radius, Ra 32<br>Edges .03 min | Abrasive, flood coolant | After all work on centers (ops 60 to 170) | 0.2 | 0.45 | pc | Removes the lug-end center completely (dwg note 9). Light cuts. This is new ground surface at 52-54 HRC, so ops 190 to 220 follow. | CUT-BLD |
| 190 | TE-1 | Temper etch, local swab, blended lug end | Chrome masked and kept dry | No overtempered or rehardened areas | AMS 2649, dwg note 7 | Start by 08:00 so op 200 can be charged by noon | 0.3 | 0.2 | pc | Local, not immersion: HCl step attacks chrome. | TE-LOCAL |
| 200 | OV-1/2 | Stress relief and etch hydrogen bake | 12 rods = full charge |   | 375 ±25°F, 4 h soak. CYCLE E-4 | Door shut within 4 h of etch. Charging 06:00 to 18:00 only; aim for noon. | 0 | 6 | charge of 12 | Steel over 180 ksi that has been ground is stress relieved before cad. 0.5 oven-day. | E-4 |
| 210 | NM-1 | Magnetic particle inspect, 100%, head and coil. Demag and clean. | Padded heads. Coil for lug end | No linear indications | ASTM E1444, dwg note 8 | After op 200, before ops 220 and 230 | 0.2 | 0.25 | pc | Looking for cracks from chrome grinding (op 170), cut-off and blend (op 180), and delayed cracking. Last look at the steel before cad. No bare contact on chrome. | MPI-L |
| 220 | SP-2 | Shot peen blended area of lug end | Chrome, thread and bore masked | Overlap .25 min onto original peening | AMS 2430, .008-.012A, 200% coverage | After op 210 | 0.5 | 0.12 | pc | Restores the peening removed at op 180. Keep shot off the chrome. | PEEN-LOC |
| 230 | CD-1 | Mask chrome. Clean, LHE cadmium plate all other surfaces, strip maskant, move to oven. | 12 rods = one load | Cad .0005 to .0008 per surface<br>Land Ø1.3735 to 1.3750<br>Thread PD 1.1913 to 1.1959, major 1.2386 to 1.2500<br>Lug bore Ø1.2500 to 1.2510 | MIL-STD-870 Type II Class 1, low embrittlement, no brighteners | Start by 14:00 so op 240 door shuts well before 18:00 | 0 | 2.5 | load of 12 | TM-0550 sealing on the chrome ends. Includes thread, lug bore, land, shoulder, lug and piston-end center. No acid pickling. | CD-RUN |
| 240 | OV-1/2 | Hydrogen embrittlement bake after cad | 12 rods = full charge |   | 375 ±25°F, 23 h soak. CYCLE E-23 | Door shut within 4 h of plating, and by 18:00 | 0 | 25 | charge of 12 | Before chromate. 1 oven-day. | E-23 |
| 250 | CD-1 | Supplementary chromate | 12 rods = one load |   | MIL-STD-870 Type II | After op 240, parts cool. Never before the bake: bake heat destroys the chromate. | 0 | 1 | load of 12 |   | CD-CHR |
| 260 | B-10 | Ink mark P/N and S/N on lug face | Bench |   | MIL-STD-130, dwg note 10 |   | 0 | 0.05 | pc | Ink only. No etch, no stamp. | MRK-INK |
| 270 | CM-2 | Final inspect. Review travelers, oven charts, NDT and coupon reports. | Vees on chrome OD, stop on shoulder | Chrome OD Ø1.7465 to 1.7475<br>Land Ø1.3735 to 1.3750<br>Bore Ø1.2500 to 1.2510<br>Bore CL to shoulder 17.496 to 17.504<br>Shoulder to end 2.595 to 2.605<br>Lug 1.490 to 1.510 | Dwg 71-4410 rev B |   | 0.3 | 0.4 | pc | Thread by GO / NO-GO to plated limits. Sleeve chrome and deliver to PR-3. Bushing goes in at assembly step 20. | CMM-L |
| Notes |   |   |   |   |   |   |   |   |   |   |   |
| Dimensions are limits at the size the part has when it leaves the operation. Working is on tab 'Sizing basis'. A shaded time limit is a clock the operator must meet. |   |   |   |   |   |   |   |   |   |   |   |
| The industry specs were not in the planning folder. The 4 h plate-to-bake limit, the E-4 stress relief and the 23 h soak are from normal practice for steel above 220 ksi. Check them against the spec revisions in force before release (tab 'Open items'). |   |   |   |   |   |   |   |   |   |   |   |
| Why the extension: G-20 and G-44 need a 60° center in each end, and the drawing forbids one in the finished lug. Ops 60, 70, 80, 90 and 170 all run on the same two centers. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 71-4420 Cylinder**

| MFG-114  SHOP ROUTER      DRAFT, NOT RELEASED |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no.: 71-4420-1          Rev: B          Description: CYLINDER, RETRACT ACTUATOR |   |   |   |   |   |   |   |   |   |   |   |
| Material / blank size: 7075-T7351 bar Ø4.00, AMS 4124, 19.74 to 19.80 long          Lot size: 12          Pieces per month: 36 |   |   |   |   |   |   |   |   |   |   |   |
| Planner:                                        Date: |   |   |   |   |   |   |   |   |   |   |   |
| Op | WC | Operation | Locate / hold from | In-process dimensions (limits) | Spec / cycle | Time limit or hold | Setup h / lot | Run h | Per (pc, load, charge) | Remarks, masks, tools, inspection | Labor std |
| 10 | S-03 | Saw bar Ø4.00 to length. Tag each blank with S/N and heat no. | Bar in vise | Length 19.74 to 19.80 | AMS 4124, 7075-T7351 |   | 0.4 | 0.05 | pc | 19.500 + .12 facing each end. The extra stays on the lug end as chucking length and comes off at op 30. | SAW-AL |
| 20 | T-08 | Rough turn OD and rough bore, blind. Face open end. Leave full bar bands at the two port boss positions. | Chuck on bar at lug end. Second side on roughed OD. | Bore Ø2.6865 to 2.6905<br>Bore depth 16.460 to 16.480 from open end<br>Body OD Ø3.305 to 3.315<br>Open end OD Ø3.555 to 3.565<br>Bands at boss positions: bar Ø4.00, 1.2 wide<br>Open end face +.020 to .030 stock |   | Unclamp and let parts rest free before op 40 | 1.5 | 1.95 | pc | .060 on dia left everywhere. Thread end stays at bore size; T-14 opens it.<br>On T-08 because T-14 has no room for it. Lots below 10 put T-08 over 90%. | TURN-AL-R1 |
| 30 | M-22 | Rough mill lug and port bosses. Clear the bands between bosses. | Roughed OD in vees, open end face to stop | Lug thickness 1.555 to 1.565<br>Lug radius R1.275 to 1.285<br>Bosses .030 oversize all round<br>No lug bore yet |   |   | 1.5 | 1.1 | pc | Takes out bulk stock before the finish bore, so movement happens now. | MILL-AL-L1 |
| 40 | T-14 | Finish turn, bore, relief and 3.0000-12 thread | Soft jaws (TT-0944), light pressure, on closed-end OD. Transfer to second spindle on finished Ø3.500. | Bore Ø2.7475 to 2.7495 (hone stock left)<br>Relief Ø2.79 to 2.81 x .24 to .26 at bore bottom<br>Bore depth 16.492 to 16.508<br>Body OD Ø3.242 to 3.258<br>Open end OD Ø3.492 to 3.508<br>Thread length 1.092 to 1.108 | Thread 3.0000-12 UNJ-3B, AS8879 finish limits | After parts have been unclamped since op 20 | 2 | 1.75 | pc | Leaves .003 to .005 on dia to hone. No anodize allowance on the thread (MPM-210 8.4). Relief gives the hone run-out room. Body OD in line with the bosses is finished at op 50. | TURN-AL-F1 |
| 50 | M-22 | Finish mill lug and bosses. Finish lug bore. Machine two AS5202-06 ports complete, with drill-through and lockwire hole. | Plug in finished bore, open end face to stop, thread not touched | Open end face to lug bore CL 18.246 to 18.254<br>Lug bore Ø1.2500 to 1.2510<br>Lug thickness 1.492 to 1.508, R1.242 to 1.258<br>Ports 2.592 to 2.608 and 15.842 to 15.858 from lug bore CL<br>Port drill-through Ø.339 to .349<br>Seal face Ra 32 | AS5202-06 | Ports break through BEFORE hone | 1.5 | 1.45 | pc | No anodize allowance on lug bore. Boss outline (about 1.0 wide, .30 above the OD) and the lockwire hole are not dimensioned on rev B: see open items. | MILL-AL-L2 |
| 60 | B-10 | Deburr. Radius both port breakouts into the bore. | Bench | Port breakouts R.03 min<br>Other edges .015 to .030 | Dwg note 1 | Before hone, so the hone leaves a clean edge | 0.1 | 0.45 | pc | Breakout radius protects the piston seal and stops the hard coat chipping at the edge. | DBR-AL |
| 70 | H-12 | Finish hone bore to pre-coat size | Float on bore, TH-0125 blind mandrel | Bore Ø2.7523 to 2.7527 (pre-coat)<br>Cylindrical within .0004<br>Ra 8 max | Dwg note 9 |   | 0.75 | 0.55 | pc | DO NOT hone to drawing size. Hard coat closes the bore .0017 to .0023 on dia; lap opens it .0002 to .0004. | HON-AL-F |
| 80 | NP-1 | Pre-penetrant etch and fluorescent penetrant inspect, 100% | Honed bore masked from etch | No linear indications | ASTM E1417, dwg note 2 | After ALL machining and hone. Before peen and anodize. | 0.3 | 0.45 | pc | Looking for bar defects and machining tears; lug, port roots, thread and breakouts. Bore is inspected, but not etched. Peen and anodize would both hide indications. | FPI-AL |
| 90 | SP-2 | Shot peen lug, except bore | Lug bore plugged; main bore, ports and thread covered |   | AMS 2430, .006-.010N. GLASS OR STAINLESS MEDIA ONLY | After op 80, before op 100 | 0.5 | 0.15 | pc | No steel shot on aluminum. Clean off all media; none in ports or bore. | PEEN-AL |
| 100 | AN-1 | Hard anodic coat, bore only | 6 per load, 2 loads per lot | Coating .0017 to .0023 thick, eddy current<br>Bore after coat Ø2.7500 to 2.7510 | AMS 2469 | Aluminum only in the tank: no bushing installed | 0 | 2 | load of 6 | Mask exterior, thread, ports and lug bore. Coating optional in the relief. | HC-RUN |
| 110 | AN-1 | Remask. Sulfuric anodize all other surfaces and seal. | 12 per load | Coating .0003 max | AMS 2471 | After op 100 | 0 | 1.25 | load of 12 | Mask the hard-coated bore. Covers thread, ports, lug bore and exterior. | SAA-RUN |
| 120 | H-12 | Diamond lap hard-coated bore for finish | Float on bore | Bore Ø2.7500 to 2.7515<br>Remove .0002 to .0004 on dia<br>Ra 4 to 8<br>Coating .0015 min left | AMS 2469, dwg notes 3, 4, 9 | After op 110 | 0.75 | 0.3 | pc | Lap is for finish, not for size. A bore out of limits is held, not lapped to size. Flush out all diamond. | LAP-HC-F |
| 130 | PT-1 | Mask, clean and prime exterior | Plugs in bore and lug bore | Dry film .0006 to .0009 | MIL-PRF-23377 Type I Class N | After op 120. 4 h cure before handling. | 0.4 | 0.25 | pc | No primer in bore, thread, ports or lug bore. | PRM-CYL |
| 140 | B-10 | Ink mark P/N and S/N on lug face | Bench |   | MIL-STD-130, dwg note 10 | After primer has cured | 0 | 0.05 | pc | Lug face gets no topcoat, so the mark stays readable. | MRK-INK |
| 150 | CM-2 | Final inspect. Review coating, penetrant and peen records. | Open end face and bore | Bore Ø2.7500 to 2.7515, cylindrical .0010<br>Lug bore Ø1.2500 to 1.2510<br>Open end face to lug CL 18.245 to 18.255<br>Bore depth 16.490 to 16.510 | Dwg 71-4420 rev B |   | 0.3 | 0.5 | pc | Cap and bag. Deliver to PR-3. Bushing goes in at assembly step 10. | CMM-C |
| Notes |   |   |   |   |   |   |   |   |   |   |   |
| Dimensions are limits at the size the part has when it leaves the operation. Working is on tab 'Sizing basis'. A shaded time limit is a clock the operator must meet. |   |   |   |   |   |   |   |   |   |   |   |
| Coating growth: hard coat is measured as total thickness and half of it builds inward, so bore diameter closes by one coating thickness. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 71-4440 Pin**

| MFG-114  SHOP ROUTER      DRAFT, NOT RELEASED |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no.: 71-4440-1          Rev: B          Description: PIN, ATTACH (2 per actuator) |   |   |   |   |   |   |   |   |   |   |   |
| Material / blank size: 4340 bar Ø1.125, AMS 6414, 3.84 to 3.90 long          Lot size: 48          Pieces per month: 72 |   |   |   |   |   |   |   |   |   |   |   |
| Planner:                                        Date: |   |   |   |   |   |   |   |   |   |   |   |
| Op | WC | Operation | Locate / hold from | In-process dimensions (limits) | Spec / cycle | Time limit or hold | Setup h / lot | Run h | Per (pc, load, charge) | Remarks, masks, tools, inspection | Labor std |
| 10 | S-03 | Saw bar Ø1.125 to length. Bag by lot with heat no. | Bar in vise | Length 3.84 to 3.90 | AMS 6414, normalized and tempered |   | 0.4 | 0.1 | pc | 3.600 + .12 facing each end. No centers, so no extra length. | SAW-ST |
| 20 | T-14 | Turn complete both ends. Drill and chamfer cross hole with live tooling. | Collet or soft jaws, transfer to second spindle | OD Ø1.010 to 1.012 (grind stock left)<br>Length 3.593 to 3.607<br>End face Ø.925 to .934, 30° chamfer (.067 to .074 long now, .06 finished)<br>Cross hole Ø.193 to .196 (pre-cad), .303 to .317 from end<br>Hole chamfer Ø.245 to .255 x 45° |   |   | 1 | 0.34 | pc | OD stock .0176 min on dia: bow .0018 + scale .004 + clean-up .003 per side, on 3.6 in. Ends, hole and chamfers are finished here.<br>NO centers: OD is ground centerless. | TURN-ST-P1 |
| 30 | B-10 | Deburr | Bench | Edges .010 to .020 | Dwg note 1 | Before hardening | 0.1 | 0.05 | pc | Clear burrs inside the cross hole. | DBR-PN |
| 40 | HT-1 | Austenitize, oil quench, temper. Wash, dry blast, hardness check. | Fixtured, 48 per charge (72 max) | 52 to 54 HRC | AMS 2759/2, 260-280 ksi. Standard HARD-260 | Temper promptly after quench, per AMS 2759/2 | 0 | 11 | charge of 48 | Run tensile and decarb coupons with the load. Partial decarb .003 max. Do not straighten. | HARD-260 |
| 50 | G-31 | Centerless grind OD to pre-plate size, through-feed | On its own OD; no centers | OD Ø.9900 to .9915 (pre-chrome)<br>Round within .0002, checked in a vee | Low-stress grinding, flood coolant |   | 1.5 | 0.08 | pc | About .020 on dia to remove, in several passes. Gives .0035 to .0045 chrome; the drawing would allow a pre-plate size of .9890 to .9925. No runout allowance needed. | CLG-H-P |
| 60 | TE-1 | Temper etch, full immersion, and inspect | Basket, separated | No overtempered or rehardened areas | AMS 2649, dwg note 7 | Start by 08:00 so op 70 can be charged by noon. TE-1 crew is 06:00 to 14:30. | 0.3 | 0.03 | pc | Before peen and chrome, which hide burns. One etch only: no steel is ground after this. | TE-FULL-P |
| 70 | OV-1/2 | Stress relief and etch hydrogen bake | 48 pins = full charge |   | 375 ±25°F, 4 h soak. CYCLE E-4 | Door shut within 4 h of etch. Charging 06:00 to 18:00 only; aim for noon. | 0 | 6 | charge of 48 | Must be BEFORE op 90. 0.5 oven-day. | E-4 |
| 80 | NM-1 | Magnetic particle inspect, 100%. Demag and clean. | Head and coil, plus cross-hole edges | No linear indications | ASTM E1444, dwg note 8 | After op 70, before op 90 | 0.2 | 0.06 | pc | Looking for quench cracks at the cross hole and grinding cracks on the OD. Before peening, because peening closes cracks. | MPI-P |
| 90 | SP-2 | Shot peen OD | Rotary; cross hole plugged | No size change allowed for | AMS 2430, .006-.010A, 200% coverage. Steel media | After ops 70 and 80. Clean off all media before op 100. | 0.5 | 0.07 | pc | Includes the OD under the chrome. | PEEN-P |
| 100 | CR-1 | Mask and rack (day before). Reverse etch, hard chrome plate OD. Strip maskant, rinse, dry, move to oven. | TM-0553 racks, 24 per tank, both tanks same day | Full OD between chamfers<br>As-plated Ø1.0055 to 1.0080 (aim 1.0068)<br>Deposit .008 per side nominal, .0090 max | AMS 2460 Class 2 | MASK DAY BEFORE. Tank 1 current on 06:15, tank 2 by 07:00 LATEST. Run 8.5 h nominal, 9.5 h max, no interruption. Then go straight to op 110. | 0 | 11 | tank load of 24 | Run h = 1.5 mask + 8.5 in tank + 1.0 strip. A lot of 48 is 2 tank-days. Plug the cross hole; mask ends and chamfers. Give CR-1 a week's notice for both tanks. | CR-MASK, CR-RUN, CR-STRIP |
| 110 | OV-1/2 | Hydrogen embrittlement bake after chrome | Both tank loads together, 48 pins |   | 375 ±25°F, 23 h soak. CYCLE E-23 | Door shut within 4 h of current off on the FIRST tank, and by 18:00. One charge, loaded complete. | 0 | 25 | charge of 48 | Do not grind before this bake. 1 oven-day. | E-23 |
| 120 | G-31 | Centerless grind chrome to finish, through-feed | On its own OD; no centers | OD Ø.9985 to .9990<br>Chrome .003 to .005 per side<br>Ra 8 to 16 | AMS 2460 Class 2. Low-stress grind, flood coolant |   | 1.5 | 0.072 | pc | Run h = .04 + .004 x 8 thou stock. | CLG-CR-P |
| 130 | NM-1 | Magnetic particle inspect, 100%. Demag and clean. | Head and coil, no bare contact on chrome | No linear indications | ASTM E1444, dwg note 8 | After op 120, before op 140 | 0.2 | 0.06 | pc | Looking for cracks from chrome grinding and delayed cracking. Last look before cad. | MPI-P |
| 140 | CD-1 | Mask chrome. Clean, LHE cadmium plate ends, chamfers and cross hole, strip maskant, move to oven. | 48 pins = one load | Cad .0005 to .0008 per surface<br>Cross hole Ø.191 to .196<br>Length 3.590 to 3.610 | MIL-STD-870 Type II Class 1, no brighteners | Start by 14:00 so op 150 door shuts well before 18:00 | 0 | 2.5 | load of 48 | None on chrome. No pin OD mask is in the crib list: see open items. | CD-RUN |
| 150 | OV-1/2 | Hydrogen embrittlement bake after cad | 48 pins = full charge |   | 375 ±25°F, 23 h soak. CYCLE E-23 | Door shut within 4 h of plating, and by 18:00 | 0 | 25 | charge of 48 | Before chromate. 1 oven-day. | E-23 |
| 160 | CD-1 | Supplementary chromate | 48 pins = one load |   | MIL-STD-870 Type II | After op 150, parts cool. Never before the bake. | 0 | 1 | load of 48 |   | CD-CHR |
| 170 | B-10 | Ink mark P/N on end face | Bench |   | Dwg note 9 |   | 0 | 0.05 | pc | Ink only. | MRK-INK |
| 180 | CM-2 | Final inspect, sample plan. Review oven charts, NDT and coupon reports. | Vee | OD Ø.9985 to .9990<br>Length 3.590 to 3.610<br>Cross hole Ø.191 to .196, .300 to .320 from end | Dwg 71-4440 rev B |   | 0.2 | 0.04 | pc | Oil, sleeve, bag in pairs. Deliver 12 per assembly lot to step 180. | CMM-P |
| Notes |   |   |   |   |   |   |   |   |   |   |   |
| Dimensions are limits at the size the part has when it leaves the operation. Working is on tab 'Sizing basis'. A shaded time limit is a clock the operator must meet. |   |   |   |   |   |   |   |   |   |   |   |
| The industry specs were not in the planning folder. The 4 h plate-to-bake limit, the E-4 stress relief and the 23 h soak are from normal practice for steel above 220 ksi. Check them against the spec revisions in force before release (tab 'Open items'). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Assembly**

| MFG-114A  ASSEMBLY AND TEST SEQUENCE      DRAFT, NOT RELEASED |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Assembly no.: 71-4400-1          Rev: B          Lot size: 6          Actuators per month: 36 |   |   |   |   |   |   |   |   |   |   |
| Planner:                                        Date: |   |   |   |   |   |   |   |   |   |   |
| Step | WC | Operation | BOM items used | Tools | Torque / test / acceptance | Must follow | Setup h / lot | Run h / act | Remarks | Labor std |
| 10 | PR-3 | Install bushing in cylinder lug. LN2 shrink, wet with primer. Wipe squeeze-out. | 1, 4 (1 of 2) | TA-2215 | Interference .0010 to .0025. Seated full length | Cylinder op 150 | 0.5 | 0.12 | After anodize and prime: bronze cannot go in the AN-1 tanks. MIL-PRF-23377 primer. | BSH-LN2 |
| 20 | PR-3 | Install bushing in rod lug. LN2 shrink, wet with primer. Wipe squeeze-out. | 2, 4 (2 of 2) | TA-2215 | Interference .0010 to .0025. Seated full length | Rod op 270 | 0.5 | 0.12 | After cad, last bake and chromate. Keep primer and LN2 off the chrome. | BSH-LN2 |
| 30 | PR-3 | Line ream / hone cylinder bushing to size |   | TA-2216 | ID Ø1.0000 to 1.0010 (received .978 to .982) | 10, and 4 h primer cure | 0.5 | 0.15 | Water-base coolant. Plug ports and bore against chips. | BSH-RM |
| 40 | PR-3 | Line ream / hone rod bushing to size |   | TA-2216 | ID Ø1.0000 to 1.0010 (received .978 to .982) | 20, and 4 h primer cure | 0.5 | 0.15 | Water-base coolant. Chrome sleeved. All cutting is now finished; nothing is reamed in the tent. | BSH-RM |
| 50 | AS-4 | Pull and verify kit. Check seal cure dates. Record S/Ns. | 5 to 16 |   | Items 9, 10, 11, 12 in date (cure control 40 quarters) | 30, 40 | 0.1 | 0.15 | Seals stay bagged until used. One rod S/N and one cylinder S/N to one actuator record. | AS-KIT |
| 60 | AS-4 | Flush and clean all wetted details | 1, 2, 5, 6, 7, 8 |   | NAS 1638 Class 6 | 50 | 0.2 | 0.3 | Flush ports and drill-throughs. Work in the tent from here to step 140. | AS-CLN |
| 70 | AS-4 | Install rod seal with back-ups, scraper and gland static O-ring in gland | 5, 11, 12, 13 |   | No cuts or twists; back-ups seated. Scraper lip outward | 60 | 0 | 0.25 | Lubricate with MIL-PRF-83282. | AS-GSL |
| 80 | AS-4 | Fit gland assembly onto rod from the piston end | 2, 5 | TA-2201 sleeve | Seal passes thread and shoulder uncut. Gland slides free | 70 | 0 | 0.1 | BEFORE the piston. The gland will not pass over the lug or the piston, so this order cannot be reversed. | AS-GLD |
| 90 | AS-4 | Fit piston O-ring and piston to rod, against shoulder | 6, 9 | TA-2201 sleeve | Piston seats on shoulder, no gap | 80 | 0 | 0.12 | Lubricate O-ring. Remove sleeve after fitting. | AS-PST |
| 100 | AS-4 | Fit tab washer and nut. Torque and lock. | 7, 8 | Torque wrench to 250 lb-ft, nut socket | 210 to 230 lb-ft, threads lubricated. One tab up, one tab down | 90 | 0 | 0.2 | Hold rod on the lug flats, not on chrome or bushing. New tab washer every time. | AS-NUT |
| 110 | AS-4 | Install piston seal energizer and cap strip. Size seal. | 10 | TA-2204 ring | Seal sized to Ø2.75 ring, no nicks | 100 | 0 | 0.15 | Leave the ring on until step 120. After nut torque, so the seal is not handled under torque. | AS-PSL |
| 120 | AS-4 | Insert rod assembly in cylinder | 1 | TA-2204 ring | Enters square; seal clears thread and port breakouts | 110 | 0 | 0.12 | Lubricate bore. Check port breakout edges by touch first. | AS-INS |
| 130 | AS-4 | Engage gland and torque | 5 | TA-2210 spanner | 150 to 170 lb-ft | 120 | 0 | 0.12 | Start by hand. Align wire holes inside 150 to 170; never back off to align. | AS-GTQ |
| 140 | AS-4 | Lockwire gland to port boss lug | 15 |   | NASM33540, pulls in tightening direction | 130 | 0 | 0.1 | Before test, so the tested build is the shipped build. Plug ports before leaving the tent. | AS-LW |
| 150 | TS-6 | Fill, bleed, proof, leakage, cycle and breakout test. Drain. | 17 | TA-2290 adapters | Proof 4500 psi, 2 min EACH port: no external leak, no permanent set<br>Rod seal, static, 3000 psi: 1 drop per 10 min max<br>Internal leak: 2 cc/min max<br>25 full strokes at 1500 psi, no chatter<br>Breakout 60 psi max | 140 | 0.5 | 1.35 | BARE, before topcoat: paint can hide or bridge a leak, and a failed unit is opened. Fluid to Class 6. Failure goes back to step 50. Plug ports; leave rod retracted. | TST-ACT |
| 160 | PT-1 | Degrease, mask and topcoat exterior |   |   | MIL-PRF-85285, color 17925 gloss white | 150 (passed) | 0.5 | 0.45 | Mask chrome, bushing bores, lug faces, ports, scraper. Solvent kept off scraper and seals. OVERNIGHT CURE before step 170. The stand is already free. | TOP-ACT |
| 170 | AS-4 | Bond identification plate on gland flange OD | 14 |   | Flat, no lifted edge, data matches S/N record | 160, cured overnight | 0 | 0.1 | After topcoat, so no paint or solvent reaches the plate. 24 H ADHESIVE CURE before step 180. | AS-IDP |
| 180 | AS-4 | Cap ports, preserve and sleeve rod, bag two pins, pack, close paperwork | 3 (2 of), 16 |   | Two ports capped. Fluid film and sleeve on chrome. Two pins in the box, loose | 170, and 24 h; pins op 180 | 0 | 0.3 | Box in sixes. Test record, S/N list, pin lot no. and certs with the shipment. | AS-PKG |
| Notes |   |   |   |   |   |   |   |   |   |   |
| BOM items: 1 cylinder, 2 rod, 3 pin, 4 bushing, 5 gland, 6 piston, 7 nut, 8 tab washer, 9 piston O-ring, 10 piston seal, 11 gland O-ring, 12 rod seal, 13 scraper, 14 ID plate, 15 lockwire, 16 port caps, 17 fluid. |   |   |   |   |   |   |   |   |   |   |
| Assumed: MIL-PRF-83282 is the thread lubricant at step 100 (drawing note 4 does not name one). Torque wrench and nut socket for step 100 are not in the crib query. Shaded cells are cure holds. |   |   |   |   |   |   |   |   |   |   |

**Sheet: WC load**

| MFG-114B  MONTHLY WORK CENTER LOAD      DRAFT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate: 36 actuators per month, April 2027 on.   Lot sizes: rod 12, cylinder 12, pin 48, assembly and test 6 |   |   |   |   |   |   |   |   |   |   |   |
| Limit: 90% of open for work centers in hours. HT-1, CR-1 and OV-1/2 are booked in whole slots, limit 100% (MPM-210 2.4). Open hours are already net of other programs. |   |   |   |   |   |   |   |   |   |   |   |
| WC | Part / ops included | Lots per month | Setup h | Run h | Total load | Open per month | Unit | % of open | Remarks | Peak month (2 pin lots) | Peak % of open |
| S-03 | Rod 10; Cyl 10; Pin 10 | Rod 3, Cyl 3, Pin 1.5 | 3 | 12.6 | 15.6 | 60 | h | 0.26 |   | 18.2 | 0.3033 |
| T-08 | Cyl 20 | Cyl 3 | 4.5 | 70.2 | 74.7 | 84 | h | 0.8893 | Tightest machine in hours. Cylinder roughing only, which the WC master allows. No backup: T-14 cannot take it. | 74.7 | 0.8893 |
| T-14 | Rod 20, 70; Cyl 40; Pin 20 | Rod 3, Cyl 3, Pin 1.5 | 15 | 182.88 | 197.88 | 236 | h | 0.8385 | Rod rough and hard turn, cylinder finish, pins complete. | 206.54 | 0.8752 |
| M-22 | Rod 30; Cyl 30, 50 | Rod 3, Cyl 3 | 13.5 | 124.2 | 137.7 | 165 | h | 0.8345 | Lots of 6 would put it over 90%. | 137.7 | 0.8345 |
| HT-1 | Rod 50; Pin 40 | Rod 3, Pin 1.5 | 0 | 4.5 | 4.5 | 8 | charges | 0.5625 | Charge = 12 rods or up to 72 pins. | 5 | 0.625 |
| CL-2 | Rod 60 | Rod 3 | 1.5 | 4.32 | 5.82 | 20 | h | 0.291 | One lap per rod, before any work on centers. | 5.82 | 0.291 |
| G-20 | Rod 80, 170 | Rod 3 | 6 | 44.28 | 50.28 | 66 | h | 0.7618 | Rods only. Holds because T-14 takes the hardening stock off first. | 50.28 | 0.7618 |
| G-31 | Pin 50, 120 | Pin 1.5 | 4.5 | 10.944 | 15.444 | 40 | h | 0.3861 | All pin OD grinding, kept off G-20. | 20.592 | 0.5148 |
| G-44 | Rod 90 | Rod 3 | 3 | 27 | 30 | 38 | h | 0.7895 | Rod thread. Rolling at 52-54 HRC is not possible. | 30 | 0.7895 |
| TR-5 | None | 0 | 0 | 0 | 0 | 45 | h | 0 | Not used. Limit is 40 HRC. | 0 | 0 |
| J-07 | Rod 100 | Rod 3 | 3 | 22.32 | 25.32 | 40 | h | 0.633 | Rod lug bore after hardening. | 25.32 | 0.633 |
| H-12 | Cyl 70, 120 | Cyl 3 | 4.5 | 30.6 | 35.1 | 48 | h | 0.7312 | Hone and lap. | 35.1 | 0.7312 |
| B-10 | Rod 40, 180, 260; Cyl 60, 140; Pin 30, 170 | Rod 3, Cyl 3, Pin 1.5 | 1.35 | 54 | 55.35 | 140 | h | 0.3954 | Includes cut-off and blend of the rod extension. | 57.8 | 0.4129 |
| TE-1 | Rod 110, 190; Pin 60 | Rod 3, Pin 1.5 | 2.25 | 14.76 | 17.01 | 30 | h | 0.567 | Rod full and local, pin full. Day crew only. | 17.88 | 0.596 |
| NM-1 | Rod 130, 210; Pin 80, 130 | Rod 3, Pin 1.5 | 1.8 | 26.64 | 28.44 | 60 | h | 0.474 | Two inspections each on rod and pin. | 31.52 | 0.5253 |
| NP-1 | Cyl 80 | Cyl 3 | 0.9 | 16.2 | 17.1 | 45 | h | 0.38 |   | 17.1 | 0.38 |
| SP-2 | Rod 140, 220; Cyl 90; Pin 90 | Rod 3, Cyl 3, Pin 1.5 | 5.25 | 27.36 | 32.61 | 40 | h | 0.8153 | Four setup streams (rod twice, cylinder, pin). Lots of 6 would put it over 90%. | 34.54 | 0.8635 |
| CR-1 | Rod 150; Pin 100 | Rod 3, Pin 1.5 | 0 | 9 | 9 | 12 | tank-days | 0.75 | 6 tank-days rods, 3 pins. Both tanks on the same day each time. | 10 | 0.8333 |
| CD-1 | Rod 230, 250; Pin 140, 160 | Rod 3, Pin 1.5 | 0 | 15.75 | 15.75 | 40 | h | 0.3937 | Cad and chromate. | 17.5 | 0.4375 |
| OV-1/2 | Rod 120, 160, 200, 240; Pin 70, 110, 150 | Rod 3, Pin 1.5 | 0 | 12.75 | 12.75 | 14 | oven-days | 0.9107 | THE CONSTRAINT. Rod 9.0 (E-4, E-23, E-4, E-23 x 3 charges) + pin 3.75 (E-4, E-23, E-23 x 1.5). A two-pin-lot month uses every day: no room for a rebake. | 14 | 1 |
| AN-1 | Cyl 100, 110 | Cyl 3 | 0 | 15.75 | 15.75 | 30 | h | 0.525 | 6 hard coat loads, 3 sulfuric. | 15.75 | 0.525 |
| PT-1 | Cyl 130; Assy 160 | Cyl 3, Assy 6 | 4.2 | 25.2 | 29.4 | 60 | h | 0.49 | Prime and topcoat. | 29.4 | 0.49 |
| PR-3 | Assy 10, 20, 30, 40 | Assy 6 | 12 | 19.44 | 31.44 | 45 | h | 0.6987 | Two bushings per actuator. | 31.44 | 0.6987 |
| CM-2 | Rod 270; Cyl 150; Pin 180 | Rod 3, Cyl 3, Pin 1.5 | 2.1 | 35.28 | 37.38 | 70 | h | 0.534 |   | 38.44 | 0.5491 |
| AS-4 | Assy 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 170, 180 | Assy 6 | 1.8 | 72.36 | 74.16 | 130 | h | 0.5705 |   | 74.16 | 0.5705 |
| TS-6 | Assy 150 | Assy 6 | 3 | 48.6 | 51.6 | 75 | h | 0.688 | Lots of 6. Topcoat after test does not hold the stand. | 51.6 | 0.688 |
| B. ALTERNATIVES CHECKED AND WHY THEY WERE NOT USED |   |   |   |   |   |   |   |   |   |   |   |
| No. | Alternative | Work center |   |   | Load | Open | Unit | % of open | Result |   |   |
| 1 | G-20 roughs and finishes the rods; no hard turning (Randy) | G-20 |   |   | 67.56 | 66 | h | 1.0236 | Over, on .036 stock, before any pins. |   |   |
| 2 | Pins ground on G-20 as well as planned rods | G-20 |   |   | 87.24 | 66 | h | 1.3218 | Over. Would also need centers in the pins. |   |   |
| 3 | Cylinder roughing on T-14, everything else as planned | T-14 |   |   | 259.98 | 236 | h | 1.1016 | Over. |   |   |
| 4 | Rod roughing on T-08 instead of the cylinder | T-08 |   |   | 101.7 | 84 | h | 1.2107 | Over. |   |   |
| 5 | Pins turned on T-08, cylinder roughing on T-14 | T-14 |   |   | 234 | 236 | h | 0.9915 | Over. T-08 is also roughing only and has no live tooling. |   |   |
| 6 | Everything in lots of 6 (12 pins) | OV-1/2 |   |   | 33 | 14 | oven-days | 2.3571 | Over. Every lot of 6 rods uses the same oven-days as 12. |   |   |
| 7 | Everything in lots of 6, pins sharing every rod charge | OV-1/2 |   |   | 18 | 14 | oven-days | 1.2857 | Still over. |   |   |
| 8 | Everything in lots of 6 | T-08 |   |   | 79.2 | 84 | h | 0.9429 | Over 90%. |   |   |
| 9 | Everything in lots of 6 | T-14 |   |   | 215.88 | 236 | h | 0.9147 | Over 90%. |   |   |
| 10 | Everything in lots of 6 | M-22 |   |   | 151.2 | 165 | h | 0.9164 | Over 90%. |   |   |
| 11 | Everything in lots of 6 | SP-2 |   |   | 39.36 | 40 | h | 0.984 | Over 90%. |   |   |
| 12 | Only the rods in lots of 6; the rest as planned | OV-1/2 |   |   | 21.75 | 14 | oven-days | 1.5536 | Over. Machines fit; the ovens do not. |   |   |
| 13 | Rods alone in lots of 6, op 200 bake left out, no pins | OV-1/2 |   |   | 15 | 14 | oven-days | 1.0714 | Still over, by one oven-day, before a single pin is baked. |   |   |
| 14 | Pins in lots of 24 | OV-1/2 |   |   | 16.5 | 14 | oven-days | 1.1786 | Over. |   |   |
| 15 | Skip the bake after chrome, one long bake after cad (Kevin) | OV-1/2 |   |   | 8.25 | 14 | oven-days | 0.5893 | Fits, but not usable: hydrogen must be baked out within hours of chrome, and cad then seals it in. |   |   |
| C. CHROME DAY, 12 RODS OR 48 PINS: why current must be on by 07:00 |   |   |   |   |   |   |   |   |   |   |   |
| Nominal | Event | Longest run |   |   |   |   |   |   | Basis |   |   |
| Day before | Mask and rack both loads, 1.5 h each | Day before |   |   |   |   |   |   | MPM-210 6.3 |   |   |
| 06:15 / 07:00 | Current on, tank 1 / tank 2. Crew starts 06:00 | 06:15 / 07:00 |   |   |   |   |   |   | Staggered so one strip follows the other |   |   |
| 14:45 / 15:30 | Current off | 15:45 / 16:30 |   |   |   |   |   |   | .5 h + .008 in at .001 in/h = 8.5 h; at .009 in = 9.5 h. No interruption |   |   |
| 15:45 / 16:30 | Strip, rinse, dry: tank 1 then tank 2, 1.0 h each | 16:45 / 17:30 |   |   |   |   |   |   | One crew, one load at a time |   |   |
| 16:30 to 17:00 | Door shut on one E-23 charge | by 18:00 |   |   |   |   |   |   | 4 h limit from tank 1 off is 18:45 / 19:45; the 18:00 oven close comes first |   |   |
| 17:30 to 18:00 next day | E-23 done (25 h door to door) | 19:00 next day |   |   |   |   |   |   | Too late to recharge that oven before 06:00 the day after if it was shut after 17:00. Kevin to confirm this still books as 1 oven-day |   |   |

**Sheet: Load detail**

| LOAD DETAIL: one line per operation, feeds tab WC load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the blue cells to test another rate or lot size. Setup and run hours are read from the router tabs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan |   | Lot size | Pieces per month | Lots per month | Peak-month lots | Lot size, all in 6s | Lots, all in 6s |   |   |   |   |   |   |   |   |
| Rate | Actuators per month |   | 36 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod | 1 per actuator | 12 | 36 | 3 | 3 | 6 | 6 |   |   |   |   |   |   |   |   |
| Cylinder | 1 per actuator | 12 | 36 | 3 | 3 | 6 | 6 |   |   |   |   |   |   |   |   |
| Pin | 2 per actuator | 48 | 72 | 1.5 | 2 | 12 | 6 |   |   |   |   |   |   |   |   |
| Assembly | 1 per actuator | 6 | 36 | 6 | 6 | 6 | 6 |   |   |   |   |   |   |   |   |
| Load = lots x setup + units x run. Units are pieces, or whole loads / charges / tank-days. For HT-1, CR-1 and OV-1/2 the run column is slots used per unit, not hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average month has 1.5 pin lots. Pins are booked in whole lots, so some months carry 2. 'Peak' is that month. 'All in 6s' gives every lot its own loads and charges. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WC | Part | Op | Labor std | Unit | Pieces per unit | Setup / lot | Run / unit | Lots | Units per month | Setup load | Run load | Average month | Peak month | All in 6s | Rods only in 6s |
| S-03 | Rod | 10 | SAW-ST | pc |   | 0.4 | 0.1 | 3 | 36 | 1.2 | 3.6 | 4.8 | 4.8 | 6 | 6 |
| S-03 | Cylinder | 10 | SAW-AL | pc |   | 0.4 | 0.05 | 3 | 36 | 1.2 | 1.8 | 3 | 3 | 4.2 | 3 |
| S-03 | Pin | 10 | SAW-ST | pc |   | 0.4 | 0.1 | 1.5 | 72 | 0.6 | 7.2 | 7.8 | 10.4 | 9.6 | 7.8 |
| T-08 | Cylinder | 20 | TURN-AL-R1 | pc |   | 1.5 | 1.95 | 3 | 36 | 4.5 | 70.2 | 74.7 | 74.7 | 79.2 | 74.7 |
| T-14 | Rod | 20 | TURN-ST-R1 | pc |   | 1.5 | 2.1 | 3 | 36 | 4.5 | 75.6 | 80.1 | 80.1 | 84.6 | 84.6 |
| T-14 | Rod | 70 | TURN-ST-H1 | pc |   | 1 | 0.55 | 3 | 36 | 3 | 19.8 | 22.8 | 22.8 | 25.8 | 25.8 |
| T-14 | Cylinder | 40 | TURN-AL-F1 | pc |   | 2 | 1.75 | 3 | 36 | 6 | 63 | 69 | 69 | 75 | 69 |
| T-14 | Pin | 20 | TURN-ST-P1 | pc |   | 1 | 0.34 | 1.5 | 72 | 1.5 | 24.48 | 25.98 | 34.64 | 30.48 | 25.98 |
| M-22 | Rod | 30 | MILL-ST-L1 | pc |   | 1.5 | 0.9 | 3 | 36 | 4.5 | 32.4 | 36.9 | 36.9 | 41.4 | 41.4 |
| M-22 | Cylinder | 30 | MILL-AL-L1 | pc |   | 1.5 | 1.1 | 3 | 36 | 4.5 | 39.6 | 44.1 | 44.1 | 48.6 | 44.1 |
| M-22 | Cylinder | 50 | MILL-AL-L2 | pc |   | 1.5 | 1.45 | 3 | 36 | 4.5 | 52.2 | 56.7 | 56.7 | 61.2 | 56.7 |
| HT-1 | Rod | 50 | HARD-260 | charge | 12 | 0 | 1 | 3 | 3 | 0 | 3 | 3 | 3 | 6 | 6 |
| HT-1 | Pin | 40 | HARD-260 | charge | 72 | 0 | 1 | 1.5 | 1.5 | 0 | 1.5 | 1.5 | 2 | 6 | 1.5 |
| CL-2 | Rod | 60 | CTR-LAP | pc |   | 0.5 | 0.12 | 3 | 36 | 1.5 | 4.32 | 5.82 | 5.82 | 7.32 | 7.32 |
| G-20 | Rod | 80 | ODG-H-L | pc |   | 1 | 0.74 | 3 | 36 | 3 | 26.64 | 29.64 | 29.64 | 32.64 | 32.64 |
| G-20 | Rod | 170 | ODG-CR-L | pc |   | 1 | 0.49 | 3 | 36 | 3 | 17.64 | 20.64 | 20.64 | 23.64 | 23.64 |
| G-31 | Pin | 50 | CLG-H-P | pc |   | 1.5 | 0.08 | 1.5 | 72 | 2.25 | 5.76 | 8.01 | 10.68 | 14.76 | 8.01 |
| G-31 | Pin | 120 | CLG-CR-P | pc |   | 1.5 | 0.072 | 1.5 | 72 | 2.25 | 5.184 | 7.434 | 9.912 | 14.184 | 7.434 |
| G-44 | Rod | 90 | THG-12 | pc |   | 1 | 0.75 | 3 | 36 | 3 | 27 | 30 | 30 | 33 | 33 |
| J-07 | Rod | 100 | JIG-B1 | pc |   | 1 | 0.62 | 3 | 36 | 3 | 22.32 | 25.32 | 25.32 | 28.32 | 28.32 |
| H-12 | Cylinder | 70 | HON-AL-F | pc |   | 0.75 | 0.55 | 3 | 36 | 2.25 | 19.8 | 22.05 | 22.05 | 24.3 | 22.05 |
| H-12 | Cylinder | 120 | LAP-HC-F | pc |   | 0.75 | 0.3 | 3 | 36 | 2.25 | 10.8 | 13.05 | 13.05 | 15.3 | 13.05 |
| B-10 | Rod | 40 | DBR-ST | pc |   | 0.1 | 0.3 | 3 | 36 | 0.3 | 10.8 | 11.1 | 11.1 | 11.4 | 11.4 |
| B-10 | Rod | 180 | CUT-BLD | pc |   | 0.2 | 0.45 | 3 | 36 | 0.6 | 16.2 | 16.8 | 16.8 | 17.4 | 17.4 |
| B-10 | Rod | 260 | MRK-INK | pc |   | 0 | 0.05 | 3 | 36 | 0 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 |
| B-10 | Cylinder | 60 | DBR-AL | pc |   | 0.1 | 0.45 | 3 | 36 | 0.3 | 16.2 | 16.5 | 16.5 | 16.8 | 16.5 |
| B-10 | Cylinder | 140 | MRK-INK | pc |   | 0 | 0.05 | 3 | 36 | 0 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 |
| B-10 | Pin | 30 | DBR-PN | pc |   | 0.1 | 0.05 | 1.5 | 72 | 0.15 | 3.6 | 3.75 | 5 | 4.2 | 3.75 |
| B-10 | Pin | 170 | MRK-INK | pc |   | 0 | 0.05 | 1.5 | 72 | 0 | 3.6 | 3.6 | 4.8 | 3.6 | 3.6 |
| TE-1 | Rod | 110 | TE-FULL-L | pc |   | 0.3 | 0.15 | 3 | 36 | 0.9 | 5.4 | 6.3 | 6.3 | 7.2 | 7.2 |
| TE-1 | Rod | 190 | TE-LOCAL | pc |   | 0.3 | 0.2 | 3 | 36 | 0.9 | 7.2 | 8.1 | 8.1 | 9 | 9 |
| TE-1 | Pin | 60 | TE-FULL-P | pc |   | 0.3 | 0.03 | 1.5 | 72 | 0.45 | 2.16 | 2.61 | 3.48 | 3.96 | 2.61 |
| NM-1 | Rod | 130 | MPI-L | pc |   | 0.2 | 0.25 | 3 | 36 | 0.6 | 9 | 9.6 | 9.6 | 10.2 | 10.2 |
| NM-1 | Rod | 210 | MPI-L | pc |   | 0.2 | 0.25 | 3 | 36 | 0.6 | 9 | 9.6 | 9.6 | 10.2 | 10.2 |
| NM-1 | Pin | 80 | MPI-P | pc |   | 0.2 | 0.06 | 1.5 | 72 | 0.3 | 4.32 | 4.62 | 6.16 | 5.52 | 4.62 |
| NM-1 | Pin | 130 | MPI-P | pc |   | 0.2 | 0.06 | 1.5 | 72 | 0.3 | 4.32 | 4.62 | 6.16 | 5.52 | 4.62 |
| NP-1 | Cylinder | 80 | FPI-AL | pc |   | 0.3 | 0.45 | 3 | 36 | 0.9 | 16.2 | 17.1 | 17.1 | 18 | 17.1 |
| SP-2 | Rod | 140 | PEEN-L | pc |   | 0.5 | 0.35 | 3 | 36 | 1.5 | 12.6 | 14.1 | 14.1 | 15.6 | 15.6 |
| SP-2 | Rod | 220 | PEEN-LOC | pc |   | 0.5 | 0.12 | 3 | 36 | 1.5 | 4.32 | 5.82 | 5.82 | 7.32 | 7.32 |
| SP-2 | Cylinder | 90 | PEEN-AL | pc |   | 0.5 | 0.15 | 3 | 36 | 1.5 | 5.4 | 6.9 | 6.9 | 8.4 | 6.9 |
| SP-2 | Pin | 90 | PEEN-P | pc |   | 0.5 | 0.07 | 1.5 | 72 | 0.75 | 5.04 | 5.79 | 7.72 | 8.04 | 5.79 |
| CR-1 | Rod | 150 | CR-RUN | tank-day | 6 | 0 | 1 | 3 | 6 | 0 | 6 | 6 | 6 | 6 | 6 |
| CR-1 | Pin | 100 | CR-RUN | tank-day | 24 | 0 | 1 | 1.5 | 3 | 0 | 3 | 3 | 4 | 6 | 3 |
| CD-1 | Rod | 230 | CD-RUN | load | 12 | 0 | 2.5 | 3 | 3 | 0 | 7.5 | 7.5 | 7.5 | 15 | 15 |
| CD-1 | Rod | 250 | CD-CHR | load | 12 | 0 | 1 | 3 | 3 | 0 | 3 | 3 | 3 | 6 | 6 |
| CD-1 | Pin | 140 | CD-RUN | load | 48 | 0 | 2.5 | 1.5 | 1.5 | 0 | 3.75 | 3.75 | 5 | 15 | 3.75 |
| CD-1 | Pin | 160 | CD-CHR | load | 48 | 0 | 1 | 1.5 | 1.5 | 0 | 1.5 | 1.5 | 2 | 6 | 1.5 |
| OV-1/2 | Rod | 120 | E-4 | oven-day | 12 | 0 | 0.5 | 3 | 3 | 0 | 1.5 | 1.5 | 1.5 | 3 | 3 |
| OV-1/2 | Rod | 160 | E-23 | oven-day | 12 | 0 | 1 | 3 | 3 | 0 | 3 | 3 | 3 | 6 | 6 |

… (29 more rows in the original file)

**Sheet: Sizing basis**

| SIZING BASIS: where the in-process limits come from |   |   |   |
|---|---|---|---|
| Inches. Blue = input from drawing, BOM or manual. White = calculated. The router limit sits inside the calculated window. |   |   |   |
| Item | Min / value | Max | Working and source |
| Common allowances |   |   |   |
| Cadmium per surface | 0.0005 | 0.0008 | Dwg 71-4410 table, 71-4440 note 5 |
| Chrome per side after grinding | 0.003 | 0.005 | Both drawings |
| Chrome grind stock per side | 0.003 | 0.005 | MPM-210 5.3 |
| Scale and decarb + clean-up, per side | 0.004 | 0.003 | MPM-210 3.2 (first) and 3.3 (second) |
| Bow, TIR per inch of as-hardened length | 0.001 |   | MPM-210 3.1. Half shows up per side |
| Rod: hardening stock |   |   |   |
| As-hardened length, with extension and face stock | 22.01 |   | 21.350 + .650 extension + .010 on the piston end face |
| Stock needed on dia | 0.036 |   | 2 x (.0110 bow + .004 + .003) |
| Saw length | 22.25 |   | MPM-210 3.6, .12 each end. Router 22.25 to 22.31 |
| Rod: main OD |   |   |   |
| Finish over chrome | 1.7465 | 1.7475 | Dwg |
| Runout effect per side, plated to base | 0.0005 |   | MPM-210 5.2 |
| Pre-chrome window | 1.7385 | 1.7395 | Thickest side must stay under .005, thinnest side over .003. Router 1.7385 to 1.7395 |
| As-plated | 1.7535 | 1.7565 | Router 1.7535 to 1.7565 |
| Deposit per side, nominal / most | 0.008 | 0.009 | At .001 per h + .5 h: 8.5 h nominal, 9.5 h longest |
| Hard-turned size (grind stock .010 to .014) | 1.7495 | 1.7525 | MPM-210 4.3. Router 1.7500 to 1.7520, T-14 holds ±.0010 |
| Turned size before hardening, smallest | 1.7755 |   | Router 1.776 to 1.780 |
| Rod: land, thread and lug bore |   |   |   |
| Land after cad | 1.3735 | 1.375 | Dwg |
| Land pre-cad | 1.3725 | 1.3734 | Min part gets min cad, max part gets max cad. Router 1.3725 to 1.3734 |
| Land turned before hardening, smallest | 1.4094 |   | Router 1.410 to 1.414 |
| Thread major after cad | 1.2386 | 1.25 | Dwg table |
| Thread major pre-cad | 1.2376 | 1.2484 | Router 1.2376 to 1.2484 |
| Thread blank turned before hardening, smallest | 1.2844 |   | Router 1.285 to 1.289 |
| Thread pitch dia after cad | 1.1913 | 1.1959 | Dwg table |
| Thread pitch dia pre-cad | 1.1893 | 1.1927 | 60° thread: pitch dia grows 4 x plating thickness. Router 1.1893 to 1.1927 |
| Lug bore after cad | 1.25 | 1.251 | Dwg |
| Lug bore pre-cad | 1.2516 | 1.252 | Router 1.2516 to 1.2520. J-07 holds ±.0002, so the whole window is used |
| Lug bore roughed soft | 1.2218 | 1.2318 | MPM-210 3.5, .020 to .030 under Ø1.2518. Router 1.2235 to 1.2295 |
| Lug bore CL to shoulder, finished | 17.496 | 17.504 | Dwg 17.500 ±.004 |
| Same, pre-cad | 17.4955 | 17.5032 | Cad on the shoulder adds one thickness. Router 17.4960 to 17.5030 |
| Pin |   |   |   |
| Finish over chrome | 0.9985 | 0.999 | Dwg |
| As-hardened length | 3.6 |   | Dwg. Centerless, so no extension |
| Stock needed on dia | 0.0176 |   | 2 x (.0018 + .004 + .003) |
| Pre-chrome, widest window the drawing allows | 0.989 | 0.9925 | No runout allowance on G-31 (MPM-210 5.5). Router aims for the middle: .9900 to .9915 |
| Pre-chrome, router | 0.99 | 0.9915 |   |
| Chrome per side that results | 0.0035 | 0.0045 | Inside .003 to .005 with .0005 in hand at each end |
| Turned size before hardening, smallest | 1.0091 |   | Router 1.010 to 1.012 |
| As-plated window | 1.005 | 1.0085 | Router 1.0055 to 1.0080, tightened to keep the longest run at 9.5 h |
| Cross hole pre-cad | 0.1926 | 0.197 | Router .193 to .196 |
| Cylinder bore |   |   |   |
| Finish after coat and lap | 2.75 | 2.7515 | Dwg |
| Hard coat thickness, AN-1 | 0.0017 | 0.0023 | MPM-210 8.1, .0020 ±.0003. Bore closes by this on dia |
| Lap removal on dia | 0.0002 | 0.0004 | MPM-210 8.2 |
| Honed size, window | 2.7521 | 2.7528 | Router 2.7523 to 2.7527, the ±.0002 H-12 holds, in the middle |
| Honed size, router | 2.7523 | 2.7527 |   |
| Finish that results | 2.7502 | 2.7514 | Inside 2.7500 to 2.7515 |
| Finish-turned bore | 2.7475 | 2.7495 | MPM-210 4.4, .003 to .005 hone stock. Router 2.7475 to 2.7495 |
| Rough bore | 2.6865 | 2.6905 | MPM-210 4.4, .060 under. T-08 holds ±.002. Router 2.6865 to 2.6905 |
| Bushing interference in lug bore (both lugs) | 0.001 | 0.0025 | Dwg note 3 asks .0010 to .0025 |

**Sheet: Open items**

| OPEN ITEMS BEFORE RELEASE |   |   |   |   |
|---|---|---|---|---|
| No. | Owner | What is needed | Affects | What the plan assumes until answered |
| 1 | Ruth (design) | Decarb note. Rod note 2 allows partial decarb on lug faces and radius only; pin note 2 on end faces only. Is the rod lug-to-shank transition part of the lug? Are the pin chamfers and cross hole covered? They cannot be machined after hardening here. | Rod 30, 50, 70, 80; Pin 20, 40 | Rod transition is hard turned and ground. Pin chamfers and hole stay as hardened, .003 max on coupon. |
| 2 | Ruth (design) | Cylinder port boss outline and height, and the lockwire hole the gland wire ties to, are not dimensioned on rev B. | Cyl 20, 30, 50; Assy 140 | Boss about 1.0 wide and .30 above the OD, scaled from the drawing; hole in the open-end boss. Ø4.00 bar only just covers this. |
| 3 | Ruth (design) | Start of the rod chrome zone. 14.90 ±.03 is given, its distance from the shoulder is not. | Rod 150 | .08 to .12 from shoulder, scaled. |
| 4 | Ruth (design) | BOM seal sizes. By AS568 nominal IDs, dash 218 (1.234) looks small for the Ø1.747 rod and dash 222 (1.484) large for the Ø1.374 land. Checked from general knowledge, not a table in the folder. | Assy 70, 90 | BOM as issued. Please confirm before seals are bought. |
| 5 | Ruth (design) | Lubricant for the piston nut thread (assembly note 4). | Assy 100 | MIL-PRF-83282. |
| 6 | Kevin (finishing) | Both CR-1 tanks on the same day for all 9 tank-days, with a week of notice; current on by 07:00. Confirm an E-23 shut after 17:00 still books as one oven-day. | Rod 150, 160; Pin 100, 110 | Yes to all. |
| 7 | Kevin (finishing) | Check bake rules against the spec revisions in force: 4 h to bake after etch, chrome and cad; 23 h soak after chrome and cad; 4 h stress relief before each plating. If op 200 proves unnecessary, 1.5 oven-days come back. | All OV-1/2 ops | As on the routers. |
| 8 | Kevin (finishing) | HT-1 coupon run: can the line hold .003 partial decarb on as-milled surfaces? Then confirm temper is far enough above the 400°F top of the bakes. | Rod 50; Pin 40 | Yes. If not, the lug and pin ends have no way to be cleaned up. |
| 9 | Kevin (finishing) | Trial fit TM-0550 on a Ø1.739 land. It is rated Ø1.74 to 1.76 and the chrome mask seals on the pre-plate size. | Rod 150 | It seals. |
| 10 | Cheyenne (machining) | Prove hard turning on this rod (22 in, between centers) and commit the T-14 and T-08 hours. T-08 has no backup. One CBN set on hand is not enough for production. | Rod 70; Cyl 20 | Rod hard turns like the axles. |
| 11 | Alejandra (NDT) | Review of NDT placement (MPM-210 9.1) and technique sheets: rod MPI after the extension is gone, through chrome, with no arc burns; temper etch acceptance on the blended lug end. | Rod 110 to 130, 190 to 210; Pin 60, 80, 130; Cyl 80 | Placement as shown. |
| 12 | Randy (machine shop) | Tooling not in the crib query: pin OD masks for cad (48), cross-hole plugs (48), cylinder masks for AN-1, cut-off fixture for the rod lug end, drive for the Ø.875 extension on T-14, 250 lb-ft torque wrench and nut socket, rod holding fixture. | Rod 20, 70, 180; Pin 100, 140; Cyl 100, 110; Assy 100 | Available before first article. Please name who orders them. |
| 13 | Rosemary (production control) | Hold 14 oven-days firm, and schedule pin lots 2-1-2-1. A two-lot month uses 14.0. A rebake in that month has no slot. | All OV-1/2 ops | 14.0 is available every month. |
| 14 | Regina (program) | Agree lots of 12 rods and cylinders, with assembly, test and shipment in sixes. | All | Agreed. |

## 71-4400\_process\_plan\_memo.docx

[Open the file](output/71-4400_process_plan_memo.docx) · Word document, 40 KB

**MEMO**

**To:** Nancy Cunningham **cc:** Regina Vega **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** September 18, 2026  
**Subject:** 71-4400 retract actuator process plan, for process planning board September 21

**The plan makes 36 a month on next spring's machines and shifts.** Rods and cylinders run in lots of 12, pins in lots of 48, and assembly, test and shipment in sixes. No machine goes over our 90% limit. The ovens set the pace: 12.75 of our 14 oven-days in an average month, and all 14 in a month that carries two pin lots. A rebake in such a month has no slot. I recommend the board review the routers now and hold release until the items at the end are closed.

| **Tightest work centers** | **Load** | **Open**     | **Average** | **Two-pin-lot month** | **What drives it**                                   |
|---------------------------|----------|--------------|-------------|-----------------------|------------------------------------------------------|
| OV-1/2                    | 12.75    | 14 oven-days | 91%         | 100%                  | Four bakes per rod lot, three per pin lot            |
| T-08                      | 75 h     | 84 h         | 89%         | 89%                   | Cylinder roughing. No backup if it goes down         |
| T-14                      | 198 h    | 236 h        | 84%         | 88%                   | Rod roughing and hard turning, cylinder finish, pins |
| M-22                      | 138 h    | 165 h        | 83%         | 83%                   | Rod lug, cylinder lug and ports                      |
| SP-2                      | 33 h     | 40 h         | 82%         | 86%                   | Rods twice, cylinders, pins                          |
| G-44                      | 30 h     | 38 h         | 79%         | 79%                   | Rod thread                                           |
| G-20                      | 50 h     | 66 h         | 76%         | 76%                   | Rod grinds before and after chrome                   |
| CR-1                      | 9        | 12 tank-days | 75%         | 83%                   | Both tanks, same day, every lot                      |

##### The calls I made and why

- **Rod gets a throwaway extension on the lug end.** G-20 and G-44 need a center in both ends, and the drawing forbids one in the finished lug. The extension carries the center through chrome grind. It is then cut off, and the new surface is etched, baked, inspected and re-peened before cad.

- **Grinding is split.** T-14 hard turns off the hardening stock, so G-20 only finishes. Cylinder roughing goes to T-08 to make room on T-14, and all pin grinding goes to the centerless, G-31.

- **Rod thread and lug bore are finished after hardening**, on G-44 and J-07, to pre-cad limits. The routers give the size at each step, so nobody works out a plating allowance.

- **Rods are baked four times and pins three.** Each gets 4 hours after the temper etch, before peening and chrome, then 23 hours after chrome and 23 after cad. Rods get one more 4-hour bake after the cut-off. That is normal practice at 260-280 ksi.

- **Chrome current is on by 07:00.** The run takes 8.5 to 9.5 hours and must be baked within 4 hours, but the oven door has to be shut by 18:00. Both tanks run together so that 12 rods or 48 pins fill one oven charge.

- **Cracks and burns are looked for before peening and plating hide them.** Steel is checked again after chrome grinding and cut-off. Cylinders get penetrant after honing, before peen and anodize.

##### What I did with the kickoff ideas

| **Idea**                                       | **Decision**       | **Why**                                                                                                                                                              |
|------------------------------------------------|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Randy: start from the 3310 router              | **Partly**         | Kept lapped centers, same centers for both grinds, and his saw and plating logic. The rest is for a 180-200 ksi rod with no peen and no etch.                        |
| Randy: roll the thread after heat treat        | **No**             | This rod is 52-54 HRC; TR-5 stops at 40. Grinding fits: G-44 at 79%.                                                                                                 |
| Randy: rough and finish rods on G-20           | **No**             | 102% of G-20 before any pins.                                                                                                                                        |
| Cheyenne: centerless, hard turning, old 2-axis | **Yes, all three** | They are what makes G-20 and T-14 fit.                                                                                                                               |
| Kevin: one long bake after cad                 | **No**             | At 260-280 ksi, hydrogen has to come out within hours of chrome. Waiting until after cad risks cracked rods, and cad seals it in. The 14 oven-days cover both bakes. |
| Kevin: drop temper etch                        | **No**             | Drawing note 7 requires it, and mag particle cannot see a grinding burn. Rods: once in full, once on the cut-off area only. Pins: once.                              |
| Robert: bushings early, bored on M-22          | **No**             | Bronze cannot go in the anodize tanks, and the rod is still to be plated and baked. They go in at PR-3 after finishing (70% loaded).                                 |
| Robert: topcoat before test                    | **No**             | Paint can hide a leak, and a failed unit gets opened. Painting after test also frees the stand (69% loaded).                                                         |

##### Regina: why not lots of 6

A half-full oven charge costs the same as a full one. Rods in sixes need 18 oven-days a month against 14, before any pins. Even if Kevin confirms that the rod bake after cut-off can go, they need 15. Sixes all the way through would also put T-08, T-14, M-22 and shot peen over 90%.

What you get instead: assembly, test and shipment in sixes. Every rod has a serial number, and each lot of 12 is plated as two recorded tank loads of 6, so a plating escape traces to 6. A heat treat or bake escape still traces to 12. If you want more protection, we can hold the second six out of assembly until the first six pass test. I need your agreement to the twelves before release.

##### What I need before release

| **From**  | **Needed**                                                                                                                                                                                                                                                                                    | **If the answer is no**              |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Ruth      | Whether the decarb allowance covers the rod lug transition, pin chamfers and pin cross hole. Dimensions for the cylinder port bosses and lockwire hole, and where the chrome zone starts; I scaled these. Check of two seal sizes on the BOM (dash 218 and 222) that look wrong for this rod. | Rod, pin and cylinder routers change |
| Kevin     | Check of my bake times and the 4-hour limits against the current specs, which were not in the folder. Both tanks on the same day, current on by 07:00, and a late-shut 23-hour bake still booked as one oven-day. A coupon run showing HT-1 holds .003 decarb. Trial fit of the chrome mask.  | Oven count or rod lug route changes  |
| Cheyenne  | Hard-turn trial on a 22-inch rod, more CBN inserts, and commitment of T-08 and T-14 hours.                                                                                                                                                                                                    | G-20 is over capacity                |
| Alejandra | Level III review of every inspection placement.                                                                                                                                                                                                                                               | Sequence changes                     |
| Randy     | Owner for tooling not in the crib: pin cad masks, cut-off fixture, anodize masks, nut socket and torque wrench.                                                                                                                                                                               | No first article                     |
| Rosemary  | 14 oven-days held firm, pin lots scheduled 2-1-2-1 by month.                                                                                                                                                                                                                                  | We miss 36                           |

Two other points. The load is for April 2027 on; January first article runs on today's staffing, which I have not checked. And the active 3310 router rolls a 40-43 HRC part on a 40 HRC machine and calls a 3-hour bake that is not one of our certified cycles. That is worth a separate look.
