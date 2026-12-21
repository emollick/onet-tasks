# Write a seafood company's network recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18968

> **O\*NET task:** Develop disaster recovery plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete network disaster recovery plan for a Seattle seafood processor, covering four outage events, timed recovery steps, shortfalls, failback and testing. |
|:---|:---|
| Employer (invented) | Salmon Bay Marine Networks, Seattle, WA (client: Raven Strait Seafoods, Inc.) |
| To hand over | Network disaster recovery plan (Word document) |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **4 hours 10 minutes**, so 87% of a person's time is saved (three judges: 3 hours 50 minutes, 4 hours 10 minutes, 4 hours 10 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Novak, Raven Strait Seafoods <dnovak@ravenstraitseafoods.com>  
> **To:** Tuan Crabtree, Salmon Bay Marine Networks <tcrabtree@salmonbaymarinenetworks.com>  
> **Cc:** Svetlana Valdez  
> **Date:** Friday, December 11, 2026  
> **Subject:** Network disaster recovery plan, due December 18
>
> Tuan,
>
> The old 2023 checklist is withdrawn. I need a proper network disaster recovery plan from you by Friday, December 18. It goes to our cargo and spoilage insurer and has to be in force before A season opens on January 20.
>
> One Word document (.docx). It must cover these four events:
>
> 1. The Commodore Way server room is lost.
> 2. Commodore Way loses one carrier, or both.
> 3. Dutch Harbor loses its fiber, or all outside communications.
> 4. An earthquake takes out Commodore Way and Harbor Island together, and the Seattle people cannot be reached.
>
> What I expect in it:
>
> - Who declares, by when at the latest, and who does each step.
> - The recovery steps in order, with enough detail that an engineer who was not at the November exercise could run them at 3 a.m.
> - For the server room, a clock running from the start of the outage, set against our in-season targets. Use the November times, not guesses. Put the steps in the right order this time.
> - Where a target cannot be met with what we have today, say so plainly, by how much, and what our people do in the meantime.
> - How we go back to Commodore Way.
> - How and when the plan is tested and kept current.
> - One page at the front that Svetlana can print and pin to the wall.
>
> Work with the equipment and contracts we already have. This is not a shopping list. If something can be fixed before January without buying anything, list it with a name and a date. No passwords in the document.
>
> Attached: our service priorities, your network register, WAN diagram, router extracts, the December 7 replication report, the November exercise report and the contact schedule.
>
> Deborah Novak  
> Vice President, Operations  
> Raven Strait Seafoods, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Failover\_Exercise\_Report\_SB-26-118.docx](inputs/Failover_Exercise_Report_SB-26-118.docx) · Word document, 39 KB
- [RavenStrait\_Network\_Register\_r31.xlsx](inputs/RavenStrait_Network_Register_r31.xlsx) · Excel workbook, 14 KB
- [RavenStrait\_Service\_Priorities\_2026.xlsx](inputs/RavenStrait_Service_Priorities_2026.xlsx) · Excel workbook, 10 KB
- [Support\_and\_Contact\_Schedule\_issue9.pdf](inputs/Support_and_Contact_Schedule_issue9.pdf) · PDF, 6 KB
- [WAN\_Diagram\_SB-RSS-001\_r12.pdf](inputs/WAN_Diagram_SB-RSS-001_r12.pdf) · PDF, 42 KB
- [replication\_report\_2026-12-07.csv](inputs/replication_report_2026-12-07.csv) · CSV table, 2 KB
- [wan\_router\_extracts\_2026-12-04.txt](inputs/wan_router_extracts_2026-12-04.txt) · text, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RavenStrait\_Network\_DR\_Plan.docx](output/RavenStrait_Network_DR_Plan.docx) · Word document, 183 KB

