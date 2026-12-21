# Update the workstation application allowlist policy

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5317

> **O\*NET task:** Modify computer security files to incorporate new software, correct errors, or change individual access status.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a small research firm's AppLocker policy to add new software, fix wrongly blocked programs and change individual staff exceptions, then update the rule register. |
|:---|:---|
| Employer (invented) | Islais Biometrics, Inc. (biostatistics contract research), San Francisco, CA |
| To hand over | AppLocker policy XML file (v15) and updated Excel rule register |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WO-2026-0418: AppLocker policy v15**
>
> | | |
> |---|---|
> | **Raised** | Thu 15 Oct 2026, Evelyn Wheeler, IT & Security Manager |
> | **Assigned to** | Information Security Analyst |
> | **Due** | Mon 19 Oct, noon |
> | **Goes live** | Tue 20 Oct, evening window. Randy Kealoha imports it. |
>
> v14 of the workstation policy needs a round of changes. Follow SEC-STD-07.
>
> **Software**
> - PASS and JAGS are approved and have no rules yet.
> - R and RStudio move to the new releases. The old ones come off every laptop on the 20th.
> - WinSCP: Randy's temporary path rule goes. Write the proper rules.
> - FileZilla is retired. Take it out.
>
> **Fixes**
> - Randy rebuilt the APP-DataMgmt group on 8 Oct, so it has a new SID. Data Management has been blocked ever since.
> - Go through the block events for 1 to 14 Oct. Where approved software is being blocked for someone who should have it, fix the rule. Everything else stays blocked.
>
> **People**
> - Mason Sanders' contract ended 30 Sept. Remove his access.
> - Jin Martinez moved to Data Management on 5 Oct. His PyCharm exception goes.
> - Kelly Lynch, Maria Carter and Sean Nelson: see Frances Matthews' email.
>
> Group memberships in AD are already right. This ticket is the policy only.
>
> **Send back**
> 1. `SEC-AppLocker-Workstations_v15.xml`: the complete policy, ready to import over v14.
> 2. `AppLocker_Register.xlsx`: brought up to date for v15 (Rules, Exceptions, Block review, Change log).
>
> **Attached**
> - SEC-AppLocker-Workstations_v14.xml (current policy)
> - AppLocker_Register.xlsx
> - SEC-STD-07_Application_Allowlisting.pdf
> - AppLocker_Blocks_2026-10-01_to_2026-10-14.csv
> - New_Software_FileInfo.csv (Randy's Get-AppLockerFileInformation export for the new releases)
> - AD_Extract_2026-10-14.csv
> - RE_AppLocker_exceptions_for_October.eml
>
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AD\_Extract\_2026-10-14.csv](inputs/AD_Extract_2026-10-14.csv) · CSV table, 2 KB
- [AppLocker\_Blocks\_2026-10-01\_to\_2026-10-14.csv](inputs/AppLocker_Blocks_2026-10-01_to_2026-10-14.csv) · CSV table, 25 KB
- [AppLocker\_Register.xlsx](inputs/AppLocker_Register.xlsx) · Excel workbook, 22 KB
- [New\_Software\_FileInfo.csv](inputs/New_Software_FileInfo.csv) · CSV table, 4 KB
- [RE\_AppLocker\_exceptions\_for\_October.eml](inputs/RE_AppLocker_exceptions_for_October.eml) · email, 2 KB
- [SEC-AppLocker-Workstations\_v14.xml](inputs/SEC-AppLocker-Workstations_v14.xml) · XML, 32 KB
- [SEC-STD-07\_Application\_Allowlisting.pdf](inputs/SEC-STD-07_Application_Allowlisting.pdf) · PDF, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AppLocker\_Register.xlsx](output/AppLocker_Register.xlsx) · Excel workbook, 25 KB
- [SEC-AppLocker-Workstations\_v15.xml](output/SEC-AppLocker-Workstations_v15.xml) · XML, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Evelyn,
>
> Policy v15 and the updated register are ready. v15 has 57 rules: 8 added, 12 changed, 7 removed. The baseline rules and enforcement settings are unchanged.
>
> I ran all 88 block events from 1 to 14 October against v15 in a script. 70 would now be allowed and 18 stay blocked, matching the Block review sheet. I couldn't test on Windows, so Randy should try the file on one laptop before the full import. He should replace the existing rules, not merge.
>
> **What the block review found**
> - **Acrobat:** this wasn't on your ticket, but it caused 20 of the events, across six people. The rule stopped at version 25.1.20999, and Acrobat is now at 26.1. I removed the upper limit.
> - **Data Management:** four rules now have the new group SID: SAS Universal Viewer, Pinnacle 21, the Edit Check Runner and its script jobs.
> - **RStudio:** the new release is signed by Posit, not RStudio, so the publisher changed as well as the version.
> - **Still blocked:** Jin's SAS, Michael's Tableau and FileZilla, Frances' Webex, and the unapproved downloads.
>
> **Before Tuesday evening**
> 1. **Randy loses WinSCP on his standard account.** It's approved only for Data Management and Statistical Programming. If IT needs it, QA has to add APP-IT to the scope.
> 2. **WinSCP older than 6.5.4 will stop working.** The temporary rule had no minimum version, so Randy should check what is installed.
> 3. **The old R and RStudio stop as soon as v15 applies.** The new releases need to be on each laptop by then.
>
> **For you to decide or complete**
> - **Kelly's Python:** Frances approved "interpreter only". The rule allows only Python's own signed programs, but AppLocker can't stop her adding packages or running scripts through the interpreter. If Frances meant to rule that out, it needs another control.
> - **Maria's G\*Power:** I read the 90-day limit as applying to each renewal. This one is 76 days, but the exception will have run more than five months in total.
> - **Expiry dates:** rules don't expire on their own, and neither date is a Tuesday. The last change windows before they expire are 29 December for Maria and 12 January for Kelly.
> - **Register:** "Prepared by" for v15 is blank for you to fill in. I dated the four closed exceptions 20 October, when their rules come out. I didn't change QA's approved software list.
>
> Files are in output/:
> - SEC-AppLocker-Workstations_v15.xml
> - AppLocker_Register.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The policy file makes every requested change correctly and can be imported as it stands. The register matches it. The only gap is a blank "Prepared by" name in the change log, which affects nothing anyone does.
- **Nothing** (counts). The policy file makes every requested change correctly and can be imported as it is. The register matches it, and the blocked-program counts agree with the logs. The blank "Prepared by" cell affects nothing anyone will do.
- **Nothing**. Every requested change is in the policy file, correct and ready to import, and the register matches it rule for rule. The only gap is a blank "Prepared by" name in the change log, which affects nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The register's change log leaves "Prepared by" blank for the new version 15 and does not flag it. Every earlier version names who prepared it, so this line should too. *(missing)*

