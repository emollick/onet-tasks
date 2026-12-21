# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HS-014\_RevD\_PCIe\_rules.docx

[Open the file](output/HS-014_RevD_PCIe_rules.docx) · Word document, 304 KB

#### HS-014 PCI Express board design rules

| **Revision** | **Date**   | **Author** | **Change**                                                                                                                                                                            |
|--------------|------------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A            | 2011-06-20 | H. Bryant  | First issue, 2.5 and 5 GT/s                                                                                                                                                           |
| B            | 2014-09-03 | H. Bryant  | Added capacitor and clock rules                                                                                                                                                       |
| C            | 2018-03-12 | H. Bryant  | Extended to 8 GT/s for the SX-7. Added loss table, L3 routing, redrivers                                                                                                              |
| D            | 2026-08-19 |            | Extended to 16 and 32 GT/s. Every Rev C rule reviewed: 2 kept, 10 changed, 2 dropped. 5 added. New loss data from panel CPN-31. **For review; not in force until signed (section 8)** |

##### 1. Scope

Applies to every PCI Express link routed on a Deer Creek carrier or I/O board at 8, 16 or 32 GT/s (Gen3, Gen4, Gen5). Replaces Rev C. Layout follows these rules without further approval, except that a 16 or 32 GT/s board also needs the pair report in D-15. Exceptions go to the hardware manager in writing.

64 GT/s (Gen6) is not covered. It runs at the same 16 GHz as Gen5 but sends four voltage levels instead of two, so each step is a third as tall and far easier to lose in crosstalk and reflections. A board that passes these rules at 32 GT/s has not been shown to carry Gen6.

##### 2. Quick reference for layout

Use the column for the rate the link is designed to run. Rule numbers point to section 4. "A" is our Tg 170 mid-loss FR-4. "B" is the low-loss laminate.

|                                        | **8 GT/s**          | **16 GT/s**                                   | **32 GT/s**                                      |
|----------------------------------------|---------------------|-----------------------------------------------|--------------------------------------------------|
| Frequency to design at                 | 4 GHz               | 8 GHz                                         | 16 GHz                                           |
| Carrier loss allowed, hot (D-3)        | 10.0 dB             | 11.0 dB                                       | 10.5 dB                                          |
| Longest pair on A (D-3)                | 14.0 in             | **11.0 in**                                   | 5.5 in                                           |
| Longest pair on B (D-3)                | not needed          | 16.5 in \*                                    | **8.5 in** \*                                    |
| Layer (D-6)                            | L12 or L3           | **L12 first**                                 | **L12 first**                                    |
| Longest via stub (D-7)                 | any                 | **12 mil**                                    | **12 mil**                                       |
| Vias per side (D-7)                    | 4 max               | 4 max, aim for 2                              | 4 max, aim for 2                                 |
| Angle to the glass weave (D-2)         | square is fine      | **10 degrees**                                | **10 degrees**                                   |
| Impedance (D-1)                        | 85 ohm +/-10 %      | 85 ohm +/-10 %                                | 85 ohm +/-7 %                                    |
| P to N match (D-4)                     | 5 mil               | 5 mil                                         | 5 mil                                            |
| Lane to lane match (D-5)               | none; 5.0 in spread | none; 5.0 in spread                           | none; 5.0 in spread                              |
| Pair spacing, same direction (D-10)    | 15 mil              | 25 mil                                        | 25 mil                                           |
| Transmit to receive, same layer (D-10) | 25 mil              | 40 mil                                        | 40 mil                                           |
| Transmit capacitors (D-8)              | 0.22 uF             | 0.22 uF                                       | 0.22 uF                                          |
| Slot connector (D-9)                   | through-hole        | through-hole rated for 16 GT/s, signal on L12 | surface-mount rated for 32 GT/s, with hold-downs |
| Clock jitter at the slot (D-11)        | 1.0 ps RMS          | 0.5 ps RMS                                    | 0.15 ps RMS                                      |

\* Estimate. B has been measured at room temperature only. See section 7.

##### 3. What changes above 8 GT/s, and why

**The frequency that matters is half the bit rate.** Gen3, Gen4 and Gen5 all send two levels, one bit at a time. The fastest pattern, 1-0-1-0, is a wave at half the bit rate: 4, 8 and 16 GHz. So 32 GT/s is a 16 GHz problem, and the 26.5 GHz analyzer we rent can see it.

**One loss budget is shared by four parts.** Each rate has a limit on loss from die to die. The module, the slot and the card take theirs, and the carrier gets the rest. Our share barely moves with rate, but the loss in each inch of etch triples from 4 to 16 GHz. That is why length gets short.

(picture)

*Figure 1. End-to-end loss limit and who uses it. Module, slot and card from the TGH-90 guide, Table 5-2. The limits are published figures to be confirmed (section 7). We design to 1.0 dB less than the carrier share.*

**A via stub is a trap for one frequency.** A through via runs the full 93 mil. If the signal leaves at L3, the 81 mil of barrel below it is a dead-end. The signal runs down, bounces off the end and comes back upside down. At one frequency it cancels the signal. On our stack-up that frequency is 15.35 GHz, almost exactly where Gen5 runs. At 8 GHz each L3 via still costs an extra 1.3 dB. At 4 GHz it costs 0.3 dB, which is why we never noticed. Leaving on L12 uses nearly the whole barrel and leaves 11 mil.

(picture: Cross-section of a 93 mil board with three vias. Leaving at L3 leaves an 81 mil stub. Back-drilling leaves 10 mil. Leaving at L12 leaves 11 mil.)

*Figure 2. The same via three ways, drawn to scale in depth. Blue carries the signal, red is stub. Rev C called L3 the short via. For the stub it is the worst layer we have.*

(picture: Through loss of strips A1 and A3. The strip with full-length vias has a notch below minus 45 dB near 15 GHz.)

*Figure 3. Two identical 2 in strips from CPN-31. The only difference is back-drilling.*

**The glass in the laminate can split a pair.** Laminate is glass cloth in resin, and a signal runs slower over glass. If the artwork sits square to the cloth, P can ride a bundle while N rides the gap for the whole run. P then arrives late and part of the signal cancels. Strip B2, 7 in and square to the weave, came out 14 ps late on P. That is almost half of one 32 GT/s bit. Strip A2, 7 in at 10 degrees, came out 0.6 ps. It also depends on where the glass lands, so one lot can pass and the next fail.

(picture: Left, sketch of pairs over glass cloth. Right, loss of 7 inch strips of A and B, with and without weave skew.)

*Figure 4. Left: why angle matters. Right: B looks worse than A above about 21 GHz only because of the weave. With the skew taken out, B loses about a third less per inch than A.*

##### 4. Rev C rules, one by one

Rule D-n replaces C-n. Letters in brackets at the end of each reason say what it rests on: **M** measured on our boards or coupons; **G** the TGH-90 carrier guide; **S** published standard figure, to be confirmed (section 7); **J** engineering judgment, open to challenge.

[TABLE]

##### 5. New rules

| **Rule** | **Status** | **Requirement**                                                                                                                                                                                                               | **Why**                                                                                                                                                                                        |
|----------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **D-15** | NEW        | Before a 16 or 32 GT/s board is released, run every pair through the loss workbook and file the result. No FAIL. Every MARGINAL signed by the hardware manager.                                                               | Rev F passes every Rev C rule we can check from the pair report and still has 22 of 32 J9 pairs over budget at 16 GT/s. Only pair-by-pair shows it. \[M\]                                      |
| **D-16** | NEW        | Solid ground above and below the whole run. Never cross a split or a row of antipads. At 16 and 32 GT/s, open the plane under capacitor pads and surface-mount slot pads, to the size the fabricator or a field solver gives. | A gap in the ground turns a pair into an antenna. Wide pads over close ground read as a low-impedance bump, small at 4 GHz and not at 16. \[J\]                                                |
| **D-17** | NEW        | Write the design rate of every link on the schematic and cap the module port at that rate in firmware. Use PEG A and PEG B for slots, never the PCH lanes.                                                                    | Ports settle at the highest rate both ends support. Put a TGH-90 and a Gen5 card on rev F and they will try for 32 GT/s on a board built for 8. The guide rules out PCH lanes for slots. \[G\] |
| **D-18** | NEW        | Use lane reversal (PEG A and PEG B, full width) and P/N swaps on module receive pairs to remove crossings.                                                                                                                    | Each crossing avoided saves two vias. The module sorts it out during training. \[G\]                                                                                                           |
| **D-19** | NEW        | New laminate or stack-up: measure coupons of two lengths, at 23 and 85 C, all at 10 degrees, before release. Put one two-length set on every production panel for 16 and 32 GT/s boards.                                      | Subtracting two lengths is the only way to get the connectors out of the answer. All our numbers come from one lot (2619). \[M, J\]                                                            |

##### 6. Loss data

**Table 1. Measured loss, panel CPN-31, lot 2619, July 28 and 29, 2026.** Etch is the difference between the 7 in and 2 in strips divided by 5 in, so connectors and launch vias drop out.

|                                     | **4 GHz** | **8 GHz** | **16 GHz** | **Status**                              |
|-------------------------------------|-----------|-----------|------------|-----------------------------------------|
| A etch, 23 C (dB/in)                | 0.44      | 0.77      | 1.36       | Measured                                |
| **A etch, 85 C (dB/in)**            | **0.51**  | **0.90**  | **1.60**   | Measured. Design value                  |
| B etch, 23 C (dB/in)                | 0.32      | 0.52      | 0.88       | Measured, weave skew removed            |
| **B etch, 85 C (dB/in)**            | **0.37**  | **0.61**  | **1.03**   | Estimate: B cold x A's hot/cold ratio   |
| Clean via, L12 or back-drilled (dB) | 0.09      | 0.14      | 0.27       | Half the measured launch loss. Judgment |
| L3 full-length via adds (dB)        | 0.34      | 1.3       | notch      | Measured                                |
| Capacitor site (dB)                 | 0.1       | 0.2       | 0.3        | Judgment, not measured                  |

**Table 2. Longest pair, in inches.** At 85 C, with the 1.0 dB guard band, four clean vias per side, one capacitor, 10 degrees to the weave. Rounded down to the half inch. A pair with two vias can go a few tenths farther; use the workbook.

| **Laminate** | **8 GT/s**                     | **16 GT/s**    | **32 GT/s**   |
|--------------|--------------------------------|----------------|---------------|
| A            | 14.0 (held at the Rev C limit) | 11.0           | 5.5           |
| B            | not needed                     | 16.5, estimate | 8.5, estimate |

The 2017 sample behind Rev C (T-9, lot 1744) read 2.94 dB over 6 in at 4 GHz, connector to connector. The 2026 coupons predict 3.01 dB for the same strip. The laminate has not changed. The way we read it has.

**Starting point for the SX-8,** if the recommendation in the August 19 memo is approved. It assumes the CPN-31 stack-up carries over.

|                         | **J9, accelerator**                                                                                                               | **J12**                              |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Design rate             | 16 GT/s x16 on PEG A                                                                                                              | 8 GT/s x8 on PEG B, as today         |
| Layer and vias          | All 32 pairs on L12, 10 degrees to the weave                                                                                      | L3 allowed, full-length vias allowed |
| Longest pair            | 11.0 in on laminate A. Rev F is 12.40 in, so the slot has to come 1.4 in closer. If it cannot, use laminate B (16.5 in, estimate) | 14.0 in; rev F is 6.20 in            |
| Slot connector          | Through-hole, rated for 16 GT/s                                                                                                   | Through-hole                         |
| Capacitors              | 0.22 uF, on L1 beside the module connector                                                                                        | 0.22 uF                              |
| If L12 will not hold it | Stop and ask. J9 pairs cannot end on L3 at a through-hole slot                                                                    |                                      |

##### 7. To confirm before sign-off

