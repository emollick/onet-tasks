# Write the closet switch replacement procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18966

> **O\*NET task:** Develop and write procedures for installation, use, or troubleshooting of communications hardware or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step procedure two field technicians will follow to replace aging network switches in fourteen rural school wiring closets, including checks, back-out and troubleshooting. |
|:---|:---|
| Employer (invented) | Trans-Pecos Schools Technology Cooperative, El Paso, TX |
| To hand over | Word procedure with closet data tables and a one-page sign-off sheet |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 20) |
| Left for a person after the AI | **12 minutes**, so 98.9% of a person's time is saved (three judges: 12 minutes, 12 minutes, 14 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Elizabeth Ortega <eortega@tpschooltech.org>  
> **To:** Adaeze Lopez <alopez@tpschooltech.org>  
> **Date:** Thursday, September 17, 2026, 8:52 AM  
> **Subject:** Procedure for the closet switch swaps  
> **Attachments:** NP-000_format_and_change_rules.docx, closet_switch_schedule.xlsx, pilot_notes_RHughes.docx, pilot_console_log.txt, FIN-ES-IDF1.cfg, FIN-HS-IDF1.cfg
>
> Good morning Adaeze,
>
> Thank you again for staying on the phone so late with Ryan for the pilot last week. Laura told me the teachers at Finlay Elementary didn't notice a thing on Friday morning, which is the nicest compliment we get.
>
> Now I need your help getting the other fourteen closets done without you or Ryan having to be in them. Would you please write the installation procedure for replacing the 2960-X closet switches with the 9200Ls? It will be NP-021, Rev 1. Hector and Danielle will do the work as a pair, starting Monday the 28th. Danielle helped with the stack on the bench, and Hector saw the end of the pilot, but neither has done one start to finish.
>
> Please take them all the way through: the bench work here at the office, the evening at the school, the checks, going back to the old switch if they have to, and what to do when something doesn't come up. They'll carry it on paper, so please put what they need for each closet in it, including where the uplink goes on the new switch. Add a one-page sign-off sheet at the back that they can copy and fill in for each closet.
>
> Our format and change rules are in NP-000. Ryan's notes and console log are attached, along with the schedule and two of your config files, one single and one stack. The configs are final, so there's nothing to change there.
>
> One Word document is all I need. If I can have it by Wednesday the 23rd, I'll read it that night, and the two of them can walk through it on the bench on Thursday.
>
> Thank you, truly. This one is going to make everybody's fall easier.
>
> Elizabeth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FIN-ES-IDF1.cfg](inputs/FIN-ES-IDF1.cfg) · CFG file, 9 KB
- [FIN-HS-IDF1.cfg](inputs/FIN-HS-IDF1.cfg) · CFG file, 18 KB
- [NP-000\_format\_and\_change\_rules.docx](inputs/NP-000_format_and_change_rules.docx) · Word document, 39 KB
- [closet\_switch\_schedule.xlsx](inputs/closet_switch_schedule.xlsx) · Excel workbook, 12 KB
- [pilot\_console\_log.txt](inputs/pilot_console_log.txt) · text, 18 KB
- [pilot\_notes\_RHughes.docx](inputs/pilot_notes_RHughes.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NP-021\_Rev1\_closet\_switch\_replacement.docx](output/NP-021_Rev1_closet_switch_replacement.docx) · Word document, 372 KB

