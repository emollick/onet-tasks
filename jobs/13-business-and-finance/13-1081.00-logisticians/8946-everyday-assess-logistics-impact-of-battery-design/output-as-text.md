# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECP-0147\_Logistics\_Backup.xlsx

[Open the file](output/ECP-0147_Logistics_Backup.xlsx) · Excel workbook, 76 KB

**Sheet: Start here**

| ECP-0147 Rev A: logistics backup to F-LOG-12 |   |   |   |
|---|---|---|---|
| FW-200 battery and charge controller. Stock as of close June 8, 2026. Register as of June 5, 2026. |   |   |   |
| Result | Alternative 1, lithium | Alternative 2, high-temp AGM | Where |
| Cut-in build | Nov 2026 | Oct 2026 | Dates |
| Kit pull | 2026-11-02 | 2026-10-01 | Dates |
| First serial number | FW200-0341 | FW200-0331 | Dates |
| Pacing part | 10-3340 battery | 10-4460 controller | Dates |
| Working days of slack | 9 | 2 | Dates |
| First-wave stations | 57 | 65 | First wave |
| serviced by CTC | 25 | 30 | By customer |
| serviced by customer crews | 32 | 35 | By customer |
| Stations still to convert after that | 250 | 232 | By customer |
| CTC tech hours, first wave | 37.5 | 37.5 | By customer |
| hours above a plain battery change | 18.75 | 15 | By customer |
| 10-3305 batteries left over, before cancelling | 56 | 93 | Stock math |
| cancel from PO 26-0455 | 48 | 60 | Orders |
| 10-4410 controllers left over (short) | -17 | -2 | Stock math |
| last order to place by June 30 | 40 | 25 | Orders |
| First buy, priced items | 44862 | 46613.6 | First buy |
| Who needs what |   |   |   |
| Wanda: Orders tab. It has one block per alternative. Use only the one the board picks. |   |   |   |
| Cheyenne: First wave tab, by serial number and due date. Due before cut-in lists the stations that get the old battery once more. |   |   |   |
| Formulas are live. If a vendor date or lead time changes, update Source data or Dates and the rest follows. The First wave list itself is fixed and has a check line at the bottom. |   |   |   |
| Assumptions |   |   |   |
| The 14 batteries and 3 controllers allocated to June cover June service. The count starts July 1, as the form says. |   |   |   |
| Field conversions start on the first day of the cut-in month (ECP section 6): October 1 or November 1. The first wave runs through May 31, 2027. |   |   |   |
| Retired, AC, yard and stored stations are not in the first wave. Stored stations have no batteries; they should be converted when they go back up. |   |   |   |
| RG-50 keeps building 2 a month in 2027. The published schedule stops at December 2026. |   |   |   |
| Conversion sets include harness, label and, for Alt 1, bracket, as ECP section 6 lists them. Spares kits are counted the same way. |   |   |   |
| The 3 finished SK-200 kits in our stock are left as they are and are not in the first buy. |   |   |   |

**Sheet: Orders**

| Orders to place, change or cancel |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For Wanda. Use one block only, the one the board picks on June 18. Do not cancel anything before then. |   |   |   |   |   |   |   |   |   |
| IF THE BOARD PICKS ALTERNATIVE 1, LITHIUM |   |   |   |   |   |   |   |   |   |
| Do this | Order | Part no | Supplier | Open now | Change | Open after | \$ effect | Last date to act | Notes |
| Place last order | New PO | 10-4410 | Solvane | 0 | 40 | 40 | 3140 | 2026-06-30 | NCNR. 17 cover the gap to cut-in. The other 23 cover RG-50 from cut-in to about the end of July 2027 at 2.5 a month. 25 is the vendor minimum and would carry RG-50 only to about January. |
| Place | New PO | 10-3340 | Meridian | 0 | 84 | 84 | 26712 | 2026-06-22 | Paces cut-in. Ask for split deliveries. |
| Place | New PO | 10-4460 | Solvane | 0 | 85 | 85 | 12410 | 2026-06-22 | Docks two weeks ahead of the batteries. |
| Place | New PO | 20-1240 | Plank Road | 0 | 82 | 82 | 2952 | 2026-06-22 |   |
| Place | New order | 30-2260 | See ECP section 7 | 0 | 82 | 82 | 2788 | 2026-06-22 | The ECP gives a price and lead time but no supplier. |
| Cut back | PO 26-0455 | 10-3305 | Gulf States | 60 | -48 | 12 | -4435.2 | 2026-08-07 | Free up to 30 days before Sep 8. That is Sunday Aug 9, so act by Friday Aug 7. Steps of 12. Keep 24 instead of 12 if Field Service wants more cover for unconverted stations. |
| Cancel | PO 26-0431 | 20-1182 | Plank Road | 30 | -30 | 0 | -738 | 2026-06-26 | Net of the 40% fee, \$492. Can be cancelled any time before it ships (due Aug 3), but material is cut, so go early. Ask them to waive the fee against the bracket order. |
| Pull | WO 3318 | 30-2207 | In-house | 20 | -20 | 0 | -552 | 2026-06-30 | With Kyle, before material is issued. |
| Leave alone | PO 26-0412 | 10-3305 | Gulf States | 60 | 0 | 60 | 0 | n/a | Past free cancel, and needed: all 60 go before cut-in. |
| Leave alone | PO 26-0398 | 10-4410 | Solvane | 10 | 0 | 10 | 0 | n/a | NCNR. All of it is needed. |
| IF THE BOARD PICKS ALTERNATIVE 2, HIGH-TEMPERATURE AGM |   |   |   |   |   |   |   |   |   |
| Do this | Order | Part no | Supplier | Open now | Change | Open after | \$ effect | Last date to act | Notes |
| Place last order | New PO | 10-4410 | Solvane | 0 | 25 | 25 | 1962.5 | 2026-06-30 | NCNR. 25 is the vendor minimum. 2 cover the gap to cut-in. The other 23 cover RG-50 from cut-in to about the end of June 2027 at 2.5 a month. |
| Place | New PO | 10-3352 | Gulf States | 0 | 204 | 204 | 30192 | 2026-06-22 | Ask for about three releases. The battery rack has 96 positions, so 204 will not fit at once. |
| Place | New PO | 10-4460 | Solvane | 0 | 100 | 100 | 14600 | 2026-06-22 | Paces cut-in. Must dock by Sep 16 to make the October build. Ordering sooner helps: both alternatives use this part. |
| Cancel | PO 26-0455 | 10-3305 | Gulf States | 60 | -60 | 0 | -5544 | 2026-08-07 | Free up to 30 days before Sep 8. That is Sunday Aug 9, so act by Friday Aug 7. Steps of 12. |
| Add | New WO | 30-2208 | In-house | 0 | 66 | 66 | 1821.6 | 2026-08-14 | With Kyle, once the 30-2208 drawing is out. The 34 left from stock and WO 3318 are reworked first. These are the rest of the 100. Excludes the temperature lead, which has no price yet. |
| Leave alone | PO 26-0412 | 10-3305 | Gulf States | 60 | 0 | 60 | 0 | n/a | Past free cancel, and needed: 27 of the 60 go before cut-in. |
| Leave alone | PO 26-0398 | 10-4410 | Solvane | 10 | 0 | 10 | 0 | n/a | NCNR. All of it is needed. |
| Leave alone | PO 26-0431 | 20-1182 | Plank Road | 30 | 0 | 30 | 0 | n/a | The tray stays in Alternative 2. |
| Leave alone | WO 3318 | 30-2207 | In-house | 20 | 0 | 20 | 0 | n/a | Needed. Can be built straight to 30-2208 once the drawing is out. |
| \$ effect: plus is money to spend, minus is money not spent. Other open orders (10-5230, 10-6004, 20-1311) are not affected. Labels 40-0088 and 40-0075 Rev D have no quote and are not shown. |   |   |   |   |   |   |   |   |   |
| If the board puts off the decision, place the 10-4410 last order anyway, 25 at least, by June 30. Both alternatives need it, and RG-50 needs it even if nothing changes. |   |   |   |   |   |   |   |   |   |

**Sheet: Dates**

| Cut-in dates |   |   |   |
|---|---|---|---|
| F-LOG-12 rule 4: order the Monday after the board, add lead time, 5 working days receiving, then first article. Cut-in is the first kit pull after that. |   |   |   |
| Step | Alternative 1, lithium | Alternative 2, high-temp AGM | How |
| Change board | 2026-06-18 | 2026-06-18 | ECP-0147, Thursday |
| New parts ordered | 2026-06-22 | 2026-06-22 | Monday after the board |
| Battery docks | 2026-09-28 | 2026-08-17 | Vendor quote lead time |
| Controller 10-4460 docks | 2026-09-14 | 2026-09-14 | Solvane, 12 weeks, same for both |
| Harness ready | 2026-08-03 | 2026-07-06 | ECP section 7 |
| Bracket docks | 2026-07-27 | n/a | ECP section 7. Alt 2 keeps the tray |
| Last part on the dock | 2026-09-28 | 2026-09-14 | Latest of the above |
| Pacing part | 10-3340 battery | 10-4460 controller |   |
| Through receiving | 2026-10-05 | 2026-09-21 | 5 working days after the dock date |
| First article working days | 10 | 5 | ECP section 7 |
| First article complete | 2026-10-19 | 2026-09-28 |   |
| Documents ready | 2026-08-13 | 2026-08-13 | 8 weeks from approval. Not pacing |
| Cut-in kit pull | 2026-11-02 | 2026-10-01 | First FW-200 kit pull after first article |
| Cut-in build | Nov 2026 | Oct 2026 |   |
| First serial number | FW200-0341 | FW200-0331 |   |
| That build goes to | Tangipahoa 5, stock 3 | Lafayette 6, Pike Co. 4 |   |
| Working days it can slip and still make this build | 9 | 2 | First article must finish the working day before the kit pull |
| Latest dock date that still makes this build | 2026-10-09 | 2026-09-16 |   |
| First day of cut-in month | 2026-11-01 | 2026-10-01 | Field conversions start (ECP section 6) |
| First wave ends | 2027-05-31 | 2027-05-31 | ECP section 6 |
| Months counted for service use | 4 | 3 | July 1 up to the cut-in month |
| Why September does not work |   |   |   |
| Step | Alternative 1, lithium | Alternative 2, high-temp AGM | How |
| September kit pull | 2026-09-01 | 2026-09-01 | Build schedule |
| Last part had to dock by | 2026-08-10 | 2026-08-17 | First article done the working day before the pull |
| Order had to be placed by | 2026-05-04 | 2026-05-25 | Before the ECP was written |
| Company holidays are not taken out because no calendar was supplied. One or two would not move Alt 1. For Alt 2, none of the common federal holidays falls between Sep 14 and Oct 1. |   |   |   |

