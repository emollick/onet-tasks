# Evaluate two network designs for a vehicle terminal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18975

> **O\*NET task:** Evaluate network designs to determine whether customer requirements are met efficiently and effectively.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check two contractors' network designs against a port terminal's requirements, price the fixes each needs, and recommend one in a letter to the client. |
|:---|:---|
| Employer (invented) | Pottsburg Design Review, LLC (independent network design reviewers, six people), Jacksonville, FL |
| To hand over | Excel evaluation workbook and Word letter report of up to four pages |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **35 minutes**, so 98.4% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks this up  
> **From:** Leilani Coleman, Pottsburg Design Review  
> **Date:** Monday, September 14, 2026  
> **Re:** Broward Point RoRo, network design review (our job 26-041)
>
> I'm on leave from tonight, so this one is yours. Everything I have is in the folder.
>
> Broward Point RoRo Services runs a vehicle terminal on the river. They have one IT person and no network engineer, so they hired us to review two design-build bids for their new campus and wide area network. First Coast Meridian and Tidewater both say they meet every requirement. Both came in around \$729,000. Gerald Parker wants to sign with Tidewater. Ama Luna, the CFO, needs one recommendation for her board.
>
> I logged the files and collected the clarifications. I have not reviewed either design.
>
> What they're paying us for:
>
> 1. Does each design, as submitted, meet each mandatory requirement? Use the Owner Requirements, Rev C. Show the number or the fact behind every answer. A bidder's "comply" doesn't count.
> 2. Where a design falls short, what is the lowest-cost set of that bidder's own priced alternates and no-charge configuration changes that gets it there? Give the resulting five-year total. Do it for both.
> 3. Which one should they award, on what written conditions, and what do they give up by doing it?
>
> Hand over two files:
>
> - **Evaluation workbook (.xlsx).** Both designs against M-01 to M-14, the calculations behind the results, and a line on every alternate, taken or not, with the reason. Live formulas, please. James Sanders will check it.
> - **Letter report (.docx), four pages at most.** Addressed to Gerald Parker, copy to Ama Luna, for Elizabeth Walker's signature. Neither of them is technical. Gerald will push back, so answer him in it.
>
> Stick to what's in the folder. The bidding is closed, so no new questions to bidders or carriers. If you have to assume something, say so in the letter.
>
> Elizabeth reads it Friday morning, the 18th, and it goes to the client that afternoon.
>
> Leilani

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BPR-26-07\_Owner\_Requirements\_RevC.docx](inputs/BPR-26-07_Owner_Requirements_RevC.docx) · Word document, 39 KB
- [Bid\_Price\_Forms.xlsx](inputs/Bid_Price_Forms.xlsx) · Excel workbook, 15 KB
- [C-101\_Site\_Plan\_Rev4.pdf](inputs/C-101_Site_Plan_Rev4.pdf) · PDF, 38 KB
- [Carrier\_Quotes\_Aug-Sep\_2026.pdf](inputs/Carrier_Quotes_Aug-Sep_2026.pdf) · PDF, 5 KB
- [Endpoint\_Traffic\_Schedule\_Rev3.xlsx](inputs/Endpoint_Traffic_Schedule_Rev3.xlsx) · Excel workbook, 14 KB
- [Meridian\_Configs\_FCM-2231.txt](inputs/Meridian_Configs_FCM-2231.txt) · text, 15 KB
- [Meridian\_Design\_Submission\_FCM-2231.pdf](inputs/Meridian_Design_Submission_FCM-2231.pdf) · PDF, 90 KB
- [OSP-3\_Fiber\_AsBuilt.xlsx](inputs/OSP-3_Fiber_AsBuilt.xlsx) · Excel workbook, 13 KB
- [RE\_BPR-26-07\_clarifications.eml](inputs/RE_BPR-26-07_clarifications.eml) · email, 3 KB
- [Tidewater\_Configs\_TSD-0926-14.txt](inputs/Tidewater_Configs_TSD-0926-14.txt) · text, 3 KB
- [Tidewater\_Proposal\_TSD-0926-14.pdf](inputs/Tidewater_Proposal_TSD-0926-14.pdf) · PDF, 113 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BPR-26-07\_Evaluation\_Workbook.xlsx](output/BPR-26-07_Evaluation_Workbook.xlsx) · Excel workbook, 88 KB
- [BPR-26-07\_Letter\_Report.docx](output/BPR-26-07_Letter_Report.docx) · Word document, 149 KB

