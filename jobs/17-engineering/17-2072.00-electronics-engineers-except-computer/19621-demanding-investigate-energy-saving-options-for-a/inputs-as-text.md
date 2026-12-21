# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC30\_ECO\_sell\_sheet\_draft2.docx

[Open the file](inputs/CC30_ECO_sell_sheet_draft2.docx) · Word document, 37 KB

*The charging cart that gives a watt back.*

DRAFT 2 Kelly Drummond, Marketing 9 January 2026 For the March bid season

Classroom laptops spend most of their lives parked. The CC-30 ECO cuts out the power a cart wastes while nobody is looking, and it still has 30 laptops ready for first bell.

##### Why districts will want it

C1. Cuts cart energy use by up to 61 %¹

C2. Saves more than \$75 per cart, every year²

C3. Zero standby power

C4. ENERGY STAR® compliant charging \[logo here\]

C5. DOE Level VI certified high-efficiency power supplies

C6. 96 % efficient 80 PLUS® Titanium power \[if we go with Option B\]

C7. Eco-friendly and better for the planet

C8. All 30 laptops at 90 % or better at first bell, every school day

##### Footnotes

¹ Plug loggers on a 30-laptop cart, Coronado Heights Middle School, 6 to 19 December 2025. 61 % of the logger kWh was used while the cart was sitting under 1 A, after charging had finished.

² 690 kWh of standby per year from the same logger, at \$0.112 per kWh.

##### Still open

Need the final numbers from Engineering. Beverly would like one big percentage for the front.

## SD-0412\_CC30\_power\_system\_revD.docx

[Open the file](inputs/SD-0412_CC30_power_system_revD.docx) · Word document, 90 KB

#### CC-30 power system description

Smoky Valley Mobile Products, Inc. Document SD-0412 rev D Owner: Ashley Hall, Embedded Released 2025-03-18

##### 1. What this covers

The AC side of the CC-30 pre-wired cart and the SEQ-2 sequencer board, firmware 1.4. The cart is a lockable steel cabinet with 30 bays on two shelves. Each bay has its own 45 W USB-C brick, strapped to the rear tray and plugged into one of two 15-outlet banks. Staff dock laptops at the end of the day and take them out before first bell.

(picture)

##### 2. Product requirements that touch power

| **ID** | **Requirement**                                                                                                                           |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------|
| PR-07  | One cord, one plug (NEMA 5-15P, 14 AWG cord set). The cart has to live on an ordinary 15 A classroom circuit.                             |
| PR-08  | Charging only. The cart never discharges or switches off a laptop.                                                                        |
| PR-11  | Every docked laptop is at 90 % or better at first bell on every instruction day, including the first day back after a weekend or a break. |
| PR-12  | PR-11 is met with laptops docked anywhere from empty to full, in any bay, in any mix.                                                     |
| PR-15  | J2 convenience outlet is always live. It is upstream of the SEQ-2 and is not measured or switched by it.                                  |

##### 3. SEQ-2 hardware

| **Item**   | **Detail**                                                                                                                                                                                  |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MCU        | 32-bit, 128 KB flash, 59 % used at firmware 1.4                                                                                                                                             |
| Clock      | DS3231 with CR2032 backup. Set to local time at final test. No daylight-saving rule and no calendar beyond day of week. Firmware 1.4 uses it only to time-stamp faults.                     |
| K1, K2     | Bank relays, normally open, 20 A, one per bank, driven independently. Contacts rated 50,000 operations with the 15-brick inrush. Average use today is about 3 operations per relay per day. |
| CT-A, CT-B | One current transformer per bank, downstream of the relay. 0 to 20 A, 0.02 A resolution. RMS current only, no voltage or phase.                                                             |
| J7         | Spare dry-contact input. Not wired on the CC-30.                                                                                                                                            |
| J9         | USB-C service port. Field Service can load firmware here in about ten minutes.                                                                                                              |
| Indicators | Green = HOLD, amber = charging, red = fault                                                                                                                                                 |

##### 4. How firmware 1.4 runs the banks

1.  Power-up: always starts in state A.

2.  State A: K1 closed, K2 open. When CT-A has stayed below 1.0 A for 10 minutes, go to state B.

3.  State B: K2 closed, K1 open. When CT-B has stayed below 1.0 A for 10 minutes, go to HOLD.

4.  HOLD: K1 and K2 both closed, indefinitely. This keeps every laptop topped up and lets any late finisher complete. If the two banks together rise above 4 A (laptops have been docked), go back to state A.

5.  Fault: over 13 A on either bank for 30 s opens both relays and latches.

The banks are never both allowed to bulk-charge. That was the reason for building the SEQ-2 in the first place.

##### 5. Revision history

| **Rev** | **Date**   | **Change**                                                                 |
|---------|------------|----------------------------------------------------------------------------|
| A       | 2021-06-02 | First release, SEQ-1 with lamp timer                                       |
| B       | 2022-02-21 | SEQ-2, two CTs, firmware 1.1                                               |
| C       | 2023-08-30 | Brick changed from barrel plug to USB-C. Handover threshold 1.5 A to 1.0 A |
| D       | 2025-03-18 | Firmware 1.4, J9 service load procedure added                              |

## WO-26-0143\_activity.pdf

[Open the file](inputs/WO-26-0143_activity.pdf) · PDF, 4 KB

```
WO-26-0143 Activity
CC-30 ECO: where does the power go, and what do we do about it | Queue: Product Engineering | Printed 2026-01-14 08:02
When
Who
Comment
2026-01-05
09:12
Brittany Garcia
Created. Type: Investigation. Product: CC-30. Priority: normal. Related: LR-25-318
(bench), ticket FS-9921 (Mulberry Creek).
2026-01-06
16:40
Opal Wallace
Bench file is up. Charge cycles, idle runs, rest tests and sweeps. The WT310E
integrator was running for all of it. I ran out of Corvane modules so there is no full
30-bay run on Option B, just the parts. Samples are back in the cage if anybody
needs a repeat.
2026-01-07
08:55
Folake Myers
Logger files and the laptop dock report are attached for the three schools. Same two
weeks for everything, 6 to 19 Dec. The loggers are the little clamp ones, we left them
in the wall outlet with the cart plugged in through them. Calendars and cart notes are
in the other file, checked with each school office.
2026-01-07
09:20
Folake Myers
FS-9921: Madison Cook at USD 447 says teachers at Mulberry Creek keep getting
low laptops on Monday mornings, not every laptop and not every day. We have
swapped eleven batteries since October and it has not moved the needle. She is
asking whether the cart is bad. Third visit is booked for 28 January.
2026-01-08
14:03
Beverly Garrett
From the sales side: two of the March bids give points for energy features and one
asks for ENERGY STAR by name. Titanium supply sounds great to a facilities guy. If
B is close I would like us to go with B.
2026-01-09
11:48
Kelly Drummond
Draft 2 of the sell sheet attached. I got 61 % from the Coronado Heights logger.
Happy to change wording, I just need it to be something we can defend. Printer
wants final copy 6 February.
2026-01-12
10:31
Luz Schultz
Quotes are in option_costs. Lumenwright will hold price to 31 March. Halvern has
stock. Corvane is 14 weeks.
2026-01-12
13:15
Ashley Hall
SD-0412 is current, use rev D. I have bench time from 2 February for about four
weeks if you need a prototype of something.
2026-01-13
15:26
Margaret Welch
I will take this to the product meeting on 27 January. I want to know which one we do,
what it is worth to a school in kWh and dollars, and what has to be true for it to work.
I will be asked why not the other ones.
```

## bench\_tests\_CC30.xlsx

[Open the file](inputs/bench_tests_CC30.xlsx) · Excel workbook, 72 KB

**Sheet: Index**

| CC-30 charging power bench tests |   |   |   |
|---|---|---|---|
| Work order | WO-26-0143 (started under lab request LR-25-318) |   |   |
| Run by | Opal Wallace, Electronics Lab |   |   |
| Dates | 2 Dec 2025 to 6 Jan 2026 |   |   |
| Source | Programmable AC source, 60 Hz sine. 120 V for T1 to T4, 115 V for T5 |   |   |
| Meter | Yokogawa WT310E, voltage terminals on source side, lowest range that held, cal due 08/2026 |   |   |
| DC side | Inline USB-C breakout at device end of the cable |   |   |
| Sheet | Test | Samples | Notes |
| T1 | Charge cycle from 8 %, present 45 W brick (OEM) | 1 | Left on after full to see what it settles to |
| T2 | Charge cycle from 8 %, Lumenwright LX-45G (option A) | 1 | Same device as T1 |
| T3 | Idle and no-load runs | 16 | Display W is the front panel when I ended the run. It jumps around at this level. |
| T4 | Rest and refill | 6 | Unplugged from AC for the time shown, then plugged back in to the OEM brick until full. Device asleep, not shut down. |
| T5 | Efficiency sweeps, electronic load | 4 items | Option B parts run separately. I did not have enough modules to fill a chassis. |

**Sheet: T1**

