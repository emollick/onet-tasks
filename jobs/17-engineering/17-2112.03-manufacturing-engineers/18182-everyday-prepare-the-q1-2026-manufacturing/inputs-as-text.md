# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRI\_Line\_Records\_2026-Q1.xlsx

[Open the file](inputs/BRI_Line_Records_2026-Q1.xlsx) · Excel workbook, 166 KB

**Sheet: Codes**

| Benning Road Industries - Line records export, CIS contract lines 1-4 |   |   |   |   |
|---|---|---|---|---|
| Period 1/1/2026 to 3/31/2026. Pulled 4/7/2026, B. Contreras, Production Control. |   |   |   |   |
| Production: one row per work order per shift. If the line changed over mid-shift there are two rows and the scheduled minutes are split between them. |   |   |   |   |
| Sched Min is net of lunch and breaks (full shift = 460).  Day = 6:30-3:00, 2nd = 3:00-11:30. Line 4 runs days only. |   |   |   |   |
| Good = good first time through. Rework = reworked and packed. Scrap = thrown out. Good + Rework + Scrap = Total. All in eaches. |   |   |   |   |
| Downtime: stops of 5 minutes or more, keyed at the line. Shorter stops are not logged. |   |   |   |   |
| Rejects: what the Rework and Scrap were for, by work order and shift. |   |   |   |   |
| Downtime code | Meaning | Planned? | Reject code | Meaning |
| CO | Changeover | No | SPG | Spring missing or bent |
| JAM | Station or packer jam | No | CLP | Clip cracked |
| FDR | Parts feeder stop | No | NWR | No write / skips |
| FIL | Ink fill stop | No | PRT | Print smeared, missing or off center |
| PRN | Pad printer stop | No | CAP | Cap loose or will not seat |
| MAT | Waiting on material | No | BRL | Barrel flash or short shot |
| ELC | Electrical / controls | No | LFL | Low fill |
| LBR | Short crew | No | LKG | Leaking |
| QHD | Quality hold | No | TIP | Tip damaged or not seated |
| AIR | Plant air outage | No |   |   |
| PM | Scheduled maintenance | Yes |   |   |
| MTG | Scheduled meeting | Yes |   |   |
| NOS | No order scheduled | Yes |   |   |

**Sheet: Items**

| Item | Description | Line | Line description | Rated speed (each/min) | Each per DZ |
|---|---|---|---|---|---|
| 1120-MBK | Pen, ballpoint, retractable, medium, black | 1 | Retractable pen assembly | 60 | 12 |
| 1120-FBK | Pen, ballpoint, retractable, fine, black | 1 | Retractable pen assembly | 60 | 12 |
| 1121-MBL | Pen, ballpoint, retractable, medium, blue | 1 | Retractable pen assembly | 60 | 12 |
| 2210-MBK | Pen, stick, capped, medium, black | 2 | Stick pen assembly | 75 | 12 |
| 2210-MBL | Pen, stick, capped, medium, blue | 2 | Stick pen assembly | 75 | 12 |
| 2210-MRD | Pen, stick, capped, medium, red | 2 | Stick pen assembly | 75 | 12 |
| 2212-FBK | Pen, stick, capped, fine, black | 2 | Stick pen assembly | 72 | 12 |
| 3305-CBK | Marker, permanent, chisel tip, black | 3 | Marker fill and assembly | 40 | 12 |
| 3305-FBK | Marker, permanent, fine tip, black | 3 | Marker fill and assembly | 44 | 12 |
| 3340-BBK | Marker, dry erase, bullet tip, black | 3 | Marker fill and assembly | 38 | 12 |
| 4410-YEL | Highlighter, chisel tip, yellow | 4 | Highlighter fill and assembly | 36 | 12 |
| 4412-AST | Highlighter, chisel tip, assorted colors | 4 | Highlighter fill and assembly | 32 | 12 |

**Sheet: Production**

