# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC-2026-014\_Final\_Report.docx

[Open the file](output/INC-2026-014_Final_Report.docx) · Word document, 51 KB

| **Incident no.** | INC-2026-014                                                                                                                                                                                |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Title**        | Outside access to the carrier file server (PGS-SFTP01)                                                                                                                                      |
| **Severity**     | SEV-2: confirmed unauthorized access to customer data. Reasons are in section 3.                                                                                                            |
| **Report date**  | June 26, 2026                                                                                                                                                                               |
| **Prepared by**  | Ngozi Spencer, Information Security Engineer                                                                                                                                                |
| **Distribution** | Susan Sorensen, President; Raul Wells, Director of Technology; Janice Vandenberg, Contracts and Compliance Manager. SOC 2 auditor on request. Internal report, not for release to carriers. |
| **Status**       | Final                                                                                                                                                                                       |

#### 1. Summary

Between June 14 and June 17, 2026, an outside party signed in to our carrier file server four times and copied **86 files belonging to five of our nine carriers**. The files are oil run tickets, May settlement figures and driver rosters. The rosters contain the full driver’s license numbers of **235 people**. Nothing was changed or deleted, and no carrier went without its files. We closed the way in on the morning of June 17, the day it was noticed.

**Who is affected.** Files were taken from Blackjack Oil Transport, Cimarron Valley Hauling, Flint Hills Crude Haulers, Glass Mountain Transport and Nowata Tank Truck Service. No files were taken from Osage Plains Trucking, Redbud Crude Transport, Salt Fork Gathering or Washita River Carriers. The rosters came from the first three carriers only. They also list 8 drivers with no license number. The files were not encrypted. They do not contain Social Security numbers, dates of birth, home addresses or bank details.

**How it happened.** In November 2025 we let one account sign in with a password for a temporary file move. Our standard calls for a key, not a password. The exception was to end on December 31, 2025, but nobody was assigned to remove it and the change was closed while that step was still open. The password was also weaker than our standard allows. The outside party made 832 wrong guesses over almost three days and then got in. No alarm went off. A customer support employee noticed the activity three days after the first sign-in.

**Where things stand.** The password sign-in is gone and the account has a new key. All nine carriers had a preliminary notice on June 18, and their follow-up letters are due July 1. Ten corrective actions were agreed on June 23. Three are done and seven are due between June 30 and August 14. This report proposes four more. We do not know who did this. We have seen no sign of the data being misused or posted, but only a basic search was done.

**Severity is SEV-2**, the second highest of four levels. The access is confirmed, but it meets none of the three marks for SEV-1: 500 or more people, data altered or destroyed, or more than four hours of downtime.

#### 2. What happened

PGS-SFTP01 is the server where nine carriers pick up their run ticket, roster and settlement files. Our nightly job puts the files there using an account named xfer_ops. Each carrier can see only its own folder. The xfer_ops account can write to, and read from, every carrier’s folder.

On June 11 an outside address tried our public addresses and was blocked. It and a second address at the same hosting company then tried nine account names that do not exist on this server, and settled on xfer_ops. Between 10:08 on June 11 and 02:11 on June 14 they made 832 failed password attempts. At 02:17 on June 14 a password worked.

That first session looked around and took nothing. It was refused at the two folders outside the carrier pickup area. About eleven minutes after it ended, a third address signed in with the password and copied files until its connection dropped. The same address came back late on June 15 and early on June 17. The three copying sessions lasted about three and a half minutes in total.

A customer support employee noticed the June 17 session that morning while answering a carrier’s question. The account was locked at 09:26 and the password sign-in was removed at 10:15.

The server log is in UTC and is converted here to Central (UTC minus 5 hours in June). The June 15 session therefore appears in the server log on June 16. “Log” in the Source column means the work log in the incident record.

