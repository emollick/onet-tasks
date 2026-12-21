# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LASSD\_calculations\_Q-2614.xlsx

[Open the file](output/LASSD_calculations_Q-2614.xlsx) · Excel workbook, 72 KB

**Sheet: Summary**

| Q-2614 Lake Adeline Sanitary District: calculations summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All of this is calculated. Make changes on the Plan sheet (equipment) or the Data sheet (assumptions). |   |   |   |   |   |   |   |   |   |
| 1. Would the SP-200 do it as it comes? What was asked for against the bare standard kit |   |   |   |   |   |   |   |   |   |
| Check | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 |   |   |
| One or two pumps | Yes | Yes | Yes | No | Yes | Yes | Yes |   |   |
| 12 digital inputs are enough | Yes | No | Yes | No | Yes | Yes | Yes |   |   |
| 2 analog inputs are enough | No | No | No | No | No | No | No |   |   |
| 4 relay outputs are enough | Yes | Yes | Yes | No | Yes | Yes | Yes |   |   |
| Existing contacts are dry | Yes | Yes | Yes | Yes | Yes | No | Yes |   |   |
| Radio reaches the office, kit antenna | Yes | Yes | Yes | Yes | No | No | No |   |   |
| 24 h on the standard battery | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |   |
| 120 V source is big enough | Yes | No | Yes | Yes | Yes | Yes | Yes |   |   |
| Kit box fits | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |   |
| Keeps pumping if the controller quits | No | No | No | No | No | No | No |   |   |
| As it comes? | No | No | No | No | No | No | No |   |   |
| 2. The plan |   |   |   |   |   |   |   |   |   |
|   | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 | Office | Total |
| Answer | With options | With options | With options | Does not fit: spec | With options | With options | With options |   |   |
| Radio, weakest hop, dB (needs 15) | 36.935 | 27.685 | 25.3517 | 28.685 | 16.5946 | 16.5946 | 16.5946 |   |   |
| Radio | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Battery, hours at design temp (needs 24) | 42.2642 | 24.5106 | 28.0976 | 24.8889 | 42.2642 | 28.0976 | 32 |   |   |
| Battery | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Volts at level sensor, battery low | 8.5611 | 8.5611 | 8.5611 | 12.5 in spec | 8.5611 | 8.4376 | 8.5611 |   |   |
| Level loop | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Inputs and outputs | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| 120 V power | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Mounting space | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Keeps pumping if controller quits | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |
| Motor current on each pump? | Yes | No | No | No | Yes | No | No |   |   |
| Price, \$ | 11720 | 10615 | 9070 | 20520 | 11720 | 10975.2 | 10416 | 10972 | 96008.2 |
| Board budget, \$ |   |   |   |   |   |   |   |   | 96500 |
| Left over, \$ |   |   |   |   |   |   |   |   | 491.75 |
| Alarm reaches the office, s |   |   |   |   |   |   |   |   | 65 |
| Row 2 of each pair is the pass or fail. Requirements A to D in the letter are covered at all seven stations when the Radio, Battery, Level loop, I/O and "Keeps pumping" rows all pass. |   |   |   |   |   |   |   |   |   |

**Sheet: Plan**

| The plan: what goes in at each station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are the choices. Change one here and the radio, battery, loop, I/O, space and cost sheets all follow. Use the drop-downs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Controller | Expansion module | Battery | Enclosure | Antenna | Repeater? | Radio path | Motor current sensors | BK-1 float backup | Level sensor | XF-1K trans- former | IR-8 relay set | CBL-3P cable, ft | Pumps |
| LS-1 | SP-200 | EXP-A4 | BX-35 | EN-30 | ANT-O3 | N | DIRECT | 2 | 1 | KT-10 | 0 | 0 | 0 | 2 |
| LS-2 | SP-200 | EXP-D8 | BT-18 | EN-24 | ANT-O3 | N | DIRECT | 0 | 1 | KT-10 | 1 | 0 | 0 | 2 |
| LS-3 | SP-200 | none | BT-18 | EN-24 | ANT-O3 | N | DIRECT | 0 | 1 | KT-10 | 0 | 0 | 0 | 2 |
| LS-4 | NS-3P | none | BX-35 | LS-4 panel | ANT-O3 | N | DIRECT | 0 | 0 | KT-10 | 0 | 0 | 0 | 3 |
| LS-5 | SP-200 | EXP-A4 | BX-35 | EN-30 | ANT-O3 | N | LS-7 | 2 | 1 | KT-10 | 0 | 0 | 0 | 2 |
| LS-6 | SP-200 | none | BT-18 | EN-24 | ANT-O3 | N | LS-7 | 0 | 1 | KT-10 | 0 | 1 | 475 | 2 |
| LS-7 | SP-200 | none | BX-35 | EN-30 | ANT-O5 | Y | DIRECT | 0 | 1 | KT-10 | 0 | 0 | 0 | 2 |
| LS-4: the battery, enclosure and antenna shown are what the LS-4 specification calls for. Their cost is inside the NS-3P allowance, so they add nothing on the Cost sheet. The LS-4 motor current sensors are extra. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-6 cable: 430 ft wheeled off by Abebe, plus about 10 % for risers, slack and tails, rounded to 475 ft. The price list pull rate covers up to 500 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Data**

| Constants and data sheet values |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells with blue text are inputs. Change one and everything follows. |   |   |   |   |   |   |
| Item | Value | Unit | Where it comes from |   |   |   |
| Design temperature in the outage | -28 | F | LASSD letter item C. Held for the full 24 h, box taken to be at outdoor temperature (heater is 120 V AC, so it is off) |   |   |   |
| Hours to ride through | 24 | h | LASSD letter item C |   |   |   |
| Battery condition at end of life | 0.8 | of rated | SP-200 data sheet 9: replaced at 80 % or five years |   |   |   |
| Bus voltage, AC on | 27.2 | V | Data sheet 4 |   |   |   |
| Bus voltage at low battery cutoff | 21 | V | Data sheet 4 |   |   |   |
| Loop current for the voltage check | 0.02 | A | Full scale |   |   |   |
| RT-900 maximum power | 30 | dBm | Data sheet 7 |   |   |   |
| RT-900 minimum power | 20 | dBm | Data sheet 7 |   |   |   |
| Legal limit, radiated power (EIRP) | 36 | dBm | FCC 47 CFR 15.247(b): 1 W into 6 dBi. Antenna gain above 6 dBi is taken off the transmit power. Not on our data sheet |   |   |   |
| dBd to dBi | 2.15 | dB | Standard conversion |   |   |   |
| Receiver sensitivity | -106 | dBm | Data sheet 7 |   |   |   |
| Signal needed over noise | 10 | dB | Data sheet 7 |   |   |   |
| Coax loss per 100 ft at 915 MHz | 3.9 | dB | Data sheet 7 |   |   |   |
| Connectors, each run | 0.5 | dB | Data sheet 7 |   |   |   |
| Margin wanted after the summer allowance | 15 | dB | ASSUMED. Common practice for short fixed radio paths. The data sheet gives no number |   |   |   |
| Survey: transmit power | 30 | dBm | Field notes |   |   |   |
| Survey: antenna gain, each end | 3 | dBd | Field notes |   |   |   |
| Survey: cable and connector loss, each end | 2 | dB | Field notes |   |   |   |
| Creek bottom trees on a path, depth | 150 | ft | Field notes. Survey was in March, no leaves |   |   |   |
| Frequency | 0.915 | GHz | Middle of 902 to 928 MHz |   |   |   |
| Full grown corn | 9 | ft | ASSUMED |   |   |   |
| Station antenna height | 25 | ft | Survey workbook |   |   |   |
| Office antenna height | 40 | ft | Survey workbook |   |   |   |
| Poll time, all direct | 40 | s | Data sheet 7 |   |   |   |
| Poll time, one repeater | 65 | s | Data sheet 7 |   |   |   |
| Time allowed for an alarm to reach the office | 120 | s | LASSD letter item B |   |   |   |
| LP-1 surge protector | 30 | ohm | Data sheet 6 |   |   |   |
| ZB-28 barrier, both channels | 340 | ohm | Data sheet 6, maximum |   |   |   |
| Analog input | 250 | ohm | Data sheet 6 |   |   |   |
| #18 copper, per conductor | 6.5 | ohm/kft | Data sheet 6 |   |   |   |
| #22 copper, per conductor | 16.2 | ohm/kft | Data sheet 6 |   |   |   |
| Cable on the level sensor | 60 | ft | Data sheet 1, Delmar tag. Taken as #22, the data sheet does not say |   |   |   |
| Tails in panel and box, each run | 5 | ft | ASSUMED |   |   |   |
| Cable capacitance | 60 | pF/ft | NEC 504 default when not known |   |   |   |
| Cable inductance | 0.2 | uH/ft | NEC 504 default when not known |   |   |   |
| Water per psi | 2.31 | ft | 0-10 psi = 23.1 ft |   |   |   |
| Field labor | 128 | \$/h | Price list |   |   |   |
| Pull cable in existing empty conduit, up to 500 ft | 6 | h | Price list, CBL-3P |   |   |   |
| Board budget | 96500 | \$ | LASSD letter |   |   |   |
| SP-200 with EN-24 | 350 | VA | Data sheet 4 |   |   |   |
| SP-200 with EN-30 | 450 | VA | Data sheet 4 |   |   |   |
| LS-4 panel, limit set in the spec | 1500 | VA | LS-4 specification |   |   |   |
| BK-1 float backup set | 50 | VA | ASSUMED, not on the price list |   |   |   |
| LS-4 generator | 40 | kW | Survey workbook |   |   |   |
| Generator rated power factor | 0.8 |   | ASSUMED, usual nameplate |   |   |   |
| LS-4 panel, battery load limit set in the spec | 0.45 | A | LS-4 specification. With AC off |   |   |   |
| Battery types |   |   |   |   |   |   |
| Battery | Rated Ah | Coldest, F | Use |   |   |   |
| BT-18 | 18 | -40 | AGM. Standard. Fits EN-24 and EN-30 |   |   |   |
| BX-35 | 35 | -40 | AGM. EN-30 only |   |   |   |
| LFP-20 | 20 | -4 | Lithium iron phosphate. No discharge below -4 F, no charging below 32 F |   |   |   |
| AGM capacity by temperature (data sheet 5) |   |   |   |   |   |   |
| Temperature, F | % of rated |   |   |   |   |   |
| -40 | 0.3 |   |   |   |   |   |
| -22 | 0.45 |   |   |   |   |   |
| -4 | 0.6 |   |   |   |   |   |
| 14 | 0.73 |   |   |   |   |   |

… (37 more rows in the original file)

**Sheet: Radio**

