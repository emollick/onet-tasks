# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Phase2\_Award\_Memo.docx

[Open the file](output/Phase2_Award_Memo.docx) · Word document, 40 KB

**MEMO: Store LAN Phase 2 switch award**

*Confidential. Names store closures that are not yet announced.*

**To:** Theresa Dubois, VP, Infrastructure **From:** Manager, Store Technology Infrastructure **Date:** 22 May 2026  
**Reference:** WO-0061927, AFE-26-0388, RFQ 26-0417

##### What we are buying

Please sign for two purchase orders, released Monday 1 June, totaling **\$1,443,464.70** against the \$1,445,000 authorization. That leaves **\$1,535.30**. They equip 143 closets in 45 stores, and every wave reaches the Theodore dock by its date. All prices are firm quotes good to 30 June. Freight is inside Gulf Meridian's prices and a fixed 1.5% at Calloway.

| **Supplier**  | **What it covers**                                    | **Chassis** | **Equipment**      | **5-yr support** | **Freight**     | **Total**          |
|---------------|-------------------------------------------------------|-------------|--------------------|------------------|-----------------|--------------------|
| Gulf Meridian | All of Wave 1; KX4324U and KX4348U chassis for Wave 2 | 94          | \$503,060.00       | \$74,825.00      | Included        | \$577,885.00       |
| Calloway      | Rest of Wave 2; all of Waves 3 and 4; spares          | 146         | \$749,980.00       | \$104,350.00     | \$11,249.70     | \$865,579.70       |
| **Total**     | **228 installed, 12 spare**                           | **240**     | **\$1,253,040.00** | **\$179,175.00** | **\$11,249.70** | **\$1,443,464.70** |

The parts are 5 KX4324P, 83 KX4324U, 88 KX4348P and 64 KX4348U chassis, 196 PS-715 and 155 PS-1100 supplies, 392 optics and 173 stacking cables. The workbook gives the kit and the reason for every closet.

##### Why this award

All figures below price the same 240-chassis order, delivered, without sales tax or Norvale's trade-in credit.

| **Arrangement**                               | **Total**   | **Against \$1,445,000** | **Dock dates**                                |
|-----------------------------------------------|-------------|-------------------------|-----------------------------------------------|
| **Gulf Meridian and Calloway (award)**        | \$1,443,465 | Inside by \$1,535       | All met                                       |
| Gulf Meridian alone                           | \$1,520,209 | Over by \$75,209        | All met                                       |
| Calloway alone                                | \$1,368,185 | Inside                  | Wave 1 38 days late, Wave 2 7 days late       |
| Norvale alone (freight at its 2.2% estimate)  | \$1,331,659 | Inside                  | Waves 1, 2 and 3 late, by 73, 42 and 14 days  |
| Gulf Meridian and Norvale, best on-time split | \$1,461,013 | Over by \$16,013        | Met, with no days to spare on Wave 2 supplies |

Only Gulf Meridian holds stock, so only it can make the 26 June dock date, and its set-aside covers every Wave 1 part. Calloway needs nine weeks for the two models with high-power (802.3bt) ports, which puts them on the dock a week after the 27 July Wave 2 date. Gulf Meridian therefore supplies those too. Calloway is cheaper for everything else and can deliver it on time. At 146 chassis it earns its 140–199 price level. If we later cut that order below 140, Calloway re-invoices at the higher prices.

##### Marcus Evans's power supply recommendation: not taken

Marcus proposes one PS-715 in every chassis because his pilot stores never drew more than 41% of budget, with about half the new APs hung. The switch does not budget on draw. It reserves the full wattage of each device's PoE class for as long as the device is connected. Store 110 already shows the result: after the 19 March power blip its MDF refused two cameras and an AP, though its peak draw was 35% of budget.

Under his rule, 26 of our 143 closets would refuse power to some devices on day one and 28 more would fall short of the 20% allowance. In the other 23, all MDFs, one failed supply would take a whole chassis down. One PS-715 per chassis is right in the remaining 66 closets, and that is what they get. His rule would free about \$58,000. Class wattages are the IEEE 802.3 values (an assumption: the data sheet does not list them). Stores 101 and 110 still run on single PS-715s and need their own fix, outside this order.

##### Departures

| **From**                                                                        | **What we are doing**                                                                                                   | **Reason**                                                                                                                                                                                                                  |
|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Standard 4.2 (shall): 10 Gb/s uplinks. **Your signature grants the exception.** | 1 Gb/s uplinks at four fuel kiosks: stores 135, 236, 318 and 330                                                        | Their OM1 fibre runs 234 to 258 m; 10 Gb/s stops at 220 m. The 1 Gb/s limit is 275 m, assuming 200 MHz·km fibre; Marcus Evans should test all four runs by 31 July. New fibre is outside this authorization.                |
| Standard 5.2 (should): spares at 10% of installed, 25 chassis                   | 12 spares: 1 KX4324P, 4 KX4324U, 4 KX4348P, 3 KX4348U. On the dock 24 August                                            | All 25 would bring the total to \$1,521,449. Spares are a target, not a requirement, so the cut falls there. Every chassis has five-year next-business-day replacement, which is the only cover until the spares land.      |
| Cutover calendar: 48 stores                                                     | Cancel three nights: 306 (18 Aug), 126 (22 Sep), 215 (21 Oct). This saves about \$90,000. The other 45 nights stand     | 306 closes 29 August. 126 is sold; it closes on 2 October and its equipment goes to the buyer. 215 moves on 16 January to a building with its own LAN budget; the old store runs on KX2900 for 15 days past end of support. |
| RFQ 26-0417 quantities                                                          | 228 installed chassis, not 202. Adds KX4324U, PS-1100, stacking cables, and LRM, LR and SX optics, all blank in the RFQ | The order follows the survey and the standard. The RFQ's SR optics would not reach on 68 of the 98 fibre runs.                                                                                                              |

Store 412 stays in. Its lease decision is not due until November and the lease runs to May 2027. If it closes, its four chassis become spares.

##### What has to happen for Wave 1

| **By**      | **Who**                         | **What**                                                                                                                                                                                                                                             |
|-------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri 29 May  | Theresa Dubois                  | Sign this memo, including the exception to 4.2.                                                                                                                                                                                                      |
| Fri 29 May  | Cheryl Watkins                  | Get Gulf Meridian's written confirmation of the set-aside stock and a 22 June delivery.                                                                                                                                                              |
| Mon 1 June  | Cheryl Watkins                  | Release both orders. Send Gulf Meridian our direct pay permit so its quoted 10% tax comes off. **Last workable date: Gulf Meridian must have its order by close of business Friday 5 June.** After that the stock is released and 26 June is missed. |
| Fri 5 June  | P. Duncan                       | Reissue the calendar without stores 126, 215 and 306. Associates at 306 are told on 1 June, so not before then.                                                                                                                                      |
| Fri 26 June | P. Duncan                       | Brief the manager of store 406, the one Wave 1 store not yet briefed.                                                                                                                                                                                |
| Fri 26 June | Store Technology Infrastructure | Count all Wave 1 kit at Dock 14 against the order. With the order received on 1 June, delivery is due 22 June, which leaves four days to fix a shortage.                                                                                             |
| Fri 26 June | Marcus Evans                    | Pull four rack power strips from van stock for the MDFs at 115, 147, 218 and 406. Each gets six power cords and has four outlets. I assume van stock holds them; they are not on these orders. Five more MDFs need them in Waves 2 and 4.            |
| Fri 10 July | Marcus Evans                    | Image, label and kit all 11 stores. First cutover is store 221 on Monday 13 July.                                                                                                                                                                    |

**Approved, including the exception to STD-NET-014 clause 4.2:**

Theresa Dubois \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Phase2\_Purchase\_Workbook.xlsx

[Open the file](output/Phase2_Purchase_Workbook.xlsx) · Excel workbook, 164 KB

**Sheet: Summary**

| Store LAN Phase 2: purchase workbook |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO-0061927. AFE-26-0388. Orders release Monday 1 June 2026. |   |   |   |   |   |   |   |
| Purchase order | Supplier | What it covers | Chassis | Equipment | Support | Freight | Total |
| PO 1 | Gulf Meridian | All of Wave 1, and the KX4324U and KX4348U chassis for Wave 2 | 94 | 503060 | 74825 | 0 | 577885 |
| PO 2 | Calloway | Everything else for Wave 2, all of Waves 3 and 4, and 12 spares | 146 | 749980 | 104350 | 11249.7 | 865580 |
| Total |   |   | 240 | 1253040 | 179175 | 11249.7 | 1,443,464.70 |
|   |   |   |   |   |   | Authorized | 1445000 |
|   |   |   |   |   |   | Left | 1535.3 |
| Wave | Dock date | Stores and closets | Chassis | First cutover |   |   |   |
| Wave 1 | 2026-06-26 | 11 stores, 37 closets | 58 | 2026-07-13 |   |   |   |
| Wave 2 | 2026-07-27 | 12 stores, 36 closets | 59 | 2026-08-10 |   |   |   |
| Wave 3 | 2026-08-24 | 11 stores, 34 closets | 53 | 2026-09-08 |   |   |   |
| Wave 4 | 2026-09-21 | 11 stores, 36 closets | 58 | 2026-10-05 |   |   |   |
| Spares | 2026-08-24 | With the Wave 3 delivery | 12 |   |   |   |   |
| Total |   | 45 stores, 143 closets | 240 |   |   |   |   |
| One PS-715 per chassis everywhere, tested on the closets we are ordering for |   |   |   |   |   |   |   |
| Closets |   | Result |   |   |   |   |   |
| 26 |   | Devices would be refused power on day one |   |   |   |   |   |
| 28 |   | Would power up, but short of the 20% allowance |   |   |   |   |   |
| 23 |   | MDF would have the watts, but nothing left if its one supply fails |   |   |   |   |   |
| 66 |   | Works. One PS-715 per chassis is what we are ordering |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |
| PO Lines |   | Both purchase orders, line by line, for keying |   |   |   |   |   |
| Closet Lookup |   | Pick a closet, see what it gets and why |   |   |   |   |   |
| Closets |   | One row per closet: kit, ports, PoE, fibre, reason |   |   |   |   |   |
| Order by Wave |   | Quantities by part and wave, spares, and the RFQ beside them |   |   |   |   |   |
| Supplier Comparison |   | The three suppliers, delivery test, stock, and seven splits |   |   |   |   |   |
| Split Workings |   | Quantities and prices behind each case |   |   |   |   |   |
| Supplier Prices |   | Quoted prices, levels, lead times, stock |   |   |   |   |   |
| Chassis Loading |   | Devices on each chassis, with its PoE load |   |   |   |   |   |
| Endpoints |   | Survey counts by closet |   |   |   |   |   |
| Reference |   | Device watts, chassis budgets, fibre limits |   |   |   |   |   |
| Checks &amp; Assumptions |   | Reconciliations, and what each figure rests on |   |   |   |   |   |
| Blue figures are inputs taken from the source files or sizing decisions. Black figures are formulas. |   |   |   |   |   |   |   |

