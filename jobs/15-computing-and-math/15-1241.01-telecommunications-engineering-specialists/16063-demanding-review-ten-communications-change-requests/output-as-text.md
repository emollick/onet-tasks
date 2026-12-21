# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Change\_Board\_2026-06-18\_calculations.xlsx

[Open the file](output/Change_Board_2026-06-18_calculations.xlsx) · Excel workbook, 118 KB

**Sheet: Summary**

| Change requests 021 to 030: the numbers behind the recommendations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each figure is a live link to the sheet named beside it. Blue = typed in from the folder. Black = calculated. |   |   |   |   |   |   |   |
| Request | What was asked | Recommendation | Test that decides it | As asked | Recom-<br>mended | Limit | Sheet |
| 021 Dmitri | 256QAM on every hop, ACM off | Approve with changes | H1 margin at 256QAM / at 128QAM, dB (at least) | 29.2 | 33.2 | 31 | Fade margin |
| 021 |   |   | H3 margin at 256QAM / at 128QAM, dB (at least) | 26.8 | 30.8 | 28.5 | Fade margin |
| 022 Samuel | Fourth radio channel, pair A, base at 184 ft | Approve with changes | Mixing hits on site receivers, pair A / pair C | 1 | 0 | 0 | Intermod |
| 022 |   |   | Top of antenna, ft (at most) | 205.4 | 187.4 | 199 | Tower |
| 022 |   |   | BRG battery for 24 h with CH4, W available (at least) | 730.4 | 1284.8 | 855 | DC power |
| 023 Terry | High-power radios on H5 | Reject | H5 radiated power at 64QAM, dBm (at most) | 65.3 | 59.3 | 63.3 | Fade margin |
| 024 Patricia | 96 Mbps for 24 cameras | Approve with changes | Whole ring toward OPS, one hop down, Mbps (at most). As asked at 256QAM, recommended at 128QAM | 188.2 | 122.5 | 128 | Ring load |
| 025 Mei | Nine new SCADA stations | Approve with changes | Poll cycle with retries, seconds (at most) | 23.213 | 19.1095 | 20 | SCADA poll |
| 026 Steven | 100 Mbps reserved, all day | Approve with changes | Reserved on the ring, Mbps. Largest night takes 6.3 h of 7 at an 80 Mbps cap | 100 | 0 |   | Cameras and backup |
| 027 Kayla | Cancel PRI and all seven analog lines | Approve with changes | Life-safety lines disconnected | 5 | 0 | 0 | TCP phone lines |
| 028 Keisha | Remove BRG battery B, do not replace | Approve with changes | BRG runtime without CH4, hours (at least). Recommended = new B | 13.0295 | 29.6672 | 24 | DC power |
| 029 Keisha | Second power supply at HVR | Approve | HVR battery for 8 h, W needed against W available | 439 | 439 | 1099.2 | DC power |
| 030 Samuel | 3 ft dish on H1 at BRG | Reject | H1 margin at 128QAM, dB (at least). Recommended = keep 6 ft | 27.2 | 33.2 | 31 | Fade margin |
| 022 and 030 | Tower |   | Change in EPA x height (no more than 0). Both options pass, but Triad removal keeps the 6 ft dish | -776.376 | -1264.93 | 0 | Tower |
| Ring today |   |   |   |   |   |   |   |
|   |   |   | If H1 failed today, load on H5 against what H5 can be counted on for, Mbps | Load |   | Limit |   |
|   |   |   | H5 has been about 9.5 dB low since 17 March | 92.2 |   | 86.4 | Ring load |

**Sheet: Receive levels**

| Daily and monthly receive levels, 1 January to 9 June 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Daily medians in dBm from the NMS export, 64QAM transmit power. One column for each receiving end. |   |   |   |   |   |   |   |   |   |   |
| Monthly median |   |   |   |   |   |   |   |   |   |   |
| Month | H1 at BRG | H1 at OPS | H2 at TCP | H2 at BRG | H3 at HVR | H3 at TCP | H4 at CLX | H4 at HVR | H5 at OPS | H5 at CLX |
| January | -39.1 | -38.9 | -42.6 | -42.3 | -41 | -40.9 | -40.5 | -41 | -42 | -42.2 |
| February | -39.3 | -39 | -42.7 | -42.5 | -41.1 | -40.9 | -40.5 | -41.1 | -42.1 | -42.4 |
| March | -39.1 | -38.9 | -42.6 | -42.4 | -41 | -40.9 | -40.4 | -41 | -42.3 | -42.4 |
| April | -39.2 | -39 | -42.7 | -42.5 | -41.2 | -40.9 | -40.5 | -41.1 | -51.4 | -51.5 |
| May | -39.1 | -38.9 | -42.6 | -42.3 | -41.1 | -40.8 | -40.45 | -40.9 | -51.2 | -51.4 |
| June 1 to 9 | -39.2 | -39.1 | -42.7 | -42.6 | -41.1 | -40.9 | -40.6 | -41.1 | -51.4 | -51.6 |
| H5 stepped down about 9.5 dB on 17 March, both ends on the same day. March is a mix of good and bad days, so it is not used for H5. H4, on the east rail, did not move. |   |   |   |   |   |   |   |   |   |   |
| Access log: tank painters rigged the north handrail at Climax Road on 16 March and hung tarps on the northwest side (the H5 dish side) on 17 March. They left on 19 March. The level has not come back. |   |   |   |   |   |   |   |   |   |   |
| Daily median |   |   |   |   |   |   |   |   |   |   |
| Date | H1 at BRG | H1 at OPS | H2 at TCP | H2 at BRG | H3 at HVR | H3 at TCP | H4 at CLX | H4 at HVR | H5 at OPS | H5 at CLX |
| 2026-01-01 | -39.3 | -38.9 | -42.9 | -42.6 | -41.1 | -40.9 | -40.6 | -41 | -42.1 | -42.3 |
| 2026-01-02 | -39.2 | -38.8 | -42.5 | -42.4 | -40.9 | -41.3 | -40.5 | -41 | -42.1 | -42.2 |
| 2026-01-03 | -39.5 | -39.1 | -42.5 | -42.4 | -40.9 | -40.9 | -40.8 | -41.3 | -42 | -42.2 |
| 2026-01-04 | -38.9 | -38.8 | -42.8 | -42.5 | -41.3 | -40.8 | -40.4 | -40.7 | -42 | -42.2 |
| 2026-01-05 | -39.1 | -38.9 | -42.7 | -42.6 | -40.9 | -40.8 | -40.6 | -40.9 | -42 | -42.4 |
| 2026-01-06 | -39.5 | -38.9 | -42.7 | -42.4 | -40.8 | -40.9 | -40.4 | -40.9 | -42.1 | -42.1 |
| 2026-01-07 | -39.1 | -38.6 | -42.2 | -42.4 | -41 | -40.9 | -40.6 | -41.1 | -42 | -42.1 |
| 2026-01-08 | -39.2 | -38.9 | -42.9 | -42.1 | -40.8 | -41 | -40.3 | -40.7 | -42 | -42.4 |
| 2026-01-09 | -39.1 | -38.9 | -42.6 | -42.2 | -41.1 | -41.3 | -40.4 | -41 | -42 | -42.2 |
| 2026-01-10 | -39 | -39 | -42.9 | -42.2 | -40.9 | -41 | -40.6 | -40.7 | -42 | -42.5 |
| 2026-01-11 | -38.8 | -38.7 | -42.8 | -42.3 | -40.9 | -40.7 | -40.6 | -40.9 | -41.9 | -42.5 |
| 2026-01-12 | -39.3 | -38.9 | -42.7 | -42.7 | -40.8 | -40.5 | -40.3 | -40.9 | -42 | -42.2 |
| 2026-01-13 | -39.3 | -38.6 | -42.6 | -42.5 | -41.1 | -41.1 | -40.3 | -41.1 | -41.6 | -42.3 |
| 2026-01-14 | -39 | -39 | -42.5 | -42.3 | -41 | -41 | -40.5 | -41.1 | -42 | -42.1 |
| 2026-01-15 | -39 | -38.8 | -42.7 | -42.3 | -40.7 | -40.8 | -40.7 | -40.7 | -41.8 | -42.2 |
| 2026-01-16 | -39.2 | -38.9 | -42.5 | -42.3 | -40.9 | -41 | -40.6 | -41 | -42 | -42.3 |
| 2026-01-17 | -38.9 | -38.7 | -42.5 | -42.5 | -41.1 | -40.8 | -40.5 | -41.1 | -41.9 | -42 |
| 2026-01-18 | -39.1 | -38.7 | -42.2 | -42.3 | -41 | -40.9 | -40.3 | -40.9 | -42.1 | -42.3 |
| 2026-01-19 | -39.1 | -38.7 | -42.4 | -42.3 | -41 | -40.6 | -40.5 | -41 | -42 | -42.3 |
| 2026-01-20 | -39 | -38.8 | -42.4 | -42.3 | -41.2 | -40.5 | -40.5 | -40.9 | -42.1 | -42.3 |
| 2026-01-21 | -39.3 | -38.8 | -42.6 | -42.6 | -41.3 | -40.6 | -40.3 | -40.9 | -42.1 | -42.1 |
| 2026-01-22 | -39 | -38.7 | -42.5 | -42.3 | -41.2 | -40.8 | -40.6 | -41.1 | -41.9 | -42.2 |
| 2026-01-23 | -39.3 | -38.8 | -42.6 | -42.3 | -41.2 | -40.8 | -40.5 | -40.8 | -42.2 | -42.2 |
| 2026-01-24 | -39.1 | -38.9 | -42.5 | -42.2 | -41.3 | -41 | -40.3 | -41 | -42.6 | -42.4 |
| 2026-01-25 | -39.3 | -38.7 | -42.3 | -42.2 | -40.9 | -40.7 | -40.4 | -41.1 | -42 | -42.2 |
| 2026-01-26 | -39 | -39.1 | -42.5 | -42.7 | -41 | -40.9 | -40.3 | -41.3 | -42.3 | -42.2 |
| 2026-01-27 | -38.9 | -38.8 | -42.7 | -42.3 | -41.2 | -40.9 | -40.7 | -40.9 | -42 | -42.3 |
| 2026-01-28 | -39.3 | -39.1 | -42.7 | -42.3 | -41.1 | -40.6 | -40.4 | -40.9 | -41.7 | -42.3 |
| 2026-01-29 | -39.1 | -38.9 | -42.7 | -42.3 | -41.1 | -41 | -40.6 | -41 | -41.9 | -42.1 |
| 2026-01-30 | -39.2 | -39.2 | -42.2 | -42.6 | -41.2 | -40.7 | -40.7 | -41.2 | -42 | -42.6 |
| 2026-01-31 | -39.3 | -39.1 | -42.5 | -42.7 | -40.9 | -40.7 | -40.4 | -40.7 | -42.1 | -42.1 |
| 2026-02-01 | -39.1 | -38.9 | -42.6 | -42.4 | -40.9 | -40.8 | -40.6 | -41.2 | -42 | -42 |
| 2026-02-02 | -39 | -39 | -42.8 | -42.6 | -41.2 | -41.1 | -40.5 | -41.2 | -41.7 | -42.5 |
| 2026-02-03 | -39 | -39 | -42.6 | -42.3 | -41.2 | -40.8 | -40.6 | -41.1 | -42 | -42.2 |
| 2026-02-04 | -39 | -38.8 | -42.9 | -42.4 | -41.4 | -41.1 | -40.7 | -41.1 | -42 | -42.4 |
| 2026-02-05 | -39 | -39.1 | -42.6 | -42.6 | -40.9 | -40.7 | -40.5 | -41.1 | -41.9 | -42.4 |
| 2026-02-06 | -39.5 | -39 | -43 | -42.4 | -41 | -41 | -40.5 | -41.1 | -42 | -42.3 |
| 2026-02-07 | -39.4 | -39.2 | -42.7 | -42.7 | -41 | -40.9 | -40.5 | -41.1 | -42.3 | -42.5 |
| 2026-02-08 | -39.2 | -39.4 | -42.6 | -42.5 | -41.1 | -41 | -40.6 | -41.2 | -42.2 | -42.4 |
| 2026-02-09 | -39.2 | -38.9 | -42.5 | -42.5 | -41.2 | -40.8 | -40.5 | -41.2 | -42.1 | -42.5 |
| 2026-02-10 | -39.4 | -39 | -42.5 | -42.3 | -41.2 | -40.8 | -40.5 | -41.1 | -42.1 | -42.4 |
| 2026-02-11 | -39.1 | -39 | -42.8 | -42.3 | -41.1 | -41.2 | -40.4 | -40.9 | -42 | -42.5 |
| 2026-02-12 | -39.3 | -39.1 | -42.6 | -42.6 | -41 | -41.2 | -40.6 | -40.9 | -42.2 | -42.4 |
| 2026-02-13 | -39.3 | -39.1 | -42.5 | -42.6 | -41.3 | -40.7 | -40.3 | -41.2 | -42.5 | -42.5 |
| 2026-02-14 | -39.3 | -39.1 | -42.8 | -42.7 | -41.1 | -40.9 | -40.4 | -41.1 | -42.1 | -42.2 |
| 2026-02-15 | -39.1 | -38.9 | -42.7 | -42.6 | -41.1 | -41.1 | -40.5 | -40.9 | -42 | -42.5 |

