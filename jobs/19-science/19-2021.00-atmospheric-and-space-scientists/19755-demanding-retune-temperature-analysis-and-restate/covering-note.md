Anita, I've finished the workbook, the new config file and the two-page committee memo. The restated charges total $264,095.00, against $788,927.50 billed. I recommend crediting $527,467.50 and keeping $261,460.00. Three February lines would go up by $2,635.00 in all, and I suggest we not bill those.

**What was wrong**
- **HRDA:** it ran up to 4.5 °F too warm over snow until the vendor's January 28 update.
- **Airports:** they matched HRDA closely only because HRDA is built from them, so their heavy weight was not earned.
- **Background check:** it rejected 19 of 103 farm-station readings on the January Critical Days for being much colder than HRDA. None shows a fault.
- **Gate sensors:** they read up to 3 °F warm in sun over snow, which hid the HRDA error.

Restated January Critical Day temperatures are about 2.5 °F lower on average, and February barely moves. The average standard error goes from 0.27 to 0.59 °F.

**How far to trust the test**
- **January:** when I withheld farm stations on the Critical Days, the typical miss fell from 3.2 to 1.3 °F. Those four days are one cold spell, and the new standard errors run about 12% too small on them.
- **February:** there is no independent test, because HRDA now takes in every outside station.

**The two points in Judith's email**
- **Stavely:** credit the full $23,630.00.
- **Airport readings only:** no. Under our present method that would charge $846,387.50, more than we billed.

**Before the files go out**
1. **Randy has to change the loader before using the config.** The layout is the same, but `bias_removed` now holds rules instead of "none". If the loader ignores them, the January temperatures will be wrong. The 168 values in the workbook are his check.
2. **A different method did better in the January test.** It interpolates all the stations directly and leaves HRDA out. It would restate charges at about $314,000, with Galt Junction the main difference. That is a new method, not a retuning, so I did not use it. The memo mentions it and advises against delaying the credits. I suggest a trial before November.
3. **Names and dates to check.** The memo is written in your name, since Rate Schedule 7.7 calls for your recommendation. The config shows J. Allen and June 8 as who set it and when.

Four kept charges, $3,145.00 in all, are close calls and are named in the memo.

Files are in `output/`:
- Temperature_Restatement_2025-26.xlsx
- analysis_config.json
- Rates_Committee_Memo.docx
