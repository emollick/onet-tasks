**#offsec-chi-xfer**  Monday 10 August 2026

**Deepa Welch** 8:51 AM
Morning. The chi-xfer lockdown build is yours. Sean went from a partner login to root on both nodes last month, so Christine wants our team to write the config, not just the report.

**Deepa Welch** 8:53 AM
Both nodes, chi-xfer01 and chi-xfer02. Cut them down to what moving files needs. Every service, account, port, key and sudo right either has a job or goes. SEC-STD-014 is the yardstick.

**Deepa Welch** 8:56 AM
I need two things:
1. `chi-xfer-lockdown.zip`. The finished config files, laid out by path as they sit on each host, plus an `apply.sh` and a way back. Include every file that changes.
2. `change-note.docx`, three pages at most. Wayne takes it to the change board on Thursday. What stays and why, what goes, what on-call does differently, and anything a named person has to decide.

**Wayne Walker** 9:02 AM
Window is Sunday 23 August, 02:00 to 05:00. My people will run it exactly as you send it. Nobody on shift is going to fix a config at 3 am, so no placeholders please.

**Ngozi Estrada** 9:05 AM
On-call still has to do everything in section 4 of the runbook, any hour, without ringing Wayne. If the commands change, tell me what to type instead.

**Donna Goldberg** 9:07 AM
And no partner gets asked to change anything. Some of them take months to open a ticket.

**Deepa Welch** 9:10 AM
You won't get a login or a lab copy before the window. Work from Wayne's snapshots of the two nodes, taken Friday. Same folder:
- 30 days of flows, and the SSH log from the DMZ sensor
- 90 days of sudo
- partner register
- on-call runbook
- SEC-STD-014
- Sean's operator log from the July test
- Delia's mail on the perimeter, and Donna's on Tri-County

**Deepa Welch** 9:11 AM
Both by end of day Wednesday.
