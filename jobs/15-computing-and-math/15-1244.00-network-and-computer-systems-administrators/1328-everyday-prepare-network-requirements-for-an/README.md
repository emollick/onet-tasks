# Prepare network requirements for an engineering conference

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › everyday assignment for O\*NET task 1328

> **O\*NET task:** Gather data pertaining to customer needs, and use the information to identify, predict, interpret, and evaluate system and network requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a client's program, equipment lists and past Wi-Fi data into a complete network requirements workbook for a four-day conference at a hotel company's conference center. |
|:---|:---|
| Employer (invented) | Calvert & Rhodes Hotels and Conference Centers, Washington, DC |
| To hand over | Excel workbook (network requirements statement) |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 24) |
| Left for a person after the AI | **35 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 32 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria Hunter, Director of Meetings, National Council of Port and Terminal Engineers <vhunter@ncpte-meetings.org>  
> **To:** Billy Daniels, Senior Network Administrator, Calvert & Rhodes Hotels and Conference Centers <bdaniels@calvertrhodes-hotels.com>  
> **Cc:** Christine Price, Event Services  
> **Date:** Friday, December 11, 2026  
> **Subject:** NCPTE 2027 Winter Technical Meeting, job E-27-0211: network requirements statement
>
> Dear Mr. Daniels,
>
> Our Winter Technical Meeting will be held at the Anacostia Landing Conference Center from February 9 to 12, 2027. Under our agreement, your office prepares the network requirements statement for the event from the information we supply. I should be grateful to receive it by Friday, December 18.
>
> I enclose:
>
> - our program by room and equipment list, version 3
> - the exhibitor Internet orders
> - the Wi-Fi usage export from our 2026 meeting in Mobile
> - the production network list from Mr. Cunningham at Palisade
> - the examination site requirements from Ms. Robertson at Harrow Point
>
> Ms. Price has kindly placed your standard NS-014 and the current network inventory for the conference center in the same folder.
>
> Please send the complete statement as one Excel workbook, with the contents listed in section 8 of your standard. It should cover every space we are using and every device, exhibitor orders included. I will pass it to Mr. Cunningham, Ms. Robertson, our exhibits manager Ms. Crabtree and our registration systems manager Ms. Ray. Each of them will look for their own drops and addresses in it, so the drop schedule should be easy to filter by location and by group.
>
> I am authorized to accept additional services on behalf of the Council. If anything we have asked for exceeds what the building can provide that week, please state in the workbook what you propose, what you need from me and the date by which you need it.
>
> Yours sincerely,
>
> Victoria Hunter  
> Director of Meetings  
> National Council of Port and Terminal Engineers

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ALCC\_Network\_Inventory\_Feb2027.xlsx](inputs/ALCC_Network_Inventory_Feb2027.xlsx) · Excel workbook, 12 KB
- [Harrow\_Point\_Exam\_Site\_Requirements.pdf](inputs/Harrow_Point_Exam_Site_Requirements.pdf) · PDF, 4 KB
- [NCPTE\_2026\_WiFi\_Usage\_Export.xlsx](inputs/NCPTE_2026_WiFi_Usage_Export.xlsx) · Excel workbook, 48 KB
- [NCPTE\_2027\_Exhibitor\_Internet\_Orders.csv](inputs/NCPTE_2027_Exhibitor_Internet_Orders.csv) · CSV table, 5 KB
- [NCPTE\_2027\_Program\_and\_Equipment\_v3.xlsx](inputs/NCPTE_2027_Program_and_Equipment_v3.xlsx) · Excel workbook, 14 KB
- [NS-014\_Event\_Network\_Requirements\_Standard\_Rev6.docx](inputs/NS-014_Event_Network_Requirements_Standard_Rev6.docx) · Word document, 41 KB
- [Palisade\_Production\_Network\_Needs\_P-3318.eml](inputs/Palisade_Production_Network_Needs_P-3318.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NCPTE\_2027\_Network\_Requirements\_Statement\_E-27-0211.xlsx](output/NCPTE_2027_Network_Requirements_Statement_E-27-0211.xlsx) · Excel workbook, 82 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Hunter,
>
> The network requirements statement for job E-27-0211 is complete, as one Excel workbook. It covers all 17 spaces you are using and 266 drops: 224 for devices and exhibitor orders, 34 spares and 8 for loan access points.
>
> **I need one decision from you by Wednesday, December 23.** Internet capacity is short on Wednesday, February 10. Your meeting needs a reservation of 2,050 Mbps that day, and 1,800 Mbps is available.
>
> - **My proposal:** the carrier raises capacity by 500 Mbps for that day. I need your written acceptance before we can order, and the last day to order is Sunday, December 27. The charge is not in the papers I have, so please ask Ms. Price for it before you accept.
> - **The alternative:** a limit of about 0.24 Mbps per device on the attendee Wi-Fi during the three busiest periods. That would carry mail and text but not video, so I do not recommend it.
>
> The other three days are within capacity.
>
> **The other dates are in January:**
> - **Friday, January 15:** your acceptance of the loan equipment, which is available from our stock: 8 access points, 6 switches and 2 power injectors. Several technical confirmations are also due then, including whether we may have access on Monday, February 8, to cable the ballroom, the registration area and the two rooms that open at 07:00 on Tuesday.
> - **Tuesday, January 26:** your final quantities.
>
> The Decisions sheet lists all twelve items, with who must answer each one and what we will do if we hear nothing.
>
> **Three points to pass on:**
> - **Ms. Crabtree:** 33 of the 44 exhibitors with wired service list more devices than drops. Only one of those 33 says it will bring its own switch.
> - **Ms. Robertson:** the closet serving the examination room has a single power supply until March. We will keep a configured spare switch beside it during the technical check and the examination. I also propose no event Wi-Fi in that room.
> - **Mr. Cunningham:** encoders A and B are on different switches. I assumed which equipment sits at the control riser and which at stage left, so please ask him to correct that if needed.
>
> The first sheet tells each of your colleagues which filter to set in the drop schedule and where to find their addresses. The assumptions I made are at the end of the Basis sheet.
>
> Files are in /work/output:
> - NCPTE_2027_Network_Requirements_Statement_E-27-0211.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 0 |
| Without it | 55 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every space, device and order is covered, the quantities hold up, and the Wednesday Internet shortage is clearly put for decision with dates. The gaps are small and can be settled in the confirmations already planned before February.
- **Nothing** (the middle answer). The counts, addresses, Internet shortfall and deadlines I checked agree with the source papers, and each reader can find their part. The gaps are small, and can be settled in the two months of normal follow-up before the event.
- **23 minutes**. The counts, addresses, Internet figures and equipment hold up, and each reader can find their part. Two statements promise more than is certain, and people would act on them, so both need a short correction before sending.
  - Tell the exhibits manager that the 11 exhibitor public addresses work only if each device uses its reserved internal address, and ask her to arrange that with the nine exhibitors. (8 minutes)
  - State up front that the registration area's 40 connections depend on an unconfirmed fiber link, and give a date for checking it and a fallback. (15 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Ask Ms. Crabtree to have exhibitors set the 11 reserved addresses or send device IDs, correct the "work outbound" wording, and add the three office printers to the device-address request. (15 minutes)
  - Qualify the summary's "everything else" claim, and add a dated Decisions entry for checking the registration fiber route, with a named owner and a workable fallback connection. (25 minutes)
  - State the exam provider's under-100-millisecond delay requirement in the examination network entry, and commit to measuring it beforehand and at Thursday's technical check, saying who acts if it fails. (10 minutes)
