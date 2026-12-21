# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## clean\_dock\_portal\_RF\_model.xlsx

[Open the file](output/clean_dock_portal_RF_model.xlsx) · Excel workbook, 149 KB

**Sheet: Summary**

| Clean dock RFID portals: setup for Lanes 1 to 6 |   |   |   |
|---|---|---|---|
| Wiregrass Healthcare Linen Cooperative, Dothan plant. Built on the 13 May 2026 decisions, drawings RF-101 and RF-102 Rev B, cable schedule rev 2 and the 7 May cart test. |   |   |   |
| The setup, same on all six lanes |   |   |   |
| Antenna model | HA-9065C | Halden, two on each post, facing straight across |   |
| Low antennas, to center (in) | 18 | Both posts. Holes offered: 18, 24, 30 |   |
| High antennas, to center (in) | 50 | Both posts. Holes offered: 44, 50, 56 |   |
| Power into every antenna (dBm) | 28.8712 | EIRP 34.87 dBm. Reader steps put each antenna 0 to 0.24 dB over this |   |
| Transmit settings (dBm) | 30.00 to 31.25 | One for each port, on Antenna schedule |   |
| Runs in CL-240 | 15 | By run, on Antenna schedule |   |
| Runs in CL-400 | 9 | Only where CL-240 would need more than the reader can give |   |
| Shield panels at | B, C, E, F, G | Left open: A, D |   |
| Read mode | Mode 3 | As agreed 13 May |   |
| Combinations that meet every rule | 1 of 18 | All 18 are on Combinations |   |
| Does it hold? | Limit | Result | How it was checked |
| Weakest check point, TERRY load | at least 6.0 dB | 6.00 dB, OK | 25 check points, best of four antennas. FLAT at the same power: 9.7 dB |
| Every antenna reaches the target power | 0 dB or more over | 0.01 dB, OK | 24 of 24 antennas OK, after cable and connectors |
| Highest power into an antenna | up to 30.0 dBm | 29.11 dBm, OK | FCC limit, conducted |
| Highest EIRP | up to 36.0 dBm | 35.11 dBm, OK | FCC limit, with the gain figure the antenna sheet names for it |
| Nearest neighboring tag, panels fitted | at least 3.0 dB short | 5.30 dB, OK | 22 paths to the next lane or the rewash queue, both directions |
| Tag answer back at the reader, weakest point | at least 6.0 dB | 25.90 dB, OK | Over the Mode 3 receive sensitivity, after the cable run with the most loss |
| To order | Order number | Quantity | Note |
| Antennas | HA-9065C-US-RT | 24 | Four for each lane |
| Readers | KR-420-US | 6 | One for each lane. Take off any already bought. Powered by PoE+ from the switch ports |
| Cable runs, CL-240 | CL-240-RR-nn | 15 | 272 ft in all. One row each on Antenna schedule, with its order number |
| Cable runs, CL-400 | CL-400-RR-nn | 9 | 392 ft in all. One row each on Antenna schedule, with its order number |
| Coupler for the two-piece run | not in our data sheets | 1 | RP-TNC jack to jack. Lane 5 left high is two pieces, and both have plugs on each end. Hold this run until Laura gives the two piece lengths |
| Shield panels | BP-12-67 | 5 | Each comes with two feet and anchors |

**Sheet: Combinations**

| Every portal we could have built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two antenna models by three low holes by three high holes. Each row is set to the lowest power that gives the agreed margin at its weakest check point with the heavier load, then held against the FCC limits and the longest cable run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combination in use |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Best combination found |   |   | 2 | Leave the yellow cell empty and the workbook uses the lowest-power combination that meets every rule. Type a number from 1 to 18 to run that combination through the read map, antenna schedule and shield panels instead. If no combination meets the rules, the one that comes closest at the FCC limit … |   |   |   |   |   |   |   |   |   |   |   |
| Force a different one (1 to 18) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In use |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna model |   |   | HA-9065C |   |   |   |   |   |   |   |   |   |   |   |   |
| Low hole (in) |   |   | 18 |   |   |   |   |   |   |   |   |   |   |   |   |
| High hole (in) |   |   | 50 |   |   |   |   |   |   |   |   |   |   |   |   |
| Power into every antenna (dBm) |   |   | 28.8712 |   |   |   |   |   |   |   |   |   |   |   |   |
| EIRP (dBm) |   |   | 34.8712 |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna column on Inputs (1 or 2) |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gain to a linearly polarized tag (dBi) |   |   | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| Front-to-back ratio (dB) |   |   | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | Best link from any of the four antennas to each check point, heavier load (dB). Shelf and inches across. |   |   |   |
| No. | Antenna | Low hole (in) | High hole (in) | Weakest check point | Power needed into antenna (dBm) | EIRP at that power (dBm) | FCC limit into this antenna (dBm) | Margin at the FCC limit (dB) | Setting needed on the longest run, in CL-400 (dBm) | Verdict | Rank figure: EIRP if it meets all | S1 12 L | S1 6 L | S1 center | S1 6 R |
| 1 | HA-9065C | 18 | 44 | Shelf 5, center | 31.6927 | 37.6927 | 30 | 4.3073 | 33.9207 | Over the FCC limit by 1.69 dB |   | -24.7741 | -30.1344 | -35.2162 | -30.1344 |
| 2 | HA-9065C | 18 | 50 | Shelf 3, center | 28.8712 | 34.8712 | 30 | 7.1288 | 31.0992 | Meets every rule | 34.8712 | -24.7741 | -30.1344 | -35.2162 | -30.1344 |
| 3 | HA-9065C | 18 | 56 | Shelf 3, center | 31.6927 | 37.6927 | 30 | 4.3073 | 33.9207 | Over the FCC limit by 1.69 dB |   | -24.7741 | -30.1344 | -35.2162 | -30.1344 |
| 4 | HA-9065C | 24 | 44 | Shelf 5, center | 31.6927 | 37.6927 | 30 | 4.3073 | 33.9207 | Over the FCC limit by 1.69 dB |   | -28.7175 | -32.8806 | -37.314 | -32.8806 |
| 5 | HA-9065C | 24 | 50 | Shelf 1, center | 29.314 | 35.314 | 30 | 6.686 | 31.542 | Longest run needs 31.54 dBm, reader stops at 31.50 |   | -28.7175 | -32.8806 | -37.314 | -32.8806 |
| 6 | HA-9065C | 24 | 56 | Shelf 3, center | 29.7644 | 35.7644 | 30 | 6.2356 | 31.9924 | Longest run needs 31.99 dBm, reader stops at 31.50 |   | -28.7175 | -32.8806 | -37.314 | -32.8806 |
| 7 | HA-9065C | 30 | 44 | Shelf 1, center | 32.2658 | 38.2658 | 30 | 3.7342 | 34.4938 | Over the FCC limit by 2.27 dB |   | -33.1741 | -36.5772 | -40.2658 | -36.5772 |
| 8 | HA-9065C | 30 | 50 | Shelf 1, center | 32.2658 | 38.2658 | 30 | 3.7342 | 34.4938 | Over the FCC limit by 2.27 dB |   | -33.1741 | -36.5772 | -40.2658 | -36.5772 |
| 9 | HA-9065C | 30 | 56 | Shelf 1, center | 32.2658 | 38.2658 | 30 | 3.7342 | 34.4938 | Over the FCC limit by 2.27 dB |   | -33.1741 | -36.5772 | -40.2658 | -36.5772 |
| 10 | HA-6100C | 18 | 44 | Shelf 5, center | 33.1674 | 36.1674 | 30 | 2.8326 | 35.3954 | Over the FCC limit by 3.17 dB |   | -27.0741 | -32.684 | -37.8908 | -32.684 |
| 11 | HA-6100C | 18 | 50 | Shelf 3, center | 31.1271 | 34.1271 | 30 | 4.8729 | 33.3551 | Over the FCC limit by 1.13 dB |   | -27.0741 | -32.684 | -37.8908 | -32.684 |
| 12 | HA-6100C | 18 | 56 | Shelf 3, center | 33.1674 | 36.1674 | 30 | 2.8326 | 35.3954 | Over the FCC limit by 3.17 dB |   | -27.0741 | -32.684 | -37.8908 | -32.684 |
| 13 | HA-6100C | 24 | 44 | Shelf 5, center | 33.1674 | 36.1674 | 30 | 2.8326 | 35.3954 | Over the FCC limit by 3.17 dB |   | -29.5586 | -34.6051 | -39.4397 | -34.6051 |
| 14 | HA-6100C | 24 | 50 | Shelf 1, center | 31.4397 | 34.4397 | 30 | 4.5603 | 33.6677 | Over the FCC limit by 1.44 dB |   | -29.5586 | -34.6051 | -39.4397 | -34.6051 |
| 15 | HA-6100C | 24 | 56 | Shelf 3, center | 31.7631 | 34.7631 | 30 | 4.2369 | 33.9911 | Over the FCC limit by 1.76 dB |   | -29.5586 | -34.6051 | -39.4397 | -34.6051 |
| 16 | HA-6100C | 30 | 44 | Shelf 1, center | 33.5606 | 36.5606 | 30 | 2.4394 | 35.7886 | Over the FCC limit by 3.56 dB |   | -32.4263 | -37.0895 | -41.5606 | -37.0895 |
| 17 | HA-6100C | 30 | 50 | Shelf 1, center | 33.5606 | 36.5606 | 30 | 2.4394 | 35.7886 | Over the FCC limit by 3.56 dB |   | -32.4263 | -37.0895 | -41.5606 | -37.0895 |
| 18 | HA-6100C | 30 | 56 | Shelf 1, center | 33.5606 | 36.5606 | 30 | 2.4394 | 35.7886 | Over the FCC limit by 3.56 dB |   | -32.4263 | -37.0895 | -41.5606 | -37.0895 |
| Where the weakest point ties on two shelves, the first is named. With the loads as tested, HA-6100C needs less EIRP than HA-9065C on the same holes because its beam is wider, but its lower gain means more power into the antenna, and the 30 dBm limit stops it first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Read map**