| Device: 11.6 in. Chromebook, asset LAB-07, full-charge capacity 44.3 Wh. Lid closed, asleep, district policy image loaded. OEM brick, sample OEM-2. 1 min log. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| time | AC V | AC A | AC W (display) | PF | AC Wh (integrator) | DC V at device | DC A at device | DC Wh (integrator) | battery % (OS) |
| 2025-12-02 08:14 | 120 | 0.4934 | 34.05 | 0.575 | 0 | 19.87 | 1.512 | 0 | 8 |
| 2025-12-02 08:15 | 120 | 0.4934 | 33.97 | 0.575 | 0.567 | 19.87 | 1.512 | 0.501 | 9 |
| 2025-12-02 08:16 | 120 | 0.4934 | 34.04 | 0.575 | 1.134 | 19.87 | 1.512 | 1.002 | 10 |
| 2025-12-02 08:17 | 120 | 0.4934 | 34.04 | 0.575 | 1.701 | 19.87 | 1.512 | 1.502 | 11 |
| 2025-12-02 08:18 | 120 | 0.4934 | 34.03 | 0.575 | 2.268 | 19.87 | 1.512 | 2.003 | 12 |
| 2025-12-02 08:19 | 120 | 0.4934 | 34.04 | 0.575 | 2.835 | 19.87 | 1.512 | 2.504 | 13 |
| 2025-12-02 08:20 | 120 | 0.4934 | 34.01 | 0.575 | 3.402 | 19.87 | 1.512 | 3.005 | 14 |
| 2025-12-02 08:21 | 120 | 0.4934 | 34.04 | 0.575 | 3.969 | 19.87 | 1.512 | 3.506 | 15 |
| 2025-12-02 08:22 | 120 | 0.4934 | 34.01 | 0.575 | 4.536 | 19.87 | 1.512 | 4.007 | 16 |
| 2025-12-02 08:23 | 120 | 0.4934 | 34.01 | 0.575 | 5.103 | 19.87 | 1.512 | 4.508 | 17 |
| 2025-12-02 08:24 | 120 | 0.4934 | 34.01 | 0.575 | 5.67 | 19.87 | 1.512 | 5.008 | 18 |
| 2025-12-02 08:25 | 120.1 | 0.4934 | 34.06 | 0.575 | 6.237 | 19.87 | 1.512 | 5.509 | 19 |
| 2025-12-02 08:26 | 119.9 | 0.4934 | 33.94 | 0.575 | 6.804 | 19.87 | 1.512 | 6.01 | 20 |
| 2025-12-02 08:27 | 120 | 0.4934 | 34 | 0.575 | 7.371 | 19.87 | 1.512 | 6.511 | 21 |
| 2025-12-02 08:28 | 120 | 0.4934 | 34.03 | 0.575 | 7.938 | 19.87 | 1.512 | 7.012 | 22 |
| 2025-12-02 08:29 | 120.1 | 0.4934 | 33.97 | 0.575 | 8.504 | 19.87 | 1.512 | 7.513 | 23 |
| 2025-12-02 08:30 | 120 | 0.4934 | 34.1 | 0.575 | 9.071 | 19.87 | 1.512 | 8.013 | 24 |
| 2025-12-02 08:31 | 120 | 0.4934 | 34.04 | 0.575 | 9.638 | 19.87 | 1.512 | 8.514 | 25 |
| 2025-12-02 08:32 | 120 | 0.4934 | 33.95 | 0.575 | 10.205 | 19.87 | 1.512 | 9.015 | 26 |
| 2025-12-02 08:33 | 120 | 0.4934 | 34.02 | 0.575 | 10.772 | 19.87 | 1.512 | 9.516 | 28 |
| 2025-12-02 08:34 | 119.9 | 0.4934 | 33.99 | 0.575 | 11.339 | 19.87 | 1.512 | 10.017 | 29 |
| 2025-12-02 08:35 | 120 | 0.4934 | 33.98 | 0.575 | 11.906 | 19.87 | 1.512 | 10.517 | 30 |
| 2025-12-02 08:36 | 120 | 0.4934 | 34.02 | 0.575 | 12.473 | 19.87 | 1.512 | 11.018 | 31 |
| 2025-12-02 08:37 | 120 | 0.4934 | 34 | 0.575 | 13.04 | 19.87 | 1.512 | 11.519 | 32 |
| 2025-12-02 08:38 | 120 | 0.4934 | 34.05 | 0.575 | 13.607 | 19.87 | 1.512 | 12.02 | 33 |
| 2025-12-02 08:39 | 120 | 0.4934 | 33.99 | 0.575 | 14.174 | 19.87 | 1.512 | 12.521 | 34 |
| 2025-12-02 08:40 | 120 | 0.4934 | 34 | 0.575 | 14.741 | 19.87 | 1.512 | 13.022 | 35 |
| 2025-12-02 08:41 | 120 | 0.4934 | 33.98 | 0.575 | 15.308 | 19.87 | 1.512 | 13.522 | 36 |
| 2025-12-02 08:42 | 120 | 0.4934 | 34.02 | 0.575 | 15.875 | 19.87 | 1.512 | 14.023 | 37 |
| 2025-12-02 08:43 | 119.9 | 0.4934 | 34.01 | 0.575 | 16.442 | 19.87 | 1.512 | 14.524 | 38 |
| 2025-12-02 08:44 | 120 | 0.4934 | 34.03 | 0.575 | 17.009 | 19.87 | 1.512 | 15.025 | 39 |
| 2025-12-02 08:45 | 120 | 0.4934 | 33.97 | 0.575 | 17.576 | 19.87 | 1.512 | 15.526 | 40 |
| 2025-12-02 08:46 | 120 | 0.4934 | 34 | 0.575 | 18.143 | 19.87 | 1.512 | 16.027 | 41 |
| 2025-12-02 08:47 | 120 | 0.4934 | 34.05 | 0.575 | 18.71 | 19.87 | 1.512 | 16.527 | 42 |
| 2025-12-02 08:48 | 119.9 | 0.4934 | 34.03 | 0.575 | 19.277 | 19.87 | 1.512 | 17.028 | 43 |
| 2025-12-02 08:49 | 120.1 | 0.4934 | 34.01 | 0.575 | 19.844 | 19.87 | 1.512 | 17.529 | 44 |
| 2025-12-02 08:50 | 120 | 0.4934 | 34.05 | 0.575 | 20.411 | 19.87 | 1.512 | 18.03 | 45 |
| 2025-12-02 08:51 | 120 | 0.4934 | 34.05 | 0.575 | 20.978 | 19.87 | 1.512 | 18.531 | 46 |
| 2025-12-02 08:52 | 120 | 0.4934 | 33.96 | 0.575 | 21.545 | 19.87 | 1.512 | 19.032 | 47 |
| 2025-12-02 08:53 | 120 | 0.4934 | 34 | 0.575 | 22.112 | 19.87 | 1.512 | 19.532 | 48 |
| 2025-12-02 08:54 | 120 | 0.4934 | 34.03 | 0.575 | 22.679 | 19.87 | 1.512 | 20.033 | 49 |
| 2025-12-02 08:55 | 119.9 | 0.4934 | 33.97 | 0.575 | 23.246 | 19.87 | 1.512 | 20.534 | 50 |
| 2025-12-02 08:56 | 120 | 0.4934 | 34.05 | 0.575 | 23.813 | 19.87 | 1.512 | 21.035 | 51 |
| 2025-12-02 08:57 | 120 | 0.4934 | 34.02 | 0.575 | 24.38 | 19.87 | 1.512 | 21.536 | 52 |
| 2025-12-02 08:58 | 120 | 0.4934 | 34.04 | 0.575 | 24.946 | 19.87 | 1.512 | 22.037 | 53 |
| 2025-12-02 08:59 | 120 | 0.4934 | 34.03 | 0.575 | 25.513 | 19.87 | 1.512 | 22.537 | 54 |
| 2025-12-02 09:00 | 120 | 0.4934 | 34.01 | 0.575 | 26.08 | 19.87 | 1.512 | 23.038 | 55 |
| 2025-12-02 09:01 | 120.1 | 0.4934 | 33.93 | 0.575 | 26.647 | 19.87 | 1.512 | 23.539 | 56 |
| 2025-12-02 09:02 | 120 | 0.4934 | 34.02 | 0.575 | 27.214 | 19.87 | 1.512 | 24.04 | 57 |
| 2025-12-02 09:03 | 119.9 | 0.4934 | 34.03 | 0.575 | 27.781 | 19.87 | 1.512 | 24.541 | 58 |
| 2025-12-02 09:04 | 120 | 0.4934 | 34.05 | 0.575 | 28.348 | 19.87 | 1.512 | 25.042 | 59 |
| 2025-12-02 09:05 | 120 | 0.4934 | 34.04 | 0.575 | 28.915 | 19.87 | 1.512 | 25.542 | 60 |
| 2025-12-02 09:06 | 120.1 | 0.4934 | 34.03 | 0.575 | 29.482 | 19.87 | 1.512 | 26.043 | 61 |
| 2025-12-02 09:07 | 120 | 0.4934 | 33.96 | 0.575 | 30.049 | 19.87 | 1.512 | 26.544 | 62 |
| 2025-12-02 09:08 | 120.1 | 0.4934 | 34.01 | 0.575 | 30.616 | 19.87 | 1.512 | 27.045 | 63 |
| 2025-12-02 09:09 | 120 | 0.4934 | 34.02 | 0.575 | 31.183 | 19.87 | 1.512 | 27.546 | 64 |
| 2025-12-02 09:10 | 120 | 0.4934 | 34.05 | 0.575 | 31.75 | 19.87 | 1.512 | 28.047 | 65 |
| 2025-12-02 09:11 | 120 | 0.4934 | 34.02 | 0.575 | 32.317 | 19.87 | 1.512 | 28.547 | 67 |