| **Item**                                                           | **Used here**                              | **How to close it**                                                                                                                                   |
|--------------------------------------------------------------------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| End-to-end loss limits                                             | 22, 28, 36 dB                              | Not in our files; the guide refers to the PCI Express Base Specification. Check a PCI-SIG copy. One dB lower takes 1.1 in off the 16 GT/s length on A |
| Clock limits at 16 and 32 GT/s; capacitor range; lane deskew       | 0.5 and 0.15 ps; 176 to 265 nF; several ns | Same document                                                                                                                                         |
| B when hot                                                         | A's hot/cold ratio                         | Chamber run on B1 and B2                                                                                                                              |
| Weave skew on A, square                                            | Same as B, 2.0 ps/in worst                 | Angle and laminate changed together on CPN-31. Next panel: A and B, both angles, several strips each                                                  |
| Moisture                                                           | Inside the 1.0 dB guard band               | Coupons were baked and dry. Repeat A2 after a humid soak                                                                                              |
| Through-hole slot at 16 GT/s                                       | Same as a coupon via                       | Ask the maker for a rating and an S-parameter file                                                                                                    |
| Panel yield at 10 degrees, price of B and back-drill on this board | Not priced                                 | Fabricator quote                                                                                                                                      |

##### 8. Records and approval

File the pair report, the loss workbook, the coupon data and the qualification log with the board history folder.

Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Memo\_PCIe\_Gen4\_Gen5\_SX-7\_SX-8.docx

[Open the file](output/Memo_PCIe_Gen4_Gen5_SX-7_SX-8.docx) · Word document, 40 KB

**To:** Walter Santiago **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** August 19, 2026

**Subject:** PCIe Gen4 and Gen5: what SX-7 rev F can do, and what to design the SX-8 for

**Rev F cannot run Gen4 as built.** In J9, 22 of 32 pairs are over the loss budget when hot, the worst by 5 dB. J12 fits, but only just. Leave both at Gen3. **Gen5 needs a new board.** **Design SX-8 J9 for Gen4 x16 and leave J12 at Gen3.** That carries 17 GB/s at about 60 % load, on the laminate we use now, if J9 moves 1.4 in closer to the module.

##### 1. Can rev F run Gen4 as built?

Margin is what is left of the carrier's share of the loss budget at 85 C. A cabinet in Stuttgart reached 83 C beside J9.

| **Pairs**            | **Longest** | **Gen3** | **Gen4**         | **Gen5**         |
|----------------------|-------------|----------|------------------|------------------|
| J9 transmit, L3 (16) | 12.40 in    | +2.8 dB  | -5.1 dB          | no, stub notch   |
| J9 receive, L3 (6)   | 12.38 in    | +3.8 dB  | -2.0 dB          | no, stub notch   |
| J9 receive, L12 (10) | 12.37 in    | +4.5 dB  | +0.6 dB, at risk | -8.8 dB          |
| J12 transmit, L3 (8) | 6.20 in     | +6.0 dB  | +0.5 dB, at risk | no, stub notch   |
| J12 receive, L12 (8) | 6.15 in     | +7.7 dB  | +6.2 dB          | +1.1 dB, at risk |

The etch loses 0.90 dB/in at Gen4, hot. The rest is vias. Rev C sent us to L3 as the short via, but the unused 81 mil below L3 costs another 1.3 dB each time, and a transmit pair has four. "At risk" pairs could also lose 0.4 dB (J12) to 1.8 dB (J9) to the glass weave, because our artwork sits square to it. No rework fixes J9: the stub in the slot hole cannot be drilled out. The transmit capacitors are also too small for Gen3 and up (0.1 uF; the standard asks for about 0.22). Change them at the next build. The 212 boards in service work, so I would not recall them.

**Omar:** your test was a good one, and it agrees with the numbers. It was J12, though, not J9: half the length, 8 lanes, 32 C. The log shows 9 corrected errors in 48 hours. That is far better than the standard requires, but it is not zero, and "no drops" hides them. The fio reads also ran mostly over J12's receive pairs, our best ones. I expect J9 to be about 3.7 dB over budget even on the bench. Please run it in the chamber and prove me right or wrong.

##### 2. What would Gen5 take?

A new board with all of these: low-loss laminate B; L12 or back-drilled vias; J9 pairs no longer than about 8.5 in, or a retimer; artwork at 10 degrees to the weave; a surface-mount Gen5 slot that survives our frame (the SX-5 pads tore in 2012); and a new clock generator (ours measures 0.21 ps, the limit is 0.15). At rev F's 12.4 in, even laminate B is 2.6 dB over.

Susan's coupons are sound, but the quick look undersells B. Dividing the 7 in strip by 7 counts the connectors as etch, and the B strips sat square to the weave while the A strips sat at 10 degrees. With both taken out, B loses 36 % less per inch than A at Gen5, not 9 %. It costs 2.1 times as much, and J9 at Gen5 is out of reach without it or a retimer. A redriver does not buy length, whatever Rev C says. A retimer does.

##### 3. What should we design the SX-8 for?

**J9: Gen4 x16**, all on L12, angled 10 degrees, longest pair 11.0 in, through-hole slot kept but rated for Gen4. If mechanical cannot bring J9 in from 12.4 in, use laminate B at that length. **J12: Gen3 x8**, as now. Cap both ports at those rates in module firmware, and cap rev F at Gen3 if it gets the new module, or the ports will try for Gen5.

**Keith, on 17 GB/s:** Gen3 x16 delivers about 14 GB/s, so J9 does have to move up. Gen4 x16 delivers 26 to 29. **On Gen6: no, not now.** The new module stops at Gen5, so no carrier can give that card a Gen6 link. Gen6 also sends four levels instead of two at the same frequency, so a board good for Gen5 is not automatically good for Gen6. Nothing is lost: PCIe cards step down to the slot's rate, so the 2028 card should run in J9 at Gen4. I need two answers from you before Friday:

- **Is the new accelerator card x16?** If it is x8, Gen4 gives only 14 GB/s, and we are building the Gen5 board in section 2.

- **Where do the cameras plug in?** J12 at Gen3 x8 carries about 7 GB/s. Even with the module's eight spare Gen3 lanes it is 14. If the 17 GB/s has to come in through J12, then J12 cannot stay as it is. Gen4 x8 would not be enough either.

##### 4. What we still do not know

| **Unknown**                                                        | **Why it matters**                                                                                                      | **Who, how**                                                    |
|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| End-to-end loss limits (22, 28, 36 dB), clock and capacitor limits | Not in our files. I used the widely published figures. J9 fails unless the Gen4 limit is above 33 dB; J12 flips on 1 dB | Walter: get a PCI-SIG copy checked before signing Rev D         |
| J9 at Gen4, and anything at Gen4 hot                               | Nothing has been measured                                                                                               | Omar: chamber, 85 C, J9 and J12, with lane margining            |
| Laminate B hot; weave skew on our own A boards                     | B hot is scaled from A. Rev F skew is assumed from one B strip                                                          | Susan: hot B run; next panel with both angles on both laminates |
| Moisture and lot spread                                            | Coupons were baked dry, from one lot. Mills are humid                                                                   | Susan: repeat after a humid soak, second lot                    |
| Slot rating at Gen4; crosstalk; cost of 10 degrees and of B        | No part data, spacing data or quotes in the folder                                                                      | Ruth: connector maker and fabricator                            |

**What I need from you Thursday:** approve J9 at Gen4 x16 and J12 at Gen3, so Ruth can fix the J9 position Friday, and name someone to check the limits.

## PCIe\_loss\_budget\_workbook.xlsx

[Open the file](output/PCIe_loss_budget_workbook.xlsx) · Excel workbook, 1.4 MB

**Sheet: Read me**

| PCIe loss budget workbook |   |
|---|---|
| Goes with HS-014 Rev D. 2026-08-19. |   |
| Answer in four lines |   |
| J9 at 16 GT/s: FAIL. 22 of 32 pairs are over the carrier share; the worst by 5.1 dB. |   |
| J12 at 16 GT/s: MARGINAL. Worst pair has 0.5 dB left hot. |   |
| 32 GT/s: J9 FAIL, J12 FAIL. Needs a new board. |   |
| Etch at 85 C: A 0.51 / 0.90 / 1.60 dB/in at 4 / 8 / 16 GHz. B (estimate hot) 0.37 / 0.61 / 1.03. |   |
| Sheets |   |
| Inputs | Every number that is not measured: limits, module table, guard band, stack-up. Yellow cells need confirming. |
| Coupons | Loss per inch, via loss and weave skew from the seven VNA files. |
| Budget | What is left for the carrier at each rate, and the longest etch it buys. |
| RevF pairs | All 48 pairs at 8, 16 and 32 GT/s. |
| RevF summary | The same by slot, plus capacitor, clock and connector blockers and a sensitivity table. |
| Options | What-if lines: rescue rev F, SX-8 at 16 and 32 GT/s. |
| Checks | Capacitor range, clock jitter, the bench log, and data rate against 17 GB/s. |
| Next board | Empty pair sheet, ready to paste. |
| VNA calc | Single-ended to differential conversion, one row per frequency. |
| Raw A1 ... Raw B2 | The s4p files, unaltered. |
| Reuse on the next board |   |
| Step 1 | Paste the new layout pair report into Next board, columns A to I. Fill J (vias back-drilled) and K (capacitor on this board, yes or no). |
| Step 2 | Set laminate, temperature and weave at the top left of that sheet. Edit the stack-up on Inputs if the board is not 93 mil / CPN-31. |
| Step 3 | New coupons: open the .s4p in Excel as text, delimiter = space, treat consecutive delimiters as one, and paste at A1 of the matching Raw sheet. Keep 530 points from 0.05 to 26.5 GHz and five header lines. Then set the four port numbers at the top of VNA calc from the file header, and the strip … |
| Step 4 | Read the verdicts. Anything MARGINAL needs a hot measurement or a shorter route. |
| Not in the model |   |
| 1 | Crosstalk, reflections and receiver equalization. This is a loss budget; it says a link has a chance, not that the eye is open. |
| 2 | Moisture. Coupons were baked 24 h and measured dry. |
| 3 | The slot hole. It is treated like the coupon launch via, but it is bigger and has a pin in it. |
| 4 | Lot spread. Every coupon came from lot 2619. |
| 5 | Vias and capacitor sites are not changed with temperature. |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = input you can change. Yellow = input that came from outside the data folder or is a judgment, so confirm it. Black = formula. |   |   |   |   |
| Per rate | 8 GT/s | 16 GT/s | 32 GT/s | Source / note |
| Signaling rate (GT/s) | 8 | 16 | 32 | All NRZ, so the frequency that matters is half the rate. |
| Nyquist frequency (GHz) | 4 | 8 | 16 | 32 GT/s NRZ is a 16 GHz problem, not 32 GHz. The 26.5 GHz VNA is enough to read loss at Gen5. |
| End-to-end loss limit, die pad to die pad (dB) | 22 | 28 | 36 | CONFIRM. Widely published figures for Gen3 / Gen4 / Gen5. The limit is not in the data folder: the TGH-90 guide sends you to the PCI Express Base Specification, which PCI-SIG members hold. |
| Module: package, etch, module connector (dB) | 4 | 7 | 13.5 | TGH-90 carrier guide rev 1.3, Table 5-2 |
| Mated card slot connector (dB) | 0.5 | 1 | 1.5 | Table 5-2. Assumes a slot connector built for that rate. |
| Add-in card including its silicon (dB) | 6.5 | 8 | 9.5 | Table 5-2 |
| Guard band kept back from the carrier share (dB) | 1 | 1 | 1 | JUDGMENT. About 9 % of the carrier share. Covers lot-to-lot laminate, moisture (coupons were baked dry) and via-to-via ripple. |
| AC capacitor site, pads and part (dB each) | 0.1 | 0.2 | 0.3 | JUDGMENT. Not measured. The carrier share has to include it (guide 5.2). |
| Reference clock jitter limit (ps RMS) | 1 | 0.5 | 0.15 | 8 GT/s from HS-014 C-11. 16 and 32 GT/s are widely published Base Specification figures. CONFIRM. |
| AC capacitor, minimum (nF) | 176 | 176 | 176 | Widely published Base Specification range for 8 GT/s and up, tolerance included. CONFIRM. |
| AC capacitor, maximum (nF) | 265 | 265 | 265 | Same |
| Single values | Value | Source / note |   |   |
| Averaging half-window around Nyquist (GHz) | 0.5 | Averages 21 points so connector ripple does not land on one frequency. Set 0 for the single point. |   |   |
| Share of the launch loss charged to a clean via | 0.5 | JUDGMENT. A back-drilled launch is coax connector plus via, and the coupons cannot split them. 100 % is the upper bound. See the sensitivity on RevF summary. |   |   |
| Longest stub treated as clean (mil) | 12 | JUDGMENT. Covers back-drill (10 mil residual) and L12 (11.4 mil). Anything longer is charged the full measured L3 stub (81 mil), which is conservative. |   |   |
| Cold coupon temperature (C) | 23 | S. OBrien notebook, July 28 |   |   |
| Hot coupon temperature (C) | 85 | S. OBrien notebook, July 28 |   |   |
| Finished board thickness (mil) | 93 | CPN-31 sheet 2 |   |   |
| Stack-up, via entered from L1 (CPN-31 sheet 2, same as SX-7 rev F) |   |   |   |   |
| Layer | Depth to far side (mil) | Stub left below (mil) | Clean? | Use |
| L1 | 1.9 | 91.1 | stub | Pads, short fanout |
| L2 | 6.9 | 86.1 | stub | Ground |
| L3 | 12 | 81 | stub | Signal, 85 ohm pairs |
| L4 | 18.3 | 74.7 | stub | Ground |
| L5 | 24.6 | 68.4 | stub | Signal, slow |
| L6 | 33.9 | 59.1 | stub | Power |
| L7 | 40.2 | 52.8 | stub | Ground |
| L8 | 54.1 | 38.9 | stub | Ground |
| L9 | 60.4 | 32.6 | stub | Power |
| L10 | 69.7 | 23.3 | stub | Signal, slow |
| L11 | 76 | 17 | stub | Ground |
| L12 | 81.6 | 11.4 | clean | Signal, 85 ohm pairs |
| L13 | 87.4 | 5.6 | clean | Ground |
| L14 | 93 | 0 | clean | Pads, short fanout |

