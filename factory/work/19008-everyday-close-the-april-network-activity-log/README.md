# Close the April network activity log: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1231.00-computer-network-support-specialists/19008-everyday-close-the-april-network-activity-log/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1231.00-computer-network-support-specialists/19008-everyday-close-the-april-network-activity-log/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Network\_Activity\_Log\_2026.xlsx](output/Network_Activity_Log_2026.xlsx) · Excel workbook, 32 KB

## The covering note the AI wrote with it

Dear Ms. West,

The April Network Activity Log is complete. `Network_Activity_Log_2026.xlsx` keeps its name and layout.

- **Event Log:** 41 April entries, NAL-2026-064 to 104. Eight are marked for follow-up. One is still open: BR-AP06, the 10th floor scoping room access point, offline since April 29, replacement requested (102).
- **March entry closed:** BR-AP05, open since March (NAL-2026-063), is now closed as of April 2. That raises March's device totals; March's typed figures are unchanged.
- **Monthly Summary and Archive Register:** April is filled in on both.

**Main business-hours interruptions that could bear on remote sessions**

| Date | What happened | Entry |
|---|---|---|
| Apr 2, 14:08 | Harborline circuit down 12:32; backup circuit stayed up | 065 |
| Apr 6, 09:58 | Deposition suites' switch link dropped once, 4 seconds | None: counted as a brief drop in the Summary |
| Apr 6, 11:17–11:39 | Same link dropped five times, 3:10 in all | 069 |
| Apr 20, 08:47–09:20 | Guest Wi-Fi had no free addresses for new devices | 089 |
| Apr 21, 10:33–11:36 and 12:20 | Harborline circuit down 49:36 over three drops, then 4:34; backup circuit stayed up | 091, 092 |
| Apr 24, 11:48 | Palisade tunnel down 7:42, cause unknown | 097 |
| Apr 27, 07:53–08:03 | Deposition suites' switch crashed and restarted | 099 |
| Apr 28, 16:12–16:20 | Palisade tunnel dropped three times, 52 seconds in all | 100 |

- **The Harborline times are not times without internet.** The backup circuit (Crosstown, BR-WAN2) stayed up through both faults, and the firewall withdrew the Harborline route at each drop. A session could have been interrupted at a switchover. The logs do not record the hosted sessions themselves, so they cannot show whether any was.
- **The Palisade tunnel carries the hosted transcript repository, not the internet connection.** It runs over Harborline only, so it also went down with each Harborline drop and returned within a minute of the circuit.
- **Tunnel downtime:** The Summary shows 8:34 in business hours. NET-04 does not count the time the tunnel was down because of Harborline faults. With that included, the figure is 1:17:10.

**For Ms. Howard, before this goes to Mr. Hughes**
1. **Uncalendared change (085):** On April 17 Palisade's account, wdubois, changed our tunnel settings. Nothing on the calendar covers it. Was it authorized? April's three unexplained tunnel outages (088, 097, 100) all came after it. That is not proof: similar outages occurred from January to March, and our own firewall upgrade was on April 18. Palisade should still be asked.
2. **Switch crash (099):** The deposition suites' switch, BR-SW02, restarted on a critical software exception and saved a crash file. The calendar shows no follow-up. Has the file gone to Cisco, and is 17.12.05, which all three switches have run since April 3, safe to keep? The logs do not show that the upgrade caused the crash.
3. **Lease time (090):** The April 20 guest Wi-Fi change also cut the lease time from 24 hours to 4. The calendar does not mention this.
4. **Unexplained outages (073, 088, 097, 100, 104):** I had no Crosstown or Palisade service history. Their records may supply causes.
5. **Closed months, left as they were:**
   - The March register ends the monitor export at 15:59 on March 30, but BR-AP05 went down at 16:42 that day.
   - The source line numbers for NAL-2026-007 and 008 run in reverse order.

**Judgments I made**
- BR-SW03's outage on April 25 is listed under the building power shutdown (098), not as its own entry.
- The April 19 tunnel outage (088) happened while the log server was off. Its times come from the monitor and are accurate only to a minute or two.
- Entries carry Ms. Fox's initials and a closing date of May 4. If she signs off on another day, please change cell E48 on the Monthly Summary and L17:L20 on the Archive Register.