… (603 more rows in the original file)

**Sheet: T2**

| Device: 11.6 in. Chromebook, asset LAB-07, full-charge capacity 44.3 Wh. Lid closed, asleep, district policy image loaded. LX-45G, sample LW-1. 1 min log. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| time | AC V | AC A | AC W (display) | PF | AC Wh (integrator) | DC V at device | DC A at device | DC Wh (integrator) | battery % (OS) |
| 2025-12-03 07:58 | 120 | 0.4726 | 32.56 | 0.575 | 0 | 19.87 | 1.512 | 0 | 8 |
| 2025-12-03 07:59 | 120 | 0.4726 | 32.49 | 0.575 | 0.543 | 19.87 | 1.512 | 0.501 | 9 |
| 2025-12-03 08:00 | 120.1 | 0.4726 | 32.63 | 0.575 | 1.086 | 19.87 | 1.512 | 1.002 | 10 |
| 2025-12-03 08:01 | 120 | 0.4726 | 32.62 | 0.575 | 1.629 | 19.87 | 1.512 | 1.502 | 11 |
| 2025-12-03 08:02 | 120 | 0.4726 | 32.56 | 0.575 | 2.172 | 19.87 | 1.512 | 2.003 | 12 |
| 2025-12-03 08:03 | 120 | 0.4726 | 32.57 | 0.575 | 2.715 | 19.87 | 1.512 | 2.504 | 13 |
| 2025-12-03 08:04 | 120 | 0.4726 | 32.55 | 0.575 | 3.259 | 19.87 | 1.512 | 3.005 | 14 |
| 2025-12-03 08:05 | 120 | 0.4726 | 32.58 | 0.575 | 3.802 | 19.87 | 1.512 | 3.506 | 15 |
| 2025-12-03 08:06 | 120 | 0.4726 | 32.56 | 0.575 | 4.345 | 19.87 | 1.512 | 4.007 | 16 |
| 2025-12-03 08:07 | 120 | 0.4726 | 32.55 | 0.575 | 4.888 | 19.87 | 1.512 | 4.508 | 17 |
| 2025-12-03 08:08 | 120 | 0.4726 | 32.59 | 0.575 | 5.431 | 19.87 | 1.512 | 5.008 | 18 |
| 2025-12-03 08:09 | 120 | 0.4726 | 32.6 | 0.575 | 5.974 | 19.87 | 1.512 | 5.509 | 19 |
| 2025-12-03 08:10 | 119.9 | 0.4726 | 32.62 | 0.575 | 6.517 | 19.87 | 1.512 | 6.01 | 20 |
| 2025-12-03 08:11 | 120.1 | 0.4726 | 32.52 | 0.575 | 7.06 | 19.87 | 1.512 | 6.511 | 21 |
| 2025-12-03 08:12 | 119.9 | 0.4726 | 32.53 | 0.575 | 7.603 | 19.87 | 1.512 | 7.012 | 22 |
| 2025-12-03 08:13 | 120 | 0.4726 | 32.59 | 0.575 | 8.146 | 19.87 | 1.512 | 7.513 | 23 |
| 2025-12-03 08:14 | 120.1 | 0.4726 | 32.61 | 0.575 | 8.689 | 19.87 | 1.512 | 8.013 | 24 |
| 2025-12-03 08:15 | 120 | 0.4726 | 32.6 | 0.575 | 9.232 | 19.87 | 1.512 | 8.514 | 25 |
| 2025-12-03 08:16 | 120 | 0.4726 | 32.62 | 0.575 | 9.776 | 19.87 | 1.512 | 9.015 | 26 |
| 2025-12-03 08:17 | 119.9 | 0.4726 | 32.57 | 0.575 | 10.319 | 19.87 | 1.512 | 9.516 | 28 |
| 2025-12-03 08:18 | 120 | 0.4726 | 32.66 | 0.575 | 10.862 | 19.87 | 1.512 | 10.017 | 29 |
| 2025-12-03 08:19 | 120 | 0.4726 | 32.54 | 0.575 | 11.405 | 19.87 | 1.512 | 10.517 | 30 |
| 2025-12-03 08:20 | 120 | 0.4726 | 32.62 | 0.575 | 11.948 | 19.87 | 1.512 | 11.018 | 31 |
| 2025-12-03 08:21 | 120 | 0.4726 | 32.64 | 0.575 | 12.491 | 19.87 | 1.512 | 11.519 | 32 |
| 2025-12-03 08:22 | 119.9 | 0.4726 | 32.63 | 0.575 | 13.034 | 19.87 | 1.512 | 12.02 | 33 |
| 2025-12-03 08:23 | 120.1 | 0.4726 | 32.53 | 0.575 | 13.577 | 19.87 | 1.512 | 12.521 | 34 |
| 2025-12-03 08:24 | 120 | 0.4726 | 32.63 | 0.575 | 14.12 | 19.87 | 1.512 | 13.022 | 35 |
| 2025-12-03 08:25 | 120 | 0.4726 | 32.63 | 0.575 | 14.663 | 19.87 | 1.512 | 13.522 | 36 |
| 2025-12-03 08:26 | 120.1 | 0.4726 | 32.6 | 0.575 | 15.206 | 19.87 | 1.512 | 14.023 | 37 |
| 2025-12-03 08:27 | 120 | 0.4726 | 32.55 | 0.575 | 15.75 | 19.87 | 1.512 | 14.524 | 38 |
| 2025-12-03 08:28 | 120 | 0.4726 | 32.58 | 0.575 | 16.293 | 19.87 | 1.512 | 15.025 | 39 |
| 2025-12-03 08:29 | 120 | 0.4726 | 32.58 | 0.575 | 16.836 | 19.87 | 1.512 | 15.526 | 40 |
| 2025-12-03 08:30 | 120 | 0.4726 | 32.54 | 0.575 | 17.379 | 19.87 | 1.512 | 16.027 | 41 |
| 2025-12-03 08:31 | 119.9 | 0.4726 | 32.49 | 0.575 | 17.922 | 19.87 | 1.512 | 16.527 | 42 |
| 2025-12-03 08:32 | 120.1 | 0.4726 | 32.59 | 0.575 | 18.465 | 19.87 | 1.512 | 17.028 | 43 |
| 2025-12-03 08:33 | 120.1 | 0.4726 | 32.58 | 0.575 | 19.008 | 19.87 | 1.512 | 17.529 | 44 |
| 2025-12-03 08:34 | 120 | 0.4726 | 32.6 | 0.575 | 19.551 | 19.87 | 1.512 | 18.03 | 45 |
| 2025-12-03 08:35 | 120 | 0.4726 | 32.54 | 0.575 | 20.094 | 19.87 | 1.512 | 18.531 | 46 |
| 2025-12-03 08:36 | 120 | 0.4726 | 32.66 | 0.575 | 20.637 | 19.87 | 1.512 | 19.032 | 47 |
| 2025-12-03 08:37 | 120 | 0.4726 | 32.6 | 0.575 | 21.18 | 19.87 | 1.512 | 19.532 | 48 |
| 2025-12-03 08:38 | 120 | 0.4726 | 32.56 | 0.575 | 21.723 | 19.87 | 1.512 | 20.033 | 49 |
| 2025-12-03 08:39 | 120 | 0.4726 | 32.58 | 0.575 | 22.267 | 19.87 | 1.512 | 20.534 | 50 |
| 2025-12-03 08:40 | 120 | 0.4726 | 32.58 | 0.575 | 22.81 | 19.87 | 1.512 | 21.035 | 51 |
| 2025-12-03 08:41 | 120 | 0.4726 | 32.59 | 0.575 | 23.353 | 19.87 | 1.512 | 21.536 | 52 |
| 2025-12-03 08:42 | 120.1 | 0.4726 | 32.55 | 0.575 | 23.896 | 19.87 | 1.512 | 22.037 | 53 |
| 2025-12-03 08:43 | 120.1 | 0.4726 | 32.56 | 0.575 | 24.439 | 19.87 | 1.512 | 22.537 | 54 |
| 2025-12-03 08:44 | 120 | 0.4726 | 32.55 | 0.575 | 24.982 | 19.87 | 1.512 | 23.038 | 55 |
| 2025-12-03 08:45 | 120 | 0.4726 | 32.59 | 0.575 | 25.525 | 19.87 | 1.512 | 23.539 | 56 |
| 2025-12-03 08:46 | 120 | 0.4726 | 32.56 | 0.575 | 26.068 | 19.87 | 1.512 | 24.04 | 57 |
| 2025-12-03 08:47 | 120 | 0.4726 | 32.55 | 0.575 | 26.611 | 19.87 | 1.512 | 24.541 | 58 |
| 2025-12-03 08:48 | 119.9 | 0.4726 | 32.57 | 0.575 | 27.154 | 19.87 | 1.512 | 25.042 | 59 |
| 2025-12-03 08:49 | 120 | 0.4726 | 32.62 | 0.575 | 27.697 | 19.87 | 1.512 | 25.542 | 60 |
| 2025-12-03 08:50 | 120 | 0.4726 | 32.68 | 0.575 | 28.241 | 19.87 | 1.512 | 26.043 | 61 |
| 2025-12-03 08:51 | 120 | 0.4726 | 32.57 | 0.575 | 28.784 | 19.87 | 1.512 | 26.544 | 62 |
| 2025-12-03 08:52 | 120.1 | 0.4726 | 32.54 | 0.575 | 29.327 | 19.87 | 1.512 | 27.045 | 63 |
| 2025-12-03 08:53 | 120 | 0.4726 | 32.55 | 0.575 | 29.87 | 19.87 | 1.512 | 27.546 | 64 |
| 2025-12-03 08:54 | 120 | 0.4726 | 32.51 | 0.575 | 30.413 | 19.87 | 1.512 | 28.047 | 65 |
| 2025-12-03 08:55 | 120 | 0.4726 | 32.58 | 0.575 | 30.956 | 19.87 | 1.512 | 28.547 | 67 |

