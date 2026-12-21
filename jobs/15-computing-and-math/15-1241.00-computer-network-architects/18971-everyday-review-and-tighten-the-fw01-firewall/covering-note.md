Kelly,

The review workbook and the change script are ready. I tested the script on a software model of Sunday's backup. It ran without errors and kept all the registered traffic in the summary flowing. It has not run on a FortiGate.

| Policies | Count |
|---|---|
| On FW01 today | 35 |
| Kept | 3 |
| Changed (5 of them in name only) | 19 |
| Removed, including the ERP cutover policy | 13 |
| New | 20 |
| **In the new set** | **42** |

The "New policy set" tab can go to the insurer on its own. It says the set is planned for February 22, so tell them when it's done.

**Decide now**
- **Can Abebe close the open doors this week?**
  - Remote desktop to ERP01 is open to the whole Internet and took 88,216 hits in 90 days, the latest on Sunday morning. OrchardSoft's cutover support ended December 5, so Abebe should check ERP01's sign-in log.
  - The camera and rack A forwards and FW01's own login page are open too. Downriver Netserv's login still has full rights.
  - The script still works if he disables policies 21, 22 and 24, sets wan1 to ping only and deletes netserv early.

**People to chase before the 22nd** (details are on the "Not in the register" tab)
- **You:** AP-PC used TeamViewer's port 13 times, last on January 14. Blocking that port may not stop TeamViewer. If nobody approved it, take it off the PC.
- **Julia Cunningham:** her PC prints to label printer 2 (253 sessions).
- **Jose Ramos:** all 16 scanners reach the Internet, which the register says they shouldn't. DOCK-PC2 opened the rack A page.
- **Hector Reed:** the camera recorder saved to FILE01 in December. Ask him also about hits on the camera and rack A forwards, and REFRIG's Internet use on November 19.
- **Monique Harvey:** is OrchardSoft still using the old remote desktop route?

If any of this should stay, add a register line and I'll need to revise the script.

**Before the window**
- **Backup:** the copy I was given has its passwords stripped and can't restore FW01. Abebe needs a full one before he pastes anything.
- **Card terminals, EDI and VPN:** the traffic summary didn't cover these. Abebe should compare their logs with the new set by February 20; this is check A1.
- **Security licenses:** web filtering and antivirus are switched on for the first time. If the licenses have lapsed, web pages may be blocked.

**Afterward**
- **Your bank policy (40) goes.** It never took any traffic. Your bank site will now pass through the web filter, so try it Monday.
- **Jose** must activate his VPN token before his next login.
- **The two vendors** connect by address, because their register lines don't include DNS.

The files are in `output/`:
- `FW01_Firewall_Review_2026-02.xlsx`
- `FW01_Change_Script_2026-02-22.txt`
