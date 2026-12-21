# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## clean\_dock\_portal\_RF\_model.xlsx

[Open the file](output/clean_dock_portal_RF_model.xlsx) · Excel workbook, 225 KB

**Sheet: Summary**

| Clean dock RFID portals: RF model and setup |   |   |   |   |
|---|---|---|---|---|
| Wiregrass Healthcare Linen Cooperative, Dothan plant. Lanes 1 to 6, drawings RF-101 and RF-102 Rev B. |   |   |   |   |
| The setup |   |   |   |   |
| Antenna, all 24 | Halden HA-9065C |   |   |   |
| Mounting heights, both posts | 18 in low, 50 in high, to antenna center |   |   |   |
| Power into every antenna | 28.87 dBm, rounded up by each port to at most 29.11 |   |   |   |
| Radiated power, EIRP | 34.88 to 35.11 dBm |   |   |   |
| Reader settings | 30.00 to 31.25 dBm, Mode 3. Port by port on Antennas |   |   |   |
| Shield panels, RF-101 positions | B C E F G |   |   |   |
| CL-400 runs | 9 runs: Lane 3 (1), Lane 4 (4), Lane 6 (4). All others CL-240 |   |   |   |
| Does it meet what we settled? |   |   |   |   |
| Rule | Where it is tightest | Result | Limit | Check |
| Margin, heavier load (dB) | Shelf 5, center (+1 tied) | 6 | 6 | OK |
| Margin, lighter load (dB) | Same power, same antennas | 9.7387 | 6 | OK |
| Tag reply above reader sensitivity (dB) | Weakest reply -56 dBm against -82 in Mode 3 | 25.9008 | 6 | OK |
| Highest power into an antenna (dBm) | Lane 4, right high | 29.107 | 30 | OK |
| Highest EIRP (dBm) | Lane 4, right high | 35.107 | 36 | OK |
| Highest reader setting (dBm) | Lane 3, left high | 31.25 | 31.5 | OK |
| Furthest an antenna sits from target (dB) | Reader steps are 0.25 dB | 0.2358 | 0.25 | OK |
| Neighbor tag, short of waking (dB) | Position F, Lanes 5 and 6 | 5.2956 | 3 | OK |
| To order |   |   |   |   |
| Part | What | Quantity |   |   |
| HA-9065C-US-RT | Antennas, four per lane | 24 |   |   |
| KR-420-US | Readers, one per lane, if not already in hand | 6 |   |   |
| BP-12-67 | Shield panels for B C E F G | 5 |   |   |
| CL-240-RR-nn | CL-240 assemblies, lengths on Antennas, 252 ft in all | 14 |   |   |
| CL-400-RR-nn | CL-400 assemblies, lengths on Antennas, 392 ft in all | 9 |   |   |
| Jointed run | Lane 5 left high, 20 ft in two pieces. Split to come from Laura | 1 |   |   |
| Settle before ordering and switching on |   |   |   |   |
| Lane 5 left high is two pieces joined at the header box. The schedule gives 20 ft in total but not the split, and the joint needs an RP-TNC female to female adapter that is not on the Coastline sheet. One unbroken piece avoids both. |   |   |   |   |
| There is little power in reserve. Lane 6, left low has the lossiest run and is 0.4 dB from the reader's 31.50 dBm top setting. A load that costs more than that over terry cannot hold 6 dB on that antenna. |   |   |   |   |
| The 6 dB holds at the 25 check points. Between shelves, on the cart centerline, terry drops to 4.2 dB, and to 2.6 dB at the top. See Read map. |   |   |   |   |
| Prove it on one lane first. Put tags on the cart centerline at shelves 3 and 5 with a full terry load, then check a cart next door with and without its panel. Floor and metal reflections are not in the model and can move a level either way. |   |   |   |   |

**Sheet: Antennas**

| Antenna schedule: 24 ship lane antennas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All are HA-9065C, low at 18 in and high at 50 in to antenna center. Set each port to the shaded column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power every antenna should get (dBm) |   |   |   | 28.8712 | Longest run CL-240 can feed, two connectors (ft) |   |   |   | 31 |   |   |   |   |   |   |
| Lane | Reader | Port | Position | Mount height (in) | Reader location | Cable length (ft) | Connectors in run | Force cable (blank = model picks) | Cable type | Transmit setting (dBm) | Power into antenna (dBm) | EIRP (dBm) | Over or under target (dB) | Check | Cable assembly to order |
| Lane 1 | SHIP-1 | 1 | Right high | 50 | On right post, 8 ft up | 11 | 2 |   | CL-240 | 30 | 28.964 | 34.964 | 0.0928 | OK | CL-240-RR-11 |
| Lane 1 | SHIP-1 | 2 | Right low | 18 | On right post, 8 ft up | 14 | 2 |   | CL-240 | 30.25 | 28.986 | 34.986 | 0.1148 | OK | CL-240-RR-14 |
| Lane 1 | SHIP-1 | 3 | Left high | 50 | On right post, 8 ft up | 19 | 2 |   | CL-240 | 30.75 | 29.106 | 35.106 | 0.2348 | OK | CL-240-RR-19 |
| Lane 1 | SHIP-1 | 4 | Left low | 18 | On right post, 8 ft up | 22 | 2 |   | CL-240 | 30.75 | 28.878 | 34.878 | 0.0068 | OK | CL-240-RR-22 |
| Lane 2 | SHIP-2 | 1 | Right high | 50 | On right post, 8 ft up | 12 | 2 |   | CL-240 | 30 | 28.888 | 34.888 | 0.0168 | OK | CL-240-RR-12 |
| Lane 2 | SHIP-2 | 2 | Right low | 18 | On right post, 8 ft up | 15 | 2 |   | CL-240 | 30.25 | 28.91 | 34.91 | 0.0388 | OK | CL-240-RR-15 |
| Lane 2 | SHIP-2 | 3 | Left high | 50 | On right post, 8 ft up | 20 | 2 |   | CL-240 | 30.75 | 29.03 | 35.03 | 0.1588 | OK | CL-240-RR-20 |
| Lane 2 | SHIP-2 | 4 | Left low | 18 | On right post, 8 ft up | 23 | 2 |   | CL-240 | 31 | 29.052 | 35.052 | 0.1808 | OK | CL-240-RR-23 |
| Lane 3 | SHIP-3 | 1 | Right high | 50 | Column C-4 | 18 | 2 |   | CL-240 | 30.5 | 28.932 | 34.932 | 0.0608 | OK | CL-240-RR-18 |
| Lane 3 | SHIP-3 | 2 | Right low | 18 | Column C-4 | 21 | 2 |   | CL-240 | 30.75 | 28.954 | 34.954 | 0.0828 | OK | CL-240-RR-21 |
| Lane 3 | SHIP-3 | 3 | Left high | 50 | Column C-4 | 26 | 2 |   | CL-240 | 31.25 | 29.074 | 35.074 | 0.2028 | OK | CL-240-RR-26 |
| Lane 3 | SHIP-3 | 4 | Left low | 18 | Column C-4 | 36 | 2 |   | CL-400 | 30.5 | 28.896 | 34.896 | 0.0248 | OK | CL-400-RR-36 |
| Lane 4 | SHIP-4 | 1 | Right high | 50 | Electrical room wall | 37 | 2 |   | CL-400 | 30.75 | 29.107 | 35.107 | 0.2358 | OK | CL-400-RR-37 |
| Lane 4 | SHIP-4 | 2 | Right low | 18 | Electrical room wall | 40 | 2 |   | CL-400 | 30.75 | 28.99 | 34.99 | 0.1188 | OK | CL-400-RR-40 |
| Lane 4 | SHIP-4 | 3 | Left high | 50 | Electrical room wall | 45 | 2 |   | CL-400 | 31 | 29.045 | 35.045 | 0.1738 | OK | CL-400-RR-45 |
| Lane 4 | SHIP-4 | 4 | Left low | 18 | Electrical room wall | 48 | 2 |   | CL-400 | 31 | 28.928 | 34.928 | 0.0568 | OK | CL-400-RR-48 |
| Lane 5 | SHIP-5 | 1 | Right high | 50 | On right post, 8 ft up | 12 | 2 |   | CL-240 | 30 | 28.888 | 34.888 | 0.0168 | OK | CL-240-RR-12 |
| Lane 5 | SHIP-5 | 2 | Right low | 18 | On right post, 8 ft up | 15 | 2 |   | CL-240 | 30.25 | 28.91 | 34.91 | 0.0388 | OK | CL-240-RR-15 |
| Lane 5 | SHIP-5 | 3 | Left high | 50 | On right post, 8 ft up | 20 | 4 |   | CL-240 | 31 | 29.08 | 35.08 | 0.2088 | OK | Jointed: see Summary |
| Lane 5 | SHIP-5 | 4 | Left low | 18 | On right post, 8 ft up | 24 | 2 |   | CL-240 | 31 | 28.976 | 34.976 | 0.1048 | OK | CL-240-RR-24 |
| Lane 6 | SHIP-6 | 1 | Right high | 50 | Column C-9 | 41 | 2 |   | CL-400 | 30.75 | 28.951 | 34.951 | 0.0798 | OK | CL-400-RR-41 |
| Lane 6 | SHIP-6 | 2 | Right low | 18 | Column C-9 | 44 | 2 |   | CL-400 | 31 | 29.084 | 35.084 | 0.2128 | OK | CL-400-RR-44 |
| Lane 6 | SHIP-6 | 3 | Left high | 50 | Column C-9 | 49 | 2 |   | CL-400 | 31 | 28.889 | 34.889 | 0.0178 | OK | CL-400-RR-49 |
| Lane 6 | SHIP-6 | 4 | Left low | 18 | Column C-9 | 52 | 2 |   | CL-400 | 31.25 | 29.022 | 35.022 | 0.1508 | OK | CL-400-RR-52 |
| Left and right are as seen from inside the plant, facing the dock doors. Lengths and connectors are Laura's rev 2 schedule of 11 May 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings round up to the next reader step, so each antenna is at or just above the target and no check point falls short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CL-240 is used wherever the reader can still reach the target. CL-400 goes in only where it cannot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The soil dock (SOIL-1) stays as it is and is not in this schedule. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Read map**

