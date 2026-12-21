# Build router and switch configs for expo

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18992

> **O\*NET task:** Configure wide area network (WAN) or local area network (LAN) routers or related equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write complete router and switch configurations and a port patch workbook for a three-day trade show network, working from orders, a drop list and the venue's circuit sheet. |
|:---|:---|
| Employer (invented) | Ocotillo Event Networks LLC, Phoenix, AZ |
| To hand over | Four Cisco IOS-XE configuration files (.txt) and an Excel patch workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Reyes <agnieszka@ocotilloeventnet.com>  
> **To:** Tariq Gilbert <tariq@ocotilloeventnet.com>  
> **Cc:** Homer Bailey <homer@ocotilloeventnet.com>  
> **Date:** Tuesday, November 10, 2026, 8:40 AM  
> **Subject:** SWIE26 configs, due Thursday noon
>
> Tariq,
>
> The order desk is closed for the Water & Irrigation Expo. Build the network for Kit 2. I want these five files by noon Thursday:
>
> 1. SWIE26-RTR.txt
> 2. SWIE26-CORE.txt
> 3. SWIE26-IDFA.txt
> 4. SWIE26-IDFB.txt
> 5. SWIE26-PATCH.xlsx, the patch workbook for Homer's crew and Tamika's help desk
>
> Attached:
>
> - SWIE26_orders_2026-11-10.xlsx: final orders, show info and the registration printers
> - SWIE26_drops.xlsx: Homer's drop list and uplinks
> - PXC-TS-20417_circuit_handoff.pdf: the venue's circuit sheet
> - OCO_show_network_standard_r7.docx: our build standard. Follow it to the letter.
> - AZFL26-RTR.txt, AZFL26-CORE.txt and AZFL26-IDFA.txt: what Kit 2 ran in October. IDF-B stayed in its case for that show, so model its file on IDF-A. It is the same switch.
>
> The configs must be complete files, not change lists. Homer loads them on the bench Friday morning exactly as you send them, and the kit goes on the truck that afternoon. The handoff at Papago Crossing is not the same as October's, so read Keith's sheet before you touch the WAN side.
>
> Every confirmed order gets what it paid for: the right port, the right speed each way, the right addresses. Read the order notes. I do not want to find October's exhibitors or addresses anywhere in these files, and I do not want Homer working out a port on the floor.
>
> The workbook and the configs have to agree line for line. Check them against each other before you send.
>
> Agnieszka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AZFL26-CORE.txt](inputs/AZFL26-CORE.txt) · text, 7 KB
- [AZFL26-IDFA.txt](inputs/AZFL26-IDFA.txt) · text, 13 KB
- [AZFL26-RTR.txt](inputs/AZFL26-RTR.txt) · text, 8 KB
- [OCO\_show\_network\_standard\_r7.docx](inputs/OCO_show_network_standard_r7.docx) · Word document, 39 KB
- [PXC-TS-20417\_circuit\_handoff.pdf](inputs/PXC-TS-20417_circuit_handoff.pdf) · PDF, 3 KB
- [SWIE26\_drops.xlsx](inputs/SWIE26_drops.xlsx) · Excel workbook, 10 KB
- [SWIE26\_orders\_2026-11-10.xlsx](inputs/SWIE26_orders_2026-11-10.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SWIE26-CORE.txt](output/SWIE26-CORE.txt) · text, 10 KB
- [SWIE26-IDFA.txt](output/SWIE26-IDFA.txt) · text, 16 KB
- [SWIE26-IDFB.txt](output/SWIE26-IDFB.txt) · text, 16 KB
- [SWIE26-PATCH.xlsx](output/SWIE26-PATCH.xlsx) · Excel workbook, 18 KB
- [SWIE26-RTR.txt](output/SWIE26-RTR.txt) · text, 12 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **Subject:** RE: SWIE26 configs, due Thursday noon
>
> Agnieszka,
>
> The four configs and the patch workbook are ready. The configs are complete files for Homer to load Friday.
>
> I checked the workbook against the configs on every port, and both against the orders and Homer's drop list. Everything agrees, and nothing from October's show is left. I checked the files on my computer, not on the kit, so Friday's bench load is the first real test.
>
> **The WAN is different from October**
> - The handoff is single-mode fiber on tagged VLAN 3412, so the WAN address sits on router Gi0/0/0.3412. CDP and LLDP are off toward the venue, as Keith asks.
> - The WAN is shaped to 500 Mbps. Our caps add up to 465 each way.
>
> **Dedicated orders**
>
> | VLAN | Order | Exhibitor | Down / up (Mbps) | Addresses |
> |---|---|---|---|---|
> | 201 | SO-7106 | Sonoran Flow Controls | 25 / 25 | 203.0.113.74–.78 |
> | 202 | SO-7111 | Agave Pump & Motor | 20 / 20 | DHCP |
> | 203 | SO-7114 | HydroLogic Telemetry | 50 / 50 | 203.0.113.82–.91 |
> | 204 | SO-7119 | Ballroom webcast | 10 / 50 | DHCP |
> | 205 | SO-7123 | Verde Valley, booths 418 and 517 | 30 / 30 for both | DHCP |
> | 206 | SO-7131 | Copper State SCADA | 10 / 10 | 203.0.113.98–.100 |
> | 207 | SO-7137 | Gila Basin Aerial Survey | 50 / 10 | DHCP |
> | 208 | SO-7140 | Palo Brea Water Analytics | 25 / 25 | 203.0.113.106–.110 |
> | 209 | SO-7144 | Superstition Tank & Liner | 20 / 20 | DHCP |
>
> **Order notes**
> - **PoE:** It is on for HydroLogic's camera at A-27 and off at A-26.
> - **Fixed speed:** B-14, Copper State SCADA, is set to 100/full.
> - **Badge printers:** They are reserved at 10.2.20.11 to .13.
> - **Dark ports:** The two cancelled drops (A-21, B-08) and the two spares (A-13, B-20) are shut down.
>
> **For Homer**
> 1. **Pack the optics.** We need five 1000BASE-LX SFPs: one for the router and two for each closet uplink. We also need single-mode LC patch cords. October's WAN was copper.
> 2. **Check IDF-B on the bench.** It sat out October, and an old VLAN database could override the new file. After the reload, run `show vlan brief` and look for 10, 50, 103, 205, 206, 207, 209 and 999. If they differ, delete `vlan.dat` and reload.
> 3. **Test SSH to all four devices,** since the hostnames changed and the keys stay on the boxes.
> 4. **Test the WAN on site.** The circuit is not live until Monday 11/16 at 06:00, the same time move-in starts.
>
> **My choices where the standard is silent**
> - The NOC test ports keep October's setup, with PoE on.
> - I added rates and order notes to the workbook's Notes column so Tamika's desk can answer from one row.
>
> Tariq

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

