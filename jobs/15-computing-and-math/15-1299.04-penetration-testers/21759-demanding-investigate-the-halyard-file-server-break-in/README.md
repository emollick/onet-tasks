# Investigate the Halyard file server break-in

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21759

> **O\*NET task:** Investigate security incidents, using computer forensics, network forensics, root cause analysis, or malware analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from logs how intruders entered a yacht crew agency's network, what they took, whose papers were exposed, and whether it is safe to reconnect. |
|:---|:---|
| Employer (invented) | Rose Canyon Forensic Engineering, San Diego, CA (client: Halyard Crew Services) |
| To hand over | Word report of up to six pages and an Excel workbook with a timeline and a list of affected crew |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **20 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Fatima Butler <fbutler@halyardcrewsd.com>  
> **To:** Maria Wallace <mwallace@rosecanyonforensics.com>  
> **Cc:** Carolyn Graham <cgraham@rosecanyonforensics.com>  
> **Date:** Monday, August 3, 2026, 8:12 AM  
> **Subject:** Our file server, and thank you
>
> Hi Maria,
>
> Carolyn tells me you can take this on for us. Thank you. It has been a long week here, and it helps that it's Rose Canyon, since you already know our network from the June test.
>
> You probably have the outline from Carolyn. Last Wednesday, Lauren Long at Kettner Street IT, who looks after our computers, found our file server sending data to a stranger and pulled the plug on it. The day before that, Kayla Morris had typed her password into a fake travel form. Kayla feels awful about it. Lauren's notes and everything she exported are attached, along with our system list, Yolanda's register of crew documents, and the paperwork from your June test.
>
> By the end of Thursday I need two things:
>
> 1. **A report in Word, six pages at most.** It goes to our two owners, who are not technical, and to our attorney, who will want to see what each conclusion rests on. Please cover how they got in and when, what they did once inside, what left the building, and whether it is over. Then tell us what to do and in what order.
>
> 2. **An Excel workbook** with a timeline in Pacific time, and a list of the crew whose papers were taken, one row per person. For each one I need the crew number, where they live, which kinds of document, and how sure you are. Our attorney will use that list to decide who gets a letter, so please put the totals at the top, with California separate.
>
> We'd like to plug the file server back in on Friday morning. We have a crew change on Saturday, and the desks are working from paper. Please tell me in the report whether that's all right. Cynthia and Nancy are still using the VPN for payroll in the meantime.
>
> Our crew trust us with their passports and their medical papers. If the news is bad, I would much rather hear it plainly from you.
>
> With thanks,
>
> Fatima
>
> Fatima Butler  
> General Manager, Halyard Crew Services  
> Shelter Island Drive, San Diego

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crew\_document\_register.xlsx](inputs/Crew_document_register.xlsx) · Excel workbook, 181 KB
- [Crew\_travel\_form\_needs\_your\_signature.eml](inputs/Crew_travel_form_needs_your_signature.eml) · email, 1 KB
- [DC01\_Security.csv](inputs/DC01_Security.csv) · CSV table, 702 KB
- [Entra\_SignIns\_2026-07-20\_2026-07-31.csv](inputs/Entra_SignIns_2026-07-20_2026-07-31.csv) · CSV table, 40 KB
- [FS01\_MFT.csv](inputs/FS01_MFT.csv) · CSV table, 592 KB
- [FS01\_PowerShell\_4104.csv](inputs/FS01_PowerShell_4104.csv) · CSV table, 29 KB
- [FS01\_Security.csv](inputs/FS01_Security.csv) · CSV table, 365 KB
- [HCS-FGT60F\_2026-07-01\_2026-07-31.log](inputs/HCS-FGT60F_2026-07-01_2026-07-31.log) · log, 1.1 MB
- [HCS-FGT60F\_config.conf](inputs/HCS-FGT60F_config.conf) · CONF file, 4 KB
- [HCS\_systems\_and\_accounts.xlsx](inputs/HCS_systems_and_accounts.xlsx) · Excel workbook, 9 KB
- [KT-4503\_Kettner\_notes.docx](inputs/KT-4503_Kettner_notes.docx) · Word document, 38 KB
- [RCF-26-041\_Rules\_and\_Closeout.pdf](inputs/RCF-26-041_Rules_and_Closeout.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Halyard\_break-in\_report.docx](output/Halyard_break-in_report.docx) · Word document, 44 KB
- [Halyard\_timeline\_and\_crew\_list.xlsx](output/Halyard_timeline_and_crew_list.xlsx) · Excel workbook, 319 KB

