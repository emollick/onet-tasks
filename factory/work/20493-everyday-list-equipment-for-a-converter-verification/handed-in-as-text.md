# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DVT-1187-EQ.xlsx

[Open the file](output/DVT-1187-EQ.xlsx) · Excel workbook, 42 KB

**Sheet: 1 Equipment by test**

| DVT-1187-EQ  1. Equipment by test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Earl: pull to this list. Dates are the test dates, inclusive; have owned items at the station the working day before. Blue = rental (tab 3). Yellow = goes out for calibration 15 December (tab 2). Orange = not on the register, needs an answer. Bench, cage and screen room lead sets are not … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Earl: enter every KPC and TF number below in the lab bookings now, with these dates, including chamber KPC-0341 from 25 January to 5 February. DVT-1187 is not in the bookings yet, so until it is, another job can take the gear. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units: EV-01 to EV-04 are in the chamber 25 January to 5 February, so 6.5 and 6.6 have to use EV-05 to EV-08. Test 6.7 wants all eight on 28 and 29 January. The four that miss it can run 10 to 12 February if Albert agrees: 6.9 has all eight units on 8 and 9 February, and 6.10 would use two of EV-05 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Title | Station | Job | Rating or accuracy needed | Numbers behind it | Asset or rental item | Qty | What it is | Its rating | From | To | Fetch from | Cal due | Note |
| 6.1 | Regulation | Bench 1 | DC source | 75 V; 14.8 A at 36 V | 480 W ÷ 0.90 ÷ 36 V = 14.8 A | KPC-0104 | 1 | DC power supply, Sorensen DCS80-37E | 0-80 V, 0-37 A, 3 kW. 208 V 1-ph | 2027-01-11 | 2027-01-15 | Bench 2 | Not required | On Bench 1 from the start because 6.6 needs 20 A. Swap it with KPC-0102 (now on Bench 1) by Fri 8 Jan. Needs 208 V at Bench 1: Earl to confirm. |
| 6.1 | Regulation | Bench 1 | Load | 40 A, 480 W | 12 V × 40 A = 480 W | KPC-0121 | 1 | Electronic load, DC, B&amp;K Precision 8514 | 0-120 V, 0-240 A, 1200 W. Readback ±(0.1 % + 0.1 % FS) | 2027-01-11 | 2027-01-15 | Bench 1 | Not required | Static load only, which is all 6.1, 6.2 and 6.6 need. |
| 6.1 | Regulation | Bench 1 | Vout meter | 3 mV or better at 12 V | Line regulation ±12 mV ÷ 4 = 3 mV. Meter gives 1.1 mV; difference of two readings 1.5 mV | KPC-0210 | 1 | DMM, 6.5 digit, Keysight 34465A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0040 % + 0.0006 %). Ext trigger | 2027-01-11 | 2027-01-15 | Bench 1 | 2027-08-14 | A Fluke 87V is ±16 mV here, so no handheld for Vout. |
| 6.1 | Regulation | Bench 1 | Vin meter | Sets 36, 48, 75 V at the terminals | No tolerance given | KPC-0211 | 1 | DMM, 6.5 digit, HP 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-11 | 2027-01-15 | Bench 1 | 2027-05-21 |   |
| 6.2 | Efficiency | Bench 1 | DC source | 75 V; 14.8 A at 36 V | 480 W ÷ 0.90 ÷ 36 V = 14.8 A | KPC-0104 | 1 | DC power supply, Sorensen DCS80-37E | 0-80 V, 0-37 A, 3 kW. 208 V 1-ph | 2027-01-19 | 2027-01-22 | Already there | Not required | Stays from 6.1. |
| 6.2 | Efficiency | Bench 1 | Load | 40 A, 480 W | 12 V × 40 A = 480 W | KPC-0121 | 1 | Electronic load, DC, B&amp;K Precision 8514 | 0-120 V, 0-240 A, 1200 W. Readback ±(0.1 % + 0.1 % FS) | 2027-01-19 | 2027-01-22 | Already there | Not required | Stays from 6.1. |
| 6.2 | Efficiency | Bench 1 | Input current shunt | Efficiency ±0.5 % RSS, all four readings together | 14.8 A max. Worst point (75 V in, 10 A out) = ±0.42 % | KPC-0232 | 1 | Current shunt, 50 A / 50 mV, Empro HA-50-50 | ±0.25 % | 2027-01-19 | 2027-01-22 | Cal cabinet | 2027-06-08 | 50 A shunt is good enough on the input, so the past-due 20 A shunt KPC-0231 is not needed. Null the meter before each unit; the signal is only 1.6 mV at the worst point. |
| 6.2 | Efficiency | Bench 1 | Output current shunt | As above | 40 A = 40 mV on 100 A / 100 mV | KPC-0233 | 1 | Current shunt, 100 A / 100 mV, Empro HA-100-100 | ±0.25 % | 2027-01-19 | 2027-01-22 | Cal cabinet | 2027-03-19 | Same 1 mV/A as the 50 A shunt and runs cooler at 40 A. |
| 6.2 | Efficiency | Bench 1 | Iin meter (shunt) | 6.5 digit, external trigger | ±0.22 % at 1.6 mV | KPC-0210 | 1 | DMM, 6.5 digit, Keysight 34465A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0040 % + 0.0006 %). Ext trigger | 2027-01-19 | 2027-01-22 | Already there | 2027-08-14 |   |
| 6.2 | Efficiency | Bench 1 | Vin meter | 6.5 digit, external trigger | ±0.006 % at 36 V | KPC-0211 | 1 | DMM, 6.5 digit, HP 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-19 | 2027-01-22 | Already there | 2027-05-21 |   |
| 6.2 | Efficiency | Bench 1 | Iout meter (shunt) | 6.5 digit, external trigger | ±0.04 % at 10 mV | KPC-0212 | 1 | DMM, 6.5 digit, Agilent 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-19 | 2027-01-22 | Bench 2 | 2027-03-12 |   |
| 6.2 | Efficiency | Bench 1 | Vout meter | 6.5 digit, external trigger | ±0.01 % at 12 V | KPC-0214 | 1 | DMM, 6.5 digit, Agilent 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-19 | 2027-01-22 | Bench 2 | Back 7 Jan | Cal runs out 15 Jan. Needed because KPC-0213 is dead and KPC-0215 is booked to SPR-900. |
| 6.2 | Efficiency | Bench 1 | Trigger source | One pulse to four meters |   | KPC-0371 | 1 | Function generator, Agilent 33220A | 20 MHz | 2027-01-19 | 2027-01-22 | Bench 2 | 2027-02-11 | Only fires the trigger; records nothing. |
| 6.3 | Ripple and noise | Bench 2 | DC source | 75 V; 14.8 A at 36 V | 480 W ÷ 0.90 ÷ 36 V = 14.8 A | KPC-0102 | 1 | DC power supply, Keysight N5768A | 0-80 V, 0-19 A, 1520 W. 120/208 V 1-ph | 2027-01-11 | 2027-01-13 | Bench 1 | Not required | On Bench 2 for 6.3 to 6.5. Swap with KPC-0104 by Fri 8 Jan. |
| 6.3 | Ripple and noise | Bench 2 | Load mainframe | Holds two modules |   | KPC-0122 | 1 | Electronic load mainframe, 4-slot, Chroma 6314A | Holds up to 4 modules. Two slots fitted (KPC-0123, -0124), two blanked | 2027-01-11 | 2027-01-13 | Bench 2 | Not required |   |
| 6.3 | Ripple and noise | Bench 2 | Load modules | 4 A and 40 A, 480 W | Two × 300 W = 600 W | KPC-0123 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-11 | 2027-01-13 | In KPC-0122 | Not required | Paralleled with KPC-0124. One module (300 W) is too small. |
| 6.3 | Ripple and noise | Bench 2 | Load modules | As line above |   | KPC-0124 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-11 | 2027-01-13 | In KPC-0122 | Not required | Second of the pair. |
| 6.3 | Ripple and noise | Bench 2 | Oscilloscope | 20 MHz limit, 30 mV or better | 120 mV ÷ 4 = 30 mV | KPC-0301 | 1 | Oscilloscope, 4 ch, Tektronix MDO3024 | 200 MHz, 2.5 GS/s, 20 MHz BW limit. TekVPI probe interface | 2027-01-11 | 2027-01-13 | Bench 2 | Back 7 Jan | Cal runs out 8 Jan. Has to go on the 15 Dec pickup; the next one gets back three days after 6.3 starts. If it is late back, KPC-0302 can do 6.3 with TF-2288. |
| 6.3 | Ripple and noise | Bench 2 | Ripple fixture | 1 µF + 10 µF at the studs |   | TF-2288 | 1 | Fixture, ripple measurement | 1 µF ceramic + 10 µF tantalum on board, BNC out | 2027-01-11 | 2027-01-13 | Bench 2 | Not required |   |
| 6.3 | Ripple and noise | Bench 2 | Vin meter | Sets 36, 48, 75 V at the terminals | No tolerance given | KPC-0222 | 1 | DMM, handheld, Fluke 87V | DCV ±(0.05 % + 1 digit), 60.00 V rng 10 mV step; DC A ±(0.2 % + 4) | 2027-01-11 | 2027-01-13 | Bench 2 | 2027-07-16 |   |
| 6.4 | Load transient | Bench 2 | DC source | 48 V, 8.3 A | 360 W ÷ 0.90 ÷ 48 V = 8.3 A at the 30 A step | KPC-0102 | 1 | DC power supply, Keysight N5768A | 0-80 V, 0-19 A, 1520 W. 120/208 V 1-ph | 2027-01-14 | 2027-01-20 | Already there | Not required | Stays from 6.3. |
| 6.4 | Load transient | Bench 2 | Load mainframe | 100 Hz, 50 % duty, two modules in step |   | KPC-0122 | 1 | Electronic load mainframe, 4-slot, Chroma 6314A | Holds up to 4 modules. Two slots fitted (KPC-0123, -0124), two blanked | 2027-01-14 | 2027-01-20 | Already there | Not required |   |
| 6.4 | Load transient | Bench 2 | Load modules | 10 to 30 A, 360 W peak, 2.5 A/µs | Two × 2.5 = 5 A/µs, 600 W. Each module steps 5 to 15 A at 1.25 A/µs | KPC-0123 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-14 | 2027-01-20 | Already there | Not required | Run synchronised with KPC-0124. One module alone has the slew but not the 360 W. KPC-0121 is for static loads only. |
| 6.4 | Load transient | Bench 2 | Load modules | As line above |   | KPC-0124 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-14 | 2027-01-20 | Already there | Not required | Second of the pair. |
| 6.4 | Load transient | Bench 2 | Oscilloscope | Vout and Iout on one screen | 600 mV ÷ 4 = 150 mV | KPC-0301 | 1 | Oscilloscope, 4 ch, Tektronix MDO3024 | 200 MHz, 2.5 GS/s, 20 MHz BW limit. TekVPI probe interface | 2027-01-14 | 2027-01-20 | Already there | Back 7 Jan | Back from cal 7 Jan. Needed by 14 Jan: KPC-0302 cannot take the TekVPI current probe. |
| 6.4 | Load transient | Bench 2 | Iout probe | DC to 1 MHz or better, 30 A peak | √((10² + 30²) ÷ 2) = 22.4 A rms | KPC-0311 | 1 | Current probe, AC/DC, Tektronix TCP0030A | 30 A rms, 50 A peak pulse, DC-120 MHz. TekVPI | 2027-01-14 | 2027-01-20 | Scope drawer | 2027-02-19 | Rated 30 A rms, 50 A peak. Fits the MDO3024. |
| 6.4 | Load transient | Bench 2 | Vout probe | 10:1 passive |   | KPC-0318 | 1 | Passive probe set, 10:1, qty 4, Tektronix P6139A | 500 MHz, 300 V | 2027-01-14 | 2027-01-20 | Scope drawer | Not required | One probe from the set of four. |
| 6.4 | Load transient | Bench 2 | Vin meter | Sets 48 V at the terminals | No tolerance given | KPC-0222 | 1 | DMM, handheld, Fluke 87V | DCV ±(0.05 % + 1 digit), 60.00 V rng 10 mV step; DC A ±(0.2 % + 4) | 2027-01-14 | 2027-01-20 | Already there | 2027-07-16 |   |
| 6.5 | Inrush and start-up | Bench 2 | DC source | 75 V; 14.8 A at 36 V | 480 W ÷ 0.90 ÷ 36 V = 14.8 A. The fixture bank supplies the inrush | KPC-0102 | 1 | DC power supply, Keysight N5768A | 0-80 V, 0-19 A, 1520 W. 120/208 V 1-ph | 2027-01-21 | 2027-01-27 | Already there | Not required | Stays from 6.3. Leaves KPC-0104 free for 6.6, which overlaps. PS-118 instead if Albert picks our own supplies for 6.8. |
| 6.5 | Inrush and start-up | Bench 2 | Inrush fixture | 75 V | 10,000 µF, 100 V bank | TF-2291 | 1 | Fixture, inrush | 10,000 µF 100 V bank, contactor, 1/4 in. studs, loop for clamp-on probe | 2027-01-21 | 2027-01-27 | Rack C | Not required |   |
| 6.5 | Inrush and start-up | Bench 2 | Contactor coil supply | Coil rating not on the register |   | KPC-0110 | 1 | DC power supply, triple, Agilent E3631A | 6 V 5 A, ±25 V 1 A | 2027-01-21 | 2027-01-27 | Bench 1 | Not required | 25 V, 1 A. Earl to check the TF-2291 coil. KPC-0111 is the spare. |
| 6.5 | Inrush and start-up | Bench 2 | Load mainframe | Holds two modules |   | KPC-0122 | 1 | Electronic load mainframe, 4-slot, Chroma 6314A | Holds up to 4 modules. Two slots fitted (KPC-0123, -0124), two blanked | 2027-01-21 | 2027-01-27 | Already there | Not required |   |
| 6.5 | Inrush and start-up | Bench 2 | Load modules | 40 A, 480 W | Two × 300 W = 600 W | KPC-0123 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-21 | 2027-01-27 | Already there | Not required | Paralleled with KPC-0124. |
| 6.5 | Inrush and start-up | Bench 2 | Load modules | As line above |   | KPC-0124 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-21 | 2027-01-27 | Already there | Not required | Second of the pair. |
| 6.5 | Inrush and start-up | Bench 2 | Oscilloscope | Vin, Vout and Iin on one screen |   | KPC-0301 | 1 | Oscilloscope, 4 ch, Tektronix MDO3024 | 200 MHz, 2.5 GS/s, 20 MHz BW limit. TekVPI probe interface | 2027-01-21 | 2027-01-27 | Already there | Back 7 Jan |   |
| 6.5 | Inrush and start-up | Bench 2 | Iin probe | 60 A peak, DC to 1 MHz or better | 60 A limit at 75 V in; 40 µs pulse | PR-402 | 1 | Current probe, Tektronix TCP0150 | 150 A rms, 500 A peak, DC-20 MHz. TekVPI | 2027-01-21 | 2027-01-27 | Copper State | With rental | RENT. KPC-0311 stops at 50 A peak and KPC-0312 at 100 kHz. Fits the MDO3024; the Keysight probe PR-405 does not. |
| 6.5 | Inrush and start-up | Bench 2 | Vin probe | 75 V, isolated from the Vout ground | ±130 V range | KPC-0315 | 1 | Differential probe, HV, Tektronix P5200A | DC-50 MHz, ±130 V / ±1300 V. BNC, own supply | 2027-01-21 | 2027-01-27 | Scope drawer | 2027-04-30 | Input and output are isolated. Two grounded probes would tie them together. |
| 6.5 | Inrush and start-up | Bench 2 | Vout probe | 10:1 passive | 0.6 V overshoot ÷ 4 = 0.15 V | KPC-0318 | 1 | Passive probe set, 10:1, qty 4, Tektronix P6139A | 500 MHz, 300 V | 2027-01-21 | 2027-01-27 | Already there | Not required | One probe from the set of four. Use scope offset to see 12.6 V clearly. |
| 6.5 | Inrush and start-up | Bench 2 | Vin meter | Sets 36, 48, 75 V before switch-on | No tolerance given | KPC-0222 | 1 | DMM, handheld, Fluke 87V | DCV ±(0.05 % + 1 digit), 60.00 V rng 10 mV step; DC A ±(0.2 % + 4) | 2027-01-21 | 2027-01-27 | Already there | 2027-07-16 |   |
| 6.6 | Current limit and short | Bench 1 | DC source | 75 V; 20.0 A at 36 V | 54 A × 12 V = 648 W; ÷ 0.90 ÷ 36 V = 20.0 A | KPC-0104 | 1 | DC power supply, Sorensen DCS80-37E | 0-80 V, 0-37 A, 3 kW. 208 V 1-ph | 2027-01-25 | 2027-01-29 | Already there | Not required | KPC-0102 stops at 19 A, hence the bench swap. If Bench 1 has no 208 V, see the fallback on tab 5, section I. PS-131 instead if Albert picks our own supplies for 6.8. |
| 6.6 | Current limit and short | Bench 1 | Load | 54 A, 648 W | 54 A × 12 V = 648 W | KPC-0121 | 1 | Electronic load, DC, B&amp;K Precision 8514 | 0-120 V, 0-240 A, 1200 W. Readback ±(0.1 % + 0.1 % FS) | 2027-01-25 | 2027-01-29 | Already there | Not required | The Chroma pair stops at 600 W. |
| 6.6 | Current limit and short | Bench 1 | Iout shunt | 1.25 A or better at 54 A | ±5 A band ÷ 4 = 1.25 A. Shunt gives 0.14 A | KPC-0233 | 1 | Current shunt, 100 A / 100 mV, Empro HA-100-100 | ±0.25 % | 2027-01-25 | 2027-01-29 | Already there | 2027-03-19 | 54 A is over the 50 A shunt. |
| 6.6 | Current limit and short | Bench 1 | Iout meter (shunt) | 6.5 digit | 54 mV on 100 mV range | KPC-0210 | 1 | DMM, 6.5 digit, Keysight 34465A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0040 % + 0.0006 %). Ext trigger | 2027-01-25 | 2027-01-29 | Already there | 2027-08-14 |   |
| 6.6 | Current limit and short | Bench 1 | Vout meter | DC volts |   | KPC-0211 | 1 | DMM, 6.5 digit, HP 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-25 | 2027-01-29 | Already there | 2027-05-21 |   |
| 6.6 | Current limit and short | Bench 1 | Vin meter | Sets 36, 48, 75 V at the terminals | No tolerance given | KPC-0221 | 1 | DMM, handheld, Fluke 87V | DCV ±(0.05 % + 1 digit), 60.00 V rng 10 mV step; DC A ±(0.2 % + 4) | 2027-01-25 | 2027-01-29 | Bench 1 | 2027-07-16 |   |
| 6.6 | Current limit and short | Bench 1 | Oscilloscope | Vout through the short and a 2 s recovery |   | KPC-0302 | 1 | Oscilloscope, 4 ch, Tektronix TDS2014B | 100 MHz, 1 GS/s, 20 MHz BW limit. BNC probes only | 2027-01-25 | 2027-01-29 | Bench 1 | 2027-04-09 | The MDO3024 is on Bench 2 in 6.5. Also the stand-in for 6.3 if KPC-0301 is late from cal; hold it 11 to 13 Jan too. |
| 6.6 | Current limit and short | Bench 1 | Vout probe | 10:1 passive |   | KPC-0318 | 1 | Passive probe set, 10:1, qty 4, Tektronix P6139A | 500 MHz, 300 V | 2027-01-25 | 2027-01-29 | Scope drawer | Not required | Second probe from the set; 6.5 has one on the same days. |
| 6.6 | Current limit and short | Bench 1 | Shorting contactor | 54 A, 60 s | Rated 200 A | TF-2230 | 1 | Fixture, shorting contactor | 200 A, 24 V coil | 2027-01-25 | 2027-01-29 | Rack C | Not required |   |
| 6.6 | Current limit and short | Bench 1 | Contactor coil supply | 24 V | Set 24 V | KPC-0109 | 1 | DC power supply, bench, Agilent E3632A | 0-15 V 7 A / 0-30 V 4 A | 2027-01-25 | 2027-01-29 | Bench 2 | Not required | 30 V range gives 4 A. The E3631A gives only 1 A and the coil current is not on the register. |
| 6.7 | UV and OV shutdown | Bench 2 | DC source | 85 V, 1.7 A | 48 W ÷ 0.90 ÷ 32 V = 1.7 A. OVP trips anywhere up to 82 V | KPC-0107 | 1 | DC power supply, autoranging, HP 6035A | 0-500 V, 0-5 A, 1 kW max. 120 V | 2027-01-28 | 2027-01-29 | Rack C | Not required | Our 80 V supplies cannot reach the trip point. This one goes to 500 V: set its over-voltage trip just above 85 V before connecting a unit. Hold 10 to 12 Feb too, for the late 6.7 runs. |
| 6.7 | UV and OV shutdown | Bench 2 | Load mainframe | Holds one module |   | KPC-0122 | 1 | Electronic load mainframe, 4-slot, Chroma 6314A | Holds up to 4 modules. Two slots fitted (KPC-0123, -0124), two blanked | 2027-01-28 | 2027-01-29 | Already there | Not required | Hold 10 to 12 Feb too, for the late 6.7 runs. |
| 6.7 | UV and OV shutdown | Bench 2 | Load module | 4 A, 48 W | 4 A × 12 V = 48 W | KPC-0123 | 1 | Electronic load module, Chroma 63103A | 0-80 V, 0-60 A, 300 W. Slew to 2.5 A/µs | 2027-01-28 | 2027-01-29 | Already there | Not required | One module is enough. Hold 10 to 12 Feb too, for the late 6.7 runs. |
| 6.7 | UV and OV shutdown | Bench 2 | Vin meter | 0.25 V or better | Tightest band ±1 V ÷ 4 = 0.25 V. Meter gives 0.004 V | KPC-0212 | 1 | DMM, 6.5 digit, Agilent 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-28 | 2027-01-29 | Bench 1 | 2027-03-12 | Moves from Bench 1 after 6.2. Hold 10 to 12 Feb too, for the late 6.7 runs. |
| 6.7 | UV and OV shutdown | Bench 2 | Vout meter | DC volts |   | KPC-0214 | 1 | DMM, 6.5 digit, Agilent 34401A | 100 mV: ±(0.0050 % + 0.0035 % range). 100 V: ±(0.0045 % + 0.0006 %). Ext trigger | 2027-01-28 | 2027-01-29 | Bench 1 | Back 7 Jan | Moves from Bench 1 after 6.2. Hold 10 to 12 Feb too, for the late 6.7 runs. |
| 6.8 | Temperature and thermal map | Chamber area | Chamber | -40 to +70 °C; four units with 4 in. clear air; 213 W live heat | Two units a shelf: 27 × 20 in. on 30 × 30. Heat 4 × 53.3 W = 213 W against 500 W | KPC-0341 | 1 | Temperature chamber, Thermotron S-16 | -70 to +180 °C. Inside 30 W x 30 D x 30 H in. Two shelves, 4 in. port. Live load 500 W at -40 °C | 2027-01-25 | 2027-02-05 | Chamber area | 2027-05-05 | Booked to SPR-900 until Fri 22 Jan, so no spare day before 6.8. The TJR is too small. |

