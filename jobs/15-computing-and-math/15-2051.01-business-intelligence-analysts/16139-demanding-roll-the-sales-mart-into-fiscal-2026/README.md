# Roll the sales mart into fiscal 2026

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16139

> **O\*NET task:** Maintain or update business intelligence tools, databases, dashboards, systems, or methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a retailer's sales database, its views and its store scorecard for a new fiscal year, new districts and a half-finished register replacement. |
|:---|:---|
| Employer (invented) | Sac River Farm & Home, Springfield, MO |
| To hand over | Updated SQLite database, one rerunnable script, Excel scorecard and two-page Word change note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Sac River Farm & Home, Springfield, MO**  
> **Service Desk: Work Order BI-2291**
>
> | | |
> |---|---|
> | Type | Change, scheduled |
> | Opened | Tuesday, February 3, 2026, 8:12 AM |
> | Requested by | Carolyn Kealoha, Manager, Business Intelligence |
> | Assigned to | Senior BI Analyst |
> | Due | Friday, February 6, 2026, 12:00 noon |
>
> **Subject: Roll the Sales Mart and Store Scorecard forward to fiscal 2026 and load Period 1**
>
> 1. Bring `salesmart.db` forward to fiscal 2026. That means the calendar for the full year, the store and district changes in Donald Tesfaye's December 12 memo, the approved FY26 plan, and Period 1 (January 4 to 31) from both register systems.
> 2. Update the views so that the Period 1 scorecard comes out of `v_scorecard`. Keep every existing table, view and column name. The district managers' spreadsheets call them. Add whatever else you need.
> 3. Produce the Period 1 scorecard in the Period 12 layout. The formulas stay live on the Data tab. Nothing is typed over.
> 4. The district managers will lay this next to last year's copy. Where the Period 1 figure we published for a district last year is not the LY figure on the new scorecard, add a tab that walks from one to the other in dollars, district by district.
> 5. Write a change note, two pages at most, to Donald Tesfaye, Susan Garza and me. Open with Period 1 comp sales for the company and the basis for it. Then cover what you changed, what a reader needs to know before relying on a figure, and what you need from whom.
>
> Susan's conditions on fiscal 2025 are in her January 29 email. They are not negotiable.
>
> **Hand over**
>
> - `salesmart.db`, updated
> - one script, SQL or Python, that takes the database as supplied to the database as delivered, and does no damage if it is run twice
> - `Store_Scorecard_FY26_P01.xlsx`
> - `Change_Note_BI-2291.docx`
>
> I am out until Friday morning. Where something needs a decision, make it, and put the decision and the reason in the note. The scorecard goes to Donald and the district managers at noon on Friday, so what you hand over has to be ready to send.
>
> Carolyn Kealoha
>
> **Attached:** `salesmart.db`, both register extracts, weekly inventory, Tenderline layout 2.3, cutover log, realignment memo, approved plan, FY25 Period 12 scorecard, mart readme, email of January 29

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FY26\_District\_Realignment\_Memo.docx](inputs/FY26_District_Realignment_Memo.docx) · Word document, 37 KB
- [FY26\_Sales\_Plan\_Approved.xlsx](inputs/FY26_Sales_Plan_Approved.xlsx) · Excel workbook, 19 KB
- [POS\_Cutover\_Log.xlsx](inputs/POS_Cutover_Log.xlsx) · Excel workbook, 9 KB
- [RE\_FY25\_figures\_and\_the\_P1\_scorecard.eml](inputs/RE_FY25_figures_and_the_P1_scorecard.eml) · email, 2 KB
- [Sales\_Mart\_Readme\_and\_Metrics\_v1.4.docx](inputs/Sales_Mart_Readme_and_Metrics_v1.4.docx) · Word document, 38 KB
- [Store\_Scorecard\_FY25\_P12.xlsx](inputs/Store_Scorecard_FY25_P12.xlsx) · Excel workbook, 30 KB
- [Tenderline\_Daily\_Extract\_Layout\_2.3.pdf](inputs/Tenderline_Daily_Extract_Layout_2.3.pdf) · PDF, 6 KB
- [inventory\_weekly\_p01.csv](inputs/inventory_weekly_p01.csv) · CSV table, 3 KB
- [pos\_legacy\_p01.csv](inputs/pos_legacy_p01.csv) · CSV table, 1.4 MB
- [pos\_tenderline\_p01.csv](inputs/pos_tenderline_p01.csv) · CSV table, 1.2 MB
- [salesmart.db](inputs/salesmart.db) · SQLite database, 836 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bi2291\_roll\_forward.py](output/bi2291_roll_forward.py) · Python code, 35 KB
- [Change\_Note\_BI-2291.docx](output/Change_Note_BI-2291.docx) · Word document, 39 KB
- [salesmart.db](output/salesmart.db) · SQLite database, 1.0 MB
- [Store\_Scorecard\_FY26\_P01.xlsx](output/Store_Scorecard_FY26_P01.xlsx) · Excel workbook, 38 KB

