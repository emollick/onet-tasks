# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HTW-CR-0417\_HT4\_VCM\_Requirements\_RevG.xlsx

[Open the file](output/HTW-CR-0417_HT4_VCM_Requirements_RevG.xlsx) · Excel workbook, 64 KB

**Sheet: Cover**

| Harborcreek Truck Works, Inc. |   |   |   |
|---|---|---|---|
| HT4 Terminal Tractor: VCM Feature Requirements |   |   |   |
| Document no. | HTW-CR-0417 |   |   |
| Revision | G |   |   |
| Revision date | 2026-10-19 |   |   |
| Status | Proposed, for Embedded SW and Test review |   |   |
| Applies to | HT4 4x2, MY26 and later, 6.7 L diesel (Tamarack TE-67), 6-speed automatic |   |   |
| Controller | VCM hardware 3.2 |   |   |
| Owner | Controls Engineering (L. Luna) |   |   |
| Approvals | Pending for Rev G: L. Luna (Controls), S. Wong (Embedded SW), C. Ward (Test), E. Mason (Doc Control) |   |   |
| Revision history |   |   |   |
| Rev | Date | By | Summary |
| A | 2024-09-06 | J. Warren | First release, carried over from HT3 relay logic |
| B | 2024-11-22 | J. Warren | Boom hydraulics fast idle added (BHY) |
| C | 2025-03-14 | L. Luna | Parked regen (RGN) and alert priorities |
| D | 2025-08-01 | J. Warren | Cab HVAC moved from standalone panel to VCM (HVC) |
| E | 2026-02-13 | J. Warren | Telematics status message (TEL), calibration sets split out by customer |
| F | 2026-07-17 | J. Warren | High idle run limit and lockout; seat start interlock retired; DTC tab added |
| G | 2026-10-19 | J. Warren | Idle shutdown (ISD) and power mode AUTO\_STOP added for all HT4; run relay, lamp, alert, stall and missing message rows changed to suit; seat switch back in use |
| Features in this document |   |   |   |
| Code | First rev | SW owner | Feature |
| PWR | A | Embedded SW | Power mode and start control |
| ESA | B | Embedded SW | Engine speed request arbitration |
| BHY | B | Embedded SW | Fifth wheel boom hydraulics and fast idle |
| HID | A | Embedded SW | Battery charge high idle |
| RGN | C | Embedded SW | Parked regeneration request |
| HVC | D | Embedded SW | Cab HVAC control |
| ISD | G | Embedded SW | Idle shutdown (from the January 2027 serial break) |
| LTG | A | Embedded SW | Exterior lighting and beacon |
| DSP | C | Embedded SW | Operator alerts |
| DGN | A | Embedded SW | Diagnostics |
| TEL | E | Embedded SW | Telematics data |
| Calibration sets |   |   |   |
| Code | First rev | Base | Used on |
| STD | A |   | All stock and dealer orders |
| KLD | E | STD | Keystone Lakes Distribution |
| PRT | E | STD | Port and intermodal package (sealed lamps, 32 km/h governor) |
| Customer specification trace: Keystone Lakes TS-114 Rev 3, section 7.4 (KLD set) |   |   |   |
| Clause | Result | Main rows | How it is met, and where it differs |
| 7.4.1 Shut off after 3 min | Needs KLD agreement | ISD-002, ISD-006, ISD-008, ISD-015 | 180 s of parked idling, warning included. Runs longer in cases TS-114 does not list: 4 min after a filter regen (engine maker), cold engine and air building (20 min each at most), battery charge high idle (15 min at most), an input fault, a dealer service hold. If the brake is released and set … |
| 7.4.2 2 min out of the seat | Needs KLD agreement | ISD-005, ISD-007, ISD-008 | 120 s from the moment the seat switch opens. Same extra cases as 7.4.1. A few seconds longer after boom use, because the engine needs 120 s at or below 900 rpm. Failed seat switch: 3 min applies. |
| 7.4.3 Warning 30 s before | Met | ISD-017, ISD-018, ISD-042, DSP-009, DSP-010 | Text with countdown and one beep per second in the cab, never less than 30 s. There is no outside signal for an operator on the ground. |
| 7.4.4 One extension per stop | Met | ISD-020, ISD-021, ISD-051 | OK button during the warning gives one more full limit. Next one only after the tractor has been above 5 mph. A key cycle does not give it back. |
| 7.4.5 Accelerator | Met | ISD-012, ISD-006 | Never restarts the count. If the foot is on it when the time is up, the engine stops when it comes off (engine maker). Revving above 900 rpm in the first 2 min after driving can add the revving time, because the engine still needs 120 s at low speed. |
| 7.4.6 Outside temperature | Needs KLD agreement | ISD-030, ISD-031, ISD-038 | 20 °F and 85 °F with operator in the seat. If the temperature reading is lost it is treated as mild weather and the engine can shut off. |
| 7.4.7 Boom and regen | Met | ISD-024, ISD-025 | Clock at zero during both, and starts over when they end. |
| 7.4.8 Lamps for 60 min | Needs KLD agreement | LTG-001, LTG-002, LTG-004, LTG-007, PWR-007 | Beacon, markers and tails by switch for at least 60 min; hazards without limit. Beacon, markers and tails go off sooner if the battery stays below 12.0 V for 60 s. Other loads off at once. |
| 7.4.9 Restart with the key | Met | PWR-001, PWR-004, PWR-012, ISD-022 | Key OFF, then START. No tool or reset. |
| 7.4.10 No change by operators | Met | ISD-001, ISD-033 | All ISD parameters have Engineering access. The dealer tool can hold the engine on for diagnosis until key OFF. |
| 7.4.11 Counts by telematics | Met | ISD-046, ISD-047, TEL-001, TEL-003 | PGN 65300 bytes 3-4 (shutdowns) and 5-6 (extensions), once per second, kept through battery disconnect. |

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

