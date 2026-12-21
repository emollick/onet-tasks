# Write the appliance survey methodology report: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-3022.00-survey-researchers/7554-everyday-write-the-appliance-survey-methodology/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-3022.00-survey-researchers/7554-everyday-write-the-appliance-survey-methodology/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [RAS2025\_Methodology\_Report.docx](output/RAS2025_Methodology_Report.docx) · Word document, 128 KB

## The covering note the AI wrote with it

Dear Ms. Roberts,

The methodology report for the 2025 Residential Appliance Survey is ready as a Word document of 15 pages with 15 tables. It covers your six points and refers to the questionnaire as Appendix A, for your office to attach. It contains no survey findings.

**Precision.** I computed the design effects and margins of error from the final weights, at 95 percent confidence for a 50 percent estimate:

| Group | Usable | Design effect | Margin (points) | Target |
|---|---|---|---|---|
| All homes | 1,262 | 1.29 | ±3.1 | ±3.0, narrowly missed |
| Manufactured | 172 | 1.15 | ±8.0 | ±8, just met |
| Multifamily | 154 | 1.09 | ±8.3 | ±8, missed |
| Single-family | 732 | 1.13 | ±3.8 | None set |
| Solar | 204 | 1.04 | ±7.0 | None set |

- **All homes:** the main cause was a design effect above the 1.2 assumed, mostly from uneven response. The count was also slightly short. The design memo called for 1,250, but ±3.0 at a design effect of 1.2 needs about 1,281. The report says so, because the lender's engineers can check the arithmetic.
- **Multifamily:** the shortfall is in returns, 154 against an expected 187.

I also recalculated the weights from the case file, and they match version 2.

**Questions to settle before it goes to Mr. Johnston:**

1. **Which account count does the load model use?** The survey percentages describe occupied homes. The billing total of 104,386 includes 6,214 barns, wells, docks and similar services, and using it would inflate every end use by about 6 percent. Ms. Baker's notes say the load model's count includes accounts that are not occupied homes. That alone would overstate end-use counts by about 2 to 7 percent unless the model allows for it. Please ask Load Forecasting to confirm the count and how it treats vacancy. The report warns about both.
2. **Is Ms. Baker content with the ineligible share?** Her notes put it at 99 of 5,000 (2.0 percent). Among cases whose eligibility is known, it is 6.4 percent. The report gives both figures and says percentages are affected only slightly.
3. **Can Ms. Baker supply the rates of missing answers by item?** They are not in the project files. The report lists this as a limitation, and an outside reviewer may ask for them.
4. **Does Load Forecasting accept the margins achieved?** It agreed the targets, and two of the three were missed by a small amount. The files do not record its view, so the report does not state one.
5. **Does anything in the forecast still use weights version 1?** Load Forecasting received it for a trial run in December.

**For your information:**

- **2021 response.** The design memo says 33 percent, but 968 of 3,000 is 32.3 percent. The report gives only the counts.
- **Main heating fuel (B2).** The development log clears this item for trends. I kept that but added a caution, because it follows the reworded heating equipment item.
- **Section 9.** I added a half page of suggestions for the next round. You did not ask for it, and it can be removed without affecting the rest.

The report is dated March 2026 and names no individual author. After any edits, right-click the page numbers in the contents list and choose Update Field.

The file is `output/RAS2025_Methodology_Report.docx`.
