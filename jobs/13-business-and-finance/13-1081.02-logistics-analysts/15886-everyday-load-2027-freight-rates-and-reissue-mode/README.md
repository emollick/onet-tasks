# Load 2027 freight rates and reissue mode guide

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15886

> **O\*NET task:** Develop or maintain freight rate databases for use by supply chain departments to determine the most economical modes of transportation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Load next year's trucking and intermodal rates into a manufacturer's freight rate database and rebuild its cheapest-mode shipping guide so it updates when diesel prices change. |
|:---|:---|
| Employer (invented) | Citico Refractories, Inc., Chattanooga, TN |
| To hand over | Excel workbook (updated rate database with live mode guide) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **8 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 8 minutes, 8 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Tesfaye, Director of Supply Chain <jtesfaye@citicorefractories.com>  
> **To:** Andre Jensen, Logistics Analyst <ajensen@citicorefractories.com>  
> **Date:** Wednesday, November 18, 2026, 11:52 AM  
> **Subject:** 2027 rates into the database + new mode guide
>
> Andre,
>
> Between meetings, so quick. The last of the 2027 freight pricing came in and I need it in the rate database, and the mode guide reissued, before the order desk starts quoting January. Monday the 23rd please.
>
> Attached:
>
> - Our current rate database
> - Crossmark's new agreement, signed, plus the rate base file that goes with it. New base this year
> - Dorsett's increase letter. That one hits December 7
> - Sanjay's truckload award. Two new lanes in there, Toledo and Midlothian
> - Junction Point's final intermodal quote, accepted
>
> Ridgeway runs through March, leave them alone.
>
> Load everything in our layout, accessorials and fuel too. Don't overwrite anything. Andrew is still auditing Q4 bills off the old rates.
>
> Then redo the Mode_Guide tab on the rates in effect January 1, 2027, all active lanes, same columns as now. One change: the June guide was pasted values and it was stale the minute diesel moved. I want this one live, with one diesel cell at the top that I can type over and the whole guide moves, carriers and the skid count included. Start it at this Monday's DOE number, it's already in the index tab.
>
> Wayne tapes it up at the order desk, so it needs to print on one 11x17 landscape page and be readable.
>
> Send me back the one workbook, Freight_Rate_DB_2027.xlsx, with the change log filled in. No write-up needed.
>
> Thanks,  
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crossmark\_Agreement\_CMF-27-0418.pdf](inputs/Crossmark_Agreement_CMF-27-0418.pdf) · PDF, 8 KB
- [Dorsett\_GRI\_Notice\_2026-11-09.docx](inputs/Dorsett_GRI_Notice_2026-11-09.docx) · Word document, 37 KB
- [Freight\_Rate\_DB.xlsx](inputs/Freight_Rate_DB.xlsx) · Excel workbook, 63 KB
- [HZT25\_orig374.csv](inputs/HZT25_orig374.csv) · CSV table, 25 KB
- [Junction\_Point\_2027\_Quote.eml](inputs/Junction_Point_2027_Quote.eml) · email, 4 KB
- [TL\_RFP\_2027\_Award.xlsx](inputs/TL_RFP_2027_Award.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Freight\_Rate\_DB\_2027.xlsx](output/Freight_Rate_DB_2027.xlsx) · Excel workbook, 144 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Judith,
>
> The 2027 rate database is done: everything is loaded, the change log is filled in, and the mode guide is live. Type diesel in the yellow cell at the top of Mode_Guide (D2) and the carriers, costs, TL/IM call and skid counts all move. It starts at \$3.891, Monday's DOE. It fits one 11x17 landscape page.
>
> I ran the new guide on the old rates and it matched the June guide to the dollar on every lane. No old rate was changed. The only edits to old rate rows were the 12/6/26 end dates on Dorsett's current terms and accessorials. Andrew's Q4 rates are intact.
>
> **What you should know**
> - **Ridgeway:** They are now the cheapest LTL on 14 of 31 lanes at 3 skids and up. In June they only won at 500 lb. Their rates end 3/31, so the guide needs reissuing then, and the printed page says so.
> - **Houston:** The full load call flips from intermodal to truckload, \$2,078 with Marlin Ridge against \$2,215 with Junction Point.
> - **Kansas City:** It stays truckload, \$1,822 against \$2,125. Neither of the two intermodal numbers you negotiated wins its lane at this diesel price.
> - **Midlothian:** A full load goes intermodal, but only by \$31 and with 4 days transit against 2.
>
> **My calls, easy to change**
> - The guide and log entries are dated 11/18. If you issue on the 23rd, change the date in Guide_Calc Q2 and in the Change_Log rows.
> - Junction Point's new fuel schedule had no name, so I called it JPT-FS27.
> - Haney shows as active through 12/31/26, and Marlin Ridge as active from 1/1/27.
> - I added one tab, Guide_Calc, which holds the workings, and three lines in Notes on how to use it.
> - I added a short key under the guide for Wayne. The columns are the same as before.
>
> The fuel tables run from \$2.50 to just under \$5.50. Outside that range the diesel cell rejects the entry.
>
> I checked the math and the page layout in LibreOffice, not Excel, so look at the print preview before Wayne tapes it up.
>
> The file is output/Freight_Rate_DB_2027.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 8 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every new rate matches the carriers' papers and old rates were kept. I recalculated the whole guide at seven diesel prices and it matched every time. It prints readably on one 11x17 page.
- **Nothing** (counts). The new rates I checked match the carriers' papers, and old prices are kept. The guide recalculated correctly at six diesel prices, fits one readable 11x17 page, and the change log is filled in.
- **Nothing**. Every new rate matches its source, old rates are preserved, and the guide recalculated correctly at six diesel prices I tested. It prints on one readable 11x17 page and the change log is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All the 2027 rates are loaded correctly with the old ones kept for audit. The one-page guide recalculates properly when the diesel price changes, and its costs, carriers and skid counts matched an independent recalculation. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The mode guide is fully live: changing one diesel cell correctly moves every cost, carrier, mode call and skid count on all 31 lanes. | Every new rate is loaded correctly without overwriting old ones, and the whole guide recalculates correctly when the diesel price changes. | Every 2027 rate is loaded correctly with old rows preserved, and the whole guide recalculates correctly from one diesel cell. |
| What holds it back | The workings tab is dense, so adding an LTL carrier or changing the skid weight means editing long formulas. | The calculation tab is dense, and adding a carrier or changing the skid weight means editing its formulas by hand. | The calculation tab is dense, and adding an LTL carrier later means editing its long formulas by hand. |
| Why this grade | New rates, fuel and accessorials are loaded with old rows kept for the audit. I recalculated the guide at four diesel prices and every lane matched. It prints on one readable page and warns when Ridgeway's rates expire. | I recalculated the guide at six diesel prices and every carrier, cost and skid count matched. Old rates stay intact for the auditor, the change log is complete, and it prints on one readable 11x17 page. | I recalculated every price in the guide and all matched. Old rates stay intact for the auditor, changing diesel moves carriers and skid counts, and it prints on one readable page. Most analysts would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All new rates match the contracts, old rates are intact, and every guide figure recalculates correctly at several diesel prices. The "good through 3/31" line is loose, but the sheet prints its diesel price and date on top.
- **Nothing** (the middle answer). Rates match the carriers' documents, old rates are intact, and my recalculation matched every guide cost at three diesel prices. The "good through" line overstates, but the page shows its diesel price and Judith knows diesel moves.
- **Nothing**. All new rates match the carriers' papers, old rates are intact, and I recalculated every guide price at seven diesel prices without a mismatch. The validity line is loosely worded, but the page prints its diesel price.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the bold line under the guide to say costs hold only at the diesel price shown, reprint when diesel moves, and rates expire 3/31/2027; then check the one-page print.
- **8 minutes** (counts). Reword the bold line's formula to say costs hold only at the diesel price shown, reprint when diesel moves, and contract rates expire 3/31/2027; then recheck the one-page print.
- **8 minutes**. Reword the line under the guide to say costs hold only at the diesel price shown, reprint when diesel moves, and base rates expire 3/31/2027; then check the one-page print.