| Radio paths |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin = signal left over above what the receiver needs. The need is the higher of sensitivity and (noise + 10 dB). At every site here the noise sets it, not the sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Each end of the system |   |   |   |   |   |   |   |   |   |   |   |   |   |
| End | Antenna | Gain, dBd | Coax, ft | Loss, dB | Power to set, dBm | EIRP, dBm | Within limit? |   |   |   |   |   |   |
| LS-1 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-2 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-3 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-4 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-5 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-6 | ANT-O3 | 3 | 25 | 1.475 | 30 | 33.675 | OK |   |   |   |   |   |   |
| LS-7 | ANT-O5 | 5 | 25 | 1.475 | 30 | 35.675 | OK |   |   |   |   |   |   |
| OFFICE | ANT-O5 | 5 | 60 | 2.84 | 30 | 34.31 | OK |   |   |   |   |   |   |
| 2. Summer allowances (the survey was run in March: bare trees, bare field) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leaves, 150 ft of trees | 12.2755 | dB | Weissberger model, trees in leaf. The March reading already has bare branches in it, so this is on the safe side. |   |   |   |   |   |   |   |   |   |   |
| Same, second model | 15.3292 | dB | Early ITU-R model, as a cross check. Not used below. It is worse, so the answer would be the same. |   |   |   |   |   |   |   |   |   |   |
| Standing corn | 6.0904 | dB | Two-ray ground model with the ground raised to the top of the crop. Both antennas are well above the corn. Worst case. |   |   |   |   |   |   |   |   |   |   |
| Path needing allowance | End 1 | End 2 | Allowance, dB |   |   |   |   |   |   |   |   |   |   |
| LS-6 across the creek | LS-6 | OFFICE | 12.2755 |   |   |   |   |   |   |   |   |   |   |
| LS-6 across the creek | LS-6 | LS-1 | 12.2755 |   |   |   |   |   |   |   |   |   |   |
| LS-6 across the creek | LS-6 | LS-2 | 12.2755 |   |   |   |   |   |   |   |   |   |   |
| LS-6 across the creek | LS-6 | LS-4 | 12.2755 |   |   |   |   |   |   |   |   |   |   |
| LS-7 over the fields | LS-7 | OFFICE | 6.0904 |   |   |   |   |   |   |   |   |   |   |
| 3. The planned network, every hop, both directions |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | From | To | Survey RSSI, dBm | Noise at rcvr, dBm | Change from survey set-up, dB | Planned RSSI, dBm | Receiver needs, dBm | Margin, March, dB | Summer allow- ance, dB | Margin, worst season, dB | Result |   |   |
| LS-1 out | LS-1 | OFFICE | -55.75 | -101 | 1.685 | -54.065 | -91 | 36.935 | 0 | 36.935 | PASS |   |   |
| LS-1 back | OFFICE | LS-1 | -56.25 | -107 | 1.685 | -54.565 | -97 | 42.435 | 0 | 42.435 | PASS |   |   |
| LS-2 out | LS-2 | OFFICE | -65 | -101 | 1.685 | -63.315 | -91 | 27.685 | 0 | 27.685 | PASS |   |   |
| LS-2 back | OFFICE | LS-2 | -64.75 | -108 | 1.685 | -63.065 | -98 | 34.935 | 0 | 34.935 | PASS |   |   |
| LS-3 out | LS-3 | OFFICE | -67.3333 | -101 | 1.685 | -65.6483 | -91 | 25.3517 | 0 | 25.3517 | PASS |   |   |
| LS-3 back | OFFICE | LS-3 | -66.75 | -110 | 1.685 | -65.065 | -100 | 34.935 | 0 | 34.935 | PASS |   |   |
| LS-4 out | LS-4 | OFFICE | -64 | -101 | 1.685 | -62.315 | -91 | 28.685 | 0 | 28.685 | PASS |   |   |
| LS-4 back | OFFICE | LS-4 | -64 | -107 | 1.685 | -62.315 | -97 | 34.685 | 0 | 34.685 | PASS |   |   |
| LS-5 out | LS-5 | LS-7 | -67.75 | -109 | 3.05 | -64.7 | -99 | 34.3 | 0 | 34.3 | PASS |   |   |
| LS-5 back | LS-7 | LS-5 | -67.75 | -111 | 3.05 | -64.7 | -101 | 36.3 | 0 | 36.3 | PASS |   |   |
| LS-6 out | LS-6 | LS-7 | -71.25 | -109 | 3.05 | -68.2 | -99 | 30.8 | 0 | 30.8 | PASS |   |   |
| LS-6 back | LS-7 | LS-6 | -71 | -111 | 3.05 | -67.95 | -101 | 33.05 | 0 | 33.05 | PASS |   |   |
| LS-7 out | LS-7 | OFFICE | -72 | -101 | 3.685 | -68.315 | -91 | 22.685 | 6.0904 | 16.5946 | PASS |   |   |
| LS-7 back | OFFICE | LS-7 | -72 | -109 | 3.685 | -68.315 | -99 | 30.685 | 6.0904 | 24.5946 | PASS |   |   |
| 4. Station to office, end to end |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Path | Own hop, dB | Repeater to office, dB | Weakest hop, dB | Repeater set up? | Result |   | Poll time, s | 65 |   |   |   |   |
| LS-1 | DIRECT | 36.935 | direct | 36.935 | not needed | PASS |   | Under 2 min? | PASS |   |   |   |   |
| LS-2 | DIRECT | 27.685 | direct | 27.685 | not needed | PASS |   |   |   |   |   |   |   |
| LS-3 | DIRECT | 25.3517 | direct | 25.3517 | not needed | PASS |   |   |   |   |   |   |   |
| LS-4 | DIRECT | 28.685 | direct | 28.685 | not needed | PASS |   |   |   |   |   |   |   |
| LS-5 | LS-7 | 34.3 | 16.5946 | 16.5946 | Yes | PASS |   |   |   |   |   |   |   |
| LS-6 | LS-7 | 30.8 | 16.5946 | 16.5946 | Yes | PASS |   |   |   |   |   |   |   |
| LS-7 | DIRECT | 16.5946 | direct | 16.5946 | not needed | PASS |   |   |   |   |   |   |   |
| 5. What else was looked at: direct to the office with other antennas |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | From | To | Survey RSSI, dBm | Noise at rcvr, dBm | Change from survey set-up, dB | Planned RSSI, dBm | Receiver needs, dBm | Margin, March, dB | Summer allow- ance, dB | Margin, worst season, dB | Result | Antenna at station | Power set, dBm |
| LS-5 direct, kit antenna | LS-5 | OFFICE | -91 | -101 | 1.685 | -89.315 | -91 | 1.685 | 0 | 1.685 | FAIL | ANT-O3 | 30 |
| LS-5 direct, 7 dB yagi | LS-5 | OFFICE | -91 | -101 | 3.685 | -87.315 | -91 | 3.685 | 0 | 3.685 | FAIL | ANT-Y7 | 28 |
| LS-5 direct, 10 dB yagi | LS-5 | OFFICE | -91 | -101 | 3.685 | -87.315 | -91 | 3.685 | 0 | 3.685 | FAIL | ANT-Y10 | 25 |
| LS-5 yagi, full power, NOT LEGAL | LS-5 | OFFICE | -91 | -101 | 8.685 | -82.315 | -91 | 8.685 | 0 | 8.685 | FAIL | ANT-Y10 | 30 |
| LS-6 direct, kit antenna | LS-6 | OFFICE | -74 | -101 | 1.685 | -72.315 | -91 | 18.685 | 12.2755 | 6.4095 | FAIL | ANT-O3 | 30 |
| LS-6 direct, 10 dB yagi | LS-6 | OFFICE | -74 | -101 | 3.685 | -70.315 | -91 | 20.685 | 12.2755 | 8.4095 | FAIL | ANT-Y10 | 25 |
| LS-7 direct, kit antenna | LS-7 | OFFICE | -72 | -101 | 1.685 | -70.315 | -91 | 20.685 | 6.0904 | 14.5946 | FAIL | ANT-O3 | 30 |
| LS-7 direct, 5 dB omni | LS-7 | OFFICE | -72 | -101 | 3.685 | -68.315 | -91 | 22.685 | 6.0904 | 16.5946 | PASS | ANT-O5 | 30 |
| Station to office is the weak direction because the office hears the most noise (-101 dBm). A yagi does little for it: above 6 dBi the transmit power has to come down by what the antenna adds. Abebe's "10 dB yagi at full power" would be about 41 dBm EIRP, over the 36 dBm limit, and would still not … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Which station can be the repeater for LS-5 and LS-6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | LS-5 to it, dB | LS-6 to it, dB | It to office, dB | Radio good enough? | Can take EN-30? | Largest battery | Hours as repeater, no options | Battery good enough? | Use? |   | Antenna tried | ANT-O5 |   |

… (8 more rows in the original file)

**Sheet: Battery**

| Battery run time with AC off |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours = rated Ah x share left at the design temperature x battery condition / load. Heater is off in an outage. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The plan |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Controller | Radio | Sensor | Float relay | Charger, misc. | Module | Total, A | Battery | Usable Ah, cold and old | Hours, cold and old | Hours, cold and new | Coldest it makes 24 h, F | Result |
| LS-1 | 0.105 | 0.045 | 0.02 | 0.015 | 0.02 | 0.06 | 0.265 | BX-35 | 11.2 | 42.2642 | 52.8302 | below -40 | PASS |
| LS-2 | 0.105 | 0.045 | 0.02 | 0.015 | 0.02 | 0.03 | 0.235 | BT-18 | 5.76 | 24.5106 | 30.6383 | -29 | PASS |
| LS-3 | 0.105 | 0.045 | 0.02 | 0.015 | 0.02 | 0 | 0.205 | BT-18 | 5.76 | 28.0976 | 35.122 | -35 | PASS |
| LS-4 | in spec |   |   |   |   |   | 0.45 | BX-35 | 11.2 | 24.8889 | 31.1111 | -29.7143 | PASS |
| LS-5 | 0.105 | 0.045 | 0.02 | 0.015 | 0.02 | 0.06 | 0.265 | BX-35 | 11.2 | 42.2642 | 52.8302 | below -40 | PASS |
| LS-6 | 0.105 | 0.045 | 0.02 | 0.015 | 0.02 | 0 | 0.205 | BT-18 | 5.76 | 28.0976 | 35.122 | -35 | PASS |
| LS-7 | 0.105 | 0.19 | 0.02 | 0.015 | 0.02 | 0 | 0.35 | BX-35 | 11.2 | 32 | 40 | -40 | PASS |
| LS-2 is the close one: about half an hour to spare, with a five-year-old battery and a full 24 hours at 28 below. By the letter, the Jan 30, 2019 outage ran from supper to late the next afternoon, a little under 24 hours, and 28 below was the morning reading. Motor currents, radio polls and pump … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. What each kit build gives on each battery, hours, cold and old |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Build | Load, A | BT-18 | BX-35 | LFP-20 | BT-18 OK? | BX-35 OK? | LFP-20 OK? |   |   |   |   |   |   |
| Standard kit | 0.205 | 28.0976 | 54.6341 | 0 | PASS | PASS | FAIL |   |   |   |   |   |   |
| With EXP-D8 | 0.235 | 24.5106 | 47.6596 | 0 | PASS | PASS | FAIL |   |   |   |   |   |   |
| With EXP-A4 | 0.265 | 21.7358 | 42.2642 | 0 | FAIL | PASS | FAIL |   |   |   |   |   |   |
| As repeater | 0.35 | 16.4571 | 32 | 0 | FAIL | PASS | FAIL |   |   |   |   |   |   |
| Repeater + EXP-A4 | 0.41 | 14.0488 | 27.3171 | 0 | FAIL | PASS | FAIL |   |   |   |   |   |   |
| Standard kit, new, 77 F | 0.205 | 87.8049 |   |   |   |   |   |   |   |   |   |   |   |
| The "72 hours, typical" on the data sheet is a new battery in a warm room (last line). LFP-20 is zero because it is not rated to discharge below -4 F. Running the expansion module off AC only to save battery is not a way out: if the module loses power the controller stops with fault 14. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Level\_Loop**