**Sheet: Stock math**

| Stock math, one line per part per alternative |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-LOG-12 rules 2, 3 and 6. Available = MAIN + VAN - allocated. Needed = builds pulled from July 1 to before cut-in, plus service at the 12-month average, rounded up. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Builds pulled before cut-in (June kits are already out of stock) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alt | FW-200 (S) | RG-50 | Service months |   |   |   |   |   |   |   |   |   |   |
| 1 | 34 | 8 | 4 |   |   |   |   |   |   |   |   |   |   |
| 2 | 24 | 6 | 3 |   |   |   |   |   |   |   |   |   |   |
| Alt | Part no | Description | Available | On order | FW-200 builds | RG-50 builds | Service | Needed to cut-in | Left over (short) | Unit cost | Value \$ | Code | What happens to it |
| 1 | 10-3305 | Battery AGM 12 V 35 Ah | 72 | 120 | 68 | 0 | 68 | 136 | 56 | 92.4 | 5174.4 | V, U | Cut PO 26-0455 by 48, keep 12. 8 left cover theft and lightning losses on unconverted stations. |
| 1 | 10-4410 | Charge controller 10 A PWM | 27 | 10 | 34 | 8 | 12 | 54 | -17 | 78.5 | -1334.5 | U, H | Short. Cover with the Solvane last order, 40 units. 23 left hold for RG-50. |
| 1 | 20-1182 | Tray, battery, 2 x 35 Ah | 45 | 30 | 34 | 0 | 0 | 34 | 41 | 41 | 1681 | V, S | Cancel PO 26-0431 (40% fee). Scrap the 11 left. |
| 1 | 20-1190 | Strap, hold-down | 200 | 0 | 68 | 8 | 14 | 90 | 110 | 3.15 | 346.5 | H | Hold for FW-100 and RG-50. |
| 1 | 30-2207 | Harness, battery to controller | 40 | 20 | 34 | 0 | 2 | 36 | 24 | 27.6 | 662.4 | V, U | Pull WO 3318. 4 left for service on unconverted stations. |
| 1 | 40-0071 | Label, lead-acid battery | 318 | 0 | 34 | 8 | 0 | 42 | 276 | 1.1 | 303.6 | H | Hold for FW-100 and RG-50. |
| 1 | 40-0075 | Label, wiring diagram, Rev C | 64 | 0 | 34 | 0 | 0 | 34 | 30 | 2.35 | 70.5 | S | Rev C is replaced by Rev D. Scrap what is left after the last old-configuration kit pull. |
| 1 | SK-200 | Site spares kit FW-200 (finished) | 3 | 0 | 0 | 0 | 0.6667 | 1 | 2 | 318.64 | 637.28 | U | Use for customers with unconverted stations. Do not break up. |
| 2 | 10-3305 | Battery AGM 12 V 35 Ah | 72 | 120 | 48 | 0 | 51 | 99 | 93 | 92.4 | 8593.2 | V, U | Cancel all 60 on PO 26-0455. 33 left for service on unconverted stations. |
| 2 | 10-4410 | Charge controller 10 A PWM | 27 | 10 | 24 | 6 | 9 | 39 | -2 | 78.5 | -157 | U, H | Short. Cover with the Solvane last order, 25 units. 23 left hold for RG-50. |
| 2 | 20-1182 | Tray, battery, 2 x 35 Ah | 45 | 30 | 24 | 0 | 0 | 24 | 51 | 41 | 2091 | N | Still used after cut-in. Keep PO 26-0431. October to December builds take 24. |
| 2 | 20-1190 | Strap, hold-down | 200 | 0 | 48 | 6 | 10.5 | 65 | 135 | 3.15 | 425.25 | N | Still used after cut-in. |
| 2 | 30-2207 | Harness, battery to controller | 40 | 20 | 24 | 0 | 1.5 | 26 | 34 | 27.6 | 938.4 | R | Keep WO 3318. Rework all 34 to 30-2208. 66 more harnesses needed for the first buy. |
| 2 | 40-0071 | Label, lead-acid battery | 318 | 0 | 24 | 6 | 0 | 30 | 288 | 1.1 | 316.8 | N | Still used after cut-in. |
| 2 | 40-0075 | Label, wiring diagram, Rev C | 64 | 0 | 24 | 0 | 0 | 24 | 40 | 2.35 | 94 | S | Rev C is replaced by Rev D. Scrap what is left after the last old-configuration kit pull. |
| 2 | SK-200 | Site spares kit FW-200 (finished) | 3 | 0 | 0 | 0 | 0.5 | 1 | 2 | 318.64 | 637.28 | U | Use for customers with unconverted stations. Do not break up. |
| Left over and value are before any action. The Orders tab shows what is cancelled, bought or kept. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MRB stock (9 batteries, 5 controllers) is not counted. The 11 kits customers hold belong to them and are not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10-4410 includes RG-50, which the ECP does not mention: 2 builds a month plus 6 service units a year. RG-50 still needs this controller after FW-200 moves off it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10-3305 cross-check: the register shows 25 sets (50 batteries) coming due July to September against 51 at the 12-month average, and 33 sets (66) July to October against 68. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alt 1 leaves 8 (4 sets). Last year 5 theft or damage sets went to the 129 customer-crew stations. At the same rate for our half of the fleet, that is about 10 sets a year, so 4 sets last about 5 months. 10-3305 can still be reordered, 8 weeks. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Last summer ran above average: 58 batteries in July to September and 72 in July to October. The leftover covers that in both cases (Alt 1 would end with 4 instead of 8). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Month check**

| Month by month check that stock does not run out before cut-in |   |   |   |   |   |
|---|---|---|---|---|---|
| Orders after the actions on the Orders tab. Service at the 12-month average. New receipts count in the month they are due. |   |   |   |   |   |
| Alternative 1: 10-3305 |   |   |   |   |   |
| Month | Start | Received | Builds | Service | End |
| 2026-07-01 | 72 | 60 | 16 | 17 | 99 |
| 2026-08-01 | 99 | 0 | 16 | 17 | 66 |
| 2026-09-01 | 66 | 12 | 16 | 17 | 45 |
| 2026-10-01 | 45 | 0 | 20 | 17 | 8 |
| Alternative 2: 10-3305 |   |   |   |   |   |
| Month | Start | Received | Builds | Service | End |
| 2026-07-01 | 72 | 60 | 16 | 17 | 99 |
| 2026-08-01 | 99 | 0 | 16 | 17 | 66 |
| 2026-09-01 | 66 | 0 | 16 | 17 | 33 |
| Alternative 1: 10-4410 |   |   |   |   |   |
| Month | Start | Received | Builds | Service | End |
| 2026-07-01 | 27 | 10 | 10 | 3 | 24 |
| 2026-08-01 | 24 | 40 | 10 | 3 | 51 |
| 2026-09-01 | 51 | 0 | 10 | 3 | 38 |
| 2026-10-01 | 38 | 0 | 12 | 3 | 23 |
| Alternative 2: 10-4410 |   |   |   |   |   |
| Month | Start | Received | Builds | Service | End |
| 2026-07-01 | 27 | 10 | 10 | 3 | 24 |
| 2026-08-01 | 24 | 25 | 10 | 3 | 36 |
| 2026-09-01 | 36 | 0 | 10 | 3 | 23 |
| 10-4410 last order: 8 weeks from June 30 is August 25, so it lands before the September kit pull even if placed on the last day. |   |   |   |   |   |
| If cut-in slips one build |   |   |   |   |   |
| Alternative | Part | Left at cut-in | Extra build and service | Left (short) | What covers it |
| 1 | 10-3305 | 8 | 33 | -25 | Reorder from Gulf States, 8 weeks. Check the Meridian ship date by September 1. |
| 1 | 10-4410 | 23 | 13 | 10 | Covered by the last order of 40. |
| 2 | 10-3305 | 33 | 37 | -4 | Use new 10-3352 pairs for service. They fit unconverted stations. |
| 2 | 10-4410 | 23 | 15 | 8 | Covered by the last order of 25. |

**Sheet: First buy**

