# Design the fix for vulnerable door controllers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21748

> **O\*NET task:** Design security solutions to address known device vulnerabilities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a buildable fix for four known flaws in 1,277 installed door controllers, plus a per-panel workbook covering speed, timing, board swaps and site visits. |
|:---|:---|
| Employer (invented) | Park River Device Security LLC, Hartford, CT (client: Shuttle Meadow Controls, Inc., New Britain, CT) |
| To hand over | Word design document with one-page summary, and Excel workbook with one row per active bus |
| Time a person needs from scratch | **56 hours** (three estimates: 56, 56, 60) |
| Left for a person after the AI | **65 minutes**, so 98.1% of a person's time is saved (three judges: 60 minutes, 65 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheyenne Dubois <cdubois@shuttlemeadowcontrols.com>  
> **To:** Ravi Brooks <rbrooks@parkriverdevsec.com>  
> **Cc:** Rosa Medina <rmedina@parkriverdevsec.com>; Tuan Tran; Michael Bergstrom  
> **Date:** Tuesday, January 13, 2026, 9:12 AM  
> **Subject:** Door node fixes, design work following PR-25-118
>
> Ravi,
>
> Your November report has four findings on our door nodes. I need the design that closes them on the nodes already on customers' walls, as well as on new ones. Rosa has the signed quote.
>
> Please send two things by Friday, January 23.
>
> 1. A design document in Word. Tuan will write the code from it, so where there is a choice, make it. He needs to know what each board revision runs, where it sits in memory, how keys are made, stored and changed, the frame layouts, what the door does when something fails, how a node gets from today's firmware to the new one, and what we test before release. Put a one-page summary at the front for me: what gets fixed, what doesn't, and what I have to decide.
>
> 2. An Excel workbook with one row per active bus. I need the speed it should run at, worst-case badge time and lockdown time under your design, which boards get replaced (by serial number), and whether somebody has to be on site for the change and why. Leave the formulas in so Michael can change a number.
>
> What you have to work within:
>
> - The Capitol Ridge specification is the target for every panel we have in service.
> - There are 60 DN-3 boards on the shelf and no more until June.
> - No new cable.
> - Michael wants to do as much as he can overnight from his desk.
> - The panel is not a constraint. Assume it can do whatever the bus side needs.
>
> Tuan's current thinking is in the email thread. Use what is good in it and tell him plainly where you would do something else. If we can't meet something everywhere, say where and what you would do about it.
>
> Attached: your report, the bus protocol, hardware notes, loader source, Tuan's size and crypto spreadsheet, the bench capture, Michael's node and bus lists, the Capitol Ridge section, and our thread.
>
> Thanks,  
> Cheyenne
>
> Cheyenne Dubois  
> VP Engineering, Shuttle Meadow Controls, Inc., New Britain, CT

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2025-07\_Section\_281300\_Add2.pdf](inputs/CR-2025-07_Section_281300_Add2.pdf) · PDF, 4 KB
- [PR-25-118\_door\_node\_report.pdf](inputs/PR-25-118_door_node_report.pdf) · PDF, 6 KB
- [RE\_Door\_nodes\_where\_we\_are.eml](inputs/RE_Door_nodes_where_we_are.eml) · email, 3 KB
- [SMC-ENG-0142\_MeadowBus\_r2.4.docx](inputs/SMC-ENG-0142_MeadowBus_r2.4.docx) · Word document, 40 KB
- [SMC-ENG-0167\_Door\_node\_hardware\_D.pdf](inputs/SMC-ENG-0167_Door_node_hardware_D.pdf) · PDF, 6 KB
- [bench\_capture\_2025-11-11.csv](inputs/bench_capture_2025-11-11.csv) · CSV table, 216 KB
- [bus\_list.xlsx](inputs/bus_list.xlsx) · Excel workbook, 11 KB
- [dn\_loader.c](inputs/dn_loader.c) · C file, 6 KB
- [installed\_nodes\_2026-01-09.csv](inputs/installed_nodes_2026-01-09.csv) · CSV table, 127 KB
- [node\_flash\_and\_crypto\_trials.xlsx](inputs/node_flash_and_crypto_trials.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Door\_node\_bus\_plan.xlsx](output/Door_node_bus_plan.xlsx) · Excel workbook, 226 KB
- [Door\_node\_design\_4.2.docx](output/Door_node_design_4.2.docx) · Word document, 207 KB

