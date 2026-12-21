# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HFS-014\_cover\_memo.docx

[Open the file](output/HFS-014_cover_memo.docx) · Word document, 39 KB

#### Memo: HFS-014 Rev A, what to sign before Monday

**To:** Andrea Salazar, Vernon Freeman **From:** Hardware engineering **Date:** Friday 21 August 2026

The spec is ready to sign. Writing it turned up two faults in Rev B as approved, and both are fixed by resistor values at no cost. The pack thermistor should come back into Rev B. We do not need the oven oscillator. We cannot promise 1 frame in 24 hours. **Please decide these five by Sunday 23 August.**

|     | **Decision**                                           | **Why**                                                                                                                                                                                                     | **Cost**                                                                                               | **Recommend**                                                                 |
|-----|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| 1   | **ECO-013.** R44 to 332 Ω                              | Sync is half level into a 75 Ω camera or DA: 0.30 Vpp, not 0.60. The EVT reading had no 75 Ω load on it.                                                                                                    | \$0, 0 days                                                                                            | **Sign**                                                                      |
| 2   | **ECO-014.** R36 to 2.20 kΩ                            | The pin ECO-009 gave the timecode mute has a pull-up at reset. TC OUT would jump about 0.5 V at every power-on, reset and update. Limit is 50 mV.                                                           | \$0, 0 days. 20 min of run time                                                                        | **Sign**                                                                      |
| 3   | **ECO-006.** Reopen: R12 in, R11 out, 3-wire packs     | Units charge overnight, switched off, in a truck. Rev B as approved charges at any temperature. The pack allows 0 to 45 °C only. Firmware cannot help when the unit is off.                                 | \$0.55 a unit, plus an order of 50 packs or more (no price on file). Ordered Monday, they land 28 Sept | **Sign, and order Monday**                                                    |
| 4   | **ECO-010.** Oven oscillator                           | Timecode walks because two firmware numbers are rounded. They predict 92.07 ms a day and Carol measured 92.07. The oven would cut run time to about 12 h, take up to 3 min to start, and need a new layout. | Saves \$41.60 a unit, \$1,664 on 40, and the October date                                              | **Reject**                                                                    |
| 5   | **Drift figure for Magnolia,** and PRD TIM-1 and TIM-2 | Worst case is 7 to 9 frames apart after 24 h, mostly from a year of crystal ageing. The oven would not reach 1 frame either. At 23.98 and 29.97 NDF, timecode cannot follow the clock on any box.           | \$0. A yearly trim, as they do now                                                                     | **Print "3 frames after 8 hours, trimmed within 12 months".** Tell her Monday |

**If you refuse 3,** the spec must say PWR-3 is not met and the box needs a charging warning. If the packs slip, boards built for them will not charge the 60 two-wire packs until two resistors are changed by hand.

**For Vernon: 20 hours.** It holds to about 150 charge cycles. At 300 cycles expect about 19 h. Magnolia has been told 20, so tell them this too.

**What could still stop 5 October**

- **FCC emissions test has not been run or booked.** It is needed before we ship, and so is a Bluetooth SIG listing. We have no quotes for either. Please book the lab for the week of 14 September.

- **ESD and drop have not been run.** The LEMO, BNC, encoder and power button have no ESD parts, and adding them means a new layout. Carol should test a Rev A unit by 4 September.

- **User bits** are in the PRD but not in the FPGA. Luis needs to add them by 31 August, with the corrected rates.

- **The Rev B BOM** has no part numbers for the encoder, U7 or D4. Luis needs them in by Monday or Pacoima cannot build.

- The PO says deliver on 5 October, so units should be packed by Friday 2 October.

**How sure this is.** Items 1 and 2 are calculated, not tried. Half a day on a Rev A board this weekend (Carol, Luis) would prove both, and the new rate values, before the files go.

| **Decision** | **1. ECO-013** | **2. ECO-014** | **3. ECO-006** | **4. Reject ECO-010** | **5. Drift figure** | **HFS-014 Rev A** |
|--------------|----------------|----------------|----------------|-----------------------|---------------------|-------------------|
| A. Salazar   |                |                |                |                       |                     |                   |
| V. Freeman   |                |                |                |                       |                     |                   |

## HFS-014\_TG-2\_RevA.docx

[Open the file](output/HFS-014_TG-2_RevA.docx) · Word document, 540 KB

#### HFS-014 TG-2 Timecode and Sync Generator: Hardware Functional Specification

[TABLE]

| **For approval.** This describes the Rev B board as it should be built on 24 August. Three parts of it are not signed yet: **ECO-013** (R44, sync level), **ECO-014** (R36, timecode mute) and **ECO-006** (pack thermistor, deferred on 23 July, proposed here for Rev B). None of them changes the layout. Section 10.2 lists what to change in this document if one is refused. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Where to look