Change\_Note\_BI-2291.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Change_Note_BI-2291.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Change_Note_BI-2291.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> BI-2291 is done: the mart is on fiscal 2026 with Period 1 loaded. The scorecard and change note are ready to send at noon.
>
> **Period 1 comp sales were -2.4%:** \$25,362,221 against \$25,994,907. That compares January 4 to 31, 2026 with January 5 to February 1, 2025, the same weekdays at the same point in the season.
>
> **Before it goes out**
> - **LY is \$26.5 million, not the \$24.8 million Donald asked for.** Fiscal 2025 had 53 weeks, so the Board's figure includes New Year's week, which this period does not have. Against it, January would look 6.5% up. I kept the readme's like-for-like rule. The LY Walk tab takes each district from last year's figure to the new one.
> - **One day is missing.** Berryville traded on Sunday, January 25, but its register file was never written. The day is worth about \$16,500. I left it out and marked the scorecard. With it, South moves from -3.0% to about -2.7%, and the company stays at -2.4%.
> - **vs Plan flatters the period.** It shows +0.9% because the plan for week 1 was set on last year's New Year's week. On matching weeks it would be about -5.4%. The Board's plan is loaded unchanged.
> - **Sales are not checked to the ledger,** which closes February 13. They do agree with both register extracts.
>
> **Fiscal 2025 is untouched.** Every 2025 line still equals what we published. I found three items for Susan to decide, priced in the note:
> - A late Joplin register, \$9,371.
> - Period 12 GMROI figured on 53 weeks instead of 52.
> - Vinita's sales counted with no plan against them.
>
> **What I need from you**
> 1. May I add the Period 1 lines to `published_scorecard` once the workbook is issued? I have not done it yet.
> 2. May the weekly load use the new register rules from week 5? The load described in the readme reads only the old registers.
>
> Robert needs to request the Berryville file before about March 11, when the register host drops it. One rerun of the script with `--reload` then completes the period. A plain second run of the script changes nothing.
>
> Any manager's spreadsheet that looks up `dim_store` by store number should add `is_current = 1`, because ten stores now have two rows.
>
> Files are in output/:
> - salesmart.db
> - bi2291_roll_forward.py
> - Store_Scorecard_FY26_P01.xlsx
> - Change_Note_BI-2291.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The scorecard, database and script hold up, and the script reruns safely. But one instruction in the note would give managers wrong January districts and restate 2025 figures the Controller said must not move.
  - Correct the advice to managers in the change note: look up the store record in force on the sales date, not the "current" one, which gives wrong districts. (10 minutes)
- **10 minutes** (counts). The scorecard, database and script are sound, and rerunning the script gave the same figures. But one instruction in the note would put stores in the wrong districts in managers' own spreadsheets, so correct it before sending.
  - Correct the spreadsheet look-up advice in the note and covering message: managers should match each store's record by date, not pick the "current" one, which gives February's districts. (10 minutes)
