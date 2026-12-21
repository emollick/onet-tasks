Mary,

**Joyce's answer is no: don't release the CX-40-100 order.** The memo, results workbook and model are ready.

None of the four concepts meets PS-118 section 4 as written:

| | Pattern P7, s (max 75.0) | Gearbox peak, N·m | Also fails on |
|---|---|---|---|
| 1. Mule as built | 105.2 | 1,761 of 640 | motor peak torque |
| 2. CX-40 gearbox | 105.1 | 1,666 of 980 | motor speed, temperature range |
| 3. 5/16 boom | 103.8 | 1,863 of 640 | motor peak torque |
| 4. One filter, 347 ms | 83.3 | 1,144 of 640 | none |
| **Recommended** | **72.9** | **487 of 640** | **none** |

**Recommendation to freeze:** PG-115-70 gearbox, 3/16 boom, and an eight-row motion table with filters set per move. The extension axis and hole order are untouched, and there is no added hardware cost. The numbers Liam types in are on page 2 of the memo.

**Why not the CX-40:** it raises the first slew mode about 7% at hole 2; it does not double it. Marlow rates it from −10 to +40 °C, and PS-118 asks for −23 to +43 °C.

**Model against the tests:** the two first-mode frequencies I did not fit, T3 and T4, came out within 0.4%. Sway after the T4 stop reads about 10% high, which is on the safe side.

**How far off it can be:** the settings hold if the real frequency is up to 22% lower or 40% higher than the model. At 30% lower the motion table changes, but the gearbox and boom do not.

**Main risk:** no test carried more than 48 kg, and the production head is 142 kg. Do one pull-and-release on the first pilot with the real head before it ships. The memo gives the frequencies to expect and accept.

**For Liam:** `python run_all.py` regenerates every number and plot in about three minutes, and all inputs are in `params.py`. If a change makes the settings fail, `python tune.py` searches for new ones.

Questions for you:
- Do the pilots already have PG-115-70s? If not, Joyce can order three from stock for $5,190 on a three-week lead.
- Are you happy with the memo header? I put it as from Alan Pruitt, dated Wednesday, May 20.

Files are in output/:
- EP40_slew_memo.pdf
- EP40_slew_results.xlsx
- EP40_slew_model/
