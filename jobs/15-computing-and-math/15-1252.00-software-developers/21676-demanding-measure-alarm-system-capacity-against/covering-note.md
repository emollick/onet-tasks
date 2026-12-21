Lorraine,

The memo to Glenda (three pages), the database and the code are done. **We can't say yes to Schedule B as we're set up now, and we can't take any of the 398 Harpers Ford farms while meeting every line.**

| Line | Today, our 604 farms | With all of Harpers Ford on |
|---|---|---|
| B-1 First ring | No: 94.3% in August, needs 95% | No: 84% in a month like August |
| B-2 Person reached | Yes: lowest month 90.7% | No: 2 of 14 months fall under 90% |
| B-3 Storms | No: 85.3% first ring on August 27 | No: 27% first ring in the design event |
| B-4 Lost messages | Yes: 0.75 in 1,000 | No: about 2.0 in 1,000 |
| B-5 Lost house | Yes: 20.4 minutes, from the settings | No: 50.4 minutes at their cellular farms |
| B-6 Records | No: 400 days | No: 400 days |

- **Main limit:** our trunk carries 24 calls at once, though the dispatcher is set for 48. In the design event our own farms already need 33 lines, and all of Harpers Ford would need 63.
- **What we could take:** the 75 wired farms, with 49 lines, 24-month records and a backup person on each farm's call list. All 398 would also need 63 lines, faster cellular check-ins and fewer lost cellular messages.

**Jessica's two points don't hold up:**
- **September test:** it rang office extensions and never used the trunk.
- **August 27:** the carrier refused 362 of our calls, and 24 farms waited more than 3 minutes for a first ring.

**Before Friday:**
1. Have someone raise the record-keeping setting now. The system deletes another day of records every night at 3:15.
2. Unplug one house and time the call. The B-5 "yes" comes from the settings, and 13 months of records show no call for a lost house.
3. Ask Oscar about 23 farms on his list that we already serve. He shows 107 houses there and we have 55.

The design-event figures and line counts come from a model built on our own call records. Played back against August 27, it came close: 407 refused calls against the real 362, and 20 late farms against 24. Treat 49 and 63 as minimums.

The memo is dated October 15 from Omar. I didn't have Glenda's last name, so please add it. The last section is marked for us only, so it shouldn't go to Oscar.

To rebuild everything, run `python3 run.py` in the `code` folder. It takes about a minute, and the README covers loading the next customer.

Files are in `/work/output/`:
- Harpers_Ford_Schedule_B_memo.docx
- capability.sqlite
- memo_numbers.csv
- code/