**Sheet: PO Lines**

| Purchase order lines |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| AFE-26-0388. One purchase order per supplier, deliveries scheduled by wave. Release Monday 1 June 2026. Key from this sheet. |   |   |   |   |   |   |   |   |   |   |
|   |   | PO 1 |   |   | PO 2 |   |   |   |   |   |
| Supplier |   | Gulf Meridian Network Supply |   |   | Calloway Data Supply |   |   |   |   |   |
| Quote |   | 26-5093, 7 May 2026, valid to 30 June 2026 |   |   | CDS-Q-118834, 6 May 2026, valid to 30 June 2026 |   |   |   |   |   |
| Supplier contact |   | Nicole Perry, 251-555-0177 |   |   | Amy Turner, 205-555-0142 |   |   |   |   |   |
| Must be received by |   | Close of business Friday 5 June 2026 (stock hold ends) |   |   | Monday 15 June 2026 (last date that still makes Wave 2) |   |   |   |   |   |
| Chassis price level |   | One price at any quantity |   |   | 140-199 chassis (146 on this order) |   |   |   |   |   |
| Payment and freight |   | Net 30. FOB destination, freight included |   |   | Net 45. FOB origin, prepaid and added at 1.5% of equipment |   |   |   |   |   |
| Tax |   | None on the order. Send direct pay permit copy with the PO so the quoted 10% line comes off |   |   | None on the order. Direct pay permit accepted |   |   |   |   |   |
| Ship to |   | Rusk-Tillman Staging, Theodore Distribution Center, Dock 14, 6150 Rangeline Service Rd, Theodore, AL 36582 |   |   | Same |   |   |   |   |   |
| Charge to |   | 4410-IT-STORE / 15720 |   |   | 4410-IT-STORE / 15720 |   |   |   |   |   |
| PO 1: Gulf Meridian |   |   |   |   |   |   |   |   |   |   |
| PO | Line | Supplier | Part | Description | Quantity | Unit price | Extended | Wave | Dock date | Expected arrival |
| PO 1 | 1 | Gulf Meridian Network Supply | KX4324P | KX4300 24-port 1G PoE+, 4x SFP+ | 1 | 2268 | 2268 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 2 | Gulf Meridian Network Supply | KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ | 21 | 3885 | 81585 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 3 | Gulf Meridian Network Supply | KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 21 | 3742 | 78582 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 4 | Gulf Meridian Network Supply | KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 15 | 6195 | 92925 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 5 | Gulf Meridian Network Supply | PS-715 | 715 W AC supply | 48 | 345 | 16560 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 6 | Gulf Meridian Network Supply | PS-1100 | 1100 W AC supply | 36 | 548 | 19728 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 7 | Gulf Meridian Network Supply | CAB-STK1 | StackLink cable, 1 m (each) | 38 | 82 | 3116 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 8 | Gulf Meridian Network Supply | SFP-10G-SR | 10GBASE-SR SFP+, LC | 20 | 171 | 3420 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 9 | Gulf Meridian Network Supply | SFP-10G-LRM | 10GBASE-LRM SFP+, LC | 76 | 322 | 24472 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 10 | Gulf Meridian Network Supply | SFP-10G-LR | 10GBASE-LR SFP+, LC | 8 | 448 | 3584 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 11 | Gulf Meridian Network Supply | SUP5-NBD-KX4324P | 5 yr NBD advance replacement, KX4324P | 1 | 430 | 430 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 12 | Gulf Meridian Network Supply | SUP5-NBD-KX4324U | 5 yr NBD advance replacement, KX4324U | 21 | 690 | 14490 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 13 | Gulf Meridian Network Supply | SUP5-NBD-KX4348P | 5 yr NBD advance replacement, KX4348P | 21 | 675 | 14175 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 14 | Gulf Meridian Network Supply | SUP5-NBD-KX4348U | 5 yr NBD advance replacement, KX4348U | 15 | 1030 | 15450 | 1 | 2026-06-26 | 2026-06-22 |
| PO 1 | 15 | Gulf Meridian Network Supply | FREIGHT | Inbound freight, Wave 1, included in prices | 1 | 0 | 0 | 1 | 2026-06-26 |   |
| PO 1 | 16 | Gulf Meridian Network Supply | KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ | 20 | 3885 | 77700 | 2 | 2026-07-27 | 2026-07-20 |
| PO 1 | 17 | Gulf Meridian Network Supply | KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 16 | 6195 | 99120 | 2 | 2026-07-27 | 2026-07-20 |
| PO 1 | 18 | Gulf Meridian Network Supply | SUP5-NBD-KX4324U | 5 yr NBD advance replacement, KX4324U | 20 | 690 | 13800 | 2 | 2026-07-27 | 2026-07-20 |
| PO 1 | 19 | Gulf Meridian Network Supply | SUP5-NBD-KX4348U | 5 yr NBD advance replacement, KX4348U | 16 | 1030 | 16480 | 2 | 2026-07-27 | 2026-07-20 |
| PO 1 | 20 | Gulf Meridian Network Supply | FREIGHT | Inbound freight, Wave 2, included in prices | 1 | 0 | 0 | 2 | 2026-07-27 |   |
|   |   |   | Equipment |   |   |   | 503060 |   |   |   |
|   |   |   | Support, five years prepaid |   |   |   | 74825 |   |   |   |
|   |   |   | Freight |   |   |   | 0 |   |   |   |
|   |   |   | PO 1 total, Gulf Meridian |   |   |   | 577885 |   |   |   |
| PO 2: Calloway |   |   |   |   |   |   |   |   |   |   |
| PO | Line | Supplier | Part | Description | Quantity | Unit price | Extended | Wave | Dock date | Expected arrival |
| PO 2 | 1 | Calloway Data Supply | KX4324P | KX4300 24-port 1G PoE+, 4x SFP+ | 1 | 2044 | 2044 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 2 | Calloway Data Supply | KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 22 | 3366 | 74052 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 3 | Calloway Data Supply | PS-715 | 715 W AC supply | 49 | 318 | 15582 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 4 | Calloway Data Supply | PS-1100 | 1100 W AC supply | 37 | 506 | 18722 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 5 | Calloway Data Supply | CAB-STK1 | StackLink cable, 1 m (each) | 43 | 74 | 3182 | 2 | 2026-07-27 | 2026-06-29 |
| PO 2 | 6 | Calloway Data Supply | SFP-10G-SR | 10GBASE-SR SFP+, LC | 32 | 148 | 4736 | 2 | 2026-07-27 | 2026-06-29 |
| PO 2 | 7 | Calloway Data Supply | SFP-10G-LRM | 10GBASE-LRM SFP+, LC | 44 | 284 | 12496 | 2 | 2026-07-27 | 2026-06-29 |
| PO 2 | 8 | Calloway Data Supply | SFP-10G-LR | 10GBASE-LR SFP+, LC | 20 | 396 | 7920 | 2 | 2026-07-27 | 2026-06-29 |
| PO 2 | 9 | Calloway Data Supply | SUP5-NBD-KX4324P | 5 yr NBD advance replacement, KX4324P | 1 | 405 | 405 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 10 | Calloway Data Supply | SUP5-NBD-KX4348P | 5 yr NBD advance replacement, KX4348P | 22 | 640 | 14080 | 2 | 2026-07-27 | 2026-07-13 |
| PO 2 | 11 | Calloway Data Supply | FREIGHT | Inbound freight, Wave 2, 1.5% of equipment | 1 | 2081.01 | 2081.01 | 2 | 2026-07-27 |   |
| PO 2 | 12 | Calloway Data Supply | KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ | 18 | 3494 | 62892 | 3 | 2026-08-24 | 2026-08-03 |
| PO 2 | 13 | Calloway Data Supply | KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 19 | 3366 | 63954 | 3 | 2026-08-24 | 2026-07-13 |
| PO 2 | 14 | Calloway Data Supply | KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 16 | 5578 | 89248 | 3 | 2026-08-24 | 2026-08-03 |
| PO 2 | 15 | Calloway Data Supply | PS-715 | 715 W AC supply | 48 | 318 | 15264 | 3 | 2026-08-24 | 2026-07-13 |
| PO 2 | 16 | Calloway Data Supply | PS-1100 | 1100 W AC supply | 27 | 506 | 13662 | 3 | 2026-08-24 | 2026-07-13 |
| PO 2 | 17 | Calloway Data Supply | CAB-STK1 | StackLink cable, 1 m (each) | 38 | 74 | 2812 | 3 | 2026-08-24 | 2026-06-29 |
| PO 2 | 18 | Calloway Data Supply | SFP-10G-SR | 10GBASE-SR SFP+, LC | 32 | 148 | 4736 | 3 | 2026-08-24 | 2026-06-29 |
| PO 2 | 19 | Calloway Data Supply | SFP-10G-LRM | 10GBASE-LRM SFP+, LC | 48 | 284 | 13632 | 3 | 2026-08-24 | 2026-06-29 |
| PO 2 | 20 | Calloway Data Supply | SFP-10G-LR | 10GBASE-LR SFP+, LC | 4 | 396 | 1584 | 3 | 2026-08-24 | 2026-06-29 |

