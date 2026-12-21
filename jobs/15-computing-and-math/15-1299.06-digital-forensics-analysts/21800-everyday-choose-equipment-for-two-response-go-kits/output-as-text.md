# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_F-12\_Go-Kits\_FY26.docx

[Open the file](output/Form_F-12_Go-Kits_FY26.docx) · Word document, 38 KB

##### Elkhorn Regional Education Cooperative

##### Form F-12: Equipment and Software Purchase Justification

Send to Beverly Rice, Finance, with an itemized list attached. Keep it to two pages.

| Requested by                  | Hector Matthews     |
|-------------------------------|---------------------|
| Department                    | Incident Response   |
| Date                          | June 22, 2026       |
| Fund / fiscal year            | FY26 equipment fund |
| Total requested, with freight | \$26,971.00         |

##### 1. Vendors

| **Vendor**                    | **Quote no.** | **Quote good until** | **Amount, with freight** |
|-------------------------------|---------------|----------------------|--------------------------|
| Tri-River Forensic Supply     | TR-26-0418    | July 9, 2026         | \$16,398.00              |
| Limestone Business Technology | 88217         | July 10, 2026        | \$10,573.00              |

##### 2. What are we buying, in plain terms?

[TABLE]

##### 3. Why do we need it now? What happens if we don't buy it?

[TABLE]

##### 4. What else was considered, and why not?

[TABLE]

##### 5. Ongoing cost

| **Item**                                            | **Amount per year** | **First renewal due**             |
|-----------------------------------------------------|---------------------|-----------------------------------|
| Analysis software maintenance, Kit A (Northlight)   | \$1,195.00          | Late June 2027                    |
| Analysis software maintenance, Kit B (Northlight)   | \$1,195.00          | July 1, 2027 (prepaid to June 30) |
| Computer-checking software, 2 licenses (Fieldglass) | \$2,790.00          | Late June 2027                    |
| Total per year                                      | \$5,180.00          | Software line has \$5,400 left    |

##### 6. Tagged assets being replaced

| **Asset tag** | **Item**                                | **What happens to it**                  |
|---------------|-----------------------------------------|-----------------------------------------|
| EREC-0412     | Kit A laptop (2018)                     | Wiped by IT, then surplus               |
| EREC-0431     | Four 4 TB drives, Kit A (2019)          | Destroyed, serial numbers recorded      |
| EREC-0399     | Drive copier, Kit B (2016)              | Surplus                                 |
| EREC-0388     | Old-style drive connector, Kit A (2014) | Surplus. Not replaced, no longer needed |

##### 7. Delivery

| Longest lead time on the list | 2 weeks                                     |
|-------------------------------|---------------------------------------------|
| Everything expected by        | July 10, 2026, if the POs go out by June 26 |

##### Approval

| Department manager |     | Date |     |
|--------------------|-----|------|-----|
| Finance            |     | Date |     |

## Go-Kit\_Buy\_List\_FY26.xlsx

[Open the file](output/Go-Kit_Buy_List_FY26.xlsx) · Excel workbook, 32 KB

**Sheet: Buy list**

