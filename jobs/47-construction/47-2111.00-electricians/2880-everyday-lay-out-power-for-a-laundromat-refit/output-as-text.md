# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-1\_Circuit\_Workbook\_Job\_26-041.xlsx

[Open the file](output/E-1_Circuit_Workbook_Job_26-041.xlsx) · Excel workbook, 40 KB

**Sheet: Summary**

| Electrical Circuit Workbook: Summary |   |   |   |   |
|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |
| Result | LP-1 | LP-2 | MDP | Limit and source |
| Calculated load, highest phase (A) | 86.7233 | 107.65 | 190.308 | Below main: LP-1 200 A, LP-2 125 A, MDP 400 A |
| Calculated load, three-phase average (A) | 86.258 | 104.568 | 187.276 | For information |
| Main device (A) | 200 | 125 | 400 | Field survey, June 2 |
| Highest phase, % of main | 0.4336 | 0.8612 | 0.4758 | 100% maximum |
| Connected load, highest phase / average | 1.0139 | 1.0297 | 1.0129 | 110% maximum, Standard 6.3 |
| Open spaces | 14 | 11 | 2 | 10% minimum, Standard 6.2 |
| Open spaces, % | 0.3333 | 0.2037 | 0.5 | 10% minimum, Standard 6.2 |
| Highest branch circuit voltage drop | 0.024 | 0.0065 | n/a | 3% maximum, Standard 2.4 |
| Breaker interrupting rating (A) | 10000 | 10000 | See note 3 | 8,900 A available at MDP line terminals |
| Tabs |   |   |   |   |
| LP-1, LP-2, MDP: panel schedules |   |   |   |   |
| Conduit Schedule: feeder F-1 and homeruns HR-1 to HR-9, with conductors, ground, conduit, length and fill |   |   |   |   |
| Circuit Schedule: one line per new circuit, with length and voltage drop |   |   |   |   |
| Load Calc: LP-1, LP-2 and MDP |   |   |   |   |
| Equipment Data: full load amps and surveyed loads that feed every other tab |   |   |   |   |
| Assumptions and items to confirm |   |   |   |   |
| 1. Bulkhead B-1 stops 2'-0" short of the utility room partition. E-1 shows a closure section there, same frame and finish, so that HR-1 to HR-3 are not visible in the customer area. No machine moves. |   |   |   |   |
| 2. D-07 and D-08 need three-pole 15 A Class A GFCI bolt-on breakers for Square D NQ, 10 kAIC or better. Confirm availability before rough-in. |   |   |   |   |
| 3. The survey does not give the interrupting rating of the MDP position 2 breaker. Read the label in the field. It must be 8,900 A or more. |   |   |   |   |
| 4. LP-2's main breaker lugs must accept #1 copper at 75 °C. Check the panel label in the shop. |   |   |   |   |
| 5. Receptacles at FC-1 are placed at the quarter points of the 12'-6" counter. |   |   |   |   |
| 6. Washers are treated as non-continuous loads because they cycle. Standard 8.1 applies no continuous-load factor. |   |   |   |   |

**Sheet: LP-1**

| Panel Schedule LP-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Existing Square D NQ, 42 spaces, 225 A bus, 200 A main breaker, 208Y/120 V, 3 ph, 4 W, surface, 10 kAIC bolt-on. Location: utility room, east wall. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fed from MDP position 1, 200 A 3P, 4 #3/0 Cu + #6 Cu G in 2" EMT (existing). GFCI = Class A (5 mA) GFCI circuit breaker. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | Load served | New / exist. | Poles | Breaker (A) | Phase A VA | Phase B VA | Phase C VA | Phase A VA | Phase B VA | Phase C VA | Breaker (A) | Poles | New / exist. | Load served | Ckt |
| 1 | RTU-1 rooftop unit, 7-1/2 ton | E | 3 | 45 | 3470.57 |   |   | 1150 |   |   | 20 | 1 | E | LED lighting, laundry area | 2 |
| 3 |   |   |   |   |   | 3470.57 |   |   | 780 |   | 20 | 1 | E | LED lighting, utility, restroom, wall pack | 4 |
| 5 |   |   |   |   |   |   | 3470.57 |   |   | 1200 | 20 | 1 | E | Storefront sign | 6 |
| 7 | Night light, exit and emergency lights | E | 1 | 20 | 240 |   |   | 744 |   |   | 20 | 1 | E | WH-1 blower and controls | 8 |
| 9 | Hot water circulating pump, 1/6 HP | E | 1 | 20 |   | 528 |   |   | 500 |   | 20 | 1 | E | Restroom receptacle (GFCI) and exhaust fan | 10 |
| 11 | Camera recorder, router, alarm panel | E | 1 | 20 |   |   | 360 |   |   | 360 | 20 | 1 | E | Utility room receptacles (GFCI) | 12 |
| 13 | D-07  Stack dryer 50 lb x 2 (DG-50S-3) | N | 3 | 15 GFCI | 600.444 |   |   | 600.444 |   |   | 15 GFCI | 3 | N | D-08  Stack dryer 50 lb x 2 (DG-50S-3) | 14 |
| 15 |   |   |   |   |   | 600.444 |   |   | 600.444 |   |   |   |   |   | 16 |
| 17 |   |   |   |   |   |   | 600.444 |   |   | 600.444 |   |   |   |   | 18 |
| 19 | D-01  Stack dryer 30 lb x 2 (DG-30S-0) | N | 1 | 20 GFCI | 1248 |   |   | 1248 |   |   | 20 GFCI | 1 | N | D-04  Stack dryer 30 lb x 2 (DG-30S-0) | 20 |
| 21 | D-02  Stack dryer 30 lb x 2 (DG-30S-0) | N | 1 | 20 GFCI |   | 1248 |   |   | 1248 |   | 20 GFCI | 1 | N | D-05  Stack dryer 30 lb x 2 (DG-30S-0) | 22 |
| 23 | D-03  Stack dryer 30 lb x 2 (DG-30S-0) | N | 1 | 20 GFCI |   |   | 1248 |   |   | 1248 | 20 GFCI | 1 | N | D-06  Stack dryer 30 lb x 2 (DG-30S-0) | 24 |
| 25 | PK-1  Card kiosk (PK-10) | N | 1 | 20 GFCI | 240 |   |   |   |   |   |   |   |   | OPEN | 26 |
| 27 | CM-1  Bill changer (BC-200) | N | 1 | 20 GFCI |   | 420 |   |   | 360 |   | 20 | 1 | N | FC-1  Counter receptacles (2, GFCI) | 28 |
| 29 | SV-1  Soap vendor (SV-6) | N | 1 | 20 GFCI |   |   | 480 |   |   |   |   |   |   | OPEN | 30 |
| 31 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 32 |
| 33 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 34 |
| 35 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 36 |
| 37 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 38 |
| 39 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 40 |
| 41 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 42 |
|   | Side totals, VA |   |   |   | 5799.01 | 6267.01 | 6159.01 | 3742.44 | 3488.44 | 3408.44 |   |   |   |   |   |
|   | Phase totals, connected VA |   |   |   | 9541.46 | 9755.46 | 9567.46 |   |   |   | 28864.4 |   |   | Total connected VA |   |
|   | Connected amps (VA / 120) |   |   |   | 79.5121 | 81.2955 | 79.7288 |   |   |   | 1.0139 |   |   | Highest phase / average |   |
| Spaces in panel |   |   |   | 42 |   | Phases: circuits 1, 2 = A; 3, 4 = B; 5, 6 = C, and so on down. N = new (green), E = existing to remain. Old circuits 13 to 42 are removed before the new breakers go in. Every 120 V circuit has its own neutral. |   |   |   |   |   |   |   |   |   |
| Open spaces |   |   |   | 14 |   |   |   |   |   |   |   |   |   |   |   |
| Open, % (minimum 10%) |   |   |   | 0.3333 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: LP-2**

