# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HTW-CR-0417\_HT4\_VCM\_Requirements\_RevF.xlsx

[Open the file](inputs/HTW-CR-0417_HT4_VCM_Requirements_RevF.xlsx) · Excel workbook, 31 KB

**Sheet: Cover**

| Harborcreek Truck Works, Inc. |   |   |   |
|---|---|---|---|
| HT4 Terminal Tractor: VCM Feature Requirements |   |   |   |
| Document no. | HTW-CR-0417 |   |   |
| Revision | F |   |   |
| Revision date | 2026-07-17 |   |   |
| Status | Released |   |   |
| Applies to | HT4 4x2, MY26 and later, 6.7 L diesel (Tamarack TE-67), 6-speed automatic |   |   |
| Controller | VCM hardware 3.2 |   |   |
| Owner | Controls Engineering (L. Luna) |   |   |
| Approvals | L. Luna (Controls), S. Wong (Embedded SW), C. Ward (Test), E. Mason (Doc Control) |   |   |
| Revision history |   |   |   |
| Rev | Date | By | Summary |
| A | 2024-09-06 | J. Warren | First release, carried over from HT3 relay logic |
| B | 2024-11-22 | J. Warren | Boom hydraulics fast idle added (BHY) |
| C | 2025-03-14 | L. Luna | Parked regen (RGN) and alert priorities |
| D | 2025-08-01 | J. Warren | Cab HVAC moved from standalone panel to VCM (HVC) |
| E | 2026-02-13 | J. Warren | Telematics status message (TEL), calibration sets split out by customer |
| F | 2026-07-17 | J. Warren | High idle run limit and lockout; seat start interlock retired; DTC tab added |
| Features in this document |   |   |   |
| Code | First rev | SW owner | Feature |
| PWR | A | Embedded SW | Power mode and start control |
| ESA | B | Embedded SW | Engine speed request arbitration |
| BHY | B | Embedded SW | Fifth wheel boom hydraulics and fast idle |
| HID | A | Embedded SW | Battery charge high idle |
| RGN | C | Embedded SW | Parked regeneration request |
| HVC | D | Embedded SW | Cab HVAC control |
| LTG | A | Embedded SW | Exterior lighting and beacon |
| DSP | C | Embedded SW | Operator alerts |
| DGN | A | Embedded SW | Diagnostics |
| TEL | E | Embedded SW | Telematics data |
| Calibration sets |   |   |   |
| Code | First rev | Base | Used on |
| STD | A |   | All stock and dealer orders |
| KLD | E | STD | Keystone Lakes Distribution |
| PRT | E | STD | Port and intermodal package (sealed lamps, 32 km/h governor) |

**Sheet: Conventions**

| Conventions for writing and changing requirements |   |
|---|---|
| No. | Rule |
| 1 | One requirement per row, one "shall" per row. It has to be something Test can pass or fail. |
| 2 | ID is the feature code plus three digits (BHY-004). IDs are never reused or renumbered. A dropped requirement stays in place with status Retired. |
| 3 | Anything we may want to tune is a parameter on the Parameters tab and is called by name in the text in square brackets, e.g. \[P\_HID\_Rpm\]. No bare tunable numbers in requirement text. |
| 4 | Signals, outputs and modes are called by the exact name on the Signals and Power Modes tabs. |
| 5 | Default tolerances, unless the row says otherwise: timers +/-2 % or +/-0.5 s, whichever is larger; outputs respond within 250 ms of the condition becoming true. |
| 6 | Every feature says what it does when each input it relies on is missing, out of range, or reports error / not available. |
| 7 | Units are SI (km/h, kPa, degC, V, s). If a customer or supplier document gives US units, quote the original figure in the Rationale column. A threshold compared with a bus signal is set on a step the signal can actually resolve. |
| 8 | Source names the document and clause or decision number the row came from. Derived rows say "Derived" and name the parent requirement. |
| 9 | Verification method: T test, A analysis, I inspection, D demonstration. Level: Bench, HIL, Vehicle. |
| 10 | Status: Proposed (with SW and Test for review), Released, Retired. New and changed rows go out as Proposed. |
| 11 | "Last rev" is the revision in which the row was added or last changed. |
| 12 | When an existing row changes, edit it in place and record old and new wording on the Change Log. Same for parameters, signals, modes, alerts and DTCs. |
| 13 | Type: F functional, I interface, H operator interface, X interaction with another feature, G degraded operation, D diagnostic or data. |
| 14 | Feature rows run in this order where they apply: enable and arming, main function, operator interface, interactions, degraded operation, diagnostics and data. |
| 15 | Every pair of features that can act at the same time gets a line on the Interactions tab with the row that settles it. |

**Sheet: Requirements**