… (18 more rows in the original file)

**Sheet: 2 Calibration**

| DVT-1187-EQ  2. Calibration |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For Earl: give Saguaro Metrology the six asset numbers below on Monday 14 December. All six go on the Tuesday 15 December pickup and are back Thursday 7 January. |   |   |   |   |   |   |   |   |   |   |
| Asset no. | Item | Make and model | Serial | Cal due | Pickup | Back on our dock | First needed | Last day used | Last pickup that still works | Why it goes |
| KPC-0301 | Oscilloscope, 4 ch | Tektronix MDO3024 | C021847 | 2027-01-08 | 2026-12-15 | 2027-01-07 | 2027-01-11 | 2027-01-27 | 15 December only | Due before 6.3 starts. Used in 6.3, 6.4 and 6.5. The 22 December pickup gets back 14 January, too late. If it is late back, KPC-0302 can do 6.3 with TF-2288 (20 MHz limit, BNC, in cal to 9 April, not used until 25 January). 6.4 still needs KPC-0301 by 14 January for the TekVPI current probe. |
| KPC-0351 | Hipot tester, AC/DC | Associated Research 3765 | 1052218 | 2026-12-18 | 2026-12-15 | 2027-01-07 | 2027-02-08 | 2027-02-09 | 5 January | Due 18 December. Used in 6.9. |
| KPC-0214 | DMM, 6.5 digit | Agilent 34401A | MY45023308 | 2027-01-15 | 2026-12-15 | 2027-01-07 | 2027-01-19 | 2027-01-29 | 22 December | Due four days before 6.2. Fourth triggered 6.5-digit meter for 6.2, then Vout in 6.7. Held to 12 February if EV-01 to EV-04 run 6.7 late. |
| KPC-0330 | Data logger mainframe, 3-slot | Agilent 34970A | MY44019902 | 2027-01-29 | 2026-12-15 | 2027-01-07 | 2027-01-25 | 2027-02-05 | 5 January | Due in the middle of 6.8. Send with both modules fitted: the three are calibrated as a set. |
| KPC-0331 | Logger module, 20 ch | Agilent 34901A | MY41118830 | 2027-01-29 | 2026-12-15 | 2027-01-07 | 2027-01-25 | 2027-02-05 | 5 January | In KPC-0330. |
| KPC-0332 | Logger module, 20 ch | Agilent 34901A | MY41118847 | 2027-01-29 | 2026-12-15 | 2027-01-07 | 2027-01-25 | 2027-02-05 | 5 January | In KPC-0330. |
| Pickup dates |   |   |   |   |   |   |   |   |   |   |
| Ten working days after the pickup day. Saguaro is closed 24 December to 1 January, so those days do not count. |   |   |   |   |   |   |   |   |   |   |
| Pickup | List due | Back | Note |   |   |   |   |   |   |   |
| 2026-12-15 | 2026-12-14 | 2027-01-07 | One clear working day (Fri 8 Jan) before 6.3 |   |   |   |   |   |   |   |
| 2026-12-22 | 2026-12-21 | 2027-01-14 |   |   |   |   |   |   |   |   |
| 2027-01-05 | 2027-01-04 | 2027-01-19 | 20 Jan if 18 Jan is skipped |   |   |   |   |   |   |   |
| Not going out |   |   |   |   |   |   |   |   |   |   |
| Every other recording instrument on tab 1 stays in calibration past its last day. The closest ones, and three you might expect to see above: |   |   |   |   |   |   |   |   |   |   |
| Asset no. | Item | Make and model | Serial | Cal due | Last day used | Reason |   |   |   |   |
| KPC-0231 | Current shunt, 20 A / 100 mV | Empro HA-20-100 | E20-07 | 2026-11-30 | Not used | Past due. KPC-0232 does the input current in 6.2 within the ±0.5 % limit, so nothing in this plan needs the 20 A shunt. |   |   |   |   |
| KPC-0213 | DMM, 6.5 digit | Agilent 34401A | MY41010561 | 2026-09-03 | Not used | Dead display, at repair. Not coming back in time. |   |   |   |   |
| KPC-0362 | LISN, two-line | EMCO 3810/2 | 9904-1866 | 2027-03-31 | Not used | In calibration, but 10 A is too small for 6.10. The rental replaces it. |   |   |   |   |
| KPC-0371 | Function generator | Agilent 33220A | MY44035581 | 2027-02-11 | 2027-01-22 | Trigger only. In calibration anyway. |   |   |   |   |
| KPC-0311 | Current probe, AC/DC | Tektronix TCP0030A | B021190 | 2027-02-19 | 2027-01-20 | In calibration through 6.4. |   |   |   |   |
| KPC-0212 | DMM, 6.5 digit | Agilent 34401A | MY41010554 | 2027-03-12 | 2027-01-29 | In calibration through 6.7. Still good if the late 6.7 runs go to 12 February. |   |   |   |   |
| KPC-0233 | Current shunt, 100 A / 100 mV | Empro HA-100-100 | E100-02 | 2027-03-19 | 2027-01-29 | In calibration through 6.6. |   |   |   |   |
| KPC-0361 | EMC analyzer | Agilent E7402A | US40240088 | 2027-03-31 | 2027-02-12 | In calibration through 6.10. KPC-0363 has the same due date. |   |   |   |   |

