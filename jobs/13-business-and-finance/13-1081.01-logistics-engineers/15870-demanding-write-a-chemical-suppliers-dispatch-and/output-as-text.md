# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DSP-014\_RevD\_Rules\_Replay\_Board.xlsx

[Open the file](output/DSP-014_RevD_Rules_Replay_Board.xlsx) · Excel workbook, 64 KB

**Sheet: READ\_ME**

| Tab or topic | What it is |
|---|---|
| RULES | 20 rules in the rule sheet layout from guide section 7. Key this tab. Nothing else is in it. |
| ITEM\_VALUES | COMPAT\_GRP and LQ\_FLAG for every SKU. Key this tab before the rules are switched on. |
| RULE\_NOTES | Why each rule exists, its source, and one test to run after keying. |
| RULE\_LIMITS | What the rules module cannot see, and how the SOP covers it. Also the group legend. |
| REPLAY\_SUMMARY | Totals. Counts are live formulas on the next two tabs. |
| REPLAY\_ROUTES | All 141 routes: clear or stopped, which rule, where, placards, and the lightest fix. |
| REPLAY\_DAYS | 28 days: could the drivers on shift have covered it. |
| THU\_TRUCKS | January 22: truck, driver, stop order, weights, rule result. |
| THU\_LOADS | January 22: every line by stop, with bay, and the placards after each stop. |
| THU\_RETURNS | The five return requests and when each is collected. |
| THU\_NOT\_GOING | What does not go Thursday, why, and when it goes. |
| HOW THE REPLAY WAS RUN |   |
| Method | The text in RULES was read by a small script that follows guide sections 1 to 5, and run on each route as it left. The first rule that fires is the one reported. |
| Event | Each route was run as LOAD\_CLOSE with its returns treated as planned. Leg 0 is after loading. Leg n is after stop n. |
| Left out | Rule 280 (freeze), as asked. No temperatures exist for those days. |
| DRV-03 | The driver file shows the new date of 01/09/2026. For December the replay uses the old one: expired 11/30/2025. |
| Day coverage | Trucks and loads stay as they ran. Only drivers are swapped. A driver fits if he has the license class, a current hazmat endorsement where placards are needed, and a tank endorsement at 1,000 gal or more. DRV-03 is assumed to have kept his tank endorsement in December. |
| Empty drums | 594 empty drums were picked up. The history does not say what they held. They are not counted for placards (49 CFR 173.29(c)) and not ruled. See RULE\_LIMITS. |
| ASSUMPTIONS ON THE THURSDAY BOARD |   |
| Pallets | Drums and carboys of the same SKU for different customers share a pallet position, up to UNITS\_PER\_POS. |
| Weight | Product gross weight only. Containment pallets are not in the item master. T-24 has 99 lb to spare, so it goes over the scale. |
| Departure times | Set by us. The order file gives no times. |
| Friday | Trucks and drivers on the Friday lines are a plan. Nothing was committed for 01/23 when the orders were pulled. |

**Sheet: RULES**

| SEQ | EVENT | RULE\_NAME | COND\_1 | COND\_2 | COND\_3 | COND\_4 | ACTION | CLEARED\_BY | MESSAGE\_TO\_USER |
|---|---|---|---|---|---|---|---|---|---|
| 110 | ORDER\_SAVE | Item setup not finished | HAS(COMPAT\_GRP IS BLANK) = Y |   |   |   | HOLD (Item has no compatibility group, EHS) | EHS | New item is not set up. Do not promise a date. EHS fills the item from the SDS. Then save the order again. |
| 120 | ORDER\_SAVE | Split acid from chlorine | HAS(COMPAT\_GRP = ACD) = Y | HAS(COMPAT\_GRP = CHL) = Y |   |   | SPLIT (COMPAT\_GRP = CHL) |   | Acid and a chlorine product cannot share a truck. Order split in two. Tell the customer: same date and two trucks and no charge (agreement 2.5). |
| 130 | ORDER\_SAVE | Split biocide from food | HAS(COMPAT\_GRP = TOX) = Y | HAS(COMPAT\_GRP = FOD) = Y |   |   | SPLIT (COMPAT\_GRP = TOX) |   | GX-45 carries a poison label and cannot share a truck with food. Order split in two. Tell the customer: two trucks and no charge (agreement 2.5). |
| 210 | LOAD\_CLOSE | Unknown item on load | HAS(COMPAT\_GRP IS BLANK) = Y |   |   |   | HOLD (Item has no compatibility group, NONE) | NONE | Take the item off or have EHS finish the item. Then close the load again. |
| 220 | LOAD\_CLOSE | Acid with chlorine | HAS(COMPAT\_GRP = ACD, CONT\_STAT &lt;&gt; RINSED) = Y | HAS(COMPAT\_GRP = CHL, CONT\_STAT &lt;&gt; RINSED) = Y |   |   | HOLD (Acid and chlorine product on board together, NONE) | NONE | Bulkhead does not fix this. Move one to another truck. If it is a return then pick it up after the last conflicting drop or on another day. |
| 230 | LOAD\_CLOSE | Biocide with food | HAS(COMPAT\_GRP = TOX, CONT\_STAT &lt;&gt; RINSED) = Y | HAS(COMPAT\_GRP = FOD) = Y |   |   | HOLD (Poison label on board with food, NONE) | NONE | Move the GX-45 or the food to another truck. Bulkhead and shrink wrap do not fix this. |
| 240 | LOAD\_CLOSE | Oxidizer in bay with 3 or 8 | HAS\_SAME\_BAY(HAZ\_CLASS = 5.1, LQ\_FLAG = N, CONT\_STAT &lt;&gt; RINSED ; HAZ\_CLASS IN (3, 8), LQ\_FLAG = N, CONT\_STAT &lt;&gt; RINSED) = Y |   |   |   | HOLD (Oxidizer not separated from corrosive or flammable, NONE) | NONE | Use T-24 or T-26. Oxidizer on one side of the bulkhead and class 3 and class 8 on the other. |
| 250 | LOAD\_CLOSE | Peroxide in bay with pool shock | HAS\_SAME\_BAY(COMPAT\_GRP = PER, CONT\_STAT &lt;&gt; RINSED ; COMPAT\_GRP = CHL, HAZ\_CLASS = 5.1) = Y |   |   |   | HOLD (Peroxide not separated from pool shock, NONE) | NONE | Both are oxidizers but they react. Use T-24 or T-26 with one on each side or use two trucks. |
| 260 | LOAD\_CLOSE | Non-CDL driver on CDL truck | LICENSE\_CLASS = D | GVWR\_LB &gt;= 26001 |   |   | HOLD (Driver has no CDL for this truck, NONE) | NONE | Class D drivers take T-12 or T-14 only. Change the driver or the truck. |
| 270 | LOAD\_CLOSE | Tank endorsement | GAL(CAP\_GAL &gt; 119, CONT\_STAT = FULL) &gt;= 1000 | END\_N = N |   |   | HOLD (Driver needs tank endorsement, NONE) | NONE | Full totes add up to 1000 gal or more. Product does not matter. Assign a driver with N or X or take a tote off. |
| 280 | LOAD\_CLOSE | Freeze risk on cold truck | HEATED = N | HAS(FRZ\_PT\_F &gt;= FCST\_LOW\_F, CONT\_STAT = FULL) = Y |   |   | HOLD (Product can freeze on this truck, NONE) | NONE | Move the product to a heated truck: T-14 or T-21 or T-24 or T-28. |
| 290 | LOAD\_CLOSE | Placards: tote and driver OK | HAS(HAZ\_CLASS &lt;&gt; 9, CAP\_GAL &gt; 119, CONT\_STAT &lt;&gt; RINSED) = Y | END\_H = Y | HAZMAT\_END\_EXP &gt;= ROUTE\_DATE |   | SET (FLAG\_PLACARD = Y) |   | Placards needed because of a tote. Driver is current. Write the placards for each leg on the load sheet. |
| 292 | LOAD\_CLOSE | Placards: weight and driver OK | WT(HAZ\_CLASS &lt;&gt; 9, LQ\_FLAG = N, CONT\_STAT = FULL) &gt;= 1001 | END\_H = Y | HAZMAT\_END\_EXP &gt;= ROUTE\_DATE |   | SET (FLAG\_PLACARD = Y) |   | Placards needed because hazmat adds up to 1001 lb or more. Driver is current. Write the placards for each leg on the load sheet. |
| 294 | LOAD\_CLOSE | Placards: tote and driver not OK | HAS(HAZ\_CLASS &lt;&gt; 9, CAP\_GAL &gt; 119, CONT\_STAT &lt;&gt; RINSED) = Y |   |   |   | HOLD (Placarded load and driver has no current hazmat endorsement, NONE) | NONE | A hazmat tote is on board on some leg. Residue counts. Assign a driver with a current H or X. |
| 296 | LOAD\_CLOSE | Placards: weight and driver not OK | WT(HAZ\_CLASS &lt;&gt; 9, LQ\_FLAG = N, CONT\_STAT = FULL) &gt;= 1001 |   |   |   | HOLD (Placarded load and driver has no current hazmat endorsement, NONE) | NONE | Hazmat adds up to 1001 lb or more. Assign a driver with a current H or X or move freight off. |
| 310 | PU\_CONFIRM | Return status missing | HAS(CONT\_STAT IS BLANK) = Y |   |   |   | HOLD (Return is not marked RESIDUE or RINSED, NONE) | NONE | Mark the container. RINSED only if you hold the signed certificate and the hazard labels are off. Otherwise RESIDUE. Scan again. |
| 320 | PU\_CONFIRM | Return: acid with chlorine | HAS(COMPAT\_GRP = ACD, CONT\_STAT &lt;&gt; RINSED) = Y | HAS(COMPAT\_GRP = CHL, CONT\_STAT &lt;&gt; RINSED) = Y |   |   | HOLD (Acid and chlorine product would be on board together, NONE) | NONE | Do not load it. Leave it with the customer. Tell Dispatch so it gets a new day. |
| 330 | PU\_CONFIRM | Return: oxidizer bay | HAS\_SAME\_BAY(HAZ\_CLASS = 5.1, LQ\_FLAG = N, CONT\_STAT &lt;&gt; RINSED ; HAZ\_CLASS IN (3, 8), LQ\_FLAG = N, CONT\_STAT &lt;&gt; RINSED) = Y |   |   |   | HOLD (Oxidizer would not be separated, NONE) | NONE | Do not load it in this bay. On T-24 or T-26 use the other side and scan again. On any other truck leave it and tell Dispatch. |
| 340 | PU\_CONFIRM | Return: placards and driver OK | HAS(HAZ\_CLASS &lt;&gt; 9, CAP\_GAL &gt; 119, CONT\_STAT &lt;&gt; RINSED) = Y | END\_H = Y | HAZMAT\_END\_EXP &gt;= ROUTE\_DATE |   | SET (FLAG\_PLACARD = Y) |   | OK to load with a shipping paper. Put placards up before you move. |
| 350 | PU\_CONFIRM | Return: placards and driver not OK | HAS(HAZ\_CLASS &lt;&gt; 9, CAP\_GAL &gt; 119, CONT\_STAT &lt;&gt; RINSED) = Y |   |   |   | HOLD (Placarded return and driver has no current hazmat endorsement, NONE) | NONE | Do not load it. Leave it with the customer. Tell Dispatch. |

**Sheet: ITEM\_VALUES**