| Feature requirements, HTW-CR-0417 Rev G |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Req ID | Feature | Type | Requirement | Rationale | Source | Parameters | Signals | Verif. method | Verif. level | Status | Last rev |
| PWR-001 | PWR | F | The VCM shall set VCM\_PwrMode from the key switch inputs and ISD\_State as defined on the Power Modes tab. | ISD\_State only matters for AUTO\_STOP. | HT3 wiring 88-1042; Kickoff 2026-10-08 D12 |   | KEY\_ACC, KEY\_IGN, KEY\_ST, ISD\_State, VCM\_PwrMode | T | Bench | Proposed | G |
| PWR-002 | PWR | F | The VCM shall energize RUN\_RLY\_CMD whenever KEY\_IGN is active, except in power mode AUTO\_STOP and during the off time in PWR-012. | Run relay feeds switched ignition to ECM, TCM and ABS. | HT3 wiring 88-1042; Kickoff 2026-10-08 D12 |   | KEY\_IGN, VCM\_PwrMode, RUN\_RLY\_CMD | T | Bench | Proposed | G |
| PWR-003 | PWR | F | The VCM shall de-energize RUN\_RLY\_CMD when KEY\_IGN becomes inactive. |   | HT3 wiring 88-1042 |   | KEY\_IGN, RUN\_RLY\_CMD | T | Bench | Released | A |
| PWR-004 | PWR | F | The VCM shall energize STR\_RLY\_CMD only in power mode CRANK while KEY\_ST is active, TRN\_NEUTRAL is active and EngSpeed, received since RUN\_RLY\_CMD was last energized, is below \[P\_PWR\_CrankInhibitRpm\]. | Neutral start; no crank into a running engine. ECM sends EngSpeed within 500 ms of ignition and must not be cranked before that. | Derived from HT3 start circuit; AB-2217 Rev C 6.3 | P\_PWR\_CrankInhibitRpm | KEY\_ST, TRN\_NEUTRAL, EngSpeed, RUN\_RLY\_CMD, VCM\_PwrMode, STR\_RLY\_CMD | T | HIL | Proposed | G |
| PWR-005 | PWR | F | The VCM shall de-energize STR\_RLY\_CMD when EngSpeed exceeds \[P\_PWR\_CrankOutRpm\]. |   | Starter supplier data sheet | P\_PWR\_CrankOutRpm | EngSpeed, STR\_RLY\_CMD | T | HIL | Released | A |
| PWR-006 | PWR | F | The VCM shall limit continuous cranking to \[P\_PWR\_CrankMaxTime\] and then block cranking for \[P\_PWR\_CrankRestTime\]. | Starter thermal limit. | Starter supplier data sheet | P\_PWR\_CrankMaxTime, P\_PWR\_CrankRestTime | STR\_RLY\_CMD | T | HIL | Released | C |
| PWR-007 | PWR | F | The VCM shall energize ACC\_RLY\_CMD in power modes ACC and RUN and de-energize it in OFF, CRANK and AUTO\_STOP. | Accessory relay feeds radio, cab outlets, dome and wiper park. | HT3 wiring 88-1042; Kickoff 2026-10-08 D13 |   | VCM\_PwrMode, ACC\_RLY\_CMD | T | Bench | Proposed | G |
| PWR-008 | PWR | F | In power mode ACC the VCM shall de-energize ACC\_RLY\_CMD after \[P\_PWR\_AccTimeout\], or sooner if BatVolt\_VCM stays below \[P\_PWR\_AccVoltMin\] for 60 s. | Dead battery complaints, 2025 warranty. | Service request SR-2025-031 | P\_PWR\_AccTimeout, P\_PWR\_AccVoltMin | VCM\_PwrMode, BatVolt\_VCM, ACC\_RLY\_CMD | T | Bench | Released | D |
| PWR-009 | PWR | F | The VCM shall stay awake for \[P\_PWR\_AfterRunTime\] after power mode OFF is entered, to finish memory writes. |   | SW request | P\_PWR\_AfterRunTime | VCM\_PwrMode | T | Bench | Released | E |
| PWR-010 | PWR | F | The VCM shall block cranking when the seat switch reads unoccupied. | Retired: techs start from the step for pre-trip checks. | Service request SR-2025-044 |   |   | T | HIL | Retired | F |
| PWR-011 | PWR | F | The VCM shall keep RUN\_RLY\_CMD, ACC\_RLY\_CMD and STR\_RLY\_CMD de-energized for as long as power mode is AUTO\_STOP. | No automatic restart for battery, cab temperature or anything else; the engine maker does not approve it. Turning the key from ON to START in this mode does nothing; the driver must turn it off first. | Kickoff 2026-10-08 D12, D13; AB-2217 Rev C 6.4 |   | VCM\_PwrMode, RUN\_RLY\_CMD, ACC\_RLY\_CMD, STR\_RLY\_CMD | T | HIL | Proposed | G |
| PWR-012 | PWR | F | After AUTO\_STOP the VCM shall not energize RUN\_RLY\_CMD until it has been off for \[P\_PWR\_IgnOffMin\]. Tolerance -0/+0.5 s. | ECM needs ignition off for at least 2 s. Only felt by a driver who turns the key off and on right as the engine stops. Power mode follows the key meanwhile. | AB-2217 Rev C 6.1 | P\_PWR\_IgnOffMin | RUN\_RLY\_CMD, KEY\_IGN, VCM\_PwrMode | T | HIL | Proposed | G |
| PWR-013 | PWR | G | If the VCM resets while in AUTO\_STOP and KEY\_IGN is active when it wakes, the VCM shall return to AUTO\_STOP. | Otherwise a brown-out would close K1 and bring the loads back with nobody in the truck. Needs the mode kept in memory. The lamp timer starts again from zero. | Derived from PWR-011 |   | KEY\_IGN, VCM\_PwrMode, ISD\_LampTmr | T | Bench | Proposed | G |
| ESA-001 | ESA | I | The VCM shall be the only vehicle controller that sends TSC1 engine speed requests to the ECM. |   | Design review 2024-10 |   | TSC1\_ReqSpeed | I | Bench | Released | B |
| ESA-002 | ESA | F | When more than one feature requests an engine speed, the VCM shall send the highest requested speed. |   | Design review 2024-10 |   | TSC1\_ReqSpeed | T | HIL | Released | B |
| ESA-003 | ESA | F | The VCM shall send a speed request above low idle only when VehSpeed is below \[P\_ESA\_MaxVehSpeed\]. |   | Design review 2024-10 | P\_ESA\_MaxVehSpeed | VehSpeed, TSC1\_ReqSpeed | T | HIL | Released | B |
| ESA-004 | ESA | F | The VCM shall ramp the requested speed at no more than \[P\_ESA\_RampRate\]. | Driver comments on surge. | Test report TR-0388 | P\_ESA\_RampRate | TSC1\_ReqSpeed | T | Vehicle | Released | C |
| ESA-005 | ESA | F | When no feature is requesting an engine speed, the VCM shall send TSC1\_OvrMode = 00b (override disabled). |   | Design review 2024-10 |   | TSC1\_OvrMode | T | HIL | Released | B |
| ESA-006 | ESA | X | The VCM shall send TSC1\_OvrMode = 00b while ISD\_State is 6 or power mode is AUTO\_STOP, whatever any feature is requesting. | Goes ahead of ESA-002. The case that matters is A/C idle-up, which can be active when the time runs out. No ramp (ESA-004) is needed; the ECM goes to low idle by itself. | AB-2217 Rev C 3.3; Derived from ISD-013 |   | TSC1\_OvrMode, ISD\_State, VCM\_PwrMode | T | HIL | Proposed | G |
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
| HVC-002 | HVC | F | The VCM shall request \[P\_HVC\_IdleUpRpm\] in power mode RUN when AC\_SW is on and AmbientTemp is at or above \[P\_HVC\_IdleUpTemp\]. | RUN only, so nothing is requested in AUTO\_STOP. At the moment of a stop ESA-006 goes first. | Test report TR-0402; Derived from ESA-006 | P\_HVC\_IdleUpRpm, P\_HVC\_IdleUpTemp | VCM\_PwrMode, AC\_SW, AmbientTemp, TSC1\_ReqSpeed | T | Vehicle | Proposed | G |
| HVC-003 | HVC | F | The VCM shall end the A/C idle-up when AmbientTemp falls \[P\_HVC\_TempHyst\] below \[P\_HVC\_IdleUpTemp\]. |   | Test report TR-0402 | P\_HVC\_TempHyst, P\_HVC\_IdleUpTemp | AmbientTemp | T | HIL | Released | D |
| HVC-004 | HVC | G | If AmbientTemp is missing or invalid, the VCM shall not request A/C idle-up. |   | FMEA line 57 |   | AmbientTemp | T | HIL | Released | D |
| ISD-001 | ISD | F | The VCM shall run idle shutdown only while \[P\_ISD\_Enable\] is 1. | On in all three sets. At 0 there is no count, no warning and no stop, and ISD\_State is 0. Every ISD parameter has Engineering access, so operators and site mechanics cannot switch it off or change the times. | Kickoff 2026-10-08 D1; TS-114 Rev 3 7.4.10 | P\_ISD\_Enable | ISD\_State | T | HIL | Proposed | G |
| ISD-002 | ISD | F | The VCM shall treat the truck as parked and idling (armed) only while all of these are true: power mode is RUN, PRK\_BRK\_SW is set, TRN\_NEUTRAL is active, VehSpeed is below \[P\_ISD\_StopSpeed\] and the engine is running. | Idling in gear on the service brake is left out on purpose (D2). Picked: 1 km/h, the same standstill limit as TEL-002. | Kickoff 2026-10-08 D2; TS-114 Rev 3 7.4.1 | P\_ISD\_StopSpeed | VCM\_PwrMode, PRK\_BRK\_SW, TRN\_NEUTRAL, VehSpeed, EngSpeed | T | HIL | Proposed | G |
| ISD-003 | ISD | F | The VCM shall set ISD\_IdleTmr and ISD\_SeatTmr to zero, and keep them there, while the truck is not armed (ISD-002). | Every new park starts a full count. Releasing and setting the brake therefore restarts the clock, but it does not give back the extension (ISD-021). | Kickoff 2026-10-08 D2, D9 |   | ISD\_IdleTmr, ISD\_SeatTmr | T | HIL | Proposed | G |
| ISD-004 | ISD | I | ECM parameter 6-01 "Idle Shutdown Enable" shall be set to Disabled in the vehicle parameter file of every HT4 that has ISD. | The ECM has its own 5 min timer that knows nothing about boom, seat or air. Only one timer may be at work. A truck built before the January 2027 break that gets this software needs the ECM file too. Do not turn 6-01 back on. | Kickoff 2026-10-08 D15; AB-2217 Rev C 2 |   |   | I | Vehicle | Proposed | G |
| ISD-005 | ISD | F | The VCM shall set ISD\_SeatOcc to 0 after SEAT\_SW has been open for \[P\_ISD\_SeatOffDelay\] and to 1 after it has been closed for \[P\_ISD\_SeatOnDelay\]. | Picked: 5 s off, so a driver leaning out or bouncing is not "out". 1 s on, so someone who sits down late in the warning is still seen in time. | Kickoff 2026-10-08 D8; S. Wong e-mail 2026-10-13 item 1 | P\_ISD\_SeatOffDelay, P\_ISD\_SeatOnDelay | SEAT\_SW, ISD\_SeatOcc | T | HIL | Proposed | G |
| ISD-006 | ISD | F | The VCM shall count ISD\_IdleTmr up from zero while the truck is armed (ISD-002) and no hold with ISD\_HoldRsn 1 to 11 is active. | The idle clock. A/C idle-up and the accelerator do not touch it. Full list of what starts, stops and clears each timer is in the Note column of the Signals tab. | Kickoff 2026-10-08 D2, D3; TS-114 Rev 3 7.4.1 |   | ISD\_IdleTmr, ISD\_HoldRsn | T | HIL | Proposed | G |
| ISD-007 | ISD | F | The VCM shall count ISD\_SeatTmr up from the moment SEAT\_SW opens while the truck is armed (ISD-002) and no hold with ISD\_HoldRsn 1 to 5 or 8 to 11 is active. | Counting from the switch opening keeps the 5 s debounce inside the 2 min. Holds 6 and 7 are left out because they only apply with an operator in the seat. Back to zero when ISD\_SeatOcc goes to 1. | Kickoff 2026-10-08 D8; TS-114 Rev 3 7.4.2 |   | SEAT\_SW, ISD\_SeatTmr, ISD\_SeatOcc, ISD\_HoldRsn | T | HIL | Proposed | G |
| ISD-008 | ISD | F | The VCM shall calculate ISD\_TimeLeft every 100 ms as the largest of (a) \[P\_ISD\_IdleLimit\] minus ISD\_IdleTmr or, while ISD\_SeatOcc is 0, the smaller of that and \[P\_ISD\_SeatLimit\] minus ISD\_SeatTmr; (b) \[P\_ISD\_CoolTime\] minus ISD\_CoolTmr; (c) \[P\_ISD\_RegenCoolTime\] minus ISD\_RegenTmr; and zero. | One number drives the warning, the countdown and the stop. (a) whichever time runs out first wins. (b) and (c) are the engine maker minimums; they run alongside the idle clock, so they add as little as possible. KLD idle limit 180 s, STD and PRT 300 s; seat limit 120 s in all sets. | Kickoff 2026-10-08 D1, D8; TS-114 Rev 3 7.4.1, 7.4.2; AB-2217 Rev C 4; S. Wong e-mail 2026-10-13 item 7 | P\_ISD\_IdleLimit, P\_ISD\_SeatLimit, P\_ISD\_CoolTime, P\_ISD\_RegenCoolTime | ISD\_TimeLeft, ISD\_IdleTmr, ISD\_SeatTmr, ISD\_SeatOcc, ISD\_CoolTmr, ISD\_RegenTmr | T | HIL | Proposed | G |
| ISD-009 | ISD | F | The VCM shall count ISD\_CoolTmr while the engine is running, TRN\_NEUTRAL is active, BHY\_Active is 00b and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], pause it above that speed, and set it to zero while any of the others is not true. Tolerance -0/+2 %. | 120 s at or below 900 rpm after the engine has driven the truck or the pump. It pauses and does not restart above 900 rpm, because pedal in neutral is not a load. | AB-2217 Rev C 4 | P\_ISD\_CoolMaxRpm | ISD\_CoolTmr, EngSpeed, TRN\_NEUTRAL, BHY\_Active | T | HIL | Proposed | G |
| ISD-010 | ISD | F | The VCM shall count ISD\_RegenTmr while DPF\_RegenActive is 00b or 10b, TRN\_NEUTRAL is active, BHY\_Active is 00b and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], pause it under load or above that speed, and set it to zero while DPF\_RegenActive is 01b, 11b or lost. Tolerance -0/+2 %. | 240 s at or below 900 rpm after a regen, finished or interrupted. This is longer than the KLD 180 s limit, so a KLD truck runs 4 min after a regen. | AB-2217 Rev C 4 | P\_ISD\_CoolMaxRpm | ISD\_RegenTmr, DPF\_RegenActive, EngSpeed, TRN\_NEUTRAL, BHY\_Active | T | HIL | Proposed | G |
| ISD-011 | ISD | F | The VCM shall start, pause, stop, clear and keep the ISD timers and flags as stated for each one in the Note column of the Signals tab. | One place with every way in and out of each timer, so nothing is left to the coder. The rows around this one say what the timers are for. | Request from C. Ward in kickoff notes |   | ISD\_SeatOcc, ISD\_ExtUsed, ISD\_IdleTmr, ISD\_SeatTmr, ISD\_CoolTmr, ISD\_RegenTmr, ISD\_ColdTmr, ISD\_AirTmr, ISD\_LampTmr | T | HIL | Proposed | G |
| ISD-012 | ISD | F | The VCM shall not leave ISD\_State 5 for ISD\_State 6 while AccelPedal is above \[P\_ISD\_PedalMax\] or EngSpeed is above \[P\_ISD\_CoolMaxRpm\]. | When ISD\_TimeLeft is 0 the VCM waits in ISD\_State 5 with the warning on and 0 on the display, and stops once both are down. The pedal never restarts the clock. Bulletin limit is 5 %; the signal moves in 0.4 % steps, so "above 4.8" means 5.2 % and up. | Kickoff 2026-10-08 D11; TS-114 Rev 3 7.4.5; AB-2217 Rev C 4 | P\_ISD\_PedalMax, P\_ISD\_CoolMaxRpm | AccelPedal, EngSpeed, ISD\_State | T | Vehicle | Proposed | G |
| ISD-013 | ISD | F | When ISD\_TimeLeft is 0, AccelPedal is at or below \[P\_ISD\_PedalMax\] and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], the VCM shall hold ISD\_State 6 for \[P\_ISD\_Tsc1Lead\] before it enters AUTO\_STOP. Tolerance -0.1/+0.25 s. | ECM needs TSC1 override off at least 200 ms before ignition goes, otherwise it logs a TSC1 timeout. Picked: 0.5 s, five passes of the 100 ms task, so 200 ms is safe with one pass of jitter. TSC1 side is ESA-006. | Kickoff 2026-10-08 D12; AB-2217 Rev C 3.3 | P\_ISD\_PedalMax, P\_ISD\_CoolMaxRpm, P\_ISD\_Tsc1Lead | ISD\_State, ISD\_TimeLeft, AccelPedal, EngSpeed | T | HIL | Proposed | G |
| ISD-014 | ISD | F | If the truck is no longer armed, a hold with ISD\_HoldRsn 1 to 11 starts or AccelPedal goes above \[P\_ISD\_PedalMax\] while ISD\_State is 6, the VCM shall leave ISD\_State 6 without de-energizing RUN\_RLY\_CMD. | Pedal: back to ISD\_State 5. Anything else: ISD\_State 1 or 2 with the clock at zero. Once RUN\_RLY\_CMD is off the stop is final. | Kickoff 2026-10-08 D9, D11; Derived from ISD-013 | P\_ISD\_PedalMax | ISD\_State, ISD\_HoldRsn, AccelPedal, RUN\_RLY\_CMD | T | HIL | Proposed | G |
| ISD-015 | ISD | F | When ISD\_State has been 6 for \[P\_ISD\_Tsc1Lead\], the VCM shall enter power mode AUTO\_STOP with the key still ON. | This opens K1 (PWR-011) and removes ECM pin 38. SPN 970 is not supported on the TE-67. Mule truck: 0 rpm in 2.1 to 2.9 s. ECM unswitched battery is not touched; it needs it for at least 90 s (3.4). | Kickoff 2026-10-08 D12; TS-114 Rev 3 7.4.1; AB-2217 Rev C 3.1, 3.2 | P\_ISD\_Tsc1Lead | ISD\_State, VCM\_PwrMode | T | Vehicle | Proposed | G |
| ISD-016 | ISD | F | On entering AUTO\_STOP the VCM shall set ISD\_State to 7 and ISD\_IdleTmr, ISD\_SeatTmr and ISD\_CoolTmr to zero. | A restart always gets a full count. ISD\_ExtUsed, ISD\_ColdTmr, ISD\_AirTmr and ISD\_RegenTmr keep their values (ISD-051). | Derived from ISD-015; request from C. Ward in kickoff notes |   | VCM\_PwrMode, ISD\_State, ISD\_IdleTmr, ISD\_SeatTmr, ISD\_CoolTmr | T | HIL | Proposed | G |
| ISD-017 | ISD | H | From the time ISD\_TimeLeft reaches \[P\_ISD\_WarnTime\] until AUTO\_STOP, the VCM shall show alert 14 if ISD\_ExtUsed is 0, or alert 15 if it is 1, with buzzer pattern B2, except as stated in DSP-010. Time from warning to stop is never less than \[P\_ISD\_WarnTime\]. | The warning is the last 30 s of the idle limit, not extra time: KLD warns at 2:30 and stops at 3:00. Two alerts, so the cluster never offers an extension that is already used. ISD\_State 4 while the time runs. DSP-010 covers low air during the countdown. | Kickoff 2026-10-08 D9; TS-114 Rev 3 7.4.3 | P\_ISD\_WarnTime | ISD\_TimeLeft, ISD\_ExtUsed, ISD\_State, DSP\_AlertID | T | Vehicle | Proposed | G |
| ISD-018 | ISD | H | While alert 14, 15 or 16 is active the VCM shall send ISD\_TimeLeft, rounded up to the next whole second, in DSP\_Count. | The cluster prints it where the text has ##. 0 is shown while waiting for the pedal. | Kickoff 2026-10-08 D9; S. Wong e-mail 2026-10-13 item 5 |   | ISD\_TimeLeft, DSP\_Count, DSP\_AlertID | T | HIL | Proposed | G |
| ISD-019 | ISD | H | The VCM shall end the warning when the truck is no longer armed, a hold with ISD\_HoldRsn 1 to 11 starts or ISD\_TimeLeft goes above \[P\_ISD\_WarnTime\]. | Text and buzzer stop together. Loss of arming or a hold puts the clock at zero. Someone sitting down clears only the seat time; if the idle limit is also within its last 30 s the warning stays. | Kickoff 2026-10-08 D8, D9 | P\_ISD\_WarnTime | ISD\_State, ISD\_HoldRsn, ISD\_TimeLeft, DSP\_AlertID | T | HIL | Proposed | G |