| Level sensor loop: voltage and hazardous location checks |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Volts at the sensor = bus volts - 20 mA x (surge protector + barrier + input + cable). Has to hold at 21.0 V, because the sensor runs off the battery in an outage. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Voltage |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Sensor | Sensor needs, V | Field cable, ft | Field cable, # | Cable, ohm, both ways | Loop total, ohm | At sensor, AC on, V | At sensor, 21.0 V, V | Reads right up to, ft, at 21.0 V | Result at 21.0 V | Can go in plan? |
| LS-1 | KT-10 | 8 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 23.1 | PASS | Yes |
| LS-2 | KT-10 | 8 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 23.1 | PASS | Yes |
| LS-3 | KT-10 | 8 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 23.1 | PASS | Yes |
| LS-4 | KT-10 | 8 | 35 | 18 | 2.399 | 622.399 | 14.752 | 8.552 | 23.1 | PASS | Yes |
| LS-5 | KT-10 | 8 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 23.1 | PASS | Yes |
| LS-6 | KT-10 | 8 | 475 | 18 | 8.119 | 628.119 | 14.6376 | 8.4376 | 23.1 | PASS | Yes |
| LS-7 | KT-10 | 8 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 23.1 | PASS | Yes |
| LS-7 with the District's Delmar 612 | Delmar 612 | 12 | 0 | 18 | 1.944 | 621.944 | 14.7611 | 8.5611 | 15.1172 | FAIL | No |
| LS-6 on the spare #22 pair | KT-10 | 8 | 430 | 22 | 15.876 | 635.876 | 14.4825 | 8.2825 | 23.1 | PASS | No |
| LS-7 Delmar: fine while utility power is on, which is why it read right on Abebe's calibrator at 27 V. On battery the loop can not give it the 12 V it needs. Its own sheet allows (21 - 12) / 0.020 = 450 ohm and the loop is over 620. It would stop following the level above the height in column J, in … |   |   |   |   |   |   |   |   |   |   |   |
| LS-6 spare pair: passes on voltage but can not be used. It is in the same conduit as the pump leads and the 120 V float wires, and intrinsically safe wiring has to be kept apart from those (NEC 504.30). Hence the new blue cable in the empty 1 in conduit. Its three shielded pairs carry the level … |   |   |   |   |   |   |   |   |   |   |   |
| LS-4: the spec asks for at least 12.5 V at the sensor with the battery at cutoff, so that panel could also run the Delmar. The row above shows the SP-200 parts with a KT-10 for comparison. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Intrinsic safety, barrier against sensor plus cable (Group D) |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Sensor | Total cable, ft | Vmax &gt;= Voc | Imax &gt;= Isc | Ci + cable, uF | Allowed, uF | Li + cable, mH | Allowed, mH | Result |   |   |
| LS-1 | KT-10 | 60 | OK | OK | 0.0636 | 2.15 | 0.012 | 33.6 | PASS |   |   |
| LS-2 | KT-10 | 60 | OK | OK | 0.0636 | 2.15 | 0.012 | 33.6 | PASS |   |   |
| LS-3 | KT-10 | 60 | OK | OK | 0.0636 | 2.15 | 0.012 | 33.6 | PASS |   |   |
| LS-4 | KT-10 | 95 | OK | OK | 0.0657 | 2.15 | 0.019 | 33.6 | PASS |   |   |
| LS-5 | KT-10 | 60 | OK | OK | 0.0636 | 2.15 | 0.012 | 33.6 | PASS |   |   |
| LS-6 | KT-10 | 535 | OK | OK | 0.0921 | 2.15 | 0.107 | 33.6 | PASS |   |   |
| LS-7 | KT-10 | 60 | OK | OK | 0.0636 | 2.15 | 0.012 | 33.6 | PASS |   |   |
| LS-7 with the District's Delmar 612 | Delmar 612 | 60 | OK | OK | 0.0256 | 2.15 | 0.062 | 33.6 | PASS |   |   |
| 3. Does the 60 ft sensor cable reach the panel? |   |   |   |   |   |   |   |   |   |   |   |
| Station | Panel to well, ft | Well depth, ft | Cable needed, ft | Reaches? |   |   |   |   |   |   |   |
| LS-1 | 22 | 17.5 | 44.5 | Yes |   |   |   |   |   |   |   |
| LS-2 | 18 | 21 | 44 | Yes |   |   |   |   |   |   |   |
| LS-3 | 14 | 19 | 38 | Yes |   |   |   |   |   |   |   |
| LS-4 | 35 | 24 | 64 | Splice box |   |   |   |   |   |   |   |
| LS-5 | 25 | 13 | 43 | Yes |   |   |   |   |   |   |   |
| LS-6 | 430 | 16 | 451 | Splice box |   |   |   |   |   |   |   |
| LS-7 | 30 | 22 | 57 | Yes |   |   |   |   |   |   |   |
| LS-4 and LS-6 need a splice box outside the well. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: IO**

| Inputs and outputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Exhibit A of the letter. 1 = asked for. Counts are per station, with the per-pump points multiplied by the number of pumps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Asked for |   |   |   |   |   |   | Number of points |   |   |   |   |   |
| Point | Type | Per pump? | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 |
| Pump running | DI | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Pump overload trip | DI | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Pump switch in Auto | DI | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Seal leak | DI | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Motor too hot | DI | Y | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 3 | 0 | 0 |
| High level, from a float | DI | N | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Utility power off | DI | N | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Panel door open | DI | N | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Generator running | DI | N | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Generator fault | DI | N | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Transfer switch on generator | DI | N | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Generator low fuel | DI | N | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Flow total (pulse) | DI | N | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Wet well level | AI | N | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Motor current | AI | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Flow rate | AI | N | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Start and stop from the office | DO | Y | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 2 | 2 |
| Red alarm light | DO | N | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Start generator for exercise | DO | N | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Asked for against what each build can take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 |   |   |   |   |   |   |
| Digital inputs asked for |   |   | 11 | 13 | 11 | 22 | 11 | 11 | 12 |   |   |   |   |   |   |
| Analog inputs asked for |   |   | 3 | 3 | 3 | 4 | 3 | 3 | 4 |   |   |   |   |   |   |
| Relay outputs asked for |   |   | 3 | 3 | 3 | 5 | 3 | 3 | 3 |   |   |   |   |   |   |
| Pumps |   |   | 2 | 2 | 2 | 3 | 2 | 2 | 2 |   |   |   |   |   |   |
| Everything asked for fits the standard kit? 12 DI, 2 AI, 4 DO |   |   | No | No | No | No | No | No | No |   |   |   |   |   |   |
| with EXP-D8? 20 DI, 2 AI, 4 DO |   |   | No | No | No | No | No | No | No |   |   |   |   |   |   |
| with EXP-A4? 12 DI, 6 AI, 4 DO |   |   | Yes | No | Yes | No | Yes | Yes | Yes |   |   |   |   |   |   |
| In the plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 |   |   |   |   |   |   |
| Module |   |   | EXP-A4 | EXP-D8 | none | LS-4 spec | EXP-A4 | none | none |   |   |   |   |   |   |
| Digital inputs used |   |   | 11 | 13 | 11 | 22 | 11 | 11 | 12 |   |   |   |   |   |   |
| Digital inputs available (LS-4: called for in the spec) |   |   | 12 | 20 | 12 | 32 | 12 | 12 | 12 |   |   |   |   |   |   |
| Analog inputs used: level, flow and current sensors fitted |   |   | 3 | 1 | 1 | 1 | 3 | 1 | 2 |   |   |   |   |   |   |
| Analog inputs available |   |   | 6 | 2 | 2 | 8 | 6 | 2 | 2 |   |   |   |   |   |   |
| Relay outputs used |   |   | 3 | 3 | 3 | 5 | 3 | 3 | 3 |   |   |   |   |   |   |
| Relay outputs available |   |   | 4 | 4 | 4 | 8 | 4 | 4 | 4 |   |   |   |   |   |   |
| Pumps the controller can run |   |   | 2 | 2 | 2 | 3 | 2 | 2 | 2 |   |   |   |   |   |   |
| Result |   |   | PASS | PASS | PASS | PASS | PASS | PASS | PASS |   |   |   |   |   |   |
| Motor current on each pump? |   |   | Yes | No | No | No | Yes | No | No |   |   |   |   |   |   |
| LS-2: motor temperature needs EXP-D8 (13 inputs) and motor current needs EXP-A4 (3 analogs). There is one expansion slot. Temperature is a named alarm, which the Board promised; current is not. EXP-D8 goes in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-4: three pumps, 22 digital inputs and 5 relay outputs. Fails on all three counts. Two SP-200s do not help, since they do not share pump control and the firmware can not be changed in the field. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-6: the eight pump contacts come in at 120 V and the SP-200 inputs do not take 120 V. One IR-8 set has eight coils, exactly enough. On a power failure all eight go dead, so the office screen has to ignore them while the power fail alarm is on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LS-7: all 12 digital inputs are used, none spare. The data sheet does not give a fastest pulse rate for a digital input. The meter pulse should be set to no more than one a second. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Power\_Space**

