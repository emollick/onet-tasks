# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Keg\_ID\_costing\_workbook.xlsx

[Open the file](output/Keg_ID_costing_workbook.xlsx) · Excel workbook, 1.2 MB

**Sheet: Summary**

| Keg identification: costs and requirement check at a glance |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Middle Creek Keg Exchange. Workbook behind the selection report of 25 September 2026. Everything on this sheet is a formula; change blue cells on Inputs, Tag prices and Options. |   |   |   |   |   |   |
|   | A  Today: barcode by hand | B  Allegheny dock doors, as quoted | C  TapTrace NFC tap | D  Lumen Bluetooth beacons | E  Dock doors put right: long-memory tag, legal power | F  Line and doors (RECOMMENDED) |
| Year-one outlay, with 5% (M7) | 945 | 119079 | 50636 | 252266 | 107866 | 120046 |
| Under (over) the \$125,000 limit | 124055 | 5921.47 | 74364 | -127266 | 17134.2 | 4954.2 |
| Seven-year cost | 48774.7 | 186224 | 112415 | 716761 | 167971 | 183843 |
| Seven-year cost above today | 0 | 137449 | 63639.9 | 667987 | 119196 | 135068 |
| Against REQ-26-03 rev C |   |   |   |   |   |   |
| M1  Complete pallets | Miss | Miss | Miss | Miss | Miss | Met |
| M2  No false movements | No figure | Miss | Met | Miss | Miss | Met |
| M3  Right arrival date | Miss | Miss | Miss | Miss | Miss | Met |
| M4  Same number | Met | Miss | Met | Miss | Met | Met |
| M5  Survives the wash | Met | Met | Met | Miss | Met | Met |
| M6  Half Penny Run | Miss | Miss | Miss | Miss | Met | Met |
| M7  Money | Met | Met | Met | Miss | Met | Met |
| W1  Same-day returns | Part | Part | Not met | Part | Part | Not met |
| W2  Departure at the door | Not met | Met | Not met | Not met | Met | Met |
| W3  Small breweries | Not met | Met | Met | Not met | Not met | Not met |
| W4  Before summer | n/a | Met | Not shown | Not shown | Met | Met |
| Musts met, of 7 | 3 | 2 | 4 | 0 | 4 | 7 |
| Eligible | No | No | No | No | No | Yes |
| Variations on F: what fits inside the money |   |   |   |   |   |   |
| Variation | Year-one outlay | Under (over) limit | Seven-year cost | Seven years against F | M7 | Verdict |
| F  Line and doors (RECOMMENDED) | 120046 | 4954.2 | 183843 | 0 | Met | Recommended |
| F1  F without the Door 2 kit | 114218 | 10781.7 | 176277 | -7566 | Met | Fits. Loses W2 |
| F2  F with four brewery handhelds in place of Door 2 | 124508 | 491.704 | 190477 | 6634 | Met | Fits, with little to spare. W3 in, W2 out |
| F3  F plus four brewery handhelds (all it can do) | 130336 | -5335.8 | 198043 | 14200 | Miss | Over the limit |
| F4  F with two tag models | 119099 | 5900.89 | 180443 | -3399.72 | Met | Saves little. Two tags to keep apart |
| F5  F3 with the in-stock LM-E tag | 120693 | 4306.88 | 186139 | 2295.5 | Met | Fits, but the tag is for the European band |
| F6  F3 without the in-feed tunnel | 119573 | 5426.7 | 183521 | -322 | Met | Fits, but arrival dates go wrong (M3) |
| F7  F buying 20,000 tags at the start | 122125 | 2874.52 | 180272 | -3571.35 | Met | Fits. Dearer now, cheaper later |
| Sheets |   |   |   |   |   |   |
| Inputs / Tag prices | prices, rates and volumes, with sources |   |   |   |   |   |
| Options | tag model and hardware count for each option |   |   |   |   |   |
| Year one / Seven years | the costing |   |   |   |   |   |
| Performance | M1 and M2 worked from the pilot log |   |   |   |   |   |
| Tag check / Kegs | which tags hold our numbers, which kegs need them |   |   |   |   |   |
| Requirement check | every option against every line, with the miss and the evidence |   |   |   |   |   |
| Schedule | orders, dates and cash |   |   |   |   |   |
| Assumptions / Trace / Checks | what was assumed; where each report number is; tie-outs to the papers |   |   |   |   |   |
| Register, Pilot passes, Pilot tunnel | the data underneath |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: every price, rate and volume used |   |   |   |
|---|---|---|---|
| Blue = typed in from a source paper; change it and every total moves. Black = formula. |   |   |   |
| Item | Value | Unit | Source |
| Pool and volumes |   |   |   |
| Active keg: last seen on or after | 2025-03-01 | date | 01 REQ-26-03 rev C, definitions |
| Half barrels returned, 12 months | 33070 | kegs | 11\_cost\_basis\_2026-09.xlsx, Volumes B4 |
| Sixtels returned, 12 months | 39142 | kegs | 11\_cost\_basis\_2026-09.xlsx, Volumes C4 |
| Half barrels on a full pallet | 8 | kegs | 11\_cost\_basis\_2026-09.xlsx, Volumes B5; 12 Petrov notes |
| Sixtels on a full pallet | 24 | kegs | 11\_cost\_basis\_2026-09.xlsx, Volumes C5; 12 Petrov notes |
| Half-barrel pallets in (same number out) | 4134 | pallets a year | 11\_cost\_basis\_2026-09.xlsx, Volumes B6 |
| Sixtel pallets in (same number out) | 1631 | pallets a year | 11\_cost\_basis\_2026-09.xlsx, Volumes C6 |
| Share of outbound pallets built by hand from the clean racks | 0.0833 | of outbound pallets | 12 Petrov notes: "about one outbound pallet in twelve" |
| Labour and running rates |   |   |   |
| Depot labour, loaded | 27.5 | \$ per hour | 11\_cost\_basis\_2026-09.xlsx, Rates B4 |
| Fixing one tag | 1.1 | minutes | 11\_cost\_basis\_2026-09.xlsx, Rates B5 (40 kegs timed 13 August) |
| Epoxy and wipe | 0.24 | \$ per tag | 11\_cost\_basis\_2026-09.xlsx, Rates B6 |
| Electrical and network drop | 1350 | \$ per fixed read point | 11\_cost\_basis\_2026-09.xlsx, Rates B7 |
| Spare tags bought with the first order | 0.03 | of active kegs | 11\_cost\_basis\_2026-09.xlsx, Rates B8 |
| Barcode app, current | 900 | \$ per year | 11\_cost\_basis\_2026-09.xlsx, Rates B9 |
| New kegs bought | 640 | kegs per year | 11\_cost\_basis\_2026-09.xlsx, Rates B10 |
| Tags knocked off | 0.015 | of active kegs per year | 11\_cost\_basis\_2026-09.xlsx, Rates B11. Heather calls this a guess |
| Contingency on year-one outlay | 0.05 | of outlay | 11\_cost\_basis\_2026-09.xlsx, Rates B12; M7 |
| Year-one limit, contingency included | 125000 | \$ | 01 REQ-26-03 rev C, M7 |
| Complete pallets required | 0.98 | of pallets | 01 REQ-26-03 rev C, M1 |
| False movements allowed | 1 | kegs per 100 pallets | 01 REQ-26-03 rev C, M2 |
| Share of active kegs tagged by 28 May 2027 | 0.6 | of active kegs | 01 REQ-26-03 rev C, W4 |
| Hand scanning at Middleburg |   |   |   |
| Barcode scan | 5.5 | seconds per keg | 11\_cost\_basis\_2026-09.xlsx, Scanning today B4 |
| NFC tap | 3.5 | seconds per keg | 11\_cost\_basis\_2026-09.xlsx, Scanning today B5; 07 TapTrace trial 20 August |
| Times each keg is scanned here | 2 | per turn | 11\_cost\_basis\_2026-09.xlsx, Scanning today B6 |
| Pallets checked after normal barcode scanning | 140 | pallets | 11\_cost\_basis\_2026-09.xlsx, Scanning today B9 |
| Of those, every keg recorded | 103 | pallets | 11\_cost\_basis\_2026-09.xlsx, Scanning today B10 |
| Allegheny hardware and software |   |   |   |
| P-800 portal | 8650 | \$ each | 03 Allegheny quote Q-8841 rev 1, section 2 |
| P-200 Lite door kit | 4200 | \$ each | 03 Allegheny quote Q-8841 rev 1, section 2 |
| T-600 conveyor tunnel | 8900 | \$ each | 03 Allegheny quote Q-8841 rev 1, section 2 |
| HR-2 handheld UHF reader with cradle | 2450 | \$ each | 03 Allegheny quote Q-8841 rev 1, section 2 |
| TagView setup | 3500 | \$ once | 03 Allegheny quote Q-8841 rev 1, line 4 |
| TagView subscription | 4740 | \$ per year | 03 Allegheny quote Q-8841 rev 1, line 5 |
| Freight, commissioning and one day of training | 1850 | \$ once | 03 Allegheny quote Q-8841 rev 1, line 6; same price up to eight read points |
| Support on fixed readers, from year two | 0.08 | of purchase price a year | 03 Allegheny quote Q-8841 rev 1, notes under section 1 |
| TapTrace |   |   |   |
| Rugged phone TP-5 | 585 | \$ each | 07 TapTrace TT-2608-31, price table |
| Setup and training | 1200 | \$ once | 07 TapTrace TT-2608-31, price table |
| TapTrace subscription | 290 | \$ per month | 07 TapTrace TT-2608-31, price table |
| Freight on the first order | 600 | \$ once | 07 TapTrace TT-2608-31, price table |
| Lumen |   |   |   |
| Gateway LG-1 | 420 | \$ each | 08 Lumen LN-1177, price table |
| Gateway install | 200 | \$ each | 08 Lumen LN-1177, price table |
| Onboarding | 2500 | \$ once | 08 Lumen LN-1177, price table |
| Portal and cellular service | 0.18 | \$ per beacon per month | 08 Lumen LN-1177, price table |
| Year in which the first beacons are replaced | 6 | year | 08 Lumen LN-1177: sealed cell, 5 years; bought in year one, so gone by the start of year six |
| Rules |   |   |   |
| Year in which handhelds and phones are bought again | 5 | year | 11\_cost\_basis\_2026-09.xlsx, Rates, rule 4 |
| Kegs that must be seen at a door before that pallet is logged | 3 | kegs of one pallet | Set here. See Performance, section 5 |