- **55 minutes** (counts)
  - In the decisions list, ask Ms. Crabtree to have each exhibitor device set to its reserved address or its hardware address supplied, correct "work outbound", and add the three office printers. (20 minutes)
  - Qualify the summary's promise and add a dated decision item for the registration fiber link, naming who checks it, by when, and the fallback if no route exists. (25 minutes)
  - State the exam provider's 100-millisecond delay limit in the examination entries, and say who will test it and when, with Thursday's technical check as the final confirmation. (10 minutes)
- **60 minutes**
  - Reword items 6 and 8 and the address notes: ask exhibitors to set their reserved addresses or send hardware addresses, and ask Ms. Hunter the same for the three office printers. (20 minutes)
  - Qualify the summary's promise and add a dated decision item: who checks the registration fiber route, by when, and the fallback, such as linking through the area's existing 16 outlets. (30 minutes)
  - Add the under-100-millisecond delay requirement to the examination entries, saying it is not yet confirmed and will be tested with Ms. Robertson by Thursday's 17:00 technical check. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. It tells the exhibits manager the 11 exhibitor public addresses will "work outbound". They work only if each device is set to its reserved internal address, and nobody is asked to arrange that. Three office printers are left out of the same request. *(missing)*
2. The summary says everything except Wednesday's Internet can be provided. Yet all 40 registration area connections rely on a fiber link the workbook admits is unconfirmed. That warning sits only in closing notes, with no check date or fallback. *(reasoning or advice)*
3. The exam provider asked for round-trip delay to its data center under 100 milliseconds. The workbook never mentions this. It should confirm the figure or say when it will be tested, for example at Thursday's technical check. *(missing)*