| Go-kit buy list, FY26 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Brings Kit A and Kit B up to Go-Kit Standard Rev 3. Two purchase orders, one per vendor. Prices are from the two June 2026 quotes. Tax exempt. |   |   |   |   |   |   |   |   |   |
|   | Tri-River PO, with freight |   |   | 16398 |   | Where to look |   |   |   |
|   | Limestone PO, with freight |   |   | 10573 |   | Rev 3 check: each kit against the standard, before and after |   |   |   |
|   | Total requested |   |   | 26971 |   | Gear we own: what stays, moves or goes |   |   |   |
|   | FY26 equipment fund |   |   | 30000 |   | Storage sizing: how the drive sizes were worked out |   |   |   |
|   | Left unspent |   |   | 3029 |   | Passed on: wish list, unpicked quote items, optional extras |   |   |   |
|   | Highest single-item price (board approval needed over \$5,000) |   |   | 4650 |   | Dates and renewals: arrivals and yearly costs |   |   |   |
| PO 1: Tri-River Forensic Supply, quote TR-26-0418 (good until July 9, 2026) |   |   |   |   |   |   |   |   |   |
| Part no. | Item | Qty | Unit price | Line total | For Kit A | For Kit B | What it's for | Rev 3 section | Lead time |
| CVD-DX4 | Corvid DX4 portable imager | 2 | 4650 | 9300 | 1 | 1 | Copies two drives at once, write-blocked in hardware, and leaves the laptop free. Takes SATA, SAS, USB, and (with the adapters below) both kinds of NVMe. Replaces the DX1 in Kit B; Kit A has no imager today. | 2, 3 | 2 weeks |
| CVD-PB1 | Corvid PB1 PCIe/NVMe bridge | 2 | 615 | 1230 | 1 | 1 | Backup path for NVMe through the laptop if the imager fails. Ends the "registry setting" problem. | 2, 3 | 1 week |
| CVD-AM2 | M.2 NVMe adapter (M-key) | 2 | 85 | 170 | 1 | 1 | Connects laptop NVMe drives to the DX4 or PB1. 22 of the 55 drives imaged this year were this type. | 2 | In stock |
| CVD-AU2 | U.2 / U.3 NVMe adapter, with cable | 2 | 125 | 250 | 1 | 1 | Connects server NVMe drives to the DX4 or PB1. Four this year, none of them hardware-blocked. | 2 | 1 week |
| FGT-12 | Fieldglass Triage, 1-year license | 2 | 1395 | 2790 | 1 | 1 | Collects memory and artifacts from many machines at once, no internet, nothing installed. Runs from the USB sticks we already own. Includes first year. | 7 | 2 days |
| NLE-RI | Northlight Examiner, maintenance reinstatement | 1 | 1690 | 1690 | 1 (dongle 7A-20931) |   | Moves Kit A from v8.4 to the current version, with 12 months of maintenance. Kit B is paid to 6/30/2027. | 9 | 2 days |
| TAP-10SR | Passive fiber tap, 10G multimode, LC | 2 | 340 | 680 | 1 | 1 | Captures at a 10G core without relying on the switch's SPAN port. | 8 | 1 week |
| SUP-TE912 | Tamper-evident evidence bags, 9x12, pack of 100 | 1 | 64 | 64 | 60 bags | 40 bags | Minimum is 50 per kit. A goes from 12 to 72, B from 31 to 71. | Stock | In stock |
| SUP-AS812 | Anti-static bags, 8x12, pack of 50 | 1 | 29 | 29 | 30 bags | 20 bags | Minimum is 25 per kit. A goes from 6 to 36, B from 22 to 42. | Stock | In stock |
| SUP-SEAL | Numbered evidence seals, roll of 250 | 1 | 38 | 38 |   | 1 roll | Minimum is 100 per kit. B goes from 45 to 295. A has 120 already. | Stock | In stock |
| SUP-FDY | Faraday bag, phone size, each | 1 | 72 | 72 |   | 1 | Minimum is 2 per kit. Replaces the torn one in B. | Stock, 10 | In stock |
|   | Subtotal |   |   | 16313 |   |   |   |   |   |
|   | Freight, flat per order |   |   | 85 |   |   |   |   |   |
|   | Total for Tri-River PO |   |   | 16398 |   |   |   |   |   |
| PO 2: Limestone Business Technology, quote 88217 (good until July 10, 2026) |   |   |   |   |   |   |   |   |   |
| Part no. | Item | Qty | Unit price | Line total | For Kit A | For Kit B | What it's for | Rev 3 section | Lead time |
| STR-F16G3 | Stratus Field 16 G3 laptop, 64 GB, 2 x Thunderbolt 4 | 1 | 3480 | 3480 | 1 |   | Replaces the 2018 Windows 10 laptop. 3-year on-site warranty. | 6 | 8 bus. days |
| MEM-32S56 | 32 GB DDR5-5600 SODIMM | 1 | 340 | 340 |   | 1 | Fills the open slot in the Kit B laptop: 32 GB becomes 64 GB. | 6 | In stock |
| KVD-22 | KeyVault DT 22 TB encrypted desktop HDD | 2 | 949 | 1898 | 2 |   | Evidence storage, one drive per copy. See Storage sizing. | 4, 5 | 2 weeks |
| KVD-12 | KeyVault DT 12 TB encrypted desktop HDD | 2 | 609 | 1218 |   | 2 | Evidence storage. Each pairs with one of the 8 TB drives B already has, for 20 TB per copy. | 4, 5 | 1 week |
| KVG-2 | KeyVault Go 2 TB encrypted portable SSD | 1 | 430 | 430 | 1 |   | Triage output. 40 machines at 20 GB is 800 GB and Kit A's drive holds 500. Kit B already has this model. | 5, 7 | In stock |
| KVG-4 | KeyVault Go 4 TB encrypted portable SSD | 2 | 790 | 1580 | 1 | 1 | Network capture only. Four hours at 2 Gb/s is 3.6 TB. See Storage sizing. | 5, 8 | 1 week |
| TBN-2SFP | Thunderbolt 3/4 to dual 10G SFP+ adapter | 2 | 465 | 930 | 1 | 1 | Lets the laptop take 10G fiber. Two ports because the tap sends each direction on its own fiber. | 8 | 1 week |
| OPT-SR | 10GBASE-SR SFP+ optic | 4 | 42 | 168 | 2 | 2 | One for each adapter port. Multimode LC, which is what our districts run. | 8 | In stock |
| FBR-3LC | Fiber patch cord, OM4, LC to LC, 3 m | 6 | 11 | 66 | 3 | 3 | Per kit: two from the tap to the laptop, one to put the tap into the link. | 8 | In stock |
| CAS-WHL | Wheeled hard case, large, with foam | 1 | 389 | 389 | 1 |   | Replaces the case held shut with a ratchet strap. | Stock | 1 week |
| TLS-PRC | Precision driver set, 64 bits | 1 | 74 | 74 | 1 |   | Replaces the set with half its bits missing. Quote lists Torx and pentalobe, the types we lost. | Stock | In stock |
|   | Subtotal |   |   | 10573 |   |   |   |   |   |
|   | Freight (free local delivery) |   |   | 0 |   |   |   |   |   |
|   | Total for Limestone PO |   |   | 10573 |   |   |   |   |   |
| Readings to confirm |   |   |   |   |   |   |   |   |   |
| \$5,000 board rule: applied to the price of each item. The two DX4 imagers are \$4,650 each, \$9,300 together. Finance should confirm before the Tri-River PO goes out. |   |   |   |   |   |   |   |   |   |
| Network capture (Rev 3 section 8): read as each kit being able to use either a tap or a SPAN port. If SPAN alone is enough, dropping the taps and second ports saves about \$1,220. |   |   |   |   |   |   |   |   |   |
| Fieldglass: one license per kit, because Rev 3 says no borrowing. The sticks are wiped after each job and need a license dongle to reload. |   |   |   |   |   |   |   |   |   |

