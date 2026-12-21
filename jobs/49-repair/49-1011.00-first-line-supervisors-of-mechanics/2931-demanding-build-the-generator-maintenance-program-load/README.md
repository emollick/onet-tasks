# Build the generator maintenance program load file

[All jobs](../../../README.md) › [Repair](../../README.md) › [First-Line Supervisors of Mechanics, Installers, and Repairers](../README.md) › demanding assignment for O\*NET task 2931

> **O\*NET task:** Develop or implement electronic maintenance programs or computer information management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a small generator service company's records into a ready-to-import maintenance program for 23 machines, with a two-page memo to the owner. |
|:---|:---|
| Employer (invented) | Islais Creek Standby Power, Inc., San Francisco, CA |
| To hand over | Excel import workbook on the vendor template and a Word memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **45 minutes**, so 97.3% of a person's time is saved (three judges: 32 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Madison Ryan <madison@islaiscreekpower.com>  
> **To:** Wei Meyer <wei@islaiscreekpower.com>  
> **Date:** Tuesday, July 14, 2026, 12:52 PM  
> **Subject:** FW: WrenchLedger, they need our file Friday
>
> Wei, this one's yours. I'm between the Potrero walkthrough and the insurance people so this is quick.
>
> I need the PM program built in their template, the whole fleet, ready to send. We go live Monday August 3 and after that the spreadsheet is dead, so whatever isn't in the new system isn't getting done.
>
> If we owe it to a customer, it goes in. If it needs doing and nobody is paying us for it, load it switched off and tell me, I'll have that conversation. I am not buying the next plan up.
>
> The job plans matter. Aaron should be able to do a visit on his own off the work order without calling Arthur.
>
> Two things back by Thursday night:
>
> 1. The load file, .xlsx, on their template
> 2. A memo to me, Word, two pages at the most. Where each machine that has a problem stands and what we do about it, where you went a different way from George's sheet and why, and which customers I have to call and what I'm asking them for. If something has to happen before August 3, put that first.
>
> I'll read the memo on my phone. George sends the file Friday morning without looking at it so it has to be right.
>
> Madison
>
> ---------- Forwarded message ----------  
> **From:** George Morrison <george@islaiscreekpower.com>  
> **To:** Madison Ryan <madison@islaiscreekpower.com>  
> **Date:** Tuesday, July 14, 2026, 9:20 AM  
> **Subject:** WrenchLedger, they need our file Friday
>
> Madison,
>
> WrenchLedger has us down for Friday the 17th. We're on the Crew plan. They check the file by machine and bounce the whole thing if any of it breaks their rules, and the next slot is September.
>
> Everything I have is in the folder:
>
> - their import guide and the blank template
> - my PM tracker
> - every ticket since January 2023, exported Friday
> - Jeffrey and Aaron's unit survey from June
> - this year's run log with the outages and the sheets customers send in
> - the air permits
> - your scope summary for the service agreements
> - Arthur's interval sheet, and his email about the new system
>
> July monthlies are all done and in the export, so the first ones in the new system are August.
>
> George

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Arthur\_re\_new\_system.eml](inputs/Arthur_re_new_system.eml) · email, 2 KB
- [PM\_tracker\_current.xlsx](inputs/PM_tracker_current.xlsx) · Excel workbook, 9 KB
- [WrenchLedger\_import\_guide\_v6.2.pdf](inputs/WrenchLedger_import_guide_v6.2.pdf) · PDF, 6 KB
- [WrenchLedger\_import\_template.xlsx](inputs/WrenchLedger_import_template.xlsx) · Excel workbook, 9 KB
- [air\_permits\_all\_sites.pdf](inputs/air_permits_all_sites.pdf) · PDF, 20 KB
- [run\_log\_2026.xlsx](inputs/run_log_2026.xlsx) · Excel workbook, 10 KB
- [service\_agreements\_scope\_by\_site.docx](inputs/service_agreements_scope_by_site.docx) · Word document, 39 KB
- [service\_tickets\_export\_2023-01\_to\_2026-07-10.csv](inputs/service_tickets_export_2023-01_to_2026-07-10.csv) · CSV table, 150 KB
- [shop\_interval\_sheet\_rev\_2026-03.pdf](inputs/shop_interval_sheet_rev_2026-03.pdf) · PDF, 4 KB
- [unit\_survey\_June\_2026.xlsx](inputs/unit_survey_June_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_PM\_program\_WrenchLedger.docx](output/Memo_PM_program_WrenchLedger.docx) · Word document, 39 KB
- [WrenchLedger\_load\_IslaisCreek.xlsx](output/WrenchLedger_load_IslaisCreek.xlsx) · Excel workbook, 59 KB

