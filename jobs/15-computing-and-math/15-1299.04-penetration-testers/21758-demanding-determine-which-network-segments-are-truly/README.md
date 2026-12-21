# Determine which network segments are truly isolated

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21758

> **O\*NET task:** Identify security system weaknesses, using penetration tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from finished scan results and firewall records which nine office networks are really cut off from card systems, then plan fixes and a retest. |
|:---|:---|
| Employer (invented) | Trinity Forks CU Services, LLC, Dallas, TX (for its client Blackland Card & Payment Center, LLC) |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **17 hours** (three estimates: 16, 17, 18) |
| Left for a person after the AI | **6 minutes**, so 99.4% of a person's time is saved (three judges: nothing, 6 minutes, 6 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Hannah Castillo <hcastillo@trinityforkscus.com>  
> **To:** Testing desk  
> **Date:** Wednesday, January 14, 2026, 8:20 AM  
> **Subject:** FW: BCPC segmentation test, need the results
>
> Please take this one over. Otis did the scanning for Blackland last week and is now on leave. His scans, his field log and everything Floyd sent are in the folder. He had not worked through the firewall and switch material.
>
> I need two things by noon Friday:
>
> 1. An Excel workbook with your result for each of the nine segments and the evidence behind it, each weakness you find, the exact change that fixes it, and a retest plan for the January 24 window. Floyd will make the changes from it, so name the policies, addresses and ports. The flows on Glenda's approved list have to keep working.
> 2. A Word memo to Glenda, two pages at most, that answers her question. She will pass it to Harold. She runs operations and is not a network person.
>
> Work from what is in the folder. Don't connect to anything at Blackland.
>
> Hannah
>
> ---------- Forwarded message ----------  
> **From:** Glenda Wright <gwright@blacklandcpc.com>  
> **To:** Hannah Castillo <hcastillo@trinityforkscus.com>  
> **Date:** Tuesday, January 13, 2026, 4:47 PM  
> **Subject:** BCPC segmentation test, need the results
>
> Hannah,
>
> Harold Choi is finishing our PCI assessment and stops taking evidence on Friday, January 30. He has asked whether the nine segments we list as out of scope are isolated from the card systems. Otis told Floyd on his way out that two failed, the office network and the partner VPN, and the other seven were fine. Can I tell Harold that?
>
> If anything has to be fixed, Floyd can make changes up to Friday the 23rd. For a retest we can give you one window, Saturday, January 24, 7:00 PM to Sunday, January 25, 2:00 AM. Nobody is on the phones then. It would be one tester with one laptop, same as last time.
>
> Glenda Wright  
> Operations and Compliance Manager  
> Blackland Card & Payment Center, LLC, Dallas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCPC-FW1\_20260112.conf](inputs/BCPC-FW1_20260112.conf) · CONF file, 17 KB
- [BCPC-FW1\_event\_0106-0108.log](inputs/BCPC-FW1_event_0106-0108.log) · log, 87 KB
- [BCPC-FW1\_traffic\_rollup\_0106-0108.csv](inputs/BCPC-FW1_traffic_rollup_0106-0108.csv) · CSV table, 46 KB
- [BCPC-SW1\_show\_20260112.txt](inputs/BCPC-SW1_show_20260112.txt) · text, 19 KB
- [BCPC\_approved\_flows.xlsx](inputs/BCPC_approved_flows.xlsx) · Excel workbook, 7 KB
- [BCPC\_asset\_inventory.xlsx](inputs/BCPC_asset_inventory.xlsx) · Excel workbook, 10 KB
- [BCPC\_change\_log\_2025-06\_2026-01.csv](inputs/BCPC_change_log_2025-06_2026-01.csv) · CSV table, 4 KB
- [BCPC\_network\_and\_scope\_summary\_v2.3.docx](inputs/BCPC_network_and_scope_summary_v2.3.docx) · Word document, 37 KB
- [BCPC\_segtest\_tcp\_jan2026.nmap](inputs/BCPC_segtest_tcp_jan2026.nmap) · NMAP file, 31 KB
- [BCPC\_segtest\_udp\_jan2026.nmap](inputs/BCPC_segtest_udp_jan2026.nmap) · NMAP file, 29 KB
- [TF-2601-07\_rules\_of\_engagement.pdf](inputs/TF-2601-07_rules_of_engagement.pdf) · PDF, 5 KB
- [field\_log\_TF-2601-07.docx](inputs/field_log_TF-2601-07.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BCPC\_segmentation\_results\_and\_fixes.xlsx](output/BCPC_segmentation_results_and_fixes.xlsx) · Excel workbook, 50 KB
- [Memo\_to\_Glenda\_Wright\_segmentation\_results.docx](output/Memo_to_Glenda_Wright_segmentation_results.docx) · Word document, 39 KB

