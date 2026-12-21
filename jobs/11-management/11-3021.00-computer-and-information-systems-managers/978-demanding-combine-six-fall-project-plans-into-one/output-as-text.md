# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fall\_2026\_Coordinated\_Plan.xlsx

[Open the file](output/Fall_2026_Coordinated_Plan.xlsx) · Excel workbook, 83 KB

**Sheet: Read first**

| Six fall projects: one coordinated plan |   |   |   |
|---|---|---|---|
| Prepared for Margaret Novak, September 18, 2026. Draft for approval. Nothing has been sent to any vendor. |   |   |   |
| When each system goes live |   |   |   |
| System | Current plan | New plan | In one line |
| Network, HQ | Sep 26 to 27 | Sep 26 to 27 | No change. |
| Network, resorts | Tanner Oct 1, Packsaddle Oct 8, Alder Oct 22 | Alder Oct 1, Packsaddle Oct 16, Tanner Oct 22 | Alder goes first: gates need it, and snow can close the upper road from Oct 12. |
| Data center | Nov 7 to 8 | Oct 17 to 18 | Three weeks earlier, before anything new depends on it. |
| Sign-on | Oct 24 to 25 | Oct 24 to 25 | No change. Insurance renews Nov 1. |
| Gates and ticketing | Oct 24 to 25 | Oct 31 to Nov 1 | One week later. Current guests only; older records in January. |
| Registers | Oct 31 to Nov 1 | Nov 7 to 8 | One week later. First to give way if anything before it slips. |
| Payroll and HR | Nov 2 | Jan 11, 2027 | Nov 2 falls before the second test payroll is done. This is the first date after the freeze. |
| Opening day | Nov 20 (Tanner Dec 4) | Nov 20 (Tanner Dec 4) | No change. |
| Two answers you asked for |   |   |   |
| Should the data center move slide? No, it should go earlier. The servers that move run ticketing, registers and the web store, so guests would notice. Past Nov 7 the freeze pushes it to January, which costs \$74,175 at the old site and takes ticketing down for a ski-season Sunday. It also would not … |   |   |   |
| Can payroll keep Nov 2? No. The plan promises two test payrolls, but the second is not finished until Nov 4. Going live on one test would mean the first real payday is opening day, for about 2,560 people, with seasonal pay never tested. See Options and cost. |   |   |   |
| What needs your OK before the committee meets |   |   |   |
| 1. Monday Sep 21: Paul and Matthew stop payroll work and start on the backup check and new-hire feed instead. This can be undone if the committee says no. |   |   |   |
| 2. Tuesday Sep 22: permission to move the card assessor. The last free day is Wednesday Sep 23. |   |   |   |
| What I assumed |   |   |   |
| • Trial 2's speed holds for the real conversion. The rehearsal will check it. |   |   |   |
| • Days for tasks I added come from the interface register where it has them. Where I estimated, the Tasks tab says so (2.25 days for Paul, 1.5 for Matthew, 0.5 for Minh, 1 for the technicians). |   |   |   |
| • Re-pointing the PayTrak pass and cashier files takes one day each, the same as building the Halcyon versions. Their days were counted twice in the current plans (gates and registers, and again in payroll). |   |   |   |
| • The movers are still free Oct 17 and will take four more small servers at the same fee. They were free as of Sep 8. |   |   |   |
| • Halcyon, Liftline and Canyon Rim have people free on the new dates. Nobody has asked them. |   |   |   |
| • Columbus Day, Veterans Day and MLK Day are working days for us, as the availability file implies. Thanksgiving Thursday and Friday are not. |   |   |   |
| • Gary's carrier date, Oct 6, holds. It is the biggest open question in the plan. |   |   |   |
| What is in this workbook |   |   |   |
| Tasks | Every unfinished task, with current and new dates and reasons, plus added tasks |   |   |
| Weekends | Calendar of cutovers, who works, go/no-go dates and fallbacks |   |   |
| Links | What each project needs from the others, before and after |   |   |
| Load | Week-by-week load for the team, against the plans as written |   |   |
| Owner changes | What each owner does differently, in order |   |   |
| Notices to send | Vendor notices and change board requests, with last dates |   |   |
| Options and cost | New money, and the options tested |   |   |
| Ticketing weekend | Why the guest file is split |   |   |
| Server changes | What moves, what stays, what changed |   |   |
| Load detail; Load, current plans | The figures behind the Load tab |   |   |

**Sheet: Tasks**

