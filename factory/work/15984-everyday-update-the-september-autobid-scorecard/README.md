# Update the September AutoBid scorecard: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/15984-everyday-update-the-september-autobid-scorecard/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/13-business-and-finance/13-2099.01-financial-quantitative-analysts/15984-everyday-update-the-september-autobid-scorecard/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [AutoBid\_Scorecard\_2026.xlsx](output/AutoBid_Scorecard_2026.xlsx) · Excel workbook, 150 KB

## The covering note the AI wrote with it

Good morning Elizabeth,

The 2026 workbook is updated for September. Four lines are outside their limits, and each has a row in Exceptions.

| Line | September | Status | Main driver | Owner |
|---|---|---|---|---|
| 2 Response rate | 91.5% | Amber | 127 TBX price rejects; 94.7% without them | Justin Begay |
| 4 Venue reject rate | 3.9% | **Red** | The same 127 rejects, out of 152 | Justin Begay |
| 9 Response time, 95th pct | 40.0 s | Amber | Evaluation service slow Sept 22 to 24; 15.0 s outside that window | Sean Tran |
| 10 Availability | 99.02% | Amber | 295 venue-minutes lost, 156 of them in the Sept 10 engine stop | Sean Tran |

The 5-day mark-out is +0.96 points. About two-thirds of it (0.66) was there when we bid, because we buy below the evaluation. The other 0.30 is the change in evaluations since, so please don't read it all as price gain.

**Worth raising before Wednesday**
- **Items not picked up after outages:** Of the 41 items missed while we were down, 19 ($775,000 par) were still open when the system came back, and none was bid. Part of the cause is in the bid log: on Sept 17 MXA resent nine missed items and AutoBid dropped them as duplicates, though we had never bid them. Three ($310,000) still had about 14 to 25 minutes left. Could Sean check whether resends of items we never bid should go through?
- **Outages with no follow-up:** Sean's log has none for those missed items, the slow Sept 17 restart (62 extra venue-minutes), the Sept 3 TBX certificate or the Sept 25 DLK drop. The line 10 row in Exceptions says so, with owners to be agreed.
- **Memory stops:** Sept 10 was the second in about two weeks, after Aug 26. Memory was added Sept 12, but the log gives no root cause.
- **A question for Justin:** TBX rejected nearly every AUTO bid for two and a half days before the fix. The price format table should prevent a repeat, but nothing listed would flag one. Should there be a same-day alert on venue rejects? I have not entered this as an action.
- **Late trade reports:** Line 12 is green at 98.6%, but that tests our 5-minute house standard. Four trades took more than 15 minutes, the general TRACE and MSRB reporting limit, so I suggest Compliance checks all four:

| Trade | Type | Executed (ET) | Time to report | What the log shows |
|---|---|---|---|---|
| SR26-04339 | Municipal | Sept 8, 12:48 | 18 min | Nothing that day |
| SR26-04401 | Municipal | Sept 10, 12:13 | 55 min | Engine stop; reports queued until it was back |
| SR26-04488 | Corporate | Sept 17, 11:05 | 30 min | Engine restart; reported 5 min after it ended |
| SR26-04584 | Corporate | Sept 23, 14:23 | 23 min | Slow evaluation service, which the log does not link to trade reporting |

**Choices I made**
- **August row:** I closed it as of October 7, the date of Sean's "can close" note. The alert itself went live September 9; change the date if you prefer that one.
- **Line 2 owner:** I put Justin, since the TBX rejects drove it. Sean has the outage and evaluation service pieces.
- **September links:** September cells now link to the new "Sep-26 workings" tab instead of being typed in, so please keep that tab. I updated the Scorecard footnote to match. Statuses in Exceptions are typed, so they stay put when the status column moves to October. January to August figures are unchanged.

The workings tab gives the source and filter for each figure and lists all 508 trades. The two response-time lines and the bid log counts are entered as values, so Katherine will need the bid log to recheck those.

The file is `AutoBid_Scorecard_2026.xlsx`.
