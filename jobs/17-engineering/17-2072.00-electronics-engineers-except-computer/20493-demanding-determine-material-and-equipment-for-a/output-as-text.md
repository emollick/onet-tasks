# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R8\_Tres\_Alamos\_memo.docx

[Open the file](output/R8_Tres_Alamos_memo.docx) · Word document, 40 KB

**Tres Alamos R8 build: what we need, and what needs your approval**

**To:** Kathryn Smith **From:** Brandon Estrada **For:** Monday 20 April 2026, with Opal Myers **PO:** TA-26-0311

We can have all 24 receivers ready on Friday 26 June, with **one working day to spare**. It depends on three things: the op amps are ordered on Tuesday 21 April, we rent a second thermal chamber, and you approve the part changes below. Four of the spare boards follow in late August, which the PO allows. Opal can order from the workbook, tab "Orders 21 April".

#### What I need you to approve on Monday

1.  **A new ECO** for the part changes below, signed by you and Amy Fields before Old Pueblo starts on 11 or 12 May. Purchase orders can go on your word on Monday.

2.  **The bigger battery, BP-2, for all 54 packs**, with the deep battery door. Tell Susan Rivera: it is 21 mm deeper and, at 112 Wh, is over the 100 Wh line, so it ships as full Class 9 dangerous goods.

3.  **A second thermal chamber** (TCR-8, Copper State), rented for four weeks from 8 June.

4.  **Building 4 of the 52 analog boards without their ADC.** They are the four spares, finished by hand in August.

5.  **ATP-0087 changes**, with Amy: supply current limit from 190 to 235 mA, and the x64 gain check run through our 100:1 divider. Sergio should have these issued by 5 June.

#### What I decided on the short lines

The site decides most of these: 30 kohm electrodes, nights at -20 C, 14 hours on one pack, 50 Hz mains. The sums are in the workbook.

| **Part**          | **Suggested**           | **My call**                                           | **Why**                                                                                                                         |
|-------------------|-------------------------|-------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Op amp            | CA1171-2                | **No.** 250 of NV2827-2, Meridian                     | CA1171-2 is quiet on the bench but not at 30 kohm: about 1.8 µV of noise against our 0.50 limit. NV2827-2 gives 0.35            |
| ADC               | DS4132-C, or broker lot | **No to both.** 12 from Meridian, 10 from the factory | -C stops at 0 C. The broker has no certificate, which breaks PO condition 4. Our 38 plus 12 is exactly enough for the receivers |
| 22 nF cap         | X7R                     | **No.** C0G 2%, Halvorsen                             | X7R here is the fault ECO-0412 fixed                                                                                            |
| 10 µF pack cap    | X5R 0805                | **No.** X7R 50 V 1210, Pacific Rim                    | No proof the X5R keeps the 5 µF it must have at 16.8 V. Ours keeps about 6                                                      |
| Input TVS         | NV6S5                   | **No.** CALL65, Meridian                              | NV6S5 leaks enough to put 60 mV on the input. Limit is 1 mV                                                                     |
| 10.0k, TCXO, buck | 25 ppm, 0.28 ppm, -TR   | **Yes to all three**                                  | Error under 3 mV against 20 allowed; a better part; the same part on a bigger reel                                              |

**The op amp changes the battery.** NV2827-2 draws more, so a night takes 41 Wh instead of 33. At -20 C, BP-1 gives 46 Wh new but only 37 at the end of its rated life. After a year it would have almost nothing in hand. BP-2 still gives 56, and that is the figure I sized on, because nobody can change a pack in the night. BP-1H loses more in the cold and is no better than BP-1. Our 40 BP-1 stay in stores.

#### What else the order needs

- **50 Hz notch and Chilean cords.** The notch resistors are soldered in, so this has to be right before the kit goes. Chargers are the 100-240 V CH-2U.

- **Rev D tooling.** The BOM export still shows the Rev C analog board. We need new Rev D boards, stencils and a test probe plate. Our 61 Rev C boards cannot be used.

- **Less usable stock than the list shows.** Eight lots are too old for Old Pueblo, 14 DC/DC modules are on hold, and some parts are allocated. I counted none of these.

- **Test gear for two benches and two chambers.** A second scan box, one 16-way amplified GPS splitter, 5 coax, and 5 signal and 4 power harnesses built here.

- **No GPS repeater, calibrator or audio analyzer.** The splitter and the gear we own do the job. The repeater would also need a licence and would not reach inside a chamber.

- **Three calibrations run out before or during test:** the chamber (29 May), DMM-1 (12 June) and the leak tester (19 June). The meter and leak tester go out Tuesday.

#### Dates that matter

| **Date**     | **What**                                                                                         |
|--------------|--------------------------------------------------------------------------------------------------|
| Tue 21 April | All orders out, op amps first. They take 13 working days and cannot be expedited                 |
| Fri 24 April | Old Pueblo has our kit date in writing                                                           |
| Fri 8 May    | Op amps land at Old Pueblo and the kit is complete. **Monday 11 May is the last day that works** |
| Tue 2 June   | Boards back, and all of David's parts on the shelf, at the latest                                |
| Wed 10 June  | Bench testing starts, at the latest. First chamber load the next day                             |
| Tue 23 June  | All 24 start the final run. Battery packs arrive 3 June, needed by 18 June                       |
| Fri 26 June  | Ready to collect. Spares can follow up to 24 September                                           |

With only our own chamber, as Sergio assumed, we would finish on 2 July, four working days late.

#### What could still go wrong

- **A slip of more than one day anywhere, or a receiver that fails late.** Old Pueblo has no overtime to sell before 6 July, and we cannot run chambers at night. Ask David to hand over the first four units a day early; that would buy Sergio a day.

- **The new op amp has never been on our board.** My noise and power figures are calculated. Sergio should fit eight to a pilot receiver the day they land and test it, including at 30 kohm and with the 50 Hz notch. If it fails, nothing else arrives in time.

- **No spare ADCs.** We have 50 for 48 boards, the two over being Old Pueblo's machine allowance. If more are lost, the only others are the 6 held for customer repairs. I have not touched those; that would be your call.

- **Freight.** We have no export cartons or Class 9 packaging, and no quote for either. If the load goes by air, loose packs must be at 30% charge or less. Susan's freight agent needs to tell us now which way it goes.

#### What I assumed, and who should confirm it

| **Assumed**                                                                                                                                            | **Who**                            |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Site mains are 220 V 50 Hz with Type L outlets (from the address; nobody wrote it down), and BP-2 is acceptable                                        | Susan Rivera, by 24 April          |
| Old Pueblo takes the four boards short of the ADC, and our own reel plus one new strip on 21 small parts. If not, larger quantities are on those lines | Angela Ryan. Opal to ask on Monday |
| The scan box reference is in calibration. I found no record of it                                                                                      | Amy Fields                         |
| Bench 2 is wired for R8, and 5 m coax reaches every position                                                                                           | Sergio Burns                       |
| We hold certificates for the stock going into the receivers                                                                                            | Opal Myers                         |

## R8\_Tres\_Alamos\_requirements.xlsx

[Open the file](output/R8_Tres_Alamos_requirements.xlsx) · Excel workbook, 94 KB

**Sheet: Start here**

| Tres Alamos R8 build: requirements |   |   |
|---|---|---|
| PO TA-26-0311. 24 receivers and spares, ready to collect Friday 26 June 2026. For Monday 20 April 2026. |   |   |
| Where things are |   |   |
| Orders 21 April |   | What Opal places, sends out or books, by supplier |
| All requirements |   | Every item, including what comes from stores: need, usable stock, order, dates |
| Kit quantities |   | How Old Pueblo's extra pieces add up, board by board |
| Short-line decisions |   | The call on each of the eight suggestions, and what it changes |
| Noise and power |   | The sums behind the op amp and battery |
| Schedule |   | Worked back from 26 June, and day by day through test |
| Test plan and gear |   | What each test needs, what ours can do, offers not taken |
| Not used |   | Stock and offers set aside, and why |
| Assumptions |   | What I assumed and who should confirm |
| Before any order goes out |   |   |
| Kathryn | Mon 20 April | Sign off the new ECO in principle, the chamber rental, the BP-2 pack and the short ADC plan (memo) |
| Opal | Mon 20 April | Ask Angela Ryan if she takes our own lot plus one new strip on the 21 lines marked in the notes. If not, order the larger quantity given there |
| Opal | Tue 21 April | Place line 48 (op amps) first. One working day late on this is all the float gone; two makes us late |
| Opal | By Fri 24 April | Confirm the 8 May kit date to Angela in writing. 11 May is the last day that works |
| Dates that matter |   |   |
| What | Latest | Set by |
| Kit complete on Old Pueblo's dock | 2026-05-11 | Our plan is Friday 8 May, the day the op amps land |
| Boards back, David's parts on the shelf | 2026-06-02 |   |
| Bench test starts | 2026-06-10 | DMM-1 back, harnesses and splitter ready by the day before |
| Second chamber running | 2026-06-12 | Delivery asked for Monday 8 June |
| Final run, all 24 | 2026-06-23 | Packs here by 18 June |
| Ready to collect | 2026-06-26 |   |
| Spares, PO lines 5 to 9, last day | 2026-09-24 | Four analog boards go in late August, the rest can go with the receivers |
| PO lines, and what covers them |   |   |
| PO line | Quantity | Covered by |
| 1  R8 receiver with pack | 24 | 48 analog, 24 digital, 24 power, 24 terminal boards, final assembly lines, 24 BP-2, deep door kits |
| 2  Exchange pack | 24 | BP-2 |
| 3  Dual bay charger with cord | 12 | CH-2U and Type L cords |
| 4  Input plug with backshell | 60 | 60 of the 74 plugs and 70 backshells we will have; the other 10 of each go into harnesses |
| 5  Spare analog board | 4 | Built with the rest, ADC fitted by hand in August |
| 6 to 8  Spare digital, power, terminal | 2 of each | Built with the rest |
| 9  Spare pack | 6 | BP-2 |
| How to read the rows |   |   |
| Needed by |   | The last day it can be here. Kit parts coming to Rillito are due 8 May so the whole kit can be on Old Pueblo's dock by 11 May |
| Spare working days |   | Days between arriving and needed by. Red means two or fewer |
| Lead |   | Working days after the order, order day is day 0, as in the offers file |
| Do |   | BUY, RENT, SEND OUT (for calibration), BOOK, BUILD (in house), GET QUOTE (no offer on file), USE STOCK |

**Sheet: Orders 21 April**

