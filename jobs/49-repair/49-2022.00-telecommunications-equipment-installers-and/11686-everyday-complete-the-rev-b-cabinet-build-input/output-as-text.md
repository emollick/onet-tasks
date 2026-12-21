# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RFE\_Build\_Input\_Form.xlsx

[Open the file](output/RFE_Build_Input_Form.xlsx) · Excel workbook, 27 KB

**Sheet: Read first**

| RED FORK ENCLOSURE WORKS |   |   |   |
|---|---|---|---|
| Customer Build Input Form |   |   |   |
| Form BIF-7, rev. 03/26. Job RFE-2744, Wayside Communications Cabinet, Rev A to Rev B. |   |   |   |
| 1 | Our drafting room and wire shop work from this form. Please fill in the yellow cells on tabs 1 to 5. Add rows where you need them. |   |   |
| 2 | Tab 2, rack elevation. U1 is the bottom position and U44 the top. Enter the tag on every position an item takes up, or merge the cells. Mark open positions VENT or SPARE. VENT gets a perforated filler and SPARE a solid one. |   |   |
| 3 | Tab 3, DC power. One line per breaker position. Leave unused positions marked SPARE. |   |   |
| 4 | Tab 4, cable schedule. One line for every cable we are to make or install: power, battery, ground, signal and RF. Cables run on site by others stay off the form. |   |   |
| 5 | Tab 4, location columns. Enter the lowest RU of each item. For items that are not on the rails use the reference RU in the table below. |   |   |
| 6 | Tab 4, length. Take the difference between the two RU numbers x 1.75 in, convert to feet, add 3 ft for side runs and dressing, and round up to the next whole foot. Cat6 and fiber patch cords come in 3, 5, 7, 10 and 15 ft only, so take the next stock length up. |   |   |
| 7 | Tab 4, labels. We print both end labels from columns A to G, so enter tags and ports the way you want them to read. |   |   |
| 8 | Tab 5, changes to the cabinet. Give the sheet and zone from the Rev A drawing for each one, and a dimension or rating we can build to. |   |   |
|   | Tag | Off-rail item | Reference RU |
|   | CEP | Coax entry plate, left wall | 37 |
|   | GB | Ground bar, rear | 3 |
|   | LC | AC load center, right wall | 21 |
|   | FAN | Vent fan, roof | 44 |
|   | FDS | Front door switch | 44 |
|   | RDS | Rear door switch | 44 |
|   | TST | High-temp thermostat | 42 |
|   | Option | Choices we stock | Rev A |
|   | Air conditioner, 120 VAC, door mount | 4,000 / 6,000 / 8,000 / 10,000 BTU/h | 4,000 |
|   | Battery shelf, static rating | 250 / 500 lb | 250 lb |
|   | Ground bar, 1/4 x 4 in copper, 2-hole lug positions | 12 / 24 / 36 | 12 |
|   | Rails, EIA 19 in | Square hole with cage nuts / 10-32 tapped / 12-24 tapped | Square hole |
|   | Coax entry plate | Punched to order | 4 ports |
|   | Return to: Gerald Hudson, Design, g.hudson@redforkenclosure.com |   |   |

**Sheet: 1 Project**

