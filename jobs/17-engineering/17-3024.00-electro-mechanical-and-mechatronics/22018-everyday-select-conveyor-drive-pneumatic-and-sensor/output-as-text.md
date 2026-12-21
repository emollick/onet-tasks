# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## F-112\_26-014.xlsx

[Open the file](output/F-112_26-014.xlsx) · Excel workbook, 23 KB

**Sheet: Sizing**

| Fowl River Process Equipment, LLC |   |   |   |   |
|---|---|---|---|---|
| F-112 Component Selection: Sizing |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |
| Job no. | 26-014 |   |   |   |
| Customer | Bayou Coden Packing Co. |   |   |   |
| Machine | CV-310 Incline Carton Conveyor |   |   |   |
| Prepared by | Billy Castro |   |   |   |
| Date | 2026-01-14 |   |   |   |
| Blue = input from the source named. Black = calculated. |   |   |   |   |
| Quantity | Value | Unit | Formula or method | Source (document, section) |
| A. Conveyor gearmotor |   |   |   |   |
| Carton weight, maximum | 52 | lb | Input. Ten weighed on site at 51.1 to 52.0 lb | FS-26014 Rev B, 2; F-041, Conditions |
| Carton centers, belt full | 24 | in | Input | FS-26014 Rev B, 2; 26014-GA-01 Rev B, note 6 |
| Product load on belt, w | 26 | lb/ft | Carton weight / spacing in ft | ES-07 Rev 5, 2.1 |
| Belt weight with flights, b | 3.2 | lb/ft | Input | 26014-GA-01 Rev B, Conveyor Data |
| Level carrying length, Lh | 8 | ft | Lower 4 ft + upper 4 ft | 26014-GA-01 Rev B, elevation |
| Incline carrying length, Li | 20 | ft | Input | 26014-GA-01 Rev B, elevation |
| Total length, L | 28 | ft | Lh + Li | 26014-GA-01 Rev B, Conveyor Data (28 ft) |
| Incline angle, a | 20 | deg | Input | 26014-GA-01 Rev B, elevation |
| Friction, belt on wet UHMW carryway, f1 | 0.2 | - | Input | ES-07 Rev 5, 2.1 |
| Friction, belt on return rollers, f2 | 0.1 | - | Input | ES-07 Rev 5, 2.1 |
| Hold-down allowance, K | 1.1 | - | One concave bend with hold-down shoes | ES-07 Rev 5, 2.1; 26014-GA-01 Rev B, elevation |
| Belt pull, BP | 377.615 | lb | K x \[(w + b) f1 (Lh + Li cos a) + w Li sin a + b f2 L\] | ES-07 Rev 5, 2.1 |
| Drive sprocket pitch diameter | 6.47 | in | Input. 10 tooth, 2.00 in pitch | 26014-GA-01 Rev B, Conveyor Data |
| Running torque at head shaft | 1221.59 | lb-in | BP x pitch diameter / 2. Ramp is 3 s, so acceleration is ignored | ES-07 Rev 5, 2.2; FS-26014 Rev B, 2 |
| Top belt speed | 60 | ft/min | Input | FS-26014 Rev B, 2 |
| Head shaft speed at top belt speed | 35.4224 | rpm | Belt speed x 12 / (pi x pitch diameter) | Calculated |
| Running power | 0.6866 | hp | Torque x rpm / 63,025 | ES-07 Rev 5, 2.4 |
| Gear efficiency, Series HB | 0.94 | - | Input | Tensaw catalog p. 2 |
| Motor power required | 0.84 | hp | 1.15 x running hp / efficiency | ES-07 Rev 5, 2.4 |
| Motor power selected | 1 | hp | OK. At or above required. 0.75 hp is short | Tensaw catalog p. 2 |
| Gear ratio selected | 49.2 | : 1 | Ratio that puts 60 ft/min between 55 and 63 Hz. 43.1 gives 52 Hz, 56.0 gives 68 Hz | ES-07 Rev 5, 2.5; Tensaw catalog p. 2 |
| Drive frequency at top belt speed | 59.7526 | Hz | OK. Head rpm x ratio / 1,750 x 60. Limits 55 to 63 Hz | ES-07 Rev 5, 2.5 |
| Service factor required | 1.5 | - | Moderate shock, restarts loaded, 16 h/day (over 10) | ES-07 Rev 5, 2.3; FS-26014 Rev B, 2 |
| Gear unit rated torque required | 1832.38 | lb-in | Service factor x running torque | ES-07 Rev 5, 2.3 |
| HB3 rated output torque | 2650 | lb-in | OK. At or above required. HB2 is 1,480 lb-in, short | Tensaw catalog p. 2 |
| HB3 rated torque / running torque | 2.1693 | - | OK. At or above required service factor | ES-07 Rev 5, 2.3 |
| HB3 published service factor, 1.0 hp, 49.2 ratio | 1.59 | - | OK. At or above required. HB3 at 1.5 hp is 1.06, HB2 at 1.0 hp is 0.89 | ES-07 Rev 5, 2.3; Tensaw catalog p. 2 |
| Head shaft CL to platform | 26.5 | in | Input. Motor hangs below gear unit | 26014-GA-01 Rev B, Detail A |
| HB3 shaft CL to motor end, with brake | 21.4 | in | Input. HB2 18.9, HB4 25.6 | Tensaw catalog p. 2 |
| Clearance left under brake | 5.1 | in | OK. 3 in minimum. HB4 would leave 0.9 in | 26014-GA-01 Rev B, Detail A |
| B. Holding brake |   |   |   |   |
| Gravity pull on full incline | 177.851 | lb | w x Li x sin a. Friction and K left out | ES-07 Rev 5, 3.2 |
| Gravity torque at head shaft | 575.346 | lb-in | Gravity pull x pitch diameter / 2 | ES-07 Rev 5, 3.2 |
| Gravity torque at motor shaft | 0.9745 | lb-ft | Head shaft torque / gear ratio / 12. Gear losses ignored | ES-07 Rev 5, 3.2 |
| 2 x gravity torque at motor shaft | 1.949 | lb-ft | 2 x reflected gravity torque | ES-07 Rev 5, 3.2 |
| Motor full-load torque, 1.0 hp | 3 | lb-ft | Input | Tensaw catalog p. 2 |
| Brake static torque required | 3 | lb-ft | Larger of the two lines above. Full-load torque governs | ES-07 Rev 5, 3.2 |
| B04 brake static torque | 3.7 | lb-ft | OK. At or above required. B02 is 1.5 lb-ft, short. B04 fits the 143TC frame | Tensaw catalog p. 3 |
| C. Variable frequency drive |   |   |   |   |
| Site supply, 3 phase | 208 | V | Input. 206 to 208 V measured at MDP-2 | FS-26014 Rev B, 4; F-041, Electrical |
| Motor FLA at 208 V, 1.0 hp | 3.3 | A | Input. Use the 208 V column, not 230 V (3.0 A) | Tensaw catalog p. 2 |
| CX23-05 heavy-duty output current | 5 | A | OK. At or above motor FLA. CX23-03 is 3.0 A heavy duty, short (its 4.2 A is normal duty) | ES-07 Rev 5, 4.1; Tensaw catalog p. 5 |
| Motor cable run, CP-310 to GM-1 | 85 | ft | Input | 26014-GA-01 Rev B, Cable Runs; F-041, Electrical |
| Cable limit without output reactor | 150 | ft | OK. Shielded cable, 200-240 V model. No reactor needed | ES-07 Rev 5, 4.2; Tensaw catalog p. 5 |
| D. Cylinder |   |   |   |   |
| Push plate and moving hardware | 6 | lb | Input | FS-26014 Rev B, 5.3 |
| Total moving weight, extending | 58 | lb | Carton + plate and hardware | ES-07 Rev 5, 5.3 |
| Friction, carton on wet belt | 0.45 | - | Input | FS-26014 Rev B, 5.3 |
| Stroke, S | 22 | in | Input | FS-26014 Rev B, 5.3; 26014-GA-01 Rev B, Detail B |

