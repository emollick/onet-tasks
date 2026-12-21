# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Buying\_rules\_and\_fund\_sheet\_FY26.pdf

[Open the file](inputs/Buying_rules_and_fund_sheet_FY26.pdf) · PDF, 4 KB

```
Nokomis Community and Technical College   Business Office   FY26 sheet for Computing
Page 1
Buying rules and fund sheet, FY26
Cheryl Morris, Purchasing. For Computing, CSCI 2260 equipment. 19 January 2026.
The two funds
Equipment Renewal Award
Instructional Supplies
Number
ER-26-014
21-2260, FY26
Available
$3,500.00
$8,200.00
What it buys
Durable equipment with a unit price of $100 or more
and a working life of three years or more. No parts,
consumables, books, software subscriptions or
warranties.
Anything used for instruction, including equipment,
parts and kits that students take away on loan.
Where it lives
Tagged, assigned to a named room or office, and kept
on College premises. This goes for everything bought
on an ER-numbered award, past or present. Auditors
walk the rooms.
No restriction. Loans need a signed loan form.
Approval
Award committee. Meets Thursday 12 February, then
Thursday 12 March. Nothing may be ordered against
the award before the committee votes.
Dean's signature.
The funds stay separate. A shortfall in one cannot be met from the other. A line may be charged to one fund or split by
unit count, and one purchase order can carry both funds.
The year end
FY26 closes Tuesday 30 June. FY26 money pays for goods received, and services performed, on or before that date.
Late arrivals fall on next year's budget, and there is no FY27 figure for this course yet. The award does not carry over.
Quotes
Under $5,000 to one supplier: one written quote.
$5,000 to $24,999 to one supplier: two written quotes for the same item, both attached, lowest price unless you explain
why not. The test is the total you are buying from that supplier for the project, whatever fund pays and however many
orders it is cut into. Cutting it up to stay under is called splitting, and it is an audit finding.
The quote has to be live on the day the purchase order is issued.
Timing
A complete, signed requisition becomes a purchase order within five working days. If any part of an order is charged to
an award, the whole order waits for the committee. The College is closed Monday 16 February.
What I need on each line
Supplier, quote number, the supplier's part number, description, unit, quantity, unit price, line total, fund. Surcharges
and freight go on lines of their own. One requisition per supplier. Leave sales tax off: the College is exempt and all
three suppliers have or will get our certificate.
Postage and courier labels go through the mailroom and are charged when used, not when the kit is bought.
```

## CSCI2260\_lab\_outline\_v1.4.docx

[Open the file](inputs/CSCI2260_lab_outline_v1.4.docx) · Word document, 41 KB

#### CSCI 2260 Computer Organization and Embedded Systems

Laboratory outline, version 1.4. Malia Miller, 11 December 2025. Approved by the Computing curriculum committee 9 December 2025 (minute 25-31), with typographical corrections since.

4 credits. First offered fall 2026, replacing the simulator version of the course. Fall classes run Monday 24 August to Friday 11 December 2026, fifteen weeks plus finals.

##### Sections, fall 2026

| **Section** | **Meets**                             | **Seats** | **Instructor** |
|-------------|---------------------------------------|-----------|----------------|
| 01          | Mon/Wed, T-214                        | 24        | Malia Miller   |
| 02          | Tue/Thu, T-214                        | 24        | Malia Miller   |
| 03          | Online, live sessions Tue/Thu evening | 20        | Pedro Alvarez  |

T-214 has twelve two-person benches and an instructor station. Sections 01 and 02 never overlap. Section 03 students are all over the state and do not come to campus; last fall's section ran from Warroad to Albert Lea.

##### Weekly topics

The textbook has to carry the reading for all of these. I do not want to be writing my own chapters in August.

| **Week** | **Topic**                                                        | **Lab**    |
|----------|------------------------------------------------------------------|------------|
| 1        | Bits, bytes, two's complement, hex by hand; what is on the board | 1          |
| 2        | Registers, data processing and the flags; If-Then blocks         | 2          |
| 3        | Load/store, addressing modes, memory-mapped I/O                  | 3          |
| 4        | Performance: cycles, CPI, what a wait state costs                | 4          |
| 5        | Exceptions and interrupts; priority and preemption               | 5          |
| 6        | Calling convention, the stack; faults and how to read one        | 6          |
| 7        | Asynchronous serial                                              | 7          |
| 8        | Synchronous serial: SPI                                          | 8          |
| 9        | Pipelining: stages, hazards, forwarding, branch cost             | 8 (cont.)  |
| 10       | Open-drain buses: I2C                                            | 9          |
| 11       | Timers, PWM, analog input                                        | 10         |
| 12       | Fixed point and floating point                                   | 11         |
| 13       | Memory hierarchy: caches, locality, miss rate                    | 11 (cont.) |
| 14       | Context switching                                                | 12         |
| 15       | Memory protection; what an operating system needs from hardware  | 12 (cont.) |

##### How the kit is used

- Every student has a kit of their own from week 1: board, cable, breadboards, parts. The circuit grows through the term, so kits are not shared between sections. Kits are on loan and come back in finals week.

- In sections 01 and 02 the kits live in the T-214 cage through week 11. From week 12 the students carry them home between sessions, because Lab 12 cannot be finished in class time.

- Measuring instruments stay at the bench. Labs 7 to 10 are done in pairs on campus, one instrument to a bench, each student measuring their own circuit. Section 03 students work alone.

- Kept wired means kept wired. If a lab says a circuit stays, its parts are not available for a later lab.

##### The twelve labs

###### Lab 1. First light (week 1)

Plug the board into the computer with one USB cable and nothing else. Build and flash the starter project. Set a breakpoint, step through the startup code one instruction at a time, and watch R0 to R15 and a memory window change. Send a line of text back to the computer over the same cable.

**Hand in:** A screenshot at the breakpoint with the stack pointer and program counter marked.

**Parts, per student:** None.

###### Lab 2. The long way to divide (weeks 2 to 3)

Write an averaging routine in assembler and call it from C. First version divides by repeated subtraction; second uses the UDIV instruction. Both must saturate their result using an IT block, no branches.

**Hand in:** Both listings and the instruction count of each for a 64-entry array.

**Parts, per student:** None.

###### Lab 3. Three ways to set a bit (week 3)