| Date | Shift | Line | Work Order | Item | Sched Min | Total | Good | Rework | Scrap | Remark |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-02 | Day | 1 | WO-260109 | 1121-MBL | 460 | 21883 | 21604 | 138 | 141 |   |
| 2026-01-02 | Day | 2 | WO-260112 | 2212-FBK | 460 | 27668 | 27083 | 332 | 253 |   |
| 2026-01-02 | Day | 3 | WO-260114 | 3340-BBK | 460 | 14745 | 14545 | 116 | 84 |   |
| 2026-01-02 | Day | 4 | WO-260117 | 4410-YEL | 460 | 12040 | 11785 | 108 | 147 |   |
| 2026-01-02 | 2nd | 1 | WO-260109 | 1121-MBL | 460 | 23084 | 22658 | 254 | 172 |   |
| 2026-01-02 | 2nd | 2 | WO-260112 | 2212-FBK | 194 | 11259 | 11181 | 38 | 40 |   |
| 2026-01-02 | 2nd | 2 | WO-260122 | 2210-MRD | 266 | 9720 | 9498 | 107 | 115 |   |
| 2026-01-02 | 2nd | 3 | WO-260114 | 3340-BBK | 460 | 12045 | 11837 | 106 | 102 | counter reset mid-shift, hand count used |
| 2026-01-05 | Day | 1 | WO-260109 | 1121-MBL | 460 | 21707 | 21362 | 170 | 175 |   |
| 2026-01-05 | Day | 2 | WO-260122 | 2210-MRD | 460 | 26705 | 26131 | 243 | 331 |   |
| 2026-01-05 | Day | 3 | WO-260114 | 3340-BBK | 349 | 9563 | 9284 | 188 | 91 | late entry |
| 2026-01-05 | Day | 3 | WO-260125 | 3305-FBK | 111 | 2075 | 2019 | 28 | 28 |   |
| 2026-01-05 | Day | 4 | WO-260117 | 4410-YEL | 460 | 12354 | 12136 | 90 | 128 |   |
| 2026-01-05 | 2nd | 1 | WO-260109 | 1121-MBL | 460 | 22439 | 22013 | 222 | 204 |   |
| 2026-01-05 | 2nd | 2 | WO-260122 | 2210-MRD | 120 | 3507 | 3418 | 53 | 36 |   |
| 2026-01-05 | 2nd | 2 | WO-260126 | 2210-MBK | 340 | 17518 | 17059 | 200 | 259 |   |
| 2026-01-05 | 2nd | 3 | WO-260125 | 3305-FBK | 460 | 15782 | 15374 | 260 | 148 |   |
| 2026-01-06 | Day | 1 | WO-260109 | 1121-MBL | 280 | 9500 | 9293 | 101 | 106 |   |
| 2026-01-06 | Day | 1 | WO-260127 | 1120-MBK | 180 | 7104 | 6978 | 61 | 65 |   |
| 2026-01-06 | Day | 2 | WO-260126 | 2210-MBK | 460 | 30869 | 30129 | 341 | 399 |   |
| 2026-01-06 | Day | 3 | WO-260125 | 3305-FBK | 460 | 17068 | 16503 | 332 | 233 |   |
| 2026-01-06 | Day | 4 | WO-260117 | 4410-YEL | 460 | 11670 | 11376 | 107 | 187 |   |
| 2026-01-06 | 2nd | 1 | WO-260127 | 1120-MBK | 460 | 21727 | 21307 | 213 | 207 |   |
| 2026-01-06 | 2nd | 2 | WO-260128 | 2210-MBL | 460 | 22493 | 22137 | 225 | 131 |   |
| 2026-01-06 | 2nd | 3 | WO-260125 | 3305-FBK | 460 | 15971 | 15518 | 288 | 165 |   |
| 2026-01-07 | Day | 1 | WO-260127 | 1120-MBK | 460 | 22239 | 21725 | 223 | 291 |   |
| 2026-01-07 | Day | 2 | WO-260133 | 2210-MRD | 460 | 18587 | 18310 | 89 | 188 |   |
| 2026-01-07 | Day | 3 | WO-260125 | 3305-FBK | 312 | 12919 | 12614 | 171 | 134 |   |
| 2026-01-07 | Day | 3 | WO-260134 | 3305-CBK | 148 | 2188 | 2137 | 30 | 21 |   |
| 2026-01-07 | Day | 4 | WO-260117 | 4410-YEL | 460 | 13492 | 13268 | 160 | 64 |   |
| 2026-01-07 | 2nd | 1 | WO-260127 | 1120-MBK | 460 | 21922 | 21661 | 128 | 133 |   |
| 2026-01-07 | 2nd | 2 | WO-260133 | 2210-MRD | 226 | 11490 | 11280 | 88 | 122 |   |
| 2026-01-07 | 2nd | 2 | WO-260139 | 2210-MBK | 234 | 10353 | 10101 | 113 | 139 |   |
| 2026-01-07 | 2nd | 3 | WO-260134 | 3305-CBK | 460 | 14232 | 13773 | 256 | 203 |   |
| 2026-01-08 | Day | 1 | WO-260127 | 1120-MBK | 460 | 20728 | 20060 | 425 | 243 |   |
| 2026-01-08 | Day | 2 | WO-260139 | 2210-MBK | 460 | 26862 | 26193 | 270 | 399 |   |
| 2026-01-08 | Day | 3 | WO-260134 | 3305-CBK | 292 | 10578 | 10345 | 126 | 107 |   |
| 2026-01-08 | Day | 3 | WO-260144 | 3305-FBK | 168 | 2969 | 2858 | 52 | 59 |   |
| 2026-01-08 | Day | 4 | WO-260117 | 4410-YEL | 460 | 12657 | 12362 | 149 | 146 |   |
| 2026-01-08 | 2nd | 1 | WO-260127 | 1120-MBK | 195 | 9153 | 9107 | 28 | 18 |   |
| 2026-01-08 | 2nd | 1 | WO-260148 | 1120-FBK | 265 | 10095 | 9965 | 61 | 69 |   |
| 2026-01-08 | 2nd | 2 | WO-260139 | 2210-MBK | 156 | 5307 | 5185 | 58 | 64 |   |
| 2026-01-08 | 2nd | 2 | WO-260153 | 2210-MRD | 304 | 13750 | 13456 | 170 | 124 |   |
| 2026-01-08 | 2nd | 3 | WO-260144 | 3305-FBK | 460 | 16115 | 15834 | 177 | 104 |   |
| 2026-01-09 | Day | 1 | WO-260148 | 1120-FBK | 460 | 16454 | 16246 | 97 | 111 |   |
| 2026-01-09 | Day | 2 | WO-260153 | 2210-MRD | 460 | 25624 | 25216 | 208 | 200 |   |
| 2026-01-09 | Day | 3 | WO-260144 | 3305-FBK | 460 | 12036 | 11696 | 196 | 144 |   |
| 2026-01-09 | Day | 4 | WO-260117 | 4410-YEL | 460 | 10194 | 10066 | 43 | 85 |   |
| 2026-01-09 | 2nd | 1 | WO-260148 | 1120-FBK | 227 | 13203 | 12921 | 131 | 151 |   |
| 2026-01-09 | 2nd | 1 | WO-260156 | 1121-MBL | 233 | 8190 | 7958 | 110 | 122 |   |
| 2026-01-09 | 2nd | 2 | WO-260157 | 2210-MBK | 460 | 25269 | 24792 | 217 | 260 |   |
| 2026-01-09 | 2nd | 3 | WO-260144 | 3305-FBK | 280 | 11103 | 10914 | 103 | 86 |   |
| 2026-01-09 | 2nd | 3 | WO-260160 | 3340-BBK | 180 | 3686 | 3576 | 61 | 49 |   |
| 2026-01-12 | Day | 1 | WO-260156 | 1121-MBL | 460 | 23445 | 23046 | 212 | 187 |   |
| 2026-01-12 | Day | 2 | WO-260165 | 2210-MRD | 460 | 24090 | 23473 | 296 | 321 |   |
| 2026-01-12 | Day | 3 | WO-260160 | 3340-BBK | 460 | 13606 | 13216 | 186 | 204 |   |
| 2026-01-12 | Day | 4 | WO-260166 | 4412-AST | 460 | 10823 | 10507 | 101 | 215 |   |
| 2026-01-12 | 2nd | 1 | WO-260156 | 1121-MBL | 460 | 18026 | 17659 | 246 | 121 |   |
| 2026-01-12 | 2nd | 2 | WO-260165 | 2210-MRD | 118 | 8094 | 7927 | 56 | 111 |   |

… (462 more rows in the original file)

**Sheet: Downtime**

