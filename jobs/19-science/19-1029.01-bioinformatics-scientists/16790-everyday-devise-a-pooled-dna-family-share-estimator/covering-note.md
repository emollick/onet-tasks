Ms. Burns, the script, the LS-26 workbook and the two-page methods note are ready. **Salt Run should retain F08, F05, F10 and F02**, and the method meets all three acceptance terms on the mock pools.

**Survival to day 45**

| Family | At 12 ppt | 95% interval | At 25 ppt |
|---|---|---|---|
| F08 | 3.5% | 2.5 to 5.2% | 6.1% |
| F05 | 2.7% | 2.1 to 3.4% | 7.8% |
| F10 | 2.5% | 1.9 to 3.2% | 6.2% |
| F02 | 2.5% | 1.8 to 3.2% | 7.3% |

- **Separation:** these four led every other family in all three 12 ppt tanks. F02, the lowest of them, survived about twice as well as F04, the next family (2.1 times, interval 1.3 to 3.7). The order among the four is not settled.
- **F07:** it was the best family at 25 ppt and the worst at 12 ppt. Ms. Diaz may wish to know this before she gives up its silo.

**Mock pools**

| Measure | Result | Limit |
|---|---|---|
| Root mean square error, points | 0.97 | 1.5 |
| Largest error for one family, points | 2.7 | 4 |
| Highest estimate for an absent family | 0.15% | 2% |

The known shares were not used in fitting, so all six pools are a fair test. The method corrects for unequal amplification of the two alleles. Without that correction it fails all three terms.

**Before you send the report**
- **Pool P12 falls short of the accepted accuracy.** I used it as Mr. Rodriguez asked. However, mock pools cut to its depth met the terms in only 2 of 50 trials, so please do not quote its shares as meeting the standard. The same four families lead with or without it.
- **F09 is the one exclusion that is not firm.** It was only about 2% of the day 1 stock, so its survival at 12 ppt (0.7%) has an interval of 0.1 to 2.3%.

**For LS-26B in July**, put the new files in place of the capitalized names:

`python family_shares.py --vcf BROODSTOCK.vcf --counts COUNTS.csv --samples SHEET.xlsx --out RESULTS.xlsx`

Families, pools and mock pools are read from the files. The LS-26 run took under a minute here. I also tested the script on simulated trials with different crosses. It warns you if the mock pools fail or if a listed parent does not fit the data. The LS-26 parentage checked out.

I took the day 1 share as the mean of the two stock extractions, and I treated the live counts as exact.

Files are in output/:
- family_shares.py
- LS26_results.xlsx
- LS26_methods_note.docx
