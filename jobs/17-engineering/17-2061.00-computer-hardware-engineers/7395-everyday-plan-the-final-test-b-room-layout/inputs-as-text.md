# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B4-118-EX\_existing.dxf

[Open the file](inputs/B4-118-EX_existing.dxf) · CAD drawing (DXF), 107 KB

```
Drawing with 143 objects on the layers 0, Defpoints, A-WALL, A-DOOR, A-GLAZ, S-COLS, E-POWR, E-PANL, T-DATA, M-HVAC, P-FIXT, A-ANNO-DIMS, A-ANNO-TEXT, A-ANNO-TTLB, A-ANNO-VPRT
Text in the drawing:
FIN-TUBE RADIATOR
4-118A  PR 3'-0" x 7'-0"
COL C4 16x16
PNL LP-4B
UTILITY SINK
US-1
SD-1 (CLG)
SD-2 (CLG)
R-N1
CKT 1
R-N2
CKT 1
R-N3
CKT 3
R-N4
CKT 3
R-E1 CKT 2
R-S1
CKT 12
R-S2
CKT 14
R-S3
CKT 14
R-W1 CKT 8
D-N1
D-N2
D-N3
D-N4
D-E1
D-S1
D-S2
D-S3
R-C1 CKT 7
D-C1
R-C2 CKT 9
D-C2
ROOM 4-118
864 SF   CLG 9'-6" ACT
WINDOWS, SILL 36" AFF
CORRIDOR 4-100
N
```

## B4-118-EX\_existing.pdf

[Open the file](inputs/B4-118-EX_existing.pdf) · PDF, 160 KB

1 drawn or scanned page (160 KB).

## B4-118\_outlets\_jacks\_2026-02-03.csv

[Open the file](inputs/B4-118_outlets_jacks_2026-02-03.csv) · CSV table, 1 KB

| Tag | Type | Wall | X\_in | Y\_in | AFF\_in | Config | Circuit (LP-4B) | Port A | Port B | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| R-N1 | Receptacle | North | 60 | 288 | 18 | Duplex 5-20R | 1 |   |   |   |
| R-N2 | Receptacle | North | 150 | 288 | 18 | Duplex 5-20R | 1 |   |   |   |
| R-N3 | Receptacle | North | 240 | 288 | 18 | Duplex 5-20R | 3 |   |   |   |
| R-N4 | Receptacle | North | 330 | 288 | 18 | Duplex 5-20R | 3 |   |   |   |
| R-E1 | Receptacle | East | 432 | 174 | 48 | Duplex 5-20R GFCI | 2 |   |   | GFCI, in-use cover |
| R-S1 | Receptacle | South | 348 | 0 | 18 | Quad 5-20R | 12 |   |   | Dedicated, isolated ground. Nothing else on ckt 12 |
| R-S2 | Receptacle | South | 288 | 0 | 18 | Duplex 5-20R | 14 |   |   |   |
| R-S3 | Receptacle | South | 204 | 0 | 18 | Duplex 5-20R | 14 |   |   |   |
| R-W1 | Receptacle | West | 0 | 60 | 18 | Duplex 5-20R | 8 |   |   | Convenience / floor machine |
| R-C1 | Receptacle | Column C4, west face | 232 | 144 | 18 | Quad 5-20R | 7 |   |   |   |
| R-C2 | Receptacle | Column C4, east face | 248 | 144 | 18 | Quad 5-20R | 9 |   |   |   |
| D-N1 | Data | North | 68 | 288 | 18 | 2-port Cat6A |   | 4118-01 | 4118-02 |   |
| D-N2 | Data | North | 158 | 288 | 18 | 2-port Cat6A |   | 4118-03 | 4118-04 | Port B fails cert (open pair). Re-terminate on next cabling visit, do not use |
| D-N3 | Data | North | 248 | 288 | 18 | 2-port Cat6A |   | 4118-05 | 4118-06 |   |
| D-N4 | Data | North | 338 | 288 | 18 | 2-port Cat6A |   | 4118-07 | 4118-08 |   |
| D-E1 | Data | East | 432 | 182 | 48 | 2-port Cat6A |   | 4118-09 | 4118-10 | Weatherproof plate |
| D-S1 | Data | South | 356 | 0 | 18 | 2-port Cat6A |   | 4118-11 | 4118-12 |   |
| D-S2 | Data | South | 296 | 0 | 18 | 2-port Cat6A |   | 4118-13 | 4118-14 |   |
| D-S3 | Data | South | 212 | 0 | 18 | 2-port Cat6A |   | 4118-15 | 4118-16 |   |
| D-C1 | Data | Column C4, west face | 232 | 140 | 18 | 2-port Cat6A |   | 4118-17 | 4118-18 |   |
| D-C2 | Data | Column C4, east face | 248 | 140 | 18 | 2-port Cat6A |   | 4118-19 | 4118-20 |   |