| Date | Shift | Line | Work Order | Code | Start | Min | Comment |
|---|---|---|---|---|---|---|---|
| 2026-01-02 | Day | 1 | WO-260109 | JAM | 06:55 | 13 | carton jam at packer |
| 2026-01-02 | Day | 1 | WO-260109 | JAM | 07:19 | 8 | jam at station 4 |
| 2026-01-02 | Day | 1 | WO-260109 | ELC | 08:54 | 29 | guard switch |
| 2026-01-02 | Day | 1 | WO-260109 | FDR | 10:15 | 7 | tip feeder stalled |
| 2026-01-02 | Day | 1 | WO-260109 | FDR | 10:45 | 16 | spring bowl starved |
| 2026-01-02 | Day | 1 | WO-260109 | PRN | 14:50 | 9 | print off center, reset |
| 2026-01-02 | Day | 2 | WO-260112 | FDR | 09:38 | 19 | track plugged |
| 2026-01-02 | Day | 2 | WO-260112 | JAM | 10:27 | 8 | carton jam at packer |
| 2026-01-02 | Day | 2 | WO-260112 | JAM | 13:50 | 7 | jam at station 4 |
| 2026-01-02 | Day | 3 | WO-260114 | MAT | 07:39 | 11 | no forklift |
| 2026-01-02 | Day | 3 | WO-260114 | FDR | 12:04 | 8 | track plugged |
| 2026-01-02 | Day | 3 | WO-260114 | FDR | 12:18 | 12 |   |
| 2026-01-02 | Day | 4 | WO-260117 | PM | 08:51 | 50 | weekly PM |
| 2026-01-02 | Day | 4 | WO-260117 | JAM | 10:10 | 12 | boxer jam |
| 2026-01-02 | Day | 4 | WO-260117 | FIL | 12:22 | 39 | fill weights low, re-set |
| 2026-01-02 | Day | 4 | WO-260117 | FIL | 13:38 | 8 | purge and reprime |
| 2026-01-02 | 2nd | 1 | WO-260109 | PRN | 18:08 | 8 | print off center, reset |
| 2026-01-02 | 2nd | 1 | WO-260109 | FDR | 18:47 | 15 | barrel hopper bridging |
| 2026-01-02 | 2nd | 1 | WO-260109 | JAM | 19:10 | 5 | jam infeed starwheel |
| 2026-01-02 | 2nd | 1 | WO-260109 | FDR | 20:54 | 14 | tip feeder stalled |
| 2026-01-02 | 2nd | 2 | WO-260112 | FDR | 16:10 | 18 | bowl feeder jam, cleared |
| 2026-01-02 | 2nd | 2 | WO-260112 | QHD | 16:44 | 10 | QA hold - write test recheck |
| 2026-01-02 | 2nd | 2 | WO-260122 | CO | 18:24 | 55 | 2212-FBK to 2210-MRD |
| 2026-01-02 | 2nd | 2 | WO-260122 | FDR | 20:23 | 10 | bowl feeder jam, cleared |
| 2026-01-02 | 2nd | 2 | WO-260122 | LBR | 20:58 | 30 | paratransit late, start delayed |
| 2026-01-02 | 2nd | 2 | WO-260122 | FDR | 21:44 | 14 | spring bowl starved |
| 2026-01-02 | 2nd | 2 | WO-260122 | PRN | 22:30 | 15 | pad swap |
| 2026-01-02 | 2nd | 3 | WO-260114 | PRN | 15:35 | 23 | print off center, reset |
| 2026-01-02 | 2nd | 3 | WO-260114 | JAM | 16:10 | 14 | jam at station 4 |
| 2026-01-02 | 2nd | 3 | WO-260114 | FIL | 17:59 | 48 | cleaned up leak under filler |
| 2026-01-02 | 2nd | 3 | WO-260114 | FDR | 22:50 | 27 | bowl amplitude drifted, reset |
| 2026-01-05 | Day | 1 | WO-260109 | MTG | 06:30 | 30 | monthly safety mtg |
| 2026-01-05 | Day | 1 | WO-260109 | PRN | 08:47 | 12 | pad swap |
| 2026-01-05 | Day | 1 | WO-260109 | JAM | 12:17 | 6 | jam at station 7, reset |
| 2026-01-05 | Day | 1 | WO-260109 | JAM | 12:52 | 8 | double barrel in nest |
| 2026-01-05 | Day | 1 | WO-260109 | JAM | 13:07 | 16 | double barrel in nest |
| 2026-01-05 | Day | 2 | WO-260122 | MTG | 06:30 | 30 | monthly safety mtg |
| 2026-01-05 | Day | 2 | WO-260122 | JAM | 08:36 | 10 | nest 11 jam again |
| 2026-01-05 | Day | 2 | WO-260122 | QHD | 10:10 | 26 | QA hold, cap fit |
| 2026-01-05 | Day | 2 | WO-260122 | PRN | 14:38 | 15 |   |
| 2026-01-05 | Day | 3 | WO-260114 | MTG | 06:30 | 30 | monthly safety mtg |
| 2026-01-05 | Day | 3 | WO-260114 | JAM | 08:07 | 11 | carton jam at packer |
| 2026-01-05 | Day | 3 | WO-260114 | JAM | 09:40 | 7 | nest 11 jam again |
| 2026-01-05 | Day | 3 | WO-260114 | FIL | 10:45 | 30 | head 3 dripping |
| 2026-01-05 | Day | 3 | WO-260125 | CO | 12:59 | 54 | 3340-BBK to 3305-FBK |
| 2026-01-05 | Day | 3 | WO-260125 | JAM | 14:19 | 6 | jam at station 7, reset |
| 2026-01-05 | Day | 4 | WO-260117 | MTG | 06:30 | 30 | monthly safety mtg |
| 2026-01-05 | Day | 4 | WO-260117 | LBR | 08:03 | 50 | paratransit late, start delayed |
| 2026-01-05 | 2nd | 1 | WO-260109 | MTG | 15:00 | 30 | monthly safety mtg |
| 2026-01-05 | 2nd | 1 | WO-260109 | JAM | 15:49 | 9 |   |
| 2026-01-05 | 2nd | 1 | WO-260109 | JAM | 22:26 | 17 | boxer jam |
| 2026-01-05 | 2nd | 2 | WO-260122 | MTG | 15:00 | 30 | monthly safety mtg |
| 2026-01-05 | 2nd | 2 | WO-260122 | LBR | 15:43 | 35 | 2 short, line held |
| 2026-01-05 | 2nd | 2 | WO-260122 | JAM | 16:53 | 5 | nest 11 jam again |
| 2026-01-05 | 2nd | 2 | WO-260126 | CO | 17:00 | 70 | 2210-MRD to 2210-MBK |
| 2026-01-05 | 2nd | 2 | WO-260126 | JAM | 18:55 | 7 | carton jam at packer |
| 2026-01-05 | 2nd | 2 | WO-260126 | JAM | 22:04 | 5 | nest 11 jam again |
| 2026-01-05 | 2nd | 3 | WO-260125 | MTG | 15:00 | 30 | monthly safety mtg |
| 2026-01-05 | 2nd | 3 | WO-260125 | FDR | 16:34 | 18 | track plugged |

… (1,871 more rows in the original file)

**Sheet: Rejects**

| Date | Shift | Line | Work Order | Code | Qty |
|---|---|---|---|---|---|
| 2026-01-02 | Day | 1 | WO-260109 | SPG | 110 |
| 2026-01-02 | Day | 1 | WO-260109 | PRT | 71 |
| 2026-01-02 | Day | 1 | WO-260109 | CLP | 45 |
| 2026-01-02 | Day | 1 | WO-260109 | NWR | 53 |
| 2026-01-02 | Day | 2 | WO-260112 | CAP | 164 |
| 2026-01-02 | Day | 2 | WO-260112 | PRT | 216 |
| 2026-01-02 | Day | 2 | WO-260112 | NWR | 95 |
| 2026-01-02 | Day | 2 | WO-260112 | BRL | 110 |
| 2026-01-02 | Day | 3 | WO-260114 | LFL | 69 |
| 2026-01-02 | Day | 3 | WO-260114 | LKG | 43 |
| 2026-01-02 | Day | 3 | WO-260114 | CAP | 21 |
| 2026-01-02 | Day | 3 | WO-260114 | PRT | 44 |
| 2026-01-02 | Day | 3 | WO-260114 | TIP | 23 |
| 2026-01-02 | Day | 4 | WO-260117 | LFL | 101 |
| 2026-01-02 | Day | 4 | WO-260117 | CAP | 50 |
| 2026-01-02 | Day | 4 | WO-260117 | PRT | 49 |
| 2026-01-02 | Day | 4 | WO-260117 | TIP | 55 |
| 2026-01-02 | 2nd | 1 | WO-260109 | SPG | 38 |
| 2026-01-02 | 2nd | 1 | WO-260109 | PRT | 100 |
| 2026-01-02 | 2nd | 1 | WO-260109 | CLP | 160 |
| 2026-01-02 | 2nd | 1 | WO-260109 | NWR | 128 |
| 2026-01-02 | 2nd | 2 | WO-260112 | CAP | 32 |
| 2026-01-02 | 2nd | 2 | WO-260112 | PRT | 32 |
| 2026-01-02 | 2nd | 2 | WO-260112 | NWR | 6 |
| 2026-01-02 | 2nd | 2 | WO-260112 | BRL | 8 |
| 2026-01-02 | 2nd | 2 | WO-260122 | CAP | 63 |
| 2026-01-02 | 2nd | 2 | WO-260122 | PRT | 87 |
| 2026-01-02 | 2nd | 2 | WO-260122 | NWR | 61 |
| 2026-01-02 | 2nd | 2 | WO-260122 | BRL | 11 |
| 2026-01-02 | 2nd | 3 | WO-260114 | LFL | 71 |
| 2026-01-02 | 2nd | 3 | WO-260114 | LKG | 38 |
| 2026-01-02 | 2nd | 3 | WO-260114 | CAP | 22 |
| 2026-01-02 | 2nd | 3 | WO-260114 | PRT | 49 |
| 2026-01-02 | 2nd | 3 | WO-260114 | TIP | 28 |
| 2026-01-05 | Day | 1 | WO-260109 | SPG | 76 |
| 2026-01-05 | Day | 1 | WO-260109 | PRT | 112 |
| 2026-01-05 | Day | 1 | WO-260109 | CLP | 76 |
| 2026-01-05 | Day | 1 | WO-260109 | NWR | 81 |
| 2026-01-05 | Day | 2 | WO-260122 | CAP | 128 |
| 2026-01-05 | Day | 2 | WO-260122 | PRT | 194 |
| 2026-01-05 | Day | 2 | WO-260122 | NWR | 112 |
| 2026-01-05 | Day | 2 | WO-260122 | BRL | 140 |
| 2026-01-05 | Day | 3 | WO-260114 | LFL | 82 |
| 2026-01-05 | Day | 3 | WO-260114 | LKG | 74 |
| 2026-01-05 | Day | 3 | WO-260114 | CAP | 69 |
| 2026-01-05 | Day | 3 | WO-260114 | PRT | 37 |
| 2026-01-05 | Day | 3 | WO-260114 | TIP | 17 |
| 2026-01-05 | Day | 3 | WO-260125 | LFL | 25 |
| 2026-01-05 | Day | 3 | WO-260125 | LKG | 10 |
| 2026-01-05 | Day | 3 | WO-260125 | CAP | 8 |
| 2026-01-05 | Day | 3 | WO-260125 | PRT | 10 |
| 2026-01-05 | Day | 3 | WO-260125 | TIP | 3 |
| 2026-01-05 | Day | 4 | WO-260117 | LFL | 45 |
| 2026-01-05 | Day | 4 | WO-260117 | CAP | 82 |
| 2026-01-05 | Day | 4 | WO-260117 | PRT | 29 |
| 2026-01-05 | Day | 4 | WO-260117 | TIP | 62 |
| 2026-01-05 | 2nd | 1 | WO-260109 | SPG | 149 |
| 2026-01-05 | 2nd | 1 | WO-260109 | PRT | 91 |
| 2026-01-05 | 2nd | 1 | WO-260109 | CLP | 23 |