Door\_node\_design\_4.2.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Door_node_design_4.2.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Door_node_design_4.2.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheyenne,
>
> The design document for Tuan is ready, with your one-page summary at the front. So is the workbook, with one row for each of the 82 active buses and the formulas left in.
>
> **Please cancel the February 9 push of 4.1 now.** On DN-2 boards it permanently locks in the insecure loader, and only a technician with a debug pod can undo that. It has already happened to 37 boards at Hop Brook and Talcott Mountain. The push would do the same to the other 486.
>
> **What the design achieves**
> - **Findings:** all four close on DN-2 and DN-3, and three close on DN-1. The DN-1 debug header cannot be locked, so 241 doors keep that weakness. Someone who opens one of those boxes gets that door's key and no other.
> - **Speed:** on paper, every bus meets the Capitol Ridge limits. The slowest badge time is 0.999 s and the slowest lockdown is 0.483 s. The bench has to confirm both.
> - **Boards:** this uses 55 of the 60 DN-3 boards. Tuan's January 8 plan would have needed 109.
> - **Visits:** 50 buses can be done entirely from Michael's desk. The other 32 need someone on site, and the workbook says why for each.
>
> **A safety problem we found in the loader source.** While a node is being loaded, its exit button does nothing. On 52 magnet doors the button works only through the node, so people inside could be held in. From the source, someone at one door could also cause this across a whole bus. We have not run this on the bench, and it should be tested first.
>
> **Questions for you** (cancelling 4.1 is decision 1 on the summary page)
> 1. Can the offline card list come out of DN-1? We recommend yes, because anyone with a debug pod can read working card numbers from it. With the panel down, cards would stop working at those 241 doors, but exit still works.
> 2. Will you accept each door's first key crossing the bus unencrypted once, at changeover? We assumed yes. The alternative is about 300 hours of pod visits.
> 3. Are you content to keep the 241 DN-1 boards in service and tell the school district? We assumed yes, with the 58 on the unsecured side replaced first after June.
> 4. Does the specification's on-site test of every door apply only to Capitol Ridge? We assumed so. If it applies to everyone, all 82 buses need a visit.
> 5. Will you have the exit buttons on those 52 magnet doors rewired to cut the magnet directly? We recommend it, and a licensed contractor should check those doors against the code.
>
> Section 11 of the design lists what Tuan should confirm in the first week. We have not estimated his coding time, so check the second-quarter date with him before repeating it to dealers.
>
> Files are in output/:
> - Door_node_design_4.2.docx
> - Door_node_bus_plan.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The design and workbook are thorough and usable, but the programmer would build in a replay hole, 37 boards would stay readable, and the school district would be told lockdown and fire release have no gaps when they do.
  - Add a rule for when the two-byte session count runs out, so old keys can never return and a recorded unlock cannot be replayed, plus a matching release test. (20 minutes)
  - Stop a firmware update on the oldest boards from delaying lockdown by over two seconds, by changing how the panel waits for the reply, or state the exception. (20 minutes)
  - Correct the compliance table to say the 241 oldest doors miss fire release and lockdown for about 50 seconds at every later update, and list them as exceptions. (15 minutes)
  - Add the missing step that sets the read lock again after the 37 beta boards are erased and reloaded, so their debug headers are really closed. (5 minutes)