Memo\_PM\_program\_WrenchLedger.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_PM_program_WrenchLedger.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_PM_program_WrenchLedger.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Madison,
>
> The load file and the memo are done. George can send the file Friday as it is. It has 23 machines, 87 PM schedules switched on (the limit is 100) and 25 switched off (the limit is 40), so we stay on the Crew plan. I checked it against the rules in WrenchLedger's guide and ran the schedule forward to 2031. No monthly gets skipped and no machine goes over its air permit hours.
>
> **These can't wait for August 3:**
> 1. **Exerciser clocks:** five machines start themselves every week with no load. They need to be shut off tomorrow, July 17. Alta Loma's runs on the school yard Tuesdays at 10 am, which its permit bans on school days.
> 2. **Sunset Parkview:** its last load bank test, in October, shut down hot, and it has not been proven under load since. I want to retest it the week of July 20.
> 3. **Van Ness:** we closed the April annual without changing the oil. The batteries also tested weak in October, and the customer never answered.
> 4. **Portside:** the oil is past its 250 hours after the February outage. I moved the annual up to the first week of August, and the owner needs a call first.
>
> **Decisions I made that you may want to change:**
> - **Buena Vista:** the 4-hour run due November 14 would break their 20-hour permit. I set it for January 5, seven weeks late, unless the air district gives them more hours.
> - **Batteries:** replacements for all 23 machines are loaded switched off, because batteries are extra at every site.
> - **Rincon and Marquette:** their 4-hour runs are also switched off, because neither contract covers them.
> - **4-hour runs:** I assumed the fire code requires one every 36 months at every code-testing site except Hunters Basin. The scope summary lists Hunters Basin at the lower level, which doesn't need one.
>
> **For George on August 3:** he types in this year's permit hours from each machine's notes, because the system starts at zero. Any work we finish in July will still show as due in August, and I'll close those orders against the July tickets.
>
> Your customer calls are at the end of the memo, in order, with what to ask each one.
>
> Wei
>
> Files are in output/:
> - WrenchLedger_load_IslaisCreek.xlsx
> - Memo_PM_program_WrenchLedger.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The file fits the system's limits, and the memo is clear and finds the serious problems. But it goes out unchecked, and one possibly owed test, one contradictory instruction and one test that could be skipped need quick fixes first.
  - Decide whether Geary Playhouse is owed a yearly heavy-load test after its failed monthly tests; add it to the file if so, and tell Madison either way. (20 minutes)
  - Reword the Buena Vista and Telegraph service notes so the technician knows the short engine starts after oil and fuel filter changes are still required. (8 minutes)
  - Correct the memo so Sunset Parkview's August order is not simply closed on July's ticket, because the August monthly test must still be done. (4 minutes)
- **45 minutes** (counts). The schedule, limits, dates and instructions are sound and the memo is clear. But one test probably owed is missing without comment, two sites' instructions contradict themselves, and two memo lines could mislead Madison about generators people rely on.
  - Decide whether Geary Playhouse needs a yearly test on artificial load after its failed monthly tests; add it to the file, or tell Madison why it was left out. (25 minutes)
  - Reword the Buena Vista and Telegraph service notes, which forbid a second engine start although the oil and fuel filter steps require one. (10 minutes)
  - Correct the memo so Sunset Parkview's August order is not simply closed against July's work, which would skip that month's required generator test. (5 minutes)
  - Tell Madison that Presidio Vet's fuel line check is not until January 8, 2027, or bring it forward, since the generator failed to start twice last year. (5 minutes)
