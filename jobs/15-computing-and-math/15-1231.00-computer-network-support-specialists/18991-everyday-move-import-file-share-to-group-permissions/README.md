# Move Import file share to group permissions

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18991

> **O\*NET task:** Configure security settings or access permissions for groups or individuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the PowerShell script that moves a department's shared folders to group-based permissions, and a workbook showing each person's access before and after. |
|:---|:---|
| Employer (invented) | Hog Island Forwarding, Inc., customs broker and freight forwarder, Philadelphia, PA |
| To hand over | PowerShell script (with any CSV it reads) and before-and-after access workbook in Excel |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donald Alvarado  
> **To:** Latoya Ward  
> **Date:** Tuesday, June 16, 2026, 8:52 AM  
> **Subject:** FW: Import share, who should have what
>
> Latoya,
>
> Import is the next share to move over to groups. Rosemary has filled in the access sheet and I've approved it as change CHG-2317. Please build the change for `\\PHL-FS02\Import` (`D:\Shares\Import`) from her sheet, following IT-STD-014. I need two things by end of day Monday, June 22:
>
> 1. A PowerShell script (.ps1) that I can run on FS02 on Saturday evening, June 27. It should create the groups, fill them and set the folder permissions. If it reads a CSV, send that too.
> 2. An Excel workbook (.xlsx) for Rosemary that shows, for each person and each folder, what they have today and what they'll have after the change. Make the changes easy to spot. She'll check it before I run anything.
>
> The ACL and AD exports are from Friday. The ACL export has the main folders, plus anything further down that has its own entries. The user export is office staff and service accounts. Warehouse staff and drivers aren't in it, and Templates is the only folder there they open.
>
> Leave the old Import groups in AD, members and all. The printers and the shared mailbox still use them.
>
> Donald
>
> ---
>
> **From:** Rosemary Jensen  
> **To:** Donald Alvarado  
> **Date:** Monday, June 15, 2026, 3:47 PM  
> **Subject:** Import share, who should have what
>
> Donald,
>
> The sheet is attached. The first tab is each folder and who needs it. The second is my team as of Monday, June 29. The third is the few people who need something extra.
>
> If it isn't on the sheet, they don't need it, even if they've had it for years. Frank added people one at a time and I know there are leftovers.
>
> Owen Gallagher starts on the 29th and needs to be able to work that morning.
>
> Before you switch it over, I'd like to see who is losing what.
>
> Rosemary Jensen  
> Import Manager, Hog Island Forwarding, Inc.  
> rjensen@hogislandfwd.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AD\_Groups\_2026-06-12.csv](inputs/AD_Groups_2026-06-12.csv) · CSV table, 9 KB
- [AD\_Users\_2026-06-12.csv](inputs/AD_Users_2026-06-12.csv) · CSV table, 10 KB
- [FS02\_Import\_ACL\_2026-06-12.csv](inputs/FS02_Import_ACL_2026-06-12.csv) · CSV table, 31 KB
- [IT-STD-014\_File\_Share\_Permissions\_v3.pdf](inputs/IT-STD-014_File_Share_Permissions_v3.pdf) · PDF, 6 KB
- [Import\_Access\_Sheet\_2026-06-15.xlsx](inputs/Import_Access_Sheet_2026-06-15.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-2317\_Import\_Access\_Before\_and\_After.xlsx](output/CHG-2317_Import_Access_Before_and_After.xlsx) · Excel workbook, 52 KB
- [CHG-2317\_Import\_Permissions.ps1](output/CHG-2317_Import_Permissions.ps1) · PS1 file, 35 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Donald,
>
> The script and Rosemary's workbook are ready. I had no Windows or AD to run the script against, so the dry run will be its first run. Please do that before Saturday so there's time to fix anything it finds. I did rebuild everyone's access from the script's tables, and it matches her sheet for all 50 people on all 16 folders.
>
> **Script**
> - It needs no CSV. It creates 7 role groups and 29 folder groups, fills them, and sets the folder permissions.
> - Run it with `-WhatIf` first. The command to undo the folder permissions is in its header and in the log.
> - It stops before changing anything if an account, group or folder is missing, if it can't read a file, or if there's a top-level folder that isn't on her sheet.
> - It clears every hand-added entry further down the share. Any that weren't in Friday's export are marked as warnings in the log, because Rosemary won't have seen them.
>
> **Workbook**
> - 32 people lose something: in 61 cases they can no longer open a folder, and in 134 they drop from edit to view.
> - The first tab lists eight things for Rosemary to check. The main ones:
>   - Ten of her team can no longer change files in 01 Entry Files.
>   - Dana Bradley drops to view on Reviews.
>   - Shanice Monroe loses edit on a 2026 client folder.
>
> **What the script doesn't do**
> 1. **ABI software:** restart it right after the run on Saturday, or it may not be able to save. Then test a save into 01 and 03, and a scan from a copier.
> 2. **Owen Gallagher:** his account is disabled, so someone has to enable it early on June 29. His share access will already be in place.
> 3. **Anyone still signed in over the weekend:** they need to sign out and back in on Monday.
> 4. **Eileen Dougherty:** her edit access to 09 CBP Audits is noted as ending 9/30/2026, but someone has to remove it.
>
> **Question for you**
> - Should Owen go into the old Import Users group? He isn't in it, so he may have no printers or shared mailbox on his first morning. I left it alone because you said not to touch those groups. If yes, add him after Saturday's run, when that group no longer opens the share.
>
> Files are in /work/output:
> - CHG-2317_Import_Permissions.ps1
> - CHG-2317_Import_Access_Before_and_After.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated everyone's access before and after; the script and workbook both match the manager's sheet. The script follows the company standard, with a practice run, a backup and an undo. The workbook clearly shows who loses what.
- **Nothing** (counts). The script's access lists and the workbook's before-and-after entries match the manager's sheet and the server records. The script follows the company standard, with a dry run, a backup and an undo. Changes are easy to spot.
- **Nothing**. The script gives each group the access Rosemary's sheet asks for, checks everything first, saves a way back and follows the company standard. The workbook shows clearly who loses or gains what. Both can be used now.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script gives every person exactly the access on Rosemary's sheet and follows the company standard, with checks, a backup and a dry run. The workbook shows every loss and gain correctly and clearly. No mistakes found, though the script was read, not run.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script follows the company standard closely: it checks everything first, saves old permissions, supports a dry run and verifies the result. | The script follows the IT standard closely, checks everything first, saves a restorable backup and verifies the result, while the workbook shows every loss plainly. | The script matches the sheet and the IT standard exactly, checks everything first, saves a restorable backup, and verifies its own result. |
| What holds it back | The script is long and intricate, so Donald needs time to review it, and the Losing tab runs to nearly 200 rows. | The script is long and dense for Donald to review, and no short cover note walks him through the run. | The script is long and intricate for Donald to review, and no short cover note walks him through Saturday's run. |
| Why this grade | Both deliverables are right and ready to use. The script handles the traps, such as two similar names, service accounts and pass-through folders, and the workbook tells Rosemary plainly who loses what and what to check first. | Both requested files are ready to use. Access matches Rosemary's sheet, including traps such as two similar Nguyen accounts and a disabled new starter. The safety checks and the color-coded one-page view exceed what most professionals would deliver. | Both files are ready to use. The script handles the tricky cases, such as two similar Nguyen accounts and a disabled new hire. The workbook shows Rosemary exactly who loses what, with the key decisions listed first. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The access the script sets up matches Rosemary's sheet for every person and folder, and the workbook shows today's access correctly. The script follows the company standard, and the planned trial run comes before any change.
- **Nothing** (counts). The script matches the manager's access sheet and the company standard, with checks, backup and undo. The workbook shows every loss and gain clearly. The practice run still ahead is the normal next step, and the message says so.
- **Nothing**. The script gives everyone exactly the access on Rosemary's sheet and follows the company standard. The workbook matches the server exports and shows losses clearly. The script is untested, but the message says so and a dry run is routine.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The script gives all 50 office staff exactly the access the manager's sheet asks for and follows the company standard. The workbook shows every loss and gain correctly and clearly. No mistakes found, though the script has not yet been run on Windows, as the message says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script matches the access sheet and IT standard closely, with pre-checks, backup, dry run, undo and read-back, and catches traps like the two Nguyens. | The script follows the company standard closely, checks everything before changing anything, can be undone, and gives each person exactly the access on Rosemary's sheet. | The script follows the company standard closely, checks everything before changing anything, saves a restorable backup, and matches the manager's access sheet exactly. |
| What holds it back | The script was never run on Windows or against a directory, so the dry run is its first real test, as the message admits. | The script is long and has never been run on Windows, so Donald's dry run will be its first real test. | The script has never been run on Windows, and it is long and intricate for the IT manager to review before Saturday. |
| Why this grade | Both files do what was asked and no significant error was found. The script is safer than most technicians would write, and the workbook shows a non-technical manager exactly who loses what. | Both files do what was asked with no serious mistake found. It avoids traps such as two similar accounts and a disabled new hire, and Rosemary can quickly see who loses what. Most professionals would miss some of this. | Both files do what was asked, with no significant errors found. The traps are handled, the workbook shows Rosemary who loses what at a glance, and the message openly says the script is untested and lists follow-ups. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out today's access for 50 people on 16 folders from the ACL and AD exports (nested groups, the Deny entry, inheritance). It matches the workbook's Full list on all 800 cells, except Owen Gallagher on Templates, shown as no access because his account is disabled; that is a fair reading.
- Worked out after-change access from Rosemary's three tabs. It matches the workbook's After column for every person and folder.
- Rebuilt access from the script's own tables (role groups, folder groups, direct members, inheritance). There were no differences from Rosemary's sheet.
- Recounted the headline figures: 32 people lose something, 61 cases lose access and 134 go from edit to view. All are correct. The figures of 24 people in the old groups and ten people in 01 also check.
- Checked the traps: Thuy Nguyen is tnguyen2, Kate/Kathleen and Joe/Joseph are matched, disabled Owen is still added, and the old Import groups are left untouched. All are right.
- Checked against IT-STD-014: names, scopes, OUs, descriptions, Notes, List on parents, inheritance on or off, Domain Users List on the root, SID-based entries, and saved ACLs with a correct restore target. No departures found.
- Parsed the script in PowerShell 7.4: no syntax errors.
- Ran the script logic against simulated AD and ACLs built from the exports. The dry run changed nothing. The real run created 36 groups, set 16 folders and the root, cleared all five known hand-added entries plus one I planted, and passed its read-back. A second run changed no groups or permissions.
- Viewed the workbook page images and read every tab. The layout is legible, changes are colored, and the notes on the first tab agree with the data.
- Checked the claims in message.md against the files. They hold, and it says openly that the script has not been run on Windows.