| Orders to place or send on Tuesday 21 April, by supplier |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Put on every purchase order: "New parts only. Maker's certificate of conformance with each lot." (PO TA-26-0311, condition 4; we keep them five years.) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Supplier | Line | Do | Order | Unit | RGI PN or ID | Supplier's part | What it is | Offer | Unit price USD | Arrives | Needed by | Spare working days | Deliver to | Note for the order |
| Catalina Machine &amp; Plate | 85 | BUY | 5 | ea | 750-0200 | Case, molded, machined for R8 | Case, molded, machined for R8 | Q237 | 118 | 2026-05-12 | 2026-06-02 | 14 | Rillito stores |   |
| Catalina Machine &amp; Plate | 86 | BUY | 5 | ea | 750-0210 | Front panel, anodized, engraved | Front panel, anodized, engraved | Q238 | 64 | 2026-05-12 | 2026-06-02 | 14 | Rillito stores |   |
| Catalina Machine &amp; Plate | 89 | BUY | 10 | ea | 750-0225 | Shield can, analog, two-piece | Shield can, analog, two-piece | Q239 | 18.5 | 2026-05-19 | 2026-06-02 | 9 | Rillito stores |   |
| Copper State Test Rental | 127 | RENT | 1 | rental | TCR-8 | TCR-8 | Thermal chamber TCR-8, 8 cu ft, -40 to +150 C, 208 V 3-phase 20 A, with current cal cert | TE-01 | 2,150 per 4 weeks | 2026-06-08 | 2026-06-11 | 3 | Rillito lab, north wall position 2 | Order 21 April. Ask for delivery Monday 8 June, 4 weeks to 5 July (earliest they can do is 12 May). Must come with an L21-30 plug. Stock of 1 is TC-2. |
| Delsig Devices | 56 | BUY | 10 | ea | 410-0305 | DS4132-I, ADC, TQFP-64 | ADC DS4132-I, TQFP-64, industrial grade (4 spare analog boards, fitted by hand) | Q178 | 39.5 | 2026-08-13 | 2026-09-14 | 22 | Old Pueblo, direct | Factory order, minimum 10; the 5 over go to stock. After it lands: 5 working days hand fitting, then ICT. The spares can ship up to 24 September. |
| Desert Gasket &amp; Molding | 90 | BUY | 24 | ea | 760-0231 | Battery door kit, deep (door, gasket, 6 screws, 6 sealing washers) | Battery door kit, deep (door, gasket, 6 screws, 6 sealing washers) | Q240 | 44 | 2026-05-19 | 2026-06-02 | 9 | Rillito stores | Replaces 760-0230, 760-0235, 790-1020 and 790-1106. Do not buy those four. |
| Desert Gasket &amp; Molding | 91 | BUY | 10 | ea | 760-0240 | Pressure relief valve, hydrophobic | Pressure relief valve, hydrophobic | Q241 | 7.2 | 2026-05-14 | 2026-06-02 | 12 | Rillito stores |   |
| Desert Gasket &amp; Molding | 93 | BUY | 24 | ea | 760-0250 | Carry strap, webbing | Carry strap, webbing | Q243 | 9 | 2026-05-04 | 2026-06-02 | 20 | Rillito stores |   |
| Fastener Depot of Tucson | 106 | BUY | 300 | ea | 790-1012 | Screw, M3x12 flat SS | Screw, M3x12 flat SS | Q245 | 0.06 | 2026-04-24 | 2026-06-02 | 26 | Rillito stores |   |
| Fastener Depot of Tucson | 107 | BUY | 500 | ea | 790-1203 | Standoff, M3x12 hex | Standoff, M3x12 hex | Q246 | 0.22 | 2026-04-28 | 2026-06-02 | 24 | Rillito stores |   |
| Fastener Depot of Tucson | 109 | BUY | 24 | ea | 795-0001 | Label set, serial/CE/UN38.3, R8 | Label set, serial/CE/UN38.3, R8 | Q248 | 3.2 | 2026-04-27 | 2026-06-02 | 25 | Rillito stores | Tell the printer the pack is BP-2 (14.4 V, 7.8 Ah, 112.3 Wh) before they print. The UN38.3 text must match. |
| Halvorsen Electronics | 5 | BUY | 700 | ea | 100-0000 | Res 0R jumper | Res 0R jumper, 0603 | Q101 | 0.013 | 2026-04-28 | 2026-05-08 | 8 | Rillito stores | One continuous strip. |
| Halvorsen Electronics | 6 | BUY | 200 | ea | 100-0221 | Res 220R 1 W pulse-withstanding | Res 220R 1 W pulse-withstanding, 1210 | Q103 | 0.241 | 2026-04-29 | 2026-05-08 | 7 | Rillito stores | One continuous strip. Goes in the kit with our own 265. If Old Pueblo wants a single strip, order 450 instead. |
| Halvorsen Electronics | 7 | BUY | 500 | ea | 100-1001 | Res 1.00k 1% 100ppm | Res 1.00k 1% 100ppm, 0603 | Q104 | 0.016 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | One continuous strip. Goes in the kit with our own 594. If Old Pueblo wants a single strip, order 1,100 instead. |
| Halvorsen Electronics | 8 | BUY | 700 | ea | 100-1002 | Res 10.0k 1% 100ppm | Res 10.0k 1% 100ppm, 0603 | Q106 | 0.016 | 2026-04-29 | 2026-05-08 | 7 | Rillito stores | One continuous strip. Goes in the kit with our own 1,454. If Old Pueblo wants a single strip, order 2,200 instead. |
| Halvorsen Electronics | 9 | BUY | 400 | ea | 100-1002T | 10.0k 0.1% 25 ppm/C 0603 | Res 10.0k 0.1% 25 ppm/C 0603 (ADC bias divider) | Q109 | 0.17 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | 25 ppm/C accepted for R127-R132 on the analog board only. One continuous strip. |
| Halvorsen Electronics | 10 | BUY | 300 | ea | 100-1003 | Res 100k 1% 100ppm | Res 100k 1% 100ppm, 0603 | Q110 | 0.016 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 341. If Old Pueblo wants a single strip, order 700 instead. |
| Halvorsen Electronics | 12 | BUY | 300 | ea | 100-1006 | Res 100M 5% high value thick film | Res 100M 5% high value thick film, 0805 | Q112 | 0.192 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 174. If Old Pueblo wants a single strip, order 500 instead. |
| Halvorsen Electronics | 13 | BUY | 300 | ea | 100-1602 | Res 16.0k 0.1% 10ppm thin film | Res 16.0k 0.1% 10ppm thin film, 0603 | Q114 | 0.391 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores | One continuous strip. |
| Halvorsen Electronics | 14 | BUY | 300 | ea | 100-2491T | Res 2.49k 0.1% 10ppm thin film | Res 2.49k 0.1% 10ppm thin film, 0603 | Q116 | 0.38 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores | One continuous strip. Goes in the kit with our own 194. If Old Pueblo wants a single strip, order 500 instead. |
| Halvorsen Electronics | 15 | BUY | 500 | ea | 100-3202 | Res 32.0k 0.1% 10ppm thin film | Res 32.0k 0.1% 10ppm thin film, 0603 | Q117 | 0.391 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores | One continuous strip. |
| Halvorsen Electronics | 16 | BUY | 400 | ea | 100-33R0 | Res 33R 1% 100ppm | Res 33R 1% 100ppm, 0402 | Q118 | 0.013 | 2026-04-28 | 2026-05-08 | 8 | Rillito stores | One continuous strip. Goes in the kit with our own 815. If Old Pueblo wants a single strip, order 1,200 instead. |
| Halvorsen Electronics | 18 | BUY | 350 | ea | 100-4991T | Res 4.99k 0.1% 10ppm thin film | Res 4.99k 0.1% 10ppm thin film, 0603 | Q122 | 0.38 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores | One continuous strip. Goes in the kit with our own 120. If Old Pueblo wants a single strip, order 500 instead. |
| Halvorsen Electronics | 20 | BUY | 300 | ea | 100-49R9 | Res 49.9R 1% 100ppm | Res 49.9R 1% 100ppm, 0603 | Q123 | 0.016 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | One continuous strip. Goes in the kit with our own 768. If Old Pueblo wants a single strip, order 1,000 instead. |
| Halvorsen Electronics | 21 | BUY | 50 | ea | 100-R010 | Res 0.010R 1% current sense | Res 0.010R 1% current sense, 1206 | Q125 | 0.253 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Covers the whole need, so leave our own 8 in stores. |
| Halvorsen Electronics | 22 | BUY | 1100 | ea | 150-0101 | Cap 100 pF C0G 50 V 5% | Cap 100 pF C0G 50 V 5%, 0603 | Q126 | 0.024 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 287. If Old Pueblo wants a single strip, order 1,400 instead. |
| Halvorsen Electronics | 23 | BUY | 400 | ea | 150-0102 | Cap 1 nF C0G 50 V 1% | Cap 1 nF C0G 50 V 1%, 0603 | Q128 | 0.08 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | One continuous strip. Goes in the kit with our own 298. If Old Pueblo wants a single strip, order 700 instead. |
| Halvorsen Electronics | 24 | BUY | 250 | ea | 150-0104 | Cap 100 nF C0G 50 V 1% | Cap 100 nF C0G 50 V 1%, 1206 | Q130 | 0.552 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores | One continuous strip. Goes in the kit with our own 610. If Old Pueblo wants a single strip, order 900 instead. |
| Halvorsen Electronics | 25 | BUY | 100 | ea | 150-0180 | Cap 18 pF C0G 50 V 5% | Cap 18 pF C0G 50 V 5%, 0402 | Q131 | 0.019 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 130. If Old Pueblo wants a single strip, order 300 instead. |
| Halvorsen Electronics | 26 | BUY | 500 | ea | 150-0224 | 22 nF C0G 50 V 2% 1206 | Cap 22 nF C0G 50 V 2% 1206 (Rev D anti-alias) | Q135 | 0.31 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores | Must read C0G and 2%. Not the 22 nF X7R (Q134). One continuous strip. |
| Halvorsen Electronics | 27 | BUY | 1100 | ea | 150-1104 | Cap 100 nF X7R 50 V 10% | Cap 100 nF X7R 50 V 10%, 0603 | Q136 | 0.029 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | One continuous strip. Goes in the kit with our own 3,780. If Old Pueblo wants a single strip, order 4,800 instead. |
| Halvorsen Electronics | 28 | BUY | 1000 | ea | 150-1105 | Cap 1 uF X7R 25 V 10% | Cap 1 uF X7R 25 V 10%, 0603 | Q138 | 0.064 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 802. If Old Pueblo wants a single strip, order 1,800 instead. |
| Halvorsen Electronics | 29 | BUY | 800 | ea | 150-1106 | Cap 10 uF X7R 10 V 10% | Cap 10 uF X7R 10 V 10%, 0805 | Q140 | 0.144 | 2026-04-28 | 2026-05-08 | 8 | Rillito stores | One continuous strip. Goes in the kit with our own 576. If Old Pueblo wants a single strip, order 1,400 instead. |
| Halvorsen Electronics | 30 | BUY | 100 | ea | 150-2226 | Cap 22 uF X5R 6.3 V 20% | Cap 22 uF X5R 6.3 V 20%, 0805 | Q142 | 0.176 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 132. If Old Pueblo wants a single strip, order 200 instead. |
| Halvorsen Electronics | 32 | BUY | 100 | ea | 150-9470 | Cap 470 uF 25 V aluminum, -40C | Cap 470 uF 25 V aluminum, -40C | Q147 | 0.851 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores | One continuous strip. |
| Halvorsen Electronics | 33 | BUY | 600 | ea | 200-0601 | Ferrite bead 600R@100MHz 1 A | Ferrite bead 600R@100MHz 1 A, 0805 | Q148 | 0.112 | 2026-04-29 | 2026-05-08 | 7 | Rillito stores | One continuous strip. Goes in the kit with our own 140. If Old Pueblo wants a single strip, order 800 instead. |
| Halvorsen Electronics | 34 | BUY | 50 | ea | 200-1000 | Inductor 10 uH 4 A shielded | Inductor 10 uH 4 A shielded, IND-10x10 | Q151 | 0.903 | 2026-04-29 | 2026-05-08 | 7 | Rillito stores |   |
| Halvorsen Electronics | 40 | BUY | 100 | ea | 300-0201 | LED green | LED green, 0603 | Q153 | 0.096 | 2026-04-27 | 2026-05-08 | 9 | Rillito stores | One continuous strip. Goes in the kit with our own 37. If Old Pueblo wants a single strip, order 200 instead. |
| Halvorsen Electronics | 41 | BUY | 100 | ea | 300-0202 | LED red | LED red, 0603 | Q155 | 0.096 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | One continuous strip. Goes in the kit with our own 34. If Old Pueblo wants a single strip, order 200 instead. |
| Halvorsen Electronics | 49 | BUY | 95 | ea | 410-0222 | Programmable gain amp, x1/x8/x64, CA610 | Programmable gain amp, x1/x8/x64, CA610, TSSOP-16 | Q169 | 6.321 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores |   |
| Halvorsen Electronics | 57 | BUY | 10 | ea | 410-0401 | Microcontroller, 480 MHz, 2 MB flash | Microcontroller, 480 MHz, 2 MB flash, LQFP-144 | Q181 | 15.308 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores |   |
| Meridian Components | 48 | BUY | 250 | ea | 410-0211 | NV2827-2, op amp, dual JFET, SOIC-8 | Op amp, dual JFET, NV2827-2, SOIC-8 (replaces 410-0210) | Q165 | 7.2 | 2026-05-08 | 2026-05-11 | 1 | Old Pueblo, direct | DATE CRITICAL. Place first on 21 April. Ship complete to Old Pueblo; Meridian cannot expedite. Order by 22 April at the latest. 37 over the kit quantity: 8 for the pilot trial, the rest stock. |
| Meridian Components | 55 | BUY | 12 | ea | 410-0305 | DS4132-I, ADC, TQFP-64 | ADC DS4132-I, TQFP-64, industrial grade (48 boards for the receivers) | Q176 | 41.2 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | Must read -I. Take all 12; nobody else franchised has any. Not -C (Q179), not ChipQuarry (Q177). 50 pieces is exactly what Old Pueblo needs, with none over. |
| Meridian Components | 35 | BUY | 30 | ea | 200-2R2 | Inductor 2.2 uH 3 A shielded | Inductor 2.2 uH 3 A shielded, IND-6x6 | Q152 | 0.682 | 2026-04-28 | 2026-05-08 | 8 | Rillito stores |   |
| Meridian Components | 43 | BUY | 60 | ea | 300-0320 | Schottky 40 V 3 A | Schottky 40 V 3 A, SMB | Q157 | 0.264 | 2026-04-29 | 2026-05-08 | 7 | Rillito stores |   |
| Meridian Components | 45 | BUY | 450 | ea | 300-0410 | CALL65, TVS 6.5 V bidir low leakage, SMB | TVS 6.5 V bidirectional low leakage, CALL65, SMB | Q160 | 1.04 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores | Must read CALL65. Not NV6S5 (Q159). |
| Meridian Components | 46 | BUY | 100 | ea | 320-0090 | Gas discharge tube 90 V | Gas discharge tube 90 V | Q161 | 0.935 | 2026-04-28 | 2026-05-08 | 8 | Rillito stores |   |
| Meridian Components | 50 | BUY | 95 | ea | 410-0231 | Op amp, quad low-power precision, CA2044 | Op amp, quad low-power precision, CA2044, SOIC-14 | Q170 | 3.41 | 2026-05-04 | 2026-05-08 | 4 | Rillito stores |   |
| Meridian Components | 51 | BUY | 38 | ea | 410-0240 | Voltage reference 2.500 V, 3 ppm/C, NV525 | Voltage reference 2.500 V, 3 ppm/C, NV525, SOIC-8 | Q171 | 7.48 | 2026-05-04 | 2026-05-08 | 4 | Rillito stores |   |
| Meridian Components | 52 | BUY | 20 | ea | 410-0251 | LDO +5.0 V low noise, CA7150P | LDO +5.0 V low noise, CA7150P, SOT-23-5 | Q172 | 1.595 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores |   |
| Meridian Components | 58 | BUY | 15 | ea | 410-0412 | SDRAM 256 Mbit, 16-bit, industrial | SDRAM 256 Mbit, 16-bit, industrial, BGA-54 | Q182 | 5.94 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores |   |
| Meridian Components | 59 | BUY | 20 | ea | 410-0420 | Ethernet PHY 10/100, industrial | Ethernet PHY 10/100, industrial, QFN-32 | Q184 | 3.19 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores |   |
| Meridian Components | 60 | BUY | 10 | ea | 410-0431 | USB-UART bridge | USB-UART bridge, QFN-24 | Q186 | 2.86 | 2026-05-04 | 2026-05-08 | 4 | Rillito stores |   |
| Meridian Components | 61 | BUY | 12 | ea | 410-0440 | FPGA, small, timing | FPGA, small, timing, TQFP-64 | Q188 | 10.56 | 2026-05-04 | 2026-05-08 | 4 | Rillito stores |   |
| Meridian Components | 63 | BUY | 40 | ea | 410-0461 | EEPROM 256 kbit SPI | EEPROM 256 kbit SPI, SOIC-8 | Q189 | 0.462 | 2026-04-30 | 2026-05-08 | 6 | Rillito stores |   |
| Meridian Components | 64 | BUY | 70 | ea | 410-0470 | CA3320-TR, buck 3.3 V 2 A, SOT-23-5 | Buck regulator 3.3 V 2 A, CA3320-TR, SOT-23-5 | Q191 | 1.42 | 2026-04-24 | 2026-05-08 | 10 | Rillito stores | Same device as CA3320-T, reel suffix only. One continuous strip. Goes in the kit with our own 21. If Old Pueblo wants a single strip, order 90 instead. |
| Meridian Components | 65 | BUY | 40 | ea | 410-0475 | LDO 1.2 V 500 mA | LDO 1.2 V 500 mA, SOT-23-5 | Q192 | 0.605 | 2026-05-01 | 2026-05-08 | 5 | Rillito stores |   |

