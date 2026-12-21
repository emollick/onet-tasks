# Build the Milton plant firewall configuration

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › everyday assignment for O\*NET task 21773

> **O\*NET task:** Develop or install software, such as firewalls and data encryption programs, to protect sensitive information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the configuration for a mailing company's new plant firewall, the matching changes at its main site, and a short install sheet for the technicians. |
|:---|:---|
| Employer (invented) | White Deer Statement & Mail, Inc., Mifflinburg, PA |
| To hand over | Two FortiGate CLI scripts (text) and a Word install sheet |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Silvia Olson <solson@whitedeerstatement.com>  
> **Date:** Tuesday, November 17, 2026, 8:12 AM  
> **Subject:** Milton firewall config, need it Friday
>
> Milton's circuit comes up Monday and Sean installs the new FortiGate (wds-mil-fw01) on Tuesday, December 1, 6 to 9 PM. I need the config from you by end of day Friday so I can read it before it goes to change control.
>
> Send me three files:
>
> 1. **wds-mil-fw01.txt**: the full CLI script for the new box, from factory default to finished. Sean loads it over the console.
> 2. **wds-mfb-fw01_milton.txt**: the CLI additions for the Mifflinburg firewall, so the tunnel and the Milton traffic work from this end. That box is live. Add what Milton needs and leave the rest alone.
> 3. **Install sheet**, Word, two pages at most. Sean will be at the Milton rack and Henry will load the Mifflinburg side, on the phone with each other. Give them the order of work, the checks to run with the result they should see, and how to back out each side.
>
> Build what's approved on the flow list and nothing else. The list is final. Follow the build standard, rev 3. Use vault placeholders for every secret.
>
> Attached:
>
> - Milton_network_plan.xlsx: Henry's plan, with VLANs, hosts, ports and vault entries
> - Milton_flow_list_final.xlsx
> - ITS-014_Firewall_Build_Standard_r3.docx
> - wds-mfb-fw01_show_2026-11-16.conf: running config from Mifflinburg, the sections that matter here
> - wds-mil-fw01_factory_show.conf: what Sean pulled off the new box after the firmware update
> - RVF-118204_service_confirmation.pdf: the Milton circuit
> - AIS_network_needs_2026-11-09.eml: what the inserter vendor needs
>
> Silvia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AIS\_network\_needs\_2026-11-09.eml](inputs/AIS_network_needs_2026-11-09.eml) · email, 2 KB
- [ITS-014\_Firewall\_Build\_Standard\_r3.docx](inputs/ITS-014_Firewall_Build_Standard_r3.docx) · Word document, 40 KB
- [Milton\_flow\_list\_final.xlsx](inputs/Milton_flow_list_final.xlsx) · Excel workbook, 9 KB
- [Milton\_network\_plan.xlsx](inputs/Milton_network_plan.xlsx) · Excel workbook, 12 KB
- [RVF-118204\_service\_confirmation.pdf](inputs/RVF-118204_service_confirmation.pdf) · PDF, 3 KB
- [wds-mfb-fw01\_show\_2026-11-16.conf](inputs/wds-mfb-fw01_show_2026-11-16.conf) · CONF file, 33 KB
- [wds-mil-fw01\_factory\_show.conf](inputs/wds-mil-fw01_factory_show.conf) · CONF file, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Milton\_install\_sheet.docx](output/Milton_install_sheet.docx) · Word document, 40 KB
- [wds-mfb-fw01\_milton.txt](output/wds-mfb-fw01_milton.txt) · text, 19 KB
- [wds-mil-fw01.txt](output/wds-mil-fw01.txt) · text, 41 KB