| 120 V power, mounting space, and the LS-4 generator |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 1. 120 V source |   |   |   |   |   |   |   |   |
| Station | Source, VA | Existing load, VA | Our load, VA | Total, VA | Fits as is? | New transformer? | Result | Source |
| LS-1 | 24000 | 600 | 500 | 1100 | Yes | none | PASS | 100 A panelboard, 120/240 V |
| LS-2 | 250 | 110 | 400 | 510 | No | 1,000 VA, ours | PASS | 250 VA control transformer only |
| LS-3 | 14400 | 450 | 400 | 850 | Yes | none | PASS | 60 A panelboard, 120/240 V |
| LS-4 | 5000 | 900 | 1500 | 2400 | Yes | none | PASS | 5 kVA mini power center |
| LS-5 | 24000 | 300 | 500 | 800 | Yes | none | PASS | 100 A panelboard, 120/240 V |
| LS-6 | 3000 | 500 | 400 | 900 | Yes | none | PASS | 3 kVA mini power center |
| LS-7 | 5000 | 800 | 500 | 1300 | Yes | none | PASS | 5 kVA mini power center |
| LS-2: the kit alone is 350 VA and the transformer on site is 250 VA with 110 VA already on it. A separate XF-1K feeds our equipment. The old transformer keeps what it has. |   |   |   |   |   |   |   |   |
| 2. Mounting space |   |   |   |   |   |   |   |   |
| Station | Clear height, in | Clear width, in | Enclosure | Height, in | Width, in | Fits? | EN-30 would fit? | Remark |
| LS-1 | 48 | 36 | EN-30 | 36 | 30 | PASS | Yes |   |
| LS-2 | 42 | 36 | EN-24 | 24 | 20 | PASS | Yes |   |
| LS-3 | 26 | 22 | EN-24 | 24 | 20 | PASS | No | No second post possible (C. Martinez, Apr 13) |
| LS-4 | 60 | 48 | LS-4 panel | 48 | 36 | PASS | Yes | RP-4 frees more space when it comes out |
| LS-5 | 40 | 36 | EN-30 | 36 | 30 | PASS | Yes |   |
| LS-6 | 48 | 40 | EN-24 | 24 | 20 | PASS | Yes |   |
| LS-7 | 48 | 40 | EN-30 | 36 | 30 | PASS | Yes |   |
| 3. LS-4 generator with one, two and three pumps running |   |   |   |   |   |   |   |   |
| Pumps running | Amps, 480 V | kVA | Generator, kVA | Share used | Result |   | FLA each | 20.4 |
| 1 | 20.4 | 16.9602 | 50 | 0.3392 | OK |   |   |   |
| 2 | 40.8 | 33.9205 | 50 | 0.6784 | OK |   |   |   |
| 3 | 61.2 | 50.8807 | 50 | 1.0176 | OVER |   |   |   |
| Running load only, nameplate amps. Three pumps are past the generator before any starting current or station load is counted. It matches what happened in 2013, so the new panel keeps pump 3 off while on generator and starts pumps 10 seconds apart. |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Price by station |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| List price and price list hours. Public body, no sales tax. Quantities come from the Plan sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Quantities |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | What it is | Sell, each | Hours, each | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 | Office | Total qty |
| SP-200 | Standard telemetry kit | 5480 | 22 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 6 |
| NS-3P | LS-4 triplex panel, allowance | 15400 | 40 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| BASE-1 | Office base | 7900 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| BK-1 | Float backup set | 390 | 3 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 6 |
| EXP-D8 | 8 more digital inputs | 420 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| EXP-A4 | 4 more analog inputs | 690 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |
| EN-30 | Larger enclosure | 640 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 3 |
| BX-35 | Larger batteries | 310 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 3 |
| LFP-20 | Lithium batteries | 545 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CT-50 | Motor current sensor | 185 | 1 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 4 |
| IR-8 | Relay set for 120 V contacts | 240 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| XF-1K | Control transformer | 485 | 4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| ANT-O5 | 5 dB antenna | 140 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| ANT-Y7 | 7 dB yagi | 165 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ANT-Y10 | 10 dB yagi | 230 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CBL-3P | Blue cable, per ft | 1.35 | 0 | 0 | 0 | 0 | 0 | 0 | 475 | 0 | 0 | 475 |
| CBL-3P | Cable pull, one job |   | 6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2. Dollars |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | LS-1 | LS-2 | LS-3 | LS-4 | LS-5 | LS-6 | LS-7 | Office | Total |
| Equipment |   |   |   | 7880 | 6775 | 5870 | 15400 | 7880 | 6751.25 | 6960 | 7900 | 65416.2 |
| Labor hours |   |   |   | 30 | 30 | 25 | 40 | 30 | 33 | 27 | 24 | 239 |
| Labor |   |   |   | 3840 | 3840 | 3200 | 5120 | 3840 | 4224 | 3456 | 3072 | 30592 |
| Price |   |   |   | 11720 | 10615 | 9070 | 20520 | 11720 | 10975.2 | 10416 | 10972 | 96008.2 |
| Board budget |   |   |   |   |   |   |   |   |   |   |   | 96500 |
| Left over |   |   |   |   |   |   |   |   |   |   |   | 491.75 |
| Inside the budget? |   |   |   |   |   |   |   |   |   |   |   | Yes |
| 3. What motor current costs at each station, and why only LS-1 and LS-5 have it |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Reason |   |   | Sensors | EXP-A4 | EN-30 | BX-35 | To add, \$ | In the plan? |   |   |   |
| LS-1 | One of the two bad ones. Module, box, battery and sensors |   |   | 626 | 818 | 896 | 310 | 2650 | Yes |   |   |   |
| LS-2 | One slot, used by EXP-D8 for motor temperature |   |   |   |   |   |   | can not | No |   |   |   |
| LS-3 | EXP-A4 needs BX-35, BX-35 needs EN-30, EN-30 will not fit |   |   |   |   |   |   | can not | No |   |   |   |
| LS-4 | Panel is built ready. Sensors only |   |   | 939 | 0 | 0 | 0 | 939 | No |   |   |   |
| LS-5 | One of the two bad ones. Module, box, battery and sensors |   |   | 626 | 818 | 896 | 310 | 2650 | Yes |   |   |   |
| LS-6 | Full set, if bought with the kit |   |   | 626 | 818 | 896 | 310 | 2650 | No |   |   |   |
| LS-7 | Box and battery are already in for the repeater |   |   | 626 | 818 | 0 | 0 | 1444 | No |   |   |   |
| Total with motor current everywhere it can go |   |   |   |   |   |   |   | 101041 | OVER |   |   |   |
| NS-3P is an allowance from two earlier jobs, not a quote. It is the one number here that can move. Everything else is list. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Price\_List**

| Price list used (effective Jan 5, 2026) |   |   |   |   |
|---|---|---|---|---|
| Sell prices and install hours only. Our costs are not in this workbook. |   |   |   |   |
| Item | Description | Sell, each | Install hours, each | Lead time, weeks |
| SP-200 | Standard telemetry kit, complete: controller, RT-900 radio, ANT-O3 antenna, 25 ft coax, KT-10 transducer, kit high float, barrier, BT-18 batteries, EN-24 enclosure | 5480 | 22 | 4 |
| BASE-1 | Office base: radio, ANT-O5 antenna, 60 ft coax, PC, screens, alarm dialer | 7900 | 24 | 4 |
| BK-1 | Float backup set, duplex, 120 VAC. Own intrinsically safe float relay, own high float, off-delay timer. Wired to the starters around the controller. Replaces the old 120 V floats | 390 | 3 | 2 |
| EXP-D8 | Expansion, 8 digital in | 420 | 1 | 3 |
| EXP-A4 | Expansion, 4 analog in | 690 | 1 | 3 |
| CT-50 | Motor current sensor, split core, 0-50 A, 0-5 V out, self-powered | 185 | 1 | 2 |
| IR-8 | Interposing relay set, eight 120 VAC coils, dry contacts | 240 | 2 | 1 |
| BX-35 | Battery pair, 35 Ah AGM, in place of BT-18 | 310 | 0 | 2 |
| LFP-20 | Battery pair, 20 Ah lithium iron phosphate, in place of BT-18 | 545 | 0 | 5 |
| EN-30 | Enclosure 36 x 30 x 12 with 200 W heater, in place of EN-24 | 640 | 2 | 5 |
| XF-1K | Control transformer, 1 kVA, 480/240-120 V, fused, with disconnect | 485 | 4 | 3 |
| ANT-O5 | Antenna, 5 dBd omni, in place of ANT-O3 | 140 | 0 | 2 |
| ANT-Y7 | Antenna, 7 dBd yagi, in place of ANT-O3 | 165 | 1 | 2 |
| ANT-Y10 | Antenna, 10 dBd yagi, in place of ANT-O3 | 230 | 1 | 3 |
| CBL-3P | Cable, three shielded pairs #18, blue jacket, per ft | 1.35 | 0 | 1 |
| CG-1 | Cellular gateway, in place of RT-900 | 690 | 3 | 2 |
| NS-3P | Allowance, non-standard triplex control panel built to specification, with radio, antenna, transducer, floats, backup and batteries | 15400 | 40 | 14 |

**Sheet: Radio\_Readings**