| Feature requirements, HTW-CR-0417 Rev F |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Req ID | Feature | Type | Requirement | Rationale | Source | Parameters | Signals | Verif. method | Verif. level | Status | Last rev |
| PWR-001 | PWR | F | The VCM shall set VCM\_PwrMode from the key switch inputs as defined on the Power Modes tab. |   | HT3 wiring 88-1042 |   | KEY\_ACC, KEY\_IGN, KEY\_ST, VCM\_PwrMode | T | Bench | Released | A |
| PWR-002 | PWR | F | The VCM shall energize RUN\_RLY\_CMD whenever KEY\_IGN is active. | Run relay feeds switched ignition to ECM, TCM and ABS. | HT3 wiring 88-1042 |   | KEY\_IGN, RUN\_RLY\_CMD | T | Bench | Released | A |
| PWR-003 | PWR | F | The VCM shall de-energize RUN\_RLY\_CMD when KEY\_IGN becomes inactive. |   | HT3 wiring 88-1042 |   | KEY\_IGN, RUN\_RLY\_CMD | T | Bench | Released | A |
| PWR-004 | PWR | F | The VCM shall energize STR\_RLY\_CMD only while KEY\_ST is active, TRN\_NEUTRAL is active and EngSpeed is below \[P\_PWR\_CrankInhibitRpm\]. | Neutral start; no crank into a running engine. | Derived from HT3 start circuit | P\_PWR\_CrankInhibitRpm | KEY\_ST, TRN\_NEUTRAL, EngSpeed, STR\_RLY\_CMD | T | HIL | Released | F |
| PWR-005 | PWR | F | The VCM shall de-energize STR\_RLY\_CMD when EngSpeed exceeds \[P\_PWR\_CrankOutRpm\]. |   | Starter supplier data sheet | P\_PWR\_CrankOutRpm | EngSpeed, STR\_RLY\_CMD | T | HIL | Released | A |
| PWR-006 | PWR | F | The VCM shall limit continuous cranking to \[P\_PWR\_CrankMaxTime\] and then block cranking for \[P\_PWR\_CrankRestTime\]. | Starter thermal limit. | Starter supplier data sheet | P\_PWR\_CrankMaxTime, P\_PWR\_CrankRestTime | STR\_RLY\_CMD | T | HIL | Released | C |
| PWR-007 | PWR | F | The VCM shall energize ACC\_RLY\_CMD in power modes ACC and RUN and de-energize it in OFF and CRANK. | Accessory relay feeds radio, cab outlets, dome and wiper park. | HT3 wiring 88-1042 |   | VCM\_PwrMode, ACC\_RLY\_CMD | T | Bench | Released | A |
| PWR-008 | PWR | F | In power mode ACC the VCM shall de-energize ACC\_RLY\_CMD after \[P\_PWR\_AccTimeout\], or sooner if BatVolt\_VCM stays below \[P\_PWR\_AccVoltMin\] for 60 s. | Dead battery complaints, 2025 warranty. | Service request SR-2025-031 | P\_PWR\_AccTimeout, P\_PWR\_AccVoltMin | VCM\_PwrMode, BatVolt\_VCM, ACC\_RLY\_CMD | T | Bench | Released | D |
| PWR-009 | PWR | F | The VCM shall stay awake for \[P\_PWR\_AfterRunTime\] after power mode OFF is entered, to finish memory writes. |   | SW request | P\_PWR\_AfterRunTime | VCM\_PwrMode | T | Bench | Released | E |
| PWR-010 | PWR | F | The VCM shall block cranking when the seat switch reads unoccupied. | Retired: techs start from the step for pre-trip checks. | Service request SR-2025-044 |   |   | T | HIL | Retired | F |
| ESA-001 | ESA | I | The VCM shall be the only vehicle controller that sends TSC1 engine speed requests to the ECM. |   | Design review 2024-10 |   | TSC1\_ReqSpeed | I | Bench | Released | B |
| ESA-002 | ESA | F | When more than one feature requests an engine speed, the VCM shall send the highest requested speed. |   | Design review 2024-10 |   | TSC1\_ReqSpeed | T | HIL | Released | B |
| ESA-003 | ESA | F | The VCM shall send a speed request above low idle only when VehSpeed is below \[P\_ESA\_MaxVehSpeed\]. |   | Design review 2024-10 | P\_ESA\_MaxVehSpeed | VehSpeed, TSC1\_ReqSpeed | T | HIL | Released | B |
| ESA-004 | ESA | F | The VCM shall ramp the requested speed at no more than \[P\_ESA\_RampRate\]. | Driver comments on surge. | Test report TR-0388 | P\_ESA\_RampRate | TSC1\_ReqSpeed | T | Vehicle | Released | C |
| ESA-005 | ESA | F | When no feature is requesting an engine speed, the VCM shall send TSC1\_OvrMode = 00b (override disabled). |   | Design review 2024-10 |   | TSC1\_OvrMode | T | HIL | Released | B |
| BHY-001 | BHY | F | The VCM shall request \[P\_BHY\_FastIdleRpm\] while BOOM\_UP\_SW or BOOM\_DN\_SW is active and the engine is running. | Pump is engine driven; lift time target 6 s at rated fifth wheel load. | Product spec 2.6 | P\_BHY\_FastIdleRpm | BOOM\_UP\_SW, BOOM\_DN\_SW, TSC1\_ReqSpeed | T | Vehicle | Released | B |
| BHY-002 | BHY | F | The VCM shall hold the fast idle request for \[P\_BHY\_HoldTime\] after both boom switches are released. | Drivers feather the switch when coupling. | Test report TR-0361 | P\_BHY\_HoldTime | BOOM\_UP\_SW, BOOM\_DN\_SW | T | HIL | Released | B |
| BHY-003 | BHY | F | The VCM shall block boom raise when VehSpeed is above \[P\_BHY\_MaxVehSpeed\]. |   | Product spec 2.6 | P\_BHY\_MaxVehSpeed | VehSpeed, BOOM\_UP\_SW | T | HIL | Released | B |
| BHY-004 | BHY | G | If BOOM\_UP\_SW and BOOM\_DN\_SW are active together for more than 0.5 s, the VCM shall command neither direction and set DTC 520206. |   | FMEA line 41 |   | BOOM\_UP\_SW, BOOM\_DN\_SW | T | HIL | Released | F |
| BHY-005 | BHY | D | The VCM shall set BHY\_Active to 01b from the first boom switch press until the hold time in BHY-002 has ended. |   | SW request |   | BHY\_Active | T | HIL | Released | E |
| HID-001 | HID | F | The VCM shall allow battery charge high idle only when PRK\_BRK\_SW is set, TRN\_NEUTRAL is active and the engine is running. |   | HT3 carryover |   | PRK\_BRK\_SW, TRN\_NEUTRAL, EngSpeed | T | HIL | Released | A |
| HID-002 | HID | F | The VCM shall request \[P\_HID\_Rpm\] when BatVolt\_VCM stays below \[P\_HID\_VoltOn\] for \[P\_HID\_OnDelay\]. |   | HT3 carryover | P\_HID\_Rpm, P\_HID\_VoltOn, P\_HID\_OnDelay | BatVolt\_VCM, TSC1\_ReqSpeed | T | HIL | Released | A |
| HID-003 | HID | F | The VCM shall end the high idle request when BatVolt\_VCM stays above \[P\_HID\_VoltOff\] for \[P\_HID\_OffDelay\]. |   | HT3 carryover | P\_HID\_VoltOff, P\_HID\_OffDelay | BatVolt\_VCM | T | HIL | Released | A |
| HID-004 | HID | F | The VCM shall end the high idle request after \[P\_HID\_MaxTime\] and not start another for \[P\_HID\_Lockout\]. | Failed alternators had trucks at 1000 rpm all shift. | Service request SR-2026-009 | P\_HID\_MaxTime, P\_HID\_Lockout |   | T | HIL | Released | F |
| HID-005 | HID | D | The VCM shall set DTC 520205 when HID-004 ends a high idle request. |   | Service request SR-2026-009 |   |   | T | HIL | Released | F |
| HID-006 | HID | D | The VCM shall set HID\_Active to 01b while it is requesting battery charge high idle. |   | SW request |   | HID\_Active | T | HIL | Released | E |
| RGN-001 | RGN | H | The VCM shall show alert 9 when DPF\_Status is 010b or 011b. |   | Engine installation manual |   | DPF\_Status | T | HIL | Released | C |
| RGN-002 | RGN | F | The VCM shall set DPF\_RegenForce to 01b when REGEN\_SW is held for \[P\_RGN\_HoldTime\] with PRK\_BRK\_SW set and TRN\_NEUTRAL active. |   | Engine installation manual | P\_RGN\_HoldTime | REGEN\_SW, PRK\_BRK\_SW, TRN\_NEUTRAL, DPF\_RegenForce | T | Vehicle | Released | C |
| RGN-003 | RGN | F | The VCM shall set DPF\_RegenInhibit to 01b while REGEN\_INH\_SW is on. | Some yards do not allow regen indoors. | Engine installation manual |   | REGEN\_INH\_SW, DPF\_RegenInhibit | T | HIL | Released | C |
| RGN-004 | RGN | F | The VCM shall set DPF\_RegenForce to 00b if PRK\_BRK\_SW is released or TRN\_NEUTRAL becomes inactive. |   | Engine installation manual |   | PRK\_BRK\_SW, TRN\_NEUTRAL, DPF\_RegenForce | T | HIL | Released | C |
| RGN-005 | RGN | H | The VCM shall show alert 10 while DPF\_RegenActive is 01b. | Hot exhaust. | Engine installation manual |   | DPF\_RegenActive | T | HIL | Released | C |
| HVC-001 | HVC | F | The VCM shall allow HVAC blower operation in power mode RUN only. | Blower draws up to 22 A. | HVAC panel change 2025-06 |   | VCM\_PwrMode, BLOWER\_PWM | T | Bench | Released | D |
| HVC-002 | HVC | F | The VCM shall request \[P\_HVC\_IdleUpRpm\] when AC\_SW is on and AmbientTemp is at or above \[P\_HVC\_IdleUpTemp\]. |   | Test report TR-0402 | P\_HVC\_IdleUpRpm, P\_HVC\_IdleUpTemp | AC\_SW, AmbientTemp, TSC1\_ReqSpeed | T | Vehicle | Released | D |
| HVC-003 | HVC | F | The VCM shall end the A/C idle-up when AmbientTemp falls \[P\_HVC\_TempHyst\] below \[P\_HVC\_IdleUpTemp\]. |   | Test report TR-0402 | P\_HVC\_TempHyst, P\_HVC\_IdleUpTemp | AmbientTemp | T | HIL | Released | D |
| HVC-004 | HVC | G | If AmbientTemp is missing or invalid, the VCM shall not request A/C idle-up. |   | FMEA line 57 |   | AmbientTemp | T | HIL | Released | D |
| LTG-001 | LTG | F | The VCM shall energize BEACON\_RLY\_CMD while BEACON\_SW is on and power mode is RUN. |   | Product spec 4.2 |   | BEACON\_SW, VCM\_PwrMode, BEACON\_RLY\_CMD | T | Bench | Released | A |
| LTG-002 | LTG | F | The VCM shall flash the hazard lamps while HAZ\_SW is on, in every power mode. | FMVSS 108. | Product spec 4.2 |   | HAZ\_SW, HAZ\_CMD | T | Bench | Released | A |
| LTG-003 | LTG | F | The VCM shall allow the rear work lamps in power modes ACC and RUN. |   | Product spec 4.2 |   | WORK\_SW, VCM\_PwrMode, WORK\_CMD | T | Bench | Released | A |
| LTG-004 | LTG | F | The VCM shall turn on the marker and tail lamps while MARKER\_SW is on and power mode is ACC or RUN. |   | Product spec 4.2 |   | MARKER\_SW, VCM\_PwrMode, MARKER\_CMD | T | Bench | Released | A |
| LTG-005 | LTG | F | The VCM shall turn on the headlamps while HEAD\_SW is on and power mode is RUN. |   | Product spec 4.2 |   | HEAD\_SW, VCM\_PwrMode, HEAD\_CMD | T | Bench | Released | A |
| LTG-006 | LTG | F | The VCM shall turn on the backup lamps and alarm while CurrentGear is below 0. |   | Product spec 4.2 |   | CurrentGear, BACKUP\_CMD | T | Vehicle | Released | A |
| DSP-001 | DSP | H | The VCM shall request operator alerts from the cluster by the alert numbers on the Alerts tab. |   | Cluster supplier ICD 3.1 |   | DSP\_AlertID | T | HIL | Released | C |
| DSP-002 | DSP | H | When more than one alert is active, the VCM shall send the one with the highest priority (1 is highest), then the most recent. |   | Cluster supplier ICD 3.1 |   | DSP\_AlertID | T | HIL | Released | C |
| DSP-003 | DSP | H | The VCM shall show alert 2 when KEY\_IGN is active and EngOilPress is below \[P\_DSP\_OilPressMin\], or not received, for 3 s, starting 10 s after KEY\_IGN becomes active. |   | Engine installation manual | P\_DSP\_OilPressMin | KEY\_IGN, EngOilPress | T | HIL | Released | C |
| DSP-004 | DSP | H | The VCM shall show alert 6 when KEY\_IGN is active and BatVolt\_VCM is below \[P\_DSP\_BatLow\] for 10 s. |   | HT3 carryover | P\_DSP\_BatLow | KEY\_IGN, BatVolt\_VCM | T | HIL | Released | A |
| DSP-005 | DSP | H | The VCM shall show alert 1 and sound buzzer pattern B1 when KEY\_IGN is active and AirPress\_Ckt1 or AirPress\_Ckt2 is below \[P\_DSP\_AirLow\]. | FMVSS 121 S5.1.5 low pressure warning, 60 psi, with ignition on. | Compliance file C-12 | P\_DSP\_AirLow | KEY\_IGN, AirPress\_Ckt1, AirPress\_Ckt2 | T | Vehicle | Released | C |
| DSP-006 | DSP | H | The VCM shall clear a priority 3 or 4 alert from the cluster when DSP\_OK is pressed, if the Alerts tab lists it as clearable. |   | Cluster supplier ICD 3.1 |   | DSP\_OK | T | HIL | Released | C |
| DSP-007 | DSP | I | Each alert shall use no more than two lines of 20 characters. | Cluster font limit. | Cluster supplier ICD 3.1 |   | DSP\_AlertID | I | Bench | Released | C |
| DGN-001 | DGN | D | The VCM shall set DTC 520201 when KEY\_IGN is active and any periodic message on the Signals tab with a source other than the VCM is missing for five times its period. | Source address is stored with the DTC. | SW request |   | KEY\_IGN | T | HIL | Released | C |
| DGN-002 | DGN | D | The VCM shall record an engine stall event (DTC 520202) when EngSpeed falls below \[P\_DGN\_StallRpm\] for 1 s with KEY\_IGN active, after the engine has been running for 10 s or more. | Warranty wants stall counts. | Service request SR-2025-017 | P\_DGN\_StallRpm | KEY\_IGN, EngSpeed | T | HIL | Released | C |
| DGN-003 | DGN | D | The VCM shall set DTC 520203 when RUN\_RLY\_FB disagrees with RUN\_RLY\_CMD for 500 ms. | Welded or open relay. | FMEA line 12 |   | RUN\_RLY\_CMD, RUN\_RLY\_FB | T | Bench | Released | A |
| DGN-004 | DGN | D | The VCM shall set DTC 520204 when an analog input is outside its valid range for 2 s. |   | FMEA line 14 |   | BatVolt\_VCM, AirPress\_Ckt1, AirPress\_Ckt2 | T | Bench | Released | A |
| DGN-005 | DGN | D | The VCM shall report active DTCs in DM1. |   | SAE J1939-73 |   |   | T | HIL | Released | A |
| TEL-001 | TEL | D | The VCM shall send VCM\_FeatSts (PGN 65300) every 1000 ms in every power mode except OFF. |   | Telematics supplier ICD 1.4 |   | VCM\_PwrMode | T | HIL | Released | E |
| TEL-002 | TEL | D | The VCM shall add to IdleHours while the engine is running and VehSpeed is below 1 km/h. |   | Telematics supplier ICD 1.4 |   | EngSpeed, VehSpeed, IdleHours | T | HIL | Released | E |
| TEL-003 | TEL | D | The VCM shall keep telematics counters through battery disconnect. |   | Telematics supplier ICD 1.4 |   | IdleHours | T | Bench | Released | E |
| TEL-004 | TEL | I | The VCM shall send reserved bits in VCM\_FeatSts as 1. |   | SAE J1939-71 |   |   | T | HIL | Released | E |

