# Configure a packaged maintenance system for Lyngdale

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3475

> **O\*NET task:** Assess the usefulness of pre-developed application packages and adapt them to a user environment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a bought maintenance-request package against 48 agreed requirements, then fill in the vendor's configuration workbook so it suits a senior living operator. |
|:---|:---|
| Employer (invented) | Lyngdale Senior Communities, Minneapolis, MN |
| To hand over | Two Excel workbooks: fit-gap with old-code crosswalk, and the completed vendor configuration workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Rodriguez <janice.rodriguez@lyngdale.org>  
> **To:** Joshua Torres <joshua.torres@lyngdale.org>  
> **Date:** Monday, March 16, 2026, 8:42 AM  
> **Subject:** Keystead: fitting it to how maintenance works
>
> Good morning Joshua,
>
> I hope the weekend was kind to you. Thank you for taking this one on. Bruce's crews have wanted to be rid of the old log for years, and I'm glad it's you setting up what replaces it.
>
> Keystead comes with a starter set for senior living. Some of it suits us and a fair bit doesn't. Could you go through it against what Bruce's group agreed and set it up for Lyngdale? I need two Excel files:
>
> 1. **Fit-gap workbook.** One sheet takes each numbered requirement in turn: does Keystead do it as delivered, do it once we configure it, need a workaround, or not do it at all? Say how we handle each one and where it's set. A second sheet takes every old category code, with its 2025 count and the Keystead type it becomes. Bruce will go through this with his supervisors on Thursday, so please keep it readable for people who have never seen the package.
>
> 2. **Keystead's configuration workbook, filled in.** Every tab, every row, ready to load. It goes to Gabriel Abernathy at Keystead for the test site once Bruce is happy.
>
> Attached:
>
> - Keystead's configuration workbook with the starter set
> - Keystead's configuration guide for our edition
> - The requirements Bruce approved on March 5
> - Last year's work request log
> - Communities, crews, positions and the old category codes
>
> We've already signed for Professional, so please work within that. If something would take an extra subscription, just say so in the fit-gap and I'll raise it with Bruce.
>
> End of day Wednesday would be perfect. Thank you, truly.
>
> Warmly,  
> Janice
>
> Janice Rodriguez  
> Manager, Business Applications  
> Lyngdale Senior Communities

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Keystead\_8.2\_Configuration\_Workbook\_Lyngdale.xlsx](inputs/Keystead_8.2_Configuration_Workbook_Lyngdale.xlsx) · Excel workbook, 24 KB
- [Keystead\_8.2\_Professional\_Configuration\_Guide.pdf](inputs/Keystead_8.2_Professional_Configuration_Guide.pdf) · PDF, 12 KB
- [Lyngdale\_Communities\_Crews\_Positions.xlsx](inputs/Lyngdale_Communities_Crews_Positions.xlsx) · Excel workbook, 19 KB
- [Maintenance\_Request\_Requirements\_2026-03-05.docx](inputs/Maintenance_Request_Requirements_2026-03-05.docx) · Word document, 40 KB
- [WorkRequestLog\_2025.csv](inputs/WorkRequestLog_2025.csv) · CSV table, 562 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Keystead\_8.2\_Configuration\_Workbook\_Lyngdale.xlsx](output/Keystead_8.2_Configuration_Workbook_Lyngdale.xlsx) · Excel workbook, 29 KB
- [Lyngdale\_Keystead\_Fit-Gap.xlsx](output/Lyngdale_Keystead_Fit-Gap.xlsx) · Excel workbook, 31 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Good morning Janice,
>
> Both workbooks are done. Keystead covers 44 of the 48 requirements: 3 as delivered and 41 once configured. I checked the configuration workbook against the guide's rules and the Professional limits. It hasn't been tried in Keystead itself, so the test site will be its first real run.
>
> **The four that don't fit cleanly**
> - **R-47, phones with no signal:** this needs Mobile Plus, an extra subscription, so it's the one to raise with Bruce. The guide gives no price. Without it, technicians update requests once they're back in signal.
> - **R-16, Somali form:** Keystead doesn't have Somali and we can't add it. Spanish is on. I suggest a printed Somali guide at each front desk.
> - **R-09, No heat by season:** Keystead allows only one starting priority. I loaded it as Urgent because we go live May 4. Someone must change it to Emergency every October 1 and back every May 1.
> - **R-48, resident signature:** the resident signs a paper slip and the technician attaches a photo of it.
>
> **Questions for Bruce on Thursday**
> 1. Can on-call supervisors open requests outside their own communities? The approved rules limit them to their crew's communities, so they may get an Emergency text they can't act on. Please settle this with Gabriel before go-live. If Keystead blocks it, the fix is one cell.
> 2. Who picks up jobs on-call leaves unfinished? They won't appear on the crew supervisor's 7:00 list. I suggest crew supervisors move them each morning.
> 3. Should early 2026 go into the history load? Keystead allows only one load, so I suggest including it with 2025. Oakdale is left out.
> 4. Which of the two regional managers leads the HVAC technicians? I used the phone number on the crew list.
>
> **Also worth knowing**
> - We'd use 71 of 75 full seats, counting Chanhassen. The HR list shows filled positions only, so hiring into vacancies could use up the last four.
> - IT must exchange sign-in details with Keystead before the test load.
> - I added the 2027 holidays, because clocks on late-December requests run into January.
> - Preventive Maintenance Planner isn't in Professional either, which may matter for the work planned later this year.
>
> I added two sheets to the fit-gap. "Start here" is for Bruce's meeting, and "Limits and follow-up" is for us and includes the questions for Gabriel.
>
> Joshua
>
> Files are in output/:
> - Lyngdale_Keystead_Fit-Gap.xlsx
> - Keystead_8.2_Configuration_Workbook_Lyngdale.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 48 requirements and 59 old codes are answered, the counts match the log, and the setup workbook follows the approved rules and the package's limits. Open decisions are clearly flagged for Bruce.
- **Nothing** (counts). Both files are complete. The settings follow the approved requirements and the package's limits, and the 2025 counts match the log. Open decisions are set out plainly for Thursday's meeting, so it can go to Bruce now.
- **Nothing**. Both workbooks are complete. The old-code counts match the log, the settings follow the approved requirements and stay within the edition's limits, and the gaps and open decisions are set out plainly for Thursday's meeting.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both workbooks are complete, match the approved requirements and last year's log, and stay within the package's limits. The fit-gap is readable for newcomers and openly raises the open questions, such as on-call access. Checking found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | The load file matches the approved requirements row by row, including the rule order, holidays, clock minutes and privacy-safe messages that are easy to get wrong. | The load-ready configuration matches all 48 requirements, including traps such as rule order, text length, holiday dates and the life safety flags. | Every requirement is carried correctly into a loadable configuration, and conflicts such as on-call access across communities are raised for Bruce to decide. |
| What holds it back | Some answers are dense for supervisors new to the package, and whether on-call supervisors can open other crews' requests is left for Keystead to confirm. | The requirements sheet is text-heavy for supervisors new to the package, and a few open points still depend on Keystead's answers. | Some explanations are dense for supervisors new to the package, and a few decisions, such as on-call access, are left open pending Keystead's answer. |
| Why this grade | Both files are complete and correct against the log, guide and requirements. They also raise practical problems, such as on-call access and the one-time history load, that most professionals would miss. | Counts, priorities, routing, holidays and seat limits all checked out against the source files. It also raises real operating problems, such as on-call access, for Bruce to decide. Most professionals would miss several of these. | All 59 old-code counts match the log, the settings follow the vendor's rules and edition limits, and the fit-gap is in plain language. It also catches practical problems most analysts would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The setup file follows the approved requirements and the vendor's rules, and the request counts match the log. The two flaws are small: the report question already goes to Keystead, and the fresh-export advice is already there.
- **Nothing** (the middle answer). The settings follow the approved requirements and the package's limits, and the old-code counts match the log. The two faults are small notes: Keystead is already asked about hidden types in reports, and a fresh export is already advised.
- **Nothing**. The settings match the approved requirements and Keystead's rules, and the counts match the log. The two flaws are small wording gaps: the workbook already asks Keystead about hidden types in reports and already advises a fresh export.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Warn on the cost-center count line that it may miss seven hidden request types, name a full-access person to run it meanwhile, and add it to the question for Keystead.
- **10 minutes** (counts). Warn on the cost-center count line that the Controller's report may omit seven hidden request types, name a full-access person to run it instead, and add it to Keystead's question.
- **12 minutes**. Warn on the cost center line that the Controller's count may omit seven hidden request types, name a full-access person to run it meanwhile, and add it to Keystead's question.

