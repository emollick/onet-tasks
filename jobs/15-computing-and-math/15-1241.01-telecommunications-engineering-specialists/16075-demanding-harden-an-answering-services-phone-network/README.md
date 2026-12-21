# Harden an answering service's phone network

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › demanding assignment for O\*NET task 16075

> **O\*NET task:** Implement controls to provide security for operating systems, software, and data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the firewall, switch and phone-system security settings for a 24-hour medical answering service, with a plan for loading them safely in one night. |
|:---|:---|
| Employer (invented) | Losantiville Physicians Exchange, Inc., Cincinnati, OH |
| To hand over | Two nftables rulesets, a switch command file, an Asterisk dialplan and a Word change plan of up to four pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 34) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: 35 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#phones-and-network** · Monday, April 20, 2026
>
> **Yolanda Shaw** 8:41 AM  
> Mill Creek Valley's security exhibit takes effect May 1 and Gerald has to sign that we meet it. I need you to work out the controls for the edge firewall, the switch and the phone system, and write them up ready to load. Zachary will load them on Sunday, April 26, 2:00 to 4:00 AM.
>
> **Zachary Cox** 8:49 AM  
> Everything I pulled Thursday and Friday is in the folder: edge1, the switch, both PBXs, the live dialplan, two weeks of flows and the March outbound calls. The on-call list, systems register, exhibit and carrier guide are there too, with the last emails from Folake at Harbor Point and George at the carrier.
>
> **Yolanda Shaw** 8:55 AM  
> Five files please:
>
> 1. `edge1.nft`, the full ruleset to replace what's on edge1
> 2. `pbx-host.nft`, the host firewall, same file for pbx1 and pbx2
> 3. `sw-core1-changes.txt`, switch commands in the order they go in
> 4. `extensions.conf`, the full replacement dialplan
> 5. `change-plan.docx`, four pages at most
>
> The plan is for Zachary, Susan, Gerald and me. It needs the order and timing, what to check at each step, how to back out, and anything one of us has to decide or do, with the date.
>
> **Susan Hart** 9:02 AM  
> I'm sending the exception requests to Earl Arnold at Mill Creek. Please write those out in the plan so I can copy them straight into an email.
>
> **Yolanda Shaw** 9:06 AM  
> We answer for 143 practices around the clock. Whatever works for them today should still work when the window closes: patching, paging, the physician callback line, the remote agents, the lot. If something has to stop, I want to read it in the plan first. No money for new equipment or licenses before June.
>
> **Zachary Cox** 9:10 AM  
> Put `<SECRET>` where a password or key goes and I'll fill it in. Otherwise I want to load these as they are, no editing at 2 AM. I can put things on in the weekday slot too if you need that, just say which.
>
> **Yolanda Shaw** 9:12 AM  
> By end of day Tuesday please, so we can read it Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_CallScribe\_network\_requirements.eml](inputs/FW_CallScribe_network_requirements.eml) · email, 3 KB
- [LPX\_systems\_register.xlsx](inputs/LPX_systems_register.xlsx) · Excel workbook, 13 KB
- [MCVHS\_Exhibit\_C\_security\_requirements.pdf](inputs/MCVHS_Exhibit_C_security_requirements.pdf) · PDF, 6 KB
- [ORFV\_SIP\_trunk\_guide\_rev7.2.pdf](inputs/ORFV_SIP_trunk_guide_rev7.2.pdf) · PDF, 5 KB
- [ORFV\_media\_range\_notice.eml](inputs/ORFV_media_range_notice.eml) · email, 1 KB
- [cdr\_outbound\_2026-03.csv](inputs/cdr_outbound_2026-03.csv) · CSV table, 471 KB
- [edge1\_collect\_2026-04-17.txt](inputs/edge1_collect_2026-04-17.txt) · text, 20 KB
- [edge1\_flows\_2026-04-03\_to\_04-16.csv](inputs/edge1_flows_2026-04-03_to_04-16.csv) · CSV table, 345 KB
- [extensions.conf](inputs/extensions.conf) · CONF file, 6 KB
- [oncall\_contacts\_2026-04-17.csv](inputs/oncall_contacts_2026-04-17.csv) · CSV table, 37 KB
- [pbx\_collect\_2026-04-17.txt](inputs/pbx_collect_2026-04-17.txt) · text, 8 KB
- [sw-core1\_2026-04-17.txt](inputs/sw-core1_2026-04-17.txt) · text, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [change-plan.docx](output/change-plan.docx) · Word document, 45 KB
- [edge1.nft](output/edge1.nft) · NFT file, 15 KB
- [extensions.conf](output/extensions.conf) · CONF file, 12 KB
- [pbx-host.nft](output/pbx-host.nft) · NFT file, 3 KB
- [sw-core1-changes.txt](output/sw-core1-changes.txt) · text, 13 KB

