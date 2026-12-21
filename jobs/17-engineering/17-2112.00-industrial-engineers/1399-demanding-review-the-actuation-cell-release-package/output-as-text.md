# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Actuation\_cell\_rev2\_review.xlsx

[Open the file](output/Actuation_cell_rev2_review.xlsx) · Excel workbook, 67 KB

**Sheet: Read me**

| Actuation cell, weeks 14 to 21: rev 2 package review |   |   |
|---|---|---|
| Backup to the memo of March 18, 2026. Built from the files in the release folder only. |   |   |
| Answer: do not sign rev 2. 13 work orders can be released Thursday as written. 27 can be released once the named fix is in. Three of the four stock lines cannot ship as allocated. |   |   |
| Verdict | Open lines | What it means |
| RELEASE | 14 | Right part revision, right routing, date holds. Release Thursday. |
| RELEASE AFTER FIX | 28 | One or more named things must be corrected first. The order line says what, who and by when. For Corvane it also gives the operation where the lot must stop until Corvane approves. |
| HOLD | 2 | Do not ship the lot allocated to this line. The line says how to fill it instead. |
| Total | 44 | 40 work orders plus 4 stock lines. |
| Tab | For | What is on it |
| Process by part | Monique, David | For each of the nine parts (two revisions shown separately where both are on order): how it has to be made, how the routing says, how the floor has made it, and what follows. |
| Order lines | Monique, Dylan | One row per open line: verdict, reason, who acts, and whether the promise date stands. |
| Routing fixes | David, Dylan | Old text and new text for each routing change, the reason, the customer approval or notice needed, and the first lot that needs it. |
| Suspect lots | Joyce, Ngozi | Delivered and in-stock lots that do not meet the specification, with pack slips and ship dates for the customer notices. |
| Oven plan | Dylan, Ruben | BK-2 demand against capacity, one run order that works, and what happens if it is changed. This is a capacity test, not rev 3. |
| Finish test | Dylan | Operation times behind the expected ship dates for every lot whose process changes. |
| Bake log | Ruben, Joyce | Every BK-1 and BK-2 run in the shop log since October 1, with live formulas for start delay and cart time. |
| Dimension checks | David | Live arithmetic for chrome, case, anodize and pin coating build-up. |
| Corvane clock | Ngozi, David | 15-working-day count. Change the submittal date and the answer date moves. |
| Stock | Dylan, Rosa | Finished goods by lot: what can ship and what cannot. |
| Assumptions | All | What I assumed, what is not in the folder, and what would change the answer. |

**Sheet: Process by part**

| How each part has to be made, how the routing says, and how the floor does it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Order of precedence is TPS-001: customer PO, then drawing and its specifications, then ECN, then TPS, then routing. Full old and new routing text is on the Routing fixes tab. |   |   |   |   |   |   |
| Part and revision | Open lines | How it has to be made<br>(drawing, specifications, PO) | How the routing says to make it | How the floor has been making it<br>(shop log, Oct 1 to Mar 13) | Verdict on the routing | What it means for the open orders |
| 41-2207 Rod, piston<br>Rev F, routing 14 | 8 work orders, 228 rods. All are rev F. | 4340 at 180-200 KSI. Grind, temper etch, stress relieve, mag particle, then peen.<br>Chrome the OD, bake, grind chrome to .0020-.0030 thick, penetrant. Cad the threaded end, bake, chromate.<br>Steel this strong takes up hydrogen in each plating tank. Each plating needs its own bake: 375F, 23 hours … | Sequence and grind sizes are right: 1.4925/1.4935 before plate gives .0020-.0030 chrome.<br>Ops 090 and 130 both say bake 375F for 3 hours. No start limit is stated. | 14 lots, 28 bakes. 24 bakes ran about 23 to 24 hours and were pulled the next day.<br>4 bakes ran about 3 hours, as the routing says: 25-1071 (both), 25-1163 (chrome), 25-1231 (cad).<br>1 bake started 6.3 hours after plating: 26-0031.<br>1 bake was interrupted for 22 minutes by a door alarm: … | WRONG<br>Bake time, twice | No rod lot can go to chrome on routing 14. Each lot needs two 24-hour oven runs, not two 4-hour blocks. That is 16 of the 23 runs in BK-2.<br>Corvane approved routing 14, so its three lots stop before chrome until Corvane approves the change. |
| 41-2215 Pin, trunnion<br>Rev D, routing 09 | 3 work orders by PO: 60114-01, 60132-01, 60178-01 (126 pins), plus stock line 60132-02 (12). | 300M at 280-300 KSI, the most hydrogen-sensitive steel in the cell. Grind, temper etch, stress relieve, mag particle, peen.<br>Low-embrittlement cad to MIL-STD-870, then bake 375F for 23 hours, started within 4 hours. Chromate last. | Sequence is right.<br>Op 090 says bake 375F for 3 hours.<br>Op 030 gives no pre-plate grind size. | 8 lots, 8 bakes. 7 ran about 23 to 24 hours. 1 ran 3.1 hours: 25-1139, shipped to Harrow.<br>1 sat 8.3 hours before it went in: 26-0044, now in stock and allocated to Harrow. | WRONG<br>Bake time | Fix the bake before any rev D lot reaches PL-7. Rev 2 has only one of the three rev D orders on this routing. 60132-01 and 60178-01 are on rev E.<br>Corvane approved rev D and routing 09 only. |
| 41-2215 Pin, trunnion<br>Rev E, routing 10 | 3 work orders by PO: 60139-01, 60143-01, 60202-01 (110 pins). | Same steel and same steps through peen. Then ion vapor deposited aluminum .0005 min at Gulf Vacuum, Mobile. The coating puts no hydrogen in the steel, so no bake. | Matches. Ten working days door to door at Mobile.<br>Op 030 gives no pre-coat grind size. | Never run here. No rev E lot appears in the log. | RIGHT<br>Add a grind size | 60143-01 and 60202-01 can go. 60139-01 belongs here but rev 2 has it on rev D.<br>Ask David to add the pre-coat size while he is in the routings. With .0005-.0010 coating the only size that always works is 2.2465. See Dimension checks. |
| 52-1108 Shaft, drive<br>Rev G, routing 11 | 4 work orders, 104 shafts, plus stock lines 60174-03 (8) and 60184-04 (10). | 9310, carburized, tempered at 300F. Finished case must be 60 HRC minimum.<br>Cad flange and threads, then bake below the temper so the case is not softened: 275F, 5 hours minimum, in BK-1. Chromate last. | Case depth and grind stock are right: .026/.034 less .005 +/-.001 leaves .020-.030.<br>Op 120 says BK-2 at 375F for 3 hours. That is 75F above the temper. | 6 lots. 5 went to BK-1 at 275F for 8.3 to 8.7 hours, which is right.<br>1 was doubled up with rods in BK-2 at 375F for 23.6 hours: 25-1133. 10 shipped to Harrow, 10 are in stock for Meridian. | WRONG<br>Oven and temperature | All four lots come out of BK-2 and go to BK-1 at 275F. Rev 2 pairs three of them with rods at 375F. At 23 hours that would ruin the case on 76 shafts. The fourth lot runs alone at 375F and has the same problem. |
| 52-1120 Gear, spur<br>Rev H, routing 13 | 4 work orders, 208 gears. | 9310, carburized. Finished flank case .025/.035 after grind. Subzero within 2 hours of quench. Temper etch and mag particle after grind. No plating. | Matches. Coupon case .033/.041 less .007 +/-.001 grind leaves .025-.035. | 5 lots through grind and inspection in sequence. All were started under the earlier revision, G. | RIGHT | Release all four. Do not fill from the 9 rev G gears in stock. |
| 63-3301 Manifold<br>Rev B, routing 05 | 1 work order by PO: 60122-01 (24). | 7075-T7351. Hard anodize .0010 +/-.0002. Half of the coating builds outward, so the bore closes by one coating thickness. Finished bore 1.2500/1.2510. Anodized bores may not be honed (TPS-330). | Matches. Bored 1.2512/1.2518, finishes 1.2500-1.2510. Routing status is SUPERSEDED. | 6 lots anodized in sequence. The log does not record revision. | RIGHT<br>Not active | Harrow ordered rev B, and amendment 1 says "Revision level as ordered". Rev 2 has it on rev C. David has to make routing 05 active again for this order. |
| 63-3301 Manifold<br>Rev C, routing 06 | 3 work orders: 60167-03, 60202-04, 60209-01 (54). | Same part with hard anodize .0020 +/-.0002 and the same finished bore, 1.2500/1.2510. The bore closes by .0018-.0022. | Op 060 was revised for the thicker coating. Op 030 was not. It still bores 1.2512/1.2518, which finishes 1.2490-1.2500. That is undersize, and it cannot be honed. | The log does not show which lots were rev C. Candidates since the change took effect are 25-1209, 26-0090 and 26-0218. | WRONG<br>Bore size | Bore to 1.2522/1.2528 before anodize. No rev C lot passes op 030 until that is released. Corvane approved the plan with the wrong bore, and an in-process dimension is a fixed-plan item, so Corvane must approve it. |
| 63-3315 Sleeve, valve<br>Rev C, routing 07 | 3 work orders, 216 sleeves. | 17-4PH. Harden to H1025, then final grind and hone, mag particle, passivate. | Matches. ECN 26-017 changed only the slot cutter and feed. | 4 lots, all in sequence. | RIGHT | Release all three. Kestrel line needs QC-21 packaging. |
| 41-2230 Cap, end<br>Rev E, routing 08 | 4 work orders, 216 caps, plus stock line 60202-07 (20). | 4130 at 125-145 KSI. Cad all over, chromate. This steel is below the strength that needs a bake. | Matches. No bake, correctly. ECN 26-003 changed only a tool. | 8 lots in sequence. One lot, 26-0071, was put through a 3.1-hour 375F bake to fill an open oven. It is not required and does no harm: below the 450F limit for cad and done before chromate. | RIGHT | Release all four, and ship the stock line. Corvane approval is not needed for the tool change. It is not a sequence, special process, source or in-process dimension change. |
| 74-4402 Spring, return<br>Rev D, routing 06 | 4 work orders, 1,610 springs. | Cr-Si wire at 48-52 HRC. Coil, stress relieve, grind ends, remove set, peen, cad.<br>Bake 375F for 23 hours, started within 4 hours. The springs may not be flexed between plating and bake (AMS-QQ-P-416). Load test after the bake. | Op 080 compresses every spring to solid before the bake at op 090. Op 090 says 3 hours.<br>Rev 2 then leaves 18 to 66 hours between plating and bake on all four lots. | 7 lots. All 7 were load tested before the bake, as the routing says. 6 baked about 23 to 24 hours. 1 baked 3.1 hours: 25-1170.<br>The floor started every bake within 4 hours. | WRONG<br>Sequence and bake time | Swap ops 080 and 090 and set the bake to 23 hours. Four 24-hour runs in BK-2. Every spring lot delivered since October is affected. |
| 41-2252 Clevis<br>Rev B, routing 05 | 3 work orders, 74 clevises. | Ti-6Al-4V. Penetrant inspect 100 percent, then peen lug bores and radii, then dry film.<br>Peening smears the surface and can close a crack, so penetrant has to come first. | ECN 26-019 put peening at op 040, ahead of penetrant at op 050. | 3 lots, all rev A with no peening. Rev B has never been run, so nothing has shipped this way. | WRONG<br>Sequence | Swap ops 040 and 050 before the first rev B lot gets there. Corvane approved routing 05 on February 20, so it must approve the new sequence. The 4 rev A pieces in stock are for spares orders only. |

**Sheet: Order lines**