| **Reader**               | **Needs**                                                                                           | **Section**              |
|--------------------------|-----------------------------------------------------------------------------------------------------|--------------------------|
| Magnolia Camera Rental   | Limits to accept units against, and the drift figure for the rental sheet                           | 3                        |
| Firmware                 | Pins at reset and in run, bus addresses, FPGA values for every rate, operating states               | 5.2, 5.3 and 6           |
| Pacoima Circuit Assembly | What to connect, what to measure, limits. Parts that differ from Rev A                              | 8 and 10                 |
| Sign-off                 | PRD line by line, what changed, what is left before shipment, why the oven oscillator is not needed | 9, 10, 11 and Appendix A |

##### Contents

1 Scope 2

2 Function 2

3 Performance and acceptance 3

4 Connectors and controls 5

5 Power 6

6 Firmware interface 7

7 Environment, case and approvals 10

8 Board test at Pacoima 11

9 PRD r4, line by line 12

10 Changes from Rev A to Rev B 14

11 To finish before the first units ship 15

12 Document changes 16

Appendix A Timing: what is wrong, and why the oven oscillator is not needed 17

Appendix B The two resistor changes 18

Checks: T test, A analysis, I inspection, D demonstration. Figures marked typ are typical. All others are limits. V-01 to V-22 are the Rev B verification tests in section 11.3. T-01 to T-17 are the Rev A tests in report TL-0451. These limits have no PRD or EVT figure behind them and are set here by judgment: P02, P06, S04, S06 and board test steps 4, 12 and 14.

##### 1 Scope

TG-2 is a pocket box that gives a camera, recorder or slate timecode and tri-level sync. It is jammed once from a master and then runs on its own crystal. This document covers main board 510-0231 Rev B in case 700-0090 with pack 610-0044-3W and OLED module 620-0013. It does not cover Rev A, the phone app or the menus.

The sync output is 1080p only. 1080i was dropped at the EVT review on 23 July 2026.

##### 2 Function

A trimmed 27 MHz crystal oscillator (TCXO, U10) drives a PLL in the FPGA (U9), which makes one 135 MHz clock. Two counters run from that clock. One sets the timecode frame, the other the sync line. They start together and stay together as long as a timecode frame is exactly 1125 sync lines. Both outputs therefore drift together, at the rate of the crystal.

The MCU (U8) loads the FPGA at each start, sets the rate, reads incoming timecode through the FPGA, runs the panel and Bluetooth, and looks after the battery. A switch (U12) between the timecode amplifier and the connector keeps TC OUT disconnected until the code is valid.

(picture: Figure 1. Block diagram, Rev B. Shaded blue: connectors and controls. Shaded yellow: power.)

**Figure 1.** Block diagram, Rev B. Shaded blue: connectors and controls. Shaded yellow: power.

##### 3 Performance and acceptance

A TG-2 that misses a limit in this section is repaired or replaced. Limits hold from -20 to +50 °C unless a row says otherwise.

###### 3.1 Drift: the figure for the rental sheet

[TABLE]

Jamming at call and again at lunch, seven hours apart on a bad day, is inside this figure. Going longer is not: the gap can reach 5 frames at 12 hours and 9 frames at 24 hours. New units are normally much closer than the limit. Two fresh units left 24 hours on the bench at 25 °C were within 0.1 frame.

| **No.**     | **Requirement**                                         | **Conditions**                                                                       | **Check** |
|-------------|---------------------------------------------------------|--------------------------------------------------------------------------------------|-----------|
| HFS-014-C01 | Free-run frequency error ±1.65 ppm                      | One unit, -20 to +50 °C, within 12 months of last trim                               | T, A      |
| HFS-014-C02 | Free-run frequency error ±0.65 ppm                      | One unit, -20 to +50 °C, within 7 days of trim                                       | T         |
| HFS-014-C03 | Frequency error after trim ±0.05 ppm                    | 25 ±3 °C, measured straight after trim                                               | T         |
| HFS-014-C04 | Two TG-2 units 3 frames apart or less                   | 8 h after jam, any rate, both units within C01                                       | T, A      |
| HFS-014-C05 | One TG-2 and one TG-1, 4 frames apart or less           | 8 h after jam, any rate, 0 to +40 °C (the TG-1 limit), both within 12 months of trim | A         |
| HFS-014-C06 | Timecode frame start and sync frame start within ±50 µs | Every rate, no time limit. 2 µs typ                                                  | T         |

