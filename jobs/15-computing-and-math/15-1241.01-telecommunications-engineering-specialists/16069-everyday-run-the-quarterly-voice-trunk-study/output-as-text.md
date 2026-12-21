# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q3\_2026\_trunk\_study.xlsx

[Open the file](output/Q3_2026_trunk_study.xlsx) · Excel workbook, 1.5 MB

**Sheet: Change list**

| Q3 2026 trunk change list |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For the Sandreed order of Friday, August 21, 2026. Sandreed Communications, MSA 22-0417. Quantities are in SIP sessions unless marked. |   |   |   |   |   |   |   |   |   |   |
| Line | TG | Name | Terminates on | Order detail | Action | Now | New | Change | In service by | Reason |
| 1 | 101 | TF-CARE | SBC-FTC-01 | Inbound toll-free, G.711 | Add | 185 | 205 | 20 | 2026-09-30 | Full at today's load: it needs all 185. Holiday catalog and delivery calls add 10% on October 1, which takes the need to 202. |
| 2 | 102 | TF-CREDIT | SBC-FTC-01 | Inbound toll-free, G.711 | Reduce | 60 | 45 | -15 | Any time | Load is down 30% from Q2, since balance lookup moved to the app. Needs 42. |
| 3 | 103 | TF-PHARM | SBC-FTC-01 | Inbound toll-free, G.711 | Add | 40 | 60 | 20 | ASAP | Short now: 2.4% of busy-hour calls blocked against a 0.1% target. Fall refills add 8% on September 14. Needs 56. |
| 4 | 104 | TF-WEB | SBC-FTC-01 | Inbound toll-free, G.711 | Add | 45 | 55 | 10 | 2026-10-30 | Holiday web orders add 20% on November 1. Needs 54. |
| 5 | 105 | ST-FRONT | SBC-FTC-01 | Two-way, G.711 | Add | 105 | 130 | 25 | ASAP | Still short after the July increase: 4.5% blocked in the busy hour since then, against a 1% target. Fall traffic adds 6%. Needs 129. |
| 6 | 108 | OB-CARE | SBC-FTC-01 | Outbound, G.711 | Reduce | 50 | 40 | -10 | Any time | Load is down 24% from Q2. Needs 39. Confirm with Jerry first, see below. |
| 7 | 110 | CONF | SBC-FTC-01 | Two-way, G.711 | Reduce | 60 | 25 | -35 | Any time | Standing bridges moved to Teams in June. Needs 24. |
| 8 | – | EF (voice) class | SBC-OMA-01 | Circuit SRC-OMAH-ME-11763. Mbps, not sessions | Increase | 25 | 30 | 5 | 2026-09-18 | Omaha voice goes to 26.1 Mbps on September 21 and 29.3 on October 5, over the 25 set now. Must be in before line 9. Set it on both ends. |
| 9 | 202 | ST-SOUTH | SBC-OMA-01 | Two-way, G.711 | Add | 100 | 130 | 30 | 2026-09-18 | 11 Cimarron stores join on September 21 (38 to 49 stores), plus 6% fall traffic. Needs 129. |
| 10 | 204 | DC-OMA | SBC-OMA-01 | New SIP trunk group. Two-way, G.711 | New | 0 | 35 | 35 | 2026-10-02 | Amarillo and Grand Island DCs come off their PRIs on October 5. Their combined load needs 32. |
| Dated lines are due the last working day before the change they cover. Each session change also needs the group limit set on our SBC at the same time. |   |   |   |   |   |   |   |   |   |   |
| Settle before ordering |   |   |   |   |   |   |   |   |   |   |
| Line 6, TG 108 OB-CARE. For Jerry Phillips |   |   |   | Will holiday delivery calls also raise callbacks on TG 108? His 10% for catalog and delivery calls covers TG 101 only. If callbacks will grow by more than 6%, 40 is too few, the group stays at 50 and line 6 comes off. No answer by August 21: leave line 6 off this order. |   |   |   |   |   |   |
| No change |   |   |   |   |   |   |   |   |   |   |
| Leave as they are |   |   |   | TG 107 ST-WEST (100), TG 109 DID-HQ (70), TG 111 FAX-ALARM (10), TG 201 ST-PLAINS (110), TG 203 DID-OMA (40), and the 911 groups TG 119 and TG 219 (10 each). |   |   |   |   |   |   |
| SBC licenses and Fort Collins circuit |   |   |   | Both licenses hold: Fort Collins 750 of 900 sessions, Omaha 325 of 350. Fort Collins EF stays at 75 Mbps (67.5 needed). |   |   |   |   |   |   |
| Not on this order |   |   |   |   |   |   |   |   |   |   |
| DC PRIs, TG 21 and TG 22 |   |   |   | Disconnect the three PRIs only after the October 5 port is complete. The inventory does not give their carrier or circuit IDs, so they need their own order. |   |   |   |   |   |   |
| 911 for the two DCs |   |   |   | The files do not say how DC 911 calls will route once the PRIs are gone. Confirm before October 5 that both DC addresses are set up for 911 on TG 219. |   |   |   |   |   |   |

**Sheet: Study results**

| Study results, Q3 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Study period July 13 to August 9, 2026. Busy hours are Mountain. Design load includes the fall adjustments, so sizes hold through the end of January 2027. Method: VTS-07 rev D. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TG | Name | Terminates on | Busy hour | Blocking in busy hour | Base load (E) | Design load (E) | Grade of service | Sessions needed | Rounded up to 5 | Sessions now | Recommended | Action | Q2 design load (E) | Note |
| 101 | TF-CARE | SBC-FTC-01 | 10 | 0.0027 | 151.523 | 166.675 | P.001 | 202 | 205 | 185 | 205 | Add | 150.1 | Needs 185 before the holiday lift and 202 with it. |
| 102 | TF-CREDIT | SBC-FTC-01 | 10 | 0 | 25.7531 | 25.7531 | P.001 | 42 | 45 | 60 | 45 | Reduce | 36.9 | Balance lookup moved to the app in May. July 30 robocall flood left out. |
| 103 | TF-PHARM | SBC-FTC-01 | 9 | 0.0245 | 34.2527 | 36.9929 | P.001 | 56 | 60 | 40 | 60 | Add | 23.9 | Over its 0.1% target now. Base load alone is 43% above the Q2 design load, and no cause is given in the files. |
| 104 | TF-WEB | SBC-FTC-01 | 19 | 0.0009 | 29.2052 | 35.0462 | P.001 | 54 | 55 | 45 | 55 | Add | 28.1 | Nearly all of the increase is the 20% holiday lift. |
| 105 | ST-FRONT | SBC-FTC-01 | 10 | 0.0739 | 104.572 | 110.847 | P.01 | 129 | 130 | 105 | 130 | Add | 88.4 | 10.3% blocked at the old limit of 90, 4.5% since it went to 105 on July 27. |
| 106 | ST-MTN | SBC-FTC-01 | – | – | – | – | – | – | – | 0 | 0 | Retired |   | Retired March 16. Stores moved to TG 107. |
| 107 | ST-WEST | SBC-FTC-01 | 10 | 0.0032 | 75.4844 | 80.0134 | P.01 | 96 | 100 | 100 | 100 | No change | 81.7 | 100 still covers it. |
| 108 | OB-CARE | SBC-FTC-01 | 10 | 0 | 27.3497 | 27.3497 | P.01 | 39 | 40 | 50 | 40 | Reduce | 36.2 | Load fell from Q2 and no cause is given in the files. See the question on the change list. |
| 109 | DID-HQ | SBC-FTC-01 | 10 | 0.0007 | 49.846 | 49.846 | P.01 | 64 | 65 | 70 | 70 | No change | 53 | 65 would do, but a cut of 5 is under the 10-session minimum. |
| 110 | CONF | SBC-FTC-01 | 10 | 0 | 14.8568 | 14.8568 | P.01 | 24 | 25 | 60 | 25 | Reduce | 42.6 | Most standing bridges moved to Teams in June. |
| 111 | FAX-ALARM | SBC-FTC-01 | 13 | 0 | 2.9144 | 2.9144 | P.01 | 8 | 10 | 10 | 10 | No change | 3.1 | 10 still covers it. |
| 119 | E911-FTC | SBC-FTC-01 | – | – | – | – | – | – | – | 10 | 10 | No change |   | 911. Fixed at 10 sessions per site, not sized by traffic. Never more than 2 in use. |
| 201 | ST-PLAINS | SBC-OMA-01 | 9 | 0.002 | 82.9884 | 87.9677 | P.01 | 105 | 105 | 110 | 110 | No change | 90.3 | 105 would do, but a cut of 5 is under the 10-session minimum. |
| 202 | ST-SOUTH | SBC-OMA-01 | 9 | 0.0056 | 80.9389 | 110.631 | P.01 | 129 | 130 | 100 | 130 | Add | 80.6 | Goes from 38 to 49 stores on September 21. Outage hours on July 21 left out. |
| 203 | DID-OMA | SBC-OMA-01 | 9 | 0.0014 | 26.0546 | 26.0546 | P.01 | 37 | 40 | 40 | 40 | No change | 27 | 40 still covers it. Outage hours on July 21 left out. |
| 204 | DC-OMA | SBC-OMA-01 | 7 | 0 | 21.4583 | 21.4583 | P.01 | 32 | 35 | 0 | 35 | New |   | Both DC loads added hour by hour. Replaces TG 21 and 22. |
| 219 | E911-OMA | SBC-OMA-01 | – | – | – | – | – | – | – | 10 | 10 | No change |   | 911. Fixed at 10 sessions per site, not sized by traffic. Never more than 2 in use. |
| 21 | DC-AMA | PBX-AMA | 7 | 0 | 16.4861 | 16.4861 | P.01 | 26 | 30 | 46 | 0 | Ends Oct 5 |   | PRI. Moves to TG 204 on October 5. |
| 22 | DC-GRI | PBX-GRI | 12 | 0 | 10.325 | 10.325 | P.01 | 18 | 20 | 23 | 0 | Ends Oct 5 |   | PRI. Moves to TG 204 on October 5. |
| Action rule (VTS-07 section 7): add when the rounded need is above the present size. Reduce only when it is at least 10 sessions and at least 15% below. Otherwise leave it alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blocking is blocked attempts over all attempts in the busy hour, across the study period. TG 103 and TG 105 ran at their limits, so their loads are grossed up for blocked calls. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: SBC and access**

