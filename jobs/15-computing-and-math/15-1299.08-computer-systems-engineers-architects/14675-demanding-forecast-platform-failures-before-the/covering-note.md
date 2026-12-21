Ms. Jacobs,

The memorandum to Mr. Jones (three pages) and the evidence workbook are ready.

**One deadline falls before you may have read everything.** Four change requests must be submitted by noon on Thursday, three hours after the meeting begins. They cover:
- the database fix
- the release of storage space
- the larger servers
- a test restore

Missing that deadline costs a week and leaves little margin before the October 12 freeze.

**Three things should start Wednesday or Thursday without waiting for the meeting.** All three are pre-approved.
- **EDI disk:** It will be full about September 29, and store and supplier orders would then stop. The monitor shows 66% full, but that reading has been stuck since September 3. The storage array shows 88%.
- **Backups:** Order history, invoices and lot tracing have been missing from every backup since August 23. A new full backup should finish before Sunday's power work.
- **Monitoring upgrade:** The September 29 upgrade should be canceled. It is what froze the disk readings on the two pilot servers.

**Mr. Jones is asked to approve four things:**
1. Three 10-minute EDI gateway restarts during the freeze.
2. A one-hour earlier order cutoff on November 19. Mr. Hicks would also need to agree.
3. A storage purchase by October 30. The records give no price.
4. No larger Lynchburg circuit. The peaks are the nightly backup copy, and traffic has not changed. The chart shows five-minute readings for the last 14 days and hourly averages before that.

**Alert rules:** The proposed set would have sent 26 pages in twelve weeks, against 385 under the current rules. Its highest four-week average is 4.5 pages a week, against the limit of 10. I set the thresholds after seeing these twelve weeks, so review them after a month of live use.

**Please check these points:**
- **Sunday's nightly run (September 20):** There is no job record for it, and the batch server sat idle at the usual hours. Please have someone look at the scheduler.
- **My estimates:** Two figures are judgment, not measurement: how much a larger batch server helps, and the exact point at which the EDI gateway runs out of memory. Both are marked in the workbook and can be changed there.
- **Names and dates:** The memorandum is dated September 23 and goes out from Mr. Ford. It assigns tasks to Ms. Ivanova, Mr. Scott and Ms. Rodriguez, who have not yet been asked.

Files are in output/:
- Holiday_Readiness_Memo.docx
- Holiday_Readiness_Evidence.xlsx
