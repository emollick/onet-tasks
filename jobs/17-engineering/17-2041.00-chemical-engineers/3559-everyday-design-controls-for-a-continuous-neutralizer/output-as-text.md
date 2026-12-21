# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PID-201\_RevA\_Unit200.pdf

[Open the file](output/PID-201_RevA_Unit200.pdf) · PDF, 19 KB

```
T-101
ACETIC ACID
(EXISTING)
T-102
45% KOH
(EXISTING)
T-210
50% KAc PRODUCT
(EXISTING)
P-201
P-202
P-204
METERING
P-203
N-201
NEUTRALIZER, 130 °F
NORMAL LEVEL 46.7 in.
OVERFLOW 66 in.
EDUCTOR
E-201
BFP
STRAINER
PSV-203
M
FV-204
LF-030, 1/2"
FC
A
XV
S
A
ZSO
ZSC-204
XV-204
BV-050-SR
FC
COR
FV-201
GV-20, 3/4"
FC
A
XV
S
A
ZSO
ZSC-201
XV-201
BV-100-SR
FC
M
FV-202
GV-30, 3/4"
FC
A
XV
S
A
ZSO
ZSC-202
XV-202
BV-100-SR
FC
MEASURED ACID FLOW
FT
204
FIC
204
FY
204
FT
201
FIC
201
FY
201
FT
202
FIC
202
FY
202
TT
201
HIC
200
PRODUCT RATE
6
6
5
AIC
208
A
FROM AY-208
XV
S
A
ZSO
ZSC-203
XV-203
BV-050-SR
FC
FY
203
SC
203
HS
P-201
A
6
HS
P-202
A
6
HS
P-204
A
6
LSHH
205
3
LT
205
LIC
205
3
4
TT
207A
TT
207B
2
TIC
207
M
FT
209
1
HS
P-203
1
D
AE
FLOW CELL
AT
206
TT
206
AY
206
AIC
206
8
pH AT 77 °F
COR
FT
208
DT
208
TT
208
AY
208
A
TO AIC-208
LV-205
GV-75, 1"
FC
B
TV-207
GV-300, 1-1/2"
FO
C
YS
305
7
P-305 RUNNING (EXISTING PUMP)
HS
200
10
E-STOP, LCP-200 DOOR
CITY WATER
1/2"-WA-L204-316SS
1"-AA-L201-316SS
HEAT TRACED AND INSULATED
1"-KH-L202-316SS
1/2"-KH-L203-316SS
1/2"-KH-L203-316SS
2"-VT-L209-PVC
VENT TO
SCRUBBER S-210
2"-KA-L205-316SS
2"-KA-L206-316SS
2"-KA-L207-316SS
1"-KA-L208-316SS
1-1/2"-CW-L211-CS
1-1/2"-CW-L212-CS
CWS
CWR
1" pH LOOP
LEGEND
FT
201
Field instrument
FIC
201
Function in LCP-200
6
Number: starts that trip
A
Letter: acted on by that shutoff group
A feeds off   B product shut
C full cooling   D recirc off
Trips 1 to 10 are in the workbook, sheet Alarms and trips
Process line
Electric signal
Link inside the PLC
Trip link
FC fails closed   FO fails open
S 24 VDC solenoid   COR Coriolis   M magmeter
BFP backflow preventer
Manual valve
Check valve
NOTES
1. Equipment and line numbers are from PFD-201 Rev B. Data are in DB-201 Rev B. Settings, ranges and specs are in the Unit 200 control design workbook.
2. Line L201: use the Coriolis meter shown. Glacial acid does not conduct and a magmeter will not read it.
3. The pH loop takes off upstream of E-201 and the L203 tie-in. Set the flow cell below tank level so the probe stays wet. Add rinse and drain connections.
4. TT-207A and B are two elements in one thermowell in the tank, at 10 in. Do not move them to the recirc line.
5. FT-209 is upstream of the L203 tie-in. FT-208 is upstream of LV-205 so it stays full.
6. LT-205 uses the spare 3 in. top nozzle, LSHH-205 the spare 1-1/2 in. top nozzle.
7. TV-207 fails open. All other control and shutoff valves fail closed.
8. HS at each pump stands for run command, running contact and overload (P-204: fault) contact. Trip 9, failed instrument, is not marked.
9. Added to PFD-201: pH loop, PSV-203, backflow preventer, strainer, check and block valves, and the L205 and cooling water line codes. Other manual valves,
    drains and local gauges are still to be added by piping.
10. FIC-202 also pays back KOH shortfall from acid flow changes (workbook, sheet Math, step 6).
POND RIVER CHEMICAL CO.   CALHOUN, KENTUCKY
UNIT 200 CONTINUOUS NEUTRALIZER - P&ID
DRAWN
CHECKED
APPROVED
DWG PID-201   REV A   07/20/2026   ISSUED FOR REVIEW
SCALE: NONE   11 x 17
```

## Unit200\_control\_design\_RevA.xlsx

[Open the file](output/Unit200_control_design_RevA.xlsx) · Excel workbook, 158 KB

**Sheet: Summary**

| Unit 200 continuous neutralizer: control design for LCP-200 |   |   |
|---|---|---|
| Pond River Chemical Co., Calhoun, Kentucky. Rev A, 07/20/2026, issued for review. Goes with P&amp;ID PID-201 Rev A. Panel quote AQ-2641. |   |   |
| Where each item on the panel list is |   |   |
| Sheet | What is in it | What it says |
| Instruments | Tag, service, type, range, units, signal and purchase spec | 13 transmitter signals, 1 level switch, 5 control valves, 4 on-off valves |
| IO list | Every point, with spares | Discrete inputs are over the quote: 19 needed, 16 quoted. Add one 16-point DI card, \$310. Everything else fits. |
| Control valves | Flow, pressure drop, Cv, trim, percent open, fail position, order list | GV-20 acid, GV-30 KOH, LF-030 water, GV-75 product, GV-300 cooling water. All 71 to 77% open at normal rate and under 80% at maximum. |
| Loops | What each loop measures and moves, setpoint, action, ties | Product rate sets acid. KOH and water follow measured acid flow. Main KOH carries 98%, the trim pump does the last 2% on pH. |
| Math | Formulas to program, with a live worked example | Ratio, density to percent, pH to 77 °F, KOH gpm, trim speed, water |
| Tuning | Gain and reset from the June step tests | pH 1.5 / 34 min. Strength 6.0 / 28 min. Temperature 5.5 / 7.2 min. |
| Alarms and trips | Settings, delays, what each trip shuts off, start and stop steps | 10 trips, 4 shutoff groups |
| Step data | Logger data and the fitted curves behind the tuning |   |
| Design decisions worth knowing before you read the rest |   |   |
| Decision | Why | Source |
| Two KOH streams, not one valve | In runs P-02 and P-03 one valve on pH swung the whole window. The window (pH 10 to 11) is only about 0.16% of the KOH flow wide. | PR-26-03 section 3; LR-26-014 sheet 1 |
| KOH ratio is corrected for each lot | The last 8 loads ran 44.7 to 45.6%. Uncorrected, that is a 1% ratio error either way, and 0.5% is enough to put pH out of the window for about half an hour. The pilot used one drum lot, so it never saw this. The ratio at 45.0% is 2.068 lb per lb acid, not the 2.064 measured with 45.1% KOH. | LR-26-014 sheets 1 and 5; simulation on Tuning sheet |
| Coriolis meter on acid | Glacial acid does not conduct, so a magmeter reads nothing. | PR-26-03 section 3 |
| Temperature control and trip from the tank thermowell | When P-203 stops, a probe on the recirc line sees nothing. The pilot tank rose 13 °F in 3 minutes. | PR-26-03, run P-07 |
| pH probe upstream of the KOH trim tie-in and of E-201 | It sees mixed tank product at tank temperature. After the tie-in it would read raw KOH. | PFD-201 note 4 |
| pH is controlled at 77 °F terms, setpoint 10.50 | The product reads 0.34 lower at 130 °F than on the bench. A raw setpoint of 10.5 would make product at 10.84. | LR-26-014 sheet 3 |
| Radar level, not differential pressure | The pilot DP cell shifted 2 in. between water and product. | PR-26-03 section 3 |
| Cooling valve fails open, all others fail closed | Losing air or power stops the heat and keeps the cooling. |   |
| Assumptions to confirm |   |   |
| Item | What I assumed | What changes if it is wrong |
| Trip on pH outside 10.0 to 11.0 | Feeds and product draw stop after 3 minutes, because there is no line to send off-spec product anywhere but T-210. | If T-210 can absorb short excursions, make it an alarm only and the unit will trip less. |
| P-203 suction nozzle | At the tank bottom, as PFD-201 draws it. Low-low trip at 20 in. leaves 8 in. over the 12 in. P-203 needs. | Raise the low-low trip by the nozzle height. |
| Eductor and thermowell | Both covered at 20 in. The thermowell nozzle is at 10 in. The eductor height is not in DB-201. | Raise the low-low trip above the eductor. |
| P-204 relief | Has none of its own, so PSV-203 is shown. A metering pump against a closed XV-203 will overpressure the line. | Delete PSV-203 if the pump has a built-in relief. |
| L205 material | 316SS like the rest of the product piping. PFD-201 leaves it off the line number. |   |
| Panel card sizes | The quoted I/O is made of the same cards as the add-on prices (8 AI, 4 AO, 16 DI, 16 DO). That uses 6 of 8 slots, 7 with the added card. | Audubon to confirm. |
| Loss of PLC power | Outputs drop out, so valves go to fail position and pumps stop. | Audubon to confirm on checkout. |
| Yellow cells are inputs you can change. Values worked from them are live formulas. Vendor-neutral specs are given for instruments, since no instrument quotes were supplied. |   |   |

