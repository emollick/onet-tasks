# Design the store 118 device lockdown

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21748

> **O\*NET task:** Design security solutions to address known device vulnerabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design fixes for a grocery store's vulnerable network devices, delivering a paste-ready switch change file and a short design document for the change board and device owners. |
|:---|:---|
| Employer (invented) | Larkspur Markets, Denver, CO (41-store grocery chain) |
| To hand over | Switch change file (.txt) and design document (.docx) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **33 minutes**, so 97.7% of a person's time is saved (three judges: 32 minutes, 33 minutes, 36 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Store 118 device fixes: notes from Monday 13 April**
>
> There: Sergio, Keisha, Janet, Thomas, Samuel, you, me. Mason's out this week, but his findings are in the folder.
>
> - Everyone's fine with fencing the devices off. Patch what can be patched, box in what can't.
> - Thomas, Janet, Keisha and Samuel have all said what their gear needs to talk to. It's in the email thread, so go by that. The flow export is there for addresses and ports.
> - Window is Thursday 23 April, 10 PM to 4 AM. Store's closed, Keisha and Sergio will be on site. The owners load their own firmware that night.
> - The 2 AM scale job has to run as normal.
> - Kathryn takes it to change board on Monday 20 April.
> - If it goes well we copy it to the other 40 stores, so stick to the network standard.
>
> **Action item (you): design the fix for store 118.** I need two things by end of day Friday 17 April:
>
> 1. **The switch change file (.txt).** Sergio pastes it into SW-118-01 on the night, so it needs to be the real config: new VLANs, port moves, access lists, the switch's own fixes, and the back-out.
> 2. **The design document (.docx).** This is for Kathryn's board and for the device owners. Cover:
>    - what we're doing about each finding, D-01 to D-11
>    - old and new address for every device
>    - what's allowed to talk to what, and why
>    - the order of work for the night
>    - how we check it worked
>    - what's still exposed afterwards, and until when
>
> Keep the document to something people will read, 6 to 8 pages or so. No need to write up the test again, they've all seen it.
>
> Everything's in the folder: findings and device list, the email thread, Sergio's switch capture, the flow export and the network standard.
>
> Thanks!  
> Emily

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-STD-014\_store\_network\_standard.pdf](inputs/NET-STD-014_store_network_standard.pdf) · PDF, 6 KB
- [RE\_Store\_118\_what\_do\_your\_devices\_talk\_to.eml](inputs/RE_Store_118_what_do_your_devices_talk_to.eml) · email, 6 KB
- [SW-118-01\_capture\_2026-04-10.txt](inputs/SW-118-01_capture_2026-04-10.txt) · text, 19 KB
- [netflow\_store118\_vlan20\_10mar-09apr.csv](inputs/netflow_store118_vlan20_10mar-09apr.csv) · CSV table, 16 KB
- [store118\_device\_findings.xlsx](inputs/store118_device_findings.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Store\_118\_fix\_design.docx](output/Store_118_fix_design.docx) · Word document, 168 KB
- [SW-118-01\_change\_2026-04-23.txt](output/SW-118-01_change_2026-04-23.txt) · text, 41 KB