… (603 more rows in the original file)

**Sheet: T3**

| AC side readings. Voltage 120 V. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| run | item | condition | hours | AC V | AC A | Display W at end of run | Integrated Wh |
| T3-01 | OEM brick, sample OEM-1 | Device docked, full, asleep | 8 | 120 | 0.0241 | 0.58 | 8.42 |
| T3-02 | OEM brick, sample OEM-2 | Device docked, full, asleep | 8 | 120 | 0.0239 | 0.49 | 8.25 |
| T3-03 | OEM brick, sample OEM-3 | Device docked, full, asleep | 8 | 120 | 0.0241 | 0.61 | 8.38 |
| T3-04 | LX-45G, sample LW-1 | Device docked, full, asleep | 8 | 120 | 0.0212 | 1.37 | 6.38 |
| T3-05 | LX-45G, sample LW-2 | Device docked, full, asleep | 8 | 120 | 0.0213 | 0.31 | 6.46 |
| T3-06 | LX-45G, sample LW-3 | Device docked, full, asleep | 8 | 120 | 0.0211 | 1.21 | 6.29 |
| T3-07 | OEM brick, sample OEM-1 | Nothing connected to the USB-C plug | 12 | 120 | 0.0187 | 0.07 | 0.89 |
| T3-08 | OEM brick, sample OEM-2 | Nothing connected to the USB-C plug | 12 | 120 | 0.0187 | 0.08 | 0.91 |
| T3-09 | LX-45G, sample LW-1 | Nothing connected to the USB-C plug | 12 | 120 | 0.0178 | 0.03 | 0.37 |
| T3-10 | LX-45G, sample LW-2 | Nothing connected to the USB-C plug | 12 | 120 | 0.0178 | 0.03 | 0.36 |
| T3-11 | SEQ-2 board, off its own supply | Both bank relays open | 4 | 120 | 0.03 | 1.8 | 7.2 |
| T3-12 | SEQ-2 board, off its own supply | One bank relay closed, nothing on the bank | 4 | 120 | 0.034 | 2.3 | 9.32 |
| T3-13 | SEQ-2 board, off its own supply | Both bank relays closed, nothing on the banks | 4 | 120 | 0.038 | 2.9 | 11.44 |
| T3-14 | Corvane CPS-1200T (option B), incl. cart supervisor board | Bus up, no modules fitted | 4 | 120 | 0.146 | 10.8 | 43.2 |
| T3-15 | Halvern VS-2 (option C) | Outlet off, waiting | 12 | 120 | 0.012 | 0.9 | 10.8 |
| T3-16 | Halvern VS-2 (option C) | Outlet on, no load | 4 | 120 | 0.018 | 1.6 | 6.48 |

**Sheet: T4**

| Device LAB-07, full-charge capacity 44.3 Wh, lid closed, asleep. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| run | hours off AC | battery % at start | battery % at end of rest | battery % after refill | AC Wh to refill (integrator) | refill minutes |
| T4-1 | 14 | 100 | 90 | 100 | 5.5 | 49 |
| T4-2 | 14 | 100 | 90 | 100 | 5.3 | 48 |
| T4-3 | 38 | 100 | 73 | 100 | 15 | 73 |
| T4-4 | 64 | 100 | 53 | 100 | 25.7 | 92 |
| T4-5 | 64 | 100 | 54 | 100 | 25.2 | 91 |
| T4-6 | 112 | 100 | 19 | 100 | 44.8 | 126 |

**Sheet: T5**

| Percent load is of 45 W for bricks and modules, 1200 W for the CPS-1200T. 115 V AC, 60 Hz. Each point averaged 5 min after 30 min warm-up. |   |   |   |   |
|---|---|---|---|---|
| item | load % | output W | input W | efficiency % |
| OEM brick OEM-2, AC in, 20 V out at cable end | 100 | 45 | 51.627 | 87.2 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 75 | 33.75 | 38.285 | 88.2 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 50 | 22.5 | 25.341 | 88.8 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 25 | 11.25 | 12.725 | 88.4 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 10 | 4.5 | 5.321 | 84.6 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 5 | 2.25 | 2.876 | 78.2 |
| OEM brick OEM-2, AC in, 20 V out at cable end | 2 | 0.9 | 1.418 | 63.5 |
| LX-45G LW-1, AC in, 20 V out at cable end | 100 | 45 | 49.262 | 91.3 |
| LX-45G LW-1, AC in, 20 V out at cable end | 75 | 33.75 | 36.705 | 92 |
| LX-45G LW-1, AC in, 20 V out at cable end | 50 | 22.5 | 24.332 | 92.5 |
| LX-45G LW-1, AC in, 20 V out at cable end | 25 | 11.25 | 12.149 | 92.6 |
| LX-45G LW-1, AC in, 20 V out at cable end | 10 | 4.5 | 4.958 | 90.8 |
| LX-45G LW-1, AC in, 20 V out at cable end | 5 | 2.25 | 2.585 | 87 |
| LX-45G LW-1, AC in, 20 V out at cable end | 2 | 0.9 | 1.167 | 77.1 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 100 | 45 | 47.223 | 95.3 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 75 | 33.75 | 35.28 | 95.7 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 50 | 22.5 | 23.543 | 95.6 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 25 | 11.25 | 11.851 | 94.9 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 10 | 4.5 | 4.898 | 91.9 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 5 | 2.25 | 2.587 | 87 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end | 2 | 0.9 | 1.202 | 74.9 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end (device asleep and full) |   | 0.55 | 0.844 | 65.2 |
| Corvane PDM-60 module, 48 V in, 20 V out at cable end, nothing connected | 0 | 0 | 0.06 |   |
| Corvane CPS-1200T, AC in, 48 V out | 100 | 1200 | 1266.83 | 94.7 |
| Corvane CPS-1200T, AC in, 48 V out | 75 | 900 | 945.62 | 95.2 |
| Corvane CPS-1200T, AC in, 48 V out | 50 | 600 | 629.03 | 95.4 |
| Corvane CPS-1200T, AC in, 48 V out | 20 | 240 | 255.38 | 94 |
| Corvane CPS-1200T, AC in, 48 V out | 10 | 120 | 132.17 | 90.8 |
| Corvane CPS-1200T, AC in, 48 V out | 5 | 60 | 70.71 | 84.9 |
| Corvane CPS-1200T, AC in, 48 V out | 3 | 36 | 46.27 | 77.8 |
| Corvane CPS-1200T, AC in, 48 V out | 2 | 24 | 34.03 | 70.5 |
| Corvane CPS-1200T, AC in, 48 V out | 1 | 12 | 21.82 | 55 |

## device\_dock\_report.csv

[Open the file](inputs/device_dock_report.csv) · CSV table, 79 KB