… (58 more rows in the original file)

**Sheet: Power Modes**

| Power modes and what is powered in each |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mode | VCM\_PwrMode | Entered when | Left when | RUN\_RLY\_CMD | ACC\_RLY\_CMD | STR\_RLY\_CMD | Beacon | Hazards | Markers / tail | Headlamps | Rear work lamps | HVAC blower | Cluster |
| OFF | 0 | KEY\_ACC, KEY\_IGN and KEY\_ST all inactive | Any key input active | Off | Off | Off | Off | By switch | Off | Off | Off | Off | Off (VCM asleep after PWR-009) |
| ACC | 1 | KEY\_ACC active, KEY\_IGN inactive | KEY\_IGN active, or key off | Off | On (see PWR-008) | Off | Off | By switch | By switch | Off | By switch | Off | On |
| RUN | 2 | KEY\_IGN active, KEY\_ST inactive, not in AUTO\_STOP. From AUTO\_STOP only by ISD-044 | KEY\_ST active, KEY\_IGN inactive, or AUTO\_STOP entered | On | On | Off | By switch | By switch | By switch | By switch | By switch | By panel | On |
| CRANK | 3 | KEY\_IGN and KEY\_ST active, not in AUTO\_STOP | KEY\_ST inactive | On | Off | Per PWR-004 | Off | By switch | Off | Off | Off | Off | On |
| AUTO\_STOP | 4 | From RUN only: ISD\_State has been 6 for \[P\_ISD\_Tsc1Lead\] (ISD-015). KEY\_IGN still active | KEY\_IGN inactive (key to ACC or OFF), then mode follows the key. KEY\_ST has no effect. Back to RUN only by ISD-044 | Off | Off | Off | By switch until LTG-007 | By switch | By switch until LTG-007 | Off | Off | Off | On |
| Key switch has four positions: OFF, ACC, ON, START (spring return to ON). KEY\_IGN is active in ON and START. VCM\_PwrMode values 5 and 6 are spare, 7 = not available. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cluster and VCM are on unswitched battery. The cluster stays lit as long as it receives VCM\_FeatSts. In AUTO\_STOP the VCM and cluster stay on until the key is turned off, because the low air warning must work with the key ON. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Signals**