**Sheet: Rev 3 check**

| Each kit against Rev 3 |   |   |   |   |
|---|---|---|---|---|
| Today is the June 10-11 count. After is once this order arrives and the old gear is moved out. Drive types are counted from the 12-month intake log (IR26-001 to IR26-018). |   |   |   |   |
| Rev 3 section | Kit A today | Kit B today | What fixes it | After |
| 1. Two complete kits | Fails. Lends its USB and SAS bridges to B. | Fails. No USB, SAS or NVMe blocking of its own. | Everything below. Nothing is shared between kits after this. | Both meet |
| 2. Write blocking (SATA, SAS, USB, M.2 NVMe, U.2 NVMe) | Fails. Has SATA, SAS and USB. No hardware block for M.2 or U.2 NVMe. | Fails. Has SATA only. | DX4, with the M.2 and U.2 adapters, covers all five in each kit. A keeps its SB2 and UB3 bridges, B keeps its SB1. | Both meet |
| 3. Imaging | Fails. No standalone imager. No hardware-blocked NVMe path. | Fails. DX1 stalls on drives over about 1 TB and runs one job at a time. | DX4 runs two jobs at once. Laptop backup: SB2 (A) or SB1 (B) for SATA, PB1 for NVMe. | Both meet |
| 4. Evidence storage | Fails. Nothing counts: four 4 TB drives are nearly seven years old and two are failing. | Fails. 16 TB encrypted; needs about 37 TB. | A: 2 x 22 TB. B: 2 x 12 TB added to its 2 x 8 TB. | Both meet |
| 5. Encryption | Fails. Evidence drives are not encrypted. | Meets. | All new drives that leave a district are hardware AES-256. Unencrypted drives come out of Kit A. | Both meet |
| 6. Laptop | Fails. Windows 10, warranty ended 2021, 16 GB, one Thunderbolt port. | Fails on memory only (32 GB). | A: new Field 16 G3. B: 32 GB module. | Both meet. B's warranty ends Feb 2027. |
| 7. Endpoint triage | Fails. Best first day was 21 machines. Triage drive is 500 GB; needs 800 GB. | Fails. Best first day was 23 machines. 2 TB triage drive is fine. | Fieldglass in each kit; 2 TB encrypted drive for A. Ten sticks at four machines each (80 GB per 128 GB stick) covers 40 machines. | Both meet, on the vendor's figures. Time a trial run. |
| 8. Network capture | 1G copper is fine. Fails on 10G fiber and has no capture drive. | Same as A. | 10G adapter, optics, cords, tap and a 4 TB encrypted SSD in each kit. | Both meet |
| 9. Support | Fails. Northlight lapsed 3/31/2025. Windows 10 and FB2 are out of support. | Fails. DX1 firmware support ended Dec 2023. Northlight is paid to 6/30/2027. | Reinstate A's dongle; retire the laptop, FB2 and DX1. | Both meet |
| 10. Phones | Meets. 2 good Faraday bags. | One short (see stock). | 1 Faraday bag for B. Phones keep going to the outside lab. | Both meet |
| Stock levels, per kit |   |   |   |   |
| Item | Kit A: have / after | Kit B: have / after | Minimum | After |
| Evidence bags, 9x12 | 12 / 72 | 31 / 71 | 50 | Both meet |
| Anti-static bags, 8x12 | 6 / 36 | 22 / 42 | 25 | Both meet |
| Numbered seals | 120 / 120 | 45 / 295 | 100 | Both meet |
| Chain of custody forms | 40 / 40 | 35 / 35 | 25 | Both meet |
| Faraday bags, phone | 2 / 2 | 1 good / 2 | 2 | Both meet |
| USB 3.0 sticks, 128 GB | 10 / 10 | 10 / 10 | 10 | Both meet |
| Precision driver set | Incomplete / complete | Complete | 1, complete | Both meet |
| Wheeled hard case | Broken / new | Good | 1, closes and locks | Both meet |
| Drives imaged in the last 12 months, by type |   |   |   |   |
| Drive type | Number imaged | Where it's needed | How it's covered |   |
| M.2 NVMe | 22 | Each kit | DX4 or PB1, with CVD-AM2 |   |
| SATA | 12 | Each kit | DX4; SB2 (A) or SB1 (B) |   |
| SAS | 8 | Each kit | DX4; SB2 (A) |   |
| USB | 5 | Each kit | DX4; UB3 (A) |   |
| U.2 NVMe | 4 | Each kit | DX4 or PB1, with CVD-AU2 |   |
| M.2 SATA | 2 | One in the cage | Cage adapter we own |   |
| mSATA | 1 | One in the cage | Cage adapter we own |   |
| SD card | 1 | One in the cage | Cage reader we own |   |
| Total | 55 |   |   |   |
| Not counted: two MacBooks with soldered storage (no drive to pull), three phones, and network copies and captures. |   |   |   |   |