Store\_118\_fix\_design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Store_118_fix_design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Store_118_fix_design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Emily, the switch change file for Sergio and the design document (6 pages) for Kathryn's board and the owners are ready. I checked the access lists by script against the owners' emails and the flow export. Everything they asked for gets through, and the route we took from the camera in March is blocked. I had no 3850 to test on, so Sergio should read the change file before Thursday.
>
> **How it works**
> - 26 devices move into six new segments, VLANs 210 to 215. The refrigeration controller keeps its address and has VLAN 20 to itself.
> - The cameras, printers, UPS cards and switch get patched.
> - The scales move first. If they don't work by 12:30 AM they go back, and nobody touches anything from 1:45 to 2:15.
>
> **Needs an answer before Thursday**
> 1. **Sergio:** who owns `lm-store`? It is a second full-admin account on the switch that the standard doesn't allow. The D-09 web page flaw is used to create accounts like this. If nobody recognises it, look into a possible break-in before going ahead.
> 2. **Sergio:** is there a DHCP reservation for Janice Vargas's PC? The camera rule depends on it staying at 10.118.10.21.
> 3. **Kathryn:** does the 20-minute switch restart need its own PCI-07 change? It takes the registers offline, but we don't touch their settings.
> 4. **Janet:** how will the integrator load the door firmware on 5 May? A laptop plugged in at the store will no longer reach the controller.
> 5. **Samuel:** can he put the five new scale addresses on the Nessus skip list before the 3 May scan?
>
> **Still vulnerable afterwards, but boxed in**
> - Door controller: until 5 May.
> - Refrigeration controller: until October 2026.
> - Scales: until February 2027.
>
> **Two things beyond store 118**
> - The other 40 stores probably have the same switch web page and Smart Install turned on. Turning them off takes three commands and no outage, so I suggest a separate change now rather than waiting for the rollout.
> - Any switch password, SNMP string or camera password shared with other stores should be changed there too.
>
> The times are my estimates, apart from Sergio's 20 minutes and Keisha's 5 minutes per scale. The passwords and keys in the change file are markers for Sergio to fill in from the vault.
>
> Files are in output/:
> - SW-118-01_change_2026-04-23.txt
> - Store_118_fix_design.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 33 minutes | 4 | 1 |
| Without it | 40 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The design, addresses, rules and timetable are sound and match what the owners asked for. But a few undo and checking instructions could mislead the engineer overnight, and two safety statements to the board are untrue. All are quick text fixes.
  - In the step for returning to old switch software, warn that the restart wipes unsaved changes, and add a save or undo step before it. (10 minutes)
  - Correct the final check that treats a zero count on an allow rule as a fault; rely on the owners' tests and blocked-traffic log instead. (8 minutes)
  - Make the document admit that the last-resort undo brings back the web page, telnet and known passwords, and add steps to close them again straight afterwards. (12 minutes)
  - Correct the claim that the receiving side can never open a connection back, and list the devices' open path to the HQ scanner under remaining risks. (8 minutes)
- **40 minutes** (counts). The design, addresses, access rules and running order are sound and fit what the owners asked for. But two emergency steps and one final check could mislead the engineer on a live store night, so they need short corrections first.
  - In the step for returning to the old switch software, warn that restarting wipes the night's unsaved changes, and say to save or back those out first. (15 minutes)
  - Extend the last-resort back-out so it also turns telnet off and replaces the known passwords, and correct the document's promise that these stay off in every back-out. (15 minutes)
  - Rewrite the final check that treats a rule showing no hits as a wrong address, because this switch often shows zero for rules that work. (10 minutes)
- **50 minutes**. The design, addresses, rules and schedule are sound and follow what the owners asked for. But one recovery step could cut off every moved device, one check could mislead on the night, and two safety statements to the board are wrong.
  - In the change file, warn that returning to the old switch software late in the night wipes unsaved changes, and add a save or back-out step before it. (15 minutes)
  - Correct the final check that treats an allow rule with no hits as a wrong address; judge by the owners' tests and the blocked-traffic log instead. (10 minutes)
  - Correct the document's claim that telnet and the web page stay off in any back-out, and extend the last-resort step to close telnet and replace the known passwords. (15 minutes)
  - Correct the statement to the board that devices can never open a connection back, and list their remaining path to the headquarters scanner under remaining risks. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The step for returning to the old switch software after the commit restarts the switch without warning that the night's other changes are unsaved. The restart would wipe them, cutting off every moved device and reopening the old holes. It needs a warning and a save or back-out step. *(missing)*
2. The document says the web page, Smart Install and telnet stay off in any back-out. The last-resort back-out restores all three plus the known passwords for managing the switch, and its one follow-up step leaves telnet and those passwords active. *(fact or figure)*
3. The document tells the board that the receiving side can never open a connection back. In fact cameras, recorder, printers, UPS cards and the vulnerable door controller can start UDP and ping traffic to the HQ scanner, and the remaining-risk section omits this. *(fact or figure)*
4. The final checks say an allow rule showing no hits means a wrong address. This switch model does not count most forwarded traffic there, and one scale list is bypassed by design, so working rules can show zero and prompt a needless back-out. *(reasoning or advice)*

Slips that would do no harm:

1. The change file says an uncommitted software upgrade would undo itself 'right before the scale job' at 2 AM. By its own times that restart would come around 12:10 to 12:30 AM, during the camera move. The instruction to commit by 10:45 PM is still right. *(fact or figure)*

The verdict: A thorough, usable plan: addresses, access rules, patches and timing match what the device owners asked for. Its weak spots are the emergency back-out steps, which can wipe the night's work or reopen old holes, one misleading final check, and an overstated promise to the board.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A near paste-ready switch file matches every owner's stated needs, and it catches traps such as scale-to-scale traffic, the unexplained admin account and the 2 AM job. | A complete, paste-ready switch configuration matched to every owner's needs, with a timed night plan that protects the 2 AM scale job. | A complete, paste-ready switch configuration that matches owners' needs, blocks scale-to-scale attacks, protects the 2 AM job and flags the unexplained admin account. |
| What holds it back | The rarely used back-out steps are under-warned: a late software rollback would wipe unsaved work, and the last resort reopens telnet and known passwords. | The back-out has gaps: reverting the software late would wipe unsaved changes, and the last resort reopens holes the document says stay shut. | The fallback steps are flawed: a late software rollback could wipe unsaved work, and the last-resort option reopens holes the document says stay shut. |
| Why this grade | The main plan works, covers everything asked in six readable pages, and spots risks most professionals would miss. Its real mistakes sit mostly in emergency fallback steps and one overstated claim, fixable with a few lines. | Both files are complete and usable, and catch traps many would miss, such as scale-to-scale attacks and an unexplained admin account. The confirmed errors sit mostly in rarely used back-out steps and can be fixed quickly. | The main plan works, covers everything asked and catches traps many would miss. Its errors sit mostly in emergency fallback steps and a few overstated claims, fixable with short edits before the night. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The design is sound and covers everything asked for. But a few instructions could mislead people during a live overnight change, or knock moved devices offline. They are short text corrections, not a redesign.
  - Warn at the step returning to old switch software that its restart wipes unsaved changes, and say what must be saved, put back or re-entered for devices already moved. (12 minutes)
  - Correct the final check that treats a rule with no recorded hits as a wrong address; rely on the owners' real tests and the blocked-traffic log instead. (7 minutes)
  - Add the factory reset of the hacked camera to the night's schedule, with who does it, when, and how it gets its address and settings back. (8 minutes)
  - Tell the board about the last-resort undo step, and that it briefly turns the switch's web page, Smart Install and telnet back on. (5 minutes)
- **33 minutes** (counts). The design, address lists and traffic rules are sound and match what the owners asked for. A few instructions for the night could mislead the engineer or cut devices off, so they need short corrections first.
  - Add a warning to the old-software undo step that its restart wipes all unsaved changes, and say what to do if devices have already moved. (10 minutes)
  - Correct the final check that treats allow rules with zero hits as wrong addresses; rely on the owners' tests and the blocked-traffic log instead. (8 minutes)
  - Put the factory reset of the hacked camera into the night's schedule, with who does it, when, and how it gets its address back. (10 minutes)
  - Correct the statement to the board that the risky switch services stay off either way, and mention the last-resort undo that turns them back on. (5 minutes)
- **36 minutes**. The design, addresses and access rules are sound and match what the owners asked for. But a few instructions could mislead Sergio or cut off devices during the night, and one promise to the board is wrong.
  - Warn in the switch-software undo step that restarting wipes all unsaved changes, and say what to save or move back first so the scales and other devices keep working. (12 minutes)
  - Correct the final check that treats zero hits on an allow rule as a wrong address; tell Sergio to rely on the owners' tests and the blocked-traffic log. (8 minutes)
  - Put the factory reset of the hacked camera into the night's schedule, with who does it, when, and how its address and settings are put back. (10 minutes)
  - Correct the board's undo paragraph: the last-resort undo briefly turns the web page, Smart Install and telnet back on, and say how they are turned off again. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The final check says an allow rule showing no hits means a wrong address. This switch model does not count most allowed traffic in that command, so good rules can show zero, sending Sergio after faults that don't exist or into undoing a working change. *(does not work)*
