Wei,

The turnover upgrade is ready for Thursday. I ran it on copies of Monday's database, and yesterday's report reproduces except for Doris's five open jobs coming out of the repairs.

**Comparison with yesterday's report**

| | Went out | Upgraded |
|---|---|---|
| Open repairs | 56 | 51 |
| Over 30 days | 5 | 4 |
| Repairs past due | 17 | 14 |
| Avg age, open repairs | 12.3 | 11.5 |
| Open total | 61 | 56 |

- **What moved:** the five jobs are WOs 49378, 49714, 49730, 49766 and 49777. They touch only STN, EDG, BRD, GER and AUD.
- **What didn't:** Open PM, the PM tab and Closed Last 7 Days are identical.
- **What's new:** Summary has the extra column Jack asked for (14 apartments in turnover), and there is a Turnovers tab.

**What the upgrade does**
- It loads all 37 tracker rows: 14 open and 23 finished.
- It switches over 43 of Doris's repairs. Only their type and turnover link change.
- It adds 214 work orders for steps she never keyed in.
- If anything looks wrong, it says what and leaves the database untouched. I fed it bad tracker rows and a locked database, and nothing changed either time.

**Before Thursday night**
1. **The tracker will be three days old.** Best fix: have Doris bring it up to date Thursday afternoon, since the script reads whatever is in the file. Otherwise she closes those steps Friday with the real dates, and you rerun `nightly.py` by hand until she's caught up.
2. **Turnover jobs she keys as repairs this week:** the script switches these over if the apartment has an open turnover on the tracker. Any it can't match print as "NOT SWITCHED", and the README has the fix.
3. **Kai's existing screens:** turnover work orders will show on the Open screen as type TRN. The README lists what he should check.

Install the new scripts along with the upgrade; the steps are in the README. I tested on Python 3.11, but not on CHHS-APP02 itself.

**What I assumed**
- **Due dates on the switched jobs:** Doris said to leave their dates alone, so they keep the old 10-day due dates. AUD 308 paint therefore shows due 1/16, where her 3-workday rule would make it 1/9 and past due.
- **Cancelled final inspection:** this counts as done, like any other step, so it marks the apartment ready. I suggested Kai not offer Cancel on that step. Please check with Doris.
- **README and script change notes:** they carry the initials SR, dated 1/13.

Files are in output/:
- upgrade_turnovers.py
- nightly.py
- monday_report.py
- README.txt
- WOTS_Monday_2026-01-12_upgraded.xlsx