| Read map of the cart cross-section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Margin over tag wake-up, in dB, from the best of the four antennas. HA-9065C at 18 in and 50 in on both posts, 28.87 dBm into each antenna. Looking along the lane toward the door. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heavier load: TERRY |   |   |   |   |   |   |   | Other load: FLAT |   |   |   |   |   |   |   |
| Shelf | Height (in) | 12 in left | 6 in left | Center | 6 in right | 12 in right |   | Shelf | Height (in) | 12 in left | 6 in left | Center | 6 in right | 12 in right |   |
| 5 | 62 | 14.8862 | 10.5029 | 6 | 10.5029 | 14.8862 |   | 5 | 62 | 16.2046 | 13.0665 | 9.7387 | 13.0665 | 16.2046 |   |
| 4 | 50 | 20.1116 | 14.1111 | 8.6711 | 14.1111 | 20.1116 |   | 4 | 50 | 21.3131 | 16.4698 | 12.187 | 16.4698 | 21.3131 |   |
| 3 | 38 | 14.8862 | 10.5029 | 6 | 10.5029 | 14.8862 |   | 3 | 38 | 16.2046 | 13.0665 | 9.7387 | 13.0665 | 16.2046 |   |
| 2 | 26 | 17.5088 | 12.3946 | 7.3724 | 12.3946 | 17.5088 |   | 2 | 26 | 18.765 | 14.8472 | 10.9893 | 14.8472 | 18.765 |   |
| 1 | 11 | 18.0971 | 12.7368 | 7.655 | 12.7368 | 18.0971 |   | 1 | 11 | 19.3409 | 15.1679 | 11.2486 | 15.1679 | 19.3409 |   |
| Red: under the agreed margin. Yellow: less than 3 dB over it. Light green: 3 to 8 dB over. Dark green: 8 dB or more over. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna that serves each point, TERRY |   |   |   |   |   |   |   | Return link: margin at the reader, TERRY (dB) |   |   |   |   |   |   |   |
| Shelf | Height (in) | 12 in left | 6 in left | Center | 6 in right | 12 in right |   | Shelf | Height (in) | 12 in left | 6 in left | Center | 6 in right | 12 in right |   |
| 5 | 62 | Left high | Left high | Either high | Right high | Right high |   | 5 | 62 | 43.6732 | 34.9065 | 25.9008 | 34.9065 | 43.6732 |   |
| 4 | 50 | Left high | Left high | Either high | Right high | Right high |   | 4 | 50 | 54.1239 | 42.1229 | 31.2431 | 42.1229 | 54.1239 |   |
| 3 | 38 | Left high | Left high | Either high | Right high | Right high |   | 3 | 38 | 43.6732 | 34.9065 | 25.9008 | 34.9065 | 43.6732 |   |
| 2 | 26 | Left low | Left low | Either low | Right low | Right low |   | 2 | 26 | 48.9184 | 38.6899 | 28.6455 | 38.6899 | 48.9184 |   |
| 1 | 11 | Left low | Left low | Either low | Right low | Right low |   | 1 | 11 | 50.095 | 39.3744 | 29.2109 | 39.3744 | 50.095 |   |
| The return link is the tag's answer getting back through the same linen, after the longest-loss cable, against the sensitivity of the read mode in use. It has far more to spare than the wake-up link, so wake-up is what sets the power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Try any spot in the cart |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Across (in, left is minus) |   | 0 |   | Margin here, TERRY (dB) |   |   |   |   | 4.1866 |   |   |   |   |   |   |
| Height (in) |   | 34 |   | Margin here, FLAT (dB) |   |   |   |   | 8.0882 |   |   |   |   |   |   |
| It opens at the worst gap inside the stack: dead center, 34 in up, halfway between the low and high antennas. The agreed test is the 25 check points. This is only to see what lies between them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Antenna | Height (in) | Straight across (in) | Up or down (in) | Path (in) | Angle (°) | Pattern (dB) | Free-space loss (dB) | Linen on path (in) | Link before linen (dB) | Margin, heavier (dB) | Margin, other (dB) |   |   |   |   |
| Left high | 50 | 30 | 16 | 34 | 28.0725 | -2.2301 | 30.4025 | 17 | -26.6326 | 4.1866 | 8.0882 |   |   |   |   |
| Right high | 50 | 30 | 16 | 34 | 28.0725 | -2.2301 | 30.4025 | 17 | -26.6326 | 4.1866 | 8.0882 |   |   |   |   |
| Left low | 18 | 30 | 16 | 34 | 28.0725 | -2.2301 | 30.4025 | 17 | -26.6326 | 4.1866 | 8.0882 |   |   |   |   |
| Right low | 18 | 30 | 16 | 34 | 28.0725 | -2.2301 | 30.4025 | 17 | -26.6326 | 4.1866 | 8.0882 |   |   |   |   |
| Working for the maps: margin at each check point from each antenna in use (dB) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Heavier load, by antenna |   |   |   |   |   |   |   |   |   | Other load, by antenna |
| Check point | Shelf | Height (in) | Across (in) |   | Left high | Right high | Left low | Right low | Best | Served by | Power at tag (dBm) | Power back at reader (dBm) | Return margin (dB) |   | Left high |
| 1 | 1 | 11 | -12 |   | -2.0466 | -15.0784 | 18.0971 | -1.8751 | 18.0971 | Left low | 4.0971 | -31.905 | 50.095 |   | -0.043 |
| 2 | 1 | 11 | -6 |   | -6.1719 | -12.1677 | 12.7368 | 2.8148 | 12.7368 | Left low | -1.2632 | -42.6256 | 39.3744 |   | -2.2371 |
| 3 | 1 | 11 | 0 |   | -9.2839 | -9.2839 | 7.655 | 7.655 | 7.655 | Either low | -6.345 | -52.7891 | 29.2109 |   | -3.9163 |
| 4 | 1 | 11 | 6 |   | -12.1677 | -6.1719 | 2.8148 | 12.7368 | 12.7368 | Right low | -1.2632 | -42.6256 | 39.3744 |   | -5.5737 |
| 5 | 1 | 11 | 12 |   | -15.0784 | -2.0466 | -1.8751 | 18.0971 | 18.0971 | Right low | 4.0971 | -31.905 | 50.095 |   | -7.3495 |
| 6 | 2 | 26 | -12 |   | 6.237 | -7.3376 | 17.5088 | -2.0557 | 17.5088 | Left low | 3.5088 | -33.0816 | 48.9184 |   | 7.8243 |
| 7 | 2 | 26 | -6 |   | 2.9751 | -3.76 | 12.3946 | 2.5752 | 12.3946 | Left low | -1.6054 | -43.3101 | 38.6899 |   | 6.0528 |
| 8 | 2 | 26 | 0 |   | -0.2525 | -0.2525 | 7.3724 | 7.3724 | 7.3724 | Either low | -6.6276 | -53.3545 | 28.6455 |   | 4.0752 |
| 9 | 2 | 26 | 6 |   | -3.76 | 2.9751 | 2.5752 | 12.3946 | 12.3946 | Right low | -1.6054 | -43.3101 | 38.6899 |   | 1.7305 |
| 10 | 2 | 26 | 12 |   | -7.3376 | 6.237 | -2.0557 | 17.5088 | 17.5088 | Right low | 3.5088 | -33.0816 | 48.9184 |   | -0.7172 |
| 11 | 3 | 38 | -12 |   | 14.8862 | -3.0018 | 8.9898 | -5.7027 | 14.8862 | Left high | 0.8862 | -38.3268 | 43.6732 |   | 16.2046 |
| 12 | 3 | 38 | -6 |   | 10.5029 | 1.4905 | 5.6769 | -1.7144 | 10.5029 | Left high | -3.4971 | -47.0935 | 34.9065 |   | 13.0665 |
| 13 | 3 | 38 | 0 |   | 6 | 6 | 2.0322 | 2.0322 | 6 | Either high | -8 | -56.0992 | 25.9008 |   | 9.7387 |
| 14 | 3 | 38 | 6 |   | 1.4905 | 10.5029 | -1.7144 | 5.6769 | 10.5029 | Right high | -3.4971 | -47.0935 | 34.9065 |   | 6.3826 |
| 15 | 3 | 38 | 12 |   | -3.0018 | 14.8862 | -5.7027 | 8.9898 | 14.8862 | Right high | 0.8862 | -38.3268 | 43.6732 |   | 3.0367 |
| 16 | 4 | 50 | -12 |   | 20.1116 | -1.2548 | 1.4813 | -11.3292 | 20.1116 | Left high | 6.1116 | -27.8761 | 54.1239 |   | 21.3131 |
| 17 | 4 | 50 | -6 |   | 14.1111 | 3.5858 | -2.098 | -8.1261 | 14.1111 | Left high | 0.1111 | -39.8771 | 42.1229 |   | 16.4698 |
| 18 | 4 | 50 | 0 |   | 8.6711 | 8.6711 | -5.1228 | -5.1228 | 8.6711 | Either high | -5.3289 | -50.7569 | 31.2431 |   | 12.187 |
| 19 | 4 | 50 | 6 |   | 3.5858 | 14.1111 | -8.1261 | -2.098 | 14.1111 | Right high | 0.1111 | -39.8771 | 42.1229 |   | 8.2588 |
| 20 | 4 | 50 | 12 |   | -1.2548 | 20.1116 | -11.3292 | 1.4813 | 20.1116 | Right high | 6.1116 | -27.8761 | 54.1239 |   | 4.5753 |
| 21 | 5 | 62 | -12 |   | 14.8862 | -3.0018 | -4.2327 | -17.8454 | 14.8862 | Left high | 0.8862 | -38.3268 | 43.6732 |   | 16.2046 |
| 22 | 5 | 62 | -6 |   | 10.5029 | 1.4905 | -8.8739 | -15.0016 | 10.5029 | Left high | -3.4971 | -47.0935 | 34.9065 |   | 13.0665 |
| 23 | 5 | 62 | 0 |   | 6 | 6 | -12.1703 | -12.1703 | 6 | Either high | -8 | -56.0992 | 25.9008 |   | 9.7387 |
| 24 | 5 | 62 | 6 |   | 1.4905 | 10.5029 | -15.0016 | -8.8739 | 10.5029 | Right high | -3.4971 | -47.0935 | 34.9065 |   | 6.3826 |
| 25 | 5 | 62 | 12 |   | -3.0018 | 14.8862 | -17.8454 | -4.2327 | 14.8862 | Right high | 0.8862 | -38.3268 | 43.6732 |   | 3.0367 |