| **Date and time (Central)**     | **Event**                                                                                                                                     | **Source**                   |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| 11/17/2025 15:40                | Exception approved: password sign-in for xfer_ops on PGS-SFTP01 until 12/31/2025, for a file migration.                                       | EV-05                        |
| 11/18/2025 08:15                | Password rule added to the server.                                                                                                            | EV-05                        |
| 11/20/2025 09:05                | Change closed as implemented. The removal step was still open, with no owner.                                                                 | EV-05                        |
| 12/12/2025                      | Migration finished. Last password sign-in by the migration vendor.                                                                            | Log 06/17 14:10, 06/18 09:20 |
| 12/31/2025                      | Exception end date. The rule stayed in place.                                                                                                 | EV-04, EV-05                 |
| 06/11/2026 08:58                | 198.51.100.23 tries four other public addresses on four ports, and three other ports on PGS-SFTP01. All 19 attempts blocked.                  | EV-02                        |
| 06/11/2026 09:12 to 10:19       | 198.51.100.23 and 198.51.100.77 try nine account names that do not exist on PGS-SFTP01.                                                       | EV-01, EV-02                 |
| 06/11/2026 10:08                | First failed password for xfer_ops.                                                                                                           | EV-01                        |
| 06/14/2026 02:11                | Last of 832 failed passwords (420 from .23, 412 from .77).                                                                                    | EV-01                        |
| 06/14/2026 02:17:42 to 02:20:21 | **First sign-in**, from 198.51.100.23. Lists folders. Refused at /inbound and /archive. Takes no files.                                       | EV-01, EV-02                 |
| 06/14/2026 02:31:05 to 02:33:03 | **Second sign-in**, from 192.0.2.156. Takes 42 files from Blackjack, Cimarron and Flint Hills. The connection drops during the last one.      | EV-01, EV-02                 |
| 06/14/2026 02:52                | 192.0.2.156 tries the same addresses and ports as on 06/11. All 19 attempts blocked.                                                          | EV-02                        |
| 06/15/2026 23:05:27 to 23:06:31 | **Third sign-in**, from 192.0.2.156. Takes 35 files from Flint Hills and Glass Mountain. Six of the Flint Hills files are repeats from 06/14. | EV-01, EV-02                 |
| 06/17/2026 01:48:51 to 01:49:20 | **Fourth sign-in**, from 192.0.2.156. Takes 15 files from Nowata.                                                                             | EV-01, EV-02                 |
| 06/17/2026 08:34                | Customer Support Lead sees xfer_ops reading Nowata’s files from an unknown address and opens the incident.                                    | Log                          |
| 06/17/2026 09:26                | xfer_ops locked. No session was open.                                                                                                         | EV-01, Log                   |
| 06/17/2026 09:41                | Firewall block added for the three outside addresses.                                                                                         | Log                          |
| 06/17/2026 10:15                | Password rule removed. Server is key-only for every account.                                                                                  | EV-01, Log                   |
| 06/17/2026 10:50                | Director of Technology confirms the incident.                                                                                                 | Log                          |
| 06/17/2026 10:58                | 192.0.2.156 tries to connect three times. Blocked by the new rule.                                                                            | EV-02                        |
| 06/17/2026 11:44 to 11:55       | xfer_ops unlocked with a new key. Test from the job server works.                                                                             | EV-01, Log                   |
| 06/18/2026 11:15                | Public connection guide that showed the name xfer_ops taken down. Corrected guide posted at 11:30.                                            | Log                          |
| 06/18/2026 15:00                | Preliminary notice emailed to all nine carriers.                                                                                              | Log                          |
| 06/23/2026 14:00                | Closing meeting. Ten corrective actions agreed.                                                                                               | Log                          |
| 06/24/2026 09:10                | Investigation closed.                                                                                                                         | Log                          |

#### 3. Impact

**Severity: SEV-2.** An outside party’s access to customer data is confirmed, so the incident is above SEV-3, the level set at intake. It does not reach SEV-1 on any of the three marks. The rosters name at most 243 people, against a mark of 500. No customer data was altered or destroyed. The service was not down. The seven rosters hold 555 rows, but that counts most drivers two or three times.

##### 3.1 Systems and accounts

**Affected:** one server, PGS-SFTP01, and one account, xfer_ops. The outside party could list and read the pickup folders of all nine carriers. It listed the top folder, which shows a folder name for each carrier, and opened the folders of five.

**Checked and found not affected:**

- **Folders outside the pickup area.** Uploads from carriers (/inbound) and 24 months of past files (/archive) are closed to xfer_ops. The one attempt on each was refused (EV-01, EV-04).

