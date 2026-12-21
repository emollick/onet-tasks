# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-1147 TQ list Issue 1 - Calico Ridge response.xlsx

[Open the file](output/26-1147%20TQ%20list%20Issue%201%20-%20Calico%20Ridge%20response.xlsx) · Excel workbook, 19 KB

**Sheet: TQ list**

| Technical query list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Moraine Sanitary Vessels, Inc.   \|   Job 26-1147   \|   Customer: Calico Ridge Microbials, LLC   \|   Customer PO 4418 |   |   |   |   |   |   |   |
| Equipment: FV-301 production fermenter, 2,000 L total / 1,500 L working   \|   Drawing: 26-1147-GA-01 Rev P1 |   |   |   |   |   |   |   |
| Issue 1, 14 Sep 2026   \|   Issued by: Bradley Dunn, Project Engineer |   |   |   |   |   |   |   |
| Please complete the shaded columns. Status: A = our basis accepted as is, C = change as noted, I = information only. |   |   |   |   |   |   |   |
| TQ no. | Item | Moraine question | Moraine basis carried on quote / Rev P1 | Needed for | Customer response | Customer reference / basis | Status |
| TQ-01 | Cooling duty | What peak heat load should the jacket be sized for? Please give metabolic heat and agitator heat separately, at the 1,500 L working volume, and tell us what margin is in the number. | 15 kW total carried as a placeholder. | Jacket | Size the jacket for 26.8 kW (91,300 BTU/h, 7.6 ton), not 15 kW.<br>Metabolic heat: 17.5 kW. Agitator heat: 4.8 kW. Expected peak: 22.3 kW at 1,500 L.<br>The 26.8 kW includes 20% margin. Please do not add more: with the exhaust condenser (about 1.2 ton) it uses 8.8 of the 8.9 ton of chiller we have … | FV-201 batch 26-074, hour 14: O2 uptake 91 mmol/L·h from off-gas (N2 balance) x 460 kJ/mol O2 x 1,500 L. Agitator: 1.6 kW in 500 L = 3.2 kW/m³. Chiller: utility survey, Loads tab. | C |
| TQ-02 | Jacket coolant | Which coolant controls temperature during the fermentation, and is it the same one you want to use for cool-down after sterilization? We need to know how many services come into the valve cluster and whether you need the jacket blown down between them. | One coolant only, plant cooling water at 85 °F. Jacket 58 sq ft wetted (dimple, shell plus bottom head), U = 70 BTU/h·ft²·°F. | Jacket, valve cluster | Chilled glycol (45 °F supply) controls the fermentation. Cool-down after the cook starts on plant cooling water (PCW), then changes to glycol at about 120 °F.<br>PCW can not hold the fermentation. It is 88 °F on a hot day, not 85 °F, and gives under 13 kW at 37 °C with your jacket. At our 30 °C (86 … | Utility survey, PCW and glycol notes (same sequence as FV-201). Your U = 70 and 58 sq ft: PCW 10.6 °F approach; glycol at 10 °F rise needs U of about 33. Cool-down comes to about 2.3 h against 3 h in ES-301 section 3. | C |
| TQ-03 | Steam for heat-up | How much steam can you give us continuously? Is the 2.5 h heat-up in ES-301 firm, and are you OK with heating through the jacket only (no direct injection into the broth)? | Jacket only, 35 psig saturated, control valve sized for 900 lb/h at the start of heat-up and falling from there. | Steam valve, trap | 450 lb/h continuous at 35 psig, not 900 lb/h. Size the valve and trap to stay within 450 lb/h from the start of heat-up. Steam for filters and lines has to come out of the same 450 lb/h.<br>The 2.5 h heat-up (25 to 121 °C, full batch) is firm. With steam held at 450 lb/h and your U and area we get … | Utility survey: 640 lb/h usable, less 130 (FV-201) and 60 (CIP-1 heater). Heat-up needs about 605,000 BTU, or 655 lb of steam before losses. ES-301 section 3. | C |
| TQ-04 | Sterilization hold | Please confirm what starts and holds the sterilization timer. Our standard sequence runs off the vent pressure transmitter. | Timer starts at 15 psig vent pressure, holds 30 min. | Controls | Run the timer on temperature, not pressure. Set point 122 °C. The 30 min timer starts when the lower of the vessel RTD and the bottom outlet RTD passes 121.0 °C, and starts over if either drops below.<br>Keep the vent open until all the air is out, then close it down. Use vent pressure for display … | MF-014 section 2. FV-201 instrument list, TE-201B (cook timer runs off the lower of A and B). Room barometer 13.7 psia. | C |
| TQ-05 | Agitator power | What gassed power do you need at the impellers, and what are the broth viscosity and solids at the worst point? Two 6-blade Rushtons OK? | 7.5 hp, VFD, two 6-blade Rushton impellers, 14 in dia (D/T 0.33). Speed to suit. | Agitator order (longest lead item) | 4.8 kW (6.4 hp) gassed, at the impellers, at 1,500 L. Worst broth: 21 cP at 37 °C, 34 g/L total solids, 16% v/v spun solids.<br>Two 6-blade Rushtons are OK at 14 in. They must come apart to pass the 12 in handway or the 6 in flange (see TQ-15).<br>7.5 hp is tight: about 5% to spare if seal and … | FV-201 at peak (345 rpm): 1.6 kW net shaft power in 500 L = 3.2 kW/m³, same kW/m³ carried to 1,500 L. Offline tab, batch 26-074, hour 14, 60 rpm Brookfield. ES-301 sections 2.2, 5.2, 8.3. The 10% loss is our assumption. | C |
| TQ-06 | Oxygen transfer point | ES-301 gives DO and air flow but no transfer rate. What OTR (or kLa) do you want us to design to, and at what air flow, back pressure and DO? | None carried. We can not put a number in the agitator data sheet until we have this. | Agitator, sparger | Design OTR: 100 mmol/L·h at 1,500 L, with DO at 30% of air saturation, 1,800 SLPM air (1.2 vvm), 5 psig back pressure and 37 °C.<br>Highest measured on FV-201 is 91, so about 10% margin is in the 100. FV-201 made 91 at 33% DO with air and speed both at maximum.<br>kLa is about 600 per hour at that … | Peak O2 uptake from off-gas by batch: 84 (26-071), 91 (26-074), 87 (26-078). 100% DO = air saturation at 5 psig. kLa uses log-mean driving force and O2 solubility in water. ES-301 sections 3 and 5.2. | C |
| TQ-07 | Process air flow | What range should the air mass flow controller cover, and what are your reference conditions for a standard liter? What pressure will we see at the inlet filter? | MFC 0 to 1,500 SLPM, standard = 0 °C and 1 atm. | MFC, inlet filter | MFC 0 to 2,000 SLPM at our standard liter, 70 °F and 14.7 psia (24.1 L/mol). Operating range is 300 SLPM (600 L half batch at 0.5 vvm) to 1,800 SLPM (full batch at 1.2 vvm).<br>Your 1,500 SLPM at 0 °C is about 1,616 of ours, so it falls short. If you must keep 0 °C, the peak is 1,671 SLPM.<br>Inlet … | Batch export, Read me tab. FV-201 runs 250 to 600 SLPM in 500 L. ES-301 sections 2.2 and 3. Utility survey: 78.8 scfm (2,230 SLPM) left for FV-301, peak use 63.6 scfm. | C |
| TQ-08 | Sparger | Sintered or drilled? Anything in the broth that would plug a fine sparger? | Sintered 316L element, 15 micron, replaceable. | Sparger | Drilled ring, 316L, not sintered. The medium has 18 g/L soy flour that never dissolves (200 mesh, about 75 micron) and would plug a 15 micron element.<br>Make the ring self-draining, with the holes positioned so broth and CIP drain out to the bottom outlet. | MF-014 section 1. FV-201 runs a drilled ring in the same broth. ES-301 section 4.4. | C |
| TQ-09 | Gaskets and O-rings | Please confirm elastomer after looking at your medium, antifoam, cleaning chemicals and steam. | Platinum-cured silicone throughout. | Gasket kit, probe ports, tank valve | Peroxide-cured EPDM, black, FDA grade, throughout, including probe ports and tank valve. No silicone: ours went gummy from caustic and steam in 2023.<br>EPDM suits 2% caustic at 170 °F, the 1% acid wash, 150 ppm peracetic acid and steam. Our antifoam is polypropylene glycol, with no mineral or … | FV-201 instrument list, gaskets line (spares fit both tanks). MF-014 sections 1 and 3. | C |
| TQ-10 | Chlorides | For our material sign-off: highest chloride, pH range and temperature on the product side, and the chloride in whatever goes through the jacket. Any bleach or other chlorinated cleaner? | Product contact 316L. Jacket, legs and insulation sheathing 304. | Plate order | 316L contact and 304 jacket, legs and sheathing accepted, on these numbers.<br>Product side: about 850 mg/L chloride from the added salts. Corn steep powder adds some we have not measured; use 1,000 mg/L. pH 7.0 at up to 122 °C in the cook; pH 6.8 to about 8 at 37 °C in the run.<br>Cleaning: 2% … | MF-014 sections 1, 3 and 4. NaCl 1.0 g/L = 607 mg/L chloride, CaCl2·2H2O 0.5 g/L = 241 mg/L, RO water under 5 mg/L. The 1,000 mg/L allows for corn steep and is our assumption. | A |
| TQ-11 | Probe ports | Confirm quantity, port type and probe insertion length. GA-01 P1 shows the probe belt 24 in above the bottom tangent line. What is the lowest volume at which the probes have to read? | Four 25 mm side ports and one sample valve at 24 in above bottom tangent line. | Shell nozzle cut-outs | Lowest volume is the 600 L half batch, about 19 in above BTL with no gas. At 24 in (about 700 L) every probe would be dry. Move the whole belt, S1 to S5, down to 12 in above BTL.<br>Four 25 mm ports plus the sample valve is right, but S4 is not a spare: it takes the second (standby) DO probe. So … | ES-301 sections 2.2, 6.1 and 6.2. FV-201 instrument list. 42 in ID, 2:1 head = 159 L, shell = 22.7 L per in: 600 L is at 19.4 in, 12 in is 431 L. | C |
| TQ-12 | CIP spray | What flow and pressure can your CIP skid deliver at the vessel? One spray device or two? | One static spray ball at N4, 25 gpm. | Head nozzles | 35 gpm at 35 psig, measured at the end of the 25 ft hose. Return pump is 45 gpm.<br>Two spray devices, at N4 and N5, on opposite sides so the shaft, baffles and handway are not shadowed. N5 is no longer a spare. Total for both: 35 gpm, about 17.5 gpm each, hose split with a tee at the top head. … | Utility survey, CIP line and CIPS-301 note. Usual 2.5 to 3 gpm per ft of circumference x 11 ft = 27 to 33 gpm. ES-301 sections 7.1 and 9.2 (spray coverage test). | C |
| TQ-13 | Electrical supply | Confirm voltage, phase and the breaker we will be fed from. | 480 V / 3 ph / 60 Hz, single feed to our panel. | VFD, panel | 208Y/120 V, 3 ph, 4 wire, 60 Hz. There is no 480 V in the building. The VFD, motor and panel must all be 208 V with no step-up transformer.<br>Single feed from panel PP-2, 60 A 3-pole, positions 14-16-18. Keep the total continuous load at or below 48 A. | Utility survey, power line. FV-201 runs a 208 V 3 ph VFD. 48 A = 80% of 60 A. Typical 208 V motor current: 7.5 hp 24 A, 10 hp 31 A. | C |
| TQ-14 | Controls interface | What does our PLC need to talk to at your end, and over what protocol? What do you want to be able to see and change from it? | Stand-alone PLC and HMI, Modbus TCP. | PLC order | EtherNet/IP, not Modbus TCP. No Modbus devices on our network. Please supply a CompactLogix PLC (FV-201 has an L33ER) with a 10 in HMI, and the VFD on EtherNet/IP.<br>It talks to our plant SCADA, Ignition 8.1, which reads the PLC tags directly.<br>See from SCADA: all measured values, trends, … | FV-201 instrument list, CP-201 and SCADA lines. ES-301 section 6.3. A-102 (panels face the aisle). | C |
| TQ-15 | Height, route and feet | Overall height is 159 in with the top drive fitted. What clear height do you have, and what is the tightest opening from the dock to final position? We ship on its back on a skid with drive and shaft off, 58 in wide x 66 in high x 132 in long. Can a one-piece shaft (84 in below the mounting flange) … | Top drive. One-piece shaft. Feet adjustable ±1 in. | Agitator, legs | Clear height is 170 in (14 ft 2 in, under the sprinkler main). 159 in fits, with 10 in left at full foot height.<br>One-piece shaft: no. Pulling 84 in from the flange at 122 in needs 206 in. Only 48 in is clear above the flange, so make the shaft in sections, 42 in target to leave room for rigging. … | A-102 Rev 3, notes 1, 2 and 4. GA-01 Rev P1 (122 in to flange, 84 in shaft). ES-301 sections 8.2 and 8.3. | C |
| TQ-16 | Relief device | What is the highest pressure that any of your supplies could put on the shell if a regulator failed? Where does the relief discharge go? | 2 in rupture disc at N3, 45 psig (= shell MAWP), discharging to the room. | Head nozzles, relief sizing | 110 psig, from process air if PCV-7 fails open. Even the normal 60 psig is above the 45 psig shell rating. The others are lower: steam 50 (PSV set point), RO water 40, CIP 35.<br>Size the relief for the air that can pass PA-301 (1-1/2 in), your MFC and filter with 110 psig upstream and the exhaust … | Utility survey, process air and steam notes, and RV-301 tie-in note (building inspector wants no relief into the room). Boiler header is 90 psig but is limited by the PSV after PRV-12. | C |

**Sheet: Nozzle schedule**

| Nozzle schedule, 26-1147-GA-01 Rev P1 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Orientation in degrees clockwise seen from above. 0° on Rev P1 is arbitrary. Please tell us what 0° is in your room and give the orientation you want for each nozzle. |   |   |   |   |   |   |   |   |   |   |   |
| Size shown is our standard for the service. Please change it where your line is different. |   |   |   |   |   |   |   |   |   |   |   |
| Elevations are inches above the bottom tangent line (BTL). BTL is 34.5 in above finished floor. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Qty | Service | Size (P1) | Connection (P1) | Location | Orient. (P1) deg | Elev. above BTL (P1) in | Customer: size / connection | Customer: orientation deg | Customer: mates with (line no.) | Customer remarks |
| A1 | 1 | Agitator mounting flange | 6 in | Studded pad, by Moraine | Top head, center | - | - | 6 in studded pad | - | None | Shaft comes out in sections, 42 in target. Only 48 in clear above this flange (TQ-15). |
| M1 | 1 | Handway, hinged | 12 in | Clamp, by Moraine | Top head | 0 | - | 12 in clamp | 180 | None | 0° = plant north, clockwise, so 180° is the south operator aisle. Impeller parts must pass through here or A1. |
| G1 | 1 | Sight glass | 4 in | Tri-clamp | Top head | 45 | - | 4 in tri-clamp | 135 | None | View from the aisle. |
| G2 | 1 | Light glass | 3 in | Tri-clamp | Top head | 315 | - | 3 in tri-clamp | 225 | None | Light from the aisle side. |
| N1 | 1 | Process air to sparger | 1-1/2 in | Tri-clamp | Side shell | 180 | 6 | 1-1/2 in tri-clamp | 0 | PA-301, through your MFC and inlet filter | Header is on the north wall. Drilled ring (TQ-08). |
| N2 | 1 | Exhaust gas to condenser | 2 in | Tri-clamp | Top head | 145 | - | 2 in tri-clamp | 35 | EX-301, after your condenser and filter | EX-301 is 2 in tri-clamp, north wall, 120 in above floor. |
| N3 | 1 | Relief device | 2 in | Tri-clamp | Top head | 180 | - | CHANGE: 3 in tri-clamp | 0 | RV-301 | Was 2 in. Our vent line is 3 in, north wall, 126 in above floor. Not to the room (TQ-16). |
| N4 | 1 | CIP spray ball | 1-1/2 in | Tri-clamp | Top head | 80 | - | 1-1/2 in tri-clamp | 95 | CIPS-301, by tee at top head | Spray 1 of 2, about 17.5 gpm (TQ-12). |
| N5 | 1 | Spare | 1-1/2 in | Tri-clamp | Top head | 262 | - | 1-1/2 in tri-clamp | 275 | CIPS-301, by tee at top head | CHANGE of service: spray 2 of 2, opposite N4. No longer a spare (TQ-12). |
| N6 | 1 | Inoculum | 1-1/2 in | Tri-clamp | Top head | 235 | - | CHANGE: 1 in tri-clamp | 300 | SD-101 | Was 1-1/2 in. Seed line is 1 in, overhead from the west, steamed through before and after. |
| N7 | 1 | Medium / water fill | 2 in | Tri-clamp | Top head | 112 | - | CHANGE: 1-1/2 in tri-clamp | 250 | RO-301 | Was 2 in. Medium and RO line is 1-1/2 in, overhead from the west. |
| N8 | 1 | Acid addition | 3/4 in | Tri-clamp | Top head | 270 | - | 3/4 in tri-clamp | 270 | Acid tubing, no line number | Pump shelf is to the west. 3/8 in hose barb adapter by us, goes through the autoclave with bottle and tubing. |
| N9 | 1 | Base addition | 3/4 in | Tri-clamp | Top head | 292 | - | 3/4 in tri-clamp | 248 | Base tubing, no line number | As N8. |
| N10 | 1 | Antifoam addition | 3/4 in | Tri-clamp | Top head | 248 | - | 3/4 in tri-clamp | 292 | Antifoam tubing, no line number | As N8. |
| N11 | 1 | Foam probe | 1-1/2 in | Tri-clamp | Top head | 92 | - | 1-1/2 in tri-clamp | 80 | Foam probe, same as LSH-201 | 12 in rod, trim to fit. Kept away from the additions. |
| N12 | 1 | Vent pressure transmitter | 1-1/2 in | Tri-clamp | Top head | 210 | - | 1-1/2 in tri-clamp | 330 | Pressure transmitter, same as PT-201 | Flush diaphragm, -15 to 60 psig. Display and alarm only, not the cook timer (TQ-04). |
| S1 | 1 | pH probe | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 330 | 24 | 25 mm side port, G1-1/4 cap | 210 | pH probe, same as AE-201A | CHANGE: 12 in above BTL. 15° down, 120 mm insertion. Keep all side ports clear of baffles. |
| S2 | 1 | DO probe | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 345 | 24 | 25 mm side port, G1-1/4 cap | 195 | DO probe (duty), same as AE-201B | CHANGE: 12 in above BTL. 15° down, 120 mm insertion. |
| S3 | 1 | Temperature (RTD in well) | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 15 | 24 | 25 mm side port, G1-1/4 cap | 165 | RTD in well, same as TE-201A | CHANGE: 12 in above BTL. 120 mm well. |
| S4 | 1 | Spare probe port | 25 mm | Side port, G1-1/4 cap | Side shell, probe belt | 30 | 24 | 25 mm side port, G1-1/4 cap | 150 | DO probe (standby), same as AE-201C | CHANGE: 12 in above BTL. Second DO probe, not a spare. 15° down, 120 mm insertion. |
| S5 | 1 | Sample valve | 3/4 in | Tri-clamp | Side shell, probe belt | 0 | 24 | 3/4 in tri-clamp | 180 | Sample valve, same as XV-201 | CHANGE: 12 in above BTL. Steamable valve, reached from the aisle. |
| B1 | 1 | Bottom outlet, flush tank valve | 2 in | Tri-clamp | Bottom head, center | 0 | - | 2 in tri-clamp | 90 | HV-301 (harvest) and CIPR-301 (CIP return) | Valve outlet faces east. Both lines are 18 in above floor: keep outlet at or above that so it drains. Bottom RTD clamps on valve body. |
| J1 | 1 | Jacket supply (from valve cluster) | 1-1/2 in | FNPT | Side shell | 165 | 48 | 1-1/2 in FNPT | 15 | Your valve cluster: PS-301, GLS/GLR-301, CWS/CWR-301 | Cluster goes on the north side, at our headers. Steam in here at the top. |
| J2 | 1 | Jacket return (to valve cluster) | 1-1/2 in | FNPT | Bottom head | 195 | -6 | 1-1/2 in FNPT | 345 | Your valve cluster: CR-301, GLS/GLR-301, CWS/CWR-301 | Low point: condensate out, and air blow out to glycol return (TQ-02). |

**Sheet: Utility data**

| Utilities at the FV-301 tie-in points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Please give the conditions we will really see at the vessel, with your existing equipment running. Flow is what is left for FV-301, not the header total. |   |   |   |   |   |   |
| Utility | Pressure at tie-in | Temperature | Available to FV-301 | FV-301 peak demand | Tie-in size and connection | Customer remarks |
| Chilled glycol | 42 psig supply, 20 psig return | 45 °F supply | 8.9 ton on a 110 °F day, 45 gpm | 8.8 ton design: jacket 7.6 plus condenser about 1.2. About 22 gpm at 10 °F rise. | GLS-301 / GLR-301, 1-1/2 in FNPT, ball valve | 12.4 ton at 110 °F less 3.5 ton for FV-201 and seed lab. No room for extra margin. 30% propylene glycol. Condenser is 3 x FV-201. North wall, 72 in above floor. |
| Plant cooling water | 38 psig supply, 22 psig return | 88 °F worst day, about 70 °F in January | 60 ton, 60 gpm | About 51 ton at the start of cool-down, then falling | CWS-301 / CWR-301, 2 in FNPT, ball valve | First stage of cool-down only, to about 120 °F. We do not cook both tanks at once, so FV-201's 20 ton is not deducted. Closed loop, 40 mg/L chloride. North wall, 66 in above floor. |
| Plant steam | 35 psig | 279 °F, saturated | 450 lb/h | 450 lb/h maximum during heat-up, about 655 lb per full batch before losses | PS-301, 1-1/2 in FNPT, gate valve. Condensate CR-301, 1 in FNPT | 640 lb/h less 130 (FV-201) and 60 (CIP heater). PSV after PRV-12 is set at 50 psig. PS-301 at 84 in, CR-301 at 12 in above floor, gravity to condensate pot. |
| Process air | 60 psig after PCV-7 | 75 to 90 °F | 78.8 scfm (2,230 SLPM) | 63.6 scfm (1,800 SLPM at 70 °F, 14.7 psia) | PA-301, 1-1/2 in tri-clamp | 118 scfm less 21.2 (FV-201) and 18 (packaging). Up to 110 psig if PCV-7 fails, no relief valve after it. Oil-free, dried. North wall, 84 in above floor. |
| Instrument air | 90 psig | Ambient | Shares the 78.8 scfm above: about 15 scfm left at peak process air | Please give us your figure, including jacket air blow. Keep within 15 scfm. | No line run yet. Tell us the size you want at the valve cluster and we will run it. | Same compressor as process air. Dew point -40 °F. Regulate and relieve jacket blow air below 75 psig. |
| Electrical | 208Y/120 V, 3 ph, 4 wire, 60 Hz | - | 60 A 3-pole, 48 A continuous | Agitator 24 A (7.5 hp) or 31 A (10 hp), plus your panel loads. Please confirm the total. | Panel PP-2, positions 14-16-18 | NO 480 V in the building. Single feed to your panel. PP-2 is at the east end of the north wall; keep 3 ft clear in front. |
| CIP supply | 35 psig at hose end | Up to 170 °F | 35 gpm at hose end | 35 gpm total, two spray devices | CIPS-301, 1-1/2 in tri-clamp, 25 ft hose. Return CIPR-301, 2 in tri-clamp | Measured with the hose on. Tee at the top head is OK. Return pump 45 gpm, return line on the east side, 18 in above floor. |
| RO water / medium fill | 40 psig | 72 to 80 °F | 20 gpm from day tank | 20 gpm, about 20 min for a full batch | RO-301, 1-1/2 in tri-clamp | Medium is made up in MT-1 and pumped over on the same line. Overhead from the west, about 10 ft up. |

## Reply email to Bradley Dunn, Job 26-1147.docx

[Open the file](output/Reply%20email%20to%20Bradley%20Dunn%2C%20Job%2026-1147.docx) · Word document, 38 KB

**From:** Denise Burke

**To:** Bradley Dunn

**Cc:** Nicholas Rivera

**Subject:** RE: Job 26-1147, FV-301, technical queries

**Attachment:** 26-1147 TQ list Issue 1 - Calico Ridge response.xlsx

Bradley,

Your list is attached with all 16 items answered and the nozzle and utility tabs filled in. Fifteen are marked C and one is A (TQ-10, materials). These are the places where we are changing what you quoted. **For each row, please tell us what it does to the price and to the ship date,** up or down.

| **TQ**  | **You carried**                   | **We need**                                                                                                                                                             |
|---------|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 13      | 480 V                             | 208Y/120 V, 3 ph, 60 A feed. We have no 480 V in the building, so the VFD, motor and panel must all be 208 V.                                                           |
| 05, 15  | 7.5 hp, one-piece 84 in shaft     | 4.8 kW gassed at the impellers. Shaft in sections (42 in target) and impellers that come apart, because we have only 48 in clear above the flange.                      |
| 06      | No transfer rate                  | 100 mmol/L·h at 30% DO, 1,800 SLPM, 5 psig and 37 °C.                                                                                                                   |
| 01, 02  | 15 kW, cooling water only         | 26.8 kW, margin included. Glycol for the fermentation, cooling water then glycol for cool-down, plus steam: three services in the valve cluster, with an air blow-down. |
| 16      | 2 in disc, to the room            | Relief sized for 110 psig air if our regulator fails. N3 at 3 in, piped to our roof vent.                                                                               |
| 11      | Probe belt at 24 in, S4 spare     | Belt at 12 in, so the probes stay wet at 600 L. S4 takes a second DO probe.                                                                                             |
| 12      | One spray ball, 25 gpm            | Two spray devices, N4 and N5, 35 gpm total.                                                                                                                             |
| 04, 14  | Timer on pressure, Modbus TCP     | Timer on the lower of two temperatures. CompactLogix PLC on EtherNet/IP, linked to our Ignition SCADA.                                                                  |
| 03, 07  | 900 lb/h steam, 1,500 SLPM MFC    | 450 lb/h steam maximum. MFC 0 to 2,000 SLPM at 70 °F and 14.7 psia.                                                                                                     |
| 08, 09  | Sintered sparger, silicone        | Drilled ring sparger. Peroxide-cured EPDM gaskets and O-rings.                                                                                                          |
| Nozzles | 0° arbitrary, your standard sizes | 0° is plant north, and the tab gives the angle we want for each nozzle. N6 goes to 1 in and N7 to 1-1/2 in.                                                             |

Before the heads and agitator go on order, please also:

- Send us the revised total price and ship date, and wait for our OK on both.

- Confirm you will meet the transfer rate, and that 7.5 hp is enough after your seal and gearbox losses. If it is not, quote 10 hp.

- Tell us your instrument air flow and the line size you want. That line is not run yet.

We will look for all of this in Rev 0. If anything in the list is unclear, please call before you order.

Regards,

Denise Burke

Calico Ridge Microbials, LLC