### Confirmed mistakes

Mistakes that matter:

1. The bold line under the printed guide says it is good for pickups through 3/31/2027. The costs include fuel, which resets weekly with diesel, so the line should say they hold only at the diesel price shown and to reprint when it moves. *(reasoning or advice)*

The verdict: Every new rate is loaded correctly, old rates are preserved, and the live guide recalculates accurately on all 31 lanes. The one fault is a printed line telling the order desk the sheet is good through March, though its costs change whenever diesel moves.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every rate loaded correctly with old rows preserved, and the live guide recalculates exactly right at both diesel prices I tested. | Every rate loaded matches its source, and the live guide recalculated correctly on all lanes at five different diesel prices. | Every new rate is loaded correctly with old rates preserved, and the guide recalculates exactly right at every diesel price I tested. |
| What holds it back | The printed guide's bold line says it is good through 3/31/2027, though its fuel-inclusive costs go stale whenever weekly diesel moves. | The printed validity line promises costs through March 31 without saying they hold only at the diesel price shown. | The printed guide says it is good through 3/31/2027 without warning that costs change whenever weekly diesel moves. |
| Why this grade | Independent recalculation matched every carrier, cost and skid count. Old rates stay intact for audit, the page prints cleanly, and the message flags what changed. The misleading validity line is a quick fix, since the diesel price is printed above. | All new prices are loaded correctly, old ones are preserved, and the one-page guide updates properly from one fuel cell. Most professionals would slip somewhere here. The misleading validity line is a quick wording fix. | I rebuilt the guide's costs, carriers and skid counts independently at six diesel prices and found no differences. Old rates survive for the audit and it fits one page. The misleading validity line is a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 440 HZT25 rows in LTL\_Base with the Crossmark CSV: every value matches.
- Checked Crossmark 2027 terms (31 states, FAK class 55, discounts, AMCs), fuel table CMK-FS27 and 7 accessorials against the signed agreement: all match.
- Checked the Dorsett 12/7/26 terms and accessorials against the letter: they match. Old rows end 12/6/26, and base, FAK class and fuel table are unchanged.
- Compared the TL 2027 award with TL\_Rates: all 62 primary and backup rows match. 6.5 mpg, \$1.20 peg and the 4 accessorials are correct, and the two new lanes are loaded.
- Checked the Junction Point quote against IM\_Rates: 10 lanes, \$145 chassis, transit days, fuel schedule and 3 accessorials all match.
- Compared every old row cell by cell with the original database: the only rate-row edits are the Dorsett end dates, and the Haney status change is disclosed.
- Rebuilt the whole guide independently in Python at \$3.891 for 1/1/2027: all 31 lanes match on carriers, costs, TL/IM call and skid count.
- Recalculated the workbook in LibreOffice at 30 diesel prices from \$2.50 to \$5.499, including bracket edges: no differences from my own calculation.
- Ran the new guide with a 6/22/2026 rate date and \$3.686 diesel: it agrees with my calculation, which reproduces the June guide on every lane.
- Moved the rate date to 12/10/2026 and 4/1/2027: the correct rates are picked up, Ridgeway drops out after 3/31, and the check cells read OK.
- Checked that guide formulas are consistent down all rows: no hardcoded values and no error values.
- Checked the print setup: Mode\_Guide fits one 11x17 landscape page with legible text and no clipping or overlap.
- Checked the message's claims (Ridgeway on 14 lanes, Houston flip, Kansas City, Midlothian \$31 gap, diesel cell limits): all true.