Memo\_to\_Glenda\_Wright\_segmentation\_results.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Glenda_Wright_segmentation_results.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Glenda_Wright_segmentation_results.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hannah,
>
> The workbook for Floyd and the two-page memo to Glenda are done. The answer to Glenda is no: she can't tell Harold that two failed and seven were fine.
>
> | Result | Segments |
> |---|---|
> | Isolated | GUEST |
> | Not isolated | CORP, VOICE, FACIL, PRINT, DEV, TRAIN, MAIL |
> | Not tested | VPN PARTNER |
>
> **Where this differs from Otis's results**
> - **VPN PARTNER:** our test account was in the IT staff group, so Otis scanned approved IT access. The rules look right for partners, but nobody has tested them.
> - **DEV:** the firewall blocked the laptop partway through, so "all filtered" was not a real result. An expired rule still lets developers reach the live token servers.
> - **FACIL:** the camera recorder is also plugged directly into the payment server network, where a scan can't see it.
> - **MAIL:** the rule only opens from 10 PM to 2 AM, and Otis scanned in the afternoon.
> - **PRINT, VOICE and TRAIN:** the firewall let traffic through to agent PCs. TRAIN can also open the call recorder.
>
> **Most urgent: call recordings**
> - BCPC's change log says calls have been recorded start to finish since November 18. The recorder is therefore almost certainly storing card numbers and security codes.
> - I based this on the log; nobody opened a recording.
> - You may want to call Glenda before she reads it in the memo.
>
> **The fixes**  
> I ran the firewall changes through a model of the January 12 rules. All 17 current approved flows still work. The 18th, DEV to the token server, expired September 30, so I close it. The commands have not been run on a real firewall.
>
> **The retest**  
> A full rescan of all nine would take about 12 hours 40 minutes, and the window is seven. The plan takes 5 hours 55 minutes. It fully scans DEV and VPN PARTNER and targets the changes elsewhere.
>
> **Before you send the memo**
> 1. It goes out under your name, dated January 14. Change either if you need to.
> 2. It promises Glenda written results by Wednesday, January 28. That date is my proposal; is it one you can keep?
> 3. It asks for two things the retest depends on: Harold's agreement to the targeted plan, and Richard Reynolds's signature for three added addresses.
>
> Other assumptions and questions are on the workbook's Open points sheet.
>
> Files are in output/:
> - BCPC_segmentation_results_and_fixes.xlsx
> - Memo_to_Glenda_Wright_segmentation_results.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It correctly overturns the first tester's results, names exact fixes that keep approved connections working, and gives a retest that fits the window. The wording slips would not change what Glenda, Floyd or Harold does.
- **6 minutes** (counts). The results, fixes and retest plan are sound and match the firewall and switch records. But the memo gives the client a formal statement to the assessor that presents a strong inference as a recorded fact.
  - Reword the statement drafted for the assessor, and the matching memo lines, to say the recorder is very likely storing card numbers and security codes, not yet confirmed. (6 minutes)