- **Nothing**. Every order has the right port, speed and addresses. The internet link matches the venue's sheet, nothing from October's show remains, and the patch workbook agrees with the device files. It can be loaded as sent.
- **Nothing** (counts). All five files are complete. Every order has the right port, speed and addresses, the venue connection matches its circuit sheet, nothing from October's show remains, and the workbook agrees with the device files on every port.
- **Nothing**. All five files are complete. Every confirmed order has the right port, speed and addresses, the new venue connection is set up as its sheet requires, nothing from October remains, and workbook and configurations agree.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four device files are complete, follow the build standard and the venue's circuit sheet, and give every confirmed order the right port, speeds and addresses. The patch workbook matches them port by port, nothing from October's show remains, and no mistakes were found.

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
| What it does best | Every order, port, speed, address and special note is carried correctly into complete, loadable configs that match the workbook. | All five files are complete, loadable and agree port for port, with the new venue handoff, public subnets and order notes handled correctly. | All five files are complete, follow the build standard closely, and agree with each other on every port, VLAN, address and speed. |
| What holds it back | The workbook lists unused ports as PoE off, though the configs only shut them down; this has no practical effect. | The address column says only DHCP or Static, so help desk staff must look at a second tab for exhibitors' fixed addresses. | Nothing serious; the two larger switch tabs spill their unused ports onto a second page, and no cover note reports the checks made. |
| Why this grade | The new venue connection, address blocks, speed caps and odd requests are all right, nothing from October remains, and the floor crew's workbook matches the device files. Most professionals would slip somewhere in this much detail. | Every confirmed order has the right port, speed and addresses, nothing from October remains, and workbook and configurations match. Most professionals would slip somewhere across this many ports; this can be loaded as sent. | The new venue connection, public addresses, speeds and special port requests are all right, and nothing from October remains. The crew can load and patch from it as sent; most professionals would slip somewhere in this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every port, speed, address and order note matches the orders, the cable list, the venue's sheet and the company standard. The workbook agrees with the device files, and nothing from October remains. Homer can load them Friday.
- **Nothing** (counts). Every port, speed and address matches the orders, drop list, venue sheet and house standard. The workbook agrees with the equipment files, nothing from October remains, and the note flags what to check at Friday's bench load.
- **Nothing**. Every port, speed, address and order note matches the orders, cable list, venue sheet and company standard. The workbook agrees with the device files, nothing from October remains, and the files are complete and ready to load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The four device files and the patch workbook match the orders, drop list, venue circuit sheet and build standard on every port, speed and address, with nothing left from October's show. No mistakes were found; the files still need the planned bench test.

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
| What it does best | All four configs and the workbook agree port by port, with correct public subnets, speeds each way and tagged fiber WAN handoff. | Every port, address and speed cap in the four complete configs matches the orders, drop list, venue sheet and patch workbook. | Every port, speed, address and special order note is right, and the four device files match the patch workbook line for line. |
| What holds it back | The configs were only checked on a computer, never loaded on the kit, so Friday's bench load is the first real test. | The files were checked only on a computer, so Friday's bench load is the first real test, as the message admits. | The printed closet sheets spill onto a second page of mostly unused ports, a small nuisance for the floor crew. |
| Why this grade | Every order gets the right port, speed and addresses, and nothing from October remains. The workbook matches the configs. The note also warns about fiber parts and a stale switch database, which many professionals would miss. | All five files are complete and agree with each other. The tricky parts are right: the new venue connection, public address blocks, uneven speeds and order notes. The message adds useful bench warnings. Most professionals would slip somewhere. | The files are complete, follow the company standard and handle the venue's changed connection correctly. No October leftovers were found. The message also warns about fiber parts and a stale-settings risk that many technicians would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out dedicated VLANs 201-209 from confirmed DP/DS orders in order-number order: all match the configs, workbook and message
- Worked out public subnets from 203.0.113.64/26 (NAT pool .64/29, then .72/29, .80/28, .96/29, .104/29): router gateways, STATICS tab and message all match
- Added up the rate caps: 465 down / 465 up against the 500 Mbps circuit; every subinterface policy matches its order and direction, including 10/50 webcast and 50/10 Gila Basin
- Compared the WAN side with the venue sheet: VLAN 3412 tagged, SFP, .50/30, next hop .49, Null0 /26, resolvers, 500M shaping, CDP/LLDP off: all correct
- Scripted check of every access port on three switches against the drop list, orders and standard section 6: the only differences are the ordered exceptions (A-27 PoE on, B-14 100/full)
- Scripted check of every workbook drop row against orders, drops and configs: port, drop, location, name, order, service, VLAN, address and PoE all agree; drop counts match the orders
- Cancelled drops (A-21, B-08), spares (A-13, B-20) and unused ports: VLAN 999 and shut down in configs and workbook
- Checked trunk allowed lists, VLAN databases, DHCP snooping lists, trust ports, and management addresses .2/.3/.4: correct for each closet, and VLAN 205 reaches both Verde Valley booths
- Checked DHCP pools, exclusions, leases and printer reservations (client IDs from MACs, .11-.13): correct
- Diffed each config against October's file: logins, secrets, SNMP, NTP, logging and line settings kept; no AZFL26, 192.0.2.x, old exhibitor, order or unused policy left
- Checked CUST-IN, NAT list and pool, and section 5 port security on WS ports: correct
- Workbook layout: four tabs, required columns, all ports in order, landscape, one page wide; the four page images opened (CORE, first IDF-A and IDF-B pages, STATICS) are readable
- Message claims (five LX SFPs, IDF-B VLAN list, circuit activation time, address table): all supported by the files