| First buy |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| F-LOG-12 rule 5: scheduled builds from cut-in on, the first wave, and one station set per customer spares kit, rounded up to the vendor quantity. No safety stock. |   |   |   |   |   |   |   |   |   |
| Station sets needed |   |   | Alt 1 |   |   |   | Alt 2 |   |   |
| Builds from cut-in through December |   |   | 14 |   |   |   | 24 |   |   |
| First-wave conversions |   |   | 57 |   |   |   | 65 |   |   |
| Customer spares kits |   |   | 11 |   |   |   | 11 |   |   |
| Total station sets |   |   | 82 |   |   |   | 100 |   |   |
| Item | Alt 1 part | Need | Buy | \$ | Alt 2 part | Need | Buy | \$ | Notes |
| Battery | 10-3340 | 82 | 84 | 26712 | 10-3352 | 200 | 204 | 30192 | Meridian: 40, then steps of 4. Gulf States: steps of 12. |
| Controller | 10-4460 | 82 | 85 | 12410 | 10-4460 | 100 | 100 | 14600 | Solvane: 10, then steps of 5. |
| Bracket | 20-1240 | 82 | 82 | 2952 |   |   |   |   | Alt 2 keeps the tray and straps. |
| Harness, total | 30-2260 | 82 | 82 | 2788 | 30-2208 | 100 | 100 |   | Alt 2 total is split on the next two lines. |
| reworked from 30-2207 left over |   |   |   |   | 30-2208 |   | 34 | 0 | Already owned or on WO 3318. 0.3 bench hour each. |
| still to be built |   |   |   |   | 30-2208 |   | 66 | 1821.6 | At the 30-2207 cost. Temperature lead not priced. |
| Lithium label | 40-0088 | 82 | 82 |   |   |   |   |   | No price supplied. |
| Wiring label Rev D | 40-0075 Rev D | 82 | 82 |   | 40-0075 Rev D | 100 | 100 |   | No Rev D price supplied. Rev C costs \$2.35. |
| Total, priced items |   |   |   | 44862 |   |   |   | 46613.6 | Both totals leave out labels and freight on kits. |
| Not in the first buy: failed controllers |   |   |   |   |   |   |   |   |   |
|   |   |   | Alt 1 |   |   |   | Alt 2 |   |   |
| FW-200 controllers issued per year |   |   | 30 |   |   |   | 30 |   |   |
| Months from cut-in through May 2027 |   |   | 7 |   |   |   | 8 |   |   |
| Extra conversions this could force, up to |   |   | 18 |   |   |   | 20 |   |   |
| After cut-in, the ECP gives a station with a failed 10-4410 the full conversion. The form does not count these, and some will be stations already in the wave. Purchasing should cover them in safety stock. |   |   |   |   |   |   |   |   |   |
| When the batteries are needed |   |   |   |   |   |   |   |   |   |
| Month | Alt 1 builds | Alt 1 conversions | Alt 1 packs |   | Alt 2 builds | Alt 2 conversions | Alt 2 batteries |   | Notes |
| 2026-10-01 | 0 | 0 | 0 |   | 10 | 8 | 58 |   | Alt 2 includes the customer spares kits. |
| 2026-11-01 | 8 | 7 | 26 |   | 8 | 7 | 30 |   | Alt 1 includes the customer spares kits. |
| 2026-12-01 | 6 | 6 | 12 |   | 6 | 6 | 24 |   |   |
| 2027-01-01 | 0 | 8 | 8 |   | 0 | 8 | 16 |   |   |
| 2027-02-01 | 0 | 9 | 9 |   | 0 | 9 | 18 |   |   |
| 2027-03-01 | 0 | 8 | 8 |   | 0 | 8 | 16 |   |   |
| 2027-04-01 | 0 | 10 | 10 |   | 0 | 10 | 20 |   |   |
| 2027-05-01 | 0 | 9 | 9 |   | 0 | 9 | 18 |   |   |
| Total | 14 | 57 | 82 |   | 24 | 65 | 200 |   |   |
| Parts cost per station over eight years |   |   |   |   |   |   |   |   |   |
|   |   |   | Alt 1 |   |   |   | Alt 2 |   | Notes |
| Conversion parts |   |   | 534 |   |   |   | 469.6 |   | No labels, freight or labor. |
| Battery changes in eight years after conversion |   |   | 0 |   |   |   | 1 |   | 96 months against 48, from the ECP. |
| Replacement batteries |   |   | 0 |   |   |   | 296 |   | At today's quote. |
| Total |   |   | 534 |   |   |   | 765.6 |   |   |
| Alt 1 is lower by |   |   | 231.6 |   |   |   |   |   | Plus one field visit. |

**Sheet: First wave**

| First-wave stations by serial number, in due-date order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For Cheyenne. 57 stations are in the wave either way. The 8 shaded ones, due in October, are in it only if the board picks Alternative 2. Wait for the board on June 18 before calling. |   |   |   |   |   |   |   |   |   |
| No. | Serial no | Customer | Site | Serviced by | Battery set date | Set due | Alt 1 (from Nov 1) | Alt 2 (from Oct 1) | Site notes |
| 1 | FW200-0183 | Vermilion Parish Police Jury | LA 82 @ Coulee Kenny | CTC | 2024-10-04 | 2026-10-04 | No | Yes |   |
| 2 | FW200-0184 | Lafayette Consolidated Govt | W Broussard Rd @ Coulee Mine | OWN | 2024-10-08 | 2026-10-08 | No | Yes | RTU swapped 3/2025 |
| 3 | FW200-0185 | Tangipahoa Parish Govt | LA 40 @ Chappepeela Creek | CTC | 2024-10-10 | 2026-10-10 | No | Yes |   |
| 4 | FW200-0186 | City of Baton Rouge / EBR Parish | Frenchtown Rd @ Jones Creek | CTC | 2024-10-22 | 2026-10-22 | No | Yes |   |
| 5 | FW200-0187 | Tangipahoa Parish Govt | Wardline Rd @ Chappepeela Creek | CTC | 2024-10-22 | 2026-10-22 | No | Yes |   |
| 6 | FW200-0069 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Jones Creek | CTC | 2024-10-23 | 2026-10-23 | No | Yes |   |
| 7 | FW200-0188 | Calcasieu Parish Police Jury | Gulf Hwy @ West Fork | OWN | 2024-10-23 | 2026-10-23 | No | Yes |   |
| 8 | FW200-0038 | Jones County, MS EMA | MS 15 @ Bogue Homa | OWN | 2024-10-31 | 2026-10-31 | No | Yes |   |
| 9 | FW200-0130 | Livingston Parish OHSEP | LA 63 @ Grays Creek | CTC | 2024-11-01 | 2026-11-01 | Yes | Yes |   |
| 10 | FW200-0190 | Vermilion Parish Police Jury | LA 699 @ Bayou Queue de Tortue | CTC | 2024-11-07 | 2026-11-07 | Yes | Yes |   |
| 11 | FW200-0102 | Lafayette Consolidated Govt | W Broussard Rd @ Coulee Ile des Cannes | OWN | 2024-11-13 | 2026-11-13 | Yes | Yes |   |
| 12 | FW200-0191 | Jones County, MS EMA | MS 28 @ Tallahala Creek | OWN | 2024-11-15 | 2026-11-15 | Yes | Yes |   |
| 13 | FW200-0145 | Tangipahoa Parish Govt | LA 40 @ Bedico Creek | CTC | 2024-11-21 | 2026-11-21 | Yes | Yes |   |
| 14 | FW200-0192 | Orange County, TX OEM | FM 1130 @ Tiger Creek | OWN | 2024-11-25 | 2026-11-25 | Yes | Yes |   |
| 15 | FW200-0144 | Pointe Coupee Parish Govt | LA 413 @ Bayou Grosse Tete S | CTC | 2024-11-26 | 2026-11-26 | Yes | Yes |   |
| 16 | FW200-0076 | St. Tammany Parish DPW | LA 1077 @ Bogue Falaya | OWN | 2024-12-04 | 2026-12-04 | Yes | Yes |   |
| 17 | FW200-0193 | City of Baton Rouge / EBR Parish | Denham Rd @ Comite River | CTC | 2024-12-05 | 2026-12-05 | Yes | Yes |   |
| 18 | FW200-0003 | Lafayette Consolidated Govt | Landry Rd @ Vermilion River | OWN | 2024-12-09 | 2026-12-09 | Yes | Yes |   |
| 19 | FW200-0194 | Livingston Parish OHSEP | LA 16 @ Colyell Creek | CTC | 2024-12-11 | 2026-12-11 | Yes | Yes |   |
| 20 | FW200-0195 | Pike County, MS EMA | MS 570 @ Tangipahoa River | OWN | 2024-12-17 | 2026-12-17 | Yes | Yes |   |
| 21 | FW200-0196 | Tangipahoa Parish Govt | Pumpkin Center Rd @ Bedico Creek | CTC | 2024-12-20 | 2026-12-20 | Yes | Yes |   |
| 22 | FW200-0120 | Pike County, MS EMA | Leatherwood Rd @ Bogue Chitto | OWN | 2025-01-03 | 2027-01-03 | Yes | Yes |   |
| 23 | FW200-0041 | Orange County, TX OEM | FM 105 @ Tiger Creek | OWN | 2025-01-07 | 2027-01-07 | Yes | Yes |   |
| 24 | FW200-0053 | Pike County, MS EMA | MS 570 @ Bogue Chitto | OWN | 2025-01-13 | 2027-01-13 | Yes | Yes |   |
| 25 | FW200-0074 | West Feliciana Parish Govt | LA 66 @ Bayou Sara | CTC | 2025-01-13 | 2027-01-13 | Yes | Yes | Gate code at parish barn |
| 26 | FW200-0197 | Lafayette Consolidated Govt | Vincent Rd @ Vermilion River | OWN | 2025-01-13 | 2027-01-13 | Yes | Yes |   |
| 27 | FW200-0198 | Tangipahoa Parish Govt | LA 40 @ Tangipahoa River | CTC | 2025-01-16 | 2027-01-16 | Yes | Yes |   |
| 28 | FW200-0199 | Pointe Coupee Parish Govt | LA 78 @ False Bayou (lower) | CTC | 2025-01-27 | 2027-01-27 | Yes | Yes |   |
| 29 | FW200-0200 | Tangipahoa Parish Govt | LA 40 @ Tangipahoa River (upper) | CTC | 2025-01-30 | 2027-01-30 | Yes | Yes |   |
| 30 | FW200-0201 | Calcasieu Parish Police Jury | Joe Miller Rd @ English Bayou | OWN | 2025-02-10 | 2027-02-10 | Yes | Yes |   |
| 31 | FW200-0202 | Orange County, TX OEM | FM 408 @ Cow Bayou W | OWN | 2025-02-12 | 2027-02-12 | Yes | Yes |   |
| 32 | FW200-0133 | St. Tammany Parish DPW | LA 1077 @ Bayou Liberty | OWN | 2025-02-13 | 2027-02-13 | Yes | Yes |   |
| 33 | FW200-0203 | Lafayette Consolidated Govt | Verot School Rd @ Vermilion River | OWN | 2025-02-17 | 2027-02-17 | Yes | Yes |   |
| 34 | FW200-0051 | Ascension Parish DPW | Parker Rd @ Henderson Bayou | CTC | 2025-02-20 | 2027-02-20 | Yes | Yes |   |
| 35 | FW200-0204 | City of Baton Rouge / EBR Parish | Frenchtown Rd @ Bayou Manchac | CTC | 2025-02-25 | 2027-02-25 | Yes | Yes |   |
| 36 | FW200-0131 | Ouachita Parish Police Jury | LA 139 @ Cheniere Creek | OWN | 2025-02-26 | 2027-02-26 | Yes | Yes |   |
| 37 | FW200-0205 | Lafayette Consolidated Govt | Landry Rd @ Isaac Verot Coulee | OWN | 2025-02-27 | 2027-02-27 | Yes | Yes |   |
| 38 | FW200-0206 | Tangipahoa Parish Govt | Pumpkin Center Rd @ Tangipahoa River S | CTC | 2025-02-27 | 2027-02-27 | Yes | Yes |   |
| 39 | FW200-0207 | Ascension Parish DPW | Bluff Rd @ Henderson Bayou | CTC | 2025-03-03 | 2027-03-03 | Yes | Yes |   |
| 40 | FW200-0209 | Lafayette Consolidated Govt | Landry Rd @ Coulee Mine | OWN | 2025-03-06 | 2027-03-06 | Yes | Yes |   |
| 41 | FW200-0210 | Calcasieu Parish Police Jury | Corbina Rd @ Houston River | OWN | 2025-03-06 | 2027-03-06 | Yes | Yes |   |
| 42 | FW200-0211 | Calcasieu Parish Police Jury | LA 378 @ Bayou Contraband | OWN | 2025-03-07 | 2027-03-07 | Yes | Yes |   |
| 43 | FW200-0212 | Orange County, TX OEM | FM 105 @ Adams Bayou | OWN | 2025-03-13 | 2027-03-13 | Yes | Yes |   |
| 44 | FW200-0017 | Ascension Parish DPW | LA 431 @ Muddy Creek | CTC | 2025-03-21 | 2027-03-21 | Yes | Yes |   |
| 45 | FW200-0117 | Ouachita Parish Police Jury | Prairie Rd @ Cheniere Creek | OWN | 2025-03-25 | 2027-03-25 | Yes | Yes |   |
| 46 | FW200-0116 | City of Baton Rouge / EBR Parish | Jones Creek Rd @ Comite River | CTC | 2025-03-31 | 2027-03-31 | Yes | Yes | Batteries stolen once, has lock bar |
| 47 | FW200-0213 | Ouachita Parish Police Jury | LA 139 @ Youngs Bayou | OWN | 2025-04-07 | 2027-04-07 | Yes | Yes |   |
| 48 | FW200-0214 | Ouachita Parish Police Jury | LA 139 @ Youngs Bayou E | OWN | 2025-04-08 | 2027-04-08 | Yes | Yes |   |
| 49 | FW200-0215 | Jones County, MS EMA | MS 15 @ Bogue Homa E | OWN | 2025-04-08 | 2027-04-08 | Yes | Yes |   |
| 50 | FW200-0216 | Calcasieu Parish Police Jury | LA 27 @ West Fork | OWN | 2025-04-14 | 2027-04-14 | Yes | Yes |   |
| 51 | FW200-0217 | City of Baton Rouge / EBR Parish | Elliott Rd @ Bayou Manchac | CTC | 2025-04-17 | 2027-04-17 | Yes | Yes |   |
| 52 | FW200-0218 | St. Helena Parish Police Jury | LA 10 @ Darling Creek | CTC | 2025-04-21 | 2027-04-21 | Yes | Yes |   |
| 53 | FW200-0219 | Ascension Parish DPW | Bluff Rd @ Bayou Manchac | CTC | 2025-04-22 | 2027-04-22 | Yes | Yes |   |
| 54 | FW200-0021 | St. Tammany Parish DPW | LA 1081 @ Bayou Liberty | OWN | 2025-04-23 | 2027-04-23 | Yes | Yes |   |
| 55 | FW200-0061 | Ascension Parish DPW | Bluff Rd @ Muddy Creek | CTC | 2025-04-25 | 2027-04-25 | Yes | Yes |   |
| 56 | FW200-0220 | City of Baton Rouge / EBR Parish | Siegen Ln @ Beaver Bayou | CTC | 2025-04-29 | 2027-04-29 | Yes | Yes |   |
| 57 | FW200-0221 | Lafayette Consolidated Govt | Verot School Rd @ Isaac Verot Coulee | OWN | 2025-05-02 | 2027-05-02 | Yes | Yes |   |

