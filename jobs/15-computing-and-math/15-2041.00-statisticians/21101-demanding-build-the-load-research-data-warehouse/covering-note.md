Charlotte,

The warehouse, build script, design note and answers workbook are ready. The warehouse is one 14.7 MB SQLite file covering 1 June to 30 November 2025. Q1 to Q6 are saved in it as views, and the workbook matches them.

**Before you use the numbers**

1. **The interim letter's Large Power figure is wrong.** Q2 matches the letter for the other four classes, to within 0.05 MW. Large Power on the same records is 53.5 MW, not 40.4, so the class total is 764.9 MW, not 751.7. The letter appears to have read the Large Power recorders an hour late, because they stay on standard time all year. Your first report quotes the letter, so please correct it there. Gary has not confirmed this yet.

2. **Meter numbers are not in the file.** Section 3.1 of the data sharing terms bars them, and I had no written exception. Every reading carries a stand-in meter reference, plus the file and line it came from. The District can look up the meter from those. If you still need the numbers, Sara Wheeler can grant an exception in writing.

3. **The customer table is there, but don't multiply from it for class loads.** Five customers changed class during the period, and the right weight varies by hour. At the July peak the simple join gives Large Power 83.1 MW instead of 53.5. Use the view `point_hour` instead. It already has the class and weight for each hour, so no join is needed.

4. **The sample is thin.**
   - No class meets the 10 percent precision target at the system peaks.
   - The load control estimates in Q5 each rest on one sample point.
   - Event LC25-06 has no estimate, because no sample point is in group D.

5. **Q3 and Q6 show single customers.** The terms don't allow those figures to be published.

**Adding 2026 and 2027:** I tested the script on a made-up 2026 year and no table changed. A full year adds about 31 MB, so it won't fit your 25 MB limit. Either raise the limit or take half-year files, which the script can cut.

**Question for you and Gary**

- Should Large Power include LR-029 from August? It was sampled as General Service and moved to the Large Power rate on 1 August. I included it, following your Q1 wording. It stands for about 200 customers and makes up about a third of the class: 89.5 MW at the August peak with it, 60.3 without. Please settle this before costs are allocated.

The other choices I made, and the checks I ran, are in the design note (five pages).

Files are in output/:
- wrv_load_research.sqlite
- build_warehouse.py
- design_note.docx
- acceptance_answers.xlsx