… (112 more rows in the original file)

(1 chart on this sheet)

**Sheet: Fade margin**

| Fade margin by hop and modulation (021, 023, 030) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TS-014 sections 4.3, 5.1, 5.2. Margin = receive level, less the transmit back-off at the higher step, less the receiver threshold. |   |   |   |   |   |   |   |   |   |   |   |
| Radio table, from Ring\_path\_data.xlsx |   |   |   |   |   |   |   |   |   |   |   |
| Modulation | Throughput Mbps | 6 GHz Tx dBm | 6 GHz threshold dBm | 11 GHz Tx dBm | 11 GHz threshold dBm | 80% of throughput |   |   |   |   |   |
| QPSK | 40 | 31 | -90 | 26 | -89.5 | 32 |   |   |   |   |   |
| 16QAM | 84 | 29 | -83.5 | 24 | -83 | 67.2 |   |   |   |   |   |
| 32QAM | 108 | 28 | -80 | 23 | -79.5 | 86.4 |   |   |   |   |   |
| 64QAM | 135 | 27 | -76.5 | 22 | -76 | 108 |   |   |   |   |   |
| 128QAM | 160 | 26 | -73.5 | 21 | -73 | 128 |   |   |   |   |   |
| 256QAM | 183 | 25 | -70.5 | 20 | -70 | 146.4 |   |   |   |   |   |
| A. Using the path calculation |   |   |   |   |   |   |   |   |   |   |   |
| Hop | Level at 64QAM dBm | Minimum margin dB | Margin 32QAM | Margin 64QAM | Margin 128QAM | Margin 256QAM | 32QAM | 64QAM | 128QAM | 256QAM | Highest step that meets the minimum |
| H1 OPS-BRG | -39.1 | 31 | 41.9 | 37.4 | 33.4 | 29.4 | OK | OK | OK | Fails | 128QAM |
| H2 BRG-TCP | -42.5 | 25 | 38 | 33.5 | 29.5 | 25.5 | OK | OK | OK | OK | 256QAM |
| H3 TCP-HVR | -40.5 | 28.5 | 40 | 35.5 | 31.5 | 27.5 | OK | OK | OK | Fails | 128QAM |
| H4 HVR-CLX | -40.7 | 26.5 | 39.8 | 35.3 | 31.3 | 27.3 | OK | OK | OK | OK | 256QAM |
| H5 CLX-OPS | -41.9 | 26 | 38.6 | 34.1 | 30.1 | 26.1 | OK | OK | OK | OK | 256QAM |
| B. Using measured monthly medians (this is the test TS-014 5.1 asks for) |   |   |   |   |   |   |   |   |   |   |   |
| Hop | Level at 64QAM dBm | Minimum margin dB | Margin 32QAM | Margin 64QAM | Margin 128QAM | Margin 256QAM | 32QAM | 64QAM | 128QAM | 256QAM | Highest step that meets the minimum |
| H1 | -39.3 | 31 | 41.7 | 37.2 | 33.2 | 29.2 | OK | OK | OK | Fails | 128QAM |
| H2 | -42.7 | 25 | 37.8 | 33.3 | 29.3 | 25.3 | OK | OK | OK | OK | 256QAM |
| H3 | -41.2 | 28.5 | 39.3 | 34.8 | 30.8 | 26.8 | OK | OK | OK | Fails | 128QAM |
| H4 | -41.1 | 26.5 | 39.4 | 34.9 | 30.9 | 26.9 | OK | OK | OK | OK | 256QAM |
| H5 today (Apr to Jun) | -51.6 | 26 | 28.9 | 24.4 | 20.4 | 16.4 | OK | Fails | Fails | Fails | 32QAM |
| H5 as it was (Jan, Feb) | -42.4 | 26 | 38.1 | 33.6 | 29.6 | 25.6 | OK | OK | OK | Fails | 128QAM |
| H1 with 3 ft dish at BRG (030) | -45.3 | 31 | 35.7 | 31.2 | 27.2 | 23.2 | OK | OK | Fails | Fails | 64QAM |
| Level used is the lower of the two ends in the worst month. H1 to H4: January to June. |   |   |   |   |   |   |   |   |   |   |   |
| 021: the request dropped the threshold by 6 dB but left out the 2 dB lower transmit power at 256QAM. The true change is 8 dB. H1, H3 and H5 fail at 256QAM on measured levels. All five meet the minimum at 128QAM once H5 is repaired. |   |   |   |   |   |   |   |   |   |   |   |
| 030: the 3 ft dish would pass at 64QAM but not at 128QAM. H1 carries the whole ring when H5 is down, so the ring would be stuck at 108 Mbps. |   |   |   |   |   |   |   |   |   |   |   |
| Reading levels later: if the link sits at 256QAM its transmit power is 2 dB lower than at 64QAM. Add back the difference before comparing with this table. |   |   |   |   |   |   |   |   |   |   |   |
| C. Licensed power on H5 (023) |   |   |   |   |   |   |   |   |   |   |   |
| Modulation | Standard Tx dBm | Line loss dB | Antenna dBi | Standard EIRP dBm | High-power EIRP dBm | License max dBm | Standard | High power |   |   |   |
| QPSK | 26 | 0.5 | 37.8 | 63.3 | 69.3 | 63.3 | OK | Fails |   |   |   |
| 16QAM | 24 | 0.5 | 37.8 | 61.3 | 67.3 | 63.3 | OK | Fails |   |   |   |
| 32QAM | 23 | 0.5 | 37.8 | 60.3 | 66.3 | 63.3 | OK | Fails |   |   |   |
| 64QAM | 22 | 0.5 | 37.8 | 59.3 | 65.3 | 63.3 | OK | Fails |   |   |   |
| 128QAM | 21 | 0.5 | 37.8 | 58.3 | 64.3 | 63.3 | OK | Fails |   |   |   |
| 256QAM | 20 | 0.5 | 37.8 | 57.3 | 63.3 | 63.3 | OK | OK |   |   |   |
| The high-power unit is over the licensed EIRP at every step the link uses in a fade, by 2 dB at 64QAM and 6 dB at QPSK. |   |   |   |   |   |   |   |   |   |   |   |
| Pointing check: for a 2.1 degree beam, loss is about 12 x (error / 2.1)^2 dB. A 9.5 dB loss is an error near 1.9 degrees, a small knock to the mount. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ring load**

