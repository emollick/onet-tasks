# Write the yard office kit installation procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16078

> **O\*NET task:** Document procedures for hardware and software installation and use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a step-by-step installation procedure for a standard phone and network kit used at construction yards, plus a one-page user card for yard staff. |
|:---|:---|
| Employer (invented) | Teche Ridge Line Constructors, Inc., Lafayette, LA |
| To hand over | Word installation procedure (TP-231 Rev 0) and one-page PDF user card |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#yok3-rollout** (Mon, June 15, 2026)
>
> **Angela Alvarez** 8:14 AM  
> Layla, the YOK-3 needs its installation procedure before the next crew does LA-118 on Wednesday, June 24. It's yours. TP-231, Rev 0, Word, on the TP template. Every section filled in, no guidance text left behind.
>
> **Angela Alvarez** 8:17 AM  
> The readers are two technicians who have never touched this kit, and there are 30-odd yards after this one. They should get from the bench to a signed acceptance record without calling us for anything we already know. Right order, actual values, actual commands, and what they should see after each check. "Configure the router per standard" is not a step.
>
> **Angela Alvarez** 8:18 AM  
> Write the body for any yard, broadband or cell-only. Fill in Appendix A for LA-118, and put the LA-118 cable drops in Appendix B.
>
> **Emeka James** 8:22 AM  
> My pilot notes are in the folder. They're in the order I did it, which is not the order to do it. Read the "next time" lines.
>
> **Angela Alvarez** 8:25 AM  
> Where Emeka's notes and Ashley's workbook differ, the workbook governs. She changed the port map after the pilot.
>
> **Layla Stevens** 8:31 AM  
> Anything for the yard staff?
>
> **Angela Alvarez** 8:36 AM  
> Yes. A one-page card, letter size, PDF, made up for LA-118. It gets laminated and hung in the trailer. The people reading it are a superintendent and a clerk, not technicians. How to use the phones and Wi-Fi, 911, what happens when the power or the internet goes out, what to leave alone, who to call.
>
> **Angela Alvarez** 8:37 AM  
> No passwords or keys in either one. Vault entry names are fine in the procedure and don't belong on the card.
>
> **Angela Alvarez** 8:38 AM  
> Both to me by end of day Thursday. I sign on Monday, so leave the approval block blank.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LA-118\_site\_survey\_2026-06-09.pdf](inputs/LA-118_site_survey_2026-06-09.pdf) · PDF, 6 KB
- [Pilot\_notes\_LA-104\_E-James.docx](inputs/Pilot_notes_LA-104_E-James.docx) · Word document, 39 KB
- [SK-231\_YOK-3\_one-line\_and\_layout.pdf](inputs/SK-231_YOK-3_one-line_and_layout.pdf) · PDF, 8 KB
- [TP\_template\_rev5.docx](inputs/TP_template_rev5.docx) · Word document, 40 KB
- [YOK-3\_engineering\_workbook\_rev3.xlsx](inputs/YOK-3_engineering_workbook_rev3.xlsx) · Excel workbook, 26 KB
- [YOK-3\_vendor\_install\_extracts.pdf](inputs/YOK-3_vendor_install_extracts.pdf) · PDF, 17 KB
- [YOK3-RTR-BASE\_rev3.cfg](inputs/YOK3-RTR-BASE_rev3.cfg) · CFG file, 2 KB
- [YOK3-SW-BASE\_rev3.cfg](inputs/YOK3-SW-BASE_rev3.cfg) · CFG file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA-118\_Yard\_Staff\_Card.pdf](output/LA-118_Yard_Staff_Card.pdf) · PDF, 37 KB
- [TP-231\_YOK-3\_Installation\_Procedure\_Rev0.docx](output/TP-231_YOK-3_Installation_Procedure_Rev0.docx) · Word document, 526 KB

LA-118\_Yard\_Staff\_Card.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LA-118_Yard_Staff_Card.pdf, page 1" width="300"></a>

