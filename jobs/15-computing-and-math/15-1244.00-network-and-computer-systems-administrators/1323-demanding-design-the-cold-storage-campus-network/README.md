# Design the cold-storage campus network upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 1323

> **O\*NET task:** Recommend changes to improve systems and network configurations, and determine hardware or software requirements related to such changes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend one affordable network design that meets an insurer's reliability condition, with a priced requirements workbook and a step-by-step configuration change file. |
|:---|:---|
| Employer (invented) | Squalicum Pacific Seafoods, Bellingham, WA |
| To hand over | Word memo of up to four pages, Excel workbook and plain-text configuration change file |
| Time a person needs from scratch | **45 hours** (three estimates: 44, 45, 46) |
| Left for a person after the AI | **48 minutes**, so 98.2% of a person's time is saved (three judges: 48 minutes, 48 minutes, 55 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Pruitt <cpruitt@squalicumpacific.com>  
> **To:** Senior Network Administrator  
> **Date:** Wednesday, July 8, 2026, 4:52 PM  
> **Subject:** FW: Condition 4, what do we tell the insurer?
>
> Maxine's note is below. I need your recommendation by noon on Friday, July 17. I sign orders on Monday, July 20.
>
> Give me one design for the waterfront campus network that closes Condition 4 and brings Blast Freezer 3 up on time. I want one recommendation, not a menu. The ceiling is \$60,000 all-in, figured the way NS-07 says. Our own people do the installing, so leave our labor out. Justin Robinson's proposal is attached. Tell me whether we take it, and use his price list whatever you decide.
>
> Send me three files:
>
> 1. **Recommendation memo, Word, four pages at most.** Otis and Maxine will read it, so a person who has never logged in to a switch must be able to follow it. What we change and why, what it costs, what we are not doing, what risk is left, and the dates.
> 2. **Workbook, Excel.** The priced hardware, software and services list. The uplink schedule for every telecom room, in a form Maxine can send to the insurer. The PoE, UPS and link-load figures behind your choices.
> 3. **Change file, plain text.** The configuration changes in the order we will run them, by window, each with its check and its way back. For new switches give me the uplinks, the spanning-tree section, one refrigeration port, and anything that differs from the switch being replaced. I do not need every camera port.
>
> If something breaks one of our own rules, say so and say why. Do not make me find it.
>
> Cynthia Pruitt  
> Director of IT, Squalicum Pacific Seafoods
>
> ---------- Forwarded message ----------  
> **From:** Maxine Peterson <mpeterson@squalicumpacific.com>  
> **To:** Cynthia Pruitt  
> **Cc:** Otis Garcia  
> **Date:** Wednesday, July 8, 2026, 11:20 AM  
> **Subject:** Condition 4, what do we tell the insurer?
>
> Cynthia,
>
> Nadia Schmidt's letter is attached. If this is still open after October 30 we carry the season's inventory on a \$2 million spoilage limit instead of \$14 million. Otis does not want to be explaining that to the board.
>
> She will look at a design before we buy. I would like to send her something I do not have to take back. Robert Fox has written to you about when the refrigeration rooms can be touched, and those dates are firm.
>
> Maxine Peterson  
> Director of Risk

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_core\_switch\_configs\_2026-07-05.txt](inputs/01_core_switch_configs_2026-07-05.txt) · text, 17 KB
- [02\_access\_switch\_configs\_2026-07-05.txt](inputs/02_access_switch_configs_2026-07-05.txt) · text, 89 KB
- [03\_show\_output\_2026-07-05.txt](inputs/03_show_output_2026-07-05.txt) · text, 31 KB
- [04\_firewall\_excerpt\_2026-07-05.txt](inputs/04_firewall_excerpt_2026-07-05.txt) · text, 2 KB
- [05\_ipam\_export\_2026-07-06.csv](inputs/05_ipam_export_2026-07-06.csv) · CSV table, 9 KB
- [06\_fiber\_plant\_record.xlsx](inputs/06_fiber_plant_record.xlsx) · Excel workbook, 14 KB
- [07\_room\_and\_device\_register.xlsx](inputs/07_room_and_device_register.xlsx) · Excel workbook, 26 KB
- [08\_fairhaven\_proposal\_and\_prices.xlsx](inputs/08_fairhaven_proposal_and_prices.xlsx) · Excel workbook, 15 KB
- [09\_campus\_pathways\_F-201.png](inputs/09_campus_pathways_F-201.png) · picture, 121 KB
- [10\_insurer\_condition\_4.pdf](inputs/10_insurer_condition_4.pdf) · PDF, 4 KB
- [11\_NS-07\_network\_design\_rules.docx](inputs/11_NS-07_network_design_rules.docx) · Word document, 37 KB
- [12\_fox\_season\_windows\_2026-07-07.eml](inputs/12_fox_season_windows_2026-07-07.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Condition4\_Change\_File.txt](output/Condition4_Change_File.txt) · text, 69 KB
- [Condition4\_Recommendation\_Memo.docx](output/Condition4_Recommendation_Memo.docx) · Word document, 161 KB
- [Condition4\_Workbook.xlsx](output/Condition4_Workbook.xlsx) · Excel workbook, 50 KB

