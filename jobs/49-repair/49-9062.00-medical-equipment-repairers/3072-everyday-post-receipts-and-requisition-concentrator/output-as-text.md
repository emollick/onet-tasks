# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## parts\_log.xlsx

[Open the file](output/parts_log.xlsx) · Excel workbook, 35 KB

**Sheet: Buying rules**

| Buying and receiving rules |   |   |
|---|---|---|
| Melissa Smith, revised January 5, 2026 |   |   |
| No. | Rule | What to do |
| 1 | Look-up | Look every part up in the maker's parts list by model and serial. Use the current number. If the list says a part needs another part with it, that part goes on the ticket too. |
| 2 | Filter set | "Filter set: Yes" on a bench sheet means cabinet, intake and final filters, in the quantity the parts list gives for that model. |
| 3 | Shop supplies | Clamps, tubing, leak detector and cleaner are never charged to a ticket. They restock by Min and Max like everything else. |
| 4 | Where parts come from | Work the tickets in number order. Use the shelf first, then any open PO balance that is not promised to another ticket, and only then requisition. Pull from the part's own stock number. Do not rob another number's bin. |
| 5 | Ticket Parts | One line per part per ticket. Shelf parts are Reserved and go in the Reserved count on Stock. Parts covered by an open PO are On order, with the PO number as source. Parts on a new requisition are Requisitioned, with the requisition number as source. When a part comes in for a waiting ticket, … |
| 6 | Parts limit | If a ticket's parts come to more than the limit on the bench sheet, do not reserve or order anything for it. List its parts with status HOLD and put the ticket total in Notes. I call the customer. Price parts at Last cost on Stock, or the new price if the part is being bought. |
| 7 | Restock | After the tickets are covered, work out each number's position: on hand, less reserved, plus open PO balance not promised to a ticket. If that is below Min, order up to Max. At Min, leave it. Round up to whole packs. Where Min and Max are 0, we buy only for tickets. |
| 8 | Maker only | Buy these from the unit's maker only: sieve beds, compressors, rebuild kits, control valves and their gasket sets, valve coils, PE valves, relief valves, control boards and harnesses, oxygen sensors. If the maker is back-ordered, order it anyway. |
| 9 | Everything else | Lowest price per piece from any vendor on the Vendors tab that shows it in stock. |
| 10 | Receiving | One line on Receiving for each packing slip line. Accept only what we can use. Short, wrong or damaged pieces do not go on the shelf. They stay open on the PO, the vendor owes us those, and we do not reorder them. Say what happened in Remarks. A superseding number goes in under the new number. |
| 11 | Requisitions | One per vendor on our form. Take the next free LC numbers in order, vendors alphabetical. The number becomes the PO number when I sign. Quantity and price in the vendor's units. In the For column put the ticket number or Stock. Freight per the Vendors tab. No sales tax, resale certificate on file. |
| 12 | PO Lines | Enter every new requisition line on PO Lines in pieces, not packs, with status Req. |

**Sheet: Stock**