| Key COMPAT\_GRP and LQ\_FLAG (columns D and E). Columns H to L are what the item master holds now, shown because rules read them. They match the SDS excerpts of 01/15/2026 and need no change. The excerpts give no freeze point for the alcohol items. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SKU | DESCRIPTION | PACK | COMPAT\_GRP | LQ\_FLAG | LQ\_FLAG today | Change | HAZ\_CLASS | SUB\_LABEL | PG | CAP\_GAL | FRZ\_PT\_F | Reason |
| 101275 | PHOSPHORIC ACID 75% TECH | TOTE 275 | ACD | N | N |   | 8 |   | III | 275 | 0 | Mineral acid |
| 101055 | PHOSPHORIC ACID 75% TECH | DRUM 55 | ACD | N | N |   | 8 |   | III | 55 | 0 | Mineral acid |
| 102275 | AC-20 ACID CIP | TOTE 275 | ACD | N | N |   | 8 |   | II | 275 | -5 | Mineral acid blend |
| 102055 | AC-20 ACID CIP | DRUM 55 | ACD | N | N |   | 8 |   | II | 55 | -5 | Mineral acid blend |
| 102015 | AC-20 ACID CIP | CARBOY 15 | ACD | N | N |   | 8 |   | II | 15 | -5 | Mineral acid blend |
| 103055 | MURIATIC ACID 31% | DRUM 55 | ACD | N | N |   | 8 |   | II | 55 | -50 | Mineral acid |
| 103004 | MURIATIC ACID 31% | CASE 4X1 GAL | ACD | N | Y | CHANGE | 8 |   | II | 1 | -50 | Mineral acid. Not limited quantity: PG II, 1 gal bottle, limit is 1 L (49 CFR 173.154) |
| 104015 | SULFURIC ACID 93% | CARBOY 15 | ACD | N | N |   | 8 |   | II | 15 | -29 | Mineral acid |
| 105275 | DAIRY-BRITE CA-50 | TOTE 275 | ACD | N | N |   |   |   |   | 275 | 12 | Citric acid 50%, pH 1.2 to 1.8. Not DOT regulated but Bannock counts organic acids |
| 105055 | DAIRY-BRITE CA-50 | DRUM 55 | ACD | N | N |   |   |   |   | 55 | 12 | Citric acid 50%, pH 1.2 to 1.8. Not DOT regulated but Bannock counts organic acids |
| 201275 | SODIUM HYPOCHLORITE 12.5% | TOTE 275 | CHL | N | N |   | 8 |   | III | 275 | -10 | Sodium hypochlorite |
| 201055 | SODIUM HYPOCHLORITE 12.5% | DRUM 55 | CHL | N | N |   | 8 |   | III | 55 | -10 | Sodium hypochlorite |
| 201015 | SODIUM HYPOCHLORITE 12.5% | CARBOY 15 | CHL | N | N |   | 8 |   | III | 15 | -10 | Sodium hypochlorite |
| 201004 | SODIUM HYPOCHLORITE 12.5% | CASE 4X1 GAL | CHL | Y | Y |   | 8 |   | III | 1 | -10 | Sodium hypochlorite. Limited quantity is right: PG III, 1 gal bottle, limit is 5 L |
| 202275 | FOAM-KLEEN 360 | TOTE 275 | CHL | N | N |   | 8 |   | II | 275 | 8 | Contains 3 to 5% sodium hypochlorite. Storage code B hides it |
| 202055 | FOAM-KLEEN 360 | DRUM 55 | CHL | N | N |   | 8 |   | II | 55 | 8 | Contains 3 to 5% sodium hypochlorite. Storage code B hides it |
| 202015 | FOAM-KLEEN 360 | CARBOY 15 | CHL | N | N |   | 8 |   | II | 15 | 8 | Contains 3 to 5% sodium hypochlorite. Storage code B hides it |
| 203050 | POOL SHOCK CH-65 GRANULAR | PAIL 50 LB | CHL | N | N |   | 5.1 |   | II |   |   | Calcium hypochlorite. Also class 5.1 |
| 301275 | CAUSTIC SODA 50% | TOTE 275 | CAU | N | N |   | 8 |   | II | 275 | 58 | Caustic, no chlorine |
| 301055 | CAUSTIC SODA 50% | DRUM 55 | CAU | N | N |   | 8 |   | II | 55 | 58 | Caustic, no chlorine |
| 302275 | CAUSTIC SODA 25% | TOTE 275 | CAU | N | N |   | 8 |   | II | 275 | 1 | Caustic, no chlorine |
| 302055 | CAUSTIC SODA 25% | DRUM 55 | CAU | N | N |   | 8 |   | II | 55 | 1 | Caustic, no chlorine |
| 401275 | PERASAN 5 | TOTE 275 | PER | N | N |   | 5.1 | 8 | II | 275 | -15 | Peroxide and peracetic acid. Outside Bannock Condition 1 |
| 401055 | PERASAN 5 | DRUM 55 | PER | N | N |   | 5.1 | 8 | II | 55 | -15 | Peroxide and peracetic acid. Outside Bannock Condition 1 |
| 401015 | PERASAN 5 | CARBOY 15 | PER | N | N |   | 5.1 | 8 | II | 15 | -15 | Peroxide and peracetic acid. Outside Bannock Condition 1 |
| 402275 | HYDROGEN PEROXIDE 35% FG | TOTE 275 | PER | N | N |   | 5.1 | 8 | II | 275 | -27 | Peroxide. Outside Bannock Condition 1 |
| 402055 | HYDROGEN PEROXIDE 35% FG | DRUM 55 | PER | N | N |   | 5.1 | 8 | II | 55 | -27 | Peroxide. Outside Bannock Condition 1 |
| 501135 | ISOPROPYL ALCOHOL 99% | MINI-TOTE 135 | FLM | N | N |   | 3 |   | II | 135 | -126 | Flammable |
| 501055 | ISOPROPYL ALCOHOL 99% | DRUM 55 | FLM | N | N |   | 3 |   | II | 55 | -126 | Flammable |
| 501004 | ISOPROPYL ALCOHOL 99% | CASE 4X1 GAL | FLM | N | Y | CHANGE | 3 |   | II | 1 | -126 | Flammable. Not limited quantity: PG II, 1 gal bottle, limit is 1 L (49 CFR 173.150) |
| 502032 | IPA 70% SURFACE SPRAY | CASE 12X32 OZ | FLM | Y | Y |   | 3 |   | II | 0.25 | -50 | Flammable. Limited quantity is right: PG II, 946 mL bottle, limit is 1 L |
| 601275 | SODIUM BISULFITE 38% | TOTE 275 | COR | N | N |   | 8 |   | III | 275 | 36 | Corrosive, not an acid cleaner. Keep apart from acid and bleach (SDS) |
| 601055 | SODIUM BISULFITE 38% | DRUM 55 | COR | N | N |   | 8 |   | III | 55 | 36 | Corrosive, not an acid cleaner. Keep apart from acid and bleach (SDS) |
| 602055 | QT-10 SANITIZER | DRUM 55 | COR | N | N |   | 8 |   | III | 55 | 30 | Corrosive, no chlorine |
| 602015 | QT-10 SANITIZER | CARBOY 15 | COR | N | N |   | 8 |   | III | 15 | 30 | Corrosive, no chlorine |
| 602004 | QT-10 SANITIZER | CASE 4X1 GAL | COR | Y | Y |   | 8 |   | III | 1 | 30 | Corrosive, no chlorine. Limited quantity is right: PG III, 1 gal bottle, limit is 5 L |
| 603055 | BIOCIDE GX-45 | DRUM 55 | TOX | N | N |   | 8 | 6.1 | II | 55 | -6 | Sub-label 6.1: POISON label |
| 603015 | BIOCIDE GX-45 | CARBOY 15 | TOX | N | N |   | 8 | 6.1 | II | 15 | -6 | Sub-label 6.1: POISON label |
| 604275 | HOOFGUARD CU-25 | TOTE 275 | GEN | N | N |   | 9 |   | III | 275 | 14 | Class 9. No placard in the US |
| 604055 | HOOFGUARD CU-25 | DRUM 55 | GEN | N | N |   | 9 |   | III | 55 | 14 | Class 9. No placard in the US |
| 701275 | PROPYLENE GLYCOL USP | TOTE 275 | GEN | N | N |   |   |   |   | 275 | -70 | Not regulated |
| 701055 | PROPYLENE GLYCOL USP | DRUM 55 | GEN | N | N |   |   |   |   | 55 | -70 | Not regulated |
| 702055 | NEUTRAL FOAM N-7 | DRUM 55 | GEN | N | N |   |   |   |   | 55 | 32 | Not regulated |
| 702015 | NEUTRAL FOAM N-7 | CARBOY 15 | GEN | N | N |   |   |   |   | 15 | 32 | Not regulated |
| 703005 | DEFOAMER D-30 | PAIL 5 GAL | GEN | N | N |   |   |   |   | 5 | 32 | Not regulated |
| 704050 | SODA ASH DENSE | BAG 50 LB | GEN | N | N |   |   |   |   |   |   | Not regulated |
| 801050 | SALT, FOOD GRADE FINE | BAG 50 LB | FOD | N | N |   |   |   |   |   |   | Food |
| 802050 | POTASSIUM SORBATE FCC | BOX 50 LB | FOD | N | N |   |   |   |   |   |   | Food |
| 803050 | DEXTROSE MONOHYDRATE | BAG 50 LB | FOD | N | N |   |   |   |   |   |   | Food |
| 804050 | SODIUM BICARBONATE USP/FCC | BAG 50 LB | FOD | N | N |   |   |   |   |   |   | Food |
| EMPTY-DR55 | EMPTY DRUMS 55, MIXED, TO RECONDITIONER | DRUM 55 | MTD | N |   | NEW RECORD |   |   |   | 55 |   | Used on return lines but missing from the item master. TARE\_LB 23. Leave HAZ\_CLASS blank |

**Sheet: RULE\_NOTES**

| History tests: copy the route, with the truck, driver and date it ran on, into the test system and close it. |   |   |   |   |   |
|---|---|---|---|---|---|
| SEQ | Rule | Why it is there | Source | Test after keying | Expected |
| 110 | Item setup not finished | Stops a half-built item. COMPAT\_GRP is keyed last, by EHS, after every other field is checked against the SDS. So a blank group means the item is not finished. | Customer Service request; guide sec. 3 (blank fails every other test) | Save an order for any item with COMPAT\_GRP empty | Hold, EHS clears |
| 120 | Split acid from chlorine | Catches acid plus chlorine while the customer is on the phone. Case packs count here even when they are limited quantity. | Bannock Condition 1; supply agreement 2.5 | SO-88415 (Blue Heart) or SO-88455 (Overland) | Splits. Chlorine line moves to a linked order |
| 130 | Split biocide from food | GX-45 needs a POISON label (6.1). It may not ride in the same vehicle as food. A bulkhead does not change that. | 49 CFR 177.841(e) | SO-88423 (Clear Lakes) | Splits. GX-45 moves to a linked order |
| 210 | Unknown item on load | Second catch for rule 110. Covers orders saved before go-live and returns of items not in the master. | Guide sec. 1 (no rule = release, no warning) | Close a load with one line whose COMPAT\_GRP is empty | Hold |
| 220 | Acid with chlorine | Acid and any chlorine product never on board at the same time, on any leg. Includes residue in returned totes. Includes Dairy-Brite, Foam-Kleen and Pool Shock, which the storage codes miss. | Bannock Condition 1 (nobody can release) | History R1114-02 | Hold, after loading |
| 230 | Biocide with food | Same as 130, for food and GX-45 from different orders. | 49 CFR 177.841(e) | History R1125-04 | Hold, after loading |
| 240 | Oxidizer in bay with 3 or 8 | DOT allows 5.1 with class 8 liquid or class 3 only if a leak cannot mix them. Only the bulkhead does that here. Limited quantity cases are exempt. | 49 CFR 177.848(d) and (e); Bannock Condition 3 | History R1219-03 (T-26, acid on the peroxide side) | Hold, after loading |
| 250 | Peroxide in bay with pool shock | Both are class 5.1, so rule 240 cannot see the pair. They react, so the same-class exception does not apply. | 49 CFR 177.848(e)(6); SDS sec. 10 | History R1216-03 | Hold, after loading |
| 260 | Non-CDL driver on CDL truck | T-12 and T-14 are under 26,001 lb. Every other truck needs a class B or A license. | 49 CFR 383 | Close any load on T-21 with DRV-07 | Hold |
| 270 | Tank endorsement | Four full totes are 1,100 gal. Product does not matter: glycol and Dairy-Brite count. Returned empties do not count. | 49 CFR 383.5 (tank vehicle), FMCSA guidance on empty totes | History R1205-05 | Hold, after loading |
| 280 | Freeze risk on cold truck | Compares each product with the forecast low. Replaces "all liquids on heated trucks". Not used in the replay. | SDS sec. 9; item field FRZ\_PT\_F | Put QT-10 (30 F) on T-31 with FCST\_LOW\_F = 26 | Hold |
| 290 | Placards: tote and driver OK | Any hazmat tote or mini-tote, full or residue, needs placards at any weight. This rule passes the load when the driver is current. | 49 CFR 172.504, 172.514; 383.93 | History R1205-02 | Sets FLAG\_PLACARD = Y |
| 292 | Placards: weight and driver OK | Adds all hazmat together, not by product. Limited quantity and class 9 do not count. | 49 CFR 172.504(c), 172.500(b) | History R1110-04 | Sets FLAG\_PLACARD = Y |
| 294 | Placards: tote and driver not OK | Reached only if 290 did not pass the driver. Catches no endorsement, expired and blank date with one rule. | 49 CFR 383.93 | History R1121-03 (DRV-08) | Hold, after stop 2 |
| 296 | Placards: weight and driver not OK | Same as 294, for weight. | 49 CFR 383.93 | History R1114-04 (DRV-04) | Hold, after loading |
| 310 | Return status missing | A blank status would slip past every "not RINSED" test. | Guide sec. 1 | Scan a tote with no status | Hold |
| 320 | Return: acid with chlorine | The only check on a return nobody planned. | Bannock Condition 1 | Scan an AC-20 residue tote with Foam-Kleen on board | Hold |
| 330 | Return: oxidizer bay | Same as 240, at the customer. | 49 CFR 177.848(d) | Scan a peroxide residue tote on T-21 with bleach on board | Hold |
| 340 | Return: placards and driver OK | Driver is current. Tells him to change placards before he moves. | 49 CFR 172.504, 172.514 | Scan a caustic residue tote with DRV-02 | Sets FLAG\_PLACARD = Y |
| 350 | Return: placards and driver not OK | Driver is not current. The tote stays. | 49 CFR 383.93 | Scan a caustic residue tote with DRV-04 | Hold |

