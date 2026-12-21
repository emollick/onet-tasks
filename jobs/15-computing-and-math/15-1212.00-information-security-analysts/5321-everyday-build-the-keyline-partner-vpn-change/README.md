# Build the Keyline partner VPN change

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5321

> **O\*NET task:** Encrypt data transmissions and erect firewalls to conceal confidential information as it is being transmitted and to keep out tainted digital transfers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the firewall change script for a new encrypted tunnel to a billing vendor, and complete the vendor's VPN parameter sheet so both ends match. |
|:---|:---|
| Employer (invented) | Tinker Creek Motor Freight, Inc., Roanoke, VA |
| To hand over | Cisco ASA change script (.txt) and completed partner VPN parameter sheet (.xlsx) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CHG0049377 | Keyline Document Services: new site-to-site VPN, Roanoke edge**
>
> | | |
> |---|---|
> | Opened by | Keoni Lane, Network Security (keoni.lane@tinkercreekmf.com) |
> | Assigned to | Network Security, firewall engineering |
> | Opened | Fri 2026-12-11 08:50 |
> | Window | Thu 2026-12-17, 22:00 to 23:59 ET |
> | Related | RITM0091847 |
>
> Morning! This one's the Keyline tunnel. They're the outfit in Johnson City taking over night bill entry for Helen Snyder's group in January, and everything's approved, so it just needs building.
>
> Two things please:
>
> 1. **The change script** for rke-edge-fw01, as a .txt: `CHG0049377_rke-edge-fw01_KEYLINE.txt`. Tunnel, NAT, routes, firewall rules, the lot. Kwame Hunter's on call that night and he'll be pasting it in a section at a time, so it has to run in order as written, with the checks and the backout in there. Section 6 of the standard has the layout.
> 2. **Keyline's parameter sheet**, our half filled in, same .xlsx. It goes straight back to Victoria Fontenot over there and she builds her Palo Alto from it, so the two ends need to mirror.
>
> What's attached:
>
> - `rke-edge-fw01_running-config_2026-12-09.txt`, Wednesday's backup. Nothing's changed on the box since and nothing else is going in before your window.
> - `NET-STD-014_Partner_VPN_Standard.docx`
> - `partner_nat_register.xlsx`. Pick the block per the standard. I'll mark it taken when I see which one you used, so no need to send that back.
> - `RITM0091847_connectivity_request.pdf`, the approved flows
> - `Keyline_VPN_parameter_sheet.xlsx`, with Victoria's half done
>
> For our contact on the sheet put Kwame, 540-555-0126. He and Victoria will do the key over the phone that night.
>
> I'd like both by end of day Monday so Tamika Lawson has them for Tuesday's change board. Then we're in before the holiday freeze starts on the 19th and can all go eat cookies.
>
> Thanks!  
> Keoni

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Keyline\_VPN\_parameter\_sheet.xlsx](inputs/Keyline_VPN_parameter_sheet.xlsx) · Excel workbook, 8 KB
- [NET-STD-014\_Partner\_VPN\_Standard.docx](inputs/NET-STD-014_Partner_VPN_Standard.docx) · Word document, 39 KB
- [RITM0091847\_connectivity\_request.pdf](inputs/RITM0091847_connectivity_request.pdf) · PDF, 4 KB
- [partner\_nat\_register.xlsx](inputs/partner_nat_register.xlsx) · Excel workbook, 10 KB
- [rke-edge-fw01\_running-config\_2026-12-09.txt](inputs/rke-edge-fw01_running-config_2026-12-09.txt) · text, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0049377\_rke-edge-fw01\_KEYLINE.txt](output/CHG0049377_rke-edge-fw01_KEYLINE.txt) · text, 19 KB
- [Keyline\_VPN\_parameter\_sheet.xlsx](output/Keyline_VPN_parameter_sheet.xlsx) · Excel workbook, 9 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keoni,
>
> The change script and our half of Keyline's parameter sheet are both done, ready for Tamika and Tuesday's board.
>
> **For the NAT register:** I used **172.31.240.208/28**, the lowest block marked Free, and crypto map entry 80.
>
> | NAT address | Our host |
> |---|---|
> | 172.31.240.209 | SRV-IMGVIEW |
> | 172.31.240.210 | SRV-IBMI-PROD |
> | 172.31.240.211 | SRV-IMGEXP01 |
> | 172.31.240.212 | SRV-B2B-SFTP |
> | 172.31.240.213 | SRV-NMS01 |
>
> - **Crypto:** Keyline supports everything in the preferred column, so no CISO exception is needed.
> - **Flows:** The script builds request lines 1, 2, 3, 5 and 6. Line 4, the file share, was withdrawn, so it isn't built.
> - **Keyline's sheet:** It shows only our NAT addresses and public peer IP, and I left Victoria's entries as they were. The script has real internal addresses, so keep that one in house.
>
> **How it was checked:** I had no ASA to run it on. I checked it offline against a model of Wednesday's config:
> - The rules land above the deny lines.
> - Each approved flow matches its rule, NAT and route.
> - The backout returns the config to exactly where it started.
>
> That doesn't prove the ASA accepts every command, so have a second engineer read it before Thursday.
>
> **Before Thursday:**
> 1. **Author line:** It's blank in the script header. Please fill it in.
> 2. **Key:** Kwame edits only block 3.3, replacing `<PSK>` on both lines. If he pastes it unedited, the firewall takes the text `<PSK>` as the key.
> 3. **Testing:** Victoria needs a workstation and a login on KDSBATCH2 that night, because three of the five flows start on her side. The sheet asks for both. Kwame needs to be able to ping from SRV-NMS01.
>
> **Before January 4:** Keyline's clerks will reach the image viewer and the IBM i at .209 and .210. If those certificates are checked by name, Keyline will need DNS or hosts entries for them. The request doesn't mention this, so it's worth asking Jorge and Tuan.
>
> Files are in output/:
> - CHG0049377_rke-edge-fw01_KEYLINE.txt
> - Keyline_VPN_parameter_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script and partner sheet agree with each other, the approved request, the company standard and the current firewall setup. Checks and backout are complete. The blank author line is only a comment and affects nothing.
- **Nothing** (counts). The script follows the company standard, matches the approved connections and the firewall's current setup, and includes checks and an undo section. The partner's sheet mirrors it. The blank author line is only a comment and affects nothing.
- **Nothing**. The script matches the approved request, company standard and current firewall settings, with sound checks and a full undo. The partner's sheet mirrors it. The blank author line is only a comment and affects nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The script's header leaves the author as a blank line and does not point it out. The company standard requires the author's name there and says nothing but the key should need filling in. It is only a comment, so the firewall build is unaffected. *(missing)*

