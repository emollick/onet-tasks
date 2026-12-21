# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Command sheet for Emeka.docx

[Open the file](output/Command%20sheet%20for%20Emeka.docx) · Word document, 58 KB

**Command sheet: finishing the move to PDR-FS2**

For Emeka Guerrero, from Tuan Thompson. Wednesday, March 18, 2026. Start as soon as you get it.

##### Three rules

1.  **Never run migrate.cmd again, either way.** It mirrors. It would delete everything people have saved on PDR-FS2 since the 7th.

2.  **Leave PDR-FS1's drives alone.** Slot 2 is dead and slot 3 is about to go. No drive swaps, no rebuild, no restart unless a step says so. We only read from it.

3.  **Robocopy worked only if the FAILED column is 0.** "COPY OK" from migrate.cmd meant nothing. The summary table at the end of each run is what counts.

##### How to use it

Sign in as PDR\eg-admin except where a step names somebody else. **PowerShell** means Windows PowerShell, Run as administrator. **Command Prompt** means cmd, Run as administrator. They are not interchangeable.

Each grey box is one command. If it wraps, it is still one command. You can copy straight out of the box. After pasting a box with several lines, press Enter twice.

**STOP** means: do not go on to a step that depends on this one, leave both servers switched on, and call me with what is on the screen. The undo is given where there is one.

##### Order of work

| **Steps**    | **When**            | **Who can be working**       | **What**                                                                                           |
|--------------|---------------------|------------------------------|----------------------------------------------------------------------------------------------------|
| **A1 to A8** | Wed, now            | People can stay in           | Stop the backup deleting things. Lock Payroll and AEO. Rescue the video and scans. Fix the copier. |
| **B1 to B9** | Wed                 | **AFTER 6 PM, everyone off** | Repair damaged files, copy the rest, move Carl, start fresh file lists.                            |
| **C1 to C4** | Thu, daytime        | People can stay in           | Read the results. Hand people the files they have to merge.                                        |
| **D1 to D6** | Thu                 | **AFTER 6 PM, everyone off** | Domain settings, clock, name lookup, network addresses.                                            |
| **E1**       | Fri March 20, early | As each person comes in      | Restart and check each PC.                                                                         |
| **F1 to F4** | March 27 to April 3 | **AFTER 6 PM where marked**  | Trial without the old server, then retire it.                                                      |

In Part A, if one step stops, carry on with the rest. In B and D, go in order. Harborline is being moved off this Friday by email before 4:00 PM Thursday; that is not yours to do, but do not let anyone take drives before F4.

#### Part A. Wednesday, now

Nothing here interrupts anyone. **A2 must be done before 1:00 AM tonight.** Do A1 to A4 first, in that order.

##### A1 Put the old copy script out of reach

**PDR-FS1** \| PowerShell \| **OK while people are working**

| 1        | Rename-Item C:\Migrate\migrate.cmd migrate_DO_NOT_RUN.txt                |
|----------|--------------------------------------------------------------------------|
| 2        | Get-ChildItem C:\Migrate                                                 |
| **See**  | The list shows migrate_DO_NOT_RUN.txt and no migrate.cmd.                |
| **STOP** | It still shows migrate.cmd. Do not run it. Carry on with A2 and tell me. |

##### A2 Stop the off-site backup deleting the old server's backups, and add Video

**PDR-FS2** \| PowerShell \| **OK while people are working**

Tonight at 1:00 AM this job would delete the March 5 backup, and by Saturday the last one with any video in it.

| 1        | cd C:\Backup                                                                                                                                                                                                                                                                                                                                          |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | Copy-Item offsite.cmd offsite_before_18Mar.txt                                                                                                                                                                                                                                                                                                        |
| 3        | (Get-Content offsite.cmd) -replace '^restic backup .\*','restic backup D:\Shares E:\Video --use-fs-snapshot --limit-upload 3500 --exclude-file C:\Backup\exclude.txt \> %LOG% 2\>&1' -replace '^restic forget .\*','restic forget --host pdr-fs2 --group-by host --keep-daily 14 --prune \>\> %LOG% 2\>&1' \| Set-Content offsite.cmd -Encoding ASCII |
| 4        | Get-Content offsite.cmd                                                                                                                                                                                                                                                                                                                               |
| **See**  | Nine lines, as before, except: the restic backup line now names D:\Shares E:\Video, and the restic forget line now has --host pdr-fs2. The upload cap keeps the office internet usable if tonight's run goes into the morning.                                                                                                                        |
| **STOP** | Either line still reads the old way, or anything else in the file changed. Put it back with the Undo. Then turn the job off until we have talked: Disable-ScheduledTask -TaskName 'Offsite backup'                                                                                                                                                    |
| **Undo** | Copy-Item C:\Backup\offsite_before_18Mar.txt C:\Backup\offsite.cmd -Force                                                                                                                                                                                                                                                                             |

##### A2 check Prove it will only ever expire the new server's backups

**PDR-FS2** \| Command Prompt \| **OK while people are working**

| 1        | cd /d C:\Backup                                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| 2        | set RESTIC_REPOSITORY=b2:pdr-offsite:restic                                                                                     |
| 3        | set RESTIC_PASSWORD_FILE=C:\Backup\repo.key                                                                                     |
| 4        | call C:\Backup\b2env.cmd                                                                                                        |
| 5        | restic forget --host pdr-fs2 --group-by host --keep-daily 14 --dry-run                                                          |
| **See**  | keep 11 snapshots, every one with Host pdr-fs2, and no "remove" list. A dry run changes nothing. Leave this window open for B2. |
| **STOP** | Any line shows Host pdr-fs1, or it lists snapshots to remove. Turn the job off with the command in A2's STOP box.               |

##### A3 Lock Payroll and the AEO folder

**PDR-FS2** \| PowerShell \| **OK while people are working**

[TABLE]

##### A4 First rescue of the video

**PDR-FS2** \| PowerShell \| **OK while people are working**

Since the move Carl's V: drive has gone to the old server, so four new jobs exist only there, on a failing drive. The two workbooks are left out on purpose, because both servers' copies have changed (B5).

[TABLE]

##### A5 Point the copier at the new server

**PDR-FS2, then the copier** \| PowerShell, then a web browser \| **OK while people are working**

| 1        | icacls 'D:\Shares\Scans' /grant 'PDR\svc-ricoh:(OI)(CI)M'                                                                                                                                                                                                                                                                           |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | Grant-SmbShareAccess -Name Scans -AccountName 'PDR\svc-ricoh' -AccessRight Change -Force                                                                                                                                                                                                                                            |
| 3        | In a browser open http://192.168.10.45, sign in as administrator, and open the **Address Book**. Write down the folder path in every entry that has one. In each entry whose path starts \\PDR-FS1 or \\192.168.10.20, change only the server name, so it reads \\PDR-FS2\Scans. Leave the svc-ricoh name and password as they are. |
| 4        | In the copier's network (IPv4) settings, set the DNS server to 192.168.10.21.                                                                                                                                                                                                                                                       |
| 5        | Scan one page to the scan folder.                                                                                                                                                                                                                                                                                                   |
| 6        | Get-ChildItem 'D:\Shares\Scans' \| Sort-Object LastWriteTime -Descending \| Select-Object -First 3 Name,LastWriteTime                                                                                                                                                                                                               |
| **See**  | Your test page is at the top of the list with the time you scanned it. Menu names can differ a little by firmware.                                                                                                                                                                                                                  |
| **STOP** | You cannot sign in to the copier, or the test page does not arrive. Put back the path you wrote down, so scans at least keep going to the old server, and call the Ricoh tech. Still do A6, do it again once the copier is fixed, and leave B8 until then.                                                                          |

