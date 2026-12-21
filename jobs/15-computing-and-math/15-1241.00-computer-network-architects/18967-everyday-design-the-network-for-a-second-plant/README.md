# Design the network for a second plant

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18967

> **O\*NET task:** Develop conceptual, logical, or physical network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the wired, wireless and wide-area network for a new hospital laundry plant, as a three-sheet drawing set and a supporting workbook. |
|:---|:---|
| Employer (invented) | Sugar Creek Healthcare Linen, Charlotte, NC |
| To hand over | Network drawing set (PDF) and design workbook (Excel) |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Plant 2 network: notes from Tuesday, June 9, and your action item**
>
> Present: Ryan Hart, Lars Day, Billy Alvarez, Guadalupe Harrison, me.
>
> **What we settled**
>
> - Plant 2 on Shopton Road West opens October 5. Endpoint schedule rev D is what we design to.
> - Ryan has three rooms held for wiring closets besides the MDF: TR-1, TR-2 and TR-3. He gets back any we don't use.
> - Lars needs all the Brandt & Keller laundry controls on one segment. Their requirements sheet is attached.
> - Guadalupe's condition: losing any one circuit, core switch, firewall or closet uplink can't stop washing or scanning.
> - Ryan's cabling contractor will pull from your drawings. Billy starts configs on June 29 from the same set, so he doesn't need configs or a parts list from you.
>
> **Action item for you: the Plant 2 network design, to me by Tuesday, June 23**
>
> 1. Drawing set, one PDF, 11x17, three sheets:
>    - Site layout on the T-101 floor plan: closets we use, the area each one serves, backbone fiber routes, carrier entrances.
>    - Physical topology: core, firewalls, access stacks, every link between them, and where each circuit lands.
>    - Logical design: VLANs, subnets, gateways, routing inside the plant, and the paths to the colo and the internet.
> 2. Excel workbook behind the drawings:
>    - Subnet plan, with the host counts behind each size.
>    - Closet for every line in the endpoint schedule, with route length and ports.
>    - Port, PoE and switch counts for each closet.
>    - Link, loopback and WAN addresses.
>
> Follow NET-02. Where it leaves a choice to you, put a short note on the drawing saying what you chose and why. Make it clear which rooms go back to Ryan.
>
> **Attached**
>
> - NET-02 site network design standard
> - T-101 floor plan, PDF and DXF
> - Endpoint schedule rev D
> - IPAM export, June 8
> - WAN-N-100, current WAN
> - Luis Chapman's email on the Plant 2 circuits
> - Brandt & Keller network requirements
>
> Andrea Washington  
> IT Infrastructure, Sugar Creek Healthcare Linen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BrandtKeller\_network\_requirements\_SCHL-P2.pdf](inputs/BrandtKeller_network_requirements_SCHL-P2.pdf) · PDF, 4 KB
- [NET-02\_Site\_Network\_Design\_Standard\_rev4.docx](inputs/NET-02_Site_Network_Design_Standard_rev4.docx) · Word document, 39 KB
- [P2\_circuits\_confirmed.eml](inputs/P2_circuits_confirmed.eml) · email, 2 KB
- [P2\_endpoint\_schedule\_revD.xlsx](inputs/P2_endpoint_schedule_revD.xlsx) · Excel workbook, 15 KB
- [P2\_floor\_plan\_T-101.dxf](inputs/P2_floor_plan_T-101.dxf) · CAD drawing (DXF), 64 KB
- [P2\_floor\_plan\_T-101.pdf](inputs/P2_floor_plan_T-101.pdf) · PDF, 7 KB
- [WAN-N-100\_current\_WAN.pdf](inputs/WAN-N-100_current_WAN.pdf) · PDF, 4 KB
- [ipam\_export\_2026-06-08.csv](inputs/ipam_export_2026-06-08.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P2\_network\_design\_workbook.xlsx](output/P2_network_design_workbook.xlsx) · Excel workbook, 66 KB
- [P2\_network\_drawings\_P2-N-101\_to\_103.pdf](output/P2_network_drawings_P2-N-101_to_103.pdf) · PDF, 79 KB

