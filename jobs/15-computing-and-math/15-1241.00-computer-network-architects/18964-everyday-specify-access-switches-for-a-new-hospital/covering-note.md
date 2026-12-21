Latoya, the Berryessa workbook is ready. It has the requirement for each room with its working, the hardware room by room, and the combined parts list for Jin. The site needs nine switches.

| | TR-1W | TR-1E | TR-2 | TR-A |
|---|---|---|---|---|
| Multigig ports needed | 16 | 27 | 10 | 5 |
| 1 Gb/s ports needed | 111 | 80 | 78 | 15 |
| PoE needed | 1,537 W | 1,460 W | 1,010 W | 396 W |
| Uplinks | 2 x 10G | 2 x 25G | 2 x 10G | 2 x 10G |
| NV4300 switches | 2 x 48M, 1 x 48P | 1 x 24M, 1 x 48M, 1 x 48P | 2 x 48M | 1 x 24M |
| Power supplies | 6 x 1100 W | 6 x 1100 W | 4 x 1100 W | 2 x 715 W |

Port and PoE figures include the standard's 20% growth.

**Choices that may surprise you**
- **TR-1E needs 25G because of morning rounds.** On one 10G uplink, eight stations opening CTs together would take about 15 seconds, against Aisha's target of 10. The uplinks use the single-mode fiber because the run is 118 m and the multimode 25G optic reaches only 100 m.
- **TR-2 gets two multigig switches.** One would have enough ports, but it would carry every access point on the floor, and our standard allows no more than half.
- **The annex needs the higher license tier (Plus).** Its fiber leaves the building, so it must be encrypted. Every other switch uses Base.

**Please check**
- **Does the core's MACsec license cover 256-bit encryption?** I assumed it does. The core's ordering guide wasn't in the package, and the annex link depends on it.
- **Do you expect to move any of the 10G rooms to 25G later?** I assumed not and chose the 10G uplink module. The 25G module also runs at 10G, so if you do, change it before the quote goes out.

**For Leticia**
- The "Quote request" sheet stands alone, with no links to the other sheets and the spares already included. It asks Jin for lead times and when the five-year license term starts.
- It gives the delivery location only as San Jose, because I didn't have the street address. Please add it before sending.

The Phase 2 space on floor 2 isn't counted, as our standard requires, but its eight desks and two access points fit within the growth allowance.

Files are in /work/output:
- Berryessa_Access_Switch_Requirements.xlsx