- **Carrier accounts.** All nine signed in only with their usual keys and from the addresses on file. Redbud’s new address from June 12 was confirmed by Redbud as an office move (EV-01, EV-03, Log).

- **The server itself.** xfer_ops cannot run commands or pass traffic onward (EV-04). A host check found no unexplained file changes outside the data folder and no new accounts, keys, scheduled jobs or processes (Log).

- **The internal network and the nightly job server, PGS-INT02.** No connection attempts from the file server inward since June 1, no outside connections to PGS-INT02, and no unexplained use of the job’s key (Log).

- **Our other public addresses.** Every attempt on them by the three outside addresses was blocked (EV-02). The web portal logs show nothing from those addresses (Log).

- **Other accounts.** The xfer_ops password was not used on any other account (Log).

##### 3.2 Customers and data

**Table 1. Files taken, by carrier (each file counted once)**

| **Carrier**                    | **Files taken** | **Rosters** | **Settlement** | **Run tickets** | **Taken on (Central, 2026)** |
|--------------------------------|-----------------|-------------|----------------|-----------------|------------------------------|
| Blackjack Oil Transport, LLC   | 18              | 2           | 1              | 15              | June 14                      |
| Cimarron Valley Hauling, Inc.  | 17              | 2           | 0              | 15              | June 14                      |
| Flint Hills Crude Haulers, LLC | 20              | 3           | 1              | 16              | June 14 and June 15          |
| Glass Mountain Transport, LLC  | 16              | 0           | 1              | 15              | June 15                      |
| Nowata Tank Truck Service      | 15              | 0           | 0              | 15              | June 17                      |
| Osage Plains Trucking, LLC     | None            | 0           | 0              | 0               | Not taken                    |
| Redbud Crude Transport, LLC    | None            | 0           | 0              | 0               | Not taken                    |
| Salt Fork Gathering Co.        | None            | 0           | 0              | 0               | Not taken                    |
| Washita River Carriers, Inc.   | None            | 0           | 0              | 0               | Not taken                    |
| **Total**                      | **86**          | **7**       | **3**          | **76**          |                              |

The 86 files total 2,575,609 bytes, about 2.6 MB. They were read 92 times. Six Flint Hills files were read on both June 14 and June 15 and are counted once. Of the 20 Flint Hills files, 7 were read on June 14 and 19 on June 15. By its last visit to each of the five folders, the outside party had taken every file that was there at the time. Appendix A lists each file.

**Table 2. What the files contain**

[TABLE]

**None of the files were encrypted or password protected.** They are plain comma-separated text. The rosters do not contain Social Security numbers, dates of birth, home addresses or bank details.

**Table 3. Different drivers whose license number was taken, by state that issued the license**

| **Carrier**                             | **AR** | **KS** | **MO** | **NM** | **OK**  | **TX** | **Total** |
|-----------------------------------------|--------|--------|--------|--------|---------|--------|-----------|
| Blackjack Oil Transport, LLC            | 4      | 9      | 2      | 1      | 42      | 8      | 66        |
| Cimarron Valley Hauling, Inc.           | 5      | 14     | 6      | 1      | 60      | 11     | 97        |
| Flint Hills Crude Haulers, LLC          | 0      | 44     | 7      | 0      | 19      | 6      | 76        |
| Sum of the three carriers               | 9      | 67     | 15     | 2      | 121     | 25     | 239       |
| Less drivers counted under two carriers | 0      | -1     | -1     | 0      | -1      | -1     | -4        |
| **Overall, each person counted once**   | **9**  | **66** | **14** | **2**  | **120** | **24** | **235**   |

**Table 4. All drivers named in the rosters taken**

| **Carrier**                    | **License number in at least one file** | **No license number in any file** | **All drivers** |
|--------------------------------|-----------------------------------------|-----------------------------------|-----------------|
| Blackjack Oil Transport, LLC   | 66                                      | 2                                 | 68              |
| Cimarron Valley Hauling, Inc.  | 97                                      | 4                                 | 101             |
| Flint Hills Crude Haulers, LLC | 76                                      | 2                                 | 78              |
| **Sum of the three carriers**  | **239**                                 | **8**                             | **247**         |