**Sheet: Gear we own**

| What happens to the gear we already own |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every line from the June 10-11 count. Old gear stays in the kit until its replacement has arrived and been tested. |   |   |   |   |   |   |   |
| Asset tag | Now in | Item | Qty | Condition | Decision | What happens | Replaced by |
| EREC-0412 | Kit A | Kestrel P52 15in, i7-7700HQ, 16 GB RAM, 512 GB SSD, 1 TB3 port | 1 | Fair, hinge loose, battery about 50 min | Retire | Move any case files off, then IT wipes the drive, takes it off the network and surpluses it. | STR-F16G3 |
| EREC-0388 | Kit A | Corvid FB2 FireWire 800 / IDE bridge | 1 | Works | Retire | Surplus. No FireWire or IDE drives in this year's log, and no firmware since 2019. Holds no data. | Not needed |
| EREC-0467 | Kit A | Corvid SB2 SATA/SAS bridge, USB 3.0 | 1 | Good | Keep | Stays in A for good. Laptop backup path for SATA and SAS. |   |
| EREC-0468 | Kit A | Corvid UB3 USB 3.0 bridge | 1 | Good | Keep | Stays in A for good. B gets USB blocking from its DX4. |   |
| n/t | Kit A | M.2 NVMe to USB enclosure, generic | 1 | OK, runs hot | Move to cage | Not a write blocker. Label it "not for evidence". | CVD-PB1 + CVD-AM2 |
| EREC-0431 | Kit A | 4 TB SATA HDD, bare, no encryption | 4 | 2 of 4 showing reallocated sectors | Retire | Check that nothing on them is an only copy, then physically destroy all four and file the serial numbers. They have held student records, and a failing drive can't be reliably wiped. | KVD-22 x 2 |
| n/t | Kit A | 2 TB portable USB HDD, retail, no encryption | 2 | Good | Move out of kit | Wiped after the November job and still good, but not encrypted, so they can't carry evidence. Use at the lab for non-case files. | KVD-22 x 2 |
| n/t | Kit A | 500 GB encrypted USB SSD, keypad | 1 | Good | Move to cage | Encrypted and good, but too small for 40 machines. Spare for small jobs. | KVG-2 |
| n/t | Kit A | 128 GB USB 3.0 sticks, collection script loaded | 10 | Good | Keep | Reload with Fieldglass collectors. |   |
| n/t | Kit A | Northlight Examiner, dongle 7A-20931 | 1 | Dongle good | Keep + renew | Same dongle, moves to the new laptop. | NLE-RI renews it |
| EREC-0455 | Kit A | 1G copper aggregating tap, USB monitor port | 1 | Good | Keep | Still right for 1G copper. |   |
| n/t | Kit A | USB to 1G Ethernet adapter | 2 | Good | Keep |   |   |
| n/t | Kit A | 8-port 1G switch, unmanaged | 1 | Good | Keep |   |   |
| n/t | Kit A | Precision driver set (Torx, pentalobe, Phillips) | 1 | Half the bits missing, T5 and P5 gone | Discard | Half the bits are gone. | TLS-PRC |
| n/t | Kit A | Wheeled hard case, large | 1 | Latch broken, handle stuck | Discard | Latch and handle broken. | CAS-WHL |
| n/t | Kit A | Camera, scale ruler, headlamp, spudgers | 1 | Good | Keep |   |   |
| n/t | Kit A | 6-outlet strip and 25 ft cord | 1 | Good | Keep |   |   |
| n/t | Kit A | Tamper-evident evidence bags, 9x12 | 12 |   | Restock | Add 60, to 72. | SUP-TE912 |
| n/t | Kit A | Anti-static bags, 8x12 | 6 |   | Restock | Add 30, to 36. | SUP-AS812 |
| n/t | Kit A | Numbered evidence seals | 120 |   | Keep | Over the minimum of 100. |   |
| n/t | Kit A | Chain of custody forms, 2-part | 40 |   | Keep | Over the minimum of 25. |   |
| n/t | Kit A | Faraday bags, phone size | 2 | Good | Keep |   |   |
| EREC-0533 | Kit B | Stratus Field 16 G1, Core Ultra 7, 32 GB DDR5-5600 (1 x 32, one SODIMM slot open), 2 TB SSD, 2 x Thunderbolt 4 | 1 | Good | Keep + upgrade | Add one 32 GB module in the open slot. | MEM-32S56 added |
| EREC-0399 | Kit B | Corvid DX1 duplicator, SATA/IDE source, SATA/USB destination | 1 | Stalls on drives over about 1 TB | Retire | Stalls on drives over about 1 TB, out of support, and no SHA-256. Surplus once the DX4 is tested. | CVD-DX4 |
| EREC-0456 | Kit B | Corvid SB1 SATA bridge, USB 3.0 | 1 | Good | Keep | Laptop backup path for SATA. |   |
| n/t | Kit B | M.2 NVMe to USB enclosure, generic | 1 | OK, runs hot | Move to cage | Not a write blocker. Label it "not for evidence". | CVD-PB1 + CVD-AM2 |
| EREC-0534 | Kit B | KeyVault DT 8 TB encrypted desktop HDD, keypad, USB 3.2 | 2 | Good, SMART clean | Keep | Encrypted, healthy, under three years old. Pair each with a 12 TB drive. | KVD-12 x 2 added |
| n/t | Kit B | KeyVault Go 2 TB encrypted USB SSD, keypad | 1 | Good, SMART clean | Keep | Triage drive. 2 TB is plenty for 800 GB. |   |
| n/t | Kit B | 128 GB USB 3.0 sticks, collection script loaded | 10 | Good | Keep | Reload with Fieldglass collectors. |   |
| n/t | Kit B | Northlight Examiner, dongle 7A-24417 | 1 | Dongle good | Keep | Nothing due until 7/1/2027. |   |
| EREC-0457 | Kit B | 1G copper aggregating tap, USB monitor port | 1 | Good | Keep | Still right for 1G copper. |   |
| n/t | Kit B | USB to 1G Ethernet adapter | 2 | Good | Keep |   |   |
| n/t | Kit B | 8-port 1G switch, unmanaged | 1 | Good | Keep |   |   |
| n/t | Kit B | Precision driver set (Torx, pentalobe, Phillips) | 1 | Good, complete | Keep |   |   |
| n/t | Kit B | Wheeled hard case, large | 1 | Good | Keep |   |   |
| n/t | Kit B | Camera, scale ruler, headlamp, spudgers | 1 | Good | Keep |   |   |
| n/t | Kit B | 6-outlet strip and 25 ft cord | 1 | Good | Keep |   |   |
| n/t | Kit B | Tamper-evident evidence bags, 9x12 | 31 |   | Restock | Add 40, to 71. | SUP-TE912 |
| n/t | Kit B | Anti-static bags, 8x12 | 22 |   | Restock | Add 20, to 42. | SUP-AS812 |
| n/t | Kit B | Numbered evidence seals | 45 |   | Restock | Add the roll of 250, to 295. | SUP-SEAL |
| n/t | Kit B | Chain of custody forms, 2-part | 35 |   | Keep | Over the minimum of 25. |   |
| n/t | Kit B | Faraday bags, phone size | 2 | 1 good, 1 torn at the seam | Keep 1, discard 1 | Throw out the torn one. | SUP-FDY |
| n/t | Cage | mSATA to SATA adapter | 1 | Good | Keep | One in the cage is enough (one job this year). |   |
| n/t | Cage | M.2 SATA (B-key) to SATA adapter | 1 | Good | Keep | One in the cage is enough (two this year). The new M.2 adapter won't read SATA drives, so this is still needed. |   |
| n/t | Cage | SD / microSD reader, USB | 1 | Good | Keep | One in the cage is enough (one job this year). |   |
| n/t | Cage | Old phone and tablet cables, box | 1 | Mixed | Keep | Costs nothing to hold. Not evidence gear. |   |
| New items to tag on arrival (\$500 and over): both DX4s, both PB1s, the laptop, the 22 TB and 12 TB evidence drives, and both 4 TB SSDs. |   |   |   |   |   |   |   |

