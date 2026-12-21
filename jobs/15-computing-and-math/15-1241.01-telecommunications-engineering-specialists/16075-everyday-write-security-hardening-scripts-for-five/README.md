# Write security hardening scripts for five network devices

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16075

> **O\*NET task:** Implement controls to provide security for operating systems, software, and data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the configuration changes that bring a paratransit company's four switches and voice gateway up to its security standard, and complete the compliance checklist. |
|:---|:---|
| Employer (invented) | Alum Creek Mobility, Inc. (paratransit and medical transport), Columbus, OH |
| To hand over | Five device change scripts (.txt) and completed compliance checklist (.xlsx) |
| Time a person needs from scratch | **20 hours** (three estimates: 17, 20, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Network and phones meeting, Thursday July 9, 2026**
>
> Present: Angela Crawford, Carl Warren (Dispatch), Isabella Burke (Compliance), Hiroshi Myers, Wei Armstrong
>
> - The cyber insurance renewal requires all five network devices to meet NDS-03 rev 4 by July 21. Software upgrades and the account review are finished, so this is configuration only.
> - Change window approved: CHG-2026-0147, Saturday July 18, 10 p.m. to 2 a.m. Hiroshi will run it from the jump host in this order: ACC-03, ACC-02, ACC-01, CORE-01, VGW-01.
> - Dispatch is staffed all night. Carl wants a call before CORE-01 and VGW-01 are touched, and a radio check and phone test after each of them.
> - Carl and billing confirmed nobody needs international or 900 calls.
> - Hiroshi captured all five configurations on July 8 and walked every port the same day. The network record is current.
> - The monitoring server already has the SNMPv3 user, and both time servers have key 10.
>
> **Action item: Wei, due Tuesday July 14**
>
> Write the configuration changes that bring all five devices up to NDS-03, ready for Hiroshi to paste in.
>
> Hand over:
>
> 1. Five change scripts, one .txt per device, laid out as in section 8 of the standard.
> 2. The NDS-03 checklist (.xlsx), filled in for every device and control: what the July 8 capture shows, which ports or lines are affected, and what we expect after the change. Leave the last column for Hiroshi. Isabella sends this to the insurer after the window.
>
> **Files**
>
> - Five captures, `ACM-*_2026-07-08.txt`
> - `NDS-03_Network_Device_Security_Standard_r4.docx`
> - `ACM_network_record.xlsx` (ports, VLANs, trunks, hosts, allowed flows, SIP trunk)
> - `NDS-03_checklist_CHG-2026-0147.xlsx`
>
> Angela Crawford  
> Communications and IT Manager, Alum Creek Mobility  
> acrawford@alumcreekmobility.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACM-ACC-01\_2026-07-08.txt](inputs/ACM-ACC-01_2026-07-08.txt) · text, 23 KB
- [ACM-ACC-02\_2026-07-08.txt](inputs/ACM-ACC-02_2026-07-08.txt) · text, 23 KB
- [ACM-ACC-03\_2026-07-08.txt](inputs/ACM-ACC-03_2026-07-08.txt) · text, 9 KB
- [ACM-CORE-01\_2026-07-08.txt](inputs/ACM-CORE-01_2026-07-08.txt) · text, 12 KB
- [ACM-VGW-01\_2026-07-08.txt](inputs/ACM-VGW-01_2026-07-08.txt) · text, 10 KB
- [ACM\_network\_record.xlsx](inputs/ACM_network_record.xlsx) · Excel workbook, 21 KB
- [NDS-03\_Network\_Device\_Security\_Standard\_r4.docx](inputs/NDS-03_Network_Device_Security_Standard_r4.docx) · Word document, 40 KB
- [NDS-03\_checklist\_CHG-2026-0147.xlsx](inputs/NDS-03_checklist_CHG-2026-0147.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG-2026-0147\_ACM-ACC-01.txt](output/CHG-2026-0147_ACM-ACC-01.txt) · text, 10 KB
- [CHG-2026-0147\_ACM-ACC-02.txt](output/CHG-2026-0147_ACM-ACC-02.txt) · text, 12 KB
- [CHG-2026-0147\_ACM-ACC-03.txt](output/CHG-2026-0147_ACM-ACC-03.txt) · text, 14 KB
- [CHG-2026-0147\_ACM-CORE-01.txt](output/CHG-2026-0147_ACM-CORE-01.txt) · text, 17 KB
- [CHG-2026-0147\_ACM-VGW-01.txt](output/CHG-2026-0147_ACM-VGW-01.txt) · text, 12 KB
- [NDS-03\_checklist\_CHG-2026-0147.xlsx](output/NDS-03_checklist_CHG-2026-0147.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The five change scripts and the filled-in checklist are ready for the July 18 window. I had no Cisco device to run them on, so I tested them in a simulator I wrote from the July 8 captures. After the changes, every control came out met. After each backout, the configuration matched the capture. That tests the logic, not Cisco's own behavior, so Hiroshi should read the scripts through before Saturday.
>
> **As found:** 26 of the 81 checks are met and 55 are not. After the change we expect all 81 met, two of them under your approved exceptions: the training room switch and the diagnostic bench hub.
>
> **Before the window**
> 1. **Wi-Fi controller port (CORE-01 Gi1/0/10):** the standard allows 3 addresses per port. If Wi-Fi clients pass through this port, the limit would cut most of them off. Hiroshi can check now with `show mac address-table interface GigabitEthernet1/0/10`. If it shows more than 3, Angela needs to approve an exception before July 21. The script marks which lines to leave out.
> 2. **ACC-01 carries every dispatch console and radio gateway.** Carl only asked for a call before CORE-01 and VGW-01. I suggest one before ACC-01 too, plus a radio check after it, and noted that in the script.
> 3. **Keys:** Hiroshi fills the placeholders from the vault. ACC-01 needs none.
>
> **What will change for people**
> - Office PCs lose SSH access to CORE-01. Its access list allowed the whole office network, which the standard does not.
> - 900 numbers were going out through the long distance rule, so I split that rule to block only 900. All other area codes still work, and 911, 9911 and 933 are untouched.
>
> **For Isabella**
> - **Logging gap:** ACC-02 has been sending its logs to the server retired in March, and ACC-03 has no log server set. The insurer may ask about this.
> - **Keep the scripts internal:** they contain the old SNMP community strings, because the commands that remove and restore them need them. The checklist does not.
>
> Saving the configuration is a separate step Hiroshi types after the checks pass. On the checklist, I left "Completed by", "Date completed" and Hiroshi's column blank.
>
> Files are in output/:
> - CHG-2026-0147_ACM-ACC-03.txt
> - CHG-2026-0147_ACM-ACC-02.txt
> - CHG-2026-0147_ACM-ACC-01.txt
> - CHG-2026-0147_ACM-CORE-01.txt
> - CHG-2026-0147_ACM-VGW-01.txt
> - NDS-03_checklist_CHG-2026-0147.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 17 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The changes match the standard, the network record and the captured settings on all five devices, in a safe order with a working way back. The confirmed faults are small and would not stop the change night or mislead anyone.
- **17 minutes** (counts). The configuration commands are correct, complete and safely ordered for all five devices, and the checklist matches the captures. Only a missing check, an early file deletion and two blank form fields need quick attention.
  - Add a check to the four switch scripts that displays each in-use port's protection settings, so the port security item is signed off on evidence. (10 minutes)
  - Change the save step in all five scripts so the copy of the old configuration is kept until undoing the change is no longer needed. (6 minutes)
  - Fill in the preparer's name and the completion date at the top of the checklist that goes to the insurer. (1 minute)
- **18 minutes**. The changes match the standard, the network record and the captured settings, and each script can be run and undone. Only small additions remain: one missing check, one deletion made too early, and an unsigned form.
  - Add a check to the four switch scripts that shows each port's protection settings, so the port security line is signed off on evidence. (10 minutes)
  - In all five scripts, stop deleting the copy of the old settings at the save step; keep it until undoing the change is no longer needed. (6 minutes)
  - Fill in the preparer's name and the completion date at the top of the checklist, because the form goes to the insurer. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In all five scripts the save step deletes the copy of the old configuration, yet the backout, written to work after saving too, compares against that copy. A late backout could not be confirmed. Keep the file until backout is no longer needed. *(does not work)*
2. The after-change checks on the four switches never look at three required port settings: BPDU guard, PortFast and the 5-minute address aging. Control 4.1 could be signed off without evidence for them. A check of each port's settings should be added. *(missing)*

Slips that would do no harm:

1. "Completed by" and "Date completed" at the top of the checklist are blank and not flagged. Only the last column was to be left open, and the form goes to the insurer. The preparer's name and date belong there. *(missing)*
2. The voice gateway script says the saved copy "holds the old SNMP strings" (old monitoring passwords). That gateway never had any; the sentence was carried over from the switch scripts. *(fact or figure)*

The verdict: The five scripts and the checklist correctly find and fix every gap against the standard, in a safe order. The weak spots are a backout that cannot be confirmed after saving and after-change checks that skip three required switch port settings.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The commands close every gap on all five devices, in an order that keeps the remote session, dispatch radio and 911 calling working. | The commands match each device's real gaps and are ordered so that remote access, radio and 911 calling should stay up. | The configuration changes match the captures port by port, catch hidden traps like 900-number matching, and keep the remote session alive throughout. |
| What holds it back | The save step deletes the old-configuration copy a late backout needs, and the switch checks never confirm BPDU guard, PortFast or address aging. | After-change checks skip three required port settings, and the save step deletes the file a later backout would be compared against. | After-change checks skip three required port settings, and the save step deletes the file a late backout needs for confirmation. |
| Why this grade | The changes match the captures, network record and standard, including the hard parts such as traffic filters and blocking only 900 numbers. The confirmed faults affect checking and late backout, not the changes, and are quickly fixed. | All five scripts fix what the captures show, with careful ordering, stop points and full backouts. The checklist is specific for every control. The confirmed gaps affect checking and late backout, not the changes, and are quickly fixed. | The actual changes are correct, complete and safely ordered, with sensible stop points and tests. The flaws sit in checking and late-backout confirmation, are quick to fix, and most professionals would leave bigger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The scripts and checklist cover every device and control, in the right order, with working undo steps and clear warnings. The flaws are small handling notes: the undo commands still work, and the original captures remain for comparison.
- **Nothing** (the middle answer). The scripts follow the standard, protect phones, radios and remote access, and include checks and a working undo. The faults are small notes about file cleanup and key timing, which Hiroshi can handle as he runs them.
- **Nothing**. The scripts match the standard, network record and captures, and the undo steps work. The July 8 captures can stand in for the deleted copies. Hiroshi can simply fill in the keys once the window opens.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In all five scripts, take the delete command out of the save step, reword the notes there, and add a final clean-up step that deletes the copy only after the change is accepted.
- **10 minutes** (counts). In all five scripts, take the delete command out of the save step, reword the note beside it, and add a closing step that deletes the copy only after the change is accepted.
- **12 minutes**. In all five scripts, take the delete command out of the save step, reword the notes, and add a separate clean-up step to delete the copy once the change is accepted.

### Confirmed mistakes

Mistakes that matter:

1. In all five scripts, the save step deletes the copy of the old configuration. The undo section, which may be run after saving, then compares against that deleted file, so it cannot prove the device was restored. The copy should be kept until the change is accepted. *(does not work)*

Slips that would do no harm:

1. The scripts and message tell Hiroshi to put the secret keys into a working copy before the window opens. The company standard says they are filled in from the vault during the window, so live keys sit in a plain file longer than allowed. *(reasoning or advice)*
2. The voice gateway script says its saved copy holds the old SNMP (monitoring) passwords. That device has none, as the checklist itself says. The note was carried over from the switch scripts. *(fact or figure)*

The verdict: The scripts and checklist correctly find and fix all 55 gaps across the five devices, with careful ordering and tests. The main flaw is that saving deletes the file needed to confirm a later undo worked; the other slips are small.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Each script changes exactly what its device needs, in a safe order, with expected results and real-world tests beside every check. | All five scripts are complete, safely ordered and port-accurate, with stop conditions, expected results and hands-on radio and phone tests. | Complete, safely ordered scripts close every gap on all five devices, with expected results beside each check and a matching, specific checklist. |
| What holds it back | The save step deletes the saved old configuration, so a later undo could not be proved to have restored the device. | The save step deletes the old-configuration copy that the later undo check needs, so a late backout cannot be proven. | The save step deletes the pre-change copy, so a backout run after saving cannot be proved against the original configuration. |
| Why this grade | All five scripts and the 81-line checklist match the records, catch subtle traps such as 900 numbers, and warn about dispatch and Wi-Fi risks. The early deletion of the backup is a quick fix; the undo commands remain. | Every device and control is covered correctly, including the traps around emergency calls, 900 numbers and radio traffic. It warns of real risks beforehand. The deleted comparison copy is a quick fix; most professionals would leave bigger gaps. | The scripts are correct, keep the remote session alive, protect emergency calls and flag real risks like the Wi-Fi controller port. The early deletion of the comparison copy is a one-line fix; the undo commands still work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Applied Part 3 of all four switch scripts to the July 8 port configurations in code: every in-use, unused, exception and trunk port ended as NDS-03 4.1-4.4 and the network record require.
- Applied Part 5 of the four switch scripts the same way: every interface returned to its captured configuration, no differences.
- Read global, line, SNMP, NTP, logging, banner and login blocks for all five devices against the captures and sections 2 and 3: no missing or wrong setting found.
- Checked ACL-V50 and ACL-V60 in and out entries against all 15 flows in the network record: directions, ports, hosts and return traffic are right.
- Checked ACL-CARRIER-IN and the SIP trusted list against the SIP trunk sheet: SBCs, media range, ports and monitoring ping are right.
- Ran 91+area code for 200-999 through the new dial-peer patterns: only 900 has no match, every other code matches exactly one peer; 911, 9911 and 933 are unchanged.
- Checked command order for the SSH session from ACM-JUMP-01: access lists exist before use, VLAN 99 stays on each trunk, and the key is created before it is assigned.
- Checked the checklist: all 81 rows filled, 26 met and 55 not met as the message says, port lists and counts agree with the captures, template text unchanged, Hiroshi's column blank.
- Traced the pre-change copy through Parts 2, 4 and 5 of each script: it is deleted at the save step but still needed by a backout after the save.

Inspector 2:

- Port controls 4.1, 4.2 and the 4.4 rate limit: applied Part 3 of the four switch scripts to the July 8 captures in code and compared all 164 ports with the network record. Every access and unused port ends as required, including limits of 10 on ACC-02 Gi1/0/36 and 6 on ACC-03 Gi1/0/14.
- Trunks T1 to T5: allowed VLANs, native VLAN 998 and nonegotiate match the record. T1 is set on Port-channel1 only, which is correct.
- Backout, interface settings: applied Part 5 in code after Part 3. Every switch interface returned to its July 8 state.
- Backout, global settings (SNMP, NTP, logging, SSH, lines, dial peers): read against the captures. No missing or wrong restore command found.
- VLAN 50 and 60 access lists: checked entry by entry against flows 50-1 to 50-8 and 60-1 to 60-7. Addresses, ports, directions and return traffic are correct.
- Dial plan: ran area codes 200 to 999 through the new patterns. Only 900 has no match, 011 has no match, and 911, 9911, 933 and 614 local calls still match.
- Carrier filter and SIP trusted list: match the carrier sheet for both SBCs, the 203.0.113.64/27 media range, ports 16384-32766 and the 203.0.113.5 ping.
- Command order: SSH from ACM-JUMP-01 stays permitted throughout. Access lists exist before use, and the SSH key is generated before it is assigned.
- Checklist: 81 rows compared with the captures. 26 met and 55 not met is correct, and the ports listed are right. The template text is unchanged and Hiroshi's column is blank.
- Script layout against section 8: file names, part order, control labels, placeholders and the separate save step are all present.
- Pre-change copy file: traced where each script creates, uses and deletes it. The save step deletes the file that the backout check needs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Checklist as found: 81 device-control checks, 55 not met and 26 met. Not met by device: CORE-01 12 of 17, ACC-01 8 of 16, ACC-02 11 of 16, ACC-03 15 of 16, VGW-01 9 of 16.
   - The work **agrees**
2. Controls not met: CORE-01 2.1-2.6, 3.2, 4.1-4.3, 5.1, 5.2 (VTY 5-15 allows Telnet, no timeout, no access class; ACL-MGMT-VTY line 15 wrongly permits the office VLAN). ACC-01 2.5, 2.6, 2.7, 3.3, 4.1-4.4. ACC-02 2.2, 2.3, 2.6, 2.8, 2.9, 3.1, 3.2, 4.1-4.4. ACC-03 all except 2.5. VGW-01 2.2, 2.4, 3.1-3.3, 6.1-6.4.
   - The work **agrees**
3. 4.1 in-use access ports needing work: CORE-01 10 (Gi1/0/3-12); ACC-01 9 (Gi1/0/15-20, 28-30); ACC-02 14 (Gi1/0/25-36, 42-43); ACC-03 22 (Gi1/0/1-22). Port security maximum is 3, except 10 on ACC-02 Gi1/0/36 and 6 on ACC-03 Gi1/0/14.
   - The work **agrees**
4. 4.2 unused ports to shut and park in VLAN 999: CORE-01 8 (Gi1/0/13-16, Te1/1/5-8); ACC-01 12 (Gi1/0/31-40, Te1/1/3-4); ACC-02 8 (Gi1/0/9, 17, 22, 44, 45, Te1/1/2-4); ACC-03 5 (Gi1/0/23-24, Te1/1/2-4). ACC-02 Gi1/0/37 shows notconnect but is recorded as in use and stays up.
   - The work **agrees**
5. 4.3 trunks: native VLAN 998 and DTP off at both ends; allowed VLANs T1 20,30,40,50,70,99 on Port-channel1; T2 20,40,60,70,99; T3 20,40,60,70,80,99; T4 and T5 10,99. VLAN 998 is created on all four switches and 999 also on ACC-03.
   - The work **agrees**
6. 4.4 DHCP snooping VLANs: ACC-01 20,30,40,70 (only 30 today); ACC-02 20,40,70 (global command, uplink trust and option 82 setting missing); ACC-03 20,40,70,80 (nothing today). Uplink is trusted before snooping takes effect. 15 pps limit is missing on 8 ports on ACC-01 (Gi1/0/23-30), all 40 in-use access ports on ACC-02 and all 22 on ACC-03.
   - The work **agrees**
7. 5.1 and 5.2: four extended ACLs, inbound and outbound on Vlan50 and Vlan60, that carry the 8 and 7 listed flows plus return traffic. For example V50-IN permits gateway TCP source port 5060 to 10.20.30.0/24 established, UDP 10000-10999 both ends, UDP 9000-9099 to 10.20.10.18, NTP, syslog, SNMP replies, echo replies and 443 established to the jump host. V60-IN permits 10.20.60.41-43 to 10.20.10.23 TCP 4070.
   - The work **agrees**
8. Voice gateway: trusted list changes from 0.0.0.0/0 to 203.0.113.10, 203.0.113.11, 10.20.10.15 and 10.20.10.16. ACL-CARRIER-IN permits UDP 5060 from the two SBCs, UDP from 203.0.113.64/27 to 198.51.100.34 ports 16384-32766, and echo from 203.0.113.5. Dial peer 220 (9011T) is removed, and dial peer 210 (91[2-9]..[2-9]......) is split or filtered so 1-900 no longer matches, for example 91[2-8]..[2-9]......, 919[1-9].[2-9]...... and 9190[1-9][2-9]......; 911, 9911 and 933 are untouched.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
