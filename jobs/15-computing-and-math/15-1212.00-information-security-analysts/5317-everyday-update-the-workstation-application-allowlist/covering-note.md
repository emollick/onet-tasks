Evelyn,

Policy v15 and the updated register are ready. v15 has 57 rules: 8 added, 12 changed, 7 removed. The baseline rules and enforcement settings are unchanged.

I ran all 88 block events from 1 to 14 October against v15 in a script. 70 would now be allowed and 18 stay blocked, matching the Block review sheet. I couldn't test on Windows, so Randy should try the file on one laptop before the full import. He should replace the existing rules, not merge.

**What the block review found**
- **Acrobat:** this wasn't on your ticket, but it caused 20 of the events, across six people. The rule stopped at version 25.1.20999, and Acrobat is now at 26.1. I removed the upper limit.
- **Data Management:** four rules now have the new group SID: SAS Universal Viewer, Pinnacle 21, the Edit Check Runner and its script jobs.
- **RStudio:** the new release is signed by Posit, not RStudio, so the publisher changed as well as the version.
- **Still blocked:** Jin's SAS, Michael's Tableau and FileZilla, Frances' Webex, and the unapproved downloads.

**Before Tuesday evening**
1. **Randy loses WinSCP on his standard account.** It's approved only for Data Management and Statistical Programming. If IT needs it, QA has to add APP-IT to the scope.
2. **WinSCP older than 6.5.4 will stop working.** The temporary rule had no minimum version, so Randy should check what is installed.
3. **The old R and RStudio stop as soon as v15 applies.** The new releases need to be on each laptop by then.

**For you to decide or complete**
- **Kelly's Python:** Frances approved "interpreter only". The rule allows only Python's own signed programs, but AppLocker can't stop her adding packages or running scripts through the interpreter. If Frances meant to rule that out, it needs another control.
- **Maria's G\*Power:** I read the 90-day limit as applying to each renewal. This one is 76 days, but the exception will have run more than five months in total.
- **Expiry dates:** rules don't expire on their own, and neither date is a Tuesday. The last change windows before they expire are 29 December for Maria and 12 January for Kelly.
- **Register:** "Prepared by" for v15 is blank for you to fill in. I dated the four closed exceptions 20 October, when their rules come out. I didn't change QA's approved software list.

Files are in output/:
- SEC-AppLocker-Workstations_v15.xml
- AppLocker_Register.xlsx
