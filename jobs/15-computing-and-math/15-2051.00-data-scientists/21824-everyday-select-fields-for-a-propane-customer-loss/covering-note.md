Selam,

I've built the workbook and the script. Ten fields do the job, and they pass your 2025-26 check. The short model's AUC is 0.798. The model using all 59 permitted fields scores 0.790, or 0.792 in a version tuned to handle a long list.

**The ten, in order of importance:**
1. `listed_for_sale` (outside)
2. `tank_owner`
3. `gas_main_on_street` (outside)
4. `gal_chg_pct`
5. `delivery_type`
6. `price_calls_12m`
7. `price_vs_area`
8. `complaints_12m`
9. `tenure_yrs`
10. `autopay`

**Stability:** I repeated the selection on 1,000 resamples of the accounts. Nine of the ten were picked in at least 98% of them. The tenth, `tenure_yrs`, shares its picks with `cust_since`, which is the same fact written as a year. One or the other was picked in 98%. No other dropped field passed 19%. Leaving out each of the eight routes in turn gave the same ten every time, counting those two as one.

**Three choices of mine to check:**
- **`tenure_yrs` instead of `cust_since`:** The selection slightly preferred `cust_since` (59% against 40%). I kept `tenure_yrs` because it moves on by itself each year, and the AUC is practically the same.
- **`price_vs_area` is not counted as an outside field:** The dictionary lists it as back office, and it loads itself. If you do count it, `last_price_gal` can take its place for about 0.005 of AUC, but the points would need refitting.
- **Ten fields, not seven:** On 2024-25 alone, the top seven would already come within 0.01 of the full model. I kept the last three because each still improves the score.

**Two things to know:**
- `heat_pump_permit_24m` was dropped only because of your two-outside limit. It is the first field to add if you ever allow a third.
- `gal_chg_pct` is not weather-adjusted. That did no harm in 2025-26, but check it after an unusually warm or cold year.

After seeing the 2025-26 result I changed only wording, layout and how the importance order is measured. The fields and points did not change.

**For Yuki:** The first sheet ends with three real accounts and their correct scores, to test the table after entry. Put the script in the same folder as the three attachments and run it; it takes about three minutes. My reruns gave an identical workbook each time.

Files are in output/:
- tenmile_loss_score_fields.xlsx
- choose_fields.py

Caleb