| Every unfinished task: current dates, new dates and why |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 109 unfinished tasks from the six plans and 17 added. IDs are the plan's own ID with a project prefix (GT gates and ticketing, NW network, DC data center, RG registers, PY payroll, SO sign-on; "A" means added). Yellow = changed, green = added. \[n\] = days of work for that person. "Must finish first" … |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Project | Task | Done | Current start | Current finish | New start | New finish | Finish moves (days) | Status | Why it differs, or what to watch | People \[work days\] | Must finish first |
| GT-9 | Gates and ticketing | Configure passes, products and blackout dates | 0.75 | 2026-08-04 | 2026-09-24 | 2026-08-04 | 2026-09-24 | 0 | Same dates | No change. | Liftline; Keoni Hart |   |
| GT-12 | Gates and ticketing | Correct conversion defects from trial 2 | 0 | 2026-09-21 | 2026-09-25 | 2026-09-21 | 2026-09-25 | 0 | Same dates | No change. | Paul Mendoza\[2\] |   |
| GT-13 | Gates and ticketing | Build Liftline 7 production database on SQLPRD02 | 0 | 2026-09-28 | 2026-10-02 | 2026-09-28 | 2026-10-02 | 0 | Same dates | Dates stay. Paul has room once payroll conversion moves out of these two weeks. The database is built at Redwood Road and moves, still empty, on Oct 17. | Paul Mendoza\[2.5\] | GT-12 |
| GT-14 | Gates and ticketing | Load production configuration | 0 | 2026-10-05 | 2026-10-07 | 2026-10-05 | 2026-10-07 | 0 | Same dates | No change. | Liftline | GT-9, GT-13 |
| GT-15 | Gates and ticketing | Web store interface to Liftline 7 (IF-011) | 0 | 2026-09-21 | 2026-09-30 | 2026-09-21 | 2026-09-30 | 0 | Same dates | No change. | Matthew Stone\[3.5\] |   |
| GT-16 | Gates and ticketing | Nightly revenue posting to Finance (IF-012) | 0 | 2026-10-01 | 2026-10-07 | 2026-10-01 | 2026-10-07 | 0 | Same dates | No change. | Matthew Stone\[1.5\] | GT-15 |
| GT-17 | Gates and ticketing | Staff pass load (IF-023)<br>Now: from PayTrak (IF-004) | 0 | 2026-10-08 | 2026-10-09 | 2026-10-22 | 2026-10-26 | 17 | Moved later | Halcyon will not be live, so there is no worker file from it. Feed passes from PayTrak instead by re-pointing IF-004 (1 day, same as IF-023). Must be in place before the rehearsal. | Matthew Stone\[1\] | GT-16, DC-19 |
| GT-19 | Gates and ticketing | Alder Basin: pull old gates, set and program 26 gates | 0 | 2026-10-05 | 2026-10-09 | 2026-10-05 | 2026-10-09 | 0 | Same dates | Dates stay because the Alder network now goes first (done Oct 1). Do the six Cirque and Ridge gates first, Oct 5 and 6, before the upper road can lock. | Field technicians\[10\]; Lift crew | NW-13 |
| GT-20 | Gates and ticketing | Packsaddle: pull old gates, set and program 22 gates | 0 | 2026-10-12 | 2026-10-16 | 2026-10-26 | 2026-10-30 | 14 | Moved later | Technicians can do only one site job a week. Weeks of Oct 12 and 19 go to the Packsaddle and Tanner switches. | Field technicians\[10\]; Lift crew | GT-19, NW-12 |
| GT-21 | Gates and ticketing | Tanner Ridge: pull old gates, set and program 14 gates | 0 | 2026-10-19 | 2026-10-23 | 2026-11-02 | 2026-11-06 | 14 | Moved later | Follows Packsaddle. Tanner opens Dec 4 and its road is plowed, so it can go last. | Field technicians\[10\]; Lift crew | GT-20, NW-11 |
| GT-23 | Gates and ticketing | System test | 0 | 2026-09-28 | 2026-10-02 | 2026-09-28 | 2026-10-02 | 0 | Same dates | No change. | Liftline; Keoni Hart |   |
| GT-24 | Gates and ticketing | User acceptance test | 0 | 2026-10-05 | 2026-10-16 | 2026-10-05 | 2026-10-16 | 0 | Same dates | Dates stay. Testing finishes before the servers move. The test host moves on the nights of Oct 13 and 14, so no evening testing then. | Ticketing leads; Paul Mendoza\[1.5\]; Matthew Stone\[1.5\] | GT-13, GT-15, GT-23 |
| GT-25 | Gates and ticketing | Fix and retest | 0 | 2026-10-19 | 2026-10-21 | 2026-10-19 | 2026-10-21 | 0 | Same dates | Dates stay. Retest now runs on the servers at their new address, after the Oct 17 move. | Liftline; Matthew Stone\[1\] | GT-24, DC-19 |
| GT-26 | Gates and ticketing | Cutover rehearsal on the production servers | 0 | 2026-10-20 | 2026-10-21 | 2026-10-27 | 2026-10-28 | 7 | Moved later | Must run after the servers have moved and after sign-on changes everyone's user name, or it does not rehearse the real cutover. Time the 96,000-guest conversion here. | Liftline; Paul Mendoza\[2\]; Matthew Stone\[0.5\] | GT-14, GT-24, GT-17, DC-20, SO-14 |
| GT-27 | Gates and ticketing | Go/no-go | 0 | 2026-10-22 | 2026-10-22 | 2026-10-29 | 2026-10-29 | 7 | Moved later | One week later, with the cutover. | Keoni Hart | GT-25, GT-26 |
| GT-28 | Gates and ticketing | Train lift supervisors | 0 | 2026-11-02 | 2026-11-04 | 2026-11-02 | 2026-11-04 | 0 | Same dates | No change. | Keoni Hart | GT-24, GT-31 |
| GT-29 | Gates and ticketing | Train lift attendants | 0 | 2026-11-09 | 2026-11-18 | 2026-11-09 | 2026-11-18 | 0 | Same dates | No change. | Keoni Hart | GT-28 |
| GT-31 | Gates and ticketing | Production cutover<br>Now: 96,000 current guests only | 0 | 2026-10-24 | 2026-10-25 | 2026-10-31 | 2026-11-01 | 7 | Moved later | Oct 24 is the only weekend for sign-on, and policy allows one big change per weekend. Paul also cannot work Oct 24, Oct 31 and Nov 7 in a row. Convert the 96,000 current guests only; see Ticketing weekend tab. | Liftline; Paul Mendoza; Matthew Stone (weekend) | GT-27, DC-A1, NW-13 |
| GT-32 | Gates and ticketing | Early-life support | 0 | 2026-10-26 | 2026-11-06 | 2026-11-02 | 2026-11-13 | 7 | Moved later | Follows the cutover. | Liftline; Paul Mendoza\[1.5\]; Matthew Stone\[1.5\] | GT-31 |
| GT-33 | Gates and ticketing | Lane test with live passes, all installed gates<br>Now: Alder and Packsaddle only | 0 | 2026-11-02 | 2026-11-06 | 2026-11-02 | 2026-11-06 | 0 | Scope changed | Dates stay, but for Alder and Packsaddle only. Tanner is tested the following week (GT-A1). | Keoni Hart; Lift crew | GT-31, GT-20 |
| GT-34 | Gates and ticketing | Retire Liftline 5 servers | 0 | 2026-11-09 | 2026-11-10 | 2026-11-16 | 2026-11-17 | 7 | Moved later | Follows the end of early-life support. These two servers are the last machines in use at Redwood Road. | Keoni Hart | GT-32 |
| GT-35 | Gates and ticketing | Opening day, Alder Basin and Packsaddle | 0 | 2026-11-20 | 2026-11-20 | 2026-11-20 | 2026-11-20 | 0 | Same dates | No change. |   | GT-33, GT-29 |
| GT-36 | Gates and ticketing | Opening day, Tanner Ridge | 0 | 2026-12-04 | 2026-12-04 | 2026-12-04 | 2026-12-04 | 0 | Same dates | No change. |   | GT-33, GT-A1 |
| GT-37 | Gates and ticketing | Close project | 0 | 2026-12-07 | 2026-12-09 | 2027-01-25 | 2027-01-27 | 49 | Moved later | Cannot close until the older guest records are loaded (GT-A3). | Keoni Hart | GT-36, GT-A3 |
| GT-A1 | Gates and ticketing | Lane test, Tanner Ridge gates |   |   |   | 2026-11-09 | 2026-11-10 |   | Added | Tanner gates now finish Nov 6, after the main lane test. | Keoni Hart; Lift crew | GT-21, GT-31 |
| GT-A2 | Gates and ticketing | Prepare load of older guest records |   |   |   | 2027-01-19 | 2027-01-21 |   | Added | Match on email so anyone who bought this season is not duplicated. Days are my estimate. | Paul Mendoza\[0.5\]; Liftline | GT-31 |
| GT-A3 | Gates and ticketing | Load 335,000 older guest records |   |   |   | 2027-01-23 | 2027-01-24 |   | Added | All 431,000 records will not fit in one weekend with time to go back. About 14.8 hours: run Sat and Sun nights, paused while lifts run. First clear weekend after payroll and MLK. | Liftline; Paul Mendoza (weekend) | GT-A2 |
| NW-6 | Network | Stage and configure HQ core and firewall pair | 0.4 | 2026-09-14 | 2026-09-18 | 2026-09-14 | 2026-09-18 | 0 | Same dates | No change. | Gary Mejia\[3\] |   |
| NW-7 | Network | HQ failover test and install prep | 0 | 2026-09-21 | 2026-09-24 | 2026-09-21 | 2026-09-24 | 0 | Same dates | No change. | Gary Mejia\[2.5\] | NW-6 |
| NW-8 | Network | HQ core and firewall cutover | 0 | 2026-09-26 | 2026-09-27 | 2026-09-26 | 2026-09-27 | 0 | Same dates | Stays. Approved as CHG-2291. | Gary Mejia (weekend) | NW-7 |
| NW-10 | Network | Pre-configure resort switch kits | 0 | 2026-09-21 | 2026-09-25 | 2026-09-21 | 2026-09-25 | 0 | Same dates | No change. | Field technicians\[5\]; Gary Mejia\[0.5\] |   |
| NW-11 | Network | Tanner Ridge: replace switches, change addresses | 0 | 2026-09-28 | 2026-10-01 | 2026-10-19 | 2026-10-22 | 21 | Moved later | Swapped with Alder. Tanner opens last and has no road risk. | Field technicians\[8\]; Gary Mejia\[2\] | NW-8, NW-10 |
| NW-12 | Network | Packsaddle: replace switches, change addresses | 0 | 2026-10-05 | 2026-10-08 | 2026-10-12 | 2026-10-16 | 8 | Moved later | Alder takes the first two weeks. Work Mon, Tue, Thu and Fri; technicians move the wave 1 host on Wed night. Must finish before registers and hiring start there Oct 19. | Field technicians\[8\]; Gary Mejia\[2.5\] | NW-8, NW-10 |
| NW-13 | Network | Alder Basin: replace switches, change addresses | 0 | 2026-10-19 | 2026-10-22 | 2026-09-28 | 2026-10-01 | -21 | Moved earlier | Goes first, not last. Gates are programmed with their network address, so switches must be in before the gates. The upper road has locked as early as Oct 12; do the two top terminals on day 1. | Field technicians\[8\]; Gary Mejia\[3\] | NW-8, NW-10 |
| NW-14 | Network | Firewall rules for gates and card readers | 0 | 2026-10-12 | 2026-10-14 | 2026-10-07 | 2026-10-14 | 0 | Moved earlier | Starts three days earlier to spread Gary's work around the data center move. | Gary Mejia\[1\]; Minh Hudson\[0.25\] | NW-8 |
| NW-15 | Network | Publish final address list | 0 | 2026-10-23 | 2026-10-23 | 2026-10-23 | 2026-10-23 | 0 | Same dates | Final list stays Oct 23. Give out each site's list the day that site finishes: Alder Oct 1, Packsaddle Oct 16, Tanner Oct 22. | Gary Mejia | NW-11, NW-12, NW-13 |
| NW-16 | Network | Wireless survey and tuning, base lodges | 0 | 2026-10-26 | 2026-10-30 | 2026-10-26 | 2026-10-30 | 0 | Same dates | No change. | Gary Mejia\[1\] | NW-13 |
| NW-18 | Network | Remove old switch gear | 0 | 2026-11-02 | 2026-11-06 | 2026-11-09 | 2026-11-13 | 7 | Moved later | Technicians are on Tanner gates the week of Nov 2. | Field technicians\[4\] | NW-13, NW-11, NW-12 |
| NW-19 | Network | Disconnect old circuit to Redwood Road | 0 | 2026-11-12 | 2026-11-12 | 2026-11-23 | 2026-11-23 | 11 | Moved later | Nov 12 was too early. Liftline 5 uses this circuit until Nov 17. Nov 23 leaves four working days to spare. | Gary Mejia\[0.5\] | GT-34 |
| NW-20 | Network | As-built drawings and handover | 0 | 2026-11-16 | 2026-11-20 | 2026-11-16 | 2026-11-20 | 0 | Same dates | No change. | Gary Mejia\[1\] | NW-15 |
| DC-5 | Data center move | Cabinets and power ready | 0.6 | 2026-09-14 | 2026-09-18 | 2026-09-14 | 2026-09-18 | 0 | Same dates | No change. | Traverse Point |   |
| DC-6 | Data center move | Backup and restore check, all databases | 0 | 2026-10-12 | 2026-10-19 | 2026-09-21 | 2026-10-02 | -17 | Moved earlier | Must be done before the earlier move. Paul has room once payroll conversion moves. | Paul Mendoza\[1.5\] |   |
| DC-8 | Data center move | Carrier hands over circuits | 0 | 2026-10-06 | 2026-10-06 | 2026-10-06 | 2026-10-06 | 0 | Same dates | Carrier has not confirmed. Get it in writing by Sep 29 (DC-A2). | Carrier |   |
| DC-9 | Data center move | Circuit acceptance test | 0 | 2026-10-07 | 2026-10-08 | 2026-10-07 | 2026-10-08 | 0 | Same dates | No change. | Gary Mejia\[1\] | DC-8 |
| DC-10 | Data center move | New-site network and firewall build | 0 | 2026-10-12 | 2026-10-16 | 2026-09-23 | 2026-10-06 | -10 | Moved earlier | Cabinets are due Sep 18, so the build can start before the circuits arrive. Gary's days are split around the Alder switches. | Gary Mejia\[1.5\]; Minh Hudson\[0.25\] | DC-5 |
| DC-12 | Data center move | Wave 1 runbook | 0 | 2026-10-14 | 2026-10-16 | 2026-10-05 | 2026-10-07 | -9 | Moved earlier | Pulled forward with wave 1. | Gary Mejia\[0.5\] |   |
| DC-13 | Data center move | Wave 1 move, two weeknights | 0 | 2026-10-21 | 2026-10-22 | 2026-10-13 | 2026-10-14 | -8 | Moved earlier | Pulled forward so the new site is proven on low-risk servers before wave 2. Starts after the pass-sale blackout ends at 05:00 on Oct 13. Move one HQ directory server (DC01) now and the other in wave 2. | Gary Mejia\[0.5\]; Paul Mendoza\[0.5\]; Field technicians\[2\] | DC-9, DC-10, DC-12 |
| DC-14 | Data center move | Wave 1 checks | 0 | 2026-10-23 | 2026-10-23 | 2026-10-15 | 2026-10-15 | -8 | Moved earlier | Follows wave 1. | Gary Mejia | DC-13 |
| DC-16 | Data center move | Wave 2 runbook and walk-through | 0 | 2026-10-26 | 2026-10-29 | 2026-10-08 | 2026-10-13 | -16 | Moved earlier | Pulled forward with wave 2. Paul is off Oct 8 and 9, so his day is Oct 12 and 13. | Gary Mejia\[1\]; Paul Mendoza\[1\]; Matthew Stone\[0.5\] | DC-12 |
| DC-17 | Data center move | Update interface connection points | 0 | 2026-11-02 | 2026-11-05 | 2026-10-12 | 2026-10-15 | -21 | Moved earlier | Pulled forward with wave 2. Include the PayTrak, RestPro and Liftline 5 connections, which are all still in use. | Matthew Stone\[1\] | DC-12 |
| DC-18 | Data center move | Go/no-go | 0 | 2026-11-06 | 2026-11-06 | 2026-10-16 | 2026-10-16 | -21 | Moved earlier | Pulled forward with wave 2. | Gary Mejia | DC-6, DC-14, DC-16, DC-17, DC-9, DC-A3 |
| DC-19 | Data center move | Wave 2 move<br>Now: also takes PayTrak and RestPro | 0 | 2026-11-07 | 2026-11-08 | 2026-10-17 | 2026-10-18 | -21 | Moved earlier | Three weeks earlier. Moves the servers while resorts are closed and before ticketing, registers and snowmaking depend on them. PayTrak and RestPro servers now go too. Oct 24 is not open to the movers. | Gary Mejia; Paul Mendoza; Matthew Stone; Movers (weekend) | DC-18 |
| DC-20 | Data center move | Stabilize after wave 2 | 0 | 2026-11-09 | 2026-11-12 | 2026-10-19 | 2026-10-22 | -21 | Moved earlier | Follows wave 2. Payroll runs Oct 19 to 21, so check PayTrak first. | Paul Mendoza\[1.5\]; Gary Mejia\[1\] | DC-19 |
| DC-22 | Data center move | Pull remaining servers, wipe disks | 0 | 2026-11-16 | 2026-11-19 | 2026-11-18 | 2026-11-20 | 1 | Moved later | Waits for Liftline 5 to be switched off Nov 17. Only those two servers are left, so three days is enough. | Field technicians\[4\] | DC-20, GT-34, DC-A1 |
| DC-23 | Data center move | Remove cabinets, hand back space | 0 | 2026-11-23 | 2026-11-25 | 2026-11-23 | 2026-11-25 | 0 | Same dates | No change. | Field technicians\[2\]; Gary Mejia\[0.5\] | DC-22 |
| DC-24 | Data center move | Redwood Road contract ends | 0 | 2026-11-30 | 2026-11-30 | 2026-11-30 | 2026-11-30 | 0 | Same dates | No change. |   | DC-23 |
| DC-A1 | Data center move | Move backup server BKP01 |   |   |   | 2026-10-23 | 2026-10-23 |   | Added | The plan has BKP01 in wave 2 but also says it must stay up at Redwood Road until wave 2 is signed off. Move it Fri from 21:00, after sign-off and before ticketing needs it. Days are my estimate. | Field technicians\[1\] | DC-20 |

… (69 more rows in the original file)

**Sheet: Weekends**