P2\_network\_drawings\_P2-N-101\_to\_103.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="P2_network_drawings_P2-N-101_to_103.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="P2_network_drawings_P2-N-101_to_103.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Andrea,
>
> The Plant 2 drawing set (P2-N-101 to P2-N-103) and the workbook behind it are ready.
>
> **Rooms:** We use the MDF, TR-1 and TR-3. **TR-2 goes back to Ryan.** The longest drop is 290 ft against the 295 ft limit.
>
> | Room | Access switches | Ports in use on day one |
> |---|---|---|
> | MDF | 3 | 96 |
> | TR-1 | 2 | 61 |
> | TR-3 | 2 | 68 |
>
> **Addressing:** Plant 2 gets 10.60.64.0/20 and AS 65011. 10.60.48.0/20 looks free but contains the active Plant 1 boiler panel subnet.
>
> **Guadalupe's condition:** On paper, the design meets it for any one circuit, core switch, firewall or closet uplink. The private line and dedicated internet share one Catawba fiber. If that is cut, scanning runs on Uptown at 35 Mbps up. Scanners may pause for a few seconds during a switchover.
>
> Brandt & Keller's line stops after a 2-second interruption. Test this before October 5 by pulling each uplink and powering off each core switch while the line runs.
>
> **Your decision, before cabling starts**
> - Do you want a second fiber cable to TR-1 and TR-3? NET-02 calls for one per closet, and both uplinks run in it, so one cut cable takes the closet down and could stop washing. I drew one. A second on a different route would close that gap.
>
> **To pass on**
> - **Brandt & Keller, before July 13:**
>   - Subnet 10.60.67.0, mask 255.255.255.128, gateway 10.60.67.1
>   - Their reserved addresses are 10.60.67.21 to .100.
> - **Cabling contractor:** Measure camera W159 at the southwest corner first. It has only 5 ft of margin, and no other closet reaches it.
> - **Billy:**
>   - He needs the colo firewall's public address for the tunnels. It wasn't in the attachments.
>   - The colo firewall must use the same path order as Plant 2.
>   - Check the firewall port names on the delivered units. I labeled them from memory of the model.
>
> **My assumptions**
> - I gave each firewall a management port on the MDF switches, which NET-02 doesn't mention. The switch count is the same either way.
> - The firewall rules for controls and guest, and the 5 Mbps guest upload limit on Uptown, are my proposals.
> - The drawings are Rev 0, dated June 23. "Drawn by" is blank for you to fill in.
>
> Files are in output/:
> - P2_network_drawings_P2-N-101_to_103.pdf
> - P2_network_design_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Room choices, cable lengths, equipment counts, addresses and backup paths agree with the source documents. The blank name box, shortened battery-unit labels and missing cable note would not change what the installer or engineer does.
- **Nothing** (counts). Closets, cable lengths, port counts and addresses all check out against the source files. The blank "drawn by" line, three missing cable labels and shortened battery-unit names would not change what the installers build or configure.
- **5 minutes**. The design is complete, and its closets, counts, addresses and links agree with the source files. Only the name on each drawing is missing. The short battery-unit labels and unstated cable types mislead nobody, because the workbook has them right.
  - Fill in the empty "Drawn by" box on all three drawings with the responsible person's name, as the company standard requires, before they go to the cabling contractor. (5 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Drawn by" box is an empty line on all three drawings. The company's network standard requires the title block to say who drew each sheet, so a name must be added before issue. *(missing)*
2. On the physical topology sheet, the line server, camera recorder and main-room UPS links do not state the cable type. The standard wants it on every link; the workbook correctly lists Cat 6A. *(missing)*
3. The physical topology sheet labels the three battery backup units UPS-MDF-01, UPS-TR1-01 and UPS-TR3-01. The naming standard and the workbook put the site first, as in P2-UPS-MDF-01. *(wording)*

