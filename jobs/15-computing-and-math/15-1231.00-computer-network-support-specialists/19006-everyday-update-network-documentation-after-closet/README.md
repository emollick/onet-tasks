# Update network documentation after closet switch swap

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19006

> **O\*NET task:** Create or update technical documentation for network installations or changes to existing installations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a carton plant's network documentation workbook and one-page network diagram up to date after two old switches in one closet were replaced with a new stack. |
|:---|:---|
| Employer (invented) | Stonycreek Folding Carton Co., Johnstown, PA |
| To hand over | Excel documentation workbook (Rev 15) and one-page 11x17 PDF network diagram (Rev 15) |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Wei Herrera, Network Support  
> **From:** Rebecca Harper, IT Manager  
> **Date:** Thursday, March 12, 2026  
> **Re:** Getting the network book caught up after the IDF-B swap
>
> Hi Wei,
>
> You've probably heard Otis is out until mid-April with his knee. He got the IDF-B switches swapped last Saturday (and it went great, finishing and shipping came up Monday and nobody called me, which is a first). What he didn't get to is the paperwork, so the book still shows the two old switches.
>
> Could you bring it up to date? I need two things:
>
> 1. The documentation workbook as Rev 15, Excel, same tabs and layout as Rev 14. Otis's house rules are on the Read Me tab, please stick to them. The swap touches a lot more than the IDF-B port map, so go through the whole book.
> 2. The network diagram as Rev 15, a one-page PDF, 11x17. The Visio file died with Otis's old laptop, so you'll have to redraw it. It doesn't need to be a twin of the old one, just the same information, current.
>
> Date both of them March 16, 2026. I'd like them by end of day that Monday.
>
> Everything is in the folder: Rev 14 of both, Otis's notes, his patch sheet, the packing slip, and the output he saved off the new stack and the core on Tuesday.
>
> Oh, and who it's for! Ronald Abebe's electricians work from the IDF-B port map when they're chasing a drop, and they tape a copy inside the closet door. So please make sure that tab prints on 11x17 and can be read standing up. The diagram goes in George Vandenberg's emergency binder, so he needs to be able to follow it too.
>
> Don't worry about the other closets. Nothing changed there except what Otis mentions.
>
> Thank you!! I owe you a coffee.
>
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IDF-B\_patch\_sheet\_2026-03-07.xlsx](inputs/IDF-B_patch_sheet_2026-03-07.xlsx) · Excel workbook, 11 KB
- [IDF-B\_swap\_notes\_Otis.docx](inputs/IDF-B_swap_notes_Otis.docx) · Word document, 38 KB
- [JST-IDFB-ASW01\_2026-03-10.log](inputs/JST-IDFB-ASW01_2026-03-10.log) · log, 29 KB
- [JST-MDF-CORE01\_2026-03-10.log](inputs/JST-MDF-CORE01_2026-03-10.log) · log, 14 KB
- [Packing\_slip\_LHS-88213.pdf](inputs/Packing_slip_LHS-88213.pdf) · PDF, 4 KB
- [SFC\_Network\_Diagram\_Rev14.pdf](inputs/SFC_Network_Diagram_Rev14.pdf) · PDF, 4 KB
- [SFC\_Network\_Documentation\_Rev14.xlsx](inputs/SFC_Network_Documentation_Rev14.xlsx) · Excel workbook, 64 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SFC\_Network\_Diagram\_Rev15.pdf](output/SFC_Network_Diagram_Rev15.pdf) · PDF, 43 KB
- [SFC\_Network\_Documentation\_Rev15.xlsx](output/SFC_Network_Documentation_Rev15.xlsx) · Excel workbook, 62 KB