| school | cart\_serial | bay | asset\_tag | dock\_date | dock\_time | dock\_battery\_pct | undock\_date | undock\_time | undock\_battery\_pct | full\_charge\_capacity\_wh | cycle\_count |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Coronado Heights Middle School | CC30-23-04417 | 1 | CHM-27924 | 2025-12-05 | 15:00 | 35 | 2025-12-08 | 07:50 | 97 | 42.8 | 210 |
| Coronado Heights Middle School | CC30-23-04417 | 2 | CHM-19482 | 2025-12-05 | 15:04 | 47 | 2025-12-08 | 07:47 | 99 | 41.5 | 268 |
| Coronado Heights Middle School | CC30-23-04417 | 3 | CHM-22650 | 2025-12-05 | 15:00 | 53 | 2025-12-08 | 07:52 | 99 | 44.9 | 177 |
| Coronado Heights Middle School | CC30-23-04417 | 4 | CHM-31670 | 2025-12-05 | 15:04 | 37 | 2025-12-08 | 07:50 | 97 | 41.5 | 189 |
| Coronado Heights Middle School | CC30-23-04417 | 5 | CHM-31604 | 2025-12-05 | 15:04 | 28 | 2025-12-08 | 07:46 | 100 | 46.8 | 189 |
| Coronado Heights Middle School | CC30-23-04417 | 6 | CHM-29753 | 2025-12-05 | 15:01 | 43 | 2025-12-08 | 07:45 | 97 | 45.4 | 227 |
| Coronado Heights Middle School | CC30-23-04417 | 7 | CHM-39058 | 2025-12-05 | 15:02 | 49 | 2025-12-08 | 07:46 | 99 | 42.9 | 226 |
| Coronado Heights Middle School | CC30-23-04417 | 8 | CHM-19533 | 2025-12-05 | 15:03 | 53 | 2025-12-08 | 07:49 | 99 | 44.7 | 193 |
| Coronado Heights Middle School | CC30-23-04417 | 9 | CHM-24091 | 2025-12-05 | 15:07 | 48 | 2025-12-08 | 07:44 | 98 | 46.7 | 165 |
| Coronado Heights Middle School | CC30-23-04417 | 10 | CHM-32646 | 2025-12-05 | 15:01 | 25 | 2025-12-08 | 07:51 | 100 | 46.8 | 226 |
| Coronado Heights Middle School | CC30-23-04417 | 11 | CHM-26921 | 2025-12-05 | 15:04 | 38 | 2025-12-08 | 07:52 | 97 | 41.8 | 180 |
| Coronado Heights Middle School | CC30-23-04417 | 12 | CHM-25156 | 2025-12-05 | 15:00 | 67 | 2025-12-08 | 07:49 | 99 | 45.6 | 249 |
| Coronado Heights Middle School | CC30-23-04417 | 13 | CHM-31031 | 2025-12-05 | 14:59 | 25 | 2025-12-08 | 07:45 | 100 | 44.6 | 195 |
| Coronado Heights Middle School | CC30-23-04417 | 14 | CHM-12497 | 2025-12-05 | 15:05 | 29 | 2025-12-08 | 07:47 | 97 | 43.1 | 344 |
| Coronado Heights Middle School | CC30-23-04417 | 15 | CHM-33063 | 2025-12-05 | 15:00 | 46 | 2025-12-08 | 07:50 | 97 | 45.7 | 257 |
| Coronado Heights Middle School | CC30-23-04417 | 16 | CHM-38162 | 2025-12-05 | 15:05 | 12 | 2025-12-08 | 07:50 | 100 | 44.6 | 151 |
| Coronado Heights Middle School | CC30-23-04417 | 17 | CHM-25148 | 2025-12-05 | 15:07 | 37 | 2025-12-08 | 07:52 | 100 | 45.6 | 292 |
| Coronado Heights Middle School | CC30-23-04417 | 18 | CHM-11972 | 2025-12-05 | 14:59 | 48 | 2025-12-08 | 07:48 | 99 | 42.6 | 155 |
| Coronado Heights Middle School | CC30-23-04417 | 19 | CHM-19675 | 2025-12-05 | 15:07 | 48 | 2025-12-08 | 07:51 | 99 | 43.6 | 227 |
| Coronado Heights Middle School | CC30-23-04417 | 20 | CHM-10649 | 2025-12-05 | 15:06 | 47 | 2025-12-08 | 07:47 | 100 | 44.4 | 278 |
| Coronado Heights Middle School | CC30-23-04417 | 21 | CHM-22148 | 2025-12-05 | 15:01 | 48 | 2025-12-08 | 07:48 | 100 | 43.6 | 108 |
| Coronado Heights Middle School | CC30-23-04417 | 22 | CHM-21596 | 2025-12-05 | 14:59 | 40 | 2025-12-08 | 07:49 | 100 | 43.6 | 110 |
| Coronado Heights Middle School | CC30-23-04417 | 23 | CHM-10279 | 2025-12-05 | 15:05 | 17 | 2025-12-08 | 07:45 | 100 | 42.1 | 246 |
| Coronado Heights Middle School | CC30-23-04417 | 24 | CHM-30260 | 2025-12-05 | 15:02 | 38 | 2025-12-08 | 07:49 | 100 | 43.8 | 219 |
| Coronado Heights Middle School | CC30-23-04417 | 25 | CHM-18409 | 2025-12-05 | 15:01 | 19 | 2025-12-08 | 07:48 | 100 | 44.0 | 194 |
| Coronado Heights Middle School | CC30-23-04417 | 26 | CHM-24741 | 2025-12-05 | 15:05 | 52 | 2025-12-08 | 07:49 | 100 | 43.5 | 197 |
| Coronado Heights Middle School | CC30-23-04417 | 27 | CHM-22496 | 2025-12-05 | 15:00 | 45 | 2025-12-08 | 07:49 | 100 | 43.6 | 196 |
| Coronado Heights Middle School | CC30-23-04417 | 28 | CHM-36032 | 2025-12-05 | 15:06 | 41 | 2025-12-08 | 07:52 | 99 | 44.9 | 221 |
| Coronado Heights Middle School | CC30-23-04417 | 29 | CHM-24123 | 2025-12-05 | 15:00 | 50 | 2025-12-08 | 07:52 | 100 | 42.3 | 169 |
| Coronado Heights Middle School | CC30-23-04417 | 30 | CHM-38395 | 2025-12-05 | 15:03 | 49 | 2025-12-08 | 07:48 | 100 | 44.9 | 219 |
| Coronado Heights Middle School | CC30-23-04417 | 1 | CHM-27924 | 2025-12-08 | 15:03 | 58 | 2025-12-09 | 07:52 | 98 | 42.8 | 211 |
| Coronado Heights Middle School | CC30-23-04417 | 2 | CHM-19482 | 2025-12-08 | 15:05 | 35 | 2025-12-09 | 07:51 | 97 | 41.5 | 269 |
| Coronado Heights Middle School | CC30-23-04417 | 3 | CHM-22650 | 2025-12-08 | 15:01 | 45 | 2025-12-09 | 07:44 | 97 | 44.9 | 178 |
| Coronado Heights Middle School | CC30-23-04417 | 4 | CHM-31670 | 2025-12-08 | 15:06 | 56 | 2025-12-09 | 07:48 | 98 | 41.5 | 190 |
| Coronado Heights Middle School | CC30-23-04417 | 5 | CHM-31604 | 2025-12-08 | 15:01 | 28 | 2025-12-09 | 07:51 | 100 | 46.8 | 190 |
| Coronado Heights Middle School | CC30-23-04417 | 6 | CHM-29753 | 2025-12-08 | 15:01 | 50 | 2025-12-09 | 07:50 | 98 | 45.4 | 228 |
| Coronado Heights Middle School | CC30-23-04417 | 7 | CHM-39058 | 2025-12-08 | 15:07 | 69 | 2025-12-09 | 07:52 | 100 | 42.9 | 227 |
| Coronado Heights Middle School | CC30-23-04417 | 8 | CHM-19533 | 2025-12-08 | 14:59 | 29 | 2025-12-09 | 07:46 | 100 | 44.7 | 194 |
| Coronado Heights Middle School | CC30-23-04417 | 9 | CHM-24091 | 2025-12-08 | 15:05 | 56 | 2025-12-09 | 07:52 | 99 | 46.7 | 166 |
| Coronado Heights Middle School | CC30-23-04417 | 10 | CHM-32646 | 2025-12-08 | 15:03 | 33 | 2025-12-09 | 07:46 | 100 | 46.8 | 227 |
| Coronado Heights Middle School | CC30-23-04417 | 11 | CHM-26921 | 2025-12-08 | 15:04 | 36 | 2025-12-09 | 07:52 | 97 | 41.8 | 181 |
| Coronado Heights Middle School | CC30-23-04417 | 12 | CHM-25156 | 2025-12-08 | 15:02 | 38 | 2025-12-09 | 07:51 | 97 | 45.6 | 250 |
| Coronado Heights Middle School | CC30-23-04417 | 13 | CHM-31031 | 2025-12-08 | 15:06 | 26 | 2025-12-09 | 07:46 | 100 | 44.6 | 196 |
| Coronado Heights Middle School | CC30-23-04417 | 14 | CHM-12497 | 2025-12-08 | 15:00 | 50 | 2025-12-09 | 07:46 | 99 | 43.1 | 345 |
| Coronado Heights Middle School | CC30-23-04417 | 15 | CHM-33063 | 2025-12-08 | 15:04 | 58 | 2025-12-09 | 07:52 | 99 | 45.7 | 258 |
| Coronado Heights Middle School | CC30-23-04417 | 16 | CHM-38162 | 2025-12-08 | 15:04 | 40 | 2025-12-09 | 07:48 | 100 | 44.6 | 152 |
| Coronado Heights Middle School | CC30-23-04417 | 17 | CHM-25148 | 2025-12-08 | 15:05 | 53 | 2025-12-09 | 07:50 | 100 | 45.6 | 293 |
| Coronado Heights Middle School | CC30-23-04417 | 18 | CHM-11972 | 2025-12-08 | 15:01 | 66 | 2025-12-09 | 07:49 | 100 | 42.6 | 156 |
| Coronado Heights Middle School | CC30-23-04417 | 19 | CHM-19675 | 2025-12-08 | 14:59 | 25 | 2025-12-09 | 07:46 | 100 | 43.6 | 228 |
| Coronado Heights Middle School | CC30-23-04417 | 20 | CHM-10649 | 2025-12-08 | 15:00 | 43 | 2025-12-09 | 07:52 | 100 | 44.4 | 279 |
| Coronado Heights Middle School | CC30-23-04417 | 21 | CHM-22148 | 2025-12-08 | 15:05 | 33 | 2025-12-09 | 07:47 | 100 | 43.6 | 109 |
| Coronado Heights Middle School | CC30-23-04417 | 22 | CHM-21596 | 2025-12-08 | 15:07 | 49 | 2025-12-09 | 07:46 | 100 | 43.6 | 111 |
| Coronado Heights Middle School | CC30-23-04417 | 23 | CHM-10279 | 2025-12-08 | 15:05 | 42 | 2025-12-09 | 07:48 | 100 | 42.1 | 247 |
| Coronado Heights Middle School | CC30-23-04417 | 24 | CHM-30260 | 2025-12-08 | 14:59 | 49 | 2025-12-09 | 07:48 | 100 | 43.8 | 220 |
| Coronado Heights Middle School | CC30-23-04417 | 25 | CHM-18409 | 2025-12-08 | 15:00 | 38 | 2025-12-09 | 07:48 | 100 | 44.0 | 195 |
| Coronado Heights Middle School | CC30-23-04417 | 26 | CHM-24741 | 2025-12-08 | 15:01 | 20 | 2025-12-09 | 07:50 | 100 | 43.5 | 198 |
| Coronado Heights Middle School | CC30-23-04417 | 27 | CHM-22496 | 2025-12-08 | 15:01 | 48 | 2025-12-09 | 07:46 | 100 | 43.6 | 197 |
| Coronado Heights Middle School | CC30-23-04417 | 28 | CHM-36032 | 2025-12-08 | 14:59 | 43 | 2025-12-09 | 07:47 | 100 | 44.9 | 222 |
| Coronado Heights Middle School | CC30-23-04417 | 29 | CHM-24123 | 2025-12-08 | 15:00 | 46 | 2025-12-09 | 07:48 | 100 | 42.3 | 170 |