| Every open order line: release, release after a fix, or hold |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected ship uses full-length bakes, corrected routings and the oven order on the Oven plan tab. Margin is live: working days from expected ship to promise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SO line | Verdict | Cust | Rating | Part | Description | Qty | WO or lot | Rev on rev 2 | Rev to build | Routing to use | Why, and what has to be fixed first | Who acts, by when | Promise ship | Rev 2 finish | Expected ship |
| 60114-01 | RELEASE AFTER FIX | HAC | None | 41-2215 | Pin, Trunnion | 44 | WO 26-2240 | D | D | Rev D, next routing | Revision is right. Bake is wrong at op 090 (3 hours, needs 23). Add 12 pins, 44 to 56, to replace the held stock on 60132-02. 56 fits PL-7 and BK-2, both 60 pins. | David: release the corrected routing by Fri Mar 20. Dylan: raise the quantity if blanks are there. | 2026-04-30 | 2026-04-17 | 2026-04-28 |
| 60122-01 | RELEASE AFTER FIX | HAC | None | 63-3301 | Manifold, Control | 24 | WO 26-2273 | C | B | Rev B, routing 05 | Wrong revision on rev 2. PO is rev B and amendment 1 says revision level as ordered. Build rev B with .0010 coating. Routing 05 is right but marked superseded. 3 rev B pieces are in stock if the lot runs short. | David: make routing 05 active for this order by Fri Mar 20. Dylan: change to rev B in rev 3. | 2026-04-30 | 2026-04-14 | 2026-04-14 |
| 60132-01 | RELEASE AFTER FIX | HAC | None | 41-2215 | Pin, Trunnion | 40 | WO 26-2228 | E | D | Rev D, next routing | Wrong revision on rev 2. PO is rev D. Amendment 1 only moved the date and says all other terms are unchanged. Harrow asked for a price on rev E, but has not amended. QC-12 makes a rev E pin nonconforming. Needs an oven run that rev 2 does not have. | Dylan: change to rev D in rev 3. David: release the corrected routing by Fri Mar 20. Ngozi: ask Harrow for a yes or no on rev E. Build D unless an amendment arrives by Fri Apr 10. | 2026-05-08 | 2026-04-29 | 2026-05-06 |
| 60132-02 | HOLD | HAC | None | 41-2215 | Pin, Trunnion | 12 | LOT 26-0044 | D | D | Lot 26-0044 | Do not ship lot 26-0044. These 300M pins sat 8.3 hours between plating and bake. The limit is 4. A later bake does not undo it. There are no other rev D pins in stock. Build 12 more on WO 26-2240. | Joyce: tag all 30 today and take to MRB. Dylan: add 12 to WO 26-2240. Ngozi: tell Harrow. | 2026-04-02 | Stock | 2026-04-28 |
| 60139-01 | RELEASE AFTER FIX | HAC | None | 41-2215 | Pin, Trunnion | 36 | WO 26-2243 | D | E | Rev E, routing 10 | Wrong revision on rev 2. Amendment 2 (Mar 2) moved this line to rev E and accepted the Mobile source. Dylan set it back to rev D by hand from the PO date. Needs ten working days at Mobile and no oven run. | Dylan: change to rev E, routing 10, and book Mobile for Tue Apr 28. | 2026-05-15 | 2026-04-30 | 2026-05-13 |
| 60143-01 | RELEASE | MRC | DO-A1 | 41-2215 | Pin, Trunnion | 36 | WO 26-2231 | E | E | Rev E, routing 10 | Amendment 1 moved this line to rev E on Feb 6. Right revision, right routing, no bake. Put the pre-coat grind size on the traveler before op 030. | David: confirm pre-coat size before Thu Apr 2. | 2026-05-05 | 2026-04-27 | 2026-04-27 |
| 60149-01 | RELEASE AFTER FIX | HAC | None | 41-2207 | Rod, Piston, Actuator | 34 | WO 26-2222 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23). Not rated. Rev 2 runs it near the front. It moves behind the rated lots and still makes its date. | David: release the corrected routing by Fri Mar 20. Dylan: move it back in the oven order. | 2026-05-06 | 2026-04-16 | 2026-05-01 |
| 60157-01 | RELEASE AFTER FIX | HAC | None | 52-1108 | Shaft, Drive, Pump | 30 | WO 26-2246 | G | G | Rev G, next routing | Wrong oven and temperature at op 120. BK-2 at 375F would soften the case below 60 HRC. Bake in BK-1 at 275F. Take it off the rod load B26-050. | David: release the corrected routing by Fri Mar 20. Dylan: move to BK-1. | 2026-04-28 | 2026-04-17 | 2026-04-20 |
| 60157-02 | RELEASE | HAC | None | 52-1120 | Gear, Spur, Pump | 60 | WO 26-2258 | H | H | Rev H, routing 13 | Routing meets the drawing. The book shows rev H on a PO dated Jan 8, before rev H was issued on Jan 20. Finished part is unchanged. | Ngozi: check the PO copy for the revision before shipping. | 2026-04-24 | 2026-04-14 | 2026-04-14 |
| 60157-03 | RELEASE | HAC | None | 63-3315 | Sleeve, Valve | 80 | WO 26-2282 | C | C | Rev C, routing 07 | Routing meets the drawing. | Dylan: release. | 2026-04-21 | 2026-04-13 | 2026-04-13 |
| 60157-04 | RELEASE | HAC | None | 41-2230 | Cap, End, Actuator | 72 | WO 26-2297 | E | E | Rev E, routing 08 | Routing meets the drawing. No bake needed on this steel. | Dylan: release. | 2026-05-12 | 2026-04-28 | 2026-04-28 |
| 60157-05 | RELEASE AFTER FIX | HAC | None | 74-4402 | Spring, Return, Compression | 450 | WO 26-2309 | D | D | Rev D, next routing | Load test comes before the bake and must come after. Bake is 3 hours and needs 23. Rev 2 leaves 66 hours, over a weekend, between plating and bake. The limit is 4. | David: release the corrected routing by Fri Mar 20. | 2026-05-13 | 2026-05-05 | 2026-05-12 |
| 60167-01 | RELEASE AFTER FIX | CDS | DO-A1 | 41-2207 | Rod, Piston, Actuator | 30 | WO 26-2204 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23).  Corvane approved the plan with the error in it, so it must approve the fix (QC-07). Ops 010 to 070 can run. Stop before chrome, op 080, until approval is in hand, because the bake has to follow within 4 hours. Corvane source inspection … | David: release the corrected routing by Fri Mar 20. Ngozi: submit to Corvane same day. Ngozi: book source inspection by Fri Apr 17. | 2026-04-28 | 2026-04-14 | 2026-04-22 |
| 60167-02 | RELEASE AFTER FIX | CDS | DO-A1 | 41-2207 | Rod, Piston, Actuator | 28 | WO 26-2207 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23).  Corvane approved the plan with the error in it, so it must approve the fix (QC-07). Stop before chrome, op 080, until approval. Confirm whether the source inspection added by amendment 1 covers this rod line too. The order note is on … | David: release the corrected routing by Fri Mar 20. Ngozi: same submittal as 60167-01. Ngozi: confirm source inspection scope. | 2026-05-05 | 2026-04-23 | 2026-04-29 |
| 60167-03 | RELEASE AFTER FIX | CDS | DO-A1 | 63-3301 | Manifold, Control | 18 | WO 26-2270 | C | C | Rev C, next routing | Pre-anodize bore at op 030 is wrong for the thicker coating. As written it finishes 1.2490-1.2500 against 1.2500 minimum and cannot be honed. Bore 1.2522/1.2528. Corvane must approve the in-process dimension (QC-07). Ops 010 and 020 can run. Stop before op 030, due Wed Apr 15. | David: release the corrected routing by Fri Mar 20. Ngozi: submit to Corvane same day. | 2026-05-06 | 2026-04-21 | 2026-04-21 |
| 60167-04 | RELEASE | CDS | DO-A1 | 41-2230 | Cap, End, Actuator | 60 | WO 26-2291 | E | E | Rev E, routing 08 | Routing meets the drawing and is the plan Corvane approved. The ECN 26-003 tool change does not need approval. | Dylan: release. | 2026-04-28 | 2026-04-14 | 2026-04-14 |
| 60167-05 | RELEASE AFTER FIX | CDS | DO-A1 | 41-2252 | Clevis, Actuator | 24 | WO 26-2315 | B | B | Rev B, next routing | Penetrant has to come before peening. Swap ops 040 and 050. Corvane must approve the new sequence (QC-07). Ops 010 to 030 can run. Stop before op 040 until approval. | David: release the corrected routing by Fri Mar 20. Ngozi: submit to Corvane same day. | 2026-04-27 | 2026-04-07 | 2026-04-15 |
| 60174-01 | RELEASE AFTER FIX | BFS | None | 41-2207 | Rod, Piston, Actuator | 30 | WO 26-2225 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23). | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-05-12 | 2026-04-28 | 2026-05-08 |
| 60174-02 | RELEASE AFTER FIX | BFS | None | 74-4402 | Spring, Return, Compression | 360 | WO 26-2306 | D | D | Rev D, next routing | Load test comes before the bake and must come after. Bake is 3 hours and needs 23. Rev 2 leaves 66 hours, over a weekend, between plating and bake. The limit is 4. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-05-07 | 2026-04-28 | 2026-05-05 |
| 60174-03 | RELEASE AFTER FIX | BFS | None | 52-1108 | Shaft, Drive, Pump | 8 | LOT 26-0062 | G | G | Lot 26-0062 | The lot is good (BK-1, 275F, 8.7 hours). But Meridian 60184-04 is a DO rated order due a day earlier and its lot is bad. Give Meridian 10 of these 11 shafts. Ship Bluestem 1 now and 7 from WO 26-2252. | Dylan: reallocate. Ngozi: agree the split with Bluestem. | 2026-04-02 | Stock | 2026-04-24 |
| 60178-01 | RELEASE AFTER FIX | CDS | DO-A1 | 41-2215 | Pin, Trunnion | 42 | WO 26-2234 | E | D | Rev D, next routing | Wrong revision on rev 2. PO is rev D, and Corvane approved only rev D and routing 09 (PP-0231). The ECN date does not override the PO (QC-12, TPS-001). The routing 09 bake is also wrong, so the corrected plan needs approval. Stop before PL-7, op 080. Needs an oven run that rev 2 does not have. | Dylan: change to rev D in rev 3. David: release the corrected routing by Fri Mar 20. Ngozi: submit to Corvane same day. | 2026-05-08 | 2026-05-04 | 2026-04-30 |
| 60184-01 | RELEASE AFTER FIX | MRC | DO-A1 | 41-2207 | Rod, Piston, Actuator | 26 | WO 26-2213 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23). First lot into BK-2. Chrome runs Friday afternoon Apr 10 and the oven is loaded by 22:00. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-24 | 2026-04-17 | 2026-04-17 |
| 60184-02 | RELEASE AFTER FIX | MRC | DO-A1 | 52-1108 | Shaft, Drive, Pump | 26 | WO 26-2249 | G | G | Rev G, next routing | Wrong oven and temperature at op 120. BK-2 at 375F would soften the case below 60 HRC. Bake in BK-1 at 275F. Take it off the rod load B26-049. | David: release the corrected routing by Fri Mar 20. Dylan: move to BK-1. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-24 | 2026-04-17 | 2026-04-17 |
| 60184-03 | RELEASE | MRC | DO-A1 | 52-1120 | Gear, Spur, Pump | 52 | WO 26-2261 | H | H | Rev H, routing 13 | Routing meets the drawing. | Dylan: release. | 2026-04-30 | 2026-04-17 | 2026-04-17 |
| 60184-04 | HOLD | MRC | DO-A1 | 52-1108 | Shaft, Drive, Pump | 10 | LOT 25-1133 | G | G | Lot 25-1133 | Do not ship lot 25-1133. It was baked at 375F for 23.6 hours with a rod lot, 75F over its temper. Case is likely below the 60 HRC minimum. Fill the order from lot 26-0062, which is good. A rated order takes it ahead of unrated 60174-03 (QC-18). | Joyce: tag all 10 today, check case hardness, take to MRB. Dylan: reallocate 10 from lot 26-0062 before Wed Apr 1. | 2026-04-01 | Stock | 2026-03-27 |
| 60192-01 | RELEASE AFTER FIX | KMS | DX-A2 | 41-2207 | Rod, Piston, Actuator | 24 | WO 26-2216 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23). DX rated: takes the oven slot over any other lot if there is a conflict. QC-21 packaging. Takes the Apr 13 slot if Corvane has not answered. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-27 | 2026-04-17 | 2026-04-21 |
| 60192-02 | RELEASE | KMS | DX-A2 | 63-3315 | Sleeve, Valve | 64 | WO 26-2285 | C | C | Rev C, routing 07 | Routing meets the drawing. Quantity 64 matches amendment 1. QC-21 packaging. | Dylan: release. | 2026-05-05 | 2026-04-23 | 2026-04-23 |
| 60192-03 | RELEASE AFTER FIX | KMS | DX-A2 | 74-4402 | Spring, Return, Compression | 420 | WO 26-2303 | D | D | Rev D, next routing | Load test comes before the bake and must come after. Bake is 3 hours and needs 23. Rev 2 leaves 22 hours between plating and bake. The limit is 4. DX rated. QC-21 packaging, VCI bags, 20 per. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-28 | 2026-04-20 | 2026-04-21 |
| 60202-01 | RELEASE | BFS | None | 41-2215 | Pin, Trunnion | 38 | WO 26-2237 | E | E | Rev E, routing 10 | Ordered at rev E. No bake. Put the pre-coat grind size on the traveler before op 030. | David: confirm pre-coat size before Thu Apr 16. | 2026-05-14 | 2026-05-08 | 2026-05-08 |
| 60202-02 | RELEASE AFTER FIX | BFS | None | 52-1108 | Shaft, Drive, Pump | 28 | WO 26-2252 | G | G | Rev G, next routing | Wrong oven and temperature at op 120. BK-2 at 375F would soften the case below 60 HRC. Bake in BK-1 at 275F. Load B26-056 comes out of BK-2. Add 7 shafts, 28 to 35, to make up 60174-03. BK-1 holds 40. | David: release the corrected routing by Fri Mar 20. Dylan: move to BK-1 and raise the quantity if blanks are there. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-30 | 2026-04-23 | 2026-04-24 |
| 60202-03 | RELEASE | BFS | None | 52-1120 | Gear, Spur, Pump | 56 | WO 26-2264 | H | H | Rev H, routing 13 | Routing meets the drawing. | Dylan: release. | 2026-05-13 | 2026-04-29 | 2026-04-29 |
| 60202-04 | RELEASE AFTER FIX | BFS | None | 63-3301 | Manifold, Control | 16 | WO 26-2276 | C | C | Rev C, next routing | Pre-anodize bore at op 030 is wrong for the thicker coating. As written it finishes 1.2490-1.2500 against 1.2500 minimum and cannot be honed. Bore 1.2522/1.2528. | David: release the corrected routing by Fri Mar 20. | 2026-05-13 | 2026-04-27 | 2026-04-27 |
| 60202-05 | RELEASE | BFS | None | 63-3315 | Sleeve, Valve | 72 | WO 26-2288 | C | C | Rev C, routing 07 | Routing meets the drawing. | Dylan: release. | 2026-05-19 | 2026-05-07 | 2026-05-07 |
| 60202-06 | RELEASE AFTER FIX | BFS | None | 41-2252 | Clevis, Actuator | 20 | WO 26-2321 | B | B | Rev B, next routing | Penetrant has to come before peening. Swap ops 040 and 050. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-05-20 | 2026-05-04 | 2026-05-04 |
| 60202-07 | RELEASE | BFS | None | 41-2230 | Cap, End, Actuator | 20 | LOT 26-0071 | E | E | Lot 26-0071 | The lot is good. It had a 3.1-hour bake at 375F that the part does not need and that does no harm. Right revision. | Dylan: ship. | 2026-04-06 | Stock | 2026-03-27 |
| 60209-01 | RELEASE AFTER FIX | MRC | DO-A1 | 63-3301 | Manifold, Control | 20 | WO 26-2279 | C | C | Rev C, next routing | Pre-anodize bore at op 030 is wrong for the thicker coating. As written it finishes 1.2490-1.2500 against 1.2500 minimum and cannot be honed. Bore 1.2522/1.2528. | David: release the corrected routing by Fri Mar 20. | 2026-05-20 | 2026-05-05 | 2026-05-05 |
| 60209-02 | RELEASE | MRC | DO-A1 | 41-2230 | Cap, End, Actuator | 48 | WO 26-2300 | E | E | Rev E, routing 08 | Routing meets the drawing. No bake needed on this steel. | Dylan: release. | 2026-05-22 | 2026-05-11 | 2026-05-11 |
| 60209-03 | RELEASE AFTER FIX | MRC | DO-A1 | 74-4402 | Spring, Return, Compression | 380 | WO 26-2312 | D | D | Rev D, next routing | Load test comes before the bake and must come after. Bake is 3 hours and needs 23. Rev 2 leaves 18 hours between plating and bake. The limit is 4. | David: release the corrected routing by Fri Mar 20. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-04-30 | 2026-04-22 | 2026-04-24 |
| 60213-01 | RELEASE | HAC | None | 52-1120 | Gear, Spur, Pump | 40 | WO 26-2267 | H | H | Rev H, routing 13 | Routing meets the drawing. | Dylan: release. | 2026-05-21 | 2026-05-08 | 2026-05-08 |
| 60213-02 | RELEASE AFTER FIX | HAC | None | 41-2252 | Clevis, Actuator | 30 | WO 26-2318 | B | B | Rev B, next routing | Penetrant has to come before peening. Swap ops 040 and 050. | David: release the corrected routing by Fri Mar 20. | 2026-05-11 | 2026-04-23 | 2026-04-23 |
| 60219-01 | RELEASE AFTER FIX | CDS | DO-A1 | 41-2207 | Rod, Piston, Actuator | 32 | WO 26-2210 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23).  Corvane approved the plan with the error in it, so it must approve the fix (QC-07). Stop before chrome, op 080, until approval. | David: release the corrected routing by Fri Mar 20. Ngozi: same submittal as 60167-01. | 2026-05-14 | 2026-05-04 | 2026-05-12 |
| 60227-01 | RELEASE AFTER FIX | KMS | DX-A2 | 52-1108 | Shaft, Drive, Pump | 20 | WO 26-2255 | G | G | Rev G, next routing | Wrong oven and temperature at op 120. BK-2 at 375F would soften the case below 60 HRC. Bake in BK-1 at 275F. Take it off the rod load B26-055. DX rated. QC-21 packaging. | David: release the corrected routing by Fri Mar 20. Dylan: move to BK-1. Ngozi: written process-change notice no later than first shipment (QC-08). | 2026-05-01 | 2026-04-23 | 2026-04-23 |
| 60237-01 | RELEASE | TDA | None | 41-2230 | Cap, End, Actuator | 36 | WO 26-2294 | E | E | Rev E, routing 08 | Routing meets the drawing. No bake needed on this steel, so it does not compete for the oven. | Dylan: release. | 2026-05-01 | 2026-04-20 | 2026-04-20 |
| 60244-01 | RELEASE AFTER FIX | TDA | None | 41-2207 | Rod, Piston, Actuator | 24 | WO 26-2219 | F | F | Rev F, next routing | Bake time is wrong at ops 090 and 130 (3 hours, needs 23). Ship the 8 good rods in stock (lot 26-0118) now. They cover the three freighters, which need 6. Cut this work order from 24 to 16 and run it last in BK-2. The other 18 rods in stock (lot 25-1231) had a 3-hour bake and cannot ship. | Ruben: pull the two recorder charts for lot 26-0118 by Thu Mar 19. Rosa and Lawrence: agree the split with Tri-Delta by Fri Mar 20. Dylan: cut the quantity. David: release the corrected routing by Fri Mar 20. | 2026-04-23 | 2026-04-20 | 2026-05-18 |
| For 60244-01 the expected ship date is the 16-piece balance. For 60174-03 and 60132-02 it is the make-up quantity. Negative margin means late to the promise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Routing fixes**