… (10 more rows in the original file)

**Sheet: By customer**

| First wave by customer and by month |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts from the Fleet tab. CTC = our techs. OWN = customer crew, we ship the parts. |   |   |   |   |   |
| Customer | Serviced by | Active solar stations | Alt 1 first wave | Alt 2 first wave | SK-200 kits held |
| Ascension Parish DPW | CTC | 19 | 5 | 5 | 0 |
| City of Baton Rouge / EBR Parish | CTC | 25 | 6 | 8 | 0 |
| East Feliciana Parish Police Jury | CTC | 10 | 0 | 0 | 0 |
| Livingston Parish OHSEP | CTC | 24 | 3 | 3 | 0 |
| Pointe Coupee Parish Govt | CTC | 7 | 2 | 2 | 0 |
| St. Helena Parish Police Jury | CTC | 9 | 1 | 1 | 0 |
| Tangipahoa Parish Govt | CTC | 20 | 5 | 7 | 0 |
| Vermilion Parish Police Jury | CTC | 9 | 1 | 2 | 0 |
| West Feliciana Parish Govt | CTC | 7 | 2 | 2 | 0 |
| Calcasieu Parish Police Jury | OWN | 22 | 5 | 6 | 2 |
| Jones County, MS EMA | OWN | 11 | 3 | 4 | 1 |
| Lafayette Consolidated Govt | OWN | 22 | 7 | 8 | 2 |
| Orange County, TX OEM | OWN | 12 | 4 | 4 | 1 |
| Ouachita Parish Police Jury | OWN | 15 | 5 | 5 | 1 |
| Pike County, MS EMA | OWN | 11 | 3 | 3 | 1 |
| Rapides Parish Police Jury | OWN | 12 | 0 | 0 | 1 |
| St. Tammany Parish DPW | OWN | 24 | 5 | 5 | 2 |
| Total CTC | CTC | 130 | 25 | 30 | 0 |
| Total OWN | OWN | 129 | 32 | 35 | 11 |
| Total |   | 259 | 57 | 65 | 11 |
| Month due | Alt 1, CTC | Alt 1, OWN | Alt 2, CTC | Alt 2, OWN | Alt 2, all |
| 2026-10-01 | 0 | 0 | 5 | 3 | 8 |
| 2026-11-01 | 4 | 3 | 4 | 3 | 7 |
| 2026-12-01 | 3 | 3 | 3 | 3 | 6 |
| 2027-01-01 | 4 | 4 | 4 | 4 | 8 |
| 2027-02-01 | 3 | 6 | 3 | 6 | 9 |
| 2027-03-01 | 3 | 5 | 3 | 5 | 8 |
| 2027-04-01 | 5 | 5 | 5 | 5 | 10 |
| 2027-05-01 | 3 | 6 | 3 | 6 | 9 |
| Total | 25 | 32 | 30 | 35 | 65 |
| Fleet left after the first wave |   |   | Alt 1 | Alt 2 |   |
| Active solar stations |   |   | 259 | 259 |   |
| Less first wave |   |   | -57 | -65 |   |
| In our yard, built in the old configuration |   |   | 5 | 5 |   |
| Stored by customers, no batteries in them |   |   | 3 | 3 |   |
| June build, kits already pulled |   |   | 6 | 6 |   |
| July builds up to cut-in, old configuration |   |   | 34 | 24 |   |
| Still to convert |   |   | 250 | 232 |   |
| CTC tech hours, first wave |   |   | Alt 1 | Alt 2 |   |
| CTC stations in the wave |   |   | 25 | 30 |   |
| Hours on site per conversion |   |   | 1.5 | 1.25 |   |
| Hours for a plain battery change |   |   | 0.75 | 0.75 |   |
| Total conversion hours |   |   | 37.5 | 37.5 |   |
| Hours above a plain battery change |   |   | 18.75 | 15 |   |
| On-site hours from the ECP. Drive time is not included. |   |   |   |   |   |

**Sheet: Due before cut-in**

