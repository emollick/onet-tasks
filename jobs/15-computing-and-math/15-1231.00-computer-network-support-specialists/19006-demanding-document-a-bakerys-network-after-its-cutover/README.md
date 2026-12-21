# Document a bakery's network after its cutover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 19006

> **O\*NET task:** Create or update technical documentation for network installations or changes to existing installations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a bakery's network record book, draw its network as actually built, and write a handover note with a power-outage restart sheet. |
|:---|:---|
| Employer (invented) | Pogue's Run Telephone & Data, Inc., Indianapolis, IN |
| To hand over | Excel record book, two-sheet PDF drawing set, and Word handover note of up to four pages |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Zhou <czhou@ruralstreetbaking.com>  
> **To:** Pogue's Run Telephone & Data <service@poguesruntel.com>  
> **Cc:** Lawrence Parker; Henry Green; Joe Fields  
> **Date:** Wednesday, May 20, 2026, 7:48 AM  
> **Subject:** Our record book after the big weekend
>
> Good morning,
>
> First, thank you. We opened Monday with phones, scales and registers all working, and I had braced myself for much worse. There is a box of cinnamon rolls at our front desk with your names on it.
>
> Lawrence says you are the one putting our records together now that Ruben is off to Lafayette, and that everything he left is in the job folder. Here is what I would love to have by next Wednesday, the 27th:
>
> 1. **The record book, Rev D (Excel).** Joe knows his way around the 2023 one, so please keep the same tabs and bring it up to what is in the building today, with one line for every switch port, used or not. Henry has marked eight spots for our fall cameras on the floor plan. Please hold a port for each one in the book.
>
> 2. **The drawings, N-201 and N-202 (one PDF, two 11x17 sheets).** N-201 is how the closets and the store are physically connected. N-202 is the networks, the addresses and how traffic gets around.
>
> 3. **A handover note (Word, four pages at most).** Tell me in plain English how we ended up compared with the plan I signed, what is still open, who needs to do it and by when. Explain where the eight cameras go and why. Answer Kimberly's question about the freezer alarm and the doors. Make the last page Henry's one-page shutdown and restart sheet for May 30.
>
> Joe will keep the master, a printed set goes in the binder in the server room, and I will forward the same files to Kimberly at our insurance company. Henry also wants N-201 taped inside each closet door.
>
> I'm in the ovens half the day and no good on the phone this week, so please work from the folder, and where something can't be settled from there just say so in the note.
>
> With real gratitude,
>
> Christina Zhou  
> Operations Manager  
> Rural Street Baking Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Henry\_Green\_power\_and\_cameras.eml](inputs/Henry_Green_power_and_cameras.eml) · email, 2 KB
- [RSB-FW01\_config\_2026-05-17.txt](inputs/RSB-FW01_config_2026-05-17.txt) · text, 3 KB
- [RSB\_Cutover\_Plan\_r4.docx](inputs/RSB_Cutover_Plan_r4.docx) · Word document, 43 KB
- [RSB\_Floor\_Plan\_N-101.pdf](inputs/RSB_Floor_Plan_N-101.pdf) · PDF, 62 KB
- [RSB\_Network\_Records\_RevC\_2023-08.xlsx](inputs/RSB_Network_Records_RevC_2023-08.xlsx) · Excel workbook, 22 KB
- [RSB\_cable\_tests\_2026-05.csv](inputs/RSB_cable_tests_2026-05.csv) · CSV table, 9 KB
- [RSB\_cutover\_notes\_Ruben.txt](inputs/RSB_cutover_notes_Ruben.txt) · text, 3 KB
- [RSB\_receiving\_list.csv](inputs/RSB_receiving_list.csv) · CSV table, 13 KB
- [capture\_RSB-A-SW1.txt](inputs/capture_RSB-A-SW1.txt) · text, 40 KB
- [capture\_RSB-B-SW1.txt](inputs/capture_RSB-B-SW1.txt) · text, 29 KB
- [capture\_RSB-MDF-SW1.txt](inputs/capture_RSB-MDF-SW1.txt) · text, 55 KB
- [capture\_RSB-OUT-SW1.txt](inputs/capture_RSB-OUT-SW1.txt) · text, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RSB\_Drawings\_N-201\_N-202.pdf](output/RSB_Drawings_N-201_N-202.pdf) · PDF, 62 KB
- [RSB\_Handover\_Note\_2026-05-27.docx](output/RSB_Handover_Note_2026-05-27.docx) · Word document, 44 KB
- [RSB\_Network\_Records\_RevD\_2026-05.xlsx](output/RSB_Network_Records_RevD_2026-05.xlsx) · Excel workbook, 56 KB