… (724 more rows in the original file)

## logger\_CoronadoHts\_Rm114.csv

[Open the file](inputs/logger_CoronadoHts_Rm114.csv) · CSV table, 421 KB

| # EL-15 plug logger export   serial EL15-2207   firmware 3.2 |   |   |   |   |
|---|---|---|---|---|
| # location CoronadoHts Rm114   load: cart CC30-23-04417 |   |   |   |   |
| # clamp CT 20 A range (accuracy +/-1% +/-0.01 A) | interval 2 min average | local time |   |   |
| # kW column = V x A x PF entry.  PF entry: 1.00 (default) |   |   |   |   |
| # start 2025-12-06 00:00   stop 2025-12-19 23:58 |   |   |   |   |
| timestamp | V\_rms | A\_rms | kW | kWh\_total |
| 2025-12-06 00:00 | 121.2 | 0.75 | 0.0909 | 0.003 |
| 2025-12-06 00:02 | 121.2 | 0.76 | 0.0921 | 0.006 |
| 2025-12-06 00:04 | 121.0 | 0.76 | 0.0920 | 0.009 |
| 2025-12-06 00:06 | 121.0 | 0.75 | 0.0907 | 0.012 |
| 2025-12-06 00:08 | 120.8 | 0.76 | 0.0918 | 0.015 |
| 2025-12-06 00:10 | 120.9 | 0.76 | 0.0919 | 0.018 |
| 2025-12-06 00:12 | 121.0 | 0.75 | 0.0907 | 0.021 |
| 2025-12-06 00:14 | 121.1 | 0.76 | 0.0920 | 0.024 |
| 2025-12-06 00:16 | 121.0 | 0.75 | 0.0907 | 0.027 |
| 2025-12-06 00:18 | 121.0 | 0.75 | 0.0907 | 0.030 |
| 2025-12-06 00:20 | 121.1 | 0.75 | 0.0908 | 0.033 |
| 2025-12-06 00:22 | 121.2 | 0.75 | 0.0909 | 0.037 |
| 2025-12-06 00:24 | 121.3 | 0.74 | 0.0898 | 0.040 |
| 2025-12-06 00:26 | 121.1 | 0.76 | 0.0920 | 0.043 |
| 2025-12-06 00:28 | 121.2 | 0.75 | 0.0909 | 0.046 |
| 2025-12-06 00:30 | 121.3 | 0.76 | 0.0922 | 0.049 |
| 2025-12-06 00:32 | 121.3 | 0.75 | 0.0910 | 0.052 |
| 2025-12-06 00:34 | 121.5 | 0.76 | 0.0923 | 0.055 |
| 2025-12-06 00:36 | 121.3 | 0.76 | 0.0922 | 0.058 |
| 2025-12-06 00:38 | 121.4 | 0.76 | 0.0923 | 0.061 |
| 2025-12-06 00:40 | 121.3 | 0.76 | 0.0922 | 0.064 |
| 2025-12-06 00:42 | 121.2 | 0.76 | 0.0921 | 0.067 |
| 2025-12-06 00:44 | 121.2 | 0.76 | 0.0921 | 0.070 |
| 2025-12-06 00:46 | 121.2 | 0.76 | 0.0921 | 0.073 |
| 2025-12-06 00:48 | 121.3 | 0.75 | 0.0910 | 0.076 |
| 2025-12-06 00:50 | 121.3 | 0.75 | 0.0910 | 0.079 |
| 2025-12-06 00:52 | 121.3 | 0.76 | 0.0922 | 0.082 |
| 2025-12-06 00:54 | 121.3 | 0.75 | 0.0910 | 0.085 |
| 2025-12-06 00:56 | 121.2 | 0.75 | 0.0909 | 0.088 |
| 2025-12-06 00:58 | 121.0 | 0.74 | 0.0895 | 0.091 |
| 2025-12-06 01:00 | 120.9 | 0.75 | 0.0907 | 0.094 |
| 2025-12-06 01:02 | 121.1 | 0.75 | 0.0908 | 0.097 |
| 2025-12-06 01:04 | 121.1 | 0.75 | 0.0908 | 0.100 |
| 2025-12-06 01:06 | 120.9 | 0.75 | 0.0907 | 0.104 |
| 2025-12-06 01:08 | 120.8 | 0.75 | 0.0906 | 0.107 |
| 2025-12-06 01:10 | 121.1 | 0.76 | 0.0920 | 0.110 |
| 2025-12-06 01:12 | 121.2 | 0.75 | 0.0909 | 0.113 |
| 2025-12-06 01:14 | 121.3 | 0.75 | 0.0910 | 0.116 |
| 2025-12-06 01:16 | 121.1 | 0.75 | 0.0908 | 0.119 |
| 2025-12-06 01:18 | 121.1 | 0.75 | 0.0908 | 0.122 |
| 2025-12-06 01:20 | 121.1 | 0.75 | 0.0908 | 0.125 |
| 2025-12-06 01:22 | 121.1 | 0.75 | 0.0908 | 0.128 |
| 2025-12-06 01:24 | 121.1 | 0.74 | 0.0896 | 0.131 |
| 2025-12-06 01:26 | 121.2 | 0.76 | 0.0921 | 0.134 |
| 2025-12-06 01:28 | 121.1 | 0.75 | 0.0908 | 0.137 |
| 2025-12-06 01:30 | 121.1 | 0.75 | 0.0908 | 0.140 |
| 2025-12-06 01:32 | 121.1 | 0.76 | 0.0920 | 0.143 |
| 2025-12-06 01:34 | 121.1 | 0.75 | 0.0908 | 0.146 |
| 2025-12-06 01:36 | 121.2 | 0.75 | 0.0909 | 0.149 |
| 2025-12-06 01:38 | 121.1 | 0.75 | 0.0908 | 0.152 |
| 2025-12-06 01:40 | 121.1 | 0.76 | 0.0920 | 0.155 |
| 2025-12-06 01:42 | 121.0 | 0.75 | 0.0907 | 0.158 |
| 2025-12-06 01:44 | 120.8 | 0.74 | 0.0894 | 0.161 |
| 2025-12-06 01:46 | 120.8 | 0.75 | 0.0906 | 0.164 |

… (10,026 more rows in the original file)

## logger\_IronAve\_Rm208.csv

[Open the file](inputs/logger_IronAve_Rm208.csv) · CSV table, 421 KB