| RED FORK ENCLOSURE WORKS |   |
|---|---|
| 1. Project |   |
| Job | RFE-2744 |
| Product | Wayside Communications Cabinet, 44 RU, outdoor |
| Drawing reviewed | RFE-2744 Rev A, sheets 1 to 3, 05/22/26 |
| Customer | Llano &amp; Pacific Railway, Telecommunications |
| Customer standard used | TS-310 Wayside Communications Cabinets, Issue 4, February 2026. You do not need a copy. Everything we need from it is written into tabs 2 to 5. |
| Build quantity | 12 cabinets, all alike (2027 program). Quantities on tabs 2 to 5 are for one cabinet. |
| Input prepared by | David Owens, Dalhart telecom |
| Date | 11/12/26 |
| Customer contact for questions | Lori Ortiz, l.ortiz@llanopacific.com |
| General notes to shop | These apply to every tab |
| Left and right | As seen from the front of the cabinet, unless a line says otherwise. |
| Who furnishes what | Railway: all equipment on the rails except HM and LS, plus the batteries. Red Fork: cabinet, battery shelves, ground bar, coax entry plate with arrestors, cable manager HM, laptop shelf LS, roof fan, fillers, and every cable on tab 4. |
| Batteries | They ship separately to site, two strings of four. Install the shelves, shelf grounds and battery leads. We set the batteries and make the battery-end connections on site. |
| AC wiring | Load center to rectifiers, air conditioner, receptacle and lights is yours, as on Rev A. It is not on tab 4. See tab 5, no. 4 for what changes. |
| Grounding | One wire to one bar position, no doubled lugs and no daisy chains. The DC return meets ground at one point only, cable G14. Do not bond the return to the frame or ground anywhere else, including inside the DC plant. |
| Ground bar positions | 1 to 4: your own bonds (frame, front door, rear door, coax plate).<br>5 to 17: equipment and battery shelf grounds, G01 to G13.<br>18: DC return reference, G14.<br>19: site ground lead, which we install on site.<br>20 to 24: spare. |
| Cable dressing | Power and ground in the left rings, signal in the right rings, as on Rev A. Label every cable at both ends with cable number, from and to. |
| Prices | Tab 5: "Must" goes in the cabinet price. Please price each "Would like" line on its own. |

**Sheet: 2 Rack elevation**

| RED FORK ENCLOSURE WORKS |   |   |   |   |
|---|---|---|---|---|
| 2. Rack elevation, front view |   |   |   |   |
| Top of cabinet at top of page. Heights are inches above the pad. |   |   |   |   |
| RU | Bottom of RU (in) | Tag | Item and model | Notes to shop |
| U44 | 83.25 | DR220 | 220 MHz data radio, Meridell MR-220B | Railway furnishes. 16.5 in deep, 16 lb. Top of rack, under the roof fan. |
| U43 | 81.5 | DR220 |   |   |
| U42 | 79.75 | VENT | Open, vented | Perforated filler. Air space below DR220. |
| U41 | 78 | MW | 11 GHz microwave indoor unit, Altavise AV11-IDU | Railway furnishes. 10.5 in deep, 7 lb. |
| U40 | 76.25 | DUP | Duplexer, 160 MHz, rack mount, Harker DX-6C | Railway furnishes. 14 in deep, 24 lb. Passive. One RU above VHF to keep the 1/2 in coax short. |
| U39 | 74.5 | DUP |   |   |
| U38 | 72.75 | DUP |   |   |
| U37 | 71 | VENT | Open, vented | Perforated filler. Air space above VHF. |
| U36 | 69.25 | VHF | VHF base station, 160 MHz road channel, Harker HB-160 | Railway furnishes. 17 in deep, 48 lb. Runs hot. On the prototype it was stacked tight between the duplexer and data radio. Keep U32 and U37 open. |
| U35 | 67.5 | VHF |   |   |
| U34 | 65.75 | VHF |   |   |
| U33 | 64 | VHF |   |   |
| U32 | 62.25 | VENT | Open, vented | Perforated filler. Air space below VHF. |
| U31 | 60.5 | SW | Hardened Ethernet switch, 12 port, PoE, Corvane HS-12P | Railway furnishes. 12 in deep, 9 lb. |
| U30 | 58.75 | HM | Horizontal cable manager, front rings, Red Fork RF-HM1 | Red Fork furnishes. 4 in deep, 2 lb. |
| U29 | 57 | PP | Cat6 patch panel, 24 port, surge protected, Lakeland C6P-24 | Railway furnishes. 6 in deep, 5 lb. Outside cable on site. |
| U28 | 55.25 | FP | Fiber patch panel, 12-port LC duplex, Lakeland FPL-12 | Railway furnishes. 10 in deep, 6 lb. Outside fiber on site. |
| U27 | 53.5 | RTR | IP/MPLS edge router, Corvane CR-2400DC | Railway furnishes. 18 in deep, 22 lb. SFPs come fitted in Gi0/1 and Gi0/2. |
| U26 | 51.75 | RTR |   |   |
| U25 | 50 | MUX | DS0/DS1 access mux, 6-channel 4W E&amp;M, Brightline AM-6 | Railway furnishes. 11 in deep, 8 lb. |
| U24 | 48.25 | TB | Terminal block panel, 3 x 66-type blocks with gas-tube protection, Lakeland TBP-3 | Railway furnishes. 8 in deep, 12 lb. Blocks 1, 2, 3 left to right. Punched down standing, 44-3/4 to 50 in above the pad. |
| U23 | 46.5 | TB |   |   |
| U22 | 44.75 | TB |   |   |
| U21 | 43 | LS | Laptop shelf, sliding, 25 lb, Red Fork RF-LS1 | Red Fork furnishes. 16 in deep, 11 lb. New on Rev B. |
| U20 | 41.25 | VENT | Open, vented | Perforated filler. Air space above DCP. |
| U19 | 39.5 | DCP | DC power plant, -48 V, Tallgrass TP48-4, with 4 rectifier modules, 1,000 W each | Railway furnishes. 15.5 in deep, 34 lb. Breakers must read from standing, so it sits 36 to 41-1/4 in above the pad. |
| U18 | 37.75 | DCP |   |   |
| U17 | 36 | DCP |   |   |
| U16 | 34.25 | RTU | Site alarm RTU, 16 DI / 4 DO, Sentrel SR-16 | Railway furnishes. 8 in deep, 5 lb. |
| U15 | 32.5 | VGW | Voice gateway, 8 FXS, Teluro VG-8 | Railway furnishes. 9 in deep, 6 lb. |
| U14 | 30.75 | SPARE | Open for growth | Solid fillers. Keep these 2 RU together. |
| U13 | 29 | SPARE |   |   |
| U12 | 27.25 | BAT2 | Battery string 2 on shelf, 4 x 12 V 100 Ah front-terminal VRLA, Northbank NB12-100FT | Shelf by Red Fork, 500 lb. String 284 lb, 22.1 in deep, set on site. 6 RU includes room for the terminals. |
| U11 | 25.5 | BAT2 |   |   |
| U10 | 23.75 | BAT2 |   |   |
| U9 | 22 | BAT2 |   |   |
| U8 | 20.25 | BAT2 |   |   |
| U7 | 18.5 | BAT2 |   |   |
| U6 | 16.75 | BAT1 | Battery string 1 on shelf, 4 x 12 V 100 Ah front-terminal VRLA, Northbank NB12-100FT | Shelf by Red Fork, 500 lb. String 284 lb, 22.1 in deep, set on site. Nothing under this shelf. 6 RU includes room for the terminals. |
| U5 | 15 | BAT1 |   |   |
| U4 | 13.25 | BAT1 |   |   |
| U3 | 11.5 | BAT1 |   |   |
| U2 | 9.75 | BAT1 |   |   |
| U1 | 8 | BAT1 |   |   |

