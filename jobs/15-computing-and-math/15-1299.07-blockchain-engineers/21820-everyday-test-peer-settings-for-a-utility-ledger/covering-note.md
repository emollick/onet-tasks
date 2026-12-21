**Subject:** RE: FW: Peer settings for January, what do we have for the board?

Hi Alejandra,

The report (WR-TR-031), the workbook and the zip of run files are ready. I ran the full matrix of 36 runs, after first matching Reggie's reference figures. **The recommendation is profile B**, the only one that met all six criteria with the new nodes on.

| Worst of three runs | A (today) | B | C (vendor default) |
|---|---|---|---|
| Tri-Cities rejoins after a cut (limit 120 s) | Never | 31 s | 31 s |
| Busiest LTE line, 30 days (limit 40 GB) | 34.0 GB | 37.0 GB | 48.7 GB |
| All six criteria met | No | **Yes** | No |

- **For Olga:** in the simulation, Tri-Cities caught up by itself under B, with no restarts. I also tried a 52-minute cut like October's, and the slowest run took 82 seconds. Until the January 12 push, a region cut would still mean restarting nodes by hand.
- **For Austin:** B adds about 5 GB a month to the average LTE line, and every line still fits the 50 GB plan. There should be no overage if SCADA and remote access stay within their 10 GB. I had no plan rates, so there is no dollar figure.

The report asks the board to attach two conditions:

1. **Finish the client upgrades before the push.** On the December 7 inventory, 54 of our 258 nodes were not yet on client 24.10, and the test assumes they all are. They are listed in the workbook. Could you ask who has this in hand, and whether January 12 is realistic?
2. **Watch the LTE lines once the new utilities are on.** The test uses November block sizes. If every block grew 13%, in step with the node count, the busiest line would reach 41.5 GB, over our limit. Someone will need to own that check.

These results come from a model. It is within about 5% of the November field capture, but that capture was on today's settings. We have never run peer rotation, the feature that makes B recover, on the live network.

I added a few checks beyond Reggie's plan, including the 52-minute cut and the larger blocks. They are labeled as extra and did not decide the recommendation.

Dakota

Files are in output/:
- WR-TR-031_Peer_Network_Test_Report.docx
- WR-TR-031_Run_Figures.xlsx
- WR-TR-031_Run_Files.zip