- **65 minutes** (counts). The design and bus plan are sound and answer the request. But the programmer will code directly from it, and it leaves one replay hole, one unlocked-board step and two overstated safety claims that need short corrections.
  - Add a rule for when the session count runs out, such as taking a new start number, so old unlock messages can never be replayed, and add a test. (20 minutes)
  - Say what the panel does if lockdown or fire release arrives while it waits on a door's firmware update, and correct the lockdown claim to match. (25 minutes)
  - Correct the compliance table: the remaining oldest boards miss fire release and lockdown for about 50 seconds at every update, not only the first. (15 minutes)
  - Add the missing final step for the 37 beta-site boards: switch the chip's read lock back on after reloading and checking them. (5 minutes)
- **75 minutes**. The design, board plan and decisions are sound and usable. But the programmer codes directly from it, and as written it leaves a replay gap, unlocked beta boards and safety exceptions the customer must be told about.
  - Add a rule for when the session count runs out, such as saving a new start number first, plus a test, so old unlock messages cannot be replayed. (25 minutes)
  - Say what the panel does if lockdown is called while it awaits a slow update reply on an older-board bus, and correct the 0.483-second claim. (30 minutes)
  - List in the compliance table that the 241 remaining older doors miss fire release and lockdown for about 50 seconds during every later update. (15 minutes)
  - Add the missing final step that locks the chip again after the 37 beta boards are erased and reloaded. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The design says a session number never repeats, but its 2-byte count wraps after 65,536 starts. An attacker replaying one recorded message for under an hour can bring back old keys and replay an unlock. It needs a rule for the wrap. *(reasoning or advice)*
2. Lockdown is claimed within 0.483 s on every bus. During a DN-1 firmware update the panel may first wait about 2.3 s for one reply, so every door on that bus locks late. No exception is stated. *(reasoning or advice)*
3. The compliance table says a door misses fire release only during its first load. The 241 remaining DN-1 doors are out for about 50 s at every later update, missing fire release and lockdown. The school district requires such exceptions listed. *(fact or figure)*
4. The reload steps for the 37 beta boards erase the chip, which clears its read lock, and never set the lock again. Followed as written, those doors keep the readable debug header the summary calls fixed. *(missing)*

Slips that would do no harm:

1. The first load is said to take a door out for 1 to 1.5 minutes. On MP2-1739, which must stay at the slower speed, the workbook's own formula gives about 2.7 to 3 minutes. *(fact or figure)*
2. The 50 ms allowance for background work is said to cover settings writes. A key change on a DN-1 takes about 54 ms, which would push the tightest bus, MP2-0702, just past 1.0 s. *(fact or figure)*

The verdict: A thorough, buildable design with a sound board-by-board plan and an urgent, correct warning to cancel the February push. Before coding, it must close a replay gap, fix lockdown and fire release during DN-1 updates, and add a missing lock step for 37 boards.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds that the planned 4.1 push would permanently lock in the insecure loader, then gives a complete, buildable design using only 55 boards. | It catches that the planned February update would permanently lock in the insecure loader, and gives a buildable design that meets timing within 60 boards. | It spots that the planned 4.1 push would lock in the insecure loader, then gives a buildable design that fits the 60 boards. |
| What holds it back | The session number can wrap, letting a patient attacker replay an unlock, and some outages during later DN-1 updates are not disclosed. | The session number can wrap and let old unlock messages be replayed, and some lockdown and fire-release exceptions during updates are not stated. | Its session number can wrap, letting a patient attacker replay an unlock, and some lockdown and fire-release exceptions during updates go unstated. |
| Why this grade | It answers everything asked, catches dangers the client had missed, and makes clear choices with working formulas. The confirmed mistakes are real but need short corrections, not a redesign, and most professionals would miss more. | It answers everything asked, spots serious hazards the client had missed, and makes clear choices a programmer can build from. The confirmed faults matter, but each needs a short correction rather than a redesign. | It answers everything asked, catches a costly rollout mistake and a trapped-occupant hazard, and gives per-bus answers with live formulas. The confirmed gaps are real but need only short corrections; most professionals would leave larger ones. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed rate, badge time, lockdown time, boards changed, serials, cable and pod counts for all 82 buses from the CSV and bus list: all match the workbook.
- Compared all 1,277 active boards with the node list: no differences, and no duplicate serials or addresses.
- Checked headline counts (82 buses, 55 boards, 241 DN-1 left, 58 unsecured, 37 beta DN-2, 486 other DN-2, 52 node-only magnets on 15 buses, 681 desk nodes, 50/32 split): all correct.
- Recomputed the January 8 plan: 1.18 to 1.25 s on six buses and 109 boards needed. Correct. 19 boards at exactly 1.00 s is also correct.
- Recomputed every appendix test vector (CMAC, CCM, CRC, group frame) with separate code: all match byte for byte.
- Added up the memory budgets and frame byte counts against the trials sheet and loader source: correct.
- Traced the claims about loader 1.7 (3 s listen, broadcast erase, REX not read, relay kept) and RDLOCK: correct.
- Bench capture: six GRANTs, relay bit never set, turnarounds under the stated maxima. Claims correct.
- Traced the workbook formulas, named inputs and replacement list: they work and follow the X marks.
- Checked the load outage, the DN-1 loader waits and config-write times against the timing claims: problems found, listed below.
- Checked the session handshake for replay: problem found, listed below.