For the 8 drivers with no license number, the rosters still give the other details in Table 2: name, mobile phone, carrier driver number, license class and medical card expiration date. No roster was taken from any other carrier. Redbud and Salt Fork have rosters on the server, but their folders were not opened.

**How the counts were made.**

- Files: every file read by xfer_ops from an outside address in the server log (EV-01), matched by path to the file inventory (EV-03). All 92 reads matched. Repeat reads were removed by path.

- Drivers: the roster rows in EV-03 for the 7 rosters taken, 555 rows. Rosters on the server but not taken were left out, including the June 15 rosters for Blackjack and Cimarron.

- People: counted by the license key in EV-03. It is a scrambled value made from the state and license number, so the same key means the same license. Four drivers appear under two carriers: three under Blackjack and Cimarron, and one under Cimarron and Flint Hills.

- No license number: a driver is counted here only if the number is blank in every roster taken from that carrier. Drivers whose number was blank one week and filled in another are counted as having one.

- Volume check: the firewall shows 3.16 MB sent to the outside address in the three copying sessions (EV-02), against 2.97 MB of file reads in the server log. The difference is in line with normal connection overhead.

##### 3.3 Service and data integrity

**Nothing was changed or deleted.** The server log shows every outside session only listing folders and reading files. None of them wrote, renamed or deleted anything, and every read shows 0 bytes written (EV-01). On June 22 every file then on the server was compared with the source copy, and all matched (Log). That comparison covers 49 of the 86 files taken. The other 37 had already been removed by the routine 14-day cleanup, so for those the finding rests on the server log.

**Service was not interrupted.** xfer_ops was locked from 09:26 to 11:44 on June 17, between two nightly runs, so no run was missed (Log). Carriers kept signing in during that time (EV-01).

#### 4. Cause

**How access was gained.** The outside party signed in to xfer_ops with its password. The server accepted a password for that one account because of a temporary exception, CHG-2025-118. Every other account needed a key (EV-01, EV-04).

**Root cause.** The temporary exception was never removed. The change record had an end date of December 31, 2025 and a removal step, but the owner of that step was “not assigned”. The IT Operations Manager closed the change as implemented on November 20, 2025, while the migration was still running and the step was open (EV-05). A closed change is not on the open list, so nobody was reminded in December. The Integrations Developer understood that IT would remove the rule (Log). The rule was still active on June 17, 2026, 168 days past its end date (EV-04).

**What allowed it to happen:**

- **Weak password.** Our standard (SEC-STD-04, section 3.6) requires a random password of at least 20 characters. This one had 12: the company name, the year and a symbol (EV-05, Log).

- **Open to any address.** The firewall lets any address reach the server because carriers connect from changing addresses. The password rule was not limited to the vendor’s address (EV-04, EV-05).

- **Account name in public.** Our connection guide on the public support page had shown xfer_ops as the sample user name since March (Log).

- **More access than needed.** xfer_ops only writes files, but it could read every carrier’s files too (EV-01, EV-04).

- **Full license numbers in plain text** in the rosters. Whether carriers need them there is an open question (action 10).

**What allowed it to go unnoticed:**

- **Slow guessing.** The server blocks an address after 5 failures in 10 minutes. Each outside address made about one attempt every 9 minutes, and never more than 2 in any 10 minutes. Nothing was blocked (EV-01, EV-04).

- **No alert.** Nothing was set to warn us of a password sign-in, or of xfer_ops signing in from anywhere but the job server.

**What the evidence shows, and what is judgment.**

- **Shown:** the exception and its missed end date, the 832 failed attempts, the four password sign-ins, and the files read (EV-01, EV-05). The length and makeup of the password come from the work log.

- **Judgment: the password was guessed.** It worked 6 minutes after the last failure and from the same address. The password was easy to guess. The vault log shows only the Integrations Developer and the Systems Administrator opening it, and there was no sign of it in mail or tickets.

- **Judgment: the account name came from the connection guide.** This is likely but not shown. The first address tried six other names before xfer_ops and the second tried three (EV-01).

- **Judgment: the three addresses are one party.** Two are at the same hosting company. The third used the password on its first try, minutes after the first session, then tried the same addresses and ports as the first.