**Sheet: RULE\_LIMITS**

| Limit | What covers it |
|---|---|
| Only one LOAD\_CLOSE rule fires, then the module stops. | Every LOAD\_CLOSE hold is cleared by NONE. The load is changed and closed again, so all rules run again. If someone could clear a hold, the rules after it would never be read. |
| Only one flag can be set per close. | Placards get the flag. Heat and bulkhead are holds, not flags. FLAG\_HEAT and FLAG\_BULKHEAD are not used. |
| ORDER\_SAVE makes one split. A linked order is not checked again. | LOAD\_CLOSE catches what is left. After EHS clears rule 110, save the order again so 120 and 130 run. |
| FCST\_LOW\_F blank: rule 280 passes everything. | The dispatcher enters the forecast low before closing any load. SOP step 6.7. Ask IT whether the field can be made required. |
| BAY blank on T-24 or T-26: rules 240 and 250 cannot see the line. | The dispatcher enters FRONT or REAR for every line, returns too. SOP step 6.3. |
| CONT\_STAT blank on a planned return: LOAD\_CLOSE passes it. | Rule 310 stops it at the customer. Customer Service enters the status with the request. SOP step 5.2. No slot was left for a LOAD\_CLOSE rule. |
| A change after close is not checked: driver, truck, stop order or bay. | Reopen and close again after any change. SOP sections 9 and 10. |
| Shipping papers print for DEL lines only. | The dispatcher writes the residue shipping paper by hand for every hazmat tote return. Ask IT to add PU lines with status RESIDUE. |
| PU\_CONFIRM has no rule for peroxide with pool shock. | Drivers leave an unplanned peroxide tote if pool shock is on board. SOP step 10.5. |
| Medical card dates are not a TMS field. DRV-07 and DRV-09 have no date on file. | Keep both off Oregon routes until a current card is on file. Trucks over 10,000 lb in interstate work need one (49 CFR 391.41). |
| Empty drums are not tracked by product. | Not ruled and not counted. 49 CFR 173.29(c) exempts them from placards and papers when they go for reconditioning. The Bannock letter names returned totes and does not mention drums. Ask Bannock to confirm in writing. |
| Bisulfite with acid or bleach is not barred by DOT or Bannock, but the SDS warns against both. | SOP: own containment pallet, opposite end of the deck, or the other bay. It did not occur in the replay. |
| A new item in a hazard class other than 3, 5.1, 8 or 9. | Placard rules count it. Separation rules do not know it. EHS leaves COMPAT\_GRP blank until the rules are reviewed. |
| All 20 slots are used. | To add a rule, retire one. 210 is the first candidate once every open order has been saved again after go-live. |
| COMPAT\_GRP legend | Products |
| ACD   Acids, mineral and organic | Phosphoric, AC-20, Muriatic, Sulfuric, Dairy-Brite.  Rules that read it: 120, 220, 320 |
| CHL   Products that can release chlorine | Sodium hypochlorite, Foam-Kleen 360, Pool Shock.  Rules that read it: 120, 220, 250, 320 |
| PER   Peroxide and peracetic sanitizers | Perasan 5, Hydrogen peroxide 35%.  Rules that read it: 250 (240 and 330 read HAZ\_CLASS) |
| TOX   Carries a POISON label | Biocide GX-45.  Rules that read it: 130, 230 |
| FOD   Food ingredients | Salt, sorbate, dextrose, bicarbonate.  Rules that read it: 130, 230 |
| CAU   Caustics without chlorine | Caustic 50%, Caustic 25%.  Rules that read it: None today. Used on the load sheet and dock card |
| FLM   Flammable liquids | Isopropyl alcohol, IPA spray.  Rules that read it: None today (240 reads HAZ\_CLASS) |
| COR   Other corrosives | Sodium bisulfite, QT-10.  Rules that read it: None today (240 reads HAZ\_CLASS) |
| GEN   No pairing limit | HoofGuard, glycol, N-7, D-30, soda ash.  Rules that read it: None. Shows setup is finished |
| MTD   Empty drums for the reconditioner | EMPTY-DR55.  Rules that read it: None. Shows setup is finished |

**Sheet: REPLAY\_SUMMARY**

| Measure | Count | Note |
|---|---|---|
| ROUTES |   |   |
| Routes in the history | 141 |   |
| Clear | 73 |   |
| Stopped | 68 |   |
| by freight that cannot ride together (220 to 250) | 32 |   |
| 220 Acid with chlorine | 15 |   |
| 230 Biocide with food | 4 |   |
| 240 Oxidizer in bay with 3 or 8 | 8 |   |
| 250 Peroxide in bay with pool shock | 5 |   |
| by the driver (260 to 296) | 36 | Freight was fine. The driver was not. |
| 260 Non-CDL driver on CDL truck | 0 |   |
| 270 Tank endorsement | 5 |   |
| 294 Placards: tote and driver not OK | 22 |   |
| 296 Placards: weight and driver not OK | 9 |   |
| HOW THE FREIGHT STOPS GET FIXED |   |   |
| Same truck | 7 | Change bays or stop order |
| Move a return | 2 | One return waits for another truck |
| Swap trucks | 2 | Trade trucks with another route that day |
| Move one drop | 7 | Another truck that day takes one drop |
| Next day | 14 | No single same-day change worked. One or more drops wait, or the day is rebuilt |
| PLACARDS |   |   |
| Routes that needed placards on at least one leg | 90 |   |
| had them up at the gate | 59 |   |
| never had them | 31 |   |
| needed only because of a residue tote picked up on the way | 21 | Counted by script. None had placards |
| Placarded routes run by a driver with no hazmat endorsement | 28 | Counted by script |
| Placarded routes run by DRV-03 after his endorsement expired | 7 | Counted by script: R1201-04, R1203-05, R1208-04, R1210-02, R1212-03, R1215-04, R1218-02 |
| DAYS |   |   |
| Days in the history | 28 |   |
| Covered by the drivers on shift, loads as they ran | 10 | Swaps allowed |
| Covered if residue totes ride only with hazmat drivers | 19 | The totes still have to be collected. In the history, 20 of 24 such pickups could ride with a hazmat driver within 10 business days. The other 4 were requested Dec 17 and 18, and the history ends Dec 19 |
| As ran, with DRV-03 current as he is now | 11 | Counted by script |
| and residue totes only with hazmat drivers | 23 | Counted by script |
| As ran, with DRV-03 current and DRV-04, 06 and 08 endorsed | 22 |   |
| and residue totes only with hazmat drivers | 26 |   |
| THE ASKS, TESTED ON THE SAME 141 ROUTES |   |   |
| Acid and caustic never on one truck: routes that carried both | 20 | Dairy-Brite counted as an acid |
| Class 8 and 5.1 never on one truck: routes that carried both | 24 |   |
| Routes stopped by freight if both bans were added | 51 | 19 more than these rules stop |
| Never split an order: deliveries these rules would split | 9 | Of 589 deliveries. 6 acid with chlorine, 3 GX-45 with food |
| Leave returns alone: residue totes that are still hazmat | 90 | Of 176 totes collected |
| Use case packs to stay under 1,001 lb: routes where the wrong LQ flag hid the need for placards | 2 | R1124-02 and R1205-01 |

**Sheet: REPLAY\_ROUTES**