Milton\_install\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Milton_install_sheet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Milton_install_sheet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Silvia,
>
> The Milton config, the Mifflinburg additions and the two-page install sheet are ready for you to read. They build all 29 approved flows. F-10, F-30 and F-31 are left out.
>
> I had no FortiGate to load these on. I simulated both loads with a script, starting from the factory output and the November 16 running config:
> - Nothing is used before it exists.
> - Every policy matches its line on the flow list.
> - The Mifflinburg back-out returns that config to where it started.
>
> That does not prove FortiOS will accept every line, so the sheet tells Sean and Henry what to do if one fails. The line I'm least sure of is the one that deletes the factory FortiLink interface. If it fails, Sean can carry on, because its ports are shut either way.
>
> **What to know as you read**
> - **Numbering:** Policy numbers follow the flow list. F-08 is policy 108 at Milton, and F-05 is 105 at Milton and 305 at Mifflinburg.
> - **Change to the live box:** One existing object changes. `GRP-VPN-PEERS` gains Milton's address; without it, Mifflinburg would drop the tunnel. Everything else is new, and the new policies are moved above 999.
> - **F-25:** It has a policy only at Mifflinburg. The Milton firewall sends that traffic itself, and policies don't apply to traffic it sends.
> - **SNMP and time:** I added two UDP-only services, because the built-in ones open more than the list allows. The whole-VLAN AD flow (F-01) still uses the Mifflinburg group unchanged.
> - **No SNMP traps from Milton:** Mifflinburg sends them to wds-mon01, but the flow list has no entry for them. Polling works.
> - **Back-out:** Mifflinburg's removal commands are at the end of its file, commented out. Henry makes a separate copy before the window.
>
> **Question for you**
> - Are you comfortable with the AIS laptop reaching our servers? Its web access runs only December 7 through 18. But it sits on PROD, so F-01, F-04 and F-27 also let it reach the domain controllers, job tracking and the patch server whenever it is plugged in. I built it as approved. If you want it held to web and DNS, that takes one more allow and one deny at Milton.
>
> Files are in output/:
> - wds-mil-fw01.txt
> - wds-mfb-fw01_milton.txt
> - Milton_install_sheet.docx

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