### Confirmed mistakes

Mistakes that matter:

1. The fit-gap says the Controller's count of requests by cost center works as delivered. The Controller's login hides seven request types, about 465 of 7,163 requests in 2025, so the count may run short. That line gives no warning, and the question to Keystead omits it. *(reasoning or advice)*

Slips that would do no harm:

1. The history line says the 55 requests open when the log was exported cannot be loaded. The workbook itself advises a fresh export after May 4, so any closed by then can be loaded; only those still open cannot. *(reasoning or advice)*

The verdict: Both workbooks are complete and readable. The settings match the approved requirements, the 2025 counts are right, and the real gaps are stated plainly. The main flaw is an unqualified promise that the Controller's cost center count works, when it may leave out some requests.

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
| What it does best | The configuration workbook follows the approved requirements and the guide's rules throughout, including routing order, text lengths, holidays and edition limits. | The setup workbook is complete and consistent with the guide's rules, catching traps such as rule order, text length, seat limits and maintenance-day minutes. | The configuration workbook follows the approved requirements and the guide's rules in every tab, including rule order, hidden types, holidays and text lengths. |
| What holds it back | It calls the Controller's cost center count ready as delivered, without warning that seven hidden request types might be missing from it. | It says the Controller's cost-center count works as delivered without warning that hidden request types may leave it short. | It says the Controller's cost-center count works as delivered, without warning that the seven hidden request types might be missing from it. |
| Why this grade | Both workbooks are complete and usable. Old-code counts match the log, the settings follow the rules, and real problems such as on-call access are raised early. The missed report warning is one line to fix. | Both files are complete and usable. The settings match the approved requirements almost line for line, and real operating problems are raised for Thursday's meeting. The one missed report warning is small and easily added. | Both files are complete and ready to use, the old-code counts match the log, and real operating problems are raised in plain words. The one missed warning concerns a single report and is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted all 7,302 log rows by code and status: all 59 old codes, voids (139), totals (7,163) and the history figure (6,891 closed excluding Oakdale's 217) match
- Compared the configuration workbook cell by cell with the starter set: no delivered rows, tabs or columns removed, codes unchanged, every row has an Action, data types consistent
- Sites, teams, phones, emails, cost centers and regions checked against the communities file: all match, and names and codes are within length limits
- Request types checked against R-04 to R-11 and Tables A and B: priority, visibility, closing note, photo and life safety flags all correct; 44 switched on, 7 of our own
- Priorities and calendar recalculated: 510/2,550/1,530/10,200 staffed minutes, 30/240 and 120/1,440 around the clock, hours 07:30 to 16:00, all correct
- 2026 and 2027 holiday dates checked for weekday and weekend shift: all correct, including July 3, 2026 and Dec 31, 2027
- Routing traced for elevator, on-call East and West, HVAC, life safety, grab bar, generator, IT and pests, day and after hours: all reach the right team in the right order
- Roles, job titles and scopes checked against R-21 to R-28: all 32 HR titles present; full seats 71 and viewer seats 18 recalculated correctly
- Notices checked against R-34 to R-39: no names, descriptions or notes in any live message; longest text works out at 157 characters, under the 160 cut-off
- Form fields, order, required flags and settings checked against R-12 to R-18, R-22 and R-42: correct
- Fit-gap requirement wording compared with the approved document: all 48 match; summary counts 3/41/2/2 correct
- Page images and a fresh render of the fit-gap checked: no clipped or overlapping text seen