… (2,165 more rows in the original file)

## BRI\_Monthly\_History\_Apr-Dec\_2025.xlsx

[Open the file](inputs/BRI_Monthly_History_Apr-Dec_2025.xlsx) · Excel workbook, 17 KB

**Sheet: Line monthly**

| Month | Line | Planned Production Min | Run Min | Units at Rated Speed, Min | Total Units | Good First Time | Rework | Scrap | OEE |
|---|---|---|---|---|---|---|---|---|---|
| 2025-04-01 | 1 | 20050 | 16355 | 15384 | 917089 | 899967 | 8941 | 8181 | 0.753 |
| 2025-04-01 | 2 | 20015 | 14701 | 13511 | 1010463 | 988925 | 10359 | 11179 | 0.6607 |
| 2025-04-01 | 3 | 20005 | 16187 | 14849 | 606662 | 592892 | 7883 | 5887 | 0.7254 |
| 2025-04-01 | 4 | 9895 | 8005 | 7258 | 252960 | 247513 | 2755 | 2692 | 0.7177 |
| 2025-05-01 | 1 | 19130 | 15705 | 14545 | 873597 | 857114 | 8760 | 7723 | 0.746 |
| 2025-05-01 | 2 | 19120 | 14329 | 13238 | 985259 | 964384 | 10141 | 10734 | 0.6777 |
| 2025-05-01 | 3 | 19105 | 15541 | 14182 | 578756 | 566282 | 7190 | 5284 | 0.7263 |
| 2025-05-01 | 4 | 9435 | 7596 | 6961 | 242989 | 237906 | 2351 | 2732 | 0.7224 |
| 2025-06-01 | 1 | 18175 | 14831 | 13716 | 820061 | 804808 | 7886 | 7367 | 0.7406 |
| 2025-06-01 | 2 | 18175 | 13421 | 12385 | 915267 | 895736 | 9847 | 9684 | 0.6669 |
| 2025-06-01 | 3 | 18170 | 14709 | 13428 | 548038 | 535493 | 7346 | 5199 | 0.7221 |
| 2025-06-01 | 4 | 8965 | 7346 | 6695 | 234968 | 230034 | 2360 | 2574 | 0.7311 |
| 2025-07-01 | 1 | 19120 | 15799 | 14786 | 880420 | 863032 | 9649 | 7739 | 0.7581 |
| 2025-07-01 | 2 | 19090 | 14392 | 13331 | 997746 | 976400 | 10177 | 11169 | 0.6834 |
| 2025-07-01 | 3 | 19085 | 15397 | 14093 | 571671 | 558077 | 7580 | 6014 | 0.7209 |
| 2025-07-01 | 4 | 9450 | 7655 | 6980 | 240785 | 235633 | 2624 | 2528 | 0.7228 |
| 2025-08-01 | 1 | 19130 | 15698 | 14538 | 865654 | 849788 | 8574 | 7292 | 0.746 |
| 2025-08-01 | 2 | 19125 | 14260 | 13176 | 983601 | 962593 | 10040 | 10968 | 0.6742 |
| 2025-08-01 | 3 | 19090 | 15541 | 14196 | 581301 | 568514 | 7263 | 5524 | 0.7273 |
| 2025-08-01 | 4 | 9425 | 7556 | 6904 | 240710 | 235552 | 2561 | 2597 | 0.7168 |
| 2025-09-01 | 1 | 19090 | 15794 | 14711 | 886604 | 870299 | 8580 | 7725 | 0.7564 |
| 2025-09-01 | 2 | 19090 | 14333 | 13151 | 981605 | 961661 | 9253 | 10691 | 0.6749 |
| 2025-09-01 | 3 | 19085 | 15602 | 14156 | 577852 | 564064 | 7642 | 6146 | 0.724 |
| 2025-09-01 | 4 | 9415 | 7676 | 7062 | 246434 | 241137 | 2597 | 2700 | 0.734 |
| 2025-10-01 | 1 | 20035 | 16402 | 15210 | 906794 | 889984 | 8950 | 7860 | 0.7451 |
| 2025-10-01 | 2 | 20005 | 15080 | 14008 | 1047245 | 1025325 | 10673 | 11247 | 0.6856 |
| 2025-10-01 | 3 | 20010 | 16295 | 14841 | 602613 | 587519 | 8579 | 6515 | 0.7231 |
| 2025-10-01 | 4 | 9880 | 8043 | 7347 | 256844 | 251441 | 2683 | 2720 | 0.728 |
| 2025-11-01 | 1 | 15425 | 12827 | 11994 | 721593 | 707352 | 7702 | 6539 | 0.7622 |
| 2025-11-01 | 2 | 15450 | 11391 | 10502 | 779638 | 762561 | 8405 | 8672 | 0.6649 |
| 2025-11-01 | 3 | 15435 | 12365 | 11324 | 463141 | 451299 | 7046 | 4796 | 0.7149 |
| 2025-11-01 | 4 | 7585 | 6188 | 5654 | 196280 | 192124 | 1952 | 2204 | 0.7296 |
| 2025-12-01 | 1 | 19105 | 15777 | 14762 | 881600 | 864119 | 8981 | 8500 | 0.7574 |
| 2025-12-01 | 2 | 19125 | 14434 | 13357 | 997966 | 976855 | 9915 | 11196 | 0.6836 |
| 2025-12-01 | 3 | 19100 | 15160 | 13783 | 561224 | 545714 | 8714 | 6796 | 0.7017 |
| 2025-12-01 | 4 | 9430 | 7705 | 7045 | 246482 | 240817 | 2838 | 2827 | 0.7299 |

**Sheet: Downtime monthly**