| # EL-15 plug logger export   serial EL15-2214   firmware 3.2 |   |   |   |   |
|---|---|---|---|---|
| # location IronAve Rm208   load: cart CC30-23-04402 |   |   |   |   |
| # clamp CT 20 A range (accuracy +/-1% +/-0.01 A) | interval 2 min average | local time |   |   |
| # kW column = V x A x PF entry.  PF entry: 1.00 (default) |   |   |   |   |
| # start 2025-12-06 00:00   stop 2025-12-19 23:58 |   |   |   |   |
| timestamp | V\_rms | A\_rms | kW | kWh\_total |
| 2025-12-06 00:00 | 121.2 | 0.70 | 0.0848 | 0.003 |
| 2025-12-06 00:02 | 121.3 | 0.71 | 0.0861 | 0.006 |
| 2025-12-06 00:04 | 121.3 | 0.72 | 0.0873 | 0.009 |
| 2025-12-06 00:06 | 121.3 | 0.71 | 0.0861 | 0.011 |
| 2025-12-06 00:08 | 121.2 | 0.70 | 0.0848 | 0.014 |
| 2025-12-06 00:10 | 121.1 | 0.70 | 0.0848 | 0.017 |
| 2025-12-06 00:12 | 121.0 | 0.71 | 0.0859 | 0.020 |
| 2025-12-06 00:14 | 120.9 | 0.70 | 0.0846 | 0.023 |
| 2025-12-06 00:16 | 121.0 | 0.71 | 0.0859 | 0.026 |
| 2025-12-06 00:18 | 120.8 | 0.70 | 0.0846 | 0.029 |
| 2025-12-06 00:20 | 120.8 | 0.72 | 0.0870 | 0.031 |
| 2025-12-06 00:22 | 120.9 | 0.70 | 0.0846 | 0.034 |
| 2025-12-06 00:24 | 120.8 | 0.71 | 0.0858 | 0.037 |
| 2025-12-06 00:26 | 120.8 | 0.70 | 0.0846 | 0.040 |
| 2025-12-06 00:28 | 120.9 | 0.71 | 0.0858 | 0.043 |
| 2025-12-06 00:30 | 120.9 | 0.70 | 0.0846 | 0.046 |
| 2025-12-06 00:32 | 120.8 | 0.70 | 0.0846 | 0.048 |
| 2025-12-06 00:34 | 121.0 | 0.71 | 0.0859 | 0.051 |
| 2025-12-06 00:36 | 120.9 | 0.71 | 0.0858 | 0.054 |
| 2025-12-06 00:38 | 120.8 | 0.71 | 0.0858 | 0.057 |
| 2025-12-06 00:40 | 120.9 | 0.72 | 0.0870 | 0.060 |
| 2025-12-06 00:42 | 121.0 | 0.72 | 0.0871 | 0.063 |
| 2025-12-06 00:44 | 121.0 | 0.71 | 0.0859 | 0.066 |
| 2025-12-06 00:46 | 121.0 | 0.71 | 0.0859 | 0.069 |
| 2025-12-06 00:48 | 121.0 | 0.71 | 0.0859 | 0.071 |
| 2025-12-06 00:50 | 121.0 | 0.70 | 0.0847 | 0.074 |
| 2025-12-06 00:52 | 120.7 | 0.72 | 0.0869 | 0.077 |
| 2025-12-06 00:54 | 120.7 | 0.71 | 0.0857 | 0.080 |
| 2025-12-06 00:56 | 120.9 | 0.71 | 0.0858 | 0.083 |
| 2025-12-06 00:58 | 120.7 | 0.71 | 0.0857 | 0.086 |
| 2025-12-06 01:00 | 120.7 | 0.72 | 0.0869 | 0.089 |
| 2025-12-06 01:02 | 120.9 | 0.70 | 0.0846 | 0.091 |
| 2025-12-06 01:04 | 120.8 | 0.71 | 0.0858 | 0.094 |
| 2025-12-06 01:06 | 120.9 | 0.70 | 0.0846 | 0.097 |
| 2025-12-06 01:08 | 120.7 | 0.70 | 0.0845 | 0.100 |
| 2025-12-06 01:10 | 120.8 | 0.71 | 0.0858 | 0.103 |
| 2025-12-06 01:12 | 120.9 | 0.71 | 0.0858 | 0.106 |
| 2025-12-06 01:14 | 121.1 | 0.70 | 0.0848 | 0.108 |
| 2025-12-06 01:16 | 121.2 | 0.71 | 0.0861 | 0.111 |
| 2025-12-06 01:18 | 121.3 | 0.71 | 0.0861 | 0.114 |
| 2025-12-06 01:20 | 121.4 | 0.71 | 0.0862 | 0.117 |
| 2025-12-06 01:22 | 121.3 | 0.70 | 0.0849 | 0.120 |
| 2025-12-06 01:24 | 121.4 | 0.71 | 0.0862 | 0.123 |
| 2025-12-06 01:26 | 121.2 | 0.72 | 0.0873 | 0.126 |
| 2025-12-06 01:28 | 121.2 | 0.71 | 0.0861 | 0.129 |
| 2025-12-06 01:30 | 121.1 | 0.72 | 0.0872 | 0.131 |
| 2025-12-06 01:32 | 121.2 | 0.71 | 0.0861 | 0.134 |
| 2025-12-06 01:34 | 121.2 | 0.71 | 0.0861 | 0.137 |
| 2025-12-06 01:36 | 121.3 | 0.71 | 0.0861 | 0.140 |
| 2025-12-06 01:38 | 121.3 | 0.71 | 0.0861 | 0.143 |
| 2025-12-06 01:40 | 121.3 | 0.71 | 0.0861 | 0.146 |
| 2025-12-06 01:42 | 121.2 | 0.70 | 0.0848 | 0.149 |
| 2025-12-06 01:44 | 121.3 | 0.70 | 0.0849 | 0.151 |
| 2025-12-06 01:46 | 121.4 | 0.71 | 0.0862 | 0.154 |

… (10,026 more rows in the original file)

## logger\_MulberryCreek\_Rm6.csv

[Open the file](inputs/logger_MulberryCreek_Rm6.csv) · CSV table, 409 KB

| # EL-15 plug logger export   serial EL15-2211   firmware 3.2 |   |   |   |   |
|---|---|---|---|---|
| # location MulberryCreek Rm6   load: cart CC30-22-02985 |   |   |   |   |
| # clamp CT 20 A range (accuracy +/-1% +/-0.01 A) | interval 2 min average | local time |   |   |
| # kW column = V x A x PF entry.  PF entry: 1.00 (default) |   |   |   |   |
| # start 2025-12-06 00:00   stop 2025-12-19 23:58 |   |   |   |   |
| timestamp | V\_rms | A\_rms | kW | kWh\_total |
| 2025-12-06 00:00 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:02 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:04 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:06 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:08 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:10 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:12 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:14 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:16 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:18 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:20 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:22 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:24 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:26 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:28 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:30 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:32 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:34 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:36 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:38 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:40 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:42 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:44 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:46 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:48 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:50 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:52 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:54 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:56 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 00:58 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:00 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:02 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:04 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:06 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:08 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:10 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:12 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:14 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:16 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:18 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:20 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:22 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:24 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:26 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:28 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:30 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:32 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:34 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:36 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:38 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:40 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:42 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:44 | 0.0 | 0.00 | 0.0000 | 0.000 |
| 2025-12-06 01:46 | 0.0 | 0.00 | 0.0000 | 0.000 |

… (10,026 more rows in the original file)

## option\_costs.xlsx

[Open the file](inputs/option_costs.xlsx) · Excel workbook, 6 KB

**Sheet: Options**

| CC-30 ECO, quoted adders per cart |   |   |   |   |
|---|---|---|---|---|
| Luz Schultz, Purchasing, 2026-01-12 |   |   |   |   |
| Option | Item | Qty per cart | Unit \$ | Quote |
| Now | 45 W USB-C brick, OEM | 30 | 7.85 | PO 118824, 42k/yr |
| A | Lumenwright LX-45G | 30 | 14.6 | LWQ-5521, 40k/yr |
| B | Corvane CPS-1200T supply | 1 | 214 | CQ-90417 |
| B | Corvane PDM-60 module | 30 | 9.35 | CQ-90417, 40k/yr |
| B | 48 V bus bar, fusing, harness (bricks, outlet strips and SEQ-2 come out) | 1 | 61 | In-house est. |
| B | Credit, outlet strips and SEQ-2 removed | 1 | -93 | Std cost |
| C | Halvern VS-2, fits between cord and CB1 | 1 | 41.8 | HC-2026-014, 1k/yr |

**Sheet: Rates and volumes**

| Item | Value | Note |
|---|---|---|
| CC-30 shipped, 2025 | 1380 | carts |
| CC-30 with SEQ-2 in the field | 5900 | est., Field Service |
| Embedded engineering | 96 | \$/h loaded |
| Electronics lab | 78 | \$/h loaded |
| Last SEQ-2 firmware change (ECO-2231, firmware 1.4) | 94 | h total, 70 embedded + 24 lab |
| Field Service visit | 145 | \$ each, district carts within 60 mi |
| Cart list price | 1895 | \$ |

## school\_calendars\_2025-26.xlsx