**Sheet: 3 Rentals**

| DVT-1187-EQ  3. Rentals |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For Rosemary: order from Copper State Instrument Rental, 2240 W. Alameda Drive, Tempe. Account 40718, rate sheet CS-27Q1. Wait for the two answers under the table, then place the order by Friday 18 December; after that stock is not held, and they close 24 December to 3 January. |   |   |   |   |   |   |   |   |   |   |   |
| Deliver to Tunde Franklin in the lab, Flagstaff. Each item arrives one working day before its test and ships back on the last test day. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Qty | Test | Deliver | Rental starts | Ship back | Days | Weeks | Rate per week each | Cost | Why this one |
| PR-402 | Current probe, Tektronix TCP0150. 150 A rms, 500 A peak, DC-20 MHz. TekVPI | 1 | 6.5 | 2027-01-20 | 2027-01-21 | 2027-01-27 | 7 | 1 | 190 | 190 | 60 A inrush peak at 1 MHz or better. Ours stop at 50 A, or at 100 kHz. |
| PS-131 | DC power supply, TDK-Lambda GEN80-42. 80 V, 42 A, 3.3 kW. 208 V 1-ph, 30 A plug | 2 | 6.8 | 2027-01-22 | 2027-01-23 | 2027-02-05 | 14 | 2 | 285 | 1140 | WAIT for Albert's choice, see below. Lowest-cost rental that runs from the two 208 V single-phase outlets. PS-140 is three-phase and cannot be plugged in. Have Copper State confirm the plug fits a 208 V 30 A single-phase receptacle. |
| EL-210 | Electronic load mainframe, Chroma 6314A. 4 slots. 120 V 1-ph | 1 | 6.8 | 2027-01-22 | 2027-01-23 | 2027-02-05 | 14 | 2 | 140 | 280 | Mainframe for the four EL-212 modules. Runs on 120 V. Ask for the modules fitted. |
| EL-212 | Electronic load module, Chroma 63106A. 80 V, 120 A, 600 W. One slot | 4 | 6.8 | 2027-01-22 | 2027-01-23 | 2027-02-05 | 14 | 2 | 95 | 760 | One 600 W module per unit at 480 W. EL-211 is cheaper but only 300 W; two per unit would cost more and need a second mainframe. |
| DL-525 | Logger module, Agilent 34901A. 20 channels, for 34970A / 34972A | 1 | 6.8 | 2027-01-22 | 2027-01-23 | 2027-02-05 | 14 | 2 | 40 | 80 | Third module for our own logger KPC-0330. Not DL-521, which does not fit it. |
| EM-610 | Two-line LISN, ETS-Lindgren 3816/2. 50 µH, 9 kHz-30 MHz, 16 A AC/DC | 1 | 6.10 | 2027-02-05 | 2027-02-06 | 2027-02-12 | 7 | 1 | 165 | 165 | 11.1 A input current. Ours is rated 10 A. EM-612 is \$75 a week more. |
| Total | Before freight and tax |   |   |   |   |   |   |   |   | 2615 | Freight both ways is billed at cost and is not on the rate sheet. Ask for a figure when you order. |
| Wait for two answers, both due by the end of Thursday 17 December |   |   |   |   |   |   |   |   |   |   |   |
| 1. Albert: rent both supplies for 6.8, or use our own? If he picks our own, order the second table in place of the PS-131 line. If he has not answered by then, order the first table as it stands. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Earl: is there a 208 V outlet at Bench 1 (30 A single-phase for PS-131)? If not, and you are ordering the first table, add one PS-118 for 6.6 (deliver Fri 22 January, ship back Fri 29 January, 1 week, \$160; new total \$2,775). If you are ordering the second table, change its PS-131 to two PS-118 … |   |   |   |   |   |   |   |   |   |   |   |
| Order only if Albert picks our own supplies for 6.8: leave out the PS-131 line above and order these three instead |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Qty | Test | Deliver | Rental starts | Ship back | Days | Weeks | Rate per week each | Cost | Why this one |
| PS-118 | DC power supply, Keysight N5768A. 80 V, 19 A, 1.5 kW. 120/208 V 1-ph | 1 | 6.5 | 2027-01-20 | 2027-01-21 | 2027-01-27 | 7 | 1 | 160 | 160 | Takes over from KPC-0102 on Bench 2. 14.8 A needed. Comes and goes with PR-402. |
| PS-118 | DC power supply, Keysight N5768A. 80 V, 19 A, 1.5 kW. 120/208 V 1-ph | 1 | 6.8 | 2027-01-22 | 2027-01-23 | 2027-02-05 | 14 | 2 | 160 | 320 | Feeds the fourth unit. KPC-0104 feeds two units and KPC-0102 one. |
| PS-131 | DC power supply, TDK-Lambda GEN80-42. 80 V, 42 A, 3.3 kW. 208 V 1-ph, 30 A plug | 1 | 6.6 | 2027-01-22 | 2027-01-23 | 2027-01-29 | 7 | 1 | 285 | 285 | Takes over from KPC-0104 on Bench 1. 20.0 A needed. Needs a 208 V 30 A outlet at Bench 1. One extra return shipment, 29 January. |
| Subtotal | In place of \$1,140 for the two PS-131 |   |   |   |   |   |   |   |   | 765 |   |
| New total | All rentals, before freight and tax |   |   |   |   |   |   |   |   | 2240 | \$375 less than the first table, before the extra return shipment. |
| Both tables |   |   |   |   |   |   |   |   |   |   |   |
| Weeks are seven calendar days from the day after delivery; part weeks count as full. All the rentals fall on exact weeks (7 or 14 days), so a day late back adds a full week. |   |   |   |   |   |   |   |   |   |   |   |
| The four-week rate is three times the weekly rate, so weekly is cheaper for everything here. |   |   |   |   |   |   |   |   |   |   |   |
| The first table means three deliveries, 20 January, 22 January and 5 February, and three returns, 27 January, 5 February and 12 February. On 5 February the LISN arrives as the chamber set leaves. The second table adds a return on 29 January. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Chamber hook-up**

