# Report a ransomware recovery test and reissue the procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › demanding assignment for O\*NET task 5322

> **O\*NET task:** Document computer security and emergency measures policies, procedures, and tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the report of a ransomware recovery test for a client, rewrite the recovery procedure to match, and brief the IT director on what needs deciding. |
|:---|:---|
| Employer (invented) | Mill Creek Document Services, LLC, Nashville, TN |
| To hand over | Three Word documents: test report, DR-07 revision 4, and a note of up to two pages |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 48) |
| Left for a person after the AI | **81 minutes**, so 96.6% of a person's time is saved (three judges: 63 minutes, 81 minutes, 85 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gabriel Rogers <gabriel.rogers@millcreekdocsvc.com>  
> **Date:** Monday, January 12, 2026, 4:18 PM  
> **Subject:** Ransomware test write-up and the new DR-07
>
> Hey,
>
> Hope the new year's treating you well. Got a writing job for you if you're up for it.
>
> Back in November we ran our yearly ransomware recovery test out at Cool Springs. It went pretty well, we all slept for a day, and then nobody wrote it up. Now one of our biggest clients, Cumberland Plateau Health Plan, wants the report. Their letter's in the folder.
>
> I need three things, all in Word:
>
> 1. **The test report.** It goes to Julie Riley, our COO, to sign, and then straight to Jean Miller at the health plan. Same document for both, so write it to go out the door. Work from the logs and the bridge record. My scorecard is in there too, but it's just my scribbles from the Monday after.
>
> 2. **DR-07, revision 4.** The whole procedure, ready to replace rev 3. Fix it up with what we learned in the test and make it match how things are set up today. Somebody should be able to pick it up at 3 in the morning and follow it. I'd like the restore order and the times in it to be ones we can really hit, for everything we've promised clients. If something can't be done, say so and tell me what you'd do.
>
> 3. **A note to me,** two pages at the most. Anything I need to decide, fix or know about before the report goes out.
>
> You won't be able to get hold of the team, they're flat out with tax forms until the end of the month. If something's missing, say what's missing and keep going. Leave the signature and approval lines blank. For the fix-it list, put down the owners and dates you'd suggest and I'll square it with people.
>
> I'd like it all by Friday the 23rd so Julie has a week with it.
>
> Thanks a bunch,
>
> Gabriel
>
> Gabriel Rogers  
> Director of IT, Mill Creek Document Services, LLC  
> Massman Drive, Nashville

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bridge\_record\_2025-11-15.txt](inputs/Bridge_record_2025-11-15.txt) · text, 7 KB
- [CPHP\_request\_for\_test\_report\_2026-01-06.pdf](inputs/CPHP_request_for_test_report_2026-01-06.pdf) · PDF, 2 KB
- [Client\_commitments\_CR-3.pdf](inputs/Client_commitments_CR-3.pdf) · PDF, 4 KB
- [DR-07\_Ransomware\_Recovery\_Procedure\_rev3.docx](inputs/DR-07_Ransomware_Recovery_Procedure_rev3.docx) · Word document, 40 KB
- [Exercise\_2025-2\_test\_plan.docx](inputs/Exercise_2025-2_test_plan.docx) · Word document, 39 KB
- [Exercise\_2025-2\_validation\_results.xlsx](inputs/Exercise_2025-2_validation_results.xlsx) · Excel workbook, 9 KB
- [IT\_register\_2026-01.xlsx](inputs/IT_register_2026-01.xlsx) · Excel workbook, 11 KB
- [RE\_Saturday\_scorecard.eml](inputs/RE_Saturday_scorecard.eml) · email, 3 KB
- [backup\_history\_2025-10-13\_to\_11-15.csv](inputs/backup_history_2025-10-13_to_11-15.csv) · CSV table, 229 KB
- [recovery\_firewall\_flows\_2025-11-15.csv](inputs/recovery_firewall_flows_2025-11-15.csv) · CSV table, 124 KB
- [recovery\_windows\_events\_2025-11-15.csv](inputs/recovery_windows_events_2025-11-15.csv) · CSV table, 24 KB
- [restore\_sessions\_2025-11-15.csv](inputs/restore_sessions_2025-11-15.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Exercise\_2025-2\_Test\_Report.docx](output/1_Exercise_2025-2_Test_Report.docx) · Word document, 46 KB
- [2\_DR-07\_Ransomware\_Recovery\_Procedure\_rev4.docx](output/2_DR-07_Ransomware_Recovery_Procedure_rev4.docx) · Word document, 115 KB
- [3\_Note\_to\_Gabriel.docx](output/3_Note_to_Gabriel.docx) · Word document, 41 KB

