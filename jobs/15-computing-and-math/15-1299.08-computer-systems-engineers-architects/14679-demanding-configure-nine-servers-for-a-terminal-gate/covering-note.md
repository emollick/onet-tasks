The configuration for all nine servers is ready as one zip, with a three-page Word build note. The PostgreSQL side has been tested. I couldn't run HAProxy, keepalived, PgBouncer, pgBackRest or TideGate here, so those files are written but not syntax-checked.

**Glenda and Luis, please look at these before Monday.** I made a call on each, so nothing waits on a reply:
1. **Both standbys away:** if gw-db02 and Phoenix are out at the same time, gate transactions stop until one returns or the duty engineer runs one command. Read strictly, that falls short of FS-15. I didn't want a script deciding at night that one copy is enough.
2. **First Sunday of the month:** index maintenance writes more WAL (the database's change log) than the disk can hold for a 12-hour Phoenix outage. It holds about 7½ hours. After that, gw-db03 catches up from the backup archive, without a fresh copy.
3. **Reports against dashboards:** I moved the daily partition job from 03:15 to 05:35 because it blocked the night reports. If something else blocks them, a report is cancelled after 45 seconds so the dashboards stay current.

**Also worth knowing**
- **Lane count:** it is built for 44 lanes, as Glenda agreed on July 7. The spec still says 38.
- **Deaf lanes:** the likely cause is the firewall silently dropping database connections after 15 idle minutes. The new files keep those connections alive. Please leave a lane quiet for 30 minutes before cutover to prove it.

**Tyler, before you start**
- Section 5 of the note gives the loading order, and it matters. On gw-db01, `initdb` must run before the `/pgdata` files go on.
- Run the HAProxy and keepalived syntax checks, and confirm pgBackRest accepts `backup-standby=prefer`. The commands are in section 5.
- The Author line in every file, and "Prepared by" in the note, say "[to be entered]". Please fill those in.
- Passwords are vault placeholders, and the names are listed in section 5.

On three small PostgreSQL 16 servers I tested the build SQL, copying the standbys, losing one or both, promoting each standby, and bringing gw-db01 back. Losing gw-db02 paused gate transactions once, for about 10 seconds; the limit is 20.

Files are in output/:
- TideGate_Server_Config_Bundle.zip
- TideGate_Build_Note.docx