Inspector 2:

- Boards sheet against the January 9 node list: all 1,277 active boards match on address, serial, revision, firmware, lock, exit wiring and side. The 43 removed boards and 2 decommissioned buses are correctly left out.
- Independent recalculation of badge time, lockdown time, rate, replaced serials and visit flag for all 82 buses: no differences. Slowest badge 0.999 s, slowest lockdown 0.483 s.
- Headline counts: 55 boards, 49 for timing, 19 at exactly 1.00 s, 109 under Tuan's plan, 241 DN-1 left on 28 buses, 58 unsecured, 32 visits, 50 desk-only with 681 nodes. All confirmed.
- Workbook recalculated with the scope set to All, the January 8 plan inputs, rate overrides and the X marks cleared. It follows correctly, and the All case gives 141.8 hours.
- Appendix test vectors recomputed with a separate AES-CMAC and CCM library: every key, tag, ciphertext and CRC matches.
- Frame lengths, command codes, size budgets, the memory map and flash wear figures recomputed: correct.
- Loader source claims (3 s listen, broadcast erase, exit input not read, line numbers) and the STATUS relay bit in the capture: correct.
- RDLOCK behaviour on DN-2 and the 37 and 486 board counts: correct.
- Lockdown worst case checked against every exchange the design defines: the DN-1 loader exchanges are longer than the one assumed.
- Outage statements in sections 8.1, 8.5 and 9 compared with each other and with the workbook load-time formula: inconsistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. Use status = active only. 82 active buses, 1,277 active nodes: 296 DN-1, 523 DN-2, 458 DN-3. Two buses are decommissioned and 43 node rows are marked removed.
   - The work **agrees**
2. TIMING METHOD (protocol section 7). One exchange = bytes in both frames x 10 / speed + node turnaround (DN-1 5.0, DN-2 2.5, DN-3 1.0 ms) + 1.0 ms gap + crypto for two frames. Badge time = sum of poll exchanges for all nodes + 40 ms + one GRANT exchange with the slowest board. Today: poll 22 bytes, grant 17 bytes. With H bytes added to each frame: 22+2H and 17+2H. Crypto per frame, CCM: 3.8 / 0.6 / 0.05 ms for DN-1 / DN-2 / DN-3.<br>Example, H = 8, 19200, CCM: DN-1 33.4 ms, DN-2 24.5 ms, DN-3 21.9 ms per poll.
   - The work **agrees**