RavenStrait\_Network\_DR\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RavenStrait_Network_DR_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RavenStrait_Network_DR_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> The network disaster recovery plan is ready for your signature: one Word document, 25 pages, with Svetlana's wall page first. It has no passwords. It needs to be in force by January 12, because your in-season recovery times start on January 13, a week before the opening.
>
> **If the server room is lost**, every service with a target of 8 hours or less is back in time, using the November times in a new order:
>
> | | Target | November | This plan |
> |---|---|---|---|
> | Refrigeration monitoring | 2:00 | 5:10 | 1:30 |
> | Phones | 2:00 | 6:10 | 1:45 (2:00 if Olympic Voice takes its full hour) |
> | Production and labels | 4:00 | 4:50 | 2:30 |
> | ERP | 8:00 | 3:50 | 3:50 |
>
> This assumes someone declares by 0:45 at the latest. If the mains power fails, that becomes 0:25, because the batteries last about 35 minutes.
>
> **What we cannot meet today:**
> - **Production data:** we could lose 34 minutes; your limit is 15.
> - **Shared files:** we could lose 27 h 40 min; your limit is 24 h.
> - **EDI with Norquist and Tanabe:** up to 58 hours late in an ordinary week, because they do not accept the Spokane address.
> - **Phones after an earthquake:** no time can be given. Olympic Voice acts only for Svetlana or Lorraine Harrison, and both are in Seattle.
> - **Dutch Harbor cut off completely:** spares are 2 to 4 days away by air. That can run past the 72 hours the label stations hold.
> - **Reporting and cameras:** not back until we return to Commodore Way. Spokane has no room for them.
>
> Section 8 lists 16 fixes with names and dates, and none needs new equipment. I proposed the names and dates, so each person still has to agree. The first are due Tuesday, December 15.
>
> **Not yet proven:**
> - The new order has not been run, and it has two people working at once where November did one step at a time.
> - The backup way of cutting off Commodore Way has not been timed.
> - The server steps say what to do but not which screens to use, because our records do not show them. Until Sven and Svetlana add those by January 6, an engineer new to this could run the network steps at 3 a.m. but would need help with the servers.
>
> **Questions for you, by December 22:**
> 1. Who speaks for the company if neither you nor Samantha can be reached? I proposed Wanda Wong, to the plants only. It is marked as not in force until you confirm it.
> 2. May we run a two-hour drill on Sunday, January 10? It would prove the new order before the season.
> 3. Who are the night contacts for Dutch Harbor and Harbor Island, and for Kodiak and Bellingham off season? The contact schedule has none.
>
> **Before you sign**, note two things the plan allows that your ground rules do not cover. We may ring the engine rooms to start rounds before you are reached. Sven may also shut down Commodore Way safely in a power failure before anyone declares.
>
> The plan contains network addresses and private phone numbers, so please decide how much of that the insurer should receive.
>
> The file is `output/RavenStrait_Network_DR_Plan.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 hours 10 minutes | 6 | 1 |
| Without it | 54 minutes | 8 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **52 minutes**. The plan covers all four events with sound timings, clear steps and honest gaps. A few emergency instructions are incomplete or wrong, and could mislead an engineer at night or the insurer. Each is a short correction.
  - Complete the instructions for calling off a move to Spokane: close the duplicate server network there first, reset address assignment, then reopen Seattle and restart its servers. (12 minutes)
  - In the server-room fencing step, tell the engineer to switch to card B when the emergency console answers but Seattle's main router is dead. (8 minutes)
  - State how far refrigeration monitoring, alarm texts, phones and sign-in would miss their two-hour targets if Dutch Harbor is cut off, not only production. (10 minutes)
  - Add the shared files to the old Seattle disks set aside before copying back, and to the later comparison, so newer surviving files are not overwritten. (6 minutes)
  - Correct the statements about Spokane's backups: they sit on the same single machine as the recovered servers, so one failure could destroy both. (8 minutes)
  - Correct the running-late order for the lone engineer so that sign-in comes first, then refrigeration, phones and production. (3 minutes)
  - Check that the emergency console addresses really are in the password vault, and add them if they are missing. (5 minutes)
- **54 minutes** (counts). The plan is thorough, and its main recovery clock matches the November times. A few emergency instructions are incomplete or wrong, and one shortfall the client asked for is missing. These are short fixes, needed before an insurer relies on it.
  - Complete the instructions for calling off a move to Spokane: close the duplicate server network there first, reset address assignment, reopen links, then restart the Seattle servers. (12 minutes)
  - Tell the engineer what to do when the emergency console answers but Seattle's main router is dead: cut Seattle off from the other end instead. (10 minutes)
  - State how far refrigeration monitoring, alarm texts, phones and sign-in miss their two-hour targets if Dutch Harbor is cut off, not only production. (10 minutes)
  - Add the shared files to the Seattle disks that are set aside before anything is copied back over them, and to the later comparison. (6 minutes)
  - Correct the statement about Spokane's backups: they sit on the same single machine as the live servers, so one failure could take both. (8 minutes)
  - Correct the running-late order for the lone engineer in the earthquake section so that sign-in comes before refrigeration and phones. (3 minutes)
  - Check that the emergency console addresses really are in the password vault, and add them there if they are missing. (5 minutes)
- **68 minutes**. The plan is thorough, well ordered and honest about its limits. But a few emergency instructions could put the same servers live in two places, overwrite files or leave an engineer stuck, so they need short corrections first.
  - Complete the instructions for calling off a move to Spokane: close the duplicate server network there first, reset address assignment, then reconnect Seattle and restart its stopped servers. (15 minutes)
  - Tell the engineer to cut Seattle off from the other sites' side when the emergency console answers but Seattle's main router is dead. (10 minutes)
  - Add the shared files to the old Seattle disks that must be saved before anything is copied back over them. (5 minutes)
  - State how far refrigeration monitoring, alarm texts, phones and sign-in would miss their targets if Dutch Harbor is cut off, not just production. (15 minutes)
  - Correct the lone engineer's running-late order so sign-in comes before refrigeration and phones, which both depend on it. (3 minutes)
  - Say plainly that Spokane's backups run on the same single machine as the recovered servers, so one failure could destroy both, wherever the plan describes them. (10 minutes)
  - Check that the emergency console addresses really are in the password vault, and add them there if they are missing. (5 minutes)
  - Change the January 10 drill from two hours to a realistic three or more everywhere it appears, so the client approves the right length. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The instructions for calling off a move to Spokane are incomplete. They omit closing the duplicate server network at Spokane first, resetting address assignment and restarting the stopped Seattle servers. Followed as written, the same network could be live at both sites. *(missing)*
2. Before copying data back to Seattle, the plan saves the old production and ERP disks but not the shared files. Those have the oldest backup, up to 27 h 40 min, so surviving newer files could be overwritten. *(missing)*
3. If Dutch Harbor is cut off, the plan sizes only the production delay. Refrigeration monitoring, alarm texts, phones and sign-in would miss their 2-hour targets by about 47 to 95 hours; the client asked for such figures. *(missing)*
4. The fencing step assumes Seattle's main router works whenever the emergency console answers. If that router itself has died, card A cannot be typed in, and nothing tells the engineer to use card B instead. *(missing)*
5. For a lone engineer running late, the plan puts sign-in after refrigeration and phones. Its own step table says both need sign-in first, so the order should be sign-in, refrigeration, phones, production. *(reasoning or advice)*
6. The plan says Spokane's backups merely share a rack with the recovered servers. They actually run on the same single machine, so one failure of that machine or its storage could destroy both the live servers and their backups. *(fact or figure)*
7. The January 10 drill is billed as two hours for steps 1 to 9 and back. Those steps alone take 1:45 to 2:00, and returning adds about 80 minutes, so approval is sought for roughly three hours or more. *(fact or figure)*
8. The plan states that the emergency console addresses are in the password vault. The contact schedule lists only passwords, the phone passcode and recovery keys. This is not flagged for checking, so an engineer could be stuck at step 1. *(fact or figure)*

The verdict: A strong, usable plan: its recovery clock, missed-target figures and safe order of steps hold up against the source files. Several gaps need fixing before it is in force, chiefly unsafe instructions for calling off a move and newer shared files left unprotected on return.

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
| What it does best | It reorders the recovery using November's measured times, so every key service meets target, and gives exact commands, checks and named people for each step. | It reorders the recovery into a two-engineer clock built on November's measured times, and shows plainly which targets are met and which are missed. | It reorders the measured November steps into a two-person clock that meets the urgent targets, with exact commands and a check ending each step. |
| What holds it back | The instructions for abandoning a move are incomplete and could leave the same server network live at both Seattle and Spokane. | The instructions for calling off a move to Spokane omit closing the duplicate server network there, so both sites could go live together. | Less-travelled paths have holes: calling off a move omits closing Spokane's server network, and returning home could overwrite surviving shared files. |
| Why this grade | It covers all four events with a usable wall page, a realistic clock, honest shortfalls and dated fixes. The gaps in calling off a move and in saving old files need correcting, but most professionals would leave more. | It covers all four events with usable commands, named people, honest shortfalls and dated free fixes. The gaps in cancelling a move and in protecting old files need correcting, but most professionals would miss more. | All four events are covered with named people, tested timings, honest shortfalls and a usable wall page. The gaps sit mostly in call-off, return and rare failure cases, and most professionals would leave more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 50 minutes**. The order, timings and honest shortfalls are sound and well sourced. But server steps lack the detail requested, and a few gaps in cutting off, cancelling and returning could mislead an engineer or leave main phone numbers dead.
  - Write out how to start, check and restore each server at Spokane, screen by screen, because an engineer new to the process cannot do it from the present steps. (3 hours)
  - Tell the engineer to cut Seattle off from Spokane and each site when the main Seattle router is dead, even if its remote console still answers. (10 minutes)
  - Change the check that Seattle is cut off, so it confirms the links are shut and saved at Spokane and every site, not merely that Seattle is silent. (10 minutes)
  - Add the two missing steps to cancelling a declaration: close the server network at Spokane and return the address service to normal. (10 minutes)
  - In the return to Seattle, add starting the machine that receives outside calls, and test calls in and out before staff are let back in. (10 minutes)
  - State how far refrigeration monitoring and phones miss their 2-hour targets when Dutch Harbor is cut off, roughly 47 to 95 hours, as already done for production. (10 minutes)
- **4 hours 10 minutes** (counts). The plan is thorough, well ordered and honest about its limits. But several emergency instructions could leave sites connected to the wrong city or phones dead, and the server steps lack the detail requested.
  - Correct the Seattle cut-off instructions: use the alternative method when the main router is dead, and confirm links are shut and saved at Spokane and every site. (30 minutes)
  - Write out how to start and check each server at Spokane, so an engineer new to the process can do it at 3 a.m. (3 hours)
  - Complete the instructions for cancelling a declaration by closing the Spokane server network and restoring the address service before Seattle is reconnected. (15 minutes)
  - Add starting Seattle's call-handling server to the return steps, and test calls to the main numbers before declaring the return complete. (15 minutes)
  - State how far refrigeration monitoring and phones miss their two-hour targets when Dutch Harbor is completely cut off. (10 minutes)
- **4 hours 10 minutes**. The order, timings and honest list of shortfalls are sound. But a few emergency instructions would mislead an engineer or leave phones dead, and the server steps lack the detail requested for someone new at 3 a.m.
  - Write out how to start, check and restore each server at Spokane, with the actual screens, so an engineer new to it can follow at night. (3 hours)
  - Correct the Seattle cut-off instructions so that a dead main router sends the engineer to shut the links from Spokane and every site instead. (15 minutes)
  - Change the cut-off check to confirm links are shut and saved at Spokane and each site, not merely that Seattle is silent. (15 minutes)
  - Add the two missing steps for cancelling a declaration: close the server network at Spokane and return the address service to normal. (15 minutes)
  - In the return to Seattle, add starting the machine that receives outside calls, and test calls in and out before finishing. (15 minutes)
  - State how far refrigeration monitoring and phones miss their two-hour targets when Dutch Harbor is completely cut off. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the main Seattle router is dead but its remote console unit still answers, the plan tells the engineer to type the cut-off commands on the dead router. It should send him to the alternative method, shutting the links from Spokane and each site. *(does not work)*
2. The check that Seattle has been safely cut off passes automatically when Seattle is already dark, even if nothing was done. It should confirm the links are shut and saved at Spokane and every site, or sites may switch back when power returns. *(does not work)*
3. The instructions for cancelling a declaration leave out two steps already taken: opening the server network at Spokane and changing the address service. Without reversing them, the same server network would be live in both cities. *(missing)*
4. The return to Seattle moves the main phone numbers back without starting the virtual machine that receives the calls, and no test call is included. After a power loss or rebuild, the main numbers could be dead without anyone noticing. *(missing)*
5. Most server recovery steps say only to start a server, not how. The request was for enough detail that an engineer new to the process could do it at 3 a.m. The plan admits this and defers it to January 6. *(missing)*
6. If Dutch Harbor is cut off, the plan says how far production misses its target but not refrigeration monitoring or phones. Those miss their 2-hour targets by roughly 47 to 95 hours, and the request asked for every shortfall to be sized. *(missing)*

Slips that would do no harm:

1. The remote-access test at 2:20 asks the tester to open a production screen, but the production system is not due back until 2:30. The test should use something already running or wait ten minutes. *(reasoning or advice)*

The verdict: A thorough, well-ordered plan with sound timings, deadlines and mostly honest shortfalls. It needs correcting before signature: the step that cuts off Seattle fails if the main router is dead, and the cancellation, return and server instructions have gaps.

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
| What it does best | Reorders the November steps into a timed two-person clock that meets the urgent targets, and sizes most of the shortfalls plainly. | It reorders the November steps into a two-person clock that meets every urgent server-room target, and states plainly what still falls short. | It reorders the recovery into a realistic two-person clock built on November's measured times, and states plainly which targets still fail and by how much. |
| What holds it back | The steps for cutting off Seattle and reversing a declaration have gaps, and server start-up steps lack the detail a newcomer needs. | Server start-up steps lack how-to detail, and the cut-off check can pass when nothing was done, so a newcomer could be caught out. | Server steps say what to start but not how, and the cut-off check and cancellation instructions have gaps that could leave servers live in both cities. |
| Why this grade | It covers all four events with names, times, real commands, honest shortfalls and no-cost fixes. The gaps in cut-off, cancellation and return steps need correcting, but most professionals would leave more and bigger ones. | It covers all four events with measured times, real commands, honest shortfalls, dated fixes and a usable wall page. The gaps in cut-off checks, cancelling and returning need correcting, but most professionals would leave more. | Covers all four events with sound timings, real commands, honest shortfalls, dated fixes and a usable wall page. Some emergency instructions need correcting before signing, but most professionals would miss more than this does. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the server-room clock from the November step minutes and dependencies, with two people working: all start and end times in 3.1 (1:30, 1:45/2:00, 2:20, 2:30, 3:50/4:05, 4:35, 13:20) are right, and nobody is double-booked.
- Recalculated the November results (5:10, 6:10, 4:50, 7:25, 3:50, 8:10, 8:45) and the data-loss gaps (34 min, 27 h 40 min): all match the exercise and replication reports.
- Recalculated Spokane memory (296 of 308 GB) and storage (7.2 TB): correct.
- Added up the one-engineer earthquake clock in 6.2: correct through 16:10.
- Checked phone numbers, circuit IDs, IP addresses, AS numbers and tunnel addresses against the register, contact schedule and router extracts: no errors found.
- Checked weekdays for the fix and test dates, the January 13 in-season start, and the 21 h 40 min result of fix F3: correct.
- Traced the fencing, step 6 and return commands against the BGP configuration. The return order and the 65010/65020 path test are right. Fencing with a dead hub and the undo instruction are not.
- Looked at the wall page and the Gantt chart as page images: readable, on one page, and consistent with the tables.
- Checked that all four events and the other requested parts are present and that no passwords appear: all there.

Inspector 2:

- Rebuilt the server-room clock from the November step log and its dependencies: all step lengths and end times (1:05, 1:30, 1:45, 2:20, 2:30, 3:05, 3:50, 4:35, 13:20) and the 'Nov 8 order' column are right; the chart matches the table
- Recomputed the one-engineer earthquake clock: adds up to 16:10 and the margins stated are right
- Checked data-loss figures against the December 7 replication report: 9, 34, 22, 71, 256 and 1,660 min are carried over correctly, and the gaps of 19 min and 3 h 40 min are right
- Checked Spokane memory: 384 - 32 - 44 = 308 GB free, eight servers need 296 GB, 12 GB left; storage 7.2 TB; all right
- Checked the EDI delay (up to 82 h, 58 h over) and the Dutch Harbor production gap (45 to 93 h, 25 h past 72 h): right
- Checked phone numbers, circuit IDs, public and tunnel addresses and AS numbers against the schedule, register and router extracts: no errors found
- Checked weekdays and due dates, the January 13 in-season date and the fixes F1 to F16: consistent
- Traced the router commands and BGP path logic for fencing, subnet activation and return: commands are valid, but the fence choice and its completion check have gaps
- Traced the return section server by server against the register: the Commodore Way session border controller and a phone test are missing
- Rendered the document: 25 pages, wall page fits one sheet, contents page numbers are right, no passwords found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Latest safe declaration is 45 minutes after the outage starts. Detection 15 min + 30 min allowed to decide = 0:45. Voice is the limit: the 2 h target less Olympic Voice's 60 min commitment and 15 min of phone tests = 0:45. At the 45 min seen in November it would be 1:00. Refrigeration (10+15+10+20 = 55 min of work) allows 1:05.
   - The work **agrees**
2. Server room lost, steps re-ordered with two engineers and November times, from outage start: fence done 0:55, recovery subnet and routes 1:10, directory/DNS/DHCP 1:20 (target 2 h), refrigeration monitoring 1:40 (2 h), voice 1:45 (2 h; 2:00 with no margin if the carrier takes its full 60 min), VPN about 2:05 if DNS is changed early (4 h), production and labels 2:40 (4 h), ERP about 3:50 to 4:05 (8 h), EDI about 4:35 to 4:50 for partners that accept Spokane (24 h), time clocks about 3:15 (48 h). Other sensible orders give slightly different times. The voice carrier must be called and DNS changed in parallel, right after declaration.
   - The work **agrees**
3. Shared files: 3,800 GB at 400 GB/h = 9.5 h restore, so the time target of 24 h is met (about 13 h if started after the time clocks). The data-loss target is missed: oldest copy 1,660 min = 27 h 40 min against 24 h, 3 h 40 min over.
   - The work **agrees**
4. Production database data-loss target is missed: oldest copy 34 min against 15 min, 19 min over. In the meantime label stations hold up to 72 h of records and resend them. All other replicated data is within target (refrigeration 9 of 15 min, ERP 22 of 60 min, EDI 71 min of 4 h, time clocks 256 min of 24 h).
   - The work **agrees**
5. EDI misses 24 h for two of six partners, Norquist Foodservice and Tanabe Surimi Trading, which do not accept 203.0.113.12 and need one full business day to change, so several days over a weekend. Orders go by email or phone meanwhile. Free fix: file both change forms before January.
   - The work **agrees**
6. Commodore Way must be fenced before 10.20.10.0/24 is brought up on SPO-HUB1 Gi0/0/1.210: shut Tunnels 10 and 11 on SEA-HUB1 through SEA-OOB1, or if it cannot be reached shut Tunnels 10 and 11 on the four site routers and SPO-HUB1. Otherwise sites prefer SEA (local preference 200/150 against 100) and two copies can run when carriers return.
   - The work **agrees**
7. Carrier loss: B alone has no effect. A alone moves tunnels and SIP to B automatically, but VPN and EDI need DNS changed by hand to 192.0.2.74 and 192.0.2.76, with up to 60 min for old answers to expire. Both lost means declare and fail over to Spokane by 0:45, not wait for repair (8 h / next business day).
   - The work **agrees**
8. Earthquake: Sven Wagner in Spokane Valley may declare at 0:45 when none of the three is reached, and runs the plan alone. Olympic Voice acts only for S. Valdez or L. Harrison, both in Seattle, so the phone target cannot be met today; free fix is to add Wagner. Dutch Harbor and Kodiak fiber hands off in Seattle, so expect satellite (about 70 s change). The spare satellite terminal sits in the Commodore Way server room, and should move to Alaska before the season, since air freight of up to 4 days exceeds the 72 h label buffer. Recovery set needs 296 GB of 308 GB free on the single Spokane host, so reporting, cameras and ERP test stay off.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