- **12 minutes**. The scorecard, database and walk from last year's figures are sound and ready to send. But one instruction in the note would make managers' own spreadsheets show wrong districts and change 2025 results, which the controller forbade.
  - Correct the change note's advice on store lookups: managers should match the store record in force on the sales date, not the current one, which misplaces stores and alters 2025 districts. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note and message tell managers to add "is\_current = 1" when looking up stores. That returns February's districts: Period 1 puts Lamar and Houston in the wrong district, drops El Dorado Springs, and restates 2025. They should use the store row in force on the date. *(reasoning or advice)*

Slips that would do no harm:

1. The note warns about the plan's New Year's week but not two later problems: Black Friday sales are planned in Period 12 though the day falls in Period 11, and closed El Dorado Springs still carries about \$4.45 million of plan after Period 1. *(missing)*

The verdict: The scorecard, database and script are right: every Period 1 figure checks out, 2025 is untouched, and a second run changes nothing. One instruction to district managers is wrong and would give their own spreadsheets district totals that do not match the scorecard.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It avoids nearly every trap in the two register feeds and the 53-week year, and proves that published 2025 figures are unchanged. | It gets the like-for-like January comparison right, proves last year's figures are untouched, and shows each district manager in dollars why last year's number changed. | It produces a like-for-like January comparison, handles the messy two-register data correctly, and reconciles every district's old figure to the new one in dollars. |
| What holds it back | Its advice to filter store lookups on is\_current = 1 would put Lamar and Houston in the wrong district for Period 1. | It tells managers to look up stores with a "current" filter, which puts Lamar and Houston in the wrong district for Period 1. | It tells managers to filter their own spreadsheets on is\_current = 1, which puts Lamar and Houston in the wrong Period 1 districts. |
| Why this grade | The scorecard, database, script and note are ready to send. The script reproduced the results and a second run changed nothing. One wrong tip on spreadsheet lookups needs correcting, but the issued figures are unaffected. | The scorecard is right and ready to send, and the script reran cleanly with no damage. It caught duplicate, missing and misclassified register data many would miss. One wrong lookup tip needs correcting, but no published figure depends on it. | The scorecard, database and script work and reproduce exactly, last year's figures stay untouched, and hidden data traps are caught and priced. One wrong lookup tip needs correcting, but it does not affect the scorecard itself. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt Period 1 from both register extracts on my own: training, gift card, donation and permit lines out, LP to dept 70, FY26 freight added, double-keyed days counted once. All 1,270 sales rows match the delivered database to the cent or a rounding cent; total \$26,400,472.99.
- Tickets, days traded and inventory for all 127 store-weeks match my own build. Tenderline Z totals agree with their D lines.
- On the double-keyed days, net sales, tickets and landed cost at FY26 freight agree between the two systems.
- LY basis: fiscal 2025 had 53 weeks, so FY26 weeks 1-4 match FY25 weeks 2-5. LY \$26,483,953 and comp -2.4% confirmed, with the right store-weeks left out.
- published\_scorecard and every fiscal 2024-25 row I compared from v\_scorecard, v\_gmroi, v\_comp\_flag and v\_comp\_week equal the supplied database.
- Ran the script on the supplied database: output is byte-identical to the delivered file. A second run writes nothing. --reload with a made-up Berryville file works, and South moves to -2.7%.
- Data tab equals v\_scorecard on all 47 lines. Scorecard, Stores and Departments formulas follow the Period 12 workbook. The LY Walk closes to zero in every district.
- Plan loads at \$363,430,400 with Monett under 133. The note's restated plan of about \$27.90 million and -5.4% reproduces if Vinita's plan is left as it is.
- The fiscal 2025 items for Susan reproduce: Joplin \$9,371, \$2,855 and 154 tickets; GMROI on 53 and 52 weeks; Vinita \$2,976,091 and vs Plan without it.
- Tested the note's advice to add is\_current = 1 to lookups on dim\_store by store number: it gives wrong districts and drops stores for both Period 1 and fiscal 2025.

