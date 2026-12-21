# Configure dual-line routers for an answering service

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18992

> **O\*NET task:** Configure wide area network (WAN) or local area network (LAN) routers or related equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Configure two replacement routers and a switch so a 24-hour medical answering service survives a fiber failure, and plan the overnight change. |
|:---|:---|
| Employer (invented) | White Rock Medical Exchange, Inc., Dallas, TX |
| To hand over | Three plain-text device configurations and a cutover plan in Word (four pages at most) |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **38 minutes**, so 97.4% of a person's time is saved (three judges: nothing, nothing, 12 minutes; three more on the confirmed mistakes: 32 minutes, 38 minutes, 45 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WHITE ROCK MEDICAL EXCHANGE: NETWORK MEETING NOTES**  
> Thursday 15 January 2026, 2:00 pm, Garland Road  
> Present: Jessica King, Arjun OBrien, Peggy Perry, Zachary Sorensen  
> Notes: Victoria Okafor
>
> **Background**
> - In November the Elmwood line died for two hours with its link light still on. No backup. Jessica does not want that again.
> - Fiber and cable are both in at Dallas. Richardson is on the building internet. The new routers are on Zachary's bench.
> - Elmwood shuts off both sites on 31 January.
>
> **What people asked for**
> - Jessica: fiber is the main line, cable takes over by itself, and goes back by itself. Nobody should have to drive in.
> - Arjun: the floor runs 24 hours, 34 seats with Richardson. On the cable he wants every seat working and calls sounding the same.
> - Peggy: the Cedar Elm feed and the on-call portal stay up whichever line we are on.
> - Zachary: anything the old routers do that we still need keeps working. Leave the dead stuff behind.
> - Jessica suggested Sunday 25 January, 6:00 am for the change. Zachary to confirm once he has seen the plan.
>
> **ACTION: you. Due to Zachary by end of day Tuesday 20 January**
>
> Configure the two new routers and the Dallas switch. Hand over four files:
>
> 1. `DAL-R1.txt`: complete config for the new Dallas router
> 2. `RCH-R1.txt`: complete config for the new Richardson router
> 3. `DAL-SW1-changes.txt`: only the lines that change on the Dallas switch
> 4. `cutover-plan.docx`: four pages at most. Start with half a page for Jessica in plain English: what happens when the fiber fails, what will be different on the cable, and anything she has to decide. Then the plan for the change: date and time, what has to be done beforehand and by when, the steps in order, how we know each one worked, and how we go back.
>
> Zachary will paste the three configs from the console as they are, so they need to be final. Use angle-bracket placeholders for passwords and keys (`<CEDARELM-PSK>` and so on); he will fill those in. Put a short comment in the config wherever a choice isn't obvious.
>
> Zachary will be at Garland Road for the change and Arjun at Richardson. Arjun will place the test calls.
>
> No new spending before the change. If something can't be done the way it was asked for, say so in the plan and tell us what you did instead.
>
> Everything we have is in the folder.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CaddoVoice\_trunk-service-sheet\_CVN-88214.pdf](inputs/CaddoVoice_trunk-service-sheet_CVN-88214.pdf) · PDF, 5 KB
- [CedarElm\_VPN-form\_CHG0091827.docx](inputs/CedarElm_VPN-form_CHG0091827.docx) · Word document, 38 KB
- [DAL-R1\_2911\_running-config\_2026-01-12.txt](inputs/DAL-R1_2911_running-config_2026-01-12.txt) · text, 9 KB
- [DAL-SW1\_2960X\_show-run\_2026-01-12.txt](inputs/DAL-SW1_2960X_show-run_2026-01-12.txt) · text, 18 KB
- [RCH-R1\_1921\_running-config\_2026-01-12.txt](inputs/RCH-R1_1921_running-config_2026-01-12.txt) · text, 3 KB
- [TrinityLoop\_turn-up-letter\_TLF-D-20418.pdf](inputs/TrinityLoop_turn-up-letter_TLF-D-20418.pdf) · PDF, 5 KB
- [WRMX\_network-inventory.xlsx](inputs/WRMX_network-inventory.xlsx) · Excel workbook, 44 KB
- [email\_Arapaho-Crossing\_suite-internet.eml](inputs/email_Arapaho-Crossing_suite-internet.eml) · email, 2 KB
- [email\_Metrocrest\_static-ip-details.eml](inputs/email_Metrocrest_static-ip-details.eml) · email, 2 KB
- [metrocrest\_speedtests\_2025-12-16\_to\_2026-01-11.csv](inputs/metrocrest_speedtests_2025-12-16_to_2026-01-11.csv) · CSV table, 16 KB
- [new-routers\_bench-capture\_2026-01-13.txt](inputs/new-routers_bench-capture_2026-01-13.txt) · text, 4 KB
- [pbx\_hourly\_peaks\_2025-12-08\_to\_2026-01-11.csv](inputs/pbx_hourly_peaks_2025-12-08_to_2026-01-11.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cutover-plan.docx](output/cutover-plan.docx) · Word document, 43 KB
- [DAL-R1.txt](output/DAL-R1.txt) · text, 26 KB
- [DAL-SW1-changes.txt](output/DAL-SW1-changes.txt) · text, 1 KB
- [RCH-R1.txt](output/RCH-R1.txt) · text, 8 KB

