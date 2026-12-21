# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BR-2611\_glass\_memo.docx

[Open the file](output/BR-2611_glass_memo.docx) · Word document, 40 KB

**Memo**

**To:** Christine Harris, Materials Planning

**Copy:** Ravi Fields, Charles Lane, Roy Walsh

**From:** Glass Shop

**Date:** October 28, 2026

**Subject:** BR-2611 glass: what to buy, when it lands, who goes first (MFG-48213)

Eight of the nine live lines get their glass by the in-shop date if Wanda places all three orders by noon Friday, October 30. **Line 10, the Field Service traps, misses.** The rest of its glass lands January 15. The buy comes to **\$3,511.60**. Lines 1, 3, 9 and 10 depend on three glass changes that Ravi has to sign before those blanks are cut.

#### What I need

| **Who**   | **What**                                                                                                                                                         | **By**           |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| Christine | Place all three orders. Tidewater is the one that cannot slip: ordered after Monday, November 2, SO 118840 misses November 23.                                   | Fri Oct 30, noon |
| Ravi      | Sign the three glass changes on the "Glass changes" tab: quartz for the 6200 traps, type 214 for the 3100 wells, type 219 for the line 1 combustion tube bodies. | Fri Nov 6        |
| Ravi      | Keep firmware 4.2 off any 6200 that has a glass trap, and correct the release note. It says no hardware kit is needed.                                           | Before Dec 1     |
| Ravi      | Decide how the 3100 vents or purges the lamp space. The new lamp will bring back the ozone that rev B was written to stop.                                       | Before Dec 18    |
| Roy       | Hold your field units on 4.1 until the quartz traps arrive, and tell me if you want 24 glass traps made for the December visits.                                 | Fri Nov 6        |
| Christine | Have Kwame separate the two 8 mm glasses in bin A-02 and the two 22 x 25 quartzes in D-02. They look the same.                                                   | Before cutting   |
| Christine | Say whether to order quartz now for the SO 118907 traps on BR-2702. See the last section.                                                                        | Mon Nov 9        |

#### The three glass changes

**6200 traps (lines 9 and 10): quartz, not borosilicate.** Firmware 4.2 bakes the trap at 575 °C after every sample. The drawing limit is 450 °C, and this glass anneals at about 560 °C, so it would soften and sag. Everything shipped from December 1 gets 4.2, so that includes SO 118840. The lab validation used a metal trap and would not have shown it. If Ravi would rather not change the trap, we can make borosilicate ones from stock, but then SO 118840 has to ship on 4.1 and \$538 of the 4 x 6 quartz on the buy list is not needed.

**3100 wells (line 3): type 214 quartz, not 219.** Type 219 is the ozone-free grade. It blocks the 185 nm light that the LP-185V lamp is there to supply. With the persulfate gone, the instrument would recover about 30% of the carbon against a 95% spec. The lamp does fit the same well, but the glass has to change.

**Line 1 combustion tube bodies: type 219 for type 214.** The drawing says "214 or equal" and does not control light, and 219 takes the same heat. This lets us use the 219 in the rack here and save the 214 for the wells. Without it, line 1 or line 3 waits until January.

#### Where each line stands

| **Line** | **Assembly**                       | **Good** | **Start** | **Main glass**      | **In shop by** | **Glass lands** | **Makes it**         |
|----------|------------------------------------|----------|-----------|---------------------|----------------|-----------------|----------------------|
| 1        | GA-1140 combustion tube, SO 118840 | 24       | 29        | Quartz 219, 22 x 25 | Nov 23         | Nov 20          | Yes, once signed     |
| 2        | GA-1140 combustion tube, SO 118907 | 24       | 29        | Quartz 214, 22 x 25 | Jan 25         | Jan 15          | Yes                  |
| 3        | GA-2210 UV reactor                 | 36       | 43        | Quartz 214, 22 x 25 | Nov 23         | Nov 20          | Yes, once signed     |
| 4        | GA-2630 expansion bulb             | 45       | 57        | KG-33, 60 x 4.2     | Nov 23         | Nov 13          | Yes                  |
| 5        | GA-3305 electrode cell             | 30       | 33        | KG-33, 50 x 2.5     | Nov 23         | Nov 13          | Yes                  |
| 6        | GA-4100 coil condenser             | 120      | 137       | KG-33, 8 x 1.0      | Nov 23         | Nov 13          | Yes                  |
| 8        | GA-5502 weigh tube                 | 1,200    | 1,238     | N-51A, 8 x 1.0      | Nov 23         | In stock        | Yes, start now       |
| 9        | GA-6015 trap, SO 118840            | 48       | 54        | Quartz 214, 4 x 6   | Nov 23         | Nov 20          | Yes, once signed     |
| 10       | GA-6015 trap, Field Service        | 24       | 27        | Quartz 214, 4 x 6   | Nov 23         | Jan 15          | **No, 53 days late** |

Line 7 is cancelled and line 11 is bought complete, so neither takes glass. These are glass dates only. I have not checked bench hours.

#### Who gets the 4 x 6 quartz first

**Charles:** nothing needed from you. Lines 1 and 9 go first. They take all 16 lengths in stock and 7 of the 8 Tidewater has. There is no other 4 x 6 quartz before January 15, the order will not ship partial, and it costs \$1,500 a day after December 18. The trap history in quartz is thin, 63 good out of 70, so 54 starts should give about 48.6 good against 48 needed. There is no cushion if a few extra break.

**Roy:** your 24 cannot come off the front of the run. Each one given up would come straight out of Charles's 48. You get the first two blanks on November 20 and any good traps over 48. The other 25 blanks come January 15, so expect finished traps in late January. Until then your 6 old glass traps are fine on 4.1, and we can make 24 more from stock without waiting on anyone. They would be tagged "4.1 only". They must not go into a unit on 4.2.

#### What to buy

[TABLE]

The 8 mm is the surprise. Kwame's 166 lengths include 96 of N-51A, which will crack if it is sealed into a KG-33 condenser. Only 70 are usable and the coils take 274. The N-51A goes to the weigh tubes, where the drawing allows it.

#### What I assumed, and one thing coming

- Starts use the last four lots at each operation, leaving out the February lehr failure on GA-1140. Quartz traps use the GA-6020 quartz U, since GA-6015 has never been run in quartz.

- The drawings leave two choices to the shop. The expansion bulb is blown from 60 x 4.2, because the 60 x 3.2 we have plenty of would come out too thin. The electrode sleeves are 3320, the sealing glass that goes with tungsten.

- The quartz is cut to the exact count, with no spares, as GS-STD-07 says. Lengths per Allard case are worked from weight, so please have them confirm at least 12 of the 50 x 2.5 and 4 of the 60 x 4.2 per case.

- **BR-2702:** if the SO 118907 traps are 48 and also go to quartz, they need 18 lengths of 4 x 6. This buy leaves 7. Two more Corvane bundles (\$290) cover it, and they have to be ordered by November 9 to land by January 25. I have not put them on the list.

The workbook has the cut plan, the stock draw, the math and the rest of the assumptions.

## BR-2611\_glass\_requirement.xlsx

[Open the file](output/BR-2611_glass_requirement.xlsx) · Excel workbook, 59 KB

**Sheet: Summary**