… (more columns in the original file)

**Sheet: Antenna schedule**

| Antenna schedule: cable type and transmit setting for all 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order cable and set readers from columns A to J. Port numbers, lengths and connector counts are from cable schedule rev 2. Change a yellow cell and the cable type and setting follow. The setting is the first reader step that puts the target power, or just over it, into the antenna. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Target into each antenna (dBm) |   |   |   | 28.8712 |   | Antenna model |   | HA-9065C |   |   | Most loss on any run, if all in CL-400 (dB) |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Working |   |   |   |   |
| Lane | Reader | Port | Antenna position | Mount height (in) | Cable length (ft) | Connectors in run | Cable type | Transmit setting (dBm) | Cable order number | Check | Loss in CL-240 (dB) | Loss in CL-400 (dB) | Loss in cable chosen (dB) | Power into antenna (dBm) | EIRP (dBm) |
| Lane 1 | SHIP-1 | 1 | Right high | 50 | 11 | 2 | CL-240 | 30 | CL-240-RR-11 | OK | 1.036 | 0.629 | 1.036 | 28.964 | 34.964 |
| Lane 1 | SHIP-1 | 2 | Right low | 18 | 14 | 2 | CL-240 | 30.25 | CL-240-RR-14 | OK | 1.264 | 0.746 | 1.264 | 28.986 | 34.986 |
| Lane 1 | SHIP-1 | 3 | Left high | 50 | 19 | 2 | CL-240 | 30.75 | CL-240-RR-19 | OK | 1.644 | 0.941 | 1.644 | 29.106 | 35.106 |
| Lane 1 | SHIP-1 | 4 | Left low | 18 | 22 | 2 | CL-240 | 30.75 | CL-240-RR-22 | OK | 1.872 | 1.058 | 1.872 | 28.878 | 34.878 |
| Lane 2 | SHIP-2 | 1 | Right high | 50 | 12 | 2 | CL-240 | 30 | CL-240-RR-12 | OK | 1.112 | 0.668 | 1.112 | 28.888 | 34.888 |
| Lane 2 | SHIP-2 | 2 | Right low | 18 | 15 | 2 | CL-240 | 30.25 | CL-240-RR-15 | OK | 1.34 | 0.785 | 1.34 | 28.91 | 34.91 |
| Lane 2 | SHIP-2 | 3 | Left high | 50 | 20 | 2 | CL-240 | 30.75 | CL-240-RR-20 | OK | 1.72 | 0.98 | 1.72 | 29.03 | 35.03 |
| Lane 2 | SHIP-2 | 4 | Left low | 18 | 23 | 2 | CL-240 | 31 | CL-240-RR-23 | OK | 1.948 | 1.097 | 1.948 | 29.052 | 35.052 |
| Lane 3 | SHIP-3 | 1 | Right high | 50 | 18 | 2 | CL-240 | 30.5 | CL-240-RR-18 | OK | 1.568 | 0.902 | 1.568 | 28.932 | 34.932 |
| Lane 3 | SHIP-3 | 2 | Right low | 18 | 21 | 2 | CL-240 | 30.75 | CL-240-RR-21 | OK | 1.796 | 1.019 | 1.796 | 28.954 | 34.954 |
| Lane 3 | SHIP-3 | 3 | Left high | 50 | 26 | 2 | CL-240 | 31.25 | CL-240-RR-26 | OK | 2.176 | 1.214 | 2.176 | 29.074 | 35.074 |
| Lane 3 | SHIP-3 | 4 | Left low | 18 | 36 | 2 | CL-400 | 30.5 | CL-400-RR-36 | OK | 2.936 | 1.604 | 1.604 | 28.896 | 34.896 |
| Lane 4 | SHIP-4 | 1 | Right high | 50 | 37 | 2 | CL-400 | 30.75 | CL-400-RR-37 | OK | 3.012 | 1.643 | 1.643 | 29.107 | 35.107 |
| Lane 4 | SHIP-4 | 2 | Right low | 18 | 40 | 2 | CL-400 | 30.75 | CL-400-RR-40 | OK | 3.24 | 1.76 | 1.76 | 28.99 | 34.99 |
| Lane 4 | SHIP-4 | 3 | Left high | 50 | 45 | 2 | CL-400 | 31 | CL-400-RR-45 | OK | 3.62 | 1.955 | 1.955 | 29.045 | 35.045 |
| Lane 4 | SHIP-4 | 4 | Left low | 18 | 48 | 2 | CL-400 | 31 | CL-400-RR-48 | OK | 3.848 | 2.072 | 2.072 | 28.928 | 34.928 |
| Lane 5 | SHIP-5 | 1 | Right high | 50 | 12 | 2 | CL-240 | 30 | CL-240-RR-12 | OK | 1.112 | 0.668 | 1.112 | 28.888 | 34.888 |
| Lane 5 | SHIP-5 | 2 | Right low | 18 | 15 | 2 | CL-240 | 30.25 | CL-240-RR-15 | OK | 1.34 | 0.785 | 1.34 | 28.91 | 34.91 |
| Lane 5 | SHIP-5 | 3 | Left high | 50 | 20 | 4 | CL-240 | 31 | 2 pcs CL-240-RR, 20 ft in all | OK | 1.92 | 1.18 | 1.92 | 29.08 | 35.08 |
| Lane 5 | SHIP-5 | 4 | Left low | 18 | 24 | 2 | CL-240 | 31 | CL-240-RR-24 | OK | 2.024 | 1.136 | 2.024 | 28.976 | 34.976 |
| Lane 6 | SHIP-6 | 1 | Right high | 50 | 41 | 2 | CL-400 | 30.75 | CL-400-RR-41 | OK | 3.316 | 1.799 | 1.799 | 28.951 | 34.951 |
| Lane 6 | SHIP-6 | 2 | Right low | 18 | 44 | 2 | CL-400 | 31 | CL-400-RR-44 | OK | 3.544 | 1.916 | 1.916 | 29.084 | 35.084 |
| Lane 6 | SHIP-6 | 3 | Left high | 50 | 49 | 2 | CL-400 | 31 | CL-400-RR-49 | OK | 3.924 | 2.111 | 2.111 | 28.889 | 34.889 |
| Lane 6 | SHIP-6 | 4 | Left low | 18 | 52 | 2 | CL-400 | 31.25 | CL-400-RR-52 | OK | 4.152 | 2.228 | 2.228 | 29.022 | 35.022 |
| Orange cable cells are CL-400: the run would need more than the reader can give in CL-240. Left and right are as seen from inside the plant, facing the doors. Lane 5 left high is two pieces joined in the header junction box, so it needs both piece lengths and a jack-to-jack RP-TNC coupler before it … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Shield panels**