| Signals and I/O |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Signal | Source | Destination | Pin / bus | PGN | SPN | Message and position (byte.bit) | Length | Scale per bit | Offset | Unit | Period (ms) | Description / states | Used by | Note |
| KEY\_ACC | Key switch | VCM | DIN 1 |   |   |   |   |   |   |   |   | Active in ACC and ON | PWR |   |
| KEY\_IGN | Key switch | VCM | DIN 2 |   |   |   |   |   |   |   |   | Active in ON and START | PWR, DSP, DGN |   |
| KEY\_ST | Key switch | VCM | DIN 3 |   |   |   |   |   |   |   |   | Active in START | PWR |   |
| PRK\_BRK\_SW | Pressure switch, park circuit | VCM | DIN 4 |   |   |   |   |   |   |   |   | Set = spring brakes applied | HID, RGN, ISD | VCM also sends it as SPN 70 |
| TRN\_NEUTRAL | TCM | VCM | DIN 5 |   |   |   |   |   |   |   |   | Active in neutral (start enable wire) | PWR, HID, RGN, ISD | Follows TCM ignition, so it drops in AUTO\_STOP |
| BOOM\_UP\_SW | Console | VCM | DIN 6 |   |   |   |   |   |   |   |   | Momentary | BHY |   |
| BOOM\_DN\_SW | Console | VCM | DIN 7 |   |   |   |   |   |   |   |   | Momentary | BHY |   |
| REGEN\_SW | Dash | VCM | DIN 8 |   |   |   |   |   |   |   |   | Momentary | RGN |   |
| REGEN\_INH\_SW | Dash | VCM | DIN 9 |   |   |   |   |   |   |   |   | Latching | RGN |   |
| AC\_SW | HVAC panel | VCM | LIN |   |   |   |   |   |   |   |   |   | HVC, ISD |   |
| BEACON\_SW | Dash | VCM | DIN 10 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| HAZ\_SW | Column | VCM | DIN 11 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| MARKER\_SW | Dash | VCM | DIN 12 |   |   |   |   |   |   |   |   | Latching | LTG | Same rocker as HEAD\_SW, first position |
| HEAD\_SW | Dash | VCM | DIN 13 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| SEAT\_SW | Seat | VCM | DIN 14 |   |   |   |   |   |   |   |   | Closed to ground = somebody in the seat | ISD | Same pin as before Rev F. A broken wire reads as an empty seat (ISD-043). No start interlock: PWR-010 stays retired |
| WORK\_SW | Dash | VCM | DIN 15 |   |   |   |   |   |   |   |   | Latching | LTG |   |
| SVC\_IdleHold | Dealer tool | VCM | Diagnostic routine |   |   |   |   |   |   |   |   | 1 = hold the engine on, 0 = normal | ISD | Cleared to 0 at key OFF |
| BatVolt\_VCM | VCM supply pin | VCM | AIN 1 |   |   |   |   |   |   |   |   | 0 to 18 V, 0.05 V steps | PWR, HID, LTG, DSP |   |
| RUN\_RLY\_CMD | VCM | Run relay K1 | HSO 1 |   |   |   |   |   |   |   |   | Feeds ECM, TCM and ABS switched ignition | PWR, ISD, DGN |   |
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
| EngSpeed | ECM | VCM | J1939 | 61444 | 190 | EEC1 4-5 | 16 bit | 0.125 | 0 | rpm | 20 |   | PWR, HID, ISD, DGN, TEL | Engine running = above 500 rpm for 2 s. Not running = at or below 500 rpm, or not received for 1 s |
| AccelPedal | ECM | VCM | J1939 | 61443 | 91 | EEC2 2 | 8 bit | 0.4 | 0 | % | 50 |   | ISD |   |
| VehSpeed | ECM | VCM | J1939 | 65265 | 84 | CCVS1 2-3 | 16 bit | 1/256 | 0 | km/h | 100 |   | ESA, BHY, ISD, TEL |   |
| EngCoolantTemp | ECM | VCM | J1939 | 65262 | 110 | ET1 1 | 8 bit | 1 | -40 | degC | 1000 |   | ISD |   |
| EngOilPress | ECM | VCM | J1939 | 65263 | 100 | EFL/P1 4 | 8 bit | 4 | 0 | kPa | 500 |   | DSP |   |
| AmbientTemp | ECM | VCM | J1939 | 65269 | 171 | AMB 4-5 | 16 bit | 0.0312 | -273 | degC | 1000 | Sensor in grille | HVC, ISD |   |
| DPF\_Status | ECM | VCM | J1939 | 64892 | 3701 | DPFC1 2.5 | 3 bit |   |   |   | 1000 | 000 not needed, 001 lowest, 010 moderate, 011 highest | RGN |   |
| DPF\_RegenActive | ECM | VCM | J1939 | 64892 | 3700 | DPFC1 2.3 | 2 bit |   |   |   | 1000 | 00 not active, 01 active, 10 needed (about to start), 11 not available | RGN, ISD |   |
| DPF\_RegenInhibit | VCM | ECM | J1939 | 57344 | 3695 | CM1 6.1 | 2 bit |   |   |   | 1000 |   | RGN |   |
| DPF\_RegenForce | VCM | ECM | J1939 | 57344 | 3696 | CM1 6.3 | 2 bit |   |   |   | 1000 |   | RGN |   |
| CurrentGear | TCM | VCM | J1939 | 61445 | 523 | ETC2 4 | 8 bit | 1 | -125 | gear | 100 | 0 = neutral, negative = reverse | ISD, LTG |   |
| TSC1\_OvrMode | VCM | ECM | J1939 | 0 | 695 | TSC1 1.1 | 2 bit |   |   |   | 10 | 00 disabled, 01 speed control | ESA |   |
| TSC1\_ReqSpeed | VCM | ECM | J1939 | 0 | 898 | TSC1 2-3 | 16 bit | 0.125 | 0 | rpm | 10 |   | ESA, BHY, HID, HVC |   |
| AirPress\_Ckt1 | VCM | All | J1939 | 65198 | 1087 | AIR1 3 | 8 bit | 8 | 0 | kPa | 1000 | From VCM transducer, AIN 2 | ISD, DSP |   |
| AirPress\_Ckt2 | VCM | All | J1939 | 65198 | 1088 | AIR1 4 | 8 bit | 8 | 0 | kPa | 1000 | From VCM transducer, AIN 3 | ISD, DSP |   |
| DSP\_AlertID | VCM | Cluster | J1939 | 65302 | prop. | VCM\_Alert 1 | 8 bit | 1 | 0 |   | 250 | 0 = none. Countdown value for "##" is in DSP\_Count | ISD, DSP |   |
| DSP\_Count | VCM | Cluster | J1939 | 65302 | prop. | VCM\_Alert 2 | 8 bit | 1 | 0 | s | 250 | Countdown value the cluster prints where the text has ##. 0 to 255 | PWR, ISD | 0 when the alert on display has no ##. Alert 13 uses it too |
| DSP\_OK | Cluster | VCM | J1939 | 65301 | prop. | CLU\_Btn 1.1 | 2 bit |   |   |   | 100 | 01 pressed | ISD, DSP |   |
| VCM\_PwrMode | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.1 | 3 bit |   |   |   | 1000 | See Power Modes tab | PWR, ESA, HVC, ISD, LTG, DSP, DGN, TEL |   |
| BHY\_Active | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.4 | 2 bit |   |   |   | 1000 |   | BHY, ISD |   |
| HID\_Active | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.6 | 2 bit |   |   |   | 1000 |   | HID, ISD |   |
| (reserved) | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 1.8 | 1 bit |   |   |   | 1000 |   |   |   |
| ISD\_State | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 2.1 | 4 bit |   |   |   | 1000 | 0 off (disabled, or ISD-044). 1 not armed (and no hold 9). 2 held, clock at zero. 3 counting. 4 warning. 5 time up, waiting for pedal or engine speed. 6 stopping, TSC1 released. 7 stopped (AUTO\_STOP). 8 to 14 reserved. 15 not available | PWR, ESA, ISD, DSP | 1 in ACC and CRANK |
| ISD\_HoldRsn | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 2.5 | 4 bit |   |   |   | 1000 | 0 none. Clock at zero: 1 boom in use. 2 regen active. 3 battery charge high idle. 4 cold engine. 5 air building. 6 outside temperature low. 7 outside temperature high. 8 service hold. 9 park conditions not known. 10 regen state not known. 11 no cluster. Clock runs, stop delayed: 12 cool-down after … | ISD | Lowest number wins (ISD-050). 12 and 13 are sent while that cool-down, not the idle or seat limit, sets ISD\_TimeLeft; 14 in ISD\_State 5. 0 in ISD\_State 0, 1, 6 and 7 |
| ISD\_StopCount | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 3-4 | 16 bit | 1 | 0 | count | 1000 | Idle shutdowns since new | ISD, TEL | Low byte first. 64255 is followed by 0 |
| ISD\_ExtCount | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 5-6 | 16 bit | 1 | 0 | count | 1000 | Idle extensions given since new | ISD, TEL | Low byte first. 64255 is followed by 0 |
| IdleHours | VCM | All | J1939 | 65300 | prop. | VCM\_FeatSts 7-8 | 16 bit | 0.1 | 0 | h | 1000 |   | TEL |   |
| ISD\_SeatOcc | VCM | VCM | Internal |   |   |   |   |   |   |   | 100 | 1 occupied, 0 not occupied. Seat state after the debounce | ISD | At wake-up: 1, then follows SEAT\_SW (ISD-005). Forced to 1 by ISD-043 until key cycle |
| ISD\_ExtUsed | VCM | VCM | Internal |   |   |   |   |   |   |   | 100 | 1 = extension already used in this stop | ISD | Set: ISD-020. Cleared: VehSpeed above \[P\_ISD\_ExtSpeed\] only. Kept through key OFF and battery disconnect |