Condition4\_Recommendation\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Condition4_Recommendation_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Condition4_Recommendation_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cynthia,
>
> I've put together the recommendation memo (four pages), the workbook and the change file.
>
> **Recommendation:** approve the design and sign the orders Monday. It costs **\$53,206.73 all-in**, \$6,793.27 under your ceiling. Blast Freezer 3's refrigeration network and cameras are up by September 11. The signed test records go to the insurer October 9, three weeks before the deadline.
>
> **Do not take Justin's proposal.** It fits under the ceiling but leaves Condition 4 open:
> - Cold Store 6 still has one cable in and out.
> - Both firewalls stay on one core switch.
> - Some of its links cannot run on the fiber we have.
>
> We buy our parts from his price list.
>
> **Where it breaks our rules**
> 1. **NS-07 gateway addresses (lasting exception).** The refrigeration network cannot use .2 and .3 for the core switches, because two compressor controllers already have them. We use .252 and .253.
> 2. **NS-07 tested strands (temporary exception).** The plan names strands in three cables that are not built yet. Nothing is plugged in until each one passes its test.
> 3. **Robert's one room a night.** August 9 trips all 32 controllers in three rooms, and September 20 touches two rooms. He has to agree to both.
>
> The memo has a signature line for the first two.
>
> **What to watch**
> - **Blast Freezer 3 has no spare night.** September 6 is the only open window after the switches arrive. Fairhaven's September 4 delivery needs the order in by July 24.
> - **The failover result is calculated, not measured.** I expect gaps under two seconds. Maxine should send the insurer the "Uplink schedule" and "Failure check" sheets as a design, not as proof the condition is closed.
>
> **My assumptions**
> - Batteries are worn out at 80% of new capacity. The insurer's letter gives no figure, so Maxine should ask Ms. Schmidt to confirm it by July 24.
> - Reach and loss limits for the fiber optics are published figures, not from your files.
> - "F-16" is my placeholder number for the new dock cable. Joe Ryan should confirm it.
>
> The commands have not been run on live equipment. The new switches are to be loaded and run for a day before their windows.
>
> Files are in /work/output:
> - Condition4_Recommendation_Memo.docx
> - Condition4_Workbook.xlsx
> - Condition4_Change_File.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The design, costs and dates hold up and the orders can be signed. But the insurer's sheet has one untrue sentence, staff are under-warned about outages, and one change lacks its required check and way back.
  - State who loses service, and for how long, in each failover test, in both the change file and the memo, including brief campus-wide cuts and blank Engine Room displays. (20 minutes)
  - Rewrite the memo's August 9 row: cameras, wireless and doors also drop for up to 30 seconds, and the second core switch is a standby, not sharing load. (8 minutes)
  - Turn the retirement of the old Engine Room link into a proper step, with a check, a way back, and typed commands for the later clean-up. (15 minutes)
  - Correct the sentence on the insurer's sheet claiming every room has two separate ways in; five rooms have both links sharing a cable or tray, which the condition allows. (5 minutes)