| Leg 0 is after loading. Leg n is after stop n. Where = the first leg on which the rule is true. "Also behind it" lists holds that would still stop the load once the first is fixed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The fix column tests one change at a time (bays, stop order, one return, a truck swap, one drop moved) against weight, positions, hours and the rules. A full rebuild of the day could do better. Cold-truck limits were not tested. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | Date | Truck | Driver | Zones | Stops | Result | First rule | Rule name | Where it first fires | Legs | What was found | Also behind it | Placards needed | Placard legs | Why placards |
| R1110-01 | 2025-11-10 | T-12 | DRV-07 | BOI+MCC | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1110-02 | 2025-11-10 | T-21 | DRV-08 | BOI+CAN | 5 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1110-03 | 2025-11-10 | T-24 | DRV-06 | CAN+ONT | 4 | STOPPED | 294 | Placards: tote and driver not OK | After stop 4 (Marsing Hop Extracts) | Leg 4 | Alcohol 99% mini-tote (residue). Driver: no hazmat endorsement |   | Y | Leg 4 | tote |
| R1110-04 | 2025-11-10 | T-26 | DRV-02 | ONT | 5 | CLEAR |   |   |   |   |   |   | Y | Legs 0-3 | 4,493 lb |
| R1111-01 | 2025-11-11 | T-14 | DRV-03 | BOI+CAN | 4 | STOPPED | 220 | Acid with chlorine | After loading | Leg 0 | Dairy-Brite drum  with  Bleach 12.5% drum |   | Y | All legs | tote and 2,325 lb |
| R1111-02 | 2025-11-11 | T-24 | DRV-05 | BOI | 4 | CLEAR |   |   |   |   |   |   | Y | Leg 0 | 1,522 lb |
| R1111-03 | 2025-11-11 | T-28 | DRV-06 | BOI+MTH | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1111-04 | 2025-11-11 | T-31 | DRV-02 | BOI+CAN | 5 | STOPPED | 230 | Biocide with food | After loading | Leg 0 | GX-45 carboy  with  Bicarbonate bag, Dextrose bag, Salt bag |   | Y | Legs 0-2 | tote and 4,382 lb |
| R1112-01 | 2025-11-12 | T-14 | DRV-07 | BOI | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1112-02 | 2025-11-12 | T-21 | DRV-08 | BOI+CAN | 4 | STOPPED | 294 | Placards: tote and driver not OK | After stop 2 (Highline Commissary Kitchens) | Legs 2-4 | Caustic 50% tote (residue). Driver: no hazmat endorsement |   | Y | Legs 2-4 | tote |
| R1112-03 | 2025-11-12 | T-24 | DRV-02 | BOI+MTH | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1112-04 | 2025-11-12 | T-26 | DRV-05 | MTH+MAG | 4 | STOPPED | 270 | Tank endorsement | After loading | Leg 0 | 1,100 gal in full totes. Driver has no tank endorsement |   | Y | All legs | tote and 11,885 lb |
| R1112-05 | 2025-11-12 | T-28 | DRV-04 | BOI | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1113-01 | 2025-11-13 | T-14 | DRV-09 | BOI+MCC | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1113-02 | 2025-11-13 | T-21 | DRV-05 | MCC | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0-1 | tote and 4,491 lb |
| R1113-03 | 2025-11-13 | T-24 | DRV-01 | CAN+ONT | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0-3 | tote and 12,280 lb |
| R1113-04 | 2025-11-13 | T-26 | DRV-02 | CAN | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0-3 | tote and 5,043 lb |
| R1113-05 | 2025-11-13 | T-31 | DRV-06 | MTH+MAG | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1114-01 | 2025-11-14 | T-14 | DRV-02 | BOI | 5 | CLEAR |   |   |   |   |   |   | Y | Legs 0-3 | tote and 1,960 lb |
| R1114-02 | 2025-11-14 | T-21 | DRV-01 | BOI+CAN | 4 | STOPPED | 220 | Acid with chlorine | After loading | Legs 0-1 | AC-20 drum, Dairy-Brite drum  with  Foam-Kleen tote |   | Y | Legs 0-2 | tote and 12,000 lb |
| R1114-03 | 2025-11-14 | T-24 | DRV-06 | BOI+MTH | 4 | STOPPED | 294 | Placards: tote and driver not OK | After stop 4 (Eagle Island Water Assn) | Leg 4 | Bleach 12.5% tote (residue). Driver: no hazmat endorsement |   | Y | Leg 4 | tote |
| R1114-04 | 2025-11-14 | T-26 | DRV-04 | BOI+CAN | 4 | STOPPED | 296 | Placards: weight and driver not OK | After loading | Legs 0-2 | 1,467 lb of hazmat. Driver: no hazmat endorsement |   | Y | Legs 0-2 | 1,467 lb |
| R1114-05 | 2025-11-14 | T-28 | DRV-08 | BOI+MCC | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1114-06 | 2025-11-14 | T-31 | DRV-05 | CAN | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1117-01 | 2025-11-17 | T-14 | DRV-07 | MAG | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1117-02 | 2025-11-17 | T-21 | DRV-01 | MAG | 4 | STOPPED | 240 | Oxidizer in bay with 3 or 8 | After loading | Legs 0-1 | Peroxide 35% drum  with  AC-20 carboy, AC-20 drum, Caustic 50% tote  (open deck) |   | Y | Legs 0-1 | tote and 5,151 lb |
| R1117-03 | 2025-11-17 | T-24 | DRV-06 | BOI+CAN | 6 | STOPPED | 296 | Placards: weight and driver not OK | After loading | Legs 0-4 | 1,454 lb of hazmat. Driver: no hazmat endorsement |   | Y | Legs 0-4 | 1,454 lb |
| R1117-04 | 2025-11-17 | T-26 | DRV-05 | MCC | 4 | CLEAR |   |   |   |   |   |   | Y | All legs | tote and 3,818 lb |
| R1117-05 | 2025-11-17 | T-31 | DRV-03 | BOI+MTH | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0-2 | tote and 6,125 lb |
| R1118-01 | 2025-11-18 | T-14 | DRV-07 | MTH | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1118-02 | 2025-11-18 | T-21 | DRV-02 | MAG | 5 | STOPPED | 220 | Acid with chlorine | After loading | Legs 0-3 | Dairy-Brite drum  with  Bleach 12.5% drum |   | Y | All legs | tote and 3,438 lb |
| R1118-03 | 2025-11-18 | T-24 | DRV-06 | BOI+MTH | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1118-04 | 2025-11-18 | T-26 | DRV-03 | MAG | 4 | STOPPED | 220 | Acid with chlorine | After loading | Legs 0-3 | AC-20 drum  with  Foam-Kleen carboy, Foam-Kleen drum |   | Y | All legs | tote and 9,331 lb |
| R1118-05 | 2025-11-18 | T-28 | DRV-01 | MTH+MAG | 4 | CLEAR |   |   |   |   |   |   | Y | All legs | tote and 5,461 lb |
| R1119-01 | 2025-11-19 | T-14 | DRV-09 | BOI | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1119-02 | 2025-11-19 | T-21 | DRV-08 | BOI+CAN | 4 | STOPPED | 250 | Peroxide in bay with pool shock | After loading | Leg 0 | Perasan 5 carboy, Perasan 5 drum  with  Pool Shock pail | 296 Placards: weight and driver not OK | Y | Leg 0 | 1,779 lb |
| R1119-03 | 2025-11-19 | T-24 | DRV-03 | BOI+CAN | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0, 3-4 | tote and 1,215 lb |
| R1119-04 | 2025-11-19 | T-26 | DRV-02 | BOI+MTH | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1119-05 | 2025-11-19 | T-28 | DRV-01 | BOI+MCC | 4 | CLEAR |   |   |   |   |   |   | Y | Legs 0-3 | 1,086 lb |
| R1120-01 | 2025-11-20 | T-14 | DRV-03 | MTH+MAG | 4 | STOPPED | 240 | Oxidizer in bay with 3 or 8 | After loading | Legs 0-1 | Perasan 5 carboy  with  AC-20 drum  (open deck) |   | Y | All legs | tote and 1,546 lb |
| R1120-02 | 2025-11-20 | T-21 | DRV-01 | BOI+CAN | 4 | STOPPED | 240 | Oxidizer in bay with 3 or 8 | After loading | Legs 0-1 | Perasan 5 drum  with  Bleach 12.5% drum, Bleach 12.5% tote, Foam-Kleen carboy  (open deck) |   | Y | Legs 0-2 | tote and 5,509 lb |
| R1120-03 | 2025-11-20 | T-28 | DRV-05 | CAN | 4 | STOPPED | 220 | Acid with chlorine | After loading | Legs 0-2 | AC-20 drum, Dairy-Brite drum  with  Foam-Kleen drum |   | Y | Legs 0-3 | 5,295 lb |
| R1120-04 | 2025-11-20 | T-31 | DRV-02 | MTH+MAG | 4 | CLEAR |   |   |   |   |   |   | Y | All legs | tote and 7,713 lb |
| R1121-01 | 2025-11-21 | T-14 | DRV-09 | BOI+CAN | 4 | STOPPED | 250 | Peroxide in bay with pool shock | After loading | Leg 0 | Perasan 5 carboy  with  Pool Shock pail |   | N |   |   |
| R1121-02 | 2025-11-21 | T-21 | DRV-03 | ONT | 4 | STOPPED | 230 | Biocide with food | After loading | Legs 0-1 | GX-45 carboy, GX-45 drum  with  Dextrose bag, Salt bag |   | Y | Leg 0 | 2,285 lb |
| R1121-03 | 2025-11-21 | T-24 | DRV-08 | BOI | 5 | STOPPED | 294 | Placards: tote and driver not OK | After stop 2 (Highline Commissary Kitchens) | Legs 2-5 | Caustic 50% tote (residue). Driver: no hazmat endorsement |   | Y | Legs 2-5 | tote |
| R1121-04 | 2025-11-21 | T-26 | DRV-02 | CAN+ONT | 4 | STOPPED | 220 | Acid with chlorine | After loading | Leg 0 | AC-20 drum  with  Bleach 12.5% tote |   | Y | All legs | tote and 9,507 lb |
| R1121-05 | 2025-11-21 | T-31 | DRV-04 | BOI+MCC | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1124-01 | 2025-11-24 | T-14 | DRV-07 | MCC | 4 | STOPPED | 294 | Placards: tote and driver not OK | After stop 4 (Donnelly Water &amp; Sewer) | Leg 4 | Bisulfite tote (residue). Driver: no hazmat endorsement |   | Y | Leg 4 | tote |
| R1124-02 | 2025-11-24 | T-21 | DRV-04 | MCC | 4 | STOPPED | 296 | Placards: weight and driver not OK | After loading | Legs 0-2 | 1,638 lb of hazmat. Driver: no hazmat endorsement |   | Y | Legs 0-2 | 1,638 lb |
| R1124-03 | 2025-11-24 | T-24 | DRV-02 | CAN+ONT | 4 | CLEAR |   |   |   |   |   |   | Y | All legs | tote and 4,870 lb |
| R1124-04 | 2025-11-24 | T-28 | DRV-05 | MAG | 4 | STOPPED | 220 | Acid with chlorine | After stop 3 (Rock Creek Dairy) | Legs 3-4 | AC-20 tote (residue)  with  Bleach 12.5% tote (residue), Foam-Kleen carboy |   | Y | All legs | tote and 7,464 lb |
| R1124-05 | 2025-11-24 | T-31 | DRV-01 | MAG | 4 | STOPPED | 220 | Acid with chlorine | After stop 1 (Niagara Springs Dairy) | Legs 1-3 | AC-20 tote (residue)  with  Bleach 12.5% carboy, Bleach 12.5% drum, Bleach 12.5% tote |   | Y | All legs | tote and 10,851 lb |
| R1125-01 | 2025-11-25 | T-14 | DRV-09 | BOI | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1125-02 | 2025-11-25 | T-21 | DRV-04 | CAN+ONT | 5 | STOPPED | 294 | Placards: tote and driver not OK | After stop 4 (Homedale Onion &amp; Produce) | Legs 4-5 | Peroxide 35% tote (residue). Driver: no hazmat endorsement |   | Y | Legs 4-5 | tote |
| R1125-03 | 2025-11-25 | T-24 | DRV-08 | MCC | 4 | CLEAR |   |   |   |   |   |   | N |   |   |
| R1125-04 | 2025-11-25 | T-26 | DRV-05 | MTH+MAG | 5 | STOPPED | 230 | Biocide with food | After loading | Leg 0 | GX-45 carboy, GX-45 drum  with  Dextrose bag, Salt bag |   | Y | Legs 0-4 | tote and 9,394 lb |

… (84 more rows and more columns in the original file)

**Sheet: REPLAY\_DAYS**

| Trucks and loads as they ran. Only drivers are swapped. Every driver on shift drove a route, so there is no spare driver on any day. Columns L to N test what would change the answer. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Routes | Stopped by the rules | Routes needing placards | Current hazmat drivers on shift | Which (DRV-) | Loads at 1,000 gal or more | Tank drivers on shift (DRV-) | Covered with drivers on shift? | Routes short | Why, or the swaps that work | Covered if residue totes ride only with hazmat drivers? | As ran, with DRV-03 current and DRV-04, 06, 08 endorsed | Both changes |
| 2025-11-10 | 4 | 1 | 2 | 1 | 02 | 0 | 06 | NO | 1 | 2 placarded routes, 1 current hazmat driver | YES | YES | YES |
| 2025-11-11 | 4 | 2 | 3 | 3 | 02, 03, 05 | 0 | 03, 06 | YES | 0 | As assigned | YES | YES | YES |
| 2025-11-12 | 5 | 2 | 2 | 2 | 02, 05 | 1 | none | NO | 1 | The tote load needs hazmat and tank on one license. Nobody on shift had both | NO | NO | NO |
| 2025-11-13 | 5 | 0 | 3 | 3 | 01, 02, 05 | 1 | 01, 06 | YES | 0 | As assigned | YES | YES | YES |
| 2025-11-14 | 6 | 3 | 4 | 3 | 01, 02, 05 | 0 | 01, 06 | NO | 1 | 4 placarded routes, 3 current hazmat drivers | YES | YES | YES |
| 2025-11-17 | 5 | 2 | 4 | 3 | 01, 03, 05 | 0 | 01, 03, 06 | NO | 1 | 4 placarded routes, 3 current hazmat drivers | NO | YES | YES |
| 2025-11-18 | 5 | 2 | 3 | 3 | 01, 02, 03 | 0 | 01, 03, 06 | YES | 0 | As assigned | YES | YES | YES |
| 2025-11-19 | 5 | 1 | 3 | 3 | 01, 02, 03 | 0 | 01, 03 | YES | 0 | Yes, with driver swaps: R1119-02 DRV-02, R1119-04 DRV-08 | YES | YES | YES |
| 2025-11-20 | 4 | 3 | 4 | 4 | 01, 02, 03, 05 | 0 | 01, 03 | YES | 0 | As assigned | YES | YES | YES |
| 2025-11-21 | 5 | 4 | 3 | 2 | 02, 03 | 0 | 03 | NO | 1 | 3 placarded routes, 2 current hazmat drivers | YES | YES | YES |
| 2025-11-24 | 5 | 4 | 5 | 3 | 01, 02, 05 | 0 | 01 | NO | 2 | 5 placarded routes, 3 current hazmat drivers | NO | NO | YES |
| 2025-11-25 | 5 | 2 | 3 | 2 | 02, 05 | 0 | none | NO | 1 | 3 placarded routes, 2 current hazmat drivers | YES | YES | YES |
| 2025-11-26 | 6 | 2 | 4 | 3 | 02, 03, 05 | 0 | 03, 06 | NO | 1 | 4 placarded routes, 3 current hazmat drivers | YES | YES | YES |
| 2025-12-01 | 4 | 1 | 2 | 1 | 01 | 0 | 01, 03 | NO | 1 | 2 placarded routes, 1 current hazmat driver. DRV-03 was expired | YES | YES | YES |
| 2025-12-02 | 4 | 2 | 3 | 2 | 01, 02 | 0 | 01, 03 | NO | 1 | 3 placarded routes, 2 current hazmat drivers. DRV-03 was expired | YES | NO | YES |
| 2025-12-03 | 6 | 5 | 5 | 1 | 02 | 0 | 03, 06 | NO | 4 | 5 placarded routes, 1 current hazmat driver. DRV-03 was expired | NO | YES | YES |
| 2025-12-04 | 6 | 1 | 3 | 3 | 01, 02, 05 | 1 | 01, 06 | YES | 0 | Yes, with driver swaps: R1204-02 DRV-01, R1204-05 DRV-05 | YES | YES | YES |
| 2025-12-05 | 6 | 2 | 3 | 3 | 01, 02, 05 | 1 | 01, 06 | NO | 1 | The Class D driver fits only T-12 or T-14, and that load was placarded | NO | NO | NO |
| 2025-12-08 | 5 | 4 | 4 | 1 | 01 | 1 | 01, 03, 06 | NO | 3 | 4 placarded routes, 1 current hazmat driver. DRV-03 was expired | NO | YES | YES |
| 2025-12-09 | 6 | 1 | 1 | 1 | 05 | 0 | 03, 06 | YES | 0 | As assigned | YES | YES | YES |
| 2025-12-10 | 5 | 4 | 4 | 1 | 01 | 0 | 01, 03, 06 | NO | 3 | 4 placarded routes, 1 current hazmat driver. DRV-03 was expired | NO | NO | YES |
| 2025-12-11 | 6 | 2 | 4 | 3 | 01, 02, 05 | 0 | 01 | NO | 1 | 4 placarded routes, 3 current hazmat drivers | YES | YES | YES |
| 2025-12-12 | 5 | 1 | 1 | 1 | 05 | 0 | 03 | YES | 0 | Yes, with driver swaps: R1212-03 DRV-05, R1212-05 DRV-03 | YES | YES | YES |
| 2025-12-15 | 5 | 4 | 3 | 1 | 02 | 1 | 03, 06 | NO | 2 | 3 placarded routes, 1 current hazmat driver. One load also needed tank. DRV-03 was expired | NO | YES | YES |
| 2025-12-16 | 4 | 2 | 2 | 3 | 01, 02, 05 | 0 | 01 | YES | 0 | As assigned | YES | YES | YES |
| 2025-12-17 | 6 | 4 | 5 | 3 | 01, 02, 05 | 1 | 01, 06 | NO | 2 | 5 placarded routes, 3 current hazmat drivers | YES | YES | YES |
| 2025-12-18 | 4 | 4 | 4 | 0 | none | 0 | 03, 06 | NO | 4 | 4 placarded routes, 0 current hazmat drivers. DRV-03 was expired | NO | NO | YES |
| 2025-12-19 | 5 | 3 | 3 | 3 | 01, 02, 05 | 1 | 01, 06 | YES | 0 | Yes, with driver swaps: R1219-03 DRV-02, R1219-04 DRV-01 | YES | YES | YES |

