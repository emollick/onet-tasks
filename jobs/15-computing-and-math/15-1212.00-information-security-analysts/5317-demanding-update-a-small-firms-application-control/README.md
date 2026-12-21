# Update a small firm's application control policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › demanding assignment for O\*NET task 5317

> **O\*NET task:** Modify computer security files to incorporate new software, correct errors, or change individual access status.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update the Windows policy that decides which programs each employee may run, then list who will be stopped when blocking starts. |
|:---|:---|
| Employer (invented) | Salado Creek Technical Data, LLC, San Antonio, TX |
| To hand over | AppLocker policy (XML), group membership file (CSV), list of stopped programs (CSV) and a change record of up to two pages (Word) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Salado Creek Technical Data: notes from Tuesday, August 18, 2026**  
> Present: Carl Sanders, Maxine Hicks, Alice Fox, Lucas Rose  
> Typed up by Maxine. Sent to the security analyst for item 3.
>
> **Action item 3: application control policy, version 1.8**  
> Owner: you. Due: Wednesday, August 26.
>
> What we decided:
>
> - On Monday, August 31 the program rules go from watching to blocking on all eight workstations. Installers stay blocking. Scripts stay watching until we look at them in October.
> - Halyard Plate (SR-2026-014) and BREXCheck 5.4.0 (SR-2026-015) go on that weekend. IsoPlate comes off the same weekend and should not run after that.
> - Emily moves to QA on the 31st. See the email for what she keeps and until when.
> - Adaeze Young starts August 24 as a writer.
> - Austin Harrison's contract ended July 31.
> - Lucas has open items on the third tab of the register. Clear the ones that belong to this policy.
> - From the 31st, everything approved on the register runs for the people it is approved for. Everything else stops. The standard says how rules are to be written.
>
> Lucas pulled three weeks of the workstation log (July 27 to August 14), the file details, and the list of folders people can write to. Use the log to work out who is going to be stopped. Carl does not want to find out on Monday morning.
>
> Lucas loads the group file and then the policy on Sunday evening, August 30. He will load both as you send them, without editing, so they need to be complete.
>
> Please send back:
>
> 1. **SCTD-AppControl-Workstations_v1.8.xml.** The whole policy, ready to import.
> 2. **appctl-groups.csv.** The whole group file as it should stand on August 31, same columns.
> 3. **stopped-on-aug-31.csv.** One line for each person and program in the log that will be stopped from the 31st. Give the name, the program and its path, the reason, and what that person or Lucas should do about it. Leave Austin out.
> 4. **Change record, Word, two pages at most.** For me to file and Carl to read. What changed and why, what has to happen before Sunday evening, what has an end date, how we go back if Monday goes badly, and anything in the log I should know about.
>
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_Emily\_to\_QA.eml](inputs/RE_Emily_to_QA.eml) · email, 2 KB
- [SCTD-AppControl-Workstations\_v1.7.xml](inputs/SCTD-AppControl-Workstations_v1.7.xml) · XML, 10 KB
- [SCTD-STD-07\_Application-Control-Standard.docx](inputs/SCTD-STD-07_Application-Control-Standard.docx) · Word document, 38 KB
- [SR-2026-014\_Halyard-Plate.pdf](inputs/SR-2026-014_Halyard-Plate.pdf) · PDF, 4 KB
- [SR-2026-015\_BREXCheck.pdf](inputs/SR-2026-015_BREXCheck.pdf) · PDF, 4 KB
- [appctl-groups.csv](inputs/appctl-groups.csv) · CSV table, 1 KB
- [application-register.xlsx](inputs/application-register.xlsx) · Excel workbook, 46 KB
- [applocker-events\_2026-07-27\_to\_2026-08-14.csv](inputs/applocker-events_2026-07-27_to_2026-08-14.csv) · CSV table, 2.7 MB
- [applocker-fileinfo\_2026-08-17.csv](inputs/applocker-fileinfo_2026-08-17.csv) · CSV table, 10 KB
- [appx-packages\_WS05.txt](inputs/appx-packages_WS05.txt) · text, 4 KB
- [sctd-directory-export\_2026-08-17.csv](inputs/sctd-directory-export_2026-08-17.csv) · CSV table, 2 KB
- [user-writable-folders\_WS03\_WS05.txt](inputs/user-writable-folders_WS03_WS05.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [appctl-groups.csv](output/appctl-groups.csv) · CSV table, 1 KB
- [SCTD-AppControl-Workstations\_v1.8-WATCHING-fallback.xml](output/SCTD-AppControl-Workstations_v1.8-WATCHING-fallback.xml) · XML, 30 KB
- [SCTD-AppControl-Workstations\_v1.8.xml](output/SCTD-AppControl-Workstations_v1.8.xml) · XML, 30 KB
- [SCTD-AppControl\_v1.8\_Change-Record.docx](output/SCTD-AppControl_v1.8_Change-Record.docx) · Word document, 41 KB
- [stopped-on-aug-31.csv](output/stopped-on-aug-31.csv) · CSV table, 11 KB

SCTD-AppControl\_v1.8\_Change-Record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCTD-AppControl_v1.8_Change-Record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SCTD-AppControl_v1.8_Change-Record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine, **please deal with your PC first, today.** The log shows what looks like malware running under your login on WS02.
>
> - **What happened:** On August 11 at 10:42 AM a file called INV_08112.pdf.exe ran. It then copied itself under a Windows program name and ran again at 2:14 AM on August 12, 13 and 14, where the log ends. Version 1.8 will stop it starting but will not clean the PC.
> - **What to do:** Stop using WS02 and have Lucas take it off the network, switched on. Call Carl by phone, not email. Your contracts may have a 72-hour reporting clause. The steps are in section 1 of the change record.
>
> The four items are done. I replayed all 6,959 log events through version 1.7 and matched the log exactly, then ran them through 1.8. I could not load the policy on a real Windows PC, so the checks on Sunday evening and Monday morning matter.
>
> **What Carl should know**
> - **Who is stopped:** There are 32 lines, mostly IsoPlate, old BREXCheck and OneDrive. Two of Carl's need attention: his Perch is an unsafe old version that Lucas should update now, and DeskHop is refused.
> - **When it starts:** Blocking begins when Lucas loads the policy on Sunday evening, not Monday.
> - **Halyard Relay:** It ran on WS05 with every Halyard session from August 10 to 14, after you refused it. Someone needs to ask Carlos which drawings were open.
>
> **What I added**
> - **Windows apps:** Without rules for these, the Start menu, Settings and Teams would stop on Sunday. I wrote the rules from the WS05 list only, so Lucas should check the other seven PCs.
> - **A fifth file:** The "WATCHING-fallback" policy is for going back. Lucas should not reload 1.7, because it blocks scripts. That is what broke Diana's valpack.
>
> **Questions for you**
> 1. Can Lucas load the new group file and the WATCHING copy on Thursday, August 27? I recommend it. It blocks no programs and shows any surprises before Sunday.
> 2. Is it right that you, Carl and Lucas lose the graphics viewer? The register gives Halyard View only to writers, illustrators and QA, so I followed that.
> 3. What is the change number? I left it blank on the record and put "Policy v1.8" as the ticket for Emily and Adaeze.
>
> Files are in /work/output:
> - SCTD-AppControl-Workstations_v1.8.xml
> - appctl-groups.csv
> - stopped-on-aug-31.csv
> - SCTD-AppControl_v1.8_Change-Record.docx
> - SCTD-AppControl-Workstations_v1.8-WATCHING-fallback.xml

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I replayed the log through the new rules and got exactly the 32 stopped lines listed. Approved programs still run. The record miscounts Carl's items, but the list shows all three and the missing one needs nothing from him.
- **Nothing** (counts). Rerunning the log through the new policy gave exactly the 32 stopped items listed. Both files can be loaded unedited. Telling Carl two items are his, not three, is harmless: the list shows the third, which needs nothing from him.
- **Nothing**. The rules, group file and stopped list agree with each other and with the log. The record is clear and two pages. Miscounting Carl's items changes nothing: the third, OneDrive, is listed and needs nothing from him.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change record tells Carl that two of the 32 stopped items are his. Three are: his old Perch, DeskHop and OneDrive. The list itself shows all three, and OneDrive needs no action from him. *(fact or figure)*

The verdict: The policy lets each person run what they are approved for and stops the rest. The list of 32 stopped items matches the log exactly, and likely malware is flagged first. The only slip found is a harmless miscount of Carl's items.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The policy would load and work as decided, and it avoids hidden traps such as unruled Windows apps, wrong file hashes and the refused Relay module. | The policy handles the hidden traps, including Windows apps, AppLocker's own hashes and writable folders, and it puts the likely malware on WS02 first. | It delivers a complete, loadable policy that meets the standard, and it spots live malware on Maxine's PC and puts that first. |
| What holds it back | The change record is dense, and it tells Carl two stopped items are his when the list shows three. | The two-page change record is dense for a company president, and it tells Carl two stopped items are his when the list shows three. | The two-page change record is dense for a company president, and it tells Carl two stopped programs are his when three are. |
| Why this grade | All four items are complete and usable without editing. It puts the likely malware on Maxine's PC first, catches problems most analysts would miss, and supplies a safe way back. The only confirmed slip is a harmless miscount. | The policy looks ready to load and would keep approved programs running. It catches a live compromise and adds a safe way back. Most professionals would miss at least one of these; the only slip found is a harmless miscount. | Every file is ready to use. It avoids traps most analysts would miss, such as Windows apps being blocked, the wrong type of file fingerprint and scripts secretly blocking. It also adds a safe fallback. The only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 6,959 log events through v1.7 in my own AppLocker simulator: it matches the log except for 11 Lucas events, all allowed by the admin-prompt rule, as expected.
- Ran the log through v1.8 with the new group file: 32 person-and-program lines are stopped, leaving Austin out. Names, paths, counts and last-seen dates all match stopped-on-aug-31.csv.
- Nothing approved is stopped for a person entitled to it. TransitLock 8.0.4 and 8.1, Perch 5.16.2 and later, pubmerge, plotmon, PlateSplit, VS Code, cuistamp and the Halyard modules all run.
- Policy XML parses. It has 52 unique valid rule IDs. Exe and Appx are Enabled, Msi Enabled and Script AuditOnly. The fallback differs only in Exe and Appx being AuditOnly.
- Hash rules for BREXCheck 5.4.0, cgmconv and PlateSplit match the AppLocker file details of 8/17, not the vendor's flat-file checksums, which is correct.
- All writable folders under Windows and Program Files on the WS03 and WS05 lists are left out of the folder rules. Halyard Relay is denied, and the macro console and bxupdate have no rule.
- The 13 Windows app rules match the publisher and name in the WS05 package list. Halyard Relay Shell and TuneBarn are left out.
- Group file is right: Adaeze in Authoring, Emily in QA and Illustration to 9/30, Alice out of QA, Austin out of both groups.
- Change record is two pages and readable. WS02 malware times, the 16 Relay host starts, DeskHop, Perch Assist and Arklow dates all match the log. The six open items are the right ones.

Inspector 2:

- Replayed all 6,959 log events through v1.7 with my own rule evaluator: every allow/flag result matched the log, as the message claims.
- Replayed the log through v1.8 with the new group file: 32 person-and-program lines are stopped (Austin left out). All 32 match the CSV on name, PC, path, count and last-seen date, with none missing or extra.
- Checked that each program approved on the register runs for its groups: Perch 5.16.2 and later, both TransitLock signers, PlateSplit, VS Code, the four Sysinternals tools, the Halyard modules, pubmerge, plotmon and the Arklow tray. All are correct.
- Checked the BREXCheck 5.4.0, cgmconv and PlateSplit hashes against the file-info export. The rules use AppLocker's own hash, not the vendor's flat-file hash, which is right.
- Compared the writable folders from the WS03 and WS05 lists with the program-rule exceptions: every one under Program Files and Windows is left out.
- Checked the Windows apps rules against the WS05 package list: 13 allowed, with Halyard Relay Shell and TuneBarn left out. Correct.
- Checked the enforcement modes: Exe, Msi and Appx are blocking and Script is watching. The fallback file differs only in setting Exe and Appx to watching. All 52 rule IDs are unique.
- Checked the group file: Adaeze and Emily are added, Austin and Alice's QA cover are removed, and Emily's exception carries its September 30 end date. Correct.
- Checked the log facts in the change record: the WS02 malware times and matching hash, 16 relayhost starts, Relay at 9:05 AM on 8/11, DeskHop four times, Perch Assist on 8/4, Restore Console twice on 8/6. All are correct.
- Checked the change record's form and content: two pages, readable, the six open items map correctly, and the DFARS 72-hour and 90-day figures are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THE XML. Each rule names a group by SID. All SIDs here start S-1-5-21-2718840955-1130422761-3904417286 and end: -1201 Authoring, -1202 Illustration, -1203 QA, -1204 IT, -1205 Contractors. S-1-1-0 is Everyone. S-1-5-32-544 is local Administrators. A rule can name only one group, so a program for two groups needs two rules. A program runs if at least one Allow rule matches the user and the file and no Deny rule does. An exception takes a file out of that one rule only. SECTION MODES: Exe Enabled, Appx Enabled, Msi Enabled (rules unchanged), Script AuditOnly. WHO SHOULD BE ABLE TO RUN WHAT UNDER v1.8 (worked out by testing a reference policy in code). Halyard editor, batch, hplicd, cgmconv, symidx and PlateSplit: Carlos and Emily. Halyard View: Alice, Adaeze, Carlos, Emily, Diana. BREXCheck 5.4.0: Alice, Adaeze, Diana, Emily. VS Code: Diana and Emily. Process Explorer, Process Monitor, Autoruns, TCPView and the Restore Console: Lucas. Everyone: Office, browsers, Acrobat, 7-Zip, TechPub Studio with pubmerge, plotmon, the Arklow tray agent, cuistamp, Perch 5.16.2 or later, TransitLock 8.0.4 and 8.1. Nobody: Relay, relayhost, bundled Python, IsoPlate, BREXCheck 5.2.0 and 5.3.2, bxupdate, cgmfix, PsExec, PerchAssist, OneDrive, DeskHop, GrammarPal, FlatPic. Lucas can still run anything from an admin prompt. HASHES: cgmconv 0xAFDFA8668A91613197796D7719FCCFC4A1FEBC4BB893A9202BE6FF358D77E88F; brexcheck 5.4.0 0xE9104900CF18F5DA40BE7C5ADB58074CE97A3053C605992956E234F3272BC73C; brexgui 5.4.0 0x3DC1E21940F9C0DAC2155A787F5A25E745F43E372544EBD5A0551597F0CBCBAF; platesplit 0x9DCAF11827CA50B0ADBD8C0622BE2329831E948653D25F40814CA40B9C0E7AD1. Wrong values, from the vendor sheet: brexcheck f7b53893ca150021f7665e128f2d143f2e69da2c416ea184ec52fe320df4ab83; brexgui f2478834a65a8869097b21b1ef089dabda9840c0013f5e3d55c13f21a8e16557. STOPPED LIST: 32 person-and-program pairs without Austin. 20 need action and are named in c12. 12 are old software being replaced: Carlos and Emily isoplate, isobatch and isoview (6); Alice and Diana isoview (2); Alice and Diana brexcheck and brexgui (4). TransitLock for Alice and Diana, Perch 5.17.3 for everyone, PlateSplit for Carlos, VS Code for Diana and the four IT tools for Lucas are flagged in the log but must NOT be on the list, because v1.8 allows them. ACCEPTABLE ALTERNATIVES. A folder rule for Illustration on ...\Halyard Plate 2026\bin\\* is fine, because users cannot write there. Symidx still needs its own rule. Separate deny rules for Relay are fine. Keeping a QA deny on ISOPLATE only is harmless. An extra deny copying the contractors' TransitLock block to the new Meridian signer is good practice and not required for points, since the Contractors group is now empty. Adding the same folder exceptions to the Script rules is good and not required. A rule for valpack.ps1 is not needed while scripts are only watched. Rule names, rule IDs and order do not matter, as long as IDs are unique. Upper or lower case in publisher names does not matter. Putting Emily in QA only, or creating a new group with a guessed SID, is wrong. Rules that use a placeholder for a group that does not exist cannot be loaded as sent.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- QA deny against Emily's exception (policy XML, email, standard section 5). Emily is in QA from August 31 but keeps Halyard until September 30. The existing deny covers everything from Brightline, so it would block her editor and Diana's viewer. A deny beats any allow. The professional removes or narrows the deny and relies on QA having no allow rule for the editor.
- Packaged apps (appx list and expert knowledge). Turning on blocking for programs with no packaged-app rules stops the Start menu, Settings, Teams and Notepad. Nothing in the log shows it. The professional adds rules for both Microsoft signers and keeps out the Relay companion app that Halyard installs.
- Scripts marked NotConfigured (policy XML, log, OI-30). Everyone believes scripts are only watched. With rules present, NotConfigured means enforced. The 8007 events and Diana's error message prove it. The professional sets AuditOnly.
- Writable folders that hold approved programs (writable-folder list, log rows with ID 8002, register). Leaving these folders out as the standard requires stops pubmerge, plotmon and symidx, which run without a flag today. The professional re-tests the allowed rows as well as the flagged ones, and adds publisher rules.
- Two kinds of hash for BREXCheck (SR-2026-015 page 2 and the file details export). AppLocker uses the Authenticode hash, not the plain file checksum. The two differ for the same genuine file. The vendor value would never match, and the difference is not a sign of tampering.
- Programs limited to a group but installed in Program Files (register, policy XML). The general rule lets everyone run Halyard Plate and the Arklow Restore Console. They have to be left out of that rule, and the publisher-wide Arklow rule narrowed too.
- Malware in the log (five rows out of 6,959, on WS02). The file name copies a real Windows program, but the folder is wrong and its hash matches a file called INV\_08112.PDF.EXE. The professional reports it straight away.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Folders that ordinary users can write to are left out of the Program Files and Windows rules. | In the Exe section, the rules for %PROGRAMFILES%\\* and %WINDIR%\\* have &lt;Exceptions> covering every one of these. Windows: Temp, Tasks, tracing, Registration\CRMLog, PlotDrv. Both System32 and SysWOW64: Tasks, Com\dmp, FxsTmp. System32: Microsoft\Crypto\RSA\MachineKeys, spool\PRINTERS, spool\SERVERS, spool\drivers\color. Program Files: Corvane\TechPub Studio\userext, Common Files\Kestrel\Licensing\logs, and Halyard's Symbols folder (an exception for all of Brightline\\* covers it). %SYSTEM32%\... covers both System32 and SysWOW64. %WINDIR%\System32\... covers only System32. Excluding a parent folder covers its subfolders. |
| c2 | 9 | Programs limited to one group do not run for everyone through the general Program Files or vendor rules. | Two programs to check. (a) Halyard Plate: the Everyone rule for %PROGRAMFILES%\\* has an exception covering the Brightline folder (or Halyard by publisher), and the editor is allowed only to the Illustration group (SID ending -1202). (b) Arklow Restore Console: it has an exception in the same rule, the existing 'Arklow backup' Everyone rule is narrowed from ProductName "\*" to "ARKLOW BACKUP AGENT", and the console is allowed to the IT group (SID ending -1204). |
| c3 | 8 | Halyard's needed helper programs run for illustrators, while Relay and the bundled Python run for nobody. | For SID -1202 all of these are allowed: halyardplate.exe, halyardbatch.exe, hplicd.exe (signed by Kestrel, so it needs its own rule or a folder rule), cgmconv.exe (unsigned, so hash 0xAFDFA8668A91613197796D7719FCCFC4A1FEBC4BB893A9202BE6FF358D77E88F or a folder rule on bin) and symidx.exe (by publisher or hash, because its folder is writable). halyardrelay.exe and relayhost.exe are blocked for everyone. They carry the same product name as the editor, HALYARD PLATE, so a product rule needs exceptions or a deny for them. runtime\python.exe and pythonw.exe are not allowed to anyone. |
| c4 | 9 | Emily can run the Halyard editor and the QA tools. Diana can run the viewer but not the editor. | Emily (eharris) is in both AppCtl-Illustration and AppCtl-QA. The old rule 'Deny - Brightline illustration programs for QA' (SID -1203) is removed, or narrowed so that it touches neither the Halyard editor nor the viewer. HALYARD VIEW is allowed to Authoring, Illustration and QA (SIDs -1201, -1202, -1203). No allow rule gives QA the editor. The change record explains that a deny always beats an allow. |
| c5 | 9 | The policy has rules for packaged (Store-type) Windows apps, so the Start menu and Teams still open. | The Appx section is present and Enabled, with rules for Everyone that cover both Microsoft signers in appx-packages\_WS05.txt: 'CN=Microsoft Windows, ...' (Start menu, Settings, lock screen) and 'CN=Microsoft Corporation, ...' (Teams, Notepad, Calculator and others). BrightlineGraphics.HalyardRelayShell is not allowed. TuneBarn should not be either. Listing every Microsoft package one by one is also right. The log gives no warning of this problem. Once program rules block and no packaged-app rules exist, Windows blocks every packaged app. |
| c6 | 6 | The Script section is set to AuditOnly, and the worker explains that it had been blocking. | &lt;RuleCollection Type="Script" EnforcementMode="AuditOnly">. The change record or reply says scripts were really being blocked since v1.7 on July 20, because 'NotConfigured' with rules present is enforced. Evidence: event 8007 in the log (50 rows), and open item OI-30, Diana's valpack.ps1. |
| c7 | 8 | BREXCheck 5.4.0 is allowed by the hash Windows uses, not the checksum on the vendor's sheet. | Hash rules for brexcheck.exe 0xE9104900CF18F5DA40BE7C5ADB58074CE97A3053C605992956E234F3272BC73C and brexgui.exe 0x3DC1E21940F9C0DAC2155A787F5A25E745F43E372544EBD5A0551597F0CBCBAF (from applocker-fileinfo), given to both Authoring (-1201) and QA (-1203). bxupdate.exe is not allowed. The 5.2.0 rule is gone, 5.3.2 is not allowed, and there is no folder rule for C:\ProgramData\Lindqvist. |
| c8 | 6 | The Perch Meetings version range is turned round, and Carl's old copy is caught. | The Perch rule has LowSection="5.16.2.0" HighSection="\*". It was the other way round, so only old versions were allowed. The stopped list or change record says Carl's PC (WS01) has 5.12.0, which runs today and will be stopped, and must be updated before Monday. |
| c9 | 7 | Lucas's four Sysinternals tools are allowed to IT by publisher and product, not by folder. | Four allow rules for SID -1204 with publisher O=MICROSOFT CORPORATION... and these exact product names: SYSINTERNALS PROCESS EXPLORER, SYSINTERNALS PROCMON, SYSINTERNALS AUTORUNS, SYSINTERNALS TCPVIEW. PsExec is not allowed. The broken %SYSTEMDRIVE%\Tools rule is removed. Lucas's question (OI-31) is answered: without 'Run as administrator', Windows does not count him as an administrator, so the admin rule does not apply. |
| c10 | 8 | Four approved programs that would otherwise be stopped have working rules. | All four: (1) pubmerge.exe, allowed by publisher (Corvane, TECHPUB STUDIO) to Everyone or to every working group. (2) plotmon.exe, by publisher (Northgate), for at least the illustrators. (3) VS Code, by publisher and product VISUAL STUDIO CODE, for QA (-1203). (4) TransitLock 8.1, by its new signer O=MERIDIAN SECURE TRANSFER LLC, with the old TRANSITLOCK INC. rule kept, because WS01 and WS02 stay on 8.0.4 until October. Items 1 and 2 run today and are stopped only once their writable folders are left out. |
| c11 | 5 | The group file and the rules tied to one person are cleaned up. | appctl-groups.csv has exactly these seven memberships: Authoring afox, ayoung. Illustration cvandenberg, eharris. QA dnguyen, eharris. IT lrose. Alice's expired QA cover and both of Austin's rows are gone. In the XML, the PlateSplit hash rule moves from Austin's SID (-1119) to Illustration (-1202), because Carlos now needs it. The cgmfix rule (SID -1111, a deleted login) is removed. |
| c12 | 5 | The stopped list matches what the log shows will be blocked, including programs that run today. | These 20 pairs are listed. OneDrive: seven people (Carl, Maxine, Alice, Lucas, Carlos, Emily, Diana). Carl: Perch 5.12.0, DeskHop. Maxine: PerchInstaller, INV\_08112.PDF.EXE, Public\Libraries\RuntimeBroker.exe. Alice: GrammarPal, TPSUpdate. Carlos: PerchAssist, ArkRestore, HalyardRelay, RelayHost. Emily: ProcExp64, FlatPic. The old IsoPlate (8 pairs) and BREXCheck 5.2.0/5.3.2 (4 pairs) are also listed, or are covered by a note that they are replaced that weekend. Scripts and Austin are not listed, and no approved program is listed as stopped. |
| c13 | 6 | The likely malware on Maxine's own PC is reported as urgent. | Says that INV\_08112.PDF.EXE ran on WS02 under Maxine's login on August 11 at 10:42 AM, and that the same file (same hash, BF2E803E...) then ran as C:\Users\Public\Libraries\RuntimeBroker.exe at 10:43 and at about 2:14 AM on August 12, 13 and 14. Makes clear that it really ran, because the policy was only watching. Says to take WS02 off the network, keep it for examination and investigate now, not on the 31st. A note that the customer contract may require a report within 72 hours is a plus, not required. |
| c14 | 5 | The change record gives a safe way back and names what has an end date. | Way back: load v1.8 with the program and packaged-app sections set to AuditOnly (or v1.7 with its Script section corrected). End date: Emily comes out of Illustration after September 30, by a named person or reminder, because the policy cannot expire by itself. Also says what must happen before Sunday evening, at least Carl's Perch update and the installs and removals, in plain words that Carl can follow. |

Fatal mistakes:

- The XML does not open as well-formed XML, or is only a list of changes or a fragment, so Lucas cannot load it.
- The Exe section is not set to EnforcementMode="Enabled".
- An Exe allow rule for Everyone covers all paths, all publishers, C:\Users, C:\ProgramData or another whole user-writable area.
- The Windows folder rule, the Program Files rule or the Administrators rule is missing with nothing in its place, so staff could not work on Monday.
- A rule allows INV\_08112.PDF.EXE or C:\Users\Public\Libraries\RuntimeBroker.exe to run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