| Month | Line | Code | Cause | Unplanned Min |
|---|---|---|---|---|
| 2025-04-01 | 1 | CO | Changeover | 398 |
| 2025-04-01 | 1 | FDR | Parts feeder stop | 1419 |
| 2025-04-01 | 1 | JAM | Station or packer jam | 625 |
| 2025-04-01 | 1 | PRN | Pad printer stop | 370 |
| 2025-04-01 | 1 | MAT | Waiting on material | 364 |
| 2025-04-01 | 1 | ELC | Electrical / controls | 215 |
| 2025-04-01 | 1 | LBR | Short crew | 185 |
| 2025-04-01 | 1 | QHD | Quality hold | 119 |
| 2025-04-01 | 2 | CO | Changeover | 2106 |
| 2025-04-01 | 2 | JAM | Station or packer jam | 909 |
| 2025-04-01 | 2 | FDR | Parts feeder stop | 696 |
| 2025-04-01 | 2 | PRN | Pad printer stop | 659 |
| 2025-04-01 | 2 | MAT | Waiting on material | 434 |
| 2025-04-01 | 2 | ELC | Electrical / controls | 130 |
| 2025-04-01 | 2 | LBR | Short crew | 276 |
| 2025-04-01 | 2 | QHD | Quality hold | 104 |
| 2025-04-01 | 3 | CO | Changeover | 647 |
| 2025-04-01 | 3 | FIL | Ink fill stop | 777 |
| 2025-04-01 | 3 | JAM | Station or packer jam | 645 |
| 2025-04-01 | 3 | FDR | Parts feeder stop | 410 |
| 2025-04-01 | 3 | MAT | Waiting on material | 472 |
| 2025-04-01 | 3 | PRN | Pad printer stop | 281 |
| 2025-04-01 | 3 | ELC | Electrical / controls | 158 |
| 2025-04-01 | 3 | LBR | Short crew | 244 |
| 2025-04-01 | 3 | QHD | Quality hold | 184 |
| 2025-04-01 | 4 | CO | Changeover | 174 |
| 2025-04-01 | 4 | FIL | Ink fill stop | 374 |
| 2025-04-01 | 4 | JAM | Station or packer jam | 444 |
| 2025-04-01 | 4 | LBR | Short crew | 381 |
| 2025-04-01 | 4 | MAT | Waiting on material | 233 |
| 2025-04-01 | 4 | PRN | Pad printer stop | 160 |
| 2025-04-01 | 4 | ELC | Electrical / controls | 80 |
| 2025-04-01 | 4 | QHD | Quality hold | 44 |
| 2025-05-01 | 1 | CO | Changeover | 348 |
| 2025-05-01 | 1 | FDR | Parts feeder stop | 1101 |
| 2025-05-01 | 1 | JAM | Station or packer jam | 876 |
| 2025-05-01 | 1 | PRN | Pad printer stop | 331 |
| 2025-05-01 | 1 | MAT | Waiting on material | 352 |
| 2025-05-01 | 1 | ELC | Electrical / controls | 163 |
| 2025-05-01 | 1 | LBR | Short crew | 156 |
| 2025-05-01 | 1 | QHD | Quality hold | 98 |
| 2025-05-01 | 2 | CO | Changeover | 1678 |
| 2025-05-01 | 2 | JAM | Station or packer jam | 911 |
| 2025-05-01 | 2 | FDR | Parts feeder stop | 703 |
| 2025-05-01 | 2 | PRN | Pad printer stop | 625 |
| 2025-05-01 | 2 | MAT | Waiting on material | 412 |
| 2025-05-01 | 2 | ELC | Electrical / controls | 112 |
| 2025-05-01 | 2 | LBR | Short crew | 259 |
| 2025-05-01 | 2 | QHD | Quality hold | 91 |
| 2025-05-01 | 3 | CO | Changeover | 550 |
| 2025-05-01 | 3 | FIL | Ink fill stop | 710 |
| 2025-05-01 | 3 | JAM | Station or packer jam | 609 |
| 2025-05-01 | 3 | FDR | Parts feeder stop | 470 |
| 2025-05-01 | 3 | MAT | Waiting on material | 364 |
| 2025-05-01 | 3 | PRN | Pad printer stop | 289 |
| 2025-05-01 | 3 | ELC | Electrical / controls | 166 |
| 2025-05-01 | 3 | LBR | Short crew | 242 |
| 2025-05-01 | 3 | QHD | Quality hold | 164 |
| 2025-05-01 | 4 | CO | Changeover | 198 |

… (238 more rows in the original file)

**Sheet: Delivery and receipts**

| Month | Line | Releases Due | Complete On Time | DZ Received | DZ Rejected |
|---|---|---|---|---|---|
| 2025-04-01 | 1 | 11 | 11 | 74472 | 24 |
| 2025-04-01 | 2 | 12 | 11 | 80760 | 0 |
| 2025-04-01 | 3 | 10 | 10 | 48576 | 0 |
| 2025-04-01 | 4 | 5 | 5 | 20688 | 0 |
| 2025-05-01 | 1 | 9 | 9 | 71448 | 0 |
| 2025-05-01 | 2 | 11 | 11 | 78312 | 0 |
| 2025-05-01 | 3 | 9 | 9 | 47184 | 36 |
| 2025-05-01 | 4 | 6 | 6 | 19584 | 0 |
| 2025-06-01 | 1 | 9 | 9 | 65016 | 0 |
| 2025-06-01 | 2 | 12 | 12 | 73392 | 48 |
| 2025-06-01 | 3 | 10 | 9 | 44808 | 0 |
| 2025-06-01 | 4 | 6 | 6 | 18864 | 0 |
| 2025-07-01 | 1 | 10 | 10 | 70632 | 0 |
| 2025-07-01 | 2 | 11 | 10 | 79968 | 0 |
| 2025-07-01 | 3 | 10 | 10 | 46704 | 24 |
| 2025-07-01 | 4 | 4 | 4 | 19368 | 0 |
| 2025-08-01 | 1 | 11 | 10 | 69216 | 0 |
| 2025-08-01 | 2 | 10 | 10 | 78648 | 0 |
| 2025-08-01 | 3 | 10 | 10 | 47544 | 0 |
| 2025-08-01 | 4 | 4 | 4 | 19080 | 48 |
| 2025-09-01 | 1 | 11 | 11 | 70752 | 0 |
| 2025-09-01 | 2 | 10 | 10 | 78816 | 36 |
| 2025-09-01 | 3 | 10 | 10 | 47256 | 0 |
| 2025-09-01 | 4 | 6 | 6 | 20088 | 0 |
| 2025-10-01 | 1 | 11 | 11 | 73440 | 0 |
| 2025-10-01 | 2 | 10 | 9 | 83304 | 0 |
| 2025-10-01 | 3 | 8 | 8 | 48792 | 36 |
| 2025-10-01 | 4 | 6 | 6 | 20760 | 0 |
| 2025-11-01 | 1 | 11 | 11 | 58536 | 24 |
| 2025-11-01 | 2 | 10 | 10 | 62880 | 0 |
| 2025-11-01 | 3 | 10 | 10 | 37800 | 0 |
| 2025-11-01 | 4 | 4 | 3 | 15912 | 0 |
| 2025-12-01 | 1 | 10 | 10 | 71064 | 0 |
| 2025-12-01 | 2 | 11 | 10 | 81144 | 0 |
| 2025-12-01 | 3 | 9 | 9 | 45216 | 60 |
| 2025-12-01 | 4 | 4 | 4 | 19968 | 0 |

## BRI\_Performance\_Report\_2025-Q4.docx

[Open the file](inputs/BRI_Performance_Report_2025-Q4.docx) · Word document, 91 KB

Fourth quarter 2025 (October to December) \| Agreement CIS-2025-0418, Lines 1 to 4  
Prepared for Chesapeake Institutional Supply Company by Benning Road Industries, Manufacturing Engineering  
Grace Turner, January 14, 2026

#### 1. Summary

OEE was 71.8% for the quarter, just under the 72.0% target and level with the third quarter (71.9%). First-pass yield, scrap, on-time delivery and received quality all met target. 101 of 104 releases arrived complete and on time.