**Sheet: THU\_TRUCKS**

| Thursday, January 22, 2026. Forecast low 26 F. T-28 is in the shop. DRV-05, DRV-08 and DRV-09 are off. All six trucks and all six drivers are used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 of 25 orders go complete. Two go in part and three FLEX orders wait (THU\_NOT\_GOING). An optimizer run on the same limits found no board that gets more firm freight out. Only three drivers can haul placards. With a fourth, every firm line would go. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Truck | Driver | License | Zones | Leaves | Back by | Hours (max 10.5) | Stop order | Load lb | Payload lb | Positions at peak | Hazmat lb | Full tote gal | Placards at the gate | Rule result | Watch |
| T-24 | DRV-02 | B H | MTH+MAG | 05:00 | 14:15 | 9.25 | 1. Three Island Dairy<br>2. Blue Heart Dairy Partners<br>3. Niagara Springs Dairy<br>4. Perrine Milk Ingredients<br>5. Canyon Bluff Cheese | 14901 | 15000 | 8 of 12 | 13231 | 825 | CORROSIVE + OXIDIZER  (show UN1824, UN3149, UN3264) | 290 sets FLAG\_PLACARD | Canyon Bluff last: all acid is off before the bleach totes go on. Tight on weight: 99 lb under the limit before containment pallets. Weigh it. If over, pull the 2 AC-20 drums for Blue Heart. They accept partials. |
| T-31 | DRV-01 | A X | CAN+ONT | 06:00 | 13:15 | 7.25 | 1. Deer Flat Dairy<br>2. Canyon Rim Potato Products<br>3. Fruitland Water Utility<br>4. Malheur Butte Dairy<br>5. Snake River Onion Rings | 15679 | 16000 | 8 of 12 | 10064 | 1375 | CORROSIVE  (show UN1791, UN1824, UN3266) | 290 sets FLAG\_PLACARD | 1,375 gal in full totes: needs a driver with hazmat and tank. At Snake River it is a pickup only. T-21 brings their order. |
| T-26 | DRV-03 | A X | BOI+MTH | 06:00 | 12:09 | 6.15 | 1. Bench Street Brewing<br>2. Grayling Brewing Co-op<br>3. Ten Mile Creek Water District<br>4. Elmore Reservoir District | 10063 | 15400 | 7 of 12 | 8566 | 685 | CORROSIVE + FLAMMABLE + OXIDIZER  (show UN1219, UN1791) | 290 sets FLAG\_PLACARD | Perasan in front. Alcohol, bleach and caustic behind the bulkhead. |
| T-21 | DRV-06 | B N | BOI+ONT | 06:15 | 13:24 | 7.15 | 1. Highline Commissary Kitchens<br>2. Overland Aquatic Center<br>3. Payette Bottoms Dairy<br>4. Snake River Onion Rings | 6944 | 15800 | 8 of 12 | 886 | 0 | None | No rule fires. Released | 886 lb of hazmat. No placards, so no residue totes on this truck. Heat on: D-30 and N-7. |
| T-14 | DRV-04 | B | BOI+MTH | 06:15 | 12:24 | 6.15 | 1. Sawtooth Regional Hospital - EVS<br>2. Overland Aquatic Center<br>3. Desert Gate Aquatics<br>4. Hammett Valley Produce | 6266 | 9500 | 7 of 8 | 954 | 0 | None | No rule fires. Released | 954 lb of hazmat. 46 lb under the placard limit. Add nothing. Heat on: QT-10. Alcohol and bleach cases at the tail, away from Pool Shock. |
| T-12 | DRV-07 | D | CAN | 06:30 | 10:12 | 3.7 | 1. Karcher Road Creamery<br>2. Lakeshore Frozen Vegetables | 2870 | 5000 | 2 of 4 | 850 | 0 | None | No rule fires. Released | 850 lb of hazmat. No placards. DRV-07 is non-CDL: T-12 and T-14 only. |

**Sheet: THU\_LOADS**

| Unload first, then load returns. Load the truck in reverse: last stop goes on first, at the nose. Acids and caustics each on their own containment pallet, strapped, never stacked. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| "Show UN" means the four-digit number goes on all four sides with the placard, because the number on the tote cannot be seen from outside the box. |   |   |   |   |   |   |   |   |   |   |   |
| Truck | Driver | Stop | Customer | Action | Order or return | SKU | Product | Qty | Bay | Return status | Placards when leaving this stop |
| T-24 | DRV-02 | 0 | Yard, loaded |   |   |   |   |   |   |   | CORROSIVE + OXIDIZER  (show UN1824, UN3149, UN3264) |
| T-24 | DRV-02 | 1 | Three Island Dairy | Deliver | SO-88426 | 102055 | AC-20 ACID CIP, DRUM 55 | 1 | REAR |   |   |
| T-24 | DRV-02 | 1 | Three Island Dairy | Deliver | SO-88426 | 302055 | CAUSTIC SODA 25%, DRUM 55 | 1 | REAR |   | CORROSIVE + OXIDIZER  (show UN1824, UN3149, UN3264) |
| T-24 | DRV-02 | 2 | Blue Heart Dairy Partners | Deliver | SO-88415 | 102055 | AC-20 ACID CIP, DRUM 55 | 2 | REAR |   | CORROSIVE + OXIDIZER  (show UN1824, UN3149, UN3264) |
| T-24 | DRV-02 | 3 | Niagara Springs Dairy | Deliver | SO-88412 | 102275 | AC-20 ACID CIP, TOTE 275 | 1 | REAR |   |   |
| T-24 | DRV-02 | 3 | Niagara Springs Dairy | Deliver | SO-88412 | 105055 | DAIRY-BRITE CA-50, DRUM 55 | 2 | REAR |   | CORROSIVE + OXIDIZER  (show UN1824, UN3149) |
| T-24 | DRV-02 | 4 | Perrine Milk Ingredients | Deliver | SO-88417 | 301275 | CAUSTIC SODA 50%, TOTE 275 | 1 | REAR |   |   |
| T-24 | DRV-02 | 4 | Perrine Milk Ingredients | Deliver | SO-88417 | 401275 | PERASAN 5, TOTE 275 | 1 | FRONT |   | CORROSIVE |
| T-24 | DRV-02 | 5 | Canyon Bluff Cheese | Deliver | SO-88420 | 102055 | AC-20 ACID CIP, DRUM 55 | 2 | REAR |   |   |
| T-24 | DRV-02 | 5 | Canyon Bluff Cheese | Deliver | SO-88420 | 702055 | NEUTRAL FOAM N-7, DRUM 55 | 1 | FRONT |   |   |
| T-24 | DRV-02 | 5 | Canyon Bluff Cheese | Pick up | RT-3307 | 201275 | SODIUM HYPOCHLORITE 12.5%, TOTE 275 | 2 | REAR | RESIDUE | CORROSIVE  (show UN1791) |
| T-31 | DRV-01 | 0 | Yard, loaded |   |   |   |   |   |   |   | CORROSIVE  (show UN1791, UN1824, UN3266) |
| T-31 | DRV-01 | 1 | Deer Flat Dairy | Deliver | SO-88433 | 201275 | SODIUM HYPOCHLORITE 12.5%, TOTE 275 | 1 | OPEN |   |   |
| T-31 | DRV-01 | 1 | Deer Flat Dairy | Deliver | SO-88433 | 202055 | FOAM-KLEEN 360, DRUM 55 | 1 | OPEN |   |   |
| T-31 | DRV-01 | 1 | Deer Flat Dairy | Pick up | RT-3314 | 202275 | FOAM-KLEEN 360, TOTE 275 | 1 | OPEN | RESIDUE | CORROSIVE  (show UN1824, UN3266) |
| T-31 | DRV-01 | 2 | Canyon Rim Potato Products | Deliver | SO-88436 | 302275 | CAUSTIC SODA 25%, TOTE 275 | 1 | OPEN |   |   |
| T-31 | DRV-01 | 2 | Canyon Rim Potato Products | Deliver | SO-88436 | 701275 | PROPYLENE GLYCOL USP, TOTE 275 | 2 | OPEN |   |   |
| T-31 | DRV-01 | 2 | Canyon Rim Potato Products | Pick up | RT-3312 | 302275 | CAUSTIC SODA 25%, TOTE 275 | 3 | OPEN | RINSED | CORROSIVE  (show UN3266) |
| T-31 | DRV-01 | 3 | Fruitland Water Utility | Deliver | SO-88447 | 201015 | SODIUM HYPOCHLORITE 12.5%, CARBOY 15 | 4 | OPEN |   | CORROSIVE  (show UN3266) |
| T-31 | DRV-01 | 4 | Malheur Butte Dairy | Deliver | SO-88441 | 202275 | FOAM-KLEEN 360, TOTE 275 | 1 | OPEN |   |   |
| T-31 | DRV-01 | 4 | Malheur Butte Dairy | Deliver | SO-88441 | 604055 | HOOFGUARD CU-25, DRUM 55 | 1 | OPEN |   | CORROSIVE  (show UN3266) |
| T-31 | DRV-01 | 5 | Snake River Onion Rings | Pick up | RT-3311 | 302275 | CAUSTIC SODA 25%, TOTE 275 | 2 | OPEN | RESIDUE | CORROSIVE  (show UN1824, UN3266) |
| T-26 | DRV-03 | 0 | Yard, loaded |   |   |   |   |   |   |   | CORROSIVE + FLAMMABLE + OXIDIZER  (show UN1219, UN1791) |
| T-26 | DRV-03 | 1 | Bench Street Brewing | Deliver | SO-88450 | 501135 | ISOPROPYL ALCOHOL 99%, MINI-TOTE 135 | 1 | REAR |   |   |
| T-26 | DRV-03 | 1 | Bench Street Brewing | Deliver | SO-88450 | 401015 | PERASAN 5, CARBOY 15 | 2 | FRONT |   | CORROSIVE  (show UN1791) |
| T-26 | DRV-03 | 2 | Grayling Brewing Co-op | Deliver | SO-88459 | 701055 | PROPYLENE GLYCOL USP, DRUM 55 | 3 | FRONT |   |   |
| T-26 | DRV-03 | 2 | Grayling Brewing Co-op | Deliver | SO-88459 | 302055 | CAUSTIC SODA 25%, DRUM 55 | 1 | REAR |   | CORROSIVE  (show UN1791) |
| T-26 | DRV-03 | 3 | Ten Mile Creek Water District | Deliver | SO-88458 | 201015 | SODIUM HYPOCHLORITE 12.5%, CARBOY 15 | 6 | REAR |   | CORROSIVE  (show UN1791) |
| T-26 | DRV-03 | 4 | Elmore Reservoir District | Deliver | SO-88427 | 201275 | SODIUM HYPOCHLORITE 12.5%, TOTE 275 | 2 | REAR |   | None |
| T-21 | DRV-06 | 0 | Yard, loaded |   |   |   |   |   |   |   | None |
| T-21 | DRV-06 | 1 | Highline Commissary Kitchens | Deliver | SO-88453 | 803050 | DEXTROSE MONOHYDRATE, BAG 50 LB | 20 | OPEN |   |   |
| T-21 | DRV-06 | 1 | Highline Commissary Kitchens | Deliver | SO-88453 | 702015 | NEUTRAL FOAM N-7, CARBOY 15 | 4 | OPEN |   | None |
| T-21 | DRV-06 | 2 | Overland Aquatic Center | Deliver | SO-88455 | 103004 | MURIATIC ACID 31%, CASE 4X1 GAL | 6 | OPEN |   | None |
| T-21 | DRV-06 | 3 | Payette Bottoms Dairy | Deliver | SO-88446 | 102055 | AC-20 ACID CIP, DRUM 55 | 1 | OPEN |   |   |
| T-21 | DRV-06 | 3 | Payette Bottoms Dairy | Deliver | SO-88446 | 105055 | DAIRY-BRITE CA-50, DRUM 55 | 1 | OPEN |   | None |
| T-21 | DRV-06 | 4 | Snake River Onion Rings | Deliver | SO-88443 | 803050 | DEXTROSE MONOHYDRATE, BAG 50 LB | 60 | OPEN |   |   |
| T-21 | DRV-06 | 4 | Snake River Onion Rings | Deliver | SO-88443 | 802050 | POTASSIUM SORBATE FCC, BOX 50 LB | 12 | OPEN |   |   |
| T-21 | DRV-06 | 4 | Snake River Onion Rings | Deliver | SO-88443 | 703005 | DEFOAMER D-30, PAIL 5 GAL | 6 | OPEN |   | None |
| T-14 | DRV-04 | 0 | Yard, loaded |   |   |   |   |   |   |   | None |
| T-14 | DRV-04 | 1 | Sawtooth Regional Hospital - EVS | Deliver | SO-88451 | 602004 | QT-10 SANITIZER, CASE 4X1 GAL | 12 | OPEN |   |   |
| T-14 | DRV-04 | 1 | Sawtooth Regional Hospital - EVS | Deliver | SO-88451 | 502032 | IPA 70% SURFACE SPRAY, CASE 12X32 OZ | 16 | OPEN |   |   |
| T-14 | DRV-04 | 1 | Sawtooth Regional Hospital - EVS | Deliver | SO-88451 | 201004 | SODIUM HYPOCHLORITE 12.5%, CASE 4X1 GAL | 10 | OPEN |   | None |
| T-14 | DRV-04 | 2 | Overland Aquatic Center | Deliver | SO-88455 | 203050 | POOL SHOCK CH-65 GRANULAR, PAIL 50 LB | 10 | OPEN |   | None |
| T-14 | DRV-04 | 3 | Desert Gate Aquatics | Deliver | SO-88429 | 203050 | POOL SHOCK CH-65 GRANULAR, PAIL 50 LB | 8 | OPEN |   |   |
| T-14 | DRV-04 | 3 | Desert Gate Aquatics | Deliver | SO-88429 | 804050 | SODIUM BICARBONATE USP/FCC, BAG 50 LB | 20 | OPEN |   | None |
| T-14 | DRV-04 | 4 | Hammett Valley Produce | Deliver | SO-88431 | 801050 | SALT, FOOD GRADE FINE, BAG 50 LB | 40 | OPEN |   |   |
| T-14 | DRV-04 | 4 | Hammett Valley Produce | Deliver | SO-88431 | 701055 | PROPYLENE GLYCOL USP, DRUM 55 | 2 | OPEN |   | None |
| T-12 | DRV-07 | 0 | Yard, loaded |   |   |   |   |   |   |   | None |
| T-12 | DRV-07 | 1 | Karcher Road Creamery | Deliver | SO-88434 | 102015 | AC-20 ACID CIP, CARBOY 15 | 2 | OPEN |   | None |
| T-12 | DRV-07 | 2 | Lakeshore Frozen Vegetables | Deliver | SO-88437 | 102015 | AC-20 ACID CIP, CARBOY 15 | 3 | OPEN |   |   |
| T-12 | DRV-07 | 2 | Lakeshore Frozen Vegetables | Deliver | SO-88437 | 801050 | SALT, FOOD GRADE FINE, BAG 50 LB | 40 | OPEN |   | None |