**Sheet: Tag prices**

| Tag prices by size of first order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| \$ per tag. Later orders of the same model are charged at the first-order price (Q-8841 section 2; TT-2608-31). Change a blue price and every total moves. |   |   |   |   |   |   |   |
| Tag model | 1,000+ | 5,000+ | 10,000+ | 20,000+ | EPC bits | Band, MHz | Source |
| Order size at which the price starts | 1000 | 5000 | 10000 | 20000 |   |   |   |
| Ironbark 40 | 3.1 | 2.75 | 2.42 | 2.24 | 128 | 902-928 | Q-8841 section 2; data sheets (06) |
| Ironbark 40-LM | 4.6 | 4.15 | 3.05 | 2.9 | 448 | 902-928 | Q-8841 section 2; data sheets (06) |
| Ironbark 40-LM-E | 3.2 | 2.85 | 2.55 | 2.38 | 448 | 865-868 | Q-8841 section 2; data sheets (06) |
| PolyTag 70 | 2.5 | 2.2 | 1.95 | 1.8 | 496 | 902-928 | Q-8841 section 2; data sheets (06) |
| Kilnmark S | 5.9 | 5.3 | 4.65 | 4.4 | 480 | 902-928 | Q-8841 section 2; data sheets (06) |
| TapDisc M | 1.28 | 1.28 | 1.28 | 1.28 | 2048 | 13.56 | TT-2608-31; one price quoted, 10,000 or more |
| LumenDot K2 | 9.8 | 9.8 | 9.8 | 9.8 |   | 2,400 (active) | LN-1177; one price quoted, 10,000 or more |

**Sheet: Options**

| What each option is made of: quantities |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a blue count and the cost sheets follow. Columns F1 to F7 are variations on F, used to test what fits inside the money. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit / basis | A  Today: barcode by hand | B  Allegheny dock doors, as quoted | C  TapTrace NFC tap | D  Lumen Bluetooth beacons | E  Dock doors put right: long-memory tag, legal power | F  Line and doors (RECOMMENDED) | F1  F without the Door 2 kit | F2  F with four brewery handhelds in place of Door 2 | F3  F plus four brewery handhelds (all it can do) | F4  F with two tag models | F5  F3 with the in-stock LM-E tag | F6  F3 without the in-feed tunnel | F7  F buying 20,000 tags at the start |
| Tags |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag model |   | none | Ironbark 40 | TapDisc M | LumenDot K2 | Ironbark 40-LM | Ironbark 40-LM | Ironbark 40-LM | Ironbark 40-LM | Ironbark 40-LM | Ironbark 40 | Ironbark 40-LM-E | Ironbark 40-LM | Ironbark 40-LM |
| Second tag model |   | none | none | none | none | none | none | none | none | none | Ironbark 40-LM | none | none | none |
| Kegs on the second model | kegs | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5986 | 0 | 0 | 0 |
| Kegs on the main model | active kegs less line above | 0 | 17832 | 17832 | 17832 | 17832 | 17832 | 17832 | 17832 | 17832 | 11846 | 17832 | 17832 | 17832 |
| First order, main model | with spares, rounded up | 0 | 18367 | 18367 | 18367 | 18367 | 18367 | 18367 | 18367 | 18367 | 12202 | 18367 | 18367 | 18367 |
| First order, second model | with spares, rounded up | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6166 | 0 | 0 | 0 |
| Extra tags bought with the first order | tags, used up in later years | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1633 |
| Read points and devices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P-800 portals | each | 0 | 3 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P-200 Lite door kits | each | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |
| T-600 tunnels | each | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| HR-2 handhelds at Middleburg | each | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| HR-2 handhelds at breweries | each | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 0 | 4 | 4 | 0 |
| TP-5 phones | each | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Lumen gateways (one of the six at Middleburg) | each | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electrical and network drops at Middleburg | one per fixed device | 0 | 3 | 0 | 1 | 2 | 4 | 3 | 3 | 4 | 4 | 4 | 3 | 4 |
| Software and methods |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TagView (1 = yes) |   | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Barcode app in year one (1 = yes) | untagged kegs still need it | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Barcode app from year two (1 = yes) | where breweries still use it | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |
| Seconds per keg of hand work at Middleburg | per scan or tap | 5.5 | 0 | 3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Why these counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B: as quoted, three P-800 and six HR-2. The 21,640-keg tag count in the quote is replaced by active kegs plus 3% so that all options carry the same quantities. The quote as printed is rebuilt on Checks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C: nine phones as TapTrace suggests, four at Middleburg and one at each brewery. No fixed devices, so no drops. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D: six gateways as Lumen suggests. The Middleburg gateway needs mains power and its own drop (layout note 4). Power at breweries is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E: portals at Doors 1 and 2 only. No keg goes through Door 3 (Petrov notes). Same legal power limit and long-memory tag as F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F: P-200 Lite at Door 1 and Door 2, T-600 on the in-feed and on the last 12 ft of the out-feed. Half Penny Run has its own reader and needs nothing from us. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F4: Ironbark 40 on kegs whose number fits GRAI-96, Ironbark 40-LM on the rest.   F6: one tunnel, on the out-feed only.   F7: rounds the first order up to the 20,000 price break. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barcode app: charged in year one to every option, because untagged kegs are still coming home. Charged after that only where breweries go on using it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Year one**

| Year-one outlay, line by line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantity (Options) x price (Inputs). This is the figure M7 limits. Hand scanning at Middleburg is running cost, not outlay; it is shown below the line and counted in the seven-year cost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit / basis | A  Today: barcode by hand | B  Allegheny dock doors, as quoted | C  TapTrace NFC tap | D  Lumen Bluetooth beacons | E  Dock doors put right: long-memory tag, legal power | F  Line and doors (RECOMMENDED) | F1  F without the Door 2 kit | F2  F with four brewery handhelds in place of Door 2 | F3  F plus four brewery handhelds (all it can do) | F4  F with two tag models | F5  F3 with the in-stock LM-E tag | F6  F3 without the in-feed tunnel | F7  F buying 20,000 tags at the start |
| Unit prices used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price per tag, main model | from the price break | 0 | 2.42 | 1.28 | 9.8 | 3.05 | 3.05 | 3.05 | 3.05 | 3.05 | 2.42 | 2.55 | 3.05 | 2.9 |
| Price per tag, second model | from the price break | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.15 | 0 | 0 | 0 |
| Outlay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tags, main model | first order x price | 0 | 44448.1 | 23509.8 | 179997 | 56019.3 | 56019.3 | 56019.3 | 56019.3 | 56019.3 | 29528.8 | 46835.8 | 56019.3 | 58000 |
| Tags, second model | first order x price | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25588.9 | 0 | 0 | 0 |
| Our time fixing tags | active kegs x minutes x rate | 0 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 | 8990.3 |
| Epoxy and wipes | active kegs x \$ | 0 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 | 4279.68 |
| P-800 portals |   | 0 | 25950 | 0 | 0 | 17300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P-200 Lite door kits |   | 0 | 0 | 0 | 0 | 0 | 8400 | 4200 | 4200 | 8400 | 8400 | 8400 | 8400 | 8400 |
| T-600 tunnels |   | 0 | 0 | 0 | 0 | 0 | 17800 | 17800 | 17800 | 17800 | 17800 | 17800 | 8900 | 17800 |
| Handhelds and phones |   | 0 | 14700 | 5265 | 0 | 2450 | 2450 | 2450 | 12250 | 12250 | 2450 | 12250 | 12250 | 2450 |
| Gateways, installed |   | 0 | 0 | 0 | 3720 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electrical and network drops |   | 0 | 4050 | 0 | 1350 | 2700 | 5400 | 4050 | 4050 | 5400 | 5400 | 5400 | 4050 | 5400 |
| Setup and onboarding |   | 0 | 3500 | 1200 | 2500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 | 3500 |
| Freight, commissioning, training |   | 0 | 1850 | 600 | 0 | 1850 | 1850 | 1850 | 1850 | 1850 | 1850 | 1850 | 1850 | 1850 |
| First-year subscription |   | 0 | 4740 | 3480 | 38517.1 | 4740 | 4740 | 4740 | 4740 | 4740 | 4740 | 4740 | 4740 | 4740 |
| Barcode app |   | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 | 900 |
| Outlay before contingency |   | 900 | 113408 | 48224.7 | 240254 | 102729 | 114329 | 108779 | 118579 | 124129 | 113428 | 114946 | 113879 | 116310 |
| Contingency | 5%, M7 | 45 | 5670.41 | 2411.24 | 12012.7 | 5136.47 | 5716.47 | 5438.97 | 5928.97 | 6206.47 | 5671.39 | 5747.29 | 5693.97 | 5815.5 |
| YEAR-ONE OUTLAY (M7) |   | 945 | 119079 | 50636 | 252266 | 107866 | 120046 | 114218 | 124508 | 130336 | 119099 | 120693 | 119573 | 122125 |
| Limit less outlay | negative = over the limit | 124055 | 5921.47 | 74364 | -127266 | 17134.2 | 4954.2 | 10781.7 | 491.704 | -5335.8 | 5900.89 | 4306.88 | 5426.7 | 2874.52 |
| M7 |   | Met | Met | Met | Miss | Met | Met | Met | Met | Miss | Met | Met | Met | Met |
| Below the line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hand scanning or tapping at Middleburg, one year | returns x 2 x seconds x rate | 6067.81 | 0 | 3861.34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Year one for the seven-year cost | outlay before contingency + hand work | 6967.81 | 113408 | 52086.1 | 240254 | 102729 | 114329 | 108779 | 118579 | 124129 | 113428 | 114946 | 113879 | 116310 |
| Room left in the limit for F, before contingency |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spend that still fits |   | 4718.29 |   |   |   |   |   |   |   |   |   |   |   |   |
| = extra minutes per tag that still fit |   | 0.5773 |   |   |   |   |   |   |   |   |   |   |   |   |
| = extra active kegs that still fit |   | 1214.28 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Seven years**