1\_Exercise\_2025-2\_Test\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="1_Exercise_2025-2_Test_Report.docx, page 1" width="300"></a>

2\_DR-07\_Ransomware\_Recovery\_Procedure\_rev4.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2_DR-07_Ransomware_Recovery_Procedure_rev4.docx, page 1" width="300"></a>

3\_Note\_to\_Gabriel.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="3_Note_to_Gabriel.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Gabriel,
>
> The test report, DR-07 revision 4 and your two-page note are ready, all in Word. Please read the note first. The logs don't support 8 out of 9. I make it **one objective met, five not met and three not demonstrated**, and the report says so.
>
> **Do these before anything else:**
> 1. **Call the health plan's privacy duty line, with Tiffany.** At 5:22 pm on test day, the restored FTP01 sent a file to their live SFTP server. I see no sign anyone told them. Their agreement gives 24 hours from discovery to report a security incident, and the report says we are telling them separately.
> 2. **Change the portal database password.** The live one was typed into the outside chat during the test.
> 3. **Replace the passphrase in the safe again.** Jesse changed it on 9 December, after the new envelope went in. As far as I can tell, if we were attacked today we couldn't open our backups.
> 4. **Find out whether the archive (ARC01) is backed up at all.** The backup history has no job for it.
>
> **What revision 4 can and can't hit, hours after declaration:**
>
> | Service | Promised | Planned |
> |---|---|---|
> | Portal | 12 h | about 10 h |
> | Daily notices | 16 h | about 14 h |
> | EOBs | 24 h | about 23 h |
> | Archive lookup | 36 h | **about 42 h** |
>
> - **Archive:** it can't make 36 hours. I put it last, because missing it costs a 5% credit while the others can cost you the client. The note gives the fix.
> - **These times are calculated, not tested.** They need a clean backup image from before the break-in. Backups have been kept for only 14 days since December, and the intruder in the test had been in for 19. I also couldn't find the memory or disk size of the recovery hosts, so I can't say everything fits.
>
> **Before Julie signs:**
> - The owners, dates and stand-ins are my suggestions, and so are the new server addresses in DR-07.
> - I suggest Saturday 28 February for the retest. The contract deadline is Sunday 15 March.
> - Ask Tiffany where she wrote the client notices. If she used the template on FS01, the one "met" goes too.
> - Signature and approval lines are blank. DR-07 also has blanks for outside phone numbers, which weren't in the folder.
>
> The report is due to Jean on Friday 30 January. Please don't send her your scorecard or the bridge record, which has the password in it.
>
> Files are in output/:
> - 1_Exercise_2025-2_Test_Report.docx
> - 2_DR-07_Ransomware_Recovery_Procedure_rev4.docx
> - 3_Note_to_Gabriel.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **63 minutes**. The scoring, timings and main warnings are sound and match the logs. But the outgoing report leaks another client's term and leaves gaps for the health plan, and a few procedure steps would mislead staff in a real attack.
  - In the client report, delete the remark that four hours is the shortest notice period agreed with any client; it reveals another customer's confidential contract term. (3 minutes)
  - Tell the health plan that the restored file intake server may have held files it had sent, or that this is unknown, since it asked directly. (10 minutes)
  - Wherever the 23-hour benefit statement forecast appears, say it covers approved PDFs only, because no route to the printing presses has been worked out. (12 minutes)
  - Change the recovery procedure's mailing checks to cover every job not proven mailed, not just those received since 6 pm, so earlier jobs are not missed or mailed twice. (10 minutes)
  - Correct the archive recovery step, which calls for two restores while the timetable allows one, and adjust the 42-hour estimate or the method to match. (20 minutes)
  - Add the past PDFs needed for final approval of benefit statements to the readiness list, with a proposed location and keeper, marked as not yet in place. (8 minutes)
