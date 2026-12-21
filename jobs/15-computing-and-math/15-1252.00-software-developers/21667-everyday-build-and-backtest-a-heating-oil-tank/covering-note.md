Carol, the PR is ready: `DISP-412.zip` has the six files on Rachel's list. The before and after for Lawrence is at the top of `PR.md`.

| 2025-26 replay | Current | New |
|---|---:|---:|
| Stops | 1,053 | 817 (22% fewer) |
| Run-outs | 1 | 2 |
| Forecast error | 16.6% | 7.4% |

These are modeled results on the same 1,040 fills. The new forecast meets Rachel's targets of 10% error and 5 run-outs per 1,000 fills. I set it up on the two earlier seasons only, as her note asks.

**One decision for Lawrence: how low should tanks go before we deliver?** I set it at 26% left, down from 40% today. That works if trucks run about as close to the due day as they did last season. If being a driver short means every truck runs 5 days late, run-outs go to 9. Delivering at 30% saves 190 stops instead of 236, and has only 2 run-outs even when trucks are that late. It is one number to change.

**These tanks shouldn't wait for the merge:**
- **T2050:** it is due now by the new forecast, but the board says November 3.
- **T1232:** it has run dry seven times since 2022. The board has it on December 1, and the new forecast expects it to be empty around November 27.
- **Nine others:** these also come due sooner than the board says. In `due_list.csv`, they are the rows where the new date is earlier than the current one.

**Before you merge:**
- **Nothing switches on merge.** I didn't have `nightly_dispatch`, so I haven't run the new module inside it. To switch over, it has to import `estimate` from `tank_forecast`.
- **Python version:** all 33 tests pass on Python 3.13. On 3.11, the version Rachel's note specifies, I could only check that the code compiles, so please run the tests there once.
- **K of 7.0:** the office seems to type 7.0 when it doesn't know a tank's K. 49 tanks have it, and 15 of our 16 real run-outs were on them. The new forecast treats 7.0 as unknown.

The `DISP-412` folder next to the zip holds the same files, unzipped.