| Shield panels: which positions on RF-101 get one |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A panel goes in only where a tag on the next lane's cart, or in the rewash queue, would come within the agreed limit of waking up. The reading lane is taken as empty, so its own cart gives no cover. Both directions and both posts are checked, at the power each antenna really gets. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Between |   | Fit a panel? | Nearest to waking, no panel (dB short) | Nearest to waking, as built (dB short) | Spacing today (ft) | Spacing that needs no panel (ft) | Why |   |   |   |   |   |
| A | Lane 1 and the exterior wall |   | No | n/a | n/a | n/a | n/a | Nothing beyond the wall, so there is no tag to wake. |   |   |   |   |   |
| B | Lane 1 and Lane 2 |   | Yes | -5.3052 | 6.6948 | 12 | 33.3 | Tag would be awake, 5.3 dB over, without a panel. |   |   |   |   |   |
| C | Lane 2 and Lane 3 |   | Yes | -5.2512 | 6.7488 | 12 | 33.1 | Tag would be awake, 5.3 dB over, without a panel. |   |   |   |   |   |
| D | Lane 3 and Lane 4 |   | No | 5.7375 | 5.7375 | 46 | 33.3 | Distance alone keeps the tag asleep. Leave the floor open. |   |   |   |   |   |
| E | Lane 4 and Lane 5 |   | Yes | -5.2442 | 6.7558 | 12 | 33 | Tag would be awake, 5.2 dB over, without a panel. |   |   |   |   |   |
| F | Lane 5 and Lane 6 |   | Yes | -6.7044 | 5.2956 | 10 | 33.2 | Tag would be awake, 6.7 dB over, without a panel. |   |   |   |   |   |
| G | Lane 6 and the rewash queue |   | Yes | 0.7994 | 12.7994 | 24 | 31.7 | Tag would sleep, but only 0.8 dB short against 3.0 agreed. |   |   |   |   |   |
| Panels to fit |   |   | 5 | Spacing is as marked on RF-101: lane centerline to lane centerline, and for G lane centerline to the nearest cart side in the rewash queue. |   |   |   |   |   |   |   |   |   |
| Every path checked |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Reading lane | Antennas on | Beam toward the tag | Tag on cart in | Antenna to tag (in) | Highest EIRP on that post (dBm) | EIRP toward the tag (dBm) | Free-space loss (dB) | Power at tag, no panel (dBm) | Short of waking, no panel (dB) | Panel needed? | Short of waking, as built (dB) | Check |
| B | Lane 1 | Left post | Front | Lane 2 | 159 | 35.106 | 35.106 | 43.8008 | -8.6948 | -5.3052 | Yes | 6.6948 | OK |
| B | Lane 1 | Right post | Back | Lane 2 | 99 | 34.986 | 14.986 | 39.6856 | -24.6996 | 10.6996 | No | 22.6996 | OK |
| B | Lane 2 | Right post | Front | Lane 1 | 159 | 34.91 | 34.91 | 43.8008 | -8.8908 | -5.1092 | Yes | 6.8908 | OK |
| B | Lane 2 | Left post | Back | Lane 1 | 99 | 35.052 | 15.052 | 39.6856 | -24.6336 | 10.6336 | No | 22.6336 | OK |
| C | Lane 2 | Left post | Front | Lane 3 | 159 | 35.052 | 35.052 | 43.8008 | -8.7488 | -5.2512 | Yes | 6.7488 | OK |
| C | Lane 2 | Right post | Back | Lane 3 | 99 | 34.91 | 14.91 | 39.6856 | -24.7756 | 10.7756 | No | 22.7756 | OK |
| C | Lane 3 | Right post | Front | Lane 2 | 159 | 34.954 | 34.954 | 43.8008 | -8.8468 | -5.1532 | Yes | 6.8468 | OK |
| C | Lane 3 | Left post | Back | Lane 2 | 99 | 35.074 | 15.074 | 39.6856 | -24.6116 | 10.6116 | No | 22.6116 | OK |
| D | Lane 3 | Left post | Front | Lane 4 | 567 | 35.074 | 35.074 | 54.8445 | -19.7705 | 5.7705 | No | 5.7705 | OK |
| D | Lane 3 | Right post | Back | Lane 4 | 507 | 34.954 | 14.954 | 53.873 | -38.919 | 24.919 | No | 24.919 | OK |
| D | Lane 4 | Right post | Front | Lane 3 | 567 | 35.107 | 35.107 | 54.8445 | -19.7375 | 5.7375 | No | 5.7375 | OK |
| D | Lane 4 | Left post | Back | Lane 3 | 507 | 35.045 | 15.045 | 53.873 | -38.828 | 24.828 | No | 24.828 | OK |
| E | Lane 4 | Left post | Front | Lane 5 | 159 | 35.045 | 35.045 | 43.8008 | -8.7558 | -5.2442 | Yes | 6.7558 | OK |
| E | Lane 4 | Right post | Back | Lane 5 | 99 | 35.107 | 15.107 | 39.6856 | -24.5786 | 10.5786 | No | 22.5786 | OK |
| E | Lane 5 | Right post | Front | Lane 4 | 159 | 34.91 | 34.91 | 43.8008 | -8.8908 | -5.1092 | Yes | 6.8908 | OK |
| E | Lane 5 | Left post | Back | Lane 4 | 99 | 35.08 | 15.08 | 39.6856 | -24.6056 | 10.6056 | No | 22.6056 | OK |
| F | Lane 5 | Left post | Front | Lane 6 | 135 | 35.08 | 35.08 | 42.3796 | -7.2996 | -6.7004 | Yes | 5.2996 | OK |
| F | Lane 5 | Right post | Back | Lane 6 | 75 | 34.91 | 14.91 | 37.2741 | -22.3641 | 8.3641 | No | 20.3641 | OK |
| F | Lane 6 | Right post | Front | Lane 5 | 135 | 35.084 | 35.084 | 42.3796 | -7.2956 | -6.7044 | Yes | 5.2956 | OK |
| F | Lane 6 | Left post | Back | Lane 5 | 75 | 35.022 | 15.022 | 37.2741 | -22.2521 | 8.2521 | No | 20.2521 | OK |
| G | Lane 6 | Left post | Front | Rewash queue | 318 | 35.022 | 35.022 | 49.8214 | -14.7994 | 0.7994 | Yes | 12.7994 | OK |
| G | Lane 6 | Right post | Back | Rewash queue | 258 | 35.084 | 15.084 | 48.0053 | -32.9213 | 18.9213 | No | 30.9213 | OK |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells with blue figures are typed in and safe to change. Everything else in the workbook is a formula that follows them. Cable lengths are typed on the Antenna schedule sheet, test readings on the Cart test sheet. |   |   |   |   |   |   |   |
| Rules agreed 13 May | Value | Unit | Source |   |   |   |   |
| Margin at every check point, heavier load | 6 | dB | Meeting notes 13 May 2026 |   |   |   |   |
| Neighboring tag stays short of waking by | 3 | dB | Meeting notes 13 May 2026 |   |   |   |   |
| Tag, Lavatag LT-58 | Value | Unit | Source |   |   |   |   |
| Read sensitivity | -14 | dBm | LT-58 sheet. The AIR runs on Cart test agree with it |   |   |   |   |
| Backscatter below arriving power | 9 | dB | LT-58 sheet |   |   |   |   |
| Reader, Kestwick KR-420 | Value | Unit | Source |   |   |   |   |
| Read mode | 3 |   | Meeting notes: Mode 3 |   |   |   |   |
| Receive sensitivity, Mode 1 | -72 | dBm | KR-420 sheet |   |   |   |   |
| Receive sensitivity, Mode 2 | -76 | dBm | KR-420 sheet |   |   |   |   |
| Receive sensitivity, Mode 3 | -82 | dBm | KR-420 sheet |   |   |   |   |
| Receive sensitivity, Mode 4 | -88 | dBm | KR-420 sheet |   |   |   |   |
| Receive sensitivity, mode in use | -82 | dBm | Looked up |   |   |   |   |
| Lowest port setting | 10 | dBm | KR-420 sheet |   |   |   |   |
| Highest port setting | 31.5 | dBm | KR-420 sheet, PoE+. All six switch ports are PoE+ (cable schedule) |   |   |   |   |
| Setting step | 0.25 | dB | KR-420 sheet |   |   |   |   |
| FCC limit, power into the antenna | 30 | dBm | KR-420 sheet, professional installation |   |   |   |   |
| FCC limit, EIRP | 36 | dBm | KR-420 sheet, professional installation |   |   |   |   |
| Radio band | Value | Unit | Source |   |   |   |   |
| Frequency the model runs at | 915 | MHz | Band center, and where the antenna, cable and tag data are quoted. Readers hop 902.75 to 927.25 |   |   |   |   |
| Free-space loss at 1 inch | -0.2271 | dB | Add 20 log10(distance in inches) for any longer path |   |   |   |   |
| Portal and cart, RF-102 | Value | Unit | Source |   |   |   |   |
| Antenna face to antenna face | 60 | in | RF-102 |   |   |   |   |
| Cart width | 30 | in | RF-102 |   |   |   |   |
| Air gap, antenna face to cart side | 15 | in | Cart is held on the centerline by the floor rails |   |   |   |   |
| Low holes, to antenna center | 18 | 24 | 30 | in | RF-102 |   |   |
| High holes, to antenna center | 44 | 50 | 56 | in | RF-102 |   |   |
| Check point heights, shelf 1 to 5 | 11 | 26 | 38 | 50 | 62 | in | RF-102 |
| Check points across, left is minus | -12 | -6 | 0 | 6 | 12 | in | RF-102 |
| Loads | Net weight (lb) | Entry loss, fitted (dB) | Loss per inch, fitted (dB) | Entry loss, typed over | Loss per inch, typed over | Entry loss used (dB) | Loss per inch used (dB) |
| FLAT | 486 | 1.5075 | 0.3908 |   |   | 1.5075 | 0.3908 |
| TERRY | 642 | 2.1305 | 0.5836 |   |   | 2.1305 | 0.5836 |
| Heavier load, which sets the power | TERRY | Other load | FLAT |   |   |   |   |
| Entry loss, heavier load (dB) | 2.1305 | Other load | 1.5075 |   |   |   |   |
| Loss per inch, heavier load (dB) | 0.5836 | Other load | 0.3908 |   |   |   |   |
| To try a different load: type its readings into Cart test, or type its two loss figures in the typed-over columns here. Weight only decides which load sets the power. Entry loss is what the liner and the first layer take. Loss per inch is for each inch of packed linen on the path. |   |   |   |   |   |   |   |
| Antennas, Halden | HA-9065C | HA-6100C | Source |   |   |   |   |
| Order number | HA-9065C-US-RT | HA-6100C-US-RT | HAW-DS-114 |   |   |   |   |
| Gain to a linearly polarized tag (dBi) | 6 | 3 | HAW-DS-114. The sheet names this figure for FCC EIRP, so the 9.0 and 6.0 dBic figures are not used |   |   |   |   |
| Front-to-back ratio (dB) | 20 | 12 | HAW-DS-114 |   |   |   |   |
| Pattern at 0° off boresight (dB) | 0 | 0 | HAW-DS-114. Straight line between rows |   |   |   |   |
| Pattern at 10° off boresight (dB) | -0.3 | -0.1 | HAW-DS-114 |   |   |   |   |
| Pattern at 20° off boresight (dB) | -1.1 | -0.5 | HAW-DS-114 |   |   |   |   |
| Pattern at 30° off boresight (dB) | -2.5 | -1.1 | HAW-DS-114 |   |   |   |   |
| Pattern at 40° off boresight (dB) | -4.6 | -1.9 | HAW-DS-114 |   |   |   |   |
| Pattern at 50° off boresight (dB) | -7.3 | -3 | HAW-DS-114 |   |   |   |   |
| Pattern at 60° off boresight (dB) | -10.4 | -4.4 | HAW-DS-114 |   |   |   |   |
| Pattern at 70° off boresight (dB) | -13.8 | -6.1 | HAW-DS-114 |   |   |   |   |
| Pattern at 80° off boresight (dB) | -17 | -8.2 | HAW-DS-114 |   |   |   |   |
| Pattern at 90° off boresight (dB) | -20 | -10.5 | HAW-DS-114 |   |   |   |   |
| Cable, Coastline | CL-240 | CL-400 | Source |   |   |   |   |
| Loss at 915 MHz (dB per 100 ft) | 7.6 | 3.9 | Catalog page 41 |   |   |   |   |
| Loss per connector (dB) | 0.1 | 0.1 | Catalog page 41 |   |   |   |   |
| Shield panel, Barlow BP-12 | Value | Unit | Source |   |   |   |   |
| Loss through one panel, 902 to 928 MHz | 12 | dB | BP-12 sheet. Good where the direct path is at least 12 in from a panel edge, which holds at every hole |   |   |   |   |
| Spacing on RF-101, in feet | Feet | Panel position | What it measures |   |   |   |   |
| Lane 1 centerline to Lane 2 centerline | 12 | B | RF-101 |   |   |   |   |
| Lane 2 centerline to Lane 3 centerline | 12 | C | RF-101 |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Cart test**

