# Build configs for two replacement switches

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18990

> **O\*NET task:** Configure and define parameters for installation or testing of local area network (LAN), wide area network (WAN), hubs, routers, switches, controllers, multiplexers, or related networking equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write complete configurations for two new network switches at a jewelry parts factory, plus a printable patch sheet for the Saturday morning swap. |
|:---|:---|
| Employer (invented) | Promenade Findings & Chain, Inc., Providence, RI |
| To hand over | Two switch configuration text files and an Excel patch sheet |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **5 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Oliver <toliver@promenadefindings.com>  
> **To:** Network Support <netsupport@promenadefindings.com>  
> **Date:** Tuesday, August 18, 2026, 11:52 AM  
> **Subject:** Fwd: 2nd and 3rd floor panels are done
>
> Between meetings so quick. Panels are in (Justin below) and the two new 9200Ls are on my bench. We swap them for the old 2960s this Saturday, 8/22, 6 AM, while the shop is dark.
>
> I need by end of day tomorrow:
>
> 1. The full config for each new switch, one .txt each, that I can paste over the console onto a blank switch Thursday. Every port, uplinks, management, all of it, to our standard. Leave the password tokens in, I'll fill those.
> 2. One patch sheet, .xlsx, a tab per floor. Hiroshi prints it and works from it at the rack Saturday: new port, jack, what's on it, which old switch port it comes out of, VLAN, and what to check once it's moved. He's maintenance, not IT, so make it obvious. Put the PoE total against budget for each switch on there too, that part's for me.
>
> Core side is already done. Don't change it, just match it. Old switch dumps are from yesterday morning with everything running.
>
> Thanks, T
>
> ---------- Forwarded message ----------
>
> **From:** Justin Pierce <jpierce@promenadefindings.com>  
> **Date:** Monday, August 17, 2026, 3:20 PM  
> **Subject:** 2nd and 3rd floor panels are done
>
> Tamika,
>
> Blackstone finished Friday, every drop passes. Their schedule is attached, rev 2. Panel port 1 goes to switch port 1, 2 to 2, and so on. The 6 inch cords are here.
>
> Three drops are live but had no sticker. They wrote down the old switch port for each, so your dumps and Sharon's inventory should tell you what they are. The UPS cards aren't on the panel, they plug into the last port on each switch. CNC-04 isn't coming until October, so leave that one dead.
>
> Justin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-STD-03\_access\_switch\_standard\_revD.docx](inputs/NET-STD-03_access_switch_standard_revD.docx) · Word document, 39 KB
- [core\_switch\_running-config\_2026-08-17.txt](inputs/core_switch_running-config_2026-08-17.txt) · text, 7 KB
- [network\_device\_inventory.xlsx](inputs/network_device_inventory.xlsx) · Excel workbook, 12 KB
- [old\_2nd\_floor\_switch\_2026-08-17.txt](inputs/old_2nd_floor_switch_2026-08-17.txt) · text, 20 KB
- [old\_3rd\_floor\_switch\_2026-08-17.txt](inputs/old_3rd_floor_switch_2026-08-17.txt) · text, 12 KB
- [packing\_slip\_PS-118402.pdf](inputs/packing_slip_PS-118402.pdf) · PDF, 3 KB
- [panel\_schedule\_2A\_3A\_rev2.xlsx](inputs/panel_schedule_2A_3A_rev2.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Patch\_sheet\_floors\_2\_and\_3.xlsx](output/Patch_sheet_floors_2_and_3.xlsx) · Excel workbook, 19 KB
- [PVD-F2-SW1.txt](output/PVD-F2-SW1.txt) · text, 19 KB
- [PVD-F3-SW1.txt](output/PVD-F3-SW1.txt) · text, 12 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tamika,
>
> Both switch configs and the patch sheet are ready. I checked the configs line by line against the core config, the old switch dumps and NET-STD-03. I had no 9200L to paste into, so watch for rejected lines on Thursday.
>
> **Drops with no sticker** (matched by MAC address)
>
> | Jack | Device | Note |
> |---|---|---|
> | 2A-16 | LAS-02 | Second laser |
> | 2A-28 | WWT-01 | Waste treatment; port fixed at 100/full, like PLT-01 |
> | 3A-14 | LP-F3-01 | Label printer |
>
> **PoE, all under the 80% limit**
>
> | Switch | Set aside | Budget | Share |
> |---|---|---|---|
> | Floor 2 | 322.2 W | 740 W | 43.5% |
> | Floor 3 | 148.2 W | 370 W | 40.1% |
>
> **Before Saturday**
> - **Doors:** The vault and Stair B door controllers run on PoE, so each loses power for a few minutes when its cord moves. I don't know whether they fail locked or unlocked. The sheet tells Hiroshi to put someone at each door first and make sure nobody is in the vault.
> - **Time clock:** It moves from VLAN 20 to 70 and gets a new address, 10.24.70.31. Check whether anything points to the old one.
> - **Machines that are off:** They show no port light. Have them switched on, or finish those checks Monday.
> - **Your part:** Connect the fiber first and tell Hiroshi when to start. Many of his checks need you to ping a device or look at the camera recorder.
>
> **Changed from the old switch:** PR-F2-01 goes to auto speed. The old port was still fixed at 100/full for the printer it replaced.
>
> **Pasting on Thursday**
> - Fill the four tokens, then paste from the `Switch#` prompt, not `Switch>`.
> - Set about 100 ms of delay per line, or the console will drop characters.
>
> **What I assumed**
> - Storm control traps go to 10.24.10.6. The standard calls for a trap but doesn't say where.
> - Console logins go straight to privilege 15, the same as SSH.
> - Fiber pairs follow number order: R2-1 and R2-2 to core Gi1/1/1 and 1/1/2, R3-1 and R3-2 to Gi1/1/3 and 1/1/4. Please check this against how you patched the core.
> - Spare ports and the CNC-04 port are shut, with no cord.
>
> The PoE figures are on their own third tab, so Hiroshi only needs to print the two floor tabs.
>
> Files are in output/:
> - PVD-F2-SW1.txt
> - PVD-F3-SW1.txt
> - Patch_sheet_floors_2_and_3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both switch setups follow the company standard and match the core switch. The unlabelled devices are correctly identified, the power totals add up, and the patch sheet is clear enough for a maintenance worker to follow.
- **Nothing** (counts). Every port, device and old-port match agrees with the source records, including the three unlabelled cables. Settings follow the company standard, the power totals are right, and the printed sheet is clear for a non-technical person.
- **Nothing**. Both switch setup files follow the company standard and match the main switch. The three unlabeled connections are correctly identified, power totals add up, and the printed sheet is clear enough for a maintenance worker to follow.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both switch setups cover every port, match the company standard and fit the main switch. The patch sheet traces every cable correctly, identifies the three unlabelled devices, gives a maintenance worker clear checks, and totals power correctly. No mistakes were found.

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
| What it does best | Both switch configs follow the company standard and core switch on every port, catching each hidden trap in the old dumps, inventory and panel schedule. | Every port on both switches matches the standard, the inventory and the core, and the three unlabeled drops are correctly identified. | Both switch configs follow the company standard and match the core on every port, avoiding the traps hidden in the old switch settings. |
| What holds it back | No covering note tells Tamika which unlabelled devices were identified or which old port settings were deliberately changed, such as the replaced printer's fixed speed. | No short cover note tells Tamika how the unlabeled drops were identified or which choices she should double-check. | It has no short note telling Tamika what was decided, such as how the unlabeled drops were identified or why the printer's fixed speed was dropped. |
| Why this grade | The configs are ready to paste and match the standard and core. The patch sheet gives a maintenance worker plain steps, checks, a fallback and door-safety warnings. Power totals are right. Most professionals would miss something here. | Both configurations are complete, ready to paste and correct on the tricky ports. The patch sheet is plain enough for a maintenance worker, with sensible door-safety and fallback steps. Power totals are right. Most professionals would miss something here. | The configs are complete and ready to paste. The three unlabeled devices are correctly identified and the power totals are right. A maintenance worker could follow the printed sheet, including its door-safety warnings and fallback steps. Most professionals would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every port, device, network setting and power total matches the supplied records. The fallback step is loosely worded, but the old cord has only one loose end, so the man at the rack will see where it goes.
- **Nothing** (the middle answer). Switch settings, port moves and power totals match the source files. The fallback step is loosely worded, but the old cord has only one loose end and Tamika is on hand, so Hiroshi would still reconnect it correctly.
- **Nothing**. Every port, device, old port and power figure matches the source files. The fallback step is badly worded, but Hiroshi will have just unplugged that cord himself, and he is told to alert Tamika.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword step 6 on both floor tabs: unplug the blue cord from the jack and plug the old cord back in there; then check it still prints properly.
- **5 minutes** (counts). Reword step 6 on both floor tabs: take the blue cord out of the jack, plug the old cord back into that jack; then check it still prints properly.
- **5 minutes**. Reword step 6 on both floor tabs: unplug the blue cord from the jack, plug the old cord back in there, then check both pages still print cleanly.