**Sheet: Power Modes**

| Power modes and what is powered in each |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mode | VCM\_PwrMode | Entered when | Left when | RUN\_RLY\_CMD | ACC\_RLY\_CMD | STR\_RLY\_CMD | Beacon | Hazards | Markers / tail | Headlamps | Rear work lamps | HVAC blower | Cluster |
| OFF | 0 | KEY\_ACC, KEY\_IGN and KEY\_ST all inactive | Any key input active | Off | Off | Off | Off | By switch | Off | Off | Off | Off | Off (VCM asleep after PWR-009) |
| ACC | 1 | KEY\_ACC active, KEY\_IGN inactive | KEY\_IGN active, or key off | Off | On (see PWR-008) | Off | Off | By switch | By switch | Off | By switch | Off | On |
| RUN | 2 | KEY\_IGN active, KEY\_ST inactive | KEY\_ST active, or KEY\_IGN inactive | On | On | Off | By switch | By switch | By switch | By switch | By switch | By panel | On |
| CRANK | 3 | KEY\_IGN and KEY\_ST active | KEY\_ST inactive | On | Off | Per PWR-004 | Off | By switch | Off | Off | Off | Off | On |
| Key switch has four positions: OFF, ACC, ON, START (spring return to ON). KEY\_IGN is active in ON and START. VCM\_PwrMode values 4 to 6 are spare, 7 = not available. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cluster and VCM are on unswitched battery. The cluster stays lit as long as it receives VCM\_FeatSts. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Signals**