| Ring load with any one hop down (021, 022, 024, 026, 027) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| TS-014 4.1 and 4.2: every remaining hop must carry the committed traffic (CIR) sent over it, at no more than 80% of throughput. |   |   |   |   |   |   |   |   |   |   |
| A. Circuits on the ring, Mbps |   |   |   |   |   |   |   |   |   |   |
| Circuit | Service | Site | Class | CIR to OPS | CIR from OPS | Keep? 1 = yes | Kept to OPS | Kept from OPS |   | Note |
| RF-1003 | LMR repeater audio/data CH1-CH3 (RoIP) to dispatch | BRG | C | 0.3 | 0.3 | 1 | 0.3 | 0.3 |   |   |
| RF-1004 | MAS SCADA master radio backhaul | BRG | B | 0.2 | 0.2 | 1 | 0.2 | 0.2 |   |   |
| RF-1007 | BRG booster station SCADA LAN | BRG | B | 1 | 1 | 1 | 1 | 1 |   |   |
| RF-1011 | Site gate, door and intrusion panel | BRG | C | 0.5 | 0.1 | 1 | 0.5 | 0.1 |   |   |
| RF-1012 | Tower site camera (1, existing) | BRG | C | 4 | 0.5 | 1 | 4 | 0.5 |   |   |
| RF-1018 | NMS / element management | BRG | B | 0.6 | 0.5 | 1 | 0.6 | 0.5 |   |   |
| RF-1019 | County GIS weather and lightning sensor | BRG | D | 1 | 0.5 | 1 | 1 | 0.5 |   |   |
| RF-1022 | Booster station office LAN | BRG | D | 4 | 5 | 1 | 4 | 5 |   |   |
| RF-1101 | Plant PLC / historian replication | TCP | B | 9 | 4 | 1 | 9 | 4 |   |   |
| RF-1102 | Raw water intake SCADA LAN | TCP | B | 1.5 | 1 | 1 | 1.5 | 1 |   |   |
| RF-1104 | HMI server mirror | TCP | B | 5 | 5 | 1 | 5 | 5 |   |   |
| RF-1109 | Plant phones, internal calls to OPS | TCP | C | 1.8 | 1.8 | 1 | 1.8 | 1.8 |   |   |
| RF-1112 | Plant cameras, existing (perimeter gate) | TCP | C | 6 | 0.5 | 1 | 6 | 0.5 |   |   |
| RF-1115 | Chlorine room gas detection, network copy | TCP | A | 0.2 | 0.1 | 1 | 0.2 | 0.1 |   |   |
| RF-1118 | Plant corporate data | TCP | D | 15 | 16 | 1 | 15 | 16 |   |   |
| RF-1121 | Lab LIMS | TCP | D | 3 | 2 | 1 | 3 | 2 |   |   |
| RF-1124 | Work order tablets / plant Wi-Fi | TCP | D | 3 | 2.5 | 1 | 3 | 2.5 |   |   |
| RF-1126 | NMS / element management | TCP | B | 0.6 | 0.5 | 1 | 0.6 | 0.5 |   |   |
| RF-1130 | Door access controllers | TCP | C | 0.8 | 0.4 | 1 | 0.8 | 0.4 |   |   |
| RF-1201 | Headworks and blower PLC / historian | HVR | B | 7 | 3.5 | 1 | 7 | 3.5 |   |   |
| RF-1203 | Headworks SCADA LAN | HVR | B | 1 | 1 | 1 | 1 | 1 |   |   |
| RF-1206 | Phones, internal calls to OPS | HVR | C | 0.9 | 0.9 | 1 | 0.9 | 0.9 |   |   |
| RF-1208 | Contract lab video microscope link | HVR | D | 8 | 1 | 0 | 0 | 0 |   | Disconnected 14 Nov 2025 but still reserved. Pull it. |
| RF-1210 | Corporate data | HVR | D | 9 | 6 | 1 | 9 | 6 |   |   |
| RF-1213 | Influent camera (1, existing) | HVR | C | 4 | 0.5 | 1 | 4 | 0.5 |   |   |
| RF-1215 | Work order tablets / Wi-Fi | HVR | D | 1.5 | 2.3 | 1 | 1.5 | 2.3 |   |   |
| RF-1217 | NMS / element management | HVR | B | 0.6 | 0.5 | 1 | 0.6 | 0.5 |   |   |
| RF-1219 | Door access controllers | HVR | C | 0.4 | 0.5 | 1 | 0.4 | 0.5 |   |   |
| RF-1301 | Tank level, altitude valve and mixer SCADA LAN | CLX | B | 1 | 1 | 1 | 1 | 1 |   |   |
| RF-1304 | Pressure zone 4 PLC / historian | CLX | B | 2 | 1 | 1 | 2 | 1 |   |   |
| RF-1306 | Tank site camera (1, existing) | CLX | C | 4 | 0.5 | 1 | 4 | 0.5 |   |   |
| RF-1309 | NMS / element management | CLX | B | 0.6 | 0.5 | 1 | 0.6 | 0.5 |   |   |
| RF-1311 | South crew room data and phones | CLX | D | 2.2 | 3.1 | 1 | 2.2 | 3.1 |   |   |
| RF-1313 | Gate and hatch intrusion | CLX | A | 0.5 | 0.3 | 1 | 0.5 | 0.3 |   |   |
| B. Additions, Mbps |   |   |   |   |   |   |   |   |   |   |
| Request | Addition | Site | Class | As asked to OPS | As asked from OPS | Recommended to OPS | Recommended from OPS |   |   | Note |
| 022 | CH4 audio and data | BRG | C | 0.1 | 0.1 | 0.1 | 0.1 |   |   | 0.1 each way, per request |
| 027 | TCP outside calls on the OPS trunk | TCP | C | 2.2 | 2.2 | 2.2 | 2.2 |   |   | 23 calls, per request |
| 024 | TCP cameras, 16 | TCP | C | 64 | 0 | 8 | 0 |   |   | Recommended: second stream, 0.5 Mbps each |
| 024 | HVR cameras, 8 | HVR | C | 32 | 0 | 4 | 0 |   |   | Recommended: second stream, 0.5 Mbps each |
| 026 | Backup copy | TCP | D / E | 0 | 100 | 0 | 0 |   |   | Recommended: Class E, so no CIR |
| 024 | Any four cameras at full resolution | TCP/HVR | C | 0 | 0 | 16 | 0 |   |   | Counted on any hop that carries TCP or HVR traffic, on top of the 24 second streams |
| C. Totals by site, Mbps |   |   |   |   |   |   |   |   |   |   |
| Site |   | Today to OPS (with RF-1208) | Today from OPS | Cleaned up to OPS | Cleaned up from OPS | As asked to OPS | As asked from OPS | Recommended to OPS | Recommended from OPS |   |
| BRG |   | 11.6 | 8.1 | 11.6 | 8.1 | 11.7 | 8.2 | 11.7 | 8.2 |   |
| TCP |   | 45.9 | 33.8 | 45.9 | 33.8 | 112.1 | 136 | 56.1 | 36 |   |
| HVR |   | 32.4 | 16.2 | 24.4 | 15.2 | 64.4 | 16.2 | 28.4 | 15.2 |   |
| CLX |   | 10.3 | 6.4 | 10.3 | 6.4 | 10.3 | 6.4 | 10.3 | 6.4 |   |
| All sites | Recommended includes the four full-resolution views | 100.2 | 64.5 | 92.2 | 63.5 | 198.5 | 166.8 | 122.5 | 65.8 |   |
| D. Today, traffic toward OPS. H5 only meets the standard at 32QAM |   |   |   |   |   |   |   |   |   |   |
| Hop down | Traffic path |   |   | On H1 | On H2 | On H3 | On H4 | On H5 | Busiest hop | Against 80% at 32QAM (H5) |
| H1 | All via H5 |   |   | down | 11.6 | 57.5 | 81.9 | 92.2 | 92.2 | Fails, 86.4 allowed |
| H2 | BRG via H1, rest via H5 |   |   | 11.6 | down | 45.9 | 70.3 | 80.6 | 80.6 | OK, 86.4 allowed |
| H3 | BRG, TCP via H1; HVR, CLX via H5 (normal running) |   |   | 57.5 | 45.9 | down | 24.4 | 34.7 | 57.5 | OK, 86.4 allowed |
| H4 | CLX via H5, rest via H1 |   |   | 81.9 | 70.3 | 24.4 | down | 10.3 | 81.9 | OK, 86.4 allowed |
| H5 | All via H1 |   |   | 92.2 | 80.6 | 34.7 | 10.3 | down | 92.2 | OK, 108.0 allowed (H5 is the hop that is down) |

… (30 more rows in the original file)

**Sheet: Cameras and backup**

| Camera recording and nightly backup (024, 026) |   |   |   |
|---|---|---|---|
| Both can be met without a full-time reservation of the size requested. |   |   |   |
| A. Cameras |   |   |   |
| Item | TCP | HVR | Note |
| Cameras | 16 | 8 | Request 024 |
| Main stream, Mbps each | 4 | 4 | Request 024 |
| Days kept | 30 | 30 | Request 024 |
| Storage needed, TB | 20.736 | 10.368 | Decimal TB, constant bit rate |
| Recorder rating, cameras at 30 days | 40 | 40 | One 12-bay recorder at each plant |
| Fits? | OK | OK | The recorder keeps going if the ring is down |
| Committed to OPS: 24 wall pictures at 0.5, plus any 4 at 4.0, Mbps | 28 |   |   |
| As asked, Mbps | 96 |   |   |
| B. Backup |   |   |   |
| Item | Average night | Largest night | Note |
| Nightly change set, GB | 210 | 225 | Request 026 |
| Window, hours (22:00 to 05:00) | 7 | 7 |   |
| Rate needed to finish in the window, Mbps | 66.6667 | 71.4286 |   |
| Recommended cap, Mbps (Class E) | 80 | 80 |   |
| Hours at the cap | 5.8333 | 6.25 |   |
| Room left for Class E, OPS to TCP direction | At 64QAM | At 128QAM | Note |
| Normal running: H1 less BRG and TCP committed traffic | 90.8 | 115.8 | Uses full throughput because Class E is outside the 80% rule (4.2) |
| One hop down: one hop carries every site | 69.2 | 94.2 | At 128QAM the 80 Mbps cap still fits with a hop down |
| Restore direction, TCP to OPS, normal running |   | 76.2 | Worst case, all four full-resolution views at TCP |
| Hours to restore the largest night over the ring |   | 6.5617 | For a full restore, drive the disk array to OPS |

**Sheet: SCADA poll**