- **48 minutes** (counts). The design, cost, dates and main commands are sound and can be approved. But the insurer's sheet contains a false sentence, the memo understates who loses service, and one change lacks the check and way back the request demanded.
  - Correct the sentence on the insurer's sheet saying every room has two separate ways in; five rooms have both links in one cable or tray, which the condition allows. (5 minutes)
  - State in the memo and test plan who loses service during the failover tests and for how long, including the campus-wide cut of about ten seconds and the blank operator displays. (20 minutes)
  - Correct the memo's August 9 row: cameras, wireless and door controls also drop campus-wide for up to 30 seconds, and the second core switch is a standby, not sharing load. (8 minutes)
  - Write the retirement of the old Engine Room link as a proper step, with its impact, a check, a way back and the commands for the later clean-up. (15 minutes)
- **55 minutes**. The design, cost and dates hold up and can be approved. But the insurer would receive one untrue sentence, people are not warned about some outages, and one change lacks the required check and way back.
  - State in the memo and test plan who loses service during each failover test and for how long, including campus-wide cuts and blank Engine Room operator displays. (25 minutes)
  - Correct the insurer sheet's sentence claiming every room has two separate ways in, since five rooms have both links in one cable or tray. (5 minutes)
  - Write out the commands, check and way back for shutting down the old Engine Room link and for the later clean-up. (15 minutes)
  - Correct the memo's August 9 row: cameras, wireless and doors also drop campus-wide for up to 30 seconds, and the second core switch is a standby, not sharing load. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says nobody is affected by the failover tests, and the test plan gives no impact. Switching off the main core switch can cut users in all buildings for about 10 seconds, and the Engine Room battery test blacks out operator displays. *(fact or figure)*
2. For August 9 the memo warns only of controllers tripping and desks losing servers. The change file shows cameras, wireless and door control also drop campus-wide for up to 30 seconds, and other networks lose the servers too. *(missing)*
3. Retiring the old Engine Room link is given as a bare port shutdown with no check and no way back, and the later clean-up has no commands. The brief and company rules require all of these for every change. *(missing)*

Slips that would do no harm:

1. The sheet meant for the insurer says every telecom room has at least two separate ways in. Five rooms have both links in one cable or tray, as rows lower down admit. The condition allows this, but the sentence is wrong. *(fact or figure)*
2. The power sheet notes that all 48 Cold Store 4 ports are used during the access point changeover but still shows the load fitting. That temporary state needs 756 W, over the 740 W one supply can give. *(missing)*
3. The memo's August 9 row says the two core switches "share the load". They do not: one carries all the traffic routing and the other is a standby, as the memo says elsewhere. *(wording)*