| Signals and I/O |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Signal | Source | Destination | Pin / bus | PGN | SPN | Message and position (byte.bit) | Length | Scale per bit | Offset | Unit | Period (ms) | Description / states | Used by | Note |
| KEY\_ACC | Key switch | VCM | DIN 1 |   |   |   |   |   |   |   |   | Active in ACC and ON | PWR |   |
| KEY\_IGN | Key switch | VCM | DIN 2 |   |   |   |   |   |   |   |   | Active in ON and START | PWR, DSP, DGN |   |
| KEY\_ST | Key switch | VCM | DIN 3 |   |   |   |   |   |   |   |   | Active in START | PWR |   |
| PRK\_BRK\_SW | Pressure switch, park circuit | VCM | DIN 4 |   |   |   |   |   |   |   |   | Set = spring brakes applied | HID, RGN | VCM also sends it as SPN 70 |
| TRN\_NEUTRAL | TCM | VCM | DIN 5 |   |   |   |   |   |   |   |   | Active in neutral (start enable wire) | PWR, HID, RGN | Follows TCM ignition |
| BOOM\_UP\_SW | Console | VCM | DIN 6 |   |   |   |   |   |   |   |   | Momentary | BHY |   |
| BOOM\_DN\_SW | Console | VCM | DIN 7 |   |   |   |   |   |   |   |   | Momentary | BHY |   |
| REGEN\_SW | Dash | VCM | DIN 8 |   |   |   |   |   |   |   |   | Momentary | RGN |   |
| REGEN\_INH\_SW | Dash | VCM | DIN 9 |   |   |   |   |   |   |   |   | Latching | RGN |   |
| AC\_SW | HVAC panel | VCM | LIN |   |   |   |   |   |   |   |   |   | HVC |   |
| BEACON\_SW | Dash | VCM | DIN 10 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| HAZ\_SW | Column | VCM | DIN 11 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| MARKER\_SW | Dash | VCM | DIN 12 |   |   |   |   |   |   |   |   | Latching | LTG | Same rocker as HEAD\_SW, first position |
| HEAD\_SW | Dash | VCM | DIN 13 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| WORK\_SW | Dash | VCM | DIN 15 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| BatVolt\_VCM | VCM supply pin | VCM | AIN 1 |   |   |   |   |   |   |   |   | 0 to 18 V, 0.05 V steps | PWR, HID, DSP |   |
| RUN\_RLY\_CMD | VCM | Run relay K1 | HSO 1 |   |   |   |   |   |   |   |   | Feeds ECM, TCM and ABS switched ignition | PWR, DGN |   |
| RUN\_RLY\_FB | Run relay K1 output | VCM | DIN 16 |   |   |   |   |   |   |   |   |   | DGN |   |
| ACC\_RLY\_CMD | VCM | Accessory relay K2 | HSO 2 |   |   |   |   |   |   |   |   | Radio, outlets, dome, wiper park | PWR |   |
| STR\_RLY\_CMD | VCM | Starter relay K3 | HSO 3 |   |   |   |   |   |   |   |   |   | PWR |   |
| BEACON\_RLY\_CMD | VCM | Beacon relay K5 | HSO 4 |   |   |   |   |   |   |   |   |   | LTG |   |
| HAZ\_CMD | VCM | Hazard lamps | HSO 5 |   |   |   |   |   |   |   |   |   | LTG |   |
| MARKER\_CMD | VCM | Marker and tail lamps | HSO 6 |   |   |   |   |   |   |   |   |   | LTG |   |
| HEAD\_CMD | VCM | Headlamps | HSO 7 |   |   |   |   |   |   |   |   |   | LTG |   |
| WORK\_CMD | VCM | Rear work lamps | HSO 8 |   |   |   |   |   |   |   |   |   | LTG |   |
| BACKUP\_CMD | VCM | Backup lamps and alarm | HSO 9 |   |   |   |   |   |   |   |   |   | LTG |   |
| BLOWER\_PWM | VCM | Blower driver | PWM 1 |   |   |   |   |   |   |   |   |   | HVC |   |
| EngSpeed | ECM | VCM | J1939 | 61444 | 190 | EEC1 4-5 | 16 bit | 0.125 | 0 | rpm | 20 |   | PWR, HID, DGN, TEL | Engine running = above 500 rpm for 2 s |
| AccelPedal | ECM | VCM | J1939 | 61443 | 91 | EEC2 2 | 8 bit | 0.4 | 0 | % | 50 |   | Not used yet |   |
| VehSpeed | ECM | VCM | J1939 | 65265 | 84 | CCVS1 2-3 | 16 bit | 1/256 | 0 | km/h | 100 |   | ESA, BHY, TEL |   |
| EngCoolantTemp | ECM | VCM | J1939 | 65262 | 110 | ET1 1 | 8 bit | 1 | -40 | degC | 1000 |   | Not used yet |   |
| EngOilPress | ECM | VCM | J1939 | 65263 | 100 | EFL/P1 4 | 8 bit | 4 | 0 | kPa | 500 |   | DSP |   |
| AmbientTemp | ECM | VCM | J1939 | 65269 | 171 | AMB 4-5 | 16 bit | 0.0312 | -273 | degC | 1000 | Sensor in grille | HVC |   |
| DPF\_Status | ECM | VCM | J1939 | 64892 | 3701 | DPFC1 2.5 | 3 bit |   |   |   | 1000 | 000 not needed, 001 lowest, 010 moderate, 011 highest | RGN |   |
| DPF\_RegenActive | ECM | VCM | J1939 | 64892 | 3700 | DPFC1 2.3 | 2 bit |   |   |   | 1000 | 00 not active, 01 active, 10 needed (about to start), 11 not available | RGN |   |
| DPF\_RegenInhibit | VCM | ECM | J1939 | 57344 | 3695 | CM1 6.1 | 2 bit |   |   |   | 1000 |   | RGN |   |
| DPF\_RegenForce | VCM | ECM | J1939 | 57344 | 3696 | CM1 6.3 | 2 bit |   |   |   | 1000 |   | RGN |   |
| CurrentGear | TCM | VCM | J1939 | 61445 | 523 | ETC2 4 | 8 bit | 1 | -125 | gear | 100 | 0 = neutral, negative = reverse | LTG |   |
| TSC1\_OvrMode | VCM | ECM | J1939 | 0 | 695 | TSC1 1.1 | 2 bit |   |   |   | 10 | 00 disabled, 01 speed control | ESA |   |
| TSC1\_ReqSpeed | VCM | ECM | J1939 | 0 | 898 | TSC1 2-3 | 16 bit | 0.125 | 0 | rpm | 10 |   | ESA, BHY, HID, HVC |   |
| AirPress\_Ckt1 | VCM | All | J1939 | 65198 | 1087 | AIR1 3 | 8 bit | 8 | 0 | kPa | 1000 | From VCM transducer, AIN 2 | DSP |   |
| AirPress\_Ckt2 | VCM | All | J1939 | 65198 | 1088 | AIR1 4 | 8 bit | 8 | 0 | kPa | 1000 | From VCM transducer, AIN 3 | DSP |   |
| DSP\_AlertID | VCM | Cluster | J1939 | 65302 | prop. | VCM\_Alert 1 | 8 bit | 1 | 0 |   | 250 | 0 = none. Byte 2 carries a 0-255 countdown value the cluster can print as "##" | DSP |   |
| DSP\_OK | Cluster | VCM | J1939 | 65301 | prop. | CLU\_Btn 1.1 | 2 bit |   |   |   | 100 | 01 pressed | DSP |   |
| VCM\_PwrMode | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.1 | 3 bit |   |   |   | 1000 | See Power Modes tab | PWR, TEL |   |
| BHY\_Active | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.4 | 2 bit |   |   |   | 1000 |   | BHY |   |
| HID\_Active | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.6 | 2 bit |   |   |   | 1000 |   | HID |   |
| (reserved) | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.8 | 1 bit |   |   |   | 1000 |   |   |   |
| (reserved) | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 2-6 | 40 bit |   |   |   | 1000 | Bytes 2 to 6 free |   |   |
| IdleHours | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 7-8 | 16 bit | 0.1 | 0 | h | 1000 |   | TEL |   |