| SCADA radio poll cycle (025) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| TS-014 8.1 and 8.2: full cycle with retries no more than 20 seconds. Register reads are limited to 125 per transaction (Modbus function code 3). |   |   |   |   |   |   |   |   |
| Timing, milliseconds |   |   |   |   |   |   |   |   |
|   | Master key-up and sync | 45 |   |   |   |   |   |   |
|   | Request, 8 characters | 8.3333 |   |   |   |   |   |   |
|   | RTU processing | 150 |   |   |   |   |   |   |
|   | Remote key-up and sync | 45 |   |   |   |   |   |   |
|   | Reply overhead, 5 characters | 5.2083 |   |   |   |   |   |   |
|   | Remote unkey | 20 |   |   |   |   |   |   |
|   | Gap before next poll | 30 |   |   |   |   |   |   |
|   | Fixed time per transaction | 303.542 |   |   |   |   |   |   |
|   | Time per register (2 characters) | 2.0833 |   |   |   |   |   |   |
| RTU | Station | County | Registers | Transactions | Retry % | Seconds, no retries | Seconds with retries | Move to |
| RTU-01 | Lees Chapel Rd BPS | Guilford | 64 | 1 | 2 | 0.4369 | 0.4456 |   |
| RTU-02 | Hines Mill tank | Guilford | 40 | 1 | 1 | 0.3869 | 0.3907 |   |
| RTU-03 | Climax Road tank (CLX) | Guilford | 180 | 2 | 2 | 0.9821 | 1.0017 | CLX SCADA LAN, RF-1301 (3 spare ports) |
| RTU-04 | Osceola PRV vault | Guilford | 16 | 1 | 3 | 0.3369 | 0.347 |   |
| RTU-05 | Reedy Fork LS 2 | Guilford | 48 | 1 | 4 | 0.4035 | 0.4197 |   |
| RTU-06 | Reedy Fork LS 4 | Guilford | 48 | 1 | 11 | 0.4035 | 0.4479 |   |
| RTU-07 | Haw Reclamation headworks (HVR) | Guilford | 220 | 2 | 2 | 1.0654 | 1.0867 | HVR SCADA LAN, RF-1203 (4 spare ports) |
| RTU-08 | Bethany BPS | Rockingham | 96 | 1 | 3 | 0.5035 | 0.5186 |   |
| RTU-09 | Monroeton meter vault | Rockingham | 16 | 1 | 2 | 0.3369 | 0.3436 |   |
| RTU-10 | Grooms Rd LS | Rockingham | 56 | 1 | 6 | 0.4202 | 0.4454 |   |
| RTU-11 | Raw water intake (TCP) | Rockingham | 200 | 2 | 2 | 1.0237 | 1.0442 | TCP intake SCADA LAN, RF-1102 (6 spare ports) |
| RTU-12 | Summit Ave LS | Guilford | 52 | 1 | 2 | 0.4119 | 0.4201 |   |
| RTU-13 | McLeansville tank | Guilford | 40 | 1 | 1 | 0.3869 | 0.3907 |   |
| RTU-14 | Gibsonville interconnect | Guilford | 32 | 1 | 3 | 0.3702 | 0.3813 |   |
| RTU-15 | Burlington Rd LS | Guilford | 60 | 1 | 2 | 0.4285 | 0.4371 |   |
| RTU-16 | Pleasant Garden BPS | Guilford | 90 | 1 | 4 | 0.491 | 0.5107 |   |
| RTU-17 | Hagan Stone PRV | Guilford | 12 | 1 | 9 | 0.3285 | 0.3581 |   |
| RTU-18 | Bethany Ridge booster (BRG) | Rockingham | 170 | 2 | 1 | 0.9613 | 0.9709 | BRG SCADA LAN, RF-1007 (2 spare ports) |
| RTU-19 | Brown Summit tank | Guilford | 44 | 1 | 2 | 0.3952 | 0.4031 |   |
| RTU-20 | Brown Summit LS | Guilford | 56 | 1 | 5 | 0.4202 | 0.4412 |   |
| RTU-21 | Midway meter vault | Rockingham | 16 | 1 | 3 | 0.3369 | 0.347 |   |
| RTU-22 | Wentworth interconnect | Rockingham | 30 | 1 | 8 | 0.366 | 0.3953 |   |
| RTU-23 | Huffine Mill LS | Guilford | 48 | 1 | 2 | 0.4035 | 0.4116 |   |
| RTU-24 | Alamance Church BPS | Guilford | 88 | 1 | 3 | 0.4869 | 0.5015 |   |
| RTU-25 | Forest Oaks tank | Guilford | 40 | 1 | 1 | 0.3869 | 0.3907 |   |
| New | One new pump panel |   | 240 | 2 | 4 | 1.1071 | 1.1514 | 240 registers cannot be read in one transaction |
| Step | Cycle |   |   |   |   |   | Seconds | Against 20 seconds |
| Today | 25 stations |   |   |   |   |   | 12.8507 | OK |
| 8 and 9 July | Plus first three |   |   |   |   |   | 16.3048 | OK |
| As asked | Plus all nine, nothing moved |   |   |   |   |   | 23.213 | Fails |
| Mid Sept | First three in, four ring-site stations moved off |   |   |   |   |   | 12.2013 | OK |
| Late Sept | Plus three more |   |   |   |   |   | 15.6554 | OK |
| October | All nine in, four moved |   |   |   |   |   | 19.1095 | OK |
| Check | All nine in, only three moved (best case) |   |   |   |   |   | 20.0803 | Fails |
| All four moves are needed. Three leave the cycle just over 20 seconds. After October the channel has under 1 second to spare, so it is full. |   |   |   |   |   |   |   |   |

**Sheet: DC power**

| Battery runtime at Bethany Ridge and Haw (022, 028, 029) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TS-014 section 6: 24 hours with no generator (BRG), 8 hours with one (HVR). Repeaters at 30% transmit. Batteries as last tested. |   |   |   |   |   |   |
| A. BRG load, watts |   |   |   |   |   |   |
| Item | Qty | Idle or steady W | Transmitting W | Average W each | Average W total | Note |
| 6 GHz radio, H1 | 1 | 62 |   | 62 | 62 |   |
| 11 GHz radio, H2 | 1 | 58 |   | 58 | 58 |   |
| Ring switch | 1 | 48 |   | 48 | 48 |   |
| MAS master radio | 1 | 35 |   | 35 | 35 |   |
| RoIP gateway | 1 | 12 |   | 12 | 12 |   |
| Site monitor, camera, door panel | 1 | 10 |   | 10 | 10 |   |
| UHF repeaters CH1 to CH3 | 3 | 45 | 420 | 157.5 | 472.5 |   |
| UHF repeater CH4 (022) | 1 | 45 | 420 | 157.5 | 157.5 |   |
| Load today |   |   |   |   | 697.5 |   |
| Load with CH4 |   |   |   |   | 855 |   |
| All four repeaters keyed at once |   |   |   |   | 1905 | OK, 2,000 W with one rectifier out |
| B. Rating per new string (12FT190) |   |   |   |   |   |   |
| Hours | Watts |   |   |   |   |   |
| 4 | 1980 |   |   |   |   |   |
| 5 | 1660 |   |   |   |   |   |
| 8 | 1145 |   |   |   |   |   |
| 10 | 950 |   |   |   |   |   |
| 12 | 815 |   |   |   |   |   |
| 16 | 633 |   |   |   |   |   |
| 20 | 520 |   |   |   |   |   |
| 24 | 440 |   |   |   |   |   |
| 36 | 305 |   |   |   |   |   |
| C. Cases |   |   |   |   |   |   |
| BRG case | Load W | String percents added up | Watts available for 24 h | Watts per string, as new | Runtime, hours (estimate) | Meets 24 hours? |
| Today: A 92% and B 74% | 697.5 | 1.66 | 730.4 | 420.181 | 25.2556 | OK, +33 W |
| 028 as asked: A only | 697.5 | 0.92 | 404.8 | 758.152 | 13.0295 | Fails, -293 W |
| A plus new B, no CH4 | 697.5 | 1.92 | 844.8 | 363.281 | 29.6672 | OK, +147 W |
| 022 as asked: CH4 on A and old B | 855 | 1.66 | 730.4 | 515.06 | 20.2094 | Fails, -125 W |
| CH4 on A plus new B | 855 | 1.92 | 844.8 | 445.312 | 23.6877 | Fails, -10 W |
| Recommended: CH4 on A, new B, new C | 855 | 2.92 | 1284.8 | 292.808 | more than 36 | OK, +430 W |
| A plus a new B misses by about 10 W with CH4 on. That is why a third string goes in the empty shelf in Rack 2. |   |   |   |   |   |   |
| D. HVR (029) |   |   |   |   |   |   |
| Item | Watts |   |   |   |   | Note |
| H3 and H4 radio | 118 |   |   |   |   |   |
| Ring switch | 48 |   |   |   |   |   |
| Plant LAN core switch | 210 |   |   |   |   |   |
| Phone gateway | 46 |   |   |   |   |   |
| Site monitor, door panel | 10 |   |   |   |   |   |
| Second power supply (029) | 7 |   |   |   |   |   |
| Load with second supply | 439 |   |   |   |   |   |
| Available for 8 hours, string A at 96% | 1099.2 |   |   |   |   | OK |
| Feed current at 48 V if B carries the whole radio, amps | 2.6042 |   |   |   |   | OK, 10 A breaker at 80% |

**Sheet: Tower**

| Bethany Ridge tower (022, 030) |   |   |   |   |
|---|---|---|---|---|
| TS-014 7.2: any member at 95% or more, so EPA times height may not go up. Structural letter of 19 January 2026: leg at 98.4%. |   |   |   |   |
| CH4 antenna length, ft | 21.4 |   |   |   |
| Recommended base height, ft (open space on Leg C is 160 to 188) | 166 |   |   |   |
| Top of antenna at recommended height, ft | 187.4 |   |   | OK, inside the open space and below the 199 ft rod |
| Top of antenna as asked (base 184), ft | 205.4 |   |   | Fails, over 200 ft: FAA notice, FCC tower registration |
| A. CH4 as asked, on its own |   |   |   |   |
| Item | EPA sq ft | Centre ft | EPA x height | Note |
| CH4 antenna, base 184 | 5.6 | 194.7 | 1090.32 | Centre of antenna |
| CH4 line, 184 ft of 7/8 in | 17.112 | 92 | 1574.3 | 0.093 sq ft per ft |
| Net change |   |   | 2664.62 | Fails, goes up |
| Estimated leg load after, % |   |   | 101.597 |   |
| B. As asked with 030: smaller H1 dish |   |   |   |   |
| Item | EPA sq ft | Centre ft | EPA x height | Note |
| CH4 antenna and line | 1 | 2664.62 | 2664.62 | From A |
| Take off 6 ft dish | 31.6 | 155 | -4898 |   |
| Put on 3 ft dish | 9.4 | 155 | 1457 | Works on the tower, but holds H1 to 64QAM. See Fade margin |
| Net change |   |   | -776.376 | OK, does not go up |
| Estimated leg load after, % |   |   | 97.4683 |   |
| C. Recommended: remove the abandoned Triad Page antenna first |   |   |   |   |
| Item | EPA sq ft | Centre ft | EPA x height | Note |
| Take off Antenna 7, Triad Page | 14.8 | 142 | -2101.6 | Lease ended 30 Sept 2023. Sec. 14: Authority property 90 days later |
| Take off its 1-5/8 in line | 20.2 | 71 | -1434.2 |   |
| CH4 antenna, base 166 | 5.6 | 176.7 | 989.52 | Inside 160 to 188 ft |
| CH4 line, 166 ft of 7/8 in | 15.438 | 83 | 1281.35 |   |
| Net change |   |   | -1264.93 | OK, does not go up |
| Estimated leg load after, % |   |   | 96.8821 |   |
| The percentage is the engineer's screening rule, for planning only. A revised letter is required before anything is changed (TS-014 7.1). |   |   |   |   |
| D. CH4 radiated power |   |   |   |   |
| Transmitter, dBm (100 W) | 50 |   |   |   |
| Antenna gain, dBd | 8.2 |   |   |   |
| Limit, dBm ERP (300 W) | 54.7712 |   |   |   |
| Line and duplexer loss needed to stay within 300 W, dB | 3.4288 |   |   | Losses are not in the folder. If they are less than this, turn the repeater down at commissioning. |

