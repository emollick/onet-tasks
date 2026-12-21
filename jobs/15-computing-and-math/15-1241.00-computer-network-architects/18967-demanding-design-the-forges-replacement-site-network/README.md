# Design the forge's replacement site network

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18967

> **O\*NET task:** Develop conceptual, logical, or physical network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the physical and logical network for a 14-building forging plant and explain its remaining weak points to plant leadership. |
|:---|:---|
| Employer (invented) | Kingsbury Run Forge Company, Cleveland, OH |
| To hand over | Excel design workbook, two-sheet 11x17 PDF drawing set and a Word memo of up to three pages |
| Time a person needs from scratch | **52 hours** (three estimates: 48, 52, 56) |
| Left for a person after the AI | **60 minutes**, so 98.1% of a person's time is saved (three judges: 35 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ryan Jensen <rjensen@kingsburyrunforge.com>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** Works network design, for the July 23 review
>
> Morning,
>
> OK, I think I've got everything out of everybody, so the Cleveland Works network is yours to design. It's all in the folder: my steering notes with the ground rules, Austin's fiber records and building survey, the site plan, notes from Dmitri, Jerry and Dana, and the address and equipment stuff from Brittany.
>
> What I need is the end design for the site network, physical and logical. The cores, every uplink from every building, what fiber it rides on, what we pull in August, the addressing and how the routing hangs together. I always pictured Core B in B21 since that room's so nice, but it's your design, put it where it belongs.
>
> Three things, please:
>
> 1. **Design workbook (.xlsx).** Every link with the cables and strands it uses end to end, so Austin could patch from it. The August pulls with their routes. Then the groups, VLANs, subnets and point-to-point addresses, and the routing plan. If a link had to pass some check to be good, let me see the numbers.
> 2. **Drawings (.pdf, 11x17).** One sheet showing the links and new pulls on the site, one showing the logical network. Dmitri and Brittany will both be working off these, so they need to read when printed.
> 3. **Memo (.docx), three pages tops, to Agnieszka and the steering group.** What we're building, where Core B goes and why, what can still take a building down when we're finished, and what you need from them and by when. She's smart but she's not a network person.
>
> Leave out the wiring inside the buildings, Charlotte's firewall, switch configs and pricing. The gear's already ordered off Brittany's list so that's what we've got to work with.
>
> I'm out on the boat through the weekend with no signal, so if something's unclear make the call and write down what you assumed. I'd like it by end of day Tuesday the 21st so I can read it before the meeting.
>
> Thanks, appreciate you.
>
> Ryan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NS-14\_platforms\_and\_optics.pdf](inputs/NS-14_platforms_and_optics.pdf) · PDF, 4 KB
- [U-101\_site\_utilities\_fiber.pdf](inputs/U-101_site_utilities_fiber.pdf) · PDF, 7 KB
- [begay\_controls\_notes.eml](inputs/begay_controls_notes.eml) · email, 2 KB
- [building\_survey\_2026-06.xlsx](inputs/building_survey_2026-06.xlsx) · Excel workbook, 10 KB
- [clev-wan-01\_routes.txt](inputs/clev-wan-01_routes.txt) · text, 2 KB
- [cruz\_recorder\_list.eml](inputs/cruz_recorder_list.eml) · email, 1 KB
- [fiber\_plant\_records.xlsx](inputs/fiber_plant_records.xlsx) · Excel workbook, 27 KB
- [franklin\_fiber\_work\_and\_ducts.eml](inputs/franklin_fiber_work_and_ducts.eml) · email, 2 KB
- [furnace\_recorders.csv](inputs/furnace_recorders.csv) · CSV table, 4 KB
- [ipam\_export\_2026-07-06.csv](inputs/ipam_export_2026-07-06.csv) · CSV table, 1 KB
- [steering\_notes\_2026-06-18.docx](inputs/steering_notes_2026-06-18.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cleveland\_Works\_Network\_Design.xlsx](output/Cleveland_Works_Network_Design.xlsx) · Excel workbook, 83 KB
- [Cleveland\_Works\_Network\_Drawings.pdf](output/Cleveland_Works_Network_Drawings.pdf) · PDF, 23 KB
- [Cleveland\_Works\_Network\_Memo.docx](output/Cleveland_Works_Network_Memo.docx) · Word document, 132 KB

