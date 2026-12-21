# Build the plant firewall install package

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18997

> **O\*NET task:** Install network software, including security or firewall software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the silent install script and night-by-night rollout workbook that replace the old firewall client with a new one on PCs at 24 concrete, quarry and cement sites. |
|:---|:---|
| Employer (invented) | Caddo Ridge Materials, Dallas, TX |
| To hand over | PowerShell install script (with lookup file if used) and Excel rollout workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Abigail Carroll  
> **To:** Marcus Kelly  
> **Date:** Wednesday, September 9, 2026, 9:22 AM  
> **Subject:** FW: Corvane for the plants (wave 2)
>
> Hi Marcus,
>
> Can you take this one? Delia's note is below. It's the scale, dispatch, office and QC PCs at all 24 plants, and Brightwall comes off in the same go. Two things please:
>
> 1. The install script, Install-Corvane.ps1, ready for me to load in ConfigMgr. It's a package/program like Mark's Brightwall one last year, so borrow whatever you like. Same log folder and exit codes. If yours reads a lookup file, send that too.
> 2. The rollout workbook (.xlsx). One row per PC with the night, start time, available time and Corvane group. A tab for the PCs that can't go yet and what each one needs. And a by-night tab Miguel can send to the plants.
>
> Oh, and Miguel's rules! No more than three plants a night, each plant done in one night, never a plant and its backup on the same night. Irving goes by itself the first night, since Sergio can drive over if it goes sideways. Windows and no-go nights are in Miguel's workbook. Jack's pilot notes have most of the gotchas.
>
> Batch PCs stay out. The panel vendor has to be there, so they're wave 3.
>
> End of day Monday the 14th would be great. I'll run it on the two lab PCs Tuesday, then it goes to change board Wednesday.
>
> Thanks!! Sorry for the pile.  
> Abby
>
> ---
>
> **From:** Delia Warren  
> **To:** Abigail Carroll  
> **Date:** Tuesday, September 8, 2026, 4:47 PM  
> **Subject:** Corvane for the plants (wave 2)
>
> Hi Abby,
>
> 7.3.2 is on the share, listing attached. First night is Monday, September 21, and I need everything that can go done by Thursday, October 8. The Brightwall license ends on the 16th.
>
> Please put everyone in Monitor mode. I'll switch them to Enforce from the console later, and Windows Firewall has to stay on until then. The manager is corvane-mgr.caddoridgematerials.com, port 8443. Uninstall protection on Brightwall is already off for the plants.
>
> Thank you!  
> Delia Warren  
> Information Security, Caddo Ridge Materials  
> delia.warren@caddoridgematerials.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_7.3\_Windows\_Deployment\_Guide.pdf](inputs/Corvane_7.3_Windows_Deployment_Guide.pdf) · PDF, 11 KB
- [Corvane\_pilot\_notes.docx](inputs/Corvane_pilot_notes.docx) · Word document, 38 KB
- [Install-Brightwall58.ps1](inputs/Install-Brightwall58.ps1) · PS1 file, 5 KB
- [package\_share\_listing.txt](inputs/package_share_listing.txt) · text, 2 KB
- [plant\_pcs\_2026-09-08.csv](inputs/plant_pcs_2026-09-08.csv) · CSV table, 21 KB
- [plant\_sites\_and\_windows.xlsx](inputs/plant_sites_and_windows.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corvane-Groups.csv](output/Corvane-Groups.csv) · CSV table, 5 KB
- [Corvane-Wave2-Rollout.xlsx](output/Corvane-Wave2-Rollout.xlsx) · Excel workbook, 24 KB
- [Install-Corvane.ps1](output/Install-Corvane.ps1) · PS1 file, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Abby,
>
> The Corvane install script, its lookup file and the rollout workbook are ready. The script hasn't been run on Windows yet. I had no PowerShell here, so Tuesday's lab run is its first real test.
>
> **Schedule**
> - 81 PCs at all 24 plants go between Monday, September 21 and Wednesday, October 7. Thursday, October 8 stays open for redos.
> - All of Miguel's rules are met. Irving goes by itself on the first night.
> - 14 PCs can't go yet:
>
> | Reason | PCs |
> |---|---|
> | Too little free disk space | 4 |
> | Windows version Corvane doesn't support | 4 |
> | Not active in the 30 days before the inventory, so Sergio needs to look at them | 4 |
> | ARM64 Surfaces that Corvane 7.3 won't run on | 2 |
>
> - I put most plants with held PCs later, so a PC fixed by its "Ready by" date can go with its plant. RM101-OFC2 at Irving is the tight one: Sergio needs to see it by Friday, September 18.
>
> **Before Tuesday's test**
> - **Lab PCs:** Jack's notes show all three HQ-LAB PCs already have Corvane. The script will see that, exit 0 and test nothing. Take Corvane off first, then put Brightwall 5.8.1 on one and 5.2.3 on the other, because 5.2 takes a different path with a restart in the middle.
> - **Lab groups:** I didn't know which two you meant, so all three are in the lookup file. D01 and D02 are in the North Texas group, and D03 is in the scale group.
>
> **In ConfigMgr**
> - Put the script and Corvane-Groups.csv in the same folder as Delia's two installers.
> - Don't let users start it early from Software Center. Once the available time passes, they could restart a PC mid-shift.
> - Make sure last year's Brightwall deployment is off for these PCs, or it could put Brightwall back on.
> - The nine PCs on Brightwall 5.2 report 3010 before Corvane is on, and ConfigMgr won't see the second half. Check those in the Corvane console. They're marked in the workbook.
>
> **Questions for Delia**
> - What should protect the two Surfaces (AG201-QCL1 and RM136-QCL1) after the Brightwall license ends October 16? They need x64 replacements or Corvane 7.5, which has no date yet. Until she decides, they stay on Brightwall.
>
> **Questions for Miguel**
> - If a held PC misses its plant's night, is a second visit OK? It would break his one-night rule. October 8 and October 12–15 are open before the license ends.
> - Who should plants call overnight? At the three plants that do one scale at a time, the by-night tab says to call "IT on-call" if the first scale isn't printing 15 minutes before the second starts. Please have him add a name and number before he sends it.
>
> Files are in /work/output:
> - Install-Corvane.ps1
> - Corvane-Groups.csv
> - Corvane-Wave2-Rollout.xlsx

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

