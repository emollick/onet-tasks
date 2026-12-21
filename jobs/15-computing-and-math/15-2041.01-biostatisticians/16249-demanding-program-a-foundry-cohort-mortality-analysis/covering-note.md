Dear Dr. Duncan,

The analysis program for Study 2208 has been written in Python and run, and the results workbook and program note are complete. All of the program's own checks passed. A separate R program I wrote agrees with every figure in Tables 1 to 3 and with the last line of Table 4.

**Lung cancer SMRs**

| | 2014 report, to 2009 | SP-2208, to 2009 | SP-2208, to 2019 (95% limits) |
|---|---|---|---|
| All workers | 1.88 | 1.48 | 1.41 (1.22 to 1.62) |
| 3.0 mg/m³-years and above | 2.19 | 2.45 | 2.32 (1.72 to 3.06) |

**What moved the 2014 figures**

Mr. Hunter's method, run on the files as supplied, gives the published figures exactly, so the movement to 2009 is all method. Two changes account for nearly all of it:

- **Workers of unknown status:** The 2014 report stopped counting 669 workers when they were last seen, although the National Death Index (NDI) search had found no death for them. Counting them as alive to the close takes the all-worker SMR from 1.85 to 1.48.
- **Silica category:** The 2014 report put all of a worker's years in the category he finally reached. Counting day by day takes the highest category from 1.91 to 2.45. The published SMRs showed no regular gradient; now the two higher categories stand clearly above the two lower.

**Points for your attention**

1. **Workers whose deaths could not be found.** The NDI did not search 143 cards, and it does not cover deaths in Canada, where 276 cards have their last address (all Ontario). I count these workers only to the date last observed alive. Carrying them to 2019 would lower the lung cancer SMR to 1.15. A Canadian death search, and better identifying items for the 143, would strengthen the next update.
2. **Ecorse.** Person-time starts on 1 July 1971, because the cards of people who had left before then were not kept.
3. **Deaths in 2020.** Nineteen deaths are dated 2020, although the NDI return says the search ended in 2019. I count these workers as alive at the close. Ms. Brown may wish to confirm the dates.

I rehearsed the 2020 to 2024 update with invented data. It needed only new input files and changes to the settings block. The study files have not been altered.

Yours sincerely,
Dylan Esposito

Files are in output/:
- sp2208_analysis.py
- sp2208_analysis.log
- 2208_results.xlsx
- 2208_program_note.docx
- check_sp2208.R
- check_sp2208.log