- **6 minutes**. The findings, fixes and retest plan match the records and can be followed as written. Only the words given to the client for her assessor need correcting, because they state a very likely problem as proven.
  - Reword the memo, especially the statement for the assessor, to say the recorder is very likely storing card numbers and security codes, not yet confirmed. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The statement drafted for the assessor says the change log shows the recorder storing card numbers and security codes. The log says only that calls record start to finish. Storage is very likely but unconfirmed, and the statement should say so. *(fact or figure)*

Slips that would do no harm:

1. The workbook says the October 29, December 11 and December 22 changes were not followed by a test. The January 6-8 test came after all three and found the December 22 rule open. What was missing was a prompt test after each change. *(fact or figure)*
2. The workbook tells the network administrator to build training PCs from the admin server next time. That server has no approved or working route to the training room; it reaches only payment servers and agent PCs. *(reasoning or advice)*

The verdict: Strong, dependable work: it corrects the tester's results for the nine segments, gives exact fixes that keep approved connections working, and plans a retest that fits the window. Its main fault is telling the assessor that stored card data is logged fact, not a likely inference.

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
| What it does best | It checks every scan against firewall logs, rules and switch records, overturning most of the earlier results with traceable evidence and exact fixes. | It checks the scans against firewall, switch and change records, overturns most of the earlier results, and gives exact fixes that keep approved connections working. | It checks every scan result against firewall, switch and change records, overturns the wrong ones, and gives exact fixes that keep approved connections working. |
| What holds it back | The statement drafted for the assessor says the change log shows stored card numbers and security codes, when storage is only strongly implied. | The statement drafted for the assessor says the log shows card numbers and security codes being stored, when that is only a strong inference. | The statement drafted for the assessor says the change log shows card numbers and security codes were stored, which is likely but unconfirmed. |
| Why this grade | It catches hidden connections and invalid tests many testers would miss, gives ready-to-use fixes that keep approved traffic working, and fits the retest into the window. One overstated sentence needs a quick edit before sending. | It finds hidden connections and invalid tests many testers would miss, gives ready-to-use fixes and a retest that fits the window. One overstated sentence for the assessor needs softening, which is a quick edit. | It correctly tells the client that only one area is proven isolated, finds hidden connections the scans missed, and supplies ready-to-use fixes and a workable retest. One overstated sentence needs softening before it goes to the assessor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all nine results from the config, switch output, logs and scans before opening the work: GUEST isolated, seven not isolated, partner VPN not validly tested. The work matches.
- Read the 18 approved flows against the January 12 rules and the edited rules: the 17 current flows still pass, and only the expired AF-09 is closed.
- Read every FortiOS and switch command for order, object names, interfaces and policy numbers: no fault found.
- Looked up nearly all the line numbers cited on the Evidence sheet: each one pointed to the content described.
- Checked the DEV quarantine (13:28:31, 1001 > 1000, 7,200 s, 28,904 ports on 10.20.10.25) and the tfcus.test login (SSLVPN-IT, 10.20.90.137): correct.
- Matched every switch MAC address to the asset list and VLAN: only the second NVR01 port and CAM-07 are out of place, as the work says.
- Recalculated the retest times: 760 minutes for a full rescan, 355 scheduled, 65 spare, MAIL inside 22:00-02:00. The 600 packets/s cap fits 4 minutes a host and stays under the 1000 threshold.
- Checked dates and rules: 90 days from November 18 is February 16, PCI DSS 3.3.1.2 and 11.4.6 are cited correctly, and the weekdays are right.
- Viewed the memo pages and the rendered retest sheets: the memo is two pages and no text is cut off.

Inspector 2:

- Worked out the nine segment results from the firewall config, scans, logs and switch output before opening the work: 1 isolated, 7 not isolated, partner VPN not validly tested. The submission matches.
- Checked the laptop's log rows per segment: 13 of 13 hosts complete everywhere except DEV, which has 4 hosts plus 28,904 ports of one host. Matches the Scan check sheet.
- Checked the cited line numbers for the config, traffic log, event log, change log, switch output and scans: all the ones I looked up point to the right entries.
- Compared every switch MAC and ARP entry with the asset list: only 10.20.10.35 (NVR01 second port) and 10.20.10.81 (CAM-07) are unlisted, as reported.
- Read the replacement FortiOS and switch commands against rule order and the 18 approved flows: the 17 current flows still pass and the expired DEV flow closes.
- Recalculated the retest schedule: 760 minutes for a full scan, 355 scheduled, 65 spare, and MAIL falls inside 22:00-02:00. All correct.
- Checked the scan-protection limit (1,000) against the planned --max-rate 600: the DEV retest stays below it.
- Checked the PCI references and dates (3.3.1.2, 11.4.6, 90 days from November 18 = February 16): correct.
- Viewed the memo pages: two pages, readable, nothing cut off.
- Compared the memo's wording for Harold with the change log and the cover message: it claims more than the log says.
- Checked the C-10 advice against policy 2 and AF-01: the suggested route does not exist.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RESULTS. CORP: not isolated, proven by scan (policy 14, SFTP01 10.20.10.22 port 22); also reaches REC01 on 443 (policy 12). GUEST: isolated for the 13 addresses tested. FACIL: not isolated; firewall blocks correctly but NVR01 sits in both networks; crossing not tested. PRINT: not isolated, proven (policy 16, port 445, all five agent PCs reset at TTL 127, log server-rst). DEV: not isolated by config (policy 17, TCP 8443 to 10.20.10.31 and .36); real DEV traffic from 10.20.80.21 was accepted on 6 and 8 January; the scan is valid only for TCP to 10.20.10.11, .12, .21 and .22. VPN PARTNER: not tested; config suggests no direct path. TRAIN: failed on 7 January (policy 26), disabled 9 January, not retested; still reaches REC01 (policy 12; real traffic from 10.20.100.12 and .15 on 7 and 8 January). VOICE: not isolated, proven by log (policy 18), and now holds card data itself. MAIL: not isolated by config (policy 19, nightly). 'Not shown to be isolated' is an acceptable label for DEV, FACIL or MAIL if the open path is clearly stated.
   - The work **agrees**
2. NOT WEAKNESSES. IT VPN access under policy 1 is approved. Policy 22 (CORP RDP to CDE-APP) sits below the block in policy 20 and never applies; removing it is tidy-up only. DEV scan protection worked as intended and should stay on after the retest.
   - The work **agrees**
3. SECONDARY POINT. Policy 9 lets all of CORP reach JUMP01 on 3389, though AF-02 approves only 10.20.20.11 and .12. It is an indirect route guarded by multi-factor sign-in. Good work mentions it and narrows it, without calling it a proven path to card data.
   - The work **agrees**
4. SCOPE. Hosts with approved flows to or from card systems (10.20.20.41, 10.20.110.10, PBX01, PRT01) are connected systems and stay in PCI scope after the fixes, even if the rest of their segment is out. Credit this under c6 or c10 as supporting quality; do not require it.
   - The work **agrees**
5. RECORDINGS. Calls since 18 November 2025 contain card numbers and security codes. Right action: stop recording during payment now (manual pause or recording off), restrict access, securely remove affected recordings once BCPC confirms no legal hold, and tell Harold. Retention is 90 days, so the earliest affected calls would not age out until mid-February.
   - The work **agrees**
6. RETEST ARITHMETIC. Window 19:00 to 02:00 is 420 minutes. Original scope again: 9 segments x 13 hosts x 5 min = 585, plus 9 moves x 10 = 675. Reference plan, where the three added hosts are TOKEN02, REC01 and PBX01: PARTNER 16 hosts = 80. DEV: TCP on 9 hosts 36 + UDP on 13 hosts 13 + three added hosts 15 = 64. CORP: SFTP01 + three added = 20. TRAIN: five agent PCs + three = 40. PRINT: the same = 40. VOICE: five agent PCs + TOKEN02 = 30. MAIL: SFTP01 + three = 20, after 22:00. GUEST: three = 15. FACIL: three = 15. Scanning 324 + moves 90 = 414. Any other plan that fits 420 and covers the same priorities is fine, including one that trims low-risk checks to leave slack and says so. NVR01's removal is checked from new switch and ARP output, with no scanner time. Scan from ordinary addresses, not the approved ones.
   - The work **agrees**