BPR-26-07\_Letter\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BPR-26-07_Letter_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BPR-26-07_Letter_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leilani, the letter and the evaluation workbook are ready for Elizabeth to read on Friday. The recommendation is to award to First Coast Meridian at a corrected five-year total of **\$724,841**, on eight written conditions. The letter runs three pages.
>
> | | Meridian | Tidewater |
> |---|---|---|
> | Base bid | \$728,441 | \$729,161 |
> | Requirements missed as submitted, of 14 | 7 | 6 |
> | Corrected total, lowest-cost set | **\$724,841** | **\$817,061** |
> | Against the \$730,000 limit | \$5,159 under | \$87,061 over |
>
> - **Why not Tidewater:** Its East Yard radio beam crosses Berth 2 at 26 m, and the car carriers' hulls stand 32 m. That puts East Yard out of contact about 56 hours a week. Both links to each building also run in one cable, and the 5G backup sends 45 Mb/s at best where 440 is needed.
> - **What Meridian costs them:** To come in under the limit they give up the second radio unit at East Yard. They also get no on-site spares and no links above 10 Gb/s.
>
> **For Elizabeth to check before signing**
> 1. **Ships under way.** The site plan shows no channel, so I assumed passing ships don't cross the line from the gate tower to East Yard. About 45 one-minute crossings a year would use up the downtime M-06 allows. This affects both bidders' gate-tower radios equally. The letter asks James to confirm it with the port before they sign.
> 2. **Rain.** The bidders used different rain rates for the same town. I applied Meridian's heavier figure to both, and Tidewater is over the limit either way.
> 3. **Two close calls on Meridian.**
>    - I counted M-03 (no single cut isolates a building) as met because the five routes are separate. It relies on replacing the 1998 fiber link, which I counted as a miss under M-09.
>    - I counted M-14 (traffic priority) as missed because the submitted configuration leaves out a setting. That one is free to fix.
> 4. **My own figures.** I allowed 200 W for the relocated router and 0.2 seconds for traffic to reroute. Conditions 6 and 7 cover both. The fiber and power limits come from the IEEE standards, which are not in the folder, so James should check those on the Inputs sheet.
>
> In the workbook, James can change which alternates are taken and the results recalculate. The written reasons do not change with them. Meridian's alternates (M-1 to M-17) look like the requirement numbers (M-01 to M-14), so the workbook labels them "Alt." and "Req." where they could be confused.
>
> The files are in output/:
> - BPR-26-07_Letter_Report.docx
> - BPR-26-07_Evaluation_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The recommendation, prices and conditions hold up against the source files. But the client must be told one recovery time is unproven and see all key assumptions, and the sheet attached to the contract names a wrong connection.
  - Tell the client in the letter that Meridian's 1.1-second recovery excludes a failed controlling switch, whose recovery time is unknown until the acceptance test. (10 minutes)
  - Add the missing assumptions to the letter: firewalls sit behind both routers, Tidewater's cheaper core switch has enough ports, and ship hulls are full height along their length. (10 minutes)
  - Correct the contract settings sheet so traffic priority covers the second router's new connection in the Processing Shops, not the main-building port it no longer uses. (10 minutes)
- **35 minutes** (counts). The recommendation, prices and main findings hold up against the bids. But the letter leaves out one unproven recovery time and three assumptions the brief wanted stated, and a sheet meant for the contract names an outdated connection.
  - Tell the client in the letter, and beside the workbook's pass mark, that Meridian's recovery time when a controlling switch fails is unknown until the acceptance test. (15 minutes)
  - Correct the contract settings sheet so traffic priority covers the second router's new connection at the Processing Shops, not the main-building port it leaves. (10 minutes)
  - Add to the letter the three assumptions now only in the workbook: firewall position, port count on Tidewater's cheaper core switch, and full-height ship hull. (10 minutes)