**Sheet: THU\_RETURNS**

| Return | Customer | What | Pick up by | Collected | Truck and stop | Why there |
|---|---|---|---|---|---|---|
| RT-3307 | Canyon Bluff Cheese | 2 bleach totes, residue | 01/22 | Thu 01/22 | T-24, stop 5 | Last stop. All acid is off the truck by then. Needs a shipping paper. |
| RT-3311 | Snake River Onion Rings | 2 caustic 25% totes, residue | 01/22 | Thu 01/22 | T-31, stop 5 | Pickup only. T-21 delivers here but cannot take hazmat totes: its driver has no hazmat endorsement. Needs a shipping paper. |
| RT-3312 | Canyon Rim Potato Products | 3 caustic 25% totes, rinsed | 01/22 | Thu 01/22 | T-31, stop 2 | Not hazmat. Get the signed rinse certificate and check that hazard labels are off. |
| RT-3314 | Deer Flat Dairy | 1 Foam-Kleen tote, residue | 01/28 | Thu 01/22 | T-31, stop 1 | Six days early. The truck is there and rides no acid. Needs a shipping paper. |
| RT-3309 | Niagara Springs Dairy | 1 AC-20 tote, residue | 01/27 | Fri 01/23 | T-28, stop 4 | Not Thursday: T-24 takes on bleach totes later in the route, and acid residue cannot ride with them. Friday it goes on last, after all chlorine is off. Needs a shipping paper. |

**Sheet: THU\_NOT\_GOING**

| Customer Service calls all five customers Wednesday, and Overland Aquatic, whose order comes complete but on two trucks. The Friday loads pass the same rules. T-28 is back Friday; nothing on it needs heat unless the low drops to 8 F (Foam-Kleen). |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Order | Customer | What | Level | Why not Thursday | Goes | On | Terms |
| SO-88415 | Blue Heart Dairy Partners | 1 tote bleach 12.5% (201275) | FIRM | Rule 120. Cannot ride with the AC-20 on T-24. It needs a second placarded truck to Magic Valley, and all three hazmat drivers are used. | Fri 01/23 | T-28, DRV-05, stop 1 | Partials accepted. Balance due Mon 01/26. No charge if met. \$450 if missed. |
| SO-88434 | Karcher Road Creamery | 1 drum peroxide 35% (402055) | FIRM | Rule 240 needs a bulkhead between it and the AC-20. T-24 and T-26 are both in other zones. The trucks that pass Canyon have no bulkhead and already carry class 8: T-12 and T-21 acid, T-31 bleach and caustic. | Fri 01/23 | T-26, DRV-03, stop 1 | Partials accepted. Balance due Mon 01/26. No charge if met. \$750 if missed. |
| SO-88424 | Rock Creek Dairy | 3 drums Foam-Kleen (202055) | FLEX | Rule 220. Chlorine product cannot ride with the acids on T-24. 1,752 lb needs a hazmat driver. | Fri 01/23 | T-28, DRV-05, stop 2 | Latest date Mon 01/26. |
| SO-88440 | Kuna Butte Water &amp; Sewer | 2 drums bleach (201055) | FLEX | 1,146 lb needs a hazmat driver. T-31 is the only placarded truck in Canyon and has 321 lb of payload left. | Fri 01/23 | T-26, DRV-03, stop 2 | Latest date Mon 01/26. |
| SO-88423 | Clear Lakes Trout Processing | 80 bags salt (801050) | FLEX | 4,040 lb. T-24 is full. | Fri 01/23 | T-28, DRV-05, stop 3 | Latest date Tue 01/27. |
| SO-88423 | Clear Lakes Trout Processing | 2 carboys GX-45 (603015) | FLEX | Rule 130. Poison label cannot ride with food, so it is split from the salt. T-24 has 99 lb of payload left. | Mon 01/26 | First Magic Valley truck with no food on it. 290 lb, so any driver if it adds up under 1,001 lb. Plan the 27th as backup. | Partials accepted. Latest date Tue 01/27. |

## Memo\_DISP-2291\_Dispatch\_Rules.docx

[Open the file](output/Memo_DISP-2291_Dispatch_Rules.docx) · Word document, 38 KB

**Lucky Peak Chemical Supply MEMO**

**To:** Douglas Lawson, VP Operations **Copy:** Lisa Andrews **From:** Logistics Engineering **Date:** 01/21/2026  
**Subject:** DISP-2291. Load build and dispatch rules, SOP-DSP-014 Rev D

The 20 rules are ready to key. On the last six weeks they stop 68 of 141 routes: 32 because the freight could not ride together and 36 because the driver was not qualified for the load. Trucks are not what limits us. Hazmat drivers are.

##### What changes

- Acid never rides with a chlorine product. That now includes Dairy-Brite (an acid), Foam-Kleen and Pool Shock (chlorine), and residue in returned totes. Bannock allows no exceptions, so nobody can release this hold.

- Placards go by all hazmat added together, 1,001 lb or more, or by any hazmat tote, full or residue. We were counting product by product.

- Peroxide, Perasan and Pool Shock ride behind a bulkhead from corrosives and alcohol. Biocide GX-45, which carries a poison label, never rides with food.

- Returns are planned the day before. Order conflicts show while the customer is on the phone. The TMS checks license, hazmat date and tank endorsement.

##### What the replay showed

- **Freight:** 15 of the 32 were acid with chlorine. One same-day change fixes 18 of the 32 (bay, stop order, return, truck, or one drop). For the other 14, a drop waits or the day is rebuilt.

- **Placards:** 90 routes needed them. 31 never had them, and on 21 of those the only cause was a residue tote picked up on the way.

- **Drivers:** those on shift could have covered 10 of 28 days. It becomes 19 of 28 if residue totes ride only with hazmat drivers.

- **Thursday:** 20 of 25 orders go complete. Blue Heart’s bleach tote and Karcher’s peroxide drum follow Friday, and both customers accept partials. Three FLEX orders wait, all inside their dates. No late charges. T-24 is 99 lb under its limit and must go over the scale.

##### Asks I am turning down

- **Stephanie, never split an order.** We split only when the products cannot legally or safely share a truck. Agreement 2.5 allows it at no charge. It would have touched 9 of 589 deliveries.

- **Stephanie, leave returns alone.** 90 of the 176 totes we collected were still hazmat. The 10-day promise stays. They ride with a hazmat driver.

- **Stephanie, use case packs.** Muriatic and 99% alcohol cases are not limited quantity: the bottles are 1 gallon and the limit is 1 liter. Both flags change. Bleach, QT-10 and IPA spray cases are fine.

- **James, no acid with caustic, and no class 8 with 5.1 even with a bulkhead.** This would stop 19 more routes. Bannock reviewed both practices and accepts them. He does get his one-page dock card.

Tiffany, Jose and Pam get what they asked for.

##### What I need you to decide

1.  **Hazmat tests for DRV-04 and DRV-08 now, and ask DRV-06.** \$1,200 of Pam’s \$3,000. It takes 6 to 8 weeks. DRV-03 is current again. Counting him, the history days we could cover go from 11 to 22 of 28, or from 23 to 26 if residue totes also ride only with hazmat drivers. With one more hazmat driver, every firm line would go this Thursday. Also send DRV-02 and DRV-05 for the tank endorsement: five routes needed it and they did not have it. I have no price for that test.

2.  **Take the replay to counsel this week, before anyone writes to Bannock.** It shows 15 loads against policy Condition 1, 28 placarded routes run by drivers with no hazmat endorsement, and 7 by DRV-03 after his expired on 11/30. Counsel should also ask Bannock whether drained empty drums count. The letter names only totes, and we do not track what drums held.

3.  **Go live Monday, February 2,** so Arthur has two weeks beside it. Until then, dispatch works from the dock card by hand.

4.  **Name who owns the desk and the SOP after February 13.** That person and any relief need DOT hazmat training first.

## SOP-DSP-014\_RevD\_Load\_Build\_and\_Dispatch.docx

[Open the file](output/SOP-DSP-014_RevD_Load_Build_and_Dispatch.docx) · Word document, 51 KB

#### Load Build and Dispatch

| **Document**    | SOP-DSP-014                                                                                                            |
|-----------------|------------------------------------------------------------------------------------------------------------------------|
| **Revision**    | D. Replaces Rev C of 04/08/2019                                                                                        |
| **Effective**   | On approval. Planned start 02/02/2026                                                                                  |
| **Owner**       | Dispatch. Name to be set by the VP Operations before 02/13/2026                                                        |
| **Approved by** | VP Operations: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ EHS (acting): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Next review** | One year after approval, or sooner if a rule changes                                                                   |