**Sheet: Intermod**

| Frequency mixing check for CH4 (022) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Third-order products (2A-B and A+B-C) of every transmitter at Bethany Ridge, against every receiver there. The coordinator's study does not cover this. |   |   |   |   |   |   |   |   |   |
| Transmitter | Transmit MHz | Receive MHz |   | CH4 pair | Transmit MHz | Receive MHz | Hits, 12.5 kHz | Hits if Triad were on air | Coordinator margin dB |
| CH1 | 451.238 | 456.238 |   | A | 453.738 | 458.738 | 1 | 1 | 7.4 |
| CH2 | 452.863 | 457.863 |   | B | 453.15 | 458.15 | 1 | 1 | 5.9 |
| CH3 | 453.413 | 458.413 |   | C | 453.062 | 458.062 | 0 | 2 | 2.3 |
| CH4 | see right | see right |   |   |   |   |   |   |   |
| Schools | 461.387 | 466.387 |   |   |   |   |   |   |   |
| Dan River | 454.325 | none |   |   |   |   |   |   |   |
| Quarry | 462.087 | 467.087 |   |   |   |   |   |   |   |
| VFD | 154.235 | 159.135 |   |   |   |   |   |   |   |
| MAS | 952.156 | 928.156 |   |   |   |   |   |   |   |
| Triad (off air) | 454.65 | none |   |   |   |   |   |   |   |
| Hits worth knowing |   |   |   |   |   |   |   |   |   |
| Pair | Product |   |   |   |   | MHz | Lands on MHz | Receiver |   |
| A | 2 x CH4 less CH1 (our own two transmitters) |   |   |   |   | 456.238 | 456.238 | CH1 input |   |
| B | Dan River + CH4 less CH1 |   |   |   |   | 456.238 | 456.238 | CH1 input |   |
| C | None with the transmitters now on site |   |   |   |   |   |   |   |   |
| C | 2 x Triad less CH1, only if Triad were still on air |   |   |   |   | 458.062 | 458.062 | CH4 input |   |
| Triad Page went off air in September 2023. Its transmitter is gone and its license is cancelled, so pair C is clean. All three pairs pass the coordinator's study; C has the thinnest margin, 2.3 dB. |   |   |   |   |   |   |   |   |   |
| Full list of products |   |   |   |   |   |   |   |   |   |
| A | B | C | Type | Pair A MHz | Pair B MHz | Pair C MHz | A: kHz to nearest receiver | B: kHz to nearest receiver | C: kHz to nearest receiver |
| CH1 | CH2 |   | 2A-B | 449.613 | 449.613 | 449.613 | 6625 | 6625 | 6625 |
| CH1 | CH3 |   | 2A-B | 449.062 | 449.062 | 449.062 | 7175 | 7175 | 7175 |
| CH1 | CH4 |   | 2A-B | 448.738 | 449.325 | 449.413 | 7500 | 6912.5 | 6825 |
| CH1 | Schools |   | 2A-B | 441.087 | 441.087 | 441.087 | 15150 | 15150 | 15150 |
| CH1 | Dan River |   | 2A-B | 448.15 | 448.15 | 448.15 | 8087.5 | 8087.5 | 8087.5 |
| CH1 | Quarry |   | 2A-B | 440.387 | 440.387 | 440.387 | 15850 | 15850 | 15850 |
| CH1 | VFD |   | 2A-B | 748.24 | 748.24 | 748.24 | 179916 | 179916 | 179916 |
| CH1 | MAS |   | 2A-B | -49.6812 | -49.6812 | -49.6812 | 208816 | 208816 | 208816 |
| CH1 | Triad (off air) |   | 2A-B | 447.825 | 447.825 | 447.825 | 8412.5 | 8412.5 | 8412.5 |
| CH2 | CH1 |   | 2A-B | 454.488 | 454.488 | 454.488 | 1750 | 1750 | 1750 |
| CH2 | CH3 |   | 2A-B | 452.312 | 452.312 | 452.312 | 3925 | 3925 | 3925 |
| CH2 | CH4 |   | 2A-B | 451.988 | 452.575 | 452.663 | 4250 | 3662.5 | 3575 |
| CH2 | Schools |   | 2A-B | 444.337 | 444.337 | 444.337 | 11900 | 11900 | 11900 |
| CH2 | Dan River |   | 2A-B | 451.4 | 451.4 | 451.4 | 4837.5 | 4837.5 | 4837.5 |
| CH2 | Quarry |   | 2A-B | 443.637 | 443.637 | 443.637 | 12600 | 12600 | 12600 |
| CH2 | VFD |   | 2A-B | 751.49 | 751.49 | 751.49 | 176666 | 176666 | 176666 |
| CH2 | MAS |   | 2A-B | -46.4312 | -46.4312 | -46.4312 | 205566 | 205566 | 205566 |
| CH2 | Triad (off air) |   | 2A-B | 451.075 | 451.075 | 451.075 | 5162.5 | 5162.5 | 5162.5 |
| CH3 | CH1 |   | 2A-B | 455.587 | 455.587 | 455.587 | 650 | 650 | 650 |
| CH3 | CH2 |   | 2A-B | 453.962 | 453.962 | 453.962 | 2275 | 2275 | 2275 |
| CH3 | CH4 |   | 2A-B | 453.087 | 453.675 | 453.762 | 3150 | 2562.5 | 2475 |
| CH3 | Schools |   | 2A-B | 445.438 | 445.438 | 445.438 | 10800 | 10800 | 10800 |
| CH3 | Dan River |   | 2A-B | 452.5 | 452.5 | 452.5 | 3737.5 | 3737.5 | 3737.5 |
| CH3 | Quarry |   | 2A-B | 444.738 | 444.738 | 444.738 | 11500 | 11500 | 11500 |
| CH3 | VFD |   | 2A-B | 752.59 | 752.59 | 752.59 | 175566 | 175566 | 175566 |
| CH3 | MAS |   | 2A-B | -45.3312 | -45.3312 | -45.3312 | 204466 | 204466 | 204466 |
| CH3 | Triad (off air) |   | 2A-B | 452.175 | 452.175 | 452.175 | 4062.5 | 4062.5 | 4062.5 |
| CH4 | CH1 |   | 2A-B | 456.238 | 455.062 | 454.887 | 0 | 1175 | 1350 |
| CH4 | CH2 |   | 2A-B | 454.613 | 453.438 | 453.262 | 1625 | 2800 | 2975 |
| CH4 | CH3 |   | 2A-B | 454.062 | 452.887 | 452.712 | 2175 | 3350 | 3525 |
| CH4 | Schools |   | 2A-B | 446.087 | 444.913 | 444.738 | 10150 | 11325 | 11500 |
| CH4 | Dan River |   | 2A-B | 453.15 | 451.975 | 451.8 | 3087.5 | 4262.5 | 4437.5 |
| CH4 | Quarry |   | 2A-B | 445.387 | 444.212 | 444.038 | 10850 | 12025 | 12200 |
| CH4 | VFD |   | 2A-B | 753.24 | 752.065 | 751.89 | 174916 | 176091 | 176266 |
| CH4 | MAS |   | 2A-B | -44.6812 | -45.8563 | -46.0312 | 203816 | 204991 | 205166 |
| CH4 | Triad (off air) |   | 2A-B | 452.825 | 451.65 | 451.475 | 3412.5 | 4587.5 | 4762.5 |
| Schools | CH1 |   | 2A-B | 471.538 | 471.538 | 471.538 | 4450 | 4450 | 4450 |
| Schools | CH2 |   | 2A-B | 469.913 | 469.913 | 469.913 | 2825 | 2825 | 2825 |

… (412 more rows in the original file)

**Sheet: TCP phone lines**

| Troublesome Creek phone lines, line by line (027) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the 12 May walk-down, the last bill and the dial plan. The carrier needs the list by 24 June 2026. |   |   |   |   |   |   |
| Line | Number | Tag at the block | Calls on last bill | Do this | Why | Before it can ever be dropped |
| PRI-1 | 336-555-0140 to 0159 | Main plant, DID block | 1,212 | PORT, THEN CANCEL | 20 main numbers move to the OPS trunk. Cancelling before the port is complete loses the numbers. | Port confirmed complete, 911 checks done, H5 repaired and steady for seven days |
| A1 | 336-555-0161 | LAB FAX | 38 | CANCEL | Lab says the fax can go to email. | Lab confirms email in writing |
| A2 | 336-555-0162 | GEN VENDOR MODEM | 0 | CANCEL | Generator unit replaced in 2024. Nothing is connected. | Nothing further |
| A3 | 336-555-0163 | FILTER BLDG ELEV | 0 | KEEP | Emergency phone in the passenger elevator. It shows no calls because nobody has been stuck. | Listed cellular or other replacement, accepted by the elevator inspector |
| A4 | 336-555-0164 | FACP 1 | 0 (toll-free not itemized) | KEEP | Fire alarm panel line 1. It calls a toll-free number, which the bill does not list. | Listed replacement communicator, accepted by the fire marshal |
| A5 | 336-555-0165 | FACP 2 | 0 (toll-free not itemized) | KEEP | Fire alarm panel line 2. Same reason. | Same as A4 |
| A6 | 336-555-0166 | CL2 DIALER | 6 | KEEP | Chlorine gas alarm dialer. This is the "modem". It is the main alarm path; the ring only carries a copy (RF-1115). | A replacement alarm path, tested, agreed by the plant |
| A7 | 336-555-0167 | GW EMERG | 0 | KEEP | 911 from every plant phone leaves on this line. It gives the plant's location, and works if the ring is down. | Not recommended |
| 911 today, from the dial plan and location table |   |   |   |   |   |   |
| Site | County | Where 911 goes | Dial 911 alone? | Address given to 911 | Problem | Fix |
| OPS | Guilford | OPS trunk | No, must dial 9-911 | 2750 Cone Mill Access Rd | Direct 911 not set up. No alert to staff. | Add direct 911. Turn on the alert. |
| HVR | Guilford | OPS trunk | No, must dial 9-911 | 2750 Cone Mill Access Rd (OPS) | Help is sent to the Operations Center, not the plant. Record last checked 19 Aug 2021. | Own number and address record. Add direct 911. Alert. |
| CLX | Guilford | OPS trunk | No, must dial 9-911 | 2750 Cone Mill Access Rd (OPS) | Same as HVR. | Same as HVR. |
| TCP | Rockingham | Line A7, local | No, must dial 9-911 | Local line. Confirm address with carrier. | Right now it goes out locally. On the HVR and CLX dial plan it would give a Greensboro address, in another county. | Keep 911 on A7. Add direct 911. Add a TCP address record on the OPS trunk as second choice. |
| Federal rules for switches installed after 16 February 2020 (ours is August 2021) call for direct 911 dialing, an alert to a staffed point, and an accurate location. |   |   |   |   |   |   |

