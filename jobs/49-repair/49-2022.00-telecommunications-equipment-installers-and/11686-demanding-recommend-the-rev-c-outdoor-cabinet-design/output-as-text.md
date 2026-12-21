# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRT24-GA-C.dxf

[Open the file](output/PRT24-GA-C.dxf) · CAD drawing (DXF), 143 KB

```
Drawing with 299 objects on the layers 0, Defpoints, OUTLINE, EQUIP, DIM, TEXT, HX, AIR, CHANGE, HIDDEN, BORDER
Text in the drawing:
FIBER SPLICE/SPLITTER PANEL
JUMPER MANAGER
RECTIFIER SHELF VS-2400
OLT 2 SPACE (CUSTOMER)
OLT 1 TX-8R
ROUTER HRD-R210
RTU-8E
SPARE, CUSTOMER (3 RU)
3 MODULES, 240 V
CV12-110FT
CV12-110FT
CV12-110FT
CV12-110FT
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
GROUND BAR
LEFT WALL
GFCI
LEFT WALL
FRONT VIEW, DOOR REMOVED
SCALE 1:8
DOOR
HX50-48 (NO CHANGE)
BLOWER HOUSING
RETURN
SPLICE/SPLITTER PANEL
JUMPER MANAGER
RECTIFIER SHELF  13.90
OLT 2 SPACE  10.20
OLT 1  10.20
ROUTER  15.60
RTU-8E
SPARE, CUSTOMER
BATTERY, 4 BLOCKS
DOES NOT MOVE
FLOOR TRAY
GND BAR
GFCI
SHELF EXHAUST
COOLED AIR IN, LOW
RAIL FACE, BOTH RAILS
0.50
CLEAR
SIDE SECTION, FROM THE RIGHT
SCALE 1:8
DETAIL A: WHY THE RAILS GO TO 6.00
OLT 1 FROM THE SIDE, JUMPER IN. SCALE 1:2.5
DOOR
BLOWER
HOUSING
RAIL FACE
OLT 1
SC PLUG + BOOT
0.30
CLEAR
BEND 1.18 MIN
0.35
AT 5.00 (REV B) THE DOOR
PINCHES THE JUMPERS BY 0.70.
AT 7.00 THE ROUTER PLUGS
HIT THE BACK PANEL BY 0.50.
FOR VALMARK
RAIL FACE  6.00 IN FROM INSIDE DOOR FACE
BOTH RAILS. REV B WAS 5.00.
FINISH  POWDER COAT, RAL 1001
LIGHT TAN, INSIDE AND OUT. NO GREEN.
MASK SIX GROUND PADS, BARE METAL
STUD PAIRS 0.625 CENTERS. MATCH TO LUGS GND-K2.
DOOR CUTOUT 11.0 x 20.5, NO CHANGE
GROUND BAR AND GFCI HOLES TO LEFT SIDE WALL.
THIRD RADIO GLAND IN BOTTOM PLATE. DOOR STAY.
CHECK EVERY RAIL HOLE TAKES A CAGE NUT.
NOTES
1. ALL DIMENSIONS IN INCHES.
2. RAILS ON SLOTTED BRACKETS, 1.00 CENTERS.
   SET AT 6.00. NO OTHER SETTING CLEARS BOTH
   THE OLT JUMPERS AND THE ROUTER PLUGS.
3. FLOOR TRAY AND BATTERY STAY PUT: BLOCKS
   5.00 FROM INSIDE DOOR FACE.
4. RECTIFIER SHELF GOES ABOVE BOTH OLTS. ITS
   EXHAUST LEAVES THE TOP COVER. DO NOT
   MOUNT AN OLT OVER IT.
5. KEEP 1.5 CLEAR BOTH SIDES OF THE OLTS. AIR
   GOES IN ON THE RIGHT, OUT ON THE LEFT.
6. BLANK U15-U16 UNTIL OLT 2 IS FITTED.
7. U8-U10 STAYS EMPTY FOR THE CUSTOMER.
8. GROUND BAR AND GFCI ON LEFT SIDE WALL,
   U1 TO U6, FORWARD OF THE BATTERY. SHOWN
   FOR ZONE; FIT HOLES TO THE PARTS.
9. CABLE ENTRY THROUGH BOTTOM GLAND PLATE.
   FIBER UP LEFT, POWER UP RIGHT, BEHIND RAILS.
10. DOOR SWINGS RIGHT, 110 DEGREES. FIT DOOR
   STAY. HX50 CORE COVER ON QUARTER-TURNS.
11. CABINET FLOOR 48 ABOVE GRADE ON THE
   STANDARD POLE BRACKET.
12. 591 LB ON BRACKET FULLY LOADED. LIMIT 600.
CHANGED FROM REV B
ITEM
REV B
REV C
RAIL FACE
5.00
6.00
RECTIFIER SHELF
U13-U15
U17-U19
OLT 1
U16-U17
U13-U14
OLT 2 SPACE
U18-U19
U15-U16
GROUND BAR, GFCI
BACK WALL
LEFT SIDE WALL
RADIO GLANDS
2
3
GROUND STUDS
SINGLE
PAIRS
MOVED IN REV C
RAIL, GROUND
PAPIO CREEK CABINET & INTEGRATION, OMAHA NE
PRT-24 REV C GENERAL ARRANGEMENT
DWG PRT24-GA-C
SHEET 1 OF 1
DRAWN
APPROVED
SCALE 1:8 ON 11 x 17
FOR FREEZE 2026-11-20
```

## PRT24-GA-C.pdf

[Open the file](output/PRT24-GA-C.pdf) · PDF, 404 KB

1 drawn or scanned page (404 KB).

## PRT24\_RevC\_design.xlsx

[Open the file](output/PRT24_RevC_design.xlsx) · Excel workbook, 99 KB

**Sheet: Summary**

| PRT-24 Rev C: one design, checked against the requirements |   |   |   |   |   |
|---|---|---|---|---|---|
| Prepared for the Valmark freeze, Friday, November 20, 2026. Green = meets, yellow = meets with nothing spare, red = does not. Every figure here is a live link to the sheet named. |   |   |   |   |   |
| No. | Requirement | Rev C | Margin | Result | Working and comment |
| M1 | Air into every unit at or below its rating, 115 °F, maximum load | 64.3 °C into the OLTs, limit 65 | 0.7 °C | OK on paper | Heat. Thin margin, resting on one pilot. First thing to prove |
| M2 | 8 h for voice, any season, end of battery life | 8.0 h worst winter, 8.5 h summer | 0.0 h | AT THE LIMIT | Battery. Nothing in hand at -20 °F with a worn-out battery. Prove the cooling rate |
| M2 | Radios, as agreed with the customer | On for 2.0 h | 0 | OK | Written promise is 2 h. Four hours does not fit |
| M3 | One module out: carry maximum load and recharge in 24 h | 1,301 W left for 815 W; 14 h recharge | 10 h | OK | Rectifier |
| M4 | 600 lb on the bracket | 591.2 lb | 8.8 lb | OK | Weight. Weigh the first one |
| M5 | 24 RU, 3 together empty | 24 RU, U8 to U10 empty | 0 | OK, 24 of 24 | Rack layout |
| M6 | Space and power for a second OLT | U15-U16, feeds P5 and P6 |   | OK | DC feeds. Panel feeder ports for OLT 2 are still open, see Assumptions 2 |
| M7 | No more than \$540 recurring | \$528.50 | \$11.50 | OK | Cost |
| M7 | No more than \$2,500 one-time | \$1,150 | \$1,350 | OK | Cost. Harness form board only |
| M8 | Central office grounding and NEC | One RTN bond, two-hole lugs, 10 A on 14 AWG |   | OK | Grounding and AC, DC feeds |
| W1 | One person, hand tools | All routine service except batteries |   | Mostly | Blocks are 73 lb at chest height. Two people |
| W2 | Less shop time | 14.45 h against 14.50 |   | No gain | DC work moves to the form board, the additions use up the hours |
| W3 | Longer radio backup | 2 h |   | No | See Battery, cases D and E |
| Rev C in short |   |   |   |   |   |
| 1.  Rectifier shelf moves above the OLTs (U17-U19). OLT 1 at U13-U14, OLT 2 space at U15-U16. Rails at 6.00 in. Finish stays RAL 1001 light tan. |   |   |   |   |   |
| 2.  Three rectifier modules on 240 V. |   |   |   |   |   |
| 3.  Same battery, used further: cut-off at 44.4 V, kept at 60 °F or warmer, radios off after two hours. |   |   |   |   |   |
| 4.  Right fiber jumpers (blue end in the OLT, green end in the panel), 2 m. |   |   |   |   |   |
| 5.  One bond between DC return and ground, two-hole lugs, 10 A radio breakers. |   |   |   |   |   |
| 6.  From the request list: OLT 2 pre-wire, third radio, door stay, built-ahead harness, quick-release core cover, ground bar and GFCI on the side wall, door chart. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| Build from: Rack layout, DC feeds, Grounding and AC |   |   |   |   |   |
| Figures: Inputs, Battery, Battery working, Rectifier, Heat, Weight, Cost |   |   |   |   |   |
| Decisions: Requests (21 requests, 12 additions) |   |   |   |   |   |
| Background: Pilot evidence, Assumptions, First cabinet tests |   |   |   |   |   |