| BR-2611 glass: answer by release line |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number here is pulled from the other tabs. Black = formula or text, blue = typed in from a source document. Lengths in mm, money in USD. |   |   |   |   |   |   |   |   |   |   |   |
| Line | Assembly | What | Good pcs | First starts | Glass, size and blanks | Glass in shop by | Last glass lands | Days to spare | Makes it? | Ship / need | What to know |
| 1 | GA-1140 | Tube, combustion, SO 118840 | 24 | 29 | 29 bodies, quartz 219, 22 x 25, 460 mm (pair 890), 15 lengths<br>27 tips, quartz 214, 4 x 6, 100 mm, 3 lengths<br>27 side arms, quartz 214, 4 x 6, 70 mm, 2 lengths | 2026-11-23 | 2026-11-20 | 3 | Yes | 2026-12-18 | First call on all quartz. Needs change 3 signed. Bodies and arms are in the rack now; 16 of the tips wait for Tidewater. |
| 2 | GA-1140 | Tube, combustion, SO 118907 | 24 | 29 | 29 bodies, quartz 214, 22 x 25, 460 mm (pair 890), 15 lengths<br>27 tips, quartz 214, 4 x 6, 100 mm, 3 lengths<br>27 side arms, quartz 214, 4 x 6, 70 mm, 2 lengths | 2027-01-25 | 2027-01-15 | 10 | Yes | 2027-02-26 | Corvane makes this one. All as drawn. |
| 3 | GA-2210 | Reactor, UV oxidation | 36 | 43 | 43 wells, quartz 214, 22 x 25, 310 mm (pair 590), 11 lengths<br>40 graded seals, 25 OD<br>40 jackets, KG-33, 50 x 2.5, 390 mm (pair 750), 14 lengths<br>80 arms, KG-33, 8 x 1.0, 70 mm, out of the coil drops | 2026-11-23 | 2026-11-20 | 3 | Yes | 2026-12-18 | Needs change 2 signed. Type 219 as drawn would stop the new lamp working. |
| 4 | GA-2630 | Bulb, expansion | 45 | 57 | 57 bulb blanks, KG-33, 60 x 4.2, 222 mm, 10 lengths<br>96 necks, KG-33, 12 x 1.5, 70 mm, 5 lengths | 2026-11-23 | 2026-11-13 | 10 | Yes | 2027-01-08 | 42 blanks can be cut now. |
| 5 | GA-3305 | Cell, electrode | 30 | 33 | 33 bodies, KG-33, 50 x 2.5, 185 mm (pair 340), 5 lengths<br>73 bead sleeves, 3320, 4.0 x 0.8, 30 mm, 3 lengths<br>66 arms, KG-33, 8 x 1.0, 80 mm, out of the coil drops | 2026-11-23 | 2026-11-13 | 10 | Yes | 2027-01-08 | 73 pins to bead, 80 kitted. |
| 6 | GA-4100 | Condenser, coil | 120 | 137 | 137 coils, KG-33, 8 x 1.0, 2645 mm, 274 lengths<br>127 jackets, KG-33, 50 x 2.5, 330 mm (pair 630), 32 lengths | 2026-11-23 | 2026-11-13 | 10 | Yes | 2026-12-23 | 274 lengths of 8 x 1.0 needed and 70 are Class A. The other 96 counted are Class B and would crack the seal. |
| 8 | GA-5502 | Tube, weigh | 1200 | 1238 | 1238 tubes, N-51A, 8 x 1.0, 85 mm (pair 160), 69 lengths | 2026-11-23 | In stock |   | Yes, now | 2026-12-23 | Can start now. |
| 9 | GA-6015 | Trap, focus, SO 118840 | 48 | 54 | 54 traps, quartz 214, 4 x 6, 389 mm, 18 lengths | 2026-11-23 | 2026-11-20 | 3 | Yes | 2026-12-18 | First call on all 4 x 6 quartz with line 1. Needs change 1 signed. 40 blanks in the rack now. |
| 10 | GA-6015 | Trap, focus, Field Service | 24 | 27 | 27 traps, quartz 214, 4 x 6, 389 mm, 9 lengths | 2026-11-23 | 2027-01-15 | -53 | NO | 2026-12-04 | Misses. 2 blanks on November 20, the other 25 on January 15. Needs change 1 signed. |
| 7 | GA-4150 | Condenser, straight |   |   | Nothing. Cancelled October 2. |   |   |   |   |   |   |
| 11 | GA-7010 | Scrubber, gas |   |   | Nothing. Bought complete. |   |   |   |   |   |   |
| Lengths are what each piece would take cut on its own. Sharing lengths between parts brings the total down to the table below. |   |   |   |   |   |   |   |   |   |   |   |
| Stock lengths by glass, after sharing |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Quartz 219, 22 x 25 |   |   | 13 full lengths: 13 from stock, 0 to buy. Plus 2 offcuts | Lines 1 |   |   |   |   |   |
|   |   | Quartz 214, 22 x 25 |   |   | 25 full lengths: 8 from stock, 17 to buy. Plus 3 offcuts | Lines 2, 3 |   |   |   |   |   |
|   |   | Quartz 214, 4 x 6 |   |   | 37 full lengths: 16 from stock, 21 to buy | Lines 1, 2, 9, 10 |   |   |   |   |   |
|   |   | KG-33, 8 x 1.0 |   |   | 274 full lengths: 70 from stock, 204 to buy | Lines 3, 5, 6 |   |   |   |   |   |
|   |   | N-51A, 8 x 1.0 |   |   | 69 full lengths: 69 from stock, 0 to buy | Lines 8 |   |   |   |   |   |
|   |   | KG-33, 50 x 2.5 |   |   | 43 full lengths: 20 from stock, 23 to buy | Lines 3, 5, 6 |   |   |   |   |   |
|   |   | KG-33, 60 x 4.2 |   |   | 10 full lengths: 7 from stock, 3 to buy | Lines 4 |   |   |   |   |   |
|   |   | KG-33, 12 x 1.5 |   |   | 5 full lengths: 5 from stock, 0 to buy | Lines 4 |   |   |   |   |   |
|   |   | Sealing glass 3320, 4.0 x 0.8 |   |   | 3 full lengths: 3 from stock, 0 to buy | Lines 5 |   |   |   |   |   |
| What we have to buy (detail on the Buy list tab) |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Tidewater |   |   | 2 quartz 22 x 25, 8 quartz 4 x 6, 6 graded seals | 1012 | 2026-11-20 |   |   |   |   |
|   |   | Corvane |   |   | 3 bundles quartz 22 x 25, 2 bundles quartz 4 x 6 | 980 | 2027-01-15 |   |   |   |   |
|   |   | Allard &amp; Pruitt |   |   | 2 cases 8 x 1.0, 2 cases 50 x 2.5, 1 case 60 x 4.2 | 1519.6 | 2026-11-13 |   |   |   |   |
|   |   | Total |   |   |   | 3511.6 |   |   |   |   |   |
| Who gets the 4 x 6 quartz first |   |   |   |   |   |   |   |   |   |   |   |
| 1.  Lines 1 and 9 together (SO 118840). 27 tips, 27 side arms, 54 traps. This takes all 16 lengths in stock and 7 of the 8 at Tidewater. |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Line 10 (Field Service). 2 blanks from the last Tidewater length, plus any line 9 traps left over after 48 good ones. The other 25 wait for Corvane on January 15. |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Line 2 (SO 118907). Corvane on January 15, ten days ahead of its date. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Requirement**