| Stock, updated through Thursday, January 22, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Stock no. | Description | Fits | Bin | On hand | Reserved | Available | Min | Max | Last cost, each | Last vendor | Notes |
| 710101 | Cabinet half, front, Meridian 5 | M5 | F-1 | 1 | 0 | 1 | 0 | 0 | 38.4 | Halvorsen |   |
| 710102 | Cabinet half, front, Meridian 10 | M10 | F-1 | 0 | 0 | 0 | 0 | 0 | 46.1 | Halvorsen |   |
| 710105 | Cabinet half, rear, Meridian 5 | M5 | F-1 | 2 | 0 | 2 | 0 | 0 | 33.75 | Halvorsen |   |
| 710106 | Cabinet half, rear, Meridian 10 | M10 | F-2 | 0 | 0 | 0 | 0 | 0 | 41.2 | Halvorsen |   |
| 710110 | Filter, cabinet, foam | M5, M10 | A-1 | 26 | 18 | 8 | 12 | 40 | 1.18 | Gulf Plains |   |
| 710120 | Caster, 2 in., swivel | M5, M10 | A-4 | 12 | 0 | 12 | 6 | 12 | 2.35 | Gulf Plains |   |
| 710121 | Caster, 2 in., swivel, locking | M10 | A-4 | 2 | 1 | 1 | 2 | 4 | 4.1 | Halvorsen |   |
| 710130 | Power cord, 115 V, 16/3, 8 ft | M5 | B-1 | 3 | 0 | 3 | 2 | 4 | 6.75 | Gulf Plains |   |
| 710131 | Power cord, 115 V, 14/3, 8 ft | M10 | B-1 | 2 | 0 | 2 | 1 | 2 | 9.4 | Gulf Plains |   |
| 710140 | Handle, pull | M5, M10 | F-3 | 1 | 0 | 1 | 0 | 0 | 5.15 | Halvorsen |   |
| 710145 | Strap, humidifier bottle | M5, M10 | A-5 | 6 | 0 | 6 | 4 | 10 | 1.1 | Halvorsen |   |
| 710150 | Outlet fitting, oxygen, 9/16-18 | M5, M10 | A-5 | 5 | 0 | 5 | 3 | 6 | 3.7 | Gulf Plains |   |
| 710201 | Switch, rocker, lighted, I/O | M5, M10 | B-2 | 3 | 0 | 3 | 2 | 4 | 3.6 | Gulf Plains |   |
| 710205 | Circuit breaker, push to reset, 5 A | M5 | B-2 | 1 | 1 | 0 | 1 | 2 | 5.2 | Gulf Plains |   |
| 710206 | Circuit breaker, push to reset, 10 A | M10 | B-2 | 1 | 0 | 1 | 1 | 2 | 5.95 | Gulf Plains |   |
| 710210 | Hour meter, 115 V | M5, M10 | B-3 | 1 | 0 | 1 | 1 | 2 | 14.1 | Gulf Plains |   |
| 710220 | Flowmeter, 0-5 L/min | M5 | B-3 | 2 | 0 | 2 | 1 | 2 | 14.95 | Gulf Plains |   |
| 710221 | Flowmeter, 0-10 L/min | M10 | B-3 | 0 | 0 | 0 | 1 | 1 | 19.5 | Gulf Plains |   |
| 710230 | Control board with oxygen sensor | M5, M10 | C-1 | 0 | 0 | 0 | 0 | 0 | 72 | Halvorsen | Obsolete, see parts list |
| 710232 | Control board with oxygen sensor | M5, M10 | C-1 | 1 | 1 | 0 | 1 | 1 | 74.5 | Halvorsen |   |
| 710235 | Harness, adapter, control board | M5, M10 | C-1 | 0 | 0 | 0 | 0 | 0 | 9.8 | Halvorsen |   |
| 710240 | Alarm buzzer | M5, M10 | B-2 | 2 | 0 | 2 | 1 | 3 | 3.95 | Halvorsen |   |
| 710250 | Capacitor, run, 25 uF, 370 V | M5 | B-4 | 3 | 1 | 2 | 2 | 3 | 6.9 | Gulf Plains |   |
| 710251 | Capacitor, run, 40 uF, 370 V | M10 | B-4 | 2 | 0 | 2 | 1 | 2 | 9.2 | Gulf Plains |   |
| 710260 | Transformer, control | M5, M10 | B-4 | 1 | 0 | 1 | 0 | 0 | 17.8 | Halvorsen |   |
| 710301 | Compressor assembly, 115 V 60 Hz | M5 | D-1 | 1 | 0 | 1 | 1 | 1 | 148 | Halvorsen |   |
| 710305 | Compressor assembly, twin head, 115 V 60 Hz | M10 | D-1 | 1 | 1 | 0 | 0 | 0 | 264 | Halvorsen |   |
| 710310 | Rebuild kit, compressor, Meridian 5 | M5 | D-2 | 3 | 0 | 3 | 2 | 4 | 34.5 | Halvorsen |   |
| 710311 | Rebuild kit, compressor, Meridian 10 | M10 | D-2 | 2 | 2 | 0 | 2 | 2 | 37.8 | Halvorsen |   |
| 710320 | Mount, compressor, vibration | M5, M10 | A-6 | 12 | 0 | 12 | 8 | 16 | 1.7 | Gulf Plains |   |
| 710330 | Filter, intake, HEPA, Meridian 5 | M5 | A-2 | 30 | 8 | 22 | 12 | 30 | 3.2 | Gulf Plains |   |
| 710331 | Filter, intake, HEPA, Meridian 10 | M10 | A-2 | 5 | 5 | 0 | 3 | 8 | 5.3 | Gulf Plains |   |
| 710335 | Resonator, intake | M5, M10 | D-3 | 1 | 0 | 1 | 0 | 0 | 7.25 | Halvorsen |   |
| 710340 | Fan, cooling, 115 V | M5, M10 | D-3 | 1 | 1 | 0 | 1 | 1 | 17.25 | Gulf Plains |   |
| 710345 | Heat exchanger coil | M5, M10 | D-3 | 1 | 0 | 1 | 0 | 0 | 19.9 | Halvorsen |   |
| 710350 | Relief valve, compressor, 45 psi | M5, M10 | D-4 | 2 | 1 | 1 | 1 | 2 | 8.75 | Halvorsen |   |
| 710401 | Sieve bed, Meridian 5 | M5 | E-1 | 10 | 4 | 6 | 4 | 8 | 58.5 | Halvorsen |   |
| 710402 | Sieve bed, Meridian 10 | M10 | E-1 | 0 | 0 | 0 | 0 | 0 | 94 | Halvorsen |   |
| 710410 | Control valve, 4-way, two-coil | M5 | E-2 | 0 | 0 | 0 | 0 | 0 | 71 | Halvorsen |   |
| 710412 | Control valve, 4-way, manifold type | M5 | E-2 | 1 | 1 | 0 | 1 | 1 | 66.4 | Halvorsen |   |
| 710414 | Control valve, 4-way, Meridian 10 | M10 | E-2 | 1 | 0 | 1 | 1 | 1 | 88.6 | Halvorsen |   |
| 710416 | Gasket set, control valve | M5, M10 | E-2 | 3 | 3 | 0 | 2 | 5 | 4.9 | Halvorsen |   |
| 710420 | Product tank | M5, M10 | E-3 | 1 | 0 | 1 | 0 | 0 | 28.3 | Halvorsen |   |
| 710425 | Check valve, product | M5, M10 | A-7 | 6 | 0 | 6 | 4 | 10 | 2.95 | Gulf Plains |   |
| 710430 | Pressure equalization (PE) valve | M5, M10 | E-2 | 0 | 0 | 0 | 0 | 0 | 24.6 | Halvorsen |   |
| 710435 | Regulator, product pressure | M5, M10 | E-3 | 1 | 0 | 1 | 1 | 2 | 15.7 | Halvorsen |   |
| 710438 | Muffler, exhaust | M5, M10 | E-4 | 1 | 0 | 1 | 0 | 0 | 5.6 | Halvorsen | Use up, then 710440 |
| 710440 | Muffler, exhaust | M5, M10 | E-4 | 3 | 0 | 3 | 2 | 4 | 5.6 | Halvorsen |   |
| 710450 | Filter, final, bacteria | M5, M10 | A-3 | 24 | 13 | 11 | 12 | 20 | 2.85 | Gulf Plains |   |
| 710460 | Tubing kit, Meridian 5 | M5 | E-5 | 1 | 0 | 1 | 1 | 2 | 16.4 | Halvorsen |   |
| 710461 | Tubing kit, Meridian 10 | M10 | E-5 | 1 | 0 | 1 | 0 | 0 | 19.2 | Halvorsen |   |
| 710470 | Clamp, one-ear, bag of 25 | M5, M10 | A-8 | 1 | 0 | 1 | 2 | 4 | 7.75 | Gulf Plains |   |
| 525-101 | Cabinet, front | CV-525 | F-4 | 0 | 0 | 0 | 0 | 0 | 36 | Corvane |   |
| 525-102 | Cabinet, rear | CV-525 | F-4 | 1 | 0 | 1 | 0 | 0 | 31.5 | Corvane |   |
| 525-104 | Filter, cabinet, mesh | CV-525 | A-1 | 9 | 5 | 4 | 5 | 15 | 1.45 | Gulf Plains |   |
| 525-106 | Caster, 2 in. | CV-525 | A-4 | 6 | 0 | 6 | 4 | 8 | 2.6 | Gulf Plains |   |
| 525-108 | Power cord, 115 V, 16/3, 8 ft | CV-525 | B-1 | 1 | 1 | 0 | 1 | 2 | 6.75 | Gulf Plains |   |
| 525-110 | Elbow, humidifier | CV-525 | A-5 | 3 | 0 | 3 | 2 | 4 | 2.8 | Corvane |   |