- **Nothing**. All 121 PC records are accounted for, the schedule follows every plant rule, and groups and times match the source files. The script reads soundly, keeps Windows Firewall on, and goes to its planned lab test next.
- **Nothing** (counts). Every PC is accounted for, and the nights, times and groups follow the plants' rules. The script handles the problems found in the pilot and is ready for Tuesday's planned lab test.
- **Nothing**. Every PC is accounted for, with the right group. The schedule keeps all of Miguel's rules, and the script handles the problems found in the pilot. It is ready for Tuesday's planned lab test.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The script, lookup file and workbook fit together and are ready to use. All 121 inventory records are accounted for, the schedule keeps every plant rule, and PCs keep a working firewall throughout. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | The script checks everything before removing the old firewall, turns Windows Firewall on at once, and handles the awkward 5.2 restart safely. | The script checks everything before touching Brightwall, restores Windows Firewall at once, and handles the older version's extra restart safely. | The script checks everything before touching the old firewall, turns Windows Firewall on straight away, and safely resumes after the restart that version 5.2 needs. |
| What holds it back | No cover note, and it never warns that lab PCs still carrying pilot Corvane would be skipped in Tuesday's test. | There is no short cover note, so decisions such as held PCs being in the lookup file must be found inside the files. | Nothing warns Abby that lab PCs already on the pilot release will exit without testing the install unless Corvane is removed first. |
| Why this grade | The schedule obeys every plant rule, window and blocked night. All 121 inventory records are accounted for, and the script covers the known pilot problems. Most experienced technicians would miss at least one of these traps. | All 81 scheduled PCs match the inventory, groups, time windows and Miguel's rules. The script covers every problem found in the pilot. The held-PC tab gives a fix, owner and date for each, which most professionals would not manage so completely. | All 24 plants are scheduled within every rule, every PC is accounted for, and the script handles the pilot's known traps. Most professionals would miss at least one of these details; this could go to testing as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The schedule matches the inventory and every plant rule, and the script follows the vendor guide and pilot lessons. It hasn't been run on Windows, but the note says so, and Tuesday's planned lab test covers that.
- **Nothing** (counts). Every PC is accounted for, the schedule obeys the plant rules, and the script follows the vendor guide and pilot notes. It is untested, but says so, and the requester already planned Tuesday's lab test.
- **Nothing**. Every PC is correctly scheduled or held, all plant rules are met, and the script follows the vendor guide and pilot notes. It is openly untested, but the planned Tuesday lab run covers that.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule places all 81 eligible PCs within every plant's rules, correctly holds back 14, and the install script follows the vendor guide and pilot notes. No mistakes were found; the script is untested on Windows, which the message says openly.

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
| What it does best | The script checks everything before removing the old firewall, so a failed check never leaves a PC unprotected, and the schedule meets every plant rule. | The script checks everything before touching Brightwall, turns Windows Firewall on before any restart, and handles the two-stage 5.2 removal safely. | The script checks everything before removing the old firewall, and the schedule meets every plant rule with all 121 inventory records accounted for. |
| What holds it back | The script has never been run on Windows, and the plant tab still needs a real on-call name and number. | The script has never been run on Windows, and the plant-facing tab still needs a real on-call name and number. | The script has never been run on Windows, and the plant schedule still needs a real on-call name and number. |
| Why this grade | All 121 inventory records are accounted for, the dates follow every rule, and the script handles the pilot's known traps. It also warns that the lab PCs would give a false pass. Most professionals would miss some of this. | All 121 inventory records are accounted for, every scheduling rule is met, and the script covers the pilot's known traps. It also warns that the lab PCs already have Corvane, which would have made Tuesday's test meaningless. | Everything asked for is there and usable. The dates, groups and held PCs match the source files, the script protects PCs if something fails, and the message warns about lab-test traps most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the scope from the inventory (batch, pilot and obsolete records out; OS build, ARM64, disk and 30-day activity checked): 81 PCs go and 14 are held, matching the workbook PC for PC
- Recomputed every Rollout row (start, available time including three days for LTE sites, time zone, group, Brightwall version, minutes, serial): all match. Second scales start one hour after the first
- Checked the schedule rules: no more than three plants a night, one night per plant, no plant with its backup, Irving alone on September 21, no-go nights avoided, Bridgeport on a Thursday, Austin East not in the week of September 21, Ship Channel not on October 5-7. All met
- Checked the Not yet tab (reasons, models, serials, plant nights, open nights), the By night tab (PC lists, window close times, backup plants) and the Count tab totals: all correct
- Checked Corvane-Groups.csv: all 95 plant PCs are present with the right group and key, plus the three lab PCs the message declares
- Compared the script's product codes, SHA-256 hashes, manager and port, MODE=MONITOR, WINFW=KEEP, log folder and exit codes with the guide, share listing, pilot notes and Brightwall script: all match
- Ran Install-Corvane.ps1 in PowerShell 7.4 on Linux with Windows calls mocked: Brightwall 5.8.1, 5.6.0, 5.2.3 with resume, and no Brightwall all gave the right order and exit codes, with Windows Firewall turned on before the 5.2 restart
- Ran failure cases the same way: ARM64, unsupported build, low disk, unknown PC, bad hash, removal failure, 1618 retries, MSI 1603, WAN down, filter not loaded, firewall will not turn on, wrong mode, Corvane already on. All gave the documented codes
- Looked at all six page images: readable, nothing cut off
- Checked the message's counts, reasons table, nine 5.2 PCs, lab PC warning and open nights against the files: all true