| Seven-year cost, year by year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Year one before contingency, then six years on the rules in the cost basis workbook. Nothing inflated, nothing discounted. |   |   |   |   |   |   |   |   |
| A  Today: barcode by hand | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Year 7 | Seven years |
| Year one (Year one sheet) | 6967.81 | 0 | 0 | 0 | 0 | 0 | 0 | 6967.81 |
| Tags needed: new kegs and tags knocked off (count) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Tags bought after using up extra stock (count) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Tags | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Our time and epoxy to fix them | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Subscription or service | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Support on fixed readers | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Handhelds or phones bought again | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Beacons replaced at end of battery life, fitted | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Barcode app | 0 | 900 | 900 | 900 | 900 | 900 | 900 | 5400 |
| Hand scanning or tapping at Middleburg | 0 | 6067.81 | 6067.81 | 6067.81 | 6067.81 | 6067.81 | 6067.81 | 36406.9 |
| Total | 6967.81 | 6967.81 | 6967.81 | 6967.81 | 6967.81 | 6967.81 | 6967.81 | 48774.7 |
| B  Allegheny dock doors, as quoted | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Year 7 | Seven years |
| Year one (Year one sheet) | 113408 | 0 | 0 | 0 | 0 | 0 | 0 | 113408 |
| Tags needed: new kegs and tags knocked off (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags bought after using up extra stock (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags | 0 | 2194.94 | 2194.94 | 2194.94 | 2194.94 | 2194.94 | 2194.94 | 13169.6 |
| Our time and epoxy to fix them | 0 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 4049.76 |
| Subscription or service | 0 | 4740 | 4740 | 4740 | 4740 | 4740 | 4740 | 28440 |
| Support on fixed readers | 0 | 2076 | 2076 | 2076 | 2076 | 2076 | 2076 | 12456 |
| Handhelds or phones bought again | 0 | 0 | 0 | 0 | 14700 | 0 | 0 | 14700 |
| Beacons replaced at end of battery life, fitted | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Barcode app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hand scanning or tapping at Middleburg | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 113408 | 9685.9 | 9685.9 | 9685.9 | 24385.9 | 9685.9 | 9685.9 | 186224 |
| C  TapTrace NFC tap | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Year 7 | Seven years |
| Year one (Year one sheet) | 52086.1 | 0 | 0 | 0 | 0 | 0 | 0 | 52086.1 |
| Tags needed: new kegs and tags knocked off (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags bought after using up extra stock (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags | 0 | 1160.96 | 1160.96 | 1160.96 | 1160.96 | 1160.96 | 1160.96 | 6965.76 |
| Our time and epoxy to fix them | 0 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 4049.76 |
| Subscription or service | 0 | 3480 | 3480 | 3480 | 3480 | 3480 | 3480 | 20880 |
| Support on fixed readers | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Handhelds or phones bought again | 0 | 0 | 0 | 0 | 5265 | 0 | 0 | 5265 |
| Beacons replaced at end of battery life, fitted | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Barcode app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hand scanning or tapping at Middleburg | 0 | 3861.34 | 3861.34 | 3861.34 | 3861.34 | 3861.34 | 3861.34 | 23168 |
| Total | 52086.1 | 9177.26 | 9177.26 | 9177.26 | 14442.3 | 9177.26 | 9177.26 | 112415 |
| D  Lumen Bluetooth beacons | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Year 7 | Seven years |
| Year one (Year one sheet) | 240254 | 0 | 0 | 0 | 0 | 0 | 0 | 240254 |
| Tags needed: new kegs and tags knocked off (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags bought after using up extra stock (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags | 0 | 8888.6 | 8888.6 | 8888.6 | 8888.6 | 8888.6 | 8888.6 | 53331.6 |
| Our time and epoxy to fix them | 0 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 4049.76 |
| Subscription or service | 0 | 38517.1 | 38517.1 | 38517.1 | 38517.1 | 38517.1 | 38517.1 | 231103 |
| Support on fixed readers | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Handhelds or phones bought again | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Beacons replaced at end of battery life, fitted | 0 | 0 | 0 | 0 | 0 | 188024 | 0 | 188024 |
| Barcode app | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Hand scanning or tapping at Middleburg | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 240254 | 48080.7 | 48080.7 | 48080.7 | 48080.7 | 236104 | 48080.7 | 716761 |
| E  Dock doors put right: long-memory tag, legal power | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Year 7 | Seven years |
| Year one (Year one sheet) | 102729 | 0 | 0 | 0 | 0 | 0 | 0 | 102729 |
| Tags needed: new kegs and tags knocked off (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags bought after using up extra stock (count) | 0 | 907 | 907 | 907 | 907 | 907 | 907 | 5442 |
| Tags | 0 | 2766.35 | 2766.35 | 2766.35 | 2766.35 | 2766.35 | 2766.35 | 16598.1 |
| Our time and epoxy to fix them | 0 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 674.959 | 4049.76 |

… (117 more rows in the original file)

**Sheet: Requirement check**

| Options A to F against REQ-26-03 rev C, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Status of M1, M2 and M7 is worked from the numbers. The rest is judged from the paper named. |   |   |   |   |   |   |
| Option | No. | Requirement | Status | What the option does | Misses by | Evidence and where it is |
| A | M1 | Complete pallets | Miss | 73.6 pallets in 100, and only by hand | 24.4 pallets in 100 | Cost basis, Scanning today B9:B10 |
| A | M2 | No false movements | No figure | Nobody has measured it | Not known | No count in the folder |
| A | M3 | Right arrival date | Miss | A keg the scan misses gets no arrival date | On 26% of pallets at least one keg was missed | Cost basis, Scanning today |
| A | M4 | Same number | Met | Barcode carries the plate number |   | REQ-26-03 W3: barcode stays on the plate |
| A | M5 | Survives the wash | Met | Plates as now; nothing added |   | REQ-26-03 M4 |
| A | M6 | Half Penny Run | Miss | Their line reads UHF tags only | No tag at all | 09 Haddad letter |
| A | M7 | Money | Met | Year-one outlay \$945 |   | Year one sheet |
| A | W1 | Same-day returns | Part | Kegs that are scanned show; missed ones do not | Not measured by day | 12 Petrov notes |
| A | W2 | Departure at the door | Not met | Someone has to scan |   | 11 Scanning today |
| A | W3 | Small breweries | Not met | Barcode app on their own phones |   | REQ-26-03 W3 |
| A | W4 | Before summer | n/a | Already running |   |   |
| B | M1 | Complete pallets | Miss | 95.3 pallets in 100 at the setting quoted; 83.0 at the legal limit | 2.7 as quoted; 15.0 at the legal limit | Pilot settings D1 and D2. The 99.5% in PR-8841 counts tags, not pallets |
| B | M2 | No false movements | Miss | 137 false per 100 pallets at the setting quoted; 93 at the legal limit | 136 as quoted; 92 at the legal limit | Pilot D1 and D2. A filter that removes every stray leaves about 70 pallets in 100 complete (Performance section 3) |
| B | M3 | Right arrival date | Miss | A keg not read at Door 1 gets no date; a clean keg read by mistake gets a false one | As M1 and M2 | Follows from the two lines above |
| B | M4 | Same number | Miss | GRAI-96 on a 128-bit tag. Cannot hold leading zeros or letters | 5,986 of 17,832 kegs (33.6%) | Kegs sheet; data sheet IB-40; Q-8841 encoding note |
| B | M5 | Survives the wash | Met | 230 F wet, 5% caustic, 10 years or 200 washes, epoxy |   | Data sheet IB-40 |
| B | M6 | Half Penny Run | Miss | Their reader reads it, but the number does not match those plates | 5,986 of 17,832 kegs (33.6%) | 09 Haddad letter: the number must be the plate number |
| B | M7 | Money | Met | Year-one outlay \$119,079 |   | Year one sheet. The quote, \$100,669.60, leaves out tagging, drops and contingency |
| B | W1 | Same-day returns | Part | Kegs read at Door 1 show the same day; the rest do not | As M1 | Pilot D1 |
| B | W2 | Departure at the door | Met | Portal on Door 2 |   | Q-8841 line 2 |
| B | W3 | Small breweries | Met | One handheld for each brewery |   | Q-8841 line 3 |
| B | W4 | Before summer | Met | Tags in two weeks |   | Q-8841 section 2 |
| C | M1 | Complete pallets | Miss | 0.0 pallets in 100 without hand work | 98.0 pallets in 100 | 07 TapTrace: contact to 1 in., one tag at a time |
| C | M2 | No false movements | Met | One keg at a time, touched by hand. Judged, not measured |   | 07 TapTrace, read distance |
| C | M3 | Right arrival date | Miss | Wrapped and inner kegs cannot be tapped at the door, only when the pallet is broken down | 1.6 working days on average May to September; up to 4 | 07 TapTrace trial note; 12 Petrov notes |
| C | M4 | Same number | Met | Full plate number as text |   | 07 TapTrace, memory |
| C | M5 | Survives the wash | Met | 230 F wet, 5% caustic, 200 cycles, epoxy |   | 07 TapTrace, wash |
| C | M6 | Half Penny Run | Miss | No NFC reader on their line and no plan to add one | Cannot be read at all | 09 Haddad letter |
| C | M7 | Money | Met | Year-one outlay \$50,636 |   | Year one sheet |
| C | W1 | Same-day returns | Not met | Waits for break-down when the cage is full | 1.6 working days on average May to September | 12 Petrov notes |
| C | W2 | Departure at the door | Not met | The tap is keyed by hand, at build or at the door |   | 07 TapTrace |
| C | W3 | Small breweries | Met | One phone for each brewery |   | 07 TapTrace |
| C | W4 | Before summer | Not shown | No lead time given |   | 07 TapTrace |
| D | M1 | Complete pallets | Miss | No figure by pallet. Lumen quotes 96% of beacons present each day | No pallet figure. 96% a keg would give about 62 in 100 | 08 Lumen; Performance section 6 |
| D | M2 | No false movements | Miss | Doors are not distinguished, so it cannot say what went through one | No door record | 08 Lumen, location |
| D | M3 | Right arrival date | Miss | First day heard on site, not the door. Up to 4 kegs in 100 are not heard on a given day | 4 kegs in 100 | 08 Lumen |
| D | M4 | Same number | Miss | Carries a 12-digit Lumen ID; plate number is looked up in their portal | Every keg | 08 Lumen, identity |
| D | M5 | Survives the wash | Miss | 160 F for a short splash; 5-year sealed battery | 10 F on the caustic wash, 25 F on the rinse, 5 years on life | 08 Lumen, temperature and battery |
| D | M6 | Half Penny Run | Miss | No Bluetooth on their line | Cannot be read at all | 09 Haddad letter |
| D | M7 | Money | Miss | Year-one outlay \$252,266 | \$127,266 | Year one sheet |
| D | W1 | Same-day returns | Part | Most beacons are heard within hours | 4 kegs in 100 on a given day | 08 Lumen |
| D | W2 | Departure at the door | Not met | Doors are not distinguished |   | 08 Lumen |
| D | W3 | Small breweries | Not met | Shows where a keg is, not what was shipped |   | 08 Lumen |
| D | W4 | Before summer | Not shown | No lead time given |   | 08 Lumen |
| E | M1 | Complete pallets | Miss | 46.8 pallets in 100 | 51.2 pallets in 100 | Pilot setting D4, which puts the same power on an Ironbark 40 as the legal limit puts on an LM tag |
| E | M2 | No false movements | Miss | 23 false per 100 pallets | 22 per 100 pallets | Pilot D4 |
| E | M3 | Right arrival date | Miss | A keg not read at Door 1 gets no date | As M1 | Follows from M1 |
| E | M4 | Same number | Met | GRAI-170 on a 448-bit tag |   | Kegs sheet; data sheet IB-40LM |
| E | M5 | Survives the wash | Met | 230 F wet, 5% caustic, 10 years or 200 washes, epoxy |   | Data sheet IB-40LM |
| E | M6 | Half Penny Run | Met | 902-928 MHz, binary GRAI-170, 17 ft range against 5 ft |   | Data sheet IB-40LM; 09 Haddad letter |
| E | M7 | Money | Met | Year-one outlay \$107,866 |   | Year one sheet |
| E | W1 | Same-day returns | Part | Kegs read at Door 1 show the same day; the rest do not | As M1 | Pilot D4 |
| E | W2 | Departure at the door | Met | Portal on Door 2 |   |   |
| E | W3 | Small breweries | Not met | Stay on the barcode app | Four breweries | REQ-26-03 W3 allows it |
| E | W4 | Before summer | Met | Tags in nine weeks; same plan as F |   | Schedule sheet |
| F | M1 | Complete pallets | Met | 99.4 pallets in 100 once every keg on the pallet is tagged |   | Pilot setting T2: 2,039 of 2,040 kegs. Inferred for the LM tag, not yet tried. See Performance section 5 for what tag loss does to it |
| F | M2 | No false movements | Met | 0 false per 100 pallets |   | Pilot D4 and T2, with the rule that a door read alone moves nothing |

… (9 more rows in the original file)

**Sheet: Performance**

| How each option performs on M1 and M2, worked from the pilot log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Pallet counts are live from Pilot passes and Pilot tunnel. The pilot ran 30 passes of each size; our mix is different, so results are weighted by real pallets in and out. |   |   |   |   |   |   |   |   |
| 1. Radio power: which pilot setting stands for which option |   |   |   |   |   |   |   |   |
| Setting | Port, dBm | Cable loss, dB | Antenna gain, dBi | Radiated power, dBm EIRP | Over the 36 dBm limit by, dB | Same tag power as the LM tag at port, dBm | Legal for LM? | Note |
| D1 | 30 | 0.8 | 9 | 38.2 | 2.2 | 34.5 | No | Allegheny's proposed setting. 38.2 dBm is 6.6 W; the limit is 4 W |
| D2 | 27.8 | 0.8 | 9 | 36 | 0 | 32.3 | No | Highest legal setting at a door with 9 dBi antennas |
| D3 | 25.5 | 0.8 | 9 | 33.7 | 0 | 30 | No | What an LM tag would see at 30.0 dBm. Not legal |
| D4 | 23.3 | 0.8 | 9 | 31.5 | 0 | 27.8 | Yes | What an LM tag sees at 27.8 dBm, the legal limit |
| T1 | 15.5 | 0.4 | 6 | 21.1 | 0 | 20 | Yes | What an LM tag would see at 20.0 dBm |
| T2 | 20 | 0.4 | 6 | 25.6 | 0 | 24.5 | Yes | What an LM tag sees at 24.5 dBm. Our tunnel setting |
| T3 | 24.5 | 0.4 | 6 | 30.1 | 0 | 29 | Yes | What an LM tag would see at 29.0 dBm. Neighbours start to appear |
| Limit on radiated power, 902-928 MHz | 36 | dBm EIRP (4 W). US rule 47 CFR 15.247(b): 1 W into a 6 dBi antenna; above 6 dBi, power comes down dB for dB. Not in the folder; from the regulation. The tag data sheets use the same 4 W. |   |   |   |   |   |   |
| Chip sensitivity, Ironbark 40 | -24 | dBm. 06 data sheet IB-40 rev 6 |   |   |   |   |   |   |
| Chip sensitivity, Ironbark 40-LM | -19.5 | dBm. 06 data sheet IB-40LM rev 3 |   |   |   |   |   |   |
| Extra power the LM tag needs | 4.5 | dB. So the LM tag at a port setting behaves like the Ironbark 40 did 4.5 dB lower |   |   |   |   |   |   |
| 2. Dock door: complete pallets and stray reads, four-antenna portal |   |   |   |   |   |   |   |   |
| Setting | Tags read | Tags presented | Tag read rate | Half pallets complete | Sixtel pallets complete | Complete pallets on our mix | Strays per 100 pallets | Stands for |
| D1 | 955 | 960 | 0.9948 | 1 | 0.8333 | 0.9528 | 136.667 | B as quoted (over the legal limit) |
| D2 | 938 | 960 | 0.9771 | 1 | 0.4 | 0.8303 | 93.3333 | B at the legal limit |
| D3 | 909 | 960 | 0.9469 | 0.9 | 0.1667 | 0.6925 | 35 | not used |
| D4 | 880 | 960 | 0.9167 | 0.6 | 0.1333 | 0.468 | 23.3333 | E, and the tag strength at Doors 1 and 2 in F |
| 3. Can filtering on signal strength and read count save the dock door? Best case with no strays left |   |   |   |   |   |   |   |   |
| Setting | Least count | Least RSSI, dBm | Half pallets complete, of 30 | Sixtel pallets complete, of 30 | Strays left | Complete pallets on our mix |   |   |
| D1 | 4 | -56.5 | 29 | 1 | 0 | 0.7026 |   |   |
| D2 | 3 | -58 | 29 | 0 | 0 | 0.6932 |   |   |
| Searched outside the workbook: every count from 1 to 15 with every RSSI cut from -78 to -45 dBm in half-dB steps, on the raw log. No filter meets M1 and M2 together. |   |   |   |   |   |   |   |   |
| 4. Conveyor tunnel: from one keg to a whole pallet |   |   |   |   |   |   |   |   |
| Setting | Cycles | Keg at the eye read | Read rate per keg | Neighbours also read | 8 of 8 halves | 24 of 24 sixtels | Our mix | Stands for |
| T1 | 544 | 532 | 0.9779 | 0 | 0.8366 | 0.5855 | 0.7655 | not used |
| T2 | 2040 | 2039 | 0.9995 | 0 | 0.9961 | 0.9883 | 0.9939 | F: LM tag at 24.5 dBm |
| T3 | 544 | 544 | 1 | 24 | 1 | 1 | 1 | LM tag at 29.0 dBm, or Ironbark 40 at 24.5 (F4) |
| T2, cautious: 95% sure the rate per keg is at least |   |   | 0.9977 |   | 0.9816 | 0.9457 | 0.9714 | Why the order must carry a written acceptance test |
| 5. Complete pallets for option F, in and out together |   |   |   |   |   |   |   |   |
| Hand-built pallets sent down the re-run spur? (1 = yes) | 1 | 0 shows what happens if they are still built straight from the racks |   |   |   |   |   |   |
| Pallets in, every keg read at the in-feed tunnel | 0.9939 |   |   |   |   |   |   |   |
| Pallets out, every keg read at the out-feed tunnel | 0.9939 |   |   |   |   |   |   |   |
| M1 for option F | 0.9939 | Reads only. Pallets made up wholly of tagged kegs |   |   |   |   |   |   |
| if hand-built pallets skip the tunnel | 0.9525 | Why the tunnel stands after the re-run spur and not where the August trial stood |   |   |   |   |   |   |
| if each knocked-off tag also spoils one pallet | 0.9707 | A keg that comes home with no tag has to be scanned by hand. Same loss for every option with a tag |   |   |   |   |   |   |
| tag loss at which M1 would just hold | 0.009 | of active kegs a year. Heather's guess is 1.5% |   |   |   |   |   |   |
| D4 passes where the moving pallet showed enough kegs | 60 | of 60 passes. Two low antennas only, as the P-200 Lite has. Fewest seen: 4 |   |   |   |   |   |   |
| D4 passes where a standing pallet showed enough kegs | 0 | Most seen from any one standing pallet: 1. So the rule tells them apart |   |   |   |   |   |   |
| M2 for option F, false movements per 100 pallets | 0 | A door read alone moves nothing. The tunnel list says which kegs; the door says when |   |   |   |   |   |   |
| Share of kegs seen at the door on arrival | 0.774 | D4, two low antennas. Held as provisional until the in-feed confirms. Not enough for W1 |   |   |   |   |   |   |
| 6. The others |   |   |   |   |   |   |   |   |
| A: pallets complete after normal barcode scanning | 0.7357 | Second-count check, 3 to 14 August |   |   |   |   |   |   |
| C: pallets complete with nobody scanning by hand | 0 | Every read is a tap by hand, contact to 1 in. (TT-2608-31) |   |   |   |   |   |   |
| D: Lumen's figure, share of beacons present each day | 0.96 | LN-1177. A claim about other customers' pools, by keg and by site, not by pallet or door |   |   |   |   |   |   |
| the same figure carried to whole pallets | 0.6235 | Illustration only, if each keg is heard or missed independently |   |   |   |   |   |   |

**Sheet: Tag check**

| Which tag can do the job |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Data sheets (06), TapTrace (07), Lumen (08) against M4, M5 and M6. |   |   |   |   |   |   |   |   |   |
| Tag | EPC bits | Holds GRAI-170? (170 bits) | Band, MHz | Wet rating, F | Over/under the 185 F rinse, F | Life, years | Read range, ft at 4 W | Passes M4, M5 and M6? | Why |
| Ironbark 40 | 128 | No | 902-928 | 230 | 45 | 10 | 29 | No | Cannot hold the number on a third of the pool |
| Ironbark 40-LM | 448 | Yes | 902-928 | 230 | 45 | 10 | 17 | Yes | Chosen. Range is 17 ft against the 5 ft Half Penny Run needs |
| Ironbark 40-LM-E | 448 | Yes | 865-868 | 230 | 45 | 10 | none given | No | European band. 18 ft at 866 MHz; no figure for the band our readers, and Half Penny Run's, work in |
| PolyTag 70 | 496 | Yes | 902-928 | 158 | -27 | 5 | 15 | No | 158 F, not for immersion above 120 F, foam tape, five years indoors |
| Kilnmark S | 480 | Yes | 902-928 | 480 | 295 | 10 | 6 | Yes | Passes, but reads 6 ft in the best case against the 5 ft needed, and costs too much (below) |
| TapDisc M | 2048 | Yes | 13.56 (NFC) | 230 | 45 | 10 | none given | No | Half Penny Run has no NFC reader and will not add one |
| LumenDot K2 |   | No | 2,400 (Bluetooth) | 160 | -25 | 5 | none given | No | 160 F is for a short splash. Holds a Lumen ID, not our number. Five-year battery |
| TapDisc life: 200 wash cycles is 50 years at four washes a year; ten years is entered because the sheet gives cycles, not years. |   |   |   |   |   |   |   |   |   |
| GRAI-96 holds a serial that is digits only with no leading zero. GRAI-170 holds up to 16 letters and digits as written. Both are in EPC Tag Data Standard 1.13, the version Half Penny Run decodes. From the standard; not in the folder. |   |   |   |   |   |   |   |   |   |
| A newer variable-length GRAI code (Tag Data Standard 2.0) might squeeze onto a 128-bit tag. Half Penny Run cannot decode it and gets no software release before 2028, so it fails M6. |   |   |   |   |   |   |   |   |   |
| Range to spare at Half Penny Run |   | 10.6296 | dB: LM range 17 ft at 4 W, against 5 ft. Their reader: 30 dBm into 6 dBi, the same 4 W |   |   |   |   |   |   |
| F with Kilnmark S |   | 150902 | Year-one outlay with 5%. Over the \$125,000 limit |   |   |   |   |   |   |

**Sheet: Kegs**

| Kegs to tag, and which ones a short tag cannot carry |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted live from the Register sheet. |   |   |   |   |   |
| Count | MCK | SMK | LDL | All | Meaning |
| Kegs on the register | 12380 | 5610 | 3650 | 21640 | Allegheny quoted on this number plus 3% |
| Active kegs | 10510 | 4405 | 2917 | 17832 | The kegs that get a tag. Every option is costed on this number |
| of which half barrels | 5222 | 1835 | 1113 | 8170 |   |
| of which sixtels | 5288 | 2570 | 1804 | 9662 |   |
| Active, plate number fits a GRAI-96 tag | 10510 | 1336 | 0 | 11846 | Serial is digits only and does not start with 0 |
| Active, plate number does NOT fit GRAI-96 | 0 | 3069 | 2917 | 5986 | SMK serials with leading zeros (e.g. 01757) and every LDL serial (e.g. LX23236B). Needs GRAI-170 |
| as a share of active kegs | 0 | 0.6967 | 1 | 0.3357 |   |
| Turns in 12 months, active kegs | 42254 | 17896 | 12062 | 72212 | Ties to the 72,212 returns in the cost basis (see Checks) |
| If leading zeros are simply dropped to force a GRAI-96 fit |   |   |   |   |   |
| Pairs of active SMK kegs that become the same number | 131 |   |   |   | Counted outside the workbook: same asset type and same serial once zeros are stripped. Example: plates 0086000418016602010 (serial 02010) and 008600041801662010 (serial 2010) are two different kegs. |
| GRAI-170 encoding, worked on three real plates |   |   |   |   |   |
| Plate GRAI (8003) | Fleet | EPC on the tag, hex (170 bits padded to 176) |   |   |   |
| 008600041805001010984 | MCK | 370C520432200C98B062C1CB86800000000000000000 |   |   |   |
| 0086000418050001757 | SMK | 370C520432200C98316ED5B800000000000000000000 |   |   |   |
| 00860004180500LX23236B | LDL | 370C520432200CA65864CD9336D08000000000000000 |   |   |   |
| Header 37 hex = GRAI-170. Filter 0, partition 3 (9-digit prefix 086000418), asset type, then the serial as 7-bit characters. All 17,832 active plates were encoded and decoded this way outside the workbook; all 17,832 came back exactly, check digit recalculated, with no look-up table and no two … |   |   |   |   |   |

**Sheet: Schedule**

| What to order, and when |   |   |   |
|---|---|---|---|
| Blue dates can be changed. Lead times are from Q-8841; where none was quoted it says so. |   |   |   |
| Step | Date | Basis | Where it comes from |
| Decision meeting | 2026-10-02 | fixed | Judy's note of 14 September |
| Place the Allegheny order: tags, tunnels, door kits, handheld, TagView | 2026-10-05 | assumed | First working day after the decision |
| Quote Q-8841 lapses | 2026-10-27 | 60 days | Q-8841. Last safe day to order |
| LM tags arrive | 2026-12-07 | order + 9 weeks | Q-8841 section 2: 9 weeks, built to order |
| Tagging starts | 2026-12-14 | one week to check and box tags | Assumed |
| Kegs to tag for W4 | 10700 | 60% of active | REQ-26-03 W4 |
| Kegs tagged per day | 160 | kegs | 12 Petrov notes: one person, three hours |
| Working days needed at that rate | 67 | days |   |
| Earliest date for 60%, if untagged kegs never ran short | 2027-03-19 | working days | Monday to Friday less three holidays below |
| Read points commissioned, target | 2027-02-26 | assumed | No hardware lead time is quoted. Get one written into the order |
| Acceptance test done, target | 2027-03-19 | assumed | Ten days after commissioning acceptance is automatic unless a test is agreed (Q-8841 section 3) |
| Half Penny Run lease ends | 2027-03-31 | fixed | 09 Haddad letter |
| W4 deadline | 2027-05-28 | fixed | REQ-26-03 W4 |
| Holidays taken out of the working days |   |   |   |
|   | 2026-12-24 |   |   |
|   | 2026-12-25 |   |   |
|   | 2027-01-01 |   |   |
| How fast the pool gets tagged: simulated outside the workbook |   |   |   |
| Case | 60% reached | Tagged by 28 May 2027 | Untagged share of kegs still coming home, 28 May |
| Start 14 December, 160 a day | 24 March to 2 April | 74% to 82% | 16% to 19% |
| Start 14 December, 112 a day (30 seconds more per keg) | 29 April to 4 May | 68% to 72% | 22% to 29% |
| Start 4 January (order placed on 27 October), 160 a day | 9 to 20 April | 71% to 78% | 19% to 23% |
| Start 1 February, 160 a day | 7 to 18 May | 64% to 69% | 28% to 33% |
| Start 1 February, 112 a day | 15 to 18 June: too late | 53% | 38% to 48% |
| End of December 2027, after a 14 December 2026 start |   | 90% to 98% tagged by then | 2% to 3% |
| Method: day-by-day run over 17,832 active kegs, 250 working days a year, returns spread evenly. A keg is tagged the first time it comes home after the start, up to the daily limit. Range: each keg returns at its own rate in the register, or all kegs return at the average 4.05 turns a year. We have … |   |   |   |
| Cash to Allegheny for option F (Q-8841 section 3: 40 / 50 / 10) |   |   |   |
| Allegheny order value | 94759.4 |   |   |
| With the order | 37903.7 | 0.4 |   |
| On delivery | 47379.7 | 0.5 |   |
| On acceptance | 9475.93 | 0.1 |   |
| Epoxy and wipes for the active kegs (Lewisburg) | 4279.68 |   |   |
| Electrician: four drops | 5400 |   |   |
| Hand scanning of untagged kegs during the changeover: not in any total |   |   |   |
| Untagged kegs coming home to the end of 2027, upper figure | 20700 |   | Simulation above, 160 a day. Lower figure 18,700 |
| Cost to scan each once | 869.688 |   | Least it can be. The same for B, C, E and F |
| Cost if everything is still scanned twice for a year | 6067.81 |   | Most it can be: one more year of today's scanning |

**Sheet: Assumptions**

| What had to be assumed |   |   |
|---|---|---|
| Numbered so the report can point to them. |   |   |
| No. | Assumption | What it would change if wrong |
| 1 | The LM tag reads as the Ironbark 40 did at 4.5 dB less power. This comes from the chip sensitivities on the data sheets. The LM tag was not in the pilot, and its longer number takes longer to read. | M1 and M3 for option F. The acceptance test checks it. The tunnel can go from 24.5 dBm up to 30 dBm and stay legal. |
| 2 | SMK and LDL kegs take the tag the way MCK kegs did. Every pilot keg was MCK; SMK and LDL are 41% of active kegs. | Fit in the chime and read rate. Try 20 of each when the first tags arrive. |
| 3 | TagView can be set to match a tunnel list to a door time (three or more kegs from the same pallet). Q-8841 offers direction logic and filtering by strength and count; it does not mention this rule. | M2 and M3 for option F. Make it a written condition of the order. |
| 4 | Radiated power is held to 4 W, the US limit. At a door with 9 dBi antennas that means a port setting of 27.8 dBm. Allegheny's 30.0 is 2.2 dB over. | Nothing in favour of B: it misses M1 and M2 at either setting. |
| 5 | The P-200 Lite behaves like pilot antennas 1 and 2 (left low, right low), on the same 25 ft cables. Door 1 behaves like Door 2, where the pilot stood. | M3. The acceptance test checks it at Door 1. |
| 6 | Each keg is independent, so a pallet is complete at the per-keg rate to the power of 8 or 24. All pallets are full. | M1. Hand-built mixed pallets have fewer kegs, so would do slightly better. |
| 7 | M1 is judged on tagged kegs. A keg whose tag was knocked off in the trade comes home unread. At the cost basis guess of 1.5% a year that would take option F from 99.4 to 97.1 in 100. | M1 would miss by 0.9 for F, and by more for B and E. Tags lost are counted separately in the acceptance test and from then on. |
| 8 | Hand-built pallets and repaired kegs go down the re-run spur and through the out-feed tunnel. | M1 falls to 95.2 if they do not. |
| 9 | Tags arrive encoded and printed with the plate number, boxed in plate order. Finding the right tag is not in the 1.1 minutes that was timed. | Each extra half minute per keg costs about \$4,300 in year one with contingency, and moves 60% tagged from late March to about the start of May. Both still fit. |
| 10 | Barcode app is paid in year one by every option, and after that only where breweries still use it. | \$900 a year. |
| 11 | Hand scanning of untagged kegs during the changeover is in no option's total. The cost basis has no rule for it. | Between about \$900 and \$6,100, the same for every option with a tag. |
| 12 | All active kegs are tagged in year one for costing, although some will not come home in that time. | Slightly overstates year one for every option with a tag. |
| 13 | Tags knocked off are rounded to 267 a year and replaced along with 640 new kegs from year two. | Nothing material. |
| 14 | Spares (3%) are used up in breakage and are not carried into year two. | Up to \$1,600 over seven years. |
| 15 | Door kits, tunnels and the handheld arrive in time to be commissioned by 26 February 2027. Allegheny quotes no lead time for them. | W4. There are three months in hand. |
| 16 | Returns are spread evenly through the year. | Tagging dates. A slow winter makes them later. |
| 17 | The epoxy lasts ten years of washing. There is no data sheet for it in the folder. | M5, and the number of tags knocked off. |
| 18 | Drops, where a Lumen gateway needs one, cost the same as for a reader. | \$1,350 in option D. |

… (5 more sheets in the original file: Trace, Checks, Pilot passes, Pilot tunnel, Register)

## Keg\_ID\_selection\_report.docx

[Open the file](output/Keg_ID_selection_report.docx) · Word document, 124 KB

To Judy Edwards, from Anita Brown. 25 September 2026. For Kathryn Gray’s decision on Friday 2 October.

#### What I recommend

**Tag every active keg and read it on the conveyor, not at the dock door.** Buy the line-and-door system (option F in this report) from Allegheny’s price list, in place of the three door portals Allegheny quoted.

Each of our 17,832 active kegs gets a long-memory tag that holds its plate number exactly as it stands. One reading tunnel before the washer and one after it list every keg. A small reader at Door 1 and another at Door 2 give each pallet its time. Of the six options compared, this is the only one that meets all seven musts in REQ-26-03 on the evidence we have.

|                                              | **Line and doors (F)** | **Allegheny as quoted (B)** | **Today (A)** | **Check it in** |
|----------------------------------------------|------------------------|-----------------------------|---------------|-----------------|
| **Year-one outlay, 5% contingency included** | **\$120,046**          | \$119,079                   | \$945         | Table 5         |
| **Room under the \$125,000 limit**           | \$4,954                | \$5,921                     | n/a           | Table 5         |
| **Seven-year cost, no contingency**          | **\$183,843**          | \$186,224                   | \$48,775      | Table 5         |
| **Musts met, of seven**                      | 7                      | 2                           | 3             | Table 3         |
| **Complete pallets in 100 (98 needed)**      | 99.4                   | 95.3                        | 73.6          | Table 4         |

Over seven years option F costs \$135,068 more than carrying on as today. That is before the value of kegs we stop losing, which Heather has.

#### What it will not do

- **Show every return the same day (W1).** A keg is confirmed when it reaches the washer in-feed. From May to September that is 1.6 working days after arrival on average, and up to four in August. The date recorded is still the day it came through the door, so rental stops on the right day.

- **Give the four smaller breweries tag readers (W3).** They stay on the barcode app. Four handhelds would add \$10,290 and take year one to \$130,336, which is \$5,336 over the limit.

- **Give complete pallets from the first day.** It works on pallets whose kegs are all tagged. I expect 74% to 82% of the pool tagged by 28 May 2027 and 90% to 98% by the end of 2027. Untagged kegs are still scanned by hand until then.

- **Read a keg whose tag has been knocked off.** If we lose 1.5% of tags a year, which is Heather’s guess, complete pallets fall to 97.1 in 100. That is 0.9 short of M1. Every option with a tag takes the same loss.

#### What is not yet proven

The long-memory tag has not been tried here. Its figures are read across from the August pilot, where a more sensitive tag ran at lower power. The tunnels have legal power in reserve if the first setting reads short. Allegheny’s papers also do not say that TagView can match a tunnel list to a door time, which this design depends on. Both go into the order as a written acceptance test. If the test is failed we hold back the last 10%, \$9,476.

#### What we need on 2 October

Approval of \$120,046 for year one. The Allegheny order then goes in on Monday 5 October. The quote lapses on Tuesday 27 October.

#### 1. The six options

Table 1. What each option is (workbook: Options)

[TABLE]

Options B to F also need one person at a tag bench for three hours a day, about 160 kegs. Tags go on after the wash, and the epoxy sits for 20 minutes. All options are costed on the same 17,832 active kegs plus 3% spares. Allegheny quoted on 22,290 tags, which is the whole register including 3,808 kegs that are scrapped, sold or not seen since March 2025.

##### How option F works

**Coming in.** Door 1 sees only part of a wrapped pallet, but it always saw at least 4 kegs in the pilot runs that match this set-up. It records the time. The pallet later goes onto the in-feed by itself, as it does now, and the tunnel lists every keg. TagView gives the whole list the door time. **Going out.** The second tunnel lists the kegs as each pallet is built, and Door 2 records when that pallet leaves. A door read alone moves nothing. So a clean pallet standing 6 ft from the Door 1 lane cannot be logged as a return.

Figure 1. Where the four read points of option F stand (layout A1 rev 4)

(picture: Floor plan of the Middleburg depot showing read points 1 at Door 1, 2 on the washer in-feed, 3 on the out-feed after the re-run spur, and 4 at Door 2.)

The second tunnel stands past the re-run spur, not where the August trial stood. About 480 pallets a year are built by hand from the clean racks, and repaired kegs rejoin by that spur. At the trial position they would all be missed, and complete pallets would drop to 95.2 in 100. The spur is powered, idle most of the day, and starts beside the racks. I suggest tagging on the same loop: off by the reject spur, tag, then back by the re-run spur so the tunnel proves each new tag. Graciela has not been asked about that yet.

#### 2. Why the long-memory tag

The quoted tag cannot carry **5,986 of our active kegs (33.6%)**. GRAI-96 holds digits only and drops leading zeros. That loses 3,069 Shade Mountain serials such as 01757 and all 2,917 Lycoming serials such as LX23236B. GRAI-170 holds them all, needs 170 bits, and is in the standard (1.13) that Half Penny Run’s software decodes. All 17,832 active plate numbers were encoded that way as a check, and each came back exactly.

Table 2. The five UHF tags on the price list (workbook: Tag check, Kegs)

| **Tag**              | **Memory** | **Band, MHz** | **Wet limit (rinse is 185 F)** | **Best range**   | **10,000+ price** | **Verdict**                              |
|----------------------|------------|---------------|--------------------------------|------------------|-------------------|------------------------------------------|
| **Ironbark 40**      | 128 bits   | 902-928       | 230 F                          | 29 ft            | \$2.42            | No. Too short for a third of the pool    |
| **Ironbark 40-LM**   | 448 bits   | 902-928       | 230 F                          | 17 ft            | \$3.05            | **Yes.** Half Penny Run needs 5 ft       |
| **Ironbark 40-LM-E** | 448 bits   | 865-868       | 230 F                          | 18 ft at 866 MHz | \$2.55            | No. European band; no figure for ours    |
| **PolyTag 70**       | 496 bits   | 902-928       | 158 F                          | 15 ft            | \$1.95            | No. 27 F under the rinse; five-year life |
| **Kilnmark S**       | 480 bits   | 902-928       | 480 F                          | 6 ft             | \$4.65            | No. Takes year one to \$150,902          |

#### 3. Each option against REQ-26-03

Table 3. Musts and wants, with the size of each miss. One missed must rules an option out (workbook: Requirement check)

|                                          | **A Today**                                  | **B Allegheny**                                             | **C TapTrace**                                 | **D Lumen**                                                             | **E Doors put right**         | **F Line and doors**                |
|------------------------------------------|----------------------------------------------|-------------------------------------------------------------|------------------------------------------------|-------------------------------------------------------------------------|-------------------------------|-------------------------------------|
| **M1 Complete pallets: 98 in 100**       | Miss by 24.4 (73.6), by hand                 | Miss by 2.7 as quoted (95.3); by 15.0 at legal power (83.0) | Miss by 98. Nothing is read without a hand tap | Miss. No pallet figure; 96% of beacons a day is about 62 pallets in 100 | Miss by 51.2 (46.8)           | Met: 99.4 on tagged pallets         |
| **M2 False movements: 1 in 100 pallets** | No figure. Never measured                    | Miss by 136 as quoted (137); by 92 at legal power (93)      | Met. One keg at a time                         | Miss. Cannot tell one door from another                                 | Miss by 22 (23)               | Met: none in the pilot runs         |
| **M3 Arrival date**                      | Miss on the 26% of pallets with a keg missed | Miss. Unread kegs get no date, strays a false one           | Miss by 1.6 working days, May to Sept          | Miss. Site, not door; 4% unheard on a day                               | Miss. Unread kegs get no date | Met. Door 1 time on the tunnel list |
| **M4 Same number**                       | Met                                          | Miss on 5,986 kegs (33.6%)                                  | Met                                            | Miss on every keg                                                       | Met                           | Met                                 |
| **M5 Survives the wash**                 | Met                                          | Met                                                         | Met                                            | Miss by 10 F in the caustic, 25 F in the rinse, 5 years on life         | Met                           | Met                                 |
| **M6 Half Penny Run**                    | Miss. No tag                                 | Miss on the same 5,986 kegs                                 | Miss. No NFC on their line                     | Miss. No Bluetooth on their line                                        | Met                           | Met                                 |
| **M7 Year one: \$125,000**               | Met: \$945                                   | Met: \$119,079                                              | Met: \$50,636                                  | Miss by \$127,266 (\$252,266)                                           | Met: \$107,866                | Met: \$120,046                      |
| **W1 Same-day returns**                  | Part: scanned kegs only                      | Part: kegs read at Door 1                                   | Not met: 1.6 days, May to Sept                 | Part: 96% heard in a day                                                | Part: kegs read at Door 1     | Not met: 1.6 days, May to Sept      |
| **W2 Departure at door**                 | Not met                                      | Met                                                         | Not met                                        | Not met                                                                 | Met                           | Met                                 |
| **W3 Small breweries**                   | Not met                                      | Met                                                         | Met                                            | Not met                                                                 | Not met                       | Not met                             |
| **W4 By 28 May 2027**                    | Running now                                  | Met                                                         | No lead time given                             | No lead time given                                                      | Met                           | Met: about 1 April                  |
| **Musts met**                            | **3**                                        | **2**                                                       | **4**                                          | **0**                                                                   | **4**                         | **7**                               |

#### 4. Where the performance figures come from

**Allegheny’s 99.5% is right, but it counts tags, not pallets.** It is 955 of 960 tags. The five misses fell on five different sixtel pallets out of 30, so on our mix 95.3 pallets in 100 are complete. In the same 60 passes the portal also picked up kegs standing nearby 82 times. Filtering those strays out leaves about 70 complete pallets in 100. The setting itself puts out 6.6 watts (38.2 dBm), and the US limit is 4 watts (36 dBm). At the legal setting, complete pallets fall to 83.0.

Table 4. Source of each performance figure (workbook: Performance)

| **Figure**                                 | **Where it came from**                                                                                                                                     | **What it rests on**                                                                                                               |
|--------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **A: 73.6**                                | Heather’s cost basis: 103 of 140 pallets, second count, 3 to 14 August                                                                                     | Measured here                                                                                                                      |
| **B: 95.3 and 137; 83.0 and 93**           | Pilot log settings D1 and D2: 30 passes of each pallet size, 11 to 13 August                                                                               | Measured here, weighted to our 4,134 half and 1,631 sixtel pallets a year. Nine pallets, all MCK kegs                              |
| **E: 46.8 and 23**                         | Pilot log setting D4. The LM chip needs 4.5 dB more power, so at 27.8 dBm it sees what the Ironbark 40 saw at 23.3                                         | Measured with the other tag, then read across using the data sheets                                                                |
| **F: 99.4 complete pallets**               | Pilot log setting T2: 2,039 of 2,040 kegs, no neighbours read. Same 4.5 dB read-across, from 20.0 to 24.5 dBm. Raised to the power of 8 or 24 for a pallet | Read across. A cautious reading of 2,040 tries gives 97.1, so the acceptance test matters. The tunnel can legally go 5.5 dB higher |
| **F: arrival date and no false movements** | Pilot log D4, two low antennas only. The moving pallet showed 4 kegs or more in all 60 passes; no standing pallet showed more than 1. The rule is 3        | Read across from Door 2. Door 1 was not tried                                                                                      |
| **D: 96%**                                 | Lumen’s proposal                                                                                                                                           | Vendor’s claim for other pools. Kegs by site, not pallets by door                                                                  |
| **Tag ranges and wash limits**             | Ironbark data sheets; TapTrace and Lumen proposals                                                                                                         | Maker’s figures, not tested here                                                                                                   |

#### 5. What each option costs

Table 5. Year one and seven years, on the rules in Heather’s cost basis (workbook: Year one, Seven years)

|                                                | **A**        | **B**         | **C**         | **D**         | **E**         | **F**         |
|------------------------------------------------|--------------|---------------|---------------|---------------|---------------|---------------|
| **Tags, first order of 18,367**                | –            | \$44,448      | \$23,510      | \$179,997     | \$56,019      | \$56,019      |
| **Fixing them: our time, epoxy**               | –            | \$13,270      | \$13,270      | \$13,270      | \$13,270      | \$13,270      |
| **Readers, phones, gateways**                  | –            | \$40,650      | \$5,265       | \$3,720       | \$19,750      | \$28,650      |
| **Electrical and network drops**               | –            | \$4,050       | –             | \$1,350       | \$2,700       | \$5,400       |
| **Setup, freight, training**                   | –            | \$5,350       | \$1,800       | \$2,500       | \$5,350       | \$5,350       |
| **First-year subscription and app**            | \$900        | \$5,640       | \$4,380       | \$39,417      | \$5,640       | \$5,640       |
| **Contingency, 5%**                            | \$45         | \$5,670       | \$2,411       | \$12,013      | \$5,136       | \$5,716       |
| **Year-one outlay (M7)**                       | **\$945**    | **\$119,079** | **\$50,636**  | **\$252,266** | **\$107,866** | **\$120,046** |
| **Year one, less contingency, plus hand work** | \$6,968      | \$113,408     | \$52,086      | \$240,254     | \$102,729     | \$114,329     |
| **Years two to seven**                         | \$41,807     | \$72,815      | \$60,329      | \$476,508     | \$65,242      | \$69,514      |
| **Seven-year cost**                            | **\$48,775** | **\$186,224** | **\$112,415** | **\$716,761** | **\$167,971** | **\$183,843** |

Hand scanning costs \$6,068 a year today and is in every year of option A. Tapping is in every year of C. Allegheny’s printed \$100,669.60 leaves out tagging, drops and contingency; the Checks sheet walks it to the figure for B.

Table 6. Option F, year one line by line

| **Item**                             | **Quantity** | **Each**             | **Amount**    | **Price or rate from**                                      |
|--------------------------------------|--------------|----------------------|---------------|-------------------------------------------------------------|
| **Ironbark 40-LM tags**              | 18,367       | \$3.05               | \$56,019      | Q-8841 section 2, 10,000+ price. 17,832 active kegs plus 3% |
| **Our time fixing tags**             | 17,832       | 1.1 min at \$27.50/h | \$8,990       | Cost basis, Rates                                           |
| **Epoxy and wipes**                  | 17,832       | \$0.24               | \$4,280       | Cost basis, Rates                                           |
| **T-600 tunnels**                    | 2            | \$8,900              | \$17,800      | Q-8841 section 2                                            |
| **P-200 Lite door kits**             | 2            | \$4,200              | \$8,400       | Q-8841 section 2                                            |
| **HR-2 handheld, Middleburg**        | 1            | \$2,450              | \$2,450       | Q-8841 section 2                                            |
| **Electrical and network drops**     | 4            | \$1,350              | \$5,400       | Cost basis, Rates                                           |
| **TagView setup and first year**     | 1            | \$3,500 + \$4,740    | \$8,240       | Q-8841 lines 4 and 5                                        |
| **Freight, commissioning, training** | 1            | \$1,850              | \$1,850       | Q-8841 line 6                                               |
| **Barcode app**                      | 1            | \$900                | \$900         | Cost basis, Rates                                           |
| **Contingency**                      |              | 5%                   | \$5,716       | REQ-26-03 M7                                                |
| **Year-one outlay**                  |              |                      | **\$120,046** |                                                             |

After that option F costs \$11,177 a year: 907 tags and their fixing \$3,441, TagView \$4,740, support \$2,096, barcode app \$900. The handheld is bought again in year five for \$2,450.

##### What gives, and why

Option F with everything on the sheet that it could do is F3, at \$130,336. Something has to give. I kept the Door 2 kit and left out the brewery handhelds, for three reasons. The handhelds cost \$10,290 against \$5,828 for the door. The breweries have a way to record shipments now, and REQ-26-03 lets them keep it; without Door 2 somebody has to key every departure. And handhelds can be added later without touching anything else. W1 is different: nothing on the price list buys it, because no door reader at legal power sees every keg in a wrapped pallet. W3 is softened by Half Penny Run, which fills 48% of our kegs and offers its daily fill and ship file by keg.

Table 7. What else was tried inside the \$125,000 (workbook: Summary)

| **Variation on F**                                     | **Year one** | **Seven years** | **Why not**                                                                                         |
|--------------------------------------------------------|--------------|-----------------|-----------------------------------------------------------------------------------------------------|
| **F1 No Door 2 kit**                                   | \$114,218    | \$176,277       | Fits, and saves \$5,828. Loses W2: someone keys every departure                                     |
| **F2 Brewery handhelds instead of Door 2**             | \$124,508    | \$190,477       | Fits with \$492 to spare. Swaps W2 for W3, and costs more                                           |
| **F3 Both**                                            | \$130,336    | \$198,043       | \$5,336 over. Still \$2,763 over without our own handheld                                           |
| **F4 Ironbark 40 where the number fits, LM elsewhere** | \$119,099    | \$180,443       | Saves \$947 in year one. Two tags to keep apart at the bench, and two strengths in one tunnel       |
| **F5 F3 with the in-stock LM-E tag**                   | \$120,693    | \$186,139       | Both fit the money, but the tag is made for the European band. Nothing shows how it reads here      |
| **F6 F3 without the in-feed tunnel**                   | \$119,573    | \$183,521       | Misses M3. After the washer nothing marks where one pallet ends, and rejects come back out of order |
| **F7 Buy 20,000 tags at the start**                    | \$122,125    | \$180,272       | Saves \$3,571 over seven years for \$2,080 more now. See below                                      |

F7 is a fair choice on the day of the order. I left it out because it uses up room we may need. Each extra half minute spent matching a tag to its plate would cost about \$4,300, and that step has not been timed.

#### 6. What to order, and when

Table 8. Orders and dates (workbook: Schedule)

| **When**               | **What**                                                                                                                                                                 | **Note**                                                                                                                                                                                                                                                                    |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon 5 Oct 2026**     | Allegheny, one order, \$94,759: 18,367 Ironbark 40-LM tags (902-928 MHz, GRAI-170, printed, boxed in plate order), 2 T-600, 2 P-200 Lite, 1 HR-2, TagView, commissioning | \$37,904 with the order, \$47,380 on delivery, \$9,476 on acceptance. Conditions: the written test, TagView’s matching rule, legal power, a delivery date for the hardware, which the quote does not give, and the right to return the readers if the test cannot be passed |
| **October**            | Sample tags encoded with our numbers, to Half Penny Run                                                                                                                  | Proves their software reads GRAI-170. If you want that first, ordering as late as 27 October still meets W4                                                                                                                                                                 |
| **By Mon 7 Dec**       | Epoxy and wipes, \$4,280. Four electrical drops, \$5,400                                                                                                                 | Tags take nine weeks and land on 7 December                                                                                                                                                                                                                                 |
| **Mon 14 Dec**         | Tagging starts, 160 a day                                                                                                                                                | 10,700 kegs (60%) by 24 March to 2 April                                                                                                                                                                                                                                    |
| **By Fri 26 Feb 2027** | Tunnels and door kits working                                                                                                                                            | My target. Keep the stop relays off until most kegs are tagged                                                                                                                                                                                                              |
| **By Fri 19 Mar**      | Acceptance test: 200 fully tagged pallets, in and out, both sizes, all three fleets                                                                                      | Pass: 196 or more complete, 2 false movements or fewer, every arrival date right. Without a written test, acceptance is automatic after ten working days                                                                                                                    |
| **Wed 31 Mar**         | Half Penny Run’s lease ends                                                                                                                                              | They want this settled before they talk about renewing                                                                                                                                                                                                                      |

#### 7. What I had to assume

The full list of 18, with what changes if each is wrong, is on the Assumptions sheet. These matter most:

- Shade Mountain and Lycoming kegs take and read a tag as MCK kegs did. They are 41% of active kegs and none were in the pilot. Try 20 of each in December.

- M1 is judged on kegs that still have a tag. It holds with losses up to 0.9% of tags a year. Agree now how losses are to be counted.

- The US power limit (47 CFR 15.247) and the GRAI formats are from the published rules, not from the folder.

- The epoxy lasts ten years of washing. There is no data sheet for it, and Allegheny’s tag warranty is five years.

- Returns come home evenly through the year. A slow winter would make tagging later; there are eight weeks in hand.

- Hand scanning of untagged kegs in the changeover is in no total. It is worth \$900 to \$6,100 and is the same for B, C, E and F.

The Trace sheet in the workbook lists the main numbers in this report, the cell each is worked out in, and the paper it came from.