… (8 more rows in the original file)

**Sheet: Parameters**

| Calibration parameters |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Parameter | Feature | Description | Unit | STD | KLD | PRT | Min | Max | Step | Access | Used in |
| P\_PWR\_CrankInhibitRpm | PWR | No crank above this speed | rpm | 50 | 50 | 50 | 25 | 200 | 25 | Engineering | PWR-004 |
| P\_PWR\_CrankOutRpm | PWR | Starter release speed | rpm | 450 | 450 | 450 | 350 | 600 | 25 | Engineering | PWR-005 |
| P\_PWR\_CrankMaxTime | PWR | Longest continuous crank | s | 15 | 15 | 15 | 5 | 30 | 1 | Engineering | PWR-006 |
| P\_PWR\_CrankRestTime | PWR | Rest after a full crank | s | 30 | 30 | 30 | 15 | 120 | 5 | Engineering | PWR-006 |
| P\_PWR\_AccTimeout | PWR | Accessory feed time limit in ACC | s | 1800 | 1800 | 1800 | 300 | 7200 | 60 | Dealer | PWR-008 |
| P\_PWR\_AccVoltMin | PWR | Battery cutoff, accessory feed and AUTO\_STOP lamps | V | 12 | 12 | 12 | 11.5 | 12.5 | 0.05 | Engineering | PWR-008, LTG-007 |
| P\_PWR\_AfterRunTime | PWR | VCM awake time after key off | s | 120 | 120 | 120 | 30 | 600 | 10 | Engineering | PWR-009 |
| P\_PWR\_IgnOffMin | PWR | Shortest ignition off time after AUTO\_STOP | s | 2 | 2 | 2 | 2 | 5 | 0.5 | Engineering | PWR-012 |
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
| P\_HVC\_IdleUpRpm | HVC | A/C idle-up speed | rpm | 800 | 800 | 800 | 700 | 850 | 25 | Engineering | HVC-002 |
| P\_HVC\_IdleUpTemp | HVC | A/C idle-up starts at | degC | 32 | 32 | 32 | 25 | 45 | 0.5 | Engineering | HVC-002, HVC-003 |
| P\_HVC\_TempHyst | HVC | A/C idle-up temperature hysteresis | degC | 2 | 2 | 2 | 0.5 | 5 | 0.5 | Engineering | HVC-003 |
| P\_ISD\_Enable | ISD | Idle shutdown on (1) or off (0) | - | 1 | 1 | 1 | 0 | 1 | 1 | Engineering | ISD-001 |
| P\_ISD\_IdleLimit | ISD | Parked idle time limit, warning included | s | 300 | 180 | 300 | 180 | 900 | 30 | Engineering | ISD-008 |
| P\_ISD\_SeatLimit | ISD | Time limit with nobody in the seat, warning included | s | 120 | 120 | 120 | 60 | 900 | 30 | Engineering | ISD-008 |
| P\_ISD\_WarnTime | ISD | Warning before the stop | s | 30 | 30 | 30 | 30 | 60 | 5 | Engineering | ISD-017, ISD-019 |
| P\_ISD\_StopSpeed | ISD | Truck counts as stopped below | km/h | 1 | 1 | 1 | 0.5 | 3 | 0.5 | Engineering | ISD-002 |
| P\_ISD\_SeatOffDelay | ISD | Seat switch open before "not occupied" | s | 5 | 5 | 5 | 1 | 15 | 1 | Engineering | ISD-005 |
| P\_ISD\_SeatOnDelay | ISD | Seat switch closed before "occupied" | s | 1 | 1 | 1 | 0.5 | 5 | 0.5 | Engineering | ISD-005 |
| P\_ISD\_CoolTime | ISD | Cool-down after driving or boom use | s | 120 | 120 | 120 | 120 | 600 | 10 | Engineering | ISD-008 |
| P\_ISD\_RegenCoolTime | ISD | Cool-down after active regen | s | 240 | 240 | 240 | 240 | 900 | 10 | Engineering | ISD-008 |
| P\_ISD\_CoolMaxRpm | ISD | Highest speed that counts as cool-down | rpm | 900 | 900 | 900 | 875 | 900 | 25 | Engineering | ISD-009, ISD-010, ISD-012, ISD-013 |
| P\_ISD\_PedalMax | ISD | No stop above this pedal position | % | 4.8 | 4.8 | 4.8 | 2 | 4.8 | 0.4 | Engineering | ISD-012, ISD-013, ISD-014 |
| P\_ISD\_Tsc1Lead | ISD | TSC1 off before ignition off | s | 0.5 | 0.5 | 0.5 | 0.4 | 2 | 0.1 | Engineering | ISD-013, ISD-015 |
| P\_ISD\_ExtSpeed | ISD | Driven above this = new stop | km/h | 8.0469 | 8.0469 | 8.0469 | 5 | 15 | 1/256 | Engineering | ISD-021 |
| P\_ISD\_CoolantMin | ISD | Cold engine hold below | degC | 60 | 60 | 60 | 40 | 80 | 1 | Engineering | ISD-027 |
| P\_ISD\_AirMin | ISD | Air building hold below | kPa | 624 | 624 | 624 | 480 | 720 | 8 | Engineering | ISD-028 |
| P\_ISD\_CondHoldMax | ISD | Longest cold engine or air building hold in one stop | s | 1200 | 1200 | 1200 | 300 | 1200 | 60 | Engineering | ISD-027, ISD-028, ISD-029 |
| P\_ISD\_AmbCold | ISD | Hold with operator at or below | degC | -6.6562 | -6.6562 | -6.6562 | -20 | 0 | 0.0312 | Engineering | ISD-030 |
| P\_ISD\_AmbHot | ISD | Hold with operator at or above | degC | 29.4375 | 29.4375 | 29.4375 | 25 | 40 | 0.0312 | Engineering | ISD-031 |
| P\_ISD\_TempHyst | ISD | Outside temperature hysteresis | degC | 2 | 2 | 2 | 0.5 | 5 | 0.5 | Engineering | ISD-030, ISD-031 |
| P\_ISD\_LostMin | ISD | Shortest time before an input counts as lost | s | 1 | 1 | 1 | 0.5 | 5 | 0.5 | Engineering | ISD-034 |
| P\_ISD\_FaultDelay | ISD | Input fault time before a DTC | s | 10 | 10 | 10 | 5 | 60 | 5 | Engineering | ISD-035, ISD-037 |
| P\_ISD\_PlausSpeed | ISD | Seat and brake switch check above | km/h | 15 | 15 | 15 | 10 | 30 | 1 | Engineering | ISD-036, ISD-043 |
| P\_ISD\_PlausTime | ISD | Seat and brake switch check time | s | 10 | 10 | 10 | 5 | 60 | 5 | Engineering | ISD-036, ISD-043 |
| P\_ISD\_StopCheckTime | ISD | Engine must have stopped within | s | 10 | 10 | 10 | 5 | 30 | 1 | Engineering | ISD-044 |
| P\_ISD\_LampTime | ISD | Beacon, marker and tail lamps on in AUTO\_STOP | s | 3600 | 3600 | 3600 | 3600 | 7200 | 300 | Engineering | LTG-007 |
| P\_ISD\_LampVoltDelay | ISD | Low voltage time before those lamps go off | s | 60 | 60 | 60 | 30 | 300 | 10 | Engineering | LTG-007 |
| P\_DSP\_OilPressMin | DSP | Low oil pressure alert | kPa | 68 | 68 | 68 | 40 | 200 | 4 | Engineering | DSP-003 |
| P\_DSP\_BatLow | DSP | Low battery alert | V | 11.8 | 11.8 | 11.8 | 11 | 12.5 | 0.05 | Engineering | DSP-004 |
| P\_DSP\_AirLow | DSP | Low air alert | kPa | 416 | 416 | 416 | 416 | 480 | 8 | None (fixed) | DSP-005 |
| P\_DGN\_StallRpm | DGN | Stall detection speed | rpm | 300 | 300 | 300 | 200 | 400 | 25 | Engineering | DGN-002 |
| P\_DGN\_BusWakeTime | DGN | Bus wake-up time after ignition on | s | 5 | 5 | 5 | 1 | 10 | 1 | Engineering | ISD-034, DGN-001 |

