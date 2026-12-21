# Specify switch configurations for a new plant

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18982

> **O\*NET task:** Prepare detailed network specifications, including diagrams, charts, equipment configurations, or recommended technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare switch configuration files, a port and address schedule, and a network diagram for a printing company's new plant, following its approved design and network standard. |
|:---|:---|
| Employer (invented) | Kessel-Lind Electric Company, Technology Systems, Minneapolis, MN (client: Bottineau Press Company) |
| To hand over | Four switch configuration text files, an Excel port and address schedule, and a one-page PDF network diagram |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Hunter, Director of IT, Bottineau Press Company <ohunter@bottineaupress.com>  
> **To:** Jin Wang, Network Architect, Kessel-Lind Electric Company <jwang@kessel-lindelectric.com>  
> **Cc:** Wayne Ruiz <wruiz@kessel-lindelectric.com>; Stephen Duncan <sduncan@bottineaupress.com>  
> **Date:** Friday, December 11, 2026  
> **Subject:** Fridley plant: site specification package, job 26-0417
>
> Dear Mr. Wang,
>
> The cabling at our Fridley plant is complete and both WAN circuits have been accepted. Please prepare the site specification package for the network, based on the design I approved on November 24.
>
> We require the three items listed in section 12 of our standard NS-07:
>
> 1. The configuration files, in plain text (.txt), for the core stack FRD-MDF-CS01 and for FRD-MDF-AS01, FRD-IDFA-AS02 and FRD-IDFB-AS03.
> 2. The port and address schedule, as one Excel workbook (.xlsx).
> 3. The network diagram, as one 11 x 17 sheet (.pdf).
>
> Stephen Duncan will load the files on our bench on Monday, January 4. He will then patch all three closets from your schedule, so the files, the schedule and the diagram must agree port for port. The plant opens on January 11.
>
> I have attached the following:
>
> - The approved design basis, revision 2
> - NS-07, our site network standard
> - Your field crew's drop schedule and backbone drawing T-601, both as installed
> - The list of equipment received
> - Our WAN circuit record, CR-031
> - The running configuration of NEM-2FL-AS04, an access switch at our Northeast plant that is built to the standard
> - An excerpt from our Northeast core, NEM-MDF-CS01. Our end of both circuits is already configured there, and Fridley must match it.
>
> Please send the package to me, with a copy to Mr. Duncan, by Friday, December 18.
>
> Sincerely,
>
> Opal Hunter  
> Director of IT  
> Bottineau Press Company  
> 612-555-0140

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0417\_Equipment\_Received.xlsx](inputs/26-0417_Equipment_Received.xlsx) · Excel workbook, 7 KB
- [26-0417\_Fridley\_Design\_Basis\_Rev2.docx](inputs/26-0417_Fridley_Design_Basis_Rev2.docx) · Word document, 38 KB
- [26-0417\_Fridley\_Drop\_Schedule.xlsx](inputs/26-0417_Fridley_Drop_Schedule.xlsx) · Excel workbook, 17 KB
- [CR-031\_WAN\_Circuit\_Record.pdf](inputs/CR-031_WAN_Circuit_Record.pdf) · PDF, 3 KB
- [NEM-2FL-AS04\_running-config.txt](inputs/NEM-2FL-AS04_running-config.txt) · text, 17 KB
- [NEM-MDF-CS01\_running-config\_excerpt.txt](inputs/NEM-MDF-CS01_running-config_excerpt.txt) · text, 9 KB
- [NS-07\_Site\_Network\_Standard\_Rev4.pdf](inputs/NS-07_Site_Network_Standard_Rev4.pdf) · PDF, 11 KB
- [T-601\_Backbone\_Plan\_and\_Fiber\_Schedule.pdf](inputs/T-601_Backbone_Plan_and_Fiber_Schedule.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0417\_Fridley\_Network\_Diagram.pdf](output/26-0417_Fridley_Network_Diagram.pdf) · PDF, 45 KB
- [26-0417\_Fridley\_Port\_and\_Address\_Schedule.xlsx](output/26-0417_Fridley_Port_and_Address_Schedule.xlsx) · Excel workbook, 38 KB
- [FRD-IDFA-AS02.txt](output/FRD-IDFA-AS02.txt) · text, 29 KB
- [FRD-IDFB-AS03.txt](output/FRD-IDFB-AS03.txt) · text, 18 KB
- [FRD-MDF-AS01.txt](output/FRD-MDF-AS01.txt) · text, 18 KB
- [FRD-MDF-CS01.txt](output/FRD-MDF-CS01.txt) · text, 17 KB

