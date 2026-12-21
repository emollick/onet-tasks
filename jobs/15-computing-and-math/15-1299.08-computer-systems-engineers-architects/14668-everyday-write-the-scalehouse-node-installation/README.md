# Write the scalehouse node installation instruction

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14668

> **O\*NET task:** Document design specifications, installation instructions, and other system-related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an engineer's pilot log, configs and design spec into a step-by-step installation manual that field technicians can follow at six truck-scale sites. |
|:---|:---|
| Employer (invented) | Chalk Hill Materials Company, Dallas, TX (quarries, sand pits and rail yards, about 2,100 employees) |
| To hand over | Word installation instruction with six site data sheets |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **35 minutes**, so 97.9% of a person's time is saved (three judges: 35 minutes, 35 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Wood, Infrastructure Engineering  
> **Date:** Tuesday, October 13, 2026, 8:14 AM  
> **Subject:** FW: Install instructions for the scalehouse nodes
>
> This one is yours. I need the installation instruction for the scalehouse node, finished and ready to sign, by end of day Friday, October 23. One Word file (.docx). It is IE-INS-063, Rev A, dated October 23.
>
> - Use the IE-TMP-03 template and follow its rules. I will check against them.
> - Cover the bench work at Irving Blvd, the site work, acceptance and back-out.
> - All six wave 1 sites in the one document, with a filled-in data sheet for each.
> - Hiroshi's log shows what he did, in the order he found things out. I want the order it should be done in, and only what works. The capture file is what is running today.
> - The techs will follow it line by line. If a command is wrong, they will type it wrong six times.
>
> Teresa checks it and I approve it. Put our names in and leave the signatures blank.
>
> Hiroshi is out until November 9. Everything he knew is in the files.
>
> Virginia
>
> ---------- Forwarded message ----------  
> **From:** Teresa Henderson, Field Services  
> **Date:** Monday, October 12, 2026, 4:47 PM  
> **To:** Virginia Wood  
> **Subject:** Install instructions for the scalehouse nodes
>
> Virginia,
>
> Seagoville is November 3 and I have nothing to give my people. There are five techs. They pull cable, mount gear and image Windows PCs all day, and they are good at it. None of them knows Linux. Only Vincent has seen one of these go in, and I asked him what he would have needed. His answer is attached.
>
> They will have it printed, in a scalehouse, after dark, with nobody from your group there. Back-out has to be somewhere they can find it fast. One tech does the bench work and the same tech takes the unit to site.
>
> Teresa
>
> Attachments: IE-TMP-03 template, IE-DSN-118 design spec, IE-DWG-207 cabling drawing, SHN site register, pilot build log, shn-mid-01 config capture, Tolland TS-0820-04, Vincent's email

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IE-DSN-118\_Scalehouse\_Node\_Design\_Spec\_r1.2.docx](inputs/IE-DSN-118_Scalehouse_Node_Design_Spec_r1.2.docx) · Word document, 42 KB
- [IE-DWG-207\_node\_cabling.pdf](inputs/IE-DWG-207_node_cabling.pdf) · PDF, 5 KB
- [IE-TMP-03\_Installation\_Instruction\_r5.docx](inputs/IE-TMP-03_Installation_Instruction_r5.docx) · Word document, 39 KB
- [RE\_Midlothian\_node\_what\_you\_needed.eml](inputs/RE_Midlothian_node_what_you_needed.eml) · email, 2 KB
- [SHN\_pilot\_build\_log\_HYang.txt](inputs/SHN_pilot_build_log_HYang.txt) · text, 14 KB
- [SHN\_site\_register.xlsx](inputs/SHN_site_register.xlsx) · Excel workbook, 11 KB
- [Tolland\_TS-0820-04\_serial\_comms.pdf](inputs/Tolland_TS-0820-04_serial_comms.pdf) · PDF, 7 KB
- [shn-mid-01\_config\_capture.txt](inputs/shn-mid-01_config_capture.txt) · text, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IE-INS-063\_Rev\_A\_Scalehouse\_Node\_Installation.docx](output/IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx) · Word document, 367 KB