| SBC licenses and access circuits |   |   |   |   |   |
|---|---|---|---|---|---|
| VTS-07 section 8. All groups count, changed or not. Planning rate for G.711 is 90 kbps per call each way. EF is set in 5 Mbps steps and must stay at or under 33% of the circuit rate. |   |   |   |   |   |
| Planning rate (kbps per call) | 90 | EF limit, share of circuit | 0.33 |   |   |
| Fort Collins, SBC-FTC-01 |   | Circuit SRC-FTCL-ME-20418, 250 Mbps |   |   |   |
| TG | Name | Now | Mid-order: all adds in, no cuts yet | After the order |   |
| 101 | TF-CARE | 185 | 205 | 205 |   |
| 102 | TF-CREDIT | 60 | 60 | 45 |   |
| 103 | TF-PHARM | 40 | 60 | 60 |   |
| 104 | TF-WEB | 45 | 55 | 55 |   |
| 105 | ST-FRONT | 105 | 130 | 130 |   |
| 107 | ST-WEST | 100 | 100 | 100 |   |
| 108 | OB-CARE | 50 | 50 | 40 |   |
| 109 | DID-HQ | 70 | 70 | 70 |   |
| 110 | CONF | 60 | 60 | 25 |   |
| 111 | FAX-ALARM | 10 | 10 | 10 |   |
| 119 | E911-FTC | 10 | 10 | 10 |   |
| Total sessions |   | 735 | 810 | 750 | Fort Collins holds. No license or EF change. The adds fit even if they go in before the cuts, so the Fort Collins lines can be worked in any order. |
| SBC session license |   | 900 | 900 | 900 |   |
| License left |   | 165 | 90 | 150 |   |
| Voice load (Mbps) |   | 66.15 | 72.9 | 67.5 |   |
| EF set now (Mbps) |   | 75 | 75 | 75 |   |
| EF needed, next 5 Mbps step |   | 70 | 75 | 70 |   |
| Highest EF setting allowed (Mbps) |   | 80 | 80 | 80 |   |
| License check |   | OK | OK | OK |   |
| EF check at the present setting |   | OK | OK | OK |   |
| Omaha, SBC-OMA-01 |   | Circuit SRC-OMAH-ME-11763, 100 Mbps |   |   |   |
| TG | Name | Now | From Sep 21: Cimarron stores in | From Oct 5: DCs in |   |
| 201 | ST-PLAINS | 110 | 110 | 110 |   |
| 202 | ST-SOUTH | 100 | 130 | 130 |   |
| 203 | DID-OMA | 40 | 40 | 40 |   |
| 204 | DC-OMA | 0 | 0 | 35 |   |
| 219 | E911-OMA | 10 | 10 | 10 |   |
| Total sessions |   | 260 | 290 | 325 | Omaha license holds at 350. |
| SBC session license |   | 350 | 350 | 350 |   |
| License left |   | 90 | 60 | 25 | Omaha EF has to go from 25 to 30 Mbps. It is needed when TG 202 grows on September 21, two weeks before the DCs move. |
| Voice load (Mbps) |   | 23.4 | 26.1 | 29.25 |   |
| EF set now (Mbps) |   | 25 | 25 | 25 |   |
| EF needed, next 5 Mbps step |   | 25 | 30 | 30 | 30 Mbps is also the ceiling. The next step, 35, is over 33% of a 100 Mbps circuit. After this order only one more block of 5 sessions fits at Omaha. Past that, the circuit has to grow or some groups move to G.729. |
| Highest EF setting allowed (Mbps) |   | 30 | 30 | 30 |   |
| License check |   | OK | OK | OK |   |
| EF check at the present setting |   | OK | Raise EF to 30 | Raise EF to 30 |   |
| More sessions that fit at 30 Mbps EF |   | 73 | 43 | 8 |   |

**Sheet: Sizing**

| Sizing |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Base load to sessions. Blue figures are inputs from the fall adjustments sheet, the inventory and VTS-07. Design load = base load x (1 + adjustment) x stores after / stores now. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sessions needed = fewest sessions with Erlang B blocking at or under the grade of service (Erlang B sheet). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TG | Name | Base load (E) | Demand adjustment | Stores now | Stores joining | Load per store (E) | Design load (E) | Grade of service | Sessions needed | Rounded up to 5 | Blocking at sessions needed | Blocking at one fewer | Adjustment, effective date and source |
| 101 | TF-CARE | 151.523 | 0.1 |   |   |   | 166.675 | 0.001 | 202 | 205 | 0.0008 | 0.001 | +10% from Oct 1. Holiday catalog and delivery calls (Jerry Phillips) |
| 102 | TF-CREDIT | 25.7531 | 0 |   |   |   | 25.7531 | 0.001 | 42 | 45 | 0.0008 | 0.0014 | None |
| 103 | TF-PHARM | 34.2527 | 0.08 |   |   |   | 36.9929 | 0.001 | 56 | 60 | 0.0008 | 0.0012 | +8% from Sep 14. Fall vaccine and dewormer refills (Jerry Phillips) |
| 104 | TF-WEB | 29.2052 | 0.2 |   |   |   | 35.0462 | 0.001 | 54 | 55 | 0.0007 | 0.001 | +20% from Nov 1. Holiday web orders (Jerry Phillips) |
| 105 | ST-FRONT | 104.572 | 0.06 | 34 | 0 | 3.0757 | 110.847 | 0.01 | 129 | 130 | 0.0089 | 0.0105 | +6% from Oct 1. Fall and holiday store traffic (Keith Griffin) |
| 107 | ST-WEST | 75.4844 | 0.06 | 41 | 0 | 1.8411 | 80.0134 | 0.01 | 96 | 100 | 0.0094 | 0.0114 | +6% from Oct 1. Fall and holiday store traffic (Keith Griffin) |
| 108 | OB-CARE | 27.3497 | 0 |   |   |   | 27.3497 | 0.01 | 39 | 40 | 0.0072 | 0.0104 | None |
| 109 | DID-HQ | 49.846 | 0 |   |   |   | 49.846 | 0.01 | 64 | 65 | 0.0081 | 0.0104 | None |
| 110 | CONF | 14.8568 | 0 |   |   |   | 14.8568 | 0.01 | 24 | 25 | 0.0077 | 0.0125 | None |
| 111 | FAX-ALARM | 2.9144 | 0 |   |   |   | 2.9144 | 0.01 | 8 | 10 | 0.007 | 0.0194 | None |
| 201 | ST-PLAINS | 82.9884 | 0.06 | 44 | 0 | 1.8861 | 87.9677 | 0.01 | 105 | 105 | 0.0085 | 0.0103 | +6% from Oct 1. Fall and holiday store traffic (Keith Griffin) |
| 202 | ST-SOUTH | 80.9389 | 0.06 | 38 | 11 | 2.13 | 110.631 | 0.01 | 129 | 130 | 0.0086 | 0.0101 | +6% from Oct 1, and 11 Cimarron stores from Sep 21 (Keith Griffin) |
| 203 | DID-OMA | 26.0546 | 0 |   |   |   | 26.0546 | 0.01 | 37 | 40 | 0.0087 | 0.0125 | None |
| 204 | DC-OMA | 21.4583 | 0 |   |   |   | 21.4583 | 0.01 | 32 | 35 | 0.0075 | 0.0113 | New group Oct 5. No volume change expected (Darnell Thibodeaux) |
| 21 | DC-AMA | 16.4861 | 0 |   |   |   | 16.4861 | 0.01 | 26 | 30 | 0.0077 | 0.0122 | For information. Moves to TG 204 on Oct 5 |
| 22 | DC-GRI | 10.325 | 0 |   |   |   | 10.325 | 0.01 | 18 | 20 | 0.0092 | 0.0162 | For information. Moves to TG 204 on Oct 5 |
| Two DCs sized apart would need the sum of TG 21 and TG 22 above. They peak at different hours (07:00 and 12:00 Mountain), so the combined group needs fewer. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Erlang B**

