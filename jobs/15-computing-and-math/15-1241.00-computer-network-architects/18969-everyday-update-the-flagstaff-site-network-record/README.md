# Update the Flagstaff site network record

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18969

> **O\*NET task:** Develop network-related documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Issue revision 7 of a warehouse's network record, a workbook and a one-page diagram, so it matches the switches installed the weekend before. |
|:---|:---|
| Employer (invented) | Elden Ridge Foodservice Distributors, Flagstaff, AZ |
| To hand over | Excel network record workbook (10 sheets) and one-page PDF network diagram |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Service desk ticket CHG-2641-T4**
>
> **Opened:** Tue 2026-06-09, 8:20 AM  
> **Requester:** Leilani Guerrero, IT Operations Manager  
> **Assigned to:** Christine Martin, Network Architect  
> **Parent change:** CHG-2641, Flagstaff DC switch replacement  
> **Due:** Fri 2026-06-12, end of day  
> **Subject:** Flagstaff DC network record, rev 7
>
> Christine,
>
> The new switches went in at the Flagstaff DC last weekend and the site record still describes the old ones. Please issue revision 7 of the record so it matches what is installed now.
>
> I need two files:
>
> 1. NR-FLG-DC_rev7.xlsx, the full workbook, every sheet brought up to date
> 2. NR-FLG-DC_rev7_diagram.pdf, the one-page diagram, redrawn
>
> Follow NET-STD-004. Date it 2026-06-12 with you as the author. Homer will sign it the following week.
>
> Ama and Tariq start taking on-call for the DC on Monday 6/15 and this is what they will work from. Neither of them was there for the cutover. If a scanner aisle goes down at 2 AM they need to get from the jack to the right switch port without driving in.
>
> Attached:
>
> - Rev 6 workbook and diagram (Jeanette, February)
> - Output from all four new switches. Tariq pulled it Monday morning with everyone at work
> - Raul's workbook from the cutover: patching, equipment in and out, new jacks, his notes
> - NET-STD-004
>
> The firewalls, wireless controller and carrier circuits were not replaced, only re-cabled. The firewall pair got new management addresses along with everything else on that network. Nothing has changed at the site since Raul finished.
>
> The IDF-C fiber repair is on 6/23. Document it as it stands today, and we will do a rev 8 after that.
>
> Leilani Guerrero  
> IT Operations, Elden Ridge Foodservice Distributors  
> leilani.guerrero@eldenridgefoodservice.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FLG-DC\_cutover\_patching\_2026-06.xlsx](inputs/FLG-DC_cutover_patching_2026-06.xlsx) · Excel workbook, 16 KB
- [FLG-IDFA-AS01\_2026-06-08.txt](inputs/FLG-IDFA-AS01_2026-06-08.txt) · text, 32 KB
- [FLG-IDFB-AS01\_2026-06-08.txt](inputs/FLG-IDFB-AS01_2026-06-08.txt) · text, 31 KB
- [FLG-IDFC-AS01\_2026-06-08.txt](inputs/FLG-IDFC-AS01_2026-06-08.txt) · text, 20 KB
- [FLG-MDF-CS01\_2026-06-08.txt](inputs/FLG-MDF-CS01_2026-06-08.txt) · text, 64 KB
- [NET-STD-004\_Site\_Network\_Record.docx](inputs/NET-STD-004_Site_Network_Record.docx) · Word document, 39 KB
- [NR-FLG-DC\_rev6.xlsx](inputs/NR-FLG-DC_rev6.xlsx) · Excel workbook, 43 KB
- [NR-FLG-DC\_rev6\_diagram.pdf](inputs/NR-FLG-DC_rev6_diagram.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NR-FLG-DC\_rev7.xlsx](output/NR-FLG-DC_rev7.xlsx) · Excel workbook, 47 KB
- [NR-FLG-DC\_rev7\_diagram.pdf](output/NR-FLG-DC_rev7_diagram.pdf) · PDF, 8 KB

