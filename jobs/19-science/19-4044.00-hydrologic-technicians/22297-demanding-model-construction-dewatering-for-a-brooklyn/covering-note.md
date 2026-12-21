Tyrone, I've built the groundwater model as an Excel workbook, written the three-page memo to Andrea (copied to Raymond), and included the script behind the time-based results. All levels below are NAVD 88.

**Answers**

1. **Terry's proposal does not work.**

   | | Required | Proposal | Recommended |
   |---|---|---|---|
   | Pit level at high tide (pit bottom is -18.5) | -20.5 or lower | -17.3 | -20.9 |
   | Warehouse west wall at low tide | never below -8.5 | -10.6 | -7.1 |
   | Flow to sewer | 375 gpm at most | 390 gpm | 370 gpm |

   Run all 14 dewatering wells and all four recharge wells:
   - DW-2 and DW-3 at 38 gpm
   - DW-12, DW-13 and DW-14 at 33 gpm
   - the other nine dewatering wells at 35 gpm
   - 30 gpm returned to each recharge well

2. **Roger's one day is not enough.** The model predicts 2.4 days to reach the level for general subgrade and 3.2 days for the pit. Plan on 4 and 7 days, which is 12 and 15 February, and dig only when the readings allow it.

3. **Observation wells, with the tide averaged out:**

   | Days of pumping | OW-1 | OW-2 | OW-4 | OW-5 |
   |---|---|---|---|---|
   | 1 | -14.2 | -12.4 | -4.4 | -5.1 |
   | 3 | -15.2 | -13.4 | -5.2 | -6.0 |
   | 7 | -15.4 | -13.8 | -5.4 | -6.3 |
   | 14 | -15.5 | -13.8 | -5.4 | -6.3 |

4. **Loss of power or of one pump:**
   - **All power lost:** water reaches the pit bottom in about 2 hours, possibly under 1. The Maspeth generator takes 4.
   - **One pump lost:** if nothing is done, the worst cases reach the pit bottom in 17 to 48 hours. Turning up the other pumps keeps the pit dry, but digging there must stop until the pump is replaced.

**What Raymond should look at first**
- **The pit margin is only 0.4 ft.** Pumping 1% less uses up 0.3 ft of it, and the permits leave almost no room to pump more.
- **The recharge wells are untested.** Below about 27 gpm each, the design fails, so they need a trial before he seals the submittal, due 10 December.
- **Two inputs are my assumptions.** How much water the sand gives up as it drains (specific yield 0.20, tried from 0.10 to 0.30) could not be measured in August. The tide allowance is calculated and does not cover a storm surge.
- **One point is outside the model.** Uplift during the hold at El. -4.00 BHD looks close, and the memo asks for Marquez to check it.

In the workbook, changing a well rate updates the levels at once. The power-loss times and the hours after a well failure come from the script and do not update. If the aquifer properties change, the script must be run again for the start-up and field-check figures.

The "From" line on the memo is blank for you to fill in. I dated the memo 22 October and suggested who does what by when, so please check those names and dates.

Files are in output/:
- 2611_groundwater_model.xlsx
- 2611_memo_groundwater_model.docx
- 2611_groundwater_model.py
