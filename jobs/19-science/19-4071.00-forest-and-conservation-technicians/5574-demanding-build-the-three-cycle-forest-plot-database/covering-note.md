Ms. Spencer,

The database, the change log and the two-page memo to Mr. Palmer are ready.

**Black ash:** the plot record does not support 4.8 percent a year. Our best estimate is 0.4 percent a year for 2006–2016 (standard error 0.2) and 0.9 percent for 2016–2026 (standard error 0.3).
- **Cause:** the contractor worked three of the five ash plots on 18–19 April 2016, before leaf-out, and called 40 of 66 ash dead. Of the 24 standing "dead" ash that could be checked in 2026, 21 were alive.
- **Still open:** 17 ash cannot be settled from the files, and I carried them as live in 2016. If all 17 had died by then, the 2006–2016 rate would be 2.2 percent.
- **Change since 2016:** the plots cannot show one. The apparent rise reverses if three trees died before 2016 instead of after.
- **Recommendation:** the memo advises taking the ash salvage out of the draft plan. Please confirm you agree before it goes to Mr. Palmer.

**Figures for Chapter 4** (standard errors in parentheses; growth by species is in the memo):

| Live trees, per acre | 2006 | 2016 | 2026 |
|---|---|---|---|
| Trees | 164.9 (3.1) | 160.7 (4.5) | 135.1 (8.3) |
| Basal area, sq ft | 63.0 (1.9) | 70.8 (2.8) | 68.2 (4.1) |

| Per acre per year | 2006–2016 | 2016–2026 |
|---|---|---|
| Natural mortality, trees | 2.18 (0.21) | 3.48 (0.44) |
| Natural mortality, sq ft | 0.83 (0.09) | 1.47 (0.17) |
| Harvest, trees | 0.56 (0.42) | 0.57 (0.35) |
| Harvest, sq ft | 0.20 (0.15) | 0.32 (0.19) |

**My judgment calls that move the figures:**
- **Plot 36:** closed NM, but the crew saw every tree dead from the dike. I counted it as zero live trees and as natural mortality.
- **Plots left out:** plot 23 has no 2026 figures. Plot 31 has no 2006–2016 figures because its original center was lost.
- **Plot 5:** the stumps are beaver work, so they count as mortality, not harvest.
- **Plots 7, 22, 33 and 40:** these were re-tagged in 2016. I matched 110 trees by position, species and size, and counted 15 with no match as dead.
- **Years:** mortality and harvest use elapsed years between visits. Growth uses growing seasons, because 23 plots were measured in spring 2016.

**Before you send it:**
- The memo is dated 20 November and shows "Land & Forestry" as sender. Please add a name.
- Please tell Mr. Andrews that any program writing to the database must first run `PRAGMA foreign_keys = ON`, because SQLite does not enforce those links otherwise. A trial 2036 load worked by adding rows only.

Files are in output/:
- prwp_cfi.sqlite
- cfi_change_log.xlsx
- cfi_memo.docx