IE-INS-063\_Rev\_A\_Scalehouse\_Node\_Installation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Virginia,
>
> IE-INS-063 Rev A is finished: 46 pages on the IE-TMP-03 template. Your name and Teresa's are in, and the signatures are blank. Back-out starts on its own page, 32. That number is on the cover, at the start of Part B and on every data sheet. Each site has a one-page data sheet, in cutover order.
>
> I had no node to test on. The commands come from Hiroshi's log, the capture file and the design spec, except those listed in point 2. **I recommend that Vincent run Part A on the Seagoville unit early, with someone from IE nearby.** The bench window for it closes November 2.
>
> **Before you sign**
> 1. **Revision history:** the "By" initials are blank for you to fill in.
> 2. **Commands I added that are not in the log:**
>    - `ssh-keygen -R`, because every node uses the same service address and a laptop that has seen one node will refuse the next.
>    - A second `mount` after the restart, `umount`, `cat` to read files back, and `systemctl is-active` and `start`.
> 3. **Times:** 4 hours on the bench, 1 hour on site before the scale closes, then 2 hours with one scale or 3 with two, tests included. These are my estimates from the pilot, and so is the "Arrive by" time on each data sheet. Two-scale sites close at 5:00 PM, so they have about an hour to spare before 9:00 PM.
> 4. **Early start on site:** the node, network and printer go in before the scale closes. WeighPoint and the indicators are not touched until it has closed with 0 open tickets.
> 5. **Test order:** AT-3 (ticket screen) runs first, because the other tests use that screen.
>
> **Open items**
> - **Waco and Fort Worth:** the register shows the cabinet and UPS only as scheduled, for October 28 and 26. Both data sheets say not to travel until Facilities confirms.
> - **Technicians:** Bridgeport, Fort Worth, Chico and Waco have nobody named yet.
> - **Vault:** techs need to open the SHN folder from site. I assumed they can, so please have Teresa confirm it.
> - **Slipped dates:** a cutover more than 14 days after the bench data load stops the job, and the tech calls IE on-call.
>
> **Where sites differ from the pilot**
> - **Fort Worth:** /26 subnet, gateway .62, old baud rate 2400.
> - **Waco S1 and Chico S2:** RS-485 on Port 2. Back-out there is only a plug.
> - **Seagoville:** the only HW-720, with its own steps.
>
> If you edit the document, press Ctrl+A then F9 to refresh the page numbers.
>
> The file is `output/IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 3 | 1 |
| Without it | 19 minutes | 2 | 5 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The commands, site details and main sequence are sound. But technicians follow it literally, alone at night, and the no-weight fault steps and one Seagoville check could mislead them or undo a setting. These are short text corrections.
  - In the no-weight fault section, tell the technician to reconnect, stop the application and set up the port again after restarting the node, before listening again. (8 minutes)
  - In the "Nothing at all" fault row, give the right wires for the long-cable scales at Waco and Chico, and add a check of the indicator's port type. (5 minutes)
  - At Seagoville step B114, tell the technician to press ZERO and re-enter the menu between codes, so checking a setting cannot overwrite it. (4 minutes)
  - Correct the clock test at step C20 so it describes the line that really appears on the screen. (2 minutes)
- **19 minutes** (counts). The main installation steps, commands and six site sheets match the source files. But a few fault-finding and checking lines would mislead technicians working alone at night against a deadline. They are quick to correct.
  - In the no-weight fault table, tell the technician to reconnect, stop the application and set up the port again after restarting the node, before listening again. (8 minutes)
  - Rewrite Seagoville step B114 so the technician leaves and re-enters the indicator menu between codes, so that checking a setting cannot overwrite it. (4 minutes)
  - Correct the "Nothing at all" fault row for the two long-cable scales: check wires 1 and 2, and check that the indicator's port type is RS485. (5 minutes)
  - Correct the expected screen line in the clock test (step C20) so it matches what the node really shows. (2 minutes)
- **20 minutes**. The main procedure, commands and six site sheets match the source files. But technicians will follow it literally, alone at night, and a few check and fault-finding steps could mislead them or undo a setting. The fixes are short.
  - At Seagoville, rewrite the step that reads back the four scale settings, so the technician clears the display between codes and cannot overwrite a setting by accident. (5 minutes)
  - In the "no weight arrives" fix, say that after restarting the node the technician must reconnect, stop the application and set up the port again before listening. (6 minutes)
  - In the same fault table, give the correct wires to check on the two long-cable scales at Waco and Chico, and add a check of the scale display's port type. (5 minutes)
  - Correct the clock guidance: send the technician to the time-setting step as well as the date step, and describe the clock test line as it really appears. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. When no weight arrives, the third fix restarts the node and says to listen again. The restart also restarts the application and clears the port setup, so the technician must reconnect and repeat those steps first, or will see garbage and chase false faults. *(missing)*
2. At Seagoville, step B114 says to key 21, 22, 23 and 24 in a row to check settings. Keying a number while a value is showing can overwrite that setting. The step should say to press ZERO and re-enter the menu between codes. *(reasoning or advice)*

Slips that would do no harm:

1. The "Nothing at all" fault row says to check wires 1 and 3 on every scale. On the two long-cable scales (Waco, Chico outbound) the signal wires are 1 and 2, and the indicator's port type should be checked too. *(fact or figure)*
2. Two places that tell the technician to reset a wrong clock point to steps ending at A15, which sets only the date. The time is set in A16, which neither mentions, though the wording does say "date and time". *(fact or figure)*
3. The clock test says to expect a line that "starts with 0. seconds", which never appears. The line starts "System time" and shows a small number of seconds. The pass rule printed above it is correct. *(wording)*
4. Back-out steps D13 and D16 put six settings and four codes under one tick box each. The company template requires one action per step, and the same settings are split out properly during installation. *(layout or craft)*
5. The "By" box in the revision history is blank. The template asks for the author's initials there, and the document was meant to be ready to sign. *(missing)*

The verdict: A thorough, well-ordered instruction: the site data, wiring, main commands and back-out match the source files. The weak spots are the no-weight troubleshooting table and one Seagoville read-back step, which could mislead a technician at night; the rest are small slips.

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
| What it does best | It turns a messy pilot log into correctly ordered, line-by-line steps with expected results and accurate one-page data sheets for all six sites. | It turns a messy engineer's log into ordered, correct, one-action steps with expected results, plus accurate data sheets for all six different sites. | It turns a messy engineer's log into correctly ordered, checkable steps that a technician with no Linux knowledge can follow alone, with accurate data sheets for all six sites. |
| What holds it back | The no-weight fault routine restarts the node without telling the technician to reconnect, stop the application and set the port up again. | A few fault-finding and Seagoville read-back steps are incomplete, so a technician could lose time or mis-key a setting at night. | The Seagoville read-back step and the no-weight restart fix leave out key actions, which could confuse a technician working alone at night. |
| Why this grade | Commands, site values and order of work are right, and back-out is easy to find. The two real faults sit in a troubleshooting branch and one read-back step, and each is a one-line fix before signing. | Commands, addresses and wiring match the source files, the pilot's mistakes are designed out, and back-out is easy to find. The confirmed errors sit mostly in side paths and need only small corrections before signing. | The commands, site values, order of work and back-out match the source files, and every step says what to expect. Two steps need a small fix before signing, but most professionals would leave more errors and gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The commands, site data and order are sound and complete. But technicians working alone at night follow it literally, and two instructions could mislead them. Back-out also breaks a template rule the approver said she would check.
  - In the silent-scale fix, after the restart, tell the technician to reconnect the laptop, stop the ticket application and set up the port again before listening. (10 minutes)
  - At Seagoville step B114, have the technician return to the F-- prompt before each code, so reading a setting cannot overwrite it. (5 minutes)
  - Split back-out steps D13 and D16 into one setting per tick box, as the template requires, then correct the step numbers and references that follow. (20 minutes)
- **35 minutes** (counts). The commands, site details and order of work are sound and complete. But technicians follow it literally, alone at night, and a few instructions could mislead them or break the template rule the approver will check.
  - In the fault-finding page for a silent scale, say to reconnect, stop the ticket application and set up the port again after restarting the node, before listening again. (10 minutes)
  - Split the back-out steps that restore six and four indicator settings into one tick-box step each, then correct the step numbers and page references that change. (20 minutes)
  - At the Seagoville read-back step, tell the technician to return to the function prompt before each code, so a code is not stored as a setting. (5 minutes)
- **45 minutes**. The commands, site data and order of work are sound. But technicians follow it literally, alone at night, and two indicator and fault-finding instructions could mislead them. Back-out also breaks a template rule the approver said she will check.
  - Rewrite the silent-scale fix so that, after restarting the node, the technician reconnects, stops the ticket application and sets up the port before listening again. (12 minutes)
  - At Seagoville's read-back step, tell the technician to return to the F-- prompt before each code, so a code is not stored as a setting. (8 minutes)
  - Split the two back-out steps that restore several indicator settings into one ticked step per setting, then correct the step numbers cited elsewhere. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The fix for a silent scale line restarts the node, then says only "listen again". The restart also restarts the ticket application, which garbles the test. It should say to reconnect, stop the application and set up the port first. *(missing)*
2. Some steps put several actions behind one tick box, though the template requires one action per step. In back-out, D13 changes six indicator settings and D16 four codes. Each should be its own step, as in the installation section. *(layout or craft)*
3. At Seagoville, step B114 has the technician read four indicator codes in a row without returning to the F-- prompt between them. The indicator can take the next code as a new value. The caution in step B38 belongs here too. *(missing)*

Slips that would do no harm:

1. Two instructions for correcting a wrong clock point to steps up to A15, which sets only the date. The time is set in A16, so that step should be cited too. The wording does still say "date and time". *(wording)*

The verdict: A thorough, well-ordered instruction: the commands, site addresses, wiring and dates match the source files. Before signing, fix the gap in the scale-line troubleshooting, the missing caution at Seagoville, and the back-out steps that bundle several settings.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Turns a messy pilot log into correctly ordered steps with exact commands, expected results, and accurate one-page data sheets for all six sites. | It turns a messy pilot log into correctly ordered steps, with exact commands, expected results and accurate one-page data sheets for all six sites. | It turns a messy pilot log into correctly ordered, exact commands with expected results, plus accurate one-page data sheets for all six sites. |
| What holds it back | A few back-out and read-back steps bundle several actions, and the silent-scale fix leaves out stopping the application again after a restart. | The silent-scale fix restarts the node without telling the technician to reconnect and stop the application, and some back-out steps bundle several settings. | The silent-scale fix omits stopping the application again after a restart, and several back-out steps bundle multiple settings under one tick box. |
| Why this grade | Technicians without Linux knowledge could follow it alone at night. Commands and site values match the sources, pilot mistakes are removed, and back-out is easy to find. The confirmed faults are few and quickly corrected. | Technicians without Linux knowledge could follow it from bench to back-out. Commands and site values match the sources, and pilot traps are fixed in advance. The confirmed faults sit in troubleshooting and a few bundled steps, and are quickly corrected. | Technicians without Linux knowledge could follow this at night. Commands and site values match the sources, and back-out is easy to find. The confirmed faults need short edits and sit mostly in troubleshooting and back-out. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The root-certificate command prints broken in the middle of a folder name: '/usr/local/share/ca-' on one line and 'certificates/' on the next. Section 2 tells the tech to 'type one space where the line breaks'. Following that gives '/usr/local/share/ca- certificates/', which is a wrong command. The path must be typed with no space. The command should be kept on one line or carry its own note, as A78 does.
  - Dropped: The file holds one unbroken command. In its specified font, Consolas, it needs about 407 of 443 points, so it fits. Only a substitute font breaks it.
- Section 2 tells techs that when a command runs onto a second printed line they must 'type one space where the line breaks'. In the page as rendered, the A65 command breaks inside a path, after the hyphen in 'ca-certificates'. Following the rule gives '/usr/local/share/ca- certificates/', which is a wrong command. The path should be kept whole (non-breaking hyphen, smaller type or a forced break at the space), or A65 needs its own note like the one at A78.
  - Dropped: Same as report 1. At Consolas 9.5 pt the 78 characters fit on one line with room to spare; the break comes from font substitution.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all six data sheets with the site register and IE-DSN-118 (addresses, /26 and .62 at Fort Worth, VLAN ports, serials, MACs, change numbers, dates, phones, indicators, cable runs, RS-232/RS-485 choice, 14-day windows): no errors found
- Extracted all 89 command lines from the .docx and compared them with the build log, capture file and spec: text and quote marks are correct, dead ends (usermod, 4.2.0, the shn-test host name) are left out, and the order is sound
- Rendered the .docx (46 pages) and checked how commands break across printed lines: A65 breaks inside a path in the supplied page view. With real Consolas 9.5 pt it should fit on one line
- Checked pinouts, terminals, J4, HW-820 menu and HW-720 codes against IE-DWG-207 and TS-0820-04: the wiring and setting values are right. The B114 read-back key sequence is incomplete
- Followed the Section 9 fault-finding loops step by step: the COM-mode fix sends the tech back to listening with the application running again
- Checked AT-1 to AT-8 pass criteria, the 9:00 PM rule, ticket-number rule, UTC table and back-out sequence against the spec: correct
- Checked the document against the 11 IE-TMP-03 rules: tick boxes, hold points, one-page data sheets and no printed passwords are all met. Rule 1 (one action per step) is broken in several places
- Checked page references (back-out 32, Section 9 35, data sheets 40 to 45) against the rendered pages: correct
- Looked at the three figures and all pages at overview size: readable, nothing overlapping, and they match the text

Inspector 2:

- Compared all six data sheets with the site register (addresses, /26 and .62 gateway at Fort Worth, MACs, serials, switch ports, scale data, dates, phones, change numbers): all match
- Recalculated bench windows, 14-day WeighPoint keep dates, arrival times, UTC offsets and the Nov 1 clock change: all correct
- Compared every typed command with the build log, capture file and design spec; checked for curly quotes and altered dashes: the command text in the file is correct
- Checked the order of work (clock first, CA before enrollment, host name set in the installer, full sync on the bench, site address last, firewall): correct, and Hiroshi's detours are gone
- Checked wiring, COM port modes, HW-820 menu and HW-720 F-codes against DWG-207 and TS-0820-04, including Figures 1 to 3: correct
- Compared AT-1 to AT-8, the 9:00 PM rule, ticket numbering and back-out with IE-DSN-118: they agree
- Rendered the document: 46 pages, back-out starts on page 32, data sheets are one page each on pages 40 to 45, cover page numbers are right
- Checked that every &lt;PLACEHOLDER> in the steps appears on the data sheets: yes
- Checked how long commands wrap on the page against the 'type one space where the line breaks' rule: fails at A65 in the page images
- Followed the Section 9 fault-finding loops step by step: the COM port mode loop leaves the application running
- Checked against the IE-TMP-03 rules: hold points, tick boxes, expected results and styles are there; the one-action-per-step rule is broken in several places

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LAN1 address and gateway per site (register subnet plus host part .10 from IE-DSN-118 5.2): SGV 10.21.40.10/24 gw 10.21.40.1; DSY 10.33.40.10/24 gw 10.33.40.1; BRG 10.14.40.10/24 gw 10.14.40.1; FWR 172.20.31.10/26 gw 172.20.31.62 (VLAN 140); CHC 10.15.40.10/24 gw 10.15.40.1; WCO 10.24.40.10/24 gw 10.24.40.1. Printer is .20 in each subnet. Host names shn-&lt;code>-01 in lower case.
   - The work **agrees**
2. Serial type by cable run (50 ft rule, spec section 6): only CHC-S2 (110 ft, COM2) and WCO-S1 (180 ft, COM1) are RS-485 on HW-820 Port 2, TYPE RS485, J4 fitted, A(-) to pin 1, B(+) to pin 2, Port 1 and old cable left alone. The other six wave 1 scales are RS-232. CHC is mixed: COM1 RS-232, COM2 RS-485.
   - The work **agrees**
3. Indicator settings everywhere: 9600, 8 data, no parity, 1 stop, continuous, CR LF. On the HW-720 at SGV that is F21=5, F22=0, F23=1, F24=1 and the toml has indicator = "HW720"; all others HW820.
   - The work **agrees**
4. Order on the bench: setup screen first (UTC clock, COM port modes, AC power loss = Power On); real host name at the installer Profile screen; time, root CA, application and toml before enrollment; enrollment then full sync on the bench network; site netplan (mode 600, 50-cloud-init.yaml removed, cloud-init networking disabled) as the last network change because the bench is unreachable afterwards.
   - The work **agrees**
5. Application version is scaleticket 4.2.1-1, held. The dialout usermod, 4.2.0-1, the host name correction, the 2/3 conductor swap and the revoked certificate are pilot detours and do not belong in the steps.
   - The work **agrees**
6. Earliest bench dates from the 14-day rule: SGV 10/20, DSY 10/22, BRG 10/27, FWR 10/29, CHC 11/03, WCO 11/05/2026. Token requested by noon the working day before, valid 72 hours, single use.
   - The work **agrees**
7. Starting ticket is the next whole thousand above the last WeighPoint ticket, entered with sudo scaleticketctl set-next-ticket; printed prefixes are site numbers BRG 14, CHC 15, SGV 21, WCO 24, FWR 31, DSY 33. The last WeighPoint number is read on the night, so the record leaves a blank.
   - The work **agrees**
8. Back out if AT-1 to AT-8 have not all passed by 9:00 PM. Port 1 goes back to the recorded setting, expected 1200-7-E-1 demand, except FWR at 2400-7-E-1 demand (on the SGV HW-720: F21=2, F22=1, F23=0). CHC-S2 and WCO-S1 need only the old plug returned to the WeighPoint PC. After the first live ticket, IE on-call must agree.
   - The work **agrees**

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/14668-write-the-scalehouse-node-installation/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/14668-write-the-unattended-truck-scale-lane/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
