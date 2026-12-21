# Estimate the Carding Mill electrical replacement budget

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 20729

> **O\*NET task:** Estimate labor, material, or construction costs for budget preparation purposes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a full cost estimate for replacing a small hydro station's transformer and switchgear, and explain it to the finance chief in a two-page memo. |
|:---|:---|
| Employer (invented) | Longfellow River Power Company, Portland, ME |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 52) |
| Left for a person after the AI | **15 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Carding Mill electrical replacement, CM-26-104: the budget estimate is yours now**
>
> Monday, March 16, 2026
>
> I'm out from tomorrow for about ten weeks, so you're finishing this one. The scope, drawings, schedules and quotes are done. The estimate isn't started.
>
> Pamela Evans needs a number for the capital budget. She takes it to the Capital Committee on April 14 and the Board votes June 10. She is carrying \$1.9 million, all in FY27, from a one-page figure I did in 2024. Don't lean on it.
>
> I need two things from you by Friday, March 27:
>
> 1. **The estimate, as an Excel workbook (.xlsx).** Build it up from the schedules and drawings, with live formulas, to ES-07. Cover the whole job, through return to service.
> 2. **A memo to Pamela, as a Word file (.docx), two pages at most.** She'll hand it to the committee as is, and most of them aren't engineers.
>
> The memo has to give:
>
> - the total to budget, with a range, and how much falls in each fiscal year
> - the outage dates the number is built on
> - which 5 kV gear quote we're carrying, and why
> - what the outage costs us in generation
> - what moved the number from \$1.9 million, in dollars
> - an answer for Joyce Baker on her March 12 note about the gear
>
> Everything I have is in the folder:
>
> - scope (Rev B), drawings and schedules
> - the T1 quote and two gear quotes
> - last November's site walk, with the oil lab report at the back
> - the 2026 unit cost book and ES-07
> - closed job hours from Jamal
> - ten years of daily generation
> - the email thread with everyone's dates and limits
>
> I haven't chased the vendors for anything further and you won't be able to before the 27th. Where you have to make a call, make it, and write down what you assumed.
>
> Kwame Herrera  
> Electrical Engineering, Longfellow River Power Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CM-26-104\_Drawings\_30pct.pdf](inputs/CM-26-104_Drawings_30pct.pdf) · PDF, 17 KB
- [CM-26-104\_Schedules\_RevB.xlsx](inputs/CM-26-104_Schedules_RevB.xlsx) · Excel workbook, 11 KB
- [CM-26-104\_Scope\_RevB.docx](inputs/CM-26-104_Scope_RevB.docx) · Word document, 39 KB
- [Carding\_Mill\_Daily\_Generation\_2016-2025.csv](inputs/Carding_Mill_Daily_Generation_2016-2025.csv) · CSV table, 110 KB
- [Closed\_Job\_Hours.xlsx](inputs/Closed_Job_Hours.xlsx) · Excel workbook, 9 KB
- [ES-07\_Capital\_Estimates\_Issue4.docx](inputs/ES-07_Capital_Estimates_Issue4.docx) · Word document, 38 KB
- [Email\_Carding\_Mill\_dates\_and\_limits.eml](inputs/Email_Carding_Mill_dates_and_limits.eml) · email, 3 KB
- [Quote\_5kV\_Gear\_Breakwater\_BP-3318.pdf](inputs/Quote_5kV_Gear_Breakwater_BP-3318.pdf) · PDF, 3 KB
- [Quote\_5kV\_Gear\_Penhallow\_26-0217.pdf](inputs/Quote_5kV_Gear_Penhallow_26-0217.pdf) · PDF, 5 KB
- [Quote\_T1\_Cumberland\_Ridge\_CR-60412.pdf](inputs/Quote_T1_Cumberland_Ridge_CR-60412.pdf) · PDF, 5 KB
- [Site\_Walk\_Carding\_Mill\_2025-11-06.pdf](inputs/Site_Walk_Carding_Mill_2025-11-06.pdf) · PDF, 115 KB
- [Unit\_Cost\_Book\_2026.xlsx](inputs/Unit_Cost_Book_2026.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CM-26-104\_Budget\_Memo.docx](output/CM-26-104_Budget_Memo.docx) · Word document, 39 KB
- [CM-26-104\_Capital\_Estimate.xlsx](output/CM-26-104_Capital_Estimate.xlsx) · Excel workbook, 160 KB

