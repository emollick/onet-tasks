Andrea,

The Plant 2 drawing set (P2-N-101 to P2-N-103) and the workbook behind it are ready.

**Rooms:** We use the MDF, TR-1 and TR-3. **TR-2 goes back to Ryan.** The longest drop is 290 ft against the 295 ft limit.

| Room | Access switches | Ports in use on day one |
|---|---|---|
| MDF | 3 | 96 |
| TR-1 | 2 | 61 |
| TR-3 | 2 | 68 |

**Addressing:** Plant 2 gets 10.60.64.0/20 and AS 65011. 10.60.48.0/20 looks free but contains the active Plant 1 boiler panel subnet.

**Guadalupe's condition:** On paper, the design meets it for any one circuit, core switch, firewall or closet uplink. The private line and dedicated internet share one Catawba fiber. If that is cut, scanning runs on Uptown at 35 Mbps up. Scanners may pause for a few seconds during a switchover.

Brandt & Keller's line stops after a 2-second interruption. Test this before October 5 by pulling each uplink and powering off each core switch while the line runs.

**Your decision, before cabling starts**
- Do you want a second fiber cable to TR-1 and TR-3? NET-02 calls for one per closet, and both uplinks run in it, so one cut cable takes the closet down and could stop washing. I drew one. A second on a different route would close that gap.

**To pass on**
- **Brandt & Keller, before July 13:**
  - Subnet 10.60.67.0, mask 255.255.255.128, gateway 10.60.67.1
  - Their reserved addresses are 10.60.67.21 to .100.
- **Cabling contractor:** Measure camera W159 at the southwest corner first. It has only 5 ft of margin, and no other closet reaches it.
- **Billy:**
  - He needs the colo firewall's public address for the tunnels. It wasn't in the attachments.
  - The colo firewall must use the same path order as Plant 2.
  - Check the firewall port names on the delivered units. I labeled them from memory of the model.

**My assumptions**
- I gave each firewall a management port on the MDF switches, which NET-02 doesn't mention. The switch count is the same either way.
- The firewall rules for controls and guest, and the 5 Mbps guest upload limit on Uptown, are my proposals.
- The drawings are Rev 0, dated June 23. "Drawn by" is blank for you to fill in.

Files are in output/:
- P2_network_drawings_P2-N-101_to_103.pdf
- P2_network_design_workbook.xlsx