TP-231\_YOK-3\_Installation\_Procedure\_Rev0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TP-231_YOK-3_Installation_Procedure_Rev0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Angela,
>
> TP-231 Rev 0 is ready for your signature, along with the one-page LA-118 yard card. The procedure is on the TP template at 32 pages. It runs from the pre-bench requests to the signed acceptance record, for broadband or cell-only yards. Appendix A and the cable drops in Appendix B are filled in for LA-118, and the approval block is blank.
>
> **Needed before June 24**
> 1. **Send the LA-118 requests now; don't wait for Monday's signature.** The 911 record and SIM activation are due by Monday, June 22. That assumes the bench day is Tuesday, June 23. Phone load and the Wi-Fi entry are due by Tuesday. Everything to send is in Appendix A.
> 2. **Ask Ngozi about the Pelican letter.** The survey says it approves two holes, the closet wall and the closet floor. The raceway also has to get through the interior partitions, and nothing I have says that's approved.
> 3. **Send a longer 6 AWG ground wire.** I estimate the LA-118 run at about 60 ft, and the kit has exactly 60 ft. The procedure tells the crew to take 75 ft.
> 4. **Pull bonding jumpers from stock.** SK-231 bonds five items to the ground bar, but the BOM lists no jumpers. I added them to the materials list.
>
> **For Ashley**
> - **UPS card login:** The sources don't say whether to change the card's password. The procedure uses the label login, with YOK3-UPS as the fallback.
> - **Georgia yards:** The router base config sets Central time everywhere, which is wrong for GA-008 and GA-013. LA-118 is not affected.
>
> **Please check what I added**
> - **My judgment, not from the folder:** pilot drill sizes, a 75 ft test lead for the bond readings, the PPE and some of the hazards (for Nicholas to review), and the 10-minute, 15-minute and 1-hour "call the NOC" waits on the card.
> - **Site time:** the 6-hour total is Emeka's; the split by stage is mine.
> - **Template text:** I removed the "Standard text. Do not change." lines as author guidance. The standard bullets are unchanged.
> - **Title block:** it is dated June 18 and shows my department; add my job title if you want it.
>
> Where the pilot notes and the workbook differ, I used workbook rev 3. There are no passwords or keys in either file, and no vault names on the card.
>
> Layla
>
> Files are in output/:
> - TP-231_YOK-3_Installation_Procedure_Rev0.docx
> - LA-118_Yard_Staff_Card.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 3 | 1 |
| Without it | 16 minutes | 4 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The procedure and card are complete, well ordered and match the source values. A few short lines are missing where a first-time crew could climb unwarned, stall at the bench, or leave a yard stuck on one carrier.
  - At step 8.4, say that someone must climb the ladder again to measure at the antenna bracket, and repeat the ladder safety warning before it. (5 minutes)
  - Put the laptop back on its normal network setting before the company files are copied, and add the missing checksum files to the laptop copy list. (8 minutes)
  - In the troubleshooting entry for a blinking cellular light, add the command that returns the router to automatic choice of carrier. (3 minutes)
- **16 minutes** (counts). The procedure and card are complete, in the right order, and match the engineering data. A missing ladder warning and a few gaps in the instructions should be fixed before signing, because first-time crews will follow it literally.
  - Before step 8.4, say the crew must climb the ladder again to measure at the antenna bracket, and repeat the ladder safety warning there. (5 minutes)
  - In the laptop preparation steps, restore the normal network setting before copying company files, and copy the checksum files to the laptop so downloads can be checked. (8 minutes)
  - In the blinking cellular light entry of the troubleshooting table, add the command that returns the router to automatic carrier choice afterward. (3 minutes)
- **21 minutes**. The procedure and card are complete, well ordered and match the source values I compared. A few short steps are missing, and first-time crews could climb without a warning, stall on the bench or leave a yard on one carrier.
  - At step 8.4, tell the crew they must climb the ladder again to measure at the antenna, and put the ladder safety warning before it. (5 minutes)
  - Fix the bench file steps: restore the laptop's normal network setting before copying, and put all the checksum files on the laptop so the comparisons can be done. (10 minutes)
  - In the 911 address test, say that the briefing room phone needs its Call key pressed before dialing 933. (3 minutes)
  - In the troubleshooting table, add that the router must be set back to automatic SIM choice after trying the other SIM card. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Step 8.4 has the crew measure at the antenna bracket, about 12 ft up, without saying they must climb again or repeating the ladder warning. The company template requires a warning before any step where people can be hurt. *(missing)*