26-0417\_Fridley\_Network\_Diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0417_Fridley_Network_Diagram.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Hunter,
>
> The Fridley site specification package is complete: four configuration files, the port and address schedule, and the network diagram. I compared the configurations with the schedule port by port, and checked both against your standard, the drop schedule and your Northeast core. They agree. The diagram comes from the same data. The configurations have not been loaded on a switch, so Mr. Duncan's bench load on January 4 will be their first test.
>
> **Results**
> - **Drops:** Of the 149 drops, 141 are patched, including the 15 access points. The other eight are spares with no switch port: M-014, M-032, M-038, A-020, A-021, A-022, B-015 and B-040.
> - **PoE:** The highest load is 388 W on FRD-IDFB-AS03, against the 592 W limit.
> - **WAN:** Both Fridley ports match your Northeast settings for cost, authentication, network type, BFD and shaping.
> - **Conflicts:** I found none among the documents you sent.
>
> **For Mr. Duncan**
> - **Fixed-speed ports:** Three ports are set to 100/full to match their devices:
>
> | Drop | Device | Switch | Port |
> |---|---|---|---|
> | M-034 | CTP-02 plate processor | FRD-MDF-AS01 | Gi1/0/29 |
> | A-033 | BND-01 cutter 1 | FRD-IDFA-AS02 | Gi1/0/27 |
> | B-006 | MAL-01 inserter 1 | FRD-IDFB-AS03 | Gi1/0/6 |
>
> - **Differences from the Northeast build:** The login banner uses # as its delimiter, because a typed ^C does not load cleanly from a text file. The unused management port Gi0/0 is labeled UNUSED, as NS-07 section 2 requires.
> - **SSH access:** MGMT-IN is identical to Northeast's, as NS-07 requires, so it admits only Northeast addresses. Nobody can open SSH to a switch from inside Fridley. If both circuits fail, access is by console only.
>
> **To confirm at Northeast before January 11** (I could not see these in the files)
> 1. The firewall has a return route and internet policy for 10.24.0.0/20. Without them, Fridley will have no internet access.
> 2. The TACACS+, syslog and SNMP servers accept 10.24.15.1, 10.24.0.11, 10.24.0.12 and 10.24.0.13.
> 3. The DHCP scopes exist for VLANs 15, 20, 30, 40, 60 and 65.
>
> I left "Drawn" and "Checked" blank in the diagram's title block, to be filled in on our side. I also gave the diagram no drawing number.
>
> Files are in output/:
> - FRD-MDF-CS01.txt
> - FRD-MDF-AS01.txt
> - FRD-IDFA-AS02.txt
> - FRD-IDFB-AS03.txt
> - 26-0417_Fridley_Port_and_Address_Schedule.xlsx
> - 26-0417_Fridley_Network_Diagram.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Switch files, port schedule and diagram agree port for port and match the approved design, the cabling records and the Northeast end. The empty name boxes on the drawing change nothing about loading or patching.
- **Nothing** (counts). Every port, address and setting I checked agrees across the switch files, the schedule and the diagram, and follows the client's standard. The empty name boxes on the drawing change nothing about loading or patching.
- **Nothing**. The switch files, port schedule and diagram agree with each other and with the client's standard, down to every port and address. The blank name boxes on the diagram change nothing about loading or patching.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The network diagram is marked revision 0, "Issued for bench load", but the Drawn and Checked boxes in its title block are empty. An issued sheet should name who drew it and who checked it. *(missing)*