CM-26-104\_Budget\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CM-26-104_Budget_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CM-26-104_Budget_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the estimate workbook and the two-page memo to Pamela. **The number is \$3,630,000, with a range of \$3,080,000 to \$4,530,000, not \$1.9 million.**
>
> | | FY27 | FY28 | FY29 |
> |---|---|---|---|
> | To budget | \$690,000 | \$1,190,000 | \$1,750,000 |
>
> - **Outage:** July 10 to September 20, 2028, on five tens. Ordered the day funds open, T1 can't arrive before December 2027, so summer 2027 is out. There are seven working days of slack before September 30.
> - **Gear:** The estimate carries Penhallow, at \$477,850 before tax for the full E-103 scope. Breakwater comes to \$295,650, but it isn't metal-clad or drawout.
> - **Lost generation:** About \$170,000, shown separately from the capital total.
> - **Joyce:** Doing the gear alone in 2027 is possible but adds about \$320,000. The memo recommends the \$16,400 G2 breaker rebuild this August instead.
>
> **Not in Scope Rev B, now in the estimate**
> - **T1 oil:** The lab found 67 and 69 ppm PCB, so it's PCB-contaminated and the NON-PCB decal is wrong. Amber should know now.
> - **Oil containment:** The 2023 spill plan commits us to build a basin with this job.
> - **Canal bridge:** It's posted at 24 tons and the crane weighs 66, so I carried a temporary bridge.
> - **Asbestos:** I presumed it in the old cubicles, which adds a week to the outage. It hasn't been sampled.
> - **Diesel generator:** It keeps the sump pumps running while the station is dead.
>
> **My calls to check**
> - **Order dates:** T1 on September 14, 2026 and the gear on March 15, 2027. Ordering T1 in July would run out the maker's free six-month hold before the outage.
> - **Labor:** 1.34 times book hours, from three closed jobs, with vendor rework taken out.
> - **Contingency:** 13%. I set the percentages, and several risk amounts are my judgment.
> - **Relay settings and arc-flash study:** Carried separately at about \$40,000, because the design fee doesn't name them. Take them out if the fee covers them.
>
> **Still open**
> - All three vendor quotes lapse before the Board votes. I allowed 5% a year growth.
> - Penhallow quoted from Rev A drawings and needs to confirm Rev B.
> - Conduits C4, C5, C7 and C10 look too small for their cables. I priced them as drawn.
>
> The memo is dated March 27 and comes from "Electrical Engineering"; add a name before it goes to Pamela.
>
> Files are in output/:
> - CM-26-104_Capital_Estimate.xlsx
> - CM-26-104_Budget_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The total, dates, vendor choice and answer to Joyce are sound and well supported. The known slips move about \$20,000 between years or leave the rounded total unchanged, so the committee's decision would be the same.
- **Nothing** (the middle answer). The total, range, dates, quote choice and answer to Joyce are sound and clearly explained. The faults are small: \$20,000 in the wrong year, one thin explanation, one more undersized pipe. None changes what the committee decides.
- **Nothing**. The total, range, dates, supplier choice and answer to Joyce are sound and traceable. The known slips move about \$20,000 between years, or shorten an explanation. None changes the committee's decision, and contingency covers the rest.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Check the cable count for C11, then add it as the worst case to the undersized-conduit notes in the workbook's Assumptions and Contingency sheets and the cover message.
- **15 minutes** (counts). Check C11's 19 cables against the pipe size, then add it, marked as the worst, to the too-small list in the workbook's assumptions and contingency notes and the cover message.
- **15 minutes**. Add C11 as the worst case to the too-small conduits named in the workbook's assumptions and contingency notes and the cover message, after confirming that a larger pipe costs little.

### Confirmed mistakes

Mistakes that matter:

1. The work lists four conduits as too small for their cables but misses the worst one, C11. This 1-inch pipe to the remote-control cabinet is meant to hold 19 cables, which cannot physically fit. It should be on the list. *(missing)*

Slips that would do no harm:

1. The memo explains the \$260,000 rise in field labor only as more hours. Hours and rate account for about \$149,000. The other \$109,000 is overtime, crew living costs and contractor set-up, which the memo never mentions. *(missing)*
2. Some June 2028 costs (bridge rental, a battery-test trip, a week of site supervision) are placed in the following fiscal year. About \$20,000 should move, making FY28 about \$1,210,000 and FY29 about \$1,730,000. The total is unchanged. *(fact or figure)*
3. The estimate allows four crane days for the first lift, but its own schedule runs from July 7 to July 13, which is five working days. One more day adds about \$9,000 and does not change the rounded total. *(fact or figure)*