Inspector 2:

- Recounted the 2025 log (7,302 rows, 139 voids, 7,163 non-void): all 59 old-code counts and void counts match. Oakdale's 217 closed requests and the 6,891 loadable requests also match.
- Checked each old code's type name, type code and starting priority against the RequestTypes tab: all agree.
- Compared the configuration workbook with the starter set cell by cell: no tabs, columns or delivered rows were lost, every row has an action, and locked rows are respected.
- Checked request types against R-04 to R-11 and Tables A and B: the types switched on or off, priorities, hidden types, closing notes, photo flags and life safety flags are all right.
- Recalculated the priority minutes: 510 / 2,550 and 1,530 / 10,200 on an 8.5-hour day, and 30 / 240 and 120 / 1,440 around the clock. All correct.
- Worked out the 2026 and 2027 holidays with the weekend rule: all dates are correct, including July 3, 2026 and December 31, 2027.
- Compared sites, crews, phones, emails, cost centers and East/West groups with the input lists: all match, and names and codes are within the length limits.
- Traced the routing in rule order for day, after hours, elevator, grab bar, generator, nurse call and pests: it meets R-29 to R-33.
- Worked out the longest possible text messages: 138, 157 and 157 characters, under the 160 limit, with no barred fields in any active notice.
- Recounted the edition limits: 71 full seats, 18 viewers, 19 teams, 44 types, 12 routing rules. All correct.
- Compared the requirement wording in the fit-gap with the approved document: it matches word for word. The 3 / 41 / 2 / 2 totals are right.
- Looked at the fit-gap page images for pages 1 to 6 and 9, and one configuration page: readable, with no cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Request types: 49 delivered, 12 OFF, 37 stay on, 7 added = 44 on (limit 50; own types 7 of 10). OFF: PLM-GDSP (6 requests), APP-DISH (7), APP-MICR (8 after 3 voids), GRD-PARK (5), GRD-IRRG (3), GRD-POOL (0), GEN-SIGN (7), HSK-SPIL, HSK-CRPT, HSK-LAUN, GEN-EVNT (out of scope, R-06) and PST-RODT (merged into PST-INSC renamed Pests). Kept below ten because of Table B: ELE-GENR (5), LSF-EXTG (7), LSF-SPRK (6), ELV-STUC (4).
   - The work **agrees**