The verdict: The switch files, port schedule and diagram agree port for port and follow the client's standard and approved design, so the closets can be loaded and patched from them. The only flaw is that the diagram's Drawn and Checked boxes are blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | All 141 patched drops match between configuration files and schedule, following the client's port, VLAN and fixed-speed rules without a single error. | All 276 scheduled ports match the configuration files exactly, and the diagram shows the same links, addresses and circuits. | All 141 connected drops, every switch port and both WAN links agree across the configuration files, the schedule and the diagram, and follow the client's standard. |
| What holds it back | The diagram is issued with its Drawn and Checked boxes blank, so nobody is named as having drawn or reviewed it. | The diagram is marked as issued, but its Drawn and Checked boxes are blank, so nobody is named as having reviewed it. | The diagram is issued with its Drawn and Checked boxes blank, so the sheet does not show who drew or checked it. |
| Why this grade | The client needed files, schedule and drawing that agree port for port. They do, across hundreds of ports, and match the existing plant's settings. Most professionals would leave several mismatches; here only two title-block boxes are blank. | The technician can load the files and patch the closets straight from this package. Every port agrees across documents and follows the client's standard. Most professionals would leave a few mismatches; the only flaw here is an unsigned title block. | The technician can load these files and patch all three closets without corrections. Most professionals would let a few port, address or VLAN mismatches through in a package this size; this one has only blank sign-off boxes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every switch port, address, cable link and power figure matches the approved design, the company standard and the as-built cabling records. The files, schedule and diagram agree with each other, so the bench load can go ahead.
- **Nothing** (counts). The switch files, schedule and diagram agree port for port and follow the approved design, standard and cabling records. Addresses, power loads and circuit settings check out. The two blank title-block names don't affect use.
- **Nothing**. The switch files, the schedule and the diagram agree port for port. They follow the client's standard, the installed cabling and the settings at the other plant. The message clearly flags what the client must confirm.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The switch files, schedule and diagram agree port for port and follow the client's standard, cabling records and existing Northeast setup. The message flags what still needs confirming at Northeast. No mistakes were found.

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
| What it does best | The four configurations, port schedule and diagram agree port for port and follow the client's standard, with every used and unused port listed. | Configurations, schedule and diagram agree port for port and follow the client's standard, including fixed-speed ports, skipped spares and access point ordering. | All 141 patched drops land on the right port, and the configurations, schedule and diagram agree with each other and with the standard. |
| What holds it back | The configurations have never been loaded on a switch, and the diagram leaves the drawn and checked names blank. | The configurations were never loaded on a switch, and the diagram's drawn and checked boxes are left blank. | The configurations were never loaded on a switch, and the diagram's drawn and checked fields and drawing number are left blank. |
| Why this grade | All 276 ports match between files and schedule, which is the client's central demand. It also warns about management access, firewall routes and address scopes that could stop opening day. Most professionals would leave a few mismatches. | The technician could load these files and patch all three closets without corrections. Close testing found no mistake that matters, and the cover message warns of real risks at the other plant before opening day. | Everything requested is there and ready for the bench. Hundreds of ports and addresses checked out without error, where most professionals would slip somewhere, and the message flags real risks to settle before opening day. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the NS-07 section 6 port assignment from the drop schedule (149 drops, 8 spares, APs from port 48 down, alternating in the IDF-A stack, member 1 ports 1-40 then member 2). All 141 patched drops match both the configs and the Ports sheet.
- Compared every access port in the three access-switch configs, line by line, with the NEM-2FL-AS04 profile templates. No differences; the 100/full ports M-034, A-033 and B-006 are correct.
- Compared all 276 physical ports between the configs and the Ports sheet (description, VLAN, voice VLAN, allowed list, speed). No mismatch, no missing or duplicate port.
- Recalculated the 66 fixed device addresses in drop order for VLANs 40, 50, 70 and 90, with switch and port. All match the Addresses sheet. Switch, UPS, server, gateway, loopback and WAN addresses also match the design basis.
- Derived the VLANs per closet from the device types. VLAN databases, trunk lists at both ends, DHCP snooping lists, the VLANs sheet and the diagram all agree.
- Compared the core config with the NEM-MDF-CS01 excerpt: OSPF cost, key chain, network type, BFD, shapers at 475 and 95 Mb/s, helper addresses, MGMT-IN, AAA, NTP, SNMP and syslog. All correct; VLANs 80 and 85 are correctly left out.
- Compared the global sections of the access switches with NEM-2FL-AS04. Only site-specific values and the disclosed banner delimiter and Gi0/0 label differ.
- Recalculated PoE per member: 386, 252, 249 and 388 W against the 592 W limit. The workbook formulas and values, the diagram and the message agree.
- Traced uplinks, port-channels, fiber panel ports and strands against T-601 and NS-07 section 7, and optic counts against the equipment list. All consistent.
- Checked WAN circuit numbers, rates, NID ports and labels against CR-031. All match.
- Viewed the diagram at high resolution: 11 x 17, one sheet, every NS-07 section 12 item present, readable, and ports, addresses and counts match the schedule.
- Checked the claims in the message (spares list, fixed-speed table, SSH restriction, items to confirm at Northeast) against the files. They hold up.