| Weekend cutovers and weeknight site work |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Big (Tier 1) changes go in the Saturday 18:00 to Monday 05:00 window, one per weekend, with none in a blackout or the winter freeze. "x" = works that weekend and gets one day back the next week. Nobody works more than two in a row. |   |   |   |   |   |   |   |   |   |   |
| Saturday | Cutover | Paul | Matthew | Gary | Minh | Request due to change board | Go/no-go | If it fails | In the current plans | Notes |
| 2026-09-26 | Network: HQ core and firewall |   |   | x |   | Approved Sep 10 | 2026-09-24 | Go back to the old core. Oct 3 is open as a second try, but Alder switches would slip a week, toward the road closing. | Same | Approved, CHG-2291. |
| 2026-10-03 | None |   |   |   |   |   |   |   | Open | Spare. Nothing else is ready: data center circuits arrive Oct 6. |
| 2026-10-10 | None |   |   |   |   |   |   |   | Open | Blackout: season pass price change, Fri Oct 9 06:00 to Tue Oct 13 05:00. |
| 2026-10-17 | Data center wave 2: database and application servers, PayTrak and RestPro | x | x | x |   | 2026-10-07 | 2026-10-16 | Old site, power and circuit are still ours until Nov 30, so servers can go back. If circuits are late, use Nov 7; registers give it up. | Nov 7 | Resorts closed. Payroll starts processing Mon Oct 19, so PayTrak is tested first. Matthew added because every interface runs on a server that moves. |
| 2026-10-24 | Sign-on and directory |   |   |   | x | 2026-10-14 | 2026-10-19 | Go back to the old directories. Second try Oct 31, ticketing to Nov 7, registers give way. Tell the insurer before Nov 1. | Oct 24, with ticketing | Movers are not free this weekend. All accounts need MFA by Nov 1. |
| 2026-10-31 | Ticketing: Liftline 7 | x | x |   |   | 2026-10-21 | 2026-10-29 | 7 hours to restore Liftline 5. Decide by Sun 22:00. Second try Nov 7, registers give way. | Oct 24, with sign-on | Current guests only, about 20 hours. Clocks go back Sun 02:00, which adds an hour. |
| 2026-11-07 | Registers: TallyPoint, all resorts | x | x |   |   | 2026-10-28 | 2026-11-06 | Go back to RestPro, with charge-to-pass through IF-007. Open on RestPro; next try is Jan 23 at the earliest, and older guest records then wait. | Oct 31, with payroll | Last weekend before the freeze, so it is also the reserve for the three before it. |
| 2026-11-14 | None |   |   |   |   |   |   |   | Freeze | Freeze starts 00:01 Fri Nov 13. Passholder evening at Alder, Nov 14. |
| 2027-01-09 | Payroll: Halcyon | x | x |   |   | 2026-12-30 | 2027-01-08 | Run the Jan 11 period on PayTrak. Support is paid to Mar 31. A second date change may be charged; the contract summary allows only one. | Oct 31, with registers | Freeze ends 05:00 Mon Jan 4. No cutovers Nov 14 to Jan 3. If the board does not meet Dec 30, file by Dec 16. |
| 2027-01-16 | None |   |   |   |   |   |   |   | Open | Martin Luther King weekend. Not used. |
| 2027-01-23 | Ticketing: load 335,000 older guest records | x |   |   |   | 2027-01-13 | 2027-01-21 | Stop and delete the batch. Live guests are not touched. | Not planned | Sat and Sun nights only, about 14.8 hours in all. Treated as Tier 1 because it writes to the production database. |
| Weeknight and closed-resort work (Tier 2) |   |   |   |   |   |   |   |   |   |   |
| When | Work |   |   |   |   | Request due (last day) |   | Who | In the current plans | Notes |
| Mon Sep 28 to Thu Oct 1 | Alder Basin switches and addresses |   |   |   |   | 2026-09-23 |   | Both technicians, Gary | Mon Oct 19 to Thu Oct 22 | Resort closed. Top terminals on day 1. |
| Mon Oct 12 to Fri Oct 16 | Packsaddle switches and addresses |   |   |   |   | 2026-10-07 |   | Both technicians, Gary | Mon Oct 5 to Thu Oct 8 | Mon, Tue, Thu, Fri, after the bike park closes. |
| Tue Oct 13 to Wed Oct 14 | Data center wave 1: file, print, test, build |   |   |   |   | 2026-10-07 |   | Gary, Paul; both technicians Wed night | Wed Oct 21 to Thu Oct 22 | 21:00 to 05:00, Tue and Wed nights. |
| Mon Oct 19 to Thu Oct 22 | Tanner Ridge switches and addresses |   |   |   |   | 2026-10-14 |   | Both technicians, Gary | Mon Sep 28 to Thu Oct 1 | Resort closed. |
| Fri Oct 23 | Backup server BKP01 to the new site |   |   |   |   | 2026-10-14 |   | Technicians | In wave 2, Nov 7 | Fri from 21:00. Strict limit is 5 days before; the board last meets Oct 14. |
| What the current plans had, and why it does not work |   |   |   |   |   |   |   |   |   |   |
| • Oct 24 had two big changes (ticketing and sign-on) and so did Oct 31 (registers and payroll). Policy allows one. |   |   |   |   |   |   |   |   |   |   |
| • Paul was on Oct 24, Oct 31 and Nov 7: three weekends in a row. The HR agreement allows two. |   |   |   |   |   |   |   |   |   |   |
| • The data center move on Nov 7 would have physically moved ticketing and registers after they went live, on the last weekend before the freeze, with no second chance. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Links**

| Links between projects |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row says what must be finished before something in another project can start. Dates are pulled from the Tasks tab, so the check updates if you change a date there. "Days between" of 1 or more is fine; 0 or less means the order is broken. |   |   |   |   |   |   |   |   |   |   |
| No. | First | What finishes first | Then | What waits for it | Why | Days between, current | Current plans | Days between, new | New plan | How it is fixed |
| 1 | NW-13 | Alder Basin: replace switches, change addresses | GT-19 | Alder Basin: pull old gates, set and program 26 gates | Gates are programmed with their network address. Changing one later is 45 minutes each: 19.5 hours for 26 gates. | -17 | Broken | 4 | OK | Alder switches go first, Tanner last. |
| 2 | NW-12 | Packsaddle: replace switches, change addresses | GT-20 | Packsaddle: pull old gates, set and program 22 gates | Same, 22 gates. | 4 | OK | 10 | OK | Order kept. |
| 3 | NW-11 | Tanner Ridge: replace switches, change addresses | GT-21 | Tanner Ridge: pull old gates, set and program 14 gates | Same, 14 gates. | 18 | OK | 11 | OK | Order kept. |
| 4 | NW-13 | Alder Basin: replace switches, change addresses | Outside | Upper mountain road, Alder: earliest lock in seven years (Mon Oct 12) | Two switch drops and six gates sit at the top. After the road locks, no freight until about December. | -10 | Broken | 11 | OK | Switches done Oct 1. Six upper gates done Oct 5 and 6. |
| 5 | NW-13 | Alder Basin: replace switches, change addresses | RG-16 | Install registers, Alder Basin (76) | Registers need the card reader network at the resort. | 0 | Broken | 21 | OK | Alder done three weeks earlier. |
| 6 | NW-12 | Packsaddle: replace switches, change addresses | RG-15 | Install registers, Packsaddle (84) | Same, Packsaddle. | 11 | OK | 3 | OK | One weekend between. Watch this one. |
| 7 | NW-11 | Tanner Ridge: replace switches, change addresses | RG-17 | Install registers, Tanner Ridge (52) | Same, Tanner. | 26 | OK | 5 | OK | Tanner done Oct 22. |
| 8 | NW-11 | Tanner Ridge: replace switches, change addresses | RG-14 | Card network segmentation test, outside assessor | The assessor tests all three resorts in one visit. | 13 | OK | 6 | OK | Visit moves to Oct 28 and 29. |
| 9 | NW-13 | Alder Basin: replace switches, change addresses | RG-14 | Card network segmentation test, outside assessor | Same, Alder. | -8 | Broken | 27 | OK | As above. |
| 10 | RG-14 | Card network segmentation test, outside assessor | RG-26 | Production cutover, all resorts | The bank wants the report before the first live card sale. | 16 | OK | 9 | OK | Nine days between, not sixteen. Enough for one retest. |
| 11 | GT-31 | Production cutover | RG-26 | Production cutover, all resorts | Charge-to-pass needs Liftline 7 live. | 6 | OK | 6 | OK | Ticketing one week ahead of registers. |
| 12 | GT-31 | Production cutover | RG-A1 | Re-point RestPro pass lookup to Liftline 7 (IF-007) | Falling back to RestPro needs charge-to-pass on Liftline 7. |   | Missing | 1 | OK | Added task. |
| 13 | DC-19 | Wave 2 move | GT-31 | Production cutover | Liftline 7 runs on servers that move in wave 2. | -15 | Broken | 13 | OK | Servers move before ticketing goes live. |
| 14 | DC-19 | Wave 2 move | GT-26 | Cutover rehearsal on the production servers | The rehearsal must use the final servers and addresses. | -19 | Broken | 9 | OK | Rehearsal after the move. |
| 15 | DC-19 | Wave 2 move | RG-19 | User acceptance test | Registers are tested on the same database server. | -24 | Broken | 4 | OK | Testing starts after the move. |
| 16 | DC-19 | Wave 2 move | RG-26 | Production cutover, all resorts | Same. | -8 | Broken | 20 | OK | Servers move three weeks before. |
| 17 | DC-19 | Wave 2 move | Outside | Snowmaking starts (Sun Nov 1) | The snowmaking telemetry server moves in wave 2. | -7 | Broken | 14 | OK | Moved while it is idle. |
| 18 | DC-A1 | Move backup server BKP01 | GT-31 | Production cutover | Step 2 of the ticketing cutover is a full backup. |   | Missing | 8 | OK | Backup server moved and checked a week ahead. |
| 19 | DC-A3 | Bank, benefits carriers and partners allow our new SFTP address | DC-19 | Wave 2 move | The bank only accepts files from our known address (IF-009, IF-033). |   | Missing | 8 | OK | Added task. Bank must confirm before go/no-go. |
| 20 | DC-8 | Carrier hands over circuits | DC-19 | Wave 2 move | Circuits from the carrier. Date not confirmed. | 32 | OK | 11 | OK | Written confirmation by Sep 29; fallback is Nov 7. |
| 21 | SO-14 | Directory and sign-on cutover | GT-26 | Cutover rehearsal on the production servers | User names change at cutover. Staff must rehearse with the names they will use. | -5 | Broken | 2 | OK | Rehearsal after sign-on. |
| 22 | SO-14 | Directory and sign-on cutover | RG-21 | Cutover rehearsal | Same, registers. | 4 | OK | 11 | OK | Order kept. |
| 23 | SO-14 | Directory and sign-on cutover | Outside | Cyber insurance renews (Sun Nov 1) | Ransomware cover depends on MFA for every account that day. | 7 | OK | 7 | OK | Date kept. Other account types added (SO-A3). |
| 24 | SO-A1 | Re-point new-hire feed from PayTrak to the new directory (IF-003) | SO-14 | Directory and sign-on cutover | The PayTrak new-hire feed (IF-003) stops working at cutover. |   | Missing | 22 | OK | Re-point it to the new directory. |
| 25 | PY-27 | Halcyon live: time clocks and pay period starting Nov 2 | SO-14 | Directory and sign-on cutover | The replacement feed (IF-021) comes from Halcyon. | -9 | Broken |   | Removed | REMOVED: PayTrak feeds the new directory until January. |
| 26 | PY-27 | Halcyon live: time clocks and pay period starting Nov 2 | GT-17 | Staff pass load (IF-023) | The staff pass file was to come from Halcyon. | -25 | Broken |   | Removed | REMOVED: passes come from PayTrak until January. |
| 27 | PY-27 | Halcyon live: time clocks and pay period starting Nov 2 | RG-12 | Cashier number and sign-on load (IF-022) | The cashier file was to come from Halcyon. | -21 | Broken |   | Removed | REMOVED: cashiers come from PayTrak until January. |
| 28 | PY-12 | Worker files to directory, registers and gates (IF-021, 022, 023) | SO-12 | Connect new-hire feed from Halcyon (IF-021) | IF-021 takes over from IF-003 when Halcyon goes live. | 3 | OK | 24 | OK | Connected the week before go-live. |
| 29 | PY-A4 | Match each PayTrak number to its Halcyon number and test all three feeds | PY-26 | Final conversion with year-to-date balances | Passes, cashier numbers and accounts are tied to the 5-digit number; Halcyon uses 8 digits. |   | Missing | 23 | OK | Match file tested in December. Old numbers stay in use this season. |
| 30 | PY-22 | Sign off parallel results | PY-26 | Final conversion with year-to-date balances | Inside payroll, but it sets the date: the second test payroll must be signed off before we switch. | -5 | Broken | 23 | OK | Both tests finish Dec 17. |
| 31 | NW-13 | Alder Basin: replace switches, change addresses | PY-16 | Install 48 time clocks at resorts and HQ | Clocks need the new network address. | -10 | Broken | 60 | OK | Clocks go in after all sites are done. |
| 32 | PY-30 | Retire PayTrak and old clock collector | DC-22 | Pull remaining servers, wipe disks | PayTrak's server had to be off before Redwood Road is emptied. | -14 | Broken |   | Removed | REMOVED: PayTrak moves to the new site on Oct 17 (PY-A1). |
| 33 | PY-30 | Retire PayTrak and old clock collector | NW-19 | Disconnect old circuit to Redwood Road | PayTrak was to use the old circuit until it is retired. | -18 | Broken |   | Removed | REMOVED: as above. |
| 34 | RG-28 | Retire RestPro servers | DC-22 | Pull remaining servers, wipe disks | RestPro servers had to be off before Redwood Road is emptied. | 0 | Broken |   | Removed | REMOVED: RestPro moves on Oct 17 (RG-A2). |
| 35 | GT-34 | Retire Liftline 5 servers | NW-19 | Disconnect old circuit to Redwood Road | Liftline 5 uses the old circuit until it is switched off. | 2 | OK | 6 | OK | Circuit cut on Nov 23. |
| 36 | GT-34 | Retire Liftline 5 servers | DC-22 | Pull remaining servers, wipe disks | Liftline 5 servers are the last ones out. | 6 | OK | 1 | OK | Pull-out starts Nov 18. |