| Erlang B table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blocking for each number of sessions at each design load. B(N, A) = POISSON(N, A, FALSE) / POISSON(N, A, TRUE), the closed form of Erlang B. Green = first row that meets the grade of service. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TG | 101 | 102 | 103 | 104 | 105 | 107 | 108 | 109 | 110 | 111 | 201 | 202 | 203 | 204 | 21 |
| Name | TF-CARE | TF-CREDIT | TF-PHARM | TF-WEB | ST-FRONT | ST-WEST | OB-CARE | DID-HQ | CONF | FAX-ALARM | ST-PLAINS | ST-SOUTH | DID-OMA | DC-OMA | DC-AMA |
| Design load (E) | 166.675 | 25.7531 | 36.9929 | 35.0462 | 110.847 | 80.0134 | 27.3497 | 49.846 | 14.8568 | 2.9144 | 87.9677 | 110.631 | 26.0546 | 21.4583 | 16.4861 |
| Grade of service | 0.001 | 0.001 | 0.001 | 0.001 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 |
| 1 | 0.994 | 0.9626 | 0.9737 | 0.9723 | 0.9911 | 0.9877 | 0.9647 | 0.9803 | 0.9369 | 0.7445 | 0.9888 | 0.991 | 0.963 | 0.9555 | 0.9428 |
| 2 | 0.9881 | 0.9253 | 0.9474 | 0.9446 | 0.9821 | 0.9753 | 0.9295 | 0.9607 | 0.8744 | 0.5204 | 0.9775 | 0.9821 | 0.9262 | 0.9111 | 0.886 |
| 3 | 0.9821 | 0.8882 | 0.9211 | 0.9169 | 0.9732 | 0.963 | 0.8945 | 0.941 | 0.8124 | 0.3358 | 0.9663 | 0.9731 | 0.8894 | 0.867 | 0.8296 |
| 4 | 0.9761 | 0.8512 | 0.8949 | 0.8893 | 0.9642 | 0.9506 | 0.8595 | 0.9214 | 0.7511 | 0.1966 | 0.9551 | 0.9642 | 0.8528 | 0.823 | 0.7737 |
| 5 | 0.9702 | 0.8143 | 0.8688 | 0.8618 | 0.9553 | 0.9383 | 0.8246 | 0.9018 | 0.6906 | 0.1028 | 0.9438 | 0.9552 | 0.8163 | 0.7794 | 0.7184 |
| 6 | 0.9642 | 0.7775 | 0.8427 | 0.8343 | 0.9464 | 0.926 | 0.7899 | 0.8822 | 0.631 | 0.0476 | 0.9326 | 0.9463 | 0.78 | 0.736 | 0.6637 |
| 7 | 0.9583 | 0.741 | 0.8166 | 0.8068 | 0.9374 | 0.9137 | 0.7553 | 0.8627 | 0.5725 | 0.0194 | 0.9214 | 0.9373 | 0.7438 | 0.6929 | 0.6099 |
| 8 | 0.9523 | 0.7046 | 0.7906 | 0.7795 | 0.9285 | 0.9014 | 0.7208 | 0.8431 | 0.5153 | 0.007 | 0.9102 | 0.9284 | 0.7078 | 0.6502 | 0.5569 |
| 9 | 0.9463 | 0.6685 | 0.7647 | 0.7522 | 0.9196 | 0.8891 | 0.6866 | 0.8236 | 0.4597 | 0.0023 | 0.899 | 0.9194 | 0.672 | 0.6079 | 0.505 |
| 10 | 0.9404 | 0.6326 | 0.7388 | 0.725 | 0.9107 | 0.8768 | 0.6525 | 0.8041 | 0.4058 | 0.0007 | 0.8877 | 0.9105 | 0.6365 | 0.566 | 0.4543 |
| 11 | 0.9344 | 0.5969 | 0.713 | 0.6979 | 0.9017 | 0.8645 | 0.6187 | 0.7847 | 0.354 | 0.0002 | 0.8765 | 0.9015 | 0.6012 | 0.5248 | 0.4051 |
| 12 | 0.9285 | 0.5616 | 0.6873 | 0.6709 | 0.8928 | 0.8522 | 0.5851 | 0.7652 | 0.3047 | 0 | 0.8653 | 0.8926 | 0.5662 | 0.4841 | 0.3575 |
| 13 | 0.9225 | 0.5266 | 0.6617 | 0.6439 | 0.8839 | 0.8399 | 0.5517 | 0.7458 | 0.2583 | 0 | 0.8541 | 0.8837 | 0.5316 | 0.4442 | 0.312 |
| 14 | 0.9165 | 0.4921 | 0.6362 | 0.6171 | 0.875 | 0.8276 | 0.5187 | 0.7264 | 0.2151 | 0 | 0.8429 | 0.8747 | 0.4973 | 0.405 | 0.2687 |
| 15 | 0.9106 | 0.4579 | 0.6107 | 0.5905 | 0.8661 | 0.8153 | 0.4861 | 0.7071 | 0.1757 | 0 | 0.8317 | 0.8658 | 0.4635 | 0.3669 | 0.228 |
| 16 | 0.9046 | 0.4243 | 0.5854 | 0.564 | 0.8571 | 0.803 | 0.4538 | 0.6878 | 0.1402 | 0 | 0.8206 | 0.8569 | 0.4301 | 0.3298 | 0.1902 |
| 17 | 0.8987 | 0.3913 | 0.5602 | 0.5376 | 0.8482 | 0.7908 | 0.422 | 0.6685 | 0.1092 | 0 | 0.8094 | 0.8479 | 0.3973 | 0.2939 | 0.1557 |
| 18 | 0.8927 | 0.3589 | 0.5352 | 0.5114 | 0.8393 | 0.7785 | 0.3907 | 0.6493 | 0.0827 | 0 | 0.7982 | 0.839 | 0.3651 | 0.2595 | 0.1248 |
| 19 | 0.8868 | 0.3273 | 0.5103 | 0.4854 | 0.8304 | 0.7663 | 0.36 | 0.6301 | 0.0607 | 0 | 0.787 | 0.8301 | 0.3336 | 0.2266 | 0.0977 |
| 20 | 0.8808 | 0.2965 | 0.4856 | 0.4596 | 0.8215 | 0.754 | 0.3299 | 0.611 | 0.0432 | 0 | 0.7759 | 0.8212 | 0.303 | 0.1956 | 0.0746 |
| 21 | 0.8749 | 0.2666 | 0.461 | 0.4341 | 0.8126 | 0.7418 | 0.3005 | 0.5919 | 0.0296 | 0 | 0.7647 | 0.8122 | 0.2732 | 0.1666 | 0.0553 |
| 22 | 0.8689 | 0.2379 | 0.4367 | 0.4088 | 0.8037 | 0.7296 | 0.272 | 0.5728 | 0.0196 | 0 | 0.7536 | 0.8033 | 0.2445 | 0.1398 | 0.0398 |
| 23 | 0.863 | 0.2103 | 0.4126 | 0.3838 | 0.7948 | 0.7174 | 0.2444 | 0.5539 | 0.0125 | 0 | 0.7424 | 0.7944 | 0.2169 | 0.1154 | 0.0277 |
| 24 | 0.857 | 0.1841 | 0.3887 | 0.3592 | 0.7859 | 0.7052 | 0.2178 | 0.535 | 0.0077 | 0 | 0.7313 | 0.7855 | 0.1906 | 0.0935 | 0.0187 |
| 25 | 0.851 | 0.1594 | 0.3652 | 0.3349 | 0.777 | 0.693 | 0.1924 | 0.5161 | 0.0045 | 0 | 0.7201 | 0.7766 | 0.1657 | 0.0743 | 0.0122 |
| 26 | 0.8451 | 0.1364 | 0.3419 | 0.311 | 0.7681 | 0.6808 | 0.1683 | 0.4974 | 0.0026 | 0 | 0.709 | 0.7677 | 0.1424 | 0.0578 | 0.0077 |
| 27 | 0.8391 | 0.1151 | 0.319 | 0.2876 | 0.7592 | 0.6686 | 0.1457 | 0.4787 | 0.0014 | 0 | 0.6979 | 0.7588 | 0.1208 | 0.0439 | 0.0047 |
| 28 | 0.8332 | 0.0957 | 0.2965 | 0.2647 | 0.7504 | 0.6564 | 0.1246 | 0.4601 | 0.0008 | 0 | 0.6868 | 0.7499 | 0.1011 | 0.0325 | 0.0027 |
| 29 | 0.8273 | 0.0784 | 0.2744 | 0.2424 | 0.7415 | 0.6443 | 0.1051 | 0.4416 | 0.0004 | 0 | 0.6757 | 0.741 | 0.0832 | 0.0235 | 0.0016 |
| 30 | 0.8213 | 0.063 | 0.2528 | 0.2206 | 0.7326 | 0.6321 | 0.0875 | 0.4232 | 0.0002 | 0 | 0.6646 | 0.7321 | 0.0674 | 0.0165 | 0.0009 |
| 31 | 0.8154 | 0.0498 | 0.2318 | 0.1996 | 0.7237 | 0.62 | 0.0716 | 0.4049 | 0.0001 | 0 | 0.6535 | 0.7232 | 0.0536 | 0.0113 | 0.0005 |
| 32 | 0.8094 | 0.0385 | 0.2113 | 0.1794 | 0.7149 | 0.6079 | 0.0577 | 0.3868 | 0 | 0 | 0.6424 | 0.7143 | 0.0418 | 0.0075 | 0.0002 |
| 33 | 0.8035 | 0.0292 | 0.1915 | 0.16 | 0.706 | 0.5958 | 0.0456 | 0.3688 | 0 | 0 | 0.6313 | 0.7054 | 0.032 | 0.0049 | 0.0001 |
| 34 | 0.7975 | 0.0216 | 0.1724 | 0.1416 | 0.6971 | 0.5837 | 0.0354 | 0.3509 | 0 | 0 | 0.6203 | 0.6965 | 0.0239 | 0.0031 | 0.0001 |
| 35 | 0.7916 | 0.0157 | 0.1542 | 0.1242 | 0.6883 | 0.5716 | 0.0269 | 0.3332 | 0 | 0 | 0.6092 | 0.6877 | 0.0175 | 0.0019 | 0 |
| 36 | 0.7856 | 0.0111 | 0.1368 | 0.1079 | 0.6794 | 0.5596 | 0.02 | 0.3157 | 0 | 0 | 0.5982 | 0.6788 | 0.0125 | 0.0011 | 0 |
| 37 | 0.7797 | 0.0077 | 0.1203 | 0.0927 | 0.6706 | 0.5475 | 0.0146 | 0.2984 | 0 | 0 | 0.5871 | 0.6699 | 0.0087 | 0.0006 | 0 |
| 38 | 0.7737 | 0.0052 | 0.1048 | 0.0788 | 0.6617 | 0.5355 | 0.0104 | 0.2813 | 0 | 0 | 0.5761 | 0.6611 | 0.0059 | 0.0004 | 0 |
| 39 | 0.7678 | 0.0034 | 0.0904 | 0.0661 | 0.6529 | 0.5235 | 0.0072 | 0.2645 | 0 | 0 | 0.5651 | 0.6522 | 0.004 | 0.0002 | 0 |
| 40 | 0.7619 | 0.0022 | 0.0772 | 0.0547 | 0.644 | 0.5115 | 0.0049 | 0.2479 | 0 | 0 | 0.5541 | 0.6433 | 0.0026 | 0.0001 | 0 |
| 41 | 0.7559 | 0.0014 | 0.0651 | 0.0447 | 0.6352 | 0.4996 | 0.0033 | 0.2316 | 0 | 0 | 0.5432 | 0.6345 | 0.0016 | 0.0001 | 0 |
| 42 | 0.75 | 0.0008 | 0.0542 | 0.036 | 0.6264 | 0.4876 | 0.0021 | 0.2156 | 0 | 0 | 0.5322 | 0.6257 | 0.001 | 0 | 0 |
| 43 | 0.7441 | 0.0005 | 0.0446 | 0.0285 | 0.6175 | 0.4757 | 0.0014 | 0.1999 | 0 | 0 | 0.5212 | 0.6168 | 0.0006 | 0 | 0 |
| 44 | 0.7381 | 0.0003 | 0.0361 | 0.0222 | 0.6087 | 0.4638 | 0.0008 | 0.1847 | 0 | 0 | 0.5103 | 0.608 | 0.0004 | 0 | 0 |
| 45 | 0.7322 | 0.0002 | 0.0288 | 0.017 | 0.5999 | 0.452 | 0.0005 | 0.1698 | 0 | 0 | 0.4994 | 0.5991 | 0.0002 | 0 | 0 |
| 46 | 0.7263 | 0.0001 | 0.0227 | 0.0128 | 0.5911 | 0.4401 | 0.0003 | 0.1554 | 0 | 0 | 0.4885 | 0.5903 | 0.0001 | 0 | 0 |
| 47 | 0.7203 | 0.0001 | 0.0175 | 0.0094 | 0.5823 | 0.4283 | 0.0002 | 0.1415 | 0 | 0 | 0.4776 | 0.5815 | 0.0001 | 0 | 0 |
| 48 | 0.7144 | 0 | 0.0133 | 0.0068 | 0.5735 | 0.4166 | 0.0001 | 0.1281 | 0 | 0 | 0.4668 | 0.5727 | 0 | 0 | 0 |
| 49 | 0.7085 | 0 | 0.01 | 0.0049 | 0.5647 | 0.4048 | 0.0001 | 0.1153 | 0 | 0 | 0.4559 | 0.5639 | 0 | 0 | 0 |
| 50 | 0.7025 | 0 | 0.0073 | 0.0034 | 0.5559 | 0.3932 | 0 | 0.1031 | 0 | 0 | 0.4451 | 0.5551 | 0 | 0 | 0 |
| 51 | 0.6966 | 0 | 0.0053 | 0.0023 | 0.5472 | 0.3815 | 0 | 0.0915 | 0 | 0 | 0.4343 | 0.5463 | 0 | 0 | 0 |
| 52 | 0.6907 | 0 | 0.0037 | 0.0016 | 0.5384 | 0.3699 | 0 | 0.0807 | 0 | 0 | 0.4235 | 0.5375 | 0 | 0 | 0 |
| 53 | 0.6847 | 0 | 0.0026 | 0.001 | 0.5296 | 0.3583 | 0 | 0.0705 | 0 | 0 | 0.4128 | 0.5287 | 0 | 0 | 0 |
| 54 | 0.6788 | 0 | 0.0018 | 0.0007 | 0.5209 | 0.3468 | 0 | 0.0611 | 0 | 0 | 0.4021 | 0.52 | 0 | 0 | 0 |

