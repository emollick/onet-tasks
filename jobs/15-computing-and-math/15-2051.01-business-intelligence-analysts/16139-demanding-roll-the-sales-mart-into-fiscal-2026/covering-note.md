Carolyn,

BI-2291 is done: the mart is on fiscal 2026 with Period 1 loaded. The scorecard and change note are ready to send at noon.

**Period 1 comp sales were -2.4%:** $25,362,221 against $25,994,907. That compares January 4 to 31, 2026 with January 5 to February 1, 2025, the same weekdays at the same point in the season.

**Before it goes out**
- **LY is $26.5 million, not the $24.8 million Donald asked for.** Fiscal 2025 had 53 weeks, so the Board's figure includes New Year's week, which this period does not have. Against it, January would look 6.5% up. I kept the readme's like-for-like rule. The LY Walk tab takes each district from last year's figure to the new one.
- **One day is missing.** Berryville traded on Sunday, January 25, but its register file was never written. The day is worth about $16,500. I left it out and marked the scorecard. With it, South moves from -3.0% to about -2.7%, and the company stays at -2.4%.
- **vs Plan flatters the period.** It shows +0.9% because the plan for week 1 was set on last year's New Year's week. On matching weeks it would be about -5.4%. The Board's plan is loaded unchanged.
- **Sales are not checked to the ledger,** which closes February 13. They do agree with both register extracts.

**Fiscal 2025 is untouched.** Every 2025 line still equals what we published. I found three items for Susan to decide, priced in the note:
- A late Joplin register, $9,371.
- Period 12 GMROI figured on 53 weeks instead of 52.
- Vinita's sales counted with no plan against them.

**What I need from you**
1. May I add the Period 1 lines to `published_scorecard` once the workbook is issued? I have not done it yet.
2. May the weekly load use the new register rules from week 5? The load described in the readme reads only the old registers.

Robert needs to request the Berryville file before about March 11, when the register host drops it. One rerun of the script with `--reload` then completes the period. A plain second run of the script changes nothing.

Any manager's spreadsheet that looks up `dim_store` by store number should add `is_current = 1`, because ten stores now have two rows.

Files are in output/:
- salesmart.db
- bi2291_roll_forward.py
- Store_Scorecard_FY26_P01.xlsx
- Change_Note_BI-2291.docx