| Glass requirement by assembly |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per glass piece. Blank = finished length + what GS-STD-07 section 2 adds. Starts come from the Yield tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Assembly | Piece | Glass to use | Size | Finished length | Add | Blank, single | Blank, pair | Per assy | First used at op | Blanks (pieces) to start | Pieces per stock length | Stock lengths if cut alone \* | Why this glass, and how it is really cut |
| 1 | GA-1140 | Body | Fused quartz type 219, from stock (CHANGE 3) | 22 x 25 | 430 | 30 | 460 | 890 | 1 | 10 | 29 | 2 | 15 | Drawing says 214 or equal and does not control light. 219 takes the same heat. This leaves the 214 for the reactor wells. Cut as pairs from 13 lengths and 2 offcuts. |
| 1 | GA-1140 | Tip | Fused quartz type 214 | 4 x 6 | 90 | 10 | 100 |   | 1 | 20 | 27 | 12 | 3 | As drawn. Shares lengths with the traps. |
| 1 | GA-1140 | Side arm | Fused quartz type 214 | 4 x 6 | 60 | 10 | 70 |   | 1 | 20 | 27 | 17 | 2 | As drawn. Shares lengths with the tips. |
| 2 | GA-1140 | Body | Fused quartz type 214 | 22 x 25 | 430 | 30 | 460 | 890 | 1 | 10 | 29 | 2 | 15 | As drawn. Corvane, January. |
| 2 | GA-1140 | Tip | Fused quartz type 214 | 4 x 6 | 90 | 10 | 100 |   | 1 | 20 | 27 | 12 | 3 | As drawn. Corvane, January. |
| 2 | GA-1140 | Side arm | Fused quartz type 214 | 4 x 6 | 60 | 10 | 70 |   | 1 | 20 | 27 | 17 | 2 | As drawn. Corvane, January. |
| 3 | GA-2210 | Well | Fused quartz type 214 (CHANGE 2) | 22 x 25 | 280 | 30 | 310 | 590 | 1 | 10 | 43 | 4 | 11 | Drawing says 219. 219 stops the 185 nm light the new lamp is there to give. Cut from 8 lengths, 3 offcuts and 2 bought 1000s. |
| 3 | GA-2210 | Graded seal | Quartz to 3.3 borosilicate | 25 OD | 65 |   |   |   | 1 | 20 | 40 |   |   | Counted in pieces. 34 in stock, buy 6. |
| 3 | GA-2210 | Jacket | Borosilicate KG-33 (3.3, Class A) | 50 x 2.5 | 360 | 30 | 390 | 750 | 1 | 20 | 40 | 3 | 14 | As drawn. Shares lengths with lines 5 and 6. |
| 3 | GA-2210 | Arm | Borosilicate KG-33 (3.3, Class A) | 8 x 1.0 | 60 | 10 | 70 |   | 2 | 20 | 80 | 21 | 4 | As drawn. Comes out of the coil drops, so it takes no lengths of its own. |
| 4 | GA-2630 | Bulb | Borosilicate KG-33 (3.3, Class A) | 60 x 4.2 | 101.429 | 120 | 222 |   | 1 | 10 | 57 | 6 | 10 | Tube size is our choice. Average wall has to be 2.5 to hold 2.0 at the thinnest spot. 60 x 4.2 is the lightest tube that does it inside the gather limit. |
| 4 | GA-2630 | Neck | Borosilicate KG-33 (3.3, Class A) | 12 x 1.5 | 60 | 10 | 70 |   | 2 | 20 | 96 | 21 | 5 | As drawn. |
| 5 | GA-3305 | Body | Borosilicate KG-33 (3.3, Class A) | 50 x 2.5 | 155 | 30 | 185 | 340 | 1 | 20 | 33 | 8 | 5 | As drawn. Shares lengths with lines 3 and 6. |
| 5 | GA-3305 | Sleeve | Sealing glass 3320 | 4.0 x 0.8 | 20 | 10 | 30 |   | 2 | 10 | 73 | 32 | 3 | Shop to select. 3320 is the tungsten glass. 7052 is for Kovar and 0120 for Dumet. Neither matches a 2.0 tungsten pin in a 3.3 body. |
| 5 | GA-3305 | Arm | Borosilicate KG-33 (3.3, Class A) | 8 x 1.0 | 70 | 10 | 80 |   | 2 | 20 | 66 | 18 | 4 | As drawn. Comes out of the coil drops. |
| 6 | GA-4100 | Coil | Borosilicate KG-33 (3.3, Class A) | 8 x 1.0 | 2434.88 | 210 | 2645 |   | 1 | 10 | 137 | 0.5 | 274 | Class A only. The coil is sealed to a Class A jacket, so the 96 lengths of N-51A cannot be used. Two lengths per coil, one splice. |
| 6 | GA-4100 | Jacket | Borosilicate KG-33 (3.3, Class A) | 50 x 2.5 | 300 | 30 | 330 | 630 | 1 | 20 | 127 | 4 | 32 | As drawn. Shares lengths with lines 3 and 5. |
| 8 | GA-5502 | Weigh tube | Borosilicate N-51A (Class B) | 8 x 1.0 | 75 | 10 | 85 | 160 | 1 | 10 | 1238 | 18 | 69 | Drawing allows Class A or B and nothing is sealed to it. Uses the old packaging line glass and keeps the KG-33 for the coils. |
| 9 | GA-6015 | Trap | Fused quartz type 214 (CHANGE 1) | 4 x 6 | 358.54 | 30 | 389 |   | 1 | 10 | 54 | 3 | 18 | Drawing says borosilicate, 450 C maximum. Firmware 4.2 bakes the trap at 575 C. Glass would soften and sag. |
| 10 | GA-6015 | Trap | Fused quartz type 214 (CHANGE 1) | 4 x 6 | 358.54 | 30 | 389 |   | 1 | 10 | 27 | 3 | 9 | As line 9. These go into field units that will be on 4.2. |
| 7 | GA-4150 |   | Nothing. Line cancelled 2026-10-02. |   |   |   |   |   |   |   |   |   |   |   |
| 11 | GA-7010 |   | Nothing. Bought complete. |   |   |   |   |   |   |   |   |   |   |   |
| \* As if each piece had its own new lengths. The cut plan shares lengths between parts, and the table below gives the real totals. Coil: two lengths each, one splice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock lengths in the cut plan, by glass and size |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Glass | Stock no. | Size | Full lengths | Off-cuts | If cut alone | Lines |   |   |   |   |   |   |
|   |   | Quartz type 219 | 46-2226 | 22 x 25 | 13 | 2 | 15 | 1 |   |   |   |   |   |   |
|   |   | Quartz type 214 | 46-2225 | 22 x 25 | 25 | 3 | 26 | 2, 3. Two of the full lengths are 1000s, which is why the plan runs over the cut-alone figure. |   |   |   |   |   |   |
|   |   | Quartz type 214 | 46-0406 | 4 x 6 | 37 | 0 | 37 | 1, 2, 9, 10. Eight are 1000s. |   |   |   |   |   |   |
|   |   | Borosilicate KG-33 | 41-5001 | 50 x 2.5 | 43 | 0 | 51 | 3, 5, 6 |   |   |   |   |   |   |
|   |   | Borosilicate KG-33 | 41-0801 | 8 x 1.0 | 274 | 0 | 282 | 3, 5, 6 |   |   |   |   |   |   |
|   |   | Borosilicate N-51A | 41-0851 | 8 x 1.0 | 69 | 0 | 69 | 8 |   |   |   |   |   |   |
|   |   | Borosilicate KG-33 | 41-6003 | 60 x 4.2 | 10 | 0 | 10 | 4 |   |   |   |   |   |   |
|   |   | Borosilicate KG-33 | 41-1201 | 12 x 1.5 | 5 | 0 | 5 | 4 |   |   |   |   |   |   |
|   |   | Sealing glass 3320 | 44-0401 | 4.0 x 0.8 | 3 | 0 | 3 | 5 |   |   |   |   |   |   |

**Sheet: Cut plan**