2. The step for returning to the old switch software restarts the switch, which wipes every unsaved change made that night. The file says the step can be used on its own and never warns of this; already moved devices, including the scales, would lose their network. *(missing)*
3. The document promises a factory reset of the camera the testers took over, but the night's schedule never lists it, names who does it, or says how the camera gets its address back. It could be skipped or delay the camera move. *(missing)*
4. The board is told the switch's web page, Smart Install and telnet stay off even if the change is undone. The last-resort undo step restores the old settings and turns all three back on, and the document never mentions that step. *(fact or figure)*

Slips that would do no harm:

1. The document says only the listed side can start a conversation and only the recorder and admin machine can open a camera. In fact the security scanner can too, and most devices can start some traffic to the scanner. The rules table does list the scanner. *(wording)*

The verdict: A strong, near-complete plan: addresses, access rules, patches and timing all match what the owners asked for. Before the night, fix the misleading final rule check, the software undo step that wipes unsaved work, the unscheduled camera reset and a false assurance to the board.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The switch file is complete and ready to paste, matches every owner's stated needs, and stops infected scales or cameras reaching each other. | The access rules match what every owner asked for, including easily missed cases such as scale-to-scale traffic and the recorder's link to its battery unit. | Complete, paste-ready switch config with correct two-way rules matching every owner's needs, built around the 2 AM scale job and the refrigeration controller. |
| What holds it back | Some fallback and checking notes mislead: zero rule hits are called faults, and reverting switch software carries no warning about losing unsaved changes. | The software back-out step never warns that its restart wipes the night's unsaved changes, and the final rule-hit check could send Sergio after faults that don't exist. | The software back-out step never warns that it wipes unsaved changes, and the hit-count check could send Sergio chasing faults that don't exist. |
| Why this grade | The main plan works, protects the 2 AM scale job and the refrigeration unit, and spots a suspicious admin account. Its errors sit in fallback steps and one check, and can be fixed with a few added lines. | The switch file is real and complete, and the six-page document answers every question asked. It also spots an unexplained admin account. The flaws sit mostly in back-out and checking steps and need only short corrections before the night. | The main plan and commands work, follow the company standard and catch traps many would miss, such as an unexplained admin account. The faults sit mostly in fallback and checking steps and can be fixed with a few lines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran a model of every access list in the change file against the flows in the owners' emails. All requested conversations pass in both directions: NVR/camera 554, 443 and NTP, 22609, PowerChute 443 and 3052, scales 5001/5002/445, 9100, SNMP, mail, DNS, door 3001, E2 1025, PRTG ping, jump host and Nessus.
- Ran the March attack path from CAM-118-04 (scale 445, E2 1025, 10.10.40.35:445, 10.10.40.21:443), plus office PC to camera, Nessus to scales and E2, and laser printer to HP. All are blocked.
- Compared the scale port list with ACL-SCALES-IN line by line. It carries every line and adds 5010. 445 and 3389 between scales are blocked.
- Compared all 27 device addresses, ports and names with the device list and the switch capture. All match. The NVR change from .5 to .10 fits the standard.
- Checked dates (20 and 23 April, 3 and 5 May), the 39 camera views by 10.118.10.22, the 5-minute UltraSite poll and the last direct print on 2 April against the flow export. All correct.
- Read the back-out blocks against the forward blocks. Port, VLAN and access list reversals are complete and in a workable order.
- Looked at page images 1, 3, 4, 5 and 6 of the document. They are readable and the diagram agrees with the rules table.
- Read the Part 6 checks against how the Catalyst 3850 counts access list hits. The permit-hit check does not work on this platform.
- Traced each promised fix in section 2 to a step in section 5. The CAM-118-04 factory reset has no step.

Inspector 2:

