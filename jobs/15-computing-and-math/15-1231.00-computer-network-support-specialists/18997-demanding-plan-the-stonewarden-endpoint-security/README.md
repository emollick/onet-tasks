# Plan the Stonewarden endpoint security installation

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18997

> **O\*NET task:** Install network software, including security or firewall software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan and package the replacement of expiring antivirus with new endpoint security and firewall software on every computer at a cattle feeder's office and five yards. |
|:---|:---|
| Employer (invented) | Frio Draw Cattle Feeders LP, Amarillo, TX |
| To hand over | Excel rollout plan, firewall rule CSV for import, PowerShell install script, and one-page Word note |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **22 minutes**, so 98.7% of a person's time is saved (three judges: 21 minutes, 22 minutes, 37 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#it-team** · Friday, January 9, 2026
>
> **Tamika Powell** 8:52 AM  
> Good morning! First, thank you for jumping on the printer mess yesterday. You saved Cheryl's whole week. 💛
>
> **Tamika Powell** 8:54 AM  
> Now the big one. Kestrel ends on January 31 and Stonewarden is paid for, so it's time to get it installed everywhere. I'd love for you to own the install from here. You'll run it from the console in Amarillo, and Leilani and Dakota will do anything that needs hands at a yard. We start Thursday the 15th.
>
> **Jordan Carpenter** 8:58 AM  
> Everything I have is in the folder: RMM inventory, pilot results, firewall exports, server list, the Stonewarden guide and order. Matthew's and Cheryl's calendar is in there too.
>
> **Tamika Powell** 9:03 AM  
> Here's what I need from you by end of day Tuesday so I can look it over Wednesday:
>
> 1. **Rollout plan (.xlsx).** Every machine in Jordan's inventory, one row each: which package and features it gets, or why it gets nothing, what has to happen on it first, the date and time, and who does it. Please also put the server nights and mill days on their own sheet, step by step with clock times, so we can work straight from it.
> 2. **Firewall rules (.csv)** in Stonewarden's import layout, for the servers and anything else that has to accept connections. I'll load the file Wednesday, before any agents go on.
> 3. **Install script (.ps1).** One PowerShell script that RMM can run on any machine in the plan, from taking Kestrel off to checking that Stonewarden is healthy.
> 4. **A one-page note (.docx)** to Rebecca Montgomery and Melissa Peters, from me. When their people will notice something, anything that won't be done by the 31st, and what you recommend we do about it. They're not computer people.
>
> **Tamika Powell** 9:05 AM  
> One favor: no more than 25 desktops in a night. I'm the one answering phones at 7 the next morning 😅
>
> **Dakota Ruiz** 9:11 AM  
> Happy to drive wherever. Just remember I'm out the 23rd through the 26th for my sister's wedding!
>
> **Leilani Larson** 9:12 AM  
> Congratulations to her!! I'm around all month. Send me where you need me.
>
> **Tamika Powell** 9:15 AM  
> You two are the best. If you have to make a call on something, make it and tell me why. Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kestrel\_end\_of\_term\_fwd.eml](inputs/Kestrel_end_of_term_fwd.eml) · email, 2 KB
- [Plains\_Batch\_Controls\_letter\_2025-12-18.pdf](inputs/Plains_Batch_Controls_letter_2025-12-18.pdf) · PDF, 3 KB
- [Stonewarden\_Install\_Guide\_8.2.pdf](inputs/Stonewarden_Install_Guide_8.2.pdf) · PDF, 13 KB
- [listeners\_2026-01-08\_1040.csv](inputs/listeners_2026-01-08_1040.csv) · CSV table, 27 KB
- [pilot\_job\_results.csv](inputs/pilot_job_results.csv) · CSV table, 2 KB
- [pilot\_notes\_jordan.txt](inputs/pilot_notes_jordan.txt) · text, 2 KB
- [rmm\_inventory\_2026-01-09.csv](inputs/rmm_inventory_2026-01-09.csv) · CSV table, 31 KB
- [servers\_and\_sites.xlsx](inputs/servers_and_sites.xlsx) · Excel workbook, 7 KB
- [stonewarden\_order\_and\_packages.json](inputs/stonewarden_order_and_packages.json) · JSON data, 2 KB
- [stonewarden\_rule\_import\_layout.csv](inputs/stonewarden_rule_import_layout.csv) · CSV table, 1 KB
- [windows\_firewall\_custom\_rules.csv](inputs/windows_firewall_custom_rules.csv) · CSV table, 5 KB
- [yard\_and\_office\_calendar\_2026.xlsx](inputs/yard_and_office_calendar_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Install-Stonewarden.ps1](output/Install-Stonewarden.ps1) · PS1 file, 57 KB
- [Note\_to\_Rebecca\_and\_Melissa.docx](output/Note_to_Rebecca_and_Melissa.docx) · Word document, 38 KB
- [stonewarden\_firewall\_rules.csv](output/stonewarden_firewall_rules.csv) · CSV table, 10 KB
- [Stonewarden\_Rollout\_Plan.xlsx](output/Stonewarden_Rollout_Plan.xlsx) · Excel workbook, 48 KB