**Sheet: Rack layout**

| Rack positions and rail setting |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RU 1 is at the bottom. Positions and the rail setting match drawing PRT24-GA-C. |   |   |   |   |   |   |   |
| Position | Equipment | RU | Rev B position | Depth behind flange, in | Back of unit to back panel, in | Clear at rail 6.00? | Notes |
| U21-U24 | Fiber splice/splitter panel FSP-4-32 | 4 | U21-U24 | 11 | 8 | OK | Not moved. SC/APC front |
| U20 | Jumper manager JM-1U | 1 | U20 | 3 | 16 | OK | Not moved |
| U17-U19 | Rectifier and distribution shelf VS-2400, three modules | 3 | U13-U15 | 13.9 | 5.1 | OK | MOVED UP, above both OLTs. Exhaust leaves the top cover and goes to the return grille in the door |
| U15-U16 | OLT 2, customer fits later | 2 | U18-U19 | 10.2 | 8.8 | OK | MOVED. Blank panel until OLT 2 arrives. Feeds P5 and P6 landed, capped and tagged here |
| U13-U14 | OLT 1 TX-8R | 2 | U16-U17 | 10.2 | 8.8 | OK | MOVED DOWN, below the shelf, same place as at P-04 |
| U12 | Router HRD-R210 | 1 | U12 | 18.5 | 0.5 | OK | Not moved. Depth is 15.6 in plus 2.9 in for rear plugs and cable |
| U11 | RTU-8E | 1 | U11 | 6 | 13 | OK | Not moved |
| U8-U10 | Spare for customer, empty | 3 | U8-U10 |   |   |   | Not moved. Three RU together |
| U1-U7 | Battery, 4 x CV12-110FT on floor tray | 7 | U1-U7 | 15.5 | 4.5 | OK | Not moved. Front of blocks stays 5.00 in from the door; the tray does not move with the rails |
|   | Total RU | 24 |   |   |   | OK, 24 of 24 | No free RU. This rules out the air baffle, the battery drawer and a second string |
| OLT airflow is in on the right and out on the left: keep 1.5 in clear both sides. Dress power up the right and fiber up the left, behind the rails. |   |   |   |   |   |   |   |
| Rail setting: the only position that works is 6.00 in |   |   |   |   |   |   |   |
| Ref | Dimension, in |   |   | Source |   |   |   |
| Housing | 2 |   |   | HX50 blower housing depth into cabinet, U8 to U15 (Kestrel) |   |   |   |
| Cabinet | 25 |   |   | Inside door face to back panel (PRT24-GA-B) |   |   |   |
| Optic | 0.35 |   |   | OLT receptacle proud of the flange (Tessaline) |   |   |   |
| Boot | 2.17 |   |   | SC connector and boot beyond the receptacle (Larkspur) |   |   |   |
| Bend | 1.18 |   |   | Minimum bend radius after the boot (Larkspur) |   |   |   |
| Jumper | 3.7 |   |   | Room a plugged-in jumper needs in front of the rail face |   |   |   |
| Router | 18.5 |   |   | Room the router needs behind the rail face |   |   |   |
| RAIL FACE | 6 |   |   | Rev C setting, inside door face to rail face, both rails. Rev B was 5.00 |   |   |   |
| Rail face | In front: gap to housing less jumper |   |   | Behind: gap to back panel less router |   | Works? |   |
| 4 | -1.7 |   |   | 2.5 |   | FAIL |   |
| 5 | -0.7 |   |   | 1.5 |   | FAIL |   |
| 6 | 0.3 |   |   | 0.5 |   | OK |   |
| 7 | 1.3 |   |   | -0.5 |   | FAIL |   |
| 8 | 2.3 |   |   | -1.5 |   | FAIL |   |
| Spare at 6.00 in: 0.30 in front, 0.50 in behind. Do not let the setting drift. The rail brackets are on 1.00 in centers, so there is no in-between position. |   |   |   |   |   |   |   |
| OLT 1 jumper length |   |   |   |   |   |   |   |
| Leg | Inches |   |   | How |   |   |   |
| Across | 17.75 |   |   | OLT port to the left side, worst case full width |   |   |   |
| Up | 21 |   |   | Bottom of U13 to top of U24 |   |   |   |
| Across | 17.75 |   |   | Side to the far panel adapter, worst case |   |   |   |
| Panel | 3 |   |   | Adapters recessed behind the swing cover |   |   |   |
| Ends | 6 |   |   | Connectors and easy bends |   |   |   |
| TOTAL | 65.5 |   |   | A 1 m jumper is 39.4 in, a 2 m jumper is 78.7 in. Use 2 m. |   |   |   |

**Sheet: DC feeds**

| DC feed schedule, -48 V, and controller settings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BUILD FROM THIS SHEET. Orange = different from Rev B. Cut TWO wires at the length shown for every feed, one -48 V and one RTN. STRING THE LENGTHS ON UNIT 7 BEFORE CUTTING: they are worked from Rev B, not measured. |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Group | Feeds | Breaker, A | Wire, AWG | CUT LENGTH, each wire, ft | Full run, one way, ft | Max load, W | Max current, A | Volts lost in wire | Volts at equipment | Equipment needs, V | Notes |
| BATT |   | Battery string | 60 | 6 | 6 | 6 | 815 | 18.3559 | 0.1082 |   |   | Rev B was 5 ft. Positive to RTN bar, negative through the 60 A battery breaker |
| NP1 | NP | Radio, sector 1 | 10 | 14 | 6 | 110 | 105 | 2.3127 | 1.5976 | 45.4024 | 42.5 | Was P5 at 20 A. 14 AWG may not be protected above 15 A. Shop cuts the tail only, shelf to surge protector and gland. Outdoor cable is on the site job; 110 ft is typical |
| NP2 | NP | Radio, sector 2 | 10 | 14 | 6 | 110 | 105 | 2.3127 | 1.5976 | 45.4024 | 42.5 | Was P6 at 20 A. Same |
| NP3 | NP | Radio, sector 3 | 10 | 14 | 6 | 110 | 105 | 2.3127 | 1.5976 | 45.4024 | 42.5 | NEW, with surge protector and gland. On two-radio poles leave the breaker off |
| NP4 | NP | Spare |   |   |   |   |   |   |   |   |   | Empty, blank fitted. Held for a door light or small customer load. Drops with the radios |
| P1 | P | OLT 1 feed A | 10 | 14 | 5 | 5 | 165 | 3.726 | 0.117 | 44.283 | 40 | Rev B was 4 ft |
| P2 | P | OLT 1 feed B | 10 | 14 | 5 | 5 | 165 | 3.726 | 0.117 | 44.283 | 40 | Rev B was 4 ft |
| P3 | P | Router feed A | 10 | 14 | 5 | 5 | 90 | 2.0299 | 0.0637 | 44.3363 | 44 | Rev B was 4 ft. Rear plugs |
| P4 | P | Router feed B | 10 | 14 | 5 | 5 | 90 | 2.0299 | 0.0637 | 44.3363 | 44 | Rev B was 4 ft. Rear plugs |
| P5 | P | OLT 2 feed A | 10 | 14 | 4 | 4 | 165 | 3.7241 | 0.0935 | 44.3065 | 40 | NEW. Landed at U15-U16, capped and tagged. Breaker fitted, left OFF until OLT 2 goes in |
| P6 | P | OLT 2 feed B | 10 | 14 | 4 | 4 | 165 | 3.7241 | 0.0935 | 44.3065 | 40 | NEW. Same |
| P7 | P | RTU | 5 | 16 | 5 | 5 | 10 | 0.2253 | 0.0112 | 44.3888 | 36 | Rev B was 4 ft |
| P8 | P | Heat exchanger fans | 10 | 14 | 7 | 7 | 70 | 1.579 | 0.0694 | 44.3306 | 40 | MOVED from NP1, so the fans stay on as long as the voice equipment. Through the door loop. Rev B was 6 ft |
| Voltage check is the worst moment: radios at the 47.0 V NP cut-off, everything else at the 44.4 V P cut-off, maximum load, one feed carrying it all. Lengths are Rev B lengths adjusted for the new positions and rounded up; the 6 ft radio tail is my estimate. Before the form board is laid out, hang a … |   |   |   |   |   |   |   |   |   |   |   |   |
| Controller settings (enter on the front panel, print the page, put it in the cabinet file) |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting |   |   | Rev C |   | Rev B |   | Why |   |   |   |   |   |
| Float |   |   | 54.0 V |   | 54.0 V |   | No change. 13.5 V a block, per Corvane |   |   |   |   |   |
| Equalize |   |   | Off |   | Off |   | No change |   |   |   |   |   |
| Charge current limit |   |   | 10.0 A |   | 10.0 A |   | No change. A block can take 27 A |   |   |   |   |   |
| P group disconnect |   |   | 44.4 V |   | 47.0 V |   | 1.85 V a cell. Uses battery we already own. Stays 0.3 V above the router's 44.0 V shutdown after wire loss, so do not set it lower |   |   |   |   |   |
| P group reconnect |   |   | 51.0 V |   | 51.0 V |   | No change. Above the 49 to 50 V the battery floats back to with the load off, so it cannot chatter |   |   |   |   |   |
| NP group disconnect, time |   |   | 2.0 h after AC loss |   | Kit not fitted |   | Needs kit VS-NPK. Radios off at two hours, voice carries on |   |   |   |   |   |
| NP group disconnect, voltage |   |   | 47.0 V |   | Kit not fitted |   | Whichever comes first. Sheds the radios early if a second outage hits a half-charged battery |   |   |   |   |   |
| NP group reclose |   |   | With AC |   | n/a |   | Built in. Radios return when commercial or generator power does |   |   |   |   |   |
| Pad heater thermostat |   |   | Close 60 / open 70 °F |   | Close 40 / open 50 °F |   | TS-6070. Not a controller setting; check the part number on the heater |   |   |   |   |   |
| Strap W1 in shelf |   |   | REMOVED, tag shelf |   | Factory fitted |   | Two screws behind the front cover. Leaves G5 as the only RTN to ground bond |   |   |   |   |   |
| Firmware |   |   | 3.8 |   | 3.8 |   | Lead-acid. Lithium needs 4.2, due third quarter 2027 |   |   |   |   |   |
| Why the heavier cables are not needed |   |   |   |   |   |   |   |   |   |   |   |   |
| Cable |   |   | Wire, AWG |   | One-way, ft |   | Volts lost |   | Volts at equipment |   | Needs, V | Result |
| Radio at 47.0 V, 14 AWG |   |   | 14 |   | 110 |   | 1.5976 |   | 45.4024 |   | 42.5 | 3 V to spare. 14 AWG is good to about 290 ft |
| Radio at 47.0 V, 10 AWG |   |   | 10 |   | 110 |   | 0.6176 |   | 46.3824 |   | 42.5 | \$112 a cabinet for about 1 V the radio does not need |
| Battery to shelf, 6 AWG |   |   | 6 |   | 6 |   | 0.1082 |   |   |   |   | About a tenth of a volt at maximum load |
| Battery to shelf, 2 AWG |   |   | 2 |   | 6 |   | 0.0427 |   |   |   |   | Saves 0.07 V, which is a few minutes of runtime |
| Longest 14 AWG radio run at 47.0 V, ft |   |   |   |   | 290.036 |   |   |   |   |   |   | One way. Poles longer than this need a bigger cable |