The verdict: The firewall script and the partner's sheet match each other, the approved request and the company standard, with sound checks and a full backout. The only fault is a blank author line in the script's header, which needs a name but does not affect the build.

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
| What it does best | The script runs in safe order, with exact rule positions, expected results at each step, live tests for every flow, and a complete backout. | The script can be pasted in order, with expected results at each step, correct rule positions, a live test for every flow and a safe backout. | Every address, rule position and encryption setting matches the standard and the live config, and each paste block says what output to expect. |
| What holds it back | The author line in the script header is left blank and nobody is told, though the standard requires a name. | The author line in the script header is left blank and not flagged, though the company standard asks for a name there. | The author line is left blank without comment, though the standard requires a name and allows only the key to be filled in. |
| Why this grade | Address block, rule positions, encryption settings and approved flows all match the source files, and the partner's sheet mirrors the script. The on-call engineer gets clear checks and a clean undo. Only a blank author line is missing. | The address block, translations, rules and encryption settings all match the standard and the approved request, and both ends mirror. The on-call engineer gets clearer checks and backout than most would write. Only a blank author line is missing. | The on-call engineer could paste this in order and the partner could build a matching end. It avoids the planted traps, tests every approved flow and backs out cleanly. The only slip is a blank author name. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Addresses, encryption settings, rules, checks and backout match the request, company standard and existing firewall setup, and the partner's sheet mirrors them. The blank author name is only a comment and does not affect the firewall.
- **Nothing** (counts). The firewall script follows the company standard and the approved connections, and the partner's sheet matches it. The blank author name is only a comment, is openly flagged, and changes nothing the engineer does.
- **Nothing**. The script follows the company standard, uses the right addresses and approved connections, and includes checks and a backout. The partner's sheet matches it. The blank author name is only a comment, already pointed out, and changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change script's header leaves the author's name blank, though the company standard requires it. The covering message says so and asks for it to be filled in. It is a comment line, so the firewall is unaffected. *(missing)*