| Cart test: what the linen takes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yuki Fuller's readings of 7 May 2026. Each turn-on setting, less the test cable and the free-space loss over that run's distance, leaves the loss of the linen alone. The line fitted through it feeds every path in the model. |   |   |   |   |   |   |   |   |   |   |   |
| Load | Entry loss (dB) | Loss per inch (dB) | Readings | Worst miss from the line (dB) |   |   |   |   |   |   |   |
| AIR | 0.036 | n/a | 6 | 0.4513 |   |   |   |   |   |   |   |
| FLAT | 1.5075 | 0.3908 | 18 | 0.6423 |   |   |   |   |   |   |   |
| TERRY | 2.1305 | 0.5836 | 18 | 0.6682 |   |   |   |   |   |   |   |
| AIR should come out near 0 dB: it checks the tag, antenna, cable and distance figures with no linen in the way. |   |   |   |   |   |   |   |   |   |   |   |
| Test cable loss, swept (dB) |   | 1.3 |   |   |   |   |   |   |   |   |   |
| Test antenna gain to tag (dBi) |   | 6 |   |   |   |   |   |   |   |   |   |
| Test frequency (MHz) |   | 915.25 |   |   |   |   |   |   |   |   |   |
| To add a load, type its readings in the empty rows under run 42, then type its name over FLAT or TERRY on Inputs. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Time | Load | Tag depth (in) | Antenna to tag (in) | Tag | Turn-on at reader (dBm) | Free-space loss (dB) | Power at tag, no linen (dBm) | Linen loss (dB) | Fitted line (dB) | Note |
| 1 | 13:10 | AIR |   | 36 | T1 | 11.75 | 30.9013 | -14.4513 | -0.4513 |   | Tag at 36 in from antenna |
| 2 | 13:13 | AIR |   | 36 | T2 | 12.5 | 30.9013 | -13.7013 | 0.2987 |   | Tag at 36 in from antenna |
| 3 | 13:15 | AIR |   | 36 | T3 | 12.5 | 30.9013 | -13.7013 | 0.2987 |   | Tag at 36 in from antenna |
| 4 | 13:18 | AIR |   | 51 | T1 | 15 | 33.9267 | -14.2267 | -0.2267 |   | Tag at 51 in from antenna |
| 5 | 13:21 | AIR |   | 51 | T2 | 15.25 | 33.9267 | -13.9767 | 0.0233 |   | Tag at 51 in from antenna |
| 6 | 13:24 | AIR |   | 51 | T3 | 15.5 | 33.9267 | -13.7267 | 0.2733 |   | Tag at 51 in from antenna |
| 7 | 13:33 | FLAT | 0 | 36 | T1 | 13.75 | 30.9013 | -12.4513 | 1.5487 | 1.5075 |   |
| 8 | 13:36 | FLAT | 0 | 36 | T2 | 14 | 30.9013 | -12.2013 | 1.7987 | 1.5075 |   |
| 9 | 13:39 | FLAT | 0 | 36 | T3 | 14 | 30.9013 | -12.2013 | 1.7987 | 1.5075 |   |
| 10 | 13:42 | FLAT | 3 | 39 | T1 | 15.25 | 31.5965 | -11.6465 | 2.3535 | 2.6797 |   |
| 11 | 13:45 | FLAT | 3 | 39 | T2 | 15.75 | 31.5965 | -11.1465 | 2.8535 | 2.6797 |   |
| 12 | 13:47 | FLAT | 3 | 39 | T3 | 15.25 | 31.5965 | -11.6465 | 2.3535 | 2.6797 |   |
| 13 | 13:50 | FLAT | 6 | 42 | T1 | 16.75 | 32.2402 | -10.7902 | 3.2098 | 3.852 |   |
| 14 | 13:52 | FLAT | 6 | 42 | T2 | 17.25 | 32.2402 | -10.2902 | 3.7098 | 3.852 | Liner had come unzipped. Zipped and ran again, this is the rerun |
| 15 | 13:55 | FLAT | 6 | 42 | T3 | 17.5 | 32.2402 | -10.0402 | 3.9598 | 3.852 |   |
| 16 | 13:57 | FLAT | 9 | 45 | T1 | 19.25 | 32.8395 | -8.8895 | 5.1105 | 5.0243 |   |
| 17 | 14:00 | FLAT | 9 | 45 | T2 | 19.5 | 32.8395 | -8.6395 | 5.3605 | 5.0243 |   |
| 18 | 14:02 | FLAT | 9 | 45 | T3 | 19 | 32.8395 | -9.1395 | 4.8605 | 5.0243 |   |
| 19 | 14:04 | FLAT | 12 | 48 | T1 | 20.5 | 33.4001 | -8.2001 | 5.7999 | 6.1966 |   |
| 20 | 14:07 | FLAT | 12 | 48 | T2 | 21 | 33.4001 | -7.7001 | 6.2999 | 6.1966 |   |
| 21 | 14:10 | FLAT | 12 | 48 | T3 | 21.5 | 33.4001 | -7.2001 | 6.7999 | 6.1966 |   |
| 22 | 14:13 | FLAT | 15 | 51 | T1 | 22.25 | 33.9267 | -6.9767 | 7.0233 | 7.3689 |   |
| 23 | 14:15 | FLAT | 15 | 51 | T2 | 22.75 | 33.9267 | -6.4767 | 7.5233 | 7.3689 |   |
| 24 | 14:18 | FLAT | 15 | 51 | T3 | 22.75 | 33.9267 | -6.4767 | 7.5233 | 7.3689 |   |
| 25 | 14:28 | TERRY | 0 | 36 | T1 | 14.5 | 30.9013 | -11.7013 | 2.2987 | 2.1305 |   |
| 26 | 14:30 | TERRY | 0 | 36 | T2 | 15 | 30.9013 | -11.2013 | 2.7987 | 2.1305 |   |
| 27 | 14:32 | TERRY | 0 | 36 | T3 | 14.25 | 30.9013 | -11.9513 | 2.0487 | 2.1305 |   |
| 28 | 14:34 | TERRY | 3 | 39 | T1 | 16.25 | 31.5965 | -10.6465 | 3.3535 | 3.8813 |   |
| 29 | 14:36 | TERRY | 3 | 39 | T2 | 16.5 | 31.5965 | -10.3965 | 3.6035 | 3.8813 |   |
| 30 | 14:39 | TERRY | 3 | 39 | T3 | 16.5 | 31.5965 | -10.3965 | 3.6035 | 3.8813 |   |
| 31 | 14:42 | TERRY | 6 | 42 | T1 | 19 | 32.2402 | -8.5402 | 5.4598 | 5.6322 |   |
| 32 | 14:45 | TERRY | 6 | 42 | T2 | 19 | 32.2402 | -8.5402 | 5.4598 | 5.6322 |   |
| 33 | 14:48 | TERRY | 6 | 42 | T3 | 19.5 | 32.2402 | -8.0402 | 5.9598 | 5.6322 |   |
| 34 | 14:51 | TERRY | 9 | 45 | T1 | 21.5 | 32.8395 | -6.6395 | 7.3605 | 7.383 |   |
| 35 | 14:54 | TERRY | 9 | 45 | T2 | 21.75 | 32.8395 | -6.3895 | 7.6105 | 7.383 |   |
| 36 | 14:57 | TERRY | 9 | 45 | T3 | 21.5 | 32.8395 | -6.6395 | 7.3605 | 7.383 |   |
| 37 | 15:00 | TERRY | 12 | 48 | T1 | 23.5 | 33.4001 | -5.2001 | 8.7999 | 9.1339 | Towel stack had slumped, repacked first |
| 38 | 15:03 | TERRY | 12 | 48 | T2 | 24.5 | 33.4001 | -4.2001 | 9.7999 | 9.1339 |   |
| 39 | 15:06 | TERRY | 12 | 48 | T3 | 23.75 | 33.4001 | -4.9501 | 9.0499 | 9.1339 |   |
| 40 | 15:08 | TERRY | 15 | 51 | T1 | 26 | 33.9267 | -3.2267 | 10.7733 | 10.8848 |   |
| 41 | 15:10 | TERRY | 15 | 51 | T2 | 26 | 33.9267 | -3.2267 | 10.7733 | 10.8848 |   |
| 42 | 15:12 | TERRY | 15 | 51 | T3 | 26.25 | 33.9267 | -2.9767 | 11.0233 | 10.8848 |   |