#### 5. Response

**Detection.** The Customer Support Lead noticed the activity at 08:34 on June 17 while answering a question from Nowata. That was about 3 days and 6 hours after the first sign-in and nearly 6 days after the guessing began. None of our monitoring raised it.

**Containment.** The Systems Administrator locked xfer_ops at 09:26, 52 minutes after the report. The three addresses were blocked at the firewall at 09:41, and the password rule was removed at 10:15. One address tried again at 10:58 and was blocked. No further attempts from the three addresses had been seen when the investigation closed on June 24.

**Recovery.** The nightly job was given a new key, the old key was removed, and the account was back in use by 11:55 on June 17. On June 23 the new key was limited to sign-ins from the job server.

**Notices.** The President and the Contracts and Compliance Manager were told by phone when the incident was confirmed at 10:50 on June 17. The preliminary notice went to all nine carriers by email at 15:00 on June 18, about 28 hours after confirmation. The work log records this as inside the 72 hours in the carrier contracts. Abuse reports went to both hosting companies on June 18. Only automatic replies had come back when that was logged. Outside counsel is handling the question of state notice laws, and this report takes no position on it.

#### 6. Corrective actions

| **No.** | **Action**                                                                                                                                                                                                                                         | **Owner**            | **Due or done**      |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------------------|
| 1       | Remove password sign-in from PGS-SFTP01                                                                                                                                                                                                            | F. Choi              | Done 06/17/2026      |
| 2       | Replace xfer_ops key and limit it to sign-ins from PGS-INT02                                                                                                                                                                                       | F. Choi              | Done 06/23/2026      |
| 3       | Replace connection guide on support page                                                                                                                                                                                                           | S. Pruitt            | Done 06/18/2026      |
| 4       | Graylog alert for any password sign-in on the server, and for xfer_ops from any address but PGS-INT02                                                                                                                                              | F. Choi              | Due 06/30/2026       |
| 5       | Add a fail2ban rule with a 24-hour window for slow guessing                                                                                                                                                                                        | F. Choi              | Due 06/30/2026       |
| 6       | Letters to carriers                                                                                                                                                                                                                                | J. Vandenberg        | Due 07/01/2026       |
| 7       | Change form: an exception cannot close until its removal step is signed off                                                                                                                                                                        | R. Lee               | Due 07/10/2026       |
| 8       | Check every exception since 01/01/2025 for others past their end date                                                                                                                                                                              | R. Lee               | Due 07/17/2026       |
| 9       | Change xfer_ops so it can write pickup files but not read them back                                                                                                                                                                                | K. Fowler            | Due 07/31/2026       |
| 10      | Ask carriers whether rosters need the full license number, and drop it where they do not                                                                                                                                                           | S. Pruitt            | Due 08/14/2026       |
| 11      | **Proposed.** Confirm that the old xfer_ops password is deleted from the account, not only blocked by the key-only setting, and retire its vault entry. See section 7.                                                                             | Proposed: F. Choi    | Proposed: 06/30/2026 |
| 12      | **Proposed.** Save to the incident share the results that are now only described in the work log, listed in section 7. The Graylog search comes first: it keeps 12 months, so entries from November 2025 start to drop off this November.          | Proposed: F. Choi    | Proposed: 07/10/2026 |
| 13      | **Proposed.** Add password strength to actions 7 and 8: the form records that an exception password meets SEC-STD-04 section 3.6, and the check covers the passwords of exceptions still open. Nothing agreed so far deals with the weak password. | Proposed: R. Lee     | Proposed: 07/17/2026 |
| 14      | **Proposed.** Have someone who did not approve the exceptions review the results of action 8.                                                                                                                                                      | Proposed: N. Spencer | Proposed: 07/24/2026 |

Actions 1 to 10 were agreed at the closing meeting on June 23, 2026 and are listed as they stood on June 24. Actions 11 to 14 were added in this report and have not been agreed. Their owners and dates are suggestions.

#### 7. Limits and open questions

- **Who did it, and what became of the files.** The addresses belong to companies that rent servers, so they do not identify anyone. The logs show files leaving, not where they went next. No carrier had reported misuse by June 24, and the search for posted data was a basic one.