Note\_to\_Rebecca\_and\_Melissa.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Rebecca_and_Melissa.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tamika, all four files are ready for your Wednesday review. By January 31, 161 of the 163 machines that need Stonewarden will have it. The other two are the Dumas batching stations, set for Sunday, February 15.
>
> **The install script has never been run.** I had no Windows machine here. Its first runs are Thursday morning, on Jordan's test server and then an IT bench PC. Nothing else starts until both work.
>
> **Before you load the firewall file Wednesday,** create these five groups in the Stonewarden console, spelled exactly like this: Workstations, YardRelays, Servers, ScaleHouses, MillStations. A machine whose group is missing gets cut off from new incoming connections.
>
> **Calls I made**
> - **Kestrel extension:** order 25 for \$105, the minimum. The two Dumas stations and Hereford's Windows 7 grain tester need it. The tester can't run Stonewarden at all. The spares cover anything that slips. Nadia needs the order by lunchtime on the 23rd, before we'll know how Friona's week went.
> - **Servers:** both Hyper-V hosts, SQL01, APP01 and ACC01 go Saturday, January 17. It's the only Saturday before Melissa's freeze. If that night fails, the next chance is February 7.
> - **Mills:** Friona goes first, on January 18. Leilani does Vega and then Hereford on the 25th, with 10 minutes to spare at Hereford. If she leaves Vega after 2:30, Hereford moves to February 1. Dakota does Dalhart on the 28th.
> - **Your 25 limit:** the biggest day is 24, on the holiday, so Tuesday the 20th will be your busiest phone morning. Laptops are done in the daytime and aren't counted.
> - **Jordan's slow test server:** Windows Defender and Stonewarden are both scanning it. The script takes Defender off the servers.
> - **Old firewall rules:** I left out four that nothing uses, including an open remote-access rule on the payroll server.
>
> **Questions**
> 1. Jordan: which computer at each yard runs the RMM site probe? If it's one of our PCs, it needs a firewall rule before Thursday night.
> 2. Jordan: does anyone open shared folders on a server other than FS01, or remote into servers from outside the IT network or VPN? The new rules would block both.
> 3. Jordan: can computer accounts read the install share on FS01? The script needs that Thursday.
> 4. Rebecca: is it all right to do the mill office PCs at Friona, Hereford and Dumas on January 15 and 16? I took "one mill first" to mean only batching stations and scale houses. Those PCs hand out the install files to their yards.
>
> The note to Rebecca and Melissa is dated January 14 and assumes you agree with the \$105.
>
> Files are in output/:
> - Stonewarden_Rollout_Plan.xlsx
> - stonewarden_firewall_rules.csv
> - Install-Stonewarden.ps1
> - Note_to_Rebecca_and_Melissa.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The schedule, firewall rules and script are thorough and fit the mills' and Accounting's limits. A few short corrections are needed so staff get warned, yard computers can fetch the software, and the first evenings run as written.
  - Correct the managers' note so Amarillo staff done on January 16 and 20, including Dispatch and the fuel desk, and three Vega and Dalhart office PCs are warned. (10 minutes)
  - Add a step telling Tamika to assign both install packages to the five yard relay computers in the Stonewarden console, so yard machines have something to download. (5 minutes)
  - Add an earlier file copy for the Dalhart relay computer on January 16, or say the job must be run twice, and adjust its finish time. (4 minutes)
  - Move the deadline for Matthew's answer on mill office computers to before Thursday evening, January 15, and the matching deadline for Rebecca's objection. (2 minutes)