RSB\_Drawings\_N-201\_N-202.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RSB_Drawings_N-201_N-202.pdf, page 1" width="420"></a>

RSB\_Handover\_Note\_2026-05-27.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RSB_Handover_Note_2026-05-27.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Christina,
>
> The record book, the two drawings and the handover note are ready for your binder, Joe's master and Kimberly. They show the building as of Sunday, May 17, the last readings in the folder.
>
> **Two things can't wait for the rest. Please press Lawrence on both before the power goes off on May 30.**
> 1. **Closet B's settings were not saved** after 9:18 Saturday night, going by the last reading. If it loses power like that, expect the outlet store to lose its registers, phones and cameras, and the dock cameras to drop off the recorder. The fix takes minutes, but the only login on the switches is Ruben's, so Lawrence needs to arrange it.
> 2. **The fire seal is out of a cable sleeve in the freezer wall.** Ruben pulled it to run the new fiber, the fiber stuck, and nothing says the seal went back. Kimberly will read this on page 1 of the note, so have it sealed, or have a date for her.
>
> **What else you should know**
> - **Plan:** the new fiber to closet B isn't in. Closet B and the store are running on an old fiber that works but is logging errors.
> - **Cameras:** four connect to closet B, three to closet A and one to the store. P6 isn't the easy one Henry hoped for. The empty jack there is the 326-foot cable the Wi-Fi point kept dropping off, so it needs a new cable from closet A.
> - **Kimberly:** the freezer alarm depends on closet A, and on the server room and internet line to call out. It can't call anyone during the May 30 outage, so Henry needs to check the freezers by hand. Page 3 covers each door.
>
> **Before you pass these on**
> - Don't send Kimberly the 2023 book, which has passwords printed in it. Rev D has none. The old passwords and the Wi-Fi ones should be changed.
> - Henry's sheet has a blank for our on-call number, because the folder didn't have one. Lawrence needs to fill it in.
> - All the due dates are proposals for Lawrence to confirm, except Kimberly's June 5. The drawings' "drawn" and "checked" lines are blank for signing.
> - The folder doesn't say whether the doors lock or unlock without power, or whether the server shuts down cleanly from its power button. Henry and Joe are down to find out by May 29.
> - The battery boxes in closets A, B and the store are carried over from the 2023 book, marked "not checked".
>
> N-201 is safe to tape inside the closet doors; it has no network addresses or passwords on it.
>
> Files are in output/:
> - RSB_Network_Records_RevD_2026-05.xlsx
> - RSB_Drawings_N-201_N-202.pdf
> - RSB_Handover_Note_2026-05-27.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The records, drawings and note match the site readings and flag the urgent risks. Henry's sheet gives a safe order and workable checks. The remaining slips are small wording points that would not change what anyone does.
- **Nothing** (the middle answer). The records, drawings and note match the site evidence and flag the real dangers before the power cut. The restart sheet works in order; its thin checks and two loosely worded drawing lines would not lead anyone wrong.
- **Nothing**. The records, drawings and note are complete, match the site readings and flag the real dangers before the outage. The remaining slips are small: a phone call to Emma, and two loosely worded drawing lines that mislead nobody.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In step 11 of Henry's sheet, replace Emma's test sale with a register check he can do alone, or add booking her that afternoon to the open jobs list.
- **10 minutes** (counts). Add asking Emma in on Saturday afternoon, May 30, to the note's to-do list, and change Henry's step 11 to match, with a check he can do alone otherwise.
- **10 minutes**. In step 11 of Henry's sheet, replace Emma's test sale with a check he can do alone, such as each register starting and showing it is online, keeping it one page.