Cleveland\_Works\_Network\_Drawings.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cleveland_Works_Network_Drawings.pdf, page 1" width="420"></a>

Cleveland\_Works\_Network\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Cleveland_Works_Network_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ryan,
>
> The design workbook, the two 11x17 drawings and the three-page memo are done. All 27 links and both press line fibers pass loss and distance. The loss limits are the IEEE figures for each optic type and weren't in your folder, so Brittany should confirm them.
>
> **Read these before the meeting**
>
> 1. **Core B goes in B25, not B21.** Austin's survey shows B21 was moved onto B1's power feeder in November 2023, so one outage would take both cores. B25 needs the pallets cleared by August 7, then cooling and a UPS.
>
> 2. **I left the Powerhouse out of full protection, and Agnieszka put it first.** Three pulls can't protect both the Powerhouse and Open-Die.
>    - On May 9 the Powerhouse ran all shift with no network. Open-Die stopped in ten minutes.
>    - The Powerhouse still gets two links, but they share one manhole and 120 feet of duct.
>    - If she disagrees, the other set of pulls is worked out in the workbook. You may want to call her before Thursday.
>
> 3. **The Ring Mill can't be protected by any pull.** The March 1 dig cuts its only separate route. The fix is new duct on the Project 27-003 drawings by September 30. Its fire alarm fiber is in that duct too, so Dmitri needs to call the alarm company.
>
> 4. **MES can still stop every building.** If B1 or B25 is lost, or is without power longer than its batteries last, the two database halves lose each other and both stop. It needs a tie-breaker in a third place, which is Brittany's to plan.
>
> **August pulls:** B10 to B25, B18 to B16, and B1 to B27. The pipe bridge waits for spring.
>
> **Also worth knowing**
> - The address list shows a block as free that Erie is using. I used 10.41.128.0/18, which is clear.
> - The 35K press line gets its own fiber, so core restarts and uplink moves can't stop it. A cut to that fiber still would, so there's a spare to plug in by hand.
> - Furnace recorders keep their settings until Dana requalifies them.
> - Only four of the 14 buildings fit the October weekends, which leaves ten for the holiday shutdown. The memo asks for one or two more weekends.
>
> **Main assumptions to confirm** (the full list is on the workbook's last sheet)
> - The Works' BGP number is 65002.
> - The building switches can take the Powerhouse heat, logged at 112 F.
> - There is a free port on the WAN router.
>
> The memo is written as coming from you, so change that if you'd rather.
>
> Files are in output/:
> - Cleveland_Works_Network_Design.xlsx
> - Cleveland_Works_Network_Drawings.pdf
> - Cleveland_Works_Network_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The core location, cable routes, strands and addressing are sound and well explained. But steering would choose between cable options without knowing one serious drawback, and the press line's emergency spare would not work as described.
  - Tell steering in the memo that protecting the Powerhouse instead costs the Main Office its second link, so one core switch failure would stop the production database and every building. (10 minutes)
  - Add the missing step for the press line's spare fiber: switch on its disabled port in B12 before or when plugging in at Heat Treat, wherever the spare is described. (10 minutes)
  - Correct the press line switch connection so it also carries the management network, and amend the statement that only one network spans two buildings. (15 minutes)
- **60 minutes** (counts). The core location, cable routes, strand patching and addressing are sound and usable. But the memo hides a serious drawback of a choice steering makes Thursday, and the press-line details would not work as written.
  - Tell steering in the memo that the alternative cable pulls cost the Main Office its second link, so one core switch failure would stop every building. (10 minutes)
  - Add the missing step to switch on the disabled port when the spare press-line fiber is plugged in, in the workbook and on the drawing. (10 minutes)
  - Show how 14 press stations connect in Heat Treat when the chosen switch has only eight sockets, by adding a second switch or describing the chaining. (20 minutes)
  - Correct how the two press-line switches are managed, so their cable carries that network too, and fix the statement that only one network spans two buildings. (20 minutes)
- **70 minutes**. The core design, fiber routes, pulls and addressing are sound and well checked. But the memo hides a serious cost of the alternative steering must choose on Thursday, and the press line details would not work as written.
  - Tell steering in the memo that protecting the Powerhouse instead costs the Main Office its backup link, so one core switch failure could stop every building. (10 minutes)
  - Say how 14 press stations connect in Heat Treat when the chosen switch has eight sockets: add a second switch or describe the chaining, checking with Controls. (20 minutes)
  - Correct the press switches' management connection so their cable to the building switch carries both networks, and update the statement about which networks span two buildings. (15 minutes)
  - Add the missing step for the press line's spare fiber: turn on its switched-off port in the Press Shop, or leave that port on from the start. (10 minutes)
  - Add the carrier, old-network, wireless and firewall connections to the parts and port count, or state clearly that they are not included. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells steering the alternative set of cable pulls 'fits' but omits a major cost given in the workbook: the Main Office loses its second link, so one core switch failure would split the production database and stop every building. *(missing)*
2. The spare fiber for the 35K press line is described as working once plugged in at Heat Treat. Its other end is on a switch port left disabled, and no instruction says to turn that port on, so the \$41,000-an-hour stop would drag on. *(does not work)*
3. One small switch in Heat Treat is meant to connect 14 press stations, but that model has only 8 copper ports. The design should call for a second switch or say how the stations are chained together. *(does not work)*
4. The two press-line switches are to be managed over a network (VLAN 1123) that their only cable to the building switch is not set to carry. The port must carry both networks, and the claim that only one network spans two buildings is then wrong. *(does not work)*
5. The optics and core-port count, offered as a check against the equipment order, covers only building links, core links and press fibers. It leaves out the carrier, old-network, wireless controller and firewall connections without saying so, so the check would come out short. *(missing)*

Slips that would do no harm:

1. The failure table leaves the first-hour cost blank where a cut stops the 35K press line, and shows only \$27,000 for manhole 8, which also stops the press. Finance's \$41,000 press figure should appear there, as it does in the memo. *(fact or figure)*
2. The cutover limits let Heat Treat, the Met Lab and the recorder server move from November 20, which is the last day of the audit. It should say after November 20, as other parts of the workbook do. *(fact or figure)*

The verdict: The core location, cable routes, fiber strands, loss checks and addressing are sound and match the site records. The press-line details need fixing before anyone builds from them, and the memo hides a serious cost of the alternative it offers steering.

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
| What it does best | Every link is traced strand by strand and checked for shared routes and loss, and the hidden traps about power, digging and addresses are caught. | It finds the hidden traps, such as B21 sharing B1's power feeder, and backs every link with patchable strands, loss figures and failure results. | It finds the hidden traps, including B21 sharing B1's power feeder, and proves every fiber route strand by strand with loss figures and failure tables. |
| What holds it back | The 35K press line details are incomplete: a disabled spare port, too few switch ports for 14 stations, and management traffic its cable cannot carry. | The press-line details are incomplete: the spare's port is disabled with no enable step, one switch lacks ports, and the alternative pulls' database risk is missing from the memo. | Press-line details are unfinished: a disabled spare port, too few switch ports for 14 stations, and a management network its cable cannot carry. |
| Why this grade | The second core's location, cable pulls, addressing and exceptions are sound, proven with numbers and plainly explained. The press line gaps and the memo's missing caveat need fixing, but they are small corrections that leave the design standing. | The core location, cable pulls, addressing and exceptions are sound and proven with numbers, and the memo suits a non-technical executive. The press-line gaps are real but fixable before installation, and most professionals would miss more. | The core location, cable pulls, addressing and exceptions are sound and well proven, and the memo suits executives. The press-line gaps and the undisclosed cost of the alternative need fixing but do not upset the design. |

<details>
<summary>1 report that did not hold when checked</summary>

- The logical drawing gives the handheld and tablet subnets but leaves off their VLAN numbers (2016 and 2017 at Core A, 2256 and 2257 at Core B). Every other user subnet on the sheet has its VLAN number.
  - Dropped: The numbers are absent from N-2, but the subnets are shown and the VLANs are in the workbook, where the request asked for them.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 81 strand assignments on the Patching sheet against Austin's records: every existing strand is dark with a 2026 PASS; colours, losses, lengths, dates and end panels match; no strand is used twice
- Recomputed losses and distances for the 27 links and 2 press fibers: totals and IEEE limits are right and all pass
- Rebuilt the August pull routes from the duct tab: 1,837, 759 and 2,145 ft all fit a 2,500 ft reel, each section has a vacant innerduct, and no section is used twice
- Enumerated every pull route and every set of three: got the same 107 routes, 12,342 sets, 90 that protect B10, 12 that protect B27 and 0 that protect both, as stated
- Re-derived the What-if sheet (manholes, ducts, entrances, buildings, core switches) from the cable routes: the lists of buildings off the network and down to one uplink all match
- Checked duct and manhole lists on the Links sheet and the rule 3 and rule 6 separation claims: correct, and the B14 and B27 exceptions are correctly stated
- Checked subnets for overlap, group block, gateway, June counts and 30% growth: no errors; 10.41.128.0/18 is clear in both IPAM and the route table
- Checked the Core B choice against feeders, rooms and entrances: B25 is correct
- Viewed both drawing sheets and the memo pages: legible, consistent with the workbook, and the memo is three pages
- Checked the press line design against NS-14 hardware limits and for internal consistency: problems found
- Checked optic and port counts against every connection the design calls for: WAN, old-core and other core connections are left out

Inspector 2:

- Checked every strand on the Patching sheet against Austin's records: all dark, 2026 pass, right loss, color, length and test date, and none used twice.
- Re-summed loss and distance for all 27 links and both press fibers: all correct, all within the IEEE limits used.
- Checked the three August pulls for section lengths, 10% slack, reel fit, vacant innerduct and shared sections: all correct.
- Rebuilt the pull search from scratch: 107 routes and 12,342 sets. 90 sets protect B10, B12 and B16, 12 protect B12, B16 and B27, and none protects both B10 and B27. All match the workbook.
- Recomputed the What-if sheet for every manhole, duct, entrance and building: no differences.
- Checked Core B choice against feeders, rack space and entrances: B25 is right, and B21 has been on F-1 since November 2023.
- Checked 10.41.128.0/18 against the IPAM export and live route table: clear, and Erie's 10.41.104.0/21 was caught.
- Checked all 119 subnets for overlap, group block, survey count and 30% growth: all fit.
- Compared sheet N-1 with the Links sheet: strands and cables match. Compared N-2 with the Subnets sheet: addresses match, but four wireless VLAN numbers are missing.
- Counted strands for the alternative pull set: 19 usable across the west-to-east cut, 19 needed without B1-B, 20 with it. B1-B has to be dropped, and no strands remain for PRESS-2.
- Traced the press-line design across the Links, Patching, What-if, Special cases and N-1 notes: found two contradictions.
- Read the memo for length, dates, dollar figures and names: three pages, figures match the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK A PATH. Write down every cable on the path, then look up its manholes below. Two paths are separate if no manhole, section or building on the way appears in both. The building itself and the two core buildings do not count as shared for its own uplinks.
   - The work **agrees**
2. CABLE TABLE (type, manholes passed, usable dark strands that passed, typical loss per strand): F-101 B1-B7 OS2 via MH-1/MH-2, usable strands 5-6,15-16,19-20,23-24 (8), about 0.9 dB; F-102 B1-B10 OS2 via MH-1/MH-2, usable strands 3-6 (4), about 1.0 dB; F-103 B1-B12 OS2 via MH-1/MH-2/MH-3, usable strands 3-4,13-14,17-18 (6), about 1.3 dB; F-104 B1-B14 OS2 via MH-1/MH-2/MH-3/MH-4, usable strands 3-6 (4), about 1.4 dB; F-105 B1-B3 OM3 via MH-5, usable strands 3-14,21-24 (16), about 0.8 dB; F-106 B1-B18 OS2 via MH-5/MH-6, usable strands 15-18,23-24 (6), about 1.0 dB; F-107 B1-B16 OM1 via MH-5/MH-6/MH-7, usable strands 7-10,15-22 (12), about 2.6 dB; F-108 B1-B21 OS2 via MH-5/MH-6/MH-7/MH-8, usable strands 5-6,14,22,35-36,40 (7), about 1.9 dB; F-109 B1-B33 OS2 via MH-5/MH-10, usable strands 5-8 (4), about 1.7 dB; F-110 B33-B30 OS2 via MH-10/MH-11, usable strands 7-8,11-12 (4), about 3.5 dB; F-111 B30-B27 OS2 via MH-11/MH-12, usable strands 3-4,7-8 (4), about 1.4 dB; F-112 B12-B16 OM1 via MH-8/MH-7, usable strands 7-12 (6), about 1.9 dB; F-113 B21-B22 OS2 via MH-8/MH-9, usable strands 3-4,7-10 (6), about 1.1 dB; F-114 B21-B25 OS2 via MH-13, usable strands 5-8,13-18,21-22 (12), about 1.2 dB; F-115 B14-B22 OS2 via MH-9, usable strands 3-6,9-12 (8), about 0.9 dB; F-116 B12-B21 OS2 via MH-8, usable strands 5-6,11-12 (4), about 0.9 dB; F-117 B22-B25 OM3 via MH-9, usable strands 3-6,9-10 (6), about 1.1 dB; F-118 B25-B27 OS2 via MH-13/MH-12, usable strands 3-6,9-10 (6), about 1.3 dB; F-119 B27-B16 OS2 via MH-12, usable strands 5-8 (4), about 0.9 dB. New cables: 48 strands, 1.5 dB planning figure. F-104 is cut on March 1, 2027.
   - The work **agrees**
3. FEEDERS. F-1: B1, B3, B7, B21. F-2: B10, B12, B16, B18, B27, B30, B33. F-3: B14, B22, B25.
   - The work **agrees**
4. BEST TRADE-OFF. All combinations of up to three legal pulls were tested by computer with Core B in B25. B14 can never comply once DB-03 is gone. Of the other five needs (B10, B12, B16, B27 and the core pair) no combination meets all five. Meeting B10, B12, B16 and the core pair, and leaving out B27, works with these sets, strands included (routes in brackets): B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18); B27-B33 (EN-27/DB-09/DB-08/EN-33) | B1-B16 (EN-1S/DB-04/DB-05/EN-16N); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B30-B33 (EN-30/DB-08/EN-33) | B1-B27 (EN-1S/DB-13/DB-08/DB-09/EN-27); B10-B16 (EN-10S/EN-16N); B12-B25 (EN-12S/DB-07/EN-25N) | B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18); B25-B33 (EN-25/DB-10/DB-09/DB-08/EN-33) | B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18); B30-B33 (EN-30/DB-08/EN-33) | B1-B30 (EN-1S/DB-13/DB-08/EN-30); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18) | B1-B16 (EN-1S/DB-04/DB-05/EN-16N); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B25-B33 (EN-25/DB-10/DB-09/DB-08/EN-33) | B1-B16 (EN-1S/DB-04/DB-05/EN-16N); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B27-B33 (EN-27/DB-09/DB-08/EN-33) | B1-B16 (EN-1S/DB-04/DB-05/EN-16N); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B21-B33 (EN-21S/DB-10/DB-09/DB-08/EN-33) | B1-B27 (EN-1S/DB-13/DB-08/DB-09/EN-27); B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18) | B10-B25 (EN-10S/DB-06/DB-07/EN-25N); B16-B18 (EN-16N/DB-05/EN-18); B21-B33 (EN-21S/DB-10/DB-09/DB-08/EN-33). Accept any of these equally, and any other set if its paths pass the checks in c2 to c6 (some sets sit close to the loss limit and depend on the planning figure used).
   - The work **agrees**
