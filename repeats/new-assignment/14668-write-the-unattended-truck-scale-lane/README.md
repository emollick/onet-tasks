# Write the unattended truck scale lane installation guide

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 14668 of [Computer Systems Engineers/Architects](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/README.md)

> **O\*NET task:** Document design specifications, installation instructions, and other system-related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/14668-everyday-write-the-scalehouse-node-installation/README.md).

| What was asked | Write Revision C of a field installation guide for a new unattended truck scale kiosk, using the engineer's bench notes, settings, wiring tables and test record. |
|:---|:---|
| Employer (invented) | Tombigbee Scale & Systems, Inc., Tupelo, MS |
| To hand over | Installation guide, Word document and PDF |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **10 minutes**, so 99% of a person's time is saved (three judges: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nathan Crabtree <nathan@tombigbeescale.com>  
> **To:** Ann Tesfaye <ann@tombigbeescale.com>  
> **Date:** Monday, November 16, 2026, 8:52 AM  
> **Subject:** FW: new lane box, need a guide
>
> Morning Ann,
>
> Jerry's got a point, see below. Can you write up Rev C of IG-014 for the new 6.2 lane? Sanjay built one on the bench and kept good notes, and Ryan ran the bench test on it. It's all attached, plus the old Rev B.
>
> Rev B is for the old version 5 box, so the equipment and settings in it are dead. Keep the number and the general layout though, and carry the safety and sealing section over, that part hasn't changed. Write it for any site, not just Chiwapa Creek.
>
> I need the Word file, plus a PDF for the guys' tablets. Friday the 20th would be great. Ryan's going to build the next kiosk from it Monday without help, so we'll find out quick. Put yourself down as the author and leave the approval to me.
>
> Sanjay's in Arkansas with no signal most days, so go by his notes. Where they wander, what he ended up with is what we're using.
>
> Thanks,  
> Nathan
>
> ---------- Forwarded message ----------  
> **From:** Jerry Yoshida  
> **To:** Nathan Crabtree  
> **Cc:** Ryan Cooper  
> **Date:** Friday, November 13, 2026, 4:37 PM  
> **Subject:** new lane box, need a guide
>
> Nathan,
>
> Me and Ryan have Chiwapa Creek Sand & Gravel on December 1 and the only book we've got is for the old box. Last time we put in something new I was on the phone with Sanjay half the day.
>
> Can somebody write it up before then? I know scales, I don't know SQL, so give me what to type and what I ought to see after. Keep the shop part and the on-site part separate, since it won't always be the same guy. And I want a checkout sheet I can fill in and get the customer to sign, and something to look at when it doesn't work.
>
> Jerry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FT-022\_bench\_test\_K6-001.pdf](inputs/FT-022_bench_test_K6-001.pdf) · PDF, 6 KB
- [IG-014\_Rev\_B\_Unattended\_Lane\_Install.docx](inputs/IG-014_Rev_B_Unattended_Lane_Install.docx) · Word document, 41 KB
- [Install-TicketLane.ps1](inputs/Install-TicketLane.ps1) · PS1 file, 8 KB
- [SK-6201\_block\_diagram.png](inputs/SK-6201_block_diagram.png) · picture, 147 KB
- [ULP-6\_parts\_network\_terminations.xlsx](inputs/ULP-6_parts_network_terminations.xlsx) · Excel workbook, 10 KB
- [lane.config.json](inputs/lane.config.json) · JSON data, 2 KB
- [lane62\_bench\_notes\_SF.txt](inputs/lane62_bench_notes_SF.txt) · text, 11 KB
- [tldiag\_bench.png](inputs/tldiag_bench.png) · picture, 58 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IG-014\_Rev\_C\_Unattended\_Lane\_Install.docx](output/IG-014_Rev_C_Unattended_Lane_Install.docx) · Word document, 238 KB
- [IG-014\_Rev\_C\_Unattended\_Lane\_Install.pdf](output/IG-014_Rev_C_Unattended_Lane_Install.pdf) · PDF, 765 KB