The verdict: A sound, complete design: closets, cable lengths, switch counts, addresses and backup paths all check out against the source files, and its limits are stated openly. Only small labeling gaps remain: no drafter's name, three links without cable type, and shortened UPS names.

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
| What it does best | Every closet, port, subnet and link is worked out from the source files, agrees across drawings and workbook, and is ready to build from. | It proves by testing every room combination that TR-2 can go back, and gives Billy exact ports, addresses and VLANs to configure from. | Closet choice, addressing and failover are all correct and proven, with every room combination tested and drawings the contractor and engineer can work from. |
| What holds it back | The "Drawn by" box is blank on all three sheets, and a few device links on the topology sheet lack cable type or full names. | Small drawing-standard slips remain: blank "Drawn by" boxes, a few links without cable type, and UPS labels missing the site prefix. | Small drawing-standard misses: "Drawn by" is blank on every sheet, and a few links and battery units are not labelled to the company rule. |
| Why this grade | It picks the right rooms and address block, proves both, and shows what happens when each circuit or device fails. It openly flags the single-cable risk. The only faults are small labeling gaps fixed in minutes. | The closet choice, address plan, equipment counts and failover design agree with the company's standard and source files. It also flags remaining risks honestly. The only faults are labelling slips that take minutes to fix. | It avoids the hidden traps in the address records, closet distances and shared carrier fiber, shows what happens in each failure, and gives port-level detail. The only faults are labels fixed in minutes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Closet choices, cable lengths, switch counts, addresses and backup paths are sound and follow the company standard. The missing cable labels and shortened UPS names are given correctly in the workbook, so nobody would build anything wrongly.
- **Nothing** (counts). Room choices, cable lengths, equipment counts and addresses check out against the request. The gaps are three missing cable labels and shortened names on one drawing. The workbook gives both correctly, so nobody would build it wrong.
- **Nothing**. Room choices, cable lengths, switch counts, addresses and backup paths follow the company standard and source files. The missing cable labels and shortened names are minor; the workbook gives both correctly, so nobody would build it wrong.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the physical topology drawing, the links to the line server, camera recorder and main-room UPS give speed and ports but no cable type. The company standard requires it on every link. It should read Cat 6A, as the workbook says. *(missing)*
2. The physical topology drawing names the three UPS units without the site prefix, for example UPS-MDF-01. The company naming standard and the workbook both use P2-UPS-MDF-01, so the drawing should match. *(wording)*
3. The workbook's Inputs sheet says everything else calculates from it and the Drops sheet. Wireless device counts, UPS and firewall ports, and subnet addresses are typed elsewhere, so changes would not fully carry through. Today's values are correct. *(fact or figure)*

The verdict: A sound, complete network design: closets, cable lengths, switch counts, addresses and backup paths all check out, and the remaining single-cable risk is flagged. The only faults are small labeling slips on one drawing and one overstated note in the workbook.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It gets closets, addressing and failover right, then flags the single fiber cable to each closet as a remaining risk needing a decision. | It picks the right closets and address block, proves both with calculations, and flags that one cut backbone cable could still stop washing. | It picks the right rooms, addresses and link layout, proves each from the files, and flags the single backbone cable risk for a decision. |
| What holds it back | A few link labels on the physical drawing omit cable type and the UPS names lack the site prefix the company standard requires. | A few links on the physical topology drawing lack cable type, and the UPS names there drop the site prefix the standard requires. | A few links on the physical topology sheet lack cable type and the UPS names drop the site prefix, against the company standard. |
| Why this grade | Every key choice checks out against the source files, the contractor and engineer can work from it directly, and it catches traps many would miss. Remaining faults are small labeling slips. | Everything requested is there and the key decisions are correct. The cabling contractor and the engineer can work straight from it. It avoids the traps in the source files and raises a real risk. Only small labeling slips remain. | The contractor and the configuration engineer could work straight from these drawings. The traps in the files were caught, every count checks out, real risks are stated plainly, and only small labelling slips remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I recalculated all 170 schedule lines (218 devices) from the T-101 rack positions and the NET-02 route rule. Closet and route length match the Drops sheet on every line.
- I tested every closet combination. Only MDF + TR-1 + TR-3 keeps every drop inside 295 ft with two rooms. The 15-device and 6-device figures and the 290 ft maximum are right.
- Ports (96/61/68), PoE (776/589/655 W), plus 20 percent, and 3/2/2 switches all recalculate correctly.
- Host counts per VLAN (31/61/35/71/146/48/210), x1.5 +5 sizing, prefixes, gateways, ranges, non-overlap and free space are all correct.
- Site block 10.60.64.0/20 is the lowest clear /20 in the IPAM export. AS 65011, loopbacks .8 and .9, and WAN /31s .18, .20 and .22 are the next free values, with the colo on the even address.
- Circuit IDs, accounts, handoffs, speeds, static blocks, gateways and due dates match Luis Chapman's email.
- Drop labels on P2-N-101 match my per-grid counts, totalling 216. Wall-crossing counts of 19, 9 and 35 are right. Scale, service-area edges, rack positions and carrier entrances match T-101.
- P2-N-102 links, ports and bundles match the Links sheet. Every single-failure case in the table holds when traced. The shared backbone cable and shared Catawba fiber are disclosed.
- P2-N-103 gateways, routing, path preference and the B&K address block match NET-02, the WAN drawing and the B&K sheet.
- Link labels and device names checked against NET-02 section 6: small gaps found on P2-N-102.