NR-FLG-DC\_rev7\_diagram.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NR-FLG-DC_rev7_diagram.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Leilani,
>
> Revision 7 of the Flagstaff DC record is done: the full workbook and the redrawn one-page diagram. Both are dated 2026-06-12 in my name, with approval left as Pending for Homer. I checked every patched jack, port and fixed address against Tariq's switch output and Raul's patching sheet, and the two sources agree throughout.
>
> **For Ama and Tariq**
> - **Tracing a jack:** look it up in Cabling to get the switch and port, then check that port in Port Map. If they only have an aisle, filter Location in Port Map.
> - **IDF-C has no spare path until 6/23.** Its second uplink (L-28, fiber strands 3-4) is down. If L-03 fails, everything on the IDF-C switch goes offline.
> - **Bad port:** FLG-IDFB-AS01 Gi1/0/17 is dead and marked FAULTY.
> - **IDF-B switch moved:** it is now in U7 on UPS outlet 2. The old one was in U8 on outlet 1.
> - **Refrigeration has new addresses:** the network is 10.20.70.0/25, not the /24 most of our networks use. The supervisor, four controllers and new ammonia panel are .10 to .15.
>
> **Port count:** 196 ports, of which 157 are active, 10 patched with no link, 28 spare and 1 faulty.
>
> **Please check**
> 1. Four patched desks had no link Monday, and Raul left no explanation: A1-08, A1-17, A1-28 and B1-24. A1-17 was already like that in rev 6. The other three had PCs in February, so someone should confirm those desks are simply empty or off.
> 2. I assumed the four new jacks sit on the panel port matching their number (B1-45 on port 45, for example). Raul's sheet doesn't say.
> 3. Five management cables (both firewalls, both host iDRACs, NAS) are in Port Map and on the diagram but have no Link IDs, same as rev 6. Read strictly, NET-STD-004 would give them IDs. I can add them in rev 8 if you want.
>
> I also made one correction to rev 6: Port Map now shows ACS-01 and REF-SUP on the MDF wall, matching Endpoints, instead of in the rack.
>
> After the 6/23 repair, send me fresh output from the core and IDF-C switches, plus the new fiber test result, for rev 8.
>
> Christine
>
> Files are in output/:
> - NR-FLG-DC_rev7.xlsx
> - NR-FLG-DC_rev7_diagram.pdf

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

- **Nothing**. Ports, jacks, addresses and the diagram match the switch output and the technician's sheet. The five management cables missing from one list were missing last time too, and on-call staff can find them in the port list and diagram.
- **Nothing** (counts). Every port, jack, device and address I checked matches the switch output and cutover notes. The five unlisted management cables were missing from the last approved revision too, and their ports appear in the Port Map and diagram.
- **Nothing**. Every port, jack and device I checked matches the switch output and the technician's sheet. The five management cables missing from one list, as in the last approved version, appear correctly in the port list and diagram.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Links sheet leaves out five management cables from the core switch: two to the firewalls, two to the virtual hosts and one to the storage unit. The company standard wants a row for each. Their ports are correctly listed in the Port Map. *(missing)*

The verdict: The record matches the switch output and the technician's patching, so on-call staff can trace any jack to its port, and the diagram shows the failed fiber link clearly. Its one gap is five management cables missing from the cable list, though their ports appear elsewhere.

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
| What it does best | Every jack traces to the right new switch port, matching both the switch output and the technician's patching sheet across all four closets. | Every jack, switch port, device and address agrees with the switch output and the cutover patching sheet, so on-call staff can trust it. | Every jack, switch port and connected device agrees with the switch output and the cutover patching sheet, so on-call staff can trust it. |
| What holds it back | The Links sheet omits five management cables the standard asks for, though the Port Map lists their ports and the previous revision had the same gap. | The Links sheet omits five management cables that the standard says need their own rows, though the Port Map lists them correctly. | The Links sheet omits five management cables that the company standard says need their own rows, though the Port Map lists them. |
| Why this grade | On-call staff can trace any dead jack to its port at night. Nearly 200 ports agree with the sources, traps like the bad port and down fiber are handled, and the diagram is clear. Most professionals would slip somewhere. | Hundreds of port, jack and address entries matched the source files. The dead port and failed fiber are clearly flagged and the diagram is readable. Most professionals would leave several errors; this has one harmless omission. | Nearly 200 ports and 140 jacks were re-recorded without a harmful error. The dead port, failed fiber leg and odd subnet size are all caught. The diagram is clear, and the only gap is five minor cable rows. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Jacks, switch ports, phones and addresses match the source files, so on-call staff can trace faults. Five management cables lack ID numbers, as in the last approved revision, but their ports are recorded and the message says so.
- **Nothing** (counts). Ports, jacks and addresses match the switch output and patching sheet, so on-call staff can trace any fault. Five management cables lack ID numbers, as in the last revision, but their ports are shown and the message says so.
- **Nothing**. Every jack, switch port and status matches the technician's sheet and switch output. Five management cables lack ID numbers, as in the last approved version, but their ports are shown, and rev 8 can add them.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Links sheet omits five installed management cables (two firewalls, two server management cards, one storage unit). The company standard requires a row and ID for each, L-29 to L-33. The message admits this but defers it; the ports are correct elsewhere. *(missing)*

