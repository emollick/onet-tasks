Susan, it doesn't all fit. I've attached the schedule workbook and a two-page memo for Friday's steering meeting. Four of the ten packages can be live before the November sales, not ten, so steering needs to hear that at 2:00.

| Release | Packages |
|---|---|
| Sunday, October 25 | Bidding engine 5, bid book, premium tiers, invoice service |
| Sunday, November 22 | Card payments, registration and ID check, Lotbridge feed |
| Sunday, January 10 | Phone app, catalogue and search, consignor statements |

**Why not all ten:** they need 750.5 tester hours by October 21, and three analysts have 401.5. Kelly's check counted 7.5 testing hours a day, but timesheets show 5.5. It also left out retesting, load tests and leave. Card payments and registration can't make October whatever the hours, because the first penetration test slot ends the day after the go/no-go.

**What it costs:**
- **Lotbridge:** we lose the $18,000 launch credit. Kelly needs to move the October slot by October 2, or the move costs $2,500.
- **Your $30,000:** $17,820 goes to one contractor and $6,500 to keep the Corvane account open to January 31. That leaves $5,680.

**What I need from you:**
1. Will you approve building 4.8.3 today? It is Matthew's patch that puts the new premium into the current system, and our only fallback for October 25. Nobody has planned it.
2. Can you sign the contractor quote by September 18? September 25 is the last date that works.
3. Can you get a ruling by October 22 on going back to the old engine if engine 5 fails its first timed sale? There is no ordinary deployment date before the November 10 evening sale, so it would have to count as an emergency under policy 7.1.

**Where the plan is weakest:**
- **No reserve early on:** every tester hour from September 14 to October 9 is assigned. I'll tell you on October 2 whether October is still on.
- **First live sale:** engine 5's first live sale is the $31.0 million evening sale on November 10.

**Assumptions to check:**
- The load test pass mark is my figure: 3,000 connections, which is the 2,600 bidders expected on November 10 plus 15%.
- Most Staging bookings still have to be requested from Timothy.
- Jorge, Frances and the vendors haven't confirmed their dates.

The rest are on the workbook's Assumptions sheet. To see any day, change the yellow cell on "Pick a date".

Files are in output/:
- Saleroom_5.0_test_schedule.xlsx
- Saleroom_5.0_steering_memo.docx