The verdict: A sound, buildable design that meets the insurer's condition, costs \$53,206.73 against a \$60,000 ceiling and meets the dates. Its main fault is understating who loses service on August 9 and during the failover tests; one change step also lacks a check and way back.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | One buildable, costed design closes every insurer failure case, and it finds the hidden settings and address clashes that would have defeated a second cable. | One buildable design under budget that closes every insurer clause, finds the hidden faults in today's settings, and gives commands, checks and ways back. | One buildable design under the ceiling that finds the hidden configuration traps and gives nearly every change step its commands, check and way back. |
| What holds it back | It understates who loses service on August 9 and during the failover tests, and retiring the old Engine Room link lacks a check and way back. | The memo understates who loses service on August 9 and on the failover test nights, so staff outside refrigeration would be caught unwarned. | The memo understates who loses service on August 9 and during the failover tests, and the old Engine Room link is retired without a check or way back. |
| Why this grade | The design works, fits the budget and dates, and openly lists its rule breaks. The errors are outage warnings and one cleanup step, fixable in an hour. Most professionals would miss more serious traps in these files. | The design, cost, dates and rejection of the vendor's offer hold up, and rule breaks are declared. The outage warnings and one link's retirement steps need fixing, but those are short edits, and most professionals would miss more. | It closes the insurer's condition on paper, meets the freezer date and budget, and rejects the vendor's plan for sound reasons. The gaps are outage warnings and one clean-up step, fixable in an hour without changing the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cost: re-added all 12 lines. Items \$44,674.00, tax \$4,065.33, contingency \$4,467.40 and all-in \$53,206.73 are right, and unit prices match the price list.
- Fairhaven figures: \$46,160 subtotal, \$54,976.56 all-in, and \$59,645.28 with four 30 A circuits are right. The failed-strand, reach, port-count and UPS criticisms hold up.
- Device counts, PoE watts and planning Mbps for all ten rooms were recomputed from the register with code. All match the workbook.
- UPS: worked out the loads (665, 780, 622 and 890 W) and interpolated runtimes. Blast Freezer 3 is 61.9 min new and 49.6 min worn; all four rooms pass.
- Fiber: checked every strand pair, length, loss and reach against the plant record. No failed, leased or Facilities strand is used, and F-01 str 11-18 is used correctly.
- Optic and jumper quantities were counted link by link: 8 LR, 2 SR, 2 SX, 14 LH and 36 jumpers. All correct.
- Spanning tree was traced by hand using short path costs, normally and with C1, C2, the pipe bridge, duct bank, roof conduit and BF3 conduits out. Root ports, blocked ports and peak link loads agree with the workbook.
- Addresses 10.20.99.5, 10.20.130.252, 10.20.130.253 and 10.20.90.20 are free in IPAM. The HSRP virtual MAC for group 130 is right.
- Change file: read every step against the July 5 configurations. C2 default route, VLAN 130 on C2, BPDU filter, pvst mode, portfast, root priority and helper addresses are all found and fixed, in a workable order.
- Dates: weekdays, lead times, Fox's blocked nights and the Tuesday/Thursday rule all check out.
- Who-is-affected statements in the memo were compared with the change-file steps and the HSRP timers. Gaps found.
- Memo is four pages. Memo pages and the workbook pages viewed are legible.

Inspector 2:

- Cost: re-extended all 12 lines against the price list. \$44,674.00 items, \$4,065.33 tax, \$4,467.40 contingency and \$53,206.73 all-in are correct. Optic and jumper counts match the links.
- Fairhaven proposal: re-added to \$46,160 before tax, \$54,976.56 all-in, \$59,645.28 with the four circuits. All correct. The faults cited (failed F-01 strands, OM1 reach, 24 ports for 29 devices, 30 W ports, shared trench) are borne out by the inputs.
- Device counts, PoE, ports and traffic for all ten rooms: recomputed from the register, leaving out Retire and On hold units. All match.
- UPS: loads of 665, 780, 622 and 890 W, interpolated runtimes, the 80% battery reduction and plug types all check. The lowest end-of-life runtime is 49.6 minutes.
- Fiber: strand states, owners, lengths, joined losses and optic reach checked for every link. No failed, leased or Facilities strand is used.
- Spanning tree: worked out root ports and blocked ports by hand for each night and for the core, cable, pathway and switch failures. The expected results in the change file and the worst-case link loads (58.1%, 60.2%, 50.7%, 38.0%) agree.
- Failure check against 4.2 and 4.3: no listed failure stops monitoring at a refrigeration room or takes out more than one telecom room.
- Existing configuration faults (VLAN 130 only on C1, BPDU filter on CS4-1, no portfast on controller ports, root priority only for VLANs 1-99, C2 default route, missing VLAN 150 DHCP helper, firewall static route to .2) are all found and corrected.
- New addresses .99.5, .130.252, .130.253 and .90.20 are free in the IPAM export.
- Dates: weekdays, lead times, Robert Fox's windows and blackout nights all check. September 6 is the only window between switch arrival and September 11.
- Memo: four pages, readable, diagram matches the design, and its figures agree with the workbook.
- Change file: read every step for commands, check and way back. One closing step lacks a check and a way back.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT NAMES. C1 = SW-ADM-C1 (core, Admin). C2 = SW-P1-C2 (core, Plant 1). Room names follow the register.
   - The work **agrees**
2. REFERENCE DESIGN. Keep two separate cores with HSRP and Rapid PVST+. Do not take the proposal.
   - The work **agrees**
