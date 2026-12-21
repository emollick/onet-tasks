**From:** Selam Schmidt, Manager, Security Operations
**To:** Kai Harris
**Date:** Thursday, August 20, 2026, 9:35 AM
**Subject:** SEC-2026-0143: scope and damage workbook, due Monday noon

Kai,

You have SEC-2026-0143 from here. The ticket, logs, mail trace, item lists, data scan, Conditional Access export and Maria's bank and ACH file are in the case folder. I need to know how they got in, what they touched and what it cost us.

Send me one Excel workbook, SEC-2026-0143_findings.xlsx, with these sheets:

1. **Summary.** Totals and the main findings, one screen.
2. **Accounts.** Every account that received either message, and what happened to it. For each one the intruder got into or tried to: how, first and last access, and anything still open today.
3. **Timeline.** Intruder activity and our response, in UTC and Central, each line with its source file and record ID.
4. **Mail.** Every message exposed, one row each.
5. **Files.** Every file opened or downloaded, and which it was.
6. **People.** One row per person whose data was exposed: subject ID, type, state, which data elements, and where it came from. No one listed twice.
7. **Payments.** Each fraudulent bank change and every payment affected, with what left the bank and what was stopped.
8. **Weaknesses.** Each gap that let this happen or let it run, with the evidence for it.
9. **Indicators.** Everything we should block or hunt for.

Treat an exposed message as exposing its attachments. Keep the intruder's activity apart from Angela's and Austin's own work. I don't want their normal mail in the counts. If something is inferred and not logged, say so in the row.

Joshua Nichols will build the notification list from People, and Maria is giving Payments to the bank and the insurer. Both will use your numbers as they stand, so the Summary has to match the sheets.

No narrative report and no fix list. I'm writing the report myself from this.

Selam