**Trim interval: 12 months.** The date of the last trim is stored in the unit and shown on the display. Trimming more often does no harm, but it would not allow a 1-frame figure: even on the day of a trim, the worst case at 30 fps is 1.1 frames in 8 hours. The calculation is in Appendix A.

A TG-1 is only specified to +40 °C. A hood mount at 110 °F (43 °C) is outside its range. We give no figure against other makes, because it depends on their crystal.

###### 3.2 Time of day

A unit set to the wall clock moves away from it for two reasons: crystal error, and the arithmetic of the frame rate. No crystal removes the second.

| **No.**     | **Requirement**                             | **Conditions**                                                    | **Check** |
|-------------|---------------------------------------------|-------------------------------------------------------------------|-----------|
| HFS-014-C07 | 29.97 DF: within 4 frames of real time      | 12 h after setting, within 12 months of trim                      | A         |
| HFS-014-C08 | 24, 25 and 30: within 5 frames of real time | 24 h after setting, within 12 months of trim. 3 frames after 12 h | A         |

- **29.97 DF** runs fast by 3.6 ms an hour by definition. That is 1.3 frames in 12 hours before any crystal error. Setting the clock again at lunch keeps it within 3 frames all day.

- **23.98 and 29.97 NDF** do not follow the clock. They fall behind by 3.6 seconds an hour (86 seconds a day) on any make of equipment. Use 29.97 DF for time-of-day work.

- The unit does not keep the time of day when it is switched off.

###### 3.3 Timecode

| **No.**     | **Requirement**                                | **Conditions**                                                         | **Check** |
|-------------|------------------------------------------------|------------------------------------------------------------------------|-----------|
| HFS-014-T01 | Rates 23.98, 24, 25, 29.97 NDF, 29.97 DF, 30   | 23.98 is 24000/1001. 29.97 is 30000/1001                               | T         |
| HFS-014-T02 | LTC format to SMPTE ST 12-1                    | Read on an external LTC reader. User bits **OPEN**, L. Delgado, 31 Aug | T         |
| HFS-014-T03 | TC OUT level 1.80 to 2.20 Vpp, 1.96 typ        | Into 10 kΩ                                                             | T         |
| HFS-014-T04 | TC OUT rise and fall 30 to 50 µs, 41 typ       | Into 10 kΩ, 10 to 90 %                                                 | T         |
| HFS-014-T05 | TC IN accepts 0.5 to 5.0 Vpp                   | LTC at any rate                                                        | T         |
| HFS-014-T06 | TC IN impedance 10 kΩ minimum, 60 kΩ typ       | 0.5 to 5.0 Vpp. 60 kΩ is for signals below 4 Vpp                       | T, A      |
| HFS-014-T07 | Jam within 2.0 s of valid code, 0.9 worst seen | 0.5 to 5 Vpp, all rates                                                | T         |
| HFS-014-T08 | TC OUT moves no more than 50 mV while muted    | Power-on, reset, firmware update, power-off. Into 10 kΩ                | T         |
| HFS-014-T09 | First valid frame within 3.0 s, 1.42 typ       | From pressing the power button, pack above 3.45 V                      | T         |

###### 3.4 Tri-level sync

Every sync figure is measured with the cable ended in 75 Ω. Without it the level reads double.

| **No.**     | **Requirement**                                     | **Conditions**                                     | **Check** |
|-------------|-----------------------------------------------------|----------------------------------------------------|-----------|
| HFS-014-S01 | 1080p at 23.98, 24, 25, 29.97 and 30                | 1125 lines a frame. Line rates in table 6.3        | T         |
| HFS-014-S02 | TLS level 0.54 to 0.66 Vpp, 0.60 typ                | At the end of up to 30 ft of 75 Ω cable, into 75 Ω | T         |
| HFS-014-S03 | Each half of the pulse 270 to 330 mV from blanking  | As S02                                             | T         |
| HFS-014-S04 | Each half of the pulse 583 to 603 ns wide           | At half height                                     | T         |
| HFS-014-S05 | Zero-crossing edge 34 to 74 ns, 49 typ              | 10 to 90 %                                         | T         |
| HFS-014-S06 | Source impedance 75 Ω ±5 %                          | Line rate to 10 MHz                                | A         |
| HFS-014-S07 | Sync can be switched off without affecting timecode | From the menu                                      | D         |

(picture: Figure 2. The two outputs with their limits.)

**Figure 2.** The two outputs with their limits.

###### 3.5 Checking units on arrival

- **Drift, no instruments.** Jam two units together at any rate, leave them 8 hours, compare them on one reader. Reject if more than 3 frames apart.