Inspector 2:

- Rebuilt the port assignment for all 149 drops from the drop schedule and NS-07 section 6, then compared it with the three access switch configs and the Ports sheet: no differences in drop, panel, position, room, device, profile, VLAN, speed or PoE
- Compared every access, AP, UPS and unused port block with the matching NEM-2FL-AS04 reference profile: all match, including the three 100/full ports
- Derived all 66 drop-order fixed addresses (VLANs 40, 50, 70, 90) and compared them with the Addresses sheet: all match on address, switch and port
- Compared the access switch global settings with NEM-2FL-AS04: only site-specific differences, plus the banner delimiter that the message discloses
- Compared the core config with the NEM-MDF-CS01 excerpt: SVIs, helpers, QoS, OSPF, BFD, authentication, cost and shaping match, and both WAN ends agree with CR-031
- Checked trunks, port-channels, allowed VLAN lists and DHCP snooping VLANs at both ends against NS-07 sections 3, 5 and 7: consistent and correct
- Counted installed ports: 276 rows in the Ports sheet, and the core config lists all 65 of its ports
- Recalculated PoE per member: 386, 252, 249 and 388 W against the 592 W limit; the workbook formulas and stored values agree
- Checked fiber strands, panel ports and optics against T-601 and the equipment list: correct, and the received quantities are enough
- Read the diagram at high resolution: ports, port-channels, addresses, circuits, VLAN lists and counts match the configs and schedule, and nothing is unreadable
- Checked the statements in message.md (141 patched, 8 spares, fixed-speed table, SSH limits, addresses to confirm): all true against the files
- Did not load the configs on a switch; none was available, and the message says the same

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Port allocation (NS-07 s.6 applied to the drop schedule, 149 drops less 8 SPARE = 141 patched). FRD-MDF-AS01: 36 wired drops on Gi1/0/1-36 (M-043 on port 36), APs M-007, M-018, M-031, M-042 on Gi1/0/48, 47, 46, 45. FRD-IDFA-AS02: 56 wired drops on Gi1/0/1-40 and Gi2/0/1-16 (A-048 on Gi2/0/1, A-065 on Gi2/0/16), APs A-008, A-019, A-032, A-045, A-050, A-064 on 1/0/48, 2/0/48, 1/0/47, 2/0/47, 1/0/46, 2/0/46. FRD-IDFB-AS03: 34 wired drops on Gi1/0/1-34 (B-041 on port 34), APs B-009, B-021, B-026, B-027, B-035 on Gi1/0/48 down to 44. UPS card on Gi1/0/41 of each access switch. All other ports VLAN 999 and shut down.
   - The work **agrees**