**Sheet: Grounding and AC**

| Grounding and AC schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| Orange = different from Rev B. |   |   |   |   |   |
| Ref | From | To | Conductor | Hardware | Notes |
| G1 | Main ground bar (MGB) | Site ground electrode | 2 AWG solid | Two-hole lug | By site crew. No change |
| G2 | Enclosure frame stud pair | MGB | 6 AWG | Two-hole long barrel | Bare metal under the lug, antioxidant |
| G3 | Door stud pair | Enclosure frame | 6 AWG braid | Two-hole long barrel | Bare metal both ends. Measure door to frame at turn-up: 5 milliohms or less |
| G4 | Rectifier shelf chassis | MGB | 6 AWG | Two-hole long barrel | Must read 0 A DC once W1 is out |
| G5 | Rectifier shelf RTN bar | MGB | 6 AWG | Two-hole long barrel | THE ONLY BOND between RTN and ground. Remove factory strap W1 in the shelf |
| G6 | OLT 1, router, RTU, panel chassis | MGB | 10 AWG | Two-hole where the unit has a stud pair, ring where it has one stud | One lead each. OLT stud pair is M5 on 0.625 in centers |
| G7 | OLT 2 chassis lead | MGB | 10 AWG | Two-hole | NEW. Landed at MGB, coiled and tagged at U15-U16 |
| Location: MGB and GFCI move from the back wall to the LEFT SIDE WALL, U1 to U6, forward of the battery, so both can be reached with the door open and nothing removed. Keep all six ground pads masked before paint. Keep the fiber behind the left rail, clear of the bar. |   |   |   |   |   |
| AC |   |   |   |   |   |
| Ref | From | To | Conductor | Breaker | Notes |
| A1 | AC load center | Rectifier shelf | 12 AWG, L1 + L2 + G | 2-pole 15 A | 240 V, line to line. NO NEUTRAL. Kit AC-240K. Was 120 V, 1-pole 20 A |
| A2 | AC load center | Battery pad heater | 14 AWG | 1-pole 15 A | 120 V. Thermostat TS-6070 in place of 40/50 |
| A3 | AC load center | GFCI receptacle | 14 AWG | 1-pole 15 A | 120 V. Now on left side wall |
| A4 | Generator inlet L14-30 | AC load center, interlocked | 10 AWG | 2-pole 30 A | No change. The generator must be a 120/240 V set with a four-wire L14-30. A 120 V only generator will not run the rectifiers |
| Check | Rectifier input at full output, A | 10.5263 | Times 1.25, A | 13.1579 | OK, 15 A breaker and 12 AWG carry it |
| Check | Load center spaces used (A1 2, A2 1, A3 1, A4 2) | 6 | Spaces in ACLC-6 | 6 | OK, but full. No spare AC position |

**Sheet: Inputs**

| Inputs used by every calculation |   |   |   |
|---|---|---|---|
| Yellow cells drive the workbook. Change one and everything follows. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Conditions |   |   |   |
| Hottest outside | 115 | °F | Requirements M1 |
| Coldest outside | -20 | °F | Requirements M1 |
| Sun on the cabinet, light tan | 240 | W | Requirements, measured on the Rev B tan finish |
| Loads |   |   |   |
| OLT, typical, each | 120 | W | Requirements / Tessaline |
| OLT, maximum, each | 165 | W | Requirements / Tessaline |
| Number of OLTs | 2 |   | Requirements M6: figure with both running |
| Router, typical | 62 | W | Requirements / Halden |
| Router, maximum | 90 | W | Requirements / Halden |
| RTU, typical | 8 | W | Requirements |
| RTU, maximum | 10 | W | Requirements |
| Heat exchanger fans, cold weather | 15 | W | Requirements |
| Heat exchanger fans, full speed | 70 | W | Requirements. Used for a summer outage |
| Radio, typical, each | 80 | W | Requirements |
| Radio, maximum, each | 105 | W | Requirements / Openfield |
| Number of radios | 3 |   | Elizabeth Hernandez, November 12: three sectors on every pole |
| Heat |   |   |   |
| HX50 heat exchanger | 50 | W/°C | Kestrel, fans at full speed, clean core |
| HX75 heat exchanger | 75 | W/°C | Kestrel |
| HX75 fan power | 130 | W | Kestrel |
| Rectifier efficiency | 0.95 |   | Requirements / Voltmark |
| OLT inlet above return air, rectifier BELOW the OLT | 8.75 | °C | Average of the five pilots built to the Rev B print, fans at full speed |
| OLT inlet above return air, rectifier ABOVE the OLT | 2.01 | °C | P-04, the one pilot built the other way round, fans at full speed |
| OLT and router inlet limit | 65 | °C | Tessaline, Halden |
| OLT high temperature warning | 55 | °C | Tessaline, fixed. Service is not affected by the warning |
| Rectifier |   |   |   |
| Module output on 240 V | 800 | W | Voltmark |
| Module output on 120 V | 400 | W | Voltmark |
| Module output drops above | 55 | °C | Voltmark, 2% of rating per °C |
| Drop per °C | 0.02 |   | Voltmark |
| Module temperature limit | 70 | °C | Voltmark |
| Float voltage | 54 | V | Unit 7 controller page; 13.5 V a block, Corvane |
| Charge current limit | 10 | A | Unit 7 controller page |
| Battery capacity, 10 h rate | 110 | Ah | Corvane CV12-110FT |
| Extra charge for losses | 1.15 |   | Requirements M3 |
| Time allowed to recharge | 24 | h | Requirements M3 |
| Battery |   |   |   |
| Cells in the string | 24 |   | 4 blocks x 6 |
| Capacity left at end of service life | 0.8 |   | Usual telecom end-of-life point. Not stated in the requirements |
| P group disconnect setting | 44.4 | V | Rev C setting. 1.85 V a cell, a line in the Corvane table |
| NP group (radio) time | 2 | h | Rev C setting. Loup Bend's written promise is two hours |
| NP group voltage | 47 | V | Rev C setting |
| Voice hold-up required | 8 | h | Requirements M2 |
| Battery temperature when an outage starts, worst | 60 | °F | TS-6070 thermostat closes at 60 °F; Norrick holds 70 °F at -20 °F outside |
| Same, Rev B thermostat | 40 | °F | BH-120-40 closes at 40 °F |
| Battery cooling time constant, heater off | 28.6269 | h | Average of the three January tests; see Pilot evidence |
| Voltage limits and wire |   |   |   |
| Router shuts down below | 44 | V | Halden |
| Radio minimum | 42.5 | V | Openfield, at the radio |
| OLT minimum | 40 | V | Tessaline |
| RTU minimum | 36 | V | Halden |
| 16 AWG copper | 4.99 | ohm/1000 ft | NEC Chapter 9 Table 8, stranded, 75 °C |
| 14 AWG copper | 3.14 | ohm/1000 ft | Same |
| 10 AWG copper | 1.24 | ohm/1000 ft | Same |
| 6 AWG copper | 0.491 | ohm/1000 ft | Same |
| 2 AWG copper | 0.194 | ohm/1000 ft | Same |