- **22 minutes** (counts). The schedule, firewall rules and script are thorough and respect the mill, accounting and staffing limits. A few short corrections are needed so staff get warned and the yard computers have files to install.
  - Add the missing dates to the managers' note: Amarillo desktops on January 16 and 20, including Dispatch and the fuel desk, plus the Vega and Dalhart office computers. (10 minutes)
  - Add a step telling someone to assign both install packages to the five yard relay computers in the Stonewarden console, before anything downloads from them. (5 minutes)
  - Change the Dalhart relay steps for January 16 to copy the file earlier or run the job twice, and adjust the finish time. (5 minutes)
  - Move Matthew's deadline for confirming the mill office computers are free to Thursday, January 15, before Friona's is done that evening. (2 minutes)
- **37 minutes**. The schedule, firewall file and script are thorough and respect the mill, payroll and staffing limits. But one missing console step could leave yards with nothing to install, and some staff would get no warning.
  - Add a step before Thursday night telling Tamika to assign both install packages to the five yard relay PCs in the Stonewarden console, with a check that each yard's relay serves them. (10 minutes)
  - Correct the managers' note so staff at the Amarillo desks done January 16 and 20, and the Vega and Dalhart office PCs on unlisted dates, are warned; keep it to one page. (15 minutes)
  - Schedule the Dalhart relay PC's file copy ahead of its January 16 install, or tell the operator to run the job a second time, and adjust the times shown. (8 minutes)
  - Move Matthew's deadline on mill office PCs, and the matching deadline for Rebecca's objection, to before Friona's install on Thursday evening, January 15. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The managers' note gives January 19 as the Amarillo office date. The plan also does 16 Amarillo desktops, including Dispatch and the fuel desk, on January 16 and 20, and three Vega and Dalhart office PCs on unlisted dates. Those people get no warning. *(missing)*
2. The Dalhart relay PC's install on January 16 will stop after copying. The slow link uses about 38 of the script's 55 minutes, and it quits with under 30 left. The plan should copy the file earlier or say to run the job twice. *(does not work)*
3. The plan never says to assign the two install packages to the five yard relay PCs in the Stonewarden console. The vendor guide says relays only download assigned packages, so yard PCs and mill stations could find nothing to install. *(missing)*

Slips that would do no harm:

1. Matthew is asked to confirm by Friday, January 16 that mill office PCs are free after 6 PM. Friona's is installed Thursday evening, January 15, so his answer is needed a day earlier. *(reasoning or advice)*

The verdict: A thorough, accurate plan: every machine, mill window, server night and firewall rule checks out. But the managers' note leaves out some install dates, the Dalhart relay job will stop partway, and a needed console step for the yard relays is missing.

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
| What it does best | It fits every machine, mill window, server night and freeze date into one workable minute-by-minute schedule, with go/no-go checks and back-out steps. | Clock-timed server and mill steps carry stop points, back-out instructions and tests, and fit every freeze, mill window and staff absence. | It turns scattered constraints into a clock-timed plan with tests, stop points and back-out steps that staff can work straight from. |
| What holds it back | It never says to assign the install packages to the yard relays, and the managers' note leaves out some Amarillo desks' dates, including Dispatch. | The managers' note leaves out Amarillo desktops done January 16 and 20, and the plan never says to assign packages to the yard relays. | It never says to assign the install packages to the yard relays, and the managers' note omits some Amarillo and yard office dates. |
| Why this grade | All four files are usable and catch traps most technicians would miss, such as Vega's swapped standby station and the slow test server's cause. The mistakes are real, but its own checks would expose most of them, and fixes are quick. | All four files are usable and catch traps most technicians would miss, such as frozen dates, swapped stations and unsupported versions. The relay and note gaps are real, but built-in checks or a quick edit would fix them. | All four files are usable and catch traps most technicians would miss, such as the server slowdown, shifting database ports and Vega's swapped stations. The gaps are real, but the plan's own checks would expose most before harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the in-scope list from the inventory: 163 machines need Stonewarden, 7 piloted, 8 get nothing. The plan's counts, packages, groups and both duplicate serials agree.
- Compared the script's 171-row table with the plan and inventory (package, features, group, relay, sleep, VPN, freeze): no differences.
- Checked hashes, product codes, sizes, .NET release numbers, OS build lists and exit codes in the script against the order file and guide: they match.
- Parsed the script in PowerShell 7.4: 0 syntax errors. It could not be run end to end because there is no Windows or Stonewarden here.
- Ran the script's own copy function at its throttled Dalhart rate (6 Mbps x 80%): 38.5 min for the relay package, leaving 16.5 of 55 min. The script needs 30 left to continue.
- Same test at 10 Mbps (Friona, Vega): 23 min copy, 32 min left, so it just passes.
- Firewall CSV: 67 rows, unique names, correct header. The 45 exported rules were traced: 41 carried, 4 unused ones dropped, and the listeners support that.
- Recalculated mill timelines, drive times, the Hyper-V night, server windows, the Accounting freeze, Dakota's absence and the 25-desktop limit: all hold.
- Compared the note's date table with the machine list: several groups of people are missing or given the wrong day.
- Searched the plan, message and script for a step that assigns packages to the relays: none found.