Inspector 2:

- Cell-by-cell diff of every original tab: the only changes are 12/6/26 end dates on Dorsett's 12 terms rows and 5 accessorial rows, plus Haney's status. No old rate was changed.
- HZT25 rate base: all 440 rows match the CSV. ZIP3 is kept as text.
- Crossmark 2027 terms (31 states, class 55, discounts, AMCs), 60 fuel brackets and 7 accessorials all match the signed agreement.
- Dorsett terms and accessorials match the letter and take effect 12/7/26, open ended.
- Truckload award: all 62 primary and backup rows match the bid tab. The 6.5 mpg fuel row, accessorials, two new lanes and Marlin Ridge are loaded correctly.
- Junction Point: 10 lanes, \$145 chassis, 30 fuel brackets and 3 accessorials all match the quote.
- Rebuilt the whole guide independently at \$3.891: 0 mismatches across 31 lanes, covering carriers, costs, days, mode and skid count.
- Recalculated the workbook in LibreOffice at 34 other diesel prices from \$2.50 to \$5.499: 0 mismatches each time, so the guide is live.
- Set the rate date to 6/22/26 and diesel to \$3.686: it reproduces the June guide to the dollar, including Ashland when that lane is typed in.
- Message claims on Ridgeway (14 of 31 lanes), Houston, Kansas City and Midlothian (\$31) all check out.
- Print setup: one 11x17 landscape page, body text about 11 pt, nothing cut off or overlapping.
- Checked the printed footer's validity statement against the weekly fuel rules: it is wrong, see the mistake listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New rows loaded, old rows kept: LTL\_Base 440 (HZT25); LTL\_Terms 43 (Crossmark 31 states at FAK 55 on HZT25 eff 1/1/2027; Dorsett 12 states at FAK 60 on HZT22 eff 12/7/2026); TL\_Rates 62 (31 lanes x primary and backup, unawarded bids left out); IM\_Rates 10 with \$145 chassis; Fuel\_Tables 60 (Crossmark) + 30 (Junction Point); TL\_Fuel 1 (peg 1.20, 6.5 mpg); 19 accessorials (Crossmark 7, Dorsett 5 or 4 if the unchanged \$22 appointment fee is left open, TL 4, IM 3). Lanes L-031 Toledo and L-032 Midlothian added; Marlin Ridge (MRGC) added to Carriers; Burl Haney marked ending 12/31/2026.
   - The work **agrees**
