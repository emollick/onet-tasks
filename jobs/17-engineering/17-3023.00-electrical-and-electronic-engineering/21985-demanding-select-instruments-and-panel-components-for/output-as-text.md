# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-118\_Component\_Selection.xlsx

[Open the file](output/26-118_Component_Selection.xlsx) · Excel workbook, 105 KB

**Sheet: Summary**

| 26-118 component selection: instruments and LCP-1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Maple Rapids Heat Treating, EG-6000 generator and H2/N2 blend panel. Work order 26-118-07. For N. Hunter, Controls Engineering. Checked by: \_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |
| Spec | Check | Result | Limit | Status | Sheet |
| 3.2 | IS entity calculation, circuits passing | 16 of 16 | all | OK | IS calc |
| 4 | Transmitter loop volts, smallest margin | 1.1 V | 0 V | OK | Loop voltage |
| 5.5 | Pilot current, XV-504 and XV-507 | 39.7 and 40.8 mA | 35 mA min. | OK | Loop voltage |
| 4.1 | Pressure, temperature, gas and probe error | 15 of 15 tags | all | OK | Error |
| 4.1 | FIT-511 nitrogen at 600 scfh | ±1.0 % | ±2.0 % | OK | Error |
| 4.1 | FIT-510 hydrogen at 300 scfh | ±1.8 % | ±2.0 % | OK | Error |
| 4.1 | FIT-510 hydrogen at 150 scfh | ±2.9 % | ±2.0 % | NOT MET | Error, Departures D1 |
| 5.2 | No module shared between safety and control | 22 of 22 | all | OK | Rail R3 and PLC |
| 6.1 | Spare channels on the fullest module | 1 | 1 | OK | Rail R3 and PLC |
| 7.1 | Rail R3 free length | 0.2222 | 20 % | OK | Rail R3 and PLC |
| 7.2 | Panel internal temperature | 56.2 C | 60 C | OK | Panel temp |
| 7.3 | 24 V supply loading, battery charging | 0.5116 | 80 % | OK | DC and battery |
| 7.4 | 60 min battery current, needed / available aged | 5.9 / 7.6 A | needed ≤ available | OK | DC and battery |
| 3.5, 4.5 | Listing and ambient fit, devices passing | 21 of 21 | all | OK | Safety and site |
| One requirement is not met: hydrogen flow accuracy at the bottom end. See Departures D1. Open points that could change a circuit are listed there as C1 to C7. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| Selection |   | One line per tag: instrument, interface and channel, PLC module and channel, cable, part numbers |   |   |   |
| Rail R3 and PLC |   | What sits on R3, in order, with positions. PLC slots and channels |   |   |   |
| Panel items |   | Panel items with quantity, amps and watts |   |   |   |
| Order list |   | Quantities by part number, split order and stock |   |   |   |
| IS calc, Loop voltage, Error, Panel temp, DC and battery |   | The section 8.2 calculations |   |   |   |
| Safety and site |   | SIL, separation, gas group, approval and ambient checks |   |   |   |
| Departures |   | Section 8.3 list, for the owner |   |   |   |
| Options rejected |   | What was turned down and why. Internal |   |   |   |
| Inputs, Data field, Data panel |   | Every number the calcs use, with its source |   |   |   |
| How to use it |   |   |   |   |   |
| Blue cells are typed, black cells are formulas. Change a model on Selection, a module on Rail R3 and PLC, or a value on Inputs and everything follows. To follow a number back: summary, calc sheet, then Inputs or Data. |   |   |   |   |   |
| Loads: change amps or quantity on Panel items, or put DO8 in slot 8. Panel temperature, R3 gap, supply and battery all update. Where a new model is tried, its row must exist on Data field or Data panel. |   |   |   |   |   |

**Sheet: Selection**

| Component selection schedule by tag |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-118, Maple Rapids Heat Treating. Basis: instrument and I/O list Rev C, MR-40-9100 Rev 2, library July 2026, e-mails of 08/06 and 08/07/2026.  Blue = my selection. Black = looked up. C = control, S = safety. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interface IS-04/2 means module IS-04 on rail R3, channel 2. PLC S2/3 means slot 2, channel 3. Tags not marked KAS on the list (BE-306, XV-307 A/B, PSL-308, M-345, PI-514) are by others and not selected here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Service | Area | Stream | Location class | Gas group | C / S | Range | Maker | Instrument | KAS P/N | Supply | Head trans- mitter | KAS P/N | Interface / ch | Interface model |
| PIT-301 | Natural gas supply pressure | A1 | NG | Class I, Div 2 | D | C | 0-10 psig | Hallmont | HP40-2S | 40-1122 | Order | - | - | IS-04/1 | IA-125D |
| PDIT-303 | Reaction gas flow element DP | A1 | NG | Class I, Div 2 | D | C | 0-25 inWC | Norvane | 3150-1S | 40-1101 | Stock | - | - | IS-01/1 | IA-128S |
| TE-310 | Retort temperature, control | Generator | RX | Unclassified | - | C | 0-2,200 F | Ferriter | TCS-XD | 40-1243 | Stock | - | - | direct | - |
| TE-311 | Retort excess temperature (TSHH-311) | Generator | RX | Unclassified | - | S | 0-2,200 F | Ferriter | TCS-S | 40-1241 | Stock | - | - | DR-1/1 | LM-53 |
| AE-312 | Generator oxygen probe OP-9 | Generator | RX | Unclassified | - | C | 0-1,250 mV | KAS process group | OP-9 probe | by process group | By others | - | - | CN-1/1 | SC-HZ |
| PIT-320 | RX header pressure | A2 | RX | Class I, Div 1 | B | C | 0-20 inWC | Norvane | 3150-1S | 40-1101 | Stock | - | - | IS-02/1 | IA-128S |
| PIT-321 | RX header pressure, high-high | A2 | RX | Class I, Div 1 | B | S | 0-30 inWC | Norvane | 3150-2S | 40-1104 | Stock | - | - | IS-07/1 | IA-128S |
| TE-322 | RX cooler outlet temperature | A2 | RX | Class I, Div 1 | B | C | 0-250 F | Ferriter | RT-A3 | 40-1201 | Stock | TTH-1 | 40-1210 | IS-04/2 | IA-125D |
| TE-323 | RX compressor discharge temperature | A2 | RX | Class I, Div 1 | B | S | 0-250 F | Ferriter | RT-A3 | 40-1201 | Stock | - | - | IS-09/1 | IT-1 |
| LSH-325 | RX cooler condensate pot level | A2 | RX | Class I, Div 1 | B | C | - | Sturgis | LF-20 | 40-1412 | Order | - | - | IS-06/1 | ID-1 |
| AIT-330A | RX gas CO | Analyzer cab. | RX | Unclassified | - | C | 0-25 % | Owner furnished | Analyzer AN-07 | by owner | By others | - | - | direct | - |
| AIT-330B | RX gas CO2 | Analyzer cab. | RX | Unclassified | - | C | 0-1 % | Owner furnished | Analyzer AN-07 | by owner | By others | - | - | direct | - |
| AE-340 | Ambient CO, operator aisle | Aisle | Air | Unclassified | - | S | 0-300 ppm | Kestrel | GD-COX | 40-1512 | Order | - | - | direct | - |
| PIT-501 | Hydrogen supply pressure | A3 | H2 | Class I, Div 1 | B | C | 0-250 psig | Hallmont | HP40-3G | 40-1125 | Order | - | - | IS-05/1 | IA-125D |
| PIT-502 | Hydrogen supply pressure, high-high | A3 | H2 | Class I, Div 1 | B | S | 0-250 psig | Hallmont | HP40-3G | 40-1125 | Order | - | - | IS-08/1 | IA-125D |
| XV-504 | Hydrogen pad isolation valve pilot | A3 | H2 | Class I, Div 1 | B | S | - | Corvane | SV-8L | 40-1421 | Stock | - | - | IS-11/1 | IV-1H |
| ZSC-505 | XV-504 closed | A3 | H2 | Class I, Div 1 | B | S | - | Sturgis | PX-12L | 40-1402 | Order | - | - | IS-10/1 | ID-2 |
| FIT-510 | Hydrogen flow to blend | A4 | H2 | Class I, Div 2 | B | C | 0-3,000 scfh | Aldine | TM-30 | 40-1306 | Order | - | - | direct | - |
| FIT-511 | Nitrogen flow to blend | A4 | N2 | Class I, Div 2 | B | C | 0-6,000 scfh | Brightwater | CM-25 | 40-1301 | Stock | - | - | IS-03/1 | IA-128S |
| PIT-512 | Blend header pressure | A4 | BL | Class I, Div 2 | B | C | 0-100 psig | Hallmont | HP40-3G | 40-1125 | Order | - | - | IS-05/2 | IA-125D |
| PIT-513 | Blend header pressure, low-low | A4 | BL | Class I, Div 2 | B | S | 0-100 psig | Hallmont | HP40-3G | 40-1125 | Order | - | - | IS-08/2 | IA-125D |
| ZSC-506 | XV-507 closed | A4 | H2 | Class I, Div 2 | B | S | - | Sturgis | PX-12N | 40-1401 | Stock | - | - | IS-10/2 | ID-2 |
| XV-507 | Blend panel hydrogen shutoff valve pilot | A4 | H2 | Class I, Div 2 | B | S | - | Corvane | SV-8L | 40-1421 | Stock | - | - | IS-12/1 | IV-1H |
| AE-520 | Combustible gas at blend panel | A4 | Air | Class I, Div 2 | B | S | 0-100 % LEL | Kestrel | GD-CAT | 40-1502 | Order | - | - | direct | - |
| Shaded left columns = safety tag. Orange = order, not stock. Calibrated ranges are the list ranges. Pad instruments: each runs on a new 30 ft tail, then one pair of the existing cable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raceway: trays T1 and T2 and rail wireways carry both IS (blue) and non-IS (gray) cable. Keep 50 mm or a grounded divider between them, NEC 504.30. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rail R3 and PLC**

