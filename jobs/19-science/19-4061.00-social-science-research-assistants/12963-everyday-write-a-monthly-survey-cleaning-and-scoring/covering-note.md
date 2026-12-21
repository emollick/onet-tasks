Rachel, the monthly program is ready, along with the September 1 clean file, query list, run log and a one-page guide for Guadalupe. I wrote the program in Python. She types `python fcs_monthly.py 20261001`, or gives it a folder.

**September 1 results**
- 394 responses were read and 345 kept: 270 baseline and 75 follow-up. The counts add up for each wave and source.
- There are 54 queries, between 13 and 14 for each site.
- I recalculated the clean file separately and it matched in every cell. I also ran made-up October pulls with ties, odd answers, and missing files and columns.
- I couldn't test it on a Windows computer, so please have Guadalupe do the September practice run in the guide before October.

**Before the files go out**
- **Ravi:** Three people on the roster withdrew consent (FCS-1072, FCS-1100 and FCS-1267), two of them on August 31. They aren't in any of the new files, but Keith's earlier clean files may still include them.
- **Vernon:**
  - FCS-10733 (Q01) and FCS-1073 (Q07) look like the same person. The site and birth year match, so one answer may settle both. The rules say not to guess, so the program left them apart.
  - FCS-1142, FCS-1162 and FCS-1166 each have two baselines that disagree on gender and household size. The earlier one was kept, as the rules say, but please ask the sites which is right.

**Where the rules were silent**
- **Roster problems:** A repeated ID, or a missing or unknown status, site, arm or birth year stops the run. Otherwise, data from someone who withdrew could slip through.
- **Unreadable survey dates:** The response stays in with a blank date and is listed as Q09. There were none this month.
- **Hours typed as 77:** These are treated as "prefer not to answer", following the codebook, although 77 is also a valid number of hours. There were none this month.

**Question for you**
- Who will enter the sites' corrections? Each run starts again from the pull, so a fix has to go into the roster, the paper workbook or the survey platform. Otherwise the same query comes back every month. Online answers are the ones most likely to be missed.

Files are in output/:
- fcs_monthly.py
- FCS_clean_20260901.csv
- FCS_queries_20260901.xlsx
- FCS_runlog_20260901.txt
- FCS_monthly_instructions.docx