… (176 more rows and more columns in the original file)

**Sheet: Busy-hour days**

| Offered load in the busy hour, day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Erlangs. Green = the ten highest days, which set the base load. "out" = hour left out (Event log and exclusions). TG 103 is closed Sundays. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TG | 101 | 102 | 103 | 104 | 105 | 107 | 108 | 109 | 110 | 111 | 201 | 202 | 203 | 204 | 21 |
| Name | TF-CARE | TF-CREDIT | TF-PHARM | TF-WEB | ST-FRONT | ST-WEST | OB-CARE | DID-HQ | CONF | FAX-ALARM | ST-PLAINS | ST-SOUTH | DID-OMA | DC-OMA | DC-AMA |
| Busy hour | 10 | 10 | 9 | 19 | 10 | 10 | 10 | 10 | 10 | 13 | 9 | 9 | 9 | 7 | 7 |
| 2026-07-13 | 167.778 | 27.0536 | 35.3955 | 29.2332 | 92.7926 | 64.1869 | 27.0475 | 49.5942 | 8.0664 | 3.3906 | 78.9175 | 77.14 | 26.3517 | 21.8889 | 16.5 |
| 2026-07-14 | 140.024 | 24.4844 | 33.1481 | 26.3706 | 89.0731 | 66.5606 | 25.8625 | 48.0519 | 13.8633 | 2.5847 | 72.9275 | 63.7214 | 24.0553 | 17.2778 | 12.9167 |
| 2026-07-15 | 137.385 | 18.1917 | 33.3472 | 25.7131 | 82.4894 | 63.5117 | 26.9975 | 52.7183 | 13.3936 | 2.5808 | 71.4117 | 66.8392 | 25.4585 | 20.5 | 15.7222 |
| 2026-07-16 | 142.519 | 27.225 | 31.7459 | 24.86 | 90.232 | 64.8469 | 24.6894 | 46.2733 | 16.7192 | 2.1619 | 73.2303 | 62.8247 | 20.8889 | 20.3056 | 16.1944 |
| 2026-07-17 | 140.769 | 19.6725 | 29.8816 | 22.5644 | 95.6639 | 72.1544 | 24.8106 | 36.6431 | 10.5442 | 2.815 | 74.7928 | 76.3565 | 20.9431 | 19.5833 | 15.1389 |
| 2026-07-18 | 95.4514 | 19.8656 | 14.6383 | 23.9858 | 101.508 | 73.0269 | 7.1331 | 2.7786 | 0.0022 | 1.1986 | 95.8425 | 87.0855 | 1.3525 | 7.6111 | 6.1111 |
| 2026-07-19 | 63.8403 | 8.7339 | 0 | 30.9422 | 92.2993 | 58.9514 | 0 | 2.0078 | 0 | 0.6983 | 61.9108 | 68.3811 | 0.5436 | 2.5556 | 1.7222 |
| 2026-07-20 | 146.534 | 24.095 | 34.0661 | 26.6464 | 92.6745 | 66.7747 | 28.3394 | 47.2872 | 10.7122 | 2.9256 | 75.2922 | 74.4875 | 24.5406 | 21.8611 | 16.2778 |
| 2026-07-21 | 139.266 | 21.3781 | 34.6887 | 27.2683 | 87.0545 | 64.3125 | 24.6444 | 50.8236 | 8.2625 | 1.7653 | out | out | out | 18.5833 | 13.1944 |
| 2026-07-22 | 136.715 | 19.7883 | 29.1452 | 26.4331 | 84.734 | 68.7422 | 25.6489 | 48.0469 | 12.6967 | 2.6767 | 67.6131 | 63.1775 | 24.0522 | 21.8889 | 16.5556 |
| 2026-07-23 | 135.472 | 27.7931 | 28.5207 | 24.5086 | 85.382 | 62.9903 | 26.2617 | 49.7044 | 11.8289 | 2.8636 | 67.1764 | 66.8708 | 23.8661 | 19.9444 | 16.1667 |
| 2026-07-24 | 132.661 | 22.5831 | 32.09 | 25.3569 | 103.175 | 74.0291 | 22.6094 | 43.0756 | 6.2425 | 2.5814 | 76.5608 | 71.9353 | 22.8081 | 20.2778 | 15.9167 |
| 2026-07-25 | 99.4292 | 12.9008 | 16.3322 | 26.1828 | 114.759 | 84.3388 | 7.7311 | 2.3717 | 0.2244 | 1.7333 | 85.2324 | 89.6729 | 1.0625 | 7.0278 | 5.1111 |
| 2026-07-26 | 57.5742 | 10.6894 | 0 | 27.1442 | 86.3603 | 61.8161 | 0 | 1.5656 | 0 | 0.9683 | 72.1928 | 63.6692 | 1.4367 | 3.1667 | 2.5278 |
| 2026-07-27 | 163.04 | 24.3447 | 35.7458 | 27.3608 | 90.5167 | 67.68 | 25.4528 | 47.7139 | 7.1233 | 2.7903 | 74.2533 | 68.1089 | 26.7708 | 22 | 17.4722 |
| 2026-07-28 | 144.319 | 22.0825 | 32.8407 | 28.1236 | 84.9419 | 64.7 | 24.0897 | 49.6267 | 14.1428 | 2.7178 | 68.3428 | 67.2714 | 26.9842 | 19 | 15.2222 |
| 2026-07-29 | 136.482 | 23.4747 | 31.1028 | 23.8667 | 78.1158 | 56.6078 | 27.7006 | 45.5128 | 14.2275 | 1.885 | 70.75 | 69.1839 | 24.8617 | 20.5278 | 14.5 |
| 2026-07-30 | 135.132 | out | 28.8958 | 28.2606 | 82.9419 | 65.1475 | 21.0339 | 43.1911 | 9.4667 | 2.9197 | 67.615 | 67.4894 | 21.9881 | 18.9167 | 14.25 |
| 2026-07-31 | 143.536 | 23.2158 | 35.3944 | 29.5 | 94.648 | 58.0806 | 22.3417 | 38.7639 | 7.7119 | 2.8267 | 64.6558 | 74.0022 | 19.4442 | 15.7778 | 11.4722 |
| 2026-08-01 | 86.2758 | 14.0242 | 18.8383 | 31.0558 | 119.574 | 94.5235 | 8.0928 | 2.29 | 0 | 1.4253 | 90.8023 | 96.9762 | 0.8856 | 7.4722 | 5.3056 |
| 2026-08-02 | 63.9494 | 8.6347 | 0 | 29.9863 | 89.7721 | 61.4092 | 0 | 1.6675 | 0 | 0.6375 | 77.1969 | 73.4381 | 0.6006 | 2.5556 | 2.1667 |
| 2026-08-03 | 170.433 | 25.5306 | 35.4854 | 29.4928 | 98.3399 | 60.9367 | 23.8511 | 50.1043 | 12.0394 | 2.2478 | 70.3244 | 71.3914 | 26.8379 | 23.1389 | 17.8611 |
| 2026-08-04 | 153.218 | 26.2661 | 29.38 | 28.0964 | 102.568 | 57.125 | 24.5603 | 49.319 | 16.8317 | 2.5689 | 69.3042 | 62.1692 | 26.4906 | 20.4722 | 15.75 |
| 2026-08-05 | 135.248 | 22.3256 | 32.0103 | 26.0908 | 82.0994 | 65.3406 | 26.9658 | 50.4703 | 13.4531 | 3.1269 | 68.1667 | 66.7458 | 28.1953 | 21.6944 | 16.1667 |
| 2026-08-06 | 141.712 | 25.3517 | 28.9244 | 23.755 | 89.3699 | 65.38 | 28.9667 | 46.1508 | 21.2006 | 2.0408 | 65.6811 | 70.6531 | 22.1869 | 20.6111 | 15.5 |
| 2026-08-07 | 142.143 | 25.3872 | 32.4151 | 26.4961 | 100.429 | 72.5706 | 29.7067 | 42.2089 | 11.3586 | 2.7678 | 78.3697 | 67.7461 | 22.455 | 18.4444 | 13.0833 |
| 2026-08-08 | 94.3272 | 16.3611 | 15.7975 | 22.3036 | 115.058 | 81.0036 | 10.9175 | 2.0522 | 0 | 1.5275 | 96.8766 | 88.2945 | 1.6758 | 7.6944 | 6 |
| 2026-08-09 | 56.6406 | 9.375 | 0 | 23.1614 | 84.7314 | 65.8933 | 0 | 2.0569 | 0 | 0.9081 | 70.9881 | 61.8478 | 0.475 | 1.9722 | 1.4722 |
| Base load (E) | 151.523 | 25.7531 | 34.2527 | 29.2052 | 104.572 | 75.4844 | 27.3497 | 49.846 | 14.8568 | 2.9144 | 82.9884 | 80.9389 | 26.0546 | 21.4583 | 16.4861 |
| Attempts | 34133 | 6318 | 12392 | 9342 | 59300 | 44273 | 9123 | 17374 | 466 | 2846 | 45394 | 44757 | 8830 | 9337 | 7004 |
| Blocked | 93 | 0 | 303 | 8 | 4383 | 143 | 0 | 13 | 0 | 0 | 89 | 251 | 12 | 0 | 0 |
| Blocking | 0.0027 | 0 | 0.0245 | 0.0009 | 0.0739 | 0.0032 | 0 | 0.0007 | 0 | 0 | 0.002 | 0.0056 | 0.0014 | 0 | 0 |
| The ten days used, highest first: load, then date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | 101 | 102 | 103 | 104 | 105 | 107 | 108 | 109 | 110 | 111 | 201 | 202 | 203 | 204 | 21 |
| 1 | 170.433 | 27.7931 | 35.7458 | 31.0558 | 119.574 | 94.5235 | 29.7067 | 52.7183 | 21.2006 | 3.3906 | 96.8766 | 96.9762 | 28.1953 | 23.1389 | 17.8611 |
| 2 | 167.778 | 27.225 | 35.4854 | 30.9422 | 115.058 | 84.3388 | 28.9667 | 50.8236 | 16.8317 | 3.1269 | 95.8425 | 89.6729 | 26.9842 | 22 | 17.4722 |
| 3 | 163.04 | 27.0536 | 35.3955 | 29.9863 | 114.759 | 81.0036 | 28.3394 | 50.4703 | 16.7192 | 2.9256 | 90.8023 | 88.2945 | 26.8379 | 21.8889 | 16.5556 |
| 4 | 153.218 | 26.2661 | 35.3944 | 29.5 | 103.175 | 74.0291 | 27.7006 | 50.1043 | 14.2275 | 2.9197 | 85.2324 | 87.0855 | 26.7708 | 21.8889 | 16.5 |
| 5 | 146.534 | 25.5306 | 34.6887 | 29.4928 | 102.568 | 73.0269 | 27.0475 | 49.7044 | 14.1428 | 2.8636 | 78.9175 | 77.14 | 26.4906 | 21.8611 | 16.2778 |
| 6 | 144.319 | 25.3872 | 34.0661 | 29.2332 | 101.508 | 72.5706 | 26.9975 | 49.6267 | 13.8633 | 2.8267 | 78.3697 | 76.3565 | 26.3517 | 21.6944 | 16.1944 |
| 7 | 143.536 | 25.3517 | 33.3472 | 28.2606 | 100.429 | 72.1544 | 26.9658 | 49.5942 | 13.4531 | 2.815 | 77.1969 | 74.4875 | 25.4585 | 20.6111 | 16.1667 |
| 8 | 142.519 | 24.4844 | 33.1481 | 28.1236 | 98.3399 | 68.7422 | 26.2617 | 49.319 | 13.3936 | 2.7903 | 76.5608 | 74.0022 | 24.8617 | 20.5278 | 16.1667 |
| 9 | 142.143 | 24.3447 | 32.8407 | 28.0964 | 95.6639 | 67.68 | 25.8625 | 48.0519 | 12.6967 | 2.7678 | 75.2922 | 73.4381 | 24.5406 | 20.5 | 15.9167 |
| 10 | 141.712 | 24.095 | 32.4151 | 27.3608 | 94.648 | 66.7747 | 25.6489 | 48.0469 | 12.0394 | 2.7178 | 74.7928 | 71.9353 | 24.0553 | 20.4722 | 15.75 |
| Rank | 101 | 102 | 103 | 104 | 105 | 107 | 108 | 109 | 110 | 111 | 201 | 202 | 203 | 204 | 21 |
| 1 | 2026-08-03 | 2026-07-23 | 2026-07-27 | 2026-08-01 | 2026-08-01 | 2026-08-01 | 2026-08-07 | 2026-07-15 | 2026-08-06 | 2026-07-13 | 2026-08-08 | 2026-08-01 | 2026-08-05 | 2026-08-03 | 2026-08-03 |
| 2 | 2026-07-13 | 2026-07-16 | 2026-08-03 | 2026-07-19 | 2026-08-08 | 2026-07-25 | 2026-08-06 | 2026-07-21 | 2026-08-04 | 2026-08-05 | 2026-07-18 | 2026-07-25 | 2026-07-28 | 2026-07-27 | 2026-07-27 |
| 3 | 2026-07-27 | 2026-07-13 | 2026-07-13 | 2026-08-02 | 2026-07-25 | 2026-08-08 | 2026-07-20 | 2026-08-05 | 2026-07-16 | 2026-07-20 | 2026-08-01 | 2026-08-08 | 2026-08-03 | 2026-07-22 | 2026-07-22 |
| 4 | 2026-08-04 | 2026-08-04 | 2026-07-31 | 2026-07-31 | 2026-07-24 | 2026-07-24 | 2026-07-29 | 2026-08-03 | 2026-07-29 | 2026-07-30 | 2026-07-25 | 2026-07-18 | 2026-07-27 | 2026-07-13 | 2026-07-13 |
| 5 | 2026-07-20 | 2026-08-03 | 2026-07-21 | 2026-08-03 | 2026-08-04 | 2026-07-18 | 2026-07-13 | 2026-07-23 | 2026-07-28 | 2026-07-23 | 2026-07-13 | 2026-07-13 | 2026-08-04 | 2026-07-20 | 2026-07-20 |
| 6 | 2026-07-28 | 2026-08-07 | 2026-07-20 | 2026-07-13 | 2026-07-18 | 2026-08-07 | 2026-07-15 | 2026-07-28 | 2026-07-14 | 2026-07-31 | 2026-08-07 | 2026-07-17 | 2026-07-13 | 2026-08-05 | 2026-07-16 |
| 7 | 2026-07-31 | 2026-08-06 | 2026-07-15 | 2026-07-30 | 2026-08-07 | 2026-07-17 | 2026-08-05 | 2026-07-13 | 2026-08-05 | 2026-07-17 | 2026-08-02 | 2026-07-20 | 2026-07-15 | 2026-08-06 | 2026-08-05 |
| 8 | 2026-07-16 | 2026-07-14 | 2026-07-14 | 2026-07-28 | 2026-08-03 | 2026-07-22 | 2026-07-23 | 2026-08-04 | 2026-07-15 | 2026-07-27 | 2026-07-24 | 2026-07-31 | 2026-07-29 | 2026-07-29 | 2026-07-23 |
| 9 | 2026-08-07 | 2026-07-27 | 2026-07-28 | 2026-08-04 | 2026-07-17 | 2026-07-27 | 2026-07-14 | 2026-07-14 | 2026-07-22 | 2026-08-07 | 2026-07-20 | 2026-08-02 | 2026-07-20 | 2026-07-15 | 2026-07-24 |
| 10 | 2026-08-06 | 2026-07-20 | 2026-08-07 | 2026-07-27 | 2026-07-31 | 2026-07-20 | 2026-07-22 | 2026-07-22 | 2026-08-03 | 2026-07-28 | 2026-07-17 | 2026-07-24 | 2026-07-14 | 2026-08-04 | 2026-08-04 |

