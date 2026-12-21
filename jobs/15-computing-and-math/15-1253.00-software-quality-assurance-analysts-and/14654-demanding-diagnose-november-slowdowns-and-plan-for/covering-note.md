Cynthia, I've done the memo (four pages) and the workbook.

**Please don't leave these until Wednesday.** On the customers' forecasts, SlotBoard goes slow again tomorrow, Tuesday, at about 2:30 pm. Four small jobs today prevent it, and none takes the site down:
1. **Benjamin:** switch the database server to "unlimited" CPU credits in the AWS console. This isn't on the Fix list. It needs no restart and should cost under $10 for the rest of December.
2. **Jerry, then Amber:** Jerry calls Olga, then Amber sets the display boards to 30 seconds. That is what Tradeport's contract promises; going back to 60 would break it.
3. **Benjamin:** turn the "site down" and "memory" alerts back on. Every alert since November 18 has been muted.
4. **Jerry:** don't send the dashboard. It is green because it doesn't measure what customers experienced.

**Your four questions**
1. **November:** we missed both commitments for all four customers and owe **$3,040**.

| Customer | We owe |
|---|---|
| Tradeport | $1,080.00 |
| Halcyon | $962.50 |
| Dogwood | $675.00 |
| Camp Creek | $322.50 |

   December already stands at about $2,115, even if it is never slow again.

2. **Cause:** on November 3 the display boards went from a 60 to a 15 second refresh. That pushed the database past what Amazon lets that type of server use all day.
   - Andre is wrong that 4.18 made it slow, and Benjamin is wrong about workers and web-1.
   - The crash on the 30th is a separate fault: a memory leak that arrived with 4.18. Left alone, it will crash again during the freeze.
3. **Week of the 21st:** as we are, no. With four fixes, yes, with about 14% to spare in the busiest hour. They fit the hours and the $50. Who does what, and when, is in section 3 of the memo.
4. **Alerts:** six rules replace the seven. In November they would have sent 11 pages and 5 messages. Of the 76 old alerts, only 38 reached Benjamin's phone.

**What to know before Wednesday**
- I can't see the AWS console, so the cause is calculated from our own logs. It matches all 12 slow periods to within five minutes. Ask Benjamin to bring the "CPU credit balance" graph for November 13. If it isn't at zero from about 10:25 am to 6:30 pm, I'm wrong.
- Amazon's limits and prices are from memory, and Benjamin's hours for the jobs not on the Fix list are my estimates. He should confirm both.
- I'd like you to agree a reserve in advance: a larger database server at $79 a month, over the $50 limit, used only if the forecast grows.

Files are in output/:
- SlotBoard_memo.docx
- SlotBoard_November_workbook.xlsx