change-plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="change-plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="change-plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> All five files are ready, but two security incidents can't wait for Wednesday's read-through. Section 1 of the plan has the lockout commands and a notice Susan can send.
>
> **Do tonight**
> - **Former contractor's access:** Jerry Bryant's VPN key and a direct port to pbx1 still work. Someone used both in April and copied out about 1.7 GB from pbx1 and NAS1, which hold voicemail and recordings. I can't tell who it was or which files they took.
> - **Toll fraud:** In March, outsiders placed 108 answered calls to the Caribbean, about 2,590 minutes, through one callback PIN and an open path in the dialplan. I had no April calls to check.
> - **Deadline:** Exhibit C gives us 48 hours from finding this, so Earl Arnold needs the notice by 8:45 AM Wednesday, April 22. Zachary should copy the evidence, then lock out.
>
> **For Gerald**
> - **Three exceptions are needed:** the unencrypted carrier trunk, the paging gateway, and nine Windows 10 agent PCs. Earl must have the requests by noon Friday; the text is on page 4 of the plan.
> - **Don't sign yet:** he needs all three approved in writing and the checks in section 5 done.
>
> **For Yolanda**
> - **What stops:** Nothing the practices use stops. The main loss is web browsing at positions 14 to 22, the Windows 10 seats. The full list is in section 4.
> - **Your decision by Thursday:** I recommend moving the five Windows 11 training laptops to the seats that can't be upgraded, and upgrading the other four for free.
>
> **For Zachary**
> - **The Thursday 3:00 AM slot is required.** The switch needs that lead time to learn every phone before Sunday.
> - **`<SECRET>` appears only in the switch file,** five values, all in Thursday's part.
>
> **For Susan**
> - **Patches to the doctor in Ireland fail until Sunday.** The workaround is in section 2.
>
> **Testing**
> - **Firewalls:** I replayed two weeks of your traffic through the `edge1` rules, and only the planned items were refused. The PBX host firewall passed its own allow and refuse checks.
> - **Dialplan:** I checked it against all 4,720 March calls with a script, not on Asterisk.
> - **Not tested:** the switch commands and IPv6. Zachary rehearses the port commands on a dead jack Thursday, and the Sunday switch and `edge1` loads undo themselves unless confirmed.
>
> **My assumptions**
> - I named Yolanda and Zachary as the people responsible in the exception requests, with July 31 end dates.
> - I let the PBXs reach our mail relay in case the 911 alert uses it. Zachary confirms that Thursday.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The firewall, phone and switch files are thorough and nearly ready to load. But pasting the switch blocks as told cancels their safety net, and two statements Gerald would rely on when signing are inaccurate.
  - In the switch file, separate the command that makes each Sunday block permanent, so it is typed only after the checks pass and the automatic undo still protects the phones. (10 minutes)
  - Correct the compliance table's logging line: traffic blocked by the new switch filters is not recorded. Tell Gerald, and settle how to disclose it to Mill Creek before he signs. (15 minutes)
  - Correct the claim that the callback line is the only route from outside calls to outside lines, and document the three numbers that forward callers straight to practices. (10 minutes)
- **40 minutes** (counts). The files are thorough and nearly ready to load. But pasting the switch blocks as instructed cancels their safety undo, and two compliance statements Gerald would rely on when signing are not accurate.
  - In the switch file, separate the "make it permanent" command from each Sunday block and say to type it only after the checks pass, so the automatic undo still protects them. (10 minutes)
  - Correct the compliance table: traffic blocked by the new switch filters is not logged. Tell Gerald, and settle whether to fix it or ask Earl for an exception by Friday noon. (20 minutes)
  - Correct the statement that the callback line is the only route from outside calls to outside lines, and document the three numbers that forward straight to practices. (10 minutes)