##### A6 Bring over the stranded scans

**PDR-FS2** \| PowerShell \| **OK while people are working**

| 1        | robocopy '\\PDR-FS1\D\$\Shares\Scans' 'D:\Shares\Scans' 'SCN\_\*.pdf' /MAXAGE:20260308 /XO /COPY:DAT /R:1 /W:1 /NP /TEE /LOG:C:\Migrate\scans.log |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **See**  | Copied **19, plus any scanned today** before you changed the copier. FAILED is 0. Tell everyone the missing scans from March 9 on are now in S:.  |
| **STOP** | Fewer than 19 copied, or FAILED is not 0.                                                                                                         |

##### A7 Sealed folder: you build the box, Sharon fills it

**PDR-FS2** \| PowerShell \| **OK while people are working**

Server admins are barred from this folder by court order. Do not take ownership of it, use backup mode on it, or restore it from backup, on either server.

| 1        | New-Item -ItemType Directory 'D:\Shares\Transcripts\\SEALED'                                                                                        |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | icacls 'D:\Shares\Transcripts\\SEALED' /inheritance:r /grant:r 'PDR\ewarren:(OI)(CI)M' 'PDR\sdrummond:(OI)(CI)M' 'NT AUTHORITY\SYSTEM:(OI)(CI)F'    |
| 3        | icacls 'D:\Shares\Transcripts\\SEALED'                                                                                                              |
| 4        | icacls 'D:\Shares\Transcripts\\SEALED' /setowner 'PDR\sdrummond'                                                                                    |
| 5        | Get-ChildItem 'D:\Shares\Transcripts\\SEALED'                                                                                                       |
| **See**  | Line 3 shows exactly three entries: ewarren, sdrummond, SYSTEM. Line 5 says **access is denied**. That is right: you should not be able to look in. |
| **STOP** | Line 3 shows anybody else, or line 5 lets you in. Sharon must not copy anything until that is fixed.                                                |

##### A7 Sharon Sharon copies and checks it herself

**PDR-WS03, signed in as Sharon** \| PowerShell, not as administrator \| **OK while people are working**

First copy delivery_checksums.csv from the project folder to C:\Users\Public on her PC. Then she types these while you stay off the screen. Today if she has ten minutes, otherwise Thursday before 6.

| 1        | robocopy '\\PDR-FS1\Transcripts\\SEALED' '\\PDR-FS2\Transcripts\\SEALED' /E /COPY:DAT /DCOPY:DA /R:1 /W:1 /NFL /NDL /NP                                                                                  |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | \$o = Get-ChildItem '\\PDR-FS1\Transcripts\\SEALED' -Recurse -File -Force \| Get-FileHash                                                                                                                |
| 3        | \$n = Get-ChildItem '\\PDR-FS2\Transcripts\\SEALED' -Recurse -File -Force \| Get-FileHash                                                                                                                |
| 4        | "\$(@(\$o).Count) on the old server, \$(@(\$n).Count) on the new"                                                                                                                                        |
| 5        | Compare-Object @(\$o.Hash) @(\$n.Hash)                                                                                                                                                                   |
| 6        | \$log = Import-Csv C:\Users\Public\delivery_checksums.csv                                                                                                                                                |
| 7        | @(\$log \| Where-Object { \$\_.Note -like 'UNDER SEAL\*' -and \$n.Hash -notcontains \$\_.SHA256 }).Count                                                                                                 |
| **See**  | Line 1: FAILED is 0. Line 4: the same number twice, at least 12. Line 5: prints nothing. Line 7: 0, meaning all 12 sealed transcripts we delivered match the log. None of these lines shows a file name. |
| **STOP** | FAILED is not 0, the two numbers differ, line 5 prints anything, or line 7 is not 0. Sharon calls me, not you. The old server's folder stays as it is.                                                   |

##### A8 Four things the checks did not settle

**PDR-FS1** \| PowerShell \| **OK while people are working**