2. The 911 address test tells the crew to dial 933 and press Send on every phone. The briefing room conference phone needs its Call key pressed first, and the procedure never says so to readers new to the kit. *(missing)*
3. The troubleshooting fix for a blinking cellular light says to select the other SIM card, but not to return the router to automatic afterward. Used after the install, it leaves the router locked to one carrier, even through a restart. *(reasoning or advice)*
4. The crew must compare the switch software with its checksum file, but no step copies that file to the laptop. The router's checksum files are only on the USB drive, which is in the router when they are needed. *(missing)*

Slips that would do no harm:

1. The internet modem is already powered at this yard, but no step unplugs it before it goes in the cabinet. That contradicts the rule that nothing is energized until the grounding and outlet checks pass. *(missing)*
2. Routers already on newer software skip ahead past the only step that inserts the USB drive, so the next commands would find no drive. Kits ship with older software, so this rarely arises. *(does not work)*
3. Step 6.13 gives the laptop a fixed address with no gateway for the battery unit. Step 6.18 then copies files from the company share, but the laptop's normal network setting is not restored until 6.31. *(does not work)*

The verdict: A thorough, well-ordered procedure and a clear staff card, with the LA-118 addresses, extensions, limits and dates all correct. A few steps need fixing before issue: a missing ladder warning, the conference phone's Call key, a missing checksum file and an incomplete SIM fix.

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
| What it does best | It turns scattered notes, workbook and vendor data into one correctly ordered procedure, with real commands, expected readings and hold points a new crew can follow. | It turns scattered notes, workbook and vendor data into one correctly ordered procedure with real commands, expected results, hold points and a complete LA-118 data sheet. | It puts scattered sources into one correct working order, with exact commands, expected results, hold points and a fully filled LA-118 data sheet. |
| What holds it back | A few steps leave newcomers short: no repeat ladder warning at the bracket test, no Call key for the conference phone, and a missing checksum file copy. | A few steps leave first-time crews short: no ladder warning at the bracket measurement, no Call key for the conference phone's 933 test, and a checksum file never copied. | A few steps miss something first-time crews need: a repeat ladder warning, the conference phone's Call key, and returning the router to automatic. |
| Why this grade | Both documents are complete and nearly ready to sign. Site values match the sources, pilot lessons are built in, and the card is clear. The gaps are small fixes; most professionals would leave more. | Two newcomers could take this kit from bench to signed record with few calls. It follows the current workbook, applies the pilot's lessons and includes a clear staff card. The gaps are real but quickly fixed at review. | Two newcomers could take this kit from bench to signed record, and the staff card is clear and ready to hang. The confirmed gaps are real but few, and quickly fixed before Monday's signature. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The procedure and yard card are complete, accurate and well ordered. But new crews will follow it literally at 30-odd yards, and the cabinet lift cannot be done safely as written. The fixes are short.
  - Rewrite the cabinet lifting steps so a temporary support or third person holds the 48 lb cabinet, and put the lifting warning before the first time it is held up. (15 minutes)
  - Add a step to unplug the already running internet modem before it goes into the cabinet, so nothing is powered before the grounding and outlet checks. (5 minutes)
- **20 minutes** (counts). The procedure and card are complete, accurate and well ordered. But the cabinet-hanging steps leave nobody free to drive the screws, a lifting risk repeated at 30-odd yards. The other slips are ones a crew would sort out on the spot.
  - Rewrite the steps for trial-fitting and hanging the 48 lb cabinet so a temporary support or third person holds it, with the lifting warning first, and update the crew and tools lists. (20 minutes)
- **20 minutes**. The procedure and card are thorough, accurate and nearly ready to sign. But two people cannot both hold a heavy cabinet and screw it in, and over 30 crews would follow that instruction. The fixes are short.
  - Rewrite the cabinet-hanging steps so a temporary support or third person carries the 48 lb cabinet, put the lifting warning before the first lift, and update the tools or crew list. (15 minutes)
  - Add a step to unplug the already-running internet modem before it goes into the cabinet, so nothing is powered before the grounding and outlet checks. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The two-person crew must hold the 48 lb cabinet on the wall while swinging it open, before any lifting warning. Later both must hold it until all four screws are in, leaving nobody to drive them. It needs a temporary support or a third person. *(reasoning or advice)*