**Sheet: Load**

| Week-by-week load, Sept 21 to the week after payroll goes live |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Days of project work for each person against days they have. "Has" is the availability file less one day after a cutover weekend. Weekend cutover work itself is extra and not counted. Red = over, yellow = a quarter day or less to spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coordinated plan: nobody is over in any week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Paul |   |   | Matthew |   |   | Gary |   |   | Minh |   |   | Technicians (2) |   |   |
|   | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare |
| 2026-09-21 | 2.75 | 3.5 | 0.75 | 3.75 | 4 | 0.25 | 3.75 | 4 | 0.25 | 0 | 3.5 | 3.5 | 5 | 10 | 5 |
| 2026-09-28 | 3.25 | 3.5 | 0.25 | 4 | 4 | 0 | 3 | 3 | 0 | 2.25 | 3.5 | 1.25 | 8 | 10 | 2 |
| 2026-10-05 | 1.75 | 2 | 0.25 | 3.75 | 4 | 0.25 | 3.75 | 4 | 0.25 | 3.25 | 3.5 | 0.25 | 10 | 10 | 0 |
| 2026-10-12 | 3.25 | 3.5 | 0.25 | 3 | 3.2 | 0.2 | 3.5 | 4 | 0.5 | 2 | 3.5 | 1.5 | 10 | 10 | 0 |
| 2026-10-19 | 1.5 | 2.5 | 1 | 2.75 | 3 | 0.25 | 3 | 3 | 0 | 0.5 | 2 | 1.5 | 9 | 10 | 1 |
| 2026-10-26 | 2.5 | 3.5 | 1 | 2.75 | 4 | 1.25 | 1.5 | 4 | 2.5 | 2.25 | 2.5 | 0.25 | 10 | 10 | 0 |
| 2026-11-02 | 1.75 | 2.5 | 0.75 | 2.75 | 3 | 0.25 | 0 | 4 | 4 | 0.25 | 3.5 | 3.25 | 10 | 10 | 0 |
| 2026-11-09 | 2.25 | 2.5 | 0.25 | 2.5 | 3 | 0.5 | 0 | 4 | 4 | 1 | 3.5 | 2.5 | 4 | 10 | 6 |
| 2026-11-16 | 2.5 | 3.5 | 1 | 2.5 | 4 | 1.5 | 1 | 4 | 3 | 0.5 | 3.5 | 3 | 4 | 10 | 6 |
| 2026-11-23 | 1.5 | 2.1 | 0.6 | 1.25 | 2.4 | 1.15 | 1 | 2.4 | 1.4 | 0 | 2.1 | 2.1 | 2 | 6 | 4 |
| 2026-11-30 | 1 | 3.5 | 2.5 | 2.75 | 4 | 1.25 | 0 | 4 | 4 | 2 | 3.5 | 1.5 | 0 | 10 | 10 |
| 2026-12-07 | 0.5 | 3.5 | 3 | 2.75 | 4 | 1.25 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2026-12-14 | 0.5 | 3.5 | 3 | 1.5 | 4 | 2.5 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2026-12-21 | 0.25 | 1.4 | 1.15 | 0 | 1.6 | 1.6 | 0 | 1.6 | 1.6 | 0 | 1.4 | 1.4 | 0 | 4 | 4 |
| 2026-12-28 | 0 | 1.4 | 1.4 | 0 | 1.6 | 1.6 | 0 | 1.6 | 1.6 | 0 | 1.4 | 1.4 | 0 | 4 | 4 |
| 2027-01-04 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 1 | 3.5 | 2.5 | 0 | 10 | 10 |
| 2027-01-11 | 0.75 | 2.5 | 1.75 | 0.5 | 3 | 2.5 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2027-01-18 | 1.25 | 3.5 | 2.25 | 0.5 | 4 | 3.5 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| Total | 27.25 | 51.9 | 24.65 | 37 | 60.8 | 23.8 | 20.5 | 63.6 | 43.1 | 15 | 54.9 | 39.9 | 72 | 164 | 92 |
| If we ran the six plans as written |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Paul |   |   | Matthew |   |   | Gary |   |   | Minh |   |   | Technicians (2) |   |   |
|   | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare | Work | Has | Spare |
| 2026-09-21 | 4 | 3.5 | -0.5 | 4.1875 | 4 | -0.19 | 3 | 4 | 1 | 0 | 3.5 | 3.5 | 5 | 10 | 5 |
| 2026-09-28 | 4.5 | 3.5 | -1 | 6.1 | 4 | -2.1 | 2 | 3 | 1 | 2.125 | 3.5 | 1.38 | 8 | 10 | 2 |
| 2026-10-05 | 2.15 | 2 | -0.15 | 7.8625 | 4 | -3.86 | 3.5 | 4 | 0.5 | 3.125 | 3.5 | 0.38 | 18 | 10 | -8 |
| 2026-10-12 | 2.725 | 3.5 | 0.78 | 4.225 | 3.2 | -1.03 | 3 | 4 | 1 | 5.25 | 3.5 | -1.75 | 10 | 10 | 0 |
| 2026-10-19 | 4.0625 | 3.5 | -0.56 | 3.4375 | 4 | 0.56 | 3.5 | 4 | 0.5 | 0 | 2 | 2 | 20 | 10 | -10 |
| 2026-10-26 | 3.3125 | 2.5 | -0.81 | 2.4375 | 3 | 0.56 | 2 | 4 | 2 | 2 | 2.5 | 0.5 | 0 | 10 | 10 |
| 2026-11-02 | 2 | 2.5 | 0.5 | 2.5 | 3 | 0.5 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 4 | 10 | 6 |
| 2026-11-09 | 3.5 | 2.5 | -1 | 0.75 | 4 | 3.25 | 1.5 | 3 | 1.5 | 1 | 3.5 | 2.5 | 0 | 10 | 10 |
| 2026-11-16 | 1.75 | 3.5 | 1.75 | 1 | 4 | 3 | 1 | 4 | 3 | 0.5 | 3.5 | 3 | 4 | 10 | 6 |
| 2026-11-23 | 0 | 2.1 | 2.1 | 0 | 2.4 | 2.4 | 0.5 | 2.4 | 1.9 | 0 | 2.1 | 2.1 | 2 | 6 | 4 |
| 2026-11-30 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2026-12-07 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2026-12-14 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2026-12-21 | 0 | 1.4 | 1.4 | 0 | 1.6 | 1.6 | 0 | 1.6 | 1.6 | 0 | 1.4 | 1.4 | 0 | 4 | 4 |
| 2026-12-28 | 0 | 1.4 | 1.4 | 0 | 1.6 | 1.6 | 0 | 1.6 | 1.6 | 0 | 1.4 | 1.4 | 0 | 4 | 4 |
| 2027-01-04 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2027-01-11 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| 2027-01-18 | 0 | 3.5 | 3.5 | 0 | 4 | 4 | 0 | 4 | 4 | 0 | 3.5 | 3.5 | 0 | 10 | 10 |
| Total | 28 | 52.9 | 24.91 | 32.5 | 62.8 | 30.29 | 20 | 63.6 | 43.6 | 14 | 54.9 | 40.91 | 71 | 164 | 93 |
| The current plans are spread evenly across each task's working days. Where a week is red, moving work around inside the task mostly does not help: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of Sep 21: Paul has 4 days due that week and 3.5 to give. Week of Sep 28: 4.5 due and 3.5 to give. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks of Oct 5 and Oct 19: the two technicians are booked on two resorts at once (18 and 20 days against 10). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tightest weeks in the new plan: Matthew, week of Sep 28 (4 of 4 days); Gary, weeks of Sep 28 and Oct 19 (3 of 3); technicians, four weeks at 10 of 10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tasks with no day figure in the plans (go/no-go meetings, signing off checks) are not counted. Payroll work after Jan 24 (3 days for Paul, 1 for Matthew) is past the end of the availability file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Owner changes**