| Read map of the cart cross-section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin in dB at each RF-102 check point from its best antenna. HA-9065C at 18 and 50 in, 28.87 dBm into every antenna. Looking along the lane toward the door. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zero means the tag only just wakes. ► ◄ mark the antennas in use. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terry, 642 lb |   |   |   |   |   |   |   | Flat, 486 lb |   |   |   |   |   |   |   |
| Height (in) | Left post | 12 left | 6 left | Center | 6 right | 12 right | Right post | Height (in) | Left post | 12 left | 6 left | Center | 6 right | 12 right | Right post |
| 62   Shelf 5 |   | 14.8862 | 10.5029 | 6 | 10.5029 | 14.8862 |   | 62   Shelf 5 |   | 16.2046 | 13.0665 | 9.7387 | 13.0665 | 16.2046 |   |
| 56 |   |   |   |   |   |   |   | 56 |   |   |   |   |   |   |   |
| 50   Shelf 4 | ► | 20.1116 | 14.1111 | 8.6711 | 14.1111 | 20.1116 | ◄ | 50   Shelf 4 | ► | 21.3131 | 16.4698 | 12.187 | 16.4698 | 21.3131 | ◄ |
| 44 |   |   |   |   |   |   |   | 44 |   |   |   |   |   |   |   |
| 38   Shelf 3 |   | 14.8862 | 10.5029 | 6 | 10.5029 | 14.8862 |   | 38   Shelf 3 |   | 16.2046 | 13.0665 | 9.7387 | 13.0665 | 16.2046 |   |
| 30 |   |   |   |   |   |   |   | 30 |   |   |   |   |   |   |   |
| 26   Shelf 2 |   | 17.5088 | 12.3946 | 7.3724 | 12.3946 | 17.5088 |   | 26   Shelf 2 |   | 18.765 | 14.8472 | 10.9893 | 14.8472 | 18.765 |   |
| 24 |   |   |   |   |   |   |   | 24 |   |   |   |   |   |   |   |
| 18 | ► |   |   |   |   |   | ◄ | 18 | ► |   |   |   |   |   | ◄ |
| 11   Shelf 1 |   | 18.0971 | 12.7368 | 7.655 | 12.7368 | 18.0971 |   | 11   Shelf 1 |   | 19.3409 | 15.1679 | 11.2486 | 15.1679 | 19.3409 |   |
| Lowest |   | 6 | OK |   |   |   |   | Lowest |   | 9.7387 | OK |   |   |   |   |
| Antenna that does best |   |   |   |   |   |   |   | Antenna that does best |   |   |   |   |   |   |   |
| Height (in) |   | 12 left | 6 left | Center | 6 right | 12 right |   | Height (in) |   | 12 left | 6 left | Center | 6 right | 12 right |   |
| 62   Shelf 5 |   | Left high | Left high | Either high | Right high | Right high |   | 62   Shelf 5 |   | Left high | Left high | Either high | Right high | Right high |   |
| 50   Shelf 4 |   | Left high | Left high | Either high | Right high | Right high |   | 50   Shelf 4 |   | Left high | Left high | Either high | Right high | Right high |   |
| 38   Shelf 3 |   | Left high | Left high | Either high | Right high | Right high |   | 38   Shelf 3 |   | Left high | Left high | Either high | Right high | Right high |   |
| 26   Shelf 2 |   | Left low | Left low | Either low | Right low | Right low |   | 26   Shelf 2 |   | Left low | Left low | Either low | Right low | Right low |   |
| 11   Shelf 1 |   | Left low | Left low | Either low | Right low | Right low |   | 11   Shelf 1 |   | Left low | Left low | Either low | Right low | Right low |   |
| Between the shelves |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Down the middle of the cart, the hardest place to reach, the terry margin dips to 4.2 dB between check points and 2.6 dB at the very top of the cart. Tags there still wake, but with less than 6.0 dB in hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Combinations**

| Every combination we could have built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two antenna models, three low holes, three high holes. Each is run at the lowest power that gives every check point 6.0 dB with the TERRY load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick | 2 | 1 of the 18 can be built. The pick is the one that radiates least. The row in use is shaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Antenna | Low (in) | High (in) | Power into antenna (dBm) | Radiated, EIRP (dBm) | Hardest check point | Into antenna within FCC limit? | EIRP within FCC limit? | Reader setting on longest run, CL-400 (dBm) | Every run within reader range? | Runs needing CL-400 | Panels needed | Strays held with panels? | Can be built? | What stops it |
| 1 | HA-9065C | 18 | 44 | 31.6927 | 37.6927 | Shelf 5, center | No | No | 34 | No | 24 | 6 | No | No | Needs 1.69 dB more than may go into the antenna. EIRP 1.69 dB over. One panel will not hold the next lane. |
| 2 | HA-9065C | 18 | 50 | 28.8712 | 34.8712 | Shelf 5, center (+1 tied) | Yes | Yes | 31.25 | Yes | 9 | 5 | Yes | Yes |   |
| 3 | HA-9065C | 18 | 56 | 31.6927 | 37.6927 | Shelf 3, center | No | No | 34 | No | 24 | 6 | No | No | Needs 1.69 dB more than may go into the antenna. EIRP 1.69 dB over. One panel will not hold the next lane. |
| 4 | HA-9065C | 24 | 44 | 31.6927 | 37.6927 | Shelf 5, center | No | No | 34 | No | 24 | 6 | No | No | Needs 1.69 dB more than may go into the antenna. EIRP 1.69 dB over. One panel will not hold the next lane. |
| 5 | HA-9065C | 24 | 50 | 29.314 | 35.314 | Shelf 1, center | Yes | Yes | 31.75 | No | 9 | 5 | Yes | No | The longest run needs a 31.75 dBm setting, above the reader's 31.50. |
| 6 | HA-9065C | 24 | 56 | 29.7644 | 35.7644 | Shelf 3, center | Yes | Yes | 32 | No | 15 | 5 | Yes | No | The longest run needs a 32.00 dBm setting, above the reader's 31.50. |
| 7 | HA-9065C | 30 | 44 | 32.2658 | 38.2658 | Shelf 1, center | No | No | 34.5 | No | 24 | 6 | No | No | Needs 2.27 dB more than may go into the antenna. EIRP 2.27 dB over. One panel will not hold the next lane. |
| 8 | HA-9065C | 30 | 50 | 32.2658 | 38.2658 | Shelf 1, center | No | No | 34.5 | No | 24 | 6 | No | No | Needs 2.27 dB more than may go into the antenna. EIRP 2.27 dB over. One panel will not hold the next lane. |
| 9 | HA-9065C | 30 | 56 | 32.2658 | 38.2658 | Shelf 1, center | No | No | 34.5 | No | 24 | 6 | No | No | Needs 2.27 dB more than may go into the antenna. EIRP 2.27 dB over. One panel will not hold the next lane. |
| 10 | HA-6100C | 18 | 44 | 33.1674 | 36.1674 | Shelf 5, center | No | No | 35.5 | No | 24 | 5 | Yes | No | Needs 3.17 dB more than may go into the antenna. EIRP 0.17 dB over. |
| 11 | HA-6100C | 18 | 50 | 31.1271 | 34.1271 | Shelf 5, center (+1 tied) | No | Yes | 33.5 | No | 24 | 5 | Yes | No | Needs 1.13 dB more than may go into the antenna. |
| 12 | HA-6100C | 18 | 56 | 33.1674 | 36.1674 | Shelf 3, center | No | No | 35.5 | No | 24 | 5 | Yes | No | Needs 3.17 dB more than may go into the antenna. EIRP 0.17 dB over. |
| 13 | HA-6100C | 24 | 44 | 33.1674 | 36.1674 | Shelf 5, center | No | No | 35.5 | No | 24 | 5 | Yes | No | Needs 3.17 dB more than may go into the antenna. EIRP 0.17 dB over. |
| 14 | HA-6100C | 24 | 50 | 31.4397 | 34.4397 | Shelf 1, center | No | Yes | 33.75 | No | 24 | 5 | Yes | No | Needs 1.44 dB more than may go into the antenna. |
| 15 | HA-6100C | 24 | 56 | 31.7631 | 34.7631 | Shelf 3, center | No | Yes | 34 | No | 24 | 5 | Yes | No | Needs 1.76 dB more than may go into the antenna. |
| 16 | HA-6100C | 30 | 44 | 33.5606 | 36.5606 | Shelf 1, center | No | No | 36 | No | 24 | 5 | Yes | No | Needs 3.56 dB more than may go into the antenna. EIRP 0.56 dB over. |
| 17 | HA-6100C | 30 | 50 | 33.5606 | 36.5606 | Shelf 1, center | No | No | 36 | No | 24 | 5 | Yes | No | Needs 3.56 dB more than may go into the antenna. EIRP 0.56 dB over. |
| 18 | HA-6100C | 30 | 56 | 33.5606 | 36.5606 | Shelf 1, center | No | No | 36 | No | 24 | 5 | Yes | No | Needs 3.56 dB more than may go into the antenna. EIRP 0.56 dB over. |
| Runs needing CL-400 ignores any cable you have forced on the Antennas sheet. Every buildable test uses CL-400 on the longest run, the best case for reach. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panels are counted at the power shown plus one reader step, because settings round up. On a row that cannot be built the count only shows where that power would leave us. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hardest check point: where another shelf is exactly as hard, the cell says how many tie. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Panels**

