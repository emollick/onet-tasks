# Rebuild the co-op's shared query library: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2051.01-business-intelligence-analysts/16135-demanding-rebuild-the-co-ops-shared-query-library/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2051.01-business-intelligence-analysts/16135-demanding-rebuild-the-co-ops-shared-query-library/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [for\_Maxine\_only\_comments\_and\_backing\_figures.xlsx](output/for_Maxine_only_comments_and_backing_figures.xlsx) · Excel workbook, 17 KB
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
- [query\_library\_v3/Q-140\_active\_members.sql](output/query_library_v3/Q-140_active_members.sql) · SQL code, 3 KB
- [query\_library\_v3/Q-150\_average\_ticket.sql](output/query_library_v3/Q-150_average_ticket.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-160\_return\_rate\_by\_return\_date.sql](output/query_library_v3/Q-160_return_rate_by_return_date.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-161\_return\_rate\_by\_sale\_date.sql](output/query_library_v3/Q-161_return_rate_by_sale_date.sql) · SQL code, 3 KB
- [query\_library\_v3/Q-170\_tickets\_by\_hour.sql](output/query_library_v3/Q-170_tickets_by_hour.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-180\_fuel\_gallons\_and\_margin.sql](output/query_library_v3/Q-180_fuel_gallons_and_margin.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-190\_patronage\_basis.sql](output/query_library_v3/Q-190_patronage_basis.sql) · SQL code, 2 KB
- [query\_library\_v3/Q-191\_1099\_patr\_totals.sql](output/query_library_v3/Q-191_1099_patr_totals.sql) · SQL code, 1 KB
- [query\_library\_v3/Q-201\_incentive\_plan\_net\_sales\_fy2026.sql](output/query_library_v3/Q-201_incentive_plan_net_sales_fy2026.sql) · SQL code, 2 KB
- [query\_library\_v3\_catalog.xlsx](output/query_library_v3_catalog.xlsx) · Excel workbook, 41 KB
- [query\_library\_v3\_memo.docx](output/query_library_v3_memo.docx) · Word document, 41 KB

## The covering note the AI wrote with it

Maxine,

The v3 library, the catalog and the memo are ready. The 31 entries are now 20 queries: 5 kept, 14 corrected, 10 merged, 2 retired, and one new one for the incentive plan. Each file runs as saved on the training mart. I also recalculated the main measures separately, and they agreed. **None of the files has been run on the full mart yet.**

**Please read these today; the first two need action tomorrow:**

- **Bank certificates (Kathryn, tomorrow).** The borrowing base query never picked up the November 2025 amendment. Five certificates have come due on the old terms. The corrected base is about 11% lower.
  - **By Friday, June 12:** she should compare the amount drawn with the corrected base. If the loan is over, the excess should be repaid at once. The agreement gives five business days from when the loan went over, not from when anyone noticed, so that time may already have passed. If the loan is over now, or was at any time since December, she should call counsel and the bank that day.
  - **By Thursday, June 18:** the May certificate should be delivered. It is due June 19, but that is Juneteenth, a bank holiday.
  - **If the error is material:** corrected certificates are due within ten business days of her learning of it.
- **Full-mart test (you, tomorrow).** Please have v3 tested on the full mart before anyone switches the report server or sends out a corrected figure.
  - Four weekly reports run Monday, and their layouts and date settings need checking. If that can't be done tomorrow, run Monday's reports on v2.6.
  - Please include Q-120 and Q-170, because Dwight needs both on Monday. The steps are in the memo.
- **Boot claim (Dylan, Monday).** He plans to tell buyers on June 16 that returns have turned and they can drop the claim. May only looks low because customers still have most of their 60 days to bring things back. Nothing here shows that returns have turned.
- **May comp (Dwight, Monday).** It is -2.1% on the training mart, not +17%. Periods 1 to 3 also went out as growth and were declines. His managers were right. The figure he sends should come from the full-mart run.
- **Older period sales reports (Kathryn, by July 7).** Reports sent to executives before March 17 ran about a tenth too high. February and every period of fiscal 2025 come down by 8% to 11%. She needs to decide how far back to restate them before the July 8 reports go out.
- **Incentive statements (Donald, by June 30).** The plan fixes the February version of Q-101 for the whole year, but the quarter 1 statements ran on a later version that read lower for every store. That is why there is a second, frozen net sales query, Q-201. It is the one exception to one query per number.

**Kathryn's choice of Q-101:** I kept it as the net sales query but corrected it. It tied to her ledger because its errors cancel out in May. Correcting it moves single stores by as much as 19% down or 14% up.

**What I need from you:**

1. Can someone confirm Q-201 against a saved copy of the February Q-101? I rebuilt it from the change notes, so please check it before anyone is paid on it.
2. Who can move the Missoula lobby screen to Q-140, and who will keep it current? It runs on old Q-142 and isn't on the report register. Q-140 does not move forward by itself, so its period has to be set after each close, and the screen must read only the CO-OP row. Please leave Q-142 on until then.
3. Is Liam still the owner of his seven queries? He sent no comment and doesn't appear in the run log.

Training mart percentages should carry over to the full data, but its dollars and counts won't. The full-size bank figures in the memo are estimates. I had only the extract of the credit agreement, and I couldn't see the signed certificates or the amount drawn.

**One file is for you only.** I added a workbook you didn't ask for, with an answer to each comment, worded so you can send it back, and the earlier-period figures behind the memo. It shows the bank base, each store's incentive shortfall and the board figures, so please don't put it in the analysts' folder. The library and the catalog are the two to share with them.

Files are in output/:
- query_library_v3/ (20 .sql files)
- query_library_v3_catalog.xlsx
- query_library_v3_memo.docx
- for_Maxine_only_comments_and_backing_figures.xlsx