**Sheet: 3 DC power**

| RED FORK ENCLOSURE WORKS |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 3. DC power |   |   |   |   |   |   |   |   |
| -48 V plant, buses A and B |   |   |   |   |   |   |   |   |
| Sizing |   | Value | How you got it |   |   |   |   |   |
| Battery load, average (W) |   | 618.5 | Typical watts, radios on duty cycle. VHF 20% transmit (420 W), 80% standby (60 W) = 132. DR220 10% transmit (230 W), 90% standby (35 W) = 54.5. MW 95, RTR 140, SW 65, MUX 38, VGW 22, RTU 12, FAN 60 (runs through the whole outage). |   |   |   |   |   |
| Maximum DC load (W) |   | 1417 | Sum of maximum watts, two-feed items counted once: VHF 460, DR220 250, MW 120, RTR 210, SW 185, MUX 60, VGW 40, RTU 20, FAN 72. |   |   |   |   |   |
| Battery capacity needed (Ah) |   | 153.337 | Average watts / 48 V x 8 hours reserve x 1.25 for aging x 1.19 for cold. |   |   |   |   |   |
| Battery strings |   | 2 | Whole strings at 100 Ah each, so 2 strings, 200 Ah. |   |   |   |   |   |
| Rectifier modules |   | 4 | Maximum load at 54 V = 26.2 A, plus 10 A recharge for each of 2 strings = 46.2 A. At 18.5 A a module that takes 3, plus 1 extra = 4. Fills all 4 slots. |   |   |   |   |   |
| Air conditioner (BTU/h) |   | 8000 | 1,417 W x 3.41 = 4,832, plus 2,500 for sun on the cabinet = 7,332 BTU/h. Next stock size up is 8,000. |   |   |   |   |   |
| Weight of equipment on rails, batteries included (lb) |   | 783 | Batteries 568 (2 x 284), everything else on the rails 215. The cabinet lifts without batteries, so count 215 for lifting. Shelves, cabinet and off-rail items are not included. |   |   |   |   |   |
| Position | Tag | Feed (A, B or single) | Max W | Max A | Max A x 1.25 | Breaker (A) | Wire (AWG) | Notes to shop |
| A1 | VHF | Single | 460 | 10.9524 | 13.6905 | 15 | 12 | Cable P01. On the other bus from DR220. |
| A2 | RTR | A | 210 | 5 | 6.25 | 10 | 14 | Cable P02. Pairs with B2. Each feed is sized to carry the full load alone. |
| A3 | SW | A | 185 | 4.4048 | 5.506 | 10 | 14 | Cable P03. Pairs with B3. Each feed is sized to carry the full load alone. |
| A4 | MW | A | 120 | 2.8571 | 3.5714 | 5 | 14 | Cable P04. Pairs with B4. Each feed is sized to carry the full load alone. |
| A5 | MUX | A | 60 | 1.4286 | 1.7857 | 3 | 14 | Cable P05. Pairs with B5. Each feed is sized to carry the full load alone. |
| A6 | RTU | Single | 20 | 0.4762 | 0.5952 | 3 | 14 | Cable P06. |
| A7 | SPARE |   |   |   |   |   |   | No breaker. Blank the position. |
| A8 | SPARE |   |   |   |   |   |   | No breaker. Blank the position. |
| B1 | DR220 | Single | 250 | 5.9524 | 7.4405 | 10 | 14 | Cable P07. On the other bus from VHF. |
| B2 | RTR | B | 210 | 5 | 6.25 | 10 | 14 | Cable P08. Pairs with A2. Each feed is sized to carry the full load alone. |
| B3 | SW | B | 185 | 4.4048 | 5.506 | 10 | 14 | Cable P09. Pairs with A3. Each feed is sized to carry the full load alone. |
| B4 | MW | B | 120 | 2.8571 | 3.5714 | 5 | 14 | Cable P10. Pairs with A4. Each feed is sized to carry the full load alone. |
| B5 | MUX | B | 60 | 1.4286 | 1.7857 | 3 | 14 | Cable P11. Pairs with A5. Each feed is sized to carry the full load alone. |
| B6 | VGW | Single | 40 | 0.9524 | 1.1905 | 3 | 14 | Cable P12. |
| B7 | FAN | Single | 72 | 1.7143 | 2.1429 | 3 | 14 | Cable P13. Roof fan. Runs on loss of AC. |
| B8 | SPARE |   |   |   |   |   |   | No breaker. Blank the position. |
| BATT1 | BAT1 | Single | 1417 | 33.7381 | 42.1726 | 80 | 4 | Cable P14. 80 A breaker is built into the plant. Load shown is the worst case, this string carrying the whole cabinet. |
| BATT2 | BAT2 | Single | 1417 | 33.7381 | 42.1726 | 80 | 4 | Cable P15. 80 A breaker is built into the plant. Load shown is the worst case, this string carrying the whole cabinet. |