| Shield panels: which positions on RF-101 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A neighbor's tag must stay at least 3.0 dB short of waking. Distances are to the near side of the next cart, level with the antenna and with nothing in front of it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Between | Worst tag, no panel (dBm) | Short of waking, no panel (dB) | Panel? | Short of waking, with panels chosen (dB) | Check | Why |   |   | Position | Highest EIRP, front, no panel (dBm) | Highest EIRP, back, no panel (dBm) |
| A | Lane 1 and exterior wall | none | none | No | none | OK | Nothing beyond the wall for Lane 1 to read. |   |   |   |   |   |
| B | Lanes 1 and 2 | -8.6948 | -5.3052 | Panel | 6.6948 | OK | Without a panel the tag would be awake and read. |   |   | B | 26.8008 | 22.6856 |
| C | Lanes 2 and 3 | -8.7488 | -5.2512 | Panel | 6.7488 | OK | Without a panel the tag would be awake and read. |   |   | C | 26.8008 | 22.6856 |
| D | Lanes 3 and 4 | -19.7375 | 5.7375 | No | 5.7375 | OK | Distance alone does it: 5.7 dB short without a panel. |   |   | D | 37.8445 | 36.873 |
| E | Lanes 4 and 5 | -8.7558 | -5.2442 | Panel | 6.7558 | OK | Without a panel the tag would be awake and read. |   |   | E | 26.8008 | 22.6856 |
| F | Lanes 5 and 6 | -7.2956 | -6.7044 | Panel | 5.2956 | OK | Without a panel the tag would be awake and read. |   |   | F | 25.3796 | 20.2741 |
| G | Lane 6 and rewash queue | -14.7994 | 0.7994 | Panel | 12.7994 | OK | Without a panel the tag is only 0.8 dB short, not 3.0. |   |   | G | 32.8214 | 31.0053 |
| Panels to buy (BP-12-67) |   |   |   | 5 |   |   |   |   |   |   |   |   |
| Antenna to nearest panel edge, top or bottom (in) |   |   |   | 18 | OK, sheet asks for 12 |   |   |   |   |   |   |   |
| Every path to a neighbor's tag |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Radiating lane | Antennas on post | Tag on | Side of antenna | Distance (in) | Air path loss (dB) | EIRP toward tag (dBm) | Tag power, no panel (dBm) | Short of waking, no panel (dB) |   |   |   |
| B | Lane 1 | Left | cart in Lane 2 | Front | 159 | 43.8008 | 35.106 | -8.6948 | -5.3052 |   |   |   |
| B | Lane 2 | Right | cart in Lane 1 | Front | 159 | 43.8008 | 34.91 | -8.8908 | -5.1092 |   |   |   |
| B | Lane 1 | Right | cart in Lane 2 | Back | 99 | 39.6856 | 14.986 | -24.6996 | 10.6996 |   |   |   |
| B | Lane 2 | Left | cart in Lane 1 | Back | 99 | 39.6856 | 15.052 | -24.6336 | 10.6336 |   |   |   |
| C | Lane 2 | Left | cart in Lane 3 | Front | 159 | 43.8008 | 35.052 | -8.7488 | -5.2512 |   |   |   |
| C | Lane 3 | Right | cart in Lane 2 | Front | 159 | 43.8008 | 34.954 | -8.8468 | -5.1532 |   |   |   |
| C | Lane 2 | Right | cart in Lane 3 | Back | 99 | 39.6856 | 14.91 | -24.7756 | 10.7756 |   |   |   |
| C | Lane 3 | Left | cart in Lane 2 | Back | 99 | 39.6856 | 15.074 | -24.6116 | 10.6116 |   |   |   |
| D | Lane 3 | Left | cart in Lane 4 | Front | 567 | 54.8445 | 35.074 | -19.7705 | 5.7705 |   |   |   |
| D | Lane 4 | Right | cart in Lane 3 | Front | 567 | 54.8445 | 35.107 | -19.7375 | 5.7375 |   |   |   |
| D | Lane 3 | Right | cart in Lane 4 | Back | 507 | 53.873 | 14.954 | -38.919 | 24.919 |   |   |   |
| D | Lane 4 | Left | cart in Lane 3 | Back | 507 | 53.873 | 15.045 | -38.828 | 24.828 |   |   |   |
| E | Lane 4 | Left | cart in Lane 5 | Front | 159 | 43.8008 | 35.045 | -8.7558 | -5.2442 |   |   |   |
| E | Lane 5 | Right | cart in Lane 4 | Front | 159 | 43.8008 | 34.91 | -8.8908 | -5.1092 |   |   |   |
| E | Lane 4 | Right | cart in Lane 5 | Back | 99 | 39.6856 | 15.107 | -24.5786 | 10.5786 |   |   |   |
| E | Lane 5 | Left | cart in Lane 4 | Back | 99 | 39.6856 | 15.08 | -24.6056 | 10.6056 |   |   |   |
| F | Lane 5 | Left | cart in Lane 6 | Front | 135 | 42.3796 | 35.08 | -7.2996 | -6.7004 |   |   |   |
| F | Lane 6 | Right | cart in Lane 5 | Front | 135 | 42.3796 | 35.084 | -7.2956 | -6.7044 |   |   |   |
| F | Lane 5 | Right | cart in Lane 6 | Back | 75 | 37.2741 | 14.91 | -22.3641 | 8.3641 |   |   |   |
| F | Lane 6 | Left | cart in Lane 5 | Back | 75 | 37.2741 | 15.022 | -22.2521 | 8.2521 |   |   |   |
| G | Lane 6 | Left | rewash queue | Front | 318 | 49.8214 | 35.022 | -14.7994 | 0.7994 |   |   |   |
| G | Lane 6 | Right | rewash queue | Back | 258 | 48.0053 | 15.084 | -32.9213 | 18.9213 |   |   |   |
| One lane further on |   |   |   |   |   |   |   |   |   |   |   |   |
| The panels chosen above also have to stop a lane reading past its neighbor. These paths cross two positions. |   |   |   |   |   |   |   |   |   |   |   |   |
| Crosses | Radiating lane | Antennas on post | Tag on | Panels crossed | Distance (in) | Air path loss (dB) | Check |   |   |   |   |   |
| B, C | Lane 1 | Left | cart in Lane 3 | 2 | 303 | 49.4017 | OK, 24.3 dB short of waking with the panels chosen |   |   |   |   |   |
| B, C | Lane 3 | Right | cart in Lane 1 | 2 | 303 | 49.4017 | OK, 24.4 dB short of waking with the panels chosen |   |   |   |   |   |
| C, D | Lane 2 | Left | cart in Lane 4 | 1 | 711 | 56.8103 | OK, 19.8 dB short of waking with the panels chosen |   |   |   |   |   |
| D, E | Lane 5 | Right | cart in Lane 3 | 1 | 711 | 56.8103 | OK, 19.9 dB short of waking with the panels chosen |   |   |   |   |   |
| E, F | Lane 4 | Left | cart in Lane 6 | 2 | 279 | 48.685 | OK, 23.6 dB short of waking with the panels chosen |   |   |   |   |   |
| E, F | Lane 6 | Right | cart in Lane 4 | 2 | 279 | 48.685 | OK, 23.6 dB short of waking with the panels chosen |   |   |   |   |   |
| F, G | Lane 5 | Left | rewash queue | 2 | 438 | 52.6024 | OK, 27.5 dB short of waking with the panels chosen |   |   |   |   |   |
| Stand each panel parallel to the lanes and centered on the antennas (BP-12 sheet). Each takes 6 ft along the lane, with feet 18 in deep. |   |   |   |   |   |   |   |   |   |   |   |   |
| The rewash queue is longer than a panel. Scaled off RF-101, the cart nearest the door wall reaches past panel G's clean shadow. Queue carts within about 6 ft of the portal line and the panel covers them. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue on yellow is typed in and safe to change. Everything else in the workbook calculates from these cells, the Antennas sheet (cable lengths) and the Cart test sheet. |   |   |   |   |   |   |   |   |
| Setup choice |   |   |   |   |   |   |   |   |
|   | Model picks | Your choice (blank = follow the model) | In use |   |   |   |   |   |
| Antenna model | HA-9065C |   | HA-9065C | Once Omar has ordered, type the bought antenna and the drilled heights in column C to hold them fixed. |   |   |   |   |
| Low mounting height (in) | 18 |   | 18 |   |   |   |   |   |
| High mounting height (in) | 50 |   | 50 |   |   |   |   |   |
| What we settled, 13 May |   |   |   |   |   |   |   |   |
| Margin wanted at every check point (dB) | 6 | Meeting notes |   |   |   |   |   |   |
| A neighbor's tag stays this far short of waking (dB) | 3 | Meeting notes |   |   |   |   |   |   |
| Read mode | 3 | Meeting notes. Closed item |   |   |   |   |   |   |
| Reader, KR-420 |   |   |   |   |   |   |   |   |
| Highest port setting (dBm) | 31.5 | KR-420 sheet, PoE+. All six ship lane switch ports are PoE+. Plain PoE would be 30.00 |   |   |   |   |   |   |
| Lowest port setting (dBm) | 10 | KR-420 sheet |   |   |   |   |   |   |
| Port setting step (dB) | 0.25 | KR-420 sheet |   |   |   |   |   |   |
| FCC limit, power into the antenna (dBm) | 30 | KR-420 sheet, after cable and connectors |   |   |   |   |   |   |
| FCC limit, EIRP (dBm) | 36 | KR-420 sheet |   |   |   |   |   |   |
| Receive sensitivity in the mode used (dBm) | -82 | From the table below |   |   |   |   |   |   |
| Read mode | 1 | 2 | 3 | 4 |   |   |   |   |
| Receive sensitivity (dBm) | -72 | -76 | -82 | -88 |   |   |   |   |
| Tag, LT-58 |   |   |   |   |   |   |   |   |
| Read sensitivity (dBm) | -14 | LT-58 sheet, isotropic basis |   |   |   |   |   |   |
| Reply is below the power arriving by (dB) | 9 | LT-58 sheet |   |   |   |   |   |   |
| Antennas, Halden |   |   |   |   |   | Pattern, dB relative to straight ahead |   |   |
| Model | HA-9065C | HA-6100C |   |   |   | Angle (°) | HA-9065C | HA-6100C |
| Gain to a linear tag and for EIRP (dBi) | 6 | 3 | Linear figures, not dBic |   |   | 0 | 0 | 0 |
| Front-to-back ratio (dB) | 20 | 12 |   |   |   | 10 | -0.3 | -0.1 |
| Gain, antenna in use (dBi) | 6 |   |   |   |   | 20 | -1.1 | -0.5 |
| Front-to-back, antenna in use (dB) | 20 |   |   |   |   | 30 | -2.5 | -1.1 |
|   |   |   |   |   |   | 40 | -4.6 | -1.9 |
| Portal and cart, RF-102 (inches) |   |   |   |   |   | 50 | -7.3 | -3 |
| Antenna face to antenna face | 60 | Cart runs on the centerline |   |   |   | 60 | -10.4 | -4.4 |
| Cart width | 30 |   |   |   |   | 70 | -13.8 | -6.1 |
| Cart bottom, linen starts | 5 | Scaled off RF-102, not dimensioned. Centerline chart only |   |   |   | 80 | -17 | -8.2 |
| Cart top | 69 | Scaled off RF-102, not dimensioned. Centerline chart only |   |   |   | 90 | -20 | -10.5 |
| Check point heights, shelf 5 down to shelf 1 | 62 | 50 | 38 | 26 | 11 |   |   |   |
| Check points across, left (-) to right (+) | -12 | -6 | 0 | 6 | 12 |   |   |   |
| Pre-drilled antenna heights |   |   |   |   |   |   |   |   |
| Low holes | 18 | 24 | 30 |   |   |   |   |   |
| High holes | 44 | 50 | 56 |   |   |   |   |   |
| Cable, Coastline |   |   |   |   |   |   |   |   |
| At 915 MHz | CL-240 | CL-400 |   |   |   |   |   |   |
| Cable loss (dB per 100 ft) | 7.6 | 3.9 |   |   |   |   |   |   |
| Loss per connector (dB) | 0.1 | 0.1 |   |   |   |   |   |   |
| Dock plan, RF-101 (feet) |   |   |   |   |   |   |   |   |
| Lane 1 to Lane 2, centerlines | 12 |   |   |   |   |   |   |   |
| Lane 2 to Lane 3 | 12 |   |   |   |   |   |   |   |
| Lane 3 to Lane 4 | 46 |   |   |   |   |   |   |   |
| Lane 4 to Lane 5 | 12 |   |   |   |   |   |   |   |
| Lane 5 to Lane 6 | 10 |   |   |   |   |   |   |   |
| Lane 6 centerline to nearest rewash cart side | 24 |   |   |   |   |   |   |   |
| Shield panel, BP-12 |   |   |   |   |   |   |   |   |
| Loss through one panel (dB) | 12 | BP-12 sheet, 902 to 928 MHz |   |   |   |   |   |   |
| Panel height (in) | 84 | BP-12 sheet |   |   |   |   |   |   |
| Path must be this far from any panel edge (in) | 12 | BP-12 sheet |   |   |   |   |   |   |
| Frequency |   |   |   |   |   |   |   |   |
| Design frequency (MHz) | 915 | Middle of the band, where the data sheets quote |   |   |   |   |   |   |
| Yuki's test frequency (MHz) | 915.25 | Cart test, Setup |   |   |   |   |   |   |
| Air path loss at 1 inch, design (dB) | -0.2271 | Add 20 log10 of the distance in inches |   |   |   |   |   |   |
| Air path loss at 1 inch, test (dB) | -0.2247 |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Cart test**