Inspector 2:

- Worked out dedicated VLANs 201-209 from confirmed DP/DS orders in order-number order, skipping cancelled SO-7128: all match
- Worked out the public subnets by the standard's lowest-fit rule (.72/29, .80/28, .96/29, .104/29, NAT pool .65-.70): router, STATICS tab and message all match
- Added up the rate caps on the router: 465 down and 465 up, under the 500 circuit; each VLAN's down and up rates match its order, including webcast 10/50 and Gila Basin 50/10
- Checked the WAN against the venue sheet (VLAN 3412 subinterface, .50/30, next hop .49, SFP, CDP/LLDP off, 500M shaping, DNS, /26 Null0 route): matches
- Checked CUST-IN, NAT, DHCP pools, exclusions and leases, and the three printer client identifiers against the standard and MAC list: correct
- Ran a script comparing every switch port in the three configs with the workbook, drop list and orders (description, VLAN, PoE, service, shutdown, protected ports, portfast, CDP/LLDP): no differences
- Checked order notes: PoE on at A-27 and off at A-26, B-14 at 100/full, Verde Valley on VLAN 205 in both closets, cancelled and spare drops shut in VLAN 999: correct
- Checked trunk allowed lists, native VLAN, DHCP snooping VLANs and trust ports, spanning tree root and management addresses: correct and consistent at both ends
- Searched the four configs for October names, addresses, order numbers, circuit number and unused policies: none found
- Diffed the configs against the October files: logins, secrets, SNMP community, NTP, logging and line settings unchanged
- Checked workbook tabs, columns, port order, landscape and one-page-wide setting, and viewed four of the six page images: readable and as the standard asks
- Checked the message's claims (five LX SFPs, IDF-B VLAN list, dates, totals, address table): all hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WAN: Gi0/0/0 uses the SFP (media-type sfp, no IP), with an 802.1Q subinterface for VLAN 3412 at 198.51.100.50/30, ip nat outside, default route 198.51.100.49, and egress shaped to 500 Mbps. October used untagged copper at 300 Mbps. Source: circuit sheet and drop list uplink U-4.
   - The work **agrees**