- **Drift, with a GPS-locked counter.** Set 24 fps, sync on, J4 into 75 Ω. The line rate must be 27,000.000 Hz ±0.044 Hz (C01). To trim, adjust to ±0.0013 Hz at 25 ±3 °C. Use a gate of 10 s or more. The case stays shut.

- **Timecode level.** Scope on LEMO pin 5 and pin 1 with 10 kΩ across them. Limits in T03 and T04.

- **Sync level.** Scope on the BNC with a 75 Ω termination. Limits in S02 to S05.

- **Run time.** 20 h from full at 25 °C (P03).

##### 4 Connectors and controls

| **Pin** | **J3, LEMO 0B 5-pin (EGG.0B.305), rear** | **Limit**     | **Check** |
|---------|------------------------------------------|---------------|-----------|
| 1       | Ground                                   | \-            | I         |
| 2       | TC IN                                    | T05, T06      | T         |
| 3       | Not connected                            | \-            | I         |
| 4       | Not connected                            | \-            | I         |
| 5       | TC OUT, source 230 Ω typ                 | T03, T04, T08 | T         |
| Shell   | Case, joined to ground through R57 (0 Ω) | \-            | I         |

Same pin-out as the TG-1, so TG-1 leads fit.

| **Pin** | **J4, 75 Ω BNC, rear**                    | **Limit**  | **Check** |
|---------|-------------------------------------------|------------|-----------|
| Center  | TLS OUT, AC-coupled (470 µF), source 75 Ω | S02 to S06 | T         |
| Shell   | Ground                                    | \-         | I         |

| **Pin**       | **J1, USB-C receptacle, rear**  | **Limit**                                                  | **Check** |
|---------------|---------------------------------|------------------------------------------------------------|-----------|
| A4 B4 A9 B9   | VBUS in                         | 4.75 to 5.25 V, 500 mA max drawn                           | T         |
| A5, B5        | CC1, CC2, 5.1 kΩ each to ground | Sink only. No power delivery, never asks for more than 5 V | I         |
| A6 B6, A7 B7  | USB 2.0 D+ and D-               | Full speed. ESD array U16                                  | D         |
| A1 A12 B1 B12 | Ground                          | \-                                                         | I         |
| Shell         | Case                            | \-                                                         | I         |

| **Pin** | **J2, battery header, inside (JST ZH 3-way)**               | **Limit**                      | **Check** |
|---------|-------------------------------------------------------------|--------------------------------|-----------|
| 1       | Pack +                                                      | 3.20 to 4.20 V                 | T         |
| 2       | Pack thermistor, 10 kΩ at 25 °C, B 3380, other end to pin 3 | Charge allowed 4.90 to 28.2 kΩ | T         |
| 3       | Pack -, ground                                              | \-                             | I         |

| **Pin** | **J6, debug footprint, inside (TC2030)** |     | **Pin** | **J5, OLED FPC, inside**              |
|---------|------------------------------------------|-----|---------|---------------------------------------|
| 1       | +3V3 (reference, do not feed)            |     | 1, 8    | Ground                                |
| 2       | SWDIO                                    |     | 2, 7    | +3V3                                  |
| 3       | NRST, active low                         |     | 3       | I2C1 SCL                              |
| 4       | SWCLK                                    |     | 4       | I2C1 SDA                              |
| 5       | Ground                                   |     | 5       | Reset, active low                     |
| 6       | SWO                                      |     | 6       | Address select, tied to ground (0x3C) |

| **Control** | **What it is**                                                                                              |
|-------------|-------------------------------------------------------------------------------------------------------------|
| SW1, side   | Power button. A press of 32 ms turns the unit on. Holding it 8 s cuts power whatever the firmware is doing. |
| EN1, front  | Rotary encoder with push. All setup.                                                                        |
| D3, front   | Red/green LED. Both together give amber.                                                                    |
| OLED, front | 128 x 64. Shows running timecode, rate, battery and sync state.                                             |

| **Test point** | **Net** | **Limit, unit on** | **Test point** | **Net**   | **Limit, unit on**             |
|----------------|---------|--------------------|----------------|-----------|--------------------------------|
| TP2            | +3V3    | 3.14 to 3.46 V     | TP13           | +3V0_TCXO | 2.97 to 3.03 V                 |
| TP10           | +5VA    | 4.75 to 5.25 V     | TP14           | CLK27     | 27 MHz, CMOS                   |
| TP11           | -2V5    | -2.63 to -2.38 V   | TP15           | TRIM_V    | 0.50 to 2.50 V                 |
| TP12           | +1V2    | 1.14 to 1.26 V     | TP16           | LTC_OE    | 0.35 V max muted, 2.4 V min on |
| TP1            | BOOT0   | 0.3 V max          | J6 pin 5       | Ground    | Reference for all              |

##### 5 Power