**Sheet: Instruments**

| Instrument list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All outdoors under canopy: NEMA 4X, -20 to 120 °F ambient, general purpose area. Wetted parts 316SS unless noted. |   |   |   |   |   |   |   |   |
| Tag | Service | Type | Range | Units | Signal | Normal (3,000 / 6,000 / 6,600 lb/h) | Location | Specification |
| FT-201 | Acetic acid to N-201, mass flow | Coriolis, 1/2 in. | 0 to 2,500 | lb/h | 4-20 mA, 4-wire, HART | 921 / 1,841 / 2,025 | L201, before FV-201 | Not a magmeter: acid does not conduct. 316L tubes, ±0.1% of rate from 900 lb/h up, loss under 1 psi at 2,025 lb/h. 24 VDC, remote or integral transmitter with two 4-20 mA outputs. Mount to self-drain. Heat trace and insulate with the line (acid freezes at 61 °F); housing rated for tracing. Ends to … |
| TT-201 | Acid temperature at the meter | Second output of FT-201 | 0 to 200 | °F | 4-20 mA | 85 | Same device as FT-201 | No separate purchase. Order FT-201 with the second output set to temperature. Guards against freezing. |
| FT-202 | Main 45% KOH to N-201, flow | Magnetic, 1/2 in. | 0 to 8 | gpm | 4-20 mA, 4-wire, HART | 2.57 / 5.14 / 5.66 | L202, before FV-202 | Short 1/2 in. tube in the 1 in. line for 3 to 6 ft/s. PFA liner, Hastelloy C-276 electrodes and ground rings (no tantalum, KOH attacks it). ±0.25% of rate, repeatability 0.1%. 24 VDC. Vertical up-flow or otherwise kept full. |
| FT-204 | City water to N-201, flow | Magnetic, DN8 (5/16 in.) | 0 to 1.5 | gpm | 4-20 mA, 4-wire, HART | 0.35 / 0.70 / 0.77 | L204, before FV-204 | Small bore is needed for this flow: 1.4 to 3.2 ft/s in DN8, only 0.4 ft/s at minimum in 1/2 in. PFA liner, 316SS or Hastelloy C electrodes. ±0.5% of rate. 24 VDC. Freeze protect. |
| LT-205 | N-201 level | Non-contact radar, 80 GHz | 0 to 72 | in. from tank bottom | 4-20 mA, 2-wire, HART | 46.7 | N-201 spare 3 in. top nozzle | Not DP: density shifts it. Not a guided probe: product crusts on it. 3 in. Class 150 flange, flush PTFE lens, 316L, ±0.1 in. Set for agitated surface with light foam. Beam clear of the feed streams and eductor plume. Zero at inside tank bottom. |
| LSHH-205 | N-201 high-high level, independent of LT-205 | Vibrating fork switch | Trips at 61 | in. from tank bottom | Dry contact, opens on high level or power loss | Dry, contact closed | N-201 spare 1-1/2 in. top nozzle | 316L fork, polished or PFA coated, extended to switch at 61 in. (5 in. below overflow). Fork length from nozzle height, to be measured. 24 VDC supply, relay output. |
| AE/AT-206 | Product pH | pH probe and transmitter | 0 to 14 | pH | 4-20 mA, 4-wire, HART | 10.16 inline (10.50 at 77 °F) | 1 in. slipstream, P-203 discharge back to suction | High-pH (low sodium error) glass, double junction, built-in Pt1000, automatic temperature compensation ON, rated 170 °F or more at 50 psig. Flow cell with two block valves, rinse and drain connections, set below tank level so the probe stays wet when the unit is down. 24 VDC transmitter, two … |
| TT-206 | Temperature at the pH probe | Second output of AT-206 | 0 to 200 | °F | 4-20 mA | 130 | Same device as AT-206 | No separate purchase. Used for the 77 °F correction. |
| TE/TT-207A | N-201 temperature, control and trip | Pt100 RTD and transmitter | 50 to 200 | °F | 4-20 mA, 2-wire, HART | 130 | N-201 side nozzle, 1 in., at 10 in. | One duplex Class A Pt100, spring loaded, in one 316SS thermowell with at least 6 in. in the liquid. Stepped tip for fast response. Two separate head or field transmitters, ±0.3 °F. In the tank, not on the recirc line. |
| TE/TT-207B | N-201 temperature, trip | Second element, same well | 50 to 200 | °F | 4-20 mA, 2-wire, HART | 130 | Same well as 207A | As TT-207A. Set both transmitters to drive low (under 3.6 mA) on sensor failure, so a broken element reads as a fault and not as 145 °F. |
| FT-208 | Product to T-210, mass flow | Coriolis, 1 in. | 0 to 8,000 | lb/h | 4-20 mA, 4-wire, HART | 3,000 / 6,000 / 6,600 | L208, before LV-205 | 316L, density accuracy ±0.0005 g/cm3 (about 0.1 wt%), flow ±0.1%. 24 VDC. Must have three 4-20 mA outputs: flow, density, temperature. Upstream of LV-205 so it stays full. Insulate. Flush connection each side. |
| DT-208 | Product density at line temperature | Second output of FT-208 | 1.200 to 1.320 | g/cm3 | 4-20 mA | 1.258 at 130 °F | Same device as FT-208 | No separate purchase. Send live density, not the meter's own "corrected" density. |
| TT-208 | Product temperature at the meter | Third output of FT-208 | 0 to 200 | °F | 4-20 mA | 130 | Same device as FT-208 | No separate purchase. Used in the density to percent formula. |
| FT-209 | Recirculation flow | Magnetic, 2 in. | 0 to 120 | gpm | 4-20 mA, 4-wire, HART | 75 | L207, after E-201 and before the L203 tie-in | Line size (7.2 ft/s). PFA liner, Hastelloy C electrodes. ±0.5%. 24 VDC. Catches a blocked line or lost suction that the P-203 running contact does not. |
| FV-201 | Acetic acid control valve | Globe, GV-20, 3/4 in. | 0 to 100 | % open | 4-20 mA | 53 / 72 / 75 | L201 | See Control valves sheet. Air to open, fails closed. Positioner included. |
| FV-202 | Main KOH control valve | Globe, GV-30, 3/4 in. | 0 to 100 | % open | 4-20 mA | 57 / 76 / 79 | L202 | Air to open, fails closed. |
| FV-204 | City water control valve | Globe, LF-030, 1/2 in. | 0 to 100 | % open | 4-20 mA | 53 / 71 / 73 | L204 | Air to open, fails closed. Strainer, 100 mesh, upstream: the trim is very small. |
| LV-205 | Product control valve | Globe, GV-75, 1 in. | 0 to 100 | % open | 4-20 mA | 52 / 72 / 75 | L208 | Air to open, fails closed. |
| TV-207 | Cooling water control valve | Globe, GV-300, 1-1/2 in., carbon steel body | 0 to 100 | % open | 4-20 mA, reversed | 41 / 72 / 80 | L212, return side | Air to close, fails open. 20 mA = closed, 4 mA = open. |
| SC-203 | P-204 KOH trim pump speed | On the P-204 drive (on order) | 0 to 15 | gph | 4-20 mA | 3.1 / 6.3 / 6.9 | P-204 | Supplied with P-204. Linear from zero. |
| XV-201 | Acid shutoff | BV-100-SR ball, 1 in. | Open / closed |   | 24 VDC solenoid; ZSO-201, ZSC-201 contacts | Open | L201, at N-201 | Fails closed. Open and closed limit switches included. Same for all four. |
| XV-202 | Main KOH shutoff | BV-100-SR ball, 1 in. | Open / closed |   | 24 VDC solenoid; ZSO-202, ZSC-202 | Open | L202, at N-201 | Fails closed. |
| XV-203 | KOH trim shutoff | BV-050-SR ball, 1/2 in. | Open / closed |   | 24 VDC solenoid; ZSO-203, ZSC-203 | Open | L203 | Fails closed. |
| XV-204 | City water shutoff | BV-050-SR ball, 1/2 in. | Open / closed |   | 24 VDC solenoid; ZSO-204, ZSC-204 | Open | L204 | Fails closed. Needed because the water header stays live when the unit is down. |
| PSV-203 | P-204 discharge relief | Spring relief valve, 1/2 in. |   |   | None | Closed | P-204 discharge back to suction | 316SS, PTFE or EPDM soft goods for 45% KOH. Set below the P-204 casing and L203 rating (not in DB-201). Leave out if P-204 has a built-in relief. |
| HS P-201 to P-204 | Pump start/stop and status | Existing starters (P-201 to P-203); P-204 drive |   |   | Run command out; running and overload (P-204: fault) contacts in |   | MCC / P-204 drive | P-203 runs on 120 V command like P-201 and P-202. |
| YS-305 | Cooling tower pump P-305 running | Existing starter contact |   |   | Dry contact | Closed | MCC | Wire to LCP-200. |
| HS-200 | Emergency stop | In AQ-2641 |   |   | Hardwired, one contact to PLC |   | LCP-200 door | Drops pump starters and XV solenoids directly. |
| Option on FT-202: the magmeter is what the pilot proved and it meets the need once the lot strength is entered. A 1/2 in. Coriolis would read KOH mass directly and flag a wrong lot entry from density, and would use one more analog input (3 are spare). |   |   |   |   |   |   |   |   |

**Sheet: IO list**

