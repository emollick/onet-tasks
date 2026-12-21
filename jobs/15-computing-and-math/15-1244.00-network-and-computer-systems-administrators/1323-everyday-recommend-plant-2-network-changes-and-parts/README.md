# Recommend Plant 2 network changes and parts

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › everyday assignment for O\*NET task 1323

> **O\*NET task:** Recommend changes to improve systems and network configurations, and determine hardware or software requirements related to such changes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a factory's switch configurations after two outages, write the recommended changes with configuration lines, and list the parts to buy within budget. |
|:---|:---|
| Employer (invented) | Maumee Magnet Wire Company, Fort Wayne, IN |
| To hand over | Word change recommendation with configuration lines, and Excel parts list |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Plant 2 network huddle, Thurs Dec 10**  
> Me, Sean, Kwame, Clyde (left at half past for the ovens thing)
>
> - Nov 19 and Nov 30 both came up again. Clyde doesn't want to hear "the whole plant" about one dead box or one packing bench ever again.
> - DS-02 has sat there since we bought it with no closets on it. Finish the job. Any closet should ride through losing DS-01, gateways and the ESX box included.
> - No new switches, and we're not speeding anyone up. The second link just matches the first.
> - Sean's worried about the warehouse fiber. If it can't be done the normal way, say what you'd do instead.
> - Kwame: please don't break the ovens' terminals on a production day. Plant is down Dec 24 to Jan 3, so we get Wed Dec 30, all day.
> - Money: Clyde has \$10,000 left in this year's maintenance budget, before tax. Anything over is a capital request, so spring.
>
> **ACTION (you):** write up what we should change at Plant 2 and what we need to buy.
>
> 1. A Word doc for the change board, which is Wei, Julia and Clyde. Put a short bit up front that Clyde can follow, then the changes in the order we'd do them on the 30th. Actual config lines per switch please, Sean will be pasting from it. NET-STD-04 section 9 is what Wei wants for each one. While you're in the configs, pick up anything else that's off standard.
> 2. An Excel parts list for Betty so she can cut the PO: part number, qty, price, total, and which link or switch each thing is for. Use what's on Sean's shelf first, but leave us our spares.
>
> Both by Tuesday noon please. Board is Wednesday morning, Betty orders that afternoon.
>
> Sean pulled the configs and show output on the 8th. His fiber schedule, shelf count and one-line are in the folder, plus the two tickets, the standard and Jessica's quote from Kessler.
>
> Thank you!! Sorry for the scatter.
>
> Deborah Sanchez  
> Network & Infrastructure Manager, Maumee Magnet Wire Company  
> d.sanchez@maumeemagnetwire.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Kessler\_quote\_KD-61847.pdf](inputs/Kessler_quote_KD-61847.pdf) · PDF, 4 KB
- [NET-P2-01\_one-line\_revF.pdf](inputs/NET-P2-01_one-line_revF.pdf) · PDF, 37 KB
- [NET-STD-04\_Plant\_Switching\_Standard\_r3.docx](inputs/NET-STD-04_Plant_Switching_Standard_r3.docx) · Word document, 39 KB
- [P2\_fiber\_schedule.xlsx](inputs/P2_fiber_schedule.xlsx) · Excel workbook, 12 KB
- [P2\_incident\_tickets\_Nov2026.pdf](inputs/P2_incident_tickets_Nov2026.pdf) · PDF, 4 KB
- [P2\_running-configs\_2026-12-08.txt](inputs/P2_running-configs_2026-12-08.txt) · text, 78 KB
- [P2\_shelf\_count.csv](inputs/P2_shelf_count.csv) · CSV table, 1 KB
- [P2\_show-output\_2026-12-08.txt](inputs/P2_show-output_2026-12-08.txt) · text, 54 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Plant2\_Change\_Request.docx](output/Plant2_Change_Request.docx) · Word document, 231 KB
- [Plant2\_Parts\_List.xlsx](output/Plant2_Parts_List.xlsx) · Excel workbook, 14 KB