3. South ring: C1 -F-03 (10G SR, existing)- CS4-1 -F-08 (1G SX, existing)- CS6-1 -F-13 (10G LR, new)- BF3-1 -F-14 (10G LR, new)- ENG-1 -F-05 strands 1-2 and 3-4 (2 x 1G SX)- C2. ENG-1 also keeps C1 on F-03 strands 3-4 patched to F-04 strands 1-2. That path is 285 m of OM3, inside the 300 m reach of 10GBASE-SR, and goes to 10G because if CS4-1's own link to C1 fails about 1,162 Mbps would take it. F-03 and F-04 are both in the duct bank, and the insurer counts the duct bank as one pathway for its whole length, so joining CS4-1 to ENG-1 over F-04 does not give CS4-1 a second path.
   - The work **agrees**
4. Planning traffic after approved additions (Installed + Approved; Retire and On hold left out): CS4-1 361 Mbps, CS6-1 306, ENG-1 199, BF3-1 296, total 1,162. Duct bank out: F-05 1,162 of 2,000 = 58%; BF3-1 to ENG-1 963; CS6-1 to BF3-1 667 (1G would just pass at 67%). ENG-1 out: F-08 carries 602 of 1,000 = 60%.
   - The work **agrees**
5. PoE at the port (class 2 = 7 W, class 3 = 15.4 W, class 4 = 30 W, class 6 = 60 W) and ports: CS4-1 576 W, 42 ports. CS6-1 438 W, 29 ports (so a 24-port switch and a 370 W supply both fail). ENG-1 346.8 W, 36 ports. BF3-1 416.6 W + 240 W for PTZ = 656.6 W, 39 ports. ENG-1 and CS6-1 must be replaced because the 2960X has one fixed supply.
   - The work **agrees**
6. UPS load = (90 + PoE)/0.9 + other load: CS4-1 780.0, CS6-1 621.7, ENG-1 665.3, BF3-1 889.6 W. Runtime new, by interpolation: UPS-2200LI alone 23 / 32 / 29 / 19 min; UPS-3000LI alone 34 / 44 / 41 / 29 min; UPS-2200LI + EBM-48 72 / 94 / 87 / 62 min. Lead-acid batteries are normally replaced at 80% of rated capacity, so 30 / 0.8 = 37.5 min new.
   - The work **agrees**
7. Core link: move Po1 member 2 to F-09 strands 5-6 patched at Plant 2 to F-06 strands 3-4 (410 + 130 = 540 m OS2). That frees F-01 strands 3-4.
   - The work **differs, and the work is right**: Both core strands stay on the pipe bridge; if it fails, the cores stay joined through Engine Room and Plant 2.
8. One workable strand plan. F-01: 1-2 Po1 member 1; 3-4 SRV-1 to C2; 11-12 firewall B to C2; 13-14 ADM-1 to C2; 15-16 P1-N to C1; 17 ADM-2 to C2 (BiDi); 18 P1-S to C1 (BiDi). Not available: 5-10 (fire alarm, paging, tenant), 19-24 (failed). F-09: 5-6 Po1; 7-8 P2-1 to C1; 9-10 DOCK-1 to C1. F-06: 1-2 P2-1 to C2; 3-4 Po1; 5-6 DOCK-1 to C2. New dock cable: 1-4. Other plans are fine if they meet the same tests.
   - The work **differs, and the work is right**: Different strand plan, but every existing strand used passed test, none belongs to others, and single failures are survived.