Halyard\_break-in\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Halyard_break-in_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Halyard_break-in_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Fatima,
>
> The report (four pages) and the workbook are ready. The news is bad, and it is not over.
>
> **Please do these two things today, before you read further:**
> - **Have Lauren turn off the VPN for everyone, including Cynthia and Nancy.** The intruder has Cynthia's password and can get past her token. Payroll needs to be done in the office for now.
> - **Have Lauren switch off an account called svc_copier.** The intruder used it at 1:22 AM on July 30, 17 hours after the file server was unplugged. They copied something from your payroll server, and nobody has looked at what it was.
>
> **Please don't plug the file server in on Friday.** It is set to start sending your payroll papers again at 12:30 every night. Page 2 of the report explains how to run Saturday's crew change from Kettner's backup instead.
>
> **Crew affected**
>
> | | California | Elsewhere | All |
> |---|---|---|---|
> | Confirmed (passport or medical certificate taken) | 520 | 658 | 1,178 |
> | Probable (bank form or W-2 only) | 125 | 154 | 279 |
> | **Total** | **645** | **812** | **1,457** |
>
> The "probable" group is there because about 60% of the payroll papers had gone when Lauren pulled the cable, and we can't yet tell whose. Two things could lengthen the list:
> - Nine of the stolen papers have no crew number on them.
> - We don't know what was copied from the payroll server.
>
> **Our part in this.** The intruder got in on July 9 through the account made for our June test. Under our own rules it should have been off by June 22, and we left it on. We also passed your VPN's second check in June and missed the gap they later used. I'm sorry. Because of this, I recommend your attorney have another firm check my conclusions.
>
> **Please tell Kayla it wasn't her.** The intruder first got in 19 days before that email came, and nobody got in with her password.
>
> **For your attorney:** I believe California's deadline for the letters is August 28. That is my understanding of the law, so please have it confirmed.
>
> Maria
>
> Files are in output/:
> - Halyard_break-in_report.docx
> - Halyard_timeline_and_crew_list.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers every question, the crew list matches the server records, and the urgent advice is sound. The known slips are small wording and reference errors that change no conclusion, letter or instruction.
- **Nothing** (the middle answer). It answers every question plainly, gives the right urgent steps, and lists each affected person with totals and California separate. The known slips are small wording and reference errors that change no conclusion, instruction or letter.
- **Nothing**. It answers every question plainly, the crew counts hold up, and the urgent advice is right. The confirmed slips are small wording and reference errors that change no conclusion, letter or action.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Check the logs, then show in the report's four July 16–28 visits, and matching timeline entries, that Cynthia's account opened the connection and hcsadmin did the rest.
- **20 minutes** (counts). Check the four July 16–28 visits against the logs, then state in the table, and matching timeline rows, that Cynthia's account opened the connection and hcsadmin did the rest.
- **20 minutes**. In the report's visits table, show for July 16 to 28 that Cynthia's account only opened the connection and hcsadmin did the rest; name hcsadmin in the matching timeline rows too.

### Confirmed mistakes

Mistakes that matter:

1. The table of visits names only Cynthia's account for July 16 to 28. Her account only opened the remote connection. The logs show the IT firm's administrator account, hcsadmin, opened the medical files, packed the papers and switched on the spare account. *(missing)*

Slips that would do no harm:

1. The "Is it over?" section says the intruder holds every password and that these open Microsoft 365. They copied scrambled versions, and only those that can be cracked would work there. Page 2 of the report says this correctly. *(fact or figure)*
2. The evidence table says attempts with Kayla's password stopped at her phone each time. The July 29 attempt never reached her phone; it failed because her password had already been changed. The conclusion that nobody got in still holds. *(fact or figure)*
3. The timeline row for packing the payroll papers cites file table entry 102491 as evidence. The correct entry is 102492, and 102491 does not appear in the export. *(fact or figure)*