- **35 minutes**. The recommendation, prices and reasoning hold up, and the letter answers Gerald well. But it is a signed client letter that leaves out one real uncertainty and some assumptions, and a contract attachment names an outdated connection.
  - Tell the client in the letter that Meridian's two-second recovery is unproven if a controlling switch fails, and that the acceptance test must settle it. (15 minutes)
  - In the settings sheet going into the contract, replace the main-building port listed for the second router with its new connection at the Processing Shops. (10 minutes)
  - Add to the letter the assumptions now only in the workbook: firewall position, ports on Tidewater's cheaper core switch, and the ship's full-height hull. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The corrected Meridian design is marked as recovering within 2 seconds of any failure, at worst 1.1. The workbook admits nobody knows how fast it recovers if a controlling switch fails. The letter should tell the client this is unproven. *(reasoning or advice)*
2. The brief wanted every assumption stated in the letter. Three appear only in the workbook: where the owner's firewalls sit, that Tidewater's cheaper core switch has enough ports, and that the ship's hull is full height along its length. *(missing)*
3. The settings sheet to be attached to the contract puts traffic priority on a main-building port the second router will no longer use. That router moves to the Processing Shops, and its new port there is never named. *(fact or figure)*

Slips that would do no harm:

1. The workbook says switching any setting off updates the results. The gate switch power-supply setting is connected to nothing, so turning it off still shows the power requirement as met. *(does not work)*
2. The Sensitivity sheet says only waiving both the second building routes and the second carrier brings Tidewater under the limit. Waiving the second routes and four-hour support also does, at \$722,461. *(fact or figure)*
3. The fiber sheet says it tests every fiber link but leaves out Meridian's links inside the Administration building, while listing Tidewater's. They should be listed with an assumed length; they would almost certainly pass. *(missing)*

The verdict: The recommendation, both corrected prices and the answers to Gerald's objections are sound and well evidenced. Before it goes out, the letter should admit one unproven recovery time and state three missing assumptions, and the contract settings sheet needs one port corrected.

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
| What it does best | It finds the decisive hidden faults, such as ships blocking Tidewater's radio, and prices the cheapest fix for both bids in live formulas. | It finds the real faults in both bids, proves the cheapest fixes from the bidders' own prices, and answers Gerald's objections in plain language. | It finds the hidden faults in both bids, prices the cheapest fix for each, and answers Gerald's objections plainly in three pages. |
| What holds it back | The letter gives Meridian's 1.1-second recovery without telling the client that recovery after a core switch failure is unproven. | The letter presents Meridian's 1.1-second recovery as settled, while the workbook admits that recovery after a controlling switch fails is unknown. | It presents Meridian's two-second recovery as met when recovery from a core switch failure is unproven, and the letter does not say so. |
| Why this grade | The recommendation, prices and reasons hold up, and the letter answers Gerald plainly in three pages. The unproven recovery time and unstated assumptions need a few added lines, and the required acceptance test already covers the main risk. | The recommendation, totals and contract conditions hold up and can be used. Most professionals would miss some of the hidden faults. The unproven recovery time needs a sentence in the letter, but a required acceptance test already covers it. | The recommendation, totals and reasons hold up, and the workbook tests every priced option. One recovery claim is overstated and a few assumptions stay in the workbook, but a required witnessed test before final payment limits the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked both bids independently before opening the submission: base bids \$728,441 and \$729,161, corrected totals \$724,841 and \$817,061, and the same lowest-cost sets. All match.
- Recomputed Year 5 loads: recorder 1,492 Mb/s, WAN 880 out (440 class 1+2), East Yard 412.4 (355.4 class 1+2), worst ring cut 1,532 Mb/s. All match.
- Recomputed power at class, spare ports and battery interpolation: GAT-SW1 1,140 W, EYD 784.6 W, GAT 20.8% spare, PRC 34.8 min falling to 30.7 min. All match.
- Checked radio geometry against C-101 and the P.530 rain arithmetic at 42, 63 and 95 mm/h: the ADM beam is blocked at Berth 2, the GAT beam is clear by about 440 m, and the availabilities are right.
- Checked fiber limits (SR 33 m, LRM 220 m, SX 275 m, ER 5 to 10.9 dB) and duct routes for M-3, M-4, M-5 and T-8. All correct.
- Recalculated the workbook and toggled every setting and most alternates, 40+ cases: no formula errors, and results respond correctly except setting S7, which does nothing.
- Checked letter figures, dates (Sept 18 Friday, Jan 25, Feb 8, 32 days), quotations and waiver totals (\$805,161, \$738,241). All correct.
- Viewed the three letter pages and sample workbook pages: legible, figure matches the text, within the four-page limit.