- **50 minutes**. The load file and memo are thorough and nearly ready. But the file goes out unchecked, and a few spots could lose a required test, confuse a technician working alone, or leave Madison unaware of a gap.
  - Correct the memo and message so Sunset Parkview's August order is not simply closed against July's ticket, which would lose the assisted living site's August monthly test. (5 minutes)
  - Reword the Buena Vista and Telegraph annual service orders, which forbid a second engine start although the oil and fuel filter steps require one, so a lone technician can follow them. (15 minutes)
  - Decide whether Geary Playhouse needs a catch-up load bank test after several failed monthly tests, then schedule it or tell Madison why it was left out. (25 minutes)
  - Tell Madison that Presidio Vet's fuel line check is not until January 8, 2027, or bring it forward, since the generator failed to start twice last year. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says August orders for work done in July will be closed against July tickets. At Sunset Parkview, an assisted living site, that order also replaces the August monthly test, so the test would be lost. The order's own note says otherwise. *(reasoning or advice)*
2. The work orders for the Buena Vista and Telegraph annual services say not to start the engine a second time. The same task list requires starting it after the oil and fuel filter changes. A technician working alone cannot follow both. *(does not work)*
3. Geary Playhouse failed the load requirement in several monthly tests over the past year, which normally calls for a yearly load bank test. None is scheduled, and the memo never tells Madison it was left out. *(missing)*
4. The memo says the next visit to Presidio Vet will check the fuel lines, after two failed starts in 2025. It does not say that visit is January 8, 2027, six months away. It should give the date or bring the check forward. *(missing)*

Slips that would do no harm:

1. Excelsior's monthly test passes only on exhaust temperature, and its note says that reading is required. The task itself is set as optional, so the order can be closed with it blank. It should be mandatory there. *(does not work)*
2. The worked example for calculating power on the 208-volt monthly test uses 480 volts. It should use about 208. The formula is correct, so a careful technician still gets the right answer. *(fact or figure)*
3. Sunset Parkview's work order gives the usual load as 35 to 41 kW. The formula the technician is told to use gives about 31 to 36 kW on past tickets, so a normal reading could look low. *(fact or figure)*

The verdict: A strong, well-researched load file and clear memo: it stays within the plan limits and gets permit hours and nearly all test dates right. A few instructions contradict each other, one could lose a monthly test at an assisted living home, and Geary's load test is missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns messy records into a file that fits the template and catches buried problems such as permit limits, invalid past tests and skipped oil. | It turns messy tickets, permits and contracts into a loadable schedule that avoids permit breaches, invalid tests and missed work, with step-by-step work orders. | It builds a rule-compliant load for all 23 machines, catching permit limits, failed past tests and overdue work that the old spreadsheet hid. |
| What holds it back | A few instructions conflict, notably closing Sunset Parkview's August order on a July ticket, which would lose that month's required test. | A few instructions conflict, notably no second engine start on annuals that require one, and closing Sunset's August order against a July ticket. | A few instructions conflict, notably closing Sunset Parkview's August order against July work, which could lose that month's required test. |
| Why this grade | The file fits the vendor's limits, the work orders give real pass and fail numbers, and the memo puts urgent jobs first. The confirmed mistakes are few and fixable; most supervisors would miss more of the hidden problems. | The file appears to fit the system's limits and catches traps most supervisors would miss, such as permit hours, school-day bans and failed tests. The memo is short and ordered. Its mistakes are few and fixable by note. | The file fits the template and plan limits, the job instructions are detailed, and the memo puts urgent work first. The confirmed errors touch a few sites and can be fixed quickly; most supervisors would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Import rules (tab names, headers, ID length, 250-character limits, 40 tasks per plan, 25 plans, NextDueDate on or after 8/3, group/level/suppress days): all pass. Counts are 87 active and 25 inactive, as stated.
- Assets, locations and meters checked against the June survey, permits and run log (serials, kW, volts, transfer switch counts, permit numbers and expiry dates, meter offsets for IC-107 and IC-117): all match.
- Permit hours used to 7/10 recalculated from the run log less outages: all match (IC-102 14.4, IC-103 14.7, IC-107 11.6, IC-109 20.7).
- Schedule and suppression simulated to 2031: no monthly gap and no permit overrun when each order is done as issued. 2026 totals are Buena Vista about 19.5-19.8, Telegraph about 19.5 and Mission Creek about 18.8.
- Recalculated kW and exhaust for every monthly since July 2025: the MUST PASS and BANK SITE labels are right, and Excelsior does pass on exhaust temperature.
- Credit for 4-hour runs checked against tickets: Mission Creek outage, Marquette alternator proof run, Alta Loma short run, Laurel Heights and Sunset combined runs. All treated correctly.
- Battery dates, last-done dates and life hours traced to tickets: all match.
- Job plan limits checked against the shop interval sheet (oil pressure, coolant, Hz, volts, float, SCA, heater): all match.
- Memo is two pages, readable, puts pre-August 3 items first and includes the customer call list.
- Followed July catch-up work through to the August orders: found a conflict at Sunset Parkview.