Inspector 2:

- Recomputed the route from every schedule line to all four racks from T-101 coordinates: closet, length, ports, PoE and VLAN match the Drops sheet for all 170 lines (218 devices, 220 ports)
- Tested all 8 closet combinations against 295 ft: only MDF + TR-1 + TR-3 passes without TR-2. The 15 and 6 over-length counts are right, and the longest route is 290 ft (W159)
- Recomputed ports, 20 percent growth, switch counts and PoE: 96/61/68 ports, 3/2/2 switches, 776/589/655 W all match
- Recomputed host counts and subnet sizes by the NET-02 rule: all seven prefixes are right, with no overlaps, and the gateways, masks and free space are right
- Checked the /20, AS 65011, loopbacks .8 and .9 and WAN /31s .18, .20 and .22 against the IPAM export and NET-02: all right, colo takes the even address
- Checked circuit IDs, handoffs, public addresses and due dates against the Chapman email: all match
- Checked Brandt & Keller needs (hosts 21 to 100, single layer 2 segment, querier, three-switch path): met
- Checked the site drawing: drop tags, 216 drops to pull, 19, 9 and 35 wall-crossing drops, fiber lengths, area boundaries and the 1 in = 40 ft scale all agree
- Traced each single-failure case on P2-N-102: the circuit and core switch outcomes are right, and the shared Catawba fiber and single backbone cable are disclosed
- Compared the P2-N-102 link labels and device names with NET-02 section 6 and the workbook Links sheet: small labeling gaps found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Closets: use the MDF, TR-1 and TR-3; TR-2 goes back to Ryan. With route = east-west + north-south + 40 ft and a 295 ft limit, the west wall (for example F-1) is reachable only from TR-1, and clean dock grids F-15 and G-15 only from TR-3. Longest route in the design is 290 ft (A-1 to TR-1).
   - The work **agrees**
2. Ports by shortest route: MDF 93, TR-1 60, TR-3 67, total 220. With one UPS card port each: 94, 61, 68. With 20 percent added: 112.8, 73.2, 81.6, so 3, 2 and 2 access switches, 7 in all. PoE is about 776 W, 589 W and 655 W, under 80 percent of the 2,220 W, 1,480 W and 1,480 W stack totals.
   - The work **differs, and the work is right**: MDF shows 96, not 94: two firewall management ports added and disclosed. All other counts and switches match.
3. Plant 2 site block is 10.60.64.0/20. 10.60.32.0/20 holds the VPN pool and IT lab, and 10.60.48.0/20 holds the active 10.60.52.0/24 at Plant 1.
   - The work **agrees**
4. Day-one hosts and sizes (hosts x 1.5 rounded up, plus 5): VLAN 10: 31, needs 52, /26. VLAN 20: 61, needs 97, /25. VLAN 30: 35, needs 58, /26. VLAN 40: 71, needs 112, /25. VLAN 50: 146, needs 224, /24. VLAN 60: 48, needs 77, /25. VLAN 80: 210, needs 320, /23. VLAN 900 is a /29 in 10.60.79.0/24. Positions in the block are the designer's choice if aligned and not overlapping.
   - The work **agrees**
5. VLAN 40 is one layer 2 segment trunked to all three access stacks through the core, with IGMP snooping and an active querier, gateway on the firewall, and hosts .21 to .100 counted from the subnet base reserved for Brandt & Keller.
   - The work **agrees**
6. WAN: private line to the colo first, tunnel over dedicated internet second, tunnel over broadband third, with eBGP and BFD, Plant 2 AS 65011 to colo AS 65001. Next free /31s are 10.60.253.18, .20 and .22, with the colo on the even address. Next free loopbacks are 10.60.252.8 and .9.
   - The work **agrees**
7. Single failures: the private line and dedicated internet share one Catawba fiber, so the broadband circuit and its tunnel are the only separate path. The three circuits are split across the two core switches on layer 2 VLANs 901 to 903, so that losing either switch leaves a path to the colo and to the internet. Best split puts dedicated internet and broadband on different core switches.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
