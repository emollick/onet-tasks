# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-CR2-LIB-210\_revD\_layout\_check.xlsx

[Open the file](output/BI-CR2-LIB-210_revD_layout_check.xlsx) · Excel workbook, 31 KB

**Sheet: Comparison**

| Device-by-device comparison, layout against BI-CR2-LIB-210 Rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Layout figures are read from the DXF geometry: gate = POLY over ACTIVE, nets traced through MET1, CONT, POLY and ACTIVE. Width in microns = fingers x lambda per finger x 0.30. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sheet (Rev D) |   |   |   |   |   |   | Layout as found (Rev C DXF) |   |   |   |   |   |   |   | Finding and action |
| Cell | Device | Type | Gate | Source / drain | W | L | Gate centre x, lambda | Fingers | Lambda per finger | L, lambda | W | L | Source / drain | Check |   |
| INVX4<br>sheet 2 | MP1 | P | A | VDD - Y | 13.2 | 0.6 | 8, 16 | 2 | 22 | 2 | 13.2 | 0.6 | VDD - Y | OK | Agrees. Not changed. |
|   | MN1 | N | A | Y - GND | 6 | 0.6 | 8, 16 | 2 | 10 | 2 | 6 | 0.6 | Y - GND | OK | Agrees. Not changed. |
| NAND2X1<br>sheet 3 | MP1 | P | A | VDD - Y | 4.2 | 0.6 | 8 | 1 | 14 | 2 | 4.2 | 0.6 | VDD - Y | OK | Agrees. Not changed. |
|   | MP2 | P | B | VDD - Y | 4.2 | 0.6 | 16 | 1 | 14 | 2 | 4.2 | 0.6 | VDD - Y | OK | Agrees. Not changed. |
|   | MN1 | N | A | Y - n1 | 3.6 | 0.6 | 8 | 1 | 12 | 2 | 3.6 | 0.6 | n1 - GND | DIFFERS | Series order reversed: A sits at GND, sheet has it at Y (note 4). N stack ends swapped: Y now lands on the left end, GND on the right. Gates and pins not moved. |
|   | MN2 | N | B | n1 - GND | 3.6 | 0.6 | 16 | 1 | 12 | 2 | 3.6 | 0.6 | Y - n1 | DIFFERS | Series order reversed: B sits at Y, sheet has it at GND. Corrected with MN1. |
| NOR2X1<br>sheet 4 | MP1 | P | A | VDD - n1 | 7.2 | 0.6 | 8 | 1 | 22 | 2 | 6.6 | 0.6 | VDD - n1 | DIFFERS | W is 6.6, sheet calls for 7.2. P active extended down by 2 lambda (bottom edge 35.5 to 33.5). |
|   | MP2 | P | B | n1 - Y | 7.2 | 0.6 | 16 | 1 | 22 | 2 | 6.6 | 0.6 | n1 - Y | DIFFERS | W is 6.6, sheet calls for 7.2. Same active, corrected with MP1. |
|   | MN1 | N | A | Y - GND | 1.8 | 0.6 | 8 | 1 | 6 | 2 | 1.8 | 0.6 | Y - GND | OK | Agrees. Not changed. |
|   | MN2 | N | B | Y - GND | 1.8 | 0.6 | 16 | 1 | 6 | 2 | 1.8 | 0.6 | Y - GND | OK | Agrees. Not changed. |
| AOI221X1<br>sheet 5<br>(found: AOI22X1) | MP1 | P | A | n1 - n2 | LAYOUT | 0.6 | 8 | 1 | 22.5 | 2 | 6.75 | 0.6 | VDD - n2 | RESIZE | Was 6.75 in AOI22X1. Redrawn at 7.8. |
|   | MP2 | P | B | n1 - n2 | LAYOUT | 0.6 | 16 | 1 | 22.5 | 2 | 6.75 | 0.6 | VDD - n2 | RESIZE | As MP1. |
|   | MP3 | P | C | n2 - Y | LAYOUT | 0.6 | 24 | 1 | 22.5 | 2 | 6.75 | 0.6 | n2 - Y | RESIZE | As MP1. |
|   | MP4 | P | D | n2 - Y | LAYOUT | 0.6 | 32 | 1 | 22.5 | 2 | 6.75 | 0.6 | n2 - Y | RESIZE | As MP1. |
|   | MP5 | P | E | VDD - n1 | LAYOUT | 0.6 | - | - | - | - | - | - | - | NEW | Not in AOI22X1. Added, 3 fingers, next to VDD. |
|   | MN1 | N | A | Y - m1 | 3.6 | 0.6 | 8 | 1 | 12 | 2 | 3.6 | 0.6 | Y - m1 | OK | Agrees. Kept. |
|   | MN2 | N | B | m1 - GND | 3.6 | 0.6 | 16 | 1 | 12 | 2 | 3.6 | 0.6 | m1 - GND | OK | Agrees. Kept. |
|   | MN3 | N | C | m2 - GND | 3.6 | 0.6 | 24 | 1 | 12 | 2 | 3.6 | 0.6 | m2 - GND | OK | Agrees. Kept. |
|   | MN4 | N | D | Y - m2 | 3.6 | 0.6 | 32 | 1 | 12 | 2 | 3.6 | 0.6 | Y - m2 | OK | Agrees. Kept. |
|   | MN5 | N | E | Y - GND | LAYOUT | 0.6 | - | - | - | - | - | - | - | NEW | Not in AOI22X1. Added, shares an existing Y drain. |
| LATQX1<br>sheet 6 | MP1 | P | CK | VDD - CKB | 3.6 | 0.6 | 8 | 1 | 12 | 2 | 3.6 | 0.6 | VDD - CKB | OK | Agrees. Not changed. |
|   | MP2 | P | CKB | D - X | 3.6 | 0.6 | 32 | 1 | 12 | 2 | 3.6 | 0.6 | D - X | OK | Agrees. Not changed. |
|   | MP3 | P | X | VDD - QB | 6.6 | 0.6 | 48 | 1 | 22 | 2 | 6.6 | 0.6 | VDD - QB | OK | Agrees. Not changed. |
|   | MP4 | P | QB | VDD - Q | 6.6 | 0.6 | 56 | 1 | 22 | 2 | 6.6 | 0.6 | VDD - Q | OK | Agrees. Not changed. |
|   | MP5 | P | QB | VDD - X | 1.5 | 2.4 | 76 | 1 | 5 | 2 | 1.5 | 0.6 | VDD - X | DIFFERS | Keeper L is 0.6, sheet calls for 2.4. Gate widened from 2 to 8 lambda, right-hand contact and VDD metal moved 6 lambda right. |
|   | MN1 | N | CK | CKB - GND | 1.8 | 0.6 | 8 | 1 | 6 | 2 | 1.8 | 0.6 | CKB - GND | OK | Agrees. Not changed. |
|   | MN2 | N | CK | D - X | 2.4 | 0.6 | 32 | 1 | 8 | 2 | 2.4 | 0.6 | D - X | OK | Agrees. Not changed. |
|   | MN3 | N | X | QB - GND | 3 | 0.6 | 48 | 1 | 10 | 2 | 3 | 0.6 | QB - GND | OK | Agrees. Not changed. |
|   | MN4 | N | QB | Q - GND | 3 | 0.6 | 56 | 1 | 10 | 2 | 3 | 0.6 | Q - GND | OK | Agrees. Not changed. |
|   | MN5 | N | QB | X - GND | 1.5 | 2.4 | 76 | 1 | 5 | 2 | 1.5 | 0.6 | X - GND | DIFFERS | Keeper L is 0.6, sheet calls for 2.4. Gate widened from 2 to 8 lambda, right-hand contact and GND metal moved 6 lambda right. |
| AOI221X1L<br>sheet 5<br>(2 places) | MP1 | P | A | n1 - n2 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MP2 | P | B | n1 - n2 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MP3 | P | C | n2 - Y | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MP4 | P | D | n2 - Y | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MP5 | P | E | VDD - n1 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MN1 | N | A | Y - m1 | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MN2 | N | B | m1 - GND | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MN3 | N | C | m2 - GND | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MN4 | N | D | Y - m2 | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
|   | MN5 | N | E | Y - GND | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E side on the left. |
| AOI221X1S<br>sheet 5<br>(1 place) | MP1 | P | A | n1 - n2 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MP2 | P | B | n1 - n2 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MP3 | P | C | n2 - Y | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MP4 | P | D | n2 - Y | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MP5 | P | E | VDD - n1 | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1, E fingers split left and right. |
|   | MN1 | N | A | Y - m1 | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MN2 | N | B | m1 - GND | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MN3 | N | C | m2 - GND | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MN4 | N | D | Y - m2 | 3.6 | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
|   | MN5 | N | E | Y - GND | LAYOUT | 0.6 | - | - | - | - | - | - | - | - | Same device as AOI221X1. |
| MN1, MN2 and the like are drawing numbers only. Layout devices were matched by gate net and connections. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| n1, n2, m1 and m2 are series nodes with no name on the sheets. In AOI221X1, n1 is the node between MP5 and the A/B pair and n2 the node between the A/B and C/D pairs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For the three AOI cells the source / drain column gives the P order chosen by layout (VDD, E, A or B, C or D, Y), which sheet 5 note c allows. As found, A and B of AOI22X1 sat directly on VDD. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RESIZE and NEW mark the ECN-2231 change, not drawing errors. The AOI22X1 P width of 6.75 is the baseline for the drive limit on the Sizing sheet. The sheets in hand carry no Rev C size for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sizing**