| Rail R3 layout and PLC slot map |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left to right on R3. Control modules first, safety modules after. No module carries both classes. Tags are read back from Selection. |   |   |   |   |   |   |   |   |   |   |   |   |
| Interface modules |   |   |   |   |   |   |   |   |   |   |   |   |
| Pos. | Module | Model | KAS P/N | Supply | Class | Channel 1 | Channel 2 | Start, mm | End, mm | 24 V, A | Heat, W | Class separation |
| 1 | IS-01 | IA-128S | 40-2101 | Stock | C | PDIT-303 | - | 0 | 20 | 0.065 | 1.6 | OK |
| 2 | IS-02 | IA-128S | 40-2101 | Stock | C | PIT-320 | - | 30 | 50 | 0.065 | 1.6 | OK |
| 3 | IS-03 | IA-128S | 40-2101 | Stock | C | FIT-511 | - | 60 | 80 | 0.065 | 1.6 | OK |
| 4 | IS-04 | IA-125D | 40-2103 | Stock | C | PIT-301 | TE-322 | 90 | 110 | 0.105 | 2.3 | OK |
| 5 | IS-05 | IA-125D | 40-2103 | Stock | C | PIT-501 | PIT-512 | 120 | 140 | 0.105 | 2.3 | OK |
| 6 | IS-06 | ID-1 | 40-2121 | Stock | C | LSH-325 | - | 150 | 170 | 0.035 | 0.8 | OK |
| 7 | IS-07 | IA-128S | 40-2101 | Stock | S | PIT-321 | - | 180 | 200 | 0.065 | 1.6 | OK |
| 8 | IS-08 | IA-125D | 40-2103 | Stock | S | PIT-502 | PIT-513 | 210 | 230 | 0.105 | 2.3 | OK |
| 9 | IS-09 | IT-1 | 40-2111 | Stock | S | TE-323 | - | 240 | 260 | 0.05 | 1.2 | OK |
| 10 | IS-10 | ID-2 | 40-2122 | Stock | S | ZSC-505 | ZSC-506 | 270 | 290 | 0.05 | 1.1 | OK |
| 11 | IS-11 | IV-1H | 40-2132 | Order | S | XV-504 | - | 300 | 320 | 0.085 | 1.5 | OK |
| 12 | IS-12 | IV-1H | 40-2132 | Order | S | XV-507 | - | 330 | 350 | 0.085 | 1.5 | OK |
| R2 | CN-1 | SC-HZ | 40-3202 | Order | C | AE-312 | - | - | - | 0.045 | 1 | OK |
| Door | DR-1 | LM-53 | 40-3303 | Order | S | TE-311 | - | - | - | 0 | 5 | OK |
|   | Gap used, mm | (panel temp) | 10 | Used, mm | 350 | Free, mm | 100 | Free | 0.2222 | Required | 0.2 | OK |
| Twelve modules is the ceiling on this rail. A thirteenth with its 10 mm gap leaves 15.6 % free, under the 20 % the spec asks for. Leave the last 100 mm empty. |   |   |   |   |   |   |   |   |   |   |   |   |
| PLC slots, base LXB-8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Module | KAS P/N | Supply | Class | Channels | Used by tags | Reserved | Spare | 24 V, A | Heat, W | Spare check | Class separation |
| S1 | AI8-H | 40-3105 | Stock | C | 8 | 7 | 0 | 1 | 0.12 | 2.9 | OK | OK |
| S2 | AI8-HI | 40-3106 | Order | C | 8 | 4 | 1 | 3 | 0.13 | 3.2 | OK | OK |
| S3 | TC4 | 40-3111 | Stock | C | 4 | 1 | 0 | 3 | 0.085 | 2 | OK | OK |
| S4 | DI16 | 40-3131 | Stock | C | 16 | 1 | 1 | 14 | 0.1 | 2.4 | OK | OK |
| S5 | SAI8 | 40-3121 | Order | S | 8 | 6 | 0 | 2 | 0.17 | 4.1 | OK | OK |
| S6 | SDI8 | 40-3132 | Stock | S | 8 | 3 | 1 | 4 | 0.125 | 3 | OK | OK |
| S7 | SDO4 | 40-3134 | Stock | S | 4 | 2 | 1 | 1 | 0.14 | 3.4 | OK | OK |
| S8 | open | - | - | - | 0 | 0 | 0 | 0 | 0 | 0 | open slot | OK |
| Slot 8: no standard outputs are on the list, so no DO8 is ordered. If the pilot lights and stack light on E-201 are PLC driven, put a stock DO8 here. The supply and battery are checked with it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel map |   |   |   |   |   |   |   |   |   |   |   |   |
| Ch. | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |   |   |   |   |
|   | AI8-H | AI8-HI | TC4 | DI16 | SAI8 | SDI8 | SDO4 | open |   |   |   |   |
| 1 | PIT-301 | AIT-330A | TE-310 | LSH-325 | PIT-321 | TE-311 | XV-504 |   |   |   |   |   |
| 2 | PDIT-303 | AIT-330B | spare | Reset | TE-323 | ZSC-505 | XV-507 |   |   |   |   |   |
| 3 | PIT-320 | AE-312 | spare | spare | PIT-502 | ZSC-506 | M-345 trip |   |   |   |   |   |
| 4 | TE-322 | FIT-510 | spare | spare | PIT-513 | E-stop | spare |   |   |   |   |   |
| 5 | PIT-501 | FIT-510B option |   | spare | AE-520 | spare |   |   |   |   |   |   |
| 6 | FIT-511 | spare |   | spare | AE-340 | spare |   |   |   |   |   |   |
| 7 | PIT-512 | spare |   | spare | spare | spare |   |   |   |   |   |   |
| 8 | spare | spare |   | spare | spare | spare |   |   |   |   |   |   |
| DI16 channels 9 to 16 are spare and not shown. |   |   |   |   |   |   |   |   |   |   |   |   |
| Channels reserved for points not selected by tag |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot/ch | Point | Reason |   |   |   |   |   |   |   |   |   |   |
| S2/5 | FIT-510B option | Low-range hydrogen meter, if Beatriz takes it |   |   |   |   |   |   |   |   |   |   |
| S4/2 | Reset | Door pushbutton, E-201 note 3. Not on Rev C |   |   |   |   |   |   |   |   |   |   |
| S6/4 | E-stop | Door button, E-201 note 3. Not on Rev C |   |   |   |   |   |   |   |   |   |   |
| S7/3 | M-345 trip | Compressor permissive through interposing relay. PIT-321 and TE-323 trip it. AE-340 assumed to use it too: the list names no action |   |   |   |   |   |   |   |   |   |   |

**Sheet: Panel items**

| Panel items and 24 VDC / heat schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities count the modules placed on Rail R3 and PLC. Amps are at 24 VDC. Heat is inside LCP-1. |   |   |   |   |   |   |   |   |   |   |   |
| Group | Item | Maker | KAS P/N | Supply | Qty | A each | W each | A total | W total | Location | Source / remark |
| IS interface | IA-128S | Pallister | 40-2101 | Stock | 4 | 0.065 | 1.6 | 0.26 | 6.4 | R3 | IS-1 |
| IS interface | IA-125D | Pallister | 40-2103 | Stock | 3 | 0.105 | 2.3 | 0.315 | 6.9 | R3 | IS-1 |
| IS interface | IT-1 | Pallister | 40-2111 | Stock | 1 | 0.05 | 1.2 | 0.05 | 1.2 | R3 | IS-2 |
| IS interface | ID-1 | Pallister | 40-2121 | Stock | 1 | 0.035 | 0.8 | 0.035 | 0.8 | R3 | IS-2 |
| IS interface | ID-2 | Pallister | 40-2122 | Stock | 1 | 0.05 | 1.1 | 0.05 | 1.1 | R3 | IS-2 |
| IS interface | IV-1H | Pallister | 40-2132 | Order | 2 | 0.085 | 1.5 | 0.17 | 3 | R3 | IS-3 |
|   | Subtotal IS interfaces |   |   |   | 12 |   |   | 0.88 | 19.4 |   |   |
| PLC I/O | AI8-H | Lockhart | 40-3105 | Stock | 1 | 0.12 | 2.9 | 0.12 | 2.9 | R1 | PD-1 |
| PLC I/O | AI8-HI | Lockhart | 40-3106 | Order | 1 | 0.13 | 3.2 | 0.13 | 3.2 | R1 | PD-1 |
| PLC I/O | TC4 | Lockhart | 40-3111 | Stock | 1 | 0.085 | 2 | 0.085 | 2 | R1 | PD-2 |
| PLC I/O | DI16 | Lockhart | 40-3131 | Stock | 1 | 0.1 | 2.4 | 0.1 | 2.4 | R1 | PD-3 |
| PLC I/O | SAI8 | Lockhart | 40-3121 | Order | 1 | 0.17 | 4.1 | 0.17 | 4.1 | R1 | PD-3 |
| PLC I/O | SDI8 | Lockhart | 40-3132 | Stock | 1 | 0.125 | 3 | 0.125 | 3 | R1 | PD-3 |
| PLC I/O | SDO4 | Lockhart | 40-3134 | Stock | 1 | 0.14 | 3.4 | 0.14 | 3.4 | R1 | PD-3 |
| PLC I/O | DO8 | Lockhart | 40-3133 | Stock | 0 | 0.09 | 2.2 | 0 | 0 | R1 | PD-3 Not ordered, see slot 8 note |
|   | Subtotal PLC I/O |   |   |   | 7 |   |   | 0.87 | 21 |   |   |
| Conditioner | SC-HZ | Ferriter | 40-3202 | Order | 1 | 0.045 | 1 | 0.045 | 1 | R2 | PD-4 |
| Limit | LM-53 | Torrance | 40-3303 | Order | 1 | 0 | 5 | 0 | 5 | Door cutout | PD-5. 120 VAC. Heat assumed |
|   | Subtotal conditioner and limit |   |   |   | 2 |   |   | 0.045 | 6 |   |   |
| Fixed | PLC CPU LX-30S, base and comms | - | - | Bought | 1 | 0.6 | 12 | 0.6 | 12 | R1 | E-201 fixed equipment table |
| Fixed | HMI, 12 in. | - | - | Bought | 1 | 1 | 18 | 1 | 18 | Door | E-201 fixed equipment table |
| Fixed | Managed Ethernet switch | - | - | Bought | 1 | 0.35 | 8 | 0.35 | 8 | R2 | E-201 fixed equipment table |
| Fixed | Relays, pilot lights, stack light | - | - | Bought | 1 | 0.55 | 13 | 0.55 | 13 | R2 / door | E-201 fixed equipment table |
| Fixed | Control transformer, burner package | - | - | Bought | 1 | 0 | 14 | 0 | 14 | Back panel | E-201 fixed equipment table |
| Fixed | Terminals, fuses, SPD | - | - | Bought | 1 | 0 | 4 | 0 | 4 | R2 / R4 | E-201 fixed equipment table |
|   | Subtotal fixed equipment |   |   |   | 6 |   |   | 2.5 | 69 |   |   |
| Field load | TM-30 | Aldine | 40-1306 | Order | 1 | 0.35 | 0 | 0.35 | 0 | Field | FIT-510. Heat is outside the panel |
| Field load | GD-CAT | Kestrel | 40-1502 | Order | 1 | 0.22 | 0 | 0.22 | 0 | Field | AE-520. Heat is outside the panel |
| Field load | GD-COX | Kestrel | 40-1512 | Order | 1 | 0.06 | 0 | 0.06 | 0 | Field | AE-340. Heat is outside the panel |
|   | Subtotal field devices on 24 V |   |   |   | 3 |   |   | 0.63 | 0 |   |   |
| DC power | PS-20 | Voltera | 40-4103 | Stock | 1 | 0 | 13.2255 | 0 | 13.2255 | R4 | DC-1. Heat from Panel temp sheet |
| DC power | UPS-10M | Voltera | 40-4112 | Order | 1 | 0.2083 | 5 | 0.2083 | 5 | R4 | DC-2. Amps = own heat / 24 V. Switch set to BL |
| DC power | BL-10 | Voltera | 40-4132 | Order | 1 | 0 | 0 | 0 | 0 | R4 | DC-3. Charging current is on DC and battery |