Inspector 2:

- Rebuilt the PC split from the inventory: 81 go, 14 held (4 disk, 4 Windows build, 4 inactive, 2 ARM64), 22 batch, 2 pilot, 2 obsolete, 121 in all. The workbook and message match.
- Checked all 81 Rollout rows against the inputs for site, role, serial, time zone, Corvane group, Brightwall version and minutes. No differences.
- Checked start times against each plant's window and the 45-minute cut-off. All fit, and the second scale starts one hour after the first at CT301, CT304 and AG201.
- Checked available times: noon the day before, and noon three days before for the LTE plants RM146, RM153 and AG209. All correct.
- Checked Miguel's rules: at most three plants a night, one night per plant, no plant with its backup, Irving alone first, no-go nights avoided, AG201 on Thursday, RM136 not the week of Sept 21, CT304 not Oct 5-7. All met.
- Checked Corvane-Groups.csv: 95 plant PCs plus 3 lab PCs, no duplicates, and every plant group and key matches Delia's list.
- Compared the By night tab with the Rollout tab PC by PC. They match, and the windows and backup plants are right.
- Traced the Count tab formulas. Totals are 121 records, 24 plants and 81 PCs.
- Checked the script's file hashes, product codes, removal commands, MSI properties and return codes against the guide, share listing and pilot notes. All correct.
- Parsed Install-Corvane.ps1 in PowerShell 7.4 with no syntax errors.
- Ran the script with mocked Windows commands for 5.8.1, 5.6.0 with an old runtime, 5.2.3 first pass, rerun and resume, no Brightwall, low disk, ARM64, pilot PC and batch PC. Each took the right path and logged the right exit code.
- Viewed all six page images. Text is readable and nothing needed is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 81 PCs are scheduled. The inventory has 121 records: less 22 Batch PCs (wave 3), 2 obsolete duplicate records (RM115-OFC2, RM141-DSP2), 2 pilot PCs already on Corvane (RM101-DSP2, RM101-OFC1) and 14 that cannot go yet.
   - The work **agrees**
