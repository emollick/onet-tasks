# Review and tighten the FW01 firewall policies

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18971

> **O\*NET task:** Develop or recommend network security measures, such as firewalls, network security audits, or automated security probes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review every rule on a produce wholesaler's firewall, replace the wide-open ones with a tighter set, and write the commands that load it. |
|:---|:---|
| Employer (invented) | Fort & Green Produce Co., Detroit, MI |
| To hand over | Excel review workbook with the new policy set and test list, plus a FortiOS change script |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **5 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Andre James, Network Architect  
> **From:** Kelly Hollis, Controller  
> **Date:** Monday, February 9, 2026  
> **Re:** February firewall review, FW01
>
> Andre,
>
> The February review is due. The insurer wants the record with our renewal on March 2, and the card self-assessment uses it too.
>
> Abebe pulled everything Sunday morning:
>
> - FW01 config backup
> - Policy hit counts, November 10 to February 8
> - Traffic summary for the four wide-open policies (41, 1, 2 and 3), same dates
> - Outside port scan from February 3
> - Services register, confirmed with the owners in January
> - NS-04, our firewall standard
>
> Two things to hand over:
>
> 1. **The review workbook (.xlsx).** A decision on every policy on the box, plus administrator logins, interface access and VPN accounts, as NS-04 section 3 asks. Then the new policy set, in order, complete enough that I can send it to the insurer as is. Add a tab with the checks Abebe should run before he goes home.
> 2. **The change script (.txt).** FortiOS commands that take FW01 from Sunday's backup to the new policy set. Abebe pastes it in at the MGMT console, top to bottom. If it goes wrong he restores the backup, so no undo script.
>
> The window is Sunday, February 22, 2:00 to 5:00 a.m. Trucks load from 1:00 a.m. Monday, so scanners, labels, temperature logging and card terminals have to work when he is finished.
>
> The ERP cutover policy has to go this time. The register decides what stays. If you see traffic that isn't in the register, leave it out of the new set and list it in the workbook with the machine and the owner. I'll chase those people before the 22nd.
>
> I need both files by Friday the 13th.
>
> Kelly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW01\_7-4\_2795\_202602080610.conf](inputs/FW01_7-4_2795_202602080610.conf) · CONF file, 32 KB
- [FW01\_flows\_policies\_41\_1\_2\_3.csv](inputs/FW01_flows_policies_41_1_2_3.csv) · CSV table, 48 KB
- [FW01\_policy\_hits\_2026-02-08.csv](inputs/FW01_policy_hits_2026-02-08.csv) · CSV table, 3 KB
- [NS-04\_Firewall\_Standard.docx](inputs/NS-04_Firewall_Standard.docx) · Word document, 38 KB
- [Network\_Services\_Register.xlsx](inputs/Network_Services_Register.xlsx) · Excel workbook, 15 KB
- [external\_scan\_2026-02-03.txt](inputs/external_scan_2026-02-03.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FW01\_Change\_Script\_2026-02-22.txt](output/FW01_Change_Script_2026-02-22.txt) · text, 19 KB
- [FW01\_Firewall\_Review\_2026-02.xlsx](output/FW01_Firewall_Review_2026-02.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kelly,
>
> The review workbook and the change script are ready. I tested the script on a software model of Sunday's backup. It ran without errors and kept all the registered traffic in the summary flowing. It has not run on a FortiGate.
>
> | Policies | Count |
> |---|---|
> | On FW01 today | 35 |
> | Kept | 3 |
> | Changed (5 of them in name only) | 19 |
> | Removed, including the ERP cutover policy | 13 |
> | New | 20 |
> | **In the new set** | **42** |
>
> The "New policy set" tab can go to the insurer on its own. It says the set is planned for February 22, so tell them when it's done.
>
> **Decide now**
> - **Can Abebe close the open doors this week?**
>   - Remote desktop to ERP01 is open to the whole Internet and took 88,216 hits in 90 days, the latest on Sunday morning. OrchardSoft's cutover support ended December 5, so Abebe should check ERP01's sign-in log.
>   - The camera and rack A forwards and FW01's own login page are open too. Downriver Netserv's login still has full rights.
>   - The script still works if he disables policies 21, 22 and 24, sets wan1 to ping only and deletes netserv early.
>
> **People to chase before the 22nd** (details are on the "Not in the register" tab)
> - **You:** AP-PC used TeamViewer's port 13 times, last on January 14. Blocking that port may not stop TeamViewer. If nobody approved it, take it off the PC.
> - **Julia Cunningham:** her PC prints to label printer 2 (253 sessions).
> - **Jose Ramos:** all 16 scanners reach the Internet, which the register says they shouldn't. DOCK-PC2 opened the rack A page.
> - **Hector Reed:** the camera recorder saved to FILE01 in December. Ask him also about hits on the camera and rack A forwards, and REFRIG's Internet use on November 19.
> - **Monique Harvey:** is OrchardSoft still using the old remote desktop route?
>
> If any of this should stay, add a register line and I'll need to revise the script.
>
> **Before the window**
> - **Backup:** the copy I was given has its passwords stripped and can't restore FW01. Abebe needs a full one before he pastes anything.
> - **Card terminals, EDI and VPN:** the traffic summary didn't cover these. Abebe should compare their logs with the new set by February 20; this is check A1.
> - **Security licenses:** web filtering and antivirus are switched on for the first time. If the licenses have lapsed, web pages may be blocked.
>
> **Afterward**
> - **Your bank policy (40) goes.** It never took any traffic. Your bank site will now pass through the web filter, so try it Monday.
> - **Jose** must activate his VPN token before his next login.
> - **The two vendors** connect by address, because their register lines don't include DNS.
>
> The files are in `output/`:
> - `FW01_Firewall_Review_2026-02.xlsx`
> - `FW01_Change_Script_2026-02-22.txt`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every firewall rule has a sound decision, the new rules match the services register, and the script builds that set in a safe order. Unregistered traffic is listed with owners, and the checks cover everything the trucks need.
- **Nothing** (counts). Every firewall rule has a reasoned decision, the script produces exactly the rule list shown, registered services keep working, and unregistered traffic is listed with machines and owners. It can be sent and run as it stands.
- **Nothing**. Every rule has a decision, the new rules match the services register, and the script builds that same set in a safe order. Unregistered traffic is listed with owners, and the checks cover everything the trucks depend on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The review decides every firewall rule correctly, and its script produces exactly the 42-rule set the workbook describes. Registered traffic in the supplied records still passes, and unregistered traffic is blocked and listed with machine and owner. No mistakes were found.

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
| What it does best | The script and workbook match line by line, carry every registered service across, and remove old access in an order that will run cleanly. | Every registered service gets its own narrow rule, including easily missed clock and name lookups, and the script matches the workbook line for line. | The script and workbook agree line by line, and every registered service gets a tightly limited policy while the cutover policy finally goes. |
| What holds it back | Three services open to the Internet, still being hit, stay open until February 22, and the workbook never plainly urges Kelly to close them sooner. | The unregistered-traffic tab is padded with many near-identical scanner and browser rows, so the few real questions take some finding. | The workbook is dense, and the long check list is a lot for one person to finish inside a three-hour window. |
| Why this grade | All 35 policies are decided correctly, and hidden needs such as controller clocks and camera name lookups are kept. Unregistered traffic is listed with owners, and the checks are practical. Most professionals would miss something here. | All 35 rules are decided correctly with reasons, the script runs in a safe order, and nothing the warehouse needs is cut off. The checks and open questions go further than most professionals would. | Every policy, login and VPN account gets a sound decision, the script runs in a safe order, and unregistered traffic is listed with owners. It also warns that the shared backup cannot restore the firewall. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every firewall rule has a decision, the new rules match the approved services list, and the script builds them in a safe order. The two wording slips change nothing anyone will do.
- **Nothing** (the middle answer). Every firewall rule has a decision, the new rules match the approved services list, and the script follows them. The two slips change nothing: the workbook already asks Hector the right question and explains the ping behavior.
- **Nothing**. Every rule has a decision, the new set follows the register and standard, and I found no errors in the script. The two wording slips change nothing: Hector gets asked anyway, and the checks explain the ping behaviour.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Reword the message to say the recorder connected to FILE01 and mostly received data, ask Hector what it was doing, and make the workbook's question to him equally neutral.
- **5 minutes** (counts). Reword the message to say the recorder connected to FILE01 and mostly received data, ask Hector why, and make the workbook's matching question equally neutral.
- **5 minutes**. Reword the message to say the recorder connected to FILE01 in December, mostly receiving data, and ask Hector what it was doing; make the workbook's matching question equally neutral.

### Confirmed mistakes

Mistakes that matter:

1. The message says the camera recorder "saved to FILE01 in December". The traffic data shows only that it connected to the file server, receiving about 54 MB and sending under 6 MB. Hector should be asked what it was doing there. *(fact or figure)*

Slips that would do no harm:

1. The Summary tab says the firewall's other connections will still "answer ping only". Two other tabs correctly say ping will work only from the management network once administrator logins are restricted. The Summary should say the same. *(fact or figure)*

The verdict: A thorough, dependable review: every policy is decided, the script matches the new policy set, registered services are covered and unregistered traffic is listed. The message wrongly states that the camera recorder saved files to the file server, and one summary line contradicts later tabs.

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
| What it does best | The script and workbook agree line by line, and every registered service, including easily missed ones like controller clocks, keeps working after the cutover policy goes. | The script and 42-policy set cover every registered service, including easily missed clock, DNS and IT support traffic, and the workbook matches them. | The script and 42-policy set match the register line by line, with old items removed in a safe order and every policy decision explained. |
| What holds it back | The message says the camera recorder saved files to the file server, when the data shows only that it connected and mostly received data. | The message states as fact that the camera recorder saved files to the file server, when the traffic data mostly shows the reverse direction. | The message says the camera recorder saved to the file server, which the traffic data does not show, and one Summary line on ping is loose. |
| Why this grade | All 35 rules are decided correctly, the new set follows the standard, the script is safely ordered, and the checks are practical. The slips are one overstated sentence and one ping note; neither affects the change. | Every rule is decided with a sound reason, the script is ordered safely, and the checks protect Monday's trucks. It also flags urgent open doors and an unusable backup. The two wording slips do not affect the firewall. | Both files are ready to use. Every registered service keeps working, the open doors are closed, and the checks are practical. It also warns that the backup supplied cannot restore the firewall. The slips are small wording errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Applied the change script to a parsed model of the Feb 8 config: no missing objects, no deletes of anything still referenced, 42 policies left in the intended order.
- Ran all 457 traffic-summary rows through the resulting policy set: every registered flow is allowed. Mail to smtp.office365.com matches policy 108 by name.
- Compared the flows that end up denied with the 'Not in the register' tab: machines, ports, sessions, MB and last-seen dates agree, and none is missing.
- Compared the 'New policy set' tab field by field with the script result (names, interfaces, addresses, services, NAT, profiles, comments): no differences.
- Compared the Policy review tab with the hit-count file and config: all 35 IDs, names and hit counts match. The keep 3, change 19, remove 13, new 20 counts are right.
- Checked NS-04 rules: names of 35 characters or fewer, comment format, no service ALL in accept policies, logging on all policies, profiles on web, DNS and AS2 policies, trusted hosts, interface access, spare FortiToken for jramos. All met.
- Checked outside-party addresses and host addresses against the register: all match.
- Checked Summary figures (13 other ALL policies, 17 not logging every session, 7 existing plus 10 new policies replacing 41): all correct.
- Looked at the page images for pages 1 to 13: readable, with no overlap that hides content.
- Did not run the script on a FortiGate. The message says the author did not either.

Inspector 2:

- Parsed the Feb 8 config and ran the change script against a software model: no failed edits, moves or deletes, no delete of an object still in use, 42 policies left
- Compared the resulting policy set with the 'New policy set' tab for order, names, interfaces, addresses, services, NAT, logging and comments: all match, and all names are 35 characters or fewer
- Ran all 457 traffic summary rows through the new set: all registered traffic is allowed, and the 40 denied rows are exactly the ones listed on the 'Not in the register' tab
- Checked hit counts, last-used times, session counts, MB and dates against the CSV files: all match
- Recounted the summary figures (3 keep, 19 change, 13 remove, 20 new; 13 policies with service ALL; 17 not logging all sessions; 7 shadowed): all correct
- Checked every Active or Seasonal register line and the outside party addresses against the policies: all covered, none wider than its line
- Checked administrators, interface access, VPN accounts and tokens against the config, register and NS-04: decisions are correct
- Checked for leftover objects after the change: no unused address, group, forward or token; only the stock FTP and TELNET services are unused
- Looked at 7 of the 14 page images (Summary, Policy review, Access review, New policy set, Checks): readable, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 35 existing policies: 8 keep (6, 12, 14, 33, 34, 42, 43, 44), 14 change (1, 2, 3, 5, 7, 10, 11, 13, 15, 20, 26, 27, 35, 37), 13 remove (8, 16, 18, 21, 22, 23, 24, 30, 31, 36, 38, 40, 41). Follows from matching each policy to the register and NS-04. Replacing 27 with per-vendor policies and retiring 27 is equally valid; dropping deny policy 44 as redundant is defensible because guests are denied by default.
   - The work **differs, and the work is right**: Same 13 removals; renames 6, 12, 14, 33, 42 to add purpose (NS-04 3.4), so 3.3 makes them changed.
2. Zero hits on 10-16, 18 and 42 (41 sits above them), on 33, 34 and 43 (3 sits above them) and on 40 (1 sits above it) come from shadowing, not proof of no need. 12, 14, 42, 33, 43 serve active register lines and 34 is seasonal (May to October), so all six stay.
   - The work **agrees**
3. Removing 41 needs policies that do not exist today: MGMT to DC01 domain services; scanners to ERP01 tcp 8443 (policy 11 still points to ERP-OLD telnet); ERP01 to label printers tcp 9100 (policy 13 still has ERP-OLD as source); dock PCs to FILE01 tcp 445; HREED-PC and RIPEN-PC to controllers tcp 443; controllers to DC01 NTP; NVR01 to DC01 DNS and NTP; ADMIN-WS to PCs RDP.
   - The work **agrees**
4. Inbound from the Internet ends as one policy: tcp 4080 to EDI01 from 192.0.2.16/29, 192.0.2.40 and 198.51.100.21. Policies 21, 22, 23 and 24 and their four VIPs (3389, 8000, 21, 8081) go; register lines S-28, S-29, S-30 are closed and S-12 moved to VPN.
   - The work **agrees**
5. POS ends with one policy: tcp 443 to the card processor 198.51.100.64/28 (S-13). Vendor VPN is split: glrc-tech1 to RACK-A and RACK-B tcp 443 only; orchardsoft-sup to ERP01 tcp 3389 and 8443 only (S-12, S-26).
   - The work **agrees**
6. Traffic not in the register, left out and listed: JCUNNINGHAM-PC to LBL-PRT-02 tcp 9100 (still live February 6); NVR01 to FILE01 tcp 445; MHARVEY-PC and SALES-PC3 to ERP-OLD telnet; DOCK-PC2 to RACK-A tcp 443; AP-PC outbound tcp 5938; 16 scanners to Internet tcp 443; QUIC udp 443 from office, dock and ripening PCs. Policy 36 also shows 4 unexplained REFRIG sessions on November 19.
   - The work **agrees**
7. Administration: take https and ssh off wan1, and https, ssh and http off OFFICE; delete admin netserv; set trusted host 10.20.99.0/24 on admin; turn on implicit-deny logging. asantiago is already right.
   - The work **agrees**
8. VPN accounts: give jramos the spare token FTKMOB5A11C35D1B; remove camview-install from its group and delete it. The Toledo policies, routes 2 and 3, phase 2, phase 1 and address object all go, in that order of dependency.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
