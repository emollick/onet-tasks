Donna,

STD-06 and the connection schedule are ready for Maxine and Robert. The standard follows STD-02's layout, with Otis's server settings in Appendix A and the two exceptions in Appendix B.

**The switch-over is Wednesday, June 24, 2026, 7:00 to 11:00 pm.** Cumberland Crest's 90-day notice is the longest. Counted from March 16, it runs out on June 14, and June 24 is the next open change window. If the letters go out after March 25, the date moves to July 22.

**Where the 26 connections stand**

| Group | Number |
|---|---|
| Must act by June 24 | 13 (11 clients, 2 vendors) |
| New key later in the year | 6 |
| Nothing to do | 4 |
| Exceptions (Emory Gap, Cherokee Bluff) | 2 |
| Close now (Ridgeline) | 1 |

Tammy has 23 letters to send, because Corvane's connection needs one to each credit union as well. A second sheet in the schedule gives her the facts every letter needs.

**Please look at this before March 5 (best kept out of the letters)**
- **File deletion:** We keep files for 90 days. Seven client contracts require deletion sooner, and Smoky Vale's says 14 days.
- **Logs:** Tellico Shores requires 18 months of logs with file names. We keep 12 months, without file names.
- **What I suggest:** Otis could fix both on February 25, if Thuy agrees. Appendix A has March 11 as the planned date.
- **For Robert:** Please check that we have records of the six-monthly access reviews Cumberland Crest requires, and that PLN-01 covers Tellico Shores' 36-hour incident notice.

**What the vote covers**
1. **Both exceptions.** Emory Gap ends August 31 and Cherokee Bluff ends September 30. They run on a separate service that nobody else can reach. I named Otis as owner of both.
2. **Password-only sign-ins until June 24.** Five connections still use a password alone, which STD-02 already forbids. Section 4.9.2 allows this until the switch-over.
3. **The server's own keys.** Thursday's notes replace only the RSA one. I started the 24-month clock for the other two on June 24, so clients are not disturbed twice. Robert should confirm that Clinch River's 24-month key clause doesn't cover them.

**Still needed from Otis**
- The new server key's fingerprint, by March 13, for Tammy's letters.
- Postal Address Direct's SFTP details.
- The fixed addresses for Emory Gap and Cherokee Bluff.

I tested the main SFTP settings and the separate service on a test machine, imitating each client's software from Otis's logs. That machine ran a newer OpenSSH (9.6) than ours (8.9), and I could not test the system logging setup or the separate service's start-up file. Otis should try each step on sftp01 before relying on it, and each partner still needs to send a test file.

Files are in /work/output:
- STD-06_Secure_File_Transfer_Standard_v1.0.docx
- STD-06_Connection_Schedule.xlsx
