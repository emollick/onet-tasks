# Tune the fall quarter's detection rules: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1299.06-digital-forensics-analysts/21788-everyday-tune-the-fall-quarters-detection-rules/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1299.06-digital-forensics-analysts/21788-everyday-tune-the-fall-quarters-detection-rules/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [analytics\_rules\_2026-12-14.yaml](output/analytics_rules_2026-12-14.yaml) · YAML, 27 KB
- [detection\_tuning\_workbook\_2026-09\_to\_2026-11.xlsx](output/detection_tuning_workbook_2026-09_to_2026-11.xlsx) · Excel workbook, 94 KB

## The covering note the AI wrote with it

Doris, the tuning workbook and the updated rule pack are ready. Please approve the nine changes before Earl loads the pack Monday; the Approval column on the Changes sheet is blank for you.

| | This quarter | After the changes | Target |
|---|---|---|---|
| Alerts a week | 77.8 | 18.5 | 25 or fewer |
| Triage hours a week | 10.5 | 5.4 | 6 or fewer |
| True positives, exercise included | 41 | 41 kept | none lost |
| Incidents our rules catch | 8 of 9 | 9 of 9 | |

- **Squa Pan spray:** it tried 6 to 8 accounts an hour, and our rule needed 10. Outside addresses now alert at 6. With the rule running on the hour, as it does today, the first alert would have come about 11:05 pm on November 9, nine hours before Ann found it. This adds about 11 alerts a quarter, and their triage time is estimated.
- **Canadian towers:** company phones with MFA on a registered carrier go quiet, which removes 246 alerts. Devices we don't manage still alert.
- **Core banking after hours:** this rule has run an hour off since the clocks changed on November 1. It flagged tellers closing before 7 pm and missed sessions between 5 and 6 am. Earl should check that hour back to November 1.

**Before Monday**
1. I checked the new rules against the exported alerts, not in Sentinel. Earl should run each changed query once first, and set the spray rule to start on the hour (Follow-up items 1 to 3).
2. Is 15 accounts all right as the threshold for branch addresses at the three larger members? It removes 24 password-expiry alerts, but we would miss a spray of 10 to 14 accounts from inside one of those branches. Staying at 10 still meets the targets, at 20.4 alerts and 5.7 hours a week, if the rule in item 3 goes to hunting only.
3. Is the new-domain rule (VSS-NW-003) all right as hunting only? The table above assumes it is.
   - Ann needs to check alert 24751 first. The PC from the October fake support call looked up a new domain the day before. If that was part of the attack, the rule has to keep alerting.
   - If it keeps alerting, we just miss both targets, at 25.3 alerts and 6.3 hours a week. With branches also left at 10, it is 27.2 and 6.6.
   - If Ann hasn't cleared it by Monday, Earl should set createIncident to true for that rule before he loads the pack.

**Old alerts Ann should reopen**
- **24598:** a core session at Long Lake opened at 4:50 am when the badge log shows only the cleaner.
- **24527:** a cut-off PowerShell command from the same user as the fake support call, three weeks earlier.
- **25028:** another cut-off PowerShell command at Van Buren, from a different user and PC, 20 days after that call.
- **24264, 24439, 24611, 24778 and 24935:** sign-ins from Canada at Fish River, on devices we don't manage, that no user confirmed. November's stolen session there looked the same.

**For the 17th:** the first four sheets leave out user, machine and member names, apart from a few general mentions. Keep the Follow-up sheet off the screen, because it names members and machines.

Nearly all the register entries come up for review on March 31. If that date slips, nearly 50 alerts a week come back, about 7 of them from branch addresses.

Files are in output/:
- detection_tuning_workbook_2026-09_to_2026-11.xlsx
- analytics_rules_2026-12-14.yaml