**Sheet: Coupons**

| Loss per inch from the CPN-31 coupons |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. Differential insertion loss of each strip, connector to connector (dB, averaged around Nyquist) |   |   |   |   |   |   |   |
| Strip | What it is | Length (in) | 4 GHz | 8 GHz | 16 GHz | P-N skew (ps) | Note |
| A1 | A, 2 in, 23 C, back-drilled | 2 | 1.2406 | 2.1136 | 3.7885 | 0.2015 | 10 deg to the weave |
| A2 | A, 7 in, 23 C, back-drilled | 7 | 3.4518 | 5.9533 | 10.5879 | 0.5589 | 10 deg to the weave |
| A1 hot | A, 2 in, 85 C, back-drilled | 2 | 1.3803 | 2.3671 | 4.2548 | 0.1986 | 10 deg |
| A2 hot | A, 7 in, 85 C, back-drilled | 7 | 3.9442 | 6.8453 | 12.2356 | 0.5621 | 10 deg |
| A3 | A, 2 in, 23 C, NOT back-drilled | 2 | 1.9234 | 4.7017 | 39.2958 | 0.1996 | L3 launch vias left full length: 81 mil stub each end |
| B1 | B, 2 in, 23 C, back-drilled | 2 | 1.0174 | 1.652 | 2.8391 | 1.0011 | SQUARE to the weave |
| B2 | B, 7 in, 23 C, back-drilled | 7 | 2.7302 | 4.7976 | 9.5823 | 14.0509 | SQUARE to the weave. P and N arrive 14 ps apart; that is glass, not laminate loss. |
| 2. Loss per inch of etch (dB/in): difference of two lengths, so connectors and launch vias cancel |   |   |   |   |   |   |   |
| Result | How |   | 4 GHz | 8 GHz | 16 GHz |   | Note |
| A at 23 C | (A2 - A1) / 5 in |   | 0.4422 | 0.7679 | 1.3599 |   |   |
| A at 85 C | (A2 hot - A1 hot) / 5 in |   | 0.5128 | 0.8956 | 1.5961 |   | Use this for design. The carrier is qualified to 85 C and a Stuttgart cabinet reached 83 C beside J9. |
| B at 23 C, as measured | (B2 - B1) / 5 in |   | 0.3426 | 0.6291 | 1.3487 |   | Includes the weave skew of B2. Not the laminate. |
| B at 23 C, skew removed | loss less 20 log cos(pi f skew), then (B2 - B1) / 5 |   | 0.3153 | 0.5189 | 0.8756 |   | What the B laminate does when the pair is not riding the weave. |
| Hot / cold ratio, measured on A | A 85 C / A 23 C |   | 1.1595 | 1.1663 | 1.1737 |   |   |
| B at 85 C, ESTIMATE | B skew removed x A hot/cold ratio |   | 0.3656 | 0.6052 | 1.0278 |   | No hot B data: the chamber was taken. Replace with a measurement. |
| B better than A by (23 C) | 1 - B skew removed / A |   | 0.287 | 0.3243 | 0.3561 |   |   |
| 3. Vias |   |   |   |   |   |   |   |
| Result | How |   | 4 GHz | 8 GHz | 16 GHz |   | Note |
| One launch: connector + clean via (dB) | (A1 - 2 in x A per inch) / 2 ends |   | 0.1781 | 0.2889 | 0.5344 |   | Upper bound for a clean via: it still has the coax connector in it. |
| Clean via used in the budget (dB) | launch x share on Inputs |   | 0.089 | 0.1444 | 0.2672 |   | Back-drilled, or routed on L12. |
| Extra loss of one L3 via left full length (dB) | (A3 - A1) / 2 vias |   | 0.3414 | 1.294 | 17.7537 |   | 81 mil stub. At 16 GHz it sits on the notch, so read it as "link dead", not as a number to add up. |
| L3 via with stub, total (dB) | clean + extra |   | 0.4304 | 1.4385 | 18.0208 |   |   |
| Notch frequency of the 81 mil stub (GHz) | deepest point of A3 | 15.35 | Gen5 Nyquist is 16 GHz. A full-length L3 via is a band-stop filter at the Gen5 frequency. |   |   |   |   |
| Same notch for the L12 stub (GHz) | scales as 1 / stub length | 109.066 | Far above anything we run. |   |   |   |   |
| 4. Glass weave skew |   |   |   |   |   |   |   |
| Case | How | ps per inch | Note |   |   |   |   |
| Square to the weave, worst strip seen | B2 skew / 7 in | 2.0073 | One strip. B1 right beside it shows about 0.5 ps/in, so it depends on where the pair lands on the glass. Rev F is square on the same 1080 glass. |   |   |   |   |
| 10 degrees to the weave | A2 skew / 7 in | 0.0798 | Angle and material changed together on this panel. The physics says angle; the next panel should prove it. |   |   |   |   |
| 5. Why this differs from the July 29 quick look |   |   |   |   |   |   |   |
| Strip | Quantity |   | 4 GHz | 8 GHz | 16 GHz |   | Note |
| A | 7 in strip / 7 |   | 0.4931 | 0.8505 | 1.5126 |   | Charges two connectors and two launch vias to the etch. |
| A | Two-length, 23 C |   | 0.4422 | 0.7679 | 1.3599 |   |   |
| B | 7 in strip / 7 |   | 0.39 | 0.6854 | 1.3689 |   | Same, plus the weave skew, which grows with frequency. That is the "B gets worse as you go up". |
| B | Two-length, skew removed, 23 C |   | 0.3153 | 0.5189 | 0.8756 |   |   |
| 6. Cross-check against the 2017 sample in HS-014 Rev C (T-9, 6 in, 4 GHz, SMA to SMA) |   |   |   |   |   |   |   |
| Quantity | How | dB | Note |   |   |   |   |
| T-9 measured | HS-014 Rev C section 3 | 2.94 |   |   |   |   |   |
| Predicted from 2026 A coupons | 2 launches + 6 in x A at 23 C | 3.0096 | Agrees, so the laminate has not moved. Rev C's 0.49 dB/in had the connectors in it and was cold. Those two errors nearly cancel at 4 GHz, which is why it served. |   |   |   |   |

(2 charts on this sheet)

**Sheet: Budget**

| Loss budget: what is left for the carrier, and how far it goes |   |   |   |   |
|---|---|---|---|---|
| dB at Nyquist | 8 GT/s | 16 GT/s | 32 GT/s | Note |
| End-to-end limit | 22 | 28 | 36 | CONFIRM against the Base Specification |
| less module | 4 | 7 | 13.5 | TGH-90 guide Table 5-2 |
| less slot connector | 0.5 | 1 | 1.5 | TGH-90 guide Table 5-2 |
| less add-in card | 6.5 | 8 | 9.5 | TGH-90 guide Table 5-2 |
| Carrier share | 11 | 12 | 11.5 | Module connector pads to slot pads: etch, vias and capacitor sites, hot |
| less guard band | 1 | 1 | 1 | Inputs |
| Carrier share to design to | 10 | 11 | 10.5 |   |
| Design temperature (C) | 85 | Loss per inch is interpolated between the 23 C and 85 C coupons |   |   |
| Loss per inch at that temperature (dB/in) | 8 GT/s | 16 GT/s | 32 GT/s | Note |
| A (Tg 170 mid-loss) | 0.5128 | 0.8956 | 1.5961 | Measured |
| B (low-loss) | 0.3656 | 0.6052 | 1.0278 | 23 C measured, skew removed. Hot end is an estimate. |
| Longest etch that still leaves the guard band (in) | 8 GT/s | 16 GT/s | 32 GT/s | Build |
| A, L12 or back-drilled, 4 vias + capacitor | 18.6115 | 11.4133 | 5.7208 | Transmit pair |
| A, L12 or back-drilled, 2 vias + capacitor | 18.9588 | 11.7358 | 6.0556 | Transmit pair |
| A, L12 or back-drilled, 2 vias, no capacitor | 19.1538 | 11.9591 | 6.2436 | Receive pair (capacitor is on the card) |
| B, L12 or back-drilled, 4 vias + capacitor | 26.1042 | 16.892 | 8.8846 | Transmit pair |
| B, L12 or back-drilled, 2 vias + capacitor | 26.5912 | 17.3694 | 9.4045 | Transmit pair |
| B, L12 or back-drilled, 2 vias, no capacitor | 26.8647 | 17.6999 | 9.6964 | Receive pair (capacitor is on the card) |
| A, L3 full-length vias, 4 vias + capacitor | 15.9487 | 5.634 | none | Rev F style transmit pair. "none" = the vias alone use up the share. |
| HS-014 Rev D prints these rounded down to the half inch. Assumes the pair runs at 10 degrees to the weave; running square costs extra loss that this table does not include. |   |   |   |   |

**Sheet: RevF pairs**