### Confirmed mistakes

Mistakes that matter:

1. On both floor tabs, the fallback for a device that stays dead says to put the old cord back in the old switch port, where it still is. It should say: remove the blue cord from the jack and plug the old cord back in there. *(reasoning or advice)*

The verdict: Both switch configurations match the company standard, the core switch and the cabling records on every port, and the power totals are right. The patch sheet is clear, but its fallback step for a failed device names the wrong end of the cord.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Complete, standard-compliant configs for every port, matched to the core, with the three unlabeled drops identified and special ports handled correctly. | Both switch configurations are complete, follow the company standard port by port, and match the core switch, including its missing facilities network on floor 3. | Both switch configs follow the standard port by port and match the core exactly, including leaving the facilities network off floor 3. |
| What holds it back | The fallback step tells Hiroshi to return the old cord to the old switch port, when he actually needs to swap cords at the jack. | The printed fallback step sends Hiroshi to the wrong end of the old cord when a moved device stays dead. | The fallback step tells Hiroshi to return the old cord to the old switch port, when he must replug it at the jack. |
| Why this grade | Both switch setups look ready to paste and follow the company standard, and the checklist suits a non-technical reader. Door safety and the time clock change are flagged. One fallback instruction is worded wrongly but easily fixed. | Every port, unlabeled device and power total checks out against the source files, and the sheet warns about the door locks. One fallback instruction is worded wrongly, but it is easily corrected before Saturday. | The configs are complete and match the standard, the unlabeled devices are correctly identified, and the sheet suits a non-technical worker. One badly worded fallback step needs a quick fix, but most professionals would leave more errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the expected config for all 72 copper ports from the panel schedule, inventory and NET-STD-03, then compared by script. VLAN, voice, PoE, speed, storm control, BPDU guard, snooping rate, description and parked state had no differences.
- Matched the MAC tables to the inventory. 2A-16 is LAS-02, 2A-28 is WWT-01 and 3A-14 is LP-F3-01, as the message says. Every labelled drop also agrees; 2A-29 shows the two devices behind SW-MINI-01.
- Compared the uplinks with the core config. Native and allowed VLANs, LACP, UDLD, no DTP and port descriptions match. VLAN 70 is correctly left off floor 3.
- Read the global settings against NET-STD-03 sections 1, 3 and 7. Addresses, VTP, spanning tree, snooping, NTP, syslog, SNMPv3, AAA, SSH, ACL, banner and tokens are all present and correct. Commands were checked by reading only, with no 9200L to paste into.
- Compared every patch sheet row with the panel schedule and inventory. New port, jack, location, old port, VLAN and ping addresses are all correct. Cable counts of 43 (40 + 3) and 21 (20 + 1) are right.
- Recalculated PoE. Floor 2 is 322.2 W of 740 W (43.5%) and floor 3 is 148.2 W of 370 W (40.1%). The formulas and ranges are correct.
- Looked at all six page images. They are readable, with header rows repeated and nothing cut off or overlapping.
- Walked through the numbered steps on the patch sheet as Hiroshi would. The fallback in step 6 does not fit step 2.

