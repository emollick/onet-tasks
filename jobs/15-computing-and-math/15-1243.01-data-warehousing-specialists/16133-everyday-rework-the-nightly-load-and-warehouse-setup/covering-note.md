Deepa, the night schedule workbook and Randy's setup script are ready. Every promised time holds on a heavy night with the files as late as they've been. I estimate November at about 448 credits, against Kavita's 550. I had no Snowflake account to try the script on, so its first real run will be Randy's.

**Promised times**

San Joaquin has the earliest or joint-earliest time on every item. The tightest is their pick lists, done at 2:51 on a heavy night against 3:30.

| | Promised | Done, heavy night | Minutes to spare |
|---|---|---|---|
| Pick lists | 3:30 | 2:51 | 39 |
| Route sheets | 4:30 | 3:01 | 89 |
| Sales Daily | 5:00 | 3:09 | 111 |
| Extract files | 5:30 | 3:29 | 121 |
| Market shrink | 6:00 | 3:10 | 170 |
| 13-week trend | 7:00 | 3:33 | 207 |
| Settlement | 7:00 | 5:16 | 104 |

**What changes**
- **Night run:** it gets its own warehouse, starts at 1:35 and runs two jobs at a time.
- **Dashboards and analysts:** each gets its own smaller warehouse, so the night run can't slow customers down. Dashboard pages measured 6.8 seconds in Randy's replay, against the promised 8.
- **Weekly jobs:** the late DEX re-merge and the clean-up move to early Sunday, as Randy's list allows.

**November credits**

| | Credits |
|---|---|
| Night run | 243 |
| Dashboards | 161 |
| Yasmin and Lars | 20 |
| Old setup, Nov 1 | 20 |
| Cloud services | 4 |
| **Total** | **448** |

If every night were Monday-heavy and dashboards and analysts were a quarter busier, it would be about 520. The new operators' dashboard use is my estimate, based on operators with similar numbers of logins.

**For Randy**
- Run the script Sunday after noon and finish by 4:00 pm, so the spending limits reset on the 1st of each month.
- He needs the ACCOUNTADMIN role, and account admins need to turn on their limit emails first.
- Afterwards, sign the dashboard tool and the analysts' SQL tool out and back in.
- I recommend the optional rehearsal that evening. It costs about 7 credits on top of the estimate, and it sends Saturday's extract files to operators again.

**Questions for you**
1. Who is watching at 2 am? If the DEX load, the vends merge or the pick list job fails, someone has to step in before Eric's 4 am. For the DEX load that means by 2:18. Nothing in the current setup sends an alert. Other main-chain jobs retry once by themselves, in time if the retry works.
2. Is Kavita happy with limits that mostly warn? Only the analysts' warehouse stops at its limit. The night run and dashboards just send emails, because stopping them would break promised times. A hard stop is one added line in the script.

Files are in output/:
- night_schedule_nov2.xlsx
- new_setup_nov2.sql