2. The open-ended Dorsett rows (12 state terms, plus changed accessorials) are end-dated 12/6/2026. If they stay open, the guide wrongly picks the old, cheaper Dorsett rates on Southeast, Southwest and Central lanes. Ridgeway rows (through 3/31/2027) are unchanged.
   - The work **agrees**
3. Guide at diesel \$3.891 (DOE 11/16/2026) covers 31 active lanes (L-014 Ashland excluded). Fuel: Crossmark 32.6%, Dorsett 30.0%, Ridgeway 29.4%; TL \$0.41/mile; intermodal 29.0%.
   - The work **agrees**
4. Go full at (skids): 4 = L-001, 002, 003; 5 = L-004 to L-008, L-026, L-027; 6 = L-010, 012, 013, 015, 017, 018, 020, 021, 025, 028, 029, 030, 031; 7 (LTL cheaper through 6) = L-009, 011, 016, 019, 022, 023, 024, 032.
   - The work **agrees**
5. Full load mode is intermodal on 7 lanes: L-025 Denver \$3,106, L-026 Salt Lake City \$3,673, L-027 Phoenix \$3,564, L-028 Fontana \$4,228, L-029 Portland \$4,944, L-030 Tacoma \$4,976, L-032 Midlothian \$1,990 (TL \$2,021). All others are TL, including Houston (TL \$2,078 vs IM \$2,215), which was IM in June.
   - The work **agrees**
6. Spot costs: Atlanta 1 skid Ridgeway \$276, 6 skids Ridgeway \$1,142, TL Sequatchie \$688; Houston 6 skids Dorsett \$1,943; Fontana 1 skid Crossmark \$1,203, 3 skids Crossmark \$2,967 (deficit weight at 10,000 lb), 6 skids \$4,985; Cleveland 1 skid Crossmark \$388 but 2 to 6 skids Ridgeway, 6 skids \$1,628 vs TL \$1,621.
   - The work **agrees**
7. Live check: with the diesel cell at \$4.600, go-full moves to 3 at L-001, 4 at L-006, 6 at L-009 and 5 at L-015, others unchanged; at \$3.200 it moves to 5 at L-003 and 7 at L-021.
   - The work **agrees**
8. Method check: the same logic on rates in effect 6/22/2026 at \$3.686 and 6.0 mpg reproduces every figure in the existing June guide.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