| Panel Schedule LP-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New Square D NQ, 54 spaces, 225 A bus, 125 A main breaker, 208Y/120 V, 3 ph, 4 W, NEMA 1 surface, 10 kAIC bolt-on. Location: utility room, south wall. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fed from MDP position 2, existing spare 125 A 3P, 4 #1 Cu + #6 Cu G in 1-1/2" EMT. Washers only. No GFCI breakers in this panel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ckt | Load served | New / exist. | Poles | Breaker (A) | Phase A VA | Phase B VA | Phase C VA | Phase A VA | Phase B VA | Phase C VA | Breaker (A) | Poles | New / exist. | Load served | Ckt |
| 1 | W-01  Washer 40 lb (MX-40-3) | N | 3 | 15 | 816.604 |   |   | 1152.85 |   |   | 20 | 3 | N | W-07  Washer 60 lb (MX-60-3) | 2 |
| 3 |   |   |   |   |   | 816.604 |   |   | 1152.85 |   |   |   |   |   | 4 |
| 5 |   |   |   |   |   |   | 816.604 |   |   | 1152.85 |   |   |   |   | 6 |
| 7 | W-02  Washer 40 lb (MX-40-3) | N | 3 | 15 | 816.604 |   |   | 1152.85 |   |   | 20 | 3 | N | W-08  Washer 60 lb (MX-60-3) | 8 |
| 9 |   |   |   |   |   | 816.604 |   |   | 1152.85 |   |   |   |   |   | 10 |
| 11 |   |   |   |   |   |   | 816.604 |   |   | 1152.85 |   |   |   |   | 12 |
| 13 | W-03  Washer 40 lb (MX-40-3) | N | 3 | 15 | 816.604 |   |   | 1705.26 |   |   | 30 | 3 | N | W-09  Washer 80 lb (MX-80-3) | 14 |
| 15 |   |   |   |   |   | 816.604 |   |   | 1705.26 |   |   |   |   |   | 16 |
| 17 |   |   |   |   |   |   | 816.604 |   |   | 1705.26 |   |   |   |   | 18 |
| 19 | W-04  Washer 40 lb (MX-40-3) | N | 3 | 15 | 816.604 |   |   | 540.8 |   |   | 15 | 2 | N | W-10  Washer 20 lb (MX-20-1) | 20 |
| 21 |   |   |   |   |   | 816.604 |   |   | 540.8 |   |   |   |   |   | 22 |
| 23 |   |   |   |   |   |   | 816.604 |   |   | 540.8 | 15 | 2 | N | W-11  Washer 20 lb (MX-20-1) | 24 |
| 25 | W-05  Washer 40 lb (MX-40-3) | N | 3 | 15 | 816.604 |   |   | 540.8 |   |   |   |   |   |   | 26 |
| 27 |   |   |   |   |   | 816.604 |   |   | 540.8 |   | 15 | 2 | N | W-12  Washer 20 lb (MX-20-1) | 28 |
| 29 |   |   |   |   |   |   | 816.604 |   |   | 540.8 |   |   |   |   | 30 |
| 31 | W-06  Washer 60 lb (MX-60-3) | N | 3 | 20 | 1152.85 |   |   | 540.8 |   |   | 15 | 2 | N | W-13  Washer 20 lb (MX-20-1) | 32 |
| 33 |   |   |   |   |   | 1152.85 |   |   | 540.8 |   |   |   |   |   | 34 |
| 35 |   |   |   |   |   |   | 1152.85 |   |   | 540.8 | 15 | 2 | N | W-14  Washer 20 lb (MX-20-1) | 36 |
| 37 | W-15  Washer 20 lb (MX-20-1) | N | 2 | 15 | 540.8 |   |   | 540.8 |   |   |   |   |   |   | 38 |
| 39 |   |   |   |   |   | 540.8 |   |   |   |   |   |   |   | OPEN | 40 |
| 41 | W-16  Washer 20 lb (MX-20-1) | N | 2 | 15 |   |   | 540.8 |   |   |   |   |   |   | OPEN | 42 |
| 43 |   |   |   |   | 540.8 |   |   |   |   |   |   |   |   | OPEN | 44 |
| 45 | W-17  Washer 20 lb (MX-20-1) | N | 2 | 15 |   | 540.8 |   |   |   |   |   |   |   | OPEN | 46 |
| 47 |   |   |   |   |   |   | 540.8 |   |   |   |   |   |   | OPEN | 48 |
| 49 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 50 |
| 51 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 52 |
| 53 | OPEN |   |   |   |   |   |   |   |   |   |   |   |   | OPEN | 54 |
|   | Side totals, VA |   |   |   | 6317.47 | 6317.47 | 6317.47 | 6174.17 | 5633.37 | 5633.37 |   |   |   |   |   |
|   | Phase totals, connected VA |   |   |   | 12491.6 | 11950.8 | 11950.8 |   |   |   | 36393.3 |   |   | Total connected VA |   |
|   | Connected amps (VA / 120) |   |   |   | 104.097 | 99.5903 | 99.5903 |   |   |   | 1.0297 |   |   | Highest phase / average |   |
| Spaces in panel |   |   |   | 54 |   | Phases: circuits 1, 2 = A; 3, 4 = B; 5, 6 = C, and so on down. N = new (green), E = existing to remain. All multi-pole breakers are common-trip. Washers use no neutral; the full-size neutral is landed on the neutral bar, isolated from the cabinet. |   |   |   |   |   |   |   |   |   |
| Open spaces |   |   |   | 11 |   |   |   |   |   |   |   |   |   |   |   |
| Open, % (minimum 10%) |   |   |   | 0.2037 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: MDP**

| Panel Schedule MDP |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |
| Existing, 208Y/120 V, 3 ph, 4 W, 400 A fused main switch, 400 A copper bus. Available fault current 8,900 A at the line terminals (AEP Ohio, March 2026). |   |   |   |   |   |   |   |   |
| Position | Device | Serves | Poles | New / exist. | Phase A VA | Phase B VA | Phase C VA | Remarks |
| 1 | 200 A breaker | Panel LP-1 | 3 | E | 9541.46 | 9755.46 | 9567.46 | Feeder unchanged |
| 2 | 125 A breaker (was spare) | Panel LP-2 | 3 | E breaker, N feeder | 12491.6 | 11950.8 | 11950.8 | New feeder F-1. Land only in a main shutdown |
| 3 | Blank | OPEN |   |   |   |   |   | Bus stabs clean |
| 4 | Blank | OPEN |   |   |   |   |   | Bus stabs clean |
|   | Phase totals, connected VA |   |   |   | 22033.1 | 21706.3 | 21518.3 |   |
|   | Connected amps (VA / 120) |   |   |   | 183.609 | 180.886 | 179.319 |   |
|   | Total connected VA |   |   |   | 65257.7 |   |   |   |
|   | Highest phase / average |   |   |   | 1.0129 |   |   |   |
|   | Open positions |   |   |   | 2 |   |   | 2 of 4 |

**Sheet: Conduit Schedule**