| Cut plan for BR-2611 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Work down the list. Mark each blank with its code. Over 12 OD is sawn, 2 between blanks; 12 OD and under is scored and snapped. Cut 10 off both ends of new lengths; offcuts are already square. A code ending -2 is one blank that makes two parts; leave it whole for the lathe. ORANGE = do not cut … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cut | Take it from | Stock no. | Glass and size | New length | No. of lengths | Usable | Blank 1 | mm | Per length | Blank 2 | mm | Per length | Blank 3 | mm | Per length |
| QUARTZ 22 x 25. Type 214 and type 219 look the same. Keep them apart and mark every blank 214 or 219. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Stock, bin D-02 | 46-2226 | Quartz 219, 22 x 25 | 1220 | 13 | 1200 | L1-BODY-2 | 890 | 1 |   | 0 | 0 |   | 0 | 0 |
| 2 | Offcut 905, O-1 | 46-2226 | Quartz 219, 22 x 25 | 905 | 1 | 905 | L1-BODY-2 | 890 | 1 |   | 0 | 0 |   | 0 | 0 |
| 3 | Offcut 470, O-1 | 46-2226 | Quartz 219, 22 x 25 | 470 | 1 | 470 | L1-BODY-1 | 460 | 1 |   | 0 | 0 |   | 0 | 0 |
| 4 | Stock, bin D-02 | 46-2225 | Quartz 214, 22 x 25 | 1220 | 8 | 1200 | L3-WELL-2 | 590 | 2 |   | 0 | 0 |   | 0 | 0 |
| 5 | Offcut 640, O-1 | 46-2225 | Quartz 214, 22 x 25 | 640 | 1 | 640 | L3-WELL-2 | 590 | 1 |   | 0 | 0 |   | 0 | 0 |
| 6 | Offcut 600, O-1 | 46-2225 | Quartz 214, 22 x 25 | 600 | 1 | 600 | L3-WELL-2 | 590 | 1 |   | 0 | 0 |   | 0 | 0 |
| 7 | Offcut 320, O-1 | 46-2225 | Quartz 214, 22 x 25 | 320 | 1 | 320 | L3-WELL-1 | 310 | 1 |   | 0 | 0 |   | 0 | 0 |
| 8 | Tidewater, Nov 20 | 46-2225 | Quartz 214, 22 x 25 | 1000 | 2 | 980 | L3-WELL-2 | 590 | 1 | L3-WELL-1 | 310 | 1 |   | 0 | 0 |
| 9 | Corvane, Jan 15 | 46-2225 | Quartz 214, 22 x 25 | 1220 | 14 | 1200 | L2-BODY-2 | 890 | 1 |   | 0 | 0 |   | 0 | 0 |
| 10 | Corvane, Jan 15 | 46-2225 | Quartz 214, 22 x 25 | 1220 | 1 | 1200 | L2-BODY-1 | 460 | 1 |   | 0 | 0 |   | 0 | 0 |
| QUARTZ 4 x 6. Line 1 tips and arms and line 9 traps come first. Nothing for line 10 until those are cut. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Stock, bin D-01 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L1-ARM | 70 | 17 |   | 0 | 0 |   | 0 | 0 |
| 12 | Stock, bin D-01 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L1-TIP | 100 | 3 | L1-ARM | 70 | 10 |   | 0 | 0 |
| 13 | Stock, bin D-01 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 13 | 1200 | L9-TRAP | 389 | 3 |   | 0 | 0 |   | 0 | 0 |
| 14 | Stock, bin D-01 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L9-TRAP | 389 | 1 | L1-TIP | 100 | 8 |   | 0 | 0 |
| 15 | Tidewater, Nov 20 | 46-0406 | Quartz 214, 4 x 6 | 1000 | 7 | 980 | L9-TRAP | 389 | 2 | L1-TIP | 100 | 2 |   | 0 | 0 |
| 16 | Tidewater, Nov 20 | 46-0406 | Quartz 214, 4 x 6 | 1000 | 1 | 980 | L10-TRAP | 389 | 2 | L1-TIP | 100 | 2 |   | 0 | 0 |
| 17 | Corvane, Jan 15 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 8 | 1200 | L10-TRAP | 389 | 3 |   | 0 | 0 |   | 0 | 0 |
| 18 | Corvane, Jan 15 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L10-TRAP | 389 | 1 |   | 0 | 0 |   | 0 | 0 |
| 19 | Corvane, Jan 15 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 2 | 1200 | L2-TIP | 100 | 12 |   | 0 | 0 |   | 0 | 0 |
| 20 | Corvane, Jan 15 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L2-TIP | 100 | 3 | L2-ARM | 70 | 12 |   | 0 | 0 |
| 21 | Corvane, Jan 15 | 46-0406 | Quartz 214, 4 x 6 | 1220 | 1 | 1200 | L2-ARM | 70 | 15 |   | 0 | 0 |   | 0 | 0 |
| BOROSILICATE 50 x 2.5 KG-33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 | Stock, bin B-01 | 41-5001 | KG-33, 50 x 2.5 | 1500 | 15 | 1480 | L3-JKT-2 | 750 | 1 | L6-JKT-2 | 630 | 1 |   | 0 | 0 |
| 23 | Stock, bin B-01 | 41-5001 | KG-33, 50 x 2.5 | 1500 | 5 | 1480 | L3-JKT-2 | 750 | 1 | L5-BODY-2 | 340 | 1 | L6-JKT-1 | 330 | 1 |
| 24 | Allard, Nov 13 | 41-5001 | KG-33, 50 x 2.5 | 1500 | 23 | 1480 | L6-JKT-2 | 630 | 2 | L5-BODY-1 | 185 | 1 |   | 0 | 0 |
| BOROSILICATE 8 x 1.0 KG-33. Both pieces of a coil must come from the same lot: tie each A to a B as you cut. Bin A-02 also holds N-51A. Check the stock no. on every length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 | Stock, bin A-02 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 26 | 1480 | L6-COIL-A | 1465 | 1 |   | 0 | 0 |   | 0 | 0 |
| 26 | Stock, bin A-02 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 20 | 1480 | L6-COIL-B | 1180 | 1 | L3-ARM | 70 | 4 |   | 0 | 0 |
| 27 | Stock, bin A-02 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 6 | 1480 | L6-COIL-B | 1180 | 1 | L5-ARM | 80 | 3 |   | 0 | 0 |
| 28 | Stock, bin A-07 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 9 | 1480 | L6-COIL-A | 1465 | 1 |   | 0 | 0 |   | 0 | 0 |
| 29 | Stock, bin A-07 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 9 | 1480 | L6-COIL-B | 1180 | 1 | L5-ARM | 80 | 3 |   | 0 | 0 |
| 30 | Allard, Nov 13 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 102 | 1480 | L6-COIL-A | 1465 | 1 |   | 0 | 0 |   | 0 | 0 |
| 31 | Allard, Nov 13 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 7 | 1480 | L6-COIL-B | 1180 | 1 | L5-ARM | 80 | 3 |   | 0 | 0 |
| 32 | Allard, Nov 13 | 41-0801 | KG-33, 8 x 1.0 | 1500 | 95 | 1480 | L6-COIL-B | 1180 | 1 |   | 0 | 0 |   | 0 | 0 |
| BOROSILICATE 8 x 1.0 N-51A. Weigh tubes only. Never for coils or arms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 | Stock, bin A-02 | 41-0851 | N-51A, 8 x 1.0 | 1500 | 68 | 1480 | L8-TUBE-2 | 160 | 9 |   | 0 | 0 |   | 0 | 0 |
| 34 | Stock, bin A-02 | 41-0851 | N-51A, 8 x 1.0 | 1500 | 1 | 1480 | L8-TUBE-2 | 160 | 7 |   | 0 | 0 |   | 0 | 0 |
| BOROSILICATE 60 x 4.2 AND 12 x 1.5 KG-33, AND SEALING GLASS 3320 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 | Stock, bin B-02 | 41-6003 | KG-33, 60 x 4.2 | 1500 | 7 | 1480 | L4-BULB | 222 | 6 |   | 0 | 0 |   | 0 | 0 |
| 36 | Allard, Nov 13 | 41-6003 | KG-33, 60 x 4.2 | 1500 | 2 | 1480 | L4-BULB | 222 | 6 |   | 0 | 0 |   | 0 | 0 |
| 37 | Allard, Nov 13 | 41-6003 | KG-33, 60 x 4.2 | 1500 | 1 | 1480 | L4-BULB | 222 | 3 |   | 0 | 0 |   | 0 | 0 |
| 38 | Stock, bin A-04 | 41-1201 | KG-33, 12 x 1.5 | 1500 | 4 | 1480 | L4-NECK | 70 | 21 |   | 0 | 0 |   | 0 | 0 |
| 39 | Stock, bin A-04 | 41-1201 | KG-33, 12 x 1.5 | 1500 | 1 | 1480 | L4-NECK | 70 | 12 |   | 0 | 0 |   | 0 | 0 |
| 40 | Stock, bin C-01 | 44-0401 | 3320, 4.0 x 0.8 | 1000 | 2 | 980 | L5-SLEEVE | 30 | 32 |   | 0 | 0 |   | 0 | 0 |
| 41 | Stock, bin C-01 | 44-0401 | 3320, 4.0 x 0.8 | 1000 | 1 | 980 | L5-SLEEVE | 30 | 9 |   | 0 | 0 |   | 0 | 0 |
| NOT RELEASED. Cut only if Roy Walsh asks for borosilicate traps for field units staying on firmware 4.1 (see memo). Drawing GA-6015 rev E as it stands. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A | Stock, bin A-01 | 41-0601 | KG-33, 6 x 1.0 | 1500 | 8 | 1480 | 6015 boro | 389 | 3 |   | 0 | 0 |   | 0 | 0 |
| B | Stock, bin A-01 | 41-0601 | KG-33, 6 x 1.0 | 1500 | 1 | 1480 | 6015 boro | 389 | 1 |   | 0 | 0 |   | 0 | 0 |

… (more columns in the original file)

**Sheet: Blank tally**