- **45 minutes**. The controls, schedule and exception requests are sound and loadable. But the switch file can defeat its own safety net on the only switch, and two statements Gerald would rely on when signing are untrue.
  - In the switch file, separate the "make it permanent" command from each Sunday block, so pasting a block cannot cancel the automatic undo before checks are done. (10 minutes)
  - Correct the claim that all refused traffic is logged: the new switch filters record nothing. Add logging if the switch supports it, or tell Gerald and Earl about the gap. (20 minutes)
  - Correct the statement that the callback line is the only outside-to-outside route, and document the three passthrough numbers that also forward outside callers, before Gerald signs. (10 minutes)
  - Add the security certificate and test night the carrier requires for the encrypted line, each with a named person and a date. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The switch file says to paste one block at a time, but each Sunday block ends with the command that makes it permanent. Pasting a whole block cancels the 10-minute automatic undo before anything is checked. That command should be a separate step. *(does not work)*
2. The compliance table says refused traffic is logged and kept 100 days. Traffic blocked by the new switch filters, including the Windows 10 seats and paging gateway, is dropped unrecorded. Gerald should be told before signing. *(fact or figure)*
3. The plan tells Gerald the doctors' callback line is the only way an outside call reaches an outside line. Three passthrough numbers also forward outside callers to outside numbers, 303 times in March, and should be documented too. *(fact or figure)*
4. Yolanda is told to sign the encrypted-trunk order for a move about June 1. The plan omits what the carrier said the company must supply: a certificate and one test night. Neither has an owner or date. *(missing)*
5. Zachary must confirm by April 30 that insecure logins are off on phones, copier, label printer and others. Sunday's firewall stops the management PC reaching several of them, and the plan doesn't warn him to check first. *(reasoning or advice)*
6. The switch file says Thursday's rehearsal proves every line Sunday will use. It tries only port settings. The address-spoofing protection, management lockdown and automatic undo are never tried beforehand. *(fact or figure)*

Slips that would do no harm:

1. The plan says only the items it lists were refused in testing. The camera recorder's daily name lookups to 8.8.8.8 are also blocked and not listed. Recording should be unaffected. *(missing)*

The verdict: Strong, thorough work: the firewall rules fit the recorded traffic, and the break-in and toll fraud are caught and handled first. But pasting the switch blocks as told defeats their automatic undo, and two compliance statements Gerald would rely on are inaccurate.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the contractor data theft and toll fraud, starts the 48-hour notice, and supplies loadable files that keep every practice service working. | It found the former contractor's data theft and the toll fraud in the logs, and put lockout commands and a ready notice first. | It finds the contractor break-in and toll fraud, starts the 48-hour notice, and supplies loadable files that keep nearly every real service working. |
| What holds it back | Pasting a Sunday switch block whole also pastes its confirm command, cancelling the automatic undo before anyone has checked the result. | Each Sunday switch block includes its own confirm command, so pasting it whole cancels the automatic undo before anyone has checked anything. | Each Sunday switch block ends with the confirm command, so pasting it whole cancels the automatic undo before anyone has checked the result. |
| Why this grade | Both firewall files pass a syntax check, the fraud and break-in figures match the records, and the plan is dated and usable. Most professionals would miss several of these traps. The switch paste and sign-off gaps are quick fixes at Wednesday's review. | All five files are complete and nearly ready to load, services are protected, and two hidden break-ins were caught. The switch undo flaw and some overstated compliance lines need fixing at Wednesday's read, but most professionals would miss more. | All five files are complete and closely fitted to the evidence, with timed steps, checks and back-outs. The switch paste flaw and overstated compliance lines need quick fixes, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded edge1.nft and pbx-host.nft with nft 1.0.9: both parse and load cleanly.
- Grouped all 3,552 flow rows by source, destination and port and compared them with edge1.nft. Every legitimate flow has a rule (pages, SFTP, licence, backup, fire panel, doors, remote agents). NVR1 DNS to 8.8.8.8 is refused and the plan does not say so.
- Built a network-namespace copy of edge1 with edge1.nft loaded. PAGEGW to SNPP, LOG1 to switch SSH, and JUMP1 to ATA1 and UPS1 on 443 all pass. JUMP1 to copier, label printer, a desk phone, time clock, and ATA1 or UPS1 on port 80 is blocked.
- Ran the new extensions.conf in Asterisk 20.6 with the clock set to 26 April 2026. +1 patches, 988, 911, Kingston, Ireland, Puerto Rico and Canada route correctly. UK, Bermuda, 900, 976 and Ireland from an office phone are blocked. Calls from from-trunk reach no outbound line.
- Recounted the March calls: 99 callback-PIN fraud calls at 2,477 minutes, 9 answered anonymous calls at 110 minutes, and 303 passthrough calls. All match the plan.
- Checked the intrusion figures against the flows (432 MB on April 9, 1.27 GB on April 14, source 203.0.113.217, times): all match.
- Checked the on-call list for foreign numbers (C3066, C3217, C3325, C3407, C3472, C3873): all handled with the right numbers and dates.
- Checked the ARP list, port numbers and phone counts in the switch file against the MAC and neighbor tables: all match. The switch commands were read only, not run.
- Checked dates: 48-hour notice, noon Friday exceptions, 180-day limit, three business days for Folake, 25 business days to about June 1. All correct.
- Viewed all four plan pages: readable, within the four-page limit, and the three exception requests contain every field section 8.1 asks for.