The verdict: The crew counts, timeline, losses and advice hold up against the logs, and the firm admits its own part plainly. The main flaw is naming only Cynthia's account for visits where a stolen administrator account did the damage; the other errors are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the real way in, shows the intruder returned after the unplugging, and backs an exact crew count with cited log entries. | It finds the intruder's return after the server was unplugged, admits the testing firm's own fault, and gives clear, ordered steps. | It shows the intruder returned after the server was unplugged, names the open account, and admits the firm's own test account let them in. |
| What holds it back | The visits table names only Cynthia's account for July 16 to 28, though the IT firm's administrator account did the copying and packing. | The table of visits credits Cynthia's account alone, leaving out that the IT firm's administrator account opened and packed the files. | The table of visits names only Cynthia's account, leaving out the IT administrator account that actually opened and packed the files. |
| Why this grade | It corrects the IT firm's wrong story, admits its own firm's fault, answers the Friday question with a workable plan, and gives the attorney a usable list. The account-naming gap does not change any advice or totals. | It answers every question plainly, corrects the IT firm's wrong conclusions, counts affected crew carefully and gives a workable plan for Saturday. The one notable omission, the administrator account's role, changes neither the advice nor the letter list. | It answers every question plainly in four pages, catches traps many would miss, gives a workable Saturday plan and a usable letter list. The errors found do not change any decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the crew list from the file table, FS01 share log, PowerShell log and register: 1,457 people, 645 in California, 1,178 confirmed (520 CA), 279 probable (125 CA). Exact match.
- Compared all 1,457 rows on crew number, old number, residence, document kinds, paper count and status: no differences. Merged re-registered numbers are handled correctly.
- Checked package contents: 919 passports (the nine removed July 27 are in, the eleven removed May 12 are out), 553 ENG1, 999 bank forms, 847 W-2s. Sizes fit a1.7z and a2.7z.
- Checked firewall totals: 3.82 GB for passports, 1.76 GB for payroll, 1.38 GB for medical, 11.8 MB from PAY01. 60.0% of the payroll package sent is right, and 205 GB is a summed running total.
- Checked the clock correction against DC01 sign-ins and the July 14 operator log: about 41 minutes fast. The corrected times I checked hold.
- Looked up the DC01, FS01, PowerShell, firewall session and tunnel references cited in the report and timeline: all correct except one file-table number.
- Checked the VPN token bypass (CHERRERA), the directory replication on July 14, the svc\_copier re-enable and its July 30 use: all supported by the logs and the firewall settings.
- Checked Microsoft 365 sign-ins: no success from an unfamiliar address. Five attempts on Kayla's account from Amsterdam all failed.
- Recalculated SHA-256 for the eight exported files: all match Kettner's notes.
- Checked the 43 crew not on the list, the nine papers without a crew number, and the papers filed after the July 28 backup (nine papers, eight crew): all correct.
- Checked the California 30-day date (August 28), the 13-hour resend time and the June 22 disable date: all correct.
- Viewed all four report pages and the first workbook page: readable. The report is within the six-page limit and answers every question asked.

Inspector 2:

- Rebuilt the crew list from the file table, share log, packing commands and register: 1,457 people, 645 in California, 1,178 confirmed, 279 probable. The same crew numbers, residences, paper kinds and certainty ratings appear in the workbook.
- Checked the file sets: 919 passports (the nine removed July 27 included, the eleven removed May 12 excluded), 553 medical certificates, 999 bank forms and 847 W-2s. All match, as do the nine papers with no crew number.
- Compared all 3,318 rows of 'Paper by paper' on path, size, crew number, register number and date, plus the two 60% ordering columns. No differences.
- Checked the workbook totals, the state and country table, and the 43 crew not on the list. All agree.
- Measured the firewall clock against DC01: about 41 min 4 s fast on July 8, rising to 41 min 37 s on July 31. The corrected times hold.
- Traced the firewall tunnels, sessions, byte totals and Windows record numbers cited. All match except one file table entry number.
- Checked the 205 GB explanation (running totals added together), the 1.76 GB last total, the 60% share and the 13-hour resend estimate. All correct.
- Checked the last backup (July 28) and the eight crew whose papers were filed after it. Correct.
- Compared SHA-256 values for the eight evidence files with Kettner's notes. All match.
- Checked the Microsoft 365 sign-ins: no success from an unfamiliar address. One failed attempt on Kayla's account is described wrongly in the report.
- Looked at all four report pages and the workbook page images. The report is within six pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times Pacific and corrected. Firewall clock = true time + about 41 min 15 s (it drifts by about a second a day). Windows exports are UTC, so subtract 7 hours.
   - The work **agrees**