Inspector 2:

- Rebuilt today's access from the ACL and AD exports (nested groups, Deny entry, inheritance) for 50 people on 16 folders: all 800 'Today' values on the Full list tab match.
- Rebuilt the after-change access from Rosemary's sheet, team tab and extras: all 800 'After' values match.
- Rebuilt access from the script's own tables (role groups, folder groups, direct members, inheritance on Delivery Orders): 0 differences from her sheet across 800 cases.
- Recounted losses: 57 on listed folders plus 4 on single client or case folders = 61 lose access, 134 go from edit to view, 32 people affected. All match the workbook and the message.
- Checked the Losing and Gaining tabs row by row against my model: no wrong rows, and the four single-folder losses (Hastings, Monroe, Volkova, Castellano) are present.
- Checked the 'Please check these first' items, including ten people on 01, 24 people in the old groups, Dana Bradley, Yvette Carter and Susan McDonald: all correct.
- Checked the Systems and leftovers tab against the ACL export (service accounts, leavers, SIDs 1632 and 1719, the Deny on Jordan Pruitt, Everyone): correct.
- Checked group names, scopes, OUs, descriptions, Notes and List entries against IT-STD-014: 7 role groups and 29 folder groups, all named to the rule, with no empty RO groups.
- Checked account matching: Thuy Nguyen is tnguyen2, Kate Brennan is kbrennan, Joe DiSanto is jdisanto, and Owen Gallagher's disabled account is expected. All correct.
- Parsed the script with PowerShell 7.4: 0 syntax errors. The file-listing and grouping constructs I tried on their own behaved as intended.
- Read the script for -WhatIf, pre-checks, ACL save before the first change, the icacls restore target, DC targeting, re-run safety, clearing of lower entries and read-back: all sound. It could not be run end to end without Windows and AD, which the message states.
- Rendered the workbook to pages and looked at the Start here, Losing, At a glance and Systems pages: readable, and the colors match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Role groups: 7 new global groups for Import (manager 1 member, team leads 3, entry writers 9, ISF clerks 4, classification 2, post-entry 2, temps 2; 23 people). Thuy Nguyen is tnguyen2 (not tnguyen, who is Tina in Export) and goes in as a team lead although AD still says Entry Writer. Owen Gallagher (ogallagher) goes into entry writers although his account is disabled until 6/29. The five existing groups GG-Compliance-Staff, GG-Accounting-Staff, GG-ClientServices-Staff, GG-HR-Staff and GG-Trucking-Dispatch are reused, not recreated.
   - The work **agrees**