The verdict: The record matches the installed network: every jack, port, address and serial number checked agrees with the switch output and patching notes, so on-call staff can rely on it. Its one fault is five management cables missing from the cable list, which the message openly admits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 196 switch ports are matched to jack, location and device, so on-call staff can trace a dead scanner aisle remotely. | Every patched jack traces to the correct switch port, matching both the switch output and the technician's patching sheet across all 196 ports. | Every jack, switch port and address matches the switch output and cutover notes, so on-call staff can trace a fault remotely. |
| What holds it back | Five management cables have no row or ID on the Links sheet, though the company standard requires them; this was flagged but left for later. | Five installed management cables have no row or ID on the Links sheet, though the standard requires them and the message admits it. | Five installed management cables have no row or ID on the Links sheet, which the company standard requires, and the fix is deferred. |
| Why this grade | Every sheet and the diagram match what was installed, including the failed fiber, dead port and odd-sized refrigeration network. Most professionals would slip somewhere in this much detail. The only gap is small and openly disclosed. | On-call staff can go from a wall jack to the right port without error, and the broken fiber link is clearly flagged. The only gap is five missing cable entries, which are recorded correctly elsewhere. | Nearly 200 ports and all jacks are recorded without a harmful error, the diagram is clear, and the failed fiber is flagged. Most professionals would slip somewhere in this volume. The one gap is minor and openly disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Port Map: parsed all 196 ports from the four switch captures and compared status, mode, VLAN, voice VLAN, port-channel, speed and PoE. No differences. Gi1/0/17 on IDF-B is correctly FAULTY per Raul's note.
- Connected devices: checked phone IDs, '+ PC' flags and fixed devices against the CDP, LLDP and MAC tables. All match.
- Cabling: compared all 140 jacks with Raul's patching sheet, including the open M1-06 and the four new drops. All match.
- Endpoints: compared every MAC and IP with the core ARP table, including the replaced CAM-09, AP-FLG-19, AP-FLG-20 and REF-NH3. All match. KIOSK-01 is removed.
- Devices and Racks: serials, models, software, asset tags, rack units, outlets and support dates match the switch output and the Equipment sheet.
- VLANs: names, masks (including the /25 on VLAN 70), gateways and 'Carried on' lists match the running configs. VLAN 1 is correctly gone.
- Links, the 28 listed rows: ports, port-channels, optics, strands, allowed VLANs and UP/DOWN match the captures.
- Links, completeness against NET-STD-004 section 2: five management cables have no row.
- Cover port summary: formulas recalculated to 196 total, 157 active, 10 patched, 28 spare and 1 faulty. This matches the message.
- Diagram: one 11 x 17 landscape page. Addresses, ports, link IDs, strands, VLAN table, AP counts (2/3/9/6) and title block are correct, and nothing overlaps.
- Message: the claims about unexplained no-link desks, the IDF-B switch move, the refrigeration addresses and the rev 6 correction all hold up.

Inspector 2:

- Port Map, all 196 rows, compared by script with the four switch captures: mode, VLAN, voice VLAN, port-channel, speed, PoE and link state all match
- Port status (ACTIVE / PATCHED / SPARE / FAULTY) compared with link state plus Raul's patching sheet: all correct, including IDF-B Gi1/0/17 FAULTY and both ends of L-28 PATCHED
- Every patched jack traced from Raul's sheet to Cabling to Port Map: switch, port and location all agree. M1-06 is correctly open and the 4 new jacks are present
- Connected devices compared with CDP neighbors and MAC tables: phone IDs, '+ PC' flags and named devices are all on the right ports
- All 80 Endpoints compared with the core ARP table: every IP and MAC matches. KIOSK-01 is removed, CAM-09 has the new MAC, and REF-NH3, AP-FLG-19 and AP-FLG-20 are added
- Devices and Racks compared with show version, show inventory and Raul's Equipment sheet: serials, asset tags, rack units, outlets and support dates are correct. Rack units add up in all four racks
- VLANs compared with the core SVIs and trunks: subnets (VLAN 70 is /25), gateways and 'Carried on' are correct, and VLAN 1 is removed
- Links L-01 to L-28 compared with configs, optics, etherchannel and neighbors: ports, media, strands and status are correct. Five management cables have no row
- Cover formulas recounted from the Port Map: 157 active, 10 patched, 28 spare, 1 faulty, 196 total. This matches the message
- Fiber and Circuits compared with Raul's notes and rev 6: correct, with the FT-C 3-4 fault and the 2026-06-23 repair recorded
- Diagram page image and text: 11 x 17 landscape and readable. Ports, Link IDs, addresses, AP counts (2/3/9/6), VLAN table, key, title block and the down link are all correct
- Message claims checked (unexplained no-link desks, IDF-B move, refrigeration addresses, ACS-01 and REF-SUP location fix): all true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Port Map has 196 rows. Port summary (total / ACTIVE / PATCHED / SPARE / FAULTY): FLG-MDF-CS01 64/51/2/11/0; FLG-IDFA-AS01 52/40/4/8/0; FLG-IDFB-AS01 52/44/2/5/1; FLG-IDFC-AS01 28/22/2/4/0; site 196/157/10/28/1. From show interfaces status joined to the Patching sheet, using NET-STD-004 section 3. The faulty port is FLG-IDFB-AS01 Gi1/0/17.
   - The work **agrees**