| AOI221X1 sizing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Method: BI-CR2-PDK-014 section 4, switch resistance only. Yellow cells are inputs; everything else is a formula. Sizes in microns unless marked. |   |   |   |   |   |   |   |   |
| 1. Process data (PDK-014 sections 1 and 4) and geometry limits |   |   |   |   |   |   |   |   |
| Item | N | P | Unit | Where from |   |   |   |   |
| Switch resistance per square | 11.5 | 27 | kilohm | Section 4 |   |   |   |   |
| Width loss per active edge | 0.15 | 0.15 | micron | Section 4; two edges per finger, so each finger loses 0.30 |   |   |   |   |
| Length loss per gate edge | 0.05 | 0.05 | micron | Section 4; two edges per gate |   |   |   |   |
| Gate capacitance | 2.5 | 2.5 | fF/sq. micron | Section 4 |   |   |   |   |
| Lambda | 0.3 |   | micron | Section 1 |   |   |   |   |
| Drawing grid | 0.15 |   | micron | Section 1, half a lambda |   |   |   |   |
| Gate length, drawn | 0.6 |   | micron | ECN-2231 item 2 |   |   |   |   |
| Lowest P active edge | 30.5 |   | lambda | NWELL bottom 24.5 + 6 (NW.3) |   |   |   |   |
| Highest P active edge | 57.5 |   | lambda | Well tie edge 61.5 - 4 (AC.3) |   |   |   |   |
| Tallest P finger | 8.1 |   | micron | 27 lambda. One finger cannot be wider than this |   |   |   |   |
| Electrical gate length | 0.5 | 0.5 | micron | Drawn less both gate edges |   |   |   |   |
| 2. What AOI22X1 gives now (measured from the Rev C DXF) |   |   |   |   |   |   |   |   |
| Path | Active, lambda | W drawn | W electrical | R per device, kilohm | In series | R path, kilohm | Worst path |   |
| Y to VDD (P) | 22.5 | 6.75 | 6.45 | 2.093 | 2 | 4.186 | one of A, B then one of C, D |   |
| Y to GND (N) | 12 | 3.6 | 3.3 | 1.7424 | 2 | 3.4848 | A with B, or C with D |   |
| Column G is the limit for the new cell (ECN-2231 item 1). |   |   |   |   |   |   |   |   |
| 3. Y to VDD: three P devices in series. Choosing the E device and A to D |   |   |   |   |   |   |   |   |
| E is static and A to D switch every row. Making E as wide as fits leaves the least width, and so the least gate load, on A to D. Each row below sets E to n full-height fingers and solves for A to D. |   |   |   |   |   |   |   |   |
| E fingers at full height | E W drawn | E W electrical | R of E, kilohm | Left for each of A to D, kilohm | A to D exact minimum W | A to D on grid, W | A to D, lambda | Result |
| 1 | 8.1 | 7.8 | 1.7308 | 1.2276 | 11.2967 | 11.4 | 38 | Too tall for one finger |
| 2 | 16.2 | 15.6 | 0.8654 | 1.6603 | 8.4309 | 8.55 | 28.5 | Too tall for one finger |
| 3 | 24.3 | 23.4 | 0.5769 | 1.8046 | 7.781 | 7.8 | 26 | Fits the 3 tracks of filler |
| 4 | 32.4 | 31.2 | 0.4327 | 1.8767 | 7.4936 | 7.5 | 25 | Works, needs 1 more track(s) |
| 5 | 40.5 | 39 | 0.3462 | 1.9199 | 7.3314 | 7.35 | 24.5 | Works, needs 2 more track(s) |
| All five P equal, one finger each | 10.05 | 9.75 | 1.3846 | - | - | 10.05 | 33.5 | Too tall for one finger |
| All five P equal, two fingers each | 10.5 | 9.9 | 1.3636 | - | - | 10.5 | 35 | Ten P gates instead of seven, and more load on A to D than the choice made |
| Best possible with two E fingers (A to D at full height) | 16.2 | 15.6 | 0.8654 | 1.7308 | - | 8.1 | 27 | Path 4.327 kilohm, 3.4% over the limit |
| 4. Sizes drawn, and the check against the limit |   |   |   |   |   |   |   |   |
| Device | Fingers | Lambda per finger | W drawn | W electrical | R, kilohm | Sheet 5 entry |   |   |
| MP1, MP2, MP3, MP4 (A to D) | 1 | 26 | 7.8 | 7.5 | 1.8 | 7.80/0.6 |   |   |
| MP5 (E) | 3 | 27 | 24.3 | 23.4 | 0.5769 | 24.30/0.6 |   |   |
| MN1, MN2, MN3, MN4 | 1 | 12 | 3.6 | 3.3 | 1.7424 | 3.60/0.6 |   |   |
| MN5 (E) | 1 | 6.5 | 1.95 | 1.65 | 3.4848 | 1.95/0.6 |   |   |
| Path | R new, kilohm | Limit, kilohm | New / limit | Check |   |   |   |   |
| Y to VDD: MP5 + one of A, B + one of C, D | 4.1769 | 4.186 | 0.9978 | OK |   |   |   |   |
| Y to GND: A with B, or C with D | 3.4848 | 3.4848 | 1 | OK |   |   |   |   |
| Y to GND: MN5 alone (E high) | 3.4848 | 3.4848 | 1 | OK |   |   |   |   |
| MN5 exact minimum W | 1.95 | micron | 6.5 | lambda. Drawn at the minimum because its drain loads Y |   |   |   |   |
| MP5 exact minimum W, 3 fingers | 23.9357 | micron | 26.5952 | lambda per finger, so 26.5 would miss and 27 is needed |   |   |   |   |
| 5. What it costs |   |   |   |   |   |   |   |   |
| Item | AOI22X1 now | AOI221X1 | Change | Change, % | Unit | Note |   |   |
| Gate load on each of A, B, C, D | 15.525 | 17.1 | 1.575 | 0.1014 | fF | Switches every row |   |   |
| Gate load on E | none | 39.375 | 39.375 | - | fF | Static, loaded before a run |   |   |
| Y diffusion, P side | 12.15 | 14.04 | 1.89 | 0.1556 | sq. micron | Shared C/D drain, 6 lambda between gates |   |   |
| Y diffusion, N side | 11.88 | 13.05 | 1.17 | 0.0985 | sq. micron | MN5 shares an existing Y drain, adding a strip 2 lambda wide |   |   |
| 6. LATQX1 keeper, before and after the correction |   |   |   |   |   |   |   |   |
| Device | W drawn | L in Rev C layout | L on sheet 6 | R in Rev C, kilohm | R corrected, kilohm | Ratio |   |   |
| MP5 | 1.5 | 0.6 | 2.4 | 11.25 | 51.75 | 4.6 |   |   |
| MN5 | 1.5 | 0.6 | 2.4 | 4.7917 | 22.0417 | 4.6 |   |   |
| Keeper gate load on QB |   | 4.5 | 18 | fF | 13.5 | fF added |   |   |