IG-014\_Rev\_C\_Unattended\_Lane\_Install.pdf (the first 1 of 22 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="IG-014_Rev_C_Unattended_Lane_Install.pdf, page 1" width="300"></a>

IG-014\_Rev\_C\_Unattended\_Lane\_Install.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="IG-014_Rev_C_Unattended_Lane_Install.docx, page 1" width="300"></a>

Covering note. The graders did not see it.

> Nathan,
>
> Rev C of IG-014 is done as a Word file and a tablet PDF, 22 pages. I'm down as author, it's dated November 16, and approval is blank for you.
>
> - **Layout:** The shop build is Section 5 and the on-site install is Section 6, each with what to type and what you ought to see after.
> - **Checkout sheet:** Section 8 is one page with customer sign-off. The tables fill in on the tablet. Signatures are by pen or stylus.
> - **When it doesn't work:** Section 9 is troubleshooting.
> - **Safety and sealing:** Carried over word for word. It names only the Mississippi office, so an out-of-state job needs your call.
>
> I wrote it from Sanjay's notes, the install script and Ryan's bench test, not at a kiosk. The backup and lockdown scripts weren't in what I was sent, so those steps rest on Sanjay's notes. Some Windows click paths and commands are mine, as are the laptop addresses for the printer and cameras. Have Ryan mark anything that doesn't match.
>
> **Before Ryan starts Monday**
> - The parts list doesn't show the TB1 terminal strip, patch cables, field cable or fiber cable. Check that the shop has them.
> - Sanjay's notes don't name the vault entry for the shop backup share login. Ryan will need it.
> - Dennis needs to make the license file for this lane.
>
> **Before December 1, ask Chiwapa Creek**
> - Is their indicator a 920i with Port 3 free?
> - Is any of their network 10.20.30.x? If so, we have to renumber our side first.
> - How long is the yard run (over 300 ft needs fiber), and is there a gate?
> - Is there a 120 V outlet by the indicator? The NPort needs one, and Sanjay's customer list leaves it out.
>
> **Please look at these before you approve**
> - **Gate:** It has only been tested with a meter, never on a real gate. The guide has the tech pulse it once with everyone clear.
> - **Lockdown:** Sanjay says to do it last, on site. But the bench test needs the kiosk screen, so I have the shop turn it on for the test and take it off before shipping.
> - **Bench jumper:** On gate jobs the shop jumpers TB1-6 to TB1-7 to stand in for the closed gate. It has to come out before the kiosk ships, and there's a step for that.
> - **Mounting:** The notes give no heights for the light or photo eyes, so the guide only says what they have to do. Jerry may want to add numbers.
>
> Files are in output/:
> - IG-014_Rev_C_Unattended_Lane_Install.docx
> - IG-014_Rev_C_Unattended_Lane_Install.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The guide is complete, clear and matches the bench notes. But its safety light test usually runs with weight on, when the light is already red, so a missing safety setting would pass unnoticed.
  - In the shop steps and the customer checkout sheet, make the automatic red light test start with an empty scale and a green light, then reissue the PDF. (10 minutes)
- **10 minutes** (counts). The guide is complete, matches the bench notes and can be followed. But its test of the automatic red light can pass with the safety setting missing, because a loaded scale already shows red. Two short wording changes fix it.
  - In the shop and customer checkout tests of the automatic red light, say to empty the scale and see green first, then watch it turn red; reissue the PDF. (10 minutes)
- **10 minutes**. The guide is complete, matches the bench notes and is easy to follow. But its test of a safety light can pass when the safety setting is missing, because the light is already red with weight on.
  - In the shop and customer tests of the automatic red light, say to empty the scale, see green, then watch it turn red; reissue the Word and PDF files. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The test of the automatic red light, in the shop and at customer checkout, never says to empty the scale and see green first. With weight on, the light is already red, so a missing safety setting would pass. It should change from green to red. *(reasoning or advice)*

The verdict: A clear, complete guide whose addresses, settings, wiring and commands match the bench records, with shop and site work properly separated. Its one real fault is the fail-safe light test, which can pass even when the safety setting was never made.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Turns rambling bench notes into ordered steps that give exactly what to type and what should appear, with shop and site work kept apart. | Turns rambling bench notes into ordered steps with exact typing and a visible check after each, cleanly split between shop and site. | It turns rambling bench notes into exact, ordered steps, each with what to type and what to see, with shop and site work separated. |
| What holds it back | The automatic red light test never says to start from an empty scale and a green light, so a missed safety setting could pass. | The fail-safe light test never says to start from green with an empty scale, so a missing safety setting could pass unnoticed. | The automatic red-light test never says to start from an empty scale and green light, so a missing safety setting could pass. |
| Why this grade | A technician could build and install from this alone. Settings match the final bench notes, and the checkout sheet and troubleshooting are thorough. The red light test needs one added line, but the setting itself is clearly instructed. | A technician could build and install from this without phoning for help. Settings match the source files, and checkout and troubleshooting are practical. The fail-safe test needs one added line, but the setting itself is clearly taught and read back. | A technician could build and install the lane from this alone. Settings match the source files, and the checkout and troubleshooting pages are usable. One safety test needs a line added, but the setting itself is clearly instructed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Addresses, switch ports, factory addresses, NPort, 920i Port 3, ADAM, printer and camera settings checked against the notes, workbook, config and diagram: all match
- TB1, 24 VDC, fuse and scale cable tables checked line by line against the Terminations tab: all match
- Install commands, messages, run time and exit codes 10 to 40 checked against Install-TicketLane.ps1: match
- Section 3 wording compared with Rev B: carried over; sealing section 3.2 is identical
- Parts list quantities and part numbers checked against the Parts tab: match
- Order of work checked (rename before SQL, cameras one at a time, lockdown last on site, backup share needs Modify): right, and the shop lockdown is undone before shipping
- Light state followed through shop steps 24 to 42 and checkout tests 1 to 7: the fail-safe test can be run with the light already red
- Checkout sheet checked against FT-022 and Jerry's request: results, OK boxes and customer signature are all there
- Word and PDF compared: same 22 pages and same text; all PDF pages viewed with no clipped or unreadable parts

Inspector 2:

- Section 3 text compared with Rev B: carried over unchanged
- Addresses, switch ports, factory addresses, fuses, TB1 and serial cable wiring checked against the workbook and SK-6201: all match
- NPort, 920i Port 3, ADAM, printer, reader and camera settings checked against the final state in the bench notes: all match
- Install command, first and last messages, exit codes, paths and LANE address checked against Install-TicketLane.ps1: all match
- Light thresholds, gate pulse, good-read count, backup time and retention checked against lane.config.json and the notes: all match
- Parts list and quantities checked against the Parts sheet: match
- Shop and on-site sequences walked step by step: order works, except that the fail-safe proof can start with the light already red
- Checkout sheet compared with FT-022 and the request: shop and site parts are separate, and sign-off, troubleshooting and data sheet are present
- Word file re-rendered and its text compared with the PDF: 22 pages each, same content; contents page numbers are right
- All 22 pages viewed: nothing cut off or overlapping, and the figures are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lane addresses, all 255.255.255.0 with no gateway: lane PC 10.20.30.10 (switch port 1, set by script), NPort .21 (port 2), ADAM-6060 .22 (port 3), printer .23 (port 4), plate camera .31 (port 5), overhead camera .32 (port 6), service laptop .200 (port 8). Follows from the Network tab, notes and lane.config.json, which agree.
   - The work **agrees**
2. Scale link: 920i Port 3 at 9600, 8NONE, CR/LF, EOLDLY 0, ECHO OFF, STREAM LFT; NPort at 9600 8N1, no flow control, TCP Server on 4001, max connection 2, delimiters 0D and 0A enabled, do nothing. These are the final values in the notes of 11/5; 115200, max connection 1 and no delimiters are the factory settings that failed. TxD to DB9 pin 2, RxD to pin 3, GND to pin 5.
   - The work **agrees**
3. Windows order: BIOS Restore on AC Power Loss = Power On, adapters renamed LANE and OFFICE, computer renamed LANE-&lt;site code>-&lt;lane> and rebooted, all before .\Install-TicketLane.ps1 -SiteCode XXX -LaneNumber n. The script stops with code 12, 13 or 14 otherwise, and SQL Server keeps the name it was installed under.
   - The work **agrees**
4. Split of work: PC build, install script, device addresses, printer, reader, cameras and test are shop work; mounting, field wiring, indicator settings under the seal procedure, camera aim, OFFICE address, backup share and checkout are on site. Set-LaneKiosk.ps1 runs last on site after everything tests out, followed by a reboot and the unattended power-return test (notes 11/10, 11/11, 11/13).
   - The work **agrees**
5. Per-site config edits by hand are only siteName, scale.capacityLb, scale.divisionLb, gate.enabled and ticket.headerLines. siteCode and laneNumber come from the install script and backup.copyTo from Set-LaneBackup.ps1. Restart TicketLaneSvc after an edit.
   - The work **agrees**
6. ADAM-6060 fail-safe: host idle timeout 30 sec, RL0 on, RL1 off, RL2 off. I/O map: RL0 red, RL1 green, RL2 gate pulse 0.75 sec; DI0 entry eye, DI1 exit eye, DI2 gate closed, DI3 door; eye input 1 = clear, 0 = blocked. Field strip TB1-1 to 15 as in the Terminations tab; TB1-4 to 7 empty and gate.enabled false with no gate.
   - The work **agrees**
7. Checkout limits from FT-022 and the config: kiosk up within 3 min, red above 1,000 lb, green 3 sec after under 500 lb with both eyes clear, SCALE OFFLINE within 10 sec and back within 15 sec, fail-safe red within 35 sec, 10 min on UPS, camera clocks within 2 sec, ticket weight same as indicator.
   - The work **differs, and the work is right**: Site checkout uses 1 minute on UPS; the 10-minute test is FT-022 test 18, done in the shop. Other limits match.
8. Backup runs 1:30 AM, keeps 14 in C:\TicketLane\Backup and copies to the customer's share. The share login needs Modify on both the share and the folder; Read alone is what failed bench test 15 on 11/12 and passed on retest 11/13. Passwords are not printed in the guide, only the vault entry names.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