| Routing corrections, in the order they are needed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Owner is David Gilbert, Manufacturing Engineering. Two working days to release. Start Wednesday March 18, release by Friday March 20. New routing revision numbers are his to assign. |   |   |   |   |   |   |   |
| Order | Part, routing | Op | Routing says now | Change it to | Why | Customer consent | First lot that needs it |
| 1 | 41-2207 rev F<br>routing 14 | 090 | EMBRITTLEMENT RELIEF BAKE 375F 3 HR | BK-2. Embrittlement relief bake, 375F, 23 hours minimum at temperature. Cart in oven within 4 hours of leaving PL-3. Do not start PL-3 unless BK-2 will be open in time. Record soak start and end. | 4340 at 180-200 KSI. AMS 2460 post-plate relief. | Corvane: approval of PP-0217 before any lot enters chrome.<br>Meridian, Kestrel, Bluestem: written notice by first shipment.<br>Harrow, Tri-Delta: none. | WO 26-2213, chrome Fri Apr 10 |
| 1 | 41-2207 rev F<br>routing 14 | 130 | EMBRITTLEMENT RELIEF BAKE 375F 3 HR | BK-2. Same text. Cart in oven within 4 hours of leaving PL-4. | AMS-QQ-P-416. The second bake does not make up for a short first one: the 4-hour clock runs from each plating, and the rod is ground in between. | Same submittal | WO 26-2213 |
| 2 | 41-2215 rev D<br>routing 09 | 090 | EMBRITTLEMENT RELIEF BAKE 375F 3 HR | BK-2. Same text. Cart in oven within 4 hours of leaving PL-7. | 300M at 280-300 KSI. MIL-STD-870. | Corvane: approval of PP-0231.<br>Harrow: none. | WO 26-2240 or 26-2228, PL-7 |
| 2 | 41-2215 revs D and E<br>routings 09, 10 | 030 | CYL GRIND OD | Add a pre-finish OD. Rev D: 2.2465/2.2469. Rev E: hold 2.2465, or have Mobile hold .0005-.0008 and use 2.2465/2.2469. | Drawing sizes apply after finish. The routing gives none. See Dimension checks. | Include the rev D size in the Corvane submittal | WO 26-2231, grind Thu Apr 2 |
| 3 | 74-4402 rev D<br>routing 06 | 080, 090 | 080 100 PCT LOAD TEST, COMPRESS TO SOLID 1X<br>090 EMBRITTLEMENT RELIEF BAKE 375F 3 HR | 080 BK-2. Bake 375F, 23 hours minimum at temperature, cart in within 4 hours of leaving PL-4. No compression before bake.<br>090 CW-2. 100 percent load test.<br>Remove the 9-hour queue after op 070. | 48-52 HRC wire. AMS-QQ-P-416 does not allow plated springs to be flexed before the relief bake. | Meridian, Kestrel, Bluestem: written notice by first shipment.<br>Harrow: none. | WO 26-2303, plate Thu Apr 16 |
| 4 | 52-1108 rev G<br>routing 11 | 120 | BK-2. EMBRITTLEMENT RELIEF BAKE 375F 3 HR | BK-1. Embrittlement relief bake, 275F, 8 hours. Cart in within 4 hours of leaving PL-4. Never in BK-2 on the 375F recipe. | Case is tempered at 300F and must finish at 60 HRC minimum. 8 hours is what the floor runs. The specification minimum for surface-hardened parts is 5. | Meridian, Kestrel, Bluestem: written notice by first shipment.<br>Harrow: none. | WO 26-2249, plate Wed Apr 15 |
| 5 | 41-2252 rev B<br>routing 05 | 040, 050 | 040 SHOT PEEN LUG BORES AND RADII<br>050 PENETRANT INSPECT 100 PCT | 040 Penetrant inspect 100 percent.<br>050 Shot peen lug bores and radii.<br>Text otherwise unchanged. | Peening can close a crack before penetrant finds it (ASTM E1417). ECN 26-019 placed the new op after deburr. | Corvane: approval of PP-0309.<br>Bluestem: written notice by first shipment.<br>Harrow: none. | WO 26-2315, op 040 Thu Apr 2 on rev 2. Waits for Corvane, Mon Apr 13 |
| 6 | 63-3301 rev C<br>routing 06 | 030 | FINISH BORE MAIN BORE TO 1.2512/1.2518, 16 RA | Finish bore main bore to 1.2522/1.2528, 16 RA. | ECN 25-088 doubled the coating and revised op 060 only. Issue a follow-up ECN for op 030. | Corvane: approval of PP-0302.<br>Meridian, Bluestem: not a special process change. Courtesy note only. | WO 26-2270, op 030 Wed Apr 15 |
| 7 | 63-3301 rev B<br>routing 05 | All | Status SUPERSEDED | Make active, limited to SO 60122-01. No text change. | Harrow PO is rev B as amended (QC-12). | None | WO 26-2273, start Mon Apr 6 |
| No change needed: 52-1120 routing 13, 63-3315 routing 07, 41-2230 routing 08, and 41-2215 rev E routing 10 apart from the grind size. |   |   |   |   |   |   |   |
| Until the new routings are out: post a notice at BK-2. No high-strength part comes out under 23 hours at temperature, no shaft goes in, and no spring is load tested before its bake. |   |   |   |   |   |   |   |
| The external plating and inspection specifications are not in the folder. Bake temperatures, times and the start limit are from working knowledge of them. David and Ruben must check each against the issue in effect on the PO date before release. |   |   |   |   |   |   |   |