**Sheet: E pins**

| AOI221 placements and E pin tracks |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per channel. Positions are in microns from the lower left corner of ROWCTL. The E track is clear of MET2, with 0.9 spacing, over the whole row height in every case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Instance | Cell | Orient | Row | Cell x was | Cell x now | Cell y | E track x | E pin centre y | Keep clear from y | Keep clear to y | Filler removed | Filler added |
| XCH00\_SEL | AOI221X1 | R0 | 0 | 0 | 0 | 0 | 19.2 | 7.35 | 0 | 19.2 | XF0000 FILL1, XF0001 FILL3 | XFN0001 FILL1 |
| XCH01\_SEL | AOI221X1 | R0 | 0 | 84 | 84 | 0 | 103.2 | 7.35 | 0 | 19.2 | XF0003 FILL3 | - |
| XCH02\_SEL | AOI221X1 | MY | 0 | 249.6 | 242.4 | 0 | 244.8 | 7.35 | 0 | 19.2 | XF0008 FILL1, XF0007 FILL3 | XFN0002 FILL1 |
| XCH03\_SEL | AOI221X1 | MY | 0 | 336 | 328.8 | 0 | 331.2 | 7.35 | 0 | 19.2 | XF0011 FILL1, XF0010 FILL3 | XFN0003 FILL1 |
| XCH04\_SEL | AOI221X1 | MX | 1 | 0 | 0 | 19.2 | 19.2 | 31.05 | 19.2 | 38.4 | XF0012 FILL3 | - |
| XCH05\_SEL | AOI221X1 | MX | 1 | 81.6 | 81.6 | 19.2 | 100.8 | 31.05 | 19.2 | 38.4 | XF0014 FILL4 | XFN0004 FILL1 |
| XCH06\_SEL | AOI221X1 | R180 | 1 | 254.4 | 247.2 | 19.2 | 249.6 | 31.05 | 19.2 | 38.4 | XF0020 FILL1, XF0019 FILL2 | - |
| XCH07\_SEL | AOI221X1 | R180 | 1 | 336 | 328.8 | 19.2 | 331.2 | 31.05 | 19.2 | 38.4 | XF0022 FILL3 | - |
| XCH08\_SEL | AOI221X1 | R0 | 2 | 0 | 0 | 38.4 | 19.2 | 45.75 | 38.4 | 57.6 | XF0023 FILL2, XF0024 FILL1 | - |
| XCH09\_SEL | AOI221X1 | R0 | 2 | 81.6 | 81.6 | 38.4 | 100.8 | 45.75 | 38.4 | 57.6 | XF0026 FILL3 | - |
| XCH10\_SEL | AOI221X1 | MY | 2 | 254.4 | 247.2 | 38.4 | 249.6 | 45.75 | 38.4 | 57.6 | XF0033 FILL2, XF0032 FILL1 | - |
| XCH11\_SEL | AOI221X1 | MY | 2 | 336 | 328.8 | 38.4 | 331.2 | 45.75 | 38.4 | 57.6 | XF0035 FILL3 | - |
| XCH12\_SEL | AOI221X1 | MX | 3 | 0 | 0 | 57.6 | 19.2 | 69.45 | 57.6 | 76.8 | XF0036 FILL2, XF0037 FILL1 | - |
| XCH13\_SEL | AOI221X1 | MX | 3 | 81.6 | 81.6 | 57.6 | 100.8 | 69.45 | 57.6 | 76.8 | XF0039 FILL4 | XFN0005 FILL1 |
| XCH14\_SEL | AOI221X1 | R180 | 3 | 254.4 | 247.2 | 57.6 | 249.6 | 69.45 | 57.6 | 76.8 | XF0045 FILL1, XF0044 FILL2 | - |
| XCH15\_SEL | AOI221X1 | R180 | 3 | 336 | 328.8 | 57.6 | 331.2 | 69.45 | 57.6 | 76.8 | XF0047 FILL3 | - |
| XCH16\_SEL | AOI221X1 | R0 | 4 | 0 | 0 | 76.8 | 19.2 | 84.15 | 76.8 | 96 | XF0048 FILL4 | XFN0006 FILL1 |
| XCH17\_SEL | AOI221X1 | R0 | 4 | 86.4 | 86.4 | 76.8 | 105.6 | 84.15 | 76.8 | 96 | XF0050 FILL3 | - |
| XCH18\_SEL | AOI221X1 | MY | 4 | 252 | 244.8 | 76.8 | 247.2 | 84.15 | 76.8 | 96 | XF0055 FILL1, XF0054 FILL3 | XFN0007 FILL1 |
| XCH19\_SEL | AOI221X1 | MY | 4 | 336 | 328.8 | 76.8 | 331.2 | 84.15 | 76.8 | 96 | XF0058 FILL2, XF0057 FILL1 | - |
| XCH20\_SEL | AOI221X1 | MX | 5 | 0 | 0 | 96 | 19.2 | 107.85 | 96 | 115.2 | XF0059 FILL3 | - |
| XCH21\_SEL | AOI221X1L | MX | 5 | 91.2 | 81.6 | 96 | 88.8 | 107.85 | 96 | 115.2 | XF0061 FILL4 | - |
| XCH22\_SEL | AOI221X1 | R180 | 5 | 254.4 | 247.2 | 96 | 249.6 | 107.85 | 96 | 115.2 | XF0067 FILL1, XF0066 FILL3 | XFN0008 FILL1 |
| XCH23\_SEL | AOI221X1 | R180 | 5 | 336 | 328.8 | 96 | 331.2 | 107.85 | 96 | 115.2 | XF0070 FILL1, XF0069 FILL2 | - |
| XCH24\_SEL | AOI221X1 | R0 | 6 | 0 | 0 | 115.2 | 19.2 | 122.55 | 115.2 | 134.4 | XF0071 FILL2, XF0072 FILL2 | XFN0009 FILL1 |
| XCH25\_SEL | AOI221X1 | R0 | 6 | 86.4 | 86.4 | 115.2 | 105.6 | 122.55 | 115.2 | 134.4 | XF0074 FILL2, XF0075 FILL1 | - |
| XCH26\_SEL | AOI221X1 | MY | 6 | 252 | 244.8 | 115.2 | 247.2 | 122.55 | 115.2 | 134.4 | XF0081 FILL1, XF0080 FILL2 | - |
| XCH27\_SEL | AOI221X1 | MY | 6 | 336 | 328.8 | 115.2 | 331.2 | 122.55 | 115.2 | 134.4 | XF0083 FILL3 | - |
| XCH28\_SEL | AOI221X1 | MX | 7 | 0 | 0 | 134.4 | 19.2 | 146.25 | 134.4 | 153.6 | XF0084 FILL4 | XFN0010 FILL1 |
| XCH29\_SEL | AOI221X1 | MX | 7 | 84 | 84 | 134.4 | 103.2 | 146.25 | 134.4 | 153.6 | XF0086 FILL1, XF0087 FILL2 | - |
| XCH30\_SEL | AOI221X1 | R180 | 7 | 254.4 | 247.2 | 134.4 | 249.6 | 146.25 | 134.4 | 153.6 | XF0093 FILL3 | - |
| XCH31\_SEL | AOI221X1 | R180 | 7 | 336 | 328.8 | 134.4 | 331.2 | 146.25 | 134.4 | 153.6 | XF0095 FILL3 | - |
| XCH32\_SEL | AOI221X1 | R0 | 8 | 0 | 0 | 153.6 | 19.2 | 160.95 | 153.6 | 172.8 | XF0096 FILL3 | - |
| XCH33\_SEL | AOI221X1 | R0 | 8 | 81.6 | 81.6 | 153.6 | 100.8 | 160.95 | 153.6 | 172.8 | XF0098 FILL1, XF0099 FILL2 | - |
| XCH34\_SEL | AOI221X1 | MY | 8 | 249.6 | 242.4 | 153.6 | 244.8 | 160.95 | 153.6 | 172.8 | XF0105 FILL1, XF0104 FILL3 | XFN0011 FILL1 |
| XCH35\_SEL | AOI221X1 | MY | 8 | 336 | 328.8 | 153.6 | 331.2 | 160.95 | 153.6 | 172.8 | XF0107 FILL4 | XFN0012 FILL1 |
| XCH36\_SEL | AOI221X1 | MX | 9 | 0 | 0 | 172.8 | 19.2 | 184.65 | 172.8 | 192 | XF0108 FILL1, XF0109 FILL3 | XFN0013 FILL1 |
| XCH37\_SEL | AOI221X1S | MX | 9 | 86.4 | 81.6 | 172.8 | 84 | 184.65 | 172.8 | 192 | XF0110 FILL2, XF0111 FILL2 | - |
| XCH38\_SEL | AOI221X1 | R180 | 9 | 249.6 | 242.4 | 172.8 | 244.8 | 184.65 | 172.8 | 192 | XF0117 FILL2, XF0116 FILL1 | - |
| XCH39\_SEL | AOI221X1 | R180 | 9 | 336 | 328.8 | 172.8 | 331.2 | 184.65 | 172.8 | 192 | XF0119 FILL4 | XFN0014 FILL1 |
| XCH40\_SEL | AOI221X1 | R0 | 10 | 0 | 0 | 192 | 19.2 | 199.35 | 192 | 211.2 | XF0120 FILL3 | - |
| XCH41\_SEL | AOI221X1 | R0 | 10 | 81.6 | 81.6 | 192 | 100.8 | 199.35 | 192 | 211.2 | XF0122 FILL2, XF0123 FILL2 | XFN0015 FILL1 |
| XCH42\_SEL | AOI221X1L | MY | 10 | 242.4 | 242.4 | 192 | 259.2 | 199.35 | 192 | 211.2 | XF0128 FILL4 | - |
| XCH43\_SEL | AOI221X1 | MY | 10 | 336 | 328.8 | 192 | 331.2 | 199.35 | 192 | 211.2 | XF0130 FILL4 | XFN0016 FILL1 |
| XCH44\_SEL | AOI221X1 | MX | 11 | 0 | 0 | 211.2 | 19.2 | 223.05 | 211.2 | 230.4 | XF0131 FILL2, XF0132 FILL1 | - |
| XCH45\_SEL | AOI221X1 | MX | 11 | 81.6 | 81.6 | 211.2 | 100.8 | 223.05 | 211.2 | 230.4 | XF0134 FILL2, XF0135 FILL1 | - |
| XCH46\_SEL | AOI221X1 | R180 | 11 | 252 | 244.8 | 211.2 | 247.2 | 223.05 | 211.2 | 230.4 | XF0140 FILL3 | - |
| XCH47\_SEL | AOI221X1 | R180 | 11 | 336 | 328.8 | 211.2 | 331.2 | 223.05 | 211.2 | 230.4 | XF0142 FILL4 | XFN0017 FILL1 |
| XCH48\_SEL | AOI221X1 | R0 | 12 | 0 | 0 | 230.4 | 19.2 | 237.75 | 230.4 | 249.6 | XF0143 FILL3 | - |
| XCH49\_SEL | AOI221X1 | R0 | 12 | 81.6 | 81.6 | 230.4 | 100.8 | 237.75 | 230.4 | 249.6 | XF0145 FILL1, XF0146 FILL3 | XFN0018 FILL1 |
| XCH50\_SEL | AOI221X1 | MY | 12 | 252 | 244.8 | 230.4 | 247.2 | 237.75 | 230.4 | 249.6 | XF0152 FILL1, XF0151 FILL3 | XFN0019 FILL1 |
| XCH51\_SEL | AOI221X1 | MY | 12 | 336 | 328.8 | 230.4 | 331.2 | 237.75 | 230.4 | 249.6 | XF0155 FILL2, XF0154 FILL2 | XFN0020 FILL1 |
| XCH52\_SEL | AOI221X1 | MX | 13 | 0 | 0 | 249.6 | 19.2 | 261.45 | 249.6 | 268.8 | XF0156 FILL3 | - |
| XCH53\_SEL | AOI221X1 | MX | 13 | 84 | 84 | 249.6 | 103.2 | 261.45 | 249.6 | 268.8 | XF0158 FILL3 | - |
| XCH54\_SEL | AOI221X1 | R180 | 13 | 252 | 244.8 | 249.6 | 247.2 | 261.45 | 249.6 | 268.8 | XF0163 FILL4 | XFN0021 FILL1 |
| XCH55\_SEL | AOI221X1 | R180 | 13 | 336 | 328.8 | 249.6 | 331.2 | 261.45 | 249.6 | 268.8 | XF0166 FILL2, XF0165 FILL2 | XFN0022 FILL1 |
| XCH56\_SEL | AOI221X1 | R0 | 14 | 0 | 0 | 268.8 | 19.2 | 276.15 | 268.8 | 288 | XF0167 FILL3 | - |