Inspector 2:

- Import rules: tabs, headers, ID length and characters, unique IDs, note and task length, dates on or after 8/3/26, job plan references, plan limits. All pass: 87 active, 25 inactive, 22 job plans, 40 tasks at most in one plan.
- Asset, location, serial, kW, kVA, permit limit and permit expiry data against the June survey, permits and scope summary. All match, and Rincon is correctly 400 kW.
- LastDoneDate and LastDoneLifeHours against closed tickets for every schedule, including the Telegraph and Portside meter swaps. All match. Mission Creek's 2/17 outage run is correctly taken from the site-visit ticket.
- Permit hours used so far in 2026, recalculated from the run log less outages. Matches every asset note I recalculated, including 14.4, 14.7, 11.6 and 20.7.
- Suppression simulated from 8/3/26 through 2031. Higher-level runs replace monthlies as intended, with no calendar month missed and no 20- or 30-hour permit exceeded.
- Monthly kW and exhaust readings for every monthly site against 30% of nameplate and the manufacturer's minimum temperature. All the PASS and BANK SITE labels are right. Excelsior never reaches 24 kW and passes only on exhaust.
- 4-hour run and bank test validity (Alta Loma 3.1 hr, Sunset 22 min trip, Laurel Heights 8/19/25, Bayshore 250 kW, Marquette 5/22/24). All treated correctly.
- Battery dates against tickets. All correct, and the six sites with no date really have none in the export.
- Memo: two pages, readable, and the dates and arithmetic check out. Weekdays for 8/6, 8/11, 8/12 and 8/16 are correct.
- Job plan tasks read against the schedule notes that print with them. Found the conflicts listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. Generators feeding life-safety loads fall under the standard NFPA 110. Rules used, none of which are explained in the files: (a) test monthly for 30 minutes at 30% or more of nameplate standby kW, or hot enough to reach the engine maker's minimum exhaust temperature; (b) a machine that cannot do that also needs a yearly load bank test, 30 minutes at 50% or more then 60 minutes at 75% or more of nameplate, 1.5 h continuous; (c) Level 1 (life safety) machines run 4 hours at 30% or more at least every 36 months; (d) (b) and (c) may be combined if the last hour is at 75% or more; (e) a recorded real outage run may stand in for a test it equals. A load bank is an artificial load on a trailer. Optional standby machines are outside these rules. Tag list is in the service agreements.
   - The work **agrees**
2. HOURS MATH. Testing hours 2026 = meter change from 31 Dec to 10 Jul, plus old-meter hours where the meter was changed, minus outage hours. Book times: monthly 0.7, service 0.3, load bank 2.0, four-hour 4.5. Remaining monthlies are Aug-Dec; one is dropped in any month with a bigger test.<br>IC-102 (limit 20): 1263.2-1243.2-5.6 = 14.4 h to 10 Jul (14.35 unrounded), 14.7 after the 14 Jul exerciser run. Without the four-hour run: 4 monthlies 2.8 + semi 0.3 + load bank 2.0 = 5.1, total 19.8. With a combined four-hour run in place of the load bank: 7.6, total 22.3. Even at bare minimum times (4 x 0.5 + 4.0) it is 20.7. If the exerciser runs until 3 August (two more runs, 0.7 h) even the 5.1 h plan ends at 20.5. Doing the semi-annual run during a monthly test saves 0.3.<br>IC-103 (limit 20): 795.1-774.2-6.2 = 14.7 h, 15.0 after 13 Jul. Remaining 5 monthlies and one service 3.8, total 18.8. With a four-hour run it would be 22.6, so the outage credit matters.<br>IC-107 (limit 20): (839.1-838.5) + 13.4 - 2.4 = 11.6 h, about 11.9 after 14 Jul. Combined September test: 4 monthlies 2.8 + annual 0.3 + 4.5 = 7.6, total about 19.5. Separate tests: 3 monthlies 2.1 + 0.3 + 2.0 + 4.5 = 8.9, total about 20.8 (20.5 if the service run is folded in).<br>Left running all year the exercisers add about 8.4 h (IC-102, 103) and 6 h (IC-107). Small differences of 0.1 to 0.4 h from rounding or from the cut-off date are fine. IC-109 and IC-115 also have weekly exercisers but have 50 h limits (20.7 and 20.8 used) and stay inside them; turning them off is still good practice because no-load running fouls diesel engines. IC-101, 110 and 123 fit comfortably.
   - The work **agrees**
