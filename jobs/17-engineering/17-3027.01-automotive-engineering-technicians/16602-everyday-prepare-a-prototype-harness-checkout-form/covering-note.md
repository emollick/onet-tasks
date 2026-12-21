Wayne,

The EF-112 for harness 4471-212, SN P-003 is ready: EF-112_4471-212_P-003.xlsx. It matches Rev C of both drawings plus ECN 2614.

| Tab | Contents |
|---|---|
| 1 Visual | 14 connectors, 4 ring terminals, 9 fuses, 2 relays |
| 2 Continuity | 65 lines: 33 single wires, 22 spliced paths, 10 bus bar connections |
| 3 Isolation | 38 circuits, 9 pairs, and the CAN termination reading: 120 Ω, accept 114 to 126 |
| 4 Power-up | 13 cavities in states A to F |

**Where ECN 2614 makes the form differ from the Rev C drawings**
- **Fan 6 diag:** wire 146 is at J3-30, and J3-18 is plugged.
- **XS3 pinout:** A is return, B is +5 V and C is signal.
- **F7:** 10 A.
- **Trunk P4 to P5:** 950 mm. This raises the length and limit on the CAC fan power, command and diag wires, the charge air temp wires and the CAN legs to XT1.

Pin and fuse changes are marked in Remarks, so Justin won't take them for build errors.

**Before Thursday**
1. **Terminator plug TP1:** the CAN termination reading needs it. The schematic mentions it but gives no part number, and it isn't in the connector schedule. Please check that it is coming with the harness or that we have one in the lab.
2. **Cover:** I put in my name as preparer, and yours and Justin's in the release block. The prepared-by date, release initials and dates, and the equipment block are blank.

**Added to the blank form**
- Each test tab has short setup notes, and tab 4 has a table of the six states by cavity number, so Justin doesn't need ES-0417 beside him.
- Wire colors are spelled out, and spliced lines show both leg lengths in Remarks.
- One measured cell is grayed out: battery circuit to battery +, which ES-0417 excludes.

It prints on 10 landscape Letter pages, with column headings on every page and the harness and serial number at the top. I checked the pages in LibreOffice, not Excel, so take a quick look at print preview before printing.

Isabella