[Open the file](inputs/school_calendars_2025-26.xlsx) · Excel workbook, 15 KB

**Sheet: Days**

| Date | Day | Coronado Heights Middle School | Mulberry Creek Elementary | Iron Avenue High School |
|---|---|---|---|---|
| 2025-07-01 | Tue | S | S | S |
| 2025-07-02 | Wed | S | S | S |
| 2025-07-03 | Thu | S | S | S |
| 2025-07-04 | Fri | S | S | S |
| 2025-07-05 | Sat | S | S | S |
| 2025-07-06 | Sun | S | S | S |
| 2025-07-07 | Mon | S | S | S |
| 2025-07-08 | Tue | S | S | S |
| 2025-07-09 | Wed | S | S | S |
| 2025-07-10 | Thu | S | S | S |
| 2025-07-11 | Fri | S | S | S |
| 2025-07-12 | Sat | S | S | S |
| 2025-07-13 | Sun | S | S | S |
| 2025-07-14 | Mon | S | S | S |
| 2025-07-15 | Tue | S | S | S |
| 2025-07-16 | Wed | S | S | S |
| 2025-07-17 | Thu | S | S | S |
| 2025-07-18 | Fri | S | S | S |
| 2025-07-19 | Sat | S | S | S |
| 2025-07-20 | Sun | S | S | S |
| 2025-07-21 | Mon | S | S | S |
| 2025-07-22 | Tue | S | S | S |
| 2025-07-23 | Wed | S | S | S |
| 2025-07-24 | Thu | S | S | S |
| 2025-07-25 | Fri | S | S | S |
| 2025-07-26 | Sat | S | S | S |
| 2025-07-27 | Sun | S | S | S |
| 2025-07-28 | Mon | S | S | S |
| 2025-07-29 | Tue | S | S | S |
| 2025-07-30 | Wed | S | S | S |
| 2025-07-31 | Thu | S | S | S |
| 2025-08-01 | Fri | S | S | S |
| 2025-08-02 | Sat | S | S | S |
| 2025-08-03 | Sun | S | S | S |
| 2025-08-04 | Mon | S | S | S |
| 2025-08-05 | Tue | S | S | S |
| 2025-08-06 | Wed | S | S | S |
| 2025-08-07 | Thu | S | S | S |
| 2025-08-08 | Fri | S | S | S |
| 2025-08-09 | Sat | S | S | S |
| 2025-08-10 | Sun | S | S | S |
| 2025-08-11 | Mon | T | S | T |
| 2025-08-12 | Tue | T | S | T |
| 2025-08-13 | Wed | T | S | T |
| 2025-08-14 | Thu | I | S | I |
| 2025-08-15 | Fri | I | S | I |
| 2025-08-16 | Sat | W | S | W |
| 2025-08-17 | Sun | W | S | W |
| 2025-08-18 | Mon | I | T | I |
| 2025-08-19 | Tue | I | T | I |
| 2025-08-20 | Wed | I | I | I |
| 2025-08-21 | Thu | I | I | I |
| 2025-08-22 | Fri | I | I | I |
| 2025-08-23 | Sat | W | W | W |
| 2025-08-24 | Sun | W | W | W |
| 2025-08-25 | Mon | I | I | I |
| 2025-08-26 | Tue | I | I | I |
| 2025-08-27 | Wed | I | I | I |
| 2025-08-28 | Thu | I | I | I |

… (306 more rows in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| I | Instruction day. Laptops come out in the morning, go back after the last period. |
| T | Teacher workday. Building open, no students, laptops stay in the cart. |
| W | Weekend |
| H | Holiday |
| B | Break |
| S | Summer (outside the first and last student day) |

**Sheet: Carts**

|   | Coronado Heights Middle School | Mulberry Creek Elementary | Iron Avenue High School |
|---|---|---|---|
| District | USD 612 Saline Valley | USD 447 Mulberry Creek | USD 612 Saline Valley |
| Cart | CC30-23-04417, Rm 114 | CC30-22-02985, Rm 6 | CC30-23-04402, Rm 208 |
| Laptops assigned | 30 | 28 (bays 14 and 30 empty) | 22 (see dock report for bays) |
| Laptops out / back (typical) | 07:44 / 15:04 | 07:46 / 15:10 | 07:36 / 14:50 |
| First bell | 07:55 | 07:55 | 07:45 |
| Circuit | 15 A, shared with nothing | 20 A, two other receptacles | 15 A, shared with projector drop |
| Building hours | Open plan, no setbacks on power | BAS occupied mode 06:20 to 22:00 on I and T days, unoccupied otherwise (HVAC, lights, controlled outlets) | No setbacks on power |
| Over breaks | Cart stays plugged in, laptops in it | Cart stays plugged in, laptops in it | Cart stays plugged in, laptops in it |
| Over summer | Cart stays plugged in, laptops in it | Cart unplugged and moved to gym for floor waxing | Laptops collected for re-imaging. Empty cart stays plugged in. |
| Used on J2 | Nothing | Nothing | Document camera and projector, some days |
| Energy charge, \$/kWh | 0.112 | 0.121 | 0.112 |
| Contact | Front office | Madison Cook, district technology | Front office |

## vendor\_packets\_A\_B\_C.pdf

[Open the file](inputs/vendor_packets_A_B_C.pdf) · PDF, 44 KB

```
--- page 1 of 3 ---
Lumenwright Power LX-45G
45 W USB-C PD 3.0 wall charger, GaN primary switch. Preliminary data, rev 0.9, October 2025
Parameter
Condition
Typical
Max / min
Output
PD fixed supplies
5 V 3 A, 9 V 3 A, 15 V 3 A, 20 V
2.25 A
Input
100 to 240 V, 50/60 Hz
1.2 A max
Peak efficiency
230 V, 20 V 1.5 A, at board
94.0 %
Average efficiency, 25/50/75/100 %
230 V, 20 V, at board
93.4 %
92.5 % min
Average efficiency, 25/50/75/100 %
115 V, 20 V, at board
92.6 %
91.8 % min
10 % load efficiency
115 V, 20 V
91 %
No-load input power
230 V
30 mW
50 mW max
Power factor
115 V, full load
0.57
No PFC stage
(below 75 W)
Safety / efficiency marks
UL 62368-1, Level VI, CoC Tier 2
Why switch
Less heat in a closed cabinet, half the volume of a silicon brick, and up to 60 % lower no-load power. In a 30-bay
cart every charger is plugged in all year, so every milliwatt counts thirty times.
At-board figures exclude the output cable. 1.8 m cable supplied captive or detachable. Quote LWQ-5521. Lumenwright Power is not responsible for
printing errors.

--- page 2 of 3 ---
Corvane DC Classroom
CPS-1200T front-end supply and PDM-60 USB-C port modules. Application brief for charging furniture, AB-31
Thirty bricks means thirty small, inefficient converters. Corvane replaces them with one 80 PLUS Titanium supply
and a 48 V bus. One power factor corrected input, one place to cool, one place to service.
CPS-1200T, 115 V certification point
10 %
20 %
50 %
100 %
80 PLUS Titanium requirement
90 %
92 %
94 %
90 %
CPS-1200T certified result
90.9 %
94.1 %
95.4 %
94.6 %
Item
Data
CPS-1200T input
100 to 127 / 200 to 240 V AC. Power factor 0.99 at 50 % load and above. 1200 W from 100 V up.
CPS-1200T output
48 V, 25 A. Remote on/off pin is for fault shutdown only. Restart time 4 s.
PDM-60
Up to 60 W per port, peak efficiency 95.8 %. Contract voltage 5 to 20 V.
Charging
All 30 ports can charge at once at up to 33 W average per port.
Customers moving server racks from Gold to Titanium supplies typically see 4 to 8 % lower energy use. Savings in
other applications depend on load profile.
AB-31 rev 2, 2025. Quote CQ-90417.

--- page 3 of 3 ---
Halvern Controls VS-2 StandbyStop
In-line load-sensing cut-off, 15 A. Installation and data sheet HC-114-D
The VS-2 watches the current going to whatever is plugged into it. When the load drops to its standby level the VS-2
opens its relay and takes the standby load to zero. Nothing to program.
Specification
Value
Rating
120 V, 60 Hz, 15 A resistive, 12 A continuous, 1 HP
Trip current
Adjustable 0.5 to 5.0 A. Factory 1.0 A
Trip delay
15 min below trip current
Restoring power
Press the front button. Remote button kit RB-1 available (momentary, 25 ft)
After a power failure
Returns in the off state
Own consumption
Less than 1 W with outlet off, less than 2 W with outlet on
Listing
UL 60730, cULus
Dimensions
5.1 x 2.6 x 1.9 in.
Typical results
Application
Standby removed
Energy saved
Home theater, TV with console and sound bar
100 %
35 to 50 %
Office workstation with printer and monitors
100 %
25 to 40 %
Laptop or tablet charging station
100 %
45 to 70 %
Savings are estimates for loads left plugged in all year and will vary with use. Set the trip current above the standby current of the load and below its
lowest working current. Quote HC-2026-014.
```