The verdict: A sound, well-sourced \$3.63 million estimate and a clear two-page memo that catch the costs the scope missed and answer every question asked. The flaws are small: one badly overfilled conduit goes unflagged, and about \$20,000 sits in the wrong year.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It finds costs the scope left out (PCB oil, containment basin, weak bridge, asbestos, sump power) and prices each in a live, traceable workbook. | It finds the costly items the scope left out, such as PCB oil, the weak bridge and the containment basin, and prices them in a live, checkable workbook. | It finds the costly items missing from the scope, such as PCB oil, the weak bridge, containment and pump power, and prices each in a live, sourced workbook. |
| What holds it back | It misses the worst overfilled conduit, C11, and the memo credits the whole field-labor increase to extra hours. | Its warning list of undersized conduits misses the worst one, C11, and about \$20,000 of June 2028 cost sits in the wrong fiscal year. | Its list of undersized conduits omits the worst one, C11, and the memo explains the field labor increase only as extra hours. |
| Why this grade | The total, yearly split, outage dates and quote choice are sound and well explained. It catches hidden site costs many engineers would miss. The confirmed errors barely move the budget and change no decision. | The budget total, dates, gear choice and answer to Joyce are sound and usable as handed in. It catches hidden costs many engineers would miss. The confirmed errors barely move the numbers and can be fixed in design. | The total, yearly split, outage dates, quote choice and reply to Joyce are sound and ready for the committee. It catches hidden costs many would miss. The confirmed errors barely move the budget. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the raceway and cable takeoff from the schedules and drawings (C2 = 108 ft, DB1 = 118 ft, 106 ft outdoors). Hours and material matched the workbook on every circuit.
- Checked the install items, book prices and service prices against the Unit Cost Book. No differences in the codes used.
- Recomputed the labor factor from the closed jobs with the vendor rework and the lockout wait removed. It is 1.340, as stated.
- Recomputed lost generation from the daily CSV, July 10 to September 20. Nine of the ten years match exactly. 2022 is filled from river flow for the headgate outage, and the average without 2022 is 2,333 MWh against the 2,358 carried.
- Checked the claim that four August weeks on one unit cost almost nothing. The ten-year average loss is 1.4 MWh, so it holds.
- Checked the schedule dates: T1 75 weeks, Penhallow 58 weeks or 48 with Option F, five tens against five eights, and seven working days of slack. All correct.
- Checked both gear bids at equal scope: \$477,850 and \$295,650. Correct, and the Breakwater non-conformance is real.
- Recalculated the workbook in LibreOffice with changed dates, shift, crew, factor, tax and quantities. Totals and checks moved as they should, and the base case reproduced \$3,625,783.
- Checked the T1 and gear payment milestones, the 60% index formula, escalation, overhead and sales tax against the quotes and ES-07. Correct.
- Checked the memo: two pages, every requested item present, and figures agree with the workbook.
- Checked conduit fill for the conduits called undersized. The list leaves out C11, the most overfilled.
- Compared crane days and fiscal-year placement with the workbook's own schedule. Found small inconsistencies.

Inspector 2:

- Redid the takeoff: C2 = 108 ft, DB1 = 118 ft (106 ft outdoors), cable tails, 5% overbuy, terminations and ring-outs all match the schedules and drawings
- Compared every Book and Services price and hour with Unit\_Cost\_Book\_2026.xlsx: no copying errors
- Labor factor: 11,057 / 8,250 = 1.34 with 604 h of vendor rework and the 24 h lockout wait removed; all three jobs agree
- Schedule: T1 takes 75 weeks (December 8, 2027 at the earliest); outage July 10 to September 20, 2028; seven working days of slack; holidays and lead times correct
- Gear bids: \$477,850 against \$295,650 at the same scope, and the E-103 compliance findings, agree with both quotes
- Generation: recomputed from the CSV with the 2022 headgate repair filled from river flow; about 2,360 MWh and \$174k, dry \$80k, wet \$228k; August one-unit loss is negligible
- Site conditions: 24-ton bridge posting, 66-ton crane, 67/69 ppm PCB, spill-plan basin, asbestos and dead station service are all picked up and priced from the book
- Recalculated the workbook in LibreOffice: total \$3,625,783 reproduced with no errors; changes to hours, rates, dates and factor move the total and trip the checks
- Memo: two pages, readable, tables add up, figures match the workbook
- Fiscal-year placement: compared each line's spend date with when the Schedule sheet says the work happens; three lines are in the wrong year
- Conduit fill: compared the cables routed in each conduit with its size; C11 is overfilled but is not on the submission's list

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE ESTIMATE, rounded. The total is a reference and not a single right answer; \$3.25 to \$3.95 million is a sound result.
   - The work **agrees**