… (46 more rows in the original file)

**Sheet: All requirements**

| Everything it takes to build, test and ship TA-26-0311 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per item. Order quantity, arrival and spare days are live formulas. Orders go out Tuesday 21 April 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Do | Group | RGI PN or ID | Description | Used for | Need | How the need is worked out | On hand | Cannot use | Usable | Why not, and what was set aside | Short | Get | Unit | Offer |
| 1 | BUY | Circuit board parts | 700-0110D | PCB, analog 4-ch, 6-layer, Rev D (ECO-0412) | analog board | 54 | analog 1 x 52 + 2 | 0 | 0 | 0 | 61 Rev C boards (700-0110C) in stores: ECO-0412, no use in product | 54 | 56 | ea | Q234 |
| 2 | USE STOCK | Circuit board parts | 700-0120B | PCB, digital/timing, 8-layer, Rev B | digital board | 28 | digital 1 x 26 + 2 | 31 | 0 | 31 |   | 0 | 0 | ea |   |
| 3 | BUY | Circuit board parts | 700-0130B | PCB, power, 4-layer, Rev B | power board | 28 | power 1 x 26 + 2 | 13 | 0 | 13 |   | 15 | 16 | ea | Q236 |
| 4 | USE STOCK | Circuit board parts | 700-0140A | PCB, input terminal, 4-layer, Rev A | terminal board | 28 | terminal 1 x 26 + 2 | 30 | 0 | 30 |   | 0 | 0 | ea |   |
| 5 | BUY | Circuit board parts | 100-0000 | Res 0R jumper, 0603 | analog board, digital board | 620 | analog 6 x 52 + 50; digital 8 x 26 + 50 | 0 | 0 | 0 |   | 620 | 700 | ea | Q101 |
| 6 | BUY | Circuit board parts | 100-0221 | Res 220R 1 W pulse-withstanding, 1210 | terminal board | 436 | terminal 16 x 26 + 20 | 265 | 0 | 265 |   | 171 | 200 | ea | Q103 |
| 7 | BUY | Circuit board parts | 100-1001 | Res 1.00k 1% 100ppm, 0603 | analog board, digital board, power board | 1060 | analog 6 x 52 + 50; digital 16 x 26 + 50; power 7 x 26 + 50 | 989 | 395 | 594 | 395 allocated (R4 service build, L61261) | 466 | 500 | ea | Q104 |
| 8 | BUY | Circuit board parts | 100-1002 | Res 10.0k 1% 100ppm, 0603 | analog board, digital board, power board | 2126 | analog 12 x 52 + 50; digital 38 x 26 + 50; power 14 x 26 + 50 | 1454 | 0 | 1454 |   | 672 | 700 | ea | Q106 |
| 9 | BUY | Circuit board parts | 100-1002T | Res 10.0k 0.1% 25 ppm/C 0603 (ADC bias divider) | analog board | 362 | analog 6 x 52 + 50 | 90 | 90 | 0 | 90 of the 10 ppm part are good but fill 6 boards after Old Pueblo's extra. Keep for service; one part number in the build | 362 | 400 | ea | Q109 |
| 10 | BUY | Circuit board parts | 100-1003 | Res 100k 1% 100ppm, 0603 | digital board, power board | 620 | digital 9 x 26 + 50; power 11 x 26 + 50 | 341 | 0 | 341 |   | 279 | 300 | ea | Q110 |
| 11 | USE STOCK | Circuit board parts | 100-1004 | Res 1.00M 1% 100ppm, 0603 | analog board | 466 | analog 8 x 52 + 50 | 873 | 0 | 873 |   | 0 | 0 | ea |   |
| 12 | BUY | Circuit board parts | 100-1006 | Res 100M 5% high value thick film, 0805 | terminal board | 436 | terminal 16 x 26 + 20 | 289 | 115 | 174 | 115 allocated (R4 service build, L61366) | 262 | 300 | ea | Q112 |
| 13 | BUY | Circuit board parts | 100-1602 | Res 16.0k 0.1% 10ppm thin film, 0603 | analog board | 258 | analog 4 x 52 + 50 | 0 | 0 | 0 |   | 258 | 300 | ea | Q114 |
| 14 | BUY | Circuit board parts | 100-2491T | Res 2.49k 0.1% 10ppm thin film, 0603 | analog board | 466 | analog 8 x 52 + 50 | 322 | 128 | 194 | 128 allocated (R4 service build, L61394) | 272 | 300 | ea | Q116 |
| 15 | BUY | Circuit board parts | 100-3202 | Res 32.0k 0.1% 10ppm thin film, 0603 | analog board | 466 | analog 8 x 52 + 50 | 0 | 0 | 0 |   | 466 | 500 | ea | Q117 |
| 16 | BUY | Circuit board parts | 100-33R0 | Res 33R 1% 100ppm, 0402 | digital board | 1142 | digital 42 x 26 + 50 | 1358 | 543 | 815 | 543 allocated (R4 service build, L61427) | 327 | 400 | ea | Q118 |
| 17 | USE STOCK | Circuit board parts | 100-4701 | Res 4.70k 1% 100ppm, 0603 | digital board | 362 | digital 12 x 26 + 50 | 797 | 0 | 797 |   | 0 | 0 | ea |   |
| 18 | BUY | Circuit board parts | 100-4991T | Res 4.99k 0.1% 10ppm thin film, 0603 | analog board | 466 | analog 8 x 52 + 50 | 120 | 0 | 120 |   | 346 | 350 | ea | Q122 |
| 19 | USE STOCK | Circuit board parts | 100-4992T | Res 49.9k 0.1% 10ppm thin film, 0603 | analog board | 466 | analog 8 x 52 + 50 | 1394 | 0 | 1394 |   | 0 | 0 | ea |   |
| 20 | BUY | Circuit board parts | 100-49R9 | Res 49.9R 1% 100ppm, 0603 | analog board, digital board | 984 | analog 10 x 52 + 50; digital 14 x 26 + 50 | 768 | 0 | 768 |   | 216 | 300 | ea | Q123 |
| 21 | BUY | Circuit board parts | 100-R010 | Res 0.010R 1% current sense, 1206 | power board | 46 | power 1 x 26 + 20 | 8 | 0 | 8 |   | 38 | 50 | ea | Q125 |
| 22 | BUY | Circuit board parts | 150-0101 | Cap 100 pF C0G 50 V 5%, 0603 | analog board, terminal board | 1348 | analog 16 x 52 + 50; terminal 16 x 26 + 50 | 287 | 0 | 287 |   | 1061 | 1100 | ea | Q126 |
| 23 | BUY | Circuit board parts | 150-0102 | Cap 1 nF C0G 50 V 1%, 0603 | analog board | 674 | analog 12 x 52 + 50 | 817 | 519 | 298 | 519 too old for Old Pueblo (L61612, date code 2208) | 376 | 400 | ea | Q128 |
| 24 | BUY | Circuit board parts | 150-0104 | Cap 100 nF C0G 50 V 1%, 1206 | analog board | 852 | analog 16 x 52 + 20 | 1010 | 400 | 610 | 400 too old for Old Pueblo (L61655, date code 2207) | 242 | 250 | ea | Q130 |
| 25 | BUY | Circuit board parts | 150-0180 | Cap 18 pF C0G 50 V 5%, 0402 | digital board | 206 | digital 6 x 26 + 50 | 130 | 0 | 130 |   | 76 | 100 | ea | Q131 |
| 26 | BUY | Circuit board parts | 150-0224 | Cap 22 nF C0G 50 V 2% 1206 (Rev D anti-alias) | analog board | 436 | analog 8 x 52 + 20 | 0 | 0 | 0 | 3,900 of 150-0223 X7R 0805 in stores: taken off this board by ECO-0412 | 436 | 500 | ea | Q135 |
| 27 | BUY | Circuit board parts | 150-1104 | Cap 100 nF X7R 50 V 10%, 0603 | analog board, digital board, power board | 4800 | analog 46 x 52 + 72; digital 64 x 26 + 50; power 22 x 26 + 50 | 3780 | 0 | 3780 |   | 1020 | 1100 | ea | Q136 |
| 28 | BUY | Circuit board parts | 150-1105 | Cap 1 uF X7R 25 V 10%, 0603 | analog board, digital board, power board | 1710 | analog 18 x 52 + 50; digital 16 x 26 + 50; power 8 x 26 + 50 | 802 | 0 | 802 |   | 908 | 1000 | ea | Q138 |
| 29 | BUY | Circuit board parts | 150-1106 | Cap 10 uF X7R 10 V 10%, 0805 | analog board, digital board, power board | 1308 | analog 12 x 52 + 20; digital 14 x 26 + 20; power 10 x 26 + 20 | 576 | 0 | 576 |   | 732 | 800 | ea | Q140 |
| 30 | BUY | Circuit board parts | 150-2226 | Cap 22 uF X5R 6.3 V 20%, 0805 | digital board | 176 | digital 6 x 26 + 20 | 132 | 0 | 132 |   | 44 | 100 | ea | Q142 |
| 31 | BUY | Circuit board parts | 150-2506 | Cap 10 uF X7R 50 V 10% 1210 (pack bus C301-C308) | power board | 228 | power 8 x 26 + 20 | 36 | 36 | 0 | 36 of the 25 V BOM part are good but fill 2 boards after Old Pueblo's extra. Keep for service; one part number in the build | 228 | 250 | ea | Q146 |
| 32 | BUY | Circuit board parts | 150-9470 | Cap 470 uF 25 V aluminum, -40C | power board | 53 | power 2 x 26 + 1 | 0 | 0 | 0 |   | 53 | 100 | ea | Q147 |
| 33 | BUY | Circuit board parts | 200-0601 | Ferrite bead 600R@100MHz 1 A, 0805 | analog board, digital board, power board | 710 | analog 6 x 52 + 20; digital 9 x 26 + 20; power 4 x 26 + 20 | 140 | 0 | 140 |   | 570 | 600 | ea | Q148 |
| 34 | BUY | Circuit board parts | 200-1000 | Inductor 10 uH 4 A shielded, IND-10x10 | power board | 57 | power 2 x 26 + 5 | 22 | 0 | 22 |   | 35 | 50 | ea | Q151 |
| 35 | BUY | Circuit board parts | 200-2R2 | Inductor 2.2 uH 3 A shielded, IND-6x6 | digital board | 57 | digital 2 x 26 + 5 | 58 | 23 | 35 | 23 allocated (R4 service build, L61870) | 22 | 30 | ea | Q152 |
| 36 | USE STOCK | Circuit board parts | 200-9001 | Common-mode choke 1 A, IND-6x6 | power board | 31 | power 1 x 26 + 5 | 55 | 0 | 55 |   | 0 | 0 | ea |   |
| 37 | USE STOCK | Circuit board parts | 300-0099 | Diode, dual low-leakage clamp, NV199, SOT-23 | analog board | 425 | analog 8 x 52 + 9 | 628 | 0 | 628 |   | 0 | 0 | ea |   |
| 38 | USE STOCK | Circuit board parts | 300-0110 | MOSFET, N-ch 30 V logic level, SOT-23 | analog board, digital board | 348 | analog 4 x 52 + 5; digital 5 x 26 + 5 | 878 | 0 | 878 |   | 0 | 0 | ea |   |
| 39 | USE STOCK | Circuit board parts | 300-0120 | ESD array, 4-line, SOT-23 | digital board | 135 | digital 5 x 26 + 5 | 227 | 0 | 227 |   | 0 | 0 | ea |   |
| 40 | BUY | Circuit board parts | 300-0201 | LED green, 0603 | digital board | 128 | digital 3 x 26 + 50 | 37 | 0 | 37 |   | 91 | 100 | ea | Q153 |
| 41 | BUY | Circuit board parts | 300-0202 | LED red, 0603 | digital board | 102 | digital 2 x 26 + 50 | 34 | 0 | 34 |   | 68 | 100 | ea | Q155 |
| 42 | USE STOCK | Circuit board parts | 300-0301 | MOSFET, N-ch 40 V 5 mOhm, SOIC-8 | power board | 109 | power 4 x 26 + 5 | 282 | 0 | 282 |   | 0 | 0 | ea |   |
| 43 | BUY | Circuit board parts | 300-0320 | Schottky 40 V 3 A, SMB | power board | 98 | power 3 x 26 + 20 | 94 | 49 | 45 | 49 too old for Old Pueblo (L62057, date code 2134) | 53 | 60 | ea | Q157 |
| 44 | USE STOCK | Circuit board parts | 300-0331 | TVS 18 V unidirectional, pack bus, SMB | power board | 72 | power 2 x 26 + 20 | 91 | 0 | 91 |   | 0 | 0 | ea |   |
| 45 | BUY | Circuit board parts | 300-0410 | TVS 6.5 V bidirectional low leakage, CALL65, SMB | terminal board | 436 | terminal 16 x 26 + 20 | 110 | 110 | 0 | 110 NV6L5 are good but fill 5 boards after Old Pueblo's extra. Keep for service; one part number in the build | 436 | 450 | ea | Q160 |
| 46 | BUY | Circuit board parts | 320-0090 | Gas discharge tube 90 V | terminal board | 421 | terminal 16 x 26 + 5 | 321 | 0 | 321 |   | 100 | 100 | ea | Q161 |
| 47 | USE STOCK | Circuit board parts | 330-0015 | Fuse 5 A fast, SMD, 1206 | power board | 46 | power 1 x 26 + 20 | 61 | 0 | 61 |   | 0 | 0 | ea |   |
| 48 | BUY | Circuit board parts | 410-0211 | Op amp, dual JFET, NV2827-2, SOIC-8 (replaces 410-0210) | analog board | 213 | analog 4 x 52 + 5 | 0 | 0 | 0 | 14 of the old NV2810-2 (410-0210) not used: cannot mix types, and they fill under 2 receivers | 213 | 250 | ea | Q165 |
| 49 | BUY | Circuit board parts | 410-0222 | Programmable gain amp, x1/x8/x64, CA610, TSSOP-16 | analog board | 213 | analog 4 x 52 + 5 | 118 | 0 | 118 |   | 95 | 95 | ea | Q169 |
| 50 | BUY | Circuit board parts | 410-0231 | Op amp, quad low-power precision, CA2044, SOIC-14 | analog board | 213 | analog 4 x 52 + 5 | 120 | 0 | 120 |   | 93 | 95 | ea | Q170 |
| 51 | BUY | Circuit board parts | 410-0240 | Voltage reference 2.500 V, 3 ppm/C, NV525, SOIC-8 | analog board | 57 | analog 1 x 52 + 5 | 19 | 0 | 19 |   | 38 | 38 | ea | Q171 |
| 52 | BUY | Circuit board parts | 410-0251 | LDO +5.0 V low noise, CA7150P, SOT-23-5 | analog board | 57 | analog 1 x 52 + 5 | 64 | 25 | 39 | 25 allocated (R4 service build, L62268) | 18 | 20 | ea | Q172 |
| 53 | USE STOCK | Circuit board parts | 410-0252 | LDO -5.0 V low noise, CA7250N, SOT-23-5 | analog board | 57 | analog 1 x 52 + 5 | 76 | 0 | 76 |   | 0 | 0 | ea |   |
| 54 | USE STOCK | Circuit board parts | 410-0260 | Analog switch, quad SPST, NV411, TSSOP-16 | analog board | 109 | analog 2 x 52 + 5 | 268 | 0 | 268 |   | 0 | 0 | ea |   |
| 55 | BUY | Circuit board parts | 410-0305 | ADC DS4132-I, TQFP-64, industrial grade (48 boards for the receivers) | analog board | 50 | analog 1 x 48 + 2. The 4 spare boards go through without it, next line | 44 | 6 | 38 | 6 allocated (RMA 2291, 2294 (customer units), L62341) | 12 | 12 | ea | Q176 |
| 56 | BUY | Circuit board parts | 410-0305 | ADC DS4132-I, TQFP-64, industrial grade (4 spare analog boards, fitted by hand) | spare analog boards, PO line 5 | 5 | 4 boards x 1 + 1 extra for the hand work | 0 | 0 | 0 | All 38 usable pieces go to the line above | 5 | 10 | ea | Q178 |
| 57 | BUY | Circuit board parts | 410-0401 | Microcontroller, 480 MHz, 2 MB flash, LQFP-144 | digital board | 28 | digital 1 x 26 + 2 | 30 | 10 | 20 | 10 allocated (R4 service build, L62438) | 8 | 10 | ea | Q181 |