… (6 more rows in the original file)

**Sheet: Battery**

| Battery runtime |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cabinet stays on one string of four CV12-110FT blocks. Half-hour working is on the next sheet. |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |
| Case | A. Winter, worst | B. Winter, battery held at 60 °F | C. Summer | D. As A, radios 4 h | E. As C, radios 4 h | F. As A, Rev B thermostat | G. As A, radios never cut | H. New battery, as A | I. New battery, as A, radios 4 h |   |
| Battery capacity left | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 1 | 1 |   |
| Battery temperature at the start, °F | 60 | 60 | 77 | 60 | 77 | 40 | 60 | 60 | 60 |   |
| Cools toward -20 °F outside (1 = yes) | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 |   |
| Voice load: both OLTs, router, RTU, fans, W | 325 | 325 | 380 | 325 | 380 | 325 | 325 | 325 | 325 |   |
| Radio load, W | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 240 |   |
| Radios stay on for, h | 2 | 2 | 2 | 4 | 4 | 2 | 99 | 2 | 4 |   |
| VOICE RUNS FOR, h | 7.9929 | 8.8025 | 8.4683 | 6.1523 | 6.7541 | 6.39 | 5.0806 | 10.7129 | 9.0498 |   |
| Eight hours? | AT THE LIMIT | OK | OK | FAIL | FAIL | FAIL | FAIL | OK | OK |   |
| Share of battery used at 8 h | 1.0008 | 0.9258 | 0.954 | 1.201 | 1.1224 | 1.2113 | 1.6336 | 0.7627 | 0.9097 |   |
| Reading this: Rev C holds voice for eight hours at the end of battery life, with the radios on for the first two. Summer and a steady 60 °F have some room. A battery at the end of its life, caught at its coldest, in an outage at -20 °F with both OLTs running, lands on eight hours with nothing … |   |   |   |   |   |   |   |   |   |   |
| Corvane CV12-110FT, watts per cell, new, 77 °F |   |   |   |   |   |   |   |   |   |   |
| End volts per cell | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 20 |
| 1.75 | 133 | 80.6 | 58.7 | 46.4 | 38.6 | 33.2 | 26.2 | 21.8 | 18.6 | 11.9 |
| 1.8 | 125 | 76.6 | 56.1 | 44.6 | 37.3 | 32.2 | 25.5 | 21.2 | 18.2 | 11.6 |
| 1.85 | 111.7 | 69.4 | 51.4 | 41.3 | 34.7 | 30.1 | 24 | 20.1 | 17.2 | 11.1 |
| 1.9 | 93.1 | 58.9 | 44.6 | 36.5 | 30.9 | 27.1 | 21.9 | 18.4 | 15.8 | 10.3 |
| IN USE, at the P group setting | 111.7 | 69.4 | 51.4 | 41.3 | 34.7 | 30.1 | 24 | 20.1 | 17.2 | 11.1 |
| Battery temperature, °F | 14 | 32 | 40 | 50 | 60 | 68 | 77 | 104 |   |   |
| Capacity against 77 °F | 0.58 | 0.72 | 0.77 | 0.84 | 0.9 | 0.95 | 1 | 1.04 |   |   |
| Summer is figured at 77 °F, taking no credit for a warmer battery. |   |   |   |   |   |   |   |   |   |   |
| Other ways to get more battery |   |   |   |   |   |   |   |   |   |   |
| Option | Rack space | Weight, lb | Over or under 600 lb | Cost, \$ | Verdict |   |   |   |   |   |
| Second 110 Ah string (ECR-031) | 7 RU, none free | 292 | 283.16 | 1072 | Does not fit, too heavy, too dear |   |   |   |   |   |
| 150 Ah blocks (ECR-032) | 19.7 in wide, 17.75 in clear | 124 | 115.16 | 382 | Does not fit between the rails, too heavy |   |   |   |   |   |
| Lithium module (ECR-033) | Saves 4 RU | -197 | -205.84 | 1440 | 22 weeks; charger cannot talk to it until firmware 4.2 |   |   |   |   |   |
| One string, better used (Rev C) | No change | 0 | -8.84 | 106 | This design |   |   |   |   |   |

**Sheet: Battery working**

| Battery working, half-hour steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: load per cell / (battery age x temperature) = load on a new 77 °F battery; the data sheet gives the hours at that load; half an hour over those hours is the share used. Empty when shares add to 100%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Winter, worst |   |   |   |   |   | B. Winter, battery held at 60 °F |   |   |   |   |   | C. Summer |   |   |
| End of step, h | °F | Load, W | W/cell on new 77 °F | Hours at that load | Share used | Running total | °F | Load, W | W/cell on new 77 °F | Hours at that load | Share used | Running total | °F | Load, W | W/cell on new 77 °F |
| 0 |   |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |
| 0.5 | 59.3044 | 565 | 32.8491 | 5.364 | 0.0932 | 0.0932 | 60 | 565 | 32.6968 | 5.3961 | 0.0927 | 0.0927 | 77 | 620 | 32.2917 |
| 1 | 57.9313 | 565 | 33.154 | 5.3009 | 0.0943 | 0.1875 | 60 | 565 | 32.6968 | 5.3961 | 0.0927 | 0.1853 | 77 | 620 | 32.2917 |
| 1.5 | 56.582 | 565 | 33.4592 | 5.2389 | 0.0954 | 0.283 | 60 | 565 | 32.6968 | 5.3961 | 0.0927 | 0.278 | 77 | 620 | 32.2917 |
| 2 | 55.256 | 565 | 33.7646 | 5.1783 | 0.0966 | 0.3795 | 60 | 565 | 32.6968 | 5.3961 | 0.0927 | 0.3706 | 77 | 620 | 32.2917 |
| 2.5 | 53.953 | 325 | 19.5979 | 10.3004 | 0.0485 | 0.4281 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.4169 | 77 | 380 | 19.7917 |
| 3 | 52.6725 | 325 | 19.7738 | 10.1933 | 0.0491 | 0.4771 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.4632 | 77 | 380 | 19.7917 |
| 3.5 | 51.4142 | 325 | 19.9498 | 10.0882 | 0.0496 | 0.5267 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.5094 | 77 | 380 | 19.7917 |
| 4 | 50.1777 | 325 | 20.1257 | 9.9839 | 0.0501 | 0.5768 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.5557 | 77 | 380 | 19.7917 |
| 4.5 | 48.9626 | 325 | 20.327 | 9.8597 | 0.0507 | 0.6275 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.6019 | 77 | 380 | 19.7917 |
| 5 | 47.7686 | 325 | 20.5331 | 9.7353 | 0.0514 | 0.6788 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.6482 | 77 | 380 | 19.7917 |
| 5.5 | 46.5952 | 325 | 20.7397 | 9.6134 | 0.052 | 0.7309 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.6945 | 77 | 380 | 19.7917 |
| 6 | 45.4422 | 325 | 20.9469 | 9.4939 | 0.0527 | 0.7835 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.7407 | 77 | 380 | 19.7917 |
| 6.5 | 44.3091 | 325 | 21.1545 | 9.3768 | 0.0533 | 0.8368 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.787 | 77 | 380 | 19.7917 |
| 7 | 43.1956 | 325 | 21.3626 | 9.262 | 0.054 | 0.8908 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.8332 | 77 | 380 | 19.7917 |
| 7.5 | 42.1014 | 325 | 21.5711 | 9.1495 | 0.0546 | 0.9455 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.8795 | 77 | 380 | 19.7917 |
| 8 | 41.0261 | 325 | 21.78 | 9.0392 | 0.0553 | 1.0008 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.9258 | 77 | 380 | 19.7917 |
| 8.5 | 39.9695 | 325 | 21.9887 | 8.9314 | 0.056 | 1.0568 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 0.972 | 77 | 380 | 19.7917 |
| 9 | 38.9312 | 325 | 22.1756 | 8.8368 | 0.0566 | 1.1134 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.0183 | 77 | 380 | 19.7917 |
| 9.5 | 37.9108 | 325 | 22.3624 | 8.744 | 0.0572 | 1.1705 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.0645 | 77 | 380 | 19.7917 |
| 10 | 36.9081 | 325 | 22.5491 | 8.653 | 0.0578 | 1.2283 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.1108 | 77 | 380 | 19.7917 |
| 10.5 | 35.9228 | 325 | 22.7356 | 8.5638 | 0.0584 | 1.2867 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.1571 | 77 | 380 | 19.7917 |
| 11 | 34.9545 | 325 | 22.922 | 8.4763 | 0.059 | 1.3457 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.2033 | 77 | 380 | 19.7917 |
| 11.5 | 34.003 | 325 | 23.1081 | 8.3905 | 0.0596 | 1.4053 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.2496 | 77 | 380 | 19.7917 |
| 12 | 33.068 | 325 | 23.2939 | 8.3063 | 0.0602 | 1.4655 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.2958 | 77 | 380 | 19.7917 |
| 12.5 | 32.1491 | 325 | 23.4794 | 8.2238 | 0.0608 | 1.5263 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.3421 | 77 | 380 | 19.7917 |
| 13 | 31.2462 | 325 | 23.7028 | 8.1264 | 0.0615 | 1.5878 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.3884 | 77 | 380 | 19.7917 |
| 13.5 | 30.3589 | 325 | 23.9341 | 8.0277 | 0.0623 | 1.6501 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.4346 | 77 | 380 | 19.7917 |
| 14 | 29.487 | 325 | 24.1659 | 7.9303 | 0.063 | 1.7131 | 60 | 325 | 18.8079 | 10.8085 | 0.0463 | 1.4809 | 77 | 380 | 19.7917 |