2. The internet modem at LA-118 is already running, but no step unplugs it before it goes into the cabinet. That breaks the procedure's own rule that nothing is powered until grounding and the outlet are tested. Unplug it before step 7.50. *(missing)*
3. The technician must compare each software file with its checksum file, but the switch's checksum file is never copied to the laptop. The router's are only on a USB drive plugged into the router. All three should be copied to the laptop. *(missing)*

Slips that would do no harm:

1. A router already on newer software skips ahead to steps that read the USB drive, but the only instruction to insert the drive is in a skipped step. Insert it before the branch. Kits normally ship with older software, so this rarely arises. *(does not work)*

The verdict: A thorough, well-ordered procedure with correct LA-118 values and a clear staff card. Before signing, fix the unsafe cabinet lift, add a step to unplug the live internet modem, and put the checksum files where the technician can read them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns scattered notes into a correctly ordered, step-by-step procedure with real commands, values, expected results and hold points for any yard. | It turns scattered notes and a changed workbook into correctly ordered steps with real commands, expected readings, hold points and completed LA-118 data. | It gives first-time technicians a correctly ordered path with real commands, expected results and hold points, covering both broadband and cell-only yards. |
| What holds it back | Cabinet lifting steps leave nobody free to drive the screws, and the live modem and missing checksum copies are overlooked. | The cabinet-hanging step has both technicians holding 48 lb with nobody free to drive screws, and the live modem is never unplugged first. | The cabinet lift leaves nobody free to drive the screws, and the already-running modem is never unplugged before bonding is tested. |
| Why this grade | First-time crews could follow it from workshop to sign-off, and the staff card is clear. It also flags real supply and approval problems early. The few faulty steps need quick edits before signing, not a rewrite. | A new crew could follow it from bench to signed record, and the yard card is clear. A few steps need quick fixes before signing, but most professionals would leave more gaps in a job this detailed. | A new crew could nearly complete the job from this alone, and the yard card is clear and usable. The lifting, modem and checksum gaps need short fixes before signing, but most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Appendix A checked line by line against the workbook and survey (index 47, net3 10.71.47, loopback, hostnames, serials, IMEI, ICCIDs, all MACs, extensions, address, main number): all correct
- Request deadlines recalculated for a Wed 6/24 install and Tue 6/23 bench day: 6/22, 6/22 and 6/23 are correct
- Appendix B ports checked against port map rev 3, and cable drops against the survey: all match; the total of 315 ft is correct
- All 17 acceptance limits checked against the Acceptance sheet: match, including A12 at 120 s for phones; applicability by yard type is correct
- Router commands, menu paths, lights and torques checked against the vendor extracts: correct
- Config placeholders and the two CELL-ONLY edits checked against the base .cfg files: correct; HOSTNAME appears 3 times and one {{ hit is left in each comment, as stated
- Runtime at 122 W interpolated from the UPS table: about 47 min, so 'about 45' is fair
- Stage times summed: 6 hr 0 min, correct
- Order of work checked against the pilot 'next time' lines: SIMs first, UPS first, bond before power, VPN before phones, early 933 test and SIM auto reset are all in place
- Every angle-bracket name in the body is listed in Appendix A; no template guidance text left; approval block blank; no passwords or keys found
- Document rendered: 32 pages as claimed; the three figures are legible and agree with SK-231
- Yard card: one letter page, legible; phone steps, 911, outage behavior and contacts match the sources; no vault names
- Bench firmware steps walked through in order: checksum files and the USB drive are not where some steps need them
- Broadband modem handling walked through from 7.50 to 8.16: no step removes its existing power

Inspector 2:

- Recomputed the LA-118 values from index 47 (subnet 10.71.47, loopback, hostnames, extensions 20470 to 20475): all match
- Checked kit YOK3-0007 serials, IMEI, ICCIDs, AP, phone MACs and UPS serial against the kit register: all match
- Checked the port map, VLANs, PoE, UPS outlets and all three figures against workbook rev 3, SK-231 and the vendor rear-panel order: correct
- Checked the cable drops against the survey: all seven lengths match and total 315 ft
- Checked the limits, methods and yard applicability of tests A1 to A17 against the Acceptance sheet: correct, and the run order is sound
- Checked router commands, the upgrade path, the CELL-ONLY edits and the placeholder counts against the base configs and vendor extracts: correct
- Checked request lead times and dates for a 6/24 install and 6/23 bench day: correct
- Recalculated UPS runtime at 122.1 W: about 47 min, so the stated 'about 45' is fair
- Summed the site stage times: 6 hr. Rendered the Word file: 32 pages, no guidance text left, approval block blank
- Checked that every angle-bracket name is in Appendix A: all are
- Checked the yard card for letter size, one page, 911 address, extensions, phone keys, outage behaviour and contacts: correct, with no passwords or vault names
- Walked the steps in order as a new crew would: found the sequence problems listed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LA-118 addressing: index is 47, so the yard /24 is 10.71.47.0/24. Data 10.71.47.0/26, gateway .1, DHCP .11-.62. Voice 10.71.47.64/27, gateway .65, DHCP .70-.94. Management 10.71.47.96/28, gateway .97, switch .98, AP .99, UPS card .100, service laptop DHCP .105-.110. Crew 192.168.30.0/24. Router loopback 10.255.71.47/32. Names LA118-RTR01, -SW01, -AP01, -UPS01. (Yard plan and VLAN-IP sheets.)
   - The work **agrees**
2. LA-118 extensions: 20000 + 10 x 47 gives 20470 yard main, 20471 Superintendent, 20472 Yard clerk, 20473 Foremen's room, 20474 Safety, 20475 Briefing room. Yard main number 337-555-0147. 911 location 1480 Cane Haul Road, Trailer 1, Breaux Bridge, LA 70517. Kit YOK3-0007, AP MAC from the Kit register.
   - The work **agrees**
3. Router software order: ships on 7.2.6; load cr540-7.3.2.img, reload, then cr540-7.4.3.img, reload, and only then the rev 3 base config (7.4 only). Going direct gives ERR 114. SIMs go in with power off and antennas on before first power: Gulfwave in slot 1 (lower), Meridian in slot 2 (upper). Switch goes 3.1.8 to 3.2.1 directly.
   - The work **agrees**
4. Port map rev 3 governs over the pilot: AP on port 1, desk phones 2-5 (Superintendent, Yard clerk, Foremen's room, Safety), conference phone 6, MFP 7, port 8 shut, UPS card 9, router LAN1 on 10. Pilot notes show the AP on port 8 under rev 2.
   - The work **agrees**
5. Site order: confirm antenna spot with handheld meter, mount backer, cabinet and antenna; make both bonds and measure 0.5 ohm or less (A2) and check the receptacle 114-126 VAC (A1) before energizing; router up and both tunnels UP before any phone is plugged in; 933 readback right after the phones register; return the SIM selection to auto after the SIM 2 test.
   - The work **agrees**
6. Cell-only differences: add 'shutdown' under interface wan and delete the 'block-when-active cellular' line in the router config; WAN port and UPS outlet 3 stay empty; A12 and A14 do not apply, A11 is SIM 1 only, A17 is cellular only. WAN light off is normal there.
   - The work **agrees**
7. LA-118 deadlines for Wed June 24: 911 record request by Mon June 22 (2 business days); phone load and Wi-Fi controller entry by Tue June 23; bench no later than Tue June 23 to allow 4 hours or more of UPS charge, so both SIMs activated by Mon June 22 for a June 23 bench.
   - The work **agrees**
8. LA-118 limits and quantities: broadband passes at 80/16 Mbps or better (80% of 100/20); each SIM 25/5 Mbps, RSRP -105 dBm and SINR 5 dB or better; seven drops total 315 ft from one 500 ft box. UPS load is 122.1 W at most, about 47 minutes by the runtime table, so the card can safely promise at least 30 minutes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