Inspector 2:

- Joined all 171 inventory records to the plan and to the script's table: one row each, and package, features, policy group, relay, sleep setting, Latchkey flag and freeze flag all agree
- Checked OS build, architecture, RAM, free disk, .NET and Latchkey version against the 8.2 guide: package choices and prerequisites are right, including ARM, LTSC, 21H2 and Windows 7
- Recounted the totals: 7 pilot, 154 by Jan 31, 2 on Feb 15, 8 get nothing, 163 of 170 seats. Desktop maximum is 24 in a day. All correct
- Checked server windows, the Hyper-V guest layout, restart times, the freeze, the backup window and mill timings with drive times: they fit, with 10 minutes spare at Hereford as stated
- Checked the firewall CSV (67 unique rows, correct layout) against the export and the listener list: SQL paths, ports and sources match, and the 4 dropped rules have no listener
- Parsed the PowerShell script in pwsh 7.4: 0 syntax errors. Hashes, product codes and Kestrel removal codes match the inputs
- Ran the script's own link-speed function for each relay: Dalhart's copy takes 38.2 minutes, leaving 16.8 job minutes against the 30 the script requires
- Compared the note's date table with the All machines sheet: some evening work is missing from the note

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. The inventory has 171 rows. Seven are retired or duplicate (last seen June to September 2025): FD-AMA-L035, L036, D047, FD-FRI-O05, FD-VEG-L04, FD-AMA-D028-OLD (same serial number as D028) and DESKTOP-7QK2LM1 (same serial as FD-DMS-O02). Seven are pilots already installed: D007, D019, D031, L011, L023, TESTVM, BENCH. One is Windows 7 (FD-HER-PROBE). That leaves 156 to install: 13 servers, 86 desktops (5 of them scale-house PCs), 47 laptops, 10 batching stations. 154 can be done by Jan 31 and the 2 Dumas stations follow in February. Seats used at the end: 163 of 170.
   - The work **agrees**
2. PACKAGES. 8.2.1 x64: 143 (12 servers, 86 desktops, 45 laptops). arm64: FD-AMA-L008 and L029. 7.9.6: DOC01 with Core,Prevent,Firewall, and the 10 yard batching stations with Core,Prevent only. .NET 4.8 is needed first on HV01, HV02, DC01, SQL01 and ACC01, in the same restart as the Kestrel removal. HER-P01 and VEG-P01 show build 19044 but are LTSC 2021, which is supported. Kestrel 13.8.1 needs its own removal code on D005, D022, D041 and FRI-O01.
   - The work **agrees**
3. LAPTOPS NEEDING LATCHKEY 5.4.3 FIRST (21): AMA-L001, L002, L006, L007, L014, L016, L018, L020, L021, L022, L024, L027, L028, L032, L033; DHT-L02; DMS-L01, L03; HER-L03; VEG-L01, L02. Only 5.2.1 was seen to fail, but 5.4.3 is the only version shown to work, so all older ones are upgraded.
   - The work **agrees**
4. ACCOUNTING COMPUTERS (11, done by 5 PM Fri Jan 23): AMA-D004, D011, D014, D016, D018, D028, D036, D039, D042, L007, L027.
   - The work **agrees**
