# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 90-4420\_W2\_harness\_data\_sheet.xlsx

[Open the file](output/90-4420_W2_harness_data_sheet.xlsx) · Excel workbook, 83 KB

**Sheet: Cover**

| Fulton Interconnect Co., Chicago, Illinois |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Harness data sheet 90-4420, rear harness W2 |   |   |   |   |   |   |   |
|   | Harness number | 90-4420, rear harness W2 |   |   |   |   |   |
|   | Customer | Kankakee Valley Truck Equipment, Inc., Bradley, Illinois |   |   |   |   |   |
|   | Product | KV-9 V-box spreader |   |   |   |   |   |
|   | Schematic | 90-4410 Rev C, 2026-11-19, sheets 1 and 2 |   |   |   |   |   |
|   | Device list | 90-4410-DL Rev C, 2026-11-19 |   |   |   |   |   |
|   | Routing | 90-4415 Rev B, 2026-11-23, sheets 1 to 3 |   |   |   |   |   |
|   | Standard | FI-STD-014 Rev G, effective 2026-06-01 |   |   |   |   |   |
|   | Component library | Release 26.11, issued 2026-11-30 |   |   |   |   |   |
|   | Quantity basis | One harness. Cab harness W1 (by KVT) and rear camera E5 are not included. |   |   |   |   |   |
|   | Status | Issued for customer approval. Form board drawing starts after approval. |   |   |   |   |   |
|   | Prepared by | M. Harrison, Drafting |   |   |   |   |   |
|   | Date | 2026-12-11 |   |   |   |   |   |
|   | Customer approval (name, date) |   |   |   |   |   |   |
|   | Result |   |   |   |   |   |   |
|   | All 14 customer limits are met. |   |   |   |   |   |   |
|   | Circuit | Wires | Size (AWG) | Highest drop (V) | Limit (V) | Margin (V) | What governs the size |
|   | Y1 valve | 101, 102 | 16 | 0.3263 | 0.36 | 0.0337 | Voltage drop |
|   | Y2 valve | 103, 104 | 16 | 0.3208 | 0.36 | 0.0392 | Voltage drop |
|   | M2 vibrator | 201, 202 | 10 | 0.4901 | 0.6 | 0.1099 | Voltage drop |
|   | M1 pump | 203, 204 | 12 | 0.3066 | 0.6 | 0.2934 | Cavity seal range |
|   | Work lights | 301A to C, 302A to C | 14 | 0.6864 | 0.72 | 0.0336 | Voltage drop |
|   | Strobes | 303A to C, 304A to C | 16 | 0.6264 | 0.72 | 0.0936 | Voltage drop |
|   | Sensor supply | 105A to D, 106A to E | 18 | 0.0163 | 0.16 | 0.1437 | Minimum size |
|   | Signal and sync | 107 to 110, 305 | 18 | - | - | - | Fixed at 18 AWG by 4.3 |
|   | Routing limit |   | Calculated (in) | Limit (in) | Margin (in) | Result |   |
|   | Trunk slack, N1 to N4 |   | 10 | 12 | 2 | PASS |   |
|   | Loom OD in grommet, N5 to N6 |   | 0.67 | 0.875 | 0.205 | PASS |   |
|   | Points for KVT |   |   |   |   |   |   |
|   | 1.  Work lights (301, 302). At 14 AWG the drop at E1 has the smallest margin of any circuit. 14 AWG is also the largest wire a size 16 contact accepts, so there is no next size up in the present P3, E1 and E2 connectors. If the trunk is lengthened by more than about 12 in, or lamp load rises more … |   |   |   |   |   |   |
|   | 2.  Grommet location. 90-4415 gives the bore but not the position along N5 to N6. SP1 to SP4 are at N5 and must be staggered clear of the grommet. Please give the position so it can be shown on the form board drawing. |   |   |   |   |   |   |
|   | 3.  Pre-wet pump (203, 204). 14 AWG meets the electrical limits, but its insulation is too small for the size 12 cavity seal. 12 AWG is therefore used. |   |   |   |   |   |   |
|   | Reading the calculations |   |   |   |   |   |   |
|   | All results are live formulas. Blue figures and text are inputs taken from the drawings, device list, standard or library. Black figures are calculated. Shaded cells are the schedule results. |   |   |   |   |   |   |
|   | Clause numbers in brackets refer to FI-STD-014 Rev G. Lengths are in inches unless stated. |   |   |   |   |   |   |
|   | Route lengths use the coordinates and "Routed from" column on 90-4415 sheet 3. Text lists (wires in a segment, "Used on") are typed and do not update by themselves. |   |   |   |   |   |   |
|   | Tank switch S1 has a 0.16 V limit and is worked over wire 110 as well as the ground wires, although signal wires are exempt. This is the stricter reading. |   |   |   |   |   |   |

