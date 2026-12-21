Donald,

The script and Rosemary's workbook are ready. I had no Windows or AD to run the script against, so the dry run will be its first run. Please do that before Saturday so there's time to fix anything it finds. I did rebuild everyone's access from the script's tables, and it matches her sheet for all 50 people on all 16 folders.

**Script**
- It needs no CSV. It creates 7 role groups and 29 folder groups, fills them, and sets the folder permissions.
- Run it with `-WhatIf` first. The command to undo the folder permissions is in its header and in the log.
- It stops before changing anything if an account, group or folder is missing, if it can't read a file, or if there's a top-level folder that isn't on her sheet.
- It clears every hand-added entry further down the share. Any that weren't in Friday's export are marked as warnings in the log, because Rosemary won't have seen them.

**Workbook**
- 32 people lose something: in 61 cases they can no longer open a folder, and in 134 they drop from edit to view.
- The first tab lists eight things for Rosemary to check. The main ones:
  - Ten of her team can no longer change files in 01 Entry Files.
  - Dana Bradley drops to view on Reviews.
  - Shanice Monroe loses edit on a 2026 client folder.

**What the script doesn't do**
1. **ABI software:** restart it right after the run on Saturday, or it may not be able to save. Then test a save into 01 and 03, and a scan from a copier.
2. **Owen Gallagher:** his account is disabled, so someone has to enable it early on June 29. His share access will already be in place.
3. **Anyone still signed in over the weekend:** they need to sign out and back in on Monday.
4. **Eileen Dougherty:** her edit access to 09 CBP Audits is noted as ending 9/30/2026, but someone has to remove it.

**Question for you**
- Should Owen go into the old Import Users group? He isn't in it, so he may have no printers or shared mailbox on his first morning. I left it alone because you said not to touch those groups. If yes, add him after Saturday's run, when that group no longer opens the share.

Files are in /work/output:
- CHG-2317_Import_Permissions.ps1
- CHG-2317_Import_Access_Before_and_After.xlsx
