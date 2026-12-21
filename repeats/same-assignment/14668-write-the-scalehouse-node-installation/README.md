# Write the scalehouse node installation instruction

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 14668 of [Computer Systems Engineers/Architects](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/README.md)

> **O\*NET task:** Document design specifications, installation instructions, and other system-related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/14668-everyday-write-the-scalehouse-node-installation/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Turn an engineer's pilot log, configs and design spec into a step-by-step installation manual that field technicians can follow at six truck-scale sites. |
|:---|:---|
| Employer (invented) | Chalk Hill Materials Company, Dallas, TX (quarries, sand pits and rail yards, about 2,100 employees) |
| To hand over | Word installation instruction with six site data sheets |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **48 minutes**, so 97.1% of a person's time is saved (three judges: 45 minutes, 48 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [IE-INS-063\_Scalehouse\_Node\_Installation\_RevA.docx](output/IE-INS-063_Scalehouse_Node_Installation_RevA.docx) · Word document, 394 KB

IE-INS-063\_Scalehouse\_Node\_Installation\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IE-INS-063_Scalehouse_Node_Installation_RevA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IE-INS-063_Scalehouse_Node_Installation_RevA.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Virginia,
>
> IE-INS-063 Rev A is finished and ready for Teresa's check and your signature. It is one Word file of 50 pages, dated 10/23/2026. Your names are in and the signatures are blank. Back-out is Section 8, page 36, with BACK-OUT across the top of every page. Each of the six sites has a one-page data sheet.
>
> I checked the commands against Hiroshi's log, the capture and the design spec. I had no node or indicator to run them on.
>
> **Before Seagoville, November 3**
> 1. **Do one dry run at the bench, including the shop HW-720 and HW-820.** The Tolland sheet does not say how to read a 720 code without changing it. I have the tech press ZERO and go back in for each code. Seagoville is the only 720 site, and it goes first.
> 2. **Ask Vincent about the ticket screen.** Nothing in the files shows which buttons issue or void a test ticket. The steps say what to do, not what to click.
>
> **Where I went beyond the log**
> - **Known hosts:** Every node answers the laptop at the same address, so Windows can refuse the second node a laptop meets. I added `ssh-keygen -R 192.168.250.1` before each first connection.
> - **Remounting the stick:** The tools stick has to be mounted again after a restart. The log leaves that out.
> - **UTC:** Dallas is 5 hours behind through October 31 and 6 hours behind from November 1. Both are in the clock step.
> - **Site order:** The node, network and printer go in before the scale closes. If the hub or printer is not working by then, WeighPoint has not been touched.
>
> A few simple check commands are also mine, such as listing a folder or showing a file.
>
> **My assumptions, please confirm**
> - The times are planning figures from the pilot: bench 3 hours, acceptance 1 hour 15 minutes, back-out 45 minutes. Arrival is 90 minutes before closing, plus 20 minutes where there is an MSHA briefing.
> - A tech stuck on one fault for 15 minutes calls IE on-call. The 9:00 PM back-out is from the design spec.
> - The scale operator stays until the tests are signed. Teresa needs to arrange that.
> - I added a cable cutter, wire stripper and ferrule crimper to the tool list.
>
> **Still open**
> - Bridgeport, Fort Worth, Chico and Waco have no tech named. There is a blank on each sheet.
> - The Fort Worth cabinet (due 10/26) and the Waco cabinet (due 10/28) were not in at the last register update. Both sheets say to confirm before travel.
> - The register has no access note for Dallas Singleton. The sheet says to call first.
> - The "By" initials in the revision history are blank for you to fill in.
>
> If you edit the file, press Ctrl+A then F9 before printing to update the page numbers. Step numbers are typed text and will not update.
>
> The file is `output/IE-INS-063_Scalehouse_Node_Installation_RevA.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The commands, site values, tests and back-out match the source files. But technicians following it line by line would get stuck at the firewall step and could not identify the scale wires alone, at every site.
  - Rewrite the wire-identification steps in all three wiring jobs so one person can do them, for example by recording wire colors before the cable is run. (30 minutes)
  - Correct the firewall step: no question appears at the node's own keyboard, so remove the 'y' answer, show the real message, and fix the step numbers that follow. (10 minutes)
  - Add a step in each wiring job to put the cable label back on after the indicator end is cut to length. (5 minutes)
- **48 minutes** (counts). Site values, commands, tests and back-out match the source files. But a lone technician cannot do the wire check on a cable already run, and one firewall step fails on screen, stopping people told to follow every line.
  - Rewrite how the scale cable's wires are identified in all three wiring jobs: do it before the cable is run, record the colors, then fix step numbers and references. (35 minutes)
  - Correct the firewall step: no question appears at the node's own keyboard, so remove the 'y' step and show the message that really appears. (8 minutes)
  - Add a step in each wiring job to put the cable label back on after the indicator end is cut to length. (5 minutes)
- **85 minutes**. The site values, commands, back-out and data sheets I checked match the source files. But technicians follow it line by line, and they would get stuck at the firewall step and when identifying cable wires alone on site.
  - Rewrite how the scale cable wires are identified in all three wiring jobs, so one person can do it before the cable is run, and correct the step numbers quoted elsewhere. (45 minutes)
  - Correct the firewall step: no question appears at the node's own keyboard, so remove the 'y' answer and show the message that really appears. (10 minutes)
  - Add a step in each wiring job to put the cable label back on after the indicator end is cut to length. (10 minutes)
  - Split the steps that pack in several actions, such as A29, A40, A132 and C35, and put C35's typed command on its own line, because the requester will check this template rule. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The wire-identification steps need one meter touching both ends of a scale cable already run 25 to 180 ft between cabinet and indicator. One technician cannot do that. Wires should be identified before the cable is run, or with a jumper at the plug. *(does not work)*
2. When the firewall is turned on, the technician is told to expect a question and answer 'y'. At the node's own keyboard no question appears, so the 'y' gives an error, and the document says to stop when the screen differs. *(fact or figure)*
3. Both ends of each scale cable are labeled first, then the indicator end is cut to length, which removes that label. No step replaces it, although the cabling drawing requires labels at both ends. *(reasoning or advice)*
4. Several steps pack in multiple actions, such as A40, A132 and C35; C35 also buries a typed command in a sentence, and A29 hides an action in the expected result. The template requires one action per step and commands on their own line. *(layout or craft)*

Slips that would do no harm:

1. The HW-820 indicator steps say 'Set BAUD to 9600' and similar without saying which keys choose and change a value. They should say that arrow keys move and ENTER selects, as the steps just before them do. *(missing)*
2. The revision history leaves the 'By' cell blank for Rev A. The template asks for initials there, and only the signatures were meant to be left open. *(missing)*

The verdict: The site values, commands, work order and back-out are accurate and easy to find for all six sites. It is not ready to sign: one technician cannot do the cable wire check as written, and the firewall step describes a screen that will not appear.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It turns a messy pilot log into correctly ordered steps, each with its expected result, plus accurate one-page data sheets for all six sites. | Turns a messy pilot log into correctly ordered, exact commands with expected screens, plus six accurate data sheets and a back-out section that is easy to find. | Puts the messy pilot log into the right working order, with correct commands, expected screens and accurate one-page data sheets for all six sites. |
| What holds it back | One technician cannot do the wire-identification steps as written, because the cable is already run and its two ends are far apart. | Wire identification asks one technician to meter both ends of a cable already run up to 180 feet, which cannot be done as written. | One technician cannot meter both ends of a cable already run 25 to 180 feet, so the wire-identification steps fail as written. |
| Why this grade | Commands, site values and the back-out section are right and easy to find, and the pilot's traps are avoided. The wire test, firewall prompt and lost label need short fixes, but most professionals would leave more wrong. | Commands, addresses and site differences are right, and non-Linux technicians could follow it alone. The cable metering, firewall prompt and lost label need small fixes before signing, but most professionals would leave more and bigger gaps. | Technicians new to Linux could follow this, and site values, commands and back-out are right. The cable-metering steps, a firewall prompt that never appears and lost cable labels need fixing, but these are short corrections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Data sheets: every address, gateway, switch port, serial number, MAC, change number, indicator, capacity and cable type for all six sites checked against the register and IE-DSN-118. All match, including Fort Worth /26, gateway .62 and 2400 baud.
- Dates: bench-not-before (cutover minus 14 days), WeighPoint keep-until (plus 14 days), weekdays, arrive-by times and the UTC change on 11/01/2026 recalculated. All correct.
- Commands: all command-style lines compared with the pilot log and config capture. Text, order and version 4.2.1-1 are right, the detours are removed, and there are no smart quotes or dashes in them.
- Templates: the markers for the 1-scale and 2-scale toml and the netplan file compared with table 3 and table 4 on each sheet. Complete and in file order.
- Wiring figures and steps checked against IE-DWG-207 and TS-0820-04. Pins, terminals, J4, HW-720 codes and DB9 face numbering are correct.
- Acceptance tests AT-1 to AT-8, the test ticket count, next-ticket examples, the 9:00 PM rule and back-out routing checked against IE-DSN-118. Correct.
- Rendered to 50 letter pages. Page references match, each data sheet fits one page, back-out starts on page 36, and wrapped commands break only at spaces.
- Walked the site steps in order as one technician. Conductor identification and cable labeling do not work in the order given.
- Checked against the IE-TMP-03 rules. Mostly followed, with some multi-action steps and a blank 'By' entry.

Inspector 2:

- Compared every field on all six site data sheets (addresses, CIDR, gateway, switch ports, serial numbers, MACs, change numbers, dates, phones, indicator model, capacity, cable type, old baud) with the site register and IE-DSN-118: all correct, including the FWR /26 with gateway .62, 200,000 lb and 2400 baud, the CHC-S2 and WCO RS-485 runs, and the SGV HW-720
- Recalculated bench-not-before (cutover minus 14 days), keep-until (plus 14 days), arrive-by times and weekdays: all correct
- Compared all typed commands with the pilot log and config capture: they match. Version is 4.2.1-1, the stick is remounted after the reboot, detours are removed, and hub work comes before the site address
- Checked the marker order in tables 3 and 4 against the 1-scale, 2-scale and netplan templates: correct
- Checked the HW-820 menu steps, HW-720 function codes, pinouts, J4 and DB9 face against Tolland TS-0820-04 and IE-DWG-207: correct
- Checked acceptance tests AT-1 to AT-8, test ticket counts, the ticket number rule and the back-out branches against IE-DSN-118: correct
- Rendered the document (50 pages): printed page references match, each data sheet fits one page, Back-out starts on its own page, nothing is clipped
- Walked through the cable steps physically with one technician: the conductor identification steps cannot be done once the cable is run
- Read the ufw 0.36.2 source for the 'ufw enable' prompt: it only asks when run under ssh
- Checked against the IE-TMP-03 rules: several multi-action steps, and the revision initials are blank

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

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
