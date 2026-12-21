# Rebuild the co-op's shared query library

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16135

> **O\*NET task:** Maintain library of model documents, templates, or other reusable knowledge assets.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 31 overlapping database queries, then hand over a cleaned-up library, an Excel catalog with check figures, and a two-page memo to the manager. |
|:---|:---|
| Employer (invented) | Sapphire Ranch & Home Cooperative, Missoula, MT |
| To hand over | Folder of .sql files, Excel catalog and two-page Word memo |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **45 minutes**, so 98% of a person's time is saved (three judges: 40 minutes, 45 minutes, 55 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Crawford, BI Manager, Sapphire Ranch & Home Cooperative  
> **Date:** Thursday, June 4, 2026  
> **Subject:** Query library v3
>
> Good morning,
>
> Thank you so much for taking this on. Our two new analysts start Monday, June 15, and the shared query library is the first thing I'll put in front of them. It has 31 entries, written by five people over five years, and several of them answer the same question. I'd love v3 to be something they can open on day one and trust without having to ask around.
>
> Please go through every entry and decide whether we keep it, fix it, merge it or retire it. I've told Kathryn we'll end up with one query per number, so please aim for that. I haven't answered any of the comments people sent in, so the calls are yours.
>
> By end of day Thursday, June 11, please send me:
>
> 1. **The v3 library.** A folder of .sql files, one per entry, that run as they are against the training mart.
> 2. **The catalog.** An Excel workbook. For each v3 query, give what a new analyst needs to pick the right one, and its answer for fiscal May 2026 on the training mart, so they can check their own run against it. Give the net sales answer by store as well as in total. For each of the 31 old entries, say what became of it and why. For each report on the register, say which query it runs on from now on.
> 3. **A memo to me.** Word, two pages at most. Tell me what is changing, how far the numbers people are used to will move, and what anyone needs to decide or do, and by when.
>
> Everything is in the inputs folder: the export of the current library, the training mart and its data dictionary, Kathryn's measure definitions, our house rules, the report register, the run log, and the comments. I also put in the credit agreement extract, the bylaws and this year's store manager incentive plan, since some of these queries feed them.
>
> I know it's a lot of careful reading, and I'm really glad it's you doing it.
>
> Warmly,  
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FIN-014\_measure\_definitions.docx](inputs/FIN-014_measure_definitions.docx) · Word document, 37 KB
- [FW\_query\_library\_v3\_comments.eml](inputs/FW_query_library_v3_comments.eml) · email, 3 KB
- [FY2026\_store\_manager\_incentive\_plan.pdf](inputs/FY2026_store_manager_incentive_plan.pdf) · PDF, 3 KB
- [bylaws\_articles\_III\_IX.docx](inputs/bylaws_articles_III_IX.docx) · Word document, 37 KB
- [credit\_agreement\_extract.pdf](inputs/credit_agreement_extract.pdf) · PDF, 5 KB
- [library\_house\_rules.docx](inputs/library_house_rules.docx) · Word document, 36 KB
- [query\_library\_v2.6\_export.sql](inputs/query_library_v2.6_export.sql) · SQL code, 22 KB
- [query\_run\_log.csv](inputs/query_run_log.csv) · CSV table, 78 KB
- [report\_register.xlsx](inputs/report_register.xlsx) · Excel workbook, 7 KB
- [training\_mart.sqlite](inputs/training_mart.sqlite) · SQLite database, 4.0 MB
- [training\_mart\_data\_dictionary.xlsx](inputs/training_mart_data_dictionary.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [query\_library\_v3/Q-001\_fiscal\_calendar.sql](output/query_library_v3/Q-001_fiscal_calendar.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-002\_last\_year\_date.sql](output/query_library_v3/Q-002_last_year_date.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-101\_net\_sales\_by\_store.sql](output/query_library_v3/Q-101_net_sales_by_store.sql) · SQL code, 3 KB
- [query\_library\_v3/Q-103\_daily\_net\_sales.sql](output/query_library_v3/Q-103_daily_net_sales.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-106\_tender\_by\_store.sql](output/query_library_v3/Q-106_tender_by_store.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-111\_gross\_margin\_by\_department.sql](output/query_library_v3/Q-111_gross_margin_by_department.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-120\_comparable\_store\_sales.sql](output/query_library_v3/Q-120_comparable_store_sales.sql) · SQL code, 5 KB
- [query\_library\_v3/Q-131\_inventory\_turns.sql](output/query_library_v3/Q-131_inventory_turns.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-132\_gmroi.sql](output/query_library_v3/Q-132_gmroi.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-133\_borrowing\_base.sql](output/query_library_v3/Q-133_borrowing_base.sql) · SQL code, 4 KB
- [query\_library\_v3/Q-134\_inventory\_position.sql](output/query_library_v3/Q-134_inventory_position.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-140\_active\_members.sql](output/query_library_v3/Q-140_active_members.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-150\_average\_ticket.sql](output/query_library_v3/Q-150_average_ticket.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-160\_return\_rate\_by\_return\_date.sql](output/query_library_v3/Q-160_return_rate_by_return_date.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-161\_return\_rate\_by\_sale\_date.sql](output/query_library_v3/Q-161_return_rate_by_sale_date.sql) · SQL code, 3 KB
- [query\_library\_v3/Q-170\_tickets\_by\_hour.sql](output/query_library_v3/Q-170_tickets_by_hour.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-180\_fuel\_gallons\_and\_margin.sql](output/query_library_v3/Q-180_fuel_gallons_and_margin.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-190\_patronage\_basis.sql](output/query_library_v3/Q-190_patronage_basis.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-191\_1099\_patr\_totals.sql](output/query_library_v3/Q-191_1099_patr_totals.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-201\_incentive\_plan\_net\_sales\_fy2026.sql](output/query_library_v3/Q-201_incentive_plan_net_sales_fy2026.sql) · SQL code, 2 KB
- [query\_library\_v3\_catalog.xlsx](output/query_library_v3_catalog.xlsx) · Excel workbook, 50 KB
- [query\_library\_v3\_memo.docx](output/query_library_v3_memo.docx) · Word document, 40 KB

query\_library\_v3\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="query_library_v3_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="query_library_v3_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> The v3 library, the catalog and the memo are ready. The 31 entries are now 20 queries: 5 kept, 14 corrected, 10 merged, 2 retired, and one new one for the incentive plan. Each file runs as saved on the training mart. I also recalculated the main measures separately, and they agreed.
>
> **Please read these before Monday:**
>
> - **Bank certificates (Kathryn).** The borrowing base query never picked up the November 2025 amendment. Five certificates have come due on the old terms, and the base reads about 11% too high. The May certificate is due June 19. If the error is material, corrected certificates are due within ten business days of her learning of it.
> - **Boot claim (Dylan).** He plans to tell buyers on June 16 that returns have turned and they can drop the claim. May only looks low because customers still have most of their 60 days to bring things back.
> - **May comp (Dwight).** It is -2.1%, not +17%. Periods 1 to 3 also went out as growth and were declines. His managers were right.
> - **Incentive statements (Donald).** The plan fixes the February version of Q-101 for the whole year, but the quarter 1 statements ran on a later version that read lower for every store. That is why there is a second, frozen net sales query, Q-201. It is the one exception to one query per number.
>
> **Kathryn's choice of Q-101:** I kept it as the net sales query but corrected it. It tied to her ledger because its errors cancel out in May. By store it is off by -13% to +24%.
>
> **What I need from you:**
>
> 1. Can someone confirm Q-201 against a saved copy of the February Q-101? I rebuilt it from the change notes, so please check it before anyone is paid on it.
> 2. Who can move the Missoula lobby screen to Q-140? It runs on old Q-142 and isn't on the report register. Please leave Q-142 on until then.
> 3. Is Liam still the owner of his seven queries? He sent no comment and doesn't appear in the run log.
>
> Training mart percentages should carry over to the full data, but its dollars won't. The full-size bank figures in the memo are estimates. I had only the extract of the credit agreement, and I couldn't see the signed certificates or the amount drawn.
>
> I also added two sheets you didn't ask for: an answer to each comment, worded so you can send it back, and the earlier-period figures behind the memo.
>
> Files are in output/:
> - query_library_v3/ (20 .sql files)
> - query_library_v3_catalog.xlsx
> - query_library_v3_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The queries run, match their listed answers and catch serious errors others missed. But sponsors could be given a wrong member count, and two unattended displays would show old figures without anyone noticing. All are quick fixes.
  - Tell Lucas, in his reply and the memo, that 1,361 and 62% come from a small sample, and that he must run the member query on full data before correcting sponsors. (15 minutes)
  - Make the weekly inventory query pick the latest Saturday by itself again, so Monday's automatic report does not repeat 30 May stock, and correct its notes in the catalog. (15 minutes)
  - Make the member query follow the latest period for the Missoula lobby screen, or warn whoever moves the screen that its count will otherwise freeze at May. (10 minutes)
- **45 minutes** (counts). All 20 queries run and match the catalog, and the serious problems are caught. But two automatic displays would silently show old figures, and sponsors could be given a member count drawn from a small sample.
  - Make the weekly inventory query pick the latest Saturday by itself again, or Monday's automatic report repeats 30 May stock; then retest it and correct the catalog and memo notes. (15 minutes)
  - Tell Lucas the 1,361 members and "62% too high" are sample results only, and that he must run the new query on full data before correcting sponsors. Change memo and catalog. (15 minutes)
  - Make the member query safe for the unattended Missoula lobby screen, by defaulting to the latest period or adding a clear warning, so its count does not freeze at May. (15 minutes)
- **55 minutes**. The queries run and the main corrections are sound and clearly explained. But one member count from a small sample is presented as official, and two unattended displays would show outdated figures without anyone being told.
  - Tell Lucas, in the memo and the catalog reply, to run the new member query on the full data, and remove 1,361 and 62% as figures for sponsors. (15 minutes)
  - Make the weekly inventory report pick the latest Saturday by itself again, test it, and correct the notes, so Monday's automatic run does not repeat old stock figures. (20 minutes)
  - Make the member count usable on the unattended Missoula lobby screen by having it follow the latest period, or warn clearly that someone must update it. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Lucas is told the official member count is 1,361 and the sponsors' figure is 62% too high. Both come from a 1-in-40 ticket sample, and member counts cannot be scaled up from it. He needed telling to run the query on the full data. *(reasoning or advice)*
2. The weekly inventory report used to pick the latest Saturday itself. The new query is fixed at 30 May, so the Monday server run will repeat old stock figures until someone edits it. The memo says nothing moves; only a brief catalog note mentions setting the date. *(does not work)*

Slips that would do no harm:

1. The covering message says the old borrowing base reads about 11% too high. It is about 13% too high; 11% is how far the old figure must fall. The memo and catalog show the change correctly. *(fact or figure)*
2. The work says to move the Missoula lobby screen to the new member query, but that query is fixed to fiscal May. The unattended screen would freeze at that count until someone edits the period, and nothing warns of this. *(reasoning or advice)*
3. The catalog says the board was shown margin about 4 to 5 points too high. For the two quarters the board actually saw, the gap was about 4 points, as the memo says. *(fact or figure)*
4. The catalog says the old department sales query "left returns in", so it overstated sales. In fact it counted only sale tickets and left returns out, which is why it read high. *(wording)*

The verdict: The queries all run, their May answers are right, and the memo catches the serious bank, comparable sales, boot claim and incentive pay problems. The weak spots are a sponsor member count that cannot be scaled up and a weekly stock report now stuck on one date.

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
| What it does best | It finds the hidden faults behind trusted numbers, including outdated bank terms, a false sales gain and wrong incentive figures, and gives each an owner and date. | It catches errors already outside the team, in bank certificates, incentive pay, sales growth and the boot claim, and gives each an owner and date. | It finds the real faults behind familiar numbers and turns them into named, dated actions on the bank certificates, comp report, boot claim and incentive pay. |
| What holds it back | It calls a member count from a one-in-forty sample official, and the weekly inventory query now needs its date changed by hand. | The weekly inventory query is fixed to one Saturday, so the unattended Monday report will repeat old figures, and the memo does not warn of it. | It gives Lucas a sample-based member count as official, and fixes the weekly inventory query to one date without a clear warning. |
| Why this grade | All 20 queries run and match the catalog answers. It caught costly problems most analysts would partly miss and explained them in two pages. The member count and fixed inventory date need correcting, but both are quick fixes. | All 20 queries run, every old entry and report is accounted for, and serious hidden errors surface with deadlines. The frozen inventory date and the overconfident member count need quick fixes but don't undermine the library. | All 20 queries run and those I checked match the catalog. It caught costly errors most analysts would miss, including outdated bank terms and the frozen incentive measure. The member count and fixed inventory date need quick follow-up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 20 .sql files as saved on a read-only copy of the training mart. Every file ran, and every row shown in the catalog matched (Q-191 shows only its first and last five rows, and says so).
- Ran all 31 old v2.6 entries. The old May figures checked in the catalog and memo reproduce: 175,126.21; +16.9%; 34.7%; 1,516 and 2,203; 219,018.23; 904 patrons.
- Recalculated net sales by store separately: 174,997.54, and all ten stores agree. The split-payment, gift-card and round-up columns also agree.
- Checked the comp for periods 1 to 4 against FIN-014 item 3 (364-day shift, 13 full periods, closures, fuel out): -7.6, -2.9, -2.7 and -2.1 hold.
- Checked Q-133 against the credit agreement and Second Amendment, and reran the five earlier period ends. The figures agree.
- Recalculated the 60-day return rate for all 16 periods in Python. All match 'Behind the memo', including last May at 1.35% on its last day and 3.80% final.
- Checked Q-190 against bylaws 9.2 and 3.5: 867 patrons, 81 and 14 members reclassified, and the 18-of-720 payments point all hold.
- Checked Q-201 and the quarter 1 incentive comparison against plan section 4 and the Q-101 change history. They agree.
- Compared the old and new board margin and net sales by quarter. 'About 4 points' and '11% / 2%' hold.
- Compared run-log counts, register mapping and due dates with the catalog. They agree, and all 23 reports are covered.
- Thinned the member tickets at random to see whether the member counts and the 2,203 / 1,361 ratio survive sampling. They do not.
- Looked at the memo pages and the main catalog pages. The memo is two pages and nothing is unreadable.

Inspector 2:

- Ran all 20 .sql files as saved against the training mart: every one runs, and the co-op, store and department answers match the catalog's May answers sheet
- Re-ran the v2.6 entries for May: the old figures quoted (Q-101 to Q-190) match what the old queries return
- Net sales: the Q-101 co-op row, the four Q-103 weeks and the Q-111 total all equal 174,997.54, and the tender tie-out holds, including 806.46 sales tax
- Comps for fiscal 2026 periods 1 to 4, old and v3, reproduce. Dillon and Philipsburg are correctly left out, and the step-by-step bridge from 16.9 to -2.1 reproduces
- Borrowing base re-run for all six period ends on old and new terms: matches the catalog. Measured against the correct base, the old figure is 12.6% to 13.3% too high
- Incentive Q-201 for quarter 1 totals 468,747.01 against 433,697.20 on v2.4, with every store lower by 2.1% to 16.6%, as stated
- Sale-date return rates, both last-day and within 60 days, reproduce for all 16 periods, and May is not final until 29 July
- Patronage: 867 patrons and 761,915.57, with 81 and 14 members changing class and 18 of 720 payments flagged, all reproduce. 1099 totals are unchanged
- Run log counts per query, the lobby screen's use of Q-142 and Donald's 20 May runs are confirmed
- Coverage: all 31 old entries and all 23 registered reports are mapped. The memo is two pages and readable
- Board margin by quarter, old against v3: 33.8% against 30.2% for fiscal 2025 Q4, and 34.0% against 29.8% for fiscal 2026 Q1

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CHECK FIGURES, fiscal May 2026 (period 4, May 3 to May 30), training mart. House net sales 174,997.54. Incentive net sales (Q-101 v2.3) 198,627.83; v2.4 as exported 175,126.21. v2.3 by store 1 to 10: 34,628.84; 23,992.89; 28,488.28; 17,001.74; 10,632.88; 21,788.28; 8,061.80; 16,369.36; 19,117.15; 18,546.61. Q1 by store, v2.4 then v2.3: 1: 72,688/80,931; 2: 45,706/54,805; 3: 62,391/65,053; 4: 37,103/37,892; 5: 28,255/29,097; 6: 49,608/52,952; 7: 21,294/21,870; 8: 37,661/40,652; 9: 40,982/45,908; 10: 38,011/39,587. Gross margin 51,988.64, or 29.7% (old Q-110 gave 34.7%; Q-111 used today's item cost instead of cost at sale). Comp -2.1% (old Q-120 +16.9%, old Q-121 +3.5%). Comp by store: 1 -1.6%, 2 +5.8%, 3 -7.7%, 4 -7.1%, 5 -8.5%, 6 -1.1%, 8 -1.6%, 10 +3.2%. Turns 2.76 (old 3.35, which let in fuel, consigned goods and a 53rd week). GMROI 1.32 (old 1.56). Inventory position at May 30: owned 405,807.82, consigned 3,844.67. Active members 1,361 (old Q-140 1,516; Q-141 added up to 2,203, because it counts a member once per store and once per version). Added-up store counts are never the co-op figure, even when counted by member (2,030). Average ticket 128.71 on 1,416 sale tickets (old 112.59). Return rate by return date 3.98% (old 3.95%). Return rate by sale date, within 60 days: P1 4.73% complete; P2 3.96%, P3 3.52%, P4 1.64% incomplete. Seen at the same age, on the last day of each period, the rates were 2.3%, 1.8%, 1.7% and 1.6%; for workwear and boots 4.3%, 5.2%, 6.6% and 5.5%, so no improvement there. Busiest hour is 11 a.m. (198 tickets). Q-170 used the computer's own time zone, so it is right on a Missoula laptop and shows 5 p.m. on the server; Q-171 took off 7 hours all year and is an hour early in summer. The fix uses dim\_date.utc\_offset\_hours. Fuel 4,528.3 gallons, 21.0 cents per gallon; diesel #2 clear 22.7, dyed diesel 19.5, unleaded 87 19.4, unleaded 91 19.4. Tender receipts 177,461.52: account 19,669.44, card 102,029.74, cash 24,555.02, check 13,331.90, gift 17,875.42. Patronage basis: May 90,772.29; fiscal 2025 761,915.57. 1099-PATR tax year 2025: 587 members, 29,381.92. BORROWING BASE, old query then corrected: Dec 27 209,696.75/185,605.01; Jan 31 194,245.14/172,304.59; Feb 28 189,264.74/168,142.87; Apr 4 213,819.14/188,901.12; May 2 222,132.35/196,057.53; May 30 219,018.23/194,204.70. Each is about 13% too high. Training dollars are about 1 in 40, so the true May base is near 7.8 million, below the 8.0 million commitment, where the old figure was near 8.8 million. Real dollars must come from production. WHAT BECOMES OF THE 31. Keep with small or no change: Q-001, Q-106, Q-134 (its date ignores the period asked for; consigned shown apart), Q-160 (take out gift loads and round-up), Q-180, Q-191. Fix: Q-002 (364 days back), Q-102 or a new ID as house net sales, Q-111, Q-121, Q-131, Q-132, Q-133, Q-140, Q-150, Q-161, Q-170, Q-190. Keep locked: Q-101 in v2.3 form. Merge: Q-103, Q-104 and Q-105 into house net sales by day, district and department (Q-103 used the UTC date, Q-104 counts Deer Lodge twice, Q-105 leaves out returns); Q-110 into Q-111; Q-120 and Q-122 into Q-121; Q-130 into Q-131; Q-141 into Q-140; Q-171 into Q-170. Retire: Q-142, Q-900, Q-901. ACCEPTABLE ALTERNATIVES. Any numbering, provided old IDs are not reused for something else; the frozen query may have a new ID if the link to Q-101 v2.3 is stated. Grains may be separate files or one file with a setting. Q-001 and Q-002 may be kept as helpers or folded in. Q-141 may stay as a by-store view if it counts member\_id and warns against adding up. Q-142 may be held briefly while someone confirms the lobby screen's owner. Percentages may be rounded to one decimal. A worker who says training figures show the pattern and production must supply the dollars is right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same problem, opposite treatment. Q-101 is wrong, but the incentive plan (section 4) defines pay by that query as it stood on February 1, 2026, so it must be kept wrong. Q-133 is also out of line, but the credit agreement defines the number in words, so the query must be fixed. A professional reads what each document binds to.
- Q-101 was edited on March 17, 2026 (its history block), after the plan year began. The form to keep is version 2.3, not the one in the export. The run log shows the Q1 statements ran on May 20, so they used the wrong form.
- The CFO's evidence is true but misleading. Q-101 matches the ledger in total because double-counted split payments and dropped gift card payments cancel out. Only a store-level comparison shows it.
- Fiscal 2025 had 53 weeks (dim\_date). That shifts last year's matching dates by a week, which also changes which stores qualify: Philipsburg's closure starts May 22, so it is under seven days in the wrong window and ten days in the right one. The same extra week gets into any rolling year built from twelve fiscal periods (turns, active members).
- The May sale-date return rate is low because the 60 days have not run out, not because returns improved. No file says so. Dylan plans to act on it.
- The promise of one query per number cannot be kept in full. Net sales, inventory and returns each need named exceptions for pay, bank, patronage or vendor use. A professional offers one house query per number plus a short list of locked exceptions, and tells Maxine so.
- Q-191 has no logged runs and is not on the register, but it supports an annual January tax form. Q-142 has the most runs (over 1,300), from a lobby screen with no report or owner, and can go.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The incentive-plan query is kept in the exact form it had on February 1, 2026, for RPT-07 only. | The library holds a separate entry for the store manager incentive report (RPT-07) that is Q-101 version 2.3: still joined to fact\_tender, with the line "AND td.tender\_type &lt;> 'GIFT'" (added March 17, 2026) taken out. Its fiscal May total is 198,627.83. Every other report that used Q-101 (RPT-02, RPT-05) moves to the new net sales query. The entry is locked and has an end date that covers the final statement (March 16, 2027) and preferably the 60-day recalculation window after it (about May 15, 2027). |
| c2 | 7 | The memo says the Q1 incentive statements already sent used the wrong version of Q-101, with the size. | The memo says the May 22 statements were run on May 20 with version 2.4, changed on March 17, when the plan requires the February 1 form. It gives the size: Q1 (periods 1 to 3) is 433,697.20 under 2.4 against 468,747.01 under 2.3, about 7.5% low, or by store 2% to 17% low. It asks Donald Stevens (with Kathryn Thompson) to rerun them. It also says his offer to switch queries in August cannot be taken up this plan year. |
| c3 | 10 | The new net sales query gives 174,997.54 for fiscal May, with the right store figures. | Catalog shows 174,997.54 in total (within 1 dollar). Stores 1 to 10: 31,715.89; 20,644.44; 25,107.15; 13,560.90; 9,909.94; 20,348.86; 7,069.48; 14,705.37; 16,858.51; 15,077.00. This leaves out gift card loads (1,475.00) and customer round-up donations (182.52), which are money owed to others and not revenue, and does not join to the tender table. |
| c4 | 8 | The work rejects Q-101 as the house standard and explains why its tie to the ledger is a coincidence. | Explains that two errors cancel: tickets paid with two non-gift tenders are counted twice (about +15,706 in May, 93 tickets) while tickets paid wholly by gift card are dropped (about -17,235, 233 tickets), with gift loads and round-up adding about 1,658. The total is only 0.07% off, but stores are wrong by about -13% to +24% (for example Missoula South 18,032 against 20,644; Salmon 18,643 against 15,077). The memo tells Maxine this so that she can answer Kathryn. |
| c5 | 12 | Comparable store sales for fiscal May 2026 is given as -2.1%, not an increase. | -2.1% (135,163.25 against 138,090.57). Needs all three: last year's dates are May 4 to May 31, 2025 (364 days back, because fiscal 2025 had 53 weeks, so matching week numbers is a week off and misses last year's Memorial Day week); fuel, gift cards and round-up are out; and two stores are out, Dillon (only 12 full periods of trading before May) and Philipsburg (shut May 22 to June 15, 2025). The other eight stores stay in, including Superior, shut only three days. |
| c6 | 6 | Turns, GMROI and active members use exactly 52 weeks and match the expected values. | All three: inventory turns 2.76 (cost of goods 1,014,199 over average inventory 366,800), GMROI 1.32, active members 1,361. The window is May 31, 2025 to May 30, 2026, with 52 Saturdays. The old way of taking twelve fiscal periods gives 53 weeks, because fiscal 2025 had 53. Rounding differences are fine. |
| c7 | 9 | The bank query stays a separate entry and gives a fiscal May borrowing base of 194,204.70. | Q-133 is kept apart from Q-134 despite Brandon's request, and brought into line with the Second Amendment: 55% rate, 180-day limit and live poultry left out. Items never sold are aged from first receipt, so blank sale dates are not dropped. Eligible inventory is 353,099.46 and the borrowing base 194,204.70. The entry does not read its rules from a house definition that might later change. |
| c8 | 6 | The memo warns Kathryn that bank certificates since December were overstated, and that the next is due June 19. | Says that certificates for fiscal months ending December 27, 2025 to May 2, 2026 (five) were, so far as the old query fed them, about 13% too high. Asks Kathryn to rerun them on production data and send corrected ones; the agreement allows ten business days from becoming aware. Says the May certificate, due June 19, must use the fixed query. A note that the lower base may now be what limits borrowing is a plus, not required. |
| c9 | 8 | The sale-date return rate for May is marked as not final, and Dylan's conclusion is stopped. | Says May's 1.6% cannot be compared with earlier periods, because customers have 60 days to return goods and the data stops at May 30. Gives fiscal period 1 (February), 4.7%, as the latest complete figure; period 2 is not complete until June 3. Says the buyers should not drop the boot vendor claim on this evidence at the June 16 meeting. The query or catalog stops or flags unfinished periods. Keeps both return rates (Q-160 and Q-161). |
| c10 | 5 | The patronage query uses each member's class at the time of purchase, and Doris is told before August 18. | Fiscal 2025 patronage basis is 761,915.57 (867 patrons), against 798,185.48 (904 patrons) in Doris's April draft, about 36,270 or 4.8% too high. The old query gave members who became Patron Members part-way through credit for the whole year. The memo asks Doris to rerun the draft before the August 18 board meeting. May alone is 90,772.29 either way. |
| c11 | 4 | The 1099-PATR query (Q-191) is kept even though the run log shows no runs. | Q-191 stays active, with the reason: it is for a yearly January tax filing, run by hand, and the log starts only on February 9, 2026, so no runs is not evidence that nobody uses it. The check figure is for tax year 2025, not fiscal May: 587 members, 29,381.92. |
| c12 | 4 | District comps put Deer Lodge in the same district in both years. | Both years use today's districts, so Deer Lodge (moved from North to Divide on March 1, 2026) is in Divide in both. May comps are Valley -2.5%, North -3.6%, Divide +0.8%. |
| c13 | 5 | Queries give right answers for another period when only the settings at the top are changed. | Open three files in a SQLite tool with training\_mart.sqlite and change only the block at the top. Net sales for fiscal 2026 period 2 is 162,119.71. The comp for fiscal 2026 period 2 is -2.9%. The borrowing base for December 27, 2025 is 185,605.01. All three match, with nothing further down to edit. |
| c14 | 4 | A newcomer could choose correctly between look-alike queries from the catalog alone. | In plain words, the catalog says when to use and when not to use each of these, and points to the right one: house net sales, incentive net sales, tender receipts (Q-106, which is cash taken and not sales), patronage basis; inventory position and bank inventory; and the two return rates. Names make the difference plain. The exceptions to one query per number are named as exceptions. |

Fatal mistakes:

- Most of the .sql files do not run against training\_mart.sqlite as delivered.
- The library leaves no working query for both the bank certificate (RPT-12) and the incentive statements (RPT-07), because they were retired or merged into house measures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