The verdict: The policy file is complete and correct: every requested rule is added, fixed or removed, and all 88 block events are decided properly. The register matches it, apart from one blank: who prepared version 15.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The policy file makes every requested change correctly, including easily missed ones such as the JAGS script rule, pandoc hash and Acrobat version cap. | Every requested rule change is correct in the policy file, including easily missed ones like the Acrobat version cap and RStudio's new publisher name. | Every requested rule change is right in an import-ready policy, including the hidden Acrobat version cap, RStudio's new publisher name and the JAGS script rule. |
| What holds it back | The change log leaves "Prepared by" blank for version 15 and does not point it out. | The change log leaves "Prepared by" blank for version 15 and nobody is told to fill it in. | The change log leaves "Prepared by" blank for version 15, without pointing it out to the manager. |
| Why this grade | The policy can be imported as it stands. It unblocks the right people, removes the right access and follows the company standard, and the register matches it rule for rule. Only one name is missing. | The policy can be imported as it stands: approved software runs, expired and departed users' access is gone, and the register matches it rule for rule. Most professionals would slip somewhere; here only one name is missing. | The policy can be imported as it stands: approved software unblocked, everything else still blocked, departed and moved staff removed. The register matches it in rules and counts. Most professionals would slip somewhere; this leaves one blank cell. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every requested change is in the policy file, the register matches it rule for rule, and all 88 block events are accounted for. The one blank, the preparer's name, is flagged and takes seconds to fill.
- **Nothing** (counts). Every requested change is in the policy file, nothing else was altered, and the register matches it rule for rule. The covering note flags the few real cautions, so it can go to Randy for Tuesday.
- **Nothing**. Every requested change is in the policy, and the rules match the software list, staff accounts and block log. The register agrees with it. The only blank, who prepared it, is openly flagged and stops nothing.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new policy makes every requested change correctly, restores blocked approved software and leaves everything else blocked. The register matches it line for line, and the message flags the practical risks before go-live. Nothing was found wrong.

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
| What it does best | Every rule change is right, including easily missed ones: the JAGS script rule, RStudio's new publisher, bundled pandoc and the Acrobat version cap. | Every requested rule change is correct, including easily missed ones: the Acrobat version cap, RStudio's new publisher, the pandoc hash and the JAGS script. | Every requested rule change is correct, follows the company standard, and matches the register and all 88 block events exactly. |
| What holds it back | The change log's "Prepared by" is left blank, and the file was not tested on a Windows machine, though the message says both. | The "Prepared by" cell is left blank, and the file was not test-imported on Windows, though the message says both openly. | The change log's "Prepared by" is left blank, and the file was not tested on a Windows machine, though both are disclosed. |
| Why this grade | The policy can be imported as it stands, the register matches it rule for rule, and the 88 block events are correctly sorted. The message also warns of real go-live risks that most analysts would miss. | The policy is complete and ready for a trial import. The register matches it, and all 88 block events are correctly accounted for. The message warns of practical problems before go-live that many professionals would miss. | The policy looks ready to import, catches the easily missed traps (new RStudio signer, Acrobat version cap, script rule for JAGS), keeps the register consistent, and warns the manager about practical effects before go-live. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed v14 and v15 and compared them by GUID: 57 rules, 8 added, 12 changed, 7 removed, all GUIDs unique. Matches the message and Change log.
- Baseline rules and enforcement modes are unchanged from v14; the XML is well formed.
- Replayed all 88 block events against v15 using AD group memberships: 70 allowed, 18 blocked. Matches the message.
- Block review: every October file, user list, event count and decision matches the CSV and my replay.
- Scope: each approved product has exactly one rule set per group in its Scope column. FileZilla has none, and the old DataMgmt SID (-1623) is gone.
- Minimum versions: every publisher software rule matches the approved list, has no upper limit, and states the version in its description.
- Hashes: R 4.5.3 (10 files), pandoc, JAGS-terminal and jags.bat match Randy's export in hash, name and length. jags.bat is in the Script collection.
- Publisher strings for PASS, RStudio (Posit), WinSCP and Python match the file information export.
- Exceptions: 08, 09, 10 and 12 removed; 11 keeps its number and GUID with the new date; 13 is scoped to Kelly Lynch's SID at the approved version and runs 87 days.
- Rules sheet: all 57 active lines match the XML on GUID, name, SID and collection; removed rules are kept and marked v15.
- Message dates: 76-day renewal, over five months in total, and 29 December and 12 January as last Tuesdays before expiry are all correct.
- Register page images and formatting: new rows follow the existing style, filters are extended, and I saw no overlapping or lost content.