| Radio survey readings, Mar 24 to 26, 2026 (A. Warren) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from the CSV. Column I decides whether a reading is used. Two are left out, for the reasons in the remark column. |   |   |   |   |   |   |   |   |
| Reading | Date | Time | From | To | RSSI, dBm | Noise at receiver, dBm | Remark | Use? |
| R01-1 | 2026-03-24 | 09:05 | LS-1 | OFFICE | -56 | -101 |   | Y |
| R01-2 | 2026-03-24 | 09:06 | LS-1 | OFFICE | -57 | -100 |   | Y |
| R01-3 | 2026-03-24 | 09:07 | LS-1 | OFFICE | -54 | -102 |   | Y |
| R01-4 | 2026-03-24 | 09:08 | LS-1 | OFFICE | -56 | -101 |   | Y |
| R02-1 | 2026-03-24 | 09:09 | OFFICE | LS-1 | -56 | -107 |   | Y |
| R02-2 | 2026-03-24 | 09:10 | OFFICE | LS-1 | -56 | -106 |   | Y |
| R02-3 | 2026-03-24 | 09:11 | OFFICE | LS-1 | -58 | -108 |   | Y |
| R02-4 | 2026-03-24 | 09:12 | OFFICE | LS-1 | -55 | -107 |   | Y |
| R03-1 | 2026-03-24 | 09:41 | LS-2 | OFFICE | -64 | -101 |   | Y |
| R03-2 | 2026-03-24 | 09:42 | LS-2 | OFFICE | -65 | -100 |   | Y |
| R03-3 | 2026-03-24 | 09:43 | LS-2 | OFFICE | -65 | -102 |   | Y |
| R03-4 | 2026-03-24 | 09:44 | LS-2 | OFFICE | -66 | -101 |   | Y |
| R04-1 | 2026-03-24 | 09:45 | OFFICE | LS-2 | -65 | -108 |   | Y |
| R04-2 | 2026-03-24 | 09:46 | OFFICE | LS-2 | -66 | -107 |   | Y |
| R04-3 | 2026-03-24 | 09:47 | OFFICE | LS-2 | -63 | -109 |   | Y |
| R04-4 | 2026-03-24 | 09:48 | OFFICE | LS-2 | -65 | -108 |   | Y |
| R05-1 | 2026-03-24 | 10:19 | LS-3 | OFFICE | -81 | -101 | connector loose at tx end, retightened | N |
| R05-2 | 2026-03-24 | 10:20 | LS-3 | OFFICE | -67 | -100 |   | Y |
| R05-3 | 2026-03-24 | 10:21 | LS-3 | OFFICE | -69 | -102 |   | Y |
| R05-4 | 2026-03-24 | 10:22 | LS-3 | OFFICE | -66 | -101 |   | Y |
| R06-1 | 2026-03-24 | 10:23 | OFFICE | LS-3 | -67 | -110 |   | Y |
| R06-2 | 2026-03-24 | 10:24 | OFFICE | LS-3 | -68 | -109 |   | Y |
| R06-3 | 2026-03-24 | 10:25 | OFFICE | LS-3 | -65 | -111 |   | Y |
| R06-4 | 2026-03-24 | 10:26 | OFFICE | LS-3 | -67 | -110 |   | Y |
| R07-1 | 2026-03-24 | 10:48 | LS-4 | OFFICE | -63 | -101 |   | Y |
| R07-2 | 2026-03-24 | 10:49 | LS-4 | OFFICE | -64 | -100 |   | Y |
| R07-3 | 2026-03-24 | 10:50 | LS-4 | OFFICE | -64 | -102 |   | Y |
| R07-4 | 2026-03-24 | 10:51 | LS-4 | OFFICE | -65 | -101 |   | Y |
| R08-1 | 2026-03-24 | 10:52 | OFFICE | LS-4 | -64 | -107 |   | Y |
| R08-2 | 2026-03-24 | 10:53 | OFFICE | LS-4 | -63 | -106 |   | Y |
| R08-3 | 2026-03-24 | 10:54 | OFFICE | LS-4 | -65 | -108 |   | Y |
| R08-4 | 2026-03-24 | 10:55 | OFFICE | LS-4 | -64 | -107 |   | Y |
| R09-1 | 2026-03-24 | 11:31 | LS-5 | OFFICE | -90 | -101 |   | Y |
| R09-2 | 2026-03-24 | 11:32 | LS-5 | OFFICE | -91 | -100 |   | Y |
| R09-3 | 2026-03-24 | 11:33 | LS-5 | OFFICE | -91 | -102 | dropped packets | Y |
| R09-4 | 2026-03-24 | 11:34 | LS-5 | OFFICE | -92 | -101 |   | Y |
| R10-1 | 2026-03-24 | 11:35 | OFFICE | LS-5 | -90 | -111 |   | Y |
| R10-2 | 2026-03-24 | 11:36 | OFFICE | LS-5 | -91 | -110 |   | Y |
| R10-3 | 2026-03-24 | 11:37 | OFFICE | LS-5 | -91 | -112 | dropped packets | Y |
| R10-4 | 2026-03-24 | 11:38 | OFFICE | LS-5 | -92 | -111 |   | Y |
| R11-1 | 2026-03-24 | 12:10 | LS-6 | OFFICE | -73 | -101 |   | Y |
| R11-2 | 2026-03-24 | 12:11 | LS-6 | OFFICE | -74 | -100 |   | Y |
| R11-3 | 2026-03-24 | 12:12 | LS-6 | OFFICE | -74 | -102 |   | Y |
| R11-4 | 2026-03-24 | 12:13 | LS-6 | OFFICE | -75 | -101 |   | Y |
| R12-1 | 2026-03-24 | 12:14 | OFFICE | LS-6 | -74 | -111 |   | Y |
| R12-2 | 2026-03-24 | 12:15 | OFFICE | LS-6 | -74 | -110 |   | Y |
| R12-3 | 2026-03-24 | 12:16 | OFFICE | LS-6 | -76 | -112 |   | Y |
| R12-4 | 2026-03-24 | 12:17 | OFFICE | LS-6 | -73 | -111 |   | Y |
| R13-1 | 2026-03-24 | 12:40 | LS-7 | OFFICE | -72 | -101 |   | Y |
| R13-2 | 2026-03-24 | 12:41 | LS-7 | OFFICE | -71 | -100 |   | Y |
| R13-3 | 2026-03-24 | 12:42 | LS-7 | OFFICE | -73 | -102 |   | Y |
| R13-4 | 2026-03-24 | 12:43 | LS-7 | OFFICE | -72 | -101 |   | Y |
| R14-1 | 2026-03-24 | 12:44 | OFFICE | LS-7 | -72 | -109 |   | Y |
| R14-2 | 2026-03-24 | 12:45 | OFFICE | LS-7 | -71 | -108 |   | Y |
| R14-3 | 2026-03-24 | 12:46 | OFFICE | LS-7 | -73 | -110 |   | Y |
| R14-4 | 2026-03-24 | 12:47 | OFFICE | LS-7 | -72 | -109 |   | Y |
| R15-1 | 2026-03-24 | 13:22 | LS-2 | LS-1 | -65 | -107 |   | Y |

… (167 more rows in the original file)

**Sheet: Notes**

| Assumptions and loose ends |   |
|---|---|
| # | Note |
| 1 | Design temperature is held at 28 below for the whole outage and the battery is taken to be as cold as the air. Real boxes cool slowly and the low lasts a few hours, so this is on the safe side. |
| 2 | Batteries are sized at 80 % of rated, the point where our data sheet says to replace them. |
| 3 | 15 dB radio margin after leaves and corn is a working rule, not a data sheet number. To see how firm the choices are, change it on the Data sheet. The plan holds up to 16 dB. At 14 dB LS-7 would get by with the kit antenna. Going direct with a yagi would need the rule dropped to 8 dB for LS-6 and 3 … |
| 4 | Two radio readings left out: R05-1 (loose connector, retightened) and R35-1 (truck in front of the mast). Set them to Y on Radio\_Readings to see the effect. |
| 5 | The FCC limit is from 47 CFR 15.247, not from our data sheet, which only says the installer is responsible. |
| 6 | The SP-200 does not pass "never worse than today" without BK-1. D-2041 has the installer take the old float contacts out, and the high float start on the data sheet runs through the SC-12. If the controller stops, nothing starts a pump. |
| 7 | BK-1 is taken to mount in the space the old float relays leave in the existing panel, or inside the kit enclosure. Same for IR-8 at LS-6. The price list gives no dimensions. Check at LS-3, where the frame has only 2 in to spare each way. |
| 8 | The old 120 V floats and their wires have to come out of the float conduits at every station before the new sensor and floats go in. Taken to be in the BK-1 hours. |
| 9 | Splice boxes at LS-4 and LS-6 and small materials are taken to be in the kit and cable prices. |
| 10 | The SC-12 is taken to be able to count the LS-7 flow pulse on a digital input. The data sheet does not say it can or can not. |
| 11 | BASE-1 is taken to alarm when a station stops answering, and to hold off a station's other alarms while its power fail alarm is on (matters at LS-6). |
| 12 | SC-12 is taken to drop its pump calls on a power failure, so the pump relays do not load the battery. The data sheet run time assumes it. |
| 13 | Pump run-time screens (run hours and starts for each pump, average minutes a run) are taken to be in BASE-1, which includes screens. |
| 14 | Not priced, worth a look: one CT-50 around the same phase lead of BOTH pumps, into the spare second analog input. The run contacts say which pump is on, so the amps are that pump's whenever only one is running. No module, no extra battery load, about \$313 a station (sensor and one hour). It would … |

## LASSD\_telemetry\_report\_Q-2614.docx

[Open the file](output/LASSD_telemetry_report_Q-2614.docx) · Word document, 180 KB

For the Board of the Lake Adeline Sanitary District, meeting of May 12, 2026  
To: Crystal Martinez, Superintendent  
From: Stinson Lift Controls LLC, 1134 Taft Street NE, Minneapolis. Quote Q-2614. April 17, 2026

#### The short answer

We recommend our SP-200 telemetry kit, with added parts, at six stations, and a panel built for the job at LS-4, the main station. The price for all seven stations and the office is **\$96,008**, labor included. That is \$492 under the \$96,500 the Board set aside. There is no monthly bill.

**Everything the Board promised residents is covered at all seven stations:** the office sees every level, every alarm arrives by name in about a minute, it keeps reporting through a 24-hour outage at 28 below, and the pumps keep running on floats if our equipment quits.

**Three things will not be as you hoped:**

- Motor current (amps) is recorded at LS-1 and LS-5, the two that plug with rags most. The other five stations get pump run times instead.

- Stopping a pump from the office screen does not make it safe to work on. The padlock at the panel is still needed every time.

- The level sensor already hanging at LS-7 can not be used there. We are including a different one.

The SP-200 does not fit any of the seven exactly as it comes. As it comes, the pumps depend on its controller, and if the controller fails nothing starts them. That would be worse than what you have today, so every station gets a separate float backup.

#### Price by station

| **Station**                | **What goes in**                                | **Equipment** | **Labor**    | **Price**    |
|----------------------------|-------------------------------------------------|---------------|--------------|--------------|
| **LS-1, Bayview Lane**     | SP-200 with options                             | \$7,880       | \$3,840      | \$11,720     |
| **LS-2, County 19**        | SP-200 with options                             | \$6,775       | \$3,840      | \$10,615     |
| **LS-3, Ridge Road**       | SP-200 with float backup only                   | \$5,870       | \$3,200      | \$9,070      |
| **LS-4, West Shore Drive** | Built-to-order panel (allowance)                | \$15,400      | \$5,120      | \$20,520     |
| **LS-5, Pelican Point**    | SP-200 with options                             | \$7,880       | \$3,840      | \$11,720     |
| **LS-6, North Landing**    | SP-200 with options                             | \$6,751       | \$4,224      | \$10,975     |
| **LS-7, Schaefer farm**    | SP-200 with options                             | \$6,960       | \$3,456      | \$10,416     |
| **District office**        | Radio, antenna, computer, screens, alarm dialer | \$7,900       | \$3,072      | \$10,972     |
| **Total**                  |                                                 | **\$65,416**  | **\$30,592** | **\$96,008** |

These are list prices, with no sales tax. The LS-4 figure is an allowance, based on two similar panels we have built. Its price becomes firm when its drawings are approved. **The \$492 left over is not enough to cover a surprise.** If money is needed, the first thing to take out is the motor current at LS-5, which saves \$2,650.