| Changes for each project owner |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In the order each person needs to act. Nothing here needs a vendor call; those are on the Notices tab and wait for Margaret's word. Dates come from the Tasks tab. |   |   |   |   |   |   |   |
| No. | Owner | Do this | Task | From | To | Act by | Why / check with |
| Gary Mejia (network) |   |   |   |   |   |   |   |
| 1 | Gary Mejia | Swap Alder and Tanner. Send the crew to Alder first, with the two top-terminal drops on day 1. File the Tier 2 request. | NW-13 | Mon Oct 19 to Thu Oct 22 | Mon Sep 28 to Thu Oct 1 | 2026-09-23 | Gates need their addresses, and the road can lock from Oct 12. Tell Keoni and the lift crew. |
| 2 | Gary Mejia | Give Keoni the Alder address list the day Alder finishes. Same for Packsaddle (Oct 16) and Tanner (Oct 22). | NW-15 | Fri Oct 23 | No change: Fri Oct 23 | 2026-10-01 | Keoni's crew programs gates from Oct 5. |
| 3 | Gary Mejia | Move Packsaddle back one week. Work Mon, Tue, Thu, Fri; keep Wed for the wave 1 host. | NW-12 | Mon Oct 5 to Thu Oct 8 | Mon Oct 12 to Fri Oct 16 | 2026-10-07 | Must be done before registers arrive Mon Oct 19. |
| 4 | Gary Mejia | Have card reader and gate rules done, ready for the assessor. | NW-14 | Mon Oct 12 to Wed Oct 14 | Wed Oct 7 to Wed Oct 14 | 2026-10-14 | Half a day of the Oct 28 and 29 visit is now yours. |
| 5 | Gary Mejia | Move Tanner to the week of Oct 19. | NW-11 | Mon Sep 28 to Thu Oct 1 | Mon Oct 19 to Thu Oct 22 | 2026-10-14 | Tier 2 request is due Oct 14. |
| 6 | Gary Mejia | Move old switch removal back one week. | NW-18 | Mon Nov 2 to Fri Nov 6 | Mon Nov 9 to Fri Nov 13 | 2026-11-06 | Technicians are on Tanner gates. |
| 7 | Gary Mejia | Do not cancel the old circuit for Nov 12. New date is Nov 23. | NW-19 | Thu Nov 12 | Mon Nov 23 | 2026-11-06 | Liftline 5 is on it until Nov 17. Carrier notice on Notices tab. |
| Gary Mejia (data center) |   |   |   |   |   |   |   |
| 8 | Gary Mejia | Re-plan wave 2 for Oct 17. File the Tier 1 request by Oct 7. | DC-19 | Sat Nov 7 to Sun Nov 8 | Sat Oct 17 to Sun Oct 18 | 2026-09-21 | Servers must be settled before ticketing, registers and snowmaking use them. |
| 9 | Gary Mejia | Start the backup and restore check with Paul now. | DC-6 | Mon Oct 12 to Mon Oct 19 | Mon Sep 21 to Fri Oct 2 | 2026-09-21 | Paul's days are free because payroll conversion moved. |
| 10 | Gary Mejia | Start the new-site build as soon as Alder prep allows; do not wait for circuits. | DC-10 | Mon Oct 12 to Fri Oct 16 | Wed Sep 23 to Tue Oct 6 | 2026-09-23 | Cabinets are due Sep 18. |
| 11 | Gary Mejia | Update the server list: PAYTRAK01, CLOCK01, RPRO01, RPRO02, DC01 and DC02 now move. See Server changes tab. | DC-19 | Sat Nov 7 to Sun Nov 8 | Sat Oct 17 to Sun Oct 18 | 2026-09-25 | It was built on go-live dates from Aug 21. Those have changed. |
| 12 | Gary Mejia | Give Finance and Shirley the new SFTP address so the bank and carriers can allow it. | DC-A3 | (new) | Wed Sep 23 to Fri Oct 9 | 2026-09-25 | No bank confirmation, no wave 2. |
| 13 | Gary Mejia | Pull both runbooks forward. | DC-12 | Wed Oct 14 to Fri Oct 16 | Mon Oct 5 to Wed Oct 7 | 2026-10-05 | Wave 2 runbook follows, Oct 8 to 13 (DC-16). |
| 14 | Gary Mejia | Pull wave 1 forward. Use both technicians on Wed night only. | DC-13 | Wed Oct 21 to Thu Oct 22 | Tue Oct 13 to Wed Oct 14 | 2026-10-07 | Proves the new site before wave 2. |
| 15 | Gary Mejia | Take BKP01 out of wave 2 and move it the Friday after. | DC-A1 | (new) | Fri Oct 23 | 2026-10-14 | Your own note says it must stay up until wave 2 is signed off. |
| 16 | Gary Mejia | Start emptying Redwood Road two days later, after Liftline 5 is off. | DC-22 | Mon Nov 16 to Thu Nov 19 | Wed Nov 18 to Fri Nov 20 | 2026-11-13 | Hand-back date does not change. |
| Keoni Hart |   |   |   |   |   |   |   |
| 17 | Keoni Hart | Rewrite step 3 of the runbook: convert the 96,000 current guests only. Load the other 335,000 in January. | GT-31 | Sat Oct 24 to Sun Oct 25 | Sat Oct 31 to Sun Nov 1 | 2026-09-25 | The trial held half the file. All of it takes 19 hours, not 9.5. See Ticketing weekend tab. |
| 18 | Keoni Hart | Ask Marketing to agree that older guest records arrive Jan 24. | GT-A3 | (new) | Sat Jan 23, 2027 to Sun Jan 24, 2027 | 2026-09-25 | Guests who come back sooner get a new record, merged in January. |
| 19 | Keoni Hart | Keep Alder gates on Oct 5 to 9, but set the six Cirque and Ridge gates on Oct 5 and 6. If snow is forecast sooner, start Fri Oct 2. | GT-19 | Mon Oct 5 to Fri Oct 9 | No change: Mon Oct 5 to Fri Oct 9 | 2026-09-28 | Technicians have Fri Oct 2 open. Get addresses from Gary Oct 1. |
| 20 | Keoni Hart | Move Packsaddle gates. | GT-20 | Mon Oct 12 to Fri Oct 16 | Mon Oct 26 to Fri Oct 30 | 2026-10-09 | Tell the lift crew. |
| 21 | Keoni Hart | Move Tanner gates, and test them Nov 9 and 10 (GT-A1). | GT-21 | Mon Oct 19 to Fri Oct 23 | Mon Nov 2 to Fri Nov 6 | 2026-10-09 | Tell the lift crew. |
| 22 | Keoni Hart | Take staff passes from PayTrak, not Halcyon. Set passes up on the 5-digit number. | GT-17 | Thu Oct 8 to Fri Oct 9 | Thu Oct 22 to Mon Oct 26 | 2026-10-09 | Matthew builds it. Numbers stay the same all season. |
| 23 | Keoni Hart | Move the rehearsal and use new user names in it. | GT-26 | Tue Oct 20 to Wed Oct 21 | Tue Oct 27 to Wed Oct 28 | 2026-10-09 | Sign-on changes on Oct 24. Tell ticketing leads. |
| 24 | Keoni Hart | Move go/no-go and cutover one week. File the Tier 1 request by Oct 21. | GT-31 | Sat Oct 24 to Sun Oct 25 | Sat Oct 31 to Sun Nov 1 | 2026-10-21 | One big change per weekend; Minh has Oct 24. |
| 25 | Keoni Hart | Keep Liftline 5 running until Nov 16. | GT-34 | Mon Nov 9 to Tue Nov 10 | Mon Nov 16 to Tue Nov 17 | 2026-11-09 | Tell Gary the hour it is off. |
| Debra Garcia |   |   |   |   |   |   |   |
| 26 | Debra Garcia | Confirm the menu and price design is finished this week. | RG-4 | Mon Aug 3 to Mon Sep 14 | Mon Aug 3 to Fri Sep 18 | 2026-09-21 | Shown as 90% on its due date. |
| 27 | Debra Garcia | Move the card assessor to Oct 28 and 29. | RG-14 | Wed Oct 14 to Thu Oct 15 | Wed Oct 28 to Thu Oct 29 | 2026-09-23 | Free only if notice goes by Sep 23. The network is not ready Oct 14. |
| 28 | Debra Garcia | Leave the install crew on Oct 19 to 28 as booked. Start day 2 of the assessor's visit at Tanner, which finishes last. | RG-17 | Tue Oct 27 to Wed Oct 28 | No change: Tue Oct 27 to Wed Oct 28 | 2026-10-05 | Sites are ready in that order. |
| 29 | Debra Garcia | Take cashiers from PayTrak, not Halcyon. Use the 5-digit number. | RG-12 | Mon Oct 12 to Wed Oct 14 | Mon Oct 19 to Wed Oct 21 | 2026-10-09 | It prints on receipts and drives tip reports. |
| 30 | Debra Garcia | Move testing, rehearsal and go/no-go one week. | RG-19 | Thu Oct 15 to Mon Oct 26 | Thu Oct 22 to Mon Nov 2 | 2026-10-09 | Tell F&amp;B and retail leads. Rehearsal Nov 5, go/no-go Nov 6. |
| 31 | Debra Garcia | Move cutover to Nov 7. File the Tier 1 request by Oct 28. | RG-26 | Sat Oct 31 to Sun Nov 1 | Sat Nov 7 to Sun Nov 8 | 2026-10-28 | Tell Finance: one set of books starts Nov 8. Resorts are closed Nov 1 to 7. |
| 32 | Debra Garcia | If ticketing, sign-on or the data center needs Nov 7, hold registers and open on RestPro. | RG-22 | Fri Oct 30 | Fri Nov 6 | 2026-11-02 | Decided on the morning of Mon Nov 2, or Oct 19 or 26 if an earlier cutover slips. |
| 33 | Debra Garcia | Keep RestPro registers labeled by outlet and on site, and the servers on, until Jan 22. | RG-28 | Mon Nov 16 | Fri Jan 22, 2027 | 2026-11-06 | Fallback for the season peak. |
| Shirley Salazar |   |   |   |   |   |   |   |
| 34 | Shirley Salazar | Stop the PayTrak extract, conversion and interface work due to start Sep 21. | PY-8 | Mon Sep 21 to Fri Sep 25 | Mon Nov 9 to Tue Nov 17 | 2026-09-21 | Paul and Matthew move to other work that day. Seasonal pay rules (PY-6) carry on. |
| 35 | Shirley Salazar | Re-plan go-live for the pay period starting Jan 11. First Halcyon payday is Fri Jan 29. | PY-27 | Mon Nov 2 | Mon Jan 11, 2027 | 2026-09-22 | The second test payroll ends Nov 4, after a Nov 2 go-live. |
| 36 | Shirley Salazar | Tell managers and the benefits team that PayTrak and the old clocks stay until Jan 10. | PY-24 | Fri Oct 23 to Tue Nov 3 | Fri Dec 11 to Thu Jan 7, 2027 | 2026-09-25 | Training moves to Dec 11 to 18. |
| 37 | Shirley Salazar | Order the PayTrak license key, and PayTrak support for January to March. | PY-A1 | (new) | Sat Oct 17 to Sun Oct 18 | 2026-10-02 | On the Notices tab, with last dates. No key, no payroll on Oct 19. |
| 38 | Shirley Salazar | Be on hand Sun Oct 18 to test PayTrak and a bank file at the new site. | PY-A1 | (new) | Sat Oct 17 to Sun Oct 18 | 2026-10-09 | Payroll processing starts the next morning. |
| 39 | Shirley Salazar | Run test payrolls on the periods Nov 16 to 29 and Nov 30 to Dec 13. | PY-19 | Mon Oct 19 to Wed Oct 21 | Mon Nov 30 to Wed Dec 2 | 2026-11-13 | Second one is PY-21, Dec 14 to 16. These include the seasonal crew. |
| 40 | Shirley Salazar | Move time clock installation. | PY-16 | Mon Oct 12 to Fri Oct 16 | Mon Nov 30 to Fri Dec 4 | 2026-11-13 | Networks are ready. Keep new clocks covered until Jan 11. |
| 41 | Shirley Salazar | Load 2027 tax tables before the Jan 1 payday run. | PY-A3 | (new) | Mon Dec 21 to Tue Dec 22 | 2026-12-09 | Ask Margaret for freeze approval at the Dec 9 board. |
| 42 | Shirley Salazar | Plan to issue 2026 W-2s from PayTrak. | PY-A5 | (new) | Wed Jan 13, 2027 to Fri Jan 29, 2027 | 2026-12-18 | Release arrives second week of January. Same three people as go-live. |
| Minh Hudson |   |   |   |   |   |   |   |
| 43 | Minh Hudson | Use Matthew from Sep 21 to point the PayTrak new-hire feed at the new directory. Switch it at cutover. | SO-A1 | (new) | Mon Sep 21 to Fri Oct 2 | 2026-09-21 | IF-003 fails on Oct 24 and Halcyon will not be there to replace it. |
| 44 | Minh Hudson | Test that feed instead of IF-021. | SO-A2 | (new) | Mon Oct 12 to Thu Oct 15 | 2026-10-12 | IF-021 moves to January (SO-12). |
| 45 | Minh Hudson | Hold go/no-go before your conference, not during it. File the Tier 1 request by Oct 14. | SO-13 | Thu Oct 22 | Mon Oct 19 | 2026-10-14 | You are away Oct 20 to 22. |
| 46 | Minh Hudson | Add MFA for seasonal staff, administrators and vendor VPN accounts. | SO-A3 | (new) | Mon Oct 19 to Wed Oct 28 | 2026-10-19 | The insurer counts every account. Vendors reach TST02 by VPN. |
| 47 | Minh Hudson | Run stabilizing to Nov 4. | SO-15 | Mon Oct 26 to Fri Oct 30 | Mon Oct 26 to Wed Nov 4 | 2026-10-26 | You have a day owed, and the assessor comes Oct 28 and 29. |
| 48 | Minh Hudson | Keep creating seasonal accounts until Dec 18. | SO-18 | Mon Oct 19 to Wed Nov 18 | Mon Oct 19 to Fri Dec 18 | 2026-11-18 | 560 more people start after Nov 22. |
| 49 | Minh Hudson | Move Halcyon sign-on setup. | PY-14 | Mon Oct 12 to Fri Oct 16 | Mon Nov 30 to Fri Dec 4 | 2026-11-30 | Frees two days in the week of Oct 12. |
| Paul, Matthew and technicians: first two weeks |   |   |   |   |   |   |   |
| 50 | Terry Bergstrom | Paul: ticketing conversion defects and the backup check. No payroll extract. | DC-6 | Mon Oct 12 to Mon Oct 19 | Mon Sep 21 to Fri Oct 2 | 2026-09-21 | Then the Liftline 7 database, Sep 28 to Oct 2. |

… (2 more rows in the original file)

**Sheet: Notices to send**