**Sheet: Suspect lots**

| Parts already delivered or in stock that may not conform |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Notices go out through Contracts, in writing, within two business days, and do not wait for root cause (QC-15). Tag and cage stock the same shift (TPS-520). |   |   |   |   |   |   |   |   |   |   |
| Group | Lot | Part | Qty | Where it is | Pack slip | Shipped or stocked | What the log shows | What is required | Notice | Action |
| A | 25-1139 | 41-2215 | 32 | Harrow | 48225 | 2025-11-14 | 300M pins at 280-300 KSI. Cad bake 3.1 hours. | 375F, 23 hours, within 4 hours of plating | Harrow, QC-15 | Notify. Ask Harrow to pull these from use first. Highest risk on the list. |
| A | 25-1071 | 41-2207 | 22 | Harrow | 48180 | 2025-10-27 | Rods. Chrome bake 3.1 hours and cad bake 3.3 hours. | 375F, 23 hours, within 4 hours of plating | Harrow, QC-15 | Notify. Ask Harrow to quarantine. |
| A | 25-1133 | 52-1108 | 10 | Harrow | 48258 | 2025-11-18 | Shafts baked at 375F for 23.6 hours after a 300F temper. | 275F. Case 60 HRC minimum on finished part | Harrow, QC-15 | Notify. Check case hardness on the 10 in stock from the same lot. |
| A | 25-1163 | 41-2207 | 20 | Corvane | 48274 | 2025-11-24 | Rods. Chrome bake 3.1 hours. Cad bake was 24.1 hours. | 375F, 23 hours, within 4 hours of plating | Corvane, QC-15 | Notify. Ask Corvane to quarantine. |
| A | 25-1170 | 74-4402 | 280 | Kestrel | 48277 | 2025-11-25 | Springs. Bake 3.1 hours, and load tested to solid before the bake. | 375F, 23 hours, within 4 hours of plating. No flexing before bake | Kestrel, QC-15 | Notify. Ask Kestrel to quarantine. |
| A | 26-0031 | 41-2207 | 20 | Meridian | 48346 | 2026-01-14 | Rods. 6.3 hours between chrome and bake. | 375F, 23 hours, within 4 hours of plating | Meridian, QC-15 | Notify. Ask Meridian to quarantine. |
| B | 25-1055 | 74-4402 | 300 | Kestrel | 48160 | 2025-10-20 | Springs. Load tested to solid after plating and before a full bake. | No flexing before bake (AMS-QQ-P-416) | Kestrel, QC-15 | Notify. |
| B | 26-0160 | 74-4402 | 260 | Kestrel | 48428 | 2026-02-13 | Springs. Load tested to solid after plating and before a full bake. | No flexing before bake (AMS-QQ-P-416) | Kestrel, QC-15 | Notify. |
| B | 25-1117 | 74-4402 | 260 | Bluestem | 48214 | 2025-11-10 | Springs. Load tested to solid after plating and before a full bake. | No flexing before bake (AMS-QQ-P-416) | Bluestem, QC-15 | Notify. |
| B | 26-0208 | 74-4402 | 280 | Bluestem | 48501 | 2026-03-13 | Springs. Load tested to solid after plating and before a full bake. Shipped last Friday and may still be in transit. | No flexing before bake (AMS-QQ-P-416) | Bluestem, QC-15 | Notify. Try to stop the shipment. |
| B | 25-1240 | 74-4402 | 320 | Meridian | 48335 | 2025-12-19 | Springs. Load tested to solid after plating and before a full bake. | No flexing before bake (AMS-QQ-P-416) | Meridian, QC-15 | Notify. |
| B | 26-0058 | 74-4402 | 240 | Harrow | 48357 | 2026-01-16 | Springs. Load tested to solid after plating and before a full bake. | No flexing before bake (AMS-QQ-P-416) | Harrow, QC-15 | Notify. |
| C | 26-0067 | 41-2207 | 22 | Bluestem | 48396 | 2026-01-27 | Rods. Chrome bake interrupted 22 minutes by a door alarm, load left in zone. 24.0 hours total, 20.6 after the alarm. | 375F, 23 hours at temperature | Hold for chart | Pull the chart today. If the load fell below 365F, add this lot to the Bluestem notice. |
| Stock | 25-1231 | 41-2207 | 18 | Finished stores |   | 2025-12-16 | Rods. Cad bake 3.2 hours. | 375F, 23 hours, within 4 hours of plating | Internal. MRB | Tag and cage. Not available for Tri-Delta. |
| Stock | 26-0044 | 41-2215 | 30 | Finished stores |   | 2026-01-22 | 300M pins. 8.3 hours between cad and bake. | 375F, 23 hours, within 4 hours of plating | Internal. MRB | Tag and cage. 12 are allocated to Harrow 60132-02. |
| Stock | 25-1133 | 52-1108 | 10 | Finished stores |   | 2025-11-17 | Shafts. Same over-temperature bake. | 275F. Case 60 HRC minimum | Internal. MRB | Tag and cage. Allocated to Meridian 60184-04. |
| Stock | 26-0058 | 74-4402 | 60 | Finished stores |   | 2026-01-15 | Springs. Load tested before bake. | No flexing before bake | Internal. MRB | Tag and cage. |
|   |   |   |   |   |   |   | Summary | Pieces | Lots |   |
|   |   |   |   |   |   |   | Group A delivered: bake short, late or too hot | 384 | 6 |   |
|   |   |   |   |   |   |   | Group B delivered: springs tested before bake | 1660 | 6 |   |
|   |   |   |   |   |   |   | Group C delivered: waiting on recorder chart | 22 | 1 |   |
|   |   |   |   |   |   |   | In stock, to be tagged | 118 | 4 |   |
|   |   |   |   |   |   |   | Harrow: on the notice (A and B) | 304 | 4 |   |
|   |   |   |   |   |   |   | Corvane: on the notice (A and B) | 20 | 1 |   |
|   |   |   |   |   |   |   | Kestrel: on the notice (A and B) | 840 | 3 |   |
|   |   |   |   |   |   |   | Meridian: on the notice (A and B) | 340 | 2 |   |
|   |   |   |   |   |   |   | Bluestem: on the notice (A and B) | 540 | 2 |   |
| The log starts October 1, 2025. The 3-hour bake has been on the rod routing since August 2021 and the spring routing since October 2020. Joyce and Ruben need to check charts for earlier lots. |   |   |   |   |   |   |   |   |   |   |
| Short bakes: all six were loaded late in the day and pulled the same evening. That crew did what the routing said. The routing is the cause. |   |   |   |   |   |   |   |   |   |   |
| Rev C manifolds: have Joyce pull the bore inspection records for lots 25-1209 (Harrow), 26-0090 (Corvane) and 26-0218 (Harrow). If any were bored to routing 06, the finished bore should be undersize. The log does not record revision, so I have not listed them as suspect. |   |   |   |   |   |   |   |   |   |   |
| Corvane fixed plan: the floor baked Corvane lots 25-1126, 25-1163 (cad) and 25-1212 for 23 hours or more against an approved plan that says 3. The parts are better for it, but it was an unapproved parameter change. Disclose it with the plan submittal. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Oven plan**