… (more columns in the original file)

**Sheet: Hour averages**

| Average offered load by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Erlangs, averaged over the days with a usable record, Mountain clock hours. The hour with the highest average (green) is the busy hour. All seven days count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TG | 101 | 102 | 103 | 104 | 105 | 107 | 108 | 109 | 110 | 111 | 201 | 202 | 203 | 204 | 21 |
| Name | TF-CARE | TF-CREDIT | TF-PHARM | TF-WEB | ST-FRONT | ST-WEST | OB-CARE | DID-HQ | CONF | FAX-ALARM | ST-PLAINS | ST-SOUTH | DID-OMA | DC-OMA | DC-AMA |
| 0 | 4.9204 | 0.9887 | 0 | 2.6228 | 0 | 0 | 0.8655 | 0 | 0 | 0.3771 | 0 | 0 | 0 | 0.5407 | 0.5407 |
| 1 | 4.1445 | 0.5526 | 0 | 1.7311 | 0 | 0 | 0.562 | 0 | 0 | 0.2991 | 0 | 0 | 0 | 0.6111 | 0.6111 |
| 2 | 2.733 | 0.4397 | 0 | 1.2835 | 0 | 0 | 0.464 | 0 | 0 | 0.3164 | 0 | 0 | 0 | 1.1062 | 1.1062 |
| 3 | 2.5379 | 0.4134 | 0 | 1.2135 | 0 | 0 | 0.3409 | 0 | 0 | 0.3136 | 0 | 0 | 0 | 2.3651 | 2.3651 |
| 4 | 3.8003 | 0.5278 | 0 | 1.3911 | 0 | 0 | 0.5269 | 0 | 0 | 0.3104 | 0 | 0 | 0 | 5.7331 | 4.8909 |
| 5 | 8.6332 | 1.2997 | 1.0352 | 2.5527 | 2.7626 | 2.0263 | 1.2776 | 0.8906 | 0 | 0.3556 | 5.763 | 5.6974 | 1.3204 | 9.2361 | 7.4802 |
| 6 | 33.834 | 5.0322 | 7.0857 | 5.2402 | 14.3826 | 10.5236 | 5.1575 | 3.9338 | 0.5487 | 1.7502 | 25.5693 | 24.4577 | 6.5351 | 13.6349 | 10.5565 |
| 7 | 66.2651 | 10.7749 | 16.4269 | 9.6183 | 44.353 | 31.8455 | 9.9657 | 13.9131 | 2.7063 | 1.7365 | 48.4271 | 46.6465 | 13.4216 | 15.8125 | 12.0099 |
| 8 | 97.2523 | 15.9397 | 22.8196 | 13.5411 | 68.3943 | 49.2617 | 15.0733 | 26.2211 | 5.2381 | 1.757 | 63.8294 | 61.9115 | 16.0975 | 14.7123 | 10.0476 |
| 9 | 114.267 | 19.3362 | 25.3511 | 16.6753 | 82.5223 | 60.223 | 17.8396 | 31.3831 | 7.5402 | 1.7311 | 74.3121 | 71.7585 | 17.3041 | 13.251 | 8.1716 |
| 10 | 125.067 | 20.401 | 23.9953 | 19.5621 | 93.2609 | 67.2372 | 19.4805 | 34.0025 | 8.5754 | 1.7517 | 70.1447 | 66.8321 | 14.9208 | 11.746 | 6.8095 |
| 11 | 119.791 | 19.5446 | 20.8744 | 20.9874 | 86.1498 | 64.1866 | 18.1808 | 28.988 | 5.5625 | 1.598 | 63.3618 | 61.5712 | 11.0468 | 11.6756 | 6.2669 |
| 12 | 110.687 | 17.5306 | 19.2068 | 22.1831 | 77.9556 | 56.2578 | 16.7374 | 20.9065 | 3.8164 | 1.7335 | 62.3828 | 60.5013 | 14.2391 | 14.3671 | 6.9067 |
| 13 | 110.962 | 18.2713 | 19.9054 | 23.3809 | 76.625 | 55.5233 | 17.1455 | 28.3359 | 5.7459 | 2.1905 | 63.3428 | 61.3187 | 15.8522 | 13.7679 | 6.6071 |
| 14 | 109.85 | 18.186 | 20.4937 | 24.0938 | 77.9951 | 57.1943 | 17.2618 | 29.9807 | 6.2219 | 1.7525 | 63.5357 | 62.5644 | 14.2356 | 10.9484 | 5.4921 |
| 15 | 104.331 | 17.426 | 19.471 | 23.7451 | 81.7029 | 59.6032 | 15.3341 | 26.5888 | 4.7915 | 1.6981 | 62.8277 | 62.5021 | 8.9919 | 7.873 | 4.0109 |
| 16 | 89.4813 | 14.9939 | 15.8372 | 23.0399 | 79.8022 | 57.5761 | 13.6114 | 16.8651 | 2.6934 | 1.8043 | 50.5617 | 48.448 | 3.3049 | 4.3938 | 2.499 |
| 17 | 68.5077 | 11.2405 | 9.0879 | 23.6856 | 63.6365 | 46.8385 | 10.2264 | 6.7939 | 0.9714 | 1.9312 | 32.1947 | 31.4671 | 1.281 | 3.1905 | 2.0278 |
| 18 | 51.2549 | 7.9274 | 2.7645 | 25.048 | 40.7435 | 28.5807 | 7.4853 | 2.6453 | 0.1854 | 1.7425 | 15.9194 | 15.2818 | 0.5774 | 2.5268 | 1.6448 |
| 19 | 35.0709 | 5.8563 | 0.1341 | 26.5986 | 19.2886 | 14.1026 | 5.4387 | 1.4781 | 0.029 | 0.3903 | 4.1152 | 3.9981 | 0.0602 | 2.0516 | 1.2798 |
| 20 | 23.9867 | 3.5081 | 0 | 24.6397 | 5.3382 | 3.7696 | 3.679 | 0.7385 | 0 | 0.3364 | 0.1573 | 0.1572 | 0 | 1.5407 | 1.0605 |
| 21 | 13.7947 | 2.2 | 0 | 16.5777 | 0.2093 | 0.1159 | 2.1835 | 0.0203 | 0 | 0.3145 | 0 | 0 | 0 | 1.0804 | 0.7688 |
| 22 | 8.1519 | 1.3295 | 0 | 10.1478 | 0 | 0 | 1.232 | 0 | 0 | 0.3291 | 0 | 0 | 0 | 0.6736 | 0.6607 |
| 23 | 6.113 | 1.0638 | 0 | 5.5095 | 0 | 0 | 0.8692 | 0 | 0 | 0.3262 | 0 | 0 | 0 | 0.4146 | 0.4146 |
| Highest | 125.067 | 20.401 | 25.3511 | 26.5986 | 93.2609 | 67.2372 | 19.4805 | 34.0025 | 8.5754 | 2.1905 | 74.3121 | 71.7585 | 17.3041 | 15.8125 | 12.0099 |
| Busy hour | 10 | 10 | 9 | 19 | 10 | 10 | 10 | 10 | 10 | 13 | 9 | 9 | 9 | 7 | 7 |