**Sheet: Order list**

| Order list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quantities count Selection and Rail R3 and PLC. No prices. No spares included. Cable = schedule length + 10 %, rounded up to 10 ft. |   |   |   |   |   |   |   |   |
| Supply | KAS P/N | Maker | Model | Description | Qty | Unit | For | Order note |
| To order |   |   |   |   |   |   |   |   |
| Order | 40-1122 | Hallmont | HP40-2S | Gauge transmitter, range 2 (URL 30 psi), 316L diaphragm | 1 | ea | PIT-301 | 0-10 psig, fault Low, HART |
| Order | 40-1125 | Hallmont | HP40-3G | Gauge transmitter, range 3 (URL 300 psi), gold-plated 316L diaphragm | 4 | ea | PIT-501, PIT-502, PIT-512, PIT-513 | Two at 0-250 psig, two at 0-100 psig. Fault per Selection. SIL 2 certificates for PIT-502 and PIT-513 |
| Order | 40-1306 | Aldine | TM-30 | Inline thermal mass flowmeter, 4-wire 24 VDC, Group B version | 1 | ea | FIT-510 | 3,000 scfh full scale, calibrated on hydrogen. State gas on the order |
| Order | 40-1402 | Sturgis | PX-12L | Inductive proximity sensor, NAMUR, M12, low temperature | 1 | ea | ZSC-505 | 6 ft silicone cable |
| Order | 40-1412 | Sturgis | LF-20 | Vibrating-fork level switch, NAMUR, extended approval | 1 | ea | LSH-325 | 3/4 NPT |
| Order | 40-1502 | Kestrel | GD-CAT | Catalytic bead combustible gas detector, 0-100% LEL | 1 | ea | AE-520 | Calibrated on hydrogen. SIL certificate |
| Order | 40-1512 | Kestrel | GD-COX | Electrochemical CO detector, 0-300 ppm, filtered four-electrode cell | 1 | ea | AE-340 | 0-300 ppm. SIL certificate |
| Order | 40-2132 | Pallister | IV-1H | Solenoid driver, 1 channel, high output | 2 | ea | R3 | Ask Pallister for supply range, 21 to 28 V |
| Order | 40-3106 | Lockhart | AI8-HI | Analog input, 8 ch, 4-20 mA, HART, isolated | 1 | ea | Slot 2 | Isolated inputs for AIT-330 |
| Order | 40-3121 | Lockhart | SAI8 | Safety analog input, 8 ch, 4-20 mA | 1 | ea | Slot 5 |   |
| Order | 40-3202 | Ferriter | SC-HZ | Electrometer-input signal conditioner, DIN rail, 4-20 mA out | 1 | ea | AE-312, R2 | Set 0-1,250 mV in, 4-20 mA out |
| Order | 40-3303 | Torrance | LM-53 | 1/4 DIN temperature limit, universal input | 1 | ea | TSHH-311, door | Type S, high limit, 2,025 F. Ask for power and ambient rating |
| Order | 40-4112 | Voltera | UPS-10M | DC UPS controller, 10 A, for BV or BL batteries | 1 | ea | R4 | Selector to BL |
| Order | 40-4132 | Voltera | BL-10 | Battery module, 25.6 V 10 Ah, LiFePO4 | 1 | ea | R4 | Ask for life at 45 to 56 C and end-of-life capacity |
| From Flint stock. Counts on hand were not in the library extract: check before allocating |   |   |   |   |   |   |   |   |
| Stock | 40-1101 | Norvane | 3150-1S | DP/gauge transmitter, range 1 (URL 25 inWC), 316L diaphragm | 2 | ea | PDIT-303, PIT-320 | One 0-25, one 0-20 inWC. Fault High |
| Stock | 40-1104 | Norvane | 3150-2S | DP/gauge transmitter, range 2 (URL 250 inWC), 316L diaphragm | 1 | ea | PIT-321 | 0-30 inWC. Fault High. SIL certificate |
| Stock | 40-1201 | Ferriter | RT-A3 | Pt100 Class A, 3-wire, 1/4 in. 316 sheath, connection head | 2 | ea | TE-322, TE-323 | State immersion length |
| Stock | 40-1210 | Ferriter | TTH-1 | Head-mount RTD/TC transmitter, 2-wire, HART | 1 | ea | TE-322 | Pt100 3-wire, 0-250 F, fault High |
| Stock | 40-1241 | Ferriter | TCS-S | Type S simplex, standard limits, 24 AWG, 99.7% alumina double bore and tube | 1 | ea | TE-311 | State hot length |
| Stock | 40-1243 | Ferriter | TCS-XD | Type S duplex, special limits, 24 AWG, two elements in one 99.7% alumina tube | 1 | ea | TE-310 | State hot length. Element B not wired |
| Stock | 40-1301 | Brightwater | CM-25 | Coriolis mass flowmeter, 1/4 in., 2-wire loop powered | 1 | ea | FIT-511 | Nitrogen, 0-6,000 scfh standard-volume output. Fault Low |
| Stock | 40-1401 | Sturgis | PX-12N | Inductive proximity sensor, NAMUR, M12 | 1 | ea | ZSC-506 |   |
| Stock | 40-1421 | Corvane | SV-8L | 3/2 NAMUR-mount pilot solenoid, intrinsically safe coil | 2 | ea | XV-504, XV-507 |   |
| Stock | 40-2101 | Pallister | IA-128S | Transmitter power-supply isolator, 1 channel, HART | 4 | ea | R3 |   |
| Stock | 40-2103 | Pallister | IA-125D | Transmitter power-supply isolator, 2 channels, HART | 3 | ea | R3 |   |
| Stock | 40-2111 | Pallister | IT-1 | RTD/TC temperature converter, 1 channel, 4-20 mA out | 1 | ea | R3 | Pt100 3-wire, 0-250 F, burnout 22 mA |
| Stock | 40-2121 | Pallister | ID-1 | NAMUR switch amplifier, 1 channel | 1 | ea | R3 |   |
| Stock | 40-2122 | Pallister | ID-2 | NAMUR switch amplifier, 2 channels | 1 | ea | R3 |   |
| Stock | 40-3105 | Lockhart | AI8-H | Analog input, 8 ch, 4-20 mA, HART | 1 | ea | Slot 1 |   |
| Stock | 40-3111 | Lockhart | TC4 | Thermocouple input, 4 ch | 1 | ea | Slot 3 |   |
| Stock | 40-3131 | Lockhart | DI16 | Discrete input, 16 ch, 24 VDC | 1 | ea | Slot 4 |   |
| Stock | 40-3132 | Lockhart | SDI8 | Safety discrete input, 8 ch, 24 VDC | 1 | ea | Slot 6 |   |
| Stock | 40-3134 | Lockhart | SDO4 | Safety discrete output, 4 ch, 24 VDC 2 A | 1 | ea | Slot 7 |   |
| Stock | 40-4103 | Voltera | PS-20 | Power supply, 120 VAC to 24 VDC, 20 A | 1 | ea | R4 |   |
| Stock | 40-5101 | Wabash Wire | C18-1P | 18 AWG, 1 pair, overall shield, blue jacket, PLTC/ITC | 1420 | ft | Field cable |   |
| Stock | 40-5102 | Wabash Wire | C18-1T | 18 AWG, 1 triad, overall shield, blue jacket, PLTC/ITC | 110 | ft | Field cable |   |
| Stock | 40-5103 | Wabash Wire | C16-2P | 16 AWG, 2 pair, individual and overall shield, gray jacket, PLTC/ITC | 680 | ft | Field cable |   |
| Stock | 40-5111 | Wabash Wire | CSX-20 | 20 AWG Type SX thermocouple extension pair, shielded | 250 | ft | Field cable |   |
| HOLD: order only if the second hydrogen run is approved |   |   |   |   |   |   |   |   |
| Order | 40-1306 | Aldine | TM-30 | Inline thermal mass flowmeter, Group B version | 1 | ea | FIT-510B (new tag) | 600 scfh full scale, calibrated on hydrogen. Plus 130 ft C16-2P. Changeover valve by mechanical |