Inspector 2:

- Rebuilt all 72 copper port configs (48 + 24) in code from the panel schedule, inventory and NET-STD-03 profiles. Every block matched the submission exactly, including the fixed 100/full ports and the parked ports.
- Traced the three unlabelled drops by MAC table and inventory: 2A-16 is LAS-02, 2A-28 is WWT-01 and 3A-14 is LP-F3-01. All three are correct.
- Compared the uplinks with core Po12, Po13 and Gi1/1/1-4: native VLAN 999, allowed VLANs (no VLAN 70 on floor 3), LACP active, UDLD aggressive, nonegotiate and descriptions all match.
- Checked global settings against the standard: VLANs, VTP, spanning tree, DHCP snooping, LLDP/CDP, NTP, syslog, SNMPv3, AAA, SSH, access list, banner, management IPs and tokens. All comply.
- Read the command syntax and paste order for IOS XE 17.12 on the 9200L and found no command I could show would fail. Not run on a switch.
- Compared every patch sheet row with the schedule and inventory for new port, jack, location, device, old port, VLAN and ping address. No mismatches.
- Recounted the cables: floor 2 has 43 (40 moved, 3 new, 5 empty) and floor 3 has 21 (20 moved, 1 new, 3 empty). Both match the sheet.
- Recalculated PoE: 322.2 W of 740 W (43.5%) and 148.2 W of 370 W (40.1%), both under 80%. The formulas and ranges cover every powered device.
- Viewed all six page images: text is readable, nothing is cut off, header rows repeat, and the gray and yellow rows match the legend.
- Checked the claims in the message (device matches, PoE figures, time clock move, printer speed change, fiber order) against the files. All are accurate.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The three unlabelled live drops, traced from old port to MAC address in the dump to the inventory: 2A-16 (old Gi1/0/17) is LAS-02, VLAN 40; 2A-28 (old Gi1/0/23) is WWT-01, VLAN 40; 3A-14 (old Gi1/0/13) is LP-F3-01, VLAN 20.
   - The work **agrees**