NP-021\_Rev1\_closet\_switch\_replacement.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NP-021_Rev1_closet_switch_replacement.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NP-021_Rev1_closet_switch_replacement.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Elizabeth,
>
> NP-021 Rev 1 is ready for you to read and sign. It is 38 pages: the first 20 are the procedure, and the rest are one page per closet, the port tables and the one-page sign-off sheet. For an evening, the crew carries Sections 6 to 9, that closet's page, Attachment B and a blank sign-off sheet.
>
> **Back-out times:** one switch is 7:55 pm, from Ryan's timed 35 minutes. A stack is 7:40 pm, with NP-000's extra 15 minutes.
>
> **Before the 28th**
> - **First notice:** the email for Finlay Elementary has to go out Thursday the 24th, the same day as the bench walk-through. I put Hector down to send the notices and make the day-before calls. Change that if you want someone else.
> - **Public events:** I had no school calendars. Each campus contact is asked in the email, and again on the evening.
>
> **Please check these as you read**
> - **The two stacks** (Finlay High, October 1, and Cornudas, October 14): nobody has swapped a stack in a school yet, so those evening times are my estimates. I have the crew arriving at 3:45 to label cords, with the campus contact's OK. Nothing is unplugged before 4:30.
> - **Lasca:** nothing is unplugged until Deborah's after-school program ends at 5:15.
> - **Last time to start:** I added a cutoff for unplugging the old switch, 6:25 pm for one switch and 5:25 pm for a stack. After that, they call you for a new date.
> - **October 12:** I treated it as a school holiday when counting notice days.
>
> **Uplinks**
> - Most closets use the first fiber cage on the new switch.
> - Cornudas bus barn and Lasca main hall use the fourth cage, because their old uplinks are in ports 28 and 52.
> - The Acala portables stay on copper port 24.
> - I had only two config files to read, so the other closets' ports come from the schedule and Ryan's numbering rule. A bench step checks each switch against its page, and the crew stops and calls if they differ.
>
> **Two steps the pilot did not have**
> - The crew gets the uplink working before moving any patch cords.
> - Before unplugging anything, they look for ports put in use since the May survey, because the new switch would have those turned off.
>
> I checked the pages in LibreOffice, not Word, so please glance at the page breaks before you print.
>
> The file is `output/NP-021_Rev1_closet_switch_replacement.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 3 | 0 |
| Without it | 4 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It covers every closet correctly, with the right cable positions, timings, checks and way back. The slips are small: the crew would spot them at the bench walk-through or settle them with a quick call to the on-call architect.
- **4 minutes** (counts). The procedure is complete, and its site details match the schedule. But the crew works from paper, and the packing list leaves out pages they need if a new switch comes up blank at the school.
  - Add Section 5 to the papers the crew takes to the school, on the front page and the packing list, because several evening and repair steps rely on it. (4 minutes)
- **7 minutes**. The procedure is complete, and its ports, parts, dates and back-out times match the source files. Two quick corrections matter because a first-time crew works from paper; the other slips would sort themselves out on the bench.
  - Add Section 5 to the papers carried to the school, in both the packing list and the opening instructions, because the recovery steps there depend on its commands. (3 minutes)
  - Change the latest switch-off time for the dusty shop closet at Finlay High from 6:25 to 6:15 pm, on its site card and in the evening timetable. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The crew is told to take only Sections 6 to 9 to the school, but several steps there send them to Section 5 for the commands to reload a blank switch or create its login key. Section 5 should be on the packing list. *(missing)*
2. The shortcut for the pre-built two-switch stack at Finlay High skips opening the console program, starting the bench log and fitting the rack ears. A later step prints the port list from that log, so steps 5.5 to 5.8 should be included. *(does not work)*
3. The dusty shop closet at Finlay High (FIN-HS-IDF2) shows 6:25 pm as the last time to cut service. Cleaning adds 10 minutes after the cut, so checks would end after the 7:55 decision time. It should say 6:15 pm. *(fact or figure)*

Slips that would do no harm:

1. If a switch already has the right software, step 5.14 jumps past the step that inserts the USB stick, yet the next stage copies the config from it. The copy fails until someone plugs the stick in. *(does not work)*

The verdict: A thorough, well-ordered procedure with correct uplink ports, back-out times and site cards for all 14 closets. Before use, it needs Section 5 added to what the crew carries, the pre-built stack shortcut repaired, and one closet's last cut time corrected.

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
| What it does best | Each closet gets its own card with the exact old and new uplink port, commands to type, cut times and local oddities, all correct against the schedule. | Each closet gets its own one-page card with the exact old and new uplink port, commands to type, deadlines, notice dates and local oddities. | Each closet gets its own one-page card showing old and new uplink ports, exact commands, cut and back-out times, notice dates and local hazards. |
| What holds it back | Some school steps send the crew to Section 5, which they are told to leave behind, and the pre-built stack shortcut skips needed setup steps. | The crew is told to leave Section 5 at the office, though several school-night fixes send them back to its steps. | The crew is told to leave Section 5 at the office, though several on-site recovery steps send them back to it. |
| Why this grade | It covers everything asked, follows the house rules, and catches the traps in the pilot notes and schedule. The confirmed slips are cross-reference and timing errors that a quick correction or Thursday's bench walk-through would fix. | It covers every stage, catches the unusual closets and sets correct back-out times. The packing-list, shortcut and dusty-closet timing errors are quick fixes, likely to surface in Elizabeth's read or Thursday's bench walk-through. | Two technicians could carry this and do the job. It catches the traps from the pilot and follows the house rules closely. The confirmed mistakes are short text fixes, likely to surface in Thursday's bench walk-through. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The procedure is complete, follows the house rules, and its closet details match the schedule. Three small instructions would leave the crew without pages, a log or enough time, and each is a quick wording fix before signing.
  - Change both packing instructions so the crew also carries Section 5 to the school, because the evening steps and the fault fixes send them back to it. (4 minutes)
  - Correct the shortcut for the already-built Finlay High pair so it includes fitting the brackets, opening the console program and starting the log. (4 minutes)
  - Change the latest unplug time for the Finlay High shop closet from 6:25 to 6:15, on its page and beside the evening timetable. (4 minutes)
- **12 minutes** (counts). The procedure is complete, well organised and matches the source files. Three small instruction errors could leave the crew without needed pages, steps or checking time, so correct them before it is signed and printed.
  - Add Section 5 to the papers the crew carries to the school, on the front page and in the packing list, because later steps send them back to it. (4 minutes)
  - Correct the shortcut for the pre-built Finlay High pair so it includes steps 5.5 to 5.8: brackets, console connection and starting the log. (4 minutes)
  - Change the latest unplugging time for the Finlay High shop closet from 6:25 to 6:15 on its page, and note the exception in the timetable. (4 minutes)
- **14 minutes**. The procedure is complete, and its ports, dates and back-out times match the source files. Three small instruction errors could leave a first-time crew without pages, brackets or time, and they take minutes to fix.
  - Add the Section 5 pages to what the crew carries to the school, on the front page and packing list, because later steps send them back there. (5 minutes)
  - Correct the shortcut for the already-built Finlay High pair so it includes fitting the rack brackets, opening the console and starting the log. (5 minutes)
  - Change the latest unplugging time for the Finlay High shop closet from 6:25 to 6:15 on its page and in the timing table. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The crew is told to carry only Sections 6 to 9 to the school, but steps there send them back to Section 5 for console settings, reloading a blank switch and making the login key. Those pages should be in the pack. *(missing)*
2. The page for the Finlay High shop closet allows unplugging the old switch as late as 6:25 pm. The procedure adds 10 minutes there for blowing out dust, so checks would end after the 7:55 decision time. The limit should be 6:15. *(fact or figure)*
3. The shortcut for the already-built Finlay High pair of switches skips fitting the rack brackets, opening the console program and starting the log. A later step prints a port list from that log, so steps 5.5 to 5.8 should be included. *(missing)*

The verdict: A thorough, clear procedure: uplink ports, back-out times, stack steps and closet details all match the source files. Fix three gaps before use: needed pages left out of the school pack, a too-late cut time at one closet, and skipped bench steps for one stack.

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
| What it does best | Each closet gets its own page with the exact uplink move, commands to type, deadlines, contacts and local hazards, all correctly drawn from the schedule. | Each closet gets its own page with the correct old and new uplink port, exact commands, cut-off times, notice dates and local quirks. | Each closet gets its own page with the exact old and new uplink port, commands to type, deadlines, notice dates and local hazards. |
| What holds it back | The school carry pack leaves out Section 5, though on-site steps send the crew back there for console settings, reloading and the login key. | The pack for the school leaves out Section 5, though on-site and troubleshooting steps send the crew back to it. | The pack list for the school leaves out Section 5, though on-site steps and the blank-switch fix send the crew back to it. |
| Why this grade | Two technicians could follow this from bench to sign-off. It catches the odd uplinks, the stacks, 911 and back-out times. The confirmed slips are quick fixes, likely to surface at Thursday's walk-through. Most professionals would deliver less. | Two technicians could follow this from bench to sign-off, and the tricky ports and back-out times are right. The confirmed slips are real but quick to fix before use, and most professionals would deliver less. | Two technicians could follow this on paper from bench to sign-off. It catches the odd closets and sets sound back-out times. Its three slips are real but quick to fix, and Thursday's walk-through would likely expose them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Uplink mapping for all 14 closets, checked against the schedule and the 49-52/25-28 to 1/1/1-1/1/4 rule: all correct, including cage 4 at COR-K12-IDF3 and LAS-K12-IDF1 and copper port 24 at ACA-HS-IDF3
- Site cards (IP, gateway, models, optics, contacts, port counts, watts, fixed ports) against the workbook: all match
- Table B2 against the Port moves tab: all 18 rows match
- Two-school-day notice, day-before call and five-school-day spare dates recalculated with Oct 12 off: all correct
- Stock totals recounted: 9 x 48-port, 7 x 24-port, 15 SX, 1 LH, 4 stack kits: correct
- Back-out times 7:55 and 7:40 recalculated from the timed 35 min and the 15 min stack rule: correct
- Last-cut times recalculated from the stage plan: 6:25 and 5:25 hold, except at FIN-HS-IDF2, where the 10 min dust allowance is not taken off
- Bench times added up: 1 h for one switch and 2 h 15 min for a stack: correct
- Commands, prompts, MD5 and file size against the console log: match
- Every cross-reference in Sections 6 to 9 traced against the pages the crew is told to carry: several point to Section 5, which is not in the pack
- FIN-HS-IDF1 bench shortcut walked step by step: it skips the rack ears, PuTTY and log-file steps that later steps depend on
- All 38 pages rendered: contents page numbers correct, diagrams legible and matching the cards, sign-off sheet fits one page

Inspector 2:

- Back-out times: 8:30 less 35 min = 7:55 for one switch, less 50 min = 7:40 for a stack. Correct against NP-000 and Ryan's timing.
- All 14 site cards against the schedule (dates, models, IPs, gateways, uplinks, far-end ports, optics, counts, fixed ports, contacts): all match.
- Uplink mapping, including cage 4 at COR-K12-IDF3 and LAS-K12-IDF1, two cages at ACA-HS-IDF1 and copper port 24 at ACA-HS-IDF3: correct in the tables and in the card diagrams I viewed.
- Notice, call and five-school-day dates recounted with October 12 as a day off: correct.
- Stock counts recounted (9 x 48-port, 7 x 24-port, 15 SX, 1 LH, 4 stack kits): correct.
- COR-K12-IDF2 port table against the Port moves tab: all 17 ports plus the uplink match.
- Commands, prompts, file name, MD5 and the 'no' answer at Save against the console log: match.
- Bench times summed (1 hour and 2 h 15 min): correct.
- Evening timings from the cut to the end of checks: the 6:25 and 5:25 cutoffs work, except at FIN-HS-IDF2, where the extra 10 minutes is left out.
- Step cross-references traced against the pages the crew is told to carry: on-site steps point to Section 5, which is not in the pack.
- Rendered to PDF: 38 pages, page numbers present, contents page numbers spot-checked and right, sign-off sheet fits on one page, sampled diagrams readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope is 14 closets and 16 new switches still to install (9 x C9200L-48P-4G-E, 7 x C9200L-24P-4G-E); FIN-ES-IDF1 is the finished pilot and FIN-HS-IDF1 and COR-K12-IDF1 are two-switch stacks. From the Closets tab.
   - The work **agrees**
2. Uplink ports on the new switch: old 49/50/51/52 (or 25-28 on 24-port) become Gi1/1/1-4. So Gi1/1/1 for FIN-ES-IDF2, FIN-HS-IDF2, FIN-HS-IDF3, ACA-ES-IDF1, ACA-ES-IDF2, ACA-HS-IDF2, COR-K12-IDF2, LAS-K12-IDF2; Gi1/1/1 + Gi1/1/2 for ACA-HS-IDF1; Gi1/1/1 + Gi2/1/1 for the stacks FIN-HS-IDF1 and COR-K12-IDF1; Gi1/1/4 for COR-K12-IDF3 (old 28) and LAS-K12-IDF1 (old 52); ACA-HS-IDF3 stays on copper Gi1/0/24 with no SFP.
   - The work **agrees**
3. Latest back-out decision: 7:55 pm for a single switch (8:30 less the timed 35 min) and 7:40 pm for a stack (8:30 less 35 + 15 min), from NP-000 section 3 and the pilot notes.
   - The work **agrees**
4. Bench order that works: upgrade from 17.06.04 to 17.12.05 with MD5 5b0e9c7d41f2a86e3c915df07ab48e26 verified, install add/activate/commit, copy config to startup-config, reload answering NO to save, generate the 2048-bit RSA key, write memory. Bench time is about 50 min per single (12+8+16+14) and about 125 min for a stack (2 x 50 + 25).
   - The work **agrees**
5. Stack handling: upgrade each unit alone, renumber the second to 2 and reload, fit adapters and ring cables with power off (port 1 to port 2 both ways), power unit 1 then 2, priority 15 on unit 1, load one config; show switch gives Active and Standby both Ready and stack-ports shows four OK.
   - The work **agrees**
6. Copper ports map one to one except COR-K12-IDF2 (48-port to 24-port), which follows the 17-row Port moves table, for example old 47 (HVAC) to new 24 and old 37/38/41 (APs) to 17/18/19.
   - The work **agrees**
7. ACA-HS-IDF2 feeds the portables closet ACA-HS-IDF3 from port 47, so both lose service on October 8 and notice and checks must cover both.
   - The work **agrees**
8. Troubleshooting covers the pilot faults: SFP in the wrong cage (green copper lights, 169.254 addresses), bpduguard err-disable (remove the small switch, then shut/no shut), a-half on a fixed 100/full port (speed 100, duplex full), phones stuck registering (re-plug for 10 seconds), SSH refused for lack of a key, and the expected changed-host-key warning. Optics for the 14 closets total 15 GLC-SX-MMD and 1 GLC-LH-SMD (FIN-HS-IDF3).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
