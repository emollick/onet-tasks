The seed lab results are loaded in obs_wh, with the script and the updated data dictionary. Every one of Keith's control totals agrees. A second run on the same files changes no data. I also ran a mock December file with pending tests finished, one test newly voided, and new codes, and it loaded correctly.

**What's in the warehouse**

| Object | One row per | Rows |
|---|---|---|
| `fact_seed_test_replicate` | rep of a count test | 10,518 |
| `fact_seed_purity_test` | purity test | 549 |
| `vw_seed_test` (Raul's view) | count test | 2,560 |
| `vw_lot_on_hand_germination` (Shirley's view) | lot on hand at October 31 | 380 |

There are also four small dimensions (sample, test type, treatment, analyst) and a reporting view for each fact. Lots, varieties, facilities and dates use the existing tables. The only change to those is nine added lots, covered below.

**Before you use it**
- **Filter on `is_reportable = 1`:** The facts and `vw_seed_test` hold 59 void tests and 107 tests replaced by a retest, all flagged. Shirley's view already leaves them out.
- **Rep spread:** Sweet corn germ went from 8 x 50 to 4 x 100 in September 2024. The average spread on reportable tests is 9.5 points before and 5.2 after. Much of that comes from the rep size and number, so don't model it as a change in the seed.
- **Tetrazolium (TZ):** "Normal" means viable seeds for this test, so filter by test code before averaging.
- **Treatment:** Samples from before January 16, 2024 show Unknown, not Untreated, because the old system didn't record it.

**Shirley's view**
- Seven lots (106,388 lb) have a blank germ. All seven have a germ test pending.
- For 16 lots, the latest germ was read after October 31.

**Needs follow-up**
- **Lots missing from the lot master:** Nine lots with lab results weren't in it, so I added them as inferred, per Julia's standards. Three are new November blends. Six are stock lots tested between March 2024 and March 2026 that never reached it: S240004, S240006, S250009, S250011, S250012 and S260007. Someone should check those with ERP.
- **Pending lot:** N260247 will be added once its test is read.

**Running it**
- Put the script, `obs_wh.db`, the four extracts and the layout workbook in one folder. In December, change the four file names at the top.
- If Keith updates the Control totals sheet, the script checks against it. If not, it still runs and says so in the log.
- It stops and changes nothing if a file breaks the layout, or if rows already loaded are missing from it.

**Dates and name to check:** My computer's clock reads December 11, so the load log in this copy does too; your own run will stamp the right time. I dated the dictionary entries November 9 under Malia's name; change them if the release date differs.

Files are in /work/output:
- obs_wh.db
- load_seed_lab.py
- wh_data_dictionary.xlsx