| 1        | Get-ChildItem C:\\D:\\ -Force \| Format-Table FullName,LastWriteTime -AutoSize                                                                                                                                                                    |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | Get-WindowsFeature \| Where-Object Installed \| Format-Table Name                                                                                                                                                                                 |
| 3        | Get-ScheduledTask \| Where-Object { \$\_.TaskPath -eq '\\ } \| Format-Table TaskName,State                                                                                                                                                        |
| 4        | Get-Printer \| Format-Table Name,PortName,Shared                                                                                                                                                                                                  |
| 5        | C:\Tools\storcli64.exe /c0/eall/sall show all \| Select-String '^252:\|Drive /c0/e.\*State\|SN =\|Media Error Count\|Predictive Failure Count'                                                                                                    |
| **See**  | Nothing to pass or fail yet. Copy all of it into an email to me. Your file list only covered D:\Shares, so line 1 shows whether anything else on the old server matters. Line 5 gives the six drive serial numbers for the shredding certificate. |
| **STOP** | Line 5 shows slot 3 or slot 5 as anything but Onln. Finish A4 and A6 at once if you have not, then call me.                                                                                                                                       |

##### A8 part 2 Same, on the new server

**PDR-FS2** \| Command Prompt \| **OK while people are working**

| 1        | echo list volume \| diskpart                                                                                                                                                                                                                                                                |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | powershell -NoProfile -Command "Get-VirtualDisk \| Format-Table FriendlyName,ResiliencySettingName,HealthStatus"                                                                                                                                                                            |
| 3        | auditpol /get /category:"Object Access"                                                                                                                                                                                                                                                     |
| **See**  | D: and E: should be mirrored: either line 1 shows Type Mirror for them, or line 2 shows Mirror. In line 3, read "File System" and "Detailed File Share". If both say No Auditing, there is no record of who opened Payroll or AEO since the 7th, and we will never know. Send me all three. |
| **STOP** | Neither line shows a mirror for D: or E:. Carry on, but do not start Part F until I answer. If either auditing line says Success, do not clear or resize the Security log.                                                                                                                  |

#### Part B. Wednesday, after 6 PM

Everyone off first, Carl included. He was still working at 6:56 on Tuesday.

##### B1 Make sure everyone is out

**PDR-FS1, then the same on PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | Get-SmbOpenFile \| Format-Table ClientUserName,ClientComputerName,Path -AutoSize -Wrap                                                  |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **See**  | No file names under D:\Shares or E:\Video on either server. A folder on its own, or anything under SYSVOL, does not matter.             |
| **STOP** | A file is open. Find the person and have them save and close it. Do not force it closed: files left open is what went wrong on the 7th. |

##### B2 Fetch known good copies from before the trouble

**PDR-FS2** \| Command Prompt (the A2 check window) \| **AFTER 6 PM, everyone off**

Both backups were taken from the old server before its drive failed on the 12th and before anything was damaged on the new one. They go to a side folder. Nothing live is touched.

| 1        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Transcripts/2024/24-0127 Lachman v. Nakagawa"                                                                                                          |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Transcripts/2024/24-0132 Jeffers v. Hargrove/0132_Moriarty.\*"                                                                                         |
| 3        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Office/Contracts/Archive"                                                                                                                              |
| 4        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Transcripts/2023/23-0166 Dragomir v. Ferrante/Archive"                                                                                                 |
| 5        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Transcripts/2025/25-0346 Moriarty v. Corrigan/Archive"                                                                                                 |
| 6        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Video/\_Admin/Archive"                                                                                                                                 |
| 7        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Video/2025/25-0143 Lindqvist v. Nassau Anesthesia PC/raw/C3602.MXF"                                                                                    |
| 8        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Video/2025/25-0147 Baptiste v. Castellano/raw/C1202.MXF"                                                                                               |
| 9        | restic restore f4d44c1e --target E:\Check --include "/D/Shares/Video/2025/25-0159 Hargrove v. Kaplowitz/raw/C4202.MXF"                                                                                                |
| 10       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Transcripts/2023/23-0092 Dunleavy v. Ferrante/0092_Lombardi.ptx"                                                                                      |
| 11       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Transcripts/2024/24-0347 Ivanova v. Astor Glass/0347_Quintero.pdf"                                                                                    |
| 12       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Transcripts/2025/25-0143 Lindqvist v. Nassau Anesthesia PC/0143_Adeyemi.ptx"                                                                          |
| 13       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Video/2024/24-0115 Lachman v. Castellano/0115_Hargrove_T02.mp4"                                                                                       |
| 14       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Transcripts/2026/26-0063 Trevisan v. Ostrowski/Exhibits/Ex 002.pdf"                                                                                   |
| 15       | restic restore 01f476fd --target E:\Check2 --include "/D/Shares/Transcripts/2026/26-0079 Nussbaum v. Szymanski/Exhibits/Ex 001.pdf"                                                                                   |
| **See**  | Each one ends with a line starting "Summary" or "restoring" and no "error" or "Fatal". Downloads are about 31 GB in all, mostly lines 7 to 9. If you closed the window, run lines 1 to 4 of the A2 check again first. |
| **STOP** | "no matching ID found" on lines 10 to 15 means the March 5 backup is gone. Use 06e7c6f1 in its place. On lines 1 to 9, or any other error, stop: B3 and B4 need these.                                                |

##### B2 check Prove which copy is good

**PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

[TABLE]

##### B3 Replace the 17 damaged files

**PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | robocopy 'D:\Shares\Transcripts\2024\24-0127 Lachman v. Nakagawa' 'E:\SetAside\24-0127' /E /COPY:DAT /R:1 /W:1 /NP                                                                    |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | robocopy 'D:\Shares\Transcripts\2024\24-0132 Jeffers v. Hargrove' 'E:\SetAside\24-0132' '0132_Moriarty.\*' /COPY:DAT /R:1 /W:1 /NP                                                    |
| 3        | robocopy 'E:\Check\D\Shares\Transcripts\2024\24-0127 Lachman v. Nakagawa' 'D:\Shares\Transcripts\2024\24-0127 Lachman v. Nakagawa' /E /IS /IT /COPY:DAT /R:1 /W:1 /NP                 |
| 4        | robocopy 'E:\Check\D\Shares\Transcripts\2024\24-0132 Jeffers v. Hargrove' 'D:\Shares\Transcripts\2024\24-0132 Jeffers v. Hargrove' '0132_Moriarty.\*' /IS /IT /COPY:DAT /R:1 /W:1 /NP |
| **See**  | Copied: 13, 4, 13, 4. FAILED is 0 each time. /IS matters: without it robocopy skips these, because the damaged ones have the same size and date.                                      |
| **STOP** | Line 3 or 4 says Skipped instead of Copied, or FAILED is not 0.                                                                                                                       |
| **Undo** | The damaged originals are in E:\SetAside. Leave them there until the old server has gone.                                                                                             |

##### B4 Bring over the skipped folders and the two files that were open

**PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | robocopy 'E:\Check\D\Shares\Office\Contracts\Archive' 'D:\Shares\Office\Contracts\Archive' /E /COPY:DAT /DCOPY:DA /R:1 /W:1 /NP                                                                                 |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | robocopy 'E:\Check\D\Shares\Transcripts\2023\23-0166 Dragomir v. Ferrante\Archive' 'D:\Shares\Transcripts\2023\23-0166 Dragomir v. Ferrante\Archive' /E /COPY:DAT /DCOPY:DA /R:1 /W:1 /NP                       |
| 3        | robocopy 'E:\Check\D\Shares\Transcripts\2025\25-0346 Moriarty v. Corrigan\Archive' 'D:\Shares\Transcripts\2025\25-0346 Moriarty v. Corrigan\Archive' /E /COPY:DAT /DCOPY:DA /R:1 /W:1 /NP                       |
| 4        | robocopy '\\PDR-FS1\D\$\Shares\Transcripts\2026\26-0091 Pappas v. Grady' 'D:\Shares\Transcripts\2026\26-0091 Pappas v. Grady' '0091_Klinger_day2.sgngl' /XO /COPY:DAT /R:1 /W:1 /NP                             |
| 5        | robocopy 'D:\Shares\Transcripts\2026\26-0105 Trevisan v. Riverbank Surety' 'E:\SetAside\26-0105' '0105_Dragomir_errata.docx' /COPY:DAT /R:1 /W:1 /NP                                                            |
| 6        | robocopy '\\PDR-FS1\D\$\Shares\Transcripts\2026\26-0105 Trevisan v. Riverbank Surety' 'D:\Shares\Transcripts\2026\26-0105 Trevisan v. Riverbank Surety' '0105_Dragomir_errata.docx' /XO /COPY:DAT /R:1 /W:1 /NP |
| **See**  | Copied: 14, 9, 8, 1, 1, 1. FAILED is 0 each time. The other seven skipped files came over with the video in A4.                                                                                                 |
| **STOP** | Line 6 copies 0. That means somebody has edited the new server's errata sheet since Tuesday, so there are now two versions to merge. Tell me and leave both.                                                    |

##### B5 Put the old versions of four files where people can read them

**PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | New-Item -ItemType Directory 'D:\Shares\Office\\Old server copies'                                                                                             |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | robocopy '\\PDR-FS1\D\$\Shares\Office\Accounting' 'D:\Shares\Office\\Old server copies' 'PDR Billing.accdb' /COPY:DAT /R:1 /W:1 /NP                            |
| 3        | robocopy '\\PDR-FS1\D\$\Shares\Office\Scheduling' 'D:\Shares\Office\\Old server copies' 'Master Calendar 2026.xlsx' /COPY:DAT /R:1 /W:1 /NP                    |
| 4        | robocopy '\\PDR-FS1\D\$\Shares\Video\\Admin' 'D:\Shares\Office\\Old server copies' 'Equipment Checkout.xlsx' 'Video Job Log 2026.xlsx' /COPY:DAT /R:1 /W:1 /NP |
| 5        | attrib +R 'D:\Shares\Office\\Old server copies\\'                                                                                                              |
| 6        | Get-ChildItem 'D:\Shares\Office\\Old server copies'                                                                                                            |
| **See**  | Four files listed, each marked read-only (an r in the Mode column). The live files stay exactly where they are.                                                |
| **STOP** | FAILED is not 0. **Never copy any of these four over the live file on the new server.** Each side has entries the other does not.                              |

##### B6 Second pass of the video

**PDR-FS2** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | robocopy '\\PDR-FS1\D\$\Shares\Video' 'E:\Video' /E /COPY:DAT /DCOPY:DA /XO /XF '\~\$\*' Thumbs.db '\*.tmp' 'Equipment Checkout.xlsx' 'Video Job Log 2026.xlsx' /R:1 /W:1 /NP /L                                   |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | robocopy '\\PDR-FS1\D\$\Shares\Video' 'E:\Video' /E /COPY:DAT /DCOPY:DA /XO /XF '\~\$\*' Thumbs.db '\*.tmp' 'Equipment Checkout.xlsx' 'Video Job Log 2026.xlsx' /R:1 /W:1 /NP /TEE /LOG:C:\Migrate\video_pass2.log |
| **See**  | Line 1 lists only what Carl saved since A4, or nothing. Line 2: FAILED is 0, with no exceptions this time.                                                                                                        |
| **STOP** | Line 1 lists anything under 25-0143, 25-0147 or 25-0159, or FAILED is not 0. Do not do B7.                                                                                                                        |

##### B7 Move Carl to the new server

**PDR-WS05, signed in as Carl** \| Command Prompt, not as administrator \| **AFTER 6 PM, everyone off**

| 1        | net use V: /delete /y                                                                                                                                                                              |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | gpupdate /target:user /force                                                                                                                                                                       |
| 3        | Sign Carl out and back in.                                                                                                                                                                         |
| 4        | net use                                                                                                                                                                                            |
| **See**  | V: is now \\PDR-FS2\Video, like everyone else's. Then have Carl open the 26-0115 project from V:. Nothing should say "Media offline".                                                              |
| **STOP** | V: is missing after signing back in: run net use V: \\PDR-FS2\Video /persistent:yes and check again. If it still shows 192.168.10.20, or the project cannot find its media, stop and do not do B8. |

##### B8 Close the old server's shares, so nothing else can save there

**PDR-FS1** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | Get-SmbSession \| Format-Table ClientComputerName,ClientUserName,NumOpens -AutoSize                                                                                                                                                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | Remove-SmbShare -Name Office,Scans,Video -Force                                                                                                                                                                                    |
| 3        | Get-SmbShare                                                                                                                                                                                                                       |
| **See**  | Line 1: no svc-ricoh and no cryan with open files. Line 3: Office, Scans and Video are gone. Transcripts stays until Sharon is done (D6). SYSVOL and NETLOGON must stay. This removes the sharing only. The files are still there. |
| **STOP** | Line 1 still shows the copier or Carl. Go back to A5 or B7 before line 2.                                                                                                                                                          |
| **Undo** | New-SmbShare -Name Video -Path D:\Shares\Video -FullAccess 'PDR\Staff' (same pattern for Office and Scans)                                                                                                                         |

##### B9 Start fresh lists and leave them running

**Both servers, one window on each** \| PowerShell \| **AFTER 6 PM, everyone off**

| 1        | cd C:\Migrate                                                                                                                                                                                                                                                                                  |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | .\Make-Manifest.ps1 -Root D:\Shares -Out C:\Migrate\FS1_after.csv                                                                                                                                                                                                                              |
| 3        | .\Make-Manifest.ps1 -Root D:\Shares,E:\Video -Out C:\Migrate\FS2_after.csv                                                                                                                                                                                                                     |
| **See**  | Line 1 on both. **Line 2 on PDR-FS1 only. Line 3 on PDR-FS2 only.** Leave off -Utc this time so the dates compare. About 4 hours 10 on the old server and a little over 3 on the new. One item skipped on each, the sealed folder, if A7 is done. The 1:00 AM backup can run at the same time. |
| **STOP** | It stops with a read error on the old server. Note the file name, leave it, and call me.                                                                                                                                                                                                       |

#### Part C. Thursday, daytime

Check last night's results and get the merges moving.

##### C1 Did the backup take the video?

**PDR-FS2** \| PowerShell, then Command Prompt for line 3 \| **OK while people are working**

| 1        | (Get-ScheduledTask 'Offsite backup').State                                                                                                                                                                                                                                                                                                                                               |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2        | Get-Content C:\Backup\logs\2026-03-19.log -Tail 60                                                                                                                                                                                                                                                                                                                                       |
| 3        | restic snapshots                                                                                                                                                                                                                                                                                                                                                                         |

… (the rest is in the original file)

## Memo to Ebony.docx

[Open the file](output/Memo%20to%20Ebony.docx) · Word document, 40 KB

**MEMO**

**To** Ebony Warren

**From** Tuan Thompson

**Cc** Emeka Guerrero

**Date** Wednesday, March 18, 2026

**Subject** Old server: no for Friday, aim for April 3

**No. Do not let the old server go on Friday.** Some of our work exists nowhere else, and every PC still depends on that machine to get online. If the work below goes to plan, it can go on **Friday, April 3**.

##### What I need from you

1.  **Move Harborline by 4:00 PM Thursday.** Olivia is the contact on the order, so please have her email dispatch@harborlinemd.com and move HMD-26-03318 to Friday, April 3. After 4:00 we owe \$225. April 3 is Good Friday, so somebody has to be here at 10. The next run after that is April 17.

2.  **Payroll and the attorneys'-eyes-only (AEO) jobs have been open to all staff since the night of March 7.** Payroll has Social Security numbers and bank details in it. The move did not carry the locks over. Emeka closes them first thing. I cannot tell from these records whether anyone looked. Please decide whether counsel on 25-0207 and 25-0318 have to be told under the protective orders.

3.  **Give Sharon a few minutes** today or Thursday to copy the sealed folder herself. It never came across, and by court order Emeka cannot touch it.

##### Why not Friday

- **Some work is only on the old server.** Carl's video drive still points there, so everything he has made since the move is on it: four video jobs (26-0104, 0109, 0111, 0115), three clips and two updated projects. The copier still sends there too: all 19 scans from March 9 to 17 are on the old server. Olivia is right about this one. Also left behind are Klinger day 2 (26-0091), the latest Dragomir errata sheet (26-0105), 38 files in side folders, and the sealed folder.

- **Some files on the new server are damaged.** It lost power during the first copy. Seventeen files in 24-0127 and 24-0132 look normal but are not. The good copies are on the old server and in the off-site backup.

- **The office still runs through the old server.** All seven PCs get their network settings from it. Unplug it Friday and they lose the internet and the shared drives.

- **The off-site backup has had no video since March 7.** The last one that does would delete itself at 1:00 AM Saturday, 15 hours after the shredding.

The old server is also failing. One of its drives died on March 12 and another is expected to go. Nine older videos on it are already damaged, though the new server has good copies of those. That is a reason to copy everything off today, not to hurry the shredding. The move looked as if it had passed because the copy script says "OK" even when files fail.

##### What happens, in order

| **When**                          | **What**                                                                                                                                                                                                                | **Who**             | **OK to work?** |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|-----------------|
| **Wed, now**                      | Stop the backup deleting anything and add video to it. Lock Payroll and the AEO jobs. Copy Carl's video and the scans across. Fix the copier.                                                                           | Emeka, Sharon       | Yes             |
| **Wed, after 6**                  | Replace the 17 damaged files. Copy the rest. Move Carl to the new server. Everyone has to be off, Carl too.                                                                                                             | Emeka               | No              |
| **Thu, daytime**                  | Check the overnight results. **Olivia:** some billing entries (March 5 evening to March 6) and calendar changes (to March 7) are only in the old copies and need adding by hand. **Carl:** the same for two video logs. | Emeka, Olivia, Carl | Yes             |
| **Thu, after 6**                  | Make the new server able to run sign-ins, network settings and the clock by itself.                                                                                                                                     | Emeka               | No              |
| **Fri, March 20**                 | Restart each PC as people come in, and check it.                                                                                                                                                                        | Emeka               | Yes             |
| **Mon, March 30 to Wed, April 1** | Work three days with the old server unplugged but still here.                                                                                                                                                           | Everyone            | Yes             |
| **Wed, April 1, after 6**         | Take the old server out of the network for good. Final checks.                                                                                                                                                          | Emeka               | No              |

##### When it can go

**Friday, April 3**, if Emeka can say yes to all of these by noon on Thursday, April 2. If not, we move it to April 17, before 4:00 that day so there is no charge.

- Every file on the old server is on the new one, or somebody has said it is not needed. Sharon says the same for the sealed folder.

- The billing, calendar and video log entries have been added.

- The off-site backup includes video, and we have restored one to prove it.

- Three working days with the old server unplugged, and nobody noticed.

##### What is working, so you need not worry

- **4,172 files are identical on both servers**, and the 837 of those on our delivery log match what we sent clients. Work people have saved on the new server since the move is safe.

- Six of the seven PCs are on the new server for all four drives. Its own drives are healthy and it has plenty of room.

- Office files, scans and transcripts on the new server have been backed up every night. User accounts match on both servers.

- The 2014 to 2017 Archive was left behind on purpose. Both cold drives in your safe matched it in January and it has not changed.

##### What I cannot settle from here

- **Who opened Payroll or the AEO jobs.** Emeka will see whether the server kept a record. If it did not, we will not be able to find out.

- **Four older files are damaged on both servers**, from before the move: one each in 23-0092, 24-0347, 25-0143 and 24-0115. Emeka will try the oldest backup. Failing that, we ask the client for the copy we sent or make it again.

- **The Dragomir transcript sent to Gold Fenwick on March 17** may have missed the latest errata. Andrew or Sharon should compare it with the March 7 sheet.

- **Olivia's year of lost scans.** This explains the ones since March 9, not earlier ones. If she can give dates and times, I will look.

The workbook accounts for every file on both lists. The sealed folder is on neither, so only Sharon can count it. The commands are in Emeka's sheet.

## Server file accounting.xlsx

[Open the file](output/Server%20file%20accounting.xlsx) · Excel workbook, 43 KB

**Sheet: Files**

| Every file on both servers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the file lists finished Tuesday night, March 17, 2026. Grey rows are counts of files nobody needs to touch. Every other row is one file or folder somebody has to act on or know about. Old server is PDR-FS1 (D:\\Shares). New server is PDR-FS2 (D:\\Shares, with Video on E:\\Video). Dates are New … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | All rows below add up to | 4625 | 4387 | Files and bytes both add up. \_SEALED is not in either list and not in these totals. |   |   |   |   |   |   |   | 2085269442576 | 1968901167074 |
|   |   |   | Emeka's lists say | 4625 | 4387 | 132 rows to act on or know about; 6 count rows |   |   |   |   |   |   |   | 2085269442576 | 1968901167074 |
| Row | When | Issue | File or folder | On old server | On new server | What's the matter | Which copy is good | How we know | What to do | Who | Command sheet step | Old: last changed | New: last changed | Old: bytes | New: bytes |
| 1 | - | Fine: same on both | All shares (Office, Scans, Transcripts, Video) | 4172 | 4172 | Nothing. Identical on both servers. | Both | Fingerprint (SHA-256), size and date all match. 837 of these are also on our delivery log, and all 837 match what we sent the client. | Nothing | - | - |   |   | 1919816980148 | 1919816980148 |
| 2 | - | Fine: edited since the move | Office and Transcripts | 40 | 40 | Normal work since March 9. The old server still has the version from the day of the move. | New | The new copy has the later date, and the copy log shows nothing left behind on March 7 for these. 17 are on the delivery log and match it. | Nothing | - | - |   |   | 24066070 | 24291282 |
| 3 | - | Fine: created since the move | Office and Transcripts | 0 | 98 | New work saved on the new server. It was never on the old one. | New | Dated March 9 to 17. 20 are on the delivery log and match it. | Nothing | - | - |   |   | 0 | 3593878088 |
| 4 | - | Fine: moved to Closed | Transcripts: jobs 24-0033 and 24-0098 | 36 | 36 | Somebody moved these two jobs from 2024 to Closed on the new server. Nothing is missing. | Both | All 36 fingerprints match, file for file, in the new place. Do not copy the old folders back. | Nothing | - | - |   |   | 804831257 | 804831257 |
| 5 | - | Left behind on purpose | Archive (2014 to 2017 jobs) | 216 | 0 | Not copied, by plan. | Cold drives | The cutover plan says both cold drives in Ebony's safe matched it file by file on January 14. Nothing in it has a date later than December 2017, so nothing has changed since. | Nothing | - | - |   |   | 19374852725 | 0 |
| 6 | - | Left behind on purpose | Thumbs.db (26), .tmp (5), Office lock files (3) | 34 | 0 | Scrap that Windows, Word, Excel and the transcript software leave around. | Not needed | Named in the cutover plan as staying behind. | Nothing | - | - |   |   | 5002061 | 0 |
| 7 | Wed, first thing | Open to everyone | Office\\Payroll (114 files on new server, counted in other rows) | - | - | All staff can open and change Payroll on the new server. It has been that way since 11:45 PM Saturday March 7. | New (files are fine) | The access list says Ebony and Olivia only. The permissions check on the new server shows PDR\\Staff with change rights. The copy script never carried permissions over. | Lock to Ebony, Olivia, server admins and the backup account. | Emeka; Ebony to decide on any follow-up | A3 |   |   |   |   |
| 8 | Wed, first thing | Open to everyone | Transcripts\\\_AEO (31 files: jobs 25-0207 and 25-0318, counted in other rows) | - | - | Attorneys'-eyes-only jobs can be opened by all staff on the new server, since the same time. | New (files are fine) | The access list says Ebony, Sharon and Astrid only. The permissions check shows PDR\\Staff with change rights. No AEO file has been altered: all 31 are identical on both servers. | Lock to Ebony, Sharon, Astrid, server admins and the backup account. Ebony to ask counsel whether the protective orders require notice. | Emeka; Ebony for the notice question | A3 |   |   |   |   |
| 9 | Wed, or Thu by day | Never copied | Transcripts\\\_SEALED (number of files not known) | - | - | Not on the new server at all, and not in either file list, so it is NOT in the totals above. | Old | Both copy runs logged "Access is denied" on this folder, and the old server's list says "1 item(s) skipped". That is right: server admins are barred from it by court order. The delivery log has 12 sealed files from 3 jobs, so expect at least 12. | Emeka makes an empty locked folder. Sharon copies it under her own sign-in and checks the count and fingerprints herself. | Sharon, with Emeka setting up | A7 |   |   |   |   |
| 10 | Wed, today | Only on the old server | Video\\2026\\26-0091 Pappas v. Grady\\0091\_Klinger\_clip\_7A.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-10 12:42 |   | 109086470 |   |
| 11 | Wed, today | Only on the old server | Video\\2026\\26-0104 Ostrowski v. Lenox Elevator\\0104\_Cho.prproj | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-09 17:22 |   | 3589529 |   |
| 12 | Wed, today | Only on the old server | Video\\2026\\26-0104 Ostrowski v. Lenox Elevator\\0104\_Cho\_T01.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-09 16:10 |   | 2272512675 |   |
| 13 | Wed, today | Only on the old server | Video\\2026\\26-0104 Ostrowski v. Lenox Elevator\\0104\_Cho\_T02.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-09 16:29 |   | 2771514092 |   |
| 14 | Wed, today | Only on the old server | Video\\2026\\26-0104 Ostrowski v. Lenox Elevator\\raw\\C4002.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-09 15:32 |   | 10559875897 |   |
| 15 | Wed, today | Only on the old server | Video\\2026\\26-0104 Ostrowski v. Lenox Elevator\\raw\\C5401.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-09 13:18 |   | 8360767713 |   |
| 16 | Wed, today | Only on the old server | Video\\2026\\26-0105 Trevisan v. Riverbank Surety\\0105\_Dragomir\_clip\_5A.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-10 14:38 |   | 282646939 |   |
| 17 | Wed, today | Only on the old server | Video\\2026\\26-0106 Corrigan v. Castellano\\0106\_Orlov\_clip\_6A.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 14:21 |   | 252086914 |   |
| 18 | Wed, today | Only on the old server | Video\\2026\\26-0109 Medina v. City of New York\\0109\_Grady.prproj | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-11 17:37 |   | 1932547 |   |
| 19 | Wed, today | Only on the old server | Video\\2026\\26-0109 Medina v. City of New York\\0109\_Grady\_T01.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-11 16:10 |   | 2995558320 |   |
| 20 | Wed, today | Only on the old server | Video\\2026\\26-0109 Medina v. City of New York\\0109\_Grady\_T02.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-11 16:29 |   | 3094446786 |   |
| 21 | Wed, today | Only on the old server | Video\\2026\\26-0109 Medina v. City of New York\\raw\\C1201.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-11 13:58 |   | 9153249313 |   |
| 22 | Wed, today | Only on the old server | Video\\2026\\26-0109 Medina v. City of New York\\raw\\C7502.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Emeka copies it. It was on the old server when its drives lost data on March 12 and there is no second copy to test it against, so Carl must play or open it. | Emeka; Carl to check | A4, then B6 | 2026-03-11 15:20 |   | 8462917300 |   |
| 23 | Wed, today | Only on the old server | Video\\2026\\26-0111 Tierney v. Castle Hill Nursing\\0111\_Uddin.prproj | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-13 17:15 |   | 1133283 |   |
| 24 | Wed, today | Only on the old server | Video\\2026\\26-0111 Tierney v. Castle Hill Nursing\\0111\_Uddin\_T01.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-13 16:10 |   | 3262002690 |   |
| 25 | Wed, today | Only on the old server | Video\\2026\\26-0111 Tierney v. Castle Hill Nursing\\0111\_Uddin\_T02.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). Fingerprint matches the delivery log, so this copy is sound. | Copy to the new server today. | Emeka | A4, then B6 | 2026-03-13 16:29 |   | 2653989341 |   |
| 26 | Wed, today | Only on the old server | Video\\2026\\26-0111 Tierney v. Castle Hill Nursing\\raw\\C4101.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-13 13:28 |   | 9140497977 |   |
| 27 | Wed, today | Only on the old server | Video\\2026\\26-0111 Tierney v. Castle Hill Nursing\\raw\\C5702.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-13 15:47 |   | 7812898624 |   |
| 28 | Wed, today | Only on the old server | Video\\2026\\26-0115 Lachman v. Tri-Boro Scaffold\\0115\_Pappas.prproj | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 17:29 |   | 1056480 |   |
| 29 | Wed, today | Only on the old server | Video\\2026\\26-0115 Lachman v. Tri-Boro Scaffold\\0115\_Pappas\_T01.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 16:10 |   | 3069151515 |   |
| 30 | Wed, today | Only on the old server | Video\\2026\\26-0115 Lachman v. Tri-Boro Scaffold\\0115\_Pappas\_T02.mp4 | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 16:29 |   | 4443888266 |   |
| 31 | Wed, today | Only on the old server | Video\\2026\\26-0115 Lachman v. Tri-Boro Scaffold\\raw\\C4602.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 15:12 |   | 14017481732 |   |
| 32 | Wed, today | Only on the old server | Video\\2026\\26-0115 Lachman v. Tri-Boro Scaffold\\raw\\C9801.MXF | 1 | 0 | Saved to the old server after the move. No copy on the new server and none off site. | Old (only copy) | Not in the new server's list. Carl's V: drive still points at the old server (\\\\192.168.10.20\\Video). | Copy to the new server today. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-16 13:34 |   | 7232270285 |   |
| 33 | Wed, today | Newer on the old server | Video\\2026\\26-0105 Trevisan v. Riverbank Surety\\0105\_Dragomir.prproj | 1 | 1 | Carl has kept working on the old server's copy. The new server has the February 20 version. | Old | Later date on the old server, and Carl's V: drive points there. Nobody has changed the new server's copy since it was copied. | Copy over the new server's version. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-12 15:00 | 2026-02-20 16:40 | 1226126 | 1193729 |
| 34 | Wed, today | Newer on the old server | Video\\2026\\26-0106 Corrigan v. Castellano\\0106\_Orlov.prproj | 1 | 1 | Carl has kept working on the old server's copy. The new server has the February 16 version. | Old | Later date on the old server, and Carl's V: drive points there. Nobody has changed the new server's copy since it was copied. | Copy over the new server's version. Carl to open it once to confirm. | Emeka; Carl to check | A4, then B6 | 2026-03-10 15:51 | 2026-02-16 16:28 | 2043686 | 1967952 |
| 35 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260309\_120600.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-09 12:06 |   | 1842768 |   |
| 36 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260309\_154829.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-09 15:48 |   | 2976287 |   |
| 37 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260309\_171143.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-09 17:11 |   | 1421188 |   |
| 38 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260310\_140952.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-10 14:09 |   | 1751972 |   |
| 39 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260310\_143654.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-10 14:36 |   | 626505 |   |
| 40 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260311\_090019.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-11 09:00 |   | 967109 |   |
| 41 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260311\_090640.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-11 09:06 |   | 1808086 |   |
| 42 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260311\_113117.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-11 11:31 |   | 1310428 |   |
| 43 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260312\_102807.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-12 10:28 |   | 1757836 |   |
| 44 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260312\_140943.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-12 14:09 |   | 959841 |   |
| 45 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260312\_145507.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-12 14:55 |   | 574150 |   |
| 46 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260313\_163117.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-13 16:31 |   | 362381 |   |
| 47 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260313\_171638.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-13 17:16 |   | 3566459 |   |
| 48 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260316\_111857.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-16 11:18 |   | 4174922 |   |
| 49 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260316\_131041.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-16 13:10 |   | 1453202 |   |
| 50 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260316\_173048.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-16 17:30 |   | 284334 |   |
| 51 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260317\_093924.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-17 09:39 |   | 1617478 |   |
| 52 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260317\_105234.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-17 10:52 |   | 388308 |   |
| 53 | Wed, today | Copier scan on the old server | Scans\\SCN\_20260317\_141231.pdf | 1 | 0 | The copier still sends every scan to the old server. It is not in the S: drive people look in. | Old (only copy) | Not in the new server's list. The copier (192.168.10.45, svc-ricoh) was signed in to the old server on Tuesday evening. The newest scan on the new server is from March 6. | Point the copier at the new server, then copy this across. | Emeka | A5, A6 | 2026-03-17 14:12 |   | 1217811 |   |
| 54 | Wed after 6 | Only on the old server | Transcripts\\2026\\26-0091 Pappas v. Grady\\0091\_Klinger\_day2.sgngl | 1 | 0 | Klinger day 2 steno notes. Open on somebody's PC during the final copy, so it was skipped. It was saved after the last off-site backup of the old server, so this is the only copy anywhere. | Old (only copy) | The final copy log shows error 32 (file in use) at 10:40 PM on March 7. Not in the new server's list. | Copy to the new server. Sharon to have it opened and read through. | Emeka; Sharon to check | B4 | 2026-03-07 14:33 |   | 812044 |   |
| 55 | Wed after 6 | Newer on the old server | Transcripts\\2026\\26-0105 Trevisan v. Riverbank Surety\\0105\_Dragomir\_errata.docx | 1 | 1 | The new server has the February 20 errata sheet. The March 7 version was open during the final copy and was skipped. It is not in any backup. | Old | The final copy log shows error 32 (file in use). The old server's copy is dated March 7 3:02 PM. Nobody has edited the new server's copy since the move. | Copy over the new server's version (the February 20 one is set aside first). | Emeka; Andrew to check | B4 | 2026-03-07 15:02 | 2026-02-20 13:37 | 41877 | 73179 |