| BK-2 is the limit: 23 runs, five a week |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A capacity test to see which dates are real. Dylan builds rev 3. Any order that respects the approval gate, ready dates and priorities below will do. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why five a week: 23 hours soak plus 1 hour for loading and heat-up is 24 hours a run. One cart, one recipe. Carts are loaded only Monday to Friday, 06:00 to 23:00, so a Friday load stays in until Monday. No two of these lots fit on one cart and a lot cannot be split, so every run is one lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BK-1 cannot help. It is surveyed to 350F only. FCE-2 and FCE-3 are for unplated parts only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wk |   | Rev 2 runs | Rev 2 hours | Runs, right mix | Hours at 24 each | Run limit | Over by | Runs in this plan |   |   |   |   |   |
| 15 |   | 3 | 12 | 3 | 72 | 5 | 0 | 1 |   |   |   |   |   |
| 16 |   | 10 | 40 | 12 | 288 | 5 | 7 | 5 |   |   |   |   |   |
| 17 |   | 5 | 20 | 4 | 96 | 5 | 0 | 5 |   |   |   |   |   |
| 18 |   | 4 | 16 | 3 | 72 | 5 | 0 | 5 |   |   |   |   |   |
| 19 |   | 1 | 4 | 1 | 24 | 5 | 0 | 5 |   |   |   |   |   |
| 20 |   | 0 | 0 | 0 | 0 | 5 | 0 | 2 |   |   |   |   |   |
| All |   | 23 | 92 | 23 | 552 |   |   | 23 |   |   |   |   |   |
| Right mix: shafts and 60139-01 come out of BK-2. 60132-01 and 60178-01 go in, as rev D pins. Runs are shown in the week rev 2 would want them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | WO | Cust | Rating | Part | Operation | Qty | Cart fill | Start plating | Cart in | Cart out | Week | Promise ship | Expected ship |
| 1 | 26-2213 | MRC | DO-A1 | 41-2207 | Bake after chrome | 26 | 0.7222 | 2026-04-10 15:20 | 2026-04-10 21:50 | 2026-04-13 06:00 | 15 | 2026-04-24 |   |
| 2 | 26-2204 | CDS | DO-A1 | 41-2207 | Bake after chrome | 30 | 0.8333 | 2026-04-13 06:00 | 2026-04-13 12:30 | 2026-04-14 12:30 | 16 | 2026-04-28 |   |
| 3 | 26-2216 | KMS | DX-A2 | 41-2207 | Bake after chrome | 24 | 0.6667 | 2026-04-14 06:00 | 2026-04-14 12:30 | 2026-04-15 12:30 | 16 | 2026-04-27 |   |
| 4 | 26-2213 | MRC | DO-A1 | 41-2207 | Bake after cad | 26 | 0.7222 | 2026-04-15 09:30 | 2026-04-15 12:30 | 2026-04-16 12:30 | 16 | 2026-04-24 | 2026-04-17 |
| 5 | 26-2303 | KMS | DX-A2 | 74-4402 | Bake after cad | 420 | 0.84 | 2026-04-16 09:00 | 2026-04-16 12:30 | 2026-04-17 12:30 | 16 | 2026-04-28 | 2026-04-21 |
| 6 | 26-2216 | KMS | DX-A2 | 41-2207 | Bake after cad | 24 | 0.6667 | 2026-04-17 09:30 | 2026-04-17 12:30 | 2026-04-20 06:00 | 16 | 2026-04-27 | 2026-04-21 |
| 7 | 26-2204 | CDS | DO-A1 | 41-2207 | Bake after cad | 30 | 0.8333 | 2026-04-20 06:00 | 2026-04-20 09:00 | 2026-04-21 09:00 | 17 | 2026-04-28 | 2026-04-22 |
| 8 | 26-2312 | MRC | DO-A1 | 74-4402 | Bake after cad | 380 | 0.76 | 2026-04-21 06:00 | 2026-04-21 09:30 | 2026-04-22 09:30 | 17 | 2026-04-30 | 2026-04-24 |
| 9 | 26-2207 | CDS | DO-A1 | 41-2207 | Bake after chrome | 28 | 0.7778 | 2026-04-22 06:00 | 2026-04-22 12:30 | 2026-04-23 12:30 | 17 | 2026-05-05 |   |
| 10 | 26-2240 | HAC | None | 41-2215 | Bake after cad | 56 | 0.9333 | 2026-04-23 08:30 | 2026-04-23 12:30 | 2026-04-24 12:30 | 17 | 2026-04-30 | 2026-04-28 |
| 11 | 26-2222 | HAC | None | 41-2207 | Bake after chrome | 34 | 0.9444 | 2026-04-24 06:00 | 2026-04-24 12:30 | 2026-04-27 06:00 | 17 | 2026-05-06 |   |
| 12 | 26-2207 | CDS | DO-A1 | 41-2207 | Bake after cad | 28 | 0.7778 | 2026-04-27 09:11 | 2026-04-27 12:11 | 2026-04-28 12:11 | 18 | 2026-05-05 | 2026-04-29 |
| 13 | 26-2234 | CDS | DO-A1 | 41-2215 | Bake after cad | 42 | 0.7 | 2026-04-28 08:11 | 2026-04-28 12:11 | 2026-04-29 12:11 | 18 | 2026-05-08 | 2026-04-30 |
| 14 | 26-2222 | HAC | None | 41-2207 | Bake after cad | 34 | 0.9444 | 2026-04-29 09:11 | 2026-04-29 12:11 | 2026-04-30 12:11 | 18 | 2026-05-06 | 2026-05-01 |
| 15 | 26-2306 | BFS | None | 74-4402 | Bake after cad | 360 | 0.72 | 2026-04-30 08:41 | 2026-04-30 12:11 | 2026-05-01 12:11 | 18 | 2026-05-07 | 2026-05-05 |
| 16 | 26-2225 | BFS | None | 41-2207 | Bake after chrome | 30 | 0.8333 | 2026-05-01 06:00 | 2026-05-01 12:30 | 2026-05-04 06:00 | 18 | 2026-05-12 |   |
| 17 | 26-2228 | HAC | None | 41-2215 | Bake after cad | 40 | 0.6667 | 2026-05-04 06:00 | 2026-05-04 10:00 | 2026-05-05 10:00 | 19 | 2026-05-08 | 2026-05-06 |
| 18 | 26-2210 | CDS | DO-A1 | 41-2207 | Bake after chrome | 32 | 0.8889 | 2026-05-05 06:00 | 2026-05-05 12:30 | 2026-05-06 12:30 | 19 | 2026-05-14 |   |
| 19 | 26-2225 | BFS | None | 41-2207 | Bake after cad | 30 | 0.8333 | 2026-05-06 09:30 | 2026-05-06 12:30 | 2026-05-07 12:30 | 19 | 2026-05-12 | 2026-05-08 |
| 20 | 26-2309 | HAC | None | 74-4402 | Bake after cad | 450 | 0.9 | 2026-05-07 09:00 | 2026-05-07 12:30 | 2026-05-08 12:30 | 19 | 2026-05-13 | 2026-05-12 |
| 21 | 26-2210 | CDS | DO-A1 | 41-2207 | Bake after cad | 32 | 0.8889 | 2026-05-08 10:25 | 2026-05-08 13:25 | 2026-05-11 06:00 | 19 | 2026-05-14 | 2026-05-12 |
| 22 | 26-2219 | TDA | None | 41-2207 | Bake after chrome | 16 | 0.4444 | 2026-05-11 06:00 | 2026-05-11 12:30 | 2026-05-12 12:30 | 20 | 2026-04-23 |   |
| 23 | 26-2219 | TDA | None | 41-2207 | Bake after cad | 16 | 0.4444 | 2026-05-14 06:00 | 2026-05-14 09:00 | 2026-05-15 09:00 | 20 | 2026-04-23 | 2026-05-18 |
| Reading it: runs 1 to 21 fill every weekday load from Friday April 10 through Friday May 8. Nothing is spare. Runs 22 and 23 are the Tri-Delta balance. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plating is timed to the oven. Do not start a tank until BK-2 will be open within 4 hours of the parts coming out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If Corvane has not answered by Monday April 13, the Kestrel rods (26-2216) take run 2 and Corvane drops in behind. If Corvane answers by Friday April 17 every date still holds. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DX goes ahead of DO, and DO ahead of unrated, wherever two lots want the same slot and one would miss its date. No such conflict is left in this order. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What happens if the order is changed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   |   |   | Late orders |   |   |   |   | Rated orders |   |   |   |   |
| This plan. Tri-Delta gets 8 from stock and 16 last. |   |   |   | Tri-Delta balance only: finishes Mon May 18. |   |   |   |   | All on time. Two to six days of margin. |   |   |   |   |
| Tri-Delta, all 24, at the front of BK-2. |   |   |   | Harrow springs 60157-05, one day late. Four lots finish on the promise date itself: 60174-02, 60132-01, 60174-01, 60219-01. |   |   |   |   | On time, but each loses two days of margin. Corvane 60219-01 is left with none. |   |   |   |   |
| Rev 2 order, first come first served, with full bakes. |   |   |   | Four lots: Tri-Delta 60244-01 by 14 days, 60167-02 by 3, 60174-01 by 2, 60219-01 by 1. |   |   |   |   | Two Corvane rod lots late. |   |   |   |   |
| This plan, one oven day lost. |   |   |   | None besides Tri-Delta balance. |   |   |   |   | All on time. |   |   |   |   |
| This plan, two oven days lost. |   |   |   | Harrow springs 60157-05, one day. |   |   |   |   | All on time. |   |   |   |   |
| This plan, three oven days lost. |   |   |   | Seven lots. |   |   |   |   | Corvane 60219-01 late. |   |   |   |   |
| Chrome bake needs only 8 hours (if the AMS 2460 issue on the PO allows it). |   |   |   | Tri-Delta balance finishes about Apr 28. Others gain days. |   |   |   |   | All on time. |   |   |   |   |

**Sheet: Finish test**

| Operation times behind the expected ship dates |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Only lots whose process or oven changes. Earlier operations keep rev 2 times. Lots not listed keep their rev 2 finish. |   |   |   |   |   |   |   |   |
| WO | SO line | Part | Qty | Op, new order | Work center | Start | Finish | Basis |
| 26-2204 | 60167-01 | 41-2207 | 30 | 80 | PL-3 | 2026-04-13 06:00 | 2026-04-13 12:30 | Timed to finish as the oven opens. Not before Corvane approval, Mon Apr 13 |
| 26-2204 | 60167-01 | 41-2207 | 30 | 90 | BK-2 | 2026-04-13 12:30 | 2026-04-14 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2204 | 60167-01 | 41-2207 | 30 | 100 | G-11 | 2026-04-14 14:30 | 2026-04-15 06:30 |   |
| 26-2204 | 60167-01 | 41-2207 | 30 | 110 | NDT | 2026-04-15 15:30 | 2026-04-15 17:48 |   |
| 26-2204 | 60167-01 | 41-2207 | 30 | 120 | PL-4 | 2026-04-20 06:00 | 2026-04-20 09:00 | Timed to finish as the oven opens |
| 26-2204 | 60167-01 | 41-2207 | 30 | 130 | BK-2 | 2026-04-20 09:00 | 2026-04-21 09:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2204 | 60167-01 | 41-2207 | 30 | 140 | PL-5 | 2026-04-21 11:00 | 2026-04-21 12:06 |   |
| 26-2204 | 60167-01 | 41-2207 | 30 | 150 | QA | 2026-04-21 21:06 | 2026-04-22 07:36 |   |
| 26-2204 | 60167-01 | 41-2207 | 30 | 160 | SHP | 2026-04-22 16:36 | 2026-04-22 18:00 |   |
| 26-2207 | 60167-02 | 41-2207 | 28 | 80 | PL-3 | 2026-04-22 06:00 | 2026-04-22 12:30 | Timed to finish as the oven opens. Not before Corvane approval, Mon Apr 13 |
| 26-2207 | 60167-02 | 41-2207 | 28 | 90 | BK-2 | 2026-04-22 12:30 | 2026-04-23 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2207 | 60167-02 | 41-2207 | 28 | 100 | G-11 | 2026-04-23 14:30 | 2026-04-23 23:00 |   |
| 26-2207 | 60167-02 | 41-2207 | 28 | 110 | NDT | 2026-04-24 15:00 | 2026-04-24 17:11 |   |
| 26-2207 | 60167-02 | 41-2207 | 28 | 120 | PL-4 | 2026-04-27 09:11 | 2026-04-27 12:11 | Timed to finish as the oven opens |
| 26-2207 | 60167-02 | 41-2207 | 28 | 130 | BK-2 | 2026-04-27 12:11 | 2026-04-28 12:11 | 24 hours. Unloaded when a plater is on shift |
| 26-2207 | 60167-02 | 41-2207 | 28 | 140 | PL-5 | 2026-04-28 14:11 | 2026-04-28 15:15 |   |
| 26-2207 | 60167-02 | 41-2207 | 28 | 150 | QA | 2026-04-29 07:15 | 2026-04-29 10:33 |   |
| 26-2207 | 60167-02 | 41-2207 | 28 | 160 | SHP | 2026-04-29 19:33 | 2026-04-29 20:53 |   |
| 26-2210 | 60219-01 | 41-2207 | 32 | 80 | PL-3 | 2026-05-05 06:00 | 2026-05-05 12:30 | Timed to finish as the oven opens. Not before Corvane approval, Mon Apr 13 |
| 26-2210 | 60219-01 | 41-2207 | 32 | 90 | BK-2 | 2026-05-05 12:30 | 2026-05-06 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2210 | 60219-01 | 41-2207 | 32 | 100 | G-11 | 2026-05-06 14:30 | 2026-05-07 07:00 |   |
| 26-2210 | 60219-01 | 41-2207 | 32 | 110 | NDT | 2026-05-07 16:00 | 2026-05-07 18:25 |   |
| 26-2210 | 60219-01 | 41-2207 | 32 | 120 | PL-4 | 2026-05-08 10:25 | 2026-05-08 13:25 | Timed to finish as the oven opens |
| 26-2210 | 60219-01 | 41-2207 | 32 | 130 | BK-2 | 2026-05-08 13:25 | 2026-05-11 06:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2210 | 60219-01 | 41-2207 | 32 | 140 | PL-5 | 2026-05-11 08:00 | 2026-05-11 09:08 |   |
| 26-2210 | 60219-01 | 41-2207 | 32 | 150 | QA | 2026-05-11 18:08 | 2026-05-11 21:50 |   |
| 26-2210 | 60219-01 | 41-2207 | 32 | 160 | SHP | 2026-05-12 13:50 | 2026-05-12 15:18 |   |
| 26-2213 | 60184-01 | 41-2207 | 26 | 80 | PL-3 | 2026-04-10 15:20 | 2026-04-10 21:50 | Timed to finish as the oven opens |
| 26-2213 | 60184-01 | 41-2207 | 26 | 90 | BK-2 | 2026-04-10 21:50 | 2026-04-13 06:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2213 | 60184-01 | 41-2207 | 26 | 100 | G-11 | 2026-04-13 08:00 | 2026-04-13 16:00 |   |
| 26-2213 | 60184-01 | 41-2207 | 26 | 110 | NDT | 2026-04-14 08:00 | 2026-04-14 10:04 |   |
| 26-2213 | 60184-01 | 41-2207 | 26 | 120 | PL-4 | 2026-04-15 09:30 | 2026-04-15 12:30 | Timed to finish as the oven opens |
| 26-2213 | 60184-01 | 41-2207 | 26 | 130 | BK-2 | 2026-04-15 12:30 | 2026-04-16 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2213 | 60184-01 | 41-2207 | 26 | 140 | PL-5 | 2026-04-16 14:30 | 2026-04-16 15:31 |   |
| 26-2213 | 60184-01 | 41-2207 | 26 | 150 | QA | 2026-04-17 07:31 | 2026-04-17 10:37 |   |
| 26-2213 | 60184-01 | 41-2207 | 26 | 160 | SHP | 2026-04-17 19:37 | 2026-04-17 20:54 |   |
| 26-2216 | 60192-01 | 41-2207 | 24 | 80 | PL-3 | 2026-04-14 06:00 | 2026-04-14 12:30 | Timed to finish as the oven opens |
| 26-2216 | 60192-01 | 41-2207 | 24 | 90 | BK-2 | 2026-04-14 12:30 | 2026-04-15 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2216 | 60192-01 | 41-2207 | 24 | 100 | G-11 | 2026-04-15 14:30 | 2026-04-15 22:00 |   |
| 26-2216 | 60192-01 | 41-2207 | 24 | 110 | NDT | 2026-04-16 14:00 | 2026-04-16 15:56 |   |
| 26-2216 | 60192-01 | 41-2207 | 24 | 120 | PL-4 | 2026-04-17 09:30 | 2026-04-17 12:30 | Timed to finish as the oven opens |
| 26-2216 | 60192-01 | 41-2207 | 24 | 130 | BK-2 | 2026-04-17 12:30 | 2026-04-20 06:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2216 | 60192-01 | 41-2207 | 24 | 140 | PL-5 | 2026-04-20 08:00 | 2026-04-20 08:59 |   |
| 26-2216 | 60192-01 | 41-2207 | 24 | 150 | QA | 2026-04-20 17:59 | 2026-04-20 20:53 |   |
| 26-2216 | 60192-01 | 41-2207 | 24 | 160 | SHP | 2026-04-21 12:53 | 2026-04-21 14:06 |   |
| 26-2219 | 60244-01 | 41-2207 | 16 | 80 | PL-3 | 2026-05-11 06:00 | 2026-05-11 12:30 | Timed to finish as the oven opens |
| 26-2219 | 60244-01 | 41-2207 | 16 | 90 | BK-2 | 2026-05-11 12:30 | 2026-05-12 12:30 | 24 hours. Unloaded when a plater is on shift |
| 26-2219 | 60244-01 | 41-2207 | 16 | 100 | G-11 | 2026-05-12 14:30 | 2026-05-12 20:00 |   |
| 26-2219 | 60244-01 | 41-2207 | 16 | 110 | NDT | 2026-05-13 12:00 | 2026-05-13 13:28 |   |
| 26-2219 | 60244-01 | 41-2207 | 16 | 120 | PL-4 | 2026-05-14 06:00 | 2026-05-14 09:00 | Timed to finish as the oven opens |
| 26-2219 | 60244-01 | 41-2207 | 16 | 130 | BK-2 | 2026-05-14 09:00 | 2026-05-15 09:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2219 | 60244-01 | 41-2207 | 16 | 140 | PL-5 | 2026-05-15 11:00 | 2026-05-15 11:49 |   |
| 26-2219 | 60244-01 | 41-2207 | 16 | 150 | QA | 2026-05-15 20:49 | 2026-05-15 22:55 |   |
| 26-2219 | 60244-01 | 41-2207 | 16 | 160 | SHP | 2026-05-18 14:55 | 2026-05-18 15:54 |   |
| 26-2222 | 60149-01 | 41-2207 | 34 | 80 | PL-3 | 2026-04-24 06:00 | 2026-04-24 12:30 | Timed to finish as the oven opens |
| 26-2222 | 60149-01 | 41-2207 | 34 | 90 | BK-2 | 2026-04-24 12:30 | 2026-04-27 06:00 | 24 hours. Unloaded when a plater is on shift |
| 26-2222 | 60149-01 | 41-2207 | 34 | 100 | G-11 | 2026-04-27 08:00 | 2026-04-27 18:00 |   |

