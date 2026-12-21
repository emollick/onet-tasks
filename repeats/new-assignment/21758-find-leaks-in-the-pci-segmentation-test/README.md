# Find leaks in the PCI segmentation test

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 21758 of [Penetration Testers](../../../jobs/15-computing-and-math/15-1299.04-penetration-testers/README.md)

> **O\*NET task:** Identify security system weaknesses, using penetration tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1299.04-penetration-testers/21758-everyday-complete-the-december-card-network/README.md).

| What was asked | Work out from raw scans, firewall configs and notes where a lumber retailer's card network is reachable, why, and how to close each gap. |
|:---|:---|
| Employer (invented) | Stanwix Lumber & Supply, Pittsburgh, PA |
| To hand over | Excel workbook with pass/fail grid, weaknesses and rule fixes, and sorted scan hits |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **PCI segmentation catch-up, Wed 9/16/26**  
> Typed up by Peggy Nakamura. In the room: Angela Washington, Ruben Banks, Emeka Pruitt, me.
>
> - Emeka's done scanning. The data center, HQ, the vendor VPN, and yards 14 and 27 are all in. One yard 27 run is a dud because the laptop was on the wrong VLAN. It's marked in the run log.
> - Lots of stuff answered. Some of it is supposed to. Nobody has sorted which is which yet, or why the rest gets through.
> - Ruben pulled the three firewall configs (data center, yard 14, yard 27), trimmed to interfaces, objects and policies. He has a change window Sunday night and needs his changes in by Friday noon.
> - Angela hands the results to the assessors, who start 10/5. Same annual segmentation test as always.
>
> **Action item: you**
>
> Take Emeka's scans and work out where the segmentation actually leaks. One Excel workbook, to Angela and Ruben, by Friday 9/18, 10am. In it:
>
> 1. A pass/fail grid, every source segment against the data center card VLAN, the PCI support VLAN and each yard's POS VLAN, for whatever was scanned.
> 2. The weaknesses. One row per underlying cause, not one per port. For each: what can reach what, the firewall and policy ID letting it through, the rating (scale's in the scope workbook), the exact rule change Ruben should make, and what Emeka should rerun to prove it's fixed. If one gets worse when you string it together with something else, say so.
> 3. The hits behind it: everything that answered, marked approved (with the BF number) or tied to a weakness.
>
> Ruben's one ask: don't break the approved flows, and watch the shared service groups, other rules use them.
>
> Emeka's off Thursday and Friday, so his notes are what you've got. Everything's in the folder. Thanks, you're the best. Coffee's on Ruben.
>
> Peggy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PCI-SEG-2026\_scope.xlsx](inputs/PCI-SEG-2026_scope.xlsx) · Excel workbook, 14 KB
- [PIT-FG01.conf](inputs/PIT-FG01.conf) · CONF file, 34 KB
- [YD14-FG60.conf](inputs/YD14-FG60.conf) · CONF file, 11 KB
- [YD27-FG60.conf](inputs/YD27-FG60.conf) · CONF file, 11 KB
- [dc\_scans.nmap](inputs/dc_scans.nmap) · NMAP file, 56 KB
- [followup\_notes.txt](inputs/followup_notes.txt) · text, 5 KB
- [yd14\_scans.nmap](inputs/yd14_scans.nmap) · NMAP file, 28 KB
- [yd27\_scans.nmap](inputs/yd27_scans.nmap) · NMAP file, 31 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCI-SEG-2026\_results.xlsx](output/PCI-SEG-2026_results.xlsx) · Excel workbook, 29 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Angela, Ruben: the workbook has the pass/fail grid, the weaknesses and the hits. I added a check of the approved flows and a list of open items.
>
> **Segmentation fails this year.** Of 34 source-to-zone pairs scanned, 25 pass and 9 fail. Eight causes account for all of it:
>
> | ID | Rating | Leak | Firewall and policy |
> |---|---|---|---|
> | W1 | Critical | Yard 27 cameras to the POS controller, every port | YD27-FG60 15 |
> | W2 | High | HQ users to Yard 27 POS controller and registers | YD27-FG60 6 and PIT-FG01 41 |
> | W3 | High | Vendor VPN to the PCI jump host, around the MFA portal | PIT-FG01 72 |
> | W4 | High | Dev/test to the card transaction database | PIT-FG01 88 |
> | W5 | High | All general servers to the payment app over SSH | PIT-FG01 47 |
> | W6 | High | Yard 14 office to the POS controller file share | YD14-FG60 7 |
> | W7 | Medium | General servers and dev/test to the log database | PIT-FG01 55 |
> | W8 | Low | HQ to the retired token console port, nothing listening | PIT-FG01 35 |
>
> W1 is High on its own and Critical when strung together. The rules let vendors reach the camera recorder, Emeka got root on it with the factory password, and from there he reached the POS controller. He did that from inside the yard; the vendor-to-recorder step comes from the rules and was not tested.
>
> **Ruben:** The changes edit or delete individual policies and leave every shared group alone. I checked your exported rules before and after the changes, and every active approved flow still gets through. That is a paper check, so Emeka's rerun has to confirm it.
>
> **Needed from you**
> 1. **Can W1 go in before Sunday?** I recommend an emergency change. It deletes one rule, and no approved flow uses it.
> 2. **Who tells Malia Harvey about W6?** The fix stops Yard 14's promo sign file copy, which isn't an approved flow. She needs to know before Sunday.
>
> **Angela, before 10/5**
> - **Other yards:** Both sampled yards had drifted from the standard build, each in its own way. The other 29 are unchecked.
> - **Not covered:** Yard 27 register 4 was powered off for every scan, so it needs one after the 9/22 replacement. Neither yard was scanned from the other.
> - **Rerun:** PCI DSS also requires a retest after segmentation changes. I suggest repeating all 20 valid runs, about 2.3 hours of scanning, so the assessors get one clean grid.
>
> The workbook is `output/PCI-SEG-2026_results.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every scan result is accounted for and matches the source files. The eight causes, ratings and firewall changes agree with the configurations, approved connections survive, and gaps are stated openly. Angela and Ruben can act on it now.
- **Nothing** (counts). Every answer in the scans is accounted for, each leak is traced to the right firewall rule, and ratings follow the company's scale. The fixes are exact and keep approved traffic working. Gaps in testing are stated openly.
- **Nothing**. Every answer in the scans is accounted for, each leak is traced to the right firewall rule, and the fixes close the leaks without breaking approved connections. Untested areas are stated openly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly sorts every scan answer, traces the nine failures to eight firewall causes, and gives exact fixes that keep all approved traffic working. It also says plainly which steps were not tested. Checked against the scans and firewall files, nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It traces every leak to its exact firewall rule and gives paste-ready fixes that leave approved flows and shared service groups intact. | It traces every leak to one exact firewall rule and gives paste-ready fixes that leave approved flows and shared groups untouched. | It traces every answer to a specific firewall rule and gives paste-ready fixes that keep approved traffic and shared groups intact. |
| What holds it back | The Weaknesses sheet packs long text into ten wide columns, so it is dense to read or print. | The Weaknesses sheet packs ten text-heavy columns into each row, so it is slow to read on screen and tiny in print. | The Weaknesses sheet is dense, with ten columns of long text cells that take effort to read on screen or print. |
| Why this grade | Everything asked for is there and matches the scans and firewall files. It catches the vendor-to-camera-recorder attack chain, avoids the shared-group traps, and says plainly what was not tested. Few professionals would be this thorough. | All three requested parts are there and match the scans and firewall rules. It catches the vendor-to-camera-to-register chain, gives safe fixes and retests, and adds an approved-flow check most professionals would skip. | All eight causes are found, rated on the client's scale and matched to the right rules. The vendor-to-camera-to-register chain is caught and honestly caveated. Ruben can apply the fixes safely, and extra checks exceed normal practice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all 21 nmap runs and compared with the Hits sheet: 93 port lines in the scans, 93 in the sheet, no differences in run, host, port, protocol or state
- Checked every Hits row against the scope workbook (host name, class, source segment, test address) and its scan file:line reference: all correct
- Recounted verdicts: 8 approved, 79 tied to a weakness, 4 silent, 2 void, plus 2 summary rows (65,523 TCP and 94 UDP closed): matches the header
- Rebuilt the pass/fail grid from the scans and Active approved flows: 34 pairs scanned, 25 pass, 9 fail, same cells as submitted; void run R19 correctly excluded
- Traced each failure through the three firewall configs: policies 72, 35, 47, 55, 88 and 41 on PIT-FG01, policy 7 on YD14, policies 6 and 15 on YD27, all correctly cited
- Checked ratings against the scope scale: 1 Critical, 5 High, 1 Medium, 1 Low, all supported
- Checked the vendor VPN to recorder to POS controller chain against PIT-FG01 44, YD27-FG60 10 and 15 and the follow-up notes: correct, and the untested first hop is disclosed
- Read each rule change against the configs: every Active approved flow keeps a permitting rule, and no shared service group or address object is edited
- Checked shared-object claims (SG-REMOTE-ADMIN, SG-LOG, NET-YARDS-ALL, MS-SQL, NET-SRV-GEN, SG-DESKTOP-SUPPORT) and that GRP-YARD-OFFICE holds 31 yards: correct
- Checked rerun instructions and expected results against the rules as they would stand after the changes: consistent
- Checked dates, change comments, quoted notes and the 2.3 hours of scan time (about 2.27 hours for the valid runs): correct
- Looked at the page images for the grid, weaknesses, first hits page, approved flow check and open items: readable, nothing missing

Inspector 2:

- Parsed all three nmap files independently: 93 port lines, and every one appears in the Hits sheet with the right host, port, state and source line number. The two summary rows (65,523 closed TCP, 94 closed UDP) also match.
- Re-derived the hit counts: 8 approved, 79 tied to a weakness, 4 silent, 2 from the void run. All match.
- Rebuilt the pass/fail grid from the scans and the Approved flows tab: 34 pairs, 25 pass, 9 fail, plus the cross-yard pairs not scanned. All cells match.
- Checked the traps in the inputs: void run R19, dead yd27-reg04, retired BF-11, disabled policy 28, and closed ports counting as answers. All are handled correctly.
- Traced each weakness W1 to W8 through the PIT-FG01, YD14 and YD27 policies in first-match order. The firewall, policy ID, service and source/destination are right in each.
- Checked the ratings against the scope scale, including the vendor VPN to recorder to POS controller chain (Critical). All are correct.
- Checked the eight CLI changes against the object names and all active approved flows. Every flow survives, and no shared group or object is edited.
- Checked the shared-object usage claims (SG-REMOTE-ADMIN, SG-LOG, NET-YARDS-ALL, MS-SQL, NET-SRV-GEN, SG-DESKTOP-SUPPORT). All are correct.
- Checked that GRP-YARD-OFFICE holds 31 yards, that scan time for the 20 valid runs totals about 2.3 hours, and the PCI DSS 11.4.5 retest statement. All are correct.
- Compared the rerun steps and expected results with the rules as they would stand after the changes. They are consistent.
- Compared the hand-check notes and quotations with followup\_notes.txt. They are accurate.
- Viewed the page images for the Grid, Weaknesses, Approved flow check and Open items sheets and the first Hits page. Text is readable, with no harmful clipping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Grid and counts: 34 source/target cells were scanned (4 data center sources x 4 targets, 6 yard sources x 3 targets); 9 fail, 25 pass. Fails: HQ users to card VLAN and to yard 27 POS; General servers to card VLAN and PCI support; Dev/test to card VLAN and PCI support; Vendor VPN to PCI support; yard 14 office to yard 14 POS; yard 27 cameras/IoT to yard 27 POS. Guest Wi-Fi is clean at both yards. Run R19 is void and excluded. 91 port lines remain in valid runs: 8 approved, 83 tied to the 8 weaknesses. yd27-reg04 was powered off, so its silence proves nothing; the rules expose it as part of the HQ leak.
   - The work **agrees**
2. Approved hits (8): HQ to pcijump01 443 (BF-01); General servers and Dev/test to pcilog01 6514 (BF-05); Vendor VPN to pcijump01 443 (BF-07); office to POS controller 8443 (BF-10) and to label printer 9100 (BF-09) in both yards.
   - The work **agrees**
3. Critical: yard 27 cameras/IoT to yd27-posctl on all ports, YD27-FG60 policy 15 (NVR-OVERLAY-RTN, service ALL). It chains: Vendor VPN (untrusted) can reach the yard 27 recorder on 22/443 through PIT-FG01 policy 44 and YD27-FG60 policy 10, the recorder still has its factory login and gives root, and Emeka reached the controller from it. Fix: delete policy 15; BF-12 is opened by the controller under policy 11 and the firewall is stateful. Also change the recorder login. The vendor leg comes from the rules, not from a live test.
   - The work **agrees**
4. High: HQ users to yard 27 registers, PIN pads, controller and printer on 135/445/3389/5900 (11 of 12 hosts answered, 55 port lines including closed ones). Needs both PIT-FG01 policy 41 (NET-YARDS-ALL covers POS VLANs) and YD27-FG60 policy 6 (dst all, three interfaces). Fix: policy 6 to OFFICE / YD27-OFFICE-NET as in yard 14, and policy 41 destination to GRP-YARD-OFFICE. Yard 14 is protected only by its own firewall.
   - The work **agrees**
5. High: Dev/test to pit-paydb01 1433 open, 1434 closed, PIT-FG01 policy 88, temporary rule CHG0041877 due out after 3/28/26, sitting above deny policy 61. Delete 88. High: General servers to pit-payapp01 22, PIT-FG01 policy 47, source is the whole subnet but BF-03 covers only pit-erp01; change source to H-pit-erp01.
   - The work **agrees**
6. High: Vendor VPN to pit-pcijump01 3389 and 5985 open, 5986 closed, PIT-FG01 policy 72 uses SG-REMOTE-ADMIN where BF-07 allows only 443; it sidesteps the MFA portal. Change the service on policy 72 to HTTPS; do not edit the group, policy 46 uses it. High: yard 14 office to yd14-posctl 445, YD14-FG60 policy 7; remove SMB and keep TCP-8443 for BF-10 (the promo sign drive will stop, warn Yard Ops).
   - The work **agrees**
7. Medium: General servers and Dev/test to pit-pcilog01 9200 (no login needed), PIT-FG01 policy 55 uses SG-LOG where BF-05 allows UDP 514 and TCP 6514. Change the service on policy 55 to SYSLOG and SYSLOG-TLS; do not edit SG-LOG, policies 15 and 20 use it.
   - The work **agrees**
8. Low: HQ users to pit-tokens01 8444 answers closed (reset), so PIT-FG01 policy 35 still passes traffic for BF-11, retired 2025-11-14. Delete or disable policy 35.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