**Sheet: Alerts**

| Operator alerts (18 to 31 open) |   |   |   |   |   |   |   |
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
| 14 | ENGINE OFF IN ## SEC | PRESS OK TO EXTEND | 2 | B2 | ISD-017 | Warning over (ISD-019) | No (OK extends) |
| 15 | ENGINE OFF IN ## SEC | NO EXTENSION LEFT | 2 | B2 | ISD-017 | Warning over (ISD-019) | No |
| 16 | LOW AIR PRESSURE | ENGINE OFF IN ## SEC | 1 | B1 | DSP-010 | Condition gone | No (OK extends) |
| 17 | IDLE SHUTDOWN | KEY OFF THEN START | 4 | None | ISD-022 | AUTO\_STOP left | No |
| Priority: 1 critical, 2 warning, 3 caution, 4 information. |   |   |   |   |   |   |   |
| Buzzer: B1 continuous, B2 one beep per second, B3 single chirp. |   |   |   |   |   |   |   |

**Sheet: DTCs**

| VCM diagnostic trouble codes (520213 to 520230 open) |   |   |   |   |   |
|---|---|---|---|---|---|
| SPN | Description | FMI | Set by | Lamp | Clears on |
| 520201 | J1939 message missing | 9 | DGN-001 | Amber | Message back for 10 s |
| 520202 | Engine stall event | 31 | DGN-002 | None (event only) | Logged, count kept |
| 520203 | Run relay disagrees with command | 7 | DGN-003 | Amber | Key cycle |
| 520204 | Analog input out of range | 2 | DGN-004 | Amber | In range for 10 s |
| 520205 | Battery charge high idle timed out | 0 | HID-005 | Amber | Key cycle |
| 520206 | Boom switches both active | 2 | BHY-004 | Amber | Key cycle |
| 520207 | Idle shutdown: park conditions not known | 2 | ISD-035 | Amber | Inputs good for 10 s |
| 520208 | Parking brake switch set while driving | 2 | ISD-036 | Amber | Key cycle |
| 520209 | Idle shutdown: DPF regen state not known | 19 | ISD-037 | Amber | Signal good for 10 s |
| 520210 | Seat switch open while driving | 2 | ISD-043 | Amber | Key cycle |
| 520211 | Idle shutdown event | 31 | ISD-045 | None (event only) | Logged, count kept |
| 520212 | Engine still running after idle shutdown | 7 | ISD-044 | Amber | Key cycle |

**Sheet: Interactions**

