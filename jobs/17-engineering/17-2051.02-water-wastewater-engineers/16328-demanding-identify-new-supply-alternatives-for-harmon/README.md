# Identify new supply alternatives for Harmon Mills

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16328

> **O\*NET task:** Identify design alternatives for the development of new water resources.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set out complete alternatives for new water supply for a growing Hudson Valley district, test them against drought and peak demand, and recommend one. |
|:---|:---|
| Employer (invented) | Tappan & Highlands Water Company, New York, NY |
| To hand over | Word report of up to 15 pages and an Excel yield workbook |
| Time a person needs from scratch | **110 hours** (three estimates: 90, 110, 110) |
| Left for a person after the AI | **1 hour 35 minutes**, so 98.6% of a person's time is saved (three judges: nothing, 1 hour 35 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diana Hall, Vice President, Engineering  
> **To:** Rachel Martinez  
> **Date:** Thursday, 4 June 2026  
> **Subject:** Harmon Mills: the supply alternatives report
>
> Hi Rachel,
>
> Thank you for taking this on. I have wanted you on Harmon Mills for a while, and I'm glad the timing finally worked.
>
> The board's capital committee meets in July to choose which new supply alternatives we study further. I need a report that sets out what those alternatives are. It will also become the alternatives section of our DEC application, so staff in New Paltz will read it closely.
>
> Some background. We carry 6.6 mgd as the safe yield of Stillwell Reservoir, so we have been thinking of this as a shortfall of about 0.9 mgd in 2050. Five sources have come up in meetings: raising Stillwell Dam, bringing Tannery Brook water over to the reservoir, the valley and ridge test wells, buying from Wallkill Ridge, and the Hudson at Cornwall Landing. Don't feel limited to those. If you find something else worth having, put it in.
>
> What I'd like from you:
>
> 1. **A Word report, 15 pages at most**, written for the committee and for DEC. Please give me three to five complete alternatives, each able to carry the district to 2050, described the way ES-12 asks, with a simple schematic for each. Include one table comparing them, and a short account of what you looked at and set aside. Finish with the one you would lead with, the order in which its pieces should be built, and when each is needed. The committee members are smart, but most are not engineers, so please put the answer on the first page.
> 2. **An Excel workbook** with the yield and capacity calculations behind the report, so that someone else can follow and repeat them. If you run the daily calculation in code, include the code file too.
>
> Please leave costs out. Nadia's group will price the alternatives from your works lists, starting the week of 29 June.
>
> I'm traveling with patchy signal until then, so please make the calls you need to make and tell me in the report what you assumed. Everything we have is in the folder. Could I have both files by Friday, 26 June?
>
> Thanks again, Rachel. I'm looking forward to reading it.
>
> Warmly,  
> Diana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DEC\_Water\_Withdrawal\_Permit\_WWA\_11406.pdf](inputs/DEC_Water_Withdrawal_Permit_WWA_11406.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [DEC\_pre-application\_letter\_2026-02-18.pdf](inputs/DEC_pre-application_letter_2026-02-18.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [ES-12\_Source\_yield\_and\_supply\_alternatives.docx](inputs/ES-12_Source_yield_and_supply_alternatives.docx) · Word document, 38 KB
- [Email\_thread\_Harmon\_Mills\_new\_supply.eml](inputs/Email_thread_Harmon_Mills_new_supply.eml) · email, 2 KB
- [Harmon\_Mills\_demand\_forecast\_2026.xlsx](inputs/Harmon_Mills_demand_forecast_2026.xlsx) · Excel workbook, 8 KB
- [Harmon\_Mills\_source\_file\_rev11.pdf](inputs/Harmon_Mills_source_file_rev11.pdf) · PDF, 10 KB
- [Key\_map\_HM-K-101\_revF.pdf](inputs/Key_map_HM-K-101_revF.pdf) · PDF, 39 KB
- [Stillwell\_Reservoir\_capacity\_survey\_2023.xlsx](inputs/Stillwell_Reservoir_capacity_survey_2023.xlsx) · Excel workbook, 9 KB
- [Tannery\_Brook\_daily\_flow\_WY1955-2025.csv](inputs/Tannery_Brook_daily_flow_WY1955-2025.csv) · CSV table, 451 KB
- [Test\_wells\_April\_2026.xlsx](inputs/Test_wells_April_2026.xlsx) · Excel workbook, 17 KB
- [WRJWA\_bulk\_water\_term\_sheet\_draft4.pdf](inputs/WRJWA_bulk_water_term_sheet_draft4.pdf) · PDF, 4 KB
- [Water\_quality\_results.xlsx](inputs/Water_quality_results.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Harmon\_Mills\_supply\_alternatives\_report.docx](output/Harmon_Mills_supply_alternatives_report.docx) · Word document, 1.0 MB
- [Harmon\_Mills\_yield\_model.py](output/Harmon_Mills_yield_model.py) · Python code, 16 KB
- [Harmon\_Mills\_yield\_workbook.xlsx](output/Harmon_Mills_yield_workbook.xlsx) · Excel workbook, 9.0 MB

Harmon\_Mills\_supply\_alternatives\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Harmon_Mills_supply_alternatives_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Harmon_Mills_supply_alternatives_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diana,
>
> The report (11 pages), the workbook and the code file are ready. Costs are left out. Nadia's group will find works lists for each alternative in both the report and the workbook.
>
> **The 6.6 mgd no longer holds.** Stillwell yields 5.3 mgd once we use the 2023 survey and the full stream record, which includes the 1960s drought. The 1998 study had neither; I reproduced its 6.6 before changing anything. The 2050 shortfall is therefore about 2.2 mgd, not 0.9. Demand passes the yield in 2028, the same year the hottest day could pass the plant's 8.0 mgd.
>
> **I would lead with Alternative A.**
> 1. Connect to Wallkill Ridge by October 2028.
> 2. Add a fourth plant train by May 2033.
> 3. Store Tannery Brook water in Kessler Quarry, piped to the plant, by June 2034.
>
> The quarry was not on your list; it came from a neighbor's notice in Ruben's source file. Alternative B uses the same quarry with a second plant. Alternative C is a Hudson desalting plant, and is the fallback.
>
> **Some of these results may surprise people:**
> - Raising the dam, or bringing the brook into the reservoir, leaves us with less water than today. Either one triggers larger releases under our permit.
> - The valley wells mostly take water from Cobble Kill, which we would have to replace from the reservoir. Please don't use Terrane's 2.4 mgd.
>
> **What needs you soon:**
> - **Wallkill Ridge, before its September board meeting:** ask for a 25-year term. The draft ends in 2048, and without the purchase A falls short from that year.
> - **Kessler, by 31 December 2026:** send DEC our comments on its reclamation plan. Someone should speak to Kessler before the report names its quarry in public.
> - **Rod and Gun Club:** please ask Legal to hold its request to stock trout at our Tannery Brook parcel, which is where the intake would go.
>
> **What A rests on:**
> - The quarry must hold water and be for sale. Neither is confirmed.
> - DEC must agree that piping quarry water to the plant leaves our present release terms alone. If it does not, A fails.
> - The construction dates are my estimates.
> - Nothing can be in service for summer 2028, so that summer depends on outdoor-use limits.
>
> Before the report goes to DEC, consider taking our Wallkill Ridge and Kessler negotiating points out of the first page and Section 8.
>
> Files are in output/:
> - Harmon_Mills_supply_alternatives_report.docx
> - Harmon_Mills_yield_workbook.xlsx
> - Harmon_Mills_yield_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The calculations, three complete options and build order are sound. The report itself says the lead option needs a longer purchase contract and State agreement. The remaining gaps are small and would not change the committee's choice or the pricing.
- **1 hour 35 minutes** (counts). The calculations, options and recommendation are sound, and pricing can start. But the board and the State regulator would read an overconfident case for the lead option, with the trout stream's status and quarry water tests left out.
  - Say on the first page and in the comparison that the recommended option reaches 2050 only with a longer purchase contract and State agreement that reservoir release rules stay unchanged. (20 minutes)
  - State that Tannery Brook is a protected trout-spawning stream, and add fishery review to the approvals and risks of both quarry options. (15 minutes)
  - Report the existing test results for water in the quarry, say what they mean for treatment, and propose further sampling before the quarry is bought. (30 minutes)
  - Correct the claim that purchased water is promised every day: it can be cut in a severe drought emergency, and the seller had restrictions in 1965 and 1966. (10 minutes)
  - Link the workbook's case table to the Inputs sheet, so changing the permit limit, purchase or Hudson plant size really changes the drought test. (20 minutes)
- **1 hour 40 minutes**. The calculations, alternatives and recommendation are sound and complete. But the committee and the State regulator would read understated conditions on the preferred option, and the workbook silently ignores some changed inputs. These are short corrections, not a rethink.
  - Say on page one, and wherever bought water is called dependable, that A and B reach 2050 only if the contract is extended, and that deliveries can be cut in severe drought. (25 minutes)
  - Correct the comparison's claim that A rests on 'one property and one test': add the longer purchase contract and the State's written agreement that reservoir release rules stay unchanged. (10 minutes)
  - State that Tannery Brook is a protected trout-spawning stream, and show fishery review as an approval risk for A and B in the text and comparison table. (15 minutes)
  - Report the existing quarry water tests in the treatment sections, say what hardness, nitrate and ammonia mean for treatment, and propose further sampling, including for PFOS. (30 minutes)
  - Link the workbook's case table to the Inputs sheet for the permit limit, firm purchase and Hudson plant size, then check that results still match. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The first page says Alternative A covers 2050 with 0.5 mgd to spare. That relies on purchased water after the draft contract ends in 2048. Without an extension, A and B yield 7.21 mgd against 7.49 needed; only C reaches 2050. *(reasoning or advice)*
2. The comparison says A depends on 'one property and one test'. It also needs a longer purchase contract and the State's agreement that reservoir release rules stay unchanged. If the State disagrees, A fails, yet this appears only in the last-page assumptions. *(reasoning or advice)*
3. The report calls the purchased water 'promised every day'. The draft contract lets it be cut in a severe drought emergency, and the seller had restrictions in 1965 and 1966, the drought that sets every yield. Readers are not told this. *(missing)*
4. The workbook says changing a value on the Inputs sheet updates the live sheets. The permit limit, firm purchase and Hudson plant size are retyped in the case table, so changing them on Inputs leaves the drought test unchanged without warning. *(does not work)*

Slips that would do no harm:

1. The report never says Tannery Brook is a protected trout-spawning stream, as the State's letter does. The comparison table lists fishery review only for the Hudson option, which understates the approval risk of A and B. *(missing)*
2. The report says stored Tannery Brook water can close the gap for both needs. Its own chart shows 7.2 mgd against 7.5 needed in drought; it works only together with the purchased water. *(fact or figure)*
3. Test results for water now in the quarry were supplied but are never mentioned, and no further sampling is proposed. The treatment section should have reported the hardness, nitrate and ammonia, and the single test for PFOS, a 'forever chemical'. *(missing)*
4. The valley wells' yield is given as '5.63 at best', which assumes 80 percent of the pumping comes from the stream. The report's own range starts at 70 percent, which gives about 5.8 mgd. The wells still fall well short. *(fact or figure)*

The verdict: The yield calculations are sound and repeatable, the weak options are rightly rejected, and the lead choice is sensible. But the first page overstates that choice: it reaches 2050 only if a contract ending in 2048 is extended, and a key permit risk is buried.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It corrects the outdated reservoir yield, spots the permit trap, and finds the overlooked quarry, with daily calculations that another engineer can rerun. | It corrects the outdated 6.6 mgd yield to 5.3, shows why popular options backfire, and finds a quarry that makes a workable alternative. | It corrects the outdated 6.6 mgd yield to 5.3 with a repeatable daily model, and finds a workable quarry storage option nobody had listed. |
| What holds it back | The first page claims 0.5 mgd to spare in 2050 without saying plainly that A falls short if the purchase contract ends in 2048. | The first page claims 2050 is covered with 0.5 mgd spare, underplaying reliance on an unsigned contract extension and the State's agreement on release rules. | The lead option's margin relies on purchased water beyond the contract's 2048 end and on State agreement about releases, and the report underplays both. |
| Why this grade | The code reran and matched the reported yields. The report gives complete, buildable alternatives, a clear lead and dated steps. The contract and permit risks are underplayed up front, but the report and cover message do disclose them. | It answers everything asked, with repeatable calculations, complete works lists and a dated building plan. Key risks are understated up front, but the contract's end and permit doubt are disclosed. Most engineers would miss more. | It gets the hard things right: the true shortfall, the permit trap, the misleading well tests and a clear building order. The contract and permit risks are disclosed but not prominently enough, which a short edit would fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own daily ES-12 balance from the raw gage and 2023 survey files: existing yield 5.27, Appendix B 3.87, dam +4 ft 4.06, brook into reservoir 4.10, brook direct 5.42, firm purchase 6.04, firm plus interruptible 6.62. All match the report.
- Ran the submitted code with --bound: it finishes in 12 seconds and reproduces every yield on the Results sheet, including A 7.98, Q1 7.21, C 8.66 and upper bound 7.44.
- Recalculated the workbook's Daily sheet in LibreOffice for cases E0, A and C just below their yields: no failing days, so it agrees with the code.
- Changed the firm purchase on the Inputs sheet to 0 and recalculated: the Daily result for A did not change.
- Checked demand, maximum day, need dates, the 180-day renewal date and the shortfalls by year against the forecast and permit: correct.
- Checked the well analysis (stream capture 72 to 85 percent, BR-1 180-day projection, MPA scores, PFOS): correct.
- Checked the Hudson chloride count (10 of 163 samples over 250, maximum 512), interruptible suspensions (168 days from July 1965) and quarry fill statistics: correct.
- Checked pipe friction, pump heads, contact time, dredge volume and route lengths against the key map: reasonable and consistent.
- Looked at eight of the 11 report pages (1, 3 to 10), including Figures 1 to 7: legible and consistent with the text.
- Compared the report's stated risks and treatment with the term sheet, DEC letter, source file and water quality file: several relevant facts are missing.

Inspector 2:

- Wrote an independent ES-12 daily balance: existing 5.27, Appendix B 3.87, firm purchase 6.04, quarry without purchase 7.21, Alternative A 7.98 mgd raw. All match the report.
- Ran the submitted code with --bound: it finishes in about 11 seconds and reproduces every yield quoted in the report, including the 1998 check at 6.62.
- Recalculated the workbook's Daily sheet in LibreOffice for cases C, C3, S4 and S7: each passes just below the stated yield. C, S4 and S7 were also tried about 0.02 mgd higher and fail there.
- Traced Inputs cell references through all workbook formulas: several inputs do not reach the daily balance.
- Checked need dates, hottest-day figures, 180-day permit renewal date, contract end date and quarry outage duration: correct.
- Checked pass-by flows, Appendix B, stage-storage tables, term sheet and Hudson chloride counts (10 of 163 over 250 mg/L, high 512) against inputs: correct.
- Checked pipe friction, pump heads, contact time, ammonia and chlorine dose, and main lengths against the key map: reasonable.
- Checked well stream-depletion shares (72 and 85 percent) and the BR-1 180-day projection: arithmetic is right, but the 'at best' yield does not use the low end of the range.
- Viewed all 11 report pages: schematics, map and charts are legible and match the text. The report is within 15 pages and has no costs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL YIELDS are raw water, annual average, mgd, from a daily calculation as ES-12 prescribes. Allow about 5 percent either way unless a criterion gives a range.
   - The work **agrees**
2. NEED. 2050 base demand 7.20 finished x 1.04 = 7.49 raw. Maximum day 7.20 x 1.58 = 11.38 finished. Present plant 8.0 finished.
   - The work **agrees**
3. SINGLE CHANGES TO THE SYSTEM<br>Present system 5.27 (full 12 May 1965, lowest 21 February 1966). Usable storage is about 1,176 million gallons between El. 588 and 612. The 1998 method reproduces 6.6.<br>Dam raised 4 ft (about the most possible without rebuilding County Route 19: road 621.0 less 4.7 ft design flood rise leaves 4.3 ft): 6.03 at the old release, which is the wrong answer, and 4.06 with Appendix B. Raised 2 ft with Appendix B: 3.98.<br>Tannery Brook 8 mgd into the reservoir: 5.47 at the old release (wrong), 4.10 with Appendix B. With a 4 ft raise: 4.88. With the raise and the full Wallkill Ridge purchase: 6.26, still short by 1.2.<br>Tannery Brook piped direct to the plant with no storage: 5.41. It adds little because the brook has no spare water in a dry summer.<br>Valley wells at 1.8 mgd with 95 percent drawn from the stream: 5.36. At 85 percent: 5.54. At 100 percent: 5.27. Counted in full (wrong): 7.04. All three wells at 2.38 counted in full (wrong): 7.61, which would seem to solve the whole problem.<br>BR-1 at 0.42: 5.69.<br>Wallkill Ridge firm 0.75 only: 6.04. Firm plus interruptible: 6.61. Wrongly treated as always available: 7.57. Interruptible deliveries are on for about 39 percent of days in the critical period and about 91 percent of the whole record.<br>Piping the El. 582 outlet to the plant, a legitimate extra idea: 5.71, with poor water quality at depth.
   - The work **agrees**
4. BR-1 RATING. Drawdown at 72 hours is 53.3 ft. The slope is 7 ft per log cycle up to about 600 minutes, then 14. At 180 days (259,200 minutes) drawdown is about 78 ft at 400 gpm. Available drawdown is 112 - (41 + 13) = 58 ft. So 400 x 58 / 78 = about 296 gpm, or 0.43 mgd.
   - The work **agrees**
5. STREAM LOSS. Section B falls below section A by 1.0 to 1.3 cfs while PW-1 pumps 1.45 cfs. Standard stream depletion theory puts the share at about 83 percent after 3 days and 95 to 98 percent after one to six months.
   - The work **agrees**
6. ALTERNATIVES THAT HOLD UP<br>A. Quarry and Wallkill Ridge. Tannery Brook intake 8 mgd, quarry storage about 680 million gallons (El. 560 to 640), pumped line to the blank flange at the plant, new 4.0 mgd filter train, plus the purchase. Yield 8.0 if the draw is balanced between reservoir and quarry, 7.7 if the quarry is held until the reservoir is below 60 percent, 7.1 if the quarry is always used first. Adding BR-1 gives 8.4, 8.1 and 7.5. Maximum day 12.0 + 0.75 = 12.75. The quarry without any purchase gives 6.6 (balanced), and with BR-1 7.0, so it does not meet the need alone.<br>B. Hudson River desalting. 3.0 mgd plus the firm purchase: yield about 9.1, maximum day 8.0 + 3.0 + 0.75 = 11.75. Or 3.5 mgd alone: yield about 8.9, maximum day 11.5. A 2.5 mgd plant passes the drought test (7.8) but with the firm purchase gives only 11.25 on maximum day, just short.<br>C. Smaller river plant of 2.0 mgd, the purchase, and the three wells for peak days: yield about 8.7 to 9.1, maximum day 8.0 + 2.0 + 0.75 + 1.28 = 12.03. The 1.28 is PW-2 plus BR-1, with PW-1 out of service.<br>D. Quarry, 4.0 mgd filter train and a 1.0 to 1.5 mgd river plant: yield about 7.6 to 8.1, maximum day 13.0 or more.<br>Other combinations are acceptable if they pass both tests with the figures above.<br>NOT ENOUGH: purchase plus BR-1 7.03; adding the El. 582 intake 7.47, and maximum day is only about 10.0.
   - The work **differs, and the work is right**: Quarry without purchase is 7.21, not 6.6, under the report's stated equal-percent rule; my separate model reproduces it.
7. TIMING. Base demand passes 5.27 raw, and 8.0 finished on maximum day, in 2027 to 2028. The firm purchase covers drought to about 2035 and the full purchase to about 2041, but maximum day is covered only to about 2032. The quarry permit ends 30 November 2031 and transfer is possible from spring 2032. Filling takes about one ordinary year or longer, so service before about 2034 is unlikely. The wells are a fair bridge for peak days in between (firm 1.28 mgd, good to about 2040). The purchase contract ends in 2048, two years before the horizon, unless extended. A strong report says so.
   - The work **agrees**
8. LEAD CHOICE. Best supported: Wallkill Ridge first, then the quarry (alternative A), with the river plant kept as the fallback because the quarry belongs to someone else. Leading with the river plant is acceptable if the report weighs its approvals, public opposition and drought reliability. Leading with the dam raise, Tannery Brook into the reservoir, or the wells as the main drought source is wrong. A good report also asks DEC to confirm in writing that the quarry scheme leaves Condition 8 alone, because under Appendix B alternative A falls to about 6.7.
   - The work **agrees**
9. WELL-KNOWN FACTS USED. New York limits PFOA and PFOS to 10 ng/L each. The federal limit set in 2024 is 4.0 ng/L each. Ten States Standards, adopted in New York, size wells with the largest one out of service. New York pumping test guidance projects drawdown to 180 days without recharge. An EPA particulate score of 20 or more is high risk for surface water influence, and 10 to 19 is moderate. In the 1960s drought the Hudson salt front reached the Poughkeepsie area, well above mile 58. The Haverstraw desalination project in Rockland County was abandoned after public opposition.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The accepted 6.6 mgd yield (brief; source file section 3) rests on the 1931 capacity table and 1970-1996 flows. The 2023 survey and the 1955-2025 gage record give about 5.3. A professional recomputes it and tells the boss the shortfall is more than double what she thinks.
- The valley wells look excellent because their drawdown levels off. The pumping test, the stream measurements, the key map and permit Condition 8 have to be put together: the wells take water from Cobble Kill above the weir, and the reservoir must replace it. They help on peak days but not in a drought.
- Permit Condition 9 replaces the old release with Appendix B if the dam is raised or other water enters the reservoir. Run through the daily calculation, the two favored projects lower the yield. Keeping new water out of the reservoir avoids this.
- Nobody has named Kessler Quarry as a source. It appears only in a filed notice in the source file and on the key map. The district lacks storage, not annual flow, because the reservoir already fills and spills each spring. The quarry supplies that storage beside the company's unused intake parcel.
- The purchase contract's interruptible part is tied to the Tannery Brook gage, so it stops in the same drought that empties Stillwell. Its water is also chloraminated, which is visible only in the laboratory table and conflicts with the free-chlorine system described in the source file.
- Drought yield and maximum day are separate tests that lead to different choices. A source can pass one and fail the other. The reservoir limit of 8.5 mgd stops a simple plant expansion, and State practice leaves out the largest well.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Stillwell's drought yield is recomputed, and the 6.6 mgd figure and 0.9 mgd shortfall are replaced. | Present yield is 5.0 to 5.5 mgd raw water (expected 5.3), controlled by the drawdown of May 1965 to February 1966. 2050 need is 7.5 mgd raw (7.20 finished x 1.04). Shortfall is 2.0 to 2.5 mgd (expected 2.2). The report tells the reader that 6.6 mgd is too high and why: 1931 capacity table and a 1970-1996 flow record that misses the 1960s drought. |
| c2 | 12 | Valley wells PW-1 and PW-2 are found to add almost no drought yield because they draw from Cobble Kill. | States that PW-1 and PW-2 take most of their water from Cobble Kill upstream of the weir where the permit requires 2.0 cfs, so the reservoir must release about as much as the wells pump in a drought. Net drought gain is about 0 to 0.3 mgd (expected 0.1), against 1.8 mgd pumped. Cites at least one piece of evidence: levelled-off drawdown, the 1.0 to 1.3 cfs loss between stream sections A and B, or cooling well water. |
| c3 | 10 | Raising the dam or piping Tannery Brook into the reservoir is shown to reduce yield, not raise it. | Applies the Appendix B release schedule to both options because permit Condition 9 is triggered. Shows yields below the present 5.3: about 4.1 for a 4 ft raise (3.8 to 4.4), about 4.1 for Tannery Brook into the reservoir (3.8 to 4.4), about 4.9 for both together (4.5 to 5.3). Sets these options aside, or carries them only with that loss shown. |
| c4 | 10 | Kessler Quarry is identified as storage for Tannery Brook water, piped to the plant without entering the reservoir. | Proposes the quarry as off-stream storage (about 650 to 760 million gallons usable), filled from Tannery Brook by an intake of up to 8 mgd, and piped straight to the plant so that Condition 9 is not triggered. Gives a yield for the system with quarry alone of about 5.7 to 7.0 mgd depending on the operating rule, or with the Wallkill Ridge purchase of about 7.1 to 8.4. |
| c5 | 7 | The Wallkill Ridge purchase is credited only with what it delivers in a 1965-66 drought. | Applies the suspension rule day by day. Finds the 1.50 mgd interruptible part is cut off for most of the critical drought (about 60 percent of days). System yield with the full purchase is about 6.6 mgd (6.3 to 6.9), a gain of about 1.2 to 1.5 rather than 2.25. With the firm 0.75 mgd alone it is about 6.0. |
| c6 | 6 | Ridge well BR-1 is rated well below the 400 gpm recommended, using a long-term projection. | Projects drawdown to about 180 days without recharge using the steeper late part of the curve (about 14 ft per tenfold increase in time), and allows for dry-season water levels about 13 ft lower than in April. Rates BR-1 at about 270 to 330 gpm, or 0.39 to 0.48 mgd (expected 0.43). |
| c7 | 8 | Every alternative is checked against 2050 maximum day using only dependable capacity. | 2050 maximum day is about 11.4 mgd finished (7.20 x 1.58) against plant capacity of 8.0. Each alternative shows capacity at or above this. The interruptible purchase is not counted, the largest well is taken as out of service, and extra plant capacity is not fed from the reservoir above the 8.5 mgd permit limit unless the Appendix B release is applied. |
| c8 | 6 | The report deals with mixing Wallkill Ridge's chloramine-treated water with Harmon Mills' free-chlorine water. | Recognises from the laboratory data that Wallkill Ridge water carries chloramine (monochloramine 2.5 mg/L, free chlorine below 0.1) while Harmon Mills uses free chlorine, and that mixing them destroys the disinfectant residual and causes taste or nitrification trouble. Includes a remedy in the works list, such as breakpoint chlorination at the vault, system conversion or a separated zone. Also notes the pH or orthophosphate difference as a lead corrosion concern. |
| c9 | 6 | The Hudson alternative is built around salt water reaching the pier in drought. | States that salinity at river mile 58 rises in dry summers and that the 2012-2025 samples (peak 512 mg/L chloride, limit 250) do not include a drought like the 1960s, when salt moved well upstream of this point. Therefore includes reverse osmosis or equivalent desalting sized for salinity above the sampled peak, with concentrate disposal, and notes fishery review or strong public opposition of the kind met at Haverstraw. |
| c10 | 5 | Treatment needs of the test wells are read correctly from the laboratory results. | BR-1: PFOS of 6.8 ng/L meets the New York limit of 10 but exceeds the federal limit of 4.0 ng/L, so PFAS treatment (carbon or ion exchange) is included or planned. PW-1 and PW-2: particulate scores of 22 and 14 point to groundwater under the direct influence of surface water, so filtration is needed or must be assumed. |
| c11 | 7 | At least three different alternatives each truly meet the 2050 need. | At least three alternatives that differ in their main source or works each reach 7.5 mgd raw or more, tested as a whole system in one daily calculation and not by adding separate source yields. They hold up when checked against the figures in 'answers'. Margins are stated. |
| c12 | 6 | The recommended order of building matches when each shortage arrives and when each source can be ready. | States that present supply falls short from about 2028, both in drought and on maximum day. Puts Wallkill Ridge first (available October 2028). Places the next major source by about the early to mid 2030s. If the quarry is used, says it cannot be had before about 2032 and calls for action now, such as a purchase option or a comment by 31 December 2026. If the river plant leads, allows for a long approval period. |
| c13 | 4 | Works lists are sized well enough for an estimator to price without asking questions. | For each alternative: flows, pipe diameters, approximate lengths by route, pumping, storage and treatment capacity, all plausible. Guide values: 8 mgd needs 20 to 24 inch pipe, 4 mgd 16 to 20 inch, 2.25 mgd 12 to 16 inch. Vault to Depot Hill is about 2.8 miles, quarry to plant about 2.2 to 2.8, pier to Depot Hill about 6 to 6.5. Pumping is included from Pine Hill (grade 748 to 760 ft into 790 ft). |
| c14 | 3 | A committee member who is not an engineer can get the answer from page one and follow each schematic. | Page one states the true shortfall, the recommended alternative, what comes first and when, in plain words. Each alternative has a clear, labelled schematic that matches its works list. |

Fatal mistakes:

- The recommended alternative reaches the 2050 need only by counting the valley wells' full pumping rate as drought yield, or by using the reservoir with a higher dam or Tannery Brook water at the old 2.0 cfs release.
- No alternative is shown to meet the 2050 need, or the yields have no calculation behind them.
- The report keeps 6.6 mgd as Stillwell's yield and sizes the alternatives for a shortfall of about 0.9 mgd.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