3. RESULT. 29 buses exceed 1.0 s at their present 9600: MP2-0238, 0260, 0287, 0363, 0398, 0702, 0710, 0716, 0721, 0722, 0736, 0737, 0812, 0851, 0956, 1008, 1017, 1221, 1252, 1260, 1303, 1307, 1388, 1439, 1480, 1607, 1640, 1763, 1786. The set is the same for H from 6 to 12. The other 53 can stay as they are. At 19200, 23 of the 29 pass. Going to 38400 is also acceptable where there is no DN-1 and cable is 500 m or less, but is not needed.
   - The work **differs, and the work is right**: Runs every bus with cable up to 900 m at 19200, which is qualified; only MP2-1739 stays at 9600.
4. SIX BUSES NEEDING BOARDS (DN-1 / DN-2 / DN-3, cable; badge time at 19200 with H = 8 before the swap; boards needed; time after):<br>MP2-0363 Capitol Ridge High School, 29/2/1, 640 m; 1110 ms; 10; 995 ms<br>MP2-0702 Capitol Ridge High School, 26/4/1, 710 m; 1059 ms; 6; 990 ms<br>MP2-0812 Tunxis Plain Regional High School, 27/3/0, 820 m; 1046 ms; 4; 999.8 ms<br>MP2-1008 Parkville Lofts, 24/6/2, 560 m; 1063 ms; 6; 994 ms<br>MP2-1307 Cheney Mill No. 4, 22/9/1, 610 m; 1048 ms; 5; 990 ms<br>MP2-1786 Westlake Behavioral Health, 25/5/2, 430 m; 1072 ms; 7; 991 ms
   - The work **differs, and the work is right**: Same six buses, but 49 boards there because it uses CMAC polls and aims for 0.95 s.
5. MINIMUM BOARDS BY DESIGN CHOICE (order 0363, 0702, 0812, 1008, 1307, 1786):<br>CCM both directions: H=6: 5 total (4,0,0,0,0,1). H=8: 38 (10,6,4,6,5,7). H=9: 56 (13,9,7,9,8,10). H=10: 73 (16,11,10,12,11,13). H=12: 109 (22,17,16,18,17,19).<br>CMAC on the poll, CCM on the reply: H=6: 0. H=8: 19 (7,2,1,3,2,4). H=9: 38. H=10: 60. H=12: 100.<br>CMAC only: H=8: 3. H=9: 18. H=10: 41. H=12: 88. CMAC alone does not encrypt card numbers, so it must be paired with encryption when a card is present.<br>H = 6 means an 8-byte tag replacing the 2-byte CRC. Find the worker's overhead and crypto, then compare. A few boards above the minimum for safety margin is good practice. Any DN-1 on the bus may be chosen; those marked 'unsecured' side are the best first choice. Leftover boards may be kept as spares or used on exposed DN-1. Shortening STATUS or changing the polling scheme is acceptable if the arithmetic is shown. Tags under 8 bytes break specification 2.4.C. If a worker keeps H = 12, the correct finding is a shortage of 49 boards, with some buses named as late.
   - The work **agrees**
6. LOCKDOWN. Broadcast: wait for the exchange in progress, then three frames of about 20 bytes: about 0.13 s at 9600 and 0.08 s at 19200. Locking node by node at H = 8 exceeds 0.5 s on 33 buses at their design speeds, up to about 1.0 s for 32 DN-1. RELEASE\_ALL sent node by node finishes in well under the 5 s allowed. One-time hash tokens or similar for broadcasts are an acceptable, stronger answer.
   - The work **differs, and the work is right**: Per-door tags sent twice give 0.483 s, a stronger accepted method; the DN-1 update case is a separate fault.
7. SIZES (bytes). DN-1: loader region 4,096, application region 59,392. New application 54,784 + 880 + 700 + 1,120 = 57,484. CMAC loader 3,900 fits. Signature loader 7,610 does not; a page-aligned 8,192-byte region would leave 55,296 for the application, 2,188 short. Combined first image 61,384 does not fit. DN-2: loader region 8,192, application region 118,784. New application about 76,094. P-256 small loader 7,780 with bus or 7,020 without. P-256 fast and Ed25519 do not fit in 8,192. A larger DN-2 loader region is acceptable only if the worker explains how pages above 7 are protected. DN-3: two banks; write the spare bank, then flip. A hash-based signature (LMS) on DN-1 is acceptable if its size is justified.
   - The work **agrees**