Line 2 is what holds OEE down. It ran at 67.9%, and changeovers took 4,701 minutes there, more than a third of its downtime. Quick-change tooling is on order and goes live in the first quarter. Line 3 also needs watching: its OEE slipped from 72.3% in October to 70.2% in December as the ink fill heads wore. A rebuild kit is on order.

#### 2. Scorecard

| **Measure**               | **Target** | **Oct** | **Nov** | **Dec** | **Q4 2025** | **Q3 2025** | **Q4 result** |
|---------------------------|------------|---------|---------|---------|-------------|-------------|---------------|
| OEE                       | ≥ 72.0%    | 72.0%   | 71.6%   | 71.7%   | 71.8%       | 71.9%       | Missed        |
| First-pass yield          | ≥ 97.5%    | 97.9%   | 97.8%   | 97.8%   | 97.8%       | 97.9%       | Met           |
| Scrap rate                | ≤ 1.2%     | 1.0%    | 1.0%    | 1.1%    | 1.0%        | 1.0%        | Met           |
| On-time complete delivery | ≥ 95.0%    | 97.1%   | 97.1%   | 97.1%   | 97.1%       | 98.1%       | Met           |
| Received quality (PPM)    | ≤ 500      | 159     | 137     | 276     | 194         | 167         | Met           |

#### 3. OEE by line

| **Line**           | **Oct**   | **Nov**   | **Dec**   | **Q4 OEE** | **Availability** | **Performance** | **Quality** |
|--------------------|-----------|-----------|-----------|------------|------------------|-----------------|-------------|
| 1 Retractable pens | 74.5%     | 76.2%     | 75.7%     | 75.4%      | 82.5%            | 93.2%           | 98.1%       |
| 2 Stick pens       | 68.6%     | 66.5%     | 68.4%     | 67.9%      | 74.9%            | 92.6%           | 97.9%       |
| 3 Markers          | 72.3%     | 71.5%     | 70.2%     | 71.3%      | 80.3%            | 91.2%           | 97.4%       |
| 4 Highlighters     | 72.8%     | 73.0%     | 73.0%     | 72.9%      | 81.6%            | 91.4%           | 97.8%       |
| **All lines**      | **72.0%** | **71.6%** | **71.7%** | **71.8%**  | **79.6%**        | **92.2%**       | **97.8%**   |

#### 4. Trend, April to December 2025

(picture)

#### 5. Unplanned downtime

Unplanned downtime came to 38,918 minutes. The five largest causes made up 77.6% of it. Line 2 made 82 changeovers at an average of 57 minutes.

| **Cause**             | **Q4 min** | **Share** | **Q3 min** |
|-----------------------|------------|-----------|------------|
| Changeover            | 8,000      | 20.6%     | 8,260      |
| Station or packer jam | 7,868      | 20.2%     | 7,983      |
| Parts feeder stop     | 6,484      | 16.7%     | 6,917      |
| Waiting on material   | 4,093      | 10.5%     | 4,230      |
| Pad printer stop      | 3,764      | 9.7%      | 4,045      |

| **Line** | **Largest**                      | **Second**                       | **Third**                        |
|----------|----------------------------------|----------------------------------|----------------------------------|
| Line 1   | Parts feeder stop, 3,293 min     | Station or packer jam, 2,057 min | Pad printer stop, 1,043 min      |
| Line 2   | Changeover, 4,701 min            | Station or packer jam, 2,980 min | Parts feeder stop, 1,975 min     |
| Line 3   | Ink fill stop, 2,135 min         | Changeover, 1,806 min            | Station or packer jam, 1,748 min |
| Line 4   | Station or packer jam, 1,083 min | Ink fill stop, 1,068 min         | Short crew, 1,031 min            |

#### 6. First-pass yield and scrap

| **Line** | **FPY Oct** | **FPY Nov** | **FPY Dec** | **Q4 FPY** | **Q4 scrap** |
|----------|-------------|-------------|-------------|------------|--------------|
| Line 1   | 98.1%       | 98.0%       | 98.0%       | 98.1%      | 0.9%         |
| Line 2   | 97.9%       | 97.8%       | 97.9%       | 97.9%      | 1.1%         |
| Line 3   | 97.5%       | 97.4%       | 97.2%       | 97.4%      | 1.1%         |
| Line 4   | 97.9%       | 97.9%       | 97.7%       | 97.8%      | 1.1%         |

Low fill was the main reject reason on Line 3. On Line 2 it was cap fit, and on Line 1 print and missing springs.

#### 7. Delivery and received quality

| **Release** | **Product**              | **Required** | **Complete** | **Reason**                       |
|-------------|--------------------------|--------------|--------------|----------------------------------|
| R25-1014    | Stick pen, medium, red   | 10/15/2025   | 10/17/2025   | Changeover overrun, missed truck |
| R25-1163    | Highlighter, assorted    | 11/19/2025   | 11/21/2025   | Waiting on cartons               |
| R25-1240    | Stick pen, medium, black | 12/10/2025   | 12/11/2025   | Carrier delay                    |

| **DR**    | **Product**                   | **DZ rejected** | **Reason**     | **Status**       |
|-----------|-------------------------------|-----------------|----------------|------------------|
| DR-25-041 | Marker, dry erase             | 36              | Leaking in box | Credited, closed |
| DR-25-046 | Retractable pen, medium, blue | 24              | Print smeared  | Credited, closed |
| DR-25-052 | Marker, permanent, chisel     | 60              | Low ink        | Credited, closed |

#### 8. Open actions

| **Action** | **What**                                                                       | **Owner**    | **Due**   |
|------------|--------------------------------------------------------------------------------|--------------|-----------|
| A-25-11    | Line 2: fit quick-change tooling to cut changeover time                        | D. Sanders   | 1/31/2026 |
| A-25-14    | Line 1: retool the spring feeder bowl to cut feeder stops                      | D. Sanders   | 3/13/2026 |
| A-25-16    | All lines: weekly call-off with the carton supplier to cut waiting on material | B. Contreras | 2/27/2026 |
| A-25-17    | Line 3: rebuild all eight ink fill heads                                       | D. Sanders   | 2/27/2026 |

## CIS\_Receiving\_Log\_BRI\_2026-Q1.xlsx

[Open the file](inputs/CIS_Receiving_Log_BRI_2026-Q1.xlsx) · Excel workbook, 11 KB

**Sheet: Receipts**