###### 5.1 Requirements

| **No.**     | **Requirement**                                                                 | **Conditions**                                                                      | **Check** |
|-------------|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|-----------|
| HFS-014-P01 | Pack 3.20 to 4.20 V, one Li-ion cell, 2600 mAh                                  | At J2                                                                               | T         |
| HFS-014-P02 | Run current 105 mA max, about 99 typ                                            | 3.70 V, 25 °C, TC and sync on, display dim, Bluetooth advertising                   | T         |
| HFS-014-P03 | Run time 20 h minimum, 24 h typ when new                                        | As P02, full pack at 25 °C, pack with up to 150 charge cycles                       | T, A      |
| HFS-014-P04 | Off current 30 µA max, 14 typ                                                   | 3.70 V, no USB                                                                      | T         |
| HFS-014-P05 | Full charge in 8.0 h or less, 6.7 typ                                           | From empty, unit off, 5 V 500 mA source, 23 ±5 °C                                   | T         |
| HFS-014-P06 | Charge current 405 to 495 mA                                                    | Pack at 3.70 V, unit off                                                            | T         |
| HFS-014-P07 | Charge current 5 mA max when the pack is colder than 0 °C or hotter than +45 °C | At the pack thermistor. Unit on, off or in firmware update. Tested at -5 and +50 °C | T         |
| HFS-014-P08 | Runs on USB with the pack charging                                              | Full charge estimated 7.5 h with the unit on. Not yet measured                      | T         |
| HFS-014-P09 | Low-battery warning 30 min or more before cut-off                               | Warns at 3.45 V. 2.1 h measured at 25 °C                                            | T         |
| HFS-014-P10 | Cut-off at 3.20 V, outputs muted first                                          | Firmware, then power latch                                                          | T         |

- **Run time and old packs.** The pack is rated to keep 80 % of its capacity at 300 cycles. At that age expect about 19 h. 20 h is safe to about 150 cycles (straight-line fade assumed).

- **Run time in the cold,** Rev A, new pack: 17.6 h at -10 °C and 14.8 h at -20 °C, typ. With sync off at 25 °C: 33 h typ.

- **No charge light when off.** The LED and display are driven by the MCU, which has no power when the unit is off. A pack left in a truck below freezing will not charge, and nothing on the unit says so.

###### 5.2 Operating states

Battery current is at 3.70 V and 25 °C. Typical figures are Rev A means. Limits allow 2.7 mA for the Rev B changes.

| **State**           | **Entered by**                         | **MCU**            | **FPGA** | **TC OUT**      | **TLS OUT**      | **LED \***  | **mA typ** | **mA max** |
|---------------------|----------------------------------------|--------------------|----------|-----------------|------------------|-------------|------------|------------|
| Off                 | KILL_N low, or 8 s press               | Off                | Off      | Open            | Off              | Off         | 0.014      | 0.030      |
| Off, charging       | USB in while off                       | Off                | Off      | Open            | Off              | Off         | \-         | \-         |
| Start (1.42 s)      | Power press 32 ms                      | Reset, init        | Loading  | Open            | Off              | Off         | 128        | 145        |
| Run                 | Start done                             | Run                | Run      | LTC             | On               | Green 1 Hz  | 96         | 105        |
| Run, display bright | Menu or turn                           | Run                | Run      | LTC             | On               | Green 1 Hz  | 118        | 128        |
| Run, display off    | Timeout                                | Run                | Run      | LTC             | On               | Green 1 Hz  | 84         | 92         |
| Run, sync off       | Menu                                   | Run                | Run      | LTC             | Off              | Green 1 Hz  | 71         | 79         |
| Jam                 | Menu, code on TC IN                    | Run                | Decode   | Open until lock | Restarts at lock | Green 4 Hz  | 96         | 105        |
| Low battery         | Pack 3.45 V                            | Run                | Run      | LTC             | On               | Amber blink | 96         | 105        |
| Cut-off             | Pack 3.20 V                            | Mutes, then KILL_N | Off      | Open            | Off              | Off         | \-         | \-         |
| Reset               | NRST low                               | Held               | In reset | Open            | Off              | Off         | \-         | \-         |
| Firmware update     | App sets flag, resets, jumps to ST ROM | ST ROM loader      | In reset | Open            | Off              | Off         | 22.5       | 27         |

\* Only the amber blink is fixed in the code today. The other LED patterns are carried over from the TG-1. **OPEN**, L. Delgado, 31 Aug. A unit can stay in firmware update as long as the user leaves it there.

###### 5.3 Start and reset timing

(picture: Figure 3. Start sequence measured on Rev A, SN003, 3.8 V pack (T-12). Add up to 32 ms for the press itself. U10 can take 1.5 s to settle at worst, which would put the first frame at about 1.65 s.)