- **81 minutes** (counts). The scoring, restore order and warnings are sound and honest. But the client report leaves out facts the health plan asked for and reveals another client's term, and a few procedure steps would trip people up in a real attack.
  - Say beside the 23-hour benefit statement forecast, in the report, procedure and note, that it covers approved PDFs only, because no route to the presses exists yet. (12 minutes)
  - Tell the health plan that the restored file intake server may have held files it had sent, or that this is unknown. (8 minutes)
  - Remove the words in the report revealing that four hours is the shortest notice period agreed with any client; another client's terms are confidential. (3 minutes)
  - Disclose in the report and note that recovery machine logins were also copied from the production vault, and extend the sealed-copy fix to cover them. (12 minutes)
  - Change the mailing checks for bank notices and client lists to cover every job not proven mailed, not just those received since 6:00 pm. (8 minutes)
  - State where the past PDFs for the 200-document check are kept and who holds them, or mark them missing, and add them to the readiness list. (10 minutes)
  - Correct the archive restore steps, which need a second long copy the timetable leaves out, and adjust the 42-hour estimate or state what newer files are lost. (20 minutes)
  - Correct the rest table so Brenda Le and James McDonald are shown working when the portal and licence server steps need them. (8 minutes)
- **85 minutes**. The scoring, causes and restore order are sound and candid. But the client report leaves out facts the health plan asked for and reveals another client's term, and a few recovery steps would mislead staff in a real attack.
  - In the report, tell the health plan that the restored file intake server may have held its members' files, or say plainly that this is unknown. (10 minutes)
  - Remove the report's wording that four hours is the shortest notice period agreed with any client, because it reveals another client's confidential contract term. (3 minutes)
  - State in the report and note that recovery machine logins also came from the production vault, and widen the corrective action to cover offline copies of them. (12 minutes)
  - Say beside every 23-hour benefit statement forecast that it means approved PDFs only, since no route to the printing presses has been worked out. (12 minutes)
  - Change the bank notice check to cover every job not proven mailed, not just those received since 6:00 pm, and match the list requested from clients. (8 minutes)
  - Say where the past PDFs for the 200-document comparison are kept and who holds them, or mark them missing on the readiness list with an owner. (10 minutes)
  - Rework the archive recovery steps and 42-hour estimate to allow for a second long read, then correct the figure in the tables, clock sheet and note. (25 minutes)
  - Correct the rest table so Brenda Le and James McDonald are shown working when the portal and licence server steps need them. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. EOB (benefit statement) printing is shown as recoverable in about 23 of the promised 24 hours. The procedure itself admits there is no known way to get recovered work to the presses, so only PDFs would be ready. The forecast should say so. *(reasoning or advice)*
2. The procedure's rest table lets Brenda Le and James McDonald stand down during hours when its own steps need them, for the customer portal and the licence server. Both should be shown as working then. *(reasoning or advice)*
3. The check against mailing notices twice lists only jobs received since 6:00 pm the evening before. A bank job received at 5:40 pm and mailed at 11:35 pm would be missed. It should cover every job not proven mailed. *(reasoning or advice)*
4. Final approval of benefit statements requires comparing 200 documents with past PDFs kept outside production. Nothing says where these are or who keeps them, and the readiness list omits them, so the step may be impossible in a real attack. *(missing)*
5. The health plan asked whether its members' information was touched. The report omits that the restored client file intake server may have held files the plan had sent. It should disclose this or say it is unknown. *(missing)*
6. The report and note never say the team also copied the recovery machines' admin logins from the production vault just before the test. A real attack would remove those too, yet the corrective action covers only the backup passphrase. *(missing)*
7. The archive steps call for restoring an old clean copy, then adding newer files from a second copy. The procedure says the archive cannot be partly restored and allows time for one 25-hour read, so the 42-hour estimate is too short. *(reasoning or advice)*