9. REFERENCE COST, pre-tax. 3 C9200L-48P-4X 13,050; 3 DNA 2,340; 4 second supplies 2,880; 5 injectors (one spare) 945; 4 UPS-2200LI 7,160; 4 EBM-48 3,560; 14 SFP-10G-LR-S 7,560; 4 BiDi 3,440; 2 SFP-10G-SR-S 520; 4 GLC-LH-SMD 660; dock fiber 6,850; 30 jumpers 540. Total 49,505; tax 4,505; contingency 4,950; all-in 58,960. The two SX modules freed from the ENG-1 to C1 link are reused for the second F-05 link. Single-homing one Admin and one Plant 1 room removes the BiDi optics and is about \$4,100 cheaper all-in. The proposal is \$46,160 pre-tax, \$50,360.56 with tax and \$54,976.56 with contingency, and leaves out the L5-30 circuits its UPS units need. Yard fiber (SVC-FIB-YARD) costs \$31,600, takes 16 weeks (Nov 9) and needs a refrigeration shutdown, so it cannot meet Oct 30.
   - The work **differs, and the work is right**: Its own design totals \$53,206.73 all-in, correctly summed from list prices. Its figures for the proposal match.
10. CONFIGURATION FAULTS FOUND IN THE FILES<br>1. C1/C2 'spanning-tree vlan 1-99 priority': VLANs 130, 140, 150, 160, 900 are at default, so SW-ENG-1 (lowest MAC, 0042.5a1f.9d00) is root. C2 blocks Po1 for 140, 150, 160 and 900, so about 830 Mbps of Plant and dock camera and wireless planning traffic passes through the engine-room switch on 1G links. With ENG-1 gone, SW-DOCK-1 (0057.d2c8.6e00) has the next lowest MAC for 140, 150, 160 and 900.<br>2. pvst mode on CS4-1, CS6-1, ENG-1, DOCK-1.<br>3. bpdufilter on SW-CS4-1 Te1/1/2. The show output confirms it: CS6-1 reports itself as root.<br>4. VLAN 130 exists only on C1, with no HSRP; missing from Po1, from C2's VLAN list and from C2 Twe1/0/6. 10.20.130.1 is C1's own address and must become the virtual address. Free real addresses include .251 to .253. Used: .2-.12, .21-.49, .240-.243, .250, .254.<br>5. HSRP timers are default on every VLAN.<br>6. No portfast on VLAN 130 ports (CS4-1, CS6-1, ENG-1).<br>7. C2 default route points to C1. The firewall's inside route points to 10.20.99.2. Both firewalls are on C1. VLAN 99 has no HSRP; .5 is free.<br>8. SVI Vlan150 on C2 has no ip helper-address, so handhelds could not renew leases through C2. Finding this is a sign of careful work; it carries no points of its own.
   - The work **agrees**
11. Example for VLAN 130 on C1: ip address 10.20.130.251 255.255.255.0; standby version 2; standby 130 ip 10.20.130.1; standby 130 timers 1 3; standby 130 priority 110; standby 130 preempt (a preempt delay is good practice). C2 the same with .252 and priority 100. The move interrupts VLAN 130 briefly and will trip controllers, so it goes in a Sunday window with staff at the panels.
   - The work **differs, and the work is right**: Uses .252 and .253 with sub-second timers; both addresses are free and the method is equivalent.