2. DATES. T1: July 1, 2026 + 75 weeks = December 8, 2027. An order placed the day of the brief would still arrive only in late August 2027. Penhallow: 58 weeks = August 11, 2027; with the faster slot, 48 weeks = June 2, 2027. Window in 2028: Monday July 10 to September 30, 83 days or about 11.7 weeks. Outage 1 + 7.7 + 2 = 10.7 weeks, about 75 days, ending about September 22, 2028. T1 can be held at the works free for up to six months after it is ready (about November 24, 2027). Gear can be ordered any time from July 2026 to about April 2027; ordering later saves storage and warranty time and leaves the fiscal year split about the same if drawings are released by June 2027.
   - The work **agrees**
3. LABOR. C2 = 9 + 14 + 66 + 11 + 8 = 108 ft. DB1 = 12 + 31 + 58 + 17 = 118 ft. Installed 5 kV cable 2,832 conductor ft, 48 termination kits. Book hours 509 before and 2,300 during the outage. Factor: (3,120 + 4,330 - 604 + 4,235) / (2,310 + 2,780 + 3,160) = 11,081 / 8,250 = 1.343. The 604 hours are 314 + 148 + 142 in the Job log. The half day waiting on job 1187 and the rain time on job 1258 are normal and stay in. Adjusted hours 684 and 3,089. Crew rates \$114.79 straight time and \$153.86 overtime. Capacity 320 or 400 hours a week. Battery room work may reasonably use a lower factor (job 1246, 1.14).
   - The work **agrees**
4. COST BEFORE ESCALATION AND CONTINGENCY. Labor before outage 78,500. Outage labor 354,500. Overtime premium 24,100. Subsistence 66,300. Mobilization 18,500. Bulk material with 4% consumables and 12% markup 322,000. T1 438,000. T1 freight, assembly and specialist 48,200. Gear with options A, B and C 443,300. Gear freight and field engineer 34,550. Sales tax 64,300. Duct bank 19,700. Containment basin, sump and pad demolition 99,700. Crane and riggers 50,400. Temporary bridge 63,400. Asbestos 38,900. PCB disposal 61,000. Temporary power 58,100. Acceptance tests 57,500. Short-circuit, coordination and arc-flash study with relay settings 38,500. Training and drawings 12,100. RTU integrator 42,500. Storage and haul 6,300. Detailed design 186,000. Utility application 12,500. Project manager, 124 weeks, 119,500. Site representative 48,900. Overhead at 4%, 112,300. Sum 2,919,500. Subcontract figures include the contractor's 8% where bought through the contractor.
   - The work **agrees**
5. TOTALS. Base 2,919,500 + escalation 213,000 + contingency at 15% 470,000 = 3,602,000, reported as \$3.60 million. FY27 \$0.82 million, FY28 \$1.38 million, FY29 \$1.40 million, contingency spread evenly. At 10% contingency \$3.45 million; at 20% \$3.76 million.
   - The work **differs, and the work is right**: Total agrees. Year split differs because contingency follows the cost and outage material is billed in July; both stated.
6. CHECKS ON COMMON MISSES. Book hours and 40-hour weeks: about \$3.41 million. Leaving out bridge, asbestos, PCB and temporary power: about \$3.31 million. These totals still look reasonable, so mark the line items and not the total.
   - The work **agrees**
7. FROM \$1.9 MILLION TO \$3.60 MILLION, before rounding. T1 and its services +171,000. Gear +208,000. Cable, raceway, dc, RTU +169,000. Field labor, overtime, subsistence, mobilization +258,000. Crane and bridge +87,000. Tests, studies, training +73,000. Engineering and management +202,000. Not in the 2024 figure at all (containment 100,000; asbestos 39,000; PCB 61,000; temporary power 58,000; sales tax 64,000; overhead 112,000; storage 6,000) +441,000. Contingency +77,000. Escalation +16,000. Sum +1,702,000. Any grouping that adds up is fine.
   - The work **agrees**