| Chesapeake Institutional Supply - Landover distribution center receiving log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Vendor 20418 Benning Road Industries   \|   Blanket PO 4500-71826   \|   Receipts through 4/8/2026   \|   Quantities in DZ |   |   |   |   |   |   |   |   |   |   |
| Run by D. Lawrence, Receiving Quality |   |   |   |   |   |   |   |   |   |   |
| Release | Item | Description | Qty Ordered | Required Date | Receipt No. | Receipt Date | Qty Received | Qty Rejected | DR No. | Note |
| R26-0106 | 1121-MBL | Pen, ballpoint, retractable, medium, blue | 7440 | 2026-01-06 | 88425 | 2025-12-30 | 7440 | 0 |   |   |
| R26-0111 | 3305-FBK | Marker, permanent, fine tip, black | 6000 | 2026-01-06 | 88435 | 2025-12-30 | 6000 | 0 |   |   |
| R26-0114 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 6720 | 2026-01-07 | 88439 | 2025-12-31 | 6720 | 0 |   |   |
| R26-0103 | 1120-FBK | Pen, ballpoint, retractable, fine, black | 5520 | 2026-01-06 | 88443 | 2026-01-02 | 5520 | 0 |   |   |
| R26-0121 | 3340-BBK | Marker, dry erase, bullet tip, black | 6000 | 2026-01-07 | 88447 | 2026-01-02 | 6000 | 0 |   |   |
| R26-0122 | 2210-MBK | Pen, stick, capped, medium, black | 8400 | 2026-01-08 | 88456 | 2026-01-05 | 8400 | 0 |   |   |
| R26-0109 | 2210-MBL | Pen, stick, capped, medium, blue | 7200 | 2026-01-06 | 88468 | 2026-01-06 | 7200 | 0 |   |   |
| R26-0113 | 4410-YEL | Highlighter, chisel tip, yellow | 3360 | 2026-01-06 | 88472 | 2026-01-06 | 3360 | 0 |   |   |
| R26-0117 | 2210-MRD | Pen, stick, capped, medium, red | 8400 | 2026-01-07 | 88477 | 2026-01-06 | 8400 | 0 |   |   |
| R26-0119 | 2212-FBK | Pen, stick, capped, fine, black | 6000 | 2026-01-07 | 88493 | 2026-01-06 | 6000 | 0 |   |   |
| R26-0120 | 3305-CBK | Marker, permanent, chisel tip, black | 4800 | 2026-01-07 | 88498 | 2026-01-06 | 4800 | 0 |   |   |
| R26-0125 | 4412-AST | Highlighter, chisel tip, assorted colors | 4080 | 2026-01-08 | 88507 | 2026-01-06 | 4080 | 0 |   |   |
| R26-0138 | 3340-BBK | Marker, dry erase, bullet tip, black | 3840 | 2026-01-14 | 88523 | 2026-01-08 | 3840 | 0 |   |   |
| R26-0135 | 3305-FBK | Marker, permanent, fine tip, black | 6000 | 2026-01-14 | 88540 | 2026-01-09 | 6000 | 0 |   |   |
| R26-0142 | 1121-MBL | Pen, ballpoint, retractable, medium, blue | 9840 | 2026-01-15 | 88550 | 2026-01-09 | 9840 | 0 |   |   |
| R26-0128 | 2210-MBL | Pen, stick, capped, medium, blue | 7920 | 2026-01-14 | 88565 | 2026-01-12 | 7920 | 0 |   |   |
| R26-0133 | 3305-CBK | Marker, permanent, chisel tip, black | 3840 | 2026-01-14 | 88580 | 2026-01-12 | 3840 | 0 |   |   |
| R26-0140 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 6720 | 2026-01-15 | 88584 | 2026-01-13 | 6720 | 36 | DR-26-003 | print smeared |
| R26-0145 | 4410-YEL | Highlighter, chisel tip, yellow | 3600 | 2026-01-15 | 88588 | 2026-01-13 | 3600 | 0 |   |   |
| R26-0131 | 2212-FBK | Pen, stick, capped, fine, black | 6000 | 2026-01-14 | 88600 | 2026-01-14 | 6000 | 0 |   |   |
| R26-0143 | 2210-MBK | Pen, stick, capped, medium, black | 6720 | 2026-01-15 | 88607 | 2026-01-14 | 6720 | 0 |   |   |
| R26-0144 | 4410-YEL | Highlighter, chisel tip, yellow | 3360 | 2026-01-15 | 88615 | 2026-01-15 | 3360 | 0 |   |   |
| R26-0148 | 1120-FBK | Pen, ballpoint, retractable, fine, black | 5520 | 2026-01-20 | 88628 | 2026-01-15 | 5520 | 0 |   |   |
| R26-0150 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 6240 | 2026-01-20 | 88636 | 2026-01-15 | 6240 | 0 |   |   |
| R26-0151 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 5520 | 2026-01-21 | 88648 | 2026-01-16 | 5520 | 0 |   |   |
| R26-0155 | 1120-FBK | Pen, ballpoint, retractable, fine, black | 5040 | 2026-01-22 | 88666 | 2026-01-20 | 5040 | 0 |   |   |
| R26-0156 | 2210-MBK | Pen, stick, capped, medium, black | 6720 | 2026-01-22 | 88680 | 2026-01-20 | 6720 | 0 |   |   |
| R26-0158 | 2212-FBK | Pen, stick, capped, fine, black | 7440 | 2026-01-28 | 88692 | 2026-01-20 | 7440 | 0 |   |   |
| R26-0152 | 3305-CBK | Marker, permanent, chisel tip, black | 3600 | 2026-01-21 | 88710 | 2026-01-21 | 3600 | 0 |   |   |
| R26-0154 | 4412-AST | Highlighter, chisel tip, assorted colors | 4080 | 2026-01-21 | 88722 | 2026-01-21 | 4080 | 0 |   |   |
| R26-0161 | 2210-MBK | Pen, stick, capped, medium, black | 9360 | 2026-01-29 | 88734 | 2026-01-23 | 9360 | 0 |   |   |
| R26-0164 | 3305-CBK | Marker, permanent, chisel tip, black | 3840 | 2026-02-03 | 88744 | 2026-01-29 | 3840 | 0 |   |   |
| R26-0167 | 3305-FBK | Marker, permanent, fine tip, black | 6000 | 2026-02-03 | 88756 | 2026-01-29 | 6000 | 0 |   |   |
| R26-0157 | 2210-MRD | Pen, stick, capped, medium, red | 6000 | 2026-01-28 | 88770 | 2026-01-30 | 6000 | 0 |   | storm - BRI closed 1/26-27 |
| R26-0162 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 8160 | 2026-02-03 | 88779 | 2026-01-30 | 8160 | 0 |   |   |
| R26-0172 | 4410-YEL | Highlighter, chisel tip, yellow | 3600 | 2026-02-04 | 88790 | 2026-02-02 | 3600 | 24 | DR-26-007 | cartons crushed, fork damage at BRI |
| R26-0168 | 1121-MBL | Pen, ballpoint, retractable, medium, blue | 9840 | 2026-02-04 | 88806 | 2026-02-04 | 9840 | 0 |   |   |
| R26-0170 | 2210-MBL | Pen, stick, capped, medium, blue | 6480 | 2026-02-04 | 88816 | 2026-02-04 | 6480 | 0 |   |   |
| R26-0173 | 1120-FBK | Pen, ballpoint, retractable, fine, black | 5040 | 2026-02-05 | 88824 | 2026-02-04 | 5040 | 0 |   |   |
| R26-0178 | 3305-CBK | Marker, permanent, chisel tip, black | 3600 | 2026-02-10 | 88837 | 2026-02-06 | 3600 | 48 | DR-26-009 | leaking in box |
| R26-0180 | 3340-BBK | Marker, dry erase, bullet tip, black | 5520 | 2026-02-10 | 88852 | 2026-02-06 | 5520 | 0 |   |   |
| R26-0174 | 2210-MBK | Pen, stick, capped, medium, black | 7680 | 2026-02-10 | 88865 | 2026-02-09 | 7680 | 0 |   |   |
| R26-0177 | 2210-MRD | Pen, stick, capped, medium, red | 6000 | 2026-02-10 | 88875 | 2026-02-09 | 6000 | 0 |   |   |
| R26-0187 | 1121-MBL | Pen, ballpoint, retractable, medium, blue | 9840 | 2026-02-12 | 88883 | 2026-02-09 | 9840 | 0 |   |   |
| R26-0182 | 3305-FBK | Marker, permanent, fine tip, black | 6480 | 2026-02-11 | 88895 | 2026-02-10 | 6480 | 0 |   |   |
| R26-0189 | 1120-FBK | Pen, ballpoint, retractable, fine, black | 5040 | 2026-02-17 | 88900 | 2026-02-11 | 5040 | 0 |   |   |
| R26-0191 | 4410-YEL | Highlighter, chisel tip, yellow | 2880 | 2026-02-17 | 88908 | 2026-02-11 | 2880 | 0 |   |   |
| R26-0188 | 2210-MBL | Pen, stick, capped, medium, blue | 5760 | 2026-02-12 | 88916 | 2026-02-12 | 5760 | 0 |   |   |
| R26-0192 | 4412-AST | Highlighter, chisel tip, assorted colors | 4560 | 2026-02-17 | 88925 | 2026-02-12 | 4560 | 0 |   |   |
| R26-0204 | 3305-FBK | Marker, permanent, fine tip, black | 4800 | 2026-02-19 | 88940 | 2026-02-12 | 4800 | 0 |   |   |
| R26-0197 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 5520 | 2026-02-19 | 88951 | 2026-02-13 | 5520 | 0 |   |   |
| R26-0185 | 1120-MBK | Pen, ballpoint, retractable, medium, black | 6720 | 2026-02-12 | 88958 | 2026-02-17 | 6720 | 0 |   | BRI advised late 2/13 |
| R26-0194 | 1121-MBL | Pen, ballpoint, retractable, medium, blue | 8160 | 2026-02-18 | 88976 | 2026-02-17 | 8160 | 0 |   |   |
| R26-0198 | 2210-MBK | Pen, stick, capped, medium, black | 8400 | 2026-02-19 | 88987 | 2026-02-17 | 8400 | 0 |   |   |
| R26-0207 | 3340-BBK | Marker, dry erase, bullet tip, black | 6000 | 2026-02-19 | 88996 | 2026-02-17 | 6000 | 0 |   |   |
| R26-0203 | 3305-CBK | Marker, permanent, chisel tip, black | 3600 | 2026-02-19 | 88999 | 2026-02-18 | 3600 | 0 |   |   |

