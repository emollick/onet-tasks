# Move Import file share to group permissions: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1231.00-computer-network-support-specialists/18991-everyday-move-import-file-share-to-group-permissions/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1231.00-computer-network-support-specialists/18991-everyday-move-import-file-share-to-group-permissions/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CHG-2317\_Import\_Access\_Before\_and\_After.xlsx](output/CHG-2317_Import_Access_Before_and_After.xlsx) · Excel workbook, 52 KB
- [CHG-2317\_Import\_Permissions.ps1](output/CHG-2317_Import_Permissions.ps1) · PS1 file, 37 KB

## The covering note the AI wrote with it

Donald,

The script and Rosemary's workbook are attached. Before you run the script on Saturday, it needs a dry run, a short test on a scratch folder, and Rosemary's OK.

I had no Windows or AD to run the script against, so your dry run will be its first run. I did rebuild everyone's access from the script's tables, and it matches her sheet for all 50 people on all 16 folders.

**Before Saturday**
1. **Dry run:** run the script with `-WhatIf` as early as you can. It does the checks and reads every file. It doesn't test creating or filling groups, or saving, setting, clearing or restoring permissions.
2. **Scratch folder test:** try the permission steps on a scratch folder on FS02. The commands are in the script's header. I haven't been able to run those either.
3. **Rosemary's OK:** please ask her to reply by Thursday, June 25, and don't do the real run until she has. Send her any dry-run warnings marked "NOT in the June 12 export" too. Those are hand-added entries the script will clear, and they aren't in her workbook.
4. **Corrections:** if she has any, send them to me. I'll update the script and workbook, and then the dry run needs repeating.

**On Saturday**
1. Stop the ABI software before the real run. The script replaces its direct access to 01 and 03 partway through, and its saves could fail until it signs in again.
2. Keep the undo command ready. It's in the script's header and in the log.
3. When the run finishes, start the ABI software and test a save into 01 and 03.
4. Test a scan from a copier. Then, from a PC, move that scan from 10 Scans Inbox into 01 and check that its permissions match 01. Windows can keep the old folder's permissions on a moved file, and then Compliance, Accounting or the ABI software couldn't open it. If that happens, tell staff to copy and delete instead of moving. `icacls "<file>" /reset` fixes a single file.

**Script**
- It needs no CSV. It creates 7 role groups and 29 folder groups, fills them, and sets the folder permissions.
- It stops before changing anything if an account, group or folder is missing, if it can't read a file, or if there's a top-level folder that isn't on her sheet.
- If creating or filling a group fails, it stops before it touches any folder.

**Workbook**
- 32 people lose something: in 61 cases they can no longer open a folder, and in 134 they drop from edit to view.
- The first tab lists eleven things for Rosemary to check. The main ones:
  - The eight current entry writers drop to view on seven folders, including 03, 05 and 06.
  - Ten others on her team can no longer change files in 01 Entry Files.
  - 20 of her team lose ACH Authorizations completely.
  - Dana Bradley drops to view on Reviews.
  - Shanice Monroe loses edit on a 2026 client folder.
  - Rashid Coleman loses edit on 01 and keeps only Delivery Orders.

**After the change**
- **Owen Gallagher:** his account is disabled, so someone has to enable it early on June 29. His share access will already be in place.
- **Anyone still signed in over the weekend:** they need to sign out and back in on Monday.
- **Eileen Dougherty:** her edit access to 09 CBP Audits is noted as ending 9/30/2026, but someone has to remove it.

**Question for you**
- Should Owen go into the old Import Users group? He isn't in it, so he may have no printers or shared mailbox on his first morning. I left it alone because you said not to touch those groups. If yes, add him after Saturday's run, when that group no longer opens the share.

Attached:
- CHG-2317_Import_Permissions.ps1
- CHG-2317_Import_Access_Before_and_After.xlsx