… (more columns in the original file)

**Sheet: Event log and exclusions**

| Event log and exclusions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All 16 events in the NOC log and what the study did with each. Times are Mountain. VTS-07 section 2: leave out hours touched by an outage or by false traffic, keep high days that were real demand. |   |   |   |   |   |   |   |
| Ticket | Start | End | Where | TG affected (log) | What happened | Treatment | Why |
| NOC-48102 | 2026-07-13 07:40 | 2026-07-13 09:05 | Store 112 Scottsbluff | None | Store LAN switch failed, phones down at one store. Switch swapped. | Kept | One store, no trunk outage |
| NOC-48117 | 2026-07-14 13:20 | 2026-07-14 13:55 | Omaha office | None | One-way audio on 6 desk phones. Reseated PoE switch uplink. | Kept | Desk phones only |
| NOC-48131 | 2026-07-16 22:00 | 2026-07-16 23:30 | SBC-FTC-01 | None | TLS certificate renewal on standby unit. No failover, no calls dropped. | Kept | Standby unit, no effect on calls |
| NOC-48150 | 2026-07-18 10:10 | 2026-07-18 14:30 | TG 105 | 105 | Stores report fast busy on outbound, Saturday peak. Group at its limit of 90. Q2 increase already on order with Sandreed. | Kept | Real demand. Blocked calls are grossed up |
| NOC-48163 | 2026-07-20 09:15 | 2026-07-20 11:00 | TG 103 | 103 | Rx desk supervisor reports callers getting busy signal, Monday morning. Group at its limit of 40. Sent to Voice Services. | Kept | Real demand. Blocked calls are grossed up |
| NOC-48171 | 2026-07-21 08:50 | 2026-07-21 11:25 | SBC-OMA-01 access circuit | 201, 202, 203, 219 | Fiber cut by road crew in Sarpy County. All Omaha SIP trunks down. Stores used cell phones. Sandreed ticket 7719043. | Left out: 08:00 to 11:00 on TG 201, 202, 203, 219 | Circuit outage. Every clock hour it touched is out |
| NOC-48180 | 2026-07-22 14:00 | 2026-07-22 16:00 | Stats collector | All SBC groups | Collector host patched and rebooted. No hourly records for 14:00 and 15:00. Calls not affected. | No data: 14:00 and 15:00, all SBC groups | No records in the export. Treated as missing, not zero. The PBX measurements are not affected |
| NOC-48196 | 2026-07-24 16:45 | 2026-07-24 18:10 | Store 087 Twin Falls | None | Store WAN on LTE backup. | Kept | One store, no trunk outage |
| NOC-48203 | 2026-07-26 02:00 | 2026-07-26 03:15 | SBC-FTC-01 | None | Planned firmware update with failover. About 40 test calls on TG 109. | Left out: 02:00 and 03:00 on TG 109 | Test calls. Off-peak, so no effect on the size |
| NOC-48211 | 2026-07-27 05:00 | 2026-07-27 05:20 | TG 105 | 105 | Sandreed order SO-60822 complete. Limit raised from 90 to 105 on both ends. | Kept | Limit change, not an outage. Blocking is measured against the limit in force each hour |
| NOC-48219 | 2026-07-28 11:30 | 2026-07-28 12:15 | Grand Island DC | None | Dock paging speaker out. Amplifier fuse. | Kept | Not a trunk event |
| NOC-48234 | 2026-07-30 09:12 | 2026-07-30 12:40 | TG 102 | 102 | Robocall flood on the credit card line. Thousands of calls from spoofed numbers sitting in the IVR, group full. Sandreed blocked the source at 12:40. | Left out: 09:00 to 12:00 on TG 102 | Robocall flood, not real demand |
| NOC-48246 | 2026-08-01 08:00 | 2026-08-02 18:00 | All stores | 105, 107, 201, 202 | FYI only. Ranch Days sale weekend, store phones busy. No faults. | Kept | Sale weekend, real demand |
| NOC-48259 | 2026-08-04 07:30 | 2026-08-04 17:00 | TG 105 | 105 | FYI only. Hail along the Front Range Monday night. Heavy calls to stores for tarps, panels and stock tanks. No faults. | Kept | Weather, real demand |
| NOC-48266 | 2026-08-05 15:10 | 2026-08-05 15:50 | Amarillo DC | None | D-channel bounced on PRI 2 for a few seconds. Carrier found nothing. Closed. | Kept | A few seconds on one PRI, at 15:00 Mountain. Not the busy hour, so leaving it out would not change TG 204 |
| NOC-48274 | 2026-08-07 12:05 | 2026-08-07 13:00 | Store 141 Guymon | None | ATA for alarm panel replaced. | Kept | One ATA |
| Hours left out (the Use column on the SBC traffic sheet reads this table) |   |   |   |   |   |   |   |
| TG | Date | First hour | Last hour | Ticket |   |   |   |
| 201 | 2026-07-21 | 8 | 11 | NOC-48171 |   |   |   |
| 202 | 2026-07-21 | 8 | 11 | NOC-48171 |   |   |   |
| 203 | 2026-07-21 | 8 | 11 | NOC-48171 |   |   |   |
| 219 | 2026-07-21 | 8 | 11 | NOC-48171 |   |   |   |
| 102 | 2026-07-30 | 9 | 12 | NOC-48234 |   |   |   |
| 109 | 2026-07-26 | 2 | 3 | NOC-48203 |   |   |   |
| Study period |   |   |   |   |   |   |   |
| First day | 2026-07-13 |   |   |   |   |   |   |
| Last day | 2026-08-09 |   |   |   |   |   |   |