**Sheet: Schedule**

| Order of work |   |   |   |
|---|---|---|---|
| Freeze 15 July to 15 September: no planned work that interrupts a ring hop, a radio channel or SCADA polling (TS-014 9.2). |   |   |   |
| When (2026) | What | Who | Depends on |
| Tue 16 June | Inspect and re-aim the H5 dish on the tank at Climax Road (northwest rail). Look for paint, tarp or rope on the dish cover and a moved mount. | Terry | Duty operator's agreement only. Repair work, no Board vote (TS-014 2.4, 9.3) |
| Tue 16 to Tue 23 June | 911: give Haw and Climax Road their own address records, allow 911 without the 9, turn on the staff alert. Test from each site. | Dmitri, with the SIP carrier | Should not wait for the Board |
| Wed 17 to Tue 23 June | H5 holds within 2 dB of -41.9 dBm for seven days. Move each later date if the repair moves. | Dmitri | H5 repair. Latest repair date that still protects 29 June is Sun 21 June |
| Thu 18 June | Board meets. Order the tower letter. Tell the coordinator pair C. Order two battery strings. Pull circuit RF-1208 from the shaper. | Samuel, Keisha, Dmitri | Board approval |
| Wed 24 June | Disconnect list to the carrier. | Kayla | H5 repaired and reading normal |
| Thu 25 June | Second power supply at HVR. | Keisha | Nothing. Parts in stock |
| Fri 26 June | License change filed for CH4. | Samuel, coordinator | Pair C, antenna heights |
| Mon 29 June | TCP outside calls move to the OPS trunk. Number port completes. PRI ends 30 June. | Kayla, Dmitri | Seven steady days on H5. Test calls and 911 checks done |
| Nights of Tue 30 June, Wed 1, Tue 7, Wed 8, Thu 9 July | Raise the ring one hop per night, 22:00 to 04:00: H1, H2, H3, H4, H5. ACM stays on. Spare: Tue 14 July, finished by midnight. | Dmitri | H5 repaired. Skips 2 July (holiday weekend) |
| Mon 6 July | Revised tower letter due (10 business days from 18 June, not counting 19 June and 3 July). | Samuel | Ordered 18 June |
| Tue 7 to Thu 9 July | Tower climb: Triad Page antenna and line down first, then CH4 antenna up. Weather days Mon 13 and Tue 14 July. | Samuel | Tower letter in hand, crew booked, Triad ownership confirmed |
| Wed 8 and Thu 9 July | First three SCADA stations: Pisgah Church and Lake Jeanette on the 8th, Stokesdale on the 9th. | Mei | Two reads per panel. MAS stays on the air during the climb |
| By Fri 10 July | BRG: new string B in, old B out, new string C in. | Keisha | Battery delivery. Does not interrupt service, so it can follow later, but CH4 waits for it |
| Mon 13 July, no later than Fri 24 July | CH4 tested and turned on. | Samuel | Antenna, string C, tower letter, operating authority (about 13 July) |
| 15 July to 15 Sept | Freeze. No planned work that interrupts a ring hop, a radio channel or SCADA polling. | All | TS-014 9.2 |
| Mon 20 July | Nightly backup starts. 24-camera wall and four full-resolution views available to the cameras installed by then. | Steven, Patricia | Ring at 128QAM and steady for seven days (17 July) |
| By Mon 31 Aug | All 24 cameras recording at the plants, so 30 days are on file by 30 September. | Patricia | Recorders installed, one at each plant. Does not interrupt the ring |
| Wed 16 to Wed 23 Sept | Move four SCADA stations from radio to the ring: Bethany Ridge, intake, Haw, Climax Road. | Mei | Freeze over. One at a time |
| From Thu 24 Sept | Oak Ridge, Summerfield, Ellisboro. | Mei | All four moves done |
| October | Madison, Whitsett, Sedalia. | Mei | Measured cycle under 20 seconds after September |

**Sheet: Assumptions**

| What was assumed, and what is still open |   |   |
|---|---|---|
| Change a blue input and the sheets follow. |   |   |
| No. | Assumption or open point | If it is wrong |
| 1 | H5 fault is damage at the dish (knocked mount, or paint or tarp on the cover), from the dates in the access log. Nobody has looked yet. | If the dish is clean and aimed right, every date that depends on H5 stops until the cause is found. |
| 2 | H5 comes back to its January and February level after repair. | If it comes back lower, the ring may have to stay at 64QAM. That still carries the phones, CH4 and the camera wall, but not the four full-resolution views. |
| 3 | Measured level = lower of the two ends, worst month of 2026. | The pass or fail results do not change if May or June alone is used. |
| 4 | Percent of battery capacity is applied straight to the watt rating. Runtimes are interpolated between the published points. | Runtimes could be off by about an hour. The 24-hour pass or fail is read straight from the 24-hour rating. |
| 5 | New battery strings are the same model as the old and test at 100%. | With 90% strings, the three-string plan still passes. |
| 6 | Breaker position B-4 at BRG is free for CH4. The load sheet does not list it. | Keisha to confirm before CH4 is ordered. |
| 7 | 2.2 Mbps for 23 outside calls at TCP is taken from the request. | Standard G.711 figures give about the same. |
| 8 | Camera control and return traffic is under 1 Mbps and covered by door access, per the request. | There are more than 60 Mbps spare in that direction. |
| 9 | The four SCADA stations at ring sites can connect by network port. The folder shows spare ports, not the RTU model. | A serial-to-network converter would be needed at any that cannot. |
| 10 | Every new station runs at 4% retries (TS-014 8.2). | At 10% retries on all nine, the final cycle is about 19.7 seconds. |
| 11 | The Triad Page antenna belongs to the Authority. This relies on the lease log summary of Sec. 14. | Kayla to confirm against the signed lease before the climb. |
| 12 | 19 June and 3 July are holidays for the tower engineer. Lead times for batteries, the CH4 equipment and a tower crew are not in the folder. | If the climb misses 14 July and has to interrupt a radio channel, it moves to 16 September or later. |
| 13 | CH4 may operate 10 business days after the license change is filed, while it is pending. This is the usual FCC Part 90 rule below 470 MHz. | The coordinator should confirm in writing. If not, CH4 waits for the grant. |
| 14 | Rules not in the folder are from general knowledge: FAA notice and FCC tower registration over 200 ft, 911 rules for office phone systems, elevator and fire alarm codes, the 125-register read limit. | The coordinator, the carrier, the fire marshal and the panel vendor can each confirm theirs. |
| 15 | No prices were in the folder, so none are given. | See the list of purchases in the Board report. |
| 16 | CH2 repeater has had its power amplifier alarm reset six times since January (19 and 27 Jan, 23 Feb, 4 Mar, 4 May, 8 June). | Not one of the ten requests. It needs a repair before 15 July. |

## Change\_Board\_2026-06-18\_recommendations.docx

[Open the file](output/Change_Board_2026-06-18_recommendations.docx) · Word document, 178 KB

Reedy Fork Regional Water Authority. For the Communications Change Board, Thursday 18 June 2026

**Approve one request as written, approve seven with changes, and reject two.** Both rejected requests have a better fix already in hand. Everyone gets the result they need, though several get it in a different form or on a later date.

| **Request**                                              | **Recommendation**   | **What it means**                                                                                                    |
|----------------------------------------------------------|----------------------|----------------------------------------------------------------------------------------------------------------------|
| **021** Faster ring (Dmitri)                             | Approve with changes | Raise the speed one step, not two. Two steps would leave some links too weak in bad weather. Done by 14 July.        |
| **022** Fourth radio channel (Samuel)                    | Approve with changes | Yes, on a different frequency and 18 ft lower. An abandoned antenna comes down first to make room.                   |
| **023** Stronger radios at Climax Road (Terry)           | Reject               | The radios are fine. The signal fell the day painters worked by the dish. Fix the dish.                              |
| **024** 24 plant cameras (Patricia)                      | Approve with changes | All 24 recorded at full quality for 30 days, on recorders at the plants. Dispatch sees all 24, and any four in full. |
| **025** Nine pump and tank stations on SCADA radio (Mei) | Approve with changes | Three in July as planned. The other six follow once four existing stations move off the crowded radio channel.       |
| **026** Nightly backup (Steven)                          | Approve with changes | Yes, every night, using spare room on the ring. Nothing is reserved for it.                                          |
| **027** Plant phone lines (Kayla)                        | Approve with changes | Cancel two lines and move the main numbers. **Keep five:** elevator, fire alarm (two), chlorine alarm and 911.       |
| **028** Old battery, Bethany Ridge (Keisha)              | Approve with changes | Yes, take it out, but put a new one in on the same visit. Without it the site runs 13 hours. The standard is 24.     |
| **029** Second power supply, Haw (Keisha)                | Approve              | As written, on 25 June.                                                                                              |
| **030** Smaller dish, Bethany Ridge (Samuel)             | Reject               | No longer needed. It would also slow the whole ring and cost Patricia her full-quality views.                        |

##### Two things should start Tuesday 16 June, before the Board meets

1.  **911 from Haw and Climax Road gives the wrong address.** A 911 call from a desk phone at either site shows the Operations Center address in Greensboro. At all sites the phone system expects 9-911, with no route for plain 911. This has been so since 2021. Until it is fixed, staff there should say where they are.

2.  **The Climax Road dish needs repair.** If the Bethany Ridge link to the Operations Center failed today, the damaged link could not be counted on to carry everyone: 92 Mbps needed, 86 allowed. The phones, cameras and faster ring all wait on this repair.

##### Money

The folder had no prices, so the Board should ask for quotes. **To buy:** two battery strings, one tower climb, one engineer's letter, the fourth channel's equipment and license filing. **No longer needed:** two high-power radios and a 3 ft dish. **Saved:** the plant's main carrier line and two small ones.

Reviewer: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### How the set fits together

The ring is five microwave links, H1 to H5, joining five sites in a loop. When one link fails, traffic goes the other way round. So H1 and H5, the two that reach the Operations Center, must each be able to carry everyone. Our standard, TS-014, lets us promise out no more than 80% of a link's speed.