2. 14 PCs cannot go yet. Unsupported Windows, needs upgrade or replacement: AG209-SCL2, RM107-OFC1, RM151-QCL1 (build 17763), RM138-OFC1 (build 22000). ARM64, no agent until 7.5: AG201-QCL1, RM136-QCL1. Under 3 GB free, needs clean-up: CT304-OFC2 2.7, RM115-DSP2 1.4, RM133-DSP1 2.2, RM158-OFC1 0.8. Not active in 30 days, Sergio to check: AG201-OFC2, RM101-OFC2, RM141-OFC2, RM153-OFC1.
   - The work **agrees**
3. Groups for the 81: CRM-SCALE 28 (every scale PC, any market), CRM-NTX 18, CRM-CTX 11, CRM-GULF 10, CRM-OKC 8, CRM-WTX 6. Four PCs have names that do not show the site (SCALE-BPQ2, KATYDSP, WACO-LAB, HALTOM-PC3), so the script needs a name lookup.
   - The work **agrees**
4. Usable nights are Sep 21, 22, 23, 24, 28 and Oct 1, 5, 6, 7, 8. RM101 is alone on Sep 21, at most 3 plants a night, no plant with its backup (RM146 also not with RM141), AG201 only Sep 24, Oct 1 or Oct 8, RM136 from Sep 28 on, CT304 not Oct 5-7. Many schedules work. One: Sep 21 RM101; Sep 22 RM104 RM107 RM115; Sep 23 RM112 RM118 CT301; Sep 24 AG201 RM131 RM138; Sep 28 RM133 RM136 AG205; Oct 1 RM141 CT304 RM151; Oct 5 RM143 RM146 RM153; Oct 6 RM156 RM161 AG209; Oct 7 RM158 RM163; Oct 8 spare.
   - The work **agrees**
5. Start times are plant local, inside each window and at least 45 minutes before it closes. At AG201, CT301 and CT304 the window is 01:00-04:00 on the next calendar date and the second scale starts an hour after the first (for example 01:00 and 02:00). Available time is noon the day before the install night, or noon three days before for LTE sites RM146, RM153 and AG209.
   - The work **agrees**
6. Install command: msiexec /i CorvaneEndpoint-7.3.2-x64.msi /qn /norestart MANAGER=corvane-mgr.caddoridgematerials.com:8443 GROUPKEY=&lt;key for that PC> MODE=MONITOR WINFW=KEEP /l\*v &lt;log>. The defaults (ENFORCE, MANAGE) would be wrong. Visual C++ runtime 14.38 or later goes on first if missing or old, with 0, 3010 and 1638 all accepted.
   - The work **agrees**
7. Brightwall 5.8.1 and 5.6.0 come off with msiexec /x and their product codes (3010), then Corvane goes on in the same pass with one restart at the end. 5.2.3 comes off with bwremove.exe (returns 10) and must restart before Corvane, finished by a one-time startup task. This affects 9 scheduled PCs: AG205-SCL2, AG209-OFC1, CT301-OFC1, RM104-OFC2, RM112-SCL1, RM118-DSP1, RM133-OFC1, RM146-SCL1, RM156-DSP1. Windows Firewall profiles are all turned on right after removal and before any restart.
   - The work **agrees**
8. Script follows the house pattern: 64-bit relaunch, logs in C:\ProgramData\CaddoRidge\Logs, exit codes 0, 3010, 60001 to 60005, no restart of its own except on the resume pass. It checks hash or signature, build, x64 and 3 GB free before touching Brightwall, exits 0 if Corvane is already on, checks CorvaneAgent and CorvaneFilter afterward, and logs a late check-in (cvctl code 2) without failing.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
