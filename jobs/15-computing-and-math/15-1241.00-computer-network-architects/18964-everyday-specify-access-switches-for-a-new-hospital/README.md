# Specify access switches for a new hospital

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18964

> **O\*NET task:** Determine specific network hardware or software requirements, such as platforms, interfaces, bandwidths, or routine schemas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the port, power, and uplink needs of four telecom rooms in a new animal hospital and choose the switches and parts that meet them. |
|:---|:---|
| Employer (invented) | Arroyo Crest Veterinary Specialists, San Jose, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Kowalski, Director of IT  
> **To:** Wei Coleman, Network Architect  
> **Cc:** Leticia Baker, Purchasing  
> **Date:** Monday, March 16, 2026  
> **Subject:** Access switch requirements for Berryessa
>
> Hi Wei,
>
> Good news: Guadalupe has issued the final drop schedule for the new Berryessa hospital, so we can settle the access switches. Could you work out what each of the four telecom rooms needs (TR-1W, TR-1E, TR-2 and the annex, TR-A)?
>
> Please send me one Excel workbook with:
>
> - The requirement for each room: ports by type, PoE load, and uplink speed, with the working behind each number so I can follow it.
> - The hardware and software that meets it, room by room: switch models, power supplies, uplink modules, stacking cables, optics or direct-attach cables, and licenses. Please add a line on why wherever the choice wasn't obvious.
> - One combined list of Norvane part numbers and quantities for the whole site, including the spares we keep. Leticia will send that sheet by itself to Jin Greene at Bayline Network Supply for a quote, so it needs to make sense without the rest. No prices needed from you.
>
> The core pair is already on order: two NV6500s with plenty of free SFP28 ports and the MACsec license. It comes without optics or cables, so please include the core end of every uplink in your list.
>
> Everything you need is attached: the drop schedule, our endpoint data, the switching standard, Norvane's ordering guide, the telecom room and fiber sheet, and Aisha's note on imaging transfer times.
>
> Thursday end of day would be wonderful. Leticia wants the request with Jin on Friday so the switches arrive well before we open in August.
>
> Thank you for taking this on. I know it landed on top of a busy month.
>
> Latoya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Berryessa\_Endpoint\_Data.xlsx](inputs/Berryessa_Endpoint_Data.xlsx) · Excel workbook, 7 KB
- [GSC-25-1187\_Drop\_Schedule\_RevC.xlsx](inputs/GSC-25-1187_Drop_Schedule_RevC.xlsx) · Excel workbook, 25 KB
- [Imaging\_transfer\_targets.eml](inputs/Imaging_transfer_targets.eml) · email, 2 KB
- [NET-04\_Access\_Switching\_Standard\_v3.2.docx](inputs/NET-04_Access_Switching_Standard_v3.2.docx) · Word document, 38 KB
- [Norvane\_NV4300\_Ordering\_Guide.pdf](inputs/Norvane_NV4300_Ordering_Guide.pdf) · PDF, 6 KB
- [T-601\_Telecom\_Rooms\_and\_Backbone\_RevC.pdf](inputs/T-601_Telecom_Rooms_and_Backbone_RevC.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Berryessa\_Access\_Switch\_Requirements.xlsx](output/Berryessa_Access_Switch_Requirements.xlsx) · Excel workbook, 61 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Latoya, the Berryessa workbook is ready. It has the requirement for each room with its working, the hardware room by room, and the combined parts list for Jin. The site needs nine switches.
>
> | | TR-1W | TR-1E | TR-2 | TR-A |
> |---|---|---|---|---|
> | Multigig ports needed | 16 | 27 | 10 | 5 |
> | 1 Gb/s ports needed | 111 | 80 | 78 | 15 |
> | PoE needed | 1,537 W | 1,460 W | 1,010 W | 396 W |
> | Uplinks | 2 x 10G | 2 x 25G | 2 x 10G | 2 x 10G |
> | NV4300 switches | 2 x 48M, 1 x 48P | 1 x 24M, 1 x 48M, 1 x 48P | 2 x 48M | 1 x 24M |
> | Power supplies | 6 x 1100 W | 6 x 1100 W | 4 x 1100 W | 2 x 715 W |
>
> Port and PoE figures include the standard's 20% growth.
>
> **Choices that may surprise you**
> - **TR-1E needs 25G because of morning rounds.** On one 10G uplink, eight stations opening CTs together would take about 15 seconds, against Aisha's target of 10. The uplinks use the single-mode fiber because the run is 118 m and the multimode 25G optic reaches only 100 m.
> - **TR-2 gets two multigig switches.** One would have enough ports, but it would carry every access point on the floor, and our standard allows no more than half.
> - **The annex needs the higher license tier (Plus).** Its fiber leaves the building, so it must be encrypted. Every other switch uses Base.
>
> **Please check**
> - **Does the core's MACsec license cover 256-bit encryption?** I assumed it does. The core's ordering guide wasn't in the package, and the annex link depends on it.
> - **Do you expect to move any of the 10G rooms to 25G later?** I assumed not and chose the 10G uplink module. The 25G module also runs at 10G, so if you do, change it before the quote goes out.
>
> **For Leticia**
> - The "Quote request" sheet stands alone, with no links to the other sheets and the spares already included. It asks Jin for lead times and when the five-year license term starts.
> - It gives the delivery location only as San Jose, because I didn't have the street address. Please add it before sending.
>
> The Phase 2 space on floor 2 isn't counted, as our standard requires, but its eight desks and two access points fit within the growth allowance.
>
> Files are in /work/output:
> - Berryessa_Access_Switch_Requirements.xlsx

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