| SX-7 rev F, pair by pair, as built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: PCIe pair report, layout export 2026-08-12. Lane loss is the carrier only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Laminate | A | A = Tg 170 mid-loss, B = low-loss |   |   |   |   |   |   |   |   |   | Per rate | 8 GT/s | 16 GT/s | 32 GT/s |
| Board temp (C) | 85 | 85 = qualification limit. Type 31 to see the Aug 10-12 bench. |   |   |   |   |   |   |   |   |   | Etch dB/in | 0.5128 | 0.8956 | 1.5961 |
| Run to weave | square | square or angled (10 deg). Sets the weave allowance. |   |   |   |   |   |   |   |   |   | Clean via dB | 0.089 | 0.1444 | 0.2672 |
| Weave (ps/in) | 2.0073 |   |   |   |   |   |   |   |   |   |   | Stub adds dB | 0.3414 | 1.294 | 17.7537 |
|   |   |   |   |   |   |   |   |   |   |   |   | Carrier share | 11 | 12 | 11.5 |
|   |   |   |   |   |   |   |   |   |   |   |   | Nyquist GHz | 4 | 8 | 16 |
| From layout (paste here) |   |   |   |   |   |   |   |   |   |   | Vias |   | 8 GT/s (dB) |   |   |
| Pair | Slot | Lane | Dir | Layer | Etch (in) | Serpen-tine (in) | P/N mis-match (mil) | Vias per side | Back-drilled | AC cap? | Stub (mil) | Stub vias | Loss | Margin | Weave adds |
| PCIE\_J9\_TX0\_P/N | J9 | 0 | TX | L3 | 12.35 | 3.75 | 1.8 | 4 | 0 | yes | 81 | 4 | 8.1546 | 2.8454 | 0.4285 |
| PCIE\_J9\_TX1\_P/N | J9 | 1 | TX | L3 | 12.38 | 3.58 | 3.3 | 4 | 0 | yes | 81 | 4 | 8.17 | 2.83 | 0.4306 |
| PCIE\_J9\_TX2\_P/N | J9 | 2 | TX | L3 | 12.36 | 3.31 | 3 | 4 | 0 | yes | 81 | 4 | 8.1597 | 2.8403 | 0.4292 |
| PCIE\_J9\_TX3\_P/N | J9 | 3 | TX | L3 | 12.4 | 2.97 | 3.9 | 4 | 0 | yes | 81 | 4 | 8.1802 | 2.8198 | 0.432 |
| PCIE\_J9\_TX4\_P/N | J9 | 4 | TX | L3 | 12.4 | 2.77 | 2.3 | 4 | 0 | yes | 81 | 4 | 8.1802 | 2.8198 | 0.432 |
| PCIE\_J9\_TX5\_P/N | J9 | 5 | TX | L3 | 12.38 | 2.48 | 4.1 | 4 | 0 | yes | 81 | 4 | 8.17 | 2.83 | 0.4306 |
| PCIE\_J9\_TX6\_P/N | J9 | 6 | TX | L3 | 12.39 | 2.26 | 0.7 | 4 | 0 | yes | 81 | 4 | 8.1751 | 2.8249 | 0.4313 |
| PCIE\_J9\_TX7\_P/N | J9 | 7 | TX | L3 | 12.38 | 2.03 | 3.6 | 4 | 0 | yes | 81 | 4 | 8.17 | 2.83 | 0.4306 |
| PCIE\_J9\_TX8\_P/N | J9 | 8 | TX | L3 | 12.39 | 1.72 | 2.8 | 4 | 0 | yes | 81 | 4 | 8.1751 | 2.8249 | 0.4313 |
| PCIE\_J9\_TX9\_P/N | J9 | 9 | TX | L3 | 12.4 | 1.51 | 0.9 | 4 | 0 | yes | 81 | 4 | 8.1802 | 2.8198 | 0.432 |
| PCIE\_J9\_TX10\_P/N | J9 | 10 | TX | L3 | 12.39 | 1.21 | 3.4 | 4 | 0 | yes | 81 | 4 | 8.1751 | 2.8249 | 0.4313 |
| PCIE\_J9\_TX11\_P/N | J9 | 11 | TX | L3 | 12.39 | 0.97 | 0.6 | 4 | 0 | yes | 81 | 4 | 8.1751 | 2.8249 | 0.4313 |
| PCIE\_J9\_TX12\_P/N | J9 | 12 | TX | L3 | 12.38 | 0.68 | 1.4 | 4 | 0 | yes | 81 | 4 | 8.17 | 2.83 | 0.4306 |
| PCIE\_J9\_TX13\_P/N | J9 | 13 | TX | L3 | 12.4 | 0.52 | 3.1 | 4 | 0 | yes | 81 | 4 | 8.1802 | 2.8198 | 0.432 |
| PCIE\_J9\_TX14\_P/N | J9 | 14 | TX | L3 | 12.39 | 0.31 | 2.3 | 4 | 0 | yes | 81 | 4 | 8.1751 | 2.8249 | 0.4313 |
| PCIE\_J9\_TX15\_P/N | J9 | 15 | TX | L3 | 12.4 | 0 | 3.9 | 4 | 0 | yes | 81 | 4 | 8.1802 | 2.8198 | 0.432 |
| PCIE\_J9\_RX0\_P/N | J9 | 0 | RX | L3 | 12.38 | 0 | 2.4 | 2 | 0 | no | 81 | 2 | 7.2092 | 3.7908 | 0.4306 |
| PCIE\_J9\_RX1\_P/N | J9 | 1 | RX | L3 | 12.37 | 0.31 | 1 | 2 | 0 | no | 81 | 2 | 7.2041 | 3.7959 | 0.4299 |
| PCIE\_J9\_RX2\_P/N | J9 | 2 | RX | L3 | 12.38 | 0.5 | 3.6 | 2 | 0 | no | 81 | 2 | 7.2092 | 3.7908 | 0.4306 |
| PCIE\_J9\_RX3\_P/N | J9 | 3 | RX | L3 | 12.33 | 0.64 | 4.2 | 2 | 0 | no | 81 | 2 | 7.1835 | 3.8165 | 0.427 |
| PCIE\_J9\_RX4\_P/N | J9 | 4 | RX | L12 | 12.32 | 0.89 | 4.1 | 2 | 0 | no | 11.4 | 0 | 6.4957 | 4.5043 | 0.4263 |
| PCIE\_J9\_RX5\_P/N | J9 | 5 | RX | L12 | 12.32 | 1.02 | 0.9 | 2 | 0 | no | 11.4 | 0 | 6.4957 | 4.5043 | 0.4263 |
| PCIE\_J9\_RX6\_P/N | J9 | 6 | RX | L3 | 12.33 | 1.42 | 3.5 | 2 | 0 | no | 81 | 2 | 7.1835 | 3.8165 | 0.427 |
| PCIE\_J9\_RX7\_P/N | J9 | 7 | RX | L3 | 12.35 | 1.67 | 3.3 | 2 | 0 | no | 81 | 2 | 7.1938 | 3.8062 | 0.4285 |
| PCIE\_J9\_RX8\_P/N | J9 | 8 | RX | L12 | 12.33 | 1.85 | 0.8 | 2 | 0 | no | 11.4 | 0 | 6.5008 | 4.4992 | 0.427 |
| PCIE\_J9\_RX9\_P/N | J9 | 9 | RX | L12 | 12.34 | 1.98 | 2.2 | 2 | 0 | no | 11.4 | 0 | 6.5059 | 4.4941 | 0.4277 |
| PCIE\_J9\_RX10\_P/N | J9 | 10 | RX | L12 | 12.32 | 2.23 | 0.8 | 2 | 0 | no | 11.4 | 0 | 6.4957 | 4.5043 | 0.4263 |
| PCIE\_J9\_RX11\_P/N | J9 | 11 | RX | L12 | 12.37 | 2.63 | 1.4 | 2 | 0 | no | 11.4 | 0 | 6.5213 | 4.4787 | 0.4299 |
| PCIE\_J9\_RX12\_P/N | J9 | 12 | RX | L12 | 12.36 | 2.84 | 3.6 | 2 | 0 | no | 11.4 | 0 | 6.5162 | 4.4838 | 0.4292 |
| PCIE\_J9\_RX13\_P/N | J9 | 13 | RX | L12 | 12.33 | 3.04 | 3.6 | 2 | 0 | no | 11.4 | 0 | 6.5008 | 4.4992 | 0.427 |
| PCIE\_J9\_RX14\_P/N | J9 | 14 | RX | L12 | 12.32 | 3.21 | 2.4 | 2 | 0 | no | 11.4 | 0 | 6.4957 | 4.5043 | 0.4263 |
| PCIE\_J9\_RX15\_P/N | J9 | 15 | RX | L12 | 12.33 | 3.43 | 1.6 | 2 | 0 | no | 11.4 | 0 | 6.5008 | 4.4992 | 0.427 |
| PCIE\_J12\_TX0\_P/N | J12 | 0 | TX | L3 | 6.14 | 1.54 | 2.3 | 4 | 0 | yes | 81 | 4 | 4.9702 | 6.0298 | 0.1046 |
| PCIE\_J12\_TX1\_P/N | J12 | 1 | TX | L3 | 6.2 | 1.34 | 1.3 | 4 | 0 | yes | 81 | 4 | 5.0009 | 5.9991 | 0.1067 |
| PCIE\_J12\_TX2\_P/N | J12 | 2 | TX | L3 | 6.19 | 1.17 | 1.3 | 4 | 0 | yes | 81 | 4 | 4.9958 | 6.0042 | 0.1063 |
| PCIE\_J12\_TX3\_P/N | J12 | 3 | TX | L3 | 6.19 | 0.83 | 1.2 | 4 | 0 | yes | 81 | 4 | 4.9958 | 6.0042 | 0.1063 |
| PCIE\_J12\_TX4\_P/N | J12 | 4 | TX | L3 | 6.15 | 0.67 | 1.5 | 4 | 0 | yes | 81 | 4 | 4.9753 | 6.0247 | 0.1049 |
| PCIE\_J12\_TX5\_P/N | J12 | 5 | TX | L3 | 6.19 | 0.37 | 2.8 | 4 | 0 | yes | 81 | 4 | 4.9958 | 6.0042 | 0.1063 |
| PCIE\_J12\_TX6\_P/N | J12 | 6 | TX | L3 | 6.16 | 0.21 | 1.1 | 4 | 0 | yes | 81 | 4 | 4.9804 | 6.0196 | 0.1053 |
| PCIE\_J12\_TX7\_P/N | J12 | 7 | TX | L3 | 6.2 | 0 | 1.8 | 4 | 0 | yes | 81 | 4 | 5.0009 | 5.9991 | 0.1067 |
| PCIE\_J12\_RX0\_P/N | J12 | 0 | RX | L12 | 6.15 | 0 | 4.7 | 2 | 0 | no | 11.4 | 0 | 3.3317 | 7.6683 | 0.1049 |
| PCIE\_J12\_RX1\_P/N | J12 | 1 | RX | L12 | 6.13 | 0.18 | 4 | 2 | 0 | no | 11.4 | 0 | 3.3215 | 7.6785 | 0.1042 |
| PCIE\_J12\_RX2\_P/N | J12 | 2 | RX | L12 | 6.15 | 0.38 | 1.2 | 2 | 0 | no | 11.4 | 0 | 3.3317 | 7.6683 | 0.1049 |
| PCIE\_J12\_RX3\_P/N | J12 | 3 | RX | L12 | 6.1 | 0.55 | 4.5 | 2 | 0 | no | 11.4 | 0 | 3.3061 | 7.6939 | 0.1032 |
| PCIE\_J12\_RX4\_P/N | J12 | 4 | RX | L12 | 6.1 | 0.69 | 1.1 | 2 | 0 | no | 11.4 | 0 | 3.3061 | 7.6939 | 0.1032 |
| PCIE\_J12\_RX5\_P/N | J12 | 5 | RX | L12 | 6.11 | 1.06 | 3.3 | 2 | 0 | no | 11.4 | 0 | 3.3112 | 7.6888 | 0.1036 |
| PCIE\_J12\_RX6\_P/N | J12 | 6 | RX | L12 | 6.14 | 1.2 | 2.2 | 2 | 0 | no | 11.4 | 0 | 3.3266 | 7.6734 | 0.1046 |
| PCIE\_J12\_RX7\_P/N | J12 | 7 | RX | L12 | 6.09 | 1.39 | 4.6 | 2 | 0 | no | 11.4 | 0 | 3.301 | 7.699 | 0.1029 |