| Notices to vendors and outside parties: nothing has been sent |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In order of the last day each can go. "Last day" is when they must have it. Where the file gives no notice period I set a date and say so. |   |   |   |   |   |   |   |
| No. | To | What to say | Last day | Aim to send | Cost if late | Where the date comes from | Who sends |
| 1 | Card network assessor | Move the visit from Oct 14 and 15 to Oct 28 and 29. | 2026-09-23 | 2026-09-22 | 2500 | 21 calendar days before Oct 14. This is the day after the committee meets. | Debra Garcia |
| 2 | Carrier, order 7730-118 | Ask for written confirmation that circuits are handed over Oct 6. | 2026-09-29 | 2026-09-23 | None | My date, not the contract's. We need the answer before the Oct 1 and 2 deadlines. | Gary Mejia |
| 3 | Redwood Road Colocation | NOT RECOMMENDED. Notice to extend 90 days from Nov 30. | 2026-10-01 | Do not send | \$74,175 if sent | 60 days before Nov 30; must reach them (s. 2.4). Letting it pass is a decision. | Margaret Novak |
| 4 | Summit Rigging and Transport | Change Nov 7 and 8 to Oct 17 and 18. Add four servers. Ask them to keep Nov 7 in mind as a fallback. | 2026-10-02 | 2026-09-23 | 14300 | 15 calendar days before Oct 17. Late is 50% of \$28,600. Crew was free as of Sep 8; not checked since. | Gary Mejia |
| 5 | Halcyon | Move go-live from Nov 2 to Jan 11, 2027. This uses our one free change. | 2026-10-02 | 2026-09-23 | 22500 | 30 days before Nov 2 is Sat Oct 3. Must be in writing. | Shirley Salazar |
| 6 | PayTrak | New license key for the Traverse Point address. Order January to March support at the same time. | 2026-10-02 | 2026-09-23 | No payroll Oct 19 | 10 business days before Oct 17. If they treat Oct 12 as a holiday it is Oct 1. Key costs \$1,800. | Shirley Salazar |
| 7 | Bank, four benefits carriers, file partners | Allow our new SFTP address from Oct 17. Keep the old one until Oct 30. | 2026-10-02 | 2026-09-28 | Deposits fail | No notice period in the file. I allowed 10 business days. Needs the new address from Gary first. | Gary Mejia; Finance; Shirley Salazar |
| 8 | Liftline | Cutover moves from Oct 24 to Oct 31. Current guests only. Older records Jan 23. Book support to Nov 13. | 2026-10-02 | 2026-09-23 | Not known | The contract summary has no Liftline terms. Check the contract before sending. | Keoni Hart |
| 9 | Traverse Point Data Center | Access for wave 1 (nights of Oct 13 and 14), wave 2 (Oct 17 and 18) and Oct 23. | 2026-10-02 | 2026-09-28 | None | No notice period in the file. My date. | Gary Mejia |
| 10 | Canyon Rim POS | Install dates stay. Cutover moves from Oct 31 to Nov 7; testing Oct 22 to Nov 2; support to Nov 20. | 2026-10-05 | 2026-09-23 | 6400 | 10 business days before Oct 19, and only if install dates change. After this they are fixed. | Debra Garcia |
| 11 | Summit Rigging and Transport | Only if Oct 17 is missed: go back to Nov 7 and 8. | 2026-10-23 | If needed | 14300 | 15 calendar days before Nov 7. Crew must still be free. | Gary Mejia |
| 12 | Cyber insurer or broker | MFA evidence for every account. If sign-on slipped on Oct 24, tell them before Nov 1. | 2026-10-30 | 2026-10-30 | Ransomware cover | Policy renews Sun Nov 1. | Minh Hudson |
| 13 | Carrier | Disconnect the old Redwood Road circuit on Nov 23. | 2026-11-06 | 2026-11-02 | None stated | 10 business days before Nov 23, leaving out Nov 11. | Gary Mejia |
| 14 | PayTrak | Support order for January to March, if not already placed. | 2026-11-30 | 2026-09-23 | No 2027 tax tables or W-2s | Contract summary: order by Nov 30. \$41,000. | Shirley Salazar |
| Requests to our own change board (meets Wednesdays 14:00) |   |   |   |   |   |   |   |
| No. | Change | Window | Last day |   | Tier | Notes | Who files |
| 1 | Alder switches | Mon Sep 28 to Thu Oct 1 | 2026-09-23 |   | 2 | The board meets that day. | Gary Mejia |
| 2 | Data center wave 2 | Sat Oct 17 to Mon Oct 19 | 2026-10-07 |   | 1 | Carrier handover should be known the day before. | Gary Mejia |
| 3 | Packsaddle switches; wave 1 | Oct 12 to 16 | 2026-10-07 |   | 2 | Two requests. | Gary Mejia |
| 4 | Sign-on | Sat Oct 24 to Mon Oct 26 | 2026-10-14 |   | 1 |   | Minh Hudson |
| 5 | Tanner switches; BKP01 | Oct 19 to 23 | 2026-10-14 |   | 2 | Two requests. | Gary Mejia |
| 6 | Ticketing | Sat Oct 31 to Mon Nov 2 | 2026-10-21 |   | 1 |   | Keoni Hart |
| 7 | Registers | Sat Nov 7 to Mon Nov 9 | 2026-10-28 |   | 1 | File it even if Nov 7 may be needed as the reserve. | Debra Garcia |
| 8 | 2027 tax tables in PayTrak | Mon Dec 21 to Tue Dec 22 | 2026-12-09 |   | 2 | In the freeze. Needs CIO approval. | Shirley Salazar |
| 9 | Payroll | Sat Jan 9 to Mon Jan 11, 2027 | 2026-12-30 |   | 1 |   | Shirley Salazar |
| 10 | Older guest records | Sat Jan 23 to Mon Jan 25, 2027 | 2027-01-13 |   | 1 |   | Keoni Hart |

**Sheet: Options and cost**

| Cost of the plan, and the options I tested |   |   |   |
|---|---|---|---|
| Blue figures are from the contract summary. Everything else is calculated from them. |   |   |   |
| Contract figures |   |   |   |
| Redwood Road, monthly charge | 21500 |   |   |
| Extension rate (90 days = 3 months, payable in full) | 1.15 |   |   |
| Rate if we stay with no extension, per month or part | 2 |   |   |
| Movers' fee | 28600 |   |   |
| Movers' short-notice surcharge | 0.5 |   |   |
| PayTrak support, January to March | 41000 |   |   |
| PayTrak new license key | 1800 |   |   |
| Halcyon, monthly from Nov 1 | 14800 |   |   |
| Halcyon late-change charge | 22500 |   |   |
| Traverse Point, monthly from Oct 1 | 17900 |   |   |
| Assessor late rebooking | 2500 |   |   |
| Canyon Rim install change, late | 6400 |   |   |
| New money this plan needs |   |   |   |
| Item | Amount |   | Notes |
| PayTrak support, January to March | 41000 |   | Not in the budget. Payroll plan: "No PayTrak costs budgeted after December." |
| PayTrak license key for the new address | 1800 |   | No budget line found in the files. |
| Moving vendor dates, if every notice goes on time | 0 |   | Movers, Halcyon, assessor, Canyon Rim. |
| Total new money | 42800 |   |   |
| Already committed: Halcyon for November and December while not live | 29600 |   | Payable whatever we decide, so not new money. But it buys nothing until January. |
| Added if all late-notice charges apply | 39300 |   | Assessor, movers and Halcyon. Canyon Rim dates do not change. |
| What if the data center move slides instead? |   |   |   |
|   | This plan (Oct 17) | Slide it past the freeze | Why |
| Redwood Road past Nov 30 | 0 | 74175 | One 90-day extension, to Feb 28. Notice must reach them by Oct 1. |
| PayTrak support | 41000 | 41000 | Still needed. Sliding the move does not rescue Nov 2 for payroll. |
| PayTrak license key | 1800 | 0 | Saved only if PayTrak is finished before Feb 28. |
| Total new money | 42800 | 115175 |   |
| Extra cost of sliding |   | 72375 |   |
| If we slide and miss the Oct 1 notice (Dec and Jan at double rent) |   | 86000 | Instead of the extension. They may also cut power on 10 days' notice, in the holiday peak. Each further month adds \$43,000. |
| Guests affected? | No. Resorts are closed. | Yes. | The servers that move run ticketing, registers and the web store. In January that means a ski-season Sunday without them. |
| Paul and Gary's workload | Fits | Little help | Paul would save 4.5 days. The overload comes from payroll and ticketing landing together, and technicians being in two places. |
| Every weekend for the data center move |   |   |   |
| Weekend | Works? |   | Why |
| Oct 3 | No |   | Circuits are due Oct 6. |
| Oct 10 | No |   | Pass price blackout. |
| Oct 17 | Yes |   | Circuits tested Oct 8, movers free, resorts closed, nothing new live yet. |
| Oct 24 | No |   | Movers booked. Needed for sign-on. |
| Oct 31 | No |   | Only if ticketing moves to Nov 7, which leaves no reserve before opening. |
| Nov 7 (current plan) | Fallback |   | Moves live ticketing 12 days before opening, with no weekend after it. |
| Nov 14 to Jan 3 | No |   | Winter freeze. |
| Jan 9 and later | No |   | Needs the Redwood Road extension and a Sunday without ticketing. |
| Can payroll stay on November 2? |   |   |   |
| Option | Works? |   | Why |
| Go live Nov 2 as planned | No |   | The second test payroll covers Oct 19 to Nov 1. It runs Nov 2 to 4 and is signed off Nov 5, after go-live. |
| Go live Nov 2 after one test payroll | Not advised |   | That test (Oct 5 to 18) has no seasonal staff in it. The first live payday would be Nov 20, opening day, with about 2,560 people to pay. It would also take Oct 31 from ticketing. |
| Run both tests earlier (Sep 21 to Oct 4, and Oct 5 to 18) | No |   | Data is first converted Oct 1 and seasonal pay rules finish Oct 2. Paul would need 4 and 4.5 days in weeks where he has 3.5. Neither test would include seasonal staff. |
| Go live Nov 16, Nov 30, Dec 14 or Dec 28 | No |   | Winter freeze. |
| Go live Jan 11, 2027 | Yes |   | First pay period after the freeze. Two full test payrolls with the seasonal crew. PayTrak support covers the gap. |
| Go live Jan 25, 2027 | Possible |   | One more payday on PayTrak for no gain. A fallback if January goes badly; it would likely need a second date change from Halcyon. |
| Registers: November 7 or January? |   |   |   |
| Option | Works? |   | Why |
| Nov 7 | Yes, if the first three land |   | Cashiers train on the new system Nov 9 to 19. Staff have the days. RestPro is kept as a true fallback. |
| January | Fallback |   | RestPro is on support to June 30, 2027. It works, with charge-to-pass re-pointed, but cannot take mobile wallets. Cashiers would learn two systems in one season. |

**Sheet: Ticketing weekend**

| Why the guest file must be split |   |   |   |
|---|---|---|---|
| The runbook used 9.5 hours for converting guests. That was the time for trial 2, which held only half the file (source file "s50", 215,500 of 431,000 records). Figures are from the trial log. |   |   |   |
| What the trials show |   |   |   |
|   | Trial 1, Aug 12 | Trial 2, Sep 9 | Notes |
| Records converted | 107750 | 215500 | Sum of total\_rows |
| Share of the 431,000 records | 0.25 | 0.5 |   |
| Hours taken | 4.6 | 9.5 | First start to last finish |
| Records per hour | 23423.9 | 22684.2 | Trial 2 rate used below. It is the slower one. |
| The weekend, hour by hour |   |   |   |
| Step | All 431,000 | 96,000 current only | Who |
| 1. Stop sales, final extract from Liftline 5 | 1.5 | 1.5 | Liftline |
| 2. Full backup of both systems | 2.5 | 2.5 | Paul |
| 3. Convert guests and passes | 19 | 4.232 | Paul, Liftline |
| 4. Reconcile counts and balances | 4 | 4 | Paul, ticketing leads |
| 5. Switch web store and interfaces | 3.5 | 3.5 | Matthew |
| 6. Test: sell, print, scan, refund | 3 | 3 | Ticketing leads |
| 7. Sign-off and open sales | 1 | 1 | Keoni |
| Total hours | 34.5 | 19.732 |   |
| Hours to go back to Liftline 5 | 7 | 7 | Runbook step R1 |
| Window, Sat 18:00 to Mon 05:00 (Oct 31 has an extra hour) | 36 | 36 | Normal weekend is 35 hours |
| Hours to spare after allowing for going back | -5.5 | 9.268 | Below zero means we could not recover by Monday 05:00. |
| • Expected finish: about 12:45 on Sunday, Nov 1, if every step runs to time. |   |   |   |
| • Last moment to decide to go back: Sunday 22:00. |   |   |   |
| • The 335,000 older records (about 14.8 hours) load on the nights of Jan 23 and 24, paused while lifts are running. |   |   |   |
| • Why splitting is safe: both trials converted current guests and older guests in separate batches, current first. |   |   |   |
| • Confirm the 4.2 hours at the rehearsal on Oct 27 and 28. If it runs over 10 hours, hold the go/no-go and ask why. |   |   |   |