#### What you asked for, and what each station gets

| **Asked for**                                                                                 | **LS-1** | **LS-2** | **LS-3** | **LS-4** | **LS-5** | **LS-6** | **LS-7** |
|-----------------------------------------------------------------------------------------------|----------|----------|----------|----------|----------|----------|----------|
| A. Level shown and recorded; runs the pumps, which take turns; set points changed from office | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      |
| B. Every alarm on your list, by name, in under two minutes                                    | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      |
| C. Hours it keeps reporting with the power off at 28 below (24 wanted)                        | 42       | 24.5     | 28       | 24+      | 42       | 28       | 32       |
| D. Pumps keep running on floats, by themselves, if our equipment quits                        | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      |
| E. Start and stop each pump from the office                                                   | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      | Yes      |
| F. Motor current recorded, each pump                                                          | Yes      | No       | No       | No       | Yes      | No       | No       |
| G. Flow rate and total from the meter                                                         |          |          |          |          |          |          | Yes      |
| Generator alarms, and weekly exercise started from the office                                 |          |          |          | Yes      |          |          |          |

The hours in row C are for batteries at the end of their five-year life, as cold as the air outside, with the heater off. New batteries last about a quarter longer. LS-2 is the tight one, with half an hour to spare. A full day at 30 below would be too much for it once the batteries are old, so do not let those go past five years. The LS-4 panel is specified for 24 hours, on top of the generator. During an outage the pumps at the other six stations still stop, as they do now. What changes is that you will know, and can watch the level.

#### Station by station

| **Station** | **What it gets beyond the standard kit, and why**                                                                                                                                                                                                                                                                                                                                                                    |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **LS-1**    | Motor current on both pumps. That takes an extra input module, which takes a larger battery, which takes a larger box. Float backup.                                                                                                                                                                                                                                                                                 |
| **LS-2**    | An extra input module, because the two motor temperature alarms bring LS-2 to 13 signals and the kit takes 12. A new control transformer, because the one there is too small to carry our equipment. Float backup.                                                                                                                                                                                                   |
| **LS-3**    | The standard kit with float backup. The 24 by 20 inch box fits the 26 by 22 inch space that is left. Nothing larger does.                                                                                                                                                                                                                                                                                            |
| **LS-4**    | A new panel that replaces the old relay panel. The SP-200 runs two pumps and LS-4 has three, plus a generator, and nearly twice as many signals as the standard kit can take. All three pumps will take turns, so pump 1 stops getting most of the wear. The motor starters, generator and transfer switch stay.                                                                                                     |
| **LS-5**    | The same as LS-1. The ridge blocks its radio from the office, so it reports through a radio repeater at LS-7. A stronger antenna would not fix that within the legal power limit.                                                                                                                                                                                                                                    |
| **LS-6**    | New cable in the empty conduit from the road to the landing. The spare wires already there share a pipe with pump power, and wiring into a sewage well has to be kept separate. A set of relays, because the signals in this panel are at 120 volts. It also reports through LS-7: it got through to the office in March, but leaves on the creek trees would take most of the signal it has to spare. Float backup. |
| **LS-7**    | Flow rate and total. It is also the radio repeater for LS-5 and LS-6, so it gets the larger battery and box and a better antenna. Float backup.                                                                                                                                                                                                                                                                      |
| **Office**  | One screen for all seven stations, with history, and a dialer that calls out alarms.                                                                                                                                                                                                                                                                                                                                 |

**How the stations reach the office by radio**

(picture: Map of the seven stations. LS-1, LS-2, LS-3 and LS-4 reach the office directly. LS-5 and LS-6 go through LS-7.)

LS-3, up on the ridge, has the best view of LS-5 and LS-6, but a repeater needs the larger battery and there is no room for one on that frame. If the radio at LS-7 fails, the office also loses sight of LS-5 and LS-6. They keep pumping, and the office gets an alarm that they have gone quiet.

#### What you will not get, and why

**Motor current at five stations.** At LS-2 and LS-3 it can not be done with this kit. LS-2 has one slot for an added module, and the motor temperature alarms need it. At LS-3 it would need the larger battery, and that needs a box that does not fit. At the other three it is a matter of money: \$939 at LS-4, \$2,650 at LS-6 and \$1,444 at LS-7. All three would bring the total to \$101,041, which is \$4,541 over the budget. LS-4 and LS-7 will be ready to have it added later. At LS-6 it costs less now than later, because the box would have to be changed.

**What they get instead.** Miguel already times the pull-down with his watch when he suspects a pump is ragging. The office screen will do that for every pump at all seven stations, all the time, from run hours and number of starts. The two pumps take turns on the same flow, so if one starts taking longer than the other, it is worth a look. This is included in the price. It shows a pump that is slowing down. It will not show a motor working harder while it still keeps up, which is what amps would show.

**Backup that works just like today.** On the new float backup, pumps start at one high level and run the well down. They do not take turns, and the well will run higher than normal. It is meant to keep sewage moving until someone gets there. It switches in by itself.

#### Answers to the April 13 email

**1. LS-3, no second post.** None needed. Everything fits on the frame that is there.

**2. The Delmar sensor at LS-7.** It is a good sensor and it reads correctly while the power is on. In an outage our equipment runs on batteries, and the voltage drops as they run down. The Delmar needs at least 12 volts. By the end it would have under 9, and it would stop following the water above about 15 feet in a 22-foot well. That is when you most need the reading. The sensor that comes with our kit needs only 8 volts, and leaving it out would not lower the price. We have specified the LS-4 panel so that it can run the Delmar. Keep it as the spare for LS-4.

**3. Cell service.** There is none anywhere in this plan. The radios need no license and no subscription. The alarm dialer uses the phone line the office already has. The running cost to plan for is batteries, at least every five years.

**4. Miguel's question: can he call in, have the pump locked out on the screen, and pull it? No. Please do not count on that at any station.** A stop on the screen is a request to the controller, not a lock. The float backup starts the pumps on high water without asking the controller, because that is what keeps the stations running if the controller fails. Someone at the panel can also turn the switch to Hand. The OSHA lockout rule (29 CFR 1910.147) calls for the power to be shut off at the disconnect and locked by the person doing the work. He still needs to hike up and put his padlock on the disconnect before he pulls a pump.

What would save the walk at LS-6 is a disconnect for each pump that can be locked down at the landing. That is work for an electrician and is **not in this price**. We can get a figure for the 2027 budget. We will put a "not a lockout" label on every stop button on the screen.

**5. LS-4 generator.** Good. The old relay panel does one job that is on no drawing: it keeps pump 3 off while the generator is running, because the generator stalled on three pumps in 2013. The new panel keeps that rule, hard-wired. It also starts the pumps ten seconds apart after a transfer. Today they all start at once, which is why the lights dip.

#### What we assumed

- The worst case is 24 hours at 28 below, from your account of January 30, 2019.

- Radio: the signal was measured in March. We took off what leaves and full-grown corn should cost, then asked for a safety margin that is common practice for radio. LS-7 to the office is the smallest, and it passes.

- LS-4: the old panel has no drawings. We traced what we could, and we will check the rest on site before the new one is built. This is the most likely place for a change in price.

- LS-3: our box leaves 2 inches to spare each way. The float backup goes in the old panel, where the float relays are now.

- LS-6: the empty conduit is clear from end to end. It has a pull string in it. We allowed 475 feet of cable for a run we measured at 430.

- LS-7: the meter's pulse can be set slow enough for our equipment to count. Until a few months have been compared, the meter's own total should stay the record for billing the county.

- The office has a phone line for the dialer. A small battery backup (UPS) is needed on the office computer, to carry it while the office generator starts. It is not in our price.

#### Schedule and what we need from the Board

If the Board approves on May 12, we would order that week. The LS-4 panel sets the pace, at 14 weeks from approved drawings.

| **When**                            | **What**                                                                                                                                                                        |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mid May**                         | Order. We check LS-4 on site and draw the panel.                                                                                                                                |
| **Early to mid June**               | District reviews and approves the LS-4 drawings.                                                                                                                                |
| **Late June to August**             | Office first, then LS-7, then the other five SP-200 stations. LS-5 and LS-6 need LS-7 working first.                                                                            |
| **Late September to early October** | LS-4. The new panel goes up beside the old one, and the pumps are moved over one at a time so the station keeps running. All seven are then working, before the ground freezes. |

**We ask the Board to approve \$96,008** for the plan above, with the understanding that \$20,520 of it, for LS-4, is an allowance. If that panel comes in higher, we will bring the figure to the District before anything is built.

Questions: Ruth Daniels, Stinson Lift Controls, ruth@stinsonliftcontrols.com

## LS-4\_panel\_specification\_Q-2614.docx

[Open the file](output/LS-4_panel_specification_Q-2614.docx) · Word document, 409 KB

Equipment specification, rev A, for pricing and shop drawings. April 17, 2026  
Stinson Lift Controls LLC, Minneapolis. Job Q-2614, Lake Adeline Sanitary District, LS-4, West Shore Drive

Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_ Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_ Approved for build: \_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What this is

One control panel for a three-pump sewage lift station. It replaces relay panel RP-4 (rebuilt 1999, drawings lost). It runs the pumps from a level sensor, falls back to floats by itself, and reports to the District office by radio. The motor starters, the 40 kW generator and the transfer switch (ATS) stay.

The station needs three pumps, 22 digital inputs and 5 relay outputs. Our standard SP-200 handles two pumps, 12 inputs (20 expanded) and 4 outputs, and its firmware can not be changed. The other six stations use the SP-200 and are not in this document.

**Four things decide whether this panel is right.** They are tested in section 11.

1 If the controller, its power supply or its batteries fail, the pumps keep running on floats with nobody touching a switch.

2 Pump 3 can not run on generator. Not in Auto, not in Hand, not on the backup floats. The block is a hard-wired contact.

3 In Auto the pumps start 10 seconds apart, from the controller or from the backup, including after a transfer either way.

4 Level and alarms keep reporting for 24 hours with the power off at -28 F, with batteries at the end of their life.

#### 2. Who supplies what

| **Item**                                                                | **Supplied by**              | **Note**                                                                                               |
|-------------------------------------------------------------------------|------------------------------|--------------------------------------------------------------------------------------------------------|
| **Panel, complete and tested, with program**                            | Panel shop                   | Everything in section 10 not listed below                                                              |
| **RT-900 radio, ANT-O3 antenna, 25 ft coax, bracket**                   | Stinson, shipped to the shop | Shop mounts the radio, wires power and data, and brings the antenna lead to a bulkhead surge protector |
| **Level sensor KT-10 (0-10 psi, 60 ft cable), three floats**            | Stinson, shipped to site     | Shop uses its own for the tests                                                                        |
| **Motor current sensors, CT-50, three**                                 | Not in this order            | Wire the panel ready for them: 0-5 V inputs and terminals                                              |
| **Splice box at the wet well, field wiring, mounting, removal of RP-4** | Stinson, in the field        |                                                                                                        |
| **Starters, overloads, pumps, generator, ATS, 120 V source**            | Existing, stay               |                                                                                                        |