**Sheet: Parameters**

| Calibration parameters |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Parameter | Feature | Description | Unit | STD | KLD | PRT | Min | Max | Step | Access | Used in |
| P\_PWR\_CrankInhibitRpm | PWR | No crank above this speed | rpm | 50 | 50 | 50 | 25 | 200 | 25 | Engineering | PWR-004 |
| P\_PWR\_CrankOutRpm | PWR | Starter release speed | rpm | 450 | 450 | 450 | 350 | 600 | 25 | Engineering | PWR-005 |
| P\_PWR\_CrankMaxTime | PWR | Longest continuous crank | s | 15 | 15 | 15 | 5 | 30 | 1 | Engineering | PWR-006 |
| P\_PWR\_CrankRestTime | PWR | Rest after a full crank | s | 30 | 30 | 30 | 15 | 120 | 5 | Engineering | PWR-006 |
| P\_PWR\_AccTimeout | PWR | Accessory feed time limit in ACC | s | 1800 | 1800 | 1800 | 300 | 7200 | 60 | Dealer | PWR-008 |
| P\_PWR\_AccVoltMin | PWR | Accessory feed battery cutoff | V | 12 | 12 | 12 | 11.5 | 12.5 | 0.05 | Engineering | PWR-008 |
| P\_PWR\_AfterRunTime | PWR | VCM awake time after key off | s | 120 | 120 | 120 | 30 | 600 | 10 | Engineering | PWR-009 |
| P\_ESA\_MaxVehSpeed | ESA | No raised idle above this speed | km/h | 8 | 8 | 8 | 3 | 15 | 1 | Engineering | ESA-003 |
| P\_ESA\_RampRate | ESA | Engine speed request ramp | rpm/s | 200 | 200 | 200 | 50 | 500 | 50 | Engineering | ESA-004 |
| P\_BHY\_FastIdleRpm | BHY | Boom fast idle | rpm | 1200 | 1200 | 1300 | 900 | 1500 | 25 | Engineering | BHY-001 |
| P\_BHY\_HoldTime | BHY | Fast idle hold after switch release | s | 5 | 5 | 5 | 0 | 20 | 1 | Dealer | BHY-002 |
| P\_BHY\_MaxVehSpeed | BHY | No boom raise above this speed | km/h | 8 | 8 | 8 | 3 | 15 | 1 | Engineering | BHY-003 |
| P\_HID\_Rpm | HID | Battery charge idle speed | rpm | 1000 | 1000 | 1000 | 800 | 1200 | 25 | Engineering | HID-002 |
| P\_HID\_VoltOn | HID | Start high idle below | V | 12.8 | 12.8 | 12.8 | 12 | 13.2 | 0.05 | Engineering | HID-002 |
| P\_HID\_OnDelay | HID | Low voltage time before high idle | s | 30 | 30 | 30 | 5 | 120 | 5 | Engineering | HID-002 |
| P\_HID\_VoltOff | HID | End high idle above | V | 13.6 | 13.6 | 13.6 | 13.2 | 14.4 | 0.05 | Engineering | HID-003 |
| P\_HID\_OffDelay | HID | Good voltage time before ending | s | 120 | 120 | 120 | 30 | 600 | 10 | Engineering | HID-003 |
| P\_HID\_MaxTime | HID | Longest high idle run | s | 900 | 900 | 900 | 300 | 3600 | 60 | Engineering | HID-004 |
| P\_HID\_Lockout | HID | Wait before another high idle | s | 600 | 600 | 600 | 0 | 3600 | 60 | Engineering | HID-004 |
| P\_RGN\_HoldTime | RGN | Regen switch hold | s | 3 | 3 | 3 | 1 | 10 | 1 | Engineering | RGN-002 |
| P\_HVC\_IdleUpRpm | HVC | A/C idle-up speed | rpm | 800 | 800 | 800 | 700 | 900 | 25 | Engineering | HVC-002 |
| P\_HVC\_IdleUpTemp | HVC | A/C idle-up starts at | degC | 32 | 32 | 32 | 25 | 45 | 0.5 | Engineering | HVC-002 |
| P\_HVC\_TempHyst | HVC | A/C idle-up temperature hysteresis | degC | 2 | 2 | 2 | 0.5 | 5 | 0.5 | Engineering | HVC-003 |
| P\_DSP\_OilPressMin | DSP | Low oil pressure alert | kPa | 68 | 68 | 68 | 40 | 200 | 4 | Engineering | DSP-003 |
| P\_DSP\_BatLow | DSP | Low battery alert | V | 11.8 | 11.8 | 11.8 | 11 | 12.5 | 0.05 | Engineering | DSP-004 |
| P\_DSP\_AirLow | DSP | Low air alert | kPa | 416 | 416 | 416 | 416 | 480 | 8 | None (fixed) | DSP-005 |
| P\_DGN\_StallRpm | DGN | Stall detection speed | rpm | 300 | 300 | 300 | 200 | 400 | 25 | Engineering | DGN-002 |