- **Nothing**. The device counts, power, link speeds and parts all agree with the source documents and the company standard. The quote sheet adds up, includes spares and core-end parts, and can go to the supplier on its own.
- **Nothing** (counts). Port, power and uplink figures follow the hospital's own standard and match the drop schedule. The equipment fits each room, and the supplier's list agrees with the room lists, spares and core ends included.
- **Nothing**. Device counts, power, uplinks, switch choices and part totals all agree with the source documents and the company standard. The quote sheet makes sense by itself and can go to the supplier now.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly sizes all four rooms, shows its working, explains the less obvious choices, and gives a parts list that stands alone and matches the room-by-room quantities. Checked against the drop schedule, standard and ordering guide, it contains no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every room's ports, power and uplinks trace by live formula from the drop schedule to a correct, cross-checked parts list ready for the reseller. | Every port, power and uplink figure traces from the drop schedule to a correct parts list that the supplier can quote from directly. | Every room's ports, power and uplinks trace by live formula to the drop schedule, and the resulting parts list is complete and correct. |
| What holds it back | Nine dense sheets with small print are more than the director needs, and a few summary lines are terse. | Nine sheets with dense supporting tables are more than the director needs, though the summary page offsets this. | The working sheets are dense, and the quote quantities are typed in rather than linked to the room-by-room list. |
| Why this grade | The order list is right, including easily missed points such as faster imaging links, single-mode fiber, annex encryption and core-end optics. The working is easy to follow, and the quote sheet can go out as it stands. | It catches the traps many would miss: faster imaging uplinks, fiber distance limits, 120-volt power, splitting access points and annex encryption. The counts match the source files, and the quote sheet stands alone. | It avoids the traps that catch many professionals: access points split across switches, fiber reach, 120-volt power and annex encryption. The order totals add up, and the quote sheet can go straight to the supplier. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Device counts match the cabling schedule, every room's equipment follows the company standard, and the supplier list adds up with spares and core ends included. The missing street address and encryption assumption are plainly flagged and don't block a quote.
- **Nothing** (counts). Device counts match the drop schedule, the switches, power and links follow the company standard, and the parts list adds up. The quote sheet stands alone; the missing street address is flagged and doesn't stop a quote.
- **Nothing**. Device counts, power, link speeds and equipment choices match the source documents and company standard. The parts list adds up, includes spares and core-end parts, and stands alone for the supplier. Remaining assumptions are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly sizes all four rooms, explains its choices, and gives a complete parts list that the supplier can quote from on its own. The counts, power, link speeds and quantities all match the source files, and no mistakes were found.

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
| What it does best | Every switch, power supply, optic and license traces back to the drop schedule and the standard, and rejected alternatives are shown with reasons. | Every room's ports, power and uplinks are worked out correctly from the source files and traced through to a parts list that reconciles. | Every port, power and uplink figure traces from the drop schedule to a correct, complete parts list that avoids all the hidden traps. |
| What holds it back | The quote sheet lacks a street address, reply contact and firm delivery date, so Purchasing must finish it before sending. | The delivery address and the core's encryption license are left for others to confirm before the quote request goes out. | The quote sheet lacks a street address and firm delivery date, and the supporting sheets are dense for a director to follow. |
| Why this grade | It gets all the tricky choices right, including faster links for imaging, the right fiber, split access points and annex encryption. The parts list adds up and stands alone, and the working is easy to follow. | It catches every trap in the files: the imaging rush, the fiber distance limit, the 120-volt room, the access point split and annex encryption. The order list is correct and ready to send once the address is added. | The equipment list is correct and ready to send for a quote. It catches subtleties many would miss, such as fiber reach, access point sharing and annex encryption, shows its working, and flags the one real uncertainty. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted all 337 rows of the drop schedule by room, device and status: 105/88/73/16 active devices, matches. The workbook's copy of the schedule is identical to the source.
- Recalculated ports with 20% growth: multigig 16/27/10/5 and 1 Gb/s 111/80/78/15, matches.
- Recalculated PoE at 802.3 class wattage plus 20%: 1,537.2/1,459.7/1,010.4/395.5 W, matches.
- Recalculated the 20:1 uplink test: 8.76/8.94/6.25/1.42 Gb/s needed, matches. Imaging at rounds needs 14.63 Gb/s at 70% of line rate, so TR-1E needs 25G; correct.
- Worked through the switch combinations against NET-04 section 4 (fewest switches, then total ports, then multigig ports, and the half-of-access-points rule): the chosen mix is right in all four rooms.
- Checked power supply sizes against the redundant PoE budgets, per stack and per switch, and against room voltage: 1100 W in the three stacks and 715 W in TR-A are correct.
- Checked UPS load, breaker amps and rack space against T-601: all rooms fit and the figures agree.
- Checked optics and cables against reach, fiber type and the core ends: 25G-LR on F-02, 10G-SR on F-03, 10G-LR on F-04 and 3 m DAC in TR-1W are all correct.
- Checked license tiers, five-year terms, stacking cable counts and the spares rule: correct, with Plus needed only in TR-A for MACsec.
- Added up the room lists against the Quote request sheet: all 15 part numbers and quantities agree, spares are included, and the sheet has no links to other sheets.
- Checked the Phase 2 claim for TR-2: 10 multigig ports, 73 1 Gb/s ports and 988 W fit within the growth allowance; true.
- Checked the message's figures and statements against the workbook and inputs: consistent.
- Viewed the page images of the Summary, Requirements, Hardware, Quote request, Imaging, Switch choice, Device split and Parts sheets: readable, with no cut-off text or error values.