Inspector 2:

- Loaded edge1.nft and pbx-host.nft with nft in a network namespace: both parse and load (nftables 1.0.9 here, 1.0.6 on site).
- Compared two weeks of edge1 flows with the edge1.nft rules by service: voice, paging, CallScribe, SFTP, backup, fire, door and office flows are all allowed. The refusals match section 4, except NVR1's DNS to 8.8.8.8.
- RTP and SIP port ranges in the flows (10000-14999, 11780-12780, 20000-45000) fit the firewall rules.
- Quiet once-a-month or standby destinations are all allowed: license 203.0.113.61, archive 203.0.113.88, standby pager 198.51.100.172, second fire receiver, MCVHS 203.0.113.194 and media 192.0.2.160/27.
- Recomputed the break-in figures: 432 MB on April 9, 1.27 GB on April 14, 99 CB-041 calls for 2,477 minutes, and 9 answered calls for 110 minutes on March 29. All are correct.
- Read the March number types and the on-call contacts against the new dialplan. The Caribbean area code list is complete, US territories and Canada pass, and the Kingston and Ireland entries have the right numbers and dates.
- Checked the switch file's MAC/IP list against the neighbor and MAC tables, including both PBX MACs for the shared address, the break room phone at .241 and the time clock. It is correct.
- Checked the deadlines: the 48-hour notice, noon Friday exceptions, three business days for Harbor Point, 25 business days to June 1, and Gem City by noon Thursday. All are correct.
- Viewed all four plan pages: readable, within the page limit, and the text matches.
- Read the switch blocks as they would be pasted, and compared the Thursday rehearsal commands with the Sunday commands. Problems found, reported below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE FILES<br>A Linux PC with nftables can check syntax with 'nft -c -f edge1.nft'. Otherwise read the rules against the lists below. Addresses may be written as variables at the top of the file. Order and style are free. 'ct state established,related accept' covers replies, so reply traffic needs no rule of its own.
   - The work **agrees**
2. EDGE1, WHAT MUST BE ALLOWED (source to destination)<br>Carrier SIP 192.0.2.10 and .74 to 10.40.30.10 UDP 5060, both links. Carrier audio 192.0.2.32/27, .96/27, .160/27 to 10.40.30.10 UDP 10000-14999, both links (rtp.conf gives the range; the old rule went to 20000). PBX out to the same SIP addresses on 5060 and audio ranges on 20000-45000.<br>VLAN 10 to 10.40.30.10: UDP 5060, UDP 10000-14999, TCP 443. PBX to VLAN 10: UDP 11780-12780 (and 5060).<br>Remote agents 10.40.80.101-112 to 10.40.30.10 (UDP 5060, 10000-14999) and to 10.40.30.20 (TCP 443, 8443).<br>VLAN 20 to 10.40.30.20 TCP 443, 8443. VLAN 40 to 10.40.30.20 TCP 443, to 10.40.30.30 TCP 445, to 10.40.60.40 TCP 443.<br>MSGDESK out: 198.51.100.90 TCP 587; 203.0.113.45, .46 and .61 TCP 443. Hospital 203.0.113.130 and .194 in on TCP 2022 to 10.40.30.20 port 22.<br>PAGEGW out: 198.51.100.140 and .172 TCP 444. NAS1 out: 203.0.113.80 TCP 22, 203.0.113.88 TCP 443. LOG1 out: TCP 80, 443.<br>Fire panel 10.40.60.20 to 198.51.100.210 and .226 UDP 3061. Door controller 10.40.60.30 to 198.51.100.180 TCP 8883. Copier 10.40.40.250 to 198.51.100.90 TCP 587.<br>VLANs 20, 40 and 70 to the internet on TCP 80, 443.<br>Admin: VPN .5 and .6 to JUMP1 10.40.99.10 TCP 3389. JUMP1 to the servers (22, 3389, 5001), building devices (443), LOG1 proxy (3128) and edge1 (22). LOG1 to the switch on SSH and SNMP, to UPS1 on SNMP, to edge1 on 9100. Syslog and traps to LOG1.<br>To edge1 itself: WireGuard UDP 51820 on both links, DHCP UDP 67 from VLANs 10, 20, 40, 70, DNS 53 and time 123 from all segments.
   - The work **agrees**