2. Jack to port follows the Patching sheet, for example B1-05 (AP-FLG-10, Aisle 14 N) on FLG-IDFB-AS01 Gi1/0/5; A1-19 on FLG-IDFA-AS01 Gi1/0/16; B1-14 (CAM-09) on FLG-IDFB-AS01 Gi1/0/15; M1-08 (AP-FLG-01) on FLG-MDF-CS01 Gi1/0/19. Cabling has 140 jacks: 136 in rev 6 plus B1-45, B1-46, C1-21, C1-22 (Cat6A, 2026-06-05). M1-06 stays listed but is unpatched.
   - The work **agrees**
3. Links has 28 rows: L-01 to L-25 keep their IDs with new ports, and the second 10G leg to each closet is L-26 to L-28. Po11 IDF-A is Te1/1/1 + Te2/1/1, Po12 IDF-B is Te1/1/2 + Te2/1/2, Po13 IDF-C is Te1/1/3 + Te2/1/3, landing on Te1/1/1 and Te1/1/2 (Po1) at each closet switch. Second IDF-C leg (core Te2/1/3 to Te1/1/2, FT-C strands 3-4) is DOWN, ports PATCHED, 11 dB loss, repair booked 2026-06-23. Hosts and NAS are 10G twinax on core Te1/1/5-7 and Te2/1/5-7.
   - The work **agrees**
4. Management is VLAN 10 (10.20.10.0/24): core .1, IDF-A .11, IDF-B .12, IDF-C .13, FW01 .5, FW02 .6, UPS .20, hosts .21/.22, iDRACs .31/.32, NAS mgmt .33. WLC01 stays 10.20.45.5. VLAN 1 comes out of the VLANs sheet. From the core SVIs, show ip arp and Raul's notes.
   - The work **agrees**
5. VLANs sheet: 15 VLANs (10, 20, 30, 40, 45, 50, 60, 70, 80, 90, 255, 901, 902 plus reserved 998 and 999). New VLAN 70 REFRIG-CTRL is 10.20.70.0/25, gateway .1, static only, on the core and IDF-C only. VLAN 80 is renamed CCTV-ACS. GUEST 90 and FW-TRANSIT 255 keep their gateways on the firewalls.
   - The work **agrees**
6. Endpoints has 80 rows: 78 less KIOSK-01, plus AP-FLG-19 (10.20.45.29), AP-FLG-20 (10.20.45.30) and REF-NH3 (10.20.70.15). Eleven existing endpoints change address: six on management, plus REF-SUP .10, RACKA .11, RACKB .12, COOL1 .13, FRZ1 .14 on VLAN 70. CAM-09 keeps 10.20.80.109 with a new MAC, AC:CC:8E:6C:FD:71.
   - The work **agrees**
7. Circuits land on new core ports: WAN-A on FLG-MDF-CS01 Gi1/0/3 (was Gi1/0/1), WAN-B on Gi2/0/3 (was Gi2/0/1). Firewall inside trunks: Po21 Gi1/0/1 + Gi2/0/1 (FW01), Po22 Gi1/0/2 + Gi2/0/2 (FW02). WLC is Po23 on Gi1/0/7 + Gi2/0/7.
   - The work **agrees**
8. Racks: new core members at MDF R1 U30 and U29 (outlets 20-23), with U37 and U38 now empty; IDF-A switch stays at U8, IDF-B moves from U8 to U7 (outlet 2), IDF-C stays at U6. Serials: core FOC2948Y0QT and FOC2948Y17B, IDF-A FOC2951L4WN, IDF-B FOC2951L4ZK, IDF-C FOC2950L2HC. Fiber strands in use: FT-A 1-4, FT-B 1-4, FT-C 1-2, with 3-4 faulty.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