**Sheet: Alerts**

| Operator alerts (14 to 31 open) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Alert | Line 1 (max 20) | Line 2 (max 20) | Priority | Buzzer | Raised by | Clears on | Clearable with OK |
| 1 | LOW AIR PRESSURE | STOP SAFELY | 1 | B1 | DSP-005 | Condition gone | No |
| 2 | LOW OIL PRESSURE | STOP ENGINE | 1 | B1 | DSP-003 | Condition gone | No |
| 3 | ENGINE HOT | REDUCE LOAD | 1 | B1 | ECM lamp | Condition gone | No |
| 4 | CHECK ENGINE | SEE SERVICE | 3 | B3 | ECM lamp | Condition gone | Yes |
| 5 | CHECK TRANSMISSION | SEE SERVICE | 3 | B3 | TCM lamp | Condition gone | Yes |
| 6 | LOW BATTERY | CHECK CHARGING | 3 | B3 | DSP-004 | Condition gone | Yes |
| 7 | BOOM SWITCH FAULT | SEE SERVICE | 3 | B3 | BHY-004 | Key cycle | Yes |
| 8 | BOOM LOCKED | SLOW DOWN TO RAISE | 4 | None | BHY-003 | Condition gone | Yes |
| 9 | REGEN NEEDED | PARK AND HOLD REGEN | 3 | B3 | RGN-001 | Condition gone | Yes |
| 10 | REGEN IN PROGRESS | EXHAUST IS HOT | 3 | None | RGN-005 | Condition gone | No |
| 11 | DEF LOW | REFILL SOON | 3 | B3 | ECM lamp | Condition gone | Yes |
| 12 | WAIT TO START |   | 2 | None | ECM lamp | Condition gone | No |
| 13 | STARTER RESTING | WAIT ## SEC | 4 | None | PWR-006 | Condition gone | No |
| Priority: 1 critical, 2 warning, 3 caution, 4 information. |   |   |   |   |   |   |   |
| Buzzer: B1 continuous, B2 one beep per second, B3 single chirp. |   |   |   |   |   |   |   |

**Sheet: DTCs**

| VCM diagnostic trouble codes (520207 to 520230 open) |   |   |   |   |   |
|---|---|---|---|---|---|
| SPN | Description | FMI | Set by | Lamp | Clears on |
| 520201 | J1939 message missing | 9 | DGN-001 | Amber | Message back for 10 s |
| 520202 | Engine stall event | 31 | DGN-002 | None (event only) | Logged, count kept |
| 520203 | Run relay disagrees with command | 7 | DGN-003 | Amber | Key cycle |
| 520204 | Analog input out of range | 2 | DGN-004 | Amber | In range for 10 s |
| 520205 | Battery charge high idle timed out | 0 | HID-005 | Amber | Key cycle |
| 520206 | Boom switches both active | 2 | BHY-004 | Amber | Key cycle |

**Sheet: Interactions**

| Feature interactions |   |   |   |   |
|---|---|---|---|---|
| Feature | With | Situation | How it is settled | Req ID |
| ESA | BHY, HID, HVC | Several raised idle requests at once | Highest speed wins | ESA-002 |
| BHY | HID | Boom used during battery charge high idle | 1200 rpm while boom is active, back to 1000 rpm after | ESA-002, BHY-002 |
| HID | RGN | Parked regen started during high idle | ECM controls speed in regen and ignores TSC1; HID time limit keeps running | HID-004 |
| HID | HVC | A/C idle-up and low battery together | Highest speed wins | ESA-002 |
| PWR | LTG | Lamp loads while cranking | Markers, headlamps, work lamps and beacon off in CRANK | LTG-001, LTG-003 to LTG-005 |
| PWR | HVC | Blower load with engine off and key in ACC | Blower in RUN only | HVC-001 |
| RGN | DSP | Regen needed and regen active together | Alert 10 is the later alert at the same priority | DSP-002 |
| DSP | DGN | Boom switch fault | DTC 520206 and alert 7 raised together | BHY-004 |

**Sheet: Change Log**

| Change log (Rev E entries and older are archived with Doc Control) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev | Date | Item | Change | Old | New | Reason |
| F | 2026-07-17 | HID-004 | Added |   | The VCM shall end the high idle request after \[P\_HID\_MaxTime\] and not start another for \[P\_HID\_Lockout\]. | SR-2026-009 |
| F | 2026-07-17 | HID-005 | Added |   | The VCM shall set DTC 520205 when HID-004 ends a high idle request. | SR-2026-009 |
| F | 2026-07-17 | P\_HID\_MaxTime, P\_HID\_Lockout | Added |   | 900 s, 600 s | SR-2026-009 |
| F | 2026-07-17 | PWR-010 | Retired | The VCM shall block cranking when the seat switch reads unoccupied. |   | SR-2025-044, techs start from the step |
| F | 2026-07-17 | PWR-004 | Changed | The VCM shall energize STR\_RLY\_CMD only while KEY\_ST is active, TRN\_NEUTRAL is active, the seat is occupied and EngSpeed is below \[P\_PWR\_CrankInhibitRpm\]. | The VCM shall energize STR\_RLY\_CMD only while KEY\_ST is active, TRN\_NEUTRAL is active and EngSpeed is below \[P\_PWR\_CrankInhibitRpm\]. | Follows PWR-010 |
| F | 2026-07-17 | SEAT\_SW | Removed from Signals | DIN 14 |   | No feature uses it after PWR-010 retired. Wire stays in harness. |
| F | 2026-07-17 | BHY-004 | Changed | If both boom switches are active the VCM shall command neither direction. | If BOOM\_UP\_SW and BOOM\_DN\_SW are active together for more than 0.5 s, the VCM shall command neither direction and set DTC 520206. | FMEA line 41 |
| F | 2026-07-17 | DTCs tab | Added |   | 6 codes moved here from the SW release note | Doc Control request |

## ISD\_kickoff\_notes\_2026-10-08.docx

[Open the file](inputs/ISD_kickoff_notes_2026-10-08.docx) · Word document, 38 KB

#### HT4 idle shutdown (ISD): feature kickoff notes

Thursday, October 8, 2026, 1:00 to 2:15 pm, Engineering conference room  
Notes: Heather Jenkins  
Present: Laura Luna (Controls), James Warren (Controls), Selam Wong (Embedded SW), Caleb Ward (Test), Gabriel Vandenberg (Service), Billy Henry (Electrical), Nathan Jordan (Sales)

##### Why now

KLD order (28 units, PO KLD-26-0881) calls for idle shutdown in TS-114 section 7.4. First truck on the line January 25. Dealers have been asking for the same thing, so we are doing it once, in the VCM, for every HT4. Feature code is ISD.