**Sheet: Server changes**

| Data center server list: what changes |   |   |   |   |
|---|---|---|---|---|
| The list in the data center plan was built on the other projects' dates as of Aug 21. Servers not shown here keep their wave. |   |   |   |   |
| Server | Role | Current plan | New plan | Why |
| PAYTRAK01 | PayTrak payroll and HR | Retire in place by Nov 30 | Move in wave 2 with new license key | Payroll stays on it until Jan 10, then W-2s. |
| CLOCK01 | Time clock collector | Retire in place by Nov 30 | Move in wave 2 | Same. Old clocks hold punches for 14 days, so a weekend off loses nothing. |
| RPRO01 | RestPro registers | Retire in place | Move in wave 2, keep to Jan 22 | Live until Nov 7, then our fallback. |
| RPRO02 | RestPro reporting | Retire in place | Move in wave 2, keep to Jan 22 | Same. |
| DC01 | HQ directory (virtual) | Retire in place | Move in wave 1 | It runs on a host that moves, so it cannot stay behind. Staff sign in with it until Oct 24. Retire Nov 9 to 11. |
| DC02 | HQ directory (virtual) | Retire in place | Move in wave 2 | Same. Moving the two on different nights keeps one always on. Confirm which host each is on. |
| BKP01 | Backup server | Wave 2 | Move on its own, Fri Oct 23 | Must stay up at Redwood Road until wave 2 is signed off. |
| LL5APP01 | Liftline 5 application | Retire in place, off before the move | Retire in place Nov 16 to 17 | Still live on Oct 17. Runs at Redwood Road over the old circuit. |
| LL5DB01 | Liftline 5 database | Retire in place, off before the move | Retire in place Nov 16 to 17 | Same. |
| TRDC01 | Tanner Ridge directory | Retire in place | No change | Assumed to sit at Tanner Ridge. If it is at Redwood Road, it stays until Nov 11. |
| SQLPRD02 | Liftline 7, TallyPoint, web store databases | Wave 2, after both go live | Wave 2, before either goes live | The main reason for moving early. The current web store is down for the move weekend. |
| SFTP01 | File exchange with banks | Wave 2 | Wave 2; outside parties told first | Bank and partners check our address. |

**Sheet: Load detail**

| Load detail: which task uses whose days, week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds the Load tab. Each row adds up to the days in the plan (or, for added tasks, the interface register or my estimate). "Later" is work after Jan 24. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | ID | Task | Work days | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | 2026-11-23 | 2026-11-30 | 2026-12-07 |
| Paul Mendoza | GT-12 | Correct conversion defects from trial 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | DC-6 | Backup and restore check, all databases | 1.5 | 0.75 | 0.75 |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | GT-13 | Build Liftline 7 production database on SQLPRD02 | 2.5 |   | 2.5 |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | GT-24 | User acceptance test | 1.5 |   |   | 0.75 | 0.75 |   |   |   |   |   |   |   |   |
| Paul Mendoza | RG-8 | Build TallyPoint production database on SQLPRD02 | 1 |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | RG-9 | Load items, prices and opening stock | 1 |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Paul Mendoza | DC-16 | Wave 2 runbook and walk-through | 1 |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Paul Mendoza | DC-13 | Wave 1 move, two weeknights | 0.5 |   |   |   | 0.5 |   |   |   |   |   |   |   |   |
| Paul Mendoza | DC-20 | Stabilize after wave 2 | 1.5 |   |   |   |   | 1.5 |   |   |   |   |   |   |   |
| Paul Mendoza | RG-19 | User acceptance test | 0.5 |   |   |   |   |   | 0.5 |   |   |   |   |   |   |
| Paul Mendoza | GT-26 | Cutover rehearsal on the production servers | 2 |   |   |   |   |   | 2 |   |   |   |   |   |   |
| Paul Mendoza | GT-32 | Early-life support | 1.5 |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |
| Paul Mendoza | RG-21 | Cutover rehearsal | 1 |   |   |   |   |   |   | 1 |   |   |   |   |   |
| Paul Mendoza | RG-27 | Early-life support | 1.5 |   |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |
| Paul Mendoza | PY-8 | Map and extract employee data from PayTrak | 2 |   |   |   |   |   |   |   | 0.75 | 1.25 |   |   |   |
| Paul Mendoza | PY-9 | First full conversion | 2 |   |   |   |   |   |   |   |   | 0.5 | 1.5 |   |   |
| Paul Mendoza | PY-19 | Parallel 1, pay period Oct 5 to 18<br>Now: pay period Nov 16 to 29 | 0.5 |   |   |   |   |   |   |   |   |   |   | 0.5 |   |
| Paul Mendoza | PY-20 | Resolve parallel 1 differences | 1 |   |   |   |   |   |   |   |   |   |   | 0.5 | 0.5 |
| Paul Mendoza | PY-21 | Parallel 2, pay period Oct 19 to Nov 1<br>Now: pay period Nov 30 to Dec 13 | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-A3 | Load 2027 tax tables into PayTrak | 0.25 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-A6 | Early-life support, Halcyon | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-A5 | 2026 W-2s from PayTrak | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | GT-A2 | Prepare load of older guest records | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-28 | First live payroll, paid Nov 20<br>Now: paid Jan 29, 2027 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-29 | Copy PayTrak history to reporting database | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-15 | Web store interface to Liftline 7 (IF-011) | 3.5 | 2.5 | 1 |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | SO-A1 | Re-point new-hire feed from PayTrak to the new directory (IF-003) | 2.5 | 1.25 | 1.25 |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | SO-9 | Reconnect 11 applications to new sign-on | 1.5 |   | 1 | 0.5 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-16 | Nightly revenue posting to Finance (IF-012) | 1.5 |   | 0.75 | 0.75 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-24 | User acceptance test | 1.5 |   |   | 0.75 | 0.75 |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-10 | Pass lookup and charge-to-pass (IF-017) | 2 |   |   | 1.25 | 0.75 |   |   |   |   |   |   |   |   |
| Matthew Stone | DC-16 | Wave 2 runbook and walk-through | 0.5 |   |   | 0.5 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | DC-17 | Update interface connection points | 1 |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-11 | Daily sales posting to Finance (IF-018) | 1 |   |   |   | 0.5 | 0.5 |   |   |   |   |   |   |   |
| Matthew Stone | GT-25 | Fix and retest | 1 |   |   |   |   | 1 |   |   |   |   |   |   |   |
| Matthew Stone | RG-12 | Cashier number and sign-on load (IF-022)<br>Now: from PayTrak (IF-005) | 1 |   |   |   |   | 1 |   |   |   |   |   |   |   |
| Matthew Stone | GT-17 | Staff pass load (IF-023)<br>Now: from PayTrak (IF-004) | 1 |   |   |   |   | 0.25 | 0.75 |   |   |   |   |   |   |
| Matthew Stone | RG-19 | User acceptance test | 1.5 |   |   |   |   |   | 1.5 |   |   |   |   |   |   |
| Matthew Stone | GT-26 | Cutover rehearsal on the production servers | 0.5 |   |   |   |   |   | 0.5 |   |   |   |   |   |   |
| Matthew Stone | GT-32 | Early-life support | 1.5 |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |
| Matthew Stone | RG-A1 | Re-point RestPro pass lookup to Liftline 7 (IF-007) | 1.5 |   |   |   |   |   |   | 1.5 |   |   |   |   |   |
| Matthew Stone | RG-21 | Cutover rehearsal | 0.5 |   |   |   |   |   |   | 0.5 |   |   |   |   |   |
| Matthew Stone | RG-27 | Early-life support | 1.5 |   |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |
| Matthew Stone | PY-10 | Bank direct deposit file (IF-024) | 2 |   |   |   |   |   |   |   | 1 | 1 |   |   |   |
| Matthew Stone | PY-11 | Labor posting to Finance (IF-025) | 2 |   |   |   |   |   |   |   |   | 0.75 | 1.25 |   |   |
| Matthew Stone | PY-19 | Parallel 1, pay period Oct 5 to 18<br>Now: pay period Nov 16 to 29 | 0.5 |   |   |   |   |   |   |   |   |   |   | 0.5 |   |
| Matthew Stone | PY-12 | Worker files to directory, registers and gates (IF-021, 022, 023) | 3.5 |   |   |   |   |   |   |   |   |   |   | 1.75 | 1.75 |
| Matthew Stone | PY-20 | Resolve parallel 1 differences | 1 |   |   |   |   |   |   |   |   |   |   | 0.5 | 0.5 |
| Matthew Stone | PY-13 | Benefits carrier files (IF-026) | 1.5 |   |   |   |   |   |   |   |   |   |   |   | 0.5 |
| Matthew Stone | PY-A4 | Match each PayTrak number to its Halcyon number and test all three feeds | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-A6 | Early-life support, Halcyon | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-28 | First live payroll, paid Nov 20<br>Now: paid Jan 29, 2027 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-7 | HQ failover test and install prep | 2.5 | 2.5 |   |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-10 | Pre-configure resort switch kits | 0.5 | 0.5 |   |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | DC-10 | New-site network and firewall build | 1.5 | 0.75 |   | 0.75 |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-13 | Alder Basin: replace switches, change addresses | 3 |   | 3 |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | DC-12 | Wave 1 runbook | 0.5 |   |   | 0.5 |   |   |   |   |   |   |   |   |   |

… (40 more rows and more columns in the original file)

**Sheet: Load, current plans**