| Cart test: what linen costs in dB |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yuki's 42 turn-on readings from 7 May, with the air path, test cable and antenna gain taken out. What is left is the linen. |   |   |   |   |   |   |   |   |
| Test cable with connectors, swept (dB) |   |   |   | 1.3 |   |   |   |   |
| Test antenna gain to a linear tag, HA-9065C (dBi) |   |   |   | 6 |   |   |   |   |
| Average linen loss (dB) |   | FLAT | TERRY | FLAT fit | TERRY fit |   |   |   |
| 0 |   | 1.7154 | 2.382 | 1.5075 | 2.1305 |   |   |   |
| 3 |   | 2.5201 | 3.5201 | 2.6797 | 3.8813 |   |   |   |
| 6 |   | 3.6264 | 5.6264 | 3.852 | 5.6322 |   |   |   |
| 9 |   | 5.1105 | 7.4438 | 5.0243 | 7.383 |   |   |   |
| 12 |   | 6.2999 | 9.2166 | 6.1966 | 9.1339 |   |   |   |
| 15 |   | 7.3567 | 10.8567 | 7.3689 | 10.8848 |   |   |   |
| Air check: six no-cart readings against theory, average difference (dB) |   |   |   |   | 0.036 | Near zero, so the link math and data sheets agree with the test |   |   |
| Straight-line fit |   |   |   |   |   |   |   |   |
|   |   | FLAT | TERRY |   |   |   |   |   |
| At the liner (dB) |   | 1.5075 | 2.1305 |   |   |   |   |   |
| Per inch of linen (dB) |   | 0.3908 | 0.5836 |   |   |   |   |   |
| Worst reading above the line (dB) |   | 0.6033 | 0.6682 |   |   |   |   |   |
| Readings |   |   |   |   |   |   |   |   |
| Load, depth, distance and turn-on as Yuki recorded them. Keep each load in its own rows if you paste new readings. |   |   |   |   |   |   |   |   |
| Run | Tag | Load | Tag depth (in) | Antenna to tag (in) | Turn-on at reader (dBm) | Turn-on air alone would need (dBm) | Lost in linen (dB) | Above or below the fit (dB) |
| 1 | T1 | AIR |   | 36 | 11.75 | 12.2013 | -0.4513 |   |
| 2 | T2 | AIR |   | 36 | 12.5 | 12.2013 | 0.2987 |   |
| 3 | T3 | AIR |   | 36 | 12.5 | 12.2013 | 0.2987 |   |
| 4 | T1 | AIR |   | 51 | 15 | 15.2267 | -0.2267 |   |
| 5 | T2 | AIR |   | 51 | 15.25 | 15.2267 | 0.0233 |   |
| 6 | T3 | AIR |   | 51 | 15.5 | 15.2267 | 0.2733 |   |
| 7 | T1 | FLAT | 0 | 36 | 13.75 | 12.2013 | 1.5487 | 0.0412 |
| 8 | T2 | FLAT | 0 | 36 | 14 | 12.2013 | 1.7987 | 0.2912 |
| 9 | T3 | FLAT | 0 | 36 | 14 | 12.2013 | 1.7987 | 0.2912 |
| 10 | T1 | FLAT | 3 | 39 | 15.25 | 12.8965 | 2.3535 | -0.3263 |
| 11 | T2 | FLAT | 3 | 39 | 15.75 | 12.8965 | 2.8535 | 0.1737 |
| 12 | T3 | FLAT | 3 | 39 | 15.25 | 12.8965 | 2.3535 | -0.3263 |
| 13 | T1 | FLAT | 6 | 42 | 16.75 | 13.5402 | 3.2098 | -0.6423 |
| 14 | T2 | FLAT | 6 | 42 | 17.25 | 13.5402 | 3.7098 | -0.1423 |
| 15 | T3 | FLAT | 6 | 42 | 17.5 | 13.5402 | 3.9598 | 0.1077 |
| 16 | T1 | FLAT | 9 | 45 | 19.25 | 14.1395 | 5.1105 | 0.0862 |
| 17 | T2 | FLAT | 9 | 45 | 19.5 | 14.1395 | 5.3605 | 0.3362 |
| 18 | T3 | FLAT | 9 | 45 | 19 | 14.1395 | 4.8605 | -0.1638 |
| 19 | T1 | FLAT | 12 | 48 | 20.5 | 14.7001 | 5.7999 | -0.3967 |
| 20 | T2 | FLAT | 12 | 48 | 21 | 14.7001 | 6.2999 | 0.1033 |
| 21 | T3 | FLAT | 12 | 48 | 21.5 | 14.7001 | 6.7999 | 0.6033 |
| 22 | T1 | FLAT | 15 | 51 | 22.25 | 15.2267 | 7.0233 | -0.3455 |
| 23 | T2 | FLAT | 15 | 51 | 22.75 | 15.2267 | 7.5233 | 0.1545 |
| 24 | T3 | FLAT | 15 | 51 | 22.75 | 15.2267 | 7.5233 | 0.1545 |
| 25 | T1 | TERRY | 0 | 36 | 14.5 | 12.2013 | 2.2987 | 0.1682 |
| 26 | T2 | TERRY | 0 | 36 | 15 | 12.2013 | 2.7987 | 0.6682 |
| 27 | T3 | TERRY | 0 | 36 | 14.25 | 12.2013 | 2.0487 | -0.0818 |
| 28 | T1 | TERRY | 3 | 39 | 16.25 | 12.8965 | 3.3535 | -0.5279 |
| 29 | T2 | TERRY | 3 | 39 | 16.5 | 12.8965 | 3.6035 | -0.2779 |
| 30 | T3 | TERRY | 3 | 39 | 16.5 | 12.8965 | 3.6035 | -0.2779 |
| 31 | T1 | TERRY | 6 | 42 | 19 | 13.5402 | 5.4598 | -0.1724 |
| 32 | T2 | TERRY | 6 | 42 | 19 | 13.5402 | 5.4598 | -0.1724 |
| 33 | T3 | TERRY | 6 | 42 | 19.5 | 13.5402 | 5.9598 | 0.3276 |
| 34 | T1 | TERRY | 9 | 45 | 21.5 | 14.1395 | 7.3605 | -0.0225 |
| 35 | T2 | TERRY | 9 | 45 | 21.75 | 14.1395 | 7.6105 | 0.2275 |
| 36 | T3 | TERRY | 9 | 45 | 21.5 | 14.1395 | 7.3605 | -0.0225 |
| 37 | T1 | TERRY | 12 | 48 | 23.5 | 14.7001 | 8.7999 | -0.334 |
| 38 | T2 | TERRY | 12 | 48 | 24.5 | 14.7001 | 9.7999 | 0.666 |
| 39 | T3 | TERRY | 12 | 48 | 23.75 | 14.7001 | 9.0499 | -0.084 |
| 40 | T1 | TERRY | 15 | 51 | 26 | 15.2267 | 10.7733 | -0.1114 |

