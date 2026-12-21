Anthony,

The workbook is attached, with the five sheets you asked for. The logs point to **Judith Henderson**. They tie the break-ins to a computer and a home internet connection, but they can't show who was at the keyboard.

**What ties her to it**
- **Same computer:** All six break-ins came from one desktop, DESKTOP-7QK4M1R. Judith's account used that same desktop on August 6, 9 and 13.
- **Same home internet:** The first break-in came from the address she used for most of her August VPN sessions. Her disabled account was tried twice from there about four minutes earlier.
- **Passwords:** The intruder used scalevendor and backupadm. Neither was changed when she left, and your list shows only you and she knew backupadm.

I'm very sure about the computer. That Judith was the one using it is likely but not proven. The later visits came through HarborMask, a service that hides the user's real address.

**What you may not know yet**
- **It started earlier than you thought.** The first break-in was Saturday, August 29. The last tries were Tuesday night, September 8, after you disabled the accounts, and all failed.
- **Tamika's lockout was a side effect.** The intruder reset her password Sunday night, so her own laptop failed five times on Tuesday morning.
- **The scale vendor is clear.** All four of their sessions match their tickets and came from their own laptop.

**Needs attention now**
1. **Taxpayer IDs (Janice):** The intruder opened 36 batches of 1099-PATR forms and "Member Master with TIN." She should decide whether members must be notified. I went by file names and have not seen the contents.
2. **Provider records (Janice):** Ask both providers to preserve their records right away. HarborMask may also need your firewall's public address, which wasn't in the files.
3. **Deleted files:** The logs show 18 IT documents deleted Monday night, including the backup runbook and firewall settings. Check IT\Network Docs. The 1:00 AM September 7 backup ran before that, so save a copy before it is overwritten.
4. **Admin access:** The intruder had full administrator rights, so resetting a few passwords isn't enough. Change every administrator and service password, and have someone check the servers for anything left behind. Copy LPSCALE01, LPDC01 and LPFS01 before rebuilding anything.
5. **Judith:** Please don't contact her about this before talking to Janice.

I worked from your exports, and all four log files match the hash values in your notes. I haven't seen the originals in Betty's cabinet. Keep them locked up. Because you pulled the logs and also knew both passwords, Janice may want someone else to handle the originals from here.

The workbook is `output/LPC_intrusion_findings.xlsx`.