… (more columns in the original file)

**Sheet: RevF summary**

| SX-7 rev F: verdict by group and rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loss only, at the laminate, temperature and weave set on RevF pairs. The blockers below apply on top. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Pairs | Longest etch (in) | 8 GT/s |   |   |   | 16 GT/s |   |   |   | 32 GT/s |   |   |   |
|   |   |   | Worst margin (dB) | with weave (dB) | Pairs failing | Verdict | Worst margin (dB) | with weave (dB) | Pairs failing | Verdict | Worst margin (dB) | with weave (dB) | Pairs failing | Verdict |
| J9 transmit, L3 | 16 | 12.4 | 2.8198 | 2.3878 | 0 | PASS | -5.0599 | -6.8834 | 16 | FAIL | -80.6756 | -90.7296 | 16 | FAIL |
| J9 receive, L3 | 6 | 12.38 | 3.7908 | 3.3602 | 0 | PASS | -1.9651 | -3.7822 | 6 | FAIL | -44.302 | -54.3033 | 6 | FAIL |
| J9 receive, L12 | 10 | 12.37 | 4.4787 | 4.0488 | 0 | PASS | 0.632 | -1.182 | 0 | MARGINAL | -8.7787 | -18.7537 | 10 | FAIL |
| J12 transmit, L3 | 8 | 6.2 | 5.9991 | 5.8924 | 0 | PASS | 0.4931 | 0.0611 | 0 | MARGINAL | -70.7795 | -72.603 | 8 | FAIL |
| J12 receive, L12 | 8 | 6.15 | 7.6683 | 7.5633 | 0 | PASS | 6.2029 | 5.778 | 0 | PASS | 1.1494 | -0.6426 | 0 | MARGINAL |
| J9, all pairs | 32 | 12.4 | 2.8198 | 2.3878 | 0 | PASS | -5.0599 | -6.8834 | 22 | FAIL | -80.6756 | -90.7296 | 32 | FAIL |
| J12, all pairs | 16 | 6.2 | 5.9991 | 5.8924 | 0 | PASS | 0.4931 | 0.0611 | 0 | MARGINAL | -70.7795 | -72.603 | 8 | FAIL |
| Other blockers on rev F as built |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | As built |   | 8 GT/s |   |   |   | 16 GT/s |   |   |   | 32 GT/s |   |   |   |
| AC capacitors (DC-20417) | 0.1 uF 10 % |   | NO: too small |   |   |   | NO: too small |   |   |   | NO: too small |   |   |   |
| Reference clock at J9 | see Checks |   | PASS |   |   |   | PASS |   |   |   | NO: over limit |   |   |   |
| Slot connectors | through-hole |   | PASS: in service |   |   |   | OPEN: rating of the fitted part not in the data pack |   |   |   | NO: needs a 32 GT/s surface-mount part |   |   |   |
| Qualified hot, all lanes |   |   | PASS: 212 boards shipped |   |   |   | NO: J12 only, bench, 31 C |   |   |   | NO: not tested |   |   |   |
| How firm are the 16 GT/s verdicts? Worst margin (dB) if the assumptions move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | As set |   | Clean via share 0 % |   | Clean via share 100 % |   | End-to-end limit 1 dB lower |   | End-to-end limit needed to pass (dB) |   |   |   |   |   |
| J9 transmit, L3 | -5.0599 |   | -4.4822 |   | -5.6377 |   | -6.0599 |   | 33.0599 |   |   |   |   |   |
| J9 receive, L3 | -1.9651 |   | -1.6762 |   | -2.2539 |   | -2.9651 |   | 29.9651 |   |   |   |   |   |
| J9 receive, L12 | 0.632 |   | 0.9209 |   | 0.3431 |   | -0.368 |   | 27.368 |   |   |   |   |   |
| J12 transmit, L3 | 0.4931 |   | 1.0708 |   | -0.0847 |   | -0.5069 |   | 27.5069 |   |   |   |   |   |
| J12 receive, L12 | 6.2029 |   | 6.4918 |   | 5.914 |   | 5.2029 |   | 21.7971 |   |   |   |   |   |
| J9 fails at 16 GT/s under every assumption. J12 transmit sits close enough to zero that an assumption can flip it, so it needs a hot measurement, not a better calculation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost of the lane-matching serpentine (old rule C-5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most serpentine on one pair (in) | 3.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss it costs at 16 GT/s (dB) | 3.3587 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total across the 48 pairs (in) | 69.31 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Options: one line per "what if" |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change any blue cell. Skew is 0.08 ps/in at 10 degrees and up to 2.0 ps/in square to the weave. Copy a row down to add a case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Rate (GT/s) | Laminate | Temp (C) | Etch (in) | Clean vias | Stub vias | Cap sites | Skew (ps/in) | dB/in | Loss (dB) | Margin (dB) | Verdict |
| SX-7 rev F, for reference |   |   |   |   |   |   |   |   |   |   |   |   |
| Rev F J9 transmit as built | 16 | A | 85 | 12.4 | 0 | 4 | 1 | 0 | 0.8956 | 17.0599 | -5.0599 | FAIL |
| Rev F J9 transmit on the bench, 31 C | 16 | A | 31 | 12.4 | 0 | 4 | 1 | 0 | 0.7844 | 15.6806 | -3.6806 | FAIL |
| Rev F J12 transmit on the bench, 31 C (what ran Aug 10-12) | 16 | A | 31 | 6.2 | 0 | 4 | 1 | 0 | 0.7844 | 10.8173 | 1.1827 | PASS |
| Rev F J12 transmit, hot | 16 | A | 85 | 6.2 | 0 | 4 | 1 | 0 | 0.8956 | 11.5069 | 0.4931 | MARGINAL |
| Could rev F be rescued at 16 GT/s in J9? |   |   |   |   |   |   |   |   |   |   |   |   |
| Back-drill everything but the slot hole, same artwork | 16 | A | 85 | 12.4 | 3 | 1 | 1 | 0 | 0.8956 | 13.1778 | -1.1778 | FAIL |
| Switch to laminate B, same artwork, no back-drill | 16 | B | 85 | 12.4 | 0 | 4 | 1 | 0 | 0.6052 | 13.4578 | -1.4578 | FAIL |
| Laminate B and back-drill except the slot hole, angled | 16 | B | 85 | 12.4 | 3 | 1 | 1 | 0.0798 | 0.6052 | 9.5784 | 2.4216 | PASS |
| New artwork, all on L12, laminate A, angled | 16 | A | 85 | 12.4 | 4 | 0 | 1 | 0.0798 | 0.8956 | 11.8865 | 0.1135 | MARGINAL |
| SX-8 J9 at 16 GT/s x16 |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended: L12, A, angled, 11.0 in | 16 | A | 85 | 11 | 4 | 0 | 1 | 0.0798 | 0.8956 | 10.632 | 1.368 | PASS |
| Same but left square to the weave, worst case | 16 | A | 85 | 11 | 4 | 0 | 1 | 2.0073 | 0.8956 | 12.0421 | -0.0421 | FAIL |
| If placement cannot get under 11.0 in: B at 12.4 in | 16 | B | 85 | 12.4 | 4 | 0 | 1 | 0.0798 | 0.6052 | 8.2843 | 3.7157 | PASS |
| SX-8 at 32 GT/s |   |   |   |   |   |   |   |   |   |   |   |   |
| J9 on A at rev F length, L12, angled | 32 | A | 85 | 12.4 | 4 | 0 | 1 | 0.0798 | 1.5961 | 21.1717 | -9.6717 | FAIL |
| J9 on B at rev F length, L12, angled | 32 | B | 85 | 12.4 | 4 | 0 | 1 | 0.0798 | 1.0278 | 14.1238 | -2.6238 | FAIL |
| J9 on B at 8.5 in | 32 | B | 85 | 8.5 | 4 | 0 | 1 | 0.0798 | 1.0278 | 10.1098 | 1.3902 | PASS |
| J12 on A at 6.2 in | 32 | A | 85 | 6.2 | 4 | 0 | 1 | 0.0798 | 1.5961 | 11.2675 | 0.2325 | MARGINAL |
| J12 on B at 6.2 in | 32 | B | 85 | 6.2 | 4 | 0 | 1 | 0.0798 | 1.0278 | 7.7436 | 3.7564 | PASS |
| A retimer is the other way to reach 32 GT/s at 12.4 in. It splits the channel into two, each with its own full budget, so run each side as its own row once a part is chosen. The slot connector, clock and capacitor requirements still apply. Laminate B hot loss is an estimate. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks: capacitors, clock, bench log, data rate |   |   |   |   |   |
|---|---|---|---|---|---|
| 1. AC coupling capacitors |   |   |   |   |   |
| Part | Nominal (nF) | Tolerance | Lowest (nF) | Highest (nF) | Note |
| DC-20417, 0.1 uF X7R 0402, on rev F | 100 | 0.1 | 90 | 110 | 0.1 uF is the 2.5 / 5 GT/s value. Too small at 8 GT/s as well, though 212 boards work. Same 0402 pads, so a BOM change. |
| Replacement, 0.22 uF X7R 0402 | 220 | 0.1 | 198 | 242 | Check the maker's curve at 85 C: an 11 % drop from the 198 nF low end would touch the minimum. |
| Inside the range on Inputs? | 8 GT/s | 16 GT/s | 32 GT/s |   |   |
| DC-20417 | NO: too small | NO: too small | NO: too small |   |   |
| Replacement | PASS | PASS | PASS |   |   |
| 2. Reference clock at J9 (S/N 7714F-0198, 2026-08-13, worst of 12) |   |   |   |   |   |
| Filter | Measured (ps RMS) | Limit (ps RMS) | Result | Note |   |
| 8 GT/s | 0.38 | 1 | PASS |   |   |
| 16 GT/s | 0.33 | 0.5 | PASS |   |   |
| 32 GT/s | 0.21 | 0.15 | NO: over limit | Fails Gen5. The generator dates from rev A and has to change for 32 GT/s. |   |
| 3. What the August 10-12 bench log proves |   |   |   |   |   |
| Quantity | Value | Note |   |   |   |
| Rate (GT/s) | 16 | J12, x8, not J9 |   |   |   |
| Lanes | 8 |   |   |   |   |
| Hours | 48 |   |   |   |   |
| Corrected errors | 9 | The log shows 9, so not error-free. The link corrected them, which is why there were no drops. |   |   |   |
| Bits carried, one direction | 22118400000000000 |   |   |   |   |
| Errors per bit, one direction | 0 | Far under the 1E-12 the standard allows. The link as tested was healthy. |   |   |   |
| Board temperature in the test (C) | 32 | fio reads: the payload went card to module, over the L12 receive pairs, the best ones on the board. |   |   |   |
| Hottest board in the field (C) | 83 | Stuttgart AR, 2025-08-19, beside J9 |   |   |   |
| Etch loss change, test to 85 C, at 8 GHz | 0.1388 | More loss hot than in the test |   |   |   |
| J9 longest pair / J12 longest pair | 2 | J9 is twice the length and was not run |   |   |   |
| 4. Can the link carry the SX-8 cameras? |   |   |   |   |   |
| Needed into J9 (GB/s) | 17 |   |   |   |   |
| Payload per packet (bytes) | 256 | ASSUMPTION. 128 is the other common setting. Try it. |   |   |   |
| Overhead per packet (bytes) | 24 | Header, framing and CRC, 64-bit address |   |   |   |
| Link | Raw after 128b/130b (GB/s) | Usable (GB/s) | Carries it? | Load | Note |
| 8 GT/s x16 (J9 today) | 15.7538 | 14.4035 | NO | 1.1803 | Enough for 7 GB/s, not for 17 |
| 16 GT/s x8 | 15.7538 | 14.4035 | NO | 1.1803 | If the new card is only x8, 16 GT/s is not enough |
| 16 GT/s x16 | 31.5077 | 28.807 | PASS | 0.5901 | Recommended for J9 |
| 32 GT/s x8 | 31.5077 | 28.807 | PASS | 0.5901 | Needed only if the card is x8 |
| 32 GT/s x16 | 63.0154 | 57.6141 | PASS | 0.2951 |   |
| 8 GT/s x8 (J12 as it stays) | 7.8769 | 7.2018 | NO | 2.3605 | Cameras cannot come in here at 17 GB/s |
| 8 GT/s x8 (J12) plus all 8 PCH lanes | 15.7538 | 14.4035 | NO | 1.1803 | Even together, short. So where does the camera data enter? |

**Sheet: Next board**

| Next board: paste the pair report here |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as RevF pairs, empty, for 96 pairs. Paste values into columns A to I, fill J and K. Set laminate, temperature and weave at left. Change the stack-up on Inputs if it differs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Laminate | A | A = Tg 170 mid-loss, B = low-loss |   |   |   |   |   |   |   |   |   | Per rate | 8 GT/s | 16 GT/s | 32 GT/s |
| Board temp (C) | 85 | 85 = qualification limit. Type 31 to see the Aug 10-12 bench. |   |   |   |   |   |   |   |   |   | Etch dB/in | 0.5128 | 0.8956 | 1.5961 |
| Run to weave | angled | square or angled (10 deg). Sets the weave allowance. |   |   |   |   |   |   |   |   |   | Clean via dB | 0.089 | 0.1444 | 0.2672 |
| Weave (ps/in) | 0.0798 |   |   |   |   |   |   |   |   |   |   | Stub adds dB | 0.3414 | 1.294 | 17.7537 |
|   |   |   |   |   |   |   |   |   |   |   |   | Carrier share | 11 | 12 | 11.5 |
|   |   |   |   |   |   |   |   |   |   |   |   | Nyquist GHz | 4 | 8 | 16 |
| From layout (paste here) |   |   |   |   |   |   |   |   |   |   | Vias |   | 8 GT/s (dB) |   |   |
| Pair | Slot | Lane | Dir | Layer | Etch (in) | Serpen-tine (in) | P/N mis-match (mil) | Vias per side | Back-drilled | AC cap? | Stub (mil) | Stub vias | Loss | Margin | Weave adds |

… (more columns in the original file)

**Sheet: VNA calc**

| VNA calc: one row per frequency, built live from the Raw sheets |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Differential insertion loss Sdd21 = 0.5 x (S(Pf,Pn) - S(Pf,Nn) - S(Nf,Pn) + S(Nf,Nn)). Port numbers in blue come from each file header; Wednesday (B strips) was cabled in a different order from Tuesday. Skew = P delay minus N delay, from the phase of S(Pf,Pn) against S(Nf,Nn). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Port: P near |   | 1 |   |   |   | 1 |   |   |   | 1 |   |   |   | 1 |   |
| Port: N near |   | 2 |   |   |   | 2 |   |   |   | 2 |   |   |   | 2 |   |
| Port: P far |   | 3 |   |   |   | 3 |   |   |   | 3 |   |   |   | 3 |   |
| Port: N far |   | 4 |   |   |   | 4 |   |   |   | 4 |   |   |   | 4 |   |
|   |   | A1: A, 2 in, 23 C, back-drilled |   |   |   | A2: A, 7 in, 23 C, back-drilled |   |   |   | A1h: A, 2 in, 85 C, back-drilled |   |   |   | A2h: A, 7 in, 85 C, back-drilled |   |
| GHz | Point | Re Sdd21 | Im Sdd21 | Sdd21 dB | P-N skew ps | Re Sdd21 | Im Sdd21 | Sdd21 dB | P-N skew ps | Re Sdd21 | Im Sdd21 | Sdd21 dB | P-N skew ps | Re Sdd21 | Im Sdd21 |
| 0.05 | 0 | 0.9813 | -0.1542 | -0.0577 | -3.5901 | 0.8822 | -0.4249 | -0.183 | 5.6441 | 0.9798 | -0.1558 | -0.0692 | -0.4731 | 0.8782 | -0.4273 |
| 0.1 | 1 | 0.9415 | -0.301 | -0.1009 | 1.2398 | 0.6107 | -0.7457 | -0.3198 | 0.4978 | 0.9412 | -0.3031 | -0.0975 | 0.2108 | 0.6053 | -0.7469 |
| 0.15 | 2 | 0.882 | -0.4396 | -0.1271 | 3.0282 | 0.2428 | -0.9209 | -0.4236 | 1.403 | 0.8807 | -0.4401 | -0.1353 | -0.4938 | 0.2347 | -0.9178 |
| 0.2 | 3 | 0.803 | -0.5665 | -0.1516 | 0.6479 | -0.1572 | -0.9296 | -0.5117 | 0.3807 | 0.8003 | -0.5667 | -0.17 | 0.7131 | -0.163 | -0.9218 |
| 0.25 | 4 | 0.7045 | -0.6778 | -0.1966 | -0.9046 | -0.5211 | -0.7778 | -0.5727 | -0.3905 | 0.7027 | -0.6792 | -0.1998 | 2.4723 | -0.5245 | -0.7664 |
| 0.3 | 5 | 0.5931 | -0.7739 | -0.2195 | -0.4445 | -0.7916 | -0.4934 | -0.6047 | -0.4076 | 0.5892 | -0.775 | -0.233 | 0.7243 | -0.7904 | -0.4794 |
| 0.35 | 6 | 0.4688 | -0.8512 | -0.2491 | -0.0657 | -0.9222 | -0.1199 | -0.6303 | 1.5431 | 0.4646 | -0.8509 | -0.2692 | 0.5292 | -0.9166 | -0.1071 |
| 0.4 | 7 | 0.3355 | -0.9078 | -0.2842 | 0.2185 | -0.8839 | 0.2743 | -0.6721 | 0.3455 | 0.3302 | -0.9059 | -0.3163 | -0.0824 | -0.8735 | 0.2826 |
| 0.45 | 8 | 0.194 | -0.945 | -0.3119 | -0.0843 | -0.6869 | 0.6129 | -0.7187 | 0.7443 | 0.1904 | -0.9422 | -0.3429 | 0.5633 | -0.67 | 0.616 |
| 0.5 | 9 | 0.0529 | -0.9589 | -0.351 | 1.1513 | -0.3666 | 0.8338 | -0.8113 | 0.2196 | 0.0478 | -0.9563 | -0.3768 | 0.2118 | -0.3512 | 0.8296 |
| 0.55 | 10 | -0.0898 | -0.9537 | -0.3733 | 0.0512 | 0.0086 | 0.9021 | -0.894 | -0.0769 | -0.0938 | -0.9499 | -0.4045 | -0.27 | 0.0231 | 0.8922 |
| 0.6 | 11 | -0.2298 | -0.9277 | -0.3936 | 0.1728 | 0.373 | 0.8131 | -0.9673 | 0.5911 | -0.2322 | -0.9238 | -0.4223 | -0.1128 | 0.3818 | 0.7959 |
| 0.65 | 12 | -0.3628 | -0.8818 | -0.4134 | 0.0285 | 0.6698 | 0.5886 | -0.996 | 0.5121 | -0.3666 | -0.8766 | -0.4437 | 0.2929 | 0.6699 | 0.5682 |
| 0.7 | 13 | -0.4894 | -0.8154 | -0.4363 | 0.4315 | 0.8502 | 0.2615 | -1.0172 | 0.4552 | -0.4902 | -0.8101 | -0.4742 | -0.1216 | 0.8436 | 0.2438 |
| 0.75 | 14 | -0.6024 | -0.7337 | -0.4522 | 0.4612 | 0.8822 | -0.1122 | -1.0186 | 0.3209 | -0.6033 | -0.7277 | -0.4891 | 0.0632 | 0.8655 | -0.1256 |
| 0.8 | 15 | -0.7018 | -0.6363 | -0.4698 | 0.1522 | 0.7528 | -0.4662 | -1.0566 | 0.82 | -0.7028 | -0.6287 | -0.5096 | -0.2641 | 0.7322 | -0.4726 |
| 0.85 | 16 | -0.7877 | -0.5242 | -0.4805 | 0.1552 | 0.4901 | -0.7306 | -1.1128 | 0.5598 | -0.7879 | -0.5183 | -0.5093 | 0.4169 | 0.4671 | -0.728 |
| 0.9 | 17 | -0.8566 | -0.4024 | -0.4781 | 0.0395 | 0.1428 | -0.8604 | -1.1875 | 0.0232 | -0.8537 | -0.3954 | -0.5295 | 0.053 | 0.1233 | -0.8493 |
| 0.95 | 18 | -0.9052 | -0.2708 | -0.4928 | -0.0126 | -0.2201 | -0.8366 | -1.2588 | 0.9388 | -0.9027 | -0.2636 | -0.5339 | 0.0987 | -0.2336 | -0.8165 |
| 1 | 19 | -0.9353 | -0.1323 | -0.4952 | 0.1369 | -0.5378 | -0.6694 | -1.3232 | 0.6759 | -0.9311 | -0.1261 | -0.5412 | 0.2821 | -0.5428 | -0.6457 |
| 1.05 | 20 | -0.9437 | 0.0061 | -0.5033 | -0.0777 | -0.7617 | -0.3906 | -1.3507 | 0.9877 | -0.9394 | 0.0137 | -0.5422 | -0.0152 | -0.7551 | -0.3673 |
| 1.1 | 21 | -0.9332 | 0.1474 | -0.4933 | 0.1929 | -0.8539 | -0.0465 | -1.3587 | 0.627 | -0.9259 | 0.1527 | -0.5522 | -0.1187 | -0.8381 | -0.0253 |
| 1.15 | 22 | -0.9005 | 0.2855 | -0.4943 | 0.2153 | -0.7962 | 0.3088 | -1.371 | 0.7181 | -0.8922 | 0.2897 | -0.5551 | 0.0797 | -0.7711 | 0.3214 |
| 1.2 | 23 | -0.8477 | 0.4162 | -0.4976 | 0.0486 | -0.5955 | 0.6089 | -1.3945 | 0.7417 | -0.8383 | 0.4193 | -0.5626 | 0.3146 | -0.5681 | 0.6093 |
| 1.25 | 24 | -0.7757 | 0.5362 | -0.5096 | 0.0292 | -0.2897 | 0.7959 | -1.4425 | 0.2018 | -0.7666 | 0.5397 | -0.5606 | 0.0539 | -0.264 | 0.7856 |
| 1.3 | 25 | -0.6853 | 0.647 | -0.5146 | 0.3935 | 0.0633 | 0.8376 | -1.5149 | 0.3587 | -0.676 | 0.6485 | -0.5677 | 0.5301 | 0.0821 | 0.8172 |
| 1.35 | 26 | -0.5806 | 0.7408 | -0.5261 | 0.1342 | 0.3978 | 0.7328 | -1.5789 | 0.2051 | -0.5707 | 0.7401 | -0.5875 | 0.1687 | 0.4063 | 0.7049 |
| 1.4 | 27 | -0.4615 | 0.8182 | -0.5432 | 0.4107 | 0.6566 | 0.5023 | -1.6535 | 0.7149 | -0.4516 | 0.8154 | -0.6105 | 0.2728 | 0.6533 | 0.4745 |
| 1.45 | 28 | -0.3329 | 0.877 | -0.5555 | -0.0047 | 0.8014 | 0.1911 | -1.6831 | 0.4761 | -0.3252 | 0.8728 | -0.6172 | 0.3154 | 0.7869 | 0.1677 |
| 1.5 | 29 | -0.1976 | 0.915 | -0.5739 | 0.3451 | 0.8104 | -0.1511 | -1.6775 | 0.3444 | -0.1887 | 0.9096 | -0.6397 | 0.2343 | 0.7846 | -0.1676 |
| 1.55 | 30 | -0.0567 | 0.932 | -0.5957 | 0.1598 | 0.6754 | -0.4688 | -1.7004 | 0.4662 | -0.0509 | 0.9256 | -0.6581 | 0.1754 | 0.6447 | -0.4738 |
| 1.6 | 31 | 0.0818 | 0.9272 | -0.6229 | 0.2495 | 0.4212 | -0.7051 | -1.7103 | 0.6527 | 0.0892 | 0.9196 | -0.6877 | 0.3125 | 0.3917 | -0.6968 |
| 1.65 | 32 | 0.2188 | 0.9024 | -0.6442 | 0.2293 | 0.0931 | -0.8115 | -1.7572 | 0.4918 | 0.2238 | 0.8936 | -0.7126 | 0.3514 | 0.0686 | -0.7913 |
| 1.7 | 33 | 0.3502 | 0.8576 | -0.6644 | 0.1625 | -0.2477 | -0.7725 | -1.8174 | 0.6337 | 0.3531 | 0.8485 | -0.7338 | 0.1704 | -0.2618 | -0.7426 |
| 1.75 | 34 | 0.4715 | 0.7932 | -0.6979 | 0.0897 | -0.5385 | -0.5985 | -1.8827 | 0.4697 | 0.473 | 0.7839 | -0.7665 | 0.2023 | -0.5374 | -0.5665 |
| 1.8 | 35 | 0.5813 | 0.7138 | -0.7188 | 0.1537 | -0.7301 | -0.3255 | -1.9447 | 0.3988 | 0.5828 | 0.7026 | -0.7919 | 0.3802 | -0.7172 | -0.296 |
| 1.85 | 36 | 0.6792 | 0.6165 | -0.7505 | 0.0775 | -0.7962 | -0.0017 | -1.9799 | 0.6382 | 0.6788 | 0.6067 | -0.8156 | 0.2317 | -0.7722 | 0.0204 |
| 1.9 | 37 | 0.7611 | 0.5087 | -0.7674 | 0.259 | -0.726 | 0.3211 | -2.0058 | 0.5883 | 0.7569 | 0.4986 | -0.8539 | 0.2846 | -0.6944 | 0.3334 |
| 1.95 | 38 | 0.8247 | 0.3913 | -0.7922 | 0.1449 | -0.5288 | 0.5899 | -2.023 | 0.5238 | 0.821 | 0.3797 | -0.8714 | 0.0688 | -0.4961 | 0.5877 |
| 2 | 39 | 0.8703 | 0.2642 | -0.8236 | 0.1834 | -0.241 | 0.7554 | -2.016 | 0.5097 | 0.8669 | 0.2548 | -0.881 | 0.4339 | -0.2103 | 0.7366 |
| 2.05 | 40 | 0.8986 | 0.1327 | -0.8354 | 0.0877 | 0.0918 | 0.7832 | -2.0632 | 0.7772 | 0.8919 | 0.1245 | -0.9104 | 0.2869 | 0.1114 | 0.7545 |
| 2.1 | 41 | 0.9063 | 0.0002 | -0.8544 | 0.275 | 0.4039 | 0.6715 | -2.118 | 0.4291 | 0.8975 | -0.0075 | -0.9392 | 0.2369 | 0.4096 | 0.6364 |
| 2.15 | 42 | 0.8967 | -0.1328 | -0.8526 | 0.1676 | 0.6376 | 0.4444 | -2.1892 | 0.6144 | 0.887 | -0.1399 | -0.9346 | 0.19 | 0.6298 | 0.4091 |
| 2.2 | 43 | 0.8654 | -0.2643 | -0.868 | 0.3924 | 0.7585 | 0.1459 | -2.2431 | 0.676 | 0.8554 | -0.2683 | -0.9495 | 0.1528 | 0.7354 | 0.1178 |
| 2.25 | 44 | 0.8184 | -0.3874 | -0.8626 | 0.3027 | 0.7488 | -0.1742 | -2.2835 | 0.4735 | 0.8064 | -0.3903 | -0.9548 | 0.1299 | 0.7171 | -0.1891 |
| 2.3 | 45 | 0.7524 | -0.5023 | -0.8702 | 0.0404 | 0.6111 | -0.4635 | -2.3039 | 0.5403 | 0.7396 | -0.5043 | -0.9618 | 0.3603 | 0.5764 | -0.4654 |
| 2.35 | 46 | 0.6691 | -0.6089 | -0.8705 | 0.1815 | 0.3702 | -0.6711 | -2.31 | 0.4855 | 0.656 | -0.6073 | -0.9736 | 0.2455 | 0.3355 | -0.659 |
| 2.4 | 47 | 0.5719 | -0.7005 | -0.8736 | 0.2038 | 0.0606 | -0.763 | -2.3228 | 0.6941 | 0.5594 | -0.6981 | -0.968 | 0.2116 | 0.0349 | -0.7363 |
| 2.45 | 48 | 0.4627 | -0.7778 | -0.8672 | 0.3438 | -0.2569 | -0.7185 | -2.3493 | 0.5672 | 0.4505 | -0.7735 | -0.9626 | 0.182 | -0.2704 | -0.6823 |
| 2.5 | 49 | 0.3412 | -0.8371 | -0.8774 | 0.15 | -0.5256 | -0.5454 | -2.4135 | 0.4609 | 0.3307 | -0.8313 | -0.9668 | 0.2231 | -0.5234 | -0.5071 |
| 2.55 | 50 | 0.213 | -0.8793 | -0.8695 | 0.2665 | -0.6988 | -0.2796 | -2.4683 | 0.5551 | 0.2026 | -0.871 | -0.9707 | 0.2093 | -0.6797 | -0.2479 |
| 2.6 | 51 | 0.0801 | -0.9012 | -0.8691 | 0.2418 | -0.7465 | 0.028 | -2.5327 | 0.6393 | 0.0704 | -0.8919 | -0.9665 | 0.2919 | -0.7162 | 0.0503 |

… (478 more rows and more columns in the original file)

**Sheet: Raw A1**

| ! CPN-31 coupon panel, strip A1, 2.000 in, L3, launches back-drilled, 23 C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ! 2026-07-28 10:14   operator S. OBrien |   |   |   |   |   |   |   |   |
| ! IFBW 1 kHz, avg 4, SOLT cal at cable ends, no fixture removal |   |   |   |   |   |   |   |   |
| ! Port 1 = P near, Port 2 = N near, Port 3 = P far, Port 4 = N far |   |   |   |   |   |   |   |   |
| # GHz S RI R 50 |   |   |   |   |   |   |   |   |
| 0.05 | 0.002 | -0.01 | 0.0012 | 0.0066 | 0.9821 | -0.1527 | 0.0003 | 0.0008 |
|   | 0.0011 | 0.0066 | 0.0022 | -0.0098 | 0.0002 | 0.0008 | 0.982 | -0.1542 |
|   | 0.982 | -0.1528 | 0.0002 | 0.0009 | 0.0019 | -0.0099 | 0.0009 | 0.0067 |
|   | 0.0004 | 0.0008 | 0.9813 | -0.1538 | 0.0011 | 0.0067 | 0.0021 | -0.0098 |
| 0.1 | -0.0017 | -0.0209 | 0.0042 | 0.0126 | 0.9429 | -0.2992 | 0.0008 | 0.0014 |
|   | 0.0042 | 0.0125 | -0.0016 | -0.0209 | 0.0008 | 0.0014 | 0.9443 | -0.3001 |
|   | 0.9411 | -0.2996 | 0.0008 | 0.0013 | -0.0019 | -0.0211 | 0.0042 | 0.0126 |
|   | 0.001 | 0.0014 | 0.9437 | -0.2996 | 0.0041 | 0.0127 | -0.0018 | -0.0208 |
| 0.15 | -0.0093 | -0.0305 | 0.0089 | 0.0174 | 0.8845 | -0.4386 | 0.0016 | 0.0016 |
|   | 0.0089 | 0.0175 | -0.0091 | -0.0303 | 0.0017 | 0.0018 | 0.8844 | -0.4375 |
|   | 0.8825 | -0.4388 | 0.0017 | 0.0018 | -0.0092 | -0.0304 | 0.0089 | 0.0175 |
|   | 0.0017 | 0.0019 | 0.8849 | -0.4368 | 0.0089 | 0.0175 | -0.0092 | -0.0304 |
| 0.2 | -0.0196 | -0.0373 | 0.0149 | 0.0209 | 0.806 | -0.5641 | 0.0026 | 0.0016 |
|   | 0.0149 | 0.0209 | -0.0193 | -0.0373 | 0.0029 | 0.0015 | 0.8053 | -0.5629 |
|   | 0.8056 | -0.5654 | 0.0027 | 0.0016 | -0.0195 | -0.0375 | 0.015 | 0.021 |
|   | 0.0026 | 0.0015 | 0.8056 | -0.5645 | 0.0148 | 0.0208 | -0.0194 | -0.0372 |
| 0.25 | -0.0315 | -0.0415 | 0.0218 | 0.0226 | 0.7086 | -0.678 | 0.0037 | 0.0011 |
|   | 0.0217 | 0.0224 | -0.0313 | -0.0413 | 0.0037 | 0.0011 | 0.7093 | -0.6766 |
|   | 0.7089 | -0.6765 | 0.0037 | 0.0011 | -0.0315 | -0.0414 | 0.0217 | 0.0224 |
|   | 0.0037 | 0.001 | 0.7074 | -0.677 | 0.0218 | 0.0224 | -0.0314 | -0.0412 |
| 0.3 | -0.0445 | -0.042 | 0.0291 | 0.022 | 0.5968 | -0.7723 | 0.0046 | 0.0001 |
|   | 0.029 | 0.022 | -0.0443 | -0.0418 | 0.0045 | 0.0002 | 0.5977 | -0.7734 |
|   | 0.598 | -0.7738 | 0.0044 | 0.0002 | -0.0447 | -0.0418 | 0.0291 | 0.0222 |
|   | 0.0044 | 0.0002 | 0.597 | -0.7737 | 0.029 | 0.022 | -0.0443 | -0.0415 |
| 0.35 | -0.0574 | -0.0387 | 0.0361 | 0.0197 | 0.4733 | -0.8504 | 0.005 | -0.001 |
|   | 0.0361 | 0.0197 | -0.0571 | -0.0386 | 0.0049 | -0.0011 | 0.4745 | -0.8518 |
|   | 0.474 | -0.8527 | 0.0048 | -0.0009 | -0.0575 | -0.0389 | 0.0361 | 0.0195 |
|   | 0.0048 | -0.0011 | 0.4732 | -0.8517 | 0.0361 | 0.0198 | -0.0573 | -0.0386 |
| 0.4 | -0.0697 | -0.0323 | 0.0426 | 0.0155 | 0.3398 | -0.9103 | 0.005 | -0.0024 |
|   | 0.0424 | 0.0155 | -0.0693 | -0.0322 | 0.0049 | -0.0026 | 0.3405 | -0.9108 |
|   | 0.3405 | -0.9114 | 0.0049 | -0.0024 | -0.0693 | -0.0321 | 0.0427 | 0.0155 |
|   | 0.0049 | -0.0025 | 0.3403 | -0.9092 | 0.0425 | 0.0154 | -0.0693 | -0.0322 |
| 0.45 | -0.0797 | -0.0227 | 0.0478 | 0.0098 | 0.1991 | -0.9479 | 0.0045 | -0.0038 |
|   | 0.0478 | 0.0099 | -0.0793 | -0.0227 | 0.0044 | -0.0039 | 0.1992 | -0.9475 |
|   | 0.1984 | -0.9481 | 0.0045 | -0.0039 | -0.0798 | -0.0228 | 0.0478 | 0.0098 |
|   | 0.0044 | -0.0038 | 0.1985 | -0.9497 | 0.0477 | 0.0097 | -0.0793 | -0.0228 |
| 0.5 | -0.0874 | -0.0109 | 0.0518 | 0.0028 | 0.0555 | -0.9644 | 0.0037 | -0.005 |
|   | 0.0518 | 0.0029 | -0.0868 | -0.0108 | 0.0036 | -0.0051 | 0.0565 | -0.9643 |
|   | 0.0548 | -0.9636 | 0.0036 | -0.0052 | -0.0874 | -0.0109 | 0.0519 | 0.0028 |
|   | 0.0037 | -0.0052 | 0.0584 | -0.9647 | 0.0515 | 0.0027 | -0.087 | -0.011 |
| 0.55 | -0.0922 | 0.0028 | 0.0539 | -0.005 | -0.0871 | -0.9593 | 0.0023 | -0.006 |
|   | 0.0539 | -0.0051 | -0.0916 | 0.0024 | 0.0022 | -0.0061 | -0.0874 | -0.96 |
|   | -0.0876 | -0.9594 | 0.0023 | -0.0059 | -0.0922 | 0.0028 | 0.0541 | -0.005 |
|   | 0.0023 | -0.0061 | -0.0875 | -0.96 | 0.054 | -0.0049 | -0.0918 | 0.0026 |
| 0.6 | -0.0935 | 0.0171 | 0.0541 | -0.0132 | -0.2305 | -0.9341 | 0.0008 | -0.0067 |
|   | 0.0541 | -0.0131 | -0.0931 | 0.0168 | 0.0009 | -0.0067 | -0.2274 | -0.9368 |
|   | -0.2292 | -0.9346 | 0.0008 | -0.0067 | -0.0934 | 0.017 | 0.0543 | -0.0132 |
|   | 0.001 | -0.0067 | -0.2285 | -0.9342 | 0.0542 | -0.0131 | -0.0929 | 0.0169 |
| 0.65 | -0.0914 | 0.0314 | 0.0527 | -0.0212 | -0.3644 | -0.8875 | -0.0008 | -0.0067 |
|   | 0.0527 | -0.0213 | -0.0909 | 0.031 | -0.0008 | -0.0068 | -0.3629 | -0.8871 |
|   | -0.3639 | -0.8892 | -0.0008 | -0.0067 | -0.0912 | 0.0315 | 0.0528 | -0.0213 |
|   | -0.0007 | -0.0068 | -0.3632 | -0.8878 | 0.0527 | -0.0215 | -0.091 | 0.0312 |
| 0.7 | -0.0859 | 0.0451 | 0.0493 | -0.029 | -0.492 | -0.822 | -0.0023 | -0.0064 |
|   | 0.0494 | -0.029 | -0.0854 | 0.0447 | -0.0024 | -0.0063 | -0.4906 | -0.8211 |
|   | -0.4922 | -0.8208 | -0.0022 | -0.0065 | -0.086 | 0.0449 | 0.0494 | -0.0287 |

… (2,065 more rows in the original file)

**Sheet: Raw A2**

| ! CPN-31 coupon panel, strip A2, 7.000 in, L3, launches back-drilled, 23 C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ! 2026-07-28 10:31   operator S. OBrien |   |   |   |   |   |   |   |   |
| ! IFBW 1 kHz, avg 4, SOLT cal at cable ends, no fixture removal |   |   |   |   |   |   |   |   |
| ! Port 1 = P near, Port 2 = N near, Port 3 = P far, Port 4 = N far |   |   |   |   |   |   |   |   |
| # GHz S RI R 50 |   |   |   |   |   |   |   |   |
| 0.05 | -0.0022 | -0.033 | 0.0099 | 0.0204 | 0.8843 | -0.422 | 0.0022 | 0.0021 |
|   | 0.01 | 0.0203 | -0.0023 | -0.0327 | 0.0021 | 0.0021 | 0.8858 | -0.4214 |
|   | 0.8843 | -0.4237 | 0.0019 | 0.0021 | -0.0023 | -0.033 | 0.0098 | 0.0204 |
|   | 0.0021 | 0.0022 | 0.8841 | -0.4217 | 0.0098 | 0.0205 | -0.0022 | -0.0327 |
| 0.1 | -0.0379 | -0.0505 | 0.0317 | 0.026 | 0.6176 | -0.7459 | 0.0056 | 0.0003 |
|   | 0.0318 | 0.0259 | -0.0377 | -0.0504 | 0.0055 | 0.0004 | 0.6176 | -0.7461 |
|   | 0.6163 | -0.7454 | 0.0057 | 0.0004 | -0.0381 | -0.0506 | 0.0317 | 0.0258 |
|   | 0.0055 | 0.0004 | 0.6164 | -0.7451 | 0.0319 | 0.026 | -0.0377 | -0.0504 |
| 0.15 | -0.0752 | -0.0358 | 0.0509 | 0.0136 | 0.2465 | -0.9255 | 0.0056 | -0.0043 |
|   | 0.0508 | 0.0137 | -0.075 | -0.0359 | 0.0056 | -0.0041 | 0.2476 | -0.9248 |
|   | 0.2477 | -0.9251 | 0.0057 | -0.0042 | -0.075 | -0.0359 | 0.0505 | 0.0137 |
|   | 0.0055 | -0.0043 | 0.2491 | -0.9253 | 0.0506 | 0.0137 | -0.0748 | -0.036 |
| 0.2 | -0.0902 | 0.0001 | 0.0556 | -0.0084 | -0.1557 | -0.9368 | 0.0016 | -0.0073 |
|   | 0.0557 | -0.0081 | -0.0898 | 0.0001 | 0.0016 | -0.0071 | -0.1548 | -0.937 |
|   | -0.1559 | -0.9379 | 0.0015 | -0.0073 | -0.09 | 0.0002 | 0.0556 | -0.0083 |
|   | 0.0018 | -0.0073 | -0.1551 | -0.9359 | 0.0556 | -0.0081 | -0.0898 | 0 |
| 0.25 | -0.0758 | 0.0347 | 0.044 | -0.027 | -0.523 | -0.7826 | -0.0027 | -0.0062 |
|   | 0.044 | -0.0271 | -0.0754 | 0.0343 | -0.0029 | -0.0061 | -0.5233 | -0.7839 |
|   | -0.5231 | -0.7834 | -0.0028 | -0.0062 | -0.0757 | 0.0345 | 0.044 | -0.027 |
|   | -0.0029 | -0.0062 | -0.5247 | -0.7846 | 0.044 | -0.027 | -0.0754 | 0.0343 |
| 0.3 | -0.0427 | 0.0469 | 0.0234 | -0.0319 | -0.7968 | -0.4961 | -0.0045 | -0.003 |
|   | 0.0237 | -0.0321 | -0.0426 | 0.0467 | -0.0044 | -0.003 | -0.7961 | -0.4964 |
|   | -0.7964 | -0.4972 | -0.0043 | -0.003 | -0.0428 | 0.047 | 0.0234 | -0.032 |
|   | -0.0044 | -0.0032 | -0.7955 | -0.4958 | 0.0235 | -0.032 | -0.0428 | 0.0467 |
| 0.35 | -0.0134 | 0.0315 | 0.0064 | -0.0211 | -0.9256 | -0.1207 | -0.0037 | -0.0015 |
|   | 0.0066 | -0.0212 | -0.0133 | 0.0313 | -0.0036 | -0.0014 | -0.9265 | -0.1233 |
|   | -0.9267 | -0.1198 | -0.0037 | -0.0014 | -0.0134 | 0.0316 | 0.0065 | -0.021 |
|   | -0.0036 | -0.0013 | -0.925 | -0.1228 | 0.0064 | -0.0212 | -0.0133 | 0.0313 |
| 0.4 | -0.0068 | -0 | 0.0034 | -0.002 | -0.8892 | 0.2728 | -0.0037 | -0.0017 |
|   | 0.0035 | -0.0019 | -0.0066 | 0.0002 | -0.0037 | -0.0017 | -0.8886 | 0.2724 |
|   | -0.8875 | 0.2729 | -0.0038 | -0.0017 | -0.0066 | 0.0001 | 0.0037 | -0.0018 |
|   | -0.0038 | -0.0017 | -0.888 | 0.2723 | 0.0036 | -0.002 | -0.0066 | 0 |
| 0.45 | -0.0267 | -0.0249 | 0.0161 | 0.0125 | -0.6912 | 0.612 | -0.0058 | -0.0009 |
|   | 0.0161 | 0.0124 | -0.0267 | -0.0251 | -0.0057 | -0.0009 | -0.6906 | 0.6124 |
|   | -0.6926 | 0.6132 | -0.0057 | -0.0008 | -0.0268 | -0.0252 | 0.0162 | 0.0126 |
|   | -0.0059 | -0.0009 | -0.6928 | 0.6108 | 0.0161 | 0.0124 | -0.0268 | -0.0249 |
| 0.5 | -0.0599 | -0.0262 | 0.0357 | 0.0124 | -0.373 | 0.8361 | -0.0073 | 0.0027 |
|   | 0.0358 | 0.0125 | -0.0597 | -0.0264 | -0.0072 | 0.0028 | -0.3766 | 0.8358 |
|   | -0.3732 | 0.8361 | -0.0073 | 0.0028 | -0.0599 | -0.0263 | 0.0356 | 0.0126 |
|   | -0.0072 | 0.0028 | -0.3744 | 0.8372 | 0.0357 | 0.0125 | -0.0596 | -0.0264 |
| 0.55 | -0.0843 | -0.0025 | 0.0495 | -0.0019 | 0.003 | 0.9091 | -0.0051 | 0.0073 |
|   | 0.0494 | -0.0019 | -0.0842 | -0.0027 | -0.005 | 0.0073 | 0.002 | 0.9102 |
|   | 0.0034 | 0.91 | -0.0051 | 0.0072 | -0.0844 | -0.0026 | 0.0495 | -0.0021 |
|   | -0.0051 | 0.0073 | 0.0036 | 0.9088 | 0.0495 | -0.002 | -0.0842 | -0.0026 |
| 0.6 | -0.0851 | 0.0323 | 0.0491 | -0.0223 | 0.3732 | 0.8215 | 0.0002 | 0.0089 |
|   | 0.0491 | -0.0223 | -0.0847 | 0.032 | 0 | 0.0089 | 0.3726 | 0.8232 |
|   | 0.3742 | 0.8221 | -0 | 0.0089 | -0.0852 | 0.0325 | 0.0493 | -0.0223 |
|   | -0 | 0.0088 | 0.3718 | 0.8218 | 0.0491 | -0.0222 | -0.085 | 0.0322 |
| 0.65 | -0.0619 | 0.0574 | 0.0352 | -0.0367 | 0.6759 | 0.5937 | 0.0045 | 0.0067 |
|   | 0.0353 | -0.0366 | -0.0615 | 0.0569 | 0.0045 | 0.0069 | 0.6723 | 0.595 |
|   | 0.675 | 0.5948 | 0.0045 | 0.0068 | -0.0617 | 0.0575 | 0.0351 | -0.0366 |
|   | 0.0044 | 0.0069 | 0.6735 | 0.5961 | 0.0352 | -0.0366 | -0.0615 | 0.057 |
| 0.7 | -0.0286 | 0.0587 | 0.0159 | -0.0375 | 0.8567 | 0.2631 | 0.0058 | 0.0033 |
|   | 0.0157 | -0.0375 | -0.0288 | 0.0585 | 0.0059 | 0.0031 | 0.8562 | 0.2657 |
|   | 0.8556 | 0.2636 | 0.0058 | 0.0032 | -0.0286 | 0.0586 | 0.0158 | -0.0373 |

… (2,065 more rows in the original file)

… (5 more sheets in the original file: Raw A1h, Raw A2h, Raw A3, Raw B1, Raw B2)
