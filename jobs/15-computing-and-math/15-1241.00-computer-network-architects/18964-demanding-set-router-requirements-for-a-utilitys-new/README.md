# Set router requirements for a utility's new network

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18964

> **O\*NET task:** Determine specific network hardware or software requirements, such as platforms, interfaces, bandwidths, or routine schemas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what routers, optics, line rates, protection-channel settings and traffic handling fourteen utility sites need for a new packet network, and explain the decisions to the director. |
|:---|:---|
| Employer (invented) | Neponset Electric & Gas Company, Boston, MA |
| To hand over | Excel requirements workbook and Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 48) |
| Left for a person after the AI | **35 minutes**, so 98.6% of a person's time is saved (three judges: 30 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Neponset Electric & Gas Company**  
> **MEMO**
>
> **To:** Telecommunications Engineering, WAN requirements lead  
> **From:** Judith Cooper, Director, Telecommunications Engineering  
> **Cc:** Gabriel Lee (Procurement), Ethan Harris (Protection Engineering)  
> **Date:** Tuesday, July 14, 2026  
> **Re:** South Ring packet WAN: what each site needs
>
> Between two meetings, so this is short.
>
> Baystate Telephone is shutting down our leased circuits and the SONET ring goes with them. The South Ring moves to packet routers: twelve substations, the SOC and the BCC. Before Gabriel can release anything under the Calder agreement I need the requirements settled, site by site. The release closes Monday, July 20. I need your package by noon Friday.
>
> Two things please.
>
> **1. An Excel workbook (.xlsx)** that Gabriel can release from and Ethan can check. It should have:
>
> - every router: site, chassis, cards, power supply and which DC source feeds it, optics, software release and licenses
> - every fiber span: line rate, optic, loss budget, and the load it carries in the worst failure
> - every protection channel: the route, circuit emulation settings, calculated delay against Ethan's limit
> - how each class of traffic is to be routed or forwarded, and where timing comes from
>
> Show the working. Ethan will go through it line by line.
>
> **2. A Word memo (.docx) to me, three pages at most.** Tell me what we need, what I have to approve, and anything Ethan, Danielle, Tyrone or Otis has to do or live with. I sign this one and I'll be asked about it, so give me the reasons in plain terms.
>
> Brittany Jackson in Finance is carrying sixteen routers: one per substation, two at each control center. Give me the number she should carry.
>
> No prices. No installation plan. The configuration team takes it from here once I sign. Security has its own package.
>
> Everything we have is in the folder: circuit inventory, Ethan's channel schedule, Nathan Estrada's fiber records, Otis Gilbert's station data, our standard TES-210, the Calder catalog, the traffic survey, the notes from Danielle Dunn and Tyrone Turner, the Baystate notice and the ring drawing. I'm in rate case prep all week and won't be answering email. If you have to assume something, say so and keep going.
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_TDM\_circuit\_inventory.xlsx](inputs/01_TDM_circuit_inventory.xlsx) · Excel workbook, 13 KB
- [02\_Protection\_channel\_schedule\_PE-0417\_RevC.pdf](inputs/02_Protection_channel_schedule_PE-0417_RevC.pdf) · PDF, 6 KB
- [03\_Fiber\_span\_records.xlsx](inputs/03_Fiber_span_records.xlsx) · Excel workbook, 13 KB
- [04\_Station\_telecom\_data.xlsx](inputs/04_Station_telecom_data.xlsx) · Excel workbook, 11 KB
- [05\_TES-210\_Packet\_WAN\_requirements\_standard.docx](inputs/05_TES-210_Packet_WAN_requirements_standard.docx) · Word document, 40 KB
- [06\_Calder\_SR\_framework\_catalog.pdf](inputs/06_Calder_SR_framework_catalog.pdf) · PDF, 8 KB
- [07\_Traffic\_survey\_2026-05.xlsx](inputs/07_Traffic_survey_2026-05.xlsx) · Excel workbook, 9 KB
- [08\_Dunn\_camera\_system\_network\_needs.eml](inputs/08_Dunn_camera_system_network_needs.eml) · email, 2 KB
- [09\_Turner\_EMS\_and\_replication.eml](inputs/09_Turner_EMS_and_replication.eml) · email, 1 KB
- [10\_Baystate\_Telephone\_notice\_2026-TDM-1187.pdf](inputs/10_Baystate_Telephone_notice_2026-TDM-1187.pdf) · PDF, 3 KB
- [11\_South\_Ring\_schematic\_TE-SR-001.pdf](inputs/11_South_Ring_schematic_TE-SR-001.pdf) · PDF, 25 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [South\_Ring\_WAN\_memo.docx](output/South_Ring_WAN_memo.docx) · Word document, 161 KB
- [South\_Ring\_WAN\_requirements.xlsx](output/South_Ring_WAN_requirements.xlsx) · Excel workbook, 416 KB