… (42 more rows in the original file)

**Sheet: Closet Lookup**

| Closet lookup |   |
|---|---|
| Pick a closet in the yellow cell. Optics for each link are shown on the IDF or kiosk, not the MDF. |   |
| Closet | 0115-MDF |
| Store | 115 |
| Location | Daphne - Hwy 98, AL |
| Type | MDF |
| Wave | 1 |
| Cutover | 2026-07-14 |
| Status | Order |
| KX4324P | 0 |
| KX4324U | 1 |
| KX4348P | 2 |
| KX4348U | 0 |
| Chassis total | 3 |
| Supplies per chassis | 2 |
| Supply model | PS-1100 |
| PS-715 | 0 |
| PS-1100 | 6 |
| SFP-10G-SR | 0 |
| SFP-10G-LRM | 0 |
| SFP-10G-LR | 0 |
| SFP-1G-SX | 0 |
| CAB-STK1 | 3 |
| Devices | 84 |
| Ports needed (x1.20) | 101 |
| Ports ordered | 120 |
| Devices needing bt ports | 8 |
| bt ports ordered | 8 |
| Reserved by switch | 874.2 |
| Needed (x1.20) | 1049.04 |
| Budget counted (MDF: one supply lost) | 2440 |
| Fullest chassis: need as % of its budget | 0.5625 |
| Power cords (quad has 4) | 6 |
| Circuit load, A, estimate (limit 16) | 14.4148 |
| Fibre | - |
| Route, ft | - |
| Route, m | - |
| Optic | - |
| Distance limit, m | - |
| Link speed, Gb/s | - |
| Checks | OK |
| One PS-715 per chassis (M. Evans) | No: short of the 20% allowance |
| Why | 84 devices need 101 ports, 8 of them on bt ports. An MDF has at least two chassis; 96 ports is the most two can give, so three: KX4324U + 2 x KX4348P is the lowest-cost fit. Two PS-1100 each: budgets are not shared between chassis, and on one PS-715 the chassis carrying the bt devices falls short. |

**Sheet: Closets**

| What each closet gets, and why |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per surveyed closet, 152 rows. Grey rows are stores withdrawn from Phase 2: nothing is ordered for them. The four optics for a link are all shown on the IDF or kiosk row: two fit there and two in the MDF. bt = 802.3bt high-power port, needed by Wi-Fi 7 APs and PTZ cameras. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet |   |   |   |   |   |   | What it gets: chassis |   |   |   |   | Power supplies |   |   |   |
| Closet | Store | Location | Type | Wave | Cutover | Status | KX4324P | KX4324U | KX4348P | KX4348U | Chassis total | Supplies per chassis | Supply model | PS-715 | PS-1100 |
| 0104-MDF | 104 | Mobile - Government St, AL | MDF | 4 | 2026-10-13 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-1100 | 0 | 4 |
| 0104-IDF1 | 104 | Mobile - Government St, AL | IDF1 | 4 | 2026-10-13 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0104-IDF2 | 104 | Mobile - Government St, AL | IDF2 | 4 | 2026-10-13 | Order | 1 | 0 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0107-MDF | 107 | Mobile - Moffett Rd, AL | MDF | 2 | 2026-08-26 | Order | 1 | 0 | 1 | 1 | 3 | 2 | PS-1100 | 0 | 6 |
| 0107-IDF1 | 107 | Mobile - Moffett Rd, AL | IDF1 | 2 | 2026-08-26 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0107-IDF2 | 107 | Mobile - Moffett Rd, AL | IDF2 | 2 | 2026-08-26 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0107-FUEL | 107 | Mobile - Moffett Rd, AL | Fuel kiosk | 2 | 2026-08-26 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0109-MDF | 109 | Saraland - Hwy 43, AL | MDF | 3 | 2026-09-09 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-715 | 4 | 0 |
| 0109-IDF1 | 109 | Saraland - Hwy 43, AL | IDF1 | 3 | 2026-09-09 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0112-MDF | 112 | Theodore - Hwy 90, AL | MDF | 4 | 2026-10-06 | Order | 0 | 1 | 2 | 0 | 3 | 2 | PS-715 | 6 | 0 |
| 0112-IDF1 | 112 | Theodore - Hwy 90, AL | IDF1 | 4 | 2026-10-06 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0112-IDF2 | 112 | Theodore - Hwy 90, AL | IDF2 | 4 | 2026-10-06 | Order | 1 | 0 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0112-FUEL | 112 | Theodore - Hwy 90, AL | Fuel kiosk | 4 | 2026-10-06 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0115-MDF | 115 | Daphne - Hwy 98, AL | MDF | 1 | 2026-07-14 | Order | 0 | 1 | 2 | 0 | 3 | 2 | PS-1100 | 0 | 6 |
| 0115-IDF1 | 115 | Daphne - Hwy 98, AL | IDF1 | 1 | 2026-07-14 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0115-IDF2 | 115 | Daphne - Hwy 98, AL | IDF2 | 1 | 2026-07-14 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0115-FUEL | 115 | Daphne - Hwy 98, AL | Fuel kiosk | 1 | 2026-07-14 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0118-MDF | 118 | Fairhope - Greeno Rd, AL | MDF | 3 | 2026-10-01 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-1100 | 0 | 4 |
| 0118-IDF1 | 118 | Fairhope - Greeno Rd, AL | IDF1 | 3 | 2026-10-01 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-1100 | 0 | 2 |
| 0118-IDF2 | 118 | Fairhope - Greeno Rd, AL | IDF2 | 3 | 2026-10-01 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0118-FUEL | 118 | Fairhope - Greeno Rd, AL | Fuel kiosk | 3 | 2026-10-01 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0121-MDF | 121 | Foley - Hwy 59, AL | MDF | 2 | 2026-08-10 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-715 | 4 | 0 |
| 0121-IDF1 | 121 | Foley - Hwy 59, AL | IDF1 | 2 | 2026-08-10 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0123-MDF | 123 | Gulf Shores - Fort Morgan Rd, AL | MDF | 3 | 2026-09-08 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-715 | 4 | 0 |
| 0123-IDF1 | 123 | Gulf Shores - Fort Morgan Rd, AL | IDF1 | 3 | 2026-09-08 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0126-MDF | 126 | Bay Minette - Hand Ave, AL | MDF | 3 | - | Withdrawn | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 |
| 0126-IDF1 | 126 | Bay Minette - Hand Ave, AL | IDF1 | 3 | - | Withdrawn | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 |
| 0126-FUEL | 126 | Bay Minette - Hand Ave, AL | Fuel kiosk | 3 | - | Withdrawn | 0 | 0 | 0 | 0 | 0 | 0 | - | 0 | 0 |
| 0129-MDF | 129 | Atmore - Nashville Ave, AL | MDF | 2 | 2026-08-11 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-715 | 4 | 0 |
| 0129-IDF1 | 129 | Atmore - Nashville Ave, AL | IDF1 | 2 | 2026-08-11 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-1100 | 0 | 2 |
| 0129-IDF2 | 129 | Atmore - Nashville Ave, AL | IDF2 | 2 | 2026-08-11 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0129-FUEL | 129 | Atmore - Nashville Ave, AL | Fuel kiosk | 2 | 2026-08-11 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0132-MDF | 132 | Brewton - Douglas Ave, AL | MDF | 2 | 2026-08-31 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-1100 | 0 | 4 |
| 0132-IDF1 | 132 | Brewton - Douglas Ave, AL | IDF1 | 2 | 2026-08-31 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0132-IDF2 | 132 | Brewton - Douglas Ave, AL | IDF2 | 2 | 2026-08-31 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0132-FUEL | 132 | Brewton - Douglas Ave, AL | Fuel kiosk | 2 | 2026-08-31 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0135-MDF | 135 | Jackson - College Ave, AL | MDF | 4 | 2026-10-12 | Order | 0 | 1 | 2 | 0 | 3 | 2 | PS-715 | 6 | 0 |
| 0135-IDF1 | 135 | Jackson - College Ave, AL | IDF1 | 4 | 2026-10-12 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0135-IDF2 | 135 | Jackson - College Ave, AL | IDF2 | 4 | 2026-10-12 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0135-FUEL | 135 | Jackson - College Ave, AL | Fuel kiosk | 4 | 2026-10-12 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0138-MDF | 138 | Citronelle - State St, AL | MDF | 2 | 2026-09-01 | Order | 0 | 1 | 1 | 0 | 2 | 2 | PS-715 | 4 | 0 |
| 0138-IDF1 | 138 | Citronelle - State St, AL | IDF1 | 2 | 2026-09-01 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0138-IDF2 | 138 | Citronelle - State St, AL | IDF2 | 2 | 2026-09-01 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0138-FUEL | 138 | Citronelle - State St, AL | Fuel kiosk | 2 | 2026-09-01 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0141-MDF | 141 | Bayou La Batre - Wintzell Ave, AL | MDF | 1 | 2026-07-23 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-1100 | 0 | 4 |
| 0141-IDF1 | 141 | Bayou La Batre - Wintzell Ave, AL | IDF1 | 1 | 2026-07-23 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0141-FUEL | 141 | Bayou La Batre - Wintzell Ave, AL | Fuel kiosk | 1 | 2026-07-23 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0144-MDF | 144 | Andalusia - Three Notch St, AL | MDF | 4 | 2026-10-14 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-715 | 4 | 0 |
| 0144-IDF1 | 144 | Andalusia - Three Notch St, AL | IDF1 | 4 | 2026-10-14 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-1100 | 0 | 2 |
| 0144-FUEL | 144 | Andalusia - Three Notch St, AL | Fuel kiosk | 4 | 2026-10-14 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0147-MDF | 147 | Enterprise - Boll Weevil Cir, AL | MDF | 1 | 2026-07-30 | Order | 0 | 1 | 2 | 0 | 3 | 2 | PS-715 | 6 | 0 |
| 0147-IDF1 | 147 | Enterprise - Boll Weevil Cir, AL | IDF1 | 1 | 2026-07-30 | Order | 0 | 0 | 0 | 1 | 1 | 1 | PS-1100 | 0 | 1 |
| 0147-IDF2 | 147 | Enterprise - Boll Weevil Cir, AL | IDF2 | 1 | 2026-07-30 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |
| 0150-MDF | 150 | Dothan - Ross Clark Cir, AL | MDF | 2 | 2026-08-24 | Order | 0 | 0 | 1 | 1 | 2 | 2 | PS-1100 | 0 | 4 |
| 0150-IDF1 | 150 | Dothan - Ross Clark Cir, AL | IDF1 | 2 | 2026-08-24 | Order | 0 | 1 | 1 | 0 | 2 | 1 | PS-715 | 2 | 0 |
| 0150-FUEL | 150 | Dothan - Ross Clark Cir, AL | Fuel kiosk | 2 | 2026-08-24 | Order | 0 | 1 | 0 | 0 | 1 | 1 | PS-715 | 1 | 0 |