## FTB\_position\_list\_4-118.xlsx

[Open the file](inputs/FTB_position_list_4-118.xlsx) · Excel workbook, 15 KB

**Sheet: Positions**

| Final Test B, position list for move to 4-118 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| R. Moretti, Mfg Test. Last updated 02/06/2026. Keyboard and mouse at every position are USB and are not listed on Devices. |   |   |   |   |   |   |   |   |   |
| Pos | Name | What happens there | Staffing | Furniture | PC there today | RAM needed, GB | Displays needed | Connected load, A (from Devices) | Notes |
| T1 | Safety | Hipot, ground bond, leakage | 1 operator | ESD bench 72 x 30 | PC-0412 | 8 | 1 | 6 |   |
| T2 | Firmware load | Load and serialize, 4 up | 1 operator | ESD bench 72 x 30 | PC-0415 | 8 | 1 | 4.5 |   |
| T3 | Motion | Stage and injector alignment | 1 operator | ESD bench 72 x 30 | PC-0398 | 16 | 1 | 5.5 |   |
| T4 | Absorbance 1 | Wavelength, linearity | 1 operator | ESD bench 72 x 30 | PC-0401 | 16 | 1 | 5 | T4 and T5 are identical |
| T5 | Absorbance 2 | Wavelength, linearity | 1 operator | ESD bench 72 x 30 | PC-0402 | 16 | 1 | 5 | T4 and T5 are identical |
| T6 | Luminescence | Low light sensitivity, crosstalk | 1 operator | ESD bench 72 x 30 | PC-0561 | 32 | 2 | 6.5 | Image processing runs out of memory under 32 GB |
| T7 | Fluidics | Dispense volume, leak, aspirate. WET | 1 operator | Stainless bench 72 x 30 | PC-0408 | 8 | 1 | 6 | PC has been splashed twice |
| T8 | Burn-in | 16 h overnight soak, 12 units | Load and unload only | 2 racks + PC stand | PC-0405 | 16 | 1 | 13.8 |   |
| T9 | Final QA and pack-out | Visual, certificate, carton label | 1 operator | ESD bench 72 x 30 | PC-0548 | 8 | 2 | 14.5 |   |
| DB | Debug | Failures from any position | 1 tech, part time | ESD bench 72 x 30 | PC-0419 | 16 | 1 | 6 | Wants to be near T4, T5 and T6 |
| T9 load includes LJ1. LP1 is shared by T1 and T2 and is its own line on Devices. |   |   |   |   |   |   |   |   |   |

**Sheet: Devices**