| DVT-1187-EQ  4. Chamber hook-up materials (test 6.8) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Rosemary: order the five lines in the first table on Monday 14 December. For Earl: the second table is the full set, with what to pull from each bin. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To buy |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Supplier | Short by | Packs to buy | Pack size | Unit | Pack price | Cost | Lead days | Arrives |   |   | Note |
| WS-06-RD | Wire, silicone, 6 AWG, 200C, red | Mogollon Wire &amp; Cable | 22.8 | 1 | 25 | ft | 61.25 | 61.25 | 5 | 2026-12-21 |   |   |   |
| WS-10-BK | Wire, silicone, 10 AWG, 200C, black | Mogollon Wire &amp; Cable | 34.8 | 2 | 25 | ft | 29.75 | 59.5 | 5 | 2026-12-21 |   |   |   |
| LG-10-25 | Ring lug, crimp, 12-10 AWG, 1/4 in. | Elden Electrical Supply | 3 | 1 | 25 | ea | 14.5 | 14.5 | 3 | 2026-12-17 |   |   |   |
| TW-T24S-500 | T/C wire, type T, 24 AWG, PFA, special limits (+/-0.5 C), 500 ft spool | Desert Thermal Supply | 520 | 1 | 500 | ft | 465 | 465 | 7 | 2026-12-23 |   |   | One 500 ft and one 100 ft spool cover the 520 ft short for \$583. Six 100 ft spools are \$708; one 1000 ft is \$840. |
| TW-T24S-100 | T/C wire, type T, 24 AWG, PFA, special limits (+/-0.5 C), 100 ft spool | Desert Thermal Supply | 20 | 1 | 100 | ft | 118 | 118 | 7 | 2026-12-23 |   |   | With the 500 ft spool. |
| Total | Before freight and tax |   |   |   |   |   |   | 718.25 |   |   |   |   | Arrival dates assume an order on 14 December and lead days counted as working days. |
| Full quantities and stock |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Counts come from Appendix B: 4 units, 12 ft one way for every run, 10 % added to wire and lugs only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Used for | How it is counted | Base quantity | With 10 % | Unit | On hand | Allocated | Free | Short | Pull from stock | Bin | Note |
| WS-06-RD | Wire, silicone, 6 AWG, 200C, red | Output leads, positive | 4 units × 12 ft | 48 | 52.8 | ft | 30 | 0 | 30 | 22.8 | 30 | W-04 | 40 A: 6 AWG drops 0.38 V (0.47 V hot). 8 AWG drops 0.60 V, over the 0.5 V limit. |
| WS-06-BK | Wire, silicone, 6 AWG, 200C, black | Output leads, negative | 4 units × 12 ft | 48 | 52.8 | ft | 75 | 0 | 75 | 0 | 52.8 | W-04 |   |
| WS-10-RD | Wire, silicone, 10 AWG, 200C, red | Input leads, positive | 4 units × 12 ft | 48 | 52.8 | ft | 60 | 0 | 60 | 0 | 52.8 | W-05 | 14.8 A: 10 AWG drops 0.36 V (0.44 V hot). 12 AWG drops 0.56 V, over the limit. |
| WS-10-BK | Wire, silicone, 10 AWG, 200C, black | Input leads, negative | 4 units × 12 ft | 48 | 52.8 | ft | 43 | 25 | 18 | 34.8 | 18 | W-05 | 43 ft on the shelf but 25 ft is allocated to another job. |
| LG-06-25 | Ring lug, crimp, 6 AWG, 1/4 in. | Output leads, both ends | 4 units × 2 leads × 2 ends | 16 | 18 | ea | 34 | 0 | 34 | 0 | 18 | H-11 |   |
| LG-10-10 | Ring lug, crimp, 12-10 AWG, #10 | Input leads, unit end | 4 units × 2 leads | 8 | 9 | ea | 46 | 0 | 46 | 0 | 9 | H-11 |   |
| LG-10-25 | Ring lug, crimp, 12-10 AWG, 1/4 in. | Input leads, source end | 4 units × 2 leads | 8 | 9 | ea | 6 | 0 | 6 | 3 | 6 | H-11 |   |
| FU-KLKD-20 | Fuse, midget 10x38, 20 A, 600 V AC/DC, fast | Input fuse, one per unit plus one spare each | 4 units × 2 | 8 | 8 | ea | 13 | 0 | 13 | 0 | 8 | H-14 | 600 V DC. Not the ATO blade fuses: those are rated 32 V. |
| FH-1038-IL | Fuse holder, in-line, 10x38 midget, 30 A, 600 V, 14-8 AWG | Holder for each input fuse | 4 units × 1 | 4 | 4 | ea | 5 | 0 | 5 | 0 | 4 | H-14 | Takes 14-8 AWG. Fit at the source end, outside the chamber. |
| WT-22-TP | Wire, twisted pair, 22 AWG, PTFE, wht/blu | Vin and Vout sense leads | 4 units × 2 pairs × 12 ft | 96 | 105.6 | ft | 310 | 0 | 310 | 0 | 105.6 | W-07 |   |
| TW-T24S-R | T/C wire, type T, 24 AWG, PFA, special limits (+/-0.5 C), open spool | Thermocouples: 12 a unit plus 2 chamber air | (4 × 12 + 2) runs × 12 ft | 600 | 660 | ft | 140 | 0 | 140 | 520 | 140 | W-10 | Type T special limits: ±1.1 °C with the logger. The 800 ft of type K in stock gives ±2.4 °C, over the ±2.0 °C limit. |
| AD-TCE-50 | Epoxy, thermally conductive, 2-part, 50 mL cartridge | Bonding the thermocouple beads | 44 bonded beads × about 0.5 mL = 22 mL | 1 | 1 | ea | 2 | 0 | 2 | 0 | 1 | C-02 | Location 12 and the chamber air pair hang free. The 0.5 mL is an estimate; the second cartridge in stock is cover. |
| TP-KAP-05 | Tape, polyimide, 1/2 in. x 36 yd | Strain relief for thermocouples | 1 roll | 1 | 1 | roll | 7 | 0 | 7 | 0 | 1 | C-02 | Not in Appendix B; added for a tidy build. From stock. |
| HS-050-RD | Heat shrink, 1/2 in., red, 4 ft | Lug barrels, positive | 17 lugs × 2 in., 4 ft lengths | 1 | 1 | ea | 15 | 0 | 15 | 0 | 1 | H-17 | Not in Appendix B. From stock. |
| HS-050-BK | Heat shrink, 1/2 in., black, 4 ft | Lug barrels, negative | 17 lugs × 2 in., 4 ft lengths | 1 | 1 | ea | 18 | 0 | 18 | 0 | 1 | H-17 | Not in Appendix B. From stock. |
| CT-08-NT | Cable tie, 8 in., nylon, natural | Bundling | 1 bag | 1 | 1 | bag | 6 | 0 | 6 | 0 | 1 | H-18 | Not in Appendix B. From stock. |
| SF-PUTTY | Chamber port plug, silicone foam, 4 in. | Seals the 4 in. port around the bundle | 1 | 1 | 1 | ea | 3 | 0 | 3 | 0 | 1 | C-05 | Not in Appendix B. From stock. |
| Before 25 January |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples have to be welded and bonded to EV-01 to EV-04 before 6.8. Those units are also in 6.1 to 6.4, so run them first there. The wire needs to be here before the holiday. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The plan calls for welded beads. There is no thermocouple welder on the asset register; Earl to confirm we have one. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock figures are from the 10 December extract. Ask the stockroom to allocate these quantities to DVT-1187 now. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead lengths: 30 ft of red 6 AWG plus the new 25 ft cuts into four 12 ft leads. 18 ft of black 10 AWG plus two 25 ft packs cuts into five. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5 Sizing**