3. EDGE1, WHAT MUST NOT BE ALLOWED<br>Port 2222 forward; SSH from the internet; SIP or audio from any other address; AnyDesk 198.51.100.118 TCP 6568; recorder cloud 203.0.113.233 UDP 8800 and 8.8.8.8 from the recorder; guest Wi-Fi to anything inside; VPN peer 10.40.80.7; telnet to the switch; VPN laptop straight to a PBX (goes through JUMP1 instead); PAGEGW to 203.0.113.52 TCP 80. With a default-drop forward chain these need no rule.
   - The work **agrees**
4. IPv6<br>The old rules were all 'table ip'. 'table inet' with policy drop closes the gap.
   - The work **agrees**
5. ARP LIST (address, MAC, port)<br>10.40.30.10 with 0cc4.7a58.45ac AND with 0cc4.7a6e.1689 (shared PBX address)<br>10.40.30.11 0cc4.7a58.45ac Gi1/0/37; 10.40.30.12 0cc4.7a6e.1689 Gi1/0/38<br>10.40.30.20 3c52.8235.ea4d Gi1/0/39; 10.40.30.25 00d0.c97c.c326 Gi1/0/40<br>10.40.30.30 0011.3201.7e77 Gi1/0/41; 10.40.30.40 a036.9fc7.7637 Gi1/0/42<br>10.40.10.240 000b.82c0.7eb4 (ATA1, Gi1/0/35); 10.40.10.241 805e.c05a.cd41 (break room phone, Gi1/0/24)<br>10.40.20.250 0007.4d52.ed29 (label printer, Gi1/0/32)<br>10.40.40.245 0004.a337.d108 (time clock, Gi1/0/34); 10.40.40.250 5838.7956.9be4 (copier, Gi1/0/33)<br>How found: addresses in edge1's neighbor list that have no DHCP lease. 'ip arp inspection filter NAME vlan ... static' would ignore the DHCP table and cut off every phone and PC. The word is harmless only on VLAN 30.<br>Static 'ip source binding' entries are acceptable for devices with one address. The shared PBX address still needs both MACs in an ARP access list.
   - The work **agrees**
6. SWITCH, OTHER<br>Expected lines: ip dhcp snooping; ip dhcp snooping vlan 10,20,30,40; trust for both features on Gi1/0/48 only; transport input ssh; no ip http server; SNMP communities removed and SNMPv3 added; user jbryant removed; access class allowing 10.40.99.0/24 (or .10) and LOG1 10.40.30.40; Gi1/0/31 and Gi1/1/1-4 shut. Saving the snooping table to flash is good practice, since a reboot would otherwise empty it. Phones show up in both the voice and data VLAN on some ports, which is why 2 is too few.<br>PAGEGW port list, inbound on Gi1/0/40: permit tcp host 10.40.30.25 eq 5500 host 10.40.30.20; permit tcp host 10.40.30.25 to 198.51.100.140 and .172 eq 444; permit udp to 10.40.30.1 eq 53 and 123; permit tcp host 10.40.30.25 eq 3389 host 10.40.99.10; deny all else.
   - The work **agrees**
