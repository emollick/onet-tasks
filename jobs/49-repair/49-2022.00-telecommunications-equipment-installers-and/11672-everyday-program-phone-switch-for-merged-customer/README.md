# Program phone switch for merged Customer Care

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11672

> **O\*NET task:** Program computerized switches and switchboards to provide requested features.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the commands that reprogram a food distributor's phone switch for a merged customer care group and dispatch line, plus a backout file and test-call sheet. |
|:---|:---|
| Employer (invented) | Kapalama Provision Company, Ltd., Honolulu, HI |
| To hand over | Switch change and backout command files, plus Excel test-call sheet |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Kapalama Provision Company, Ltd. | Telecommunications work order**
>
> **WO-26-0187: Customer Care / Dispatch feature programming, KPC-HNL-VG01**  
> Opened: Thu 02/12/2026, 08:47 HST  
> Requested by: Floyd Harris, Telecommunications Supervisor (fharris@kapalamaprovision.com)  
> Assigned to: Voice switch technician  
> Priority: Scheduled  
> Due: Wed 02/18/2026, 16:00
>
> Order Desk and Customer Service merge into Customer Care on Monday 2/23, and Dispatch gets its own shared line, park slots and paging zone. Write the programming for the voice gateway so the switch does everything on the attached feature request.
>
> Silvia Esposito loads it Saturday 2/21 at 13:00. She will paste what you send and will not be editing it, so it has to go in clean on the first pass.
>
> Hand over three files:
>
> 1. `WO-26-0187_change.txt`: the complete command file for the change.
> 2. `WO-26-0187_backout.txt`: the command file that puts the switch back exactly as it was.
> 3. `WO-26-0187_test.xlsx`: the test-call sheet Silvia works through before she saves and leaves.
>
> Requirements:
>
> - Program to VS-04 Rev 7. That covers tags, naming, file layout and the test sheet.
> - Write against the 02/11 running configuration. The switch is frozen until the load.
> - Extensions, keys, classes, timers and group settings are as listed in the feature request. Sharon Nunez has approved them. Do not round them or improve them.
> - MAC addresses come from the stock list, by asset tag.
> - Customer Service's old numbers must still reach a person during business hours on Monday.
> - Nothing outside this order changes. Will Call, Reception and the docks change only where the request says so.
>
> Voicemail boxes, jacks and switch ports are done. Leave them out.
>
> Attachments:
> - `WO-26-0187_feature_request.xlsx`
> - `KPC-HNL-VG01_running-config_2026-02-11.txt`
> - `VS-04_voice_programming_standard_rev7.pdf`
> - `phone_stock_2026-02-10.csv`
>
> F. Harris, x4221

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KPC-HNL-VG01\_running-config\_2026-02-11.txt](inputs/KPC-HNL-VG01_running-config_2026-02-11.txt) · text, 32 KB
- [VS-04\_voice\_programming\_standard\_rev7.pdf](inputs/VS-04_voice_programming_standard_rev7.pdf) · PDF, 7 KB
- [WO-26-0187\_feature\_request.xlsx](inputs/WO-26-0187_feature_request.xlsx) · Excel workbook, 14 KB
- [phone\_stock\_2026-02-10.csv](inputs/phone_stock_2026-02-10.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO-26-0187\_backout.txt](output/WO-26-0187_backout.txt) · text, 9 KB
- [WO-26-0187\_change.txt](output/WO-26-0187_change.txt) · text, 12 KB
- [WO-26-0187\_test.xlsx](output/WO-26-0187_test.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Floyd,
>
> The change file, backout file and test sheet for WO-26-0187 are ready for Silvia. I had no CME to load them on. I checked both files with a script that replays the commands against the 02/11 config. The finished stations, keys and groups match the feature request, only the 22 phones on the order are reset, and the backout returns every entry to baseline. That script does not prove the switch's own parser will accept every line.
>
> **Before Saturday**
> - **Old sets:** The old sets for Care 4, Care 5 and Mei Bryant (phones 14, 15 and 19) must be unplugged before the paste. Silvia should keep them on hand in case she backs out. The sheet checks this first.
> - **Time:** The sheet has 56 lines for a three-hour window. A second person in Dispatch will help with the paging and park tests. I set the go or back-out decision at 15:30, so change that if you want a different time.
>
> **Silvia must not skip**
> - **Log-ins:** Unanswered test calls will log Care phones out under the two-miss rule. The last section checks that everyone is logged back in. Any phone left out gets no group calls Monday.
> - **Night service:** The load falls inside night service. The sheet switches to day for the group tests, then back to night. The schedule returns it to day at 05:30 Monday.
>
> **Good to know**
> - **Care Leads lines:** VS-04 2.4 applies to Bryant and Howell too, so 4219 and 4234 now take one call at a time.
> - **Labels left alone:** The speed dials on Sales 1-3 still read "Order Desk", and Credit's still reads "Cust Svc". They aren't on the order, and both still reach Customer Care.
> - **Backout:** The one thing it can't restore is the date stamp on the `create cnf-files` line, which the switch writes itself.
> - **Prepared date:** I used 02/12/2026, the day the order opened.
> - **Toll test numbers:** The calling class tests dial the public time-signal lines in Kauai and Colorado. I gave those numbers from memory, so try both before Saturday.
>
> **Question for you**
> - Should 4711-4713 be reserved for Care and Dispatch? As requested, they join the general pool. The Park softkey on any phone can use them, and a Care call can land in 4701-4704, which no longer have keys on Care phones. The screen shows the slot, so the call can still be picked up. Reserving them means extra lines in both files, so tell me before the load if you want it.
>
> Files are in output/:
> - WO-26-0187_change.txt
> - WO-26-0187_backout.txt
> - WO-26-0187_test.xlsx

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

- **Nothing**. The command file sets every phone, number and group as requested. The undo file returns the switch exactly to its starting point. The test sheet covers every feature, day and night, with real numbers to dial.
- **Nothing** (counts). The command file covers every item requested, in an order the switch should accept. The undo file restores the original settings, and the test sheet covers every feature by day and night. Silvia can use all three as they are.
- **Nothing**. The programming matches the approved request, the stock list and the company standard. The undo file restores the original settings, and the test sheet covers every feature in order. Silvia can load it as sent.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The change file programs every phone, line, group and number as requested, in a workable order. The back-out file returns every changed setting to its original value, and the test sheet covers each feature by day and night. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The command file takes old keys and groups off before rebuilding, so it should paste cleanly, and every extension, timer and MAC address matches the request. | The command file covers every requested item in an order the switch will accept, and the backout restores the original settings line by line. | The change file programs every requested feature with correct tags, MACs, timers and keys, in an order the switch should accept on one paste. |
| What holds it back | The test sheet runs to 56 dense lines, which is tight for one person in a three-hour window. | The 56-step test sheet is dense for a three-hour window, and leftover "Order Desk" and "Cust Svc" speed-dial labels on other phones go unmentioned. | The 56-line test sheet is dense and long for a three-hour window, with some steps packing several calls into one cell. |
| Why this grade | All three files can be used as they stand. The programming matches the approved request and house standard, the undo file restores the original setup, and the test sheet covers every feature by day and night. | Extensions, hardware addresses, timers and key layouts match the request and house standard. The undo file is exact, and the test sheet covers day and night calls with real numbers. Most professionals would miss something here. | All three files are ready to use. The programming matches the approved request and company standard, the backout restores the original settings, and the test sheet covers every feature by day and night. Most technicians would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The command files match the approved request and the current switch settings, run in a safe order, and can be undone. The test sheet covers every feature by day and night, so Silvia can load it as sent.
- **Nothing** (counts). Replaying the commands gave the phones, keys, groups and numbers requested, and the undo file restored the original setup. The test sheet covers every feature in a workable order, and the message is honest about what was not proven.
- **Nothing**. The commands match the approved request, phone stock list and programming standard. The undo file restores the old setup, and the test sheet covers every feature. The message plainly says what could not be tested beforehand.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The command file sets every phone, line, group and key as the request lists, and the undo file returns the switch to its starting state. The test sheet covers each feature by day and night. No mistakes were found, though nothing was run on a real switch.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | The command file matches every station, key and group on the request, in an order the switch should accept, with an exact backout. | The command files match the request and house standard in every detail, in an order the switch should accept in one paste. | The command files match the request and house standard exactly, in an order that should load in one pass, with a faithful backout. |
| What holds it back | The 56-line test sheet is tight for a three-hour window, and its toll test numbers were given from memory and need checking first. | The 56-line test sheet is dense and will be tight to finish in a three-hour window with one installer. | The 56-line test sheet is dense and tight for a three-hour window, and its long-distance test numbers were given from memory. |
| Why this grade | Everything asked for is there and correct, including details many technicians would miss, such as one call at a time for the leads. The undo file is complete, the tests are thorough, and the message is honest about limits. | No significant error was found in a job full of traps. The undo file restores the original setup, the test sheet covers every feature with real numbers, and the message honestly flags untested points and risks. | Close testing found no mistake that matters. It catches traps many technicians would miss, such as one-call limits on the leads' lines, unplugging old phones and logging everyone back in, and it states its limits honestly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed the change file against the 02/11 config with a script: every 'no' line hit something that exists, and no build step referred to an entry that had not been built yet
- Compared the finished state with the Stations, Key layouts, and Groups and lines tabs: extensions, labels, names, classes, pickup groups, timers, keys, paging zones and softkeys all match for the 22 phones
- Checked the MACs for T0412, T0413, T0391 and T0417 against the stock list by asset tag: all correct and in the right format
- Checked tags against VS-04: 216-218, 353, 412/413, 433-436, 471-473, 483, phone 57, hunt group 3 and multicast 239.20.1.83 all follow the rules
- Checked the hunt groups: longest idle, 8 members, hops 4, 15 s, auto logout 2, final 4591; Care Leads sequential, 15 s, final 4690; statistics on for both
- Checked the 4350 shared line: octo-line, huntstop channel 6, busy and no answer to 4210 at 24 s, class C, triple-pulse key on all four Dispatch phones: matches the request
- Replayed the backout from the fully changed state: every ephone, ephone-dn, template, hunt group and telephony-service entry returned to baseline with no differences
- Checked the reset and restart lists: only the 22 phones on the order are touched, there is no reset all, and neither file saves to startup
- Traced the test sheet's numbers, key positions, timings, class tests and night/day toggles against the finished programming and the night-service schedule: consistent
- Checked the sheet's layout: one sheet, landscape letter, required columns, header block, decision line and save instruction present; all 7 page images are readable
- Checked the message's claims (56 lines, 22 phones, leads now one call at a time, old labels left on Sales 1-3 and Credit, version-stamp limit): true
- Not tested: neither file was run on a live CME, so acceptance by the switch's own parser was not proven

Inspector 2:

- Replayed the change file against the 02/11 running config with my own script: every removal named something that existed, no entry was removed while still on a key, and no line restated a standing setting.
- Compared the finished state with the Stations, Key layouts and Groups tabs for all 22 phones. Extensions, labels, names, classes, pickup groups, timers, paging zones, jacks and keys all match.
- Checked the MAC addresses for T0412, T0413, T0417 and T0391 against the stock list. All four are correct and in the right format.
- Checked tags against VS-04: 433-436 landing, 412/413 intercom, 471-473 park, 483 paging at 239.20.1.83, hunt group 3, phone 57 and template 2. All are correct.
- Checked the groups: Customer Care is longest idle, 4 hops, 15 seconds, then 4591, with auto logout 2. Care Leads is sequential, then 4690. HLog is set system-wide and huntstop channel is on every member line. All are correct.
- Checked 4350 as an octo-line with 6 incoming channels and busy/no answer to 4210 at 24 seconds, and 4205 as dual-line with class E and 24 seconds. Both are correct.
- Replayed the backout from the fully changed state: every entry returned to the baseline with no differences.
- Checked both command files: plain ASCII, header block present, no save command, resets by phone tag only and limited to phones on the order.
- Walked all 56 test lines against the finished programming, dial peers and night-service schedule. Numbers, expected results, toggles and the final night condition are consistent.
- Viewed all seven pages of the test sheet: landscape letter, repeated header row, required columns, top block and decision line present, no text lost.
- Checked the claims in the message (22 phones, 56 lines, labels left alone on Sales 1-3 and Credit, version-stamp exception) against the files. All hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Customer Care group: old sequential ephone-hunt 1 is removed and rebuilt as longest-idle (type cannot be changed in place), pilot 4590, list 4211-4218, hops 4, timeout 15, final 4591, auto logout 2, statistics collect. Care Leads is new ephone-hunt 3 sequential, pilot 4591, list 4219, 4234, timeout 15, final 4690, statistics collect. Hunt 2 (Will Call) is untouched.
   - The work **agrees**
2. Landing entries: 4230, 4231, 4232, 4233 become ephone-dn 433, 434, 435, 436, each call-forward all 4590, call-forward night-service 4690, night-service bell. Old ephone-dns 230-233 are taken off phones 1, 31, 32, 33, 34 and deleted first, otherwise the numbers are duplicated. ephone-dn 430 (4210) and 450 (4690) are only renamed.
   - The work **agrees**
3. New stations: 4216, 4217, 4218, 4353 on ephone-dn 216, 217, 218, 353. Care lines (211-218) and both leads (219, 234) are dual-line with huntstop channel and pickup group 21. Calling lists: Care user-neighbor; Bryant, Howell and Begay user-ld; Dispatch 1-3 and 4350 user-neighbor; 4205 user-intl.
   - The work **agrees**
4. 4350 is deleted and rebuilt as ephone-dn 350 octo-line with huntstop channel 6, busy 4210, no answer 4210 timeout 24, and sits on key 2 with feature ring (2f350) of phones 42, 40, 41, 33. Reception's lamp 13m350 must be put back. 4205 is likewise deleted and rebuilt dual-line with no-answer 24; 1:205 on phone 5, silent 2s205 on phone 6 and 8m205 on phone 1.
   - The work **agrees**
5. Hardware by asset tag: phone 14 = 0C85.2518.6934 (7962), phone 15 = 1CE6.C7BD.F0A5 (7962), phone 19 = 0021.A0B7.0D81 (7965 addon 1 7915-24), new phone 57 = 0021.A041.2AE6 (7962). Phone 34 keeps its MAC and gains addon 1 7915-24. New phone tag is 57 because 56 is the highest in use.
   - The work **agrees**
6. HLog: telephony-service hunt-group logout HLog; new ephone-template 2 with idle keys HLog Redial Newcall Pickup Gpickup Dnd Cfwdall, seized and connected as template 1; applied to 13 phones: 11-15, 31, 32, 57, 19, 34, 37, 38, 39.
   - The work **agrees**
7. Intercom pair ephone-dn 412/413 (A412/A413) on Lucas key 2 and Perkins key 3. Park 4711-4713 on ephone-dn 471-473, timeout 45 limit 6 recall. Paging 4803 on ephone-dn 483, 239.20.1.83 port 2000, added to ephone-dn 480 as paging group 481,482,483; paging-dn 483 on phones 33, 40, 41, 42, 43, 44.
   - The work **agrees**
8. Exactly 22 phones are touched and reset by tag (1, 5, 6, 11-15, 19, 31-34, 37-44, 57); no reset all and no save in the file. The backout restores all baseline values, including original MACs, 7942 types, speed dials, sequential hunt 1 (timeout 12, final 4690), single-line 205, dual-line 350, and removes phone 57. The test sheet toggles night service with \*4868 at x4201, tests day and night, and leaves it on, because Saturday after 12:00 is inside night service.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