2. Uplinks, matched to core Po12 and Po13: on both switches Gi1/1/1-2 in Port-channel 1, LACP active, trunk native VLAN 999, nonegotiate, UDLD aggressive, DHCP snooping trusted. Allowed VLANs are 10,20,30,40,50,60,70 on floor 2 and 10,20,30,40,50,60 on floor 3 (no 70, so VLAN 70 is neither created nor snooped there). Gi1/1/3-4 are shut. Floor 2 lands on core Gi1/1/1-2 and floor 3 on core Gi1/1/3-4.
   - The work **agrees**
3. Management: PVD-F2-SW1 is 10.24.10.22/24 and PVD-F3-SW1 is 10.24.10.23/24 on VLAN 10, gateway 10.24.10.1 (not the old .12 and .13).
   - The work **agrees**
4. PVD-F2-SW1 ports by profile (48): User 1,2,4,5,27,33,40,41; Data 3,11,20,25,29,34; Production 6,7,8,9,12,15,16,17,18,19,23,24,28,35; Camera 13,14,22,26,31,36,42; AP trunk 21,32,43; Facilities 30,37,38,39; Mgmt 48; Parked 10,44,45,46,47.
   - The work **agrees**
5. PVD-F3-SW1 ports by profile (24): User 1,2,3,10,11,13,20; Data 5,7,8,14,15,21; Production 4,16; Camera 9,17,18; AP trunk 6,19; Mgmt 24; Parked 12,22,23.
   - The work **agrees**
6. Fixed 100/full applies only to floor 2 ports 23 (PLT-01) and 28 (WWT-01), as the inventory lists them fixed. Port 3 (PR-F2-01) is auto: the old port's 100/full setting was for the retired HP 4050.
   - The work **agrees**
7. PoE by class: floor 2 is 7 phones x 7.0 + 7 cameras x 15.4 + 3 APs x 30 + 2 door controllers x 30 + 1 time clock x 15.4 = 322.2 W of 740 W (43.5%). Floor 3 is 6 phones x 7.0 + 3 cameras x 15.4 + 2 APs x 30 = 148.2 W of 370 W (40.1%). Both are under the 80% limit (592 W and 296 W).
   - The work **agrees**
8. Patch moves: 40 cords come off the old floor 2 switch and 20 off the old floor 3 switch, UPS cards included. Four live drops have no old port: 2A-26, 2A-42, 2A-43 and 3A-18. TC-F2-01 (port 39) moves from VLAN 20 to VLAN 70 and should come up as 10.24.70.31.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
