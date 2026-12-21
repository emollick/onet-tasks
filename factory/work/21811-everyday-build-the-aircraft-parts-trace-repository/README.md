# Build the aircraft parts trace repository: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1299.07-blockchain-engineers/21811-everyday-build-the-aircraft-parts-trace-repository/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1299.07-blockchain-engineers/21811-everyday-build-the-aircraft-parts-trace-repository/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [parts\_trace.zip](output/parts_trace.zip) · ZIP archive, 588 KB

## The covering note the AI wrote with it

Sergio,

The build is done: `parts_trace.zip` has `schema.sql`, `load.py`, `trace.db` and Jack's one-page `README.md`. The database is loaded with everything you attached: 254 parts on chain, 172 of them ours.

I recalculated the exceptions list and the other four required views separately from the source files, and they matched. I also tried 42 bad drops against a mock December 16 drop: files cut mid-row and at a row end, a missing pull, a mistyped wallet. Each one stopped the load and left the old database unchanged. I tested on Linux with Python 3.11 to 3.13, not on Jack's server.

**Exceptions as of December 9: 44**

| Code | Rows | What stands out |
|---|---|---|
| NOT_REGISTERED | 9 | Two look like keying errors; see below. |
| OWNER_MISMATCH | 5 | Four are parts we bought whose seller never moved title, one (SL103335) received back in April. The fifth, SL103418, is still RESERVED, but title went to High Plains on November 24. |
| TRANSFER_PENDING | 6 | Four shipped December 8–9. SL103386 (October 30) and SL103419 (November 17) are overdue; title normally moves within four days. |
| SCRAP_NOT_POSTED | 2 | SL103298 and SL103546. |
| NO_STOCK_LINE | 3 | Two are the other half of those keying errors. |
| NO_RELEASE_CERT | 6 | For five, the cert is in our files but was never anchored. For SL103344 I found none anywhere. |
| HASH_NOT_IN_INDEX | 13 | For eight, the PDF we hold under that number was scanned after anchoring and is not the file on chain. The other five are other members' documents we never filed. |

**For Emma and Mason**
- **Serials:** SL103162 is keyed 04176, but our token says 04716. SL103176 is keyed 09484, but our token says 09844. I left both unmatched; someone should read the data plates.
- **Wallets:** three parts we sold are now held by two addresses not on Mason's list. `part_current` shows them.

**Before Thursday the 17th:** Jack needs to run the December 16 drop that night. Emma will then be working that list, not this one. If no new files have arrived, the load still finishes, but it warns "No new drop" and shows the old date. The `drop_date` column in `exceptions` tells Emma which night her list is from.

**My choices**
- The load stops if the chain, ERP and scan files carry different dates.
- It stops if any ERP line or scan loaded last time is missing, or if one of our wallets drops off the list. The ERP export still carries lines sold in 2024, so I assumed neither system removes old rows. If one does, Jack can override the stop for that run.
- It also stops if another file mentions a stock line or document numbered past the end of an export. **One gap remains:** if a cut takes only that week's new rows and no other file mentions them, the load can't tell. It prints the last stock line and scan number so Jack can compare them with the source.
- I read scan times as Phoenix time.
- I added four views to answer Emma's section 6 questions.

**Before auditors get access in the spring:** unit cost is not in the database, but every customer's names and sales order numbers are. Decide then what each auditor may see.