**Sheet: A Segments**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A. Segment schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lengths in inches. Route = \|dX\| + \|dY\| + \|dZ\| (90-4415 sheet 3, note 1). Segment length = route x 1.03 + service loop, rounded up to 0.5 in (2.2). Bundle = 1.25 x sqrt(sum of OD squared) (5.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seg. no. | From | To | dX | dY | dZ | Route length | Route x 1.03 | Service loop | Length before rounding | SEGMENT LENGTH | Tolerance | Max length | Wires in segment | No. of wires | Sum of OD squared |
| 1 | N1 | P1 | 6 | 4 | 12 | 22 | 22.66 | 3 | 25.66 | 26 | +1.0 / -0 | 27 | 101, 102, 103, 104, 105A, 106A, 107, 108, 109, 110 | 10 | 0.1014 |
| 2 | N1 | P2 | 6 | 0 | 12 | 18 | 18.54 | 4 | 22.54 | 23 | +1.0 / -0 | 24 | 201, 202, 203, 204 | 4 | 0.0931 |
| 3 | N1 | P3 | 6 | 4 | 12 | 22 | 22.66 | 3 | 25.66 | 26 | +1.0 / -0 | 27 | 301A, 302A, 303A, 304A | 4 | 0.0513 |
| 4 | N1 | N2 | 24 | 18 | 0 | 42 | 43.26 | 0 | 43.26 | 43.5 | +1.5 / -0 | 45 | 101, 102, 103, 104, 105A, 106A, 107, 108, 109, 110, 201, 202, 203, 204, 301A, 302A, 303A, 304A | 18 | 0.2458 |
| 5 | N2 | M1 | 0 | 10 | 10 | 20 | 20.6 | 4 | 24.6 | 25 | +1.0 / -0 | 26 | 203, 204 | 2 | 0.0386 |
| 6 | N2 | S1 | 12 | 10 | 8 | 30 | 30.9 | 3 | 33.9 | 34 | +1.0 / -0 | 35 | 106E, 110 | 2 | 0.0188 |
| 7 | N2 | N3 | 54 | 0 | 0 | 54 | 55.62 | 0 | 55.62 | 56 | +1.5 / -0 | 57.5 | 101, 102, 103, 104, 105A, 106A, 106E, 107, 108, 109, 201, 202, 301A, 302A, 303A, 304A | 16 | 0.2071 |
| 8 | N3 | M2 | 0 | 12 | 12 | 24 | 24.72 | 4 | 28.72 | 29 | +1.0 / -0 | 30 | 201, 202 | 2 | 0.0544 |
| 9 | N3 | B3 | 12 | 0 | 26 | 38 | 39.14 | 3 | 42.14 | 42.5 | +1.5 / -0 | 44 | 105D, 106D, 109 | 3 | 0.0282 |
| 10 | N3 | N4 | 66 | 0 | 0 | 66 | 67.98 | 0 | 67.98 | 68 | +1.5 / -0 | 69.5 | 101, 102, 103, 104, 105B, 105C, 106B, 106C, 107, 108, 301A, 302A, 303A, 304A | 14 | 0.1527 |
| 11 | N4 | B1 | 8 | 14 | 8 | 30 | 30.9 | 3 | 33.9 | 34 | +1.0 / -0 | 35 | 105B, 106B, 107 | 3 | 0.0282 |
| 12 | N4 | Y1 | 10 | 6 | 12 | 28 | 28.84 | 3 | 31.84 | 32 | +1.0 / -0 | 33 | 101, 102 | 2 | 0.0225 |
| 13 | N4 | Y2 | 6 | 6 | 12 | 24 | 24.72 | 3 | 27.72 | 28 | +1.0 / -0 | 29 | 103, 104 | 2 | 0.0225 |
| 14 | N4 | N5 | 14 | 0 | 22 | 36 | 37.08 | 0 | 37.08 | 37.5 | +1.5 / -0 | 39 | 105C, 106C, 108, 301A, 302A, 303A, 304A | 7 | 0.0795 |
| 15 | N5 | E2 | 4 | 4 | 20 | 28 | 28.84 | 3 | 31.84 | 32 | +1.0 / -0 | 33 | 301C, 302C | 2 | 0.0288 |
| 16 | N5 | E3 | 0 | 6 | 26 | 32 | 32.96 | 3 | 35.96 | 36 | +1.0 / -0 | 37 | 303B, 304B, 305 | 3 | 0.0319 |
| 17 | N5 | N6 | 0 | 34 | 0 | 34 | 35.02 | 0 | 35.02 | 35.5 | +1.0 / -0 | 36.5 | 105C, 106C, 108, 301B, 302B, 303C, 304C, 305 | 8 | 0.0889 |
| 18 | N6 | B2 | 12 | 4 | 36 | 52 | 53.56 | 3 | 56.56 | 57 | +1.5 / -0 | 58.5 | 105C, 106C, 108 | 3 | 0.0282 |
| 19 | N6 | E1 | 6 | 8 | 18 | 32 | 32.96 | 3 | 35.96 | 36 | +1.0 / -0 | 37 | 301B, 302B | 2 | 0.0288 |
| 20 | N6 | E4 | 0 | 40 | 26 | 66 | 67.98 | 3 | 70.98 | 71 | +1.5 / -0 | 72.5 | 303C, 304C, 305 | 3 | 0.0319 |
| Total |   |   |   |   |   | 698 |   |   |   | 772 |   |   |   |   |   |
| Service loop applies where the segment ends at a connector: 3.0 in for size 16, 4.0 in for size 12. Loom stops 1.0 in short of a connector (5.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harness identification label FLB-H (marked 90-4420) goes on segment 4, N1 to N2, 12.0 in from N1. Branch labels go 3.0 in from each connector (8.1), sizes in C1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every segment is covered in split convoluted loom. Breakout and end tape FTP-75 is a floor stock item and is not scheduled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment branches start at the node given under "Routed from" on 90-4415 sheet 3. Segment 17 (N5 to N6) passes through the header tube grommet, see F1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: B Wires**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B. Wire schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lengths in inches. Cut length = sum of segments x 1.05 if twisted, + 1.5 per contact end, + 1.0 per splice end, rounded up to 0.5 in once at the end (3.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WIRE NO. | Circuit | COLOR | AWG | WIRE PART NO. | FROM | Cavity | TO | Cavity | Twisted pair | Sum of segments | Twist factor | End allow- ances | Before rounding | CUT LENGTH | TOLERANCE |
| 101 | Y1 valve | YEL | 16 | GXL16-YEL | P1 | 1 | Y1 | 1 | Pair 101/102 | 225.5 | 1.05 | 3 | 239.775 | 240 | +1.0 / -0 |
| 102 | Y1 valve | BRN | 16 | GXL16-BRN | P1 | 2 | Y1 | 2 | Pair 101/102 | 225.5 | 1.05 | 3 | 239.775 | 240 | +1.0 / -0 |
| 103 | Y2 valve | YEL/BLK | 16 | GXL16-YEL/BLK | P1 | 3 | Y2 | 1 | Pair 103/104 | 221.5 | 1.05 | 3 | 235.575 | 236 | +1.0 / -0 |
| 104 | Y2 valve | BRN/BLK | 16 | GXL16-BRN/BLK | P1 | 4 | Y2 | 2 | Pair 103/104 | 221.5 | 1.05 | 3 | 235.575 | 236 | +1.0 / -0 |
| 105A | Sensor supply | ORG | 18 | GXL18-ORG | P1 | 5 | SP5 | - | - | 125.5 | 1 | 2.5 | 128 | 128 | +1.0 / -0 |
| 105B | Sensor supply | ORG | 18 | GXL18-ORG | SP5 | - | B1 | A | - | 102 | 1 | 2.5 | 104.5 | 104.5 | +1.0 / -0 |
| 105C | Sensor supply | ORG | 18 | GXL18-ORG | SP5 | - | B2 | A | - | 198 | 1 | 2.5 | 200.5 | 200.5 | +1.0 / -0 |
| 105D | Sensor supply | ORG | 18 | GXL18-ORG | SP5 | - | B3 | A | - | 42.5 | 1 | 2.5 | 45 | 45 | +0.5 / -0 |
| 106A | Sensor supply | BLK/WHT | 18 | GXL18-BLK/WHT | P1 | 6 | SP6 | - | - | 125.5 | 1 | 2.5 | 128 | 128 | +1.0 / -0 |
| 106B | Sensor supply | BLK/WHT | 18 | GXL18-BLK/WHT | SP6 | - | B1 | B | - | 102 | 1 | 2.5 | 104.5 | 104.5 | +1.0 / -0 |
| 106C | Sensor supply | BLK/WHT | 18 | GXL18-BLK/WHT | SP6 | - | B2 | B | - | 198 | 1 | 2.5 | 200.5 | 200.5 | +1.0 / -0 |
| 106D | Sensor supply | BLK/WHT | 18 | GXL18-BLK/WHT | SP6 | - | B3 | B | - | 42.5 | 1 | 2.5 | 45 | 45 | +0.5 / -0 |
| 106E | Sensor supply | BLK/WHT | 18 | GXL18-BLK/WHT | SP6 | - | S1 | 2 | - | 90 | 1 | 2.5 | 92.5 | 92.5 | +1.0 / -0 |
| 107 | Signal | GRN | 18 | GXL18-GRN | P1 | 7 | B1 | C | - | 227.5 | 1 | 3 | 230.5 | 230.5 | +1.0 / -0 |
| 108 | Signal | BLU | 18 | GXL18-BLU | P1 | 8 | B2 | C | - | 323.5 | 1 | 3 | 326.5 | 326.5 | +1.0 / -0 |
| 109 | Signal | PPL | 18 | GXL18-PPL | P1 | 9 | B3 | C | - | 168 | 1 | 3 | 171 | 171 | +1.0 / -0 |
| 110 | Signal | GRY | 18 | GXL18-GRY | P1 | 10 | S1 | 1 | - | 103.5 | 1 | 3 | 106.5 | 106.5 | +1.0 / -0 |
| 201 | M2 vibrator | RED | 10 | GXL10-RED | P2 | 1 | M2 | 1 | - | 151.5 | 1 | 3 | 154.5 | 154.5 | +1.0 / -0 |
| 202 | M2 vibrator | BLK | 10 | GXL10-BLK | P2 | 2 | M2 | 2 | - | 151.5 | 1 | 3 | 154.5 | 154.5 | +1.0 / -0 |
| 203 | M1 pump | RED/WHT | 12 | GXL12-RED/WHT | P2 | 3 | M1 | 1 | - | 91.5 | 1 | 3 | 94.5 | 94.5 | +1.0 / -0 |
| 204 | M1 pump | BLK | 12 | GXL12-BLK | P2 | 4 | M1 | 2 | - | 91.5 | 1 | 3 | 94.5 | 94.5 | +1.0 / -0 |
| 301A | Work lights | WHT | 14 | GXL14-WHT | P3 | 1 | SP1 | - | - | 231 | 1 | 2.5 | 233.5 | 233.5 | +1.0 / -0 |
| 301B | Work lights | WHT | 14 | GXL14-WHT | SP1 | - | E1 | 1 | - | 71.5 | 1 | 2.5 | 74 | 74 | +1.0 / -0 |
| 301C | Work lights | WHT | 14 | GXL14-WHT | SP1 | - | E2 | 1 | - | 32 | 1 | 2.5 | 34.5 | 34.5 | +0.5 / -0 |
| 302A | Work lights | BLK | 14 | GXL14-BLK | P3 | 2 | SP2 | - | - | 231 | 1 | 2.5 | 233.5 | 233.5 | +1.0 / -0 |
| 302B | Work lights | BLK | 14 | GXL14-BLK | SP2 | - | E1 | 2 | - | 71.5 | 1 | 2.5 | 74 | 74 | +1.0 / -0 |
| 302C | Work lights | BLK | 14 | GXL14-BLK | SP2 | - | E2 | 2 | - | 32 | 1 | 2.5 | 34.5 | 34.5 | +0.5 / -0 |
| 303A | Strobes | PNK | 16 | GXL16-PNK | P3 | 3 | SP3 | - | - | 231 | 1 | 2.5 | 233.5 | 233.5 | +1.0 / -0 |
| 303B | Strobes | PNK | 16 | GXL16-PNK | SP3 | - | E3 | A | - | 36 | 1 | 2.5 | 38.5 | 38.5 | +0.5 / -0 |
| 303C | Strobes | PNK | 16 | GXL16-PNK | SP3 | - | E4 | A | - | 106.5 | 1 | 2.5 | 109 | 109 | +1.0 / -0 |
| 304A | Strobes | BLK | 16 | GXL16-BLK | P3 | 4 | SP4 | - | - | 231 | 1 | 2.5 | 233.5 | 233.5 | +1.0 / -0 |
| 304B | Strobes | BLK | 16 | GXL16-BLK | SP4 | - | E3 | B | - | 36 | 1 | 2.5 | 38.5 | 38.5 | +0.5 / -0 |
| 304C | Strobes | BLK | 16 | GXL16-BLK | SP4 | - | E4 | B | - | 106.5 | 1 | 2.5 | 109 | 109 | +1.0 / -0 |
| 305 | Sync | GRN/WHT | 18 | GXL18-GRN/WHT | E3 | C | E4 | C | - | 142.5 | 1 | 3 | 145.5 | 145.5 | +1.0 / -0 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   | 4924.5 |   |
| Twisted pairs: lay 1.5 to 2.0 in, twisted to within 3 in of the connector (3.3). All wire is GXL. Every wire is printed with its wire number within 2 in of each end (8.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sizes come from F1 and F2. Signal wires 107 to 110 and sync wire 305 are 18 AWG (4.3). Wire numbers, colors and cavities are as 90-4410 Rev C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The route of each wire is shown in the wire to segment matrix. Wire 305 runs E3 to N5 to N6 to E4 and has no connection at the cab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: C1 Connectors**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C. Connector schedule, part 1: connectors |   |   |   |   |   |   |   |   |   |   |   |   |
| Every harness connector is the mate of the device side connector listed in 90-4410-DL Rev C. E3 and E4 devices carry plugs, so the harness carries receptacles with pins. |   |   |   |   |   |   |   |   |   |   |   |   |
| REF | Location | PART NO. | Description | SECONDARY LOCK | Ways | Cavity size | Contact type | On segment no. | MATES WITH (device side) | Loom OD (in) | BRANCH LABEL | Sealing plugs fitted |
| P1 | Cab bulkhead, controls | FC16-12-PS-A | Plug, 12 way, DT pattern, key A | FL16-12-PS | 12 | 16 | Socket | 1 | J1 on W1: receptacle, bulkhead, DT pattern, 12 way, key A, pins | 0.67 | FLB-L | 2 |
| P2 | Cab bulkhead, power | FC12-04-PS | Plug, 4 way, DTP pattern | FL12-04-PS | 4 | 12 | Socket | 2 | J2 on W1: receptacle, bulkhead, DTP pattern, 4 way, pins | 0.67 | FLB-L | 0 |
| P3 | Cab bulkhead, lighting | FC16-04-PS | Plug, 4 way, DT pattern | FL16-04-PS | 4 | 16 | Socket | 3 | J3 on W1: receptacle, bulkhead, DT pattern, 4 way, pins | 0.52 | FLB-S | 0 |
| Y1 | Conveyor valve coil | FC16-02-PS | Plug, 2 way, DT pattern | FL16-02-PS | 2 | 16 | Socket | 12 | Y1: receptacle molded on coil, DT pattern, 2 way, pins | 0.39 | FLB-S | 0 |
| Y2 | Spinner valve coil | FC16-02-PS | Plug, 2 way, DT pattern | FL16-02-PS | 2 | 16 | Socket | 13 | Y2: receptacle molded on coil, DT pattern, 2 way, pins | 0.39 | FLB-S | 0 |
| B1 | Conveyor speed sensor | FC16-03-PS | Plug, 3 way, DT pattern | FL16-03-PS | 3 | 16 | Socket | 11 | B1: receptacle on 6 in pigtail, DT pattern, 3 way, pins | 0.39 | FLB-S | 0 |
| B2 | Spinner speed sensor | FC16-03-PS | Plug, 3 way, DT pattern | FL16-03-PS | 3 | 16 | Socket | 18 | B2: receptacle on 6 in pigtail, DT pattern, 3 way, pins | 0.39 | FLB-S | 0 |
| B3 | Hopper low sensor | FC16-03-PS | Plug, 3 way, DT pattern | FL16-03-PS | 3 | 16 | Socket | 9 | B3: receptacle on 6 in pigtail, DT pattern, 3 way, pins | 0.39 | FLB-S | 0 |
| S1 | Tank low float switch | FC16-02-PS | Plug, 2 way, DT pattern | FL16-02-PS | 2 | 16 | Socket | 6 | S1: receptacle on 10 in pigtail, DT pattern, 2 way, pins | 0.39 | FLB-S | 0 |
| M1 | Pre-wet pump | FC12-02-PS | Plug, 2 way, DTP pattern | FL12-02-PS | 2 | 12 | Socket | 5 | M1: receptacle on pigtail, DTP pattern, 2 way, pins | 0.52 | FLB-S | 0 |
| M2 | Hopper vibrator | FC12-02-PS | Plug, 2 way, DTP pattern | FL12-02-PS | 2 | 12 | Socket | 8 | M2: receptacle on pigtail, DTP pattern, 2 way, pins | 0.52 | FLB-S | 0 |
| E1 | Spinner work light | FC16-02-PS | Plug, 2 way, DT pattern | FL16-02-PS | 2 | 16 | Socket | 19 | E1: receptacle on lamp body, DT pattern, 2 way, pins | 0.39 | FLB-S | 0 |
| E2 | Hopper work light | FC16-02-PS | Plug, 2 way, DT pattern | FL16-02-PS | 2 | 16 | Socket | 15 | E2: receptacle on lamp body, DT pattern, 2 way, pins | 0.39 | FLB-S | 0 |
| E3 | Strobe, LH | FC16-03-RP | Receptacle, inline, 3 way, DT pattern | FL16-03-RP | 3 | 16 | Pin | 16 | E3: plug on 12 in pigtail, DT pattern, 3 way, sockets | 0.39 | FLB-S | 0 |
| E4 | Strobe, RH | FC16-03-RP | Receptacle, inline, 3 way, DT pattern | FL16-03-RP | 3 | 16 | Pin | 20 | E4: plug on 12 in pigtail, DT pattern, 3 way, sockets | 0.39 | FLB-S | 0 |
| Connector bodies include the wire seal grommet and interface seal. One branch label per connector, marked with the connector reference, 3.0 in from the connector, sized to the loom on that segment (8.1). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C2 Cavities**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| C. Connector schedule, part 2: cavities |   |   |   |   |   |   |   |   |
| Every cavity is listed. Unused cavities are closed with a sealing plug (6.2). |   |   |   |   |   |   |   |   |
| CONN. | CAVITY | WIRE NO. | Color | AWG | CONTACT OR SEALING PLUG | Strip (in) | Other end of wire | FUNCTION |
| P1 | 1 | 101 | YEL | 16 | FT16-S-2016 | 0.25 to 0.31 | Y1-1 | CONV PWM, conveyor valve Y1 |
| P1 | 2 | 102 | BRN | 16 | FT16-S-2016 | 0.25 to 0.31 | Y1-2 | CONV RTN, conveyor valve Y1 |
| P1 | 3 | 103 | YEL/BLK | 16 | FT16-S-2016 | 0.25 to 0.31 | Y2-1 | SPIN PWM, spinner valve Y2 |
| P1 | 4 | 104 | BRN/BLK | 16 | FT16-S-2016 | 0.25 to 0.31 | Y2-2 | SPIN RTN, spinner valve Y2 |
| P1 | 5 | 105A | ORG | 18 | FT16-S-2016 | 0.25 to 0.31 | SP5 | +8V SENS, sensor supply |
| P1 | 6 | 106A | BLK/WHT | 18 | FT16-S-2016 | 0.25 to 0.31 | SP6 | SENS GND, sensor ground |
| P1 | 7 | 107 | GRN | 18 | FT16-S-2016 | 0.25 to 0.31 | B1-C | CONV SPD, signal from B1 |
| P1 | 8 | 108 | BLU | 18 | FT16-S-2016 | 0.25 to 0.31 | B2-C | SPIN SPD, signal from B2 |
| P1 | 9 | 109 | PPL | 18 | FT16-S-2016 | 0.25 to 0.31 | B3-C | HOPPER LOW, signal from B3 |
| P1 | 10 | 110 | GRY | 18 | FT16-S-2016 | 0.25 to 0.31 | S1-1 | TANK LOW, signal from S1 |
| P1 | 11 | - | - | - | FS16-PLUG | - | - | Spare |
| P1 | 12 | - | - | - | FS16-PLUG | - | - | Spare |
| P2 | 1 | 201 | RED | 10 | FT12-S-10 | 0.22 to 0.28 | M2-1 | Vibrator M2, +12 V from F1, K1 |
| P2 | 2 | 202 | BLK | 10 | FT12-S-10 | 0.22 to 0.28 | M2-2 | Vibrator M2, negative to G1 |
| P2 | 3 | 203 | RED/WHT | 12 | FT12-S-1412 | 0.22 to 0.28 | M1-1 | Pre-wet pump M1, +12 V from F2, K2 |
| P2 | 4 | 204 | BLK | 12 | FT12-S-1412 | 0.22 to 0.28 | M1-2 | Pre-wet pump M1, negative to G1 |
| P3 | 1 | 301A | WHT | 14 | FT16-S-14 | 0.25 to 0.31 | SP1 | Work lights, +12 V from F3, K3 |
| P3 | 2 | 302A | BLK | 14 | FT16-S-14 | 0.25 to 0.31 | SP2 | Work lights, negative to G1 |
| P3 | 3 | 303A | PNK | 16 | FT16-S-2016 | 0.25 to 0.31 | SP3 | Strobes, +12 V from F4, K4 |
| P3 | 4 | 304A | BLK | 16 | FT16-S-2016 | 0.25 to 0.31 | SP4 | Strobes, 0 V to G1 |
| Y1 | 1 | 101 | YEL | 16 | FT16-S-2016 | 0.25 to 0.31 | P1-1 | PWM |
| Y1 | 2 | 102 | BRN | 16 | FT16-S-2016 | 0.25 to 0.31 | P1-2 | Return |
| Y2 | 1 | 103 | YEL/BLK | 16 | FT16-S-2016 | 0.25 to 0.31 | P1-3 | PWM |
| Y2 | 2 | 104 | BRN/BLK | 16 | FT16-S-2016 | 0.25 to 0.31 | P1-4 | Return |
| B1 | A | 105B | ORG | 18 | FT16-S-2016 | 0.25 to 0.31 | SP5 | +8 V |
| B1 | B | 106B | BLK/WHT | 18 | FT16-S-2016 | 0.25 to 0.31 | SP6 | 0 V |
| B1 | C | 107 | GRN | 18 | FT16-S-2016 | 0.25 to 0.31 | P1-7 | Signal |
| B2 | A | 105C | ORG | 18 | FT16-S-2016 | 0.25 to 0.31 | SP5 | +8 V |
| B2 | B | 106C | BLK/WHT | 18 | FT16-S-2016 | 0.25 to 0.31 | SP6 | 0 V |
| B2 | C | 108 | BLU | 18 | FT16-S-2016 | 0.25 to 0.31 | P1-8 | Signal |
| B3 | A | 105D | ORG | 18 | FT16-S-2016 | 0.25 to 0.31 | SP5 | +8 V |
| B3 | B | 106D | BLK/WHT | 18 | FT16-S-2016 | 0.25 to 0.31 | SP6 | 0 V |
| B3 | C | 109 | PPL | 18 | FT16-S-2016 | 0.25 to 0.31 | P1-9 | Signal |
| S1 | 1 | 110 | GRY | 18 | FT16-S-2016 | 0.25 to 0.31 | P1-10 | Switch |
| S1 | 2 | 106E | BLK/WHT | 18 | FT16-S-2016 | 0.25 to 0.31 | SP6 | Common |
| M1 | 1 | 203 | RED/WHT | 12 | FT12-S-1412 | 0.22 to 0.28 | P2-3 | +12 V |
| M1 | 2 | 204 | BLK | 12 | FT12-S-1412 | 0.22 to 0.28 | P2-4 | Negative |
| M2 | 1 | 201 | RED | 10 | FT12-S-10 | 0.22 to 0.28 | P2-1 | +12 V |
| M2 | 2 | 202 | BLK | 10 | FT12-S-10 | 0.22 to 0.28 | P2-2 | Negative |
| E1 | 1 | 301B | WHT | 14 | FT16-S-14 | 0.25 to 0.31 | SP1 | +12 V |
| E1 | 2 | 302B | BLK | 14 | FT16-S-14 | 0.25 to 0.31 | SP2 | Negative |
| E2 | 1 | 301C | WHT | 14 | FT16-S-14 | 0.25 to 0.31 | SP1 | +12 V |
| E2 | 2 | 302C | BLK | 14 | FT16-S-14 | 0.25 to 0.31 | SP2 | Negative |
| E3 | A | 303B | PNK | 16 | FT16-P-2016 | 0.25 to 0.31 | SP3 | +12 V |
| E3 | B | 304B | BLK | 16 | FT16-P-2016 | 0.25 to 0.31 | SP4 | 0 V |
| E3 | C | 305 | GRN/WHT | 18 | FT16-P-2016 | 0.25 to 0.31 | E4-C | Sync |
| E4 | A | 303C | PNK | 16 | FT16-P-2016 | 0.25 to 0.31 | SP3 | +12 V |
| E4 | B | 304C | BLK | 16 | FT16-P-2016 | 0.25 to 0.31 | SP4 | 0 V |
| E4 | C | 305 | GRN/WHT | 18 | FT16-P-2016 | 0.25 to 0.31 | E3-C | Sync |

**Sheet: D Splices**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D. Splice schedule |   |   |   |   |   |   |   |   |   |   |   |
| Splice chosen by the total circular mil area of all its conductors (7.1). One shrink tube with each splice. |   |   |   |   |   |   |   |   |   |   |   |
| SPLICE | AT NODE | Function | Wire from cab | Wires to devices | No. of wires | TOTAL AREA (circular mils) | SPLICE PART NO. | SHRINK TUBE | Strip (in) | Splice range min | Splice range max |
| SP1 | N5 | Work light feed | 301A | 301B, 301C | 3 | 11493 | FSP-C | FHS-C | 0.44 to 0.50 | 10001 | 20000 |
| SP2 | N5 | Work light return | 302A | 302B, 302C | 3 | 11493 | FSP-C | FHS-C | 0.44 to 0.50 | 10001 | 20000 |
| SP3 | N5 | Strobe feed | 303A | 303B, 303C | 3 | 7278 | FSP-B | FHS-B | 0.34 to 0.40 | 7001 | 10000 |
| SP4 | N5 | Strobe return | 304A | 304B, 304C | 3 | 7278 | FSP-B | FHS-B | 0.34 to 0.40 | 7001 | 10000 |
| SP5 | N3 | Sensor +8V | 105A | 105B, 105C, 105D | 4 | 6432 | FSP-A | FHS-A | 0.34 to 0.40 | 3000 | 7000 |
| SP6 | N3 | Sensor ground | 106A | 106B, 106C, 106D, 106E | 5 | 8040 | FSP-B | FHS-B | 0.34 to 0.40 | 7001 | 10000 |
| For length purposes each splice lies at the center of its node (3.2). Assembly staggers adjacent splices on the board. |   |   |   |   |   |   |   |   |   |   |   |
| SP1 to SP4 are all at N5. Stagger them so that none lies in the header tube grommet on run N5 to N6. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: E Parts**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |
|---|---|---|---|---|---|
| E. Parts list |   |   |   |   |   |
| Net quantities for one harness, without scrap (9.1). Wire and loom in feet to one decimal. |   |   |   |   |   |
| ITEM | PART NO. | DESCRIPTION | QTY | UNIT | Used on |
| Connectors |   |   |   |   |   |
| 1 | FC16-12-PS-A | Plug, 12 way, DT pattern, key A | 1 | ea | P1 |
| 2 | FC16-04-PS | Plug, 4 way, DT pattern | 1 | ea | P3 |
| 3 | FC16-03-PS | Plug, 3 way, DT pattern | 3 | ea | B1, B2, B3 |
| 4 | FC16-02-PS | Plug, 2 way, DT pattern | 5 | ea | Y1, Y2, S1, E1, E2 |
| 5 | FC16-03-RP | Receptacle, inline, 3 way, DT pattern | 2 | ea | E3, E4 |
| 6 | FC12-04-PS | Plug, 4 way, DTP pattern | 1 | ea | P2 |
| 7 | FC12-02-PS | Plug, 2 way, DTP pattern | 2 | ea | M1, M2 |
| Secondary locks |   |   |   |   |   |
| 8 | FL16-12-PS | Secondary lock for FC16-12-PS-A | 1 | ea | P1 |
| 9 | FL16-04-PS | Secondary lock for FC16-04-PS | 1 | ea | P3 |
| 10 | FL16-03-PS | Secondary lock for FC16-03-PS | 3 | ea | B1, B2, B3 |
| 11 | FL16-02-PS | Secondary lock for FC16-02-PS | 5 | ea | Y1, Y2, S1, E1, E2 |
| 12 | FL16-03-RP | Secondary lock for FC16-03-RP | 2 | ea | E3, E4 |
| 13 | FL12-04-PS | Secondary lock for FC12-04-PS | 1 | ea | P2 |
| 14 | FL12-02-PS | Secondary lock for FC12-02-PS | 2 | ea | M1, M2 |
| Contacts and sealing plugs |   |   |   |   |   |
| 15 | FT16-S-2016 | Socket, size 16, solid, crimp, 20 to 16 AWG | 27 | ea | P1 (10), P3 (2), Y1 (2), Y2 (2), B1 (3), B2 (3), B3 (3), S1 (2) |
| 16 | FT16-S-14 | Socket, size 16, solid, crimp, 14 AWG | 6 | ea | P3 (2), E1 (2), E2 (2) |
| 17 | FT16-P-2016 | Pin, size 16, solid, crimp, 20 to 16 AWG | 6 | ea | E3 (3), E4 (3) |
| 18 | FT12-S-1412 | Socket, size 12, solid, crimp, 14 to 12 AWG | 4 | ea | P2 (2), M1 (2) |
| 19 | FT12-S-10 | Socket, size 12, solid, crimp, 10 AWG | 4 | ea | P2 (2), M2 (2) |
| 20 | FS16-PLUG | Sealing plug, size 16 cavity | 2 | ea | P1 cavities 11 and 12 |
| Splices and shrink tube |   |   |   |   |   |
| 21 | FSP-A | Splice, 3,000 to 7,000 circular mils | 1 | ea | SP5 |
| 22 | FSP-B | Splice, 7,001 to 10,000 circular mils | 3 | ea | SP3, SP4, SP6 |
| 23 | FSP-C | Splice, 10,001 to 20,000 circular mils | 2 | ea | SP1, SP2 |
| 24 | FHS-A | Adhesive lined shrink tube for FSP-A | 1 | ea | SP5 |
| 25 | FHS-B | Adhesive lined shrink tube for FSP-B | 3 | ea | SP3, SP4, SP6 |
| 26 | FHS-C | Adhesive lined shrink tube for FSP-C | 2 | ea | SP1, SP2 |
| Wire, GXL |   |   |   |   |   |
| 27 | GXL18-ORG | Wire, GXL, 18 AWG, ORG | 39.8 | ft | Wires 105A, 105B, 105C, 105D |
| 28 | GXL18-BLK/WHT | Wire, GXL, 18 AWG, BLK/WHT | 47.5 | ft | Wires 106A, 106B, 106C, 106D, 106E |
| 29 | GXL18-GRN | Wire, GXL, 18 AWG, GRN | 19.2 | ft | Wire 107 |
| 30 | GXL18-BLU | Wire, GXL, 18 AWG, BLU | 27.2 | ft | Wire 108 |
| 31 | GXL18-PPL | Wire, GXL, 18 AWG, PPL | 14.3 | ft | Wire 109 |
| 32 | GXL18-GRY | Wire, GXL, 18 AWG, GRY | 8.9 | ft | Wire 110 |
| 33 | GXL18-GRN/WHT | Wire, GXL, 18 AWG, GRN/WHT | 12.1 | ft | Wire 305 |
| 34 | GXL16-YEL | Wire, GXL, 16 AWG, YEL | 20 | ft | Wire 101 |
| 35 | GXL16-BRN | Wire, GXL, 16 AWG, BRN | 20 | ft | Wire 102 |
| 36 | GXL16-YEL/BLK | Wire, GXL, 16 AWG, YEL/BLK | 19.7 | ft | Wire 103 |
| 37 | GXL16-BRN/BLK | Wire, GXL, 16 AWG, BRN/BLK | 19.7 | ft | Wire 104 |
| 38 | GXL16-PNK | Wire, GXL, 16 AWG, PNK | 31.8 | ft | Wires 303A, 303B, 303C |
| 39 | GXL16-BLK | Wire, GXL, 16 AWG, BLK | 31.8 | ft | Wires 304A, 304B, 304C |
| 40 | GXL14-WHT | Wire, GXL, 14 AWG, WHT | 28.5 | ft | Wires 301A, 301B, 301C |
| 41 | GXL14-BLK | Wire, GXL, 14 AWG, BLK | 28.5 | ft | Wires 302A, 302B, 302C |
| 42 | GXL12-RED/WHT | Wire, GXL, 12 AWG, RED/WHT | 7.9 | ft | Wire 203 |
| 43 | GXL12-BLK | Wire, GXL, 12 AWG, BLK | 7.9 | ft | Wire 204 |
| 44 | GXL10-RED | Wire, GXL, 10 AWG, RED | 12.9 | ft | Wire 201 |
| 45 | GXL10-BLK | Wire, GXL, 10 AWG, BLK | 12.9 | ft | Wire 202 |
| Loom |   |   |   |   |   |
| 46 | FLM-025 | Convoluted loom, split, nylon, black, 1/4 in | 32.7 | ft | N2-S1, N3-B3, N4-B1, N4-Y1, N4-Y2, N5-E2, N5-E3, N6-B2, N6-E1, N6-E4 |
| 47 | FLM-038 | Convoluted loom, split, nylon, black, 3/8 in | 9.5 | ft | N1-P3, N2-M1, N3-M2, N4-N5 |
| 48 | FLM-050 | Convoluted loom, split, nylon, black, 1/2 in | 12.5 | ft | N1-P1, N1-P2, N3-N4, N5-N6 |
| 49 | FLM-062 | Convoluted loom, split, nylon, black, 5/8 in | 8.3 | ft | N1-N2, N2-N3 |
| Labels |   |   |   |   |   |

… (12 more rows in the original file)

**Sheet: F1 Verification**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F. Design verification, part 1: results |   |   |   |   |   |   |   |   |   |
| All 14 customer limits are met. |   |   |   |   |   |   |   |   |   |
| Results against customer limits |   |   |   |   |   |   |   |   |   |
| No. | Limit | Source | CALCULATED | LIMIT | Unit | Margin | Margin % | RESULT | Basis |
| 1 | Voltage drop, Y1 conveyor valve coil | 90-4410-DL Rev C | 0.3263 | 0.36 | V | 0.0337 | 0.0937 | PASS | Wires 101 + 102, at 16 AWG |
| 2 | Voltage drop, Y2 spinner valve coil | 90-4410-DL Rev C | 0.3208 | 0.36 | V | 0.0392 | 0.1089 | PASS | Wires 103 + 104, at 16 AWG |
| 3 | Voltage drop, M2 hopper vibrator | 90-4410-DL Rev C | 0.4901 | 0.6 | V | 0.1099 | 0.1832 | PASS | Wires 201 + 202, at 10 AWG |
| 4 | Voltage drop, M1 pre-wet pump | 90-4410-DL Rev C | 0.3066 | 0.6 | V | 0.2934 | 0.4891 | PASS | Wires 203 + 204, at 12 AWG |
| 5 | Voltage drop, E1 spinner work light | 90-4410-DL Rev C | 0.6864 | 0.72 | V | 0.0336 | 0.0467 | PASS | Wires 301A + 301B + 302B + 302A, E2 on, at 14 AWG |
| 6 | Voltage drop, E2 hopper work light | 90-4410-DL Rev C | 0.6363 | 0.72 | V | 0.0837 | 0.1163 | PASS | Wires 301A + 301C + 302C + 302A, E1 on, at 14 AWG |
| 7 | Voltage drop, E3 strobe | 90-4410-DL Rev C | 0.5497 | 0.72 | V | 0.1703 | 0.2365 | PASS | Wires 303A + 303B + 304B + 304A, E4 on, at 16 AWG |
| 8 | Voltage drop, E4 strobe | 90-4410-DL Rev C | 0.6264 | 0.72 | V | 0.0936 | 0.13 | PASS | Wires 303A + 303C + 304C + 304A, E3 on, at 16 AWG |
| 9 | Voltage drop, B1 conveyor speed sensor | 90-4410-DL Rev C | 0.0137 | 0.16 | V | 0.1463 | 0.9143 | PASS | Wires 105A + 105B + 106B + 106A, all sensors on, at 18 AWG |
| 10 | Voltage drop, B2 spinner speed sensor | 90-4410-DL Rev C | 0.0163 | 0.16 | V | 0.1437 | 0.898 | PASS | Wires 105A + 105C + 106C + 106A, all sensors on, at 18 AWG |
| 11 | Voltage drop, B3 hopper low sensor | 90-4410-DL Rev C | 0.0121 | 0.16 | V | 0.1479 | 0.9244 | PASS | Wires 105A + 105D + 106D + 106A, all sensors on, at 18 AWG |
| 12 | Voltage drop, S1 tank low level float switch | 90-4410-DL Rev C | 0.0063 | 0.16 | V | 0.1537 | 0.9604 | PASS | Wires 110 + 106E + 106A, all sensors on, at 18 AWG |
| 13 | Trunk slack, N1 to N4, worst case | 90-4415 Rev B sheet 3, note 3 | 10 | 12 | in | 2 | 0.1667 | PASS | Segments at upper tolerance less route lengths (2.4), working below |
| 14 | Grommet bore, run N5 to N6 | 90-4415 Rev B sheet 3, note 4 | 0.67 | 0.875 | in | 0.205 | 0.2343 | PASS | Loom OD, FLM-050 over 0.373 in bundle |
| Voltage drops cover W2 only: cut length, feed plus return, conductor at 80 C, rated load with all devices on. Contact and splice resistance is neglected (4.2). |   |   |   |   |   |   |   |   |   |
| The grommet is split and is fitted over the finished harness, so connectors do not need to pass through the bore. |   |   |   |   |   |   |   |   |   |
| Conductor size by circuit |   |   |   |   |   |   |   |   |   |
| No. | Circuit | Wires | SIZE (AWG) | Next size down |   | Drop at next size down (V) | Next size down fails | Drop at size used (V) | WHAT GOVERNS |
| 1 | Y1 valve | 101, 102 | 16 | 18 |   | 0.4894 | (d) | 0.3263 | Voltage drop (4.1d): 18 AWG gives 0.489 V against 0.36 V |
| 2 | Y2 valve | 103, 104 | 16 | 18 |   | 0.4812 | (d) | 0.3208 | Voltage drop (4.1d): 18 AWG gives 0.481 V against 0.36 V |
| 3 | M2 vibrator | 201, 202 | 10 | 12 |   | 0.7796 | (d) | 0.4901 | Voltage drop (4.1d): 12 AWG gives 0.780 V against 0.60 V |
| 4 | M1 pump | 203, 204 | 12 | 14 |   | 0.4905 | (f) | 0.3066 | Cavity seal (4.1f): 14 AWG OD 0.120 in is under the 0.134 in minimum |
| 5 | Work lights | 301A to C, 302A to C | 14 | 16 |   | 1.0786 | (d) | 0.6864 | Voltage drop (4.1d): 16 AWG gives 1.079 V against 0.72 V |
| 6 | Strobes | 303A to C, 304A to C | 16 | 18 |   | 0.9396 | (d) | 0.6264 | Voltage drop (4.1d): 18 AWG gives 0.940 V against 0.72 V |
| 7 | Sensor supply | 105A to D, 106A to E | 18 | - |   | - | - | 0.0163 | Minimum size, 18 AWG (4.1a). All other checks met. |
| 8 | Signal and sync | 107, 108, 109, 110, 305 | 18 | - |   | - | - | - | Fixed at 18 AWG by 4.3. No drop limit applies. |
| Trunk slack working, N1 to N4 (in) |   |   |   |   |   |   |   |   |   |
|   | Segment |   | Route length | Segment length |   | At upper tolerance |   |   |   |
|   | N1 to N2 |   | 42 | 43.5 |   | 45 |   |   |   |
|   | N2 to N3 |   | 54 | 56 |   | 57.5 |   |   |   |
|   | N3 to N4 |   | 66 | 68 |   | 69.5 |   |   |   |
|   | Total |   | 162 | 167.5 |   | 172 |   |   |   |
|   | Slack = total at upper tolerance less total route |   |   |   |   | 10 |   |   |   |

**Sheet: F2 Size calc**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F. Design verification, part 2: conductor size calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each circuit is tried from 18 AWG upward against FI-STD-014 4.1 (a) to (f). The first size that meets all six is used for every wire of the circuit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Trial AWG | (a) Min. 18 AWG | Circuit protec- tion (A) | Table max (A) | (b) | Max wire current (A) | Table max (A) | (c) | Worst A-ft (F3) | R80 (ohm/ 1000 ft) | Drop (V) | Limit (V) | (d) | Cavity size | Contact for this AWG |
| Y1 valve | 18 | Y | 3 | 10 | Y | 1.5 | 7 | Y | 60 | 8.1563 | 0.4894 | 0.36 | N | 16 | Yes |
| 101, 102 | 16 | Y | 3 | 15 | Y | 1.5 | 10 | Y | 60 | 5.4375 | 0.3263 | 0.36 | Y | 16 | Yes |
|   | 14 | Y | 3 | 20 | Y | 1.5 | 15 | Y | 60 | 3.4602 | 0.2076 | 0.36 | Y | 16 | Yes |
|   | 12 | Y | 3 | 30 | Y | 1.5 | 20 | Y | 60 | 2.1627 | 0.1298 | 0.36 | Y | 16 | None |
|   | 10 | Y | 3 | 40 | Y | 1.5 | 30 | Y | 60 | 1.3594 | 0.0816 | 0.36 | Y | 16 | None |
|   | 8 | Y | 3 | 60 | Y | 1.5 | 45 | Y | 60 | 0.8527 | 0.0512 | 0.36 | Y | 16 | None |
| Y2 valve | 18 | Y | 3 | 10 | Y | 1.5 | 7 | Y | 59 | 8.1563 | 0.4812 | 0.36 | N | 16 | Yes |
| 103, 104 | 16 | Y | 3 | 15 | Y | 1.5 | 10 | Y | 59 | 5.4375 | 0.3208 | 0.36 | Y | 16 | Yes |
|   | 14 | Y | 3 | 20 | Y | 1.5 | 15 | Y | 59 | 3.4602 | 0.2042 | 0.36 | Y | 16 | Yes |
|   | 12 | Y | 3 | 30 | Y | 1.5 | 20 | Y | 59 | 2.1627 | 0.1276 | 0.36 | Y | 16 | None |
|   | 10 | Y | 3 | 40 | Y | 1.5 | 30 | Y | 59 | 1.3594 | 0.0802 | 0.36 | Y | 16 | None |
|   | 8 | Y | 3 | 60 | Y | 1.5 | 45 | Y | 59 | 0.8527 | 0.0503 | 0.36 | Y | 16 | None |
| M2 vibrator | 18 | Y | 25 | 10 | N | 14 | 7 | N | 360.5 | 8.1563 | 2.9403 | 0.6 | N | 12 | None |
| 201, 202 | 16 | Y | 25 | 15 | N | 14 | 10 | N | 360.5 | 5.4375 | 1.9602 | 0.6 | N | 12 | None |
|   | 14 | Y | 25 | 20 | N | 14 | 15 | Y | 360.5 | 3.4602 | 1.2474 | 0.6 | N | 12 | Yes |
|   | 12 | Y | 25 | 30 | Y | 14 | 20 | Y | 360.5 | 2.1627 | 0.7796 | 0.6 | N | 12 | Yes |
|   | 10 | Y | 25 | 40 | Y | 14 | 30 | Y | 360.5 | 1.3594 | 0.4901 | 0.6 | Y | 12 | Yes |
|   | 8 | Y | 25 | 60 | Y | 14 | 45 | Y | 360.5 | 0.8527 | 0.3074 | 0.6 | Y | 12 | None |
| M1 pump | 18 | Y | 15 | 10 | N | 9 | 7 | N | 141.75 | 8.1563 | 1.1562 | 0.6 | N | 12 | None |
| 203, 204 | 16 | Y | 15 | 15 | Y | 9 | 10 | Y | 141.75 | 5.4375 | 0.7708 | 0.6 | N | 12 | None |
|   | 14 | Y | 15 | 20 | Y | 9 | 15 | Y | 141.75 | 3.4602 | 0.4905 | 0.6 | Y | 12 | Yes |
|   | 12 | Y | 15 | 30 | Y | 9 | 20 | Y | 141.75 | 2.1627 | 0.3066 | 0.6 | Y | 12 | Yes |
|   | 10 | Y | 15 | 40 | Y | 9 | 30 | Y | 141.75 | 1.3594 | 0.1927 | 0.6 | Y | 12 | Yes |
|   | 8 | Y | 15 | 60 | Y | 9 | 45 | Y | 141.75 | 0.8527 | 0.1209 | 0.6 | Y | 12 | None |
| Work lights | 18 | Y | 10 | 10 | Y | 4.4 | 7 | Y | 198.367 | 8.1563 | 1.6179 | 0.72 | N | 16 | Yes |
| 301A to C, 302A to C | 16 | Y | 10 | 15 | Y | 4.4 | 10 | Y | 198.367 | 5.4375 | 1.0786 | 0.72 | N | 16 | Yes |
|   | 14 | Y | 10 | 20 | Y | 4.4 | 15 | Y | 198.367 | 3.4602 | 0.6864 | 0.72 | Y | 16 | Yes |
|   | 12 | Y | 10 | 30 | Y | 4.4 | 20 | Y | 198.367 | 2.1627 | 0.429 | 0.72 | Y | 16 | None |
|   | 10 | Y | 10 | 40 | Y | 4.4 | 30 | Y | 198.367 | 1.3594 | 0.2697 | 0.72 | Y | 16 | None |
|   | 8 | Y | 10 | 60 | Y | 4.4 | 45 | Y | 198.367 | 0.8527 | 0.1691 | 0.72 | Y | 16 | None |
| Strobes | 18 | Y | 10 | 10 | Y | 2.4 | 7 | Y | 115.2 | 8.1563 | 0.9396 | 0.72 | N | 16 | Yes |
| 303A to C, 304A to C | 16 | Y | 10 | 15 | Y | 2.4 | 10 | Y | 115.2 | 5.4375 | 0.6264 | 0.72 | Y | 16 | Yes |
|   | 14 | Y | 10 | 20 | Y | 2.4 | 15 | Y | 115.2 | 3.4602 | 0.3986 | 0.72 | Y | 16 | Yes |
|   | 12 | Y | 10 | 30 | Y | 2.4 | 20 | Y | 115.2 | 2.1627 | 0.2491 | 0.72 | Y | 16 | None |
|   | 10 | Y | 10 | 40 | Y | 2.4 | 30 | Y | 115.2 | 1.3594 | 0.1566 | 0.72 | Y | 16 | None |
|   | 8 | Y | 10 | 60 | Y | 2.4 | 45 | Y | 115.2 | 0.8527 | 0.0982 | 0.72 | Y | 16 | None |
| Sensor supply | 18 | Y | 0.5 | 10 | Y | 0.065 | 7 | Y | 2.0017 | 8.1563 | 0.0163 | 0.16 | Y | 16 | Yes |
| 105A to D, 106A to E | 16 | Y | 0.5 | 15 | Y | 0.065 | 10 | Y | 2.0017 | 5.4375 | 0.0109 | 0.16 | Y | 16 | Yes |
|   | 14 | Y | 0.5 | 20 | Y | 0.065 | 15 | Y | 2.0017 | 3.4602 | 0.0069 | 0.16 | Y | 16 | Yes |
|   | 12 | Y | 0.5 | 30 | Y | 0.065 | 20 | Y | 2.0017 | 2.1627 | 0.0043 | 0.16 | Y | 16 | None |
|   | 10 | Y | 0.5 | 40 | Y | 0.065 | 30 | Y | 2.0017 | 1.3594 | 0.0027 | 0.16 | Y | 16 | None |
|   | 8 | Y | 0.5 | 60 | Y | 0.065 | 45 | Y | 2.0017 | 0.8527 | 0.0017 | 0.16 | Y | 16 | None |
| (a) not smaller than 18 AWG   (b) circuit protection   (c) continuous current in loom   (d) voltage drop at the worst device   (e) contact range and rating   (f) insulation OD within cavity seal range. Green row = size used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All ends of each circuit are in cavities of one size, so (e) and (f) apply equally at both ends. Sockets and pins of one size have the same wire ranges and ratings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: F3 Drop calc**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| F. Design verification, part 3: current x length for voltage drop |   |   |   |   |   |   |   |   |   |   |
| Drop = sum of (current x cut length) x R80 / 1000. Rated load, all devices on, feed plus return, common wires carry the sum of their devices (4.2). |   |   |   |   |   |   |   |   |   |   |
| Device | Circuit | Leg | Wire no. | Current (A) | Cut length (in) | Current x length (A-ft) | Device | Circuit | Total current x length (A-ft) | Worst in circuit |
| Y1 | Y1 valve | Feed | 101 | 1.5 | 240 | 30 | Y1 | Y1 valve | 60 | Worst |
| Y1 | Y1 valve | Return | 102 | 1.5 | 240 | 30 | Y2 | Y2 valve | 59 | Worst |
| Y2 | Y2 valve | Feed | 103 | 1.5 | 236 | 29.5 | M2 | M2 vibrator | 360.5 | Worst |
| Y2 | Y2 valve | Return | 104 | 1.5 | 236 | 29.5 | M1 | M1 pump | 141.75 | Worst |
| M2 | M2 vibrator | Feed | 201 | 14 | 154.5 | 180.25 | E1 | Work lights | 198.367 | Worst |
| M2 | M2 vibrator | Return | 202 | 14 | 154.5 | 180.25 | E2 | Work lights | 183.883 |   |
| M1 | M1 pump | Feed | 203 | 9 | 94.5 | 70.875 | E3 | Strobes | 101.1 |   |
| M1 | M1 pump | Return | 204 | 9 | 94.5 | 70.875 | E4 | Strobes | 115.2 | Worst |
| E1 | Work lights | Common feed, E1 + E2 | 301A | 4.4 | 233.5 | 85.6167 | B1 | Sensor supply | 1.6817 |   |
| E1 | Work lights | Branch feed | 301B | 2.2 | 74 | 13.5667 | B2 | Sensor supply | 2.0017 | Worst |
| E1 | Work lights | Branch return | 302B | 2.2 | 74 | 13.5667 | B3 | Sensor supply | 1.4833 |   |
| E1 | Work lights | Common return, E1 + E2 | 302A | 4.4 | 233.5 | 85.6167 | S1 | Sensor supply | 0.7762 |   |
| E2 | Work lights | Common feed, E1 + E2 | 301A | 4.4 | 233.5 | 85.6167 |   |   |   |   |
| E2 | Work lights | Branch feed | 301C | 2.2 | 34.5 | 6.325 |   |   |   |   |
| E2 | Work lights | Branch return | 302C | 2.2 | 34.5 | 6.325 |   |   |   |   |
| E2 | Work lights | Common return, E1 + E2 | 302A | 4.4 | 233.5 | 85.6167 | AWG | R80 (ohm/1000 ft) | R20 |   |
| E3 | Strobes | Common feed, E3 + E4 | 303A | 2.4 | 233.5 | 46.7 | 18 | 8.1563 | 6.6 |   |
| E3 | Strobes | Branch feed | 303B | 1.2 | 38.5 | 3.85 | 16 | 5.4375 | 4.4 |   |
| E3 | Strobes | Branch return | 304B | 1.2 | 38.5 | 3.85 | 14 | 3.4602 | 2.8 |   |
| E3 | Strobes | Common return, E3 + E4 | 304A | 2.4 | 233.5 | 46.7 | 12 | 2.1627 | 1.75 |   |
| E4 | Strobes | Common feed, E3 + E4 | 303A | 2.4 | 233.5 | 46.7 | 10 | 1.3594 | 1.1 |   |
| E4 | Strobes | Branch feed | 303C | 1.2 | 109 | 10.9 | 8 | 0.8527 | 0.69 |   |
| E4 | Strobes | Branch return | 304C | 1.2 | 109 | 10.9 |   |   |   |   |
| E4 | Strobes | Common return, E3 + E4 | 304A | 2.4 | 233.5 | 46.7 | R80 = R20 x (1 + 0.00393 x 60) = R20 x 1.2358 |   |   |   |
| B1 | Sensor supply | Common feed, B1 + B2 + B3 | 105A | 0.06 | 128 | 0.64 | S1 is worked over switch wire 110 and ground wires 106E and 106A. |   |   |   |
| B1 | Sensor supply | Branch feed | 105B | 0.02 | 104.5 | 0.1742 | Signal and sync wires carry no drop limit (90-4410-DL) and are not worked. |   |   |   |
| B1 | Sensor supply | Branch return | 106B | 0.02 | 104.5 | 0.1742 |   |   |   |   |
| B1 | Sensor supply | Common return, B1 + B2 + B3 + S1 | 106A | 0.065 | 128 | 0.6933 |   |   |   |   |
| B2 | Sensor supply | Common feed, B1 + B2 + B3 | 105A | 0.06 | 128 | 0.64 |   |   |   |   |
| B2 | Sensor supply | Branch feed | 105C | 0.02 | 200.5 | 0.3342 |   |   |   |   |
| B2 | Sensor supply | Branch return | 106C | 0.02 | 200.5 | 0.3342 |   |   |   |   |
| B2 | Sensor supply | Common return, B1 + B2 + B3 + S1 | 106A | 0.065 | 128 | 0.6933 |   |   |   |   |
| B3 | Sensor supply | Common feed, B1 + B2 + B3 | 105A | 0.06 | 128 | 0.64 |   |   |   |   |
| B3 | Sensor supply | Branch feed | 105D | 0.02 | 45 | 0.075 |   |   |   |   |
| B3 | Sensor supply | Branch return | 106D | 0.02 | 45 | 0.075 |   |   |   |   |
| B3 | Sensor supply | Common return, B1 + B2 + B3 + S1 | 106A | 0.065 | 128 | 0.6933 |   |   |   |   |
| S1 | Sensor supply | Switch wire | 110 | 0.005 | 106.5 | 0.0444 |   |   |   |   |
| S1 | Sensor supply | Branch return | 106E | 0.005 | 92.5 | 0.0385 |   |   |   |   |
| S1 | Sensor supply | Common return, B1 + B2 + B3 + S1 | 106A | 0.065 | 128 | 0.6933 |   |   |   |   |

**Sheet: Wire-segment matrix**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wire to segment matrix (supports A and B) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 = wire passes through the segment. Row totals give wire lengths in B. Column totals give wire count and bundle diameter in A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Segment | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| From | N1 | N1 | N1 | N1 | N2 | N2 | N2 | N3 | N3 | N3 | N4 | N4 | N4 | N4 | N5 |
| To | P1 | P2 | P3 | N2 | M1 | S1 | N3 | M2 | B3 | N4 | B1 | Y1 | Y2 | N5 | E2 |
| Length (in) | 26 | 23 | 26 | 43.5 | 25 | 34 | 56 | 29 | 42.5 | 68 | 34 | 32 | 28 | 37.5 | 32 |
| 101 | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   | 1 |   |   |   |
| 102 | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   | 1 |   |   |   |
| 103 | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   |   |
| 104 | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   |   |
| 105A | 1 |   |   | 1 |   |   | 1 |   |   |   |   |   |   |   |   |
| 105B |   |   |   |   |   |   |   |   |   | 1 | 1 |   |   |   |   |
| 105C |   |   |   |   |   |   |   |   |   | 1 |   |   |   | 1 |   |
| 105D |   |   |   |   |   |   |   |   | 1 |   |   |   |   |   |   |
| 106A | 1 |   |   | 1 |   |   | 1 |   |   |   |   |   |   |   |   |
| 106B |   |   |   |   |   |   |   |   |   | 1 | 1 |   |   |   |   |
| 106C |   |   |   |   |   |   |   |   |   | 1 |   |   |   | 1 |   |
| 106D |   |   |   |   |   |   |   |   | 1 |   |   |   |   |   |   |
| 106E |   |   |   |   |   | 1 | 1 |   |   |   |   |   |   |   |   |
| 107 | 1 |   |   | 1 |   |   | 1 |   |   | 1 | 1 |   |   |   |   |
| 108 | 1 |   |   | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 109 | 1 |   |   | 1 |   |   | 1 |   | 1 |   |   |   |   |   |   |
| 110 | 1 |   |   | 1 |   | 1 |   |   |   |   |   |   |   |   |   |
| 201 |   | 1 |   | 1 |   |   | 1 | 1 |   |   |   |   |   |   |   |
| 202 |   | 1 |   | 1 |   |   | 1 | 1 |   |   |   |   |   |   |   |
| 203 |   | 1 |   | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| 204 |   | 1 |   | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
| 301A |   |   | 1 | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 301B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 301C |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| 302A |   |   | 1 | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 302B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 302C |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| 303A |   |   | 1 | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 303B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 303C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 304A |   |   | 1 | 1 |   |   | 1 |   |   | 1 |   |   |   | 1 |   |
| 304B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 304C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 305 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wires | 10 | 4 | 4 | 18 | 2 | 2 | 16 | 2 | 3 | 14 | 3 | 2 | 2 | 7 | 2 |
| OD sq sum | 0.1014 | 0.0931 | 0.0513 | 0.2458 | 0.0386 | 0.0188 | 0.2071 | 0.0544 | 0.0282 | 0.1527 | 0.0282 | 0.0225 | 0.0225 | 0.0795 | 0.0288 |

… (more columns in the original file)

**Sheet: Ref Customer**

| Fulton Interconnect Co.   Harness data sheet 90-4420   Rear harness W2, KV-9 V-box spreader |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Reference: customer data as received |   |   |   |   |   |   |   |   |   |   |   |
| 90-4410 Rev C, 90-4410-DL Rev C, 90-4415 Rev B |   |   |   |   |   |   |   |   |   |   |   |
| Harness points, 90-4415 sheet 3 (in) |   |   |   |   |   | W2 loads, 90-4410-DL |   |   |   |   |   |
| Point | Location | X | Y | Z | Routed from | Ref | Device | Supply (V) | Rated load (A) | Circuit protection (A) | Max drop in W2 (V) |
| P1 | Bulkhead, controls | 0 | -20 | 30 | N1 | Y1 | Conveyor valve coil, proportional | 12 | 1.5 | 3 | 0.36 |
| P2 | Bulkhead, power | 0 | -16 | 30 | N1 | Y2 | Spinner valve coil, proportional | 12 | 1.5 | 3 | 0.36 |
| P3 | Bulkhead, lighting | 0 | -12 | 30 | N1 | B1 | Conveyor speed sensor, Hall | 8 | 0.02 | 0.5 | 0.16 |
| N1 | Breakout behind bulkhead | 6 | -16 | 18 | - | B2 | Spinner speed sensor, Hall | 8 | 0.02 | 0.5 | 0.16 |
| N2 | Breakout, pre-wet | 30 | -34 | 18 | N1 | B3 | Hopper low sensor, inductive paddle | 8 | 0.02 | 0.5 | 0.16 |
| M1 | Pre-wet pump | 30 | -44 | 8 | N2 | S1 | Tank low level float switch | 8 | 0.005 | 0.5 | 0.16 |
| S1 | Tank low float switch | 42 | -44 | 26 | N2 | M1 | Pre-wet pump, 12 V diaphragm | 12 | 9 | 15 | 0.6 |
| N3 | Breakout, mid hopper | 84 | -34 | 18 | N2 | M2 | Hopper vibrator, 12 V | 12 | 14 | 25 | 0.6 |
| M2 | Vibrator | 84 | -22 | 30 | N3 | E1 | Spinner work light, LED | 12 | 2.2 | 10 | 0.72 |
| B3 | Hopper low sensor | 96 | -34 | 44 | N3 | E2 | Hopper work light, LED | 12 | 2.2 | 10 | 0.72 |
| N4 | Breakout, rear left sill | 150 | -34 | 18 | N3 | E3 | Strobe, amber, LH | 12 | 1.2 | 10 | 0.72 |
| B1 | Conveyor speed sensor | 158 | -20 | 10 | N4 | E4 | Strobe, amber, RH | 12 | 1.2 | 10 | 0.72 |
| Y1 | Conveyor valve | 140 | -28 | 6 | N4 |   |   |   |   |   |   |
| Y2 | Spinner valve | 144 | -28 | 6 | N4 | Routing limits, 90-4415 sheet 3 |   |   |   |   |   |
| N5 | Breakout, rear left post | 164 | -34 | 40 | N4 | Note | Limit | Value (in) |   |   |   |
| E2 | Hopper work light | 160 | -30 | 60 | N5 | 3 | Trunk slack N1 to N4, max | 12 |   |   |   |
| E3 | Strobe LH | 164 | -40 | 66 | N5 | 4 | Grommet bore, run N5 to N6 | 0.875 |   |   |   |
| N6 | Breakout, rear header | 164 | 0 | 40 | N5 |   |   |   |   |   |   |
| B2 | Spinner speed sensor | 176 | 4 | 4 | N6 |   |   |   |   |   |   |
| E1 | Spinner work light | 170 | 8 | 22 | N6 |   |   |   |   |   |   |
| E4 | Strobe RH | 164 | 40 | 66 | N6 |   |   |   |   |   |   |
| Splice locations, 90-4415 sheet 3 |   |   |   |   |   |   |   |   |   |   |   |
| Splice | Function | At node |   |   |   |   |   |   |   |   |   |
| SP1 | Work light feed | N5 |   |   |   |   |   |   |   |   |   |
| SP2 | Work light return | N5 |   |   |   |   |   |   |   |   |   |
| SP3 | Strobe feed | N5 |   |   |   |   |   |   |   |   |   |
| SP4 | Strobe return | N5 |   |   |   |   |   |   |   |   |   |
| SP5 | Sensor +8V | N3 |   |   |   |   |   |   |   |   |   |
| SP6 | Sensor ground | N3 |   |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Ref Standard)