Inspector 2:

- Rebuilt both base bids from the price forms: \$728,441 and \$729,161, both agree with the work
- Worked out the lowest-cost sets independently: Meridian \$724,841 and Tidewater \$817,061, both agree
- Recomputed Year 5 loads (recorder 1,492 Mb/s, East Yard 412.4 Mb/s, WAN 880 Mb/s out with 440 Mb/s of class 1 and 2): all agree
- Recomputed PoE per switch, battery runtimes and spare ports: agree (GAT-SW1 1,140 W against 800 W; PRC 34.8 min, 30.7 min with the relocated router)
- Checked the radio path geometry against C-101 and the rain model against both bidders' path reports: ADM beam blocked at Berth 2, GAT beam clear by about 440 m, availability figures reproduce
- Checked fiber lengths, strand losses and optic limits against OSP-3: pass/fail results are right
- Checked Meridian's configuration for the static default route, missing BFD and missing queue policy on the core ports: findings are correct
- Recalculated the workbook with about 35 changes to alternates, settings and rain rate: results follow correctly except setting S7, which changes nothing
- Checked the letter: 3 pages, correct addressee, copy and signatory, sums add up, Gerald's points answered, figure matches the site plan
- Checked dates: 15 weeks gives 25 January 2027, 17 weeks gives 8 February 2027, 32 days in hand for Meridian: correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY LOADS, YEAR 5 (Mb/s). Video, all buildings: 1,492. Class 1+2 by building: ADM 240, GAT 541, PRC 312.4, WHF 323.6, RMP 308.8, EYD 355.4. EYD all classes 412.4. WHF-RMP span after an ADM-GAT cut: GAT 541 + EYD 355.4 + PRC 312.4 + WHF 323.6 = 1,532.4. WAN outbound: class 1 = 248, class 2 = 192, class 3 = 60, class 4 = 380; total 880; class 1+2 = 440. WAN inbound total is 410, so outbound is the busier direction.
   - The work **agrees**
2. RESULTS AS SUBMITTED.<br>Meridian: M-01 fail (recorder link 74.6%). M-02 fail (recorder link 149% on one member; one duct cut also takes both carriers). M-03 pass as a ring layout, but only once the WHF-RMP span works (fail with that reason is also right). M-04 fail (static default, BGP 180 s). M-05 fail (MH-1, DB-A1, DB-A2, ADM entrance). M-06 pass. M-07 fail (GAT-SW1 1,140 W against 800 W). M-08 pass (shortest run time PRC, about 35 min). M-09 fail (10GBASE-SR on 238 m of OM1). M-10 pass (lowest GAT, 20 of 96 = 20.8%). M-11 pass. M-12 pass (15 weeks; 19.6 available). M-13 pass (\$728,441). M-14 pass.<br>Tidewater: M-01 pass. M-02 fail (5G upload 25 to 45 against 440; even at 400 it would be 110%). M-03 fail (one cable per building). M-04 pass for link, core and WAN switching (a fail tied to the single cable is acceptable). M-05 pass. M-06 fail twice (rain, ships). M-07 pass (1,520 W on one supply). M-08 pass. M-09 fail (10GBASE-ER overload). M-10 pass. M-11 pass. M-12 pass (17 weeks). M-13 pass (\$729,161). M-14 pass.
   - The work **differs, and the work is right**: M-14: Meridian's core-to-router ports lack a queue policy; Tidewater shapes 5G to 400 Mb/s when it sends 45.