… (more columns in the original file)

**Sheet: Rectifier**

| Rectifier with one module out |   |   |   |   |   |
|---|---|---|---|---|---|
| M3: the rest must carry the maximum load and put the charge back inside 24 hours. |   |   |   |   |   |
|   | Rev B: 2 modules, 120 V | 3 modules, 120 V | 2 modules, 240 V | REV C: 3 modules, 240 V | Rev C, module air at its 70 °C limit |
| Modules fitted | 2 | 3 | 2 | 3 | 3 |
| Modules left with one out | 1 | 2 | 1 | 2 | 2 |
| Output each, W | 400 | 400 | 800 | 800 | 800 |
| Air into the module at 115 °F, °C | 64.3474 | 64.3474 | 64.3474 | 64.3474 | 70 |
| Output left after heat | 0.8131 | 0.8131 | 0.8131 | 0.8131 | 0.7 |
| Capacity with one out, W | 325.221 | 650.441 | 650.441 | 1300.88 | 1120 |
| Maximum load: 2 OLTs, router, RTU, fans, 3 radios, W | 815 | 815 | 815 | 815 | 815 |
| Left over for charging, W | -489.779 | -164.559 | -164.559 | 485.882 | 305 |
| Charging current (10 A limit), A | 0 | 0 | 0 | 8.9978 | 5.6481 |
| Charge to put back: full 110 Ah x 1.15, Ah | 126.5 | 126.5 | 126.5 | 126.5 | 126.5 |
| Hours to recharge | never | never | never | 14.059 | 22.3967 |
| Meets M3? | FAIL, cannot carry load | FAIL, cannot carry load | FAIL, cannot carry load | OK | OK |
| The same module gives 800 W on 240 V and only 400 W on 120 V. Both changes are needed: three modules on 120 V and two modules on 240 V each fall short with one out. The full 110 Ah is more than an outage can take out of an aging battery, so the recharge time is on the safe side. A nearly full … |   |   |   |   |   |
| Cross-check against P-05, August 11 to 14 |   |   |   |   |   |
| One module at 120 V, W | 400 |   |   |   |   |
| Measured load with the battery discharging, W | 419.4 |   |   |   |   |
| Did one module carry it? | No, short |   |   |   |   |

**Sheet: Heat**

| Heat at maximum load, 115 °F outside, full sun |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| M1: air going into the OLTs must stay at or below 65 °C. Return-air rise = heat inside / heat exchanger W per °C. |   |   |   |   |   |   |
|   | Rev B order, HX50 | Rev C, on float | Rev C, recharging | Rev C in dark green, recharging | Rev B order, HX75 | Rev C, typical hot afternoon |
| Both OLTs, W | 330 | 330 | 330 | 330 | 330 | 240 |
| Router and RTU, W | 100 | 100 | 100 | 100 | 100 | 70 |
| Heat exchanger fans, W | 70 | 70 | 70 | 70 | 130 | 70 |
| Sun, W | 240 | 240 | 240 | 480 | 240 | 240 |
| Radios (outside, but the rectifier feeds them), W | 315 | 315 | 315 | 315 | 315 | 240 |
| Battery charging, W | 540 | 0 | 540 | 540 | 540 | 0 |
| Rectifier output, W | 1355 | 815 | 1355 | 1355 | 1415 | 620 |
| Rectifier losses, W | 71.3158 | 42.8947 | 71.3158 | 71.3158 | 74.4737 | 32.6316 |
| HEAT INSIDE, W | 811.316 | 782.895 | 811.316 | 1051.32 | 874.474 | 652.632 |
| Heat exchanger, W per °C | 50 | 50 | 50 | 50 | 75 | 50 |
| Return air above outside, °C | 16.2263 | 15.6579 | 16.2263 | 21.0263 | 11.6596 | 13.0526 |
| Outside, °C | 46.1111 | 46.1111 | 46.1111 | 46.1111 | 46.1111 | 46.1111 |
| OLT inlet above return air, °C (measured) | 8.75 | 2.01 | 2.01 | 2.01 | 8.75 | 2.01 |
| AIR INTO THE OLT, °C | 71.0874 | 63.779 | 64.3474 | 69.1474 | 66.5208 | 61.1737 |
| Same, °F | 159.957 | 146.802 | 147.825 | 156.465 | 151.737 | 142.113 |
| Margin to 65 °C, °C | -6.0874 | 1.221 | 0.6526 | -4.1474 | -1.5208 | 3.8263 |
| Meets M1? | FAIL | OK | OK | FAIL | FAIL | OK |
| The order in the rack does more than the bigger heat exchanger. HX75 with the Rev B order still fails. Router (65 °C), RTU (70 °C) and rectifier modules (70 °C) are on or below the same air, so the OLT limit is the one that governs. Radios are outside and rated to 55 °C; 115 °F is 46 °C. |   |   |   |   |   |   |
| How much can we lean on this? |   |   |   |   |   |   |
| Question | Answer | Unit | What it means |   |   |   |
| Most sun the cabinet can take, recharging | 272.629 | W | Tan takes in 240 W. Dark green takes in roughly twice what light tan does (assumed), far past this |   |   |   |
| Heat left for customer gear in the spare space | 32.6287 | W | Very little. Customer gear should be passive or under this until the first cabinet is tested |   |   |   |
| Inlet rise over return air we can allow, recharging | 2.6626 | °C | P-04 measured 2.0 average and 2.7 in its worst hour, at about 420 W. Rev C can run well above that, and the figure may grow with load. This is the thing to prove |   |   |   |
| Outside temperature where the OLT warning starts, Rev B | 96.4542 | °F | One OLT, two radios, typical load, full sun. Matches what the pilots did in August |   |   |   |
| Same, Rev C with both OLTs | 103.887 | °F | The OLT warns at 55 °C (131 °F) and that cannot be changed. Warnings become rare. They do not disappear |   |   |   |
| Same, Rev C with one OLT | 108.435 | °F |   |   |   |   |

**Sheet: Weight**

