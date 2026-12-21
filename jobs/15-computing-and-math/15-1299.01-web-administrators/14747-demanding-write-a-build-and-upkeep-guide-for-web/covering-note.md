Mary,

The runbook (33 pages) and your one-page note are done. August 14 is reachable, but not with all six nodes running, so two things need agreement in Ann's meeting today:

- **web12 has to leave July 30, not September 30.** All the nodes share 240 database connections. Six nodes need 270 even at Merrow's minimum settings, and five need 228. Luis won't raise the limit before October 17. I kept web11 in because it runs the scheduled jobs.
- **web11, web12 and web13 need a change on Thursday, July 23, and today is the last day to file it.** Layla can start web14 on Monday, but she can't switch it on until that change is done. I assumed I do this work.

**web13 is not a safe pattern to copy.**
- **Late orders:** Juan's problem is ours. web13's clock setting runs an hour ahead, so orders after 4 pm get the next day's ship date.
- **Reboots:** web13 would not come back from its July 26 patch reboot. The July 23 change fixes both faults.

**There is a password in your folder.** The web13 shell history shows a TradeCounter database password in plain text, probably the live one. I left it out of both files. Please delete or lock down that file; Luis and Susan need to change the password.

**What I assumed:**
- Node numbers 5, 6 and 7 have never been used.
- The file share and the database will accept the new servers.
- Public certificates are now limited to 200 days. That comes from the public industry rule, not your folder, so Susan should confirm it with Kestrel.

The full list is in Appendix K of the runbook.

**What I could not test:** I tried the nginx files and the node check script on a test machine, with a stand-in for BranchLink. The whole procedure has never run on one of your servers, so web14 will be its first real run. Layla should note anything that doesn't match, so we can correct the book before web21.

"Approved by" on the runbook is blank for you.

Files are in output/:
- RB-WEB-031_TradeCounter_Web_Node_Runbook.docx
- Note_to_Mary_TradeCounter_decisions.docx