| Devices by position |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sizes in inches, W x D x H. Amps at 120 V, measured at 2-204 in January or from nameplate. |   |   |   |   |   |   |   |
| Pos | Device | Size | Where it sits | Connection to PC | Load, A | Moves from 2-204? | Notes |
| T1 | Hipot / ground-bond tester, HB-7 | 17 x 18 x 6 | Bench | RS-232, 1 port | 4 | Move | Interlock lid wired to tester, no PC connection |
| T1 | Unit under test (UUT) | 19 x 17 x 13 | Bench, in interlock lid | None | 1 |   |   |
| T1 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T1 | PC and monitor |   |   |   | 1 | See note | 19 in. VGA monitor today |
| T2 | UUT x 4 | 19 x 17 x 13 each | 2-tier load shelf 40 x 20 on bench | USB, 4 ports | 3.2 | Move shelf | Four units load at once |
| T2 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T2 | PC and monitor |   |   |   | 1.3 | See note |   |
| T1/T2 | Label printer LP1 (serial and safety labels) | 11 x 19 x 12 | Printer stand 24 x 24 | USB today | 1.5 | Move | T2 prints serial labels, T1 prints safety pass labels. T1 does not have a printer today and walks over to T2 |
| T3 | Stage alignment fixture (UUT sits on it) | 36 x 28 x 20 | Bench | Encoder cable 10 ft to counter card in PC | 3 | Move | Card: CC-4 encoder counter, PCIe x4, full height only |
| T3 | UUT | on fixture |   | RS-232 service port, 1 port | 1 |   |   |
| T3 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T3 | PC and monitor |   |   |   | 1.5 | See note |   |
| T4 | Reference source | 14 x 16 x 8 | Bench | RS-232, 1 port | 2.5 | Move |   |
| T4 | Optical power meter | 9 x 14 x 5 | Bench | GPIB | 0.5 | Move | On PCI GPIB card today |
| T4 | UUT | 19 x 17 x 13 | Bench | USB | 1 |   |   |
| T4 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T4 | PC and monitor |   |   |   | 1 | See note |   |
| T5 | Reference source | 14 x 16 x 8 | Bench | RS-232, 1 port | 2.5 | Move |   |
| T5 | Optical power meter | 9 x 14 x 5 | Bench | GPIB | 0.5 | Move | On PCI GPIB card today |
| T5 | UUT | 19 x 17 x 13 | Bench | USB | 1 |   |   |
| T5 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T5 | PC and monitor |   |   |   | 1 | See note |   |
| T6 | Dark box with cooled camera (UUT sits inside) | 30 x 26 x 28 | Bench | Camera Link 16 ft to frame grabber in PC; box controller RS-232, 1 port | 3.5 | Move | Grabber: FG-2, PCIe x8, full height only. Already in PC-0561 |
| T6 | UUT | in dark box |   | USB | 1 |   |   |
| T6 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T6 | PC and 2 monitors |   |   |   | 2 | See note | On dual arm |
| T7 | Vacuum / dispense pump | 12 x 16 x 14 | Under bench | None | 3.5 | Move | Drain hose to sink, 6 ft |
| T7 | Balance, 0.01 g | 10 x 14 x 4 | Bench | RS-232, 1 port | 0.2 | Move |   |
| T7 | UUT (washer) | 19 x 17 x 13 in 24 x 24 drip tray | Bench | RS-232, 1 port | 1.5 |   |   |
| T7 | Barcode scanner, sealed | handheld | Bench | USB | 0 | Move |   |
| T7 | PC and display |   |   |   | 0.8 | See note |   |
| T8 | Burn-in rack A, 6 units | 48 x 24 x 78 | Floor | RS-232, 6 ports | 6.3 | Move | Front to back airflow |
| T8 | Burn-in rack B, 6 units | 48 x 24 x 78 | Floor, beside rack A | RS-232, 6 ports | 6.3 | Move | DB9 cables on hand are 15 ft |
| T8 | UPS, 750 VA (PC only) | 6 x 15 x 9 | PC stand | USB | 0.1 | Move |   |
| T8 | Barcode scanner | handheld | PC stand | USB | 0 | Move |   |
| T8 | PC and monitor |   | PC stand 30 x 24 |   | 1.1 | See note | Two MS-8 8-port serial cards in PC-0405 today. 19 in. VGA monitor |
| T9 | Label printer LP2 (carton labels) | 11 x 19 x 12 | Bench | USB | 1.5 | Move | T9 only |
| T9 | UUT | 19 x 17 x 13 | Bench | None | 1 |   | Final visual |
| T9 | Barcode scanner | handheld | Bench | USB | 0 | Move |   |
| T9 | Tape machine | 12 x 18 x 14 | Cart or under bench | None | 1.5 | Move |   |
| T9 | PC and 2 monitors |   |   |   | 1.5 | See note | One monitor today. QA wants the batch record up on a second one |
| T9 | Laser printer LJ1 (test certificates, all positions) | 17 x 18 x 15 | Printer stand 24 x 24, beside T9 | Ethernet | 9 | Move | 9.0 A is with the fuser on |
| DB | Oscilloscope | 15 x 7 x 10 | Bench | USB | 1 | Move |   |
| DB | Bench supply and iron | 14 x 14 x 8 | Bench | None | 3 | Move |   |
| DB | UUT | 19 x 17 x 13 | Bench | USB and RS-232, 1 port | 1 |   |   |
| DB | PC and monitor |   |   |   | 1 | See note |   |