| I/O list, LCP-200 |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted against quote AQ-2641, July 2, 2026. |   |   |   |   |   |
| Type | Quoted | Used | Spare | Cards to add | Comment |
| AI | 16 | 13 | 3 | 0 | Fits. 3 spare. |
| AO | 8 | 6 | 2 | 0 | Fits. 2 spare. |
| DI | 16 | 19 | 13 | 1 | OVER THE QUOTE by 3. Cause: two limit switches on each of four shutoff valves, and the high-high level switch. Audubon to add one 16-point card, \$310 (AQ-2641 to \$32,160). |
| DO | 16 | 10 | 6 | 0 | Fits. Horn and light counted here. |
| Slots | 8 | 7 | 1 |   | Assumes 8 AI, 4 AO, 16 DI, 16 DO per card. |
| Point | Tag | Service | Range / state | Signal | Loop or note |
| AI-01 | FT-201 | Acid mass flow | 0-2,500 lb/h | 4-20 mA, 4-wire | FIC-201, FY-202, FY-203, FY-204, trips 5, 6, 9 |
| AI-02 | TT-201 | Acid temperature | 0-200 °F | 4-20 mA, 4-wire, same device as FT-201 | Alarm, start permissive |
| AI-03 | FT-202 | Main KOH flow | 0-8 gpm | 4-20 mA, 4-wire | FIC-202, trips 5, 6, 9 |
| AI-04 | FT-204 | City water flow | 0-1.5 gpm | 4-20 mA, 4-wire | FIC-204 |
| AI-05 | LT-205 | N-201 level | 0-72 in. | 4-20 mA, 2-wire, loop powered | LIC-205, trips 3, 4, 9 |
| AI-06 | AT-206 | Product pH, inline | 0-14 pH | 4-20 mA, 4-wire | AY-206, AIC-206, trips 8, 9 |
| AI-07 | TT-206 | Temperature at pH probe | 0-200 °F | 4-20 mA, 4-wire, same device as AT-206 | AY-206 |
| AI-08 | TT-207A | N-201 temperature A | 50-200 °F | 4-20 mA, 2-wire, loop powered | TIC-207, trips 2, 9 |
| AI-09 | TT-207B | N-201 temperature B | 50-200 °F | 4-20 mA, 2-wire, loop powered | Trips 2, 9; backup to TIC-207 |
| AI-10 | FT-208 | Product mass flow | 0-8,000 lb/h | 4-20 mA, 4-wire | Enables AIC-208; totals |
| AI-11 | DT-208 | Product density | 1.200-1.320 g/cm3 | 4-20 mA, 4-wire, same device as FT-208 | AY-208, AIC-208 |
| AI-12 | TT-208 | Product temperature | 0-200 °F | 4-20 mA, 4-wire, same device as FT-208 | AY-208 |
| AI-13 | FT-209 | Recirculation flow | 0-120 gpm | 4-20 mA, 4-wire | Trips 1, 9 |
| AO-01 | FV-201 | Acid valve | 4 mA closed, 20 mA open | 4-20 mA | FIC-201 |
| AO-02 | FV-202 | Main KOH valve | 4 mA closed, 20 mA open | 4-20 mA | FIC-202 |
| AO-03 | FV-204 | City water valve | 4 mA closed, 20 mA open | 4-20 mA | FIC-204 |
| AO-04 | LV-205 | Product valve | 4 mA closed, 20 mA open | 4-20 mA | LIC-205 |
| AO-05 | TV-207 | Cooling water valve | 4 mA open, 20 mA closed | 4-20 mA | TIC-207. Reverse the output block so the screen shows percent open. |
| AO-06 | SC-203 | P-204 speed | 0-15 gph | 4-20 mA | FY-203 |
| DI-01 | P-201 RUN | P-201 running | Closed = running | 24 VDC dry contact | Trip 6 |
| DI-02 | P-201 OL | P-201 overload | Open = tripped (confirm at MCC) | 24 VDC dry contact | Trip 6 |
| DI-03 | P-202 RUN | P-202 running | Closed = running | 24 VDC dry contact | Trip 6 |
| DI-04 | P-202 OL | P-202 overload | Open = tripped (confirm at MCC) | 24 VDC dry contact | Trip 6 |
| DI-05 | P-203 RUN | P-203 running | Closed = running | 24 VDC dry contact | Trip 1 |
| DI-06 | P-203 OL | P-203 overload | Open = tripped (confirm at MCC) | 24 VDC dry contact | Trip 1 |
| DI-07 | P-204 RUN | P-204 running | Closed = running | 24 VDC dry contact | Trip 6 |
| DI-08 | P-204 FLT | P-204 drive fault | Open = fault (confirm with drive) | 24 VDC dry contact | Trip 6 |
| DI-09 | YS-305 | P-305 running | Closed = running | 24 VDC dry contact | Trip 7 |
| DI-10 | HS-200 | Emergency stop pressed | Open = stop | 24 VDC dry contact | Trip 10 |
| DI-11 | ZSO-201 | XV-201 open | Closed = open position | 24 VDC dry contact | Trip 6 |
| DI-12 | ZSC-201 | XV-201 closed | Closed = shut position | 24 VDC dry contact | Trip 6 |
| DI-13 | ZSO-202 | XV-202 open | Closed = open position | 24 VDC dry contact | Trip 6 |
| DI-14 | ZSC-202 | XV-202 closed | Closed = shut position | 24 VDC dry contact | Trip 6 |
| DI-15 | ZSO-203 | XV-203 open | Closed = open position | 24 VDC dry contact | Trip 6 |
| DI-16 | ZSC-203 | XV-203 closed | Closed = shut position | 24 VDC dry contact | Trip 6 |
| DI-17 | ZSO-204 | XV-204 open | Closed = open position | 24 VDC dry contact | Trip 6 |
| DI-18 | ZSC-204 | XV-204 closed | Closed = shut position | 24 VDC dry contact | Trip 6 |
| DI-19 | LSHH-205 | N-201 high-high level switch | Open = high level | 24 VDC dry contact | Trip 3 |
| DO-01 | P-201 CMD | P-201 run command | 120 VAC to starter | Relay | Group A |
| DO-02 | P-202 CMD | P-202 run command | 120 VAC to starter | Relay | Group A |
| DO-03 | P-203 CMD | P-203 run command | 120 VAC to starter | Relay | Group D |
| DO-04 | P-204 CMD | P-204 run command | Contact to drive | Relay | Group A |
| DO-05 | XY-201 | XV-201 solenoid | 24 VDC, energize to open | Relay | Group A |
| DO-06 | XY-202 | XV-202 solenoid | 24 VDC, energize to open | Relay | Group A |
| DO-07 | XY-203 | XV-203 solenoid | 24 VDC, energize to open | Relay | Group A |
| DO-08 | XY-204 | XV-204 solenoid | 24 VDC, energize to open | Relay | Group A |
| DO-09 | UA-200 | Alarm horn | In AQ-2641 | Relay |   |
| DO-10 | UL-200 | Alarm light | In AQ-2641 | Relay |   |
| 24 VDC field load, for your power supply check (estimate, confirm with purchased devices): two Coriolis 1.0 A, three magmeters 1.2 A, pH 0.2 A, level switch and 2-wire loops 0.2 A, four solenoids 1.8 A. About 4.4 A of the 10 A before controller and screen. |   |   |   |   |   |

**Sheet: Control valves**