2. Folder groups: 29 domain local groups are needed across the 16 folders, named like DL-FS02-Import-EntryFiles-RW. Each folder has RO and RW except Scans Inbox (RW only), Archive 2019-2021 (RO only) and Delivery Orders (RW only, since view access inherits from Entry Files). A DeliveryOrders-RO group as well is harmless.
   - The work **agrees**
3. Inheritance: off on the share root, the 12 first-level folders and the three tighter subfolders (Rate Agreements, ACH Authorizations, Reviews). It stays on for Delivery Orders, which is more open than its parent. Hand-added entries lower down are cleared, including the five subfolders in the ACL export (Brandywine Cocoa Trading, Wissahickon Tile Imports, Lenape Valley Produce, Textile Rulings, 1101-24-100387). The clearing must not wipe the subfolder permissions that the script sets.
   - The work **agrees**
4. List access (read and execute, this folder only) is needed on two parents: 01 Entry Files for the Delivery Orders RW group, because Trucking has no access to the parent, and 08 Team Admin for the Reviews RO group, because HR has no access to the parent. The share root keeps Domain Users with List only.
   - The work **agrees**
5. Accounts placed directly in folder groups: mdrummond in Post-Entry RW; edougherty in CBP Audits RW with end date 9/30/2026 in Notes; mgonzales in Client POA RW; lyoung in CBP Audits RO; ewatson in ISF Filings RO; each noted with CHG-2317. Service accounts: svc-abi in Entry Files RW and ISF Filings RW; svc-mfpscan in Scans Inbox RW.
   - The work **agrees**
6. Before and after, 50 office accounts by 16 folders (800 pairs, old nested groups expanded, the Deny on jpruitt honored, Administrators membership left out): 57 lose all access, 134 drop to view only, 27 go from Full Control to edit, 62 gain access from none, 2 go from view to edit (smcdonald and rthibodeaux on Templates), 518 stay the same.
   - The work **agrees**
7. Largest loss: 05 Duty Statements\ACH Authorizations. Today it inherits from its parent, so the whole Import team except jpruitt (Deny) and ogallagher (not started), plus ewatson and vsalazar, can change client bank details. After the change 22 people lose access, rjensen drops to view and the five Accounting staff keep edit.
   - The work **agrees**
8. People who moved out of Import but are still in the old Import Users group: ewatson keeps edit on Delivery Orders, view on ISF Filings and view on Templates, and loses the rest. vsalazar ends with Compliance access only, losing ACH Authorizations, Team Admin and Scans Inbox. The old groups Import Users, Import Supervisors and ISF Team come off the folders but stay in AD unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