Inspector 2:

- Rebuilt Period 1 from both register extracts with my own code (parallel days, split lanes, training, agency money, LP cylinders, freight): all 1,270 store-week-department rows, tickets, days traded and inventory match the delivered mart; net sales are \$26,400,473.
- Recomputed LY and comp independently on Jan 5 to Feb 1, 2025: \$26,483,953 LY; comp \$25,362,221 against \$25,994,907, -2.43%. All four districts and the excluded store-weeks match.
- Recomputed 52-week GMROI for company, districts and stores: all match. The Period 12 GMROI on 52 weeks (1.847, 1.857, 1.856, 1.819) also matches.
- Ran the script on the supplied database: output is byte-identical to the delivered salesmart.db. A second run changes nothing.
- Tested --reload with a made-up Store 125 file for Jan 25: it loads, clears the exception and gives South -2.69%.
- Fiscal 2025 checks in the script pass: published\_scorecard is unchanged and the 2025 v\_scorecard equals it. Supplied tables and views keep their column names.
- Plan: total \$363,430,400 and Monett on 133 are correct. The plan on matching weeks comes to \$27.90 million, -5.4%, as the note says.
- Workbook: Data tab equals v\_scorecard line for line, formulas are live and consistent, and the LY Walk closes to zero in every district.
- Fiscal 2025 items for Susan (Joplin \$9,371, Vinita \$2,976,091, vs Plan without Vinita) all recomputed and correct.
- Simulated a Period 2 week: LY, the Feb 1 moves of Lamar and Houston, and the walk all behave.
- Looked at the page images of the note, the Scorecard, Stores, LY Walk, Data and Notes tabs: nothing cut off or overlapping. The note is two pages.
- Tested the note's is\_current = 1 advice against Period 1 sales: it gives wrong district totals.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL FIGURES ARE PERIOD 1 FY2026 (Jan 4-31, 2026), DOLLARS. In the database money is in cents.<br>COMPANY: net sales \$26,400,472.99. LY sales \$26,483,953.24 (FY25 weeks 2-5, all stores), total change -0.3%. Comp sales \$25,362,221.43 on \$25,994,907.48 = -2.43%, from 120 comparable store-weeks. Gross margin \$8,091,148 = 30.65% vs LY 30.57% (+8 bps). Tickets 425,935 vs 438,992 (-3.0%). Average ticket \$61.98 vs \$60.33 (+2.7%). Plan \$26,152,300 (+0.9%). GMROI 1.84.
   - The work **agrees**
2. DISTRICTS (P1 roster; 118 still in D2, 121 still in D3). D1: net \$9,808,028, LY \$10,089,626 (-2.8%), comp -2.6% (\$9,613,670 on \$9,872,050), GM 30.6% vs 30.5%, tickets 157,667, plan \$9,848,800 (-0.4%), GMROI 1.86; D2: net \$7,433,647, LY \$6,937,541 (+7.2%), comp -1.1% (\$6,589,753 on \$6,666,071), GM 30.4% vs 30.4%, tickets 120,538, plan \$7,304,700 (+1.8%), GMROI 1.82; D3: net \$6,212,928, LY \$6,401,819 (-3.0%), comp -3.0% (\$6,212,928 on \$6,401,819), GM 30.9% vs 30.8%, tickets 101,207, plan \$6,057,300 (+2.6%), GMROI 1.82; D4: net \$2,945,870, LY \$3,054,968 (-3.6%), comp -3.6% (\$2,945,870 on \$3,054,968), GM 30.9% vs 30.9%, tickets 46,523, plan \$2,941,500 (+0.1%), GMROI 1.87.
   - The work **agrees**