… (97 more rows and more columns in the original file)

**Sheet: Order by Wave**

| Order quantities by part and by wave |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counted from the Closets sheet. RFQ 26-0417 quantities are shown for comparison only. |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Wave 1 | Wave 2 | Wave 3 | Wave 4 | Spares | Total order | RFQ estimate | Order less RFQ | Why it differs from the RFQ |
| KX4324P | KX4300 24-port 1G PoE+, 4x SFP+ | 1 | 1 | 0 | 2 | 1 | 5 | 25 | -20 | RFQ put one in each kiosk. Every kiosk has a Wi-Fi 7 AP, which needs a bt port this model does not have. |
| KX4324U | KX4300 24-port, 16x 1G PoE+ / 8x multigig bt, 4x SFP+ | 21 | 20 | 18 | 20 | 4 | 83 | 0 | 83 | Not in the RFQ. The smallest chassis with bt ports: kiosks, small IDFs, and the second chassis in larger IDFs. |
| KX4348P | KX4300 48-port 1G PoE+, 4x SFP+ | 21 | 22 | 19 | 22 | 4 | 88 | 53 | 35 | RFQ used one chassis per 48 devices. The order allows 20% more ports than devices. |
| KX4348U | KX4300 48-port, 36x 1G PoE+ / 12x multigig bt, 4x SFP+ | 15 | 16 | 16 | 14 | 3 | 64 | 124 | -60 | RFQ put one in every closet with APs. A KX4324U does the job for less in more than half of them. |
| PS-715 | 715 W AC supply | 48 | 49 | 48 | 51 | 0 | 196 | 298 | -102 | RFQ assumed one per IDF chassis and two in the MDF, whatever the load. |
| PS-1100 | 1100 W AC supply | 36 | 37 | 27 | 31 | 24 | 155 | 0 | 155 | Not in the RFQ. Needed where one PS-715 cannot cover the class reservations. |
| CAB-STK1 | StackLink cable, 1 m (each) | 38 | 43 | 38 | 42 | 12 | 173 | 0 | 173 | Left out of the RFQ. Every closet with two or more chassis is stacked in a closed ring. |
| SFP-10G-SR | 10GBASE-SR SFP+, LC | 20 | 32 | 32 | 36 | 0 | 120 | 416 | -296 | RFQ used SR everywhere. SR reaches 33 m on OM1 and 82 m on OM2; only the OM3 runs qualify. |
| SFP-10G-LRM | 10GBASE-LRM SFP+, LC | 76 | 44 | 48 | 52 | 0 | 220 | 0 | 220 | OM1 and OM2 runs up to 220 m. |
| SFP-10G-LR | 10GBASE-LR SFP+, LC | 8 | 20 | 4 | 4 | 0 | 36 | 0 | 36 | Single-mode kiosk runs. |
| SFP-1G-SX | 1000BASE-SX SFP, LC | 0 | 0 | 8 | 8 | 0 | 16 | 0 | 16 | Four kiosk runs on OM1 beyond 220 m. |
| SUP5-NBD-KX4324P | 5 yr NBD advance replacement, KX4324P | 1 | 1 | 0 | 2 | 1 | 5 | 25 | -20 | One per chassis, spares included. |
| SUP5-NBD-KX4324U | 5 yr NBD advance replacement, KX4324U | 21 | 20 | 18 | 20 | 4 | 83 | 0 | 83 | One per chassis, spares included. |
| SUP5-NBD-KX4348P | 5 yr NBD advance replacement, KX4348P | 21 | 22 | 19 | 22 | 4 | 88 | 53 | 35 | One per chassis, spares included. |
| SUP5-NBD-KX4348U | 5 yr NBD advance replacement, KX4348U | 15 | 16 | 16 | 14 | 3 | 64 | 124 | -60 | One per chassis, spares included. |
| Chassis |   | 58 | 59 | 53 | 58 | 12 | 240 | 202 | 38 |   |
| Spare pool |   |   |   |   |   |   |   |   |   |   |
| Model | Basis | Installed | 10% rounded up (clause 5.2) | Ordered | Short of target | Covers |   |   |   |   |
| KX4324P | Each spare carries two PS-1100 and one CAB-STK1 | 4 | 1 | 1 | 0 | KX4324P |   |   |   |   |
| KX4324U | Each spare carries two PS-1100 and one CAB-STK1 | 79 | 8 | 4 | 4 | KX4324U and, if needed, KX4324P |   |   |   |   |
| KX4348P | Each spare carries two PS-1100 and one CAB-STK1 | 84 | 9 | 4 | 5 | KX4348P |   |   |   |   |
| KX4348U | Each spare carries two PS-1100 and one CAB-STK1 | 61 | 7 | 3 | 4 | KX4348U and, if needed, KX4348P |   |   |   |   |
| Total |   | 228 | 25 | 12 | 13 |   |   |   |   |   |
| Twelve is the most spares that fit the authorization with three or more of each main model. Spares land with Wave 3 on 24 August, ahead of the standard's latest date of 21 September. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Supplier Comparison**