… (97 more rows and more columns in the original file)

**Sheet: Kit quantities**

| What goes in the Old Pueblo kit |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Build quantity plus Old Pueblo's extra (kit guide, section 2), worked out per part number per board. Rev D and the -50 notch are already in. "All requirements" adds these up. |   |   |   |   |   |   |   |   |   |   |   |
| RGI PN | Description | Board | Package | Class | Per board | Boards | Placed | Extra % | Extra minimum | Extra | Send |
| 700-0110D | PCB, analog 4-ch, 6-layer, Rev D (ECO-0412) | 810-0110 | PCB | F | 1 | 52 | 52 | 0.02 | 2 | 2 | 54 |
| 410-0305 | ADC DS4132-I, 48 boards only | 810-0110 | TQFP-64 | D | 1 | 48 | 48 | 0.02 | 2 | 2 | 50 |
| 410-0222 | Programmable gain amp, x1/x8/x64, CA610, TSSOP-16 | 810-0110 | TSSOP-16 | C | 4 | 52 | 208 | 0.02 | 5 | 5 | 213 |
| 410-0231 | Op amp, quad low-power precision, CA2044, SOIC-14 | 810-0110 | SOIC-14 | C | 4 | 52 | 208 | 0.02 | 5 | 5 | 213 |
| 410-0240 | Voltage reference 2.500 V, 3 ppm/C, NV525, SOIC-8 | 810-0110 | SOIC-8 | C | 1 | 52 | 52 | 0.02 | 5 | 5 | 57 |
| 410-0251 | LDO +5.0 V low noise, CA7150P, SOT-23-5 | 810-0110 | SOT-23-5 | C | 1 | 52 | 52 | 0.02 | 5 | 5 | 57 |
| 410-0252 | LDO -5.0 V low noise, CA7250N, SOT-23-5 | 810-0110 | SOT-23-5 | C | 1 | 52 | 52 | 0.02 | 5 | 5 | 57 |
| 410-0260 | Analog switch, quad SPST, NV411, TSSOP-16 | 810-0110 | TSSOP-16 | C | 2 | 52 | 104 | 0.02 | 5 | 5 | 109 |
| 100-3202 | Res 32.0k 0.1% 10ppm thin film, 0603 | 810-0110 | 0603 | A | 8 | 52 | 416 | 0.03 | 50 | 50 | 466 |
| 100-1602 | Res 16.0k 0.1% 10ppm thin film, 0603 | 810-0110 | 0603 | A | 4 | 52 | 208 | 0.03 | 50 | 50 | 258 |
| 150-0104 | Cap 100 nF C0G 50 V 1%, 1206 | 810-0110 | 1206 | B | 16 | 52 | 832 | 0.02 | 20 | 20 | 852 |
| 150-0224 | Cap 22 nF C0G 50 V 2% 1206 (Rev D anti-alias) | 810-0110 | 1206 | B | 8 | 52 | 416 | 0.02 | 20 | 20 | 436 |
| 100-4991T | Res 4.99k 0.1% 10ppm thin film, 0603 | 810-0110 | 0603 | A | 8 | 52 | 416 | 0.03 | 50 | 50 | 466 |
| 100-1001 | Res 1.00k 1% 100ppm, 0603 | 810-0110 | 0603 | A | 6 | 52 | 312 | 0.03 | 50 | 50 | 362 |
| 100-1002T | Res 10.0k 0.1% 25 ppm/C 0603 (ADC bias divider) | 810-0110 | 0603 | A | 6 | 52 | 312 | 0.03 | 50 | 50 | 362 |
| 100-1002 | Res 10.0k 1% 100ppm, 0603 | 810-0110 | 0603 | A | 12 | 52 | 624 | 0.03 | 50 | 50 | 674 |
| 100-4992T | Res 49.9k 0.1% 10ppm thin film, 0603 | 810-0110 | 0603 | A | 8 | 52 | 416 | 0.03 | 50 | 50 | 466 |
| 100-2491T | Res 2.49k 0.1% 10ppm thin film, 0603 | 810-0110 | 0603 | A | 8 | 52 | 416 | 0.03 | 50 | 50 | 466 |
| 100-1004 | Res 1.00M 1% 100ppm, 0603 | 810-0110 | 0603 | A | 8 | 52 | 416 | 0.03 | 50 | 50 | 466 |
| 100-0000 | Res 0R jumper, 0603 | 810-0110 | 0603 | A | 6 | 52 | 312 | 0.03 | 50 | 50 | 362 |
| 100-49R9 | Res 49.9R 1% 100ppm, 0603 | 810-0110 | 0603 | A | 10 | 52 | 520 | 0.03 | 50 | 50 | 570 |
| 150-1104 | Cap 100 nF X7R 50 V 10%, 0603 | 810-0110 | 0603 | A | 46 | 52 | 2392 | 0.03 | 50 | 72 | 2464 |
| 150-1105 | Cap 1 uF X7R 25 V 10%, 0603 | 810-0110 | 0603 | A | 18 | 52 | 936 | 0.03 | 50 | 50 | 986 |
| 150-1106 | Cap 10 uF X7R 10 V 10%, 0805 | 810-0110 | 0805 | B | 12 | 52 | 624 | 0.02 | 20 | 20 | 644 |
| 150-0101 | Cap 100 pF C0G 50 V 5%, 0603 | 810-0110 | 0603 | A | 16 | 52 | 832 | 0.03 | 50 | 50 | 882 |
| 150-0102 | Cap 1 nF C0G 50 V 1%, 0603 | 810-0110 | 0603 | A | 12 | 52 | 624 | 0.03 | 50 | 50 | 674 |
| 200-0601 | Ferrite bead 600R@100MHz 1 A, 0805 | 810-0110 | 0805 | B | 6 | 52 | 312 | 0.02 | 20 | 20 | 332 |
| 300-0099 | Diode, dual low-leakage clamp, NV199, SOT-23 | 810-0110 | SOT-23 | C | 8 | 52 | 416 | 0.02 | 5 | 9 | 425 |
| 300-0110 | MOSFET, N-ch 30 V logic level, SOT-23 | 810-0110 | SOT-23 | C | 4 | 52 | 208 | 0.02 | 5 | 5 | 213 |
| 610-0120 | Conn, board-to-board 40-pos receptacle 1.27 mm | 810-0110 | CONN | E | 1 | 52 | 52 | 0.01 | 1 | 1 | 53 |
| 610-0131 | Conn, 10-pos shielded analog header | 810-0110 | CONN | E | 1 | 52 | 52 | 0.01 | 1 | 1 | 53 |
| 410-0211 | Op amp, dual JFET, NV2827-2, SOIC-8 (replaces 410-0210) | 810-0110 | SOIC-8 | C | 4 | 52 | 208 | 0.02 | 5 | 5 | 213 |
| 100-1001 | Res 1.00k 1% 100ppm, 0603 | 810-0120 | 0603 | A | 16 | 26 | 416 | 0.03 | 50 | 50 | 466 |
| 100-1002 | Res 10.0k 1% 100ppm, 0603 | 810-0120 | 0603 | A | 38 | 26 | 988 | 0.03 | 50 | 50 | 1038 |
| 100-0000 | Res 0R jumper, 0603 | 810-0120 | 0603 | A | 8 | 26 | 208 | 0.03 | 50 | 50 | 258 |
| 100-49R9 | Res 49.9R 1% 100ppm, 0603 | 810-0120 | 0603 | A | 14 | 26 | 364 | 0.03 | 50 | 50 | 414 |
| 150-1104 | Cap 100 nF X7R 50 V 10%, 0603 | 810-0120 | 0603 | A | 64 | 26 | 1664 | 0.03 | 50 | 50 | 1714 |
| 150-1105 | Cap 1 uF X7R 25 V 10%, 0603 | 810-0120 | 0603 | A | 16 | 26 | 416 | 0.03 | 50 | 50 | 466 |
| 150-1106 | Cap 10 uF X7R 10 V 10%, 0805 | 810-0120 | 0805 | B | 14 | 26 | 364 | 0.02 | 20 | 20 | 384 |
| 200-0601 | Ferrite bead 600R@100MHz 1 A, 0805 | 810-0120 | 0805 | B | 9 | 26 | 234 | 0.02 | 20 | 20 | 254 |
| 300-0110 | MOSFET, N-ch 30 V logic level, SOT-23 | 810-0120 | SOT-23 | C | 5 | 26 | 130 | 0.02 | 5 | 5 | 135 |
| 700-0120B | PCB, digital/timing, 8-layer, Rev B | 810-0120 | PCB | F | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0401 | Microcontroller, 480 MHz, 2 MB flash, LQFP-144 | 810-0120 | LQFP-144 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0412 | SDRAM 256 Mbit, 16-bit, industrial, BGA-54 | 810-0120 | BGA-54 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0420 | Ethernet PHY 10/100, industrial, QFN-32 | 810-0120 | QFN-32 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0431 | USB-UART bridge, QFN-24 | 810-0120 | QFN-24 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0440 | FPGA, small, timing, TQFP-64 | 810-0120 | TQFP-64 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 410-0455 | RTC, temperature compensated, SOIC-8 | 810-0120 | SOIC-8 | C | 1 | 26 | 26 | 0.02 | 5 | 5 | 31 |
| 410-0461 | EEPROM 256 kbit SPI, SOIC-8 | 810-0120 | SOIC-8 | C | 1 | 26 | 26 | 0.02 | 5 | 5 | 31 |
| 410-0470 | Buck regulator 3.3 V 2 A, CA3320-TR, SOT-23-5 | 810-0120 | SOT-23-5 | C | 2 | 26 | 52 | 0.02 | 5 | 5 | 57 |
| 410-0475 | LDO 1.2 V 500 mA, SOT-23-5 | 810-0120 | SOT-23-5 | C | 1 | 26 | 26 | 0.02 | 5 | 5 | 31 |
| 410-0480 | Level translator, 8-bit, TSSOP-20 | 810-0120 | TSSOP-20 | C | 2 | 26 | 52 | 0.02 | 5 | 5 | 57 |
| 500-0210 | GNSS timing module, L1, with ext antenna input | 810-0120 | MODULE | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 500-0221 | BLE module, FCC certified | 810-0120 | MODULE | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 420-0026 | TCXO 26 MHz 0.28 ppm 3.3 V clipped sine, 5032 | 810-0120 | OSC-5032 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 420-0032 | Crystal 32.768 kHz, XTAL-3215 | 810-0120 | XTAL-3215 | D | 1 | 26 | 26 | 0.02 | 2 | 2 | 28 |
| 100-4701 | Res 4.70k 1% 100ppm, 0603 | 810-0120 | 0603 | A | 12 | 26 | 312 | 0.03 | 50 | 50 | 362 |