**Sheet: IS calc**

| Intrinsic safety, entity calculation for each circuit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Control drawing 116-0410. Voc ≤ Vmax, Isc ≤ Imax, Po ≤ Pmax, Ci + Ccable ≤ Ca, Li + Lcable ≤ La. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lumped rule (UL 60079-25, control drawing note 3): where both Ci and Li of the instrument exceed 1 % of Ca and La, both are halved, and Ca is capped at 600 nF (A/B) or 1 µF (C, D). Cable capacitance is core to other core plus shield (note 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Area | Group | Apparatus | Module / ch | Interface | Voc, V | Vmax, V | Isc, mA | Imax, mA | Po, mW | Pmax, mW | V, I, P | Ci, nF | Li, mH | Ca table, nF |
| PIT-301 | A1 | D | HP40-2S | IS-04/1 | IA-125D | 25.2 | 30 | 93 | 300 | 586 | 1000 | OK | 22 | 0 | 2900 |
| PDIT-303 | A1 | D | 3150-1S | IS-01/1 | IA-128S | 28 | 30 | 93 | 200 | 651 | 1000 | OK | 10 | 0.1 | 2150 |
| PIT-320 | A2 | B | 3150-1S | IS-02/1 | IA-128S | 28 | 30 | 93 | 200 | 651 | 1000 | OK | 10 | 0.1 | 83 |
| PIT-321 | A2 | B | 3150-2S | IS-07/1 | IA-128S | 28 | 30 | 93 | 200 | 651 | 1000 | OK | 10 | 0.1 | 83 |
| TE-322 | A2 | B | TTH-1 | IS-04/2 | IA-125D | 25.2 | 30 | 93 | 120 | 586 | 800 | OK | 2.4 | 0 | 107 |
| TE-323 | A2 | B | RT-A3 | IS-09/1 | IT-1 | 6.5 | simple | 24 | simple | 39 | simple | OK | 0 | 0 | 22000 |
| LSH-325 | A2 | B | LF-20 | IS-06/1 | ID-1 | 10.5 | 16 | 13 | 52 | 34 | 170 | OK | 30 | 0.2 | 2410 |
| PIT-501 | A3 | B | HP40-3G | IS-05/1 | IA-125D | 25.2 | 30 | 93 | 300 | 586 | 1000 | OK | 22 | 0 | 107 |
| PIT-502 | A3 | B | HP40-3G | IS-08/1 | IA-125D | 25.2 | 30 | 93 | 300 | 586 | 1000 | OK | 22 | 0 | 107 |
| XV-504 | A3 | B | SV-8L | IS-11/1 | IV-1H | 28 | 28 | 120 | 125 | 840 | 900 | OK | 0 | 0 | 83 |
| ZSC-505 | A3 | B | PX-12L | IS-10/1 | ID-2 | 10.5 | 16 | 13 | 52 | 34 | 169 | OK | 90 | 0.1 | 2410 |
| FIT-511 | A4 | B | CM-25 | IS-03/1 | IA-128S | 28 | 30 | 93 | 300 | 651 | 1000 | OK | 5 | 0 | 83 |
| PIT-512 | A4 | B | HP40-3G | IS-05/2 | IA-125D | 25.2 | 30 | 93 | 300 | 586 | 1000 | OK | 22 | 0 | 107 |
| PIT-513 | A4 | B | HP40-3G | IS-08/2 | IA-125D | 25.2 | 30 | 93 | 300 | 586 | 1000 | OK | 22 | 0 | 107 |
| ZSC-506 | A4 | B | PX-12N | IS-10/2 | ID-2 | 10.5 | 16 | 13 | 52 | 34 | 169 | OK | 90 | 0.1 | 2410 |
| XV-507 | A4 | B | SV-8L | IS-12/1 | IV-1H | 28 | 28 | 120 | 125 | 840 | 900 | OK | 0 | 0 | 83 |
| TE-323 and the TE-322 element are passive RTDs, treated as simple apparatus (NEC 504.4). Multi-pair pad cable: each pair has its own foil shield and passed 500 V to every other core and shield, so each pair is a separate IS circuit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tested and turned down: the standard 3150 on the pad cable |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Area | Group | Apparatus | Module / ch | Interface | Voc, V | Vmax, V | Isc, mA | Imax, mA | Po, mW | Pmax, mW | V, I, P | Ci, nF | Li, mH | Ca table, nF |
| PIT-501 | A3 | B | 3150-3G | - | IA-128S | 28 | 30 | 93 | 200 | 651 | 1000 | OK | 10 | 0.1 | 83 |
| PIT-501 | A3 | B | 3150-3G | - | IA-125S | 25.2 | 30 | 93 | 200 | 586 | 1000 | OK | 10 | 0.1 | 107 |
| PIT-501 | A3 | B | 3150-3G | - | IA-125D | 25.2 | 30 | 93 | 200 | 586 | 1000 | OK | 10 | 0.1 | 107 |
| On the scaled 690 ft the IA-125 pairing would have appeared to pass. On the measured 760 ft it does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What Josiah needs to see on the LCR meter: highest existing-cable values each pad circuit can take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag |   |   | Apparatus |   | Interface | Limit, pF/ft | Used, pF/ft | Limit, µH/ft | Used, µH/ft |   |   |   |   |   |   |
| PIT-501 |   |   | HP40-3G |   | IA-125D | 109.79 | 60 | 5.388 | 0.2 |   |   |   |   |   |   |
| PIT-502 |   |   | HP40-3G |   | IA-125D | 109.79 | 60 | 5.388 | 0.2 |   |   |   |   |   |   |
| XV-504 |   |   | SV-8L |   | IV-1H | 107.158 | 60 | 3.1512 | 0.2 |   |   |   |   |   |   |
| ZSC-505 |   |   | PX-12L |   | ID-2 | 3050.58 | 60 | 276.178 | 0.2 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loop voltage**

| Loop voltage, solenoid current and 24 V field supply |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loops are checked at the highest current the transmitter can draw: 20.8 mA with fault set Low, 22.5 mA with fault set High. Copper at the hottest site temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Two-wire transmitters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Apparatus | Module | V0, V | Ri, ohm | Fault set | Current, mA | Cable ohm at 20 C | Cable temp., C | Cable ohm hot | Volts at transmitter | Volts needed | Margin, V | Result |   |
| PIT-301 | HP40-2S | IA-125D | 21 | 340 | Low | 20.8 | 0.91 | 45 | 0.9994 | 13.9072 | 12 | 1.9072 | OK |   |
| PDIT-303 | 3150-1S | IA-128S | 24 | 335 | High | 22.5 | 0.91 | 45 | 0.9994 | 16.44 | 14.5 | 1.94 | OK |   |
| PIT-320 | 3150-1S | IA-128S | 24 | 335 | High | 22.5 | 1.235 | 45 | 1.3563 | 16.432 | 14.5 | 1.932 | OK |   |
| PIT-321 | 3150-2S | IA-128S | 24 | 335 | High | 22.5 | 1.235 | 45 | 1.3563 | 16.432 | 14.5 | 1.932 | OK |   |
| TE-322 | TTH-1 | IA-125D | 21 | 340 | High | 22.5 | 1.235 | 45 | 1.3563 | 13.3195 | 11.5 | 1.8195 | OK |   |
| PIT-501 | HP40-3G | IA-125D | 21 | 340 | Low | 20.8 | 10.27 | 50 | 11.4808 | 13.6892 | 12 | 1.6892 | OK |   |
| PIT-502 | HP40-3G | IA-125D | 21 | 340 | High | 22.5 | 10.27 | 50 | 11.4808 | 13.0917 | 12 | 1.0917 | OK |   |
| FIT-511 | CM-25 | IA-128S | 24 | 335 | Low | 20.8 | 1.69 | 45 | 1.856 | 16.9934 | 15.5 | 1.4934 | OK |   |
| PIT-512 | HP40-3G | IA-125D | 21 | 340 | Low | 20.8 | 1.69 | 45 | 1.856 | 13.8894 | 12 | 1.8894 | OK |   |
| PIT-513 | HP40-3G | IA-125D | 21 | 340 | Low | 20.8 | 1.69 | 45 | 1.856 | 13.8894 | 12 | 1.8894 | OK |   |
| Turned down on voltage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Apparatus | Module | V0, V | Ri, ohm | Fault set | Current, mA | Cable ohm at 20 C | Cable temp., C | Cable ohm hot | Volts at transmitter | Volts needed | Margin, V | Result |   |
| PIT-301 | 3150-3S | IA-125D | 21 | 340 | Low | 20.8 | 0.91 | 45 | 0.9994 | 13.9072 | 14.5 | -0.5928 | NOT OK |   |
| PDIT-303 | 3150-1S | IA-125S | 22 | 340 | High | 22.5 | 0.91 | 45 | 0.9994 | 14.3275 | 14.5 | -0.1725 | NOT OK |   |
| PIT-320 | 3150-1S | IA-125S | 22 | 340 | High | 22.5 | 1.235 | 45 | 1.3563 | 14.3195 | 14.5 | -0.1805 | NOT OK |   |
| FIT-511 | CM-25 | IA-125S | 22 | 340 | Low | 20.8 | 1.69 | 45 | 1.856 | 14.8894 | 15.5 | -0.6106 | NOT OK |   |
| IA-125S is shown as a single-channel alternative. IA-125D is lower again. Isolator outputs see 250 ohm in the PLC against 500 ohm allowed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solenoid pilots: every coil and driver in the library, coil and cable hot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Coil | Driver | Coil ohm at 20 C | Rise, K | Coil temp., C | Coil ohm hot | Cable ohm hot | V0, V | Ri, ohm | Current, mA | Needed, mA | Entity V, I, P | Cold rating | Result |
| XV-504 | SV-8L | IV-1 | 295 | 20 | 70 | 352.967 | 11.4808 | 21.5 | 290 | 32.8521 | 35 | OK | OK | NOT OK |
| XV-504 | SV-8L | IV-1H | 295 | 20 | 70 | 352.967 | 11.4808 | 23.8 | 235 | 39.7032 | 35 | OK | OK | OK |
| XV-504 | SV-8L | IV-2D | 295 | 20 | 70 | 352.967 | 11.4808 | 21 | 340 | 29.8106 | 35 | OK | OK | NOT OK |
| XV-504 | SV-8S | IV-1 | 340 | 18 | 68 | 404.138 | 11.4808 | 21.5 | 290 | 30.4697 | 30 | NOT OK | NOT OK | NOT OK |
| XV-504 | SV-8S | IV-1H | 340 | 18 | 68 | 404.138 | 11.4808 | 23.8 | 235 | 36.5806 | 30 | NOT OK | NOT OK | NOT OK |
| XV-504 | SV-8S | IV-2D | 340 | 18 | 68 | 404.138 | 11.4808 | 21 | 340 | 27.7918 | 30 | OK | NOT OK | NOT OK |
| XV-507 | SV-8L | IV-1 | 295 | 20 | 65 | 347.171 | 1.856 | 21.5 | 290 | 33.6449 | 35 | OK | OK | NOT OK |
| XV-507 | SV-8L | IV-1H | 295 | 20 | 65 | 347.171 | 1.856 | 23.8 | 235 | 40.7516 | 35 | OK | OK | OK |
| XV-507 | SV-8L | IV-2D | 295 | 20 | 65 | 347.171 | 1.856 | 21 | 340 | 30.4778 | 35 | OK | OK | NOT OK |
| XV-507 | SV-8S | IV-1 | 340 | 18 | 63 | 397.457 | 1.856 | 21.5 | 290 | 31.1905 | 30 | NOT OK | OK | NOT OK |
| XV-507 | SV-8S | IV-1H | 340 | 18 | 63 | 397.457 | 1.856 | 23.8 | 235 | 37.5209 | 30 | NOT OK | OK | NOT OK |
| XV-507 | SV-8S | IV-2D | 340 | 18 | 63 | 397.457 | 1.856 | 21 | 340 | 28.4048 | 30 | OK | OK | NOT OK |
| Shaded = selected. Both valves come out to the same pair, the only one in the library that passes. V0 is taken as regulated down to the 21 V end of battery. Pallister gives no supply range for the IV, IT and ID modules, so get that confirmed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Devices fed 24 V from the panel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Load, A | Cable ohm hot | Drop, V | At device, lowest bus | Device minimum | At device, highest bus | Device maximum | Result low | Result high |   |   |   |   |
| FIT-510 | TM-30 | 0.35 | 1.1707 | 0.4098 | 20.5902 | 20.4 | 27.5902 | 27.6 | OK | OK |   |   |   |   |
| AE-520 | GD-CAT | 0.22 | 1.1707 | 0.2576 | 20.7424 | 18 | 27.7424 | 30 | OK | OK |   |   |   |   |
| AE-340 | GD-COX | 0.06 | 1.0807 | 0.0648 | 20.9352 | 18 | 27.9352 | 30 | OK | OK |   |   |   |   |
| FIT-510 sits within 0.2 V of both ends of its 24 V ±15 % supply window as the battery runs from full to empty. Keep the 16 AWG cable. With the cable cold and the battery full it can be a few hundredths of a volt over for the first minutes: ask Aldine to accept 27.7 V. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Error**

| Measurement error |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MR-40-9100 sec. 4.1. Root sum of squares of sensor or transmitter, interface and PLC input. Two-term limits are added first. Extension wire and process effects left out, as the spec says. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pressure and DP, % of span |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Instrument | Span | Unit | URL | URL unit | URL / span | Instrument | Interface | PLC input | Combined | Limit | Used | Result |
| PIT-301 | HP40-2S | 10 | psi | 30 | psi | 3 | 0.2 | 0.1 | 0.05 | 0.2291 | 0.5 | 0.4583 | OK |
| PDIT-303 | 3150-1S | 25 | inWC | 25 | inWC | 1 | 0.04 | 0.05 | 0.05 | 0.0812 | 0.15 | 0.5416 | OK |
| PIT-320 | 3150-1S | 20 | inWC | 25 | inWC | 1.25 | 0.0437 | 0.05 | 0.05 | 0.0832 | 0.15 | 0.5543 | OK |
| PIT-321 | 3150-2S | 30 | inWC | 250 | inWC | 8.3333 | 0.15 | 0.05 | 0.1 | 0.1871 | 1 | 0.1871 | OK |
| PIT-501 | HP40-3G | 250 | psi | 300 | psi | 1.2 | 0.11 | 0.1 | 0.05 | 0.1568 | 0.5 | 0.3137 | OK |
| PIT-502 | HP40-3G | 250 | psi | 300 | psi | 1.2 | 0.11 | 0.1 | 0.1 | 0.1792 | 0.5 | 0.3583 | OK |
| PIT-512 | HP40-3G | 100 | psi | 300 | psi | 3 | 0.2 | 0.1 | 0.05 | 0.2291 | 0.5 | 0.4583 | OK |
| PIT-513 | HP40-3G | 100 | psi | 300 | psi | 3 | 0.2 | 0.1 | 0.1 | 0.2449 | 0.5 | 0.4899 | OK |
| The transmitter error statements run from -20 to 60 C. The pad reaches -30 C. Neither maker gives a figure there; PIT-501 and PIT-502 use about a third of their limit, so there is room. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Resistance thermometers, F |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Element | Transmitter | Check, F | Check, C | Span, F | Element, F | Head trans. or converter, F | Isolator, F | PLC input, F | Combined, F | Limit, F | Used | Result |
| TE-322 | RT-A3 | TTH-1 | 120 | 48.8889 | 250 | 0.446 | 0.45 | 0.25 | 0.125 | 0.6925 | 2 | 0.3462 | OK |
| TE-323 | RT-A3 | IT-1 | 180 | 82.2222 | 250 | 0.566 | 0.72 | 0 | 0.25 | 0.9493 | 2 | 0.4747 | OK |
| Thermocouples, F, with the types turned down |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Element | Read by | Check, F | Check, C | E230, C | E230, % | Element, F | Reader, F |   | Combined, F | Limit, F | Used | Result |
| TE-310 | TCS-XD | TC4 | 1950 | 1065.56 | 0.6 | 0.1 | 1.918 | 2.2 | - | 2.9187 | 4.5 | 0.6486 | OK |
| TE-310 | TCK-X | TC4 | 1950 | 1065.56 | 1.1 | 0.4 | 7.672 | 2.5 | - | 8.0691 | 4.5 | 1.7931 | NOT MET |
| TE-310 | TCN-X | TC4 | 1950 | 1065.56 | 1.1 | 0.4 | 7.672 | 2.5 | - | 8.0691 | 4.5 | 1.7931 | NOT MET |
| TE-310 | TCS-S | TC4 | 1950 | 1065.56 | 1.5 | 0.25 | 4.795 | 2.2 | - | 5.2756 | 4.5 | 1.1724 | NOT MET |
| TE-311 | TCS-S | LM-53 | 2025 | 1107.22 | 1.5 | 0.25 | 4.9825 | 4 | - | 6.3895 | 10 | 0.6389 | OK |
| TE-311 | TCK-S | LM-53 | 2025 | 1107.22 | 2.2 | 0.75 | 14.9475 | 4 | - | 15.4735 | 10 | 1.5473 | NOT MET |
| TE-311 | TCK-X | LM-53 | 2025 | 1107.22 | 1.1 | 0.4 | 7.972 | 4 | - | 8.9192 | 10 | 0.8919 | OK |
| First line for each tag is the selection. TCK-X passes on paper at TE-311 when new, but the library holds it to 1,900 F and the limit has to stay right for years at 1,950 F. TCS-S is in stock and passes with more room. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow, % of reading |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Meter | Flow, scfh | Output span, scfh | lb/scf | lb/h | Meter | Interface | PLC input |   | Combined | Limit | Used | Result |
| FIT-510 | TM-30 | 150 | 3000 | 0.0052 | 0.782 | 2.75 | 0 | 1 | - | 2.9262 | 2 | 1.4631 | NOT MET |
| FIT-510 | TM-30 | 200 | 3000 | 0.0052 | 1.0427 | 2.25 | 0 | 0.75 | - | 2.3717 | 2 | 1.1859 | NOT MET |
| FIT-510 | TM-30 | 300 | 3000 | 0.0052 | 1.5641 | 1.75 | 0 | 0.5 | - | 1.82 | 2 | 0.91 | OK |
| FIT-510 | TM-30 | 3000 | 3000 | 0.0052 | 15.6408 | 0.85 | 0 | 0.05 | - | 0.8515 | 2 | 0.4257 | OK |
| FIT-511 | CM-25 | 600 | 6000 | 0.0724 | 43.4669 | 0.7761 | 0.5 | 0.5 | - | 1.0499 | 2 | 0.5249 | OK |
| FIT-511 | CM-25 | 6000 | 6000 | 0.0724 | 434.669 | 0.5276 | 0.05 | 0.05 | - | 0.5323 | 2 | 0.2662 | OK |
| FIT-511 | CM-25 | 260 | 6000 | 0.0724 | 18.8356 | 1.1371 | 1.1538 | 1.1538 | - | 1.9889 | 2 | 0.9944 | OK |
| Option: FIT-510B | TM-30 | 150 | 600 | 0.0052 | 0.782 | 1.15 | 0 | 0.2 | - | 1.1673 | 2 | 0.5836 | OK |
| Option: FIT-510B | TM-30 | 600 | 600 | 0.0052 | 3.1282 | 0.85 | 0 | 0.05 | - | 0.8515 | 2 | 0.4257 | OK |
| Turned down | CM-25 | 300 | 3000 | 0.0052 | 1.5641 | 8.1722 | 0.5 | 0.5 | - | 8.2028 | 2 | 4.1014 | NOT MET |
| Turned down | CM-25 | 150 | 3000 | 0.0052 | 0.782 | 15.8445 | 1 | 1 | - | 15.9075 | 2 | 7.9537 | NOT MET |
| Turned down | TM-30 | 150 | 1500 | 0.0052 | 0.782 | 1.75 | 0 | 0.5 | - | 1.82 | 2 | 0.91 | OK |
| Lowest flow at which FIT-510 holds 2 % |   |   |   | 257.839 | scfh |   |   |   |   |   |   |   |   |
| From (a + b x FS/q)² + (p x FS/q)² = limit², solved for q. a, b = TM-30 terms, p = PLC input % span, FS = 3,000 scfh. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FIT-510B is a second TM-30, 600 scfh full scale, in a parallel run. It covers the low end and the two meters overlap from the figure above to 600 scfh. A 1,500 scfh unit also passes at 150, but with little room (last line). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen at 150 scfh hydrogen |   |   |   | 600 | scfh min. |   |   |   |   |   |   |   |   |
| Richest blend possible at that low fire |   |   |   | 0.2 | H2 |   |   |   |   |   |   |   |   |
| Beatriz asks for 10 to 50 % hydrogen, 150 scfh hydrogen minimum and 600 scfh nitrogen minimum. All three cannot hold together at low fire. 50 % at 150 hydrogen means 150 scfh nitrogen. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas detectors and oxygen probe |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Check | Span | Unit |   | Device | Interface | PLC input | Source loading | Combined | Limit | Used | Result |
| AE-520 | GD-CAT | 40 | 100 | % LEL |   | 3 | 0 | 0.1 | 0 | 3.0017 | 5 | 0.6003 | OK |
| AE-340 | GD-COX | 35 | 300 | ppm |   | 3 | 0 | 0.3 | 0 | 3.015 | 3.5 | 0.8614 | OK |
| AE-312 | SC-HZ | 1120 | 1250 | mV |   | 0 | 0.678 | 0.625 | 0.053 | 0.9221 | 2 | 0.4611 | OK |
| AE-312 source loading: probe at 25 kohm into 1,000 Mohm, plus 1 nA bias through 25 kohm. It is included in the interface figure. The probe itself is by the process group. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AE-312: the inputs turned down, probe at 25 kohm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option |   | Input, Mohm | Current, nA | Loading, mV | Current error, mV | Total, mV |   |   |   |   |   |   |   |
| SC-MV |   | 1 | 50 | 27.3171 | 1.25 | 28.5671 |   |   |   |   |   |   |   |
| TC4-X direct |   | 10 | 400 | 2.793 | 10 | 12.793 |   |   |   |   |   |   |   |
| UV4 direct |   | 1 | 0 | 27.3171 | 0 | 27.3171 |   |   |   |   |   |   |   |
| Each is over the ±2.0 mV limit on loading and test current alone, before its own error is counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AE-340: what an RX leak does to the CO reading |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Panel temp**

| Temperature inside LCP-1 |   |   |   |   |
|---|---|---|---|---|
| MR-40-9100 sec. 7.2. Sealed, wall mounted. Worst case: 113 F in the bay, all loads on, battery charging. |   |   |   |   |
| Line | Quantity | Value | Unit | How it is worked |
| 1 | Fixed equipment | 69 | W | E-201 table, through Panel items |
| 2 | PLC I/O modules | 21 | W | Panel items |
| 3 | IS interfaces | 19.4 | W | Panel items |
| 4 | Conditioner and limit | 6 | W | Panel items. Includes 5 W assumed for LM-53 |
| 5 | Power supply loss | 13.2255 | W | Load with battery charging x 24 V x (1/efficiency - 1) |
| 6 | UPS | 5 | W | DC-2 own heat |
| 7 | Heat in panel | 133.625 | W | Lines 1 to 6. Field device loads are outside |
| 8 | Cooling surface | 2.16 | m² | Front, two sides, top and bottom. Back is on the wall, not counted |
| 9 | Temperature rise | 11.2479 | K | Line 7 / (5.5 x line 8) |
| 10 | Panel internal temperature | 56.2479 | C | 45 C + line 9 |
| 11 | Same | 133.246 | F |   |
| 12 | Cross-check, IEC TR 60890 effective area | 2.328 | m² | Wall-mounted single enclosure |
| 13 | Internal temperature on that area | 55.4362 | C | Lower. Line 10 is used |
| 14 | Headroom to 60 C | 3.7521 | K | PLC I/O, IS modules with gap, UPS and BL battery all stop at 60 C |
| 15 | Heat that would bring it to 60 C | 178.2 | W |   |
| Components against panel temperature |   |   |   |   |
|   | Component | Limit, C | Result | Source |
|   | PLC I/O modules, all types | 60 | OK | PD-1 |
|   | IS modules, side by side | 50 | over, so gap used | IS-4. Sets the 10 mm gap on R3 |
|   | IS modules, 10 mm gap | 60 | OK | IS-4 |
|   | SC-HZ conditioner (error stated to 60 C) | 60 | OK | PD-4 |
|   | UPS-10M | 60 | OK | DC-2 |
|   | BL-10 battery, charging | 60 | OK | DC-3 |
|   | BV batteries (for comparison) | 40 | over, so not used | DC-3 |
|   | PS-20, derated above 50 C | 70 | OK | DC-1 |
|   | LM-53 limit | not stated | to confirm | PD-5. Confirm with Torrance |
|   | CPU, HMI, switch, transformer | not in folder | to confirm | Already bought. Confirm 60 C rating |
| This is an average for the air in the box. The top, where the PLC sits on R1, will run hotter than the battery on R4. If the margin is wanted back, the 14 W burner transformer is the first thing to move outside. |   |   |   |   |

**Sheet: DC and battery**

| 24 VDC load, supply and battery |   |   |   |   |   |
|---|---|---|---|---|---|
| MR-40-9100 sec. 7.3 and 7.4. Second column adds the two things most likely to come: the low-range hydrogen meter and a DO8 in slot 8. |   |   |   |   |   |
| Line | Quantity | As selected | With both options | Unit | How it is worked |
| Load |   |   |   |   |   |
| 1 | Fixed equipment | 2.5 | 2.5 | A | Panel items, subtotal fixed equipment |
| 2 | PLC I/O modules | 0.87 | 0.96 | A | Panel items, subtotal PLC I/O |
| 3 | IS interfaces | 0.88 | 0.88 | A | Panel items, subtotal IS interfaces |
| 4 | Conditioner (limit is 120 VAC) | 0.045 | 0.045 | A | Panel items, subtotal conditioner and limit |
| 5 | Field devices: FIT-510, AE-520, AE-340 | 0.63 | 0.98 | A | Panel items, subtotal field devices on 24 V |
| 6 | Load on battery | 4.925 | 5.365 | A | Lines 1 to 5 |
| 7 | UPS own consumption | 0.2083 | 0.2083 | A | Own heat 5 W / 24 V |
| 8 | Battery charging current | 3.5 | 3.5 | A | DC-2: fixed 3.5 A with BL modules |
| 9 | Load on supply, battery charging | 8.6333 | 9.0733 | A | Lines 6 to 8 |
| Supply |   |   |   |   |   |
| 10 | Panel internal temperature | 56.2479 | 56.2479 | C | Panel temp sheet |
| 11 | Derating factor | 0.8438 | 0.8438 |   | DC-1 curve: 2.5 % per K above 50 C |
| 12 | Rating at panel temperature | 16.876 | 16.876 | A | Rated x line 11 |
| 13 | Loading | 0.5116 | 0.5376 |   | Line 9 / line 12 |
| 14 | Supply check | OK | OK |   | Limit 80 %, sec. 7.3 |
| 15 | Same load on PS-10 | 1.0231 | 1.0753 |   | Why the standard 10 A supply is not enough |
| 16 | UPS output check | OK | OK |   | Load on battery against 10 A UPS output |
| Battery |   |   |   |   |   |
| 17 | Lowest UPS output voltage | 21 | 21 | V | DC-2. End of discharge |
| 18 | Discharge current at the battery | 5.8631 | 6.3869 | A | Loads taken as constant power. Lowest voltage held for the full hour, which is the safe side |
| 19 | 60 min current, new battery | 9.5 | 9.5 | A | DC-3 |
| 20 | 60 min current after five years | 7.6 | 7.6 | A | Line 19 x 80 % |
| 21 | Battery check at 60 min | OK | OK |   | Limit 60 min, sec. 7.4 |
| 22 | Battery can fade to | 0.6172 | 0.6723 | of new | Capacity left at which it still carries 60 min |
| 23 | Run time at end of interval | 81.0109 | 74.6745 | min | Straight line between the 60 and 90 min columns of DC-3, aged |
| 24 | Battery temperature limit | 60 | 60 | C | DC-3, charging |
| 25 | Temperature check | OK | OK |   | Panel temperature against line 24 |
| 26 | Average battery temperature that still gives five years | 37.6303 | 37.6303 | C | 12 years at 25 C, halved for each 10 K. Rule of thumb |
| 27 | Same, as average Bay 3 temperature | 79.4883 | 79.4883 | F | Line 26 less panel rise. Above this yearly average, five years is not assured |
| Why the other batteries do not do it |   |   |   |   |   |
|   | Battery | Max ambient, C | 60 min aged, A | Needed, A | Result |
|   | BV-7 | 40 | 3.68 | 6.0061 | NOT OK: panel too hot, too small after aging |
|   | BV-12 | 40 | 6.08 | 6.0061 | NOT OK: panel too hot |
|   | BL-6 | 60 | 4.56 | 5.8631 | NOT OK: too small after aging |
|   | BL-10 | 60 | 7.6 | 5.8631 | OK |
| End-of-life factor and life against temperature are not on DC-3. Voltera should confirm both in writing before the five-year interval is promised. |   |   |   |   |   |

**Sheet: Safety and site**

| Safety loops, gas groups and site fit |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| MR-40-9100 sec. 3.1, 3.5, 4.4, 4.5 and 5. SIL wording is as printed on the data sheets. |   |   |   |   |   |   |   |   |   |
| Gas group from stream composition |   |   |   |   |   |   |   |   |   |
| Stream | H2, % max. | Group | Basis |   |   |   |   |   |   |
| NG | 0 | D | Methane, Group D |   |   |   |   |   |   |
| RX | 40.2 | B | Over 30 % hydrogen by volume is Group B (NFPA 497) |   |   |   |   |   |   |
| H2 | 99.995 | B | Hydrogen, Group B |   |   |   |   |   |   |
| BL | 50 | B | 10 to 50 % hydrogen. Worst case governs |   |   |   |   |   |   |
| N2 | 0 | B (area) | Inert, but FIT-511 stands in A4 with H2 and BL, so area group applies |   |   |   |   |   |   |
| Safety loops, sec. 5 |   |   |   |   |   |   |   |   |   |
| Tag | Device | Device SIL | Interface | Interface SIL | PLC module | PLC SIL | Interface shares with control? | PLC module shares with control? | Trips on lost signal by |
| TE-311 | TCS-S | passive element | LM-53 | limit, FM 3545 | SDI8 | SIL 2 | OK, no | OK, no | Open thermocouple opens LM-53 output |
| PIT-321 | 3150-2S | SIL 2 | IA-128S | SIL 2 | SAI8 | SIL 2 | OK, no | OK, no | High fault over trip |
| TE-323 | RT-A3 | passive element | IT-1 | SIL 2 | SAI8 | SIL 2 | OK, no | OK, no | Burnout upscale over trip |
| AE-340 | GD-COX | SIL 2 | - | - | SAI8 | SIL 2 | OK, none | OK, no | PLC trips below 3.6 mA |
| PIT-502 | HP40-3G | SIL 2 | IA-125D | SIL 2 | SAI8 | SIL 2 | OK, no | OK, no | High fault over trip |
| XV-504 | SV-8L | SIL 3 | IV-1H | SIL 3 | SDO4 | SIL 2 | OK, no | OK, no | Spring closes pilot |
| ZSC-505 | PX-12L | SIL 2 | ID-2 | SIL 2 | SDI8 | SIL 2 | OK, no | OK, no | ID-2 line fault opens contact |
| PIT-513 | HP40-3G | SIL 2 | IA-125D | SIL 2 | SAI8 | SIL 2 | OK, no | OK, no | Low fault under trip |
| ZSC-506 | PX-12N | SIL 2 | ID-2 | SIL 2 | SDI8 | SIL 2 | OK, no | OK, no | ID-2 line fault opens contact |
| XV-507 | SV-8L | SIL 3 | IV-1H | SIL 3 | SDO4 | SIL 2 | OK, no | OK, no | Spring closes pilot |
| AE-520 | GD-CAT | SIL 2 | - | - | SAI8 | SIL 2 | OK, none | OK, no | PLC trips below 3.6 mA |
| TE-311 trips the burner through the LM-53 and the hard-wired safety string, outside the PLC. The PLC contact is a repeat. NFPA 86 wants a listed excess-temperature limit with manual reset: LM-53 is FM Class 3545. |   |   |   |   |   |   |   |   |   |
| Site and approval fit |   |   |   |   |   |   |   |   |   |
| Tag | Device | Area | Group | Groups on listing | Listing | Site min / max, C | Rated min / max, C | Result | Wetted or sensing |
| PIT-301 | HP40-2S | A1 | D | ABCD | cULus IS Div 1 | 10 / 45 | -40 / 85 | OK | 316L |
| PDIT-303 | 3150-1S | A1 | D | ABCD | cFMus IS Div 1 | 10 / 45 | -40 / 85 | OK | 316L |
| TE-310 | TCS-XD | Generator | - | none | n/a | 10 / 45 | not stated | OK, see note | Type S duplex, alumina tube |
| TE-311 | TCS-S | Generator | - | none | n/a | 10 / 45 | not stated | OK, see note | Type S, alumina tube |
| PIT-320 | 3150-1S | A2 | B | ABCD | cFMus IS Div 1 | 10 / 45 | -40 / 85 | OK | 316L |
| PIT-321 | 3150-2S | A2 | B | ABCD | cFMus IS Div 1 | 10 / 45 | -40 / 85 | OK | 316L |
| TE-322 | RT-A3 | A2 | B | simple | Passive element, no listing on sheet | 10 / 45 | not stated | OK, see note | 316 sheath |
| TE-323 | RT-A3 | A2 | B | simple | Passive element, no listing on sheet | 10 / 45 | not stated | OK, see note | 316 sheath |
| LSH-325 | LF-20 | A2 | B | ABCD | cULus IS Div 1 | 10 / 45 | not stated | OK, see note | 316L |
| AE-340 | GD-COX | Aisle | - | BCD | cULus XP Div 1 | 10 / 45 | -40 / 60 | OK | &lt;3 ppm per 100 ppm H2 |
| PIT-501 | HP40-3G | A3 | B | ABCD | cULus IS Div 1 | -30 / 50 | -40 / 85 | OK | Gold on 316L |
| PIT-502 | HP40-3G | A3 | B | ABCD | cULus IS Div 1 | -30 / 50 | -40 / 85 | OK | Gold on 316L |
| XV-504 | SV-8L | A3 | B | ABCD | cULus IS Div 1 | -30 / 50 | -40 / 60 | OK | n/a |
| ZSC-505 | PX-12L | A3 | B | ABCD | cFMus IS Div 1 | -30 / 50 | -40 / 70 | OK | n/a |
| FIT-510 | TM-30 | A4 | B | BCD | cULus Div 2, not IS | 10 / 45 | -20 / 60 | OK | not stated |
| FIT-511 | CM-25 | A4 | B | ABCD | cULus IS Div 1 | 10 / 45 | -40 / 60 | OK | 316L |
| PIT-512 | HP40-3G | A4 | B | ABCD | cULus IS Div 1 | 10 / 45 | -40 / 85 | OK | Gold on 316L |
| PIT-513 | HP40-3G | A4 | B | ABCD | cULus IS Div 1 | 10 / 45 | -40 / 85 | OK | Gold on 316L |
| ZSC-506 | PX-12N | A4 | B | ABCD | cFMus IS Div 1 | 10 / 45 | -25 / 70 | OK | n/a |
| XV-507 | SV-8L | A4 | B | ABCD | cULus IS Div 1 | 10 / 45 | -40 / 60 | OK | n/a |
| AE-520 | GD-CAT | A4 | B | BCD | cULus XP Div 1 | 10 / 45 | -40 / 60 | OK | Responds to hydrogen |
| Not stated: the sheets give no head ambient for RT-A3, LF-20 or the thermocouples. All are indoors at 50 to 113 F. RT-A3 carries no listing and is taken as simple apparatus. |   |   |   |   |   |   |   |   |   |
| Hydrogen: 316L lets hydrogen through to the fill oil over time. Gold-plated diaphragms at the pad (200 psig) and on the blend header (up to 27 psia hydrogen). RX (6 psia hydrogen, 95 F) stays on 316L, the EG-series standard. |   |   |   |   |   |   |   |   |   |

**Sheet: Departures**

| Departures, exceptions and open points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| MR-40-9100 sec. 1.3 and 8.3. Owner copy. Figures such as error, temperature and capacity are live. |   |   |   |   |   |   |
| No. | Spec | Requirement | What is supplied | Reason | What we propose | Needs |
| Departures |   |   |   |   |   |   |
| D1 | 4.1 and B. Ward 08/07/2026 | FIT-510 hydrogen flow within ±2.0 % of reading, 150 to 3,000 scfh | ±2.9 % at 150 scfh. ±2.0 % is held from 258 to 3,000 scfh. | One meter in one run cannot cover 20:1 at this accuracy. The thermal meter has a fixed error of 3 scfh plus 0.75 % of reading. | Add a second 1/2 in. run in parallel with a 600 scfh meter of the same type. Error at 150 scfh becomes ±1.2 %. Needs a changeover between runs. | Owner decision before piping starts 08/24/2026 |
| Exceptions used |   |   |   |   |   |   |
| E1 | 3.3(b) | Intrinsically safe instruments in Class I areas | FIT-510, Aldine TM-30: listed Class I, Div 2, Groups B, C, D. Not intrinsically safe. | No approved IS meter in the library measures this hydrogen flow. The IS Coriolis and variable-area meters miss the accuracy by a wide margin. | Accept under 3.3(b). Same applies to a second meter. | Owner to note |
| E2 | 3.3(a) | Intrinsically safe instruments in Class I areas | AE-520, Kestrel GD-CAT: explosion-proof, Class I, Div 1, Groups B, C, D. | Allowed for fixed gas detectors. Infrared type does not see hydrogen. | Accept. Calibration every 90 days with hydrogen, and it needs air to work. | Owner to note |
| Clarifications and open points |   |   |   |   |   |   |
| C1 | 3.6 | Existing pad cable shown to be suitable | Passes with default cable values. Highest load is 65% of the capacitance allowed. | Make unknown, print gone. ISA-RP12.06.01 values used: 60 pF/ft, 0.20 µH/ft. Length 760 ft measured, not 690. | Measure capacitance and inductance before start-up. Reject above 107 pF/ft. | Site visit after 09/14/2026 |
| C2 | 3.2, NEC 504.30 | IS circuits kept apart from other circuits | Not shown yet. Two other owner cables share the pad conduit. | IS cable may not share a raceway with non-IS circuits unless one of them is metal-clad or otherwise separated as NEC 504.30 allows. | Owner to say what the two cables carry and how they are built. If they are power or ordinary control in plain jacket, they come out or are made safe before the pad circuits are energized. | Owner answer |
| C3 | 7.4 | 60 minutes on battery through a five-year interval | Holds 60 min at 80 % of new capacity, and down to 62%. Five years is reached if Bay 3 averages about 79 F or less over the year. | Battery life falls with heat. The data sheet gives life at 25 C only (12 years). | Maker to confirm life at panel temperature. If the bay averages hotter, shorten the interval. | Battery maker; owner for yearly average |
| C4 | 3.5 | Listed equipment in classified areas | TE-322 and TE-323 Pt100 elements carry no listing. Head transmitter and interface do. | Passive element, no stored energy. Taken as simple apparatus, NEC 504.4. | Accept as simple apparatus. | Owner to note |
| C5 | 4.1, 4.5 | Error and rating at -30 C on the pad | PIT-501 and PIT-502 are rated to -40 C. Error is stated only from -20 to 60 C. | No figure from the maker below -20 C. Calculated error is ±0.18 % against ±0.5 %. | Accept. | Owner to note |
| C6 | 7.2 | Components within rating at panel temperature | Panel reaches 56 C (133 F) at 113 F. All items with a stated limit pass, limit 60 C. | LM-53 sheet gives no ambient or power figure. CPU, HMI and switch ratings were not in the folder. | Makers to confirm. Log temperature at top of panel in first summer. | Supplier |
| C7 | Streams / B. Ward 08/07/2026 | Blend 10 to 50 % hydrogen, 150 scfh hydrogen minimum, 600 scfh nitrogen minimum | At 150 scfh hydrogen and 600 scfh nitrogen the blend is 20% hydrogen at most. | The three figures do not fit together at low fire. | Owner to give the blend ratio needed with only the small bell furnace on. Below about 260 scfh the nitrogen meter also goes past 2 %. | Owner answer |

… (4 more sheets in the original file: Options rejected, Inputs, Data field, Data panel)

## 26-118\_Selection\_Memo.docx

[Open the file](output/26-118_Selection_Memo.docx) · Word document, 41 KB

#### Memo: 26-118 component selection, instruments and LCP-1

**To:** Ngozi Hunter **From:** Dylan Reed **Date:** 08/14/2026 **Work order:** 26-118-07

All 24 KAS tags and the panel items are selected. **You can release the whole order list now.** The only item on hold is a second hydrogen meter, which waits on Beatriz. One spec requirement is not met: the hydrogen meter cannot hold 2 % at her new 150 scfh low end. One open question could stop us energizing the pad circuits: what is in the other two cables in that conduit. Page 2 is written for you to forward to her.

##### Choices you may question

| **Choice**                                                                                      | **Instead of**                           | **Why**                                                                                                                                                                                                                                                 |
|-------------------------------------------------------------------------------------------------|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pad pressure: HP40-3G**, gold diaphragm (order)                                               | 3150, our standard                       | Josiah measured 760 ft, not 690, and the cable is unknown, so I used the ISA default of 60 pF/ft. The 3150 has both capacitance and inductance, which halves what the isolator allows: 57 nF against 54. The HP40 has no inductance: 69 nF against 107. |
| **Blend header: HP40-3G** too (order)                                                           | HP40-3S, stock                           | My call. Hydrogen creeping through 316L tends to push the reading up, so a low-low trip comes late. If you want stock, HP40-3S swaps one for one and every calc still passes.                                                                           |
| **PIT-301: HP40-2S** (order), and a head transmitter on TE-322                                  | 3150-3S, stock                           | The panel reaches 56 C, so the IS modules need 10 mm gaps and R3 takes 12 at most. The 3150 needs an isolator to itself. These two can share one. Stock parts make 13.                                                                                  |
| **Hydrogen: TM-30** (order). **Nitrogen: CM-25** (stock)                                        | CM-25 on both, as on the last two panels | There is too little mass in the hydrogen: CM-25 is 8 % off at 300 scfh and 16 % at 150. It is fine on nitrogen and intrinsically safe, so the spec gives us no excuse to use anything else there.                                                       |
| **Both valves: IV-1H** driver (order)                                                           | IV-1, stock                              | With the coil hot, IV-1 gives 33 to 34 mA. The pilot needs 35. IV-1H gives 40.                                                                                                                                                                          |
| **TE-310: Type S duplex**, one element used. **TE-311:** own Type S and **LM-53** limit (order) | TCK-X and LT-41                          | Type K misses ±4.5 F at 1,950 F. Control and excess temperature may not share a tube. The single door cutout goes to the FM limit, so the PLC does the control loop.                                                                                    |
| **CO: GD-COX**. **Blend panel gas: GD-CAT** (both order)                                        | GD-CO and GD-IR, stock                   | GD-CO also reads hydrogen: a 35 ppm leak of our gas shows as 67. GD-IR does not see hydrogen at all.                                                                                                                                                    |
| **PS-20, UPS-10M, BL-10** lithium                                                               | PS-10, UPS-10V, BV-12                    | Lead-acid stops at 40 C. Lithium charges at 3.5 A, which overloads a PS-10. The PS-20 runs at 51 %.                                                                                                                                                     |
| **AI8-HI** and **SC-HZ** (both order)                                                           | AI8-H only, SC-MV                        | The owner’s analyzer is grounded, so it needs an isolated input. An aged oxygen probe loses 27 mV into the SC-MV. The limit is 2 mV.                                                                                                                    |

##### For you to decide or pass on

- **AE-340 at 100 ppm:** the list does not say what it trips. I put it on the compressor trip with PIT-321 and TE-323. If it needs its own output, add a second SDO4 in slot 8.

- **Pilot lights and stack light:** no standard outputs are on the list. If the PLC drives them, slot 8 takes a stock DO8. The supply and battery carry it. Slot 8 cannot do both, so settle this with Jesse and Gary.

- **Panel heat:** 56 C average against a 60 C limit on most of the parts, and it will be hotter at the top by the PLC. It passes. If you want margin, move the 14 W burner transformer out.

- **Ask the makers:** Voltera for battery life at 45 to 56 C, Torrance for LM-53 heat and ambient rating, Pallister for the supply range of the IV, IT and ID modules, Aldine to accept 27.7 V.

- **Stock counts** were not in the library extract. Have Wanda confirm the parts marked Stock are on the shelf.

- **Drawings:** E-101 and the cable schedule need 760 ft. The I/O list needs 150 scfh on FIT-510. Keep IS and other cable apart in trays T1 and T2.

#### For Beatriz Ward: open points on Bay 3 instruments and controls

Job 26-118, EG-6000 generator and H2/N2 blend panel. Spec MR-40-9100 Rev 2, sections 1.3 and 8.3. Calculations are in the workbook.

##### We need your answer on four things

**1. Second hydrogen meter run. Needed before piping starts on August 24.** One meter cannot hold ±2 % of reading all the way from 150 to 3,000 scfh. Every meter we can offer falls short at the bottom, and this is the best of them.

| **Hydrogen flow**             | **150 scfh** | **200 scfh** | **258 scfh** | **300 scfh** | **3,000 scfh**      |
|-------------------------------|--------------|--------------|--------------|--------------|---------------------|
| One meter, as piped           | ±2.9 %       | ±2.4 %       | ±2.0 %       | ±1.8 %       | ±0.9 %              |
| With a second, 600 scfh meter | ±1.2 %       | ±1.1 %       | ±1.0 %       | ±1.0 %       | ±0.9 % (main meter) |

We recommend a second 1/2 in. run in parallel, with a changeover valve. The panel has the input, power and battery capacity for it. If you stay with one run, hydrogen at 150 scfh can be off by about 4 scfh, and your dew point and hardness records at low fire should say so.

**2. The other two cables in the hydrogen pad conduit. Needed before we energize the pad.** Our four circuits out there are intrinsically safe. The electrical code (NEC 504.30) does not let them share a conduit with ordinary circuits unless one side is metal-clad or otherwise separated. Please tell us what those two cables carry and how they are built. If they are ordinary power or control cable, they have to come out or be changed.

**3. Blend ratio with only the small bell furnace running.** With hydrogen at 150 scfh and nitrogen at its 600 scfh minimum, the blend is 20 % hydrogen at most, not 50 %. What ratio do you need then? The nitrogen meter holds ±2 % down to about 260 scfh, which would allow 37 %. Going richer than that at low fire needs another look at the nitrogen side.

**4. Average yearly temperature in Bay 3.** The panel battery runs everything for 60 minutes, with room for it to age. Heat shortens its life. By our estimate it lasts the five years if the bay averages 79 F or less over the year. If it runs hotter, plan to change it sooner. We are asking the maker to confirm.

##### Where we depart from the spec or use an exception

| **Section**                               | **What you get**                                                                                       | **Reason**                                                                                                         |
|-------------------------------------------|--------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| 4.1 and your e-mail of 08/07. **Not met** | Hydrogen meter FIT-510: ±2.9 % at 150 scfh. ±2.0 % from 258 scfh up                                    | See item 1                                                                                                         |
| 3.3(b). **Exception**                     | FIT-510 is listed for Class I, Div 2, Group B, but is not intrinsically safe                           | No intrinsically safe meter we have approved can measure this hydrogen flow. A second meter would be the same type |
| 3.3(a). **Allowed**                       | AE-520 gas detector is explosion-proof                                                                 | Fixed detector. It senses hydrogen, which the infrared type cannot                                                 |
| 3.6. **To confirm**                       | Existing pad cable reused. Passes using standard values for unknown cable, with at least 35 % to spare | No make or part number survives. We will measure it on the next visit, after September 14, before start-up         |
| 3.5. **To note**                          | The two RTD elements at the RX cooler and compressor carry no listing of their own                     | Passive parts that store no energy. The code treats them as simple apparatus                                       |
| 4.1. **To note**                          | Maker states pad transmitter error only down to −4 F. The units are rated to −40 F                     | Calculated error is ±0.2 % against ±0.5 % allowed, so there is room                                                |

##### Upkeep to plan for

The hydrogen detector needs calibrating every 90 days, with hydrogen. The CO cell in the operator aisle lasts 24 months. We chose a type that barely reacts to hydrogen. The standard one would alarm at about half the CO level, because our gas carries two parts hydrogen to one part CO.