Slips that would do no harm:

1. The Wi-Fi sheet gives the exam room's largest headcount as 0, but the program expects 74 people. It should show 74 with a note that no Wi-Fi is needed. The equipment count does not change. *(fact or figure)*

The verdict: A thorough, well-organized statement whose counts, addresses, equipment and Internet figures are sound, with a clear proposal for Wednesday's shortfall. It overstates readiness: exhibitor public addresses, the registration area's fiber link and the exam's delay limit each need follow-up it does not request.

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
| What it does best | It finds the Wednesday Internet shortfall and every closet, power and outlet shortage, and gives each a worked remedy, an owner and a date. | It correctly finds Wednesday's 250 Mbps Internet shortfall and gives the client a clear proposal, an alternative and a safe deadline. | It finds the Wednesday Internet shortfall, proves it with visible workings, and gives the client a clear choice with a real deadline. |
| What holds it back | The unconfirmed fiber route behind all 40 registration connections is left in closing notes, with no check date or fallback, while the summary sounds certain. | The unconfirmed fiber link for all 40 registration connections sits in closing notes, and the exam provider's delay limit is never answered. | The unconfirmed fiber link serving all 40 registration connections is left in closing notes while the summary says everything else can be provided. |
| Why this grade | The counts, addresses and Internet figures I checked against the source files hold up, and each reader is pointed to their part. The gaps on registration fiber, exhibitor addresses and exam delay can be settled by email before February. | Every connection, address, equipment shortage and daily Internet figure is worked out correctly and is easy for each reader to find. The gaps are real but need only a short follow-up, and most professionals would miss more. | Every room, device and valid exhibitor order is covered, the calculations follow the house standard, and each reader is shown where to look. The gaps are real but can be fixed with a few lines before February. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every space, device and order is covered, the Internet shortfall is found, and decisions have dates. The two gaps, exhibitor address setup and the exam delay limit, can be settled in the January confirmations and the planned technical check.
- **Nothing** (the middle answer). Device counts, capacity figures and addresses match the source papers, and the one real shortage is explained with a proposal and deadline. The unmentioned delay target and exhibitor address setup are small gaps, settled in normal follow-up.
- **Nothing**. Every room, device and order is covered, the sums hold, and the one real shortage is explained with a deadline. The missing exam delay figure and exhibitor address instructions are small and can be settled in January's confirmations.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **32 minutes**
  - Ask for each exhibitor device's and three office printers' hardware address, or agreement to type the reserved address in; correct the no-reply outcome and matching address notes. (20 minutes)
  - Add the under-100-millisecond delay limit to the examination network entry, say it is untested, and schedule a test to the provider's data center with an owner and date. (12 minutes)
- **35 minutes** (counts)
  - On the Decisions and Fixed Addresses sheets, ask for hardware addresses or manual setup for the nine exhibitors' 11 devices and three office printers, and correct the no-reply outcome. (20 minutes)
  - Add the under-100-millisecond requirement to the exam network entry, with a dated test before the exam, who runs it, and a pointer for Ms. Robertson. (15 minutes)
- **40 minutes**
  - Ask, with a date, for each exhibitor device and the three office printers to be set to its reserved address or its hardware address supplied, and correct the no-reply wording. (25 minutes)
  - List the under-100-millisecond delay limit with the exam network's requirements, and say who will test it to the provider's data center, and when, before the exam. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says nine exhibitors' public Internet addresses will work outbound if nobody replies. They work only if each device is set to its reserved address, and no one is asked to arrange that. Three office printers are missed too. *(reasoning or advice)*