… (7 more rows in the original file)

**Sheet: Checks**

| What was checked on the delivered files |   |   |
|---|---|---|
| These are scripted checks of the DXF and CSV against PDK-014 issue 7. They do not replace the sign-off DRC and LVS run before freeze. |   |   |
| Check | Scope | Result |
| All PDK-014 section 3 rules except V1 and M2, half-lambda grid, rectangles only | Every block in crane2\_stdlib\_revD.dxf | No violations |
| Same rules over the assembled block, all 16 rows, flips applied | 439 placed cells, new library and new placement | No violations |
| Same rules, same script, on the Rev C files | Rev C library and the assembled Rev C block | No violations, so the Rev C faults were all schematic mismatches, not rule errors |
| Netlist traced from the geometry against the Rev D sheet: gates, nets, W, L, series order | INVX4, NAND2X1, NOR2X1, LATQX1, AOI221X1, AOI221X1L, AOI221X1S | All agree |
| Pin positions in the block | All 1024 pins that existed in Rev C | None moved; each still sits under its MET2 wire |
| E track clear over the full row height, M2.2 spacing to every wire and wire end | 64 placements | Clear at all 64 |
| Rows filled edge to edge, width unchanged | 16 rows, 350.40 micron each | No gaps or overlaps |
| Everything that is not filler or AOI | 256 cells: same name, position and orientation | Unchanged |
| INVX4 and FILL1 to FILL4 | Geometry against Rev C | Identical |
| MET2 and VIA1 inside cells | All blocks | None, per 5.3 |
| Cell frames (lambda, from the left edge of each block) |   |   |
| Cell | Width and pins | Where used |
| AOI221X1 | Width 72. A 8, B 16, C 24, D 32, Y 40, E 64 | 61 places. Grows 3 tracks on the Y side. |
| AOI221X1L | Width 80. E 24, A 40, B 48, C 56, D 64, Y 72 | XCH21\_SEL and XCH42\_SEL. No filler on the Y side, so it grows 4 tracks on the A side. |
| AOI221X1S | Width 80. E 8, A 24, B 32, C 40, D 48, Y 56 | XCH37\_SEL. Two tracks of filler on each side, so it grows 2 tracks each way. |
| AOI221X1S has a single contact at two P columns (node n2 beside D, and VDD between its right-hand E gates). AOI22X1 also has single contacts, at VDD and at Y. Section 4 leaves contacts out of sizing. |   |   |