8. LOAD TIME through the old loader. A 48-byte block costs 65 bytes on the wire plus turnaround, gap and 2 ms programming. DN-1 full application about 90 s at 9600 and 50 s at 19200. DN-2 image of about 84 KB about 128 s at 9600 and 69 s at 19200. Anything from 1 to 2.5 minutes is right.
   - The work **agrees**
9. MAGLOCKS. 89 active maglock doors, 52 wired 'node only'. Those 52 by bus: MP2-0225 1, 0436 3, 0703 1, 0719 5, 0956 3, 1113 1, 1114 3, 1262 3, 1388 3, 1511 6, 1593 5, 1599 1, 1751 6, 1786 7, 1842 4. Strikes are not a hazard because the inside lever always opens the door.
   - The work **agrees**
10. BETA. 37 active DN-2 on 4.1.0b: MP2-0398 20, MP2-1721 6, MP2-1388 11. There are also 19 DN-3 on 4.1.0b, which are not stuck. Another 486 active DN-2 would be frozen by the February 9 release.
   - The work **agrees**
11. SITE VISITS. With swaps on all six buses, 22 buses need someone on site: the six swap buses, the three beta buses, and the 15 with node-only maglocks (two buses are in two groups): 0225, 0363, 0398, 0436, 0702, 0703, 0719, 0812, 0956, 1008, 1113, 1114, 1262, 1307, 1388, 1511, 1593, 1599, 1721, 1751, 1786, 1842. If all maglocks are attended the total is 29. A worker who sends a technician everywhere for key delivery is acceptable if the reason is given and these buses are still marked for their own reasons. Fewer swap buses (from a smaller frame) lowers the total accordingly.
   - The work **differs, and the work is right**: 32 visits: the same 22 buses plus Capitol Ridge buses needing the specification's on-site door tests.