#### 3. Site

| **Item**                     | **Value**                                                                                                                                                         |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pumps**                    | Three, 15 HP, 480 V 3-phase, 20.4 A nameplate each                                                                                                                |
| **Power for this panel**     | 120 V AC, one 20 A breaker in the existing 5 kVA mini power center (900 VA already on it). Panel not to draw more than 1,500 VA, heater on                        |
| **Generator**                | 40 kW diesel, automatic transfer, 2011. Three pumps running is about 51 kVA, over its rating (50 kVA, taking 0.8 power factor). It stalled on three pumps in 2013 |
| **Wet well**                 | 24 ft deep, raw sewage, covered, gravity vent. Class I, Division 1, Group D. Panel stands 35 ft away, outdoors, unclassified                                      |
| **Conduits to the wet well** | Three: pumps, floats, one spare. New sensor and float wiring goes in the spare, alone                                                                             |
| **Mounting space**           | 60 in high x 48 in wide, clear, beside RP-4                                                                                                                       |
| **Outdoor temperature**      | -40 to 104 F                                                                                                                                                      |

#### 4. Construction

- NEMA 4 painted steel, or NEMA 4X. **No larger than 48 H x 36 W x 16 D in.** Padlock hasp. Dead-front inner door with the operator devices. Outer door switch to DI-18.

- Built and labeled to UL 508A, and to UL 698A for the intrinsically safe circuits. NEC (NFPA 70) and Article 504. Short-circuit rating 5 kA or more. No 480 V in this panel.

- Every part rated -40 to 140 F, or kept above its limit by the heater and still rated to start and run at -28 F with the heater off.

- Intrinsically safe field terminals on their own strip, at least 2 in from all other wiring, in blue duct, with blue wire. Separate conduit entry. Isolated ground bus for any zener barrier: \#12 or larger to service ground, under 1 ohm.

- Wire: \#14 for 120 V, \#18 for 24 V DC, stranded copper. Every wire numbered at both ends. Keep number **41** on the ATS contact wires. Terminals for every input and output, including spares. 20 % spare terminals and 15 % spare rail.

- Terminal strips: TB1 120 V in. TB2 24 V DC. TB3 pump circuits and ATS contact. TB4 digital inputs. TB5 analog inputs. TB6 outputs. TB7 intrinsically safe (blue).

- On the inner door: HOA-1, -2, -3 (maintained, with an extra contact made only in Auto); run, trip and high level lights; alarm silence; controller display. On top of the box: the red alarm light, because the old one leaves with RP-4.

#### 5. Pump control circuits

Build the pump circuits as Figure 1 and the backup as Figure 2. The controller and the backup are in parallel in each Auto leg, so the backup needs no changeover. Everything in both figures is 120 V AC and works with the controller and the 24 V bus dead.

**Figure 1. Pump control circuits, 120 V AC**

(picture: Ladder diagram of the three pump control circuits)

**Figure 2. Float backup and restart timers, 120 V AC**

(picture: Ladder diagram of the backup float relay and timers)

- **Wire 41.** Take the existing normally closed ATS contact straight into pump 3's circuit, after the point where Hand and Auto join. No relay in between. A broken wire stops pump 3, which is the safe way to fail.

- **BFH and BFL** are contacts of two intrinsically safe float relays fed from FU-4. BFH starts the backup by itself. BFL only holds it in, so a failed stop float can not keep the backup from starting. The fourth pole of BKR goes to DI-23.

- **CR1 to CR3** are 24 V DC relays driven by the controller, open when de-energized. A dead controller drops them out and leaves the backup in charge.

- **TD2 and TD3** are fed from their own pump's fuse, so one blown fuse takes out one pump only. They must reset in 0.1 s or less, so a quick transfer still restarts the timing.

- **OTR1 to OTR3** are 120 V relays, fed from the pump's own fuse through the existing motor temperature contact. The normally closed pole stops the pump. A normally open pole goes to DI-13 to DI-15. Motor temperature resets by itself. The overload is reset at the starter, as now.

#### 6. 24 V DC power, batteries and level loop

**Figure 3. 24 V DC bus and wet well signals**

(picture: Block diagram of the 24 volt bus, radio, controller, float relay and level isolator)

- Charger: 120 V AC in, 27.2 V DC float, 3 A or more, current limited. It feeds the bus in parallel with the batteries. Fuse each load on its own. Low voltage cutoff opens at 21.0 V. Low battery contact at 22.5 V to DI-24.

- **Battery type: AGM lead-acid.** Two 12 V in series. Not lithium iron phosphate, which is not rated to discharge below -4 F.

- **Battery size:** rated Ah (24 V, 77 F, to 21.0 V) must be at least 24 h x load in amps / (0.40 x 0.80). The 0.40 is what AGM keeps at -28 F. The 0.80 is end of life. A 35 Ah pair carries up to **0.45 A** average (24.9 h). If the load is higher, go up in size. Submit the load list and the sum.

- Count in the load: controller and I/O, radio 0.045 A, level loop, HLR float relay, charger drain, and any converter losses. Pump relays are dropped out and the display is asleep. Do not count on heat. The heater is 120 V and is off in an outage.

- Heater: 200 W, 120 V, thermostat at 40 F. Batteries must be above 5 F before they take a charge, so put the thermostat near them.

- **Level loop:** use an isolated intrinsically safe transmitter supply (LI-1), not a zener barrier. It must give the sensor **12.5 V or more at 20 mA with the bus at 21.0 V**, through 100 ft of \#18 plus the 60 ft sensor cable. Entity values, Group D: Voc 28 V or less, Isc 93 mA or less, Ca 0.10 uF or more, La 0.20 mH or more. That suits the KT-10 and the District's spare, a Delmar 612 (Vmax 30 V, Imax 110 mA, needs 12 V).

- Surge protection on the 120 V feed, on the level loop and on the antenna lead.

#### 7. Level and float settings

Starting values, in feet above the wet well floor. **Only the 9.0 ft high alarm is from the site survey.** The rest are assumed. Measure the old floats before they come out, and check the stop level against the lowest water the pumps allow.

| **Setting**                 | **Start at** | **Office can change?** | **Note**                                      |
|-----------------------------|--------------|------------------------|-----------------------------------------------|
| **Level sensor hung at**    | 1.0          | No                     | Reads to 24.1 ft                              |
| **Low level alarm**         | 2.0          | Yes                    |                                               |
| **All pumps stop**          | 3.0          | Yes, 2.5 to 4.5        |                                               |
| **Backup stop float, BFL**  | 3.5          | No, float              | Must be under water at the backup start level |
| **First pump start**        | 5.0          | Yes, up to 7.5         | First = whichever pump's turn it is           |
| **Second pump start**       | 6.0          | Yes, up to 7.5         |                                               |
| **Third pump start**        | 7.0          | Yes, up to 7.5         | Utility power only                            |
| **Backup start float, BFH** | 8.0          | No, float              | At least 0.5 ft above the highest pump start  |
| **High level alarm float**  | 9.0          | No, float              | Same level as today                           |

#### 8. What the controller does

8.1 **Normal.** Level from AI-1. Starts one, two or three pumps at the settings in section 7 and stops all of them at the stop level.

8.2 **Alternation.** The first-pump turn moves 1-2-3 after each pump-down. Skip any pump that is not in Auto, has tripped, is too hot, or is held off from the office.

8.3 **Spacing.** At least 10 s between any two starts (adjustable, 5 to 60 s).

8.4 **Power loss or transfer.** When DI-17 shows the 120 V is gone, or DI-21 changes state, drop all pump calls. When power has been steady for 5 s, call again in the order 1, 2, 3, 10 s apart, whatever the turn was. Then go back to alternating. The fixed order is what keeps the calls in step with TD2 and TD3.

8.5 **On generator (DI-21 on).** Alternate pumps 1 and 2 only. Never call pump 3. Do not raise a pump 3 fail-to-start alarm.

8.6 **Sensor failed** (below 3.6 mA or above 21 mA for 10 s). Drop all calls, send the alarm, and let the backup floats run the station.

8.7 **Pump fail to start.** Called for 10 s with no run contact: alarm, and call the next pump.

8.8 **Office start.** Runs a pump if it is in Auto, and stops it at the stop level.

8.9 **Office stop.** Holds a pump off until released. The office screen shows "held off". If the radio is lost for 10 minutes, release it. The backup floats still start a held pump. **A stop from the office is not a lockout,** and the display and screen must say so.

8.10 **Generator exercise.** On command, close CR5 for 20 minutes (5 to 30), timed here. No load transfer. End early on office cancel or generator fault. Ignore it if the generator is already running. Alarm if DI-19 is not on within 30 s.

8.11 **Radio lost.** Keep running on the last settings. Settings and run totals survive a power loss.

8.12 **Alarm light (CR4).** On for any alarm. Flashes until acknowledged, then steady until cleared.

8.13 **Kept and sent.** Run hours, starts, and average minutes a run for each pump.

#### 9. Inputs, outputs and radio

Digital inputs are 24 V DC, dry contact, fed from the panel. Provide at least 32. DI-n uses TB4 terminals 2n-1 (+24) and 2n. All points go to the office. "Delay" is how long a point must be on before it alarms.

| **DI**         | **Point**                     | **From**                            | **Delay**     |
|----------------|-------------------------------|-------------------------------------|---------------|
| **1, 2, 3**    | Pump 1, 2, 3 running          | Starter auxiliary contact           | status        |
| **4, 5, 6**    | Pump 1, 2, 3 overload trip    | Overload contact                    | 0 s           |
| **7, 8, 9**    | Pump 1, 2, 3 switch in Auto   | HOA extra contact                   | Off for 5 min |
| **10, 11, 12** | Pump 1, 2, 3 seal leak        | Existing seal relay                 | 5 s           |
| **13, 14, 15** | Pump 1, 2, 3 motor too hot    | OTR1, 2, 3                          | 0 s           |
| **16**         | High level                    | Float, through relay HLR (24 V)     | 2 s           |
| **17**         | Panel 120 V lost              | Power fail relay, drops out on loss | 10 s          |
| **18**         | Panel door open               | Door switch                         | 60 s          |
| **19**         | Generator running             | Generator                           | status        |
| **20**         | Generator fault               | Generator                           | 0 s           |
| **21**         | ATS on generator              | ATS, separate from wire 41          | 5 s           |
| **22**         | Generator low fuel            | Generator                           | 10 s          |
| **23**         | Running on backup floats      | BKR                                 | 5 s           |
| **24**         | Low battery or charger failed | DC monitor                          | 60 s          |
| **25 to 32**   | Spare                         | Wired to terminals                  |               |