2. The exam provider asked for round-trip delay to its data center under 100 milliseconds. The workbook never mentions this. It should list the requirement and say whether it can be met or when it will be tested. *(missing)*

The verdict: A thorough, accurate statement: the connection counts, equipment loans, address plan and Wednesday Internet shortfall all check out, with clear decisions and dates. It omits the exam provider's delay limit and does not tell exhibitors how to make their public addresses work.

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
| What it does best | It finds the one real shortfall, Wednesday's Internet capacity, and gives a costed-in-time remedy, an alternative and the correct last order date. | It correctly finds the Wednesday Internet shortfall, proposes a workable fix with the true ordering deadline, and backs it with a complete, filterable drop schedule. | It correctly finds Wednesday's Internet shortfall and gives the client a clear proposal, an alternative, a deadline and the last order date. |
| What holds it back | It omits the exam provider's 100 ms delay requirement and never asks exhibitors to set the fixed addresses their public addresses depend on. | It never mentions the exam provider's 100 ms delay requirement, and nobody is asked to set exhibitors' reserved addresses on their devices. | It never answers the exam provider's delay requirement, and wrongly says exhibitors' public addresses will work without anyone setting the devices. |
| Why this grade | Every space, device and order is covered, the key sums hold, and each reader is told where to look. The two confirmed gaps are real but can be fixed with a short note well before the event. | The figures I checked match the source files and the building's standard, every space and order is covered, and each reader is told where to look. The two gaps are real but can be fixed by email before February. | The sizing figures I rechecked were right, every drop is listed and filterable, and the decisions are clear and dated. The two gaps are real but can be fixed with short notes before February; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the 2026 devices-per-person and Mbps-per-device figures from all readings and headcounts: all match the Basis sheet
- Recomputed access points for every space: 8 loan APs (ballroom 4; one each in 203, 206, 207, 208), matches
- Recomputed Wi-Fi by period and wired totals for each day: reservations of 1,350 / 2,050 / 2,000 / 950 Mbps and the 250 Mbps shortfall on Wednesday all match
- Checked all 266 drop lines against the equipment list, Palisade, Harrow Point and the exhibitor CSV: quantities, dates, closets, spares and unique numbers all match
- Checked all 57 exhibitor orders, including superseded and cancelled lines: match. 44 wired exhibitors, and 33 have more devices than drops: correct
- Checked subnet sizes, boundaries, gateways, DHCP ranges and public addresses against the register: no overlaps or undersized subnets
- Checked closet ports, PoE, SFP+ ports and loan stock: correct, including the 7-port shortfall at TR-1W and the 35 W shortfall at TR-2S
- Checked decision dates: 27 December is 45 days before 10 February, and 26 January is 14 days before first access. Both correct
- Checked that each client requirement is answered: Harrow Point's round-trip delay limit is not mentioned anywhere
- Traced how fixed and public addresses reach the devices: no device details are requested for the exhibitors' public-address devices
- Looked at page images of seven of the twelve sheets: readable, with no overlaps

Inspector 2:

- Recomputed devices per person and Mbps per device from all 1,600 readings and the 2026 headcounts: all four space types match the Basis sheet, growth included.
- Recomputed access points for all 17 spaces: 8 loan units (ballroom 4; one each in 203, 206, 207 and 208). Matches.
- Rebuilt Wi-Fi demand in 15-minute steps for each day: peaks of 485.9, 1,024.0, 889.4 and 540.6 Mbps down, and the matching up figures, all agree.
- Rebuilt wired demand by day: 577, 612, 679 and 209 down. Reservations of 1,350, 2,050, 2,000 and 950 and the 250 Mbps shortfall on Wednesday are correct.
- Checked the 45-day carrier deadline (27 Dec 2026), the 14-day change deadline (26 Jan 2027) and every weekday quoted: correct.
- Checked all 57 exhibitor orders line by line against the CSV and the drop schedule (booth, service, VLAN, closet, drop numbers, superseded and cancelled orders): no differences.
- Counted the drop schedule: 266 unique numbers, made up of 224 devices, 34 spares and 8 loan access points. Spares per space and per hall closet follow the standard.
- Checked subnet sizes, alignment, gateways, dynamic ranges, reserved addresses and the 11 public addresses against NS-014 and the register: no overlaps or undersized subnets.
- Checked closet copper ports, PoE, fiber ports and loan stock against the inventory: the 7-port shortage at TR-1W and the 35 W shortage at TR-2S are right, and the remedies work.
- Traced the workbook formulas and filters: ranges are correct, no error values, and the filter covers the full drop schedule.
- Compared the Palisade and Harrow Point requirements with the workbook: all covered except the Harrow Point round-trip delay limit.
- Viewed the rendered pages: no cut-off, overlapping or unreadable content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design figures from the 2026 export after growth (x1.10 devices, x1.20 Mbps): general session 1.562 devices/person, 0.288 down / 0.072 up Mbps per device; exhibit hall 1.298, 0.24/0.06; public area 0.99, 0.42/0.084; meeting room 1.804, 0.372/0.096. Measured: 1.42, 1.18, 0.90, 1.64 devices; 0.24/0.06, 0.20/0.05, 0.35/0.07, 0.31/0.08 Mbps.
   - The work **agrees**
