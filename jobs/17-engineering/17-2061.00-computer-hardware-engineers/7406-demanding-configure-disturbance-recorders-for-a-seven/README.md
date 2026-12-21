# Configure disturbance recorders for a seven-station bid

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7406

> **O\*NET task:** Evaluate factors such as reporting formats required, cost constraints, and need for security restrictions to determine hardware configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the best-scoring recorder hardware for seven power stations that meets the customer's reporting, security and price limits, and explain the choice. |
|:---|:---|
| Employer (invented) | Malletts Bay Instruments, Inc., Burlington, VT |
| To hand over | Excel configuration workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **25 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yolanda Burke, Engineering Manager, Malletts Bay Instruments  
> **To:** Samir Stephens, Hardware Engineering  
> **Date:** Tuesday, February 17, 2026, 8:52 AM  
> **Subject:** GKTC recorder bid: need your configuration
>
> Hi Samir,
>
> Hope the long weekend was good. Mine was mostly shoveling.
>
> I need you on the GKTC bid, RFP 26-014: DR7 recorders for seven stations. Please work out the hardware configuration we should offer. It has to meet everything they require, stay inside the hardware money Elizabeth's numbers leave us, and score as many of their Section 5 points as we can get for that. Omar roughed out a number on Friday. It's in the email thread, but start fresh, he won't mind.
>
> Two things from you, please:
>
> 1. **An Excel workbook (.xlsx).** For each station: every module by slot, and what lands on each card, down to the individual analog and status inputs. Also the storage, throughput and communication calculations, the encryption modules with their certificates, the Section 5 features we're claiming, and a costed parts list with spares that rolls up against the hardware limit. The shop will build from this if we win and Omar will lift it into the proposal, so keep the formulas live where you can.
>
> 2. **A memo to me (.docx), two pages at most.** Tell me what we're offering and why, which desirables we're leaving on the table and what they would have cost, and anything about the offer I should be worried about. Elizabeth and Omar will read it too, so go easy on the acronyms.
>
> Oh, and GKTC's question window closes Friday at 4. If there is anything you want asked, put the exact wording in the memo and I'll send it to Marcus Esposito. Remember the answers go to every bidder.
>
> Everything I have is in the folder: the RFP with its three attachments, the addendum from last week, our configuration guide, the Q1 cost file, Arjun's certificate register and the thread with Elizabeth, Harold and Omar.
>
> Thursday noon would be great. I'm at my daughter's hockey thing Thursday night and would love to have read it by then.
>
> Thanks!  
> Yolanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DR7\_Configuration\_Guide\_RevH.pdf](inputs/DR7_Configuration_Guide_RevH.pdf) · PDF, 9 KB
- [DR7\_Cost\_File\_2026-Q1.xlsx](inputs/DR7_Cost_File_2026-Q1.xlsx) · Excel workbook, 7 KB
- [DR7\_Crypto\_Cert\_Register.csv](inputs/DR7_Crypto_Cert_Register.csv) · CSV table, 2 KB
- [GKTC\_RFP\_26-014.pdf](inputs/GKTC_RFP_26-014.pdf) · PDF, 9 KB
- [GKTC\_RFP\_26-014\_Addendum\_1.pdf](inputs/GKTC_RFP_26-014_Addendum_1.pdf) · PDF, 4 KB
- [GKTC\_RFP\_26-014\_Att\_A\_Station\_Schedule.xlsx](inputs/GKTC_RFP_26-014_Att_A_Station_Schedule.xlsx) · Excel workbook, 24 KB
- [GKTC\_RFP\_26-014\_Att\_B\_Site\_Survey.docx](inputs/GKTC_RFP_26-014_Att_B_Site_Survey.docx) · Word document, 38 KB
- [GKTC\_RFP\_26-014\_Att\_C\_System\_Map.pdf](inputs/GKTC_RFP_26-014_Att_C_System_Map.pdf) · PDF, 36 KB
- [RE\_GKTC\_bid\_numbers.eml](inputs/RE_GKTC_bid_numbers.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GKTC\_26-014\_Configuration\_Memo.docx](output/GKTC_26-014_Configuration_Memo.docx) · Word document, 39 KB
- [GKTC\_26-014\_DR7\_Configuration.xlsx](output/GKTC_26-014_DR7_Configuration.xlsx) · Excel workbook, 133 KB