3. RAIN. Method of ITU-R P.530 with k and alpha from the bidders' sheets. Tidewater, 83.5 GHz V, 3.39 km: at 42 mm/h 16.3 dB/km, 41.8 dB; at 63 mm/h about 54 dB; at 80 mm/h 62 to 66 dB; at 95 mm/h 28.8 dB/km, 69 to 70 dB; at 105 mm/h about 73 dB. Best margin 45.0 dB (QPSK). With the current P.530 method it fails at any rate above about 47 mm/h. At 95 mm/h a 45 dB fade is exceeded about 0.030% of the year: 99.97%, about 2.6 hours. T-1 gives 49 dB. T-2 is a slightly longer path and fails the same way. Meridian, 18.7 GHz V, 3.60 km: at 95 mm/h 7.8 dB/km, 19.6 to 22.1 dB; at 105 mm/h 21 to 24 dB. Older and newer versions of P.530 give the ranges shown; the Crane method is also acceptable and gives the same verdicts.
   - The work **agrees**
4. SHIP. ADM (620, 240) to EYD (3990, 640): at east 1,018 the path is at north 287 and 26.2 m high. GAT (410, 980) to EYD crosses at north 922, about 440 m clear of Berth 2. T-3 raises the beam to about 38.6 m at the berth, above the 32 m hull but below the 46 m mast and superstructure, and does nothing about rain.
   - The work **agrees**
5. LOWEST-COST PACKAGES (every combination checked by program).<br>Meridian: 728,441 + M-4 24,900 + M-5 17,600 - M-8 18,600 - M-9 17,400 - M-11 13,400 + M-12 2,180 + M-13 1,120 = 724,841. Next cheapest compliant: without M-11, 738,241, over the limit. Not taken: M-1, M-2, M-3 (see c2); M-6 (32 weeks, 92,000); M-7 (5G upload too small); M-10 (88% on the survivor, limit 85%); M-14 (loses BFD, so M-04 fails); M-15 (fails M-11); M-16 spares 23,800 (would make 748,641, spending the contingency); M-17 (not needed).<br>Tidewater: 729,161 + T-5 11,900 + T-8 63,900 - T-9 11,400 + T-11 68,900 - T-13 18,600 - T-14 26,800 = 817,061. Not taken: T-1, T-2, T-3, T-4 (see c5, c6); T-6 (works, costs 13,400 more than T-5); T-7 (34 weeks); T-10 (works, but T-9 saves money); T-12 (upload 45 to 80); T-15 (30 s probes fail M-04); T-16 (fails M-11); T-17 (not affordable). T-13 also needs load sharing.<br>Corrected gap between the two: \$92,220.
   - The work **agrees**
6. NO-CHARGE CONDITIONS FOR MERIDIAN. Remove the static default routes or tie them to BFD; BFD at 300 ms x 3 on both carrier sessions and ordered from both carriers; share load across the two circuits; reset the WAN shapers from 2 Gb/s to 1 Gb/s; witnessed failover test with the fault upstream of the carrier equipment. M-4, M-5 and the rest are written into the award. The order should go in on 12 October because M-5 takes 15 of the 19.6 weeks, leaving about 4.5.
   - The work **agrees**