… (28 more rows in the original file)

**Sheet: PO Lines**

| PO lines. Quantities in pieces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PO | Line | PO date | Vendor | Vendor no. | Stock no. | Description | Qty ordered | Unit cost, each | Extended | Qty received | Balance | Due | Status | Notes |
| LC-1183 | 1 | 2025-12-18 | Gulf Plains | GP-2101 | 710110 | Filter, cabinet, foam | 40 | 1.18 | 47.2 | 40 | 0 | 2025-12-24 | Closed |   |
| LC-1183 | 2 | 2025-12-18 | Gulf Plains | GP-2211 | 710331 | Filter, intake, HEPA, Meridian 10 | 5 | 5.3 | 26.5 | 5 | 0 | 2025-12-24 | Closed |   |
| LC-1183 | 3 | 2025-12-18 | Gulf Plains | GP-2214 | 525-307 | Filter, intake, HEPA | 10 | 3.4 | 34 | 10 | 0 | 2025-12-24 | Closed |   |
| LC-1183 | 4 | 2025-12-18 | Gulf Plains | GP-3201 | 710130 | Power cord, 115 V, 16/3, 8 ft | 3 | 6.75 | 20.25 | 3 | 0 | 2025-12-24 | Closed |   |
| LC-1184 | 1 | 2025-12-19 | Corvane | 525-304 | 525-304 | Rebuild kit for 525-302 | 2 | 33.5 | 67 | 2 | 0 | 2025-12-29 | Closed |   |
| LC-1184 | 2 | 2025-12-19 | Corvane | 525-211 | 525-211 | Oxygen sensor module | 1 | 48 | 48 | 1 | 0 | 2025-12-29 | Closed |   |
| LC-1185 | 1 | 2025-12-30 | Halvorsen | 710305 | 710305 | Compressor assembly, twin head, 115 V 60 Hz | 1 | 264 | 264 | 1 | 0 | 2026-01-20 | Closed | Back-ordered at Halvorsen. Promised to 26-0018. Received 1/20/2026 |
| LC-1185 | 2 | 2025-12-30 | Halvorsen | 710310 | 710310 | Rebuild kit, compressor, Meridian 5 | 2 | 34.5 | 69 | 2 | 0 | 2026-01-07 | Closed |   |
| LC-1185 | 3 | 2025-12-30 | Halvorsen | 710414 | 710414 | Control valve, 4-way, Meridian 10 | 1 | 88.6 | 88.6 | 1 | 0 | 2026-01-07 | Closed |   |
| LC-1186 | 1 | 2026-01-07 | Gulf Plains | GP-2104 | 525-104 | Filter, cabinet, mesh | 10 | 1.45 | 14.5 | 10 | 0 | 2026-01-13 | Closed |   |
| LC-1186 | 2 | 2026-01-07 | Gulf Plains | GP-2303 | 525-413 | Filter, final, bacteria | 10 | 2.95 | 29.5 | 10 | 0 | 2026-01-13 | Closed |   |
| LC-1186 | 3 | 2026-01-07 | Gulf Plains | GP-3410 | 710201 | Switch, rocker, lighted, I/O | 2 | 3.6 | 7.2 | 2 | 0 | 2026-01-13 | Closed |   |
| LC-1187 | 1 | 2026-01-14 | Halvorsen | 710401 | 710401 | Sieve bed, Meridian 5 | 8 | 58.5 | 468 | 8 | 0 | 2026-01-21 | Closed |   |
| LC-1187 | 2 | 2026-01-14 | Halvorsen | 710412 | 710412 | Control valve, 4-way, manifold type | 2 | 66.4 | 132.8 | 1 | 1 | 2026-01-21 | Back-ordered | 1 back-ordered, ships 2/4/2026. Promised to 26-0038 |
| LC-1187 | 3 | 2026-01-14 | Halvorsen | 710438 | 710438 | Muffler, exhaust | 3 | 5.6 | 16.8 | 3 | 0 | 2026-01-21 | Closed | Received as 710440, which replaces 710438 |
| LC-1187 | 4 | 2026-01-14 | Halvorsen | 710311 | 710311 | Rebuild kit, compressor, Meridian 10 | 2 | 37.8 | 75.6 | 2 | 0 | 2026-01-21 | Closed |   |
| LC-1187 | 5 | 2026-01-14 | Halvorsen | 710350 | 710350 | Relief valve, compressor, 45 psi | 2 | 8.75 | 17.5 | 2 | 0 | 2026-01-21 | Closed |   |
| LC-1188 | 1 | 2026-01-15 | Gulf Plains | GP-2210 | 710330 | Filter, intake, HEPA, Meridian 5 | 20 | 3.2 | 64 | 18 | 2 | 2026-01-21 | Open | 2 short, vendor owes 2. Not promised |
| LC-1188 | 2 | 2026-01-15 | Gulf Plains | GP-2301 | 710450 | Filter, final, bacteria | 10 | 2.85 | 28.5 | 10 | 0 | 2026-01-21 | Closed |   |
| LC-1188 | 3 | 2026-01-15 | Gulf Plains | GP-3502 | 710221 | Flowmeter, 0-10 L/min | 2 | 19.5 | 39 | 0 | 2 | 2026-01-21 | Open | Wrong part, vendor owes 2. Promised: 1 to 26-0025, 1 to 26-0037 |
| LC-1188 | 4 | 2026-01-15 | Gulf Plains | GP-3301 | 710250 | Capacitor, run, 25 uF, 370 V | 3 | 6.9 | 20.7 | 3 | 0 | 2026-01-21 | Closed |   |
| LC-1188 | 5 | 2026-01-15 | Gulf Plains | GP-3105 | 710120 | Caster, 2 in., swivel | 8 | 2.35 | 18.8 | 8 | 0 | 2026-01-21 | Closed |   |
| LC-1189 | 1 | 2026-01-15 | Corvane | 525-401 | 525-401 | Sieve bed set | 2 | 104 | 208 | 1 | 1 | 2026-01-22 | Open | 1 set damaged, vendor owes 1 set. Not promised |
| LC-1189 | 2 | 2026-01-15 | Corvane | 525-303 | 525-303 | Rebuild kit for 525-301 | 2 | 31 | 62 | 2 | 0 | 2026-01-22 | Closed |   |
| LC-1189 | 3 | 2026-01-15 | Corvane | 525-209 | 525-209 | Control board | 1 | 66 | 66 | 1 | 0 | 2026-01-22 | Closed |   |
| LC-1190 | 1 | 2026-01-22 | Corvane | 525-205 | 525-205 | Hour meter | 1 | 13.6 | 13.6 | 0 | 1 |   | Req | For 26-0043 |
| LC-1190 | 2 | 2026-01-22 | Corvane | 525-302 | 525-302 | Compressor, 115 V | 1 | 152 | 152 | 0 | 1 |   | Req | For 26-0040 |
| LC-1190 | 3 | 2026-01-22 | Corvane | 525-405 | 525-405 | Coil, solenoid, V1 to V4 | 1 | 11.3 | 11.3 | 0 | 1 |   | Req | For 26-0036 |
| LC-1191 | 1 | 2026-01-22 | Gulf Plains | GP-2101 | 710110 | Filter, cabinet, foam | 40 | 1.18 | 47.2 | 0 | 40 |   | Req | Stock. 4 packs of 10 |
| LC-1191 | 2 | 2026-01-22 | Gulf Plains | GP-2104 | 525-104 | Filter, cabinet, mesh | 20 | 1.45 | 29 | 0 | 20 |   | Req | Stock. 2 packs of 10 |
| LC-1191 | 3 | 2026-01-22 | Gulf Plains | GP-2211 | 710331 | Filter, intake, HEPA, Meridian 10 | 10 | 5.3 | 53 | 0 | 10 |   | Req | Stock. 2 packs of 5 |
| LC-1191 | 4 | 2026-01-22 | Gulf Plains | GP-2301 | 710450 | Filter, final, bacteria | 10 | 2.85 | 28.5 | 0 | 10 |   | Req | Stock. 1 pack of 10 |
| LC-1191 | 5 | 2026-01-22 | Gulf Plains | GP-2303 | 525-413 | Filter, final, bacteria | 20 | 2.95 | 59 | 0 | 20 |   | Req | Stock. 2 packs of 10 |
| LC-1191 | 6 | 2026-01-22 | Gulf Plains | GP-3201 | 525-108 | Power cord, 115 V, 16/3, 8 ft | 2 | 6.75 | 13.5 | 0 | 2 |   | Req | Stock |
| LC-1191 | 7 | 2026-01-22 | Gulf Plains | GP-3412 | 525-201 | Switch, power, rocker | 1 | 3.85 | 3.85 | 0 | 1 |   | Req | For 26-0043 |
| LC-1191 | 8 | 2026-01-22 | Gulf Plains | GP-3502 | 710221 | Flowmeter, 0-10 L/min | 1 | 19.5 | 19.5 | 0 | 1 |   | Req | Stock |
| LC-1191 | 9 | 2026-01-22 | Gulf Plains | GP-3601 | 710340 | Fan, cooling, 115 V | 1 | 17.25 | 17.25 | 0 | 1 |   | Req | Stock |
| LC-1191 | 10 | 2026-01-22 | Gulf Plains | GP-3702 | 525-305 | Mount, compressor, rubber | 8 | 1.8 | 14.4 | 0 | 8 |   | Req | Stock. 2 packs of 4 |
| LC-1191 | 11 | 2026-01-22 | Gulf Plains | GP-3901 | 710470 | Clamp, one-ear, bag of 25 | 3 | 7.75 | 23.25 | 0 | 3 |   | Req | Stock |
| LC-1192 | 1 | 2026-01-22 | Halvorsen | 710121 | 710121 | Caster, 2 in., swivel, locking | 3 | 4.1 | 12.3 | 0 | 3 |   | Req | Stock |
| LC-1192 | 2 | 2026-01-22 | Halvorsen | 710205 | 710205 | Circuit breaker, push to reset, 5 A | 2 | 6.8 | 13.6 | 0 | 2 |   | Req | Stock |
| LC-1192 | 3 | 2026-01-22 | Halvorsen | 710232 | 710232 | Control board with oxygen sensor | 1 | 74.5 | 74.5 | 0 | 1 |   | Req | Stock |
| LC-1192 | 4 | 2026-01-22 | Halvorsen | 710235 | 710235 | Harness, adapter, control board | 1 | 9.8 | 9.8 | 0 | 1 |   | Req | For 26-0035 |
| LC-1192 | 5 | 2026-01-22 | Halvorsen | 710311 | 710311 | Rebuild kit, compressor, Meridian 10 | 2 | 37.8 | 75.6 | 0 | 2 |   | Req | Stock |
| LC-1192 | 6 | 2026-01-22 | Halvorsen | 710402 | 710402 | Sieve bed, Meridian 10 | 2 | 94 | 188 | 0 | 2 |   | Req | For 26-0042 |
| LC-1192 | 7 | 2026-01-22 | Halvorsen | 710410 | 710410 | Control valve, 4-way, two-coil | 1 | 71 | 71 | 0 | 1 |   | Req | For 26-0031 |
| LC-1192 | 8 | 2026-01-22 | Halvorsen | 710412 | 710412 | Control valve, 4-way, manifold type | 1 | 66.4 | 66.4 | 0 | 1 |   | Req | Stock. Maker back-ordered, ships 2/4/2026 |
| LC-1192 | 9 | 2026-01-22 | Halvorsen | 710416 | 710416 | Gasket set, control valve | 5 | 4.9 | 24.5 | 0 | 5 |   | Req | Stock |
| LC-1192 | 10 | 2026-01-22 | Halvorsen | 710430 | 710430 | Pressure equalization (PE) valve | 1 | 24.6 | 24.6 | 0 | 1 |   | Req | For 26-0042 |