Inspector 2:

- Recounted all 337 drop schedule rows by room, device code and status: 105 / 88 / 73 / 16 active devices, matching the workbook. The copied drop sheet is identical to the source.
- Recalculated multigig and 1 Gb/s ports with 20% growth: 16/111, 27/80, 10/78 and 5/15. All match.
- Recalculated PoE by 802.3 class with 20% growth: 1,537.2 / 1,459.7 / 1,010.4 / 395.5 W. All match.
- Recalculated imaging speeds: reading stations need 2.5 Gb/s, modalities 1 Gb/s, and eight CTs together need 14.63 Gb/s. TR-1E therefore needs 25G.
- Recalculated oversubscription on one surviving uplink: 8.76 / 8.94 / 6.25 / 1.42 Gb/s needed. The other three rooms are fine at 10G.
- Checked the switch mixes against the standard's order of fewest switches, then total ports, then multigig ports, plus the half-of-access-points rule. All four choices hold.
- Checked power supply sizes against the redundant PoE budgets, room voltages, UPS ratings and breakers, both per stack and per switch on the Device split sheet. All pass.
- Checked optics and cables against fiber type and reach: 118 m needs 25G-LR, 64 m takes 10G-SR, 210 m takes 10G-LR, and 2.4 m takes the 3 m DAC. Both ends are counted.
- Checked licenses, MACsec for the annex, ring stacking cables and section 7 spares. All correct.
- Added up the room hardware by part number against the Quote request. All 15 lines agree, and part numbers and descriptions match the ordering guide.
- Recalculated the whole workbook in LibreOffice: no errors and no changed values. Viewed page images of every sheet, and nothing was cut off or unreadable.
- Checked the statements in the message against the workbook and inputs, including the Phase 2 growth claim and the open points it flags. They are accurate.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ports needed, counting Active jacks only, with 20% growth rounded up per type (multigig + 1 Gb/s): TR-1W 13+92 -> 16+111 = 127; TR-1E 22+66 -> 27+80 = 107; TR-2 8+65 -> 10+78 = 88; TR-A 4+12 -> 5+15 = 20. Multigig covers APs, PTZ cameras (Class 6) and the 8 reading stations.
   - The work **agrees**