… (46 more rows in the original file)

**Sheet: Short-line decisions**

| Short lines: the engineering call on each one |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Opal's eight lines of 15 April, in her order. All eight need a new ECO signed before Old Pueblo starts. |   |   |   |   |   |   |
| RGI PN | BOM part | Suggested instead | Call on the suggestion | Order this | Why | What it changes elsewhere |
| 410-0210 | NV2810-2, dual JFET op amp | CA1171-2 | No | 250 of NV2827-2, SOIC-8, from Meridian (Q165). Stores number 410-0211 | CA1171-2 is quiet only from a low source resistance. Its current noise through 30 kohm per electrode gives about 1.8 uV rms against a 0.50 uV limit, and its bias current puts up to 5.4 mV per leg on the input against 1 mV. It would pass our bench test on 1 kohm and fail in the field.<br>NV2827-2: … | Supply current goes from 1.8 to 4.6 mA per amplifier, 16 of them. Receiver draw rises from about 165 to 203 mA at 14.4 V.<br>1. Battery: BP-1 becomes BP-2, with the deep door kit.<br>2. ATP-0087 test A1: the 190 mA limit would fail every good unit. New limit 235 mA.<br>3. Isolated converter: 1.34 W … |
| 410-0305 | DS4132-I, 4-channel ADC | DS4132-C, or the ChipQuarry lot | No to both | 12 of DS4132-I from Meridian (Q176), and 10 from the factory (Q178) | The -C grade is 0 to +70 C and the site goes to -20 C. ChipQuarry is a broker with no maker's certificate; PO condition 4 asks for franchised parts with certificates.<br>We have 38 usable (44 less 6 held for customer repairs) and Meridian has 12. That makes 50, exactly the kit for the 48 boards in … | The 4 spare analog boards go through without the ADC. Old Pueblo allows one short IC on up to 10% of boards (5 of 52). 5 factory parts land about 13 August, hand fitting takes 5 days, and the spares may ship up to 24 September.<br>Because the exception covers one IC only, every op amp must be in … |
| 150-0224 | 22 nF C0G 1206 | 22 nF X7R 1206 | No | 500 of 22 nF C0G 50 V 2% 1206 from Halvorsen (Q135) | X7R in this position is what caused the distortion and gain drift that ECO-0412 was written to remove. The 2% C0G meets the matching limit in EN-0087 section 5, and the cal takes out the small corner error. | None. Same pads, same stencil. |
| 150-2506 | 10 uF X7R 25 V 1210 | 10 uF X5R 25 V 0805 | No | 250 of 10 uF X7R 50 V 1210 from Pacific Rim (Q146) | These sit on a 16.8 V pack and each must keep at least 5 uF or the eFuse and converter can go unstable. The X5R figure is measured with no DC on it, so there is nothing to show it holds 5 uF at 16.8 V, and small 0805 parts lose most of their value there. The 50 V X7R holds 8.3 uF at 16.8 V, about … | None. Same pads, same stencil. |
| 300-0410 | NV6L5, TVS 6.5 V low leakage | NV6S5 | No | 450 of CALL65, SMB, from Meridian (Q160) | NV6S5 leaks 2 uA at the signal level. Through 30 kohm that is 60 mV of error per leg against a 1 mV limit. CALL65 leaks 0.3 nA typical (0.01 mV) and 10 nA maximum at full standoff (0.3 mV). Clamp voltage is 11.4 V against 11.2 V, no practical difference. | None. The 110 NV6L5 in stores stay for service. |
| 100-1002T | 10.0k 0.1% 10 ppm | 10.0k 0.1% 25 ppm | Yes | 400 of the 25 ppm part from Halvorsen (Q109) | These only set the ADC common mode voltage, which can be anywhere within 20 mV of 1.25 V. Worst case with the looser tempco is under 3 mV. | Accepted for R127 to R132 on the analog board only, not as a general swap for 100-1002T. |
| 420-0026 | TCXO 26 MHz 0.5 ppm | 0.28 ppm version | Yes | 30 of the 0.28 ppm part from Meridian (Q200) | Tighter stability, same supply, output, temperature range and pads. | None. |
| 410-0470 | CA3320-T | CA3320-TR | Yes | 70 of CA3320-TR from Meridian (Q191), with the 21 CA3320-T in stores | The data sheet says it is the same device. Only the reel size differs. | None. |