Four LEDs on one GPIO port. Switch one by read-modify-write of the output data register, one through the set/reset register, and one by writing to the output pin's own bit-band alias address. The fourth is toggled from a timer interrupt. Work out the alias address by hand first. Then show, on the hardware, which of the three can lose an update when the interrupt lands in the wrong place.

**Hand in:** The address calculation, the disassembly of each write, and evidence of the lost update.

**Parts, per student:** Breadboard; 4 LEDs; 4 resistors, 330 ohm. Stays wired to the end of term: the LEDs are the status lights in every later lab.

###### Lab 4. Counting cycles (week 4)

Time a 1,024-word copy with the core's DWT cycle counter: plain loop, unrolled loop, and the library routine. Repeat at two clock speeds and explain why the cycle counts differ.

**Hand in:** A table of cycles per word, and one paragraph.

**Parts, per student:** None.

###### Lab 5. Buttons and interrupts (week 5)

Two pushbuttons, each with an external pull-up and an RC debounce, on two interrupt lines at different priorities. Make the high-priority handler preempt the low one and prove it with the LEDs.

**Hand in:** Code and a timing sketch.

**Parts, per student:** 2 tactile switches; 2 resistors, 10k; 2 capacitors, 100 nF. Stays wired to the end of term.

###### Lab 6. Reading the wreckage (week 6)

Turn on the divide-by-zero and unaligned-access traps. Cause each one. In the handler, read the Configurable Fault Status Register and the stacked program counter and report over serial which instruction did it.

**Hand in:** The report for each fault and the line of source it points to.

**Parts, per student:** None.

###### Lab 7. Serial by eye (week 7)

Send a name at 115,200 baud to a loopback and capture the line. Read the bits off the waveform by hand before turning on the decoder. Measure the bit time and the baud error.

**Hand in:** An annotated capture.

**Parts, per student:** 2 resistors, 330 ohm, in series with the loopback leads. Comes apart at the end.

###### Lab 8. A fast bus (weeks 8 to 9)

Drive the 240 x 240 color display over SPI with the core at 80 MHz. Run the bus at 5, 10 and 20 MHz. At each speed capture the start of a frame with all four lines on the one screen (clock, data, D/C, chip select) and decode it. Between commands release chip select and confirm the display ignores traffic meant for something else. Measure the time to send a full frame at each speed and compare it with the arithmetic.

**Hand in:** For each of the three speeds: the capture, the first 32 bytes decoded and marked command or data, and the frame time.

**Parts, per student:** Display module, SPI, 240 x 240; second breadboard (the first is full by now); 1 capacitor, 100 nF; 1 capacitor, 10 uF. Stays wired to the end of term.

###### Lab 9. The pull-up (week 10)

Read the temperature sensor over I2C at 400 kHz. A 100 pF capacitor from each line to ground stands in for a long cable; with the board, the sensor and the wiring, allow 150 pF a line. Fit your own pull-ups to 3.3 V: 10k, then 4.7k, then 2.2k. For each, predict the 30 to 70 percent rise time, measure it, and say whether the bus meets the fast-mode specification. The point of the lab is that the sensor reads correctly on the desk with all three.

**Hand in:** Waveform, predicted and measured rise time for each value, and which one you would ship.

**Parts, per student:** Temperature sensor module, I2C; 2 each of 10k, 4.7k and 2.2k; 2 capacitors, 100 pF. The sensor, the capacitors and the 2.2k pair stay wired to the end of term.

###### Lab 10. Moving air (week 11)

Run the 5 V fan from the board's 5 V pin, switched on the low side by a MOSFET with its gate on a timer output at 3.3 V. Set the speed with a potentiometer through the ADC. On a second timer output, build an RC low-pass filter and compare the ripple with the prediction at two PWM frequencies.

**Hand in:** Speed against duty cycle; two ripple measurements.

**Parts, per student:** N-channel MOSFET, TO-220; Schottky diode; 40 mm fan, 5 V; potentiometer, 10k; 1 resistor, 100 ohm (gate); 1 resistor, 10k (gate pull-down); for the filter 1 resistor, 10k and 1 capacitor, 100 nF. The fan circuit and the potentiometer stay; the filter comes apart.

###### Lab 11. Fixed or floating (weeks 12 to 13)

A 32-tap filter in Q15 and in single-precision float. Time the float version with the hardware floating-point unit and again compiled for software floating point. Compare cycles, code size and error.

**Hand in:** A table of the three versions and a recommendation.

**Parts, per student:** None.

###### Lab 12. Two tasks, fenced (weeks 14 to 15)

Write a context switch by hand. One task reads the sensor and drives the fan; the other runs the display and buttons, with the LEDs for status. Then put a memory protection region around each task's stack, make one task stray, and catch it. This is the practical exam: everything built since Lab 3 is in use.

**Hand in:** A working thermostat, the fault report from the stray access, and a ten-minute oral.

**Parts, per student:** Everything still on the breadboards.

Jumper wires throughout: one assorted male-to-male set per kit.

## Quote\_LSQ-26-0117\_Lake\_Street\_Electronics.pdf