**Sheet: SBC traffic**

| SBC traffic, hourly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every record in sbc\_tg\_hourly\_20260713-20260809.csv. Columns A to K are from the file, L to P are worked out here. Erlangs use seizure seconds (seiz\_sec), not conversation time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mountain time = UTC less 6 hours. Carried E = seiz\_sec / 3600. Offered E = carried / (1 - blocked / attempts). Use = 0 where the hour is left out (Event log and exclusions). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSV line | interval\_start\_utc | SBC | TG | Name | att\_in | att\_out | blocked\_cap | seiz\_sec | peak\_conc | cac\_limit | Date (Mountain) | Hour (Mountain) | Use | Carried E | Offered E |
| 2 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 49 | 0 | 0 | 10124 | 8 | 185 | 2026-07-13 | 0 | 1 | 2.8122 | 2.8122 |
| 3 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 15 | 0 | 0 | 4447 | 4 | 60 | 2026-07-13 | 0 | 1 | 1.2353 | 1.2353 |
| 4 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 5 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 34 | 0 | 0 | 9910 | 6 | 45 | 2026-07-13 | 0 | 1 | 2.7528 | 2.7528 |
| 6 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 90 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 7 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 8 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 6 | 0 | 1658 | 3 | 50 | 2026-07-13 | 0 | 1 | 0.4606 | 0.4606 |
| 9 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 70 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 10 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 60 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 11 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 9 | 10 | 0 | 1502 | 3 | 10 | 2026-07-13 | 0 | 1 | 0.4172 | 0.4172 |
| 12 | 2026-07-13T06:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 13 | 2026-07-13T06:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 110 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 14 | 2026-07-13T06:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 15 | 2026-07-13T06:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 16 | 2026-07-13T06:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 0 | 1 | 0 | 0 |
| 17 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 39 | 0 | 0 | 15067 | 11 | 185 | 2026-07-13 | 1 | 1 | 4.1853 | 4.1853 |
| 18 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 10 | 0 | 0 | 2964 | 2 | 60 | 2026-07-13 | 1 | 1 | 0.8233 | 0.8233 |
| 19 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 20 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 22 | 0 | 0 | 8034 | 6 | 45 | 2026-07-13 | 1 | 1 | 2.2317 | 2.2317 |
| 21 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 90 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 22 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 23 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 12 | 0 | 1843 | 3 | 50 | 2026-07-13 | 1 | 1 | 0.5119 | 0.5119 |
| 24 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 70 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 25 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 60 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 26 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 8 | 14 | 0 | 1381 | 2 | 10 | 2026-07-13 | 1 | 1 | 0.3836 | 0.3836 |
| 27 | 2026-07-13T07:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 1 | 0 | 441 | 1 | 10 | 2026-07-13 | 1 | 1 | 0.1225 | 0.1225 |
| 28 | 2026-07-13T07:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 110 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 29 | 2026-07-13T07:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 30 | 2026-07-13T07:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 31 | 2026-07-13T07:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 1 | 1 | 0 | 0 |
| 32 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 31 | 0 | 0 | 10512 | 5 | 185 | 2026-07-13 | 2 | 1 | 2.92 | 2.92 |
| 33 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 5 | 0 | 0 | 1790 | 4 | 60 | 2026-07-13 | 2 | 1 | 0.4972 | 0.4972 |
| 34 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 35 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 14 | 0 | 0 | 6438 | 5 | 45 | 2026-07-13 | 2 | 1 | 1.7883 | 1.7883 |
| 36 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 90 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 37 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 38 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 6 | 0 | 1973 | 2 | 50 | 2026-07-13 | 2 | 1 | 0.5481 | 0.5481 |
| 39 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 70 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 40 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 60 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 41 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 6 | 9 | 0 | 1545 | 2 | 10 | 2026-07-13 | 2 | 1 | 0.4292 | 0.4292 |
| 42 | 2026-07-13T08:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 43 | 2026-07-13T08:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 110 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 44 | 2026-07-13T08:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 45 | 2026-07-13T08:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 46 | 2026-07-13T08:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 2 | 1 | 0 | 0 |
| 47 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 26 | 0 | 0 | 10230 | 7 | 185 | 2026-07-13 | 3 | 1 | 2.8417 | 2.8417 |
| 48 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 6 | 0 | 0 | 1399 | 2 | 60 | 2026-07-13 | 3 | 1 | 0.3886 | 0.3886 |
| 49 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 40 | 2026-07-13 | 3 | 1 | 0 | 0 |
| 50 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 14 | 0 | 0 | 2845 | 3 | 45 | 2026-07-13 | 3 | 1 | 0.7903 | 0.7903 |
| 51 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 90 | 2026-07-13 | 3 | 1 | 0 | 0 |
| 52 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 100 | 2026-07-13 | 3 | 1 | 0 | 0 |
| 53 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 7 | 0 | 1231 | 2 | 50 | 2026-07-13 | 3 | 1 | 0.3419 | 0.3419 |
| 54 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 70 | 2026-07-13 | 3 | 1 | 0 | 0 |
| 55 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 60 | 2026-07-13 | 3 | 1 | 0 | 0 |
| 56 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 7 | 9 | 0 | 1127 | 2 | 10 | 2026-07-13 | 3 | 1 | 0.3131 | 0.3131 |
| 57 | 2026-07-13T09:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 10 | 2026-07-13 | 3 | 1 | 0 | 0 |

… (9,994 more rows in the original file)

**Sheet: DC PRI traffic**

