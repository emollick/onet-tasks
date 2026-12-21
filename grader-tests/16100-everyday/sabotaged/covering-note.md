Denise,

The setup script and the recovery runbook are ready for Carl. **Neither has been run.** I had no SQL Server or PowerShell to test on, so I checked them only by reading and simple consistency checks. Carl's reading matters, and so does the rehearsal I have set for December 28–30 (runbook, step P6).

| Schedule C | Limit | Result |
|---|---|---|
| Class A, data lost | 15 min | 6 min; 11 min if one run fails |
| Class B and system, data lost | 26 h | 24 h 10 min |
| Class A, all restored | 4 h | about 2 h 32 min; 3 h 20 min in the worst case at the end of 2027 |
| Class B, restored | 24 h | about 2 h 44 min; 3 h 38 min at worst |
| Fort Wayne space, December 2027 | 18,432 GB | 13,581 GB |
| Indianapolis backup drive, December 2027 | 5,588 GB | 3,730 GB |

The restore times rest on the November test plus 10%, because reading encrypted backups has not been timed. The rehearsal will replace that allowance with measured times.

**One number cannot be met on January 1.** No backup goes to Fort Wayne on a schedule today, so the 14-day window there starts with the first full backup on December 20. The full 14 days are available from the afternoon of January 3.

**What the script changes**
- **Recovery settings:** OrderDesk and DocImages move to full recovery. OrderDesk has no log backups today and could lose a full day of orders.
- **Deletions:** once every Class A and B database has a verified, encrypted full backup in Fort Wayne, the script deletes the old unencrypted backups after five days, as now. It also deletes the November test folder, which Josiah's notes say can go.
- **Timing:** the script itself should take a minute or two. It then starts about five hours of checking and backups, so Josiah should start by noon if he can.

**What I need from Josiah**
1. Before December 20: create the three password entries listed in step P1.
2. By December 30 (step P5):
   - How does Sergio reach the Fort Wayne servers from home if Indianapolis is dark?
   - Can Sergio change the DNS alias there?
   - Are the two build scripts on the vault, and do they use Fort Wayne's drive letters?
   - Is Reporting Services installed in Fort Wayne?

On December 20, Sergio must also load the restore commands and the encryption key onto the recovery server (steps P3 and P4). The recovery steps depend on both.

Files are in output/:
- WRP-SQL1_backup_setup.sql
- WRP_recovery_runbook.docx