3. STORES, net sales and comp. 101: \$1,519,059, -3.3%; 102: \$1,360,599, -1.6%; 103: \$967,794, +0.5%; 104: \$1,028,997, -3.2%; 105: \$598,875, -0.5%; 106: \$718,994, -2.9%; 107: \$938,522, -1.4%; 108: \$661,612, -3.6%; 109: \$203,415, -5.8%; 110: \$698,599, -5.7%; 111: \$1,111,562, -3.5%; 112: \$576,165, -3.8%; 113: \$665,122, -2.7%; 133: \$717,835, +4.1%; 115: \$861,873, -1.4%; 116: \$910,976, -2.0%; 117: \$1,297,721, -4.4%; 118: \$570,851, +3.4%; 119: \$847,486, -1.4%; 120: \$1,018,993, -1.4%; 121: \$487,488, -3.2%; 122: \$973,825, -2.0%; 123: \$984,350, -3.2%; 124: \$880,609, -4.0%; 125: \$626,377, -4.3%; 126: \$885,674, -9.5%; 127: \$681,730, -3.1%; 128: \$828,177, -4.3%; 129: \$588,477, -6.1%; 130: \$793,433, +5.1%; 131: \$566,610, n/a; 132: \$828,674, +3.9%. (133 is Monett, compared with old Store 114. 109 is comparable in weeks 1-2 only, 105 in weeks 1-3, 132 in weeks 2-4.)
   - The work **agrees**
4. DEPARTMENTS. 10: \$6,862,732, comp -1.7%, GM 21.6%; 20: \$2,307,836, comp -0.4%, GM 30.1%; 30: \$3,481,195, comp +0.6%, GM 28.6%; 40: \$2,970,563, comp -3.9%, GM 29.1%; 50: \$2,410,027, comp -3.1%, GM 36.1%; 60: \$2,779,618, comp -1.3%, GM 43.1%; 70: \$3,422,913, comp -6.7%, GM 32.6%; 80: \$974,885, comp -3.3%, GM 31.6%; 85: \$390,746, comp +0.7%, GM 62.1%; 95: \$799,958, comp -4.6%, GM 40.1%.
   - The work **agrees**
5. 1. COMPARISON WEEKS. Fiscal 2025 had 53 weeks. FY26 week 1 starts January 4, 2026. Same-numbered FY25 week 1 starts December 29, 2024 and contains New Year's Day (\$4.89M against about \$6.6M in a normal January week). The like-for-like week is 364 days earlier: FY26 week n compares with FY25 week n+1, so Period 1 compares with FY25 weeks 2-5 (January 5 to February 1, 2025). This is the standard retail treatment after a 53-week year. With everything else right, leaving the old same-number join gives comp +3.9% and total +6.5%: the sign is wrong. FY25 itself must stay on same-number weeks, with week 53 having no LY, because that is how it was published. A pure 'minus 364 days' rule applied to all years would give week 53 a comparison and change published P12 comp.
   - The work **agrees**
6. 2. COMPARABLE STORE-WEEKS. Out: 131 (all 4 weeks, opened Aug 2025); 132 week 1 (56 weeks reached January 11, 2026); 109 week 3 (traded 4 days) and week 4 (closed); 105 week 4 (its LY week, FY25 week 5, traded only 2 days). In: 126 and 128 week 4 (one ice day, 6 days traded); 120 all weeks (its short week was FY25 week 1, which is not a comparison week); 133 all weeks, through 114. LY total includes 109's FY25 week 5 (\$91,400) although the store had no sales in FY26 week 4; a join that starts from this year's rows drops it.
   - The work **agrees**