**Sheet: Furniture**

| Furniture and floor items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All on hand in 2-204. Nothing new is being bought. |   |   |   |   |   |   |
| Item | W, in | D, in | H, in | Qty | For | Notes |
| ESD bench, with power rail and upper shelf | 72 | 30 | 36 | 8 | T1, T2, T3, T4, T5, T6, T9, DB | Rail cord 6 ft. Can butt end to end or back to back |
| Stainless bench with splash lip | 72 | 30 | 36 | 1 | T7 | Rail cord 6 ft |
| Burn-in rack | 48 | 24 | 78 | 2 | T8 | Keep A and B together |
| PC stand, on casters | 30 | 24 | 40 | 1 | T8 |   |
| Printer stand | 24 | 24 | 30 | 2 | LP1, LJ1 |   |
| WIP cart | 36 | 24 | 40 | 3 | 1 in, 1 in process, 1 out | Units ride on these between positions |
| Golden unit cabinet, locked | 48 | 24 | 72 | 1 | T4, T5, T6 reference units |   |
| ESD parts cabinet | 36 | 24 | 72 | 1 | DB, general |   |

**Sheet: Unit flow**

| Unit flow |   |   |
|---|---|---|
| Normal day, January 2026 average |   |   |
| Product | Units per day | Route |
| AX-200 absorbance reader | 7 | T1 &gt; T2 &gt; T3 &gt; T4 or T5 &gt; T8 &gt; T9 |
| LX-400 luminescence reader | 3 | T1 &gt; T2 &gt; T3 &gt; T6 &gt; T8 &gt; T9 |
| WD-50 plate washer | 2 | T1 &gt; T2 &gt; T3 &gt; T7 &gt; T8 &gt; T9 |

## FW\_FTB\_move\_floor\_notes.eml

[Open the file](inputs/FW_FTB_move_floor_notes.eml) · email, 2 KB