7. THINGS THAT LOOK WRONG AND ARE NOT. Default OSPF hello timers on the ring are harmless because the spans are direct fiber and loss of light is immediate. The GAT UPS is fine: size it on load (about 2,275 W), not on supply rating. F-03 strand 9 and F-01 strand 17 are bad but there are good spares. Relocating RTR-2 to PRC adds about 130 W there and the battery still lasts about 32 minutes. A worker who reports one of these as a failure should not lose points unless it changes the package or total.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Offering the board the option of keeping the 2+0 radio at \$738,241 by releasing contingency is fine as a side note, provided the recommendation stays at or under \$730,000. Small rounding differences in loads are fine. Reach of 10GBASE-SR on this fiber may be quoted as 26 m or 33 m.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Recorder link. The overloaded link is not in the ring or the WAN, where reviewers look. It appears only in the Meridian configuration (2 x 1 Gb/s to the NVR) and must be combined with the camera counts in the traffic schedule. Professional handling: follow the traffic to its destination, then take M-13.
- WHF-RMP span. The fiber type and length are in the as-built record, the optic in the Meridian submission, and the reach limits are expert knowledge. Three cheaper fixes each fail a different test: standard reach, load after a ring cut, shared duct. Only M-4 works.
- WAN failover. The submission says failover is automatic. The configuration has static default routes and default BGP timers, and the carrier quotes say the customer port stays up when the upstream fails. Professional handling: require the static routes out and BFD in, at no charge, which in turn rules out the tempting licence saving M-14.
- Tidewater radio. Two independent faults: a rain rate that is wrong for Florida (expert knowledge), and a desk study on bare-earth terrain that misses ships at Berth 2 (site plan coordinates, berth schedule and Owner Requirements together). Each obvious single fix (T-2, or T-4) cures one and leaves the other. Only 18 GHz from GAT cures both.
- Right-sizing. Meridian cannot be brought into compliance inside the limit unless M-8, M-9 and M-11 are all taken. M-8 and M-9 are safe only with a routing change from standby to shared load. M-11 gives up a desirable feature (D-2) and is safe only if checked at the true rain rate.
- The client favors Tidewater and distrusts the old fiber. The near-equal bid prices hide a \$92,220 gap once both designs are corrected. Professional handling: say so plainly and answer his two concerns directly.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds that Meridian's link to the video recorder is overloaded, and fixes it with M-13. | States that all camera video (about 1,492 Mb/s at Year 5: 144 fixed x 8 + 34 PTZ x 10) ends on the recorder's two 1 Gb/s links shown in the Meridian configuration (Port-channel 20). Load is about 75% in normal operation (limit 70%) and about 149% with one link or core switch lost (limit 85%). Takes alternate M-13 (\$1,120). |
| c2 | 13 | Finds the WHF-RMP fiber cannot carry 10GBASE-SR, and picks M-4 for the right reasons. | Says cable F-04 is 62.5/125 (OM1) multimode, 238 m, and 10GBASE-SR reaches only about 33 m on it (26 to 33 m accepted). Rejects all three cheaper fixes with the right reason: M-1, LRM is limited to 220 m; M-2, 1 Gb/s works on the fiber but carries about 1,532 Mb/s (153%) when the ADM-GAT span is cut; M-3, both of RMP's links then run through duct DB-E1, so one cut isolates RMP. Takes M-4 (\$24,900). |
| c3 | 10 | Finds that Meridian's WAN failover will not work within 2 seconds, and why. | Reads the router configuration and states both: (1) outbound, a fixed static default route on RTR-1 stays in place, and keeps being advertised, because the carrier's port stays up when the fault is upstream, so traffic is lost with no time limit; (2) inbound, BGP runs on default timers (60/180 s, up to 180 s) without BFD. Requires, at no charge, removal or tracking of the static routes and BFD on both circuits. Notes that the carriers' 10/30 s timer minimum means faster timers alone cannot reach 2 s. |
| c4 | 5 | Finds that Meridian's two carriers share one entry route, and fixes it with M-5. | From the carrier quotes and duct records: both circuits enter at manhole MH-1 and run in ducts DB-A1 and DB-A2 to ADM, so one cut takes both. Takes M-5 (Palmetto Gulf through MH-9 and DB-F to PRC, 15 weeks). Rejects M-6: 32 weeks misses 26 February 2027, and it costs \$92,000. |
| c5 | 10 | Finds that Tidewater's 80 GHz radio fails the 99.99% test in Jacksonville rain. | Says the 42 mm/h (region K) rain rate is too low for north Florida. Uses about 95 mm/h (ITU region N), or any defended value from 80 to 105. Recalculates rain loss at 0.01% of the year as about 62 to 74 dB (about 69 dB at 95 mm/h) against a best fade margin of 45 dB, so the link is out. Yearly availability is about 99.97%, roughly 2.5 to 3 hours down against 53 minutes allowed. Also says that T-1 (+4 dB) and T-2 do not cure it. |
| c6 | 8 | Finds that ships at Berth 2 block Tidewater's radio path from the ADM roof. | Plots the path from the coordinates. It crosses the quay (grid east 1,000 to 1,036) at about grid north 285 to 290, inside Berth 2 (250 to 480). The beam is at about 26 m; the car carrier's hull is 32 m and its mast 46 m. Notes four calls of 14 hours a week, about 56 hours or one third of the time. Concludes that T-4 (18 GHz from ADM) fails too and the near end must move to GAT. |
| c7 | 5 | Finds that Tidewater's 40 km optics would overload the receivers on these short cables. | Says 10GBASE-ER can send up to about +4 dBm, its receiver limit is about -1 dBm, and it needs at least about 5 dB of loss. These cables have 1.6 dB or less. Takes T-9 (10GBASE-LR, saves \$11,400) and not T-10 (attenuators, adds \$1,150). |
| c8 | 6 | Finds both Tidewater resilience faults: one cable per building, and a backup circuit that is too small. | (1) Both uplinks to each building are in one 24-strand cable in one duct, so one cut isolates the building (a DB-A2 cut takes GAT and PRC). Fix is T-8; T-7 takes 34 weeks and \$236,000. (2) The 5G upload is 25 to 45 Mb/s against 440 Mb/s of class 1 and 2 outbound. Fix is T-11; T-12 at 45 to 80 Mb/s still fails. |
| c9 | 5 | Finds that switch GAT-SW1 cannot power its devices on one supply, and upgrades only that switch. | GAT-SW1 needs 1,140 W (10 x 60 + 10 x 30 + 8 x 30) against 800 W on one supply. Takes M-12 once (\$2,180). Shows that no other switch exceeds 800 W; the closest are the two East Yard switches at about 785 W. |
| c10 | 8 | Gives the correct lowest-cost compliant Meridian package and total. | M-4, M-5, M-8, M-9, M-11, M-12 (one switch) and M-13. Net change -\$3,600. Total \$724,841, under the \$730,000 limit by \$5,159. M-14 and M-15 are refused. |
| c11 | 5 | Gives the correct lowest-cost compliant Tidewater package and total. | T-5, T-8, T-9, T-11, T-13 and T-14. Net change +\$87,900. Total \$817,061, over the \$730,000 limit by \$87,061. States that no Tidewater combination fits the budget. |
| c12 | 6 | Cuts Meridian's circuits to 1 Gb/s each only together with load sharing, and keeps the Advanced licence. | Takes M-8 and M-9 and states that outbound load is 880 Mb/s. On one preferred 1 Gb/s circuit that is 88% (limit 70%), so traffic must be shared across both (about 44% each). One circuit alone carries class 1 and 2 at 44%. Rejects M-10: 440 on 500 Mb/s is 88%, over the 85% limit. Rejects M-14 because BFD (and policy routing) needs the Advanced licence. |
| c13 | 5 | Tests Meridian's radio at the correct rain rate and shows the cheaper single-channel version still passes. | Notes that Meridian's 63 mm/h is also low for Jacksonville. At about 95 mm/h rain loss is about 20 to 22 dB. One channel (1+0) still holds 495 to 556 Mb/s (margins 28.4 and 23.9 dB) against 355 Mb/s of class 1 and 2, about 64% to 72%. In clear air all traffic is 412 of 620 Mb/s, about 67%. So M-11 is safe to take. |
| c14 | 6 | Letter gives one clear recommendation, answers Gerald, and says honestly what is given up. | Recommends Meridian with the listed alternates and written conditions. In plain words tells Gerald why Tidewater's radio would fail East Yard (rain and ships), and that the only 1998 fiber in Meridian's data ring is replaced. States what is lost: the second radio channel, so a radio failure takes East Yard down until repair; no on-site spares; only \$5,159 left under the limit. Four pages or fewer. |

Fatal mistakes:

- Recommends awarding Tidewater, as submitted or with alternates, as if it met the requirements within the \$730,000 limit.
- Recommends awarding Meridian as submitted, without the alternates and conditions that correct its failures.
- Accepts the bidders' own compliance statements as the evaluation, with no independent checking.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
