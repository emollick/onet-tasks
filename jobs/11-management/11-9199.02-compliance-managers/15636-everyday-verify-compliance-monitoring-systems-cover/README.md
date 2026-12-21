# Verify compliance monitoring systems cover every area

[All jobs](../../../README.md) › [Management](../../README.md) › [Compliance Managers](../README.md) › everyday assignment for O\*NET task 15636

> **O\*NET task:** Verify that software technology is in place to adequately provide oversight and monitoring in all required areas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check whether a motorcoach company's software really monitors all 19 required safety areas, then list the fixes and contract changes needed before a vendor renewal. |
|:---|:---|
| Employer (invented) | Red Mesa Coachways, LLC, Las Vegas, NV |
| To hand over | Excel workbook with coverage check, fix list and contract changes |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **15 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order CMP-2026-0147**  
> **Opened:** Tuesday, March 17, 2026, 8:12 AM  
> **From:** Opal Stewart, Vice President, Operations  
> **Assigned to:** Carmen Mejia, Compliance Manager  
> **Needed by:** Monday, March 23, end of day  
> **Subject:** Monitoring systems check before we renew RoadLedger
>
> Good morning Carmen,
>
> I sit down with RoadLedger on Thursday the 26th to go over the renewal, and Section 7 of our manual says we confirm our monitoring coverage before we sign anything. With the new shuttle units and Harold's leaving, I'd feel a lot better knowing where we stand.
>
> Could you go through all 19 areas in the register and tell me, for each one, whether we have a system in place that is really watching it? Please use the manual's wording: In place, Partly in place or Not in place. Show what you checked, how many drivers or vehicles are covered out of how many should be, and what's missing.
>
> I'd like one Excel workbook (.xlsx) with:
>
> 1. The coverage check, one line per register area.
> 2. A fix list that Jamal, Vernon, Charles and I can work from. Give the exact setting to change, the unit and employee numbers, who should do it and by when, most urgent first.
> 3. What we need to add or change on the RoadLedger contract, with the cost per year at their quoted rates. I'll have this page open in the meeting.
>
> Jamal pulled everything yesterday, so it should all be current as of the 16th. Charles left names off the driver list, but the employee numbers match across every system.
>
> Thank you for taking this on. I know you've been carrying two desks since January, and I really do appreciate it.
>
> Opal
>
> **Attachments**
> - Manual_Section_7_Monitoring_Register.docx
> - Compliance_System_Inventory.xlsx
> - RoadLedger_Account_Config_2026-03-16.json
> - System_Enrollment_Exports_2026-03-16.xlsx
> - BayMaster_PM_Schedules_2026-03-16.csv
> - Other_System_Settings_Printouts.pdf
> - HR_and_Fleet_Lists_2026-03-16.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BayMaster\_PM\_Schedules\_2026-03-16.csv](inputs/BayMaster_PM_Schedules_2026-03-16.csv) · CSV table, 31 KB
- [Compliance\_System\_Inventory.xlsx](inputs/Compliance_System_Inventory.xlsx) · Excel workbook, 9 KB
- [HR\_and\_Fleet\_Lists\_2026-03-16.xlsx](inputs/HR_and_Fleet_Lists_2026-03-16.xlsx) · Excel workbook, 19 KB
- [Manual\_Section\_7\_Monitoring\_Register.docx](inputs/Manual_Section_7_Monitoring_Register.docx) · Word document, 40 KB
- [Other\_System\_Settings\_Printouts.pdf](inputs/Other_System_Settings_Printouts.pdf) · PDF, 10 KB
- [RoadLedger\_Account\_Config\_2026-03-16.json](inputs/RoadLedger_Account_Config_2026-03-16.json) · JSON data, 7 KB
- [System\_Enrollment\_Exports\_2026-03-16.xlsx](inputs/System_Enrollment_Exports_2026-03-16.xlsx) · Excel workbook, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RoadLedger\_Renewal\_Monitoring\_Check.xlsx](output/RoadLedger_Renewal_Monitoring_Check.xlsx) · Excel workbook, 45 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Opal,
>
> The workbook is ready. Of the 19 areas, 8 are In place, 10 are Partly in place and 1 is Not in place (M-17, SMS percentiles and roadside inspections). Go ahead with the meeting on the 26th, but don't sign until the fixes are in and coverage is re-checked. The current term runs to April 30.
>
> **These can't wait for the meeting**
> - **Four road-test mechanics (3123, 3126, 3132, 3135):** they are not in the random drug and alcohol pool and have no Clearinghouse query on record. They should stay off public roads until Charles clears them.
> - **Coaches 1151, 1152, 1153 and 1154:** emergency exit checks are overdue. All six Temsas (1151–1156) were set to 180 days, and the rule is 90.
> - **Units 1129, 2415 and 2416:** none has a working electronic log. Coach 1129 has been silent since January 22 and may be past due for maintenance. **I recommend holding all three; that decision is yours.**
> - **28 shuttle and van drivers:** RoadLedger is using freight-hauler hours limits for them, which allow 11 hours of driving instead of 10. Three new drivers (2003, 2005, 2007) have no account at all.
> - **Harold's closed mailbox:** it is the only address for unidentified driving and phone-use alerts, so nobody has seen either since January 30.
>
> **RoadLedger cost**
>
> | | Per year |
> |---|---|
> | Now | \$45,840 |
> | After changes | \$51,156 |
> | Increase | \$5,316 |
>
> That adds gateways and cameras on 2415 and 2416, driver-facing cameras on the other 20 minibuses and vans, and CSA Monitor for M-17. It also drops coach 1103, sold in December and still on the account at \$58 a month. The other RoadLedger fixes are settings changes at no cost.
>
> **Please know**
> - Fix list dates assume it goes out today, March 17. Some lines fall to Floyd and to Compliance, as well as the four of you.
> - M-02, M-05 and M-15 show 0 covered but are rated Partly in place, because the systems are still detecting or recording.
> - M-05 and M-17 will still be open when you sign, because the renewal is what closes them.
> - I worked from the March 16 exports and sent no test alerts. I did not have drug test results or the RoadLedger contract, so check its notice and auto-renewal terms.
> - I cited the federal rules from working knowledge, so confirm the 2026 random testing rates with FMCSA.
>
> I added two backup sheets that list every driver and vehicle checked.
>
> The file is `output/RoadLedger_Renewal_Monitoring_Check.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The driver and vehicle counts, gaps and contract costs I checked match the source files. Every fix is on the list with owner, date and setting. The incomplete cross-reference numbers on the first sheet change nobody's action.
- **Nothing** (counts). All 19 areas are rated, and the driver, vehicle and cost figures match the source files. Fixes name exact settings, people and dates. A few cross-reference numbers are missing, but every fix is on the list itself.
- **Nothing**. All 19 areas are rated with counts, the fix list gives exact settings, names and dates, and the contract costs add up. A few missing cross-reference numbers change nothing, because every fix is on the list with its area.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The fix numbers beside each area on the coverage sheet do not fully match the fix list. For example, hours of service omits fixes 13 and 24, and the lifts line omits fix 29. Every fix is still on the list itself. *(layout or craft)*

The verdict: A dependable workbook: the coverage counts, unit and employee numbers, settings to change and the \$5,316 yearly contract increase all match the source files. The only flaw found is incomplete cross-references between the coverage sheet and the fix list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It finds the hidden gaps, such as alerts going to a closed mailbox, and turns each into an exact, named, dated fix. | It catches hidden gaps, such as alerts going to a closed mailbox and the wrong hours profile, and turns each into an exact, assigned, dated fix. | It traces every gap to the exact setting, unit and employee number, including hidden ones such as mechanics missing from the random testing pool. |
| What holds it back | The sheets are dense, and the fix numbers beside some areas on the coverage sheet do not fully match the fix list. | The sheets are dense, and the fix numbers on the coverage sheet do not fully match the fix list. | The sheets are dense, with a 29-line fix list, and some fix numbers on the coverage sheet do not match that list. |
| Why this grade | All 19 areas are rated with driver and vehicle counts, fixes name the exact setting, person and date, and the contract costs add up. Most professionals would miss some of these gaps. The only slips are minor cross-references. | All 19 areas are rated with counts that hold up, the fixes are specific enough to act on today, and the contract page is costed and ready for the meeting. The only slips are minor cross-references. | All 19 areas are rated with sound counts, fixes are specific and sensibly ordered, and the contract costs add up. Most professionals would miss some of these hidden gaps. The only slips are harmless cross-references. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The coverage counts and contract costs match the source files, and each fix names its setting, units, owner and date. The dispatch manager's tasks appear in others' lines and a \$58 credit question is open; neither changes decisions.
- **Nothing** (the middle answer). I re-ran the main driver, vehicle and cost figures against the source files and they match. The dispatch manager's tasks are named within others' lines, and the credit request is off by only \$58, so neither blocks use.
- **Nothing**. I checked the counts, unit and employee numbers and costs against the source files, and they hold. Floyd's tasks are named in the lines, and the message mentions him. The \$58 credit difference won't affect the renewal decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Give Floyd his own fix-list lines for the vehicle and driver holds, give Vernon one for the 1129 check, then correct line numbers quoted elsewhere and test the name filter.
- **15 minutes** (counts). Give Floyd his own lines for holding the three vehicles and three drivers, and Vernon one for checking 1129's gateway, each with dates, then trim the originals and update line references.
- **20 minutes**. Give Floyd's holds on three vehicles and three drivers, and Vernon's wiring check, their own dated lines under their names, trim the originals, and keep line-number references matching.

### Confirmed mistakes

Mistakes that matter:

1. The fix list says to filter by name to see one person's jobs, but Floyd, the dispatch manager, is never listed. His urgent holds on three vehicles and three drivers sit inside Opal's and Jamal's lines, and one of Vernon's checks sits inside Opal's. *(layout or craft)*

Slips that would do no harm:

1. The contract page asks for four months' credit (\$232) on the sold coach, January through April. The fix list cancels that coach by March 25, before the next invoice, which would make it three months (\$174). *(fact or figure)*

The verdict: The coverage ratings, unit and employee numbers, settings and yearly contract cost all match the source files, and it catches a hidden maintenance gap. The main flaw is that the dispatch manager's urgent tasks are buried in other people's lines.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It cross-checks every driver and vehicle across all systems and turns hidden gaps into exact, dated fixes with unit and employee numbers. | It traces every gap across systems to exact drivers, units and settings, with correct coverage counts and a contract cost that adds up. | It cross-checks every driver and vehicle across all systems and turns each hidden gap into an exact setting change with numbers, owner and date. |
| What holds it back | Urgent tasks for Floyd, the dispatch manager, are buried in other people's lines, so filtering the fix list by name misses them. | The dispatch manager's urgent holds are buried in other people's fix lines, so filtering by name would miss his jobs. | Floyd's urgent holds on vehicles and drivers sit inside other people's fix lines, so filtering the list by name would miss them. |
| Why this grade | It finds the serious hidden gaps, rates all 19 areas soundly, and prices the contract correctly on one usable page. Floyd's buried tasks and a \$58 credit mismatch are small, easily fixed flaws. | All 19 areas are rated against the manual's tests with sound counts, precise fixes and correct yearly costs. It catches hidden gaps most would miss; the buried dispatch tasks and a one-month credit mismatch are easily corrected. | The counts I rechecked match the source files, the contract costs add up, and the subtle safety gaps are caught. The flaws, some tasks under the wrong name and a small credit mismatch, are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all the groups from HR and fleet lists: 112 Operators, 9 road-test staff, 115 in the CDL group, 70 In service units, 34 with lifts. All match the workbook.
- Matched RoadLedger drivers and devices, SentryMVR, random pool, Clearinghouse and DriverFile Pro against HR and fleet. The gaps found are the same ones the workbook lists (2003/2005/2007; 14 part-timers; 3123/3126/3132/3135; leavers 1495/1631/1762; 2415/2416/1129; 1103/1117).
- Compared sheet 4 to the source exports by script for position, status, expiry dates, MVR, pool and query dates. No mismatches.
- Checked all BayMaster intervals, leads and due dates. Only 1151-1156 are on 180 days. The overdue counts of 71, 69, 29 and 27 days are right, and 1129 is 674 miles short of its PM.
- Tested all 19 ratings against the four tests in 7.2. The split of 8 In place, 10 Partly in place and 1 Not in place holds up.
- Recalculated the contract sheet: \$45,840 now, \$51,156 after, +\$5,316 a year, \$153,468 over 36 months. All correct against the rate card.
- Checked RoadLedger settings quoted in the fix list (USR-70/USP-70, DVIR templates, AR-03, AR-08, AR-10, camera profiles) against the JSON. All correct.
- Checked the CFR citations and limits used (395.5, 395.34(d), 396.11, 396.3(a)(2), 382.701, 391.25, 396.9(d)) from trade knowledge. No errors found.
- Read the Who column on all 29 fix-list lines: Vernon, Opal, Jamal, Charles and Carmen only. Floyd is on none of them.
- Looked at the page images for sheets 1 to 3. Text is readable and nothing overlaps in a way that hides content.

Inspector 2:

- Rebuilt all groups from HR and fleet lists: 112 Operators, 9 road-test staff, 115 CDL group, 70 In service units, 64 coaches/minibuses, 34 lift units. All match sheet 1.
- Compared every roster with HR: no RoadLedger account 2003/2005/2007; 28 on the property profile; 14 part-timers missing from SentryMVR; 4 mechanics missing from pool and Clearinghouse; 3 leavers still in pool. All match.
- Checked all 70 units in BayMaster: intervals, leads, due dates and overdue items. Only the six Temsas are wrong at 180 days. Days overdue (71, 69, 29, 27) and the 1155/1156 due dates are right.
- Checked 1129: silent 53 days and 674 miles short of PM-A and PM-B. Correct.
- Checked RoadLedger alert recipients, DVIR templates, camera profiles and retention against the JSON. Sheet 1 reports them correctly.
- Checked the DriverFile Pro, SentryMVR, Silver Range, TripDesk and LearnPath settings against the PDF printouts. They are reported correctly.
- Recalculated the contract: now \$45,840, after \$51,156, increase \$5,316, and \$153,468 over 36 months. All correct, and the formulas trace.
- Checked the cited rules (395.5, 395.8(k), 395.34(d), 396.3(a)(2), 396.11, 396.9(d), 382.305, 382.701, 391.25) from trade knowledge. No error found.
- Checked driver and vehicle backup sheets row by row against the exports. No data errors.
- Checked the fix list Who column and filter against the message and the sheet's own instructions. Floyd has no line, and some of Vernon's and Floyd's tasks sit under other people's names.
- Looked at page images of sheets 1 to 3, the first drivers page and the last vehicles page. They are readable, with no lost text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall: 9 areas In place (M-03, M-07, M-08, M-10, M-11, M-12, M-16, M-18, M-19), 9 Partly in place (M-01, M-02, M-04, M-05, M-06, M-09, M-13, M-14, M-15), 1 Not in place (M-17: no system, spreadsheet last updated 01/12/2026, CSA Monitor not licensed). M-15 could reasonably be called Not in place, since queries are run but no system tracks the next query dates.
   - The work **differs, and the work is right**: M-07 is Partly: the manual requires units to be reporting, and 1129's frozen mileage blocks its maintenance notice.
2. M-01 hours of service: 81 of 112 operators are correctly covered. The 28 active accounts in RoadLedger's Shuttle group run on the property-carrying profile (11 h driving, 14 h window, 10 h off) instead of the passenger limits in 395.5 (10 h driving, 15 h on duty, 8 h off); move the group to profile USP-70. Operators 2003, 2005 and 2007 are released to solo driving but have no RoadLedger account.
   - The work **agrees**
3. RoadLedger vehicles (M-02, M-04, M-05, M-06): 67 of 70 in-service units report. Minibuses 2415 and 2416 have no gateway or camera; coach 1129 last reported 01/22/2026. Phone detection covers 47 of 70, because the 20 older minibuses and vans have road-facing cameras only. Daily inspection reports are right for 47 of 70: the Shuttle template submits only when a defect is found, but passenger carriers need a report every day (396.11), and the missing-report alert AR-10 covers Coach only.
   - The work **agrees**
4. Alerts: unidentified driving (AR-03) and handheld phone (AR-08) go only to Harold Dunn, who left 01/30/2026 and whose mailbox is closed. They need a current recipient. safety-alerts@ still reaches Carmen Mejia, so those alerts work, but Harold should come off that group and off the RoadLedger admin list.
   - The work **agrees**
5. M-09 emergency exits: 58 of 64 coaches and minibuses are on the required 90-day interval (396.3(a)(2)). Coaches 1151 to 1156 are on EXIT-180. On 03/16/2026 units 1151, 1152, 1153 and 1154 were already past 90 days (161, 159, 119 and 117 days) and need inspection now; 1155 is due 04/12/2026 and 1156 is due 04/14/2026.
   - The work **agrees**
6. M-13 motor vehicle records: 107 of 121 covered. The SentryMVR feed filter takes full-time staff only, so all 14 part-time operators are missing (1018, 1153, 1236, 1384, 1553, 1582, 1660, 1683, 1697, 1771, 1773, 1781, 1785, 1793), and the DriverFile Pro annual MVR item was turned off 06/09/2025.
   - The work **agrees**
7. M-14 random pool and M-15 Clearinghouse: 111 of 115 in the CDL group are covered in each. Road-test shop employees 3123, 3126, 3132 and 3135 are in neither. Separated employees 1495, 1631 and 1762 are still in the pool and must come out. The DriverFile Pro Clearinghouse query item is already licensed but off. The 6 Van Operators are correctly outside both.
   - The work **agrees**
8. RoadLedger contract: move 20 units from RC-1 to DC-2 at +\$12/month = \$2,880/yr; gateway and DC-2 for 2415 and 2416 at \$58/month each = \$1,392/yr; CSA Monitor at \$145/month = \$1,740/yr. Additions total \$6,012/yr. Dropping sold coach 1103 saves \$696/yr, for a net increase of \$5,316/yr.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