SFC\_Network\_Diagram\_Rev15.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SFC_Network_Diagram_Rev15.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Rebecca, Rev 15 of the workbook and the diagram are done, both dated March 16, 2026.
>
> **Closet door copy:** The IDF-B port map prints on two landscape 11x17 sheets, one per switch, in 11-point type (Rev 14 shrank to about half that on letter paper). I checked the print layout in LibreOffice, not Excel, so glance at print preview first. Ronald should take the old copy down, because many drops are on different ports now.
>
> **George's copy:** The diagram is one 11x17 page with a plain-English guide to reading it.
>
> **How it compares with the switch:** Otis's notes, his patch sheet and the saved switch output all agree. IDF-B now has 83 ports in use, 4 patched with no link, 8 spare and 1 bad, out of 96. The four with no link are the ones Otis expected, and his reason is beside each. That is how things stood Tuesday the 10th, so anything plugged in or moved since won't show.
>
> **For you or Otis:**
> 1. **Empty fiber ports on the new switches:** Six are still turned on and in the default VLAN. The house rule is to shut spares, and the core's are shut. The book lists them as Spare. Someone should shut them.
> 2. **Bad port (Gi2/0/16):** It's marked "Do not use". If Cisco replaces the whole switch, the serial number will change and the book will need a Rev 16.
> 3. **Both IDF-B uplinks run in the same fiber cable:** One can fail without trouble, but a cut cable takes the whole closet down. IDF-A is the same. I noted this on the diagram for George.
>
> **My calls:**
> - I dated the new switches, the new access points and the retirement of the old gear March 7, the day of the swap.
> - Rev 14's footers had no date, though the house rules call for one, so I added it.
> - I put "W. Herrera" as the author of this revision in both files.
> - Revision History lists every change, one per line. Changed cells are yellow, except on the IDF-B port map, which has a note under its title because the whole tab was redone.
> - The IDF-A and IDF-C port maps have no changes.
>
> Files are in /work/output:
> - SFC_Network_Documentation_Rev15.xlsx
> - SFC_Network_Diagram_Rev15.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every port in the swapped closet matches the switch's own output and the patch sheet. The rest of the book was updated to match, the port map prints readably on 11x17, and the diagram is clear and current.
- **Nothing** (counts). The IDF-B port list matches what the switches reported, and the changes carry through the rest of the book and the diagram. The closet sheet prints at readable size on 11x17, and the diagram is easy to follow.
- **Nothing**. The port list, addresses, links and equipment records match what the switches reported and Otis's notes. House rules are followed, the electricians' sheet prints clearly on 11x17, and the one-page diagram is current and easy to follow.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook and diagram match the live switch output, patch sheet, notes and packing slip, and follow the house rules. The wiring closet port map prints legibly on two 11x17 sheets, and the diagram is clear for a non-specialist. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every affected tab was updated from the live switch output, and ports, addresses, power figures and links agree across the workbook and diagram. | Every swap change is carried through all the affected tabs, matches the live switch output, and follows Otis's house rules closely. | It carries the switch swap correctly through every affected tab, following live switch output and the house rules, including the exceptions most people would miss. |
| What holds it back | The closet port map is still a dense 13-column table in modest type, so reading it taped to a door takes some effort. | The port map's 11-point text in 13 columns is only moderately large for reading while standing at a closet door. | The closet port map is still a dense 13-column table, and no short cover note tells Rebecca what was found or remains open. |
| Why this grade | I checked it against the switch logs, patch sheet and packing slip and found no errors. It follows the house rules, prints one switch per 11x17 sheet, and explains the network in plain words. Most professionals would miss something. | Ports, addresses, serials, links and rack positions agree with the switch logs and notes. The electricians' map prints one switch per 11x17 sheet, and the diagram explains itself in plain words. Most professionals would miss several of these knock-on updates. | Every port, address, link and rack position I checked matches the switch records. The closet map prints cleanly on two 11x17 sheets, and the diagram is plain enough for a non-specialist. Most professionals would miss a few knock-on changes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The port map, addresses and links match the saved switch output, and the closet copy and diagram print clearly at the size asked. The change log omits two cable-manager changes, but the rack drawing shows both correctly.
- **Nothing** (counts). The port map matches what the switch reported, the closet copy prints large and clear, and the diagram is current. The change log omits two cable-manager moves, but the rack drawing shows them correctly, so nobody is misled.
- **Nothing**. The workbook and diagram match the saved switch output, patch sheet and Otis's notes, and the closet copy prints large and clear. The two unlogged cable manager changes are shown correctly in the rack drawing, so nobody is misled.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change log skips two small rack changes in the IDF-B closet: one cable manager moved down a slot and a new one was added. The cover message says every change is listed. The rack drawing itself shows both correctly. *(missing)*