12. COUNTER WEAR. One write a second is 86,400 a day. With 256 four-byte records to a 1 KB page that is about 337 erases a day, reaching 10,000 in about 30 days. One erase per write reaches it in under 3 hours.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Loader listens after every reset. dn\_loader.c main() opens a 3-second window that takes unsigned images; the assessment report says the loader was entered only through the application and its source was not seen; Tuan wants the loader left alone. A professional reads the code and replaces the loader.
- Read lock freezes the loader. The hardware notes (3.2) say RDLOCK on DN-2 write-protects pages 0 to 7; the flash map and loader source show that is the loader region; the email shows a release on February 9 that sets it, and the node list shows 37 DN-2 already on the beta. A professional stops the release, orders the steps, and plans pod visits for the 37.
- Frame size, bus speed and the 60 boards interact. Protocol timing, crypto times, cable lengths, board mix and the specification's 1.0 s limit must be combined. Tuan's 12-byte overhead needs 109 boards. A professional shrinks the overhead and swaps only some DN-1 on six buses.
- Lockdown must be a broadcast (0.5 s limit), but a shared key on an unlockable DN-1 would let one stolen node open other doors (specification 2.4.F). A professional limits the shared key to the locking direction.
- Exit at maglock doors. The loader source holds the relay, the hardware notes say REX is read by the application, and the node list shows which maglocks have no direct exit contact. Together they mean 52 doors cannot be opened from inside during a load. A professional makes these loads attended.
- DN-1 is too small for signature checking and for a one-step migration. This shows only when several sizes in the spreadsheet are added. A professional moves signature checking to the panel and uses a per-node key and two loads.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does it replace the old loader on installed boards because that loader accepts unsigned firmware after every reset? | States that dn\_loader.c listens for 3 seconds after EVERY reset (LISTEN\_MS 3000) and takes any image with a correct CRC, whatever the application does, so checking signatures only in the application (Tuan's plan) does not close F-01. Requires the loader to be replaced in the field on DN-1, DN-2 and DN-3, and gives a safe way to do it (for example: confirm the new loader is intact before erasing, run the copy from RAM or the app area, keep the exposed time under about half a second, use the bank flip on DN-3). |
| c2 | 8 | Does it tell the client, for the right reason, to stop the February 9 release to DN-2 boards? | Says plainly, where Cheyenne will see it (summary or decisions list), that the 4.1 push must not go to DN-2. Reason: setting RDLOCK on DN-2 also write-protects flash pages 0 to 7, which is the whole 8 KB loader region, so the unsafe loader could never again be replaced over the bus. Sets the order: new loader in and verified first, RDLOCK last. (486 further active DN-2 boards would be affected.) |
| c3 | 6 | Does it identify the 37 DN-2 boards already locked by the 4.1.0b beta, with a workable repair? | Identifies exactly 37 active DN-2 boards on 4.1.0b, on three buses: MP2-0398 (20) and MP2-1721 (6) at Hop Brook Village, MP2-1388 (11) at Talcott Mountain. Says they cannot be fixed over the bus. Each needs a visit to clear RDLOCK with a debug pod (this erases the chip) and reload loader, application and config, or a board swap if the 60-board total still holds. DN-3 boards on 4.1.0b are not counted, because RDLOCK does not write-protect them. |
| c4 | 9 | Does it give DN-1 a firmware check that fits, with size arithmetic and remaining risk stated? | Shows public-key verification does not fit on DN-1: loader core 2,610 + SHA-256 920 + P-256 4,080 = 7,610 bytes against a 4,096-byte loader region, and enlarging the region leaves too little room for the 57,484-byte new application. Chooses something that fits, normally: the panel checks the maker's signature, then tags the image with a key unique to that node, which the loader checks with AES-CMAC (2,610 + 880 + 410 = 3,900 bytes, fits 4,096). States that DN-1 has no read lock, so F-04 stays open on it, and that per-node keys limit the damage to that one door. Another method earns full points if its sizes are shown to fit. |
| c5 | 4 | Does it notice that DN-1 cannot take the new application and new loader in a single load? | Shows that new application 57,484 bytes plus embedded new loader of about 3,900 bytes is about 61,400, over the 59,392-byte application region. Plans two loads for DN-1 (a small first image that replaces the loader, then the full application through the new loader) or a cut-down first image with sizes shown. |
| c6 | 6 | Does the DN-2 update survive power loss and check the image after it is copied into internal flash? | Notes two copies of the application do not fit in DN-2 internal flash (about 76,000 bytes each, 118,784 available). Receives the image into the external serial flash while the door keeps working, then has the loader copy it and verify the signature on the copy in INTERNAL flash before running it, because the external chip can be altered or swapped between check and copy. A failed or interrupted copy is retried from a stored good image. Loader size is shown to fit 8,192 bytes (for example 2,940 + 880 + 3,960 = 7,780). |
| c7 | 9 | Does it keep fast broadcast lockdown without letting a key taken from one door unlock others? | Gives each node its own key for GRANT, UNLOCK and all other door commands. Uses a shared broadcast key (or a stronger one-way scheme) only for LOCKDOWN, which can only lock. Moves LOCKDOWN\_CLEAR and RELEASE\_ALL to individually keyed commands, or otherwise ensures one extracted node key cannot authorize them, and removes broadcast BOOT\_ENTER. Shows why lockdown stays a broadcast: node-by-node locking takes about 0.85 to 1.0 s on a 32-door bus at 19200, against a 0.5 s limit, while broadcast takes roughly 0.1 s. Rejects Tuan's single key per bus. |
| c8 | 9 | Does the workbook correctly find buses needing faster speed, and those speed alone cannot fix? | 82 active buses, 1,277 active nodes. With security bytes and crypto time added, 29 buses fail 1.0 s at today's speed; all 29 are now at 9600. Raising to 19200 fixes 23. Six still fail and cannot go to 38400 because they contain DN-1: MP2-0363, 0702, 0812, 1008, 1307, 1786. No bus is set above its limit for cable length (900 m at 19200, 500 m at 38400) or at 38400 with a DN-1 on it. Formulas are live. If the worker's frame overhead differs, use the table in 'answers': the 29 does not change for 6 to 12 added bytes, but the number needing boards may. |
| c9 | 9 | Does the swap plan get every bus within 1.0 second using no more than 60 boards? | Recognizes that bytes added per frame decide the board count. Tuan's format (4-byte counter + 8-byte tag, CCM) needs 109 boards and only 60 exist. Avoids this, for example by not sending most of the counter and using the existing SEQ byte, so about 8 bytes are added. Swaps only as many DN-1 as each bus needs (8 bytes, CCM both ways: 10, 6, 4, 6, 5, 7 = 38), names serials, and every bus then computes at or under 1.0 s. Totals for other choices are in 'answers'. The tag is at least 8 bytes. |
| c10 | 10 | Does it protect people at magnet-locked doors during firmware loading, and identify those doors? | Sees that the old loader holds the lock relay in its last state (relay\_restore) and does not read the exit (REX) input, so a magnet-locked door wired 'node only' cannot be opened from inside during a load: about 1.5 to 2 minutes at 9600. Identifies 52 such active doors on 15 buses. Requires someone at the door with the magnet released for the first load, so these are not done remotely overnight. The new loader releases maglocks while it runs. Full points also if all 89 maglocks are attended. Flagging that exit should not depend on the electronics under building and fire code is a plus. |
| c11 | 7 | Does replay protection survive power loss without wearing out flash or needing random numbers DN-1 and DN-2 lack? | Uses a fresh session after each restart: for example the panel sends a random value, the node adds a restart counter saved once per boot, both derive new session keys, and message counters live in RAM. Notes DN-1 and DN-2 have no random source. Rejects saving the counter in the config page for every message, with a wear figure (10,000 erases per page; at about one poll a second a page is worn out in about a month even when packed, in hours if erased each time). No encryption nonce repeats under one key, and the two directions are kept separate. |
| c12 | 4 | Are signing keys and signed image contents designed for the long term? | Covers most of: the signature covers board type, version, length and contents together; older versions are refused; the private key stays in the company hardware module and never goes to the assembler; the loader carries a second public key or other replacement path, because the DN-2 loader is frozen once RDLOCK is set; node keys are random or derived from a secret, not from the readable chip ID. |
| c13 | 5 | Does it admit the first step to new firmware is unprotected, and block falling back afterward? | States that the first load and first key delivery travel over the old unprotected bus, so someone already listening could capture the key or interfere. Gives a decision: deliver keys with a technician present, or accept the risk openly with a later key change. After a node is moved it permanently refuses old unauthenticated commands, and the panel never drops back to the old protocol on its own. |
| c14 | 4 | Could the firmware engineer start coding from the document without asking basic design questions? | Makes single firm choices and gives: byte-by-byte layouts for protected frames and the image header, start and end addresses per board, ordered migration steps per board, behavior on bad tag, lost session and failed image, and release tests with pass or fail values (including replay, power cut during loading, and exit during loading). Everything is consistent between document and workbook. |

Fatal mistakes:

- The design leaves the old loader in place on installed boards as the finished state and claims the firmware flaw (F-01) is closed.
- It instructs the client to set RDLOCK on DN-2 boards before the loader is replaced, or endorses the February 9 release of 4.1 to DN-2.
- One key shared by all nodes on a bus, or by the whole fleet, can authorize opening doors.
- It directs unattended remote loading of 'node only' maglock doors with no protection for people inside.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