… (2 more rows in the original file)

(1 chart on this sheet)

**Sheet: Notes**

| How the model works and what it assumes |   |
|---|---|
| To change something | Cable lengths and connectors: Antennas, columns G and H. Loads, limits, distances and data sheet figures: Inputs. New test readings: Cart test. Cells are blue on yellow. |
| What moves by itself | The pick, the power, each cable type and setting, the panels, both read maps and the Summary checks. To hold the hardware you bought, fill in Inputs C6:C8 and the Force cable column on Antennas. |
| Margin | Power into the antenna + gain + pattern − air path loss − linen loss − tag sensitivity. |
| Gain | 6.0 dBi (HA-9065C) and 3.0 dBi (HA-6100C), the linear-tag figures Halden says to use for EIRP. The dBic figures would overstate the link by 3 dB. |
| Air path loss | Free space, over the slant distance from antenna to check point. |
| Pattern | Straight line between the 10° points on the Halden sheet. |
| Linen loss | A fixed loss at the liner plus a loss per inch, fitted to Yuki's readings after taking out air path, cable and gain. Applied along the slant path through the linen, cart packed solid side to side. |
| The heavier load | Chosen by net weight on Inputs. Terry at 642 lb also has the higher loss per inch. |
| Frequency | 915 MHz, where the sheets quote their figures. At the top hopping channel, 927.25 MHz, air path loss is 0.12 dB more, so the tightest point would have about 5.9 dB there. |
| Rounding | Settings round up to the next 0.25 dB so no antenna is under the target. |
| Reply path | Same losses in reverse, 9 dB down at the tag, through the lossiest cable. It has far more in hand than the wake-up path, so it never decides anything here. |
| Neighbors' tags | As RF-101 note 2. Antennas that face the neighbor are taken straight ahead. Antennas with their back to it lose the front-to-back ratio. Each lane's actual highest setting is used, not the target. |
| Which combination wins | The lowest EIRP among those that meet the FCC limits, reach every antenna within the reader's range, and hold strays off with one panel per position. |
| Not in the model | Floor and metal reflections, wet linen, tags lying face to face, and the drop in loss from carts packed loosely. |
| Sources | Meeting notes 13 May 2026. Cart penetration test 7 May 2026. Cable schedule rev 2. RF-101 and RF-102 Rev B. Data sheets: Kestwick KR-420 rev 2.3, Lavatag LT-58 ed. 7, Halden HAW-DS-114 Rev F, Coastline p. 41 2026, Barlow BP-12 issue 4. |