South\_Ring\_WAN\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="South_Ring_WAN_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="South_Ring_WAN_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The workbook for Gabriel and Ethan and your three-page memo are done. **Brittany should carry 21 routers, not sixteen.** The five stations rated as bulk power system (BPS) need two each, so one fault can't take both relay groups off a 345 kV line.
>
> Your signature on the memo approves four things:
> 1. **The release:** 21 routers and their parts. No spares are included.
> 2. **An exception to TES-210:** the two spans at Iyannough run at 1G in a 10G ring. No 10G optic in the Calder agreement works on either one. In the worst failure they fill to 58% and 54%, against a 60% limit.
> 3. **Calder Release 9.2 instead of the long-term 9.1:** six of the 18 relay channels miss their delay limit on 9.1. Gabriel must name 9.2 on the order, or Calder ships 9.1.
> 4. **Our MW-2 radio as a relay path into Monponsett:** both fiber spans there hang on the same towers for 4.2 km.
>
> With that design, all 18 relay channels meet Ethan's limits. None of the 62 single failures I checked takes both relay groups off a 345 kV line.
>
> Three people should hear from you before Monday:
> - **Ethan:** NPCC Directory #4 wasn't in the folder, so I used the usual reading of it. If he reads it differently or objects to the radio, the order could change. His compliance review isn't until October.
> - **Danielle:** her Phase 2 cameras do not fit. If a shared tower fails, Monponsett's cameras stop recording, and Legal should know that.
> - **Tyrone:** I guaranteed replication 120 Mbps each way, the lowest rate that passed his April test. He needs to agree to that in writing.
>
> Otis has to arrange 125 V feeds for ten of the routers. The memo lists the stations.
>
> Two smaller points:
> - **Metering:** three stations have working revenue metering circuits but no port on the agreed list. The routers have room, so the order doesn't change.
> - **FAIL marks in the workbook:** the few that remain are options I rejected or "what if" cases. The design itself passes every test.
>
> Files are in output/:
> - South_Ring_WAN_memo.docx
> - South_Ring_WAN_requirements.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The router count, parts list and relay checks are sound and ready to order from. But the memo Judith signs gives one guarantee that is untrue and glosses over a spare-port shortfall, both quick to correct.
  - Correct the memo's promise to Tyrone Turner: one dig-in at the duct shared by both fiber routes into the main control center stops data copying completely. (15 minutes)
  - Correct the claim that adding metering at Iyannough changes nothing: it uses the last spare port, so Judith must accept that or order a larger router. (15 minutes)
- **35 minutes** (counts). The design, parts list and relay calculations hold together and answer the request. But the director would sign two statements that are wrong, one about a guaranteed service and one that could change Monday's equipment order.
  - Correct the memo's promise to Tyrone Turner: one dig-in at the duct shared by both fiber routes into the main control center stops data copying completely. (10 minutes)
  - Correct the claim that adding metering never changes the order: Iyannough would need the larger router and another card, or an approved spare-port exception. Settle which before Monday's release. (25 minutes)