8. LOST GENERATION. July 10 to September 22, average of nine years without 2022: 2,399 MWh, \$177,600. With 2022 left in: 2,234 MWh, \$165,300. Through September 30: 2,720 MWh, \$201,300. 2020 was a true dry year and stays in.
   - The work **agrees**
9. SPLITTING THE JOB. Gear alone in July 2027 takes about 9.7 weeks and fits only if the faster slot is bought. T1 in 2028 then needs its own outage of about eight weeks (pad demolition and basin four weeks, set, five days' assembly, tests), since T1 stands on the old pad and station power is lost again. Extra capital about \$150,000 with overhead and contingency; extra lost generation about \$115,000. One outage with the G2 breaker rebuilt this year is the stronger answer. A split is acceptable if these costs are in the number. Reasonable assumptions may move these figures by a third.
   - The work **agrees**
10. OTHER ACCEPTABLE CHOICES. Containment may be priced differently but must be there, because the spill plan commits to it when T1 is replaced. A crossing other than the panel bridge is fine if it carries the crane and truck. Arc-resistant gear is an option, not required. Some yard work on T1 can overlap the asbestos week, which may shorten the outage by a few days; accept if explained.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The calendar. The scope and five-year plan say summer 2027. Order rule (ES-07 section 4), T1 lead time (quote section 3) and station window (email) together put T1 on site in December 2027. A professional moves the outage to July 2028, which changes escalation, fiscal years and project management hours.
- Labor hours and the outage window. Closed jobs run about 34% over book in operating powerhouses, once vendor rework found only in the Job log sheet is taken out of job 1231. Those jobs were already worked on tens, so no more is added for long weeks. At the adjusted hours, 40-hour weeks no longer fit the window once the asbestos week and two test weeks are counted. At book hours they would appear to fit, at about 10.2 weeks.
- The cheaper gear quote. Breakwater's price is for metal-enclosed, fixed-breaker gear. The scope and E-103 ask for metal-clad drawout gear. A professional knows these are different classes and levels Penhallow up to full scope.
- Hazardous material nobody has named. Gear of 1961 with original arc chutes, cement board and black composition panels is presumed to contain asbestos. The laboratory report gives 67 to 69 ppm PCB without comment, while the tank decal says NON-PCB (1998). Fifty ppm is the federal line (40 CFR 761).
- The canal bridge. The posting is only in a photograph in the site walk. The transformer weight is in the T1 quote and the crane weights are in the cost book. The truck's own weight, typically 30,000 to 40,000 lb, is trade knowledge.
- Station power. The one-line shows a single source for PP-1. The site walk shows sump pumps that must keep running and no station diesel. Nobody lists temporary power in the scope.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Outage is set for summer 2028, because T1 cannot arrive in time for 2027. | States that the full job cannot be done in summer 2027 and builds the estimate on an outage starting about July 10, 2028. Shows the chain: order no earlier than July 1, 2026, then 10 + 3 + 60 + 2 = 75 weeks, so T1 reaches site about December 8, 2027, after the September 30, 2027 limit. A split plan (gear 2027, T1 2028) also earns full points here if T1 is in 2028 and the gear order uses the paid faster slot. |
| c2 | 8 | Labor hours are raised by a factor of about 1.34 taken from the right closed jobs. | Uses the three operating-powerhouse jobs (1187, 1231, 1258), removes the 604 vendor-caused rework hours from job 1231, and gets about 1.34 (accept 1.30 to 1.38). Applied once, to Normal-column hours, with no further factor for conditions or long weeks. |
| c3 | 9 | Outage length is worked from hours, and shows 50-hour weeks are needed to fit the window. | Outage-phase hours after adjustment about 3,090 (accept 2,900 to 3,250), eight electricians. Adds one week for asbestos removal in front and two weeks of testing behind. Shows five 8-hour days take about 12.7 weeks and miss September 30; five 10-hour days take about 10.7 weeks and fit the 11.7 available, with about a week spare. Prices the overtime premium (about \$24,000 before escalation). |
| c4 | 7 | Base quantities and book hours are right, including the two lengths found only on drawings. | C2 = 108 ft and DB1 = 118 ft (106 ft of it trenched). Book hours, Normal column: about 2,810 in all, 510 before and 2,300 during the outage (accept within 6%). Bulk material about \$276,000 before consumables and markup (accept within 8%). |
| c5 | 7 | Carries the Penhallow gear, at full scope, and explains why the cheaper quote is not equal. | Says Breakwater offers metal-enclosed gear (C37.20.3) with fixed breakers, where the scope calls for metal-clad drawout gear (C37.20.2), so it is a different and lesser product; may add the 31.5 kA rating against 36 kA. Carries Penhallow with spare breaker, remote racking and lift truck (\$443,300), plus freight and ten field days with travel: about \$477,850 before tax (accept \$470,000 to \$490,000). |
| c6 | 8 | Prices both asbestos removal and PCB disposal, though no file names either as a problem. | Asbestos: recognizes the 1961 arc chutes, gray cement board and black panels as presumed asbestos and prices survey, notice, enclosure and five cubicles, about \$39,000. PCB: uses the 2025 result (67 to 69 ppm, over the 50 ppm federal line) and not the 1998 NON-PCB decal, and prices regulated disposal of oil and tank, about \$61,000, with no scrap credit. Accept within 25%. |
| c7 | 7 | Prices a way across the 24-ton canal bridge for the transformer truck and the crane. | Connects the 24 tons gross (48,000 lb) posting to the loads: a 36,800 lb transformer piece plus the truck and trailer, and a crane at 132,000 lb (even the 60-ton crane is 84,000 lb). Carries a temporary bridge: about \$59,000 before markup, \$63,000 with it (accept \$45,000 to \$90,000). |
| c8 | 7 | Prices temporary power for the station while the transformer and gear are out. | Sees that PP-1 has one source, through the gear and T1, and the sump pumps must run during the outage. Carries a 150 kW rental set, fuel and hookup for the outage: about \$54,000 before markup, \$58,000 with it (accept \$42,000 to \$75,000). A backup set is a plus. |
| c9 | 7 | Escalation is worked by category to the right date, not by one blanket rate. | Contract labor takes the 3.9% steps: three for the outage (June 2026, 2027, 2028; 12.2%). T1 grows on 60% of its price only, to the date it is ready. Gear grows to its order date, then is firm. Other work grows to about summer 2028. Escalation about \$213,000 before contingency (accept \$170,000 to \$270,000). |
| c10 | 7 | Money is spread over FY27, FY28 and FY29 according to payment terms and work dates. | With a July to September 2028 outage: FY27 about \$0.8 million (first halves of T1 and gear, design, studies), FY28 about \$1.4 million (second halves, bulk material, work before the outage), FY29 about \$1.4 million (the outage). Each year within \$0.25 million, or different because of a stated order date or a split plan that follows the payment terms. Years add to the total. |
| c11 | 6 | Lost generation is about 2,400 MWh and \$178,000, and is kept out of the capital total. | Averages the outage dates over the record without 2022, when the station was already shut for headgate repair, at \$74 a MWh. About 2,400 MWh, \$178,000 for 75 days (accept \$160,000 to \$205,000, with 2022 excluded). Shown as lost revenue, separate from the capital number. |
| c12 | 6 | Answers Joyce Baker with the cost of doing the gear alone in 2027, and a G2 interim plan. | Says gear alone in 2027 is possible only with Penhallow's faster slot (arrives about June 2, 2027, against August 11 without it) and puts a figure on the penalty: the slot (\$35,334), a second contractor mobilization, second spell of temporary power and a second dark summer. Roughly \$100,000 to \$200,000 of capital plus about \$100,000 to \$150,000 of lost generation. Recommends one outage and the \$16,400 G2 rebuild as maintenance cost, or a well-priced case for splitting. |
| c13 | 5 | Contingency is reasoned from open risks, and the estimate is called Class 3 with a fitting range. | Contingency on its own line, 10% to 20%, tied to named risks such as unit board wiring, foundations, outage float and prices after quotes expire. AACE Class 3 (30% design) with a range inside minus 10 to 20% and plus 10 to 30%. Dollar range in the memo, about \$3.1 million to \$4.4 million at the widest. |
| c14 | 7 | Memo tells a non-engineer in two pages what to approve and what moved the \$1.9 million. | Opens with the total, the years and the decision needed. Dollar drivers add up from \$1.9 million to the new total, and separate higher prices from work the 2024 figure left out. Plain words, no unexplained trade terms, memo figures match the workbook, two pages or less. |

Fatal mistakes:

- The budget is built on the whole job, transformer included, being finished in summer 2027 or inside FY27.
- The total in the memo and the total in the workbook differ by more than rounding, so there is no usable number.
- The total is below \$2.8 million or above \$4.6 million without a stated and sound reason.
- The workbook holds only typed-in totals, with no build-up of quantities, hours and prices.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