… (48 more rows in the original file)

**Sheet: Selection**

| Fowl River Process Equipment, LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F-112 Component Selection: Selection |   |   |   |   |   |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |   |   |   |   |   |
| Job no. | 26-014 |   |   |   |   |   |   |   |   |
| Customer | Bayou Coden Packing Co. |   |   |   |   |   |   |   |   |
| Machine | CV-310 Incline Carton Conveyor |   |   |   |   |   |   |   |   |
| Prepared by | Billy Castro |   |   |   |   |   |   |   |   |
| Date | 2026-01-14 |   |   |   |   |   |   |   |   |
| Tag | Function | Spec section | Governing requirement | Required value | Manufacturer | Catalog number | Rated value | Environment OK (zone, IP, temp) | Why this one (next size down or alternate ruled out) |
| GM-1 | Conveyor gearmotor with spring-set brake | 5.1 | Full belt at 60 ft/min, loaded restart, 16 h/day. Brake holds a full incline with power off | Gear 1,832 lb-in<br>SF 1.50<br>Motor 0.84 hp<br>Brake 3.0 lb-ft<br>Length 23.5 in max | Halvorsen Drives | HB3-49.2-H23-1.0-2-B04D-W-L-M4 | Gear 2,650 lb-in<br>SF 1.59<br>Motor 1.0 hp<br>Brake 3.7 lb-ft<br>Length 21.4 in | Yes. Zone 2, -10 to 40 °F. Finish W motor and brake IP66. Lube L is H1, good to -31 °F | HB2 is short on torque (1,480 lb-in, SF 0.89). 0.75 hp is under 0.84 hp. HB3 at 1.5 hp drops to SF 1.06. HB4 leaves 0.9 in under the brake. Brake B02 is 1.5 lb-ft.<br>Finish P is IP55; finish S is 9 weeks, misses Feb 20. Lube F stops at +5 °F. Worm (HW) not allowed over 10 h/day.<br>H23 = 1-7/16 in … |
| VFD-1 | Conveyor drive | 5.2 | HD output current at or above motor FLA at 208 V. EtherNet/IP and dual-channel STO | 3.3 A heavy duty | Corriveau Drives | CX23-05-E | 5.0 A heavy duty | Yes. CP-310, IP20, 104 °F max inside; drive good to 122 °F | CX23-03-E is in stock but 3.0 A heavy duty; its 4.2 A is the fan and pump rating. -M has no STO or EtherNet/IP. -P is Profinet. CX21 is single-phase input. CX43 needs 380-480 V, not in the building. |
| CYL-1 | Reject pusher cylinder | 5.3 | Push 52 lb carton 22 in within 0.8 s at 70 psi. Stop it within cushion capacity | Force 93.3 lb<br>Cushion 10.6 ft-lb | Delacroix Fluid Power | SR150-2200-PMCW | Force 124 lb at 70 psi<br>Cushion 14.0 ft-lb | Yes. Zone 1, 40 to 90 °F. Stainless body, washdown seals with H1 grease, 0 to 160 °F | 1-1/4 in bore gives 86 lb at 70 psi and 8.0 ft-lb cushion, short on both. 2 in is larger than needed. AL150 is in stock but aluminum, not for caustic washdown. Bumpers (N) are good to 20 in/s; peak here is 41. Seals S use mineral grease.<br>M = magnetic piston for ZS-1, ZS-2.<br>With pivot bracket … |
| SV-1 | Pusher valve | 5.4 | Extend when energized, return by itself when coil power drops. 24 VDC | Cv 0.55 | Delacroix Fluid Power | VX2-52S-24D | Cv 0.90 | Yes. Inside VB-1, IP65, 40 to 90 °F; valve good for 15 to 120 °F | VX1 is Cv 0.32. VX3 is larger than needed. 52D stays where it is and 53C stops mid-stroke when power drops. 120A is the wrong coil. DIN connector comes with the valve, no cordset to buy. |
| PE-1 | Carton at pusher | 5.5 | Polarized retro for glossy, film-banded cartons. PNP. Excess gain 10 at 24 in | Excess gain 10 | Norvane Sensing | SS18-PR-P6 | Excess gain 27 at 2 ft | Yes. Zone 1. IP69K, 316 stainless<br>-4 to 140 °F | QX30-PR-P is ABS, IP67. SS18-R-P6 is not polarized. SS18-D-P6 drops to gain 0.6 at 2 ft. SS18-PR-N6 is NPN. Through-beam needs wiring both sides.<br>Set dark operate so output is on when blocked.<br>With reflector RF-69 (RF-3 is IP67), cordset WD12-4-5M. |
| PE-2 | Discharge full or jam | 5.5 | Through-beam, heated lenses both ends. PNP. Excess gain 50 at 36 in | Excess gain 50 | Norvane Sensing | LT30-EH (emitter)<br>LT30-R-PH (receiver) | Excess gain over 1,000 at 3 ft | Yes. Zone 2. IP67<br>-40 to 140 °F | LT30-E and LT30-R-P are in stock but unheated. SS18 through-beam stops at -4 °F.<br>With low-temp cordsets LT12-4-5M (emitter), LT12-4-2M (receiver). WD12 cordsets stop at -4 °F. |
| PX-1 | Tail shaft turning | 5.5 | Read 304 stainless flag at 5.5 mm. M18 body. PNP | 5.5 mm | Norvane Sensing | IX18N12-P6 | 6.8 mm on 304 | Yes. Zone 1. IP69K, 316 stainless<br>-13 to 176 °F | IX18F8-P6 gives 4.5 mm on 304 and IX18F5-P6 gives 2.8 mm. IX30F15-P6 does not fit the 18 mm hole. IX18N12-P is brass, IP67. IX18N12-N6 is NPN.<br>With cordset WD12-4-5M. |
| ZS-1 | CYL-1 retracted | 5.5 | Solid-state PNP switch clamped to the cylinder body | Solid-state, PNP, IP69K | Delacroix Fluid Power | CS-P3-69 | Solid-state, PNP, 100 mA, IP69K | Yes. Zone 1. IP69K, 316 stainless<br>15 to 176 °F | CS-P3 is IP67. CS-R2 is a reed switch. CS-N3-69 is NPN.<br>With band clamp BC-150, cordset WD8-3-5M (11 ft needed; 2 m is 6.6 ft). |
| ZS-2 | CYL-1 extended | 5.5 | Solid-state PNP switch clamped to the cylinder body | Solid-state, PNP, IP69K | Delacroix Fluid Power | CS-P3-69 | Solid-state, PNP, 100 mA, IP69K | Yes. Zone 1. IP69K, 316 stainless<br>15 to 176 °F | Same as ZS-1.<br>With band clamp BC-150, cordset WD8-3-5M (13 ft needed; 2 m is 6.6 ft). |
| PS-1 | 24 VDC supply | 5.6 | 3.695 A continuous, at most 80% of rated output. 120 V feed | 4.62 A | Maddox Power | DP24-50 | 5 A (74% loaded) | Yes. CP-310, IP20, 104 °F max inside; full output to 122 °F | DP24-25 is 2.5 A. DP24-100 is larger than needed. DP24-200 and DP24-100-3 do not run on 120 V. |