(1 chart on this sheet)

**Sheet: Paths**

| Paths: every antenna position to every check point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. 6 heights x 2 posts x 25 check points. Link = antenna gain + pattern - free-space loss - linen loss. Add the power into the antenna to a link figure to get the power arriving at the tag. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Antenna height (in) | Post | Check point | Across (in) | Height (in) | Straight across, antenna to tag (in) | Up or down (in) | Path (in) | Angle off boresight (°) | Free-space loss (dB) | Linen straight in (in) | Linen on the path (in) | Linen loss, heavier load (dB) | Linen loss, other load (dB) | Pattern HA-9065C (dB) |
| 18\|L\|1 | 18 | L | 1 | -12 | 11 | 18 | 7 | 19.3132 | 21.2505 | 25.49 | 3 | 3.2189 | 4.0091 | 2.7653 | -1.2751 |
| 18\|L\|2 | 18 | L | 2 | -6 | 11 | 24 | 7 | 25 | 16.2602 | 27.7317 | 9 | 9.375 | 7.6019 | 5.1708 | -0.8008 |
| 18\|L\|3 | 18 | L | 3 | 0 | 11 | 30 | 7 | 30.8058 | 13.134 | 29.5455 | 15 | 15.4029 | 11.1199 | 7.5263 | -0.5507 |
| 18\|L\|4 | 18 | L | 4 | 6 | 11 | 36 | 7 | 36.6742 | 11.0035 | 31.0601 | 21 | 21.3933 | 14.616 | 9.8671 | -0.3803 |
| 18\|L\|5 | 18 | L | 5 | 12 | 11 | 42 | 7 | 42.5793 | 9.4623 | 32.3569 | 27 | 27.3724 | 18.1055 | 12.2036 | -0.2839 |
| 18\|L\|6 | 18 | L | 6 | -12 | 26 | 18 | 8 | 19.6977 | 23.9625 | 25.6612 | 3 | 3.283 | 4.0465 | 2.7903 | -1.6547 |
| 18\|L\|7 | 18 | L | 7 | -6 | 26 | 24 | 8 | 25.2982 | 18.4349 | 27.8347 | 9 | 9.4868 | 7.6672 | 5.2145 | -0.9748 |
| 18\|L\|8 | 18 | L | 8 | 0 | 26 | 30 | 8 | 31.0483 | 14.9314 | 29.6136 | 15 | 15.5242 | 11.1907 | 7.5737 | -0.6945 |
| 18\|L\|9 | 18 | L | 9 | 6 | 26 | 36 | 8 | 36.8782 | 12.5288 | 31.1083 | 21 | 21.5123 | 14.6854 | 9.9136 | -0.5023 |
| 18\|L\|10 | 18 | L | 10 | 12 | 26 | 42 | 8 | 42.7551 | 10.7843 | 32.3926 | 27 | 27.4854 | 18.1715 | 12.2477 | -0.3627 |
| 18\|L\|11 | 18 | L | 11 | -12 | 38 | 18 | 20 | 26.9072 | 48.0128 | 28.3703 | 3 | 4.4845 | 4.7477 | 3.2598 | -6.7635 |
| 18\|L\|12 | 18 | L | 12 | -6 | 38 | 24 | 20 | 31.241 | 39.8056 | 29.6674 | 9 | 11.7154 | 8.9678 | 6.0854 | -4.5592 |
| 18\|L\|13 | 18 | L | 13 | 0 | 38 | 30 | 20 | 36.0555 | 33.6901 | 30.9123 | 15 | 18.0278 | 12.6518 | 8.552 | -3.2749 |
| 18\|L\|14 | 18 | L | 14 | 6 | 38 | 36 | 20 | 41.1825 | 29.0546 | 32.0671 | 21 | 24.0231 | 16.1508 | 10.8948 | -2.3676 |
| 18\|L\|15 | 18 | L | 15 | 12 | 38 | 42 | 20 | 46.5188 | 25.4633 | 33.1255 | 27 | 29.905 | 19.5836 | 13.1932 | -1.8649 |
| 18\|L\|16 | 18 | L | 16 | -12 | 50 | 18 | 32 | 36.7151 | 60.6422 | 31.0698 | 3 | 6.1192 | 5.7017 | 3.8986 | -10.6184 |
| 18\|L\|17 | 18 | L | 17 | -6 | 50 | 24 | 32 | 40 | 53.1301 | 31.8141 | 9 | 15 | 10.8848 | 7.3689 | -8.2703 |
| 18\|L\|18 | 18 | L | 18 | 0 | 50 | 30 | 32 | 43.8634 | 46.8476 | 32.6149 | 15 | 21.9317 | 14.9302 | 10.0775 | -6.4489 |
| 18\|L\|19 | 18 | L | 19 | 6 | 50 | 36 | 32 | 48.1664 | 41.6335 | 33.4278 | 21 | 28.0971 | 18.5285 | 12.4867 | -5.0411 |
| 18\|L\|20 | 18 | L | 20 | 12 | 50 | 42 | 32 | 52.8015 | 37.3039 | 34.2258 | 27 | 33.9438 | 21.9407 | 14.7714 | -4.0338 |
| 18\|L\|21 | 18 | L | 21 | -12 | 62 | 18 | 44 | 47.5395 | 67.751 | 33.314 | 3 | 7.9232 | 6.7546 | 4.6036 | -13.0353 |
| 18\|L\|22 | 18 | L | 22 | -6 | 62 | 24 | 44 | 50.1199 | 61.3895 | 33.7731 | 9 | 18.7949 | 13.0996 | 8.8518 | -10.8724 |
| 18\|L\|23 | 18 | L | 23 | 0 | 62 | 30 | 44 | 53.2541 | 55.7131 | 34.2999 | 15 | 26.6271 | 17.6705 | 11.9123 | -9.0711 |
| 18\|L\|24 | 18 | L | 24 | 6 | 62 | 36 | 44 | 56.8507 | 50.7106 | 34.8676 | 21 | 33.1629 | 21.485 | 14.4663 | -7.5203 |
| 18\|L\|25 | 18 | L | 25 | 12 | 62 | 42 | 44 | 60.8276 | 46.3322 | 35.4549 | 27 | 39.1035 | 24.952 | 16.7876 | -6.3097 |
| 18\|R\|1 | 18 | R | 1 | -12 | 11 | 42 | 7 | 42.5793 | 9.4623 | 32.3569 | 27 | 27.3724 | 18.1055 | 12.2036 | -0.2839 |
| 18\|R\|2 | 18 | R | 2 | -6 | 11 | 36 | 7 | 36.6742 | 11.0035 | 31.0601 | 21 | 21.3933 | 14.616 | 9.8671 | -0.3803 |
| 18\|R\|3 | 18 | R | 3 | 0 | 11 | 30 | 7 | 30.8058 | 13.134 | 29.5455 | 15 | 15.4029 | 11.1199 | 7.5263 | -0.5507 |
| 18\|R\|4 | 18 | R | 4 | 6 | 11 | 24 | 7 | 25 | 16.2602 | 27.7317 | 9 | 9.375 | 7.6019 | 5.1708 | -0.8008 |
| 18\|R\|5 | 18 | R | 5 | 12 | 11 | 18 | 7 | 19.3132 | 21.2505 | 25.49 | 3 | 3.2189 | 4.0091 | 2.7653 | -1.2751 |
| 18\|R\|6 | 18 | R | 6 | -12 | 26 | 42 | 8 | 42.7551 | 10.7843 | 32.3926 | 27 | 27.4854 | 18.1715 | 12.2477 | -0.3627 |
| 18\|R\|7 | 18 | R | 7 | -6 | 26 | 36 | 8 | 36.8782 | 12.5288 | 31.1083 | 21 | 21.5123 | 14.6854 | 9.9136 | -0.5023 |
| 18\|R\|8 | 18 | R | 8 | 0 | 26 | 30 | 8 | 31.0483 | 14.9314 | 29.6136 | 15 | 15.5242 | 11.1907 | 7.5737 | -0.6945 |
| 18\|R\|9 | 18 | R | 9 | 6 | 26 | 24 | 8 | 25.2982 | 18.4349 | 27.8347 | 9 | 9.4868 | 7.6672 | 5.2145 | -0.9748 |
| 18\|R\|10 | 18 | R | 10 | 12 | 26 | 18 | 8 | 19.6977 | 23.9625 | 25.6612 | 3 | 3.283 | 4.0465 | 2.7903 | -1.6547 |
| 18\|R\|11 | 18 | R | 11 | -12 | 38 | 42 | 20 | 46.5188 | 25.4633 | 33.1255 | 27 | 29.905 | 19.5836 | 13.1932 | -1.8649 |
| 18\|R\|12 | 18 | R | 12 | -6 | 38 | 36 | 20 | 41.1825 | 29.0546 | 32.0671 | 21 | 24.0231 | 16.1508 | 10.8948 | -2.3676 |
| 18\|R\|13 | 18 | R | 13 | 0 | 38 | 30 | 20 | 36.0555 | 33.6901 | 30.9123 | 15 | 18.0278 | 12.6518 | 8.552 | -3.2749 |
| 18\|R\|14 | 18 | R | 14 | 6 | 38 | 24 | 20 | 31.241 | 39.8056 | 29.6674 | 9 | 11.7154 | 8.9678 | 6.0854 | -4.5592 |
| 18\|R\|15 | 18 | R | 15 | 12 | 38 | 18 | 20 | 26.9072 | 48.0128 | 28.3703 | 3 | 4.4845 | 4.7477 | 3.2598 | -6.7635 |
| 18\|R\|16 | 18 | R | 16 | -12 | 50 | 42 | 32 | 52.8015 | 37.3039 | 34.2258 | 27 | 33.9438 | 21.9407 | 14.7714 | -4.0338 |
| 18\|R\|17 | 18 | R | 17 | -6 | 50 | 36 | 32 | 48.1664 | 41.6335 | 33.4278 | 21 | 28.0971 | 18.5285 | 12.4867 | -5.0411 |
| 18\|R\|18 | 18 | R | 18 | 0 | 50 | 30 | 32 | 43.8634 | 46.8476 | 32.6149 | 15 | 21.9317 | 14.9302 | 10.0775 | -6.4489 |
| 18\|R\|19 | 18 | R | 19 | 6 | 50 | 24 | 32 | 40 | 53.1301 | 31.8141 | 9 | 15 | 10.8848 | 7.3689 | -8.2703 |
| 18\|R\|20 | 18 | R | 20 | 12 | 50 | 18 | 32 | 36.7151 | 60.6422 | 31.0698 | 3 | 6.1192 | 5.7017 | 3.8986 | -10.6184 |
| 18\|R\|21 | 18 | R | 21 | -12 | 62 | 42 | 44 | 60.8276 | 46.3322 | 35.4549 | 27 | 39.1035 | 24.952 | 16.7876 | -6.3097 |
| 18\|R\|22 | 18 | R | 22 | -6 | 62 | 36 | 44 | 56.8507 | 50.7106 | 34.8676 | 21 | 33.1629 | 21.485 | 14.4663 | -7.5203 |
| 18\|R\|23 | 18 | R | 23 | 0 | 62 | 30 | 44 | 53.2541 | 55.7131 | 34.2999 | 15 | 26.6271 | 17.6705 | 11.9123 | -9.0711 |
| 18\|R\|24 | 18 | R | 24 | 6 | 62 | 24 | 44 | 50.1199 | 61.3895 | 33.7731 | 9 | 18.7949 | 13.0996 | 8.8518 | -10.8724 |
| 18\|R\|25 | 18 | R | 25 | 12 | 62 | 18 | 44 | 47.5395 | 67.751 | 33.314 | 3 | 7.9232 | 6.7546 | 4.6036 | -13.0353 |
| 24\|L\|1 | 24 | L | 1 | -12 | 11 | 18 | 13 | 22.2036 | 35.8377 | 26.7013 | 3 | 3.7006 | 4.2902 | 2.9535 | -3.7259 |
| 24\|L\|2 | 24 | L | 2 | -6 | 11 | 24 | 13 | 27.2947 | 28.4429 | 28.4944 | 9 | 10.2355 | 8.1041 | 5.5071 | -2.282 |
| 24\|L\|3 | 24 | L | 3 | 0 | 11 | 30 | 13 | 32.6956 | 23.4287 | 30.0627 | 15 | 16.3478 | 11.6714 | 7.8955 | -1.58 |
| 24\|L\|4 | 24 | L | 4 | 6 | 11 | 36 | 13 | 38.2753 | 19.8552 | 31.4313 | 21 | 22.3273 | 15.1611 | 10.2321 | -1.0884 |
| 24\|L\|5 | 24 | L | 5 | 12 | 11 | 42 | 13 | 43.9659 | 17.1985 | 32.6352 | 27 | 28.2638 | 18.6258 | 12.5519 | -0.8759 |
| 24\|L\|6 | 24 | L | 6 | -12 | 26 | 18 | 2 | 18.1108 | 6.3402 | 24.9316 | 3 | 3.0185 | 3.8921 | 2.687 | -0.1902 |
| 24\|L\|7 | 24 | L | 7 | -6 | 26 | 24 | 2 | 24.0832 | 4.7636 | 27.4072 | 9 | 9.0312 | 7.4012 | 5.0365 | -0.1429 |