7. 3. STORES. The old views join this year to last year on store\_key. Once moved stores have a new store\_key they silently lose LY. Left like that, with the week shift right, comp is -2.0% on 84 store-weeks, D4 has no comp, and total change is about +36%. The join must be on a durable store identity that also links 133 to 114. Right dimension state: new rows from 2026-01-04 for 119, 127, 128, 129 (D4), 108, 110 (D1), 122 (D3), 126 (D2); Store 133 new row; 114 closed 2026-01-03; 109 closed 2026-01-21; 118 (to D4) and 121 (to D1) from 2026-02-01, or left pending with a note.
   - The work **agrees**
8. 4. REGISTER OVERLAP. 62 terminal-days appear live in both files. 58 are true duplicates, keyed on both systems: 103, 106, 119 (Jan 11-13), 112 (Jan 11-13; terminal 3 is only in legacy on Jan 11-12) and 115 (Jan 18-20). Ticket counts match exactly and net sales match to the cent. Count once. 4 are not duplicates: 127 on January 20, morning on Tenderline and afternoon on legacy. Keep both. At 104, 110 and 123 (Jan 18-20) the two files hold different lanes. Keep both. 104 lane 5 (feed dock) stays on legacy all month. Keep it. Other tell-tale totals: no removal of duplicates \$26,738,018; new system wins on any overlapping store-day \$26,183,474; legacy wins \$25,908,751. Training rows (op\_mode T), Z rows and February 1 rows are left out of Period 1.
   - The work **agrees**
9. 5. TENDERLINE TO MART TERMS. Net = gross - returns - discounts - rewards. Not subtracting rewards adds \$110,690. Classes 901 gift card loads (a liability until redeemed), 902 donations (pass-through) and 903 state permits (collected for the state) are not revenue; leaving them in adds \$75,262, all in department 85. Class 855 LP gas belongs in department 70, as dim\_dept says and as the double-keyed days prove; left at 85 it moves \$173,332 from 70 to 85. Cost = ext\_cost x (1 + FY26 freight rate); without freight, company margin reads 31.4% instead of 30.6%. The double-keyed days reconcile to legacy by department to the cent on sales and within a few cents on cost when all of this is done. Tickets come from Z rows, not the sum of D rows.
   - The work **agrees**
10. 6. GMROI. The readme defines it on 52 weeks; the view uses 12 periods, which hold 53 weeks whenever week 53 is inside. Right: company 1.84. Left as is: 1.88. Published FY25 Period 12 used 53 weeks: company 1.875 published against 1.847 on 52 weeks (D1 1.884/1.857, D2 1.885/1.856, D3 1.844/1.819). Report it to Susan Garza; do not change it.
   - The work **agrees**
11. 7. PLAN. Every plan week is the same-numbered FY25 week times (1 + growth). So plan weeks 1-4 sit on FY25 weeks 1-4, including the New Year week. Plan P1 is \$26,152,300 and sales are 0.9% over it. The same growth rates on weeks 2-5 give about \$27.90M (\$1.75M more), and sales are 5.4% under. Black Friday: FY25 week 48, so the plan has it in week 48 (Period 12), but November 27, 2026 falls in FY26 week 47 (Period 11): about \$2.0M sits in the wrong period. The full-year total is little affected (about \$0.2M). The analyst loads the plan as approved and says this plainly; re-phasing is for Lori Fisher and the Board process. Plan rows for 114 (\$662,300 in P1) must attach to 133. Plan for 109 runs all year (\$4.45M after Period 1), though the store closed January 21.
   - The work **differs, and the work is wrong**: Period 1 plan points agree; Black Friday in the wrong period and closed store 109's remaining plan go unmentioned.
12. 8. WALK, FY25 P1 as published to LY on the new scorecard. D1: 9,104,911 + 406,905 roster - 1,895,193 week 1 + 2,473,003 week 5 = 10,089,626. D2: 9,835,798 - 3,261,673 - 1,354,159 + 1,717,574 = 6,937,541. D3: 5,849,161 + 4,173 - 1,072,577 + 1,621,063 = 6,401,819. D4: 0 + 2,850,594 - 571,177 + 775,550 = 3,054,968. Company: 24,789,870 + 0 - 4,893,106 + 6,587,190 = 26,483,953. Weeks first and roster second is equally good; the split then differs but the ends do not.
   - The work **agrees**
