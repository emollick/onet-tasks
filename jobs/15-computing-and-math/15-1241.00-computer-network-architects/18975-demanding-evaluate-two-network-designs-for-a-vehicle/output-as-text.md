# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPR-26-07\_Evaluation\_Workbook.xlsx

[Open the file](output/BPR-26-07_Evaluation_Workbook.xlsx) · Excel workbook, 88 KB

**Sheet: Summary**

| Broward Point RoRo: network bid evaluation |   |   |   |
|---|---|---|---|
| RFP BPR-26-07. Pottsburg Design Review job 26-041. Supports the letter report of 18 September 2026. |   |   |   |
| Recommendation: award to First Coast Meridian with the corrected set, on the written conditions in the letter. |   |   |   |
|   | Meridian | Tidewater | Note |
| Base bid, five years | 728441 | 729161 | Price forms, 4 September 2026 |
| Mandatory requirements missed as bid, of 14 | 7 | 6 | Sheet Compliance. One in each is a setting only (Req. M-14) |
| Net cost of the lowest-cost corrections | -3600 | 87900 | Sheets Alternates and Options |
| Corrected award figure, five years | 724841 | 817061 | Bidders' own prices |
| Limit (Req. M-13) | 730000 | 730000 | Budget \$750,000 less \$20,000 contingency |
| Room under the limit | 5159 | -87061 | Red = over |
| Mandatory requirements missed after correction | 0 | 1 | Tidewater misses Req. M-13, price |
| Ready for service | 2027-01-25 | 2027-02-08 | Award 12 October 2026. Needed by 26 February 2027 |
| Can be awarded? | Yes | No | Owner Requirements, section 6 |
| Corrected sets |   |   |   |
| Meridian | \$ |   | Why |
| Alt. M-4  New WHF-RMP cable, single-mode | 24900 |   | M-09 |
| Alt. M-5  Second carrier to PRC by Channel Road | 17600 |   | M-05, M-02, M-04 |
| Alt. M-12  Larger supplies, one gate switch | 2180 |   | M-07 |
| Alt. M-13  Recorder at 2 x 10 Gb/s | 1120 |   | M-01, M-02 |
| Alt. M-8  Seminole at 1 Gb/s | -18600 |   | Saving. Needed for Req. M-13 |
| Alt. M-9  Palmetto Gulf at 1 Gb/s | -17400 |   | Saving. Needed for Req. M-13 |
| Alt. M-11  East Yard radio with one carrier | -13400 |   | Saving. Needed for Req. M-13. Gives up D-2 |
| Tidewater |   | \$ | Why |
| Alt. T-8  Ring between buildings |   | 63900 | M-03, M-02, M-04 |
| Alt. T-11  Palmetto Gulf to PRC in place of 5G |   | 68900 | M-02, M-04 |
| Alt. T-5  18 GHz radio from the gate tower |   | 11900 | M-06 |
| Alt. T-9  LR optics |   | -11400 | M-09, and a saving |
| Alt. T-13  Seminole at 1 Gb/s |   | -18600 | Saving |
| Alt. T-14  Smaller core switches |   | -26800 | Saving. Gives up D-3 |
| Desirable features in the corrected Meridian set |   |   |   |
| Feature | In the set? | Cost to add, \$ |   |
| D-1 Spares on site | No | 23800 | More than the room left |
| D-2 Radio works with one unit failed | No | 13400 | In the base bid, given up to meet the price limit |
| D-3 Links ready above 10 Gb/s | No | 19700 | More than the room left |
| How to check this workbook |   |   |   |
| Blue figures are typed from the source files or are stated assumptions. Black figures are formulas. |   |   |   |
| To test another set, change column F on Alternates or column E on Settings. Compliance, Award and this page follow. The written reasons do not, so read them against our set. |   |   |   |
| Sheet Options tests every alternate by item and shows the set is the cheapest that passes. |   |   |   |
| Sheet Sensitivity shows what happens if a judgment of ours is wrong. |   |   |   |

**Sheet: Compliance**

| Both designs against M-01 to M-14 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Results and figures are live. "Corrected" is the set of alternates and settings marked on those two sheets. A bidder's "comply" is shown but not counted. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Requirement (short form) | Limit | Bidder | Bidder says | As bid: figure | As bid: result | The fact behind it | What corrects it | Corrected: figure | Corrected: result | Worked on sheet |
| M-01 | In normal operation no link above 70%, all four classes | 0.7 | Meridian | "Peak under 20%, WAN 44%" | 0.746 | Misses | The recorder takes 1,492 Mb/s from all cameras over two 1 Gb/s links: 74.6%. Everything else passes (WAN 44.0%). | Alt. M-13. Load sharing (S4) once the circuits are 1 Gb/s. | 0.6652 | Meets | Links |
|   |   |   | Tidewater | "Under 20%, WAN 44%" | 0.44 | Meets | WAN 44.0%. Recorder 7.5% on two 10 Gb/s links. East Yard radio 4% in clear air. | None needed as bid. Load sharing (S8) with Alt. T-13. | 0.6652 | Meets | Links |
| M-02 | After any single failure classes 1 and 2 carried in full, at most 85% of any link | 0.85 | Meridian | "Either circuit carries the whole WAN load" | 1.492 | Misses | One recorder link lost: 149%. One cut in DB-A1 or DB-A2 takes both carriers, so nothing leaves the property. | Alt. M-13, Alt. M-5. | 0.44 | Meets | Links, Routes |
|   |   |   | Tidewater | "5G at 400 Mb/s backs up the fiber" | 9.7778 | Misses | The carrier quotes 5G upload at 25 to 45 Mb/s. 440 is needed: 978% at best. One cut in DB-A2 or DB-E1 also strands two buildings. | Alt. T-11, Alt. T-8. | 0.44 | Meets | Links, Routes |
| M-03 | No single cable or duct cut separates a terminal building | 0 | Meridian | "Closed ring" | 0 | Meets | Figure = buildings cut off by the worst cut. The five ring spans lie in separate ducts, so the route meets it. It depends on the WHF-RMP span working: see M-09, where we count that miss once. | Alt. M-4 makes the ring real. | 0 | Meets | Routes |
|   |   |   | Tidewater | "Two uplinks to every building" | 2 | Misses | Both uplinks of each building are in one cable. A cut in DB-A2 strands GAT and PRC (and East Yard, if its radio is at GAT). A cut in DB-E1 strands RMP and WHF. | Alt. T-8. | 0 | Meets | Routes |
| M-04 | After any single failure class 1 resumes both ways within 2 s, without staff | 2 | Meridian | "Sub-second on the ring, automatic on the WAN" | No recovery | Misses | A fixed default route keeps traffic on a dead Seminole circuit: the carrier's box holds the port up. BFD is licensed but not configured. Inbound has the same fault. Ring cuts do recover in time. | S1, S2, S3 (no charge), Alt. M-5. | 1.1 | Meets | Failover |
|   |   |   | Tidewater | "Under one second everywhere" | No recovery | Misses | It detects a WAN failure in 0.75 s, but class 1 sends 248 Mb/s and 5G carries 45. After a DB-A2 or DB-E1 cut two buildings never resume. | Alt. T-8, Alt. T-11. | 0.95 | Meets | Failover |
| M-05 | The WAN services share no manhole, duct bank or building entrance | 0 | Meridian | "Two carriers, two routers" | 2 | Misses | Figure = shared duct sections. Both carriers' quotes run through MH-1, DB-A1, MH-2 and DB-A2 to the one north entrance at ADM. | Alt. M-5 (Channel Road, MH-9, DB-F, PRC). | 0 | Meets | Routes |
|   |   |   | Tidewater | "Fiber and wireless" | 0 | Meets | 5G arrives by antenna on the ADM roof. It shares nothing underground. | None needed. Alt. T-11 keeps it: MH-9 and DB-F to PRC. | 0 | Meets | Routes |
| M-06 | East Yard carries classes 1 and 2 at 85% or less for 99.99% of the year, in normal working conditions | 99.99 | Meridian | "See path calculation" | 99.999 | Meets | Needs 418 Mb/s. 18 GHz from the gate tower passes 440 m north of Berth 2. At 63 mm/h it holds 1,240 Mb/s for 99.995% of the year. | None needed. Alt. M-11 (620 Mb/s) still meets it. | 99.999 | Meets | Radio |
|   |   |   | Tidewater | "99.99%, see path report" | 66.6558 | Misses | The beam crosses Berth 2 at 26 m. The hull there stands 32 m, 4 calls x 14 h = 56 h a week. The report used bare ground and no ships. At 63 mm/h rain alone gives 99.984%. | Alt. T-5. | 99.999 | Meets | Radio |
| M-07 | One supply failed: every switch powers all Year 5 endpoints | 0 | Meridian | "1,600 W PoE" | 1 | Misses | Figure = switches short. GAT-SW1 needs 1,140 W. One 1100 W supply gives 800 W. The 1,600 W claimed needs both. | Alt. M-12 on that switch, S7. | 0 | Meets | Power |
|   |   |   | Tidewater | "1,520 W on one supply" | 0 | Meets | Highest need is 1,140 W (GAT-SW1). One 1900 W supply gives 1,520 W. | None needed. | 0 | Meets | Power |
| M-08 | 30 minutes on battery at Year 5 load, every building | 30 | Meridian | "See section 8" | 34.8261 | Meets | Shortest is PRC at 1,924 W on two battery modules. Table checked and interpolated. | None needed. With Alt. M-5 the router at PRC must draw 240 W or less. | 30.7391 | Meets | Power |
|   |   |   | Tidewater | "See section G" | 34.8261 | Meets | Same UPS, batteries and loads as Meridian. | None needed. Same note on PRC with Alt. T-11. | 30.7391 | Meets | Power |
| M-09 | Every fiber link within IEEE 802.3 limits | 0 | Meridian | "Existing fiber tested June 2026" | 1 | Misses | Figure = links outside. WHF-RMP is 238 m of 1998 62.5 um multimode. 10GBASE-SR is good for 33 m on it. | Alt. M-4. | 0 | Meets | Fiber |
|   |   |   | Tidewater | "New single-mode, 40 km optics" | 5 | Misses | Figure = link groups outside, all five. ER optics need at least 5 dB of loss. These runs have 1.0 to 1.5 dB, so receivers can be overloaded. | Alt. T-9 (and saves \$11,400). | 0 | Meets | Fiber |
| M-10 | At least 20% of access ports spare in each building at Year 5 | 0.2 | Meridian | "See section 7" | 0.2083 | Meets | Lowest is GAT: 20 of 96 spare. | None needed. | 0.2083 | Meets | Power |
|   |   |   | Tidewater | "See section F" | 0.2083 | Meets | Same switch schedule. Lowest is GAT: 20 of 96 spare. | None needed. | 0.2083 | Meets | Power |
| M-11 | 24x7 support, on site in 4 h, 60 months | 4 h | Meridian | "Included" | 4 h, 24x7 | Meets | Line SUP-4H, five years prepaid, \$54,200, is in the base price. | None needed. Do not take Alt. M-15. | 4 h, 24x7 | Meets | Schedule |
|   |   |   | Tidewater | "Compliant" | 4 h, 24x7 | Meets | Line SUP-4H, five years prepaid, \$56,900, is in the base price. | None needed. Do not take Alt. T-16. | 4 h, 24x7 | Meets | Schedule |
| M-12 | In service by 26 February 2027 | 2027-02-26 | Meridian | "15 weeks" | 2027-01-25 | Meets | 15 weeks from award on 12 October 2026. | Alt. M-5 also takes 15 weeks. | 2027-01-25 | Meets | Schedule |
|   |   |   | Tidewater | "17 weeks" | 2027-02-08 | Meets | 17 weeks from award on 12 October 2026. | Alt. T-8 also takes 17 weeks. | 2027-02-08 | Meets | Schedule |
| M-13 | Award figure \$730,000 or less | 730000 | Meridian | "\$728,441" | 728441 | Meets | Price form re-added line by line. The base bid is right, but it buys a design that misses other requirements. | Alt. M-8, Alt. M-9 and Alt. M-11 pay for the corrections. | 724841 | Meets | Award |
|   |   |   | Tidewater | "\$729,161" | 729161 | Meets | Price form re-added line by line. The base bid is right. The corrections add \$144,700 and the usable savings are \$56,800. | Nothing brings it under. See Options. | 817061 | Misses | Award |
| M-14 | Classes 1 and 2 marked and queued ahead on every shared link | 0 | Meridian | "See section 6" | 1 | Misses | Figure = link types short. The configuration has no queue policy from the core to the routers or to the ADM switches. A settings error, low risk. | S5, S6 (no charge). | 0 | Meets | Priority |
|   |   |   | Tidewater | "See section E" | 1 | Misses | Figure = link types short. The 5G port is set to send 400 Mb/s on a service that sends 25 to 45, so the queue never forms where it can help. A settings error. | Alt. T-11, S9 (no charge). | 0 | Meets | Priority |
|   | Requirements missed |   | Meridian |   |   | 7 |   |   |   | 0 |   |
|   |   |   | Tidewater |   |   | 6 |   |   |   | 1 |   |
| M-02 figure is the highest link load only. The result also needs a circuit and every building to survive the worst cut (sheet Links). Req. M-13 as bid is the base bid, as corrected is the corrected award figure. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alternates**