**Sheet: Calc combos**

| Working: every antenna position against every check point, heavier load |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Working: power needed at each check point from its best antenna (dBm), by combination |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one antenna looking at one check point. Column O is the power into that antenna that would give the tag the wanted margin. The Combinations sheet takes the best of the four antennas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna | Post | Antenna height (in) | Check height (in) | Across (in) | Straight across to tag (in) | Up or down (in) | Distance (in) | Angle off straight ahead (°) | Pattern (dB) | Air path loss (dB) | Linen, straight in (in) | Linen along the path (in) | Linen loss (dB) | Power needed into antenna (dBm) | No. |
| HA-9065C | Left | 18 | 62 | -12 | 18 | 44 | 47.5395 | 67.751 | -13.0353 | 33.314 | 3 | 7.9232 | 6.7546 | 39.1039 | 1 |
| HA-9065C | Left | 18 | 62 | -6 | 24 | 44 | 50.1199 | 61.3895 | -10.8724 | 33.7731 | 9 | 18.7949 | 13.0996 | 43.7451 | 2 |
| HA-9065C | Left | 18 | 62 | 0 | 30 | 44 | 53.2541 | 55.7131 | -9.0711 | 34.2999 | 15 | 26.6271 | 17.6705 | 47.0415 | 3 |
| HA-9065C | Left | 18 | 62 | 6 | 36 | 44 | 56.8507 | 50.7106 | -7.5203 | 34.8676 | 21 | 33.1629 | 21.485 | 49.8729 | 4 |
| HA-9065C | Left | 18 | 62 | 12 | 42 | 44 | 60.8276 | 46.3322 | -6.3097 | 35.4549 | 27 | 39.1035 | 24.952 | 52.7166 | 5 |
| HA-9065C | Left | 18 | 50 | -12 | 18 | 32 | 36.7151 | 60.6422 | -10.6184 | 31.0698 | 3 | 6.1192 | 5.7017 | 33.3899 | 6 |
| HA-9065C | Left | 18 | 50 | -6 | 24 | 32 | 40 | 53.1301 | -8.2703 | 31.8141 | 9 | 15 | 10.8848 | 36.9692 | 7 |
| HA-9065C | Left | 18 | 50 | 0 | 30 | 32 | 43.8634 | 46.8476 | -6.4489 | 32.6149 | 15 | 21.9317 | 14.9302 | 39.994 | 8 |
| HA-9065C | Left | 18 | 50 | 6 | 36 | 32 | 48.1664 | 41.6335 | -5.0411 | 33.4278 | 21 | 28.0971 | 18.5285 | 42.9973 | 9 |
| HA-9065C | Left | 18 | 50 | 12 | 42 | 32 | 52.8015 | 37.3039 | -4.0338 | 34.2258 | 27 | 33.9438 | 21.9407 | 46.2004 | 10 |
| HA-9065C | Left | 18 | 38 | -12 | 18 | 20 | 26.9072 | 48.0128 | -6.7635 | 28.3703 | 3 | 4.4845 | 4.7477 | 25.8815 | 11 |
| HA-9065C | Left | 18 | 38 | -6 | 24 | 20 | 31.241 | 39.8056 | -4.5592 | 29.6674 | 9 | 11.7154 | 8.9678 | 29.1943 | 12 |
| HA-9065C | Left | 18 | 38 | 0 | 30 | 20 | 36.0555 | 33.6901 | -3.2749 | 30.9123 | 15 | 18.0278 | 12.6518 | 32.839 | 13 |
| HA-9065C | Left | 18 | 38 | 6 | 36 | 20 | 41.1825 | 29.0546 | -2.3676 | 32.0671 | 21 | 24.0231 | 16.1508 | 36.5856 | 14 |
| HA-9065C | Left | 18 | 38 | 12 | 42 | 20 | 46.5188 | 25.4633 | -1.8649 | 33.1255 | 27 | 29.905 | 19.5836 | 40.5739 | 15 |
| HA-9065C | Left | 18 | 26 | -12 | 18 | 8 | 19.6977 | 23.9625 | -1.6547 | 25.6612 | 3 | 3.283 | 4.0465 | 17.3624 | 16 |
| HA-9065C | Left | 18 | 26 | -6 | 24 | 8 | 25.2982 | 18.4349 | -0.9748 | 27.8347 | 9 | 9.4868 | 7.6672 | 22.4766 | 17 |
| HA-9065C | Left | 18 | 26 | 0 | 30 | 8 | 31.0483 | 14.9314 | -0.6945 | 29.6136 | 15 | 15.5242 | 11.1907 | 27.4988 | 18 |
| HA-9065C | Left | 18 | 26 | 6 | 36 | 8 | 36.8782 | 12.5288 | -0.5023 | 31.1083 | 21 | 21.5123 | 14.6854 | 32.296 |   |
| HA-9065C | Left | 18 | 26 | 12 | 42 | 8 | 42.7551 | 10.7843 | -0.3627 | 32.3926 | 27 | 27.4854 | 18.1715 | 36.9269 |   |
| HA-9065C | Left | 18 | 11 | -12 | 18 | -7 | 19.3132 | 21.2505 | -1.2751 | 25.49 | 3 | 3.2189 | 4.0091 | 16.7741 |   |
| HA-9065C | Left | 18 | 11 | -6 | 24 | -7 | 25 | 16.2602 | -0.8008 | 27.7317 | 9 | 9.375 | 7.6019 | 22.1344 |   |
| HA-9065C | Left | 18 | 11 | 0 | 30 | -7 | 30.8058 | 13.134 | -0.5507 | 29.5455 | 15 | 15.4029 | 11.1199 | 27.2162 |   |
| HA-9065C | Left | 18 | 11 | 6 | 36 | -7 | 36.6742 | 11.0035 | -0.3803 | 31.0601 | 21 | 21.3933 | 14.616 | 32.0564 |   |
| HA-9065C | Left | 18 | 11 | 12 | 42 | -7 | 42.5793 | 9.4623 | -0.2839 | 32.3569 | 27 | 27.3724 | 18.1055 | 36.7463 |   |
| HA-9065C | Left | 24 | 62 | -12 | 18 | 38 | 42.0476 | 64.6538 | -11.9823 | 32.2477 | 3 | 7.0079 | 6.2204 | 36.4504 |   |
| HA-9065C | Left | 24 | 62 | -6 | 24 | 38 | 44.9444 | 57.7244 | -9.6946 | 32.8264 | 9 | 16.8542 | 11.9669 | 40.4878 |   |
| HA-9065C | Left | 24 | 62 | 0 | 30 | 38 | 48.4149 | 51.7098 | -7.83 | 33.4725 | 15 | 24.2074 | 16.2584 | 43.5609 |   |
| HA-9065C | Left | 24 | 62 | 6 | 36 | 38 | 52.345 | 46.5482 | -6.368 | 34.1504 | 21 | 30.5346 | 19.951 | 46.4694 |   |
| HA-9065C | Left | 24 | 62 | 12 | 42 | 38 | 56.6392 | 42.1376 | -5.1772 | 34.8352 | 27 | 36.4109 | 23.3806 | 49.393 |   |
| HA-9065C | Left | 24 | 50 | -12 | 18 | 26 | 31.6228 | 55.3048 | -8.9445 | 29.7729 | 3 | 5.2705 | 5.2064 | 29.9238 |   |
| HA-9065C | Left | 24 | 50 | -6 | 24 | 26 | 35.3836 | 47.2906 | -6.5685 | 30.7489 | 9 | 13.2689 | 9.8744 | 33.1918 |   |
| HA-9065C | Left | 24 | 50 | 0 | 30 | 26 | 39.6989 | 40.9144 | -4.8469 | 31.7484 | 15 | 19.8494 | 13.715 | 36.3103 |   |
| HA-9065C | Left | 24 | 50 | 6 | 36 | 26 | 44.4072 | 35.8377 | -3.7259 | 32.7219 | 21 | 25.9042 | 17.2487 | 39.6965 |   |
| HA-9065C | Left | 24 | 50 | 12 | 42 | 26 | 49.3964 | 31.7595 | -2.8695 | 33.6468 | 27 | 31.7548 | 20.6632 | 43.1795 |   |
| HA-9065C | Left | 24 | 38 | -12 | 18 | 14 | 22.8035 | 37.875 | -4.1537 | 26.9329 | 3 | 3.8006 | 4.3486 | 21.4352 |   |
| HA-9065C | Left | 24 | 38 | -6 | 24 | 14 | 27.7849 | 30.2564 | -2.5539 | 28.6491 | 9 | 10.4193 | 8.2114 | 25.4143 |   |
| HA-9065C | Left | 24 | 38 | 0 | 30 | 14 | 33.1059 | 25.0169 | -1.8024 | 30.171 | 15 | 16.5529 | 11.7911 | 29.7644 |   |
| HA-9065C | Left | 24 | 38 | 6 | 36 | 14 | 38.6264 | 21.2505 | -1.2751 | 31.5106 | 21 | 22.5321 | 15.2806 | 34.0663 |   |
| HA-9065C | Left | 24 | 38 | 12 | 42 | 14 | 44.2719 | 18.4349 | -0.9748 | 32.6954 | 27 | 28.4605 | 18.7406 | 38.4108 |   |
| HA-9065C | Left | 24 | 26 | -12 | 18 | 2 | 18.1108 | 6.3402 | -0.1902 | 24.9316 | 3 | 3.0185 | 3.8921 | 15.0139 |   |
| HA-9065C | Left | 24 | 26 | -6 | 24 | 2 | 24.0832 | 4.7636 | -0.1429 | 27.4072 | 9 | 9.0312 | 7.4012 | 20.9513 |   |
| HA-9065C | Left | 24 | 26 | 0 | 30 | 2 | 30.0666 | 3.8141 | -0.1144 | 29.3346 | 15 | 15.0333 | 10.9042 | 26.3532 |   |
| HA-9065C | Left | 24 | 26 | 6 | 36 | 2 | 36.0555 | 3.1798 | -0.0954 | 30.9123 | 21 | 21.0324 | 14.4054 | 31.4131 |   |
| HA-9065C | Left | 24 | 26 | 12 | 42 | 2 | 42.0476 | 2.7263 | -0.0818 | 32.2477 | 27 | 27.0306 | 17.906 | 36.2355 |   |
| HA-9065C | Left | 24 | 11 | -12 | 18 | -13 | 22.2036 | 35.8377 | -3.7259 | 26.7013 | 3 | 3.7006 | 4.2902 | 20.7175 |   |
| HA-9065C | Left | 24 | 11 | -6 | 24 | -13 | 27.2947 | 28.4429 | -2.282 | 28.4944 | 9 | 10.2355 | 8.1041 | 24.8806 |   |
| HA-9065C | Left | 24 | 11 | 0 | 30 | -13 | 32.6956 | 23.4287 | -1.58 | 30.0627 | 15 | 16.3478 | 11.6714 | 29.314 |   |
| HA-9065C | Left | 24 | 11 | 6 | 36 | -13 | 38.2753 | 19.8552 | -1.0884 | 31.4313 | 21 | 22.3273 | 15.1611 | 33.6808 |   |
| HA-9065C | Left | 24 | 11 | 12 | 42 | -13 | 43.9659 | 17.1985 | -0.8759 | 32.6352 | 27 | 28.2638 | 18.6258 | 38.1368 |   |
| HA-9065C | Left | 30 | 62 | -12 | 18 | 32 | 36.7151 | 60.6422 | -10.6184 | 31.0698 | 3 | 6.1192 | 5.7017 | 33.3899 |   |
| HA-9065C | Left | 30 | 62 | -6 | 24 | 32 | 40 | 53.1301 | -8.2703 | 31.8141 | 9 | 15 | 10.8848 | 36.9692 |   |
| HA-9065C | Left | 30 | 62 | 0 | 30 | 32 | 43.8634 | 46.8476 | -6.4489 | 32.6149 | 15 | 21.9317 | 14.9302 | 39.994 |   |
| HA-9065C | Left | 30 | 62 | 6 | 36 | 32 | 48.1664 | 41.6335 | -5.0411 | 33.4278 | 21 | 28.0971 | 18.5285 | 42.9973 |   |
| HA-9065C | Left | 30 | 62 | 12 | 42 | 32 | 52.8015 | 37.3039 | -4.0338 | 34.2258 | 27 | 33.9438 | 21.9407 | 46.2004 |   |
| HA-9065C | Left | 30 | 50 | -12 | 18 | 20 | 26.9072 | 48.0128 | -6.7635 | 28.3703 | 3 | 4.4845 | 4.7477 | 25.8815 |   |
| HA-9065C | Left | 30 | 50 | -6 | 24 | 20 | 31.241 | 39.8056 | -4.5592 | 29.6674 | 9 | 11.7154 | 8.9678 | 29.1943 |   |