2. Loan access points: 8 in all (10 available). Capitol Ballroom 1,780 people = 2,781 devices = 26 needed, 22 installed, 4 on loan; Rooms 203, 206, 207 and 208 need 3 each, have 2, so 1 on loan each. All other spaces are covered, including Potomac Hall (21 needed, 22 installed).
   - The work **agrees**
3. Drop schedule: 224 device/order drops + 34 spares + 8 loan APs = 266 lines. Totals by space with spares and APs: Ballroom 26, Concourse 40, exam rooms 209/210 84, Hall TR-1E 25, Hall TR-1W 35, L2 Foyer 3, Rooms 201-208 3/2/4/3/3/4/3/3, Room 301 2, 302 7, 305 10, 306 9. Only the 52 Confirmed exhibitor orders count (44 wired orders with 50 drops, 8 Wi-Fi only).
   - The work **agrees**
4. Internet to reserve (larger direction / 0.80, up to next 50): Tue 9 Feb 1,350 Mbps (load 1,064.6 down); Wed 10 Feb 2,050 (1,637.6); Thu 11 Feb 2,000 (1,570.7); Fri 12 Feb 950 (750.3). Remaining pool is 2,050, 1,800, 2,150 and 2,150, so only Wednesday falls short, by 250 Mbps. Peak Wi-Fi Wednesday is 1,025.6 down at 08:30.
   - The work **agrees**
5. Remedy for Wednesday: one 500 Mbps carrier increase, ordered at least 45 days ahead, i.e. by 27 December 2026 (a Sunday, so in practice 23-24 December), after Ms. Hunter's written acceptance; or an accepted per-device speed limit on attendee Wi-Fi on Wednesday. NDI and Dante traffic stays in the building and is not counted.
   - The work **agrees**
6. Closets: TR-1W needs 35 copper ports with 28 free, short by 7, so a loan 24-port switch. TR-2S needs 90 W PoE for 3 loan APs with 55 W free, so at least 2 injectors (or a loan switch). Other closets pass: TR-1E 25 of 35, TR-2N 18 of 30, TR-2S 10 of 14, TR-3 28 of 30.
   - The work **agrees**
7. Loan switches: Concourse 1 x 48-port; exam room 2 x 48-port (84 drops); Ballroom 2 switches (2 x 24-port is natural) so encoders A and B are on different switches; TR-1W 1 x 24-port. That is 3 x 48 and 3 x 24 against 4 and 4 available; 12 fiber patches of 20 available. SFP+ uplinks fit: TR-1C 6 of 8 free, TR-2S 4 of 6, TR-1W 2 of 4.
   - The work **agrees**
8. Addressing: attendee pool 2,505 badged x 1.804 x 1.25 = 5,649 addresses = three /21 subnets. Exam 76 devices = /25; media at least /26 (40 usable static addresses); staff Wi-Fi 49 devices = /25; registration /26; shared exhibitors 70 devices = /25; exhibitor Wi-Fi 27 devices = /26; payments and audio own /28s; 11 dedicated exhibitor segments, /28 each except booth 417 (12 devices) at /27. All from VLAN 620-679 and 10.72.64.0/18. 11 public addresses, from 198.51.100.139-.158.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