Inspector 2:

- Parsed v15 XML: well formed, 57 rules, 57 unique GUIDs. Baseline rules and enforcement modes match v14.
- Compared v14 with v15: 8 added, 12 changed, 7 removed, as the message and change log say. Changed rules keep their GUIDs; new rules have new ones.
- Checked every new hash, file name and length against New\_Software\_FileInfo.csv: all match. Every unsigned file is covered, including pandoc and jags.bat in the Script collection.
- Checked publishers, products and minimum versions for PASS, RStudio, WinSCP and Python against the export, the approved list and QA's email: all match.
- Checked SIDs against the AD extract: all four APP-DataMgmt rules use -1788. Nothing is left for the old group SID or Mason Sanders.
- Replayed all 88 block events against v15 in my own script: 70 allowed, 18 blocked. Files, users, counts and decisions match the Block review sheet.
- Compared the Rules sheet with the XML: the 57 active lines match on collection, name, SID and GUID. Removed rules are marked Removed, v15.
- Checked the Exceptions sheet against the email and ticket: EXC-08, -09, -10 and -12 closed, -11 renewed to 31 Dec, -13 added to 15 Jan. All correct.
- Checked the message's date claims: the renewal is 76 days, Kelly's exception is 87 days, and 29 Dec and 12 Jan are Tuesdays. All correct.
- Looked at the Rules, Exceptions, Block review and Change log page images: nothing overlaps or is cut off, and new rows follow the existing format.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. v15 holds 57 rules: 56 in v14, plus 8 added, minus 7 removed. By collection: Appx 2, Exe 44, Msi 2, Script 9. 12 existing rules are changed in place and keep their GUIDs. Enforcement modes and BL- rules are unchanged.
   - The work **agrees**