… (544 more rows and more columns in the original file)

**Sheet: Calc map**

| Working: the setup in use, all four antennas, both loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds the Read map. Reply is the tag answer arriving at the reader port through the lossiest cable run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power used (dBm) |   | 28.8712 | The target, or the weakest antenna if a setting falls short of it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna | Post | Antenna height (in) | Check height (in) | Across (in) | Straight across to tag (in) | Up or down (in) | Distance (in) | Angle (°) | Pattern (dB) | Air path loss (dB) | Linen, straight in (in) | Linen along the path (in) | FLAT linen loss (dB) | TERRY linen loss (dB) | FLAT margin (dB) |
| Left high | Left | 50 | 62 | -12 | 18 | 12 | 21.6333 | 33.6901 | -3.2749 | 26.4753 | 3 | 3.6056 | 2.9164 | 4.2347 | 16.2046 |
| Left high | Left | 50 | 62 | -6 | 24 | 12 | 26.8328 | 26.5651 | -2.0191 | 28.3462 | 9 | 10.0623 | 5.4394 | 8.003 | 13.0665 |
| Left high | Left | 50 | 62 | 0 | 30 | 12 | 32.311 | 21.8014 | -1.3522 | 29.9599 | 15 | 16.1555 | 7.8204 | 11.5591 | 9.7387 |
| Left high | Left | 50 | 62 | 6 | 36 | 12 | 37.9473 | 18.4349 | -0.9748 | 31.3565 | 21 | 22.1359 | 10.1573 | 15.0494 | 6.3826 |
| Left high | Left | 50 | 62 | 12 | 42 | 12 | 43.6807 | 15.9454 | -0.7756 | 32.5787 | 27 | 28.0804 | 12.4802 | 18.5187 | 3.0367 |
| Left high | Left | 50 | 50 | -12 | 18 | 0 | 18 | 0 | 0 | 24.8783 | 3 | 3 | 2.6797 | 3.8813 | 21.3131 |
| Left high | Left | 50 | 50 | -6 | 24 | 0 | 24 | 0 | 0 | 27.3771 | 9 | 9 | 5.0243 | 7.383 | 16.4698 |
| Left high | Left | 50 | 50 | 0 | 30 | 0 | 30 | 0 | 0 | 29.3153 | 15 | 15 | 7.3689 | 10.8848 | 12.187 |
| Left high | Left | 50 | 50 | 6 | 36 | 0 | 36 | 0 | 0 | 30.8989 | 21 | 21 | 9.7135 | 14.3865 | 8.2588 |
| Left high | Left | 50 | 50 | 12 | 42 | 0 | 42 | 0 | 0 | 32.2379 | 27 | 27 | 12.058 | 17.8882 | 4.5753 |
| Left high | Left | 50 | 38 | -12 | 18 | -12 | 21.6333 | 33.6901 | -3.2749 | 26.4753 | 3 | 3.6056 | 2.9164 | 4.2347 | 16.2046 |
| Left high | Left | 50 | 38 | -6 | 24 | -12 | 26.8328 | 26.5651 | -2.0191 | 28.3462 | 9 | 10.0623 | 5.4394 | 8.003 | 13.0665 |
| Left high | Left | 50 | 38 | 0 | 30 | -12 | 32.311 | 21.8014 | -1.3522 | 29.9599 | 15 | 16.1555 | 7.8204 | 11.5591 | 9.7387 |
| Left high | Left | 50 | 38 | 6 | 36 | -12 | 37.9473 | 18.4349 | -0.9748 | 31.3565 | 21 | 22.1359 | 10.1573 | 15.0494 | 6.3826 |
| Left high | Left | 50 | 38 | 12 | 42 | -12 | 43.6807 | 15.9454 | -0.7756 | 32.5787 | 27 | 28.0804 | 12.4802 | 18.5187 | 3.0367 |
| Left high | Left | 50 | 26 | -12 | 18 | -24 | 30 | 53.1301 | -8.2703 | 29.3153 | 3 | 5 | 3.4613 | 5.0486 | 7.8243 |
| Left high | Left | 50 | 26 | -6 | 24 | -24 | 33.9411 | 45 | -5.95 | 30.3874 | 9 | 12.7279 | 6.481 | 9.5587 | 6.0528 |
| Left high | Left | 50 | 26 | 0 | 30 | -24 | 38.4187 | 38.6598 | -4.3186 | 31.4637 | 15 | 19.2094 | 9.0137 | 13.3414 | 4.0752 |
| Left high | Left | 50 | 26 | 6 | 36 | -24 | 43.2666 | 33.6901 | -3.2749 | 32.4959 | 21 | 25.2389 | 11.3698 | 16.8604 | 1.7305 |
| Left high | Left | 50 | 26 | 12 | 42 | -24 | 48.3735 | 29.7449 | -2.4643 | 33.465 | 27 | 31.0973 | 13.6591 | 20.2794 | -0.7172 |
| Left high | Left | 50 | 11 | -12 | 18 | -39 | 42.9535 | 65.2249 | -12.1765 | 32.4328 | 3 | 7.1589 | 4.3049 | 6.3085 | -0.043 |
| Left high | Left | 50 | 11 | -6 | 24 | -39 | 45.793 | 58.3925 | -9.9017 | 32.9889 | 9 | 17.1724 | 8.2178 | 12.1526 | -2.2371 |
| Left high | Left | 50 | 11 | 0 | 30 | -39 | 49.2037 | 52.4314 | -8.0537 | 33.6128 | 15 | 24.6018 | 11.1209 | 16.4886 | -3.9163 |
| Left high | Left | 50 | 11 | 6 | 36 | -39 | 53.0754 | 47.2906 | -6.5685 | 34.2707 | 21 | 30.9607 | 13.6057 | 20.1997 | -5.5737 |
| Left high | Left | 50 | 11 | 12 | 42 | -39 | 57.3149 | 42.8789 | -5.3773 | 34.9382 | 27 | 36.8453 | 15.9052 | 23.6341 | -7.3495 |
| Left low | Left | 18 | 62 | -12 | 18 | 44 | 47.5395 | 67.751 | -13.0353 | 33.314 | 3 | 7.9232 | 4.6036 | 6.7546 | -2.0816 |
| Left low | Left | 18 | 62 | -6 | 24 | 44 | 50.1199 | 61.3895 | -10.8724 | 33.7731 | 9 | 18.7949 | 8.8518 | 13.0996 | -4.6261 |
| Left low | Left | 18 | 62 | 0 | 30 | 44 | 53.2541 | 55.7131 | -9.0711 | 34.2999 | 15 | 26.6271 | 11.9123 | 17.6705 | -6.4121 |
| Left low | Left | 18 | 62 | 6 | 36 | 44 | 56.8507 | 50.7106 | -7.5203 | 34.8676 | 21 | 33.1629 | 14.4663 | 21.485 | -7.9829 |
| Left low | Left | 18 | 62 | 12 | 42 | 44 | 60.8276 | 46.3322 | -6.3097 | 35.4549 | 27 | 39.1035 | 16.7876 | 24.952 | -9.681 |
| Left low | Left | 18 | 50 | -12 | 18 | 32 | 36.7151 | 60.6422 | -10.6184 | 31.0698 | 3 | 6.1192 | 3.8986 | 5.7017 | 3.2845 |
| Left low | Left | 18 | 50 | -6 | 24 | 32 | 40 | 53.1301 | -8.2703 | 31.8141 | 9 | 15 | 7.3689 | 10.8848 | 1.4179 |
| Left low | Left | 18 | 50 | 0 | 30 | 32 | 43.8634 | 46.8476 | -6.4489 | 32.6149 | 15 | 21.9317 | 10.0775 | 14.9302 | -0.2701 |
| Left low | Left | 18 | 50 | 6 | 36 | 32 | 48.1664 | 41.6335 | -5.0411 | 33.4278 | 21 | 28.0971 | 12.4867 | 18.5285 | -2.0843 |
| Left low | Left | 18 | 50 | 12 | 42 | 32 | 52.8015 | 37.3039 | -4.0338 | 34.2258 | 27 | 33.9438 | 14.7714 | 21.9407 | -4.1598 |
| Left low | Left | 18 | 38 | -12 | 18 | 20 | 26.9072 | 48.0128 | -6.7635 | 28.3703 | 3 | 4.4845 | 3.2598 | 4.7477 | 10.4777 |
| Left low | Left | 18 | 38 | -6 | 24 | 20 | 31.241 | 39.8056 | -4.5592 | 29.6674 | 9 | 11.7154 | 6.0854 | 8.9678 | 8.5593 |
| Left low | Left | 18 | 38 | 0 | 30 | 20 | 36.0555 | 33.6901 | -3.2749 | 30.9123 | 15 | 18.0278 | 8.552 | 12.6518 | 6.132 |
| Left low | Left | 18 | 38 | 6 | 36 | 20 | 41.1825 | 29.0546 | -2.3676 | 32.0671 | 21 | 24.0231 | 10.8948 | 16.1508 | 3.5416 |
| Left low | Left | 18 | 38 | 12 | 42 | 20 | 46.5188 | 25.4633 | -1.8649 | 33.1255 | 27 | 29.905 | 13.1932 | 19.5836 | 0.6877 |
| Left low | Left | 18 | 26 | -12 | 18 | 8 | 19.6977 | 23.9625 | -1.6547 | 25.6612 | 3 | 3.283 | 2.7903 | 4.0465 | 18.765 |
| Left low | Left | 18 | 26 | -6 | 24 | 8 | 25.2982 | 18.4349 | -0.9748 | 27.8347 | 9 | 9.4868 | 5.2145 | 7.6672 | 14.8472 |
| Left low | Left | 18 | 26 | 0 | 30 | 8 | 31.0483 | 14.9314 | -0.6945 | 29.6136 | 15 | 15.5242 | 7.5737 | 11.1907 | 10.9893 |
| Left low | Left | 18 | 26 | 6 | 36 | 8 | 36.8782 | 12.5288 | -0.5023 | 31.1083 | 21 | 21.5123 | 9.9136 | 14.6854 | 7.347 |
| Left low | Left | 18 | 26 | 12 | 42 | 8 | 42.7551 | 10.7843 | -0.3627 | 32.3926 | 27 | 27.4854 | 12.2477 | 18.1715 | 3.8681 |
| Left low | Left | 18 | 11 | -12 | 18 | -7 | 19.3132 | 21.2505 | -1.2751 | 25.49 | 3 | 3.2189 | 2.7653 | 4.0091 | 19.3409 |
| Left low | Left | 18 | 11 | -6 | 24 | -7 | 25 | 16.2602 | -0.8008 | 27.7317 | 9 | 9.375 | 5.1708 | 7.6019 | 15.1679 |
| Left low | Left | 18 | 11 | 0 | 30 | -7 | 30.8058 | 13.134 | -0.5507 | 29.5455 | 15 | 15.4029 | 7.5263 | 11.1199 | 11.2486 |
| Left low | Left | 18 | 11 | 6 | 36 | -7 | 36.6742 | 11.0035 | -0.3803 | 31.0601 | 21 | 21.3933 | 9.8671 | 14.616 | 7.5637 |
| Left low | Left | 18 | 11 | 12 | 42 | -7 | 42.5793 | 9.4623 | -0.2839 | 32.3569 | 27 | 27.3724 | 12.2036 | 18.1055 | 4.0269 |
| Right high | Right | 50 | 62 | -12 | 42 | 12 | 43.6807 | 15.9454 | -0.7756 | 32.5787 | 27 | 28.0804 | 12.4802 | 18.5187 | 3.0367 |
| Right high | Right | 50 | 62 | -6 | 36 | 12 | 37.9473 | 18.4349 | -0.9748 | 31.3565 | 21 | 22.1359 | 10.1573 | 15.0494 | 6.3826 |
| Right high | Right | 50 | 62 | 0 | 30 | 12 | 32.311 | 21.8014 | -1.3522 | 29.9599 | 15 | 16.1555 | 7.8204 | 11.5591 | 9.7387 |
| Right high | Right | 50 | 62 | 6 | 24 | 12 | 26.8328 | 26.5651 | -2.0191 | 28.3462 | 9 | 10.0623 | 5.4394 | 8.003 | 13.0665 |
| Right high | Right | 50 | 62 | 12 | 18 | 12 | 21.6333 | 33.6901 | -3.2749 | 26.4753 | 3 | 3.6056 | 2.9164 | 4.2347 | 16.2046 |
| Right high | Right | 50 | 50 | -12 | 42 | 0 | 42 | 0 | 0 | 32.2379 | 27 | 27 | 12.058 | 17.8882 | 4.5753 |

… (44 more rows and more columns in the original file)