**Figure 3.** Start sequence measured on Rev A, SN003, 3.8 V pack (T-12). Add up to 32 ms for the press itself. U10 can take 1.5 s to settle at worst, which would put the first frame at about 1.65 s.

- +5VA, -2V5, +1V2 and +3V0_TCXO come up with +3V3. They do not depend on firmware, so a blank board shows every rail.

- NRST is held low until +3V3 has been above 2.93 V for 10 ms.

- KILL_N is ignored for the first 500 ms after turn-on.

##### 6 Firmware interface

###### 6.1 What changes from tg2_board.h (firmware 0.9.4)

| **Item**                | **Rev A header** | **Rev B**                  | **Why**                                                                      |
|-------------------------|------------------|----------------------------|------------------------------------------------------------------------------|
| FR_TB_DIV, 23.98        | 5630631          | **5630625**                | Was 6 ticks long. Timecode slid 3.8 ms an hour against sync (Appendix A)     |
| FR_TB_DIV, 29.97 and DF | 4504505          | **4504500**                | Was 5 ticks long. 4.0 ms an hour                                             |
| fps constants           | 23.976, 29.970   | **24000/1001, 30000/1001** | The rounded figures caused the error above                                   |
| ADDR_TRIM_DAC           | 0x60             | **0x4C**                   | U14 is now Paxton PD5312 (ECO-004)                                           |
| Trim DAC scale          | VREF 3.3 V       | **VREF 3.0 V**             | ECO-005. Do not copy trim codes from Rev A units                             |
| PIN_LTC_OE              | PC6              | **PB4**                    | ECO-009                                                                      |
| PIN_BTN_UP, PIN_BTN_DN  | PB8, PB9         | **ENC_A PC6, ENC_B PC7**   | ECO-009. TIM3 encoder mode, AF2                                              |
| PIN_CHG_CE_N            | Open drain       | **Push-pull**              | R13 pulls this pin low, so an open-drain output could never stop the charger |
| PIN_BTN_SEL             | PC9              | **ENC_SW PC9**             | ECO-009. Same pin, new name                                                  |

Add a compile-time check that FR_TB_DIV equals 1125 times FR_TLS_LINE at every rate. That rule is what keeps the two outputs together.

###### 6.2 MCU pins (U8, STM32L476RGT6, LQFP64)

"At reset" is the state from power-on or NRST until firmware sets the pin, with the external resistor counted. The ST ROM loader leaves the pin in that state unless the last column says otherwise. The ST details are from RM0351, DS10198 and AN2606 and are not in our data book pages. Confirm the loader column on the bench (V-04).

[TABLE]

Pins 1, 13, 19, 32, 48 and 64 are +3V3. Pins 12, 18, 31, 47 and 63 are ground. Two pairs share an interrupt line, so only one of each can use EXTI: **PC13 with PB13** (line 13) and **PC9 with PA9** (line 9). Give the interrupt to the button and the encoder, and poll CHG_STAT_N and VBUS_DET.

###### 6.3 FPGA registers (U9)

SPI1 mode 0, 20 MHz max, 8-bit address then 24-bit data, MSB first. To write, set the top bit of the address (address \| 0x80).

| **Address** | **Name**            | **Use**                                                                                           |
|-------------|---------------------|---------------------------------------------------------------------------------------------------|
| 0x00        | FR_ID               | Read. 0x0107 in image 0x0107. A new image must carry a new number                                 |
| 0x01        | FR_CTRL             | Bit 0 tc_run, bit 1 tls_run, bit 2 drop-frame, bit 3 jam                                          |
| 0x02        | FR_TB_DIV           | Timecode frame period, 135 MHz ticks                                                              |
| 0x03        | FR_TLS_LINE         | Sync line period, 135 MHz ticks                                                                   |
| 0x04        | FR_TLS_SYNC         | Width of each half of the sync pulse, 135 MHz ticks                                               |
| 0x05, 0x06  | FR_TC_BCD, FR_TC_FF | Hours, minutes, seconds in BCD. Frames in the second word                                         |
| 0x07        | FR_STATUS           | Bit 0 PLL lock, bit 1 code detected, bit 2 jam good                                               |
| None        | User bits           | **OPEN**, L. Delgado, 31 Aug. The PRD asks for user bits (TC-2) and there is no register for them |

**Table 6.3.** Values for every rate. Both counters restart together on a rate change or a jam.