- **The old password.** The work log says xfer_ops was unlocked at 11:55 on June 17 “with no password set”. The server log shows the account’s password being unlocked at 11:44 and shows no step that deletes it (EV-01). The outside party knows that password. It cannot be used while the server is key-only, but its removal should be confirmed (action 11).

- **Findings that rest on the work log.** The results of these checks are described in the work log, but the output is not among the evidence items: the 12-month Graylog search, the host check, the checks of PGS-INT02 and the web portal, the vault review, the June 22 file comparison, the address lookups and the limit on the new key (action 2). The preliminary notice is not there either. A reader cannot recheck these from EV-01 to EV-05 (action 12).

- **Independence.** The Systems Administrator who led the investigation also made the configuration change under CHG-2025-118. For this report, the sign-ins, files and people were counted again directly from the evidence.

- **Period covered.** EV-01 ends at 12:00 Central on June 17. EV-02 covers only the three known addresses. Activity from any other address against other systems would not appear in it.

- **Contract notice period.** The carrier contracts are not in the incident file, so the 72 hours and the point they run from were not checked for this report.

- **One interrupted file.** The connection dropped on June 14 while RT_FLNT_20260602.csv was being read. The log gives 32,768 bytes for that read, more than the file’s 22,284, so it does not show how much arrived. The count is unaffected, because the whole file was taken on June 15.

- **Driver counts.** They come from an extract with names removed. A person holding licenses from two states would count twice. Whether any of the 8 drivers with no number also appears under another carrier cannot be told from the rosters taken, so the number of different people named is between 235 and 243.

#### Appendix A. Files accessed

All files were read by xfer_ops from 192.0.2.156. Times are Central, 2026, and show when the read began. Every read was complete except the one marked. The full path is /outbound/, the carrier code, the kind, then the file name. Sources: EV-01 for reads and times, EV-03 for sizes.