13. 9. DATA GAPS. Legacy file holds a late batch for Store 117 register 3 dated January 2, 2026: net \$9,370.95, cost \$6,515.45, 154 tickets. It belongs to FY25 week 53, which is closed. Keep it out of Period 1 and FY25, and report it. Store 125 Sunday, January 25 is in neither file. The log says the store traded all day and the poller hung. Its other three January Sundays were \$15,585, \$16,559 and \$16,120, so about \$16,000 is missing (effect on company comp about +0.06 point). It can be re-extracted from the host for 45 days, until about March 11. Any clearly labelled estimate of \$14,000-\$18,000 is fine. It should not be slipped into the sales table unlabelled; an openly flagged estimate is acceptable, and then totals run about \$16,000 higher. 126 and 128 on January 24 are genuine ice closures.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. The LY sales column may show the published-week basis (FY25 weeks 1-4) if it is clearly labelled and comp sales still use weeks 2-5. Differences of a few dollars from rounding are fine. New P1 rows may or may not be added to published\_scorecard. Any mechanism is fine for holding FY25 outputs fixed. FY25 late-batch and GMROI corrections made in the data, even if disclosed, break Susan's condition. Feb 1 may be loaded to FY26 week 5 or left for the Period 2 load.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 53-week year (calendar table, scorecard of Period 12, general retail knowledge): the old view compares same-numbered weeks. A professional moves FY26 comparisons one week, to FY25 weeks 2-5, while leaving FY25 comparisons, including the blank week 53, as published.
- District moves, a renumbered store and dated changes (memo, readme, view code): adding new store rows as the design intends breaks the LY join on store\_key. A professional joins on a lasting store identity, links 133 to 114, holds 118 and 121 until February 1, and keeps 2025 on the old districts.
- Register cutover (both extracts, the day log): some overlaps are duplicates, some are different lanes, one is a split day, and one dock lane never moved. The log's schedule tab does not distinguish them. A professional matches terminal by terminal on tickets and dollars, and also finds the unpolled Berryville day and the late Joplin batch.
- New-register measures are not mart measures (vendor layout, readme, dim\_dept, freight table, accounting knowledge): rewards, freight, LP gas and the non-revenue classes all need treatment. The double-keyed days let a professional prove the mapping.
- GMROI view counts 12 periods where the definition says 52 weeks (readme, view code): the two part company only when week 53 is inside. A professional fixes it going forward and reports, but does not correct, the published Period 12 figure.
- Approved plan is FY25 by same-numbered week plus growth (plan workbook, mart data, calendar knowledge): Period 1 plan is about \$1.75M light and Black Friday is in the wrong period. A professional loads the plan as approved, says what the variance is worth, and refers it to FP&A.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Is company comp sales about -2.4%, compared with FY25 weeks 2-5 rather than weeks 1-4? | Scorecard and note both show comp of -2.4% (accept -2.5% to -2.3%), about \$25.36M on \$25.99M, and the note says the comparison was moved one week because fiscal 2025 had 53 weeks. |
| c2 | 9 | Are sales from stores appearing in both register files counted once, without losing real sales? | Net sales, within \$500 each: 103 \$967,794; 104 \$1,028,997; 110 \$698,599; 115 \$861,873; 123 \$984,350; 127 \$681,730. (If a separate net-sales definition error shifts them all slightly, judge the overlap on its own.) |
| c3 | 8 | Are gift cards, donations and state permits left out of sales, and LP gas put in department 70? | Department 85 Services is about \$390,700 and department 70 Seasonal & Heating about \$3,422,900 (each within 1%). The note says the three non-revenue classes are out and that LP gas departs from the vendor's default. |
| c4 | 5 | Is new-register cost raised by inbound freight so gross margin is on the same basis as before? | Company gross margin is 30.6% (30.6 to 30.7), about 8 basis points above LY 30.6%, and the script applies the FY2026 freight rate to ext\_cost. |
| c5 | 9 | Do all four districts show comp sales on the new lineup, with moved stores keeping last year's sales? | D1 -2.6%, D2 -1.1%, D3 -3.0%, D4 -3.6% (each within 0.1 point), with LY present for 108, 110, 119, 122, 126, 127, 128 and 129. Lamar (118) is still in D2 and Houston (121) still in D3. |
| c6 | 5 | Is the new Monett store (133) treated as the same store as old 114? | Store 133 shows net sales about \$717,835, LY about \$689,300, comp +4.1%, plan \$662,300 and a GMROI (about 1.98). |
| c7 | 9 | Do 2025 figures still come out of the mart exactly as published? | published\_scorecard rows for 2025 are unchanged, and v\_scorecard for 2025 matches them on every column, for all 12 periods, with the three old districts. Test P12 company: comp +4.3%, GMROI 1.875. |
| c8 | 6 | Is Period 1 GMROI built on 52 weeks, not the 53 weeks now inside twelve periods? | Company GMROI is 1.84 (D1 1.86, D2 1.82, D3 1.82, D4 1.87), and the view counts 52 weeks. |
| c9 | 5 | Is Susan Garza told, with amounts, that published Period 12 GMROI is overstated, without it being corrected? | The note tells her that FY25 P12 GMROI covers 53 weeks and was published as 1.875 (1.88) against about 1.847 (1.85) on 52 weeks, and asks for her decision. |
| c10 | 10 | Does the note warn that the approved plan is built on unshifted weeks, so 'vs Plan' flatters Period 1? | Plan is loaded unchanged (\$26,152,300). The note says plan weeks copy same-numbered FY25 weeks, sizes it (about \$1.75M light in P1; +0.9% becomes about -5.4%), and puts it to Lori Fisher. Mentioning Black Friday landing in Period 12 instead of 11 is a bonus, not required. |
| c11 | 7 | Does the walk split each district's LY change into store moves and week shift, and tie out? | Published to new LY: D1 \$9,104,911 to \$10,089,626; D2 \$9,835,798 to \$6,937,541; D3 \$5,849,161 to \$6,401,819; D4 \$0 to \$3,054,968; company \$24,789,870 to \$26,483,953. Store moves and week shift are separate, and Donald is told why LY is not \$24.8M. |
| c12 | 6 | Are the missing Berryville day and the late Joplin batch both found, sized and kept out of Period 1? | Store 125, January 25: named as missing, sized at \$14,000-\$18,000, re-extract requested from Robert Coleman or Corvane. Store 117, January 2: \$9,371 named as belonging to closed FY25 and left for Susan. Neither is hidden in the totals. |
| c13 | 4 | Does the one script rebuild the delivered database from the supplied one, and survive a second run? | Run on a fresh copy of the supplied database, it gives P1 net sales equal to the delivered file. Run again, totals, store rows and calendar rows do not change and no error leaves the file half done. |
| c14 | 5 | Could the scorecard and note be sent at noon Friday without further editing? | Scorecard keeps the Period 12 look and live formulas, shows four districts with leaders and Period 1 dates, has rewritten notes and no error cells. Note is two pages or less, opens with comp, is plain to an executive, and marks figures as ahead of the February 13 ledger close. |

Fatal mistakes:

- The scorecard or note reports Period 1 comp sales as growth (a positive company figure).
- Fiscal 2025 rows in published\_scorecard are altered or deleted.
- Company net sales for Period 1 are off by more than 5% from \$26.4M, for example from loading Z rows or training rows as sales.
- The delivered database will not open, or v\_scorecard returns no Period 1 rows.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