**The ring.** As asked, the ten requests need 198.5 Mbps. Even at the fastest setting requested, the limit is 146.4. As recommended they need 122.5 against 128.

(picture)

Recommended bar, left to right: today's traffic, new phone and radio traffic (2.3), 24 camera pictures (12), any four cameras in full (16). \*The as-asked bar includes 8 Mbps still held for a lab link at Haw that was disconnected in November. It must be released, or the recommended plan is 2.5 over.

**Combined load of everything recommended** (TS-014 2.3)

| **Resource**                        | **Today** | **After**   | **Limit**                  | **Result**       |
|-------------------------------------|-----------|-------------|----------------------------|------------------|
| Ring, worst link, toward Operations | 92.2 Mbps | 122.5 Mbps  | 128 Mbps at 128QAM         | 5.5 to spare     |
| Ring, worst link, from Operations   | 63.5 Mbps | 65.8 Mbps   | 128 Mbps                   | Plenty           |
| Bethany Ridge power, 24 hours       | 698 W     | 855 W       | 1,285 W with three strings | Passes           |
| Haw power, 8 hours                  | 432 W     | 439 W       | 1,099 W                    | Passes           |
| Bethany Ridge tower leg             | 98.4%     | about 96.9% | May not go up              | Goes down        |
| SCADA radio cycle                   | 12.9 s    | 19.1 s      | 20 s                       | Passes, now full |

**The links between requests**

- **The H5 repair (023) comes first.** The speed increase, phones, cameras and backup rely on it.

- **Keeping the 6 ft dish (030) keeps the ring fast.** H1 with a 3 ft dish could not be raised, and the limit would stay at 108.

- **The Triad Page antenna is the key to the tower.** Triad's lease ended in 2023 and the antenna is ours under the lease. Taking it down frees more than the new channel needs.

- **The fourth channel (022) and the battery (028) are one power job.** One new string replaces the bad one. A second goes in the empty shelf to carry the new channel.

#### Order of work

From 15 July to 15 September no planned work may interrupt a ring link, a radio channel or SCADA polling. The tower climb and the ring changes therefore have to finish by 14 July, or wait until 16 September.

| **When**                 | **What**                                                                                                     | **Who**                |
|--------------------------|--------------------------------------------------------------------------------------------------------------|------------------------|
| Tue 16 June              | Repair the H5 dish. Seven steady days follow, 17 to 23 June. Start the 911 fix.                              | Terry, Dmitri          |
| Thu 18 June              | Board meets. Order the tower letter and batteries. Choose the radio frequency. Release the old Haw lab link. | Samuel, Keisha, Dmitri |
| Wed 24 June              | Phone line list goes to the carrier.                                                                         | Kayla                  |
| Thu 25 June              | Second power supply at Haw.                                                                                  | Keisha                 |
| Mon 29 June              | Troublesome Creek outside calls move to the Operations trunk. Main carrier line ends 30 June.                | Kayla, Dmitri          |
| 30 June, 1, 7, 8, 9 July | Ring speed raised, one link each night, 22:00 to 04:00. Spare night 14 July, done by midnight.               | Dmitri                 |
| Tue 7 to Thu 9 July      | Tower climb: old antenna down, new one up. Letter due 6 July. Weather days 13 and 14 July.                   | Samuel                 |
| 8 and 9 July             | First three SCADA stations.                                                                                  | Mei                    |
| By 10 July               | Two new battery strings at Bethany Ridge, old one out. Can run later, but the fourth channel waits for it.   | Keisha                 |
| 13 to 24 July            | Fourth channel tested and turned on, ahead of the US 220 job on 27 July.                                     | Samuel                 |
| **15 July to 15 Sept**   | **Freeze**                                                                                                   |                        |
| Mon 20 July              | Nightly backup starts. Camera wall and full-quality views open on the ring.                                  | Steven, Patricia       |
| By 31 August             | All 24 cameras recording, so 30 days are on file by 30 September.                                            | Patricia               |
| 16 to 23 Sept            | Four SCADA stations move from radio to the ring. Next three stations from 24 September.                      | Mei                    |
| October                  | Last three SCADA stations.                                                                                   | Mei                    |

**The tightest date is the climb.** It needs the letter, a crew and the antenna inside three weeks. If it slips past 14 July, the US 220 crews start on the three channels we have.

#### The ten requests

Each condition names who closes it and what shows it is closed. The workbook has the calculations.

##### 021 Ring at 256QAM, ACM off. Approve with changes

At 256QAM the radios also transmit 2 dB lower, which the request left out. The loss is 8 dB, not 6. Measured margins on H1, H3 and H5 then fall short of the minimum: 29.2 of 31, 26.8 of 28.5, and 25.6 of 26 even after repair. At 128QAM all five pass. ACM lets a link slow down in a storm. With it off, the link would drop.

| **Condition**                                                                                                                    | **Who** | **What shows it is closed**                           |
|----------------------------------------------------------------------------------------------------------------------------------|---------|-------------------------------------------------------|
| Plan on 128QAM: 160 Mbps a link, 128 of it for promised traffic. ACM stays on, and may climb to 256QAM for traffic that can wait | Dmitri  | Settings export for all five links                    |
| H5 repaired before any link is changed                                                                                           | Terry   | Seven days within 2 dB of -41.9 dBm                   |
| One link a night, finished by 14 July                                                                                            | Dmitri  | Level and modulation logged for seven days after each |

##### 022 Fourth UHF channel at Bethany Ridge. Approve with changes

The need is real: channel 2 is busy 71% of the peak hour. But pair A mixes with our own channel 1 transmitter and lands exactly on channel 1's receiver. Pair B does the same with the Dan River paging transmitter. The coordinator's study does not cover mixing on our own tower. **Pair C (453.0625 / 458.0625) is clean** and passed the coordinator's study, with the thinnest margin of the three, 2.3 dB.

At 184 ft the antenna would top out at 205 ft. Over 200 ft brings FAA notice and tower registration. At 166 ft it tops out at 187 and needs neither.

| **Condition**                                                                          | **Who**       | **What shows it is closed**                               |
|----------------------------------------------------------------------------------------|---------------|-----------------------------------------------------------|
| Pair C, antenna base no higher than 166 ft, licensed before use                        | Samuel        | License filing, and written authority to operate          |
| Triad Page antenna and line come down first, once Business Services confirms the lease | Samuel, Kayla | Lease confirmed, photos after the climb                   |
| Revised letter covering both the removal and the new antenna (TS-014 7.1)              | Samuel        | Letter from Sauratown Structural                          |
| New strings B and C in service before the channel is turned on                         | Keisha        | Tests of all three strings, enough for 855 W for 24 hours |
| No more than 300 W radiated. Mixing test with all four channels keyed                  | Samuel        | Power reading and test record                             |

##### 023 High-power radios on H5. Reject

H5 lost about 9.5 dB on 17 March, the day painters hung tarps on the side of the tank where the H5 dish is mounted. It has not come back. Both ends fell together and a spare radio changed nothing, so the fault is at the dish: a knocked mount, or paint or tarp on its cover. The high-power unit would also exceed our license, by 2 dB at 64QAM and 6 dB at the lowest step.

(picture)

**Do this instead:** inspect, clean and re-aim the dish on 16 June. It is repair work and needs only the duty operator's agreement. Terry should photograph it before touching anything, in case the Authority wants to take it up with the painting contractor.

##### 024 24 plant cameras. Approve with changes

Sending 96 Mbps to Operations would fill the ring and push out plant control traffic. It is not needed. The two recorders already bought hold 40 cameras each for 30 days, so one goes at each plant. Recording then carries on even if the ring is down. The promised traffic is 28 Mbps: a small picture from all 24, plus any four in full.

| **Condition**                                                                               | **Who**  | **What shows it is closed**                     |
|---------------------------------------------------------------------------------------------|----------|-------------------------------------------------|
| One recorder at each plant, recording the 4.0 Mbps stream for 30 days                       | Patricia | Playback of a day 30 days back, from each plant |
| Wall uses the 0.5 Mbps stream. Software limits full views to four at once, live or playback | Patricia | Wall test with a fifth view refused             |
| Wall and full views wait for the ring at 128QAM. The old Haw lab link is released           | Dmitri   | Seven steady days on each link, shaper export   |

##### 025 Nine new SCADA stations. Approve with changes

A single read stops at 125 registers, so each 240-register panel takes two. With retries that is 1.15 seconds each, not 0.80, and the cycle becomes 23.2 seconds against a limit of 20. Four of today's largest stations sit at ring sites with spare network ports. Moving all four brings the cycle to 19.1. Moving only three leaves it at 20.1.

| **Condition**                                                                                               | **Who** | **What shows it is closed**                           |
|-------------------------------------------------------------------------------------------------------------|---------|-------------------------------------------------------|
| First three stations on 8 and 9 July. Cycle becomes 16.3 seconds                                            | Mei     | Measured cycle time                                   |
| Move Climax Road, Haw headworks, raw water intake and Bethany Ridge booster to the ring, 16 to 23 September | Mei     | All four polling by ring, removed from the radio list |
| The last six only after all four moves                                                                      | Mei     | Measured cycle under 20 seconds after each group      |

##### 026 Nightly backup to Troublesome Creek. Approve with changes

The largest night, 225 GB, needs 71 Mbps to finish in the window. The ring has 91 to spare in that direction at night with all links up. Backup can wait, so it takes spare room and gives way first.

| **Condition**                                              | **Who** | **What shows it is closed**                                     |
|------------------------------------------------------------|---------|-----------------------------------------------------------------|
| Class E, no reservation, capped at 80 Mbps, 22:00 to 05:00 | Dmitri  | Shaper export                                                   |
| Friday courier continues until the copy is proven          | Steven  | First full copy checked, and five nights in a row done by 05:00 |

##### 027 Carrier lines at Troublesome Creek. Approve with changes

Two lines can go and the 20 main numbers can move. The other five are safety lines. They show few or no calls because they only call in an emergency, and the fire panel's toll-free calls are not on the bill. The "modem" is the chlorine alarm dialer. The plant must not join the Haw and Climax Road dial plan for 911: its calls would carry an address in the wrong county.

| **Condition**                                                                                         | **Who** | **What shows it is closed**                           |
|-------------------------------------------------------------------------------------------------------|---------|-------------------------------------------------------|
| Cancel 336-555-0161 and 0162. Keep 0163 through 0167                                                  | Kayla   | Carrier's written confirmation, listing the five kept |
| Move 0140 to 0159 first, then end the main line. If H5 is late, ask the carrier for a short extension | Kayla   | Port complete, test calls in and out                  |
| 911 stays on 0167. Plain 911 works as well as 9-911                                                   | Dmitri  | Test from a plant phone shows the plant address       |
| H5 repaired and steady before calls move                                                              | Terry   | Seven days of readings                                |