- **40 minutes**. The design, parts list and checks are sound and nearly ready to order from. But the director would be signing two statements that are untrue in particular cases, one of which could change a router.
  - Correct the memo's promise to Tyrone Turner: one dig-in at the main center's shared cable duct stops data copying completely, so the guaranteed rate does not hold then. (15 minutes)
  - Correct the claim that adding metering never changes the order: at Iyannough, either accept having no spare port or order the larger router, and say which. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo promises Tyrone Turner that data copying between the control centers never drops below 120 Mbps while both run. Both fiber routes into the main center share one buried duct, so a single dig-in stops it completely. The memo text never warns of this. *(fact or figure)*
2. The memo and message say missing metering connections can be added without changing the order. At Iyannough, the company's spare-port rule would then require a fifth card in a four-slot router, so that site would need the larger SR-308 and another Ethernet card. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook disagrees with itself on whether Monponsett's phone traffic uses the radio when both fiber routes fail. Two sheets include it; the load and path sheets leave it out. The radio has ample room either way. *(fact or figure)*

The verdict: The design is sound and well worked: 21 routers, with fiber, power, load and relay-delay checks that hold up. Before signing, correct two memo assurances: that replication never falls below 120 Mbps, and that adding metering at Iyannough would not change the order.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It reaches the right router count, 21, and proves with line-by-line working that no single failure takes both relay groups off a 345 kV line. | It finds the hidden traps, such as shared towers, the hot hut and relay delay, and proves the 21-router design with traceable working. | It catches the hidden constraints: shared towers at Monponsett, the hot Iyannough hut, delay limits needing Release 9.2, with every working shown. |
| What holds it back | The memo promises a replication floor without warning that one dig-in at the shared duct would cut the main control center off entirely. | The memo promises Tyrone a replication floor that one cut to the shared duct at the main control center would break. | The memo promises replication never falls below 120 Mbps without warning that one duct cut at the main control center stops it entirely. |
| Why this grade | The order is sound and fully worked, and the memo states plainly what to approve and who must act. The overstated data-copying promise and the Iyannough spare-port slip need a short correction, not a redesign. | The order, relay paths and router count hold up and can be checked line by line. Two memo statements, on replication and spare metering ports, need correcting, but most professionals would miss more than this. | The router count, parts list, relay delays and exceptions are sound and traceable, and the memo is ready to sign. The unflagged duct risk and the Iyannough spare-port slip need short corrections, not a redesign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Router count, chassis choice, cards and spares: rebuilt from the hand-off list, in-service circuits and TES-210 4.1 to 4.3. 21 routers, 16 SR-304 and 5 SR-308, and the release list quantities all agree.
- Optics: recalculated design loss and day-one overload for all 14 spans from the OTDR data. All choices and attenuators hold, including S8 and S9 at 1G.
- Power: recalculated the 48 V amp-hours and 125 V watts for each router. All agree; Satucket needs 110 Ah against 100.
- Protection delay: recalculated all 18 channels at 8 and 16 octets. All pass on 9.2 and six fail on 9.1, as stated.
- Group A/B separation: checked against the shared structures (ROW 9, WW-2), nodes and DC sources. No 345 kV line loses both groups.
- Span load: checked the S1-cut and S14-cut cases from the survey, 120 cameras at 6.0 Mbps and 120 Mbps replication. Got 582.8 on S9, 541.3 on S8 and 1,053 on S14, as stated.
- Workbook recalculated in LibreOffice: no changed values and no formula errors.
- Failure paths for duct bank WW-2: replication is shown as 'cut off', which contradicts the memo's promise to Turner.
- Metering gateway added at Iyannough under the 20% spare rule: five cards needed in a four-slot chassis.
- Memo: three pages, readable, with approvals, asks and assumptions present.

Inspector 2:

- Router count, chassis choice, cards and 20% spares rebuilt from the hand-off list, circuit inventory and TES-210: 21 routers (16 SR-304, 5 SR-308) and 148 ports agree for the ports listed
- Power: 48 V Ah figures and 125 V allowances checked for all 21 routers; all agree, including Satucket at 110 Ah needed against 100 Ah there
- Optical budgets, day-one receiver levels and room limits checked on all 14 spans against the OTDR and catalog data; all agree
- Span loads re-run independently with my own shortest-path model over about 45 failures: every worst case matches once the fixed protection channels are added (S9 582.8, S8 541.3, S1/S14 1,053 Mbps)
- All 18 relay channels: km, node counts, delay at 8 and 16 octets, and 80% limits checked; all agree, and the same six fail on Release 9.1
- A/B separation checked for ROW 9, duct bank WW-2, nodes and DC sources: no 345 kV line loses both groups
- Release list totals checked against the Routers and Optical ports sheets; they agree
- Metering ports added at the three stations and the TES-210 4.3 port rule re-run: Thatcher Street and Sampson Pond pass, Iyannough fails
- Memo statements compared with the workbook's failure cases: the replication statement fails for duct bank WW-2
- Memo is three pages and readable; no formula errors in the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROUTERS (21: 16 x SR-304, 5 x SR-308). 312 Ponkapoag: SR-304, 1xC94-4 + 1xEM-6 + 1xGE-8, 48 V plant; 326 Thatcher Street: SR-304, 1xC94-4 + 1xSER-8 + 2xGE-8, 48 V plant; 331 Satucket: SR-308, 1xC94-4 + 1xSER-8 + 1xEM-6 + 2xGE-8, 125 V Battery 1 (48 V string fails: 111 Ah needed, 100 Ah fitted); 352 Tihonet: SR-304, 1xSER-8 + 1xGE-8, 125 V Battery 1; 358 Iyannough: SR-304, 1xC94-4 + 1xSER-8 + 1xEM-6 + 1xGE-8, 48 V plant; 366 Silver Lake: SR-304, 1xC94-4 + 1xG703-4 + 2xGE-8, 125 V Battery 1; 371 Assinippi: SR-304, 1xG703-4 + 1xGE-8, 48 V plant; 318 Cobbs Corner node W (Group A): SR-304, 1xC94-4 + 1xGE-8, 48 V plant; 318 Cobbs Corner node E (Group B): SR-304, 1xC94-4 + 1xSER-8 + 1xGE-8, 125 V Battery 2; 340 Monponsett node 1 (Group B, both ring spans): SR-304, 1xC94-4 + 1xG703-4 + 1xGE-8, 125 V Battery 2; 340 Monponsett node 2 (Group A, radio): SR-304, 1xC94-4 + 1xEM-6 + 1xGE-8, 48 V plant; 347 Sampson Pond node W (Group B): SR-304, 1xG703-4 + 1xEM-6 + 1xGE-8, 125 V Battery 2; 347 Sampson Pond node E (Group A): SR-304, 1xC94-4 + 1xGE-8, 125 V Battery 1; 360 Manomet node W (Group A): SR-304, 1xC94-4 + 1xGE-8, 48 V plant; 360 Manomet node E (Group B): SR-304, 1xC94-4 + 1xG703-4 + 1xGE-8, 125 V Battery 2; 379 Whitmans Pond node N (Group B): SR-304, 1xC94-4 + 1xSER-8 + 1xGE-8, 125 V Battery 2; 379 Whitmans Pond node S (Group A): SR-304, 1xC94-4 + 1xEM-6 + 1xGE-8, 48 V converters or Battery 1; SOC node 1: SR-308, 1xSER-8 + 1xEM-6, 48 V A; SOC node 2: SR-308, 1xSER-8 + 1xEM-6, 48 V B; BCC node 1: SR-308, 1xSER-8 + 1xEM-6, 48 V A; BCC node 2: SR-308, 1xSER-8 + 1xEM-6, 48 V B. Layouts may differ slightly, since radio-dispatch, serial and Ethernet ports can sit on either router of a pair. All routers: two power modules, Release 9.2, L-TE and L-SYNC. Every 10G link between paired routers and every core hand-off uses 10G-SR. If Monponsett node 1 holds both ring spans, its two SFP+ ports are full and the link to node 2 uses an SFP port on the GE-8 card. PORT RULE: ports in use plus 20 percent, rounded up, per router. Legacy ports that stay: protection channels; RS-232 at 326, 331, 352 (two each, plus three at SOC and three at BCC); 4-wire E&M at 312, 331, 340, 347, 358, 379 (two each, plus six at SOC and six at BCC). T1, ringdown, metering, POTS and disconnected circuits need no port. SPANS. Design loss = worse strand OTDR + 1.0 dB connectors + 3.0 dB repair. Allowed: 10G-LR 6.2, 10G-ER 11.1, 10G-ZR 22.0 after its 2 dB penalty, 1G-ZX 23.0, 1G-EZX 32.0. Design loss before attenuators: S1 5.9 at 1550 (6.9 at 1310, so LR fails), S2 6.3 (7.5 at 1310), S3 6.5 (7.7 at 1310), S4 7.1, S5 8.3, S6 8.7, S7 9.3, S8 16.6, S9 24.8, S10 10.4, S11 5.9 at 1310 on LR, S12 8.4, S13 7.6, S14 13.1. Day-one overload check leaves out the 3 dB repair allowance: ER needs at least 5.0 dB of real loss (OTDR + 1.0), ZR at least 11.0. Hence 3 dB attenuators on S1, S2, S3, S4, S13 and S14. A 5 dB attenuator is also acceptable where the budget still closes. WORST-CASE LOADS, Mbps, toward the control center, with 6 Mbps per camera, 3 percent overhead and TDM at packet rate. Replication at 320: S1 1258, S2 1198, S3 1110, S4 1034, S5 975, S6 889, S7 805, S8 747, S9 685 (all with S14 cut); S10 680, S11 738, S12 1110, S13 1169, S14 1258 (all with S1 cut). Replication committed at 120: S1 1052, S2 992, S3 904, S4 828, S5 769, S6 683, S7 599, S8 541 (S14 cut); S9 579, S10 680, S11 738, S12 904, S13 963, S14 1052 (S1 cut). Losing the SOC gives about the same as S1 cut on S9 (578). 600 is the limit at 1G and 6000 at 10G. Leaving out the few Mbps of TDM is acceptable. S9 has about 21 Mbps left, or three cameras. Phase 2 (eight cameras) would take it to about 628. The replication cap has to be done in the routers, because the arrays cannot sense a failure: committed 120 to 175, and free to burst above that as discard-eligible. Cutting camera rates is not acceptable to Physical Security. Splitting traffic across the radio does not help: it is only 43 Mbps at its lowest modulation, 18 of it already used, so only teleprotection, SCADA and similar small traffic belong there. Re-splicing S9, amplifiers or other optics are fair long-term suggestions, but outside this release (TES-210 6.4). Cooling the Iyannough hut would let S8 run at 10G but gains nothing while S9 stays at 1G, since much the same traffic crosses both. CHANNELS at 8 octets and 4 ms jitter buffer (2 ms playout). Delay = 0.5 card + 1.0 packetization + 2.0 playout + 0.05 per router + 0.005 per km + 0.40 radio if used. 16 octets adds 3.0 ms (3118 B would then sit almost exactly on its 8.0 limit, so accept either setting there); the default 64 octets adds 21 ms and fails everywhere. 3107 A radio then S2: 4.1; 3107 B S5-S4-S3: 3.9; 3112 A radio, S1, S14 and round to S7: 5.8; 3112 B S6: 3.7 (allowed 4.0); 3118 A S7-S8-S9: 4.4; 3118 B the other way: 5.1; 3124 A long way by S9 and the SOC: 5.3; 3124 B S10 to S13: 4.1; 3131 A S14-S1-S2: 4.0; 3131 B long way: 5.4 (allowed 6.4); 115 kV lines, all direct: 1204 3.6, 1207 3.7, 1211 3.7, 1216 3.7, 1222 3.8, 1225 3.9, 1230 3.7, 1238 3.8. Radio at its lowest modulation adds 0.5 ms and all still pass. Counting one router more or less changes results by 0.05 ms. Each 64 kb/s channel at 8 octets uses roughly 0.45 Mbps each way on the wire. WHY THE ROUTES ARE FORCED. 3112 B must go direct because of delay. That makes the Sampson Pond router facing S6 and the Monponsett fiber router Group B routers. Keeping one group per router at every station then leaves a single consistent answer: direct routes for 3107 B, 3112 B, 3118 A, 3124 B and 3131 A, and the other way round for their partners. A layout that mixes groups still meets router, battery and path separation between the two channels, so it can earn c1 to c5, but not c6. The Westwood duct bank WW-2 carries both S1 and S14, so one dig-up isolates the SOC. That equals losing the SOC, which the BCC covers, and no line loses both groups. Noting it is good but is not needed for points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- BPS stations need two routers. Station data marks five stations as BPS, TES-210 only names NPCC Directory #4, and Finance carries 16. A professional knows the directory requires separate equipment for the two groups and corrects the count to 21, on independent batteries. The 48 V source at Whitmans Pond is really Battery 1.
- The ring is not diverse at Monponsett. The route segment sheet lists the same structures, 9-118 to 9-140, under S5 and S6 with different cable numbers. Only lines ending at Monponsett are hurt. The microwave path gives the second route, but its 48 V supply and router connections must not be shared with the fiber group.
- Line 3112 Group B has a 5 ms limit and cannot take the long route at any payload size. The usual habit of giving Group A the direct route has to be reversed.
- That reversal spreads. Channel schedule note 4 puts Group A relays on Battery 1 and Group B on Battery 2. Keeping one group per router at all five stations then fixes the route of every 345 kV channel.
- Two spans cannot run at 10G, for different reasons: S9 on loss, S8 on hut temperature (catalog note 2 with the station data). At 1G they only pass in a failure if replication is capped, using the 120 Mbps floor in Tyrone Turner's note. The director must approve the exception, and Phase 2 cameras no longer fit.
- Current-differential relays time their samples by round trip, so normal fast reroute, which is right for other traffic, can make them misjudge current. They need fixed two-way paths and network timing.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does each of the five BPS substations get two separate routers? | Two separate routers at 318 Cobbs Corner, 340 Monponsett, 347 Sampson Pond, 360 Manomet and 379 Whitmans Pond, one per protection group, because NPCC Directory #4 requires the two groups' communications equipment to be physically separate. Total given to Finance is 21 routers, not 16 (7 single-router substations, 10 at the five BPS stations, 4 at the control centers). |
| c2 | 6 | At every BPS station, are the two routers on truly independent DC sources? | The two routers at each of the five stations are on independent batteries. The work also notices that the 48 V source at 379 Whitmans Pond is converters fed from Battery 1, so the pair there cannot be '48 V plus Battery 1'; one router must be on Battery 2. At 347 Sampson Pond (no 48 V) the pair is on Battery 1 and Battery 2. |
| c3 | 11 | Does it find the shared towers at Monponsett and use the radio for lines 3107 and 3112? | States that spans S5 and S6 both run on ROW 9 structures 9-118 to 9-140 (4.2 km), so the two ring directions at Monponsett are not diverse. Puts one protection group of BOTH line 3107 and line 3112 on microwave MW-2 to Ponkapoag, with the other group on fiber. |
| c4 | 5 | At Monponsett, do the two groups avoid sharing any router or the 48 V plant? | For both 3107 and 3112, the fiber-path group and the radio-path group end on different Monponsett routers, and the router carrying the fiber-path group is not fed from the 48 V plant, because the MW-2 radio is fed from it. Either layout is fine: ring spans on one router and radio on the other, or each router wired to its own port on the radio. |
| c5 | 7 | Is line 3112 Group B on the direct span S6, with Group A on the long route? | Group B (POTT, 5.0 ms limit, 4.0 ms allowed) is on direct span S6 at about 3.7 ms. Group A (12 ms limit) takes the radio and long way round at about 5.8 ms with 8-octet payload (about 8.8 ms with 16). The work shows Group B would miss on the long route (about 5.8 ms). |
| c6 | 7 | Are routes chosen so each BPS router carries only one relay group, matching that group's battery? | At all five BPS stations one router carries only Group A and the other only Group B; the Group A router is not on Battery 2 and the Group B router is not on Battery 1. Reason: relays A and B run on Batteries 1 and 2, so a mixed layout lets one battery failure take one group's relay and the other group's channel. With 3112 B on S6 the direct routes must be 3107 B, 3112 B, 3118 A, 3124 B, 3131 A. |
| c7 | 7 | Are current-differential (87L) channels on fixed, co-routed two-way paths with automatic reroute excluded? | All 87L channels are on static or strict-path LSPs with both directions on the same route (MPLS-TP static or equivalent), without fast reroute, LDP or load sharing. Reason given: if one direction moves, the two delays differ by more than the 1.0 ms limit (for example about 1.7 ms on 3107, about 1.3 ms on 3124, about 1.5 ms on 3131). Ordinary traffic uses IS-IS with fast protection that works on a ring. |
| c8 | 9 | Are spans S8 and S9 set at 1G, with the right reason and optic for each? | Both run at 1G in a 10G ring. S9 (Iyannough to Manomet): design loss 24.8 dB exceeds the 22.0 dB 10G-ZR allows, also exceeds 1G-ZX at 23.0, so 1G-EZX (32.0). S8 (Tihonet to Iyannough): loss of 16.6 dB fits 10G-ZR, but that optic is limited to 45 °C and the Iyannough hut reaches 57 °C, so 1G-ZX (EZX with attenuator also acceptable). |
| c9 | 9 | Do worst-failure loads prove S8 and S9 work at 1G, with replication capped and exception requested? | Shows that with S14 cut and replication at 320 Mbps, S8 carries about 747 Mbps and S9 about 685, both over the 600 limit. Sets replication's committed rate at 120 to about 175 Mbps in the network. At 120, worst loads are S8 about 541 (S14 cut) and S9 about 579 (S1 cut or SOC lost). Asks Judith to approve the lower-rate exception. Accept figures within 3 percent. |
| c10 | 7 | Are the optics and attenuators right on the other twelve spans? | 10G throughout. S11 uses 10G-LR. S14 uses 10G-ZR with a 3 dB attenuator at each end. S1, S2, S3, S4 and S13 use 10G-ER with 3 dB attenuators at each end. S5, S6, S7, S10 and S12 use 10G-ER with none. S1 to S3 must not use 10G-LR although they are under 10 km. |
| c11 | 6 | Are circuit emulation settings, software release and calculated channel delays right? | 8-octet payload with a 4 ms jitter buffer on at least lines 3112 B, 3131 B, 1222, 1238 and 3124's long-way channel, which forces Release 9.2 instead of the default 9.1. All delays are within 80 percent of limits and within 0.3 ms of the table in answers for the route chosen. Fiber is taken at about 5 microseconds per km. |
| c12 | 6 | Are chassis and card counts right, including 331 Satucket? | 331 Satucket needs five cards, so SR-308, and its 48 V string fails (about 111 Ah needed, 100 fitted), so it is fed from 125 V with PS-125 (a larger string is acceptable). SOC and BCC use SR-308; all other routers SR-304. Cards total about 14 C94-4, 5 G703-4, 10 SER-8, 10 EM-6, 20 GE-8, within two per type. Only the three old RTUs (326, 331, 352) keep serial ports. |
| c13 | 5 | Is timing taken from the SOC and BCC clocks by SyncE, including over the radio? | Circuit emulation runs from network clock, not adaptive recovery. SyncE is carried around the ring from both the SOC and BCC clocks, with L-SYNC on every router. Radio connections at Ponkapoag and Monponsett use optical SFP ports, not copper, so timing survives when both fiber spans at Monponsett are lost. |
| c14 | 4 | Can Judith sign and defend the decisions from the memo alone? | Three pages or fewer. Opens with 21 routers against 16 and lists her approvals. Gives plain reasons and tells each named person their part: Ethan (routes swapped), Tyrone (replication cap), Danielle (S9 has room for about three more cameras, so the eight in Phase 2 would break the 60 percent rule), Otis (radio ports, power). |

Fatal mistakes:

- There is no site-by-site router schedule, so nothing can be released to Procurement.
- Protection channels are placed on ordinary best-effort routing or on the carrier's shared internet or Ethernet service.
- Both protection groups of the BPS lines share one router at every BPS station, and the work says this is acceptable under Directory #4.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