… (95 more rows in the original file)

**Sheet: Bake log**

| Every bake in the shop log, October 1, 2025 to March 13, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cart hours include loading and heat-up, so time at temperature is less. The calendar allows 1 hour for both. Only the recorder charts in the plating office show the true soak. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Part | Op | Oven | Recipe | Qty | Plating out | Cart in | Cart out | Hours, plating to oven | Cart hours | Hours needed | Finding | Note |
| 25-1012 | 41-2207 | 090 | BK-2 | R375 | 20 | 2025-10-02 13:24 | 2025-10-02 14:36 | 2025-10-03 14:45 | 1.2 | 24.15 | 23 | OK |   |
| 25-1012 | 41-2207 | 130 | BK-2 | R375 | 20 | 2025-10-07 12:19 | 2025-10-07 14:48 | 2025-10-08 14:54 | 2.4833 | 24.1 | 23 | OK |   |
| 25-1027 | 41-2215 | 090 | BK-2 | R375 | 30 | 2025-10-09 12:26 | 2025-10-09 13:51 | 2025-10-10 13:18 | 1.4167 | 23.45 | 23 | OK |   |
| 25-1034 | 52-1108 | 120 | BK-1 | R275 | 22 | 2025-10-10 12:46 | 2025-10-10 14:05 | 2025-10-10 22:30 | 1.3167 | 8.4167 | 5 | OK |   |
| 25-1040 | 41-2207 | 090 | BK-2 | R375 | 18 | 2025-10-13 13:26 | 2025-10-13 14:48 | 2025-10-14 14:14 | 1.3667 | 23.4333 | 23 | OK |   |
| 25-1055 | 74-4402 | 090 | BK-2 | R375 | 300 | 2025-10-15 12:41 | 2025-10-15 14:21 | 2025-10-16 14:05 | 1.6667 | 23.7333 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| 25-1040 | 41-2207 | 130 | BK-2 | R375 | 18 | 2025-10-16 16:55 | 2025-10-16 17:27 | 2025-10-17 17:32 | 0.5333 | 24.0833 | 23 | OK |   |
| 25-1071 | 41-2207 | 090 | BK-2 | R375 | 22 | 2025-10-21 17:13 | 2025-10-21 17:39 | 2025-10-21 20:46 | 0.4333 | 3.1167 | 23 | SHORT |   |
| 25-1071 | 41-2207 | 130 | BK-2 | R375 | 22 | 2025-10-23 16:15 | 2025-10-23 16:59 | 2025-10-23 20:15 | 0.7333 | 3.2667 | 23 | SHORT |   |
| 25-1089 | 41-2215 | 090 | BK-2 | R375 | 28 | 2025-10-28 11:33 | 2025-10-28 12:15 | 2025-10-29 12:17 | 0.7 | 24.0333 | 23 | OK |   |
| 25-1098 | 41-2207 | 090 | BK-2 | R375 | 16 | 2025-10-30 13:08 | 2025-10-30 13:37 | 2025-10-31 13:50 | 0.4833 | 24.2167 | 23 | OK |   |
| 25-1102 | 52-1108 | 120 | BK-1 | R275 | 20 | 2025-10-31 12:47 | 2025-10-31 13:47 | 2025-10-31 22:13 | 1 | 8.4333 | 5 | OK |   |
| 25-1098 | 41-2207 | 130 | BK-2 | R375 | 16 | 2025-11-04 11:03 | 2025-11-04 12:08 | 2025-11-05 11:16 | 1.0833 | 23.1333 | 23 | OK |   |
| 25-1117 | 74-4402 | 090 | BK-2 | R375 | 260 | 2025-11-05 11:27 | 2025-11-05 13:25 | 2025-11-06 12:59 | 1.9667 | 23.5667 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| 25-1126 | 41-2207 | 090 | BK-2 | R375 | 24 | 2025-11-10 16:49 | 2025-11-10 18:48 | 2025-11-11 18:01 | 1.9833 | 23.2167 | 23 | OK |   |
| 25-1139 | 41-2215 | 090 | BK-2 | R375 | 32 | 2025-11-12 16:32 | 2025-11-12 17:23 | 2025-11-12 20:31 | 0.85 | 3.1333 | 23 | SHORT |   |
| 25-1126 | 41-2207 | 130 | BK-2 | R375 | 24 | 2025-11-13 11:11 | 2025-11-13 13:37 | 2025-11-14 13:10 | 2.4333 | 23.55 | 23 | OK |   |
| 25-1133 | 52-1108 | 120 | BK-2 | R375 | 20 | 2025-11-13 11:23 | 2025-11-13 13:38 | 2025-11-14 13:12 | 2.25 | 23.5667 | 5 | OVER TEMPERATURE | Shaft case tempered at 300F. Put in at 375F with rod lot 25-1126. |
| 25-1163 | 41-2207 | 090 | BK-2 | R375 | 20 | 2025-11-18 17:26 | 2025-11-18 17:58 | 2025-11-18 21:03 | 0.5333 | 3.0833 | 23 | SHORT | The 24-hour bake at op 130 does not recover this one. |
| 25-1163 | 41-2207 | 130 | BK-2 | R375 | 20 | 2025-11-20 11:12 | 2025-11-20 11:45 | 2025-11-21 11:51 | 0.55 | 24.1 | 23 | OK |   |
| 25-1170 | 74-4402 | 090 | BK-2 | R375 | 280 | 2025-11-21 16:48 | 2025-11-21 18:28 | 2025-11-21 21:34 | 1.6667 | 3.1 | 23 | SHORT | Also load tested before this bake. See Suspect lots. |
| 25-1204 | 41-2207 | 090 | BK-2 | R375 | 18 | 2025-12-02 13:39 | 2025-12-02 14:10 | 2025-12-03 13:35 | 0.5167 | 23.4167 | 23 | OK |   |
| 25-1212 | 41-2215 | 090 | BK-2 | R375 | 26 | 2025-12-04 12:18 | 2025-12-04 12:39 | 2025-12-05 11:46 | 0.35 | 23.1167 | 23 | OK |   |
| 25-1218 | 52-1108 | 120 | BK-1 | R275 | 18 | 2025-12-05 12:22 | 2025-12-05 12:55 | 2025-12-05 21:16 | 0.55 | 8.35 | 5 | OK |   |
| 25-1204 | 41-2207 | 130 | BK-2 | R375 | 18 | 2025-12-08 11:21 | 2025-12-08 15:01 | 2025-12-09 14:31 | 3.6667 | 23.5 | 23 | OK |   |
| 25-1231 | 41-2207 | 090 | BK-2 | R375 | 18 | 2025-12-10 13:16 | 2025-12-10 14:32 | 2025-12-11 14:11 | 1.2667 | 23.65 | 23 | OK |   |
| 25-1231 | 41-2207 | 130 | BK-2 | R375 | 18 | 2025-12-15 16:28 | 2025-12-15 16:51 | 2025-12-15 20:00 | 0.3833 | 3.15 | 23 | SHORT |   |
| 25-1240 | 74-4402 | 090 | BK-2 | R375 | 320 | 2025-12-16 11:00 | 2025-12-16 12:48 | 2025-12-17 12:41 | 1.8 | 23.8833 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| 26-0031 | 41-2207 | 090 | BK-2 | R375 | 20 | 2026-01-06 13:58 | 2026-01-06 20:17 | 2026-01-07 20:04 | 6.3167 | 23.7833 | 23 | LATE START | Late start after chrome. |
| 26-0031 | 41-2207 | 130 | BK-2 | R375 | 20 | 2026-01-12 11:54 | 2026-01-12 12:49 | 2026-01-13 12:26 | 0.9167 | 23.6167 | 23 | OK |   |
| 26-0058 | 74-4402 | 090 | BK-2 | R375 | 300 | 2026-01-13 12:39 | 2026-01-13 14:22 | 2026-01-14 13:55 | 1.7167 | 23.55 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| 26-0062 | 52-1108 | 120 | BK-1 | R275 | 20 | 2026-01-14 11:58 | 2026-01-14 12:35 | 2026-01-14 21:19 | 0.6167 | 8.7333 | 5 | OK | Good lot for Meridian 60184-04. |
| 26-0067 | 41-2207 | 090 | BK-2 | R375 | 22 | 2026-01-15 14:03 | 2026-01-15 14:54 | 2026-01-16 15:17 | 0.85 | 24.0167 | 23 | CHART CHECK | Door alarm, 22 minutes out of cycle, load left in zone, then 20.6 hours more. Chart decides. |
| 26-0071 | 41-2230 | 050 | BK-2 | R375 | 44 | 2026-01-16 16:13 | 2026-01-16 16:57 | 2026-01-16 20:03 | 0.7333 | 3.1 | 0 | Not required | Cap at 125-145 KSI. Bake not required, no harm. |
| 26-0044 | 41-2215 | 090 | BK-2 | R375 | 30 | 2026-01-20 11:33 | 2026-01-20 19:51 | 2026-01-21 19:23 | 8.3 | 23.5333 | 23 | LATE START | Late start after cad on 300M. |
| 26-0067 | 41-2207 | 130 | BK-2 | R375 | 22 | 2026-01-22 11:38 | 2026-01-22 13:10 | 2026-01-23 12:26 | 1.5333 | 23.2667 | 23 | OK |   |
| 26-0118 | 41-2207 | 090 | BK-2 | R375 | 22 | 2026-01-28 13:23 | 2026-01-28 17:09 | 2026-01-29 16:20 | 3.7667 | 23.1833 | 23 | OK | Stock lot for Tri-Delta. Loaded 3.8 hours after plating, inside the limit. Check chart for 23 hours at temperature before shipping. |
| 26-0118 | 41-2207 | 130 | BK-2 | R375 | 22 | 2026-02-02 16:36 | 2026-02-02 17:42 | 2026-02-03 16:55 | 1.1 | 23.2167 | 23 | OK | Stock lot for Tri-Delta. Check chart for 23 hours at temperature before shipping. |
| 26-0125 | 41-2215 | 090 | BK-2 | R375 | 28 | 2026-02-04 16:38 | 2026-02-04 18:27 | 2026-02-05 17:35 | 1.8167 | 23.1333 | 23 | OK |   |
| 26-0160 | 74-4402 | 090 | BK-2 | R375 | 260 | 2026-02-10 11:04 | 2026-02-10 13:17 | 2026-02-11 12:52 | 2.2167 | 23.5833 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| 26-0165 | 52-1108 | 120 | BK-1 | R275 | 22 | 2026-02-11 11:19 | 2026-02-11 12:13 | 2026-02-11 20:28 | 0.9 | 8.25 | 5 | OK |   |
| 26-0171 | 41-2207 | 090 | BK-2 | R375 | 16 | 2026-02-16 13:55 | 2026-02-16 14:38 | 2026-02-17 14:51 | 0.7167 | 24.2167 | 23 | OK |   |
| 26-0171 | 41-2207 | 130 | BK-2 | R375 | 16 | 2026-02-19 12:26 | 2026-02-19 13:49 | 2026-02-20 13:50 | 1.3833 | 24.0167 | 23 | OK |   |
| 26-0187 | 41-2207 | 090 | BK-2 | R375 | 20 | 2026-02-23 14:20 | 2026-02-23 14:50 | 2026-02-24 14:34 | 0.5 | 23.7333 | 23 | OK |   |
| 26-0187 | 41-2207 | 130 | BK-2 | R375 | 20 | 2026-02-26 11:25 | 2026-02-26 13:37 | 2026-02-27 13:04 | 2.2 | 23.45 | 23 | OK |   |
| 26-0211 | 41-2207 | 090 | BK-2 | R375 | 18 | 2026-03-02 12:39 | 2026-03-02 13:10 | 2026-03-03 12:29 | 0.5167 | 23.3167 | 23 | OK |   |
| 26-0189 | 41-2215 | 090 | BK-2 | R375 | 24 | 2026-03-04 12:02 | 2026-03-04 12:45 | 2026-03-05 11:52 | 0.7167 | 23.1167 | 23 | OK |   |
| 26-0211 | 41-2207 | 130 | BK-2 | R375 | 18 | 2026-03-05 16:28 | 2026-03-05 17:59 | 2026-03-06 17:15 | 1.5167 | 23.2667 | 23 | OK |   |
| 26-0221 | 41-2215 | 090 | BK-2 | R375 | 26 | 2026-03-09 11:34 | 2026-03-09 13:49 | 2026-03-10 13:04 | 2.25 | 23.25 | 23 | OK |   |
| 26-0208 | 74-4402 | 090 | BK-2 | R375 | 280 | 2026-03-11 11:08 | 2026-03-11 13:51 | 2026-03-12 13:08 | 2.7167 | 23.2833 | 23 | OK | Also load tested before this bake. See Suspect lots. |
| Bakes on rods, rev D pins and springs |   |   |   |   |   |   |   |   | 43 |   |   |   |   |
| of which short |   |   |   |   |   |   |   |   | 6 |   |   |   |   |
| of which started late |   |   |   |   |   |   |   |   | 2 |   |   |   |   |
| with cart time of 23 hours or more |   |   |   |   |   |   |   |   | 37 |   |   |   |   |
| with cart time between 23 and 24 hours (soak may be under 23, check chart) |   |   |   |   |   |   |   |   | 28 |   |   |   |   |