| Blanks cut against blanks needed |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Adds up the Cut plan by blank code and checks it against the Requirement tab. |   |   |   |   |   |   |   |   |   |   |
| Blank code | Line | Assembly | What it is | Blank, mm | Pieces in it | Blanks cut | Pieces cut | Pieces for this part | Pieces needed | Check |
| L1-BODY-2 | 1 | GA-1140 | Two GA-1140 bodies, drawn ends facing | 890 | 2 | 14 | 28 | 29 | 29 | OK |
| L1-BODY-1 | 1 | GA-1140 | One GA-1140 body | 460 | 1 | 1 | 1 |   |   |   |
| L1-TIP | 1 | GA-1140 | GA-1140 tip | 100 | 1 | 27 | 27 | 27 | 27 | OK |
| L1-ARM | 1 | GA-1140 | GA-1140 side arm | 70 | 1 | 27 | 27 | 27 | 27 | OK |
| L2-BODY-2 | 2 | GA-1140 | Two GA-1140 bodies, drawn ends facing | 890 | 2 | 14 | 28 | 29 | 29 | OK |
| L2-BODY-1 | 2 | GA-1140 | One GA-1140 body | 460 | 1 | 1 | 1 |   |   |   |
| L2-TIP | 2 | GA-1140 | GA-1140 tip | 100 | 1 | 27 | 27 | 27 | 27 | OK |
| L2-ARM | 2 | GA-1140 | GA-1140 side arm | 70 | 1 | 27 | 27 | 27 | 27 | OK |
| L3-WELL-2 | 3 | GA-2210 | Two GA-2210 wells, closed ends facing | 590 | 2 | 20 | 40 | 43 | 43 | OK |
| L3-WELL-1 | 3 | GA-2210 | One GA-2210 well | 310 | 1 | 3 | 3 |   |   |   |
| L3-JKT-2 | 3 | GA-2210 | Two GA-2210 jackets, domes facing | 750 | 2 | 20 | 40 | 40 | 40 | OK |
| L3-ARM | 3 | GA-2210 | GA-2210 arm | 70 | 1 | 80 | 80 | 80 | 80 | OK |
| L4-BULB | 4 | GA-2630 | GA-2630 bulb blank | 222 | 1 | 57 | 57 | 57 | 57 | OK |
| L4-NECK | 4 | GA-2630 | GA-2630 neck | 70 | 1 | 96 | 96 | 96 | 96 | OK |
| L5-BODY-2 | 5 | GA-3305 | Two GA-3305 bodies, domes facing | 340 | 2 | 5 | 10 | 33 | 33 | OK |
| L5-BODY-1 | 5 | GA-3305 | One GA-3305 body | 185 | 1 | 23 | 23 |   |   |   |
| L5-ARM | 5 | GA-3305 | GA-3305 arm | 80 | 1 | 66 | 66 | 66 | 66 | OK |
| L5-SLEEVE | 5 | GA-3305 | GA-3305 bead sleeve | 30 | 1 | 73 | 73 | 73 | 73 | OK |
| L6-COIL-A | 6 | GA-4100 | GA-4100 coil, long piece | 1465 | 1 | 137 | 137 | 137 | 137 | OK |
| L6-COIL-B | 6 | GA-4100 | GA-4100 coil, short piece | 1180 | 1 | 137 | 137 | 137 | 137 | OK |
| L6-JKT-2 | 6 | GA-4100 | Two GA-4100 jackets, domes facing | 630 | 2 | 61 | 122 | 127 | 127 | OK |
| L6-JKT-1 | 6 | GA-4100 | One GA-4100 jacket | 330 | 1 | 5 | 5 |   |   |   |
| L8-TUBE-2 | 8 | GA-5502 | Two GA-5502 weigh tubes, closed ends facing | 160 | 2 | 619 | 1238 | 1238 | 1238 | OK |
| L9-TRAP | 9 | GA-6015 | GA-6015 trap, SO 118840 | 389 | 1 | 54 | 54 | 54 | 54 | OK |
| L10-TRAP | 10 | GA-6015 | GA-6015 trap, Field Service | 389 | 1 | 27 | 27 | 27 | 27 | OK |

**Sheet: Stock**

| What comes out of stock |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted 2026-10-16 by K. Ramirez. Reserved glass is not used. "Drawn" adds up the Cut plan. |   |   |   |   |   |   |   |   |   |
| Bin | Stock no. | Description | Length | Counted | Reserved | Free | Drawn for BR-2611 | Left | Remark |
| Full lengths used |   |   |   |   |   |   |   |   |   |
| D-02 | 46-2226 | Quartz 22 x 25 type 219 ozone free | 1220 | 13 | 0 | 13 | 13 | 0 | All of it. Goes to line 1, not to the reactor it was bought for. |
| D-02 | 46-2225 | Quartz 22 x 25 type 214 | 1220 | 8 | 0 | 8 | 8 | 0 | All of it, to the reactor wells. The count email adds both types together as 21 lengths. |
| D-01 | 46-0406 | Quartz 4 x 6 type 214 | 1220 | 16 | 0 | 16 | 16 | 0 | All of it. |
| A-02 | 41-0801 | Boro 8.0 x 1.0 KG-33 | 1500 | 52 | 0 | 52 | 52 | 0 | All of it. |
| A-07 | 41-0801 | Boro 8.0 x 1.0 KG-33, opened case | 1500 | 18 | 0 | 18 | 18 | 0 | All of it. With A-02 that is 70 lengths good for coils, not 166. |
| A-02 | 41-0851 | Boro 8.0 x 1.0 N-51A | 1500 | 96 | 0 | 96 | 69 | 27 | Weigh tubes only. Sharing a bin with KG-33: needs moving or tagging before anyone cuts coils. |
| B-01 | 41-5001 | Boro 50.0 x 2.5 KG-33 | 1500 | 20 | 0 | 20 | 20 | 0 | All of it. |
| B-02 | 41-6003 | Boro 60.0 x 4.2 KG-33 | 1500 | 9 | 2 | 7 | 7 | 0 | All of the free ones. 2 stay for WO 5588. |
| A-04 | 41-1201 | Boro 12.0 x 1.5 KG-33 | 1500 | 9 | 0 | 9 | 5 | 4 |   |
| C-01 | 44-0401 | Sealing glass 3320 4.0 x 0.8 | 1000 | 6 | 0 | 6 | 3 | 3 |   |
| Offcuts used (full length, ends already square) |   |   |   |   |   |   |   |   |   |
| O-1 | 46-2226 | Quartz 22 x 25 type 219 | 905 | 1 | 0 | 1 | 1 | 0 |   |
| O-1 | 46-2226 | Quartz 22 x 25 type 219 | 470 | 1 | 0 | 1 | 1 | 0 |   |
| O-1 | 46-2225 | Quartz 22 x 25 type 214 | 640 | 1 | 0 | 1 | 1 | 0 |   |
| O-1 | 46-2225 | Quartz 22 x 25 type 214 | 600 | 1 | 0 | 1 | 1 | 0 |   |
| O-1 | 46-2225 | Quartz 22 x 25 type 214 | 320 | 1 | 0 | 1 | 1 | 0 |   |
| Graded seals used (pieces) |   |   |   |   |   |   |   |   |   |
| C-06 | 47-2501 | Graded seal, quartz to 7740, 25 OD |   | 34 | 0 | 34 | 34 | 0 | All of it. Op 20 starts 40 reactors, so 6 more are bought. |
| In the rack but not to be used here |   |   |   |   |   |   |   |   |   |
|   | 41-6002 | Boro 60.0 x 3.2 KG-33, 22 lengths |   |   |   |   |   |   | Gather for the bulb would be 131, over the 120 limit. Comes out thin. |
|   | 41-5002 | Boro 50.0 x 5.0 KG-33, 12 lengths |   |   |   |   |   |   | Gather 106, over the 100 limit. |
|   | 41-1051 | Boro 10.0 x 1.0 N-51A, 44 lengths |   |   |   |   |   |   | Not called for, and not to be sealed to KG-33. |
|   | 44-0402 / 44-0403 | Sealing glass 7052 and 0120, 4.0 x 0.8 |   |   |   |   |   |   | Kovar and Dumet glasses. Neither matches a tungsten pin in a 3.3 body. |
|   | 47-2502 | Graded seal 7052 to 7740, 25 OD, 12 pieces |   |   |   |   |   |   | Looks like the right seal and is not. No quartz end. |
|   | 41-0602 | Boro 6.0 x 1.0, discolored ends, 7 lengths |   |   |   |   |   |   | Marked for repair use. |
|   | 46-2226 | 308 drops of type 219 from line 1, 13 pieces |   |   |   |   |   |   | Two short of a 310 well and the wrong type for it. Rack as 46-2226. |

**Sheet: Buy list**