```
From: Lori Burton <lori.burton@corriveausci.com>
To: Ama Hamilton <ama.hamilton@corriveausci.com>
Cc: Ryan Moretti <ryan.moretti@corriveausci.com>, Terry Dunn <terry.dunn@corriveausci.com>
Date: Mon, 09 Feb 2026 08:41:17 -0500
Subject: FW: FTB move to 4-118, floor notes

Ama,

Ryan's and Terry's notes for ESR-26-0417 below. I agree with all of it.

Lori

-----Original Message-----
From: Ryan Moretti
Sent: Friday, February 6, 2026 3:52 PM
To: Lori Burton
Cc: Terry Dunn
Subject: RE: FTB move to 4-118, floor notes

Lori,

From the techs on both shifts:

- T1, T2 and T3 should sit in order along one wall. Every unit goes through
  those three and we hand-carry between them.
- T1 needs to be able to reach LP1. Put it between T1 and T2 if it fits.
- T9 close to the door, with LJ1 next to it. Everyone walks to LJ1 for certs.
- Burn-in gets loaded from a cart at the end of the day. Right now we have to
  move T9's chair to get the cart in. Please fix that.
- Debug near T4/T5/T6, most of what it sees comes from there.
- Golden unit cabinet within a few steps of T4/T5/T6. Parts cabinet anywhere
  along a wall.
- One cart parks by T1 (in), one by T9 or the door (out), one floats but needs a
  home that isn't in the aisle.
- T7: third keyboard since summer. The PC sits on the bench next to the drip
  tray, so no surprise.
- T2 loads four at a time. The current PC has no port left for the scanner so
  they unplug a unit to scan.

Position list is updated. Amps are from the clamp meter in January.

Ryan

-----Original Message-----
From: Terry Dunn
Sent: Wednesday, February 4, 2026 11:20 AM
To: Lori Burton; Ryan Moretti
Subject: FTB move to 4-118, floor notes

Lori, Ryan,

4-118 is empty and the floor is done. Base drawing B4-118-EX and the outlet and
jack list are on the share.

- What is on the drawing is what you get. The electrician is booked until July,
  so no new circuits, outlets or jacks before the move.
- Column C4 has power and data on the east and west faces. Benches can butt up
  to it.
- Keep things off the radiator under the windows. It is a 4 in. deep fin-tube and
  it runs hot until April.
- Ckt 12 was pulled for a burn-in load by the last group. It is the only
  dedicated one in the room.
- D-N2 port B is bad. Charles Le has it on his list but not before the move.
- R-W1 is for the floor machine, leave it open if you can.

Terry Dunn
Facilities Engineering, Bldg 4
```

## TSH-014\_RevD\_station\_layout\_standard.pdf