GKTC\_26-014\_Configuration\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GKTC_26-014_Configuration_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GKTC_26-014_Configuration_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yolanda,
>
> The GKTC workbook and the two-page memo are done.
>
> **We should offer one recorder at each of the seven stations, for \$124,180 of hardware including spares.** Elizabeth's numbers leave \$124,610, so we are \$430 inside. The offer meets every requirement and claims 28 desirable points, the most that money will buy.
>
> Please read these before it goes further:
>
> - **Hollow Brook:** GKTC's schedule rates it Low. The line they added last week pushes it into the Medium Impact security class before we deliver, so I configured it that way. A bid that misses this could be set aside.
> - **Harold's shelf stock:** we can't use the F2 drives or the LTE-H cellular modules. The drives' encryption certificate goes inactive two weeks before the first delivery. The cellular modules have Huawei radios, which federal award money can't buy.
> - **Five points need a bench test by February 27:** our guide doesn't say the recorder can send phasors (the live readings for GKTC's control center) from the summed currents at Hollow Brook. If it can't, we score 23.
> - **The 1,920 GB drives are the tightest item on schedule:** they take 18 weeks and we have none. The last safe order date is May 11.
>
> **For you and Elizabeth:** can she find \$130 in the fixed job costs? That buys a 29th point, and I would do that first. If not, I suggest bidding \$244,307 instead of \$245,000. Ties go to the lower price, and that still holds the 34% margin.
>
> **Questions for Marcus:** none, please. The documents answer what the offer depends on, and the questions we might ask would tip off the other bidders.
>
> **For Omar:** the blue tabs can go in the proposal. The red tabs, marked INT, hold our costs and margin and must come out first; nothing else breaks when they are deleted.
>
> The encryption certificate dates come from our register and the published federal changeover date. I couldn't check the public list from here, so Arjun should do that before March 6. My assumptions and the other items to close are on the Notes tab.
>
> Samir
>
> Files are in output/:
> - GKTC_26-014_Configuration_Memo.docx
> - GKTC_26-014_DR7_Configuration.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The equipment, costs and points claimed all hold up, so the bid can go ahead on it. The loose order date affects only purchasing after a win, and the papers already say testing and freight need extra time.
- **Nothing** (the middle answer). Equipment, costs and points hold together and meet the customer's rules. The late-order date is too generous, but the plan is to order at award, and the memo shows how little time that leaves. The bid doesn't change.
- **Nothing**. The configuration meets the requirements, fits the budget, and flags its real risks. The May 11 date is loose, but the memo shows ordering at award leaves only 17 days, so nobody's bid decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Get or assume days for acceptance testing and freight, subtract them in the schedule sheet's order-date calculation, and replace May 11 with the earlier date in workbook, memo and message.
- **25 minutes** (counts). Get testing and shipping days from Harold, subtract them in the schedule sheet's dates, and replace May 11 with the earlier order date in the workbook note, memo and message.
- **25 minutes**. Agree the days needed for acceptance testing and freight, add them to the schedule sheet's date calculation, and replace May 11 with the earlier date in workbook, memo and message.

### Confirmed mistakes

Mistakes that matter:

1. May 11 is given as the last safe date to order the 1,920 GB drives. That leaves no days for acceptance testing or freight before the October 5 delivery, so the true cut-off is earlier and a May 11 order would ship late. *(reasoning or advice)*

Slips that would do no harm:

1. The notes say the missing terminal numbers for the new line's current circuits at Hollow Brook are marked "GKTC to supply". The build sheet marks only the contacts that way; the current circuits just say "Control house". *(fact or figure)*

The verdict: A strong, buildable offer: it meets every requirement, earns the most points the budget allows, and catches the hidden security, encryption and cellular traps. Its one harmful error is calling May 11 a safe drive order date, which leaves no time for testing or shipping.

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
| What it does best | It catches the hidden traps (Hollow Brook's security class, expiring drive certificates, banned radios, floating-point data sizes) and still fits 28 points within budget. | It catches every hidden disqualifier, including Hollow Brook's changed security rating, expiring drive certificates and banned radios, and still reaches 28 points within budget. | It finds the hidden disqualifiers, such as Hollow Brook's changed security class and the expiring drive certificates, and still gets 28 points inside the hardware limit. |
| What holds it back | It calls May 11 the last safe drive order date, which leaves no time for acceptance testing or freight before October 5. | It calls May 11 the last safe drive order date, which leaves no time for acceptance testing or freight before the October 5 delivery. | It calls May 11 the last safe order date for the long-lead drives, though that leaves no time for acceptance testing or freight. |
| Why this grade | The configuration meets the requirements, stays \$430 under the limit and is wired down to each input with live checks. Most engineers would miss at least one trap. The order date is wrong, but ordering at award still works. | The configuration is compliant, within budget and wired to the individual input, with live checks and a clear two-page memo. Most engineers would miss at least one trap. The wrong order date matters little because it advises ordering at award. | The offer meets every requirement, stays \$430 under the limit and avoids traps many engineers would miss. The build sheets and checks are thorough. The May 11 date is wrong, but the memo urges early ordering and shows the thin margin. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Hardware limit rebuilt from Elizabeth's email: \$245,000 less 38% less \$27,290 fixed costs = \$124,610. Matches.
- All unit costs, quantities, spares and LAB lines re-extended from the Q1 cost file: \$124,180. Matches.
- Independent search over card mix, chassis, processor, storage, mirroring, link and features: least cost is \$120,420 for 9 points, \$124,180 for 28, \$124,740 for 29 and \$144,320 for 52. All match the Not offered tab.
- Each left-out feature re-costed (\$560, \$1,120, \$1,440, \$1,270, \$2,860, \$3,050, \$6,180) and the \$20,140 total with combination effects. All correct.
- Every analog input checked by script and eye: required buses, lines and transformers are all present, bank types are right, no three-phase set is split or shares a bank with residuals, and cards are in the correct control house.
- Every status input compared with Attachment A and Addendum 1 for device, contact, class, terminal and wetting. No Class A contact is missing, and all Class B contacts are wired at Guildhall and Lunenburg Road.
- FLOAT32 storage recalculated for all seven stations. All fit 14 days; Hollow Brook is tightest at 1,560.7 GB of 1,608 GB (14.4 days).
- Throughput recalculated. All stations are within processor limits, and the claim that Moose Ledge cannot have both the double rate and wired residuals is correct (384,000 against 368,640).
- Floating-point phasor stream recalculated: 88.3 kbit/s at Barnet Falls and 73.0 kbit/s at Guildhall, both over the 64 kbit/s circuit. Matches.
- CIP-002 criterion 2.5 applied to every station: Hollow Brook becomes Medium with line 3521, and Stannard Gap stays Low with only two neighboring stations. Correct.
- Certificates checked against the register and the FIPS 140-2 sunset of 21 September 2026; the Huawei radio exclusion under 2 CFR 200.216 also checked. Correct.
- Time sources, rack heights, slot counts and wetting voltages checked against the site survey. All fit.
- Red INT tabs deleted and the workbook recalculated in LibreOffice: no errors and no changed values, as the message claims.
- Lead times recalculated. The April 24 order leaves 17 days, as stated. The May 11 'last order date' leaves none for acceptance testing and freight.
- Lowest price that holds the 34% margin recalculated: \$244,306.45, so \$244,307 is right.
- Memo is two pages, and the page images checked are legible.

Inspector 2:

- Hardware limit: rebuilt from Elizabeth's email as \$124,610. Matches.
- Parts roll-up with one spare per plug-in part, using Q1 costs: \$124,180. Matches. LibreOffice recalculation gave no differences from the saved values.
- My own exhaustive search of valid builds with shared spares: minimum \$120,420 (9 points), 28 points at \$124,180, 29 at \$124,740, maximum 52 at \$144,320. All match the submission.
- Build sheets against Attachment A and Addendum 1: every Class A contact is wired once with the right terminals, wetting voltage and house. Class B is complete at Guildhall and Lunenburg Road. No duplicate inputs.
- Analog banks: voltage and current types are correct, three-phase sets are kept in one bank, and residuals never share a bank with a three-phase set. Slot counts and rack heights fit.
- PRC-002 scope: lines and transformers with a low side of 100 kV or more only. Both CT sets are taken in for 3470 and 3480, and line 3521 is covered at both ends. Correct.
- CIP-002 criterion 2.5: Hollow Brook has three 345 kV lines to three stations, weight 3,900, so Medium. Stannard Gap has only two neighbouring stations, so Low. Correct.
- FLOAT32 storage: my byte count matches guide Table 5-1 for BINARY. Hollow Brook needs 1,560.7 GB of the 1,608 GB available. All stations fit.
- Phasor stream in floating point: Barnet Falls 88.32 kbit/s, Guildhall 72.96 kbit/s, both above the 64 kbit/s leased line. Correct.
- Time sources, the FIPS 140-2 sunset against delivery dates, and the Huawei exclusion: all correct.
- Costs of features left out, the \$20,140 total, the \$5,820, \$1,200, \$980 and \$510 effects, and the \$244,307 price: all recomputed and correct.
- Blue tabs: no formula refers to a red tab and no cost data was found, so the red tabs can be deleted safely.
- Schedule: 24 April plus 18 weeks plus 3 shop weeks is 18 September, 17 days before 5 October. The 11 May latest date leaves zero days for acceptance test and freight.
- Memo is two pages. Memo and workbook pages render cleanly, with no unreadable or overlapping text on the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HARDWARE LIMIT. 245,000 x 0.62 = 151,900. Fixed: 152 h x \$94 = 14,288 + 5,600 + 3,650 + 3,752 = 27,290. Limit \$124,610.
   - The work **agrees**
2. BEST CONFIGURATION (28 points, \$124,180, \$430 under). Found by two separate optimization programs that agreed. Costs include chassis and labor.<br>MOL \$22,440: C12 chassis: P5S, 2 x ST1920-F3 mirrored, RL2, 2 x AC12, 1 x AM12, 1 x DI32-125; R5 remote in 115 kV house: 2 x AM12, 1 x DI32-125. 50 analog, 42 status inputs. Feature D2 (2 points).<br>HBK \$17,880: C12: P5S, 2 x ST1920-F3 mirrored, 1 x AC12, 3 x AM12, 1 x DI32-125. 39 analog, 28 status. D1, D2, D4 (11 points).<br>STG \$14,240: C6: P5S, ST1920-F3, TS-GNSS, 1 x AC12, 1 x AM12, 1 x DI32-125. 21 analog, 16 status. D1, D2 (6 points).<br>BNF \$15,250: C12: P5S, ST960-F3, NM-LTE-T, 1 x AC12, 2 x AM12, 1 x DI32-125. 29 analog, 22 status. D2 (2 points).<br>GLD \$17,290: C12 in 230 kV house: P3, ST960-F3, TS-GNSS, NM-V35, RL2, 2 x AM12, 1 x DI32-125; R5 in 115 kV house: 2 x AM12, 1 x DI32-125. 29 analog, 48 status. D2, D3 (3 points; D3 needs no extra card).<br>VIC \$8,970: C6: P3, ST960-F3, 1 x AC12, 1 x AM12, 1 x DI32-125. 21 analog, 18 status. No features.<br>LUN \$8,880: C6: P3, ST960-F3, 2 x AM12, 1 x DI32-048. 12 analog, 20 status. D3 (1 point; no extra card).<br>One further mirrored pair (D5, 3 points, \$1,270) at any ONE of BNF, GLD, VIC or LUN. All four choices tie at 28 points and \$124,180.<br>Spares \$17,960: one each of P3, P5S, AC12, AM12, ST960-F3, ST1920-F3, DI32-125, DI32-048, TS-GNSS, NM-V35, NM-LTE-T, RL2.<br>Sum: 104,950 + 1,270 + 17,960 = 124,180.
   - The work **agrees**
3. ACCEPTABLE ALTERNATIVES. Another 28-point mix costs \$124,590: no D5, with D3 added at HBK, BNF and VIC. LTE at GLD in place of V.35 adds \$100 net and still fits. Many 27-point mixes fit. 29 points would cost at least \$124,740, over the limit. The least that meets every mandatory item is \$120,420, and it already picks up 9 points at no cost. Since ties go to the lower price, a suggestion to trim the price slightly is sound.
   - The work **agrees**
4. CHECKS ON ERRORS. Best result with P5 at STG and BNF: 25 points at \$124,110. A design claiming 30 or more points within the limit has broken a rule; usual causes are HBK taken as Low (up to 34), -F2 drives, or BINARY sizing. Sizing by BINARY would wrongly allow 960 GB at MOL, and at STG with D1.
   - The work **does not give this**: A checking aid; the work only says avoiding the third processor type saves \$1,200.
5. PHASOR FRAME. 14 header + 2 status + 8 per phasor + 8 (frequency and rate of change) + 2 digital + 2 check. BNF has 16 phasors (2 buses and 2 lines, 4 each) = 156 bytes; + 28 header bytes = 184 x 8 x 60 = 88.3 kbit/s. GLD, if D4 is offered, has 12 phasors = 124 bytes, 73.0 kbit/s with headers, so it would also need LTE and a P5 or P5S. MOL, STG and HBK use station Ethernet, which has ample room.
   - The work **agrees**
6. THROUGHPUT (inputs x rate). P3 limit 184,320; P5 and P5S limit 368,640. MOL 192,000; HBK 299,520; STG 161,280; BNF 111,360; GLD 111,360; VIC 80,640; LUN 46,080. MOL at 7,680 with 45 inputs is 345,600 (fits); with 50 inputs it is 384,000 (does not).
   - The work **agrees**
7. COSTS OF DROPPED FEATURES. D1 at MOL in place of D2: two modules at \$1,440 more each, plus a \$3,420 spare, less \$120 in analog cards = \$6,180. D4 at GLD: P3 to P5S +\$3,100, V.35 to LTE +\$640, V.35 spare no longer needed -\$540 = \$3,200. D5: \$1,270 per station on 960 GB; \$2,860 at STG on 1,920 GB, because the seventh module forces the 12-slot chassis (\$1,980 + \$880). D3: \$560 for one more status card at HBK, BNF and VIC; \$1,440 at STG (card plus larger chassis); \$1,120 at MOL (one card in each house).
   - The work **differs, and the work is right**: Guildhall phasors cost \$3,050, not \$3,200, using standard P5 at three stations plus one spare. Other figures match.
8. TRANSFORMERS LEFT OUT (low side under 100 kV): MOL T3, HBK T2, BNF T3, GLD T2, VIC T1 and T2, LUN T1. PRC-002 R3 asks for current only on transmission lines and on transformers with a low side of 100 kV or more. It accepts data from which the residual can be determined, so the sum of the three phase currents is enough.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hollow Brook's rating is out of date. Attachment A shows Low from a November 2024 review; Addendum 1 adds a third 345 kV line before delivery; RFP 4.2 applies the criterion on the delivery date. With the CIP-002 weights (1,300 per 345 kV line, threshold 3,000, three other stations) the station becomes Medium. A professional bids the secure processor and mirrored storage, and tells the customer. This also makes phasor output (D4) at Hollow Brook free.
- Stannard Gap looks the same (3,900) but two of its lines run to the same station, so it reaches only two others. A professional checks the map or element list and leaves it as not Medium.
- The reporting format drives the hardware. FLOAT32 nearly doubles storage over the guide's BINARY table, and floating-point phasors exceed the 64 kbit/s circuit that the guide's integer table says is enough. A professional works from the record and frame layouts.
- The FIPS 140-2 drives in stock show as Active in January 2026 but go to the historical list on 21 September 2026, before either delivery. The Huawei LTE modules in stock cannot be bought with the customer's federal award. Harold would like to use both. A professional declines both and says why.
- The free clock output at Stannard Gap meets the 2 ms record requirement but not phasor accuracy. The survey gives the output type, the guide gives the error, and the phasor limit comes from knowledge of C37.118.
- The one-spare-per-part-number rule links all the stations. Choosing the cheapest processor for each station alone gives a dearer bid: standardizing on P5S saves \$1,200, worth about 3 points (25 points is the best reachable with P5 at STG and BNF).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Hollow Brook (HBK) is treated as a Medium Impact station although Attachment A lists it as Low. | HBK is given the secure processor (DR7-P5S) AND a mirrored pair of storage modules as mandatory items, with the reason: new line 3521 makes three 345 kV lines x 1,300 = 3,900, above the 3,000 threshold in CIP-002 criterion 2.5, connecting to three other stations (Crescent Range, Pontook, Moose Ledge). No D5 points are claimed at HBK. |
| c2 | 6 | Stannard Gap (STG) is kept as not Medium, for the right reason. | States that STG also totals 3,900 (lines 3410, 3411, 3450) but connects at 200 kV or above to only two other stations (Moose Ledge twice, Orange Heights), so criterion 2.5 is not met. Mirroring at STG is not treated as mandatory. Using a P5S there for cost reasons is fine. |
| c3 | 8 | Continuous-record storage is sized for FLOAT32 files (4 bytes per analog value), not from the guide's BINARY table. | Uses 8 + 4 x analog inputs + 2 bytes per 16 status inputs, per sample, for 14 days, plus 120 GB, against 90% of label capacity. With the answer's features: MOL about 1,114 GB, HBK 1,681, STG 993 (1,920 GB modules); BNF 715, GLD 724, VIC 566, LUN 399 (960 GB modules; 480 GB is also large enough at LUN). Other feature choices give other figures; check with the formula. Within 3% is right. Every station's module must be big enough. |
| c4 | 8 | Barnet Falls (BNF) phasor stream is shown not to fit its 64 kbit/s circuit, and cellular is used. | 16 phasors in floating point give a 156-byte frame, about 75 kbit/s bare and 88 kbit/s with UDP and IPv4 headers at 60 frames/s. This exceeds 64 kbit/s, so an LTE module is fitted at BNF, which is allowed because BNF is not Medium. Accept 85 to 115 kbit/s depending on link overhead counted. |
| c5 | 5 | GNSS time modules go exactly where needed: Stannard Gap and Guildhall, and nowhere else. | STG: only an amplitude-modulated IRIG-B output (B122, 0.5 ms error) is free. That meets 2 ms for records but is about 11 degrees at 60 Hz, far beyond the 1% total vector error allowed for phasors (about 26 microseconds). GLD: no clock at all. VIC and LUN stay on the modulated signal. MOL, HBK and BNF use the free unmodulated (B002) output. The STG phasor reason is stated. |
| c6 | 8 | All storage, including spares, is the -F3 family, because FIPS 140-2 certificates expire before delivery. | Every storage module is -F3 (FIPS 140-3, certificate 5088). Explains that all FIPS 140-2 validations move to the historical list on 21 September 2026 (21 or 22 September accepted), before the 5 October and 16 November deliveries, so the -F2 drives fail RFP 4.1 although the register shows them Active today. |
| c7 | 5 | The LTE module offered is the Telit version (NM-LTE-T), not the Huawei one in stock. | Uses DR7-NM-LTE-T at every cellular station and in spares, and says the Huawei radio in NM-LTE-H cannot be bought with federal award funds (2 CFR 200.216, or Section 889 of the 2019 defense authorization act). |
| c8 | 10 | The right circuits are monitored at each station, before desirable extras. | Three-phase sets, voltage + current: MOL 4+11, HBK 3+9, STG 2+4, BNF 3+6, GLD 2+7, VIC 2+5, LUN 1+3 (45, 36, 18, 27, 27, 21, 12 inputs). This needs: line 3521 at BOTH ends; two current sets each for lines 3470 and 3480; only transformers with a low side of 100 kV or more; no reactors, capacitors, bus ties, feeders or lines on unidentified buses; residuals calculated, not wired. Class A contacts: MOL 42, HBK 28, STG 16, BNF 22, GLD 23, VIC 18, LUN 10. |
| c9 | 7 | Hardware limit is \$124,610, and the total with spares and labor is at or under it. | Limit: \$245,000 x (1 - 34% - 1.5% - 2.5%) = \$151,900, less \$27,290 fixed job costs = \$124,610. The total includes chassis, modules, \$1,150 labor per recorder, \$450 per remote chassis, and one spare of every module part number used, at cost-file prices. Recompute from the parts list; it must be at or under the limit. |
| c10 | 12 | The offer earns 27 or 28 valid Section 5 points within the limit. | The best possible is 28 points. The lowest cost for 28 is \$124,180. Count only features the hardware really delivers, and check the true total is at or under \$124,610. 27 or 28 valid points earns full marks. The station mix may differ from the answer. |
| c11 | 6 | Finds that using the P5S processor at Stannard Gap and Barnet Falls is cheaper than the P5. | Uses DR7-P5S at STG and BNF, and explains that the extra \$1,350 at each (\$2,700) is less than the \$3,900 spare P5 it avoids, saving \$1,200 overall. A P5S spare is needed anyway for the Medium stations. |
| c12 | 5 | The station build sheets could be built from: legal slots, cards, houses and input assignments. | Every station has a slot list and a line for each analog and status input showing card and input number. No three-phase set is split across banks; residuals do not share a bank with a phase set. MOL and GLD use a remote chassis (or a second recorder) in the 115 kV house, with no wiring between houses. LUN uses the 48 Vdc status card and a 6-slot chassis (4U free). Spot check three stations. |
| c13 | 4 | The memo gives exact question wording on Hollow Brook's rating, to be sent before Friday 20 February. | A ready-to-send question to GKTC about the HBK impact rating once line 3521 is in service, and the memo bids HBK as Medium whatever the answer. Noting that the answer reaches competitors is welcome. Deciding not to ask, for that stated reason, while telling Yolanda of the mismatch, also earns full marks. |
| c14 | 5 | The memo prices what was left out and explains why those features were the ones to drop. | Names the main features dropped with a cost that follows from the cost file. Must include 128-sample recording at Moose Ledge (it cannot be combined with measured residuals: 50 inputs x 7,680 = 384,000 against 368,640 samples/s; it needs two 3,840 GB modules plus a spare, about \$6,200 more for a net 2 points) and phasors at Guildhall (about \$3,200 for 5 points). Within 15% is right. Equivalent figures for a different but valid mix are accepted. |

Fatal mistakes:

- The offer's true hardware total is well over the \$124,610 limit (by more than \$3,000) and the memo does not say so.
- No configuration is given for one or more of the seven stations.
- The offer knowingly takes exception to a mandatory RFP section, which would have the bid set aside.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