| Buy list for Friday, October 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orders in by noon count from that day. All prices include freight to Burlington. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order date |   | 2026-10-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Supplier | Quote | Their item no. | Description | For lines | Short | Sold in | Pieces per pack | ORDER (packs) | Pieces we get | Priced units per pack | USD per unit | COST, USD | Order by noon | Lead |
| 1 | Tidewater | 88204 | TQ-2225-C | Quartz tube 214, 22 x 25, 1000 long | 3 | 2 | Each | 1 | 2 | 2 | 1 | 118 | 236 | 2026-10-30 | 3 weeks |
| 2 | Tidewater | 88204 | TQ-0406-C | Quartz tube 214, 4 x 6, 1000 long | 1, 9, 10 | 8 | Each | 1 | 8 | 8 | 1 | 31 | 248 | 2026-10-30 | 3 weeks |
| 3 | Tidewater | 88204 | TG-Q33-25 | Graded seal, quartz to 3.3 boro, 25 OD | 3 | 6 | Each | 1 | 6 | 6 | 1 | 88 | 528 | 2026-10-30 | 3 weeks |
| 4 | Corvane | Q26-3317 | Item 1 | Quartz tube 214, 22 x 25, 1220 long | 2 | 15 | Bundle of 5 | 5 | 3 | 15 | 5 | 46 | 690 | 2026-10-30 | 11 weeks |
| 5 | Corvane | Q26-3317 | Item 3 | Quartz tube 214, 4 x 6, 1220 long | 2, 10 | 13 | Bundle of 10 | 10 | 2 | 20 | 10 | 14.5 | 290 | 2026-10-30 | 11 weeks |
| 6 | Allard &amp; Pruitt | Q4 sheet, acct 20417 | AP33-08010 | KG-33 tube, 8 x 1.0, 1500 long | 3, 5, 6 | 204 | Case, 10 kg | 135 | 2 | 270 | 10 | 21.4 | 428 | 2026-10-30 | 10 work days |
| 7 | Allard &amp; Pruitt | Q4 sheet, acct 20417 | AP33-50025 | KG-33 tube, 50 x 2.5, 1500 long | 5, 6 | 23 | Case, 16 kg | 12 | 2 | 24 | 16 | 23.8 | 761.6 | 2026-10-30 | 10 work days |
| 8 | Allard &amp; Pruitt | Q4 sheet, acct 20417 | AP33-60042 | KG-33 tube, 60 x 4.2, 1500 long | 4 | 3 | Case, 12 kg | 4 | 1 | 4 | 12 | 27.5 | 330 | 2026-10-30 | 10 work days |
|   | Total |   |   |   |   |   |   |   |   |   |   |   | 3511.6 |   |   |
|   | Tidewater order |   |   |   |   |   |   |   |   |   |   |   | 1012 |   |   |
|   | Corvane order |   |   |   |   |   |   |   |   |   |   |   | 980 |   |   |
|   | Allard &amp; Pruitt order |   |   |   |   |   |   |   |   |   |   |   | 1519.6 |   |   |
| 1.  Item 5 is needed by January 25 for line 2. Line 10 uses the same tube and is already late whatever we do (needed November 23). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.  Item 2 is every 4 x 6 length Tidewater has. Seven cover lines 1 and 9 with nothing to spare. The eighth is the first two blanks of line 10, which is short anyway. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.  Tidewater lands November 20, the last working day before November 23. An order placed Monday, November 2 lands on November 23. After that, SO 118840 misses. Their next quartz tube is due February 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.  Allard sells by the case, by weight. Pieces per case are worked out from the glass weight, so ask them to confirm at least 12 lengths of 50 x 2.5 and 4 lengths of 60 x 4.2 per case when they acknowledge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.  Ask Tidewater and Corvane for type 214 in writing on the packing slip. Type 219 looks the same. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6.  Do not order: type 219 quartz (Corvane item 2, Tidewater TQ-2225-OF), N-51A 8 x 1.0, graded seal TG-K33-25. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7.  Left over: the spare 4 x 6 quartz (7 lengths) is a result of the bundle of 10. It will go toward the BR-2702 traps if those turn to quartz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Blank math**

| How each blank length was worked out |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| GS-STD-07 sections 1 to 3 applied to the drawing dimensions. |   |   |   |   |   |   |   |   |
| Allowances (GS-STD-07) |   |   |   |   |   |   |   |   |
|   | Rough end, each end of a new length | 10 |   |   |   |   |   |   |
|   | Saw cut between blanks, over 12 OD | 2 |   |   |   |   |   |   |
|   | Pull-off, closed or drawn end, over 12 OD | 30 |   |   |   |   |   |   |
|   | Closed end, 12 OD and under | 10 |   |   |   |   |   |   |
|   | Arm, tip, neck or sleeve, each piece | 10 |   |   |   |   |   |   |
|   | U-bend, each end | 15 |   |   |   |   |   |   |
|   | Coil tail, each end | 100 |   |   |   |   |   |   |
|   | Butt splice, in all | 10 |   |   |   |   |   |   |
|   | Bulb, each side for chucks | 60 |   |   |   |   |   |   |
|   | Thinnest spot as share of average wall | 0.8 |   |   |   |   |   |   |
|   | Borosilicate density, g/cm3 (handbook, not on the price sheet) | 2.23 |   |   |   |   |   |   |
| Straight pieces |   |   |   |   |   |   |   |   |
| Assembly | Piece | Drawing length | Less | Finished length | Add | Single blank | Pair from one blank | Basis |
| GA-1140 | Body, 22 x 25, drawn down | 520 | 90 | 430 | 30 | 460 | 890 | 520 overall less the 90 tip. Item 1 includes the taper (note 2). Pair must be 1000 or under. |
| GA-1140 | Tip, 4 x 6 | 90 | 0 | 90 | 10 | 100 |   |   |
| GA-1140 | Side arm, 4 x 6 | 60 | 0 | 60 | 10 | 70 |   |   |
| GA-2210 | Well, 22 x 25, closed | 345 | 65 | 280 | 30 | 310 | 590 | 345 is well plus graded seal (note 2). Seal is 65 as fitted. |
| GA-2210 | Jacket, 50 x 2.5, domed | 360 | 0 | 360 | 30 | 390 | 750 |   |
| GA-2210 | Arm, 8 x 1.0, two | 60 | 0 | 60 | 10 | 70 |   |   |
| GA-2630 | Neck, 12 x 1.5, two | 60 | 0 | 60 | 10 | 70 |   |   |
| GA-3305 | Body, 50 x 2.5, domed | 155 | 0 | 155 | 30 | 185 | 340 |   |
| GA-3305 | Arm, 8 x 1.0, two | 70 | 0 | 70 | 10 | 80 |   |   |
| GA-3305 | Bead sleeve, 4.0 x 0.8, two | 20 | 0 | 20 | 10 | 30 |   | 4.0 x 0.8 has the 2.4 bore on the drawing. |
| GA-4100 | Jacket, 50 x 2.5, domed | 300 | 0 | 300 | 30 | 330 | 630 |   |
| GA-5502 | Weigh tube, 8 x 1.0, closed | 75 | 0 | 75 | 10 | 85 | 160 |   |
| U-bend, GA-6015 |   |   |   |   |   |   |   |   |
|   | Overall height | 168 |   |   |   |   |   |   |
|   | Legs, center to center | 50 |   |   |   |   |   |   |
|   | Tube OD | 6 |   |   |   |   |   |   |
|   | Straight leg = overall - half of 50 - half of OD | 140 |   |   |   |   |   |   |
|   | Developed = 2 legs + half circle at 25 radius | 358.54 |   |   |   |   |   |   |
|   | Blank, rounded up | 389 |   |   |   |   |   |   |
| Coil, GA-4100 |   |   |   |   |   |   |   |   |
|   | Coil outside diameter | 40 |   |   |   |   |   | Drawn across the outside of the tube. 40 + 8 would not go in the 45 bore jacket, so 40 cannot be the center line. |
|   | Tube OD | 8 |   |   |   |   |   |   |
|   | Turns | 22 |   |   |   |   |   |   |
|   | Pitch | 11 |   |   |   |   |   |   |
|   | Straight legs, 90 + 120 | 210 |   |   |   |   |   |   |
|   | Mean diameter | 32 |   |   |   |   |   |   |
|   | Length of one turn | 101.131 |   |   |   |   |   |   |
|   | Glass for one coil, with tails and one splice | 2645 |   |   |   |   |   |   |
|   | Long piece | 1465 |   |   |   |   |   | Any split works if both pieces fit 1480. This one leaves slack on both lengths and a drop big enough for arms. |
|   | Short piece | 1180 |   |   |   |   |   | One splice at most, so two lengths of tube per coil. Two short pieces do not fit one length. |
| Bulb, GA-2630: which tube will do |   |   |   |   |   |   |   |   |
|   | Sphere outside diameter | 100 |   |   |   |   |   |   |
|   | Wall needed at the thinnest spot | 2 |   |   |   |   |   |   |
|   | Average wall to plan on | 2.5 |   |   |   |   |   |   |
|   | Glass in the bulb, mm3 | 74678.3 |   |   |   |   |   |   |
| Tube | In stock, not reserved | OD | Wall | Glass area mm2 | Gather | Longest allowed (2 x OD) | Will it do? | Result |
| 50 x 2.5 | 20 | 50 | 2.5 | 373.064 | 200.175 | 100 | No | Same trouble as lot L3117: long gather, thin at the equator. |
| 50 x 5.0 | 12 | 50 | 5 | 706.858 | 105.648 | 100 | No | Just over the limit. |
| 60 x 2.2 | 4 | 60 | 2.2 | 399.485 | 186.936 | 120 | No |   |
| 60 x 3.2 | 22 | 60 | 3.2 | 571.016 | 130.781 | 120 | No | Plenty on the rack, but the gather is too long. |
| 60 x 4.2 | 7 | 60 | 4.2 | 736.264 | 101.429 | 120 | Yes | USE THIS. 7 free in stock, buy the rest. |
| 60 x 5.0 | 0 | 60 | 5 | 863.938 | 86.4394 | 120 | Yes | Would do, but none in stock and a dearer case. |
|   | Bulb blank from 60 x 4.2, rounded up | 222 |   |   |   |   |   |   |