**New to the desk? Read sections 4 and 7 first.** If it is early morning and something has changed, go to section 9. The one-page card in Appendix A hangs by the dock door.

##### 1. Purpose and scope

This procedure covers company trucks from order entry until the truck is back in the yard. It includes returned totes and drums. The RouteDesk TMS runs the rules. This document tells you what to do before, during and after. Common carrier shipments are covered by SOP-SHP-006.

**The one thing to know.** When the TMS holds a load, nobody can release it. Not Dispatch, not EHS, not the VP. You change the load and close it again.

##### 2. Who does what

| **Role**                   | **Job**                                                                                     | **Phone** |
|----------------------------|---------------------------------------------------------------------------------------------|-----------|
| Customer Service           | Keys orders and return requests. Tells the customer about splits.                           |           |
| Dispatcher                 | Builds and closes loads. Writes the placard list and the residue shipping papers.           |           |
| Warehouse supervisor       | Stages loads by 4:30 a.m. Checks pallets, bays and straps. Signs the load sheet.            |           |
| Driver                     | Checks the load. Hangs, changes and removes placards. Scans every return before loading it. |           |
| EHS (Lisa Andrews, acting) | Sets up new items. Clears rule 110. Signs the hold record.                                  |           |
| Driver lead (Jose Hayes)   | Finds a replacement driver.                                                                 |           |
| VP Operations              | Decides when a FIRM order cannot go on its date.                                            |           |

Anyone who builds, loads, or drives hazmat needs current DOT hazmat training (49 CFR 172.704). That includes a relief dispatcher.

##### 3. The day

| **When**       | **What**                                                                              | **Who**           |
|----------------|---------------------------------------------------------------------------------------|-------------------|
| All day        | Orders and returns keyed. Splits and item holds show on the screen.                   | Customer Service  |
| 2:00 p.m.      | Cutoff. Open orders and return requests are pulled.                                   | Dispatcher        |
| 2:00 to 5:30   | Build and close every load (sections 6 and 7). Write placards and papers (section 8). | Dispatcher        |
| Before 5:30    | Call every customer whose freight is moving to another day or coming on two trucks.   | Customer Service  |
| By 4:30 a.m.   | Loads staged, checked and signed (section 9).                                         | Warehouse         |
| From 5:00 a.m. | Magic Valley (MAG) and McCall (MCC) leave first. They take the whole day.             | Driver            |
| On return      | Unload returns, placards down, papers in (section 11).                                | Driver, Warehouse |

##### 4. What can ride with what

Go by this table, not by aisle or storage code. Foam-Kleen is in the caustic aisle and contains bleach. Dairy-Brite needs no placard and is an acid.

| **Group**                 | **Products**                                                 | **Never on the same truck**                                                                               | **Needs the bulkhead between**                                                                                                     |
|---------------------------|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Acid** (ACD)            | Phosphoric 75%, AC-20, Muriatic, Sulfuric, Dairy-Brite       | Any chlorine product. No bulkhead, pack size or stop order gets around this if both are on board at once. | Perasan, Peroxide 35% (Dairy-Brite is exempt)                                                                                      |
| **Chlorine** (CHL)        | Bleach 12.5%, Foam-Kleen 360, Pool Shock                     | Any acid                                                                                                  | Bleach and Foam-Kleen: from Perasan, Peroxide and Pool Shock. Pool Shock: from everything corrosive, alcohol, Perasan and Peroxide |
| **Peroxide** (PER)        | Perasan 5, Peroxide 35%                                      |                                                                                                           | Everything corrosive, alcohol, Pool Shock                                                                                          |
| **Poison label** (TOX)    | Biocide GX-45                                                | Any food ingredient                                                                                       | Perasan, Peroxide, Pool Shock                                                                                                      |
| **Caustic** (CAU)         | Caustic 50%, Caustic 25%                                     |                                                                                                           | Perasan, Peroxide, Pool Shock                                                                                                      |
| **Other corrosive** (COR) | Bisulfite 38%, QT-10                                         |                                                                                                           | Perasan, Peroxide, Pool Shock                                                                                                      |
| **Flammable** (FLM)       | Alcohol 99%, IPA spray                                       |                                                                                                           | Perasan, Peroxide, Pool Shock                                                                                                      |
| **Food** (FOD)            | Salt, Sorbate, Dextrose, Bicarbonate                         | GX-45                                                                                                     | Shrink-wrap when it rides with any chemical                                                                                        |
| **No limit** (GEN)        | HoofGuard, Glycol, Neutral Foam N-7, Defoamer D-30, Soda ash |                                                                                                           |                                                                                                                                    |

- **Acid with caustic is allowed.** Each product sits on its own containment pallet, strapped, never stacked. Dairies need both.

- **Bisulfite** gives off gas with acid and reacts with bleach. The law does not bar it. Put it on its own containment pallet in the other bay or at the other end of the deck.

- **Limited quantity (LQ) cases** are exempt from the bulkhead and from placards. They are not exempt from the acid and chlorine rule. Only three items are LQ: bleach 4x1 gal, QT-10 4x1 gal and IPA spray 12x32 oz.

- **A returned tote counts as what it last held.** RESIDUE means still hazardous. RINSED means it counts as nothing.

**The bulkhead.** Only T-24 and T-26 have one. Distance along an open deck and shrink wrap do not count as separation.

##### 5. Orders and return requests (Customer Service)

**5.1** **Key the order.** If a message comes up, deal with it while the customer is on the phone.

| **Message**                    | **What to do**                                                                                                                                                                                                          |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Item setup not finished (110)  | Do not promise a date. Call EHS. EHS fills in the item. Then **save the order again**, so the other checks run.                                                                                                         |
| Split acid from chlorine (120) | The order is now two orders. Say: "These two products cannot share a truck. You get both on the same date, on two trucks, at no charge." If they accept partials, the second part may come up to 2 business days later. |
| Split biocide from food (130)  | Same wording. GX-45 comes on its own truck.                                                                                                                                                                             |

**5.2** **Key a return request the same day.** Ask four questions: how many, what did each last hold, has it been triple-rinsed, and is the signed rinse certificate ready.

- RINSED: only if the customer has the certificate and the hazard labels are off. Everything else is RESIDUE. Never leave it blank.

- Pick up by: 10 business days from the request.

- Drums: key as EMPTY-DR55. The customer must have them drained, bunged and labeled.

**5.3** Returns keyed before 2:00 p.m. can be planned for the next day. Do not phone a driver with a return. He cannot take one that is not on his load sheet unless the handheld clears it (step 10.5).

##### 6. Build the loads (Dispatcher, 2:00 p.m.)

**6.1** Pull open orders and returns. Check which trucks and drivers are out. Count your hazmat drivers. **That number is the most placarded trucks you can send.**

**6.2** Place freight in this order:

- Orders that need a bulkhead. They go on T-24 or T-26.

- All other hazmat totes and mini-totes, full or residue, with hazmat drivers.

- In each zone, acids on one truck and chlorine products on another.

- Products that can freeze, on heated trucks (step 6.7).

- Everything else, where there is room.

**6.3** **Give every line a bay.** On T-24 and T-26 enter FRONT or REAR for deliveries and returns. Put peroxides in front and everything corrosive in the rear. If a bay is blank, the TMS cannot check it. Other trucks are OPEN.

**6.4** **Plan the returns.** Residue totes ride only with a hazmat driver. An acid tote goes on after the last chlorine product is off. A chlorine tote goes on after the last acid is off. If neither works, use another truck or day inside the 10 business days. Each tote takes one pallet position.

**6.5** **Check the zones and hours.** Add 0.6 hour for every stop, pickup-only stops included. Stay at or under 10.5 hours. One route per truck and per driver each day. A pairing not listed does not work.

| **Zones** | **Hours** | **Zones**       | **Hours** | **Zones** | **Hours** |
|-----------|-----------|-----------------|-----------|-----------|-----------|
| BOI       | 2.0       | MAG             | 5.5       | BOI + ONT | 4.75      |
| CAN       | 2.5       | MCC             | 5.5       | BOI + MTH | 3.75      |
| ONT       | 3.5       | BOI + CAN       | 3.25      | BOI + MCC | 6.25      |
| MTH       | 3.0       | CAN + ONT       | 4.25      | MTH + MAG | 6.25      |
|           |           | BOI + CAN + ONT | 5.0       |           |           |

| **Zone** | **Covers**                                       | **Zone** | **Covers**                                 |
|----------|--------------------------------------------------|----------|--------------------------------------------|
| BOI      | Boise, Meridian, Eagle, Garden City              | MTH      | Mountain Home, Hammett, Glenns Ferry       |
| CAN      | Nampa, Caldwell, Kuna, Homedale, Wilder, Marsing | MAG      | Gooding, Wendell, Jerome, Twin Falls, Buhl |
| ONT      | Ontario OR, Fruitland, Payette, Weiser           | MCC      | Cascade, Donnelly, McCall                  |

**6.6** **Check weight and positions.** One product per pallet position. A part pallet takes a whole position. Weigh any truck planned within 500 lb of its payload: containment pallets are not in the item weights.

| **Truck** | **Payload lb** | **Positions** | **Heated** | **Bulkhead** | **Driver license** |
|-----------|----------------|---------------|------------|--------------|--------------------|
| T-12      | 5,000          | 4             | No         | No           | Any                |
| T-14      | 9,500          | 8             | Yes        | No           | Any                |
| T-21      | 15,800         | 12            | Yes        | No           | A or B             |
| T-24      | 15,000         | 6 + 6         | Yes        | **Yes**      | A or B             |
| T-26      | 15,400         | 6 + 6         | No         | **Yes**      | A or B             |
| T-28      | 15,800         | 12            | Yes        | No           | A or B             |
| T-31      | 16,000         | 12            | No         | No           | A or B             |

**6.7** **Enter the forecast low for the coldest place on the route, on every load.** If it is blank, the TMS does not check for freezing. A product goes on a heated truck when its freeze point is at or above the low.

| **Freezes at** | **Product**                     | **Freezes at** | **Product**                           |
|----------------|---------------------------------|----------------|---------------------------------------|
| 58 F           | Caustic 50%                     | 14 F           | HoofGuard                             |
| 36 F           | Bisulfite                       | 12 F           | Dairy-Brite                           |
| 32 F           | Neutral Foam N-7, Defoamer D-30 | 8 F            | Foam-Kleen                            |
| 30 F           | QT-10, cases too                | 1 F and below  | Caustic 25%, acids, bleach, peroxides |

**6.8** **Pick the driver.** Ask three questions about the load at its heaviest point on the route.

| **Question**                                                                                                                        | **If yes, the driver needs**                            |
|-------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| Is the truck T-21, T-24, T-26, T-28 or T-31?                                                                                        | Class A or B license                                    |
| Does it need placards on any leg? (section 8)                                                                                       | H or X endorsement, not expired on the day of the route |
| Do the full totes and mini-totes add up to 1,000 gal? Four 275s do. Count every product, glycol too. Do not count returned empties. | N or X endorsement                                      |
| Yes to both of the last two?                                                                                                        | X. H alone or N alone is not enough                     |

The TMS driver record is the master list. As of 01/19/2026:

| **Driver**     | **License** | **Placarded loads** | **1,000 gal of totes** | **Trucks**                                                        |
|----------------|-------------|---------------------|------------------------|-------------------------------------------------------------------|
| DRV-01, DRV-03 | A, X        | Yes                 | Yes                    | All                                                               |
| DRV-02, DRV-05 | B, H        | Yes                 | No                     | All                                                               |
| DRV-06         | B, N        | No                  | Yes                    | All                                                               |
| DRV-04, DRV-08 | B           | No                  | No                     | All                                                               |
| DRV-07, DRV-09 | D           | **Never**           | No                     | **T-12 and T-14 only.** No Oregon until a medical card is on file |

##### 7. Close the load

**7.1** Close each load in the TMS. The first rule that fires is the only one you see. Fix it and close again. **Keep going until you see a placard message or no message.**

| **Rule**                         | **It means**                                                              | **Fix**                                                                                        |
|----------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| 210 Unknown item                 | An item is not set up                                                     | Take it off, or have EHS finish the item                                                       |
| 220 Acid with chlorine           | Both are on board on some leg                                             | Move one to another truck. If one is a return, pick it up later in the route or on another day |
| 230 Biocide with food            | GX-45 and food on board                                                   | Move one to another truck                                                                      |
| 240 Oxidizer in bay              | Perasan, Peroxide or Pool Shock in the same bay as a corrosive or alcohol | Use T-24 or T-26, one on each side                                                             |
| 250 Peroxide and pool shock      | Both in one bay                                                           | Same as 240, or two trucks                                                                     |
| 260 Non-CDL driver               | Class D driver on a CDL truck                                             | Change the driver or the truck                                                                 |
| 270 Tank endorsement             | 1,000 gal or more in full totes                                           | Driver with N or X, or take a tote off                                                         |
| 280 Freeze risk                  | Cold truck, freeze point at or above the low                              | Heated truck, or wait for a warmer day before its latest date                                  |
| 290, 292 Placards, driver OK     | **The load is released.** It needs placards                               | Go to section 8                                                                                |
| 294, 296 Placards, driver not OK | No current hazmat endorsement                                             | Driver with a current H or X. If a residue tote is the cause, move the tote                    |