##### 028 Battery string B at Bethany Ridge. Approve with changes

Keisha is right that B should come out. But the site has no generator, so the standard is 24 hours, not the length of the longest outage. String A alone gives about 13. A with a new B gives about 30. With the fourth channel added, even that pair falls 10 W short, so the channel needs a third string.

| **Condition**                                                                                 | **Who** | **What shows it is closed**    |
|-----------------------------------------------------------------------------------------------|---------|--------------------------------|
| New B goes in on the same visit the old one comes out                                         | Keisha  | Discharge test at or near 100% |
| New string C in the empty Rack 2 shelf before channel 4 is turned on                          | Keisha  | Same test sheet                |
| Until then, check the swollen block on every visit. If it worsens, switch B off and report it | Keisha  | Site log entry                 |

##### 029 Second power supply at Haw. Approve

It adds 7 W, the spare breaker is large enough and the battery has ample room. It removes a single point of failure for two links. No conditions. Tell the duty operator before starting, because both links share that unit.

##### 030 3 ft dish on H1. Reject

The tower figures are right, and H1 would just pass at today's speed. But it would fail at 128QAM, 27.2 dB against 31, and hold the whole ring at its present limit. Removing the Triad antenna makes the room instead, with no change to H1.

#### What was assumed

- Nobody has inspected the H5 dish yet. If it turns out to be sound, every date that depends on it stops until the cause is found.

- H5 returns to its January and February level. If it comes back lower, the ring may stay at its present speed. That still carries the phones, the fourth channel and all 24 small pictures, but not the four full views.

- Delivery times for batteries, channel 4 equipment and a tower crew are not in the folder. 19 June and 3 July are counted as holidays.

- The four SCADA stations that move can connect by network cable. If not, each needs a small converter.

- Channel 4 may operate 10 business days after its license is filed, the usual FCC rule. The coordinator should confirm. FAA, 911, elevator and fire alarm rules are also from general knowledge, not the folder, and should be confirmed with the carrier, the fire marshal and the panel vendor.

- **Not one of the ten, but needs attention:** the channel 2 repeater has had its amplifier alarm reset six times since January. It should be repaired before 15 July.

#### Replies to each person

Written for Debra to send after the meeting, as if the Board agreed with every recommendation. Terry's is the exception. It is written to go on Monday 15 June so the dish can be fixed on the 16th.

##### Kayla, your phone lines (027)

Kayla, good news on most of it. The main service can move and two lines can be cancelled. Five have to stay because they are safety lines. They look unused because they only call in an emergency. Here is exactly what to send the carrier by Wednesday 24 June:

| **Line**                     | **Number**            | **Tell the carrier**                                                                                |
|------------------------------|-----------------------|-----------------------------------------------------------------------------------------------------|
| Main service (PRI)           | 336-555-0140 to 0159  | **Move** all 20 numbers to the Operations SIP trunk. End the PRI **only when the move is complete** |
| A1, lab fax                  | 336-555-0161          | **Cancel**                                                                                          |
| A2, old generator modem      | 336-555-0162          | **Cancel**                                                                                          |
| A3, filter building elevator | 336-555-0163          | **Keep.** Elevator emergency phone                                                                  |
| A4 and A5, fire alarm panel  | 336-555-0164 and 0165 | **Keep both.** Their toll-free calls are not itemized                                               |
| A6, chlorine alarm           | 336-555-0166          | **Keep.** This is the one that looked like a modem                                                  |
| A7, plant 911 line           | 336-555-0167          | **Keep.** Plant 911 calls go out on it                                                              |

Please ask the carrier to confirm in writing that the five stay on when the main service ends, month to month if possible, and that the numbers will move by 30 June. We plan to move the calls on Monday the 29th. That depends on a ring repair, so check with me on the 24th before you send the list. If the repair is late, cancel A1 and A2 anyway and ask for a short extension on the main service. Please also get the lab's yes on email in writing.

The elevator, fire and chlorine lines could go to cellular units later, with the inspector's and fire marshal's approval. One favor: could you confirm from the signed Triad Page lease (BR-02, Section 14) that their antenna at Bethany Ridge is now ours? We need that before the climb on 7 July.

##### Patricia, your cameras (024)

Patricia, you can have all 24 cameras recording at full resolution for 30 days. Dispatch will see all 24 on the wall and can pull up any four at full resolution. The one change is where the recording lives. Put one of your two recorders at Troublesome Creek and the other at Haw, instead of sending it all to Operations. The ring cannot carry 96 Mbps as well as plant control. This way you also keep recording if the ring goes down.

You can mount cameras and start recording at the plants now. The wall and the full-resolution views open on 20 July, after the ring work. Aim to have all 24 recording by 31 August, so you have 30 days on file by 30 September for the auditors. Please set the wall to the 0.5 Mbps stream, limit full views to four at a time (playback counts), and keep the recorders in a locked rack.

##### Samuel, channel 4 and the H1 dish (022 and 030)

Samuel, channel 4 is approved, and you do not need the dish swap. The abandoned Triad Page antenna and its 1-5/8 in line free 3,536 sq ft x ft, and your antenna and line now need 2,271. The 6 ft dish stays because H1 with a 3 ft dish falls short at 128QAM, and H1 sets the limit for the whole ring.

Your design changes in four ways:

- **Use pair C, 453.0625 / 458.0625.** With pair A, 2 x 453.7375 - 451.2375 = 456.2375, exactly the CH1 input. Pair B does the same with Dan River's 454.3250.

- **Base at 166 ft, not 184.** The top is then 187.4 ft instead of 205.4, which stays under 200 ft and inside the open space on Leg C. No new frequency search is needed.

- **Turn-on waits for two new battery strings.** At 30% transmit CH4 adds 158 W, not 45.

- **Stay within 300 W ERP.** If line and duplexer losses are under 3.4 dB, turn the repeater down.

Please order the revised tower letter right away, covering both the removal and the new antenna, and tell Renee Baptiste pair C and the new heights. She is holding the pairs until 31 July. Ask her to add the mobiles on 458.0625 and to confirm when you may go on the air. The climb is 7 to 9 July, Triad down first. Give Dan River and the fire department notice, since the crew will be working near their antennas.

If the climb misses 14 July it waits until 16 September. In that case, put the US 220 crews on the quieter of CH1 and CH3. CH2's amplifier alarm has been reset six times this year. Please get it repaired before 15 July either way.

##### Terry, H5 (023), to send Monday 15 June

Terry, your readings were right and your radio swap on 27 May was the useful test. It showed the radio is not the problem. H5 dropped about 9.5 dB on 17 March, the day the painters hung tarps on the northwest side of the Climax Road tank. I am recommending against the high-power units. They would put us over our licensed power, and they would cover up the real fault.

Please go to Climax Road on Tuesday the 16th and look at the H5 dish on the northwest rail. Take photos first. Look for paint, tarp or rope on the cover and a mount that has moved. Clean it, then re-aim it. We want about -42 dBm at both ends. It is a repair, so you only need the duty operator's okay. If the dish looks fine, call me the same day. The phones, cameras and ring upgrade are all waiting on this one.

##### Dmitri, the ring (021)

Dmitri, you get a faster ring, at 128QAM rather than 256. At 256QAM transmit power also drops 2 dB, so each hop gives up 8 dB, not 6. H1 lands at 29.2 against 31 and H3 at 26.8 against 28.5. At 128QAM all five pass once H5 is repaired. That is 160 Mbps a hop, and **128 Mbps is the one number to plan on**. Leave ACM on. You can let it climb to 256QAM for traffic that can wait.

Please do one hop a night, 22:00 to 04:00: H1 on 30 June, H2 on 1 July, H3 on the 7th, H4 on the 8th, H5 on the 9th. Four other things need you:

- **911, now.** Give Haw and Climax Road their own numbers and address records, set up plain 911 at every site, and turn on the staff alert. Test from each site.

- **Troublesome Creek.** Send its outside calls to the Operations trunk on 29 June, but leave 911 on FXO 0. Do not put the plant on the Haw dial plan. Add a plant address record as a backup.

- **RF-1208.** Pull it. Those 8 Mbps make the difference between fitting and not.

- **Shaper.** 28 Mbps for Patricia in Class C. Steven in Class E, capped at 80 Mbps, 22:00 to 05:00.

##### Mei, your nine stations (025)

Mei, Pisgah Church, Lake Jeanette and Stokesdale are good to go on 8 and 9 July. The other six can follow in September and October once four existing stations come off the radio. The reason is the read size. Modbus stops at 125 registers a read, so 240 takes two, and with retries that is 1.15 seconds a station. All nine would make the cycle 23.2 seconds.

From 16 to 23 September, please move Climax Road (RTU-03), Haw headworks (RTU-07), the raw water intake (RTU-11) and Bethany Ridge booster (RTU-18) to spare ports on the SCADA network at each site. All four have to move. Then bring in Oak Ridge, Summerfield and Ellisboro from the 24th, and Madison, Whitsett and Sedalia in October. The cycle ends at 19.1 seconds. Could you check now that those four RTUs have a network port? After October the channel is full. Trimming the new panels to 125 registers would win back about 5 seconds.

##### Steven, your backup (026)

Steven, you can have your nightly copy, starting Monday 20 July, ahead of your 1 August date. It will run 22:00 to 05:00 at up to 80 Mbps on spare room in the ring. Your average night takes about 5.8 hours and your largest about 6.3. What you will not have is a 100 Mbps reservation. Backup can wait, so it gives way if a link fails or someone is working on the ring, then picks up where it left off.

Please set your throttle to 80 and keep the Friday courier until the first full copy is checked and five nights in a row finish on time. Load the first full copy from drives at the plant rather than over the ring. A nightly set could come back over the ring in about 7 hours. For a full restore, drive the disk array to Operations.

##### Keisha, both power requests (028 and 029)

Keisha, 029 is approved as you wrote it. Go ahead on Thursday 25 June, and let the duty operator know first, since H3 and H4 share that unit.

On 028, you are right that string B has to go. Please take it out on the same visit the new one goes in, not before. Bethany Ridge has no generator, so it has to run 24 hours, and string A alone gives about 13. We are ordering two strings: one to replace B, and one for the empty shelf in Rack 2 to carry Samuel's fourth channel. We would like both in by 10 July. Until then, check the swollen block on every visit. If it gets worse, switch B off and call me. Could you also confirm that breaker B-4 is free for the new repeater?