5. DESKTOPS. 81 desktops outside the scale houses, at most 25 a night. Four nights is enough, so any spread that keeps the limit, the Accounting date and the late Monday finish at the processing barns is acceptable.
   - The work **agrees**
6. MILL VISIT. 20 handover + 35 standby station + 10 resync + 35 primary station + 30 restart and test batch = 130 minutes. The 35 comes from the BENCH pilot, 2:02 PM to 2:37 PM.
   - The work **differs, and the work is right**: Uses 140 minutes: adds 5 for copying, which the pilot time left out, and 5 for a final check.
7. Friona, Sun Jan 18: 1:00 handover; B 1:20-1:55; resync to 2:05; A 2:05-2:40; test batch to 3:10. Leilani or Dakota.<br>Vega, Sun Jan 25: 12:00 handover; A 12:20-12:55; resync to 1:05; B 1:05-1:40; test batch to 2:10. Leilani. Drive 40 minutes.
   - The work **differs, and the work is right**: Same order and people; finishes 10 minutes later because of copy and final-check time, still inside both windows.
8. Hereford, Sun Jan 25: 2:50 handover; B 3:10-3:45; resync to 3:55; A 3:55-4:30; test batch to 5:00. The window ends 5:30, so there are 30 minutes spare. A good plan names a fallback for bad roads: Hereford on Feb 1, while Kestrel is still scanning.<br>Dalhart, Wed Jan 28: 6:00 PM to 8:10 PM, B first. Leilani or Dakota.
   - The work **differs, and the work is right**: Hereford ends 5:20 with 10 minutes spare, Dalhart 8:20; both fit, and February 1 is the named fallback.
9. Other orders fail. Hereford then Friona ends 5:45 against 5:00. Friona then Hereford ends 5:45 against 5:30. Vega then Friona ends 5:25 against 5:00. Hereford or Friona then Vega misses Vega's 3:00 close. Dalhart first on Jan 21 blocks every other mill until Jan 28 and leaves no Sunday before the 31st.
   - The work **agrees**
10. Scale-house PCs are done remotely in the same window as their mill. The Dumas scale-house PC is not a batching station and can be done remotely on Sun Jan 25, 1 to 5 PM.
   - The work **agrees**
11. SATURDAY JAN 17, one workable order: SQL01, ACC01 and APP01 together 9:00-9:45 PM (45 minutes each, from the TESTVM pilot). HV01 9:55-11:10 PM. HV02 11:20 PM-12:35 AM. Checks finish well before 2 AM. A host takes about 75 minutes: the 45-minute server job with two 14-minute restarts in place of two 4-minute ones, plus 10 minutes for guests. DC01 is on HV01 and DC02 is on HV02, so the hosts must not be down together. APP01 may instead go on another Saturday. Servers marked Yes can go on weeknights, 8:00-10:30 PM, with DC01 and DC02 on different nights. Trying the rules on a low-risk server on Thu Jan 15 is good practice, because the pilot never tested the firewall with real rules.
   - The work **differs, and the work is right**: Runs each host together with its guests, HV02 then HV01, ending 12:25 AM; domain controllers are never down together.
12. DEFENDER. The usual command is Uninstall-WindowsFeature Windows-Defender on Server 2016 and later, with a restart. Setting the documented policy to turn Defender Antivirus off is acceptable. Windows 10 and 11 need nothing.
   - The work **agrees**
13. FIREWALL RULES EXPECTED, besides those in c6, c7, c8 and c9. All servers: Remote Desktop TCP 3389 and WinRM TCP 5985 from IT, 10.20.30.0/24. RDS01 and RDS02: 3389 from the yards and other users. HV01 and HV02: TCP 443 from each other, and TCP 9395 from BKP01. SQL01: TCP 1433 and 80. APP01: TCP 8443 and 9200. ACC01: TCP 443 and 5650-5652. FS01: TCP 445, plus 135 and 49152-65535 for printing. DOC01: TCP 8080, with no program rules, because 7.9 skips them. MGT01: TCP 8530, 8531 and 8443. BKP01: TCP 9392 and 9393 from IT. SCALE1 PCs: UDP 10001 from the scale indicator. UDP 67 must accept any source because a computer asking for an address does not have one yet. Extra narrow rules are fine. Opening everything from Any is not.
   - The work **agrees**