**"Utility power off" at the office = DI-21 or DI-17.** DI-17 alone is not enough, because the generator brings the panel's 120 V back while the utility is still off.

| **Point**      | **Signal**              | **Use**                                                                  |
|----------------|-------------------------|--------------------------------------------------------------------------|
| **AI-1**       | 4-20 mA, from LI-1      | Wet well level, 0 to 23.1 ft above the sensor                            |
| **AI-2, 3, 4** | 0-5 V, 0 to 50 A        | Pump 1, 2, 3 motor current. Sensors not in this order. Hide until fitted |
| **AI-5 to 8**  | 4-20 mA or 0-5 V        | Spare, wired to terminals                                                |
| **DO-1, 2, 3** | CR1, CR2, CR3           | Pump calls                                                               |
| **DO-4**       | CR4                     | Red alarm light, 120 V                                                   |
| **DO-5**       | CR5, dry contact on TB6 | Generator exercise, to the generator two-wire start                      |
| **DO-6 to 8**  | Spare relays            | Wired to terminals                                                       |

**Radio.** The panel reports through a Stinson RT-900 (902-928 MHz) to the District's BASE-1 office screen, direct, polled in a round of 65 s with the other six stations. Set it to 30 dBm with the ANT-O3 antenna (33.7 dBm radiated, limit 36). It is not a repeater.

**Data link, to be confirmed by Stinson before release (section 13).** Our data sheet does not give the radio's port or protocol. For pricing, take a serial port (RS-232 and RS-485) and Modbus RTU, controller as slave, with this map:

| **Registers**                | **Contents**                                                                                                                                |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **Status bits 1 to 32**      | DI-1 to DI-32                                                                                                                               |
| **Status bits 33 to 48**     | Pump 1-3 fail to start; sensor failed; low level; generator failed to start; pump 1-3 held off; utility power off; pump 1-3 called; 3 spare |
| **Input registers 1 to 8**   | AI-1 to AI-8, level in 0.01 ft, current in 0.1 A                                                                                            |
| **Input registers 9 to 20**  | Pump 1-3 run hours (32-bit), pump 1-3 starts (32-bit)                                                                                       |
| **Input registers 21 to 23** | Pump 1-3 average minutes a run, 0.1 min                                                                                                     |
| **Holding registers 1 to 6** | Low alarm, stop, first, second, third start (0.01 ft), start spacing (s)                                                                    |
| **Holding register 7**       | Generator exercise minutes                                                                                                                  |
| **Coils 1 to 8**             | Pump 1-3 start, pump 1-3 hold off, generator exercise, alarm acknowledge                                                                    |

#### 10. Parts

Makes are open unless a Stinson part is named. Submit data sheets. A substitute has to meet the numbers here.

| **Tag**                | **Qty** | **Part**                                                     | **Must have**                                                                   |
|------------------------|---------|--------------------------------------------------------------|---------------------------------------------------------------------------------|
| **PLC-1**              | 1       | Controller, programmable, with display                       | 32 DI, 8 AI, 8 DO, two serial ports, program kept without battery, -40 to 140 F |
| **RAD-1**              | 1       | RT-900 radio                                                 | From Stinson                                                                    |
| **PS-1**               | 1       | Charger                                                      | 27.2 V DC, 3 A, fail contact                                                    |
| **BAT-1, 2**           | 1 pair  | AGM batteries, 12 V                                          | 35 Ah at 77 F, or larger by section 6. Discharge to -40 F                       |
| **LVD-1**              | 1       | Low voltage cutoff and monitor                               | Opens 21.0 V, alarm 22.5 V                                                      |
| **LI-1**               | 1       | Isolated intrinsically safe transmitter supply               | Section 6. Class I Div 1, Group D                                               |
| **HLR**                | 1       | Intrinsically safe float relay, 24 V DC                      | 0.015 A or less                                                                 |
| **BFH, BFL**           | 2       | Intrinsically safe float relay, 120 V AC                     | Class I Div 1, Group D                                                          |
| **CR1 to CR5**         | 5       | Relay, 24 V DC coil, plug-in, with light                     | 10 A at 120 V                                                                   |
| **DO-6 to 8**          | 3       | Same, spare                                                  | Wired to TB6                                                                    |
| **BKR**                | 1       | Relay, 120 V AC coil, 4-pole, plug-in                        | 10 A at 120 V                                                                   |
| **OTR1 to 3**          | 3       | Relay, 120 V AC coil, 2-pole, plug-in                        | 10 A at 120 V                                                                   |
| **TD2, TD3, BT2, BT3** | 4       | On-delay timer, 120 V AC                                     | 1 to 60 s. Reset 0.1 s or less                                                  |
| **HOA-1 to 3**         | 3       | Selector switch, 3-position, maintained                      | Extra contact closed in Auto only                                               |
| **PFR**                | 1       | Power fail relay, 120 V AC                                   | Dry contact                                                                     |
| **CB-1; FU-1 to 4**    | 1; 4    | Breaker 15 A; control fuses 3 A                              | With blown fuse lights                                                          |
| **HTR-1, TS-1**        | 1       | Heater 200 W, thermostat                                     | 40 F, guarded                                                                   |
| **SPD-1 to 3**         | 3       | Surge protectors                                             | 120 V feed, level loop, antenna                                                 |
| **AL-1**               | 1       | Red alarm light, LED, 120 V AC                               | Outdoor, on top of the box                                                      |
| **Door**               | set     | Run, trip and high level lights; silence button; door switch | LED, NEMA 4                                                                     |

#### 11. Shop tests

Stinson may watch. Record every result on a signed sheet. The panel does not ship until all of them pass.

| **\#** | **Do this**                                                                                                      | **It passes if**                                                           |
|--------|------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **1**  | Point to point check. Work every input, output and spare.                                                        | Each one matches section 9, here and on a test radio or Modbus master      |
| **2**  | Simulate level up and down through several cycles.                                                               | Pumps start, stop and take turns as sections 7 and 8                       |
| **3**  | **With level high and pumps called, pull the controller's power.** Close BFH.                                    | BKR pulls in. Pumps 1, 2, 3 start at 0, 10, 20 s. No switch touched        |
| **4**  | Same, with the batteries and charger both disconnected.                                                          | Same result                                                                |
| **5**  | Open BFH, then BFL.                                                                                              | Pumps keep running on BFH open. They stop when BFL opens                   |
| **6**  | **Open wire 41.** Try pump 3 in Hand, in Auto, and on the backup floats.                                         | M3 output stays dead all three ways. Pumps 1 and 2 still run               |
| **7**  | All three called. Drop the 120 V for 1 s, 5 s and 60 s and bring it back. Repeat with wire 41 open and DI-21 on. | Starts are at least 10 s apart every time. On generator only 1 and 2 start |
| **8**  | Feed the bus 21.0 V from a supply. Load the level terminals to 20 mA.                                            | 12.5 V or more at the far end of 100 ft of \#18                            |
| **9**  | Measure battery current, AC off, display asleep, radio polling, sensor at 20 mA.                                 | At or under the submitted load, and the section 6 sum still gives 24 h     |
| **10** | Open the level loop.                                                                                             | Alarm in 10 s, pump calls drop, backup takes over on BFH                   |
| **11** | Hold pump 1 off from the test master. Then close BFH.                                                            | It shows "held off". The backup starts it anyway                           |
| **12** | Command a generator exercise. Then repeat with a fault, and with the master unplugged.                           | CR5 closes, then opens at the set time every time, or at once on a fault   |

**On site.** Repeat tests 3, 6 and 7 with the real pumps, and test 7 with the real generator and ATS. Check that the generator carries two pumps.

#### 12. Putting it in

12.1 Set the new panel beside RP-4 and finish its wiring first. RP-4 keeps running the station.

12.2 Pull the new sensor and float cables in the spare conduit. Put a splice box outside the well.

12.3 Move one pump at a time, with someone at the station. Two pumps stay in service throughout.

12.4 Move wire 41 with pump 3, locked out. Prove test 6 before pump 3 goes back to Auto.

12.5 Run one week on the new panel before RP-4 is taken down. Then pull the old 120 V float wires.

##### Papers and delivery

**For approval:** layout, wiring drawings with wire numbers, parts list with data sheets, battery sum, intrinsic safety sum. **With the panel:** as-built drawings (one set in the door pocket), test sheet, settings list, and the program source with no passwords, which become Stinson's. **Warranty:** one year from start-up. **Delivery:** 14 weeks or less from approved drawings, to Minneapolis.

#### 13. Check before release for build

RP-4 has no drawings. These are the points the survey leaves open, and what to price until they are settled.

| **\#** | **Open point**                                                                                                  | **Price it as**                                            | **Who settles it**                     |
|--------|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|----------------------------------------|
| **1**  | Are the Hand-Off-Auto switches in RP-4 or at the starters?                                                      | In RP-4, so new ones are in this panel                     | Site check, Stinson                    |
| **2**  | Are the seal leak and motor temperature relays in RP-4?                                                         | No, they stay. Give an add price for three combined relays | Site check, Stinson                    |
| **3**  | Does motor temperature stop the pump today? Contact closes or opens on heat?                                    | Stops it (Figure 1). Contact closes on heat                | Site check, Stinson                    |
| **4**  | Where does starter coil power come from?                                                                        | From this panel, FU-1 to FU-3                              | Site check, Stinson                    |
| **5**  | Is the ATS dry contact for DI-21 separate from the wire 41 contact? Is the mini power center fed after the ATS? | Yes to both                                                | Site check, Stinson                    |
| **6**  | Generator remote start terminals, and does a start there leave the load on the utility?                         | Dry contact closes to run. Load stays                      | Generator dealer, through the District |
| **7**  | RT-900 port and BASE-1 protocol and point map                                                                   | Section 9                                                  | Stinson                                |
| **8**  | Existing float levels and lowest pump water level                                                               | Section 7                                                  | Site check; District                   |
| **9**  | Does RP-4 do anything else?                                                                                     | No                                                         | Site check, Stinson                    |

#### 14. Price sheet

| **Item**                                                         | **Price** | **Weeks** |
|------------------------------------------------------------------|-----------|-----------|
| Panel as specified, tested, delivered                            |           |           |
| Add: three seal leak and motor temperature relays (open point 2) |           |           |
| Add: three 0-50 A motor current sensors, 0-5 V out               |           |           |
| Exceptions to this specification (list)                          |           |           |
