I've prepared the statistical analysis plan, version 1.0, and a two-page cover memo to Janet, copied to Sean. The pooled counts for Vincent are in Appendix A of the plan. No treatment comparison was run.

**Main decisions in the plan**
- **New infection margin:** 3.0 points, not 10. That is half of the lower confidence limit (6.0) for the control's effect in the 2024 memo. Ten points is more than the control's whole estimated effect of 8.7.
- **Direction of the new infection test:** the protocol's wording would have checked the wrong side. The plan corrects it.
- **Unclassifiable quarters:** left out of the primary analysis rather than counted as failures. The protocol's rule stays as a sensitivity check.
- **Herds 3 and 7:** weekly batch is treated as the unit of allocation from Amendment 1 onward. The amendment's "no change needed" was wrong.
- **Decision rule:** non-inferiority must be met in both the all-treated and per-protocol sets. Superiority on cure comes next, then the secondary endpoints in protocol order.
- **Floyd's four requests:** all declined, with reasons in the memo.

**What Sean and Janet need to know**
1. **The study may fail on new infection even if the products are equal.** My simulation puts the chance of meeting the 3-point margin at about 4 in 10 at best.
2. **Floyd's April 13 email compared the code letters in herd 7.** The plan discloses this without giving the direction. Sean needs to file a note.
3. **The author signature line is blank.** Linh is on leave, so Sean must name who signs.
4. **The database has to be locked before May 11.** I found no lock date. Two cell count queries are open, and four cows have calving dates after they left the herd. I treated those four as not having calved.
5. **I found no record that CVM has seen either amendment.** If they were not sent, they should go with the plan.

**Pooled counts, all-treated set**

| | Count |
|---|---|
| Cows | 1,003 |
| Enrolled quarters | 3,979 |
| Cure: cured / failed / not classifiable | 678 / 146 / 203 |
| New infection: new / not new / not classifiable | 467 / 2,687 / 696 |

The per-protocol set has 890 cows. I derived the classifications with two separately written programs, and they agreed on every quarter.

The SAS settings in the plan have not been run, because I had no SAS here. The simulation used my own version of the model, and its spread between batches is an assumption (Appendix B of the plan).

Files are in /work/output:
- THR-2409_Statistical_Analysis_Plan_v1.0.docx
- THR-2409_Cover_Memo_to_J_Okafor.docx