The verdict: The firewall script and the partner's sheet match each other, follow the company standard, and build only the approved connections, with sound checks and a full backout. The only flaw is a blank author name in the script header, which the message points out.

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
| What it does best | The script runs safely in order, with exact expected results, a live check for every approved flow, and a precise backout that leaves other partners alone. | The script runs in order, with correct addresses, rule positions and crypto settings, expected results at each step, and a backout that removes only what was added. | The script runs in order, with exact rule positions, expected results for every check, a test for each approved flow and a clean backout. |
| What holds it back | The author line in the script header is blank, so someone must fill it in before the change board sees it. | The author line the company standard requires is left blank, and the script has not been run on a real firewall, which the message admits. | The author line in the script header is blank, and the commands were never run on a real firewall, which the message admits. |
| Why this grade | Addresses, encryption settings, rule positions and partner sheet all match the standard and each other. The on-call engineer gets clear checks and a clean way back. Only a blank author line needs fixing, and the message says so. | Both files are ready to use and agree with each other. The script avoids the traps in the source files, guides the on-call engineer step by step, and tests every approved connection. Only a blank author line needs filling. | Both files are correct, follow the company standard and match each other. The on-call engineer gets clear step-by-step checks and a safe way back. Most professionals would leave more slips; here only a name is missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- NAT block: 172.31.240.208/28 is the lowest block marked Free (Held and in-use blocks skipped). Pass.
- NAT order: IMGVIEW .209, IBMI-PROD .210, IMGEXP01 .211, B2B-SFTP .212, NMS01 .213 follows first appearance in the request, with withdrawn line 4 left out. Pass.
- Overlap: 192.168.214.0/26 and .77/32 are clear of every range in the register, and .77 sits outside the /26, so two networks, ACL lines and routes are needed and present. Pass.
- Crypto map: the highest entry in use on rke-edge is 70, so 80 is right. IKE policy 10, proposal ESP-AES256-GCM, PFS 20, 3600 s with no data limit and DPD 10/2 match the standard. Pass.
- Rule positions: counted ACL lines in the config. Outside CLEANUP remark is line 16 and inside GENERAL EGRESS remark is line 19, so the new rules land above the denies. Pass.
- Firewall rules: each approved flow (1, 2, 3, 5, 6) has one rule with the right ports, real host addresses, starting interface and 'log'. Line 4 is not built. Pass.
- Pre-checks: searched the 9 December config for all eight 'names are free' strings and got zero matches, as the script expects. Pass.
- Backout: compared added and removed lines by script. Every ACL, NAT, route, crypto map and object line added is removed, and the order respects dependencies. Existing SRV objects stay. Pass.
- Syntax and submode flow: read every command against ASA 9.20 usage, including packet-tracer 'decrypted', ping tcp, clear conn and clear configure. No fault found. Not run on a device.
- Parameter sheet: compared cell by cell with the original. Keyline's entries are unchanged, all needed customer cells are filled, proxy IDs mirror the crypto ACL, and no real internal address appears in the file. Pass.
- Page images of the sheet: all text is readable with no clipping or overlap. Pass.
- Message: the NAT table, flow list, checks and handover notes agree with the files. Pass.
- Script header against section 6 of the standard: every required item is present except the author.

Inspector 2:

- NAT block: 172.31.240.208/28 is the lowest block marked Free in the register. Host order .209 to .213 follows first appearance in the request, with withdrawn SRV-IMGFS02 left out. Correct.
- Crypto map number: 80 is the next ten above 70, the highest in use on rke-edge. Retired 30 is not reused. Correct.
- Overlap: compared both Keyline networks with every range in the register by code. No overlap.
- Crypto settings: IKE policy 10, ESP-AES256-GCM, PFS 20, lifetimes, no data limit and DPD match the preferred column of NET-STD-014. Keyline supports all of them.
- Flows: approved lines 1, 2, 3, 5 and 6 each have one logged rule in the right interface ACL, with the right hosts and ports. Withdrawn line 4 is not built.
- Rule positions: inserted the new lines into Wednesday's ACLs by code. They land at outside 16-19 and inside 19-21, above the next section remark and the deny lines. The EXPECT line numbers are right.
- Pre-checks: searched the 2026-12-09 config for all eight patterns. Zero matches, as the script expects. The config has six crypto map entries, as stated.
- NAT and routes: five NAT lines use the correct real interfaces (b2b for SRV-B2B-SFTP), and there are two host/subnet routes to 198.51.100.1. They match the pattern of the existing partners.
- Backout: each added ACL, NAT, route, crypto map, object and group line has a matching removal. The ACLs return exactly to the original in simulation. Dependencies are removed in a workable order and shared objects are kept.
- Script syntax and submodes: read against ASA 9.20 usage and the existing config, not run on a device. No faulty command found.
- Parameter sheet: compared cell by cell with the original. Keyline's entries are unchanged and all required customer cells are filled. Values, proxy IDs and Traffic tab mirror the script, and no real internal address or key is shown.
- Page images: both sheet pages are readable, with no clipped or overlapping text.
- Message: the NAT table, flow list, crypto statement and disclosed limits (no ASA test, blank author line) agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NAT block is 172.31.240.208/28, the lowest block marked Free in the register (.48 and .144 are Held). Hosts map in request order: SRV-IMGVIEW 10.12.20.40 to .209, SRV-IBMI-PROD 10.12.8.10 to .210, SRV-IMGEXP01 10.12.20.52 to .211, SRV-B2B-SFTP 10.12.60.15 to .212, SRV-NMS01 10.12.4.21 to .213. SRV-IMGFS02 (withdrawn line 4) gets nothing. Five twice-NAT rules; SRV-B2B-SFTP uses (b2b,outside), the rest (inside,outside). Only SRV-IMGVIEW and SRV-IMGEXP01 need new real-address objects.
   - The work **agrees**
2. Crypto map entry is OUTSIDE\_MAP 80, next ten above the highest on rke-edge (70); 30 is retired. Peer 203.0.113.86; our gateway on the sheet is 198.51.100.10 (the active outside address, not standby .11).
   - The work **agrees**
3. Keyline supports every preferred setting, so no exception: IKEv2, AES-256-GCM with no separate integrity, PRF SHA-384, DH 20, 86,400 s; ESP AES-256-GCM, PFS group 20, 3,600 s, no data limit; DPD 10/2. Reuses existing IKEv2 policy 10 and proposal ESP-AES256-GCM. Key appears only as the &lt;PSK> placeholder.
   - The work **agrees**
4. Two selector pairs, mirrored as two proxy IDs, protocol any: 192.168.214.0/26 to 172.31.240.208/28 and 192.168.214.77/32 to 172.31.240.208/28. The crypto ACL source is the NAT block, not real addresses.
   - The work **agrees**
5. Outside ACL gets three permits with real host addresses and log: 192.168.214.0/26 to 10.12.20.40 TCP 443; 192.168.214.0/26 to 10.12.8.10 TCP 992, 9470, 9475, 9476; 192.168.214.77 to 10.12.60.15 TCP 22. Inserted from line 16 (remark first), above the CLEANUP remark and deny. No TCP 445, 449 or 23.
   - The work **agrees**
6. Inside ACL gets two permits with log: 10.12.20.52 to 192.168.214.77 TCP 10022 and 10.12.4.21 to 192.168.214.77 ICMP echo. Inserted from line 19, above the GENERAL EGRESS remark and the RFC1918 deny; appended at the end they would never match. The b2b ACL needs no change because Keyline starts that flow.
   - The work **agrees**
7. Two static routes on outside via 198.51.100.1 (192.168.214.0/26 and 192.168.214.77/32), because 192.168.0.0/16 otherwise routes inside. 203.0.113.86 is added to PARTNER-PEERS so the control-plane ACL admits IKE.
   - The work **agrees**
8. The sheet returned to Keyline shows NAT addresses only. Traffic tab has five flows: the /26 to .209 TCP 443; the /26 to .210 TCP 992, 9470, 9475, 9476; .211 to 192.168.214.77 TCP 10022; 192.168.214.77 to .212 TCP 22; .213 to 192.168.214.77 ICMP echo. Contact is Kwame Hunter, 540-555-0126.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