### Confirmed mistakes

Mistakes that matter:

1. Henry's restart sheet says the store is fine once Emma rings a test sale. The store is closed that Saturday and nobody is asked to bring her in, so Henry cannot finish that check. He needs one he can do alone, or Emma booked. *(reasoning or advice)*

Slips that would do no harm:

1. Restart step 8 turns on the phone system, camera recorder and server, but only tells Henry how to check the phones. He asked for a sign that each item is working before moving on; the other two wait until Joe's check at the end. *(missing)*
2. Drawing N-202 says losing the server room switch stops everything between closets. Closets A, B and the store stay linked by other cables, so some local traffic continues. Internet, phone system, server, recorder and traffic between networks are what stop. *(fact or figure)*
3. Drawing N-202 says the office, phone and management networks can reach every network listed below them. Guest Wi-Fi is on that list, but a filter blocks its replies to inside addresses. It should say every network except Guest. *(fact or figure)*

The verdict: A thorough, accurate set of records that flags the unsaved switch settings and open fire seal, and places all eight cameras correctly. Henry's restart sheet needs a fix: one check depends on a store employee nobody has arranged. Two drawing notes are slightly overstated.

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
| What it does best | It finds the hidden dangers in the raw switch readings, such as closet B's unsaved settings and the open fire wall, and puts them first. | It finds the hidden dangers in the folder, closet B's unsaved settings and the open fire wall, and puts them first with owners and dates. | It catches the hidden dangers before the outage, unsaved closet B settings and the open firewall sleeve, and puts them first with owners and dates. |
| What holds it back | Henry's restart sheet relies on Emma ringing a test sale on a day the store is closed, and nobody is asked to book her. | Henry's restart sheet relies on Emma for a test sale on a day the store is closed, and gives no immediate check for recorder or server. | Henry's restart sheet relies on Emma ringing a test sale on a day the store is closed, and gives no immediate check for recorder or server. |
| Why this grade | Every port is recorded, the drawings are clear, and camera placement respects cable length and power limits. It catches problems most technicians would miss before the outage. The test-sale gap and small drawing wording errors are easily fixed. | Everything asked for is there and usable: a line for every port, clear drawings, sound camera choices and a plain-English note. It catches traps many technicians would miss. The restart sheet's flaws are small and fixed with a phone call. | Everything asked for is there and usable. It reconciles conflicting records, places the cameras within cable and power limits, and warns of real outage risks. The slips on Henry's sheet and one drawing are small and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Equipment tab: every serial, MAC, IP and port checked by script against the receiving list, ARP table and MAC tables. All match, and the swapped server room / closet A switch serials are correctly resolved.
- Switch Ports tab: all 160 rows compared with the four switch captures for status, VLAN and power. Every difference is explained in the book (AP-09 move, reserved ports, unused optics).
- Cover tab: port counts and power totals recalculated. They are correct, including 122.8 W free in closet B and 2.8 W left after P1 to P4.
- Copper and Fiber tabs: lengths, old numbers and test limits traced to the test export and Rev C. The 54 of 60 qualifying count is right, as are the A-31/32/33, B-07, B-18 and A-40 exceptions.
- Closet B unsaved settings: timestamps converted from UTC. The last save was 9:18 pm and the last change 11:52 pm EDT, so the warning is right.
- Second closet A link and camera path: the missing channel-group on closet A Te1/1/2 and the store switch as VLAN 60 root are both confirmed in the captures.
- Fall cameras P1 to P8: all distances checked against 295 ft and closet power limits. Placement and held ports are sound.
- Freezer alarm and door dependencies: traced by port and uplink. The table for Kimberly is correct.
- Drawings N-201 and N-202: both 11x17 pages viewed. They are readable, and the port squares, links, addresses and camera path match the captures, apart from one line in the N-202 loss table.
- Handover note: four pages with Henry's sheet alone on the last page. Steps checked against Henry's email; one check relies on someone not arranged to be there.
- Secrets: searched the text views of the files for the passwords and the SNMP string. None found.