**Sheet: Dimension checks**

| Do the routing sizes produce the drawing sizes? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue cells are inputs from the routing or drawing. The rest are formulas. |   |   |   |   |   |   |
| Check | Min | Max | Drawing min | Drawing max | Result | Arithmetic |
| 41-2207 rod: chromium thickness after grind |   |   |   |   |   |   |
| Pre-plate OD, op 030 | 1.4925 | 1.4935 |   |   |   |   |
| Finish grind OD, op 100 | 1.4975 | 1.4985 |   |   |   |   |
| Chromium per side | 0.002 | 0.003 | 0.002 | 0.003 | OK | Half the difference in diameter |
| 52-1108 shaft: effective case on journals after grind |   |   |   |   |   |   |
| Coupon case, op 040 | 0.026 | 0.034 |   |   |   |   |
| Grind stock per side, op 020 | 0.004 | 0.006 |   |   |   |   |
| Case after grind | 0.02 | 0.03 | 0.02 | 0.03 | OK | Coupon case less grind stock |
| 52-1120 gear: effective case on flanks after grind |   |   |   |   |   |   |
| Coupon case, op 040 | 0.033 | 0.041 |   |   |   |   |
| Grind stock per flank, op 020 | 0.006 | 0.008 |   |   |   |   |
| Case after grind | 0.025 | 0.035 | 0.025 | 0.035 | OK | Coupon case less grind stock |
| 63-3301 manifold: main bore after hard anodize (half of the coating builds outward on each wall) |   |   |   |   |   |   |
| Rev B bore, routing 05 op 030 | 1.2512 | 1.2518 |   |   |   |   |
| Rev B coating | 0.0008 | 0.0012 |   |   |   |   |
| Rev B finished bore | 1.25 | 1.251 | 1.25 | 1.251 | OK | Bore less one coating thickness (half on each of two walls) |
| Rev C bore, routing 06 op 030, as written | 1.2512 | 1.2518 |   |   |   |   |
| Rev C coating | 0.0018 | 0.0022 |   |   |   |   |
| Rev C finished bore, as written | 1.249 | 1.25 | 1.25 | 1.251 | OUT | Undersize. Cannot be honed (TPS-330) |
| Rev C bore, corrected | 1.2522 | 1.2528 |   |   |   |   |
| Rev C finished bore, corrected | 1.25 | 1.251 | 1.25 | 1.251 | OK | Open the pre-anodize bore by .0010 |
| 41-2215 pin: OD after coating (routing gives no pre-finish size) |   |   |   |   |   |   |
| Rev D pre-plate OD, suggested | 2.2465 | 2.2469 |   |   |   |   |
| Rev D cad per side, routing 09 | 0.0005 | 0.0008 |   |   |   |   |
| Rev D finished OD | 2.2475 | 2.2485 | 2.2475 | 2.2485 | OK | OD plus two coating thicknesses |
| Rev E pre-coat OD, single size | 2.2465 | 2.2465 |   |   |   |   |
| Rev E aluminum per side, routing 10 | 0.0005 | 0.001 |   |   |   |   |
| Rev E finished OD | 2.2475 | 2.2485 | 2.2475 | 2.2485 | OK | Coating spread uses the whole OD tolerance. No grind tolerance is left |
| Rev E pre-coat OD, if Mobile holds .0005-.0008 | 2.2465 | 2.2469 |   |   |   |   |
| Rev E aluminum per side, tightened | 0.0005 | 0.0008 |   |   |   |   |
| Rev E finished OD | 2.2475 | 2.2485 | 2.2475 | 2.2485 | OK | Gives the grinder .0004 |

**Sheet: Corvane clock**

| How long Corvane has, and when its lots can move |   |   |
|---|---|---|
| QC-07: answer within 15 working days of receipt. Corvane counts from the day after we submit and works Good Friday, so no holiday is taken out. |   |   |
| Item | Date | Note |
| David starts the routing changes | 2026-03-18 | Two working days to release |
| Routings released | 2026-03-20 | Formula |
| Submitted to Corvane (change this date to test) | 2026-03-20 | Same day as release. Input |
| Corvane answer due | 2026-04-10 | 15 working days, counting from the day after |
| First day a Corvane lot may enter a changed operation | 2026-04-13 | No lot may enter a changed operation until approval is in hand |
| Last safe answer date | 2026-04-17 | From the oven test. First Corvane rods load Monday April 20 and 60167-01 ships one day ahead of its promise |
| Last safe submittal date | 2026-03-27 | After this, 60167-01 (Apr 28) is at risk |
| Slack | 5 | Working days between answer due and last safe answer |
| Submittal | Plan | What changes and which lots wait |
| 41-2207 rev F | PP-0217 | Bake at ops 090 and 130. Lots 26-2204, 26-2207, 26-2210 stop before op 080 chrome |
| 41-2215 rev D | PP-0231 | Bake at op 090, pre-plate OD at op 030. Lot 26-2234 stops before op 080. If the OD is treated as a change, it stops before op 030 instead |
| 63-3301 rev C | PP-0302 | Bore size at op 030. Lot 26-2270 stops before op 030 |
| 41-2252 rev B | PP-0309 | Penetrant before peen. Lot 26-2315 stops before op 040 |
| 41-2230 rev E | PP-0274 | No change. Lot 26-2291 can run |

**Sheet: Stock**

| Finished goods by lot |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the March 13 stock report, checked against the shop log. |   |   |   |   |   |   |   |
| Part | Rev | Lot | On hand | Allocated now | Can it ship? | Why | Use it for |
| 41-2207 | F | 25-1231 | 18 | None | NO | Cad bake 3.2 hours | Tag for MRB |
| 41-2207 | F | 26-0118 | 8 | None | YES, after chart | Both bakes 23.2 hours on the cart, started in 3.8 and 1.1 hours | Tri-Delta 60244-01. Six for the three freighters, two spare |
| 41-2215 | D | 26-0044 | 30 | 12 to 60132-02 | NO | 8.3 hours between cad and bake, 300M | Tag for MRB |
| 41-2230 | E | 26-0071 | 26 | 20 to 60202-07 | YES | Extra bake not required, no harm | Bluestem 60202-07. 6 left over |
| 41-2252 | A | 25-1236 | 4 | None | SPARES ONLY | Rev A (ECN 26-019) | No open spares order |
| 52-1108 | G | 25-1133 | 10 | 10 to 60184-04 | NO | 375F bake on a 300F temper | Tag for MRB and hardness check |
| 52-1108 | G | 26-0062 | 11 | 8 to 60174-03 | YES | BK-1, 275F, 8.7 hours | 10 to Meridian 60184-04 (DO rated), 1 to Bluestem 60174-03 |
| 52-1120 | G | 26-0099 | 9 | None | NOT FOR REV H | Open orders are rev H | None open |
| 63-3301 | B | 26-0180 | 3 | None | YES, REV B ONLY | Rev B | Cover for Harrow 60122-01 if the lot runs short |
| 63-3315 | C | 26-0039 | 22 | None | YES | In sequence | Cover for any sleeve order |
| 74-4402 | D | 26-0058 | 60 | None | NO | Load tested before bake | Tag for MRB |