| Supplier comparison on the same order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 240 chassis (228 installed, 12 spares) with supplies, optics, stacking cables, five-year support and freight to Theodore. No tax, no trade-in credit. |   |   |   |   |   |   |   |
| 1. Each supplier taking the whole order |   |   |   |   |   |   |   |
|   | Calloway | Gulf Meridian | Norvale |   |   |   |   |
| Chassis on the order | 240 | 240 | 240 |   |   |   |   |
| Equipment | 1175128 | 1335469 | 1112228 |   |   |   |   |
| Support, five years | 175430 | 184740 | 194962 |   |   |   |   |
| Freight | 17626.9 | 0 | 24469 |   |   |   |   |
| Delivered total | 1,368,184.92 | 1520209 | 1,331,659.02 |   |   |   |   |
| Within \$1,445,000? | Yes | No, over by \$75,209 | Yes |   |   |   |   |
| Waves on the dock in time (section 3) | Wave 1 late by 38 days. Wave 2 late by 7 days. | All four on time | Wave 1 late by 73 days. Wave 2 late by 42 days. Wave 3 late by 14 days. |   |   |   |   |
| Result | Fails Waves 1 and 2 | Over the authorization. Even with no spares it is \$732 over | Lowest price. Fails Waves 1, 2 and 3 |   |   |   |   |
| 2. From the quoted totals to comparable totals, at RFQ quantities |   |   |   |   |   |   |   |
|   | Calloway | Gulf Meridian | Norvale | Reason |   |   |   |
| Total as quoted | 1,232,045.80 | 1,491,112.20 | 1094012 |   |   |   |   |
| Take off sales tax | 0 | -119715 | 0 | We hold a direct pay permit; tax is not on the order (AFE) |   |   |   |
| Add back KX2900 trade-in credit | 0 | 0 | 9000 | Depends on returning 200 working units; not a saving (AFE condition 4) |   |   |   |
| Add support years 4 and 5 | 0 | 0 | 76790 | Quoted three years; the standard is five |   |   |   |
| Add freight | 0 | 0 | 21909.9 | Left out of its total; 2.2% of \$995,904 equipment, its own budgeting figure |   |   |   |
| Comparable total, RFQ quantities | 1,232,045.80 | 1371397 | 1,201,711.89 | The RFQ left out stacking cables and 1100 W supplies and used SR optics throughout, so this is not the order |   |   |   |
| 3. Delivery test: days to spare against each dock date, order received Monday 1 June 2026 |   |   |   |   |   |   |   |
| Order received | 2026-06-01 |   |   |   |   |   |   |
| Item | Supplier | Weeks | Arrives | Wave 1 | Wave 2 | Wave 3 | Wave 4 |
|   |   |   | Dock date | 2026-06-26 | 2026-07-27 | 2026-08-24 | 2026-09-21 |
| KX4324P, KX4348P | Calloway | 6 | 2026-07-13 | -17 | 14 | 42 | 70 |
| KX4324U, KX4348U | Calloway | 9 | 2026-08-03 | -38 | -7 | 21 | 49 |
| PS-715, PS-1100 | Calloway | 6 | 2026-07-13 | -17 | 14 | 42 | 70 |
| Optics | Calloway | 4 | 2026-06-29 | -3 | 28 | 56 | 84 |
| CAB-STK1 | Calloway | 4 | 2026-06-29 | -3 | 28 | 56 | 84 |
| KX4324P, KX4348P | Gulf Meridian, stock | 3 | 2026-06-22 | 4 | 35 | 63 | 91 |
| KX4324U, KX4348U | Gulf Meridian, stock | 3 | 2026-06-22 | 4 | 35 | 63 | 91 |
| PS-715, PS-1100 | Gulf Meridian, stock | 3 | 2026-06-22 | 4 | 35 | 63 | 91 |
| Optics | Gulf Meridian, stock | 3 | 2026-06-22 | 4 | 35 | 63 | 91 |
| CAB-STK1 | Gulf Meridian, stock | 3 | 2026-06-22 | 4 | 35 | 63 | 91 |
| KX4324P, KX4348P | Gulf Meridian, beyond stock | 7 | 2026-07-20 | -24 | 7 | 35 | 63 |
| KX4324U, KX4348U | Gulf Meridian, beyond stock | 7 | 2026-07-20 | -24 | 7 | 35 | 63 |
| PS-715, PS-1100 | Gulf Meridian, beyond stock | 7 | 2026-07-20 | -24 | 7 | 35 | 63 |
| Optics | Gulf Meridian, beyond stock | 5 | 2026-07-06 | -10 | 21 | 49 | 77 |
| CAB-STK1 | Gulf Meridian, beyond stock | 4 | 2026-06-29 | -3 | 28 | 56 | 84 |
| KX4324P, KX4348P | Norvale | 10 | 2026-08-10 | -45 | -14 | 14 | 42 |
| KX4324U, KX4348U | Norvale | 14 | 2026-09-07 | -73 | -42 | -14 | 14 |
| PS-715, PS-1100 | Norvale | 8 | 2026-07-27 | -31 | 0 | 28 | 56 |
| Optics | Norvale | 5 | 2026-07-06 | -10 | 21 | 49 | 77 |
| CAB-STK1 | Norvale | 5 | 2026-07-06 | -10 | 21 | 49 | 77 |
| Shaded = late. A wave does not start until all of its kit is on the dock, so one late item fails the wave. |   |   |   |   |   |   |   |
| 4. Gulf Meridian stock against what we order from it |   |   |   |   |   |   |   |
| Part | Set aside to 5 June | Wave 1 order | Left after Wave 1 | Wave 2 order from Gulf Meridian | Wave 2 beyond stock (7 weeks) |   |   |
| KX4324P | 10 | 1 | 9 | 0 | 0 |   |   |
| KX4324U | 30 | 21 | 9 | 20 | 11 |   |   |
| KX4348P | 36 | 21 | 15 | 0 | 0 |   |   |
| KX4348U | 24 | 15 | 9 | 16 | 7 |   |   |
| PS-715 | 120 | 48 | 72 | 0 | 0 |   |   |
| PS-1100 | 80 | 36 | 44 | 0 | 0 |   |   |
| CAB-STK1 | 120 | 38 | 82 | 0 | 0 |   |   |
| SFP-10G-SR | 120 | 20 | 100 | 0 | 0 |   |   |
| SFP-10G-LRM | 90 | 76 | 14 | 0 | 0 |   |   |
| SFP-10G-LR | 40 | 8 | 32 | 0 | 0 |   |   |
| SFP-1G-SX | 20 | 0 | 20 | 0 | 0 |   |   |
| 5. Splits considered |   |   |   |   |   |   |   |
| Case | First supplier | Second supplier | Delivered total | Against \$1,445,000 | Compared with award | On time? | Result |

… (8 more rows in the original file)

**Sheet: Split Workings**

| Split workings: the same order priced every way considered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same parts, same quantities in every case. Only the supplier changes. Chassis prices use the level each purchase order reaches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Calloway alone | Gulf Meridian alone | Norvale alone | Split A (award) |   | Split B |   | Split C |   | Split D |   | Split E |   | Split F |   |
| Supplier | Calloway | Gulf Meridian | Norvale | Gulf Meridian | Calloway | Gulf Meridian | Calloway | Gulf Meridian | Calloway | Gulf Meridian | Norvale | Gulf Meridian | Norvale | Gulf Meridian | Norvale |
| KX4324P | 5 | 5 | 5 | 1 | 4 | 2 | 3 | 1 | 4 | 2 | 3 | 2 | 3 | 1 | 4 |
| KX4324U | 83 | 83 | 83 | 41 | 42 | 41 | 42 | 21 | 62 | 59 | 24 | 59 | 24 | 21 | 62 |
| KX4348P | 88 | 88 | 88 | 21 | 67 | 43 | 45 | 21 | 67 | 43 | 45 | 62 | 26 | 21 | 67 |
| KX4348U | 64 | 64 | 64 | 31 | 33 | 31 | 33 | 15 | 49 | 47 | 17 | 47 | 17 | 15 | 49 |
| PS-715 | 196 | 196 | 196 | 48 | 148 | 97 | 99 | 48 | 148 | 48 | 148 | 145 | 51 | 48 | 148 |
| PS-1100 | 155 | 155 | 155 | 36 | 119 | 73 | 82 | 36 | 119 | 36 | 119 | 100 | 55 | 36 | 119 |
| CAB-STK1 | 173 | 173 | 173 | 38 | 135 | 81 | 92 | 38 | 135 | 38 | 135 | 119 | 54 | 38 | 135 |
| SFP-10G-SR | 120 | 120 | 120 | 20 | 100 | 52 | 68 | 20 | 100 | 20 | 100 | 84 | 36 | 20 | 100 |
| SFP-10G-LRM | 220 | 220 | 220 | 76 | 144 | 120 | 100 | 76 | 144 | 76 | 144 | 168 | 52 | 76 | 144 |
| SFP-10G-LR | 36 | 36 | 36 | 8 | 28 | 28 | 8 | 8 | 28 | 8 | 28 | 32 | 4 | 8 | 28 |
| SFP-1G-SX | 16 | 16 | 16 | 0 | 16 | 0 | 16 | 0 | 16 | 0 | 16 | 8 | 8 | 0 | 16 |
| Chassis on this order | 240 | 240 | 240 | 94 | 146 | 117 | 123 | 58 | 182 | 151 | 89 | 170 | 70 | 58 | 182 |
| Chassis at level price | 925664 | 1059571 | 879694 | 432180 | 564520 | 516772 | 512097 | 255360 | 723648 | 685822 | 331991 | 756920 | 268854 | 255360 | 687707 |
| Supplies, cables, optics | 249464 | 275898 | 232534 | 70880 | 185460 | 140187 | 122822 | 70880 | 185460 | 70880 | 172850 | 198211 | 65598 | 70880 | 172850 |
| Equipment | 1175128 | 1335469 | 1112228 | 503060 | 749980 | 656959 | 634919 | 326240 | 909108 | 756702 | 504841 | 955131 | 334452 | 326240 | 860557 |
| Support, five years | 175430 | 184740 | 194962 | 74825 | 104350 | 90105 | 89865 | 44545 | 133130 | 119005 | 69358 | 131830 | 55830 | 44545 | 147952 |
| Freight | 17626.9 | 0 | 24469 | 0 | 11249.7 | 0 | 9523.79 | 0 | 13636.6 | 0 | 11106.5 | 0 | 7357.94 | 0 | 18932.2 |
| Order total | 1,368,184.92 | 1520209 | 1,331,659.02 | 577885 | 865580 | 747064 | 734308 | 370785 | 1,055,874.62 | 875707 | 585306 | 1086961 | 397640 | 370785 | 1,027,441.25 |
| Case total | 1,368,184.92 | 1520209 | 1,331,659.02 | 1,443,464.70 |   | 1,481,371.79 |   | 1,426,659.62 |   | 1,461,012.50 |   | 1,484,600.94 |   | 1,398,226.25 |   |

… (more columns in the original file)

**Sheet: Supplier Prices**