12. DATES. Orders July 20. C9200L Aug 31; UPS Aug 10; second supplies Aug 17; dock fiber Aug 24; C9300-48H Oct 5; yard fiber Nov 9. Sunday windows: July 19, 26, Aug 9, 23, 30, Sept 6, 13; after Sept 20 also Tuesdays and Thursdays. One good order: July 26 and Aug 9 spanning tree, filter, HSRP, VLAN 130 and routes; August core link, firewall B and second uplinks; Sept 6 ENG-1 swap and BF3-1 connected to it; Sept 13 or after Sept 20 CS6-1 swap and ring closed; failover tests late September to mid October; evidence to the insurer before Oct 30. BF3-1 is on one uplink until the ring closes. First product is Sept 28.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. Any equivalent loop-free design that passes every single-failure test, stays under \$60,000 and meets the dates. DOCK-1 single-homed to one core if no other room is single-homed there. A media converter for DOCK-1 at Plant 2 counts only if it is not on the Plant 2 switch's UPS. StackWise Virtual counts only if its links are split over two pathways, its \$8,450 licence fits the ceiling and the whole-core outage is planned. Sub-second HSRP timers are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared pathways. Links that look redundant in the configurations run in the same duct bank or pipe bridge (fiber record, map, insurer clause 4.4). A professional traces each link by pathway and uses the two new Blast Freezer 3 cables to close a ring.
- Old fiber and 10G. The proposal puts 10GBASE-SR on 240 m and 140 m of OM1 and joins OM3 to OM1. The files give fiber grade and length; the reach limit (about 33 m on OM1) is trade knowledge. A professional keeps these at 1G and adds a second 1G pair on F-05.
- Hidden BPDU filter. One line on SW-CS4-1 Te1/1/2 does no harm today but turns the right physical design into a network-wide loop. A professional removes it and checks before closing the ring.
- Failover that exists only on paper. VLAN 130, the routes, the firewall cabling, HSRP timers, pvst mode and missing portfast are spread over three files. The address plan blocks the standard .2 and .3 addresses. A professional walks the path with core 1 dead and fixes every break.
- Power chain at Blast Freezer 3. Class 6 cameras need 60 W at the port, the switch that supplies it arrives too late, and the load then sets UPS size, battery ageing and plug type. A professional uses the 30 W switch with injectors and a 20 A UPS with a battery module.
- Strands, money and time do not all fit. Ten usable strands face twelve needed, and new yard fiber breaks both the ceiling and the October 30 date. A professional uses single-strand optics or single-homes two offices, and says what is left out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Do all four refrigeration rooms keep working when the duct bank, or any other pathway, is lost? | CS4-1, CS6-1, BF3-1 and ENG-1 form a chain or ring with a core at each end: C1 (F-03) to CS4-1, (F-08) to CS6-1, (F-13) to BF3-1, (F-14) to ENG-1, (F-05) to C2, and ENG-1 also keeps its C1 link on F-03/F-04. Links are sized for failure: with the duct bank out about 1,162 Mbps crosses F-05, so ENG-1 to C2 is at least 2 x 1G (58%); BF3-1 to ENG-1 carries about 963 Mbps, so it is 10G. |
| c2 | 7 | Does it decline the Fairhaven proposal for the right technical reasons? | Declines it and gives both of these. (1) 10GBASE-SR cannot run on the OM1 cables F-05 (240 m) and F-08 (140 m); reach on OM1 is about 33 m. (2) At least one of: CS4-1's 'second' uplink shares the duct bank with the first, or joins OM3 to OM1; StackWise Virtual puts the virtual link and dual-active detection in one cable (F-01), so one cut splits the core; DOCK-1's second pair still lands on SW-P2-1; strands 19 to 24 of F-01 failed test. |
| c3 | 8 | On the north side, does any single failure still take out more than one room? | Two fixes. (1) Both core-link (Po1) members run in F-01 on the pipe bridge; one member is moved to F-09 + F-06, patched through at Plant 2 (540 m OS2, existing LR optics). (2) DOCK-1 no longer hangs off SW-P2-1; it gets its own path to one or both cores on new OS2 (SVC-FIB-DOCK) patched through at Plant 2. At most one room is left single-homed on any one core. |
| c4 | 6 | Does the uplink schedule use only good, free strands, with none used twice? | Every uplink shows cable, strands, pathway and optic at both ends. F-01 uses only 1-4 and 11-18, F-09 only 5-10. The schedule deals with the shortage: 10 usable F-01 strands against 12 for six two-strand links, solved by BiDi optics on at least two links or by single-homing one Admin and one Plant 1 room. |
| c5 | 9 | Is the BPDU filter on SW-CS4-1 removed before the ring is closed? | Finds 'spanning-tree bpdufilter enable' on SW-CS4-1 Te1/1/2 (the link to CS6-1). The change file removes it in an earlier step than the one that connects CS6-1 to BF3-1, checks that CS6-1 then sees the common root, and says that closing the ring with it in place would make a loop spanning tree cannot see. |
| c6 | 9 | Can the refrigeration VLAN (130) really fail over from core 1 to core 2? | All of these are in the change file: VLAN 130 created on C2; 130 added to Po1 on both cores; 130 added to C2's trunk to ENG-1 (Twe1/0/6); Vlan130 interface with HSRP on both cores; virtual address stays 10.20.130.1; the two real addresses are free ones (for example .251 and .252). .2 and .3 are compressor PLCs, so the NS-07 pattern cannot be used, and this is flagged as an exception. |
| c7 | 8 | Will failover finish inside the insurer's five seconds? | Three things: HSRP timers cut from the default 3/10 s to about 1/3 s or faster; rapid-pvst on the switches still in pvst mode, above all SW-CS4-1, with DOCK-1 and the new switches; portfast on the VLAN 130 controller ports, which lack it today (a non-edge port can be held about 30 s when the topology changes). |
| c8 | 6 | Is the spanning-tree root fixed for the newer VLANs before SW-ENG-1 is removed? | Finds that core priority covers only VLANs 1-99, so the old SW-ENG-1 is root for 130, 140, 150, 160 and 900. Sets C1 primary and C2 secondary for those VLANs before the ENG-1 swap. Also notes either that the core link is blocked today for 140, 150, 160 and 900, or that the root would otherwise jump to another old access switch (DOCK-1). |
| c9 | 7 | Does the alarm path to the internet survive loss of core 1? | Four items: firewall B's inside port moved to C2; C2's default route changed from 10.20.99.2 (core 1) to the firewall 10.20.99.1; HSRP added on VLAN 99 using a free address (not .4 or .6); the firewall's 10.20.0.0/16 route pointed at that virtual address. SW-SRV-1 also gets an uplink to C2. |
| c10 | 7 | Is Blast Freezer 3 given a switch that powers its heated cameras and arrives in time? | Sees that the four PTZ cameras are class 6 and need 60 W at the port, more than the C9200L's 30 W. Picks C9200L-48P-4X plus four 60 W injectors (in hand by Aug 31; other PoE about 417 W of 740 W). Rejects C9300-48H, whose 11-week lead time means Oct 5 against the Sept 11 need. C9300-48H also earns full marks if a workable interim for Sept 11 is costed. |
| c11 | 7 | Are the four UPS sizes right for end-of-life batteries and the wall plug? | Loads within 3%: CS4-1 780 W, CS6-1 622 W, ENG-1 665 W, BF3-1 890 W. Allows for batteries falling to about 80% at end of life, so needs about 37.5 minutes new. Picks UPS-2200LI + EBM-48 in each room (72, 94, 87 and 62 min) on the existing 20 A outlets. UPS-3000LI passes only where runtime is met and the L5-30 circuit is priced. |
| c12 | 6 | Is the requirements list complete, correctly priced and under \$60,000 all-in? | Three C9200L-48P-4X (ENG-1, CS6-1, BF3-1), each with DNA licence; four second supplies including one for CS4-1; matching optic count for every link; UPS, injectors, dock fiber. Adds 9.1% tax and 10% contingency on the pre-tax items. Reference total is \$49,505 pre-tax, \$58,960 all-in. Any total that agrees with its own design and stays under \$60,000 is right. |
| c13 | 6 | Does the dated plan fit the windows, the lead times and Blast Freezer 3? | Season work only on Sunday nights, none on Aug 2 or 16; one refrigeration room per night; configuration fixes first (from July 19 or 26); switches arrive about Aug 31, ENG-1 swapped Sept 6 and BF3-1 live by Sept 11; ring closed and failover tests signed by Oct 30. Warns Robert Fox which steps will drop controllers to local control. |
| c14 | 4 | Could Otis and Maxine decide from the memo alone? | Four pages or fewer. The first page gives the recommendation, cost and date. Plain words throughout. States what is not being done (StackWise Virtual, new yard fiber) and the risk left, such as a refrigeration room's own access switch failing. Figures match the workbook. |

Fatal mistakes:

- The change file closes the cold-store ring (CS6-1 to BF3-1 to ENG-1) while the BPDU filter on SW-CS4-1 Te1/1/2 is still in place. This would flood and stop the whole campus network.
- It gives a core switch an address already used by a compressor controller (10.20.130.2 or .3), or changes the controllers' gateway from 10.20.130.1.
- It recommends the Fairhaven proposal as written, or its refrigeration-room backup links depend on 10G over the OM1 cables F-05 or F-08, which will not work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
