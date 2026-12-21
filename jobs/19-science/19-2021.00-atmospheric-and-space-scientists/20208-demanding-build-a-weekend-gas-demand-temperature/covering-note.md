Kathleen, I've built the model with a how-to-run note, the Excel workbook and the two-page memo. All numbers below come from Wednesday's KREPS run.

**What to buy:** cover **69,800 Dth a day**. Buy the full 68,000 of firm gas on Friday and line up interruptible customers for the other 1,800. Friday's run sets the final number.

**Chance of topping 68,000 on any of the three days:** 15%, about 1 in 7.

**Does it beat Floyd's rule?** When it is cold, yes.
- **Past winters:** I tested both on 26 cold weekends. Pool use went over the model's Wednesday quantity once and over the rule's 11 times.
- **Mild weather:** there is little between them.
- **This autumn:** his rule did better at 3 to 5 days out.
- **This weekend:** his rule points to about 54,100 Dth. I think that is far too low. It is still adding degrees learned in a mild, snow-free month, and KREPS missed Tuesday's 5 to 7 inches of snow in four towns.

**Before Friday:**
1. **Propane-air plant for Saturday:** the last call is **Thursday at 9:00 pm**, before Friday's run exists. On today's numbers, leave it off. Please have Kimberly run Thursday's file first, and start the plant only if the quantity comes out above 71,000.
2. **Snow readings:** Kimberly needs Thursday's 6:00 pm snow depths for the Friday run. Without them the script stops and tells her what to do.

**Questions for you:**
- Does Policy 12.2 mean a 1-in-10 chance across all three days together? I assumed so. If each day is tested alone, the quantity is 68,000 and no interruptible order is needed.
- Can Nadia confirm the 0.985 meter factor? I read it as last winter's meters being 0.985 of today's, which matches her equations. It affects only my check against the meters, not the 69,800.

The Marlow Ferry thermometer moved in September 2025 and now reads about 2.8°F colder than the one Nadia's equation was built on. I corrected for that; without it the quantity would be about 1,200 Dth too high.

I ran the script on Wednesday's file and on a mock-up of Friday's. Kimberly should try it on her own machine before Friday.

Files are in output/:
- weekend_package_memo_2026-12-19.docx
- weekend_package_forecast_2026-12-19.xlsx
- model/gasday_model.py
- model/model_fit.json
- model/HOW_TO_RUN.txt