| **No.**                                                            | **File**                  | **Kind**   | **Size (bytes)** | **Taken (Central)**                      |
|--------------------------------------------------------------------|---------------------------|------------|------------------|------------------------------------------|
| **Blackjack Oil Transport, LLC (BLKJ)**: 18 files, 764,499 bytes   |                           |            |                  |                                          |
| 1                                                                  | drivers_BLKJ_20260601.csv | roster     | 8,137            | 06/14 02:31:12                           |
| 2                                                                  | drivers_BLKJ_20260608.csv | roster     | 7,919            | 06/14 02:31:13                           |
| 3                                                                  | SETTLE_BLKJ_202605.csv    | settlement | 419,183          | 06/14 02:31:14                           |
| 4                                                                  | RT_BLKJ_20260530.csv      | tickets    | 17,191           | 06/14 02:31:17                           |
| 5                                                                  | RT_BLKJ_20260531.csv      | tickets    | 18,726           | 06/14 02:31:19                           |
| 6                                                                  | RT_BLKJ_20260601.csv      | tickets    | 25,347           | 06/14 02:31:21                           |
| 7                                                                  | RT_BLKJ_20260602.csv      | tickets    | 28,976           | 06/14 02:31:22                           |
| 8                                                                  | RT_BLKJ_20260603.csv      | tickets    | 21,554           | 06/14 02:31:23                           |
| 9                                                                  | RT_BLKJ_20260604.csv      | tickets    | 27,364           | 06/14 02:31:24                           |
| 10                                                                 | RT_BLKJ_20260605.csv      | tickets    | 26,658           | 06/14 02:31:26                           |
| 11                                                                 | RT_BLKJ_20260606.csv      | tickets    | 15,589           | 06/14 02:31:27                           |
| 12                                                                 | RT_BLKJ_20260607.csv      | tickets    | 17,708           | 06/14 02:31:28                           |
| 13                                                                 | RT_BLKJ_20260608.csv      | tickets    | 22,953           | 06/14 02:31:29                           |
| 14                                                                 | RT_BLKJ_20260609.csv      | tickets    | 25,254           | 06/14 02:31:30                           |
| 15                                                                 | RT_BLKJ_20260610.csv      | tickets    | 24,933           | 06/14 02:31:32                           |
| 16                                                                 | RT_BLKJ_20260611.csv      | tickets    | 18,190           | 06/14 02:31:34                           |
| 17                                                                 | RT_BLKJ_20260612.csv      | tickets    | 22,681           | 06/14 02:31:35                           |
| 18                                                                 | RT_BLKJ_20260613.csv      | tickets    | 16,136           | 06/14 02:31:37                           |
| **Cimarron Valley Hauling, Inc. (CIMA)**: 17 files, 498,829 bytes  |                           |            |                  |                                          |
| 19                                                                 | drivers_CIMA_20260601.csv | roster     | 11,793           | 06/14 02:31:39                           |
| 20                                                                 | drivers_CIMA_20260608.csv | roster     | 12,013           | 06/14 02:31:40                           |
| 21                                                                 | RT_CIMA_20260530.csv      | tickets    | 17,843           | 06/14 02:31:43                           |
| 22                                                                 | RT_CIMA_20260531.csv      | tickets    | 19,217           | 06/14 02:31:44                           |
| 23                                                                 | RT_CIMA_20260601.csv      | tickets    | 46,490           | 06/14 02:31:46                           |
| 24                                                                 | RT_CIMA_20260602.csv      | tickets    | 42,671           | 06/14 02:31:47                           |
| 25                                                                 | RT_CIMA_20260603.csv      | tickets    | 37,116           | 06/14 02:31:48                           |
| 26                                                                 | RT_CIMA_20260604.csv      | tickets    | 29,467           | 06/14 02:31:49                           |
| 27                                                                 | RT_CIMA_20260605.csv      | tickets    | 31,600           | 06/14 02:31:51                           |
| 28                                                                 | RT_CIMA_20260606.csv      | tickets    | 27,775           | 06/14 02:31:52                           |
| 29                                                                 | RT_CIMA_20260607.csv      | tickets    | 22,844           | 06/14 02:31:54                           |
| 30                                                                 | RT_CIMA_20260608.csv      | tickets    | 35,895           | 06/14 02:31:54                           |
| 31                                                                 | RT_CIMA_20260609.csv      | tickets    | 29,876           | 06/14 02:31:55                           |
| 32                                                                 | RT_CIMA_20260610.csv      | tickets    | 31,694           | 06/14 02:31:56                           |
| 33                                                                 | RT_CIMA_20260611.csv      | tickets    | 44,160           | 06/14 02:31:58                           |
| 34                                                                 | RT_CIMA_20260612.csv      | tickets    | 39,229           | 06/14 02:32:00                           |
| 35                                                                 | RT_CIMA_20260613.csv      | tickets    | 19,146           | 06/14 02:32:02                           |
| **Flint Hills Crude Haulers, LLC (FLNT)**: 20 files, 702,529 bytes |                           |            |                  |                                          |
| 36                                                                 | drivers_FLNT_20260601.csv | roster     | 8,782            | 06/14 02:32:05; 06/15 23:05:30           |
| 37                                                                 | drivers_FLNT_20260608.csv | roster     | 9,023            | 06/14 02:32:07; 06/15 23:05:31           |
| 38                                                                 | drivers_FLNT_20260615.csv | roster     | 9,115            | 06/15 23:05:33                           |
| 39                                                                 | SETTLE_FLNT_202605.csv    | settlement | 308,208          | 06/14 02:32:08; 06/15 23:05:36           |
| 40                                                                 | RT_FLNT_20260530.csv      | tickets    | 17,077           | 06/14 02:32:11                           |
| 41                                                                 | RT_FLNT_20260531.csv      | tickets    | 13,861           | 06/14 02:32:13; 06/15 23:05:37           |
| 42                                                                 | RT_FLNT_20260601.csv      | tickets    | 24,359           | 06/14 02:32:14; 06/15 23:05:39           |
| 43                                                                 | RT_FLNT_20260602.csv      | tickets    | 22,284           | 06/14 02:32:16 (cut off); 06/15 23:05:40 |
| 44                                                                 | RT_FLNT_20260603.csv      | tickets    | 33,329           | 06/15 23:05:41                           |
| 45                                                                 | RT_FLNT_20260604.csv      | tickets    | 32,231           | 06/15 23:05:42                           |

… (the rest is in the original file)