| Weight on the pole bracket |   |   |   |   |
|---|---|---|---|---|
| M4: 600 lb limit, counting both OLTs and 25 lb of customer gear. |   |   |   |   |
| Part | Description | Qty | Unit, lb | Total, lb |
| PRT24-ENC-B | Enclosure, aluminum, outdoor, 24 RU, 19 in rails, lined battery bay, light tan powder coat | 1 | 128 | 128 |
| KT-HX50-48 | Heat exchanger, door mount, 50 W/°C, -48 V fans | 1 | 29 | 29 |
| VS-2400 | Rectifier and distribution shelf, 3 module slots, 12 load positions | 1 | 18.5 | 18.5 |
| VM-R800 | Rectifier module, 800 W | 2 | 4.4 | 8.8 |
| CV12-110FT | Battery block, 12 V 110 Ah AGM, front terminal | 4 | 73 | 292 |
| BH-120-40 | Battery pad heater, 120 VAC 120 W, with 40/50 °F snap thermostat | 1 | 2.2 | 2.2 |
| HRD-R210 | Edge router, hardened | 1 | 9.3 | 9.3 |
| RTU-8E | Alarm and telemetry unit (RTU) | 1 | 2.8 | 2.8 |
| FSP-4-32 | Fiber splice/splitter panel, SC/APC front, 4 RU | 1 | 10.5 | 10.5 |
| JM-1U | Jumper manager, 1 RU | 1 | 1.2 | 1.2 |
| J-APC-APC-1 | Jumper, SC/APC to SC/APC, 2.0 mm simplex, 1 m (PON ports, OLT 1) | 8 | 0.05 | 0.4 |
| ACLC-6 | AC load center, 120/240 V 6-space, with main, SPD and L14-30 generator inlet | 1 | 13.6 | 13.6 |
| QB-120 | Breaker, 1-pole 20 A, rectifier shelf feed (120 V) | 1 | 0.3 | 0.3 |
| GFCI-15 | Receptacle, GFCI 15 A, with box | 1 | 0.7 | 0.7 |
| GND-K1 | Ground bar, studs and one-hole ring lug kit | 1 | 3.4 | 3.4 |
| HRN-B | DC wire, lugs, loom, labels (made up in place) | 1 | 8.1 | 8.1 |
| HDW-B | Rack hardware, blanks, cage nuts, gland plate | 1 | 3.8 | 3.8 |
| TX-8R | OLT 1, 8-port PON, hardened (customer furnished, installed by us) | 1 | 12.1 | 12.1 |
|   | Rev B as shipped with OLT 1 |   |   | 544.7 |
| Rev C change | Third rectifier module (VM-R800) |   |   | 4.4 |
| Rev C change | Non-priority kit (VS-NPK). Radios to NP on a 2 h timer, fans to P |   |   | 0.9 |
| Rev C change | Rectifier feed from 120 V to 240 V (AC-240K) |   |   | 0.3 |
| Rev C change | Eight OLT 1 jumpers: SC/UPC to SC/APC, 2 m (J-UPC-APC-2) |   |   | 0.08 |
| Rev C change | Two-hole long-barrel lugs (GND-K2), stud pairs on the pads |   |   | 0.5 |
| Rev C change | Pre-wire for a second OLT |   |   | 0.8 |
| Rev C change | Third radio feed |   |   | 0.6 |
| Rev C change | Door stay |   |   | 0.9 |
| Rev C change | Tool-free cover on the outside of the heat exchanger |   |   | 0.4 |
|   | Rev C as shipped with OLT 1 |   |   | 553.58 |
| TX-8R | OLT 2 (customer) | 1 | 12.1 | 12.1 |
|   | OLT 2 jumpers (customer) | 8 | 0.06 | 0.48 |
|   | Customer gear in the spare space | 1 | 25 | 25 |
|   | ON THE BRACKET, fully loaded |   | 591.16 | 591.16 |
|   | Under the limit by |   | 8.84 | OK |
| What the heavier requests would do |   |   |   |   |
| Request |   |   | On bracket, lb | Result |
| ECR-031 | Add a second battery string |   | 883.16 | FAIL |
| ECR-032 | Go to 150 Ah blocks |   | 715.16 | FAIL |
| ECR-034 | Bigger heat exchanger |   | 604.16 | FAIL |
| ECR-042 | Slide-out battery tray |   | 610.16 | FAIL |
| The outdoor radio cable is on the pole. The total leaves out the bracket itself. Catalog weights: weigh the first cabinet. |   |   |   |   |

**Sheet: Cost**

| Cost against Rev B |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| M7: no more than \$540 a cabinet recurring and \$2,500 one-time. |   |   |   |   |   |   |   |   |
| Ref | Item | Qty per cabinet | Parts, \$ | Labor, h | Total, \$ | Lot of 24, units | Lead time, weeks | In by January 11 if ordered Nov 20 |
| N4 | Third rectifier module (VM-R800) | 1 | 212 | 0.1 | 217 | 24 | 3 | 2026-12-11 |
| N6 | Non-priority kit (VS-NPK). Radios to NP on a 2 h timer, fans to P | 1 | 82 | 0.3 | 97 | 24 | 4 | 2026-12-18 |
| N3 | Rectifier feed from 120 V to 240 V (AC-240K) | 1 | 17 | 0.2 | 27 | 24 | 1 | 2026-11-27 |
| N7 | 60/70 °F thermostat (TS-6070) | 1 | 9 | 0 | 9 | 24 | 2 | 2026-12-04 |
| N8 | Eight OLT 1 jumpers: SC/UPC to SC/APC, 2 m (J-UPC-APC-2) | 8 | 10 | 0 | 10 | 192 | 1 | 2026-11-27 |
| N11 | Two-hole long-barrel lugs (GND-K2), stud pairs on the pads | 1 | 19 | 0.1 | 24 | 24 | 2 | 2026-12-04 |
| N9 | Take out strap W1 in the rectifier shelf | 1 | 0 | 0.05 | 2.5 | 24 | 0 | 2026-11-20 |
| ECR-036 | Pre-wire for a second OLT | 1 | 36 | 0.5 | 61 | 24 | 2 | 2026-12-04 |
| ECR-037 | Third radio feed | 1 | 29 | 0.4 | 49 | 24 | 3 | 2026-12-11 |
| ECR-043 | Door stay | 1 | 24 | 0.1 | 29 | 24 | 2 | 2026-12-04 |
| ECR-046 | Pre-terminated DC harness | 1 | 66 | -2.1 | -39 | 24 | 4 | 2026-12-18 |
| ECR-049 | Tool-free cover on the outside of the heat exchanger | 1 | 14 | 0.1 | 19 | 24 | 3 | 2026-12-11 |
| ECR-050 | Move ground bar and GFCI to the left side wall | 1 | 7 | 0.1 | 12 | 24 | 1 | 2026-11-27 |
| ECR-051 | Laminated feed chart inside the door | 1 | 6 | 0.1 | 11 | 24 | 1 | 2026-11-27 |
|   | RECURRING, PER CABINET |   | 531 | -0.05 | 528.5 |   |   |   |
|   | Limit |   |   |   | 540 | OK |   |   |
|   | Left over |   |   |   | 11.5 |   |   |   |
| ECR-046 | ONE-TIME, harness form board |   |   |   | 1150 | OK |   |   |
|   | If the door light (ECR-044) were added |   |   |   | 565.5 | FAIL |   |   |
|   | Rev B cabinet, parts and labor |   | 7149.8 | 14.5 | 7874.8 |   |   |   |
|   | Rev C cabinet, parts and labor |   | 7680.8 | 14.45 | 8403.3 |   |   |   |
|   | Rev B parts, from the released BOM | Qty | Extended, \$ |   |   |   |   |   |
| PRT24-ENC-B | Enclosure, aluminum, outdoor, 24 RU, 19 in rails, lined battery bay, light tan powder coat | 1 | 1985 |   |   |   |   |   |
| KT-HX50-48 | Heat exchanger, door mount, 50 W/°C, -48 V fans | 1 | 742 |   |   |   |   |   |
| VS-2400 | Rectifier and distribution shelf, 3 module slots, 12 load positions | 1 | 688 |   |   |   |   |   |
| VM-R800 | Rectifier module, 800 W | 2 | 424 |   |   |   |   |   |
| CV12-110FT | Battery block, 12 V 110 Ah AGM, front terminal | 4 | 984 |   |   |   |   |   |
| BH-120-40 | Battery pad heater, 120 VAC 120 W, with 40/50 °F snap thermostat | 1 | 62 |   |   |   |   |   |
| HRD-R210 | Edge router, hardened | 1 | 1140 |   |   |   |   |   |
| RTU-8E | Alarm and telemetry unit (RTU) | 1 | 318 |   |   |   |   |   |
| FSP-4-32 | Fiber splice/splitter panel, SC/APC front, 4 RU | 1 | 284 |   |   |   |   |   |
| JM-1U | Jumper manager, 1 RU | 1 | 22 |   |   |   |   |   |
| J-APC-APC-1 | Jumper, SC/APC to SC/APC, 2.0 mm simplex, 1 m (PON ports, OLT 1) | 8 | 40.8 |   |   |   |   |   |
| ACLC-6 | AC load center, 120/240 V 6-space, with main, SPD and L14-30 generator inlet | 1 | 236 |   |   |   |   |   |
| QB-120 | Breaker, 1-pole 20 A, rectifier shelf feed (120 V) | 1 | 9 |   |   |   |   |   |
| GFCI-15 | Receptacle, GFCI 15 A, with box | 1 | 27 |   |   |   |   |   |
| GND-K1 | Ground bar, studs and one-hole ring lug kit | 1 | 38 |   |   |   |   |   |
| HRN-B | DC wire, lugs, loom, labels (made up in place) | 1 | 96 |   |   |   |   |   |
| HDW-B | Rack hardware, blanks, cage nuts, gland plate | 1 | 54 |   |   |   |   |   |
| TX-8R | OLT 1, 8-port PON, hardened (customer furnished, installed by us) | 1 | 0 |   |   |   |   |   |
|   | Whole lot: 24 cabinets recurring plus one-time |   |   |   | 13834 |   |   |   |
| Quantity is the new total for the part; jumpers are priced as the change from the green-ended ones they replace. N1, N2, N5, N10 and N12 cost nothing. Prices are Albert's, good through December 31. The enclosure, battery and other unchanged parts still need ordering on the 20th; their lead times … |   |   |   |   |   |   |   |   |

**Sheet: Requests**