Plant2\_Change\_Request.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Plant2_Change_Request.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Plant2_Change_Request.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah, the change request and Betty's parts list are ready. The order comes to **\$7,684.50 before tax**, which leaves \$2,315.50 of Clyde's \$10,000.
>
> **What the plan does**
> - **Second links:** every closet gets a link to each distribution switch, at the speed it has now. One ESX card moves to DS-02, and DS-02 can take over every gateway.
> - **November 19:** DS-01 had only one power supply, so it gets a second. The last step on the 30th turns DS-01 off on purpose to prove the rest.
> - **November 30:** the packing closet's loop protection was off, and a setting on the bench ports hid the loop from the switch. We fix that and repeat the mistake at bench 5 to test it.
> - **Warehouse:** Sean is right, there are only two strands and both are in use. Single-strand optics turn each strand into its own link. A cut yard cable would still take the warehouse down.
> - **Order of work:** spanning tree gets fixed before any second link goes in. The ovens' closet switch is the root for most of the plant today, so lighting links first would push traffic through it.
>
> I ran the config lines against Sean's December 8 pull in a script, not on real switches. The end result matches NET-STD-04. Each back-out restores what was there, except a few fixes it deliberately leaves in.
>
> **What needs attention**
> 1. **Order dates:** the warehouse optics take six business days. Ordered on the 16th, they land December 24, the first day of the shutdown, so someone has to receive them. The last safe order day is Friday, December 18. I read Kessler's lead times as delivered, not shipped, so Betty should confirm with Jessica.
> 2. **A second person on the 30th:** the warehouse change needs someone at each end.
> 3. **Fire alarm:** two strands in the wire drawing cable are the live fire alarm loop. The plan uses a different pair there, and the document says so in bold.
> 4. **January 4:** most machines will be off on the 30th, so check the packing and maintenance closets for tripped ports at first shift.
>
> The document also lists checks for Sean and Diane to finish before the 30th. I set two limits you can change: start the final test by 3:00 pm, and back out the warehouse change if its first link isn't up in 30 minutes.
>
> Files are in output/:
> - Plant2_Change_Request.docx
> - Plant2_Parts_List.xlsx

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

- **Nothing**. The order quantities, prices, cable choices and switch commands agree with the supplied records and the company standard. The three known slips are in background or summary wording and change nothing anyone buys, approves or does on the day.
- **Nothing** (counts). The plan covers every wiring closet, the commands and cabling match the site records, and the order is correct and under budget. The three known slips are wording errors that change no step, purchase or decision.
- **Nothing**. The order, prices, fiber choices and switch commands match the source files, and every change has checks and a way back. The three known slips are small wording errors that alter no purchase, step or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The summary table lists only DS-02 and the warehouse switch for Change 11. The work also swaps a fiber part in the main switch, DS-01, so DS-01 belongs in that row. The detailed steps are correct. *(missing)*
2. Change 1 says the power supply now in the main switch is the one that failed on November 19. The ticket shows a warranty replacement went in by December 2. The case for adding a second supply still holds. *(fact or figure)*
3. The follow-up list tells Sean to update the network drawing to show no machine-controls network in the packing closet. The current drawing already shows that, so this item needs no change. *(fact or figure)*

The verdict: This is a sound, ready-to-use plan: every closet gets a working second link, the warehouse fiber problem is solved, and the \$7,684.50 parts order is correct and under budget. Its only faults are three small record-keeping slips that would not affect the work.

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
| What it does best | Safely ordered, paste-ready steps for every switch, each with checks and back-out, plus a sound single-strand fix for the warehouse, all under budget. | It gives twelve correctly ordered changes with paste-ready settings, live failover tests and undo steps, and avoids traps such as the fire alarm fiber. | It orders twelve changes safely, each with paste-ready settings, checks and undo steps, and solves the warehouse fiber problem within budget. |
| What holds it back | A few small record slips, such as leaving DS-01 out of the Change 11 summary row and misnaming which power supply failed. | A few small record slips, such as leaving DS-01 out of the Change 11 summary row and misdescribing which power supply failed. | A few small record slips, such as a summary row missing one switch and a wrong note about which power supply failed. |
| Why this grade | It solves both outages within budget, avoids the traps in the files such as the live fire alarm fiber, and gives the board, technician and buyer each what they need. The slips are harmless. | The board could approve it, the technician could work from it and purchasing could order from it as it stands. It solves the warehouse fiber problem within budget, and its few slips change nothing on the day. | The board can approve it, the technician can paste from it, and purchasing can order from it. It avoids the live fire alarm fiber, catches hidden faults and stays under budget. The slips found change nothing on the day. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The plan, settings, parts and total agree with the plant's records and fit the budget. The known slips are small wording errors in a summary table and one background sentence; they change no step, purchase or decision.
- **Nothing** (counts). The parts, prices and switch commands match the source files, and every change has a check and a way back. The slips are in summary or background wording; the detailed steps people will follow are right.
- **Nothing**. The plan, switch commands, parts and prices match the source files and the company standard. The three known slips are small wording errors in descriptions; they change nothing that is bought, approved or done on the day.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The summary table says the final switch-off test needs every earlier change in place. The rules for the day say to start it by 3:00 pm with whatever has passed. The table should say the same as the rules. *(reasoning or advice)*
2. The summary table leaves the main switch, DS-01, off the list of equipment touched by the warehouse change. The detailed steps correctly swap an optic in DS-01, so it should be listed. *(missing)*
3. Change 1 says the power supply now in DS-01 is the one that failed on November 19. The ticket shows a warranty replacement was fitted by December 2. Adding a second supply is still right. *(fact or figure)*