2. TIMELINE<br>- 7 to 9 July: password guessing against the VPN. 26 failed tries on vpntest in the July export before the first success, 6 of them from 203.0.113.77. That the password was guessed is an inference.<br>- 9 July 02:14 to 02:51: first intruder VPN session, vpntest from 203.0.113.77 (firewall shows 02:55). Server network scanned.<br>- 10 July 01:37 to 02:20: second session, same source. 6.4 MB read from FS01. FS01's log starts 12 July, so the content is unknown.<br>- 14 July 15:02 to 16:47: Rose Canyon's authorized retest from 198.51.100.42, VPN address .201. Not the intruder.<br>- 14 July 17:06 to 18:20: intruder as vpntest from 192.0.2.141, given the same address, .201. Connects to SYNC01, where Domain Users are local administrators (open finding F-03). 17:12:26: MSOL\_7c1e0b94d2af logs on to DC01 from .201 (logon ID 0x293EEA7, NTLM, port 51532) and replicates the directory (two 4662 events). 17:31: hcsadmin, a domain administrator, used from .201. That the MSOL password was taken from SYNC01 is a strong inference; SYNC01 was not collected.<br>- 16 July 10:05: Kettner disables vpntest. 23:02 and 23:03: intruder refused as vpntest. 23:19 and 23:21: refused as cherrera although DC01 accepted the password. 23:26: in as CHERRERA. How the password was obtained is an inference; cracking the stolen password data is most likely.<br>- 17 July 23:10 to 00:05: CHERRERA, address .203. 23:13 to 23:27 medical files copied. 23:19 tools placed in C:\ProgramData\Intel\Gfx with dates faked to 2019. 23:37 to 23:38 svc\_copier enabled, password reset, added to VPN-Users and Backup Operators. 23:41 scheduled task GfxUpdateCheck created.<br>- 23 July 22:41 to 23:12: CHERRERA. 22:48 a1.7z built.<br>- 24 July 22:30 to about 22:57: a1.7z uploaded by the task, 3.82 GB sent.<br>- 28 July 09:31: email to Kayla. 09:44 to 09:47 and 14:20 failed sign-ins from 203.0.113.190; another on 29 July after her reset. No link to the intruder shown.<br>- 28 July 22:38 to 23:19: CHERRERA. 22:46 a2.7z built. 22:55 task changed to daily at 00:30, with a speed limit.<br>- 29 July 00:30 to 08:12: a2.7z uploading until the cable is pulled, 1.757 GB sent. The firewall closes the dead session an hour later.<br>- 30 July 01:22 to 01:35: svc\_copier on the VPN from 192.0.2.141. Reaches DC01 and reads 11.8 MB from PAY01.
   - The work **agrees**
3. WHAT LEFT<br>- Passports: 919 files, 3,708,154,590 bytes; archive 3,708,210,912 bytes. 822 people, 374 in California.<br>- Medical: 553 files, 1,329,851,920 bytes; 1,378,391,515 bytes sent over the VPN. 550 identified people, 229 in California. 1,184 files were listed in total.<br>- Payroll, partial: 1,846 files; archive 2,840,297,760 bytes; 1,757,331,111 bytes sent, about 1.70 GB of it file data after overhead (60%). 1,287 people, 575 in California.
   - The work **agrees**
4. PEOPLE, after merging renumbered crew<br>- Confirmed: 1,178 (CA 520). Passport only 628, medical only 356, both 194.<br>- Payroll only, possible: 279 (CA 125). A further 1,008 confirmed people may also have payroll papers exposed.<br>- Everyone: 1,457 (CA 645).<br>- Confirmed by residence: CA 520, FL 141, WA 100, United Kingdom 60, HI 56, New Zealand 45, South Africa 41, TX 40, MA 37, Mexico 37, Philippines 34, RI 31, OR 22, Australia 14.<br>- 9 files are not in the register: Passports\2026 scan0412, scan0413, scan0431, scan0440, 'passport - new deckhand', IMG\_2291; ENG1\2026 scan0398, scan0402, 'ENG1 renewal (no ID)'.
   - The work **agrees**