**Sheet: Yield**

| How many to start |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GS-STD-07 section 4: last four lots closed at each operation, good over started, worked back from the last operation and rounded up each time. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Assembly | Good pcs | History used | Op 20 started | Op 20 good | Op 20 rate | Op 10 started | Op 10 good | Op 10 rate | Start at op 20 | Start at op 10 | Note |
| 1 | GA-1140 | 24 | GA-1140 | 113 | 103 | 0.9115 | 120 | 114 | 0.95 | 27 | 29 | L3377 op 20 left out (Lehr 2 controller failure), L3188 brought in. Op 10 of L3377 was good work and is kept. |
| 2 | GA-1140 | 24 | GA-1140 | 113 | 103 | 0.9115 | 120 | 114 | 0.95 | 27 | 29 | Same rates as line 1. Worked separately. |
| 3 | GA-2210 | 36 | GA-2210 | 88 | 80 | 0.9091 | 93 | 88 | 0.9462 | 40 | 43 | Well history is in type 219. Type 214 is cut and closed the same way, so it is used. The GA-1140 body rate (type 214) gives 43 too. |
| 4 | GA-2630 | 45 | GA-2630 | 80 | 76 | 0.95 | 94 | 80 | 0.8511 | 48 | 57 | L3117 (50 x 2.5, long gather) is the fifth lot back and drops out. |
| 5 | GA-3305 | 30 | GA-3305 | 50 | 46 | 0.92 | 110 | 100 | 0.9091 | 33 | 73 | Op 10 counts pins, 2 per cell. L3176 (old 1.0 pin) is the fifth lot back and drops out. |
| 6 | GA-4100 | 120 | GA-4100 | 240 | 228 | 0.95 | 258 | 240 | 0.9302 | 127 | 137 | GA-4150 is a different part and is not used. |
| 8 | GA-5502 | 1200 | GA-5502 |   |   |   | 4330 | 4200 | 0.97 |   | 1238 | One operation. |
| 9 | GA-6015 | 48 | GA-6020 |   |   |   | 70 | 63 | 0.9 |   | 54 | GA-6015 has only been made in borosilicate. Nearest part in quartz is GA-6020, the 4 x 6 quartz U. Two lots are all there is. |
| 10 | GA-6015 | 24 | GA-6020 |   |   |   | 70 | 63 | 0.9 |   | 27 | As line 9. |
| 10 alt | GA-6015 | 24 | GA-6015 |   |   |   | 302 | 293 | 0.9702 |   | 25 | Only if Roy wants borosilicate traps for units left on 4.1. Uses GA-6015's own history. |
| Line 5 op 10 is in pins. Kitted pins on hand: 80. Pins to bead: see L9. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run log (glass\_shop\_run\_log.csv, all lots). 1 in column I = counted above. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Closed | Assembly | Op | Operation | Started | Good | Lost | Counted | Shop note |   |   | Why left out |
| L3117 | 2024-07-19 | GA-2630 | 10 | Blow bulb and gauge | 24 | 17 | 7 | 0 | 50 x 2.5 tube, long gather, thin at equator |   |   |   |
| L3117 | 2024-07-19 | GA-2630 | 20 | Necks, anneal, proof | 17 | 15 | 2 | 0 |   |   |   |   |
| L3129 | 2024-08-30 | GA-2210 | 10 | Well, cut and close | 22 | 18 | 4 | 0 | thin bottoms |   |   |   |
| L3129 | 2024-08-30 | GA-2210 | 20 | Seal well, jacket and arms, anneal | 18 | 15 | 3 | 0 | crack at graded seal 2 |   |   |   |
| L3150 | 2024-10-25 | GA-1140 | 20 | Seal tip and arm, anneal | 26 | 22 | 4 | 0 |   |   |   |   |
| L3160 | 2024-11-15 | GA-4100 | 10 | Splice and wind coil | 60 | 52 | 8 | 0 | old mandrel |   |   |   |
| L3160 | 2024-11-15 | GA-4100 | 20 | Seal coil in jacket, anneal | 52 | 47 | 5 | 0 |   |   |   |   |
| L3176 | 2024-12-13 | GA-3305 | 10 | Bead pins (count is pins) | 24 | 20 | 4 | 0 | 1.0 pins |   |   |   |
| L3176 | 2024-12-13 | GA-3305 | 20 | Dome body, seal pins and arms, anneal | 10 | 9 | 1 | 0 |   |   |   |   |
| L3181 | 2025-01-24 | GA-6015 | 10 | Cut, polish, bend, anneal | 80 | 76 | 4 | 0 |   |   |   |   |
| L3188 | 2025-02-14 | GA-1140 | 10 | Body, cut and draw down | 30 | 28 | 2 | 0 | pull-off cracked 2 |   |   |   |
| L3188 | 2025-02-14 | GA-1140 | 20 | Seal tip and arm, anneal | 26 | 24 | 2 | 1 | arm off angle |   |   |   |
| L3195 | 2025-03-07 | GA-5502 | 10 | Cut, polish, close | 1000 | 958 | 42 | 0 |   |   |   |   |
| L3201 | 2025-03-21 | GA-2210 | 10 | Well, cut and close | 26 | 24 | 2 | 1 |   |   |   |   |
| L3201 | 2025-03-21 | GA-2210 | 20 | Seal well, jacket and arms, anneal | 24 | 22 | 2 | 1 | crack at ring seal |   |   |   |
| L3210 | 2025-04-11 | GA-4150 | 10 | Seal straight tube in jacket, anneal | 30 | 29 | 1 | 0 |   |   |   | Part not made on this release |
| L3214 | 2025-04-25 | GA-2630 | 10 | Blow bulb and gauge | 24 | 20 | 4 | 1 | under 2.0 at 3 |   |   |   |
| L3214 | 2025-04-25 | GA-2630 | 20 | Necks, anneal, proof | 20 | 19 | 1 | 1 |   |   |   |   |
| L3222 | 2025-05-09 | GA-4100 | 10 | Splice and wind coil | 71 | 66 | 5 | 1 | flat on tube 4 |   |   |   |
| L3222 | 2025-05-09 | GA-4100 | 20 | Seal coil in jacket, anneal | 66 | 63 | 3 | 1 |   |   |   |   |
| L3228 | 2025-05-16 | GA-2805 | 10 | Frit seal and anneal | 45 | 41 | 4 | 0 | frit cracked 3 |   |   | Part not made on this release |
| L3233 | 2025-05-30 | GA-3305 | 10 | Bead pins (count is pins) | 27 | 24 | 3 | 1 | bubbles on pin |   |   |   |
| L3233 | 2025-05-30 | GA-3305 | 20 | Dome body, seal pins and arms, anneal | 12 | 11 | 1 | 1 |   |   |   |   |
| L3241 | 2025-06-20 | GA-1140 | 10 | Body, cut and draw down | 30 | 28 | 2 | 1 | airline 2 |   |   |   |
| L3241 | 2025-06-20 | GA-1140 | 20 | Seal tip and arm, anneal | 28 | 26 | 2 | 1 |   |   |   |   |
| L3255 | 2025-07-11 | GA-6015 | 10 | Cut, polish, bend, anneal | 76 | 74 | 2 | 1 |   |   |   |   |
| L3260 | 2025-07-18 | GA-5502 | 10 | Cut, polish, close | 1030 | 1000 | 30 | 1 |   |   |   |   |
| L3266 | 2025-08-01 | GA-2210 | 10 | Well, cut and close | 21 | 20 | 1 | 1 |   |   |   |   |
| L3266 | 2025-08-01 | GA-2210 | 20 | Seal well, jacket and arms, anneal | 20 | 18 | 2 | 1 | ring seal 2 |   |   |   |
| L3280 | 2025-08-29 | GA-2630 | 10 | Blow bulb and gauge | 25 | 21 | 4 | 1 | under 2.0 at 4 |   |   |   |
| L3280 | 2025-08-29 | GA-2630 | 20 | Necks, anneal, proof | 21 | 20 | 1 | 1 |   |   |   |   |
| L3291 | 2025-09-19 | GA-4100 | 10 | Splice and wind coil | 64 | 60 | 4 | 1 |   |   |   |   |
| L3291 | 2025-09-19 | GA-4100 | 20 | Seal coil in jacket, anneal | 60 | 57 | 3 | 1 | ring seal 2 |   |   |   |
| L3297 | 2025-10-03 | GA-3305 | 10 | Bead pins (count is pins) | 26 | 24 | 2 | 1 |   |   |   |   |
| L3297 | 2025-10-03 | GA-3305 | 20 | Dome body, seal pins and arms, anneal | 12 | 11 | 1 | 1 | strain at pin |   |   |   |
| L3302 | 2025-10-10 | GA-1140 | 10 | Body, cut and draw down | 32 | 31 | 1 | 1 | cord |   |   |   |
| L3302 | 2025-10-10 | GA-1140 | 20 | Seal tip and arm, anneal | 31 | 28 | 3 | 1 | leak at arm 3 |   |   |   |
| L3310 | 2025-10-24 | GA-6015 | 10 | Cut, polish, bend, anneal | 74 | 72 | 2 | 1 |   |   |   |   |
| L3318 | 2025-11-07 | GA-5502 | 10 | Cut, polish, close | 1030 | 998 | 32 | 1 |   |   |   |   |
| L3326 | 2025-11-21 | GA-2805 | 10 | Frit seal and anneal | 48 | 44 | 4 | 0 |   |   |   | Part not made on this release |
| L3339 | 2025-12-12 | GA-6020 | 10 | Cut, polish, bend, anneal | 40 | 36 | 4 | 1 | Quartz U, 4 x 6, special for WO 5521. Flat at bend 3 |   |   |   |
| L3344 | 2026-01-09 | GA-4150 | 10 | Seal straight tube in jacket, anneal | 22 | 21 | 1 | 0 |   |   |   | Part not made on this release |
| L3349 | 2026-01-16 | GA-2210 | 10 | Well, cut and close | 25 | 24 | 1 | 1 | bottom off round |   |   |   |
| L3349 | 2026-01-16 | GA-2210 | 20 | Seal well, jacket and arms, anneal | 24 | 22 | 2 | 1 | graded seal 1, leak 1 |   |   |   |

