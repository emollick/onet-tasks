# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Thornbrake\_PV2\_Circuit\_Currents.xlsx

[Open the file](output/Thornbrake_PV2_Circuit_Currents.xlsx) · Excel workbook, 85 KB

**Sheet: Summary**

| Thornbrake WRF PV Phase 2: circuit current check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Design reviewed: 90% set, Rev B, 17 April 2026. Code: NEC 2020. Pull plan: week of 18 May 2026. |   |   |   |   |   |   |
| Circuits on Schedule Rev B | 163 |   |   |   |   |   |
| Dc circuits where the drawn wire does not carry | 76 |   |   |   |   |   |
| Ac circuits where the drawn wire or cable does not carry | 3 |   |   |   |   |   |
| Inverter dc inputs over their limit | 16 of 28 |   |   |   |   |   |
| Added to the schedule: Phase 1 inverters | P1-A, P1-B |   |   |   |   |   |
| What does not carry |   |   |   |   |   |   |
| Where | Max current, A | Needs to be good for, A | Is good for, A | Test that fails | Raceway | What I would do |
| GM-1 harness legs, 48 strings | 15.14 | 55.14 | 52.8 | 690.8(D), and module 30 A fuse limit | Free air | Harness with a fuse in each positive leg, 30 A or less. Hold all 48 harnesses. |
| GM-2 strings, 12 to a pipe (24 strings) | 21.0875 | 21.0875 | 19.2 | 690.8(B)(2), heat and count | C-21, 22, 24, 25 | Rerun the simulation letter on the white liner. Keeps the 10 AWG if it comes in at 19.2 A or less. |
| INV-2 and INV-3 trackers (16) | 42.175 | 42.175 | 40 | SR-125 tracker limit | C-21 to C-26 | Same rerun. Works at 20.0 A per string or less. |
| RF strings S4-01 to S4-04 | 17.425 | 17.425 | 16.24 | 690.8(B)(2), roof heat | C-31 | Pull 10 AWG XHHW-2, same as C-32. |
| A-4, INV-4 output | 165.4 | 206.75 | 175 | 690.8(B)(1), continuous duty | C-44 | 4/0 Cu with a 4 AWG ground. Breaker to suit 206.8 A. |
| F-1, feeder with Phase 1 on it | 1172.2 | 1465.25 | 1340 | 690.8(B)(1), continuous duty | C-47A–D | 100%-rated 1200 A gear and the wire as drawn, or 4 x 500 kcmil Cu. |
| P1-A and P1-B | 79.4 | 99.25 | 90 | 240.4(B): wire passes, its breaker does not | C-46 | 2 AWG Cu. Good-for figure is the largest breaker 3 AWG allows here. |
| MB-1 trunk cable, 14 micros | 16.4545 | 20.5681 | 20 | Cut sheet, 20 A | On the roof | Move one micro to MB-2, 13 and 13. The wire in C-61 is fine. |
| Currents to correct on the 100% set |   |   |   |   |   |   |
| Circuit | Schedule Rev B, A | Correct, A | 125% of correct, A | Drawn wire carries? | Raceway | Why |
| S2-01 to S3-16 | 15.14 | 21.0875 | 26.3594 | 8 strings yes, 24 no | C-21 to C-26 | White liner, not grass |
| S5-01 to S5-08 | 17.43 | 15 | 18.75 | YES | C-52, C-53 | Optimizer output rating |
| O5-1 to O5-4 | 34.85 | 30 | 37.5 | YES | C-51 | Two optimizer strings |
| A-2, A-3 | 150.4 | 165.4 | 206.75 | YES | C-42, C-43 | Maximum continuous, not rated |
| A-4 | 120.3 | 165.4 | 206.75 | NO | C-44 | Set-point is not a rating |
| P1-A, P1-B | not listed | 79.4 | 99.25 | YES | C-46 | RFI-09, nameplate |
| F-1 | 938.3 | 1172.2 | 1465.25 | NO | C-47A–D | Corrected inverters plus Phase 1 |
| MB-1 | 15.4 | 16.4545 | 20.5681 | Homerun yes, trunk no | C-61 | 14 units do not balance |
| MF-1 | 28.5 | 29.6181 | 37.0226 | YES | C-62 | Same |
| Everything else carries as drawn |   |   |   |   |   |   |
| GM-1 trunks, homeruns and combiner outputs; GM-2 strings in C-23 and C-26; RF strings in C-32 and C-33; all carport dc; A-1, A-2, A-3, A-5; MB-2 and MF-1. |   |   |   |   |   |   |
| Two ground conductors are small for the job: C-15/C-16 need 2 AWG Cu (3 drawn), C-41 needs 1 AWG Cu (2 drawn). See Conduits. |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| Current basis | Where each string and inverter current comes from; microinverter phase math; checks on the letter |   |   |   |   |   |
| DC circuits / AC circuits | One row per circuit, both ampacity tests |   |   |   |   |   |
| Equipment | Inverter inputs, buses, breakers and fuses |   |   |   |   |   |
| Conduits | Heat, conductor count, grounds, fill, and the pull or hold call for each pipe |   |   |   |   |   |
| Fixes | Each proposed change run through the same tests |   |   |   |   |   |
| NEC tables | Code values behind the lookups |   |   |   |   |   |
| Sources and open items | Assumptions and what is still needed, by name |   |   |   |   |   |

**Sheet: Current basis**