**Sheet: Noise and power**

| Noise, DC error, power and battery at the site conditions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live formulas. Shaded cells are inputs from the parts data, EN-0087 and the site letter. |   |   |   |   |   |   |
| Site and receiver |   |   |   |   |   |   |
| Electrode resistance per leg, ohm | 30000 | Site letter, lines 7 to 12 |   |   |   |   |
| Series input resistor, ohm | 220 | EN-0087 section 3 |   |   |   |   |
| PGA, filter, ADC and reference noise, nV rms | 120 | EN-0087 section 3 |   |   |   |   |
| Digital load at the battery, W | 1.3 | EN-0087 section 7 |   |   |   |   |
| Analog load less preamps, on the rails, W | 0.6 | EN-0087 section 7 |   |   |   |   |
| Converter efficiency | 0.82 | EN-0087 section 7 |   |   |   |   |
| Record length, hours | 14 | Site letter |   |   |   |   |
| Nights in the survey | 312 | 6 a week for 52 weeks |   |   |   |   |
| Temperature for noise, K | 298.15 | 25 C |   |   |   |   |
| Op amps |   |   |   |   |   |   |
|   | NV2810-2 (BOM) | CA1171-2 | TZ5540-2 | NV2827-2 (chosen) | CA4188-2 | Limit or note |
| Voltage noise at 10 Hz, nV/rtHz | 10 | 1.3 | 5.8 | 7.5 | 8.8 |   |
| Voltage noise at 1 kHz, nV/rtHz | 8 | 1.1 | 5.8 | 5.1 | 8.8 |   |
| Current noise at 10 Hz, fA/rtHz | 1 | 4800 | 100 | 0.8 | 120 |   |
| Current noise at 1 kHz, fA/rtHz | 1 | 1700 | 100 | 0.8 | 120 |   |
| Input bias, maximum, pA | 10 | 180000 | 300 | 20 | 1500 |   |
| Supply per amplifier, typical, mA | 1.8 | 4 | 1 | 4.6 | 0.6 |   |
| Supply per amplifier, maximum, mA | 2.1 | 4.6 | 1.4 | 5.2 | 0.8 |   |
| Highest supply allowed, V | 36 | 36 | 5.5 | 36 | 36 | 10 V rails |
| Voltage noise, two amplifiers, 0.1-100 Hz, nV rms | 133.185 | 17.5435 | 81.9834 | 96.7253 | 124.389 | White plus 1/f, fitted to the 10 Hz and 1 kHz figures |
| Current noise through both electrodes, nV rms | 0.4272 | 1748.77 | 42.7162 | 0.3417 | 51.2594 |   |
| Thermal noise of both electrodes, nV rms | 315.307 | 315.307 | 315.307 | 315.307 | 315.307 | Same for any part |
| Total noise, uV rms | 0.3627 | 1.7811 | 0.3498 | 0.351 | 0.3632 | Limit 0.50 uV rms |
| DC error per leg from bias, mV | 0.0003 | 5.4396 | 0.0091 | 0.0006 | 0.0453 | Limit 1 mV, all leakages together |
| Load on the +/-5 V rails, typical, W | 0.888 | 1.24 | 0.76 | 1.336 | 0.696 | Converter 1.7 W at +55 C |
| Load on the +/-5 V rails, maximum, W | 0.936 | 1.336 | 0.824 | 1.432 | 0.728 | Converter 1.7 W at +55 C |
| Receiver power at the battery, typical, W | 2.3829 | 2.8122 | 2.2268 | 2.9293 | 2.1488 |   |
| Receiver current at 14.4 V, typical, mA | 165.481 | 195.291 | 154.641 | 203.421 | 149.221 | ATP-0087 A1 limit today is 190 mA |
| Energy for one night, typical, Wh | 33.361 | 39.3707 | 31.1756 | 41.0098 | 30.0829 |   |
| Energy for one night, op amp at maximum, Wh | 34.1805 | 41.0098 | 32.2683 | 42.6488 | 30.6293 |   |
| Delivery, working days | 130 | 3 | 4 | 13 | 90 | Kit needs 14 or fewer |
| Result | Good, but too late | Fails noise and DC error | Fails: 5.5 V part | Use | Good, but too late |   |
| Check on the method: the same sum for NV2810-2 with 1 kohm terminations gives 0.19 uV. Pilot units measured 0.18 to 0.20 uV. |   |   |   |   |   |   |
| Battery packs at -20 C |   |   |   |   |   |   |
|   | BP-1 | BP-1H | BP-2 (chosen) |   |   | Note |
| Energy at 25 C, Wh | 74.9 | 97.9 | 112.3 |   |   | Parts data F |
| Share available at -20 C | 0.62 | 0.47 | 0.62 |   |   | Parts data F. The crew logged -20 C twice |
| Available at -20 C, new pack, Wh | 46.438 | 46.013 | 69.626 |   |   |   |
| Full cycles per pack over the survey | 156 | 156 | 156 |   |   | Two packs per receiver, taking turns. Counted as full cycles |
| Available at -20 C after 12 months, Wh | 42.8158 | 42.424 | 64.1952 |   |   | Straight line to 80% at 400 cycles |
| Available at -20 C at 80% of rated, Wh | 37.1504 | 36.8104 | 55.7008 |   |   | End of life. I sized on this |
| One night with NV2827-2, typical, Wh | 41.0098 | 41.0098 | 41.0098 |   |   | 14 hours |
| Margin at 80% of rated | -0.0941 | -0.1024 | 0.3582 |   |   |   |
| Margin after 12 months, op amp at maximum current | 0.0039 | -0.0053 | 0.5052 |   |   | Nothing here yet for a part-charged pack, WiFi or the display |
| With the old op amp a night took 33 Wh and BP-1 would have done it even at 80%. The pack change follows from the op amp change. BP-1H looks bigger but loses more in the cold and ends up level with BP-1. |   |   |   |   |   |   |
| Proposed ATP-0087 A1 limit |   |   |   |   |   |   |
| Today: limit over typical, NV2810-2 | 1.1482 |   |   |   |   |   |
| Same ratio on NV2827-2, rounded up to 5 mA | 235 |   |   |   |   |   |