**Sheet: Order List**

| Fowl River Process Equipment, LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F-112 Component Selection: Order List |   |   |   |   |   |   |   |   |   |
| Form F-112 Rev 4 |   |   |   |   |   |   |   |   |   |
| Job no. | 26-014 |   | Supplier | Tensaw Motion &amp; Fluid Power Supply, Arjun Abebe |   |   |   |   |   |
| Customer | Bayou Coden Packing Co. |   | Quote no. | TQ-26-0117 |   |   |   |   |   |
| Machine | CV-310 Incline Carton Conveyor |   | PO date | 2026-01-20 |   |   |   |   |   |
| Prepared by | Billy Castro |   | Needed on floor | 2026-02-20 |   |   |   |   |   |
| Date | 2026-01-14 |   |   |   |   |   |   |   |   |
| Line | Tag | Mfr | Catalog number | Description | Qty | Net each | Extended | Lead, wk | Dock date |
| 1 | GM-1 | Halvorsen | HB3-49.2-H23-1.0-2-B04D-W-L-M4 | Gearmotor HB3, 49.2:1, 1-7/16 in hollow bore, 1.0 hp, 208 V, brake B04 24 VDC, washdown finish IP66, H1 low-temp lube, motor down. Quote lines 4, 10, 13, 16, 17 (1246.00 + 264.00 + 176.00 + 62.00 + 0.00) | 1 | 1748 | 1748 | 3 | 2026-02-10 |
| 2 | GM-1 | Halvorsen | TA-HB3 | Torque arm kit, HB3, zinc rod with rubber bushings. Quote line 19 | 1 | 78 | 78 | 0 | 2026-01-21 |
| 3 | VFD-1 | Corriveau | CX23-05-E | VFD, 200-240 V 3 ph input, EtherNet/IP, STO, IP20. Quote line 33 | 1 | 321 | 321 | 2 | 2026-02-03 |
| 4 | CYL-1 | Delacroix | SR150-2200-PMCW | Cylinder SR, 1-1/2 in bore x 22 in stroke, rear pivot, magnetic piston, adjustable cushions, washdown seals with H1 grease. Quote lines 42, 45, 46, 47 (192.90 + 14.00 + 32.00 + 27.50) | 1 | 266.4 | 266.4 | 3 | 2026-02-10 |
| 5 | CYL-1 | Delacroix | PB-150 | Pivot bracket with pin, stainless, SR 1-1/2 in bore. Quote line 52 | 1 | 24.25 | 24.25 | 0 | 2026-01-21 |
| 6 | CYL-1 | Delacroix | RC-43 | Rod clevis with pin, stainless, 7/16-20. Quote line 56 | 1 | 16.85 | 16.85 | 0 | 2026-01-21 |
| 7 | SV-1 | Delacroix | VX2-52S-24D | Solenoid valve, 1/4 NPT, 5/2 single solenoid, spring return, 24 VDC. Quote line 59 | 1 | 78.4 | 78.4 | 0 | 2026-01-21 |
| 8 | PE-1 | Norvane | SS18-PR-P6 | Polarized retro, M18 316 SS, PNP, IP69K. Quote line 73 | 1 | 118.5 | 118.5 | 0 | 2026-01-21 |
| 9 | PE-1 | Norvane | RF-69 | Reflector, chemical-resistant, IP69K. Quote line 86 | 1 | 29.4 | 29.4 | 0 | 2026-01-21 |
| 10 | PE-1, PX-1 | Norvane | WD12-4-5M | Cordset, M12 4-pin, 5 m, washdown TPE, IP69K. Quote line 97 | 2 | 26.3 | 52.6 | 0 | 2026-01-21 |
| 11 | PE-2 emitter | Norvane | LT30-EH | Through-beam emitter, heated lens, M30, -40 °F. Quote line 83 | 1 | 188 | 188 | 4 | 2026-02-17 |
| 12 | PE-2 receiver | Norvane | LT30-R-PH | Through-beam receiver, heated lens, M30, PNP, -40 °F. Quote line 84 | 1 | 204 | 204 | 4 | 2026-02-17 |
| 13 | PE-2 emitter | Norvane | LT12-4-5M | Cordset, M12 4-pin, 5 m, low-temp PUR, -40 °F. Quote line 100 | 1 | 23.1 | 23.1 | 0 | 2026-01-21 |
| 14 | PE-2 receiver | Norvane | LT12-4-2M | Cordset, M12 4-pin, 2 m, low-temp PUR, -40 °F. Quote line 99 | 1 | 17.4 | 17.4 | 0 | 2026-01-21 |
| 15 | PX-1 | Norvane | IX18N12-P6 | Inductive, M18 non-flush 12 mm, PNP, 316 SS, IP69K. Quote line 90 | 1 | 88.6 | 88.6 | 0 | 2026-01-21 |
| 16 | ZS-1, ZS-2 | Delacroix | CS-P3-69 | Cylinder switch, PNP NO, M8, 316 SS, IP69K. Quote line 65 | 2 | 41.3 | 82.6 | 0 | 2026-01-21 |
| 17 | ZS-1, ZS-2 | Delacroix | BC-150 | Switch band clamp, stainless, 1-1/2 in bore. Quote line 70 | 2 | 5.95 | 11.9 | 0 | 2026-01-21 |
| 18 | ZS-1, ZS-2 | Norvane | WD8-3-5M | Cordset, M8 3-pin, 5 m, washdown TPE, IP69K. Quote line 95 | 2 | 24.6 | 49.2 | 0 | 2026-01-21 |
| 19 | PS-1 | Maddox | DP24-50 | Power supply 24 VDC 5 A, 85-264 VAC. Quote line 103 | 1 | 71.8 | 71.8 | 0 | 2026-01-21 |
|   |   |   |   |   |   | Total | 3470 |   |   |