- **Nothing**. Both firewall files build exactly the approved connections, follow the company standard and leave the live firewall's other settings alone. The two-page install sheet gives a workable order, checks with expected results, and a way back for each side.
- **Nothing** (counts). Both firewall scripts build every approved connection and none of the refused ones, follow the company standard, and leave the live firewall otherwise untouched. The two-page install sheet gives clear steps, checks and ways back.
- **Nothing**. Both firewall files match the approved list, the network plan and the build standard, with secrets left as placeholders. The two-page install sheet gives clear steps, checks and a way back for each side.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The two firewall scripts build exactly the approved connections, follow the company standard and leave the live Mifflinburg box otherwise untouched. The two-page install sheet gives a clear order of work, checks with expected results and a way back for each side. No mistakes found.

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
| What it does best | Every approved flow is built at both ends with the exact ports, nothing declined slips in, and the live firewall is changed only by careful additions. | Both scripts match the approved flow list and build standard exactly, number policies by flow, and load in an order that should work. | Every approved flow is built at both ends exactly as listed, in a safe load order, with the live firewall barely touched. |
| What holds it back | The install sheet is dense, and there is no separate note to Silvia on choices such as the new UDP-only services. | The install sheet is dense, and some judgment calls sit only in script comments instead of being flagged to Silvia. | The install sheet is dense, and choices such as the new UDP-only services are explained only in script comments, not flagged to Silvia. |
| Why this grade | Both scripts follow the approved list and the build standard closely, load in a sensible order, and protect the live site. The two-page sheet gives clear checks, expected results and back-out steps. Most professionals would miss some of these details. | Every approved connection is built and the declined ones are left out. The live firewall is changed only where needed, with a ready removal script. The two-page sheet gives clear steps, expected results and back-out for both sites. | Both scripts match the approved list, the network plan and the build standard, with no significant errors found. The two-page sheet gives timed steps, expected results and a back-out that avoids restarting the live firewall. Most professionals would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both firewall files build exactly the approved connections, follow the company standard and keep secrets out. The two-page sheet gives clear steps, checks and a way back. The untested-on-hardware limit is stated openly and planned for.
- **Nothing** (counts). Both firewall files build every approved connection and no others, follow the company standard, and barely touch the live box. The two-page install sheet gives order, checks and a way back. Silvia can read it and send it on.
- **Nothing**. Both firewall files match the approved list, the network plan and the company standard. The two-page sheet gives clear steps, checks and a way back. The one uncertain command is flagged, with instructions if it fails.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both firewall files build exactly the 29 approved flows, follow the build standard and leave the live Mifflinburg box otherwise untouched. The two-page install sheet gives a clear order, checks and back-out. No mistakes were found; the files were not loaded on real equipment.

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
| What it does best | Builds exactly the 29 approved flows at both ends to the build standard, changing only one existing object on the live firewall. | Both firewall files build exactly the 29 approved flows to the standard, in load order, with a full tested-on-paper way back for the live box. | Builds exactly the approved flows on both firewalls, changes one existing object on the live box, and gives each side a tested-in-simulation way back. |
| What holds it back | The scripts were never loaded on a real FortiGate, so a few lines, such as deleting the factory FortiLink interface, remain unproven. | It was never loaded on a real FortiGate, and the FortiLink deletion may fail; the message says so and the sheet covers it. | Neither script was loaded on a real FortiGate, so a few lines, such as deleting the FortiLink interface, remain unproven until the window. |
| Why this grade | Both scripts match the approved list and company standard, protect the live site and include a tested way back. The two-page sheet is practical, and the message honestly flags what is untested and one real security question. | The settings match the plan, flow list and standard, and the live firewall is barely touched. The install sheet gives clear checks and back-out steps. It also flags a real access concern about the vendor laptop. | Both scripts match the approved list and the company standard, and avoid the usual traps on the live firewall. The two-page sheet is practical, and the message is honest about what was not tested. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all three configs with a script: both submitted files have balanced config/edit/next/end blocks, and every address, group and service used in a policy exists
- Compared every policy with the final flow list (source, destination, ports, interfaces, NAT, schedule, flow number in the comment): all 29 approved flows are built, and F-10, F-30 and F-31 are absent
- F-25 has a policy only at Mifflinburg, which is right because the Milton firewall sends that traffic itself
- Compared the six inspection profile sections with wds-mfb-fw01: identical, and applied as ITS-014 section 8 asks
- Compared shared objects across the two firewalls: same names and values, apart from GRP-VPN-PEERS, which is meant to differ
- Checked the tunnel settings against ITS-014 section 6 (IKEv2, AES-256-GCM, PRF SHA-384, group 20, 28,800 and 3,600 seconds, DPD, auto-negotiate, one selector pair, blackhole route at 254): they match on both sides
- Checked WAN address, gateway and mask, VLANs, DHCP ranges, leases, reservations, option 66 and NTP against the circuit confirmation and network plan: all match
- Checked base settings, admin trusted hosts, SNMPv3, RADIUS, syslog, local-in policies, SIP helper removal and vault placeholders against the standard: they comply
- Read the Milton load order against the factory output: the policy, DHCP and NTP references are cleared before the interfaces they hold are deleted
- Checked the Mifflinburg file: only GRP-VPN-PEERS is altered, by append, the new policies are moved above 999, and the back-out removes every object added
- Read both pages of the install sheet: two pages, legible, with addresses, ports, phone number, expected results and back-out steps that agree with the configs and the plan
- Checked the claims in message.md (29 flows, one changed object, no SNMP traps, AIS laptop reach through F-01, F-04 and F-27): they hold against the files
- Not tested: no FortiGate was available, so FortiOS acceptance of each line was judged by reading only

Inspector 2:

- Compared the flow list with the policies: all 29 approved flows are at the right end or ends. F-10, F-30 and F-31 are absent. Sources, destinations, ports and flow comments match.
- Loaded both scripts in my own parser on top of the factory output and the 11/16 running config: every object used is defined first, and every block closes.
- Checked every host address in the Milton script against Henry's Hosts sheet: all match. VLANs, gateways, DHCP ranges, leases, options and reservations also match the plan.
- Checked wan1 address, mask and gateway against RVF-118204: correct.
- Compared the inspection profiles, VoIP settings and SG-AD-CLIENT with wds-mfb-fw01: identical.
- Checked the tunnel against ITS-014 section 6: IKEv2, AES-256-GCM, PRF SHA-384, DH 20, both lifetimes, DPD, selectors, static and blackhole routes are right and mirrored on both boxes.
- Checked the Mifflinburg order after load: 301 to 332 sit above 999. GRP-VPN-PEERS keeps the DR peer and gains Milton. Routes 4 and 5 are unused today.
- Ran the Mifflinburg back-out lines in the parser: the config returns to the 11/16 state with no leftovers.
- Checked admin access, trusted hosts, local-in policies, source addresses, logging, SNMP, NTP, unused ports and SIP helper removal against the standard: they comply.
- Checked policy names against the 35-character limit, and both files for stray characters, real secrets and the number of vault placeholders: no problems.
- Read both install sheet pages: two pages, legible, and the order, checks, expected results and back-out agree with the scripts.
- Checked the message's claims on flow count, the one changed object, SNMP traps and AIS laptop reach: all true. I had no FortiGate, so device acceptance of each line is untested, as the message also says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Milton addressing: wan1 static 203.0.113.42/30, gateway 203.0.113.41, no allowaccess (circuit PDF). internal1 is taken out of the factory hard switch (after deleting factory policy 1 and the DHCP scope on 'internal') and carries tagged VLANs 10, 20, 30, 40, 50, 60, 99 as SERVERS, OFFICE, PROD, VOICE, FACILITY, GUEST, MGMT, each with the .1 address in the plan. Unused ports (wan2, internal2-6, a, b) are down and the factory DHCP scopes and 192.168.1.99 are gone.
   - The work **agrees**
