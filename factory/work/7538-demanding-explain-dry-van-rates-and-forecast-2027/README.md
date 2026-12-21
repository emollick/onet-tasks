# Explain dry van rates and forecast 2027: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/19-science/19-3011.00-economists/7538-demanding-explain-dry-van-rates-and-forecast-2027/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/19-science/19-3011.00-economists/7538-demanding-explain-dry-van-rates-and-forecast-2027/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [dryvan\_2027\_forecast\_report.docx](output/dryvan_2027_forecast_report.docx) · Word document, 319 KB
- [dryvan\_2027\_forecast\_workbook.xlsx](output/dryvan_2027_forecast_workbook.xlsx) · Excel workbook, 4.4 MB

## The covering note the AI wrote with it

Judith, the report (six pages) and the workbook are ready for the 20th. Gerald's reading does not hold, and 2027 should come in near **$20.1 million** if volumes follow plan NP-27.2, with an 80 percent range of $19.0 to $22.0 million. I estimate 2026 at $15.0 million. The range does not cover volume: if the new club-store freight started one quarter late, the 2027 total would be about $1.1 million lower.

**1. Why cost per mile moved.** The dashboard rose 41.29 cents. With every invoice in, I estimate the rise at 51.25 cents. Late invoices account for the difference:

| Cause | Cents per mile |
|---|---|
| Etna's shorter hauls | +9.08 |
| Contract rates repriced in 2026 | +6.84 |
| Spot price, fuel removed | +10.97 |
| More loads on spot | +11.17 |
| Fuel inside spot invoices | +12.66 |
| Other lane mix | +0.53 |
| Broker invoices not yet approved (estimate) | −9.96 |

- **Carriers:** On lanes we ran in both quarters, our contract rates rose 4.0 percent, against 9.6 percent for Lakeshore. Across all lanes the average contract rate rose 10 percent, mainly because Etna's hauls are shorter.
- **Spot share:** I estimate that about 34 percent of September loads went to spot, not 9, with an 80 percent range of 30 to 37. Most of September's broker invoices had not cleared when the data was pulled. With them in, I estimate Q3 at about $2.44 a mile, not $2.34. Both should be quoted as estimates until the invoices arrive.

**2. The market, fuel excluded.**

| | Q3 2026 | 2027 average | 80 percent range |
|---|---|---|---|
| Spot, per mile | $2.21 | $2.40 | $2.17 to $2.65 |
| Contract, per mile | $1.99 | $2.31 | $2.24 to $2.39 |

I tested the method on every October since 2018.
- **Spot:** It missed next-year spot, fuel included, by 6 percent on average, against 18 for Christopher's. With fuel excluded it missed by 7 percent. It missed the 2021 surge badly.
- **Contract:** The equation behind the 2027 forecast can be tested only from October 2022, because it needs a Lakeshore series that starts in 2021. Over those four years it missed by 1.4 percent, against 3.1 for Christopher's, and was closer in two of the four. The 2018 to 2021 tests use a simpler equation. Over all eight years the miss is 2.1 percent, against 4.1.

**3. The program.** Of the $5.0 million rise from 2026, about $3.0 million is new club-store freight from April, valued at 2026 prices, and $2.2 million is higher contract rates. Smaller items take off $0.2 million. At 2027 prices the new freight costs about $3.4 million. About $0.5 million of the contract rate increase is on the club-store lanes.

Core-lane contracts still carry November 2024 prices and reset on 1 January, about 28 percent higher on my forecast. The spot share then falls from 39 percent this quarter to 19 percent for 2027.

Cost per mile looks flat through 2027, at $2.54 to $2.59, but our rates are still rising. From April the longer club-store hauls hide it. On today's lane mix, cost per mile rises about 14 cents, from $2.55 this quarter to $2.70 in Q4 2027.

Gerald's method gives $18.4 million. That is $1.0 million above my linehaul figure, but $1.7 million below the full cost, because it leaves out $2.7 million of fuel surcharge.

**Points you may be asked about**
- **Kestrel:** I used the October baseline unchanged. Its demand forecast has run too high in 7 of the last 8 years. If that repeats, 2027 comes to $19.7 million, with a range of $18.7 to $21.3 million. The $19.0 to $22.0 million range does not correct for it. The report shows both.
- **Fuel:** Linehaul is on the dashboard's basis, which counts the fuel inside spot invoices. Broker invoices do not show that fuel, so I estimated it at our contract surcharge for the same month and miles. The program table also shows linehaul with all fuel removed. The total is the same either way.
- **Assumptions:** Six new Joliet lanes have no price history. I priced five from mileage and the Terre Haute lane to the same market. San Antonio is priced from mileage alone. It is $1.8 million of the 2027 total and longer than any lane we have a contract price for. Priced like Joliet to Dallas it would cost about $0.2 million less, and like Joliet to Denver about $0.2 million more. Terre Haute core lanes, whose contracts end 31 December, are priced at the January reset until the dock closes.
- **Etna:** The savings shown leave out restocking costs, which run through cost center 7140 and are not in the data.

Lisa can start at the `Report_Figures` sheet, which links the figures quoted in the text to their source cells. The spot share estimate, the rerun past forecasts and the simulated ranges came from Python. Their output and code are in the workbook, and the code runs in the order listed from the files you sent. Those cells will not update if inputs change.

Files are in output/:
- dryvan_2027_forecast_report.docx
- dryvan_2027_forecast_workbook.xlsx
