I've finished the model, the workbook and a two-page memo to Sophia.

**Which order to take:** Option C with two changes. When it calls for a change, move at least 1,000 units; after a change, wait 12 weeks before the next one.

| Weeks 53–104 | 10.0–11.5 | Below 10.0 | Above 12.0 | Units/patient/week | Changes/year |
|---|---|---|---|---|---|
| Limit | ≥60% | ≤15% | ≤3% | ≤ Option A | ≤4 |
| A (current) | 55% | 34% | 5.9% | 17,301 | 7.7 |
| B | 28% | 33% | 30.7% | 27,928 | 13.7 |
| C as drafted | 52% | 46% | 0.5% | 15,593 | 1.1 |
| D | 65% | 22% | 5.0% | 18,107 | 6.6 |
| **C with two changes** | **72%** | **23%** | **1.9%** | **16,942** | **2.2** |

- **What it misses:** draws below 10.0. One version meets all five limits. It adds a third change (no lowering until the average is above 11.5) and moves the East Valley draw back to the second treatment. I left that to Sophia as a clinical call.
- **First six months:** expect no gain for three months, then about 10% of draws above 12.0 in months four to six.

**Joe, for Omar:** it isn't resistance building across East Valley. Epoetin there rose 34%:
- **About 52%** comes from moving the draw to the first treatment of the week in September. Patients carry more fluid then, so Hgb reads about 0.3 lower and the order raises the dose.
- **About 33%** is two patients who did lose response, DM-3281 and DM-8508. Both have a cause in the charge nurse notes.
- **About 15%** is ordinary swings.

B looks good at 12 weeks and is the worst option after that.

**Joe, on the pilot:** 12 weeks won't tell you. Splitting the 36 patients between the new order and the current one would pick the better order 47% of the time. Run it 12 months and judge weeks 27–52. A clear-cut answer needs about 54 patients per group.

**Please don't wait for the committee on these three patients:**
- **DM-7188:** IV iron order lapsed 22 August; ferritin was 82 in January.
- **DM-3281:** heavy menses; ferritin 44.
- **DM-8508:** repeated catheter site infections, and still on the catheter in January.

**How well it fits:** typical error is 0.30 g/dL across the 983 labs from 2025, and the dosing rules reproduce every 2025 order. New bleeds, infections and iron loss aren't simulated, so real results will be somewhat worse under any option.

**Check before it goes out:**
- The memo is from Jason, dated 12 February.
- It says the US label limits dose raises to every four weeks. That is from general knowledge, not your files, so have pharmacy confirm it.
- I let the order be lowered during the 12-week wait if the average is above 12.5.
- I assumed 55 g of hemoglobin per transfused unit.

Files are in /work/output:
- Memo_epoetin_standing_order_2026.docx
- anemia_results.xlsx
- anemia_model.py