… (243 more rows and more columns in the original file)

**Sheet: Notes**

| Notes: how it works and what it assumes |   |
|---|---|
| How to change something |   |
| 1 | Cable length or connector count: type it in the yellow cells on Antenna schedule. Cable type, setting, order number, combinations and panels all follow. |
| 2 | A different load: type its readings under run 42 on Cart test and its name over FLAT or TERRY on Inputs. Or type its entry loss and loss per inch in the typed-over columns on Inputs. |
| 3 | A different antenna or pair of holes: type its number, 1 to 18, in the yellow cell on Combinations. |
| 4 | If something no longer works, Summary says NOT MET, and Antenna schedule or Combinations says by how much. |
| How the model works |   |
| 1 | Power at a tag = power into the antenna + antenna gain toward it - free-space loss over the slant path - linen loss. Margin is that power less the tag read sensitivity of -14.0 dBm. |
| 2 | Linen loss = an entry loss + a loss per inch. Both are fitted to all 18 of Yuki's readings for that load, after taking out the test cable, the antenna gain and the free-space loss over each run's own distance. |
| 3 | A path that climbs or drops crosses more linen than one straight in. The model uses the slant length inside the cart, and the antenna pattern at that angle. |
| 4 | Transmit setting = target power + cable loss + connector loss, taken up to the next 0.25 dB step. Rounding to nearest would leave some antennas under the 6 dB. |
| 5 | A run is CL-240 unless that would need more than the reader's 31.50 dBm. |
| What it assumes |   |
| 1 | The model runs at 915 MHz. At the top channel, 927.25 MHz, the weakest check point has 5.9 dB and not 6.0. Typing 927.25 on Inputs buys that back: 14 settings go up one step, and the heights, cable types and panels stay the same. |
| 2 | For neighboring tags, the reading lane is empty, the portal posts and the glass partition stop nothing, and the tag is level with the antenna (RF-101 notes 1 and 2). |
| 3 | Only the next lane and the rewash queue are checked, as agreed. A cart two lanes over has two panels in the way wherever lanes are 12 ft or less apart. |
| 4 | Reflections off the floor, doors and other metal are left out. They can add or take away a few dB at one spot, which is part of what the 6 dB is for. |
| 5 | Yuki tested to 15 in of linen. The weakest paths cross a little over 16 in, so the line is carried about an inch past the test. |
| 6 | The coupler on the Lane 5 left high run is not on the Coastline page, so its own loss is not included. That setting has 0.21 dB to spare for it. |
| Worth knowing |   |
| 1 | Between the check points there are thinner spots. With TERRY, dead center at 34 in up has 4.2 dB. The tag still wakes, with less to spare. See the bottom of Read map. |
| 2 | The second-best portal, HA-9065C at 24 and 50 in, misses by very little: Lane 6 left low would need 31.54 dBm and the reader stops at 31.50. It also needs 0.44 dB more power than the one chosen. |
| 3 | Panel G is the closest call. If the rewash queue stood 31.7 ft from the Lane 6 centerline and not 24 ft, G could be left out. |
