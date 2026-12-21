# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BC-40\_service\_manual\_sections\_2-6.pdf

[Open the file](inputs/BC-40_service_manual_sections_2-6.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Kestner-Rowe Scale Co.   SM-40   Issue C
1
BC-40 Batch Controller
Service Manual, sections 2 to 6
Kestner-Rowe Scale Co. Publication SM-40, issue C, March 1987
SECTION 2. SEQUENCE OF OPERATION
The BC-40 weighs free-flowing material into a hopper carried on load cells and discharges each batch when
the weight is accepted. The controller is a card frame holding a processor card and five input and output
cards.
CPU-2
processor
AD-12
load cell
GD-2
gate driver
SW-8
thumbwheels
PN-1
panel keys
DS-6
display
44-way backplane, with power supply PS-5 at the left end
J2 to ticket printer
Figure 2-1. Card frame
2.1 One batch
On START the processor reads the thumbwheels and opens both fill gates (bulk feed). At the bulk cut-off
the large gate closes and filling continues through the small gate (dribble feed). At the final cut-off the small
gate closes. The final cut-off is the target less the PREACT setting, which allows for material still falling.
After 1.5 seconds the weight is read again. If it is below the target by more than the tolerance, the small gate
is opened for one jog of the length set on the JOG thumbwheels. Up to five jogs are made. The batch is then
recorded, the ticket is started and the discharge gate opens. The discharge gate closes when the hopper reads
less than 10 lb.
With the AUTO strap fitted the next batch starts at once, and the ticket for the last batch prints during the
fill. STOP closes every gate and returns the controller to idle. Batch data for an unfinished batch is not
recorded.

--- page 2 of 4 ---
Kestner-Rowe Scale Co.   SM-40   Issue C
2
2.2 Thumbwheels and keys
Control
Use
TARGET, 4 digits
Batch weight in pounds
JOG, 2 digits
Jog length, units of 10 milliseconds
LOT, 2 digits
Printed on the ticket
START, STOP
As above
PRINT
Repeats the last ticket. Idle only.
ZERO
Takes the present reading as empty. Idle only.
SPAN
With a known weight in the hopper and the same figure on TARGET, sets the scale factor.
Idle only.
LIST
Prints the zero, span, preact and tolerance settings in hexadecimal. Idle only.
2.3 Retained data
Zero, span, preact, tolerance, bulk cut-off distance, ticket number, running total and the customer line for the
ticket are held in battery-supported memory on the CPU-2 card. Preact, tolerance, bulk cut-off distance and
customer line are entered at the factory to the customer order.
SECTION 3. BACKPLANE
3.1 Connector
Pin
Signal
Source
Notes
1, 2, 43, 44
GND
PS-5
3, 4
+5 V
PS-5
3 A total for the frame
5 / 6
+12 V / -12 V
PS-5
250 mA each
7 to 14
D0 to D7
CPU-2 or selected card
three-state, TTL levels
15 to 22
A0 to A7
CPU-2
23
PHASE 2
CPU-2
921.6 kHz
24
R/W
CPU-2
high for read
25
/IOSEL
CPU-2
low for addresses C000 to DFFF
26
/RES
CPU-2
low for reset, all gates closed
27
/IRQ
any card
open collector, pulled up on CPU-2
28
/PFAIL
PS-5
open collector, low at least 8 ms before +5
V falls below 4.75 V
29
/CONV
AD-12
low-going pulse, end of conversion
30 to 33
HORN, RUN, JOG,
FAULT
CPU-2
high for on
34
AUTO
strap
low when strap fitted
35 to 42
not used

--- page 3 of 4 ---
Kestner-Rowe Scale Co.   SM-40   Issue C
3
3.2 Timing at the card connectors
All figures are measured at the 1.5 V level at the connector of the card being addressed, with a full frame.
PHASE 2
A0-A7, R/W, /IOSEL
DATA (write)
DATA (read)
VALID, WRITE
VALID, READ
VALID
VALID
2
1
3
5
6
7
8
4
Figure 3-1. A write cycle followed by a read cycle
No.
Parameter
Min ns
Max ns
1
Cycle time
1000
1250
2
Phase 2 high
430
3
Address, R/W and /IOSEL valid before phase 2 rises
150
4
Address, R/W and /IOSEL hold after phase 2 falls
0
5
Write data valid before phase 2 falls
200
6
Write data hold after phase 2 falls
30
7
Read data valid after phase 2 rises
380
8
Read data held by the card after phase 2 falls
10
90
SECTION 4. INPUT AND OUTPUT CARDS
Cards decode A0 to A7 when /IOSEL is low. Transfers take place on the falling edge of phase 2. Addresses
below are those used by the processor.
4.1 AD-12 load cell card
A 12-bit dual-slope converter runs freely at 7.5 conversions per second from its own crystal. /CONV goes
low for 40 microseconds at the end of each conversion. The result stays in the output latch until the end of
the next conversion.
Address
Read
Write
C010
Result bits 0 to 7
no effect
C011
Result bits 8 to 11 in D0 to D3, converter status in D4 to D7
no effect
4.2 GD-2 gate driver card
Two registers drive the gate solenoids. Solenoids are spring return, de-energized closed.

--- page 4 of 4 ---
Kestner-Rowe Scale Co.   SM-40   Issue C
4
Address
Bit
Gate
C020
D0
Fill, small gate
C020
D1
Fill, large gate
C021
D0
Discharge
Each register may be read at any time. Each register is guarded against a runaway program. A single write
cycle has no effect. The register is loaded only when a write cycle to its address is followed, on the very next
cycle of phase 2, by a second write cycle to the same address. The data of the second cycle is loaded. Any
other cycle between the two, read or write, clears the guard.
4.3 SW-8 thumbwheel card
The eight digits feed a 32-bit shift register. Any write to C031 loads the register from the wheels. A read of
C030 places the next bit on D0, and the register moves on by one bit at the end of every read cycle. D1 to D7
read as ones. A write to C030 has no effect. The bits arrive in the order TARGET, JOG, LOT, units digit
first within each pair and least significant bit first.
4.4 PN-1 panel card
Pressing a key latches its bit and pulls /IRQ low. Reading C040 returns the latched key and releases /IRQ.
START is D0, STOP D1, PRINT D2, ZERO D3, SPAN D4, LIST D5.
4.5 DS-6 display card
Write only. C050 to C053 take one digit each, units first, in D0 to D3. C054 drives the sequence-step digit.
Codes 0 to 9 show as numerals, E shows as the letter E and F is blank.
SECTION 5. PROCESSOR CARD CPU-2
The CPU-2 card carries the processor, 2K bytes of battery-supported read/write memory, 4K bytes of
program memory, one parallel interface with two timers and one serial interface. Timing for the card and the
serial interface comes from one 3.6864 MHz crystal. The serial interface is set by the program to 1200 baud,
8 data bits, no parity and 1 stop bit. The printer holds off the serial interface through the CTS line.
At switch-on the processor tests the program memory, clears the work memory, checks the retained data and
lights the display and lamps for about one second. When /PFAIL goes low the processor writes a check
figure for the retained data and stops until reset.
SECTION 6. FAULT CODES
Display
Meaning
Action
E03, FAULT lamp on
Program memory check figure wrong
Processor halts. Replace U7.
E04
SPAN not accepted
Check weight and TARGET, repeat
E05, two seconds at
switch-on
Retained data check figure wrong. Factory
standard data loaded.
Replace battery. Enter zero and span.
```

## BC40\_U7\_R4\_line3.bin

[Open the file](inputs/BC40_U7_R4_line3.bin) · BIN file, 4 KB

BIN file (4 KB).

## CPU-2\_connection\_list\_as\_found.xlsx

[Open the file](inputs/CPU-2_connection_list_as_found.xlsx) · Excel workbook, 16 KB

**Sheet: Net list**

| CPU-2 card, rev D, as found. Traced from line 3 card, serial 0318, D. Tidwell 2026-09-10 |   |   |   |
|---|---|---|---|
| Net | Ref | Pin | Pin name |
| BA0 | U8 | 18 | out |
| BA0 | P1 | 15 | A0 |
| A0 | U1 | 9 | A0 |
| A0 | U7 | 8 | A0 |
| A0 | U4 | 8 | A0 |
| A0 | U2 | 38 | RS0 |
| A0 | U3 | 13 | RS0 |
| A0 | U8 | 2 | in |
| BA1 | U8 | 16 | out |
| BA1 | P1 | 16 | A1 |
| A1 | U1 | 10 | A1 |
| A1 | U7 | 7 | A1 |
| A1 | U4 | 7 | A1 |
| A1 | U2 | 37 | RS1 |
| A1 | U3 | 14 | RS1 |
| A1 | U8 | 4 | in |
| BA2 | U8 | 14 | out |
| BA2 | P1 | 17 | A2 |
| A2 | U1 | 11 | A2 |
| A2 | U7 | 6 | A2 |
| A2 | U4 | 6 | A2 |
| A2 | U2 | 36 | RS2 |
| A2 | U8 | 6 | in |
| BA3 | U8 | 12 | out |
| BA3 | P1 | 18 | A3 |
| A3 | U1 | 12 | A3 |
| A3 | U7 | 5 | A3 |
| A3 | U4 | 5 | A3 |
| A3 | U2 | 35 | RS3 |
| A3 | U8 | 8 | in |
| BA4 | U8 | 9 | out |
| BA4 | P1 | 19 | A4 |
| A4 | U1 | 13 | A4 |
| A4 | U7 | 4 | A4 |
| A4 | U4 | 4 | A4 |
| A4 | U8 | 11 | in |
| BA5 | U8 | 7 | out |
| BA5 | P1 | 20 | A5 |
| A5 | U1 | 14 | A5 |
| A5 | U7 | 3 | A5 |
| A5 | U4 | 3 | A5 |
| A5 | U8 | 13 | in |
| BA6 | U8 | 5 | out |
| BA6 | P1 | 21 | A6 |
| A6 | U1 | 15 | A6 |
| A6 | U7 | 2 | A6 |
| A6 | U4 | 2 | A6 |
| A6 | U8 | 15 | in |
| BA7 | U8 | 3 | out |
| BA7 | P1 | 22 | A7 |
| A7 | U1 | 16 | A7 |
| A7 | U7 | 1 | A7 |
| A7 | U4 | 1 | A7 |
| A7 | U8 | 17 | in |
| A8 | U1 | 17 | A8 |
| A8 | U7 | 23 | A8 |
| A8 | U4 | 23 | A8 |
| A9 | U1 | 18 | A9 |

… (314 more rows in the original file)

**Sheet: Components**

| Ref | Marking | Function | Package | Mounting / remark |
|---|---|---|---|---|
| U1 | R6502P | CPU, 1 MHz | DIP-40 | socket |
| U2 | R6522P | VIA | DIP-40 | socket |
| U3 | R6551P | ACIA | DIP-28 | socket |
| U4 | HM6116LP-4 | 2K x 8 CMOS RAM | DIP-24 | socket |
| U5 | SN74LS138N | address decoder | DIP-16 | soldered |
| U6 | SN74LS245N | data buffer to backplane | DIP-20 | soldered |
| U7 | D2732A | 4K x 8 EPROM, label BC-40 R4 | DIP-24 | socket |
| U8 | SN74LS244N | address buffer to backplane | DIP-20 | soldered |
| U9 | SN74LS244N | control buffer to backplane | DIP-20 | soldered |
| U10 | SN74LS74AN | clock divider | DIP-14 | soldered |
| U11 | SN74LS04N | oscillator, inverters | DIP-14 | soldered |
| U12 | SN74LS00N | read and write strobes | DIP-14 | soldered |
| U13 | SN74LS14N | reset shaper | DIP-14 | soldered |
| U14 | MC1488P | RS-232 driver | DIP-14 | soldered |
| U15 | MC1489AP | RS-232 receiver | DIP-14 | soldered |
| Y1 | 3.6864 MHz | crystal, HC-18 |   |   |
| Q1 | 2N3904 | RAM select hold-off | TO-92 |   |
| D1 | 1N5817 | +5 V to RAM supply |   |   |
| D2 | 1N5817 | battery to RAM supply |   |   |
| D3 | 1N4148 | reset discharge |   |   |
| BT1 | 3.6 V NiCd, 100 mAh | RAM battery | PC mount | leaking on line 1 and line 4 cards |
| R1 | 3.3k | /IRQ pull-up |   |   |
| R2 | 3.3k | /NMI pull-up |   |   |
| R3 | 3.3k | RDY pull-up |   |   |
| R4 | 3.3k | SO pull-up |   |   |
| R5 | 10k | RAM select pull-up |   |   |
| R6 | 4.7k | Q1 base |   |   |
| R7 | 100k | reset timing |   |   |
| R8 | 1k | oscillator bias |   |   |
| R9 | 1k | oscillator bias |   |   |
| R10 | 1.5k | battery charge |   |   |
| R11 | 10k | AUTO strap pull-up |   |   |
| C1 | 2.2 uF tantalum | reset timing |   |   |
| C2 | 10 nF | oscillator coupling |   |   |
| C3-C16 | 100 nF | bypass, one per chip |   | not in net list |
| C17 | 47 uF | +5 V bulk |   | not in net list |
| P1 | 44-way edge connector | backplane | 0.156 in pitch | gold fingers |
| J2 | 10-way header | printer cable |   |   |

**Sheet: Remarks**

| No. | Remark |
|---|---|
| 1 | Continuity checked twice with chips out of sockets. Unused gates on U11, U12, U13, U14 and U15 are not listed. |
| 2 | Nets A11 and A12: nothing else found on either beyond the pins listed. |
| 3 | Line 1 card has battery damage to the traces around U4 and was not used for tracing. Line 2 and line 4 cards compared by eye only, same artwork. |
| 4 | J2 pins follow the printer cable: pin number on J2 is the pin number on the 9-way connector at the printer end. |
| 5 | Card outline 9.50 x 6.00 in including fingers. Clearance to the next card is 0.60 in above the board. |

## SLT-80S\_printer\_interface.pdf

[Open the file](inputs/SLT-80S_printer_interface.pdf) · PDF, 3 KB

```
SLT-80S-IF rev 4
1
SLT-80S ticket printer
Serial interface data sheet, SLT-80S-IF, revision 4, February 2026. Marlow Ticket Systems
Line settings
The S model is fixed at 9600 baud, 8 data bits, no parity, 1 stop bit. Settings cannot be changed in the field.
Connector
9-way female, wired for a straight-through cable from the host. Signals are at RS-232 levels.
Pin
Name at host
Direction
Use
2
RXD
printer to host
Status replies, only when requested
3
TXD
host to printer
Print data
4
DTR
host to printer
Not used
5
GND
7
RTS
host to printer
Not used
8
CTS
printer to host
Ready line. Positive when ready for data, negative
when busy.
1, 6, 9
Not connected
Flow control
The receive buffer holds 64 characters. The ready line goes negative when 48 characters are waiting, and
whenever the cutter is running. It returns positive when fewer than 16 are waiting and the cutter has stopped.
Data received with the buffer full is discarded and no error is reported. XON/XOFF is not supported.
Control codes
Code
Action
0D
Print line
0A
Feed one line
0C
Feed to cutter and cut. The ready line is negative for about 1.2 seconds.
1D 72 01
Send one status byte
Other codes below 20
Ignored
Printing
Item
Value
Columns
42 at standard font
Print speed
up to 40 lines per second
Paper
80 mm thermal, 80 mm roll
Supply
24 V DC, 2 A, adapter included
Operating range
0 to 50 C, 10 to 85 percent RH
```

## line3\_bus\_capture.csv

[Open the file](inputs/line3_bus_capture.csv) · CSV table, 780 KB

| # Logic analyzer state listing | BC-40 line 3 | 2026-09-09 | clip on CPU-2 U1 |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # One row per phase-2 cycle | clocked on falling edge of U1-39. Time in microseconds from release of reset. |   |   |   |   |   |   |
| # Segment 1: power-up |   |   |   |   |   |   |   |
| # Segment 2: power-up | later |   |   |   |   |   |   |
| # Segment 3: START key pressed |   |   |   |   |   |   |   |
| # Segment 4: bulk feed stops |   |   |   |   |   |   |   |
| # Segment 5: dribble feed stops |   |   |   |   |   |   |   |
| # Segment 6: end of first jog |   |   |   |   |   |   |   |
| # Segment 7: discharge opens | ticket starts |   |   |   |   |   |   |
| # Segment 8: mains switched off |   |   |   |   |   |   |   |
| Segment | Time\_us | Address | Data | R/W | SYNC | /IRQ | /NMI |
| 1 | 0.00 | 00FF | 2A | R | 0 | 1 | 1 |
| 1 | 1.09 | 00FF | 2A | R | 0 | 1 | 1 |
| 1 | 2.16 | 01FD | 43 | R | 0 | 1 | 1 |
| 1 | 3.25 | 01FC | 09 | R | 0 | 1 | 1 |
| 1 | 4.34 | 01FB | C9 | R | 0 | 1 | 1 |
| 1 | 5.43 | FFFC | 28 | R | 0 | 1 | 1 |
| 1 | 6.51 | FFFD | F0 | R | 0 | 1 | 1 |
| 1 | 7.60 | F028 | 78 | R | 1 | 1 | 1 |
| 1 | 8.68 | F029 | D8 | R | 0 | 1 | 1 |
| 1 | 9.76 | F029 | D8 | R | 1 | 1 | 1 |
| 1 | 10.85 | F02A | A2 | R | 0 | 1 | 1 |
| 1 | 11.94 | F02A | A2 | R | 1 | 1 | 1 |
| 1 | 13.02 | F02B | FF | R | 0 | 1 | 1 |
| 1 | 14.10 | F02C | 9A | R | 1 | 1 | 1 |
| 1 | 15.20 | F02D | A9 | R | 0 | 1 | 1 |
| 1 | 16.28 | F02D | A9 | R | 1 | 1 | 1 |
| 1 | 17.36 | F02E | FF | R | 0 | 1 | 1 |
| 1 | 18.45 | F02F | 8D | R | 1 | 1 | 1 |
| 1 | 19.53 | F030 | 02 | R | 0 | 1 | 1 |
| 1 | 20.62 | F031 | 80 | R | 0 | 1 | 1 |
| 1 | 21.69 | 8002 | FF | W | 0 | 1 | 1 |
| 1 | 22.78 | F032 | A9 | R | 1 | 1 | 1 |
| 1 | 23.87 | F033 | 00 | R | 0 | 1 | 1 |
| 1 | 24.96 | F034 | 8D | R | 1 | 1 | 1 |
| 1 | 26.04 | F035 | 00 | R | 0 | 1 | 1 |
| 1 | 27.13 | F036 | 80 | R | 0 | 1 | 1 |
| 1 | 28.21 | 8000 | 00 | W | 0 | 1 | 1 |
| 1 | 29.30 | F037 | 8D | R | 1 | 1 | 1 |
| 1 | 30.38 | F038 | 03 | R | 0 | 1 | 1 |
| 1 | 31.47 | F039 | 80 | R | 0 | 1 | 1 |
| 1 | 32.55 | 8003 | 00 | W | 0 | 1 | 1 |
| 1 | 33.64 | F03A | 8D | R | 1 | 1 | 1 |
| 1 | 34.72 | F03B | 0B | R | 0 | 1 | 1 |
| 1 | 35.81 | F03C | 80 | R | 0 | 1 | 1 |
| 1 | 36.88 | 800B | 00 | W | 0 | 1 | 1 |
| 1 | 37.99 | F03D | 8D | R | 1 | 1 | 1 |
| 1 | 39.05 | F03E | 0C | R | 0 | 1 | 1 |
| 1 | 40.15 | F03F | 80 | R | 0 | 1 | 1 |
| 1 | 41.23 | 800C | 00 | W | 0 | 1 | 1 |
| 1 | 42.32 | F040 | A9 | R | 1 | 1 | 1 |
| 1 | 43.40 | F041 | 7F | R | 0 | 1 | 1 |
| 1 | 44.50 | F042 | 8D | R | 1 | 1 | 1 |
| 1 | 45.56 | F043 | 0E | R | 0 | 1 | 1 |
| 1 | 46.66 | F044 | 80 | R | 0 | 1 | 1 |
| 1 | 47.74 | 800E | 7F | W | 0 | 1 | 1 |
| 1 | 48.82 | F045 | A9 | R | 1 | 1 | 1 |
| 1 | 49.92 | F046 | 00 | R | 0 | 1 | 1 |
| 1 | 50.99 | F047 | 85 | R | 1 | 1 | 1 |
| 1 | 52.08 | F048 | 24 | R | 0 | 1 | 1 |

… (25,896 more rows in the original file)

## line3\_printer\_output.txt

[Open the file](inputs/line3_printer_output.txt) · text, 1 KB

```
PRESS ST  LINE 3
TICKET NO.    0413
LOT             27
TARGET LB     2205
ACTUAL LB     2202
TOTAL LB    320849

PRESS ST  LINE 3
TICKET NO.    0414
LOT             27
TARGET LB     2205
ACTUAL LB     2202
TOTAL LB    323051

PRESS ST  LINE 3
TICKET NO.    0415
LOT             27
TARGET LB     2205
ACTUAL LB     2203
TOTAL LB    325254

SERVICE LIST
ZERO  008D
SPAN  010B
PRE/TOL  0308


```

## parts\_availability\_2026-09-11.xlsx

[Open the file](inputs/parts_availability_2026-09-11.xlsx) · Excel workbook, 10 KB

**Sheet: Available parts**

| Parts open to the BC-40 card, checked 11 September 2026, C. Stevens |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quantities are what distributors will commit today. Six cards. Orders placed by 2 October arrive by 23 October if lead time is 3 weeks or less. |   |   |   |   |   |   |   |   |   |
| Part number | Maker | Description | Package | Status | Qty available | Lead time | Unit price USD | Data sheet figures | Purchasing note |
| W65C02S6TPG-14 | Western Design Center | 8-bit microprocessor | DIP-40 | Active | 212 | 1 wk | 9.95 | 14 MHz max at 5 V. ns: address valid 30 max, address hold 10 min, write data valid 25 max, write data hold 10 min, read data setup 10 min, read data hold 10 min |   |
| W65C02S6TQG-14 | Western Design Center | 8-bit microprocessor | QFP-44 | Active | 88 | 1 wk | 9.6 | as above |   |
| R6502AP | Rockwell | 8-bit microprocessor | DIP-40 | Obsolete | 5 | 2 wk | 24 | 2 MHz | Used pulls, seller will not test |
| MOS6502A | MOS Technology | 8-bit microprocessor | DIP-40 | Obsolete | 0 | none offered |   | 2 MHz |   |
| W65C22S6TPG-14 | Western Design Center | Versatile interface adapter | DIP-40 | Active | 96 | 1 wk | 9.25 | 14 MHz max at 5 V |   |
| W65C22N6TPG-14 | Western Design Center | Versatile interface adapter | DIP-40 | Active | 0 | 26 wk | 9.25 | TTL-level version |   |
| W65C51N6TPG-14 | Western Design Center | Asynchronous serial interface | DIP-28 | Active | 61 | 1 wk | 9.1 | 50 to 19,200 baud from 1.8432 MHz |   |
| R6551AP | Rockwell | Asynchronous serial interface | DIP-28 | Obsolete | 2 | 2 wk | 31 | 2 MHz | Used pulls |
| TL16C550CFN | Texas Instruments | UART with FIFO | PLCC-44 | Active | 0 | 22 wk | 8.4 |   |   |
| SC16C550BIA44 | NXP | UART with FIFO | PLCC-44 | Obsolete | 0 | none offered |   |   |   |
| AS6C6264-55PCN | Alliance Memory | SRAM 8K x 8 | DIP-28 0.6 in | Active | 340 | 1 wk | 3.15 | 55 ns access |   |
| AS6C62256-55PCN | Alliance Memory | SRAM 32K x 8 | DIP-28 0.6 in | Active | 512 | 1 wk | 3.9 | 55 ns access |   |
| FM1808-70-PG | Ramtron | FRAM nonvolatile memory 32K x 8 | DIP-28 0.6 in | Obsolete | 24 | 1 wk | 14.8 | 70 ns access from /CE, 60 ns /CE precharge, 130 ns cycle, endurance 1E12 cycles | New, sealed tubes, date code 1148 |
| FM18W08-SG | Infineon | FRAM nonvolatile memory 32K x 8 | SOIC-28 | Active | 145 | 1 wk | 17.2 | 70 ns access from /CE, 60 ns /CE precharge, 130 ns cycle, endurance 1E14 cycles, 2.7 to 5.5 V |   |
| DS1225AD-70+ | Analog Devices | NV SRAM 8K x 8 | DIP-28 module | Active | 40 | 1 wk | 38.5 | 70 ns access, unlimited writes, 10 yr data retention | Drop-in for 8K x 8 SRAM |
| DS1230Y-70+ | Analog Devices | NV SRAM 32K x 8 | DIP-28 module | Active | 31 | 1 wk | 44 | 70 ns access, unlimited writes, 10 yr data retention |   |
| AT28C64B-15PU | Microchip | EEPROM 8K x 8 | DIP-28 0.6 in | Active | 233 | 1 wk | 6.85 | 150 ns access, write time 10 ms, 1E5 write cycles |   |
| AT28C256-15PU | Microchip | EEPROM 32K x 8 | DIP-28 0.6 in | Active | 180 | 1 wk | 10.9 | 150 ns access, write time 10 ms, 1E4 write cycles |   |
| SST39SF010A-70-4C-PHE | Microchip | Flash 128K x 8 | DIP-32 | Active | 402 | 1 wk | 2.95 | 70 ns access |   |
| ATF22V10C-15PU | Microchip | Programmable logic, 10 macrocells | DIP-24 0.3 in | Active | 134 | 1 wk | 4.25 | 15 ns | Shop has programmer and WinCUPL |
| ATF16V8B-15PU | Microchip | Programmable logic, 8 macrocells | DIP-20 | Active | 208 | 1 wk | 2.1 | 15 ns | Shop has programmer and WinCUPL |
| ATF1504AS-10JU44 | Microchip | CPLD, 64 macrocells | PLCC-44 | Active | 57 | 1 wk | 5.6 | 10 ns | JTAG cable in shop |
| SN74HCT245N | Texas Instruments | Octal transceiver | DIP-20 | Active | 900 | 1 wk | 0.92 | 22 ns max |   |
| SN74LS245N | Texas Instruments | Octal transceiver | DIP-20 | Active | 640 | 1 wk | 1.1 | 12 ns max | Direct match to CPU-2 U6 |
| SN74HCT244N | Texas Instruments | Octal buffer | DIP-20 | Active | 720 | 1 wk | 0.88 | 28 ns max |   |
| SN74LS244N | Texas Instruments | Octal buffer | DIP-20 | Active | 655 | 1 wk | 1.05 | 18 ns max | Direct match to CPU-2 U8, U9 |
| SN74HCT573N | Texas Instruments | Octal transparent latch | DIP-20 | Active | 510 | 1 wk | 0.95 | 35 ns max |   |
| SN74HCT138N | Texas Instruments | 3-to-8 decoder | DIP-16 | Active | 800 | 1 wk | 0.71 | 36 ns max |   |
| SN74HC163N | Texas Instruments | 4-bit synchronous counter | DIP-16 | Active | 460 | 1 wk | 0.78 | 34 ns max |   |
| SN74HC74N | Texas Instruments | Dual D flip-flop | DIP-14 | Active | 980 | 1 wk | 0.62 |   |   |
| SN74HCT00N | Texas Instruments | Quad NAND | DIP-14 | Active | 1100 | 1 wk | 0.55 |   |   |
| SN74HCT08N | Texas Instruments | Quad AND | DIP-14 | Active | 770 | 1 wk | 0.55 |   |   |
| SN74HCT14N | Texas Instruments | Hex Schmitt inverter | DIP-14 | Active | 690 | 1 wk | 0.6 |   |   |
| MC1488N | Texas Instruments | Quad RS-232 driver | DIP-14 | Active | 300 | 1 wk | 0.85 | +/-12 V supplies |   |
| MC1489AN | Texas Instruments | Quad RS-232 receiver | DIP-14 | Active | 320 | 1 wk | 0.8 |   |   |
| MAX232N | Texas Instruments | Dual RS-232 driver/receiver | DIP-16 | Active | 415 | 1 wk | 1.75 | +5 V only, 1 uF capacitors |   |
| ECS-2100A-036 | ECS | Oscillator, 3.6864 MHz | DIP-14 can | Active | 95 | 1 wk | 2.4 | 50 ppm |   |
| ECS-2100A-147.4 | ECS | Oscillator, 14.7456 MHz | DIP-14 can | Active | 120 | 1 wk | 2.4 | 50 ppm |   |
| ECS-2100A-010 | ECS | Oscillator, 1.0000 MHz | DIP-14 can | Active | 66 | 1 wk | 2.4 | 50 ppm |   |
| ECS-2100A-040 | ECS | Oscillator, 4.0000 MHz | DIP-14 can | Active | 110 | 1 wk | 2.4 | 50 ppm |   |
| TL7705ACP | Texas Instruments | Supply supervisor, 4.55 V | DIP-8 | Active | 260 | 1 wk | 1.2 | open-collector outputs, both polarities |   |
| DS1813-5+ | Analog Devices | Reset supervisor, 4.62 V, 150 ms | TO-92 | Active | 75 | 1 wk | 2.65 | open drain with pull-up |   |
| 1N5817 | onsemi | Schottky diode, 1 A 20 V | DO-41 | Active | 2000 | stock | 0.18 |   |   |
| BAT85 | Nexperia | Schottky diode, 200 mA | DO-35 | Active | 1500 | stock | 0.14 |   |   |
| LCQT-SOIC28 | Aries | SOIC-28 to DIP-28 0.6 in adapter | DIP-28 pins | Active | 60 | 1 wk | 6.3 | plugs into a standard socket |   |
| 110-43-640-41 | Mill-Max | Socket, 40 pin, machined | DIP-40 | Active | 150 | stock | 3.1 |   |   |
| 110-43-628-41 | Mill-Max | Socket, 28 pin 0.6 in, machined | DIP-28 | Active | 220 | stock | 2.3 |   |   |
| 110-43-324-41 | Mill-Max | Socket, 24 pin 0.3 in, machined | DIP-24 | Active | 140 | stock | 1.95 |   |   |
| 110-43-320-41 | Mill-Max | Socket, 20 pin, machined | DIP-20 | Active | 300 | stock | 1.6 |   |   |
| 110-43-316-41 | Mill-Max | Socket, 16 pin, machined | DIP-16 | Active | 250 | stock | 1.3 |   |   |
| 110-43-314-41 | Mill-Max | Socket, 14 pin, machined | DIP-14 | Active | 260 | stock | 1.15 |   |   |
| 110-43-308-41 | Mill-Max | Socket, 8 pin, machined | DIP-8 | Active | 180 | stock | 0.7 |   |   |
| K104K15X7RF5TL2 | Vishay | Capacitor, 100 nF 50 V X7R | radial | Active | 5000 | stock | 0.09 |   |   |
| ECA-1CM470 | Panasonic | Capacitor, 47 uF 16 V | radial | Active | 600 | stock | 0.16 |   |   |
| T350A105K035AT | KEMET | Capacitor, 1 uF 35 V tantalum | radial | Active | 310 | stock | 0.64 |   |   |
| CFR-25JB-52-3K3 | Yageo | Resistor, 3.3k 1/4 W | axial | Active | 3000 | stock | 0.02 | other values same price |   |
| 302-S101 | On Shore | Header, 10 way shrouded | through hole | Active | 190 | stock | 0.48 | matches CPU-2 J2 |   |

## settings\_readout\_all\_lines.txt

[Open the file](inputs/settings_readout_all_lines.txt) · text, 1 KB

```
BC-40 SETTINGS BLOCK, ADDRESS 07C0-07FF
Read at the CPU-2 U4 socket with the analyzer, lines stopped, 2026-09-09, D. Tidwell
Line 3 was read before the run in the bus capture and the printer output.

LINE 1
07C0  A5 5A 7A 00 08 01 07 03 B4 00 31 77 06 29 51 00  .Zz.......1w.)Q.
07D0  50 52 45 53 53 20 53 54 20 20 4C 49 4E 45 20 31  PRESS ST  LINE 1
07E0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
07F0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 75 07  ..............u.

