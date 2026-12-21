Maria,

I've built the QL-07 library, the results workbook (T1 to T6) and a four-page model note. The new base case for 2026-B is **17.80% lifetime gross default**, with a 90% interval of 16.44% to 19.20%. It is inside every trigger on the dates listed.

| Cumulative default | Month 12 | Month 24 | Month 36 | Month 60 | Lifetime |
|---|---|---|---|---|---|
| New base case | 5.62% | 10.18% | 12.88% | 15.85% | 17.80% |
| Trigger | 7.50% | 13.00% | 16.00% | 19.50% | 22.00% |
| Current tool | 3.37% | 6.10% | 8.30% | 12.06% | 20.15% |

**For Sharon:** the lifetime figure is 2.35 points lower, but defaults come earlier. The current tool had large errors in both directions that mostly cancelled over the full life, though not in the early years. Refitted at July 2024, the new model expected 422 defaults over 24 months, the tool expected 245, and 442 happened. Sierra Palms ran 38% over the new model's number; the note covers why.

**Lantern Mesa:** neither view holds.
- **Not vintage (Lucas):** missed payments jumped in January 2024 across every origination year at once.
- **Not over (Wayne):** the letters stopped in April, but May to July had 182 new missed payments. The old level would give about 92.
- **In the base case:** I carry the higher rate for the life of the pool. If it ended at cut-off, the pool would be 14.66%.

**Before the 28th:**
1. **Are you comfortable giving no credit for developer buy-backs?** Sierra Palms and Lantern Mesa have bought back about 46% of their notes that reached 90 days late, and the tape codes those as paid in full. I gave no credit because the agreement makes it an option, not a guaranty. If buy-backs continue at that rate, lifetime default is 11.37%. The agency will see those notes as payoffs in our history, so expect the question.
2. **What trigger level applies between the listed dates?** The draft term summary doesn't say. If 7.50% holds until July 2028, the base case passes it in December 2027.
3. **Who is preparing the static pool tables by developer?** The agency package needs them, but QL-07 doesn't include them, so I haven't built them.

**For Selam:** the library runs on the whole book. Sixty-five notes ($0.6 million) have already defaulted but are still on the book. They are reported separately, so the reserve has to add them.

The note goes to the agency and names Red Butte and the settlement, so Legal may want to read it first. It doesn't name Lucas or Wayne.

Files are in output/:
- calico_curves/
- curves_2026Q3.xlsx
- model_note_QL-07.docx