**Sheet: Assumptions**

| What I assumed and what would change the answer |   |   |   |
|---|---|---|---|
| No. | Assumption or open point | If it is wrong | Who can settle it |
| 1 | The plating specifications are not in the folder. I used 375F, 23 hours, started within 4 hours, for chrome and cad on rods, cad on 300M pins and cad on springs. I used 275F for the carburized shafts. | Cad is the firmer of the two. If the AMS 2460 issue on a PO allows a shorter chrome bake, the oven eases and the Tri-Delta balance could finish about April 28. The 3-hour runs still fail: about 2 hours at temperature once heat-up is taken out. | Ruben, David |
| 2 | The log gives cart times, not time at temperature. Most long bakes show 23.1 to 24.2 cart hours. If heat-up took the full hour allowed, some were a little under 23 at temperature. | More lots join the suspect list, and lot 26-0118 may not ship to Tri-Delta. Pull charts for every 23-hour run with under 24 cart hours (28 on the Bake log tab). | Ruben |
| 3 | If lot 26-0118 fails its chart, there are no good rods in stock. | Tri-Delta's 24 would have to go at the front of BK-2 on April 14 and finish about April 21. Harrow springs 60157-05 would slip a day and every rated lot that bakes would lose two days of margin. That decision is needed by April 10. | Monique |
| 4 | David can release seven routing corrections by Friday March 20. Corvane takes its full 15 working days and says yes. | Last safe submittal is March 27. After that 60167-01 slips day for day. | David, Ngozi |
| 5 | Blanks exist for 12 more pins on WO 26-2240 and 7 more shafts on WO 26-2252. | If not, fill the older line first from the same lot and short the later one. 60132-02 and 60174-03 then close with the next lot of that part. | Dylan |
| 6 | Rev 2 start dates cannot be pulled earlier (Dylan, March 13). I kept all upstream times as scheduled. | No effect on the verdicts. | Dylan |
| 7 | A Friday load stays in the oven until Monday. I assumed the extra soak does no harm at 375F: all of these steels are tempered or stress relieved above that. | If Friday loads must come out on time, the oven gets four runs a week and several more dates fail. | David |
| 8 | The six freighter rods are the urgent need. Rosa says the other 18 are for heavy checks over the summer. | If Tri-Delta needs more than 8 before May 22, the balance can move to about May 13 without making another order late. | Rosa |
| 9 | A rating obliges us to schedule the order so that it meets its date, ahead of unrated work where they conflict. DX goes ahead of DO (QC-18, 15 CFR 700). I have not reviewed this with counsel. | If a rated date slips later, the customer has to be told promptly with a new date. | Ngozi |
| 10 | The two-business-day notice clock starts when I reached this conclusion, Wednesday March 18. That makes Friday March 20 the last day. | A customer could argue it started Monday. Send the notices today. | Ngozi |
| 11 | Harrow 60157-02 shows rev H gears on a PO dated January 8. Rev H was issued January 20. | If the PO says rev G, it needs a one-line amendment before shipping (QC-12). Finished part is the same. | Ngozi |
| 12 | Amendment 1 to Corvane PO CDS-450071830 added source inspection to "rod line". There are two rod lines. The note is on 60167-01 only. | 60167-02 needs a 48-hour notice as well. No date effect if booked early. | Ngozi |
| 13 | If Harrow amends 60132-01 to rev E, it needs no bake and frees one oven run. | Useful but not counted on. It would have to arrive by about April 10 to hold the May 8 date through Mobile. | Ngozi |
| 14 | "David" is D. Gilbert, who signs the ECNs. "Lawrence" is L. Pierce. | Names only. | Monique |

## Memo\_actuation\_cell\_rev2.docx

[Open the file](output/Memo_actuation_cell_rev2.docx) · Word document, 41 KB

**MEMO**

**To:** Monique Hunt, Director of Operations

**From:** Frances Ramirez, Senior Industrial Engineer

**Date:** Wednesday, March 18, 2026

**Re:** Actuation cell, weeks 14 to 21, rev 2: do not sign it yet

**Do not sign rev 2.** Six of the nine parts have a routing that makes them wrong, four work orders are on the wrong drawing revision, and the main bake oven, BK-2, is scheduled for about a sixth of the time it needs. Release 13 work orders on Thursday as they stand: all the gears, sleeves and end caps, plus rev E pin orders 60143-01 and 60202-01. The other 27 can follow once their fixes are in. With those fixes, and Tri-Delta handled as below, **41 of the 44 promise dates stand**. Six of those also need Corvane to approve changes by April 10.

##### This cannot wait until Thursday: parts already delivered

The shop log shows parts we shipped since October that do not meet the plating specifications. Under-baked high-strength steel can crack in service without warning. All five affected customers require written notice within two business days, and notice may not wait for root cause. **Please have Ngozi send the notices today. Friday is the last day.**

| **Customer** | **Delivered lots**                                                               | **What happened**                                                                                                     |
|--------------|----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Harrow       | 32 pins (25-1139), 22 rods (25-1071), 10 shafts (25-1133), 240 springs (26-0058) | Pins and rods baked 3 hours, not 23. Shafts baked 100F too hot, which softens the case. Springs tested before baking. |
| Corvane      | 20 rods (25-1163)                                                                | Chrome bake 3 hours                                                                                                   |
| Meridian     | 20 rods (26-0031), 320 springs (25-1240)                                         | Rods waited 6 hours to go in the oven; the limit is 4. Springs tested before baking.                                  |
| Kestrel      | 840 springs (25-1055, 25-1170, 26-0160)                                          | Tested before baking. Lot 25-1170 was also baked only 3 hours.                                                        |
| Bluestem     | 540 springs (25-1117, 26-0208)                                                   | Tested before baking. 26-0208 shipped last Friday; try to stop it.                                                    |

The Harrow pins worry me most: they are the strongest steel we plate. Joyce also needs to tag 118 pieces in finished stores today. They include 12 pins and 10 shafts promised to Harrow and Meridian in two weeks. One more Bluestem rod lot (26-0067) depends on its oven chart. The log only goes back to October and the rod routing dates from 2021, so earlier lots need checking too.

##### What is wrong in the package

The routings say to bake plated parts for 3 hours. The specifications require 23. Most loads ran overnight, close to the full time. Six loads went in late in the day and were pulled after 3 hours, as the routing says. The routing is at fault, not the crew. Dylan took his four-hour oven blocks from the same routing, which is why rev 2 looks under half loaded.

| **Part**                         | **Routing says**             | **Has to be**                                                                 |
|----------------------------------|------------------------------|-------------------------------------------------------------------------------|
| Rods 41-2207; rev D pins 41-2215 | Bake 375F, 3 hours           | Bake 375F, 23 hours, started within 4 hours of plating. Rods are baked twice. |
| Springs 74-4402                  | Load test, then bake 3 hours | Bake 23 hours, then load test                                                 |
| Shafts 52-1108                   | Bake at 375F with the rods   | Bake at 275F in the small oven, BK-1. The floor already does this.            |
| Rev C manifolds 63-3301          | Bore 1.2512/1.2518           | Bore 1.2522/1.2528. The thicker coating closes the old bore to undersize.     |
| Clevises 41-2252                 | Peen, then penetrant inspect | Penetrant inspect first. Peening can hide a crack.                            |

Gears, sleeves, end caps and rev E pins are right. The four orders on the wrong revision are Harrow 60132-01 and Corvane 60178-01 (build rev D, not E), Harrow 60139-01 (build rev E, not D) and Harrow 60122-01 (build rev B, not C). In each case the customer’s PO settles it, not our change notice.

##### What has to change, in this order

1.  **Today. Ngozi and Joyce:** send the customer notices. Tag the suspect stock.

2.  **Today. Ruben:** post a stop at the ovens. Nothing on the 375F recipe comes out under 23 hours at temperature, and no shafts go in BK-2. Pull the oven charts for rod lots 26-0118 and 26-0067.

3.  **By Friday, March 20. David:** release the corrected routings and make the rev B manifold routing active again. He and Ruben must check the bake values against the specifications, which are not in the folder.

4.  **Friday, March 20. Ngozi and David:** submit four revised plans to Corvane (rods, pins, manifolds, clevises). Corvane has 15 working days, so its answer is due April 10. Six of its seven lots can start but must stop before the changed step until then. If we submit after March 27, Corvane’s first rod order, 60167-01, is at risk.

5.  **Next week. Dylan:** build rev 3 with the right revisions, shafts in BK-1, and BK-2 loaded with rated orders first. The Oven plan tab has one order that works.

6.  **Before first shipment. Ngozi:** send Meridian, Kestrel and Bluestem written notice of the process changes. They do not have to approve them.

##### The work does not all fit on time. Tri-Delta’s last 16 rods give.

BK-2 is the limit. At 24 hours a run and no Saturday loading it takes five loads a week. The work needs 23 loads, and rev 2 would want 12 of them in the week of April 13. Every load from April 10 to May 8 is needed for the other customers’ dates. Tri-Delta’s two loads come after that.

Kestrel, Corvane and Meridian orders carry defense ratings. We are required to protect those dates ahead of unrated work, whether or not anyone calls us. Tri-Delta, Harrow and Bluestem are unrated. Of those, Tri-Delta is the only one we know has parts it does not need until summer.

##### What to tell Rosa and Lawrence

**Tri-Delta gets its airplanes flying first, from stock.** Three freighters need six rods. We have eight good ones (lot 26-0118) and can ship them by Friday if the charts confirm the bake. The other 18 in stores had a 3-hour bake and must not ship. The remaining 16 rods, for summer heavy checks, ship by **May 22**. Lawrence needs to take back April 23 for all 24.

Putting all 24 at the front would not help the freighters: those rods would finish about April 21. It would make Harrow’s springs a day late, take two days of margin from every rated lot in that oven, and leave one Corvane rod order with none.

##### Are the promised dates real?

Three are not:

| **Order**                              | **Promised** | **Real date**                                                                                                            |
|----------------------------------------|--------------|--------------------------------------------------------------------------------------------------------------------------|
| Tri-Delta 60244-01, 24 rods            | April 23     | 8 by March 20, 16 by May 22                                                                                              |
| Harrow 60132-02, 12 pins from stock    | April 2      | April 30. Stock lot is bad. Add 12 to work order 26-2240.                                                                |
| Bluestem 60174-03, 8 shafts from stock | April 2      | 1 on April 2, 7 by April 30. Meridian’s stock lot is bad and its order is rated, so it takes 10 of these 11 good shafts. |

The rest stand, but the oven has no spare days before May 11. We can lose one oven day. Losing two makes Harrow’s springs (60157-05) late. Losing three makes seven orders late, one of them Corvane’s.

##### What I assumed

**The specifications are not in the folder.** The 23 hours, the 4-hour limit and the 275F for shafts come from my knowledge of them. If the chrome specification allows a shorter bake, the oven eases and Tri-Delta’s 16 could ship around the end of April. The 3-hour loads would still fail.

**The log records time in the oven, not time at temperature.** Many overnight loads ran just over 23 hours, so some may be slightly short once heat-up is taken out. If the charts show that for lot 26-0118, we have no good rods for Tri-Delta, and you would have to choose by April 10 whether its 24 go to the front. **I assumed blanks are on hand** for the 12 extra pins and 7 extra shafts. The workbook has the line-by-line verdicts, the routing text, the oven test and the other assumptions.