2. Tunnel: VPN-MFB at Milton to 198.51.100.18 and VPN-MIL at Mifflinburg to 203.0.113.42, with matching IKEv2, phase 1 aes256gcm-prfsha384, DH 20, 28800 s; phase 2 aes256gcm, PFS DH 20, 3600 s, auto-negotiate, DPD on idle; one selector pair 10.30.0.0/16 to 10.20.0.0/16. This is standard rev 3 section 6, not the older AES256-SHA256/DH 14 settings of VPN-DR. Each side has a static route to the far /16 plus a blackhole at distance 254. Both use &lt;&lt;VAULT:VPN-PSK-MFB-MIL>>.
   - The work **agrees**
3. Flows: 32 lines, 29 approved. F-10 and F-30 (declined) and F-31 (withdrawn) must not be built. 21 approved flows cross the tunnel and are filtered at both ends (F-01 to F-05, F-13 to F-18, F-20 to F-28, F-32); 8 are Milton-only (F-06 to F-09, F-11, F-12, F-19, F-29). F-25 comes from the Milton firewall itself, so only Mifflinburg needs a forwarding policy for it.
   - The work **agrees**
4. Mifflinburg additions: VPN-MIL phase 1 and 2, two routes, Milton address objects, policies numbered 300-399 that are moved above policy 999 DENY-ALL-LOG (new policies land below it otherwise), and HOST-PEER-MIL 203.0.113.42 appended to GRP-VPN-PEERS. Without the last one local-in policy 99 on wan1 drops IKE started from Milton. Existing objects such as GRP-DCS, SG-AD-CLIENT and HOST-wds-mes01 are reused, and nothing existing is removed or overwritten.
   - The work **agrees**
5. Temporary access: F-29 lets 10.30.30.50 reach the internet on TCP 80/443 under a one-time schedule from 12/7/2026 00:00 to 12/18/2026 23:59, with the web browsing profiles.
   - The work **agrees**
6. Firewall-originated traffic at Milton (syslog to 10.20.10.45 UDP 514 local6, RADIUS to 10.20.10.13, NTP to 10.20.10.11 and .12, SNMP) uses source 10.30.99.1, so it matches the tunnel selectors and the Mifflinburg policies. The firewall's own DNS stays on FortiGuard over TLS.
   - The work **agrees**
7. DHCP at Milton: OFFICE .50-.200, 8 days (691200 s), reservations 10.30.20.51 (6C:2B:59:A1:4E:07) and 10.30.20.52 (6C:2B:59:A1:4E:3B); PROD .101-.130, 8 days; VOICE .50-.150, 1 day, option 66 https://10.20.40.10/prov and NTP from the two DCs; GUEST 192.168.61.50-.250, 4 hours, DNS 9.9.9.9 and 149.112.112.112. None on SERVERS, FACILITY or MGMT.
   - The work **agrees**
8. Milton hardening: the eight WDS inspection profiles are recreated from the Mifflinburg export and applied by traffic class per section 8; admin GUI on 10443 from 10.20.99.0/24 and 10.30.99.0/24 only; local-in policies allow only IKE and ESP from 198.51.100.18 on wan1; session-helper 13 deleted and kernel-helper-based VoIP mode set; NAT only on internet policies; DENY-ALL-LOG last; all secrets as vault placeholders.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