| Supplier prices, price levels, lead times and stock |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From Calloway CDS-Q-118834 (6 May 2026), Gulf Meridian 26-5093 (7 May 2026), Norvale NSG-2026-77120 Rev B (8 May 2026). |   |   |   |   |   |   |   |   |   |
| Chassis prices by number of chassis on one purchase order |   |   |   |   |   |   |   |   |   |
| Part | Calloway |   |   |   | Gulf Meridian | Norvale |   |   |   |
| Level starts at (chassis) | 0 | 75 | 140 | 200 | 0 | 0 | 60 | 120 | 200 |
| KX4324P | 2262 | 2143 | 2044 | 1984 | 2268 | 2112 | 2018 | 1943 | 1886 |
| KX4324U | 3867 | 3663 | 3494 | 3392 | 3885 | 3611 | 3450 | 3321 | 3224 |
| KX4348P | 3726 | 3529 | 3366 | 3268 | 3742 | 3479 | 3323 | 3199 | 3106 |
| KX4348U | 6174 | 5849 | 5578 | 5416 | 6195 | 5764 | 5506 | 5300 | 5146 |
| Prices that do not change with volume |   |   |   |   |   |   |   |   |   |
| Part | Calloway | Gulf Meridian | Norvale |   |   |   |   |   |   |
| PS-715 | 318 | 345 | 296 |   |   |   |   |   |   |
| PS-1100 | 506 | 548 | 470 |   |   |   |   |   |   |
| CAB-STK1 | 74 | 82 | 68 |   |   |   |   |   |   |
| SFP-10G-SR | 148 | 171 | 139 |   |   |   |   |   |   |
| SFP-10G-LRM | 284 | 322 | 266 |   |   |   |   |   |   |
| SFP-10G-LR | 396 | 448 | 372 |   |   |   |   |   |   |
| SFP-1G-SX | 88 | 104 | 82 |   |   |   |   |   |   |
| Five-year support per chassis |   |   |   |   |   |   |   |   |   |
| Part | Calloway SUP5 | Gulf Meridian SUP5 | Norvale five years | Norvale SUP3 (quoted) | Norvale SUPX2 (years 4-5) |   |   |   |   |
| SUP5-NBD-KX4324P | 405 | 430 | 450 | 262 | 188 |   |   |   |   |
| SUP5-NBD-KX4324U | 655 | 690 | 728 | 424 | 304 |   |   |   |   |
| SUP5-NBD-KX4348P | 640 | 675 | 712 | 414 | 298 |   |   |   |   |
| SUP5-NBD-KX4348U | 980 | 1030 | 1088 | 634 | 454 |   |   |   |   |
| Freight, % of equipment | 0.015 | 0 | 0.022 | Norvale bills freight at actual; 2.2% is its own budgeting figure. |   |   |   |   |   |
| Weeks from receipt of order to the Theodore dock |   |   |   |   |   |   |   |   |   |
| Item | Calloway | Gulf Meridian, from stock | Gulf Meridian, beyond stock | Norvale |   |   |   |   |   |
| KX4324P, KX4348P | 6 | 3 | 7 | 10 |   |   |   |   |   |
| KX4324U, KX4348U | 9 | 3 | 7 | 14 |   |   |   |   |   |
| PS-715, PS-1100 | 6 | 3 | 7 | 8 |   |   |   |   |   |
| Optics | 4 | 3 | 5 | 5 |   |   |   |   |   |
| CAB-STK1 | 4 | 3 | 4 | 5 |   |   |   |   |   |
| Gulf Meridian stock held for this quote to close of business Friday 5 June 2026 |   |   |   |   |   |   |   |   |   |
| Part | Gulf Meridian set aside |   |   |   |   |   |   |   |   |
| KX4324P | 10 |   |   |   |   |   |   |   |   |
| KX4324U | 30 |   |   |   |   |   |   |   |   |
| KX4348P | 36 |   |   |   |   |   |   |   |   |
| KX4348U | 24 |   |   |   |   |   |   |   |   |
| PS-715 | 120 |   |   |   |   |   |   |   |   |
| PS-1100 | 80 |   |   |   |   |   |   |   |   |
| CAB-STK1 | 120 |   |   |   |   |   |   |   |   |
| SFP-10G-SR | 120 |   |   |   |   |   |   |   |   |
| SFP-10G-LRM | 90 |   |   |   |   |   |   |   |   |
| SFP-10G-LR | 40 |   |   |   |   |   |   |   |   |
| SFP-1G-SX | 20 |   |   |   |   |   |   |   |   |

**Sheet: Chassis Loading**