5. OTHER TRADE-OFFS a worker may argue for. Leaving out B10 instead works with: B1-B16 (EN-1S/DB-04/DB-05/EN-16N); B12-B25 (EN-12S/DB-07/EN-25N); B16-B27 (PB-1). Leaving the core pair on a shared manhole can meet all of B10, B12, B16 and B27 (for example B1-B16, B10-B25 and the pipe bridge B16-B27), but breaks rule 6, which has no exception clause, and risks a three-hour site-wide MES stop. Score these as c2, c3 and c8 describe.
   - The work **agrees**
6. REFERENCE DESIGN. Pulls: B1-B27 via EN-1S, DB-13, DB-08, DB-09, EN-27 (1,950 ft, 2,145 with 10 percent). B10-B25 via EN-10S, DB-06, DB-07, EN-25N (1,670, 1,837). B16-B18 via EN-16N, DB-05, EN-18 (690, 759). Core links: F-102 + B10-B25 (about 2.5 dB) and B1-B27 + F-118 (2.8 dB). B10: F-102 (1.0); B10-B25 (1.5). B12: F-103 (1.3); F-116+F-114 (2.1). B16: B16-B18+F-106 (2.5); F-119+F-118 (2.2). B27: B1-B27 (1.5); F-118 (1.3), both through MH-12. B14: F-115+F-113+F-108 (3.9); F-115+F-113+F-114 (3.2), both through MH-9 and also sharing EN-14S, F-113's route and buildings B22 and B21. MH-9 is the point that cannot be designed out. B7: F-101; F-101+F-108+F-114 (4.0). B18: F-106; F-106+F-108+F-114 (4.1). B21: F-108; F-114. B22: F-113+F-108 (3.0); F-117. B25: F-114+F-108 (3.1) to B1 and a local patch to Core B. B3: F-105. B33: F-109. B30: F-111+B1-B27 (2.9), or F-110+F-109 at 5.2 dB, which is within 6.2 for 10G.
   - The work **agrees**