| Feature interactions |   |   |   |   |
|---|---|---|---|---|
| Feature | With | Situation | How it is settled | Req ID |
| ESA | BHY, HID, HVC | Several raised idle requests at once | Highest speed wins | ESA-002 |
| BHY | HID | Boom used during battery charge high idle | 1200 rpm while boom is active, back to 1000 rpm after | ESA-002, BHY-002 |
| HID | RGN | Parked regen started during high idle | ECM controls speed in regen and ignores TSC1; HID time limit keeps running | HID-004 |
| HID | HVC | A/C idle-up and low battery together | Highest speed wins | ESA-002 |
| PWR | LTG | Lamp loads while cranking | Markers, headlamps, work lamps and beacon off in CRANK | LTG-001, LTG-003 to LTG-005 |
| PWR | HVC | Blower load with engine off and key in ACC, or ON in AUTO\_STOP | Blower in RUN only | HVC-001 |
| RGN | DSP | Regen needed and regen active together | Alert 10 is the later alert at the same priority | DSP-002 |
| DSP | DGN | Boom switch fault | DTC 520206 and alert 7 raised together | BHY-004 |
| ISD | PWR | Key is ON but the engine is meant to be off | Power mode AUTO\_STOP. K1, accessory relay and starter stay off until the key leaves ON | ISD-015, PWR-001, PWR-002, PWR-011 |
| ISD | PWR | Driver restarts right as the engine stops | K1 stays off for the rest of 2 s, then no crank until the ECM has sent a fresh EngSpeed | PWR-004, PWR-012 |
| ISD | PWR | Engine started from the step with nobody in the seat | Start is allowed (PWR-010 stays retired). The 2 min seat limit runs from engine start unless air or cold engine holds it | ISD-007, ISD-028, ISD-027 |
| ISD | ESA | A speed request is active when the time is up | TSC1 override off for 0.5 s, then ignition off. ISD goes ahead of highest speed wins | ISD-013, ESA-006 |
| ISD | BHY | Boom used while parked, or during the warning | Clock at zero until 5 s after the switch is released; warning goes away. 120 s cool-down starts once the engine is at or below 900 rpm | ISD-024, ISD-009 |
| ISD | BHY | Boom switch stuck, or both active (DTC 520206) | BHY\_Active stays 01b, so the engine stays on. Alert 7 shows for both active; a single stuck switch shows as ISD\_HoldRsn 1 | ISD-024, BHY-004, BHY-005 |
| ISD | BHY | Boom switch pressed in AUTO\_STOP | Nothing moves and no speed is requested: the engine is not running | BHY-001, PWR-011 |
| ISD | HID | Low battery while parked | High idle holds the clock at zero for up to 900 s. In the 600 s lockout after it the clock runs and the engine stops. Keep \[P\_HID\_Lockout\] longer than \[P\_ISD\_IdleLimit\] | ISD-026, HID-004 |
| ISD | RGN | Regen active while parked | Clock at zero. After it ends the clock runs, but no stop before 240 s at or below 900 rpm | ISD-025, ISD-010, ISD-008 |
| ISD | RGN | Regen needed, or requested but not started | Does not hold the engine on. After a stop TRN\_NEUTRAL drops, so DPF\_RegenForce goes to 00b and the driver has to ask again after restart | ISD-025, RGN-004 |
| ISD | HVC | A/C idle-up with nobody in the seat | Clock keeps running. With an operator in the seat hold 7 applies at those temperatures. Idle-up is cut 0.5 s before the stop and not requested in AUTO\_STOP | ISD-032, ESA-006, HVC-002 |
| ISD | HVC | AmbientTemp lost | No A/C idle-up and no temperature hold | ISD-038, HVC-004 |
| ISD | LTG | Lamps after an idle shutdown | Beacon, markers and tails by switch for 60 min or until 12.0 V for 60 s. Hazards always. Headlamps, work lamps off at once | LTG-001 to LTG-005, LTG-007 |
| ISD | DSP | Oil pressure falls to zero after the stop | Alert 2 blocked in AUTO\_STOP only | DSP-003, DSP-008 |
| ISD | DSP | Other alerts active during the warning | Alert 14 or 15 goes ahead of all but alert 1. With low air, alert 16 carries both messages | DSP-009, DSP-010 |
| ISD | DSP | Low air after the stop, key ON | Alert 1 with B1 as before, ahead of alert 17 | DSP-005, DSP-008 |
| ISD | DSP | OK pressed during the warning with another alert waiting behind it | OK extends the idle time and clears nothing else | ISD-020, DSP-006 |
| ISD | DGN | Engine speed drops to zero with the key ON | Event 520211 and not stall 520202. A stall before AUTO\_STOP still logs 520202 | ISD-045, DGN-002 |
| ISD | DGN | ECM, TCM and ABS go silent after the stop | No 520201 for these three. Cluster still monitored | DGN-001 |
| ISD | DGN | Run relay welded when ISD opens it | 520203 from the feedback. If the engine is still running after 10 s: back to RUN, 520212, no more tries until key cycle | ISD-044, DGN-003 |
| ISD | TEL | Counters and state after the stop | VCM\_FeatSts keeps going out in AUTO\_STOP, so the telematics unit gets the new count before the key is turned off | TEL-001, ISD-046, ISD-049 |
| ISD | TEL | Idle hours | IdleHours stops when the engine stops; no change needed | TEL-002 |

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
| G | 2026-10-19 | Cover | Changed | Rev F, Released | Rev G, Proposed. ISD added to the feature list. TS-114 7.4 trace table added at the bottom. | New feature ISD (idle shutdown) |
| G | 2026-10-19 | PWR-001 | Changed | The VCM shall set VCM\_PwrMode from the key switch inputs as defined on the Power Modes tab.<br>Signals: KEY\_ACC, KEY\_IGN, KEY\_ST, VCM\_PwrMode | The VCM shall set VCM\_PwrMode from the key switch inputs and ISD\_State as defined on the Power Modes tab.<br>Signals: KEY\_ACC, KEY\_IGN, KEY\_ST, ISD\_State, VCM\_PwrMode | AUTO\_STOP is entered by ISD, not by the key |
| G | 2026-10-19 | PWR-002 | Changed | The VCM shall energize RUN\_RLY\_CMD whenever KEY\_IGN is active.<br>Signals: KEY\_IGN, RUN\_RLY\_CMD | The VCM shall energize RUN\_RLY\_CMD whenever KEY\_IGN is active, except in power mode AUTO\_STOP and during the off time in PWR-012.<br>Signals: KEY\_IGN, VCM\_PwrMode, RUN\_RLY\_CMD | Rev F text would close K1 again as long as the key is ON |
| G | 2026-10-19 | PWR-004 | Changed | The VCM shall energize STR\_RLY\_CMD only while KEY\_ST is active, TRN\_NEUTRAL is active and EngSpeed is below \[P\_PWR\_CrankInhibitRpm\].<br>Signals: KEY\_ST, TRN\_NEUTRAL, EngSpeed, STR\_RLY\_CMD | The VCM shall energize STR\_RLY\_CMD only in power mode CRANK while KEY\_ST is active, TRN\_NEUTRAL is active and EngSpeed, received since RUN\_RLY\_CMD was last energized, is below \[P\_PWR\_CrankInhibitRpm\].<br>Signals: KEY\_ST, TRN\_NEUTRAL, EngSpeed, RUN\_RLY\_CMD, VCM\_PwrMode, STR\_RLY\_CMD | No crank out of AUTO\_STOP; no crank on an old EngSpeed value after the ECM was silent |
| G | 2026-10-19 | PWR-007 | Changed | The VCM shall energize ACC\_RLY\_CMD in power modes ACC and RUN and de-energize it in OFF and CRANK. | The VCM shall energize ACC\_RLY\_CMD in power modes ACC and RUN and de-energize it in OFF, CRANK and AUTO\_STOP. | Accessory loads (3 to 12 A) go off in AUTO\_STOP |
| G | 2026-10-19 | HVC-002 | Changed | The VCM shall request \[P\_HVC\_IdleUpRpm\] when AC\_SW is on and AmbientTemp is at or above \[P\_HVC\_IdleUpTemp\].<br>Signals: AC\_SW, AmbientTemp, TSC1\_ReqSpeed | The VCM shall request \[P\_HVC\_IdleUpRpm\] in power mode RUN when AC\_SW is on and AmbientTemp is at or above \[P\_HVC\_IdleUpTemp\].<br>Signals: VCM\_PwrMode, AC\_SW, AmbientTemp, TSC1\_ReqSpeed | Rev F text had no power mode, so A/C idle-up could ask for 800 rpm with the engine stopped |
| G | 2026-10-19 | LTG-001 | Changed | The VCM shall energize BEACON\_RLY\_CMD while BEACON\_SW is on and power mode is RUN. | The VCM shall energize BEACON\_RLY\_CMD while BEACON\_SW is on and power mode is RUN, or AUTO\_STOP until LTG-007 turns it off. | Beacon stays on its switch after an idle shutdown |
| G | 2026-10-19 | LTG-004 | Changed | The VCM shall turn on the marker and tail lamps while MARKER\_SW is on and power mode is ACC or RUN. | The VCM shall turn on the marker and tail lamps while MARKER\_SW is on and power mode is ACC or RUN, or AUTO\_STOP until LTG-007 turns them off. | Markers and tails stay on their switch after an idle shutdown |
| G | 2026-10-19 | DSP-002 | Changed | When more than one alert is active, the VCM shall send the one with the highest priority (1 is highest), then the most recent. | When more than one alert is active, the VCM shall send the one with the highest priority (1 is highest), then the most recent, except as stated in DSP-008 to DSP-010. | Shutdown warning has to be seen |
| G | 2026-10-19 | DSP-003 | Changed | The VCM shall show alert 2 when KEY\_IGN is active and EngOilPress is below \[P\_DSP\_OilPressMin\], or not received, for 3 s, starting 10 s after KEY\_IGN becomes active.<br>Signals: KEY\_IGN, EngOilPress | The VCM shall show alert 2 when KEY\_IGN is active, power mode is not AUTO\_STOP and EngOilPress is below \[P\_DSP\_OilPressMin\], or not received, for 3 s, starting 10 s after KEY\_IGN becomes active.<br>Signals: KEY\_IGN, VCM\_PwrMode, EngOilPress | False LOW OIL PRESSURE and continuous buzzer on the mule truck |
| G | 2026-10-19 | DSP-005 | Changed | The VCM shall show alert 1 and sound buzzer pattern B1 when KEY\_IGN is active and AirPress\_Ckt1 or AirPress\_Ckt2 is below \[P\_DSP\_AirLow\]. | The VCM shall show alert 1, or alert 16 in its place under DSP-010, and sound buzzer pattern B1 when KEY\_IGN is active and AirPress\_Ckt1 or AirPress\_Ckt2 is below \[P\_DSP\_AirLow\]. | Alert 16 stands in for alert 1 during an ISD countdown. Condition and buzzer are unchanged and it still works in AUTO\_STOP |
| G | 2026-10-19 | DSP-006 | Changed | The VCM shall clear a priority 3 or 4 alert from the cluster when DSP\_OK is pressed, if the Alerts tab lists it as clearable.<br>Signals: DSP\_OK | The VCM shall clear a priority 3 or 4 alert from the cluster when DSP\_OK is pressed, if it is the alert on display and the Alerts tab lists it as clearable.<br>Signals: DSP\_OK, DSP\_AlertID | One press of OK must not extend the idle time and also clear an alert nobody can see |
| G | 2026-10-19 | DGN-001 | Changed | The VCM shall set DTC 520201 when KEY\_IGN is active and any periodic message on the Signals tab with a source other than the VCM is missing for five times its period.<br>Parameters: (blank)<br>Signals: KEY\_IGN | The VCM shall set DTC 520201 when KEY\_IGN is active and any periodic message on the Signals tab with a source other than the VCM is missing for five times its period, except messages from the ECM, TCM and ABS in power mode AUTO\_STOP and for \[P\_DGN\_BusWakeTime\] after RUN\_RLY\_CMD is … | 520201 for TCM, ABS and ECM on the mule truck. Cluster is on battery and stays monitored |
| G | 2026-10-19 | DGN-002 | Changed | The VCM shall record an engine stall event (DTC 520202) when EngSpeed falls below \[P\_DGN\_StallRpm\] for 1 s with KEY\_IGN active, after the engine has been running for 10 s or more.<br>Signals: KEY\_IGN, EngSpeed | The VCM shall record an engine stall event (DTC 520202) when EngSpeed falls below \[P\_DGN\_StallRpm\] for 1 s with KEY\_IGN active and power mode not AUTO\_STOP, after the engine has been running for 10 s or more since KEY\_IGN last became active.<br>Signals: KEY\_IGN, EngSpeed, VCM\_PwrMode | A false stall (520202) was logged on every stop. The 10 s condition is cleared so the next key-on does not log one either |
| G | 2026-10-19 | TEL-003 | Changed | Signals: IdleHours | Signals: IdleHours, ISD\_StopCount, ISD\_ExtCount | Two more counters use the same memory |
| G | 2026-10-19 | PWR-011 | Added |   | The VCM shall keep RUN\_RLY\_CMD, ACC\_RLY\_CMD and STR\_RLY\_CMD de-energized for as long as power mode is AUTO\_STOP. | Kickoff 2026-10-08 D12, D13; AB-2217 Rev C 6.4 |
| G | 2026-10-19 | PWR-012 | Added |   | After AUTO\_STOP the VCM shall not energize RUN\_RLY\_CMD until it has been off for \[P\_PWR\_IgnOffMin\]. Tolerance -0/+0.5 s. | AB-2217 Rev C 6.1 |
| G | 2026-10-19 | PWR-013 | Added |   | If the VCM resets while in AUTO\_STOP and KEY\_IGN is active when it wakes, the VCM shall return to AUTO\_STOP. | Derived from PWR-011 |
| G | 2026-10-19 | ESA-006 | Added |   | The VCM shall send TSC1\_OvrMode = 00b while ISD\_State is 6 or power mode is AUTO\_STOP, whatever any feature is requesting. | AB-2217 Rev C 3.3; Derived from ISD-013 |
| G | 2026-10-19 | ISD-001 | Added |   | The VCM shall run idle shutdown only while \[P\_ISD\_Enable\] is 1. | Kickoff 2026-10-08 D1; TS-114 Rev 3 7.4.10 |
| G | 2026-10-19 | ISD-002 | Added |   | The VCM shall treat the truck as parked and idling (armed) only while all of these are true: power mode is RUN, PRK\_BRK\_SW is set, TRN\_NEUTRAL is active, VehSpeed is below \[P\_ISD\_StopSpeed\] and the engine is running. | Kickoff 2026-10-08 D2; TS-114 Rev 3 7.4.1 |
| G | 2026-10-19 | ISD-003 | Added |   | The VCM shall set ISD\_IdleTmr and ISD\_SeatTmr to zero, and keep them there, while the truck is not armed (ISD-002). | Kickoff 2026-10-08 D2, D9 |
| G | 2026-10-19 | ISD-004 | Added |   | ECM parameter 6-01 "Idle Shutdown Enable" shall be set to Disabled in the vehicle parameter file of every HT4 that has ISD. | Kickoff 2026-10-08 D15; AB-2217 Rev C 2 |
| G | 2026-10-19 | ISD-005 | Added |   | The VCM shall set ISD\_SeatOcc to 0 after SEAT\_SW has been open for \[P\_ISD\_SeatOffDelay\] and to 1 after it has been closed for \[P\_ISD\_SeatOnDelay\]. | Kickoff 2026-10-08 D8; S. Wong e-mail 2026-10-13 item 1 |
| G | 2026-10-19 | ISD-006 | Added |   | The VCM shall count ISD\_IdleTmr up from zero while the truck is armed (ISD-002) and no hold with ISD\_HoldRsn 1 to 11 is active. | Kickoff 2026-10-08 D2, D3; TS-114 Rev 3 7.4.1 |
| G | 2026-10-19 | ISD-007 | Added |   | The VCM shall count ISD\_SeatTmr up from the moment SEAT\_SW opens while the truck is armed (ISD-002) and no hold with ISD\_HoldRsn 1 to 5 or 8 to 11 is active. | Kickoff 2026-10-08 D8; TS-114 Rev 3 7.4.2 |
| G | 2026-10-19 | ISD-008 | Added |   | The VCM shall calculate ISD\_TimeLeft every 100 ms as the largest of (a) \[P\_ISD\_IdleLimit\] minus ISD\_IdleTmr or, while ISD\_SeatOcc is 0, the smaller of that and \[P\_ISD\_SeatLimit\] minus ISD\_SeatTmr; (b) \[P\_ISD\_CoolTime\] minus ISD\_CoolTmr; (c) \[P\_ISD\_RegenCoolTime\] minus ISD\_RegenTmr; and zero. | Kickoff 2026-10-08 D1, D8; TS-114 Rev 3 7.4.1, 7.4.2; AB-2217 Rev C 4; S. Wong e-mail 2026-10-13 item 7 |
| G | 2026-10-19 | ISD-009 | Added |   | The VCM shall count ISD\_CoolTmr while the engine is running, TRN\_NEUTRAL is active, BHY\_Active is 00b and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], pause it above that speed, and set it to zero while any of the others is not true. Tolerance -0/+2 %. | AB-2217 Rev C 4 |
| G | 2026-10-19 | ISD-010 | Added |   | The VCM shall count ISD\_RegenTmr while DPF\_RegenActive is 00b or 10b, TRN\_NEUTRAL is active, BHY\_Active is 00b and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], pause it under load or above that speed, and set it to zero while DPF\_RegenActive is 01b, 11b or lost. Tolerance -0/+2 %. | AB-2217 Rev C 4 |
| G | 2026-10-19 | ISD-011 | Added |   | The VCM shall start, pause, stop, clear and keep the ISD timers and flags as stated for each one in the Note column of the Signals tab. | Request from C. Ward in kickoff notes |
| G | 2026-10-19 | ISD-012 | Added |   | The VCM shall not leave ISD\_State 5 for ISD\_State 6 while AccelPedal is above \[P\_ISD\_PedalMax\] or EngSpeed is above \[P\_ISD\_CoolMaxRpm\]. | Kickoff 2026-10-08 D11; TS-114 Rev 3 7.4.5; AB-2217 Rev C 4 |
| G | 2026-10-19 | ISD-013 | Added |   | When ISD\_TimeLeft is 0, AccelPedal is at or below \[P\_ISD\_PedalMax\] and EngSpeed is at or below \[P\_ISD\_CoolMaxRpm\], the VCM shall hold ISD\_State 6 for \[P\_ISD\_Tsc1Lead\] before it enters AUTO\_STOP. Tolerance -0.1/+0.25 s. | Kickoff 2026-10-08 D12; AB-2217 Rev C 3.3 |
| G | 2026-10-19 | ISD-014 | Added |   | If the truck is no longer armed, a hold with ISD\_HoldRsn 1 to 11 starts or AccelPedal goes above \[P\_ISD\_PedalMax\] while ISD\_State is 6, the VCM shall leave ISD\_State 6 without de-energizing RUN\_RLY\_CMD. | Kickoff 2026-10-08 D9, D11; Derived from ISD-013 |
| G | 2026-10-19 | ISD-015 | Added |   | When ISD\_State has been 6 for \[P\_ISD\_Tsc1Lead\], the VCM shall enter power mode AUTO\_STOP with the key still ON. | Kickoff 2026-10-08 D12; TS-114 Rev 3 7.4.1; AB-2217 Rev C 3.1, 3.2 |
| G | 2026-10-19 | ISD-016 | Added |   | On entering AUTO\_STOP the VCM shall set ISD\_State to 7 and ISD\_IdleTmr, ISD\_SeatTmr and ISD\_CoolTmr to zero. | Derived from ISD-015; request from C. Ward in kickoff notes |
| G | 2026-10-19 | ISD-017 | Added |   | From the time ISD\_TimeLeft reaches \[P\_ISD\_WarnTime\] until AUTO\_STOP, the VCM shall show alert 14 if ISD\_ExtUsed is 0, or alert 15 if it is 1, with buzzer pattern B2, except as stated in DSP-010. Time from warning to stop is never less than \[P\_ISD\_WarnTime\]. | Kickoff 2026-10-08 D9; TS-114 Rev 3 7.4.3 |
| G | 2026-10-19 | ISD-018 | Added |   | While alert 14, 15 or 16 is active the VCM shall send ISD\_TimeLeft, rounded up to the next whole second, in DSP\_Count. | Kickoff 2026-10-08 D9; S. Wong e-mail 2026-10-13 item 5 |
| G | 2026-10-19 | ISD-019 | Added |   | The VCM shall end the warning when the truck is no longer armed, a hold with ISD\_HoldRsn 1 to 11 starts or ISD\_TimeLeft goes above \[P\_ISD\_WarnTime\]. | Kickoff 2026-10-08 D8, D9 |
| G | 2026-10-19 | ISD-020 | Added |   | When DSP\_OK changes from 00b to 01b in ISD\_State 4 or 5 and ISD\_ExtUsed is 0, the VCM shall set ISD\_IdleTmr and ISD\_SeatTmr to zero and ISD\_ExtUsed to 1. | Kickoff 2026-10-08 D10; TS-114 Rev 3 7.4.4 |
| G | 2026-10-19 | ISD-021 | Added |   | The VCM shall set ISD\_ExtUsed back to 0 only when VehSpeed goes above \[P\_ISD\_ExtSpeed\]. | Kickoff 2026-10-08 D10; TS-114 Rev 3 7.4.4 |
| G | 2026-10-19 | ISD-022 | Added |   | The VCM shall show alert 17 in power mode AUTO\_STOP. | Kickoff 2026-10-08 D12, point from G. Vandenberg; TS-114 Rev 3 7.3.1, 7.4.9 |
| G | 2026-10-19 | ISD-023 | Added |   | While hold 9 is active, or the truck is armed and any other hold with ISD\_HoldRsn 1 to 11 is active, the VCM shall keep ISD\_IdleTmr at zero and ISD\_State at 2. | Kickoff 2026-10-08 D3, D4, D5 |
| G | 2026-10-19 | ISD-024 | Added |   | The VCM shall apply hold 1 while BHY\_Active is 01b. | Kickoff 2026-10-08 D3; TS-114 Rev 3 7.4.7 |
| G | 2026-10-19 | ISD-025 | Added |   | The VCM shall apply hold 2 while DPF\_RegenActive is 01b. | Kickoff 2026-10-08 D3; TS-114 Rev 3 7.4.7; AB-2217 Rev C 4 |
| G | 2026-10-19 | ISD-026 | Added |   | The VCM shall apply hold 3 while HID\_Active is 01b. | Kickoff 2026-10-08 D3 |
| G | 2026-10-19 | ISD-027 | Added |   | The VCM shall apply hold 4 while EngCoolantTemp is below \[P\_ISD\_CoolantMin\] and ISD\_ColdTmr is below \[P\_ISD\_CondHoldMax\]. | Kickoff 2026-10-08 D4; AB-2217 Rev C 4 |
| G | 2026-10-19 | ISD-028 | Added |   | The VCM shall apply hold 5 while AirPress\_Ckt1 or AirPress\_Ckt2 is below \[P\_ISD\_AirMin\] and ISD\_AirTmr is below \[P\_ISD\_CondHoldMax\]. | Kickoff 2026-10-08 D4; C. Ward e-mail 2026-10-13 |
| G | 2026-10-19 | ISD-029 | Added |   | The VCM shall start ISD\_ColdTmr when hold 4, and ISD\_AirTmr when hold 5, first becomes active in a stop, and count each whenever the engine is running, up to \[P\_ISD\_CondHoldMax\]. Tolerance +0/-2 %. | Kickoff 2026-10-08 D4 |
| G | 2026-10-19 | ISD-030 | Added |   | With ISD\_SeatOcc at 1, the VCM shall apply hold 6 from AmbientTemp at or below \[P\_ISD\_AmbCold\] until it is more than \[P\_ISD\_TempHyst\] above \[P\_ISD\_AmbCold\]. | Kickoff 2026-10-08 D5; TS-114 Rev 3 7.4.6 |
| G | 2026-10-19 | ISD-031 | Added |   | With ISD\_SeatOcc at 1, the VCM shall apply hold 7 from AmbientTemp at or above \[P\_ISD\_AmbHot\] until it is more than \[P\_ISD\_TempHyst\] below \[P\_ISD\_AmbHot\]. | Kickoff 2026-10-08 D5; TS-114 Rev 3 7.4.6 |

… (118 more rows in the original file)