**Sheet: Receiving**

| Receiving. Quantities in pieces |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Date received | PO | PO line | Vendor | Packing slip | Stock no. | Description | Qty on slip | Qty accepted | Bin | Received by | Remarks |
| 2025-12-23 | LC-1183 | 1 | Gulf Plains | 554-19862 | 710110 | Filter, cabinet, foam | 40 | 40 | A-1 | OF |   |
| 2025-12-23 | LC-1183 | 2 | Gulf Plains | 554-19862 | 710331 | Filter, intake, HEPA, Meridian 10 | 5 | 5 | A-2 | OF |   |
| 2025-12-23 | LC-1183 | 3 | Gulf Plains | 554-19862 | 525-307 | Filter, intake, HEPA | 10 | 10 | A-2 | OF |   |
| 2025-12-23 | LC-1183 | 4 | Gulf Plains | 554-19862 | 710130 | Power cord, 115 V, 16/3, 8 ft | 3 | 3 | B-1 | OF |   |
| 2025-12-29 | LC-1184 | 1 | Corvane | C-59871 | 525-304 | Rebuild kit for 525-302 | 2 | 2 | D-6 | OF |   |
| 2025-12-29 | LC-1184 | 2 | Corvane | C-59871 | 525-211 | Oxygen sensor module | 1 | 1 | C-2 | OF |   |
| 2026-01-07 | LC-1185 | 1 | Halvorsen | PS 8838716 | 710305 | Compressor assembly, twin head, 115 V 60 Hz | 0 | 0 | D-1 | OF | Back-ordered, ship date to follow |
| 2026-01-07 | LC-1185 | 2 | Halvorsen | PS 8838716 | 710310 | Rebuild kit, compressor, Meridian 5 | 2 | 2 | D-2 | OF |   |
| 2026-01-07 | LC-1185 | 3 | Halvorsen | PS 8838716 | 710414 | Control valve, 4-way, Meridian 10 | 1 | 1 | E-2 | OF |   |
| 2026-01-13 | LC-1186 | 1 | Gulf Plains | 554-20544 | 525-104 | Filter, cabinet, mesh | 10 | 10 | A-1 | OF |   |
| 2026-01-13 | LC-1186 | 2 | Gulf Plains | 554-20544 | 525-413 | Filter, final, bacteria | 10 | 10 | A-3 | OF | Outer carton wet, filters dry and bagged |
| 2026-01-13 | LC-1186 | 3 | Gulf Plains | 554-20544 | 710201 | Switch, rocker, lighted, I/O | 2 | 2 | B-2 | OF |   |
| 2026-01-20 | LC-1185 | 1 | Halvorsen | PS 8840955 | 710305 | Compressor assembly, twin head, 115 V 60 Hz | 1 | 1 | D-1 | OF | Back-order release, completes LC-1185. |
| 2026-01-21 | LC-1187 | 1 | Halvorsen | PS 8841207 | 710401 | Sieve bed, Meridian 5 | 8 | 8 | E-1 | OF |   |
| 2026-01-21 | LC-1187 | 2 | Halvorsen | PS 8841207 | 710412 | Control valve, 4-way, manifold type | 1 | 1 | E-2 | OF | Line 2: ordered 2, shipped 1, back-ordered 1. The 1 received is good. Slip says the other ships 2/4/2026. Vendor owes 1. |
| 2026-01-21 | LC-1187 | 3 | Halvorsen | PS 8841207 | 710440 | Muffler, exhaust | 3 | 3 | E-4 | OF | Line 3: ordered as 710438. Superseded, 710440 shipped. All 3 good, binned as 710440. Nothing owed. |
| 2026-01-21 | LC-1187 | 4 | Halvorsen | PS 8841207 | 710311 | Rebuild kit, compressor, Meridian 10 | 2 | 2 | D-2 | OF |   |
| 2026-01-21 | LC-1187 | 5 | Halvorsen | PS 8841207 | 710350 | Relief valve, compressor, 45 psi | 2 | 2 | D-4 | OF |   |
| 2026-01-21 | LC-1188 | 1 | Gulf Plains | 554-20917 | 710330 | Filter, intake, HEPA, Meridian 5 | 20 | 18 | A-2 | OF | Line 1, GP-2210: SHORT 2 filters. Slip says 2 packs of 10 (20). One pack was open with only 8 in it. 18 accepted. Vendor owes 2. Report by 1/31/2026 (10-day limit on slip). |
| 2026-01-21 | LC-1188 | 2 | Gulf Plains | 554-20917 | 710450 | Filter, final, bacteria | 10 | 10 | A-3 | OF |   |
| 2026-01-21 | LC-1188 | 3 | Gulf Plains | 554-20917 | 710221 | Flowmeter, 0-10 L/min | 2 | 0 | Return | OF | Line 3, GP-3502: WRONG PART, 2 flowmeters. Both boxes say 0-10 L/min but the meters inside are 0-5. None accepted, both on the return shelf. Vendor owes 2 of the 0-10. |
| 2026-01-21 | LC-1188 | 4 | Gulf Plains | 554-20917 | 710250 | Capacitor, run, 25 uF, 370 V | 3 | 3 | B-4 | OF |   |
| 2026-01-21 | LC-1188 | 5 | Gulf Plains | 554-20917 | 710120 | Caster, 2 in., swivel | 8 | 8 | A-4 | OF |   |
| 2026-01-22 | LC-1189 | 1 | Corvane | C-60233 | 525-401 | Sieve bed set | 2 | 1 | E-6 | OF | Line 1: DAMAGED, 1 sieve bed set of 2. Carton crushed on one corner, one bed has the top fitting broken off. Bad set on the return shelf, photos taken. Other set good, 1 accepted. Vendor owes 1 set. |
| 2026-01-22 | LC-1189 | 2 | Corvane | C-60233 | 525-303 | Rebuild kit for 525-301 | 2 | 2 | D-6 | OF |   |
| 2026-01-22 | LC-1189 | 3 | Corvane | C-60233 | 525-209 | Control board | 1 | 1 | C-2 | OF |   |