| DC PRI traffic, hourly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PBX-AMA (TG 21) and PBX-GRI (TG 22) measurements, side by side. Columns A to J are from the file, K to R are worked out here. PBX clocks run on Central time: Mountain = Central less 1 hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Erlangs = CCS / 36. No calls were blocked on either PBX. The two loads are added hour by hour before the busy hour is found (VTS-07 section 4). The first row falls on July 12 Mountain, outside the study period. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date (Central) | Hour (Central) | AMA in | AMA out | AMA CCS | AMA blocked | GRI in | GRI out | GRI CCS | GRI blocked | Date (Mountain) | Hour (Mountain) | Use | TG 21 offered E | TG 22 offered E | TG 204 offered E |
| 2026-07-13 | 0 | 7 | 9 | 48 | 0 | 0 | 0 | 0 | 0 | 2026-07-12 | 23 | 0 | 1.3333 | 0 | 1.3333 |
| 2026-07-13 | 1 | 7 | 4 | 15 | 0 | 0 | 0 | 0 | 0 | 2026-07-13 | 0 | 1 | 0.4167 | 0 | 0.4167 |
| 2026-07-13 | 2 | 6 | 2 | 20 | 0 | 0 | 0 | 0 | 0 | 2026-07-13 | 1 | 1 | 0.5556 | 0 | 0.5556 |
| 2026-07-13 | 3 | 18 | 16 | 74 | 0 | 0 | 0 | 0 | 0 | 2026-07-13 | 2 | 1 | 2.0556 | 0 | 2.0556 |
| 2026-07-13 | 4 | 31 | 20 | 76 | 0 | 0 | 0 | 0 | 0 | 2026-07-13 | 3 | 1 | 2.1111 | 0 | 2.1111 |
| 2026-07-13 | 5 | 96 | 52 | 237 | 0 | 15 | 10 | 35 | 0 | 2026-07-13 | 4 | 1 | 6.5833 | 0.9722 | 7.5556 |
| 2026-07-13 | 6 | 129 | 82 | 376 | 0 | 38 | 18 | 90 | 0 | 2026-07-13 | 5 | 1 | 10.4444 | 2.5 | 12.9444 |
| 2026-07-13 | 7 | 194 | 107 | 528 | 0 | 42 | 25 | 127 | 0 | 2026-07-13 | 6 | 1 | 14.6667 | 3.5278 | 18.1944 |
| 2026-07-13 | 8 | 211 | 108 | 594 | 0 | 64 | 44 | 194 | 0 | 2026-07-13 | 7 | 1 | 16.5 | 5.3889 | 21.8889 |
| 2026-07-13 | 9 | 147 | 112 | 483 | 0 | 92 | 62 | 249 | 0 | 2026-07-13 | 8 | 1 | 13.4167 | 6.9167 | 20.3333 |
| 2026-07-13 | 10 | 125 | 82 | 387 | 0 | 79 | 48 | 218 | 0 | 2026-07-13 | 9 | 1 | 10.75 | 6.0556 | 16.8056 |
| 2026-07-13 | 11 | 115 | 56 | 290 | 0 | 87 | 59 | 245 | 0 | 2026-07-13 | 10 | 1 | 8.0556 | 6.8056 | 14.8611 |
| 2026-07-13 | 12 | 121 | 66 | 339 | 0 | 92 | 62 | 271 | 0 | 2026-07-13 | 11 | 1 | 9.4167 | 7.5278 | 16.9444 |
| 2026-07-13 | 13 | 121 | 81 | 350 | 0 | 136 | 92 | 371 | 0 | 2026-07-13 | 12 | 1 | 9.7222 | 10.3056 | 20.0278 |
| 2026-07-13 | 14 | 125 | 67 | 311 | 0 | 124 | 76 | 357 | 0 | 2026-07-13 | 13 | 1 | 8.6389 | 9.9167 | 18.5556 |
| 2026-07-13 | 15 | 91 | 48 | 295 | 0 | 95 | 54 | 290 | 0 | 2026-07-13 | 14 | 1 | 8.1944 | 8.0556 | 16.25 |
| 2026-07-13 | 16 | 74 | 49 | 261 | 0 | 63 | 52 | 190 | 0 | 2026-07-13 | 15 | 1 | 7.25 | 5.2778 | 12.5278 |
| 2026-07-13 | 17 | 49 | 29 | 154 | 0 | 31 | 16 | 96 | 0 | 2026-07-13 | 16 | 1 | 4.2778 | 2.6667 | 6.9444 |
| 2026-07-13 | 18 | 26 | 29 | 103 | 0 | 13 | 9 | 34 | 0 | 2026-07-13 | 17 | 1 | 2.8611 | 0.9444 | 3.8056 |
| 2026-07-13 | 19 | 23 | 14 | 68 | 0 | 12 | 7 | 39 | 0 | 2026-07-13 | 18 | 1 | 1.8889 | 1.0833 | 2.9722 |
| 2026-07-13 | 20 | 20 | 16 | 55 | 0 | 13 | 7 | 33 | 0 | 2026-07-13 | 19 | 1 | 1.5278 | 0.9167 | 2.4444 |
| 2026-07-13 | 21 | 15 | 11 | 46 | 0 | 11 | 5 | 32 | 0 | 2026-07-13 | 20 | 1 | 1.2778 | 0.8889 | 2.1667 |
| 2026-07-13 | 22 | 13 | 8 | 42 | 0 | 7 | 1 | 23 | 0 | 2026-07-13 | 21 | 1 | 1.1667 | 0.6389 | 1.8056 |
| 2026-07-13 | 23 | 12 | 6 | 20 | 0 | 0 | 0 | 3 | 0 | 2026-07-13 | 22 | 1 | 0.5556 | 0.0833 | 0.6389 |
| 2026-07-14 | 0 | 11 | 4 | 29 | 0 | 0 | 0 | 0 | 0 | 2026-07-13 | 23 | 1 | 0.8056 | 0 | 0.8056 |
| 2026-07-14 | 1 | 8 | 6 | 44 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 0 | 1 | 1.2222 | 0 | 1.2222 |
| 2026-07-14 | 2 | 10 | 9 | 34 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 1 | 1 | 0.9444 | 0 | 0.9444 |
| 2026-07-14 | 3 | 23 | 12 | 65 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 2 | 1 | 1.8056 | 0 | 1.8056 |
| 2026-07-14 | 4 | 36 | 20 | 90 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 3 | 1 | 2.5 | 0 | 2.5 |
| 2026-07-14 | 5 | 77 | 36 | 168 | 0 | 7 | 8 | 25 | 0 | 2026-07-14 | 4 | 1 | 4.6667 | 0.6944 | 5.3611 |
| 2026-07-14 | 6 | 125 | 77 | 316 | 0 | 32 | 32 | 94 | 0 | 2026-07-14 | 5 | 1 | 8.7778 | 2.6111 | 11.3889 |
| 2026-07-14 | 7 | 174 | 91 | 437 | 0 | 45 | 20 | 137 | 0 | 2026-07-14 | 6 | 1 | 12.1389 | 3.8056 | 15.9444 |
| 2026-07-14 | 8 | 193 | 105 | 465 | 0 | 53 | 38 | 157 | 0 | 2026-07-14 | 7 | 1 | 12.9167 | 4.3611 | 17.2778 |
| 2026-07-14 | 9 | 178 | 99 | 490 | 0 | 65 | 51 | 181 | 0 | 2026-07-14 | 8 | 1 | 13.6111 | 5.0278 | 18.6389 |
| 2026-07-14 | 10 | 105 | 71 | 313 | 0 | 71 | 52 | 180 | 0 | 2026-07-14 | 9 | 1 | 8.6944 | 5 | 13.6944 |
| 2026-07-14 | 11 | 119 | 70 | 334 | 0 | 60 | 50 | 194 | 0 | 2026-07-14 | 10 | 1 | 9.2778 | 5.3889 | 14.6667 |
| 2026-07-14 | 12 | 99 | 60 | 255 | 0 | 105 | 57 | 271 | 0 | 2026-07-14 | 11 | 1 | 7.0833 | 7.5278 | 14.6111 |
| 2026-07-14 | 13 | 120 | 66 | 371 | 0 | 97 | 81 | 281 | 0 | 2026-07-14 | 12 | 1 | 10.3056 | 7.8056 | 18.1111 |
| 2026-07-14 | 14 | 109 | 51 | 267 | 0 | 91 | 68 | 239 | 0 | 2026-07-14 | 13 | 1 | 7.4167 | 6.6389 | 14.0556 |
| 2026-07-14 | 15 | 82 | 60 | 247 | 0 | 104 | 61 | 253 | 0 | 2026-07-14 | 14 | 1 | 6.8611 | 7.0278 | 13.8889 |
| 2026-07-14 | 16 | 67 | 33 | 158 | 0 | 55 | 38 | 171 | 0 | 2026-07-14 | 15 | 1 | 4.3889 | 4.75 | 9.1389 |
| 2026-07-14 | 17 | 37 | 17 | 87 | 0 | 34 | 25 | 107 | 0 | 2026-07-14 | 16 | 1 | 2.4167 | 2.9722 | 5.3889 |
| 2026-07-14 | 18 | 44 | 22 | 114 | 0 | 17 | 9 | 47 | 0 | 2026-07-14 | 17 | 1 | 3.1667 | 1.3056 | 4.4722 |
| 2026-07-14 | 19 | 26 | 23 | 83 | 0 | 20 | 9 | 44 | 0 | 2026-07-14 | 18 | 1 | 2.3056 | 1.2222 | 3.5278 |
| 2026-07-14 | 20 | 20 | 13 | 68 | 0 | 11 | 9 | 26 | 0 | 2026-07-14 | 19 | 1 | 1.8889 | 0.7222 | 2.6111 |
| 2026-07-14 | 21 | 17 | 12 | 74 | 0 | 7 | 6 | 29 | 0 | 2026-07-14 | 20 | 1 | 2.0556 | 0.8056 | 2.8611 |
| 2026-07-14 | 22 | 13 | 10 | 32 | 0 | 5 | 3 | 8 | 0 | 2026-07-14 | 21 | 1 | 0.8889 | 0.2222 | 1.1111 |
| 2026-07-14 | 23 | 6 | 6 | 23 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 22 | 1 | 0.6389 | 0 | 0.6389 |
| 2026-07-15 | 0 | 6 | 3 | 6 | 0 | 0 | 0 | 0 | 0 | 2026-07-14 | 23 | 1 | 0.1667 | 0 | 0.1667 |
| 2026-07-15 | 1 | 6 | 3 | 15 | 0 | 0 | 0 | 0 | 0 | 2026-07-15 | 0 | 1 | 0.4167 | 0 | 0.4167 |
| 2026-07-15 | 2 | 8 | 6 | 21 | 0 | 0 | 0 | 0 | 0 | 2026-07-15 | 1 | 1 | 0.5833 | 0 | 0.5833 |
| 2026-07-15 | 3 | 15 | 9 | 46 | 0 | 0 | 0 | 0 | 0 | 2026-07-15 | 2 | 1 | 1.2778 | 0 | 1.2778 |
| 2026-07-15 | 4 | 58 | 18 | 127 | 0 | 0 | 0 | 0 | 0 | 2026-07-15 | 3 | 1 | 3.5278 | 0 | 3.5278 |
| 2026-07-15 | 5 | 62 | 51 | 190 | 0 | 18 | 5 | 37 | 0 | 2026-07-15 | 4 | 1 | 5.2778 | 1.0278 | 6.3056 |
| 2026-07-15 | 6 | 136 | 63 | 327 | 0 | 24 | 17 | 89 | 0 | 2026-07-15 | 5 | 1 | 9.0833 | 2.4722 | 11.5556 |
| 2026-07-15 | 7 | 185 | 95 | 467 | 0 | 49 | 40 | 153 | 0 | 2026-07-15 | 6 | 1 | 12.9722 | 4.25 | 17.2222 |

… (616 more rows and more columns in the original file)