… (52 more rows in the original file)

## Exhibit\_C\_Performance\_Reporting\_Rev2.pdf

[Open the file](inputs/Exhibit_C_Performance_Reporting_Rev2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Agreement CIS-2025-0418, Exhibit C, Rev. 2
C-1
EXHIBIT C
Supplier Performance Reporting
Supply Agreement CIS-2025-0418 between Chesapeake Institutional Supply Company ("CIS") and Benning
Road Industries, Inc. ("BRI"). Revision 2, effective July 1, 2025.
C.1 Report and due date
BRI sends CIS a Quarterly Manufacturing Performance Report by the 15th of the month after each calendar
quarter. It covers Lines 1 through 4, which are dedicated to this Agreement.
C.2 Measures and targets
Measure
How it is calculated
Target
Overall equipment
effectiveness (OEE)
Availability x Performance x Quality, as set out in C.3
72.0% or higher
First-pass yield
Units good first time / total units produced. Reworked units are
not first-pass good.
97.5% or higher
Scrap rate
Units scrapped / total units produced
1.2% or lower
On-time complete delivery
Releases received in full at Landover on or before the required
date / releases with a required date in the period
95.0% or higher
Received quality
Dozens rejected / dozens received, x 1,000,000, on receipts
dated in the period
500 PPM or lower
C.3 Calculation rules
(a) Planned production time is scheduled time, net of breaks, less planned stops. Planned stops are scheduled
maintenance, scheduled meetings and time with no order scheduled.
(b) Availability is run time divided by planned production time. Run time is planned production time less all
other logged downtime. Changeover counts as downtime.
(c) Performance is the time the total units would have taken at rated speed, divided by run time. Use the rated
speed of each item.
(d) Quality is first-pass yield.
(e) For any month, quarter, line or group of lines, add up the minutes and units first and then divide. Do not
average percentages.
(f) Engineering trial runs (work orders beginning ENG) are left out of every measure.
(g) A release delivered in more than one shipment is complete on the date the full quantity has been received. A
later rejection does not change its delivery date. A release past due and still short at the log date counts as late.
(h) CIS receiving records govern delivery and received quality.
C.4 What the report contains
1. Summary of the quarter, readable on its own.
2. Scorecard: each measure by month and for the quarter, against target and the prior quarter.
3. OEE by line and month, with availability, performance and quality for the quarter.

--- page 2 of 2 ---
Agreement CIS-2025-0418, Exhibit C, Rev. 2
C-2
4. Twelve-month trend charts for OEE and on-time complete delivery.
5. Unplanned downtime: the five largest causes across all lines, compared with the prior quarter, and the
three largest on each line.
6. First-pass yield and scrap by line, with the main reject reasons.
7. Delivery and received quality, listing every late release and every discrepancy report (DR).
8. Status of open actions, including any that have slipped, with owner and date.
C.5 Misses
Where a measure misses target for the quarter, or a line misses the OEE or first-pass yield target two months
running, the report states what drove the miss, what BRI is doing about it and by when. Months running may
span two quarters.
C.6 Form
Microsoft Word, letter size, no more than six pages, with one Excel workbook that shows how each reported
figure was calculated. Percentages to one decimal place; PPM to the whole number.
```

## Morgan\_Floor\_Notes\_2026-Q1.eml

[Open the file](inputs/Morgan_Floor_Notes_2026-Q1.eml) · email, 3 KB

```
From: Walter Morgan <wmorgan@benningroadindustries.org>
To: Grace Turner <gturner@benningroadindustries.org>
Cc: Darnell Sanders <dsanders@benningroadindustries.org>, Jose Jensen <jjensen@benningroadindustries.org>
Date: Thu, 09 Apr 2026 14:22:00 -0400
Subject: Q1 floor notes for the CIS report

Grace,

Notes for the quarter. Darnell and Jose have checked their parts. All of this can go to CIS.

What happened
- Closed Mon 1/26 and Tue 1/27 for the snow. Ran a Saturday day shift 1/31 on all four lines to make some of it up. One release went late because of it.
- Line 1 lost its indexer servo drive on second shift 2/11. Spare got here the next morning and we were back up by 8:45. That made R26-0185 late.
- Plant air went down the morning of 2/24 when the dryer failed. All four lines stopped. We are on a rental dryer.
- Line 3 fill heads got worse all quarter. Heads 5 and 6 were the worst, then 3. Seals wear, the fill goes light or the head drips, and the crew stops to purge and reprime. It also slowed the line down. The late marker releases in February and March are all from this. We ran Line 3 on two extra Saturdays, 3/14 and 3/28, to catch up.

Actions
- A-25-11, Line 2 quick-change: went live Mon 2/9, about a week late. Trial runs were Sat 2/7. You will see it in the changeover times. Close it.
- A-25-14, Line 1 spring bowl: new bowl fitted the weekend of 3/7, in use from 3/9. Close it.
- A-25-16, carton call-off: weekly calls started 2/17. I would keep it open until the waiting-on-material minutes actually come down. New date 6/30, still Billy's.
- A-25-17, Line 3 fill heads: slipped. The seal kits came in short. Darnell rebuilt heads 3, 5 and 6 on Sat 3/21. Kits for the other five are due 4/17 and go in the weekend of 4/25. I expect Line 3 back at 72 for the month of May, not before.
- New, A-26-01: permanent replacement for the air dryer. Darnell, due 5/15.
- New, A-26-02: check-weigh on Line 3 every 30 minutes, so light markers get caught before they are packed. Jose. Started 3/23, stays on until all eight heads are rebuilt and the line holds 97.5 first-pass for a full month.

Deliveries and DRs
- R26-0274 is the only one still short. The balance of 2,400 dz ships 4/14.
- R26-0249 was the carrier breaking down on the road, not us. It was on the dock here on time.
- DR-26-014 is the 480 dz of chisel markers. Low ink, packed before the heads were rebuilt. Credited.
- The other four DRs are credited and closed. 014 stays open until A-26-02 closes.

Walter

Walter Morgan
Production Superintendent, Benning Road Industries
```