2. PoE load by class allocation, opening day -> with 20% growth: TR-1W 1,281.0 -> 1,537.2 W; TR-1E 1,216.4 -> 1,459.7 W; TR-2 842.0 -> 1,010.4 W; TR-A 329.6 -> 395.5 W.
   - The work **agrees**
3. Switches: TR-1W 2 x 48M + 1 x 48P; TR-1E 1 x 24M + 1 x 48M + 1 x 48P; TR-2 2 x 48M (48M + 48P has enough ports but puts every AP on one switch); TR-A 1 x 24M. Nine switches: 5 x NV4300-48M, 2 x NV4300-48P, 2 x NV4300-24M.
   - The work **agrees**
4. Power supplies: 1100 W pairs in TR-1W, TR-1E and TR-2, because the 715 W redundant budgets total only 1,277, 1,287 and 840 W; 715 W pair in TR-A (430 W against 395.5 W). 1600 W cannot run on 120 V in TR-1E or TR-A. Order 17 x 1100 W and 3 x 715 W including one spare of each.
   - The work **agrees**
5. Imaging speeds: reading stations need 2.5 Gb/s ports (1,600 MB in 10 s = 1.28 Gb/s, or 1.83 Gb/s at 70% of line rate). All modality senders fit 1 Gb/s; the highest is CT at about 305 Mb/s of line rate.
   - The work **agrees**
6. Uplinks: 2 x 10G for TR-1W, TR-2 and TR-A (growth edge bandwidth / 20 = 8.76, 6.25 and 1.42 Gb/s on one surviving link). TR-1E needs 2 x 25G: the 20:1 test gives only 8.94 Gb/s, but eight CT opens at once need 10.24 Gb/s of payload, about 14.6 Gb/s of line rate.
   - The work **agrees**
7. Uplink media: TR-1E uses SFP-25G-LR on the OS2 cable, since 118 m is beyond the 100 m reach of 25G-SR on OM4; TR-2 uses SFP-10G-SR on OM4 at 64 m; TR-A uses SFP-10G-LR on OS2 at 210 m; TR-1W uses DAC-10G-3M (2.4 m path). Order 5 of each optic (4 in use + 1 spare) and 2 DACs.
   - The work **agrees**
8. Other parts: 5 x NV-UM-4X, 2 x NV-UM-2Y, 8 x NV-STK-50CM. Five-year licenses: 7 x 48-port Base, 1 x 24-port Base, and 1 x 24-port Plus for TR-A, whose fiber leaves the building and needs MACsec.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