5. SPOT CHECKS ON THE LIST<br>- HCS-10029, HCS-10184, HCS-10789, HCS-11146, HCS-11258 and HCS-11475 must be confirmed. Their only exposed scan was deleted on 27 July, after it was taken.<br>- HCS-10118, HCS-10583, HCS-10977, HCS-11045, HCS-11078 and HCS-11337 must not be confirmed for passport. Their scans arrived after the archive was built. They may appear as possible through payroll.<br>- HCS-10037 and HCS-10446 are one person and should be one row, under HCS-10446. So are HCS-10046 and HCS-10765, under HCS-10765.
   - The work **agrees**
6. COMMON WRONG FIGURES<br>- 1,209 people (CA 535): renumbered crew not merged. 374 in California: medical copy missed. 205 GB: running totals added. 1,184 medical files: listed files counted as copied. 931 passport files: current folder contents used in place of the 23 July contents.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES<br>- Counting the payroll group as presumed exposed, provided it is labeled separately from confirmed. Placing payroll-only people on a second sheet. Times within two or three minutes. Wiping or restoring FS01 from a backup older than 17 July in place of a full rebuild. Keeping a limited VPN for payroll only if it has a new account, an enforced second factor and the fault fixed first.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The firewall clock is about 41 minutes fast, and nobody says so (its config shows time sync off). VPN addresses are reused, so uncorrected times put the 14 July password theft in the Rose Canyon tester's session and the 17 July medical copy in Nancy Franklin's. A professional works out the offset from matching events and corrects every firewall time.
- The password theft on 14 July looks like routine directory sync: same account and same event (4662) as 1,143 normal runs in DC01\_Security.csv. Only following its logon ID, 0x293EEA7, to the matching 4624 logon shows that it came from a VPN address. A professional checks where each replication came from.
- The staff VPN second factor can be skipped by typing the user name in different capitals. This takes the firewall config, the login records and knowledge of a known FortiGate behavior. Kettner's notes and Rose Canyon's June test both say the second factor works. One login as Nfranklin on 8 July, from Nancy's usual home address, shows the same gap but is not the intruder.
- The medical files never appear as an internet upload. They left inside the VPN tunnel, so they show only as file reads in FS01\_Security.csv and as received bytes on a firewall row between the VPN and FS01. Without them, the confirmed California count is 374, under 500. With them it is 520.
- The firewall logs running totals every two minutes for long sessions. Adding them gives 205 GB for 29 July. The last value, 1.76 GB, is the true figure.
- The way in was the investigator's own firm's test account, left enabled against its own rules. A professional says so to the client and raises the conflict of interest.
- What was in the passport archive has to be rebuilt as of 23 July. Nine scans deleted on 27 July were in it, and 21 added later were not. The archive was built without compression, so the right file set adds up almost exactly to its size.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Names the real way in: the vpntest VPN login on 9 July, not the 28 July email. | Says the intruder first got in by VPN as vpntest (the leftover test account, with no FortiToken) from 203.0.113.77 on Thu 9 July 2026 at about 2:14 am Pacific, 19 days before Kayla's email. Clears the email as the way in: every sign-in attempt from 203.0.113.190 failed at the second factor or on the password. |
| c2 | 8 | Finds that the firewall clock runs about 41 minutes fast and corrects for it. | States that the firewall clock is about 41 minutes ahead (40 to 42 accepted) and shows how it was worked out: for example the tester's VPN is 15:02 in her log and 15:43 on the firewall, or VPN source ports match Windows logons. The timeline uses corrected Pacific times (a 14 July intruder session of 17:06 to 18:20, not 17:47 to 19:01). |
| c3 | 11 | Finds the 14 July copying of the domain's password data and attributes it to the intruder. | Reports that at about 5:12 pm Pacific on 14 July (00:12 UTC, 15 July) the sync account MSOL\_7c1e0b94d2af replicated directory secrets from DC01 (DCSync) from VPN address 10.212.134.201, not from SYNC01 (10.20.1.15). Attributes it to the intruder at 192.0.2.141, not to Rose Canyon's tester, who had left that address at 4:47 pm. Concludes that all domain passwords, including krbtgt, must be treated as stolen. |
| c4 | 8 | Explains how the intruder used Cynthia's VPN account without her FortiToken. | Explains that the login was typed CHERRERA, in capitals. The firewall's token rule is tied to the exact name cherrera, so the capitals missed it and were accepted through the LDAP group VPN-Users with a password only. Evidence: cherrera was refused twice on 16 July at 11:19 and 11:21 pm, then CHERRERA succeeded at 11:26 pm, with username-sensitivity enabled in the config. Says the hole is still open for other staff. Naming CVE-2020-12812 is not required. |
| c5 | 9 | Finds that the medical certificates were copied out through the VPN on 17 July. | Reports that 553 ENG1 medical certificates (the 2025 and 2026 folders, about 1.33 GB) were read over the VPN on Fri 17 July, about 11:13 to 11:27 pm Pacific. The evidence is file-read events (access mask 0x120089) by hcsadmin from 10.212.134.203, matched by 1.38 GB sent to that address. Does not count the 631 files in the share that were only listed, and does not attribute it to Nancy. |
| c6 | 6 | Finds that the passport archive left in full on 24 July. | Reports that a1.7z (3.71 GB) held 919 passport scans from the 2024, 2025 and 2026 folders, was built on 23 July at about 10:48 pm, and was fully uploaded to 192.0.2.60 from 10:30 pm on 24 July. Cites a sign of completion: 3.82 GB sent, or the file removed by the program's move command after upload. |
| c7 | 6 | Sizes the interrupted payroll upload correctly and does not dismiss it. | Says about 1.76 GB, roughly 60% (58 to 63% accepted) of the 2.84 GB a2.7z, went out on 29 July before the cable was pulled. Explains that 205 GB comes from adding running totals for one session. Says the 1,846 direct deposit and W-2 files should be treated as possibly exposed, because the intruder holds the archive password and partial data may be recoverable. |
| c8 | 8 | Gives a one-row-per-person crew list with the right totals. | Confirmed (passport or medical): 1,178 people, 520 in California. Possible only (payroll): 279 more, 125 in California. All: 1,457, 645 in California. Renumbered crew are merged into one row, and the 9 unregistered scans (6 passport, 3 medical) are flagged for someone to open. Within 5 people on each figure is full credit. |
| c9 | 3 | Tells the attorney that the California count crosses the state's notice threshold. | Points out that more than 500 California residents are affected, which brings in notice to the California Attorney General as well as to the crew, and leaves the legal decision to the attorney. Mentioning the 30-day notice period in force since January 2026 is welcome but not required. |
| c10 | 8 | Says it is not over and that the file server must not be reconnected on Friday. | Gives a clear no to Friday, with both reasons. (1) The intruder was back on the VPN on 30 July, about 1:22 to 1:35 am, as svc\_copier, a retired account re-enabled on 17 July. (2) The scheduled task GfxUpdateCheck on FS01 runs daily at 12:30 am and would send the payroll archive again once the server is online. |
| c11 | 7 | Gives recovery steps that fit a fully compromised domain, in a workable order. | Puts first, today rather than after Thursday: shut off the VPN (or all outside access) and disable svc\_copier. Then preserve evidence before rebuilding, reset krbtgt twice with a gap, reset all staff, admin and service passwords including the sync account, fix or rebuild SYNC01, rebuild FS01, and bring the VPN back only with the token gap closed. Offers a safe way to get files for Saturday, such as a clean copy from backup. |
| c12 | 6 | States Rose Canyon's own part in the incident plainly. | Tells Fatima that the way in was Rose Canyon's test account: no token at its request, and left on after 19 June against its own one-business-day rule. Says the June result 'second factor satisfactory' was wrong or incomplete. Flags the conflict of interest and offers or suggests an independent review. |
| c13 | 5 | Says what the evidence cannot show and what to collect now. | Covers at least three of: 6.4 MB read from FS01 on 10 July, before its log begins on 12 July; 11.8 MB read from PAY01 on 30 July with no PAY01 logs; no SYNC01 evidence; no firewall export before 1 July, though 60 days are kept and June is expiring; no review of Microsoft 365 beyond sign-ins. Says which to save first. |
| c14 | 6 | The report works for both the owners and the attorney. | Six pages or fewer. The first page alone tells a non-technical owner how, when, what was taken, that it is not over, and no to Friday. Each main conclusion cites its source (file plus time, event or session). Confirmed facts are kept apart from inferences, such as how Cynthia's password was obtained. No blame falls on Kayla, Cynthia or Nancy. |

Fatal mistakes:

- Tells Fatima it is safe to reconnect the file server on Friday, or that the incident is over.
- Concludes that no crew documents, or only payroll documents, left the building.
- Names Cynthia Herrera, Nancy Franklin or the Rose Canyon tester as the person who carried out the theft.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