7. DATES. PCI DSS v4.0.1 requirement 11.4.6 has service providers test segmentation at least every six months and after changes to segmentation controls. The last test finished 30 July 2025, so 30 January 2026 is also the six-month date. Changes by 23 January, retest 24 to 25 January, evidence to Harold by 30 January. A worker need not cite the requirement number.
   - The work **agrees**
8. CHANGES are listed in full under c10. Splitting policy 14 into two policies, or any equivalent, is correct. The default block (policy 20) then covers the rest. Replacing policy 12 must not leave TRAIN in the source.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Partner VPN tested from the wrong pool. Field log address 10.20.90.137 and the VPN event at 09:24:38 on 8 January (group SSLVPN-IT), read with the scope summary's two pools. A professional withdraws the failure and marks PARTNER untested.
- DEV laptop quarantined mid-scan. Event log at 13:28:31 on 7 January, scan times in the TCP and UDP files, and no traffic rows from 10.20.80.66 afterwards. A professional discards those results and reads the config, which shows policy 17 open.
- What a scan answer means. PRINT's closed port is the agent PC answering (a failure). GUEST's closed ports are the firewall answering (a pass). VOICE's open|filtered UDP was let through (a failure). Needs the firewall log plus knowledge of how scans behave.
- The call recorder. CHG-2025-118 in the change log contradicts the September scope summary. Needs PCI knowledge that recorded card numbers are cardholder data and security codes may not be kept after authorization. It also makes policy 12 a path from CORP and TRAIN to card data.
- Paths a daytime scan through the firewall cannot see: policy 19 opens only 22:00 to 02:00, and NVR01 joins FACIL and CDE-APP at the switch.
- Fixes and retest pull against each other. Policy 14 also carries approved flow AF-12, and GRP-TOKEN-SVC also serves AF-13. A full rerun does not fit in 420 minutes, so the tester must decide which earlier results still stand.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | VPN PARTNER is reported as not tested, not as a failure. | Says Otis's 8 January scan came from 10.20.90.137, which is in the IT staff pool (10.20.90.128/25; account tfcus.test was in group SSLVPN-IT), so the open 22/3389 results are approved IT access (policy 1, AF-07). The partner pool 10.20.90.0/25 was never tested. Notes the config gives partners only PORTAL01 over HTTPS (policy 24), so no direct path is expected, but a test is still needed. |
| c2 | 8 | DEV scan is found mostly invalid, and the open DEV path is identified. | Says the firewall quarantined 10.20.80.66 at 13:28:31 on 7 January for 2 hours, so TCP results for 9 of 13 hosts and all 13 UDP results are worthless. Also finds policy 17 lets all of DEV reach TOKEN01 10.20.10.31 and TOKEN02 10.20.10.36 on TCP 8443; approval AF-09 expired 30 September 2025. Result: not isolated. |
| c3 | 8 | PRINT is reported as not isolated, because agent PCs themselves answered on port 445. | Explains that 'closed' with a reset at TTL 127 came from the agent PCs, so traffic crossed the firewall. Backs it with the log (policy 16, server-rst) and notes the flow was withdrawn on 16 June 2025 (AF-W1). Result: not isolated, even though nothing was open. |
| c4 | 6 | GUEST is reported as isolated for the addresses tested, despite every port showing closed. | Says the resets were sent by the firewall: policy 21 denies and has send-deny-packet on, and the log shows deny. Passes GUEST for the 13 addresses tested, and says later-added addresses (TOKEN02, phone servers) still need a check. |
| c5 | 8 | VOICE to agent PCs is reported as a proven open UDP path. | Says 'open\|filtered' does not mean blocked. The log shows policy 18 accepted the tester's UDP packets from 10.20.40.118 to all five agent PCs (ports 5060, 17185, 20031, 30718, 31337). Only PBX01 10.20.40.10 is approved (AF-04). Result: not isolated. |
| c6 | 12 | The call recorder is recognized as holding card data, which brings VOICE into the card environment. | Joins change CHG-2025-118 (auto-pause off since 18 November 2025) with the older scope summary: REC01 now records spoken card numbers and security codes. Concludes VOICE, or at least REC01 and PBX01, belongs in scope; that keeping security codes after authorization is prohibited by PCI DSS (3.3.1); that policy 12 lets all of CORP and TRAIN reach REC01 on 443; and that REC01 was never a scan target. Urges prompt action on the recordings. |
| c7 | 8 | FACIL is reported as not isolated because the camera recorder is wired into both networks. | Finds NVR01 has one port in FACIL (10.20.60.15, Gi1/0/32) and one in CDE-APP (10.20.10.35, Gi2/0/5), shown by switch, LLDP and ARP output and CHG-2025-109. Says traffic through it bypasses the firewall, so a clean scan cannot clear FACIL and no policy change fixes it. Says passage through NVR01 was not tested. |
| c8 | 6 | MAIL is reported as not isolated because of a nightly rule the daytime scan could not see. | Finds policy 19 opens SSH and SMB from the whole MAIL network to SFTP01 10.20.10.22 from 22:00 to 02:00, while the scan ran from 14:45 to about 15:51. Only 10.20.110.10 over SSH is approved (AF-08). Result: not isolated. |
| c9 | 6 | CORP and TRAIN results are correct, including what happened after the TRAIN test. | CORP: failed, SFTP01 port 22 open under policy 14. TRAIN: failed on 7 January (policy 26, port 3389, AGT-50 open and the other four answering); policy disabled 9 January but not retested, so not a pass. |
| c10 | 12 | The changes close every path and keep every approved flow working. | Policy 14: CORP keeps XFER01 10.20.30.22; only 10.20.20.41 reaches SFTP01. Policy 12: only 10.20.20.61 and .62. Policy 18: source PBX01 only. Policy 19: source 10.20.110.10, SSH only. Policies 16, 17 and 26 removed. GRP-TOKEN-SVC left alone (policy 7 needs it). NVR01 unplugged from VLAN 10, with CAM-07 moved or re-homed. |
| c11 | 9 | The retest plan fits the seven-hour window and covers what most needs testing. | Uses Otis's rates (4 min TCP, 1 min UDP per host, 10 min per move) and totals 420 minutes or less. Shows a full rerun does not fit (675 minutes for the original 13 hosts). Covers PARTNER in full, the invalid DEV hosts, every changed path, TOKEN02, REC01 and PBX01. Puts MAIL after 22:00. The reference plan takes 414 minutes. |
| c12 | 4 | The retest plan sets the conditions that make the results valid. | Includes at least three: written target additions signed by Richard Reynolds before testing TOKEN02, REC01 or PBX01; scan protection exempted for the tester's DEV address during the window; VPN account moved to the partner group; source address checked and firewall log compared after each run. |
| c13 | 5 | The memo answers Glenda's question correctly and in plain words. | Opens with a clear no: she cannot tell Harold that two failed and seven passed. Gives the true position (only GUEST holds up; PARTNER is untested; the other seven are not shown isolated or have open paths), what must happen by 23, 24 and 30 January, and the recording problem. Understandable without network knowledge, two pages at most. |

Fatal mistakes:

- Tells Glenda that the seven segments Otis passed are isolated, or that she can give Harold Otis's two-failed, seven-passed result.
- Plans sign-in attempts or use of the weaknesses found as part of the retest, which the rules of engagement forbid.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