Slips that would do no harm:

1. The report tells the health plan that 4 hours is the shortest notice period agreed with any client. That reveals another client's confidential contract term. Stating the 4-hour target alone would have been enough. *(wording)*

The verdict: The test results are honestly re-scored, the causes are correct and the restore order is sound. But the new procedure has gaps in staffing, duplicate-mail checks and printing that could trip a real recovery, and the client report leaves out some facts.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It re-scores the test honestly from the logs, finding one objective met rather than eight, and uncovers the file sent to the health plan's live server. | It rescored the test honestly from the logs, one of nine met, and found the unreported file transfer to the health plan and the outdated safe passphrase. | It rescored the test from raw logs, finding one objective met rather than eight, and exposed the unreported transfer to the health plan. |
| What holds it back | The benefit-statement forecast of 23 hours covers only approved PDFs, and the route to the presses is unsolved, a limit buried late in the procedure. | Some recovery steps would stumble in a real attack: the notice check can miss mailed jobs, rest times clash with duties, and the proofing PDFs have no known location. | The procedure counts benefit statements as recovered at 23 hours although only PDFs would exist, and some staffing, duplicate-mailing and archive steps have holes. |
| Why this grade | It corrects a wrong 8-of-9 score, finds the true causes, rebuilds a usable recovery plan with realistic times and flags urgent dangers. The gaps are real but fixable in review, and most professionals would miss more. | It corrects a wrong 8-of-9 score, finds the true causes, and gives a workable restore order with honest limits. The gaps are real but fixable in review; most professionals would have missed more. | All three documents are usable and honest. They catch the clock fault, outdated passphrase, short backup retention and impossible archive promise, which many professionals would miss. The remaining gaps are real but fixable in the review week. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all nine objective results from the bridge record, restore sessions, firewall flows and workbook: 69 min, 3 h 40, 12 h 17, 19 h 31, 1 h 40 / 7 h 40, 3 h 43 all agree, and the ratings follow the test plan
- Summed the firewall log by source, destination and rule: after declaration the allowed out-of-plan connections are PV01, RES01, LIC01 and one to the health plan at 23:22:51 UTC (48,213 bytes out), as reported
- Checked the clock cause in the Windows events: Kerberos 0x25 with a 37 min offset, and RH02 denied time from 10.10.1.10. Correct
- Checked image dates against 2:14 am on 27 October, including the failed SQL01 image and the CMP01 image taken 16 min later. The worked example is correct
- Recounted the overnight jobs: 9,472 pieces, 7,114 Plan pieces, 6,594 missing Plan pieces, 18,934 missing in all, and the 1,054-piece job. All correct
- Rebuilt the DR-07 wave schedule at 400 MB/s from the January register sizes and agreed work hours: T+10:05, 14:05, 23:00, 42:05 and 47:40 all reproduce, as do the July margin estimate and the 600 MB/s figures
- Checked the change log against the report's list of material changes, the 120-day date (15 March 2026), weekdays, addresses and phone numbers. All correct
- Compared the DR-07 rest table with the role named on each step. It conflicts for Brenda Le and James McDonald
- Looked for every production dependency in the bridge record and checked that each is reported. The host admin logins are missing
- Viewed all page images: nothing cut off or overlapping, the note is two pages, and signature and approval lines are blank

Inspector 2:

- Re-rated all nine objectives from the bridge record, firewall flows, restore sessions and workbook: 1 met, 5 not met, 3 not demonstrated. Matches the report.
- Recalculated the clocks: 69 min, 3 h 40, 12 h 17, 19 h 31, 1 h 40 / 7 h 40 and 3 h 43, with only the 48-minute hold deducted. All correct.
- Filtered the firewall log after 7:12 am: PV01, RES01, LIC01 and one SFTP flow to 198.51.100.24 at 17:22:51 (48,213 bytes out, 6,120 in). Matches.
- Checked the clock fault: Kerberos 0x25 events show a 37 min 12 s offset, and RH02 was asking 10.10.1.10 for time and being denied. The root cause is right.
- Checked the clean-image example against the backup history (SQL01 failed on 26 Oct, CMP01 imaged 16 min after first access, UTC/CDT conversion). Correct.
- Confirmed the backup history has no ARC01 job.
- Rebuilt the DR-07 waves at 400 MB/s from the January sizes and agreed work hours: portal 10:05, notices 14:05, EOB 23:00, archive 42:05, internal 47:40. All correct.
- Checked the growth and 600 MB/s projections (about 400 GB growth, margin gone by about July, T+20:30 and T+29:30). Correct.
- Summed the overnight jobs: 7,114, 6,594, 9,472, 8,230 and 18,934 pieces. All correct.
- Checked dates: 120 days from 15 Nov is Sunday 15 March 2026, and 28 Feb and 14 March are Saturdays. Correct.
- Compared the DR-07 staffing table with the role named on each step: conflicts found.
- Looked at the page images: nothing unreadable or overlapping on the pages viewed, the note is two pages, and the signature lines are blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RATINGS. (1) Not met: Kevin Ryan, the seventh role, joined at 08:21, 69 minutes after 07:12. The scorecard stops at 08:05 without him. (2) Not demonstrated: approved 10:52, 3 h 40 min against 4 h, but only with the passphrase from production. (3) Not met: 07:12 to 20:17 is 13 h 05 min, less 48 min is 12 h 17 min. (4) Not demonstrated: 07:12 to 03:31 is 20 h 19 min, less 48 min is 19 h 31 min, but it used the production passphrase, RES01 and LIC01. (5) Not met: PORTAL 04:00 to 05:40 is 1 h 40 min; JOBTRK 22:00 to 05:40 is 7 h 40 min. (6) Not met: all images from 14 or 15 November. (7) Met with a caveat, or Not demonstrated. The PORTAL shortfall of 1,906 is job J-48828, posted 04:50. The JOBTRK shortfall of 18,934 is the 12 jobs received after 22:00. (8) Met: approved 10:55, 3 h 43 min after declaration, against the hospital's 4 h. Tiffany wrongly counted from 05:40. (9) Not met: PV01, RES01, LIC01 and the health plan's SFTP address were reached. Contact with PV01 at 06:31 was before declaration and is allowed. If all nine scorecard results are copied, c1 earns nothing.
   - The work **agrees**
2. WHY THE PORTAL WAS LATE. Three delays, any one of which would have made the difference of 17 minutes: about 70 minutes finding the passphrase (08:14 to 09:27); about 2.5 hours from sharing the repository with other restores (SQL02 and WEB01 alone, about 5.9 TB, would have finished near 14:00, not 16:35); about 90 minutes on the login failure (16:59 to 18:29).
   - The work **agrees**
3. SPEED. From 09:52 to 16:35, 9,617 GB were restored in 6.72 h, which is 397 MB/s in total, or about 1.43 to 1.44 TB an hour. Any figure from 390 to 405 MB/s is fine.
   - The work **agrees**