| **Rate**  | **Exact fps** | **FR_TB_DIV** | **hex**  | **FR_TLS_LINE** | **hex**  | **SYNC** | **DF bit** | **Line rate, Hz** |
|-----------|---------------|---------------|----------|-----------------|----------|----------|------------|-------------------|
| 23.98     | 24000/1001    | **5630625**   | 0x55EAA1 | **5005**        | 0x00138D | 80       | 0          | 26,973.027        |
| 24        | 24            | **5625000**   | 0x55D4A8 | **5000**        | 0x001388 | 80       | 0          | 27,000.000        |
| 25        | 25            | **5400000**   | 0x5265C0 | **4800**        | 0x0012C0 | 80       | 0          | 28,125.000        |
| 29.97 NDF | 30000/1001    | **4504500**   | 0x44BBB4 | **4004**        | 0x000FA4 | 80       | 0          | 33,716.284        |
| 29.97 DF  | 30000/1001    | **4504500**   | 0x44BBB4 | **4004**        | 0x000FA4 | 80       | 1          | 33,716.284        |
| 30        | 30            | **4500000**   | 0x44AA20 | **4000**        | 0x000FA0 | 80       | 0          | 33,750.000        |

###### 6.4 I2C1 bus, 400 kHz, 7-bit addresses

| **Address** | **Part**                | **Notes**                                                                                                         |
|-------------|-------------------------|-------------------------------------------------------------------------------------------------------------------|
| 0x36        | U2 FG2036 fuel gauge    | Fixed                                                                                                             |
| 0x3C        | OLED module 620-0013    | SSD1306 type                                                                                                      |
| 0x48        | U15 TS4810 temperature  | ±1 °C, next to U10. It does not read the pack                                                                     |
| **0x4C**    | **U14 PD5312 trim DAC** | Was 0x60. Command set not in our data book pages. **OPEN**, L. Delgado, 28 Aug                                    |
| 0x50        | U19 24LC02B EEPROM      | Serial number, trim date, copy of the trim code. The part ignores its low address bits, so keep 0x50 to 0x57 free |

Trim voltage = 3.0 V x code / 4096. Keep codes between **683 and 3413** (0.50 to 2.50 V). Frequency rises with code, about 0.006 ppm a step at the minimum trim range. Codes from the maker start at 0x800 (1.50 V, mid-range). U14 loads its stored code at power-on before the bus is used. Write the stored code once at the end of a trim, not at each step: it is rated for 10,000 writes.

###### 6.5 Order of events

- **Start.** Make PB4 an output, low, before anything else. Then TLS_PD_N low, FPGA_CRESET_N high, load U9, wait for CDONE and PLL lock, check FR_ID, write the rate values, start both counters. Set LTC_OE high only when U10 has settled and a valid frame is about to start. Then TLS_PD_N high.

- **FPGA pins before CDONE.** U9 has no flash. Until it is loaded every one of its pins is an input with a 50 kΩ pull-up.

- **Firmware update.** LTC_OE low, TLS_PD_N low, set the flag, reset, jump to the ST ROM. From the reset on, only R36 and R49 hold the outputs off.

- **Shut-down.** LTC_OE low, TLS_PD_N low, then PWR_KILL_N low for 1 ms or more. If the power button is held, do this well before 8 s, when the latch cuts power by itself.

- **Rate change.** LTC_OE low, stop, write the three values and the DF bit, start, LTC_OE high on a valid frame.

##### 7 Environment, case and approvals

###### 7.1 Environment and case

| **No.**     | **Requirement**                                        | **Conditions**                                                             | **Check** |
|-------------|--------------------------------------------------------|----------------------------------------------------------------------------|-----------|
| HFS-014-E01 | Operates -20 to +50 °C                                 | Non-condensing. Charging only with the pack at 0 to +45 °C                 | T         |
| HFS-014-E02 | Storage -30 to +60 °C                                  | Pack limit **OPEN**, A. Salazar, 11 Sept: data page gives no storage range | T, A      |
| HFS-014-E03 | Works after 1 m drop to concrete                       | 6 faces, unit on, one drop each                                            | T         |
| HFS-014-E04 | No damage or lasting upset at ±4 kV contact, ±8 kV air | IEC 61000-4-2, all connectors and controls                                 | T         |
| HFS-014-E05 | Case 90 x 62 x 24 mm                                   | Not counting connectors and knob                                           | I         |
| HFS-014-E06 | Weight 190 g or less                                   | With pack 610-0044-3W. Rev A SN001 was 178 g                               | T         |
| HFS-014-E07 | Rear panel: LEMO 0B, 75 Ω BNC, USB-C                   | \-                                                                         | I         |

**ESD risk.** Only the USB connector has protection parts. J3, J4, the power button and the encoder rely on series resistors and the case. Adding parts would need a new layout, so find out early: test a Rev A unit before the Rev B boards come back (section 11).