| Conduit Schedule: Feeder and Homeruns |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Panel | Serves | Circuits | Current-carrying conductors | Phase and neutral conductors (Cu THHN/THWN-2) | Equipment ground (Cu) | Conduit (EMT) | Conduit to first box (ft) | Conduit to last box (ft) | Wire area (sq in) | 40% area (sq in) | Fill OK | Adjusted ampacity, smallest wire (A) | Largest breaker on that wire (A) | Highest drop (%) |
| F-1 | MDP-2 | Panel LP-2 feeder | Position 2 | 3 | 3 #1 + 1 #1 neutral | 1 #6 | 1-1/2" | 11 | 11 | 0.6755 | 0.814 | OK | 130 | 125 | 0.0029 |
| HR-1 | LP-2 | W-01, W-02, W-03 | 1-3-5, 7-9-11, 13-15-17 | 9 | 9 #12 | 1 #12 | 3/4" | 28 | 34 | 0.133 | 0.213 | OK | 21 | 15 | 0.0048 |
| HR-2 | LP-2 | W-04, W-05, W-06 | 19-21-23, 25-27-29, 31-33-35 | 9 | 9 #12 | 1 #12 | 3/4" | 19 | 25 | 0.133 | 0.213 | OK | 21 | 20 | 0.0046 |
| HR-3 | LP-2 | W-07, W-08, W-09 | 2-4-6, 8-10-12, 14-16-18 | 9 | 6 #12 + 3 #10 | 1 #10 | 3/4" | 10 | 16 | 0.1642 | 0.213 | OK | 21 | 20 | 0.0041 |
| HR-4 | LP-2 | W-10, W-11, W-12, W-13 | 20-22, 24-26, 28-30, 32-34 | 8 | 8 #12 | 1 #12 | 3/4" | 48 | 55 | 0.1197 | 0.213 | OK | 21 | 15 | 0.0064 |
| HR-5 | LP-2 | W-14, W-15, W-16, W-17 | 36-38, 37-39, 41-43, 45-47 | 8 | 8 #12 | 1 #12 | 3/4" | 49 | 56 | 0.1197 | 0.213 | OK | 21 | 15 | 0.0065 |
| HR-6 | LP-1 | D-01, D-02, D-03 | 19, 21, 23 | 6 | 6 #12 (3 hot, 3 neutral) | 1 #12 | 3/4" | 55 | 60 | 0.0931 | 0.213 | OK | 21.84 | 20 | 0.024 |
| HR-7 | LP-1 | D-04, D-05, D-06 | 20, 22, 24 | 6 | 6 #12 (3 hot, 3 neutral) | 1 #12 | 3/4" | 46 | 52 | 0.0931 | 0.213 | OK | 21.84 | 20 | 0.0209 |
| HR-8 | LP-1 | D-07, D-08 | 13-15-17, 14-16-18 | 6 | 6 #12 | 1 #12 | 3/4" | 40 | 43 | 0.0931 | 0.213 | OK | 21.84 | 15 | 0.0044 |
| HR-9 | LP-1 | CM-1, FC-1, PK-1, SV-1 | 27, 28, 25, 29 | 8 | 8 #12 (4 hot, 4 neutral) | 1 #12 | 3/4" | 78 | 91 | 0.1197 | 0.213 | OK | 21 | 20 | 0.0123 |
| Conductor areas and 40% conduit fill: NEC Chapter 9, Tables 5 and 4. No raceway carries more than nine current-carrying conductors or circuits from two panels. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Adjusted ampacity: 90 °C column (#12 = 30 A, #10 = 40 A) x 0.80 for 4 to 6 conductors or 0.70 for 7 to 9 conductors (NEC 310.15(C)(1)). HR-6 to HR-8 are also taken at 0.91 for an assumed 104 °F in the dryer chase; confirm on site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HR-3: the #10 conductors to W-09 adjust to 28 A. W-09 needs 17.5 A minimum, and its 30 A breaker is the next standard size up (NEC 240.4(B)). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F-1: #1 copper is 130 A at 75 °C, above the 125 A breaker. #2 (115 A) is not enough: Standard 7.1 does not allow rounding up. Ground per NEC Table 250.122. The MDP breaker lugs take #4 to 2/0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lengths are scaled from E-1 with rises and drops. Device drops and the flexible conduit at each machine are in the conductor lengths on the Circuit Schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Circuit Schedule**

| Circuit Schedule: New Branch Circuits and Voltage Drop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Homerun | Panel | Circuits | Load served | Model | Volts | Phase | Full load amps | Breaker (A) | Poles | GFCI | Wire (Cu AWG) | Box from west wall | Conduit length to box (ft) | Conductor length, one way (ft) | Drop (V) |
| HR-1 | LP-2 | 1-3-5 | W-01  Washer 40 lb | MX-40-3 | 208 | 3 | 6.8 | 15 | 3 | None | #12 | 21'-1" | 34 | 43 | 1.0028 |
| HR-1 | LP-2 | 7-9-11 | W-02  Washer 40 lb | MX-40-3 | 208 | 3 | 6.8 | 15 | 3 | None | #12 | 23'-11" | 31 | 41 | 0.9561 |
| HR-1 | LP-2 | 13-15-17 | W-03  Washer 40 lb | MX-40-3 | 208 | 3 | 6.8 | 15 | 3 | None | #12 | 26'-9" | 28 | 38 | 0.8862 |
| HR-2 | LP-2 | 19-21-23 | W-04  Washer 40 lb | MX-40-3 | 208 | 3 | 6.8 | 15 | 3 | None | #12 | 29'-7" | 25 | 35 | 0.8162 |
| HR-2 | LP-2 | 25-27-29 | W-05  Washer 40 lb | MX-40-3 | 208 | 3 | 6.8 | 15 | 3 | None | #12 | 32'-5" | 22 | 32 | 0.7463 |
| HR-2 | LP-2 | 31-33-35 | W-06  Washer 60 lb | MX-60-3 | 208 | 3 | 9.6 | 20 | 3 | None | #12 | 35'-3" | 19 | 29 | 0.9548 |
| HR-3 | LP-2 | 2-4-6 | W-07  Washer 60 lb | MX-60-3 | 208 | 3 | 9.6 | 20 | 3 | None | #12 | 38'-4" | 16 | 26 | 0.856 |
| HR-3 | LP-2 | 8-10-12 | W-08  Washer 60 lb | MX-60-3 | 208 | 3 | 9.6 | 20 | 3 | None | #12 | 41'-5" | 13 | 23 | 0.7572 |
| HR-3 | LP-2 | 14-16-18 | W-09  Washer 80 lb | MX-80-3 | 208 | 3 | 14.2 | 30 | 3 | None | #10 | 44'-8" | 10 | 19 | 0.5795 |
| HR-4 | LP-2 | 20-22 | W-10  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 23'-2" | 55 | 65 | 1.3385 |
| HR-4 | LP-2 | 24-26 | W-11  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 25'-7" | 53 | 62 | 1.2767 |
| HR-4 | LP-2 | 28-30 | W-12  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 28'-0" | 50 | 60 | 1.2355 |
| HR-4 | LP-2 | 32-34 | W-13  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 30'-5" | 48 | 58 | 1.1943 |
| HR-5 | LP-2 | 36-38 | W-14  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 21'-11" | 56 | 66 | 1.3591 |
| HR-5 | LP-2 | 37-39 | W-15  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 24'-4" | 54 | 64 | 1.3179 |
| HR-5 | LP-2 | 41-43 | W-16  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 26'-9" | 52 | 61 | 1.2561 |
| HR-5 | LP-2 | 45-47 | W-17  Washer 20 lb | MX-20-1 | 208 | 1 | 5.2 | 15 | 2 | None | #12 | 29'-2" | 49 | 59 | 1.2149 |
| HR-6 | LP-1 | 19 | D-01  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 28'-4" | 60 | 70 | 2.8829 |
| HR-6 | LP-1 | 21 | D-02  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 31'-0" | 58 | 67 | 2.7593 |
| HR-6 | LP-1 | 23 | D-03  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 33'-8" | 55 | 64 | 2.6358 |
| HR-7 | LP-1 | 20 | D-04  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 36'-4" | 52 | 61 | 2.5122 |
| HR-7 | LP-1 | 22 | D-05  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 39'-0" | 49 | 59 | 2.4299 |
| HR-7 | LP-1 | 24 | D-06  Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 10.4 | 20 | 1 | Breaker | #12 | 41'-8" | 46 | 56 | 2.3063 |
| HR-8 | LP-1 | 13-15-17 | D-07  Stack dryer 50 lb x 2 | DG-50S-3 | 208 | 3 | 5 | 15 | 3 | Breaker | #12 | 44'-8" | 43 | 53 | 0.9088 |
| HR-8 | LP-1 | 14-16-18 | D-08  Stack dryer 50 lb x 2 | DG-50S-3 | 208 | 3 | 5 | 15 | 3 | Breaker | #12 | 47'-11" | 40 | 49 | 0.8402 |
| HR-9 | LP-1 | 27 | CM-1  Bill changer | BC-200 | 120 | 1 | 3.5 | 20 | 1 | Breaker | #12 | 2'-10" | 91 | 96 | 1.3306 |
| HR-9 | LP-1 | 28 | FC-1  Folding counter receptacles (2) | 2 duplex | 120 | 1 | 3 | 20 | 1 | Receptacle | #12 | 13'-7 1/2" and 19'-10 1/2" | 78 | 83 | 0.986 |
| HR-9 | LP-1 | 25 | PK-1  Card kiosk | PK-10 | 120 | 1 | 2 | 20 | 1 | Breaker | #12 | 8'-5" | 82 | 87 | 0.689 |
| HR-9 | LP-1 | 29 | SV-1  Soap vendor | SV-6 | 120 | 1 | 4 | 20 | 1 | Breaker | #12 | 5'-9" | 88 | 93 | 1.4731 |
|   |   |   | Highest branch circuit drop |   |   |   |   |   |   |   |   |   |   |   |   |
| Conductor resistance, ohms per 1,000 ft (NEC Ch. 9 Table 8, stranded uncoated Cu, 75 °C) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | #12 | 1.98 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | #10 | 1.24 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | #1 | 0.154 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drop = 2 x R x L x I / 1,000 for single phase and 1.732 x R x L x I / 1,000 for three phase, at full load amps. Conductor length = scaled conduit route, including rises and drops, plus 4 ft of make-up in the panel and 5-1/2 ft of flexible conduit at each machine (1 ft at a receptacle). Lengths are … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Box position is the center of the machine box from the inside face of the west wall. FC-1 length is to the farther of its two receptacles. #12 is the company minimum (Standard 2.2) even where Marlow allows #14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Load Calc**

| Load Calculations: LP-1, LP-2 and MDP |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |
| A. Panel LP-1 |   |   |   |   |   |
| Item | Basis | Phase A VA | Phase B VA | Phase C VA | Total VA |
| RTU-1 rooftop unit | 28.9 A, 3 ph, full unit load | 3470.57 | 3470.57 | 3470.57 | 10411.7 |
| Existing lighting and sign | Circuits 2, 4, 6, 7 at 100% | 1390 | 780 | 1200 | 3370 |
| Other existing loads | Circuits 8 to 12, as surveyed | 744 | 1028 | 720 | 2492 |
| New dryers D-01 to D-08 | Full load amps, no demand factor | 3696.89 | 3696.89 | 3696.89 | 11090.7 |
| New bill changer, soap vendor, kiosk | Nameplate amps x 120 V | 240 | 420 | 480 | 1140 |
| New folding counter receptacles | 2 duplex at 180 VA | 0 | 360 | 0 | 360 |
| Connected load | Agrees with panel schedule LP-1 | 9541.46 | 9755.46 | 9567.46 | 28864.4 |
| Add 25% of lighting and sign | Standard 8.2, lighting at 125% | 347.5 | 195 | 300 | 842.5 |
| Add 25% of largest motor on LP-1 | RTU-1 motor, 15.2 A, 3 ph (dryers are 10.4 A at most) | 456.338 | 456.338 | 456.338 | 1369.01 |
| Calculated load, VA |   | 10345.3 | 10406.8 | 10323.8 | 31075.9 |
| Calculated load, amps | Phase VA / 120. Total = VA / (208 x 1.732) | 86.2108 | 86.7233 | 86.0316 | 86.258 |
| Main breaker, A |   | 200 |   |   |   |
| Highest phase, % of main breaker |   | 0.4336 |   |   |   |
| Highest connected phase / average (110% maximum) |   | 1.0139 |   |   |   |
| B. Panel LP-2 |   |   |   |   |   |
| Item | Basis | Phase A VA | Phase B VA | Phase C VA | Total VA |
| W-01 to W-05, MX-40-3 | 5 at 6.8 A, 3 ph | 4083.02 | 4083.02 | 4083.02 | 12249.1 |
| W-06 to W-08, MX-60-3 | 3 at 9.6 A, 3 ph | 3458.56 | 3458.56 | 3458.56 | 10375.7 |
| W-09, MX-80-3 | 1 at 14.2 A, 3 ph | 1705.26 | 1705.26 | 1705.26 | 5115.79 |
| W-10 to W-17, MX-20-1 | 8 at 5.2 A, 208 V, 1 ph | 3244.8 | 2704 | 2704 | 8652.8 |
| Connected load | Agrees with panel schedule LP-2 | 12491.6 | 11950.8 | 11950.8 | 36393.3 |
| Add 25% of largest motor on LP-2 | W-09, 14.2 A, 3 ph | 426.315 | 426.315 | 426.315 | 1278.95 |
| Calculated load, VA |   | 12918 | 12377.2 | 12377.2 | 37672.3 |
| Calculated load, amps | Phase VA / 120. Total = VA / (208 x 1.732) | 107.65 | 103.143 | 103.143 | 104.568 |
| Main breaker and feeder breaker, A |   | 125 |   |   |   |
| Highest phase, % of breaker |   | 0.8612 |   |   |   |
| Feeder F-1 ampacity, #1 Cu at 75 °C, A |   | 130 |   |   |   |
| Highest connected phase / average (110% maximum) |   | 1.0297 |   |   |   |
| C. MDP |   |   |   |   |   |
| Item | Basis | Phase A VA | Phase B VA | Phase C VA | Total VA |
| LP-1 connected load | From A | 9541.46 | 9755.46 | 9567.46 | 28864.4 |
| LP-2 connected load | From B | 12491.6 | 11950.8 | 11950.8 | 36393.3 |
| Connected load |   | 22033.1 | 21706.3 | 21518.3 | 65257.7 |
| Add 25% of lighting and sign | From A | 347.5 | 195 | 300 | 842.5 |
| Add 25% of largest motor in the store, once | RTU-1 motor 15.2 A (larger than W-09 at 14.2 A) | 456.338 | 456.338 | 456.338 | 1369.01 |
| Calculated load, VA |   | 22836.9 | 22357.6 | 22274.6 | 67469.2 |
| Calculated load, amps | Phase VA / 120. Total = VA / (208 x 1.732) | 190.308 | 186.314 | 185.622 | 187.276 |
| Main switch and bus, A |   | 400 |   |   |   |
| Highest phase, % of main switch |   | 0.4758 |   |   |   |
| Highest connected phase / average (110% maximum) |   | 1.0129 |   |   |   |
| Method: Standard 8. Machines at full load amps with no demand factor, plus 25% of the largest single motor. For a washer or dryer the full load amps are taken as its motor load. Three-phase VA = 1.732 x 208 x A, split equally; 208 V single-phase VA is split equally between its two phases. |   |   |   |   |   |

**Sheet: Equipment Data**

| Equipment Data Used in the Calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-041  \|  Hudson Street Laundry, 1187 E. Hudson St., Unit C, Columbus, OH 43211  \|  Issued 06/17/2026 with sheet E-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Description | Model | Volts | Phase | Poles | Full load amps | Min. circuit ampacity | Max. OCPD (A) | Panel | Circuits | Breaker (A) | Load, VA | VA per pole | Source |
| W-01 | Washer 40 lb | MX-40-3 | 208 | 3 | 3 | 6.8 | 8.4 | 15 | LP-2 | 1-3-5 | 15 | 2449.81 | 816.604 | Marlow ED-114 Rev. 7 |
| W-02 | Washer 40 lb | MX-40-3 | 208 | 3 | 3 | 6.8 | 8.4 | 15 | LP-2 | 7-9-11 | 15 | 2449.81 | 816.604 | Marlow ED-114 Rev. 7 |
| W-03 | Washer 40 lb | MX-40-3 | 208 | 3 | 3 | 6.8 | 8.4 | 15 | LP-2 | 13-15-17 | 15 | 2449.81 | 816.604 | Marlow ED-114 Rev. 7 |
| W-04 | Washer 40 lb | MX-40-3 | 208 | 3 | 3 | 6.8 | 8.4 | 15 | LP-2 | 19-21-23 | 15 | 2449.81 | 816.604 | Marlow ED-114 Rev. 7 |
| W-05 | Washer 40 lb | MX-40-3 | 208 | 3 | 3 | 6.8 | 8.4 | 15 | LP-2 | 25-27-29 | 15 | 2449.81 | 816.604 | Marlow ED-114 Rev. 7 |
| W-06 | Washer 60 lb | MX-60-3 | 208 | 3 | 3 | 9.6 | 11.8 | 20 | LP-2 | 31-33-35 | 20 | 3458.56 | 1152.85 | Marlow ED-114 Rev. 7 |
| W-07 | Washer 60 lb | MX-60-3 | 208 | 3 | 3 | 9.6 | 11.8 | 20 | LP-2 | 2-4-6 | 20 | 3458.56 | 1152.85 | Marlow ED-114 Rev. 7 |
| W-08 | Washer 60 lb | MX-60-3 | 208 | 3 | 3 | 9.6 | 11.8 | 20 | LP-2 | 8-10-12 | 20 | 3458.56 | 1152.85 | Marlow ED-114 Rev. 7 |
| W-09 | Washer 80 lb | MX-80-3 | 208 | 3 | 3 | 14.2 | 17.5 | 30 | LP-2 | 14-16-18 | 30 | 5115.79 | 1705.26 | Marlow ED-114 Rev. 7 |
| W-10 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 20-22 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-11 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 24-26 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-12 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 28-30 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-13 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 32-34 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-14 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 36-38 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-15 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 37-39 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-16 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 41-43 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| W-17 | Washer 20 lb | MX-20-1 | 208 | 1 | 2 | 5.2 | 6.4 | 15 | LP-2 | 45-47 | 15 | 1081.6 | 540.8 | Marlow ED-114 Rev. 7 |
| D-01 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 19 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-02 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 21 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-03 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 23 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-04 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 20 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-05 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 22 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-06 | Stack dryer 30 lb x 2 | DG-30S-0 | 120 | 1 | 1 | 10.4 | 11.8 | 20 | LP-1 | 24 | 20 | 1248 | 1248 | Marlow ED-114 Rev. 7 |
| D-07 | Stack dryer 50 lb x 2 | DG-50S-3 | 208 | 3 | 3 | 5 | 5.6 | 15 | LP-1 | 13-15-17 | 15 | 1801.33 | 600.444 | Marlow ED-114 Rev. 7 |
| D-08 | Stack dryer 50 lb x 2 | DG-50S-3 | 208 | 3 | 3 | 5 | 5.6 | 15 | LP-1 | 14-16-18 | 15 | 1801.33 | 600.444 | Marlow ED-114 Rev. 7 |
| CM-1 | Bill changer | BC-200 | 120 | 1 | 1 | 3.5 | n/a | n/a | LP-1 | 27 | 20 | 420 | 420 | Nameplate, Equipment Schedule Rev C |
| SV-1 | Soap vendor | SV-6 | 120 | 1 | 1 | 4 | n/a | n/a | LP-1 | 29 | 20 | 480 | 480 | Nameplate, Equipment Schedule Rev C |
| PK-1 | Card kiosk | PK-10 | 120 | 1 | 1 | 2 | n/a | n/a | LP-1 | 25 | 20 | 240 | 240 | Nameplate, Equipment Schedule Rev C |
| FC-1 | Folding counter receptacles (2) | 2 duplex | 120 | 1 | 1 | 3 | n/a | n/a | LP-1 | 28 | 20 | 360 | 360 | 180 VA per duplex, Standard 8.2 |
| Existing loads to remain on LP-1 (field survey, June 2, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Load | Type | Volts | Phase | Poles | Amps |   |   | Panel |   | Breaker (A) | Load, VA | VA per pole | Remarks |
| 1-3-5 | RTU-1 rooftop unit, 7-1/2 ton | Motor | 208 | 3 | 3 | 28.9 |   |   | LP-1 |   | 45 | 10411.7 | 3470.57 | Largest motor listed below |
| 2 | LED lighting, laundry area | Lighting | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 1150 | 1150 |   |
| 4 | LED lighting, utility, restroom, wall pack | Lighting | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 780 | 780 |   |
| 6 | Storefront sign | Lighting | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 1200 | 1200 | Sign, taken at 125% |
| 7 | Night light, exit and emergency lights | Lighting | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 240 | 240 |   |
| 8 | WH-1 blower and controls | Other | 120 | 1 | 1 | 6.2 |   |   | LP-1 |   | 20 | 744 | 744 |   |
| 9 | Hot water circulating pump, 1/6 HP | Motor | 120 | 1 | 1 | 4.4 |   |   | LP-1 |   | 20 | 528 | 528 |   |
| 10 | Restroom receptacle (GFCI) and exhaust fan | Other | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 500 | 500 |   |
| 11 | Camera recorder, router, alarm panel | Other | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 360 | 360 |   |
| 12 | Utility room receptacles (GFCI) | Other | 120 | 1 | 1 |   |   |   | LP-1 |   | 20 | 360 | 360 | Old bill changer tap removed |
| (1-3-5) | RTU-1 largest motor | Motor | 208 | 3 | 3 | 15.2 |   |   | LP-1 |   |   | 5476.05 | 1825.35 | Part of the 28.9 A above. Used only for the 25% allowance |

## E-1\_Electrical\_Layout\_Job\_26-041.pdf

[Open the file](output/E-1_Electrical_Layout_Job_26-041.pdf) · PDF, 55 KB

```
B-1 CLOSURE
2'-0" (NEW)
W-01
MX-40-3
LP-2: 1-3-5
15A 3P
W-02
MX-40-3
LP-2: 7-9-11
15A 3P
W-03
MX-40-3
LP-2: 13-15-17
15A 3P
W-04
MX-40-3
LP-2: 19-21-23
15A 3P
W-05
MX-40-3
LP-2: 25-27-29
15A 3P
W-06
MX-60-3
LP-2: 31-33-35
20A 3P
W-07
MX-60-3
LP-2: 2-4-6
20A 3P
W-08
MX-60-3
LP-2: 8-10-12
20A 3P
W-09
MX-80-3
LP-2: 14-16-18
30A 3P
W-10
MX-20-1
LP-2: 20-22
15A 2P
W-11
MX-20-1
LP-2: 24-26
15A 2P
W-12
MX-20-1
LP-2: 28-30
15A 2P
W-13
MX-20-1
LP-2: 32-34
15A 2P
W-14
MX-20-1
LP-2: 36-38
15A 2P
W-15
MX-20-1
LP-2: 37-39
15A 2P
W-16
MX-20-1
LP-2: 41-43
15A 2P
W-17
MX-20-1
LP-2: 45-47
15A 2P
D-01
DG-30S-0
LP-1: 19
20A 1P GFCI
D-02
DG-30S-0
LP-1: 21
20A 1P GFCI
D-03
DG-30S-0
LP-1: 23
20A 1P GFCI
D-04
DG-30S-0
LP-1: 20
20A 1P GFCI
D-05
DG-30S-0
LP-1: 22
20A 1P GFCI
D-06
DG-30S-0
LP-1: 24
20A 1P GFCI
D-07
DG-50S-3
LP-1: 13-15-17
15A 3P GFCI
D-08
DG-50S-3
LP-1: 14-16-18
15A 3P GFCI
CM-1
LP-1: 27
20A 1P GFCI BKR
+18" AFF
SV-1
LP-1: 29
20A 1P GFCI BKR
+18" AFF
PK-1
LP-1: 25
20A 1P GFCI BKR
+54" AFF
FOLDING COUNTER FC-1, 34" HIGH
LP-1: 28
GFCI RECEPTACLE
+44" AFF
LP-1: 28
GFCI RECEPTACLE
+44" AFF
LAUNDRY AREA
9'-6" A.F.F. LAY-IN CEILING, NOT A PLENUM
SLAB ON GRADE, NO CUTTING
ENTRY
SEATING (LOOSE)
FOLDING TABLE FT-1
(LOOSE, NO POWER)
RESTROOM
EXISTING, NO WORK
UTILITY / ELEC.
OPEN TO DECK AT 12'-0"
ST-1
WH-1
MOP
SOFTENER (E)
MDP (E)
400 A
LP-1 (E)
LP-2 (NEW)
WORKING SPACE
30" x 36"
F-1
DRYER SERVICE CHASE BEHIND MACHINES, 22" MIN. CLEAR. EXPOSED EMT ON NORTH WALL OF CHASE.
24" CHASE
ACCESS DOOR
BULKHEAD B-2 (NEW)
POST "W"
(WATER ONLY)
HR-1 3/4" EMT, 9 #12 + 1 #12 G
HR-2 3/4" EMT, 9 #12 + 1 #12 G
HR-3 3/4" EMT, 6 #12 + 3 #10 + 1 #10 G
HR-4 (W-10 to W-13)
3/4" EMT, 8 #12 + 1 #12 G
HR-5 (W-14 to W-17)
3/4" EMT, 8 #12 + 1 #12 G
HR-6: 3/4" EMT, 6 #12 + 1 #12 G
HR-7: 3/4" EMT, 6 #12 + 1 #12 G
HR-8: 3/4" EMT, 6 #12 + 1 #12 G
TO DRYER CHASE
HR-9: 3/4" EMT, 8 #12 + 1 #12 G, ABOVE CEILING
PULL BOXES ABOVE CEILING (PB)
PB
PB
UTILITY POST "E", 4 x 6 HOLLOW STEEL:
HR-4 AND HR-5 DOWN TO BULKHEAD.
TWO 3/4" EMT ONLY.
HR-9 DROPS FROM ABOVE CEILING
HR-9 ABOVE CEILING. ONE JUNCTION BOX AND
ONE 3/4" EMT DROP, FISHED IN FURRED WALL,
AT EACH OF THE FIVE RECEPTACLES.
HR-6 TO HR-9 LEAVE TOP OF LP-1,
UP TO 10'-6" AFF, THEN WEST
WATER MAINS AT 8'-6"
NORTH OF LP-1 (E):
KEEP CLEAR
2'-10"
2'-11"
2'-8"
5'-2 1/2"
6'-3"
RECEPTACLE CENTERS
3'-4"
1'-8"
4'-7"
20'-0"
28'-0"  BULKHEAD B-1
2'-0"
10'-0"
28'-0"
60'-0"
21'-0" TO B-2
N
ELECTRICAL LAYOUT PLAN
SCALE: 3/8" = 1'-0"
0'
4'
8'
12'
16'
Equipment shown gray from L-1 Rev C. New electrical in color. Conduits are spread apart for clarity.
CONNECTION SCHEDULE
TAG
MODEL
VOLTS, PH
PANEL:
CIRCUITS
BREAKER
WIRE
(Cu)
HOMERUN
BOX FROM
WEST WALL
BOX
HEIGHT
MACHINE
TERMINAL
DISCONNECT
LOCATION OF BOX
W-01
MX-40-3
208 V, 3 ph
LP-2: 1-3-5
15A 3P
#12
HR-1
21'-1"
3'-6"
38" AFF
30A 3P
B-1, top 12"
W-02
MX-40-3
208 V, 3 ph
LP-2: 7-9-11
15A 3P
#12
HR-1
23'-11"
3'-6"
38" AFF
30A 3P
B-1, top 12"
W-03
MX-40-3
208 V, 3 ph
LP-2: 13-15-17
15A 3P
#12
HR-1
26'-9"
3'-6"
38" AFF
30A 3P
B-1, top 12"
W-04
MX-40-3
208 V, 3 ph
LP-2: 19-21-23
15A 3P
#12
HR-2
29'-7"
3'-6"
38" AFF
30A 3P
B-1, top 12"
W-05
MX-40-3
208 V, 3 ph
LP-2: 25-27-29
15A 3P
#12
HR-2
32'-5"
3'-6"
38" AFF
30A 3P
B-1, top 12"
W-06
MX-60-3
208 V, 3 ph
LP-2: 31-33-35
20A 3P
#12
HR-2
35'-3"
3'-6"
40" AFF
30A 3P
B-1, top 12"
W-07
MX-60-3
208 V, 3 ph
LP-2: 2-4-6
20A 3P
#12
HR-3
38'-4"
3'-6"
40" AFF
30A 3P
B-1, top 12"
W-08
MX-60-3
208 V, 3 ph
LP-2: 8-10-12
20A 3P
#12
HR-3
41'-5"
3'-6"
40" AFF
30A 3P
B-1, top 12"
W-09
MX-80-3
208 V, 3 ph
LP-2: 14-16-18
30A 3P
#10
HR-3
44'-8"
3'-6"
43" AFF
30A 3P
B-1, top 12"
W-10
MX-20-1
208 V, 1 ph
LP-2: 20-22
15A 2P
#12
HR-4
23'-2"
3'-6"
31" AFF
30A 2P
B-2, top 12", south
W-11
MX-20-1
208 V, 1 ph
LP-2: 24-26
15A 2P
#12
HR-4
25'-7"
3'-6"
31" AFF
30A 2P
B-2, top 12", south
W-12
MX-20-1
208 V, 1 ph
LP-2: 28-30
15A 2P
#12
HR-4
28'-0"
3'-6"
31" AFF
30A 2P
B-2, top 12", south
W-13
MX-20-1
208 V, 1 ph
LP-2: 32-34
15A 2P
#12
HR-4
30'-5"
3'-6"
31" AFF
30A 2P
B-2, top 12", south
W-14
MX-20-1
208 V, 1 ph
LP-2: 36-38
15A 2P
#12
HR-5
21'-11"
3'-6"
31" AFF
30A 2P
B-2, top 12", north
W-15
MX-20-1
208 V, 1 ph
LP-2: 37-39
15A 2P
#12
HR-5
24'-4"
3'-6"
31" AFF
30A 2P
B-2, top 12", north
W-16
MX-20-1
208 V, 1 ph
LP-2: 41-43
15A 2P
#12
HR-5
26'-9"
3'-6"
31" AFF
30A 2P
B-2, top 12", north
W-17
MX-20-1
208 V, 1 ph
LP-2: 45-47
15A 2P
#12
HR-5
29'-2"
3'-6"
31" AFF
30A 2P
B-2, top 12", north
D-01
DG-30S-0
120 V, 1 ph
LP-1: 19
20A 1P GFCI
#12
HR-6
28'-4"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-02
DG-30S-0
120 V, 1 ph
LP-1: 21
20A 1P GFCI
#12
HR-6
31'-0"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-03
DG-30S-0
120 V, 1 ph
LP-1: 23
20A 1P GFCI
#12
HR-6
33'-8"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-04
DG-30S-0
120 V, 1 ph
LP-1: 20
20A 1P GFCI
#12
HR-7
36'-4"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-05
DG-30S-0
120 V, 1 ph
LP-1: 22
20A 1P GFCI
#12
HR-7
39'-0"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-06
DG-30S-0
120 V, 1 ph
LP-1: 24
20A 1P GFCI
#12
HR-7
41'-8"
6'-6"
74" AFF
30A 1P
Chase, north wall
D-07
DG-50S-3
208 V, 3 ph
LP-1: 13-15-17
15A 3P GFCI
#12
HR-8
44'-8"
6'-6"
78" AFF
30A 3P
Chase, north wall
D-08
DG-50S-3
208 V, 3 ph
LP-1: 14-16-18
15A 3P GFCI
#12
HR-8
47'-11"
6'-6"
78" AFF
30A 3P
Chase, north wall
CM-1
BC-200
120 V, 1 ph
LP-1: 27
20A 1P GFCI
#12
HR-9
2'-10"
18" AFF
5-15P
Cord and plug
North wall, behind unit
SV-1
SV-6
120 V, 1 ph
LP-1: 29
20A 1P GFCI
#12
HR-9
5'-9"
18" AFF
5-15P
Cord and plug
North wall, behind unit
PK-1
PK-10
120 V, 1 ph
LP-1: 25
20A 1P GFCI
#12
HR-9
8'-5"
54" AFF
5-15P
Cord and plug
North wall, behind unit
FC-1
2 duplex
120 V, 1 ph
LP-1: 28
20A 1P
#12
HR-9
See plan
44" AFF
n/a
None
North wall, above counter
Box from west wall = center of box from inside face of west wall. Each box lines up with the machine terminal in ED-114 Table 3.
Breaker = maximum overcurrent device in ED-114. Set disconnect beside its box. Receptacles: 20 A, 125 V duplex.
ONE-LINE DIAGRAM
NO SCALE
AEP OHIO SERVICE (E)
208Y/120 V, 3 PH, 4 W
8,900 A AVAILABLE
MDP (E), 400 A CU BUS
400A FS
1: 200A 3P
2: 125A 3P
3, 4: OPEN
EXISTING: 4 #3/0 + 1 #6 G, 2" EMT
F-1 (NEW): 4 #1 + 1 #6 G, 1-1/2" EMT
4 #1 = 3 phases + full-size neutral. About 11 ft.
Land at MDP only in the approved shutdown.
LP-1 (E)
42 SPACES, 225A BUS, 200A MAIN, 10 kAIC
HR-6 TO HR-8: DRYERS. HR-9: NORTH WALL
CKTS 1 TO 12 (E) REMAIN
LP-2 (NEW)
54 SPACES, 225A BUS, 125A MAIN, 10 kAIC
HR-1 TO HR-3: B-1 WASHERS
HR-4, HR-5: B-2 WASHERS
CALCULATED LOAD, HIGHEST PHASE:  LP-1 87 A OF 200 A.  LP-2 108 A OF 125 A.  MDP 190 A OF 400 A.   OPEN SPACES:  LP-1 14.  LP-2 11.
HOMERUN AND FEEDER SCHEDULE
RUN
FROM
SERVES
CIRCUITS
CONDUCTORS (Cu THHN/THWN-2)
GROUND
EMT
LENGTH TO
LAST BOX
ROUTE
F-1
MDP-2
LP-2
Position 2, 125A 3P
3 #1 phase + 1 #1 neutral
#6
1-1/2"
11 ft
Top of MDP, up to 8'-0", along east and south walls, down to top of LP-2. Exposed.
HR-1
LP-2
W-01, W-02, W-03
1-3-5, 7-9-11, 13-15-17
9 #12
#12
3/4"
34 ft
Side of LP-2 at 3'-2", along south wall, through partition, inside B-1.
HR-2
LP-2
W-04, W-05, W-06
19-21-23, 25-27-29, 31-33-35
9 #12
#12
3/4"
25 ft
Side of LP-2 at 3'-5", along south wall, through partition, inside B-1.
HR-3
LP-2
W-07, W-08, W-09
2-4-6, 8-10-12, 14-16-18
6 #12 + 3 #10 (W-09)
#10
3/4"
16 ft
Side of LP-2 at 3'-8", along south wall, through partition, inside B-1.
HR-4
LP-2
W-10, W-11, W-12, W-13
20-22, 24-26, 28-30, 32-34
8 #12
#12
3/4"
55 ft
Top of LP-2, up to 10'-6", above ceiling to post E, down post, inside B-2 south side.
HR-5
LP-2
W-14, W-15, W-16, W-17
36-38, 37-39, 41-43, 45-47
8 #12
#12
3/4"
56 ft
Top of LP-2, up to 10'-6", above ceiling to post E, down post, inside B-2 north side.
HR-6
LP-1
D-01, D-02, D-03
19, 21, 23
6 #12 (3 hot, 3 neutral)
#12
3/4"
60 ft
Top of LP-1, up to 10'-6", above ceiling, down into chase, north wall.
HR-7
LP-1
D-04, D-05, D-06
20, 22, 24
6 #12 (3 hot, 3 neutral)
#12
3/4"
52 ft
Top of LP-1, up to 10'-6", above ceiling, down into chase, north wall.
HR-8
LP-1
D-07, D-08
13-15-17, 14-16-18
6 #12
#12
3/4"
43 ft
Top of LP-1, up to 10'-6", above ceiling, down into chase, north wall.
HR-9
LP-1
CM-1, FC-1, PK-1, SV-1
27, 28, 25, 29
8 #12 (4 hot, 4 neutral)
#12
3/4"
91 ft
Top of LP-1, up to 10'-6", above ceiling to front north wall, one drop per receptacle.
Lengths are approximate, scaled from this sheet with rises and drops. Measure before cutting. See the circuit workbook for voltage drop, fill and ampacity.
1
LP-2, UTILITY ROOM SOUTH WALL, LOOKING SOUTH
SCALE: 3/8" = 1'-0"
DECK 12'-0"
MDP, 2'-6" OFF WALL
SOFTENER
LP-2
54 SP
F-1
HR-4, HR-5 AT 10'-6"
HR-1 TO HR-3
TO B-1
10"
6'-6" TO TOP
3'-2"
CMU (UNIT B
WALL): DO NOT
PENETRATE
2
SECTION AT BULKHEAD B-1 (W-01 SHOWN)
SCALE: 1/2" = 1'-0"
SOUTH WALL, 8" CMU
WATER
AND DRAIN
LOWER 36"
W-01
MX-40-3
HEIGHT PER MAKER
TERMINAL 38" AFF
1/2" LIQUIDTIGHT, 6'-0" MAX.,
36" SLACK
REMOVABLE TOP
4" SQ BOX AND 30 A TOGGLE DISCONNECT BESIDE IT,
3'-6" AFF, REACHED BY LIFTING THE TOP
48"
3
BULKHEAD B-2 AND POST "E", LOOKING NORTH
SCALE: 3/8" = 1'-0"
DECK 12'-0"
LAY-IN CEILING 9'-6"
WATER AND DRAIN, LOWER 36"
POST "W"
WATER ONLY
PB
W-10
W-11
W-12
W-13
3'-6"
HR-4 AND HR-5, SIDE BY
SIDE IN POST "E". NO
THIRD CONDUIT.
W-14 TO W-17: SAME, NORTH SIDE (HR-5)
MACHINE TERMINALS 31" AFF
4
DRYER CHASE, LOOKING EAST
SCALE: 3/8" = 1'-0"
DECK 12'-0"
CEILING 9'-6"
D-01 TO D-06
DG-30S-0
(HEIGHT PER MAKER)
HR-6 TO HR-8 DOWN ON NORTH WALL
BOX AND DISCONNECT 6'-6" AFF
TERMINAL 74" AFF
(D-07, D-08: 78")
2'-5"
22" AT D-07,
D-08
DETAILS
GENERAL NOTES
1. Work to the 2023 NEC as adopted by the Ohio Building Code, the Olentangy installation standards of 01/12/26
and Marlow ED-114 Rev. 7. Where they differ, the strictest governs. Compare every machine nameplate with
the connection schedule before connecting.
2. Conductors: copper THHN/THWN-2, #12 minimum. One circuit per machine. Every 120 V circuit has its own
neutral. Do not loop through a machine terminal box.
3. One green insulated copper ground in every conduit and flexible whip. Conduit alone is not the machine
ground.
4. Conduits are filled to the company limit of nine current-carrying conductors or close to it. Do not combine
homeruns, and do not mix LP-1 and LP-2 circuits in one raceway.
5. Machine boxes: 4" square x 2-1/8" deep. Beside each, a 30 A horsepower rated toggle disconnect with one
pole per hot conductor. From disconnect to machine, 1/2" liquidtight flexible metal conduit, not over 6'-0", with
36" of slack. Receptacle boxes in the furred wall: 4" square x 1-1/2" deep with plaster ring.
6. Box positions in the connection schedule govern. Set conduit routes in the field around joists, ducts, water, gas
and vents. Do not exceed 360 degrees of bends between boxes. Pull boxes stay accessible above the lay-in
ceiling.
7. New breakers: Square D bolt-on for NQ panels, 10 kAIC or better. Multi-pole breakers are common-trip. No
handle ties.
8. GFCI is Class A (5 mA). Use GFCI breakers for D-01 to D-08, CM-1, SV-1 and PK-1. D-07 and D-08 need
three-pole GFCI breakers: confirm they are in hand before rough-in. FC-1 has GFCI receptacles. No GFCI
breakers on washers.
9. LP-2: surface mount, top at 6'-6" AFF. Anchors must not go through the south wall. Keep clear the working
space shown, 30" wide x 36" deep x 6'-6" high, and the space above the panel to the deck. Install the ground
bar kit. Keep the neutral bar isolated from the cabinet: no bonding screw or strap.
10. Before landing F-1, read the label on the MDP position 2 breaker. Its interrupting rating must be 8,900 A or
more. Check that the LP-2 main lugs accept #1 copper at 75 °C.
11. B-1 closure: extend bulkhead B-1 2'-0" east to the utility room partition, same frame, finish, height and
removable top. It hides HR-1 to HR-3. Pass the conduits through the partition between 36" and 48" AFF, south
of the softener, and seal the openings.
12. At first start of W-01 to W-09, check cylinder rotation. Spin is counter-clockwise seen from the front.
13. Fit filler plates in open spaces and leave a typed directory in LP-1 and LP-2 (landlord condition 6).
LANDLORD CONDITIONS
Linworth Property Management, J. Gomez, email of 06/09/26.
1. No cutting, coring or trenching of the floor slab.
2. No new roof penetrations and no penetrations of the wall shared with Unit B (the south wall).
3. No conduit, cable or surface raceway visible in the customer area. Exposed conduit is acceptable in the utility
room and behind the dryers.
4. Any shutdown of the 400 A main takes place on a Sunday between 10:00 p.m. and 5:00 a.m., with 72 hours'
written notice to Linworth (Julie Gomez, 614-555-0148). The alarm contractor must be told. F-1 is landed at the
MDP in this shutdown.
5. Wiring that is no longer used is removed back to its source, not abandoned above the ceiling.
DEMOLITION NOTES
1. Before work in LP-1, open and lock out MDP position 1. This also drops the rooftop unit, lights, water heater,
cameras and alarm panel: tell Mr. Shaw and the alarm contractor first.
2. LP-1: remove the breakers in spaces 13 to 42. They fed old washers (13 to 24), old front loaders 1 to 5 (25-27,
29-31, 33-35, 26-28, 30-32) and old dryers (34, 36 to 42).
3. Remove all of that MC cable and 1/2" EMT, with boxes and supports, back to LP-1. Do not reuse any of it and
leave none above the ceiling. Close the unused knockouts.
4. LP-1 circuit 12: remove the old bill changer tap back to circuit 12. The utility room receptacles stay in service.
5. LP-1 circuits 1 to 12 remain: RTU-1, lighting, sign, WH-1, pump, restroom, recorder and utility receptacles. No
work on them except the tap in note 4.
LEGEND
LP-2 circuit, exposed or in bulkhead
LP-2 circuit, above ceiling / overhead
LP-1 circuit, exposed in chase
LP-1 circuit, above ceiling / overhead
Feeder F-1, exposed
Working space, keep clear
4" square box, at machine or drop
30 A toggle disconnect
Liquidtight whip to machine
Pull box above ceiling (PB)
Duplex receptacle, 20 A, 125 V
Conduit turns up or down
(E) existing to remain   (N) new   AFF above finished floor   HR homerun   G ground   BKR breaker
REV
DATE
DESCRIPTION
0
06/17/26
Issued for landlord review
REVISIONS
OLENTANGY LAUNDRY EQUIPMENT CO.
2260 FIELDER ROAD, COLUMBUS, OH 43201
HUDSON STREET LAUNDRY - STORE REFIT
1187 E. HUDSON ST., UNIT C, COLUMBUS, OH 43211
ELECTRICAL LAYOUT PLAN
ISSUED FOR LANDLORD REVIEW. DO NOT START UNTIL COMMENTS ARE CLEARED.
JOB NO. 26-041
SCALE: AS NOTED
DATE: 06/17/26
REV: 0
DRAWN BY:
CHECKED BY:
BASE: L-1 REV C, 06/08/26
24 x 36 SHEET. PRINT AT FULL SIZE.
E-1
```