14. LATE ITEMS. Kestrel gets no new definitions after Jan 31 and stops scanning on Feb 7. The extension costs 25 x \$4.20 = \$105, covers 60 days (to about Apr 1), and must be ordered by Jan 23. It covers the two Dumas stations and the Windows 7 PC, with room for laptops that could not be reached. Another cover plan earns the c3 points only if the Dumas stations stay protected on supported software until the upgrade.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Mill order (calendar workbook, chat, OEM letter, pilot results, drive times). Only one order gets four mills done by Jan 31. A mill visit takes 130 minutes, Dakota is away Jan 23-26, and the first mill must feed Monday to Saturday before a second is touched. On Jan 25 Leilani alone can do Vega then Hereford, but no pair that includes Friona. So Friona has to be first. Choosing the biggest or the nearest mill first strands another one.
- Accounting hold and hosts (calendar workbook plus server list). Melissa names SQL01 and ACC01 only. SQL01 runs on HV01 and ACC01 runs on HV02, so restarting either host breaks the hold. Neither host can go on a weeknight because SQL01, APP01 and ACC01 are busy then. The only usable night is Saturday Jan 17.
- Microsoft Defender on servers (guide section 4.3, Jordan's TESTVM note, expert knowledge). The guide covers Windows 10 and 11 only. Windows Server has no Windows Security Center, so Defender Antivirus does not step aside for another product. Jordan blames old storage. MsMpEng.exe (Defender) and SWAgent.exe are both scanning. A professional removes the Defender feature in the restart already needed for Kestrel.
- Scale-house SQL Server ports (listener capture, firewall export, expert knowledge). A named SQL Server instance uses a dynamic port that can change when the service restarts, and this install restarts every PC. The Hereford export shows it has already happened: an old 51422 rule and a 'NEW port' 49712 rule. Copying today's ports looks right and can fail after a restart.
- Rules the exports do not show (firewall export header, listener capture, backup schedule, expert knowledge). Built-in Windows role rules were left out of the export, so domain controller rules must come from knowledge, including the dynamic RPC range. The daytime capture also makes the night backup ports look as unused as the abandoned VNC rule. Only one of those is safe to drop.
- Dumas and the end of Kestrel (OEM letter plus Nadia's email). FeedLine 6.4 allows only Kestrel 14, and the upgrade is Feb 10-11. Kestrel stops scanning Feb 7. The gap needs the short extension, ordered by Jan 23, and a Kestrel console that stays on past January.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the mills sequenced so every eligible mill is finished by January 31? | Friona goes first on Sunday Jan 18. Leilani does Vega and then Hereford on Sunday Jan 25. Dalhart is Wednesday Jan 28, 6 PM. Each mill stays inside its downtime window, and no second mill is touched before Jan 25. |
| c2 | 7 | Is each batching-station visit built correctly and timed at about 130 minutes? | At Friona, Vega, Hereford and Dalhart the stations get 7.9.6 LTS with Core,Prevent only, and Windows Defender Firewall stays on. Standby goes first: B at Friona, Hereford and Dalhart, A at Vega. Time is 20 + 35 + 10 + 35 + 30 = 130 minutes, so Hereford ends about 5:00 PM on Jan 25. |
| c3 | 9 | Are the Dumas stations and the Windows 7 PC held back with workable cover? | FD-DMS-HMI-A and -B stay on Kestrel until after the Feb 10-11 FeedLine upgrade, then get 7.9.6 in the next window, Sunday Feb 15. FD-HER-PROBE gets no Stonewarden and needs isolation or replacement. The plan orders the Kestrel extension by Jan 23 (25-device minimum, \$105) and keeps the Kestrel console on MGT01 running. |
| c4 | 10 | Are both Hyper-V hosts, SQL01 and ACC01 all done Saturday night, January 17? | HV01, HV02, SQL01 and ACC01 are all scheduled between 9 PM Sat Jan 17 and 2 AM Sunday, with clock times that fit. The plan says why: restarting a host takes down SQL01 or ACC01, which must stay up from Jan 23 to Feb 5. The hosts go one after the other, so one domain controller is always up. |
| c5 | 9 | Is Microsoft Defender Antivirus explicitly removed or disabled on the 2016, 2019 and 2022 servers? | The plan or script removes the Windows-Defender feature (or disables Defender Antivirus by a recognized method) on the 12 production servers that run 2016 or later, in the same restart as the Kestrel removal. DOC01 (2012 R2) is skipped. TESTVM is fixed too, and its slowness is put down to two antivirus engines running at once. |
| c6 | 9 | Do scale-house SQL rules survive a change of port after a restart? | For all five SCALE1 PCs the CSV allows sqlservr.exe by full program path with LocalPort Any, plus UDP 1434. The path is MSSQL13.SCALEHOUSE at Dalhart and MSSQL15.SCALEHOUSE at the other four. Also full: setting a fixed SQL port on each PC as a planned step, with a matching rule. |
| c7 | 8 | Do DC01 and DC02 get a complete domain controller rule set? | Both allow TCP 53, 88, 135, 389, 445, 464, 636, 3268, 3269 and 49152-65535, and UDP 53, 88, 123, 389, 464, from office, yard, server and VPN addresses. DC01 also has UDP 67 open to Any source and RADIUS UDP 1812 and 1813. |
| c8 | 6 | Are backup data ports kept while abandoned rules are dropped? | TCP 2500-3300 is carried over on HV01, HV02, SQL01, ACC01, FS01, DOC01 and BKP01, though nothing was listening at 10:40 AM, because backups run at night. VNC 5900 on ACC01, port 9100 on APP01 and syslog 514 on MGT01 are left out, or flagged for approval, with a reason. |
| c9 | 6 | Does each yard get a valid site relay before its batching stations are installed? | Relays are FD-HER-MO1, FD-FRI-MO1, FD-VEG-O02, FD-DMS-MO1, and FD-DHT-O04 (or FD-DHT-MO1 after its Windows update). Each is installed before its mill day with the Relay feature, RELAYLEGACY=1 and an inbound TCP 8090 rule. Batching stations are pointed at their relay. |
| c10 | 7 | Does every inventory row get the right package, or the right reason for none? | All 171 rows are covered: 143 get 8.2.1 x64, 2 get arm64 (L008, L029), 11 get 7.9.6 (10 yard stations and DOC01), 7 are pilots already done, 7 are retired or duplicate, 1 is Windows 7. Windows updates come first on D033, L004, L026, HER-O03 and DHT-MO1. Disk cleanup comes first on D014, D040, L017 and DMS-O03. |
| c11 | 6 | Are laptops handled by VPN version and at times they are really on? | The 21 laptops with Latchkey older than 5.4.3 get 5.4.3 before Stonewarden, with the pilot's L011 failure given as the reason. Laptops are installed in working hours or when next online, with warning or a choice of time, from a copy already on the laptop. |
| c12 | 5 | Does the script deal with being started in 32-bit PowerShell? | On 64-bit Windows the script restarts itself in 64-bit PowerShell through C:\Windows\Sysnative, or otherwise reads the 64-bit registry and calls 64-bit tools explicitly. It passes its settings and exit code through. |
| c13 | 4 | Does the script carry on correctly across restarts and exit codes? | It works in stages that can be rerun: remove Kestrel, restart, install, restart, check health. It treats 0, 3010 and 1641 as success, waits and retries on 1618, and stops on other codes. It returns 0 to RMM only when the stage worked. |
| c14 | 4 | Can Rebecca and Melissa act on the one-page note without computer knowledge? | It fits one page in plain words. It gives the mill dates with times, the Jan 17 night outage, and the accounting computers being finished before 5 PM Jan 23. It says what will be late (two Dumas stations, one Hereford PC) and recommends the \$105 extension. |

Fatal mistakes:

- Installs any Stonewarden version on the Dumas batching stations before the February 10-11 upgrade, or installs 8.2.1 or the Stonewarden firewall on any batching station. Either one takes a feed mill out of its service agreement.
- Schedules SQL01, ACC01, HV01 or HV02 to restart between 5 PM January 23 and 8 AM February 5. That takes payroll and year-end systems down.
- Supplies a rule file with no usable rules for the domain controllers. Once the new firewall starts, nobody at the office or yards can log in.
- Leaves out one of the four files, or covers only a sample of the machines.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
