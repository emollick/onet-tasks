Kimberly,

The memo (two pages), the database and the script are ready. The script reads only the database and agrees with the memo on all 79 figures it checks.

**What the memo tells the committee**
- **Today:** production meets one of the nine requirements (CAP-06, order within a feeder) and misses six. CAP-04 (last gasp) and CAP-09 (lookup errors) are not shown.
- **Storm size:** we can carry about 23 percent of the design storm today. With the purchases it is about 109 percent, and the database gives out first.
- **Buy:** options B, C, D, F and H for $216,000, all live by January 4. No other combination on Terry's list fits the money and the date and meets CAP-01, 02, 03, 06, 07 and 08.
- **Afterward:** those six are met by calculation, not by test. CAP-04 and CAP-09 stay not shown until a retest, and CAP-05 (no lost reports) stays not met.

**Before the 22nd**
1. **This contradicts Piotr's July summary, which found all nine met.** The memo says why in one paragraph. He should hear it from us before the committee does.
2. **Terry needs to price two things that aren't on his list.** One is the fix for CAP-05, because the July run lost 12 reports when a server was shut off. The other is a full retest. I don't know whether the remaining $34,000 covers both.
3. **Terry should confirm the gateway limit.** I assumed 12 reports a second covers all four gateways together. If it is 12 each, CAP-01 is already met and option H isn't needed. The 23 and 109 percent don't change.

**Judgment calls you may be asked about**
- **CAP-07 (processor load):** I called it not met because the database would reach 76 percent if tickets kept up. As set up today it would sit at about 66 percent, but only because tickets fall behind.
- **CAP-04:** it passed easily when last gasp ran alone, and I expect it to pass. It has never been tested at full rate with the other traffic running.
- **The 109 percent is a thin margin.** It relies on two measurements I couldn't check: crew dispatch's database load from the June drill, and Deepa's figure for option F.

The other assumptions are at the end of the memo. For Keith: the script needs Python 3.8 or later and nothing else, and runs in under a minute with the database in the same folder.

Files are in output/:
- OIP_storm_readiness_memo.docx
- oip_capacity.db
- oip_memo_numbers.py