| All 21 change requests, plus what nobody asked for |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Costs and weights are Albert's, as change from Rev B. |   |   |   |   |   |   |   |   |   |   |
| No. | From | Request | Parts, \$ | Labor, h | Total, \$ | Weight, lb | Rack, RU | One-time, \$ | Decision | Reason |
| ECR-031 | Reggie Daniels | Add a second battery string | 1032 | 0.8 | 1072 | 292 | 7 | 0 | No | Needs 7 RU and 292 lb. The rack is full and the bracket would carry over 880 lb. It also costs twice the whole budget. The January tests stopped at 47.0 V because of a setting, not an empty battery. See N5, N6, N7. |
| ECR-032 | George Foster | Go to 150 Ah blocks | 372 | 0.2 | 382 | 124 | 0 | 0 | No | Four blocks are 19.7 in wide and the rails are 17.75 in apart. They are also 124 lb heavier, which puts the bracket over 700 lb. |
| ECR-033 | Albert Brooks | Replace lead-acid with one lithium (LFP) module | 1465 | -0.5 | 1440 | -197 | -4 | 0 | Not now | Right direction: saves 197 lb and 4 RU. But 22 weeks misses January 11, the charger has no lithium data link until firmware 4.2 (third quarter 2027), and it is \$1,440 a cabinet. Look again for the next lot. |
| ECR-034 | Reggie Daniels | Bigger heat exchanger | 655 | 0.5 | 680 | 13 | 0 | 4800 | No | \$680 a cabinet and \$4,800 for the cutout, both over the limits, and it puts the bracket over 600 lb. It also would not fix the problem: with the Rev B order the OLTs still go over 65 °C. The heat comes from the rectifier exhaust. See N1. |
| ECR-035 | Astrid Patterson | 1 RU air baffle above the rectifier shelf | 38 | 0.2 | 48 | 1.8 | 1 | 0 | No | Needs a rack space we do not have and has not been tried. Moving the shelf above the OLTs does the same job for nothing, and P-04 ran that way all summer. |
| ECR-036 | Elizabeth Hernandez (Loup Bend) | Pre-wire for a second OLT | 36 | 0.5 | 61 | 0.8 | 0 | 0 | Yes | Required by M6. Space at U15-U16, feeds P5 and P6, ground lead. Loup Bend brings the OLT and SC/UPC to SC/APC 2 m jumpers. See the open point on panel feeder ports. |
| ECR-037 | Elizabeth Hernandez (Loup Bend) | Third radio feed | 29 | 0.4 | 49 | 0.6 | 0 | 0 | Yes | Three sectors on every Loup Bend pole. Built into all 24 so there is one cabinet to stock. On NP3 at 10 A. |
| ECR-038 | George Foster | Heavier radio cable, 14 to 10 AWG | 112 | 0 | 112 | 0 | 0 | 0 | No | At the lowest voltage the radios will see, 14 AWG still delivers about 45 V and they need 42.5. Good to about 290 ft. The radio breakers do need to change, see N10. |
| ECR-039 | Reggie Daniels | Heavier battery cable, 6 to 2 AWG | 41 | 0.2 | 51 | 2.4 | 0 | 0 | No | The cable loses about a tenth of a volt at full load. 2 AWG would buy a few minutes at most. |
| ECR-040 | Elizabeth Hernandez (Loup Bend) | Paint it dark green | 0 | 0 | 0 | 0 | 0 | 0 | No | Dark green soaks up about twice the sun of light tan. At full load on a 115 °F day the OLTs would go past 65 °C. The tan finish leaves room for only about 30 W more sun. Stay with RAL 1001. |
| ECR-041 | George Foster | Change battery brand | 96 | 0 | 96 | 2 | 0 | 0 | No | The blocks are fine. One rectifier module on 120 V gives 400 W and the site needed about 420, so the battery made up the rest. The same battery matched P-01 in January. N3 and N4 fix it. |
| ECR-042 | Reggie Daniels | Slide-out battery tray | 134 | 0.3 | 149 | 19 | 1 | 0 | No | 1 RU and 19 lb, and we have neither: the bracket would be over 600 lb. The blocks stay a two-person lift. Put that on the door chart. |
| ECR-043 | Reggie Daniels | Door stay | 24 | 0.1 | 29 | 0.9 | 0 | 0 | Yes | Safety. A man was hit at P-02. |
| ECR-044 | George Foster | LED light inside the door | 27 | 0.2 | 37 | 0.6 | 0 | 0 | Not now | Useful, but \$37 takes us over the \$540 limit. Position NP4 is kept free so it can be added later. A headlamp does the job meanwhile. First thing to add if the limit moves. |
| ECR-045 | Thomas Weaver | Stop masking the ground studs before paint | -6 | -0.6 | -36 | 0 | 0 | 0 | No | P-02 read 0.9 ohm across a painted pad and under 5 milliohms once scraped. Star washers through powder coat are not a bond we can count on outdoors. M8. |
| ECR-046 | Thomas Weaver | Pre-terminated DC harness | 66 | -2.1 | -39 | 0 | 0 | 1150 | Yes | Takes 2.1 h out, ends crimping inside the bay (4 of 18 lugs redone on unit 7), and saves \$39 a cabinet. The form board pays back at about 30 cabinets, so not inside this lot, but without the harness Rev C would be over the \$540. Use the lengths on DC feeds after the string check. |
| ECR-047 | Albert Brooks | Second source for PON jumpers | -14 | 0 | -14 | 0 | 0 | 0 | No | It is a cheaper copy of the wrong jumper. SC/APC on both ends is what cost us 2 to 5 dB at the pilots. Danner is welcome to quote the right one, SC/UPC to SC/APC, 2 m. |
| ECR-048 | Albert Brooks | Delete the battery heater | -71 | -0.3 | -86 | -2.2 | 0 | 0 | No | The bay stayed at 40 because the heater held it there. With it off in the January tests the batteries fell to about 35 °F. We need more heat, not less. See N7. |
| ECR-049 | George Foster | Tool-free cover on the outside of the heat exchanger | 14 | 0.1 | 19 | 0.4 | 0 | 0 | Yes | P-03 ran about 5 °C hotter with a plugged core. Cleaning it has to be a five-minute job for one person. |
| ECR-050 | Thomas Weaver | Move ground bar and GFCI to the left side wall | 7 | 0.1 | 12 | 0 | 0 | 0 | Yes | Saves pulling four 73 lb blocks to reset a GFCI (1 h 20 min at P-03). Holes move free before Friday. |
| ECR-051 | Thomas Weaver | Laminated feed chart inside the door | 6 | 0.1 | 11 | 0 | 0 | 0 | Yes | Which breaker feeds what, readable at night. Add the two-person battery lift and the generator note. |
|   |   | Count: Yes | 7 |   | No | 12 |   | Not now | 2 |   |
| Nobody asked for these |   |   |   |   |   |   |   |   |   |   |
| No. | Where | Change | Parts, \$ | Labor, h | Total, \$ | Weight, lb | Rack, RU | One-time, \$ | Decision | Reason |
| N1 | Rack | Rectifier shelf to U17-U19, both OLTs below it | 0 | 0 | 0 | 0 | 0 | 0 | Do it | The shelf blows its exhaust out of the top. At five pilots that went into the OLT and warmed its air by about 9 °C. At P-04, with the shelf on top, 2 °C, and no warnings in the August log, in full sun. Free if Valmark knows by Friday; nothing about the rails themselves changes. |
| N2 | Rails | Rail face from 5.00 to 6.00 in | 0 | 0 | 0 | 0 | 0 | 0 | Do it | The door was pinching the OLT jumpers. 6.00 is the only setting that clears the jumpers in front and the router plugs behind. |
| N3 | AC | Rectifier feed from 120 V to 240 V (AC-240K) | 17 | 0.2 | 27 | 0.3 | 0 | 0 | Do it | The same modules give 800 W on 240 V and 400 W on 120 V. |
| N4 | Rectifier | Third rectifier module (VM-R800) | 212 | 0.1 | 217 | 4.4 | 0 | 0 | Do it | With one module out, the other two carry everything and recharge the battery. Two modules are not enough even on 240 V. |
| N5 | Setting | P group disconnect from 47.0 to 44.4 V | 0 | 0 | 0 | 0 | 0 | 0 | Do it | The factory setting leaves a good part of the battery unused. At 44.4 V the router still has 0.3 V in hand. |
| N6 | Battery | Non-priority kit (VS-NPK). Radios to NP on a 2 h timer, fans to P | 82 | 0.3 | 97 | 0.9 | 0 | 0 | Do it | Radios use 240 W. Dropping them at two hours is what leaves enough for eight hours of voice. The fans were on the group that is never cut, and belong with the equipment they cool. |
| N7 | Heater | 60/70 °F thermostat (TS-6070) | 9 | 0 | 9 | 0 | 0 | 0 | Do it | A 40 °F battery gives 77% of its rating, a 60 °F battery 90%. Without this, worst-case winter runtime is under 6.5 h. |
| N8 | Fiber | Eight OLT 1 jumpers: SC/UPC to SC/APC, 2 m (J-UPC-APC-2) | 10 | 0 | 10 | 0.08 | 0 | 0 | Do it | Right polish at each end, blue end in the OLT, green end in the panel. 1 m no longer reaches from U13. |
| N9 | Ground | Take out strap W1 in the rectifier shelf | 0 | 0.05 | 2.5 | 0 | 0 | 0 | Do it | Stops return current on the frame ground. 1.6 A on unit 7. One bond between RTN and ground, at the bar. Labor is my estimate, 3 minutes. |
| N10 | DC | Radio breakers from 20 A to 10 A | 0 | 0 | 0 | 0 | 0 | 0 | Do it | 14 AWG may not be fused above 15 A (NEC 240.4(D)). Radios draw under 3 A. Same price. |
| N11 | Ground | Two-hole long-barrel lugs (GND-K2), stud pairs on the pads | 19 | 0.1 | 24 | 0.5 | 0 | 0 | Do it | Normal central office practice, M8. One-hole rings turn and loosen. |
| N12 | Enclosure | Rail hole check at Valmark before shipment | 0 | 0 | 0 | 0 | 0 | 0 | Do it | P-04 had stripped holes at U13 and U14. The heaviest rack unit now hangs at U17 to U19. |