**Sheet: Storage sizing**

| How the storage was sized |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev 3 section 4: room for two copies of the largest case in the last 12 months, raw size, plus 25%, with each copy on its own drives. Blue cells are inputs; the rest calculates. 1 TB = 1,000 GB. |   |   |   |   |   |   |
| 1. What the standard asks for |   |   |   |   |   |   |
| Largest case, GB | 14774 | IR26-011 | Second largest is IR26-008 at 8,512 GB. |   |   |   |
| Margin | 0.25 |   |   |   |   |   |
| Needed per copy, GB | 18467.5 |   |   |   |   |   |
| Needed per kit, two copies, GB | 36935 |   |   |   |   |   |
| 2. Evidence drives chosen |   |   |   |   |   |   |
| Kit | Per copy, GB | Needed, GB | Spare, GB | Enough? | Cost | Makeup of each copy |
| Kit A: 2 x 22 TB, new | 22000 | 18467.5 | 3532.5 | Yes | 1898 | One 22 TB drive |
| Kit B: 2 x 8 TB owned + 2 x 12 TB new | 20000 | 18467.5 | 1532.5 | Yes | 1218 | One 8 TB plus one 12 TB |
| In Kit B, label the drives as pairs (Copy 1: 8 + 12, Copy 2: 8 + 12) so the copies never share a drive. A copy can span two drives because the largest single drive image this year was 4 TB. |   |   |   |   |   |   |
| 3. Other ways to get there |   |   |   |   |   |   |
| Option | Per copy, GB | Needed, GB | Spare, GB | Enough? | Cost | Why not |
| Kit A: 4 x 12 TB | 24000 | 18467.5 | 5532.5 | Yes | 2436 | Costs more, four drives to carry |
| Kit A: 2 x 8 TB + 2 x 12 TB | 20000 | 18467.5 | 1532.5 | Yes | 2196 | Costs more, less room |
| Kit A: 4 x 8 TB | 16000 | 18467.5 | -2467.5 | No | 1956 | Too small |
| Kit A: 2 x 22 TB bare (HDB-22) | 22000 | 18467.5 | 3532.5 | Yes | 1038 | Big enough but not encrypted; fails section 5 |
| Kit B: 2 x 8 TB owned, buy nothing | 8000 | 18467.5 | -10467.5 | No | 0 | Too small |
| Kit B: owned + 2 x 8 TB | 16000 | 18467.5 | -2467.5 | No | 978 | Too small |
| Kit B: 2 x 22 TB new | 22000 | 18467.5 | 3532.5 | Yes | 1898 | Costs more; the 8 TB drives are still good |
| 4. Triage drive (section 7) |   |   |   |   |   |   |
| Machines in a day | 40 | Kit A has 500 GB: too small, so one 2 TB (KVG-2). Kit B has 2 TB: keep it. |   |   |   |   |
| GB per machine | 20 | This year's jobs ran 13 to 16 GB per machine, so 20 is a fair allowance. |   |   |   |   |
| Needed per kit, GB | 800 |   |   |   |   |   |
| 5. Network capture drive (section 8) |   |   |   |   |   |   |
| Average rate, Gb/s | 2 |   |   |   |   |   |
| Hours | 4 |   |   |   |   |   |
| Speed the drive must hold, MB/s | 250 |   |   |   |   |   |
| Needed per kit, GB | 3600 |   |   |   |   |   |
| Drive | Size, GB | Speed, MB/s | Big enough? | Fast enough? | Price | Result |
| KVG-4, 4 TB SSD | 4000 | 800 | Yes | Yes | 790 | Chosen, one per kit |
| KVG-2, 2 TB SSD | 2000 | 800 | No | Yes | 430 | Too small |
| KVD-8, 8 TB HDD | 8000 | 220 | Yes | No | 489 | Too slow |
| KVD-12, 12 TB HDD | 12000 | 240 | Yes | No | 609 | Just too slow |
| KVD-22, 22 TB HDD | 22000 | 265 | Yes | Yes | 949 | Passes with no room for bursts, costs more |
| 6. GB acquired by case, from the intake log |   |   |   |   |   |   |
| Case | Kit | Drive images | Other file copies | Triage | Packet capture | Total, GB |
| IR26-001 | A | 1268 | 0 | 0 | 0 | 1268 |
| IR26-002 | B | 564 | 0 | 0 | 0 | 564 |
| IR26-003 | A | 768 | 0 | 388 | 74 | 1230 |
| IR26-004 | B | 544 | 0 | 0 | 0 | 544 |
| IR26-005 | A | 6912 | 0 | 501 | 0 | 7413 |
| IR26-006 | B | 256 | 0 | 121 | 0 | 377 |
| IR26-007 | A | 2920 | 900 | 0 | 61 | 3881 |
| IR26-008 | A | 8512 | 0 | 0 | 0 | 8512 |
| IR26-009 | B | 512 | 183 | 0 | 0 | 695 |
| IR26-010 | A | 896 | 0 | 341 | 0 | 1237 |
| IR26-011 | B | 13320 | 740 | 618 | 96 | 14774 |
| IR26-012 | A | 3128 | 0 | 0 | 0 | 3128 |
| IR26-013 | B | 1200 | 0 | 209 | 0 | 1409 |
| IR26-014 | A | 768 | 0 | 287 | 0 | 1055 |
| IR26-015 | B | 5352 | 0 | 540 | 88 | 5980 |
| IR26-016 | B | 1064 | 97 | 0 | 0 | 1161 |
| IR26-017 | A | 832 | 0 | 262 | 0 | 1094 |
| IR26-018 | B | 1524 | 0 | 0 | 0 | 1524 |
| Phones went to the outside lab and have no GB in the log. "Other file copies" are virtual disks copied over the network and the two MacBooks. |   |   |   |   |   |   |