| Sets due before cut-in: these get 10-3305 one more time |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For Cheyenne. 5 sets were already past due when the register was updated on June 5. The October stations are here only under Alternative 1. |   |   |   |   |   |   |   |   |
| Serial no | Customer | Site | Serviced by | Battery set date | Set due | Alt 1 | Alt 2 | Flag |
| FW200-0162 | Pointe Coupee Parish Govt | LA 77 @ Bayou Grosse Tete (upper) | CTC | 2024-04-09 | 2026-04-09 | 10-3305 | 10-3305 | Past due |
| FW200-0163 | Tangipahoa Parish Govt | Pumpkin Center Rd @ Tangipahoa River | CTC | 2024-04-11 | 2026-04-11 | 10-3305 | 10-3305 | Past due |
| FW200-0164 | Tangipahoa Parish Govt | Pumpkin Center Rd @ Ponchatoula Creek | CTC | 2024-05-10 | 2026-05-10 | 10-3305 | 10-3305 | Past due |
| FW200-0165 | Livingston Parish OHSEP | Springfield Rd @ Dumplin Creek | CTC | 2024-05-13 | 2026-05-13 | 10-3305 | 10-3305 | Past due |
| FW200-0166 | Livingston Parish OHSEP | Florida Blvd @ Grays Creek | CTC | 2024-05-24 | 2026-05-24 | 10-3305 | 10-3305 | Past due |
| FW200-0167 | East Feliciana Parish Police Jury | LA 19 @ Comite River | CTC | 2024-06-10 | 2026-06-10 | 10-3305 | 10-3305 | Due in June |
| FW200-0168 | Livingston Parish OHSEP | Arnold Rd @ Grays Creek | CTC | 2024-06-21 | 2026-06-21 | 10-3305 | 10-3305 | Due in June |
| FW200-0169 | Lafayette Consolidated Govt | Vincent Rd @ Coulee Ile des Cannes | OWN | 2024-07-01 | 2026-07-01 | 10-3305 | 10-3305 |   |
| FW200-0170 | Vermilion Parish Police Jury | LA 335 @ Coulee Kenny | CTC | 2024-07-05 | 2026-07-05 | 10-3305 | 10-3305 |   |
| FW200-0138 | Ouachita Parish Police Jury | LA 34 @ Bayou DeSiard | OWN | 2024-07-12 | 2026-07-12 | 10-3305 | 10-3305 |   |
| FW200-0171 | East Feliciana Parish Police Jury | LA 63 @ Sandy Creek W | CTC | 2024-07-15 | 2026-07-15 | 10-3305 | 10-3305 |   |
| FW200-0135 | St. Tammany Parish DPW | LA 36 @ Little Bogue Falaya | OWN | 2024-07-19 | 2026-07-19 | 10-3305 | 10-3305 |   |
| FW200-0014 | West Feliciana Parish Govt | Solitude Rd @ Alexander Creek | CTC | 2024-07-20 | 2026-07-20 | 10-3305 | 10-3305 |   |
| FW200-0025 | Rapides Parish Police Jury | LA 488 @ Calcasieu River | OWN | 2024-07-24 | 2026-07-24 | 10-3305 | 10-3305 |   |
| FW200-0077 | Ascension Parish DPW | Bluff Rd @ New River | CTC | 2024-07-26 | 2026-07-26 | 10-3305 | 10-3305 |   |
| FW200-0174 | Vermilion Parish Police Jury | LA 699 @ Coulee Kenny | CTC | 2024-08-06 | 2026-08-06 | 10-3305 | 10-3305 |   |
| FW200-0175 | St. Tammany Parish DPW | LA 1077 @ Abita River | OWN | 2024-08-07 | 2026-08-07 | 10-3305 | 10-3305 |   |
| FW200-0080 | Tangipahoa Parish Govt | Wardline Rd @ Bedico Creek | CTC | 2024-08-09 | 2026-08-09 | 10-3305 | 10-3305 |   |
| FW200-0176 | Tangipahoa Parish Govt | LA 1054 @ Chappepeela Creek | CTC | 2024-08-12 | 2026-08-12 | 10-3305 | 10-3305 |   |
| FW200-0010 | Pike County, MS EMA | MS 48 @ Bogue Chitto | OWN | 2024-08-14 | 2026-08-14 | 10-3305 | 10-3305 |   |
| FW200-0012 | Livingston Parish OHSEP | Cane Market Rd @ West Colyell | CTC | 2024-08-14 | 2026-08-14 | 10-3305 | 10-3305 |   |
| FW200-0032 | Ouachita Parish Police Jury | Prairie Rd @ Bayou DeSiard | OWN | 2024-08-19 | 2026-08-19 | 10-3305 | 10-3305 |   |
| FW200-0177 | Calcasieu Parish Police Jury | Corbina Rd @ West Fork | OWN | 2024-08-21 | 2026-08-21 | 10-3305 | 10-3305 |   |
| FW200-0057 | St. Tammany Parish DPW | LA 36 @ Abita River | OWN | 2024-08-28 | 2026-08-28 | 10-3305 | 10-3305 |   |
| FW200-0178 | Jones County, MS EMA | Lower Myrick Rd @ Leaf River | OWN | 2024-09-06 | 2026-09-06 | 10-3305 | 10-3305 |   |
| FW200-0013 | Livingston Parish OHSEP | LA 447 @ Hornsby Creek | CTC | 2024-09-12 | 2026-09-12 | 10-3305 | 10-3305 |   |
| FW200-0179 | East Feliciana Parish Police Jury | LA 959 @ Comite River W | CTC | 2024-09-13 | 2026-09-13 | 10-3305 | 10-3305 |   |
| FW200-0180 | Calcasieu Parish Police Jury | Gulf Hwy @ Bayou Contraband | OWN | 2024-09-16 | 2026-09-16 | 10-3305 | 10-3305 |   |
| FW200-0181 | Jones County, MS EMA | MS 15 @ Tallahala Creek | OWN | 2024-09-20 | 2026-09-20 | 10-3305 | 10-3305 |   |
| FW200-0115 | Pike County, MS EMA | Leatherwood Rd @ Topisaw Creek | OWN | 2024-09-25 | 2026-09-25 | 10-3305 | 10-3305 |   |
| FW200-0143 | Ascension Parish DPW | LA 431 @ Henderson Bayou | CTC | 2024-09-26 | 2026-09-26 | 10-3305 | 10-3305 |   |
| FW200-0182 | Orange County, TX OEM | FM 1130 @ Cow Bayou | OWN | 2024-09-30 | 2026-09-30 | 10-3305 | 10-3305 |   |
| FW200-0183 | Vermilion Parish Police Jury | LA 82 @ Coulee Kenny | CTC | 2024-10-04 | 2026-10-04 | 10-3305 | Convert |   |
| FW200-0184 | Lafayette Consolidated Govt | W Broussard Rd @ Coulee Mine | OWN | 2024-10-08 | 2026-10-08 | 10-3305 | Convert |   |
| FW200-0185 | Tangipahoa Parish Govt | LA 40 @ Chappepeela Creek | CTC | 2024-10-10 | 2026-10-10 | 10-3305 | Convert |   |
| FW200-0186 | City of Baton Rouge / EBR Parish | Frenchtown Rd @ Jones Creek | CTC | 2024-10-22 | 2026-10-22 | 10-3305 | Convert |   |
| FW200-0187 | Tangipahoa Parish Govt | Wardline Rd @ Chappepeela Creek | CTC | 2024-10-22 | 2026-10-22 | 10-3305 | Convert |   |
| FW200-0069 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Jones Creek | CTC | 2024-10-23 | 2026-10-23 | 10-3305 | Convert |   |
| FW200-0188 | Calcasieu Parish Police Jury | Gulf Hwy @ West Fork | OWN | 2024-10-23 | 2026-10-23 | 10-3305 | Convert |   |
| FW200-0038 | Jones County, MS EMA | MS 15 @ Bogue Homa | OWN | 2024-10-31 | 2026-10-31 | 10-3305 | Convert |   |
| The 7 sets past due or due in June need 14 batteries, which matches the 14 allocated on the stock report. |   |   |   |   |   |   |   |   |

**Sheet: Fleet**