| Load detail if the six plans ran as written |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each task's days spread evenly across its working days, as first published. Used only for the comparison on the Load tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person | ID | Task | Work days | 2026-09-21 | 2026-09-28 | 2026-10-05 | 2026-10-12 | 2026-10-19 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | 2026-11-23 | 2026-11-30 | 2026-12-07 |
| Paul Mendoza | GT-12 | Correct conversion defects from trial 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-8 | Map and extract employee data from PayTrak | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | GT-13 | Build Liftline 7 production database on SQLPRD02 | 2.5 |   | 2.5 |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | PY-9 | First full conversion | 2 |   | 2 |   |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | GT-24 | User acceptance test | 1.5 |   |   | 0.75 | 0.75 |   |   |   |   |   |   |   |   |
| Paul Mendoza | RG-8 | Build TallyPoint production database on SQLPRD02 | 1 |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Paul Mendoza | RG-9 | Load items, prices and opening stock | 1 |   |   | 0.4 | 0.6 |   |   |   |   |   |   |   |   |
| Paul Mendoza | DC-6 | Backup and restore check, all databases | 1.5 |   |   |   | 1.25 | 0.25 |   |   |   |   |   |   |   |
| Paul Mendoza | RG-19 | User acceptance test | 0.5 |   |   |   | 0.125 | 0.3125 | 0.0625 |   |   |   |   |   |   |
| Paul Mendoza | PY-19 | Parallel 1, pay period Oct 5 to 18 | 0.5 |   |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Paul Mendoza | GT-26 | Cutover rehearsal on the production servers | 2 |   |   |   |   | 2 |   |   |   |   |   |   |   |
| Paul Mendoza | DC-13 | Wave 1 move, two weeknights | 0.5 |   |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Paul Mendoza | PY-20 | Resolve parallel 1 differences | 1 |   |   |   |   | 0.5 | 0.5 |   |   |   |   |   |   |
| Paul Mendoza | GT-32 | Early-life support | 1.5 |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |   |
| Paul Mendoza | DC-16 | Wave 2 runbook and walk-through | 1 |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Paul Mendoza | RG-21 | Cutover rehearsal | 1 |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Paul Mendoza | RG-27 | Early-life support | 1.5 |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |
| Paul Mendoza | PY-21 | Parallel 2, pay period Oct 19 to Nov 1 | 0.5 |   |   |   |   |   |   | 0.5 |   |   |   |   |   |
| Paul Mendoza | DC-20 | Stabilize after wave 2 | 1.5 |   |   |   |   |   |   |   | 1.5 |   |   |   |   |
| Paul Mendoza | PY-29 | Copy PayTrak history to reporting database | 2 |   |   |   |   |   |   |   | 1.25 | 0.75 |   |   |   |
| Paul Mendoza | PY-28 | First live payroll, paid Nov 20 | 1 |   |   |   |   |   |   |   |   | 1 |   |   |   |
| Matthew Stone | GT-15 | Web store interface to Liftline 7 (IF-011) | 3.5 | 2.1875 | 1.3125 |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-10 | Bank direct deposit file (IF-024) | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-10 | Pass lookup and charge-to-pass (IF-017) | 2 |   | 1.25 | 0.75 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-11 | Labor posting to Finance (IF-025) | 2 |   | 2 |   |   |   |   |   |   |   |   |   |   |
| Matthew Stone | SO-9 | Reconnect 11 applications to new sign-on | 1.5 |   | 0.9375 | 0.5625 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-16 | Nightly revenue posting to Finance (IF-012) | 1.5 |   | 0.6 | 0.9 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-24 | User acceptance test | 1.5 |   |   | 0.75 | 0.75 |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-12 | Worker files to directory, registers and gates (IF-021, 022, 023) | 3.5 |   |   | 3.5 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | GT-17 | Staff pass load (IF-023) | 1 |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-11 | Daily sales posting to Finance (IF-018) | 1 |   |   | 0.4 | 0.6 |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-12 | Cashier number and sign-on load (IF-022) | 1 |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Matthew Stone | PY-13 | Benefits carrier files (IF-026) | 1.5 |   |   |   | 1.5 |   |   |   |   |   |   |   |   |
| Matthew Stone | RG-19 | User acceptance test | 1.5 |   |   |   | 0.375 | 0.9375 | 0.1875 |   |   |   |   |   |   |
| Matthew Stone | GT-25 | Fix and retest | 1 |   |   |   |   | 1 |   |   |   |   |   |   |   |
| Matthew Stone | PY-19 | Parallel 1, pay period Oct 5 to 18 | 0.5 |   |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Matthew Stone | GT-26 | Cutover rehearsal on the production servers | 0.5 |   |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Matthew Stone | PY-20 | Resolve parallel 1 differences | 1 |   |   |   |   | 0.5 | 0.5 |   |   |   |   |   |   |
| Matthew Stone | GT-32 | Early-life support | 1.5 |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |   |
| Matthew Stone | DC-16 | Wave 2 runbook and walk-through | 0.5 |   |   |   |   |   | 0.5 |   |   |   |   |   |   |
| Matthew Stone | RG-21 | Cutover rehearsal | 0.5 |   |   |   |   |   | 0.5 |   |   |   |   |   |   |
| Matthew Stone | DC-17 | Update interface connection points | 1 |   |   |   |   |   |   | 1 |   |   |   |   |   |
| Matthew Stone | RG-27 | Early-life support | 1.5 |   |   |   |   |   |   | 0.75 | 0.75 |   |   |   |   |
| Matthew Stone | PY-28 | First live payroll, paid Nov 20 | 1 |   |   |   |   |   |   |   |   | 1 |   |   |   |
| Gary Mejia | NW-7 | HQ failover test and install prep | 2.5 | 2.5 |   |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-10 | Pre-configure resort switch kits | 0.5 | 0.5 |   |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-11 | Tanner Ridge: replace switches, change addresses | 2 |   | 2 |   |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-12 | Packsaddle: replace switches, change addresses | 2.5 |   |   | 2.5 |   |   |   |   |   |   |   |   |   |
| Gary Mejia | DC-9 | Circuit acceptance test | 1 |   |   | 1 |   |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-14 | Firewall rules for gates and card readers | 1 |   |   |   | 1 |   |   |   |   |   |   |   |   |
| Gary Mejia | DC-10 | New-site network and firewall build | 1.5 |   |   |   | 1.5 |   |   |   |   |   |   |   |   |
| Gary Mejia | DC-12 | Wave 1 runbook | 0.5 |   |   |   | 0.5 |   |   |   |   |   |   |   |   |
| Gary Mejia | NW-13 | Alder Basin: replace switches, change addresses | 3 |   |   |   |   | 3 |   |   |   |   |   |   |   |
| Gary Mejia | DC-13 | Wave 1 move, two weeknights | 0.5 |   |   |   |   | 0.5 |   |   |   |   |   |   |   |
| Gary Mejia | NW-16 | Wireless survey and tuning, base lodges | 1 |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Gary Mejia | DC-16 | Wave 2 runbook and walk-through | 1 |   |   |   |   |   | 1 |   |   |   |   |   |   |
| Gary Mejia | DC-20 | Stabilize after wave 2 | 1 |   |   |   |   |   |   |   | 1 |   |   |   |   |

… (28 more rows and more columns in the original file)

## Steering\_Committee\_Memo\_Sept\_22.docx

[Open the file](output/Steering_Committee_Memo_Sept_22.docx) · Word document, 40 KB

**To:** Steering Committee, for the meeting of Tuesday, September 22, 2026  
**From:** Terry Bergstrom, Manager, Information Systems  
**Through:** Margaret Novak, Chief Information Officer  
**Date:** September 18, 2026

Five of the six fall systems will be live by Monday, November 9, eleven days before opening day. The sixth, payroll, should move from November 2 to January 11. Opening day does not move. The plan uses our own staff with no overtime, and it needs **\$42,800** that is not in the budget. We need four decisions from you on September 22. The first vendor deadline is the next day.

#### When each system goes live

| **System**                  | **Planned**                     | **New date**     | **What you will notice**                                                                                       |
|-----------------------------|---------------------------------|------------------|----------------------------------------------------------------------------------------------------------------|
| Network                     | HQ Sep 26–27; resorts by Oct 22 | **Same**         | Nothing for guests. Alder Basin is now done first, by Oct 1.                                                   |
| Data center move            | Nov 7–8                         | **Oct 17–18**    | Web store and pass sales are closed from 6 p.m. Saturday until early Monday.                                   |
| Staff sign-on               | Oct 24–25                       | **Same**         | Everyone has a new user name and a second sign-in step from Monday, Oct 26.                                    |
| Gates and ticketing         | Oct 24–25                       | **Oct 31–Nov 1** | Sales close at 6 p.m. Saturday and reopen Sunday afternoon.                                                    |
| Registers                   | Oct 31–Nov 1                    | **Nov 7–8**      | Cashiers train on the new registers from Nov 9, as planned.                                                    |
| Payroll, HR and time clocks | Nov 2                           | **Jan 11, 2027** | Staff stay on the current payroll and clocks through the holidays. First payday from the new system is Jan 29. |

#### What moves, and why

The six plans were written separately. Together they put two major changes on the same weekend twice, against our own policy, and booked the two field technicians at two resorts at once. Our database and integration specialists also had more work than days. Moving four dates, and doing Alder Basin first, fixes this.

**Payroll moves to January 11.** You were told November 2, and we looked hard for a way to keep it. The plan calls for two test payrolls before we switch, but the second does not finish until November 4. Going live after one test would mean trusting it before it had ever paid seasonal staff. The first real payday would then be opening day, for about 2,560 people. System changes are frozen from November 13 to January 4, so January 11 is the first pay period we can use. Both tests will then include the seasonal crew.

**The data center move comes forward three weeks.** It looks like the natural thing to delay, because guests never see the building. But the servers in it run ticketing, registers and the web store. On October 17 the resorts are closed and the new systems are not yet live. If the move slips past November 7, the freeze pushes it into January. That would cost \$74,175 to stay at the old site, and take ticketing and registers down on a ski-season Sunday. It would not save the November 2 payroll date either.

**Ticketing moves one week.** Sign-on needs October 24 because our cyber insurance renews on November 1, and cover for ransomware depends on it. We also found that moving all 431,000 guest records would take 19 hours, not the 9.5 planned, which leaves no time to recover if something fails. We will move the 96,000 guests with a current pass or unused ticket first. The other 335,000 past guests follow on January 23 and 24.

**Registers move one week,** because charging food to a pass needs the new ticketing system running first. November 7 is the last weekend before the freeze.

#### What it costs

| **Item**                                             | **Amount**     | **Notes**                                              |
|------------------------------------------------------|----------------|--------------------------------------------------------|
| Current payroll vendor, support for January to March | \$41,000       | Needed for 2027 tax tables and 2026 W-2s               |
| Current payroll license at the new data center       | \$1,800        | The license is tied to the server's address            |
| **New money needed**                                 | **\$42,800**   | Delaying the data center instead would total \$115,175 |
| Late charges if we miss notice dates                 | up to \$39,300 | Avoided if notices go out by the dates below           |

We also pay the new payroll vendor \$14,800 a month from November 1, live or not. That is already committed, but about \$29,600 of it will buy nothing before January.

#### Main risks

| **Risk**                                                                                                       | **What we are doing**                                                                | **If it happens**                                                                                                                               |
|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| The carrier has not confirmed the new data center's lines for October 6                                        | Asking for written confirmation by September 29                                      | Data center moves on November 7, and registers wait                                                                                             |
| Ticketing, sign-on or the data center misses its weekend                                                       | A pilot or trial run, and a go/no-go decision, before each one                       | It takes a later weekend, ending with November 7. Registers give up that date, and we open on the current registers with charge-to-pass working |
| Two specialists, in databases and integration, have no backup. Both are close to full from now to mid-November | Day-by-day workload plan, and no other work given to them                            | Losing either one for a week stops a cutover. Registers would be the first to wait                                                              |
| Snow closes the upper road at Alder Basin, as early as October 12 in past years                                | Top-of-mountain switches go in September 28, and the six upper gates October 5 and 6 | Those lifts would open with handheld scanners, which cannot carry a holiday weekend                                                             |
| Some accounts lack the second sign-in step on November 1                                                       | Adding seasonal staff, administrators and vendors, who were not in the plan          | Ransomware cover is in doubt. We would tell the insurer before November 1                                                                       |

#### What we need you to decide

| **Decision**                                                                    | **Decide by**                    | **Why then**                                                                                                                                                                                                           |
|---------------------------------------------------------------------------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Move payroll to January 11 and fund \$42,800.**                            | September 22. Latest October 2.  | The vendor needs written notice by October 2. After that the change costs \$22,500. We get one free change.                                                                                                            |
| **2. Move the data center on October 17, and do not extend the old site.**      | September 22. Latest October 1.  | Movers need notice by October 2, or pay \$14,300 more. The right to extend the old site ends October 1. If both October 17 and November 7 fail, we pay \$43,000 a month and could lose power there on 10 days' notice. |
| **3. Agree now that registers give way if an earlier system needs November 7.** | September 22. Latest October 16. | The choice would otherwise be made overnight on a cutover weekend. The current registers are supported to June 2027, but cannot take mobile wallets.                                                                   |
| **4. Accept that past guests' records arrive January 24.**                      | September 22. Latest October 9.  | The ticketing team must rewrite its cutover steps before its rehearsal. A past guest who buys before then gets a new record, merged later.                                                                             |

One notice cannot wait past **September 23**: moving the outside card security test to October 28, which is free until then and \$2,500 after. We also ask each department head to have all year-round staff enrolled for the second sign-in step by **October 16**.