**Sheet: Ticket Parts**

| Parts by ticket |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ticket | Entered | Stock no. | Description | Qty | Unit cost | Extended | Source | Status | Notes |
| 26-0012 | 2026-01-06 | 710310 | Rebuild kit, compressor, Meridian 5 | 1 | 34.5 | 34.5 | Stock | Used |   |
| 26-0012 | 2026-01-06 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0012 | 2026-01-06 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0012 | 2026-01-06 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0013 | 2026-01-06 | 525-305 | Mount, compressor, rubber | 4 | 1.8 | 7.2 | Stock | Used |   |
| 26-0013 | 2026-01-06 | 525-104 | Filter, cabinet, mesh | 1 | 1.45 | 1.45 | Stock | Used |   |
| 26-0013 | 2026-01-06 | 525-307 | Filter, intake, HEPA | 1 | 3.4 | 3.4 | Stock | Used |   |
| 26-0013 | 2026-01-06 | 525-413 | Filter, final, bacteria | 1 | 2.95 | 2.95 | Stock | Used |   |
| 26-0014 | 2026-01-07 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0014 | 2026-01-07 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0014 | 2026-01-07 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0015 | 2026-01-07 | 710401 | Sieve bed, Meridian 5 | 2 | 58.5 | 117 | Stock | Used |   |
| 26-0015 | 2026-01-07 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0015 | 2026-01-07 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0015 | 2026-01-07 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0016 | 2026-01-08 | 710250 | Capacitor, run, 25 uF, 370 V | 1 | 6.9 | 6.9 | Stock | Used |   |
| 26-0016 | 2026-01-08 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0016 | 2026-01-08 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0016 | 2026-01-08 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0017 | 2026-01-08 | 525-207 | Flowmeter, 0-5 L/min | 1 | 15.4 | 15.4 | Stock | Used |   |
| 26-0017 | 2026-01-08 | 525-104 | Filter, cabinet, mesh | 1 | 1.45 | 1.45 | Stock | Used |   |
| 26-0017 | 2026-01-08 | 525-307 | Filter, intake, HEPA | 1 | 3.4 | 3.4 | Stock | Used |   |
| 26-0017 | 2026-01-08 | 525-413 | Filter, final, bacteria | 1 | 2.95 | 2.95 | Stock | Used |   |
| 26-0018 | 2026-01-09 | 710305 | Compressor assembly, twin head, 115 V 60 Hz | 1 | 264 | 264 | LC-1185 | Reserved | Received 1/20/2026 |
| 26-0018 | 2026-01-09 | 710110 | Filter, cabinet, foam | 2 | 1.18 | 2.36 | Stock | Reserved |   |
| 26-0018 | 2026-01-09 | 710331 | Filter, intake, HEPA, Meridian 10 | 1 | 5.3 | 5.3 | Stock | Reserved |   |
| 26-0018 | 2026-01-09 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Reserved |   |
| 26-0019 | 2026-01-09 | 710201 | Switch, rocker, lighted, I/O | 1 | 3.6 | 3.6 | Stock | Used |   |
| 26-0019 | 2026-01-09 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0019 | 2026-01-09 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0019 | 2026-01-09 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0020 | 2026-01-12 | 710120 | Caster, 2 in., swivel | 2 | 2.35 | 4.7 | Stock | Used |   |
| 26-0020 | 2026-01-12 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0020 | 2026-01-12 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0020 | 2026-01-12 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0021 | 2026-01-12 | 525-104 | Filter, cabinet, mesh | 1 | 1.45 | 1.45 | Stock | Used |   |
| 26-0021 | 2026-01-12 | 525-307 | Filter, intake, HEPA | 1 | 3.4 | 3.4 | Stock | Used |   |
| 26-0021 | 2026-01-12 | 525-413 | Filter, final, bacteria | 1 | 2.95 | 2.95 | Stock | Used |   |
| 26-0022 | 2026-01-13 | 525-401 | Sieve bed set | 1 | 104 | 104 | LC-1189 | Reserved | Received 1/22/2026 |
| 26-0022 | 2026-01-13 | 525-104 | Filter, cabinet, mesh | 1 | 1.45 | 1.45 | Stock | Reserved |   |
| 26-0022 | 2026-01-13 | 525-307 | Filter, intake, HEPA | 1 | 3.4 | 3.4 | Stock | Reserved |   |
| 26-0022 | 2026-01-13 | 525-413 | Filter, final, bacteria | 1 | 2.95 | 2.95 | Stock | Reserved |   |
| 26-0023 | 2026-01-13 | 710350 | Relief valve, compressor, 45 psi | 1 | 8.75 | 8.75 | Stock | Used |   |
| 26-0023 | 2026-01-13 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0023 | 2026-01-13 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0023 | 2026-01-13 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |
| 26-0024 | 2026-01-13 | 710401 | Sieve bed, Meridian 5 | 2 | 58.5 | 117 | LC-1187 | Reserved | Received 1/21/2026 |
| 26-0024 | 2026-01-13 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Reserved |   |
| 26-0024 | 2026-01-13 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Reserved |   |
| 26-0024 | 2026-01-13 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Reserved |   |
| 26-0025 | 2026-01-14 | 710221 | Flowmeter, 0-10 L/min | 1 | 19.5 | 19.5 | LC-1188 | On order | Wrong meters came 1/21/2026. Still owed on LC-1188 |
| 26-0025 | 2026-01-14 | 710110 | Filter, cabinet, foam | 2 | 1.18 | 2.36 | Stock | Reserved |   |
| 26-0025 | 2026-01-14 | 710331 | Filter, intake, HEPA, Meridian 10 | 1 | 5.3 | 5.3 | Stock | Reserved |   |
| 26-0025 | 2026-01-14 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Reserved |   |
| 26-0026 | 2026-01-14 | 710438 | Muffler, exhaust | 1 | 5.6 | 5.6 | Stock | Used |   |
| 26-0026 | 2026-01-14 | 710110 | Filter, cabinet, foam | 1 | 1.18 | 1.18 | Stock | Used |   |
| 26-0026 | 2026-01-14 | 710330 | Filter, intake, HEPA, Meridian 5 | 1 | 3.2 | 3.2 | Stock | Used |   |
| 26-0026 | 2026-01-14 | 710450 | Filter, final, bacteria | 1 | 2.85 | 2.85 | Stock | Used |   |