2. Dedicated VLANs in order-number order, cancelled SO-7128 skipped: 201 SO-7106, 202 SO-7111, 203 SO-7114, 204 SO-7119, 205 SO-7123, 206 SO-7131, 207 SO-7137, 208 SO-7140, 209 SO-7144.
   - The work **agrees**
3. Public space in 203.0.113.64/26: NAT pool 203.0.113.65-.70. SO-7106 gets .72/29 (gateway .73, exhibitor .74-.78). SO-7114 gets .80/28 (gateway .81, .82-.91). SO-7131 gets .96/29 (gateway .97, .98-.100). SO-7140 gets .104/29 (gateway .105, .106-.110). These four have no ip nat inside and no DHCP pool.
   - The work **agrees**
4. Rate caps on router subinterfaces, output = down and input = up, in Mbps: VLAN 20 25/25, 30 25/25, 50 100/100, 101-103 25/25 each, 201 25/25, 202 20/20, 203 50/50, 204 10/50, 205 30/30, 206 10/10, 207 50/10, 208 25/25, 209 20/20. They total 465 down and 465 up, inside the 500 Mbps circuit.
   - The work **agrees**
5. VLANs carried: core to router 10,20,30,50,101-103,201-209; core to IDF-A 10,50,102,201-203,205,208; core to IDF-B 10,50,103,205-207,209. VLAN 205 (Verde Valley, booths 418 and 517) is on both IDFs, at A-22 and B-02.
   - The work **agrees**
6. DHCP snooping covers only VLANs served DHCP: core 10,20,30,50,101-103,202,204,205,207,209; IDF-A 10,50,102,202,205; IDF-B 10,50,103,205,207,209. Trusted ports are core Gi1/0/24 and Gi1/1/1 on each IDF.
   - The work **agrees**
7. Port exceptions: IDF-A Gi1/0/27 (HydroLogic camera) has PoE on. IDF-B Gi1/0/14 (Copper State SCADA) is speed 100, duplex full. IDF-A 13 and 21 and IDF-B 8 and 20 are dark: VLAN 999 and shut down. Live drops: core 20, IDF-A 25 of 27, IDF-B 25 of 27, including 14 AP trunks in all.
   - The work **agrees**
8. Printer reservations in VLAN 20: REG-PRN1 10.2.20.11 client-identifier 0100.074d.8e20.1b; REG-PRN2 10.2.20.12, 0100.074d.8e1f.d4; REG-PRN3 10.2.20.13, 0100.074d.916a.07.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