| Every priced alternate, taken or not |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change the blue numbers in column F to test another set. Every sheet recalculates. Column E is the bid as submitted (nothing taken). |   |   |   |   |   |   |   |   |
| Meridian numbers its alternates M-1 to M-17 and the Owner numbers its requirements M-01 to M-14. We write "Alt." and "Req." where they could be confused. |   |   |   |   |   |   |   |   |
| Meridian |   |   |   |   |   |   |   |   |
| Alt. | Description (bidder's words) | Weeks | Price each, \$ | As bid | Corrected set, qty | Cost in set, \$ | Decision | Reason |
| M-1 | WHF-RMP span: 10GBASE-LRM transceivers in place of 10GBASE-SR, existing multimode cable F-04 | 2 | 640 | 0 | 0 | 0 | Not taken | Does not work. LRM is good for 220 m on this fiber. The cable is 238 m (OSP-3, F-04). |
| M-2 | WHF-RMP span: 1000BASE-SX transceivers in place of 10GBASE-SR, existing multimode cable F-04; span runs at 1 Gb/s | 2 | -310 | 0 | 0 | 0 | Not taken | The optic reaches, but the span drops to 1 Gb/s. If the gate cable is cut, 1,532 Mb/s of class 1 and 2 must cross it: 153% against 85%. |
| M-3 | WHF-RMP span: patch through ADM on spare single-mode strands of F-05 and F-07, 10GBASE-LR | 3 | 2900 | 0 | 0 | 0 | Not taken | Both of RMP's ring connections would then run in DB-E1 and DB-E2. One cut there isolates RMP, so M-03 fails. |
| M-4 | WHF-RMP span: new 12-strand OS2 cable in spare innerduct of DB-D, 10GBASE-LR | 7 | 24900 | 0 | 1 | 24900 | Taken | Lowest-cost fix for M-09 that keeps the ring at 10 Gb/s in its own duct. New single-mode cable in the clear innerduct of DB-D. No digging, so no railroad permit. |
| M-5 | Deliver Palmetto Gulf circuit to the PRC telecom room by owner duct DB-F; locate RTR-2 at PRC; includes carrier non-recurring charge | 15 | 17600 | 0 | 1 | 17600 | Taken | Lowest-cost fix for M-05, and needed for M-02 and M-04. Second carrier enters from Channel Road at PRC. Shares nothing with Seminole. 15 weeks, carrier construction included. |
| M-6 | New duct bank and building entrance to ADM from Channel Road for the Palmetto Gulf circuit | 32 | 92000 | 0 | 0 | 0 | Not taken | Also separates the carriers, but needs 32 weeks against the 19 available, and costs \$74,400 more than Alt. M-5. |
| M-7 | Causeway Wireless 5G in place of the Palmetto Gulf circuit (60 months) | 4 | -68700 | 0 | 0 | 0 | Not taken | 5G sends 25 to 45 Mb/s here. Classes 1 and 2 need 440 Mb/s after the fiber circuit fails. No BGP or BFD, not guaranteed. |
| M-8 | Seminole circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,280) | 0 | -18600 | 0 | 1 | -18600 | Taken | With the two circuits sharing the load each runs at 44%. Either one alone carries classes 1 and 2 at 44%. |
| M-9 | Palmetto Gulf circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,250) | 0 | -17400 | 0 | 1 | -17400 | Taken | Same test as Alt. M-8. Rate is the same at PRC (Palmetto Gulf quote). |
| M-10 | Palmetto Gulf circuit at 500 Mb/s in place of 2 Gb/s (60 months at 1,010) | 0 | -31800 | 0 | 0 | 0 | Not taken | Saves \$14,400 more than Alt. M-9, but classes 1 and 2 would take 88% of 500 Mb/s after Seminole fails. Limit 85%. |
| M-11 | East Yard radio: 1+0 in place of 2+0, same antennas and channel (620 Mb/s maximum) | 0 | -13400 | 0 | 1 | -13400 | Taken | One carrier, 620 Mb/s: 66.5% in clear air, and 57% for classes 1 and 2 at the 99.99% point. Gives up D-2 (radio keeps working with one unit failed). |
| M-12 | NX-4448P: two 1900 W supplies in place of two 1100 W, price per switch | 2 | 2180 | 0 | 1 | 2180 | Taken | One switch only (GAT-SW1). It needs 1,140 W and one 1100 W supply gives 800 W. The other 13 switches need 785 W or less. |
| M-13 | Recorder attachment: 2x10GBASE-T, one per core switch, in place of 2x1000BASE-T | 1 | 1120 | 0 | 1 | 1120 | Taken | The recorder takes 1,492 Mb/s. On two 1 Gb/s links that is 75% in normal operation and 149% with one link lost. |
| M-14 | Essentials licence in place of Advanced, 18 devices | 0 | -21600 | 0 | 0 | 0 | Not taken | Removes BFD and unequal load sharing. Without BFD the fastest carrier timer is 30 s, so M-04 fails. |
| M-15 | Support next business day in place of 24x7 4-hour | 0 | -29500 | 0 | 0 | 0 | Not taken | Next business day support does not meet Req. M-11 (24 hours, every day, on site in 4 hours). |
| M-16 | On-site spares kit: one NX-4448P, one NX-RT620, one radio ODU, optics | 6 | 23800 | 0 | 0 | 0 | Not taken | Desirable D-1 only. The corrected award figure has \$5,159 of room. This costs \$23,800. |
| M-17 | Core uplink and ring transceivers and modules at 25 Gb/s in place of 10 Gb/s | 8 | 19700 | 0 | 0 | 0 | Not taken | Desirable D-3 only. Costs \$19,700. No campus link passes 35% at 10 Gb/s, even on an overstated count. |
|   | Meridian: net change from alternates |   |   |   |   | -3600 |   |   |
|   | Two alternates replacing the same item? |   |   |   |   | None |   |   |
|   | Longest lead time in the set, weeks |   |   |   |   | 15 |   |   |
| Tidewater |   |   |   |   |   |   |   |   |
| Alt. | Description (bidder's words) | Weeks | Price each, \$ | As bid | Corrected set, qty | Cost in set, \$ | Decision | Reason |
| T-1 | East Yard 80 GHz link: high-power radio heads, +4 dB transmit power | 8 | 5200 | 0 | 0 | 0 | Not taken | The link still sits behind the ship at Berth 2. At 63 mm/h it also reaches only 99.987%. |
| T-2 | East Yard 80 GHz link relocated to the GAT roof | 4 | 4300 | 0 | 0 | 0 | Not taken | Clears the ships, but at 63 mm/h the 80 GHz link reaches only 99.982% on the 3.6 km path. Would pass only on Tidewater's 42 mm/h (see Sensitivity). |
| T-3 | ADM roof: guyed mast to bring the radio antenna to 40 m above sea level | 14 | 31500 | 0 | 0 | 0 | Not taken | At 40 m the beam is 38.6 m up at the berth. It clears the 32 m hull top but not the 46 m masthead, and rain still fails it. Costs more than Alt. T-5. |
| T-4 | East Yard: 18 GHz licensed 1+0 from the ADM roof in place of 80 GHz (620 Mb/s maximum), incl. coordination and filing | 12 | 9600 | 0 | 0 | 0 | Not taken | Right band, wrong roof. From ADM the ship at Berth 2 still blocks it 56 hours a week. |
| T-5 | East Yard: 18 GHz licensed 1+0 from the GAT roof in place of 80 GHz (620 Mb/s maximum), incl. coordination and filing | 12 | 11900 | 0 | 1 | 11900 | Taken | Lowest-cost radio that meets M-06: clear of both berths, 620 Mb/s at 99.995%, load 57%. |
| T-6 | East Yard: 18 GHz licensed 2+0 from the GAT roof in place of 80 GHz (1,240 Mb/s maximum), incl. coordination and filing | 12 | 25300 | 0 | 0 | 0 | Not taken | Meets M-06 as Alt. T-5 does, for \$13,400 more. The second carrier is only D-2. |
| T-7 | Second duct bank and second 24-strand cable to each of GAT, PRC, WHF, RMP | 34 | 236000 | 0 | 0 | 0 | Not taken | Would meet M-03, but takes 34 weeks against the 19 available, and costs \$172,100 more than Alt. T-8. |
| T-8 | Close an inter-building ring: new OS2 cables GAT-PRC, PRC-WHF, WHF-RMP in owner ducts DB-B, DB-C, DB-D; each building uplinked two ways; G.8032 ring protection | 17 | 63900 | 0 | 1 | 63900 | Taken | Only fix for M-03 that can be built in time. Gives every building a second way out in a different duct. |
| T-9 | 10GBASE-LR in place of 10GBASE-ER, 20 transceivers | 0 | -11400 | 0 | 1 | -11400 | Taken | LR optics have no minimum loss on these short runs, and save \$11,400. |
| T-10 | 10 dB fixed attenuators on all 10GBASE-ER receivers | 1 | 1150 | 0 | 0 | 0 | Not taken | Adds 10 dB. With the fiber that makes 11.1 to 11.5 dB, over the 10.9 dB limit for ER. Also costs more than Alt. T-9. |
| T-11 | Palmetto Gulf 1 Gb/s circuit to the PRC telecom room by owner duct DB-F in place of 5G (60 months at 1,250 less 395); second edge at PRC; includes carrier non-recurring charge | 15 | 68900 | 0 | 1 | 68900 | Taken | Only way Tidewater offers to get a second circuit that can carry 440 Mb/s. Its own entrance at Channel Road. |
| T-12 | 5G plan: Business Max in place of Business Internet (60 months at 520 less 395) | 1 | 7500 | 0 | 0 | 0 | Not taken | Upload rises to 80 Mb/s at best. 440 Mb/s is needed. |
| T-13 | Seminole circuit at 1 Gb/s in place of 2 Gb/s (60 months at 1,280) | 0 | -18600 | 0 | 1 | -18600 | Taken | Works once the load is shared with Palmetto Gulf: 44% on each. |
| T-14 | Core peer-link at 2x25 Gb/s in place of 2x100 Gb/s; KX-6100 core in place of KX-8100 | 0 | -26800 | 0 | 1 | -26800 | Taken | The peer-link carries less than 3.5 Gb/s at worst, so 2 x 25 Gb/s is ample. Gives up D-3. The folder has no data sheet for KX-6100: we assume equal port count. |
| T-15 | SD-WAN Standard licence in place of Plus, two edges | 0 | -12400 | 0 | 0 | 0 | Not taken | Probe interval rises from 250 ms to 30 s and sessions are not kept. M-04 fails. |
| T-16 | Support next business day in place of 24x7 4-hour | 0 | -30700 | 0 | 0 | 0 | Not taken | Next business day support does not meet Req. M-11. |
| T-17 | On-site spares kit: one KX-3048U, one KX-SDW40, one radio head, optics | 6 | 22600 | 0 | 0 | 0 | Not taken | Desirable D-1 only. The corrected total is already over the limit. |
|   | Tidewater: net change from alternates |   |   |   |   | 87900 |   |   |
|   | Two alternates replacing the same item? |   |   |   |   | None |   |   |
|   | Longest lead time in the set, weeks |   |   |   |   | 17 |   |   |

**Sheet: Settings**

| No-charge configuration changes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Both bidders confirm configuration changes asked for in design review are free (clarification Q1, 8 September). 1 = in place. |   |   |   |   |   |   |
| No. | Bidder | Change | As bid | Corrected | For | Detail for the contract |
| S1 | Meridian | Remove the fixed (static) default route on RTR-1 and RTR-2 | 0 | 1 | M-04 | Delete "ip route 0.0.0.0 0.0.0.0 &lt;carrier&gt;" on both. The carrier's network box keeps the port up when its upstream fails, so the fixed route never drops, stays preferred over the learned one, and OSPF keeps sending traffic to the dead circuit. Use the BGP-learned default only. |
| S2 | Meridian | BFD on both carrier sessions, 300 ms x 3 | 0 | 1 | M-04 | Not in the submitted configuration. Both carriers offer it on request at no charge and it must be on each order. BGP timers to 10 / 30 s as the backstop. |
| S3 | Meridian | Stop advertising the public address block when the router loses the campus | 0 | 1 | M-04 | "network 192.0.2.0" rests on a static route that can stay valid through the default route. If RTR-1 loses CORE-A or its LAN cable, inbound traffic still goes to it. Tie the advertisement to the live campus route (object tracking). |
| S4 | Meridian | Share load across the two carrier circuits | 0 | 1 | M-01 | Needed with 1 Gb/s circuits. Classes 1 and 2 on Seminole and 3 and 4 on Palmetto Gulf gives 440 / 440 Mb/s. Each class falls over to the other circuit. The smaller share must stay between the limits on sheet Links. |
| S5 | Meridian | Shape each WAN port to the ordered rate, 1 Gb/s | 0 | 1 | M-14 | PM-WAN-2G shapes to 2,000,000,000. On a 1 Gb/s circuit the queues would never act. Change shape and bandwidth statements. |
| S6 | Meridian | Queue policy on the core-to-router and core-to-ADM ports | 0 | 1 | M-14 | Add "service-policy output PM-UPLINK" to CORE Te1/1/5, Te2/1/5 and the Te1/1/3 and Te2/1/3 uplinks. Also submit the PM-MARK policies, which the extract names but does not show. |
| S7 | Meridian | Power supplies on GAT-SW1 to redundant mode | 0 | 1 | M-07 | The extract shows "power supply mode combined". |
| S8 | Tidewater | Share load across the two carrier circuits | 0 | 1 | M-01 | Needed with Alt. T-13. As submitted every class prefers Seminole. |
| S9 | Tidewater | Shape each WAN port to the rate the circuit really delivers | 0 | 1 | M-14 | As submitted the 5G port is set to 400 Mb/s up. The carrier quotes 25 to 45. Goes away with Alt. T-11, then 1 Gb/s on both. |

**Sheet: Award**

| Award figures, five-year totals |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Base bids rebuilt line by line from the price forms of 4 September 2026. |   |   |   |   |   |   |
| Meridian base bid |   |   |   |   |   |   |
| Section | Part | Description | Qty | Unit | Unit price, \$ | Extended, \$ |
| Hardware | NX-9324R | Campus core switch, 24x1000BASE-T + 12xSFP+, dual PSU | 2 | ea | 12450 | 24900 |
| Hardware | NX-4448P | Access/ring switch 48x1G PoE++, 4xSFP+, stacking, 2x1100 W 208 V PSU | 14 | ea | 6385 | 89390 |
| Hardware | NX-RT620 | WAN edge router, 2xSFP+ 4x1G, dual PSU | 2 | ea | 10900 | 21800 |
| Hardware | NX-SFP-10G-SR | 10GBASE-SR transceiver | 2 | ea | 215 | 430 |
| Hardware | NX-SFP-10G-LR | 10GBASE-LR transceiver | 12 | ea | 395 | 4740 |
| Hardware | NX-STK-1M | Stacking cable, 1 m | 14 | ea | 95 | 1330 |
| Hardware | UPS-3000RT | UPS 3000 VA / 2700 W, 208 V, rack/tower | 7 | ea | 1985 | 13895 |
| Hardware | UPS-EBM | Extended battery module for UPS-3000RT | 16 | ea | 890 | 14240 |
| Radio | AV-18-2P | 18 GHz licensed radio, 2+0 cross-polar, 80 MHz, with 0.6 m antennas (GAT roof to EYD pole), installed and aligned | 1 | link | 46800 | 46800 |
| Radio | FCC-101 | Frequency coordination, Part 101 filing, 10-yr licence fees | 1 | lot | 3650 | 3650 |
| Services | INS-1 | Rack, stack, label, configure and cut over, 6 buildings | 1 | lot | 67900 | 67900 |
| Services | FIB-1 | Clean, terminate and test existing fiber, patching, 5 spans | 1 | lot | 8950 | 8950 |
| Services | CAT6A-1 | Copper horizontal cabling, new drops (terminated, tested) | 486 | drop | 196 | 95256 |
| Services | CAB-1 | Cabinets, PDUs, grounding and bonding | 9 | ea | 2740 | 24660 |
| Services | PM-1 | Project management, engineering, as-builts, training | 1 | lot | 31600 | 31600 |
| Five-year | LIC-ADV | Advanced software licence, 5-yr term, switches and routers | 18 | ea | 2050 | 36900 |
| Five-year | SUP-4H | Hardware support 24x7, 4-hour on site, 5 yr prepaid | 1 | lot | 54200 | 54200 |
| Five-year | WAN-C1-2G | Seminole Fiber Networks DIA/Ethernet 2 Gb/s, to ADM | 60 | month | 1590 | 95400 |
| Five-year | WAN-C2-2G | Palmetto Gulf Telecom Ethernet 2 Gb/s, to ADM | 60 | month | 1540 | 92400 |
|   |   | Base bid, five-year total |   |   |   | 728441 |
| Tidewater base bid |   |   |   |   |   |   |
| Section | Part | Description | Qty | Unit | Unit price, \$ | Extended, \$ |
| Hardware | KX-8100 | Campus core switch, 24x10G SFP+ + 8x100G, dual PSU, MLAG pair | 2 | ea | 27900 | 55800 |
| Hardware | KX-100G-LR4 | 100GBASE-LR4 transceiver for core peer-link | 4 | ea | 2350 | 9400 |
| Hardware | KX-3048U | Access switch 48x1G PoE++, 4xSFP+, 2x1900 W 208 V PSU | 14 | ea | 6840 | 95760 |
| Hardware | KX-SDW40 | SD-WAN edge, HA pair member, 4x10G, 1x5G modem slot | 2 | ea | 8950 | 17900 |
| Hardware | KX-SFP-10ER | 10GBASE-ER transceiver, building uplinks (both ends) | 20 | ea | 985 | 19700 |
| Hardware | UPS-3000RT | UPS 3000 VA / 2700 W, 208 V, rack/tower | 7 | ea | 1985 | 13895 |
| Hardware | UPS-EBM | Extended battery module for UPS-3000RT | 16 | ea | 890 | 14240 |
| Radio | MW-80-10G | 80 GHz radio link, 10 Gb/s, 0.6 m antennas (ADM roof to EYD pole), installed and aligned | 1 | link | 27400 | 27400 |
| Radio | FCC-70/80 | 70/80 GHz nationwide licence and link registration | 1 | lot | 450 | 450 |
| Cabling | OS2-24 | New 24-strand OS2 cable, ADM to GAT, PRC, WHF, RMP, one cable per building, pulled in existing owner duct, terminated, tested | 4 | run | 13900 | 55600 |
| Services | INS-1 | Install, configure, migrate and cut over, 6 buildings | 1 | lot | 54900 | 54900 |
| Services | CAT6A-1 | Copper horizontal cabling, new drops (terminated, tested) | 486 | drop | 196 | 95256 |
| Services | CAB-1 | Cabinets, PDUs, grounding and bonding | 9 | ea | 2740 | 24660 |
| Services | PM-1 | Project management, engineering, as-builts, training | 1 | lot | 24600 | 24600 |
| Five-year | LIC-SDW | SD-WAN Plus licence, 5-yr term, per edge | 2 | ea | 12600 | 25200 |
| Five-year | LIC-SW | Switch software subscription, 5-yr term | 16 | ea | 1150 | 18400 |
| Five-year | SUP-4H | Hardware support 24x7, 4-hour on site, 5 yr prepaid | 1 | lot | 56900 | 56900 |
| Five-year | WAN-C1-2G | Seminole Fiber Networks DIA/Ethernet 2 Gb/s, to ADM | 60 | month | 1590 | 95400 |
| Five-year | WAN-5G | Causeway Wireless 5G Business Internet, to ADM | 60 | month | 395 | 23700 |
|   |   | Base bid, five-year total |   |   |   | 729161 |
| Award figure (Req. M-13) |   |   |   |   |   |   |
|   |   | Item |   |   | Meridian | Tidewater |
|   |   | Base bid |   |   | 728441 | 729161 |
|   |   | Alternates in the corrected set (sheet Alternates) |   |   | -3600 | 87900 |
|   |   | Corrected award figure |   |   | 724841 | 817061 |
|   |   | Limit, Req. M-13 |   |   | 730000 | 730000 |
|   |   | Room under the limit (red = over) |   |   | 5159 | -87061 |
|   |   | Corrected figure within the limit? |   |   | Yes | No |
| How the corrected figure is made up |   |   |   |   |   |   |
|   |   | Item |   |   | Meridian | Tidewater |
|   |   | Alternates that add cost |   |   | 45800 | 144700 |
|   |   | Alternates that save cost |   |   | -49400 | -56800 |
|   |   | Figure with the corrections and none of the savings |   |   | 774241 | 873861 |
|   |   | Savings needed to reach the limit |   |   | 44241 | 143861 |

… (11 more rows in the original file)

**Sheet: Options**

| Why these sets are the lowest cost |   |   |   |   |   |
|---|---|---|---|---|---|
| Each item of scope can be changed only by the alternates listed under it. We test every choice, then take the cheapest that meets the requirement. Tests assume the no-charge settings are in place. |   |   |   |   |   |
| Meridian |   |   |   |   |   |
| Item | Choice | Change, \$ | Deciding fact | Passes? | Cheapest that passes, \$ |
| WHF-RMP span | As bid (SR on F-04) | 0 | Outside IEEE limit (M-09) | No | 24900 |
|   | M-1 | 640 | 220 m limit (M-09) | No |   |
|   | M-2 | -310 | 1,532 Mb/s on 1 Gb/s after a cut (M-02) | No |   |
|   | M-3 | 2900 | Both RMP spans in DB-E1 and DB-E2 (M-03). Put 1 on Alt. M-3 and 0 on Alt. M-4 in Alternates to see it | No |   |
|   | M-4 | 24900 | Own duct, 10 Gb/s, 7 weeks | Yes |   |
| Second carrier: route | As bid, to ADM | 0 | Shared ducts (M-05) | No | 17600 |
|   | M-5 | 17600 | Separate, 15 weeks | Yes |   |
|   | M-6 | 92000 | Separate, 32 weeks (Req. M-12) | No |   |
| Second carrier: rate | As bid, 2 Gb/s | 0 | 22% after Seminole fails | Yes | -17400 |
|   | Alt. M-9, 1 Gb/s | -17400 | 44% | Yes |   |
|   | Alt. M-10, 500 Mb/s | -31800 | 88% (M-02) | No |   |
|   | Alt. M-7, 5G (saves the route cost too) | -68700 | 978% (M-02) | No |   |
| Seminole rate | As bid, 2 Gb/s | 0 | Meets | Yes | -18600 |
|   | Alt. M-8, 1 Gb/s, with Alt. M-9 | -18600 | 44% shared, 44% alone | Yes |   |
| East Yard radio | As bid, 2+0 | 0 | Meets | Yes | -13400 |
|   | Alt. M-11, 1+0 | -13400 | 66.5% in clear air, 57% at the 99.99% point | Yes |   |
| Gate switch supplies | As bid, 2 x 1100 W | 0 | 1,140 W on 800 W (M-07) | No | 2180 |
|   | Alt. M-12, one switch | 2180 | 1,140 W on 1,520 W | Yes |   |
| Recorder links | As bid, 2 x 1 Gb/s | 0 | 75% and 149% (M-01, M-02) | No | 1120 |
|   | Alt. M-13, 2 x 10 Gb/s | 1120 | 7% and 15% | Yes |   |
| Licence | As bid, Advanced | 0 | BFD included | Yes | 0 |
|   | Alt. M-14, Essentials | -21600 | No BFD: 30 s (M-04) | No |   |
| Support | As bid, 4 h | 0 | Meets Req. M-11 | Yes | 0 |
|   | M-15 | -29500 | Next business day (Req. M-11) | No |   |
| Extras | None | 0 | No mandatory requirement needs them | Yes | 0 |
|   | Alt. M-16, spares | 23800 | D-1 only | Yes |   |
|   | Alt. M-17, 25 Gb/s | 19700 | D-3 only | Yes |   |
|   | Lowest possible net change |   |   |   | -3600 |
|   | Net change in the corrected set (sheet Alternates) |   | Same: the set chosen is the lowest cost |   | -3600 |
|   | Lowest corrected five-year total |   |   |   | 724841 |
| Tidewater |   |   |   |   |   |
| Item | Choice | Change, \$ | Deciding fact | Passes? | Cheapest that passes, \$ |
| Paths to buildings | As bid, one cable each | 0 | Two buildings lost in one cut (M-03) | No | 63900 |
|   | T-7 | 236000 | 34 weeks (Req. M-12) | No |   |
|   | T-8 | 63900 | Second way out of every building, 17 weeks | Yes |   |
| Uplink optics | As bid, ER | 0 | Too strong (M-09) | No | -11400 |
|   | Alt. T-9, LR | -11400 | Within limits | Yes |   |
|   | Alt. T-10, attenuators | 1150 | Over 10.9 dB (M-09) | No |   |
| East Yard radio | As bid, 80 GHz, ADM | 0 | Ships and rain | No | 11900 |
|   | T-1 | 5200 | Ships and rain | No |   |
|   | T-2 | 4300 | Rain | No |   |
|   | Alt. T-1 and Alt. T-2 | 9500 | Rain | No |   |
|   | T-3 | 31500 | Ship's masts and rain | No |   |
|   | T-4 | 9600 | Ships | No |   |
|   | T-5 | 11900 | Meets | Yes |   |
|   | T-6 | 25300 | Meets | Yes |   |
| Second carrier | As bid, 5G 400 | 0 | 978% (M-02) | No | 68900 |
|   | T-12 | 7500 | 550% (M-02) | No |   |
|   | T-11 | 68900 | 44%, separate entrance, 15 weeks | Yes |   |
| Seminole rate | As bid, 2 Gb/s | 0 | Meets | Yes | -18600 |
|   | Alt. T-13, 1 Gb/s, with Alt. T-11 | -18600 | 44% shared, 44% alone | Yes |   |
| Core switches | As bid | 0 | Meets | Yes | -26800 |
|   | T-14 | -26800 | 14% of one 25 Gb/s link at most | Yes |   |
| Licence | As bid, Plus | 0 | 0.75 s detection | Yes | 0 |
|   | Alt. T-15, Standard | -12400 | 30 s probes (M-04) | No |   |
| Support | As bid, 4 h | 0 | Meets Req. M-11 | Yes | 0 |

… (6 more rows in the original file)

**Sheet: Loads**

| Year 5 busy-hour loads, Mb/s |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts x rate per unit, toward ADM (the busier direction). All units run at once, as Rev 3 says. |   |   |   |   |   |   |   |   |
| Building | Name | Class 1 | Class 2 | Class 3 | Class 4 | Classes 1 + 2 | All classes | Note |
| ADM | Administration Building | 44 | 196 | 72 | 0 | 240 | 312 |   |
| GAT | Gate Complex | 281 | 260 | 10 | 0 | 541 | 551 |   |
| PRC | Processing Shops | 52.4 | 260 | 52 | 150 | 312.4 | 514.4 |   |
| WHF | Wharf Office | 35.6 | 288 | 12 | 30 | 323.6 | 365.6 |   |
| RMP | Rail Ramp Office | 124.8 | 184 | 16 | 0 | 308.8 | 324.8 |   |
| EYD | East Yard (off-terminal) | 51.4 | 304 | 12 | 45 | 355.4 | 412.4 | Crosses the radio, then the gate building |
| Total |   | 589.2 | 1492 | 174 | 225 | 2081.2 | 2480.2 | Class 2 total is the recorder load: every camera, continuous |
| WAN |   |   |   |   |   |   |   |   |
| Direction |   | Class 1 | Class 2 | Class 3 | Class 4 | Classes 1 + 2 | All classes |   |
| Out | Terminal to carrier | 248 | 192 | 60 | 380 | 440 | 880 |   |
| In | Carrier to terminal | 100 | 0 | 310 | 0 | 100 | 410 |   |
| Derived |   |   |   |   |   |   |   |   |
| Key | Item | Mb/s |   |   |   |   |   |   |
| cut | Classes 1+2 crossing WHF-RMP if the ADM-GAT cable is cut (GAT, EYD, PRC, WHF) | 1532.4 |   |   |   |   |   |   |
| bnd | Upper bound on one campus link, all classes: all sites outside ADM, plus all WAN traffic both ways | 3458.2 |   |   |   |   |   |   |
| bnd12 | Same bound, classes 1 and 2 | 2381.2 |   |   |   |   |   |   |
| eneed | Radio rate East Yard needs at the 99.99% point (classes 1+2 at 85%) | 418.118 |   |   |   |   |   |   |
| eneed1 | Radio rate East Yard needs in clear air (all classes at 70%) | 589.143 |   |   |   |   |   |   |

**Sheet: Links**

| M-01 and M-02: link loading |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Limits are 70% in normal operation (all classes) and 85% after any one failure (classes 1 and 2). |   |   |   |   |   |   |
| A. What is installed, Mb/s |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| Seminole circuit |   | 2000 | 1000 | 2000 | 1000 | Carrier quote |
| Second circuit, sending |   | 2000 | 1000 | 45 | 1000 | 5G at the top of the carrier's quoted upload range, 25 to 45 Mb/s (80 for Business Max) |
| Second circuit, receiving |   | 2000 | 1000 | 400 | 1000 |   |
| Load shared between circuits? (1 = yes) |   | 0 | 1 | 0 | 1 | Sheet Settings. As submitted, both designs send everything by Seminole and keep the second in reserve |
| Recorder, both links together |   | 2000 | 20000 | 20000 | 20000 | Meridian CORE config: Gi1/0/11 and Gi2/0/11. Tidewater: ae20, 10g |
| WHF-RMP span |   | 10000 | 10000 | 10000 | 10000 | Meridian ring. For Tidewater, the Alt. T-8 ring span if taken |
| Other campus links, each |   | 10000 | 10000 | 10000 | 10000 | 10 Gb/s in both designs |
| B. Normal operation, all four classes (M-01) |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| Share of WAN traffic on Seminole |   | 1 | 0.5 | 1 | 0.5 | Split in proportion to rate when sharing |
| Seminole circuit, sending | 0.7 | 0.44 | 0.44 | 0.44 | 0.44 | 880 Mb/s out, 410 in. Sending is the busier direction |
| Second circuit, sending | 0.7 | 0 | 0.44 | 0 | 0.44 |   |
| Recorder links | 0.7 | 0.746 | 0.0746 | 0.0746 | 0.0746 | 1,492 Mb/s of camera video, split evenly. Any uneven split is worse |
| Busiest campus link, upper bound | 0.7 | 0.3458 | 0.3458 | 0.3458 | 0.3458 | Deliberately overstated: every building and all WAN traffic on one link |
| East Yard radio, clear air | 0.7 | 0.3326 | 0.6652 | 0.0412 | 0.6652 | 412 Mb/s, all classes |
| Highest | 0.7 | 0.746 | 0.6652 | 0.44 | 0.6652 |   |
| M-01 |   | Misses | Meets | Meets | Meets |   |
| C. After one failure, classes 1 and 2 (M-02) |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| Seminole lost: second circuit, sending | 0.85 | 0.22 | 0.44 | 9.7778 | 0.44 | 440 Mb/s must still go out: 248 class 1 and 192 class 2 |
| Seminole lost: second circuit, receiving | 0.85 | 0.05 | 0.1 | 0.25 | 0.1 | 100 Mb/s |
| Second circuit lost: Seminole, sending | 0.85 | 0.22 | 0.44 | 0.22 | 0.44 |   |
| One recorder link or core switch lost | 0.85 | 1.492 | 0.1492 | 0.1492 | 0.1492 | All cameras on the link that is left |
| ADM-GAT cut: WHF-RMP span | 0.85 | 0.1532 | 0.1532 | 0 | 0.1532 | GAT, East Yard, PRC and WHF go the long way round. Tidewater as bid has no such span |
| Busiest campus link, upper bound | 0.85 | 0.2381 | 0.2381 | 0.2381 | 0.2381 |   |
| Highest | 0.85 | 1.492 | 0.44 | 9.7778 | 0.44 |   |
| Carrier circuits left after the worst duct cut | 1 | 0 | 1 | 1 | 1 | Sheet Routes. Zero means classes 1 and 2 stop at the property line |
| Buildings cut off by the worst duct cut | 0 | 0 | 0 | 2 | 0 | Sheet Routes |
| M-02 |   | Misses | Meets | Misses | Meets |   |
| D. Useful extras |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| All four classes on one circuit after the other is lost |   | 0.44 | 0.88 | 19.5556 | 0.88 | Not a requirement. Under 100% means photo sets still go out while a circuit is down |
| Smallest Seminole share that keeps the second circuit at 70% |   | 0 | 0.2045 | 0.9642 | 0.2045 | Load sharing must stay between these two figures |
| Largest Seminole share that keeps Seminole at 70% |   | 1 | 0.7955 | 1 | 0.7955 |   |

**Sheet: Routes**

| M-03 and M-05: what each duct bank carries, and what one cut does |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = the link runs in that section. For each section, the lower rows remove every link in it and count who is left. A cut to one cable is always less severe than a cut to its duct. |   |   |   |   |   |   |   |   |   |   |   |
| Count the WHF-RMP span as working before M-09 is fixed? (1 = yes) |   |   |   |   |   |   | 1 | Set to 0 and Meridian as bid also misses M-03: the ring would not close. |   |   |   |
| Meridian as bid |   |   |   |   |   |   |   |   |   |   |   |
| Link | In design | DB-A1 | DB-A2 | DB-B | DB-C | DB-D | DB-E1 | DB-E2 | DB-F | DB-G | Source |
| ADM-GAT | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | F-01 |
| GAT-PRC | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | F-02 |
| PRC-WHF | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | F-03 |
| WHF-RMP | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | F-04, or the new Alt. M-4 cable in DB-D |
| RMP-ADM | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | F-05 |
| Seminole circuit | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Seminole quote: MH-1, owner duct past the gate to ADM |
| Second circuit | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Palmetto quote: MH-1 to ADM, or MH-9 and DB-F to PRC (Alt. M-5) |
| If this section is cut: |   |   |   |   |   |   |   |   |   |   |   |
| GAT still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| PRC still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| WHF still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| RMP still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Buildings cut off | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M-03: must be 0 everywhere |
| Carrier circuits left | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | M-02: must be 1 or more everywhere |
| Both circuits in section | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M-05: must be 0 everywhere. DB-A1 and DB-A2 also mean shared manholes MH-1 and MH-2 and the one ADM north entrance |
| Meridian corrected |   |   |   |   |   |   |   |   |   |   |   |
| Link | In design | DB-A1 | DB-A2 | DB-B | DB-C | DB-D | DB-E1 | DB-E2 | DB-F | DB-G | Source |
| ADM-GAT | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | F-01 |
| GAT-PRC | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | F-02 |
| PRC-WHF | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | F-03 |
| WHF-RMP | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | F-04, or the new Alt. M-4 cable in DB-D |
| RMP-ADM | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | F-05 |
| Seminole circuit | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Seminole quote: MH-1, owner duct past the gate to ADM |
| Second circuit | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | Palmetto quote: MH-1 to ADM, or MH-9 and DB-F to PRC (Alt. M-5) |
| If this section is cut: |   |   |   |   |   |   |   |   |   |   |   |
| GAT still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| PRC still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| WHF still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| RMP still connected |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Buildings cut off | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M-03: must be 0 everywhere |
| Carrier circuits left | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | M-02: must be 1 or more everywhere |
| Both circuits in section | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M-05: must be 0 everywhere. DB-A1 and DB-A2 also mean shared manholes MH-1 and MH-2 and the one ADM north entrance |
| Tidewater as bid |   |   |   |   |   |   |   |   |   |   |   |
| Link | In design | DB-A1 | DB-A2 | DB-B | DB-C | DB-D | DB-E1 | DB-E2 | DB-F | DB-G | Source |
| ADM-GAT | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Proposal, section B. One 24-strand cable holds both uplinks. Reads 0 if Alt. T-7 adds a second duct |
| ADM-PRC | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | as above |
| ADM-RMP | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | as above |
| ADM-WHF | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | as above |
| GAT-PRC | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | T-8 |
| PRC-WHF | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | T-8 |
| WHF-RMP | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | T-8 |
| Seminole circuit | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Seminole quote |
| Second circuit | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5G antenna on ADM roof, or Palmetto at PRC (Alt. T-11) |
| If this section is cut: |   |   |   |   |   |   |   |   |   |   |   |
| GAT still connected |   | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| PRC still connected |   | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| WHF still connected |   | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |   |
| RMP still connected |   | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |   |
| Buildings cut off | 2 | 0 | 2 | 1 | 0 | 0 | 2 | 1 | 0 | 1 | M-03: must be 0 everywhere |
| Carrier circuits left | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | M-02: must be 1 or more everywhere |
| Both circuits in section | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | M-05: must be 0 everywhere. DB-A1 and DB-A2 also mean shared manholes MH-1 and MH-2 and the one ADM north entrance |
| Tidewater corrected |   |   |   |   |   |   |   |   |   |   |   |
| Link | In design | DB-A1 | DB-A2 | DB-B | DB-C | DB-D | DB-E1 | DB-E2 | DB-F | DB-G | Source |
| ADM-GAT | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Proposal, section B. One 24-strand cable holds both uplinks. Reads 0 if Alt. T-7 adds a second duct |
| ADM-PRC | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | as above |

… (16 more rows in the original file)

**Sheet: Failover**

| M-04: seconds until class 1 resumes, both directions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "No recovery" means traffic stays down until someone changes the configuration or repairs the plant. |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| Fast detection: interval x losses, s |   | 0.9 | 0.9 | 0.75 | 0.75 | Carrier BFD 300 ms x 3. Tidewater probe 250 ms x 3 (Plus licence), 30 s (Standard) |
| Fastest carrier timer without BFD, s |   | 30 | 30 |   |   | Both fiber quotes: hold timer no lower than 30 s |
| Allowance for routes to change after detection, s |   | 0.2 | 0.2 | 0.2 | 0.2 | Our figure. Meridian OSPF starts its recalculation after 50 ms. To be proved by test |
| Failures |   |   |   |   |   |   |
| Item | Limit | Meridian as bid | Meridian corrected | Tidewater as bid | Tidewater corrected | Basis |
| Campus cable, port or optic fails (building still has a path) | 2 | 0.2 | 0.2 | 0.2 | 0.2 | Meridian: loss of light, OSPF. Tidewater: second uplink already active |
| Seminole fails beyond its box on the property | 2 | No recovery | 1.1 | Not carried | 0.95 | Meridian as bid: port stays up, fixed route keeps all outbound traffic on the dead circuit. Tidewater as bid: switches in under 1 s, but class 1 needs 248 Mb/s and 5G sends 45 at best |
| Seminole router loses its core switch or LAN cable: inbound | 2 | No recovery | 1.1 | Not carried | 0.95 | Meridian as bid: RTR-1 goes on advertising the address block, so inbound traffic goes to a router that cannot deliver it |
| Worst duct bank cut (DB-A2) | 2 | No recovery | 1.1 | No recovery | 0.95 | Meridian as bid: both carriers lost. Tidewater as bid: GAT and PRC cut off |
| Worst case | 2 | No recovery | 1.1 | No recovery | 0.95 |   |
| M-04 |   | Misses | Meets | Misses | Meets |   |
| Two things the folder cannot settle, so they become acceptance tests. (1) How fast each carrier's own network withdraws the failed route for inbound traffic. (2) How fast the Meridian core pair and building stacks hand over when the controlling switch fails; the submission gives no time for it. |   |   |   |   |   |   |

**Sheet: Radio**

| M-06: the East Yard link, ships and rain |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Our rebuild of both path reports. At the bidders' own rain rates it returns the bidders' own availability figures. |   |   |   |   |   |   |   |   |
| A. Path and ships |   |   |   |   |   |   |   |   |
| Item | ADM roof | GAT tower | ADM, 40 m mast | Basis |   |   |   |   |
| East, m | 620 | 410 | 620 | C-101 building schedule |   |   |   |   |
| North, m | 240 | 980 | 240 | C-101 |   |   |   |   |
| Antenna height, m above sea level | 26 | 27 | 40 | C-101; Alt. T-3 |   |   |   |   |
| East Yard pole 7: east, north, height, m | 3990 | 640 | 28 | C-101 |   |   |   |   |
| Quay line east; Berth 2 from north, to north, m | 1000 | 250 | 480 | C-101, plan view read to the grid. Berth length 230 m agrees with the berth schedule |   |   |   |   |
| Berth 2 ship: length, beam, top of hull, m | 200 | 36 | 32 | C-101 berth schedule, pure car and truck carrier. Masthead 46 m |   |   |   |   |
| Berth 2 calls a week; hours alongside; masthead, m | 4 | 14 | 46 | Owner Requirements, section 1 |   |   |   |   |
| Path length, km | 3.3937 | 3.5961 | 3.3937 | Agrees with both path reports (3.39 and 3.60 km) |   |   |   |   |
| Where the beam crosses the quay line, north, m | 285.104 | 923.966 | 285.104 | Berth 2 runs from 250 to 480. Berth 1 ends at 230 |   |   |   |   |
| Where it leaves the ship's side, north, m | 289.377 | 920.548 | 289.377 | 36 m beam |   |   |   |   |
| Beam height at the quay line, m | 26.2255 | 27.1648 | 38.6469 | The hull top is at 32 m, or higher at high water |   |   |   |   |
| Berth length the ship covers wherever it lies, north from / to | 280 | 450 |   | A 200 m ship in a 230 m berth always covers this stretch. The ADM beam falls inside it by 5 m |   |   |   |   |
| Hull in the way? | Blocked | Clear | Masts in path | Compares beam position and height with the ship |   |   |   |   |
| Hours a week blocked | 56 | 0 | 0 | 4 calls x 14 hours |   |   |   |   |
| Share of the year blocked | 0.3333 | 0 | 0 | M-06 allows 0.01%, about 53 minutes a year |   |   |   |   |
| B. Rain (ITU-R P.530-17 and P.838-3, the method both bidders used) |   |   |   |   |   |   |   |   |
| Rain rate used for this site, mm/h, 0.01% of the year | 63 | Tidewater used 42, Meridian used 63, for the same town. We apply the heavier one to both. Change it here to test. |   |   |   |   |   |   |
| Item | 80 GHz, ADM | 80 GHz, GAT | 18 GHz, GAT | 80 GHz ADM at 42 | 18 GHz GAT at 95 |   |   |   |
| Rain rate, mm/h | 63 | 63 | 63 | 42 | 95 |   |   |   |
| Frequency, GHz | 83.5 | 83.5 | 18.7 | 83.5 | 18.7 |   |   |   |
| Path, km | 3.3937 | 3.5961 | 3.5961 | 3.3937 | 3.5961 |   |   |   |
| k | 1.2093 | 1.2093 | 0.0836 | 1.2093 | 0.0836 |   |   |   |
| alpha | 0.6965 | 0.6965 | 0.9957 | 0.6965 | 0.9957 |   |   |   |
| Rain loss per km, dB | 21.6658 | 21.6658 | 5.1738 | 16.3353 | 7.788 |   |   |   |
| Effective path factor | 0.729 | 0.7109 | 0.8313 | 0.7536 | 0.7899 |   |   |   |
| Rain loss exceeded 0.01% of the year, dB | 53.5975 | 55.3859 | 15.4665 | 41.7774 | 22.1233 |   |   |   |
| C0 | 0.4947 | 0.4947 | 0.2611 | 0.4947 | 0.2611 |   |   |   |
| C1 | 0.0919 | 0.0919 | 0.1042 | 0.0919 | 0.1042 |   |   |   |
| C2 | 0.6989 | 0.6989 | 0.6267 | 0.6989 | 0.6267 |   |   |   |
| C3 | 0.0905 | 0.0905 | 0.0681 | 0.0905 | 0.0681 |   |   |   |
| C. 80 GHz availability by rate, rain only, % |   |   |   |   |   |   |   |   |
| Alt. T-1 extra power, dB | 4 |   |   |   |   |   |   |   |
| Extra loss from GAT (Alt. T-2), longer path, dB | 0.5868 |   |   |   |   |   |   |   |
| Modulation | Mb/s | Fade margin, dB | As bid (ADM) | With Alt. T-1 | With Alt. T-2 | Alt. T-1 and Alt. T-2 | As bid at 42 mm/h | Tidewater's own figure |
| QPSK, 500 MHz | 800 | 45 | 99.9837 | 99.9871 | 99.9817 | 99.9854 | 99.9921 | 99.9921 |
| QPSK | 3200 | 36.9 | 99.9731 | 99.9792 | 99.9698 | 99.9766 | 99.9858 | 99.9859 |
| 16QAM | 6400 | 28.4 | 99.9512 | 99.9636 | 99.9452 | 99.9591 | 99.9723 | 99.9724 |
| 64QAM | 8500 | 20.9 | 99.9083 | 99.9355 | 99.8967 | 99.9275 | 99.9448 | 99.945 |
| 128QAM | 10000 | 16.4 | 99.8549 | 99.9038 | 99.8355 | 99.8916 | 99.9094 | 99.9099 |
| D. 18 GHz availability by rate, rain only, %, from GAT, one carrier |   |   |   |   |   |   |   |   |
| Modulation | Mb/s, 1 carrier | Mb/s, 2 carriers | Fade margin, dB | At site rain rate | At 95 mm/h | Meridian's own figure |   |   |
| QPSK | 116 | 232 | 50.9 | 99.999 | 99.999 | &gt; 99.999 |   |   |
| 16QAM | 235 | 470 | 43.9 | 99.999 | 99.999 | &gt; 99.999 |   |   |
| 64QAM | 362 | 724 | 36.4 | 99.999 | 99.998 | &gt; 99.999 |   |   |
| 128QAM | 430 | 860 | 32.4 | 99.999 | 99.997 | &gt; 99.999 |   |   |
| 256QAM | 495 | 990 | 28.4 | 99.9988 | 99.9953 | 99.9988 |   |   |
| 512QAM | 556 | 1112 | 23.9 | 99.9975 | 99.992 | 99.9975 |   |   |
| 1024QAM | 620 | 1240 | 19.9 | 99.9953 | 99.9867 | 99.9953 |   |   |
| E. Every East Yard option against M-06 |   |   |   |   |   |   |   |   |
| Option | Clear-air Mb/s | Clear-air load, all classes | Rate held 99.99%, rain, Mb/s | Classes 1+2 as share of it | Rain availability at a sufficient rate, % | Share blocked by ship | Availability, rain and ship, % | Meets? |
| Meridian base, 18 GHz 2+0, GAT | 1240 | 0.3326 | 1240 | 0.2866 | 99.999 | 0 | 99.999 | Meets |
| Alt. M-11, 18 GHz 1+0, GAT | 620 | 0.6652 | 620 | 0.5732 | 99.999 | 0 | 99.999 | Meets |
| Tidewater base, 80 GHz, ADM | 10000 | 0.0412 | 0 | none | 99.9837 | 0.3333 | 66.6558 | Misses |
| Alt. T-1, high power, ADM | 10000 | 0.0412 | 0 | none | 99.9871 | 0.3333 | 66.6581 | Misses |
| Alt. T-2, 80 GHz, GAT | 10000 | 0.0412 | 0 | none | 99.9817 | 0 | 99.9817 | Misses |
| Alt. T-1 and Alt. T-2 | 10000 | 0.0412 | 0 | none | 99.9854 | 0 | 99.9854 | Misses |

… (19 more rows in the original file)

**Sheet: Power**

| M-07, M-08 and Req. M-10: switch power, batteries and spare ports |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch loading is the same in both bids (Meridian section 7, Tidewater section F). PoE is at class allocation, not measured draw. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. One supply failed (M-07) and ports (Req. M-10) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch | CAM-F | CAM-Z | OCR | RDR | KSK | AP | PHN | WKS | PHS | Ports used | Spare of 48 | PoE needed, W | Meridian as bid, W | Meridian corrected, W | Tidewater, W |
| ADM-SW1 | 22 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 24 | 458.8 | 800 | 800 | 1520 |
| ADM-SW2 | 0 | 0 | 0 | 0 | 0 | 5 | 20 | 18 | 0 | 43 | 5 | 365 | 800 | 800 | 1520 |
| ADM-SW3 | 0 | 0 | 0 | 0 | 0 | 5 | 20 | 18 | 0 | 43 | 5 | 365 | 800 | 800 | 1520 |
| GAT-SW1 | 0 | 10 | 10 | 8 | 8 | 0 | 0 | 0 | 0 | 36 | 12 | 1140 | 800 | 1520 | 1520 |
| GAT-SW2 | 20 | 0 | 0 | 0 | 0 | 5 | 10 | 5 | 0 | 40 | 8 | 603 | 800 | 800 | 1520 |
| PRC-SW1 | 10 | 1 | 0 | 2 | 0 | 4 | 8 | 8 | 3 | 36 | 12 | 510 | 800 | 800 | 1520 |
| PRC-SW2 | 10 | 1 | 0 | 2 | 0 | 4 | 8 | 9 | 3 | 37 | 11 | 510 | 800 | 800 | 1520 |
| PRC-SW3 | 10 | 0 | 0 | 0 | 0 | 4 | 8 | 9 | 4 | 35 | 13 | 390 | 800 | 800 | 1520 |
| WHF-SW1 | 13 | 4 | 0 | 3 | 0 | 4 | 3 | 3 | 1 | 31 | 17 | 731.2 | 800 | 800 | 1520 |
| WHF-SW2 | 13 | 4 | 0 | 3 | 0 | 4 | 3 | 3 | 1 | 31 | 17 | 731.2 | 800 | 800 | 1520 |
| RMP-SW1 | 9 | 2 | 2 | 4 | 0 | 3 | 4 | 4 | 0 | 28 | 20 | 601.6 | 800 | 800 | 1520 |
| RMP-SW2 | 9 | 2 | 2 | 4 | 0 | 3 | 4 | 4 | 0 | 28 | 20 | 601.6 | 800 | 800 | 1520 |
| EYD-SW1 | 14 | 4 | 0 | 3 | 2 | 5 | 2 | 3 | 2 | 35 | 13 | 784.6 | 800 | 800 | 1520 |
| EYD-SW2 | 14 | 4 | 0 | 3 | 2 | 5 | 2 | 3 | 1 | 34 | 14 | 784.6 | 800 | 800 | 1520 |
| Total | 144 | 34 | 14 | 32 | 12 | 51 | 92 | 87 | 15 | 481 | 191 | 8576.6 |   |   |   |
| Rev 3 | 144 | 34 | 14 | 32 | 12 | 51 | 92 | 87 | 15 | Agrees |   |   |   |   |   |
| Short switches | Switches that cannot power every endpoint on one supply |   |   |   |   |   |   |   |   |   |   |   | 1 | 0 | 0 |
| The gate building needs 1,743 W over two switches. Two 800 W supplies give 1,600 W, so moving plugs between switches cannot fix it. One 1900 W pair on GAT-SW1 does. EYD-SW1 and SW2 are within 16 W of the 800 W limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Spare ports by building (Req. M-10), both bids |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building | Ports | Used | Spare | Spare % |   |   |   |   |   |   |   |   |   |   |   |
| ADM | 144 | 110 | 34 | 0.2361 |   |   |   |   |   |   |   |   |   |   |   |
| GAT | 96 | 76 | 20 | 0.2083 |   |   |   |   |   |   |   |   |   |   |   |
| PRC | 144 | 108 | 36 | 0.25 |   |   |   |   |   |   |   |   |   |   |   |
| WHF | 96 | 62 | 34 | 0.3542 |   |   |   |   |   |   |   |   |   |   |   |
| RMP | 96 | 56 | 40 | 0.4167 |   |   |   |   |   |   |   |   |   |   |   |
| EYD | 96 | 69 | 27 | 0.2812 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest |   |   |   | 0.2083 |   |   |   |   |   |   |   |   |   |   |   |
| C. Battery time (M-08) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Runtime, min | 1,000 W | 1,500 W | 2,000 W | 2,500 W |   |   |   |   |   |   |   |   |   |   |   |
| Load, W | 1000 | 1500 | 2000 | 2500 |   |   |   |   |   |   |   |   |   |   |   |
| 2 battery modules | 68 | 45 | 33 | 25 |   |   |   |   |   |   |   |   |   |   |   |
| 3 battery modules | 98 | 66 | 48 | 37 |   |   |   |   |   |   |   |   |   |   |   |
| Second router and carrier box at PRC, W |   |   |   | 200 | Our figure. No data sheet in the folder. Added to PRC when Alt. M-5 or Alt. T-11 is taken |   |   |   |   |   |   |   |   |   |   |
| Building | UPS | Modules each | PoE, W | Switches | Other load, W | Load per UPS as bid, W | Minutes as bid | Load, Meridian corr. | Minutes | Load, Tidewater corr. | Minutes |   |   |   |   |
| ADM | 2 | 2 | 1188.8 | 3 | 840 | 1298.26 | 54.28 | 1298.26 | 54.28 | 1298.26 | 54.28 |   |   |   |   |
| GAT | 1 | 3 | 1743 | 2 | 110 | 2275 | 41.95 | 2275 | 41.95 | 2275 | 41.95 |   |   |   |   |
| PRC | 1 | 2 | 1410 | 3 | 0 | 1923.91 | 34.8261 | 2141.3 | 30.7391 | 2141.3 | 30.7391 |   |   |   |   |
| WHF | 1 | 2 | 1462.4 | 2 | 0 | 1850.43 | 36.5896 | 1850.43 | 36.5896 | 1850.43 | 36.5896 |   |   |   |   |
| RMP | 1 | 2 | 1203.2 | 2 | 0 | 1568.7 | 43.3513 | 1568.7 | 43.3513 | 1568.7 | 43.3513 |   |   |   |   |
| EYD | 1 | 3 | 1569.2 | 2 | 110 | 2086.09 | 46.1061 | 2086.09 | 46.1061 | 2086.09 | 46.1061 |   |   |   |   |
| Shortest |   |   |   |   |   |   | 34.8261 |   | 30.7391 |   | 30.7391 |   |   |   |   |
| Most the router and box at PRC may draw, W |   |   |   | 242 | Above this PRC falls under 30 minutes. No extra battery module is priced, so it is an award condition |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (6 more sheets in the original file: Fiber, Priority, Schedule, Sensitivity, Assumptions, Inputs)

## BPR-26-07\_Letter\_Report.docx

[Open the file](output/BPR-26-07_Letter_Report.docx) · Word document, 149 KB

**Pottsburg Design Review, LLC**

September 18, 2026

Gerald Parker  
Broward Point RoRo Services, Inc.  
Jacksonville, Florida

**Network bids, RFP BPR-26-07: which one to sign** (our job 26-041)

Dear Gerald,

**Award the network to First Coast Meridian at a corrected five-year price of \$724,841, on the eight written conditions below. Do not sign Tidewater.** Correcting its design with its own prices brings it to \$817,061. That is \$87,061 over the \$730,000 limit.

Both bidders told you they meet every requirement. Neither does. Meridian misses seven of the 14 and Tidewater misses six. One of each is only a setting. The difference is what it takes to put them right. Meridian's faults are cheap to fix, and it offers enough savings to pay for the fixes. Tidewater's are in the layout of the network, and they are not cheap.

| **Five-year figures**                                 | **Meridian**     | **Tidewater**    |
|-------------------------------------------------------|------------------|------------------|
| Base bid                                              | \$728,441        | \$729,161        |
| Corrections needed                                    | +\$45,800        | +\$144,700       |
| Savings that keep the design within your requirements | –\$49,400        | –\$56,800        |
| **Corrected award figure**                            | **\$724,841**    | **\$817,061**    |
| Against the \$730,000 limit                           | \$5,159 under    | \$87,061 over    |
| Ready for service, if awarded October 12              | January 25, 2027 | February 8, 2027 |

#### Your reasons for Tidewater

**"It cannot be down every time it rains or every time we have a ship in."** Tidewater's East Yard link would be. Its radio beam leaves the Administration roof at 26 m and crosses Berth 2. Your car carriers stand 32 m to the top of the hull. Four calls a week at 14 hours each puts East Yard, cameras included, out of contact for 56 hours a week: a third of the time. Tidewater's study checked the ground and the water but not the ships. It also assumed lighter rain than Meridian did for the same town, and at the heavier figure it falls short on rain too. Meridian's beam leaves the gate tower and crosses the quay 440 m north of Berth 2.

(picture: Plan and side view. The Tidewater beam from the Administration roof hits the hull of a ship at Berth 2. The Meridian beam from the gate tower passes north of both berths.)

Figure 1. The two radio paths to East Yard (positions and heights from site plan C-101).

**"Ten gig to the East Yard."** In its busiest hour in Year 5, East Yard needs 412 megabits per second (Mb/s). The Meridian radio we recommend carries 620. Ten gigabits is 24 times the need, and it is no use behind a ship.

**"All new fiber."** It is new, but both of each building's connections run in one cable. One cut in the north duct takes down the gate and the Processing Shops together. One cut in the east duct takes down the Wharf and Rail Ramp Offices. Meridian's ring reaches each building from two directions, in separate ducts.

**"Meridian wants to run us on fiber from 1998."** You are right, and we count it against them. One of their five links uses it: Wharf Office to Rail Ramp, 238 m on equipment good for 33 m. We replace it with new cable for \$24,900. After that your network uses no 1998 fiber. The other four cables date from 2014 and 2016, and their working strands tested well within limits in June.

**"The price is the same."** Only for what was bid. Tidewater's backup internet is a 5G service that sends 45 Mb/s at best. If the main line fails, your gate, voice and security video need 440, so the lanes stop. A backup that can carry the load adds \$68,900. Giving every building a second route adds \$63,900. Leave East Yard exactly as Tidewater bid it and the total is still \$805,161. Waive any one of the requirements it misses and it is still over.

#### What we found, requirement by requirement

These are the designs as submitted. The calculations are in the enclosed workbook.

| **Requirement**                                                   | **Meridian**                                                                             | **Tidewater**                                                                               |
|-------------------------------------------------------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| M-01 No link over 70% full                                        | **No.** Video recorder links 75% full                                                    | Yes. Highest is 44%                                                                         |
| M-02 Any one failure: operations and security video still carried | **No.** Recorder link at 149%. One cut takes both carriers                               | **No.** Backup needs to send 440 Mb/s, gets 45 at best                                      |
| M-03 No one cut isolates a building                               | Yes. Five separate ducts. Relies on fixing the 1998 link (M-09)                          | **No.** One cut isolates two buildings                                                      |
| M-04 Operations back in 2 seconds                                 | **No.** If the main carrier fails, traffic stays on the dead line until someone steps in | **No.** Switches in time, but the backup cannot carry the load. Cut-off buildings stay down |
| M-05 Carriers share no route                                      | **No.** Same manholes, ducts and entrance                                                | Yes. One buried, one by radio                                                               |
| M-06 East Yard up 99.99% of the year                              | Yes. 99.995% at full speed                                                               | **No.** About 67%: ships, then rain                                                         |
| M-07 Switches survive a failed power supply                       | **No.** One gate switch: needs 1,140 watts, has 800                                      | Yes. Needs 1,140 watts, has 1,520                                                           |
| M-08 30 minutes on battery                                        | Yes. Shortest is 34 minutes                                                              | Yes. Shortest is 34 minutes                                                                 |
| M-09 Fiber links within standard limits                           | **No.** 238 m link, limit 33 m                                                           | **No.** All uplinks: 40 km optics too strong for runs under 1.6 km                          |
| M-10 20% spare ports                                              | Yes. Lowest is 20.8%, at the gate                                                        | Yes. Lowest is 20.8%, at the gate                                                           |
| M-11 Four-hour support, five years                                | Yes. In the price, \$54,200                                                              | Yes. In the price, \$56,900                                                                 |
| M-12 In service by February 26                                    | Yes. 15 weeks: January 25                                                                | Yes. 17 weeks: February 8                                                                   |
| M-13 \$730,000 or less                                            | Yes. \$728,441 as bid                                                                    | Yes. \$729,161 as bid. **\$817,061 corrected**                                              |
| M-14 Priority for operations and video                            | **No.** Setting missing on links at the core. Low risk, free to fix                      | **No.** Backup set for 400 Mb/s on a line that sends 45                                     |

#### The corrections, at the bidders' own prices

Each is the lowest-cost set that works. Bidders number their alternates M-1 or T-1 upward. These are not the requirement numbers above.

| **Meridian alternate**                      | **\$**     | **Tidewater alternate**                  | **\$**      |
|---------------------------------------------|------------|------------------------------------------|-------------|
| M-4 New cable, Wharf Office to Rail Ramp    | 24,900     | T-8 Second route to every building       | 63,900      |
| M-5 Second carrier in by Channel Road       | 17,600     | T-11 Second fiber carrier in place of 5G | 68,900      |
| M-12 Larger power supplies, one gate switch | 2,180      | T-5 East Yard radio from the gate tower  | 11,900      |
| M-13 Faster recorder connection             | 1,120      | T-9 Shorter-range optics                 | –11,400     |
| M-8, M-9 Both carriers at 1 Gb/s, not 2     | –36,000    | T-13 Main carrier at 1 Gb/s, not 2       | –18,600     |
| M-11 East Yard radio with one unit, not two | –13,400    | T-14 Smaller core switches               | –26,800     |
| **Net change**                              | **–3,600** | **Net change**                           | **+87,900** |

Both also need free changes to settings, which both bidders have agreed to make. Meridian needs all of its savings (M-8, M-9 and M-11) to come in under the limit. Its other savings, and its cheaper fixes for the 1998 link, each break a requirement. The workbook gives the reason for every alternate, taken or not.

#### Conditions of award

Meridian should accept all eight in writing before you sign. If it will not, come back to us before October 12: neither bid could then be awarded within your rules. The Settings sheet in the workbook gives James the technical detail and should be attached to the contract.

1.  **Price.** \$724,841 fixed for five years: the base bid with alternates M-4, M-5, M-8, M-9, M-11, M-12 (one switch) and M-13. Any part missing from its price form is at Meridian's cost.

2.  **Second carrier.** Palmetto Gulf comes in from Channel Road to the Processing Shops and shares no manhole, duct or entrance with Seminole. Meridian places the order and starts the county permit in the week of award, and reports on the permit weekly.

3.  **Cable.** The new cable is in and tested, and no network traffic runs on the 1998 fiber. Your fire alarm and gas detection stay on it.

4.  **Failover.** Meridian removes the fixed route that holds traffic on a dead line, and turns on fast failure detection with both carriers. Traffic must move in both directions.

5.  **Sharing and priority.** The two carrier lines share the load. Operations and security video go first on every shared link.

6.  **Power.** The gate switch runs on either supply alone. The new router and carrier equipment at the Processing Shops draw no more than 240 watts, or that building falls below 30 minutes on battery.

7.  **Proof before final payment.** With James Sanders watching, Meridian fails each carrier, ring cable, core switch, router and gate power supply in turn. Gate traffic must return within 2 seconds both ways. Faults are fixed free and tested again.

8.  **Date.** In service by February 26, 2027.

#### What you give up

- **A second radio unit at East Yard.** If the single unit fails, East Yard is down until a technician arrives, within four hours. Keeping the second unit costs \$13,400 and takes the award to \$738,241, over the limit.

- **Spares on site (\$23,800) and faster-than-10-gigabit links (\$19,700).** The \$5,159 left buys neither.

- **Room to grow.** East Yard's radio has space for about two more cameras beyond your Year 5 count. Each carrier line is half the size bid, but either one alone still carries everything, photo sets included.

- **Slack.** There are 32 days between Meridian's finish and your deadline, and they depend on a 14-week county permit.

#### What we assumed

**Ships under way: please have James confirm this with the port before you sign.** The site plan shows no channel. We assumed passing ships do not cross the line from the gate tower to East Yard. Each crossing would break the link for about a minute, and some 45 a year would use up the downtime you allow. Both bidders' gate-tower radios carry this risk, and no alternate removes it, so it does not change which bidder to choose. If ships do cross, you would have to decide whether breaks that short are acceptable.

**Rain.** We used Meridian's heavier figure for both bids. Its radio still passes with rain half as heavy again. **Equipment.** Where the bids gave no power figure for the Processing Shops router we allowed 200 watts. **Recovery time.** Our 1.1 seconds for Meridian includes our own allowance of 0.2. Condition 7 tests it. **Standards.** Fiber and power limits are from the published IEEE standards. The workbook lists the smaller assumptions.

For Ama's board the figure is \$724,841, and her \$20,000 contingency is untouched. Award is planned for October 12. Both bids lapse on October 30.

Sincerely,

Elizabeth Walker  
Pottsburg Design Review, LLC

Copy: Ama Luna, Chief Financial Officer  
Enclosure: Evaluation workbook, BPR-26-07