| Chassis loading: which devices go on which chassis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PoE budget is per chassis and is not shared across a stack, so a closet total can pass while one chassis fails. This split shows every chassis passing. In the field, patch to it or to any split with no chassis over 100%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MDF budgets are shown with one supply lost (STD-NET-014 clause 3.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet | Chassis | Model | Supplies fitted | Budget counted, W | AP-W7 | PTZ-OUT | CAM-MS | SIGN | DOOR | CAM-FX | ESL-GW | PHONE | Devices without PoE | Ports used | Ports on chassis |
| 0104-MDF | 1 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 2 | 1 | 2 | 12 | 3 | 3 | 18 | 41 | 48 |
| 0104-MDF | 2 | KX4348U | 2 x PS-1100 | 775 | 6 | 1 | 0 | 0 | 0 | 0 | 0 | 7 | 20 | 34 | 48 |
| 0104-IDF1 | 1 | KX4348U | 1 x PS-1100 | 775 | 4 | 0 | 1 | 2 | 2 | 11 | 1 | 3 | 13 | 37 | 48 |
| 0104-IDF2 | 1 | KX4324P | 1 x PS-715 | 445 | 0 | 0 | 0 | 0 | 0 | 5 | 1 | 3 | 4 | 13 | 24 |
| 0107-MDF | 1 | KX4324P | 2 x PS-1100 | 720 | 0 | 0 | 0 | 0 | 0 | 17 | 3 | 0 | 4 | 24 | 24 |
| 0107-MDF | 2 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 10 | 0 | 13 | 48 |
| 0107-MDF | 3 | KX4348U | 2 x PS-1100 | 775 | 7 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 39 | 48 | 48 |
| 0107-IDF1 | 1 | KX4348U | 1 x PS-1100 | 775 | 4 | 0 | 1 | 4 | 0 | 9 | 2 | 5 | 13 | 38 | 48 |
| 0107-IDF2 | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 0 | 0 | 0 | 0 | 9 | 0 | 3 | 3 | 16 | 24 |
| 0107-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 1 | 0 | 1 | 0 | 7 | 0 | 1 | 5 | 16 | 24 |
| 0109-MDF | 1 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 2 | 0 | 2 | 9 | 2 | 7 | 22 | 44 | 48 |
| 0109-MDF | 2 | KX4348U | 2 x PS-715 | 390 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 12 | 22 | 48 |
| 0109-IDF1 | 1 | KX4348U | 1 x PS-1100 | 775 | 4 | 0 | 0 | 4 | 2 | 13 | 2 | 4 | 7 | 36 | 48 |
| 0112-MDF | 1 | KX4324U | 2 x PS-715 | 425 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 24 |
| 0112-MDF | 2 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 2 | 0 | 0 | 13 | 3 | 0 | 30 | 48 | 48 |
| 0112-MDF | 3 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 11 | 19 | 33 | 48 |
| 0112-IDF1 | 1 | KX4324U | 1 x PS-715 | 425 | 4 | 0 | 0 | 0 | 0 | 2 | 0 | 7 | 0 | 13 | 24 |
| 0112-IDF1 | 2 | KX4348P | 1 x PS-715 | 435 | 0 | 0 | 2 | 1 | 2 | 6 | 1 | 0 | 18 | 30 | 48 |
| 0112-IDF2 | 1 | KX4324P | 1 x PS-715 | 445 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 1 | 1 | 9 | 24 |
| 0112-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 0 | 0 | 0 | 0 | 8 | 0 | 1 | 6 | 16 | 24 |
| 0115-MDF | 1 | KX4324U | 2 x PS-1100 | 800 | 7 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 24 |
| 0115-MDF | 2 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 3 | 1 | 2 | 0 | 0 | 0 | 42 | 48 | 48 |
| 0115-MDF | 3 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 0 | 0 | 0 | 15 | 3 | 6 | 4 | 28 | 48 |
| 0115-IDF1 | 1 | KX4324U | 1 x PS-715 | 425 | 3 | 0 | 0 | 3 | 1 | 1 | 0 | 0 | 0 | 8 | 24 |
| 0115-IDF1 | 2 | KX4348P | 1 x PS-715 | 435 | 0 | 0 | 0 | 0 | 0 | 14 | 2 | 3 | 17 | 36 | 48 |
| 0115-IDF2 | 1 | KX4324U | 1 x PS-715 | 425 | 3 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 4 | 14 | 24 |
| 0115-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 1 | 0 | 1 | 0 | 5 | 0 | 1 | 5 | 14 | 24 |
| 0118-MDF | 1 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 1 | 1 | 3 | 14 | 2 | 7 | 16 | 44 | 48 |
| 0118-MDF | 2 | KX4348U | 2 x PS-1100 | 775 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 4 | 18 | 30 | 48 |
| 0118-IDF1 | 1 | KX4324U | 1 x PS-1100 | 800 | 6 | 0 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 14 | 24 |
| 0118-IDF1 | 2 | KX4348P | 1 x PS-1100 | 820 | 0 | 0 | 3 | 2 | 1 | 9 | 4 | 0 | 14 | 33 | 48 |
| 0118-IDF2 | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 0 | 0 | 0 | 0 | 8 | 1 | 1 | 5 | 16 | 24 |
| 0118-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 1 | 0 | 1 | 0 | 8 | 0 | 1 | 6 | 18 | 24 |
| 0121-MDF | 1 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 1 | 1 | 1 | 15 | 0 | 0 | 16 | 34 | 48 |
| 0121-MDF | 2 | KX4348U | 2 x PS-715 | 390 | 4 | 0 | 0 | 0 | 0 | 0 | 2 | 12 | 18 | 36 | 48 |
| 0121-IDF1 | 1 | KX4324U | 1 x PS-715 | 425 | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 8 | 0 | 16 | 24 |
| 0121-IDF1 | 2 | KX4348P | 1 x PS-715 | 435 | 0 | 0 | 0 | 3 | 1 | 8 | 4 | 0 | 12 | 28 | 48 |
| 0123-MDF | 1 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 1 | 2 | 2 | 10 | 1 | 0 | 25 | 41 | 48 |
| 0123-MDF | 2 | KX4348U | 2 x PS-715 | 390 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 7 | 9 | 21 | 48 |
| 0123-IDF1 | 1 | KX4348U | 1 x PS-1100 | 775 | 3 | 0 | 0 | 3 | 1 | 9 | 3 | 3 | 15 | 37 | 48 |
| 0129-MDF | 1 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 2 | 1 | 1 | 10 | 1 | 0 | 24 | 39 | 48 |
| 0129-MDF | 2 | KX4348U | 2 x PS-715 | 390 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 9 | 19 | 32 | 48 |
| 0129-IDF1 | 1 | KX4324U | 1 x PS-1100 | 800 | 6 | 0 | 0 | 0 | 0 | 4 | 0 | 6 | 0 | 16 | 24 |
| 0129-IDF1 | 2 | KX4348P | 1 x PS-1100 | 820 | 0 | 0 | 0 | 4 | 2 | 11 | 3 | 0 | 10 | 30 | 48 |
| 0129-IDF2 | 1 | KX4348U | 1 x PS-1100 | 775 | 3 | 0 | 2 | 4 | 0 | 8 | 1 | 4 | 13 | 35 | 48 |
| 0129-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 1 | 0 | 0 | 0 | 6 | 0 | 1 | 6 | 15 | 24 |
| 0132-MDF | 1 | KX4348P | 2 x PS-1100 | 820 | 0 | 0 | 1 | 2 | 1 | 14 | 2 | 0 | 20 | 40 | 48 |
| 0132-MDF | 2 | KX4348U | 2 x PS-1100 | 775 | 5 | 1 | 0 | 0 | 0 | 0 | 1 | 7 | 14 | 28 | 48 |
| 0132-IDF1 | 1 | KX4324U | 1 x PS-715 | 425 | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 0 | 15 | 24 |
| 0132-IDF1 | 2 | KX4348P | 1 x PS-715 | 435 | 0 | 0 | 0 | 1 | 2 | 10 | 3 | 0 | 11 | 27 | 48 |
| 0132-IDF2 | 1 | KX4324U | 1 x PS-715 | 425 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 3 | 2 | 13 | 24 |
| 0132-FUEL | 1 | KX4324U | 1 x PS-715 | 425 | 1 | 0 | 0 | 1 | 0 | 7 | 0 | 1 | 5 | 15 | 24 |
| 0135-MDF | 1 | KX4324U | 2 x PS-715 | 425 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 9 | 24 |
| 0135-MDF | 2 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 1 | 1 | 0 | 14 | 0 | 0 | 32 | 48 | 48 |
| 0135-MDF | 3 | KX4348P | 2 x PS-715 | 435 | 0 | 0 | 0 | 0 | 3 | 5 | 3 | 8 | 20 | 39 | 48 |
| 0135-IDF1 | 1 | KX4324U | 1 x PS-715 | 425 | 3 | 0 | 1 | 1 | 0 | 1 | 0 | 7 | 0 | 13 | 24 |

… (172 more rows and more columns in the original file)

**Sheet: Endpoints**

| Surveyed endpoints by closet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Phase2\_Endpoints\_by\_Closet.csv. Device codes as in STD-NET-014 Table 1. All 152 surveyed closets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet | AP-W7 | PTZ-OUT | CAM-MS | SIGN | DOOR | CAM-FX | ESL-GW | PHONE | POS | SCO | PIN | SCALE | WKS | PRN | REFR |
| 0104-MDF | 6 | 1 | 2 | 1 | 2 | 12 | 3 | 10 | 7 | 8 | 7 | 0 | 9 | 2 | 1 |
| 0104-IDF1 | 4 | 0 | 1 | 2 | 2 | 11 | 1 | 3 | 0 | 0 | 0 | 6 | 1 | 1 | 5 |
| 0104-IDF2 | 0 | 0 | 0 | 0 | 0 | 5 | 1 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 2 |
| 0107-MDF | 7 | 2 | 2 | 0 | 1 | 17 | 3 | 10 | 8 | 10 | 8 | 0 | 5 | 4 | 4 |
| 0107-IDF1 | 4 | 0 | 1 | 4 | 0 | 9 | 2 | 5 | 0 | 0 | 0 | 4 | 5 | 2 | 2 |
| 0107-IDF2 | 1 | 0 | 0 | 0 | 0 | 9 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| 0107-FUEL | 1 | 1 | 0 | 1 | 0 | 7 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0109-MDF | 6 | 0 | 2 | 0 | 2 | 9 | 2 | 11 | 8 | 5 | 8 | 0 | 6 | 2 | 1 |
| 0109-IDF1 | 4 | 0 | 0 | 4 | 2 | 13 | 2 | 4 | 0 | 0 | 0 | 2 | 3 | 1 | 1 |
| 0112-MDF | 4 | 2 | 2 | 2 | 1 | 13 | 3 | 11 | 10 | 12 | 10 | 0 | 5 | 4 | 3 |
| 0112-IDF1 | 4 | 0 | 2 | 1 | 2 | 8 | 1 | 7 | 0 | 0 | 0 | 8 | 5 | 1 | 4 |
| 0112-IDF2 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 0112-FUEL | 1 | 0 | 0 | 0 | 0 | 8 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0115-MDF | 7 | 1 | 3 | 1 | 2 | 15 | 3 | 6 | 8 | 12 | 8 | 0 | 7 | 2 | 4 |
| 0115-IDF1 | 3 | 0 | 0 | 3 | 1 | 15 | 2 | 3 | 0 | 0 | 0 | 8 | 4 | 3 | 2 |
| 0115-IDF2 | 3 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 2 |
| 0115-FUEL | 1 | 1 | 0 | 1 | 0 | 5 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0118-MDF | 6 | 2 | 1 | 1 | 3 | 14 | 2 | 11 | 7 | 6 | 7 | 0 | 6 | 2 | 1 |
| 0118-IDF1 | 6 | 0 | 3 | 2 | 1 | 13 | 4 | 4 | 0 | 0 | 0 | 5 | 3 | 3 | 3 |
| 0118-IDF2 | 1 | 0 | 0 | 0 | 0 | 8 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 2 |
| 0118-FUEL | 1 | 1 | 0 | 1 | 0 | 8 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0121-MDF | 4 | 0 | 1 | 1 | 1 | 15 | 2 | 12 | 5 | 7 | 5 | 0 | 9 | 2 | 1 |
| 0121-IDF1 | 4 | 0 | 0 | 3 | 1 | 12 | 4 | 8 | 0 | 0 | 0 | 3 | 5 | 2 | 2 |
| 0123-MDF | 4 | 1 | 1 | 2 | 2 | 10 | 1 | 7 | 8 | 4 | 8 | 0 | 4 | 2 | 4 |
| 0123-IDF1 | 3 | 0 | 0 | 3 | 1 | 9 | 3 | 3 | 0 | 0 | 0 | 7 | 3 | 1 | 4 |
| 0126-MDF | 4 | 0 | 1 | 1 | 3 | 12 | 2 | 9 | 6 | 4 | 6 | 0 | 8 | 4 | 4 |
| 0126-IDF1 | 5 | 0 | 1 | 3 | 1 | 10 | 1 | 8 | 0 | 0 | 0 | 2 | 5 | 3 | 3 |
| 0126-FUEL | 1 | 0 | 0 | 1 | 0 | 8 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0129-MDF | 3 | 1 | 2 | 1 | 1 | 10 | 1 | 9 | 7 | 9 | 7 | 0 | 9 | 4 | 2 |
| 0129-IDF1 | 6 | 0 | 0 | 4 | 2 | 15 | 3 | 6 | 0 | 0 | 0 | 3 | 2 | 2 | 3 |
| 0129-IDF2 | 3 | 0 | 2 | 4 | 0 | 8 | 1 | 4 | 0 | 0 | 0 | 6 | 2 | 1 | 4 |
| 0129-FUEL | 1 | 1 | 0 | 0 | 0 | 6 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0132-MDF | 5 | 1 | 1 | 2 | 1 | 14 | 3 | 7 | 5 | 7 | 5 | 0 | 7 | 4 | 1 |
| 0132-IDF1 | 4 | 0 | 0 | 1 | 2 | 14 | 3 | 7 | 0 | 0 | 0 | 2 | 5 | 2 | 2 |
| 0132-IDF2 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 0132-FUEL | 1 | 0 | 0 | 1 | 0 | 7 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0135-MDF | 4 | 1 | 1 | 1 | 3 | 19 | 3 | 12 | 10 | 12 | 10 | 0 | 8 | 4 | 3 |
| 0135-IDF1 | 3 | 0 | 1 | 3 | 1 | 9 | 3 | 8 | 0 | 0 | 0 | 6 | 5 | 1 | 5 |
| 0135-IDF2 | 3 | 0 | 1 | 2 | 1 | 9 | 4 | 6 | 0 | 0 | 0 | 5 | 1 | 2 | 2 |
| 0135-FUEL | 1 | 0 | 0 | 1 | 0 | 7 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0138-MDF | 3 | 1 | 1 | 2 | 1 | 8 | 2 | 7 | 6 | 4 | 6 | 0 | 7 | 3 | 2 |
| 0138-IDF1 | 3 | 0 | 0 | 4 | 1 | 9 | 4 | 8 | 0 | 0 | 0 | 8 | 1 | 3 | 4 |
| 0138-IDF2 | 6 | 0 | 0 | 3 | 0 | 14 | 3 | 6 | 0 | 0 | 0 | 2 | 3 | 1 | 4 |
| 0138-FUEL | 1 | 1 | 0 | 1 | 0 | 7 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0141-MDF | 4 | 1 | 2 | 2 | 2 | 12 | 2 | 12 | 5 | 8 | 5 | 0 | 8 | 2 | 2 |
| 0141-IDF1 | 4 | 0 | 1 | 4 | 1 | 7 | 4 | 6 | 0 | 0 | 0 | 7 | 1 | 2 | 1 |
| 0141-FUEL | 1 | 1 | 0 | 1 | 0 | 6 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0144-MDF | 5 | 0 | 2 | 0 | 2 | 13 | 3 | 6 | 8 | 5 | 8 | 0 | 4 | 2 | 1 |
| 0144-IDF1 | 4 | 0 | 3 | 4 | 2 | 13 | 4 | 4 | 0 | 0 | 0 | 3 | 4 | 1 | 5 |
| 0144-FUEL | 1 | 0 | 0 | 0 | 0 | 8 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0147-MDF | 5 | 1 | 2 | 1 | 2 | 17 | 1 | 11 | 9 | 9 | 9 | 0 | 9 | 4 | 4 |
| 0147-IDF1 | 4 | 0 | 3 | 3 | 0 | 8 | 1 | 4 | 0 | 0 | 0 | 4 | 1 | 1 | 1 |
| 0147-IDF2 | 2 | 0 | 0 | 0 | 0 | 7 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 1 |
| 0150-MDF | 6 | 1 | 2 | 0 | 1 | 13 | 1 | 11 | 5 | 5 | 5 | 0 | 9 | 2 | 4 |
| 0150-IDF1 | 5 | 0 | 2 | 3 | 2 | 13 | 1 | 4 | 0 | 0 | 0 | 8 | 2 | 2 | 1 |
| 0150-FUEL | 1 | 0 | 0 | 1 | 0 | 8 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0153-MDF | 4 | 1 | 3 | 0 | 2 | 10 | 1 | 12 | 6 | 10 | 6 | 0 | 8 | 3 | 1 |

… (96 more rows and more columns in the original file)

**Sheet: Reference**

| Reference: device, chassis and fibre figures used in the sizing |   |   |   |   |   |
|---|---|---|---|---|---|
| Sources: STD-NET-014 Table 1; data sheet DS-KX4300-11; IEEE 802.3. Watts per class are the IEEE 802.3 source (switch-side) values. |   |   |   |   |   |
| Device code | Device | PoE class | Reserved by switch, W (IEEE 802.3 source power) | Max. draw at device, W | Needs bt port? |
| AP-W7 | Wi-Fi 7 access point, tri-radio | 5 | 45 | 38.3 | Yes |
| PTZ-OUT | Parking-lot PTZ camera with heater | 6 | 60 | 50.2 | Yes |
| CAM-MS | Multi-sensor camera, 4-lens | 4 | 30 | 24.1 | No |
| SIGN | Deli / pharmacy signage player | 4 | 30 | 22.6 | No |
| DOOR | Door access controller, 2-reader | 4 | 30 | 23.8 | No |
| CAM-FX | Fixed dome camera | 3 | 15.4 | 11.8 | No |
| ESL-GW | Electronic shelf label gateway | 3 | 15.4 | 11.2 | No |
| PHONE | IP desk / wall phone | 2 | 7 | 5.9 | No |
| POS | Staffed lane terminal | - | 0 | 0 | No |
| SCO | Self-checkout station | - | 0 | 0 | No |
| PIN | Payment terminal, wired | - | 0 | 0 | No |
| SCALE | Deli / produce scale-printer | - | 0 | 0 | No |
| WKS | Office / back-room workstation | - | 0 | 0 | No |
| PRN | Network printer | - | 0 | 0 | No |
| REFR | Refrigeration / HVAC controller | - | 0 | 0 | No |
| PUMP | Fuel dispenser controller | - | 0 | 0 | No |
| WAN | SD-WAN appliance LAN handoff | - | 0 | 0 | No |
| SRV | Store server / NVR | - | 0 | 0 | No |
| Chassis figure | Basis | KX4324P | KX4324U | KX4348P | KX4348U |
| Access ports | Data sheet | 24 | 24 | 48 | 48 |
| of which bt / multigig ports | Data sheet | 0 | 8 | 0 | 12 |
| 1 x PS-715 | PoE budget, W, data sheet | 445 | 425 | 435 | 390 |
| 1 x PS-1100 | PoE budget, W, data sheet | 720 | 800 | 820 | 775 |
| 2 x PS-715 | PoE budget, W, data sheet | 720 | 960 | 1150 | 1105 |
| 2 x PS-1100 | PoE budget, W, data sheet | 720 | 960 | 1440 | 1800 |
| System load, W | Assumed: 715 W less the 1 x PS-715 PoE budget | 270 | 290 | 280 | 325 |
| Fibre grade | As in survey | SFP-10G-SR limit, m | SFP-10G-LRM limit, m | SFP-1G-SX limit, m | SFP-10G-LR limit, m |
| OM1 | 62.5/125 OM1 | 33 | 220 | 275 | 0 |
| OM2 | 50/125 OM2 | 82 | 220 | 550 | 0 |
| OM3 | 50/125 OM3 | 300 | 220 | 550 | 0 |
| OS2 | 9/125 OS2 | 0 | 0 | 0 | 10000 |
| IEEE 802.3 operating distances. OM1 is taken as 200 MHz.km at 850 nm. If a run proves to be older 160 MHz.km fibre, the 1 Gb/s SX limit falls from 275 m to 220 m; see the note on the four 1 Gb/s kiosks in Checks &amp; Assumptions. Feet convert at 0.3048 m. |   |   |   |   |   |

**Sheet: Checks &amp; Assumptions**

| Checks and assumptions |   |
|---|---|
| Checks |   |
| Check | Result |
| Purchase order quantities equal the order for every part, supports included | OK |
| Gulf Meridian lines add up to its order total and to Split Workings | OK |
| Calloway lines add up to its order total and to Split Workings | OK |
| Both orders together are within \$1,445,000 | OK |
| Calloway order is at the 140-199 level it is priced at | OK |
| Every ordered closet passes ports, bt ports, PoE, distance and circuit checks (143 closets) | OK |
| Chassis Loading places every surveyed device in the ordered closets | OK |
| No chassis is over its ports or its PoE budget | OK |
| Wave 1 fits inside Gulf Meridian set-aside stock for every part | OK |
| Optics are four per IDF and kiosk ordered (98) | OK |
| Assumptions |   |
| Assumption | What rests on it |
| PoE reservation per class is the IEEE 802.3 source figure: class 2 = 7 W, 3 = 15.4 W, 4 = 30 W, 5 = 45 W, 6 = 60 W. The data sheet says the switch reserves "the full source power for that class" but prints no table. | Every PoE load and supply choice |
| The 1.20 allowance is met on each chassis, not only on the closet total, because budgets are not shared in a stack. | PS-1100 in 0107-MDF and 0115-MDF. On closet totals alone both would have passed on PS-715 |
| OM1 is 200 MHz.km fibre at 850 nm, the IEEE 1000BASE-SX limit of 275 m. At 160 MHz.km the limit is 220 m and all four runs would be too long. | 1 Gb/s uplinks at 0135-FUEL (234 m), 0236-FUEL (238 m), 0318-FUEL (258 m) and 0330-FUEL (247 m). Test all four runs by 31 July, ahead of the first cutover on 23 September |
| Both orders are received by the suppliers on Monday 1 June 2026. Weeks are calendar weeks. | All expected arrival dates |
| Circuit load uses each device at its maximum draw, system load of 270 to 325 W per chassis (715 W less the published one-supply PoE budget), 90% supply efficiency and 120 V. Limit is 80% of the 20 A circuit. | Circuit load column. Highest is 0107-MDF. Only the new switches are counted; the survey does not say what else is on the circuit |
| The quad receptacle has four outlets. Nine MDFs get three chassis with six power cords. A rack power strip for each is taken from van stock as rack hardware (clause 5.3). It is not on these orders. | 0107, 0112, 0115, 0135, 0147, 0212, 0218, 0309 and 0406 MDFs. The survey does not list what else uses the quad in the other 36 MDFs |
| Norvale freight at 2.2% of equipment, its own budgeting figure; it bills actual. | Norvale totals |
| Patch cords, spare optics and rack hardware come from van stock (clause 5.3). | Not on these orders |
| Stores 126, 215 and 306 are withdrawn from Phase 2. The reasons are in the award memo. | Nine closets shown with nothing ordered |
