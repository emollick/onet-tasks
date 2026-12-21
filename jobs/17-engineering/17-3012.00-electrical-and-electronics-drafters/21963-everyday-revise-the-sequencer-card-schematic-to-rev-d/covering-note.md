Alan,

E-4417 Rev D is ready for your check: DXF at full D size, 11x17 PDF, and the parts list. Checked is blank.

**CAD errors found against the Rev C print, all corrected:**
1. U1A was drawn as an AND gate. It is a NAND.
2. U3 Q2 and Q3 pin numbers were swapped. Q2 is pin 4 and Q3 is pin 7.
3. U3 reset was wired from Q5. The print has Q6, and Rev D uses Q8.
4. U2A TRG1 (pin 6) was not connected. It ties to THR1 (pin 2).
5. R8 read 9.09K. The print has 90.9K.
6. CR5 was drawn backwards.

These are in the Rev D revision entry. The block ran out of height, so the entry continues in a column to its left.

**New values**

| Part | Calculated | Used | Result |
|---|---|---|---|
| R1, R3, R18 | 43.33K | 43.2K | 4.51 V at 24.0 V in, 4.96 V at 26.4 V in |
| R5 | 365.5K | 365K | 14.98 s step, 119.9 s cycle |
| R8 | 136.4K | 137K | 150.7 ms pulse |
| R9 | 933 | 931 | 3.01 mA |
| R10–R17 | 1.740K | 1.74K | 1.67 mA base drive |

- **MAN CLEAN:** it uses U1C, the spare gate in U1. The new parts are R18, R19 and C15.
- **Rows 7 and 8:** they use the two spare gates in U5. The new parts are R16, R17, Q7, Q8, CR8 and CR9.
- **Pin check:** I traced every connection in the finished file and checked the pins against your data sheet. Gates B and C on U1, U4 and U5 have different pins in 74HC, so the new ICs will not work in a Rev C card even though they fit the sockets.

**Please look at these before you sign:**
- **Input dividers:** 43.2K is the nearest E96 value and meets the 5.0 V limit at nominal. With both resistors at the edge of 1%, 26.4 V in gives 5.04 V. If 5.0 V has to hold with tolerance, use 44.2K, which gives 4.95 V worst case and 4.43 V at 24 V.
- **C3 leakage:** on 5 V with the larger R5, C3's charging current near the trip point drops from about 15 µA to about 4 µA. Leakage in the tantalum could then stretch the step time. Time the first card on the bench before the March outage.

**What I assumed:**
- The drawing and parts list are dated 01-13-26. Change that if you want the issue date.
- The two new resistor values are items 27 and 28 at the end of the parts list, so existing item numbers don't move.
- I left Stores No. blank for the Rev D bare board too, since it won't interchange with Rev C.

Files are in output/:
- E-4417_revD.dxf
- E-4417_revD.pdf
- E-4417_parts_list_revD.xlsx