| Where each current comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| NEC 2020, 690.8(A). Blue values are typed in from the document named in the Source column. Black values are calculated. |   |   |   |   |   |   |   |
| 1. Current per string or per inverter |   |   |   |   |   |   |   |
| Key | What it is | Rated current, A | Multiplier | Max current, A | Code | Source | Why this value |
| GM-1 | One string, ground mount on grass | 15.14 | 1 | 15.14 | 690.8(A)(1)(a)(2) | COE letter 26-0417-L2, Table 2, April | Simulated current, rear side included. The letter used grass at albedo 0.20, and GM-1 is on maintained grass (E-001 note 12). Accepted by the City, RFI-03. |
| GM-2 | One string, Lagoon 2 cap | 16.87 | 1.25 | 21.0875 | 690.8(A)(1)(a)(1) | Halden datasheet, BSI table; manual 6.2 | Cap is bare white liner, reflectance 0.71 new, 0.58 weathered (Medina memo, 28 Apr). Above 0.30 the manual requires the BSI current. The letter used grass, so it does not cover this array. |
| RF | One string, Blower roof | 13.94 | 1.25 | 17.425 | 690.8(A)(1)(a)(1) | Halden datasheet, STC table; manual 6.2 | Frame is 5 in. (127 mm) off the roof and parallel, with a skirt (3/E-501). Manual says STC up to 150 mm. |
| CP-mod | Carport modules, up to the optimizer | 15.26 | 1.25 | 19.075 | 690.8(A)(1)(a)(1) | Halden datasheet, BNPI table; manual 6.2 | Canopy is open underneath over asphalt, albedo under 0.30. |
| CP | One optimizer string, carport | 15 | 1 | 15 | 690.8(A)(1)(c) | Helion HC-P1100 cut sheet | Past the optimizer the string carries the optimizer output rating, not the module current. |
| ADM-mod | Admin module, into the micro | 13.8 | 1.25 | 17.25 | 690.8(A)(1)(a)(1) | E-001 design basis, HT-430M | Monofacial, flush. |
| INV-1 | MX-350 output | 421 | 1 | 421 | 690.8(A)(1)(e) | Meridian MX-350 cut sheet | Maximum continuous output current. |
| SR-125 | SR-125 output (INV-2, 3 and 4) | 165.4 | 1 | 165.4 | 690.8(A)(1)(e) | Meridian SR-125 cut sheet | Maximum continuous output current, not the 150.4 A rated figure. INV-4 is the same: the 100 kW set-point is a software limit on kW. It does not change the output rating, and the unit can still put out 137.5 kVA. |
| INV-5 | HC-80 output | 96.2 | 1 | 96.2 | 690.8(A)(1)(e) | Helion HC-80 cut sheet | Maximum continuous output current. |
| P1 | Phase 1 inverter output (P1-A, P1-B) | 79.4 | 1 | 79.4 | 690.8(A)(1)(e) | P1-A nameplate photo | Maximum continuous output current, not the 72.2 A rated figure. P1-B is taken as identical (Marisol, 5 May email thread). |
| ML-395 | One microinverter output | 1.9 | 1 | 1.9 | 690.8(A)(1)(e) | Lumen ML-395 cut sheet | Connected line to line at 208 V. |
| 2. Microinverter line currents |   |   |   |   |   |   |   |
| Circuit | Units | On A-B | On B-C | On C-A | Line A, A | Line B, A | Line C, A |
| MB-1 | 14 | 5 | 5 | 4 | 14.8395 | 16.4545 | 14.8395 |
| MB-2 | 12 | 4 | 4 | 4 | 13.1636 | 13.1636 | 13.1636 |
| MF-1 | 26 | 9 | 9 | 8 | 27.9887 | 29.6181 | 27.9887 |
| 13-unit branch (fix) | 13 | 5 | 4 | 4 | 14.8395 | 14.8395 | 13.1636 |
| MF-1 with 13 + 13 (fix) | 26 | 10 | 8 | 8 | 29.6789 | 29.6789 | 26.3272 |
| Units rotate A-B, B-C, C-A from the junction box (E-103 note 3). With 14 units two phase pairs carry 5 and one carries 4, so the line between the two full pairs sits above the even-split average of 15.4 A. No phase order fixes 14. |   |   |   |   |   |   |   |
| 3. Checks on the simulation letter (26-0417-L2) |   |   |   |   |   |   |   |
| Check |   | Value | Limit | OK? | Code | Source | Note |
| GM-1: not below 70% of 1.25 x BNPI Isc |   | 15.14 | 13.3525 | YES | 690.8(A)(1)(a)(2) | Letter page 2; datasheet | Same check as Abebe's. Agrees. |
| GM-1: letter math, April |   | 15.1374 | 15.14 | YES |   | Letter Table 2 | 13.94 A x (front + 0.70 x rear) / 1000. Agrees. |
| GM-2: ground in the letter vs. as built (albedo) |   | 0.71 | 0.2 | NO |   | Letter Table 1; Medina memo | Cover soil and sod were deleted on 11 March. The letter is dated 9 April and still has turf for both arrays. |
| GM-2: rough current if the letter is rerun on the liner |   | 17.5511 | 19.2 | LIKELY |   | My scaling of Letter Table 2, April | ESTIMATE ONLY, not for design. Scales the April rear irradiance by 0.71/0.20. Limit is what the 10 AWG in C-21, 22, 24 and 25 is good for. |
| GM-2: lowest value a rerun may use |   | 14.7613 | 20 | YES | 690.8(A)(1)(a)(2) | 70% floor; SR-125 cut sheet | Limit is half the 40 A tracker rating (two strings per tracker). |

**Sheet: DC circuits**