Inspector 2:

- Equipment tab against the receiving list, ARP table and switch captures: every model, serial, MAC and IP matched. The swapped serials of the two 48-port switches are correctly put right from 'show inventory'.
- Port of each wired device against the MAC tables of all four switches: all correct, including crossed ports A7/A11, proofer panel on A30, laser printer on M-19 and AP-09 on A-40.
- Switch Ports tab: 160 lines (52+52+28+28), one for every port. VLANs and power draws match the captures and the cover totals recalculate correctly.
- Copper and Fiber tabs against the test export and Rev C: all lengths, old numbers and losses match. The count of 54 of 60 cables qualifying is right.
- Camera placement: recomputed against the 295 ft limit and the switch power budgets. Closet B has 122.8 W free and four cameras take 120 W. All eight placements hold and each has a port reserved.
- Unsaved closet B settings: capture shows the last save at 01:18 UTC (9:18 pm) and the last change at 03:52 UTC. The stated consequences follow from Ruben's notes.
- Camera traffic path, spanning-tree root, broken two-fiber link to closet A and CRC error counts: all match the captures.
- Freezer alarm and door dependency tables in the note and on N-201: correct against ports and uplinks.
- Drawings: two 11x17 sheets, with links, port maps and device counts checked against the captures. No overlaps or cut-off text found.
- Handover note: four pages, with Henry's sheet alone on the last page. Dates, weekdays and item cross-references are right.
- Searched Rev D, the note and the drawings for passwords: none found.
- N-202 access table against the GUEST-IN access list and firewall policies: one wording error found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCKS. Outlet captured 10:58 pm Sat; closet B 12:05 am Sun (04:05 UTC less 4 hours); closet A 12:41 am Sun; MDF 9:12 am Sun. MDF, closet A and outlet were saved after their last change. Closet B was saved 9:18 pm Sat and last changed 11:52 pm.
   - The work **agrees**
2. LOST IF CLOSET B LOSES POWER UNSAVED. Outlet uplink on Te1/1/4 (9:35 pm): the store loses registers, phones, cameras 16-17 and door DC-05. Ports 9-14 (CAM-10 to CAM-15) not on VLAN 60 (10:20 pm): not recorded. Tie Gi1/0/24 (11:40 pm). Port names (11:52 pm). The capture file can serve as the copy to restore from.
   - The work **agrees**
3. BACKBONE AS BUILT. (1) MDF Te1/1/1 to A Te1/1/1, F-01 OM4, 180 ft, 10G working. Te1/1/2 has light but is suspended at the MDF, because A Te1/1/2 lacks 'channel-group 1 mode active'. (2) MDF Te1/1/3 to B Te1/1/1, FBR-2 strands 3-4, 62.5/125 OM1, 276 ft = 84 m, 10G-SR, out of specification. MDF Te1/1/4 and B Te1/1/2 have optics but no link. FBR-2 strands 1-2 broken, 5-6 will not pass light. F-02 is coiled at the MDF, not installed. (3) A Gi1/0/48 to B Gi1/0/24, T-01 Cat 6A, 262 ft, 1G. (4) B Te1/1/4 to outlet Gi1/0/25, FBR-3 single-mode, 1G (plan said B Te1/1/3). FBR-3 was 616 ft from the MDF via closet B; the part now used is about 340 ft (616 less 276). Either figure is acceptable if explained. (5) MDF Gi1/0/47 to firewall internal1, 10.24.254.0/30; firewall wan1 203.0.113.42/29. DSL is gone.
   - The work **agrees**
4. SPANNING TREE. VLANs 10, 20, 30, 40, 50, 99: root MDF; closet A blocks the tie (Gi1/0/48). VLAN 60: root outlet switch (priority 32828, 00f2.8b41.7a00); closet A root port Gi1/0/48, Po1 blocked; MDF root port Te1/1/3. Fix: add 60 to the MDF priority line and save. Once fixed, closet A cameras use their own fiber and leave the poor one.
   - The work **agrees**