**7.2** For every hold under rules 220, 240, 250, 320 or 330, fill in the hold record (Appendix C). The insurer requires it. EHS signs it the next business day. The load does not wait for the signature.

**7.3** If you change the driver, truck, bay, stop order, freight or returns after closing, **reopen the load and close it again.** The TMS does not recheck by itself.

##### 8. Placards and papers

**8.1** **When.** The truck needs placards on every leg where either is true:

- A hazmat tote or mini-tote is on board, full or residue, at any weight. The 135 gal alcohol mini-tote counts.

- All full hazmat containers **added together** weigh 1,001 lb or more. Do not count LQ cases, HoofGuard (class 9) or empty drums.

**8.2** **Which.** One for each class on board, on all four sides: CORROSIVE for class 8, OXIDIZER for 5.1, FLAMMABLE for 3. LQ cases and rinsed totes do not count.

**8.3** **Numbers.** For every hazmat tote on board, show its four-digit UN number on all four sides too. The number on the tote cannot be seen through the box. A HoofGuard tote needs 3082 shown, but no placard.

**8.4** **Write the placards for each leg on the load sheet:** at the gate, then after each stop. They go up when needed and come down when the last product of that class is off.

**8.5** **Papers for deliveries** print from the TMS. **Papers for returns do not.** Write one for every residue tote before the truck leaves. Use the same description as for the full tote, plus the words "RESIDUE: Last Contained". Example: 1 IBC, RESIDUE: Last Contained UN3264, Corrosive liquid, acidic, inorganic, n.o.s. (phosphoric acid, nitric acid), 8, PG II.

**8.6** Rinsed totes need no paper. Keep the rinse certificate. Empty drums going to the reconditioner need no paper and no placards.

**8.7** The driver box holds: load sheet with placards by leg, shipping papers, blank residue papers, and placards for all three classes.

##### 9. Stage, check and go (by 4:30 a.m.)

**9.1** **Warehouse.** Load the last stop first. Check each line against its bay. Acids and caustics each on their own containment pallet, strapped, never stacked. Never put a corrosive over or beside an oxidizer. Sign the load sheet.

**9.2** **Driver.** Count the load. Check for leaks and loose bungs. Check your license, medical card and spill kit. Turn the heat on if the sheet says heated. Hang the placards for the first leg. Sign.

**9.3** **If something changed overnight,** use this table. Then close the load again (step 7.3).

| **What happened**       | **What to do**                                                                                                                                                     |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A hazmat driver is out  | Swap in another current H or X driver. If none, hold the placarded truck with the most FLEX freight and the fewest FIRM stops. Do not send it with another driver. |
| Any other driver is out | Swap drivers by the table in 6.8. Call the driver lead.                                                                                                            |
| A truck is down         | Move the load to a truck that matches it: bulkhead, heat, payload. If it needed T-24 or T-26, only the other one will do.                                          |
| The TMS holds the load  | Fix it by the table in 7.1. **Do not call anyone for a release. There is none.**                                                                                   |
| The truck is overweight | Pull a FLEX order or a partial that the customer accepts.                                                                                                          |
| A leak on the dock      | Stop. Keep people upwind. If acid and a chlorine product may have met, clear the building and call 911. Then call EHS.                                             |
| Road closed or chain-up | Hold the truck. Call Customer Service at opening.                                                                                                                  |

##### 10. On the road (Driver)

**10.1** Run the stops in the order on the sheet. The order is part of the safety check. To change it, call Dispatch. Dispatch closes the load again before you go on.

**10.2** At every stop, unload first. Then load returns.

**10.3** **Scan every return before you load it,** planned or not. Enter RESIDUE or RINSED and the bay. RINSED only if you hold the signed certificate and the hazard labels are off. If the handheld says hold, leave it and tell Dispatch.

**10.4** Before you leave each stop, set the placards to match the sheet.

**10.5** **A return that is not on your sheet:** scan it. Take it only if the handheld clears it **and**, for a residue tote, you have filled in a residue paper and have the placards. Leave a peroxide or Perasan tote if Pool Shock is on board. Leave any tote you cannot scan.

**10.6** **Drums.** Take only drums that are drained, bunged and labeled. Leave any that drip or slosh. Stand them up and strap them.

**10.7** **A leak.** Pull over away from people. Get out and stay upwind. Keep the shipping papers with you. Call 911, then the emergency number on the papers, then Dispatch. Never open the box to look if acid or bleach is on board.

##### 11. Back in the yard

**11.1** Unload returns. Put acid totes and chlorine totes in separate areas. Put residue and rinsed totes in separate areas.

**11.2** Take all placards down once the last residue tote is off.

**11.3** Turn in the load sheet, papers, rinse certificates and any hold notes.

**11.4** Dispatcher: close the returns in the TMS. Credit \$18 for each rinsed tote with a certificate. Give a new date to every return left behind, inside its 10 business days. Tell Customer Service.

##### 12. When it cannot all go

The rules come first. Then keep freight back in this order:

**12.1** FLEX orders with days left before the latest date.

**12.2** Part of an order for a customer who accepts partials. The balance must arrive within 2 business days.

**12.3** A FIRM one-drop order: do not decide this yourself. Call the VP Operations before 5:30 p.m. Have the late charge from the customer agreement ready. Bleach for a public water system stays on the truck.

Customer Service calls the customer the same afternoon with the new date. "They never complain" is not a reason to hold an order.

**Splitting a one-drop order.** Only when its products may not lawfully or safely share a vehicle (agreement 2.5). All parts still arrive by the order date, unless the customer accepts partials. Being short of space is not a reason to split.

##### 13. Records

| **Record**                          | **Kept by** | **How long**                  |
|-------------------------------------|-------------|-------------------------------|
| Hold record (Appendix C)            | EHS         | 3 years (Bannock Condition 4) |
| Shipping papers, residue papers too | Dispatch    | 2 years                       |
| Rinse certificates                  | Dispatch    | 3 years                       |
| Signed load sheets                  | Dispatch    | 3 years                       |

##### 14. If the TMS is down

**14.1** Use the dock card (Appendix A). For every leg, write down what is on board and answer its questions.

**14.2** A second person checks the sheet and signs. A placarded load also needs the driver to show his license.

**14.3** If you cannot answer a question, the load stays. Key and close every load when the TMS is back.

##### 15. New items and rule changes

**15.1** EHS sets up every new item from the safety data sheet: hazard class, sub-label, packing group, LQ flag, capacity, freeze point. **COMPAT_GRP goes in last.** While it is blank, the item cannot ship.

**15.2** Composition decides the group. Any acid, mineral or organic, is ACD. Anything that can release chlorine is CHL, even a soap. A POISON label is TOX.

**15.3** EHS sets the LQ flag, not Sales. Check it against the inner container: for classes 3, 5.1 and 8, packing group II is 1 L at most and III is 5 L at most for liquids. The case must weigh 66 lb or less.

**15.4** A hazard class we have not carried before (anything but 3, 5.1, 8 or 9) needs new rules first. Leave COMPAT_GRP blank.

**15.5** Only the SOP owner and EHS together can change a rule. IT keys it. All 20 rule slots are in use.

**15.6** When a driver renews, or an endorsement lapses, update the driver record the same day.

##### 16. Revision history

| **Rev** | **Date**    | **Change**                                                                                                                                                                                                                                                                                                                                                                                               |
|---------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A       | 02/2011     | First issue                                                                                                                                                                                                                                                                                                                                                                                              |
| B       | 06/2014     | Added bulkhead trucks                                                                                                                                                                                                                                                                                                                                                                                    |
| C       | 04/2019     | Added storage codes. Removed the paper route board.                                                                                                                                                                                                                                                                                                                                                      |
| D       | On approval | Rules run in the TMS. Placards go by total hazmat weight and by any hazmat tote, not by product. Acid and chlorine rule goes by what is in the product, not by storage code or UN number. Residue totes are hazmat. Returns are planned the day before. Only bulkheads count as separation. Heated trucks go by freeze point and forecast. Driver license, hazmat date and tank endorsement are checked. |

#### Appendix A. Dock card

Hang by the dock door. Check every leg: when loaded, and after each stop.

**1. NEVER on the same truck**

[TABLE]

Every pack size. Residue in totes counts. A bulkhead does not help. Nobody can release it.

**2. Only on T-24 or T-26, one on each side of the wall**

[TABLE]

LQ cases (bleach 4x1, QT-10 4x1, IPA spray) are exempt here. Not in box 1.

**3. Allowed together with care**

| **Acid and caustic**         | Each on its own containment pallet. Strapped. Never stacked. |
|------------------------------|--------------------------------------------------------------|
| **Food and other chemicals** | Shrink-wrap the food.                                        |

**4. Placards and driver**

| Any hazmat **tote or mini-tote**, full or residue | Placards. Current H or X driver.   |
|---------------------------------------------------|------------------------------------|
| All hazmat **added up** is 1,001 lb or more       | Placards. Current H or X driver.   |
| **Four or more** full totes, any product          | N or X driver.                     |
| Non-CDL driver                                    | T-12 or T-14 only. Never placards. |

**Held? Change the load and close it again.**

#### Appendix B. Worked example: T-24 on Thursday, January 22, 2026

Forecast low 26 F. Five orders for Magic Valley and Mountain Home. One return due at Canyon Bluff: 2 bleach totes, residue.

| **Stop**                | **Front bay**           | **Rear bay**                      | **Return**                    |
|-------------------------|-------------------------|-----------------------------------|-------------------------------|
| 1 Three Island Dairy    |                         | 1 drum AC-20, 1 drum Caustic 25%  |                               |
| 2 Blue Heart Dairy      |                         | 2 drums AC-20                     |                               |
| 3 Niagara Springs Dairy |                         | 1 tote AC-20, 2 drums Dairy-Brite |                               |
| 4 Perrine Milk          | 1 tote Perasan          | 1 tote Caustic 50%                |                               |
| 5 Canyon Bluff Cheese   | 1 drum Neutral Foam N-7 | 2 drums AC-20                     | 2 bleach totes, residue, rear |

**1** **Order entry.** Blue Heart also ordered a bleach tote. Rule 120 split it off. It goes Friday on another truck. They accept partials.

**2** **Truck.** Perasan (5.1) and caustic (8) need the bulkhead. Caustic 50% freezes at 58 F and N-7 at 32 F, so the truck must be heated. Only T-24 has both.

**3** **Returns.** The bleach totes can go on only after the last acid is off. Canyon Bluff takes the last AC-20, so it is the last stop. Niagara Springs also has an AC-20 tote waiting. It would still be on board at Canyon Bluff, so it waits until Friday.

**4** **Hours.** MTH + MAG is 6.25. Five stops at 0.6 is 3.0. Total 9.25. Under 10.5.

**5** **Weight.** 14,901 lb against 15,000. That is within 500 lb, so it goes over the scale. If it is over, pull the 2 drums for Blue Heart.

**6** **Positions.** Rear: AC-20 tote 1, AC-20 drums 2, Dairy-Brite 1, two caustics 2. That is 6 of 6. Front: 2 of 6.

**7** **Driver.** Totes are on board, so placards and a hazmat driver. Three full totes are 825 gal, so no tank endorsement. DRV-02 fits.

**8** **Close.** Rule 290 sets the placard flag. The load is released.

**9** **Placards by leg.** Gate to stop 4: CORROSIVE and OXIDIZER. After stop 4 the Perasan is off: OXIDIZER comes down. After stop 5: CORROSIVE stays, for the bleach residue. Show the UN number of each tote on board.

Three Island has one drum of acid and one of caustic: 628 and 606 lb. Counted by product, neither reaches 1,000. Added together they are 1,234 lb and would need placards even with nothing else on the truck.

#### Appendix C. Hold record

One line per hold under rules 220, 240, 250, 320 or 330. Keep for three years.

| **Date** | **Route and truck** | **Rule** | **Products and reason** | **What was changed** | **Closed again by (name)** | **EHS signature and date** |
|----------|---------------------|----------|-------------------------|----------------------|----------------------------|----------------------------|
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
|          |                     |          |                         |                      |                            |                            |