| Control valves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line losses scale with each line's own flow squared (DB-201 section 4). Trims from Ohio Valley quote Q60718. Cv = gpm x sqrt(SG / dP). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Selection |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | Line | Trim number | Body size | Rated Cv | % open min | % open normal | % open max | Fail position | Actuator | Body | Next smaller trim | Its % open at max | Price, \$ |   |
| FV-201 | Acetic acid | 1"-AA-L201 | GV-20 | 3/4" | 2 | 53.0621 | 72.0579 | 74.8611 | Closed | Air to open | 316SS | GV-12 | 87.9236 | 1395 |   |
| FV-202 | Main 45% KOH | 1"-KH-L202 | GV-30 | 3/4" | 3 | 56.7345 | 76.4279 | 79.4881 | Closed | Air to open | 316SS | GV-20 | 89.8654 | 1395 |   |
| FV-204 | City water | 1/2"-WA-L204 | LF-030 | 1/2" | 0.3 | 52.7717 | 70.6273 | 73.1885 | Closed | Air to open | 316SS | LF-020 | 83.6828 | 1180 |   |
| LV-205 | Product to T-210 | 1"-KA-L208 | GV-75 | 1" | 7.5 | 51.9686 | 72.0921 | 75.2983 | Closed | Air to open | 316SS | GV-50 | 85.6553 | 1490 |   |
| TV-207 | Cooling water return | 1-1/2"-L212 | GV-300 | 1-1/2" | 30 | 40.7663 | 71.8477 | 79.5904 | Open | Air to close | Carbon steel | GV-200 | 89.9678 | 1630 |   |
| Rule used: smallest trim that stays at or under 80% open at maximum rate and above 10% at minimum. One size smaller runs 84 to 90% open at maximum, which leaves little to recover with. No valve needs a bypass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Sizing by case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Case | Product rate, lb/h | Flow, lb/h | SG | Flow, gpm | Supply, psig | End, psig | Static lift, psi | Line loss at 6,000 lb/h | Line loss, psi | Valve dP, psi | Cv needed | % open | Choking dP, psi | Choked? |
| Flows are live from the Math sheet (45.0% KOH, 99.7% acid). FV-202 is sized for 98% of the KOH; P-204 carries the rest. Cooling water flows are from DB-201 section 5. Choking dP = 0.81 x (P1 - 0.96 Pv), with P1 after all line loss and lift. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FV-201 | Minimum | 3000 | 920.586 | 1.04 | 1.7689 | 38 | 0 | 5 | 4 | 1 | 32 | 0.3189 | 53.0621 | 37.516 | No |
| FV-201 | Normal | 6000 | 1841.17 | 1.04 | 3.5379 | 38 | 0 | 5 | 4 | 4 | 29 | 0.67 | 72.0579 | 35.086 | No |
| FV-201 | Maximum | 6600 | 2025.29 | 1.04 | 3.8917 | 38 | 0 | 5 | 4 | 4.84 | 28.16 | 0.7479 | 74.8611 | 34.4056 | No |
| FV-202 | Minimum | 3000 | 1866.14 | 1.45 | 2.5719 | 40 | 0 | 7 | 6 | 1.5 | 31.5 | 0.5518 | 56.7345 | 37.0332 | No |
| FV-202 | Normal | 6000 | 3732.27 | 1.45 | 5.1438 | 40 | 0 | 7 | 6 | 6 | 27 | 1.192 | 76.4279 | 33.3882 | No |
| FV-202 | Maximum | 6600 | 4105.5 | 1.45 | 5.6582 | 40 | 0 | 7 | 6 | 7.26 | 25.74 | 1.343 | 79.4881 | 32.3676 | No |
| FV-204 | Minimum | 3000 | 175.195 | 1 | 0.3501 | 60 | 0 | 4 | 2 | 0.5 | 55.5 | 0.047 | 52.7717 | 56.4732 | No |
| FV-204 | Normal | 6000 | 350.389 | 1 | 0.7002 | 60 | 0 | 4 | 2 | 2 | 54 | 0.0953 | 70.6273 | 55.2582 | No |
| FV-204 | Maximum | 6600 | 385.428 | 1 | 0.7702 | 60 | 0 | 4 | 2 | 2.42 | 53.58 | 0.1052 | 73.1885 | 54.918 | No |
| LV-205 | Minimum | 3000 | 3000 | 1.26 | 4.7581 | 32 | 0 | 9 | 5 | 1.25 | 21.75 | 1.1452 | 51.9686 | 27.8138 | No |
| LV-205 | Normal | 6000 | 6000 | 1.26 | 9.5162 | 32 | 0 | 9 | 5 | 5 | 18 | 2.5177 | 72.0921 | 24.7763 | No |
| LV-205 | Maximum | 6600 | 6600 | 1.26 | 10.4678 | 32 | 0 | 9 | 5 | 6.05 | 16.95 | 2.854 | 75.2983 | 23.9258 | No |
| TV-207 | Minimum, 85 °F water | 3000 |   | 1 | 15.9 | 45 | 15 | 0 | 9 | 1.0894 | 28.9106 | 2.9571 | 40.7663 | 47.008 | No |
| TV-207 | Normal, 85 °F water | 6000 |   | 1 | 45.7 | 45 | 15 | 0 | 9 | 9 | 21 | 9.9726 | 71.8477 | 40.6004 | No |
| TV-207 | Maximum, 85 °F water | 6600 |   | 1 | 55.3 | 45 | 15 | 0 | 9 | 13.1783 | 16.8217 | 13.4831 | 79.5904 | 37.216 | No |
| TV-207 | Minimum, 60 °F water | 3000 |   | 1 | 9.3 | 45 | 15 | 0 | 9 | 0.3727 | 29.6273 | 1.7086 | 26.7651 | 47.8218 | No |
| FV-204 drops 54 to 56 psi, just under choking, so expect some noise. It still holds at the largest water demand the strength loop can ask for (about 1.3 gpm, 87% open). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Order list for Ohio Valley (Q60718, valid 60 days from July 9, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tags | Model | Qty | Each, \$ | Total, \$ | Fail |   | Tags |   | Model |   | Qty | Each, \$ | Total, \$ | Fail |   |
| FV-201 | GV-20, 3/4" | 1 | 1395 | 1395 | Closed |   | XV-201, 202 |   | BV-100-SR, 1" |   | 2 | 690 | 1380 | Closed |   |
| FV-202 | GV-30, 3/4" | 1 | 1395 | 1395 | Closed |   | XV-203, 204 |   | BV-050-SR, 1/2" |   | 2 | 615 | 1230 | Closed |   |
| FV-204 | LF-030, 1/2" | 1 | 1180 | 1180 | Closed |   |   |   |   |   |   |   |   |   |   |
| LV-205 | GV-75, 1" | 1 | 1490 | 1490 | Closed |   | All nine valves |   |   |   |   |   | 9700 |   |   |
| TV-207 | GV-300, 1-1/2", CS | 1 | 1630 | 1630 | Open |   |   |   |   |   |   |   |   |   |   |
| TV-207 price is \$1,940 less \$310 for the carbon steel body, which DB-201 allows on cooling water. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Trim table from Q60718, Cv at percent travel (percent open above is read from here on a log scale, which is exact for equal percentage trim) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trim | Body | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% |   |   |   |   |
| LF-012 | 1/2" | 0.004 | 0.005 | 0.008 | 0.011 | 0.017 | 0.025 | 0.037 | 0.055 | 0.081 | 0.12 |   |   |   |   |
| LF-020 | 1/2" | 0.006 | 0.009 | 0.013 | 0.019 | 0.028 | 0.042 | 0.062 | 0.091 | 0.135 | 0.2 |   |   |   |   |
| LF-030 | 1/2" | 0.009 | 0.013 | 0.019 | 0.029 | 0.042 | 0.063 | 0.093 | 0.137 | 0.203 | 0.3 |   |   |   |   |
| LF-050 | 1/2" | 0.015 | 0.022 | 0.032 | 0.048 | 0.071 | 0.105 | 0.155 | 0.229 | 0.338 | 0.5 |   |   |   |   |
| GV-12 | 1/2" | 0.035 | 0.052 | 0.078 | 0.115 | 0.17 | 0.251 | 0.371 | 0.549 | 0.811 | 1.2 |   |   |   |   |
| GV-20 | 3/4" | 0.059 | 0.087 | 0.129 | 0.191 | 0.283 | 0.418 | 0.618 | 0.915 | 1.35 | 2 |   |   |   |   |
| GV-30 | 3/4" | 0.089 | 0.131 | 0.194 | 0.287 | 0.424 | 0.627 | 0.928 | 1.37 | 2.03 | 3 |   |   |   |   |
| GV-50 | 1" | 0.148 | 0.219 | 0.323 | 0.478 | 0.707 | 1.05 | 1.55 | 2.29 | 3.38 | 5 |   |   |   |   |
| GV-75 | 1" | 0.222 | 0.328 | 0.485 | 0.717 | 1.06 | 1.57 | 2.32 | 3.43 | 5.07 | 7.5 |   |   |   |   |
| GV-120 | 1" | 0.355 | 0.525 | 0.776 | 1.15 | 1.7 | 2.51 | 3.71 | 5.49 | 8.11 | 12 |   |   |   |   |
| GV-200 | 1-1/2" | 0.592 | 0.875 | 1.29 | 1.91 | 2.83 | 4.18 | 6.18 | 9.15 | 13.5 | 20 |   |   |   |   |
| GV-300 | 1-1/2" | 0.887 | 1.31 | 1.94 | 2.87 | 4.24 | 6.27 | 9.28 | 13.7 | 20.3 | 30 |   |   |   |   |
| GV-470 | 2" | 1.39 | 2.06 | 3.04 | 4.49 | 6.65 | 9.83 | 14.5 | 21.5 | 31.8 | 47 |   |   |   |   |

**Sheet: Loops**

| Control loops |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All controller outputs read 0 = closed or stopped, 100 = open or full speed. "Direct" means the output rises when the measurement rises. |   |   |   |   |   |   |   |   |   |
| Loop | Job | Measures | Moves | Setpoint | Action | Output range | Mode with trips cleared | How it ties to the other loops | If its signal fails |
| HIC-200 | Product rate, the one number the operator sets | (entry) | Setpoint of FIC-201 through FY-201 | 3,000 to 6,600 lb/h, ramped at 100 lb/h per min | None | Acid setpoint, lb/h | Manual entry | Master for the unit. Acid setpoint = rate x 0.3069 at 99.7% acid and 50.0% product. KOH and water follow through the acid meter, never directly from this entry. | - |
| FIC-201 | Acid flow | FT-201, lb/h | FV-201 | From FY-201: 921 / 1,841 / 2,025 lb/h | Reverse | 0-100% open | Cascade | Its measured flow (not its setpoint) drives FY-202, FY-203 and FY-204. If acid sags, KOH and water sag with it. | Trip 9 |
| FIC-202 | Main KOH flow, 98% of the lab ratio | FT-202, gpm | FV-202 | From FY-202: 98% x ratio x measured acid, corrected for lot strength. 2.57 / 5.14 / 5.66 gpm | Reverse | 0-100% open | Cascade | Follows acid. Does not respond to pH. FY-202 also pays back any KOH shortfall left by a start or a rate change (Math, step 6). Uses the acid setpoint for the first 6 min after a start. | Trip 9 |
| AIC-206 | pH, the last 2% of the KOH | AY-206: AT-206 corrected to 77 °F, pH | P-204 speed (SC-203) through FY-203 | 10.50 at 77 °F (reads 10.16 inline at 130 °F) | Reverse | 0-100% = trim 0 to 4.0% of the lab ratio. Normal 50% = 2.0% | Automatic | FY-203 multiplies the output by measured acid flow and ratio, so pump speed follows rate at once and the loop gain is the same at every rate. Slow loop over the fast FIC-201 and FIC-202. Start each day from the last settled output of the day before. | Hold last output and alarm. Trip 9 after 10 min. TT-206 failed: use TT-207A for the correction. |
| FIC-204 | Dilution water flow | FT-204, gpm | FV-204 | From FY-204: 0.35 / 0.70 / 0.77 gpm | Reverse | 0-100% open | Cascade | Inner loop of strength. Follows acid. | Hold valve position and alarm |
| AIC-208 | Product strength | AY-208: wt% from DT-208 and TT-208 | FY-204 water to acid ratio | 50.0 wt% | Direct | 0-100% = water ratio trim of -0.10 to +0.10 lb per lb acid. Normal 50% = no trim | Automatic when FT-208 is over 1,500 lb/h for 5 min, otherwise hold | Outer loop. FY-204 works out the base water from the acid and KOH assays; this loop only corrects it. Reset must track FIC-204 (external reset) so it does not wind up when the water valve is at a limit. | Hold last output and alarm. Run on base ratio and bench samples. |
| TIC-207 | Neutralizer temperature | TT-207A, °F | TV-207, cooling water | 130 °F | Direct | 0-100% open. Output block reversed: mA = 20 - 0.16 x % | Automatic. Shut while P-203 is off after a normal stop | Independent of the feeds. Rate ramp keeps the load change slow enough. Forced to 100% open on trips 1, 2 and 10. | Switch to TT-207B and alarm. Both failed: trip 9. |
| LIC-205 | Neutralizer level | LT-205, in. | LV-205, product to T-210 | 46.7 in. (280 gal) | Direct | 0-100% open | Automatic | Product leaves at whatever rate the feeds come in. Keeps the 29 minute residence time. Closes on its own when the feeds stop, which leaves the heel for the next start. Forced shut on trips 1, 4, 8 and 10. | Trip 9, product valve shut |
| How the loops stack |   |   |   |   |   |   |   |   |   |
| Operator rate &gt; FY-201 &gt; FIC-201 (acid). Measured acid then goes three ways: |   |   |   |   |   |   |   |   |   |
| 1. FY-202 (x 98% of ratio) &gt; FIC-202 &gt; FV-202, main KOH |   |   |   |   |   |   |   |   |   |
| 2. FY-203 (x trim % from AIC-206) &gt; SC-203 &gt; P-204, KOH trim |   |   |   |   |   |   |   |   |   |
| 3. FY-204 (x base water ratio + trim from AIC-208) &gt; FIC-204 &gt; FV-204, city water |   |   |   |   |   |   |   |   |   |
| TIC-207 on cooling water and LIC-205 on product draw stand alone. |   |   |   |   |   |   |   |   |   |

**Sheet: Math**

| Math to program |   |   |   |   |   |
|---|---|---|---|---|---|
| Worked live at minimum, normal and maximum rate. Change a yellow cell and the sheet (and the valve sizing) follows. |   |   |   |   |   |
| A. Operator and lab entries on the LCP-200 screen |   |   |   |   |   |
| Entry | Value | Units | Limits | Who | Note |
| Acid strength | 99.7 | wt% | 98.0 to 100.0 | Lab | Each load |
| KOH strength, T-102 | 45 | wt% | 44.0 to 46.0 | Lab | Each load. Use a sample of the mixed tank, not only the truck, since old and new lots blend. Do not unload while running. A 0.1 wt% error moves pH about 0.3 until trim catches up. |
| Product strength setpoint | 50 | wt% | 49.0 to 51.0 | Operator |   |
| pH setpoint at 77 °F | 10.5 | pH | 10.2 to 10.8 | Operator |   |
| B. Constants |   |   |   |   |   |
| Constant | Value | Units |   |   | Source |
| Lab ratio at pH 10.5 | 2.0639 | lb/lb |   |   | KOH solution (45.1%) per lb acid (99.7%), LR-26-014 sheet 1 |
| Main KOH share | 0.98 | fraction |   |   | PR-26-03, runs P-04 on. Keep adjustable 0.97 to 0.99. |
| Acetate per lb acid | 1.6343 | lb/lb |   |   | Molecular weights 98.14 / 60.05 |
| C. Feed ratios, in program order |   |   |   |   |   |
| Step | At 3,000 lb/h | At 6,000 lb/h | At 6,600 lb/h | Units | Formula to program |
| HIC-200, product rate | 3000 | 6000 | 6600 | lb/h | Operator entry, ramped 100 lb/h per min |
| 1. FY-201, acid setpoint | 920.586 | 1841.17 | 2025.29 | lb/h | Rate x product % / (1.6343 x acid %) |
| 2. Lab ratio for this lot, R | 2.0685 | 2.0685 | 2.0685 | lb/lb | 2.0639 x (45.1 / KOH %) x (acid % / 99.7) |
| 3. KOH specific gravity, G | 1.45 | 1.45 | 1.45 |   | 1.450 + 0.010 x (KOH % - 45.0). Fits all 8 loads in LR-26-014 sheet 5 at 80 °F. |
| 4. Main KOH, mass | 1866.14 | 3732.27 | 4105.5 | lb/h | 0.98 x R x measured acid (FT-201, 2 s filter). For the first 6 min after feeds start, use the acid setpoint in place of measured acid, so both feeds come up together. |
| 5. FY-202, FIC-202 setpoint | 2.5719 | 5.1438 | 5.6582 | gpm | Step 4 / (500.4 x G) |
| 6. FY-202, shortfall payback | see note | see note | see note | gpm | Since feeds started, total S = sum of (0.98 x R x measured acid - measured KOH lb/h) x time, in lb. Add S / 2 min to the setpoint. Limit the addition to ±5% of step 4. Zero S at each start. Needed because KOH follows acid about 10 s late: without it a rate change alone takes pH out of the window … |
| 7. FY-203, trim pump flow at 2.0% | 3.1493 | 6.2986 | 6.9284 | gph | (AIC-206 output % / 100) x 0.04 x R x measured acid / (8.34 x G) |
| SC-203, pump speed | 0.21 | 0.4199 | 0.4619 | % speed | Step 7 / 15 gph. At 4.0% trim and 6,600 lb/h it is 93%, so the pump is big enough. |
| 8. Base water ratio, W | 0.1903 | 0.1903 | 0.1903 | lb/lb acid | 1.6343 x acid % / product % - 1 - R |
| 9. FY-204, water at zero trim | 175.195 | 350.389 | 385.428 | lb/h | Measured acid x (W + (AIC-208 output % - 50) / 100 x 0.20) |
| FIC-204 setpoint | 0.3501 | 0.7002 | 0.7702 | gpm | Step 9 / 500.4. Never below zero. |
| Check: total of all feeds | 3000 | 6000 | 6600 | lb/h | Must equal the product rate |
| Checked against pilot run P-04 (200 lb/h, 45.1% KOH). Times 30 it gives acid 1,842, main KOH 3,723, water 360 lb/h. This sheet at 45.1% gives 1,841, 3,724 and 359. |   |   |   |   |   |
| D. AY-206: inline pH to pH at 77 °F |   |   |   |   |   |
| pH77 = pH inline + 0.00643 x (T - 77), T from TT-206. The probe's own compensation stays on; it fixes the electrode, not this shift. Lab data cover 77 to 150 °F. Below 77 °F it is an extrapolation, so check a cold heel on the bench before starting. |   |   |   |   |   |
| Lab sample (LR-26-014 sheet 3) | 100 °F error | 130 °F error | 150 °F error | Bench, 77 °F | Formula pH77 less bench pH |
| T-1 | -0.0021 | 0.0008 | -0.0006 | 10.02 |   |
| T-2 | -0.0021 | 0.0008 | -0.0006 | 10.5 |   |
| T-3 | 0.0079 | 0.0108 | -0.0106 | 10.97 |   |
| Inline reading at pH 10.50, 130 °F | 10.1592 |   |   |   | Release window 10.0 to 11.0 at 77 °F is 9.66 to 10.66 inline at 130 °F |
| E. AY-208: density to percent potassium acetate |   |   |   |   |   |
| wt% = 50.01 + 170.9 x X - 73 x X x X + 0.0514 x (T - 130), where X = DT-208 - 1.258 in g/cm3 and T = TT-208 in °F. Filter the result 20 s. |   |   |   |   |   |
| Bench wt% (LR-26-014 sheet 2) | 68 °F error | 100 °F error | 130 °F error | 150 °F error | Formula less bench, wt% |
| 40.12 | 0.1389 | 0.0833 | -0.0168 | -0.0484 |   |
| 44.93 | 0.0045 | -0.0135 | -0.0076 | -0.0686 |   |
| 47.46 | -0.0225 | -0.0029 | -0.0299 | -0.0431 |   |
| 49.06 | -0.0274 | -0.0118 | -0.0437 | -0.0143 | In the release range |
| 50.02 | -0.0097 | -0.0537 | 0.0071 | -0.01 | In the release range |
| 50.97 | -0.0538 | 0.0282 | 0.0118 | -0.0175 | In the release range |
| 52.55 | -0.0504 | -0.0057 | 0.0239 | 0.0541 |   |
| 55.08 | -0.058 | 0.0247 | 0.0912 | 0.0678 |   |
| Largest error, 49 to 51 wt% | 0.0538 |   |   |   | The pilot saw agreement within 0.2 wt%. |

**Sheet: Tuning**

| Controller settings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Your form: gain in % output per % of PV range, reset in min per repeat, no derivative. Lambda = 3 x dead time, reset = process time constant. |   |   |   |   |   |   |   |
| A. Worked from the pilot step tests |   |   |   |   |   |   |   |
|   | AIC-206, pH | AIC-208, strength | TIC-207, temperature | Note |   |   |   |
| Starting value (pH at 77 °F, wt%, °F) | 10.277 | 49.998 | 130.02 | Least squares fit of first order plus dead time to every point. See Step data. |   |   |   |
| Change in measurement | 0.507 | -0.737 | -2.064 | ST-3 is fitted to the step down and the step back together. |   |   |   |
| Dead time, min | 2.97 | 3.65 | 1.12 | Carries to the plant in minutes (PR-26-03 section 1). |   |   |   |
| Time constant, min | 34 | 28.3 | 7.2 | Strength matches the 29 min residence time. pH looks slower because the titration curve steepens as pH rises. |   |   |   |
| Fit error, RMS | 0.0112 | 0.0274 | 0.0796 | About the same as the logger noise, so the fits are good. |   |   |   |
| Pilot step made | 0.08 | 3 | 0.2 | % of lab ratio; lb/h of water; gpm of cooling water |   |   |   |
| Same step as controller output, % | 2 | 24.43 | 4.8149 | pH: output span is 4% trim. Strength: 61.4 lb/h acid, output span 0.20 lb/lb. Temperature: pilot gpm x 30, divided by the valve slope below. |   |   |   |
| TV-207 slope at normal rate, gpm per % open |   |   | 1.2461 | GV-300 at 45.7 gpm, 72% open, with 21 of the 30 psi across the valve. |   |   |   |
| PV range, low | 0 | 45 | 50 | pH; wt%; °F |   |   |   |
| PV range, high | 14 | 55 | 200 |   |   |   |   |
| Process gain, % PV per % output | 1.8107 | -0.3017 | -0.2858 | Negative means the output must rise when the measurement rises (direct). |   |   |   |
| Lambda, min | 8.91 | 10.95 | 3.36 |   |   |   |   |
| Gain, calculated | 1.5806 | 6.4252 | 5.6238 | Time constant / (process gain x (lambda + dead time)) |   |   |   |
| B. Settings to load |   |   |   |   |   |   |   |
| Loop | Gain | Reset, min/repeat | Action | PV range | Output range | PV filter, s | Basis |
| AIC-206 pH (at 77 °F) | 1.5 | 34 | Reverse | 0 to 14 pH | 0 to 4.0% trim | 5 | Step test ST-1 |
| AIC-208 strength | 6 | 28 | Direct | 45 to 55 wt% | ±0.10 lb water per lb acid | 20 | Step test ST-2 |
| TIC-207 temperature | 5.5 | 7.2 | Direct | 50 to 200 °F | 0 to 100% open | 2 | Step test ST-3 and GV-300 trim |
| FIC-201 acid flow | 0.4 | 0.15 | Reverse | 0 to 2,500 lb/h | 0 to 100% open | 2 | AQ-2641 default |
| FIC-202 main KOH flow | 0.4 | 0.15 | Reverse | 0 to 8 gpm | 0 to 100% open | 2 | AQ-2641 default |
| FIC-204 water flow | 0.4 | 0.15 | Reverse | 0 to 1.5 gpm | 0 to 100% open | 2 | AQ-2641 default |
| LIC-205 level | 2 | 15 | Direct | 0 to 72 in. | 0 to 100% open | 5 | AQ-2641 default. Check at startup. |
| These gains only hold for the PV and output ranges shown. If a range changes, gain x (new PV span / old PV span) / (new output span / old output span). |   |   |   |   |   |   |   |
| C. Will one set of numbers work at every rate? |   |   |   |   |   |   |   |
| Yes, on a computer simulation using the fitted models, the lab titration curve and the DB-201 exchanger rating. It is not plant data. Confirm on startup. |   |   |   |   |   |   |   |
| Disturbance | At 3,000 lb/h | At 6,000 lb/h | At 6,600 lb/h | Reading |   |   |   |
| KOH ratio off by 0.2% (about 0.1 wt% in the assay) | pH 10.26 to 10.77 | pH 10.22 to 10.82 | pH 10.21 to 10.83 | Stays in the window. |   |   |   |
| KOH ratio off by 0.5% | pH 9.92 to 11.23 | pH 9.83 to 11.37 | pH 9.82 to 11.39 | Out of the window for 27 to 33 min. Trip 8 would act. |   |   |   |
| KOH ratio off by 1% (lot not corrected) | pH 9.3 to 11.8 | pH 8.9 to 12.0 | pH 8.9 to 12.0 | Out for about an hour. The trim pump has the range to fix it, but not the speed. This is why the lot strength entry matters. |   |   |   |
| Feed strength error worth 0.5 wt% | 50.13 wt% peak | 50.15 wt% peak | 50.15 wt% peak | Back within 0.1 in 40 to 55 min. |   |   |   |
| Temperature, rate ramped 100 lb/h per min | 127.9 °F low (from 6,000) | - | 131.9 °F high (from 3,000) | No cycling. Gain is safe at low rate because the equal percentage valve slope falls as the exchanger gets more sensitive. |   |   |   |
| pH, rate ramped 100 lb/h per min | pH 10.35 to 10.59 (from 6,600) | - | pH 10.34 to 10.62 (from 3,000) | With the shortfall payback in FY-202. Without it: 9.83 to 11.47, out of the window for 20 to 30 min. |   |   |   |
| pH, start of feeds, 5 min ramp | pH 10.02 to 10.60 | - | - | With payback and KOH on the acid setpoint for the first 6 min. With a 1 min ramp it dips to 9.8. |   |   |   |
| pH gain varies along the titration curve, from about 4.7 pH per % trim at pH 10.0 to 10 at pH 11.0. The step test (6.3) sits in the middle, and the settings keep a margin of more than 3 at the steepest point. |   |   |   |   |   |   |   |
| D. Step tests and fitted curves |   |   |   |   |   |   |   |

(3 charts on this sheet)

**Sheet: Alarms and trips**

| Alarms and trips |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Trips latch until the operator resets them with the cause cleared. Show the first trip to act. 1% deadband on alarms unless noted. |   |   |   |   |   |   |   |   |   |
| A. Alarms |   |   |   |   |   |   |   |   |   |
| Tag | Alarm | Setting | Delay | Why this number / what to do | Trip no. |   |   |   |   |
| FT-201 | Acid flow low-low, pump running | 460 lb/h | 15 s | Half of minimum rate. Protects sealless P-201 from running dry. | 6 |   |   |   |   |
| TT-201 | Acid line cold | 70 °F | 60 s | Acid freezes at 61 °F. Check the heat tracing. Start is blocked below 65 °F. | - |   |   |   |   |
| FT-202 | KOH flow low-low, pump running | 1.3 gpm | 15 s | As FT-201, for P-202. | 6 |   |   |   |   |
| FFA-202 | Main KOH off its setpoint | ±2% | 30 s | Find it before pH shows it. | - |   |   |   |   |
| FFA-202 | Main KOH off its setpoint, high-high / low-low | ±5% | 30 s | 30 s at 5% is about 0.08% of the KOH in the tank, or 0.5 pH. | 5 |   |   |   |   |
| FT-204 | Water off its setpoint | ±10% | 60 s | Check header pressure and strainer. | - |   |   |   |   |
| AIC-206 output | Trim outside normal range | below 1.0% or above 3.0% | 10 min | Pilot trim never left 1 to 3%. Check the KOH assay entry and FT-202. | - |   |   |   |   |
| AIC-208 output | Water trim near its limit | below 10% or above 90% | 10 min | Check assays and FT-204. | - |   |   |   |   |
| LT-205 | Level high | 54 in. | 5 s | Outlet blocked at 6,600 lb/h: about 4 min from normal. | - |   |   |   |   |
| LT-205 | Level high-high | 58 in. | 3 s | About 6.5 min from normal, 4.5 min before overflow at 66 in. | 3 |   |   |   |   |
| LSHH-205 | Level high-high, separate switch | 61 in. | 3 s | Covers a stuck LT-205. | 3 |   |   |   |   |
| LT-205 | Level low | 38 in. | 5 s | Check LV-205 and feeds. | - |   |   |   |   |
| LT-205 | Level low-low | 20 in. | 3 s | P-203 needs 12 in. over the suction nozzle. 8 in. margin. | 4 |   |   |   |   |
| AY-206 | pH high (at 77 °F) | 10.8 | 60 s | Deadband 0.05. Inline reading at 130 °F is 10.46. Sample. | - |   |   |   |   |
| AY-206 | pH high-high (at 77 °F) | 11.0 | 3 min | Release limit. Inline 10.66 at 130 °F. | 8 |   |   |   |   |
| AY-206 | pH low (at 77 °F) | 10.2 | 60 s | Deadband 0.05. Inline 9.86. Sample. | - |   |   |   |   |
| AY-206 | pH low-low (at 77 °F) | 10.0 | 3 min | Release limit. Inline 9.66. | 8 |   |   |   |   |
| TT-207A/B | Temperature high | 138 °F | 5 s | Cooling lost at 6,600 lb/h: 1.7 min from 130 °F. | - |   |   |   |   |
| TT-207A/B | Temperature high-high, either one | 145 °F | 2 s | 3.3 min from 130 °F with no cooling. 25 °F (6 min) below the 170 °F limit, which covers thermowell lag. | 2 |   |   |   |   |
| TT-207A | Temperature low | 120 °F | 10 min | Active once the tank has been over 125 °F. Cooling valve stuck open. | - |   |   |   |   |
| TT-207A/B | A and B disagree | 4 °F | 60 s | Check the element. | - |   |   |   |   |
| AY-208 | Strength high / low | 50.5 / 49.5 wt% | 5 min | Active with FT-208 over 1,500 lb/h. Deadband 0.1. | - |   |   |   |   |
| AY-208 | Strength high-high / low-low | 51.0 / 49.0 wt% | 5 min | Release limits. Alarm only: strength moves slowly and a stopped product meter could not clear a trip. Sample and stop if the bench agrees. | - |   |   |   |   |
| FT-209 | Recirculation low | 65 gpm | 10 s | Normal 75. | - |   |   |   |   |
| FT-209 | Recirculation low-low | 45 gpm | 5 s | 60% of normal. Cooling and mixing are going. Off for the first 15 s of P-203 start. | 1 |   |   |   |   |
| P-201 to P-204 | Pump tripped: overload, fault, or running contact lost | Contact | 1 s | P-203 is trip 1, the others are trip 6. | 1 or 6 |   |   |   |   |
| YS-305 | Cooling tower pump stopped | Contact | 10 s | Would reach 145 °F in minutes. | 7 |   |   |   |   |
| XV-201 to 204 | Valve not where it was sent | Limit switches | 5 s | Valves stroke in under 3 s. | 6 |   |   |   |   |
| All AI | Instrument failed | below 3.6 or above 21 mA | 2 s | See trip 9 and the Loops sheet for what each loop does. | some 9 |   |   |   |   |
| HS-200 | Emergency stop | Button | 0 |   | 10 |   |   |   |   |
| B. Trips and what each one shuts off |   |   |   |   |   |   |   |   |   |
| Trip no. | Cause | Initiated by | Delay | Why | A. Feeds off | B. Product shut | C. Full cooling | D. Recirc off | Comment |
| 1 | Recirculation lost | P-203 running contact, or FT-209 below 45 gpm | 1 s / 5 s | No mixing and no cooling. Pilot run P-07: 13 °F in 3 min with feeds on. | X | X | X | X | D also covers a pump running against a blocked line. |
| 2 | High temperature | TT-207A or B at 145 °F | 2 s | Hoses and pH probe are good to 170 °F. | X |   | X |   | P-203 keeps running to cool the tank. |
| 3 | High level | LT-205 at 58 in. or LSHH-205 | 3 s | Overflow at 66 in. | X |   |   |   | LIC-205 stays in automatic and draws the level down. |
| 4 | Low level | LT-205 at 20 in. | 3 s | P-203 suction. | X | X |   | X |   |
| 5 | KOH out of ratio | FIC-202 5% off setpoint | 30 s | pH would leave the window faster than trim can follow. | X |   |   |   | Off for the first 6 min after feeds start. |
| 6 | Feed pump or valve failure | P-201, P-202 or P-204 stopped or faulted; any XV not open; FT-201 or FT-202 low-low | 1 s / 5 s / 15 s | One feed without the other throws pH off in seconds. Sealless pumps must not run dry or shut in. | X |   |   |   | During the 5 min start ramp, low-low is half of setpoint for 30 s instead of the fixed value. |
| 7 | Cooling tower pump stopped | YS-305 | 10 s | Stops the heat before trip 2 is needed. | X |   |   |   |   |
| 8 | Product pH out of the release window | AY-206 below 10.0 or above 11.0 at 77 °F | 3 min | The only outlet is T-210. | X | X |   |   | P-203 and cooling keep running. Clear it with heel correction, section D. |
| 9 | Instrument failed | FT-201, FT-202, FT-209, LT-205, both TT-207; AT-206 after 10 min | 2 s | These can no longer protect the unit. | X | LT-205 or AT-206 only | Both TT-207 only |   | One TT-207 failed is an alarm only. |
| 10 | Emergency stop | HS-200 | 0 | Operator. | X | X | X | X | Pumps and solenoids drop by hard wire. The PLC then closes the control valves and opens TV-207. Put the P-204 drive in the E-stop string too. |
| Group | Devices |   |   | What happens |   |   |   |   |   |
| A. Feeds off | P-201, P-202, P-204, XV-201, XV-202, XV-203, XV-204, FV-201, FV-202, FV-204 |   |   | Run commands off, solenoids off, control valves and trim speed to 0%. Pumps stop and valves close together. FICs to manual at 0. AIC-206 and AIC-208 hold their last output. |   |   |   |   |   |
| B. Product shut | LV-205 |   |   | To 0%. LIC-205 to manual until reset. |   |   |   |   |   |
| C. Full cooling | TV-207 |   |   | To 100% open. TIC-207 to manual until reset. |   |   |   |   |   |
| D. Recirc off | P-203 |   |   | Run command off. |   |   |   |   |   |
| Loss of air or panel power: all feed and product valves close, TV-207 opens, pumps stop. |   |   |   |   |   |   |   |   |   |
| C. Start and stop |   |   |   |   |   |   |   |   |   |
| Before start: no trips standing; level 40 to 52 in.; P-305 running; acid line at 65 °F or more; all four XVs proved closed; heel pH 10.0 to 11.0; operator confirms acid and KOH strengths on screen. |   |   |   |   |   |   |   |   |   |
| 1. Start P-203. Wait for FT-209 over 65 gpm for 2 min. TIC-207 and LIC-205 to automatic. TV-207 stays shut until the tank nears 130 °F. |   |   |   |   |   |   |   |   |   |
| 2. Start feeds: XVs open and prove, then P-201, P-202 and P-204 start together. Rate ramps from zero to 3,000 lb/h over 5 min. Trim starts at yesterday's last settled value, AIC-206 in automatic. |   |   |   |   |   |   |   |   |   |
| 3. AIC-208 goes to automatic once product has flowed over 1,500 lb/h for 5 min. Operator then raises the rate. |   |   |   |   |   |   |   |   |   |
| Stop: all feeds off together (group A, no alarm). LIC-205 trims back to 46.7 in. and closes. Run P-203 and cooling 10 min more, then stop P-203 and shut TV-207. Trip 1 is armed only while P-203 is commanded on. |   |   |   |   |   |   |   |   |   |
| D. Heel correction (after trip 8, or if the morning heel is off) |   |   |   |   |   |   |   |   |   |
| Operator selects it on screen. It bypasses trip 8 only, for up to 15 min, and holds LV-205 shut. High level, temperature and recirculation trips stay active. |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Step data**

| Pilot step tests, June 2026, with fitted curves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Data copied from Pilot\_step\_tests\_June2026.xlsx. Curves use the fit values on the Tuning sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ST-1, run P-11: pH |   |   |   |   |   | ST-2, run P-12: strength |   |   |   |   |   | ST-3, run P-13: temperature |   |   |   |
| Elapsed, min | Trim, % of lab ratio | Inline pH | Temp, °F | pH at 77 °F | Fit | Elapsed, min | Water, lb/h | Density, g/cm3 | Meter temp, °F | wt% KAc | Fit | Elapsed, min | CW, gpm | Temp, °F | Fit |
| 0 | 1.96 | 9.93 | 130 | 10.2708 | 10.277 | 0 | 12 | 1.258 | 130 | 50.01 | 49.998 | 0 | 1.52 | 130.02 | 130.02 |
| 0.5 | 1.96 | 9.94 | 129.9 | 10.2801 | 10.277 | 0.5 | 12 | 1.258 | 130 | 50.01 | 49.998 | 0.17 | 1.52 | 129.92 | 130.02 |
| 1 | 1.96 | 9.93 | 130 | 10.2708 | 10.277 | 1 | 12 | 1.2581 | 130 | 50.0271 | 49.998 | 0.33 | 1.52 | 130 | 130.02 |
| 1.5 | 1.96 | 9.93 | 130.1 | 10.2714 | 10.277 | 1.5 | 12 | 1.2577 | 130.1 | 49.9639 | 49.998 | 0.5 | 1.52 | 129.9 | 130.02 |
| 2 | 1.96 | 9.94 | 130 | 10.2808 | 10.277 | 2 | 12 | 1.2579 | 130.1 | 49.998 | 49.998 | 0.67 | 1.52 | 129.92 | 130.02 |
| 2.5 | 1.96 | 9.93 | 129.9 | 10.2701 | 10.277 | 2.5 | 12 | 1.2577 | 130.2 | 49.969 | 49.998 | 0.83 | 1.52 | 129.97 | 130.02 |
| 3 | 1.96 | 9.93 | 129.9 | 10.2701 | 10.277 | 3 | 12 | 1.2576 | 130.1 | 49.9468 | 49.998 | 1 | 1.52 | 129.84 | 130.02 |
| 3.5 | 1.96 | 9.93 | 129.9 | 10.2701 | 10.277 | 3.5 | 12 | 1.258 | 130.1 | 50.0151 | 49.998 | 1.17 | 1.52 | 129.97 | 130.02 |
| 4 | 1.96 | 9.94 | 130 | 10.2808 | 10.277 | 4 | 12 | 1.2579 | 130 | 49.9929 | 49.998 | 1.33 | 1.52 | 130.07 | 130.02 |
| 4.5 | 1.96 | 9.95 | 130.1 | 10.2914 | 10.277 | 4.5 | 12 | 1.2578 | 130 | 49.9758 | 49.998 | 1.5 | 1.52 | 130.01 | 130.02 |
| 5 | 1.96 | 9.93 | 130.1 | 10.2714 | 10.277 | 5 | 12 | 1.2582 | 129.9 | 50.039 | 49.998 | 1.67 | 1.52 | 130.01 | 130.02 |
| 5.5 | 1.96 | 9.95 | 130.2 | 10.2921 | 10.277 | 5.5 | 12 | 1.2579 | 130 | 49.9929 | 49.998 | 1.83 | 1.52 | 130.05 | 130.02 |
| 6 | 1.96 | 9.93 | 130.1 | 10.2714 | 10.277 | 6 | 12 | 1.2578 | 129.9 | 49.9707 | 49.998 | 2 | 1.52 | 130.02 | 130.02 |
| 6.5 | 1.96 | 9.94 | 130.1 | 10.2814 | 10.277 | 6.5 | 12 | 1.258 | 129.8 | 49.9997 | 49.998 | 2.17 | 1.52 | 129.99 | 130.02 |
| 7 | 1.96 | 9.93 | 130.2 | 10.2721 | 10.277 | 7 | 12 | 1.2578 | 129.8 | 49.9655 | 49.998 | 2.33 | 1.52 | 130.02 | 130.02 |
| 7.5 | 1.96 | 9.95 | 130.4 | 10.2934 | 10.277 | 7.5 | 12 | 1.2579 | 129.7 | 49.9775 | 49.998 | 2.5 | 1.52 | 130.02 | 130.02 |
| 8 | 1.96 | 9.96 | 130.3 | 10.3027 | 10.277 | 8 | 12 | 1.258 | 129.7 | 49.9946 | 49.998 | 2.67 | 1.52 | 130.07 | 130.02 |
| 8.5 | 1.96 | 9.96 | 130.3 | 10.3027 | 10.277 | 8.5 | 12 | 1.2578 | 129.8 | 49.9655 | 49.998 | 2.83 | 1.52 | 129.9 | 130.02 |
| 9 | 1.96 | 9.94 | 130.4 | 10.2834 | 10.277 | 9 | 12 | 1.258 | 129.8 | 49.9997 | 49.998 | 3 | 1.52 | 129.94 | 130.02 |
| 9.5 | 1.96 | 9.94 | 130.4 | 10.2834 | 10.277 | 9.5 | 12 | 1.258 | 129.9 | 50.0049 | 49.998 | 3.17 | 1.52 | 129.93 | 130.02 |
| 10 | 1.96 | 9.93 | 130.2 | 10.2721 | 10.277 | 10 | 12 | 1.258 | 129.8 | 49.9997 | 49.998 | 3.33 | 1.52 | 129.92 | 130.02 |
| 10.5 | 1.96 | 9.91 | 130.2 | 10.2521 | 10.277 | 10.5 | 12 | 1.2579 | 129.8 | 49.9826 | 49.998 | 3.5 | 1.52 | 130.08 | 130.02 |
| 11 | 1.96 | 9.93 | 130.2 | 10.2721 | 10.277 | 11 | 12 | 1.2581 | 129.7 | 50.0117 | 49.998 | 3.67 | 1.52 | 130.08 | 130.02 |
| 11.5 | 1.96 | 9.93 | 130.2 | 10.2721 | 10.277 | 11.5 | 12 | 1.2577 | 129.6 | 49.9382 | 49.998 | 3.83 | 1.52 | 130.14 | 130.02 |
| 12 | 1.96 | 9.94 | 130.3 | 10.2827 | 10.277 | 12 | 12 | 1.258 | 129.8 | 49.9997 | 49.998 | 4 | 1.52 | 130.03 | 130.02 |
| 12.5 | 1.96 | 9.94 | 130.2 | 10.2821 | 10.277 | 12.5 | 12 | 1.258 | 129.8 | 49.9997 | 49.998 | 4.17 | 1.52 | 129.99 | 130.02 |
| 13 | 1.96 | 9.94 | 130.1 | 10.2814 | 10.277 | 13 | 12 | 1.2578 | 129.9 | 49.9707 | 49.998 | 4.33 | 1.52 | 129.91 | 130.02 |
| 13.5 | 1.96 | 9.94 | 130.1 | 10.2814 | 10.277 | 13.5 | 12 | 1.2578 | 129.8 | 49.9655 | 49.998 | 4.5 | 1.52 | 130.07 | 130.02 |
| 14 | 1.96 | 9.94 | 130.2 | 10.2821 | 10.277 | 14 | 12 | 1.2581 | 129.7 | 50.0117 | 49.998 | 4.67 | 1.52 | 130.06 | 130.02 |
| 14.5 | 1.96 | 9.93 | 130.2 | 10.2721 | 10.277 | 14.5 | 12 | 1.2583 | 129.8 | 50.051 | 49.998 | 4.83 | 1.52 | 130.08 | 130.02 |
| 15 | 2.04 | 9.94 | 129.9 | 10.2801 | 10.277 | 15 | 15 | 1.258 | 129.7 | 49.9946 | 49.998 | 5 | 1.52 | 130.06 | 130.02 |
| 15.5 | 2.04 | 9.91 | 130 | 10.2508 | 10.277 | 15.5 | 15 | 1.2579 | 129.6 | 49.9723 | 49.998 | 5.17 | 1.52 | 130.11 | 130.02 |
| 16 | 2.04 | 9.94 | 130.1 | 10.2814 | 10.277 | 16 | 15 | 1.2581 | 129.6 | 50.0065 | 49.998 | 5.33 | 1.52 | 129.95 | 130.02 |
| 16.5 | 2.04 | 9.92 | 129.8 | 10.2595 | 10.277 | 16.5 | 15 | 1.2585 | 129.6 | 50.0749 | 49.998 | 5.5 | 1.52 | 129.9 | 130.02 |
| 17 | 2.04 | 9.93 | 130 | 10.2708 | 10.277 | 17 | 15 | 1.2581 | 129.7 | 50.0117 | 49.998 | 5.67 | 1.52 | 129.97 | 130.02 |
| 17.5 | 2.04 | 9.94 | 130.2 | 10.2821 | 10.277 | 17.5 | 15 | 1.2578 | 129.7 | 49.9604 | 49.998 | 5.83 | 1.52 | 129.99 | 130.02 |
| 18 | 2.04 | 9.95 | 130.2 | 10.2921 | 10.2774 | 18 | 15 | 1.2583 | 129.5 | 50.0356 | 49.998 | 6 | 1.52 | 130.13 | 130.02 |
| 18.5 | 2.04 | 9.93 | 130.2 | 10.2721 | 10.2848 | 18.5 | 15 | 1.2582 | 129.5 | 50.0185 | 49.998 | 6.17 | 1.52 | 130.05 | 130.02 |
| 19 | 2.04 | 9.95 | 130.1 | 10.2914 | 10.2921 | 19 | 15 | 1.2581 | 129.4 | 49.9962 | 49.9889 | 6.33 | 1.52 | 130.13 | 130.02 |
| 19.5 | 2.04 | 9.97 | 130.1 | 10.3114 | 10.2993 | 19.5 | 15 | 1.2579 | 129.3 | 49.9569 | 49.9762 | 6.5 | 1.52 | 130.15 | 130.02 |
| 20 | 2.04 | 9.98 | 130.2 | 10.3221 | 10.3064 | 20 | 15 | 1.2579 | 129.2 | 49.9518 | 49.9637 | 6.67 | 1.52 | 130.09 | 130.02 |
| 20.5 | 2.04 | 9.98 | 130.1 | 10.3214 | 10.3134 | 20.5 | 15 | 1.2577 | 129.4 | 49.9279 | 49.9514 | 6.83 | 1.52 | 129.99 | 130.02 |
| 21 | 2.04 | 9.99 | 130.1 | 10.3314 | 10.3202 | 21 | 15 | 1.2575 | 129.5 | 49.8988 | 49.9393 | 7 | 1.52 | 130.2 | 130.02 |
| 21.5 | 2.04 | 9.99 | 130.1 | 10.3314 | 10.327 | 21.5 | 15 | 1.2579 | 129.5 | 49.9672 | 49.9274 | 7.17 | 1.52 | 130.16 | 130.02 |
| 22 | 2.04 | 9.99 | 130 | 10.3308 | 10.3337 | 22 | 15 | 1.2578 | 129.5 | 49.9501 | 49.9157 | 7.33 | 1.52 | 129.96 | 130.02 |
| 22.5 | 2.04 | 10.01 | 130 | 10.3508 | 10.3402 | 22.5 | 15 | 1.2573 | 129.6 | 49.8698 | 49.9043 | 7.5 | 1.52 | 129.96 | 130.02 |
| 23 | 2.04 | 10.01 | 130 | 10.3508 | 10.3467 | 23 | 15 | 1.2575 | 129.6 | 49.904 | 49.893 | 7.67 | 1.52 | 130.12 | 130.02 |
| 23.5 | 2.04 | 10 | 129.9 | 10.3401 | 10.3531 | 23.5 | 15 | 1.2574 | 129.7 | 49.892 | 49.8819 | 7.83 | 1.52 | 130.01 | 130.02 |
| 24 | 2.04 | 10.01 | 129.9 | 10.3501 | 10.3594 | 24 | 15 | 1.2571 | 129.7 | 49.8407 | 49.8711 | 8 | 1.52 | 130.06 | 130.02 |
| 24.5 | 2.04 | 10.04 | 129.9 | 10.3801 | 10.3656 | 24.5 | 15 | 1.2572 | 129.8 | 49.863 | 49.8604 | 8.17 | 1.52 | 130.03 | 130.02 |
| 25 | 2.04 | 10.03 | 129.8 | 10.3695 | 10.3717 | 25 | 15 | 1.2571 | 130 | 49.8561 | 49.8499 | 8.33 | 1.52 | 130.09 | 130.02 |
| 25.5 | 2.04 | 10.03 | 129.7 | 10.3689 | 10.3777 | 25.5 | 15 | 1.2569 | 130.2 | 49.8322 | 49.8396 | 8.5 | 1.52 | 130.14 | 130.02 |
| 26 | 2.04 | 10.03 | 129.7 | 10.3689 | 10.3837 | 26 | 15 | 1.2568 | 130.1 | 49.81 | 49.8294 | 8.67 | 1.52 | 130.11 | 130.02 |
| 26.5 | 2.04 | 10.05 | 129.6 | 10.3882 | 10.3895 | 26.5 | 15 | 1.2568 | 130.1 | 49.81 | 49.8195 | 8.83 | 1.52 | 130.01 | 130.02 |
| 27 | 2.04 | 10.08 | 129.6 | 10.4182 | 10.3953 | 27 | 15 | 1.2567 | 130 | 49.7877 | 49.8097 | 9 | 1.52 | 130.25 | 130.02 |
| 27.5 | 2.04 | 10.07 | 129.6 | 10.4082 | 10.4009 | 27.5 | 15 | 1.2567 | 130 | 49.7877 | 49.8001 | 9.17 | 1.52 | 130.06 | 130.02 |

… (725 more rows in the original file)