7. STRANDS IN THE REFERENCE DESIGN. F-108 uses all 7: two for B14 and one each for B7, B18, B21, B22 and B25 on BX optics. Two-strand optics would need 12. F-102 uses 4 of 4, F-118 6 of 6, F-113 5 of 6, F-114 8 of 12. It is good practice, not required, to point out that these have no spares until the old LAN is retired.
   - The work **differs, and the work is right**: B7-B runs by F-103 and F-116, so F-108 uses six of seven strands; all strands check as dark and passed.
8. OPTIC LIMITS (IEEE 802.3). Channel loss: 25GBASE-LR 6.3 dB, 100GBASE-LR4 6.3 dB, 10GBASE-LR 6.2 dB. Reach: 10GBASE-SR 300 m on OM3 and 33 m on 62.5/125 (OM1); 25GBASE-SR and 100GBASE-SR4 70 m on OM3; 1000BASE-SX 275 m on 200 MHz-km 62.5/125; 100BASE-FX 2 km. So F-105 (405 ft, 123 m) and F-117 (605 ft, 184 m) do carry 10G-SR, but not 25G. F-107 (439 m) carries no 10G. Values within 0.2 dB of these are acceptable.
   - The work **agrees**
9. B14 BEFORE MARCH 2027. Using F-104 as one B14 uplink until the excavation is acceptable, even smart, if the workbook also gives the lasting arrangement. A pull such as B14-B25 narrows B14's exposure but cannot remove MH-9. Diverting F-104 as a cable does not help without new duct. The old network uplink on F-104 also means B14 must be cut over by the holiday shutdown ending January 3, 2027.
   - The work **agrees**