**Sheet: 4 Cable schedule**

| RED FORK ENCLOSURE WORKS |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4. Cable schedule |   |   |   |   |   |   |   |   |   |   |   |
| One line per cable. P = power and battery, G = ground, S = signal, R = RF. |   |   |   |   |   |   |   |   |   |   |   |
| Cable no. | From tag | From port | From RU | To tag | To port | To RU | Cable type and color | From end | To end | Length (ft) | Notes to shop |
| P01 | DCP | A1 / RTN 1 | 17 | VHF | DC IN | 33 | 12 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ring terminals, #10 | 6 | RTN position is counted from the left on the 20-position return bus, all P cables. |
| P02 | DCP | A2 / RTN 2 | 17 | RTR | DC A | 26 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 5 | Bus A feed. Keep off bus B. |
| P03 | DCP | A3 / RTN 3 | 17 | SW | DC A | 31 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 6 | Bus A feed. Keep off bus B. |
| P04 | DCP | A4 / RTN 4 | 17 | MW | DC A | 41 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 7 | Bus A feed. Keep off bus B. |
| P05 | DCP | A5 / RTN 5 | 17 | MUX | DC A | 25 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 5 | Bus A feed. Keep off bus B. |
| P06 | DCP | A6 / RTN 6 | 17 | RTU | DC IN | 16 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 4 |   |
| P07 | DCP | B1 / RTN 9 | 17 | DR220 | DC IN | 43 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ring terminals, #10 | 7 |   |
| P08 | DCP | B2 / RTN 10 | 17 | RTR | DC B | 26 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 5 | Bus B feed. Keep off bus A. |
| P09 | DCP | B3 / RTN 11 | 17 | SW | DC B | 31 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 6 | Bus B feed. Keep off bus A. |
| P10 | DCP | B4 / RTN 12 | 17 | MW | DC B | 41 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 7 | Bus B feed. Keep off bus A. |
| P11 | DCP | B5 / RTN 13 | 17 | MUX | DC B | 25 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 5 | Bus B feed. Keep off bus A. |
| P12 | DCP | B6 / RTN 14 | 17 | VGW | DC IN | 15 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ferrules | 4 |   |
| P13 | DCP | B7 / RTN 15 | 17 | FAN | DC IN | 44 | 14 AWG pair, stranded copper, 90 C. Red -48 V, black return | Ferrules | Ring terminals, #8 | 7 | Start and stop of the fan on loss of AC is part of your fan, as on Rev A. Do not use the AC FAIL alarm contact (S22) for it. |
| P14 | BAT1 | String - / + | 1 | DCP | BATT1 - / RTN | 17 | 4 AWG pair, stranded copper, 90 C. Red -48 V, black return | 1-hole lugs, M8 stud | 2-hole lugs, 1/4 in stud, 5/8 in centers | 6 | Red: string - to BATT1 -. Black: string + to RTN. Connect at DCP, coil the battery end and insulate the lugs. We connect the batteries on site. |
| P15 | BAT2 | String - / + | 7 | DCP | BATT2 - / RTN | 17 | 4 AWG pair, stranded copper, 90 C. Red -48 V, black return | 1-hole lugs, M8 stud | 2-hole lugs, 1/4 in stud, 5/8 in centers | 5 | Red: string - to BATT2 -. Black: string + to RTN. Connect at DCP, coil the battery end and insulate the lugs. We connect the batteries on site. |
| G01 | BAT1 | Shelf GND | 1 | GB | Pos 5 | 3 | 6 AWG stranded copper, green | Lug, 1/4 in bolt, on bare metal | 2-hole lug, 1/4 in bolts, 1 in centers | 4 | From the battery shelf, not a battery post. |
| G02 | BAT2 | Shelf GND | 7 | GB | Pos 6 | 3 | 6 AWG stranded copper, green | Lug, 1/4 in bolt, on bare metal | 2-hole lug, 1/4 in bolts, 1 in centers | 4 | From the battery shelf, not a battery post. |
| G03 | VGW | Chassis GND | 15 | GB | Pos 7 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 5 |   |
| G04 | RTU | Chassis GND | 16 | GB | Pos 8 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 5 |   |
| G05 | DCP | Chassis GND | 17 | GB | Pos 9 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 6 | Frame ground only. The return bus is G14. |
| G06 | TB | Chassis GND | 22 | GB | Pos 10 | 3 | 6 AWG stranded copper, green | Lug to suit panel ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 6 |   |
| G07 | MUX | Chassis GND | 25 | GB | Pos 11 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 7 |   |
| G08 | RTR | Chassis GND | 26 | GB | Pos 12 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 7 |   |
| G09 | SW | Chassis GND | 31 | GB | Pos 13 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 8 |   |
| G10 | VHF | Chassis GND | 33 | GB | Pos 14 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 8 |   |
| G11 | DUP | Chassis GND | 38 | GB | Pos 15 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 9 |   |
| G12 | MW | Chassis GND | 41 | GB | Pos 16 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 9 |   |
| G13 | DR220 | Chassis GND | 43 | GB | Pos 17 | 3 | 6 AWG stranded copper, green | Lug to suit chassis ground point | 2-hole lug, 1/4 in bolts, 1 in centers | 9 |   |
| G14 | DCP | RTN bus ref | 17 | GB | Pos 18 | 3 | 2 AWG stranded copper, green | 2-hole lug, 3/8 in studs, 1 in centers | 2-hole lug, 1/4 in bolts, 1 in centers | 6 | The only connection between DC return and ground. The two lugs are different. |
| S01 | MW | GE1 | 41 | RTR | Gi0/0 | 26 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 7 | Backhaul west |
| S02 | RTR | Gi0/1 | 26 | FP | Port 1 | 28 | OS2 single-mode duplex patch cord, yellow | LC/UPC duplex | LC/UPC duplex | 5 | Backhaul east |
| S03 | RTR | Gi0/2 | 26 | FP | Port 2 | 28 | OS2 single-mode duplex patch cord, yellow | LC/UPC duplex | LC/UPC duplex | 5 | Signal house |
| S04 | RTR | Gi0/3 | 26 | SW | Port 1 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | LAN uplink |
| S05 | RTR | T1 0/1/0 | 26 | MUX | DS1 | 25 | 22 AWG shielded 2-pair, gray | RJ-48C plug | RJ-48C plug | 4 | CROSSOVER. Both jacks receive on 1-2 and transmit on 4-5. Wire 1 to 4, 2 to 5, 4 to 1, 5 to 2. Mark it CROSSOVER. |
| S06 | VGW | ETH | 15 | SW | Port 2 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 7 | Voice |
| S07 | RTU | ETH | 16 | SW | Port 3 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 7 | Alarms |
| S08 | DCP | CTRL ETH | 17 | SW | Port 4 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 7 | Power plant management |
| S09 | VHF | ETH | 33 | SW | Port 5 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | Base station management |
| S10 | DR220 | ETH | 43 | SW | Port 6 | 31 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | 220 data |
| S11 | SW | Port 7 | 31 | PP | Port 1 | 29 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | Camera north. PoE, switch port 7 or 8 only. |
| S12 | SW | Port 8 | 31 | PP | Port 2 | 29 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | Camera south. PoE, switch port 7 or 8 only. |
| S13 | SW | Port 9 | 31 | PP | Port 3 | 29 | Cat6 UTP stranded patch cord, blue | RJ-45, straight | RJ-45, straight | 5 | Hot box detector |
| S14 | MUX | P1 | 25 | TB | Block 1 | 22 | 24 AWG solid 25-pair, standard color code, gray | 50-pin telco male | Open, punched on left clips | 4 | Color order, pair 1 at top. 4W E&amp;M channels 1 to 6 are pairs 1-24. Pair 25 not used. |
| S15 | VGW | P1 | 15 | TB | Block 2 | 22 | 24 AWG solid 25-pair, standard color code, gray | 50-pin telco male | Open, punched on left clips | 5 | Color order, pair 1 at top. FXS 1 to 8 are pairs 1-8. Punch the rest down as spare. |
| S16 | VHF | LINE | 33 | TB | Block 3 | 22 | 24 AWG solid 4-pair, gray | RJ-45 plug | Open, punched on left clips | 5 | Base station 4W audio and E&amp;M. Pairs 1-4 in color order, 1:1, pair 1 at top. |
| S17 | DCP | ALM 1 | 17 | RTU | DI 1 | 16 | 22 AWG stranded, 1 pair, gray | Ferrules | Ferrules | 4 | Plant major |
| S18 | DCP | ALM 2 | 17 | RTU | DI 2 | 16 | 22 AWG stranded, 1 pair, gray | Ferrules | Ferrules | 4 | Plant minor |
| S19 | DCP | ALM 3 | 17 | RTU | DI 3 | 16 | 22 AWG stranded, 1 pair, gray | Ferrules | Ferrules | 4 | Plant on battery |
| S20 | FDS | C, NO | 44 | RTU | DI 4 | 16 | 22 AWG stranded, 1 pair, gray | Quick-connects, 1/4 in female | Ferrules | 8 | Front door open |
| S21 | RDS | C, NO | 44 | RTU | DI 5 | 16 | 22 AWG stranded, 1 pair, gray | Quick-connects, 1/4 in female | Ferrules | 8 | Rear door open |
| S22 | LC | AC FAIL | 21 | RTU | DI 6 | 16 | 22 AWG stranded, 1 pair, gray | Ferrules | Ferrules | 4 | Commercial AC fail. Dry contact from the relay in the load center. |
| S23 | TST | C, NO | 42 | RTU | DI 7 | 16 | 22 AWG stranded, 1 pair, gray | Quick-connects, 1/4 in female | Ferrules | 7 | High temp. Set point 110 F. The 80 on Rev A sheet 2 is the mounting height in inches. |
| R01 | VHF | TX | 33 | DUP | TX | 38 | 1/2 in superflexible coax | N male | N male | 4 | Base station to duplexer, 6 ft maximum |
| R02 | VHF | RX | 33 | DUP | RX | 38 | 1/2 in superflexible coax | N male | N male | 4 | Base station to duplexer, 6 ft maximum |
| R03 | DUP | ANT | 38 | CEP | Port 1 | 37 | 1/2 in superflexible coax | N male | N male | 4 | VHF antenna |
| R04 | DR220 | ANT | 43 | CEP | Port 2 | 37 | 400-series low-loss coax | N male | N male | 4 | 220 antenna |