| Full station register with due dates and first-wave flags |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Register updated 06/05/2026. Due = battery set date + 24 months. In the wave = config S, status Active, due from the first day of the cut-in month through May 31, 2027. |   |   |   |   |   |   |   |   |   |   |   |
| Serial no | Customer | Site | Config | Status | Commissioned | Battery set date | Serviced by | Notes | Set due | Alt 1 first wave | Alt 2 first wave |
| FW200-0001 | Livingston Parish OHSEP | LA 16 @ Hornsby Creek | S | Active | 2019-03-05 | 2025-09-03 | CTC |   | 2027-09-03 | No | No |
| FW200-0002 | Jones County, MS EMA | MS 28 @ Leaf River | S | Retired | 2019-03-20 | 2024-02-04 | OWN | Customer moved to USGS gauge | 2026-02-04 | No | No |
| FW200-0003 | Lafayette Consolidated Govt | Landry Rd @ Vermilion River | S | Active | 2019-03-21 | 2024-12-09 | OWN |   | 2026-12-09 | Yes | Yes |
| FW200-0004 | Livingston Parish OHSEP | LA 16 @ Grays Creek | S | Active | 2019-04-15 | 2026-05-07 | CTC |   | 2028-05-07 | No | No |
| FW200-0005 | Vermilion Parish Police Jury | LA 335 @ Vermilion River | S | Active | 2019-04-24 | 2025-08-28 | CTC |   | 2027-08-28 | No | No |
| FW200-0006 | Ouachita Parish Police Jury | LA 34 @ Cheniere Creek | S | Active | 2019-04-30 | 2026-03-17 | OWN |   | 2028-03-17 | No | No |
| FW200-0007 | Tangipahoa Parish Govt | Wardline Rd @ Tangipahoa River | S | Active | 2019-05-10 | 2026-01-14 | CTC |   | 2028-01-14 | No | No |
| FW200-0008 | St. Tammany Parish DPW | Penn Mill Rd @ Bayou Liberty | S | Active | 2019-05-29 | 2025-09-12 | OWN |   | 2027-09-12 | No | No |
| FW200-0009 | City of Baton Rouge / EBR Parish | Greenwell Springs Rd @ Beaver Bayou | S | Active | 2019-06-14 | 2026-03-20 | CTC |   | 2028-03-20 | No | No |
| FW200-0010 | Pike County, MS EMA | MS 48 @ Bogue Chitto | S | Active | 2019-06-27 | 2024-08-14 | OWN |   | 2026-08-14 | No | No |
| FW200-0011 | Orange County, TX OEM | FM 408 @ Tiger Creek | S | Active | 2019-06-28 | 2026-03-16 | OWN |   | 2028-03-16 | No | No |
| FW200-0012 | Livingston Parish OHSEP | Cane Market Rd @ West Colyell | S | Active | 2019-07-11 | 2024-08-14 | CTC | Bucket truck needed for beacon | 2026-08-14 | No | No |
| FW200-0013 | Livingston Parish OHSEP | LA 447 @ Hornsby Creek | S | Active | 2019-07-12 | 2024-09-12 | CTC |   | 2026-09-12 | No | No |
| FW200-0014 | West Feliciana Parish Govt | Solitude Rd @ Alexander Creek | S | Active | 2019-07-24 | 2024-07-20 | CTC |   | 2026-07-20 | No | No |
| FW200-0015 | Lafayette Consolidated Govt | Duhon Rd @ Isaac Verot Coulee | S | Active | 2019-08-19 | 2026-04-01 | OWN |   | 2028-04-01 | No | No |
| FW200-0016 | Calcasieu Parish Police Jury | Corbina Rd @ Bayou Contraband | S | Active | 2019-08-21 | 2025-08-20 | OWN |   | 2027-08-20 | No | No |
| FW200-0017 | Ascension Parish DPW | LA 431 @ Muddy Creek | S | Active | 2019-09-07 | 2025-03-21 | CTC |   | 2027-03-21 | Yes | Yes |
| FW200-0018 | Livingston Parish OHSEP | LA 447 @ Dumplin Creek | S | Active | 2019-09-25 | 2026-01-02 | CTC |   | 2028-01-02 | No | No |
| FW200-0019 | Lafayette Consolidated Govt | Verot School Rd @ Coulee Ile des Cannes | S | Retired | 2019-09-25 | 2023-02-18 | OWN | Scrapped, flood damage | 2025-02-18 | No | No |
| FW200-0020 | Ascension Parish DPW | LA 42 @ Henderson Bayou | S | Active | 2019-10-15 | 2025-06-20 | CTC |   | 2027-06-20 | No | No |
| FW200-0021 | St. Tammany Parish DPW | LA 1081 @ Bayou Liberty | S | Active | 2019-10-30 | 2025-04-23 | OWN |   | 2027-04-23 | Yes | Yes |
| FW200-0022 | St. Tammany Parish DPW | Brewster Rd @ Tchefuncte River | S | Active | 2019-11-05 | 2025-09-09 | OWN |   | 2027-09-09 | No | No |
| FW200-0023 | St. Tammany Parish DPW | LA 1077 @ Little Bogue Falaya | S | Active | 2019-11-17 | 2026-02-06 | OWN |   | 2028-02-06 | No | No |
| FW200-0024 | Rapides Parish Police Jury | LA 121 @ Flagon Bayou | S | Active | 2019-11-25 | 2025-10-31 | OWN |   | 2027-10-31 | No | No |
| FW200-0025 | Rapides Parish Police Jury | LA 488 @ Calcasieu River | S | Active | 2019-12-02 | 2024-07-24 | OWN | Wasps | 2026-07-24 | No | No |
| FW200-0026 | Pointe Coupee Parish Govt | LA 78 @ Bayou Grosse Tete | S | Active | 2019-12-06 | 2025-10-07 | CTC |   | 2027-10-07 | No | No |
| FW200-0027 | St. Tammany Parish DPW | LA 36 @ Bogue Falaya | S | Active | 2019-12-10 | 2025-05-22 | OWN |   | 2027-05-22 | Yes | Yes |
| FW200-0028 | Lafayette Consolidated Govt | W Broussard Rd @ Isaac Verot Coulee | S | Active | 2020-01-09 | 2025-07-01 | OWN |   | 2027-07-01 | No | No |
| FW200-0029 | Pike County, MS EMA | Leatherwood Rd @ Tangipahoa River | S | Active | 2020-01-27 | 2026-05-19 | OWN |   | 2028-05-19 | No | No |
| FW200-0030 | Tangipahoa Parish Govt | Wardline Rd @ Ponchatoula Creek | S | Active | 2020-02-13 | 2025-07-30 | CTC |   | 2027-07-30 | No | No |
| FW200-0031 | St. Tammany Parish DPW | Brewster Rd @ Little Bogue Falaya | S | Active | 2020-02-25 | 2026-05-06 | OWN |   | 2028-05-06 | No | No |
| FW200-0032 | Ouachita Parish Police Jury | Prairie Rd @ Bayou DeSiard | S | Active | 2020-02-26 | 2024-08-19 | OWN |   | 2026-08-19 | No | No |
| FW200-0033 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Ward Creek | S | Active | 2020-03-16 | 2026-02-03 | CTC |   | 2028-02-03 | No | No |
| FW200-0034 | East Feliciana Parish Police Jury | LA 19 @ Sandy Creek | S | Active | 2020-03-23 | 2026-04-05 | CTC |   | 2028-04-05 | No | No |
| FW200-0035 | Ouachita Parish Police Jury | LA 34 @ Youngs Bayou | S | Active | 2020-03-24 | 2025-07-31 | OWN |   | 2027-07-31 | No | No |
| FW200-0036 | City of Baton Rouge / EBR Parish | Hooper Rd @ Bayou Manchac | S | Active | 2020-04-07 | 2026-01-16 | CTC |   | 2028-01-16 | No | No |
| FW200-0037 | Orange County, TX OEM | FM 1130 @ Adams Bayou | S | Active | 2020-04-24 | 2025-07-25 | OWN |   | 2027-07-25 | No | No |
| FW200-0038 | Jones County, MS EMA | MS 15 @ Bogue Homa | S | Active | 2020-05-13 | 2024-10-31 | OWN |   | 2026-10-31 | No | Yes |
| FW200-0039 | Calcasieu Parish Police Jury | Gulf Hwy @ Houston River | S | Active | 2020-05-26 | 2026-05-27 | OWN |   | 2028-05-27 | No | No |
| FW200-0040 | Lafayette Consolidated Govt | Vincent Rd @ Isaac Verot Coulee | S | Active | 2020-05-27 | 2025-10-14 | OWN |   | 2027-10-14 | No | No |
| FW200-0041 | Orange County, TX OEM | FM 105 @ Tiger Creek | S | Active | 2020-06-19 | 2025-01-07 | OWN |   | 2027-01-07 | Yes | Yes |
| FW200-0042 | Ascension Parish DPW | LA 42 @ Muddy Creek | S | Retired | 2020-06-30 | 2024-04-19 | CTC | Removed, bridge replaced | 2026-04-19 | No | No |
| FW200-0043 | City of Baton Rouge / EBR Parish | Denham Rd @ Bayou Manchac | S | Active | 2020-07-02 | 2025-11-05 | CTC |   | 2027-11-05 | No | No |
| FW200-0044 | St. Tammany Parish DPW | Brewster Rd @ Bogue Falaya | S | Active | 2020-07-08 | 2025-08-06 | OWN |   | 2027-08-06 | No | No |
| FW200-0045 | Calcasieu Parish Police Jury | Corbina Rd @ English Bayou | S | Active | 2020-07-24 | 2025-06-10 | OWN | Panel shaded, trim yearly | 2027-06-10 | No | No |
| FW200-0046 | Rapides Parish Police Jury | LA 121 @ Bayou Rapides | S | Active | 2020-08-12 | 2025-06-07 | OWN |   | 2027-06-07 | No | No |
| FW200-0047 | City of Baton Rouge / EBR Parish | Pecue Ln @ Bayou Manchac | S | Active | 2020-08-24 | 2025-08-20 | CTC |   | 2027-08-20 | No | No |
| FW200-0048 | St. Tammany Parish DPW | LA 36 @ Bayou Liberty | S | Retired | 2020-08-27 | 2024-04-23 | OWN | Removed, bridge replaced | 2026-04-23 | No | No |
| FW200-0049 | East Feliciana Parish Police Jury | LA 19 @ Redwood Creek | S | Retired | 2020-09-17 | 2024-03-10 | CTC | Hit by truck, not rebuilt | 2026-03-10 | No | No |
| FW200-0050 | Jones County, MS EMA | Lower Myrick Rd @ Bogue Homa | S | Stored | 2020-09-18 |   | OWN | In customer barn, batteries removed |   | No | No |
| FW200-0051 | Ascension Parish DPW | Parker Rd @ Henderson Bayou | S | Active | 2020-10-01 | 2025-02-20 | CTC |   | 2027-02-20 | Yes | Yes |
| FW200-0052 | Tangipahoa Parish Govt | LA 1054 @ Ponchatoula Creek | S | Active | 2020-10-13 | 2026-03-03 | CTC |   | 2028-03-03 | No | No |
| FW200-0053 | Pike County, MS EMA | MS 570 @ Bogue Chitto | S | Active | 2020-10-15 | 2025-01-13 | OWN |   | 2027-01-13 | Yes | Yes |
| FW200-0054 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Comite River | S | Stored | 2020-11-02 |   | CTC | Pulled for bridge work, batteries removed |   | No | No |
| FW200-0055 | St. Helena Parish Police Jury | LA 1042 @ Tickfaw River | S | Active | 2020-11-18 | 2025-07-14 | CTC |   | 2027-07-14 | No | No |
| FW200-0056 | St. Tammany Parish DPW | Brewster Rd @ Bayou Liberty | S | Retired | 2020-11-24 | 2025-03-17 | OWN | Customer moved to USGS gauge | 2027-03-17 | No | No |
| FW200-0057 | St. Tammany Parish DPW | LA 36 @ Abita River | S | Active | 2020-12-10 | 2024-08-28 | OWN |   | 2026-08-28 | No | No |

… (243 more rows in the original file)

**Sheet: Source data**

| Source data |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the stock report (close 06/08/2026), build schedule (06/01/2026), service issues (Jun 2025 to May 2026) and vendor quotes. Yellow = typed in from a source. |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Build | Kit pull | Qty | First SN | Last SN | For |   |   |   |   |   |   |
| FW-200 | Jun 2026 | 2026-06-01 | 6 | FW200-0301 | FW200-0306 | Livingston 4, stock 2 |   |   |   |   |   |   |
| FW-200 | Jul 2026 | 2026-07-01 | 8 | FW200-0307 | FW200-0314 | St. Tammany 5, Ascension 3 |   |   |   |   |   |   |
| FW-200 | Aug 2026 | 2026-08-03 | 8 | FW200-0315 | FW200-0322 | Calcasieu 6, stock 2 |   |   |   |   |   |   |
| FW-200 | Sep 2026 | 2026-09-01 | 8 | FW200-0323 | FW200-0330 | EBR City-Parish 8 |   |   |   |   |   |   |
| FW-200 | Oct 2026 | 2026-10-01 | 10 | FW200-0331 | FW200-0340 | Lafayette 6, Pike Co. 4 |   |   |   |   |   |   |
| FW-200 | Nov 2026 | 2026-11-02 | 8 | FW200-0341 | FW200-0348 | Tangipahoa 5, stock 3 |   |   |   |   |   |   |
| FW-200 | Dec 2026 | 2026-12-01 | 6 | FW200-0349 | FW200-0354 | Orange Co. 4, stock 2 |   |   |   |   |   |   |
| RG-50 | Jun 2026 | 2026-06-01 | 2 | RG50-0088 | RG50-0089 | Stock |   |   |   |   |   |   |
| RG-50 | Jul 2026 | 2026-07-01 | 2 | RG50-0090 | RG50-0091 | Stock |   |   |   |   |   |   |
| RG-50 | Aug 2026 | 2026-08-03 | 2 | RG50-0092 | RG50-0093 | Stock |   |   |   |   |   |   |
| RG-50 | Sep 2026 | 2026-09-01 | 2 | RG50-0094 | RG50-0095 | Stock |   |   |   |   |   |   |
| RG-50 | Oct 2026 | 2026-10-01 | 2 | RG50-0096 | RG50-0097 | Stock |   |   |   |   |   |   |
| RG-50 | Nov 2026 | 2026-11-02 | 2 | RG50-0098 | RG50-0099 | Stock |   |   |   |   |   |   |
| RG-50 | Dec 2026 | 2026-12-01 | 2 | RG50-0100 | RG50-0101 | Stock |   |   |   |   |   |   |
| Stock, usage and where-used |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no | Description | MAIN | VAN | MRB (not usable) | Allocated | Unit cost | On order | Open order | Issues, 12 months, all products | Qty per FW-200 (S) | Qty per RG-50 | Used on |
| 10-3305 | Battery AGM 12 V 35 Ah | 74 | 12 | 9 | 14 | 92.4 | 120 | PO 26-0412 (60, due Jul 6), PO 26-0455 (60, due Sep 8) | 204 | 2 | 0 | FW-200 (S), SK-200 |
| 10-4410 | Charge controller 10 A PWM | 26 | 4 | 5 | 3 | 78.5 | 10 | PO 26-0398 (10, due Jul 20) | 36 | 1 | 1 | FW-200 (S), RG-50, SK-200 |
| 20-1182 | Tray, battery, 2 x 35 Ah | 45 | 0 | 0 | 0 | 41 | 30 | PO 26-0431 (30, due Aug 3) | 0 | 1 | 0 | FW-200 (S) |
| 20-1190 | Strap, hold-down | 210 | 0 | 0 | 10 | 3.15 | 0 |   | 42 | 2 | 1 | FW-200 (S), FW-100, RG-50 |
| 30-2207 | Harness, battery to controller | 40 | 0 | 0 | 0 | 27.6 | 20 | WO 3318 (20, due Aug 14) | 6 | 1 | 0 | FW-200 (S) |
| 40-0071 | Label, lead-acid battery | 318 | 0 | 0 | 0 | 1.1 | 0 |   | 0 | 1 | 1 | FW-200 (S), FW-100, RG-50 |
| 40-0075 | Label, wiring diagram, Rev C | 64 | 0 | 0 | 0 | 2.35 | 0 |   | 0 | 1 | 0 | FW-200 (S) |
| SK-200 | Site spares kit FW-200 (finished) | 3 | 0 | 0 | 0 | 318.64 | 0 |   | 2 | 0 | 0 | Customer spares |
| 40-0071 is not on the 12-month issue report, so its service use is taken as zero. 10-3120, 10-4415 and 20-1204 are on the stock report but do not change under either alternative. |   |   |   |   |   |   |   |   |   |   |   |   |
| Vendor terms |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no | Description | Supplier | Minimum | Step | Lead time, weeks | Unit price | Source |   |   |   |   |   |
| 10-3340 | Battery LiFePO4 12.8 V 50 Ah | Meridian | 40 | 4 | 14 | 318 | MQ-20618, valid to Jul 27 |   |   |   |   |   |
| 10-3352 | Battery pure lead AGM 12 V 38 Ah | Gulf States | 12 | 12 | 8 | 148 | 26-1187, valid to Jul 16 |   |   |   |   |   |
| 10-4460 | Charge controller 15 A MPPT | Solvane | 10 | 5 | 12 | 146 | S-77304, valid to Jul 21 |   |   |   |   |   |
| 20-1240 | Bracket, single pack | Plank Road | 1 | 1 | 5 | 36 | ECP section 7 |   |   |   |   |   |
| 30-2260 | Harness, keyed, 4-lead | ECP section 7 | 1 | 1 | 6 | 34 | ECP section 7 |   |   |   |   |   |
| 30-2208 | Harness, reworked from 30-2207 | In-house | 1 | 1 | 2 | 27.6 | Priced as a 30-2207; temperature lead not priced |   |   |   |   |   |
| 10-4410 | Charge controller 10 A, last order | Solvane | 25 | 5 | 8 | 78.5 | EOL-26-04, order by Jun 30, NCNR |   |   |   |   |   |