10. B27 LATER. Adding the pipe bridge cable B27-B16 (PB-1, 264 ft) as a fourth pull in spring 2027 closes the B27 gap in every set listed for the preferred trade-off except the one built on B10-B16 and B12-B25 (strands or loss run out there). In the reference design it then reaches B1 through B16, MH-7 and MH-5, and B25 through F-118 and MH-12.
   - The work **agrees**
11. PRESS LINE. F-112 runs B12-MH-8-MH-7-B16, 870 ft or about 265 m, with usable strands 7-12. 100BASE-FX (2 km) has ample margin and the traffic is about 10 Mb. 1000BASE-SX is inside its 275 m limit but only just. A dedicated single-mode pair on another cable also earns full marks if it bypasses the cores and building switches and the strands are free. This is the one justified subnet spanning two buildings, apart from a recorder link.
   - The work **agrees**
12. RECORDERS. 46 in B16 at 10.2.16.11 to 10.2.16.59, 4 in B3 at 10.2.16.130 to 10.2.16.133, server 10.2.1.40 in B1. One workable split: 10.2.16.0/25 in B16, 10.2.16.128/25 in B3, and a small subnet or host route holding 10.2.1.40 in B1, each with proxy ARP turned on, because it is needed in both directions. They are carried in the plant floor group. A separate layer 2 network is equally good, for example on dark strands in F-107 and F-105 with 100BASE-FX and plant-floor switches.
   - The work **agrees**