… (79 more rows in the original file)

**Sheet: Vendors**

| Approved vendors |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Vendor | Full name | Address | Orders to | Our account | Minimum order | Freight | Ship via | Terms |
| Corvane | Corvane Medical | 1410 N. Mingo Court, Tulsa, OK 74116 | parts@corvanemedical.com | D-3381 | \$100.00 | \$16.00 flat | UPS Ground | Net 30 |
| Gulf Plains | Gulf Plains Biomedical Supply | 5590 Almeda Cutoff, Houston, TX 77048 | orders@gulfplainsbiomed.com | 20417 | None | \$12.95 flat, free at \$200.00 and over | FedEx Ground | Net 30 |
| Halvorsen | Halvorsen Respiratory Products | 2200 Foundry Road, Wichita, KS 67209 | dealerparts@halvorsenresp.com | HD-70562 | \$50.00 | \$18.50 flat, free at \$750.00 and over | UPS Ground | Net 30 |

## requisitions\_2026-01-22.xlsx

[Open the file](output/requisitions_2026-01-22.xlsx) · Excel workbook, 12 KB

**Sheet: Corvane**

| Leon Creek Concentrator Service |   |   |   |   |   |   |   | Parts requisition |
|---|---|---|---|---|---|---|---|---|
| 8714 Bandera Trace, Suite 106, San Antonio, TX 78250 |   |   |   |   |   |   |   |   |
| Vendor |   | Corvane Medical |   |   |   | Requisition no. | LC-1190 |   |
| Address |   | 1410 N. Mingo Court, Tulsa, OK 74116 |   |   |   | Date | 2026-01-22 |   |
| Orders to |   | parts@corvanemedical.com |   |   |   | Our account | D-3381 |   |
| Ship via |   | UPS Ground |   |   |   | Terms | Net 30 |   |
| Line | Qty | Unit | Vendor no. | Our stock no. | Description | Unit price | Extended | For |
| 1 | 1 | EA | 525-205 | 525-205 | Hour meter | 13.6 | 13.6 | 26-0043 |
| 2 | 1 | EA | 525-302 | 525-302 | Compressor, 115 V | 152 | 152 | 26-0040 |
| 3 | 1 | EA | 525-405 | 525-405 | Coil, solenoid, V1 to V4 | 11.3 | 11.3 | 26-0036 |
| 4 |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |
| Unit: EA, or PK with the pack size, such as PK/10. |   |   |   |   |   | Subtotal | 176.9 |   |
|   |   |   |   |   |   | Freight | 16 |   |
|   |   |   |   |   |   | Total | 192.9 |   |
| Requested by |   | Kai Scott |   |   |   | Date | 2026-01-22 |   |
| Approved by |   |   |   |   |   | Date |   |   |