###### 7.2 Approvals and marks before the first US shipment

Our files hold certificates for the radio module and the pack only. The rest of this list is from general knowledge of US rules. Confirm it with the test lab when booking. Canada (ISED) is not needed for US sales.

| **Item**                   | **What is needed**                                                                                                                                  | **Have**                                                | **Status**                      |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|---------------------------------|
| Radio transmitter          | FCC Part 15.247. Covered by the module approval if it is used as the grant says: same antenna, keep-out respected                                   | FCC ID 2AZQN-NB51M, single modular, mobile and portable | Covered. Check grant conditions |
| Emissions of the whole box | FCC Part 15 Subpart B, Class B: radiated, and conducted on a USB wall supply, radio working. Supplier's Declaration of Conformity with a US contact | Nothing. Not run at EVT                                 | To do. Test V-20                |
| Label                      | "Contains FCC ID: 2AZQN-NB51M", Part 15 statement, model, serial number, maker. Battery rating, 9.6 Wh                                              | Nothing                                                 | To do                           |
| User sheet                 | Part 15 statements, RF exposure, charge only at 0 to +45 °C                                                                                         | Nothing                                                 | To do                           |
| Bluetooth                  | Bluetooth SIG membership and product listing. Needed even with a ready-made module. There is a fee                                                  | Nothing                                                 | To do. Get quote                |
| Battery transport          | UN 38.3 test summary, UN 3481 mark and packing rules for cells in equipment                                                                         | LC-4403, both harnesses                                 | Marks to do                     |
| Battery and charger safety | IEC 62133-2 for the pack. UL 62368-1 for the box. Usually asked for by insurers and rental houses, not by the FCC                                   | Not in our files                                        | Ask Lucerne and insurer         |
| Charger efficiency         | DOE and California Title 20 battery-charger rules. Find out whether they apply to this product                                                      | Nothing                                                 | To check                        |

##### 8 Board test at Pacoima

40 boards, 510-0231 Rev B. Every board, every step. Set failures aside with the step number.

###### 8.1 What to connect

| **Where**               | **Connect**                                                                                                                                                                                                   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| J2 pin 1 (+), pin 3 (-) | Bench supply, **3.70 V ±0.02 V**, limit 1.0 A, DMM in series on amps. For steps 13 to 15 add a 5.6 Ω 5 W resistor across the supply, on the supply side of the DMM, so the supply can take the charge current |
| J2 pin 2 to pin 3       | 10.0 kΩ 1 % (stands in for the pack thermistor). Switchable to open, 33.2 kΩ and 4.32 kΩ                                                                                                                      |
| J3 pin 5 to pin 1       | 10 kΩ 1 %, scope (1 MΩ input) across it. Switchable link from pin 5 to pin 2 for step 11                                                                                                                      |
| J4                      | **75 Ω termination**, scope across it. Without it the level reads double and a good board fails                                                                                                               |
| J6                      | SWD: 1 +3V3, 2 SWDIO, 3 NRST, 4 SWCLK, 5 ground, 6 SWO. Do not feed pin 1                                                                                                                                     |
| J1                      | USB-C 5.0 V ±0.1 V, 500 mA or more, with data. Connect only in steps 13 to 15                                                                                                                                 |
| Test points             | DMM ground on J6 pin 5. TP14 to the counter through a probe of 10 pF or less, counter on the GPS reference                                                                                                    |

Boards are tested at 25 ±3 °C with no OLED module fitted. The test image, loaded in step 5, sets rates and modes over SWD and reports results as text. **OPEN**, L. Delgado, 31 Aug.

###### 8.2 Steps and limits

Estimated time 5 min 52 s a board, against a limit of 6 min (PRD COM-2). Time it on the first five boards. If it runs over, step 8 can move to our shop, where every unit is trimmed again before shipment.

[TABLE]

##### 9 PRD r4, line by line

**Passed**: measured on Rev A, circuit unchanged. **Re-test**: changed on Rev B, to be measured. **Open**: not yet measured or not finished. **Not met**: Rev B will not do what the PRD says. Rev A results are from TL-0451 (22 June to 16 July 2026). Rev B tests run 14 to 25 September unless a date is given.

| **PRD** | **Asks for**                                                                     | **What Rev B hardware does**                                                                                                                                                          | **How verified**                                                                                                                               | **Where it stands**                                                                           |
|---------|----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| TC-1    | Six rates                                                                        | FPGA dividers for all six, table 6.3. Two values corrected                                                                                                                            | T-06 at 23.98, 25, 29.97. 24, 30 and drop-frame counting not recorded. V-01, V-06                                                              | **Re-test**                                                                                   |

… (the rest is in the original file)