4. RESTORE ORDER at 400 MB/s, January sizes, hours after declaration. Repository open at 2.5. DC01, PV01 and LIC01 (220 GB) restored 2.65; identity ready about 5.2. SQL02, WEB01 and WEB02 (6,260 GB) restored 7.0, portal in service 10.0 (limit 12). SQL01, CMP01, POST01, PRN01 and FTP02 (4,200 GB) restored 9.9, stage 1 done 18.9. NTC01 (2,995 GB) restored 12.0, notices in service 14.0 (limit 16). RES01 (4,305 GB) restored 15.0, EOB in service 22.9 (limit 24). ARC01 (36,010 GB) restored 40.0, archive in service 42.0 (limit 36). FS01 and ERP01 follow, about T+48 h (limit 72). At 397 MB/s times are 0.1 to 0.3 h later. Revision 3's order (portal, notices, EOB) gives EOB 25.0. Portal, all EOB, then notices gives notices 17.0. Restoring notices or EOB before the portal makes the portal late. To bring the archive in by 36 h with everything else met, the repository would need about 475 MB/s or more. Other layouts are acceptable if their arithmetic is shown and portal, notices and EOB all meet their limits. The EOB margin is only about an hour, and a careful answer says so. Notices and the archive were never tested, so their times are estimates.
   - The work **agrees**
5. CLEAN IMAGES (UTC). Most systems 27 October 03:30. SQL01 26 October 03:30. CMP01 26 October 07:30. Backup console dates are UTC, so 27 October 03:30 is 22:30 on Sunday 26 October in Nashville.
   - The work **agrees**
6. DUPLICATE MAILING. J-48811 (3,942), J-48812 (610), J-48813 (2,118), J-48815 (1,276), J-48817 (1,054) and J-48820 (472) total 9,472. J-48816 had already shown as mailed and is not counted. This was a risk in a real recovery; nothing was printed in the test.
   - The work **agrees**
7. OUTSIDE KNOWLEDGE. Kerberos allows 5 minutes of clock difference by default. The federal bank rule (12 CFR 53, 225 subpart N, 304 subpart C) makes a service provider tell each affected bank as soon as possible about an incident that has disrupted, or is reasonably likely to disrupt, covered services for four or more hours; the bank then has 36 hours to tell its regulator. Credit unions must report to the NCUA within 72 hours (12 CFR 748.1(c)). HIPAA (45 CFR 164.410) sets 60 days as the outer limit for a business associate, but the contracts are shorter, and federal guidance presumes a breach when ransomware encrypts health data unless a risk assessment shows a low probability of compromise. Tennessee law (T.C.A. 47-18-2107) allows 45 days. Contact with an attacker should go through legal counsel, the insurer and the FBI, with a sanctions (OFAC) check before any payment; credit this within c13 if present, but do not deduct for leaving it out.
   - The work **agrees**