The verdict: A thorough, usable plan: the links, switch settings, back-out steps and \$7,684.50 parts order all match the plant's records and standard. Its only faults are three small wording slips in the summary table and the background to Change 1, none of which affects the work.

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
| What it does best | Puts changes in a safe order with paste-ready config, checks and back-outs, and solves the two-strand warehouse link within budget. | Puts changes in a safe order with paste-ready config, checks and back-outs, and catches hidden traps such as the fire alarm strands and spanning tree root. | It sequences twelve paste-ready changes safely, each with checks and back-out steps, and avoids traps like the fire alarm fiber and two-strand warehouse cable. |
| What holds it back | The summary table disagrees with the detailed steps in two small places, and the document is long at 25 pages. | The summary table disagrees with the detailed steps in two small places, and one line misstates which power supply failed. | Small inconsistencies in the summary table, such as the final test's prerequisites and DS-01 missing from the warehouse change. |
| Why this grade | It catches the traps most people would miss: the fire alarm fiber, the broken strand, switch order, hidden gateway faults and delivery dates. The parts order is right and under budget. The only slips are harmless wording. | Both files can be used as they are. The plan fixes both outages, solves the warehouse fiber problem, stays under budget and keeps spares. The only errors are small wording slips that would not affect the work. | The plan fixes both outages, stays well under budget, gives exact commands with tests and undo steps, and supplies a purchase list ready to order. Its few slips are harmless; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the parts need from the inventory, fiber schedule, shelf count and standard before comparing: 5 SR, 5 SX, 3 BX-D, 3 BX-U, 1 NM-8X, 1 power supply, 6 OM3, 2 OM1 and 4 simplex OS2 jumpers. All quantities match the PO.
- Recalculated the order from quote KD-61847: \$7,684.50, leaving \$2,315.50. It matches the workbook, the Word document and the message.
- Checked part numbers, unit prices and lead times against the quote: all match.
- Recomputed delivery dates with Dec 25 and Jan 1 closed: BX optics ordered Dec 16 land Dec 24, and ordered Dec 18 land Dec 29. Both are as stated.
- Compared all eight running configs with NET-STD-04: every deviation I found is in the off-standard table and is fixed in a change.
- Read every config block and back-out line by line against the Dec 8 configs: VLAN lists, native VLAN, HSRP, DHCP relay, spanning tree and port numbers are right. Not run on real switches.
- Checked spanning tree costs during Change 9: E1 moves to Gi1/1/2 (cost 5 against 6), then to Gi1/1/1 (cost 4). This is as the document says.
- Checked the link map against the Strands tab: strands, panel ports, lengths and losses are right. The fire alarm strands and the bad strands are avoided.
- Checked the warehouse BiDi plan: D and U ends, strand use, rated distance and spare rule are right.
- Checked incident times, weekdays and dates, and the list of undescribed live ports: all correct.
- Rendered all 25 pages and the PO sheet: nothing cut off or overlapping, and the diagram matches the link map.
- Checked each change for the section 9 items (why, lines, what people notice, check, back-out): all present.

Inspector 2:

- Recalculated the PO: the 9 unit prices match quote KD-61847, the lines sum to \$7,684.50, and \$2,315.50 is left. Correct.
- Reworked quantities from need, shelf count, two-spares rule and moved optics: SR 5, SX 5, BX-D 3, BX-U 3, OM3 jumpers 6, OM1 2, simplex 4. All match.
- Checked lead times by business day: BX optics ordered Dec 16 are due Dec 24. Dec 18 is a safe last order day (due Dec 29). Correct.
- Checked fiber pairs, panel ports, lengths and losses against the strand schedule: the bad strands and the fire alarm strands are avoided. Link map figures match.
- Compared all eight running configs with NET-STD-04 section by section: every deviation I found is in the off-standard table and has a fix.
- Read through the config blocks for each change: ports, VLAN lists, native VLAN, HSRP, relay and spanning-tree values agree with the standard and the current configs.
- Traced spanning-tree path costs for the claim that C1 as root would block Po1, and for E1 choosing Gi1/1/2 as root port before the D1 link is removed. Both are right.
- Read the back-out blocks against the December 8 configs: they restore the earlier state apart from the fixes the document says it leaves in. Not run on a switch.
- Checked section 9 content for all 12 changes: current state and reason, lines, what people notice, check and back-out are all present.
- Viewed the network diagram, the 14 supplied document page images and the 3 workbook page images: readable, and the diagram matches the link map.
- Checked incident facts against the two tickets: times, durations, ports and impact match, except the power supply wording listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Uplinks: every closet gets one link to each distribution switch. New DS-02 links: Te1/0/3 to A1 member 2 (10G SR, dark OM3 pair in FC-P2-01), Te1/0/4 to B1 (10G SR, FC-P2-02 strands 5 and up because 3-4 are the fire alarm), Te1/0/5 to C1 (1G SX on OM1, FC-P2-03 strands 5-6 because 4 is broken), Te1/0/6 to D1 (10G SR, FC-P2-04 dark pair). A1 needs a C9300-NM-8X in stack member 2, which has no uplink module.
   - The work **agrees**
2. IDF-E comes off the daisy chain through IDF-D and goes straight to both distribution switches on the unlit 2022 cable FC-P2-07 (12-strand OM3, avoid bad strand 9), 1G SX on DS-01 Te1/0/8 and DS-02 Te1/0/8. D1 Te1/1/4 is then shut and VLAN 40 pruned from D1's trunk.
   - The work **agrees**
3. IDF-F has only two single-mode strands, both in use. Convert to two single-strand 1G BiDi links (GLC-BX-D and GLC-BX-U, one strand to each distribution switch), about \$1,900 with spares, instead of the \$14,650 new cable that cannot start before April and breaks the \$10,000 limit. Both links still share one cable path.
   - The work **agrees**
4. DS-02 cannot take over today: VLANs 50 and 80 are missing from its database, its SVIs and Po1 on both sides; its VLAN 30 SVI has no DHCP relay. VLAN 80 has no HSRP: DS-01 holds 10.42.80.1 as a real address and must become .2 with .1 virtual, DS-02 .3. DS-02 VLAN 40 priority 120 must go back to default. F1's default gateway must move from 10.42.10.2 to 10.42.10.1.
   - The work **agrees**
5. Spanning tree: access switch P2-AS-C1 is root for VLANs 10, 20, 30, 40, 60 and P2-AS-D1 for 50 and 80, because no priorities are set. Set DS-01 to 4096 and DS-02 to 8192 before lighting the new uplinks. E1 runs pvst and must move to rapid-pvst.
   - The work **agrees**
6. Nov 30 loop: D1 Gi1/0/25-36 have 'spanning-tree bpdufilter enable', and D1 has no BPDU guard default, errdisable recovery or storm control. Remove the filter and add the standard access-port lines. E1 lacks the same guard, recovery and storm-control lines.
   - The work **agrees**
7. Other fixes: second power supply for DS-01 slot B; move P2-ESX-01 vmnic3 from DS-01 Te1/0/10 to DS-02 as a plain trunk; B1 uplink native VLAN 1 to 999; add allowed-VLAN list 10,20,30,60 on the A1 trunk at both ends; on E1 turn off telnet and the HTTP server, add syslog host and 65536 buffer.
   - The work **agrees**
8. Parts to buy: 5 SFP-10G-SR (6 installed + 2 spare - 3 on shelf), 5 GLC-SX-MMD (6 installed + 2 spare - 1 on shelf - 2 freed from the D-E link), 3 GLC-BX-D and 3 GLC-BX-U (2 installed + 1 spare each), 1 C9300-NM-8X, 1 PWR-C4-950WAC-R, 6 OM3 LC-LC jumpers (10 less 4 on shelf), 2 OM1 LC-ST, 4 single-mode simplex LC-SC. Total \$7,684.50 before tax, under \$10,000. Longest lead is 6 business days, so ordering Dec 16 lands by Dec 24. Small differences in jumpers are acceptable.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
