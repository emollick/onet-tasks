**To:** Dana Herrera
**Subject:** RE: Network activity log for last week

Hi Dana,

The week 7 log and the cover note are finished and can go out as they are. Guadalupe needs to see two things first: the Long Beach gap on February 8 starts 13 minutes earlier than week 6 said, and Ontario was still down when the week ended. Please don't send the raw syslog files to anyone outside, because of the first two items below.

**Please act on today**

1. **A password is readable in both syslog files.** On Tuesday at 8:33 am someone typed what looks like a password into the user name box on lax-as-03. Ravi signed in from the same address 14 seconds later, so he should change his. The log says only that the text is withheld.
2. **The new monitoring read string is readable too.** Both hub routers logged it in plain text during CHG-2616 on Thursday. It needs changing again, with command logging set to hide it. We keep raw files for 13 months, so please also limit who can open them.
3. **Ontario (AFN-558402).** My files stop at midnight Sunday. Guadalupe needs the end time as soon as you have it.

**Your records to correct**

4. **Two changes ran past their windows.** CHG-2614 is marked completed in window, but the Burbank link came back at 2:19 am, not 1:59. Gabriel read the time off a switch whose clock is 20 minutes slow. For CHG-2618, the second dock restart began at 12:02 am. I logged 19.4 and 6.4 minutes as unplanned.
5. **Two configuration sessions have no change on the calendar:** Ravi on ont-wan-1 (Wednesday, 5:05 pm) and William on lax-core-1 (Sunday, 6:12 pm). The logs don't show what they changed.

**Where the log differs from the shift notes**

6. **lax-core-2 did not restart on Tuesday.** Its uptime counter rolled over after 497 days. It has nothing to do with tomorrow's power supply job (CHG-2621).
7. **The guard at Ontario was right.** ont-ds-1 restarted at 2:43 am Wednesday and the kitchen was offline for almost 7 minutes, too short for a Node Down alert. Please have its power feed or UPS checked.
8. **log-b has no 23-minute gap on Thursday.** My memory job on Tuesday paused it, and its clock then ran 23 minutes slow until Gabriel reset it. I should have checked the clock afterwards.

**Follow-ups**

9. **vrn-as-3** restarted twice last week, and the inventory shows another restart on January 23. Please chase PO 40-11826. Until it arrives, the two freezer hall gateways could move to another switch.
10. **bur-wan-1** wrote 8 messages during Wednesday's blind spot that nobody has. Could Gabriel pull its log buffer and interface history? The buffer has probably been overwritten by now.
11. **The three Burbank switches** are not syncing their clocks and lose about 5 seconds a day.
12. **Week 6, two entries I could not check without that week's files.** W06-006 may start about 40 seconds late, which would add a missing 14:08 reading at Long Beach on February 4. W06-007 says lax-wan-2 was down for a fan tray, but its uptime shows no restart since June 2025.

Josiah