[Open the file](inputs/Quote_LSQ-26-0117_Lake_Street_Electronics.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Lake Street Electronics Supply   LSQ-26-0117
Page 1
Lake Street Electronics Supply
QUOTATION LSQ-26-0117
12 January 2026
Valid through 11 February 2026
Terms net 30
2716 East Lake Street, Minneapolis, MN 55406   612-555-0148  
quotes@lakestreetelec.com
For: Nokomis Community and Technical College, Computing, attn. Bryan Allen, T-214, Minneapolis, MN
Quantities not yet given, so this is priced as a list. Unit prices hold for any quantity up to 250. Stock is as of this morning and is
not reserved until we have a purchase order.
Part no.
Description
Unit
Price
S
Availability
DEVELOPMENT BOARDS AND PROBES
LS-20118
NUCLEO-G071RB, ST Nucleo-64 board
ea
$10.95
S
140 in stock
LS-20124
NUCLEO-L476RG, ST Nucleo-64 board
ea
$14.90
S
210 in stock
LS-20131
NUCLEO-G474RE, ST Nucleo-64 board
ea
$16.40
S
85 in stock
LS-20137
NUCLEO-F446RE, ST Nucleo-64 board
ea
$15.85
S
48 in stock,
balance 8-9 wks
LS-20302
Raspberry Pi Pico 2 H (headers fitted)
ea
$6.10
300+ in stock
LS-20310
Raspberry Pi Debug Probe, with leads
ea
$12.40
120 in stock
LS-20405
BBC micro:bit V2, board only
ea
$17.25
S
64 in stock
LS-20411
Edge-connector breakout for micro:bit, breadboard pitch
ea
$6.50
S
50 in stock
LS-20502
USB logic analyzer, 8 ch, 24 MS/s max, with leads (open-source
software)
ea
$10.90
S
90 in stock
DISPLAY AND SENSOR MODULES
LS-31007
OLED 0.96 in 128x64, SSD1306, 4-pin: GND VCC SCL SDA. Header
fitted
ea
$3.35
S
400+ in stock
LS-31022
TFT 1.3 in IPS 240x240, ST7789, 3.3 V, 7-pin: GND VCC SCL SDA RES
DC BLK. Header fitted
ea
$4.15
S
260 in stock
LS-31026
TFT 1.3 in IPS 240x240, ST7789, 3.3 V, 8-pin: GND VCC SCL SDA RES
DC CS BLK. Header fitted
ea
$5.90
S
110 in stock
LS-31040
TFT 2.8 in 240x320 with touch, ILI9341, 14-pin. Header fitted
ea
$11.80
S
75 in stock
LS-32003
Temperature sensor module, TMP102, I2C, 3.3 V. 4.7k pull-ups on
SDA/SCL. Header fitted
ea
$3.95
S
180 in stock
LS-32004
Temperature sensor module, TMP102, I2C, 3.3 V. 10k pull-ups on
SDA/SCL via cut-trace JP1. Header fitted
ea
$5.60
130 in stock
LS-32005
TMP102 bare IC, SOT-563, cut tape
ea
$1.45
500+ in stock
LS-32018
Temperature/humidity module, DHT22, single-wire
ea
$6.75
S
95 in stock
POWER, MOTION, SEMICONDUCTORS
LS-41002
DC fan 40 x 10 mm, 5 V, 120 mA, 2-wire, bare leads
ea
$3.10
S
160 in stock
LS-41003
DC fan 40 x 10 mm, 12 V, 80 mA, 2-wire, bare leads
ea
$2.45
S
220 in stock
LS-42011
MOSFET N-ch IRF520N, TO-220
ea
$0.58
600+ in stock
LS-42014
MOSFET N-ch IRLZ44N, TO-220
ea
$0.96
350 in stock
LS-42016
MOSFET P-ch IRF9540N, TO-220
ea
$1.10
200 in stock
LS-42101
Diode Schottky 1N5819, DO-41
100/pk
$8.40
in stock
LS-42104
Diode signal 1N4148, DO-35
100/pk
$3.60
in stock
LS-42201
LED 5 mm red, diffused
100/pk
$4.20
S
in stock
LS-42202
LED 5 mm green, diffused
100/pk
$4.40
S
in stock
PASSIVES AND SWITCHES
LS-51100
Resistor 1/4 W 1%, 100 ohm
100/pk
$2.10
in stock
LS-51330
Resistor 1/4 W 1%, 330 ohm
100/pk
$2.10
in stock
LS-51222
Resistor 1/4 W 1%, 2.2k
100/pk
$2.10
in stock
LS-51472
Resistor 1/4 W 1%, 4.7k
100/pk
$2.10
in stock
LS-51103
Resistor 1/4 W 1%, 10k
100/pk
$2.10
in stock
LS-52101
Capacitor ceramic C0G 100 pF, 50 V, 5 mm
100/pk
$6.80
in stock

--- page 2 of 2 ---
Lake Street Electronics Supply   LSQ-26-0117
Page 2
Part no.
Description
Unit
Price
S
Availability
LS-52102
Capacitor ceramic X7R 1 nF, 50 V, 5 mm
100/pk
$6.10
in stock
LS-52104
Capacitor ceramic X7R 100 nF, 50 V, 5 mm
100/pk
$7.20
in stock
LS-52210
Capacitor electrolytic 10 uF, 25 V, radial
50/pk
$4.75
in stock
LS-53010
Potentiometer 10k linear, breadboard pins, with knob
ea
$0.85
S
300+ in stock
LS-53022
Tactile switch 6 x 6 mm, 2-leg breadboard type
50/pk
$6.50
S
in stock
BREADBOARDS, CABLES, KITTING
LS-61002
Breadboard 830-point, interlocking
ea
$3.95
S
240 in stock
LS-61004
Breadboard 400-point, interlocking
ea
$2.60
S
300+ in stock
LS-61020
Jumper wire set M-M, 65 pc assorted
set
$3.60
S
190 in stock
LS-61024
Jumper wire ribbon M-F, 40 way, 20 cm
ea
$2.95
S
150 in stock
LS-62001
USB-A to Mini-B cable, 1 m, charge only
ea
$1.20
S
400+ in stock
LS-62002
USB-A to Mini-B cable, 1 m, data
ea
$2.35
S
180 in stock
LS-62005
USB-A to Micro-B cable, 1 m, data
ea
$2.25
S
300+ in stock
LS-62020
Adapter, USB-C plug to USB-A socket, USB 3.0
ea
$2.80
S
120 in stock
LS-62031
USB-C hub, 4-port USB-A
ea
$11.40
S
60 in stock
LS-63001
Kit box, polypropylene, hinged, 270 x 180 x 50 mm
ea
$2.20
500+ in stock
LS-63008
Antistatic bag 4 x 6 in, zip
100/pk
$9.60
in stock
LS-63015
Corrugated mailer, fits LS-63001
25/pk
$21.50
in stock
Terms
S Import surcharge of 4% of the line value is added to lines marked S, shown as one line on the invoice.
Freight $75.00 flat per purchase order under $5,000, waived above that. Split shipments on one order do not add freight.
Sales tax Added at the Minneapolis rate unless we hold a current exemption certificate.
Lead times In weeks from receipt of purchase order. Everything marked in stock ships within five working days.
Returns Unopened, within 30 days. Boards and bare semiconductors are not returnable once the bag is open.
```

## Quote\_PTM-7731\_Prairie\_Test.pdf

[Open the file](inputs/Quote_PTM-7731_Prairie_Test.pdf) · PDF, 3 KB

```
Prairie Test and Measurement   PTM-7731
Page 1
Prairie Test and Measurement
QUOTATION PTM-7731
15 January 2026
Valid through 16 March 2026
Terms net 30
9320 Penn Avenue South, Bloomington, MN 55431   952-555-0119  
sales@prairietest.com
For: Nokomis Community and Technical College, Computing, attn. Bryan Allen, T-214, Minneapolis, MN
Authorized reseller for Tamarack Instruments. Prices each, any quantity. Delivered Minneapolis, freight included.
Our no.
Description
Price
Delivery after order
P-5108
Mixed-signal oscilloscope, 4 ch 100 MHz 1 GS/s, plus 16 logic channels at 500
MS/s. Bus decoding included. Benchtop, mains powered, 3.4 kg
$949.00
2 weeks
P-5102
Oscilloscope, 2 ch 100 MHz 1 GS/s, benchtop, with probes
$349.00
2 weeks
P-5021
USB oscilloscope, 2 ch 20 MHz 48 MS/s, with probes. Windows software only
$84.00
in stock
P-5330
Logic analyzer, 8 ch, 24 MS/s max, USB
$12.50
in stock
P-6002
Tamarack PocketLab PL-2 USB instrument, with flywires and cable, one-year
warranty
$289.00
14 to 16 weeks
P-6008
Tamarack LA-8 mixed-signal logic analyzer, with leads
$164.00
14 to 16 weeks
P-2046
NUCLEO-F446RE development board
$14.10
24 weeks, factory order,
minimum 25
P-2076
NUCLEO-L476RG development board
$13.80
in stock, minimum 10
P-2300
Multimeter, handheld, 4,000 count
$31.00
in stock
P-2410
Soldering station, 70 W
$118.00
1 week
School trade-in: we take working two-channel scopes against P-5108 at $40 each, any age. Ask for a separate form.
Orders over $2,500 need a purchase order. Exemption certificate on file for Nokomis, expires 2028.
```

## Quote\_TQ-118842\_Tamarack\_Instruments.pdf

[Open the file](inputs/Quote_TQ-118842_Tamarack_Instruments.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tamarack Instruments   TQ-118842
Page 1
Tamarack Instruments
QUOTATION TQ-118842
13 January 2026
Valid through 12 February 2026
Terms net 30
411 Canal Park Drive, Duluth, MN 55802   218-555-0172  
education@tamarackinst.com
For: Nokomis Community and Technical College, Computing, attn. Bryan Allen, T-214, Minneapolis, MN
Academic pricing. Quantity price is set by the number of that item on a single purchase order.
Item
Description
1 to 9
10 to 24
25 and up
PL-2
PocketLab PL-2 USB instrument, with 2 x 16 flywires and USB-A cable
$299.00
$279.00
$259.00
LA-8
LA-8 mixed-signal logic analyzer, with leads, clips and USB-A cable
$169.00
$149.00
$139.00
PL-BNC
BNC adapter for PL-2, with two x10 probes
$38.00
$38.00
$36.00
PL-CASE
Zip case for PL-2
$12.00
$12.00
$11.00
PL-W3
Extended warranty, PL-2, to three years (one year is standard)
$24.00
$24.00
$24.00
Lead time 10 to 12 weeks from receipt of purchase order. Both items are built to order.
Freight $6.00 per instrument, waived on orders of 25 or more instruments.
Extensions We can usually extend a quotation once, on written request received before it expires.
Tax Not charged to exempt schools with a certificate on file.

--- page 2 of 2 ---
Tamarack Instruments   TQ-118842
Page 2
PocketLab PL-2
Oscilloscope, logic analyzer, pattern generator, function generator and supply in one USB box the size of a paperback.
Specification
PL-2
PL-1 (discontinued 2023, for reference)
Digital channels
16, 3.3 V logic, 5 V tolerant
16, 3.3 V logic, 5 V tolerant
Digital sample rate
125 MS/s, any number of channels
100 MS/s, any number of channels
Digital buffer
64 K samples per channel
16 K samples per channel
Decoders
UART, SPI, I2C, CAN, 1-Wire, JTAG
UART, SPI, I2C, CAN
Scope channels
2, differential, 14-bit
2, differential, 14-bit
Scope sample rate
125 MS/s
100 MS/s
Scope bandwidth, -3 dB
9 MHz on supplied flywires; 30 MHz with PL-BNC
9 MHz on supplied flywires; 30 MHz with PL-BNC
Scope input
1 Mohm, 24 pF, +/-25 V
1 Mohm, 24 pF, +/-25 V
Function generator
2 ch, 14-bit, +/-5 V
2 ch, 14-bit, +/-5 V
Power
From USB, 500 mA
From USB, 500 mA
Software
WaveBench 4, no license fee
WaveBench 4, no license fee
Runs on
Windows 10 and 11, macOS 12 or later, Linux
x86-64
Windows 10 and 11, macOS 12 or later, Linux
x86-64
LA-8 Mixed-Signal Logic Analyzer
Every input records digital and analog at once, so the waveform sits right under the decoded bus. Eight channels, sampling to
100 MS/s. Our best seller in teaching labs.
Specification
LA-8
Inputs
8, each digital and analog
Digital sample rate
100 MS/s with 1 to 3 channels on; 50 MS/s with 4 to 6; 25 MS/s with 7 or 8
Analog sample rate
5 MS/s per channel, 12-bit
Analog bandwidth, -3 dB
500 kHz
Input
2 Mohm, 10 pF, +/-10 V
Capture length
Streams to computer memory; hours at low rates
Decoders
UART, SPI, I2C, CAN, LIN, 1-Wire, and 20 more
Software
WaveBench 4, no license fee
Runs on
Windows 10 and 11, macOS 12 or later, Linux x86-64
```

## RE\_CSCI\_2260\_hardware\_asks.eml

[Open the file](inputs/RE_CSCI_2260_hardware_asks.eml) · email, 4 KB

```
From: Raymond Harper <raymond.harper@nokomisctc.edu>
To: Tunde Guzman <tunde.guzman@nokomisctc.edu>
Cc: Malia Miller <malia.miller@nokomisctc.edu>, Pedro Alvarez <pedro.alvarez@nokomisctc.edu>, Bryan Allen <bryan.allen@nokomisctc.edu>
Date: Wed, 21 Jan 2026 16:47:33 -0600
Subject: RE: CSCI 2260 hardware, send me your asks

From the desktop side, short version:

T-214 machines are Windows 11, USB-A only, and have room for a board and an instrument each. Students can't install anything on them. Send me the names of whatever software goes with what you buy by Friday 17 April and it will be in the fall image. The ST tools and WaveBench both packaged cleanly when I tried them.

I support Windows and Mac for students at home. I do not support Chromebooks for anything that has to talk to hardware over USB. If a student has no machine they can install on, they need a loaner.

Raymond Harper
College IT

-----Original Message-----
From: Bryan Allen
Sent: Wednesday, January 21, 2026 11:05 AM
To: Tunde Guzman; Malia Miller; Pedro Alvarez
Cc: Raymond Harper
Subject: RE: CSCI 2260 hardware, send me your asks

Mine:

- Spares. I want 15 percent on everything. You don't find out how many you need until week 6, and then it's two weeks to get more. The loss log is in the inventory workbook if anyone wants to argue with me.
- Use what we have. It's all in the same workbook. Check the Held for column, ELTC gets cross when we raid their bins.
- Whatever sensor and display you pick, I'd like headers already soldered on. I can do five minutes of bench work a kit in June, not an hour.
- I want everything here by the end of May so Malia and I can run the twelve labs start to finish in June.
- The old PL-1s are fine. I recalibrated the ones that work in December.

Bryan

-----Original Message-----
From: Pedro Alvarez
Sent: Tuesday, January 20, 2026 8:31 PM
To: Tunde Guzman; Malia Miller; Bryan Allen
Subject: RE: CSCI 2260 hardware, send me your asks

For section 03:

- Every student needs their own instrument at home. They can't share one between Bemidji and Winona. I'd like the probe set with it too.
- Two spare instruments, because a dead one means a student loses a week in the mail.
- I teach from my office, T-231, and need a full set there to demonstrate on camera. The instrument never has to leave the desk.
- Mailing. 20 kits out in the week of August 17 and back in December. Label is about $14 each way, so call it $560. Please get that into this order so it isn't forgotten, and a box of mailers.
- I surveyed last fall's section on their computers, file attached. I expect about the same mix in the fall.

Pedro

-----Original Message-----
From: Malia Miller
Sent: Tuesday, January 20, 2026 3:12 PM
To: Tunde Guzman; Pedro Alvarez; Bryan Allen
Subject: RE: CSCI 2260 hardware, send me your asks

In order of how much I care:

1. All twelve labs work as written, on whatever we buy, for all three sections. Same instrument everywhere if we can, so I write one set of instructions.
2. A full set for me at the T-214 instructor station, instrument included.
3. An instrument at every seat in T-214, 24 of them. Pairs is what the outline says because pairs is what we could imagine paying for.
4. Real bench scopes would be lovely. The mixed-signal one in the Prairie quote is what they will see at work.

Malia

-----Original Message-----
From: Tunde Guzman
Sent: Tuesday, January 20, 2026 9:02 AM
To: Malia Miller; Pedro Alvarez; Bryan Allen; Raymond Harper
Subject: CSCI 2260 hardware, send me your asks

We meet Thursday. Send me what you want and how badly. Assume you won't get all of it.

Tunde
```

## T214\_inventory\_and\_losses.xlsx

[Open the file](inputs/T214_inventory_and_losses.xlsx) · Excel workbook, 15 KB

**Sheet: Inventory**

| Asset / bin | Item | Qty | Unit | Where | Condition | Bought on | Held for | Note |
|---|---|---|---|---|---|---|---|---|
| NC-4310 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4311 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4312 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4313 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4314 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4315 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4316 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4317 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4318 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4319 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4320 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4321 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4322 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4323 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4324 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4325 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4326 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4327 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good, fan noisy | College IT |   |   |
| NC-4328 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4329 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4330 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4331 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4332 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   |   |
| NC-4333 | Desktop PC, Windows 11, rear USB-A x 6 | 1 | ea | T-214 | Good | College IT |   | Instructor station |
| NC-3118 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3119 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3120 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3121 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | CH2 dead | Award ER-17-009 |   | Parts only |
| NC-3122 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3123 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | No trace | Award ER-17-009 |   | Parts only |
| NC-3124 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3125 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   | 2 probes missing |
| NC-3126 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3127 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Trigger drifts, do not use | Award ER-17-009 |   |   |
| NC-3128 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3129 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3130 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Backlight out, unreadable | Award ER-17-009 |   | Parts only |
| NC-3131 | Bench oscilloscope, 2 ch, 60 MHz | 1 | ea | T-214 shelf A | Good | Award ER-17-009 |   |   |
| NC-3641 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Award ER-21-006 |   |   |
| NC-3642 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Award ER-21-006 |   |   |
| NC-3643 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Award ER-21-006 |   |   |
| NC-3644 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Dept supplies |   |   |
| NC-3645 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Dept supplies |   | Case scuffed |
| NC-3646 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Will not enumerate on any PC | Dept supplies |   | Sent back twice |
| NC-3647 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Dept supplies |   |   |
| NC-3648 | Tamarack PocketLab PL-1 USB instrument, with flywires | 1 | ea | T-214 cage 2 | Good | Dept supplies |   |   |
| NC-4702 | Loaner laptop, 14 in, Windows 11, 2 x USB-A, admin account for student | 1 | ea | T-220 cupboard | Good | Dept supplies |   | Formerly CSCI 1155 loaners, free since F25 |
| NC-4703 | Loaner laptop, 14 in, Windows 11, 2 x USB-A, admin account for student | 1 | ea | T-220 cupboard | Good | Dept supplies |   |   |
| NC-4704 | Loaner laptop, 14 in, Windows 11, 2 x USB-A, admin account for student | 1 | ea | T-220 cupboard | Good | Dept supplies |   |   |
| NC-4705 | Loaner laptop, 14 in, Windows 11, 2 x USB-A, admin account for student | 1 | ea | T-220 cupboard | Battery swollen, do not issue | Dept supplies |   |   |
| NC-4706 | Loaner laptop, 14 in, Windows 11, 2 x USB-A, admin account for student | 1 | ea | T-220 cupboard | Good | Dept supplies |   |   |
| NC-2950 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2951 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2952 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Display segment out | Award ER-17-009 |   |   |
| NC-2953 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2954 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2955 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2956 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |
| NC-2957 | Bench power supply, 30 V 3 A | 1 | ea | T-214 shelf B | Good | Award ER-17-009 |   |   |

… (44 more rows in the original file)

**Sheet: Loan kit losses**

| Entry | Term | Type | Kit | What happened | Outcome |
|---|---|---|---|---|---|
| KL-001 | F22 | Plug-in module | 18 | Reversed supply | Written off |
| KL-002 | F22 | USB cable | 35 | Connector bent | Written off |
| KL-003 | F22 | Board | 30 | Pin shorted to ground, port dead | Written off |
| KL-004 | F22 | USB cable | 24 | Intermittent | Written off |
| KL-005 | F22 | Jumper set | 4 | Not returned | Written off |
| KL-006 | F22 | Plug-in module | 33 | Dead on arrival at student | Written off |
| KL-007 | F22 | Board | 41 | Pin shorted to ground, port dead | Written off |
| KL-008 | F22 | Board | 32 | USB socket torn off | Written off |
| KL-009 | F22 | USB instrument | 17 | Input stage blown | Written off |
| KL-010 | F22 | Plug-in module | 24 | Reseated, back in kit | No loss |
| KL-011 | F22 | Jumper set | 4 | Not returned | Written off |
| KL-012 | F22 | Plug-in module | 42 | Not returned | Written off |
| KL-013 | F22 | USB cable | 25 | Returned late, back in kit | No loss |
| KL-014 | F22 | Board | 16 | Pin shorted to ground, port dead | Written off |
| KL-015 | F22 | Board | 38 | Regulator gone, 5 V onto 3V3 | Written off |
| KL-016 | F22 | USB cable | 43 | Not returned | Written off |
| KL-017 | F22 | Plug-in module | 36 | Header snapped | Written off |
| KL-018 | S23 | USB instrument | 25 | Not returned | Written off |
| KL-019 | S23 | Breadboard | 2 | Melted | Written off |
| KL-020 | S23 | Plug-in module | 32 | Screen cracked | Written off |
| KL-021 | S23 | Jumper set | 10 | More than half missing | Written off |
| KL-022 | S23 | Plug-in module | 35 | Not returned | Written off |
| KL-023 | S23 | USB cable | 32 | Intermittent | Written off |
| KL-024 | S23 | USB cable | 38 | Intermittent | Written off |
| KL-025 | S23 | Breadboard | 6 | Contacts sprung | Written off |
| KL-026 | S23 | USB cable | 4 | Intermittent | Written off |
| KL-027 | S23 | Plug-in module | 4 | Header snapped | Written off |
| KL-028 | S23 | USB cable | 18 | Connector bent | Written off |
| KL-029 | S23 | Board | 25 | Turned up in next kit, back in kit | No loss |
| KL-030 | S23 | USB cable | 29 | Intermittent | Written off |
| KL-031 | S23 | Board | 30 | USB socket torn off | Written off |
| KL-032 | S23 | Jumper set | 5 | Not returned | Written off |
| KL-033 | S23 | USB instrument | 6 | Not returned | Written off |
| KL-034 | F23 | Board | 39 | USB socket torn off | Written off |
| KL-035 | F23 | Board | 38 | Firmware, reflashed, back in kit | No loss |
| KL-036 | F23 | Plug-in module | 11 | Header snapped | Written off |
| KL-037 | F23 | Board | 14 | Regulator gone, 5 V onto 3V3 | Written off |
| KL-038 | F23 | USB cable | 44 | Connector bent | Written off |
| KL-039 | F23 | Jumper set | 13 | Not returned | Written off |
| KL-040 | F23 | Breadboard | 19 | Returned late, back in kit | No loss |
| KL-041 | F23 | Plug-in module | 5 | Reversed supply | Written off |
| KL-042 | F23 | Board | 14 | Turned up in next kit, back in kit | No loss |
| KL-043 | F23 | USB cable | 11 | Intermittent | Written off |
| KL-044 | F23 | Plug-in module | 27 | Header snapped | Written off |
| KL-045 | F23 | Jumper set | 17 | Not returned | Written off |
| KL-046 | F23 | USB cable | 34 | Returned late, back in kit | No loss |
| KL-047 | F23 | Plug-in module | 18 | Reversed supply | Written off |
| KL-048 | F23 | USB cable | 27 | Not returned | Written off |
| KL-049 | F23 | Plug-in module | 39 | Dead on arrival at student | Written off |
| KL-050 | S24 | Board | 39 | USB socket torn off | Written off |
| KL-051 | S24 | Plug-in module | 37 | Header snapped | Written off |
| KL-052 | S24 | Jumper set | 36 | Not returned | Written off |
| KL-053 | S24 | Plug-in module | 11 | Not returned | Written off |
| KL-054 | S24 | USB cable | 2 | Not returned | Written off |
| KL-055 | S24 | Board | 14 | Turned up in next kit, back in kit | No loss |
| KL-056 | S24 | USB instrument | 10 | Driver, not hardware, back in kit | No loss |
| KL-057 | S24 | Breadboard | 2 | Melted | Written off |
| KL-058 | S24 | USB cable | 35 | Not returned | Written off |
| KL-059 | S24 | Board | 2 | Regulator gone, 5 V onto 3V3 | Written off |

… (39 more rows in the original file)

**Sheet: Kits issued**

| Units issued on loan, CSCI 1155 and ELTC 1110 take-home kits | F22 | S23 | F23 | S24 | F24 | S25 |
|---|---|---|---|---|---|---|
| Board | 40 | 44 | 46 | 48 | 42 | 44 |
| Plug-in module | 40 | 44 | 46 | 48 | 42 | 44 |
| USB instrument | 25 | 25 | 25 | 25 | 25 | 25 |
| USB cable | 40 | 44 | 46 | 48 | 42 | 44 |
| Breadboard | 40 | 44 | 46 | 48 | 42 | 44 |
| Jumper set | 40 | 44 | 46 | 48 | 42 | 44 |

## accessibility\_review\_textbooks.eml

[Open the file](inputs/accessibility_review_textbooks.eml) · email, 2 KB

```
From: Wanda Petrov <wanda.petrov@nokomisctc.edu>
To: Tunde Guzman <tunde.guzman@nokomisctc.edu>
Cc: Ingrid Richards <ingrid.richards@nokomisctc.edu>
Date: Tue, 20 Jan 2026 14:22:10 -0600
Subject: CSCI 2260 book candidates, accessibility

Tunde,

I went through the vendors' conformance reports (VPAT 2.5, WCAG 2.1 AA) for the candidates that have one and tried each one with a screen reader and no mouse. We have had a screen reader user in CSCI every fall since 2022, so this is not theoretical.

A. Cortex-M Systems, e-book
   Reported: Supports, except 1.1.1 Non-text Content "Partially Supports".
   What I found: code is real text and reads well. Figures in chapters 2, 9, 12 and 14 have a caption but no description. Publisher says it has a description file and sends it within ten business days to any school that asks in writing.

B. Gates to Systems, Arm Edition, e-book
   Reported: Supports throughout.
   What I found: agree.

C. LiveArch
   Reported: 2.1.1 Keyboard "Does Not Support", 4.1.2 Name, Role, Value "Does Not Support". Remarks: "Applies to the simulator workspace. On roadmap."
   What I found: could not set a breakpoint, or read a register, without a mouse. The reading pages are fine.

D. Open Introduction, EPUB
   No vendor report, being open. I checked the EPUB myself: headings, alt text, math and code are all good. The PDF is not.

How I sign these off:
- "Partially Supports" is fine if the fix is in writing and in our hands before classes. I need the publisher's letter or the file itself with the adoption form, or a date when it is coming.
- "Does Not Support" on something students are graded on, I can't sign, and an alternative assignment for one student is not an answer.

Wanda Petrov
Accessibility Services
```

## adoption\_form\_BK-7.docx

[Open the file](inputs/adoption_form_BK-7.docx) · Word document, 37 KB

#### Course material adoption form

Campus Bookstore, Nokomis Community and Technical College. One form per course per term. Return to Ingrid Richards, bookstore@nokomisctc.edu.

##### Course

| Course number and title         |     |
|---------------------------------|-----|
| Term                            |     |
| Sections, instructors and seats |     |
| Submitted by / date             |     |

##### Materials

One row per item. Mark each required (R) or optional (O).

| **R / O** | **Title, edition, publisher** | **ISBN** | **Format** | **Student price** |
|-----------|-------------------------------|----------|------------|-------------------|
|           |                               |          |            |                   |
|           |                               |          |            |                   |
|           |                               |          |            |                   |
|           |                               |          |            |                   |

| Is an earlier edition acceptable? If not, why?                |     |
|---------------------------------------------------------------|-----|
| Chapters used, by week                                        |     |
| Total required cost per student                               |     |
| Other things the student must buy                             |     |
| Accessibility status of each item, and any action outstanding |     |
| Reserve or desk copies wanted                                 |     |

##### Sign-off

| Instructor of record                   |     |
|----------------------------------------|-----|
| Dean (only if over the \$75 guideline) |     |
| Accessibility Services                 |     |

Form BK-7, rev. September 2025

## board\_comparison.xlsx

[Open the file](inputs/board_comparison.xlsx) · Excel workbook, 7 KB

**Sheet: Boards**

|   | NUCLEO-G071RB | NUCLEO-L476RG | NUCLEO-G474RE | NUCLEO-F446RE | Raspberry Pi Pico 2 H | BBC micro:bit V2 |
|---|---|---|---|---|---|---|
| Microcontroller | STM32G071RB | STM32L476RG | STM32G474RE | STM32F446RE | RP2350A | nRF52833 |
| Core | Cortex-M0+ | Cortex-M4 with FPU | Cortex-M4 with FPU | Cortex-M4 with FPU | 2 x Cortex-M33 with FPU (or 2 x Hazard3 RISC-V, picked at boot) | Cortex-M4 with FPU |
| Max core clock | 64 MHz | 80 MHz | 170 MHz | 180 MHz | 150 MHz | 64 MHz |
| Flash | 128 KB | 1 MB | 512 KB | 512 KB | 4 MB, external QSPI | 512 KB |
| RAM | 36 KB | 128 KB | 128 KB | 128 KB | 520 KB | 128 KB |
| Memory protection unit | yes | yes | yes | yes | yes | yes |
| ADC | 12-bit, 2.5 MS/s | 3 x 12-bit, 5 MS/s | 5 x 12-bit, 4 MS/s | 3 x 12-bit, 2.4 MS/s | 12-bit, 500 kS/s | 12-bit, 200 kS/s |
| Flash starts at | 0x0800 0000 | 0x0800 0000 | 0x0800 0000 | 0x0800 0000 | 0x1000 0000 | 0x0000 0000 |
| RAM starts at | 0x2000 0000 | 0x2000 0000 | 0x2000 0000 | 0x2000 0000 | 0x2000 0000 | 0x2000 0000 |
| GPIO block starts at | 0x5000 0000 | 0x4800 0000 | 0x4800 0000 | 0x4002 0000 | 0xD000 0000 (SIO) | 0x5000 0000 |
| First SPI block starts at | 0x4001 3000 | 0x4001 3000 | 0x4001 3000 | 0x4001 3000 | 0x4008 0000 | 0x4000 3000 |
| Logic level | 3.3 V | 3.3 V | 3.3 V | 3.3 V | 3.3 V | 3.3 V |
| Debugger on board | ST-LINK/V2-1 | ST-LINK/V2-1 | STLINK-V3E | ST-LINK/V2-1 | no, 3-pin header for external probe | yes, CMSIS-DAP |
| Serial over the same USB | yes | yes | yes | yes | only if your program provides it | yes |
| USB socket | Micro-B | Mini-B | Micro-B | Mini-B | Micro-B | Micro-B |
| Cable in the box | no | no | no | no | no | no |
| Headers | Arduino sockets + 2 x 38 pins | Arduino sockets + 2 x 38 pins | Arduino sockets + 2 x 38 pins | Arduino sockets + 2 x 38 pins | 40 pins, sits in breadboard | edge connector, needs breakout |
| Free IDE and debugger for | Windows, macOS, Linux | Windows, macOS, Linux | Windows, macOS, Linux | Windows, macOS, Linux | Windows, macOS, Linux | Windows, macOS, Linux |
| Already in T-214 | 0 | 22, good | 0 | 2, good (Malia and Bryan's test boards, not for kits) | 6, no headers | 0 |
| Price each, Lake Street | \$10.95 | \$14.90 | \$16.40 | \$15.85 | \$6.10 + \$12.40 probe | \$17.25 + \$6.50 breakout |
| Bryan's notes | Cheap, plenty fast enough for students | Solid. We ran 22 of these in the 2023 pilot with two failures since. The Kettle River book is written around it | Nice board, more analog than we need | Ships in two lots | Everybody wants it. Two things to buy and lose | Students think it's for children |

**Sheet: Where I land**

- Bryan Allen, 20 January 2026. Specs copied from the makers' product pages and datasheets.
- All six will blink an LED and talk to a computer. All six are in production.
- I'd go with the L476RG. We own 22, it is sitting on Lake Street's shelf, and the book's code runs on it as printed.
- If it isn't that one, I need two weeks before the pilot to rebuild the starter project. Not a reason to say no.

## online\_section\_computers\_F25.csv

[Open the file](inputs/online_section_computers_F25.csv) · CSV table, 1 KB

| respondent | operating\_system | computer\_year | usb\_ports | can\_install\_software | comment |
|---|---|---|---|---|---|
| R01 | Windows 11 | 2025 | USB-C only | yes | Surface |
| R02 | macOS | 2025 | USB-C only | yes |   |
| R03 | macOS | 2022 | USB-C only | yes |   |
| R04 | macOS | 2023 | USB-C only | yes |   |
| R05 | Windows 11 | 2024 | USB-A and USB-C | yes |   |
| R06 | Windows 11 | 2021 | USB-A and USB-C | yes |   |
| R07 | macOS | 2024 | USB-C only | yes |   |
| R08 | Windows 11 | 2022 | USB-A and USB-C | yes | shared with my kids |
| R09 | Windows 11 | 2023 | USB-A and USB-C | yes | desktop |
| R10 | macOS | 2021 | USB-C only | yes |   |
| R11 | Windows 11 | 2023 | USB-A and USB-C | yes |   |
| R12 | ChromeOS | 2023 | USB-A and USB-C | no | Chromebook |
| R13 | macOS | 2020 | USB-C only | yes | also has an old iMac |
| R14 | Windows 11 | 2019 | USB-A | yes | still on Windows 10 until last fall |
| R15 | Windows 11 | 2024 | USB-A and USB-C | no | belongs to my employer, IT locks it down |
| R16 | Windows 11 | 2022 | USB-A and USB-C | yes |   |
| R17 | Linux | 2020 | USB-A | yes | Mint |
| R18 | ChromeOS | 2024 | USB-C only | no | Chromebook |
| R19 | Windows 11 | 2024 | USB-C only | yes |   |
| R20 | ChromeOS | 2022 | USB-A and USB-C | no | Chromebook |

## textbook\_comparison\_CSCI2260.docx

[Open the file](inputs/textbook_comparison_CSCI2260.docx) · Word document, 39 KB

#### Textbook comparison, CSCI 2260

Ingrid Richards, Campus Bookstore. 15 January 2026. Four candidates from the publishers' reps and the department. Prices are what the student pays at our counter or on our site. I have desk copies of the first two and took the contents from those.

College guideline for required materials is \$75 a student per course. Going over takes a note from the dean. Fall forms are due to me Friday 6 March. Registration opens Monday 6 April, and by federal rule the ISBN and price have to be on the schedule by then.

##### A. Cortex-M Systems in Assembly and C, 3rd edition

| Publisher              | Kettle River Press, 2024, 712 pages                                  |
|------------------------|----------------------------------------------------------------------|
| Print                  | ISBN 979-8-883-14207-8, \$104.00 new                                 |
| E-book                 | ISBN 979-8-883-14208-5, \$59.00 for 180 days from activation         |
| Used                   | Plenty of 2nd editions (2019), ISBN 978-1-991-20314-4, about \$35.00 |
| Board used in the book | NUCLEO-L476RG                                                        |

**Contents.** 1 Data representation. 2 The Cortex-M4 and its registers. 3 Arithmetic and logic in Thumb-2. 4 Load and store. 5 Branches and IT blocks. 6 Subroutines and the procedure call standard. 7 Mixing C and assembly. 8 Fixed-point and floating-point. 9 General-purpose I/O. 10 Exceptions and interrupts. 11 SysTick, the cycle counter and measuring time. 12 Timers and PWM. 13 Analog input. 14 UART, SPI and I2C. 15 Faults and fault handlers. 16 Memory protection and context switching.

**Notes.** Chapters 15 and 16 are new in the 3rd edition. Every chapter has complete register-level programs for the board. The rep says a 4th edition is planned for 2028.

##### B. Computer Organization from Gates to Systems, Arm Edition, 2nd edition

| Publisher              | Halvorsen Academic, 2023, 688 pages                    |
|------------------------|--------------------------------------------------------|
| Print                  | ISBN 979-8-716-60115-4, \$132.00 new                   |
| E-book                 | ISBN 979-8-716-60116-1, \$74.00 for 180 days           |
| Used                   | 19 copies on our shelf from the old CSCI 2260, \$66.00 |
| Board used in the book | None. Simulator download                               |

**Contents.** 1 Technology and performance; CPI. 2 Instructions: the language of the computer (registers X0 to X30, ADDI, SUBS, LDUR, STUR, CBZ, BL, BR). 3 Arithmetic for computers; floating point. 4 The processor: datapath, pipelining, hazards, forwarding, branch prediction. 5 Memory hierarchy: caches, locality, miss rate, virtual memory. 6 Parallel processors. Appendix A Logic design.

**Notes.** What the course uses now, and what the transfer universities know. Betty asked whether we could just stay with it since it is already the Arm edition.

##### C. LiveArch: Embedded Arm

| Publisher              | StepWise Learning, web courseware, 2025 release |
|------------------------|-------------------------------------------------|
| Access code            | ISBN 979-8-890-15533-7, \$72.00 for one term    |
| Board used in the book | In-browser simulator of a Cortex-M4 board       |

**Contents.** Interactive units on number systems, Thumb-2 assembly, the stack, I/O, interrupts, UART, SPI, I2C, timers, analog input, floating point, pipelining, caches, faults, memory protection, scheduling. Each unit ends in graded simulator exercises. The simulator exercises are 40 percent of the content and cannot be switched off.

**Notes.** The only one whose list ticks every week in Malia's table. The rep is keen. Grades flow to the learning management system.

##### D. An Open Introduction to Microcontrollers, version 2.3

| Publisher              | Open textbook, CC BY-NC-SA 4.0, 2025, 344 pages |
|------------------------|-------------------------------------------------|
| Price                  | Free: web, EPUB, PDF. No ISBN                   |
| Board used in the book | NUCLEO-G071RB                                   |

**Contents.** 1 Bits and numbers. 2 Meet the Cortex-M0+. 3 A first assembly program. 4 GPIO. 5 Interrupts. 6 Timers and PWM. 7 Serial ports: UART, SPI, I2C. 8 Analog input. 9 Pipelines and hazards. 10 Caches and locality. 11 Project ideas.

**Notes.** Chapters 9 and 10 stand by themselves and use pseudocode, no particular processor. The bookstore can print it at cost, about \$14.00.