LINE 2
07C0  A5 5A 96 00 05 01 06 02 A0 00 88 01 77 23 40 00  .Z..........w#@.
07D0  50 52 45 53 53 20 53 54 20 20 4C 49 4E 45 20 32  PRESS ST  LINE 2
07E0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
07F0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 B4 07  ................

LINE 3
07C0  A5 5A 8D 00 0B 01 08 03 B4 00 12 04 47 86 31 00  .Z..........G.1.
07D0  50 52 45 53 53 20 53 54 20 20 4C 49 4E 45 20 33  PRESS ST  LINE 3
07E0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
07F0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 7A 07  ..............z.

LINE 4
07C0  A5 5A 71 00 0E 01 0B 04 DC 00 06 52 15 64 08 00  .Zq........R.d..
07D0  50 52 45 53 53 20 53 54 20 20 4C 49 4E 45 20 34  PRESS ST  LINE 4
07E0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
07F0  00 00 00 00 00 00 00 00 00 00 00 00 00 00 53 07  ..............S.
```

## site\_visit\_notes\_2026-09-09.docx

[Open the file](inputs/site_visit_notes_2026-09-09.docx) · Word document, 37 KB

#### Site visit notes, Press Street terminal

Job 2631. Wednesday 9 September 2026, 7:10 a.m. to 3:30 p.m. Dwight Tidwell, with Paul Abernathy and Bruce Chavez for the terminal.

##### What is there

- Four BC-40 frames, one per silo line, all bought new in 1987. All have the CPU-2 card at rev D. The other five cards in each frame are original and all test good.

- Lines 1, 2 and 3 are running. Line 4 has been down since 28 August. Its CPU-2 card is dead, U1 has failed. The memory was still holding, so I could read the settings with a test processor in the socket.

- U7 is labelled BC-40 R4 on all four. I read all four and they match byte for byte. The line 3 file is in the folder.

- AUTO strap is fitted on all four lines.

- Batteries have leaked on lines 1 and 4.

##### Power cuts

- Feeder trips a few times a year, more in storm season. In the 22 July cut, line 2 came back with E05. Bruce redid zero and span at the panel the same morning.

- Line 2 then ran two or three pounds heavy until 5 August, when a contractor wrote the old settings back into the memory on his bench. It has been right since.

- Line 3 has shown E05 once, in 2024. The battery tested good that time and the settings were put back the same way.

- PS-5 supply on line 3: 5.04 V at the backplane. /PFAIL goes low 14 ms before 4.75 V. Lines 1 and 2 were 12 and 13 ms.

##### Running figures, line 3, target 2,205 lb

| Item                      | Seen                                        |
|---------------------------|---------------------------------------------|
| Bulk feed                 | 55 lb per second, moves about with the bean |
| Dribble feed              | 9 lb per second                             |
| One batch, start to start | about 70 seconds                            |
| Batches per day, per line | 700 to 900, running day and night in season |
| Jogs per batch            | usually 2                                   |
| Accepted weight           | 2,202 to 2,207 lb over 40 tickets           |

Paul would like the spread in that last row brought down. He puts it on the processor being slow to shut the small gate.

##### Bus capture

- Line 3, clip on U1, one row per cycle. Eight segments from one run: switch-on, two bits of the first batch and so on, then mains off at the end. The header in the file lists them.

- The printer output file was taken off J2 pin 3 during the same run. It is the raw characters, three tickets and one LIST.

##### Printer

- The old Okidata on line 3 is worn out and the other three are close. The terminal has five SLT-80S printers on the shelf. I plugged one into our bench tester at 9600 and it prints and cuts.

- The existing cable fits the new printer. Connector J2 to 9-way, pin for pin.

##### Other

- The line 4 PRINT key needs a firm push. Contact cleaner fixed it.

- Room was 91 F with the door open. Coffee dust on everything.