## crane2\_stdlib\_revD.dxf

[Open the file](output/crane2_stdlib_revD.dxf) · CAD drawing (DXF), 128 KB

```
Drawing with 23 objects on the layers 0, Defpoints, NWELL, ACTIVE, POLY, NSEL, PSEL, CONT, MET1, MET2, VIA1, PRBND, PINTXT, NOTES
Text in the drawing:
INVX4
NAND2X1
NOR2X1
AOI221X1
AOI221X1L
AOI221X1S
LATQX1
FILL1
FILL2
FILL3
FILL4
CRANE-2 ROWCTL CELL LIBRARY  REV D
```

## ECN-2231\_layout\_note.pdf

[Open the file](output/ECN-2231_layout_note.pdf) · PDF, 94 KB

```
CRANE-2 ROWCTL cells at Rev D (ECN-2231)
To: Jennifer Chavez, Dmitri Butler    Cc: Astrid Carter, Mary Olson    Re: BI-CR2-LIB-210 Rev D (freeze 20 November)
The AOI221 is drawn, meets the drive limit and fits all 64 channels, with no existing pin or non-filler cell moved. It takes three layouts
of one circuit, because three channels have no room where the other 61 do. Three of the four cells that were not meant to change did
not match their sheets; all three are corrected.
What was found and changed
Cell
Rev C layout against the Rev D sheet
Change
INVX4
Agrees
None
NAND2X1
N stack upside down: A at GND and B at Y. Sheet 3 has A at Y, B at GND
N stack ends swapped
NOR2X1
MP1 and MP2 are 6.6 wide. Sheet 4 says 7.2
P active widened to 7.2
LATQX1
Keeper MP5 and MN5 are 0.6 long. Sheet 6 says 2.4
Gates lengthened to 2.4
AOI22X1
Replaced. P widths are 6.75, which sets the drive limit
AOI221X1, below
How the AOI221 was sized
From Y to VDD the limit is 4.186 kilohm, and the new cell is 4.177. From Y to GND the limit is 3.485 kilohm; the A/B, C/D and E paths
each give 3.485. Drawn sizes for sheet 5: MP1 to MP4 7.8/0.6, MP5 24.3/0.6 (three 8.1 fingers), MN5 1.95/0.6. MN1 to MN4 stay at
3.6/0.6.
E is set once per run, so its gate load costs no row time. MP5 is therefore as wide as three tracks allow, which keeps A to D down to
7.8; five equal P devices would need about 10 each. MP5 sits next to VDD, so the node below it stays charged and adds nothing to
the switching. MN5 is the minimum width and shares a drain Y already had.
Green active, red poly, blue metal 1, black contacts. VDD at the top. Dashed line is the cell outline.
Why there are three layouts
AOI221X1 takes three filler tracks on its Y side. The first track clear of metal 2 at all of those sites is 16.8 micron from pin A, so E is
there. XCH21 and XCH42 have no filler on that side, so AOI221X1L grows four tracks the other way. XCH37 has two tracks on each
side. Two tracks hold only two E fingers, which misses the drive limit by 3.4% even at full height, so AOI221X1S splits E across both
sides. In L and S, pin E is 4.8 micron from pin A on the side away from Y.
To decide
1. Jennifer: is the extra load acceptable? Resistance is held, but the gate load on each of A to D rises 1.6 fF to 17.1 fF (10%), and Y
has about 13% more diffusion area. Please rerun the row time.
2. Jennifer: was the latch timing taken from the sheet or from the Rev C layout? The corrected keeper is 4.6 times weaker, as drawn
on sheet 6, and puts 13.5 fF more on QB. If it came from the layout, it needs a rerun too.
3. Jennifer: are three layouts acceptable in place of the one preferred in ECN item 5? If so, please enter the sizes above on sheet 5.
4. Dmitri: can you wire E on the other side of pin A at XCH21, XCH37 and XCH42? The E track for every channel is on the "E pins"
sheet of the workbook. All 64 are clear for the full row height. New filler is XFN0001 to XFN0024, and the CSV keeps your
columns.
The cells and the assembled block pass a scripted check of the PDK-014 rules and the netlists. The sign-off DRC and LVS still have to be run.
```