[Open the file](inputs/TSH-014_RevD_station_layout_standard.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Corriveau Scientific Instruments
TSH-014 Rev D
Test Systems Hardware. Printed copies are uncontrolled.
Page 1
Test Station Layout Standard
Document
Revision
Effective
Owner
Approved
TSH-014
D
11/17/2025
Anita Lee, Test Systems Hardware
Mary Andrews, EHS and
Facilities
1. Scope
Applies to production test rooms at the Burlington site: where test positions go, which computer each one gets,
and how devices connect. Furniture and racks are dimensioned from finished wall faces.
2. Computer types
Type
What it is
Slots
COM
USB
Use it for
M
Micro, mounts behind monitor
None
None
6
Positions with no cards and no
serial instruments
S
Small form factor
2 low profile: x16, x4
1
8
Serial instruments, low profile
cards
T
Tower
2 full height: x16, x4
1
8
Full height cards only
P
Sealed panel PC, IP66
None
2
4
Wet positions
2.1  Use the smallest type that takes the cards and gives the native ports the position needs.
2.2  Windows 11 only. Windows 10 machines were blocked from the test VLAN on 10/14/2025 and run on an
exception until their station is next moved or rebuilt. 6th and 7th generation machines are not upgraded.
2.3  Take machines from stock shown as Available. A Windows 11 machine already at the station moves with it
if its type is right.
2.4  S and T machines hang under the bench or sit on a stand or shelf. No computer sits on the floor.
3. Connections
3.1  Production instruments on RS-232 use native COM ports or a multiport card. USB to serial adapters are for
debug benches only.
3.2  Conventional PCI cards are retired. GPIB is by USB adapter.
3.3  Leave one USB port free. If devices would use them all, fit a powered hub. Bus powered hubs are not used
in production.
3.4  Maximum cable lengths: USB 16 ft, GPIB 6 ft per instrument, Camera Link 30 ft, RS-232 50 ft.
3.5  A printer used by more than one position goes on the network with its own port. Printers are not shared
through a PC.
3.6  Monitors are 22 in. or larger with a digital input, on arms.
4. Where positions go
4.1  Safety (hipot). At the end of a run, with at least 36 in. between its bench and the next work position. A
printer stand may stand in the gap.
4.2  Absorbance. Bench at least 12 ft from any window.
4.3  Luminescence. Bench at least 18 ft from any window, 8 ft from burn-in racks, and 4 ft in plan from any
supply diffuser.

--- page 2 of 2 ---
Corriveau Scientific Instruments
TSH-014 Rev D
Test Systems Hardware. Printed copies are uncontrolled.
Page 2
4.4  Wet positions. Within 6 ft of the sink. GFCI receptacle. No other position, and no other computer, within 4 ft
of the wet bench or the sink.
4.5  Burn-in. On a dedicated circuit with nothing else on it but the burn-in PC. 6 in. clear behind the racks and
36 in. clear in front.
5. Power and data
5.1  Load on a 20 A circuit is 16 A at most, adding every device that can be on together.
5.2  Each bench plugs its rail into one receptacle no more than 5 ft from the bench. No extension cords and no
cords across an aisle. Laser printers plug into the wall, not a rail.
5.3  One network port per computer and per network printer.
5.4  Patch cord length is the distance along the bench or wall from jack to device plus 4 ft for drops and slack,
taken up to the next stock length: 5, 7, 10 or 14 ft.
6. Clearances
Where
Minimum
Between bench fronts with operators on both sides
72 in.
Bench front to a wall, rack, cabinet or parked cart
48 in.
Cart route, door to every position
44 in. clear, furniture to furniture
In front of an electrical panel
36 in. deep x 30 in. wide, centered on the panel, nothing
stored
Inside a double door
Full width of the opening, 48 in. deep
Radiators
12 in. from the face of the fins
7. What a layout package contains
7.1  Layout drawing. Built on the current Facilities base, plotted 11 x 17 at 1/4 in. = 1 ft 0 in. Shows all furniture
and racks to size with position tags, the operator side, each computer with its type, monitors, printers and
bench instruments, the receptacle and jack each position uses, required clear zones, and dimensions
enough to set every bench from a wall or column. New work goes on its own layers with names starting
Q-. Base layers are not edited.
7.2  Station schedule. Excel. For each position: computer type, asset tag and where it comes from; displays;
each device and how it connects; changes to make before the move (cards, brackets, adapters, hubs,
printer kits, monitors); receptacle, circuit and load; jack, port and patch cord length. Also circuit totals, a
pull list from stock, and the machines coming out of service.
7.3  Drawing number is TSH-LAY-, room number, sequence. First issue is Rev A.
Rev
Date
Change
B
03/2022
Added wet position rules
C
06/2024
Panel PC added as type P. Micro replaces all-in-one
D
11/2025
Windows 10 removed. PCI cards retired. Section 7 rewritten
```

## TestPC\_inventory\_2026-02-06.xlsx

[Open the file](inputs/TestPC_inventory_2026-02-06.xlsx) · Excel workbook, 9 KB

**Sheet: Computers**

| Test PC inventory, Burlington |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test Systems Hardware. Exported 02/06/2026. Scope: Final Test B and Bldg 4 stockroom cage. |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | TSH-014 type | Model | CPU | RAM, GB | OS | Expansion slots | Native COM | USB ports | Video out | Location | Status | Notes |
| PC-0388 | Legacy | OptiPlex 7050 MT | i5-7500 | 8 | Windows 10 | 1 x16 FH, 1 x4 FH, 1 PCI | 1 | 10 | VGA, DP, HDMI | 4-Cage | In use | Spare. No Win 11 path |
| PC-0398 | Legacy | OptiPlex 7050 MT | i5-7500 | 16 | Windows 10 | 1 x16 FH, 1 x4 FH, 1 PCI | 1 | 10 | VGA, DP, HDMI | 2-204 T3 | In use | CC-4 counter card fitted |
| PC-0401 | Legacy | OptiPlex 7040 MT | i5-6500 | 8 | Windows 10 | 1 x16 FH, 1 x4 FH, 1 PCI | 1 | 10 | VGA, DP, HDMI | 2-204 T4 | In use | PCI GPIB card fitted |
| PC-0402 | Legacy | OptiPlex 7040 MT | i5-6500 | 8 | Windows 10 | 1 x16 FH, 1 x4 FH, 1 PCI | 1 | 10 | VGA, DP, HDMI | 2-204 T5 | In use | PCI GPIB card fitted |
| PC-0405 | Legacy | OptiPlex 7040 MT | i5-6500 | 16 | Windows 10 | 1 x16 FH, 1 x4 FH, 1 PCI | 1 | 10 | VGA, DP, HDMI | 2-204 T8 | In use | 2 x MS-8 serial cards fitted |
| PC-0408 | Legacy | OptiPlex 7040 SFF | i5-6500 | 8 | Windows 10 | 1 x16 LP, 1 x4 LP | 1 | 10 | VGA, DP, HDMI | 2-204 T7 | In use | Corrosion on front USB |
| PC-0412 | Legacy | OptiPlex 7040 SFF | i5-6500 | 8 | Windows 10 | 1 x16 LP, 1 x4 LP | 1 | 10 | VGA, DP, HDMI | 2-204 T1 | In use |   |
| PC-0415 | Legacy | OptiPlex 7040 Micro | i5-6500T | 8 | Windows 10 | None | 0 | 6 | DP, HDMI | 2-204 T2 | In use |   |
| PC-0419 | Legacy | OptiPlex 7050 SFF | i5-7500 | 16 | Windows 10 | 1 x16 LP, 1 x4 LP | 1 | 10 | VGA, DP, HDMI | 2-204 DB | In use |   |
| PC-0548 | M | OptiPlex Micro 7010 | i5-13500T | 16 | Windows 11 Pro | None | 0 | 6 | DP, HDMI | 2-204 T9 | In use | Deployed 08/2024 |
| PC-0561 | T | Precision 3660 Tower | i7-13700 | 32 | Windows 11 Pro | 1 x16 FH, 1 x4 FH | 1 | 8 | 3 x DP, HDMI | 2-204 T6 | In use | FG-2 frame grabber in x16 slot |
| PC-0577 | M | OptiPlex Micro 7010 | i5-13500T | 16 | Windows 11 Pro | None | 0 | 6 | DP, HDMI | 2-110 | In use | Incoming inspection, not FTB |
| PC-0590 | T | Precision 3660 Tower | i7-13700 | 32 | Windows 11 Pro | 1 x16 FH, 1 x4 FH | 1 | 8 | 3 x DP, HDMI | R&amp;D Optics | On loan | Back 04/30/2026 |
| PC-0602 | S | OptiPlex SFF 7010 | i5-13500 | 16 | Windows 11 Pro | 1 x16 LP, 1 x4 LP | 1 | 8 | 2 x DP, HDMI | 4-Cage | Available | Factory COM port |
| PC-0603 | S | OptiPlex SFF 7010 | i5-13500 | 16 | Windows 11 Pro | 1 x16 LP, 1 x4 LP | 1 | 8 | 2 x DP, HDMI | 4-Cage | Available | Factory COM port |
| PC-0604 | S | OptiPlex SFF 7010 | i5-13500 | 16 | Windows 11 Pro | 1 x16 LP, 1 x4 LP | 1 | 8 | 2 x DP, HDMI | 4-Cage | Available | Factory COM port |
| PC-0605 | S | OptiPlex SFF 7010 | i5-13500 | 16 | Windows 11 Pro | 1 x16 LP, 1 x4 LP | 1 | 8 | 2 x DP, HDMI | 4-Cage | Available | Factory COM port |
| PC-0606 | S | OptiPlex SFF 7010 | i5-13500 | 16 | Windows 11 Pro | 1 x16 LP, 1 x4 LP | 1 | 8 | 2 x DP, HDMI | 4-Cage | Reserved | ESR-26-0388, Bldg 2 repair |
| PC-0611 | M | OptiPlex Micro 7010 | i5-13500T | 16 | Windows 11 Pro | None | 0 | 6 | DP, HDMI | 4-Cage | Available | VESA bracket in box |
| PC-0612 | M | OptiPlex Micro 7010 | i5-13500T | 16 | Windows 11 Pro | None | 0 | 6 | DP, HDMI | 4-Cage | Available | VESA bracket in box |
| PC-0613 | M | OptiPlex Micro 7010 | i5-13500T | 16 | Windows 11 Pro | None | 0 | 6 | DP, HDMI | 4-Cage | Available | VESA bracket in box |
| PC-0621 | T | Precision 3660 Tower | i7-13700 | 16 | Windows 11 Pro | 1 x16 FH, 1 x4 FH | 1 | 8 | 3 x DP, HDMI | 4-Cage | Available |   |
| PC-0630 | P | Panel PC, fanless, 15.6 in. touch, IP66 | i5-1235U | 16 | Windows 11 Pro | None | 2 | 4 | Built in | 4-Cage | Available | VESA arm and 24 V supply in box |
| PC-0631 | P | Panel PC, fanless, 15.6 in. touch, IP66 | i5-1235U | 16 | Windows 11 Pro | None | 2 | 4 | Built in | Vendor RMA | Out | Touch fault, no return date |

**Sheet: Peripherals and parts**

| Peripherals, cards, cables |   |   |   |   |
|---|---|---|---|---|
| FH = full height bracket, LP = low profile bracket |   |   |   |   |
| Item | Qty | Where | Status | Notes |
| Monitor, 24 in., DP/HDMI | 8 | 2-204: T2, T3, T4, T5, T6 (2), T9, DB | In use | Good |
| Monitor, 24 in., DP/HDMI | 4 | 4-Cage | Available | New, cables in box |
| Monitor, 19 in., VGA only | 3 | 2-204: T1, T7, T8 | In use | 2012 to 2014 vintage |
| Monitor arm, single, bench clamp | 7 | 2-204: T1, T2, T3, T4, T5, T8, DB | In use | VESA 75/100 |
| Monitor arm, dual, bench clamp | 1 | 2-204: T6 | In use |   |
| Monitor arm, dual, bench clamp | 1 | 4-Cage | Available |   |
| Barcode scanner, USB | 9 | 2-204: all but DB | In use | T7 is the sealed model |
| Keyboard and mouse set, USB | 9 | 2-204: all but T7 | In use |   |
| Keyboard, sealed IP68, with touchpad, USB | 2 | 4-Cage | Available | One USB plug |
| Label printer ZT230, USB and RS-232 | 2 | 2-204: LP1 at T2, LP2 at T9 | In use | Will take the internal Ethernet kit |
| ZT230 internal Ethernet kit | 1 | 4-Cage | Available | Field install, 20 min |
| Laser printer, mono, Ethernet | 1 | 2-204: LJ1 | In use |   |
| CC-4 encoder counter card, PCIe x4, FH | 1 | In PC-0398 | In use | No LP bracket made. Win 11 driver 4.2 tested 11/2025 |
| FG-2 frame grabber, PCIe x8, FH | 1 | In PC-0561 | In use |   |
| MS-8 serial card, 8 port RS-232, PCIe x1 | 2 | In PC-0405 | In use | FH brackets fitted |
| MS-8 LP bracket kit | 2 | 4-Cage | Available |   |
| GPIB card, conventional PCI | 2 | In PC-0401, PC-0402 | In use | No driver after Win 10 |
| USB to GPIB adapter | 2 | 4-Cage | Available | 6 ft USB lead attached, plugs onto instrument |
| USB to RS-232 adapter, 1 port | 5 | 4-Cage | Available |   |
| USB hub, 7 port, powered | 2 | 4-Cage | Available | Needs one outlet on the rail |
| USB hub, 4 port, bus powered | 3 | 4-Cage | Available |   |
| CPU hanger, under bench, SFF or tower | 8 | 4-Cage | Available | Adjustable |
| UPS, 750 VA | 1 | 2-204: T8 | In use | Battery 06/2025 |
| Patch cord, Cat6A, 5 ft | 20 | 4-Cage | Available |   |
| Patch cord, Cat6A, 7 ft | 20 | 4-Cage | Available |   |
| Patch cord, Cat6A, 10 ft | 20 | 4-Cage | Available |   |
| Patch cord, Cat6A, 14 ft | 12 | 4-Cage | Available |   |