##### Decisions

| No. | Decision                                                                                                                                                                                                                                              |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D1  | Goes on all HT4 from the January 2027 serial break. STD and PRT idle limit is 5 minutes. KLD gets its 3. Adjustable 3 to 15 minutes. There is an enable parameter (on for all three sets). All ISD parameters are Engineering access only.            |
| D2  | It only counts when the parking brake is set, the transmission is in neutral, the truck is stopped and the engine is running. Sitting in gear on the service brake is not covered. Nathan asked; we are not shutting down a truck that is not parked. |
| D3  | When the truck is doing work or looking after itself, the clock sits at zero and starts over when that ends. That means boom use, active regen and battery charge high idle. A/C idle-up is not on the list.                                          |
| D4  | Same treatment for a cold engine (coolant per the Tamarack bulletin) and for air building after hooking a trailer (either circuit under 90 psi). Neither of these may hold the engine on for more than 20 minutes in one stop.                        |
| D5  | Outside temperature limits from TS-114 go in all three sets. Same idea as D3, clock at zero. Use 2 degC hysteresis like HVAC does.                                                                                                                    |
| D6  | If the outside temperature reading is lost, treat it as mild weather. Gabriel says drivers will find out that unplugging the sensor keeps the heater on.                                                                                              |
| D7  | If we cannot tell that the truck is parked, or cannot tell whether a regen is running, leave the engine on and log a fault.                                                                                                                           |
| D8  | Seat switch comes back for the out-of-seat time. 2 minutes for all sets. The driver often gets out to hook air lines, so there has to be a short debounce. Whichever time runs out first wins.                                                        |
| D9  | Warning is 30 seconds, all sets. Text with countdown plus beeping. If anything in D2 to D5 changes during the warning, the warning goes away.                                                                                                         |
| D10 | OK button during the warning restarts the clock, once. Driver gets another one after the truck has been over 5 mph. Setting and releasing the brake does not count as a new stop for this.                                                            |
| D11 | Foot on the pedal does not restart the clock. If the foot is on it when time is up, wait until it is off, then stop.                                                                                                                                  |
| D12 | Stop by opening the run relay with the key still ON. The VCM needs a new power mode for this, name AUTO_STOP. To restart the driver turns the key to OFF and then START. No automatic restart.                                                        |
| D13 | Lights per TS-114 7.4.8 for all sets. Beacon, hazards, markers and tails stay on their switches for 60 minutes, everything else goes off. Battery cutoff is the same voltage as the ACC one. Hazards are never cut.                                   |
| D14 | Service hold: the dealer tool can hold the engine on for diagnosis. It ends at key OFF.                                                                                                                                                               |
| D15 | Billy puts ECM 6-01 = Disabled in the plant parameter file. We still want a row for it in the document so nobody turns it back on.                                                                                                                    |

##### Other points raised

- Gabriel: when a driver says "it just died", the shop needs to see that it was an idle shutdown and not a stall. Also wants to see live why the engine is being held on.

- Caleb: needs state and hold reason on the bus or he cannot write HIL cases. Asked for the timer state to be defined on every way in and out.

- Selam: new data goes in the spare bytes of PGN 65300. Will send details.

- Nathan: KLD has the telematics people waiting on the message layout (TS-114 7.5.2).

- Billy: no harness changes needed. Seat switch wire is already there.

##### Later, not in this release

- Idling in gear at the dock gate

- Automatic restart for low battery or cab temperature

- Monthly idle report format for dealers

##### Actions

- James: fold ISD into HTW-CR-0417, Rev G. Due October 19.

- Selam: send I/O and message details. Due October 13.

- Caleb: pull the run relay on the mule truck and measure what happens. Due October 13.

- Billy: ECM parameter file change request. Due October 30.

## KLD\_TS-114\_Rev3\_Section7.pdf