## rowctl\_placement\_revD.csv

[Open the file](output/rowctl_placement_revD.csv) · CSV table, 16 KB

| # block ROWCTL  chip CRANE-2  placement for ECN-2231 (AOI221X1) | BI-CR2-LIB-210 Rev D  from dump 2026-11-10 16:42 |   |   |   |   |
|---|---|---|---|---|---|
| # x\_um | y\_um = lower left corner of placed PRBND   orient: R0 | MX = flipped top to bottom | MY = flipped left to right | R180 = both |   |
| inst | cell | x\_um | y\_um | orient | row |
| XCH00\_SEL | AOI221X1 | 0.00 | 0.00 | R0 | 0 |
| XFN0001 | FILL1 | 21.60 | 0.00 | R0 | 0 |
| XCH00\_GATE | NAND2X1 | 24.00 | 0.00 | R0 | 0 |
| XCH00\_INH | NOR2X1 | 33.60 | 0.00 | R0 | 0 |
| XCH00\_LAT | LATQX1 | 43.20 | 0.00 | R0 | 0 |
| XCH00\_DRV | INVX4 | 72.00 | 0.00 | R0 | 0 |
| XF0002 | FILL1 | 81.60 | 0.00 | R0 | 0 |
| XCH01\_SEL | AOI221X1 | 84.00 | 0.00 | R0 | 0 |
| XCH01\_GATE | NAND2X1 | 105.60 | 0.00 | R0 | 0 |
| XCH01\_INH | NOR2X1 | 115.20 | 0.00 | R0 | 0 |
| XCH01\_LAT | LATQX1 | 124.80 | 0.00 | R0 | 0 |
| XCH01\_DRV | INVX4 | 153.60 | 0.00 | R0 | 0 |
| XF0004 | FILL2 | 163.20 | 0.00 | R0 | 0 |
| XF0005 | FILL4 | 168.00 | 0.00 | R0 | 0 |
| XF0006 | FILL2 | 177.60 | 0.00 | MY | 0 |
| XCH02\_DRV | INVX4 | 182.40 | 0.00 | MY | 0 |
| XCH02\_LAT | LATQX1 | 192.00 | 0.00 | MY | 0 |
| XCH02\_INH | NOR2X1 | 220.80 | 0.00 | MY | 0 |
| XCH02\_GATE | NAND2X1 | 230.40 | 0.00 | MY | 0 |
| XFN0002 | FILL1 | 240.00 | 0.00 | MY | 0 |
| XCH02\_SEL | AOI221X1 | 242.40 | 0.00 | MY | 0 |
| XF0009 | FILL2 | 264.00 | 0.00 | MY | 0 |
| XCH03\_DRV | INVX4 | 268.80 | 0.00 | MY | 0 |
| XCH03\_LAT | LATQX1 | 278.40 | 0.00 | MY | 0 |
| XCH03\_INH | NOR2X1 | 307.20 | 0.00 | MY | 0 |
| XCH03\_GATE | NAND2X1 | 316.80 | 0.00 | MY | 0 |
| XFN0003 | FILL1 | 326.40 | 0.00 | MY | 0 |
| XCH03\_SEL | AOI221X1 | 328.80 | 0.00 | MY | 0 |
| XCH04\_SEL | AOI221X1 | 0.00 | 19.20 | MX | 1 |
| XCH04\_GATE | NAND2X1 | 21.60 | 19.20 | MX | 1 |
| XCH04\_INH | NOR2X1 | 31.20 | 19.20 | MX | 1 |
| XCH04\_LAT | LATQX1 | 40.80 | 19.20 | MX | 1 |
| XCH04\_DRV | INVX4 | 69.60 | 19.20 | MX | 1 |
| XF0013 | FILL1 | 79.20 | 19.20 | MX | 1 |
| XCH05\_SEL | AOI221X1 | 81.60 | 19.20 | MX | 1 |
| XFN0004 | FILL1 | 103.20 | 19.20 | MX | 1 |
| XCH05\_GATE | NAND2X1 | 105.60 | 19.20 | MX | 1 |
| XCH05\_INH | NOR2X1 | 115.20 | 19.20 | MX | 1 |
| XCH05\_LAT | LATQX1 | 124.80 | 19.20 | MX | 1 |
| XCH05\_DRV | INVX4 | 153.60 | 19.20 | MX | 1 |
| XF0015 | FILL1 | 163.20 | 19.20 | MX | 1 |
| XF0016 | FILL4 | 165.60 | 19.20 | MX | 1 |
| XF0017 | FILL4 | 175.20 | 19.20 | MX | 1 |
| XF0018 | FILL2 | 184.80 | 19.20 | R180 | 1 |
| XCH06\_DRV | INVX4 | 189.60 | 19.20 | R180 | 1 |
| XCH06\_LAT | LATQX1 | 199.20 | 19.20 | R180 | 1 |
| XCH06\_INH | NOR2X1 | 228.00 | 19.20 | R180 | 1 |
| XCH06\_GATE | NAND2X1 | 237.60 | 19.20 | R180 | 1 |
| XCH06\_SEL | AOI221X1 | 247.20 | 19.20 | R180 | 1 |
| XF0021 | FILL1 | 268.80 | 19.20 | R180 | 1 |
| XCH07\_DRV | INVX4 | 271.20 | 19.20 | R180 | 1 |
| XCH07\_LAT | LATQX1 | 280.80 | 19.20 | R180 | 1 |
| XCH07\_INH | NOR2X1 | 309.60 | 19.20 | R180 | 1 |
| XCH07\_GATE | NAND2X1 | 319.20 | 19.20 | R180 | 1 |
| XCH07\_SEL | AOI221X1 | 328.80 | 19.20 | R180 | 1 |
| XCH08\_SEL | AOI221X1 | 0.00 | 38.40 | R0 | 2 |
| XCH08\_GATE | NAND2X1 | 21.60 | 38.40 | R0 | 2 |

… (382 more rows in the original file)