2. Uplink trunks: native 998, allowed list limited to VLANs in use in the closet and identical at both ends. Po1 to AS01: 10,15,20,30,40,60,65,70,90 (no 50). Po2 to AS02: 10,15,20,30,50,60,65,70,90 (no 40). Po3 to AS03: 10,15,20,30,50,60,65,70 (no 40, no 90). DHCP snooping VLANs: 15,20,30,40,60,65 on AS01 and 15,20,30,60,65 on AS02 and AS03.
   - The work **agrees**
3. Uplink ports, LACP active: core Te1/1/1 and Te2/1/1 to AS01 Te1/1/1 and Te1/1/2 (twinax). Core Te1/1/2 and Te2/1/2 to AS02 Te1/1/1 and Te2/1/1 (FB-1, strands 1-2 and 3-4, FP-1 ports 1 and 2). Core Te1/1/3 and Te2/1/3 to AS03 Te1/1/1 and Te1/1/2 (FB-2, strands 1-2 and 3-4, FP-1 ports 7 and 8).
   - The work **agrees**
4. WAN, mirroring the Northeast core: Gi1/0/24 10.20.255.10/30, OSPF cost 10, shape 475000000 (95% of 500 Mb/s), circuit MVF-EPL-204418. Gi2/0/24 10.20.255.14/30, OSPF cost 100, shape 95000000, circuit TPT-31-EL-0772. Both routed ports, OSPF 1 area 0, point-to-point, key-chain authentication with HMAC-SHA-256, BFD 300/300 x3, voice priority 20 percent, passive-interface default except these two, router ID 10.24.15.1, reference bandwidth 100000, no local static default or default-information originate.
   - The work **agrees**
5. Fixed addresses in drop order, M then A then B: 66 drop devices. VLAN 40 RIP/proofer/plate 10.24.5.21-26 (CTP-01 .25, CTP-02 .26). VLAN 50 production 10.24.6.21-46 (BND-01 .30, MAL-01 .38, MAL-09 .46). VLAN 70 door controllers 10.24.8.51-60 and cameras 10.24.8.101-119. VLAN 90 building automation 10.24.9.21-25. Switches AS01-AS03 at 10.24.0.11-13, gateways at first address of each subnet, UPS cards 10.24.0.21-23.
   - The work **agrees**
6. PoE load from NS-07 planning values, against 592 W per member (80% of 740 W): AS01 386 W, AS02 member 1 252 W, AS02 member 2 249 W, AS03 388 W. All within the limit.
   - The work **agrees**
7. Ports fixed at 100 Mb/s full duplex from the drop schedule notes: FRD-MDF-AS01 Gi1/0/29 (M-034 CTP-02), FRD-IDFA-AS02 Gi1/0/27 (A-033 BND-01), FRD-IDFB-AS03 Gi1/0/6 (B-006 MAL-01). All other copper ports autonegotiate.
   - The work **agrees**
8. Core SVIs for VLANs 10,15,20,30,40,50,60,65,70,90. Both DHCP helpers (10.20.14.11, .12) on 15,20,30,40,60,65 only. Server ports: Gi1/0/1+Gi2/0/1 Po11 NAS01 VLAN 40, Gi1/0/2+Gi2/0/2 Po12 APP01 VLAN 40, Gi1/0/3 NVR01 VLAN 70. STP priority 4096 on core, 61440 on access. The Ports sheet has 272 rows: 64 core ports and 208 access-switch ports.
   - The work **differs, and the work is right**: Work has 276 rows: it adds four Gi0/0 management ports, and NS-07 wants every installed port. The rest agrees.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