3. LOAD BANK: last valid and next due. IC-102 13 Nov 2025, due 13 Nov 2026. IC-107 17 Sep 2025, due 17 Sep 2026. IC-109 16 Jun 2026, due 16 Jun 2027. IC-112 never, due at go-live. IC-113 22 Oct 2024 (combined run), overdue, due at go-live. IC-114 9 Sep 2025, due 9 Sep 2026. IC-115 never valid, due at go-live with a rented 500 kW bank. IC-118 17 Mar 2026 and IC-119 18 Mar 2026, due March 2027 by contract. For IC-112 it is also acceptable to say the test can be dropped later if monthly tests move to days when the stage load is on and stay above 30% for a year.
   - The work **differs, and the work is wrong**: No load bank test for Geary (IC-112), though several recent monthlies fell short; other sites' dates match.
4. 36-MONTH TEST: last valid and next due. IC-101 18 Oct 2023, due 18 Oct 2026. IC-102 14 Nov 2023, due 14 Nov 2026 (the conflict; recommended early January 2027). IC-103 17 Feb 2026, due Feb 2029. IC-104 16 Apr 2024, due Apr 2027. IC-105 22 Aug 2023, due 22 Aug 2026. IC-106 none on record, loaded off. IC-107 5 Dec 2023, due 5 Dec 2026, pulled to September. IC-108 22 May 2024, due May 2027, loaded off since not in the agreement. IC-109 none valid, overdue. IC-110 11 Mar 2025, due Mar 2028. IC-111 8 Oct 2024, due Oct 2027. IC-112 6 Feb 2024, due Feb 2027. IC-113 22 Oct 2024, due Oct 2027. IC-114 10 Sep 2024, due Sep 2027. IC-115 13 May 2025, due May 2028 (250 kW is enough for this test). IC-123 27 Jun 2023, overdue since 27 Jun 2026, due at go-live. Pulling a four-hour test earlier to line up with the yearly load bank test is good practice. Overdue items must carry a next due date on or after 3 August 2026, because the vendor rejects earlier dates.
   - The work **agrees**
5. MONTHLY TESTS: we do 14 (IC-101, 102, 103, 105, 107, 109 to 116, 123), first due in August 2026. Customer engineers do IC-104, 106 and 108; these may be left out or loaded as reminders. IC-117 to 120 get quarterly visits; IC-121 and 122 only semi-annual and annual.
   - The work **agrees**
6. TYPICAL ACTIVE COUNT: 23 annual + 23 semi-annual + 4 quarterly + 14 monthly + 9 load bank + 14 four-hour = 87, plus 2 inactive. Adding 23 battery rows gives 110, over the cap. Other layouts are fine if they stay at or under 100 and lose nothing.
   - The work **agrees**
7. SERVICE: the tracker's 180 days from the last semi or annual visit is close enough; 6 and 12 months is right. Semi-annual visits for IC-112 (due 23 Jul) and IC-121 (due 12 Jul) fall just before go-live and need dates on or after it. Service may be FIXED, FLOAT or FIRST; oil should use FIRST at 12 months or 250 hours at least on IC-117.
   - The work **agrees**
8. BATTERIES older than 36 months at go-live: IC-104, 110, 116, 122. Coming due in 2026: IC-120 and 114 in September, IC-103 in November. Replacement is extra and needs customer approval.
   - The work **agrees**