**Sheet: Schedule**

| Schedule, worked back from Friday 26 June |   |   |   |   |
|---|---|---|---|---|
| Working days skip weekends, Monday 25 May and Friday 19 June. Dates are live: change the ship date, order date or a duration and they move. |   |   |   |   |
| Orders placed | 2026-04-21 |   |   |   |
| Ship date | 2026-06-26 |   |   |   |
| Closed days | 2026-05-25 | 2026-06-19 |   |   |
| Milestone | Working days | Latest date | Our plan, one day early | What sets it |
| Receivers collected by Tres Alamos |   | 2026-06-26 | 2026-06-25 | PO condition 1. All 24 together |
| Packing and paperwork starts | 2 | 2026-06-25 | 2026-06-24 | Two clear days, the second is the ship date |
| Final run (Part C) starts, 24 on leak test and overnight in the yard | 2 | 2026-06-23 | 2026-06-22 | Two days. Cannot start until the last chamber load is out |
| Last chamber load comes out (end of day) |   | 2026-06-22 | 2026-06-18 | Two chambers, three loads each, two days per load |
| First load into TC-2, then TCR-8 the next working day | 7 | 2026-06-11 | 2026-06-10 | Six days of loads per chamber; the second chamber runs one day behind the first, so seven in all |
| Bench test (Part A) starts, two benches | 1 | 2026-06-10 | 2026-06-09 | 4 hours each, 2 per bench per day, 4 a day: six days. A unit can go in a chamber the day after |
| Final assembly starts (David Harper) | 5 | 2026-06-03 | 2026-06-02 | Five days, whole lot handed over at the end of the fifth |
| Boards back at Rillito, and David's parts on the shelf | 1 | 2026-06-02 | 2026-06-01 | He needs parts the day before he starts |
| Old Pueblo starts the job | 15 | 2026-05-12 | 2026-05-11 | 15 working days, the fifteenth is the day we have the boards. In-circuit test is the last four |
| Complete kit on Old Pueblo's dock | 1 | 2026-05-11 | 2026-05-08 | They start the working day after the kit is complete |
| Op amps reach Old Pueblo (ordered 21 April, 13 working days) | 13 | 2026-05-08 | 2026-05-08 | This is the part that sets the pace. Arrives one working day before the latest kit date |
| Working days between op amps arriving and latest kit date |   | 1 |   | All the float there is in the job |
| Why one chamber does not work |   |   |   |   |
| With TC-2 only | Working days | Date |   | Working |
| Kit on dock, op amps being the last part | 13 | 2026-05-08 |   |   |
| Boards back | 15 | 2026-06-01 |   | Start next working day, 15 days |
| Final assembly done | 5 | 2026-06-08 |   |   |
| First load goes in | 2 | 2026-06-10 |   | Bench test day, then the chamber |
| Last of six loads out | 12 | 2026-06-26 |   | Six loads x 2 days |
| Final run done | 2 | 2026-06-30 |   |   |
| Ready to collect | 2 | 2026-07-02 |   |   |
| Working days late |   | 4 |   | Kit would have to be complete by 4 May, and the op amps cannot be here until 8 May |
| Day by day through test, on the latest dates (receivers numbered 1 to 24) |   |   |   |   |
| Date | Bench 1 and 2 | TC-2 | TCR-8 (rented) | Notes |
| 2026-06-10 | 1-4 |   |   | Sergio on one bench, the tech on the other |
| 2026-06-11 | 5-8 | 1-4, -20 C |   | TCR-8 set up by today |
| 2026-06-12 | 9-12 | 1-4, +55 C | 5-8, -20 C |   |
| 2026-06-15 | 13-16 | 9-12, -20 C | 5-8, +55 C |   |
| 2026-06-16 | 17-20 | 9-12, +55 C | 13-16, -20 C |   |
| 2026-06-17 | 21-24 | 17-20, -20 C | 13-16, +55 C |   |
| 2026-06-18 | Free | 17-20, +55 C | 21-24, -20 C | Benches free for a retest |
| 2026-06-19 | Closed | Closed | Closed |   |
| 2026-06-22 | Free | Free | 21-24, +55 C | Charge the 24 fitted packs |
| 2026-06-23 |   |   |   | Part C day 1: leak test, fit packs, start record in the yard, all 24 |
| 2026-06-24 |   |   |   | Part C day 2: stop at 24 hours, check records |
| 2026-06-25 |   |   |   | Pack and paperwork |
| 2026-06-26 |   |   |   | Pack and paperwork, ready to collect |

**Sheet: Test plan and gear**

| Test gear: what each test needs, and whether ours is good enough |   |   |   |   |   |
|---|---|---|---|---|---|
| QP-07: in calibration every day it is used, and uncertainty no more than a quarter of the tolerance. |   |   |   |   |   |
| Can our gear make the measurement? |   |   |   |   |   |
| Test | Gear | Allowed (a quarter) | What ours does | Good enough | Note |
| A1 supply current | DMM-3, DMM-4 | About 8 mA (quarter of the 203 to 235 mA window) | 0.2% + 2 counts, under 1 mA | Yes | Limit in the ATP must change from 190 to 235 mA |
| A2 gain at x1, 2.0 V | DMM-1 on 10 V range, VS-1 | 0.0125% | 0.0060% | Yes | 0.0035 + 0.0005 x 10/2.0 |
| A2 gain at x8, 250 mV | DMM-1 on 1 V range, VS-1 | 0.0125% | 0.0068% | Yes | 0.0040 + 0.0007 x 1/0.25 |
| A2 gain at x64, 32 mV direct | DMM-1 on 100 mV range | 0.0125% | 0.0159% | No | 0.0050 + 0.0035 x 100/32. Misses the quarter rule |
| A2 gain at x64, through DV-1 | DMM-1 on 10 V range at 3.2 V, then DV-1 100:1 | 0.0125% | 0.0101% added straight, 0.0071% root sum square | Yes | 0.0051 + 0.005. This is how to run it. No calibrator rental needed. The ATP says measure at the input, so it needs a line added |
| A3 noise, x64 | TN-1K terminations | - | The receiver measures itself | Yes | The lab has 60 Hz mains and this build has the 50 Hz notch, so pickup may read higher than on the pilots. Try it on the pilot first |
| A4 distortion, -100 dBc | DS-9, -116 dBc | -112 dBc source or better | -116 dBc | Yes | The receiver records it, so no audio analyzer. FG-1 and FG-2 at -62 dBc cannot do it |
| A5 common mode | FG-1, FG-2 at 50 Hz | - | 1% amplitude | Yes | Test frequency is 50 Hz on this build |
| A6, B2 timing, 1 us | FR-1, TI-1 | 250 ns | About 50 ns | Yes | Fed through the splitter, so every unit locks on its external port as the ATP asks |
| B1 gain at x1 | SB-4 internal reference | 0.0125% | 0.010% | Yes, if certified | SB-4 is not in the calibration register. See Assumptions |
| Part C leak test | LT-1, CP-8 | - | 0.001 psi | Yes, once calibrated | Cal runs out 19 June, test is 23 June |
| How many of each, with two benches and two chambers |   |   |   |   |   |
| Item | Two benches | Two chambers (four units each) | Total needed | Usable now | Get |
| TH-210 signal harness | 2 | 8 | 10 | 5 | Build 5 |
| TH-212 power/data harness | 2 | 8 | 10 | 6 | Build 4 |
| Antenna coax, 5 m | 2 | 8 | 10, and 1 for FR-1 | 6 | Buy 5 |
| IF-2 interface box | 2 | 2 | 4 | 4 | None |
| SB-4 scan box | 0 | 2 | 2 | 1 | Buy 1 |
| Supply | PS-1, PS-2 | PS-3, PS-4 | 4 | 4 | None |
| TN-1K termination pair | 2 | 0 | 2 | 2 | None |
| Chamber | 0 | 2 | 2 | 1 | Rent 1 |
| GPS signal at the receiver port |   |   |   |   |   |
| Step | Part | dB |   |   | Note |
| Antenna | AN-1 at the mast | 38 |   |   |   |
| Roof cable | 30 m coax | -5 |   |   |   |
| Splitter | TE-10, amplified 1:16 | 0 |   |   | Fed 5 V by FR-1 on port 1 |
| Lab cable | 5 m coax | -1.5 |   |   |   |
| At the port |   | 31.5 |   | Yes | Module wants 15 to 35 dB. Each port draws 3.3 V / 200 ohm = 16.5 mA, inside the 5 to 30 mA the firmware looks for |
| Test gear offers not taken |   |   |   |   |   |
| Offer | Item |   |   |   | Why not |
| TE-02 | Chamber TCR-32 |   |   |   | Needs 480 V and cooling water. We have neither |
| TE-03 | Chamber TCR-2 |   |   |   | Stops at -10 C and is too small. Test is at -20 C |
| TE-04 | Calibrator rental |   |   |   | DMM-1 with DV-1 already meets the rule at every gain |
| TE-05 | Audio analyzer rental |   |   |   | The receiver measures its own distortion; DS-9 is clean enough. Its -112 dB is worse than DS-9 anyway |
| TE-06 | New 6.5 digit DMM |   |   |   | Not needed if DMM-1 goes for cal now. 4-day lead, so it is the fallback if DMM-1 comes back failed |
| TE-07 | GPS repeater |   |   |   | Needs a licence to transmit on GPS in the US, does not reach inside a closed chamber, and tests the patch antenna, not the external port the ATP calls for |
| TE-08, TE-09 | 1:4 and 1:8 splitters |   |   |   | 11 ports needed. Two would have to be chained |
| TE-11 | Passive 1:16 splitter |   |   |   | All ports pass DC, so the receivers share the antenna current and fight FR-1's 5 V. Firmware could mark ports open and fall back to the patch |
| CAL-4 | Repair DMM-2 |   |   |   | 35 working days, and not needed |

**Sheet: Not used**