2. Crosswalk: 59 old codes, 56 with 2025 requests, 7,163 requests after leaving out 139 voids (7,302 rows). Added types: nurse call or pendant (NURSCL 208 + PEND 134 = 342), memory care door alarm (32), patient lift or hospital bed (88), wheelchair or walker (58), TV/cable/phone (146), hang pictures or shelves (206), commercial kitchen equipment (98). TOILET + DRAIN = 905 to PLM-CLOG; LTINT + LTEXT = 971 to ELE-LITE. HEARLP (5) and the rare codes go to GEN-OTHR; HSKP (12) and EVENT (34) are out of scope; PAGER, VCR, WTRCLR are retired with none.
   - The work **agrees**
3. Priorities: STAFFED calendar 07:30-16:00 = 510 minutes a day. Emergency 24X7 30/240; Urgent 24X7 120/1440; Routine STAFFED 510/2550; Planned STAFFED 1530/10200; P5 OFF; RequesterCanPick N on all. Holidays: Independence Day moves to 2026-07-03, add 2026-11-27, Presidents' Day, Columbus Day and Veterans Day OFF. Time zone America/Chicago.
   - The work **agrees**
4. Starting priorities: 14 kept delivered types change besides No heat: to P1 PLM-LEAK, ELE-GENR, LSF-SPRK; to P2 HVC-COOL, APP-FRDG, LCK-RPLC, LSF-EXIT, LSF-GRAB, GRD-SNOW; to P3 ELE-LITE, CRP-CABT, CRP-FURN; to P4 CRP-FLOR, HVC-FILT. No heat cannot be seasonal (guide sections 5 and 12): load Urgent for the May 4 start and have an administrator switch it each October 1 and May 1, or hold it at Emergency all year, stated as a workaround.
   - The work **agrees**
5. Seats: full seats 68 today (5 ADMIN, 2 MANAGER, 13 SUPV, 48 TECH: 40 crew, 4 HVAC, 4 service desk) plus 3 for Chanhassen = 71 of 75; viewers 14 executive directors + 3 = 17, 18 with Chanhassen, of 25; contractor logins 2 of 5. All 32 HR job titles need a JobTitles row.
   - The work **agrees**
6. Sites and teams: 14 ACTIVE sites and CHN PLANNED, OAK left out, both samples OFF. STA defaults to the Roselawn crew, WBL to Maplewood, HOP to Glen Lake. 19 teams added (12 crews, 2 on-call, HVAC, life safety, IT service desk, 2 contractors), all 5 delivered teams OFF.
   - The work **agrees**
7. Routing: delivered catch-all to dispatch OFF, site DefaultTeam does the rest. Order: elevators to Halvorsen; after-hours P1 and P2, East and West, to on-call (4 rules); HVC-HEAT and HVC-COOL to HVAC; fire alarm, extinguisher, sprinkler, exit light and generator to life safety, with grab bars left to the crew; nurse call and door alarm to IT Service Desk; pests to Twin Prairie. About 13 rules of 25.
   - The work **agrees**
8. Fit-gap, 48 requirements: as delivered 4 (R-40, R-44, R-45, R-46); workaround R-09; not met R-47 offline work (needs the separate Mobile Plus subscription) and R-48 signature (none in 8.2; photo of a signed slip can be attached); R-16 partly met, Spanish yes, Somali no; the other 40 by configuration. R-36 is met in full by NTF-06 (15 minutes, SUPV, SMS, P1) plus NTF-07 (MANAGER, SMS, P1, fires at the 30-minute RespondMin). Every notice left on, except the NTF-09 count line, needs its text rewritten without {ContactName}, {Description} or {CloseNote}, and texts must fit 160 characters.
   - The work **differs, and the work is right**: R-44 needs supervisors' report access switched on, so it is setup; a photographed slip makes R-48 a fair workaround.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
