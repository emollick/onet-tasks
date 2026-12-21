# Write the final Merrow Pond water budget report: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-2043.00-hydrologists/24022-demanding-write-the-final-merrow-pond-water-budget/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-2043.00-hydrologists/24022-demanding-write-the-final-merrow-pond-water-budget/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Merrow\_Pond\_Final\_Report\_KIWR-2024-17.pdf](output/Merrow_Pond_Final_Report_KIWR-2024-17.pdf) · PDF, 1.8 MB
- [Merrow\_Pond\_Numerical\_Model\_KIWR-2024-17.py](output/Merrow_Pond_Numerical_Model_KIWR-2024-17.py) · Python code, 5 KB
- [Merrow\_Pond\_Workbook\_KIWR-2024-17.xlsx](output/Merrow_Pond_Workbook_KIWR-2024-17.xlsx) · Excel workbook, 427 KB

## The covering note the AI wrote with it

Ms. Esposito,

The final report and the workbook behind it are ready. The body runs 12 pages including figures, which is the limit, followed by 14 pages of appendices.

**The well figure has changed. Pumping at Harriman Ridge lowered the pond about 1.2 inches from July 1 to September 30, 2025, not 5.7.** The likely range is 0.7 to 1.6 inches. The December figure was wrong, and the report withdraws it on page 1.

- **Why 5.7 cannot be right:** all the water the well pumped in those three months would cover the pond only 3.0 inches deep.
- **Where 5.7 came from:** the letter used average evaporation from an atlas, 3.2 inches too low for that summer. It also left out 3.3 inches of seepage at the dam.
- **Harriman Ridge's position:** the company says the well took nothing from the pond. The report does not support that either. The well did not draw water out of the pond, but it caught groundwater that would otherwise have reached it.

| Question | Answer | How sure |
|---|---|---|
| 1. Water in and out | 112 inches in, 117 out | About 10 percent on rain, brook, dam and evaporation; 30 percent on the ungaged northeast streams; either total could be off by about 16 inches |
| 2. Groundwater | About 28 inches in, mostly along the west shore; 28 out, along the south shore all year and the east shore most of the year. In spring and early summer the east shore feeds the pond | Very sure of the directions; the inflow could be 12 to 44 inches and the outflow 14 to 43 |
| 3. The well | 1.2 inches, about a tenth of the 12.4-inch fall | Very sure it is real and far below 5.7; fairly sure of 1.2 |
| 4. Time in the pond | About 1.7 years (1.5 to 2.0) | Fairly sure |

Other points to know before you circulate it:

- **Newsletter:** please print a correction, and send it to anyone who was given the 5.7 figure, including the Planning Board.
- **The well figure is calculated.** It comes from the meter readings and the well's pumping test; no one can read it directly off the pond.
- **The monitoring wells are the one field test of it, and they support it.** MW-3 gives the best test. Judged against MW-5, the well that tracked it most closely before pumping, it fell about as much as calculated in all three summer rounds. Judged against MW-2 it fell less than calculated in July and August, and against MW-1 it fell more. So the wells cannot show whether 1.2 is a little high or a little low. Expect Harriman Ridge to raise this; Section 4 and Appendix G set it out.
- **The seep at the dam needs a dam engineer.** Water runs out at the left end of the dam all year, about half a cubic foot per second. This study did not assess the dam's safety, and the only inspection we know of was by a mason in 2011. Please have it inspected, or ask the dam's owner to, whatever you decide about further study. If the water turns cloudy or the flow grows, do not wait.
- **The 1.2 inches is only the part felt by September 30.** The 2025 pumping takes more from the pond later: about 1.1 inches from October 2025 through June 2026, more than half of it by mid-December, and about 0.8 inch after that. Some of it shows as less flow over the dam. Page 1 says so.
- **Uncertainties:** some rest on judgment, including three of the limits behind the 0.7 to 1.6 range. Appendix H lists them and gives the basis for each question 3 limit. The range does not allow for a tight pond bed, which was not tested and would lower the figure. The evaporation memo does not state its confidence level, so I took its figures as two chances in three.
- **Low water-table map:** it shows November 6, 2024, the lowest round. The September 2025 map, made during the pumping season, is in Appendix F.
- **Numerical model:** one check on question 3 was run outside the workbook. I have added its program as a third file so that your reviewer can rerun it. It needs Python and reads its inputs from the workbook.
- **Printing:** print at actual size, not "fit to page", or the map scales will be off. The report carries no signature or professional seal.

Files are in output/:
- Merrow_Pond_Final_Report_KIWR-2024-17.pdf
- Merrow_Pond_Workbook_KIWR-2024-17.xlsx (start at the first sheet, "Trace")
- Merrow_Pond_Numerical_Model_KIWR-2024-17.py (for the reviewer)