| DVT-1187-EQ  5. Sizing |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Workings for tabs 1 to 4. Formulas are live. Lowest efficiency used throughout is 90 % (plan section 4). Grey lines are options that were checked and not used. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Source current |   |   |   |   |   |   |   |   |   |   |   |   |
| Watts in = volts out × amps out × units ÷ 0.90. Amps in = watts in ÷ lowest input voltage. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Units on the source | Lowest Vin | Highest Vin | Vout | Amps out per unit | Watts in | Amps in | Amps in at 75 V or top | Source | Its volts | Its amps | Does it do the job? |
| 6.1, 6.2 | 1 | 36 | 75 | 12 | 40 | 533.333 | 14.8148 | 7.1111 | KPC-0104 | 80 | 37 | Yes |
| 6.3, 6.5 | 1 | 36 | 75 | 12 | 40 | 533.333 | 14.8148 | 7.1111 | KPC-0102 | 80 | 19 | Yes |
| 6.4 | 1 | 48 | 48 | 12 | 30 | 400 | 8.3333 | 8.3333 | KPC-0102 | 80 | 19 | Yes |
| 6.6 | 1 | 36 | 75 | 12 | 54 | 720 | 20 | 9.6 | KPC-0104 | 80 | 37 | Yes |
| 6.6 | 1 | 36 | 75 | 12 | 54 | 720 | 20 | 9.6 | KPC-0102 | 80 | 19 | No |
| 6.7 | 1 | 32 | 85 | 12 | 4 | 53.3333 | 1.6667 | 0.6275 | KPC-0107 | 500 | 5 | Yes |
| 6.7 | 1 | 32 | 85 | 12 | 4 | 53.3333 | 1.6667 | 0.6275 | KPC-0104 | 80 | 37 | No |
| 6.8 | 2 | 36 | 75 | 12 | 40 | 1066.67 | 29.6296 | 14.2222 | PS-131, each of two | 80 | 42 | Yes |
| 6.10 | 1 | 48 | 48 | 12 | 40 | 533.333 | 11.1111 | 11.1111 | KPC-0102 | 80 | 19 | Yes |
| B. Loads |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Load | Amps | Volts | Watts | A/µs needed | Its amps | Its watts | Its A/µs | Does it do the job? |   |   |   |
| 6.1, 6.2 | KPC-0121 | 40 | 12 | 480 | Static | 240 | 1200 | Static | Yes |   |   |   |
| 6.3, 6.5 | KPC-0123 + -0124 | 40 | 12 | 480 | Static | 120 | 600 | 5 | Yes |   |   |   |
| 6.4 | KPC-0123 + -0124 | 30 | 12 | 360 | 2.5 | 120 | 600 | 5 | Yes |   |   |   |
| 6.4 | KPC-0123 alone | 30 | 12 | 360 | 2.5 | 60 | 300 | 2.5 | No |   |   |   |
| 6.6 | KPC-0121 | 54 | 12 | 648 | Static | 240 | 1200 | Static | Yes |   |   |   |
| 6.6 | KPC-0123 + -0124 | 54 | 12 | 648 | Static | 120 | 600 | 5 | No |   |   |   |
| 6.7 | KPC-0123 | 4 | 12 | 48 | Static | 60 | 300 | 2.5 | Yes |   |   |   |
| 6.8, each unit | EL-212 | 40 | 12 | 480 | Static | 120 | 600 | 5 | Yes |   |   |   |
| 6.8, each unit | EL-211 | 40 | 12 | 480 | Static | 60 | 300 | 2.5 | No |   |   |   |
| 6.10 | TF-2204, 0.30 Ω | 40 | 12 | 480 | Static | 40 | 600 | Static | Yes |   |   |   |
| C. Meter accuracy against one quarter of the tolerance |   |   |   |   |   |   |   |   |   |   |   |   |
| Meter error = % of reading + % of range (or one digit). |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | What is checked | Tolerance ± | Allowed ± | Unit | Reading | % of reading | Range or digit part | Error ± | Meter | Does it do the job? |   |   |
| 6.1 | Line regulation, 0.1 % of 12 V | 12 | 3 | mV | 12000 | 0.004 | 0.6 | 1.08 | KPC-0210 | Yes |   |   |
| 6.1 | Line regulation, two-reading difference | 12 | 3 | mV | 12000 | 0.0057 | 0.8485 | 1.5325 | KPC-0210 | Yes |   |   |
| 6.1 | Line regulation, 0.1 % of 12 V | 12 | 3 | mV | 12000 | 0.05 | 10 | 16 | Fluke 87V | No |   |   |
| 6.6 | Output limit 44 to 54 A | 5 | 1.25 | A | 54 | 0.255 | 0.0035 | 0.1412 | KPC-0233 + -0210 | Yes |   |   |
| 6.7 | UV shutdown 33 to 35 V | 1000 | 250 | mV | 35000 | 0.0045 | 0.6 | 2.175 | KPC-0212 | Yes |   |   |
| 6.7 | OV shutdown 78 to 82 V | 2000 | 500 | mV | 82000 | 0.0045 | 0.6 | 4.29 | KPC-0212 | Yes |   |   |
| D. Efficiency uncertainty, test 6.2 (limit ±0.5 % of value) |   |   |   |   |   |   |   |   |   |   |   |   |
| Both shunts are 1 mV/A, ±0.25 %. 34401A figures used for all four meters. Input current is taken at 100 % efficiency, which gives the smallest shunt signal and so the worst case. All columns from Iin meter on are % of reading. |   |   |   |   |   |   |   |   |   |   |   |   |
| Vin | Iout | Iin at 100 % | Input shunt | Iin meter | Output shunt | Iout meter | Vin meter | Vout meter | Combined, RSS | Within 0.5 %? |   |   |
| 36 | 10 | 3.3333 | 0.25 | 0.11 | 0.25 | 0.04 | 0.0062 | 0.0095 | 0.3726 | Yes |   |   |
| 36 | 20 | 6.6667 | 0.25 | 0.0575 | 0.25 | 0.0225 | 0.0062 | 0.0095 | 0.3591 | Yes |   |   |
| 36 | 30 | 10 | 0.25 | 0.04 | 0.25 | 0.0167 | 0.0062 | 0.0095 | 0.3564 | Yes |   |   |
| 36 | 40 | 13.3333 | 0.25 | 0.0312 | 0.25 | 0.0138 | 0.0062 | 0.0095 | 0.3554 | Yes |   |   |
| 48 | 10 | 2.5 | 0.25 | 0.145 | 0.25 | 0.04 | 0.0057 | 0.0095 | 0.3844 | Yes |   |   |
| 48 | 20 | 5 | 0.25 | 0.075 | 0.25 | 0.0225 | 0.0057 | 0.0095 | 0.3623 | Yes |   |   |
| 48 | 30 | 7.5 | 0.25 | 0.0517 | 0.25 | 0.0167 | 0.0057 | 0.0095 | 0.3579 | Yes |   |   |
| 48 | 40 | 10 | 0.25 | 0.04 | 0.25 | 0.0138 | 0.0057 | 0.0095 | 0.3562 | Yes |   |   |
| 75 | 10 | 1.6 | 0.25 | 0.2238 | 0.25 | 0.04 | 0.0053 | 0.0095 | 0.4205 | Yes |   |   |
| 75 | 20 | 3.2 | 0.25 | 0.1144 | 0.25 | 0.0225 | 0.0053 | 0.0095 | 0.3724 | Yes |   |   |
| 75 | 30 | 4.8 | 0.25 | 0.0779 | 0.25 | 0.0167 | 0.0053 | 0.0095 | 0.3626 | Yes |   |   |
| 75 | 40 | 6.4 | 0.25 | 0.0597 | 0.25 | 0.0138 | 0.0053 | 0.0095 | 0.359 | Yes |   |   |
| Worst point |   |   |   |   |   |   |   |   | 0.4205 | Yes |   |   |
| E. Probes and LISN |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Needed | Amps | Bandwidth, MHz | Item | Its amps | Its MHz | Does it do the job? |   |   |   |   |   |
| 6.4 | Peak of step | 30 | 1 | KPC-0311 | 50 | 120 | Yes |   |   |   |   |   |
| 6.4 | RMS of step | 22.3607 | 1 | KPC-0311 | 30 | 120 | Yes |   |   |   |   |   |
| 6.5 | Inrush peak | 60 | 1 | PR-402 | 500 | 20 | Yes |   |   |   |   |   |
| 6.5 | Inrush peak | 60 | 1 | KPC-0311 | 50 | 120 | No |   |   |   |   |   |
| 6.5 | Inrush peak | 60 | 1 | KPC-0312 | 100 | 0.1 | No |   |   |   |   |   |
| 6.10 | LISN, 90 % efficiency | 11.1111 | 30 | EM-610 | 16 | 30 | Yes |   |   |   |   |   |
| 6.10 | LISN, 92 % efficiency | 10.8696 | 30 | KPC-0362 | 10 | 30 | No |   |   |   |   |   |

… (37 more rows in the original file)
