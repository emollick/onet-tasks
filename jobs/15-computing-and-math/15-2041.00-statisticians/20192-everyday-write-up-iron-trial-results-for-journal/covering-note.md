Elizabeth,

The MIRD sections for Dr. Guzman are ready in one Word file, in draft v4's fonts and headings:
- Statistical analysis
- Results
- References 8–13
- Tables 1–3
- Figures 1 and 2
- Table S1

Statistical analysis is 496 words (limit 500) and Results is 959 (limit 1,000), headings included. The article is at the journal's limit of five display items. I reran nothing and added no analyses.

**Please check or decide**
1. **Two rounding ties.** The output prints these bounds exactly on the boundary, and I rounded both half up. Please have the unrounded values checked.
   - Low iron stores, alternate-day vs placebo: upper limit 0.5550, shown as 0.56.
   - Hemoglobin, daily vs placebo: lower limit 0.3650, shown as 0.37.
2. **Two figures that look misrounded but are not.** I rounded these from the counts, not from the printed output.
   - Placebo deferral is 17.6% (24/136 = 17.647%), though 17.65 is printed.
   - The alternate-day deferral risk difference has a lower limit of −14.6 (−14.649), though −0.1465 is printed.
3. **Gastrointestinal events have a risk difference only.** Part C asks for a relative measure for binary outcomes, but the SAP and output give none. I read Part C's harms rule (counts, denominators, percentages) as governing. If you want a risk ratio, it needs a new run.
4. **Ferritin below 12 is labeled post hoc** in Methods, Results and Table 2, with its request date and the fact that codes were already released. I put it in its own block of Table 2 because a sixth display item is not allowed.
5. **No reference for the mixed model.** References 8–13 are the six in the SAP, which cites none for it. Add one if you think the statistical editor will want it.

**P values.** Only the two Holm-adjusted primary comparisons and the two interaction tests have them. The output prints others, including .0355 for alternate-day vs daily, which Part C does not allow.

**For Dr. Guzman's Discussion**
- **Alternate-day vs daily ferritin:** the ratio is 0.88 (95% CI, 0.78 to 0.99) in the primary model. It is 0.92 in both sensitivity analyses, with intervals that include 1. The comparison is descriptive and supports neither superiority nor equivalence.
- **Alternate-day iron and deferral:** both intervals include no difference.
- **Ferritin below 12:** the daily-iron estimate rests on 2 events.
- **SAP version 2.0:** Methods says it was signed after the last study visit but before lock and unblinding. A reviewer may ask about that.

**Where the numbers come from**

| Item | Source |
|---|---|
| Table 1 | 14.1.3 |
| Table 2 | 14.2.1–14.2.4, 14.2.7–14.2.9, PH-1 |
| Table 3 | 14.3.1–14.3.3 |
| Figure 1 | 14.1.1, 14.1.2, lock memo section 5 |
| Figure 2 | 14.2.1 |
| Table S1 | 14.2.3, 14.2.5, 14.2.6, 14.2.10, lock memo section 5 |

Adherence and total open-label iron use appear only in the text; they come from 14.1.2.

The file is `output/MIRD_Biostatistics_sections_for_draft_v4.docx`.