… (3 more sheets in the original file: Pilot evidence, Assumptions, First cabinet tests)

## PRT24\_RevC\_memo.docx

[Open the file](output/PRT24_RevC_memo.docx) · Word document, 40 KB

**To:** Charlotte McCoy, Debra Meyer **Date:** November 19, 2026  
**With this:** PRT24_RevC_design.xlsx, drawing PRT24-GA-C

**My advice is to sign the freeze, with the rails set at 6.00 inches and the light tan finish kept.** Rev C costs **\$528.50 more a cabinet** than Rev B, against a limit of \$540, plus **\$1,150 one time**. That is \$13,834 for the 24. On paper it meets every must in the requirements. Two of them are close enough that I would not close up the second cabinet until the first one has proved them: summer heat at full load, and eight hours of battery in the worst of winter.

#### What we should change

Most of the trouble at the pilots came from how the parts were arranged and set, not from parts that were too small. The big fixes are cheap.

- **Put the rectifier above the OLTs. Free.** The rectifier blows its heat out of the top, and on our print the OLT sits right there. Five pilots built that way heated the OLT's air by about 9 °C. P-04, built the other way round because of stripped rail holes, added 2 °C. It sits in full sun and had no trouble calls all summer.

- **Move the rails back one inch, to 6.00. Free until Friday.** The door has been pinching the fiber jumpers. This is the only setting that clears the jumpers in front and the router plugs behind.

- **Run the rectifier on 240 volts and add a third module. \$244.** The same module gives twice the power on 240. With one dead, the other two will carry everything and recharge the battery. That was the problem at P-05 in August. The batteries there are fine.

- **Use the battery we already have. \$106.** The January tests stopped at seven hours because the controller was set to quit early. We lower that setting to 44.4 volts, keep the battery at 60 °F instead of 40, and drop the radios after two hours so the rest goes to phone and 911.

- **Correct the fiber jumpers. \$10.** Ours have the wrong connector on the OLT end. That was the weak light the crew fixed with jumpers off the truck. It was not a bad batch.

- **Fix the grounding and breakers. \$26.50.** The rectifier ships with a ground strap that doubles up with ours, so current runs on the frame. Isabella measured 1.6 amps. We remove the strap, fit two-hole lugs, and cut the radio breakers from 20 amps to 10, since the 20s are too big for the wire.

- **Say yes to seven requests. \$142 net.** Second OLT wiring, third radio, door stay, harness built on a board, quick-release cover on the heat exchanger, ground bar and outlet moved to the side wall, and a feed chart on the door. The harness saves 2.1 hours a cabinet. Without it we would be over budget.

#### What to tell Loup Bend

| **Elizabeth asked for**       | **Answer**                                                                                                                                                                                                                                         |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Three radios on every pole    | **Yes**, on all of them.                                                                                                                                                                                                                           |
| A second OLT they slide in    | **Yes.** Space, power and cooling are there. They buy the OLT and eight 2-meter jumpers, SC/UPC to SC/APC. **One question for her:** our fiber panel has eight feeder ports and the first OLT uses them all. Where will the second OLT's eight go? |
| Eight hours for phone and 911 | **Yes**, with both OLTs running, to the end of the battery's life. I would wait for the first-cabinet test before promising it at -20 °F.                                                                                                          |
| Four hours for wireless       | **No. Two hours**, which is what they promised in writing. A new battery could do four, but an old one could not without cutting into phone service.                                                                                               |
| Dark green                    | **No.** Green takes in about twice the sun, and the electronics would go over their limit on the hottest days. Light tan stays.                                                                                                                    |
| Same power at every site      | **Good.** We will use 240 volts from their pedestal. Their generators must be 120/240 volt with the four-wire plug. A 120-volt generator will not run it.                                                                                          |
| Simple for one person         | **Yes, except the batteries.** The blocks are 73 lb at chest height and need two people.                                                                                                                                                           |
| Summer heat warnings          | **Far fewer, not zero.** They started at about 96 °F outside. With both OLTs they should now start at about 104 °F. A warning does not affect service.                                                                                             |

#### What we should leave alone

- **The battery.** A second string (292 lb) or bigger blocks (124 lb) would overload the pole bracket, and neither fits. Lithium is the right next step, but it takes 22 weeks and the charger cannot run it until new firmware, due in the third quarter of 2027. Changing brands fixes nothing.

- **The heat exchanger.** The bigger one is \$680 a cabinet plus \$4,800, is over the weight limit, and would still leave the OLTs too hot in the old arrangement. The air baffle has no space and is no longer needed.

- **Cable sizes.** The radio and battery wires are fine as they are. Heavier ones would cost \$163 for nothing we could use.

- **The battery heater and the masked ground pads.** The battery bay stayed at 40 °F because the heater was working. Paint under a lug gave us a bad door ground at P-02. Both stay. So do the jumpers from Larkspur until Danner quotes the right part.

#### What we give up

- **A battery drawer.** It needs a rack space and 19 lb, and we have neither. Changing batteries stays a two-person job.

- **The door light, for now.** It is \$37 and would put us \$25.50 over the limit. If you will allow that, Charlotte, I would add it. The breaker position is being kept for it.

- **Room to spare.** The rack is full and the bracket is at 591 of 600 lb with everything in. Customer gear in the spare space should be light and give off under about 30 watts until we have the heat test.

- **Shop time.** The harness pays for the added work, so hours stay at about 14.5.

#### What Isabella should prove on the first cabinet

Work starts January 19. Hold the other 23 until the first five pass. Methods are in the workbook.

| **Test**                                                   | **Pass**                                                                                 | **Why it matters**                                                                                                              |
|------------------------------------------------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| 1\. Full load, door shut, with a heater for the sun        | Air into both OLTs no more than 18.9 °C (34 °F) above the room                           | We have only 0.7 °C in hand, and it rests on one pilot at a lighter load. If it fails, the OLTs drop two spaces. No new metal.  |
| 2\. Pull a rectifier module while it is hot                | Two carry 815 W and still charge at 5.3 A or more; radios restart together               | Confirms the 240-volt change.                                                                                                   |
| 3\. Cold night outdoors, heater off                        | In 8 hours the battery loses no more than 24% of the gap between it and the outside air  | An old battery at -20 °F just makes eight hours. If it cools faster than this, we replace batteries sooner, at 85% of capacity. |
| 4\. Eight-hour run, load raised to act like an old battery | Holds above 44.4 V; radios drop at two hours                                             | Proves the new settings.                                                                                                        |
| 5\. Grounds and fit                                        | No current on any chassis lead; door 5 milliohms or less; door shuts clear of 16 jumpers | The extra strap, the painted ground and the pinched jumpers all got past us on Rev B.                                           |

Weigh it too. It should be about 554 lb with the first OLT, and must not be over 562.

#### What I had to assume

- The end of a battery's life is 80% of its rated capacity. That is the usual figure, but the requirements do not give one.

- All 24 cabinets get the third radio feed, so there is one build. Bluestem can leave the breaker off.

- Dark green takes in about twice the sun of light tan. That is a rule of thumb, but even 30 watts more than tan is too much.

- Batteries cool at the rate seen in the January tests, which were run at 9 to 20 °F outside, not -20 °F.

The full list is in the workbook.

#### Before Friday, and just after

- **Debra: ask Bluestem whether all eight sites have 120/240-volt service.** Loup Bend has confirmed theirs. Without it the rectifier change does not work.

- **Astrid: Valmark needs four things from the drawing.** Rails at 6.00, RAL 1001, holes for the moved ground bar and outlet, and paired ground studs. Ask them to check every rail hole.

- **Thomas: string the wire runs on unit 7 before the harness board is laid out.** My lengths are worked from Rev B, not measured. Ordering the harness as late as December 11 still makes January 11.

- **The six pilots** can have the battery setting and the ground strap fixed on the next visit for no parts. The rest is listed in the workbook if you want to offer it.