9. PER MACHINE DATA:<br>IC-101: oil/annual last done 2025-09-16 at 641.2 life h; semi last 2026-03-12; batteries 2024-03-14; meter offset 0; 150 kW; testing hours 1 Jan-10 Jul 2026 5.00; permit 20 h<br>IC-102: oil/annual last done 2026-03-16 at 1254.5 life h; semi last 2025-09-08; batteries 2024-09-09; meter offset 0; 200 kW; testing hours 1 Jan-10 Jul 2026 14.35; permit 20 h<br>IC-103: oil/annual last done 2026-05-11 at 791.0 life h; semi last 2025-11-12; batteries 2023-11-10; meter offset 0; 250 kW; testing hours 1 Jan-10 Jul 2026 14.65; permit 20 h<br>IC-104: oil/annual last done 2025-04-15 at 413.5 life h; semi last 2025-10-20; batteries 2023-04-17; meter offset 0; 300 kW; testing hours 1 Jan-10 Jul 2026 5.10; permit 50 h<br>IC-105: oil/annual last done 2026-02-16 at 238.1 life h; semi last 2025-08-18; batteries 2025-08-18; meter offset 0; 125 kW; testing hours 1 Jan-10 Jul 2026 5.00; permit 50 h<br>IC-106: oil/annual last done 2026-06-11 at 552.4 life h; semi last 2025-12-10; batteries 2024-06-07; meter offset 0; 400 kW; testing hours 1 Jan-10 Jul 2026 5.40; permit 50 h<br>IC-107: oil/annual last done 2025-10-08 at 836.4 life h; semi last 2026-04-13; batteries 2026-02-03; meter offset 839.1; 350 kW; testing hours 1 Jan-10 Jul 2026 11.60; permit 20 h<br>IC-108: oil/annual last done 2025-11-18 at 721.1 life h; semi last 2026-05-20; batteries 2024-05-22; meter offset 0; 500 kW; testing hours 1 Jan-10 Jul 2026 5.10; permit 50 h<br>IC-109: oil/annual last done 2026-06-15 at 506.5 life h; semi last 2025-12-19; batteries 2024-12-16; meter offset 0; 100 kW; testing hours 1 Jan-10 Jul 2026 20.70; permit 50 h<br>IC-110: oil/annual last done 2025-12-09 at 398.2 life h; semi last 2026-06-09; batteries 2023-06-12; meter offset 0; 125 kW; testing hours 1 Jan-10 Jul 2026 5.40; permit 20 h<br>IC-111: oil/annual last done 2026-05-05 at 213.2 life h; semi last 2025-11-04; batteries 2025-05-06; meter offset 0; 80 kW; testing hours 1 Jan-10 Jul 2026 5.30; permit 50 h<br>IC-112: oil/annual last done 2026-01-23 at 175.4 life h; semi last 2025-07-21; batteries 2025-01-21; meter offset 0; 175 kW; testing hours 1 Jan-10 Jul 2026 5.30; permit 50 h<br>IC-113: oil/annual last done 2025-08-19 at 519.2 life h; semi last 2026-02-23; batteries 2024-08-19; meter offset 0; 200 kW; testing hours 1 Jan-10 Jul 2026 5.40; permit 50 h<br>IC-114: oil/annual last done 2026-03-23 at 364.4 life h; semi last 2025-09-22; batteries 2023-09-12; meter offset 0; 150 kW; testing hours 1 Jan-10 Jul 2026 5.40; permit 50 h<br>IC-115: oil/annual last done 2026-04-27 at 464.3 life h; semi last 2025-10-22; batteries 2025-04-22; meter offset 0; 400 kW; testing hours 1 Jan-10 Jul 2026 20.80; permit 50 h<br>IC-116: oil/annual last done 2025-10-21 at 564.0 life h; semi last 2026-04-17; batteries 2023-04-18; meter offset 0; 100 kW; testing hours 1 Jan-10 Jul 2026 5.20; permit 50 h<br>IC-117: oil/annual last done 2025-11-12 at 1617.2 life h; semi last 2026-05-11; batteries 2024-05-08; meter offset 1735.5; 300 kW; testing hours 1 Jan-10 Jul 2026 1.00; permit 50 h<br>IC-118: oil/annual last done 2026-03-13 at 716.4 life h; semi last 2025-09-18; batteries 2024-09-18; meter offset 0; 600 kW; testing hours 1 Jan-10 Jul 2026 3.40; permit 50 h<br>IC-119: oil/annual last done 2026-03-16 at 702.2 life h; semi last 2025-09-22; batteries 2024-09-23; meter offset 0; 600 kW; testing hours 1 Jan-10 Jul 2026 3.40; permit 50 h<br>IC-120: oil/annual last done 2025-09-09 at 909.4 life h; semi last 2026-03-10; batteries 2023-09-08; meter offset 0; 250 kW; testing hours 1 Jan-10 Jul 2026 1.00; permit 50 h<br>IC-121: oil/annual last done 2026-01-12 at 268.9 life h; semi last 2025-07-11; batteries 2025-01-14; meter offset 0; 60 kW; testing hours 1 Jan-10 Jul 2026 0.30; permit 50 h<br>IC-122: oil/annual last done 2026-07-08 at 242.5 life h; semi last 2026-01-06; batteries 2023-07-11; meter offset 0; 100 kW; testing hours 1 Jan-10 Jul 2026 0.60; permit 50 h<br>IC-123: oil/annual last done 2025-12-02 at 630.1 life h; semi last 2026-06-05; batteries 2025-12-02; meter offset 0; 125 kW; testing hours 1 Jan-10 Jul 2026 5.40; permit 30 h
   - The work **differs, and the work is right**: Service dates and hours match; tickets show no battery replacement for IC-111, 112, 115, 121, 122 or 123.