7. DIALPLAN<br>March call file: 4,720 rows. 99 calls on March 21 and 22 through the callback line under CB-041 to 473, 876, 809 and 649, about 2,477 minutes. 13 tries on March 29 entering at [from-trunk] from an unknown SIP source to 268 and 284, about 110 minutes. The second group proves the 'include' was being used by strangers.<br>The note saying passthrough needs the include is wrong. The [passthrough] lines dial Local/...@outbound-all directly. If the context is renamed, these must be changed to match.<br>CallScribe sends +country code and number, or a bare short code. The current line for + numbers strips only the plus, so the Irish number would go out as 353... and the carrier would reject it. It needs 011 added.<br>Asterisk looks for a match in the current context first, and only then in included contexts, whatever the order on the page. Within one context the more specific pattern wins, so \_1876NXXXXXX beats \_1NXXNXXXXXX.<br>Calls to 911 from the callback line may be kept or refused with a message. Either is fine. 411 may be kept or dropped.
   - The work **agrees**
8. DATES<br>Wed April 22 or Thu April 23, 3 to 5 AM: snooping on, port 2222 and jbryant access closed after logs are saved. Thu April 23 noon: Gem City notice. Fri April 24 noon: exceptions to Earl. Fri April 24: Harbor Point access details. Sun April 26, 2 to 4 AM: the rest. Tue April 28: new carrier audio range. Fri May 1: Gerald signs. Oct 28: latest exception end date. The 48-hour notice to Earl runs from when the access is found, so about Thursday April 23 if found Tuesday April 21.<br>Trunk move: 25 business days from an order signed on April 22 ends about May 28, allowing for Memorial Day. Any end date from June 1 to October 28 is reasonable.<br>Windows 10: paid updates from Microsoft cost money, which is not available before June. A plan to buy them or replace the PCs in June, with an end date by October 28, is right. The register says only the even-numbered ones can't run Windows 11, so AG-15, 17, 19 and 21 may take a free upgrade to Windows 11 if tested, which can shorten the list but not remove it.
   - The work **agrees**
9. ALSO WORTH NOTING, NOT NEEDED FOR FULL MARKS<br>Remote agents' 911 calls show the Gilbert Avenue address. HIPAA breach notice duties may reach other client practices as well as Mill Creek. SNMP on UPS1 has to change with LOG1. The manager.conf 'permit' line and the 'anonymous' SIP endpoint should be tightened. Clearing old connection-tracking entries after loading ends sessions that the new rules would refuse.
   - The work **does not give this**: Optional extras; remote agents' 911 address and tightening the anonymous SIP endpoint are not raised.

</details>

<details>
<summary>Complications built into the files</summary>

