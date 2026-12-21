I've prepared the separation workbook, the command files and the runbook, with the one-page memo to Ms. Daniels at the front. The cutover is set for **Saturday, April 11, 07:00 to 18:00**, with a keep-or-go-back decision at 14:30. The commands are written from the supplied settings and have not been run on your equipment.

**The design**
- **The office moves and the canal stays.** The office goes to 10.20.10.x. The canal side keeps 192.168.10.x, so no controller is reprogrammed, the Owyhee warranty holds and nothing needs to be bought.
- **Live screens for the office** come from a view-only copy. Nightly volumes, the flow map and backups are now sent from the canal side.
- **The controllers' clock** is kept working by the firewall. Without it, timed rotation would stop after 72 hours.
- **Outside access ends.** The traffic record shows two standing ways in: a constant support connection on SCADA01, and Remote Desktop to ENG01 open to the whole internet. Both close on Saturday.

**Ms. Daniels needs to answer by noon Friday**
1. Does she approve Saturday's work?
2. Will she ask Arjun to be reachable by phone Monday, 06:00 to 10:00? It is his day off and the first day staff use the new network.
3. May Bryan, with Arjun as second, turn contractor access on and off at any hour?
4. Does she agree to book Owyhee for November and decline its $11,800 offer?

**Not met in full by April 15 (section 6)**
- The canal computers still sign in through the office server, and the controllers take their time from it.
- The canal historian shares a physical machine with the office servers.

I proposed closing both by November 30. Owyhee said November but has not given a date, and the cost of a separate machine for the historian is not known.

**Assumptions to check Thursday evening or Friday**
- VMHOST01 has a working second network port. Another method is given if not.
- HIST01 can run two exports at once. Another method is given if not.
- The tablets' cellular plan is already active.
- Riders' sign-in codes will appear on their District tablets.

The full list is on the workbook's "Open items" sheet. Passwords and a few local details are marked `<<LIKE_THIS>>` for Mr. Dixon to fill in. I added a fourth command file for the Windows servers, because the runbook depends on it.

Files are in output/:
- BBID_Separation_Workbook.xlsx
- BBID_Cutover_Runbook.docx
- 01_FGT-EDGE_commands.txt
- 02_SW-CORE_commands.txt
- 03_SW-SHOP_commands.txt
- 04_Windows_server_commands.txt