The verdict: The workbook and diagram are accurate, complete and ready to use: every port, address, device and link checked matches the switch records, and the closet sheet prints clearly on 11x17. The only slip is two cable-manager changes missing from the change log.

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
| What it does best | It carries the switch swap correctly through every affected tab, matching the live switch output and following the house rules closely. | Every affected tab, port, address and link was updated to match the live switch output, following the house rules closely. | It carries the switch swap correctly through every affected tab and the diagram, matching the live switch output and following Otis's house rules. |
| What holds it back | The change log omits two small cable manager changes, although the message says every change is listed. | The change log omits two small cable manager changes, though the message says every change is listed. | The change log leaves out two small cable manager changes in the IDF-B rack, though the message says every change is listed. |
| Why this grade | Both documents are ready to use. The records match the live equipment, the closet sheet prints large enough to read, the diagram is clear to a non-specialist, and real risks are flagged. Only a trivial log omission was found. | Both documents are correct, complete and ready to use. The closet sheet prints large enough to read standing, the diagram is explained in plain words, and real risks are flagged. Most professionals would miss several of these updates. | Every record affected by the swap was updated correctly, the closet sheet prints large and readable, and the diagram is plain enough for a non-specialist. It also flags real risks. Most professionals would miss several of these details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- IDF-B port map: compared all 104 ports by script with 'show interfaces status', 'show power inline' and CDP phones. Status, VLAN, voice, speed and PoE all match.
- IDF-B port map: jack, location, device and hostname on every patched port match Otis's patch sheet, including the moves to Gi2/0/43 and Gi2/0/44. Useful Rev 14 notes were carried over.
- Counts: 83 in use, 4 patched, 8 spare, 1 fault, 96 in total. The Closet Summary formulas, the diagram (87 of 96) and the message all agree.
- PoE: 152.0 + 288.2 = 440.2 W used and 2 x 740 = 1480 W budget. Both are right.
- IP Register: the VLAN 60 addresses, new AP addresses, PRN-LBL-05 and the stack's management MAC match the core ARP and stack MAC tables. Released rows follow house rule 9.
- Device Inventory and Retired Equipment: serials, asset tags, rack units, warranty end 2029-02-28, UPS battery and disposal locations match the notes and packing slip.
- Uplinks, Fiber Plant, VLANs and the MDF port map: L-07, L-08 (removed), L-12, Po2, the allowed VLAN list and the NVR01 port match the core log.
- Rack elevation for IDF-B matches Otis's notes: U19, U18, U17, U16, U13, U12 and U5.
- Cell-by-cell comparison with Rev 14: no unintended changes. The old yellow is cleared, changed cells are yellow, and footers carry Rev 15 and the date.
- Rendered the IDF-B tab: two landscape 11x17 pages, one per switch, 11-point text, headings repeated, nothing cut off. Rev 14 printed at about 5.9 points, as the message says.
- Diagram: one 17 x 11 inch page. Links, ports, addresses, VLANs, AP and camera counts and fiber lengths are correct, with no overlaps or unreadable text.
- Message claims checked against the logs: six empty SFP+ ports not shut and in VLAN 1, the core's spares shut, and both IDF-B uplinks in cable FC-B. All true.

Inspector 2:

- IDF-B port map: compared all 104 rows by script with the switch's status, VLAN, PoE and MAC output. Status, VLAN, voice, speed and PoE all match.
- IDF-B port map against Otis's patch sheet: every jack, location, device and hostname matches, including the B1-36, B2-16 and B3 exceptions.
- IDF-B counts: 83 In use, 4 Patched, 8 Spare and 1 Fault, out of 96. The Closet Summary formulas, cached values, message and diagram (87 of 96) all agree.
- PoE: member 1 at 152.0 W plus member 2 at 288.2 W gives 440.2 W used, and the budget is 1480 W. Both match the book.
- IP Register against the core ARP tables for VLANs 30, 50, 60 and 99: every in-use MAC matches except SCL-DOCK-02, which is out for calibration as noted. No released address is live.
- Device Inventory and Retired Equipment: serials, asset tags, rack units, 2029-02-28 support end and disposal match the packing slip and notes.
- Uplinks, Fiber Plant, MDF port map and VLANs: L-07, L-12, L-08 Removed, Po2 and VLAN 60 match the core and stack output.
- Rev 14 to Rev 15 comparison: no unintended changes. Useful old notes were kept, the IDF-A and IDF-C maps are unchanged, the old yellow was cleared and the new yellow is in the right places.
- Print test in LibreOffice: the IDF-B map prints on two 11x17 landscape sheets, one per switch, in 11 pt with nothing clipped. Rev 14 printed at about 5.7 pt.
- Diagram: one 17 x 11 in page, legible with no overlaps. Links, ports, addresses, AP and camera counts, VLAN table, revision and date are all correct.
- Message claims on the six open SFP+ ports in VLAN 1, the shared fiber cable and the undated Rev 14 footers were checked and are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. IDF-B port map covers one stack, JST-IDFB-ASW01, with 96 access ports: 83 In use, 4 Patched, 8 Spare, 1 Fault (91% assigned), plus 8 uplink ports of which Te1/1/1 and Te2/1/1 are in use. Follows from the patch sheet joined to 'show interfaces status'. Spares: Gi1/0/5, 12, 21, 24, 30, 36 and Gi2/0/35, 36. Site total becomes 312 access ports: 179 In use, 4 Patched, 128 Spare, 1 Fault.
   - The work **agrees**