… (24 more rows in the original file)

**Sheet: Glass changes**

| Glass changes for engineering signature |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| GS-STD-07 section 5: nothing below may be cut until signed. The glass may be bought first. |   |   |   |   |   |   |
| Change | Drawing | Drawing calls for | Use instead | Why | If it is refused | Engineering signature and date |
| 1 | GA-6015 rev E<br>Lines 9, 10 | Borosilicate E438 Type I Class A, 6 x 1.0. Service -10 to 450 C. | Fused quartz type 214, 4 x 6. Same OD and bore, same bend. Graphite ferrules and packing unchanged. | RN-6200-4.2 sets the trap bake at 575 C for 4 minutes after every sample and moves the overtemperature trip to 620 C. The drawing limit is 450 C. 3.3 borosilicate anneals at about 560 C, so the trap would soften and sag, and it would be doing it every eight-minute cycle. The 310-sample validation … | Borosilicate traps to rev E can be cut from stock (40 lengths of 6 x 1.0). Then SO 118840 and the field units must stay on firmware 4.1. |   |
| 2 | GA-2210 rev C<br>Line 3 | Well in fused quartz type 219, 22 x 25. Lamp LP-254. | Well in fused quartz type 214, 22 x 25. Same size. Lamp reference LP-185V. | Type 219 is doped to stop light below roughly 220 to 240 nm. The LP-185V is there to put 185 nm into the water. Behind a 219 well it works like the old lamp, and by the September 29 email that is about 30% recovery against a 95% spec with the persulfate taken out. Type 214 passes 185 nm.<br>Rev B … | The well can be made in 219 from stock, but then the new lamp does nothing and line 1 has to share the 214. That would need a third TQ-2225-C length from Tidewater, USD 118. |   |
| 3 | GA-1140 rev F<br>Line 1 only | Body in fused quartz type 214 or equal, 22 x 25. Optical transmission not controlled. | Body in fused quartz type 219, 22 x 25, as the "or equal". Tip and side arm stay 214. | The dopant changes the light, not the strength or the heat rating. There are 8 lengths of 214 and 13 of 219 in the rack. The wells need the 214 and nothing else will do. Without this change we can make at most 26 of the 29 bodies line 1 starts, even with every 22 x 25 length Tidewater has, and that … | Either line 1 or line 3 waits for Corvane on January 15. |   |
| What is at stake if we buy before the signatures: if change 1 is refused, none of the 4 x 6 quartz on the buy list is needed (USD 538), because the rack covers the tips and arms. The 22 x 25 is used on the release whichever way changes 2 and 3 go. |   |   |   |   |   |   |

**Sheet: Notes**

| Assumptions, and what was left out |   |   |
|---|---|---|
|   | Subject | What was assumed or done |
| 1 | What the dates cover | "Makes it" means the glass is in the building by the date on the release. It does not cover bench hours. Lines 1, 3, 9 and 10 also wait for a signature on the Glass changes tab. |
| 2 | Coil diameter | The 40 on GA-4100 is taken as the outside of the coil, because 48 outside would not go in the jacket. Mean diameter 32. The legs are taken as drawn, and the short run from the last turn in to the center line comes out of the 100 tails. |
| 3 | Combustion tube body | Runs to the start of the 90 tip, taper included, per note 2. 430 finished. |
| 4 | Bulb glass | Worked as a full sphere. The two neck holes are ignored, which is slightly on the safe side. |
| 5 | Yield for quartz traps | GA-6015 has never been made in quartz. GA-6020 gives 63 good from 70, 90%. Only two lots exist. At that rate 54 starts give 48.6 against 48 needed, so there is no cushion. |
| 6 | Yield for reactor wells | All history is in type 219. Carried over to type 214. |
| 7 | Yield for weigh tubes | The log does not say which 8 x 1.0 glass past lots used. Same rate used for N-51A. |
| 8 | Lot L3377 | Op 20 left out: 16 tubes slumped when the Lehr 2 controller failed. Op 10 of the same lot was normal and is counted. |
| 9 | No spare quartz | GS-STD-07 allows none. Line 1 bodies, line 3 wells and line 9 traps come out exactly even. More than the usual losses on any of them means a shortfall. |
| 10 | Lead times | Order date Friday, October 30, 2026, by noon. Three weeks = 21 days, 11 weeks = 77 days, 10 working days = Monday to Friday. If Allard closes for Veterans Day their date is November 16, which still makes it. |
| 11 | Weight of borosilicate | 2.23 g/cm3, from the handbook, to turn case weight into lengths. |
| 12 | Line 10 in two parts | 2 blanks from Tidewater on November 20, 25 from Corvane on January 15. The 24 good traps are not complete until January. |
| 13 | Order of the 50 x 2.5 | Stock is cut first for lines 3, 5 and 6. The purchase fills in the rest of lines 5 and 6. |
| 14 | BR-2702 | The traps for SO 118907 are on that release. If they are 2 per instrument (48) and also go to quartz, they need 54 blanks, 18 lengths of 4 x 6. This buy leaves 7. Corvane is 11 weeks, so an order for the rest has to go in by November 9 to land by January 25. Not bought here. |
| 15 | Borosilicate traps for 4.1 units | Cuts A and B on the cut plan. 25 blanks, 9 lengths, all in stock, 24 good. Not counted in any total. Cut only if Field Service asks. |
| 16 | Left out of the requirement | Line 7 (cancelled October 2), line 11 (bought complete), and joints, barbs, flanges, caps, stopcocks and pins, which the stockroom kits. |
| 17 | Kitted tungsten pins | 73 pins have to be beaded for line 5. 80 are on hand. |
| Checks |   |   |
|   | Every cut fits its length | OK |
|   | Every part has the blanks it needs, no more and no less | OK |
|   | Nothing drawn beyond free stock | OK |
|   | Pair blanks 1000 or under for the No. 2 lathe | OK |
|   | Tidewater on hand covers the order (4, 8 and 22) | OK |
