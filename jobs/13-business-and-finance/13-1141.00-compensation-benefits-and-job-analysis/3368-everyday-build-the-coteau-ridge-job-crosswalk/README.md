# Build the Coteau Ridge job crosswalk

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Compensation, Benefits, and Job Analysis Specialists](../README.md) › everyday assignment for O\*NET task 3368

> **O\*NET task:** Research job and worker requirements, structural and functional relationships among jobs and occupations, and occupational trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match an acquired farm equipment dealer's 43 jobs and 216 employees to the buyer's job catalog, and profile the jobs that do not fit. |
|:---|:---|
| Employer (invented) | Norvald Equipment Company, Fargo, ND |
| To hand over | Excel workbook with job crosswalk, employee assignments, requirement gaps and unmatched job profiles |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#coteau-ridge-integration** · Tuesday, November 10, 2026
>
> **Linda Sullivan** 9:14 AM  
> morning Jose! the Coteau Ridge stuff finally all showed up, so the job crosswalk is yours if you're good with that 🙂
>
> **Linda Sullivan** 9:15 AM  
> 7 stores plus their back office, 43 job titles, 216 people. need each of their jobs matched to ours in the catalog, then every employee tagged with a Norvald job code. effective date is Jan 4, 2027
>
> **Linda Sullivan** 9:17 AM  
> in the folder:
> - their position write-ups (from Maxine Richardson, their HR person)
> - roster
> - Jin's notes from calls with their managers last week. some of those write-ups are pretty old so lean on the notes
> - our catalog
> - the mapping guide + blank crosswalk template
>
> **Andrew Lynch** 9:21 AM  
> hey, for HRIS I just load the employee tab. one row per person and job codes typed exactly like the catalog and I'm happy
>
> **Linda Sullivan** 9:24 AM  
> 👍 fill in all four tabs in the template: crosswalk, employee assignments, requirement gaps, unmatched jobs
>
> **Linda Sullivan** 9:26 AM  
> on the unmatched ones, ops is keeping irrigation and the spray drone service, so whatever doesn't fit our catalog needs a real profile. what the job is, what it takes to do it, where it sits next to our jobs. Isabella Hanson will read that tab to decide if we add jobs
>
> **Linda Sullivan** 9:27 AM  
> skip grades and pay, that's a later round. just the jobs for now
>
> **Linda Sullivan** 9:29 AM  
> one Excel file back to me is all I need, call it Coteau_Ridge_Job_Crosswalk.xlsx. end of day Monday the 16th works. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coteau\_Interview\_Notes\_Olson.docx](inputs/Coteau_Interview_Notes_Olson.docx) · Word document, 38 KB
- [Coteau\_Ridge\_Position\_Writeups.docx](inputs/Coteau_Ridge_Position_Writeups.docx) · Word document, 42 KB
- [Coteau\_Ridge\_Roster\_2026-11-06.xlsx](inputs/Coteau_Ridge_Roster_2026-11-06.xlsx) · Excel workbook, 19 KB
- [Job\_Crosswalk\_Template.xlsx](inputs/Job_Crosswalk_Template.xlsx) · Excel workbook, 9 KB
- [Norvald\_Job\_Catalog\_2026-10.xlsx](inputs/Norvald_Job_Catalog_2026-10.xlsx) · Excel workbook, 18 KB
- [TR-114\_Job\_Mapping\_Guide.pdf](inputs/TR-114_Job_Mapping_Guide.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Coteau\_Ridge\_Job\_Crosswalk.xlsx](output/Coteau_Ridge_Job_Crosswalk.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Linda, the crosswalk is done, with all four tabs filled in. All 43 titles and all 216 people have a line, and every code and title on the employee tab matches the catalog. Three jobs, covering eight people, have no catalog match and need a decision.
>
> | Rating | Titles | People |
> |---|---|---|
> | Full | 29 | 183 |
> | Close | 7 | 16 |
> | Blend | 4 | 9 |
> | None | 3 | 8 |
>
> **Needs a decision before January 4**
> - **Isabella:** The three unmatched jobs are Irrigation Technician (5), Irrigation Crew Lead (1) and Spray Drone Operator (2). I suggest adding all three; the profiles are on tab 4.
> - **Andrew:** Those eight people show NONE in the job code column. You'll need new codes or a placeholder before you load.
>
> **Changes the stores will notice**
> - **Service Manager:** This splits into two jobs. Webster, Morris and Milbank stay Service Manager. The other four stores become Service Foreman, because those managers spend 60% of their time on repairs.
> - **Used Equipment Manager:** This becomes Used Equipment Coordinator, because the sales managers took over pricing in 2024.
> - **Precision Farming Specialist:** This becomes Precision Ag Sales Consultant as a blend. Half the job is now selling, with a quota.
> - **Store Manager:** Webster, Morris and Milbank are level II, and the other four are level I.
> - **Service Technicians:** The 48 fall into 14 at level I, 18 at II, 12 at III and 4 Master. Fourteen are on Cert hold for Technical Training.
>
> **Follow-up for HR and the stores**
> - **Requirement gaps:** 14 people miss one catalog minimum each. The most pressing is a Morris truck driver (1397) with a Class B CDL where we require Class A. Three road technicians and the Wheaton foreman lack the Advanced certification.
> - **Medical cards:** Four truck drivers have DOT medical cards that expire in March 2027.
> - **Drone service:** It runs under Coteau's own FAA Part 137 certificate. Someone should confirm before closing that it carries over to us.
>
> Where the write-ups and Jin's notes disagreed, I used the notes. The job families and SOC codes for the three unmatched jobs are my suggestions. Grades, pay and FLSA status are left out.
>
> The file is `output/Coteau_Ridge_Job_Crosswalk.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 216 employees and 43 jobs are covered. Codes, titles, experience, technician levels and requirement gaps matched the source files when recomputed. The three jobs with no match have full profiles Isabella can decide from.
- **Nothing** (counts). All 216 employees appear once with valid codes. Technician levels, experience and the 14 requirement gaps agree with the roster and guide. Interview changes were followed, and the three unmatched jobs have profiles Isabella can decide from.
- **Nothing**. All 216 employees and 43 job titles are covered. Codes, experience figures, technician levels and the 14 requirement gaps match the source files when recalculated. Outdated job write-ups were corrected from the interviews, and the three unmatched jobs have usable profiles.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 216 employees and 43 job titles are matched correctly to the company's catalog, following its mapping guide and the newer manager interviews. The requirement gaps are complete, and the three unmatched jobs have usable profiles. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 216 employees carry a correct job code, with experience, certification holds and all 14 requirement gaps matching the roster and catalog. | Every job and all 216 employees are coded by the guide's rules, using the manager interviews wherever old write-ups were out of date. | All 216 people carry the right job code, experience figure and certification level, and all 14 requirement gaps are caught with the roster evidence shown. |
| What holds it back | The unmatched-jobs tab packs long text into narrow cells, so Isabella Hanson will find it dense to read, especially if printed. | Text cells on the crosswalk and unmatched-jobs tabs are dense, and there is no short summary of the open decisions for Linda or Isabella. | The unmatched-job profiles are packed into dense spreadsheet cells, so the decision-maker must work to find the recommendation to add each job. |
| Why this grade | Every employee code, experience figure and gap checked out against the source files. It caught the outdated job descriptions, split jobs correctly, and gave decision-ready profiles for the three jobs that fit nothing. Most professionals would slip somewhere. | All four tabs are complete and ready to load. The tricky splits, certification holds and requirement gaps are handled correctly, and the three new-job profiles give the decision maker a clear recommendation. Testing found no mistake that matters. | I rechecked every employee against the roster, catalog and guide and found no errors. It splits jobs correctly, trusts interviews over old write-ups, and gives usable profiles for the three unmatched jobs. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 216 employees and 43 titles are covered. Codes, experience, technician levels and requirement gaps matched my recheck against the source files. The three unmatched jobs have profiles full enough to decide on.
- **Nothing** (counts). All 43 job titles and 216 employees are covered. Codes, experience, technician levels and requirement gaps matched my recheck against the source files, and the three unmatched jobs have full profiles ready for a decision.
- **Nothing**. All 216 people and 43 titles are covered. Job codes, experience, technician levels and gaps matched my recheck against the roster and catalog. The unmatched-job profiles give enough to decide on, and the cover message flags the open decisions.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 43 job titles and 216 employees are matched correctly to the catalog, with the right technician levels, certification holds and 14 requirement gaps. The three unmatched jobs have clear, usable profiles. Checking against the source files turned up no mistakes.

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
| What it does best | Every one of 216 people is coded correctly, with technician levels, certification holds and all 14 requirement gaps matching the roster and guide. | All 216 people carry the right job code, technician level and requirement-gap flag, with outdated write-ups correctly overridden by the interview notes. | Every one of 216 employees has a correct job code, with technician levels, certification holds and requirement gaps matching the roster and the mapping guide. |
| What holds it back | The unmatched-job profiles are packed into dense spreadsheet cells, which makes the tab Isabella must decide from harder to read. | The unmatched-job profiles are packed into dense spreadsheet cells, which makes the tab Isabella must decide from harder to read. | The crosswalk notes and unmatched-job profiles are dense blocks of small text in wide cells, slow to read or print. |
| Why this grade | I rechecked all 216 employees against the roster and catalog and found no errors. It follows the interviews over outdated write-ups, splits jobs correctly, profiles the three new jobs usefully, and flags real follow-ups. | My recheck of every employee's code, experience, technician level and gaps found no errors. Tricky splits and changed jobs were caught, the three new-job profiles support a decision, and the message flags what needs action. | Recalculating all 216 people turned up no coding errors. It catches the outdated write-ups, splits jobs by level and store size, and gives decision-ready profiles for new jobs. Most professionals would slip somewhere in this much detail. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared Emp IDs on tab 2 with the roster: all 216 are there once each, with the right location and the write-up title (hand-typed variants normalised).
- Recalculated related experience to 1/4/2027 for all 216 people: every figure agrees to rounding.
- Re-levelled all 48 shop technicians from experience and certification: 14 / 18 / 12 / 4 agrees person by person, and the 14 Cert hold notes are on the right people with the right supported level.
- Rebuilt the requirement gaps against catalog education, experience, license and certification minimums: the same 14 people and the same gaps, none missing or extra.
- Checked codes, titles, families and SOC codes against the catalog: all match exactly on tabs 1 and 2.
- Reworked match ratings and time shares from the write-ups and interview notes: Full, Close, Blend and None and the percentages follow the guide, and the interview overrides were applied (Service Manager split, Precision Farming Specialist, Used Equipment Manager, Truck Dispatcher).
- Counted store sizes: Webster 53, Morris 53, Milbank 41, Sisseton 20, Britton 15, Wheaton 14, Ortonville 11, with the Webster Office left out. The Store Manager I / II split is right.
- Checked technician counts per store and direct reports for Parts Managers and Sales Managers: the stated figures agree with the roster.
- Compared the Requirement Differences column with each write-up and the catalog minimums: no wrong statement found.
- Checked the three unmatched-job profiles against the write-ups and interviews: duties, percentages, licenses, pivot counts and acreage agree, and the suggested SOC codes are reasonable.
- Checked the totals in the message: 29/7/4/3 titles, 183/16/9/8 people, four DOT cards expiring 3/2027 and three road technicians without Advanced all agree.
- Rendered the workbook and viewed tabs 1 and 4: no clipped or overlapping text. All four template tabs are filled, headers and the rating dropdown are intact, and there is no grade, pay or FLSA content.

Inspector 2:

- Roster to employee tab: all 216 IDs present once; locations, cleaned-up titles and cert tiers match the roster
- Job codes, titles, families and SOC codes compared with the catalog: all exact; NONE used only for the 8 people in the three unmatched jobs
- Related experience recalculated to 1/4/2027 for all 216 people: all agree to rounding
- Service Technician levels recalculated person by person: 14 / 18 / 12 / 4, all agree; the same 14 people are on Cert hold, with the right higher level named in each note
- Requirement gaps rebuilt from education, experience, license and certification minimums: the same 14 people and the same gaps
- Store sizes recounted (53, 53, 41, 20, 15, 14, 11; office 9 kept separate): Store Manager I/II split is right
- Technician counts by store and sales manager direct reports (9 and 12) recounted: correct
- Match ratings and percentages worked out from the write-ups with interview overrides: 29 Full, 7 Close, 4 Blend, 3 None, covering 183 / 16 / 9 / 8 people; all agree
- Interview changes (Service Manager split, Precision Farming Specialist, Used Equipment Manager, Truck Dispatcher) applied correctly
- Requirement Differences column checked against write-ups and catalog: no errors found
- Unmatched job profiles checked against write-ups and interview notes: duties, percentages, volumes, licenses and reporting lines agree; SOC codes and titles are valid 2018 codes
- Message claims checked, including four DOT medical cards expiring 3/2027, the Class B driver 1397 and the three road technicians plus the Wheaton foreman: all true
- Layout checked by rendering the crosswalk and unmatched jobs tabs at high resolution: no cut-off text; both leave employees are noted; no pay, grade or FLSA data included

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tie-out: 43 acquired titles and 216 employees, counting two on leave. 208 get a catalog code and 8 are NONE. The crosswalk has 48 rows because Service Technician splits four ways and Service Manager and Store Manager split two ways each.
   - The work **agrees**
2. The 48 shop Service Technicians split by experience at 1/4/2027 and certification tier, both minimums needed: SVC-121 = 14, SVC-122 = 18, SVC-123 = 12, SVC-124 = 4. The 12 Road Technicians all go to SVC-130.
   - The work **agrees**
3. Cert hold applies to 14 shop technicians whose experience alone would support a higher level: Emp IDs 1135, 1138, 1148, 1168, 1197, 1272, 1345, 1380, 1395, 1417, 1521, 1564, 1578, 1583.
   - The work **agrees**
4. Titles that split by scope: Service Manager is SVC-160 at Webster, Morris and Milbank (3) and SVC-140 Service Foreman at the other four stores (60% hands-on per the Matthews interview). Store Manager is STR-602 at Webster, Morris and Milbank (3) and STR-601 at the other four, from roster store headcounts (Webster 53, Morris 53, Milbank 41, Sisseton 20, Britton 15, Wheaton 14, Ortonville 11; 30 is the line).
   - The work **agrees**
5. Four blends, with primary and secondary shares: Precision Farming Specialist PRC-230 50% / PRC-220 40% (interview replaces the 2019 write-up); Truck Dispatcher LOG-510 50% / LOG-501 40% (interview); Office Manager FIN-705 45% / STR-620 35%; HR/Payroll Manager HRS-810 50% / FIN-740 35%.
   - The work **agrees**
6. Close matches: Bookkeeper FIN-701 70%, IT Coordinator ITS-901 65%, Service Coordinator SVC-150 75%, Warranty Clerk SVC-155 65%, Precision Technician PRC-210 70%, Inventory Control Clerk PTS-330 75%, Rental Desk SLS-450 65%. Level-driven Full matches: Used Equipment Manager is SLS-440 (95%, no pricing authority or reports), Controller is FIN-720, General Manager is STR-610.
   - The work **agrees**
7. Unmatched: Irrigation Technician (5, Morris), Irrigation Crew Lead (1, Morris), Spray Drone Operator (2, Wheaton), because catalog duties cover under half of the time. Reasonable 2018 SOC codes: 49-3041 (irrigation systems are in its definition), 49-1011 for the lead, 37-3012 for the drone operator. Nearest jobs are the Service Technician series or SVC-130, SVC-140, and PRC-210/PRC-220; profiles should show the 480-volt, heights and boom truck work, and Part 107 plus SD and MN applicator licenses.
   - The work **agrees**
8. Requirement gaps against catalog minimums: 14 employees: 1213 Controller (FIN-720: edu Associate &lt; Bachelor's degree); 1575 Marketing & Events Coordinator (MKT-951: edu Associate &lt; Bachelor's degree); 1035 Road Technician (SVC-130: cert Core &lt; Advanced); 1447 Precision Technician (PRC-210: edu HS/GED &lt; Postsecondary certificate); 1529 Key Account Sales (SLS-420: exp 5.4 &lt; 7); 1720 Territory Salesman (SLS-410: exp 1.1 &lt; 2); 1562 Road Technician (SVC-130: cert Core &lt; Advanced); 1397 Truck Driver (LOG-501: lic CDL B); 1607 Senior Parts Counterperson (PTS-320: exp 3.6 &lt; 5); 1278 Precision Farming Specialist (PRC-230: edu HS/GED &lt; Associate degree); 1187 Road Technician (SVC-130: cert Core &lt; Advanced); 1235 Truck Driver (LOG-501: edu No diploma &lt; HS diploma/GED); 1691 Territory Salesman (SLS-410: exp 1.4 &lt; 2); 1028 Service Manager (SVC-140: cert Core &lt; Advanced).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