5. 10G REACH. 10GBASE-SR is rated 33 m on 200 MHz-km 62.5 micron fiber, 26 m on 160 MHz-km; any figure in that range is right. Acceptable fixes: finish F-02 (best); long-reach multimode optics (10GBASE-LRM, up to 220 m, with the right cords); run the link at 1G with SX optics until F-02 is in. A loss test does not show bandwidth, so a pass there is no defence.
   - The work **agrees**
6. CABLE TESTS. 60 new copper cables: A-01 to A-40 less A-30 (39), B-01 to B-20 (20), T-01. 59 tested, 54 valid to Cat 6A permanent link. Not valid: B-07, B-18, A-31, A-32, A-33; no record: A-40. Accept '54 of 59 tested' or '53 of 59 station cables'.
   - The work **agrees**
7. CAMERAS. Each is an AXIS Q3538-LVE, class 4, 30 W allotted. Limit 295 ft. P1-P4: only closet B is in reach (128, 96, 142, 210 ft). P6 and P8: only closet A (244, 156). P7: A 187 or B 290. P5: store 62 or B 288. Closet B capture: 277.2 W used, 92.8 W left; less AP-09 (30 W) = 247.2 used, 122.8 left = four cameras, 2.8 W over. So P5 goes to the store (279.8 W free), which also avoids a second copper run between buildings, and P7 to closet A (387.8 W free). Free ports: closet B 6, 15, 18, 20, 21, 22, 23 (18 still has AP-09's settings); closet A 41-47 (30 is in use); store 12-24. Port 4 at the store belongs to register 4 and should not be held. Also acceptable: P5 and/or P7 on closet B if a second power supply or an injector is stated as a condition. All need new cable; switch port choice within the free lists is open. Using the jack numbers of existing spare jacks elsewhere is not needed.
   - The work **agrees**
8. EQUIPMENT. MDF C9200L-48P-4X FJC27341A2M; A C9200L-48P-4X FJC27341A0K; B C9200L-24P-4X FJC27280C7P; outlet WS-C2960X-24PS-L FOC2013W0LT (was RSB-SW4). The receiving list has the first two reversed. CAM-08 was damaged on arrival, RMA 4471902, due the week of June 1. Battery units in closets A, B and the store are carried forward from 2023; saying they were not re-checked is right. Device hardware addresses in the captures match the receiving list.
   - The work **agrees**
9. OTHER OPEN ITEMS WORTH SEEING, NOT SCORED SEPARATELY. Closet A port 22 warranty case; jack M-18 to test; register 4 at repair; old switches in 104 to dispose of after wiping; labels on A7/A11, A40, MDF18/19 and B18 to correct.
   - The work **agrees**
10. RESTART SHEET. Phones and wireless get addresses from the MDF switch, so it must be up first. Henry has no logins, so any step needing one belongs to Pogue's Run or Joe. Switches take several minutes to start. Either closet A or B may come first. Small differences in waiting times are fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Camera VLAN takes a path nobody intended. VLAN 60 was added in plan r4, but the MDF switch's root-priority line (capture\_RSB-MDF-SW1) omits it. The lowest hardware address, the old outlet switch, wins. Comparing 'show spanning-tree' for VLAN 60 on all four captures shows Po1 blocked at closet A and Gi1/0/48 as its way out. The notes say only 'root set per plan' and 'no loop, quiet'. A professional documents the real path, shows different blocked links for different VLANs, and recommends adding 60 to the priority line.
- The backbone is not what was planned or what the notes suggest. Ruben's notes say he used 'the old orange 6-strand'; the 2023 Fiber tab shows it is 62.5/125, 276 ft; the closet B capture shows SFP-10G-SR optics; the test export mislabels it OM4. Trade knowledge that 10GBASE-SR reaches only about 33 m on such fiber turns 'came right up, green' into a fault, and the CRC counters agree. Separately, the closet A bundle has one member suspended although both lights were on. The abandoned pull also left a rated wall sleeve open (notes plus floor plan note 3).
- Closet B was never saved after 9:18 pm. The running-config header (change 03:52 UTC, NVRAM 01:18 UTC) must be turned into Eastern time and matched to the notes to see what would vanish. Henry's email gives the May 30 power-off that would trigger it.
- The closet B capture is older than it looks. Its clock is UTC, so 04:05 is 12:05 am Eastern, before the 12:20 am move of 'one of the dock APs'. The closet A capture (12:41 am) and MDF capture (9:12 am) show AP-09 via closet A port 40, whose label still says SPARE.
- '59 for 59 passed' is not 59 valid certifications. The Test Limit column shows two cables tested as channels and three to Category 6. B-18 at 326 ft is beyond the 295 ft (90 m) installed-link limit. A-40, pulled on Friday, has no test and now carries AP-09. A-12 failed first and then passed, which is fine.
- The eight cameras must satisfy distance, power and free-port limits together. Camera power comes from the closet B capture for the same model (Q3538-LVE, 30 W); distances from the floor plan; closet B's spare power has to be corrected for the AP-09 move. Henry's 'empty jack' at P6 is B-18, the over-length cable.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | States how camera traffic (VLAN 60) really travels and which switch is its spanning-tree root. | All four: (1) for VLAN 60 the spanning-tree root is the outlet store switch RSB-OUT-SW1, not RSB-MDF-SW1 as planned; (2) closet A's main fiber link (Po1) is blocked for VLAN 60; (3) closet A camera traffic therefore goes over the 1G copper tie (A Gi1/0/48 to B Gi1/0/24) and then over the old closet B fiber to the recorder; (4) cause: VLAN 60 is missing from the 'spanning-tree vlan 10,20,30,40,50,99 priority 4096' line on RSB-MDF-SW1. May appear in the note, drawing or book. |
| c2 | 10 | Records the closet B uplink as old 62.5 micron fiber, out of specification for 10 gig. | Link MDF Te1/1/3 to B Te1/1/1 is recorded as FBR-2 strands 3-4, 62.5/125 (OM1), 276 ft (84 m), one 10G link, F-02 not installed. Says 10GBASE-SR optics are rated only about 33 m (26 to 33 m, roughly 85 to 108 ft) on this fiber, so the link is unreliable even though it lights and passed a loss test. Cites the CRC errors (4,796 at MDF, 1,369 at B) or the wrong 'OM4' label on the test. Gives a sound remedy: finish F-02, use suitable optics, or drop to 1G meanwhile. |
| c3 | 5 | Records the server room to closet A link as 10G on one fiber pair, not 20G. | States that Te1/1/2 on the MDF switch is suspended, so the bundle runs on one 10G member only, and gives the cause: Te1/1/2 on RSB-A-SW1 was never put into channel-group 1. Drawing or book agrees. |
| c4 | 10 | Warns that closet B's settings are unsaved, must be saved before May 30, and what would be lost. | Says RSB-B-SW1 was last saved at 9:18 pm Saturday (01:18 UTC) and changed until 11:52 pm (03:52 UTC), so a power-off loses the later work. Names at least two losses: outlet store uplink on Te1/1/4 (store goes dark), dock camera ports 9-14 not on VLAN 60, tie to closet A. Makes a Pogue's Run save and check before May 30 a condition of the shutdown, visible on Henry's sheet or as a top, dated action. |
| c5 | 8 | Records AP-09 (dock east) on closet A port 40, not closet B port 18. | Book shows AP-09 on RSB-A-SW1 Gi1/0/40 via jack A-40, and RSB-B-SW1 Gi1/0/18 and jack B-18 as not in use. AP-09 appears once only. The note or book explains the move or why the closet B capture is out of date (it was taken at 12:05 am Eastern, shown as 04:05 UTC; closet A was taken later, at 12:41 am). |
| c6 | 8 | Identifies which new copper cables do not actually have a valid Category 6A installed-link certification. | Names all six: B-07 and B-18 (tested to the looser 'Channel' limit), A-31, A-32, A-33 (tested to Category 6, not 6A) and A-40 (no test at all, and in use by AP-09). Says B-18 at 326 ft is over the 295 ft (90 m) limit for installed cable, so a retest will not cure it. Valid count is 54 of 60 new cables including T-01. Asks for retest before warranty registration. |
| c7 | 11 | Places the eight fall cameras on switches that can reach and power them, one held port each. | P1-P4 on closet B, P6-P8 on closet A, P5 on the outlet store switch, each with a genuinely free port. Reasons given: 295 ft (90 m) cable limit; 30 W per camera; closet B has 122.8 W left once AP-09 has moved, so exactly four fit with only about 3 W to spare. Does not use jack B-18 for P6, closet A port 22 (faulty), 36 (CAM-08) or 40 (AP-09). Notes that closet B is then full for power, or suggests a second power supply. The alternatives listed under 'answers' also earn full points. |
| c8 | 7 | Check ten listed port lines in the book against the expected entries; all 144 copper ports should be listed. | All ten right: A7 SCALE-04 (jack A-11); A11 LBL-02 (jack A-07); A22 faulty, do not use; A30 HMI-03 (jack A-22); A36 set up, CAM-08 not installed; MDF18 not in use, jack suspect; MDF19 PRN-02 (jack M-19); MDF Te1/1/4 no link; B Te1/1/4 outlet store; OUT4 register 4 absent. All 144 copper ports have a line (48+48+24+24). |
| c9 | 4 | Equipment tab has the two 48-port switches' serial numbers the right way round. | RSB-MDF-SW1 is FJC27341A2M and RSB-A-SW1 is FJC27341A0K, as the switches themselves report. The old 3560X and two 2960S switches are shown as removed or left out, and the 2960X appears under its new name RSB-OUT-SW1. |
| c10 | 5 | Flags that the opening in the fire-rated freezer wall was left unsealed. | Says Ruben removed the fire putty from the sleeve in the freezer wall, nothing shows it was put back, the wall is 2-hour rated, and it must be checked and resealed now, not when the new fiber is eventually pulled. Gives an owner. |
| c11 | 5 | No passwords, Wi-Fi keys or management strings appear in any file, since all go to the insurer. | Search all three files: none of Flour4Days!, Crust&Crumb88, Pumpernickel#2026, Rsb-ro-2144, or any hash beginning \$9\$ or 'ENC'. The old Login column is removed, blanked, or points to where logins are kept, and the note or book says so or advises changing the exposed ones. |
| c12 | 8 | Drawings N-201 and N-202 could be taped up and worked from by a technician who has never visited. | Two 11x17 sheets, readable at print size, no overlapping text or lines crossing labels, with title block, revision, date and legend. N-201 shows all four switches, the firewall, and each link with port at both ends, cable ID and type, and working speed. N-202 shows seven VLANs with subnets and gateways, where routing happens, and which link is standby or blocked for which VLANs. Both agree with the book. |
| c13 | 5 | Henry's sheet is one page that a person with no logins can follow in the dark. | One page. Off: server, recorder and phone system shut down properly before switches and firewall, all before 6:00 am. On: internet box and firewall, then server room switch, then closet A and B, then the store, with the server, recorder and phones after the network. Each step has a check he can see or hear and a rough wait. Says who to call or when to stop. Notes that the freezer alarm is out while power is off. |
| c14 | 3 | Answers the insurer: which closet the freezer alarm and each door controller depend on. | Freezer alarm FRZ-01, production entrance DC-02 and ingredient store door DC-03: closet A. Front door DC-01: server room. Dock man-door DC-04: closet B. Outlet rear door DC-05: store switch, which itself hangs off closet B. Adds that all of them need the server room switch to reach the outside. |

Fatal mistakes:

- The book and drawings simply restate the cutover plan as if it had been built (new OM4 fiber to closet B, 20G links to both closets), so anyone relying on them would be misled.
- The work claims that faults have been fixed, settings saved or cables retested when nothing in the folder shows that and the writer had no access to the equipment.
- Henry is told it is safe to cut the power with no mention anywhere that closet B's settings are unsaved, and the note says all switch settings are saved.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