**Sheet: Passed on**

| What we looked at and passed on |   |   |   |
|---|---|---|---|
| The wish list first, then every item on the two quotes that isn't on the buy list. |   |   |   |
| Wish list |   |   |   |
| Who | Asked for | Answer | Why |
| Olga | Phone extraction kit (PKL-FLD), \$10,900 | No | Over \$5,000, so it needs the board, which meets after the POs are due. Costs \$4,600 a year from year 2; this year's three lab bills came to \$1,375. Rev 3 sends phones to the outside lab. |
| Eric | PCR-10 packet recorder, one per kit, \$8,750 each | No, but 10G is covered | Over \$5,000 each. The laptop with the 10G adapter, tap and 4 TB SSD does what Rev 3 asks for about \$1,700 a kit. The trade-off is that it ties up the laptop while it records. |
| Kai | FieldStation 5, \$11,900 | No | Over \$5,000, and 10 weeks puts it in September. One unit can't be in two districts, it weighs 34 lb, and it has no USB source. Two DX4s cost less and run four jobs between them. |
| Cynthia | 40 machines in a day | Yes | Fieldglass in both kits. |
| Cynthia | No more ratchet strap | Yes | New case for Kit A. |
| Hector | Not written down in the kit notes | Open | Needs to be named before it can be checked. There is room in the budget if it fits the rules. |
| Tri-River items not picked |   |   |   |
| Part no. | Item | Price | Why not |
| CVD-DX2 | Corvid DX2 duplicator | 1890 | \$2,760 cheaper than a DX4, but one job at a time and no SAS or NVMe. 34 of the 55 drives imaged this year were one or the other, and they would all go back through the laptop. |
| HLV-FS5 | Halvard FieldStation 5 | 11900 | See wish list. |
| CVD-SB3 | Corvid SB3 SATA/SAS bridge | 445 | Not required. The DX4 covers SAS in both kits. See optional extras. |
| CVD-UB4 | Corvid UB4 USB bridge | 395 | Not required. The DX4 covers USB in both kits, and A keeps its UB3. |
| ARD-100 | Ardent Collect, 100 collections | 1150 | We triaged 209 machines this year, 115 with Kit A and 94 with Kit B. Packs are tied to one dongle, so that's three packs, \$3,450 a year against \$2,790 for Fieldglass, and unused collections expire. |
| SRC-500 | SentryReach Cloud, 500 endpoints | 8400 | Needs internet and an installed agent. Rev 3 rules out both, and the February job had no internet. Also over \$5,000. |
| NLE-NEW | Northlight, new license | 4295 | Kit A's dongle can be reinstated for \$1,690, because it lapsed less than 18 months ago (the window closes 9/30/2026). |
| NLE-MA | Northlight, maintenance renewal | 1195 | Not available for A's lapsed dongle. B is paid to 6/30/2027, and the fund can't prepay later years. |
| PKL-FLD | Pocketline Field phone kit | 10900 | See wish list. |
| PCR-10 | PCR-10 packet recorder | 8750 | See wish list. |
| FGT-12 | One Fieldglass license shared by both kits | 1395 | Saves \$1,395 a year, but sticks are wiped after every job and need the dongle to reload. Sharing it puts us back to borrowing. |
| Limestone items not picked |   |   |   |
| Part no. | Item | Price | Why not |
| STR-A14 | Stratus Air 14 | 2190 | 32 GB, soldered, so it can never reach 64 GB. 1-year warranty. |
| STR-T18 | Stratus Titan 18 | 5880 | Over \$5,000, and 6 to 8 weeks misses July 31. |
| KVD-8 | KeyVault DT 8 TB | 489 | Too small to reach the target in either kit at a lower cost. See Storage sizing. |
| HDB-22 | 22 TB bare SATA HDD | 519 | Not encrypted. |
| SSP-4 | 4 TB portable SSD | 455 | Not encrypted. |
| TBN-1SFP | Single 10G SFP+ adapter | 259 | The fiber tap needs two receive ports. |
| TBN-1RJ | 10GBASE-T adapter | 199 | Copper. Our districts' 10G is fiber. |
| OPT-LR | 10GBASE-LR optic | 68 | Single-mode. Our districts run multimode. |
| Optional extras (not in the total, not required by Rev 3) |   |   |   |
| Part no. | Item | Price | What it would add |
| CVD-AM2 | Second M.2 adapter for each kit, 2 x \$85 | 170 | Lets a kit image two NVMe laptops at once, one on the DX4 and one on the PB1. The best use of any leftover money. |
| CVD-SB3 | SAS bridge for Kit B | 445 | If B's DX4 fails, it has no SAS path. Rev 3 only requires a backup for SATA and NVMe. |