- Simulated every ACL against the flow export with the new addresses: all owner-requested flows pass. RDP, direct printing, HP calls, internet NTP and the March camera path are blocked.
- Intra-VLAN flows missing from the export (NVR to cameras 554/443, NTP, PowerChute 443 and 3052, scale sync 5010): permitted by the rules.
- PRTG ping to all 27 devices passes; Nessus is blocked to the scales and E2 only.
- Old and new addresses, ports, device counts and VLAN numbers checked against the device list and the standard: correct.
- Dates (3 May first Sunday, 5 May Tuesday), flow counts (17+22=39) and firmware versions checked: correct.
- POS VLAN, its ports and its ACLs: not touched.
- Back-out blocks read in sequence against the running/startup state at each point: block E has a fault after the commit.
- Design document page images 1, 4, 5 and 6 viewed: readable, and the diagram matches the rules.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope: 27 live devices sit in VLAN 20. REFR-118-01 (E2) must keep 10.118.20.10 (Thomas Shaw's email), so the other 26 move to new segments in VLANs 210-219, addressed 10.118.&lt;VLAN ID>.x with gateway .1 (NET-STD-014). VLAN 20 itself still needs IN and OUT access lists. DVR-118-OLD is gone: Gi1/0/38 goes to VLAN 999 and is shut, as does unused Gi1/0/48.
   - The work **agrees**
2. Patch versus contain: firmware for cameras (6.50.5.21), label printers (V75.20.21Z), laser printers (FutureSmart 5.7.1.1), UPS cards (AOS 7.0.8) and the switch (16.12.10a). No usable fix, so contain only: E2 until Oct 2026 and the scales until Feb 2027. Door controller is contained until the integrator loads 1.297 on 5 May 2026.
   - The work **agrees**
3. Allowed flows for the devices that stay vulnerable: E2 tcp/1025 only from 10.10.40.21 and 10.60.8.0/28, and E2 to 10.10.5.25 tcp/25. Scales tcp/445 and 5001 only from 10.10.40.35, scales to 10.10.40.35 tcp/5002, scale to scale tcp/5010. Door controller tcp/3001 only from 10.10.40.50, tcp/443 from jump host 10.10.5.60. All three also take PRTG ping from 10.10.5.40. Nessus 10.10.5.70 is not allowed to the E2 or scales but is allowed on all ports to everything else, including the door controller.
   - The work **agrees**
4. Other allowed flows: NVR tcp/22609 from 10.10.22.0/24 and 10.118.10.21 only; NVR to 10.10.5.11 udp/123 and 10.10.5.25 tcp/25; NVR to cameras tcp/443 and 554, cameras to NVR udp/123; label printers tcp/9100 from 10.10.40.36; laser printers tcp/9100 and udp/161 from 10.10.6.20, out to DNS udp/53 and relay tcp/25; UPS cards udp/161 from PRTG, traps udp/162 to PRTG, NTP, HTTPS and SSH from the jump host; HTTPS from the jump host to NVR, cameras and printers; PRTG ping to all.
   - The work **agrees**
5. PowerChute: NVR-118-01 to UPS-118-02 on the card's web port (443 after the change) and UPS-118-02 to the NVR on udp/3052. Same-VLAN today, so absent from the flow export; known only from Samuel Reyes's email. If split into different segments, both segments' access lists must permit it in both directions.
   - The work **agrees**
6. Observed flows that are not carried over: cameras to 162.159.200.123 udp/123, laser printers to 15.73.182.64 tcp/443, 10.118.10.22 to cameras on 80, office PCs direct to printers on 9100 (ended 2 Apr), RDP from 10.118.10.23 to SC-118-02, telnet and HTTP to UPS cards, and everything to or from test laptop 10.118.10.250, including CAM-118-04's 18 March sessions to HQ. Classifying all 173 export rows this way gives 119 needed and 54 not needed.
   - The work **agrees**
7. Switch fixes: no ip http server, no ip http secure-server, no vstack, vty transport input ssh with an access-class for 10.10.5.60 and 10.10.5.41 only, remove communities public and lkspr-cfg, SNMPv3 authPriv restricted to 10.10.5.40, replace type 7 local passwords and remove lm-store (standard allows only netadmin), rotate exposed secrets, upgrade to 16.12.10a. POS VLAN 30 and its access lists unchanged. ACLs must be stateless, so return traffic needs explicit lines (established for TCP, source-port matches for UDP, echo-reply).
   - The work **agrees**
8. Order of work: warn Thomas to put Frostline on hold, keep E2 loss of contact under 30 minutes (the switch reload alone is about 20), have all five scales re-addressed (about 25 minutes at the scale) and tested with the scale server before the 02:00 file copy on 24 April, and finish by 04:00. Residual risk: the allowed servers and contractor VPN can still reach the E2 and scale weaknesses; scales can reach each other within their segment unless port ACLs or similar limit them to 5010.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