| DC circuits: every circuit on Schedule Rev B, plus four runs it leaves off |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two tests, both have to pass: TEST 1 is 125% of maximum against the 75°C column. TEST 2 is maximum current against the 90°C column after heat and conductor count. Blue is typed in, black is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Array or system | From | To | Type | Strings in parallel | Max current each, A | Max current, A<br>690.8(A) | Schedule Rev B, A | Change from schedule, A | Conductor as drawn | Insulation | Table size | Sets | Raceway | TEST 1<br>Needed: 125% for continuous duty, A<br>690.8(B)(1) |
| CB1-H01a | GM-1 | String 01 | Harness Y, H01 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H01b | GM-1 | String 02 | Harness Y, H01 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H02a | GM-1 | String 03 | Harness Y, H02 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H02b | GM-1 | String 04 | Harness Y, H02 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H03a | GM-1 | String 05 | Harness Y, H03 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H03b | GM-1 | String 06 | Harness Y, H03 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H04a | GM-1 | String 07 | Harness Y, H04 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H04b | GM-1 | String 08 | Harness Y, H04 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H05a | GM-1 | String 09 | Harness Y, H05 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H05b | GM-1 | String 10 | Harness Y, H05 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H06a | GM-1 | String 11 | Harness Y, H06 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H06b | GM-1 | String 12 | Harness Y, H06 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H07a | GM-1 | String 13 | Harness Y, H07 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H07b | GM-1 | String 14 | Harness Y, H07 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H08a | GM-1 | String 15 | Harness Y, H08 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H08b | GM-1 | String 16 | Harness Y, H08 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H09a | GM-1 | String 17 | Harness Y, H09 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H09b | GM-1 | String 18 | Harness Y, H09 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H10a | GM-1 | String 19 | Harness Y, H10 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H10b | GM-1 | String 20 | Harness Y, H10 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H11a | GM-1 | String 21 | Harness Y, H11 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H11b | GM-1 | String 22 | Harness Y, H11 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H12a | GM-1 | String 23 | Harness Y, H12 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H12b | GM-1 | String 24 | Harness Y, H12 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB1-H01T | GM-1 | Harness Y, H01 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H02T | GM-1 | Harness Y, H02 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H03T | GM-1 | Harness Y, H03 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H04T | GM-1 | Harness Y, H04 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H05T | GM-1 | Harness Y, H05 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H06T | GM-1 | Harness Y, H06 | JB-1A (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H07T | GM-1 | Harness Y, H07 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H08T | GM-1 | Harness Y, H08 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H09T | GM-1 | Harness Y, H09 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H10T | GM-1 | Harness Y, H10 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H11T | GM-1 | Harness Y, H11 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H12T | GM-1 | Harness Y, H12 | JB-1B (CB-1 side) | Harness trunk | 2 | 15.14 | 30.28 | 30.28 | same | 8 AWG Cu | PV wire | 8 Cu | 1 | Free air | 37.85 |
| CB1-H01R | GM-1 | JB-1A | CB-1 pos. 1 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H02R | GM-1 | JB-1A | CB-1 pos. 2 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H03R | GM-1 | JB-1A | CB-1 pos. 3 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H04R | GM-1 | JB-1A | CB-1 pos. 4 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H05R | GM-1 | JB-1A | CB-1 pos. 5 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H06R | GM-1 | JB-1A | CB-1 pos. 6 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-11 | 37.85 |
| CB1-H07R | GM-1 | JB-1B | CB-1 pos. 7 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-H08R | GM-1 | JB-1B | CB-1 pos. 8 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-H09R | GM-1 | JB-1B | CB-1 pos. 9 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-H10R | GM-1 | JB-1B | CB-1 pos. 10 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-H11R | GM-1 | JB-1B | CB-1 pos. 11 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-H12R | GM-1 | JB-1B | CB-1 pos. 12 | Trunk homerun | 2 | 15.14 | 30.28 | 30.28 | same | 6 AWG Cu | XHHW-2 | 6 Cu | 1 | C-12 | 37.85 |
| CB1-OUT | GM-1 | CB-1 | INV-1 DC input 1 | Combiner output | 24 | 15.14 | 363.36 | 363.4 | same | 2 sets 350 kcmil Al | XHHW-2 | 350 Al | 2 | C-15A/B | 454.2 |
| CB2-H01a | GM-1 | String 25 | Harness Y, H01 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H01b | GM-1 | String 26 | Harness Y, H01 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H02a | GM-1 | String 27 | Harness Y, H02 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H02b | GM-1 | String 28 | Harness Y, H02 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H03a | GM-1 | String 29 | Harness Y, H03 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H03b | GM-1 | String 30 | Harness Y, H03 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H04a | GM-1 | String 31 | Harness Y, H04 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |
| CB2-H04b | GM-1 | String 32 | Harness Y, H04 | Harness leg | 1 | 15.14 | 15.14 | 15.14 | same | 10 AWG Cu | PV wire | 10 Cu | 1 | Free air | 18.925 |

… (102 more rows and more columns in the original file)

**Sheet: AC circuits**

| AC circuits: every circuit on Schedule Rev B, plus the two Phase 1 inverters moving to ACP-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two tests, both have to pass: TEST 1 is 125% of maximum against the 75°C column. TEST 2 is maximum current against the 90°C column after heat and conductor count. Blue is typed in, black is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Array or system | From | To | Type | Units or sources | Max current each, A | Max current, A<br>690.8(A) | Schedule Rev B, A | Change from schedule, A | Conductor as drawn | Insulation | Table size | Sets | Raceway | TEST 1<br>Needed: 125% for continuous duty, A<br>690.8(B)(1) |
| A-1 | 480 V 3Ø | INV-1 | ACP-1 pos. 1 | Inverter output | 1 | 421 | 421 | 421 | same | 2 sets 300 kcmil Cu | THWN-2 | 300 Cu | 2 | C-41A/B | 526.25 |
| A-2 | 480 V 3Ø | INV-2 | ACP-1 pos. 2 | Inverter output | 1 | 165.4 | 165.4 | 150.4 | 15 | 300 kcmil Al | XHHW-2 | 300 Al | 1 | C-42 | 206.75 |
| A-3 | 480 V 3Ø | INV-3 | ACP-1 pos. 3 | Inverter output | 1 | 165.4 | 165.4 | 150.4 | 15 | 300 kcmil Al | XHHW-2 | 300 Al | 1 | C-43 | 206.75 |
| A-4 | 480 V 3Ø | INV-4 | ACP-1 pos. 4 | Inverter output | 1 | 165.4 | 165.4 | 120.3 | 45.1 | 2/0 AWG Cu | THWN-2 | 2/0 Cu | 1 | C-44 | 206.75 |
| A-5 | 480 V 3Ø | INV-5 | ACP-1 pos. 5 | Inverter output | 1 | 96.2 | 96.2 | 96.2 | same | 1 AWG Cu | THWN-2 | 1 Cu | 1 | C-45 | 120.25 |
| P1-A | 480 V 3Ø | Phase 1 inverter P1-A | ACP-1 pos. 6 | Inverter output | 1 | 79.4 | 79.4 |   | not listed | 3 AWG Cu | THWN-2 | 3 Cu | 1 | C-46 | 99.25 |
| P1-B | 480 V 3Ø | Phase 1 inverter P1-B | ACP-1 pos. 7 | Inverter output | 1 | 79.4 | 79.4 |   | not listed | 3 AWG Cu | THWN-2 | 3 Cu | 1 | C-46 | 99.25 |
| F-1 | 480 V 3Ø | ACP-1 | SWBD-1 cubicle 6 | PV feeder | 7 | – | 1172.2 | 938.3 | 233.9 | 4 sets 400 kcmil Cu | XHHW-2 | 400 Cu | 4 | C-47A–D | 1465.25 |
| F-1 without Phase 1 | 480 V 3Ø | ACP-1 | SWBD-1 cubicle 6 | For comparison only | 5 | – | 1013.4 | 938.3 | 75.1 | 4 sets 400 kcmil Cu | XHHW-2 | 400 Cu | 4 | C-47A–D | 1266.75 |
| MB-1 homerun | 208 V 3Ø | JB-6A | MP-1 pos. 1 | Micro branch | 14 | 1.9 | 16.4545 | 15.4 | 1.0545 | 10 AWG Cu | THWN-2 | 10 Cu | 1 | C-61 | 20.5681 |
| MB-2 homerun | 208 V 3Ø | JB-6B | MP-1 pos. 2 | Micro branch | 12 | 1.9 | 13.1636 | 13.2 | same | 10 AWG Cu | THWN-2 | 10 Cu | 1 | C-61 | 16.4545 |
| MF-1 | 208 V 3Ø | MP-1 | SWBD-ADM | Micro feeder | 26 | 1.9 | 29.6181 | 28.5 | 1.1181 | 8 AWG Cu | THWN-2 | 8 Cu | 1 | C-62 | 37.0226 |
| MB-1 trunk | 208 V 3Ø | Micros | JB-6A | Trunk cable | 14 | 1.9 | 16.4545 | 15.4 | 1.0545 | 12 AWG TC3-12 cable | TC-ER | 12 Cu | 1 | Free air | 20.5681 |
| MB-2 trunk | 208 V 3Ø | Micros | JB-6B | Trunk cable | 12 | 1.9 | 13.1636 | 13.2 | same | 12 AWG TC3-12 cable | TC-ER | 12 Cu | 1 | Free air | 16.4545 |

… (more columns in the original file)

**Sheet: Equipment**

| Equipment: inputs, buses and devices the circuits land on |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Device ratings are checked as drawn. Choosing them is Abebe's; the "needed" columns are the currents to use. |   |   |   |   |   |   |   |
| 1. Inverter dc inputs |   |   |   |   |   |   |   |
| Input | Circuits | Max current arriving, A | Equipment limit, A | Limit is | Used | OK? | Source and note |
| INV-1 DC 1 | CB1-OUT | 363.36 | 600 | Max short-circuit current per input | 0.6056 | YES | MX-350 cut sheet, note 1. Not affected by the 420 A operating figure. |
| INV-1 DC 2 | CB2-OUT | 363.36 | 600 | Max short-circuit current per input | 0.6056 | YES | MX-350 cut sheet, note 1. Not affected by the 420 A operating figure. |
| INV-2 MPPT 1 | S2-01, S2-02 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 2 | S2-03, S2-04 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 3 | S2-05, S2-06 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 4 | S2-07, S2-08 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 5 | S2-09, S2-10 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 6 | S2-11, S2-12 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 7 | S2-13, S2-14 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-2 MPPT 8 | S2-15, S2-16 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 1 | S3-01, S3-02 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 2 | S3-03, S3-04 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 3 | S3-05, S3-06 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 4 | S3-07, S3-08 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 5 | S3-09, S3-10 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 6 | S3-11, S3-12 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 7 | S3-13, S3-14 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-3 MPPT 8 | S3-15, S3-16 | 42.175 | 40 | Max short-circuit current per MPPT | 1.0544 | NO | SR-125 cut sheet, note 1. Going over voids the warranty and the listing. |
| INV-4 MPPT 1 | S4-01, S4-02 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-4 MPPT 2 | S4-03, S4-04 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-4 MPPT 3 | S4-05, S4-06 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-4 MPPT 4 | S4-07, S4-08 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-4 MPPT 5 | S4-09, S4-10 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-4 MPPT 6 | S4-11, S4-12 | 34.85 | 40 | Max short-circuit current per MPPT | 0.8712 | YES | SR-125 cut sheet, note 1. |
| INV-5 DC 1 | O5-1 | 30 | 40 | Max input current per input | 0.75 | YES | HC-80 cut sheet. |
| INV-5 DC 2 | O5-2 | 30 | 40 | Max input current per input | 0.75 | YES | HC-80 cut sheet. |
| INV-5 DC 3 | O5-3 | 30 | 40 | Max input current per input | 0.75 | YES | HC-80 cut sheet. |
| INV-5 DC 4 | O5-4 | 30 | 40 | Max input current per input | 0.75 | YES | HC-80 cut sheet. |
| 2. Modules, optimizers, micros, combiners, panels and switchboards |   |   |   |   |   |   |   |
| GM-1 modules on Y harness | CB1 and CB2 harness legs | 55.14 | 30 | Max series fuse, per module | 1.838 | NO | Datasheet; manual 6.5. A fault in one string can draw the 40 A fuse current plus its partner string back through the modules. |
| HC-P1100 optimizer | 88 at CP | 15.26 | 17 | Max module short-circuit current | 0.8976 | YES | Cut sheet rates the module Isc, so this compares the BNPI value the manual calls for, without the 1.25. With it the figure is 19.08 A. Abebe to get Helion to confirm the basis. |
| ML-395 microinverter | 26 at ADM | 17.25 | 20 | Max module short-circuit current | 0.8625 | YES | Cut sheet. Passes even with the 1.25 included. |
| CB-1, CB-2 output switch | CB1-OUT, CB2-OUT | 454.2 | 600 | Switch as drawn | 0.757 | YES | 125% of 363.4 A. No combiner cut sheet in the folder: bus and switch need to be good for this. |
| ACP-1 bus | A-1 to A-5, P1-A, P1-B | 1465.25 | 1600 | Bus as drawn | 0.9158 | YES | 125% of all sources. |
| ACP-1 bus, sum of breakers | Positions 1 to 7 | 1600 | 1600 | Bus as drawn | 1 | YES | 705.12(B)(3)(3), with A-4 at 225 A and Phase 1 at 100 A each. Right at the limit, so position 8 has to stay empty. |
| SWBD-1 | F-1 at cubicle 6 | 1465.25 | 4000 | Bus as drawn | 0.3663 | OPEN | Bus is big enough for the PV current by itself. The 705.12(B)(3) interconnection check is open: it needs the main and feeder breaker ratings, which are not on E-103. Use 1,465 A, not 1,173 A. |
| MP-1 bus | MB-1, MB-2 and the 40 A supply | 77.0226 | 100 | Bus as drawn | 0.7702 | YES | 705.12(B)(3)(1): 125% of the micros plus the device protecting the bus. |
| SWBD-ADM | MF-1 | 37.0226 | 600 | Bus as drawn | 0.0617 | OPEN | Own service. Bus is big enough for the PV current by itself. Main rating and breaker position are not shown, so the 705.12(B)(3) check is open. |
| WW-4 gutter, conductor count | C-31, C-32, C-33 | 26 | 30 | Conductors before derating | 0.8667 | YES | 376.22(B) and 366.23(A). 8 x 8 in. gutter, RFI-05. |
| 3. Breakers and fuses as drawn, against the correct current and the drawn wire |   |   |   |   |   |   |   |
| Device | Drawn, A | Needed at least, A<br>690.9(B) | Wire good for, A | Largest device that wire allows, A<br>240.4 | Big enough for the current? | Protects the wire? | Note |
| CB-1, CB-2 position fuses | 40 | 37.85 | 36 | 40 | YES | YES | Fine for the trunk and the homerun. Not fine for the 10 AWG legs upstream. |
| A-1 | 600 | 526.25 | 570 | 600 | YES | YES |   |
| A-2 | 225 | 206.75 | 230 | 250 | YES | YES |   |
| A-3 | 225 | 206.75 | 230 | 250 | YES | YES |   |
| A-4 | 175 | 206.75 | 175 | 175 | NO | YES | 175 A was picked from 120.3 A. |
| A-5 | 125 | 120.25 | 130 | 150 | YES | YES |   |
| P1-A (assumed size) | 100 | 99.25 | 88.32 | 90 | YES | NO | No breaker drawn. 100 A is the smallest standard size that covers 99.3 A, and it is one size too big for this wire with both circuits in one pipe. |
| P1-B (assumed size) | 100 | 99.25 | 88.32 | 90 | YES | NO | Same as P1-A. |
| F-1 | 1200 | 1465.25 | 1340 | 1340 | NO | YES | ACP-1 main. Short even without Phase 1 (1,267 A). A 1200 A breaker works only if it and its assembly are listed for 100% continuous duty. Cubicle 6 rating is not on E-103. |
| MB-1 | 20 | 20.5681 | 20 | 20 | NO | YES | Trunk cable limit is also 20 A. |
| MB-2 | 20 | 16.4545 | 20 | 20 | YES | YES |   |
| MF-1 | 40 | 37.0226 | 50 | 50 | YES | YES |   |

**Sheet: Conduits**

| Raceways: conditions, grounds and fill |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Heights, lengths and sun from Kai's conduit walk, 7 and 8 May. Everything else from Schedule Rev B and the RFI log. Blue is typed in, black is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raceway | Size and type | Where it runs | Circuits | Current-carrying conductors | Spares | Total counted | Length, ft | Base ambient, °C | In sun on a roof? | Lowest height, in. | Length at that height, ft | Insulation | Roof adder, °C | Design temp, °C | Temp factor |
| C-11 | 1-1/2 EMT | Rack piers, 18 to 24 in. up | CB1-H01R to H06R | 12 | 0 | 12 | 165 | 35 | N | 18 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-12 | 1-1/2 EMT | Rack piers | CB1-H07R to H12R | 12 | 0 | 12 | 142 | 35 | N | 18 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-13 | 1-1/2 EMT | Rack piers | CB2-H01R to H06R | 12 | 0 | 12 | 171 | 35 | N | 18 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-14 | 1-1/2 EMT | Rack piers | CB2-H07R to H12R | 12 | 0 | 12 | 148 | 35 | N | 18 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-15A/B | 2-1/2 PVC 40 (2) | Buried, 30 in. cover | CB1-OUT, one set each | 2 | 0 | 2 | 310 | 30 | N |   | 0 | XHHW-2 | 0 | 30 | 1 |
| C-16A/B | 2-1/2 PVC 40 (2) | Buried, 30 in. cover | CB2-OUT, one set each | 2 | 0 | 2 | 226 | 30 | N |   | 0 | XHHW-2 | 0 | 30 | 1 |
| C-21 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S2-01 to S2-06 | 12 | 0 | 12 | 184 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-22 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S2-07 to S2-12 | 12 | 0 | 12 | 160 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-23 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S2-13 to S2-16 | 8 | 0 | 8 | 137 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-24 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S3-01 to S3-06 | 12 | 0 | 12 | 192 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-25 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S3-07 to S3-12 | 12 | 0 | 12 | 166 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-26 | 1-1/4 RMC | Sleepers on Lagoon 2 liner | S3-13 to S3-16 | 8 | 0 | 8 | 141 | 35 | N | 3.5 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-31 | 1 EMT | Blower roof, on seam clamps | S4-01 to S4-04 | 8 | 0 | 8 | 118 | 35 | Y | 0.5 | 62 | THWN-2 | 33 | 68 | 0.58 |
| C-32 | 1 EMT | Blower roof, on seam clamps | S4-05 to S4-08 | 8 | 0 | 8 | 112 | 35 | Y | 0.5 | 58 | XHHW-2 | 0 | 35 | 0.96 |
| C-33 | 1 EMT | Blower roof, on blocks | S4-09 to S4-12 + spare pair | 8 | 2 | 10 | 128 | 35 | Y | 0.5 | 6 | THWN-2 | 0 | 35 | 0.96 |
| C-34 | 2 RMC nipple | West wall, shade | S4-01 to S4-12 + spare pair | 24 | 2 | 26 | 1.2 | 35 | N |   | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-41A/B | 2-1/2 EMT (2) | Equipment rack | A-1, one set each | 3 | 0 | 3 | 38 | 35 | N | 24 | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-42 | 2-1/2 RMC/PVC | Rack and below grade | A-2 | 3 | 0 | 3 | 205 | 35 | N | 24 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-43 | 2-1/2 RMC/PVC | Rack and below grade | A-3 | 3 | 0 | 3 | 231 | 35 | N | 24 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-44 | 2 EMT | Blower exterior wall | A-4 | 3 | 0 | 3 | 64 | 35 | N | 72 | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-45 | 1-1/2 EMT | Carport column, shade | A-5 | 3 | 0 | 3 | 52 | 35 | N | 96 | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-46 | 1-1/2 RMC | Route not drawn; taken as outdoors, off the roof | P1-A, P1-B | 6 | 0 | 6 |   | 35 | N |   | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-47A–D | 3 PVC 40 (4) | Duct bank, 36 in. cover | F-1, one set each | 3 | 0 | 3 | 84 | 30 | N |   | 0 | XHHW-2 | 0 | 30 | 1 |
| C-51 | 1-1/4 EMT | Under carport canopy | O5-1 to O5-4 | 8 | 0 | 8 | 74 | 35 | N | 108 | 0 | XHHW-2 | 0 | 35 | 0.96 |
| C-52 | 1 EMT | Under carport canopy | S5-01 to S5-04 | 8 | 0 | 8 | 96 | 35 | N | 108 | 0 | PV wire | 0 | 35 | 0.96 |
| C-53 | 1 EMT | Under carport canopy | S5-05 to S5-08 | 8 | 0 | 8 | 58 | 35 | N | 108 | 0 | PV wire | 0 | 35 | 0.96 |
| C-61 | 3/4 EMT | Admin roof, 6 in. blocks | MB-1, MB-2 homeruns | 6 | 0 | 6 | 88 | 35 | Y | 6 | 0 | THWN-2 | 0 | 35 | 0.96 |
| C-62 | 3/4 EMT | Admin electrical room | MF-1 | 3 | 0 | 3 | 26 | 35 | N |   | 0 | THWN-2 | 0 | 35 | 0.96 |
| Free air | None | Rack wire clips | Harnesses; GM-2 and RF rack runs | 1 | 0 | 1 |   | 35 | N |   | 0 | PV wire | 0 | 35 | 0.96 |

… (more columns in the original file)

**Sheet: Fixes**

| Proposed fixes, run through the same tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| These are recommendations for Abebe to accept or change. They show that the replacement carries before anyone buys wire. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Change | Max current, A | Needed, 125%, A | Wire | Sets | Good for at 75°C, A | Temp factor | Count factor | Good for in conditions, A | Carries? | Device needed at least, A | Largest device wire allows, A | Conductor area, in² | Fill limit, in² | Fits drawn pipe? |
| C-31 | XHHW-2 in place of THWN-2, conduit stays on the clamps | 17.425 | 21.7812 | 10 Cu | 1 | 35 | 0.96 | 0.7 | 26.88 | YES | no fuse | no fuse | 0.2155 | 0.346 | YES |
| C-31 alternative | Keep THWN-2, raise 62 ft onto blocks per 4/E-501 | 17.425 | 21.7812 | 10 Cu | 1 | 35 | 0.96 | 0.7 | 26.88 | YES | no fuse | no fuse | 0.1899 | 0.346 | YES |
| A-4 / C-44 | 4/0 AWG Cu THWN-2 with 4 AWG Cu ground | 165.4 | 206.75 | 4/0 Cu | 1 | 230 | 0.96 | 1 | 249.6 | YES | 206.75 | 250 | 1.0535 | 1.342 | YES |
| C-21, 22, 24, 25: rerun letter | Keep 10 AWG XHHW-2, rerun L2 with the white liner | 17.5511 | 21.9389 | 10 Cu | 1 | 35 | 0.96 | 0.5 | 19.2 | YES | no fuse | no fuse | 0.3127 | 0.61 | YES |
| C-21, 22, 24, 25: no rerun | 8 AWG XHHW-2 at the full BSI current | 21.0875 | 26.3594 | 8 Cu | 1 | 50 | 0.96 | 0.5 | 26.4 | YES | no fuse | no fuse | 0.5455 | 0.61 | YES |
| GM-1 harness legs | In-line fuse in each positive leg at the Y, 30 A maximum | 15.14 | 18.925 | 10 Cu | 1 | 50 | 0.96 | 1 | 52.8 | YES | 18.925 | 30 | n/a | n/a | n/a |
| F-1 option 1 | Keep 4 x 400 kcmil; 1200 A main and cubicle 6 breaker, with their assemblies, listed for 100% duty | 1172.2 | 1172.2 | 400 Cu | 4 | 1340 | 1 | 1 | 1520 | YES | 1172.2 | 1340 | 2.0025 | 2.907 | YES |
| F-1 option 2 | 4 x 500 kcmil Cu XHHW-2 with 4/0 Cu grounds, same pipes | 1172.2 | 1465.25 | 500 Cu | 4 | 1520 | 1 | 1 | 1720 | YES | 1465.25 | 1520 | 2.4189 | 2.907 | YES |
| C-46 | 2 AWG Cu THWN-2, both circuits in the same 1-1/2 in. RMC | 79.4 | 99.25 | 2 Cu | 1 | 115 | 0.96 | 0.8 | 99.84 | YES | 99.25 | 100 | 0.7314 | 0.829 | YES |
| MB-1, MB-2 trunks | Move one micro from MB-1 to MB-2: 13 and 13 | 14.8395 | 18.5493 | 12 Cu | 1 | 20 | 1 | 1 | 20 | YES | 18.5493 | 20 | n/a | n/a | n/a |
| MF-1 with 13 and 13 | No change to the wire | 29.6789 | 37.0987 | 8 Cu | 1 | 50 | 0.96 | 1 | 52.8 | YES | 37.0987 | 50 | 0.1309 | 0.213 | YES |

… (more columns in the original file)

**Sheet: NEC tables**

| NEC 2020 table values used |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every lookup in this workbook reads from here. Copper or aluminum, 30°C base. Entered from the 2020 NEC; the code is not in the project folder. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Size | 310.16<br>75°C | 310.16<br>90°C | 310.17 free air 75°C | 310.17 free air 90°C | Ch. 9 T5 area THWN-2, in² | Ch. 9 T5 area XHHW-2, in² | Ambient above °C | Factor, 90°C wire | Conductors in raceway, from | Factor | Standard device A, 240.6(A) | Device above, A | Copper ground, T250.122 |
| 12 Cu | 25 | 30 | 35 | 40 | 0.0133 | 0.0181 | 25.01 | 1 | 1 | 1 | 15 | 0 | 14 Cu |
| 10 Cu | 35 | 40 | 50 | 55 | 0.0211 | 0.0243 | 30.01 | 0.96 | 4 | 0.8 | 20 | 15.01 | 12 Cu |
| 8 Cu | 50 | 55 | 70 | 80 | 0.0366 | 0.0437 | 35.01 | 0.91 | 7 | 0.7 | 25 | 20.01 | 10 Cu |
| 6 Cu | 65 | 75 |   |   | 0.0507 | 0.059 | 40.01 | 0.87 | 10 | 0.5 | 30 | 60.01 | 8 Cu |
| 4 Cu | 85 | 95 |   |   | 0.0824 | 0.0814 | 45.01 | 0.82 | 21 | 0.45 | 35 | 100.01 | 6 Cu |
| 3 Cu | 100 | 115 |   |   | 0.0973 | 0.0962 | 50.01 | 0.76 | 31 | 0.4 | 40 | 200.01 | 4 Cu |
| 2 Cu | 115 | 130 |   |   | 0.1158 | 0.1146 | 55.01 | 0.71 | 41 | 0.35 | 45 | 300.01 | 3 Cu |
| 1 Cu | 130 | 145 |   |   | 0.1562 | 0.1534 | 60.01 | 0.65 | Table 310.15(C)(1). Spares count. |   | 50 | 400.01 | 2 Cu |
| 1/0 Cu | 150 | 170 |   |   | 0.1855 | 0.1825 | 65.01 | 0.58 |   |   | 60 | 500.01 | 1 Cu |
| 2/0 Cu | 175 | 195 |   |   | 0.2223 | 0.219 | 70.01 | 0.5 |   |   | 70 | 600.01 | 1/0 Cu |
| 3/0 Cu | 200 | 225 |   |   | 0.2679 | 0.2642 | Table 310.15(B)(1) |   |   |   | 80 | 800.01 | 2/0 Cu |
| 4/0 Cu | 230 | 260 |   |   | 0.3237 | 0.3197 |   |   |   |   | 90 | 1000.01 | 3/0 Cu |
| 300 Cu | 285 | 320 |   |   | 0.4608 | 0.4536 |   |   |   |   | 100 | 1200.01 | 4/0 Cu |
| 400 Cu | 335 | 380 |   |   | 0.5863 | 0.5782 |   |   |   |   | 110 |   |   |
| 500 Cu | 380 | 430 |   |   | 0.7073 | 0.6984 |   |   |   |   | 125 |   |   |
| 300 Al | 230 | 260 |   |   | 0.4608 | 0.4536 |   |   |   |   | 150 |   |   |
| 350 Al | 250 | 280 |   |   | 0.5242 | 0.5166 |   |   |   |   | 175 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 200 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 225 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 250 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 300 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 350 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 400 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 450 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 500 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 600 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 700 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 800 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 1000 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 1200 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 1600 |   |   |
|   |   |   |   |   |   |   |   |   |   |   | 2000 |   |   |

**Sheet: Sources and open items**

| Sources, assumptions and open items |   |   |
|---|---|---|
| Assumptions I made |   |   |
| Design temperatures | 35°C outdoors, 30°C below grade, from the E-001 design basis. 35°C used indoors as well. |   |
| Terminals | 75°C everywhere, E-001 note 3 and the cut sheets. |   |
| Lagoon 2 cap | Treated as ground, not as a roof. It makes no difference: the pipe is 3-1/2 in. up and the wire is XHHW-2. |   |
| GM-1 and GM-2 rack wire | Clipped apart in free air. If harness trunks end up bundled 12 together for more than 24 in., they are still good for 38.4 A against 30.3 A. |   |
| C-46 | Outdoors, off the roof, 8 AWG Cu ground. The route is not drawn. If it ends up less than 7/8 in. off a roof it has to be run again. |   |
| P1-B | Same model and nameplate as P1-A. Only the P1-A plate was photographed. |   |
| Phase 1 dc side | Not reviewed. The move changes the ac landing only. |   |
| Fill | NEC Chapter 9 Table 5 areas, THWN-2 ground in each pipe. Aluminum figured as standard stranding, which is on the safe side. |   |
| Spare conductors | Counted with the live ones, note to Table 310.15(C)(1). |   |
| NEC values | Typed in from the 2020 NEC on the NEC tables sheet. The code book is not in the project folder, so check them against yours if anything looks off. |   |
| Open items |   |   |
| Item | What is needed | Who |
| GM-2 current | Rerun letter L2 for GM-2 on the white liner, seal it, and get the City to accept it. RFI-03 accepted the letter with grass. | Abebe |
| INV-2 and INV-3 inputs | Settled by the same rerun if it comes in at 20.0 A per string or less. | Abebe |
| GM-1 harness | Fused-leg version of YH-2-10/8, or another way to hold each string to 30 A. | Abebe, Kai for lead time |
| Grounds in C-15, C-16 and C-41 | Confirm 2 AWG Cu in each of C-15A/B and C-16A/B, and 1 AWG Cu in each of C-41A/B. | Abebe |
| F-1 | Pick option 1 or 2 on the Fixes sheet. Both ends matter: ACP-1 main and SWBD-1 cubicle 6. | Abebe |
| SWBD-1 and SWBD-ADM interconnection | Main, feeder and cubicle 6 breaker ratings for the 705.12(B)(3) check. Not on E-103. | Abebe |
| HC-P1100 optimizer | Confirm with Helion that the 17 A limit is the module Isc before the 1.25 factor. | Abebe |
| CB-1 and CB-2 | No combiner cut sheet in the folder. Bus and switch need to be good for 454 A continuous. | Abebe |
| Dc wire voltage | Strings reach 963 V (E-001). THWN-2 and XHHW-2 are commonly printed 600 V. Every dc reel has to be marked 1000 V or more, 690.7. | Kai |
| PV wire in C-52 and C-53 | Measure the OD. Eight plus a ground fit 1 in. EMT at 0.227 in. or less. | Kai |
| Phase 1 existing wire | Confirm the existing 3 AWG runs are no more than three current-carrying conductors to a pipe, and read the P1-B plate. | Reggie's crew |
| Documents used |   |   |
| 01 E-sheets Rev B, 17 Apr 2026 | One-lines, design basis, details, device ratings |   |
| 02 Schedule Rev B | Circuits, conductors, raceways, design currents |   |
| 03, 04 Halden datasheet and manual | STC, BNPI and BSI currents; which one to use (6.2); 30 A series fuse limit (6.5) |   |
| 05 Equipment cut sheets | Inverter, optimizer, micro and trunk cable ratings |   |
| 06 COE letter 26-0417-L2 | Simulated string current and its inputs |   |
| 07 RFI log, 11 May 2026 | RFI-03, 05, 06, 07, 08, 09 |   |
| 08 Medina memo TB-2188-M-031 | Cap as built: exposed white liner |   |
| 09 Pull plan and conduit walk | Pull dates, heights, sun, lengths |   |
| 10, 11 Marisol's email and P1-A nameplate | Phase 1 move to ACP-1, 79.4 A |   |

## Thornbrake\_PV2\_Pull\_Memo.docx

[Open the file](output/Thornbrake_PV2_Pull_Memo.docx) · Word document, 39 KB

**To** Reggie Papadakis, Solar and Field Electrical Supervisor

**From** Lead PV Installer, Solar and Field Electrical

**Date** Thursday, May 14, 2026

**Subject** Thornbrake PV Phase 2: what Kai can pull, what waits, and why

**Kai can start Monday.** Of the 28 conduit runs on his plan, 20 can go and 8 wait. The GM-1 Y harnesses wait too. If Abebe OKs a wire swap by Friday, C-31 goes back on Monday’s list. The numbers behind all of this are in the workbook, Thornbrake_PV2_Circuit_Currents.xlsx.

**Kai, before any dc pull:** read the print on the reel. These strings run up to 963 V, so the wire has to be marked 1000 V or more. A lot of XHHW-2 and THWN-2 is marked 600 V.

#### Pull plan

| **Day**    | **Conduit**            | **Call**                  | **Why**                                                                                                                                       |
|------------|------------------------|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon 18** | C-32, C-33             | **Pull**                  | C-32 in XHHW-2, per RFI-07. C-33 is good with the spare pair and the 6 ft low spot.                                                           |
|            | C-34                   | **Pull**                  | Good for all 26 wires. Take C-32 and C-33 through now. The eight from C-31 follow later.                                                      |
|            | C-31                   | **Hold**                  | 62 ft sits 1/2 in. off the roof. THWN-2 is good for 16.2 A there and has to carry 17.4 A.                                                     |
|            | C-44                   | **Hold**                  | 2/0 is too small for INV-4. It needs 4/0.                                                                                                     |
| **Tue 19** | C-23, C-26             | **Pull, don’t land**      | The wire is good either way. The inverter inputs are not settled, so cap and coil the tails.                                                  |
|            | C-21, C-22, C-24, C-25 | **Hold**                  | The white liner raises the string current above what 10 AWG carries with 12 in a pipe.                                                        |
| **Wed 20** | C-11 to C-14           | **Pull**                  | Good as drawn.                                                                                                                                |
|            | GM-1 Y harnesses       | **Hold**                  | The legs need fuses. Hang none of the 48 yet.                                                                                                 |
| **Thu 21** | C-15A/B, C-16A/B       | **Pull, 2 AWG Cu ground** | The 350 Al is good. The 3 AWG ground drawn is a size small (690.45). Abebe to confirm.                                                        |
|            | C-41A/B                | **Pull, 1 AWG Cu ground** | The 300 Cu is good. The 2 AWG ground drawn is a size small (250.122). Abebe to confirm.                                                       |
|            | C-42, C-43             | **Pull**                  | The schedule current is low (150.4 A, should be 165.4 A), but the wire still carries.                                                         |
| **Fri 22** | C-47A–D                | **Hold**                  | The feeder is short once the Phase 1 inverters are on it.                                                                                     |
|            | C-46                   | **Hold**                  | Set the pipe Wednesday as planned. 3 AWG is too small for the breaker it needs.                                                               |
| **Tue 26** | C-45, C-51             | **Pull**                  | Good as drawn.                                                                                                                                |
|            | C-52, C-53             | **Pull, measure first**   | Current is fine. Eight PV wires plus the ground fit 1 in. EMT only if the wire is 0.227 in. OD or less. If it is fatter, stop and call Abebe. |
|            | C-61, C-62             | **Pull**                  | Good as drawn. MB-1 needs a change on the roof, not in the pipe.                                                                              |

#### What doesn’t carry, and what I’d do

1.  **GM-2 strings and the INV-2 and INV-3 inputs (C-21 to C-26).** Letter L2 figured 15.14 A a string over grass. Carlos’s April 28 memo says the soil and sod were deleted and bare white liner is the finished surface. For that, Halden’s manual (6.2) calls for 16.87 A x 1.25 = 21.1 A. Ten AWG with 12 in a pipe is good for 19.2 A, and two strings put 42.2 A on a 40 A tracker. Bigger wire alone won’t fix the trackers. **I’d have Abebe rerun the letter for GM-2 with the liner’s 0.71 reflectance and get the City to accept it.** At 19.2 A or less, everything stays as drawn. My rough scaling gives about 17.6 A, so I expect it to work, but that is not a number to pull on. If it doesn’t, we need 8 AWG in those four pipes and one string per tracker, which means more inverters.

2.  **GM-1 Y harnesses.** One 40 A fuse covers two strings, so each 10 AWG leg has to be good for 40 + 15.1 = 55.1 A (690.8(D)). It is good for 52.8 A. The module is also limited to a 30 A fuse, so heavier legs won’t fix it. **I’d order the harness with a fuse in each positive leg, right at the Y.** Each string needs at least 18.9 A, and 30 A is the ceiling. The homeruns and the 40 A fuses stay as they are.

3.  **C-31.** **Pull 10 AWG XHHW-2, same as C-32.** It is exempt from the roof heat adder (310.15(B)(2)) and good for 26.9 A. Raising the pipe onto 4 in. blocks also works.

4.  **C-44, INV-4 output.** The 100 kW set-point is a software limit. Code goes by the inverter’s output rating, 165.4 A, not 120.3 A. Continuous duty makes that 206.8 A, and 2/0 is good for 175 A. **I’d pull 4/0 Cu (230 A) with a 4 AWG ground.** It fits the pipe. The 175 A breaker is short too.

5.  **C-47, feeder F-1.** With the inverters at their full ratings and both Phase 1 units added, it carries 1,172 A, not 938 A. Continuous duty makes that 1,465 A, and the wire is good for 1,340 A. The 1200 A main is short even without Phase 1. **First check whether the 1200 A main in ACP-1 and the cubicle 6 breaker in SWBD-1, with their gear, are listed for 100% duty.** If so, the drawn wire is good. If not, pull four sets of 500 kcmil Cu with 4/0 grounds and a trip set near 1,500 A. Kai’s Friday morning slot in the Electrical Building needs a new date ahead of the June 13 tie-in.

6.  **C-46, Phase 1 inverters.** The nameplate says 79.4 A each, so each needs a 100 A breaker. With both circuits in one pipe, 3 AWG is good for 88.3 A and allows 90 A at most (240.4(B)). **I’d pull 2 AWG Cu.** It fits the same pipe. Keep the pipe at least 7/8 in. off any roof.

7.  **MB-1, Admin micros.** Fourteen units can’t split evenly over three phases. The worst line carries 16.5 A, or 20.6 A with continuous duty, on a 20 A trunk cable and breaker. **Move one micro to MB-2 so both have 13.** That brings it to 18.5 A.

#### Abebe, what we need from you

- **By Friday, May 15:** OK for XHHW-2 in C-31.

- **By Wednesday, May 20:** the larger grounds in C-15, C-16 and C-41. Without that, those pipes wait.

- **Before anyone orders:** the fused harness, 4/0 in C-44, 2 AWG in C-46, and which way to go on F-1.

- **To release the lagoon pipes:** the GM-2 rerun, accepted by the City. RFI-03 accepted the letter with grass in it.

- **For the 100% set:** the corrected currents on the workbook’s Summary sheet, and the SWBD-1 breaker ratings. They aren’t on E-103, so I couldn’t check the tie-in there (705.12(B)(3)). Use 1,465 A.

- **With Helion:** confirm the HC-P1100’s 17 A limit means the module’s own short-circuit current, 15.26 A here, before the 1.25 factor.