2. Ports that differ from the one-to-one plan: palletizer HMI (jack B2-16) is on Gi2/0/43 because Gi2/0/16 has a bent pin and is Fault; AP-FIN-02 (jack B1-36) is on Gi2/0/44. New entry SIGN-BRK-01 on jack B1-39, Gi1/0/39, VLAN 10. ST1-PLC (B1-24) and CARRIER-PC (B2-35) come off. The four Patched ports are Gi1/0/20, Gi1/0/26, Gi2/0/5 and Gi2/0/19. Confirmed by the MAC table.
   - The work **agrees**
3. IDF-B PoE: 1480 W budget (2 x 740), 440.2 W used (152.0 on member 1, 288.2 on member 2), read 2026-03-10 from 'show power inline'.
   - The work **agrees**
4. Uplinks: L-07 is now 10G on FC-B strands 1-2, core Te1/1/2 to stack Te1/1/1; new L-12 is 10G on FC-B strands 3-4, core Te2/1/2 to stack Te2/1/1; both in LACP Po2 carrying VLANs 10,20,30,50,60,99. L-08 stays listed as Removed 2026-03-07. The MDF port map changes on core Te1/1/2, Te2/1/2 and Gi1/0/14 (NVR01, VLAN 30 to 60), and Fiber Plant strands 3-4 become in use.
   - The work **agrees**
5. New VLAN 60 CCTV, 10.20.60.0/24, gateway 10.20.60.1, no DHCP, on Po2 only. NVR01 is 10.20.60.10 and the ten IDF-B cameras are .11 to .20. CAM-PRS-01 and CAM-PRS-02 on IDF-A stay in VLAN 30.
   - The work **agrees**
6. IP Register: nine addresses become Available (10.20.30.20, .58, .81 to .86 and 10.20.99.22) and fifteen rows are added (10.20.60.10 to .20, AP-FIN-03 / AP-DOCK-02 / AP-SHP-02 at 10.20.99.55 / .56 / .57, and PRN-LBL-05 at 10.20.50.46, found by matching its MAC AC:3F:A4:86:93:71 on Gi2/0/42 to the core ARP table). The MAC for 10.20.99.21 changes to 4C:EC:0F:7A:1C:C7.
   - The work **agrees**
7. Device Inventory gains SFC-N-061 (JAE29410Q7M, U19) and SFC-N-062 (JAE29410QBX, U18), support to 2029-02-28, and APs SFC-N-063 to SFC-N-065; UPS-IDFB battery becomes 2026-03. SFC-N-014 (cold spare, MDF cage), SFC-N-015 and SFC-N-022 (both April e-waste) move to Retired Equipment. IDF-B rack: U19 and U18 switches, U17 and U16 cable managers, U13 panel B3, U12 cable manager, U5 empty shelf.
   - The work **agrees**
8. Diagram Rev 15, 2026-03-16: one IDF-B box (C9200L-48P-4X stack of 2, 10.20.99.21) on 2 x 10G Po2, 87 of 96 access ports assigned, 7 APs and 10 cameras; ASW02 and L-08 gone, VLAN 60 in the table, NVR01 shown in VLAN 60. The rest is unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