2. Five v14 rules carry the dead APP-DataMgmt SID ending -1623. Four are repointed to -1788: SAS Universal Viewer, Pinnacle 21 Community, IB Edit Check Runner (Exe) and the DMTOOLS path rule (Script). The fifth, FileZilla, is removed as Retired.
   - The work **agrees**
3. Acrobat 26.1.20214.0 is blocked because the rule's HighSection is capped at 25.1.20999.65535. Set HighSection to \* and keep LowSection 25.1.20577.0.
   - The work **agrees**
4. RStudio is blocked because the signer is now O=POSIT SOFTWARE, PBC, not O=RSTUDIO, PBC. Both group rules get the new publisher and minimum 2026.9.0.387. Both pandoc hash rules move from 2.18 to the 3.8.1 hash, and both R hash rules move to the ten R 4.5.3 hashes.
   - The work **agrees**
5. Added (8): PASS 2026 publisher rule for APP-Biostat (min 26.0.1.0); JAGS 4.3.2 hash rules for APP-Biostat and APP-StatProg in both Exe (jags-terminal.exe) and Script (jags.bat); WinSCP publisher rules for APP-DataMgmt (SID -1788) and APP-StatProg (min 6.5.4.16220); EXC-2026-13 Python publisher rule for Kelly Lynch (SID -1781, min 3.13.9150.1013, expires 2027-01-15).
   - The work **agrees**
6. Removed (7): FileZilla x2, WinSCP path rule, Mason Sanders x2 (EXC-2026-09 in Exe and EXC-2026-10 in Script), Jin Martinez PyCharm (EXC-2026-12), Sean Nelson Snagit (EXC-2026-08). Maria Carter's G\*Power rule (EXC-2026-11) stays with the same GUID and new end date 2026-12-31.
   - The work **agrees**
7. Block review: 88 events across 21 files. 12 files (70 events) are allowed by v15: Acrobat 20, Pinnacle 21 10, SASUV 8, IBEditCheck 6, RStudio 5, Rgui 4, Rscript 4, run\_editchecks.ps1 4, PASS 3, lab\_range\_load.ps1 2, jags.bat 2, Python 2.
   - The work **agrees**
8. 9 files (18 events) stay blocked: Spotify 4, TeamViewer QS 2, Grammarly 1, draw.io MSI 2, Webex 2, convert-xpt.ps1 1 (not approved); FileZilla 2 (retired); Tableau 2 for Michael Moreno (Biostatistics only); SAS 2 for Jin Martinez (no longer in a SAS group).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