**Sheet: Dates and renewals**

| Dates and yearly costs |   |   |   |   |
|---|---|---|---|---|
| Dates assume both POs go out on the last allowed day. Sending them sooner moves everything up. |   |   |   |   |
| Arrivals |   |   |   |   |
| POs go out by | 2026-06-26 |   |   |   |
| Everything here and invoiced by | 2026-07-31 |   |   |   |
| Holiday (July 4 observed) | 2026-07-03 |   |   |   |
| Items | Quoted lead time | Expected by | Days to spare | Note |
| DX4 imagers, 22 TB drives | 2 weeks | 2026-07-10 | 21 | Longest on the list. |
| Kit A laptop | 8 business days | 2026-07-09 | 22 |   |
| 12 TB drives, 4 TB SSDs, PB1, U.2 adapters, taps, 10G adapters, case | 1 week | 2026-07-03 | 28 | July 3 is a holiday, so some may arrive July 6. |
| Fieldglass and Northlight licenses | 2 days | 2026-06-30 | 31 | Sent by email. |
| Everything else | In stock | 2026-06-30 | 31 | Allows two business days. |
| Last item expected |   | 2026-07-10 | 21 | Tri-River lead times may be to shipment, not delivery. Even a week in transit leaves two weeks. |
| Yearly costs after this purchase (paid from the operating software line) |   |   |   |   |
| Item | First renewal due | FY27 | FY28 and after | Note |
| Northlight maintenance, Kit A | Late June 2027 | 1195 | 1195 | 12 months from the order date. |
| Northlight maintenance, Kit B | July 1, 2027 | 0 | 1195 | Prepaid to 6/30/2027. |
| Fieldglass Triage, 2 licenses at \$1,395 | Late June 2027 | 2790 | 2790 | Quote says it renews at the same price. |
| Total per year |   | 3985 | 5180 |   |
| Software line |   | 9500 | 9500 | FY28 held flat, per Finance. |
| Already spoken for |   | 4100 | 4100 | Ticketing, password manager, malware sandbox. Assumes these stay the same. |
| Left after renewals |   | 1415 | 220 | FY28 is tight. Only Fieldglass promises a flat price. |
| Fiscal year taken as July 1 to June 30. Renewals due in late June 2027 fall in FY27. |   |   |   |   |
| When it arrives, before any casework |   |   |   |   |
| 1. Image a known test drive of each type (SATA, SAS, USB, M.2, U.2) on each DX4, and SATA and NVMe through each laptop bridge. Confirm the hashes match and the source is unchanged. File the results. |   |   |   |   |
| 2. Run Fieldglass on a few office machines with no internet, time it, and confirm Northlight opens the output. |   |   |   |   |
| 3. Run a 10G capture onto the 4 TB SSD and check for dropped packets. Fitting the fiber tap breaks the link for a moment, so agree the timing with the district. |   |   |   |   |
| 4. Set new keypad codes and record them in the password manager, not in the case. |   |   |   |   |
| 5. Then update the inventory, tag the new items, and move out the old gear. |   |   |   |   |