| Stock and offers set aside, with the reason |   |   |   |   |
|---|---|---|---|---|
| So nobody picks these by mistake. |   |   |   |   |
| Stock |   |   |   |   |
| RGI PN | Description | Quantity | Lot | Why it stays out of this build |
| 700-0110C | PCB, analog 4-ch, 6-layer, Rev C | 61 | L63428 | Rev C. ECO-0412: no use in product, bench and training only |
| 150-0223 | Cap 22 nF X7R 50 V 5% | 3900 | L61716 | X7R anti-alias cap, removed by ECO-0412 |
| 100-2672 | Res 26.7k 0.1% 10ppm thin film | 3140 | L61410 | 60 Hz notch. This order is 50 Hz |
| 100-1332 | Res 13.3k 0.1% 10ppm thin film | 1880 | L61375 | 60 Hz notch. This order is 50 Hz |
| 410-0305 | ADC, 4-ch simultaneous 24-bit delta-sigma, DS4132-I | 6 | L62341 | 6 allocated RMA 2291, 2294 (customer units) |
| 410-0251 | LDO +5.0 V low noise, CA7150P | 25 | L62268 | Allocated R4 service build |
| 150-0104 | Cap 100 nF C0G 50 V 1% | 400 | L61655 | Date code 2207. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 100-1001 | Res 1.00k 1% 100ppm | 395 | L61261 | Allocated R4 service build |
| 100-2491T | Res 2.49k 0.1% 10ppm thin film | 128 | L61394 | Allocated R4 service build |
| 150-0102 | Cap 1 nF C0G 50 V 1% | 519 | L61612 | Date code 2208. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 610-0120 | Conn, board-to-board 40-pos receptacle 1.27 mm | 44 | L62929 | Date code 2221. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 410-0401 | Microcontroller, 480 MHz, 2 MB flash | 10 | L62438 | Allocated R4 service build |
| 410-0440 | FPGA, small, timing | 26 | L62539 | Date code 2119. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 410-0461 | EEPROM 256 kbit SPI | 16 | L62598 | Allocated R4 service build |
| 500-0210 | GNSS timing module, L1, with ext antenna input | 9 | L62821 | Date code 2248. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 100-33R0 | Res 33R 1% 100ppm | 543 | L61427 | Allocated R4 service build |
| 200-2R2 | Inductor 2.2 uH 3 A shielded | 23 | L61870 | Allocated R4 service build |
| 610-0140 | Conn, SMA edge, 50R | 14 | L63056 | Date code 2213. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 610-0145 | Conn, microSD push-push, sealed | 25 | L63117 | Date code 2114. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 410-0510 | Isolated DC/DC module, +/-5 V 2 W, 9-36 V in | 14 | L62673 | On HOLD, failed incoming inspection, NCR 26-011 |
| 300-0320 | Schottky 40 V 3 A | 49 | L62057 | Date code 2134. Over 36 months old on 8 May 2026, Old Pueblo will refuse it |
| 100-1006 | Res 100M 5% high value thick film | 115 | L61366 | Allocated R4 service build |
| 410-0210 | Op amp, dual JFET-input precision, NV2810-2 | 14 | L62186 | Superseded for this build by NV2827-2. Do not mix the two |
| 300-0410 | TVS 6.5 V bidirectional, low leakage, NV6L5 | 110 | L62108 | Good parts, kept for service. One TVS type in the build |
| 100-1002T | Res 10.0k 0.1% 10ppm thin film | 90 | L61343 | Good parts, kept for service. One type in the build |
| 150-2506 | Cap 10 uF X7R 25 V 10% | 36 | L61791 | Good parts, kept for service. One type in the build |
| 420-0026 | TCXO 26 MHz 0.5 ppm 3.3 V | 9 | L62775 | Good parts, kept for service. One type in the build |
| 830-0151 | Battery pack BP-1, 4S2P | 40 | L63868 | BP-1 runs short at -20 C as it ages |
| 760-0230 | Battery door, standard | 30 | L63687 | Standard door. BP-2 needs the deep door kit |
| 760-0235 | Battery door gasket, standard | 52 | L63709 | Standard door gasket |
| 790-1020 | Screw, M4x20 captive SS | 86 | L63771 | Standard door screws. In the deep door kit |
| 790-1106 | Washer, sealing M4 | 43 | L63779 | Standard door washers. In the deep door kit |
| 840-0120 | Charger CH-2, dual bay, 120 VAC 60 Hz | 20 | L63876 | 120 V 60 Hz only. For our own charging, not to ship |
| 620-0401 | Line cord, C13 to NEMA 5-15P, 2 m | 66 | L63375 | US cord |
| 620-0403 | Line cord, C13 to AS/NZS 3112 (Type I), 2 m | 4 | L63389 | Type I, Australia and New Zealand. Not a Chilean outlet |
| Parts offers turned down |   |   |   |   |
| Offer | Part |   | Supplier | Why not |
| Q162 | NV2810-2, op amp, dual JFET, SOIC-8 (BOM part) |   | Norvane Semiconductor | 130 working days, and being wound down |
| Q163 | CA1171-2, op amp, dual ultra-low-noise, SOIC-8 |   | Meridian Components | Fails noise and DC error at 30 kohm |
| Q164 | TZ5540-2, op amp, dual zero-drift, SOIC-8 |   | Halvorsen Electronics | 5.5 V maximum supply, our rails are 10 V |
| Q166 | NV2827-2, op amp, dual JFET, SOIC-8 |   | Halvorsen Electronics | 22 working days. Misses the kit by eight |
| Q167 | CA4188-2, op amp, dual zero-drift 36 V, SOIC-8 |   | Calder Analog | 90 working days |
| Q177 | DS4132-I, ADC, TQFP-64 |   | ChipQuarry Trading | Broker, no maker's certificate. PO condition 4 |
| Q179 | DS4132-C, ADC, TQFP-64 |   | Meridian Components | 0 to +70 C grade. Site is -20 C |
| Q133 | 22 nF C0G 50 V 1% 1206 |   | Pacific Rim Passives | 45 working days |
| Q134 | 22 nF X7R 50 V 10% 1206 |   | Halvorsen Electronics | X7R, undoes ECO-0412 |
| Q144 | 10 uF X7R 25 V 10% 1210 |   | Pacific Rim Passives | 60 working days |
| Q145 | 10 uF X5R 25 V 10% 0805 |   | Halvorsen Electronics | No value given under DC, +85 C limit, and 0805 on 1210 pads |
| Q158 | NV6L5, TVS 6.5 V bidir low leakage, SMB |   | Norvane Semiconductor | 40 working days |
| Q159 | NV6S5, TVS 6.5 V bidir 600 W, SMB |   | Meridian Components | Leaks 2 uA, 60 mV of error at 30 kohm |
| Q108 | 10.0k 0.1% 10 ppm/C 0603 |   | Pacific Rim Passives | 50 working days |
| Q199 | TCXO 26 MHz 0.5 ppm 3.3 V, 5032 |   | Kestrel Frequency | 55 working days |
| Q190 | CA3320-T, buck 3.3 V 2 A, SOT-23-5 |   | Meridian Components | 35 working days |
| Q233 | PCB analog Rev D, 6-layer, 4-up panel, e-test |   | Saguaro Printed Circuits | Twice the price to arrive a week earlier than needed |
| Q235 | PCB analog Rev D, 6-layer, 4-up panel, e-test |   | Saguaro Printed Circuits | 20 working days. Misses the kit |
| Q250 | Battery pack BP-1, 4S2P |   | Volterra Pack | BP-1 runs short at -20 C as it ages |

… (4 more rows in the original file)

**Sheet: Assumptions**

| What I assumed, and who should confirm it |   |   |   |   |
|---|---|---|---|---|
|   | Assumed | If it is wrong | Who confirms | By |
| 1 | The site is on 220 V, 50 Hz with Type L outlets, so the 50 Hz notch and Type L cords. The PO says "to suit survey site" and gives Ollagüe, Chile. No one wrote the voltage, frequency or outlet down | The notch resistors are soldered in and cannot be changed in firmware | Susan Rivera, Tres Alamos | 2026-04-24 |
| 2 | We work to 30 kohm per electrode, -20 C, 14 hours, 312 nights, from Susan's letter | The op amp, TVS and pack calls rest on these | Susan Rivera | 2026-04-24 |
| 3 | Tres Alamos will take the BP-2 pack and deep door: 21 mm deeper, 0.22 kg heavier than BP-1, and 112.3 Wh | Over 100 Wh means full Class 9 freight. If it goes by air, loose packs must ship at 30% charge or less, and the agent may ask the same of packs with receivers | Susan Rivera and her freight agent | 2026-04-24 |
| 4 | Old Pueblo will take the kit on 8 to 11 May, with 4 boards short of the ADC, as their guide allows | No expedite before 6 July, so there is no second chance | Angela Ryan, Old Pueblo | 2026-04-24 |
| 5 | On 21 small chip lines the kit is our own lot plus one new strip of cut tape. The guide says "one piece per part number", which I read as one strip of cut tape | Order the larger quantity given in the note on each of those lines. All are 8 days or less, so they still arrive if changed by 27 April | Angela Ryan. Opal to ask on Monday, before ordering | 2026-04-20 |
| 6 | NV2827-2 behaves on our board as its data sheet says. Power and noise are calculated, not measured | Swap 8 into a pilot receiver as soon as they land and run A1, A3 and A4, plus noise with 30 kohm on the inputs. There is no other op amp that arrives in time | Sergio Burns, then Sven Ramirez when he is back on 11 May | 2026-05-12 |
| 7 | The SB-4 scan box reference is good to 0.01%. There is no calibration record for it in the register | Part B gain results would not stand under QP-07. Check it against DMM-1 once that is back, and keep the record | Amy Fields | 2026-05-15 |
| 8 | DMM-1 and LT-1 can be away from 21 April without stopping R4 or TX-5 work | Latest they can leave is 26 May and 10 June | Amy Fields | 2026-04-20 |
| 9 | Bench 2 has a terminal strip and network port for R8, and 5 m of coax reaches from the rack to both benches and both chambers | Join two coax (another 1.5 dB, still in range) or move the splitter | Sergio Burns | 2026-04-24 |
| 10 | The rented chamber comes with an L21-30 plug and fits north wall position 2 | An electrician is needed before 11 June | Copper State Test Rental | 2026-04-24 |
| 11 | Certificates exist for the stock lots going into the receivers | PO condition 4 covers stock as well as new buys | Opal Myers and stores | 2026-05-01 |
| 12 | Desiccant "seal date 02/2026" is the date it was sealed, not an expiry | Order 24 on Q242, 13 working days | David Harper | 2026-05-01 |
| 13 | Circuit board prices and quantities are per board, sold in fours | Read the wrong way round, we would get 56 panels | Saguaro Printed Circuits, on the order | 2026-04-21 |
| 14 | Spare boards ship as bare assemblies, without shield cans | 10 more shield cans cover the receivers only | Susan Rivera | 2026-05-01 |
| 15 | The label text can be changed to BP-2 before printing | Labels would not match the pack | Amy Fields | 2026-04-21 |
| 16 | Suppliers work the same closed days we do | Factory ADCs could slide a day or two; no effect on the spares | No one, for information |   |