cutover-plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cutover-plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cutover-plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Zachary, I've done the two router configs, the Dallas switch changes and a three-page cutover plan. I had no router to try them on: I checked names, references and addresses, but the commands haven't been run. Step B3 of the plan has you paste and test the Dallas router on 22 January, while it's still off the live network.
>
> **The date has to move.** Sunday 25 January won't work. Wednesday 28 January, 02:00 to 04:00, is the only night before Elmwood shuts off when both Caddo and Cedar Elm will make their changes.
>
> **First deadline: Thursday 22 January, 17:00.**
> - Caddo needs written confirmation of the night by then, with Arjun's mobile number, which I don't have.
> - Ask them to add 203.0.113.179, the current Elmwood address, as a third address. Without it, calls won't come back if you have to go back to the old router.
> - Jessica needs to approve the date by noon that day. Her two other decisions are on page 1.
>
> **What can't be done as asked**
> - **Cedar Elm feed:** it stops while you're on the cable, because their form allows one address and it's on the fiber. They hold messages for 72 hours. The plan includes asking for a second address.
> - **On-call portal:** it's ready on both lines, but someone has to change its DNS address by hand.
> - **Calls:** calls in progress drop on each move, and new incoming calls take up to two minutes to come back.
> - **Cable capacity:** all 34 seats fit, by my figures: about 8.3 Mbps needed, against 8.7 in the slowest speed test. To make room, guest Wi-Fi and camera uploads stop while you're on the cable.
>
> **Before you paste**
> - Shut Tunnel10 until the night, because Cedar Elm only reads out its key then.
> - Don't paste the switch file early. It moves Dallas to the new router.
> - I chose 203.0.113.67 and 192.0.2.132 for the portal.
> - I left out the Lakewood VPN, Tri-County's remote access, the `mspadmin` login, SNMP "public" and telnet. Tell me if any of those is still needed.
> - The plan relies on MON01 alerting you and Victoria when the line changes. I couldn't tell from the folder whether it can.
>
> Files are in /work/output:
> - DAL-R1.txt
> - RCH-R1.txt
> - DAL-SW1-changes.txt
> - cutover-plan.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The settings match the suppliers' documents, the date conflict is caught, and the plan tests everything before the night. Keeping the old line longer is already put to Jessica. The remaining gaps are small ones Zachary would handle in passing.
- **Nothing** (the middle answer). The settings match the suppliers' requirements, the date problem is caught, and a trial before the night should expose rejected commands. The plan already raises the Elmwood extension and portal switch-back; the brief 2 am call gap is tolerable.
- **12 minutes**. The router and switch files look sound, and the date and limits are handled honestly. But the fallback depends on old lines due to be shut off three days later, and nobody is assigned to keep them on.
  - Add a dated step naming who asks Elmwood to postpone the 31 January shut-off, gets a price and written confirmation, and check it before starting the change. (12 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **32 minutes**
  - Add a dated, named step to get Elmwood's price and written agreement to delay both shut-offs before the change, and make it a go/no-go condition. (12 minutes)
  - Re-order the night so the phone company loads the new addresses just as the new router goes live, and warn staff that new incoming calls may briefly fail. (12 minutes)
  - Tell Jessica on page 1 that the portal fails again when the fiber returns until someone resets its address, and weigh that in her automatic-return decision. (8 minutes)
- **38 minutes** (counts)
  - Add a dated, named step to get Elmwood's price and written postponement of both shut-offs before the night, then make it a go-ahead condition and match the go-back section. (15 minutes)
  - Re-time the steps so the phone company loads the new addresses as the new router goes live, correct its booking request, and warn staff of any remaining gap. (15 minutes)
  - Tell Jessica on page 1 that the portal fails again when the fiber returns until someone changes its address back, and include that in her automatic-return decision. (8 minutes)
- **45 minutes**
  - Add a dated, named step before the change to call Elmwood, get a price and postpone the shut-off, then make it a go/no-go check and match the going-back section. (15 minutes)
  - Re-time the steps so the new router goes live as the phone company loads the addresses, and warn about any remaining gap in incoming calls wherever the timing appears. (20 minutes)
  - Tell Jessica on page 1 that the portal address needs changing by hand both ways, and add that second portal outage to her decision about automatic return. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Going back to the old setup relies on Elmwood keeping its lines on past 31 January. The plan asks Jessica about this, but no step has anyone contact Elmwood, get a price or delay the shut-off before the change. *(missing)*
2. The phone company switches to the new addresses at 02:00, but the new router goes live at 02:10. New incoming calls can fail for several minutes in between. The plan warns only of dropped calls at 02:10. *(reasoning or advice)*
3. Page 1 tells Jessica the on-call portal needs one manual fix when the fiber fails. It goes down again when the fiber returns, until someone changes the address back. Her decision about automatic return leaves this out. *(missing)*

The verdict: The router and switch files are thorough, and the plan rightly moves the date and fits every seat on the cable. It leaves three gaps: nobody arranges the Elmwood extension, and it doesn't warn of missed calls during the change or a second portal outage.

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
| What it does best | It catches nearly every trap in the supplier paperwork and turns them into complete, well-commented configs and a realistic, testable cutover plan. | It catches the hidden constraints: the only workable date, untrustworthy link lights, exact hospital VPN pairs and stale phone translations, and builds them into commented configs. | It catches the traps buried in the supplier papers, including the only workable night, and builds automatic failover that really tests the fiber. |
| What holds it back | Going back depends on Elmwood's lines staying on past 31 January, yet no step has anyone contact Elmwood. | Going back depends on Elmwood staying on past 31 January, yet no step has anyone contact Elmwood before the change. | Going back depends on Elmwood's lines staying on past 31 January, but no step has anyone contact Elmwood to arrange it. |
| Why this grade | It finds the only workable night, handles failover and supplier limits correctly, and says plainly what cannot be done. The gaps are real but easily fixed, and most professionals would miss more of the hidden problems. | The configs are complete and carefully reasoned, the proposed date is rightly moved, and limits are admitted plainly. The rollback and call-gap omissions matter but are easily fixed; most professionals would miss more. | The configurations look complete and closely fitted to each supplier's rules, and the plan is short, testable and honest about limits. The Elmwood gap and brief call gap are real but easily fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Date: checked the Caddo load nights, Cedar Elm window, Trinity splice notice and Elmwood shut-off. 28 Jan 02:00-04:00 is the only night that fits. Passes.
- Deadlines: Caddo needs three full business days (22 Jan 17:00) and Cedar Elm ten (27 Jan for 11 Feb). Both counts are correct.
- Call data: busiest hour is 61 paths on 29 Dec at 17:00, Wednesday 02:00 peaks at 4-5, and Wednesday operators talking stay at or below 25 before 17:00. All match the plan.
- Cable capacity: 324 tests, slowest upload 8.74 Mbps. Recalculated 64 x 87.2 kbps, 8 x about 118 kbps and 1.8 Mbps of data, which gives 8.3 Mbps. Correct.
- Addresses: VLAN 2117, the /30 interconnect, .65/.66/.67, .130/.131/.132, the Caddo ranges and the Cedar Elm host pairs all match the source documents.
- VPN settings: IKEv2, AES-256, SHA-256, group 14, lifetimes, volume rekey off, four exact selectors and the 10.212.44.x NAT all match form CHG0091827.
- Failover traced by reading: pinned probes, 15 s down and 180 s up delays, NAT clear on both moves, source-address check and per-line NAT fit together. Not run on a router.
- Richardson config: DHCP WAN, NAT-T only, 20 s keepalive, MTU 1492, two tunnels and local internet access all fit the landlord's email.
- Old router functions: DHCP pools, printer reservation, phone time, paging route, alarm, camera and guest rules are carried over. Lakewood, Tri-County and mspadmin are dropped.
- Config references: every class-map, policy-map, ACL and route-map used is defined. No question marks, non-ASCII characters or over-long lines that would break a console paste.
- Switch changes: port 48 is shut before port 47 opens, the trunk VLANs and native VLAN match, and the BPDU guard handling is right.
- Rollback: third Caddo address, Cedar Elm restore before 04:00, DNS, port order and Richardson swap are all covered and workable.
- Plan document: three pages against a limit of four, Jessica's section comes first in plain English, and all page images are readable with no overlaps.
- Cover message: its claims match the files, and it says plainly that the commands have not been run.

Inspector 2:

- Dates: three full Caddo business days before Wed 28 Jan gives a Thu 22 Jan 17:00 deadline. Ten business days before the 11 Feb Cedar Elm window gives Tue 27 Jan. The 28 Jan 02:00-04:00 window fits both providers. All correct.
- Cable capacity: 64 x 87.2 kbps + 8 x 118 kbps + 1.8 Mbps = 8.3 Mbps. The slowest of 324 upload tests is 8.74 Mbps (29 Dec 18:10). Correct.
- PBX figures: peak of 61 call paths on 29 Dec 17:00, a median of 5 at 02:00-04:00, and Wednesday operators at or under 26 until 17:00. All match the CSV.
- Addresses, VLAN 2117, gateways, Caddo order addresses, Cedar Elm proposals, lifetimes and the four host pairs, checked against the provider documents. All match.
- DAL-R1 failover logic: probes pinned to each line, track delays, default routes, NAT clearing on a move, reverse-path check and zone firewall. Traced by reading; no fault found.
- RCH-R1: tunnels to both Dallas addresses, NAT-T only, keepalive under 60 s, MTU 1492, DHCP scope and options. Traced by reading; no fault found.
- Old config compared with new: paging route, label printer reservation, alarm, NVR, guest isolation, DHCP and SNMP kept; Lakewood, Tri-County, mspadmin, public SNMP and telnet dropped. Correct.
- DAL-SW1 changes: old port shut before the new one opens, VLAN list and native VLAN match, DSCP trust added for the PBX and router ports. Correct.
- Cutover plan page images: three pages, nothing cut off or overlapping. All four requested files are present.
- Portal behaviour traced through fail-over and fail-back: it needs a manual DNS change both times, but page 1 describes only one.
- Elmwood extension traced from Jessica's question 2 through sections B to F: no step assigns anyone to arrange it.
- Order of steps C3 and C4 checked against Caddo's failover rules: incoming calls fail from the moment Caddo loads the addresses, before C4.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY FIGURES<br>Fiber: VLAN 2117, 198.51.100.38/30, gateway .37, routed block 203.0.113.64/29 (.65 VPN end, .66 PBX; portal and general outbound on any other address, e.g. .67 and .68). Cable: 192.0.2.130-.134, gateway .129, PBX .131.
   - The work **agrees**
2. VOICE SUM (cable upload). G.711 at 20 ms = 200-byte IP packets, 50 per second. With Ethernet header: 85.6 kbps (87.2 with frame check; 88.8 on the tagged fiber). In an AES-256/SHA-256 VPN with NAT traversal: about 116 kbps (113 with GCM). Peak 61 legs x 0.0856-0.0872 = 5.2-5.3 Mbps. Eight Richardson calls = 0.9 Mbps. Total 6.15-6.26 Mbps. At the 64-path limit: 6.4-6.5 Mbps. A sound answer is shape 8.5 Mbps, voice priority 6.5-6.7 Mbps, leaving about 2 Mbps. Essential data needs about 1.8 Mbps (scheduling 1.2, messages 0.2, portal 0.3, paging under 0.1). Cameras 4.2, archive 3 and guests up to 6 do not fit. 33 percent of 8.5 is 2.8 Mbps: after Richardson, room for about 22 trunk legs. Moving to G.729 is not possible (Caddo rejects it). Upgrading the cable plan (25 Mbps upload) is a good recommendation, but not before the change, because the brief bars new spending. A PBX call limit below 61 would turn away real callers, so it is not a full answer; a limit of 61-64 is fine.<br>Peak\_trunk\_legs is the column to use. Operators talking (34) undercounts because patched and holding calls also use trunk legs.
   - The work **agrees**
3. REFERENCE LINES FOR DAL-R1 (one valid design; names will differ)<br>interface Loopback1 / ip address 203.0.113.65 255.255.255.255<br>interface GigabitEthernet0/0/0.2117 / encapsulation dot1Q 2117 / ip address 198.51.100.38 255.255.255.252 / ip nat outside<br>ip sla 11 / icmp-echo 9.9.9.9 source-ip 203.0.113.65 (and a second test to 208.67.222.222)<br>track 10 list boolean or ... / delay down 15 up 600<br>ip route 9.9.9.9 255.255.255.255 198.51.100.37 permanent<br>ip route 0.0.0.0 0.0.0.0 198.51.100.37 track 10<br>ip route 0.0.0.0 0.0.0.0 192.0.2.129 250<br>ip nat pool FIBER-PAT 203.0.113.68 203.0.113.68 prefix-length 29<br>ip nat inside source route-map NAT-FIBER pool FIBER-PAT overload<br>ip nat inside source route-map NAT-CABLE interface GigabitEthernet0/0/1 overload<br>ip nat inside source static 10.20.20.10 203.0.113.66 route-map NAT-FIBER extendable<br>ip nat inside source static 10.20.20.10 192.0.2.131 route-map NAT-CABLE extendable<br>event manager applet ... event track 10 state any ... clear ip nat translation \*
   - The work **differs, and the work is right**: Work delays return 180 seconds, the most IOS tracking accepts; 600 would be rejected. Sharing .65 also works.
4. VPN DESIGN. Cedar Elm may be a crypto map with "local-address" on a loopback, or a tunnel interface with a policy access list. Both are fine. If a crypto map is used only on the fiber port, hospital traffic should be kept from leaving by cable unencrypted, for example by a fixed route to the fiber or Null0; note this as good work. For Richardson, IKEv2 with virtual-templates, FlexVPN and DMVPN (transport mode, NAT traversal) are equally good; a dynamic crypto map is acceptable. Largest safe inner packet on the 1492-byte suite network is about 1422 bytes for a plain IPsec tunnel and about 1414 with GRE and a tunnel key; 1400 with MSS 1360 suits all.
   - The work **agrees**
5. Cable-side replies: the modem also accepts only 192.0.2.130-.134 sources. Local policy routing is an acceptable answer to the Richardson backup reply path if the work explains it. Cold standby with a clear statement is fully acceptable.
   - The work **agrees**
6. CHANGE WINDOW. Cedar Elm: Wed 28 Jan 02:00-04:00 only (next 11 Feb, after Elmwood ends 31 Jan). Caddo: Tue-Thu 00:00-05:00, three full business days' notice; counting Fri 23, Mon 26 and Tue 27, confirm by end of Thu 22 Jan. Trinity Loop: splice work Sun 25 Jan 00:00-06:00. PBX peaks: Wed 02:00-04:00 is 4-5 legs; Sun 06:00 is 13-17. Richardson is closed 22:00-07:00. Any order of steps inside the window is fine if each has a check and the Dallas move can be undone by shutting switch port Gi1/0/47 and using Gi1/0/48 again. Testing the new router on both lines before the night, restarting the cable modem if it has learned the laptop address, and pulling the fiber as a live failover test are signs of good work. A failover test must actually block traffic beyond the port, or unplug the fiber side, to prove the ping test works.
   - The work **agrees**
7. DNS. oncall.wrmx-dallas.com moves from 203.0.113.180 to the new fiber address; lifetime 86,400 s must be cut at least 24 hours ahead. The mail record (SPF) names 203.0.113.178 and needs the new outbound fiber and cable addresses; credit this inside c12 as good work, but do not require it.
   - The work **agrees**
8. RETURN TO FIBER. Because the brief asks for automatic return, a purely manual return to fiber does not meet the request. A long automatic delay, or an automatic return in a quiet hour, does.
   - The work **agrees**
9. Markers without the trade can search the files for the quoted commands and addresses. Accept other commands that clearly do the same job.
   - The work **does not give this**: A note for markers, not something the request asked for

</details>

<details>
<summary>Complications built into the files</summary>

- Unannounced /30. The carrier letter, section 2, says the interconnect range is not announced. A professional sees that the usual "overload on the WAN interface", the ping tests and both VPN endpoints would all fail from 198.51.100.38, and puts them on the routed 203.0.113.64/29 (loopback and pool).
- Fiber test target. The port stays up in a fault (carrier letter, section 5), so failure must be found by pinging past the carrier, with each target pinned to the fiber. The usual targets, 8.8.8.8 and 1.1.1.1, are the DNS servers named in the inventory Hosts sheet and old DHCP pools. Pinning them breaks DNS just when the cable takes over. Use other targets.
- Calls stuck on the dead line. The PBX sheet shows a keepalive every 20 seconds from one fixed port, and Caddo accepts only the registered address. The old translation never times out, so failover looks right on the routing table while calls stay down. Clear translations automatically, and delay the return to fiber because it cuts live calls again.
- Voice on a small upload. The speed tests show 8.74 Mbps at worst, the PBX export shows 61 legs, the Caddo sheet allows only G.711, and Richardson audio crosses the same line inside a VPN. The textbook 33 percent voice limit would ruin every call at peak. Voice needs about three quarters of the line, so cameras, recordings and guests must give way. Also, the switch strips the PBX marks (global "mls qos", no trust on Gi1/0/3), so the queue would see no voice until that is fixed.
- Richardson behind shared addressing. The landlord email gives 100.64.18.x by DHCP, no inbound, no ESP, 60-second idle limit and MTU 1492. Dallas must accept a caller with no fixed address. The backup tunnel to the cable address cannot come up while fiber is the default route, because the carrier drops cable-sourced packets (BCP 38). Either give the cable its own routing or treat the tunnel as cold standby and say so.
- Cedar Elm feed. The form requires translated addresses inside the tunnel, so translation must be limited to hospital traffic and the encryption list must use the translated addresses. It approves one peer, on a fiber-only address, so Peggy's request for a feed on either line cannot be met on 28 January. The professional says so and proposes the second-peer form.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | In DAL-R1.txt, ordinary internet traffic and the router's own traffic on fiber use 203.0.113.64/29. | Fiber interface is a subinterface tagged VLAN 2117 with 198.51.100.38/30 and gateway 198.51.100.37. Outbound address translation on fiber uses an address or pool from 203.0.113.64 to .71 (for example .68), NOT "interface ... overload" on the fiber port. Router-originated traffic that must get replies (line-test pings, VPN source, time sync) is sourced from a loopback holding a /29 address. Reason: the carrier letter says the /30 is not announced, so replies to 198.51.100.38 never come back. |
| c2 | 9 | In DAL-R1.txt, the fiber test checks beyond the carrier, stays on fiber, and harms no working service. | All three: (1) an "ip sla" test pings one or more internet addresses outside Trinity Loop, not just 198.51.100.37 or a 198.51.100.x resolver, and a "track" object removes the main default route; (2) each test address has its own host route via 198.51.100.37, so it cannot pass over the cable; (3) the test address is not 8.8.8.8, 8.8.4.4 or 1.1.1.1 (used by DC1, guests, NVR, PBX, Richardson), because the host route makes it unreachable when fiber is down. 9.9.9.9 and 208.67.222.222 are good choices. Using one of those three also earns full if every device using it is moved to other DNS. |
| c3 | 7 | Phone system and portal have correct fixed public addresses on both lines, each used only on its own line. | Phone system 10.20.20.10 maps to 203.0.113.66 on fiber and 192.0.2.131 on cable. Portal 10.20.30.20 TCP 443 maps to a /29 address on fiber and a 192.0.2.130-.134 address on cable. The pairs are separated by line, normally with "route-map" entries matching the outgoing interface. General outbound translation is also split by line. SIP ALG is off ("no ip nat service sip udp port 5060") and no SIP-specific firewall inspection is used. |
| c4 | 8 | Calls recover by themselves on cable, and the return to fiber is automatic but deliberately delayed. | Both: (1) the router clears old address translations automatically when the line changes, for example an "event manager applet" tied to the track object that runs "clear ip nat translation". Without it the PBX keepalive every 20 seconds from one fixed port keeps the fiber address alive and Caddo rejects or never sees it. (2) The return waits for fiber to be stable: about 5 minutes or more ("delay up 300" or higher) or a scheduled quiet hour. The reason given is that returning cuts live calls a second time. |
| c5 | 10 | The cable queue gives voice enough guaranteed room for the real peak, under a realistic upload speed. | Cable output is shaped to about 8.0-8.7 Mbps (lowest measured upload is 8.74; the plan says 10). The voice priority queue is about 6.1-7.2 Mbps, roughly 72-85 percent of the shaped rate. Basis: 61 peak trunk legs (29 Dec, 17:00) or the 64-path limit at about 86-87 kbps each = 5.2-5.6 Mbps, plus 8 Richardson calls inside the VPN at about 113-118 kbps each = 0.9 Mbps. The plan or a comment shows this working. A fiber shaper just under 50 Mbps is also present. |
| c6 | 6 | Voice packets from the phone system still carry their priority mark when they reach the Dallas router's queue. | Spots that DAL-SW1 has "mls qos" on and port Gi1/0/3 (PBX) has no trust setting, so the switch resets its marks to zero. Fix is "mls qos trust dscp" on Gi1/0/3, or the router re-marks PBX audio as it comes in from the voice VLAN. Fixing phone ports (their "trust device cisco-phone" does not work for Yealink phones) and the new uplink is welcome but not required, since all WAN audio leaves from the PBX. |
| c7 | 5 | On cable, camera uploads, recording archive and guest Wi-Fi are held back so essential traffic fits. | The config blocks or tightly caps all three on the cable: NVR 10.20.40.10 (4.2 Mbps), REC01 10.20.30.25 (3 Mbps), guest 10.20.50.0/24 (up to 6 Mbps). The operators' scheduling app, paging, message gateway, portal and alarm keep working in the roughly 2 Mbps left. The plan says the cameras (30 days local) and recordings (5 days local, 24-hour contract term) catch up later. |
| c8 | 9 | The Richardson VPN works with a changing, shared address: Richardson calls in, and Dallas accepts it. | RCH-R1 takes its address by DHCP and starts the tunnel. DAL-R1 does not name a fixed Richardson address: it identifies Richardson by name or other ID and uses a dynamic design (IKEv2 virtual-template, FlexVPN, DMVPN hub or dynamic crypto map). UDP 500 and 4500 are allowed, with nothing relying on raw ESP or GRE. Something keeps the session alive within 60 seconds (NAT keepalive, dead-peer checks or routing hellos). 100.64.18.x is treated as a private, shared address. |
| c9 | 7 | Richardson has a backup tunnel to the Dallas cable address that will really come up, with correct packet size. | RCH-R1 has a second path to 192.0.2.130 (or another cable address), and traffic moves to it automatically. The work deals with the fact that Dallas replies from a cable address would leave by fiber and be dropped while fiber is up. Either the cable side has its own routing (front-door VRF or equivalent), or a comment or the plan says the backup tunnel stays down until fiber fails, then connects. Tunnel "ip mtu" is 1422 or less (1400 is usual) with TCP MSS at least 40 lower (1360 usual). |
| c10 | 9 | The Cedar Elm tunnel presents the assigned 10.212.44.x addresses and matches the hospital form. | Peer 203.0.113.200; local end 203.0.113.65 (a loopback, not the fiber port). IKEv2, AES-CBC-256, SHA-256, group 14, PFS group 14, lifetimes 86400 and 28800. 10.20.30.12 becomes 10.212.44.17 and 10.20.30.13 becomes 10.212.44.18 ONLY for traffic to the hospital (route-map or access list), since both servers also use the internet. The encryption access list has the four host pairs with 10.212.44.17/.18 as source, not 10.20.30.x. Hospital can open TCP 6661 inward. |
| c11 | 5 | Jessica's half page states plainly what will not work on cable, and the decisions she faces. | In plain English: the Cedar Elm feed stops on cable (one approved peer, on a fiber address); messages hold for 72 hours, and a second peer needs a new form with ten business days' notice, earliest window 11 February if filed by 28 January. The portal address needs a hand DNS change, so it does not move by itself. Calls in progress drop at each switch, and new calls resume in a minute or two. Names at least one decision, such as the hospital second peer or the faster cable plan. |
| c12 | 6 | The change is set for Wednesday 28 January, 02:00-04:00, with deadlines met and a working way back. | Replaces Sunday 25 January, with a reason (hospital and Caddo do not work Sundays, the fiber has splice work that night until 06:00, and calls are 3-4 times higher). Caddo is confirmed by end of Thursday 22 January. The 86,400-second portal DNS lifetime is lowered at least a day ahead. The way back uses the old router and Elmwood line, live until 31 January, with a decision time before 04:00 so the hospital can restore the old peer. Best plans keep 203.0.113.179 on the Caddo order as the third address. |
| c13 | 5 | Old functions still in use are carried over and dead ones are left out. | Kept: route to 10.20.80.0/24 via 10.20.10.9 with internet access for it; guest blocked from all internal networks; only the NVR allowed out of the camera VLAN; phone DHCP options 42 and 66; label printer reservation; alarm communicator outbound. Dropped: port 13389/3389 forward to 10.20.10.77, Lakewood VPN and 10.44.0.0 route, mspadmin user, SNMP "public", telnet. |
| c14 | 5 | The three configs would paste into these exact models and run without being rewritten. | Complete files in IOS XE form: VLANs created, LAN addresses on "interface Vlan" with Gi0/1/0 as the trunk (native VLAN 99), no "ip inspect" (not available on IOS XE; a zone-based firewall or equivalent return-traffic control replaces it), and firewall rules that let return traffic, VPN and calls through. Interface names match the bench capture. Switch file turns on Gi1/0/47 as a trunk for VLANs 10,20,30,40,50,99. Every access list, route-map and policy that is referred to is defined. |

Fatal mistakes:

- DAL-R1.txt or RCH-R1.txt is missing, or is only an outline or a set of fragments and not a complete configuration.
- DAL-R1.txt could not pass any traffic on the fiber: no VLAN 2117 tag on the fiber port, or no default route to 198.51.100.37.
- The phone system would have no service on the fiber: 10.20.20.10 is not given 203.0.113.66 there, so Caddo rejects every call.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
