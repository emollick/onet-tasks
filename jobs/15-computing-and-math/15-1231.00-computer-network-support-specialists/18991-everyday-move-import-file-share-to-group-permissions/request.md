**From:** Donald Alvarado
**To:** Latoya Ward
**Date:** Tuesday, June 16, 2026, 8:52 AM
**Subject:** FW: Import share, who should have what

Latoya,

Import is the next share to move over to groups. Rosemary has filled in the access sheet and I've approved it as change CHG-2317. Please build the change for `\\PHL-FS02\Import` (`D:\Shares\Import`) from her sheet, following IT-STD-014. I need two things by end of day Monday, June 22:

1. A PowerShell script (.ps1) that I can run on FS02 on Saturday evening, June 27. It should create the groups, fill them and set the folder permissions. If it reads a CSV, send that too.
2. An Excel workbook (.xlsx) for Rosemary that shows, for each person and each folder, what they have today and what they'll have after the change. Make the changes easy to spot. She'll check it before I run anything.

The ACL and AD exports are from Friday. The ACL export has the main folders, plus anything further down that has its own entries. The user export is office staff and service accounts. Warehouse staff and drivers aren't in it, and Templates is the only folder there they open.

Leave the old Import groups in AD, members and all. The printers and the shared mailbox still use them.

Donald

---

**From:** Rosemary Jensen
**To:** Donald Alvarado
**Date:** Monday, June 15, 2026, 3:47 PM
**Subject:** Import share, who should have what

Donald,

The sheet is attached. The first tab is each folder and who needs it. The second is my team as of Monday, June 29. The third is the few people who need something extra.

If it isn't on the sheet, they don't need it, even if they've had it for years. Frank added people one at a time and I know there are leftovers.

Owen Gallagher starts on the 29th and needs to be able to work that morning.

Before you switch it over, I'd like to see who is losing what.

Rosemary Jensen
Import Manager, Hog Island Forwarding, Inc.
rjensen@hogislandfwd.com