## F-LOG-12\_ECP-0147\_RevA.docx

[Open the file](output/F-LOG-12_ECP-0147_RevA.docx) · Word document, 47 KB

| ECP no. and revision | ECP-0147 Rev A                                   | Product           | FW-200 config S (solar). Config AC not affected |
|----------------------|--------------------------------------------------|-------------------|-------------------------------------------------|
| Title                | FW-200 battery and charge controller replacement | Change board date | Thursday, June 18, 2026                         |
| Prepared by          |                                                  | Date              | June 9, 2026. Stock as of close June 8, 2026    |

#### 1. Logistics position

*Support, support with conditions, or do not support. Give the conditions. Then say which alternative Logistics prefers and why.*

[TABLE]

#### 2. Where used and interchangeability

| **Part affected**           | **Used on (products and kits)** | **Alt 1 effect**                                                                                                                                            | **Alt 2 effect**                                                                                                                                |
|-----------------------------|---------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **10-3305 battery 35 Ah**   | FW-200 (S), SK-200              | Never in a converted station. The lithium pack 10-3340 never goes in an unconverted one. The keyed harness blocks both. Stock both until the fleet is done. | Emergency use only in a converted station. The new 10-3352 fits both, always as a pair, but will not reach full life in an unconverted station. |
| **10-4410 controller**      | FW-200 (S), RG-50, SK-200       | 10-4460 does not fit an unconverted station. A failed 10-4410 means a full conversion. **RG-50 still needs 10-4410, and the ECP does not cover it.**        | Same as Alt 1, including RG-50.                                                                                                                 |
| **20-1182 tray**            | FW-200 (S)                      | Replaced by bracket 20-1240.                                                                                                                                | No change.                                                                                                                                      |
| **20-1190 strap**           | FW-200 (S), FW-100, RG-50       | Comes off FW-200. FW-100 and RG-50 still use it.                                                                                                            | No change.                                                                                                                                      |
| **30-2207 harness**         | FW-200 (S)                      | Replaced by 30-2260. Not interchangeable.                                                                                                                   | Reworked to 30-2208 (fourth lead).                                                                                                              |
| **40-0071 lead-acid label** | FW-200 (S), FW-100, RG-50       | Replaced on FW-200 by 40-0088. FW-100 and RG-50 still use it.                                                                                               | No change.                                                                                                                                      |
| **40-0075 wiring label**    | FW-200 (S)                      | Rev C to Rev D.                                                                                                                                             | Rev C to Rev D.                                                                                                                                 |
| **SK-200 spares kit**       | Customer spares, 11 held        | Old kit serves unconverted stations only. New kit serves converted stations only.                                                                           | Controller and harness follow the station. The new batteries serve either.                                                                      |

#### 3. Cut-in

|                                                  | **Alternative 1**                                                                                          | **Alternative 2**                                                                                            |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Pacing part and dock date**                    | 10-3340 battery, 14 weeks. Docks Monday, September 28, 2026. Controller docks September 14.                | 10-4460 controller, 12 weeks. Docks Monday, September 14, 2026. Batteries dock August 17.                    |
| **Through receiving and first article**          | Receiving done October 5. First article done October 19 (10 working days).                                 | Receiving done September 21. First article done September 28 (5 working days).                               |
| **Earliest supportable build and kit pull date** | November 2026 build, kit pull November 2. 9 working days of slack.                                         | October 2026 build, kit pull October 1. 2 working days of slack.                                             |
| **First serial number**                          | FW200-0341                                                                                                 | FW200-0331                                                                                                   |
| **Against Engineering target**                   | **Two months later.** September kits pull September 1. To make that, batteries had to be ordered by May 4. | **One month later.** September kits pull September 1. To make that, controllers had to be ordered by May 25. |

#### 4. Stock and open orders

*One line per affected part per alternative. Codes are on the last page.*

| **Alt** | **Part no**   | **Available** | **On order** | **Needed to cut-in** | **Left over (short)** | **Code** | **Value \$** | **Action and last date to act**                                                                                                 |
|---------|---------------|---------------|--------------|----------------------|-----------------------|----------|--------------|---------------------------------------------------------------------------------------------------------------------------------|
| 1       | 10-3305       | 72            | 120          | 136                  | 56                    | V, U     | 5,174.40     | Cut PO 26-0455 by 48 and keep 12. Last day Friday, August 7. PO 26-0412 stays. 8 left for theft and lightning losses.           |
| 1       | 10-4410       | 27            | 10           | 54                   | \(17\)                | U, H     | (1,334.50)   | Order 40 by June 30, \$3,140, no cancel or return. 17 cover the gap, 23 hold for RG-50. Vendor minimum is 25.                   |
| 1       | 20-1182       | 45            | 30           | 34                   | 41                    | V, S     | 1,681.00     | Cancel PO 26-0431 by June 26, before it ships. Fee \$492. Scrap the 11 left (\$451).                                            |
| 1       | 20-1190       | 200           | 0            | 90                   | 110                   | H        | 346.50       | Hold for FW-100 and RG-50.                                                                                                      |
| 1       | 30-2207       | 40            | 20           | 36                   | 24                    | V, U     | 662.40       | Pull WO 3318 by June 30. 4 left for service.                                                                                    |
| 1       | 40-0071       | 318           | 0            | 42                   | 276                   | H        | 303.60       | Hold for FW-100 and RG-50.                                                                                                      |
| 1       | 40-0075 Rev C | 64            | 0            | 34                   | 30                    | S        | 70.50        | Scrap after the October kit pull.                                                                                               |
| 1       | SK-200        | 3             | 0            | 1                    | 2                     | U        | 637.28       | Use for customers with unconverted stations.                                                                                    |
| 2       | 10-3305       | 72            | 120          | 99                   | 93                    | V, U     | 8,593.20     | Cancel all 60 on PO 26-0455, \$5,544. Last day Friday, August 7. PO 26-0412 stays. 33 left for service on unconverted stations. |
| 2       | 10-4410       | 27            | 10           | 39                   | \(2\)                 | U, H     | (157.00)     | Order 25 by June 30, \$1,962.50, no cancel or return. 2 cover the gap, 23 hold for RG-50.                                       |
| 2       | 20-1182       | 45            | 30           | 24                   | 51                    | N        | 2,091.00     | Still used. Keep PO 26-0431.                                                                                                    |
| 2       | 20-1190       | 200           | 0            | 65                   | 135                   | N        | 425.25       | Still used.                                                                                                                     |
| 2       | 30-2207       | 40            | 20           | 26                   | 34                    | R        | 938.40       | Keep WO 3318. Rework all 34 to 30-2208.                                                                                         |
| 2       | 40-0071       | 318           | 0            | 30                   | 288                   | N        | 316.80       | Still used.                                                                                                                     |
| 2       | 40-0075 Rev C | 64            | 0            | 24                   | 40                    | S        | 94.00        | Scrap after the September kit pull.                                                                                             |
| 2       | SK-200        | 3             | 0            | 1                    | 2                     | U        | 637.28       | Use for customers with unconverted stations.                                                                                    |

#### 5. Fielded stations

[TABLE]

#### 6. Spares and first buy

[TABLE]

#### 7. Packaging, handling, storage and shipping

|                                         | **Alternative 1**                                                                                                                                                                                                         | **Alternative 2**                                                                                                                             |
|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **Transport class and how we may ship** | UN 3480, Class 9. At 640 Wh it is over the small-battery limit, so every shipment is fully regulated. Ground, in the maker's UN 4G box. A station shipped with the pack inside is also Class 9 (UN 3481).                 | UN 2800, nonspillable. Ground or air, terminals covered, case marked NONSPILLABLE. Same as today.                                             |
| **Emergency shipments**                 | No overnight air on our accounts. Lithium this size cannot go on passenger aircraft. Cargo aircraft would need a carrier agreement and full papers. Plan on ground. Unconverted stations can still get 10-3305 overnight. | Overnight air works as it does now. A pair is one 66 lb carton against 47 lb of battery today, so it will cost more.                          |
| **Carrier accounts and papers**         | Parcel: needs a hazardous materials agreement. None on file. LTL: our carrier takes Class 9 with proper papers. Damaged or swollen packs must not be shipped. Call Meridian first.                                        | No change to accounts or papers.                                                                                                              |
| **Storage in our warehouse**            | Over 3 months, 32 to 95 F. Our warehouse reaches 94 to 98 F on summer afternoons, so it does not qualify in summer. Check voltage every 6 months. Customer barns have the same problem.                                   | Uses the same rack. 24 months at 77 F before a charge, about 12 at 95 F. The rack has 96 positions, so 204 must come in about three releases. |
| **Handling**                            | One 13.2 lb pack. One-person lift. Keep away from lead-acid stock so they are not mixed up.                                                                                                                               | Two at 31.5 lb. Lift one at a time. The 66 lb carton needs a cart or two people.                                                              |