… (2 more rows in the original file)

**Sheet: 5 Changes to Rev A**

| RED FORK ENCLOSURE WORKS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 5. Changes to the Rev A cabinet |   |   |   |   |   |   |   |
| One line per change. Use Keep for things on Rev A that we should leave alone. |   |   |   |   |   |   |   |
| No. | Sheet | Zone | Part of cabinet | Rev A shows | What you want on Rev B | Reason | Must / Would like / Keep |
| 1 | 2 | B2 | Rails | Square hole rails, cage nuts, front and rear (RF-RL44S) | 10-32 tapped rails, EIA 19 in, 44 RU, front and rear. Keep 24 in rail to rail. Number the positions from the bottom, U1 lowest. | Railway standard. Cage nuts get lost in the ballast on site. | Must |
| 2 | 2 | C2 | Battery shelves | 2 shelves, 250 lb static each (RF-BS250) | 2 shelves, 500 lb static each, at U1 and U7. | Each string weighs 284 lb. We require 150% of the load, 426 lb, and 500 is your next stock rating. The Rev A bottom shelf bowed 3/8 in under one string and we had to add angle iron. | Must |
| 3 | 1 | B6 | Air conditioner | 4,000 BTU/h, 120 VAC, rear door (RF-AC40) | 8,000 BTU/h, 120 VAC, rear door mount. Keep the inside of the unit clear of the rear rails and cable. Size the rear door hinges for the heavier unit. | Heat load works out to 7,332 BTU/h (tab 3). On Rev A, at 101 F outside with a clean filter, the cabinet reached 113 F inside. | Must |
| 4 | 2 | B4 | AC load center circuits | 60 A load center with air conditioner circuit and rectifier circuits. Sheet 3 note 4 does not say how many or what size. | Circuits for 4 rectifier modules at 1,000 W each, all four in service, and a circuit sized for the 8,000 BTU/h air conditioner. Keep the surge arrestor, GFCI receptacle and AC fail relay. Keep the center at 44 in above the pad. | Plant is built with 4 modules and the air conditioner is twice the size of Rev A. | Must |
| 5 | 2 | C7 | Ground bar | 12 two-hole positions, 4 of them used by your bonds (RF-GB12). Detail on sheet 3, B1 and B2. | 24 two-hole positions, 1/4 x 4 in copper, 5/16 in holes, 1 in between the two holes of a lug, as Rev A. At the Rev A spacing 24 positions would run about 32 in, the full cabinet width, so set the spacing to fit with room for every lug. Keep it at the rear, center 12-1/2 in above the pad. Place the … | 19 positions are used: 14 of ours, your 4 bonds and the site ground lead. With 25% more that is 23.75. The Rev A bar filled up and lugs had to be doubled. | Must |
| 6 | 3 | A1, A2 | Coax entry plate | 4 ports, 1-1/2 in centers, 8 x 4 in plate (RF-CP4). Location on sheet 1, B4. | 6 ports in one row, 2-1/2 in center to center, plate about 16 x 4 in. Number 1 to 6 left to right from outside. Ports 5 and 6 are spares, fitted with arrestors and weather caps. Keep the plate center at 72 in above the pad, left wall. | We need 4 ports in use plus 2 spare. At 1-1/2 in a wrench will not go between the arrestors, and two had to come off to tighten one. | Must |
| 7 | 3 | A1, A2 | Arrestors on coax ports 3 and 4 | N female bulkhead surge arrestors. DC pass or DC block not stated. | DC-pass arrestors on both. Port 3: microwave IF, passes -48 V DC (up to 60 V) at 3 A. Port 4: GPS, L1 band, passes 5 V DC. Mark them so they are not swapped with ports 1 and 2. | Both cables power the unit at the far end over the center conductor. A DC-blocking arrestor shuts down the microwave link or the GPS antenna. | Must |
| 8 | 1 | C7, C8 | Conduit openings, location | 2 openings, 4-1/2 in dia, centered 8 in from the front inside wall, under the batteries | Same 2 openings moved to the rear, centered 4 in from the rear inside wall. Keep the 4-1/2 in diameter and the left-right positions shown on Rev A. | The conduit stubs on our pads come up there. With the openings in front, no cable can be added without unloading a battery string. | Must |
| 9 | 3 | C2 | Conduit openings, closure | Plain opening with edge grommet (RF-GR45) | Removable split cover plate and seal at each opening, closing around the conduit with no gap over 1/4 in and the seal filling what is left. Include a solid blank for an unused opening. Every other outside opening, roof fan included, also has to be closed to insects, rodents and dust. | Mice nested behind the battery shelf through the open floor. Railway standard requires outside openings closed to insects, rodents and blowing dust. | Must |
| 10 | 1 | A1 | Door stays, lock open | Friction stay, holds at 90 deg, both doors (RF-DS90) | Stay with a positive lock or pin at 90 deg, both doors, released by hand. Rate it to hold the door, with the air conditioner on the rear one, in a 60 mph wind. | Wind gusting about 45 mph caught the front door and bent the stay. The rear stay is the same. | Must |
| 11 | 2 | B2 | Laptop shelf | None | Add 1 sliding laptop shelf, RF-LS1, 25 lb, at U21 (43 in above the pad). | There is nowhere to set a laptop on Rev A. The crew had to use the battery shelf. | Must |
| 12 | 1 | A1 | Door stays, second position | 90 deg only | A second locked position with the door all the way back, 180 deg on the front door and as far as the air conditioner allows on the rear. Price as an addition to no. 10. | Gives room to get past the open door. | Would like |
| 13 | 1 | B6 | Air conditioner filter | 14-1/2 x 17 x 1 (RF-FL1417) | 16 x 20 x 2 in nominal filter, with the frame sized to suit. | Rev A filter packed solid after 2 weeks of blowing dust and set off the high temp alarm. No one in town stocks that size. 16 x 20 x 2 is a hardware store size with more area. | Would like |
| 14 | 1 | B6 | Air conditioner grille | Grille held by 8 screws | Hinged grille or quarter-turn fasteners, opened by hand with no tools and no loose parts. | The filter needs changing often in dust season. | Would like |
| 15 | 2 | A6 | Rear light | LED light at the front only, with door switch (RF-LT1, shown in A2) | Add a second RF-LT1 inside the rear door at the top, with its own door switch. Keep the front light. Do not use the rear door alarm switch RDS for the light. | The ground bar and power wiring are worked from the rear. On a night call it had to be done by headlamp. | Would like |
| 16 | 2 | B4 | Generator inlet | None. Load center is fed from the utility meter only. | 30 A, 120/240 V flanged inlet, NEMA L14-30, with weatherproof cover. Right outside wall below the load center, about 30 in above the pad. 30 A 2-pole breaker in the load center with a mechanical interlock so it and the 60 A main cannot both be on. | In a 5 hour outage we had a 5 kW portable on site and no way to connect it but a cord through the rear door. | Would like |
| 17 | 1 | B7, B8, C7, C8 | Anchor holes | 4 holes, 3/4 in, 26 x 32 in on centers (also sheet 3 note 3) | No change. Do not move these when the conduit openings move. | They landed dead on the existing bolts. Every pad on the subdivision is the same. | Keep |
| 18 | 1 | A2 | Lifting eyes | 4 lifting eyes (RF-LE) | No change. | Cabinet picked level. | Keep |
| 19 | 1 | B2 | Door handle and padlock hasp | 3-point latch, 3/8 in padlock hasp, both doors | No change. | Takes the railway padlock and worked iced up. | Keep |