[Open the file](inputs/KLD_TS-114_Rev3_Section7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Keystone Lakes Distribution LLC   TS-114 Rev 3   Section 7
Page 1
KEYSTONE LAKES DISTRIBUTION LLC
Fleet Equipment Specification TS-114, Revision 3, August 21, 2026
Terminal tractors, 4x2, diesel
Applies to purchase order KLD-26-0881 (28 units), delivery February to April 2027
Extract supplied to bidder: Section 7, Electrical and Controls
7.1 Batteries and charging
7.1.1
Two Group 31 batteries, 12 volt, 100 Ah each minimum, in a lockable box.
7.1.2
Alternator 160 A minimum. Battery disconnect switch reachable from the ground.
7.1.3
Jump studs on the frame rail, capped and marked.
7.2 Lighting
7.2.1
All exterior lamps LED. Amber beacon on the cab roof, protected by a limb guard.
7.2.2
Two rear work lamps aimed at the fifth wheel and the gladhands, with a switch at the rear door.
7.2.3
Backup alarm, 97 dBA, not switchable.
7.3 Operator display
7.3.1
Warnings to be in plain English text. Codes alone are not accepted.
7.3.2
Operators must be able to acknowledge non-critical messages without leaving the seat.
7.4 Idle control
Keystone Lakes measured an average of 2.9 hours of parked idling per tractor per shift at three sites in 2025. Tractors
delivered under this specification shall control idling as follows.
7.4.1
When parked with the parking brake set, the engine shall shut off by itself after 3 minutes of continuous
idling.
7.4.2
If the operator is out of the seat, the time in 7.4.1 is 2 minutes.
7.4.3
The operator shall get a visible and audible warning at least 30 seconds before shutdown.
7.4.4
The operator may extend the idle time once per stop from the dash. No further extension is available until
the tractor has been driven.
7.4.5
Pressing the accelerator while parked shall not restart the count.
7.4.6
With an operator in the seat, the engine shall not be shut off when the outside temperature is 20 °F or
lower, or 85 °F or higher.
7.4.7
The engine shall not be shut off while the boom is being raised or lowered or while the exhaust filter is
regenerating.
7.4.8
After shutdown the beacon, hazard lamps, and marker and tail lamps shall keep working from their
switches for at least 60 minutes with the key left on. Other electrical loads should be turned off to protect
the batteries.
7.4.9
The operator shall be able to restart with the ignition key alone. No service tool or reset.
7.4.10
Operators and site mechanics shall not be able to turn the feature off or change the times.
7.4.11
The number of idle shutdowns and the number of extensions used shall be available through the telematics
unit for the monthly fleet report.

--- page 2 of 2 ---
Keystone Lakes Distribution LLC   TS-114 Rev 3   Section 7
Page 2
7.5 Telematics
7.5.1
Keystone Lakes supplies the telematics unit. The builder provides power, ground, ignition sense and a
J1939 connection behind the dash.
7.5.2
Builder to supply a list of any proprietary messages the unit needs to read.
```

## RE\_ISD\_VCM\_IO\_and\_message\_space.eml

[Open the file](inputs/RE_ISD_VCM_IO_and_message_space.eml) · email, 3 KB

```
From: Caleb Ward <c.ward@harborcreektruck.com>
To: Selam Wong <s.wong@harborcreektruck.com>, James Warren <j.warren@harborcreektruck.com>
Cc: Laura Luna <l.luna@harborcreektruck.com>, Billy Henry <b.henry@harborcreektruck.com>
Date: Tue, 13 Oct 2026 15:42:18 -0400
Subject: RE: ISD: VCM I/O and message space

Mule truck results. HT4 #M-07, warm engine, key left ON, pulled K1 (run relay) six times from low idle.

- Engine at 0 rpm in 2.1 to 2.9 s.
- ECM keeps talking for 70 to 85 s with 0 rpm, then goes quiet. TCM and ABS go quiet right away, and the neutral wire drops with the TCM.
- With today's software I got LOW OIL PRESSURE with the continuous buzzer, a stall event (520202) every time, and then 520201 for TCM, ABS and later ECM. So Rev F does not know the difference between key on and engine meant to be on.
- Low air warning still works with K1 out, since the VCM has its own transducers. Good, compliance wants that with the key on.

Battery draw with the engine off, 12.4 V:

  Beacon                     2.6 A
  Markers and tails          3.8 A
  Hazards (average)          4.2 A
  Cluster                    0.9 A
  VCM                        0.5 A
  Telematics unit            0.3 A
  Headlamps                  9.4 A
  Rear work lamps            7.5 A
  Accessory relay circuit    3 to 12 A depending on what is plugged in

Batteries are the two 100 Ah Group 31s.

Air build: bobtail with a 53 ft trailer just hooked, 62 psi to 90 psi took 3 min 10 s at low idle.

Caleb

-----Original Message-----
From: Selam Wong
Sent: Tuesday, October 13, 2026 10:08 AM
To: James Warren
Cc: Caleb Ward; Laura Luna; Billy Henry
Subject: ISD: VCM I/O and message space

Hi James,

What you have to work with:

1. Seat switch is on DIN 14, same as before Rev F took it out. Closed to ground = somebody in the seat. A broken wire looks exactly like an empty seat, so I cannot flag it electrically. The only check I can do is that the truck is driving and the seat says nobody is there. Give me a speed and a time and I will set a code and treat the seat as occupied until key cycle.

2. Accelerator and coolant temp are already decoded from the ECM, just unused. AccelPedal comes in every 50 ms.

3. PGN 65300, VCM_FeatSts: bytes 2 to 6 are free, and VCM_PwrMode 4 to 6 are free. Please keep things inside a byte, except for 16 bit counters, which have to start on byte 3 or byte 5. Counters roll over at 64255 per J1939. Leave anything you do not use as reserved.

4. Dealer tool service hold arrives as a diagnostic routine. Call it SVC_IdleHold, 1 = hold. I clear it at key OFF.

5. Countdown goes in byte 2 of VCM_Alert, 0 to 255 s. The cluster prints it wherever the text has ##. No cluster software change needed for new alerts as long as you stay at 14 to 31 and 2 x 20 characters. Same for buzzer patterns, B1 to B3 only.

6. Counters live in the same memory as IdleHours, so they survive a battery disconnect.

7. Task rate for this feature is 100 ms.

I have two people on this from Tuesday the 20th.

Thanks,
Selam
```

## Tamarack\_AB-2217\_RevC\_Engine\_Stop.pdf

[Open the file](inputs/Tamarack_AB-2217_RevC_Engine_Stop.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Tamarack Power Systems   AB-2217 Rev C   March 9, 2026
Page 1
TAMARACK POWER SYSTEMS
Application Bulletin AB-2217, Revision C
Engine stop by the vehicle controller: TE-67 on-highway and terminal tractor ratings, ECM software 5.40
and later
Issued March 9, 2026. Replaces Revision B.
1. Scope
This bulletin is for vehicle builders whose own controller decides when to stop the engine, for example for
idle reduction or engine stop/start. It covers how to stop, when not to stop, and what the ECM does
afterwards. Builders using the idle shutdown built into the ECM should see the Electronic Features Manual,
section 6.
2. ECM idle shutdown
The ECM has its own idle shutdown. It ships enabled at 5 minutes. It uses parking brake, vehicle speed
and accelerator only, and knows nothing about vehicle loads, the operator or cab conditions. Where the
vehicle controller stops the engine, set ECM parameter 6-01 "Idle Shutdown Enable" to Disabled in the
vehicle parameter file so that only one timer is at work.
3. How to stop the engine
3.1 Remove switched ignition (ECM pin 38). Fueling stops within 100 ms, and the crankshaft is normally at
rest within 5 s.
3.2 The J1939 shutdown switch, SPN 970, is not supported on TE-67 ratings.
3.3 If the vehicle controller is sending TSC1, set override control mode to 00b at least 200 ms before
ignition is removed. Otherwise the ECM logs a TSC1 timeout.
3.4 Keep unswitched battery power on the ECM for at least 90 s after ignition is removed. The DEF system
purges its lines in this time.
4. When not to stop
Condition
Requirement
Cool-down after work
Run at least 120 s at or below 900 rpm, with no vehicle or hydraulic load, after the engine
has been driving the vehicle or a pump. Pressing the accelerator in neutral is not a load
for this purpose.
Active regeneration
Do not stop while SPN 3700 = 01b. The "needed" state (10b) does not prevent a stop.
After active regeneration
Run at least 240 s at or below 900 rpm after SPN 3700 leaves 01b, whether the
regeneration finished or was interrupted. The turbocharger and filter housing are well
above normal temperature.
Cold engine
Avoid stopping below 60 °C coolant (SPN 110). Repeated short cold runs dilute the oil
and load the filter. This is a recommendation, and a time limit on it is acceptable because
at low ambient the engine may not reach 60 °C at idle.
Accelerator in use
Do not stop while the accelerator is above 5 % (SPN 91).
5. What the ECM does after ignition is removed
5.1 The ECM stays awake for an after-run period of up to 90 s. It keeps sending its J1939 messages with
engine speed at 0 and oil pressure falling, then goes silent. Other controllers should not log faults for this.

--- page 2 of 2 ---
Tamarack Power Systems   AB-2217 Rev C   March 9, 2026
Page 2
5.2 ECM values such as ambient temperature and coolant temperature are not updated once the ECM is
silent.
6. Restart
6.1 Ignition must have been off for at least 2 s before it is applied again.
6.2 A restart during after-run is allowed. The DEF purge is cancelled and repeated at the next stop.
6.3 The ECM sends engine speed within 500 ms of ignition being applied. Do not crank before that.
6.4 The ECM does not start the engine by itself under any condition. Automatic restart by the vehicle
controller is not approved on terminal tractor ratings.
7. J1939 signals used in this bulletin
SPN
Name
PGN
Resolution
Rate
84
Wheel-based vehicle speed
65265
1/256 km/h
100 ms
91
Accelerator pedal position 1
61443
0.4 %
50 ms
110
Engine coolant temperature
65262
1 °C
1 s
171
Ambient air temperature
65269
0.03125 °C
1 s
190
Engine speed
61444
0.125 rpm
20 ms
3700
DPF active regeneration status
64892
2 bit state
1 s
695 / 898
TSC1 override control mode / requested speed
0
2 bit / 0.125 rpm
10 ms
```