#### 8. Documents

| **Doc no**                    | **Title**                       | **Alt 1 (Y/N)** | **Alt 2 (Y/N)** | **Pages** | **What changes**                                                                                           |
|-------------------------------|---------------------------------|-----------------|-----------------|-----------|------------------------------------------------------------------------------------------------------------|
| **IM-200**                    | Installation Manual             | Y               | Y               | 9         | Parts, power wiring diagram. Cover old and new by serial number.                                           |
| **OM-200**                    | Operation & Maintenance Manual  | Y               | Y               | 11        | Battery care, controller lamp codes. Cover old and new.                                                    |
| **IPC-200**                   | Illustrated Parts Catalog       | Y               | Y               | 4         | New part numbers, serial number breaks.                                                                    |
| **FSI-031**                   | Battery Set Replacement         | Y               | Y               | 6         | Alt 1: new procedure for one pack. Alt 2: new battery, pairs only.                                         |
| **FSI-044**                   | Charge Controller Setup         | Y               | Y               | 4         | New controller profile switch and probe. Keep old settings for unconverted stations.                       |
| **WI-P-210**                  | Assembly: Power Tray            | Y               | Y               | 12        | Alt 1: bracket, pack, harness. Alt 2: battery, controller, 4-lead harness.                                 |
| **WI-S-015**                  | Packing and Shipping Batteries  | Y               | N               | 5         | Alt 1: add Class 9. Alt 2: already covers any nonspillable battery.                                        |
| **WI-S-022**                  | Battery Storage and Top-Charge  | Y               | Y               | 3         | Alt 1: temperature limits, 6-month check. Alt 2: add part number and interval.                             |
| **QI-107**                    | Receiving Inspection: Batteries | Y               | Y               | 2         | Voltage limits for the new battery.                                                                        |
| **QI-112**                    | Final Test: FW-200              | Y               | Y               | 3         | Alt 1: timed discharge replaces conductance test. Alt 2: reference value 480. Both: controller set points. |
| **SDS-01**                    | Safety Data Sheet Binder        | Y               | Y               | 8         | Add the sheet for the new battery. Shop and all vans.                                                      |
| **QC-200**                    | Customer Quick Card             | Y               | N               | 1         | Alt 1: photo changes to one pack. Alt 2: still two batteries on the same tray.                             |
| **TD-05**                     | Field Tech Class: Power System  | Y               | Y               | 22        | New controller for both. Alt 1: lithium and a new test method.                                             |
| **PL-SK200**                  | SK-200 Packing List             | Y               | Y               | 1         | New kit contents.                                                                                          |
| **SPL-26**                    | Spare Parts Price List 2026     | Y               | Y               | 2         | New parts and prices.                                                                                      |
| **IM-RG50**                   | RG-50 Rain Gauge Manual         | N               | N               | 3         | Stays on 10-4410 for now. Changes when RG-50 gets its own ECP.                                             |
| **FSI-038, WI-P-233, OM-BCN** | Radar, Mast and Base, Beacon    | N               | N               | \-        | No parts from this change.                                                                                 |
| **New**                       | Field conversion instruction    | Y               | Y               | New       | Nothing covers converting a fielded station. Needed for our techs and for customer crews.                  |
| **Total pages**               | Existing documents marked Y     | 93              | 87              |           | 15 documents for Alt 1, 13 for Alt 2. Ready 8 weeks from approval, August 13.                              |

#### 9. Training, tools and test equipment

| **Item**                                 | **Alternative 1**                                                                                       | **Alternative 2**                                                                                 |
|------------------------------------------|---------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| **Field techs (5)**                      | New lithium and controller class. Last power class was November 2024.                                   | Short briefing on the new controller, probe and harness.                                          |
| **Customer crews (8 customers)**         | Conversion, which battery goes in which station, storage, what to do with a damaged pack.               | Conversion steps and the controller profile switch.                                               |
| **Shipping and receiving (2)**           | Class 9 lithium training before the first pack docks. They are trained for nonspillable batteries only. | No new training. Current training is from May 2024, so plan the three-year refresher by May 2027. |
| **Power tray assembly (3)**              | New bracket, pack and keyed harness.                                                                    | New harness and probe. 0.3 bench hour per reworked harness.                                       |
| **Conductance testers (3, one per van)** | Do not give a valid reading. Vans need a portable load tester.                                          | Work. Use reference value 480.                                                                    |
| **Bench chargers (2, AGM only)**         | Cannot be used. Buy a lithium charger, 14.4 V.                                                          | Work.                                                                                             |
| **Load bank (1, test bench)**            | Becomes the only capacity test we have. A full 50 Ah test at 20 A takes about 2.5 hours.                | No change.                                                                                        |

#### 10. Disposal of removed and leftover parts

| **Item**                                    | **Alternative 1**                                                                                                                               | **Alternative 2**                                                                          |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **Removed 10-3305 batteries, first wave**   | 114\. Our techs bring back 50 for the Gulf States monthly core pickup, \$6.00 each, \$300. Customer crews have 64 to recycle locally or return. | 130\. Our techs bring back 60, \$360. Customer crews have 70 to recycle locally or return. |
| **Removed 10-4410 controllers, first wave** | 57\. Test and keep good ones for RG-50 service if Quality agrees. Electronics recycler for the rest.                                            | 65\. Same.                                                                                 |
| **Other removed or leftover parts**         | Trays to metal scrap: 57 removed, 11 left over. Rev C labels scrapped.                                                                          | Trays and straps stay in the station. Rev C labels scrapped.                               |
| **MRB cage**                                | 9 batteries to the core pickup, 5 controllers to the recycler.                                                                                  | Same.                                                                                      |
| **New batteries at end of life**            | Permitted lithium recycler needed. We have none, and Meridian does not take packs back. Damaged packs stay put until Meridian advises.          | Same Gulf States core pickup. No new account.                                              |

#### 11. Actions

| **No.** | **Action**                                                                                                                                                                  | **Applies to (Alt 1, Alt 2, both)** | **Owner**                     | **Due**                    |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|-------------------------------|----------------------------|
| 1       | Order new controllers 10-4460 (Alt 1, 85; Alt 2, 100) and new batteries (Alt 1, 84; Alt 2, 204 in about three releases). For Alt 1 also order 82 brackets and 82 harnesses. | Both                                | Wanda Reed                    | Jun 22, 2026               |
| 2       | Place the 10-4410 last order with Solvane: 40 for Alt 1, 25 for Alt 2. If the board puts off the decision, order 25 anyway.                                                 | Both                                | Wanda Reed                    | Jun 26 (closes Jun 30)     |
| 3       | Cancel tray PO 26-0431. Ask Plank Road to waive the fee against the bracket order.                                                                                          | Alt 1                               | Wanda Reed                    | Jun 26, 2026               |
| 4       | PO 26-0455: cut by 48 for Alt 1, cancel all 60 for Alt 2.                                                                                                                   | Both                                | Wanda Reed                    | Aug 7, 2026                |
| 5       | WO 3318: pull it for Alt 1. For Alt 2 keep it and add 66 of 30-2208 by August 14.                                                                                           | Both                                | Kyle Riley                    | Jun 30, 2026               |
| 6       | Confirm the tray and straps hold 63 lb.                                                                                                                                     | Alt 2                               | Kenneth Boudreaux             | Jun 18, 2026               |
| 7       | Decide what RG-50 does for a controller and open an ECP. The last order lasts RG-50 to about mid-2027.                                                                      | Both                                | Kenneth Boudreaux             | Jul 31, 2026               |
| 8       | Decide who converts customer-serviced stations, then call first-wave customers. The list is in the backup.                                                                  | Both                                | Cheyenne Phillips             | Jul 10, 2026               |
| 9       | Send the customer notice, after the board decides.                                                                                                                          | Both                                | Jeanette Cruz                 | Jul 10, 2026               |
| 10      | Release the document changes and the new conversion instruction.                                                                                                            | Both                                | Ashley Russell                | Aug 13, 2026               |
| 11      | Class 9 training for two shippers, parcel hazardous materials agreement, lithium recycler, written plan for down stations.                                                  | Alt 1                               | Logistics                     | Sep 14, 2026               |
| 12      | Storage under 95 F, lithium charger, portable load testers.                                                                                                                 | Alt 1                               | Logistics, Cheyenne Phillips  | Sep 14, 2026               |
| 13      | New receiving and final test limits in place before the first article.                                                                                                      | Both                                | Gloria Robertson              | Aug 14, 2026               |
| 14      | Train field techs, assembly and customer crews.                                                                                                                             | Both                                | Cheyenne Phillips, Kyle Riley | Alt 1 Oct 30, Alt 2 Sep 30 |
| 15      | Update the 11 customer spares kits.                                                                                                                                         | Both                                | Logistics                     | Alt 1 Nov 30, Alt 2 Oct 30 |

#### Filling in this form

1.  One form covers every alternative in the ECP.

2.  Available stock is on hand in MAIN and VAN, less allocated. MRB stock does not count.

3.  Needed to cut-in covers every product that uses the part: builds whose kit pull comes before the cut-in kit pull, plus service issues at the 12-month average, counted from the first of next month up to the cut-in month. Round up to whole parts. Do not break up finished kits to get parts.

4.  Dates: new parts are ordered the Monday after the board. Add the quoted lead time, 5 working days for receiving inspection, then the first article time in the ECP. Cut-in is the first build with a kit pull after that. Builds are not split between configurations.

5.  First buy covers builds on the published schedule from cut-in on, the first wave, and one station set for each spares kit customers hold. Round up to the vendor quantity. Purchasing sets safety stock later.

6.  Value at the unit cost on the stock report.

| **Code** | **Meaning**                          |
|----------|--------------------------------------|
| U        | Use up (builds, service or spares)   |
| R        | Rework to the new part               |
| V        | Cancel, cut back or return to vendor |
| S        | Scrap or recycle                     |
| H        | Hold for another product             |
| N        | No effect                            |
