Gabriel,

The test report, DR-07 revision 4 and your two-page note are ready, all in Word. Please read the note first. The logs don't support 8 out of 9. I make it **one objective met, five not met and three not demonstrated**, and the report says so.

**Do these before anything else:**
1. **Call the health plan's privacy duty line, with Tiffany.** At 5:22 pm on test day, the restored FTP01 sent a file to their live SFTP server. I see no sign anyone told them. Their agreement gives 24 hours from discovery to report a security incident, and the report says we are telling them separately.
2. **Change the portal database password.** The live one was typed into the outside chat during the test.
3. **Replace the passphrase in the safe again.** Jesse changed it on 9 December, after the new envelope went in. As far as I can tell, if we were attacked today we couldn't open our backups.
4. **Find out whether the archive (ARC01) is backed up at all.** The backup history has no job for it.

**What revision 4 can and can't hit, hours after declaration:**

| Service | Promised | Planned |
|---|---|---|
| Portal | 12 h | about 10 h |
| Daily notices | 16 h | about 14 h |
| EOBs | 24 h | about 23 h |
| Archive lookup | 36 h | **about 42 h** |

- **Archive:** it can't make 36 hours. I put it last, because missing it costs a 5% credit while the others can cost you the client. The note gives the fix.
- **These times are calculated, not tested.** They need a clean backup image from before the break-in. Backups have been kept for only 14 days since December, and the intruder in the test had been in for 19. I also couldn't find the memory or disk size of the recovery hosts, so I can't say everything fits.

**Before Julie signs:**
- The owners, dates and stand-ins are my suggestions, and so are the new server addresses in DR-07.
- I suggest Saturday 28 February for the retest. The contract deadline is Sunday 15 March.
- Ask Tiffany where she wrote the client notices. If she used the template on FS01, the one "met" goes too.
- Signature and approval lines are blank. DR-07 also has blanks for outside phone numbers, which weren't in the folder.

The report is due to Jean on Friday 30 January. Please don't send her your scorecard or the bridge record, which has the password in it.

Files are in output/:
- 1_Exercise_2025-2_Test_Report.docx
- 2_DR-07_Ransomware_Recovery_Procedure_rev4.docx
- 3_Note_to_Gabriel.docx