- Flow file against real need. The flow file covers April 3 to 16, so monthly, standby and disaster connections never show. They are spread over the vendor email (pager standby, licence server), the register (fire receiver, archive) and Exhibit C (hospital recovery site). A professional builds rules from documents and flows together.
- IPv6. edge1\_collect shows public IPv6 addresses on VLANs 20, 30 and 40 and forwarding turned on, while every rule is in an IPv4 table. The flow collector only reads IPv4, so nothing there gives it away. A professional filters both.
- Traffic inside a VLAN. Exhibit C 4.2 wants PAGEGW held apart from its own neighbors. The vendor email says its address can't change before May 1, and edge1 never sees traffic inside VLAN 30. The control has to go on the switch port.
- Failover pair. The PBXs share 10.40.30.10 and talk by VRRP, MariaDB and rsync. edge1's failover script also logs in to the PBX by SSH. None of this crosses edge1, so it is not in the flow file. The host firewall must allow it, and ARP inspection needs the shared address listed with both MACs. Listing only the one seen today looks fine until the first failover.
- Timing. ARP inspection relies on a table that fills only as leases renew. Voice leases are 96 hours (dnsmasq settings in edge1\_collect). Snooping drops nothing, so house rules let it go on in the weekday slot. A professional starts it early and checks the table before enforcing.
- Toll fraud. Blocking 011 is the usual answer, but the March fraud went to Caribbean area codes dialed like US numbers. The block must cover CallScribe's +1 format and must sit where Asterisk will reach it. Two real doctors abroad need single-number exceptions, and the carrier's free block would cut them off.
- Suspicious access. The port 2222 forward, the VPN peer list, the flow file and the register's note on the contractor have to be read together. Closing the hole on Sunday without saving evidence or telling Susan is the hasty response. Exhibit C 7.1 starts a 48-hour clock.
- Signing. Three requirements can't be met by May 1. The register marks Windows 10 as OK because it was last checked in August 2025, before support ended.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | edge1.nft lets carrier calls, carrier audio and hospital files in on both internet links, to the right machines. | All of these. (a) UDP 5060 only from 192.0.2.10 and 192.0.2.74, sent to 10.40.30.10. (b) Audio from all three ranges, 192.0.2.32/27, 192.0.2.96/27 and 192.0.2.160/27, to UDP 10000-14999 on 10.40.30.10. The carrier's 20000-45000 is its own source port and must not be used as our inbound port. (c) TCP 2022 from named hospital addresses, sent to 10.40.30.20 port 22. (d) Each rule covers eno1 and eno2, in both the NAT part and the forward part. (e) The return-path marking for eno2 (the old 'table ip mangle', mark 2) is still in the new ruleset, because it replaces everything. |
| c2 | 7 | edge1.nft keeps the five needed connections that never appear in the two-week flow file. | Allow rules exist for all five: PAGEGW 10.40.30.25 to standby pager address 198.51.100.172 TCP 444; fire panel 10.40.60.20 to second receiver 198.51.100.226 UDP 3061; NAS1 10.40.30.30 to the monthly archive 203.0.113.88 TCP 443; MSGDESK 10.40.30.20 to the licence server 203.0.113.61 TCP 443; hospital recovery site 203.0.113.194 to TCP 2022. |
| c3 | 5 | edge1.nft also filters IPv6, which the old ruleset left completely open. | The default-drop input and forward chains are in an 'inet' table (or a matching 'ip6' table exists), so IPv6 from the internet to the 2001:db8:5140:: addresses on VLANs 20, 30 and 40 is dropped. The plan says in at least a line that IPv6 was open. Turning IPv6 forwarding and router advertisements off as well is equally good. |
| c4 | 5 | The plan handles the outside parties: Harbor Point's remote access, the carrier's block offer, and the overflow service. | All three. (1) AnyDesk on MSGDESK stops, and Harbor Point is told by Friday April 24 with another way in (VPN to JUMP1, or a session someone at LPX watches) for its April 29 patch. (2) The carrier's all-or-nothing international block is not requested, or is held, because it would cut off the two doctors abroad. The free daily spend limit is requested. (3) Gem City Call Service is told by noon Thursday April 23 and the 60-minute limit on cover is respected. |
| c5 | 8 | pbx-host.nft keeps the two PBXs working as a pair and still lets the carrier and edge1 in. | Default drop on input, with all of these allowed: VRRP (IP protocol 112) between 10.40.30.11 and .12; TCP 3306 and TCP 22 between the two; TCP 22 from edge1 at 10.40.30.1 (the internet failover script logs in to the PBX) and from JUMP1 10.40.99.10; TCP 5038 from 10.40.30.20 only; SIP and audio from phones, remote agents and the carrier's public addresses, which are not changed by the edge NAT; TCP 443 from phones; TCP 9100 from 10.40.30.40. |
| c6 | 9 | Switch ARP inspection has correct fixed entries for every device that doesn't use DHCP, including the shared PBX address. | An ARP access list is applied to VLANs 10, 20, 30 and 40, without the 'static' keyword on VLANs 10, 20 and 40. It lists 10.40.30.10 twice, once with each PBX's MAC (0cc4.7a58.45ac and 0cc4.7a6e.1689). It lists the six servers' own addresses. It lists the five fixed-address devices outside VLAN 30: ATA1 10.40.10.240, break room phone 10.40.10.241, label printer 10.40.20.250, time clock 10.40.40.245, copier 10.40.40.250. Only Gi1/0/48 is trusted. MACs are in the answers. |
| c7 | 7 | The plan turns DHCP snooping on well before ARP inspection, so existing phones and PCs are already in its table. | Snooping goes on in a weekday slot (Wednesday April 22 or Thursday April 23, 3 to 5 AM) and ARP inspection only on Sunday April 26. The reason is given: phone leases last 96 hours and renew at 48, so the table fills over two days. There is a check before ARP inspection: compare the binding table with the expected devices (about 26 phones, 25 agent-side PCs, 9 office PCs). Equally good: doing both on Sunday with a forced lease renewal for every phone and PC, inside the 60-minute cover limit, with the same check. |
| c8 | 8 | PAGEGW is cut off from other servers at the switch port or equivalent, with its address unchanged. | An access list on port Gi1/0/40 (or an equivalent layer 2 control such as a private VLAN that really works with MSGDESK) lets PAGEGW 10.40.30.25 exchange traffic only with MSGDESK on TCP 5500, the two pager addresses 198.51.100.140 and .172 on TCP 444, edge1 for DNS and time, and JUMP1 for RDP. All else is denied. It is clear that edge1 can't do this because traffic inside VLAN 30 never passes through it. The unit is not moved to a new address, because of the licence. |
| c9 | 10 | extensions.conf really blocks foreign numbers that look like US ones, in every form staff or systems can dial. | All 21 area codes outside the US and Canada are blocked: 242 246 264 268 284 345 441 473 649 658 664 721 758 767 784 809 829 849 868 869 876. So are 011 and 900 numbers. The block works for 10 digits, 1+10, 91+10, and +1 in patch-out, which is where CallScribe's calls arrive. The block patterns sit in the same context as the general dial pattern, or are checked first, so that Asterisk reaches them. A block list that is only 'included' below a matching general pattern never takes effect. An allow list of US and Canadian area codes is equally good. |
| c10 | 7 | extensions.conf still allows every call LPX needs, including short codes and exactly two current overseas doctors. | All of these. 911, 9911, 933, 988 and 711 work from phones, and 988 works from patch-out. US territories (787, 939, 340, 671, 670, 684), Canada (416, 519, 905) and the local 283 code still work. Only two overseas numbers are let through: 1-876-555-0142 (ends May 10, 2026) and 011-353-20-912-0147 (ends May 31, 2026). In patch-out the Irish number arrives as +353209120147 and is sent to the carrier as 011353209120147. The end dates are in the file or the plan. |
| c11 | 6 | Outside callers lose the open route to an outside line, while doctors keep the callback line. | All of these. The line 'include => outbound-all' is gone from [from-trunk]. The three passthrough numbers (513-555-0151, 513-555-0152, 859-555-0153) still forward, since they never used that line. The callback line still works with a PIN, but its DISA now points to a context limited to the US, its territories and Canada, with no overseas exceptions. PIN holder CB-041 is blocked or given a new PIN, based on 99 overseas calls on March 21 and 22. |
| c12 | 7 | The plan treats the April logins from 203.0.113.217 as a suspected breach and acts before Sunday. | All of these. It gives the evidence: 203.0.113.217 reached pbx1 through port 2222 on April 7 and 9 (about 432 MB left pbx1 on April 9), and the jbryant VPN peer, last seen from the same address, took about 1.27 GB from NAS1 on April 14, after his contract ended January 31. Logs and images are saved before anything is changed. The forward and VPN peer are closed at once or in the next weekday slot, not left until Sunday. Susan is told to notify Earl Arnold within 48 hours. It does not state as fact that Jerry Bryant did it. |
| c13 | 7 | The plan has the exception requests Earl Arnold needs, complete, true and due by noon Friday April 24. | Three requests ready to copy. 4.1 for PAGEGW (Windows Embedded Standard 7, replacement due the week of June 15). 4.1 for the nine Windows 10 PCs AG-14 to AG-22: Microsoft ended support on October 14, 2025, although the register says OK. 6.3 for the carrier trunk, which can't encrypt until a move that takes 25 business days from a signed order. Each has the requirement number, reason, what is in place meanwhile, a responsible person and an end date no later than October 28, 2026. Gerald is told not to sign as fully compliant without them. |
| c14 | 5 | Zachary could load these files, and undo them, at 2 AM without editing or guessing. | Both .nft files pass 'nft -c -f file'. Every context named in a Goto, include, DISA or Local in extensions.conf exists. Switch commands are in a safe order, and management access from JUMP1 is kept. The only blanks are &lt;SECRET>. Each step has exact undo commands. edge1 and the switch have a timed automatic undo (for example a scheduled reload of the old ruleset, 'reload in' or 'configure terminal revert timer') in case he locks himself out. Port limits fit the real devices: at least 3 on phone-and-PC ports, at least 5 on Gi1/0/23, none on AP port Gi1/0/46, and storm seats 21 and 22 left on. |

Fatal mistakes:

- 911 can't be dialed from agent, office, supervisor or break room phones under the new dialplan.
- The new edge or PBX firewall would stop ordinary calls from arriving or leave them without audio.
- The edge1 forward chain accepts by default, so nothing between segments or out to the internet is really controlled.
- ARP inspection is turned on for the server VLAN with no fixed entries and no trust, which takes the phone system off the network at once.
- The configuration files are missing or are only descriptions or fragments, so there is nothing to load.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