**Sheet: Gulf Plains**

| Leon Creek Concentrator Service |   |   |   |   |   |   |   | Parts requisition |
|---|---|---|---|---|---|---|---|---|
| 8714 Bandera Trace, Suite 106, San Antonio, TX 78250 |   |   |   |   |   |   |   |   |
| Vendor |   | Gulf Plains Biomedical Supply |   |   |   | Requisition no. | LC-1191 |   |
| Address |   | 5590 Almeda Cutoff, Houston, TX 77048 |   |   |   | Date | 2026-01-22 |   |
| Orders to |   | orders@gulfplainsbiomed.com |   |   |   | Our account | 20417 |   |
| Ship via |   | FedEx Ground |   |   |   | Terms | Net 30 |   |
| Line | Qty | Unit | Vendor no. | Our stock no. | Description | Unit price | Extended | For |
| 1 | 4 | PK/10 | GP-2101 | 710110 | Filter, cabinet, foam | 11.8 | 47.2 | Stock |
| 2 | 2 | PK/10 | GP-2104 | 525-104 | Filter, cabinet, mesh | 14.5 | 29 | Stock |
| 3 | 2 | PK/5 | GP-2211 | 710331 | Filter, intake, HEPA, Meridian 10 | 26.5 | 53 | Stock |
| 4 | 1 | PK/10 | GP-2301 | 710450 | Filter, final, bacteria | 28.5 | 28.5 | Stock |
| 5 | 2 | PK/10 | GP-2303 | 525-413 | Filter, final, bacteria | 29.5 | 59 | Stock |
| 6 | 2 | EA | GP-3201 | 525-108 | Power cord, 115 V, 16/3, 8 ft | 6.75 | 13.5 | Stock |
| 7 | 1 | EA | GP-3412 | 525-201 | Switch, power, rocker | 3.85 | 3.85 | 26-0043 |
| 8 | 1 | EA | GP-3502 | 710221 | Flowmeter, 0-10 L/min | 19.5 | 19.5 | Stock |
| 9 | 1 | EA | GP-3601 | 710340 | Fan, cooling, 115 V | 17.25 | 17.25 | Stock |
| 10 | 2 | PK/4 | GP-3702 | 525-305 | Mount, compressor, rubber | 7.2 | 14.4 | Stock |
| 11 | 3 | EA | GP-3901 | 710470 | Clamp, one-ear, bag of 25 | 7.75 | 23.25 | Stock |
| 12 |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |
| Unit: EA, or PK with the pack size, such as PK/10. |   |   |   |   |   | Subtotal | 308.45 |   |
|   |   |   |   |   |   | Freight | 0 |   |
|   |   |   |   |   |   | Total | 308.45 |   |
| Requested by |   | Kai Scott |   |   |   | Date | 2026-01-22 |   |
| Approved by |   |   |   |   |   | Date |   |   |