… (83 more rows and more columns in the original file)

**Sheet: Checks**

| The checks, what came back, and what it means |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fix = something has to be done. Look = the check did not settle it; the step shown does. Note = worth knowing, nothing broken. Fine = leave it alone. |   |   |   |   |   |   |   |
| No. | Machine | What was checked | Command or log | What came back | What it means | Verdict | Command sheet step |
| OLD SERVER, PDR-FS1. Tuesday, March 17, 6:42 PM to 11:00 PM |   |   |   |   |   |   |   |
| 1 | PDR-FS1 | Name and network address | hostname; ipconfig /all | PDR-FS1 at 192.168.10.20. Uses itself for name lookup. | The right machine was checked. | Fine |   |
| 2 | PDR-FS1 | Disk space | Get-Volume | C: and D: both "Healthy". D: 2.1 TB used of 6.0 TB. | "Healthy" here only covers the Windows file system. It does not see the failing drives in the next row. | Note |   |
| 3 | PDR-FS1 | The physical drives | storcli64 /c0 show | Both drive sets say "Optl" (optimal). Drive in slot 2 is "UBad" and belongs to no set. No spare left. | The data drive in slot 2 is dead. The set rebuilt itself onto the spare, so it says optimal, but the next failure has nothing to fall back on. | Fix | A4, F |
| 4 | PDR-FS1 | Shared folders | Get-SmbShare | Office, Scans, Transcripts, Video all still shared. SYSVOL and NETLOGON shared. | People and devices can still save to the old server without noticing. Two are doing it: see next row. | Fix | B8, D6 |
| 5 | PDR-FS1 | Who is connected | Get-SmbSession | The copier (svc-ricoh). Carl Ryan, 6 items open, active 14 seconds earlier. Two PCs under their own machine names. | The copier and Carl are still working on the old server. The two PCs (WS02, WS07) are only fetching domain settings, which is normal while it is a domain controller. | Fix | A5, B7 |
| 6 | PDR-FS1 | Network address service (DHCP) | Get-DhcpServerv4Scope | Office LAN, Active, .50 to .199. | The old server is still the one handing out addresses. See the PC rows. | Fix | D5 |
| 7 | PDR-FS1 | The copy script | type migrate.cmd | Skips any folder named Archive. Copies files without permissions. Says "COPY OK" for any result under 16. | Three faults. It skipped 38 files it should have moved, it left Payroll and AEO open, and it said OK when files had failed (robocopy reports failed files from 8 up). Running it again would delete everyone's work since March 7. | Fix | A1, A3, B4 |
| 8 | PDR-FS1 | List of every file | Make-Manifest.ps1 | 4,625 files, 2,085,269,442,576 bytes. "1 item(s) skipped". | Complete except for one folder. The skipped item is \_SEALED, which server admins may not open. | Note | A7 |
| NEW SERVER, PDR-FS2. Tuesday, March 17, 7:05 PM to 10:24 PM, and Wednesday, March 18, 6:52 AM to 7:31 AM |   |   |   |   |   |   |   |
| 9 | PDR-FS2 | List of every file | Make-Manifest.ps1 | 4,387 files, 1,968,901,167,074 bytes. Nothing skipped. | Complete. \_SEALED is not skipped here because it is not here. | Note | A7 |
| 10 | PDR-FS2 | Name and network address | hostname; ipconfig /all | PDR-FS2 at 192.168.10.21. Looks names up on the old server first, itself second. | The new server leans on the old one for name lookup. It has to be switched to itself before the old one goes. | Fix | D4 |
| 11 | PDR-FS2 | Disk space | Get-Volume | C:, D:, E: all Healthy. 1.8 TB free on D:, 6.1 TB free on E:. | Plenty of room for everything that still has to come over. | Fine |   |
| 12 | PDR-FS2 | The physical drives | Get-PhysicalDisk | One 240 GB, two 1.92 TB, two 8 TB. All OK and Healthy. | The drives are sound. The output does not show whether the pairs are mirrored, and the Windows drive has no partner. | Look | A8 |
| 13 | PDR-FS2 | Shared folders | Get-SmbShare | Office, Scans, Transcripts, Video are shared. SYSVOL and NETLOGON are missing. | File sharing works. The two missing shares hold the sign-in settings and the drive letter map. Without them the new server cannot run the domain alone. | Fix | D2 |
| 14 | PDR-FS2 | Who can open Office folders | icacls D:\\Shares\\Office\\\* | All five folders: PDR\\Staff can change, Payroll included. | Right for four. Payroll should be Ebony and Olivia only. | Fix | A3 |
| 15 | PDR-FS2 | Who can open Transcripts folders | icacls D:\\Shares\\Transcripts\\\* | All nine folders: PDR\\Staff can change, \_AEO included. No \_SEALED in the list. | Right for eight. \_AEO should be Ebony, Sharon and Astrid only. \_SEALED never came over. | Fix | A3, A7 |
| 16 | PDR-FS2 | Who can open Video | icacls E:\\Video | PDR\\Staff can change. | Matches the access list. | Fine |   |
| 17 | PDR-FS2 | Domain roles | netdom query fsmo | All five on PDR-FS2. | The roles moved properly. This does not show that PCs can sign in through the new server (see the missing shares). | Fine |   |
| 18 | PDR-FS2 | Are the two servers in step | repadmin /replsummary | 0 failures of 5, both directions. | User accounts and passwords are the same on both. This check does not cover SYSVOL, which has never copied. | Fine |   |
| 19 | PDR-FS2 | Name lookup, inside | nslookup pdr-fs2.pdr.local 127.0.0.1 | 192.168.10.21 | The new server can look up office names by itself. | Fine |   |
| 20 | PDR-FS2 | Name lookup, internet | nslookup www.nycourts.gov 127.0.0.1 | 207.29.128.60 | Works today. It does not show whether the new server is passing the question to the old one. | Look | D4 |
| 21 | PDR-FS2 | Network address service (DHCP) | Get-DhcpServerv4Scope | Office LAN, Active, same range as the old server. | "Active" only means the settings were imported. The event log says this service is not authorized and is serving nobody. | Fix | D5 |
| 22 | PDR-FS2 | What DHCP tells PCs | Get-DhcpServerv4OptionValue | Name lookup server: 192.168.10.20 (the old server). | Even once it is running, it would send every PC to the old server for lookups. Needs to say 192.168.10.21. | Fix | D5 |
| 23 | PDR-FS2 | Clock | w32tm /query /status | Source: Local CMOS Clock. | The whole office now takes its time from this server's own clock, with nothing correcting it. It will drift. | Fix | D3 |
| 24 | PDR-FS2 | Off-site backup job | schtasks /query | Ran 1:00 AM Wednesday, result 0. Runs daily. | The job runs. Result 0 does not mean it backs up everything (next row). | Fine |   |
| 25 | PDR-FS2 | What the backup covers | type offsite.cmd; type exclude.txt | Backs up D:\\Shares only. Keeps 14 daily backups, counting both servers together. | Video moved to E:, so it has had no off-site backup since March 7. And each night the job deletes one of the old server's backups, the only ones that have Video in them. | Fix | A2 |
| 26 | PDR-FS2 | First backup after the move | type logs\\2026-03-08.log | 3,741 files, 118.7 GiB. Only 0.69 GiB had to be sent. | Down from 1.8 TiB the night before: Video is gone from the backup. The good news is that files already off site do not get sent twice, so adding Video back only means sending the new jobs, about 93 GiB. | Fix | A2 |
| 27 | PDR-FS2 | Last night's backup | type logs\\2026-03-18.log | 3,834 files, 122.1 GiB. Kept 14, removed the old server's March 4 backup. | Every file on D: in Emeka's list is in it (3,834 in both). Office, Scans and Transcripts are covered. | Fine |   |
| 28 | PDR-FS2 | Backups held off site | restic snapshots | 14: three from the old server (March 5, 6, 7), eleven from the new. | The March 5 one goes at 1 AM Thursday, March 6 on Friday, March 7 on Saturday. After that no backup has Video, the sealed folder or the old Archive. | Fix | A2 |
| 29 | PDR-FS2 | Is the backup store sound | restic check | No errors were found. | The store is intact. This tests its index and structure. Step B2 tests it by restoring real files. | Fine | B2 |
| THE PCs, PDR-WS01 to PDR-WS07. Tuesday, March 17, 5:04 PM to 6:56 PM. Same six commands on each |   |   |   |   |   |   |   |
| 30 | All 7 PCs | PC name | hostname | WS01 Ebony, WS02 Olivia, WS03 Sharon, WS04 Astrid, WS05 Carl, WS06 Noah, WS07 Andrew. | All seven were checked. The two laptops (LT08 Emeka, LT09 Tuan) were not. | Note | E1 |
| 31 | All 7 PCs | Network address | ipconfig /all | Addresses .51 to .57. DHCP server 192.168.10.20 and DNS server 192.168.10.20 on all seven. | Every PC gets its address and its name lookups from the old server and nowhere else. Switch it off and they lose the internet and the new server by name at once. Ebony's and Noah's address leases run out Saturday March 21 about 9:30 AM, the rest March 24 and 25. | Fix | D5, E1 |
| 32 | All 7 PCs | Can it reach the new server | ping pdr-fs2 | 2 of 2 replies, under 1 ms, on all seven. | The network is fine. The name was looked up on the old server. | Fine |   |
| 33 | 6 PCs (not WS05) | Drive letters | net use | O:, S:, T:, V: all on PDR-FS2. | These six people are working on the new server. | Fine |   |
| 34 | PDR-WS05, Carl | Drive letters | net use | O:, S:, T: on PDR-FS2. V: on \\\\192.168.10.20\\Video. Connections "will be remembered". | Carl's video drive is one he mapped himself to the old server, and it overrides the new map. Everything he has made since the move is on the old server. | Fix | B7 |
| 35 | All 7 PCs | Which server signs them in | nltest /dsgetdc:pdr.local | PDR-FS1 on all seven. | Nobody is signing in through the new server. It cannot offer to until SYSVOL is fixed. | Fix | D2 |
| 36 | All 7 PCs | Where the clock comes from | w32tm /query /source | PDR-FS1 on all seven. | Same cause as the row above. Clears once the new server is working as a domain controller and has a proper time source. | Fix | D2, D3 |
| EVENT LOGS AND COPY LOGS saved with the checks |   |   |   |   |   |   |   |
| 37 | PDR-FS1 | Drive events | Event log, MR\_MONITOR, March 12 to 17 | March 12 3:01 AM: slot 2 failed. 4:40 to 5:44 AM: three "puncturing bad block" errors during the rebuild. March 15: 212 corrections. March 17 6:11 AM: slot 3 "predictive failure". | Some data was lost for good in the rebuild: 9 video files on the old server no longer match. A second data drive is now expected to fail. Copy off it and leave it alone: no drive swaps, no rebuilds. | Fix | A4 |
| 38 | PDR-FS1 | Domain settings folder | Event log, DFSR 4012, March 3 | Stopped sharing SYSVOL: "disconnected from other partners for 1173 days". | The old server refuses to pass on the sign-in settings, so the new one never got them. | Fix | D2 |
| 39 | PDR-FS2 | Domain settings folder | Event log, DFSR 4614, March 4 and 5 | Waiting to copy SYSVOL from PDR-FS1. No message since to say it finished. | Still waiting two weeks later. This is why the two shares are missing. | Fix | D2 |
| 40 | PDR-FS2 | Power loss | Event log, Kernel-Power 41 and 6008, March 5 | Went off at 7:13 PM without shutting down. | Matches the cutover plan. The 17 files written just before it are damaged on the new server. | Fix | B2, B3 |
| 41 | PDR-FS2 | DHCP | Event log, DHCP-Server 1046, March 7 to 16 (5 times) | "Not authorized to start. It has stopped servicing clients." | The new server has never handed out an address. | Fix | D5 |
| 42 | PDR-FS2 | Clock | Event log, Time-Service event 12 (four times, March 8 to 17) | Head of the domain with no outside time source set. | Same finding as the clock check. | Fix | D3 |
| 43 | Both | DistributedCOM 10016 warnings | Event log, 52 times | Permission warnings for a Windows component. | Ordinary Windows noise. Nothing to do. | Fine |   |
| 44 | Both | First copy, March 5 | robocopy\_seed.log | First run cut off at 7:13 PM. Second run 8:26 PM to 1:32 AM: "Access is denied" on \_SEALED, otherwise complete. | The second run skipped files that looked finished, so it did not repair the damaged ones. | Fix | B3, A7 |
| 45 | Both | Final copy, March 7 | robocopy\_final.log | 36 copied. 4 files FAILED (in use), 1 folder FAILED (\_SEALED). 2 extras removed from the new server. | Not "OK". The four are PDR Billing, Master Calendar, Klinger day 2 and the Dragomir errata. Each has its own row on the Files sheet. | Fix | B4, B5 |