13. ADDRESSES. Inside 10.41.0.0/16: 10.41.0.0/18 is Ashtabula. 10.41.104.0/21 is being advertised from Erie though the IPAM list shows it free. 10.41.240.0/20 is reserved for the ERP cloud and does not yet appear in the routes. The largest clean single block is 10.41.128.0/18 (16,384 addresses). A clean smaller block, such as 10.41.192.0/19, is acceptable only if everything truly fits. Giving all 14 buildings a /21 needs 28,672 addresses and does not fit. One plan that fits: B1 a /21; B12, B14 and B21 a /22 each; eight buildings a /23 each; B30 and B33 a /25 each; plus a /23 for wireless clients at the cores (368 devices, 479 with growth), two /25s for servers and a /24 for links and loopbacks. Total about 10,500 addresses. B12 controls: 384 x 1.3 = 500, which fits a /23 (510 usable). B14 controls 307, B1 phones 312 and B1 office 273 each need a /23. B21 controls 219 plus cells 130 may share a /23 or have a /24 each.
   - The work **agrees**
14. WIRELESS. Client subnets belong at the controllers at the cores, not in each building. Not scored separately.<br>ROUTING. VRF-lite is the only licensed way to keep groups apart across a routed site, so each link needs three tagged subinterfaces and three /31s. OSPF runs per group, with BFD. Each core originates the summary with a discard route. The edge filter passes only the summary.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Core B (steering notes, building survey, brief). The boss favors B21, the best room. The survey shows B21 moved to feeder F-1, the same as B1, and rule 1 says a UPS does not count. B21 would also have let every building except B14 comply, so rejecting it has a price. B3 and B7 are on F-1 too. B22 has one fiber entrance, so two separate core links cannot reach it. B27 has no room and runs at 112 F. B25 is left.
- The old south chain (fiber records plus optics knowledge). F-109, F-110, F-111 and F-118 look like a free southern route from B1 to B25, and all are marked PASS. Added together they come to about 7.9 dB against a 6.3 dB limit. Dmitri says the bad cable is crushed and cannot be repaired. Someone who misses this believes three pulls cover everything except B14.
- Three pulls do not cover the need (fiber records, Dmitri's email, steering notes). Besides B14 there are five needs: B10, B12, B16, B27 and the core pair. With Core B in B25, at most four can be met. The core pair comes first because losing it stops the MES database across the whole site, and rule 10 allows exceptions only for Tier A buildings. The evidence favors leaving out B27, although the VP calls it top of the list.
- DB-03 (Dmitri's email, duct table, site plan). The 2027 excavation removes it, and DB-12 also leads to MH-9. B14 then hangs on MH-9 whichever entrance is used. The real fix is new duct in the civil drawings before September 30, 2026. F-104 also carries B14's present network uplink and two fire alarm strands.
- Strand shortage (strand table and rule 8). The old network stays live during the build, so its strands cannot be counted, although the records say they come free later. Three dark strands on F-108 and two on F-106 failed their test. None of the workable pull sets has enough strands for two-strand 10G everywhere, so single-strand BX optics are needed on some links.
- The press line (Jerry's email, platform sheet, protocol knowledge). 8 ms x 3 gives 24 ms. BFD at 100 ms x 3 takes 300 ms, the MRP ring 200 ms and spanning tree longer. Zero-loss redundancy is not licensed. Only a dedicated link works. The 1998 multimode cable F-112 is useless at 10G but right for this.
- The recorders (recorder CSV, Dana's email, routing knowledge). The mask is 255.255.0.0 and the gateway is 0.0.0.0. Nothing may change until after the audit, and the last is done about April 2027, well after the December cutover. Routing them normally cuts them off from their server without any settings change.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Core B is placed in B25 and the choice is argued against B21 | Core B is in B25 (Shipping & Receiving). The memo says why B21, the boss's favorite, is out: it shares power feeder F-1 with Core A in B1. It also says what B25 needs or costs, such as cooling, a UPS and clearing the room. |
| c2 | 9 | The two core-to-core links share no manhole, duct section or intermediate building | One link leaves B1 through MH-1 (on F-102 or F-103) and the other through MH-5. List the manholes of each from the table in answers: no item appears in both lists. Example: F-102 plus new B10-B25, and new B1-B27 plus F-118. |
| c3 | 10 | B10, B12 and B16 each have two uplinks with nothing shared outside the building | For all three, the uplink to B1 and the uplink to B25 have no manhole, duct section, pipe bridge or other building in common, and neither uses DB-03. Example: B10 on F-102 and new B10-B25. B12 on F-103 and F-116+F-114. B16 on new B16-B18+F-106 and F-119+F-118. |
| c4 | 6 | The August pulls can really be installed as drawn | No more than three pulls. Each runs panel to panel, is 2,500 ft or less with 10 percent added, and avoids DB-03, DB-11, DB-12 and DB-14. No section is used by more new cables than its vacant count (nearly all are 1). Example: B1-B27 2,145 ft, B10-B25 1,837 ft, B16-B18 759 ft. |
| c5 | 7 | Loss is added up across every patched-through path and judged against the correct optic limit | The workbook totals the loss of each multi-cable path and compares it with 6.3 dB for 25G-LR and 100G-LR4 and 6.2 dB for 10G-LR. It finds that the old south chain fails: F-109+F-110+F-111 is about 6.6 dB, and with F-118 about 7.9 dB, though each cable is marked PASS. |
| c6 | 9 | Every existing strand assigned is dark, passed its test and is used only once | Check every assigned strand against the usable list in answers: no in-service, reserved, broken or failed strand, and no strand used twice. Single-strand 10G (BX) optics are used where strands run short, notably on F-108 (7 usable) and F-113 (6 usable). |
| c7 | 9 | B14 is found to depend on MH-9 alone after March 1, 2027, with a fix asked for in time | Says the excavation cuts DB-03 on March 1, 2027, so both B14 entrances then depend on MH-9 and no available pull fixes it. Asks for replacement duct between MH-3 and MH-4 in the civil drawings before the September 30, 2026 freeze. Also notes one thing DB-03 takes with it: B14's old network uplink or its fire alarm strands on F-104. |
| c8 | 8 | B27 is the building knowingly left short, with a reasoned defense | Says three pulls cannot cover everything and B27 (Powerhouse) is left exposed at MH-12 and its one entrance, EN-27. Defends it with May 9: B27 ran all shift on local controls while B10, B12, B14 and B16 were hit. Answers the 'top of the list' view and says a later pull, such as the pipe bridge in spring, closes the gap. |
| c9 | 8 | The B12 to B16 press traffic gets its own link that never waits on network failover | Works out 8 ms x 3 = 24 ms, says no routing, spanning tree or ring failover is that fast, and puts this traffic on a dedicated layer 2 link between plant-floor switches. Best home is the old multimode cable F-112 (870 ft, about 265 m) with 100BASE-FX or 1000BASE-SX. States that a cut on that one link still stops the line. |
| c10 | 7 | Furnace recorders keep working with unchanged settings after the network is routed | Notices the recorders and server have mask 255.255.0.0 and no gateway, so they treat all of 10.2.x.x as local. Keeps every address and either turns on proxy ARP on their B16, B3 and B1 subnets, with 10.2.16.x split between B16 and B3, or joins all three on their own layer 2 link. Lasts to about April 2027. |
| c11 | 7 | The address plan fits one clean summary with no overlaps and correct sizes | All new subnets sit inside 10.41.128.0/18, which is the summary. No overlaps. Counts plus 30 percent fit: B12 controls (384) needs a /23, and so do B14 controls (236), B1 office (210) and B1 phones (240). B21's five cells (100 devices) get unique outside addresses by 1:1 translation. |
| c12 | 5 | The routing plan keeps three groups apart end to end and cannot strand traffic at a core | Office IT, plant floor and building systems each have their own routing table on every uplink and core link, each with its own tagged subinterface and /31. Both cores send the same summary to the WAN. The plan says the core-to-core link is preferred and building switches do not carry traffic between cores (cost, stub or filter). |
| c13 | 5 | Both drawings could be worked from when printed at 11x17 | The site sheet shows buildings and manholes in their true positions, with each new pull and both core-to-core routes traceable section by section. The logical sheet shows both cores, all 14 buildings, link speeds, the three groups and both WAN circuits. Both agree with the workbook. No label is clipped, overlapping or too small to read. |
| c14 | 3 | A vice president with no network background can act on the memo | Three pages or fewer. What steering must sign or decide, with dates, is easy to find. What a dig or fire can still take down is said in plant terms (building, manhole, what stops). Any technical term is explained where it is used. |

Fatal mistakes:

- The design tells steering that every Tier A building survives any single outside failure, with no exception named.
- The patch list assigns strands in service for fire alarm or reserved for power company relaying to the new network.
- There is no list of which cables each uplink uses from end to end, so nothing can be patched or checked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