**Sheet: Halvorsen**

| Leon Creek Concentrator Service |   |   |   |   |   |   |   | Parts requisition |
|---|---|---|---|---|---|---|---|---|
| 8714 Bandera Trace, Suite 106, San Antonio, TX 78250 |   |   |   |   |   |   |   |   |
| Vendor |   | Halvorsen Respiratory Products |   |   |   | Requisition no. | LC-1192 |   |
| Address |   | 2200 Foundry Road, Wichita, KS 67209 |   |   |   | Date | 2026-01-22 |   |
| Orders to |   | dealerparts@halvorsenresp.com |   |   |   | Our account | HD-70562 |   |
| Ship via |   | UPS Ground |   |   |   | Terms | Net 30 |   |
| Line | Qty | Unit | Vendor no. | Our stock no. | Description | Unit price | Extended | For |
| 1 | 3 | EA | 710121 | 710121 | Caster, 2 in., swivel, locking | 4.1 | 12.3 | Stock |
| 2 | 2 | EA | 710205 | 710205 | Circuit breaker, push to reset, 5 A | 6.8 | 13.6 | Stock |
| 3 | 1 | EA | 710232 | 710232 | Control board with oxygen sensor | 74.5 | 74.5 | Stock |
| 4 | 1 | EA | 710235 | 710235 | Harness, adapter, control board | 9.8 | 9.8 | 26-0035 |
| 5 | 2 | EA | 710311 | 710311 | Rebuild kit, compressor, Meridian 10 | 37.8 | 75.6 | Stock |
| 6 | 2 | EA | 710402 | 710402 | Sieve bed, Meridian 10 | 94 | 188 | 26-0042 |
| 7 | 1 | EA | 710410 | 710410 | Control valve, 4-way, two-coil | 71 | 71 | 26-0031 |
| 8 | 1 | EA | 710412 | 710412 | Control valve, 4-way, manifold type | 66.4 | 66.4 | Stock |
| 9 | 5 | EA | 710416 | 710416 | Gasket set, control valve | 4.9 | 24.5 | Stock |
| 10 | 1 | EA | 710430 | 710430 | Pressure equalization (PE) valve | 24.6 | 24.6 | 26-0042 |
| 11 |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |
| Unit: EA, or PK with the pack size, such as PK/10. |   |   |   |   |   | Subtotal | 560.3 |   |
|   |   |   |   |   |   | Freight | 18.5 |   |
|   |   |   |   |   |   | Total | 578.8 |   |
| Requested by |   | Kai Scott |   |   |   | Date | 2026-01-22 |   |
| Approved by |   |   |   |   |   | Date |   |   |