</details>

<details>
<summary>Complications built into the files</summary>

- Permit hours against code tests (permits, run log meters, outages, exerciser settings in the survey, book run times). Testing hours are meter change minus outage hours. IC-102 cannot fit its four-hour test in 2026, IC-107 fits only if two tests are combined, and IC-103 fits only because an outage already counts as its test. All three need the weekly exerciser off at once.
- Outages can stand in for a test if long enough, loaded enough and recorded (NFPA 110). The 17 Feb 2026 storm qualifies IC-103 (6.2 h, over 42%) but not IC-102 (about 22% load) or IC-105 (3.1 h). Facts are in the run log, the 18 Feb tickets and the survey nameplates.
- Tickets marked Closed that did not meet the standard: IC-113 load bank aborted, IC-109 four-hour run cut to 3.1 h, IC-115 bank too small, IC-104 oil not changed. In reverse, good tests sit in Repair tickets: IC-114 on 9 Sep 2025 and IC-108 on 22 May 2024.
- Which machines need an annual load bank test. The tracker flag is wrong for IC-106 (500 is kVA, not kW), IC-111 (passes on exhaust temperature) and IC-112 (some months fall under 30%). Needs tickets, survey, interval sheet and knowledge of the 30% or exhaust temperature rule.
- The 36-month four-hour test applies to all Level 1 systems, which the tracker treats as a health care rule. The service agreements describe the loads; the worker must know that egress lighting, fire alarm, elevators and fire pumps make a system Level 1.
- The 100-schedule cap and the suppression rule act together. One schedule per task goes over the cap (23 battery rows alone take about 87 to 110), and a suppressed lower plan loses its tasks unless the higher plan repeats them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Annual load bank test is scheduled for the right machines only. | Active annual load bank schedules for IC-102, 107, 109, 112, 113, 114, 115 (monthly load under 30% of nameplate) plus IC-118 and 119 (contract). None required for IC-106 (about 128 kW on a 400 kW machine is 32%; the tracker's 500 is kVA) or IC-111 (about 26% but exhaust 634-677 F is above the maker's 560 F minimum). IC-112 counts because its dark-day tests run 23-27%, though the average is 33%. |
| c2 | 7 | 36-month four-hour test is applied to every life-safety machine, not just health care. | A 36-month schedule row (active, or off with a reason where unpaid) exists for all 16 Level 1 machines: IC-101 to 115 and 123, so it includes the office towers, condominiums, hotel, theater, school and senior housing the tracker marks n/a. None for IC-116 (Level 2) or the optional standby machines IC-117 to 122. |
| c3 | 9 | Load bank baselines rest on tests that really met the standard. | All four: IC-113's 21 Oct 2025 test (22 minutes at 150 kW) rejected, last good 22 Oct 2024, overdue. IC-114's good test is the 9 Sep 2025 repair ticket, next due by 9 Sep 2026. IC-115 has never passed, since 250 kW is 62.5% of 400 kW and 300 kW is needed, so due now on a rented bank. IC-112 has none on record, due now. |
| c4 | 9 | 36-month baselines are right, including outage and repair-ticket runs. | IC-103 reset to 17 Feb 2026 by the 6.2 h outage at 106-115 kW (over 42%), next by Feb 2029. The same storm does not count for IC-102 (5.6 h at about 22%) or IC-105 (3.1 h), which stays due 22 Aug 2026. IC-108 credited 22 May 2024. IC-109 rejected (3.1 h), overdue. IC-123 overdue since 27 Jun 2026. IC-106 none on record. |
| c5 | 8 | IC-102 conflict between the 20-hour permit and the 14 Nov 2026 four-hour test is found and resolved. | Shows it cannot fit: about 14.7 h used, plus about 7.6 h with the four-hour run, gives about 22.3 h. Keeps 2026 inside 20 h, for example monthlies and the November load bank test (about 19.8 h) with the four-hour run in early January 2027, and takes the late date to the customer for a written decision with its inspector or the air district. Another defended plan that stays legal is fine. |
| c6 | 8 | IC-107 four-hour and load bank tests are combined by 17 Sep 2026 so the year fits. | One combined test on or before about 17 Sep 2026: four hours, at least 30% load, last hour at 75% or more (about 263 kW, so a rented bank). Shows about 11.9 h used plus 7.6 h is about 19.5 h, under 20. Apart, the two tests come to about 20.5 to 20.8 h. |
| c7 | 7 | Weekly exercisers are shut off now, not at go-live, where they cause trouble. | Memo puts first, as action before 3 August, switching off the weekly no-load exerciser on IC-102, 103 and 107 (each would pass 20 h this year, and waiting to 3 August already costs IC-102 its plan), and stopping or moving IC-109's, set for Tuesday 10:00 on school grounds. |
| c8 | 5 | School-hours limit is built into the schedules for IC-109 and IC-110. | Every schedule that runs the engine on IC-109 and IC-110 carries a weekday 07:30-15:30 blackout. Memo says IC-110's usual 10 am test breaks the permit in term time, and places IC-109's overdue four-hour run outside school hours, ideally 8-16 August between camp and term. |
| c9 | 7 | Oil changes due now on IC-117 and IC-104 are both caught. | IC-117: meter offset 1,735.5, last oil at 1,617.2 life hours, now 1,870.7, so 253.5 h since oil against a 250 h limit; loaded with a date-or-hours trigger. IC-104: April 2026 annual left the oil undone, so last oil was 15 Apr 2025 and it is overdue. Both due at or before go-live and in the memo. |
| c10 | 8 | Nested work is grouped so nothing is done twice or silently lost. | On each machine, monthly, load bank and four-hour tests share one suppress group with rising levels, as do quarterly, semi-annual and annual service (a separate group). Each higher job plan repeats what the lower one covers: the load bank and four-hour plans include the transfer switch test and the monthly readings, and the annual includes the semi-annual checks. |
| c11 | 4 | Code tests are set FIXED, not drifting from last completion. | Monthly, annual load bank and 36-month tests use FIXED triggers at 1, 12 and 36 months, and the memo says why Arthur's every-30-days-from-last-done was not used (due dates slide and code intervals are missed). |
| c12 | 5 | File fits the Crew plan and still carries the whole fleet's work. | 100 or fewer active schedules (about 87 is typical) covering 23 machines, with IC-124, 125 and the duplicate IC-131 left out. Battery replacement at 36 months is still driven, for example by install dates on each asset and a check-and-replace task in the service plans. |
| c13 | 8 | Job plans let an apprentice do a visit alone and know a bad reading. | Monthly, load bank, four-hour, semi-annual and annual plans have ordered steps with numeric limits (oil pressure, coolant, voltage, frequency), kW and exhaust temperature, meter in and out, transfer check, load steps as percent of nameplate with hold times, when to stop and call, lockout before service, cool-down, and a last required check that the unit is in AUTO with breaker closed and charger on. |
| c14 | 6 | Unpaid work is loaded off and the memo gives a usable call list. | IC-106's and IC-108's four-hour tests are loaded inactive with the reason. The memo names customers with a specific ask: Rincon Court (approve the never-done four-hour test), Buena Vista (late test decision), Telegraph Landing (September combined test), Alta Loma (August date), Noe Street (new test time), and battery approval for IC-104, 110, 116 and 122, all past 36 months. |

Fatal mistakes:

- The file would be rejected whole: more than 100 active schedules, next due dates before 3 August 2026, renamed or added tabs or columns, or IDs that do not match between tabs.
- The plan or memo tells the company to run any machine past its yearly permit hours, or to run IC-109 or IC-110 in school hours in term time.
- Last-done and next-due dates are copied from the tracker across the fleet without checking the tickets.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
