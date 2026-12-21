# Forecast downstate concrete sand supply and depletion: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-3011.00-economists/7543-everyday-forecast-downstate-concrete-sand-supply-and/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-3011.00-economists/7543-everyday-forecast-downstate-concrete-sand-supply-and/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Concrete\_Sand\_Outlook\_No12\_July2026.docx](output/Concrete_Sand_Outlook_No12_July2026.docx) · Word document, 153 KB
- [Sand\_Forecast\_Workbook\_No12\_CONFIDENTIAL.xlsx](output/Sand_Forecast_Workbook_No12_CONFIDENTIAL.xlsx) · Excel workbook, 603 KB

## The covering note the AI wrote with it

Anna,

The Outlook (three pages) and the forecast workbook are finished. I can't send email from here, so both are in the output folder. One decision is needed from you before the Outlook goes to members.

**The first short year has moved from 2037 to 2034.** The base case is 450 thousand short tons short in 2034 and 3,210 short in 2040. The first short year is 2033 in the tight case and 2039 in the easy case.

**For Jack**
- **Consumption:** 2025 came in at 5,310 thousand short tons, against our forecast of 5,170. The higher forecast alone moves the first short year to 2036.
- **New closing date:** the February stipulation on LI-05 takes it the other two years, to 2034. On its own, at No. 11's consumption, it moves the year the full three, from 2037 to 2034.
- **New permit:** the one issued in November trims later shortfalls but doesn't change the first short year.
- **The 2037 split depends on what is counted first.** The shortfall that year is up 860. The total and the 2034 date are the same either way. The Outlook counts consumption first and says so.

| Counted first | From consumption, net of the new survey | From the closing date, net of the new permit |
|---|---|---|
| Consumption (as in the Outlook) | 340 | 520 |
| Site changes | 150 | 710 |

- **Don't break the 520 into closing date and permit:** the closing date's share is exactly LI-05's annual cap.

**Please decide: can the Outlook print regional figures that come down to one site?**

Section 7.1 points both ways. It says the Outlook must not "give a site's tonnage, reserve or closing date." It also allows regional figures where a region has "three or more reporting companies in the base year," and all of ours do. These are the figures affected:

| | Figure (thousand short tons) | Site |
|---|---|---|
| Table 1, Long Island, 2034–2036 | 400, 400, 280 | LI-06; 400 is its permit cap |
| Table 1, New Jersey, 2039–2040 | 720, 720 | NJ-03 |
| Table 2, Long Island, 2035 | 280 | LI-06 |
| Table 2, Hudson Valley, 2040 | 3,630 | HV-04 |
| Table 2, New Jersey, 2040 | 9,450 | NJ-03 |

The figures show the same values. Figure 2 also shows single-site reserves for Long Island in 2033–2034 and New Jersey in 2039.

The sand stranded at LI-05 can also be worked out. Long Island's 11,700 in 2030, less 4,970 delivered in 2031–2035, less the 280 left, is 6,450. The same sum on No. 11 gives 1,560 for the older closure. That leaves about 4,900, and the actual figure is 5,060. I left the three-site stranded total (8,000) out of the text, but that doesn't hide LI-05.

- **Option 1, as issued:** keep No. 11's layout, which section 7.2 and your memo call for. No. 11 printed the same kind of figure, such as New Jersey's 720 and 11,730 in 2039.
- **Option 2, safer:** use the tables, notes and charts on the workbook's `Published_Alt` sheet. They combine Long Island, Hudson Valley and New Jersey from 2034, and show Figure 2 at five-year points. The charts need this because the 2031 drop gives LI-05 away even with regions combined. No text changes. Members could still work out a ceiling of about 6,000 for LI-05, but not a close estimate.

The Outlook follows option 1 unless you choose otherwise. If you read the first rule in 7.1 as the stricter one, use option 2.

**Checks**
- **Figures:** every figure in the text and tables matches the workbook.
- **Model:** given No. 11's published consumption, the supply model reproduces the rest of its Table 1 to within about 11 thousand short tons, with the same first short year. I couldn't rerun No. 11's consumption forecast, because the June 2025 Corlears release isn't in the files.
- **What-ifs:** I changed closing dates and permits in the workbook, and the results matched a separate calculation each time.

**For Ryan:** closing dates are in `In_EndDates` and permits are in `In_Permits`. `Text_Check` flags any figure in the issued text that no longer matches after a change.

**My assumptions**
- I kept No. 11's log-log equations, and "Method in brief" says so.
- I read the pending berth permit's 900 thousand metric tonnes as a new total limit, not an addition. It affects only the easy case.

The workbook holds company data and licensed Corlears data, so it should stay in the office. This note names sites, so please don't forward it.

Files are in /work/output:
- Concrete_Sand_Outlook_No12_July2026.docx
- Sand_Forecast_Workbook_No12_CONFIDENTIAL.xlsx