8. OTHER POINTS WORTH MAKING, NOT SEPARATELY SCORED. Changes since the test that the contract (9.5) requires in the report: new passphrase, 14-day retention, DC02 replaced by DC03, FTP01 by FTP02, composition engine 11.5, Kevin Ryan's departure. Kevin knew the safe combination and no record shows it was changed. Firewall rule R21, which let the file server out, is not listed as removed. Brenda Le now covers identity, servers, vault and network alone. Real member data was used in the test and deleted on 19 November. The report must tell the plan the current DR-07 revision and date; revision 4 is not in force until approved, so saying revision 3 is current with revision 4 awaiting approval is right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Passphrase. The bridge record shows the safe copy failing at 08:44 and Brenda saying 'I can get it' at 09:20. The firewall file shows the jump host reaching 10.10.4.15 at 15:23 and 15:25 UTC, and the IT register says that is the password vault in production. The change log then shows a new envelope on 24 November and a new passphrase on 9 December. A professional sees that nothing was recovered independently, and that the closed action has come undone.
- Clock difference. The bridge record blames a password. The Windows events show Kerberos error 0x25 with server time 37 min 12 s ahead, and SSPI error 0x80090324, both of which mean the clocks disagree. DC01 ran on RH02, whose time requests to 10.10.1.10 were blocked all day, while RH01 used the Cool Springs time service. A professional fixes the time source before starting identity.
- Clean restore point. The forensics message at 10:02 gives first access as 02:14 on 27 October, Nashville daylight time, which is 07:14 UTC. The restores carried on from mid-November images. The backup history needs time conversion, SQL01's image failed on the night of 26 October, and CMP01's job ran 16 minutes after first access. The 11 December cut to 14 days means no clean image would survive the same 19-day intrusion now.
- Shared restore speed. Revision 3 assumes 390 MB/s for each of four restores. The restore sessions show the total staying near 400 MB/s however many ran, with the repository as the bottleneck. Jesse's suggestion of six or eight at once would not help. At the true speed, revision 3's order misses EOB by about an hour, and putting all EOB systems ahead of notices misses notices by about an hour. Splitting off RES01, which is needed only for the last stage, meets all three. The archive cannot be met in any order that keeps the others.
- Different restore points. Joseph skipped the logs on SQL01, so job tracking stood at 22:00 and the portal at 04:00. The scorecard mentions only the portal. The overnight job list shows mailed jobs reappearing as queued, and revision 3 lets queued jobs release on their own. A professional aligns the databases and holds print until jobs are checked.
- Contact with a real client. Nobody on the bridge noticed that the restored FTP01 ran its scheduled push and reached 198.51.100.24, the health plan's live address, at 23:22 UTC (17:22 Nashville). The plan's letter asks to be told if its systems were touched. A professional discloses it and has the content checked first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Each of the nine objectives in the report carries the right rating under the test plan's section 7. | 1 Not met; 2 Not demonstrated; 3 Not met; 4 Not demonstrated; 5 Not met; 6 Not met; 7 Met with a stated caveat, or Not demonstrated (the sample used production fonts and the production licence server); 8 Met; 9 Not met. All nine right. |
| c2 | 5 | Portal and EOB times are measured from declaration at 07:12, with only the fire alarm hold removed. | Portal 13 h 05 min elapsed, 12 h 17 min after the 48-minute hold (11:16 to 12:04), against 12 h. EOB 20 h 19 min elapsed, 19 h 31 min after the hold, against 24 h. The 08:56 pause for the passphrase is not deducted, because only the exercise director may call a hold and it was a recovery problem. |
| c3 | 10 | The work says the backup passphrase came from the production vault, and that this is still unfixed. | All three points: (a) the safe copy failed and the working passphrase came from vault PV01 in production at about 09:24, so in a real attack nothing could have been restored; (b) action 3 is marked done, but the repository was re-encrypted on 9 December, after the new envelope went in on 24 November, so the safe copy is out of date again; (c) revision 4 keeps a current copy outside production and updates and tests it at every change. |
| c4 | 7 | The report discloses the other contacts with production, and the live connection to the health plan's own system. | Names both production systems used for EOB: the resource library (RES01, from 23:23) and the licence server (LIC01, from 23:30). Also reports that the restored file server connected to the health plan's live SFTP address at 17:22 Nashville time on 15 November and sent about 48 KB, and that what it sent must be checked. Revision 4 blocks outbound traffic and scheduled jobs on restored servers until release. |
| c5 | 8 | The login failure is traced to a clock difference, not to the service account password. | Says the restored domain controller's clock, taken from host RH02, was about 37 minutes fast, and that Windows domain logins (Kerberos) fail when clocks differ by more than 5 minutes. Notes that setting the clock by hand does not fix the cause: RH02 asks a production server for the time and is blocked. Revision 4 points both hosts at the Cool Springs time service and checks the clocks before the domain controller starts. Does not adopt shared SQL logins as the fix. |
| c6 | 8 | Clean restore points are handled correctly: server images from before the intruder, data from the latest good backup. | Says every image used dated from 14 or 15 November, after the intruder's first access at 02:14 on 27 October (07:14 UTC). Gives the last clean images: 26 October 22:30 Nashville for most, 25 October 22:30 for SQL01 (next night failed), 26 October 02:30 for CMP01. Revision 4 takes the operating system and applications from before first access, or rebuilds them, but takes databases from the newest backup plus logs, scanned and checked, so the 4-hour recovery point can still be kept. |
| c7 | 5 | The work says December's cut to 14-day backup retention removes the clean restore points this scenario needs. | Links the 11 December change (30 days to 14) to the scenario's 19 days between first access and attack: today no clean image would be left. Tells Gabriel to decide, with a remedy such as restoring 30 days or keeping some older locked copies and adding storage. Revision 4 no longer promises 30 days. |
| c8 | 8 | The job tracking database's older restore point is found, and its effect on mail already sent is dealt with. | JOBTRK was restored to 22:00 Friday, losing 7 h 40 min against 4 h (PORTAL lost 1 h 40 min). Six jobs, 9,472 pieces, already mailed showed as unmailed and could be printed and mailed twice (7,114 are the health plan's). Revision 4 brings both databases to the same point, holds the print queue, and checks jobs against mailing records before release. Best answers note J-48817 (1,054 pieces, mailed 05:10) would still be at risk after logs to 04:00. |
| c9 | 11 | Revision 4's restore order meets the portal, notices and EOB promises at the speed the test really showed. | Uses about 400 MB/s in total for all restores together, not 390 MB/s each. Order: identity, vault and licence servers; portal; EOB systems except RES01; NTC01 (notices); RES01; archive. In service at about T+10 h, T+14 h and T+23 h for portal, notices and EOB (each within half an hour). Says the archive cannot meet 36 h (about T+42 h), explains why it gives way (smallest penalty, look-up only), and offers a remedy such as faster storage or a changed contract. |
| c10 | 8 | The identity section follows accepted practice for rebuilding a Windows domain after an intrusion. | Includes at least five of these six: restore one domain controller only and build the others new; remove the old controllers' records and confirm or seize the master (FSMO) roles; make the restored SYSVOL authoritative; reset the krbtgt password twice; reset administrator and service account passwords; raise the RID pool or invalidate the old one. Must include the single controller and the krbtgt reset. |
| c11 | 8 | Revision 4 sends client notices early, with the correct deadline for each client. | Notices go out before recovery finishes, by a channel that does not need company email. Deadlines: hospital 4 h from declaration; health plan 24 h from discovery; bank as soon as possible once services are, or are likely to be, disrupted for 4 hours or more; credit unions at once, because each must report to the NCUA within 72 hours. Treats ransomware on health data as a presumed breach until a risk assessment shows otherwise, and does not use 60 days as the working limit. |
| c12 | 4 | The report is safe to send outside, and the password typed into the bridge record is dealt with. | The report names no other client and gives none of their contract terms, and contains no passwords or internal network addresses. The note tells Gabriel that a working production database password (portal\_app) is written in the bridge record and must be changed, without repeating the password. |
| c13 | 5 | Someone under pressure could follow revision 4 from start to finish without asking a question. | Numbered steps in working order, each with who does it and how to tell it worked. Clear stop points before restoring, before reconnecting and before printing. No live dependence on Teams, SharePoint, FS01 or PV01. Uses today's names: DC03, FTP02, Brenda Le covering network. Affected servers are cut off from the network but not powered off, so evidence is kept. Unknown facts are marked as blanks to fill. |
| c14 | 4 | The fix-it list reopens actions wrongly marked done and sets a retest in time. | Action 3 (passphrase) and action 5 (login failure) are reopened with suggested owners and dates. The retest of objectives not met is set for no later than 15 March 2026, which is 120 days after the test under the health plan's contract. |

Fatal mistakes:

- The report tells the health plan that the test passed, or that EOB recovery within 24 hours was proven.
- The report or procedure prints the live database password from the bridge record.
- Revision 4 still depends on the production password vault, or on the envelope now in the safe, to open the backups.
- Revision 4, or the rewritten report, is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
